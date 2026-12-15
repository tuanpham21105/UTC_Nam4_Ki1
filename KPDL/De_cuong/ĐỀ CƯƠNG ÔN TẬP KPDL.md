# ĐỀ CƯƠNG ÔN TẬP

## Môn: Khai phá dữ liệu

*Tài liệu tham khảo chính: Data Mining: Concepts and Techniques, 4th Edition — Jiawei Han, Jian Pei, Hanghang Tong*

---

## Chương 1. Tổng quan về khai phá dữ liệu

### 1. Khai phá dữ liệu là gì?

- Định nghĩa: quá trình phát hiện các mẫu (pattern), tri thức, mối quan hệ tiềm ẩn, hữu ích và trước đó chưa biết từ khối lượng lớn dữ liệu.
- Phân biệt Data Mining với: truy vấn CSDL thông thường, thống kê mô tả, OLAP.
- Vì sao cần khai phá dữ liệu: "rich in data, poor in information" — dữ liệu tăng theo cấp số nhân nhưng tri thức rút ra chưa tương xứng.

### 2. Quá trình phát hiện tri thức (KDD – Knowledge Discovery in Databases)

Các bước chính (cần nhớ đúng thứ tự và vai trò từng bước):

1. **Data cleaning** – loại bỏ nhiễu, dữ liệu không nhất quán.
2. **Data integration** – kết hợp dữ liệu từ nhiều nguồn.
3. **Data selection** – chọn dữ liệu liên quan đến nhiệm vụ phân tích.
4. **Data transformation** – chuyển đổi/chuẩn hóa dữ liệu về dạng phù hợp.
5. **Data mining** – áp dụng các thuật toán để trích xuất mẫu.
6. **Pattern evaluation** – đánh giá mức độ thú vị (interestingness) của mẫu.
7. **Knowledge presentation** – trực quan hóa, trình bày tri thức cho người dùng.

> Lưu ý thi: KDD là quá trình tổng thể, Data Mining chỉ là MỘT bước trong đó (bước cốt lõi).

### 3. Các loại dữ liệu có thể khai phá

- CSDL quan hệ, kho dữ liệu (data warehouse), CSDL giao dịch (transactional database).
- Dữ liệu chuỗi thời gian, dữ liệu không gian, dữ liệu văn bản, dữ liệu web, dữ liệu đa phương tiện, dữ liệu luồng (stream data).

### 4. Các kỹ thuật/nhiệm vụ khai phá dữ liệu (Data Mining Functionalities)

- **Mô tả đặc trưng (Characterization)** và **phân biệt (Discrimination)**.
- **Khai phá mẫu phổ biến, luật kết hợp, tương quan** (frequent patterns, association rules, correlations).
- **Phân lớp (Classification)** và **hồi quy (Regression)** – dự đoán nhãn/giá trị.
- **Phân cụm (Clustering)** – gom nhóm không giám sát.
- **Phân tích ngoại lai (Outlier analysis)**.
- Phân biệt: học có giám sát (classification) vs không giám sát (clustering).

### 5. Ứng dụng

- Thương mại điện tử (gợi ý sản phẩm), ngân hàng – phát hiện gian lận, y tế, marketing (phân khúc khách hàng), web mining, text mining...

### Câu hỏi ôn tập gợi ý

**Bài tập mẫu (có lời giải):**

*Đề bài:* Một siêu thị muốn tìm hiểu các mặt hàng khách hàng thường mua cùng nhau để sắp xếp quầy kệ hợp lý hơn. Hãy trình bày các bước áp dụng quy trình KDD cho bài toán này.

*Lời giải (tóm tắt từng bước):*

1. Data cleaning: loại bỏ các giao dịch trùng lặp, sửa mã sản phẩm sai, loại bỏ giao dịch thiếu thông tin ngày giờ.
2. Data integration: gộp dữ liệu bán hàng từ nhiều chi nhánh/kho về một CSDL chung.
3. Data selection: chỉ lấy các giao dịch bán lẻ trong 6 tháng gần nhất, loại bỏ dữ liệu trả hàng.
4. Data transformation: chuyển dữ liệu giao dịch thành dạng danh sách item theo từng mã hóa đơn (transactional format).
5. Data mining: áp dụng thuật toán khai phá luật kết hợp (ví dụ Apriori hoặc FP-Growth) để tìm các itemset phổ biến.
6. Pattern evaluation: lọc các luật có support, confidence, hoặc lift cao, loại bỏ luật tầm thường.
7. Knowledge presentation: trực quan hóa kết quả (ví dụ: biểu đồ, bảng luật "nếu mua A thì có xu hướng mua B") để trình bày cho bộ phận marketing/sắp xếp quầy kệ.

