# Giải đáp Đề cương Ôn tập Lý thuyết — Kiểm thử phần mềm (Đầy đủ, Suy luận Sâu & Bám sát Giáo trình LMS UTC)

Tài liệu này trả lời chi tiết 12 câu hỏi lý thuyết trong `docs/ĐỀ CƯƠNG ÔN TẬP MÔN KIỂM THỬ PHẦN MỀM_CQ.docx`, khai thác toàn bộ nội dung chữ và sơ đồ hình ảnh từ các bộ slide bài giảng (ThS. Nguyễn Thu Hường) đã thu thập từ khóa học LMS (`course/11533/view`) tại `knowledge/03_LMS_Course_11533_TongHop.md` và `knowledge/slide_images/`.

---

## 1. Khái niệm kiểm thử phần mềm, kiểm định, thẩm định. Đặc điểm của kiểm thử phần mềm

### 1.1. Khái niệm Kiểm thử phần mềm (Software Testing)
- **Định nghĩa**: Kiểm thử phần mềm là một quá trình thực hiện trong một chương trình nhằm mục đích tìm kiếm các lỗi có thể xảy ra của chương trình.
- **Suy luận về mục đích**: Slide nhấn mạnh *"Mục đích của kiểm thử là tìm ra lỗi, không phải tìm ra nguyên nhân gây ra lỗi"*. Điều này phân định rạch ròi vai trò giữa **kiểm thử (Testing)** — phát hiện và chứng minh sự sai lệch của phần mềm — với **gỡ lỗi (Debugging)** của lập trình viên — truy tìm nguyên nhân gốc rễ trong mã nguồn để sửa.
- Trong khái niệm tổng thể, Kiểm thử phần mềm được nhìn nhận gồm hai quá trình bổ trợ cho nhau là **Kiểm định (Verification)** và **Thẩm định (Validation)**. *(Nguồn: `1_Giới thiệu KTPM` — Slide 10)*

### 1.2. Kiểm định (Verification) và Thẩm định (Validation)
- **Kiểm định (Verification)**: Trả lời câu hỏi *"Are we building the product right?"* — Chúng ta có đang xây dựng một phần mềm **tương thích với đặc tả yêu cầu** hay không? Quá trình này kiểm tra tính tuân thủ của sản phẩm ở từng giai đoạn so với tài liệu đầu vào của giai đoạn đó (ví dụ: thiết kế có bám sát đặc tả yêu cầu không, code có đúng thiết kế không).
- **Thẩm định (Validation)**: Trả lời câu hỏi *"Are we building the right product?"* — Chúng ta có đang xây dựng một phần mềm **thỏa mãn những gì người dùng thực sự yêu cầu** hay không? Quá trình này đánh giá phần mềm trên phương diện thực thi và sử dụng thực tế, bảo đảm sản phẩm giải quyết đúng bài toán của khách hàng. *(Nguồn: `1_Giới thiệu KTPM` — Slide 11)*

### 1.3. Đặc điểm của kiểm thử phần mềm
1. **Process (Là một tiến trình)**: Kiểm thử không phải một hành động đơn lẻ làm một lần rồi thôi, mà là một chuỗi hoạt động có hệ thống lặp lại xuyên suốt dự án.
2. **All life cycle activities (Gắn với mọi hoạt động vòng đời)**: Kiểm thử được thực hiện trong mọi pha của quy trình phát triển phần mềm (từ thu thập yêu cầu, phân tích, thiết kế đến lập trình và triển khai) chứ không chỉ sau khi code xong.
3. **As a program (Cần quy trình như phát triển phần mềm)**: Tương tự như xây dựng một phần mềm, hoạt động kiểm thử cũng đòi hỏi đầy đủ các bước: lập kế hoạch, phân tích, thiết kế ca kiểm thử, cài đặt/chuẩn bị môi trường và thực thi để đưa ra báo cáo kết quả cuối cùng.
4. **Static vs Dynamic (Kiểm thử tĩnh và kiểm thử động)**:
   - *Static test* (kiểm thử tĩnh): thực hiện mà **không cần chạy chương trình** (ví dụ: reviewing, walkthrough, inspection tài liệu/mã nguồn), giúp chặn lỗi sớm ngay từ pha yêu cầu/thiết kế.
   - *Dynamic test* (kiểm thử động): thực hiện **cần đến việc thực thi chương trình** hoặc một phần chương trình (ví dụ: unit test, integration test, system test...), giúp kiểm chứng hành vi thực tế khi chạy. *(Nguồn: `1_Giới thiệu KTPM` — Slide 13, 14; `3_Kiểm thử hộp trắng` — Slide 8)*

---

## 2. So sánh giữa Kiểm định (Verification) và Thẩm định (Validation)

| Tiêu chí | Kiểm định (Verification) | Thẩm định (Validation) |
| --- | --- | --- |
| **Câu hỏi cốt lõi** | *Are we building the product right?* — Xây dựng sản phẩm có đúng theo đặc tả/quy chuẩn không? | *Are we building the right product?* — Sản phẩm xây dựng có đúng cái người dùng cần không? |
| **Vị trí trên mô hình chữ V** | Nằm ở **nhánh trái** (*Verification Phases*): `Requirement Gathering / Analysis` → `System Analysis / Functional Specification` → `High Level / Software Design` → `Detailed / Module Design` → `Coding`. | Nằm ở **nhánh phải** (*Validation Phases*): `Unit Testing` → `Integration Testing` → `System Testing` → `User Acceptance Testing`. |
| **Mối liên hệ lập kế hoạch** | Ngay ở từng pha nhánh trái, đội kiểm thử đã lập kế hoạch test tương ứng (`User Acceptance Test Plan`, `System Test Plan`, `Integrated Test Plan`, `Unit Test Plan`). | Nhánh phải thực thi các bản kế hoạch test đã chuẩn bị ở nhánh trái để đối chiếu với từng cấp độ phát triển. |
| **Hình thức & Kỹ thuật gắn liền trong giáo trình** | Bao gồm kiểm thử tĩnh (`reviewing`, `inspection` tài liệu/thiết kế) và theo `5_Kiểm thử hộp đen` (Slide 4), kiểm thử hộp đen xác định hoạt động của phần mềm có đáp ứng đặc tả hay không (quá trình *verification*). | Chủ yếu là kiểm thử động qua việc chạy hệ thống ở các mức `Unit → Integration → System → Acceptance`; theo `3_Kiểm thử hộp trắng` (Slide 4), kiểm thử hộp trắng xác định hoạt động thông qua việc cài đặt (quá trình *validation*). |

