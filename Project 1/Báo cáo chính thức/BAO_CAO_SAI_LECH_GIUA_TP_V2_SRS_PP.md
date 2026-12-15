# BÁO CÁO ĐỐI SOÁT SAI LỆCH VÀ MÂU THUẪN GIỮA TP V2, SRS VÀ PP
## Dự án: EnglishHub (Website Quản lý Bài tập và Chấm chữa Tiếng Anh Thông minh)
**Ngày thực hiện:** 15/11/2026  
**Phạm vi đối soát:** 
- Kế hoạch kiểm thử phiên bản mới: `overleaf_reports/Project_1/final_2/reports/03_TP_v2.tex` (đã cập nhật 24 hạng mục theo `thay-đổi-tp.txt`)
- Đặc tả yêu cầu phần mềm: `overleaf_reports/Project_1/final_2/reports/01_SRS.tex` và các chương trong `Chapter/*.tex`
- Kế hoạch quản lý dự án: `overleaf_reports/Project_1/final_2/reports/02_PP.tex` và các chương trong `02_Chapters/*.tex`
- **Nguyên tắc thực hiện:** Rà soát, trích dẫn đối chiếu và lập danh mục sai lệch dạng Markdown; **TUYỆT ĐỐI KHÔNG CHỈNH SỬA BẤT KỲ TỆP NỘI DUNG NÀO TRONG BÁO CÁO (CÁC FILE .TEX TRÊN CẢ LOCAL VÀ OVERLEAF GIỮ NGUYÊN 100%)**.

---

## 1. TỔNG QUAN KẾT QUẢ ĐỐI SOÁT

Sau khi kế hoạch kiểm thử được cập nhật thành bản `03_TP_v2.tex` nhằm phản ánh đúng thực tế triển khai (loại bỏ k6, bỏ Firefox, lấy Qase làm Source of Truth duy nhất, chuẩn hóa lại quy trình Handoff và ORR, loại bỏ kiểm tra User Manual), nhóm kiểm duyệt đã tiến hành đối soát chéo toàn diện với tài liệu **SRS (Software Requirements Specification)** và **PP (Project Plan)** trong thư mục `final_2`.

Kết quả phát hiện **8 nhóm sai lệch / mâu thuẫn liên tài liệu** giữa `03_TP_v2.tex`, `SRS` và `PP`, cùng với **1 điểm tồn đọng mâu thuẫn nội bộ** ngay bên trong `03_TP_v2.tex`.

---

## 2. MA TRẬN TỔNG HỢP CÁC ĐIỂM SAI LỆCH

