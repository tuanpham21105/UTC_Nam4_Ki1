# Tổng hợp lỗi báo cáo BTL Kiểm thử phần mềm – EnglishHub (Phân hệ Giáo viên)

File kiểm tra: `BTL_KTPM.pdf` (59 trang). Số trang ghi theo số trang in trên báo cáo.

**Phạm vi:** đã kiểm tra toàn bộ phần chữ và các ảnh Excel (Hình 22, 23). Chưa kiểm tra nội dung bên trong các sơ đồ và ảnh Hình 1–21, 24, 25.

---

## 1. Đã sửa so với bản trước

- [x] Hết dính chữ `ExplicitWaittheo` (mục 4.1.1) và `nút LưuCơ chế` (Bảng 8).
- [x] `GRL-021, GRL-022` ở Bảng 11 đã có dấu gạch.
- Rút lại nhận xét cũ: `2³¹` ở Bảng 11 hiển thị đúng chỉ số mũ, không phải lỗi.

---

## 2. Mâu thuẫn số liệu giữa các chương (ưu tiên cao)

| # | Nội dung | Mâu thuẫn | Vị trí |
|---|---|---|---|
| 1 | Số ca API | 134 ca (60 gradings + 74 submissions + PUT) so với chỉ 60 ca | 1.2.3, 2.3.4.3, Bảng 3 so với Chương 3, 4, Kết luận |
| 2 | Số endpoint | 3 endpoint so với chỉ kiểm thử `GET /gradings` | 1.1.3, 2.1.1.2 so với 2.3.2, Chương 3, 4 |
| 3 | Số ca UI tự động | 51 ca Selenium so với 125 ca "tự động kết hợp thủ công" (Excel ghi 125 ca đều tự động) | Chương 1, 2 so với 4.2.1, Hình 22 |
| 4 | Ngưỡng thời gian phản hồi | `< 2000ms` so với `< 500ms` | 1.2.3, 2.3.2 so với 4.1.1 |
| 5 | Trình duyệt | Chrome Headless 1440×1000 so với Edge + Chrome, Headed + Headless | Chương 1, 2, Bảng 3 so với 4.1.1, Kết luận |
| 6 | Ngôn ngữ Selenium | Node.js/JavaScript so với Python (`unittest`); 4.1.1 nhắc `Thread.sleep()`, `time.sleep()` | 1.2.3, 2.3.2, Bảng 3 so với Phụ lục C |
| 7 | Tham số phân trang | `page/size` (biên 10, 20) so với `page/limit` (biên 1, 99, 100, 101) | 2.1.1.2 so với 3.2.2 |
| 8 | Giá trị `status` | 3 giá trị so với 4 giá trị (thêm FAILED) | 2.1.1.2 so với 3.2.2 |
| 9 | Tham số `sort` | Có kiểm thử sort so với mặc định theo grading ID giảm dần, không có sort | 2.1.1.2 so với 3.2.2 |
| 10 | Cấu trúc response | `totalElements`, `totalPages` so với `pagination(page, limit, total)`; 4.1.1 thêm `success` | 2.1.1.2, 3.2.2, 4.1.1 |
| 11 | Độ dài tiêu đề bài tập | 3–255 ký tự so với biên hợp lệ L = 1 đến 255 | 2.1.1.1 so với 3.1.3 |
| 12 | Bộ lọc trạng thái bài tập | Open/Closed/Upcoming so với Đang mở/Đã đóng/Bản nháp | 2.1.1.1 so với 3.1.2 |

---

## 3. Tham chiếu chương và phụ lục sai

Báo cáo chỉ có 4 chương nhưng nhiều chỗ trỏ sang chương khác:

- Mục 1.1.3, 1.2.3, 1.3 nhắc "Chương 5". Nội dung này nằm ở **Chương 2**.
- Mục 2.1.1 nói 21 Use Case "đã trình bày tại Chương 4". Thực tế ở **Chương 1**.
- Mục 3.2.1 nói Actual Result "thuộc Chương 7". Thực tế là **Chương 4**.
- Mục 4.1 và 4.1.2 nói "thiết kế/phân tích tại Chương 6". Thực tế là **Chương 3**.
- Mục 3.2.2 nói "catalog đầy đủ 60 ca tại Phụ lục Chương 6" nhưng **Phụ lục không có catalog này**.
- Mục 1.3 nói Bảng 1 "ánh xạ tới màn hình UI và endpoint API" nhưng bảng **không có cột ánh xạ**.

