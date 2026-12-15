# Hướng Dẫn & Phân Công Nhiệm Vụ Nhóm 3 Người (Bám Sát Slides Môn Học)

> Tài liệu này giải thích dễ hiểu toàn bộ bài toán và chia việc tách biệt cho 3 người theo đúng nội dung **Slides Học máy cơ bản**.

---

## 1. Hiểu nhanh bài toán của nhóm trong 2 phút

### Chúng ta đang làm cái gì?
Nhóm cần viết một chương trình Python giúp máy tính **tự dự đoán xem một chiếc xe có đáng mua hay không** dựa trên 6 đặc điểm của chiếc xe đó.

Mở file `On_thi/archive/car_evaluation.csv`, bạn sẽ thấy 1.728 dòng (không có dòng tiêu đề cột), mỗi dòng trông như sau:
```text
vhigh,vhigh,2,2,small,low,unacc
```
Ý nghĩa từng cột:
1. `buying` (giá mua): `vhigh`, `high`, `med`, `low`
2. `maint` (chi phí bảo dưỡng): `vhigh`, `high`, `med`, `low`
3. `doors` (số cửa): `2`, `3`, `4`, `5more`
4. `persons` (số người chở được): `2`, `4`, `more`
5. `lug_boot` (cốp xe): `small`, `med`, `big`
6. `safety` (độ an toàn): `low`, `med`, `high`
7. **Nhãn cần dự đoán (`class`)**:
   - `unacc`: Không chấp nhận được
   - `acc`: Chấp nhận được
   - `good`: Tốt
   - `vgood`: Rất tốt

### Quy tắc bắt buộc khi đi thi
- **Tự code thuật toán bằng tay:** Không dùng hàm có sẵn như `DecisionTreeClassifier` hay `CategoricalNB` của thư viện `sklearn`. Nhóm tự viết logic tính toán bằng Python thuần (có thể dùng các thư viện cơ bản như `csv`, `math`, `random`, `collections`).
- **Dùng ít nhất 2 thuật toán đã học:** Nhóm chọn **ID3** và **Naïve Bayes** (2 thuật toán dễ nhất và hợp nhất với dữ liệu dạng chữ như bài này).
- **1 máy mang đi thi:** Toàn bộ code nằm gọn trên 1 máy.
- **Không được dùng comment trong code:** Trước khi thi phải xóa sạch mọi dòng `# ...` và `"""..."""` trong tất cả file `.py`. Vì vậy hãy đặt tên hàm và tên biến thật dễ hiểu.

---

## 2. Cấu trúc code chung (Tách biệt rõ từng người)

```text
project/
├── data/
│   └── car_evaluation.csv
├── data_processing.py      # Thành viên 1: Đọc dữ liệu, kiểm tra & chia tập
├── feature_engineering.py  # Thành viên 1: Tạo/gộp đặc trưng
├── metrics.py              # Thành viên 1: Các công thức chấm điểm mô hình
├── main.py                 # Thành viên 1: Ghép chạy toàn bộ & in bảng so sánh
├── id3.py                  # Thành viên 2: Thuật toán cây quyết định ID3
└── naive_bayes.py          # Thành viên 3: Thuật toán Naïve Bayes
```

### Quy ước giao diện hàm (Để ghép code không bị lỗi)
Để TV2 và TV3 code độc lập với TV1, cả nhóm thống nhất trước định dạng dữ liệu:
- `X`: danh sách các chiếc xe, mỗi xe là 1 dictionary dạng `{'buying': 'vhigh', 'maint': 'vhigh', ...}` (tên key tự động thích ứng nếu TV1 thêm/đổi cột khi Feature Engineering).
- `y`: danh sách nhãn tương ứng, ví dụ `['unacc', 'acc', ...]`.
- Cả 2 lớp mô hình (`ID3Classifier` ở `id3.py` và `NaiveBayesClassifier` ở `naive_bayes.py`) đều phải có đúng 2 hàm:
  - `fit(X_train, y_train)`: Cho mô hình "học" từ dữ liệu luyện tập.
  - `predict(X_test)`: Đưa dữ liệu mới vào để mô hình đoán ra danh sách nhãn.

---

## 3. Nhiệm vụ chi tiết từng thành viên

### Thành viên 1: Phân tích dữ liệu, Xử lý dữ liệu, Xử lý đặc trưng & Đánh giá kết quả
**File phụ trách:** `data_processing.py`, `feature_engineering.py`, `metrics.py`, `main.py`

