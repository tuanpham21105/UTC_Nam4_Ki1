# 6. CỤM 5 - SUBMISSION / ANSWER (11 API)

---

## 6.1 #37. API bắt đầu 1 lần làm bài
* **Mô tả:** Học viên tạo 1 attempt mới cho bài tập.  
  * **Kiểm tra:** Bài tập đang `PUBLISHED`, đang trong khoảng `open_at` - `close_at`, chưa vượt `max_submissions`.  
  * **Xử lý:** Server tự tạo kèm các dòng `submission_modules` tương ứng (mỗi module 1 dòng, trạng thái `IN_PROGRESS`) và 1 dòng `gradings` `PENDING` cho mỗi `submission_module`.
* **Method - endpoint:** `POST /assignments/{id}/submissions`
* **Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: tạo lượt làm bài thành công. Code: `201`. | <pre>{\n  "message": "Bắt đầu làm bài.",\n  "submissionId": 88,\n  "attemptNumber": 1\n}</pre> |
| Trả về khi: bài tập chưa `PUBLISHED`, đã đóng, hoặc đã hết lượt nộp cho phép. Code: `400`. | <pre>{\n  "error": "Không thể bắt đầu làm bài tập này lúc này."\n}</pre> |
| Trả về khi: không tìm thấy bài tập. Code: `404`. | <pre>{\n  "error": "Không tìm thấy bài tập."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Chỉ học viên trong lớp mới được làm bài. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.2 #38. API xem chi tiết 1 lần làm bài
* **Mô tả:** Xem thông tin 1 submission.
* **Method - endpoint:** `GET /submissions/{id}`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: tìm thấy. Code: `200`. | <pre>{\n  "id": 88,\n  "assignmentId": 5,\n  "attemptNumber": 1,\n  "status": "IN_PROGRESS"\n}</pre> |
| Trả về khi: không tìm thấy lượt làm bài. Code: `404`. | <pre>{\n  "error": "Không tìm thấy lượt làm bài."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.3 #39. API danh sách bài làm
* **Mô tả:** Học viên xem bài làm của mình; giáo viên xem theo lớp/bài tập/học viên.
* **Method - endpoint:** `GET /submissions?assignmentId={}&studentId={}&status={}&page={}&limit={}`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: lấy danh sách thành công. Code: `200`. | <pre>{\n  "data": [\n    {\n      "id": 88,\n      "studentId": 41,\n      "attemptNumber": 1,\n      "status": "SUBMITTED"\n    }\n  ],\n  "pagination": {\n    "page": 1,\n    "limit": 20,\n    "total": 12\n  }\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.4 #40. API nộp bài chính thức
* **Mô tả:** Đổi status `SUBMITTED`, set `submitted_at = now()`. Với module method = `AUTO` (Reading/Listening), hệ thống chấm tự động ngay: so khớp `answers.content` với `questions.correct_answer`, cộng điểm và cập nhật thẳng `gradings.final_score` + `status = COMPLETED`.
* **Method - endpoint:** `POST /submissions/{id}/submit`
* **Headers:** `Authorization: Bearer <accessToken>` (role=STUDENT)
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: nộp bài thành công. Code: `200`. | <pre>{\n  "message": "Nộp bài thành công.",\n  "status": "SUBMITTED"\n}</pre> |
| Trả về khi: bài đã được nộp trước đó (status khác `IN_PROGRESS`). Code: `400`. | <pre>{\n  "error": "Bài làm này đã được nộp."\n}</pre> |
| Trả về khi: không tìm thấy lượt làm bài. Code: `404`. | <pre>{\n  "error": "Không tìm thấy lượt làm bài."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Không phải bài làm của bạn. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.5 #41. API danh sách phần làm bài theo module
* **Mô tả:** Danh sách `submission_modules` thuộc 1 `submission`.
* **Method - endpoint:** `GET /submissions/{id}/modules`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: lấy danh sách thành công. Code: `200`. | <pre>{\n  "data": [\n    {\n      "id": 150,\n      "moduleId": 9,\n      "status": "SUBMITTED"\n    }\n  ]\n}</pre> |
| Trả về khi: không tìm thấy lượt làm bài. Code: `404`. | <pre>{\n  "error": "Không tìm thấy lượt làm bài."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.6 #42. API xem chi tiết 1 phần làm bài
* **Mô tả:** Xem chi tiết 1 `submission_module` (VD: phần Listening của 1 lượt làm bài).
* **Method - endpoint:** `GET /submission-modules/{id}`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: tìm thấy. Code: `200`. | <pre>{\n  "id": 150,\n  "moduleId": 9,\n  "status": "IN_PROGRESS"\n}</pre> |
| Trả về khi: không tìm thấy phần làm bài. Code: `404`. | <pre>{\n  "error": "Không tìm thấy phần làm bài."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.7 #43. API nộp 1 câu trả lời
* **Mô tả:** Học viên gửi 1 câu trả lời. Hành vi `upsert` theo cặp (`submissionModuleId`, `questionId`) — nếu đã có answer cho câu hỏi này thì server update đè, cho phép đổi đáp án trước khi bấm nộp bài cuối. Với Writing/Speaking tự luận (không gắn câu hỏi cụ thể), `questionId` để trống.
* **Method - endpoint:** `POST /submission-modules/{id}/answers`
* **Headers:** `Content-Type: application/json`, `Authorization: Bearer <accessToken>` (role=STUDENT)
* **Body (raw):**
  * `-questionId<int>` *(bỏ trống nếu Writing/Speaking tự luận)*
  * `-content<json/string><*>`
```json
{
  "questionId": 21,
  "content": {
    "selectedOptionIds": [2]
  }
}
```
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: nộp / cập nhật câu trả lời thành công. Code: `200`. | <pre>{\n  "message": "Đã ghi nhận câu trả lời.",\n  "answerId": 340\n}</pre> |
| Trả về khi: content trống hoặc sai định dạng theo loại câu hỏi. Code: `400`. | <pre>{\n  "error": "Nội dung câu trả lời không hợp lệ."\n}</pre> |
| Trả về khi: không tìm thấy phần làm bài hoặc câu hỏi. Code: `404`. | <pre>{\n  "error": "Không tìm thấy phần làm bài hoặc câu hỏi."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.8 #44. API danh sách câu trả lời trong 1 phần làm bài
* **Mô tả:** Danh sách answers thuộc 1 `submission_module`.
* **Method - endpoint:** `GET /submission-modules/{id}/answers`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: lấy danh sách thành công. Code: `200`. | <pre>{\n  "data": [\n    {\n      "id": 340,\n      "questionId": 21,\n      "content": {\n        "selectedOptionIds": [2]\n      }\n    }\n  ]\n}</pre> |
| Trả về khi: không tìm thấy phần làm bài. Code: `404`. | <pre>{\n  "error": "Không tìm thấy phần làm bài."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.9 #45. API xem chi tiết 1 câu trả lời
* **Mô tả:** Xem 1 answer. Nếu module `AUTO`, kết quả đúng/sai + điểm được nhúng ngay trong content sau khi chấm (theo cấu trúc JSON của schema V6), không cần bảng riêng.
* **Method - endpoint:** `GET /answers/{id}`
* **Headers:** `Authorization: Bearer <accessToken>`
* **Body:** *(none)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: tìm thấy. Code: `200`. | <pre>{\n  "id": 340,\n  "questionId": 21,\n  "content": {\n    "selectedOptionIds": [2],\n    "isCorrect": true,\n    "score": 1.0\n  }\n}</pre> |
| Trả về khi: không tìm thấy câu trả lời. Code: `404`. | <pre>{\n  "error": "Không tìm thấy câu trả lời."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.10 #46. API upload ghi âm (Speaking)
* **Mô tả:** Upload file ghi âm bài nói lên R2, gắn vào 1 answer.
* **Method - endpoint:** `POST /answers/{id}/audio`
* **Headers:** `Content-Type: multipart/form-data`, `Authorization: Bearer <accessToken>` (role=STUDENT)
* **Body (raw):**
  * `-file<binary><*>` *(multipart/form-data — không phải JSON)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: upload thành công. Code: `200`. | <pre>{\n  "message": "Upload ghi âm thành công.",\n  "audioUploadStatus": "PROCESSING"\n}</pre> |
| Trả về khi: answer không thuộc module `SPEAKING` hoặc sai định dạng file. Code: `400`. | <pre>{\n  "error": "Câu trả lời này không hỗ trợ upload ghi âm."\n}</pre> |
| Trả về khi: không tìm thấy câu trả lời. Code: `404`. | <pre>{\n  "error": "Không tìm thấy câu trả lời."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |

---

## 6.11 #47. API upload file bài viết (Writing)
* **Mô tả:** Upload file `.docx`/`.pdf` bài viết lên R2, gắn vào 1 answer.
* **Method - endpoint:** `POST /answers/{id}/document`
* **Headers:** `Content-Type: multipart/form-data`, `Authorization: Bearer <accessToken>` (role=STUDENT)
* **Body (raw):**
  * `-file<binary><*>` *(multipart/form-data — không phải JSON)*
* **Response:**

| Mô tả | Return |
| :--- | :--- |
| Trả về khi: upload thành công. Code: `200`. | <pre>{\n  "message": "Upload tài liệu thành công.",\n  "docUploadStatus": "PROCESSING"\n}</pre> |
| Trả về khi: answer không thuộc module `WRITING` hoặc sai định dạng file (không phải `.docx`/`.pdf`). Code: `400`. | <pre>{\n  "error": "Định dạng file không được hỗ trợ."\n}</pre> |
| Trả về khi: không tìm thấy câu trả lời. Code: `404`. | <pre>{\n  "error": "Không tìm thấy câu trả lời."\n}</pre> |
| Trả về khi: chưa đăng nhập hoặc access token không hợp lệ / đã hết hạn. Code: `401`. | <pre>{\n  "error": "Chưa đăng nhập hoặc phiên đăng nhập đã hết hạn."\n}</pre> |
| Trả về khi: đã đăng nhập nhưng không đủ quyền thực hiện. Code: `403`. | <pre>{\n  "error": "Bạn không có quyền thực hiện thao tác này."\n}</pre> |
| Trả về khi: lỗi hệ thống hoặc lỗi database. Code: `500`. | <pre>{\n  "error": "Lỗi máy chủ."\n}</pre> |