## 1. Giới thiệu

Tài liệu Kế hoạch Kiểm thử (Test Plan) này mô tả chiến lược, phạm vi, phương pháp và tiến trình kiểm thử áp dụng cho dự án “Xây dựng website quản lý bài tập và chấm chữa bài tiếng Anh thông minh”. Tài liệu được xây dựng dựa trên Tài liệu Đặc tả Yêu cầu Phần mềm (SRS) và Tài liệu Kế hoạch Quản lý Dự án (PP) của nhóm, nhằm đảm bảo mọi chức năng, đặc biệt là cấu phần chấm chữa có tích hợp trí tuệ nhân tạo (AI), được kiểm thử đầy đủ trước khi bàn giao, đồng thời giúp toàn bộ thành viên và giảng viên hướng dẫn nắm rõ quy trình kiểm thử được áp dụng xuyên suốt dự án.

### 1.1. Tổng quan

Dự án xây dựng một nền tảng web tập trung, cho phép trung tâm và giáo viên tổ chức lớp học, giao bài tập theo từng kỹ năng Nghe – Nói – Đọc – Viết, đồng thời hỗ trợ học viên làm bài, nộp bài, xem lại bài chữa và theo dõi kết quả học tập.

Điểm khác biệt cốt lõi của hệ thống là tích hợp trí tuệ nhân tạo (AI) vào quy trình chấm chữa hai kỹ năng Nói và Viết — hai kỹ năng vốn tốn nhiều thời gian chấm thủ công — nhằm rút ngắn thời gian phản hồi cho giáo viên và cung cấp nhận xét chi tiết, kịp thời cho học viên.

Dự án được thực hiện trong khuôn khổ học phần Project 1, áp dụng phương pháp Scrum với chu kỳ 1 tuần, dưới sự hướng dẫn của TS. Nguyễn Trọng Phúc, triển khai từ 09/09/2026 đến 22/11/2026.

### 1.2. Mô tả hệ thống

Hệ thống phục vụ 3 nhóm tác nhân với ranh giới trách nhiệm rõ ràng:

* **Quản lý (Admin):** quản lý tài khoản người dùng, phân quyền, quản lý thông tin giáo viên/học viên, tổ chức lớp học — phân hệ hỗ trợ vận hành, không phải trọng tâm kỹ thuật của dự án.
* **Giáo viên:** tạo, mở, khóa bài tập theo lớp học phụ trách; chấm điểm bài làm — tham khảo gợi ý phân tích từ AI đối với bài Nói/Viết, hoặc dựa vào kết quả chấm tự động đối với bài Đọc/Nghe.
* **Học viên:** thực hiện bài tập trên cả 4 kỹ năng, nộp bài đúng hạn, xem lại phần chữa bài chi tiết và theo dõi lịch sử điểm số theo thời gian.

Dữ liệu được quản lý trong cơ sở dữ liệu PostgreSQL (theo sơ đồ ERD của nhóm), bao gồm thông tin tài khoản, lớp học, bài tập/module, bài nộp, câu trả lời, điểm chấm và annotation lỗi; hệ thống cho phép nhiều người dùng truy cập đồng thời.

### 1.3. Tổ chức hệ thống

Kiến trúc hệ thống được triển khai trên nền tảng website:

* **Frontend:** ReactJS, Vite, TypeScript, Shadcn UI, Ant Design, Tailwind CSS.
* **Backend:** Java, Spring Boot, Spring Data JPA + Hibernate, Flyway (quản lý migration).
* **Cơ sở dữ liệu:** PostgreSQL.
* **Dịch vụ AI:** gọi API mô hình ngôn ngữ lớn (LLM) của bên thứ ba phục vụ pipeline chấm chữa Nói (trích xuất văn bản, phân tích phát âm/độ trôi chảy) và Viết (chuẩn hóa prompt theo tiêu chí chấm, tổng hợp kết quả).
* **Triển khai:** đóng gói bằng Docker, tự động hóa CI/CD với GitHub Actions; môi trường triển khai giả lập production do bộ phận DevOps thiết lập.
* **Công cụ hỗ trợ:** GitHub (quản lý mã nguồn) kết hợp GitHub Issues (theo dõi bug), Qase (quản lý test case và test run), Trello (quản lý tiến độ), Postman (kiểm thử API), Balsamiq/Figma (thiết kế UI), Draw.io/Excalidraw/Mermaid (biểu đồ), pgAdmin 4/DBeaver (SQL client), Selenium/TestNG (kiểm thử tự động), SonarQube (phân tích chất lượng mã nguồn).

Hệ thống vận hành theo mô hình client-server; trình duyệt (client) giao tiếp với server qua RESTful API.

---

## 2. Giả định / Ràng buộc / Rủi ro

### 2.1. Giả định

* Môi trường kiểm thử (local + môi trường giả lập production do DevOps thiết lập bằng Docker) luôn sẵn sàng và ổn định trong thời gian thực hiện test.
* Các công cụ hỗ trợ (GitHub, GitHub Issues, Qase, Trello, Postman, PostgreSQL, dịch vụ LLM bên thứ ba) hoạt động bình thường trong suốt dự án.
* Tester có quyền truy cập đầy đủ vào hệ thống (tài khoản Quản lý, Giáo viên, Học viên) để kiểm thử theo từng vai trò.
* Dữ liệu test (tài khoản, lớp học, bài tập, bài nộp mẫu, file âm thanh mẫu) được chuẩn bị/seed trước và mô phỏng gần giống dữ liệu thực tế.
* Yêu cầu đã được thống nhất trong SRS (36 use case, sơ đồ ERD) không thay đổi lớn trong quá trình kiểm thử, trừ khi có văn bản giải trình và được Project Manager phê duyệt theo quy trình quản lý thay đổi của dự án.
* Dịch vụ AI hỗ trợ chấm chữa Nói/Viết hoạt động ổn định trong phạm vi môi trường thử nghiệm; nhóm không tính đến rủi ro gián đoạn dài hạn từ nhà cung cấp mô hình ngôn ngữ lớn bên thứ ba.

### 2.2. Ràng buộc