| STT | Vấn đề / Khía cạnh | Trong Kế hoạch kiểm thử (`03_TP_v2.tex`) | Trong Đặc tả yêu cầu (`01_SRS` + `Chapter/`) | Trong Kế hoạch dự án (`02_PP` + `02_Chapters/`) | Mức độ nghiêm trọng |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **SL-01** | **Kiểm thử tải & Hiệu năng (k6, P95, Load Testing)** | **Loại bỏ hoàn toàn** k6, kịch bản tải, chỉ số P95, kiểm thử chịu tải. Định nghĩa lại Operational Testing chỉ đo lỗi DB, AI timeout, exception. | `Chapter 2` (dòng 22) vẫn ghi `k6 Load Testing`; Trang đầu bảng nhiệm vụ ghi Tester kiểm thử `hiệu năng`. | `Chapter 5` (dòng 110) ghi có kiểm thử hiệu năng; `Chapter 6` (dòng 100) Sprint 9 cam kết `Đo lường độ chịu tải`; dòng 235 ghi rõ công cụ `k6`. | **RẤT CAO** |
| **SL-02** | **Trình duyệt hỗ trợ (Mozilla Firefox)** | **Loại bỏ Mozilla Firefox** khỏi danh sách trình duyệt kiểm thử (chỉ kiểm thử Google Chrome & Microsoft Edge). | `Chapter 4` (USA-05) chỉ kiểm tra Chrome & Edge. *(Khớp với TP v2)*. | `Chapter 4` (dòng 45) phần Ràng buộc ghi rõ: *"Hệ thống cần chạy ổn định trên ... Mozilla Firefox"*. | **CAO** |
| **SL-03** | **Quản lý ca kiểm thử (Source of Truth: Qase vs Excel)** | **Qase là Source of Truth duy nhất**; Excel chỉ là công cụ hỗ trợ bổ trợ để xuất dữ liệu, backup; bỏ cơ chế đồng bộ song hành. | `Chapter 4` (dòng 61) ghi *"Excel hoặc Qase"* (coi như hai công cụ tương đương). | `Chapter 6` (dòng 232) chỉ ghi chung chung *"Hệ thống quản lý kiểm thử chuyên dụng kết hợp Traceability Matrix"*. | **TRUNG BÌNH** |
| **SL-04** | **Tài liệu Hướng dẫn sử dụng (User Manual)** | **Loại bỏ việc kiểm tra User Manual** khỏi tiêu chí kiểm thử vì nhóm không viết tài liệu này. | Không yêu cầu viết User Manual trong NFR. *(Khớp với TP v2)*. | `Chapter 6` (dòng 308) Giai đoạn chuyển giao cam kết: *"sản phẩm được chuyển giao kèm theo đầy đủ các tài liệu hướng dẫn sử dụng"*. | **CAO** |
| **SL-05** | **Độ bao phủ mã nguồn (Code Coverage 80% & NFR Table)** | Bỏ câu "bao phủ mã nguồn ≥ 80%"; Bảng 2 NFR **xóa cụm "mức đạt tối thiểu 80%" và xóa cột "Mức đạt"**. | `Chapter 4` (MAI-05, dòng 113, 132) vẫn quy định rõ: *"hướng tới mục tiêu độ bao phủ mã nguồn tối thiểu 80% cho các thành phần giao diện cốt lõi"*. | Không quy định số % cụ thể cho từng tầng, chỉ yêu cầu vượt qua Quality Gates. | **TRUNG BÌNH** |
| **SL-06** | **Thẩm quyền phê duyệt & Quy trình chuyển Done** | Tester xác nhận kết quả Pass/Fail trên Qase làm căn cứ để **nhóm cùng xem xét** duyệt PR và đóng task Done; bỏ quyền độc quyền tuyệt đối của Tester. | Không can thiệp vào quy trình quản trị dự án. | `Chapter 6` (dòng 115) ghi Trello Review *"chờ Project Manager nghiệm thu và phê duyệt cuối cùng"*. (Mâu thuẫn với AGENTS.md Tester độc quyền). | **TRUNG BÌNH** |
| **SL-07** | **Công nghệ kiểm thử tích hợp (Spring Boot Test, Testcontainers)** | Bổ sung cụ thể **Spring Boot Test** và **Testcontainers** cho Backend; phân biệt AI Mock vs Real API. | `Chapter 2` chỉ liệt kê JUnit 5, Mockito, Pytest, Vitest, Selenium (chưa cập nhật Testcontainers). | `Chapter 6` chỉ liệt kê JUnit 5, Mockito, Pytest, Vitest, Selenium (chưa cập nhật Testcontainers). | **THẤP** (Độ lệch kỹ thuật) |
| **SL-08** | **Nhiệm vụ của Tester trong Bảng phân công nhân sự** | Tester chỉ kiểm thử chức năng, giao diện, bảo mật, xử lý ngoại lệ; **không còn kiểm thử hiệu năng**. | `01_SRS.tex` (dòng 563) Bảng phân công nhân sự ghi: Tester kiểm thử *"chức năng, giao diện và hiệu năng"*. | `02_PP.tex` (dòng 563) Bảng phân công nhân sự ghi: Tester kiểm thử *"chức năng, giao diện và hiệu năng"*. | **TRUNG BÌNH** |
| **SL-09** | **Tồn đọng nội bộ trong TP v2 (Bảng 3 - Tính năng không test)** | Các chương 1, 2, 4, 9, 10 đã xóa sạch kiểm thử tải, nhưng tại **Bảng 3 dòng 828** vẫn còn sót câu ghi nhóm vẫn làm kiểm thử tải ở quy mô lớp học. | — | — | **TRUNG BÌNH** (Lỗi tự mâu thuẫn) |

---

## 3. PHÂN TÍCH CHI TIẾT TỪNG ĐIỂM SAI LỆCH

