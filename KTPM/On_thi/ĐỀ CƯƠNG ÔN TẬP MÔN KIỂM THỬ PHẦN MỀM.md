# ĐỀ CƯƠNG ÔN TẬP MÔN KIỂM THỬ PHẦN MỀM

Tài liệu tổng hợp lý thuyết trọng tâm và bài tập mẫu có lời giải chi tiết, dùng để ôn tập.

## I. Lý thuyết

**1. Khái niệm kiểm thử phần mềm, kiểm định, thẩm định. Đặc điểm của kiểm thử phần mềm**

- *Kiểm thử phần mềm (Testing):* quá trình thực thi chương trình với dữ liệu đầu vào xác định nhằm phát hiện lỗi (fault/defect), đồng thời đánh giá chất lượng sản phẩm.
- *Kiểm định (Verification):* trả lời câu hỏi "Chúng ta có đang xây dựng đúng sản phẩm (theo đặc tả) hay không?" — thường thực hiện bằng các kỹ thuật tĩnh (review, inspection, walkthrough), không cần chạy chương trình.
- *Thẩm định (Validation):* trả lời câu hỏi "Sản phẩm xây dựng có đúng là cái người dùng/khách hàng cần hay không?" — thực hiện bằng kỹ thuật động, chạy chương trình thực tế (testing).
- *Đặc điểm của kiểm thử phần mềm:*
  - Chỉ có thể chứng minh sự hiện diện của lỗi, không thể chứng minh phần mềm không có lỗi (exhaustive testing là bất khả thi).
  - Kiểm thử càng sớm càng tốt (tiết kiệm chi phí sửa lỗi).
  - Lỗi thường tập trung (nguyên lý Pareto 80/20): phần lớn lỗi nằm ở một số ít module.
  - Kiểm thử phụ thuộc ngữ cảnh (context-dependent): chiến lược kiểm thử web khác với phần mềm nhúng, hàng không...
  - "Nghịch lý thuốc trừ sâu" (pesticide paradox): dùng mãi một bộ test case sẽ không còn phát hiện lỗi mới, cần cập nhật test case thường xuyên.

**2. So sánh kiểm định (Verification) và thẩm định (Validation)**

| Tiêu chí | Kiểm định (Verification) | Thẩm định (Validation) |
| --- | --- | --- |
| Câu hỏi trả lời | Xây dựng đúng sản phẩm chưa? | Xây dựng đúng cái cần chưa? |
| Đối tượng kiểm tra | Tài liệu, thiết kế, mã nguồn | Sản phẩm/hệ thống đang chạy |
| Kỹ thuật | Tĩnh: review, inspection, walkthrough, static analysis | Động: chạy chương trình, thực thi test case |
| Thời điểm | Trong suốt vòng đời, trước khi có bản chạy | Sau khi có bản build/sản phẩm thực thi |
| Mục tiêu | Phù hợp đặc tả | Phù hợp nhu cầu người dùng |

**3. Quy trình kiểm thử phần mềm**

1. Lập kế hoạch và kiểm soát kiểm thử (Test Planning & Control)
2. Phân tích và thiết kế kiểm thử (Test Analysis & Design) — xác định test case, test data
3. Hiện thực hóa và thực hiện kiểm thử (Test Implementation & Execution)
4. Đánh giá tiêu chí kết thúc và báo cáo (Evaluating Exit Criteria & Reporting)
5. Hoạt động hoàn tất kiểm thử (Test Closure Activities)

**4. So sánh kiểm thử hộp đen và kiểm thử hộp trắng**

| Tiêu chí | Hộp đen (Black-box) | Hộp trắng (White-box) |
| --- | --- | --- |
| Dựa trên | Đặc tả chức năng, yêu cầu | Cấu trúc mã nguồn, luồng điều khiển |
| Người thực hiện | Tester không cần biết code | Dev/tester biết lập trình |
| Mức áp dụng | System test, Acceptance test | Unit test, Integration test |
| Kỹ thuật tiêu biểu | Phân lớp tương đương, BVA, bảng quyết định, state transition, cause-effect | Phủ câu lệnh, phủ nhánh, phủ điều kiện, đường đi cơ bản (basis path), data-flow testing |
| Ưu điểm | Phát hiện lỗi thiếu chức năng, sai yêu cầu | Phát hiện lỗi logic ẩn trong code |
| Hạn chế | Không phát hiện code thừa, logic sai không ảnh hưởng input/output quan sát được | Không phát hiện thiếu chức năng so với yêu cầu |

**5. Các mức kiểm thử phần mềm**

