# Đặc tả ca sử dụng

## 1. Tác nhân

Hệ thống gồm có các tác nhân là Học viên, Giáo viên và Quản lý. Quản lý có vai trò quản trị hoạt động của hệ thống, giáo viên có vai trò quản lý lớp học, quản lý học viên trong lớp học, quản lý bài tập của học viên, quản lý bài tập.

## 2. Danh sách ca sử dụng (Use Cases)


| STT | Ca sử dụng                             | Mô tả ngắn                                                                                                                                                                       | Tác nhân                         |
| --- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| 1   | Đăng nhập                             | Người dùng đăng nhập vào hệ thống bằng tài khoản và mật khẩu; hệ thống xác thực thông tin, kiểm tra trạng thái tài khoản và xác định quyền truy cập. | Quản lý, Giáo viên, Học viên |
| 2   | Đăng xuất                             | Người dùng kết thúc phiên đăng nhập hiện tại và đăng xuất khỏi hệ thống.                                                                                          | Quản lý, Giáo viên, Học viên |
| 3   | Quản lý tài khoản cá nhân          | Người dùng xem và cập nhật thông tin cá nhân, mật khẩu và các thông tin liên quan đến tài khoản.                                                                 | Quản lý, Giáo viên, Học viên |
| 4   | Quản lý tài khoản người dùng      | Quản lý trung tâm tạo, cập nhật, xem, khóa/mở khóa tài khoản người dùng.                                                                                              | Quản lý                          |
| 5   | Phân quyền người dùng               | Quản lý trung tâm quản lý gán vai trò cho người dùng.                                                                                                                     | Quản lý                          |
| 6   | Quản lý giáo viên                    | Quản lý trung tâm xem, thêm, cập nhật và quản lý thông tin giáo viên.                                                                                                   | Quản lý                          |
| 7   | Quản lý học viên                     | Quản lý trung tâm quản lý hồ sơ, tài khoản, trạng thái và thông tin cơ bản của học viên.                                                                          | Quản lý                          |
| 8   | Quản lý lớp học                      | Quản lý trung tâm tạo, cập nhật, xem, đóng/mở lớp học và quản lý giáo viên phụ trách lớp.                                                                        | Quản lý                          |
| 9   | Quản lý thành viên lớp học         | Quản lý trung tâm hoặc giáo viên thêm, xóa và quản lý danh sách học viên thuộc lớp học.                                                                            | Quản lý, Giáo viên             |
| 10  | Xem danh sách lớp học                 | Giáo viên hoặc học viên xem danh sách các lớp học mà mình được phân công hoặc tham gia.                                                                            | Giáo viên, Học viên            |
| 11  | Quản lý bài tập                      | Giáo viên xem, tìm kiếm, lọc, chỉnh sửa, xóa và quản lý các bài tập theo lớp học và kỹ năng.                                                                     | Giáo viên                        |
| 12  | Tạo bài tập                           | Giáo viên tạo bài tập, thiết lập nội dung, câu hỏi, đáp án, kỹ năng, điểm số, thời gian, số lần làm và các yêu cầu làm bài.                             | Giáo viên                        |
| 13  | Mở bài tập                            | Giáo viên mở bài tập để học viên có thể truy cập và thực hiện.                                                                                                       | Giáo viên                        |
| 14  | Khóa bài tập                          | Giáo viên khóa bài tập để ngăn học viên tiếp tục làm hoặc nộp bài.                                                                                                  | Giáo viên                        |
| 15  | Xem bài tập                            | Học viên xem danh sách, nội dung, đề bài, thời hạn, trạng thái và các yêu cầu của bài tập được giao.                                                           | Học viên                         |
| 16  | Làm bài tập viết                     | Học viên đọc đề bài, nhập nội dung bài viết, chỉnh sửa, lưu bài và hoàn thành phần trả lời của kỹ năng Viết.                                               | Học viên                         |
| 17  | Làm bài tập nói                      | Học viên thực hiện bài Nói bằng cách ghi âm, nghe lại, ghi âm lại nếu cần và hoàn thành phần trả lời.                                                           | Học viên                         |
| 18  | Làm bài tập đọc                     | Học viên đọc nội dung, thực hiện các dạng câu hỏi và nhập/chọn đáp án cho bài tập Đọc.                                                                         | Học viên                         |
| 19  | Làm bài tập nghe                      | Học viên nghe nội dung âm thanh, thực hiện các câu hỏi và nhập/chọn đáp án cho bài tập Nghe.                                                                       | Học viên                         |
| 20  | Xem lại bài làm                       | Học viên xem lại bài làm của bản thân.                                                                                                                                      | Học viên                         |
| 21  | Nộp bài tập                           | Học viên xác nhận và nộp bài làm.                                                                                                                                           | Học viên                         |
| 22  | Quản lý lần làm và làm lại bài   | Học viên theo dõi số lần làm, lịch sử các lần nộp và làm lại bài.                                                                                                    | Học viên                         |
| 23  | Xem trạng thái bài làm               | Học viên theo dõi trạng thái bài làm như chưa làm, đang làm, đã nộp, đang chấm, đã chấm.                                                                        | Học viên                         |
| 24  | Chấm bài thủ công                    | Giáo viên xem bài làm, chấm điểm, nhận xét và xác nhận kết quả chấm.                                                                                                 | Giáo viên                        |
| 25  | Hỗ trợ chấm chữa bài viết bằng AI | AI phân tích, nhận xét, đưa ra điểm và đề xuất sửa lỗi cho bài làm.                                                                                                 | Giáo viên                        |
| 26  | Hỗ trợ chấm chữa bài nói bằng AI  | AI phân tích, nhận xét, đưa ra kết quả đề xuất.                                                                                                                          | Giáo viên                        |
| 27  | Chấm bài đọc                         | Hệ thống tự động đối chiếu đáp án của bài Đọc, xác định câu đúng/sai và tính điểm; Giáo viên xác nhận kết quả.                                       | Hệ thống, Giáo viên            |
| 28  | Chấm bài nghe                          | Hệ thống tự động đối chiếu đáp án của bài Nghe, xác định câu đúng/sai và tính điểm; Giáo viên xác nhận kết quả.                                        | Hệ thống, Giáo viên            |
| 29  | Xem điểm số                           | Giáo viên hoặc học viên xem điểm của các bài tập, điểm theo kỹ năng và kết quả học tập đã được công bố.                                                  | Giáo viên, Học viên            |
| 30  | Quản lý điểm số                     | Giáo viên xem và quản lý điểm số của học viên trong lớp; hệ thống lưu lại lịch sử thay đổi điểm.                                                              | Giáo viên                        |
| 31  | Xem kết quả học tập                  | Học viên theo dõi kết quả học tập tổng quan và kết quả theo từng bài tập, kỹ năng hoặc lớp học.                                                                  | Học viên                         |
| 32  | Xem bài chữa                           | Học viên xem đáp án, câu trả lời của mình, lỗi sai, nhận xét của giáo viên/AI, hướng dẫn sửa và các nội dung chữa bài sau khi được chấm.               | Học viên                         |
| 33  | Xem và đánh giá kết quả học viên | Giáo viên xem điểm số, bài làm, kết quả theo từng kỹ năng và đưa ra nhận xét, đánh giá về năng lực của học viên.                                          | Giáo viên                        |
| 34  | Theo dõi tiến độ học tập           | Giáo viên theo dõi tình trạng làm bài, tỷ lệ hoàn thành, bài chưa nộp, điểm số và tiến độ của học viên theo từng kỹ năng.                                | Giáo viên                        |
| 35  | Xem báo cáo và thống kê học tập   | Quản trị viên xem Dashboard tổng thể, theo dõi các chỉ số về lớp học, bài nộp và phổ điểm học viên.                                                             | Quản lý                          |

## 3. Đặc tả chi tiết các ca sử dụng