---

## 4. Lỗi liên quan Defect Log và kết quả kiểm thử

### 4.1. Hình 23 (Excel) mâu thuẫn với Bảng 15 (tr. 49–50) – mới phát hiện

| | Hình 23 (Excel) | Bảng 15 |
|---|---|---|
| Số bug | 8 (BUG-STAGING-01…08) | 7 (BUG-STG-01…07) |
| Bug 03 | Checkbox "Ghi nhớ đăng nhập" không lưu (Minor) | Tìm kiếm không dấu (Minor) |
| Bug 04 | Dropdown lớp không giữ khi F5 (Major) | Thiếu Empty State (Minor) |
| Bug 05 | Ký tự đặc biệt làm rỗng danh sách (Minor) | Thiếu `maxlength="255"` (Major) |
| Bug 06 | Tiêu đề 300 ký tự gây **500 Internal Server Error, Critical** | Lệch múi giờ (Major) |
| Bug 07 | Hạn nộp trước ngày mở không bị chặn (Major) | Zero-width space (Trivial) |
| Bug 08 | Điểm −5 hoặc 15 không báo lỗi Client (SCR-05, Major) | Không có |

Hệ quả:

- Số bug theo màn hình trong Hình 23 là SCR-01: 3, SCR-02: 2, SCR-03: 2, SCR-05: 1. Bảng 13 ghi số ca fail là 2/2/2/0/1.
- BUG-06 trong Hình 23 là lỗi 500 phía backend, nên nhận định "backend vẫn validate" và khuyến nghị chỉ vá 4 lỗi Major (BUG-STG-01, 02, 05, 06) không còn đúng.
- Hình 23 ghi mọi bug đang **Open**, nhưng kết luận vẫn là "ĐẠT NGHIỆM THU".
- Mã ca liên quan trong Hình 23 lệch với các bảng ca kiểm thử:
  - Tiền tố `TC-ASG`, `TC-CRT` so với `TC-ASL`, `TC-TCA` ở Bảng 5, 6.
  - `TC-LOG-VAL-004` được gắn với "mật khẩu để trống", nhưng Bảng 4 mô tả ca này là "trim khoảng trắng email".

### 4.2. Hình 22 (Excel) mâu thuẫn với văn bản (tr. 48)

- Hình ghi cả 125 ca "Tự động", cột Thủ công là "–", trình duyệt "Selenium / Edge". Văn bản nói 51 ca Selenium, Chrome Headless và "kết hợp thủ công".
- Mã màn hình trong hình là `SR_001…`, báo cáo dùng `SCR-01…`.
- Cột phân loại chỉ có UI/Func/Val (24/58/43), không có Security dù các bảng có ca loại Security.

### 4.3. Logic kết quả

- Nhận định "7 ca fail đều thuộc nhóm BVA và Negative Validation" sai. BUG-03 (tìm kiếm không dấu), BUG-04 (Empty State), BUG-06 (múi giờ) trong Bảng 15 không thuộc hai nhóm này.
- Mục 2.3.4.3 yêu cầu Pass P1/P2 ≥ 90% và thực thi đủ 51 UI + 134 API. Chương 4 không báo cáo theo mức ưu tiên nhưng vẫn kết luận "ĐẠT NGHIỆM THU".
- Bảng 14 ghi "Khớp 100% DTO envelope" trong khi mục 3.2.2 nêu `SPEC_CONFLICT` về schema (DTO hiện hành và API v2). Cần giải thích cách xử lý.
- Bảng 14 chia nhóm khác Bảng 10 (tách nhóm ID thành 6 + 4). Tổng vẫn 60 nhưng tên nhóm không khớp.
- GRL-014 và GRL-015 chỉ kiểm nhánh rỗng của FAILED, chưa chứng minh nhánh dương.
- Mục 3.2.2 nói "IDOR GRL-055–060" nhưng GRL-058 là kiểm tra role Student, không phải IDOR.
- Quy trình Defect Triage (PRODUCT_CANDIDATE, API_ACCESS_REVIEW…) ở mục 2.3.5 không được áp dụng vào Defect Log.
- Bảng ưu tiên P3 nhắc "xuất danh sách ra bảng tính" nhưng không có Use Case hay ca kiểm thử nào cho chức năng này.