- *Unit test:* kiểm thử từng đơn vị nhỏ nhất (hàm, phương thức, class) độc lập.
- *Integration test:* kiểm thử khi ghép nối các module/unit lại với nhau.
- *System test:* kiểm thử toàn bộ hệ thống đã tích hợp hoàn chỉnh, so với yêu cầu hệ thống.
- *Acceptance test:* kiểm thử nghiệm thu, thường do khách hàng/người dùng thực hiện để quyết định chấp nhận sản phẩm.

**6. Ví dụ về lỗi phần mềm và ảnh hưởng**

Ví dụ: lỗi tính toán số học trong bộ xử lý Intel Pentium (lỗi chia dấu phẩy động FDIV, 1994) khiến một số phép chia cho ra kết quả sai ở chữ số thập phân thứ 9-10.

- *Ảnh hưởng với người dùng:* các phép toán tài chính, khoa học bị sai lệch kết quả, mất niềm tin vào sản phẩm.
- *Ảnh hưởng với nhà sản xuất:* Intel phải thu hồi/đổi hàng triệu chip, thiệt hại tài chính ước tính hàng trăm triệu USD và ảnh hưởng uy tín thương hiệu. Đây là minh chứng cho tầm quan trọng của kiểm thử kỹ lưỡng trước khi phát hành sản phẩm ra thị trường.

**7. Sự khác biệt giữa kiểm định và thẩm định trong quy trình kiểm thử**

Xem bảng so sánh ở câu 2. Tóm tắt: kiểm định diễn ra *trước*, mang tính phòng ngừa, dựa trên tài liệu; thẩm định diễn ra *sau*, mang tính phát hiện, dựa trên việc thực thi sản phẩm thật.

**8. Nhận định: "Kiểm thử phần mềm là quy trình chứng minh phần mềm không có lỗi" — Đúng hay Sai?**

*Sai.* Kiểm thử chỉ có thể chứng minh **sự tồn tại** của lỗi (khi test case fail), chứ không thể chứng minh phần mềm **không có lỗi** vì:

- Không thể kiểm thử vét cạn (exhaustive testing) mọi tổ hợp input có thể xảy ra trong thời gian/ngân sách hữu hạn.
- Việc test case pass chỉ có nghĩa là chưa tìm thấy lỗi với các điều kiện đã thử, không đảm bảo không còn lỗi khác.
- Mục tiêu thực sự của kiểm thử là giảm thiểu rủi ro và tăng mức độ tin cậy vào chất lượng phần mềm, chứ không phải khẳng định phần mềm hoàn hảo.

**9. Phân biệt Error, Fault và Failure**

- *Error (Sai lầm):* hành động sai của con người (lập trình viên) dẫn đến tạo ra mã nguồn không đúng — xảy ra ở giai đoạn con người thao tác.
- *Fault/Defect (Lỗi tiềm ẩn):* kết quả cụ thể của error nằm trong mã nguồn/tài liệu (ví dụ: sai điều kiện if, sai công thức) — tồn tại tĩnh trong sản phẩm, chưa chắc đã bộc lộ ra ngoài.
- *Failure (Sự cố/thất bại):* biểu hiện ra bên ngoài khi fault được kích hoạt trong quá trình thực thi, khiến hệ thống hoạt động sai so với mong đợi.

Mối quan hệ: Error (con người) → Fault (nằm trong code) → Failure (biểu hiện khi chạy và bị kích hoạt).

**10. Mục đích của kiểm thử viên (Tester)**

Mục đích chính của tester là **tìm ra càng nhiều lỗi càng tốt, càng sớm càng tốt, với chi phí thấp nhất**, nhằm cung cấp thông tin khách quan về chất lượng sản phẩm cho các bên liên quan để ra quyết định (phát hành hay chưa), chứ không phải để chứng minh phần mềm hoàn hảo hay để "chứng minh code của lập trình viên là đúng".

**11. Tại sao phải kiểm thử phần mềm? Các quan niệm sai lầm phổ biến**

*Lý do cần kiểm thử:* phát hiện lỗi trước khi đến tay người dùng, giảm chi phí sửa lỗi (lỗi phát hiện càng muộn chi phí sửa càng cao), tăng độ tin cậy, đáp ứng yêu cầu hợp đồng/pháp lý, đảm bảo an toàn (đặc biệt hệ thống y tế, hàng không, tài chính).

*Một số quan niệm sai lầm (myths) thường gặp:*