### SL-01: Cắt bỏ k6 & Đo kiểm tải / Hiệu năng hệ thống (Load & Performance Testing)
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại Chương 1: Đã xóa cụm "Kiểm thử API & Hiệu năng: ... và kịch bản đo kiểm tải, hiệu năng hệ thống".
  - Tại Chương 2 (mục 2.4 - Rủi ro): Đã xóa giải pháp phòng ngừa *"Rủi ro này được kiểm soát bằng các kịch bản kiểm thử tải (load testing)"*.
  - Tại Chương 3, 4, 5: Chuyển hoàn toàn nội dung "Kiểm thử vận hành (Operational Testing)" sang đánh giá khả năng xử lý ngoại lệ, sự cố mất kết nối CSDL, dịch vụ AI timeout/rate limit, bảo toàn dữ liệu và hiển thị thông báo lỗi thân thiện.
  - Tại Chương 9, 10: Xóa bỏ Test Suite k6, xóa kết quả đo lường P95 khỏi tiêu chí Báo cáo tổng kết kiểm thử (TSR).
- **Vị trí mâu thuẫn trong SRS**:
  - File `final_2/reports/Chapter/CongCuVaCongNgheSuDung.tex` (dòng 22):
    ```latex
    \item \textbf{Kiểm thử tự động hóa:} JUnit 5, Mockito cho Backend; Vitest và React Testing Library cho Frontend; Pytest cho AI Service; Selenium WebDriver cho kiểm thử E2E luồng giao diện; k6 Load Testing kiểm thử tải và thời gian đáp ứng API.
    ```
  - File `final_2/reports/01_SRS.tex` (dòng 563):
    `\textbf{Nhiệm vụ chính:} ... phát hiện các lỗi về chức năng, giao diện và hiệu năng.`
- **Vị trí mâu thuẫn trong PP**:
  - File `final_2/reports/02_Chapters/Chapter_05.tex` (dòng 110):
    `\textbf{Tích hợp và kiểm thử:} ... Triển khai chu trình kiểm thử đa tầng bao gồm: kiểm thử đơn vị, kiểm thử tích hợp, kiểm thử bảo mật cơ bản và kiểm thử hiệu năng, ...`
  - File `final_2/reports/02_Chapters/Chapter_06.tex` (dòng 98–100 - Bảng tiến độ Sprint 9):
    ```latex
    07/11 – 13/11 (Sprint 9) &
    \textbf{Kiểm Thử Hồi Quy Toàn Diện \& Đánh Giá Chất Lượng:} \newline
    Đo lường độ chịu tải của hệ thống, kiểm định tính toàn vẹn của toàn bộ luồng nghiệp vụ và chuẩn hóa tiêu chuẩn vận hành.
    ```
  - File `final_2/reports/02_Chapters/Chapter_06.tex` (dòng 235 - Testing Stack):
    `\item \textit{Kiểm thử tải và hiệu năng:} \textbf{k6}, đo lường độ chịu tải và khả năng đáp ứng đồng thời theo các chỉ số yêu cầu phi chức năng.`
- **Hệ quả & Đánh giá rủi ro**:
  - Đây là sai lệch có mức độ nghiêm trọng **cao nhất**. Người đọc hoặc hội đồng chấm đồ án khi xem xét Kế hoạch dự án (PP) và Công cụ công nghệ (SRS) sẽ thấy nhóm cam kết kiểm thử tải bằng `k6` và dành hẳn thời gian tại Sprint 9 để đo tải. Nhưng khi lật sang Kế hoạch kiểm thử (`03_TP_v2.tex`), nhóm lại hoàn toàn không thực hiện đo tải bằng k6.

---

### SL-02: Phạm vi Trình duyệt được Hỗ trợ và Kiểm thử (Mozilla Firefox)
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại mục 2.2 (Giả định & Ràng buộc) và 2.3 (Phạm vi phần cứng/phần mềm): Đã xóa hoàn toàn `Mozilla Firefox`. Hệ thống chỉ kiểm thử trên `Google Chrome` và `Microsoft Edge` (trên máy tính desktop và giao diện responsive mobile).
- **So sánh với SRS**:
  - Trong `final_2/reports/Chapter/YeuCauPhiChucNang.tex` (dòng 20 & 46):
    `USA-05: Trên Chrome và Edge trong điều kiện nêu tại mục 4.1.1, các màn thuộc phạm vi kiểm tra không che khuất trường nhập hoặc nút thao tác chính...`
    -> **SRS và TP v2 hoàn toàn đồng nhất** (cả hai đều chỉ cam kết Chrome và Edge).
