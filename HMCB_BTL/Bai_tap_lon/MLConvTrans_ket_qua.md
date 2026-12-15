# Tóm tắt kết quả bài báo: MLConvTrans

> **Dành cho người mới về học máy** — mọi khái niệm đều được giải thích từ đầu.

---

## Mục lục

1. [Bài toán là gì?](#1-bài-toán-là-gì)
2. [Dữ liệu dùng để thử nghiệm](#2-dữ-liệu-dùng-để-thử-nghiệm)
3. [Mô hình MLConvTrans hoạt động như thế nào?](#3-mô-hình-mlconvtrans-hoạt-động-như-thế-nào)
4. [Cách đo lường kết quả](#4-cách-đo-lường-kết-quả)
5. [Kết quả chính: So sánh với các phương pháp khác](#5-kết-quả-chính-so-sánh-với-các-phương-pháp-khác)
6. [Phân tích chi tiết: Mô hình nhầm ở đâu?](#6-phân-tích-chi-tiết-mô-hình-nhầm-ở-đâu)
7. [Thử nghiệm bổ sung: Từng thành phần đóng góp ra sao?](#7-thử-nghiệm-bổ-sung-từng-thành-phần-đóng-góp-ra-sao)
8. [Ảnh hưởng của các lựa chọn thiết kế](#8-ảnh-hưởng-của-các-lựa-chọn-thiết-kế)
9. [Hiệu quả tính toán](#9-hiệu-quả-tính-toán)
10. [Tổng kết và giới hạn](#10-tổng-kết-và-giới-hạn)

---

## 1. Bài toán là gì?

### Nhận dạng hoạt động người (HAR)

Tưởng tượng bạn đang đeo đồng hồ thông minh. Đồng hồ có các cảm biến đo chuyển động liên tục — ví dụ 50 lần mỗi giây. Bài toán đặt ra là: **chỉ nhìn vào các con số từ cảm biến đó, máy tính có thể tự đoán bạn đang làm gì không?** (đi bộ, ngồi, chạy, v.v.)

```
Cảm biến đo → [số, số, số, ...] → Mô hình AI → "Đi bộ"
```

### Tại sao khó?

- Một số hoạt động trông **rất giống nhau** về con số, ví dụ "ngồi" và "đứng" đều ít chuyển động.
- Dữ liệu đến từ **nhiều loại cảm biến** khác nhau (gia tốc kế, con quay hồi chuyển, từ kế).
- Cần xử lý **chuỗi thời gian dài** — không chỉ một thời điểm mà cả một đoạn vài giây.

### Giải pháp của bài báo

Nhóm tác giả (Thi Hong Vuong, Tung Doan, Atsuhiro Takasu) đề xuất mô hình **MLConvTrans** — kết hợp hai kỹ thuật mạnh:
- **CNN (Mạng nơ-ron tích chập):** giỏi phát hiện các đặc trưng cục bộ trong đoạn tín hiệu ngắn.
- **Transformer:** giỏi kết nối thông tin giữa các thời điểm xa nhau trong chuỗi.

---

## 2. Dữ liệu dùng để thử nghiệm

Bài báo thử nghiệm trên **6 bộ dữ liệu công khai** — đây là các tập dữ liệu được cộng đồng nghiên cứu dùng chung để so sánh công bằng.

| Bộ dữ liệu | Số người tham gia | Số mẫu | Số hoạt động | Tần số đo | Đặc điểm nổi bật |
|---|---|---|---|---|---|
| **UCI-HAR** | 30 | 10,299 | 6 | 50 Hz | Hoạt động cơ bản hàng ngày |
| **MotionSense** | 24 | 1,412,865 | 6 | 50 Hz | Đi bộ và chạy bộ |
| **HAPT** | 30 | 144,776 | 12 | 50 Hz | Thêm chuyển đổi tư thế (đứng→ngồi, v.v.) |
| **KU-HAR** | 90 | 20,750 | 18 | 100 Hz | Nhiều hoạt động vận động phức tạp |
| **SHL2018** | 3 | 196,072 | 8 | 100 Hz | Trạng thái di chuyển + phương tiện (xe bus, tàu, v.v.) |
| **PAMAP2** | 9 | 3,850,505 | 12 | 100 Hz | Cảm biến gắn ở 3 vị trí trên người |

> **Giải thích "Hz":** 50 Hz nghĩa là cảm biến ghi 50 lần mỗi giây. 100 Hz ghi 100 lần mỗi giây — chi tiết hơn.

### Cách chia dữ liệu

Toàn bộ dữ liệu được chia thành 3 phần với vai trò riêng biệt:

```
Toàn bộ dữ liệu
├── 70% → Tập Train (học)       ← Mô hình học từ đây
├── 10% → Tập Validation (xác thực) ← Chọn cấu hình tốt nhất
└── 20% → Tập Test (kiểm tra)   ← Đánh giá kết quả cuối cùng
```

> **Tại sao cần tách?** Nếu kiểm tra trên chính dữ liệu đã học, điểm số sẽ rất cao nhưng không có ý nghĩa — như học thuộc đáp án rồi thi lại đúng bài đó.

### Cách tạo mẫu từ tín hiệu liên tục

Tín hiệu cảm biến là một dòng số liên tục. Để đưa vào mô hình, người ta cắt thành các **cửa sổ** 128 điểm (khoảng 2.56 giây ở 50 Hz), các cửa sổ có thể chồng lên nhau 50%.

```
|-- cửa sổ 1 (128 điểm) --|
          |-- cửa sổ 2 (128 điểm) --|
                    |-- cửa sổ 3 ... --|
```

---

## 3. Mô hình MLConvTrans hoạt động như thế nào?

Mô hình có **3 thành phần chính** xử lý dữ liệu theo thứ tự:

```
Tín hiệu cảm biến thô
        ↓
  [MLConvNet]      ← Phát hiện đặc trưng từ từng cảm biến, ghép lại
        ↓
  [TransEncoder]   ← Kết nối thông tin giữa các thời điểm
        ↓
  [Classifier]     ← Đưa ra nhãn hoạt động
        ↓
  "Đi bộ" / "Ngồi" / ...
```

### Thành phần 1: MLConvNet

Đây là phần xử lý CNN, gồm 2 cấp độ:

**Cấp 1 — Conv Embedding:** Mỗi cảm biến (gia tốc kế, con quay hồi chuyển) được xử lý riêng qua 3 lớp tích chập (kernel=3) và 3 lớp MaxPool. Kết quả của hai nhánh được **ghép lại** thành một bảng chung.

**Cấp 2 — RAB (Residual Attention Block):** 3 khối RAB liên tiếp xử lý bảng đã ghép. Mỗi RAB có:
- 2 lớp tích chập (kernel=5)
- Chuẩn hóa theo lô (Batch Normalization)
- Hàm kích hoạt ReLU
- **Đường tắt (skip connection):** cộng thêm đầu vào gốc vào đầu ra → giúp học phần "điều chỉnh" thay vì học lại từ đầu.

### Thành phần 2: TransEncoder

2 lớp Transformer Encoder xếp chồng. Mỗi lớp gồm:
- **Mã hóa vị trí (Positional Encoding):** thêm thông tin về "thời điểm này đứng ở đâu trong chuỗi".
- **Multi-head Self-Attention (MSA):** mỗi thời điểm "nhìn" tất cả các thời điểm khác và tính mức độ liên quan — từ đó tổng hợp thông tin.
- **MLP:** hai lớp tuyến tính với hàm kích hoạt GeLU.
- Các đường tắt cộng lại đầu vào tương tự CNN.

### Thành phần 3: Classifier

Biến bảng theo thời gian thành một nhãn duy nhất:
1. **Average pooling:** lấy trung bình theo thời gian → một vector.
2. **Batch Normalization + MLP:** tạo điểm số cho từng lớp hoạt động.
3. **Softmax:** chuyển điểm thô thành xác suất (tổng = 100%).
4. **Chọn lớp có xác suất cao nhất** làm kết quả dự đoán.

---

## 4. Cách đo lường kết quả

Bài báo dùng 4 chỉ số chính. Đây là giải thích trực quan:

Giả sử mô hình cần phát hiện hoạt động "đi bộ":

| Loại | Ý nghĩa |
|---|---|
| **TP (True Positive)** | Thật sự đi bộ, mô hình đoán đúng là đi bộ ✓ |
| **FP (False Positive)** | Không đi bộ, nhưng mô hình đoán nhầm là đi bộ ✗ |
| **FN (False Negative)** | Thật sự đi bộ, nhưng mô hình đoán nhầm là việc khác ✗ |
| **TN (True Negative)** | Không đi bộ, mô hình đúng là không phải đi bộ ✓ |

**Các chỉ số:**

- **Precision (Độ chính xác)** = TP / (TP + FP)
  → Trong số những lần mô hình nói "đi bộ", bao nhiêu % là đúng?

- **Recall (Độ phủ)** = TP / (TP + FN)
  → Trong số tất cả các lần thật sự đi bộ, mô hình tìm được bao nhiêu %?

- **F1-score** = 2 × Precision × Recall / (Precision + Recall)
  → Điểm cân bằng giữa Precision và Recall. Đây là **chỉ số chính** bài báo dùng.

- **Accuracy (Độ chính xác tổng thể)** = (TP + TN) / Tổng mẫu
  → Tỷ lệ đoán đúng trên tất cả mẫu.

> **Ví dụ số:** TP=36, FP=4, FN=9, TN=51 → Precision=90%, Recall=80%, F1≈84.7%, Accuracy=87%.

Mỗi thử nghiệm được **lặp lại 10 lần**, kết quả báo cáo là **trung bình ± độ lệch chuẩn** — để đảm bảo kết quả ổn định, không phải do may mắn.

---

## 5. Kết quả chính: So sánh với các phương pháp khác

### Bảng so sánh toàn diện

Bài báo so sánh MLConvTrans với **9 phương pháp** khác, chia thành 3 nhóm:

**Nhóm 1: Chỉ dùng CNN**
- DeepCNN, TCN, AReNet

**Nhóm 2: Kết hợp CNN + LSTM (mạng nhớ)**
- CNNLSTM, CNNBiLSTM, CSLSTM

**Nhóm 3: Dùng Transformer**
- Transformer, IF-ConvTransformer, HART

Dưới đây là **F1-score (%)** trên 6 bộ dữ liệu — **số càng cao càng tốt**:

| Phương pháp | UCI-HAR | MotionSense | HAPT | KU-HAR | SHL2018 | PAMAP2 |
|---|---|---|---|---|---|---|
| DeepCNN | 91.53 | 90.91 | 78.52 | 89.67 | 77.08 | 77.67 |
| TCN | 92.26 | 91.24 | 77.89 | 90.12 | 75.86 | 78.45 |
| AReNet | 90.19 | 91.79 | 74.93 | 91.23 | 76.56 | 76.25 |
| CNNLSTM | 90.58 | 91.25 | 80.62 | 94.42 | 76.79 | 85.56 |
| CNNBiLSTM | 91.79 | 91.33 | 84.51 | 94.96 | 76.26 | 82.47 |
| CSLSTM | 92.15 | 90.31 | 82.22 | 93.26 | 76.61 | 84.79 |
| Transformer | 93.66 | 85.54 | 81.67 | 92.12 | 64.01 | 85.02 |
| IF-ConvTransformer | 94.37 | 94.46 | 85.28 | 93.45 | 78.55 | 92.43 |
| HART | 94.49 | 92.96 | 87.55 | 91.51 | 78.69 | 90.56 |
| **MLConvTrans** | **97.31** | **98.74** | **92.43** | **95.93** | **80.59** | **96.76** |

> **MLConvTrans đứng đầu trên tất cả 6 bộ dữ liệu.**

### Mức cải thiện so với nhóm tốt nhất trước đó

| Bộ dữ liệu | Phương pháp tốt nhất trước đó | F1 trước | MLConvTrans F1 | Cải thiện |
|---|---|---|---|---|
| UCI-HAR | HART | 94.49% | 97.31% | **+2.82%** |
| MotionSense | IF-ConvTransformer | 94.46% | 98.74% | **+4.28%** |
| HAPT | HART | 87.55% | 92.43% | **+4.88%** |
| KU-HAR | CNNBiLSTM | 94.96% | 95.93% | **+0.97%** |
| SHL2018 | HART | 78.69% | 80.59% | **+1.90%** |
| PAMAP2 | IF-ConvTransformer | 92.43% | 96.76% | **+4.33%** |

> Cải thiện lớn nhất là trên **PAMAP2** (+4.33%) và **HAPT** (+4.88%) — hai bộ dữ liệu có nhiều hoạt động phức tạp.

### Kiểm định chéo 5-fold

Ngoài cách chia 70/10/20, nhóm tác giả còn kiểm tra bằng **5-fold cross-validation** — chia dữ liệu thành 5 phần bằng nhau, lần lượt dùng mỗi phần làm tập test.

Kết quả:
- **>95% accuracy** trên: UCI-HAR, MotionSense, KU-HAR, PAMAP2
- **>90% accuracy** trên: HAPT
- **>80% accuracy** trên: SHL2018

→ Kết quả ổn định, không phụ thuộc cách chia dữ liệu ngẫu nhiên.

---

## 6. Phân tích chi tiết: Mô hình nhầm ở đâu?

Ma trận nhầm lẫn (confusion matrix) cho thấy **mô hình hay nhầm lẫn giữa những hoạt động nào**.

### UCI-HAR và MotionSense (6 hoạt động cơ bản)

- Hầu hết hoạt động nhận dạng tốt (>95%).
- Điểm yếu: **"ngồi" và "đứng"** vẫn đôi khi nhầm lẫn nhau.
  - Lý do: khi ngồi và đứng yên, tín hiệu cảm biến rất giống nhau — ít chuyển động.

### HAPT (12 hoạt động, có chuyển đổi tư thế)

- Hoạt động ổn định (đi bộ, ngồi, đứng): nhận dạng rất tốt.
- Hoạt động chuyển đổi (đứng→ngồi, ngồi→nằm, v.v.): khó hơn vì:
  1. Tín hiệu của chúng trông giống nhau.
  2. Số mẫu trong tập dữ liệu ít hơn → mô hình học ít ví dụ hơn.

### KU-HAR (18 hoạt động)

- Phần lớn >95% accuracy.
- Hay nhầm: **"nói chuyện-ngồi"** với "ngồi" và "đứng" (vì tư thế giống nhau, chỉ khác ở miệng).
- Hay nhầm: **"đi vòng tròn"** với "đi lùi" và "đi bộ" (chuyển động chân tương tự).

### SHL2018 (8 trạng thái di chuyển và phương tiện)

Đây là bộ dữ liệu **khó nhất** (F1 chỉ 80.59%).

| Hoạt động | Accuracy |
|---|---|
| Đứng yên | 82% |
| Đi bộ | 93% |
| Chạy | ~96% |
| Đạp xe | ~96% |
| Ô tô (xe hơi) | 76% |
| Xe buýt | 71% |
| Tàu hỏa | 68% |
| Tàu điện ngầm | 78% |

- Hoạt động thể chất (đi bộ, chạy, đạp xe): nhận dạng tốt vì chuyển động rõ ràng.
- Phương tiện (ô tô, xe buýt, tàu hỏa, tàu điện ngầm): nhầm nhiều hơn vì người **ngồi yên trên tất cả** — sự khác biệt chủ yếu là rung động của phương tiện, rất tinh tế.

---

## 7. Thử nghiệm bổ sung: Từng thành phần đóng góp ra sao?

### So sánh từng phần riêng lẻ vs. kết hợp

| Bộ dữ liệu | Chỉ MLConvNet | Chỉ TransEncoder | MLConvTrans (cả hai) |
|---|---|---|---|
| UCI-HAR | 91.78% | 93.15% | **98.26%** |
| MotionSense | 92.12% | 95.68% | **98.87%** |
| HAPT | 85.86% | 91.12% | **93.15%** |
| KU-HAR | 92.87% | 94.12% | **96.82%** |
| SHL2018 | 78.45% | 78.89% | **81.34%** |
| PAMAP2 | 85.12% | 92.69% | **97.21%** |

*(Số liệu là Accuracy %)*

**Nhận xét quan trọng:**
- TransEncoder một mình **thường tốt hơn** MLConvNet một mình → cơ chế Self-Attention rất quan trọng.
- Khi **kết hợp cả hai**, kết quả tốt hơn hẳn cả hai phần riêng lẻ → hai thành phần bổ sung cho nhau, không thay thế nhau.

### Ảnh hưởng số lượng lớp CNN và Transformer

| CNN Layers | Transformer Layers | Tham số (M) | FLOPs (M) | Accuracy (%) |
|---|---|---|---|---|
| 2 | 1 | 0.86 | 9.74 | 93.12 |
| 2 | 2 | 0.98 | 11.02 | 94.38 |
| 4 | 1 | 1.10 | 11.93 | 95.84 |
| 4 | 2 | 1.26 | 13.51 | 96.47 |
| **6** | **2** | **1.58** | **16.35** | **98.26** ← Chọn cấu hình này |
| 8 | 2 | 1.74 | 18.92 | 98.03 |
| 6 | 3 | 1.81 | 19.80 | 97.85 |

**Nhận xét:**
- Tăng lớp CNN từ 2→6: cải thiện rõ rệt.
- Tăng lớp CNN từ 6→8: kết quả **giảm nhẹ** (quá phức tạp, học không hiệu quả).
- Tăng Transformer từ 2→3: cũng **giảm nhẹ** với chi phí cao hơn.
- Cấu hình **6 CNN + 2 Transformer** cho điểm số cao nhất với chi phí hợp lý → được chọn.

---

## 8. Ảnh hưởng của các lựa chọn thiết kế

### Kích thước bộ lọc (Kernel Size)

Kernel size quyết định mô hình "nhìn" bao nhiêu điểm thời gian trong một lần tính.

Ba cấu hình được thử:

| Cấu hình | MLConvNet_1 | MLConvNet_2 | Mô tả |
|---|---|---|---|
| K-Sizes 1 | Kernel = 3 | Kernel = 3 | Cả hai nhìn vùng hẹp |
| **K-Sizes 2** | **Kernel = 3** | **Kernel = 5** | **Hẹp rồi rộng dần** |
| K-Sizes 3 | Kernel = 5 | Kernel = 5 | Cả hai nhìn vùng rộng |

Kết quả Accuracy:

| Cấu hình | UCI-HAR | MotionSense | HAPT | KU-HAR | SHL2018 | PAMAP2 |
|---|---|---|---|---|---|---|
| K-Sizes 1 | 94.48% | 96.23% | 90.12% | 93.76% | 78.56% | 94.32% |
| **K-Sizes 2** | **98.26%** | **98.87%** | **93.15%** | **96.82%** | **81.34%** | **97.21%** |
| K-Sizes 3 | 95.86% | 96.65% | 90.84% | 94.75% | 78.86% | 94.85% |

**Lý do K-Sizes 2 tốt nhất:**
- Kernel=3 ở cấp 1 → bắt đặc trưng **cục bộ, chi tiết** từ từng cảm biến riêng.
- Kernel=5 ở cấp 2 → bắt đặc trưng **toàn cục, rộng hơn** từ dữ liệu đã ghép.
- Kết hợp hai mức giúp mô hình nhìn cả "chi tiết" lẫn "bức tranh lớn".

### Số lượng đầu (Attention Heads)

Trong Self-Attention, "đầu" (head) là một luồng xử lý độc lập. Nhiều đầu hơn = nhìn dữ liệu từ nhiều góc độ hơn.

| Số đầu | UCI-HAR | MotionSense | HAPT | KU-HAR | SHL2018 | PAMAP2 | Tham số |
|---|---|---|---|---|---|---|---|
| 2 | 85.67% | 83.85% | 80.23% | 83.34% | 70.43% | 82.36% | ~1.4M |
| **4** | **98.26%** | **98.87%** | **93.15%** | **96.82%** | **81.34%** | **97.22%** | **~1.58M** |
| 8 | 98.35% | 98.96% | 93.85% | 96.98% | 81.56% | 97.87% | ~1.99M |

**Nhận xét:**
- 2 đầu: kết quả rất tệ — quá ít để nắm bắt mối quan hệ phức tạp.
- 4 đầu vs. 8 đầu: kết quả gần như **bằng nhau** (chênh lệch <1%).
- Nhưng 8 đầu có **nhiều hơn 26% tham số** so với 4 đầu.
- → Chọn **4 đầu** vì cân bằng tốt giữa hiệu quả và chi phí.

### Ảnh hưởng của loại cảm biến

Thử trên MotionSense và PAMAP2 (hai bộ dữ liệu có cả 3 loại cảm biến):

| Cảm biến sử dụng | MotionSense F1 | PAMAP2 F1 |
|---|---|---|
| Gia tốc kế + Con quay | 98.74% | 96.76% |
| Gia tốc kế + Từ kế | 98.52% | 96.56% |
| Cả ba loại | **98.86%** | **97.94%** |

**Nhận xét:** Thêm từ kế cải thiện nhẹ, nhưng không nhiều. Trong thực tế, **chỉ cần gia tốc kế + con quay là đủ** — hầu hết thiết bị đều có 2 loại này.

---

## 9. Hiệu quả tính toán

Không chỉ chính xác, mô hình còn cần **nhẹ và nhanh** để chạy trên thiết bị đeo tay.

| Mô hình | Số tham số | FLOPs | Thời gian suy luận | Accuracy |
|---|---|---|---|---|
| Transformer | 2,012,372 | 19,013,436 | 4.21 ms | 94.08% |
| IF-ConvTransformer | 3,156,786 | 22,150,354 | 4.96 ms | 95.15% |
| ConvTransformer | 1,834,638 | 17,218,298 | 4.08 ms | 92.42% |
| HART | 2,544,940 | 19,806,272 | 4.45 ms | 95.89% |
| **MLConvTrans** | **1,576,924** | **16,348,952** | **3.52 ms** | **98.26%** |

> **Tham số** là số "hệ số" trong mô hình cần lưu trữ. **FLOPs** là số phép tính cần thực hiện. Cả hai càng nhỏ càng tốt cho thiết bị hạn chế tài nguyên.

**MLConvTrans vừa chính xác nhất, vừa:**
- Ít tham số nhất (~1.58M, ít hơn IF-ConvTransformer 2 lần)
- Ít FLOPs nhất (~16.3M)
- Nhanh nhất (3.52 ms/mẫu)

---

## 10. Tổng kết và giới hạn

### Những điểm mạnh của MLConvTrans

1. **Chính xác nhất** trên tất cả 6 bộ dữ liệu thử nghiệm.
2. **Hiệu quả tính toán:** nhẹ hơn và nhanh hơn các mô hình Transformer khác.
3. **Linh hoạt:** hoạt động tốt với 2 hoặc 3 loại cảm biến.
4. **Ổn định:** kết quả nhất quán qua 10 lần chạy và kiểm định chéo 5-fold.

### Những điểm còn hạn chế

1. **Hoạt động chuyển đổi tư thế** (HAPT): vẫn còn nhầm lẫn, đặc biệt khi mẫu ít.
2. **Phân biệt phương tiện giao thông** (SHL2018): accuracy ~81% — còn khoảng cách lớn so với các bộ dữ liệu khác.
3. **Thời gian 3.52ms** đo trên GPU Tesla V100 — chưa phải số liệu thực tế trên đồng hồ thông minh hay điện thoại thực.
4. **Cách chia dữ liệu theo người** chưa được mô tả rõ trong bài — có thể ảnh hưởng đến tính tổng quát.

### Hướng nghiên cứu tiếp theo

Nhóm tác giả dự định tối ưu hóa thêm để tạo mô hình **nhẹ hơn nữa**, có thể triển khai trực tiếp trên thiết bị đeo tay với bộ nhớ và CPU hạn chế.

---

*Bài báo: "MLConvTrans: Multi-Level Convolutional Transformer for Wearable Sensor Based Human Activity Recognition" — Thi Hong Vuong, Tung Doan, Atsuhiro Takasu. Neural Processing Letters 58:40 (2026).*