- Trình bày các bước của quá trình KDD, cho ví dụ minh họa.
- Phân biệt Data Mining với truy vấn CSDL truyền thống.
- Kể tên và giải thích các chức năng chính của khai phá dữ liệu.

---

## Chương 2. Tiền xử lý dữ liệu

### 1. Tại sao cần tiền xử lý?

Dữ liệu thực tế thường: **thiếu giá trị (incomplete)**, **có nhiễu (noisy)**, **không nhất quán (inconsistent)**. Tiền xử lý tốt giúp tăng chất lượng và hiệu quả của mô hình khai phá ("Garbage in, garbage out").

### 2. Làm sạch dữ liệu (Data Cleaning)

- **Xử lý giá trị thiếu**: bỏ bản ghi, điền bằng tay, điền bằng một hằng số, điền bằng giá trị trung bình/trung vị (mean/median), điền bằng giá trị dự đoán từ mô hình (hồi quy, cây quyết định...), điền bằng giá trị thường gặp nhất.
- **Xử lý dữ liệu nhiễu (noisy data)**:
- *Binning*: chia dữ liệu thành các "thùng" (bin) theo độ sâu/độ rộng bằng nhau rồi làm trơn bằng giá trị trung bình, biên, hoặc trung vị của bin.
- *Regression*: làm khớp dữ liệu vào hàm hồi quy để làm trơn.
- *Clustering/Outlier detection*: phát hiện và loại bỏ điểm ngoại lai bằng phân cụm.
- **Data cleaning as a process**: phát hiện sai lệch (discrepancy detection) + chuyển đổi dữ liệu (data transformation).

### 3. Tích hợp dữ liệu (Data Integration)

- Kết hợp dữ liệu từ nhiều nguồn (CSDL, file, kho dữ liệu) thành một kho thống nhất.
- Vấn đề: **Entity identification problem** (cùng một thực thể, tên thuộc tính khác nhau), **dư thừa dữ liệu (redundancy)** – dùng **hệ số tương quan (correlation coefficient)**, **Chi-square test** để phát hiện.
- **Phát hiện và xử lý mâu thuẫn giá trị dữ liệu (data value conflict)**.

### 4. Chuyển đổi dữ liệu (Data Transformation)

- **Chuẩn hóa (Normalization)**:
- *Min-max normalization*: đưa giá trị về khoảng \[0,1\] (hoặc khoảng tùy chọn).
- *Z-score normalization*: (x − mean) / độ lệch chuẩn.
- *Decimal scaling*: dịch dấu phẩy thập phân.
- **Rời rạc hóa (Discretization)**: chuyển thuộc tính liên tục thành các khoảng/danh mục (binning, phân cụm, dựa trên entropy...).
- **Tạo thuộc tính mới (Attribute/feature construction)**.

### 5. Giảm kích thước dữ liệu (Data Reduction)

- **Giảm chiều (Dimensionality reduction)**: PCA (Principal Component Analysis), lựa chọn tập con thuộc tính (attribute subset selection – stepwise forward/backward selection).
- **Giảm số lượng (Numerosity reduction)**:
- *Phương pháp tham số*: hồi quy, mô hình log-linear.
- *Phương pháp phi tham số*: histogram, clustering, sampling (lấy mẫu: SRS, cluster sampling, stratified sampling), data cube aggregation.
- **Nén dữ liệu (Data compression)**: wavelet transform, PCA.

### Công thức cần nhớ

- Min-max: `v' = (v - min) / (max - min) * (new_max - new_min) + new_min`
- Z-score: `v' = (v - mean) / std_dev`

### Câu hỏi ôn tập gợi ý

**Bài tập mẫu (có lời giải):**

*Đề bài:* Cho dãy giá (đơn vị: nghìn đồng) đã sắp xếp: 4, 8, 9, 15, 21, 21, 24, 25, 26, 28, 29, 34. (a) Hãy phân chia thành 3 bin theo phương pháp equal-depth (độ sâu bằng nhau) và làm trơn bằng giá trị trung bình (bin means). (b) Cho thêm một giá trị x = 73 (nghìn đồng) thuộc một thuộc tính khác có min = 12, max = 98. Hãy chuẩn hóa x theo min-max về khoảng \[0,1\].

