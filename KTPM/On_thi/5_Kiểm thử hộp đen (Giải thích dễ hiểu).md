# Hướng dẫn dễ hiểu: Kiểm thử hộp đen (Black-box Testing)

> Tài liệu tóm tắt và giải thích đơn giản toàn bộ nội dung từ slide **`5_Kiểm thử hộp đen.pdf`** dành cho người mới bắt đầu (chưa có kiến thức nền về môn Kiểm thử phần mềm).

---

## Phần 1: Nhập môn — Kiểm thử hộp đen là gì?

### 1.1. Hiểu nôm na qua ví dụ đời thực
Hãy tưởng tượng bạn đi mua một **chiếc máy bán nước tự động**.
- Bạn **không cần biết** bên trong máy có những bánh răng, dây điện hay bo mạch gì (bên trong tối om như một **chiếc hộp đen**).
- Bạn chỉ quan tâm: Bỏ tiền vào + Bấm nút chọn Coca (**Đầu vào / Input**) $\rightarrow$ Máy có nhả ra đúng lon Coca và tiền thừa hay không (**Đầu ra / Output**), dựa trên tờ hướng dẫn sử dụng (**Đặc tả yêu cầu**).

Trong phần mềm cũng y hệt như vậy:
- **Kiểm thử hộp đen (Black-box Testing)** là cách kiểm tra phần mềm dựa vào **bản mô tả yêu cầu (đặc tả)** mà **không cần xem mã nguồn (code)**, không cần biết lập trình viên dùng thuật toán hay cấu trúc dữ liệu gì bên trong.
- **Mục tiêu:** Xác định xem phần mềm chạy thực tế có đúng với tài liệu yêu cầu đã đề ra hay không (quá trình này gọi là **Verification** — kiểm định).
- **Ai làm được?** Người kiểm thử (Tester) **không bắt buộc phải biết lập trình**.
- **Phạm vi kiểm tra:** Kiểm tra cả **chức năng** (đăng nhập được không, tính tiền đúng không) lẫn **phi chức năng** (tốc độ nhanh/chậm — hiệu năng, tính mở rộng...).
- **Áp dụng ở các mức kiểm thử:**
  - *Integration Test* (Kiểm thử tích hợp: ghép nhiều phần lại xem chạy khớp nhau không).
  - *System Test* (Kiểm thử hệ thống: kiểm tra toàn bộ phần mềm hoàn chỉnh).
  - Đặc biệt quan trọng ở *Acceptance Test* (Kiểm thử chấp nhận: kiểm tra lần cuối xem đạt yêu cầu của khách hàng chưa).

### 1.2. Quy trình 4 bước chung khi kiểm thử hộp đen
Dù dùng kỹ thuật nào, bạn luôn đi theo 4 bước sau:
1. **Bước 1 — Đọc và phân tích yêu cầu:** Đọc kỹ bản đặc tả xem chức năng đó nhận đầu vào gì, xử lý quy tắc nào, phải trả về kết quả gì.
2. **Bước 2 — Thiết kế các ca kiểm thử (Test case):** Áp dụng các kỹ thuật (ở Phần 3) để tạo ra danh sách các kịch bản thử nghiệm, mỗi kịch bản gồm:
   - Giá trị đầu vào (nhập cái gì?).
   - Trạng thái của phần mềm (giao diện UI hiển thị gì, phản hồi ra sao?).
   - Giá trị đầu ra mong đợi (đáng lẽ nó phải trả về gì?).
3. **Bước 3 — Thực thi kiểm thử:** Chạy thử các kịch bản đó trên phần mềm thật và ghi lại kết quả thực tế.
4. **Bước 4 — So sánh và đánh giá:** So sánh *Kết quả thực tế* với *Kết quả mong đợi*. Giống nhau $\rightarrow$ Đạt (**Pass**); Khác nhau $\rightarrow$ Lỗi (**Fail**).

---

## Phần 2: Khuôn mẫu đặc tả 1 ca kiểm thử (Test Case Template)

### 2.1. Test Case là gì và quản lý ra sao?
- **Test Case (Ca kiểm thử)** giống như một "tờ hướng dẫn thử nghiệm" chi tiết cho 1 tình huống cụ thể (ví dụ: *Thử đăng nhập với mật khẩu sai*).
- **Test Case Template (Khuôn mẫu đặc tả)** là cái bảng mẫu có sẵn các cột chuẩn để ai đọc vào cũng hiểu và dùng lại được.
- Thực tế người ta hay dùng **Excel** để quản lý:
  - Mỗi chức năng (Đăng nhập, Đăng ký, Đặt hàng...) để ở **1 sheet riêng**.
  - Có thêm **1 sheet Tổng hợp** ở đầu để thống kê xem tổng cộng có bao nhiêu ca Đạt (Pass), Lỗi (Fail), Đang chờ (Pending).

### 2.2. 14 thành phần của một Test Case chuẩn (theo slide)