### UC001 - Đăng nhập

- **Tác nhân:** Quản lý, Giáo viên, Học viên.
- **Mục tiêu:** Xác thực danh tính người dùng và điều hướng vào không gian làm việc tương ứng với vai trò.
- **Mô tả:** Người dùng cung cấp thông tin đăng nhập (tên tài khoản/email và mật khẩu) để truy cập hệ thống.
- **Yêu cầu liên quan:** Quy định về bảo mật xác thực và phân quyền tài khoản người dùng.
- **Tiền điều kiện:** Người dùng có tài khoản đang ở trạng thái hoạt động trên hệ thống.

**Dòng sự kiện chính:**

1. Người dùng truy cập trang đăng nhập và nhập thông tin tài khoản, mật khẩu.
2. Người dùng nhấn nút xác nhận đăng nhập.
3. Hệ thống kiểm tra tính hợp lệ của định dạng dữ liệu đầu vào.
4. Hệ thống xác thực thông tin tài khoản và kiểm tra trạng thái kích hoạt của tài khoản.
5. Hệ thống khởi tạo phiên làm việc, cấp quyền truy cập theo vai trò (Quản lý, Giáo viên, hoặc Học viên).
6. Hệ thống chuyển hướng người dùng đến trang chủ/bảng điều khiển tương ứng với vai trò.

**Dòng sự kiện phụ (ngoại lệ):**

- *Dữ liệu không hợp lệ hoặc sai thông tin*: Hệ thống hiển thị thông báo lỗi tài khoản hoặc mật khẩu không chính xác và yêu cầu người dùng nhập lại.
- *Tài khoản bị khóa*: Hệ thống thông báo tài khoản đang bị tạm khóa và từ chối cấp quyền truy cập.

**Hậu điều kiện:** Phiên đăng nhập được thiết lập thành công, người dùng ở trạng thái đã xác thực.

---

### UC002 - Đăng xuất

- **Tác nhân:** Quản lý, Giáo viên, Học viên.
- **Mục tiêu:** Kết thúc phiên làm việc an toàn của người dùng hiện tại trên hệ thống.
- **Mô tả:** Người dùng yêu cầu hủy phiên đăng nhập, hệ thống thu hồi quyền truy cập và đưa người dùng về trang đăng nhập.
- **Yêu cầu liên quan:** Quy chuẩn an toàn phiên làm việc.
- **Tiền điều kiện:** Người dùng đang trong trạng thái đăng nhập hợp lệ.

**Dòng sự kiện chính:**

1. Người dùng chọn chức năng Đăng xuất trên giao diện cá nhân.
2. Hệ thống tiếp nhận yêu cầu và tiến hành hủy phiên làm việc hiện tại.
3. Hệ thống xóa thông tin xác thực lưu trữ trên trình duyệt của người dùng.
4. Hệ thống điều hướng người dùng về trang đăng nhập và hiển thị thông báo đăng xuất thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Phiên làm việc đã hết hạn trước đó*: Hệ thống tự động chuyển hướng người dùng về trang đăng nhập.

**Hậu điều kiện:** Phiên làm việc bị vô hiệu hóa hoàn toàn, người dùng không thể thực hiện các thao tác yêu cầu xác thực.

---

### UC003 - Quản lý tài khoản cá nhân

- **Tác nhân:** Quản lý, Giáo viên, Học viên.
- **Mục tiêu:** Xem thông tin tài khoản và cập nhật hồ sơ cá nhân, đổi mật khẩu.
- **Mô tả:** Cho phép người dùng theo dõi thông tin cá nhân và cập nhật họ tên, liên hệ hoặc thay đổi mật khẩu.
- **Yêu cầu liên quan:** Quy định về bảo mật thông tin tài khoản người dùng.
- **Tiền điều kiện:** Người dùng đã đăng nhập vào hệ thống.

**Dòng sự kiện chính:**

1. Người dùng điều hướng đến mục Tài khoản cá nhân / Hồ sơ.
2. Hệ thống tải và hiển thị thông tin chi tiết hiện tại của người dùng.
3. Người dùng chọn chỉnh sửa thông tin (họ tên, liên hệ) hoặc đổi mật khẩu.
4. Người dùng nhập dữ liệu mới và nhấn Lưu thay đổi.
5. Hệ thống kiểm tra tính hợp lệ của dữ liệu (và kiểm tra mật khẩu cũ nếu thực hiện đổi mật khẩu).
6. Hệ thống cập nhật thông tin tài khoản và thông báo kết quả thành công cho người dùng.

**Dòng sự kiện phụ (ngoại lệ):**

- *Mật khẩu cũ không chính xác hoặc mật khẩu mới không đạt chuẩn*: Hệ thống báo lỗi và giữ nguyên form nhập.

**Hậu điều kiện:** Thông tin hồ sơ cá nhân hoặc mật khẩu mới được cập nhật thành công.

---

### UC004 - Quản lý tài khoản người dùng

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Quản lý tập trung danh sách tài khoản toàn hệ thống (tạo mới, cập nhật, khóa/mở khóa).
- **Mô tả:** Quản lý thực hiện tra cứu danh sách người dùng, thêm tài khoản mới, chỉnh sửa thông tin cơ bản hoặc mở/khóa tài khoản.
- **Yêu cầu liên quan:** Chính sách quản trị người dùng trung tâm.
- **Tiền điều kiện:** Quản lý đã đăng nhập với vai trò Quản lý.

**Dòng sự kiện chính:**

1. Quản lý truy cập trang Quản lý tài khoản người dùng.
2. Hệ thống hiển thị danh sách người dùng kèm bộ lọc và ô tìm kiếm.
3. Quản lý thực hiện một trong các thao tác:
4. - Tạo tài khoản mới: Nhập thông tin tài khoản, vai trò ban đầu, xác nhận tạo.
5. - Sửa tài khoản: Chọn tài khoản, chỉnh sửa thông tin, xác nhận lưu.
6. - Khóa/Mở khóa: Chọn tài khoản và thay đổi trạng thái kích hoạt.
7. Hệ thống kiểm tra dữ liệu và cập nhật trạng thái tài khoản vào cơ sở dữ liệu.
8. Hệ thống thông báo thao tác thành công và làm mới danh sách hiển thị.

**Dòng sự kiện phụ (ngoại lệ):**

- *Thông tin tài khoản bị trùng lặp (email/username)*: Hệ thống báo lỗi trùng lặp và yêu cầu đổi thông tin.
- *Quản lý hủy thao tác*: Hệ thống đóng biểu mẫu và giữ nguyên trạng thái ban đầu.

**Hậu điều kiện:** Danh sách tài khoản người dùng được cập nhật tương ứng với thao tác của Quản lý.

---

### UC005 - Phân quyền người dùng

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Gán hoặc điều chỉnh vai trò cho các tài khoản trong hệ thống.
- **Mô tả:** Quản lý lựa chọn tài khoản và phân quyền tương ứng (Quản lý, Giáo viên, Học viên) để kiểm soát quyền truy cập tài nguyên.
- **Yêu cầu liên quan:** Mô hình kiểm soát truy cập dựa trên vai trò (RBAC).
- **Tiền điều kiện:** Quản lý đã đăng nhập và tài khoản cần phân quyền đang tồn tại trên hệ thống.

**Dòng sự kiện chính:**

1. Quản lý truy cập khu vực Phân quyền / Quản lý vai trò người dùng.
2. Quản lý tìm kiếm và chọn người dùng cần thay đổi quyền.
3. Hệ thống hiển thị thông tin vai trò hiện tại của người dùng.
4. Quản lý chọn vai trò mới cho tài khoản.
5. Quản lý xác nhận thay đổi vai trò.
6. Hệ thống ghi nhận thay đổi và áp dụng vai trò mới cho tài khoản.
7. Hệ thống thông báo kết quả phân quyền thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Quản lý tự tước quyền quản trị tối cao của chính mình*: Hệ thống đưa ra cảnh báo ngăn chặn và từ chối thao tác nếu không hợp lệ.

