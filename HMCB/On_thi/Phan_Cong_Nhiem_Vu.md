# Phân Công Nhiệm Vụ Nhóm 3 Người – Đồ Án Học Máy Cơ Bản

## 1. Thông tin chung & Quy tắc bắt buộc
- **Bài toán:** Phân lớp khả năng chấp nhận xe (`unacc`, `acc`, `good`, `vgood`) trên bộ dữ liệu `On_thi/archive/car_evaluation.csv` (6 thuộc tính rời rạc: `buying`, `maint`, `doors`, `persons`, `lug_boot`, `safety`).
- **Thuật toán:** Tự triển khai bằng tay (**ID3** và **Categorical Naive Bayes**), không gọi sẵn mô hình từ `sklearn`.
- **Tiêu chí chấm điểm:** Đóng góp trong **Phân tích**, **Xử lý dữ liệu**, **Xử lý đặc trưng**, **Phát triển mô hình**.
- **Quy tắc thi (bắt buộc):**
  - Chuẩn bị **1 máy** chứa toàn bộ code backend của mô hình.
  - **Không được dùng comment trong code** (xóa sạch `# ...` và docstring `"""..."""` trước khi mang đi thi).
  - Đặt tên file, tên hàm, tên biến rõ ràng để tự đọc và giải thích được khi vấn đáp.

---

## 2. Cấu trúc thư mục & Quy ước chung (Cả nhóm thống nhất trước khi code)

### Cấu trúc thư mục dự kiến
```text
project/
├── data/
│   └── car_evaluation.csv
├── data_processing.py      # Thành viên 1
├── feature_engineering.py  # Thành viên 2 & 3 phối hợp (hoặc gộp gọn)
├── id3.py                  # Thành viên 2
├── naive_bayes.py          # Thành viên 3
├── metrics.py              # Thành viên 3
└── main.py                 # Thành viên 3 ghép chung, cả nhóm cùng test
```

### Quy ước giao diện hàm (Interface)
Để 3 người code song song rồi ghép lại chạy ngay:
- Dữ liệu truyền vào mô hình: `X` là danh sách các dòng dữ liệu (list of dict hoặc 2D list/array), `y` là danh sách nhãn tương ứng.
- Cả 2 lớp mô hình (`ID3Classifier` và `NaiveBayesClassifier`) đều phải có đủ 2 phương thức chuẩn:
  - `fit(X_train, y_train)`
  - `predict(X_test)` -> trả về danh sách nhãn dự đoán có độ dài bằng `X_test`.

---

## 3. Nhiệm vụ chi tiết từng thành viên

### Thành viên 1: Phân tích dữ liệu (EDA) & Xử lý dữ liệu
**File phụ trách:** `data_processing.py` (và phần ghi chép/biểu đồ phân tích nếu cần trình bày).

#### Công việc cụ thể
1. **Đọc & kiểm tra dữ liệu thô:**
   - Đọc `car_evaluation.csv`, gán đúng tên 6 cột đặc trưng (`buying`, `maint`, `doors`, `persons`, `lug_boot`, `safety`) và cột nhãn (`class`).
   - Kiểm tra kích thước dữ liệu, kiểu dữ liệu, giá trị bị thiếu (`missing values`), dòng trùng lặp (`duplicates`), các giá trị lạ ngoài mô tả.
2. **Phân tích dữ liệu (EDA):**
   - Thống kê số lượng và tỷ lệ % của 4 nhãn `unacc`, `acc`, `good`, `vgood` để chỉ ra tình trạng **mất cân bằng lớp (imbalanced data)**.
   - Thống kê phân bố nhãn theo từng thuộc tính (ví dụ: khi `safety = low` hoặc `persons = 2` thì tỷ lệ `unacc` là bao nhiêu).
3. **Tiền xử lý & Chia tập dữ liệu:**
   - Làm sạch dữ liệu (nếu có dòng lỗi/trùng bất thường).
   - Tự viết hàm `stratified_train_test_split(X, y, test_size=0.2, random_state=42)` chia dữ liệu theo từng lớp để đảm bảo các lớp hiếm (`good`, `vgood`) xuất hiện đúng tỷ lệ ở cả tập train và test.

#### Đầu ra cần đạt
- Hàm `load_and_clean_data(filepath)` trả về `X, y`.
- Hàm `stratified_train_test_split(X, y, test_size, random_state)` trả về `X_train, X_test, y_train, y_test`.
- Bảng số liệu EDA tóm tắt (phân bố lớp, nhận xét các đặc trưng có ảnh hưởng mạnh).

#### Nội dung cần nắm để vấn đáp
- Tại sao không dùng chia ngẫu nhiên thuần túy mà nên dùng Stratified Split?
- Đặc điểm mất cân bằng của bộ dữ liệu Car Evaluation ảnh hưởng thế nào đến đánh giá mô hình?

---

### Thành viên 2: Xử lý đặc trưng (theo hướng cấu trúc/thông tin) & Tự triển khai ID3
**File phụ trách:** `id3.py`, phần tạo/chọn đặc trưng trong `feature_engineering.py`.

