# TỔNG HỢP TRELLO BOARD & CHUẨN HÓA CỘT MỐC QUAN TRỌNG (PROJECT PLAN & TEST PLAN)

> **Tài liệu tham chiếu:** Trello Board `Project1` (ID: `6a7f2e4b7b1d207eee516457`), `02_PP` (Kế hoạch dự án), và `03_TP` (Kế hoạch kiểm thử).  
> **Nguyên tắc định dạng:** Chuyển đổi toàn bộ các mô tả vi mô, liệt kê tác vụ chi tiết (micro-tasks) thành **Mục tiêu chung / Cột mốc chiến lược (Strategic Objectives & Milestones)** mang tính tổng quan, chuẩn mực cho báo cáo học thuật và kế hoạch kỹ thuật.

---

## PHẦN 1: BÁO CÁO TỔNG QUAN TRELLO TASK BOARD (`Project1`)

### 1. Thông số tổng quan
- **Tên bảng:** `Project1` (Mã định danh: `6a7f2e4b7b1d207eee516457`)
- **Mô hình quản lý:** Scrum Framework 10 Sprints độc lập kết hợp Kanban Workflow.
- **Tổng số danh sách (Lists):** 21 danh sách chức năng.
- **Tổng số thẻ công việc (Cards):** ~280 thẻ được quản lý tập trung.

### 2. Cấu trúc các nhóm danh sách trên Board

```mermaid
flowchart LR
    subgraph Docs_Pillar ["Nhóm Tài Liệu & Báo Cáo"]
        D1["00. PI (8 thẻ)"]
        D2["01. SRS (17 thẻ)"]
        D3["02. PP (7 thẻ)"]
        D4["03. TP (4 thẻ)"]
        D5["Docs (14 thẻ)"]
    end

    subgraph Active_Workflow ["Nhóm Quy Trình Vận Hành"]
        W1["Product Backlog (20 thẻ)"] --> W2["Sprint Backlog (9 thẻ)"]
        W2 --> W3["Ongoing (1 thẻ)"]
        W3 --> W4["Testing (2 thẻ)"]
        W4 --> W5["Review (0 thẻ)"]
        W3 -.-> W6["Blocked (3 thẻ)"]
    end

    subgraph Sprints_Done ["Nhóm Nghiệm Thu Hoàn Thành"]
        S1["Done Sprint 1: 14 thẻ"]
        S2["Done Sprint 2: 11 thẻ"]
        S3["Done Sprint 3: 25 thẻ"]
        S4["Done Sprint 4: 20 thẻ"]
        S5["Done Sprint 5: 22 thẻ"]
        S6["Done Sprint 6: 19 thẻ"]
        S7["Done Sprint 7: 13 thẻ"]
        S8["Done Sprint 8: 33 thẻ"]
        S9["Done Sprint 9: 0 thẻ (Hồi quy)"]
        S10["Done Sprint 10: 25 thẻ"]
    end
```

### 3. Thống kê phân bổ thẻ công việc theo chu kỳ Sprint

| Phân Loại Danh Sách | Số Lượng Thẻ | Trọng Tâm Nghiệp Vụ Chính |
| :--- | :---: | :--- |
| **Done (Sprint 1)** | 14 | Khởi tạo khung giao diện, đặc tả API và cấu trúc cơ sở dữ liệu nền tảng. |
| **Done (Sprint 2)** | 11 | Hoàn thiện không gian lớp học và quản lý bài tập học viên cơ bản. |
| **Done (Sprint 3)** | 25 | Xây dựng API và giao diện nộp bài, chấm bài, đánh giá học viên. |
| **Done (Sprint 4)** | 20 | Tích hợp AI trợ lý, công cụ tự động hóa và phân hệ báo cáo Admin. |
| **Done (Sprint 5)** | 22 | Xây dựng Teacher Grading Studio, bộ test tự động và luồng chấm chữa. |
| **Done (Sprint 6)** | 19 | Kiểm soát hạn nộp, đồng bộ lưu trữ âm thanh S3 và tối ưu hóa xử lý lỗi. |
| **Done (Sprint 7)** | 13 | Giảm độ trễ hệ thống, tối ưu hóa pipeline media và kiểm thử tự động giao diện. |
| **Done (Sprint 8)** | 33 | Ổn định hóa nghiệp vụ, cơ chế dự phòng khi lỗi và kiểm soát bảo mật dữ liệu. |
| **Done (Sprint 9)** | 0 | Chu kỳ tập trung kiểm thử hồi quy toàn diện, đánh giá hiệu năng hệ thống. |
| **Done (Sprint 10)** | 25 | Tinh chỉnh giao diện theo phản hồi thực tế, tối ưu âm thanh và đóng gói hoàn thiện. |
| **Khối Vận Hành & Tài Liệu** | 97 | Bao gồm Backlogs, tài liệu học thuật (PI, SRS, PP, TP) và các tác vụ đang kiểm thử. |

---