**Hậu điều kiện:** Quyền hạn của tài khoản được cập nhật và có hiệu lực ngay trong các phiên làm việc tiếp theo.

---

### UC006 - Quản lý giáo viên

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Quản lý hồ sơ, chuyên môn và thông tin hoạt động của đội ngũ giáo viên.
- **Mô tả:** Quản lý xem danh sách giáo viên, thêm mới hồ sơ giáo viên, chỉnh sửa thông tin chuyên môn.
- **Yêu cầu liên quan:** Quy trình quản lý nhân sự giảng dạy.
- **Tiền điều kiện:** Quản lý đã đăng nhập vào hệ thống.

**Dòng sự kiện chính:**

1. Quản lý chọn chức năng Quản lý giáo viên.
2. Hệ thống hiển thị danh sách giáo viên kèm thông tin tóm tắt và bộ lọc tìm kiếm.
3. Quản lý thực hiện thao tác (Thêm giáo viên mới, Cập nhật thông tin giảng dạy, hoặc Khóa/Mở khóa trạng thái hoạt động).
4. Hệ thống kiểm tra tính hợp lệ của dữ liệu nhập.
5. Hệ thống lưu trữ thông tin giáo viên và thông báo kết quả xử lý thành công.
6. Danh sách giáo viên được đồng bộ hiển thị mới.

**Dòng sự kiện phụ (ngoại lệ):**

- *Thiếu dữ liệu bắt buộc hoặc trùng thông tin liên lạc*: Hệ thống đánh dấu trường lỗi và yêu cầu bổ sung.

**Hậu điều kiện:** Thông tin hồ sơ giáo viên được tạo mới hoặc cập nhật chính xác.

---

### UC007 - Quản lý học viên

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Quản lý hồ sơ, thông tin học tập và trạng thái tài khoản của học viên.
- **Mô tả:** Cho phép Quản lý tìm kiếm học viên, xem chi tiết lý lịch học tập, tạo mới học viên hoặc cập nhật thông tin cá nhân.
- **Yêu cầu liên quan:** Quy trình quản trị học viên của trung tâm.
- **Tiền điều kiện:** Quản lý đã đăng nhập với vai trò Quản lý.

**Dòng sự kiện chính:**

1. Quản lý truy cập giao diện Quản lý học viên.
2. Hệ thống hiển thị danh sách học viên cùng các tùy chọn tìm kiếm và lọc.
3. Quản lý chọn thêm mới học viên hoặc chọn một học viên để sửa thông tin.
4. Quản lý nhập/sửa các thông tin cần thiết và xác nhận lưu.
5. Hệ thống xác thực tính hợp lệ của dữ liệu và ghi nhận vào hệ thống.
6. Hệ thống hiển thị thông báo hoàn thành và làm mới danh sách học viên.

**Dòng sự kiện phụ (ngoại lệ):**

- *Dữ liệu mã học viên hoặc email đã tồn tại*: Hệ thống báo lỗi trùng lặp và không lưu thay đổi.

**Hậu điều kiện:** Hồ sơ học viên được cập nhật hoặc khởi tạo thành công trong hệ thống.

---

### UC008 - Quản lý lớp học

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Tạo mới, chỉnh sửa, đóng/mở lớp học và phân công giáo viên phụ trách.
- **Mô tả:** Quản lý thiết lập các lớp học mới, gán giáo viên đứng lớp, cấu hình thời gian đào tạo và thay đổi trạng thái hoạt động của lớp.
- **Yêu cầu liên quan:** Quy chế tổ chức và vận hành lớp học.
- **Tiền điều kiện:** Quản lý đã đăng nhập vào hệ thống.

**Dòng sự kiện chính:**

1. Quản lý mở trang Quản lý lớp học.
2. Hệ thống hiển thị danh sách lớp học hiện có kèm trạng thái (Đang mở, Đã kết thúc).
3. Quản lý thực hiện hành động: Tạo lớp mới, Sửa thông tin lớp, Phân công giáo viên phụ trách, hoặc Đóng/Mở lớp.
4. Hệ thống kiểm tra thông tin lớp học và giáo viên phụ trách được chỉ định.
5. Hệ thống lưu thông tin lớp học và cập nhật trạng thái hoạt động.
6. Hệ thống phản hồi kết quả thành công và hiển thị lớp học trên danh sách.

**Dòng sự kiện phụ (ngoại lệ):**

- *Giáo viên được phân công không hợp lệ hoặc không khả dụng*: Hệ thống đưa ra cảnh báo để Quản lý chọn giáo viên khác.

**Hậu điều kiện:** Lớp học được tạo hoặc cập nhật trạng thái thành công, thông tin liên kết giáo viên được ghi nhận.

---

### UC009 - Quản lý thành viên lớp học

- **Tác nhân:** Quản lý, Giáo viên.
- **Mục tiêu:** Thêm, xóa học viên trong danh sách của một lớp học cụ thể.
- **Mô tả:** Cho phép người phụ trách lớp hoặc Quản lý quản lý danh sách học viên thuộc lớp, phục vụ giao bài tập.
- **Yêu cầu liên quan:** Quy định biên chế lớp học.
- **Tiền điều kiện:** Lớp học đã được tạo và tác nhân có quyền quản lý lớp học đó.

**Dòng sự kiện chính:**

1. Tác nhân truy cập vào chi tiết một lớp học và chọn mục Thành viên lớp.
2. Hệ thống hiển thị danh sách học viên hiện đang tham gia lớp.
3. Tác nhân thực hiện thao tác thêm học viên mới vào lớp hoặc xóa học viên khỏi lớp.
4. Tác nhân xác nhận hành động thay đổi danh sách thành viên.
5. Hệ thống kiểm tra sĩ số, tính hợp lệ của tài khoản học viên và cập nhật danh sách.
6. Hệ thống thông báo kết quả cập nhật thành viên thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Học viên đã có sẵn trong lớp*: Hệ thống thông báo học viên đã tham gia và bỏ qua lượt thêm.
- *Xóa thành viên khỏi lớp*: Hệ thống yêu cầu xác nhận trước khi xóa nhằm tránh thao tác nhầm lẫn.

**Hậu điều kiện:** Danh sách thành viên của lớp học được cập nhật chính xác.

---

### UC010 - Xem danh sách lớp học

- **Tác nhân:** Giáo viên, Học viên.
- **Mục tiêu:** Tra cứu và truy cập nhanh vào các lớp học mà người dùng đang tham gia hoặc phụ trách.
- **Mô tả:** Giáo viên theo dõi các lớp mình phụ trách giảng dạy; Học viên theo dõi các lớp mình đang theo học kèm thông tin cơ bản của lớp.
- **Yêu cầu liên quan:** Giao diện điều hướng khóa học và lớp học.
- **Tiền điều kiện:** Người dùng đã đăng nhập vào hệ thống.

**Dòng sự kiện chính:**

1. Người dùng chọn mục Danh sách lớp học trên thanh điều hướng.
2. Hệ thống truy vấn các lớp học có gắn với tài khoản của người dùng.
3. Hệ thống hiển thị danh sách các lớp học kèm tên lớp, giáo viên phụ trách, sĩ số và trạng thái.
4. Người dùng có thể lọc hoặc chọn một lớp học để chuyển vào trang chi tiết lớp học đó.

**Dòng sự kiện phụ (ngoại lệ):**

- *Người dùng chưa thuộc lớp học nào*: Hệ thống hiển thị thông báo chưa có lớp học và gợi ý liên hệ người phụ trách.

**Hậu điều kiện:** Người dùng nắm bắt được danh sách lớp học và có thể tiếp tục chọn lớp để xem và thao tác chi tiết.

---