#### Công việc cụ thể
1. **Đọc & kiểm tra chất lượng dữ liệu (`data_processing.py` - L1, L2):**
   - File `car_evaluation.csv` không có dòng tiêu đề, nên bạn tự gắn tên 6 cột đặc trưng (`buying`, `maint`, `doors`, `persons`, `lug_boot`, `safety`) và cột `class`.
   - Kiểm tra xem có ô nào bị trống (`missing values`) hoặc có chữ nào viết sai khác với mô tả (`noise`) không.
   - **Phân tích phân bố lớp (`Class distribution` & `Data imbalance`):** Đếm số lượng và tỷ lệ % của 4 nhãn `unacc`, `acc`, `good`, `vgood`. Bạn sẽ thấy `unacc` chiếm đa số (~70%), còn `good` và `vgood` rất ít -> đây là hiện tượng **mất cân bằng dữ liệu (`Data imbalance`)**.
2. **Chia dữ liệu bằng `Hold-out` + `Stratified sampling` (`data_processing.py` - L1, L2):**
   - Chia dữ liệu thành 3 tập **`Train` (70%) / `Validation` (15%) / `Test` (15%)**:
     - `Train`: Dùng để mô hình học.
     - `Validation`: Dùng để thử nghiệm chỉnh tham số (TV2 thử cắt tỉa cây, TV3 thử chỉnh tham số `m`) mà không làm lộ đề thi.
     - `Test`: Đề thi thật, chỉ dùng 1 lần cuối để chấm điểm khách quan.
   - Dùng **`Stratified sampling`** (lấy mẫu phân tầng): gom từng nhóm nhãn riêng (`unacc`, `acc`, `good`, `vgood`), mỗi nhóm đều cắt đúng tỷ lệ 70% - 15% - 15% rồi gộp lại, giúp các lớp hiếm không bị thiếu ở tập `Validation` hay `Test`.
3. **Xử lý đặc trưng (`feature_engineering.py` - L1, L2):**
   - Dựa vào hiểu biết bài toán (`Domain Knowledge`) và cấu trúc gợi ý trong đề (`PRICE` gồm `buying` + `maint`; `COMFORT` gồm `doors` + `persons` + `lug_boot`), viết hàm thử nghiệm 2 kỹ thuật trong slide L2:
     - **Tạo đặc trưng mới từ đặc trưng gốc (*create a new feature from a root feature*):** Ví dụ tạo cột mới `price_pair = buying + "_" + maint`.
     - **Gộp nhóm giá trị (*group features with few values into a generic attribute*):** Ví dụ với cột `buying`, thử gộp `vhigh` và `high` thành `expensive`; hoặc cột `doors` gộp `4` và `5more` thành `many_doors`.
4. **Xây dựng bộ đo đánh giá (`metrics.py` - L2):**
   - Do dữ liệu mất cân bằng (`unacc` chiếm ~70%), nếu mô hình đoán tất cả là `unacc` thì `Accuracy` vẫn đạt 70% dù không đoán đúng xe `good`/`vgood` nào. Vì vậy cần tự viết đủ các chỉ số:
     - **`Accuracy`:** Số xe đoán đúng / Tổng số xe kiểm tra.
     - **`Confusion Matrix`:** Bảng đếm `TP`, `TN`, `FP`, `FN` cho từng lớp.
     - **`Precision`, `Recall`, `F1`** cho từng lớp:
       - `Precision` $= \frac{TP}{TP + FP}$ (Trong các xe đoán là $c$, bao nhiêu % đúng thật).
       - `Recall` $= \frac{TP}{TP + FN}$ (Trong các xe thực tế là $c$, tìm ra được bao nhiêu %).
       - `F1` $= \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ (Trung bình điều hòa, chỉ cao khi cả 2 cùng cao).
     - **`Macro-averaging` & `Micro-averaging`:** Nhấn mạnh **`Macro-averaging`** (trung bình cộng F1 của cả 4 lớp, coi trọng lớp hiếm ngang lớp đông).
5. **Ghép chạy tổng hợp (`main.py`):**
   - Kết nối toàn bộ pipeline: chạy **ID3** và **Naïve Bayes** trên 2 kịch bản (dữ liệu gốc vs dữ liệu sau `Feature Engineering`), in bảng so sánh kết quả.

#### Khi thầy cô hỏi, bạn cần trả lời được:
- Tập `Validation` khác gì tập `Test`? Tại sao dùng `Stratified sampling`?
- `Feature Engineering` đã tạo/gộp đặc trưng gì và kết quả thay đổi ra sao?
- Tại sao bài này cần xem `Macro-F1` thay vì chỉ nhìn `Accuracy`?
- Hiểu tổng quan cách hoạt động của 2 mô hình để giải thích bảng so sánh kết quả.

---

### Thành viên 2: Tự triển khai thuật toán ID3 (`id3.py`)

