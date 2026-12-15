# API Overview — v4

**Phạm vi:** 59 endpoint (bỏ #41, #44, #45 so với v3).
**Schema DB:** v6.

---

## Changelog v3 → v4

| Hạng mục | Thay đổi |
|---|---|
| **#10** | Làm rõ: soft-delete (`is_deleted = true`), bỏ chữ "hoặc" |
| **#32** | Bỏ cụm "nếu là trắc nghiệm" — `correct_answer` luôn có mặt trong response |
| **Changelog B (CỤM 4)** | Sửa endpoint bị ảnh hưởng từ "#34, #36" → "#33, #35" |
| **CỤM 6 — bỏ** | #41 (danh sách modules) — đã nhúng vào #37, #38, #39 |
| **CỤM 6 — bỏ** | #44 (danh sách answers) — đã nhúng vào #42 |
| **CỤM 6 — bỏ** | #45 (xem chi tiết 1 answer) — không cần thiết |
| **#43** | Đổi từ "nộp 1 câu trả lời" → "submit toàn bộ answers của 1 submission_module" (`POST /submission-modules/{id}/submit`) |
| **#46** | Đổi từ upload trực tiếp → server trả về presigned URL, client PUT thẳng lên R2 (`POST /submission-modules/{id}/audio-upload-url`) |
| **#47** | Đổi từ upload trực tiếp → server trả về presigned URL, client PUT thẳng lên R2 (`POST /submission-modules/{id}/document-upload-url`) |

---

## CỤM 1 — AUTH (3 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 1 | `POST /auth/login` | Đăng nhập, trả về `accessToken` + `refreshToken` |
| 2 | `POST /auth/refresh` | Làm mới `accessToken` bằng `refreshToken` |
| 3 | `POST /auth/logout` | Đăng xuất, thu hồi `refreshToken` |

---

## CỤM 2 — USER / ADMIN (8 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 4 | `GET /admin/users` | Danh sách users (phân trang, lọc theo role/status) |
| 5 | `GET /admin/users/{id}` | Xem chi tiết 1 user |
| 6 | `POST /admin/users` | Tạo user mới |
| 7 | `PUT /admin/users/{id}` | Sửa thông tin user |
| 8 | `PUT /admin/users/{id}/password` | Đặt lại mật khẩu user |
| 9 | `PUT /admin/users/{id}/status` | Kích hoạt / khóa tài khoản |
| 10 | `DELETE /admin/users/{id}` | Soft-delete user (`is_deleted = true`) |
| 11 | `GET /users/me` | Xem thông tin tài khoản đang đăng nhập |

---

## CỤM 3 — CLASS (8 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 12 | `GET /classes` | Danh sách lớp (giáo viên xem lớp mình; admin xem tất cả) |
| 13 | `POST /classes` | Tạo lớp mới |
| 14 | `GET /classes/{id}` | Xem chi tiết lớp |
| 15 | `PUT /classes/{id}` | Sửa thông tin lớp |
| 16 | `DELETE /classes/{id}` | Xóa lớp (chặn ở service nếu còn dữ liệu con) |
| 17 | `GET /classes/{id}/members` | Danh sách thành viên trong lớp |
| 18 | `POST /classes/{id}/members` | Thêm học viên vào lớp |
| 19 | `DELETE /classes/{id}/members/{userId}` | Xóa học viên khỏi lớp (xóa cứng `class_members`) |

---

## CỤM 4 — ASSIGNMENT / MODULE / QUESTION (17 endpoint)

> **Changelog B (v5 + v6):** Cập nhật ghi chú CỤM 4 + mô tả endpoint **#33, #35** liên quan `content` / `correct_answer`.

| # | Method + Path | Mô tả |
|---|---|---|
| 20 | `GET /assignments` | Danh sách bài tập (lọc theo lớp, trạng thái, phân trang) |
| 21 | `POST /classes/{id}/assignments` | Tạo bài tập trong lớp |
| 22 | `GET /assignments/{id}` | Xem chi tiết bài tập |
| 23 | `PUT /assignments/{id}` | Sửa bài tập |
| 24 | `DELETE /assignments/{id}` | Xóa bài tập |
| 25 | `PUT /assignments/{id}/status` | Đổi trạng thái bài tập (DRAFT → PUBLISHED / CLOSED) |
| 26 | `GET /assignments/{id}/modules` | Danh sách modules của bài tập |
| 27 | `POST /assignments/{id}/modules` | Thêm module vào bài tập |
| 28 | `GET /modules/{id}` | Xem chi tiết module |
| 29 | `PUT /modules/{id}` | Sửa module |
| 30 | `DELETE /modules/{id}` | Xóa module (cascade xóa questions) |
| 31 | `PUT /modules/{id}/order` | Đổi thứ tự module trong bài tập |
| 32 | `GET /modules/{id}/questions` | Danh sách câu hỏi trong module (kèm `correct_answer`) |
| 33 | `POST /modules/{id}/questions` | Thêm câu hỏi vào module (body gửi `content` + `correct_answer`) |
| 34 | `GET /questions/{id}` | Xem chi tiết câu hỏi (response trả về `correct_answer`) |
| 35 | `PUT /questions/{id}` | Sửa câu hỏi (body gửi lại toàn bộ `correct_answer`) |
| 36 | `DELETE /questions/{id}` | Xóa câu hỏi |

---

## CỤM 5 — SUBMISSION / ANSWER (8 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 37 | `POST /assignments/{id}/submissions` | Bắt đầu 1 lần làm bài |
| 38 | `GET /submissions/{id}` | Xem chi tiết 1 lần làm bài (kèm modules + gradings) |
| 39 | `GET /submissions` | Danh sách lượt làm bài (kèm modules + gradings) |
| 40 | `POST /submissions/{id}/submit` | Nộp bài chính thức |
| 42 | `GET /submission-modules/{id}` | Xem chi tiết 1 module (kèm questions + answers + grading) |
| 43 | `POST /submission-modules/{id}/submit` | Submit toàn bộ answers của 1 module |
| 46 | `POST /submission-modules/{id}/audio-upload-url` | Lấy presigned URL upload ghi âm (Speaking) |
| 47 | `POST /submission-modules/{id}/document-upload-url` | Lấy presigned URL upload bài viết (Writing) |

---

## CỤM 6 — GRADING (10 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 48 | `GET /gradings` | Danh sách gradings (lọc theo submission, module, status) |
| 49 | `POST /submission-modules/{id}/grading/ai-analyze` | Kích hoạt AI phân tích bài làm (Writing / Speaking) |
| 50 | `PUT /gradings/{id}` | Giáo viên chỉnh sửa điểm / feedback |
| 51 | `GET /gradings/{id}` | Xem chi tiết 1 grading |
| 52 | `GET /assignments/{id}/grading-summary` | Tổng quan điểm toàn bài tập (thống kê theo lớp) |
| 53 | `GET /assignments/{id}/grading-progress` | Tiến độ chấm bài của giáo viên |
| 54 | `POST /gradings/{id}/change-logs` | Ghi lại thay đổi điểm (grading_change_logs) |
| 55 | `GET /gradings/{id}/change-logs` | Xem lịch sử thay đổi điểm |
| 56 | `POST /submission-modules/{id}/annotations` | Thêm annotation vào bài làm |
| 57 | `GET /submission-modules/{id}/annotations` | Danh sách annotations của 1 module |

---

## CỤM 7 — STUDENT EVALUATION (5 endpoint)

| # | Method + Path | Mô tả |
|---|---|---|
| 58 | `GET /classes/{id}/evaluations` | Danh sách đánh giá học viên trong lớp |
| 59 | `POST /classes/{id}/evaluations` | Tạo đánh giá học viên |
| 60 | `GET /student-evaluations/{id}` | Xem chi tiết 1 đánh giá |
| 61 | `PUT /student-evaluations/{id}` | Sửa đánh giá |
| 62 | `DELETE /student-evaluations/{id}` | Xóa đánh giá |

---

## Chi tiết CỤM 5 — Submission / Answer

### #37. Bắt đầu 1 lần làm bài

**Method - Path:** `POST /assignments/{id}/submissions`

**Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)