* **Phần cứng/Phần mềm:** chỉ kiểm thử trên môi trường trình duyệt web (Chrome, Edge, Firefox phiên bản mới nhất), chưa có ứng dụng di động native.
* **Thời gian & nhân sự:** dự án chỉ có 1 Tester chính thức (Nguyễn Văn Tú), thời gian kiểm thử giới hạn trong 3 tháng của học phần và không thể gia hạn.
* **Ngân sách bằng 0:** chỉ sử dụng công cụ kiểm thử miễn phí/mã nguồn mở (Qase gói Free, GitHub Issues, Selenium, TestNG, Postman, Lighthouse, Chrome DevTools); không có ngân sách cho dịch vụ kiểm thử trả phí quy mô lớn (ví dụ BrowserStack chỉ dùng ở mức miễn phí/dùng thử).
* Gói Qase Free giới hạn số lượng test case và số thành viên workspace; nhóm cần theo dõi mức sử dụng để tránh vượt hạn mức trong quá trình kiểm thử.
* **Chấm chữa AI phụ thuộc API bên thứ ba:** độ trễ phản hồi và kết quả trả về có thể không hoàn toàn nhất quán giữa các lần gọi, gây khó khăn cho việc thiết kế test case theo kiểu “expected result” cố định như các chức năng CRUD thông thường.
* **Nguồn lực:** một số thành viên kiêm nhiệm nhiều vai trò (VD: Phạm Minh Tuấn vừa DevOps vừa Backend), việc phối hợp fix bug và retest có thể chậm nếu backlog lỗi lớn.

### 2.3. Rủi ro

* **Hiệu năng:** khi nhiều học viên cùng làm bài, nộp bài hoặc gọi chấm chữa AI trong cùng thời điểm (ví dụ gần hạn nộp), hệ thống có thể phản hồi chậm hoặc quá tải.
* **Bảo mật:** nguy cơ lộ dữ liệu người dùng (tài khoản, mật khẩu, điểm số, bài làm) nếu cơ chế xác thực, phân quyền theo vai trò hoặc việc mã hóa mật khẩu chưa được kiểm tra chặt chẽ.
* **Tích hợp:** lỗi kết nối giữa Frontend và Backend, hoặc giữa Backend và dịch vụ AI bên thứ ba (timeout, sai định dạng phản hồi), có thể làm gián đoạn luồng làm bài – nộp bài – chấm bài.
* **Tính nhất quán của kết quả AI:** gợi ý chấm chữa từ mô hình ngôn ngữ lớn có thể cho kết quả không hoàn toàn giống nhau giữa các lần gọi với cùng một dữ liệu đầu vào, gây khó khăn khi xác định một test case Pass hay Fail.
* **Chất lượng dữ liệu:** dữ liệu bài tập, bài nộp hoặc file âm thanh mẫu nhập sai/thiếu có thể dẫn đến kết quả chấm điểm không chính xác, ảnh hưởng đến độ tin cậy của việc kiểm thử.
* **Khả năng mở rộng:** môi trường giả lập production hiện chỉ chạy trên một máy chủ/container, có thể gặp giới hạn tài nguyên khi số lượng người dùng thử nghiệm tăng lên.

---

## 3. Phương pháp / Chiến lược kiểm thử

### 3.1. Cách tiếp cận tổng thể

* Kiểm thử được tiến hành theo mô hình Agile/Scrum với chu kỳ 1 tuần, song song với quá trình phát triển: mỗi tính năng hoàn thành trong một chu kỳ được kiểm thử ngay trước khi tích hợp vào bản demo cuối chu kỳ (theo tiêu chí nghiệm thu tại PP mục 5.5).
* **Kiểm thử hộp đen (black-box)** áp dụng cho các luồng nghiệp vụ theo vai trò người dùng (đăng nhập, giao/làm/nộp/chấm bài, xem điểm...).
* **Kiểm thử hộp trắng (white-box)** áp dụng cho các thành phần backend quan trọng, đặc biệt là pipeline xử lý nhiều bước của module chấm chữa AI (trích xuất đặc trưng âm thanh, chuẩn hóa dữ liệu Viết, tổng hợp kết quả từ LLM), nhằm xác minh từng bước xử lý trung gian thay vì chỉ kiểm tra kết quả đầu ra cuối cùng.

### 3.2. Phương pháp và mức độ ưu tiên

* **Kiểm thử phát triển (Development Testing):** Unit Test và Integration Test do lập trình viên thực hiện trong giai đoạn phát triển từng module.
* **Kiểm thử xác nhận (Validation Testing):** kiểm thử toàn bộ chức năng chính theo 36 use case trong SRS, ưu tiên các chức năng cốt lõi liên quan xác thực, tổ chức lớp học/bài tập, làm bài – nộp bài và chấm chữa.
* **Kiểm thử triển khai (Implementation Testing):** kiểm tra hệ thống sau khi triển khai trên môi trường giả lập production (Docker) do DevOps thiết lập.
* **Kiểm thử vận hành (Operational Testing):** kiểm tra hiệu năng, độ ổn định và bảo mật cơ bản khi có nhiều người dùng đồng thời, cũng như khả năng phục hồi khi dịch vụ AI bên thứ ba gián đoạn.

**Thứ tự ưu tiên kiểm thử:**

1. **Chức năng cốt lõi:** xác thực/phân quyền, tổ chức lớp học và bài tập, làm bài – nộp bài, chấm chữa (kể cả AI).
2. **Chức năng hỗ trợ:** xem điểm số, xem kết quả học tập, xem bài chữa.
3. **Chức năng quản trị/báo cáo:** quản lý tài khoản người dùng/giáo viên/học viên, theo dõi tiến độ, báo cáo và thống kê.

### 3.3. Áp dụng khung kiểm thử

* **Công cụ sử dụng:** Qase để quản lý test case, tổ chức test suite và thực thi test run; GitHub Issues để quản lý và theo dõi lỗi, liên kết trực tiếp với mã nguồn và Pull Request.
* **Tiến trình:** phát triển module → viết test case trên Qase theo từng test suite tương ứng → tạo test run và thực thi → test case không đạt được tạo thành một GitHub Issue liên kết ngược lại test case gốc → lập trình viên xử lý lỗi trên Issue được gán → Tester kiểm thử lại trên Qase và đóng Issue khi xác nhận đã khắc phục.
* Qase và GitHub được cấu hình liên kết với nhau, cho phép tự động tạo Issue khi một test case không đạt trong test run, giảm bớt thao tác ghi nhận thủ công.
* **Tự động hóa:**
  * **Kiểm thử thủ công:** áp dụng cho các trường hợp cần đánh giá trải nghiệm người dùng và các trường hợp liên quan gợi ý AI (nội dung nhận xét, độ hợp lý của điểm đề xuất) vốn khó gán “expected result” cố định; kết quả được ghi nhận trực tiếp vào test run trên Qase.
  * **Kiểm thử tự động:** dùng Selenium/TestNG cho các luồng UI lặp lại (đăng nhập, CRUD lớp học/bài tập) và Postman cho kiểm thử API (bao gồm chấm tự động Đọc/Nghe – nơi kết quả có tính xác định, phù hợp để tự động hoá); kết quả được đồng bộ vào Qase để theo dõi chung với kết quả kiểm thử thủ công.
* **Nguyên mẫu/Giao diện:** giao diện được thiết kế bằng Balsamiq/Figma và kiểm thử sớm để đánh giá trải nghiệm người dùng trước khi hoàn thiện.

