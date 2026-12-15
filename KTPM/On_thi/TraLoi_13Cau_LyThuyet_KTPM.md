# Trả lời 13 câu hỏi lý thuyết Kiểm thử phần mềm

> Tổng hợp ngắn gọn, bám sát slide bài giảng (ThS. Nguyễn Thu Hường).

---

## Câu 1. Khái niệm kiểm thử phần mềm, kiểm định, thẩm định. Đặc điểm của kiểm thử phần mềm

- **Kiểm thử phần mềm (Software Testing):** Là quá trình thực hiện trên một chương trình nhằm **tìm kiếm các lỗi** có thể xảy ra (mục đích là tìm ra lỗi, không phải tìm ra nguyên nhân gây ra lỗi). Tổng thể, kiểm thử phần mềm gồm hai quá trình: **Kiểm định (Verification)** và **Thẩm định (Validation)**.
- **Kiểm định (Verification):** Trả lời câu hỏi *"Are we building the product right?"* — Phần mềm đang xây dựng có tương thích với đặc tả yêu cầu hay không.
- **Thẩm định (Validation):** Trả lời câu hỏi *"Are we building the right product?"* — Phần mềm đang xây dựng có thỏa mãn những gì người dùng yêu cầu hay không.
- **Đặc điểm của kiểm thử phần mềm:**
  1. **Process:** Là một tiến trình, không phải một hành động đơn lẻ.
  2. **All life cycle activities:** Thực hiện trong mọi hoạt động của quy trình phát triển phần mềm và trong từng bước nhỏ của hoạt động đó.
  3. **As a program:** Giống phát triển phần mềm, cần đầy đủ các bước: lập kế hoạch, phân tích, thiết kế, cài đặt, chuẩn bị môi trường và thực thi để ra kết quả cuối cùng.
  4. **Static vs Dynamic:**
     - *Static test (tĩnh):* Thực hiện không cần chạy chương trình (reviewing, inspection...).
     - *Dynamic test (động):* Thực hiện cần chạy chương trình hoặc một phần chương trình (unit test, integration test, system test...).

---

## Câu 2. So sánh giữa kiểm định và thẩm định

| Tiêu chí | Kiểm định (Verification) | Thẩm định (Validation) |
| --- | --- | --- |
| **Câu hỏi cốt lõi** | *Are we building the product right?* | *Are we building the right product?* |
| **Mục tiêu đối chiếu** | Đảm bảo phần mềm tương thích với **đặc tả yêu cầu / thiết kế** | Đảm bảo phần mềm thỏa mãn **nhu cầu thực tế của người dùng** |
| **Vị trí trong mô hình chữ V** | Nhánh trái (từ thu thập yêu cầu, phân tích, thiết kế đến coding) | Nhánh phải (các mức kiểm thử: Unit, Integration, System, Acceptance) |
| **Cách thực hiện chủ yếu** | Đánh giá, kiểm tra tài liệu, thiết kế, mã nguồn (thiên về kiểm thử tĩnh) | Thực thi chương trình với các test case (thiên về kiểm thử động) |

---

## Câu 3. Quy trình kiểm thử phần mềm gồm những bước nào?

Theo slide *Quy trình KTPM*, quy trình kiểm thử phần mềm gồm **4 bước chính**:

1. **Lập kế hoạch kiểm thử (Test Planning):**
   - *Đầu vào:* Yêu cầu/phạm vi, phần cần kiểm thử, ước lượng, chiến lược, loại kiểm thử, môi trường.
   - *Công việc (Test Manager):* Phân tích sản phẩm; xây dựng chiến lược (phạm vi, loại test, rủi ro, nhân sự); xác định mục tiêu, tiêu chí kiểm thử (thực hiện, đình chỉ, kết thúc); hoạch định nguồn lực, môi trường, lịch trình và các sản phẩm bàn giao (deliverables).
   - *Đầu ra:* Tài liệu **Test Plan**.