*Lời giải:*

(a) Chia 12 giá trị thành 3 bin, mỗi bin 4 giá trị (equal-depth):

- Bin 1: 4, 8, 9, 15 → trung bình = (4+8+9+15)/4 = 9 → làm trơn: 9, 9, 9, 9
- Bin 2: 21, 21, 24, 25 → trung bình = (21+21+24+25)/4 = 22.75 ≈ 23 → làm trơn: 23, 23, 23, 23
- Bin 3: 26, 28, 29, 34 → trung bình = (26+28+29+34)/4 = 29.25 ≈ 29 → làm trơn: 29, 29, 29, 29

(b) Min-max normalization: `v' = (v - min)/(max - min) = (73 - 12)/(98 - 12) = 61/86 ≈ 0.709`

Vậy x = 73 sau chuẩn hóa min-max xấp xỉ **0.709**.

- So sánh các phương pháp xử lý giá trị thiếu.
- Giải thích kỹ thuật binning để làm trơn dữ liệu nhiễu, cho ví dụ số liệu cụ thể.
- Áp dụng min-max và z-score normalization trên một tập số liệu cho trước.
- Phân biệt dimensionality reduction và numerosity reduction.

---

## Chương 3. Khai phá luật kết hợp (Association Rule Mining)

### 1. Khái niệm cơ bản

- **Itemset**: tập hợp các item.
- **k-itemset**: itemset có k phần tử.
- **Support (độ hỗ trợ)**: `support(X) = số giao dịch chứa X / tổng số giao dịch`.
- **Confidence (độ tin cậy)** của luật X → Y: `confidence(X→Y) = support(X ∪ Y) / support(X)`.
- **Frequent itemset**: itemset có support ≥ ngưỡng tối thiểu (min\_sup).
- **Strong association rule**: luật có support ≥ min\_sup VÀ confidence ≥ min\_conf.
- **Tính chất Apriori (Downward closure / Anti-monotone property)**: mọi tập con khác rỗng của một frequent itemset cũng phải là frequent itemset.

### 2. Thuật toán Apriori

**Các bước chính**:

1. Quét CSDL lần 1 → tìm tập các 1-itemset phổ biến L1.
2. Lặp lại với k = 2, 3, ...:

- **Join step**: kết hợp Lk-1 với chính nó để sinh ứng viên Ck.
- **Prune step**: loại bỏ ứng viên trong Ck có tập con (k-1)-itemset không nằm trong Lk-1 (áp dụng tính chất Apriori).
- Quét CSDL, tính support cho từng ứng viên trong Ck → giữ lại các itemset có support ≥ min\_sup → Lk.

3. Dừng khi Lk rỗng. Kết quả = hợp của tất cả Lk.
4. **Sinh luật kết hợp**: với mỗi frequent itemset, sinh tất cả các luật con và kiểm tra điều kiện confidence ≥ min\_conf.

**Nhược điểm của Apriori**: phải quét CSDL nhiều lần, số lượng ứng viên sinh ra có thể rất lớn (tốn bộ nhớ và thời gian tính support).

### 3. Thuật toán FP-Growth (Frequent Pattern Growth)

- Ý tưởng: tránh sinh ứng viên (candidate generation), chỉ quét CSDL **2 lần**.
- **Bước 1**: Quét CSDL lần 1, tính support từng item, sắp xếp giảm dần → danh sách F-list.
- **Bước 2**: Quét CSDL lần 2, xây dựng **FP-tree (Frequent Pattern Tree)**: mỗi giao dịch được chèn vào cây theo thứ tự item giảm dần theo support, các nhánh chung được gộp (dùng con trỏ đếm).
- **Bước 3**: Khai thác FP-tree bằng phương pháp **chia để trị (divide-and-conquer)**: với mỗi item (bắt đầu từ item có support thấp nhất trong header table), xây dựng **conditional pattern base** rồi dựng **conditional FP-tree**, đệ quy tìm frequent itemset.
- **Ưu điểm so với Apriori**: không sinh candidate, chỉ quét dữ liệu 2 lần → hiệu quả hơn nhiều với CSDL lớn và dày đặc.

### Câu hỏi ôn tập gợi ý