- **Vị trí mâu thuẫn trong PP**:
  - File `final_2/reports/02_Chapters/Chapter_04.tex` (mục 4.2 - Ràng buộc, dòng 45):
    ```latex
    \item Hệ thống cần chạy ổn định trên các trình duyệt web phổ biến, cụ thể là Google Chrome, Microsoft Edge và Mozilla Firefox ở các phiên bản mới nhất ở thời điểm hiện tại.
    ```
- **Hệ quả & Đánh giá rủi ro**:
  - Tài liệu PP đặt ra một **Ràng buộc dự án (Project Constraint)** mang tính cam kết pháp lý/học phần là hệ thống PHẢI chạy ổn định trên cả Mozilla Firefox. Tuy nhiên, TP v2 đã tự ý cắt bỏ việc kiểm thử trên Firefox. Nếu bảo vệ đồ án mà giảng viên yêu cầu mở trên Firefox, nhóm sẽ bị bắt lỗi không đáp ứng đúng ràng buộc trong PP.

---

### SL-03: Định vị Nguồn Dữ liệu gốc (Source of Truth) cho Test Case: Qase vs Excel
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại các mục 2.2, 3.2, 4.3, 5.3, 7.1, 7.2, 10.4, 12: Đã chuẩn hóa triệt để: **Qase là nền tảng quản lý tập trung và là Source of Truth duy nhất**. Toàn bộ Test Suite, Test Case, Test Run, minh chứng Pass/Fail/Blocked được lưu trữ trực tiếp trên Qase.
  - Bảng tính Excel chỉ là công cụ hỗ trợ bổ trợ (khi cần trích xuất offline, backup, lập báo cáo tổng hợp) và **không đóng vai trò là nguồn dữ liệu gốc, không bắt buộc đồng bộ song hành 2 chiều liên tục**.
  - Đã loại bỏ hoàn toàn khái niệm "Master Test Case Matrix" độc quyền trên Excel.
- **Vị trí mâu thuẫn / Chưa chuẩn hóa trong SRS**:
  - File `final_2/reports/Chapter/YeuCauPhiChucNang.tex` (dòng 61):
    `\item \textbf{Excel hoặc Qase:} quản lý danh sách tình huống, kết quả và liên kết minh chứng.`
    -> SRS đặt chữ "hoặc", nghĩa là cho phép dùng Excel HOẶC Qase ngang hàng nhau, chưa phản ánh được mô hình kiến trúc kiểm thử phân cấp (Qase = chính, Excel = phụ) như TP v2.
- **Vị trí trong PP**:
  - File `final_2/reports/02_Chapters/Chapter_06.tex` (dòng 232):
    `\item \textit{Quản lý test case và defect tracking:} Hệ thống quản lý kiểm thử chuyên dụng kết hợp ma trận truy xuất nguồn gốc yêu cầu (Traceability Matrix).`
    -> PP chỉ gọi chung là "Hệ thống quản lý kiểm thử chuyên dụng", chưa ghi danh tính rõ ràng của Qase.

---

### SL-04: Cam kết Chuyển giao Tài liệu Hướng dẫn Sử dụng (User Manual)
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại Chương 3: Đã chủ động loại bỏ tiêu chí kiểm thử *"Kiểm tra tài liệu hướng dẫn sử dụng để đảm bảo người dùng thao tác trực quan"* với giải trình thực tế của nhóm: *"nhóm không viết tài liệu hướng dẫn sử dụng"*.
- **Vị trí mâu thuẫn trong PP**:
  - File `final_2/reports/02_Chapters/Chapter_06.tex` (mục 6.3.2 - Quản lý vòng đời và chuyển giao, dòng 308):
    ```latex
    \item \textbf{Giai đoạn chuyển giao:} khi toàn bộ các chu kỳ đã hoàn tất và hệ thống đạt được các yêu cầu đã đề ra, sản phẩm được chuyển giao kèm theo đầy đủ các tài liệu hướng dẫn sử dụng và tài liệu hướng dẫn bảo trì hệ thống.
    ```
- **Hệ quả & Đánh giá rủi ro**:
  - PP cam kết sản phẩm cuối cùng bàn giao sẽ có **"đầy đủ các tài liệu hướng dẫn sử dụng"**, trong khi TP v2 lại viện lý do "nhóm không viết tài liệu hướng dẫn sử dụng" để gạch bỏ tiêu chí nghiệm thu tài liệu này. Đây là sự mâu thuẫn trực tiếp giữa cam kết bàn giao (Deliverables) của Quản lý dự án và Phạm vi nghiệm thu của Đội kiểm thử.