## PHẦN 2: CHUẨN HÓA CỘT MỐC QUAN TRỌNG - KẾ HOẠCH DỰ ÁN (`02_PP`)

Thay vì liệt kê các tác vụ kỹ thuật chi tiết (như mã hóa JWT, cài đặt PostgreSQL, Docker, tên thư viện), bảng cột mốc được tinh chỉnh thành **Mục tiêu chung của từng giai đoạn phát triển**:

### Bảng Cột Mốc Hoàn Thành Dự Kiến (Chuẩn hóa Mục Tiêu Chung)

| Thời Gian / Chu Kỳ | Mục Tiêu Chung & Cột Mốc Trọng Tâm |
| :--- | :--- |
| **26/08 – 27/08 (Sprint 0)** | **Khởi Động Dự Án & Hoàn Thiện Hồ Sơ Ban Đầu:**<br>Thiết lập môi trường làm việc kỹ thuật chuẩn hóa; hoàn thành hồ sơ Khởi tạo Dự án (PI) và Đặc tả Yêu cầu Phần mềm (SRS). |
| **09/09 – 16/09 (Sprint 1)** | **Thiết Lập Nền Tảng Định Danh & Quản Trị Người Dùng:**<br>Hoàn thiện cơ chế xác thực an toàn, quản lý hồ sơ thông tin người dùng và phân quyền truy cập đa vai trò. |
| **17/09 – 23/09 (Sprint 2)** | **Phát Triển Phân Hệ Quản Lý Lớp Học & Bài Tập:**<br>Xây dựng cấu trúc dữ liệu cốt lõi, quản lý vòng đời bài tập đa kỹ năng và phân công lớp giảng dạy. |
| **24/09 – 30/09 (Sprint 3)** | **Xây Dựng Không Gian Làm Bài & Nộp Bài Trực Tuyến:**<br>Triển khai giao diện thi 4 kỹ năng cho học viên, hỗ trợ lưu trữ bài làm liên tục và điều phối lượt nộp bài. |
| **01/10 – 08/10 (Sprint 4)** | **Tự Động Hóa Đánh Giá & Tích Hợp Trí Tuệ Nhân Tạo:**<br>Phát triển cơ chế tự động chấm điểm khách quan và tích hợp trợ lý AI phân tích ngôn ngữ. |
| **09/10 – 15/10 (Sprint 5)** | **Xây Dựng Trung Tâm Chấm Bài & Phản Hồi Kết Quả:**<br>Thiết lập không gian làm việc chuyên sâu cho giáo viên, thẩm định gợi ý AI và công bố kết quả học tập. |
| **16/10 – 23/10 (Sprint 6)** | **Phát Triển Báo Cáo Thống Kê & Quản Trị Học Vụ:**<br>Cung cấp bảng chỉ số toàn diện cho nhà quản lý về tiến độ học tập, phổ điểm và lưu trữ dữ liệu trung tâm. |
| **24/10 – 30/10 (Sprint 7)** | **Tối Ưu Hóa Trải Nghiệm Người Dùng & Xử Lý Đa Phương Tiện:**<br>Hoàn thiện luồng làm bài liên hoàn, nâng cao chất lượng xử lý âm thanh và tối ưu giao diện trực quan. |
| **31/10 – 06/11 (Sprint 8)** | **Tăng Cường Độ Tin Cậy & Ổn Định Nghiệp Vụ:**<br>Thiết lập cơ chế phòng ngừa rủi ro khi hệ thống gián đoạn, bảo toàn dữ liệu bài nộp và kiểm soát lịch sử chấm điểm. |
| **07/11 – 13/11 (Sprint 9)** | **Kiểm Thử Hồi Quy Toàn Diện & Đánh Giá Chất Lượng:**<br>Đo lường độ chịu tải của hệ thống, kiểm định tính toàn vẹn của toàn bộ luồng nghiệp vụ và chuẩn hóa tiêu chuẩn vận hành. |
| **14/11 – 22/11 (Sprint 10)** | **Đóng Gói Triển Khai & Nghiệm Thu Sản Phẩm:**<br>Hoàn thiện cấu hình vận hành thực tế, rà soát tổng thể toàn hệ thống và nghiệm thu bảo vệ đồ án. |

---

## PHẦN 3: CHUẨN HÓA CỘT MỐC QUAN TRỌNG - KẾ HOẠCH KIỂM THỬ (`03_TP`)

Loại bỏ việc liệt kê số lượng test case, tên tệp mã nguồn kiểm thử hoặc thông số kỹ thuật nội bộ; định hình lại thành **Mục tiêu kiểm thử chiến lược** tương ứng với từng giai đoạn:

### Bảng Cột Mốc Kiểm Thử Theo Lịch Trình (Chuẩn hóa Mục Tiêu Chung)

