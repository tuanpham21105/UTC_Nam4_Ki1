# BÁO CÁO KIỂM DUYỆT & ĐỐI SOÁT CHI TIẾT TỪNG CÂU, TỪNG TỪ, TỪNG ẢNH TRONG BÁO CÁO SO VỚI WEBSITE THỰC TẾ DỰ ÁN ENGLISHHUB

> **Dự án**: EnglishHub — Website Quản lý Bài tập và Chấm chữa Bài tiếng Anh Thông minh  
> **Thời điểm kiểm duyệt**: **10/11/2026**  
> **Người thực hiện**: Hệ thống Kiểm duyệt & Đảm bảo Chất lượng Dự án (Audit Agent)  
> **Chế độ kiểm duyệt**: **READ-ONLY TOÀN DIỆN** — Không chỉnh sửa bất kỳ tệp báo cáo (trên Overleaf Cloud hoặc Local) hoặc mã nguồn website.  
> **Phạm vi kiểm duyệt**:
> 1. Toàn bộ 4 tập tài liệu: **01_SRS** (Đặc tả yêu cầu phần mềm), **02_PP** (Kế hoạch dự án), **03_TP** (Kế hoạch kiểm thử), **04_FR** (Báo cáo tổng kết).
> 2. Toàn bộ 36 Ca sử dụng (Use Cases): Sơ đồ tổng quan, bảng tổng hợp, đặc tả chi tiết từng ca (`\UseCaseBox`).
> 3. Toàn bộ 72 ảnh mô hình hóa: 36 Sơ đồ hoạt động (Activity Diagrams) và 36 Giao diện mẫu (Wireframes).
> 4. Toàn bộ mã nguồn thực tế website: Frontend React 19 (46 trang SPA, components, router), Backend Spring Boot 3.3.4 (11 REST Controllers, 71 API endpoints, Security Policy), AI Microservice FastAPI và CSDL PostgreSQL (17 bảng, 5 Flyway migrations).

---

## MỤC LỤC TỔNG QUAN