**Phân tích mối quan hệ & ý nghĩa**:
- Verification và Validation không tách rời mà song hành theo **Mô hình chữ V**: Verification bảo đảm *mỗi bước chuyển tiếp* (từ Yêu cầu → Thiết kế → Code) không làm sai lệch đặc tả; còn Validation bảo đảm *sản phẩm chạy thực tế* đáp ứng đúng kỳ vọng người dùng.
- Nếu làm tốt Verification nhưng bỏ qua Validation (ví dụ *Requirement 4* trong `1_Giới thiệu KTPM` — Slide 21: sai ngay từ lúc lấy yêu cầu, sau đó thiết kế và code đúng hệt yêu cầu sai đó), hệ thống vẫn giao nhầm sản phẩm (`wrong product delivered`) dù code không hề sai so với thiết kế. Ngược lại, nếu chỉ kiểm thử động ở cuối (Validation) mà thiếu Verification sớm, chi phí sửa lỗi thiết kế/yêu cầu sẽ đội lên gấp nhiều lần.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 11, 12, 14, 21; `2_Quy trình KTPM` — Slide 18; `3_Kiểm thử hộp trắng` — Slide 4; `5_Kiểm thử hộp đen` — Slide 4)*

---

## 3. Quy trình kiểm thử phần mềm gồm những bước nào?

Theo giáo trình (`2_Quy trình KTPM`), quy trình kiểm thử phần mềm là tập hợp các bước có hệ thống nhằm bảo đảm chất lượng sản phẩm, gồm **4 bước chính** liên hoàn nhau (mỗi bước có thể thực hiện thủ công *Manual* hoặc tự động *Automation*):

1. **Bước 1 — Lập kế hoạch kiểm thử (`Test Planning`)**:
   - *Người chịu trách nhiệm*: **Test Manager**.
   - *Đầu vào*: Requirements/Scope, danh mục thành phần cần kiểm thử (*Specified: what will be test?*), Test Estimation, Strategy Testing, Types of Test, Environment Test.
   - *Các bước triển khai chi tiết (B1–B8)*:
     - **B1**: Phân tích sản phẩm (ai dùng, chức năng, phần cứng/phần mềm).
     - **B2**: Xây dựng chiến lược kiểm thử (2.1 Định nghĩa phạm vi kiểm thử; 2.2 Xác định loại kiểm thử; 2.3 Tạo và lưu trữ tài liệu Risk & Issues; 2.4 Xác định nhân sự và thời điểm sẵn sàng).
     - **B3**: Xác định mục tiêu kiểm thử.
     - **B4**: Xác định tiêu chí kiểm thử (tiêu chí thực hiện, tiêu chí đình chỉ, tiêu chí kết thúc).
     - **B5–B6**: Hoạch định nguồn lực và thiết lập môi trường kiểm thử.
     - **B7**: Xây dựng lịch trình kiểm thử.
     - **B8**: Xác định các sản phẩm bàn giao (*deliverables*).
   - *Đầu ra*: Tài liệu **Test Plan**.
2. **Bước 2 — Phân tích và thiết kế kiểm thử (`Test Analysis & Design`)**:
   - *Người chịu trách nhiệm*: **Test Analyst**.
   - *Đầu vào*: Requirements, Specified Requirements, Test Plan.
   - *Nội dung thực hiện*: Thiết kế bộ ca kiểm thử sao cho bao phủ đầy đủ các khía cạnh kiểm thử cho từng yêu cầu (cả luồng đúng lẫn ngoại lệ, như ví dụ kiểm thử chức năng đăng nhập trong Slide 60).
   - *Đầu ra*: **Test Cases / Test Scripts**, **Test Procedures**, **Test Scenarios**, **Test Data**.
3. **Bước 3 — Thực thi kiểm thử (`Test Executing`)**:
   - *Người chịu trách nhiệm*: **Tester**.
   - *Đầu vào*: Test Cases/Scripts, Test Procedures, Test Scenarios, Test Data.
   - *Nội dung thực hiện*: Chạy ca kiểm thử và quản lý trạng thái thực thi theo vòng đời (`Open` → `In Progress` → `Passed`/`Failed` → `Verified Passed`/`Verified Failed` hoặc `Reopened`/`Rejected`). Khi phát hiện lỗi, thực hiện theo quy trình sống của lỗi (`Open` → `Assigned` → `Fixed` → `To be Verified` → `Closed/Verified` hoặc `Re-opened`).
   - *Đầu ra*: **Test Results**, **Test** (và báo cáo lỗi).
4. **Bước 4 — Báo cáo và đánh giá (`Test Report & Evaluation`)**:
   - *Người chịu trách nhiệm*: **Tester / Test**.
   - *Đầu vào*: Test Results (tổng hợp số lượng Passed, Failed, Pending, Errors theo từng chức năng/module như biểu đồ báo cáo ở Slide 64).
   - *Đầu ra*: **Final Test Reports** để quyết định nghiệm thu hay tiếp tục sửa lỗi.

*(Nguồn: `2_Quy trình KTPM` — Slide 4, 43, 45–64; `1_Giới thiệu KTPM` — Slide 23)*

---

## 4. So sánh Kiểm thử hộp đen và Kiểm thử hộp trắng