### UC011 - Quản lý bài tập

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Theo dõi, tìm kiếm, phân loại và quản lý toàn bộ bài tập của lớp học theo các kỹ năn.
- **Mô tả:** Giáo viên xem danh sách các bài tập đã tạo, lọc theo kỹ năng (Nghe, Nói, Đọc, Viết) hoặc trạng thái bài tập, thực hiện sửa/khóa/xóa bài tập.
- **Yêu cầu liên quan:** Quy trình quản lý học liệu và bài kiểm tra.
- **Tiền điều kiện:** Giáo viên đã đăng nhập và được phân công phụ trách lớp học.

**Dòng sự kiện chính:**

1. Giáo viên mở trang Quản lý bài tập trong lớp học phụ trách.
2. Hệ thống tải danh sách các bài tập hiện có cùng thông tin tổng quan (tiêu đề, kỹ năng, hạn nộp, trạng thái).
3. Giáo viên áp dụng bộ lọc (kỹ năng, trạng thái mở/đóng) hoặc từ khóa tìm kiếm.
4. Hệ thống lọc và hiển thị kết quả tương ứng.
5. Giáo viên có thể chọn thao tác quản trị cụ thể.

**Dòng sự kiện phụ (ngoại lệ):**

- *Xóa bài tập đã có học viên nộp*: Hệ thống cảnh báo về việc ảnh hưởng đến dữ liệu bài làm của học viên và yêu cầu xác nhận kỹ.

**Hậu điều kiện:** Trạng thái và danh mục bài tập trong lớp được quản lý đồng bộ.

---

### UC012 - Tạo bài tập

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Khởi tạo bài tập mới với đầy đủ đề bài, câu hỏi, tài liệu đính kèm, thang điểm và số lần làm bài.
- **Mô tả:** Giáo viên thiết lập bài tập cho một hoặc nhiều kỹ năng tiếng Anh, cài đặt thời hạn nộp, số lần làm bài tối đa và nội dung câu hỏi/đáp án.
- **Yêu cầu liên quan:** Tiêu chuẩn cấu trúc bài kiểm tra đánh giá năng lực ngôn ngữ.
- **Tiền điều kiện:** Giáo viên có quyền tạo nội dung trong lớp học.

**Dòng sự kiện chính:**

1. Giáo viên nhấn nút Tạo bài tập mới tại giao diện quản lý bài tập.
2. Giáo viên nhập thông tin chung: tiêu đề, mô tả, lớp học áp dụng, thời hạn hoàn thành, số lần làm bài.
3. Giáo viên cấu hình nội dung theo kỹ năng (soạn câu hỏi, tải tệp âm thanh, đoạn văn đọc, hoặc đề bài viết/nói).
4. Giáo viên thiết lập thang điểm, câu hỏi, đáp án (nếu có trắc nghiệm/điền từ).
5. Giáo viên nhấn Lưu bài tập (ở dạng bản nháp hoặc xuất bản).
6. Hệ thống xác thực tính hợp lệ của nội dung đề bài và lưu vào cơ sở dữ liệu.
7. Hệ thống thông báo tạo bài tập thành công và quay lại danh sách bài tập.

**Dòng sự kiện phụ (ngoại lệ):**

- *Thiếu các trường thông tin bắt buộc hoặc file đính kèm quá dung lượng*: Hệ thống hiển thị cảnh báo lỗi cụ thể để giáo viên khắc phục.

**Hậu điều kiện:** Bài tập mới được ghi nhận vào hệ thống và sẵn sàng để học viên tiếp cận theo thiết lập.

---

### UC013 - Mở bài tập

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Chuyển trạng thái bài tập sang Mở để học viên có thể nhìn thấy và bắt đầu làm bài.
- **Mô tả:** Cho phép giáo viên phát hành bài tập tới học viên trong lớp.
- **Yêu cầu liên quan:** Quy chế giao nhận bài tập.
- **Tiền điều kiện:** Bài tập đã được tạo thành công và đang ở trạng thái Nháp hoặc Đang đóng.

**Dòng sự kiện chính:**

1. Giáo viên tìm bài tập cần mở trong danh sách bài tập của lớp.
2. Giáo viên chọn chức năng Mở bài tập (hoặc Xuất bản).
3. Hệ thống hiển thị hộp thoại xác nhận.
4. Giáo viên xác nhận mở bài tập.
5. Hệ thống cập nhật trạng thái bài tập sang trạng thái Mở/Hoạt động.
6. Hệ thống hiển thị thông báo đã mở bài tập thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Hạn nộp bài đã qua so với thời điểm hiện tại*: Hệ thống yêu cầu cập nhật lại hạn nộp mới trước khi cho phép mở.

**Hậu điều kiện:** Học viên trong lớp có thể xem đề và tham gia làm bài tập này.

---

### UC014 - Khóa bài tập

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Tạm dừng hoặc khóa bài tập để ngăn chặn học viên tiếp tục nộp mới.
- **Mô tả:** Giáo viên chủ động đóng bài tập khi hết hạn hoặc khi cần tạm khóa.
- **Yêu cầu liên quan:** Quy tắc kết thúc thời gian nộp bài.
- **Tiền điều kiện:** Bài tập đang ở trạng thái Mở.

**Dòng sự kiện chính:**

1. Giáo viên chọn bài tập đang mở cần khóa.
2. Giáo viên kích hoạt thao tác Khóa bài tập.
3. Hệ thống yêu cầu giáo viên xác nhận hành động khóa.
4. Giáo viên bấm xác nhận khóa.
5. Hệ thống chuyển đổi trạng thái bài tập thành Đã khóa / Đã đóng.
6. Hệ thống cập nhật trạng thái trên giao diện và ngừng tiếp nhận bài nộp mới từ học viên.

**Dòng sự kiện phụ (ngoại lệ):**

- *Giáo viên hủy xác nhận*: Hệ thống giữ nguyên trạng thái mở của bài tập.

**Hậu điều kiện:** Bài tập bị khóa, học viên không thể tiếp tục gửi bài làm mới.

---

### UC015 - Xem bài tập

- **Tác nhân:** Học viên.
- **Mục tiêu:** Nắm bắt thông tin chi tiết, yêu cầu, thời hạn và nội dung bài tập được giao.
- **Mô tả:** Học viên duyệt danh sách bài tập của lớp, xem đề bài, thang điểm, thời gian làm bài và số lần làm bài còn lại.
- **Yêu cầu liên quan:** Quy định làm bài kiểm tra trực tuyến.
- **Tiền điều kiện:** Học viên đã tham gia lớp học và bài tập đang ở trạng thái cho phép truy cập.

**Dòng sự kiện chính:**

1. Học viên mở danh sách bài tập của lớp học.
2. Học viên chọn bài tập cần theo dõi.
3. Hệ thống kiểm tra quyền truy cập và trạng thái của bài tập.
4. Hệ thống hiển thị thông tin chi tiết: tên bài, hạn nộp, các kỹ năng cần thực hiện và lịch sử nộp bài trước đó (nếu có).
5. Học viên nắm thông tin và sẵn sàng chọn bắt đầu làm bài.

**Dòng sự kiện phụ (ngoại lệ):**

- *Bài tập đã bị khóa hoặc chưa được mở*: Hệ thống chỉ hiển thị thông tin tổng quan và thông báo không cho phép làm bài.

**Hậu điều kiện:** Học viên nắm rõ yêu cầu bài tập và có thể chuyển tiếp sang thao tác làm bài.

---

### UC016 - Làm bài tập viết

- **Tác nhân:** Học viên.
- **Mục tiêu:** Đọc yêu cầu bài viết và thực hiện nội dung câu trả lời kỹ năng Viết.
- **Mô tả:** Học viên nhập nội dung đoạn văn/bài luận theo chủ đề yêu cầu hoặc đính kèm tài liệu văn bản theo quy định.
- **Yêu cầu liên quan:** Tiêu chuẩn kiểm tra kỹ năng Writing.
- **Tiền điều kiện:** Học viên đã mở bài tập có phần kỹ năng Viết và bài tập còn hạn nộp.