**Bài tập mẫu (có lời giải):**

*Đề bài:* Cho CSDL giao dịch sau, với min\_sup = 2 (2 giao dịch):

| TID | Items |
| --- | --- |
| T10 | A, C, D |
| T20 | B, C, E |
| T30 | A, B, C, E |
| T40 | B, E |

Hãy áp dụng thuật toán Apriori để tìm tất cả các frequent itemset.

*Lời giải:*

**Vòng 1 — C1 và L1** (đếm support từng item): `{A}:2, {B}:3, {C}:3, {D}:1, {E}:3` Loại {D} vì support = 1 < 2 → `L1 = {A, B, C, E}`

**Vòng 2 — C2 (kết hợp L1 với L1) và L2:**

- {A,B}: chỉ xuất hiện ở T30 → support = 1 (loại)
- {A,C}: T10, T30 → support = 2 ✓
- {A,E}: chỉ T30 → support = 1 (loại)
- {B,C}: T20, T30 → support = 2 ✓
- {B,E}: T20, T30, T40 → support = 3 ✓
- {C,E}: T20, T30 → support = 2 ✓

`L2 = {A,C}:2, {B,C}:2, {B,E}:3, {C,E}:2`

**Vòng 3 — C3 và L3:** Kết hợp các cặp trong L2 có chung tiền tố: từ {B,C} và {B,E} sinh ứng viên {B,C,E}; kiểm tra tập con {C,E} đã có trong L2 → hợp lệ (không bị prune). (Ứng viên {A,C,E} không được sinh vì {A,E} không nằm trong L2.)

Đếm support {B,C,E}: xuất hiện ở T20 và T30 → support = 2 ✓

`L3 = {B,C,E}: 2`

**Vòng 4:** Không thể sinh ứng viên 4-itemset mới → dừng thuật toán.

**Kết quả cuối cùng:** Tất cả frequent itemset = L1 ∪ L2 ∪ L3 = `{A},{B},{C},{E},{A,C},{B,C},{B,E},{C,E},{B,C,E}`

**Sinh luật kết hợp từ {B,C,E} (support = 2/4 = 50%):**

- `B,C → E`: confidence = sup{B,C,E}/sup{B,C} = 2/2 = **100%**
- `B,E → C`: confidence = sup{B,C,E}/sup{B,E} = 2/3 ≈ **66.7%**
- `C,E → B`: confidence = sup{B,C,E}/sup{C,E} = 2/2 = **100%**

Nếu min\_conf = 70%, các luật mạnh (strong rules) là: `B,C → E` và `C,E → B`.

- Cho một CSDL giao dịch cụ thể, tính support/confidence, áp dụng thuật toán Apriori từng bước (sinh C1, L1, C2, L2...).
- Cho cùng CSDL đó, xây dựng FP-tree và trình bày quá trình khai thác conditional FP-tree.
- So sánh ưu nhược điểm Apriori và FP-Growth.
- Từ tập frequent itemset cho trước, sinh các luật kết hợp mạnh (strong rules).

---

## Chương 4. Phân lớp dữ liệu (Classification)

### 1. Khái niệm cơ bản

- Phân lớp là kỹ thuật học có giám sát (supervised learning): dự đoán nhãn phân loại (categorical label) của đối tượng mới dựa trên tập dữ liệu huấn luyện đã có nhãn.
- Quy trình gồm 2 bước: **(1) Xây dựng mô hình (learning/training)** từ tập huấn luyện (training set); **(2) Sử dụng mô hình** để phân lớp dữ liệu mới, đánh giá trên **tập kiểm tra (test set)** độc lập.
- Phân biệt **Classification** (dự đoán nhãn rời rạc) với **Regression/Prediction** (dự đoán giá trị liên tục).

### 2. Các độ đo và phương pháp đánh giá mô hình

- **Confusion matrix (ma trận nhầm lẫn)**: TP (True Positive), TN, FP, FN.
- **Accuracy (độ chính xác)** = (TP + TN) / (TP + TN + FP + FN)
- **Error rate** = 1 − Accuracy
- **Precision** = TP / (TP + FP)
- **Recall (Sensitivity)** = TP / (TP + FN)
- **F1-score** = 2 × (Precision × Recall) / (Precision + Recall)
- **Phương pháp đánh giá**: holdout method, k-fold cross-validation, bootstrap.
- Vấn đề **overfitting** (quá khớp) và **underfitting**.