### 3.4. Kiểm thử tài liệu liên quan

* Kiểm tra Tài liệu Đặc tả Yêu cầu Phần mềm (SRS) để đảm bảo test case bám sát 36 use case và các yêu cầu phi chức năng Usability, Maintainability.
* Kiểm tra tài liệu hướng dẫn sử dụng (khi có) để đảm bảo người dùng thao tác dễ dàng.
* Kiểm tra tài liệu cài đặt/triển khai (README, hướng dẫn Docker) để đảm bảo hệ thống dễ triển khai trên môi trường giả lập production.

### 3.5. Đánh giá mức độ sẵn sàng

* **VRR (Validation Readiness Review):** thực hiện sau khi hoàn tất Unit Test và Integration Test của một chu kỳ, đảm bảo hệ thống sẵn sàng cho kiểm thử xác nhận.
* **IRR (Implementation Readiness Review):** thực hiện sau khi kết thúc kiểm thử xác nhận, đảm bảo hệ thống có thể triển khai lên môi trường giả lập production.
* **ORR (Operational Readiness Review):** thực hiện sau kiểm thử vận hành, đảm bảo hệ thống sẵn sàng cho giai đoạn hoàn thiện và trình diễn/demo cuối học phần.

---

## 4. Kế hoạch kiểm thử

### 4.1. Kiểm thử phát triển (Development Testing)

* **Mục đích:**
  * Đảm bảo từng module (đặc biệt các bước trong pipeline chấm AI) được xây dựng đúng thiết kế, hoạt động ổn định trước khi tích hợp.
  * Phát hiện sớm lỗi logic, cú pháp hoặc kết nối dữ liệu.
* **Phạm vi & cách tiếp cận:**
  * Unit Test backend: các API xác thực, quản lý lớp học/bài tập, quản lý điểm số.
  * Unit Test cho từng bước xử lý của pipeline AI: trích xuất văn bản/đặc trưng âm thanh (Nói), chuẩn hóa prompt và cấu trúc câu trả lời (Viết) — kiểm thử độc lập từng bước bằng dữ liệu mẫu cố định, dùng mock/stub thay cho gọi LLM thật để đảm bảo kết quả có thể lặp lại.
  * Unit Test frontend: các component quan trọng (form đăng ký/đăng nhập, form tạo bài tập, giao diện làm bài từng kỹ năng).
  * Integration Test sơ bộ: xác nhận API trả dữ liệu đúng định dạng cho các màn hình học tập, nộp bài và chấm điểm.
* **Kết quả:**
  * Lỗi phát hiện được ghi nhận trên GitHub Issues.
  * Kết quả kiểm thử được tổng hợp trong test run tương ứng trên Qase.

### 4.2. Kiểm thử xác nhận (Validation Testing)

* **Mục đích:**
  * Xác nhận hệ thống đáp ứng đầy đủ 36 use case đã mô tả trong SRS.
  * Đảm bảo các chức năng chính (giao – làm – nộp – chấm bài) hoạt động đúng mong đợi của cả 3 vai trò người dùng.
* **Phạm vi & cách tiếp cận:**
  * Kiểm thử tất cả ca sử dụng chính: đăng nhập/đăng xuất/quản lý tài khoản; quản lý lớp học và thành viên; tạo/mở/khóa bài tập; làm bài trên 4 kỹ năng; nộp bài và quản lý lần nộp lại; chấm bài (thủ công, tự động Đọc/Nghe, có AI hỗ trợ Nói/Viết); xem điểm số, kết quả học tập và bài chữa; theo dõi tiến độ, báo cáo thống kê; quản trị tài khoản (Admin).
  * Kiểm thử riêng cho gợi ý AI: xác nhận hệ thống luôn trả về kết quả có cấu trúc hợp lệ (điểm, nhận xét, gợi ý sửa lỗi) trong thời gian chấp nhận được, không đánh giá độ chính xác học thuật tuyệt đối của nội dung AI sinh ra.
  * Test case được tổ chức theo test suite tương ứng trên Qase, theo từng phân hệ/use case.
* **Kết quả:**
  * Lập Báo cáo Tổng hợp Kiểm thử (Test Summary Report – TSR) cuối mỗi chu kỳ lớn.

### 4.3. Kiểm thử triển khai (Implementation Testing)

* **Mục đích:**
  * Đảm bảo hệ thống hoạt động ổn định khi triển khai trên môi trường giả lập production (container hóa bằng Docker).
  * Kiểm tra việc cài đặt, migration cơ sở dữ liệu (Flyway) và kết nối PostgreSQL.
* **Phạm vi & cách tiếp cận:**
  * Kiểm thử hệ thống sau khi deploy qua pipeline CI/CD (GitHub Actions).
  * Kiểm tra tính đúng đắn của đăng nhập, lưu trữ dữ liệu người dùng, giao diện hiển thị và các API trong môi trường gần giống production.
  * Xác nhận biến môi trường, khóa API dịch vụ LLM được cấu hình đúng và an toàn (không lộ trong mã nguồn/log).
* **Kết quả:**
  * Báo cáo lỗi (nếu có) và kết quả test được ghi trong TSR.

### 4.4. Kiểm thử vận hành (Operational Testing)

* **Mục đích:**
  * Đánh giá khả năng hệ thống hoạt động trong điều kiện thực tế với nhiều người dùng.
  * Đảm bảo tính ổn định, hiệu năng và bảo mật cơ bản, kể cả khi dịch vụ AI bên thứ ba phản hồi chậm hoặc gián đoạn.
* **Phạm vi & cách tiếp cận:**
  * Test tải (Load Test) ở mức vừa phải: mô phỏng nhiều học viên làm bài/nộp bài đồng thời.
  * Test bảo mật cơ bản: xác thực, phân quyền theo 3 vai trò, kiểm tra không lưu token dưới dạng dữ liệu gốc.
  * Test khả năng phục hồi: mô phỏng lỗi/timeout khi gọi API LLM, xác nhận hệ thống có phương án dự phòng (thông báo lỗi rõ ràng hoặc cho phép giáo viên chấm thủ công).
* **Kết quả:**
  * Tổng hợp kết quả và ghi vào TSR.

---

## 5. Tiến trình kiểm thử

### 5.1. Trình tự kiểm thử

Quy trình kiểm thử được thực hiện tuần tự theo các giai đoạn sau:

1. **Kiểm thử phát triển (Development Testing)** — lập trình viên viết và chạy test case (đơn vị/tích hợp sơ bộ) ngay sau khi viết code, đặc biệt với từng bước của pipeline AI.
2. **Kiểm thử xác nhận (Validation Testing)** — Tester thực hiện test thủ công/tự động dựa trên test case được tổ chức trên Qase.
3. **Kiểm thử triển khai (Implementation Testing)** — thực hiện sau khi hệ thống được triển khai qua CI/CD lên môi trường giả lập production.
4. **Kiểm thử vận hành (Operational Testing)** — giai đoạn cuối, kiểm tra hiệu năng, ổn định, khả năng chịu tải và bảo mật cơ bản.

### 5.2. Phụ thuộc giữa các giai đoạn

* Kiểm thử phát triển phải hoàn tất trước khi thực hiện kiểm thử xác nhận.
* Kiểm thử xác nhận là điều kiện tiên quyết để chuyển sang kiểm thử triển khai.
* Kiểm thử vận hành chỉ tiến hành sau khi hệ thống vượt qua kiểm thử triển khai.

### 5.3. Hoạt động hỗ trợ kiểm thử

* **Họp Scrum định kỳ hằng tuần:** theo dõi tiến độ, cập nhật tình trạng lỗi và ưu tiên fix bug.
* **Báo cáo tiến độ test:** cập nhật trên Trello và trên báo cáo test run của Qase để nhóm phát triển và Tester cùng nắm bắt.
* **Review thay đổi (Change Control):** họp khi có thay đổi yêu cầu/artifact đã duyệt (ERD, use case) ảnh hưởng phạm vi test, theo đúng quy trình quản lý thay đổi của PP mục 5.6.
* **Báo cáo tổng hợp (Test Summary Report):** lập sau mỗi giai đoạn kiểm thử để đánh giá mức độ hoàn thành và quyết định chuyển giai đoạn tiếp theo.

---

## 6. Kiểm thử tính năng

### 6.1. Các tính năng sẽ được kiểm thử

#### Bảng 1 – Các tính năng được kiểm thử (tổng hợp từ 36 use case trong SRS)


| Chức năng                                                                                         | Thành phần                               | Mức độ quan trọng | Mức độ ưu tiên | Ghi chú                                                                                                      |
| :-------------------------------------------------------------------------------------------------- | :----------------------------------------- | :-------------------- | :------------------ | :------------------------------------------------------------------------------------------------------------ |
| **Đăng nhập / Đăng xuất** (UC01, UC02)                                                        | Frontend + Backend (Auth)                  | Cao                   | Cao                 | Chức năng cốt lõi, liên quan mọi luồng người dùng.                                                  |
| **Quản lý tài khoản cá nhân** (UC03)                                                          | Frontend + Backend                         | Cao                   | Cao                 | Bao gồm cập nhật thông tin, đổi mật khẩu, ảnh đại diện.                                           |
| **Quản lý tài khoản người dùng** (UC04)                                                      | Frontend + Backend (Admin)                 | Cao                   | Trung bình         | Chức năng quản trị, không thuộc luồng học tập chính.                                                |
| **Phân quyền người dùng** (UC05)                                                               | Backend + Frontend (Admin)                 | Cao                   | Cao                 | Ảnh hưởng trực tiếp tới bảo mật và ranh giới truy cập 3 vai trò.                                  |
| **Quản lý giáo viên / học viên** (UC06, UC07)                                                 | Frontend + Backend (Admin)                 | Cao                   | Trung bình         | Nghiệp vụ quản trị hồ sơ người dùng.                                                                 |
| **Quản lý lớp học, thành viên lớp, xem danh sách lớp** (UC08–UC10)                        | Frontend + Backend + DB                    | Cao                   | Cao                 | Nền tảng để phân phối bài tập tới đúng lớp/học viên.                                            |
| **Quản lý / Tạo / Mở / Khóa bài tập** (UC11–UC14)                                           | Frontend + Backend + DB (Giáo viên)      | Cao                   | Cao                 | Cốt lõi vòng đời bài tập trên 4 kỹ năng.                                                            |
| **Xem bài tập, làm bài Viết/Nói/Đọc/Nghe** (UC15–UC19)                                     | Frontend + Backend + DB (Học viên)       | Cao                   | Cao                 | Trải nghiệm học tập chính, đa dạng loại nội dung (văn bản, âm thanh).                             |
| **Xem lại trước nộp, nộp bài, quản lý lần nộp lại, xem trạng thái** (UC20–UC23)       | Frontend + Backend                         | Cao                   | Cao                 | Quyết định tính toàn vẹn và đúng hạn của bài làm.                                                |
| **Chấm bài thủ công** (UC24)                                                                    | Frontend + Backend (Giáo viên)           | Cao                   | Cao                 | Chức năng chính của giáo viên đối với bài Nói/Viết.                                               |
| **Hỗ trợ chấm chữa bằng AI – chung/Viết/Nói** (UC25–UC27)                                  | Backend + Dịch vụ AI (LLM)               | Cao                   | Cao                 | Rủi ro kỹ thuật cao nhất trong hệ thống; cần chiến lược test riêng với dữ liệu mẫu cố định. |
| **Chấm bài Đọc / Nghe tự động** (UC28, UC29)                                                 | Backend + DB                               | Cao                   | Cao                 | Đối chiếu đáp án tự động, kết quả xác định — phù hợp để tự động hoá test (Postman).    |
| **Xem điểm số, quản lý điểm số, xem kết quả học tập, xem bài chữa** (UC30–UC33)      | Frontend + Backend                         | Trung bình           | Trung bình         | Hỗ trợ trải nghiệm, không chặn luồng nghiệp vụ chính.                                               |
| **Xem/đánh giá kết quả học viên, theo dõi tiến độ, báo cáo & thống kê** (UC34–UC36) | Frontend + Backend (Giáo viên/Quản lý) | Trung bình           | Trung bình         | Phục vụ giám sát và ra quyết định, không phải chức năng vận hành hằng ngày.                   |

Ngoài các chức năng nghiệp vụ trên, hệ thống còn được kiểm thử theo hai nhóm yêu cầu phi chức năng (NFR) đã quy định tại Chương 4 của SRS, với mức đạt tối thiểu 80% mỗi nhóm:

#### Bảng 1b – Yêu cầu phi chức năng được kiểm thử


| Mã yêu cầu           | Nhóm NFR       | Nội dung                                                                                                                                                                                                                                                             | Công cụ đánh giá                                         | Mức đạt |
| :---------------------- | :-------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------ | :--------- |
| **USA-01 đến USA-06** | Usability       | Khả năng sử dụng: thao tác không cần chuyên môn kỹ thuật, giao diện nhất quán, thông báo lỗi/thành công rõ ràng, form có nhãn và validation, hiển thị tốt trên desktop/mobile, điều hướng thuận tiện.                               | Lighthouse, Chrome DevTools, Selenium, test case thủ công   | ≥ 80%     |
| **MAI-01 đến MAI-06** | Maintainability | Khả năng bảo trì: mã nguồn có cấu trúc rõ ràng, các lớp/module tách trách nhiệm hợp lý, quản lý phiên bản qua Git/GitHub, có tài liệu cài đặt/vận hành, thay đổi không phá vỡ chức năng đã có, hạn chế code khó bảo trì. | SonarQube, Code Review, GitHub, Selenium/Postman (regression) | ≥ 80%     |