---

### SL-05: Tiêu chuẩn Độ bao phủ Mã nguồn (Code Coverage 80%) & Bảng NFR
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại Chương 4 (mục 4.1): Xóa bỏ câu *"Đảm bảo độ bao phủ mã nguồn ≥ 80%"* ở Unit Test Backend, thay bằng liệt kê chi tiết các công cụ (JUnit/Jupiter, Mockito, Spring Boot Test, Testcontainers).
  - Tại Chương 6 (Bảng 2 - Yêu cầu phi chức năng): Xóa bỏ dòng chữ *"với mức đạt tối thiểu 80% mỗi nhóm"* và xóa hẳn cột *"Mức đạt"* để không bị ràng buộc bởi con số 80% định lượng cơ học.
- **Vị trí mâu thuẫn trong SRS**:
  - File `final_2/reports/Chapter/YeuCauPhiChucNang.tex` (Bảng `tab:nfr_maintainability`, mã `MAI-05`, dòng 113):
    ```latex
    \textbf{MAI-05} & Có bộ kiểm thử để kiểm tra lại các chức năng trọng yếu sau thay đổi. & Hệ thống phải có bộ kiểm thử hồi quy cho các chức năng trọng yếu (xác thực, tạo bài tập, làm bài tập và chấm bài). Các thành phần giao diện người dùng cốt lõi phải được xây dựng kịch bản kiểm thử tự động, hướng tới mục tiêu độ bao phủ mã nguồn (code coverage) tối thiểu 80\% cho các chỉ số cơ bản (statements, branches, functions, lines) để đảm bảo độ tin cậy sau các lần cập nhật. & Regression test; Vitest/React Testing Library; JUnit/Mockito; Pytest; Selenium; báo cáo coverage; SonarQube (hỗ trợ). \\ \hline
    ```
  - Cùng file, dòng 132:
    `\hspace*{2em}Ngưỡng coverage 80\% tại \texttt{MAI-05} được đặt ra làm mục tiêu đo lường mức độ bao phủ mã nguồn cho các thành phần giao diện trọng yếu của hệ thống.`
- **Hệ quả & Đánh giá rủi ro**:
  - SRS NFR đặt ra chỉ số đo lường chất lượng định lượng cụ thể: **Code coverage ≥ 80%** cho các component Frontend cốt lõi. Tuy nhiên, TP v2 đã gỡ bỏ hoàn toàn cột đánh giá "Mức đạt" và gỡ bỏ con số 80% khỏi bảng NFR của kế hoạch kiểm thử. Khi nghiệm thu chất lượng mã nguồn, sẽ thiếu căn cứ đối chiếu giữa kết quả thực tế và yêu cầu trong SRS.

---

### SL-06: Thẩm quyền Phê duyệt Nghiệm thu và Quy trình Đóng Task (Review / Done / Handoff)
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại mục 5.3 và Chương 12 (Handoff Flow): Định nghĩa lại quy trình theo hướng phối hợp tập thể:
    - Bước 1: Developer hoàn thành, tự kiểm tra ban đầu và bàn giao phiên bản kèm mô tả thay đổi.
    - Bước 2: Tester thực thi các Test Case trên Qase, ghi nhận kết quả Pass/Fail/Blocked trong Test Run.
    - Bước 3: Tester mở GitHub Issues cho các lỗi phát hiện; Developer sửa lỗi và cập nhật trên Trello.
    - Bước 4: Tester kiểm thử lại trên Qase. **Kết quả đạt yêu cầu là cơ sở để "nhóm xem xét" đóng Issue, phê duyệt PR vào `develop` và cập nhật thẻ sang Done.**
    - Loại bỏ quy định độc quyền: *"chỉ duy nhất Tester chính (Nguyễn Văn Tú) có thẩm quyền xác nhận đạt yêu cầu kiểm thử và phê duyệt nghiệm thu hoàn thành (Done)"*.