- "Kiểm thử chỉ là chạy thử chương trình xem có chạy được không" — thực chất kiểm thử bao gồm cả hoạt động tĩnh (review) và có phương pháp, kỹ thuật bài bản.
- "Kiểm thử là công việc dễ, ai cũng làm được, không cần kỹ năng chuyên môn" — thực tế cần hiểu kỹ thuật thiết kế test case, tư duy phân tích.
- "Mục tiêu kiểm thử là chứng minh phần mềm không có lỗi" (đã phản biện ở câu 8).
- "Lập trình viên có thể tự kiểm thử tốt code của chính mình" — thường bị thiên kiến chủ quan, nên cần người kiểm thử độc lập.
- "Kiểm thử chỉ cần thực hiện ở giai đoạn cuối, trước khi release" — kiểm thử nên bắt đầu càng sớm càng tốt (ngay từ giai đoạn yêu cầu, thiết kế).
- "Tự động hóa kiểm thử có thể thay thế hoàn toàn kiểm thử thủ công" — tự động hóa chỉ hỗ trợ, không thay thế hoàn toàn tư duy kiểm thử của con người.

**12. Kỹ thuật kiểm thử luồng dữ liệu (Data Flow Testing) trong kiểm thử hộp trắng**

Data flow testing là kỹ thuật kiểm thử hộp trắng tập trung vào **mối quan hệ giữa nơi một biến được định nghĩa/gán giá trị (definition - def) và nơi biến đó được sử dụng (use)**.

- *def:* vị trí biến được gán giá trị (ví dụ `x = 5;`).
- *use:* vị trí biến được đọc giá trị, chia thành hai loại:
  - *c-use (computational use):* dùng trong biểu thức tính toán hoặc tham số đầu ra.
  - *p-use (predicate use):* dùng trong biểu thức điều kiện (if, while...).
- *du-path (definition-use path):* đường đi từ một def đến một use của cùng biến đó mà không có def khác của biến chen vào giữa (def tiếp theo "giết" def trước — gọi là *kill*).

Mục tiêu: chọn các đường thi hành sao cho mỗi cặp (def, use) đều được thực thi ít nhất một lần, theo các tiêu chí phủ như: *all-defs* (mỗi def phải tới được ít nhất một use), *all-c-uses*, *all-p-uses*, *all-uses* (mỗi def tới mọi use có thể), *all-du-paths* (mọi đường def-use, kể cả nhiều đường khác nhau tới cùng một use). Kỹ thuật này hữu ích để phát hiện lỗi liên quan tới biến chưa được khởi tạo, biến được gán nhưng không bao giờ dùng, hoặc bị ghi đè trước khi dùng.

**13. So sánh các mô hình phát triển phần mềm**

| Mô hình | Đặc điểm chính | Ưu điểm | Nhược điểm |
| --- | --- | --- | --- |
| Thác nước (Waterfall) | Các pha tuần tự (yêu cầu→thiết kế→code→test→bảo trì), pha sau chỉ bắt đầu khi pha trước hoàn tất | Dễ quản lý, tài liệu rõ ràng | Khó thay đổi yêu cầu giữa chừng, phát hiện lỗi muộn |
| Chữ V (V-model) | Mỗi pha phát triển tương ứng với một pha kiểm thử song song (test được thiết kế sớm) | Kiểm thử gắn chặt với phát triển, phát hiện lỗi sớm hơn Waterfall | Vẫn cứng nhắc, khó đáp ứng thay đổi yêu cầu |
| Tăng trưởng (Incremental) | Chia sản phẩm thành nhiều phần nhỏ, phát triển và giao từng phần tăng dần | Giao hàng từng phần sớm, dễ quản lý rủi ro | Cần kiến trúc tổng thể tốt ngay từ đầu |
| Lặp (Iterative) | Phát triển qua nhiều chu kỳ (vòng lặp), mỗi vòng cải tiến dần sản phẩm | Phản hồi sớm, cải thiện liên tục | Có thể kéo dài nếu không kiểm soát phạm vi |
| Agile (Scrum, XP...) | Phát triển lặp + tăng trưởng theo chu kỳ ngắn (sprint), ưu tiên phản hồi khách hàng, thích nghi thay đổi | Linh hoạt cao, thích ứng thay đổi yêu cầu nhanh | Khó ước lượng chính xác từ đầu, cần đội ngũ kỷ luật, giao tiếp tốt |

---

## II. Bài tập kiểm thử hộp trắng

**Yêu cầu chung:** cho một hàm mã nguồn → (1) vẽ đồ thị luồng điều khiển (CFG), (2) tính độ phức tạp chu trình (Cyclomatic Complexity), (3) tìm các đường thi hành độc lập tuyến tính, (4) xây dựng bảng test case.