| Tiêu chí | Kiểm thử hộp đen (Black-Box Testing) | Kiểm thử hộp trắng (White-Box Testing) |
| --- | --- | --- |
| **Góc nhìn hệ thống** | Coi phần mềm là một "hộp đen", chỉ quan tâm **Input → Output** dựa trên đặc tả yêu cầu; không quan tâm cấu trúc dữ liệu hay thuật toán cài đặt bên trong. | Mở "hộp trắng" nhìn thẳng vào **cấu trúc dữ liệu, câu lệnh và thuật toán** được cài đặt bên trong mã nguồn. |
| **Mục tiêu theo giáo trình** | Xác định hoạt động của phần mềm có đáp ứng đặc tả hay không (gắn với *verification* trong slide Chương 5). | Xác định hoạt động của phần mềm thông qua việc cài đặt (gắn với *validation* trong slide Chương 3). |
| **Yêu cầu người thực hiện** | **Không cần** kiến thức về ngôn ngữ lập trình; tập trung hiểu rõ nghiệp vụ và đặc tả. | **Phải có** kiến thức vững về ngôn ngữ lập trình và cấu trúc mã nguồn (thường do lập trình viên hoặc tester có chuyên môn code thực hiện). |
| **Mức kiểm thử áp dụng** | Áp dụng cho `Integration Test`, `System Test` và đặc biệt quan trọng ở `Acceptance Test`. | Áp dụng chủ yếu cho `Unit Test`, `Regression Test` (cũng có thể dùng ở `Integration Test`, `System Test`). |
| **Phân loại & Kỹ thuật** | Bao gồm kiểm thử **chức năng** và **phi chức năng** (hiệu năng, tính mở...); 5 kỹ thuật chính: Phân lớp tương đương, Phân tích giá trị biên, Bảng quyết định, Sơ đồ chuyển trạng thái, Lược đồ nhân quả. | Chia 2 nhánh: **Static** (Reviews/Walkthrough/Inspection, Coding standards, Check list) và **Dynamic** (Kiểm thử luồng điều khiển: CFG, `C(Vg)`, phủ cấp 1–3, kiểm thử vòng lặp; Kiểm thử luồng dữ liệu). |
| **Ưu & Nhược điểm nổi bật** | Độc lập với code, phản ánh đúng góc nhìn người dùng; nhưng dễ bỏ sót nhánh logic ẩn hoặc code thừa bên trong. | Thực hiện được sớm ngay cả khi chưa có giao diện UI, kiểm soát lỗi mã lệnh tối đa; nhưng tốn thời gian, đòi hỏi nhân lực tay nghề cao và khó mở rộng khi hệ thống quá lớn. |

*Lưu ý mở rộng*: Sự kết hợp giữa `Black Box Testing + White Box Testing` tạo thành **Gray Box Testing** (`1_Giới thiệu KTPM` — Slide 26).

*(Nguồn: `1_Giới thiệu KTPM` — Slide 26; `3_Kiểm thử hộp trắng` — Slide 4–9; `5_Kiểm thử hộp đen` — Slide 2, 4, 5)*

---

## 5. Nêu một số mức kiểm thử phần mềm

Theo sơ đồ mức kiểm thử từ `Start (Requirements & Design)` đến `Finish` (`1_Giới thiệu KTPM` — Slide 24) và mô hình chữ V (`2_Quy trình KTPM` — Slide 18), hệ thống có **5 mức kiểm thử** phối hợp theo tiến trình từ nhỏ đến lớn và có vòng lặp hồi quy:

1. **Unit Testing (Kiểm thử đơn vị)**: Kiểm thử từng hàm, phương thức hoặc module độc lập ngay sau bước *Module Design / Detailed Design & Coding*, nhằm bảo đảm logic thuật toán và xử lý dữ liệu của từng đơn vị chạy đúng.
2. **Regression Testing (Kiểm thử hồi quy)**: Thực hiện kiểm thử lại các phần mềm/module sau khi sửa lỗi hoặc bổ sung tính năng, nhằm chắc chắn thay đổi mới không làm hỏng các chức năng vốn đang chạy đúng (được đặt giữa các mức trên sơ đồ Slide 24 với mũi tên vòng lặp).
3. **Integration Testing (Kiểm thử tích hợp)**: Kiểm thử sự ghép nối, truyền dữ liệu và giao tiếp giữa các module đã qua Unit Test (tương ứng với *Software Design / High Level Design*).
4. **System Testing (Kiểm thử hệ thống)**: Kiểm thử toàn bộ hệ thống hoàn chỉnh như một thể thống nhất, đánh giá cả chức năng lẫn phi chức năng (hiệu năng, tải, bảo mật, giao diện...) đối chiếu với *System Analysis / Functional Specification*.
5. **Acceptance Testing (Kiểm thử chấp nhận — UAT)**: Mức kiểm thử cuối cùng đối chiếu với *Requirement Gathering / Analysis*, do khách hàng hoặc người dùng cuối đánh giá để quyết định nghiệm thu sản phẩm.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 12, 24, 25; `2_Quy trình KTPM` — Slide 18)*

---

## 6. Ví dụ về lỗi phần mềm và ảnh hưởng đối với người dùng cũng như nhà sản xuất phần mềm

Giáo trình trình bày 3 sự cố lịch sử điển hình để minh họa mức độ nghiêm trọng của lỗi phần mềm:

1. **Lỗi Disney’s Lion King (1994–1995)**:
   - *Diễn biến*: Cuối năm 1994, Disney phát hành trò chơi *The Lion King Animated StoryBook*. Đến 26/12 (ngay sau Giáng sinh), hàng loạt khách hàng gọi điện phàn nàn vì phần mềm không chạy được trên máy tính của họ.
   - *Nguyên nhân*: Hệ thống không được kiểm thử trên các môi trường phần cứng/cấu hình khác nhau (*Configuration testing*).
   - *Ảnh hưởng*: Người dùng không sử dụng được sản phẩm đã mua; Disney mất uy tín nặng nề và phải **từ bỏ thị trường phần mềm**.
2. **Lỗi Intel Pentium Floating Point Division Bug (1994)**:
   - *Diễn biến*: Phép chia dấu phẩy động `(4195835 / 3145727) * 3145727 – 4195835` cho kết quả sai. Đáng chú ý là khi kiểm thử nội bộ, Intel **đã phát hiện nhưng coi đây không phải là lỗi**. Ngày 30/10/1994, Thomas R. Nicely công bố lỗi này lên Internet.
   - *Ảnh hưởng*: Người dùng mất niềm tin và không chấp nhận sản phẩm lỗi → Intel buộc phải thu hồi và chi **400.000.000 USD** để khắc phục hậu quả.