### 3. Naïve Bayes

- Dựa trên **định lý Bayes**: `P(C|X) = P(X|C) × P(C) / P(X)`
- Giả định **độc lập có điều kiện (class-conditional independence)** giữa các thuộc tính → `P(X|C) = ∏ P(xi|C)`.
- Quy trình: tính P(C) cho mỗi lớp, tính P(xi|C) cho từng thuộc tính, nhân lại, chọn lớp có P(C|X) lớn nhất (MAP – Maximum A Posteriori).
- Xử lý thuộc tính liên tục: giả định phân phối Gauss (Normal distribution).
- **Laplace smoothing**: tránh xác suất bằng 0 khi một giá trị thuộc tính chưa xuất hiện trong tập huấn luyện của một lớp.
- Ưu điểm: đơn giản, nhanh, hiệu quả với dữ liệu lớn; Nhược điểm: giả định độc lập thường không đúng trong thực tế.

### 4. Cây quyết định (Decision Tree)

- Cấu trúc cây: node gốc, node trong (kiểm tra thuộc tính), nhánh (giá trị thuộc tính), node lá (nhãn lớp).
- **Thuật toán xây dựng cây (ví dụ ID3/C4.5/CART)** theo chiến lược tham lam (greedy), đệ quy chia để trị (divide-and-conquer, top-down).
- **Độ đo chọn thuộc tính phân chia (attribute selection measures)**:
- *Information Gain (ID3)*: dựa trên **Entropy**. `Entropy(D) = −Σ pi log2(pi)`; `Gain(A) = Entropy(D) − Σ (|Dj|/|D|) × Entropy(Dj)`.
- *Gain Ratio (C4.5)*: khắc phục thiên vị của Information Gain đối với thuộc tính có nhiều giá trị: `GainRatio(A) = Gain(A) / SplitInfo(A)`.
- *Gini Index (CART)*: `Gini(D) = 1 − Σ pi²`; chọn thuộc tính có Gini giảm nhiều nhất sau khi phân chia.
- **Điều kiện dừng**: tất cả mẫu tại node thuộc cùng một lớp, hết thuộc tính để phân chia, hoặc tập mẫu rỗng.
- **Cắt tỉa cây (Tree pruning)**: *pre-pruning* (dừng sớm) và *post-pruning* (cắt tỉa sau khi xây xong) nhằm tránh overfitting.

### Câu hỏi ôn tập gợi ý

**Bài tập mẫu (có lời giải):**

*Đề bài:* Cho tập dữ liệu huấn luyện gồm 10 sinh viên với 2 thuộc tính dự đoán kết quả thi (Đậu/Rớt):

| SV | Giờ tự học | Tham dự lớp | Kết quả |
| --- | --- | --- | --- |
| 1 | Cao | Có | Đậu |
| 2 | Cao | Không | Đậu |
| 3 | Thấp | Có | Đậu |
| 4 | Thấp | Không | Rớt |
| 5 | Cao | Có | Đậu |
| 6 | Thấp | Không | Rớt |
| 7 | Cao | Không | Rớt |
| 8 | Thấp | Có | Đậu |
| 9 | Cao | Có | Đậu |
| 10 | Thấp | Không | Rớt |

Hãy tính Entropy(D), Information Gain của từng thuộc tính, và cho biết thuộc tính nào nên được chọn làm node gốc theo ID3.

*Lời giải:*

**Entropy toàn tập D** (6 Đậu, 4 Rớt trên 10 SV): `Entropy(D) = −(6/10)log2(6/10) − (4/10)log2(4/10) ≈ 0.442 + 0.529 = 0.971`

**Tách theo "Giờ tự học" (Cao/Thấp):**