### Bài tập mẫu: Hàm phân loại tam giác

```java
public int classify(int a, int b, int c) {
    int result = 0;
    if (a == b) {                 // B
        result = result + 1;
    }
    if (b == c) {                 // D
        result = result + 1;
    }
    if (a == c) {                 // F
        result = result + 1;
    }
    if (result == 0) {            // H
        return 0;                 // Scalene (ba cạnh khác nhau)
    } else if (result == 3) {     // J
        return 1;                 // Equilateral (đều)
    } else {
        return 2;                 // Isosceles (cân)
    }
}
```

**Bước 1 — Đồ thị luồng điều khiển (CFG)**

Gán nhãn các node:

- A: `result = 0;`
- B: điều kiện `a == b`
- C: `result = result + 1;` (nhánh true của B)
- D: điều kiện `b == c`
- E: `result = result + 1;` (nhánh true của D)
- F: điều kiện `a == c`
- G: `result = result + 1;` (nhánh true của F)
- H: điều kiện `result == 0`
- I: `return 0;` (nhánh true của H)
- J: điều kiện `result == 3`
- K: `return 1;` (nhánh true của J)
- L: `return 2;` (nhánh false của J)
- Exit: điểm kết thúc hàm

Danh sách các cạnh (edges):

`A→B, B→C(true), B→D(false), C→D, D→E(true), D→F(false), E→F, F→G(true), F→H(false), G→H, H→I(true), H→J(false), I→Exit, J→K(true), J→L(false), K→Exit, L→Exit`

Số đỉnh N = 13 (A,B,C,D,E,F,G,H,I,J,K,L,Exit); số cạnh E = 17.

**Bước 2 — Tính độ phức tạp chu trình (Cyclomatic Complexity)**

Công thức: `V(G) = E − N + 2 = 17 − 13 + 2 = 6`

Kiểm tra chéo bằng số node quyết định (decision node): có 5 node điều kiện (B, D, F, H, J) → `V(G) = số quyết định + 1 = 5 + 1 = 6`. Hai cách tính khớp nhau → V(G) = **6**.

**Bước 3 — Tìm các đường thi hành độc lập tuyến tính**

Về mặt cấu trúc đồ thị, cần 6 đường độc lập tuyến tính. Tuy nhiên, do tính chất **bắc cầu của phép so sánh bằng** (nếu a=b và b=c thì chắc chắn a=c), ba điều kiện B, D, F **không độc lập về mặt dữ liệu** với nhau — không thể có đúng 2 trong 3 điều kiện cùng đúng. Vì vậy một trong 6 đường cơ sở theo lý thuyết đồ thị là **đường không khả thi (infeasible path)**. Đây là một ví dụ kinh điển cho thấy độ phức tạp cấu trúc (structural complexity) có thể vượt số đường thực thi khả thi trên thực tế — điểm cần lưu ý khi làm bài tập loại này.

Danh sách 5 đường khả thi (tổ hợp giá trị đúng/sai của B, D, F):

| # | Tổ hợp (B,D,F) | Đường đi qua các node | Kết quả |
| --- | --- | --- | --- |
| P1 | (F,F,F) | A-B-D-F-H-I-Exit | result=0 → Scalene |
| P2 | (T,F,F) | A-B-C-D-F-H-J-L-Exit | result=1 → Isosceles |
| P3 | (F,T,F) | A-B-D-E-F-H-J-L-Exit | result=1 → Isosceles |
| P4 | (F,F,T) | A-B-D-F-G-H-J-L-Exit | result=1 → Isosceles |
| P5 | (T,T,T) | A-B-C-D-E-F-G-H-J-K-Exit | result=3 → Equilateral |

**Bước 4 — Bảng ca kiểm thử**

| TC | a | b | c | Đường đi | Kết quả mong đợi |
| --- | --- | --- | --- | --- | --- |
| TC1 | 3 | 4 | 5 | P1 | 0 (Scalene) |
| TC2 | 5 | 5 | 8 | P2 | 2 (Isosceles) |
| TC3 | 5 | 8 | 8 | P3 | 2 (Isosceles) |
| TC4 | 5 | 8 | 5 | P4 | 2 (Isosceles) |
| TC5 | 7 | 7 | 7 | P5 | 1 (Equilateral) |

*(Lưu ý: giá trị trả về của hàm là mã số 0/1/2, không phải tên; bảng trên ghi kèm tên để dễ đối chiếu logic — khi chấm bài cần đối chiếu đúng theo code.)*