**Body:** *(none)*

Server kiểm tra bài tập đang `PUBLISHED`, trong khoảng `open_at - close_at`, chưa vượt `max_submissions`. Server tự tạo các `submission_modules` tương ứng và 1 `gradings` trạng thái `PENDING` cho mỗi module.

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Tạo lượt làm bài thành công. | `201` | `{ "id": 88, "assignmentId": 5, "attemptNumber": 1, "status": "IN_PROGRESS", "createdAt": "...", "modules": [ { "id": 150, "moduleId": 9, "skill": "LISTENING", "status": "IN_PROGRESS" }, { "id": 151, "moduleId": 10, "skill": "WRITING", "status": "IN_PROGRESS" } ] }` |
| Bài tập chưa `PUBLISHED`, đã đóng, hoặc đã hết lượt nộp. | `400` | `{ "error": "Không thể bắt đầu làm bài tập này lúc này." }` |
| Không tìm thấy bài tập. | `404` | `{ "error": "Không tìm thấy bài tập." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không phải học viên trong lớp. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #38. Xem chi tiết 1 lần làm bài

**Method - Path:** `GET /submissions/{id}`

**Headers:** `Authorization: Bearer <accessToken>`

**Body:** *(none)*

Học viên chỉ xem được bài của mình; giáo viên xem được bài của học viên trong lớp mình. Kèm danh sách `submission_modules` và `gradings` tương ứng.

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Tìm thấy. | `200` | `{ "id": 88, "assignmentId": 5, "studentId": 41, "attemptNumber": 1, "status": "GRADED", "submittedAt": "...", "createdAt": "...", "modules": [ { "id": 150, "moduleId": 9, "skill": "LISTENING", "taskType": "QUIZ", "status": "GRADED", "grading": { "id": 77, "method": "AUTO", "status": "COMPLETED", "finalScore": 8.0, "maxScoreSnapshot": 10.0, "finalFeedback": null } }, { "id": 151, "moduleId": 10, "skill": "WRITING", "taskType": "ESSAY", "status": "GRADED", "grading": { "id": 78, "method": "TEACHER_MANUAL", "status": "COMPLETED", "finalScore": 7.5, "maxScoreSnapshot": 10.0, "aiFeedback": "...", "finalFeedback": "..." } } ] }` |
| Không tìm thấy. | `404` | `{ "error": "Không tìm thấy lượt làm bài." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không có quyền xem. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #39. Danh sách lượt làm bài

**Method - Path:** `GET /submissions?assignmentId={}&studentId={}&status={}&page={}&limit={}`

**Headers:** `Authorization: Bearer <accessToken>`

**Body:** *(none)*

Học viên xem bài làm của mình; giáo viên xem theo bài tập / học viên. Mỗi item kèm `modules` và `gradings` để hiển thị tổng quan kết quả mà không cần gọi thêm request.

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Lấy danh sách thành công. | `200` | `{ "data": [ { "id": 88, "studentId": 41, "attemptNumber": 1, "status": "GRADED", "submittedAt": "...", "modules": [ { "id": 150, "moduleId": 9, "skill": "LISTENING", "taskType": "QUIZ", "status": "GRADED", "grading": { "finalScore": 8.0, "maxScoreSnapshot": 10.0, "status": "COMPLETED" } } ] } ], "pagination": { "page": 1, "limit": 20, "total": 12 } }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #40. Nộp bài chính thức

**Method - Path:** `POST /submissions/{id}/submit`

**Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)

**Body:** *(none)*

Đổi `submissions.status` và tất cả `submission_modules.status` chưa `SUBMITTED` → `SUBMITTED`, set `submitted_at = now()`. Kích hoạt chấm tự động với các module có `method = AUTO` (Quiz): server so khớp `answers.content` với `questions.correct_answer`, tính điểm, cập nhật `gradings.final_score` và `status = COMPLETED`.

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Nộp bài thành công. | `200` | `{ "message": "Nộp bài thành công.", "status": "SUBMITTED", "submittedAt": "..." }` |
| Bài đã được nộp trước đó (status khác `IN_PROGRESS`). | `400` | `{ "error": "Bài làm này đã được nộp." }` |
| Không tìm thấy lượt làm bài. | `404` | `{ "error": "Không tìm thấy lượt làm bài." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không phải bài làm của bạn. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #42. Xem chi tiết 1 phần làm bài (submission_module)

**Method - Path:** `GET /submission-modules/{id}`

**Headers:** `Authorization: Bearer <accessToken>`

**Body:** *(none)*

Xem chi tiết 1 `submission_module` kèm danh sách `questions`, `answers` và `gradings`. Nếu `status = GRADED`, trường `correctAnswer` trong mỗi question sẽ được trả về; ngược lại để `null`. Với module Essay/Speaking (không có câu hỏi), `questions` là mảng rỗng, `answers` chứa thông tin file.

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Tìm thấy — module Quiz, đã chấm. | `200` | `{ "id": 150, "moduleId": 9, "skill": "LISTENING", "taskType": "QUIZ", "status": "GRADED", "grading": { "id": 77, "method": "AUTO", "status": "COMPLETED", "finalScore": 8.0, "maxScoreSnapshot": 10.0, "finalFeedback": null }, "questions": [ { "id": 21, "content": "Which word best describes...?", "questionType": "MULTIPLE_CHOICE", "score": 1.0, "orderIndex": 1, "correctAnswer": { "options": [ { "id": 1, "content": "Option A", "isCorrect": true }, { "id": 2, "content": "Option B", "isCorrect": false } ] } } ], "answers": [ { "id": 340, "questionId": 21, "content": { "selectedOptionIds": [1], "isCorrect": true, "score": 1.0 } } ] }` |
| Tìm thấy — module Essay, đã chấm. | `200` | `{ "id": 151, "moduleId": 10, "skill": "WRITING", "taskType": "ESSAY", "status": "GRADED", "grading": { "id": 78, "method": "TEACHER_MANUAL", "status": "COMPLETED", "finalScore": 7.5, "maxScoreSnapshot": 10.0, "aiFeedback": "Bài viết có cấu trúc tốt...", "finalFeedback": "Cần cải thiện phần kết." }, "questions": [], "answers": [ { "id": 341, "questionId": null, "content": null, "docStorageKey": "submissions/88/module-10/essay.pdf", "docMimeType": "application/pdf", "docUploadStatus": "READY" } ] }` |
| Tìm thấy — module đang làm (chưa graded, không lộ đáp án). | `200` | `{ "id": 150, "moduleId": 9, "skill": "LISTENING", "taskType": "QUIZ", "status": "IN_PROGRESS", "grading": null, "questions": [ { "id": 21, "content": "Which word best describes...?", "questionType": "MULTIPLE_CHOICE", "score": 1.0, "orderIndex": 1, "correctAnswer": null } ], "answers": [ { "id": 340, "questionId": 21, "content": { "selectedOptionIds": [1] } } ] }` |
| Không tìm thấy. | `404` | `{ "error": "Không tìm thấy phần làm bài." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không có quyền xem. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #43. Submit toàn bộ answers của 1 submission_module

**Method - Path:** `POST /submission-modules/{id}/submit`

**Headers:** `Content-Type: application/json`, `Authorization: Bearer <accessToken>` (role=STUDENT)

Chỉ được gọi khi `submission_module.status = IN_PROGRESS` — mỗi module chỉ submit được 1 lần duy nhất. Sau khi submit, server đổi `submission_module.status → SUBMITTED`.

- **Quiz / Short Answer:** truyền mảng `answers` kèm `questionId` và `content`.
- **Essay / Writing:** không truyền `answers` — server tạo 1 `answer` record trống và kiểm tra R2 xem file đã upload chưa (dựa trên key quy ước). Nếu file chưa có trên R2, vẫn tạo answer với `doc_upload_status = UPLOADING`.
- **Speaking / Recording:** tương tự Essay nhưng kiểm tra `audio_storage_key`.

**Body:**

```json
// Quiz / Short Answer
{
  "answers": [
    { "questionId": 21, "content": { "selectedOptionIds": [1] } },
    { "questionId": 22, "content": { "selectedOptionIds": [3] } },
    { "questionId": 23, "content": { "text": "The answer is..." } }
  ]
}

// Essay / Writing — không cần answers, server tự tạo answer record
{}

// Speaking / Recording — không cần answers
{}
```

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Submit thành công. | `200` | `{ "message": "Đã nộp phần làm bài.", "submissionModuleId": 150, "status": "SUBMITTED", "answers": [ { "id": 340, "questionId": 21, "content": { "selectedOptionIds": [1] } } ] }` |
| Module đã được submit trước đó. | `400` | `{ "error": "Phần làm bài này đã được nộp." }` |
| Thiếu answers hoặc sai định dạng content. | `400` | `{ "error": "Nội dung câu trả lời không hợp lệ." }` |
| Không tìm thấy phần làm bài hoặc câu hỏi. | `404` | `{ "error": "Không tìm thấy phần làm bài hoặc câu hỏi." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không có quyền. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #46. Lấy presigned URL upload ghi âm (Speaking)

**Method - Path:** `POST /submission-modules/{id}/audio-upload-url`

**Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)

Client gọi trước khi submit submission_module. Server tạo 1 presigned URL trỏ thẳng lên Cloudflare R2 với key quy ước theo `submissionModuleId`. Client dùng URL này để PUT file âm thanh trực tiếp lên R2. Sau khi upload xong, client gọi `#43` để submit module — server sẽ tự kiểm tra key trên R2.

Ràng buộc: `submission_module` phải thuộc skill `SPEAKING` / task type `RECORDING` và đang `IN_PROGRESS`.

**Body:**
```json
{ "mimeType": "audio/webm" }
```

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Tạo presigned URL thành công. | `200` | `{ "uploadUrl": "https://r2.example.com/submissions/88/module-150/audio.webm?X-Amz-Signature=...", "storageKey": "submissions/88/module-150/audio.webm", "expiresAt": "..." }` |
| Module không thuộc skill Speaking/Recording hoặc đã SUBMITTED. | `400` | `{ "error": "Không thể upload ghi âm cho phần làm bài này." }` |
| Không tìm thấy phần làm bài. | `404` | `{ "error": "Không tìm thấy phần làm bài." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không có quyền. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống hoặc lỗi kết nối R2. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

### #47. Lấy presigned URL upload bài viết (Writing)

**Method - Path:** `POST /submission-modules/{id}/document-upload-url`

**Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)

Tương tự #46 nhưng dành cho module Writing / Essay. Server tạo presigned URL để client PUT file `.docx` hoặc `.pdf` thẳng lên R2. Sau khi upload, client gọi `#43` để submit module.

Ràng buộc: `submission_module` phải thuộc skill `WRITING` / task type `ESSAY` hoặc `REWRITE` và đang `IN_PROGRESS`.

**Body:**
```json
{ "mimeType": "application/pdf" }
```

**Response:**

| Mô tả | Code | Return |
|:---|:---:|:---|
| Tạo presigned URL thành công. | `200` | `{ "uploadUrl": "https://r2.example.com/submissions/88/module-151/essay.pdf?X-Amz-Signature=...", "storageKey": "submissions/88/module-151/essay.pdf", "expiresAt": "..." }` |
| Module không thuộc skill Writing hoặc đã SUBMITTED. | `400` | `{ "error": "Không thể upload tài liệu cho phần làm bài này." }` |
| Định dạng file không được hỗ trợ (không phải `.docx`/`.pdf`). | `400` | `{ "error": "Định dạng file không được hỗ trợ." }` |
| Không tìm thấy phần làm bài. | `404` | `{ "error": "Không tìm thấy phần làm bài." }` |
| Chưa đăng nhập hoặc token không hợp lệ / hết hạn. | `401` | `{ "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn." }` |
| Không có quyền. | `403` | `{ "error": "Bạn không có quyền thực hiện thao tác này." }` |
| Lỗi hệ thống hoặc lỗi kết nối R2. | `500` | `{ "error": "Lỗi máy chủ." }` |

---

## Tổng hợp endpoint — 59 API

| Cụm | # endpoint | Endpoints |
|---|:---:|---|
| CỤM 1 — Auth | 3 | #1 – #3 |
| CỤM 2 — User / Admin | 8 | #4 – #11 |
| CỤM 3 — Class | 8 | #12 – #19 |
| CỤM 4 — Assignment / Module / Question | 17 | #20 – #36 |
| CỤM 5 — Submission / Answer | 8 | #37, #38, #39, #40, #42, #43, #46, #47 |
| CỤM 6 — Grading | 10 | #48 – #57 |
| CỤM 7 — Student Evaluation | 5 | #58 – #62 |
| **Tổng** | **59** | |

---

*File này đối chiếu `database_schema_v6_description.md`. Các vấn đề nghiệp vụ cần chốt trước khi code (DELETE class với FK, luồng tạo gradings, sửa answer trước khi nộp, nullable `classes.teacher_id`) đã được ghi nhận trong `api_overview_v3_review.md` và chưa được giải quyết ở tầng tài liệu — cần chốt ở tầng Service Layer.*