### 6.2. Các tính năng không được kiểm thử

#### Bảng 2 – Các tính năng không được kiểm thử


| Chức năng                                                               | Thành phần      | Mức độ quan trọng | Mức độ ưu tiên | Ghi chú                                                                                                                                                       |
| :------------------------------------------------------------------------ | :---------------- | :-------------------- | :------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Đánh giá độ chính xác học thuật tuyệt đối của gợi ý AI** | AI Service        | Trung bình           | Thấp               | Chỉ kiểm thử tính đúng đắn của luồng xử lý và định dạng kết quả, không đánh giá chất lượng ngôn ngữ học của nội dung AI sinh ra. |
| **Stress test với hàng nghìn người dùng đồng thời**              | Backend + Hosting | Trung bình           | Thấp               | Ngoài phạm vi môn học; chỉ test tải ở mức vừa phải.                                                                                                  |
| **Responsive chuyên sâu trên nhiều dòng thiết bị di động**       | Frontend          | Thấp                 | Thấp               | Theo NFR USA-05, chỉ kiểm tra các kích thước desktop và mobile phổ biến được hỗ trợ.                                                             |

---

## 7. Test Cases

### 7.1. Ghi nhận và tài liệu hóa test case

Test case được xây dựng dựa trên yêu cầu trong SRS (36 use case) và các chức năng đã liệt kê tại mục 6.

Mỗi test case có cấu trúc gồm:

* ID (mã định danh duy nhất của test case).
* Mô tả (description).
* Điều kiện tiên quyết (pre-condition).
* Bước thực hiện (test steps).
* Dữ liệu test (test data).
* Kết quả mong đợi (expected result).
* Mức độ ưu tiên (priority).

Test case được tạo và lưu trực tiếp trên Qase, tổ chức theo từng test suite tương ứng với phân hệ/use case.

Đối với các test case liên quan tới AI (UC25–UC27), bổ sung thêm tiêu chí chấp nhận về định dạng và thời gian phản hồi thay vì một kết quả cố định.

### 7.2. Ưu tiên test case

Test case được phân loại theo 3 mức:

* **Cao:** các chức năng cốt lõi như xác thực/phân quyền, tổ chức lớp học và bài tập, làm bài – nộp bài, chấm chữa (kể cả AI).
* **Trung bình:** các chức năng hỗ trợ như xem điểm, xem kết quả học tập, theo dõi tiến độ, báo cáo thống kê, quản lý tài khoản người dùng (Admin).
* **Thấp:** các tính năng ít ảnh hưởng như responsive chuyên sâu trên di động.

Việc ưu tiên dựa trên mức độ ảnh hưởng tới người dùng và rủi ro khi xảy ra lỗi, tham chiếu các rủi ro nêu tại mục 2.3.

### 7.3. Quản lý và kiểm soát test case

* Test case được tổ chức thành các test suite trên Qase theo từng phân hệ/use case, ví dụ: Xác thực & tài khoản, Quản lý lớp học & bài tập, Chấm chữa AI.
* Mỗi chu kỳ kiểm thử tương ứng với một test run trên Qase, ghi nhận kết quả Pass/Fail/Blocked cho từng test case.
* Test case được liên kết với yêu cầu tương ứng trong SRS (theo mã use case) để tiện đối chiếu mức độ bao phủ; khi một test case không đạt, lỗi được ghi nhận bằng một GitHub Issue liên kết ngược lại test case đó.
* Việc thêm, sửa, xóa test case hoặc test suite do Tester chính (Nguyễn Văn Tú) phụ trách; các thành viên còn lại có quyền xem test case và kết quả test run để theo dõi tiến độ.

### 7.4. Lưu trữ test case

* Test case được lưu trữ trên workspace Qase của nhóm, tổ chức theo project và test suite.
* Khi cần đối chiếu hoặc lưu trữ ngoại tuyến, test case có thể được xuất trực tiếp từ Qase.

---

## 8. Theo dõi và báo cáo lỗi

### 8.1. Quy trình xử lý lỗi

* Khi phát hiện lỗi trong quá trình chạy test case trên Qase, Tester tạo một GitHub Issue tương ứng, liên kết ngược lại test case gốc.
* Mỗi Issue được ghi nhận với đầy đủ thông tin: tiêu đề, mô tả lỗi, bước tái hiện, kết quả thực tế, kết quả mong đợi, mức độ nghiêm trọng (severity), mức độ ưu tiên (priority), use case/chức năng liên quan, thể hiện qua nhãn (label) trên GitHub.
* Issue được gán cho lập trình viên phụ trách module tương ứng (Frontend/Backend) để xử lý; lỗi liên quan pipeline AI được ưu tiên trao đổi trực tiếp với Backend Developer phụ trách tích hợp AI.
* Sau khi sửa, Tester kiểm thử lại trên Qase, cập nhật kết quả test run và đóng Issue tương ứng.

### 8.2. Phân loại mức độ nghiêm trọng

* **Critical:** gây sập hệ thống hoặc ngăn cản toàn bộ người dùng sử dụng chức năng chính (đăng nhập, nộp bài, chấm bài).
* **High:** lỗi ảnh hưởng chức năng quan trọng nhưng vẫn có cách xử lý tạm (VD: AI chấm sai định dạng nhưng có thể chấm thủ công thay thế).
* **Medium:** lỗi gây sai sót ở chức năng phụ, không ảnh hưởng trực tiếp tới tiến trình học tập (VD: hiển thị sai số liệu thống kê).
* **Low:** lỗi nhỏ, chủ yếu về giao diện hoặc trải nghiệm người dùng.

### 8.3. Phân loại mức độ ưu tiên

* **P1 – Sửa ngay:** lỗi nghiêm trọng ảnh hưởng chức năng cốt lõi (auth, nộp bài, chấm bài).
* **P2 – Ưu tiên cao:** lỗi quan trọng nhưng có thể trì hoãn ngắn hạn.
* **P3 – Trung bình:** lỗi không gây gián đoạn nhiều, có thể sửa sau khi chức năng chính ổn định.
* **P4 – Thấp:** lỗi nhỏ, có thể để lại cho phiên bản sau.

### 8.4. Báo cáo lỗi