3. **Sự cố Y2K (2000)**:
   - *Diễn biến*: Từ thập niên 1970, để tiết kiệm bộ nhớ, lập trình viên lưu năm bằng 2 chữ số (ví dụ `73` thay cho `1973`) và bỏ qua tác động khi chuyển sang năm `2000` (`00`, `01`).
   - *Ảnh hưởng*: Toàn thế giới tốn **hàng trăm tỷ USD** để rà soát, cập nhật và sửa lỗi tiềm tàng trước năm 2000.

**Kết luận bài học**:
- *Với người dùng*: Bị gián đoạn công việc, thiệt hại tài chính/trải nghiệm, không hài lòng khi bỏ tiền mua sản phẩm kém chất lượng.
- *Với nhà sản xuất*: Chi phí khắc phục lỗi sau phát hành **lớn hơn rất nhiều** so với chi phí kiểm thử sớm; thương hiệu và uy tín công ty suy giảm nghiêm trọng.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 4–8)*

---

## 7. Nêu sự khác biệt giữa hai quá trình: kiểm định và thẩm định trong quy trình kiểm thử phần mềm

Dựa trên định nghĩa và mô hình chữ V trong giáo trình:
- **Khác biệt về mục tiêu đánh giá**:
  - **Kiểm định (Verification)** trả lời câu hỏi *"Are we building the product right?"* — kiểm tra xem sản phẩm ở mỗi giai đoạn có tuân thủ đúng **đặc tả yêu cầu và tài liệu thiết kế** đã đề ra hay không.
  - **Thẩm định (Validation)** trả lời câu hỏi *"Are we building the right product?"* — kiểm tra xem sản phẩm thực tế có **thỏa mãn đúng nhu cầu của người dùng** hay không.
- **Khác biệt về vị trí và cách thức thực hiện trong quy trình**:
  - **Verification** nằm ở **nhánh trái mô hình chữ V** (từ phân tích yêu cầu → phân tích hệ thống → thiết kế tổng thể → thiết kế chi tiết), gắn với việc rà soát tài liệu (*static testing*: review, inspection) và lập kế hoạch kiểm thử sớm, cũng như đối chiếu đặc tả ở hộp đen.
  - **Validation** nằm ở **nhánh phải mô hình chữ V** (`Unit Testing` → `Integration Testing` → `System Testing` → `Acceptance Testing`), gắn với việc thực thi chương trình (*dynamic testing*) và kiểm chứng cài đặt thực tế.
- **Suy luận từ sơ đồ lan truyền lỗi (`Slide 21`)**: Nếu không làm Verification ở bước yêu cầu/thiết kế (*Requirement 3 & 4*), lỗi sẽ lan xuống phần cài đặt dẫn đến phải thiết kế lại hoặc giao nhầm sản phẩm hoàn toàn dù code chạy không lỗi cú pháp.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 11, 12, 14, 21; `2_Quy trình KTPM` — Slide 18)*

---

## 8. Quan niệm sau đây là đúng hay sai: “Kiểm thử phần mềm là quy trình chứng minh phần mềm không có lỗi”

- **Khẳng định**: Quan niệm trên là **SAI**. Giáo trình xếp trực tiếp nhận định này vào nhóm *Một số quan niệm không đúng*.
- **Lý do suy luận từ bài học**:
  1. **Về mục đích của kiểm thử (`Slide 10`)**: Kiểm thử phần mềm là quá trình thực hiện chương trình nhằm **tìm kiếm các lỗi có thể xảy ra**, không phải để chứng minh phần mềm "sạch lỗi". Nếu kiểm thử không tìm ra lỗi, điều đó chỉ có nghĩa là *bộ ca kiểm thử hiện tại chưa phát hiện được lỗi*, chứ không chứng minh được lỗi không tồn tại.
  2. **Về giới hạn nguồn lực & tính bất khả thi của kiểm thử vét cạn (`Slide 29, 32`)**: Số lượng tổ hợp đầu vào, trạng thái dữ liệu và môi trường chạy thực tế là vô cùng lớn. Ta không bao giờ có đủ tài nguyên để kiểm thử vét cạn mọi trường hợp cần kiểm tra và *"không bao giờ chắc rằng ta đạt đủ 100% hoạt động kiểm thử phần mềm"*.
  3. **Về bản chất con người & đặc tả (`Slide 15, 32`)**: Phần mềm do con người tạo ra nên luôn có khả năng mắc lỗi; ngay cả tài liệu đặc tả hay công cụ kiểm thử cũng không thể chắc chắn đúng 100%.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 10, 15, 28, 29, 32)*

---

## 9. Phân biệt các khái niệm “Error”, “Fault” và “Failure” trong kiểm thử phần mềm

Ba khái niệm này tạo thành **chuỗi nhân – quả nối tiếp nhau** từ con người đến mã nguồn và tới người dùng cuối:

1. **Error (Lỗi của con người)**:
   - Là những sai sót mà **con người mắc phải** trong quá trình phát triển phần mềm (như hiểu nhầm yêu cầu khi phân tích, sai sót khi thiết kế, hoặc lập trình viên gõ sai logic khi code — thường gọi là *bug*).
   - *Tính chất lan truyền*: Error có tính phát tán dây chuyền — một Error ở bước xác định yêu cầu sẽ kéo theo thiết kế sai và cài đặt sai theo thiết kế đó (`Slide 19, 21`). **Error là nguyên nhân gốc dẫn đến Fault.**
2. **Fault (Sai sót nằm trong sản phẩm)**:
   - Là **kết quả của Error** được thể hiện và lưu lại bên trong chương trình (mã nguồn, thiết kế).
   - *Đặc điểm*: Fault có thể nằm ẩn trong một nhánh lệnh ít chạy nên khó bị phát hiện cho tới khi có ca kiểm thử hoặc dữ liệu đi qua đúng đoạn đó.
