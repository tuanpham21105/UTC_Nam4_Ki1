# MLConvNet_2 và khối RAB
### Phần 3 trong dàn ý thuyết trình MLConvTrans — thời lượng gợi ý 4–5 phút

---

## 1. Vị trí của MLConvNet_2 trong kiến trúc tổng thể

Theo Hình 2 (trang 6 của bài báo), MLConvTrans gồm bốn khối nối tiếp:

```
MLConvNet_1  →  MLConvNet_2  →  TransEncoder  →  Classifier
(Conv Embedding)   (3 × RAB)      (2 encoder)      (phân loại)
```

- **MLConvNet_1** (đã trình bày ở Phần 2): mỗi cảm biến (gia tốc kế, con quay) đi qua một nhánh Conv Embedding riêng — 3 lớp Conv1D (kernel = 3) xen 3 lớp MaxPool — rồi **ghép (concatenate)** hai nhánh lại.
- **MLConvNet_2**: nhận bảng đặc trưng đã ghép làm đầu vào, cho đi qua **3 khối RAB (Residual Attention Block)** nối tiếp.
- Đầu ra của MLConvNet_2 mới được cộng thêm **Position Embedding** và đưa vào TransEncoder.

**Vai trò cốt lõi:** đây là nơi **hai cảm biến bắt đầu thật sự tương tác với nhau** (vì mỗi bộ lọc Conv của RAB quét qua tất cả các kênh đã ghép), đồng thời **mở rộng trường nhìn thời gian** nhờ kernel lớn hơn (kernel = 5 thay vì 3).

> *Slide tham chiếu: Slide 10 (sơ đồ tổng thể), Slide 12 (Conv Embedding và RAB), Hình 2 – trang 6, Hình 3 – trang 7 của bài báo.*

---

## 2. Cấu trúc một khối RAB (Hình 3b, trang 7)

Theo Bảng 2 của bài báo, cấu hình RAB là:

> **"2 Conv (kernel size = 5, strides = 1), BN, ReLU activation"**

Đọc đúng theo Hình 3(b), trình tự đầy đủ bên trong một RAB là:

```
Đầu vào x
   │
   ├──────────────────────────────┐   (đường tắt / skip connection)
   │                               │
  Conv (k = 5)                     │
   │                               │
  BatchNorm 1                      │
   │                               │
  ReLU                             │
   │                               │
  Conv (k = 5)                     │
   │                               │
  BatchNorm 2  = F(x)              │
   │                               │
   └──────────── (+) ◄─────────────┘
               │
             ReLU
               │
          Đầu ra RAB
```

Viết dưới dạng công thức:

**RAB(x) = ReLU( F(x) + x )**, trong đó **F(x) = BN(Conv(ReLU(BN(Conv(x))))**

- **Conv thứ nhất** (kernel 5): quét 5 vị trí liên tiếp trên *tất cả* các cột đặc trưng (tức tất cả các kênh đã ghép từ gia tốc và con quay) → đây chính là nơi bắt đầu **trộn thông tin giữa hai cảm biến**.
- **BatchNorm 1**: chuẩn hóa theo từng kênh, dựa trên thống kê của cả nhóm dữ liệu (batch).
- **ReLU**: giữ số dương, đưa số âm về 0 — tạo tính phi tuyến.
- **Conv thứ hai** (kernel 5): tiếp tục trích đặc trưng từ kết quả đã qua ReLU.
- **BatchNorm 2**: chuẩn hóa lần nữa, cho ra nhánh F(x) — cùng kích thước với đầu vào x để có thể cộng được.
- **Đường tắt (skip connection)**: cộng trực tiếp x gốc với F(x), không qua biến đổi nào.
- **ReLU cuối**: áp dụng sau phép cộng, cho ra đầu ra cuối cùng của khối.

> *Slide tham chiếu: Slide 23 (sơ đồ khối RAB), Slide 24–28 (tính tay từng bước).*

---

## 3. Ví dụ tính tay minh họa (theo Slide 24–28)

Dữ liệu dùng để minh họa: bảng đặc trưng đã ghép H (6 thời điểm × 2 cột, một cột đại diện gia tốc, một cột đại diện con quay). **Đây là số minh họa để giải thích cách tính, không phải trọng số thật của mô hình.**

| Bước | Thao tác | Kết quả (minh họa) |
|---|---|---|
| H ban đầu | — | giữ riêng để cộng ở cuối |
| Conv 1 (k=5) | quét 5 điểm lân cận trên cả 2 cột | dãy số mới cho mỗi vị trí |
| BN 1 | chuẩn hóa theo kênh: (x − μ)/σ | có thể ra số âm |
| ReLU | max(0, x) | số âm → 0, số dương giữ nguyên |
| Conv 2 (k=5) | tiếp tục trích đặc trưng | dãy số mới |
| BN 2 = F(H) | chuẩn hóa lần 2 | nhánh biến đổi hoàn chỉnh |
| H + F(H) | cộng theo từng ô | đường tắt phát huy tác dụng |
| ReLU cuối | max(0, x) | đầu ra cuối của một RAB |

Ví dụ cụ thể tại một hàng: H gốc = [1.50, 1.55]; F(H) tại vị trí đó ≈ [0.51, −0.58] → H + F(H) ≈ [2.01, 0.97] → sau ReLU vẫn giữ nguyên vì cả hai số đều dương.

**Ba khối RAB xếp nối tiếp**: đầu ra của RAB trước là đầu vào của RAB sau, bảng dữ liệu luôn giữ nguyên số vị trí thời gian và số cột đặc trưng xuyên suốt ba khối.

---

## 4. Vì sao thiết kế như vậy?

| Thành phần | Lý do thiết kế |
|---|---|
| **Kết nối tắt (skip connection)** | Khi lan truyền ngược, đạo hàm qua phép cộng có hệ số "+1" → giúp gradient không bị triệt tiêu khi mạng sâu, học ổn định hơn. |
| **BatchNorm đặt sau Conv** | Chuẩn hóa thang số trước khi đưa qua phi tuyến ReLU, giúp huấn luyện ổn định. |
| **Không có ReLU ngay trước phép cộng** | Nhánh F(x) được cộng trực tiếp (không chặn số âm) để giữ được thông tin đầy đủ trước khi cộng với x; ReLU chỉ áp dụng *sau* phép cộng. |
| **Giữ nguyên kích thước tensor** | x và F(x) phải cùng kích thước để cộng được từng ô — đây là điều kiện bắt buộc của residual connection. |
| **Kernel = 5 (lớn hơn kernel = 3 ở MLConvNet_1)** | Mở rộng trường nhìn thời gian (receptive field) theo từng tầng. |

### Trường nhìn (receptive field) tăng dần qua các tầng

- Sau Conv Embedding (MLConvNet_1, kernel 3, 3 lớp): trường nhìn ≈ **10 mốc thời gian**.
- Qua mỗi RAB (kernel 5, 2 lớp Conv liên tiếp): trường nhìn tăng thêm 8 mốc mỗi khối.
- Qua 3 khối RAB: 10 → 18 → 26 → **34 mốc thời gian**.

→ Bảng 7 trong bài báo (so sánh kernel 3–3, 3–5, 3–3... các cấu hình kernel) cho thấy cấu hình **"kernel 3 ở MLConvNet_1, kernel 5 ở MLConvNet_2" (K-Sizes 2)** cho kết quả tốt nhất trên cả 6 bộ dữ liệu, ví dụ UCI-HAR đạt 98.26% so với 94.48% (K-Sizes 1) và 95.86% (K-Sizes 3).

> *Slide tham chiếu: Slide 61 (so sánh 3 cấu hình kernel), Bảng 7 và Hình 9 – trang 18–19 của bài báo.*

---

## 5. Keynotes cần nhấn mạnh khi thuyết trình

1. **Mỗi bộ lọc Conv của RAB cộng qua tất cả các kênh** đã ghép → đây chính là nơi thông tin từ gia tốc kế và con quay thực sự được *trộn* với nhau, chứ không chỉ "đặt cạnh nhau" như ở bước ghép của MLConvNet_1.
2. Từ **"toàn cục" (global)** mà bài báo dùng cho MLConvNet_2 là **tương đối**: trường nhìn 34 mốc chỉ phủ khoảng 1/4 cửa sổ 128 mốc — phần quan hệ tầm xa còn lại do **TransEncoder** đảm nhiệm ở bước tiếp theo.
3. Tên gọi **"Residual Attention Block"** có chữ "Attention" nhưng theo đúng Hình 3(b), khối này **không hề có cơ chế attention** — chỉ gồm Conv, BatchNorm, ReLU và kết nối tắt (residual). Cơ chế attention thật sự nằm ở TransEncoder (Phần 4).

---

## 6. Các câu hỏi phản biện thường gặp và gợi ý trả lời

**Q1. Tên "Residual Attention Block" nhưng không thấy attention ở đâu?**
→ Đúng, theo Hình 3(b) khối này chỉ gồm Conv, BN, ReLU và kết nối tắt — không có cơ chế attention nào. Nên nói thẳng đây là một khối phần dư (residual block) thông thường; attention thực sự chỉ xuất hiện ở khối TransEncoder phía sau.

**Q2. Khối RAB có gì khác với khối cơ bản (basic block) của ResNet?**
→ Về mặt cấu trúc gần như giống hệt ResNet bản 1D (Conv–BN–ReLU–Conv–BN–cộng–ReLU). Đóng góp của bài không nằm ở việc phát minh ra residual block mới, mà ở **vị trí và vai trò** của nó trong kiến trúc nhiều mức (multi-level) kết hợp với TransEncoder phía sau.

**Q3. Có thí nghiệm ablation riêng cho RAB không (bỏ skip connection, bỏ BN, đổi số lượng RAB)?**
→ Không. Bảng 5 trong bài chỉ thay đổi *tổng số lớp CNN* nói chung (2, 4, 6, 8 lớp) kết hợp với số lớp Transformer, chứ không tách riêng ra để kiểm chứng từng thành phần bên trong RAB.

**Q4. Văn bản mô tả "BN, ReLU activation" (có vẻ một ReLU) nhưng hình vẽ lại có hai ReLU?**
→ Đây là điểm chưa khớp giữa mô tả bằng lời (Bảng 2) và sơ đồ chi tiết (Hình 3b). Theo đúng Hình 3(b), có **hai lần ReLU**: một lần ở giữa khối (sau BN 1) và một lần sau khi cộng đường tắt. Khi thuyết trình nên nêu rõ đây là điểm không hoàn toàn khớp giữa bảng mô tả và hình vẽ của bài báo.

**Q5. Vì sao chọn kernel = 5 cho RAB, sao không thử thứ tự ngược lại (kernel 5 trước, kernel 3 sau)?**
→ Bảng 7 chỉ thử nghiệm 3 cấu hình: (3,3), (3,5), (5,5) — chưa thử chiều ngược lại (5,3). Trong 3 cấu hình đã thử, (3,5) — tức kernel 3 ở MLConvNet_1 và kernel 5 ở MLConvNet_2 — cho kết quả tốt nhất ở cả 6 bộ dữ liệu, hơn cấu hình tốt thứ nhì (5,5) khoảng 2.1–2.5 điểm phần trăm.

**Q6. Vì sao ba khối RAB mà không phải hai hoặc bốn?**
→ Bài báo không có ablation tách riêng cho *số lượng RAB* trong MLConvNet_2 (chỉ có Bảng 5 thay đổi tổng số lớp CNN nói chung, bao gồm cả Conv Embedding lẫn RAB cộng lại). Ba RAB là lựa chọn cố định trong cấu hình cuối cùng của mô hình (Bảng 2), gắn liền với cấu hình "6 lớp CNN, 2 lớp Transformer" đạt accuracy cao nhất (98.26%) trong Bảng 5.

---

## 7. Tóm tắt một câu

> **MLConvNet_2 dùng ba khối RAB (Conv k=5 → BN → ReLU → Conv k=5 → BN → cộng đường tắt → ReLU) để mở rộng trường nhìn thời gian và trộn thông tin giữa các cảm biến đã ghép, chuẩn bị đặc trưng "gần toàn cục" trước khi đưa vào TransEncoder xử lý quan hệ tầm xa trên toàn bộ cửa sổ 128 mốc.**

---

*Nguồn: Vuong, T.H., Doan, T., Takasu, A. (2026). "MLConvTrans: Multi-Level Convolutional Transformer for Wearable Sensor Based Human Activity Recognition." Neural Processing Letters 58:40. Mục 3.1 (trang 6–7), Bảng 2, Bảng 5, Bảng 7, Hình 2, Hình 3.*