#### Bạn cần làm gì và tại sao?
- *ID3 hoạt động như thế nào?* Giống trò chơi hỏi đáp 20 câu hỏi. Ở mỗi bước, ID3 chọn ra **1 câu hỏi (1 thuộc tính) phân loại rõ ràng nhất** để chia dữ liệu thành các nhánh nhỏ hơn, lặp lại cho đến khi tất cả xe trong nhánh đều cùng 1 nhãn.
- **Các hàm bạn cần tự viết trong `id3.py` (`ID3Classifier` - L3):**
  1. **`entropy(y)` (Độ hỗn loạn):**
     - Nếu 1 nhóm toàn xe `unacc` (100% giống nhau) -> hỗn loạn bằng `0`. Nếu các nhãn trộn lẫn đều nhau -> Entropy cao.
     - Công thức: $Entropy(S) = \sum_{i=1}^{k} -p_i \log_2(p_i)$ (với $p_i$ là tỷ lệ số xe thuộc lớp $i$, quy ước $0 \log_2 0 = 0$).
  2. **`information_gain(X, y, attr)` (Độ giảm hỗn loạn - viết tắt IG):**
     - Đo xem nếu chia dữ liệu theo thuộc tính `attr` (ví dụ chia theo `safety` thành 3 nhánh `low`, `med`, `high`) thì độ hỗn loạn giảm đi được bao nhiêu.
     - Công thức: $IG(S, A) = Entropy(S) - \sum_{v} \frac{|S_v|}{|S|} Entropy(S_v)$.
     - Thuộc tính nào có `IG` cao nhất sẽ được chọn làm nút chia tiếp theo.
  3. **`fit(X, y)` (Xây cây đệ quy):**
     - Nếu tất cả xe ở nút hiện tại cùng 1 nhãn -> dừng, tạo **nút lá** mang nhãn đó.
     - Nếu không còn thuộc tính nào để chia -> dừng, lấy nhãn xuất hiện nhiều nhất (`Majority_Class_Label`).
     - Chọn thuộc tính `A` có `IG` cao nhất. Với mỗi giá trị `v` của `A`, lọc ra tập con $S_v$. Nếu $S_v$ rỗng -> tạo nút lá mang `Majority_Class_Label` của nút cha; ngược lại gọi đệ quy tiếp với các thuộc tính còn lại.
  4. **`predict(X)`:** Cho từng chiếc xe đi từ gốc cây xuống lá theo đúng giá trị thuộc tính của nó. (Nếu gặp giá trị lạ chưa từng có lúc học thì trả về nhãn phổ biến nhất của nút đang đứng).
- **Chống học vẹt (`Overfitting Solving` - L3):**
  - *Học vẹt (`Overfitting`) là gì?* Là cây chia nhánh quá chi tiết, thuộc lòng 100% tập `Train` nhưng ra gặp xe mới ở tập `Test` lại đoán sai.
  - Bạn cài đặt ít nhất 1 trong 2 cách trong slide L3:
    - **Dừng học sớm (`Early stopping`):** Nếu số xe ở nút quá ít hoặc `IG` tăng thêm quá bé thì dừng luôn, không chia tiếp.
    - **Cắt tỉa cây (`Reduced-error pruning`):** Xây cây đầy đủ trước, sau đó duyệt từng nút trên cây: thử cắt bỏ nhánh con của nút đó (biến thành nút lá), nếu độ chính xác trên tập **`Validation`** không bị giảm đi thì giữ nguyên việc cắt bỏ đó.
- **Phối hợp đọc hiểu kết quả (sau khi TV1 chạy `main.py`):**
  - Xem bảng kết quả của ID3 trước/sau khi chống overfitting và trước/sau khi TV1 áp dụng `Feature Engineering` để tự giải thích được lý do tăng/giảm điểm.

#### Khi thầy cô hỏi, bạn cần trả lời được:
- `Entropy` và `Information Gain` dùng để làm gì? Tại sao ID3 dễ thiên vị thuộc tính có nhiều giá trị?
- Nếu một nhánh bị rỗng (`Training_Set_v == ∅`) hoặc hết thuộc tính mà nhãn vẫn lẫn lộn thì ID3 xử lý sao?
- `Overfitting` là gì và nhóm chống overfitting cho ID3 bằng cách nào (`Early stopping` hay `Reduced-error pruning`)?
- Dữ liệu `car_evaluation` và `Feature Engineering` ảnh hưởng thế nào đến cây ID3 của bạn?

---

### Thành viên 3: Tự triển khai thuật toán Naïve Bayes (`naive_bayes.py`)