| STT | Tên cột (Thuộc tính) | Giải thích cực dễ hiểu | Ví dụ (Chức năng Đăng nhập) |
| --- | --- | --- | --- |
| 1 | **Mã ca kiểm thử (ID)** | Tên mã duy nhất để không bị nhầm | `TC_Login_001` |
| 2 | **Tiêu đề (Test Case Title)** | Tóm tắt ngắn gọn ca này thử cái gì | Kiểm thử đăng nhập với tài khoản hợp lệ |
| 3 | **Mô tả (Description)** | Giải thích kỹ hơn mục đích kiểm thử | Đảm bảo người dùng đăng nhập thành công khi nhập đúng thông tin |
| 4 | **Điều kiện tiên quyết (Pre-conditions)** | Phải chuẩn bị gì trước khi bấm thử | Người dùng đã có tài khoản hợp lệ trong hệ thống |
| 5 | **Bước thực hiện (Test Steps)** | Làm lần lượt từng bước 1, 2, 3... | 1. Mở trang đăng nhập<br>2. Nhập tài khoản & mật khẩu<br>3. Nhấn nút "Đăng nhập" |
| 6 | **Dữ liệu đầu vào (Test Data / Input)** | Giá trị cụ thể gõ vào các ô | Tên đăng nhập: `huongnt`<br>Mật khẩu: `123456` |
| 7 | **Kết quả mong đợi (Expected Result)** | Theo yêu cầu, máy **phải** phản hồi thế nào | Hệ thống chuyển hướng đến trang chủ |
| 8 | **Kết quả thực tế (Actual Result)** | Lúc chạy thật, máy **thực sự** làm gì | Giao diện chuyển hướng đến trang chủ |
| 9 | **Trạng thái (Status)** | Kết luận: `Pass` (Đạt), `Fail` (Lỗi), `Blocked` (Bị chặn chưa chạy được), `Not Executed` (Chưa chạy) | `Pass` |
| 10 | **Mức độ ưu tiên (Priority)** | Cần test gấp cỡ nào (`Cao` / `Trung bình` / `Thấp`) | `Cao` |
| 11 | **Mức độ nghiêm trọng (Severity)** | Nếu lỗi này xảy ra thì hậu quả nặng nhẹ sao (`Nghiêm trọng` / `Trung bình` / `Nhẹ`) | `Nghiêm trọng` |
| 12 | **Tài liệu liên quan (Reference)** | Ca này lấy từ trang/mục nào của tài liệu yêu cầu | `FRD_Login_2024` |
| 13 | **Người kiểm thử (Tester)** | Ai là người chạy ca này | `Hường` |
| 14 | **Ngày thực hiện (Execution Date)** | Ngày giờ chạy kiểm thử | `05/07/2025` |

> **Lưu ý:** Có thể thêm cột *Loại kiểm thử* (như `UI` - kiểm tra giao diện, `Function` - kiểm tra chức năng). Trong bài tập thực hành ngắn gọn, đôi khi chỉ cần các cột chính: `ID`, `Tiêu đề/Mô tả`, `Các bước`, `Dữ liệu đầu vào`, `Kết quả mong đợi`, `Kết quả thực tế`.

---

## Phần 3: Các kỹ thuật kiểm thử hộp đen

Slide liệt kê 8 kỹ thuật cơ bản, trong đó **giảng kỹ và thi trọng tâm vào 5 kỹ thuật đầu tiên**:

| STT | Tên kỹ thuật | Dùng khi nào? (Nhận diện bài toán) |
| --- | --- | --- |
| **1** | **Phân lớp tương đương** *(Equivalence Partitioning)* | Khi đầu vào là các miền giá trị/khoảng dữ liệu rộng (ví dụ: nhập điểm từ 0–100, nhập tuổi từ 18–60). |
| **2** | **Phân tích giá trị biên** *(Boundary Value Analysis)* | Khi đầu vào là **số liên tục** có giới hạn đầu-cuối (rất dễ sai dấu `<` và `<=`). |
| **3** | **Bảng quyết định** *(Decision Table)* | Khi có **nhiều điều kiện kết hợp** phức tạp dẫn đến các hành động khác nhau (ví dụ: xét loại tam giác, tính ngày tiếp theo). |
| **4** | **Sơ đồ chuyển trạng thái** *(State Transition)* | Khi chức năng chạy **theo từng bước/trạng thái** và kết quả phụ thuộc vào việc trước đó bạn đã làm gì (ví dụ: nhập sai mã PIN ATM 3 lần). |
| **5** | **Lược đồ quan hệ nhân quả** *(Cause Effect Diagram)* | Khi có nhiều **nguyên nhân** liên kết logic (`VÀ`, `HOẶC`, `KHÔNG`) để tạo ra nhiều **kết quả** khác nhau. |

*(3 kỹ thuật còn lại slide chỉ nêu tên: **6. Use case** — dựa trên kịch bản sử dụng; **7. Domain Analysis** — phân tích vùng; **8. Pairwise** — chọn bộ dữ liệu kết hợp từng cặp tối ưu).*

Dưới đây là hướng dẫn chi tiết từng kỹ thuật một.

---

## Kỹ thuật 1: Phân lớp tương đương (Equivalence Partitioning)