### 4.4. Phân tích nguyên nhân và mức độ nghiêm trọng

- Phân tích nguyên nhân (`toISOString()`, `String.includes()`, thiếu Formik/Yup) được viết như chắc chắn, trong khi kiểm thử hộp đen không xem được mã nguồn. Nên viết "nhiều khả năng do…".
- BUG-STG-06: lệch 7 tiếng không phải lúc nào cũng thành "lệch một ngày", chỉ xảy ra khi giờ mở bài trước 07:00.
- BUG-STG-01, 02, 05 (thiếu validate Client) xếp Major trong khi backend vẫn validate, có thể chỉ là Minor. Cần giải thích tiêu chí chấm severity.

---

## 5. Lỗi trình bày và chính tả

- **Trang bìa bị lặp 2 lần** (trang 1 và 2 giống hệt nhau).
- Ký tự LaTeX thừa `“‘latex` và `“‘` quanh Bảng 1 (cuối mục 1.3, tr. 11–13).
- URL bị cắt: `/teacher/assignme…` (3.1.2) và `/teacher/assignments/crea…` (3.1.3). Có thể do tràn lề, cần dùng `\url{}` hoặc `\seqsplit`.
- Bảng 6, ca `TC-TCA-UI-001`: URL `/teacher/assignments/create` đè sang cột kế bên.
- Danh mục ảnh và danh mục bảng không có số "Hình N" và "Bảng N". Mục "PHỤ LỤC 55" bị đẩy sang một trang mục lục riêng.
- Bảng 11: các ca GRL-038 đến GRL-041 không được ánh xạ vào hàng nào.
- Tên hệ thống: bìa viết "ENGLISH HUB", nội dung viết "EnglishHub".

---

## 6. Bảo mật và văn phong

- **Lộ thông tin đăng nhập:** Phụ lục C hard-code `"Teacher@123"`, mục 4.1.1 và Phụ lục C ghi email thật `pham.dieu.anh@gmail.com`. Mâu thuẫn với nguyên tắc ở mục 3.2.1 (không ghi token, cookie, dữ liệu nhận dạng thật). Nên thay bằng `<TEACHER_EMAIL>`, `<TEACHER_PASSWORD>` hoặc biến môi trường.
- **Văn phong tự khen:** "Khác với các bài tập lớn mang tính hình thức đơn thuần…", "không chạy theo hình thức", "hoàn thành xuất sắc". Nên dùng số liệu để thể hiện.
- **Số liệu không có căn cứ:** "hơn 106 phần tử giao diện" (Kết luận) không có chỗ nào chứng minh.
- **Kết luận lan man:** đoạn "Nắm vững các cấp độ Unit/Integration/System/Acceptance…" không liên quan đến kết quả dự án.
- **Kiến nghị sai số:** "21 Use Cases của phân hệ Học sinh" (21 là số Use Case của Giáo viên).

---

## 7. Thứ tự nên sửa

1. Chốt một bộ số liệu duy nhất (60 hay 134 API; 51 hay 125 UI; ngôn ngữ; trình duyệt; ngưỡng thời gian phản hồi).
2. Làm Bảng 15 khớp với Hình 23 (hoặc ngược lại). Đồng bộ Bảng 13, Hình 22 và đoạn "Release Readiness", đưa BUG-06 (lỗi 500) vào khuyến nghị.
3. Sửa toàn bộ tham chiếu chương, bỏ trang bìa trùng, xóa `“‘latex`.
4. Che email và mật khẩu, bỏ các câu tự khen.
5. Sửa các lỗi trình bày còn lại.
