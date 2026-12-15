# MLConvNet_2 — Giải thích chi tiết cho người mới học máy

---

## Mục lục

1. [MLConvNet_2 là gì và nằm ở đâu?](#1-mlconvnet_2-là-gì-và-nằm-ở-đâu)
2. [Đầu vào của MLConvNet_2](#2-đầu-vào-của-mlconvnet_2)
3. [Tổng quan cấu trúc](#3-tổng-quan-cấu-trúc)
4. [Residual Attention Block (RAB) là gì?](#4-residual-attention-block-rab-là-gì)
5. [Chi tiết từng bước bên trong một RAB](#5-chi-tiết-từng-bước-bên-trong-một-rab)
   - [Bước 1: Conv Layer 1](#bước-1-conv-layer-1-kernel-size--5)
   - [Bước 2: Batch Normalization lần 1](#bước-2-batch-normalization-bn-lần-1)
   - [Bước 3: ReLU](#bước-3-relu)
   - [Bước 4: Conv Layer 2](#bước-4-conv-layer-2-kernel-size--5)
   - [Bước 5: Batch Normalization lần 2](#bước-5-batch-normalization-bn-lần-2)
   - [Bước 6: Skip Connection](#bước-6-skip-connection-phép-cộng)
6. [Tại sao chồng 3 RAB?](#6-tại-sao-chồng-3-rab)
7. [Hành trình dữ liệu qua MLConvNet_2](#7-hành-trình-dữ-liệu-qua-mlconvnet_2)
8. [Đầu ra của MLConvNet_2](#8-đầu-ra-của-mlconvnet_2)
9. [Tóm tắt ý nghĩa các tham số](#9-tóm-tắt-ý-nghĩa-các-tham-số)

---

## 1. MLConvNet_2 là gì và nằm ở đâu?

Trong bài báo, toàn bộ mô hình **MLConvTrans** được chia thành 3 phần lớn:

```
Tín hiệu cảm biến thô (Acce + Gyro)
            ↓
      MLConvNet_1       ← Cấp độ 1: trích xuất đặc trưng cục bộ
            ↓
      MLConvNet_2       ← Cấp độ 2: trích xuất đặc trưng toàn cục  ← (ĐÂY)
            ↓
      TransEncoder      ← Mô hình hóa phụ thuộc thời gian dài hạn
            ↓
      Classifier        ← Dự đoán hoạt động
```

**MLConvNet_2 là cấp độ 2** của khối MLConvNet. Nhiệm vụ của nó là nhận đầu vào từ MLConvNet_1 (đã kết hợp thông tin từ gia tốc kế và con quay hồi chuyển) và **trích xuất các đặc trưng toàn cục, sâu hơn và phức tạp hơn**.

Bài báo mô tả:
> *"The primary objective of MLConvNet_2 is to capture global features from different sensors. The globally obtained features pass through three RAB layers to aggregate deep contextual information."*

---

## 2. Đầu vào của MLConvNet_2

Đầu vào của MLConvNet_2 là **projected embedding vectors** — tức là vector đặc trưng đã được kết hợp từ MLConvNet_1.

Cụ thể, MLConvNet_1 đã:
- Trích xuất đặc trưng riêng từ gia tốc kế (Acce embeddings)
- Trích xuất đặc trưng riêng từ con quay hồi chuyển (Gyro embeddings)
- **Nối (concatenate)** hai tập đặc trưng đó lại thành một vector duy nhất

```
Đầu vào MLConvNet_2 có dạng:

Timestamp:    t1      t2      t3    ...   t128
Đặc trưng 1: [0.82]  [1.34]  [0.21]  ... [0.67]   ← từ Acce
Đặc trưng 2: [2.15]  [0.03]  [1.87]  ... [0.45]   ← từ Acce
...
Đặc trưng M: [0.55]  [0.78]  [1.23]  ... [0.89]   ← từ Gyro
...
Đặc trưng N: [0.34]  [0.12]  [0.56]  ... [0.23]   ← từ Gyro
```

Mỗi hàng là một đặc trưng, mỗi cột là một timestamp. Các giá trị thể hiện **mức độ xuất hiện của đặc trưng đó tại thời điểm đó**.

---

## 3. Tổng quan cấu trúc

MLConvNet_2 bao gồm **3 khối RAB xếp chồng lên nhau**:

```
Projected Embedding (từ MLConvNet_1)
            │
       ┌────▼────┐
       │  RAB 1  │   → Trích xuất đặc trưng cấp thấp–trung bình
       └────┬────┘
            │
       ┌────▼────┐
       │  RAB 2  │   → Trích xuất đặc trưng phức tạp hơn
       └────┬────┘
            │
       ┌────▼────┐
       │  RAB 3  │   → Tổng hợp đặc trưng toàn cục sâu
       └────┬────┘
            │
       Global Features
       (đầu ra MLConvNet_2 → đưa vào TransEncoder)
```

Bài báo chỉ định cấu hình RAB trong Bảng 2:
> *"RAB: 2 Conv (kernel size = 5, strides = 1), BN, ReLU activation"*

---

## 4. Residual Attention Block (RAB) là gì?

**RAB (Residual Attention Block)** là khối xử lý cốt lõi của MLConvNet_2. Mỗi RAB bao gồm các lớp xử lý tuần tự kết hợp với một **kết nối tắt (skip connection)**.

Cấu trúc đầy đủ của một RAB:

```
Input (x)
    │
    ├─────────────────────────────┐
    │                             │  ← Skip Connection (giữ lại input gốc)
    ▼                             │
Conv Layer 1 (kernel=5)           │
    ▼                             │
Batch Normalization (BN) lần 1    │
    ▼                             │
ReLU                              │
    ▼                             │
Conv Layer 2 (kernel=5)           │
    ▼                             │
Batch Normalization (BN) lần 2    │
    ▼                             │
    └──────────── + ◄─────────────┘
                  │
               Output
```

---

## 5. Chi tiết từng bước bên trong một RAB

### Bước 1: Conv Layer 1 (kernel size = 5)

**Là gì?**
Lớp tích chập 1D (1D Convolutional Layer) — một bộ lọc trượt qua chuỗi tín hiệu để phát hiện pattern.

**Làm gì?**
Nhìn vào **5 timestamp liên tiếp** của toàn bộ đặc trưng đầu vào và phát hiện xem có pattern nào xuất hiện tại đó không.

**Làm như nào?**

Mỗi kernel có kích thước **(5 × N)** — nhìn vào 5 timestamp và N đặc trưng cùng lúc, thực hiện phép nhân rồi cộng tất cả lại thành 1 giá trị:

```
Kernel (5×N) trượt qua input từ trái sang phải:

Vị trí 1: nhìn t1→t5  → ra 1 giá trị tại t3
Vị trí 2: nhìn t2→t6  → ra 1 giá trị tại t4
Vị trí 3: nhìn t3→t7  → ra 1 giá trị tại t5
...
```

Giá trị đầu ra tại mỗi timestamp = **mức độ tương đồng** giữa đoạn tín hiệu đó với pattern mà kernel đang tìm kiếm.

**Ý nghĩa tham số kernel size = 5:**

Bài báo chọn kernel size = 5 cho RAB (MLConvNet_2) thay vì = 3 như ở MLConvNet_1. Lý do được nêu trong bài:
> *"a larger kernel size (5) in MLConvNet_2 allows the model to capture more comprehensive, global features from the fused sensor data at level 2."*

```
Kernel size = 3: nhìn 3 timestamp → phát hiện pattern ngắn, cục bộ
Kernel size = 5: nhìn 5 timestamp → phát hiện pattern dài hơn, toàn cục hơn
```

**Số lượng kernel (k):**
Mỗi kernel phát hiện một loại pattern khác nhau. Dùng k kernel → đầu ra có k đặc trưng mới:

```
Đầu ra Conv 1:

Timestamp:       t1      t2      t3    ...  t128
Đặc trưng mới 1: [...]   [...]   [...] ...  [...]  ← từ kernel 1
Đặc trưng mới 2: [...]   [...]   [...] ...  [...]  ← từ kernel 2
...
Đặc trưng mới k: [...]   [...]   [...] ...  [...]  ← từ kernel k
```

---

### Bước 2: Batch Normalization (BN) lần 1

**Là gì?**
Lớp chuẩn hóa — điều chỉnh phân phối của các giá trị đầu ra từ Conv 1.

**Vấn đề cần giải quyết:**

Sau Conv 1, các đặc trưng khác nhau có thể có dải giá trị rất khác nhau:

```
Đặc trưng 1: giá trị từ -50  đến +200   (dải rất rộng)
Đặc trưng 2: giá trị từ -0.01 đến +0.03 (dải rất hẹp)
Đặc trưng 3: giá trị từ -5   đến +8     (dải vừa)

→ Conv 2 sẽ bị Đặc trưng 1 "áp đảo"
→ Đặc trưng 2 gần như bị bỏ qua vì quá nhỏ
→ Học lệch, bỏ sót thông tin
```

**Làm như nào?**

BN xử lý **từng đặc trưng riêng lẻ**, gom toàn bộ giá trị của đặc trưng đó trên cả batch lại rồi chuẩn hóa qua 2 giai đoạn:

*Giai đoạn 1 — Chuẩn hóa cứng:*

```
Bước 1: Tính trung bình (mean) μ của đặc trưng đó trên toàn batch
Bước 2: Tính độ lệch chuẩn (std) σ
         → σ đo mức độ phân tán: nhỏ = tập trung, lớn = trải rộng
Bước 3: Chuẩn hóa từng giá trị:
         x̂ = (x - μ) / σ
         → Kết quả: mean = 0, std = 1
```

*Giai đoạn 2 — Scale và Shift (mô hình tự học):*

```
y = γ × x̂ + β

γ (gamma): hệ số co giãn dải giá trị
β (beta):  hệ số dịch chuyển giá trị trung bình

→ Mô hình tự học γ và β trong quá trình huấn luyện
→ Cho phép điều chỉnh lại phân phối phù hợp nhất
```

**Kết quả:**

```
TRƯỚC BN:
Đặc trưng 1: |←────────────────────────────────→|  (rất rộng)
Đặc trưng 2: |←→|                                  (rất hẹp)

SAU BN:
Đặc trưng 1: |←──────→|
Đặc trưng 2: |←──────→|
→ Mọi đặc trưng có phân phối tương đương nhau
→ Conv 2 nhìn mọi đặc trưng công bằng
```

---

### Bước 3: ReLU

**Là gì?**
Hàm kích hoạt (activation function) — lấy cảm hứng từ tế bào thần kinh sinh học. Tên đầy đủ: Rectified Linear Unit.

**Làm gì?**

```
Công thức: ReLU(x) = max(0, x)

Giá trị âm  → về 0    (đặc trưng không kích hoạt tại đây)
Giá trị dương → giữ   (đặc trưng kích hoạt tại đây, mạnh bao nhiêu giữ nguyên)
```

**Ví dụ:**

```
Trước ReLU: [-1.82,  0.47,  1.62, -0.93,  0.21, -1.45,  0.88]
Sau ReLU:   [    0,  0.47,  1.62,     0,  0.21,     0,  0.88]
                 ↑              ↑              ↑
           không kích hoạt  kích hoạt  không kích hoạt
```

**Tại sao cần ReLU ở đây — giữa 2 lớp Conv?**

Nếu không có ReLU, 2 lớp Conv liên tiếp sẽ "sụp" thành 1 lớp:

```
Không có ReLU:
Conv 2 output = W2 × (W1 × x) = (W2 × W1) × x = W_tổng × x
→ Dù có 2 lớp Conv, kết quả chỉ bằng 1 lớp Conv duy nhất
→ Lãng phí, không học thêm được gì

Có ReLU:
Conv 1 → ReLU → Conv 2
→ ReLU phá vỡ tính tuyến tính
→ Conv 2 thực sự học được điều mới từ output của Conv 1
```

**Ý nghĩa trong HAR (nhận dạng hoạt động):**

```
Filter phát hiện "rung mạnh theo trục X":

t1:  0.00  → không rung mạnh ở đây (bị cắt về 0)
t5:  1.62  → rung mạnh ở đây (giữ nguyên)
t9:  0.00  → không rung mạnh ở đây (bị cắt về 0)
t12: 2.14  → rung rất mạnh ở đây (giữ nguyên)

→ Feature map sau ReLU: bản đồ thưa thớt
  chỉ "sáng lên" tại những nơi pattern thực sự xuất hiện
```

---

### Bước 4: Conv Layer 2 (kernel size = 5)

**Là gì?**
Lớp tích chập thứ hai, giống Conv 1 về cấu trúc.

**Tại sao cần Conv 2 sau khi đã có Conv 1?**

Conv 1 phát hiện các pattern đơn giản, cục bộ. Conv 2 nhìn vào **các pattern đó** và học cách kết hợp chúng thành pattern phức tạp hơn:

```
Conv 1 phát hiện (ví dụ):
→ "Có rung mạnh tại t5"
→ "Có tăng gia tốc đều tại t8–t12"
→ "Có thay đổi đột ngột tại t15"

Conv 2 kết hợp (ví dụ):
→ "Rung mạnh + tăng gia tốc đều + thay đổi đột ngột
   = đặc trưng của hoạt động chạy nước rút"
```

Thêm vào đó, vì Conv 2 nhìn vào feature map của Conv 1, mỗi vị trí trong feature map đó đã đại diện cho 5 timestamp gốc. Conv 2 nhìn 5 vị trí của feature map → thực chất nhìn được **5×5 = 25 timestamp gốc**:

```
Conv 1 (kernel=5): nhìn 5 timestamp gốc → 1 giá trị
Conv 2 (kernel=5): nhìn 5 giá trị đó   → mỗi giá trị đại diện 5 timestamp
                                         → thực chất nhìn 25 timestamp gốc
```

---

### Bước 5: Batch Normalization (BN) lần 2

**Là gì?**
Lớp chuẩn hóa thứ hai, giống BN lần 1 về cơ chế.

**Tại sao cần BN lần 2 — ngay trước skip connection?**

Đây là điểm đặc biệt quan trọng: BN lần 2 đảm bảo output của nhánh chính F(x) có **cùng thang đo** với input gốc x trước khi thực hiện phép cộng skip connection:

```
Nếu không có BN lần 2:
x    = [-1.82,  0.47,  1.62]   (thang đo ~[-2, 2])
F(x) = [512,   -234,   891]    (thang đo ~[-1000, 1000])

Phép cộng: x + F(x) = [510,  -233.5,  892.6]
→ x bị "chìm nghỉm", gần như không có tác dụng
→ Skip connection mất ý nghĩa

Có BN lần 2:
x    = [-1.82,  0.47,  1.62]   (thang đo ~[-2, 2])
F(x) = [-0.34,  0.12,  0.89]   (thang đo ~[-2, 2] sau BN)

Phép cộng: x + F(x) = [-2.16,  0.59,  2.51]
→ Cả x và F(x) đều đóng góp cân bằng
→ Skip connection hoạt động đúng ý nghĩa
```

---

### Bước 6: Skip Connection (Phép cộng)

**Là gì?**
Kết nối tắt từ đầu vào của RAB thẳng đến cuối RAB, thực hiện phép **cộng** (không phải ghép nối):

```
Output = F(x) + x

Trong đó:
x    = input gốc của RAB (đi qua skip connection, không thay đổi)
F(x) = kết quả sau Conv1 → BN1 → ReLU → Conv2 → BN2
```

**Tại sao là phép cộng, không phải ghép nối?**

```
Ghép nối (Concatenate):
x     = [1, 2, 3]
F(x)  = [4, 5, 6]
Kết quả = [1, 2, 3, 4, 5, 6]  ← dài gấp đôi

Cộng (Add) — cái RAB dùng:
x     = [1, 2, 3]
F(x)  = [4, 5, 6]
Kết quả = [5, 7, 9]  ← cùng độ dài
```

Phép cộng giúp **cập nhật thêm thông tin** vào cùng một đặc trưng, không tạo thêm chiều mới.

**Ý nghĩa sâu hơn — tại sao skip connection giúp học tốt hơn:**

```
Không có skip connection — Conv phải học từ đầu:
Output = H(x)  ← học toàn bộ mapping từ đầu, rất khó

Có skip connection — Conv chỉ học phần khác biệt:
Output = F(x) + x
→ F(x) = Output - x  ← chỉ học phần BỔ SUNG so với input
→ Dễ học hơn nhiều
```

Ví dụ cụ thể:

```
Input x tại timestamp t5:
"Chuyển động ngang = 0.82"

Conv học thêm được:
F(x) = "+0.12 vì phát hiện có nhịp điệu"

Output = 0.82 + 0.12 = 0.94
"Chuyển động ngang có nhịp điệu = 0.94"

→ Conv không cần học lại "chuyển động ngang = 0.82"
  (đã có sẵn qua skip connection)
→ Chỉ cần học thêm "+0.12 có nhịp điệu"
```

**Vai trò bảo hiểm của skip connection:**

```
Trường hợp xấu: Conv không học được gì thêm
→ F(x) ≈ 0
→ Output = F(x) + x ≈ 0 + x = x
→ Thông tin gốc được giữ nguyên hoàn toàn
→ RAB không làm hại, chỉ có thể làm tốt hơn hoặc giữ nguyên
```

---

## 6. Tại sao chồng 3 RAB?

**Lưu ý:** Bài báo không giải thích lý thuyết tại sao chọn 3 RAB. Con số 3 được xác định qua thực nghiệm tương tự như các lựa chọn khác trong ablation study.

Tuy nhiên, về mặt nguyên lý, 3 RAB tạo ra quá trình học theo **tầng bậc từ đơn giản đến phức tạp**:

### RAB 1 — Đặc trưng cấp thấp

```
Đầu vào: Projected embedding (thông tin kết hợp Acce + Gyro)

RAB 1 học:
→ "Có rung động mạnh tại đây không?"
→ "Tín hiệu đang tăng hay giảm?"
→ "Có sự thay đổi đột ngột không?"
→ "Tần suất dao động nhanh hay chậm?"

Đặc trưng đầu ra: Đơn giản, cục bộ, dễ nhận biết
```

### RAB 2 — Đặc trưng cấp trung

```
Đầu vào: Output của RAB 1

RAB 2 kết hợp các đặc trưng đơn giản thành pattern có ý nghĩa hơn:
→ "Rung động mạnh + tăng đều đặn = đang tăng tốc"
→ "Thay đổi đột ngột + rồi ổn định = vừa dừng lại"
→ "Dao động đều + nhịp nhàng = đang bước đi"

Đặc trưng đầu ra: Phức tạp hơn, mang ý nghĩa chuyển động
```

### RAB 3 — Đặc trưng cấp cao (toàn cục)

```
Đầu vào: Output của RAB 2

RAB 3 tổng hợp thành đặc trưng toàn cục:
→ "Tăng tốc + dao động đều + nhịp nhanh = đang chạy"
→ "Dừng lại + dao động nhẹ + nhịp chậm = đang đi bộ"
→ "Thay đổi đột ngột + rồi không dao động = vừa ngồi xuống"

Đặc trưng đầu ra: Global features — đủ phong phú
để TransEncoder xử lý tiếp
```

**Tại sao không dùng ít hơn hoặc nhiều hơn?**

```
1 RAB: Chỉ học đặc trưng cấp thấp, không đủ phong phú
       → Nhầm lẫn các hoạt động tương tự nhau

10 RAB: Học quá sâu, bắt đầu học cả nhiễu trong dữ liệu
        → Hoạt động tốt khi huấn luyện nhưng kém khi gặp dữ liệu mới
        → Tốn nhiều tài nguyên tính toán hơn mà ít cải thiện

3 RAB: Điểm cân bằng giữa độ phong phú của đặc trưng
        và chi phí tính toán
```

---

## 7. Hành trình dữ liệu qua MLConvNet_2

Hãy theo dõi tín hiệu gia tốc kế (Acce-X, Acce-Y, Acce-Z) từ đầu đến cuối:

### Trước MLConvNet_2 (tín hiệu thô sau MLConvNet_1):

```
Timestamp:    t1      t2      t3    ...   t128
Đặc trưng 1: [0.82]  [1.34]  [0.21] ...  [0.67]  ← tổng hợp từ Acce + Gyro
Đặc trưng 2: [2.15]  [0.03]  [1.87] ...  [0.45]
...
Đặc trưng N: [0.55]  [0.78]  [1.23] ...  [0.89]

Ý nghĩa: đặc trưng cơ bản từ cảm biến, chưa đủ phức tạp
```

### Sau RAB 1:

```
Đặc trưng 1: [0.94]  [1.45]  [0.00] ...  [0.78]
             ↑
             0.82 (gốc) + 0.12 (học thêm: có nhịp điệu)

Ý nghĩa: đặc trưng được tinh chỉnh thêm thông tin đơn giản
→ "chuyển động có nhịp điệu hay không"
→ "tín hiệu đang tăng hay giảm"
```

### Sau RAB 2:

```
Đặc trưng 1: [1.05]  [1.52]  [0.00] ...  [0.84]
             ↑
             0.94 (từ RAB 1) + 0.11 (học thêm: nhịp đều, tần suất cao)

Ý nghĩa: đặc trưng phức tạp hơn
→ "chuyển động có nhịp đều, tần suất cao"
→ Bắt đầu gợi ý các hoạt động cụ thể
```

### Sau RAB 3 (Global Features):

```
Đặc trưng 1: [1.12]  [1.58]  [0.00] ...  [0.91]
             ↑
             1.05 (từ RAB 2) + 0.07 (học thêm: kết hợp với Gyro ổn định)

Ý nghĩa: đặc trưng toàn cục
→ "chuyển động ngang có nhịp đều, tần suất cao, trục Z ổn định
   = rất có thể đang chạy"
→ Sẵn sàng đưa vào TransEncoder
```

---

## 8. Đầu ra của MLConvNet_2

Đầu ra là **Global Features** — tập đặc trưng toàn cục đã được trích xuất và tinh chỉnh qua 3 RAB:

```
Đầu ra MLConvNet_2:

Timestamp:    t1      t2      t3    ...   t128
Đặc trưng 1: [1.12]  [1.58]  [0.00] ...  [0.91]
Đặc trưng 2: [0.00]  [0.87]  [1.34] ...  [0.00]
...
Đặc trưng k: [0.45]  [0.00]  [0.67] ...  [1.23]
```

Các giá trị này không còn đơn giản là "gia tốc theo trục X" nữa — chúng là những **đặc trưng trừu tượng, giàu ý nghĩa** về chuyển động, tư thế, nhịp điệu, và các pattern phức tạp của hoạt động con người.

Đây chính là đầu vào cho **TransEncoder** để tiếp tục mô hình hóa các mối quan hệ thời gian dài hạn giữa các timestamp.

---

## 9. Tóm tắt ý nghĩa các tham số

| Tham số | Giá trị | Ý nghĩa |
|---------|---------|---------|
| Số RAB | 3 | Số tầng học đặc trưng; xác định qua thực nghiệm |
| Kernel size (Conv) | 5 | Số timestamp được nhìn mỗi lần; lớn hơn MLConvNet_1 (=3) để bắt pattern toàn cục hơn |
| Stride (Conv) | 1 | Kernel trượt từng bước 1 timestamp; giữ nguyên độ dài chuỗi |
| Số Conv trong RAB | 2 | Con 1 học pattern đơn giản, Conv 2 kết hợp thành pattern phức tạp hơn |
| Số BN trong RAB | 2 | BN 1: cân bằng trước ReLU; BN 2: cân bằng trước skip connection |
| Số ReLU trong RAB | 1 | Chỉ 1 ReLU ở giữa 2 Conv; không có ReLU sau skip connection |
| Skip connection | Phép cộng (+) | Bảo toàn thông tin gốc; giúp mô hình chỉ học phần bổ sung |

---

*Tài liệu này dựa trên bài báo: "MLConvTrans: Multi-Level Convolutional Transformer for Wearable Sensor Based Human Activity Recognition" — Vuong et al., Neural Processing Letters (2026)*