### 1.1. Ý tưởng cốt lõi
Giả sử phần mềm yêu cầu nhập điểm từ `0` đến `100`. Nếu nhập `0, 1, 2, ..., 100` thì mất 101 lần thử (gọi là **vét cạn** — quá tốn thời gian!).
- Ý tưởng của kỹ thuật này là **chia tất cả các giá trị đầu vào thành từng "nhóm" (gọi là lớp tương đương)**.
- Các số trong cùng một nhóm sẽ khiến phần mềm **hành xử giống hệt nhau**. Ví dụ: điểm `91`, `95`, `98` đều ra điểm chữ `A`. Vậy chỉ cần chọn **1 đại diện** (ví dụ `95`) để thử cho cả nhóm đó là đủ!

Thường ta chia làm 2 loại nhóm:
- **Lớp hợp lệ (Valid):** Các giá trị đúng quy định, phần mềm phải xử lý bình thường.
- **Lớp không hợp lệ (Invalid):** Các giá trị sai quy định (âm, quá lớn, sai định dạng...), phần mềm phải báo lỗi.

### 1.2. Các bước thực hiện
1. **Bước 1:** Đọc yêu cầu, chia đầu vào thành các lớp tương đương (cả lớp **hợp lệ** và **không hợp lệ**).
2. **Bước 2:** Đếm số lượng ca kiểm thử cần thiết (= số lớp vừa chia nếu chỉ có 1 điều kiện đầu vào).
3. **Bước 3:** Thiết kế Test case: với mỗi lớp, chọn **1 giá trị đại diện** nằm bên trong lớp đó và ghi ra kết quả mong đợi.
4. **Bước 4:** Thực thi Test case trên phần mềm.
5. **Bước 5:** So sánh và đánh giá kết quả thực tế với mong đợi.

### 1.3. Ví dụ minh họa

#### Trường hợp A: Chỉ có 1 điều kiện đầu vào (Bài toán đổi điểm)
**Đề bài:** Nhập điểm số nguyên từ `0` đến `100`, đổi sang điểm chữ: `90–100: A`, `80–89: B`, `70–79: C`, `60–69: D`, `0–59: F`.

- **Bước 1 — Chia lớp tương đương:**
  - **5 lớp hợp lệ:** `[0..59]`, `[60..69]`, `[70..79]`, `[80..89]`, `[90..100]`.
  - **2 lớp không hợp lệ:** `< 0` và `> 100`.
- **Bước 2 — Số lượng Test case:** $5 + 2 = 7$ ca kiểm thử (tiết kiệm hơn rất nhiều so với vét cạn 101+ ca).
- **Bước 3 — Thiết kế Test case (chọn đại diện ở giữa mỗi lớp):**

| ID | Đầu vào (Điểm) | Kết quả mong đợi | Thuộc lớp |
| --- | --- | --- | --- |
| TC1 | `50` | `F` | Hợp lệ `[0..59]` |
| TC2 | `65` | `D` | Hợp lệ `[60..69]` |
| TC3 | `75` | `C` | Hợp lệ `[70..79]` |
| TC4 | `85` | `B` | Hợp lệ `[80..89]` |
| TC5 | `95` | `A` | Hợp lệ `[90..100]` |
| TC6 | `-1` | `Invalid` (Báo lỗi) | Không hợp lệ `< 0` |
| TC7 | `101` | `Invalid` (Báo lỗi) | Không hợp lệ `> 100` |

#### Trường hợp B: Có NHIỀU điều kiện đầu vào cùng lúc (Form xin vay tiền)
**Đề bài:** Form nhập gồm 5 ô với điều kiện:
1. **Customer Name (C1):** Dài `2–64` ký tự $\rightarrow$ 3 lớp: `<2` (sai), `2..64` (đúng), `>64` (sai).
2. **Account number (C2):** Đúng 6 chữ số, số đầu khác 0 (`100000–999999`) $\rightarrow$ 3 lớp: `<100000` (sai), `100000..999999` (đúng), `>999999` (sai).
3. **Loan amount (C3):** `$500–$9000` $\rightarrow$ 3 lớp: `<500`, `500..9000`, `>9000`.
4. **Term of loan (C4):** `1–30` năm $\rightarrow$ 3 lớp: `<1`, `1..30`, `>30`.
5. **Monthly repayment (C5):** Tối thiểu `$10` (`>= 10`) $\rightarrow$ 2 lớp: `<10` (sai), `>=10` (đúng).

