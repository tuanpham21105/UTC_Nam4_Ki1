# API Review Overview — v3 (đối chiếu DB Schema v6)

**Phạm vi:** `api_overview_v3.md` (62 endpoint) đối chiếu `database_schema_v6_description.md` (16 bảng).
**Kết luận nhanh:** Không cần lên schema v4 mới. Toàn bộ điểm dưới đây chỉ cần sửa text tài liệu hoặc chốt quyết định nghiệp vụ ở tầng Service Layer trước khi code.

---

## 1. Lỗi tài liệu — sửa text, không đụng schema

### 1.1. Changelog B ghi sai số thứ tự endpoint bị ảnh hưởng

Mục "Changelog áp dụng từ schema V5 + V6", dòng B ghi:

> Cập nhật ghi chú CỤM 4 + mô tả endpoint **#34, #36**

Đối chiếu bảng CỤM 4:

| # | Endpoint | Có liên quan `content`/`correct_answer`? |
|---|---|---|
| #33 | POST /modules/{id}/questions | ✅ Có — body gửi `content` + `correct_answer` |
| #34 | GET /questions/{id} | ✅ Có — response trả về `correct_answer` |
| #35 | PUT /questions/{id} | ✅ Có — body gửi lại toàn bộ `correct_answer` |
| #36 | DELETE /questions/{id} | ❌ Không liên quan gì cả |

**Sửa lại:** endpoint bị ảnh hưởng là **#33, #34, #35**, không phải #36. Đổi "#34, #36" thành "#33, #35" (giữ #34 vì response cũng đổi, bỏ #36).

### 1.2. Mô tả endpoint #32 sai điều kiện

Hiện ghi:
> "Danh sách câu hỏi trong module (kèm `correct_answer` **nếu là trắc nghiệm**)"

Theo `database_schema_v6_description.md`, cột `questions.correct_answer` là **NOT NULL cho cả 2 loại** câu hỏi (`MULTIPLE_CHOICE` lẫn `SHORT_ANSWER` — với `SHORT_ANSWER` lưu JSON dạng `{"correct_answer": "..."}`). Vậy `correct_answer` **luôn có mặt** trong response, không phải chỉ "nếu là trắc nghiệm".

**Sửa lại:** bỏ cụm "nếu là trắc nghiệm", ghi đơn giản "(kèm `correct_answer`)".

---

## 2. Vấn đề cần chốt trước khi code — rủi ro vỡ khi chạy thật

### 2.1. `DELETE /classes/{id}` (#16) có nguy cơ lỗi FK

`classes` **không có** `is_deleted` (không soft-delete được), trong khi 3 bảng sau tham chiếu tới `classes.id` mà tài liệu DB **không ghi `(CASCADE)`**:

| Bảng con | Cột FK | Có CASCADE? |
|---|---|---|
| `class_members` | `class_id` | ❌ Không ghi CASCADE |
| `assignments` | `class_id` | ❌ Không ghi CASCADE |
| `student_evaluations` | `class_id` | ❌ Không ghi CASCADE |

Nếu 1 lớp đang có học viên / bài tập / đánh giá mà gọi DELETE thẳng, DB sẽ chặn theo hành vi mặc định (RESTRICT).

**Cần chốt trước khi code:**
- Có cho xoá lớp còn dữ liệu con hay không?
- Nếu không cho: service phải tự check trước và trả lỗi rõ ràng (VD 409 — "lớp còn học viên/bài tập, không thể xoá") thay vì để lỗi FK văng thẳng lên client.
- Nếu cho: cần định nghĩa rõ hành vi — xoá luôn `class_members` liên quan? Chặn nếu còn `assignments`/`student_evaluations`?

### 2.2. `DELETE /admin/users/{id}` (#10) mô tả mập mờ — cần chốt là soft-delete

Mô tả hiện tại: *"Admin xoá (**hoặc** soft-delete) user"*.

Với schema v6, **bắt buộc soft-delete** (`users.is_deleted = true`), không được hard-delete, vì user có thể đang được tham chiếu (trực tiếp hoặc qua `teacher_profiles`/`student_profiles`) ở nhiều bảng không có CASCADE: `classes.teacher_id`, `submissions.student_id`, `gradings.reviewed_by`, `grading_change_logs.changed_by`, `student_evaluations.teacher_id`/`student_id`, `refresh_tokens.user_id`...