* Trạng thái Issue trên GitHub được theo dõi theo các bước: `Open` → `In Progress` → `Resolved` → `Closed`.
* Báo cáo lỗi được tổng hợp định kỳ theo từng chu kỳ Scrum (hằng tuần).
* Kết quả xử lý lỗi, kết hợp dữ liệu từ GitHub Issues và kết quả test run trên Qase, được tổng hợp trong Test Summary Report (TSR) để đánh giá chất lượng kiểm thử của từng giai đoạn.

---

## 9. Môi trường kiểm thử

### 9.1. Phần cứng

#### Bảng 3 – Yêu cầu phần cứng


| Hardware Item                                                                  | Mục đích                                                                 | Thời gian sử dụng                      | Số lượng           | Vấn đề                                                                                             |
| :----------------------------------------------------------------------------- | :-------------------------------------------------------------------------- | :---------------------------------------- | :-------------------- | :---------------------------------------------------------------------------------------------------- |
| **Laptop/PC** (RAM ≥ 8GB, CPU i5 trở lên)                                   | Chạy môi trường phát triển, chạy test trên local                    | Toàn bộ quá trình phát triển & test | 5 (mỗi thành viên) | Cấu hình thấp có thể làm chậm tiến trình test, đặc biệt khi chạy Docker + IDE song song. |
| **Thiết bị mạng** (WiFi/Internet)                                           | Đảm bảo kết nối khi test frontend–backend và gọi API AI             | Toàn bộ quá trình test                | 1                     | Đường truyền không ổn định có thể gây gián đoạn, đặc biệt khi gọi API LLM.          |
| **Máy chủ/hạ tầng container** (Docker, môi trường giả lập production) | Triển khai hệ thống để test trên môi trường gần giống production | Giai đoạn triển khai và hoàn thiện  | 1 instance            | Giới hạn tài nguyên có thể ảnh hưởng hiệu năng khi nhiều người dùng đồng thời.      |

### 9.2. Phần mềm

#### Bảng 4 – Yêu cầu phần mềm


| Software / Công cụ                                           | Mục đích                                                                      | Thời gian sử dụng | Số lượng | Vấn đề                                                                      |
| :------------------------------------------------------------- | :------------------------------------------------------------------------------- | :------------------- | :---------- | :----------------------------------------------------------------------------- |
| **Windows 10/11**                                              | Hệ điều hành cho môi trường dev/test                                      | Toàn bộ            | 5           | Khác biệt OS có thể gây lỗi nhỏ.                                        |
| **JDK 21**                                                     | Runtime cho backend Spring Boot                                                  | Toàn bộ            | 5           | Yêu cầu đồng bộ version giữa dev/test.                                   |
| **Node.js**                                                    | Runtime cho frontend (Vite/React)                                                | Toàn bộ            | 5           | Yêu cầu đồng bộ version giữa dev/test.                                   |
| **PostgreSQL**                                                 | CSDL lưu trữ dữ liệu học tập                                               | Toàn bộ            | 1           | Dữ liệu phải được seed/test chuẩn qua Flyway migration.                 |
| **Spring Boot, Spring Data JPA + Hibernate, Flyway**           | Framework backend và quản lý migration                                        | Toàn bộ            | -           | -                                                                              |
| **ReactJS + Vite + TypeScript + Shadcn/Ant Design + Tailwind** | Xây dựng frontend                                                              | Toàn bộ            | -           | -                                                                              |
| **Docker**                                                     | Container hóa ứng dụng, môi trường giả lập production                    | Toàn bộ            | 1           | Cần đủ tài nguyên máy để chạy nhiều container.                       |
| **GitHub + GitHub Actions**                                    | Quản lý mã nguồn và CI/CD                                                   | Toàn bộ            | 1           | -                                                                              |
| **Postman**                                                    | Kiểm thử API, bao gồm API chấm tự động Đọc/Nghe                         | Toàn bộ            | 1           | -                                                                              |
| **Selenium, TestNG**                                           | Kiểm thử tự động luồng UI                                                  | Toàn bộ            | 1           | -                                                                              |
| **Qase**                                                       | Quản lý test case, tổ chức test suite và thực thi test run                 | Toàn bộ            | 1 workspace | Gói miễn phí giới hạn số lượng test case và thành viên workspace.   |
| **GitHub Issues**                                              | Quản lý và theo dõi bug, liên kết trực tiếp với mã nguồn/Pull Request | Toàn bộ            | 1           | Cần thống nhất quy ước nhãn (severity/priority) giữa các thành viên. |
| **SonarQube**                                                  | Phân tích chất lượng mã nguồn (NFR Maintainability)                       | Toàn bộ            | 1           | -                                                                              |
| **Lighthouse, Chrome DevTools**                                | Đánh giá Accessibility, hiển thị responsive (NFR Usability)                 | Toàn bộ            | 1           | -                                                                              |
| **VS Code, IntelliJ IDEA**                                     | IDE phát triển và kiểm thử                                                  | Toàn bộ            | 5           | IntelliJ Ultimate cần thiết nếu dùng tính năng nâng cao.                |

### 9.3. Dữ liệu kiểm thử

* **Dữ liệu người dùng giả lập:** tài khoản Quản lý, Giáo viên, Học viên; không dùng thông tin cá nhân thật để tránh vi phạm bảo mật (PII).
* **Dữ liệu lớp học và bài tập:** một số lớp mẫu, bài tập mẫu trên cả 4 kỹ năng Nghe – Nói – Đọc – Viết với số lượng câu hỏi vừa đủ để test.
* **Dữ liệu bài nộp:** văn bản mẫu (Viết/Đọc), file/đoạn ghi âm mẫu (Nói/Nghe) với độ dài và định dạng khác nhau để kiểm thử pipeline AI và chấm tự động.
* **Dữ liệu chấm điểm:** bộ dữ liệu mẫu cố định cho pipeline AI (input – output tham chiếu) nhằm phát hiện hồi quy khi pipeline thay đổi.
* **Bảo mật dữ liệu:** toàn bộ dữ liệu test được tạo giả lập, không chứa PII; mật khẩu được băm (hash) trước khi lưu, token không lưu dưới dạng dữ liệu gốc.
* **Phương pháp tạo dữ liệu (Seed Data):** tạo thủ công cho các bài test đơn giản/ban đầu; tạo tự động qua script seed (kết hợp Flyway) để đảm bảo tính nhất quán, bao gồm người dùng, lớp học, bài tập và bài nộp mẫu.

### 9.4. Tài liệu khác

* **Hướng dẫn sử dụng:** để test khả năng thao tác của người dùng theo từng vai trò.
* **Tài liệu cài đặt & triển khai** (README, cấu hình Docker/CI-CD): kiểm chứng việc deploy hệ thống.
* **Tài liệu quản lý test:** toàn bộ test case chi tiết được quản lý trên Qase, tham chiếu từ Test Plan.

### 9.5. Cài đặt, kiểm thử & kiểm soát môi trường