- Nếu nhân tổ hợp tất cả các lớp: $3 \times 3 \times 3 \times 3 \times 2 = 162$ ca (quá nhiều!).
- **Cách làm thực tiễn (chỉ cần 10 ca):**
  1. Tạo **1 ca hợp lệ**: chọn cho **tất cả 5 ô đều nằm trong lớp hợp lệ** (Ví dụ: Tên dài 3 ký tự, TK `500000`, Vay `1000`, Kỳ hạn `10`, Trả góp `100` $\rightarrow$ `valid`).
  2. Tạo các **ca không hợp lệ**: muốn test ô nào bị sai thì **chỉ cho ô đó nhận giá trị sai**, còn **4 ô kia giữ nguyên giá trị hợp lệ** (để biết chắc lỗi là do ô đó gây ra).
     - Ô 1 có 2 lớp sai (dài `1` ký tự và `65` ký tự) $\rightarrow$ 2 ca.
     - Ô 2 có 2 lớp sai (`100` và `1000000`) $\rightarrow$ 2 ca.
     - Ô 3 có 2 lớp sai (`400` và `10000`) $\rightarrow$ 2 ca.
     - Ô 4 có 2 lớp sai (`0` và `31`) $\rightarrow$ 2 ca.
     - Ô 5 có 1 lớp sai (`9`) $\rightarrow$ 1 ca.
  $\Rightarrow$ **Tổng cộng:** $1 + 2 + 2 + 2 + 2 + 1 = \mathbf{10}$ **ca kiểm thử**.

---

## Kỹ thuật 2: Phân tích giá trị biên (Boundary Value Analysis)

### 2.1. Ý tưởng cốt lõi
Trong thực tế, lập trình viên rất hay viết nhầm ở chỗ ranh giới (ví dụ đề yêu cầu `>= 60` mới đậu nhưng lại code nhầm thành `> 60`, làm số `60` bị rớt oan!).
- Kỹ thuật này là sự nâng cấp của Phân lớp tương đương, **tập trung soi thật kỹ các điểm ranh giới (gọi là điểm biên)**.
- **Quy tắc vàng:** Tại mỗi điểm biên $x$, ta quan tâm đến **3 giá trị**:
  1. **Tại biên:** chính giá trị $x$.
  2. **Cận dưới:** ngay sát bên trái ($x - 1$ nếu là số nguyên).
  3. **Cận trên:** ngay sát bên phải ($x + 1$ nếu là số nguyên).
- **Lưu ý quan trọng:** Chỉ dùng cho dữ liệu **liên tục** (số nguyên, số thực). **Không dùng** cho kiểu liệt kê không có thứ tự (ví dụ: chọn giới tính Nam/Nữ, chọn tỉnh thành).

### 2.2. Các bước thực hiện
1. **Bước 1:** Xác định các điểm biên của từng biến đầu vào.
2. **Bước 2:** Xây dựng $n$ ca kiểm thử **tại đúng các điểm biên**.
3. **Bước 3:** Xây dựng $m$ ca kiểm thử **cận biên** (cận trên và cận dưới của mỗi biên), loại bỏ các giá trị bị trùng lặp (nếu có).
4. **Bước 4:** Tổng số ca kiểm thử = $n + m$. Tiến hành chạy test và đánh giá kết quả.

### 2.3. Ví dụ minh họa

#### Trường hợp A: 1 điều kiện đầu vào (Bài toán đổi điểm 0–100)
Các khoảng điểm là `[0..59]`, `[60..69]`, `[70..79]`, `[80..89]`, `[90..100]`.
1. **Xác định các điểm biên:** Có **10 điểm biên** là: `0, 59, 60, 69, 70, 79, 80, 89, 90, 100` $\Rightarrow$ **10 ca tại biên**.
2. **Xác định các điểm cận biên (lệch $\pm 1$):**
   - Mỗi biên có 2 cận (trái và phải) $\Rightarrow 2 \times 10 = 20$ giá trị.
   - Nhưng có **8 giá trị bị trùng với các biên đã có**! (Ví dụ: cận trên của `59` là `60` — trùng biên `60`; cận dưới của `60` là `59` — trùng biên `59`. Tương tự cho các cặp sát nhau `69–70`, `79–80`, `89–90`).
   - Nên chỉ còn $20 - 8 = \mathbf{12}$ **ca cận biên mới**: `-1, 1, 58, 61, 68, 71, 78, 81, 88, 91, 99, 101`.
3. **Tổng cộng:** $10 + 12 = \mathbf{22}$ **ca kiểm thử** (gồm `0, 59, 60, 69, 70, 79, 80, 89, 90, 100, -1, 1, 58, 61, 68, 71, 78, 81, 88, 91, 99, 101`).

#### Trường hợp B: Nhiều điều kiện đầu vào (Form vay tiền)
Số lượng biên của 5 ô:
- Name (`2..64`): 2 biên (`2` và `64`).
- Account (`100000..999999`): 2 biên (`100000` và `999999`).
- Loan (`500..9000`): 2 biên (`500` và `9000`).
- Term (`1..30`): 2 biên (`1` và `30`).
- Repayment (`>=10`): 1 biên (`10`).

**Cách xây dựng 20 ca theo slide:**
1. **2 ca tại biên:**
   - Ca D (biên dưới): gộp tất cả biên nhỏ nhất `(2, 100000, 500, 1, 10)` $\rightarrow$ `valid`.
   - Ca T (biên trên): gộp tất cả biên lớn nhất `(64, 999999, 9000, 30, 10)` $\rightarrow$ `valid`.