#### Công việc cụ thể
1. **Phân tích & xử lý đặc trưng:**
   - Tính **Entropy** gốc của tập dữ liệu và **Information Gain** của từng thuộc tính để xếp hạng mức độ quan trọng của 6 đặc trưng.
   - Thử nghiệm tạo đặc trưng mới dựa trên cấu trúc phân cấp của đề bài:
     - Nhóm `PRICE` (kết hợp `buying` và `maint`).
     - Nhóm `COMFORT` (kết hợp `doors`, `persons`, `lug_boot`).
   - Ghi lại kết quả xem việc gộp/tạo đặc trưng mới hay bỏ đặc trưng ít thông tin nhất có giúp mô hình tốt hơn hoặc cây gọn hơn không.
2. **Tự triển khai thuật toán ID3 bằng tay (`ID3Classifier`):**
   - Viết hàm tính `entropy(y)`.
   - Viết hàm tính `information_gain(X_col, y)`.
   - Viết hàm đệ quy xây dựng cây quyết định trong `fit(X, y)`:
     - Điều kiện dừng: tất cả mẫu cùng 1 nhãn, hết thuộc tính để chia, hoặc đạt `max_depth` (nếu thiết lập).
     - Xử lý nhánh rỗng: trả về nhãn phổ biến nhất của nút cha.
   - Viết hàm `predict(X)` duyệt cây cho từng mẫu; nếu gặp giá trị chưa thấy ở tập train thì trả về nhãn mặc định của nút hiện tại.

#### Đầu ra cần đạt
- Lớp `ID3Classifier` chạy ổn định trên dữ liệu rời rạc, có thể điều chỉnh `max_depth`.
- Bảng xếp hạng Information Gain của 6 thuộc tính và kết quả thử nghiệm khi biến đổi đặc trưng.

#### Nội dung cần nắm để vấn đáp
- Công thức Entropy và Information Gain.
- Cách ID3 chọn thuộc tính gốc và điều kiện dừng đệ quy.
- Cách xử lý khi gặp nhánh chưa từng xuất hiện trong tập train hoặc khi cây bị overfitting.

---

### Thành viên 3: Xử lý đặc trưng (Encoding) & Tự triển khai Naive Bayes + Đánh giá tổng hợp
**File phụ trách:** `naive_bayes.py`, `metrics.py`, `main.py`.

#### Công việc cụ thể
1. **Xử lý đặc trưng (Encoding):**
   - Viết hàm ánh xạ (Ordinal Encoding) cho các thuộc tính có thứ tự tự nhiên (`low < med < high < vhigh`, `small < med < big`, `2 < 3 < 4 < 5more`, `2 < 4 < more`) để phục vụ kiểm tra tương quan/thống kê số học và đối chứng nếu cần.
   - Phối hợp với Thành viên 2 thử nghiệm kịch bản loại bỏ đặc trưng yếu (ví dụ thử bỏ `doors`) trên mô hình Naive Bayes.
2. **Tự triển khai Categorical Naive Bayes bằng tay (`NaiveBayesClassifier`):**
   - Trong `fit(X, y)`:
     - Tính xác suất tiên nghiệm $P(y = c)$ cho từng lớp.
     - Tính bảng xác suất có điều kiện $P(x_i = v \mid y = c)$ cho từng thuộc tính và từng giá trị, có áp dụng **Laplace Smoothing** (tham số `alpha=1.0`) để tránh xác suất bằng 0.
   - Trong `predict(X)`:
     - Tính tổng $\log P(y = c) + \sum \log P(x_i \mid y = c)$ cho mỗi lớp (dùng `log` để tránh sai số nhân số quá nhỏ).
     - Chọn lớp có giá trị lớn nhất.
3. **Xây dựng bộ đo đánh giá & ghép chương trình (`metrics.py`, `main.py`):**
   - Tự viết hàm tính: `accuracy`, `confusion_matrix`, `precision`, `recall`, `f1_score` (đặc biệt là **Macro F1-score**).
   - Viết `main.py` để chạy toàn bộ pipeline: đọc dữ liệu -> chia train/test -> huấn luyện ID3 & Naive Bayes -> in bảng so sánh kết quả trước và sau khi xử lý đặc trưng.

#### Đầu ra cần đạt
- Lớp `NaiveBayesClassifier` có tham số `alpha` (Laplace smoothing).
- Bộ hàm đánh giá trong `metrics.py`.
- File `main.py` chạy từ đầu đến cuối bằng 1 lệnh duy nhất, in ra kết quả rõ ràng.

#### Nội dung cần nắm để vấn đáp
- Giả định độc lập có điều kiện trong Naive Bayes là gì?
- Tại sao phải dùng Laplace Smoothing và tại sao dùng `log` khi tính xác suất?
- Tại sao với dữ liệu này cần xem thêm Macro F1-score chứ không chỉ nhìn Accuracy?

---

## 4. Lộ trình thực hiện & Kiểm tra trước khi thi

| Giai đoạn | Công việc | Người thực hiện |
|---|---|---|
| **Bước 1** | Chốt tên file, cấu trúc dữ liệu `X, y`, quy ước `fit` / `predict` | Cả nhóm |
| **Bước 2** | Code độc lập từng module (`data_processing`, `id3`, `naive_bayes`, `metrics`) | TV1, TV2, TV3 |
| **Bước 3** | Ghép vào `main.py`, chạy thử các kịch bản xử lý đặc trưng & chỉnh tham số (`max_depth`, `alpha`) | Cả nhóm |
| **Bước 4** | **Rà soát quy chế:** Xóa toàn bộ comment trong tất cả file `.py`, chạy lại trên đúng 1 máy mang đi thi | Cả nhóm |