**Dòng sự kiện chính:**

1. Học viên truy cập vào phần bài tập Viết.
2. Hệ thống hiển thị đề bài, số từ yêu cầu (word count limit) và khung soạn thảo.
3. Học viên nhập nội dung bài viết vào khung văn bản hoặc tải lên tệp tài liệu bài viết.
4. Học viên rà soát nội dung và nhấn Lưu câu trả lời kỹ năng Viết.
5. Hệ thống lưu trữ dữ liệu văn bản làm bài và xác nhận lưu thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Nội dung bài viết vượt quá dung lượng quy định hoặc tệp tải lên sai định dạng*: Hệ thống hiển thị thông báo lỗi để học viên chỉnh sửa.

**Hậu điều kiện:** Nội dung bài viết được lưu trữ trong bài làm của học viên.

---

### UC017 - Làm bài tập nói

- **Tác nhân:** Học viên.
- **Mục tiêu:** Thực hiện phần thi kỹ năng Nói thông qua ghi âm trực tiếp hoặc tải tệp âm thanh.
- **Mô tả:** Học viên đọc đề bài nói, thực hiện thu âm câu trả lời, nghe lại kiểm tra chất lượng và lưu phần trả lời kỹ năng Nói.
- **Yêu cầu liên quan:** Tiêu chuẩn kiểm tra kỹ năng Speaking.
- **Tiền điều kiện:** Thiết bị của học viên có micro hoạt động và được cấp quyền truy cập trình duyệt.

**Dòng sự kiện chính:**

1. Học viên mở phần bài tập kỹ năng Nói.
2. Hệ thống hiển thị đề bài, công cụ ghi âm.
3. Học viên ghi âm trực tiếp trên trình duyệt.
4. Học viên nghe lại bản ghi âm để đánh giá độ rõ ràng của âm thanh.
5. Học viên xác nhận lưu bản ghi âm cho câu hỏi.
6. Hệ thống tải tệp âm thanh lên hệ thống lưu trữ và liên kết vào bài làm của học viên.

**Dòng sự kiện phụ (ngoại lệ):**

- *Học viên chưa hài lòng với bản thu*: Chọn hủy bản ghi tạm và thực hiện ghi âm lại từ bước 3.
- *Trình duyệt chưa cấp quyền micro*: Hệ thống nhắc nhở cấp quyền truy cập micro cho trang web.

**Hậu điều kiện:** Tệp ghi âm bài nói được lưu trữ thành công và liên kết vào bài nộp.

---

### UC018 - Làm bài tập đọc

- **Tác nhân:** Học viên.
- **Mục tiêu:** Đọc hiểu đoạn văn bản và chọn/nhập đáp án cho các câu hỏi kỹ năng Đọc.
- **Mô tả:** Học viên đọc văn bản ngữ liệu và thao tác với các dạng bài trắc nghiệm, điền khuyết.
- **Yêu cầu liên quan:** Tiêu chuẩn bài kiểm tra kỹ năng Reading.
- **Tiền điều kiện:** Bài tập Đọc đang mở và học viên đang trong phiên làm bài.

**Dòng sự kiện chính:**

1. Học viên mở bài tập kỹ năng Đọc.
2. Hệ thống hiển thị văn bản đọc cùng danh sách các câu hỏi liên quan.
3. Học viên đọc tài liệu và thao tác chọn/nhập đáp án cho từng câu hỏi.
4. Học viên hoàn thành tất cả câu hỏi và nhấn Lưu câu trả lời phần Đọc.
5. Hệ thống xác nhận toàn bộ câu trả lời đã được ghi nhận.

**Dòng sự kiện phụ (ngoại lệ):**

- *Học viên chưa trả lời hết câu hỏi*: Hệ thống hiển thị cảnh báo số lượng câu còn trống để học viên kiểm tra lại.

**Hậu điều kiện:** Đáp án bài đọc được lưu vào trạng thái bài làm của học viên.

---

### UC019 - Làm bài tập nghe

- **Tác nhân:** Học viên.
- **Mục tiêu:** Nghe ngữ liệu âm thanh và hoàn thành các câu hỏi kiểm tra kỹ năng Nghe.
- **Mô tả:** Học viên nghe file audio do bài tập cung cấp và chọn đáp án tương ứng.
- **Yêu cầu liên quan:** Tiêu chuẩn bài kiểm tra kỹ năng Listening.
- **Tiền điều kiện:** Thiết bị học viên có thiết bị phát âm thanh hoạt động bình thường.

**Dòng sự kiện chính:**

1. Học viên chọn phần bài tập kỹ năng Nghe.
2. Hệ thống hiển thị trình phát âm thanh và các câu hỏi.
3. Học viên bấm phát audio và tập trung nghe nội dung.
4. Học viên chọn đáp án trắc nghiệm hoặc nhập từ còn thiếu vào ô trả lời.
5. Học viên hoàn thành phần nghe và chọn Lưu câu trả lời bài Nghe.
6. Hệ thống kiểm tra và lưu trữ đáp án của học viên.

**Dòng sự kiện phụ (ngoại lệ):**

- *Học viên chưa trả lời hết câu hỏi*: Hệ thống hiển thị cảnh báo số lượng câu còn trống để học viên kiểm tra lại.

**Hậu điều kiện:** Danh sách câu trả lời của bài Nghe được ghi nhận vào hệ thống.

---

### UC020 - Xem lại bài làm

- **Tác nhân:** Học viên.
- **Mục tiêu:** Rà soát lại toàn bộ câu trả lời của các kỹ năng sau khi nộp bài.
- **Mô tả:** Cung cấp màn hình tổng hợp để học viên xem lại bài làm.
- **Yêu cầu liên quan:** Trải nghiệm học viên khi xem lại bài làm.
- **Tiền điều kiện:** Học viên đã nộp bài làm.

**Dòng sự kiện chính:**

1. Học viên chọn Xem lại bài làm.
2. Hệ thống tổng hợp các câu hỏi, bài làm thuộc tất cả kỹ năng trong bài tập.
3. Hệ thống đánh dấu trạng thái của kỹ năng (Đã chấm, Chờ chấm). Nếu bài đã được chấm sẽ hiển thị bài làm đúng/sai, nhận xét của giáo viên.
4. Học viên kiểm tra tổng thể danh sách câu trả lời.

**Dòng sự kiện phụ (ngoại lệ):**

- *Phát hiện còn câu hỏi chưa điền*: Hệ thống cảnh báo rõ ràng các câu hỏi đang bị bỏ trống.

**Hậu điều kiện:** Học viên xem được lại bài làm.

---

### UC021 - Nộp bài tập

- **Tác nhân:** Học viên.
- **Mục tiêu:** Gửi toàn bộ nội dung bài làm hoàn chỉnh lên hệ thống để chờ chấm điểm.
- **Mô tả:** Học viên thực hiện thao tác xác nhận nộp bài cuối cùng, hệ thống chốt bài làm, ghi nhận thời gian nộp và bắt đầu quy trình đánh giá.
- **Yêu cầu liên quan:** Quy chế nộp bài kiểm tra.
- **Tiền điều kiện:** Học viên đang có bài làm dở dang trong phiên hợp lệ và chưa vượt quá số lần nộp.

**Dòng sự kiện chính:**

1. Học viên nhấn nút Nộp bài tập trên màn hình làm bài.
2. Hệ thống hiển thị hộp thoại xác nhận nộp bài (thông báo không thể sửa đổi sau khi nộp).
3. Học viên chọn Xác nhận nộp bài.
4. Hệ thống tiến hành đóng gói toàn bộ câu trả lời, lưu trạng thái bài làm thành "Đã nộp", ghi nhận thời điểm nộp.
5. Hệ thống kích hoạt quy trình tự động chấm điểm sơ bộ (với các kỹ năng trắc nghiệm) và đưa bài làm vào hàng đợi chấm.
6. Hệ thống hiển thị thông báo nộp bài thành công và chuyển học viên về trang kết quả nộp bài.