3. **Failure (Thất bại khi thực thi)**:
   - Là hiện tượng xảy ra **khi một Fault được thực thi** trong quá trình chạy chương trình (đặc biệt là lỗi bộc lộ ra ngoài khi sản phẩm đã phân phối tới người dùng).
   - Trong thực tế làm việc, nhóm phát triển thường quy chung khái niệm lỗi ghi nhận được là *bug* (theo góc nhìn tester) hay *defect* (theo góc nhìn dev), và phân loại theo mức độ ảnh hưởng: `high`, `normal` hoặc `low`.

*(Nguồn: `1_Giới thiệu KTPM` — Slide 19, 20, 21)*

---

## 10. Mục đích của một kiểm thử viên trong kiểm thử phần mềm

- **Mục đích cốt lõi**: Theo `1_Giới thiệu KTPM` (Slide 34): *"Mục đích của một kiểm thử viên là tìm các lỗi, tìm thấy chúng một cách sớm nhất có thể và chắc chắn rằng chúng sẽ được sửa"* (*"The goal of a software tester is to find bugs, find them as early as possible, and make sure they get fixed"*).
- **Phân tích 3 vế trong mục đích**:
  1. *Tìm các lỗi*: Chủ động thiết kế ca kiểm thử để phơi bày các sai lệch trong phần mềm (cả chức năng lẫn phi chức năng, các tình huống biên và ngoại lệ).
  2. *Tìm thấy sớm nhất có thể*: Tham gia kiểm thử từ các bước đầu (review đặc tả, thiết kế) để giảm chi phí sửa chữa về sau (`Slide 16`).
  3. *Chắc chắn rằng chúng sẽ được sửa*: Không dừng lại ở việc báo lỗi, kiểm thử viên theo dõi suốt **quy trình sống của lỗi** (`Slide 23`: ghi nhận `Open` → theo dõi `Assigned`/`Fixed` → kiểm tra lại ở bước `To be Verified` → chỉ đóng `Closed/Verified` khi lỗi đã thực sự được khắc phục, ngược lại `Re-opened`).
- **Tố chất cần có của kiểm thử viên (`Slide 35`)**: Là những người thám hiểm, rất nghiêm khắc, luôn sáng tạo, cầu toàn, có óc phán đoán tốt, biết thuyết phục người khác, khéo léo và thích ngoại giao (vì phải làm việc, trao đổi và bảo vệ quan điểm về lỗi với lập trình viên và quản lý dự án).

*(Nguồn: `1_Giới thiệu KTPM` — Slide 16, 23, 34, 35)*

---

## 11. Tại sao phải kiểm thử phần mềm? Các quan niệm không đúng trong kiểm thử phần mềm

### 11.1. Tại sao phải kiểm thử phần mềm?
- **Nguyên nhân gốc rễ**: Phần mềm do con người tạo ra và con người luôn có khả năng mắc lỗi (`Slide 15`).
- **4 lý do thực tiễn (`Slide 16` & `Slide 8`)**:
  1. Phát hiện lỗi sớm nhất có thể, ngay tại các bước đầu tiên trong quá trình phát triển phần mềm để tránh lỗi phát tán dây chuyền.
  2. Bảo đảm đưa ra sản phẩm chất lượng, tạo được độ tin cậy và sự hài lòng cho khách hàng.
  3. Giảm chi phí bảo trì, bảo hành sản phẩm cho nhà phát triển.
  4. Chi phí khắc phục lỗi sau khi phát hành (như vụ Intel mất 400 triệu USD hay sự cố Y2K tốn hàng trăm tỷ USD) thường **lớn hơn rất nhiều** so với chi phí đầu tư cho kiểm thử ngay từ đầu.

### 11.2. Các quan niệm không đúng trong kiểm thử phần mềm
1. *“Kiểm thử phần mềm là quy trình chứng minh phần mềm không có lỗi”* → Sai, kiểm thử chỉ tìm sự hiện diện của lỗi (`Slide 28`).
2. *“Ta có thể kiểm thử phần mềm đầy đủ, nghĩa là đã vét cạn mọi hoạt động kiểm thử cần thiết”* → Sai, số trường hợp kiểm tra là quá lớn, không thể vét cạn (`Slide 29`).
3. *“Kiểm thử tự động có thể thay thế kiểm thử viên để đảm bảo phần mềm chất lượng”* → Sai, công cụ tự động chỉ hỗ trợ thực thi lặp lại nhanh hơn, không thể thay thế tư duy phân tích và đánh giá của con người (`Slide 30, 32`).
4. *“Kiểm thử phần mềm là một công việc đơn giản và ai cũng có thể làm được mà không cần đào tạo hay huấn luyện”* → Sai, kiểm thử đòi hỏi kiến thức bài bản về quy trình, kỹ thuật thiết kế test case và lập trình/công cụ (`Slide 30`).
5. *“Kiểm thử chỉ thực hiện khi phần mềm đã hoàn thành hoặc mỗi module của nó đã hoàn thành và thực thi được”* → Sai, kiểm thử diễn ra xuyên suốt mọi hoạt động vòng đời, bao gồm cả kiểm thử tĩnh từ lúc mới có tài liệu yêu cầu và thiết kế (`Slide 13, 14, 30`).

*(Nguồn: `1_Giới thiệu KTPM` — Slide 8, 13–16, 28–30, 32)*

---

## 12. Kỹ thuật kiểm thử luồng dữ liệu (Data Flow Testing) trong kiểm thử hộp trắng

### 12.1. Khái niệm và Bản chất
- Mục tiêu của chương trình là xử lý dữ liệu, và dữ liệu được biểu diễn thông qua **biến**. Do đó, **bản chất của kiểm thử luồng dữ liệu** là kiểm thử **chu trình sống của mỗi biến** trong chương trình, module hoặc hàm.
- Kỹ thuật này xây dựng dựa trên đồ thị luồng điều khiển (CFG), nhưng thay vì chỉ xét đường đi của luồng điều khiển, nó theo dõi các **trạng thái hoạt động của biến** dọc theo từng đường đi nhằm phát hiện các bất thường như: khai báo/nhập dữ liệu dư thừa hoặc không hợp lệ, thiếu khởi tạo trước khi dùng, biến khởi tạo nhưng không bao giờ dùng... *(Nguồn: `3_Kiểm thử hộp trắng` — Slide 36, 37)*