* **Thiết lập môi trường local:** cài JDK 21, Node.js, PostgreSQL, Docker, VS Code/IntelliJ cho dev và tester.
* **Thiết lập môi trường giả lập production:** container hóa bằng Docker theo kiến trúc do DevOps đề xuất.
* **Kiểm soát môi trường:** mỗi thành viên làm việc trên nhánh riêng theo quy ước `main`/`develop`/`feature-tên-tính-năng`, merge vào `develop` sau khi qua Pull Request và code review.
* Database test được migrate/seed lại định kỳ qua Flyway để đảm bảo dữ liệu chuẩn.
* Các test tự động (Selenium/TestNG, Postman) được chạy trong IntelliJ/CI pipeline, kết quả được đồng bộ vào Qase để theo dõi chung với kết quả kiểm thử thủ công.
* **Backup & rollback:** GitHub cho phép khôi phục phiên bản mã nguồn nếu có sự cố; Flyway hỗ trợ quản lý phiên bản schema cơ sở dữ liệu.

### 9.6. Bảo mật

* Tài khoản test được tạo riêng, không dùng tài khoản thật.
* Cơ chế xác thực, phân quyền theo 3 vai trò (Quản lý/Giáo viên/Học viên), mã hóa mật khẩu trước khi lưu trữ, không lưu token xác thực dưới dạng dữ liệu gốc — được kiểm thử như một phần của kiểm thử bảo mật cơ bản.
* Dữ liệu test không chứa thông tin nhạy cảm (PII).
* Môi trường giả lập production có phân quyền truy cập, chỉ nhóm phát triển/tester được quyền chỉnh sửa và deploy.
* Khóa API dịch vụ LLM được lưu trữ dưới dạng biến môi trường, không hard-code trong mã nguồn hay commit lên GitHub.

---

## 10. Sản phẩm bàn giao kiểm thử

### 10.1. Báo cáo sự cố kiểm thử (Test Incident Reports – TIRs)

* Trong quá trình kiểm thử, mọi sự cố (kết quả không mong đợi, lỗi, vấn đề) được ghi nhận thành một GitHub Issue, liên kết ngược lại test case tương ứng trên Qase.
* **TIRs bao gồm:** ID Issue, mô tả lỗi, bước tái hiện, kết quả thực tế, kết quả mong đợi, mức độ nghiêm trọng (severity), mức độ ưu tiên (priority), use case liên quan.
* **Mục đích:** đảm bảo mọi lỗi được ghi lại, theo dõi, xử lý và xác nhận sau khi fix.

### 10.2. Báo cáo tổng kết kiểm thử (Test Summary Report – TSR)

Sau khi hoàn tất mỗi giai đoạn/chu kỳ kiểm thử, nhóm lập TSR để tổng hợp kết quả, dựa trên báo cáo test run của Qase và danh sách Issue trên GitHub.

**Nội dung bao gồm:**

* Tổng số test case được thực thi, số lượng Pass/Fail/Blocked.
* Thống kê lỗi theo mức độ nghiêm trọng và tình trạng (`Open`, `In Progress`, `Resolved`, `Closed`).
* Mức độ hoàn thành yêu cầu so với SRS (36 use case) và tỷ lệ đạt của các yêu cầu phi chức năng Usability/Maintainability (mục tiêu tối thiểu 80% theo SRS mục 4).
* Đánh giá chất lượng hệ thống và mức độ sẵn sàng chuyển giai đoạn/triển khai.

Báo cáo được lưu cùng các tài liệu kiểm thử của nhóm trên OneDrive/Google Drive.

---

## 11. Lịch kiểm thử

#### Bảng 5 – Cột mốc kiểm thử (bám sát lịch trình Scrum tại Tài liệu Kế hoạch Quản lý Dự án)


| Giai đoạn                | Thời gian     | Mục tiêu phát triển hoàn thành                                                                               | Hoạt động kiểm thử tương ứng                                                                                                                           |
| :------------------------- | :------------- | :----------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Chuẩn bị**             | 26/08 – 27/08 | Cài đặt công cụ, thiết lập môi trường phát triển; hoàn thiện phân tích yêu cầu (SRS)             | Viết Test Plan tổng quát; chuẩn bị khung test case cho Auth & tài khoản                                                                                 |
| **Sprint 1**               | 09/09 – 16/09 | API và giao diện đăng ký/đăng nhập, phân quyền, quản lý tài khoản cá nhân, quản lý lớp học     | Test case cho UC01–UC10 (xác thực, tài khoản, lớp học, thành viên lớp)                                                                               |
| **Sprint 2**               | 17/09 – 30/09 | API và giao diện quản lý bài tập 4 kỹ năng; chức năng làm bài và nộp bài                            | Test case cho UC11–UC23 (vòng đời bài tập, làm bài, nộp bài, xem trạng thái)                                                                       |
| **Sprint 3**               | 01/10 – 15/10 | Tích hợp chấm bài — tự động (Đọc, Nghe), có AI hỗ trợ (Nói, Viết); chức năng quản lý điểm số | Test case cho UC24–UC31, đặc biệt kiểm thử pipeline AI với bộ dữ liệu mẫu cố định (input/output tham chiếu)                                     |
| **Sprint 4**               | 16/10 – 23/10 | Hoàn thiện trang quản trị, theo dõi tiến độ học tập, sửa lỗi tồn đọng, tối ưu giao diện          | Test case cho UC32–UC36; kiểm thử responsive/tương thích trình duyệt (Chrome, Edge, Firefox)                                                           |
| **Buffer – Hoàn thiện** | 24/10 – 16/11 | Fix bug tồn đọng, bổ sung dữ liệu seed, tối ưu UI/UX, chuẩn bị báo cáo/slide/demo                      | Regression test toàn bộ hệ thống; kiểm thử vận hành (tải vừa phải, bảo mật cơ bản, khả năng phục hồi khi AI gián đoạn); hoàn thiện TSR |

---

## 12. Vai trò và trách nhiệm trong kiểm thử

### 12.1. Nhân sự tham gia kiểm thử

#### Bảng 6 – Yêu cầu nhân sự kiểm thử