- **Vị trí mâu thuẫn trong PP & Quy ước nhóm**:
  - File `final_2/reports/02_Chapters/Chapter_06.tex` (dòng 115 - Quy trình Trello):
    `\texttt{Review} (các tính năng đã test ĐẠT, chờ Project Manager nghiệm thu và phê duyệt cuối cùng).`
    -> PP quy định **Project Manager (Hồ Việt Tùng)** mới là người có quyền tối cao nghiệm thu và duyệt cuối cùng để chuyển sang Done.
  - File `final_2/reports/02_Chapters/Chapter_05.tex` (dòng 139 - Tiêu chí nghiệm thu):
    `Hạng mục đã được thành viên phụ trách Kiểm thử (Tester) xác nhận đạt (Passed) toàn bộ các kịch bản kiểm thử liên quan trên hệ thống quản lý kiểm thử trước khi chính thức nghiệm thu hoàn thành chu kỳ.`
  - Ngược lại, trong file quy ước nội bộ `AGENTS.md` (DoD) lại ghi:
    `Only @tester has the authority to approve PRs and move Trello cards to Done (Sprint X).`
- **Hệ quả & Đánh giá rủi ro**:
  - Có sự không nhất quán giữa 3 góc nhìn:
    1. PP: PM duyệt cuối cùng tại cột Review trên Trello.
    2. AGENTS.md: Duy nhất Tester có quyền duyệt PR và kéo Done trên Trello.
    3. TP v2: Tester xác nhận Pass trên Qase; việc duyệt PR và kéo Done do "cả nhóm cùng xem xét".

---

### SL-07: Khung Công nghệ Kiểm thử Mới (Spring Boot Test, Testcontainers, Mock vs Real AI)
- **Vị trí và Nội dung trong `03_TP_v2.tex`**:
  - Tại Chương 4 (mục 4.1):
    - Backend: Bổ sung **Spring Boot Test** và **Testcontainers** cho kiểm thử tích hợp với cơ sở dữ liệu và các thành phần liên quan.
    - AI Service: Phân tách rõ ràng giữa kiểm thử sử dụng **Mock** với kiểm thử tích hợp dịch vụ AI thực tế qua **Pytest**.
- **So sánh với SRS & PP**:
  - File `final_2/reports/Chapter/CongCuVaCongNgheSuDung.tex` (mục 2.3) và `final_2/reports/02_Chapters/Chapter_06.tex` (mục 6.2.1):
    Cả hai tài liệu này chỉ liệt kê bộ công cụ cơ bản gồm: JUnit 5, Mockito, Vitest, React Testing Library, Pytest, Selenium. Hoàn toàn chưa đề cập đến **Spring Boot Test** hay **Testcontainers**.
- **Đánh giá**:
  - Đây là sự phát triển nâng cấp kỹ thuật thực tế rất tốt của đội ngũ phát triển và kiểm thử được ghi nhận trong TP v2. Tuy nhiên, hai tài liệu nền tảng đi trước (SRS và PP) chưa được bổ sung các công nghệ này vào danh mục giải pháp kỹ thuật chung của dự án.

---

### SL-08: Trách nhiệm Kiểm thử Hiệu năng trong Bảng Phân công Nhân sự
- **Vị trí mâu thuẫn**:
  - Trang đầu của `01_SRS.tex` (dòng 563) và `02_PP.tex` (dòng 563) - Bảng phân công nhiệm vụ:
    ```latex
    Tester & Nguyễn Văn Tú & 
    \textbf{Nhiệm vụ chính:} Phân tích yêu cầu và xây dựng test case phù hợp cho từng chức năng. Thực hiện kiểm thử phần mềm bằng phương pháp thủ công hoặc tự động nhằm phát hiện các lỗi về chức năng, giao diện và hiệu năng. Phối hợp với nhóm Dev để tái hiện và khắc phục lỗi trước khi phát hành. \newline
    ```
- **So sánh với `03_TP_v2.tex`**:
  - Trong TP v2, Tester Nguyễn Văn Tú không còn thực hiện bất kỳ nhiệm vụ đo lường hay kiểm thử hiệu năng nào nữa, mà chỉ tập trung vào kiểm thử chức năng, giao diện, bảo mật và xử lý ngoại lệ. Cụm từ "và hiệu năng" ở bảng phân công nhân sự tại SRS và PP bị thừa so với kế hoạch thực tế của TP v2.

---

### SL-09: Tồn đọng Mâu thuẫn Nội bộ Ngay Bên trong `03_TP_v2.tex` (Bảng 3 dòng 828)
- **Vị trí phát hiện**:
  - File `final_2/reports/03_TP_v2.tex` (Chương 6, mục 6.2 - Bảng 3: Các tính năng không được kiểm thử, dòng 828):
    ```latex
    Stress test với hàng nghìn người dùng đồng thời & Backend + Hosting & Trung bình & Thấp & Ngoài phạm vi môn học; nhóm chỉ thực hiện kiểm thử tải ở mức mô phỏng đồng thời phù hợp với quy mô lớp học. \\ \hline
    ```