### 12.2. Ba trạng thái của biến
1. **Khởi tạo — Definition (`d`)**: Khi khai báo biến (`int a;`) hoặc gán giá trị mới cho biến (`a = 5;`, `a = b + 1;`).
2. **Sử dụng — Use (`u`)**: Chia làm 2 loại:
   - `Pu` (*Predicate use*): Sử dụng biến trong biểu thức điều kiện rẽ nhánh/lặp (ví dụ: `if (a > 0)` → `a: Pu`).
   - `Cu` (*Computation use*): Sử dụng biến trong phép tính toán hoặc lời gọi hàm (ví dụ: `a = b + 1` → `b: Cu`).
3. **Kết thúc — Kill (`k`)**: Biến bị hủy, giải phóng bộ nhớ hoặc ra khỏi phạm vi sử dụng. *(Nguồn: `3_Kiểm thử hộp trắng` — Slide 37, 38)*

### 12.3. Phân tích 9 cặp trạng thái & các trạng thái độc lập
Xét hai trạng thái liên tiếp của cùng một biến trên một đường đi:
- **5 cặp hợp lệ (`OK`)**:
  - `du`: biến được định nghĩa rồi được sử dụng (chu trình chuẩn).
  - `ud`: biến được dùng rồi được gán giá trị mới.
  - `uu`: biến được dùng nhiều lần liên tiếp.
  - `uk`: biến được dùng xong rồi kết thúc/giải phóng.
  - `kd`: biến đã giải phóng rồi được khởi tạo lại.
- **4 cặp bất thường (`KO`)**:
  - `dd`: biến vừa định nghĩa, chưa kịp dùng đã bị định nghĩa lại → **có khả năng dư thừa** (ví dụ: `int x; x = 5;`).
  - `dk`: biến được định nghĩa rồi bị giải phóng mà không hề dùng → **có khả năng dư thừa**.
  - `ku`: biến đã giải phóng rồi lại bị sử dụng tiếp → **chắc chắn là lỗi**.
  - `kk`: biến đã giải phóng rồi lại giải phóng tiếp → **dư thừa lệnh**.
- **Trạng thái độc lập**:
  - `u` hoặc `k` xuất hiện đầu tiên: sử dụng/hủy biến khi chưa khai báo → **lỗi biên dịch (compile error)**.
  - `d` đứng một mình: biến khai báo nhưng không dùng → **dư thừa**. *(Nguồn: `3_Kiểm thử hộp trắng` — Slide 40, 41)*

### 12.4. Quy trình 4 bước thực hiện
- **B1**: Từ thành phần kiểm thử, xây dựng **đồ thị luồng điều khiển nhị phân** tương ứng.
- **B2**: Trên nền đồ thị luồng điều khiển đó, gán nhãn trạng thái biến (`d`, `Pu`, `Cu`, `k`) để xây dựng **đồ thị luồng dữ liệu**.
- **B3**: Xác định độ phức tạp **`C(Vg)`** của đồ thị.
- **B4**: Với **mỗi biến** trong chương trình:
  - Xây dựng tối đa `C` đường thi hành tuyến tính độc lập trên đồ thị luồng dữ liệu.
  - Với mỗi đường thi hành, kiểm tra các cặp trạng thái liên tiếp để phát hiện bất thường.
  - Với mỗi trạng thái bất thường tìm được → lập báo cáo đánh giá xem có phải `bug` thực sự hay không. *(Nguồn: `3_Kiểm thử hộp trắng` — Slide 42)*

---

## 13. Nêu, so sánh các mô hình phát triển phần mềm: Thác nước, Chữ V, Tăng trưởng, Lặp và Agile

### 13.1. Trình bày từng mô hình phát triển phần mềm

#### 1. Mô hình thác nước (*Waterfall Model*)
- **Đặc điểm cốt lõi**: Là mô hình phát triển phần mềm đầu tiên trong công nghệ phần mềm, quản lý dự án theo quy trình **tuần tự và liên tiếp**. Giai đoạn mới chỉ được bắt đầu khi giai đoạn trước đó đã hoàn thành xong.
- **Vị trí hoạt động kiểm thử**: Hoạt động kiểm thử chỉ bắt đầu **sau khi các hoạt động phát triển (coding) hoàn thành**; Tester chỉ tham gia sau khi Dev lập trình xong.
- **Trường hợp áp dụng**: Dự án nhỏ; yêu cầu ổn định, rõ ràng, dễ hiểu và không thay đổi thường xuyên; môi trường, công cụ, công nghệ ổn định; nguồn lực đã được đào tạo và sẵn sàng.
- **Ưu điểm**: Đơn giản, dễ hiểu và dễ sử dụng; hoạt động tốt và mang lại kết quả tốt cho dự án nhỏ; đơn giản hóa việc theo dõi tiến độ dự án.
- **Nhược điểm**: Thiếu sự linh hoạt; bàn giao sản phẩm cuối cùng muộn vì không có mẫu thử nghiệm trung gian; **phát hiện lỗi muộn** nên chi phí sửa lỗi lớn; rủi ro cao đối với dự án lớn và phức tạp.
*(Nguồn: `2_Quy trình KTPM` — Slide 14–17)*