2. **18 ca cận biên cho từng biến:** Lần lượt giữ 4 biến kia ở giá trị biên hợp lệ, chỉ thay đổi 1 biến thành cận trên/cận dưới của hai đầu biên:
   - Biến 1 (Name): `1` (`invalid`), `3` (`valid`), `63` (`valid`), `65` (`invalid`) $\rightarrow$ 4 ca.
   - Biến 2, 3, 4: mỗi biến tương tự $\rightarrow$ $4 + 4 + 4 = 12$ ca.
   - Biến 5 (Repayment chỉ có 1 biên `10`): `9` (`invalid`), `11` (`valid`) $\rightarrow$ 2 ca.
   $\Rightarrow$ **Tổng cộng:** $2 + (4 + 4 + 4 + 4 + 2) = \mathbf{20}$ **ca kiểm thử**.

---

### Mẹo thực tế: Kết hợp Phân lớp tương đương và Phân tích giá trị biên
Nếu dùng riêng Phân tích giá trị biên cho bài toán vay tiền tốn 20 ca. Để **giảm số ca kiểm thử** mà vẫn bắt lỗi tốt, slide hướng dẫn cách kết hợp như sau:
1. Chia làm 2 lớp: Hợp lệ (**valid**) và Không hợp lệ (**invalid**).
2. **Nhóm valid (4 ca):** Gộp chung các giá trị **biên** và **cận biên hợp lệ** (cận nằm bên trong vùng đúng) của tất cả các biến lại với nhau:
   - Ca 1 (biên dưới): `(2, 100000, 500, 1, 10)` $\rightarrow$ `valid`
   - Ca 2 (cận biên dưới hợp lệ): `(3, 100001, 501, 2, 11)` $\rightarrow$ `valid`
   - Ca 3 (biên trên): `(64, 999999, 9000, 30, 10)` $\rightarrow$ `valid`
   - Ca 4 (cận biên trên hợp lệ): `(63, 999998, 8999, 29, 11)` $\rightarrow$ `valid`
3. **Nhóm invalid (9 ca):** Làm giống Phân lớp tương đương — mỗi vùng sai của từng biến lấy 1 giá trị (lấy ngay cận biên ngoài như `1`, `65`, `99999`, `1000000`...), các biến còn lại giữ giá trị hợp lệ: $2 + 2 + 2 + 2 + 1 = 9$ ca.
$\Rightarrow$ **Tổng cộng giảm từ 20 xuống còn:** $4 + 9 = \mathbf{13}$ **ca kiểm thử!**

---

## Kỹ thuật 3: Dùng bảng quyết định (Decision Table)

### 3.1. Ý tưởng cốt lõi
Khi phần mềm có **nhiều điều kiện đầu vào kết hợp với nhau** (kiểu: *Nếu A đúng VÀ B sai thì làm việc 1; Nếu A đúng VÀ B đúng thì làm việc 2...*), viết bằng văn xuôi rất dài dòng và cực kỳ dễ bỏ sót trường hợp.
- **Bảng quyết định** gom tất cả các tình huống thành một cái bảng kẻ cột.
- **Mỗi cột là một Luật (Rule)** mô tả một tổ hợp Đúng/Sai của các điều kiện và hành động đầu ra tương ứng. Nhìn vào bảng sẽ thấy ngay đã đủ hết mọi trường hợp chưa.

**4 thành phần của bảng quyết định:**
- **Biến đầu vào** & **Các điều kiện** (`Conditions` — nhận giá trị `T` Đúng / `F` Sai / `-` Không cần quan tâm).
- **Biến đầu ra** & **Các hành động** (`Actions` — đánh dấu `X` vào hành động sẽ xảy ra).

### 3.2. Các bước thực hiện
1. **Bước 1:** Xác định các tham số đầu vào, các điều kiện (hoặc chia lớp tương đương cho chúng).
2. **Bước 2:** Liệt kê các tổ hợp (luật) liên kết giữa các điều kiện đầu vào.
3. **Bước 3:** Xác định đầu ra (hành động) tương ứng với mỗi luật.
4. **Bước 4:** **Loại bỏ các luật dư thừa** (các luật đã được kiểm tra ở luật khác, ký hiệu `-` cho điều kiện không cần xét, hoặc các luật vô lý không thể xảy ra trong thực tế).
5. **Bước 5:** Xây dựng các ca kiểm thử từ các luật còn lại (**mỗi luật = 1 Test case**, có thể kết hợp phân lớp tương đương / giá trị biên để chọn số cụ thể).

### 3.3. Ví dụ minh họa

#### Ví dụ 1: Kiểm tra loại tam giác
**Đề bài:** Nhập 3 số thực dương $a, b, c$. Kiểm tra có phải tam giác không; nếu phải thì là tam giác thường, cân hay đều?
- **Điều kiện (6 điều kiện):**
  - Điều kiện tạo thành tam giác: `C1: a < b+c?`, `C2: b < a+c?`, `C3: c < a+b?`
  - Điều kiện cạnh bằng nhau: `C4: a = b?`, `C5: a = c?`, `C6: b = c?`