| Loại kỹ năng                | Cấp độ  | Số lượng | Nhân sự được phân công       | Thời gian cần thiết           | Vai trò                                                                                                                                    |
| :----------------------------- | :--------- | :---------- | :---------------------------------- | :------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------ |
| **Kiểm thử viên**           | Trung cấp | 1           | Nguyễn Văn Tú                    | Toàn bộ giai đoạn kiểm thử | Thiết kế và quản lý test case trên Qase, thực hiện kiểm thử thủ công/tự động, ghi nhận và báo cáo lỗi qua GitHub Issues |
| **Lập trình viên Backend**  | Trung cấp | 2           | Đoàn Thái Sơn, Phạm Minh Tuấn | Toàn bộ giai đoạn kiểm thử | Xử lý Issue được gán, tối ưu mã nguồn, hỗ trợ kiểm thử/gỡ lỗi pipeline chấm chữa AI                                       |
| **Lập trình viên Frontend** | Trung cấp | 1           | Trần Tiến Sơn                    | Toàn bộ giai đoạn kiểm thử | Xử lý Issue liên quan giao diện, kiểm tra tính tương thích trên nhiều trình duyệt                                              |
| **Quản lý dự án / DevOps** | Trung cấp | 1           | Hồ Việt Tùng                     | Tham gia ở các buổi review    | Giám sát tiến trình kiểm thử qua Qase và GitHub, phê duyệt thay đổi, phụ trách hạ tầng CI/CD phục vụ kiểm thử tự động |

### 12.2. Kế hoạch đào tạo/định hướng

* **Giới thiệu hệ thống:** PM trình bày các use case chính (đăng nhập, tổ chức lớp học, giao/làm/nộp/chấm bài trên 4 kỹ năng).
* **Đào tạo công cụ kiểm thử:**
  * Hướng dẫn Tester tạo test suite, viết test case và thực thi test run trên Qase.
  * Hướng dẫn toàn nhóm cách ghi nhận bug theo chuẩn trên GitHub Issues (bước tái hiện, ảnh chụp màn hình, nhãn mức độ nghiêm trọng, nhãn mức ưu tiên).
* **Đào tạo môi trường triển khai:** DevOps hướng dẫn cách truy cập và test trên môi trường giả lập production (Docker).
* **Quy trình phối hợp:**
  1. Tester phát hiện bug khi chạy test trên Qase → tạo GitHub Issue tương ứng.
  2. Backend/Frontend Developer nhận Issue → fix → cập nhật trạng thái Issue.
  3. Tester kiểm thử lại trên Qase, xác nhận và đóng Issue khi đạt yêu cầu.
  4. PM theo dõi toàn bộ luồng xử lý qua Qase và GitHub, xác nhận khi đạt yêu cầu.

---

## PHỤ LỤC A – BẢN GHI THAY ĐỔI


| Phiên bản | Ngày      | Người thực hiện | Mô tả thay đổi                                                            |
| :---------- | :--------- | :------------------ | :---------------------------------------------------------------------------- |
| 1.0         | 11/09/2026 | Nguyễn Văn Tú    | Bản đầu tiên, xây dựng dựa trên SRS, PP và sơ đồ ERD của dự án |

---

## PHỤ LỤC B – THUẬT NGỮ VIẾT TẮT


| STT | Thuật ngữ viết tắt | Thuật ngữ đầy đủ (Tiếng Anh)            | Giải thích                                                                         |
| :-: | :--------------------- | :--------------------------------------------- | :----------------------------------------------------------------------------------- |
|  1  | **API**                | Application Programming Interface              | Giao diện lập trình ứng dụng, cho phép frontend và backend giao tiếp         |
|  2  | **UI**                 | User Interface                                 | Giao diện người dùng                                                             |
|  3  | **UX**                 | User Experience                                | Trải nghiệm người dùng khi sử dụng hệ thống                                 |
|  4  | **DB**                 | Database                                       | Cơ sở dữ liệu                                                                    |
|  5  | **BE**                 | Backend                                        | Phần xử lý logic phía server                                                     |
|  6  | **FE**                 | Frontend                                       | Phần giao diện phía người dùng                                                 |
|  7  | **ORM**                | Object Relational Mapping                      | Công cụ ánh xạ giữa đối tượng trong code và bảng CSDL (Hibernate)         |
|  8  | **SRS**                | Software Requirements Specification            | Tài liệu đặc tả yêu cầu phần mềm                                            |
|  9  | **CRUD**               | Create – Read – Update – Delete             | Các thao tác cơ bản với dữ liệu                                               |
| 10 | **JWT**                | JSON Web Token                                 | Cơ chế xác thực người dùng                                                    |
| 11 | **LLM**                | Large Language Model                           | Mô hình ngôn ngữ lớn, được gọi qua API để hỗ trợ chấm chữa Nói/Viết |
| 12 | **TIR**                | Test Incident Report                           | Báo cáo sự cố kiểm thử                                                         |
| 13 | **TSR**                | Test Summary Report                            | Báo cáo tổng kết kiểm thử                                                      |
| 14 | **VRR**                | Validation Readiness Review                    | Đánh giá mức độ sẵn sàng cho kiểm thử xác nhận                           |
| 15 | **IRR**                | Implementation Readiness Review                | Đánh giá mức độ sẵn sàng cho triển khai                                     |
| 16 | **ORR**                | Operational Readiness Review                   | Đánh giá mức độ sẵn sàng cho vận hành                                      |
| 17 | **CI/CD**              | Continuous Integration / Continuous Deployment | Tự động tích hợp và triển khai phần mềm                                     |
| 18 | **IDE**                | Integrated Development Environment             | Môi trường phát triển tích hợp (VS Code, IntelliJ IDEA)                       |
| 19 | **PII**                | Personally Identifiable Information            | Thông tin cá nhân nhạy cảm của người dùng                                   |
| 20 | **OS**                 | Operating System                               | Hệ điều hành                                                                     |
| 21 | **QA**                 | Quality Assurance                              | Đảm bảo chất lượng phần mềm                                                  |
| 22 | **PM**                 | Project Manager                                | Người quản lý dự án                                                            |
| 23 | **NFR**                | Non-Functional Requirement                     | Yêu cầu phi chức năng                                                            |
| 24 | **SCRUM**              | Scrum Framework                                | Phương pháp phát triển phần mềm linh hoạt (Agile)                            |

---

## PHỤ LỤC C – TÀI LIỆU THAM KHẢO


| Tên tài liệu                              | Vị trí | Ngày phát hành |
| :------------------------------------------- | :------- | :---------------- |
| `01_SRS_Edit.pdf`                            | Nội bộ | 09/2026           |
| `02_PP-Quản lý dự án-Group-04.pdf`       | Nội bộ | 09/2026           |
| `00_PI-Khởi tạo dự án-Group-4.docx`      | Nội bộ | 09/2026           |
| Sơ đồ thực thể quan hệ (ERD) - Group 4 | Nội bộ | 09/2026           |

---

## PHỤ LỤC D – PHÊ DUYỆT


| Tài liệu phê duyệt bởi                                    | Ngày    |
| :------------------------------------------------------------- | :------- |
| **TS. Nguyễn Trọng Phúc**, Giảng viên hướng dẫn – UTC | 09/2026  |
| **Hồ Việt Tùng**, Project Manager                           | Nội bộ |