#### 2. Mô hình chữ V (*V-Model*)
- **Đặc điểm cốt lõi**: Trong kiểm thử phần mềm, được gọi là mô hình **Kiểm định (Verification)** và **Thẩm định (Validation)**. Phát triển và kiểm thử được thực hiện **đồng thời**: không có pha rời rạc tách biệt mới gọi là kiểm thử, mà kiểm thử được bắt đầu ngay từ đầu (lập kế hoạch test song song với phân tích/thiết kế). Các cấp độ kiểm thử gắn kết trực tiếp với từng giai đoạn phát triển tương ứng (`Requirement Analysis ↔ User Acceptance Testing`, `Functional Specification ↔ System Testing`, `High Level Design ↔ Integration Testing`, `Detailed Design ↔ Unit Testing`).
- **Trường hợp áp dụng**: Yêu cầu và tiêu chí chấp nhận được xác định rõ ràng; dự án quy mô vừa và nhỏ; công nghệ và công cụ ít thay đổi.
- **Ưu điểm**: Đơn giản, dễ sử dụng, dễ quản lý; chủ động phát hiện lỗi hoặc thiếu sót ngay từ những bước đầu; tiết kiệm thời gian và có cơ hội thành công cao hơn Waterfall.
- **Nhược điểm**: Ít linh hoạt, còn cứng nhắc; nếu dự án quá đơn giản thì việc thực hiện nhiều công đoạn xác minh sẽ tốn thời gian; giống Waterfall là **sản phẩm chỉ xuất hiện sau khi hoàn thành tất cả các bước**, không có nguyên mẫu ban đầu; chỉ hợp dự án vừa/nhỏ ít đổi yêu cầu.
*(Nguồn: `2_Quy trình KTPM` — Slide 18–21)*

#### 3. Mô hình tăng trưởng (*Incremental Model*)
- **Đặc điểm cốt lõi**: Các yêu cầu được chia thành các **module nhỏ, dễ quản lý** (ví dụ hệ thống bán hàng chia thành 5 module: Module 1 Đăng nhập/đăng ký → Module 2 Quản lý sản phẩm → Module 3 Giỏ hàng & thanh toán → Module 4 Quản lý đơn hàng → Module 5 Báo cáo thống kê). Mỗi module đi qua đầy đủ vòng đời (phân tích, thiết kế, thực thi, kiểm thử...) và được tích hợp dần.
- **Trường hợp áp dụng**: Dự án có yêu cầu đã được mô tả, định nghĩa rõ ràng; khách hàng cần có sản phẩm dùng sớm; cần ưu tiên phát triển tính năng quan trọng trước, tính năng phụ sau.
- **Ưu điểm**: Phát triển nhanh chóng; linh hoạt hơn và ít tốn kém hơn so với mô hình truyền thống (Thác nước, Chữ V) khi thay đổi phạm vi/yêu cầu; dễ dàng hơn trong việc kiểm tra và sửa lỗi theo từng module.
- **Nhược điểm**: Cần lập kế hoạch (*plan*) và thiết kế kiến trúc tổng thể tốt để chia module hợp lý; tổng chi phí thường cao hơn mô hình thác nước.
*(Nguồn: `2_Quy trình KTPM` — Slide 22–26)*

#### 4. Mô hình lặp (*Iterative Model*)
- **Đặc điểm cốt lõi**: Phát triển phần mềm **dần dần thông qua các vòng lặp (*iteration*)**. Mỗi vòng lặp là một chu trình đầy đủ: *lập kế hoạch → xác định yêu cầu → phân tích → thiết kế → cài đặt → kiểm thử → đánh giá*. Kết thúc mỗi lần lặp sẽ tạo ra một phiên bản mới để **review và cải tiến dần dần** đi đến yêu cầu cuối cùng (ví dụ hệ thống bán hàng qua 6 iteration từ giao diện cơ bản đến các tính năng hoàn chỉnh).
- **Trường hợp áp dụng**: Yêu cầu chính đã xác định nhưng một số chức năng/cải tiến có thể phát triển theo thời gian; người dùng tham gia sâu vào dự án; cần xây dựng nhanh nguyên mẫu rồi cải tiến; phù hợp dự án lớn và nhiệm vụ quan trọng.
- **Ưu điểm**: Xây dựng và hoàn thiện sản phẩm theo từng bước; thời gian làm tài liệu ít hơn thời gian thiết kế; một số chức năng chạy được tạo ra sớm trong vòng đời; ít tốn kém khi thay đổi phạm vi/yêu cầu; dễ quản lý rủi ro; tạo điều kiện cho khách hàng đánh giá và phản hồi sớm.
- **Nhược điểm**: Vấn đề thiết kế hoặc kiến trúc có thể phát sinh bất cứ lúc nào → quá trình lặp dễ kéo dài nếu không kiểm soát tốt; yêu cầu quản lý phức tạp hơn; khó xác định chính xác chi phí và thời gian ngay khi bắt đầu dự án.
*(Nguồn: `2_Quy trình KTPM` — Slide 27–32)*

#### 5. Mô hình Agile (Agile-Scrum)
- **Đặc điểm cốt lõi**: Là phương pháp phát triển phần mềm **linh hoạt, lặp và tăng trưởng** nhằm đưa sản phẩm đến tay người dùng nhanh nhất có thể. Trọng tâm của Agile là *"phát triển theo từng giai đoạn nhỏ (iteration/sprint 1–4 tuần), có thể điều chỉnh bất cứ lúc nào theo phản hồi thực tế"*.
- **4 giá trị cốt lõi (Tuyên ngôn Agile)**:
  1. Cá nhân và sự tương tác quan trọng hơn quy trình và công cụ.
  2. Sản phẩm tốt (chạy được) quan trọng hơn tài liệu đầy đủ.
  3. Cộng tác với khách hàng quan trọng hơn đàm phán hợp đồng.
  4. Phản hồi thay đổi quan trọng hơn bám sát kế hoạch.
- **Framework Scrum**: Công việc được Nhóm Scrum thực hiện qua các phân đoạn lặp liên tiếp gọi là **Sprint** (1–4 tuần), với đặc điểm: lặp đi lặp lại, tăng trưởng, phản hồi sớm, chu kỳ ngắn.
- **Ưu điểm**: Một thành viên có thể đảm nhiệm nhiều vai trò (vừa lập trình vừa kiểm thử); phát hiện lỗi sớm; khách hàng sớm thấy được sản phẩm; phù hợp các dự án có yêu cầu thay đổi liên tục hoặc chưa rõ ràng từ đầu.
- **Nhược điểm**: Đòi hỏi đội ngũ nhân sự hiểu biết về Agile và đủ trình độ kỹ năng để vận hành Scrum; vì luôn lắng nghe và tiếp nhận thay đổi từ khách hàng nên dễ bị thiếu thời gian và vượt ngân sách nếu không kiểm soát phạm vi tốt.
*(Nguồn: `2_Quy trình KTPM` — Slide 35–40)*