- **Hành động (5 kết quả):** `A1: Không phải tam giác`, `A2: Tam giác thường`, `A3: Tam giác cân`, `A4: Tam giác đều`, `A5: Không khả thi (Impossible)`.
- **Lập bảng:**
  - Nếu `C1` sai (`F`) $\rightarrow$ chắc chắn *Không phải tam giác*, không cần xét `C2..C6` nữa (điền dấu `-`). Tương tự nếu `C1` đúng nhưng `C2` sai $\rightarrow$ điền `-` cho `C3..C6`.
  - Khi cả 3 cạnh tạo thành tam giác (`C1=T, C2=T, C3=T`), xét tiếp 8 tổ hợp Đúng/Sai của `C4, C5, C6`:
    - `T, T, T` $\rightarrow$ Tam giác đều.
    - `T, F, F` / `F, T, F` / `F, F, T` $\rightarrow$ Tam giác cân (3 cột).
    - `F, F, F` $\rightarrow$ Tam giác thường.
    - Các tổ hợp như `a=b (T)`, `a=c (T)` nhưng `b=c (F)` là **vô lý về toán học** (Impossible - 3 cột).
- **Kết quả:** Từ bảng có 11 dòng quy tắc (bỏ qua 3 trường hợp Impossible không thể nhập dữ liệu thật $\rightarrow$ còn 8 test case cụ thể như `(4,1,2)`, `(5,5,5)`, `(2,2,3)`, `(3,4,5)`...).

#### Ví dụ 2: Tìm ngày tiếp theo `nextDay(D, M, Y)`
Bài toán này kết hợp **Phân lớp tương đương + Bảng quyết định**:
1. **Chia lớp tương đương đầu vào:**
   - **Ngày:** `D1` (1–27), `D2` (28), `D3` (29), `D4` (30), `D5` (31).
   - **Tháng:** `M1` (tháng 30 ngày: 4,6,9,11), `M2` (tháng 31 ngày trừ T12: 1,3,5,7,8,10), `M3` (tháng 12), `M4` (tháng 2).
   - **Năm:** `Y1` (năm nhuận: chia hết cho 4), `Y2` (năm thường: không chia hết cho 4).
2. **Xác định hành động:** `I` (Không hợp lệ), `ID` (Tăng ngày +1), `RD` (Reset ngày về 1), `IM` (Tăng tháng +1), `RM` (Reset tháng về 1), `IY` (Tăng năm +1).
3. **Lập bảng quyết định theo từng nhóm tháng:**
   - Nhóm `M1` (5 ca: D1–D3 tăng ngày, D4 sang ngày 1 tháng sau, D5 lỗi).
   - Nhóm `M2` (5 ca: D1–D4 tăng ngày, D5 sang ngày 1 tháng sau).
   - Nhóm `M3` (5 ca: D1–D4 tăng ngày, D5 ngày 31/12 $\rightarrow$ Reset ngày về 1, Reset tháng về 1, Tăng năm +1).
   - Nhóm `M4` (tháng 2, chia theo `Y1` năm nhuận 5 ca và `Y2` năm thường 5 ca — trong slide gộp/rút gọn còn 7 ca tiêu biểu cho tháng 2).
   $\Rightarrow$ Tạo được bảng **22 Test case** đầy đủ (ví dụ: `30/4/2024 -> 1/5/2024`, `31/12/2024 -> 1/1/2025`, `28/2/2023 -> 1/3/2023`, `29/2/2023 -> Không hợp lệ`...).

---

## Kỹ thuật 4: Dùng sơ đồ chuyển trạng thái (State Transition Diagram)

### 4.1. Ý tưởng cốt lõi
Một số phần mềm **có "trí nhớ"**: cùng một hành động nhưng làm ở thời điểm khác nhau sẽ cho kết quả khác nhau!
- Ví dụ: Ở cây ATM, bạn nhập sai mã PIN **lần 1** $\rightarrow$ máy cho nhập lại. Cũng hành động nhập sai đó nhưng ở **lần 3** $\rightarrow$ máy nuốt thẻ!
- Kỹ thuật này vẽ ra một **Sơ đồ chuyển trạng thái** (các vòng tròn nối với nhau bằng mũi tên) để thấy hết mọi đường đi từ lúc bắt đầu đến khi kết thúc.

**Thành phần của sơ đồ:**
- **Các trạng thái (Vòng tròn):** gồm *Trạng thái đầu* (Start), *Trạng thái trung gian*, *Trạng thái cuối* (End).
- **Sự kiện / Hành động (Mũi tên):** Thao tác khiến hệ thống nhảy từ trạng thái này sang trạng thái khác.

**4 mức độ bao phủ khi chọn Test case (từ dễ đến kỹ):**
- **Phủ cấp 1:** Mỗi *trạng thái* được đi qua ít nhất 1 lần.
- **Phủ cấp 2:** Mỗi *sự kiện* (mũi tên) được chạy ít nhất 1 lần.
- **Phủ cấp 3:** Mỗi *đường đi* từ điểm đầu đến điểm cuối được chạy ít nhất 1 lần.
- **Phủ cấp 4:** Mỗi đường đi từ điểm đầu đến điểm cuối được chạy ít nhất 1 lần trên lược đồ tuyến tính.