**Dòng sự kiện phụ (ngoại lệ):**

- *Mất kết nối mạng khi đang gửi dữ liệu*: Hệ thống thông báo lỗi đường truyền và cho phép học viên thử gửi lại bài mà không mất nội dung đã làm.
- *Hết giờ làm bài trong lúc đang làm*: Hệ thống tự động thu bài và hoàn tất nộp bài tự động.

**Hậu điều kiện:** Bài làm chuyển sang trạng thái Đã nộp; số lần làm bài của học viên tăng thêm 1.

---

### UC022 - Quản lý lần làm và làm lại bài

- **Tác nhân:** Học viên.
- **Mục tiêu:** Theo dõi số lần làm bài đã sử dụng, lịch sử các lần nộp và tiến hành làm lại bài tập nếu còn lượt cho phép.
- **Mô tả:** Hệ thống kiểm tra số lần làm bài tối đa do giáo viên quy định; cho phép học viên bắt đầu lượt làm mới khi đủ điều kiện.
- **Yêu cầu liên quan:** Chính sách làm lại bài tập để nâng cao năng lực học tập.
- **Tiền điều kiện:** Học viên được phép truy cập bài tập.

**Dòng sự kiện chính:**

1. Học viên mở chi tiết bài tập đã từng làm.
2. Hệ thống hiển thị lịch sử các lần nộp (thời gian nộp, điểm số lần đó nếu đã chấm) và số lượt làm bài còn lại.
3. Học viên chọn Làm lại bài tập.
4. Hệ thống kiểm tra điều kiện: số lần đã làm nhỏ hơn số lần tối đa và bài tập vẫn đang mở.
5. Hệ thống khởi tạo một phiên làm bài mới cho học viên.
6. Học viên bắt đầu thực hiện bài tập ở lượt mới.

**Dòng sự kiện phụ (ngoại lệ):**

- *Đã hết lượt làm bài tối đa*: Hệ thống vô hiệu hóa nút làm lại và thông báo đã đạt giới hạn số lần làm.
- *Bài tập đã bị giáo viên khóa*: Hệ thống thông báo bài tập không còn mở để làm lại.

**Hậu điều kiện:** Phiên làm bài mới được khởi tạo và ghi nhận độc lập với các lần làm trước.

---

### UC023 - Xem trạng thái bài làm

- **Tác nhân:** Học viên.
- **Mục tiêu:** Theo dõi tiến trình xử lý bài làm của bản thân theo từng mốc trạng thái.
- **Mô tả:** Học viên nắm được bài làm của mình đang ở giai đoạn nào: Chưa làm, Đang làm dở, Đã nộp, Đang chấm, hay Đã hoàn thành chấm điểm.
- **Yêu cầu liên quan:** Bảng theo dõi tiến độ cá nhân.
- **Tiền điều kiện:** Học viên đã đăng nhập và truy cập vào môn học/lớp học.

**Dòng sự kiện chính:**

1. Học viên vào trang danh sách bài tập hoặc lịch sử nộp bài.
2. Hệ thống tải danh mục bài tập và hiển thị nhãn trạng thái cụ thể cho từng bài.
3. Học viên có thể xem nhanh trạng thái hiện thời của từng bài làm.
4. Nếu bài tập đã chấm xong, hệ thống hiển thị điểm số tóm tắt và nút xem chi tiết bài chữa.

**Dòng sự kiện phụ (ngoại lệ):**

- *Không có dữ liệu bài làm*: Hệ thống hiển thị trạng thái mặc định là "Chưa làm".

**Hậu điều kiện:** Học viên nắm được chính xác tiến độ và trạng thái bài làm của mình.

---

### UC024 - Chấm bài thủ công

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Xem xét bài làm của học viên, nhập điểm số và ghi chú nhận xét chi tiết theo năng lực.
- **Mô tả:** Giáo viên đánh giá các phần tự luận (như bài viết, bài nói), đưa ra điểm số từng tiêu chí và lời khuyên phát triển kỹ năng cho học viên.
- **Yêu cầu liên quan:** Tiêu chí đánh giá và bảng rubric chấm điểm ngoại ngữ.
- **Tiền điều kiện:** Học viên đã nộp bài và bài làm đang ở trạng thái chờ chấm hoặc cần giáo viên xác nhận.

**Dòng sự kiện chính:**

1. Giáo viên mở danh sách bài nộp của lớp và chọn một bài nộp cần chấm.
2. Hệ thống hiển thị nội dung bài làm của học viên (văn bản viết, file ghi âm nói) kèm đề bài và khung chấm điểm.
3. Giáo viên nghe/đọc nội dung làm bài của học viên.
4. Giáo viên nhập điểm số cho từng phần/tiêu chí và điền nhận xét, góp ý.
5. Giáo viên nhấn Hoàn thành chấm bài.
6. Hệ thống kiểm tra điểm hợp lệ, tính điểm tổng kết và lưu kết quả chấm vào hệ thống.
7. Hệ thống cập nhật trạng thái bài làm thành "Đã chấm".

**Dòng sự kiện phụ (ngoại lệ):**

- *Điểm nhập vượt quá thang điểm tối đa*: Hệ thống hiển thị cảnh báo lỗi và yêu cầu nhập lại điểm hợp lệ.

**Hậu điều kiện:** Điểm số và nhận xét của giáo viên được ghi nhận chính thức trong hệ thống.

---

### UC025 - Hỗ trợ chấm chữa bài viết bằng AI

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Sử dụng trợ lý AI để phân tích bài làm và đề xuất điểm số cho bài viết của học viên.
- **Mô tả:** Giáo viên kích hoạt trợ lý AI nhằm phát hiện lỗi sai, đưa ra gợi ý sửa lỗi và gợi ý điểm, giúp giáo viên tiết kiệm thời gian chấm bài.
- **Yêu cầu liên quan:** Tiêu chuẩn hỗ trợ chấm Writing ứng dụng AI.
- **Tiền điều kiện:** Bài làm kỹ năng Viết của học viên đã được nộp và giáo viên đang mở bài để chấm.

**Dòng sự kiện chính:**

1. Tại màn hình chấm bài viết, giáo viên bấm nút "Yêu cầu AI phân tích / Chấm chữa".
2. Hệ thống gửi nội dung bài viết và yêu cầu chấm đến mô-đun AI xử lý.
3. Trợ lý AI tiến hành phân tích văn bản: tìm kiếm lỗi ngữ pháp, chính tả, cách dùng từ, tính mạch lạc và ước lượng điểm theo tiêu chí.
4. Hệ thống hiển thị kết quả phân tích của AI trên giao diện cho giáo viên (đoạn highlight lỗi, giải thích lỗi và điểm đề xuất).
5. Giáo viên xem xét các gợi ý của AI, có thể chấp nhận, điều chỉnh hoặc bác bỏ gợi ý.
6. Giáo viên hoàn thiện nhận xét và xác nhận điểm cuối cùng.

**Dòng sự kiện phụ (ngoại lệ):**

- *Dịch vụ AI phản hồi chậm hoặc gián đoạn*: Hệ thống hiển thị thông báo lỗi tạm thời và cho phép giáo viên chấm thủ công thông thường hoặc gửi lại yêu cầu.

**Hậu điều kiện:** Kết quả phân tích của AI hỗ trợ giáo viên đưa ra điểm số và nhận xét nhanh chóng, chính xác.

---