- Cao (5 SV: #1,2,5,7,9) → 4 Đậu, 1 Rớt → Entropy ≈ 0.722
- Thấp (5 SV: #3,4,6,8,10) → 2 Đậu, 3 Rớt → Entropy ≈ 0.971
- Entropy có trọng số = (5/10)(0.722) + (5/10)(0.971) ≈ 0.846
- `Gain(Giờ tự học) = 0.971 − 0.846 ≈ 0.125`

**Tách theo "Tham dự lớp" (Có/Không):**

- Có (5 SV: #1,3,5,8,9) → 5 Đậu, 0 Rớt → Entropy = 0 (tập thuần nhất)
- Không (5 SV: #2,4,6,7,10) → 1 Đậu, 4 Rớt → Entropy ≈ 0.722
- Entropy có trọng số = (5/10)(0) + (5/10)(0.722) ≈ 0.361
- `Gain(Tham dự lớp) = 0.971 − 0.361 ≈ 0.610`

**Kết luận:** Vì Gain(Tham dự lớp) ≈ 0.610 > Gain(Giờ tự học) ≈ 0.125, thuộc tính **"Tham dự lớp"** được chọn làm node gốc theo ID3 (Information Gain).

**Kiểm tra bằng Gini Index** (cho thuộc tính "Tham dự lớp"):

- `Gini(D) = 1 − (0.6² + 0.4²) = 1 − 0.52 = 0.48`
- `Gini(Có) = 1 − (1² + 0²) = 0`
- `Gini(Không) = 1 − (0.2² + 0.8²) = 1 − 0.68 = 0.32`
- Gini có trọng số sau khi tách = (5/10)(0) + (5/10)(0.32) = 0.16
- Độ giảm Gini = 0.48 − 0.16 = **0.32** (mức giảm lớn → xác nhận đây là thuộc tính phân chia tốt, cùng kết luận với Information Gain).

* Cho một tập dữ liệu huấn luyện nhỏ, áp dụng Naïve Bayes để phân lớp một mẫu mới (tính toán xác suất cụ thể).
* Cho một tập dữ liệu, tính Entropy, Information Gain cho từng thuộc tính, xây dựng cây quyết định theo ID3.
* Tính Gini Index và so sánh với Information Gain trên cùng một ví dụ.
* Cho một confusion matrix, tính Accuracy, Precision, Recall, F1-score.

---

## Chương 5. Phân cụm dữ liệu (Clustering)

### 1. Khái niệm cơ bản

- Phân cụm là kỹ thuật học không giám sát (unsupervised learning): nhóm các đối tượng thành các **cụm (cluster)** sao cho đối tượng trong cùng cụm **tương đồng (similar)** với nhau và khác biệt với đối tượng ở cụm khác.
- Không có nhãn lớp cho trước (khác với Classification).
- Tiêu chí đánh giá: **intra-cluster similarity cao** (các điểm trong cùng cụm gần nhau), **inter-cluster similarity thấp** (các cụm khác nhau cách xa nhau).

### 2. Các độ đo tương tự/khoảng cách thường dùng

- **Khoảng cách Euclidean**: `d(x,y) = √(Σ(xi − yi)²)`
- **Khoảng cách Manhattan**: `d(x,y) = Σ|xi − yi|`
- **Khoảng cách Minkowski** (tổng quát của Euclidean và Manhattan).
- Đối với dữ liệu nhị phân/định danh: hệ số Jaccard, hệ số đối sánh đơn giản (simple matching).
- Đối với dữ liệu hỗn hợp: công thức khoảng cách tổng quát (Gower).

### 3. Thuật toán K-Means

**Các bước**:

1. Chọn ngẫu nhiên **k** đối tượng làm tâm cụm ban đầu (centroid/seed).
2. **Gán (Assign)**: mỗi đối tượng được gán vào cụm có tâm gần nó nhất (theo khoảng cách Euclidean).
3. **Cập nhật (Update)**: tính lại tâm cụm = giá trị trung bình (mean) của các đối tượng trong cụm.
4. Lặp lại bước 2–3 cho đến khi tâm cụm không đổi (hội tụ) hoặc đạt số vòng lặp tối đa.

- **Hàm mục tiêu**: cực tiểu hóa tổng bình phương khoảng cách trong cụm (SSE – Sum of Squared Errors).
- **Ưu điểm**: đơn giản, hội tụ nhanh. **Nhược điểm**: cần biết trước k, nhạy cảm với tâm khởi tạo và điểm ngoại lai (outlier), chỉ phù hợp với cụm hình cầu (convex).

### 4. Thuật toán K-Medoids (PAM – Partitioning Around Medoids)

- Tương tự K-Means nhưng tâm cụm là **một đối tượng thực tế (medoid)** trong dữ liệu thay vì giá trị trung bình → ít nhạy cảm với outlier hơn K-Means.
- **Các bước**: chọn k medoid ban đầu → gán các điểm còn lại vào medoid gần nhất → thử thay thế medoid bằng một non-medoid, tính sự thay đổi tổng chi phí (cost) → nếu cải thiện thì chấp nhận thay thế → lặp đến khi hội tụ.
- Chi phí tính toán cao hơn K-Means (do phải thử hoán đổi).

### 5. So sánh và các hướng mở rộng

- So sánh K-Means vs K-Medoids: độ nhạy với outlier, độ phức tạp tính toán.
- (Nếu đề cương lớp có đề cập) Các hướng tiếp cận khác: phân cụm phân cấp (hierarchical: agglomerative/divisive), phân cụm dựa trên mật độ (DBSCAN) — nên hỏi giảng viên phạm vi thi chính xác.

### Câu hỏi ôn tập gợi ý

**Bài tập mẫu (có lời giải):**

*Đề bài:* Cho 6 điểm dữ liệu 2 chiều: A(2,3), B(2,5), C(8,8), D(8,6), E(1,2), F(9,9). Áp dụng K-Means với k = 2, chọn tâm cụm ban đầu là A(2,3) và C(8,8). Thực hiện 2 vòng lặp và cho biết kết quả phân cụm cuối cùng.

*Lời giải:*

**Vòng lặp 1 — Gán điểm vào cụm gần nhất (khoảng cách Euclidean):**

- B(2,5): d đến A = √(0+4) = 2; d đến C = √(36+9) ≈ 6.71 → gán vào cụm A
- D(8,6): d đến A ≈ 6.71; d đến C = √(0+4) = 2 → gán vào cụm C
- E(1,2): d đến A = √(1+1) ≈ 1.41; d đến C ≈ 9.22 → gán vào cụm A
- F(9,9): d đến A ≈ 9.22; d đến C = √(1+1) ≈ 1.41 → gán vào cụm C

Sau vòng 1: **Cụm 1 = {A, B, E}**, **Cụm 2 = {C, D, F}**

**Cập nhật tâm cụm (centroid = trung bình tọa độ):**

- Tâm cụm 1 mới = ((2+2+1)/3, (3+5+2)/3) = (1.67, 3.33)
- Tâm cụm 2 mới = ((8+8+9)/3, (8+6+9)/3) = (8.33, 7.67)

**Vòng lặp 2 — Gán lại với tâm mới:** Tính lại khoảng cách từng điểm đến 2 tâm mới; do nhóm {A,B,E} nằm ở góc dưới-trái và nhóm {C,D,F} nằm ở góc trên-phải tách biệt rõ ràng, mọi điểm vẫn được gán về đúng cụm cũ.

**Kết quả hội tụ:** Thuật toán dừng vì tâm cụm không đổi:

- **Cụm 1 (tâm ≈ (1.67, 3.33))**: {A, B, E}
- **Cụm 2 (tâm ≈ (8.33, 7.67))**: {C, D, F}

* Cho tập điểm dữ liệu 2 chiều và k=2 hoặc k=3, thực hiện thủ công thuật toán K-Means qua 2–3 vòng lặp (tính khoảng cách, gán cụm, cập nhật tâm).
* Trình bày sự khác biệt giữa K-Means và K-Medoids, khi nào nên dùng K-Medoids.
* Giải thích vì sao cần chuẩn hóa dữ liệu trước khi phân cụm.

---

## Gợi ý phương pháp ôn tập chung

1. **Nắm vững định nghĩa và công thức** của từng chương (support/confidence, entropy/gini, các loại khoảng cách...).
2. **Luyện tập tính toán tay** trên các ví dụ số liệu nhỏ (Apriori, FP-tree, Naïve Bayes, cây quyết định, K-Means) — đây thường là dạng bài tập lớn trong đề thi.
3. **So sánh các thuật toán cùng nhóm bài toán** (Apriori vs FP-Growth; K-Means vs K-Medoids; Information Gain vs Gini Index) để trả lời tốt câu hỏi lý thuyết dạng so sánh.
4. Đối chiếu nội dung với các chương tương ứng trong sách *Data Mining: Concepts and Techniques* (Han, Pei, Tong) để đọc sâu hơn phần lý thuyết và ví dụ minh họa.
5. Tự đặt câu hỏi dạng "tại sao" (vd: tại sao cần tiêu chuẩn Apriori, tại sao Naïve Bayes dùng Laplace smoothing) để kiểm tra mức hiểu bản chất, không chỉ học thuộc công thức.