| Sprint / Giai Đoạn | Thời Gian | Mục Tiêu Phát Triển Chung | Mục Tiêu Kiểm Thử Chiến Lược |
| :---: | :---: | :--- | :--- |
| **Sprint 0** | 26/08 – 27/08 | Chuẩn bị hạ tầng kỹ thuật và hoàn thiện hồ sơ yêu cầu. | **Xác lập Tiêu chuẩn & Kế hoạch Kiểm thử Tổng thể:**<br>Xây dựng khung kiểm thử, ma trận truy xuất yêu cầu và chuẩn hóa quy trình đảm bảo chất lượng. |
| **Sprint 1** | 09/09 – 16/09 | Nền tảng định danh, tài khoản và phân quyền truy cập. | **Kiểm định Cơ chế Bảo mật & Phân quyền:**<br>Xác thực tính toàn vẹn của luồng đăng nhập và khả năng phân tách quyền hạn giữa các vai trò. |
| **Sprint 2** | 17/09 – 23/09 | Cấu trúc dữ liệu lớp học và quản lý bài tập đa kỹ năng. | **Kiểm định Nghiệp vụ Khóa học & Đề thi:**<br>Đảm bảo tính nhất quán trong cấu hình đề bài, hạn nộp và vòng đời phát hành bài tập. |
| **Sprint 3** | 24/09 – 30/09 | Giao diện và luồng làm bài, nộp bài trực tuyến. | **Kiểm thử Tính Toàn Vẹn Luồng Làm Bài:**<br>Đảm bảo trải nghiệm làm bài thông suốt, khả năng lưu nháp tức thời và thực thi đúng giới hạn lượt làm. |
| **Sprint 4** | 01/10 – 08/10 | Chấm tự động khách quan và tích hợp trợ lý AI. | **Kiểm thử Độ Chính Xác Chấm Điểm & Đánh Giá AI:**<br>Đo lường độ chuẩn xác của thuật toán chấm và tính tin cậy của trợ lý AI phân tích ngôn ngữ. |
| **Sprint 5** | 09/10 – 15/10 | Không gian chấm bài chuyên sâu và trả kết quả. | **Kiểm thử Luồng Tương Tác Sư Phạm & Nhận Xét:**<br>Đảm bảo quy trình giáo viên thẩm định, bổ sung nhận xét và công bố kết quả diễn ra chính xác. |
| **Sprint 6** | 16/10 – 23/10 | Báo cáo quản trị học vụ và tối ưu hóa dữ liệu. | **Kiểm thử Tính Toàn Vẹn Báo Cáo & Dữ Liệu:**<br>Xác thực số liệu thống kê quản lý, phổ điểm học tập và khả năng lưu trữ tập trung an toàn. |
| **Sprint 7** | 24/10 – 30/10 | Trải nghiệm thi liên hoàn và xử lý âm thanh. | **Kiểm thử Trải Nghiệm Giao Diện & Đa Phương Tiện:**<br>Đảm bảo tính tương thích hiển thị trên các thiết bị và độ ổn định của luồng thu/phát âm thanh. |
| **Sprint 8** | 31/10 – 06/11 | Ổn định hóa nghiệp vụ và xử lý ngoại lệ. | **Kiểm thử Khả Năng Phục Hồi & Phòng Ngừa Rủi Ro:**<br>Xác thực cơ chế xử lý khi dịch vụ gián đoạn và tính minh bạch của nhật ký điều chỉnh điểm. |
| **Sprint 9** | 07/11 – 13/11 | Kiểm định tổng thể và đánh giá chất lượng phi chức năng. | **Kiểm Định Chất Lượng Toàn Diện & Tải Hệ Thống:**<br>Đo lường hiệu năng chịu tải dưới áp lực cao và xác nhận độ ổn định của toàn bộ ca sử dụng. |
| **Sprint 10** | 14/11 – 22/11 | Đóng gói sản phẩm hoàn chỉnh và nghiệm thu đồ án. | **Kiểm Thử Nghiệm Thu & Sẵn Sàng Vận Hành:**<br>Đánh giá mức độ hoàn thiện cuối cùng trên môi trường triển khai thực tế phục vụ nghiệm thu đồ án. |

---

## PHẦN 4: KHUYẾN NGHỊ ÁP DỤNG VÀO BÁO CÁO LATEX

1. **Đối với `02_PP` (`Chapter_06.tex`):**
   - Thay thế nội dung bảng `tab:hoan-thanh-du-kien` bằng bảng mục tiêu chung tại **Phần 2**.
   - Bỏ các mô tả dài dòng về tên thư viện công nghệ nội bộ để bảng trình bày thoáng đãng, mang tính quản trị dự án chuyên nghiệp.
2. **Đối với `03_TP` (`11.tex`):**
   - Thay thế nội dung bảng `tab:lich` bằng bảng mục tiêu kiểm thử chiến lược tại **Phần 3**.
   - Giữ nguyên cấu trúc cột `Thời gian` và `Mục tiêu phát triển`, chỉ điều chỉnh cột nội dung kiểm thử sang ngôn ngữ mục tiêu chung thay vì liệt kê số lượng test case.