### UC026 - Hỗ trợ chấm chữa bài nói bằng AI

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Sử dụng AI để chuyển ngữ âm thanh thành văn bản, đánh giá bài nói.
- **Mô tả:** Trợ lý AI phân tích tệp âm thanh bài nói của học viên, phát hiện từ phát âm sai theo chuẩn phiên âm IPA và đề xuất điểm nói sơ bộ.
- **Yêu cầu liên quan:** Tiêu chuẩn kiểm tra và đánh giá phát âm tự động Speaking.
- **Tiền điều kiện:** Bản ghi âm bài nói của học viên đã được tải lên hoàn tất và giáo viên đang ở trang chấm bài nói.

**Dòng sự kiện chính:**

1. Giáo viên mở bài nói của học viên và nhấn "AI hỗ trợ đánh giá phát âm".
2. Hệ thống tiếp nhận tệp âm thanh và kích hoạt mô-đun AI phân tích tiếng nói.
3. AI chuyển đổi âm thanh thành văn bản (transcript), phân tích các lỗi phát âm, ngữ điệu, độ trôi chảy và đưa ra nhận xét chi tiết.
4. Hệ thống trình bày kết quả phân tích: bản gỡ băng lời nói, các từ bị sai kèm phiên âm IPA chuẩn và điểm số đề xuất.
5. Giáo viên nghe lại bản ghi, kiểm tra kết quả AI gợi ý và điều chỉnh điểm số/nhận xét theo đánh giá sư phạm của mình.
6. Giáo viên lưu kết quả đánh giá cuối cùng.

**Dòng sự kiện phụ (ngoại lệ):**

- *Tệp âm thanh chất lượng quá kém hoặc lẫn nhiều tạp âm*: Hệ thống đưa ra cảnh báo độ chính xác của AI bị suy giảm để giáo viên tự lắng nghe kỹ hơn.

**Hậu điều kiện:** Nhận xét phát âm chi tiết và điểm bài nói được hoàn tất trên bài làm của học viên.

---

### UC027 - Chấm bài đọc

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Tự động đối chiếu câu trả lời trắc nghiệm của kỹ năng Đọc với đáp án đúng để tính điểm ngay sau khi nộp bài.
- **Mô tả:** Hệ thống tự động so khớp đáp án bài Đọc, tính điểm số tương ứng và cho phép giáo viên theo dõi hoặc điều chỉnh nếu có khiếu nại.
- **Yêu cầu liên quan:** Cơ chế chấm trắc nghiệm tự động khách quan.
- **Tiền điều kiện:** Học viên nộp bài làm có chứa phần kỹ năng Đọc và bài tập có sẵn bộ đáp án chuẩn.

**Dòng sự kiện chính:**

1. Khi học viên nộp bài, hệ thống kích hoạt tiến trình chấm bài Đọc.
2. Hệ thống đối chiếu từng câu trả lời của học viên với bảng đáp án chuẩn được cấu hình.
3. Hệ thống xác định các câu đúng/sai, áp dụng thang điểm để tính tổng điểm kỹ năng Đọc.
4. Hệ thống lưu kết quả chấm vào cơ sở dữ liệu.
5. Giáo viên có thể mở xem kết quả chấm tự động của bài đọc.

**Dòng sự kiện phụ (ngoại lệ):

**Hậu điều kiện:** Điểm bài đọc được ghi nhận tự động vào bảng điểm của bài làm.

---

### UC028 - Chấm bài nghe

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Tự động so sánh kết quả làm bài kỹ năng Nghe của học viên với đáp án mẫu để cho ra điểm số chuẩn xác.
- **Mô tả:** Hệ thống tự động kiểm tra đáp án các câu hỏi trắc nghiệm/điền từ ngắn của bài Nghe và tính điểm tự động.
- **Yêu cầu liên quan:** Cơ chế chấm điểm tự động cho kỹ năng Listening.
- **Tiền điều kiện:** Học viên hoàn tất nộp bài thi kỹ năng Nghe.

**Dòng sự kiện chính:**

1. Ngay khi bài tập được nộp, hệ thống lấy danh sách đáp án kỹ năng Nghe của học viên.
2. Hệ thống tự động so khớp các câu trả lời với bộ đáp án đúng của bài nghe.
3. Hệ thống tính toán số lượng câu đúng và quy đổi ra điểm số theo cấu hình thang điểm.
4. Hệ thống ghi nhận kết quả điểm số vào hồ sơ bài làm.
5. Giáo viên kiểm tra lại kết quả chấm tự động của bài nghe.

**Dòng sự kiện phụ (ngoại lệ):

**Hậu điều kiện:** Điểm số phần thi kỹ năng Nghe được lưu trữ đầy đủ trong hệ thống.

---

### UC029 - Xem điểm số

- **Tác nhân:** Giáo viên, Học viên.
- **Mục tiêu:** Xem điểm chi tiết của các bài tập đã hoàn thành theo từng kỹ năng và điểm trung bình chung.
- **Mô tả:** Giáo viên theo dõi điểm của học sinh trong lớp; Học viên tra cứu điểm các bài thi và xem phân bố điểm theo 4 kỹ năng.
- **Yêu cầu liên quan:** Bảng tra cứu điểm số và xếp hạng học tập.
- **Tiền điều kiện:** Bài tập đã được chấm điểm và công bố kết quả.

**Dòng sự kiện chính:**

1. Người dùng chọn mục Điểm số trên menu quản lý hoặc màn hình học tập.
2. Hệ thống tải dữ liệu điểm số tương ứng với quyền của tài khoản (Giáo viên xem cả lớp, Học viên chỉ xem của cá nhân).
3. Hệ thống hiển thị danh sách các bài tập kèm theo điểm số từng kỹ năng (Nghe, Nói, Đọc, Viết) và điểm tổng kết.
4. Người dùng có thể lọc theo lớp, theo bài tập hoặc theo khoảng thời gian.

**Dòng sự kiện phụ (ngoại lệ):**

- *Bài tập chưa được chấm xong*: Hệ thống hiển thị trạng thái "Đang chấm" thay cho điểm số.

**Hậu điều kiện:** Người dùng nắm bắt được thông tin điểm số chính xác và minh bạch.

---

### UC030 - Quản lý điểm số

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Theo dõi toàn bộ sổ điểm của lớp học, chỉnh sửa hoặc phúc khảo điểm số khi cần thiết.
- **Mô tả:** Giáo viên quản lý bảng điểm chung của lớp học, thực hiện điều chỉnh điểm theo quy định và ghi nhận lịch sử thay đổi điểm.
- **Yêu cầu liên quan:** Quy chế quản lý sổ điểm và đánh giá người học.
- **Tiền điều kiện:** Giáo viên có quyền phụ trách lớp học tương ứng.

**Dòng sự kiện chính:**

1. Giáo viên mở trang Quản lý sổ điểm của lớp học.
2. Hệ thống hiển thị bảng điểm tổng hợp gồm danh sách học viên và cột điểm của từng bài tập.
3. Giáo viên chọn học viên và bài tập cần xem xét lại điểm.
4. Giáo viên nhập điểm số điều chỉnh kèm theo lý do thay đổi điểm.
5. Giáo viên bấm Lưu thay đổi bảng điểm.
6. Hệ thống kiểm tra tính hợp lệ của điểm mới, lưu lịch sử sửa đổi và cập nhật lại điểm tổng kết.
7. Hệ thống thông báo cập nhật điểm thành công.

**Dòng sự kiện phụ (ngoại lệ):**

- *Điểm mới nhập sai khoảng giá trị quy định*: Hệ thống báo lỗi và không cho phép cập nhật.

**Hậu điều kiện:** Bảng điểm của lớp được cập nhật lại, lịch sử chỉnh sửa điểm được lưu vết đầy đủ.

---

### UC031 - Xem kết quả học tập