### 4.2. Các bước thực hiện
1. **Bước 1:** Dựa vào yêu cầu, vẽ **lược đồ trạng thái**.
2. **Bước 2:** Lập **bảng chuyển trạng thái** (Cột dọc là các *Trạng thái hiện tại*, hàng ngang là các *Sự kiện*, ô giao nhau ghi *Trạng thái mới* sẽ chuyển tới).
3. **Bước 3:** Liệt kê tất cả các **đường đi** từ trạng thái đầu đến trạng thái cuối trên lược đồ.
4. **Bước 4:** Xây dựng các ca kiểm thử (**Mỗi đường đi = 1 Test case**).

### 4.3. Ví dụ minh họa (Nhập mã PIN ở cây ATM)
**Đề bài:** Đưa thẻ vào máy $\rightarrow$ đợi nhập PIN. Nhập sai lần 1 hoặc lần 2 $\rightarrow$ yêu cầu nhập lại. Nhập sai lần 3 $\rightarrow$ nuốt thẻ. Nhập đúng $\rightarrow$ vào tài khoản.

- **Bước 1 & 2 — Các trạng thái & Bảng chuyển trạng thái:**

| Trạng thái hiện tại | Sự kiện: Đưa thẻ (`Insert card`) | Sự kiện: Nhập đúng (`PIN OK`) | Sự kiện: Nhập sai (`PIN not OK`) |
| --- | --- | --- | --- |
| **S1:** Start (Bắt đầu) | S2 | - | - |
| **S2:** Wait for PIN (Chờ nhập) | - | S3 *(nhập lần 1)* | S3 *(nhập lần 1)* |
| **S3:** 1st try (Thử lần 1) | - | **S6** (Vào TK) | S4 |
| **S4:** 2nd try (Thử lần 2) | - | **S6** (Vào TK) | S5 |
| **S5:** 3rd try (Thử lần 3) | - | **S6** (Vào TK) | **S7** (Nuốt thẻ) |
| **S6:** Access account (Vào TK) | - | - | - |
| **S7:** Eat card (Nuốt thẻ) | S1 (nếu có thẻ mới) | - | - |

- **Bước 3 — Xác định 4 đường đi từ đầu đến cuối:**
  1. `S1 -> S2 -> S3 -> S6`
  2. `S1 -> S2 -> S3 -> S4 -> S6`
  3. `S1 -> S2 -> S3 -> S4 -> S5 -> S6`
  4. `S1 -> S2 -> S3 -> S4 -> S5 -> S7`

- **Bước 4 — Tạo 4 Test case tương ứng:**
  - **TC1:** Đưa thẻ $\rightarrow$ Nhập đúng PIN ngay lần 1 $\rightarrow$ Vào giao diện tài khoản.
  - **TC2:** Đưa thẻ $\rightarrow$ Nhập sai lần 1 $\rightarrow$ Nhập đúng lần 2 $\rightarrow$ Vào giao diện tài khoản.
  - **TC3:** Đưa thẻ $\rightarrow$ Nhập sai lần 1 $\rightarrow$ Nhập sai lần 2 $\rightarrow$ Nhập đúng lần 3 $\rightarrow$ Vào giao diện tài khoản.
  - **TC4:** Đưa thẻ $\rightarrow$ Nhập sai cả 3 lần liên tiếp $\rightarrow$ Máy nuốt thẻ và báo lỗi.

---

## Kỹ thuật 5: Dựa trên lược đồ quan hệ nhân quả (Cause Effect Diagram)

### 5.1. Ý tưởng cốt lõi
Khi mô tả bài toán có nhiều **điều kiện đầu vào (Nguyên nhân - Cause)** liên kết logic với nhau để sinh ra các **kết quả đầu ra (Hậu quả - Effect)**, kỹ thuật này giúp bạn vẽ một "sơ đồ mạch logic" từ Nguyên nhân sang Hậu quả, rồi chuyển thành bảng `0/1` (Đúng/Sai) để không bỏ sót tình huống nào.

**Các ký hiệu cần nhớ (rất đơn giản):**
- **Nút tròn `C1, C2...`:** Nguyên nhân đầu vào.
- **Nút tròn `E1, E2...`:** Hậu quả đầu ra.
- **3 phép nối logic cơ bản:**
  - **AND ($\land$):** Phải xảy ra **cùng lúc** tất cả các nguyên nhân mới có hậu quả.
  - **OR ($\lor$):** Chỉ cần **1 trong các** nguyên nhân xảy ra là có hậu quả.
  - **NOT ($\sim$, đường lượn sóng):** Phủ định — nguyên nhân **KHÔNG** xảy ra thì mới dẫn đến hậu quả.
- **3 ký hiệu ràng buộc giữa các nguyên nhân (nét đứt):**
  - **E (Exclusive):** Không thể xảy ra đồng thời (nhiều nhất 1 cái đúng, có thể cả 2 cùng sai).
  - **I (Inclusive):** Ít nhất một điều kiện phải xảy ra (không thể cả 2 cùng sai).
  - **O (Only one):** Chỉ một điều kiện xảy ra. *(Ghi chú: trong ví dụ slide, giữa `C1` và `C2` ký hiệu `O` thể hiện 1 ký tự đầu không thể vừa là A vừa là B).*