2. **Phân tích và thiết kế kiểm thử (Test Analysis & Design):**
   - *Đầu vào:* Tài liệu yêu cầu, đặc tả yêu cầu, Test Plan.
   - *Công việc (Test Analyst):* Phác thảo các trường hợp cần test (Test Design), xây dựng **Test Scenarios → Test Cases → Test Data / Test Scripts** bao phủ mọi yêu cầu.
   - *Đầu ra:* Test Cases/Test Scripts, Test Procedures, Test Scenarios, Test Data.
3. **Thực thi kiểm thử (Test Execution):**
   - *Đầu vào:* Test Cases/Test Scripts, Test Procedures, Test Scenarios, Test Data.
   - *Công việc (Tester):* Chạy kiểm thử (thủ công hoặc tự động), ghi nhận trạng thái (Open → In Progress → Passed/Failed → Verified Passed/Verified Failed hoặc Reopened/Rejected), log lỗi và kiểm thử lại (re-test) sau khi sửa.
   - *Đầu ra:* **Test Results** (kết quả kiểm thử), danh sách lỗi.
4. **Đánh giá và báo cáo kiểm thử (Test Report & Evaluation):**
   - *Đầu vào:* Test Results.
   - *Công việc (Tester / Test Manager):* Tổng hợp kết quả, đối chiếu tiêu chí kết thúc và đánh giá chất lượng.
   - *Đầu ra:* **Final Test Reports** (Báo cáo kiểm thử).

*(Lưu ý: Nếu trình bày theo vòng đời kiểm thử STLC ở slide Tổng quan KTPM gồm 5 bước: Test Planning → Test Analysis and Design → Test Implementation and Execution → Evaluating Exit Criteria and Reporting → Test Closure Activities).*

---

## Câu 4. So sánh kiểm thử hộp đen và kiểm thử hộp trắng

| Tiêu chí | Kiểm thử hộp đen (Black-box) | Kiểm thử hộp trắng (White-box) |
| --- | --- | --- |
| **Cơ sở kiểm thử** | Dựa trên **đặc tả yêu cầu** (input/output), không quan tâm cấu trúc, thuật toán bên trong | Dựa trên **cấu trúc dữ liệu và thuật toán** cài đặt bên trong mã nguồn |
| **Mục tiêu (theo slide)** | Xác định hoạt động phần mềm có đáp ứng đặc tả hay không; kiểm thử cả chức năng và phi chức năng (hiệu năng, tính mở...) | Xác định hoạt động phần mềm thông qua việc cài đặt; tìm lỗi và vấn đề trong mã lệnh |
| **Yêu cầu người kiểm thử** | Không cần có kiến thức về lập trình | Phải có kiến thức về ngôn ngữ lập trình và cấu trúc bên trong |
| **Mức kiểm thử áp dụng** | Integration Test, System Test, đặc biệt là **Acceptance Test** | Chủ yếu **Unit Test**, **Regression Test** (có thể áp dụng cho Integration, System Test) |
| **Thời điểm thực hiện** | Khi đã có chức năng/giao diện hoặc hệ thống tích hợp | Bắt đầu sớm hơn, ngay cả khi chưa xây dựng giao diện người dùng |
| **Kỹ thuật tiêu biểu** | Phân lớp tương đương, phân tích giá trị biên, bảng quyết định, bảng chuyển trạng thái, lược đồ nhân quả... | Kiểm thử luồng điều khiển (Control Flow), kiểm thử luồng dữ liệu (Data Flow) |
| **Hạn chế chính** | Không phát hiện được các lỗi logic ẩn bên trong mã nguồn | Tốn thời gian với hệ thống lớn, đòi hỏi tay nghề cao, công cụ chưa sẵn có cho mọi nền tảng |

---

## Câu 5. Nêu một số mức kiểm thử phần mềm

Theo sơ đồ các mức kiểm thử trong slide, gồm **5 mức**:

1. **Unit Testing (Kiểm thử đơn vị):** Kiểm thử từng thành phần/hàm/module nhỏ lẻ (thường dùng kiểm thử hộp trắng).
2. **Regression Testing (Kiểm thử hồi quy):** Kiểm thử lại sau khi sửa lỗi hoặc thay đổi chức năng để đảm bảo không làm hỏng các phần đang chạy đúng.
3. **Integration Testing (Kiểm thử tích hợp):** Kiểm thử sự kết hợp và giao tiếp giữa các module/thành phần với nhau.
4. **System Testing (Kiểm thử hệ thống):** Kiểm thử toàn bộ hệ thống hoàn chỉnh theo đặc tả yêu cầu (cả chức năng và phi chức năng).
5. **Acceptance Testing (Kiểm thử chấp nhận):** Kiểm thử để xác nhận phần mềm đáp ứng nhu cầu người dùng/khách hàng trước khi bàn giao (thường dùng kiểm thử hộp đen).

---

## Câu 6. Ví dụ về lỗi phần mềm và ảnh hưởng đối với người dùng cũng như nhà sản xuất

- **Ví dụ (Lỗi Intel Pentium Floating Point Division Bug, 1994):**
  - Bộ xử lý gặp lỗi chia số thực dấu phẩy động: `(4195835 / 3145727) * 3145727 - 4195835` cho kết quả sai (khác `0`).
  - Khi kiểm thử Intel đã phát hiện nhưng coi đây không phải là lỗi. Ngày 30/10/1994, Thomas R. Nicely phát hiện và công bố lên Internet khiến khách hàng không chấp nhận → Intel phải thu hồi sản phẩm và mất **400.000.000 USD** khắc phục hậu quả.