Bộ 5 ca kiểm thử này đạt 100% phủ nhánh (branch coverage) và 100% phủ điều kiện quyết định (decision coverage) cho hàm, đồng thời minh họa được cả khái niệm đường đi không khả thi khi làm bài thi.

---

## III. Bài tập kiểm thử hộp đen

**Yêu cầu chung:** dựa trên một kỹ thuật, tính số ca kiểm thử và liệt kê các ca kiểm thử cụ thể.

### Bài tập mẫu: Kết hợp Phân lớp tương đương và Phân tích giá trị biên

**Đề bài:** Một hệ thống đăng ký mua bảo hiểm yêu cầu nhập **tuổi của khách hàng**. Hệ thống chỉ chấp nhận đăng ký nếu tuổi nằm trong khoảng **18 đến 60** (tính theo số nguyên, đơn vị: tuổi). Hãy xác định các lớp tương đương, các giá trị biên và xây dựng bộ ca kiểm thử.

**Bước 1 — Xác định các lớp tương đương (Equivalence Partitioning)**

| Lớp | Mô tả | Loại |
| --- | --- | --- |
| EC1 | tuổi < 18 | Không hợp lệ |
| EC2 | 18 ≤ tuổi ≤ 60 | Hợp lệ |
| EC3 | tuổi > 60 | Không hợp lệ |

Số ca kiểm thử tối thiểu theo EP thuần túy = 3 (mỗi lớp 1 giá trị đại diện).

**Bước 2 — Xác định các giá trị biên (Boundary Value Analysis)**

Biên dưới của EC2: 18 → các giá trị cần kiểm tra: 17 (biên dưới − 1), 18 (biên dưới), 19 (biên dưới + 1) Biên trên của EC2: 60 → các giá trị cần kiểm tra: 59 (biên trên − 1), 60 (biên trên), 61 (biên trên + 1)

**Bước 3 — Kết hợp EP + BVA, tính số ca kiểm thử**

Tổng số ca kiểm thử = 1 giá trị đại diện nội bộ cho mỗi lớp (3 ca) + 6 giá trị biên (loại trừ trùng lặp với giá trị đại diện) = **9 ca kiểm thử**.

**Bước 4 — Bảng ca kiểm thử**

| TC | Tuổi nhập | Lớp tương đương | Vị trí | Kết quả mong đợi |
| --- | --- | --- | --- | --- |
| TC1 | 5 | EC1 | Đại diện trong lớp | Từ chối (không hợp lệ) |
| TC2 | 17 | EC1 | Biên (max của EC1) | Từ chối (không hợp lệ) |
| TC3 | 18 | EC2 | Biên dưới | Chấp nhận (hợp lệ) |
| TC4 | 19 | EC2 | Cận biên dưới | Chấp nhận (hợp lệ) |
| TC5 | 35 | EC2 | Đại diện trong lớp | Chấp nhận (hợp lệ) |
| TC6 | 59 | EC2 | Cận biên trên | Chấp nhận (hợp lệ) |
| TC7 | 60 | EC2 | Biên trên | Chấp nhận (hợp lệ) |
| TC8 | 61 | EC3 | Biên (min của EC3) | Từ chối (không hợp lệ) |
| TC9 | 80 | EC3 | Đại diện trong lớp | Từ chối (không hợp lệ) |

**Nhận xét:** bộ 9 ca kiểm thử trên vừa đảm bảo mỗi lớp tương đương đều được đại diện (không bỏ sót lớp dữ liệu nào), vừa tập trung kiểm tra kỹ các điểm biên — nơi lập trình viên thường mắc lỗi *off-by-one* (ví dụ dùng `<` thay vì `<=`). Đây là cách làm chuẩn khi đề yêu cầu "kết hợp phân lớp tương đương và phân tích giá trị biên".

> *Gợi ý khi làm bài thi:* với các kỹ thuật còn lại (bảng quyết định, bảng chuyển trạng thái, lược đồ nhân quả), cách trình bày lời giải tương tự: (1) xác định đầu vào/điều kiện, (2) liệt kê đầy đủ tổ hợp theo đúng cấu trúc của kỹ thuật (hàng/cột của bảng quyết định, các trạng thái và sự kiện chuyển trạng thái, hoặc mối quan hệ nhân–quả), (3) tính số ca kiểm thử lý thuyết, rút gọn các tổ hợp không khả thi nếu có, rồi (4) lập bảng ca kiểm thử cụ thể kèm kết quả mong đợi.