- **Tác nhân:** Học viên.
- **Mục tiêu:** Theo dõi quá trình tiến bộ của bản thân qua các bài tập và mức độ hoàn thiện các kỹ năng ngôn ngữ.
- **Mô tả:** Học viên theo dõi tổng quan năng lực cá nhân, điểm trung bình các kỹ năng và mức độ chuyên cần trong suốt quá trình theo học.
- **Yêu cầu liên quan:** Bảng tổng kết năng lực người học.
- **Tiền điều kiện:** Học viên đã tham gia lớp học và đã hoàn thành ít nhất một bài kiểm tra.

**Dòng sự kiện chính:**

1. Học viên vào mục Kết quả học tập cá nhân.
2. Hệ thống tổng hợp toàn bộ kết quả làm bài của học viên trong lớp hoặc khóa học.
3. Hệ thống hiển thị biểu đồ/bảng chỉ số tổng quan: điểm trung bình từng kỹ năng, tỷ lệ hoàn thành bài tập, các điểm mạnh/điểm yếu cần khắc phục.
4. Học viên theo dõi các chỉ số và định hướng kế hoạch ôn tập.

**Dòng sự kiện phụ (ngoại lệ):**

- *Chưa có bài tập nào được chấm*: Hệ thống hiển thị thông báo chưa đủ dữ liệu để thống kê kết quả học tập.

**Hậu điều kiện:** Học viên nắm rõ bức tranh học tập của chính mình để cải thiện kết quả.

---

### UC032 - Xem bài chữa

- **Tác nhân:** Học viên.
- **Mục tiêu:** Xem lại chi tiết từng câu hỏi, bài làm đã gửi, lời giải đáp án, nhận xét của giáo viên và góp ý từ AI.
- **Mô tả:** Giúp học viên học hỏi từ các lỗi sai, xem rõ đoạn văn viết được sửa như thế nào hoặc phát âm từ nào chưa chuẩn để tự hoàn thiện.
- **Yêu cầu liên quan:** Tính năng chữa bài và phản hồi học tập (Feedback & Correction).
- **Tiền điều kiện:** Bài làm của học viên đã có kết quả chấm chính thức từ giáo viên hoặc hệ thống.

**Dòng sự kiện chính:**

1. Học viên mở bài tập đã hoàn thành và nhấn nút "Xem bài chữa / Chi tiết kết quả".
2. Hệ thống hiển thị toàn diện bài làm của học viên song song với đáp án đúng.
3. Học viên xem nhận xét cụ thể của giáo viên trên từng câu hỏi/đoạn văn.
4. Học viên xem các lỗi sai về từ vựng, ngữ pháp (đối với bài Viết) hoặc phát âm (đối với bài Nói) đã được phân tích.
5. Học viên ghi nhận các lưu ý để rút kinh nghiệm cho các bài làm tiếp theo.

**Dòng sự kiện phụ (ngoại lệ):**

**Hậu điều kiện:** Học viên tiếp thu đầy đủ nhận xét và hướng dẫn khắc phục sai sót.

---

### UC033 - Xem và đánh giá kết quả học viên

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Đánh giá tổng quan năng lực của từng học viên dựa trên điểm số, mức độ tích cực và sự tiến bộ qua các bài làm.
- **Mô tả:** Giáo viên xem hồ sơ học tập của học viên, đánh giá sự chuyển biến về năng lực tiếng Anh và ghi chú nhận xét định kỳ.
- **Yêu cầu liên quan:** Quy trình đánh giá kết quả đào tạo định kỳ.
- **Tiền điều kiện:** Giáo viên đã đăng nhập và đang quản lý lớp học.

**Dòng sự kiện chính:**

1. Giáo viên truy cập danh sách học viên trong lớp và chọn một học viên cụ thể.
2. Hệ thống trình bày biểu đồ phát triển kỹ năng và lịch sử điểm số của học viên.
3. Giáo viên xem xét các chỉ số năng lực theo từng kỹ năng và nhận diện các phần học viên còn yếu.
4. Giáo viên nhập nhận xét đánh giá tổng kết năng lực học viên.
5. Giáo viên xác nhận lưu đánh giá.
6. Hệ thống ghi nhận đánh giá vào hồ sơ học tập của học viên.

**Dòng sự kiện phụ (ngoại lệ):**

- *Học viên mới chưa có đủ dữ liệu bài nộp*: Hệ thống hiển thị nhắc nhở dữ liệu đánh giá còn hạn chế.

**Hậu điều kiện:** Nhận xét đánh giá năng lực của giáo viên được lưu trữ trong hồ sơ của học viên.

---

### UC034 - Theo dõi tiến độ học tập

- **Tác nhân:** Giáo viên.
- **Mục tiêu:** Theo dõi tình trạng làm bài, tỷ lệ nộp bài đúng hạn và tiến độ hoàn thành chương trình của học viên trong lớp.
- **Mô tả:** Cung cấp bức tranh tổng thể cho giáo viên biết bao nhiêu học viên đã nộp, bao nhiêu học viên chưa nộp bài, giúp giáo viên kịp thời đôn đốc học tập.
- **Yêu cầu liên quan:** Bảng quản lý tiến độ học tập.
- **Tiền điều kiện:** Giáo viên phụ trách ít nhất một lớp học đang hoạt động.

**Dòng sự kiện chính:**

1. Giáo viên mở trang Theo dõi tiến độ của lớp học.
2. Hệ thống tổng hợp dữ liệu làm bài của toàn bộ học viên theo các bài tập đã giao.
3. Hệ thống hiển thị tỷ lệ phần trăm hoàn thành, danh sách học viên chưa làm bài, học viên nộp muộn và phân bố điểm số.
4. Giáo viên xem chi tiết từng nhóm học viên để có phương án nhắc nhở hoặc hỗ trợ học tập.

**Dòng sự kiện phụ (ngoại lệ):**

- *Bộ lọc tìm kiếm theo bài tập cụ thể*: Hệ thống lọc dữ liệu tức thì theo bài tập mà giáo viên lựa chọn.

**Hậu điều kiện:** Giáo viên nắm vững tình hình học tập thực tế của lớp để có biện pháp giảng dạy phù hợp.

---

### UC035 - Xem báo cáo và thống kê học tập

- **Tác nhân:** Quản lý.
- **Mục tiêu:** Xem báo cáo số liệu tổng quan toàn hệ thống về lớp học, bài tập, chất lượng đào tạo và phổ điểm học viên.
- **Mô tả:** Quản lý truy cập bảng điều khiển thống kê (Dashboard) để quan sát các chỉ số vận hành tổng thể: số lớp đang mở, số bài tập nộp trong kỳ, tỷ lệ hoàn thành và chất lượng điểm số của các lớp.
- **Yêu cầu liên quan:** Báo cáo thống kê hiệu quả đào tạo dành cho cấp quản trị.
- **Tiền điều kiện:** Quản lý đã đăng nhập với vai trò Quản lý hệ thống.

**Dòng sự kiện chính:**

1. Quản lý điều hướng tới mục Báo cáo & Thống kê trên bảng điều khiển quản trị.
2. Hệ thống truy vấn cơ sở dữ liệu và hiển thị các số liệu thống kê tổng thể (tổng số người dùng, số lớp đang học, tổng số bài nộp, biểu đồ phổ điểm).
3. Quản lý lựa chọn bộ lọc thời gian, khóa học, giáo viên hoặc lớp học cần phân tích.
4. Hệ thống cập nhật các biểu đồ và bảng chỉ số tương ứng theo tiêu chí đã chọn.
5. Quản lý có thể xuất báo cáo thống kê phục vụ công tác báo cáo trung tâm.

**Dòng sự kiện phụ (ngoại lệ):**

- *Không có dữ liệu trong khoảng thời gian được chọn*: Hệ thống hiển thị thông báo chưa có dữ liệu ghi nhận và hướng dẫn mở rộng phạm vi lọc.

**Hậu điều kiện:** Báo cáo tổng thể được hiển thị phục vụ cho công tác ra quyết định của Quản lý.

---