### 5.2. Các bước thực hiện
1. **Bước 1:** Đọc đặc tả, liệt kê các Nguyên nhân (`C`) và Hậu quả (`E`), rồi **vẽ lược đồ quan hệ nhân quả**.
2. **Bước 2:** Từ lược đồ, viết ra các biểu thức điều kiện và lập **Ma trận kiểm thử** (dùng số `1` là Có/Đúng, `0` là Không/Sai).
3. **Bước 3:** Từ mỗi cột của ma trận, viết thành **các ca kiểm thử chi tiết** với dữ liệu thật.

### 5.3. Ví dụ minh họa (Ghi dữ liệu ra tệp tin)
**Đề bài:** Ghi dữ liệu ra file thỏa mãn:
- Tên file bắt đầu bằng chữ `A` (**C1**) hoặc `B` (**C2**).
- Ký tự thứ 2 bắt buộc là số (**C3**).
- Kết quả:
  - Thỏa mãn hết $\rightarrow$ Ghi thành công (**E1**).
  - Ký tự đầu không phải A hoặc B $\rightarrow$ Báo lỗi sai ký tự đầu (**E2**).
  - Ký tự thứ 2 không phải số $\rightarrow$ Báo lỗi sai số (**E3**).

**Bước 1 — Phân tích logic để vẽ lược đồ:**
- `(C1 OR C2) AND C3` $\rightarrow$ **E1** (Thành công).
- `NOT (C1 OR C2)` $\rightarrow$ **E2** (Sai ký tự đầu).
- `NOT C3` $\rightarrow$ **E3** (Sai ký tự thứ 2).

**Bước 2 — Lập Ma trận kiểm thử (5 cột tương ứng 5 trường hợp):**

| Yếu tố \ Cột | 1 | 2 | 3 | 4 | 5 |
| --- | :-: | :-: | :-: | :-: | :-: |
| **C1** (Chữ đầu là A) | 1 | 0 | 0 | 0 | 0 |
| **C2** (Chữ đầu là B) | 0 | 1 | 0 | 0 | 1 |
| **C3** (Ký tự 2 là số) | 1 | 1 | 1 | 0 | 0 |
| **E1** (Thành công) | **1** | **1** | | | |
| **E2** (Lỗi chữ đầu) | | | **1** | **1** | |
| **E3** (Lỗi ký tự 2) | | | | **1** | **1** |

**Bước 3 — Viết thành 5 Test Case cụ thể:**

| ID | Tên file ví dụ (Input) | Giải thích theo ma trận | Kết quả mong đợi |
| --- | --- | --- | --- |
| **TC1** | `A3` | Cột 1: C1=1, C2=0, C3=1 | Ghi file thành công (**E1**) |
| **TC2** | `B3` | Cột 2: C1=0, C2=1, C3=1 | Ghi file thành công (**E1**) |
| **TC3** | `C3` | Cột 3: C1=0, C2=0, C3=1 | Báo lỗi: Ký tự đầu phải là A hoặc B (**E2**) |
| **TC4** | `CB` | Cột 4: C1=0, C2=0, C3=0 | Báo lỗi cả 2: Ký tự đầu phải là A hoặc B; ký tự thứ 2 phải là số (**E2 & E3**) |
| **TC5** | `BC` | Cột 5: C1=0, C2=1, C3=0 | Báo lỗi: Ký tự thứ 2 phải là số (**E3**) |

---

## Phần 4: Tóm tắt nhanh — Gặp bài tập thì chọn kỹ thuật nào?

1. **Thấy bài toán cho khoảng số / độ dài / miền giá trị** (ví dụ: điểm 0–100, tuổi 18–60, chuỗi 2–64 ký tự):
   - Chia khoảng lấy 1 số ở giữa $\rightarrow$ **Phân lớp tương đương**.
   - Soi sát mép `biên`, `biên - 1`, `biên + 1` $\rightarrow$ **Phân tích giá trị biên**.
   - Muốn tối ưu số ca $\rightarrow$ **Kết hợp cả 2** (valid lấy biên & cận biên; invalid lấy đại diện từng vùng sai).
2. **Thấy bài toán có nhiều điều kiện `Nếu ... Thì ...` đan xen** (ví dụ: giảm giá, tam giác, tìm ngày tiếp theo):
   - Kẻ bảng Rule `T/F` $\rightarrow$ **Bảng quyết định**.
3. **Thấy bài toán có nhiều bước liên tiếp, bước sau phụ thuộc bước trước** (ví dụ: ATM sai PIN 3 lần, quy trình đặt/hủy đơn hàng):
   - Vẽ vòng tròn + mũi tên $\rightarrow$ **Sơ đồ chuyển trạng thái**.
4. **Thấy bài toán phát biểu theo kiểu điều kiện nguyên nhân `C1, C2...` kết hợp `VÀ / HOẶC / KHÔNG` dẫn đến kết quả `E1, E2...`**:
   - Vẽ sơ đồ + lập ma trận `0/1` $\rightarrow$ **Lược đồ quan hệ nhân quả**.