#### Bạn cần làm gì và tại sao?
- *Naïve Bayes hoạt động như thế nào?* Dựa vào xác suất thống kê. Khi có một chiếc xe mới, mô hình tính xem xác suất chiếc xe đó rơi vào từng nhóm `unacc`, `acc`, `good`, `vgood` là bao nhiêu, nhóm nào có xác suất cao nhất thì chọn (**MAP - Maximum a Posteriori**).
- Từ "Naïve" (ngây thơ) nghĩa là mô hình **giả sử các thuộc tính độc lập có điều kiện với nhau** (ví dụ: coi như `safety` và `buying` không ảnh hưởng lẫn nhau khi đã biết nhãn lớp). Nhờ giả định này, ta chỉ cần đếm tần suất từng thuộc tính riêng lẻ thay vì đếm tổ hợp.
- **Các bước tự viết trong `naive_bayes.py` (`NaiveBayesClassifier` - L4):**
  1. **Tính xác suất tiên nghiệm (`Prior probability`) $P(c_i)$ trong `fit`:**
     - Là tỷ lệ xuất hiện của mỗi nhãn trong tập `Train` (ví dụ: số xe `unacc` / tổng số xe `Train`).
  2. **Tính xác suất có điều kiện $P(z_j \mid c_i)$ bằng công thức `m-estimate` trong `fit`:**
     - Nếu tính đếm bình thường: trong tập `Train` lỡ không có chiếc xe `vgood` nào có `safety = low`, xác suất $P(\text{safety=low} \mid \text{vgood}) = 0$. Khi nhân các xác suất lại, cả phép nhân thành `0` luôn, làm mất tác dụng các thuộc tính khác.
     - Slide L4 giải quyết bằng công thức **m-estimate**:
       $$P(z_j \mid c_i) = \frac{n(c_i, z_j) + m \cdot p}{n(c_i) + m}$$
       Trong đó:
       - $n(c_i)$: tổng số xe mang nhãn $c_i$ trong tập `Train`.
       - $n(c_i, z_j)$: số xe mang nhãn $c_i$ mà có giá trị thuộc tính $z_j$.
       - $p = \frac{1}{k}$ với $k$ là số giá trị có thể có của thuộc tính đó (ví dụ `safety` có 3 giá trị `low, med, high` $\Rightarrow p = 1/3$).
       - $m$: trọng số tự chọn (thử nghiệm $m = 1, 2, 3...$ trên tập `Validation` để chọn giá trị tốt nhất).
  3. **Dùng hàm `log` khi dự đoán (`predict`):**
     - Khi nhân nhiều số nhỏ hơn 1 lại với nhau, máy tính dễ bị làm tròn thành `0` (tràn số dưới / underflow).
     - Giải pháp trong slide L4: lấy `log` rồi **cộng** thay vì nhân:
       $$\text{điểm của lớp } c_i = \log P(c_i) + \sum_{j=1}^{n} \log P(z_j \mid c_i)$$
     - Lớp nào có tổng điểm lớn nhất thì dự đoán xe thuộc lớp đó.
- **Phối hợp đọc hiểu kết quả (sau khi TV1 chạy `main.py`):**
  - Xem bảng kết quả của Naïve Bayes với các giá trị `m` khác nhau và trước/sau khi TV1 áp dụng `Feature Engineering` để tự giải thích được lý do tăng/giảm điểm.

#### Khi thầy cô hỏi, bạn cần trả lời được:
- Định lý Bayes, **MAP** khác gì **MLE**, và giả định độc lập có điều kiện của Naïve Bayes là gì?
- Tại sao phải dùng công thức **m-estimate** ($m, p$) và tại sao phải dùng **`log`**?
- Dữ liệu mất cân bằng (`unacc` ~70%) và `Feature Engineering` ảnh hưởng thế nào đến Naïve Bayes của bạn?

---

## 4. Lộ trình làm việc nhóm (4 bước đơn giản)

| Bước | Việc cần làm | Ai làm |
|---|---|---|
| **1** | Đọc qua file này, thống nhất format `X, y` (list of dict) và tên hàm `fit`, `predict` | Cả 3 người |
| **2** | Code độc lập hoàn toàn từng phần: TV1 (`data_processing.py`, `feature_engineering.py`, `metrics.py`), TV2 (`id3.py`), TV3 (`naive_bayes.py`) | TV1, TV2, TV3 |
| **3** | TV1 ghép vào `main.py`, chạy thử trên tập `Validation` để chỉnh tham số (`m` cho Naïve Bayes, cắt tỉa cho ID3) và thử `Feature Engineering`, chốt kết quả trên tập `Test`; cả nhóm cùng đọc hiểu kết quả | Cả 3 người |
| **4** | **Kiểm tra trước khi thi:** Xóa sạch toàn bộ comment (`#`, `"""`) trong mọi file `.py`, chạy thử lại toàn bộ trên đúng 1 máy mang đi thi | Cả 3 người |