- **Bản chất mâu thuẫn**:
  - Tại Chương 1, Chương 2, Chương 4, Chương 9 và Chương 10 của TP v2, nhóm đã xóa bỏ toàn bộ kịch bản kiểm thử tải, xóa k6, và khẳng định Operational Testing chỉ kiểm tra lỗi/ngoại lệ chứ không đo tải.
  - Tuy nhiên, tại dòng 828 của Bảng 3, câu ghi chú cũ: *"nhóm chỉ thực hiện kiểm thử tải ở mức mô phỏng đồng thời phù hợp với quy mô lớp học"* vẫn còn sót lại. Điều này tạo ra sự mâu thuẫn trực tiếp ngay trong cùng một văn bản `03_TP_v2.tex`.

---

## 4. BẢNG TỔNG KẾT KHUYẾN NGHỊ ĐIỀU CHỈNH ĐỒNG BỘ
*(Dành cho giai đoạn khi người dùng cho phép cập nhật các tài liệu báo cáo)*

| STT | Vị trí tài liệu cần sửa đổi | Nội dung đề xuất điều chỉnh để đạt 100% đồng bộ |
| :---: | :--- | :--- |
| **1** | `final_2/reports/Chapter/CongCuVaCongNgheSuDung.tex` (SRS) | Xóa bỏ cụm `"; k6 Load Testing kiểm thử tải và thời gian đáp ứng API"` tại dòng 22; bổ sung `Spring Boot Test, Testcontainers`. |
| **2** | `final_2/reports/02_Chapters/Chapter_06.tex` (PP) | Xóa bỏ `k6` tại dòng 235; sửa mục tiêu Sprint 9 tại dòng 100 thành *"Kiểm định chất lượng toàn diện, tính toàn vẹn luồng nghiệp vụ và chuẩn hóa tiêu chuẩn vận hành"* (bỏ cụm "Đo lường độ chịu tải"). |
| **3** | `final_2/reports/02_Chapters/Chapter_05.tex` (PP) | Xóa bỏ cụm `"và kiểm thử hiệu năng"` tại dòng 110. |
| **4** | `final_2/reports/02_Chapters/Chapter_04.tex` (PP) | Tại dòng 45 (Ràng buộc), xóa bỏ `"và Mozilla Firefox"`, chỉ giữ lại Google Chrome và Microsoft Edge để khớp với SRS USA-05 và TP v2. |
| **5** | `final_2/reports/02_Chapters/Chapter_06.tex` (PP) | Tại dòng 308 (Chuyển giao), sửa cụm `"kèm theo đầy đủ các tài liệu hướng dẫn sử dụng và tài liệu hướng dẫn bảo trì hệ thống"` thành *"kèm theo tài liệu thiết kế hệ thống và tài liệu hướng dẫn triển khai/bảo trì hệ thống"* (bỏ User Manual). |
| **6** | `final_2/reports/Chapter/YeuCauPhiChucNang.tex` (SRS) | Tại dòng 61, sửa `"Excel hoặc Qase"` thành *"Qase làm nền tảng quản lý kiểm thử tập trung, kết hợp Excel hỗ trợ trích xuất và báo cáo"*. |
| **7** | Bảng phân công nhân sự (`01_SRS.tex` & `02_PP.tex`) | Tại dòng 563 của cả 2 file, sửa trách nhiệm của Tester: bỏ chữ `"và hiệu năng"`, đổi thành *"lỗi về chức năng, giao diện và tính ổn định vận hành"*. |
| **8** | `final_2/reports/03_TP_v2.tex` (Chính file TP v2) | Tại dòng 828 Bảng 3, sửa ghi chú: gạch bỏ vế *"nhóm chỉ thực hiện kiểm thử tải ở mức mô phỏng đồng thời phù hợp với quy mô lớp học"*, thay bằng *"Hệ thống tập trung kiểm tra xử lý ngoại lệ và độ ổn định khi gián đoạn kết nối, không triển khai kịch bản kiểm thử tải mô phỏng đồng thời"*. |

---
*Báo cáo được khởi tạo tự động bởi Agentic Workflow phục vụ kiểm soát chất lượng đồ án EnglishHub.*