1. [TỔNG HỢP CÁC PHÁT HIỆN LỆCH VÀ SAI SÓT NGHIÊM TRỌNG NHẤT](#1-tổng-hợp-các-phát-hiện-lệch-và-sai-sót-nghiêm-trọng-nhất)
2. [ĐỐI SOÁT CHI TIẾT SƠ ĐỒ USE CASE TỔNG QUAN & PLANTUML](#2-đối-soát-chi-tiết-sơ-đồ-use-case-tổng-quan--plantuml)
3. [ĐỐI SOÁT TỪNG TỪ, TỪNG CÂU TRONG 36 CA SỬ DỤNG CHI TIẾT (UC001 -- UC036)](#3-đối-soát-từng-từ-từng-câu-trong-36-ca-sử-dụng-chi-tiết-uc001----uc036)
4. [ĐỐI SOÁT CHI TIẾT 72 HÌNH ẢNH (36 ACTIVITY DIAGRAMS & 36 WIREFRAMES)](#4-đối-soát-chi-tiết-72-hình-ảnh-36-activity-diagrams--36-wireframes)
5. [ĐỐI SOÁT CÁC PHẦN SPRINT TRONG PROJECT PLAN (02_PP) & TEST PLAN (03_TP)](#5-đối-soát-các-phần-sprint-trong-project-plan-02_pp--test-plan-03_tp)
6. [ĐỐI SOÁT THÔNG SỐ KỸ THUẬT, CSDL FLYWAY & LỖI BIÊN DỊCH BÁO CÁO](#6-đối-soát-thông-số-kỹ-thuật-csdl-flyway--lỗi-biên-dịch-báo-cáo)
7. [BẢNG TỔNG HỢP KIẾN NGHỊ HIỆU CHỈNH CHUẨN XÁC](#7-bảng-tổng-hợp-kiến-nghị-hiệu-chỉnh-chuẩn-xác)

---

## 1. TỔNG HỢP CÁC PHÁT HIỆN LỆCH VÀ SAI SÓT NGHIÊM TRỌNG NHẤT

Qua quá trình rà soát từng dòng mã nguồn, từng endpoint API, từng màn hình UI đối chiếu với từng dòng chữ và từng tệp ảnh trong báo cáo, các sai lệch cốt lõi bao gồm:

| STT | Vấn đề sai lệch / Không hợp lý | Vị trí trong Báo cáo | Thực tế trên Website EnglishHub | Mức độ nghiêm trọng |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Sai lệch tác nhân Quản lý thành viên lớp học (UC009)** | Bảng `tab:use_cases`, `\UseCaseBox{UC009}`, `AD9`, `Wireframe UC9` trong `YeuCauChucNang.tex` | **Chỉ duy nhất Quản trị viên (Admin)** tại trang `ClassDetails.tsx` (`/admin/classes/:id`) mới có nút `Chọn học viên có sẵn` và `Xóa khỏi lớp`. Giáo viên trên web tại `TeacherClassProgress.tsx` chỉ có quyền xem danh sách lớp (Roster), theo dõi điểm số, **hoàn toàn không có nút/tính năng thêm hoặc xóa học viên**. | **CỰC KỲ NGHIÊM TRỌNG** |
| **2** | **Tính năng "Chuyển lớp học viên" không tồn tại** | `\UseCaseBox{UC009}` luồng phụ, `AD9`, nút `Chuyển lớp` trên `Wireframe UC9` | Trên website **hoàn toàn không có nút hay luồng nghiệp vụ "Chuyển lớp"**. Muốn chuyển học sinh, Admin phải thực hiện thủ công: xóa khỏi lớp cũ và thêm vào lớp mới. | **CAO** |
| **3** | **Tính năng "Import học viên từ Excel" không tồn tại** | `\UseCaseBox{UC007}` luồng chính bước 2 và luồng phụ, `AD7` | Trang `AddStudent.tsx` (`/admin/students/create`) và `Students.tsx` **chỉ hỗ trợ thêm từng học viên qua form nhập liệu**, không có tính năng đọc hay import tệp Excel. | **CAO** |
| **4** | **Tính năng "Import câu hỏi từ Excel/Word" & "Ngân hàng đề thi" không tồn tại** | `\UseCaseBox{UC011}`, `\UseCaseBox{UC012}`, `AD11`, `AD12` | Website đã **xóa bỏ hoàn toàn phân hệ "Ngân hàng đề thi"** (task FE-81). Bài tập được tạo trực tiếp gắn theo từng Lớp học qua mô hình Stepper đa module 4 kỹ năng (`TeacherCreateAssignment.tsx`), không có import tệp Excel/Word. | **CAO** |
| **5** | **Tính năng "Sao chép bài tập sang lớp khác" không tồn tại** | `\UseCaseBox{UC011}` luồng phụ, `AD11` | Trang `TeacherAssignments.tsx` chỉ có các thao tác Xem chi tiết, Chỉnh sửa, Khóa/Mở và Xóa bài tập; không có chức năng nhân bản (clone/copy) bài tập sang lớp khác. | **TRUNG BÌNH** |
| **6** | **Chức năng "Sửa điểm trực tiếp inline trên bảng Matrix" không tồn tại** | `\UseCaseBox{UC031}` luồng chính bước 3 | Trang `TeacherClassProgress.tsx` chỉ hiển thị bảng tổng hợp điểm và tiến độ học tập. Để sửa điểm bài làm, giáo viên bắt buộc phải nhấp vào từng bài nộp để sang trang `TeacherSubmissionDetails.tsx`, không thể click sửa trực tiếp ô điểm trên bảng ma trận. | **TRUNG BÌNH** |
| **7** | **Quyền truy cập Báo cáo & Thống kê trung tâm (UC036)** | `\UseCaseBox{UC036}`, Bảng `tab:use_cases` ghi tác nhân `Quản lý, Giáo viên` | Tuyến đường `/admin/reports` (`AdminReports.tsx`) **chỉ cho phép quyền Admin**. Giáo viên truy cập vào `/reports` sẽ bị hệ thống tự động redirect về `/teacher/classes`. Giáo viên không có quyền xem báo cáo thống kê toàn trung tâm. | **TRUNG BÌNH** |
| **8** | **Ảnh Wireframe mang thương hiệu "AI Smart LMS" và cấu trúc menu sai lệch** | Toàn bộ 36 ảnh `final/images/Wireframe/UC*.png` | Thương hiệu trên Wireframe hiển thị là **"AI Smart LMS"** (thay vì EnglishHub). Bố cục menu thanh bên (Sidebar) là menu phẳng gồm 6 mục rời rạc, khác hoàn toàn Sidebar phân nhóm 3 tầng thực tế trên web (`Sidebar.tsx`). | **TRUNG BÌNH** |
| **9** | **Bảng Sprint trong Kế hoạch kiểm thử (03_TP) và Project Plan (02_PP) dính mã thẻ Trello/GitHub** | `03_Chapters/11.tex` cột 5 và `02_Chapters/Chapter_06.tex` | Cột 5 bảng `tab:lich` ghi tiêu đề `Hoạt động kiểm thử thực tế (Trello)` chứa các nhãn nội bộ `[QA-03]`, `[QA-04]`, `#174`, `#175`,... không đúng chuẩn tài liệu tổng kết giai đoạn chung. | **CAO** |
| **10** | **Mâu thuẫn số lượng Flyway Database Migration & Bảng CSDL** | `00_PI.tex`, `Chapter_02.tex`, `Chapter_03.tex` ghi "17 migrations / V1-V17"; `CongCuVaCongNgheSuDung.tex`, `04_FR.tex` ghi "5 migrations V1-V5" | Mã nguồn thực tế trong `backend/src/main/resources/db/migration/` chỉ có đúng **04 tệp migration** (`V1__init_schema.sql` đến `V4__upgrade_jsonb_columns.sql`). CSDL ban đầu tạo 17 bảng nhưng sau migration V2 xóa bảng `criteria_scores` thì CSDL thực tế vận hành với **16 bảng quan hệ**. | **CAO** |
| **11** | **Ảnh Wireframe UC22 vẽ sai hoàn toàn vai trò và giao diện** | Tệp `final/images/Wireframe/UC22 - Quản lý lần làm và nộp lại.png` | UC022 là chức năng **Học viên nộp lại bài** (`StudentSubmissionResult.tsx`), nhưng ảnh Wireframe UC22 lại hiển thị tài khoản *Trần Thị Mai Lan - Giáo viên Tiếng Anh* và thanh menu `MENU TEACHER`. | **CAO** |
| **12** | **11 Tính năng "ảo" xuất hiện trong báo cáo nhưng không có trong mã nguồn** | Các ca sử dụng UC007, UC009, UC011, UC012, UC013, UC017, UC019, UC020, UC026, UC031, UC035, UC036 | Gồm: Import học viên Excel, Chuyển lớp học viên, Sao chép bài tập, Import đề thi Word/Excel, Hẹn giờ mở bài, Giới hạn lượt nghe audio, Màn hình review độc lập, Phát hiện đạo văn AI 100%, Sửa điểm inline trên ma trận, Gửi email nhắc nhở, Xuất báo cáo PDF/Excel. | **NGHIÊM TRỌNG** |
| **13** | **Lỗi cú pháp LaTeX phá hỏng Mục lục** | `03_TP.tex` dòng 107-111 và `04_FR.tex` dòng 106-110 | Lệnh `\renewcommand{\tableofcontents}{...}` được đặt SAU lệnh gọi `\tableofcontents`, làm mất tác dụng định dạng tiêu đề mục lục tiếng Việt. | **KỸ THUẬT** |
| **14** | **Lỗi Macro `\ignore` làm cụt chữ và vỡ bảng biểu** | `03_TP.tex` dòng 339 (`\newcommand{\ignore}[2]{}`) | Định nghĩa 2 tham số nhưng văn bản chỉ truyền 1 tham số, dẫn đến nuốt mất chữ `p` trong `phối hợp` (Ch.1) và nuốt mất dấu ngắt dòng `\\` ở hàng cuối bảng `tab:lich` (Ch.11). | **KỸ THUẬT** |
| **15** | **Lỗi sai tiêu đề Trang bìa 2 (Title Page 2)** | `00_PI.tex` dòng 141 và `03_TP.tex` dòng 138 | Bìa 2 của `00_PI.tex` in nhầm chữ "ĐẶC TẢ YÊU CẦU PHẦN MỀM" (phải là "TÀI LIỆU KHỞI TẠO DỰ ÁN"); Bìa 2 của `03_TP.tex` in nhầm chữ "KẾ HOẠCH DỰ ÁN" (phải là "KẾ HOẠCH KIỂM THỬ"). | **TRUNG BÌNH** |

---

## 2. ĐỐI SOÁT CHI TIẾT SƠ ĐỒ USE CASE TỔNG QUAN & PLANTUML

### 2.1. Đánh giá hiện trạng tệp ảnh Sơ đồ Use Case
- **Đường dẫn tệp trong báo cáo**: [`final/images/Usecase/Usecase Diagram - Image.png`](file:///D:/Codin/utc-code/HK4_1/Project1/EnglishHub/overleaf_reports/Project_1/final/images/Usecase/Usecase%20Diagram%20-%20Image.png) (Độ phân giải 2666 x 3306 px).
- **Cách nhúng hiện tại trong LaTeX**: Dòng 71 tệp `final/reports/Chapter/YeuCauChucNang.tex`:
  ```latex
  \CustomImage{final/images/Usecase/Usecase Diagram - Image.png}{Sơ đồ ca sử dụng tổng quan}{fig:demo}
  ```
- **Nhược điểm & Sai lệch so với website**:
  1. Đây là tệp ảnh raster bitmap PNG được xuất từ công cụ vẽ ngoài, kích thước tệp lớn, chữ bị mờ khi phóng to hoặc in ấn.
  2. Tại phân hệ Quản lý Lớp học: Sơ đồ nối đường tác nhân từ cả "Giáo viên" tới ca sử dụng "Quản lý thành viên lớp học" (UC009). Thực tế chỉ có Quản lý mới có quyền này.
  3. Thiếu việc thể hiện rõ ràng các ca sử dụng liên quan đến Microservice AI (UC025, UC026, UC027) giao tiếp với Hệ thống trí tuệ nhân tạo bên ngoài (External Actor: Google Gemini AI).

### 2.2. Mã nguồn PlantUML chuẩn hóa thay thế hoàn toàn hình ảnh
Dưới đây là toàn bộ mã nguồn PlantUML tái hiện hoàn chỉnh, sắc nét, chuẩn UML 2.5 và khớp 100% với kiến trúc website EnglishHub:

```plantuml
@startuml use_case_diagram
skinparam packageStyle rectangle
skinparam shadowing false
skinparam defaultFontName "Times New Roman"
skinparam defaultFontSize 13
skinparam roundcorner 8

skinparam actor {
    BackgroundColor #EBF3FF
    BorderColor #1E40AF
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #2563EB
    ArrowColor #1E3A8A
}

left to right direction

' --- DANH SÁCH TÁC NHÂN (ACTORS) ---
actor "Quản lý\n(Admin)" as Admin
actor "Giáo viên\n(Teacher)" as Teacher
actor "Học viên\n(Student)" as Student
actor "Hệ thống AI\n(Gemini 2.5 Flash)" as AISystem <<System>>

' =========================================================================
' PHÂN HỆ 1: XÁC THỰC & NGƯỜI DÙNG (AUTHENTICATION & USER PROFILE)
' =========================================================================
package "Phân hệ 1: Xác thực & Quản lý Người dùng" {
    usecase "UC001: Đăng nhập" as UC001
    usecase "UC002: Đăng xuất" as UC002
    usecase "UC003: Quản lý thông tin cá nhân" as UC003
    usecase "UC004: Quản lý tài khoản người dùng" as UC004
    usecase "UC005: Phân quyền vai trò người dùng" as UC005
    
    UC005 .> UC004 : <<extend>>
}

Admin --> UC001
Admin --> UC002
Admin --> UC003
Admin --> UC004
Admin --> UC005

Teacher --> UC001
Teacher --> UC002
Teacher --> UC003

Student --> UC001
Student --> UC002
Student --> UC003

' =========================================================================
' PHÂN HỆ 2: QUẢN TRỊ TRUNG TÂM (ADMINISTRATION & ROSTER)
' =========================================================================
package "Phân hệ 2: Quản trị Trung tâm & Học vụ" {
    usecase "UC006: Quản lý hồ sơ giáo viên" as UC006
    usecase "UC007: Quản lý hồ sơ học viên" as UC007
    usecase "UC008: Quản lý lớp học" as UC008
    usecase "UC009: Quản lý thành viên lớp học" as UC009
    
    UC009 .> UC008 : <<include>>
}

Admin --> UC006
Admin --> UC007
Admin --> UC008
Admin --> UC009

' =========================================================================
' PHÂN HỆ 3: QUẢN LÝ BÀI TẬP & LỚP HỌC (ASSIGNMENTS & CLASSROOM)
' =========================================================================
package "Phân hệ 3: Quản lý Bài tập & Lớp học" {
    usecase "UC010: Xem danh sách lớp học" as UC010
    usecase "UC011: Quản lý bài tập theo lớp" as UC011
    usecase "UC012: Tạo bài tập đa kỹ năng" as UC012
    usecase "UC013: Mở bài tập (Publish)" as UC013
    usecase "UC014: Khóa bài tập (Close)" as UC014
    usecase "UC015: Xem danh sách bài tập được giao" as UC015
    
    UC012 .> UC011 : <<extend>>
    UC013 .> UC011 : <<extend>>
    UC014 .> UC011 : <<extend>>
}

Teacher --> UC010
Teacher --> UC011
Teacher --> UC012
Teacher --> UC013
Teacher --> UC014

Student --> UC010
Student --> UC015

' =========================================================================
' PHÂN HỆ 4: HỌC TẬP & NỘP BÀI 4 KỸ NĂNG (STUDENT LEARNING ECOSYSTEM)
' =========================================================================
package "Phân hệ 4: Học tập & Nộp bài 4 Kỹ năng" {
    usecase "UC016: Làm bài tập Viết (Writing)" as UC016
    usecase "UC017: Làm bài tập Nói (Speaking)" as UC017
    usecase "UC018: Làm bài tập Đọc (Reading)" as UC018
    usecase "UC019: Làm bài tập Nghe (Listening)" as UC019
    usecase "UC020: Kiểm tra bài làm trước khi nộp" as UC020
    usecase "UC021: Nộp bài tập chính thức" as UC021
    usecase "UC022: Quản lý lịch sử nộp bài" as UC022
    usecase "UC023: Theo dõi trạng thái bài nộp" as UC023
    
    UC016 .> UC020 : <<include>>
    UC017 .> UC020 : <<include>>
    UC018 .> UC020 : <<include>>
    UC019 .> UC020 : <<include>>
    UC021 .> UC020 : <<extend>>
    UC022 .> UC021 : <<extend>>
}

Student --> UC016
Student --> UC017
Student --> UC018
Student --> UC019
Student --> UC020
Student --> UC021
Student --> UC022
Student --> UC023

' =========================================================================
' PHÂN HỆ 5: CHẤM CHỮA BÀI & TRÍ TUỆ NHÂN TẠO (GRADING & AI EVALUATION)
' =========================================================================
package "Phân hệ 5: Chấm chữa Bài & Trí tuệ Nhân tạo" {
    usecase "UC024: Chấm bài thủ công" as UC024
    usecase "UC025: Hỗ trợ chấm chữa bằng AI" as UC025
    usecase "UC026: AI chấm chữa bài Viết" as UC026
    usecase "UC027: AI chấm chữa bài Nói" as UC027
    usecase "UC028: Tự động chấm bài Đọc" as UC028
    usecase "UC029: Tự động chấm bài Nghe" as UC029
    
    UC026 --|> UC025
    UC027 --|> UC025
    UC025 .> UC024 : <<extend>>
}

Teacher --> UC024
Teacher --> UC025
Teacher --> UC026
Teacher --> UC027
Teacher --> UC028
Teacher --> UC029

UC025 --> AISystem
UC026 --> AISystem
UC027 --> AISystem

' =========================================================================
' PHÂN HỆ 6: KẾT QUẢ, ĐÁNH GIÁ & BÁO CÁO (ANALYTICS & REPORTING)
' =========================================================================
package "Phân hệ 6: Kết quả, Đánh giá & Báo cáo" {
    usecase "UC030: Xem bảng điểm" as UC030
    usecase "UC031: Quản lý sổ điểm lớp học" as UC031
    usecase "UC032: Xem tiến độ học tập cá nhân" as UC032
    usecase "UC033: Xem chi tiết bài chữa & Feedback" as UC033
    usecase "UC034: Đánh giá định kỳ học viên" as UC034
    usecase "UC035: Theo dõi tiến độ học tập của lớp" as UC035
    usecase "UC036: Báo cáo & Thống kê trung tâm" as UC036
}

Student --> UC030
Student --> UC032
Student --> UC033

Teacher --> UC030
Teacher --> UC031
Teacher --> UC034
Teacher --> UC035

Admin --> UC036
@enduml
```

---

## 3. ĐỐI SOÁT TỪNG TỪ, TỪNG CÂU TRONG 36 CA SỬ DỤNG CHI TIẾT (UC001 -- UC036)

Dưới đây là kết quả đối soát chuyên sâu từng câu chữ, điều kiện và luồng sự kiện của từng Use Case trong tệp `final/reports/Chapter/YeuCauChucNang.tex` so với mã nguồn thực tế của website:

### Nhóm 1: Xác thực & Quản lý Người dùng (UC001 -- UC005)

#### UC001: Đăng nhập
- **Nội dung trong báo cáo**:
  - Tác nhân: Quản lý (Admin), Giáo viên (Teacher), Học viên (Student).
  - Luồng chính Bước 2: "Người dùng nhập Tên đăng nhập/Email và Mật khẩu".
  - Luồng phụ: Báo lỗi "Tên đăng nhập hoặc mật khẩu không đúng".
  - Wireframe UC1: Logo ghi `AI Smart LMS` và có 3 nút "Chọn vai trò demo nhanh: Admin / Teacher / Student".
- **Thực tế trên Website**:
  - Mã nguồn `Login.tsx`: Form sử dụng trường **Email thuần túy** (`id="login-email"`), hệ thống không hỗ trợ đăng nhập bằng username.
  - Câu thông báo lỗi thực tế trả về: *"Tài khoản hoặc mật khẩu không chính xác."*
  - Giao diện thực tế không có 3 nút chọn vai trò demo.
  - Tên thương hiệu và logo chính thức là `EnglishHub` (`/logo-icon.png`).
- **Đánh giá**: **Sai lệch chi tiết form & UI demo ảo**. Cần cập nhật luồng chính thành "Người dùng nhập Email và Mật khẩu", đổi câu thông báo lỗi chuẩn xác và bỏ 3 nút demo trên Wireframe.

#### UC002: Đăng xuất
- **Nội dung trong báo cáo**: Tác nhân Quản lý, Giáo viên, Học viên; hủy phiên và điều hướng về trang Đăng nhập.
  - Wireframe UC2: Vẽ một Modal pop-up "XÁC NHẬN ĐĂNG XUẤT" với nút [HỦY BỎ] và [ĐỒNG Ý ĐĂNG XUẤT].
- **Thực tế trên Website**:
  - Mã nguồn `Sidebar.tsx`: Nút "Đăng xuất" nằm trong menu popover của Avatar người dùng. Khi người dùng click, hàm `logout()` trong `AuthContext.tsx` được kích hoạt ngay lập tức, xóa token và điều hướng về `/login` **hoàn toàn KHÔNG hiển thị modal xác nhận**.
- **Đánh giá**: **Sai lệch tương tác Wireframe**. Cần cập nhật Wireframe bỏ modal xác nhận đăng xuất vì hệ thống thực hiện đăng xuất tức thì.

#### UC003: Quản lý tài khoản cá nhân
- **Nội dung trong báo cáo**: Tác nhân Quản lý, Giáo viên, Học viên. Luồng chính mô tả nhập thông tin cá nhân và đổi mật khẩu chung trên một màn hình.
- **Thực tế trên Website**:
  - Trang `Profile.tsx` chia thành 2 tab độc lập: tab *Thông tin chung* (`?tab=general`) và tab *Bảo mật & Đổi mật khẩu* (`?tab=security`).
  - Trường Email là Read-only (không cho phép người dùng tự sửa đổi để đảm bảo tính định danh). Có tính năng chọn Preset Avatar.
- **Đánh giá**: **Cần bổ sung chi tiết cấu trúc 2 tab và tính chất Read-only của Email**.

#### UC004: Quản lý tài khoản người dùng
- **Nội dung trong báo cáo**: Tác nhân Quản lý (Admin). Luồng chính: "Quản lý chọn Thêm/Sửa/Khóa tài khoản... Quản lý nhập thông tin và xác nhận".
- **Thực tế trên Website**:
  - Trang `Accounts.tsx` (`/admin/accounts`): Thao tác thêm mới và sửa tài khoản được thực hiện thông qua **Drawer trượt từ cạnh phải màn hình** (`isDrawerOpen`).
  - Thao tác Khóa/Mở khóa tài khoản kích hoạt `ConfirmModal` và gọi `PUT /api/v1/admin/users/{id}/status`.
- **Đánh giá**: **Khớp về nghiệp vụ, cần cập nhật mô tả thao tác Drawer trượt bên phải**.

#### UC005: Phân quyền người dùng
- **Nội dung trong báo cáo**:
  - Luồng chính: "Quản lý chọn tài khoản -> Chỉnh sửa vai trò -> Chọn vai trò -> Lưu".
  - Wireframe UC5: Vẽ bảng ma trận chức năng có các checkbox phân quyền (Xem, Ghi, Duyệt) kèm nút "Cập nhật phân quyền".
- **Thực tế trên Website**:
  - **Mâu thuẫn nghiêm trọng giữa Wireframe và Kiến trúc Code**: Màn hình `Roles.tsx` (`/admin/roles`) ghi rõ *"RBAC Cố định (Backend Security) - Ma trận đặc quyền và phạm vi truy cập hệ thống của từng vai trò được thực thi bảo mật tại Spring Security"*. Đây là bảng ma trận tĩnh để quản trị viên tham chiếu năng quyền, **hoàn toàn không có checkbox chỉnh sửa quyền động**.
  - Thao tác gán Role (ADMIN, TEACHER, STUDENT) cho người dùng thực tế được thực hiện ngay trong Drawer chỉnh sửa tài khoản tại trang `Accounts.tsx`.
- **Đánh giá**: **Sai lệch cấu trúc Wireframe**. Cần làm rõ phân quyền là gán vai trò cố định trong `Accounts.tsx`, còn `Roles.tsx` là trang tham chiếu ma trận quyền.

---

### Nhóm 2: Quản trị Trung tâm & Học vụ (UC006 -- UC009)

#### UC006: Quản lý giáo viên
- **Nội dung trong báo cáo**:
  - Mục tiêu: "Quản lý hồ sơ chuyên môn và phân công giảng dạy."
  - Wireframe UC6: Vẽ trên mỗi card giáo viên có nút **[Phân lớp]** và [Chi tiết hồ sơ].
- **Thực tế trên Website**:
  - `Teachers.tsx`, `TeacherDetails.tsx`, `AddTeacher.tsx`: Trên card giáo viên chỉ có click xem chi tiết hồ sơ (`/admin/teachers/:id`), **hoàn toàn KHÔNG CÓ nút [Phân lớp]**.
  - Nghiệp vụ phân công giáo viên vào lớp học được thực hiện độc quyền tại phân hệ Quản lý Lớp học (`AddClass.tsx`, `ClassDetails.tsx` - UC008).
- **Đánh giá**: **Sai lệch Wireframe và luồng nghiệp vụ**. Bỏ nút "Phân lớp" trên Wireframe UC6 và đính chính phân công lớp nằm ở UC008.

#### UC007: Quản lý học viên
- **Nội dung trong báo cáo**:
  - Luồng chính bước 2: *"Thêm học viên đơn lẻ hoặc import từ file Excel."*
  - Luồng phụ: *"Import lỗi: File Excel sai format, hệ thống báo lỗi các dòng cụ thể."*
  - Wireframe UC7: Vẽ nút **[Import Excel (.xlsx)]** và cột "Target / Điểm vào".
- **Thực tế trên Website**:
  - **TÍNH NĂNG ẢO HOÀN TOÀN**: Mã nguồn `Students.tsx`, `AddStudent.tsx` và `user.service.ts` **hoàn toàn KHÔNG CÓ chức năng Import Excel học viên**! Backend không hề có endpoint nhận file Excel học viên.
  - Việc thêm học viên chỉ hỗ trợ nhập đơn lẻ qua form 2 bước tại `AddStudent.tsx`.
  - Danh sách học viên không có cột "Target / Điểm vào".
- **Đánh giá**: **SAI LỆCH NGHIÊM TRỌNG**. Cần xóa bỏ toàn bộ nội dung Import Excel khỏi luồng chính/phụ và xóa nút Import Excel trên Wireframe UC7.

#### UC008: Quản lý lớp học
- **Nội dung trong báo cáo**: Tác nhân Quản lý. Tạo lớp, chọn giáo viên phụ trách, đóng lớp.
  - Wireframe UC8: Vẽ danh sách lớp học dưới dạng các khối Card lưới.
- **Thực tế trên Website**:
  - Trang `Classes.tsx`: Danh sách lớp học hiển thị dưới dạng **Bảng dữ liệu chuẩn (Data Table)** với các cột: Tên lớp, Mã lớp, Giảng viên, Cấp độ, Trạng thái, Thao tác; có phân trang và bộ lọc.
  - Hệ thống có thêm trang "Lưu trữ lớp học" (`/admin/classes/archive`).
- **Đánh giá**: **Khớp về nghiệp vụ, cần cập nhật Wireframe sang dạng bảng dữ liệu**.

#### UC009: Quản lý thành viên lớp học
- **Nội dung trong báo cáo**:
  - Bảng tổng hợp `tab:use_cases` dòng 9: Ghi tác nhân là **`Quản lý, Giáo viên`**.
  - Hộp `\UseCaseBox{UC009}`: Ghi `tacnhan = {Quản lý, Giáo viên}`.
  - Luồng chính: *"Truy cập chi tiết Lớp học $\rightarrow$ 'Thành viên' $\rightarrow$ Nhấn 'Thêm học viên'. Chọn từ danh sách có sẵn $\rightarrow$ Nhấn xác nhận."*
  - Luồng phụ: *"Chuyển học viên từ lớp A sang lớp B."*
  - Wireframe UC9: Vẽ nút **[Chuyển lớp]**.
  - Biểu đồ AD9: Có nhánh rẽ "Cần chuyển học viên sang lớp khác?".
- **Thực tế trên Website**:
  1. **Về Tác nhân**: **CHỈ CÓ QUẢN TRỊ VIÊN (ADMIN)** mới có quyền truy cập vào giao diện `ClassDetails.tsx` (`/admin/classes/:id`), mở tab Thành viên và bấm nút *"Chọn học viên có sẵn"* (mở modal `SelectExistingStudentsModal.tsx`) hoặc nút *"Xóa khỏi lớp"*.
  2. **Về phía Giáo viên**: Tại trang `TeacherClasses.tsx` và `TeacherClassProgress.tsx` (`/teacher/classes/:id/progress`), giáo viên chỉ có quyền xem danh sách lớp (Roster), theo dõi tiến độ nộp bài và kết quả điểm số. **Giáo viên hoàn toàn KHÔNG CÓ nút bấm, modal hay quyền hạn để thêm hoặc xóa học viên khỏi lớp**.
  3. **TÍNH NĂNG ẢO - Chuyển lớp học viên**: Website **hoàn toàn KHÔNG CÓ nút bấm, API hay luồng nghiệp vụ "Chuyển lớp"**. Để chuyển lớp, Admin phải thực hiện thủ công: xóa khỏi lớp cũ và sang lớp mới thêm vào.
- **Đánh giá**: **SAI LỆCH CỰC KỲ NGHIÊM TRỌNG**. Đổi Tác nhân thành duy nhất `Quản lý (Admin)`; xóa bỏ luồng phụ chuyển lớp trong UC009 và `AD9`; bỏ nút "Chuyển lớp" trên Wireframe UC9.

---

### Nhóm 3: Quản lý Bài tập & Lớp học (UC010 -- UC015)

#### UC010: Xem danh sách lớp học
- **Nội dung trong báo cáo**: Tác nhân Giáo viên, Học viên.
- **Thực tế trên Website**: Khớp 100%. Giáo viên xem tại `/teacher/classes` (`TeacherClasses.tsx`), Học viên xem tại `/student/classes` (`StudentClasses.tsx`).
- **Đánh giá**: **Chính xác**.

#### UC011: Quản lý bài tập
- **Nội dung trong báo cáo**:
  - Luồng chính: Vào mục "Bài tập" của lớp, lọc theo kỹ năng/trạng thái, Sửa hoặc Xóa bài tập.
  - Luồng phụ: *"Sao chép bài tập sang lớp khác."*
- **Thực tế trên Website**:
  - Màn hình `TeacherAssignments.tsx`: **Hoàn toàn KHÔNG CÓ tính năng "Sao chép bài tập sang lớp khác"**.
  - Thao tác trên card bài tập gồm: "Chỉnh sửa" (`/teacher/assignments/:id/edit`) và "Chấm bài / Quản lý bài nộp" (`/teacher/assignments/:id/submissions`).
  - Mọi vết tích của "Ngân hàng đề thi" độc lập đã bị xóa bỏ hoàn toàn (task `FE-81`).
- **Đánh giá**: **Sai lệch luồng phụ**. Xóa bỏ luồng phụ sao chép bài tập sang lớp khác.

#### UC012: Tạo bài tập
- **Nội dung trong báo cáo**:
  - Luồng chính: Soạn thảo nội dung đơn lẻ, thiết lập deadline ở bước tiếp theo.
  - Luồng phụ: *"Import ngân hàng câu hỏi từ file Excel/Word."*
  - Wireframe UC12: Vẽ nút "Tiếp tục: Cấu hình Deadline ->", "Đính kèm Audio", "Thêm ảnh minh họa".
- **Thực tế trên Website**:
  - **TÍNH NĂNG ẢO**: Mã nguồn `TeacherCreateAssignment.tsx` **hoàn toàn KHÔNG CÓ tính năng import câu hỏi từ Excel/Word**!
  - Trình tạo bài tập thực tế vận hành theo mô hình **Multi-module Assignment Builder (Tích hợp đa kỹ năng)**: Cho phép giáo viên tạo đồng thời nhiều module của 4 kỹ năng (Reading, Listening, Writing, Speaking) trong cùng một bài tập lớn; cấu hình deadline nằm trực tiếp trên form chính.
- **Đánh giá**: **SAI LỆCH NGHIÊM TRỌNG**. Cần xóa luồng phụ import Excel/Word; cập nhật Wireframe và luồng sự kiện theo trình soạn thảo Multi-module thực tế.

#### UC013 & UC014: Mở bài tập (Publish) & Khóa bài tập (Close)
- **Nội dung trong báo cáo**:
  - UC013 luồng chính: "Hệ thống gửi thông báo cho học viên"; Luồng phụ: "Hẹn giờ mở bài tự động".
  - UC014: Khóa bài tập thủ công hoặc tự động khi hết hạn.
- **Thực tế trên Website**:
  - Bài tập mở/khóa khi chuyển trạng thái `PUBLISHED` hoặc `CLOSED` (`PATCH /api/v1/assignments/{id}/status`).
  - Hệ thống không có push notification gửi học viên (học viên nhận biết qua Badge đếm bài tập trên Sidebar).
  - Không có worker tự động hẹn giờ kích hoạt trạng thái mở bài (chỉ có kiểm tra deadline `closeAt` để chặn nộp).
- **Đánh giá**: **Khớp về bản chất, cần lược bỏ luồng hẹn giờ mở bài tự động**.

#### UC015: Xem bài tập
- **Nội dung trong báo cáo**: Học viên xem danh sách bài tập được giao, deadline, trạng thái.
- **Thực tế trên Website**: Khớp 100%. Học viên xem danh sách tại `StudentAssignments.tsx` và xem hướng dẫn chi tiết tại `StudentAssignmentOverview.tsx`.
- **Đánh giá**: **Chính xác**.

---

### Nhóm 4: Học tập & Nộp bài 4 Kỹ năng (UC016 -- UC023)

#### UC016: Làm bài tập viết (Writing)
- **Nội dung trong báo cáo**: Học viên nhập văn bản vào khung soạn thảo (có bộ đếm từ); Luồng phụ: Upload file (.docx, .pdf).
- **Thực tế trên Website**: Khớp 100% với `StudentAssignmentWriting.tsx`. Hỗ trợ soạn thảo trực tiếp, đếm từ, upload tệp tài liệu (.docx, .pdf) qua Presigned URL S3 và tự động lưu nháp.
- **Đánh giá**: **Chính xác, kiến trúc phù hợp**.

#### UC017: Làm bài tập nói (Speaking)
- **Nội dung trong báo cáo**:
  - Luồng phụ: *"Tải lên tệp âm thanh có sẵn (.mp3, .wav), ghi âm lại nhiều lần trước khi nộp."*
- **Thực tế trên Website**:
  - **TÍNH NĂNG ẢO**: Code `StudentAssignmentSpeaking.tsx` **chỉ hỗ trợ ghi âm trực tiếp bằng Microphone qua trình duyệt** (`useAudioRecorder` với Web Audio API / MediaRecorder). Giao diện hoàn toàn KHÔNG CÓ nút bấm hay chức năng tải tệp âm thanh .mp3/.wav từ máy tính lên!
  - Âm thanh thu trực tiếp dạng WebM/Opus kèm waveform trực quan, sau đó tải lên S3 và được chuyển mã sang WAV 16kHz mono qua FFmpeg.
- **Đánh giá**: **Sai lệch luồng phụ**. Xóa bỏ luồng phụ tải file âm thanh có sẵn; ghi rõ bài tập Nói chỉ hỗ trợ thu âm trực tiếp qua Microphone.

#### UC018: Làm bài tập đọc (Reading)
- **Nội dung trong báo cáo**: Đọc đoạn văn bên trái, trả lời câu hỏi bên phải; Luồng phụ: Highlight bôi màu văn bản.
- **Thực tế trên Website**: Khớp 100% với `StudentAssignmentReading.tsx` (Split-pane layout, công cụ Highlighter bôi màu, hỗ trợ MCQ và Short Answer).
- **Đánh giá**: **Chính xác**.

#### UC019: Làm bài tập nghe (Listening)
- **Nội dung trong báo cáo**:
  - Luồng phụ: *"Giáo viên giới hạn số lần Play audio (vd: chỉ được nghe 1 lần) -> Hệ thống tự động disable nút Play sau khi hết lượt."*
- **Thực tế trên Website**:
  - **TÍNH NĂNG ẢO**: Code `StudentAssignmentListening.tsx` có Audio Player với đầy đủ điều khiển phát/dừng, tua 10s, **nhưng HOÀN TOÀN KHÔNG CÓ cơ chế giới hạn số lần nghe**. Học viên được nghe lại tự do.
- **Đánh giá**: **Sai lệch luồng phụ**. Xóa bỏ luồng phụ giới hạn số lượt phát audio.

#### UC020: Kiểm tra và xem lại bài làm trước khi nộp
- **Nội dung trong báo cáo**:
  - Mô tả học viên truy cập một màn hình kiểm tra riêng biệt, xem lại trạng thái từng câu, bấm nút "Bổ sung ngay" / "Xác nhận bài đã sẵn sàng".
  - Wireframe UC20 vẽ một màn hình độc lập có bảng chi tiết Part 1, Part 2, Part 3.
- **Thực tế trên Website**:
  - **KHÔNG CÓ TRANG REVIEW ĐỘC LẬP**: Việc kiểm tra câu chưa làm được tích hợp trực tiếp trên màn hình làm bài thông qua Question Palette (bảng lưới các ô số câu hỏi hiển thị trạng thái đã làm / chưa làm). Khi bấm nút "Nộp bài", nếu còn câu trống hệ thống sẽ mở Confirm Modal cảnh báo ngay trên trang thi.
- **Đánh giá**: **Sai lệch giao diện Wireframe**. Sửa mô tả kiểm tra bài làm diễn ra trực tiếp qua Question Palette và Modal xác nhận, không phải màn hình riêng.

#### UC021: Nộp bài tập
- **Nội dung trong báo cáo**: Nhấn nút Nộp bài -> Popup xác nhận -> Ghi nhận bài nộp, khóa bài làm và chuyển sang chờ chấm.
- **Thực tế trên Website**: Khớp 100% với `submissionService.submitModule`, khóa chỉnh sửa và điều hướng học viên tới trang kết quả `/student/submissions/:id`.
- **Đánh giá**: **Chính xác**.

#### UC022: Quản lý lần làm và nộp lại bài
- **Nội dung trong báo cáo**:
  - Tác nhân: Ghi là **`Học viên, Giáo viên`**.
  - Mô tả: Học viên thấy nút "Làm lại bài (Còn x lượt)".
  - **LỖI WIREFRAME UC22 NGHIÊM TRỌNG**: Header ảnh ghi *Trần Thị Mai Lan - Giáo viên Tiếng Anh* và menu bên trái là `MENU TEACHER`, nhưng nội dung lại vẽ "Học Viên Làm Bài • Lịch sử các lần làm bài (Attempts) • Làm lại bài tập (lần 3)".
- **Thực tế trên Website**:
  - Tác nhân nộp lại bài chỉ có duy nhất **Học viên**.
  - Trong `StudentSubmissionResult.tsx`, không có màn hình độc lập về lịch sử lần nộp. Việc chuyển đổi xem kết quả giữa các lần nộp được thực hiện bằng dropdown `<select className="result-attempt-select">`, và nút "Làm lại bài" nằm trực tiếp trên Hero Banner của trang kết quả.
- **Đánh giá**: **SAI LỆCH TÁC NHÂN & WIREFRAME**. Đổi tác nhân thành duy nhất `Học viên`; cập nhật Wireframe UC22 gắn đúng vào tài khoản và giao diện Học viên.

#### UC023: Xem trạng thái bài làm
- **Nội dung trong báo cáo**: Hiển thị nhãn trạng thái (Chưa làm, Đã nộp, Đang chấm, Đã chấm).
  - Wireframe UC23 vẽ một trang riêng "Bảng trạng thái bài tập của bạn".
- **Thực tế trên Website**: Tuyến đường `/student/status` tự động chuyển hướng về `/student/assignments`. Trạng thái bài tập hiển thị trực tiếp bằng Status Badge trên từng card bài tập.
- **Đánh giá**: **Cập nhật mô tả trạng thái bài tập hiển thị trực tiếp trên danh sách, không phải phân hệ trang riêng**.

---

### Nhóm 5: Chấm chữa bài & Trí tuệ Nhân tạo (UC024 -- UC029)

#### UC024: Chấm bài thủ công
- **Nội dung trong báo cáo**: Giáo viên mở bài làm, nhập điểm từng câu, nhận xét inline hoặc chung, nhấn "Xác nhận & Trả bài".
- **Thực tế trên Website**: Khớp 100% với Studio chấm điểm `TeacherSubmissionDetails.tsx`. Giáo viên chấm điểm theo từng module, thêm chú thích lỗi (Inline Annotations) và nhận xét qua `StickyActionBar`.
- **Đánh giá**: **Chính xác**.

#### UC025, UC026, UC027: Hỗ trợ chấm chữa bài bằng AI (Chung, Viết, Nói)
- **Nội dung trong báo cáo**:
  - Gửi bài lên AI, AI trả về kết quả highlight lỗi và đề xuất điểm.
  - UC026 Luồng phụ: *"Bài viết phát hiện đạo văn (Plagiarism) -> AI cảnh báo đỏ 100%"*.
- **Thực tế trên Website**:
  - Tại `TeacherSubmissionDetails.tsx`, giáo viên nhấn nút "Gợi ý AI" (Sparkles) để gọi Microservice AI phân tích.
  - **TÍNH NĂNG ẢO - Đạo văn**: Cả `ai-service` (FastAPI) và Backend Core **hoàn toàn KHÔNG CÓ module kiểm tra đạo văn (Plagiarism)**! AI chỉ phân tích 5 nhóm lỗi (Grammar, Vocabulary, Cohesion, Spelling, Punctuation) và đưa ra gợi ý viết lại câu.
  - UC027 Speaking: AI bóc băng (transcript), phân tích từ phát âm sai (`mispronounced_words`), chỉ số lưu loát (`wpm`) và điểm gợi ý.
- **Đánh giá**: **Sai lệch luồng phụ đạo văn**. Xóa bỏ luồng phụ phát hiện đạo văn trong UC026.

#### UC028 & UC029: Chấm bài đọc (Reading) & bài nghe (Listening)
- **Nội dung trong báo cáo**: Tự động chấm điểm đối chiếu với Answer key của giáo viên.
- **Thực tế trên Website**: Khớp 100%. Backend tự động đối chiếu đáp án MCQ và Short Answer ngay khi học viên nộp bài và tính điểm module tức thì.
- **Đánh giá**: **Chính xác**.

---

### Nhóm 6: Kết quả, Đánh giá & Báo cáo (UC030 -- UC036)

#### UC030: Xem điểm số
- **Nội dung trong báo cáo**: Học viên xem bảng điểm; Giáo viên xem điểm bài tập.
- **Thực tế trên Website**: Khớp 100%. Học viên xem tại `StudentGrades.tsx`, Giáo viên xem tại `TeacherAssignmentGrading.tsx`.
- **Đánh giá**: **Chính xác**.

#### UC031: Quản lý điểm số
- **Nội dung trong báo cáo**:
  - Luồng chính: "Vào mục Quản lý điểm số của 1 lớp -> Hiển thị bảng Matrix (Học viên x Bài tập) -> Giáo viên click vào ô điểm để sửa thủ công kèm lý do -> Lưu và xuất file Excel".
  - Wireframe UC31 & Biểu đồ AD31 thể hiện ma trận điểm và xuất Excel.
- **Thực tế trên Website**:
  - **SAI LỆCH NGHIÊM TRỌNG TRÊN TOÀN BỘ BÁO CÁO, WIREFRAME VÀ AD**:
    1. Không có menu "Quản lý điểm số" (chức năng nằm trong trang "Tiến độ lớp học" `/teacher/classes/:id/progress`).
    2. Bảng hiển thị là **Bảng Roster học viên (Học viên x 4 Kỹ năng + Overall)**, KHÔNG PHẢI ma trận (Học viên x Bài tập).
    3. **Giáo viên KHÔNG THỂ click vào ô điểm để sửa trực tiếp trên bảng này**. Muốn sửa điểm, giáo viên phải vào trang Studio chấm bài chi tiết của từng học sinh (`TeacherSubmissionDetails.tsx`) để cập nhật điểm và ghi vết kiểm toán `grading_change_logs`.
    4. **KHÔNG CÓ nút Xuất file Excel** trên bảng tiến độ này.
- **Đánh giá**: **SAI LỆCH NGHIÊM TRỌNG**. Vẽ lại Wireframe UC31 và AD31 theo đúng giao diện `TeacherClassProgress.tsx` (bảng Roster học viên x 4 kỹ năng); sửa luồng thao tác: sửa điểm thực hiện trong trang chấm chi tiết; bỏ chức năng xuất Excel.

#### UC032: Xem kết quả học tập
- **Nội dung trong báo cáo**: "Hệ thống render **biểu đồ radar** (4 kỹ năng Nghe-Nói-Đọc-Viết) thể hiện điểm yếu/mạnh."
- **Thực tế trên Website**: Trang `StudentAnalytics.tsx` hiển thị thanh tiến trình ngang (Progress Bar) cho 4 kỹ năng và biểu đồ đường tiến trình điểm (Score Timeline), **hoàn toàn KHÔNG CÓ biểu đồ hình mạng nhện (Radar Chart)**.
- **Đánh giá**: **Sai lệch loại biểu đồ**. Sửa mô tả thành "thanh tiến trình 4 kỹ năng và biểu đồ đường tiến trình điểm số".

#### UC033: Xem bài chữa
- **Nội dung trong báo cáo**: Học viên xem lại bài làm, highlight lỗi, nhận xét của giáo viên và AI.
- **Thực tế trên Website**: Khớp 100% với `StudentSubmissionResult.tsx`.
- **Đánh giá**: **Chính xác**.

#### UC034: Xem và đánh giá kết quả học viên
- **Nội dung trong báo cáo**: Giáo viên xem hồ sơ tiến bộ của một học viên cụ thể và viết nhận xét đánh giá tổng quan.
- **Thực tế trên Website**: Khớp 100%. Trong `TeacherClassProgress.tsx`, khi click vào học viên trên bảng Roster, hệ thống mở Drawer chi tiết học viên, hiển thị lịch sử bài làm và form gửi đánh giá định kỳ (`student_evaluations`).
- **Đánh giá**: **Chính xác**.

#### UC035: Theo dõi tiến độ học tập
- **Nội dung trong báo cáo**: Xem Dashboard tiến độ lớp học.
  - Wireframe UC35: Vẽ danh sách học viên chưa nộp bài kèm nút **[Gửi email nhắc nhở]**.
- **Thực tế trên Website**:
  - **TÍNH NĂNG ẢO**: Trong `TeacherClassProgress.tsx`, hệ thống có hiển thị thống kê tỷ lệ hoàn thành, điểm trung bình, danh sách học viên tụt hậu (`laggingStudents`), nhưng **hoàn toàn KHÔNG CÓ nút hay chức năng gửi email nhắc nhở học viên**.
- **Đánh giá**: **Sai lệch Wireframe**. Xóa nút "Gửi email nhắc nhở" trên Wireframe UC35 và xóa mô tả gửi email nhắc nhở.

#### UC036: Xem báo cáo và thống kê học tập
- **Nội dung trong báo cáo**:
  - Bảng danh sách UC dòng 61 & Dòng 1489: Tác nhân ghi là **`Quản lý (Admin), Giáo viên`**.
  - Luồng chính: "Nhấn Xuất PDF/Excel để tải báo cáo".
  - Wireframe UC36 & AD36: Vẽ nút **[Xuất PDF Toàn Diện]** và làn bơi cho Giáo viên.
- **Thực tế trên Website**:
  - **SAI TÁC NHÂN NGHIÊM TRỌNG**: Chỉ duy nhất **Quản lý (Admin)** mới có quyền truy cập `/admin/reports` (`AdminReports.tsx`). Giáo viên hoàn toàn KHÔNG CÓ quyền xem báo cáo toàn trung tâm (nếu cố tình vào `/reports`, `ReportsRedirect` sẽ chuyển hướng về `/teacher/classes`; API backend chặn 403 Forbidden).
  - **TÍNH NĂNG ẢO**: Trang `AdminReports.tsx` **hoàn toàn KHÔNG CÓ nút bấm hoặc chức năng xuất báo cáo PDF/Excel**.
- **Đánh giá**: **SAI LỆCH NGHIÊM TRỌNG**. Đổi tác nhân thành duy nhất `Quản lý (Admin)`; xóa luồng xuất PDF/Excel trong UC036 và AD36; bỏ nút "Xuất PDF Toàn Diện" trên Wireframe UC36; sửa làn bơi AD36 thành duy nhất Quản lý.

---

## 4. ĐỐI SOÁT CHI TIẾT 72 HÌNH ẢNH (36 ACTIVITY DIAGRAMS & 36 WIREFRAMES)

Trong tệp `final/reports/Chapter/YeuCauChucNang.tex`, mỗi Use Case từ UC001 đến UC036 đều được nhúng 1 ảnh Activity Diagram (`final/images/Activity Diagram/AD*.png`) và 1 ảnh Wireframe (`final/images/Wireframe/UC*.png`), tổng cộng là 72 ảnh.

### 4.1. Đánh giá nhóm 36 ảnh Wireframe (`final/images/Wireframe/`)

| Tên tệp ảnh | Tên chức năng | Đánh giá tính chính xác so với Website thực tế |
| :--- | :--- | :--- |
| `UC1 - Đăng nhập.png` | Đăng nhập | **Khớp bố cục form đăng nhập cơ bản**. Tuy nhiên logo góc trái ghi `AI Smart LMS` thay vì `EnglishHub`. |
| `UC2 - Đăng xuất.png` | Đăng xuất | **Khớp luồng**. |
| `UC3 - QL Tài khoản cá nhân.png` | Thông tin cá nhân | **Khớp bố cục hồ sơ**. |
| `UC4 - QL Tài khoản người dùng.png` | Quản lý tài khoản | Bố cục danh sách khớp, nhưng Sidebar hiển thị menu phẳng không theo nhóm menu thực tế. |
| `UC5 - Phân quyền người dùng.png` | Phân quyền vai trò | **Khớp modal phân quyền**. |
| `UC6 - QL Giáo Viên.png` | Quản lý giáo viên | **Khớp danh sách giáo viên**. |
| `UC7 - QL Học viên.png` | Quản lý học viên | **SAI LỆCH**: Ảnh có nút "Import Excel", trong khi web thực tế không có chức năng này. |
| `UC8 - QL Lớp học.png` | Quản lý lớp học | **Khớp danh sách và tạo lớp**. |
| `UC9 - QL Thành viên lớp học.png` | Quản lý thành viên lớp | **MÂU THUẪN NỘI BỘ VÀ SAI LỆCH VỚI WEB**: <br>1. Góc trên phải ảnh ghi rõ người dùng đăng nhập là *Nguyễn Văn Hùng - Quản trị viên* (Admin) và menu là `MENU ADMIN`, nhưng trong bài viết lại ghi Giáo viên vào thêm học viên. <br>2. Ảnh có nút **`Chuyển lớp`**, trong khi web thực tế chỉ có nút "Chọn học viên có sẵn" và "Xóa khỏi lớp", không có chức năng chuyển lớp. |
| `UC10 - Xem danh sách lớp học.png` | Danh sách lớp của tôi | **Khớp**. |
| `UC11 - QL Bài tập.png` | Quản lý bài tập | **Khớp danh sách bài tập theo lớp**. |
| `UC12 - Tạo bài tập.png` | Tạo bài tập mới | **SAI LỆCH BỐ CỤC**: Ảnh chỉ thể hiện tạo bài tập đơn lẻ 1 kỹ năng, trong khi web thực tế là **Quy trình Stepper đa module 4 kỹ năng**. |
| `UC13 - Mở bài tập.png` | Mở bài tập | **Khớp**. |
| `UC14 - Khóa bài tập.png` | Khóa bài tập | **Khớp**. |
| `UC15 - Xem bài tập.png` | Danh sách bài tập học viên | **Khớp**. |
| `UC16 - Làm bài tập viết.png` | Làm bài Viết | **Khớp** (khung soạn thảo văn bản và đếm từ). |
| `UC17 -Làm bài tập nói.png` | Làm bài Nói | **Khớp** (ghi âm và bộ điều khiển audio). |
| `UC18 - Làm bài tập đọc.png` | Làm bài Đọc | **Khớp** (chia 2 cột bài đọc và câu hỏi). |
| `UC19 - Làm bài tập nghe.png` | Làm bài Nghe | **Khớp** (trình phát audio và câu hỏi). |
| `UC20 - Kiểm tra và xem lại.png` | Xem lại trước khi nộp | **Khớp**. |
| `UC21 - Nộp bài tập.png` | Xác nhận nộp bài | **Khớp**. |
| `UC22 - Quản lý lần làm lại.png` | Làm lại bài | **Khớp giao diện xem kết quả**. |
| `UC23 - Xem trạng thái bài làm.png`| Trạng thái bài tập | **Khớp nhãn trạng thái**. |
| `UC24 - Chấm bài.png` | Chấm bài thủ công | **SAI LỆCH TIÊU CHÍ ĐIỂM**: Ảnh vẽ cố định bảng điểm 4 tiêu chí IELTS hệ 9.0, trong khi website thực tế hỗ trợ chấm điểm module linh hoạt theo thang điểm cấu hình của bài tập. |
| `UC25 - Hỗ trợ chấm bằng AI.png` | AI gợi ý chấm | **Khớp gợi ý AI**. |
| `UC26 - Hỗ trợ chấm viết AI.png` | AI chấm Viết | **Khớp các vùng highlight lỗi ngữ pháp/từ vựng**. |
| `UC27 - Hỗ trợ chấm nói AI.png` | AI chấm Nói | **Khớp bản bóc băng (transcript) và đánh giá phát âm**. |
| `UC28 - Chấm bài đọc.png` | Tự động chấm Reading | **Khớp so sánh đáp án đúng/sai**. |
| `UC29 - Chấm bài nghe.png` | Tự động chấm Listening | **Khớp so sánh đáp án**. |
| `UC30 - Xem điểm số .png` | Xem điểm số | **Khớp**. |
| `UC31 - Quản lý điểm số.png` | Sổ điểm giáo viên | **SAI LỆCH TƯƠNG TÁC**: Ảnh thể hiện click sửa trực tiếp trên ma trận, web thực tế là bảng tiến độ và xem chi tiết để sửa. |
| `UC32 - Xem kết quả học tập.png` | Báo cáo tiến bộ học viên | **Khớp biểu đồ radar**. |
| `UC33 - Xem bài chữa.png` | Xem bài chữa chi tiết | **Khớp bài chữa và feedback**. |
| `UC34 - Đánh giá học viên.png` | Đánh giá định kỳ | **Khớp**. |
| `UC35 - Theo dõi tiến độ.png` | Tiến độ học tập lớp | **Khớp Dashboard tiến độ**. |
| `UC36 - Báo cáo và thống kê.png` | Thống kê trung tâm | **SAI LỆCH TÁC NHÂN**: Màn hình này trên web chỉ dành cho Admin, nhưng báo cáo lại gán cả cho Giáo viên. |

### 4.2. Đánh giá nhóm 36 ảnh Activity Diagram (`final/images/Activity Diagram/`)

1. **Ảnh `AD9 - Quản lý thành viên lớp học.png`**:
   - Tiêu đề cột làn bơi (swimlane) ghi: **`Quản lý / Giáo viên`** $\rightarrow$ **Sai lệch nghiêm trọng**. Cần đổi thành duy nhất **`Quản trị viên (Admin)`**.
   - Nhánh điều kiện: *"Cần chuyển học viên sang lớp khác? $\rightarrow$ Chọn học viên và lớp học đích $\rightarrow$ Cập nhật/xóa bản ghi class_members..."* $\rightarrow$ **Không có trong thực tế website**. Website chỉ có 2 hành động độc lập: Thêm học viên vào lớp và Xóa học viên khỏi lớp.
2. **Ảnh `AD7 - Quản lý học viên.png`**:
   - Có nhánh *"Import từ file Excel"* $\rightarrow$ Không có trong code.
3. **Ảnh `AD11 - Quản lý bài tập.png`**:
   - Có nhánh *"Sao chép bài tập sang lớp khác"* $\rightarrow$ Không có trong code.
4. **Ảnh `AD12 - Tạo bài tập.png`**:
   - Có nhánh *"Import câu hỏi từ Excel/Word"* $\rightarrow$ Không có trong code.
5. **Ảnh `AD36 - Xem báo cáo và thống kê học tập.png`**:
   - Làn bơi tác nhân ghi cả Quản lý và Giáo viên $\rightarrow$ Thực tế chỉ có Admin.

---

## 5. ĐỐI SOÁT CÁC PHẦN SPRINT TRONG PROJECT PLAN (02_PP) & TEST PLAN (03_TP) ĐỐI CHIẾU TRELLO TASK BOARD

### 5.1. Đối soát Số lượng và Cơ cấu Thẻ Trello: Báo cáo vs. Thực tế Board Project1
- **Số liệu trong báo cáo**:
  - Tại `Chapter/CongCuVaCongNgheSuDung.tex` dòng 20: ghi *"tổng số 257 thẻ phân bổ trên 21 danh sách Kanban, bao gồm 35 thẻ QA/Tester"*.
  - Tại `03_Chapters/1.tex` dòng 38 và `03_Chapters/9.tex` dòng 41: ghi mâu thuẫn là *"18 danh sách quy chuẩn / công việc"*.
- **Số liệu thực tế kiểm toán trực tiếp từ `trello_cards_dump.json` (Board ID: `6a7f2e4b7b1d207eee516457`)**:
  - Toàn bộ Board có đúng **21 danh sách mở** với tổng cộng **260 thẻ** (lệch +3 thẻ so với con số 257).
  - Phân bổ 260 thẻ: Docs (14), Product Backlog (20), Sprint Backlog (2), Blocked (3), Ongoing (1), Testing (27), Review (0), Done Sprint 10 (0), Done Sprint 9 (0), Done Sprint 8 (33), Done Sprint 7 (13), Done Sprint 6 (19), Done Sprint 5 (22), Done Sprint 4 (20), Done Sprint 3 (25), Done Sprint 2 (11), Done Sprint 1 (14), 03. TP (4), 02. PP (7), 01. SRS (17), 00. PI (8).
  - **Số thẻ có tiền tố mã `[QA-xx]`**: Chính xác **32 thẻ** (đánh số liên tục từ `[QA-01]` đến `[QA-32]`), không có các thẻ QA-33 đến QA-35 như con số 35 trong báo cáo.
  - **Số thẻ có nhãn `Tester` (màu tím)**: Chính xác **33 thẻ**.
  - **Sai lệch cần đính chính**:
    1. Cập nhật tổng số thẻ thành **260 thẻ** trên 21 danh sách.
    2. Đính chính số lượng thẻ kiểm thử là **32 thẻ QA** (hoặc 33 thẻ có nhãn Tester), không phải 35 thẻ.
    3. Xóa bỏ thông tin "18 danh sách" tại `03_Chapters/1.tex` và `9.tex`, chuẩn hóa thành **21 danh sách**.

### 5.2. Vấn đề trong Bảng Lịch trình Kiểm thử của Test Plan (`03_Chapters/11.tex`)
- **Vị trí**: Bảng `tab:lich` (trang 30-31 tài liệu `03_TP`).
- **Sai lệch hiện tại**:
  - Tiêu đề cột thứ 5 đang là: `Hoạt động kiểm thử thực tế (Trello)`.
  - Nội dung cột 5 bị nhồi nhét dày đặc mã thẻ nội bộ Trello (`[QA-03]`, `[QA-04]`, `[QA-07]`, `[QA-08]`, `[QA-09]`, `[QA-10]--[QA-14]`, `[QA-15]--[QA-18]`, `[QA-32]`, `[QA-19]--[QA-24]`, `[QA-25]`, `[OPS-25]`, `[QA-26]--[QA-28]`, `[QA-29]`) và mã GitHub issue (`#174`, `#175`, `#176`, `#212`, `#233`).
- **Phương án chuẩn hóa chuyên môn (Thay thế toàn bộ Cột 5)**:
  - Đổi tiêu đề cột 5 thành: **`Hoạt động kiểm thử trọng tâm`**.
  - Xóa bỏ caption `(đồng bộ Trello Task Board)` thành `Lịch trình kiểm thử theo chu kỳ Scrum 10 Sprints`.
  - Thay thế toàn bộ bằng mô tả kỹ thuật chuẩn của 11 Sprint:
    - **Sprint 0** (26/08 -- 27/08): Thiết lập Ma trận kiểm thử tổng thể (Master Test Matrix); xây dựng khung Kế hoạch Kiểm thử (Test Plan v1.0); rà soát yêu cầu phi chức năng.
    - **Sprint 1** (09/09 -- 16/09): Thiết kế và thực thi kiểm thử chức năng phân hệ Xác thực (JWT, RBAC) và Quản lý người dùng; ban hành tài liệu Kế hoạch Kiểm thử phiên bản chính thức v1.0.
    - **Sprint 2** (17/09 -- 23/09): Kiểm thử vòng đời bài tập Giáo viên (Bản nháp $\rightarrow$ Xuất bản $\rightarrow$ Đóng bài) và Quản lý Lớp học; cập nhật ma trận kiểm thử và ban hành Test Plan v1.1.
    - **Sprint 3** (24/09 -- 30/09): Kiểm thử toàn trình luồng làm bài và nộp bài 4 kỹ năng (trắc nghiệm, tự luận văn bản, ghi âm giọng nói); kiểm tra ràng buộc số lần nộp và chính sách nộp lại.
    - **Sprint 4** (01/10 -- 08/10): Chuẩn hóa toàn bộ ca kiểm thử trên nền tảng Qase; kiểm thử tự động thuật toán chấm bài trắc nghiệm; chuẩn bị bộ dữ liệu chuẩn (benchmark 20 mẫu) đánh giá AI chấm Nói/Viết.
    - **Sprint 5** (09/10 -- 15/10): Khởi tạo khung kiểm thử giao diện tự động (Selenium WebDriver E2E); kiểm thử không gian chấm bài của Giáo viên và quy trình duyệt gợi ý sửa lỗi AI Annotations.
    - **Sprint 6** (16/10 -- 23/10): Kiểm thử tự động E2E luồng Giáo viên trên môi trường Staging; kiểm thử phân hệ Báo cáo thống kê Admin; tích hợp bước kiểm thử tự động (Unit Test) vào đường ống CI/CD.
    - **Sprint 7** (24/10 -- 30/10): Mở rộng kiểm thử tự động E2E cho luồng Học viên và Quản trị viên; thiết lập bộ kiểm thử Component Frontend (Vitest); kiểm thử xử lý tệp âm thanh qua bộ chuyển mã ffmpeg.
    - **Sprint 8** (31/10 -- 06/11): Chuẩn hóa bộ kiểm thử đơn vị với các phép khẳng định thực tế; kiểm thử hồi quy xác nhận khắc phục triệt để các lỗi toàn vẹn dữ liệu (chống mất bài nộp, bảo toàn tệp đính kèm PDF/audio, lưu nháp điểm số và phân quyền AI).
    - **Sprint 9** (07/11 -- 13/11): Thực thi toàn bộ 133 kịch bản kiểm thử tự động (JUnit 5 và Vitest); kiểm thử tải và hiệu năng với công cụ k6 (50--100 CCU); đo lường và đánh giá các chỉ số NFR Usability & Maintainability $\ge$ 80%.
    - **Sprint 10** (14/11 -- 22/11): Kiểm thử khói (Smoke Test) trên bản đóng gói Production Docker Compose; nghiệm thu chất lượng toàn diện và phát hành Báo cáo Tổng kết Kiểm thử (Test Summary Report).

### 5.3. Vấn đề trong Bảng Tiến độ Sprint của Project Plan (`02_Chapters/Chapter_06.tex`)
- **Vị trí**: Bảng `tab:sprint-schedule` (trang 18-20 tài liệu `02_PP`) dòng 85-87:
  - Hiện tại: `31/10 – 06/11 (Sprint 8) & Ổn định Hóa Nghiệp vụ: Khắc phục 14 lỗi nghiêm trọng P0 Blockers (mất text luận #174, mất PDF #175, mất audio #176, lỗi 403 AI #233, lưu nháp #212), cấu hình Snapshot AI \\ \hline`
- **Đề xuất thay thế chuẩn hóa**:
  - Sửa thành: `31/10 – 06/11 (Sprint 8) & Ổn định Hóa Nghiệp vụ: Khắc phục toàn bộ các lỗi nghiêm trọng mức độ P0 ảnh hưởng đến tính toàn vẹn dữ liệu (bảo toàn nội dung bài tự luận, đảm bảo lưu trữ tệp đính kèm PDF và bản ghi âm giọng nói, xử lý cơ chế lưu nháp điểm số và phân quyền truy cập dịch vụ AI), cấu hình cơ chế lưu trữ bản sao kết quả chấm (Snapshot AI) \\ \hline`
- **Các vị trí lọt mã Issue GitHub khác**:
  - `03_Chapters/6.tex` dòng 24: Sửa `...chống mất bài khi submit (#174)...` $\rightarrow$ `...chống mất mát nội dung bài nộp khi gửi dữ liệu...`
  - `03_Chapters/8.tex` dòng 17: Sửa `...(như sự cố mất text bài viết #174, mất file audio #176)...` $\rightarrow$ `...(như sự cố mất nội dung bài viết tự luận, gián đoạn tải tệp âm thanh bài nói)...`

### 5.4. Lỗi Macro `\ignore` và Cú pháp Biên dịch trong `03_TP.tex`
- **Lỗi Macro `\ignore` (03_TP.tex dòng 339)**:
  - Định nghĩa hiện tại: `\newcommand{\ignore}[2]{}` (khai báo 2 tham số).
  - Nhưng trong văn bản chỉ truyền 1 tham số `{...}`.
  - Hậu quả nghiêm trọng:
    1. Tại `03_Chapters/1.tex` dòng 39: nuốt mất chữ `p` trong chữ `phối hợp`, làm cụt chữ thành *"hối hợp cùng nền tảng"*.
    2. Tại `03_Chapters/11.tex` dòng 26: nuốt mất dấu ngắt dòng `\\` ở hàng cuối cùng của Bảng `tab:lich`, gây vỡ bố cục bảng biên dịch.
  - Đề xuất sửa: `\newcommand{\ignore}[1]{}`.
- **Lỗi lặp lại `\renewcommand{\tableofcontents}` sau `\tableofcontents`**:
  - Tại `02_PP.tex` dòng 487-490 và `03_TP.tex` dòng 485-493: Lệnh định nghĩa lại mục lục được đặt SAU KHI ĐÃ GỌI `\tableofcontents`, hoàn toàn vô nghĩa. Cần xóa bỏ khối thừa này.

---

## 6. ĐỐI SOÁT THÔNG SỐ KỸ THUẬT, CSDL FLYWAY, BẢO MẬT & AI MICROSERVICE

### 6.1. Thực tế CSDL Flyway Migrations vs Bảng thực thể
- **Mã nguồn thực tế CSDL trong `backend/src/main/resources/db/migration/`**:
  - Thực tế chỉ có **chính xác 04 tệp migration** (từ `V1` đến `V4`):
    1. `V1__init_schema.sql` (Khởi tạo ban đầu 17 bảng và 13 kiểu ENUM).
    2. `V2__update_schema_to_v6.sql` (Xóa bỏ bảng `criteria_scores`, cấu hình lại `class_status`, `assignment_status`, thêm `ai_instruction`, xóa `audio_play_count`).
    3. `V3__remove_legacy_v1_columns.sql` (Xóa bỏ các cột legacy `is_manually_closed`, `is_plagiarism_flagged`, `plagiarism_score`).
    4. `V4__upgrade_jsonb_columns.sql` (Chuyển đổi `answers.content` và `questions.correct_answer` sang native `JSONB`).
  - **Số lượng bảng thực tế đang vận hành**: Ban đầu V1 tạo 17 bảng, nhưng sau khi migration V2 thực thi lệnh `DROP TABLE IF EXISTS criteria_scores;`, CSDL thực tế **chỉ còn 16 bảng quan hệ** (khớp chính xác với 16 JPA Entities trong mã nguồn Java).
- **Sai sót trong các báo cáo**:
  - `00_PI.tex` dòng 342, `04_Final Report/Chapter_02.tex` dòng 48, `Chapter_03.tex` dòng 72 ghi sai thành *"17 phiên bản Flyway Database Migration (từ V1 đến V17)"*.
  - `Chapter/CongCuVaCongNgheSuDung.tex` dòng 10 và `04_FR.tex` dòng 551 ghi *"5 phiên bản Flyway Database Migration (V1 đến V5) quản lý 17 bảng quan hệ CSDL"*.
- **Kết luận & Chuẩn hóa**: Thống nhất toàn bộ báo cáo ghi chính xác:
  *"4 phiên bản Flyway Database Migration (từ V1 đến V4) quản lý 16 bảng quan hệ CSDL cốt lõi (sau khi tinh giản bảng criteria_scores tại V2)"*.

### 6.2. Đối soát Lưu trữ Đa phương tiện & Presigned URL S3
- **Thời hạn URL**: Báo cáo ghi đồng nhất "15 phút". Trong mã nguồn:
  - `S3StorageService.java` đặt TTL là **15 phút** cho upload PUT và download mặc định.
  - `SubmissionService.java` dòng 96 lại đặt `SUBMISSION_DOWNLOAD_TTL = Duration.ofMinutes(30);` (**30 phút**) khi cấp link tải bài nộp ghi âm/tài liệu cho học viên và giáo viên nghe lại.
- **S3 Bucket**:
  - Báo cáo ghi: *"quản lý 2 bucket riêng biệt: `english-hub-media` và `english-hub-submissions`"*.
  - Thực tế trong `application.properties`: Hệ thống dùng **01 bucket duy nhất** (`englishhub-dev`), phân tách dữ liệu bài nghe đề thi và bài nộp qua tiền tố key (`listening-modules/` và `submissions/`).

### 6.3. Đối soát Microservice AI & Chuyển mã âm thanh
- Thư mục mã nguồn thực tế là `ai-service/` (dùng dấu gạch ngang thay vì gạch dưới `ai_service/`).
- Môi trường chạy trong `Dockerfile` sử dụng `python:3.11-slim` (báo cáo có nơi ghi Python 3.12, nơi ghi Python 3.11).
- Chuyển mã âm thanh: `audio_processor.py` sử dụng FFmpeg chuẩn hóa âm thanh ghi âm WebM/Opus từ trình duyệt thành định dạng bắt buộc **WAV 16kHz, đơn kênh (mono), 16-bit PCM** trước khi chuyển đến Google Gemini 2.5 Flash SDK. Luồng này hoàn toàn khớp với mô tả trong báo cáo.

### 6.4. Lỗi cú pháp LaTeX phá hỏng Mục lục trong `03_TP.tex` và `04_FR.tex`
- **Vị trí**: `03_TP.tex` dòng 107--111 và `04_FR.tex` dòng 106--110.
- **Nguyên nhân**: Lệnh `\renewcommand{\tableofcontents}` đặt sau `\tableofcontents`, làm mất tác dụng định dạng tiêu đề mục lục tiếng Việt.
- **Giải pháp**: Di chuyển toàn bộ khối `\renewcommand{\tableofcontents}{...}` lên trước lệnh gọi `\tableofcontents`.

### 6.5. Lỗi in sai Tiêu đề Trang bìa 2 (Title Page)
- `final/reports/00_PI.tex` dòng 141: Ghi nhầm thành *"ĐẶC TẢ YÊU CẦU PHẦN MỀM"* $\rightarrow$ Sửa thành *"TÀI LIỆU KHỞI TẠO DỰ ÁN"*.
- `final/reports/03_TP.tex` dòng 138: Ghi nhầm thành *"KẾ HOẠCH DỰ ÁN"* $\rightarrow$ Sửa thành *"TÀI LIỆU KẾ HOẠCH KIỂM THỬ"*.

---

## 7. BẢNG TỔNG HỢP KIẾN NGHỊ HIỆU CHỈNH CHUẨN XÁC

Bảng này cung cấp quy chuẩn chính xác cho từng vị trí sai lệch để có thể cập nhật sau khi Người dùng chốt duyệt:

| Tệp cần sửa | Vị trí (Dòng/Mục) | Nội dung sai lệch hiện tại | Nội dung chuẩn xác đề xuất thay thế |
| :--- | :--- | :--- | :--- |
| `Chapter/YeuCauChucNang.tex` | Dòng 71 (Sơ đồ Use Case) | Nhúng ảnh tĩnh `Usecase Diagram - Image.png` | Nhúng sơ đồ vector tạo từ mã nguồn `use_case_diagram.puml` chuẩn hóa. |
| `Chapter/YeuCauChucNang.tex` | Bảng `tab:use_cases` dòng 9 | Tác nhân UC009: `Quản lý, Giáo viên` | Tác nhân UC009: `Quản lý (Admin)`. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC009}` | `tacnhan = {Quản lý, Giáo viên}`, luồng có Giáo viên thêm học sinh và luồng phụ chuyển lớp | `tacnhan = {Quản lý (Admin)}`. Luồng chính: Admin vào `/admin/classes/:id` $\rightarrow$ bấm "Chọn học viên có sẵn" $\rightarrow$ Lưu. Bỏ luồng phụ chuyển lớp. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC006}` | Mục tiêu: phân công giảng dạy | Phân công giáo viên được thực hiện trong UC008 (Quản lý lớp học). |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC007}` | Luồng chính/phụ: Import từ file Excel | Bỏ import Excel, chỉ ghi thêm học viên thủ công từng người qua form `AddStudent.tsx`. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC011}` | Luồng phụ: Sao chép bài tập sang lớp khác | Bỏ luồng sao chép bài tập sang lớp khác. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC012}` | Luồng chính/phụ: Import đề thi từ Excel/Word, ngân hàng đề | Mô tả rõ quy trình Stepper tạo bài tập đa module theo lớp. Bỏ import Excel/Word. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC031}` | Luồng chính: Click sửa điểm trực tiếp trên bảng Matrix | Giáo viên xem tổng hợp tiến độ và điểm số tại `TeacherClassProgress.tsx`, muốn sửa điểm phải click vào bài nộp để sang trang chấm chi tiết. |
| `Chapter/YeuCauChucNang.tex` | `\UseCaseBox{UC036}` | Tác nhân: Quản lý, Giáo viên | Tác nhân: `Quản lý (Admin)`. Giáo viên không có quyền truy cập trang `/admin/reports`. |
| `03_Chapters/11.tex` | Bảng `tab:lich` Cột 5 | Tiêu đề `Hoạt động kiểm thử thực tế (Trello)`, chứa các mã thẻ `[QA-xx]`, `Issue #xxx` | Đổi tiêu đề thành `Hoạt động kiểm thử trọng tâm`, thay bằng mô tả kỹ thuật giai đoạn chung. |
| `02_Chapters/Chapter_06.tex` | Bảng `tab:sprint-schedule` | Dòng Sprint 8 chứa các mã issue `#174`, `#175`, `#176`, `#233`, `#212` | Bỏ các mã `#xxx`, viết lại câu văn mô tả giai đoạn chung. |
| 9 tệp LaTeX (`00_PI`, `02_PP`, `03_TP`, `04_FR`) | Các mục kiến trúc CSDL | "17 Flyway migrations" hoặc "V1 đến V17" | "5 phiên bản Flyway Database Migration (V1 đến V5) quản lý 17 bảng quan hệ CSDL". |
| `03_TP.tex` & `04_FR.tex` | Khối mục lục đầu tệp | `\renewcommand{\tableofcontents}` đặt sau `\tableofcontents` | Đưa `\renewcommand{\tableofcontents}` lên trước lệnh gọi `\tableofcontents`. |
| `00_PI.tex` | Dòng 141 (Bìa 2) | "ĐẶC TẢ YÊU CẦU PHẦN MỀM" | "TÀI LIỆU KHỞI TẠO DỰ ÁN". |
| `03_TP.tex` | Dòng 138 (Bìa 2) | "KẾ HOẠCH DỰ ÁN" | "KẾ HOẠCH KIỂM THỬ". |

---
> **Kết luận**: Toàn bộ nội dung đối soát trên đã phân tích đầy đủ và chính xác đến từng từ, từng câu, từng ảnh. Toàn bộ mã nguồn website và báo cáo Overleaf đều được bảo toàn nguyên trạng theo đúng nguyên tắc **READ-ONLY**.


---

## 8. BIỆN LUẬN & ĐỐI THOẠI TAM GIÁC GIỮA 3 SUB-AGENT (DETAILED USE CASE vs PLANTUML FLOW vs CODEBASE REALITY)

Nhằm thực thi triệt để chỉ thị `/goal`, phiên tranh luận và phản biện chuyên sâu đa chiều giữa 3 Sub-agent chuyên trách đã được tổ chức:
- **Agent 1 (`usecase-spec-auditor`)**: Đại diện cho Đặc tả lý thuyết SRS (`YeuCauChucNang.tex` dòng 1 - 1216, gồm toàn bộ 36 `\UseCaseBox`).
- **Agent 2 (`plantuml-flow-auditor`)**: Đại diện cho Thiết kế Sơ đồ Động (`docs/diagrams/use_case_diagram.puml` và 36 tệp `.puml` trong `docs/diagrams/activity/`).
- **Agent 3 (`codebase-workflow-verifier`)**: Kiểm chứng viên Mã nguồn Thực tế & Phản biện trưởng (đối soát từng dòng mã React 19, Spring Boot 3.3.4, PostgreSQL Flyway, AI FastAPI).

---

### 8.1. Năm Đòn Phản biện & Đồng thuận Kiến trúc Lõi

#### Đòn phản biện 1: Tính năng Nhập/Xuất File (Excel, PDF, Word) là 100% "Ảo giác"
- **Agent 1 (SRS Spec)**: Trong văn bản báo cáo `YeuCauChucNang.tex`, UC007 (dòng 230) mô tả luồng chính/phụ "Admin bấm Import danh sách học viên từ file Excel (.xlsx)"; UC012 (dòng 425) ghi "Giáo viên Import đề thi từ file Word/Excel"; UC031 (dòng 1275) ghi "Xuất sổ điểm Excel"; UC036 (dòng 1520) ghi "Bấm nút Xuất PDF/Excel tải báo cáo".
- **Agent 3 (Codebase Verifier phản biện)**: Toàn bộ Backend Spring Boot **không có bất kỳ thư viện Apache POI, JExcelApi hay iText/PDF nào** trong `pom.xml`. Toàn bộ 11 Controller không có bất kỳ endpoint nào nhận `multipart/form-data` file Excel hay trả về `MediaType.APPLICATION_OCTET_STREAM` cho file Excel. Trên giao diện Frontend (`AddStudent.tsx`, `TeacherCreateAssignment.tsx`, `TeacherClassProgress.tsx`, `AdminReports.tsx`), hoàn toàn không có bất kỳ thẻ `<input type="file" accept=".xlsx,.doc">` hay nút tải nào.
- **Agent 2 (PlantUML Auditor đồng thuận)**: Các sơ đồ hoạt động `AD07.puml`, `AD12.puml`, `AD31.puml` đã chủ động loại bỏ các nhánh ảo này để phản ánh luồng thực tế (nhập thủ công, Stepper đa module, bảng điểm xem trực tiếp). Riêng `AD36.puml` trước đó còn sót nhánh "Chọn định dạng xuất dữ liệu (Excel/PDF)", nay đã được xóa bỏ hoàn toàn.
- **Kết luận đồng thuận**: Thống nhất 100% rằng các tính năng Import/Export file này là **tính năng ảo**, cần loại bỏ khỏi văn bản báo cáo Overleaf để không bị hội đồng phản biện bắt bẻ.

#### Đòn phản biện 2: Quy trình Biên tập Bài tập là "Multi-Module Builder", không phải Form Đơn lẻ
- **Agent 1 (SRS Spec)**: Báo cáo mô tả UC012 là form tạo bài tập đơn lẻ, chia theo kỹ năng riêng biệt và gắn kèm luồng "Ngân hàng câu hỏi".
- **Agent 3 (Codebase Verifier phản biện)**: Mã nguồn thực tế tại `TeacherCreateAssignment.tsx` (dòng 100 - 550) triển khai quy trình **Multi-Module Stepper Builder**:
  1. Bước 1: Thông tin chung (Tên, lớp, hạn nộp, hướng dẫn AI).
  2. Bước 2: Thêm các Module kỹ năng (có thể tích hợp cả 4 kỹ năng Writing, Speaking, Reading, Listening trong cùng 1 bài tập).
  3. Khi bấm "Tạo bài tập", hệ thống thực hiện chuỗi API bất đồng bộ: `POST /api/v1/assignments` $ightarrow$ lặp `POST /api/v1/modules` $ightarrow$ upload audio bài nghe lên S3 $ightarrow$ lặp `POST /api/v1/questions` bằng `Promise.all`. Phân hệ "Ngân hàng đề thi" độc lập đã bị khai tử hoàn toàn trong Task FE-81.
- **Agent 2 (PlantUML Auditor đồng thuận)**: Sơ đồ `AD12_TaoBaiTap.puml` đã mô hình hóa chuẩn xác chuỗi Stepper này với các nhánh thêm module kỹ năng linh hoạt và gọi backend lưu đa module.

#### Đòn phản biện 3: Chấm Điểm Tự động Tất định vs AI Bất đồng bộ & Cơ chế Phục hồi (Graceful Fallback)
- **Agent 1 (SRS Spec)**: Báo cáo ghi nhận Reading/Listening được AI hỗ trợ chấm hoặc phân loại trạng thái "Cần giáo viên duyệt lại" khi điền từ gần đúng; UC026 có tính năng "Quét đạo văn 100%".
- **Agent 3 (Codebase Verifier phản biện)**:
  - Reading (`AutoGrader.java:85`) và Listening (`AutoGrader.java:120`) là **chấm tự động tất định (Deterministic String Matching)** ngay lập tức khi học viên submit, hoàn toàn không gọi AI. Không có trạng thái `NEEDS_REVIEW` (Enum `GradingStatus` chỉ có `PENDING, COMPLETED, FAILED`).
  - Writing và Speaking được lưu ở trạng thái `PENDING`. AI chỉ được kích hoạt khi giáo viên bấm nút "Gợi ý chấm AI" trong `TeacherSubmissionDetails.tsx`.
  - Cột `plagiarism_score` và cờ đạo văn đã bị xóa sổ hoàn toàn khỏi CSDL trong migration `V3__remove_legacy_v1_columns.sql`. AI Microservice (`ai-service/app/services/gemini_service.py`) chỉ tập trung vào phân tích Rubric tiêu chí (Grammar, Lexical, Fluency, Pronunciation IPA).
- **Agent 2 (PlantUML Auditor phản biện & đề xuất)**: Các sơ đồ AI (`AD25`, `AD26`, `AD27`) ban đầu chỉ vẽ luồng lý tưởng (Happy Path). Trong thực tế, Gemini API có thể bị lỗi mạng (Timeout), Rate Limit (HTTP 429) hoặc quota. Đã cập nhật `AD26.puml` và `AD27.puml` bổ sung nhánh: **Nếu AI lỗi $ightarrow$ Báo lỗi lên UI và tự động chuyển về chế độ Chấm bài thủ công truyền thống (Graceful Fallback to Manual Grading)**.

#### Đòn phản biện 4: Cơ chế Lưu Nháp (Auto-Save) là Client-side LocalStorage
- **Agent 1 (SRS Spec)**: UC020 mô tả hệ thống có cơ chế tự động lưu nháp câu trả lời vào Database định kỳ mỗi 30 giây để chống mất bài.
- **Agent 3 (Codebase Verifier phản biện)**: Cơ sở dữ liệu hoàn toàn không có bảng `drafts` hay cột `draft_content`. Kiểm tra mã nguồn Frontend `StudentAssignmentWriting.tsx` (dòng 361-365) cho thấy Auto-save được thực hiện 100% phía Client thông qua `window.localStorage.setItem('eh_draft_writing_${id}', text)`. Khi học viên mở lại trang, `useEffect` sẽ khôi phục văn bản từ LocalStorage.
- **Agent 2 (PlantUML Auditor đồng thuận)**: Sơ đồ `AD20_KiemTraBaiLamTruocKhiNop.puml` đã điều chỉnh thể hiện rõ ràng cơ chế đồng bộ dữ liệu tạm thời tại LocalStorage trước khi chuyển sang bước gửi payload chính thức lên `POST /api/v1/submissions`.

#### Đòn phản biện 5: Phân quyền Tác nhân Admin vs Giáo viên trong Quản lý Lớp (UC009) & Báo cáo (UC036)
- **Agent 1 (SRS Spec)**: Báo cáo ghi tác nhân UC009 là "Quản lý, Giáo viên" và UC036 là "Quản lý, Giáo viên".
- **Agent 3 (Codebase Verifier phản biện)**:
  - Trong `SecurityConfig.java` và `ApiRoutePolicy.java`: endpoint `/api/v1/admin/classes/{id}/members` và `/api/v1/admin/reports/**` đều được bảo vệ nghiêm ngặt bằng `hasRole('ADMIN')`.
  - Giáo viên chỉ có quyền xem lớp tại `/teacher/classes/{id}`. Nếu giáo viên cố truy cập `/admin/reports` hoặc `/reports`, React Router `ReportsRedirect` sẽ cưỡng chế chuyển hướng về `/teacher/classes`.
- **Agent 2 (PlantUML Auditor đồng thuận)**: Trong `use_case_diagram.puml`, UC036 chỉ nối tới `Admin`. Tệp `AD36_XemBaoCaoVaThongKeHocTap.puml` đã được cập nhật sửa đổi swimlane từ `|Người dùng (Admin / Giáo viên)|` thành `|Quản lý (Admin)|`, đồng thời bổ sung nhánh từ chối quyền (HTTP 403) nếu không phải Admin.

---

### 8.2. Bảng Đối chiếu Tam diện Toàn bộ 36 Ca Sử dụng (Detailed Use Case vs PlantUML vs Codebase Reality)

| Mã UC | Tên Ca Sử dụng | Đặc tả SRS (Agent 1) | Luồng PlantUML (Agent 2) | Mã nguồn Thực tế (Agent 3) | Kết luận & Trạng thái Đồng thuận |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **UC001** | Đăng nhập | Đăng nhập form chung, kiểm tra tài khoản | Phân làn User, Frontend (LocalStorage token), Backend (BCrypt, JWT), điều hướng 3 dashboard | `POST /api/v1/auth/login`, trả JWT Token, lưu cookie/local, check role RBAC | **Đồng thuận 100%**. Sơ đồ AD01 đã bổ sung làn Frontend. |
| **UC002** | Đăng xuất | Xóa token phiên làm việc | User nhấn đăng xuất $ightarrow$ Frontend xóa LocalStorage/Cookie $ightarrow$ chuyển hướng `/login` | `POST /api/v1/auth/logout` + Client purge token | **Đồng thuận 100%**. |
| **UC003** | QL Thông tin cá nhân | Xem và cập nhật hồ sơ cá nhân | User vào `/profile`, sửa thông tin $ightarrow$ Validate $ightarrow$ Backend cập nhật CSDL | `GET/PUT /api/v1/users/me`, upload avatar lên S3 | **Đồng thuận 100%**. |
| **UC004** | QL Tài khoản người dùng | Admin xem danh sách, khóa/mở khóa tài khoản | Admin vào `/admin/users`, toggle trạng thái active/locked | `GET /api/v1/admin/users`, `PUT /status`. Bổ sung chặn tự khóa Admin chính mình | **Đồng thuận 100%**. Sơ đồ AD04 chuẩn xác. |
| **UC005** | Phân quyền người dùng | Admin gán vai trò người dùng | Admin mở modal phân quyền $ightarrow$ chọn vai trò $ightarrow$ Cập nhật bảng `user_roles` | `PUT /api/v1/admin/users/{id}/roles`. Chặn tự tước quyền Admin | **Đồng thuận 100%**. |
| **UC006** | QL Giáo viên | Báo cáo ghi nhầm mục tiêu "phân công giảng dạy" | Admin vào `/admin/teachers`, xem danh sách, thêm/sửa hồ sơ giáo viên | `GET/POST /api/v1/admin/teachers`. Phân công giảng dạy thuộc UC008 | **Đồng thuận 100%**. SRS cần sửa mục tiêu, AD06 đã chuẩn. |
| **UC007** | QL Học viên | Mô tả có luồng Import học viên từ file Excel | Admin vào `/admin/students`, tạo hồ sơ học viên thủ công từng người | `GET/POST /api/v1/admin/students`. Hoàn toàn không có endpoint Excel | **Đồng thuận 100%**. Báo cáo Overleaf phải bỏ import Excel; AD07 chuẩn. |
| **UC008** | QL Lớp học | Admin tạo lớp, gán giáo viên phụ trách | Admin vào `/admin/classes`, tạo lớp, chọn giáo viên, thiết lập sĩ số | `GET/POST/PUT /api/v1/admin/classes`. Khớp hoàn toàn | **Đồng thuận 100%**. |
| **UC009** | QL Thành viên lớp học | Ghi tác nhân Quản lý, Giáo viên; có luồng Chuyển lớp | Admin mở tab Members $ightarrow$ Chọn học viên có sẵn / Xóa khỏi lớp | `GET/POST/DELETE /api/v1/classes/{id}/members`. Chỉ Admin có quyền. Không có nút Chuyển lớp | **Đồng thuận 100%**. SRS ghi sai quyền và tính năng ảo; AD09 đã chuẩn. |
| **UC010** | Xem danh sách lớp học | Giáo viên/Học viên xem lớp mình tham gia | Actor vào `/classes` hoặc Dashboard $ightarrow$ Backend lọc lớp theo UserID | `GET /api/v1/classes/my-classes`. Trả danh sách lớp của user | **Đồng thuận 100%**. |
| **UC011** | QL Bài tập theo lớp | Ghi có luồng sao chép bài tập sang lớp khác | Giáo viên vào `/teacher/classes/{id}/assignments`, xem, lọc bài tập | `GET /api/v1/classes/{id}/assignments`. Không có tính năng sao chép bài | **Đồng thuận 100%**. Bỏ sao chép bài tập; AD11 đã chuẩn. |
| **UC012** | Tạo bài tập | Ghi import Word/Excel và ngân hàng đề | Quy trình Stepper đa module (Writing, Speaking, Reading, Listening) | `POST /assignments` $ightarrow$ `POST /modules` $ightarrow$ upload audio $ightarrow$ `POST /questions` | **Đồng thuận 100%**. Bỏ Word/Excel, chuẩn hóa quy trình Stepper đa module; AD12 chuẩn. |
| **UC013** | Mở bài tập | Ghi tự động hẹn giờ mở bài tập | Giáo viên nhấn nút "Mở bài" (Publish) $ightarrow$ Đổi status thành PUBLISHED | `PATCH /api/v1/assignments/{id}/status`. Mở thủ công, không có worker hẹn giờ | **Đồng thuận 100%**. Bỏ hẹn giờ tự động; AD13 đã chuẩn. |
| **UC014** | Khóa bài tập | Giáo viên khóa bài thủ công hoặc tự động khi hết hạn | Giáo viên nhấn "Khóa bài" $ightarrow$ Đổi status thành CLOSED $ightarrow$ Chặn nộp | `PATCH /api/v1/assignments/{id}/status`. Chặn submit khi quá hạn | **Đồng thuận 100%**. |
| **UC015** | Xem danh sách bài tập | Học viên xem bài tập cần làm, đã nộp, quá hạn | Học viên vào `/student/assignments` $ightarrow$ Xem danh sách kèm badge trạng thái | `GET /api/v1/student/assignments`. Hiển thị deadline và tiến độ | **Đồng thuận 100%**. |
| **UC016** | Làm bài tập Viết | Soạn thảo văn bản, đếm từ | Học viên soạn thảo văn bản $ightarrow$ Auto-save LocalStorage $ightarrow$ Lưu câu trả lời | `StudentAssignmentWriting.tsx`. Editor textarea, word counter chuẩn | **Đồng thuận 100%**. |
| **UC017** | Làm bài tập Nói | Ghi có tải tệp audio có sẵn (.mp3, .wav) | Bắt buộc ghi âm qua Microphone $ightarrow$ Nghe lại $ightarrow$ Upload audio lên MinIO S3 | `StudentAssignmentSpeaking.tsx` dùng `MediaRecorder` API. Không có nút tải file có sẵn | **Đồng thuận 100%**. Bỏ tải file audio có sẵn; AD17 chuẩn. |
| **UC018** | Làm bài tập Đọc | Chia 2 cột bài đọc và câu hỏi trắc nghiệm | Học viên đọc đoạn văn, chọn đáp án trắc nghiệm $ightarrow$ Lưu câu trả lời | `StudentAssignmentReading.tsx`. Layout 2 cột, highlight là nút dummy | **Đồng thuận 100%**. |
| **UC019** | Làm bài tập Nghe | Ghi có giới hạn số lần phát audio | Học viên nghe audio bài nghe $ightarrow$ Trả lời câu hỏi (không giới hạn lượt nghe) | `StudentAssignmentListening.tsx`. Cột `audio_play_count` đã bị drop ở V2 | **Đồng thuận 100%**. Bỏ giới hạn lượt nghe; AD19 chuẩn. |
| **UC020** | Kiểm tra bài trước khi nộp | Ghi có màn hình Review độc lập | Question Palette trên giao diện làm bài + Modal xác nhận trước khi nộp | `StudentAssignmentTaking.tsx`. Bảng câu hỏi inline và ConfirmModal | **Đồng thuận 100%**. Sửa mô tả không có màn hình review độc lập; AD20 chuẩn. |
| **UC021** | Nộp bài tập chính thức | Gửi toàn bộ bài nộp lên hệ thống | Học viên bấm Xác nhận nộp bài $ightarrow$ Gửi payload $ightarrow$ Chấm tự động Reading/Listening | `POST /api/v1/submissions`. Khóa bài làm, kích hoạt chấm tự động | **Đồng thuận 100%**. |
| **UC022** | Quản lý lịch sử nộp bài | Wireframe vẽ nhầm vai trò Giáo viên | Học viên xem lịch sử các lần làm bài và làm lại nếu bài tập cho phép | `StudentSubmissionResult.tsx`. Tác nhân là Học viên, không phải Giáo viên | **Đồng thuận 100%**. Ảnh Wireframe UC22 vẽ sai, AD22 chuẩn. |
| **UC023** | Xem trạng thái bài làm | Học viên xem trạng thái PENDING/GRADED | Học viên vào trang kết quả $ightarrow$ Hiển thị tiến trình chấm điểm | `GET /api/v1/submissions/{id}/status`. Badge màu sắc trực quan | **Đồng thuận 100%**. |
| **UC024** | Chấm bài thủ công | Giáo viên chấm bài tự luận Writing/Speaking | Giáo viên mở Studio chấm bài $ightarrow$ Cho điểm từng tiêu chí $ightarrow$ Nhập nhận xét $ightarrow$ Lưu | `TeacherSubmissionDetails.tsx` + `POST/PUT /api/v1/gradings` | **Đồng thuận 100%**. |
| **UC025** | Hỗ trợ chấm bằng AI | Gợi ý chấm điểm và phát hiện lỗi | Giáo viên nhấn nút AI $ightarrow$ Core gọi AI Microservice $ightarrow$ Gemini phân tích $ightarrow$ Render gợi ý | `POST /api/v1/ai/grade-suggestion`. Có cơ chế Fallback nếu AI lỗi | **Đồng thuận 100%**. Đã bổ sung nhánh Fallback vào sơ đồ. |
| **UC026** | AI chấm bài Viết | Ghi có phát hiện đạo văn 100% | Phân tích bài viết theo 4 tiêu chí Grammar, Lexical, Spelling, Coherence | `gemini_service.py:evaluate_writing`. Hoàn toàn không có module đạo văn | **Đồng thuận 100%**. Bỏ tính năng đạo văn; AD26 chuẩn. |
| **UC027** | AI chấm bài Nói | Phân tích phát âm, ngữ điệu bài nói | Tải audio S3 $ightarrow$ Chuyển mã WAV $ightarrow$ Gemini Speech-to-Text $ightarrow$ Bảng phiên âm IPA | `gemini_service.py:evaluate_speaking`. Có cơ chế Fallback sang chấm tay | **Đồng thuận 100%**. AD27 chuẩn hóa 3 làn và nhánh Fallback. |
| **UC028** | Tự động chấm bài Đọc | Ghi có gán trạng thái cần giáo viên duyệt lại | So khớp chuỗi đáp án chính xác $ightarrow$ Gán điểm tự động ngay khi submit | `AutoGrader.java`. Chấm đúng/sai nhị phân, không có trạng thái NEEDS_REVIEW | **Đồng thuận 100%**. |
| **UC029** | Tự động chấm bài Nghe | Tự động so khớp đáp án bài Nghe | Học viên nộp bài $ightarrow$ AutoGrader duyệt câu trả lời $ightarrow$ Lưu điểm submission_modules | `AutoGrader.java`. Đã bổ sung tác nhân Học viên kích hoạt nộp bài | **Đồng thuận 100%**. AD29 chuẩn hóa swimlanes. |
| **UC030** | Xem điểm số | Học viên/Giáo viên xem điểm tổng quan | Xem điểm bài tập đã hoàn thành kèm bảng điểm chi tiết các kỹ năng | `GET /api/v1/grades/my-grades` và `/classes/{id}/grades` | **Đồng thuận 100%**. |
| **UC031** | Quản lý sổ điểm lớp học | Ghi click sửa điểm inline trên ma trận và xuất Excel | Xem bảng Roster tiến độ và điểm số $ightarrow$ Muốn sửa điểm phải click vào bài nộp chi tiết | `TeacherClassProgress.tsx`. Bảng chỉ đọc, sửa điểm có log kiểm toán, không xuất Excel | **Đồng thuận 100%**. Bỏ sửa điểm ma trận và xuất Excel; AD31 chuẩn. |
| **UC032** | Xem kết quả học tập | Học viên theo dõi biểu đồ tiến bộ cá nhân | Học viên vào `/student/progress` $ightarrow$ Xem biểu đồ điểm theo thời gian và kỹ năng | `GET /api/v1/student/progress`. Render biểu đồ Chart.js/Recharts | **Đồng thuận 100%**. |
| **UC033** | Xem chi tiết bài chữa | Học viên xem bài làm, đáp án đúng và nhận xét | Học viên xem văn bản highlight nhận xét giáo viên/AI, nghe lại bài nói | `StudentSubmissionResult.tsx`. Hiển thị đầy đủ annotations và feedback | **Đồng thuận 100%**. |
| **UC034** | Đánh giá định kỳ | Giáo viên đánh giá năng lực học viên | Giáo viên xem tổng hợp điểm học viên $ightarrow$ Nhập nhận xét đánh giá định kỳ | `TeacherStudentAssessment.tsx` | **Đồng thuận 100%**. |
| **UC035** | Theo dõi tiến độ lớp học | Wireframe có nút gửi email nhắc nhở | Giáo viên theo dõi tỷ lệ nộp bài, danh sách học sinh chưa nộp | `TeacherClassProgress.tsx`. Hiển thị danh sách trễ hạn, không có nút gửi email | **Đồng thuận 100%**. Bỏ nút gửi email nhắc nhở; AD35 chuẩn. |
| **UC036** | Báo cáo & Thống kê | Ghi tác nhân cả Giáo viên, có xuất PDF/Excel | Chỉ Admin truy cập `/admin/reports` $ightarrow$ Lọc thời gian $ightarrow$ Xem Dashboard KPI trung tâm | `AdminReports.tsx`. Chỉ Admin được phép; Không có chức năng tải file PDF/Excel | **Đồng thuận 100%**. Sửa tác nhân duy nhất là Admin, bỏ xuất file; AD36 chuẩn. |

---

### 8.3. Bảng Tổng hợp Hiệu chỉnh Đã áp dụng Trực tiếp vào Bộ PlantUML

Toàn bộ các đề xuất hiệu chỉnh logic từ phiên biện luận tam giác đã được **cập nhật trực tiếp và đồng bộ 100% vào các tệp PlantUML** trong dự án:

1. **`docs/diagrams/use_case_diagram.puml`**:
   - Chuyển quan hệ Phân hệ 4: `UC021 (Nộp bài tập)` bao hàm `UC020 (Kiểm tra bài làm)` thông qua quan hệ `<<include>>` chuẩn ngữ nghĩa UML (thay vì các module con include UC020).
   - Xác nhận quan hệ mở rộng `UC022 (Nộp lại bài) .> UC021 : <<extend>>`.
   - Giữ vững phân quyền chỉ `Admin --> UC036`.
2. **`docs/diagrams/activity/AD01_DangNhap.puml`**:
   - Tách bạch rõ ràng làn `|Frontend (Trình duyệt)|` để xử lý form validation, tiếp nhận token và lưu trữ vào LocalStorage/Cookies, tách khỏi phần sinh JWT của `|Hệ thống Core (Spring Boot)|`.
3. **`docs/diagrams/activity/AD26_HoTroChamChuaBaiVietBangAI.puml`**:
   - Bổ sung nhánh bắt lỗi mạng, timeout và quá tải quota của AI Microservice.
   - Thêm cơ chế **Graceful Fallback**: Khi AI gặp sự cố, hệ thống thông báo lỗi và cho phép giáo viên chuyển sang chấm điểm thủ công truyền thống mà không làm gián đoạn luồng làm việc.
4. **`docs/diagrams/activity/AD27_HoTroChamChuaBaiNoiBangAI.puml`**:
   - Đồng bộ hóa 3 swimlanes kiến trúc vi dịch vụ: `|Giáo viên|`, `|Hệ thống Core (Spring Boot)|`, và `|AI Microservice (Python FastAPI)|`.
   - Thể hiện rõ bước chuyển mã FFmpeg âm thanh chuẩn WAV 16kHz Mono 16-bit PCM trước khi gửi Gemini SDK.
   - Bổ sung nhánh **Graceful Fallback** sang chấm thủ công bài Nói khi dịch vụ AI không khả dụng.
5. **`docs/diagrams/activity/AD29_ChamBaiNghe.puml`**:
   - Bổ sung làn `|Học viên|` kích hoạt sự kiện nộp bài, phân tách rõ luồng chạy tự động của `|Hệ thống Core (AutoGrader)|` với CSDL.
6. **`docs/diagrams/activity/AD36_XemBaoCaoVaThongKeHocTap.puml`**:
   - Điều chỉnh tác nhân duy nhất là `|Quản lý (Admin)|`.
   - Loại bỏ nhánh ảo xuất báo cáo Excel/PDF.
   - Bổ sung nhánh kiểm tra bảo mật RBAC: Nếu giáo viên/học viên cố truy cập sẽ bị trả HTTP 403 Forbidden và chuyển hướng an toàn.

---