**Sửa lại mô tả #10:** "Soft-delete user (`is_deleted = true`)" — bỏ chữ "hoặc" để khỏi phân vân lúc code.

### 2.3. Chưa rõ luồng tạo dòng `gradings` đầu tiên

CỤM 6 chỉ có GET (#48, #51, #52) và PUT sửa điểm (#50) — **không có POST tạo `gradings`**.

- Với `method = AUTO` (Reading/Listening): có thể server tự tạo dòng `gradings` ngay khi chấm auto lúc học viên nộp câu trả lời — hợp lý, không có vấn đề gì.
- Với `method = TEACHER_MANUAL` (Writing/Speaking): `PUT /gradings/{id}` (#50) cần **có sẵn `id`** mới sửa được. Vậy dòng `gradings` gốc được tạo lúc nào?
  - Lúc tạo `submission_modules` (mỗi module tự động có 1 dòng `gradings` PENDING đi kèm)?
  - Hay lúc gọi `#49 POST .../grading/ai-analyze` (server upsert `gradings` nếu chưa có)?

**Cần chốt 1 câu rõ ràng** trước khi code phần AI grading pipeline — quyết định này ảnh hưởng trực tiếp logic của cả #49 và #50.

### 2.4. Thiếu endpoint sửa 1 câu trả lời đã tạo

CỤM 5 chỉ có `POST /submission-modules/{id}/answers` (#43) để tạo answer, không có `PUT /answers/{id}` để sửa.

Nếu học viên chọn đáp án trắc nghiệm rồi đổi ý trước khi bấm nộp cuối (`#40 POST /submissions/{id}/submit`), flow hiện tại chưa rõ xử lý sao:
- Cho phép gọi lại POST → server tự update đè lên answer cũ (match theo `question_id`)?
- Hay cần thêm hẳn `PUT /answers/{id}`?

**Cần hỏi PM/Tùng** 1 câu trước khi đụng code phần submission, tránh vừa code vừa đoán.

### 2.5. `classes.teacher_id` nullable trong khi `assignments` không còn `teacher_id` riêng

Từ V4, `assignments` đã bỏ cột `teacher_id` — giáo viên phụ trách bài tập được suy ra hoàn toàn qua `assignments.class_id → classes.teacher_id`. Nhưng `database_schema_v6_description.md` vẫn để `classes.teacher_id` **không NOT NULL** (nullable).

Nếu 1 lớp chưa gán giáo viên (`teacher_id IS NULL`) mà gọi `#21 POST /classes/{id}/assignments`, hệ thống sẽ không suy ra được "ai là giáo viên của bài tập này" — vô lý vì bài tập không có ai chấm.

**Cần chốt:** chặn tạo `assignments` cho lớp chưa có `teacher_id` ở tầng service, hoặc bắt `classes.teacher_id` phải nhập ngay từ lúc tạo lớp (`#13 POST /classes`).

---

## 3. Đã kiểm tra — không có vấn đề

- **Tổng số khớp:** 16 bảng DB v6 ↔ 62 endpoint API v3 (3 + 8 + 8 + 17 + 11 + 10 + 5 = 62, đúng như công bố).
- **Các thay đổi V4→V5→V6 đều được phản ánh đúng phía API:** bỏ `member_type`/`class_member_type` (#18, #19), bỏ `status`/`ended_at` của `class_members` (rời lớp = xoá cứng, #19), tách lại `correct_answer` khỏi `content` (CỤM 4), bỏ `audio_play_count` (không còn endpoint đếm lượt nghe).
- **Chuỗi CASCADE hợp lý** cho các nhánh dữ liệu bài làm: `assignments → modules → questions` và `submissions → submission_modules → answers → answer_annotations`, `submission_modules → gradings` — khớp với hành vi xoá theo tầng mà API cụm 4, 5, 6 mô tả (xoá module thì kéo theo questions, xoá submission thì kéo theo answers/annotations/gradings).
- **`refresh_tokens`** không cần CRUD riêng — được phục vụ đủ qua 3 endpoint Auth (`login`/`refresh`/`logout`), khớp với vai trò "chỉ phục vụ xác thực" của bảng này.

---

*File này chỉ đối chiếu `api_overview_v3.md` và `database_schema_v6_description.md`, không tham chiếu các bản schema/API cũ hơn.*