- **Ảnh hưởng của phần mềm bị lỗi:**
  - *Đối với người dùng:* Bỏ tiền mua sản phẩm nhưng không sử dụng được hoặc nhận kết quả sai, gây thiệt hại và **không hài lòng**.
  - *Đối với nhà sản xuất:*
    - **Chi phí khắc phục lỗi rất lớn** (lớn hơn nhiều so với chi phí kiểm thử ban đầu).
    - **Suy giảm uy tín, thương hiệu** công ty với các sản phẩm kém chất lượng (thậm chí mất thị trường như trường hợp *Disney's Lion King 1994–1995* khiến Disney từ bỏ thị trường phần mềm).

---

## Câu 7. Nêu sự khác biệt giữa hai quá trình: kiểm định và thẩm định trong quy trình kiểm thử phần mềm

Trong quy trình kiểm thử (đặc biệt thể hiện rõ qua mô hình chữ V), kiểm định và thẩm định khác nhau ở:

1. **Bản chất câu hỏi kiểm tra:**
   - *Kiểm định:* Làm đúng quy cách/đặc tả chưa? (*Building the product right?*).
   - *Thẩm định:* Làm đúng cái người dùng cần chưa? (*Building the right product?*).
2. **Thời điểm và đối tượng trong quy trình:**
   - *Kiểm định* diễn ra ở **nhánh phát triển (bên trái chữ V)**: kiểm tra tính đúng đắn và nhất quán của tài liệu yêu cầu, phân tích hệ thống, thiết kế tổng thể, thiết kế module, mã nguồn so với đặc tả trước đó.
   - *Thẩm định* diễn ra ở **nhánh kiểm thử (bên phải chữ V)**: thực thi các mức Unit Test, Integration Test, System Test, Acceptance Test đối chiếu theo từng Test Plan tương ứng để xác nhận sản phẩm thực tế đáp ứng yêu cầu người dùng.
3. **Phương pháp thực hiện:**
   - *Kiểm định* chủ yếu không cần chạy chương trình (rà soát, kiểm tra chéo tài liệu, thiết kế).
   - *Thẩm định* yêu cầu thực thi phần mềm trên môi trường kiểm thử để đánh giá kết quả đầu ra thực tế.

---

## Câu 8. Quan niệm “Kiểm thử phần mềm là quy trình chứng minh phần mềm không có lỗi” đúng hay sai? Lý do?

- **Kết luận:** Quan niệm này là **SAI**.
- **Lý do:**
  1. **Mục đích của kiểm thử là tìm lỗi**, không phải chứng minh phần mềm hoàn toàn không có lỗi. Việc chạy test không phát hiện lỗi chỉ tăng mức độ tin cậy, không đồng nghĩa phần mềm hết lỗi.
  2. **Không thể kiểm thử vét cạn (đầy đủ 100%):** Số lượng tổ hợp dữ liệu đầu vào và đường chạy quá lớn, trong khi tài nguyên và thời gian luôn hữu hạn.
  3. **Các yếu tố bất định trong thực tế:** Không thể chắc chắn 100% đặc tả yêu cầu đúng hoàn toàn, công cụ kiểm thử không có lỗi hay kiểm thử viên đã hiểu hết mọi khía cạnh của sản phẩm.

---

## Câu 9. Phân biệt các khái niệm “Error”, “Fault” và “Failure” trong kiểm thử phần mềm

- **Error (Lỗi):** Sai sót do **con người** mắc phải trong quá trình phát triển phần mềm (hiểu sai yêu cầu, thiết kế sai, lập trình sai — lập trình viên phạm lỗi thường gọi là *bug*). Error có thể lan truyền qua các bước và là **nguyên nhân dẫn đến Fault**.
- **Fault (Sai):** Là **kết quả của Error** được thể hiện (tồn tại) bên trong chương trình/mã nguồn. Fault có thể tiềm ẩn và khó bị phát hiện nếu chưa chạy qua đoạn mã chứa nó.
- **Failure (Thất bại):** Xảy ra **khi một Fault được thực thi** trong chương trình (đặc biệt khi phần mềm đã phát hành cho người dùng), làm chương trình cho kết quả sai hoặc dừng hoạt động.

> **Tóm tắt chuỗi nhân quả:** `Error` (con người làm sai) → `Fault` (cái sai nằm trong code) → `Failure` (hệ thống thất bại khi chạy vào Fault). Trong thực tế thường gọi chung là *bug* (tester) hay *defect* (dev), phân loại mức độ: *high, normal, low*.

---

## Câu 10. Trình bày khái niệm về mục đích của một kiểm thử viên trong kiểm thử phần mềm

- **Mục đích của kiểm thử viên:** Tìm ra các lỗi của phần mềm, tìm thấy chúng **sớm nhất có thể** và **chắc chắn rằng chúng sẽ được sửa** (*"The goal of a software tester is to find bugs, find them as early as possible, and make sure they get fixed"*).
- Để đạt mục đích đó, kiểm thử viên cần có các tố chất: có tính khám phá (thám hiểm), nghiêm khắc, sáng tạo, cầu toàn, óc phán đoán tốt, khéo léo ngoại giao và biết thuyết phục.

---

## Câu 11. Tại sao phải kiểm thử phần mềm? Các quan niệm không đúng trong kiểm thử phần mềm

### 1. Tại sao phải kiểm thử phần mềm?
- **Nguyên nhân gốc rễ:** Phần mềm do con người tạo ra và con người luôn có khả năng mắc lỗi.
- **Về mặt thực tiễn:**
  - Phát hiện lỗi sớm nhất có thể ngay từ các bước đầu phát triển.
  - Đảm bảo chất lượng sản phẩm đến tay khách hàng, tạo độ tin cậy và sự hài lòng (giữ uy tín thương hiệu).
  - Giảm chi phí bảo trì, bảo hành cho nhà phát triển.
  - Chi phí khắc phục lỗi sau khi phát hành lớn hơn rất nhiều so với chi phí xây dựng và kiểm thử.

### 2. Các quan niệm không đúng trong kiểm thử phần mềm
1. Kiểm thử phần mềm là quy trình chứng minh phần mềm không có lỗi.
2. Có thể kiểm thử phần mềm đầy đủ (vét cạn mọi trường hợp cần kiểm tra).
3. Kiểm thử tự động có thể thay thế kiểm thử viên để đảm bảo phần mềm chất lượng.
4. Kiểm thử phần mềm là công việc đơn giản, ai cũng làm được mà không cần đào tạo, huấn luyện.
5. Kiểm thử chỉ thực hiện khi phần mềm (hoặc từng module) đã hoàn thành và thực thi được.

---

## Câu 12. Kỹ thuật kiểm thử luồng dữ liệu trong kiểm thử hộp trắng

- **Khái niệm & Bản chất:**
  - Dữ liệu trong chương trình được biểu diễn qua biến. Kiểm thử luồng dữ liệu (Data Flow Testing) là kỹ thuật **kiểm thử chu trình sống của mỗi biến** dựa trên đồ thị luồng điều khiển (thay vì xét luồng lệnh thì xét trạng thái của biến).
  - Mục tiêu: phát hiện việc dùng biến không hợp lý (khai báo/nhập dư thừa, thiếu khởi tạo trước khi dùng, định nghĩa nhưng không dùng...).
- **3 trạng thái của biến:**
  1. **Khởi tạo (Definition – `d`):** Khai báo hoặc gán giá trị mới cho biến (VD: `int a;`, `a = 5;`).
  2. **Sử dụng (Use – `u`):** Dùng trong biểu thức điều kiện (`Pu`, VD: `if (a > 0)`) hoặc trong phép tính, lời gọi hàm (`Cu`, VD: `a = b + 1`).
  3. **Kết thúc (Kill – `k`):** Biến bị giải phóng, hủy hoặc hết phạm vi tồn tại.
- **Phân tích cặp trạng thái (9 cặp) & trạng thái độc lập:**
  - **Hợp lệ (OK):** `du`, `ud`, `uu`, `uk`, `kd`.
  - **Bất thường / Lỗi (KO):**
    - `ku` (giải phóng rồi dùng lại): **chắc chắn là lỗi**.
    - `dd` (định nghĩa rồi định nghĩa lại chưa kịp dùng), `dk` (định nghĩa rồi hủy ngay), `kk` (giải phóng 2 lần): **dư thừa / bất thường**.
    - Trạng thái độc lập: `u`, `k` (dùng/hủy biến chưa khai báo → lỗi biên dịch); `d` (khai báo không dùng → dư thừa).
- **Quy trình thực hiện (4 bước):**
  - **B1:** Xây dựng đồ thị luồng điều khiển nhị phân từ mã nguồn.
  - **B2:** Xây dựng đồ thị luồng dữ liệu trên đồ thị luồng điều khiển.
  - **B3:** Tính độ phức tạp $C(V_g)$ của đồ thị.
  - **B4:** Với mỗi biến: tìm tối đa $C$ đường thi hành tuyến tính độc lập → xác định các bất thường trạng thái biến trên từng đường → lập báo cáo đánh giá lỗi.

---

## Câu 13. Nêu và so sánh các mô hình phát triển phần mềm: Thác nước, Chữ V, Tăng trưởng, Lặp và Agile

### 1. Tóm tắt các mô hình
- **Mô hình thác nước (Waterfall):** Phát triển tuần tự, liên tiếp; giai đoạn sau chỉ bắt đầu khi giai đoạn trước hoàn tất. Kiểm thử chỉ thực hiện sau khi lập trình xong. Đơn giản, dễ theo dõi nhưng thiếu linh hoạt, phát hiện lỗi muộn, chi phí sửa lớn. Hợp dự án nhỏ, yêu cầu rõ ràng và ổn định.
- **Mô hình chữ V (V-model):** Gắn hoạt động phát triển (nhánh trái – *Verification*) song song với các cấp độ kiểm thử tương ứng (nhánh phải – *Validation*). Kiểm thử bắt đầu ngay từ đầu nên phát hiện lỗi sớm hơn Waterfall, dễ quản lý; nhưng vẫn cứng nhắc, không có nguyên mẫu sớm. Hợp dự án vừa và nhỏ, ít thay đổi yêu cầu.
- **Mô hình tăng trưởng (Incremental):** Chia yêu cầu thành các module chức năng nhỏ, mỗi module đi qua vòng đời phát triển và tích hợp dần. Có sản phẩm sớm, linh hoạt hơn Waterfall/Chữ V, dễ test và sửa lỗi; nhưng cần kiến trúc/kế hoạch tổng thể tốt, tổng chi phí cao hơn Waterfall. Hợp dự án đã rõ yêu cầu nhưng cần ra mắt sớm hoặc ưu tiên tính năng quan trọng trước.
- **Mô hình lặp (Iterative):** Xây dựng phiên bản sơ khởi rồi cải tiến, mở rộng dần qua nhiều vòng lặp (mỗi vòng là một chu trình đầy đủ từ lập kế hoạch đến kiểm thử, đánh giá). Thu nhận phản hồi sớm, dễ quản lý rủi ro, ít tốn kém khi thay đổi phạm vi; nhưng khó ước lượng thời gian/chi phí ban đầu, quản lý phức tạp, dễ kéo dài vòng lặp. Hợp dự án lớn, yêu cầu chính đã rõ nhưng chi tiết cải tiến dần.
- **Mô hình Agile (Agile-Scrum):** Phương pháp linh hoạt, kết hợp **lặp và tăng trưởng** theo các chu kỳ ngắn (*Sprint* 1–4 tuần), tập trung vào con người, sản phẩm chạy được, cộng tác khách hàng và phản hồi thay đổi (4 giá trị cốt lõi). Phát hiện lỗi sớm, giao sản phẩm liên tục; nhưng đòi hỏi đội ngũ nắm vững Agile/Scrum và dễ thiếu thời gian/ngân sách nếu khách hàng thay đổi quá nhiều.

### 2. Bảng so sánh 5 mô hình

| Tiêu chí | Thác nước (Waterfall) | Chữ V (V-model) | Tăng trưởng (Incremental) | Lặp (Iterative) | Agile (Scrum) |
| --- | --- | --- | --- | --- | --- |
| **Cách tiếp cận** | Tuần tự một chiều qua các pha | Tuần tự gắn pha phát triển với pha kiểm thử | Phát triển từng phần chức năng độc lập rồi tích hợp dần | Phát triển bản sơ khởi rồi cải tiến dần qua các vòng lặp | Lặp + tăng trưởng theo từng Sprint ngắn (1–4 tuần) |
| **Thời điểm kiểm thử** | Cuối quy trình (sau khi code xong) | Bắt đầu từ đầu (lập test plan theo từng pha) | Liên tục theo từng module (increment) | Liên tục cuối mỗi vòng lặp (iteration) | Liên tục trong mỗi Sprint, vai trò linh hoạt |
| **Bàn giao sản phẩm** | Toàn bộ vào cuối dự án (muộn) | Toàn bộ vào cuối dự án (muộn) | Từng phần chức năng sớm | Từng phiên bản cải tiến sớm | Từng phần, liên tục sau mỗi Sprint |
| **Thích ứng thay đổi** | Kém, rất khó sửa giữa chừng | Thấp, còn cứng nhắc | Khá tốt, ít ảnh hưởng phần đã làm | Tốt, cho phép sửa/thiết kế lại phần trước | Rất cao, điều chỉnh linh hoạt theo phản hồi |
| **Rủi ro & phát hiện lỗi** | Rủi ro cao, phát hiện lỗi muộn | Phát hiện lỗi sớm hơn Waterfall | Giảm rủi ro, dễ kiểm tra và sửa lỗi | Rủi ro thấp, khách hàng phản hồi sớm | Rủi ro thấp, phát hiện lỗi sớm |
| **Phạm vi áp dụng** | Dự án nhỏ, yêu cầu rõ, ổn định | Dự án vừa/nhỏ, tiêu chí chấp nhận rõ | Dự án rõ kiến trúc, cần sản phẩm sớm | Dự án lớn, yêu cầu hoàn thiện dần | Dự án có yêu cầu thay đổi hoặc chưa rõ từ đầu |