---

### 13.2. Bảng so sánh tổng hợp 5 mô hình phát triển phần mềm

| Tiêu chí so sánh | Thác nước (Waterfall) | Chữ V (V-Model) | Tăng trưởng (Incremental) | Lặp (Iterative) | Agile (Scrum) |
| --- | --- | --- | --- | --- | --- |
| **Cách tiếp cận** | Tuần tự, tuyến tính từng pha; xong pha trước mới sang pha sau. | Tuần tự đối xứng 2 nhánh (Verification ↔ Validation). | Chia thành các module chức năng độc lập rồi tích hợp dần. | Tạo phiên bản sơ khởi rồi cải tiến dần qua các vòng lặp. | Kết hợp cả lặp và tăng trưởng theo từng Sprint ngắn (1–4 tuần). |
| **Thời điểm kiểm thử** | Cuối cùng, sau khi Dev coding xong hoàn toàn. | Bắt đầu ngay từ đầu (lập kế hoạch test song song pha phân tích/thiết kế). | Kiểm thử liên tục theo từng module (increment). | Kiểm thử liên tục ở cuối mỗi vòng lặp (iteration). | Kiểm thử liên tục trong suốt từng Sprint. |
| **Yêu cầu ban đầu** | Phải rõ ràng, ổn định 100% từ đầu. | Phải rõ ràng và xác định sẵn tiêu chí chấp nhận. | Yêu cầu tổng thể và kiến trúc phải rõ để chia module. | Có thể bắt đầu với yêu cầu chính, phần chi tiết bổ sung dần. | Chấp nhận yêu cầu chưa rõ ràng hoặc thay đổi thường xuyên. |
| **Khả năng thích ứng thay đổi** | Rất kém, khó thay đổi giữa chừng. | Kém, còn cứng nhắc. | Linh hoạt hơn truyền thống; ít sửa phần cũ, chủ yếu thêm module mới. | Linh hoạt; có thể sửa, thay đổi hoặc thiết kế lại phần đã có. | Rất cao, điều chỉnh linh hoạt ở mọi Sprint theo phản hồi. |
| **Bàn giao sản phẩm** | Toàn bộ 1 lần ở cuối dự án. | Toàn bộ 1 lần ở cuối dự án (không có nguyên mẫu đầu). | Giao sớm từng phần chức năng hoàn chỉnh. | Giao sớm phiên bản chạy được để khách hàng đánh giá. | Giao từng phần liên tục sau mỗi Sprint. |
| **Rủi ro & Phát hiện lỗi** | Rủi ro cao, phát hiện lỗi muộn, chi phí sửa lớn. | Phát hiện lỗi sớm hơn Waterfall nhờ xác minh từng bước. | Giảm rủi ro, dễ kiểm tra/sửa lỗi từng module; tổng chi phí cao hơn Waterfall. | Giảm rủi ro nhưng khó chốt chi phí/thời gian đầu dự án; quản lý phức tạp. | Rủi ro thấp, phát hiện lỗi sớm; dễ thiếu thời gian/ngân sách nếu đổi quá nhiều. |
| **Quy mô phù hợp** | Dự án nhỏ, ít biến động. | Dự án vừa và nhỏ, yêu cầu ổn định. | Dự án cần ra mắt sớm tính năng lõi. | Dự án lớn, nhiệm vụ quan trọng, người dùng tham gia sâu. | Dự án linh hoạt, yêu cầu thay đổi nhanh, đội ngũ đủ kỹ năng. |

---

### 13.3. So sánh chuyên sâu theo các cặp trọng tâm trong giáo trình

1. **So sánh Mô hình Lặp (*Iterative*) và Mô hình Tăng trưởng (*Incremental*)** *(Slide 33–34)*:
   - *Giống nhau*: Đều phát triển từng bước, phát hành sớm, hỗ trợ thay đổi yêu cầu và nhận phản hồi thường xuyên từ người dùng, kiểm thử liên tục, cải tiến liên tục, giảm rủi ro, tài liệu linh hoạt (không đòi hỏi hoàn chỉnh từ đầu).
   - *Khác nhau*:
     - **Cách tiếp cận**: Tăng trưởng phát triển từng phần chức năng riêng biệt rồi tích hợp dần; Lặp phát triển phiên bản sơ khởi rồi cải tiến dần qua các vòng lặp.
     - **Cấu trúc & Tính độc lập**: Mỗi *increment* là một tính năng hoàn chỉnh, tương đối độc lập; các *iteration* phụ thuộc và chỉnh sửa trực tiếp phần đã làm trước.
     - **Thay đổi trong quá trình**: Tăng trưởng ít sửa phần trước (chủ yếu thêm mới); Lặp có thể sửa, thay đổi hoặc thiết kế lại phần đã có.
     - **Yêu cầu ban đầu**: Tăng trưởng cần kiến trúc tổng thể rõ để chia phần; Lặp có thể bắt đầu khi yêu cầu chưa hoàn chỉnh.
2. **So sánh Mô hình Agile và Mô hình Thác nước (*Waterfall*)** *(Slide 40)*:
   - *Giao sản phẩm*: Agile giao từng phần, liên tục ↔ Waterfall giao toàn bộ cuối dự án.
   - *Khả năng thay đổi*: Agile điều chỉnh linh hoạt ↔ Waterfall khó thay đổi giữa chừng.
   - *Phản hồi*: Agile nhận sớm, điều chỉnh ngay ↔ Waterfall nhận muộn, khó điều chỉnh.
   - *Rủi ro*: Agile rủi ro thấp, phát hiện lỗi sớm ↔ Waterfall rủi ro cao nếu yêu cầu ban đầu không đúng.

*(Nguồn: `2_Quy trình KTPM` — Slide 14–40)*
