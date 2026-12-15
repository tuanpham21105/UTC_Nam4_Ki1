# Bài tập Phân vùng ảnh

**Phạm Minh Tuấn - 231230946**

---

# Phần B

*(20 câu trắc nghiệm – đáp án và giải thích ngắn gọn)*

**Bài 1.** Đáp án **B** – Mục đích chính của phân vùng ảnh là chia ảnh thành các vùng đồng nhất, có ý nghĩa.

**Bài 2.** Đáp án **C** – Diện tích bằng nhau không thuộc định nghĩa hình thức của phân vùng.

**Bài 3.** Đáp án **A** – Phân ngưỡng toàn cục tốt nhất khi histogram có hai đỉnh tách rõ, khe sâu.

**Bài 4.** Đáp án **D** – Ngưỡng lặp cập nhật T = (m1+m2)/2.

**Bài 5.** Đáp án **B** – Otsu chọn k\* cực đại phương sai giữa lớp σ²_B.

**Bài 6.** Đáp án **A** – σ²_G = σ²_B + σ²_W (phương sai toàn cục = phương sai giữa lớp + phương sai trong lớp).

**Bài 7.** Đáp án **C** – η = 0,95 cho biết hai lớp tách biệt rõ ràng.

**Bài 8.** Đáp án **D** – Otsu chỉ dựa trên histogram chuẩn hóa.

**Bài 9.** Đáp án **A** – Đối tượng chiếm tỉ lệ rất nhỏ, Otsu thường cho ngưỡng lệch về phía nền vì đỉnh đối tượng bị lấn át.

**Bài 10.** Đáp án **C** – Văn bản scan tối dần về một góc nên dùng phân ngưỡng thích nghi cục bộ.

**Bài 11.** Đáp án **A** – Với Niblack tách chữ tối trên nền sáng, k thường chọn âm (khoảng −0,2).

**Bài 12.** Đáp án **D** – Region growing bắt buộc phải có điểm hạt và tiêu chí tương tự.

**Bài 13.** Đáp án **B** – Nếu so với trung bình vùng cập nhật liên tục thay vì giá trị hạt, kết quả có thể phụ thuộc thứ tự duyệt.

**Bài 14.** Đáp án **C** – Bước tách trong tách–hợp thường dùng cây tứ phân (quadtree).

**Bài 15.** Đáp án **B** – Khối 4×4 có max−min = 35−20 = 15 > 10 (vị từ P không thỏa) → tách khối thành 4 khối con 2×2.

**Bài 16.** Đáp án **A** – Vùng theo 8-liên thông chứa vùng theo 4-liên thông (lớn hơn hoặc bằng).

**Bài 17.** Đáp án **D** – Cửa sổ quá nhỏ so với bề dày nét → phần lõi nét bị gán nhầm thành nền vì cửa sổ nằm trọn trong đối tượng.

**Bài 18.** Đáp án **C** – Làm trơn ảnh trước Otsu nhằm làm hai đỉnh histogram nhọn hơn, khe giữa sâu hơn.

**Bài 19.** Đáp án **D** – Số thành phần 8-liên thông nhỏ hơn hoặc bằng số thành phần 4-liên thông.

**Bài 20.** Đáp án **C** – Thủy vân nhúng vào vùng texture cao vì hệ thị giác người ít nhạy với thay đổi ở vùng này, nên dấu khó nhận thấy và có thể nhúng mạnh hơn.

---

# Phần C

### Bài 1. Chứng minh và diễn giải (Otsu)

Phương sai toàn cục của ảnh có thể phân tách thành: σ²_G = σ²_B(k) + σ²_W(k), với σ²_G là hằng số không phụ thuộc k (chỉ phụ thuộc vào toàn bộ histogram). Vì tổng này không đổi, cực đại σ²_B(k) tương đương cực tiểu σ²_W(k) — hai bài toán tối ưu là một. Khi đã có tổng tích lũy ω₀(k) và m(k) tính đệ quy (ω₀(k) = ω₀(k−1) + pₖ, m(k) = m(k−1) + k·pₖ), mỗi bước k chỉ tốn O(1) để cập nhật và tính σ²_B(k), nên duyệt toàn bộ L mức xám chỉ tốn O(L), thay vì phải tính lại trung bình từng lớp từ đầu cho mỗi k (sẽ tốn O(L²)).

### Bài 2. So sánh có điều kiện (ngưỡng lặp vs Otsu)

Ngưỡng lặp không có tiêu chí tối ưu toàn cục rõ ràng — nó chỉ là điểm bất động của phép lặp trung bình hai nhóm, hội tụ nhanh nhưng không đảm bảo tối ưu thống kê. Otsu có tiêu chí tối ưu rõ ràng (cực đại phương sai giữa lớp), đảm bảo tối ưu toàn cục trên histogram rời rạc. Về chi phí: ngưỡng lặp cần nhiều vòng duyệt ảnh O(N·số_vòng_lặp); Otsu chỉ cần một lần duyệt ảnh để dựng histogram O(N) cộng O(L) để tìm k\*, thường nhanh hơn. Khi hai lớp có kích thước chênh lệch lớn, cả hai phương pháp đều có xu hướng bị kéo lệch về phía lớp lớn hơn (vì đều không có trọng số cân bằng giữa hai lớp theo một cách chống lệch). Hai phương pháp cho cùng ngưỡng khi histogram có hai đỉnh đối xứng, tách rõ và hai lớp có kích thước xấp xỉ bằng nhau — khi đó cả hai đều hội tụ về điểm giữa hai đỉnh.

### Bài 3. Thiết kế giải pháp (biển số xe ban đêm, có lóa đèn pha)

**Tiền xử lý:** lọc Gauss hoặc median để giảm nhiễu hạt (grain noise) do điều kiện thiếu sáng; áp dụng cân bằng histogram cục bộ (CLAHE) để giảm chênh lệch độ sáng do lóa đèn pha cục bộ.

**Phân ngưỡng:** dùng ngưỡng thích nghi cục bộ (kiểu Niblack/Sauvola) thay vì Otsu toàn cục, vì ánh sáng không đều (có vùng lóa rất sáng, vùng còn lại tối) khiến histogram toàn ảnh không còn hai đỉnh rõ ràng.

**Hậu xử lý:** dùng các phép toán hình thái học (đóng rồi mở) để loại nhiễu nhỏ và nối liền nét ký tự bị đứt; gán nhãn thành phần liên thông để tách từng ký tự; lọc theo kích thước và tỉ lệ khung hình để loại các vùng không phải ký tự (ví dụ đốm sáng do lóa đèn).

### Bài 4. Phân tích hạn chế (region growing)

**Tràn vùng:** xảy ra khi biên đối tượng có độ chênh giá trị nhỏ (gradient yếu) — tiêu chí đơn giản dạng |f − f_hạt| ≤ T vẫn thỏa mãn qua vùng biên mờ, khiến vùng lan sang cả nền.

**Nhạy vị trí hạt:** vì giá trị tại các điểm hạt khác nhau (do nhiễu hoặc không đồng nhất cục bộ) dẫn đến kết quả phát triển vùng khác nhau dù cùng một đối tượng.

**Khắc phục:** kết hợp tiêu chí gradient (dừng lan truyền khi gặp biên có gradient cao); chọn hạt tự động (nhiều hạt hoặc dựa trên thống kê cục bộ thay vì chọn thủ công); so sánh với trung bình vùng cập nhật liên tục thay vì giá trị hạt cố định (giảm nhạy với nhiễu tại điểm hạt, dù có thể tăng phụ thuộc thứ tự duyệt).

**Tách – hợp khắc phục:** giải quyết được vấn đề nhạy vị trí điểm hạt (không cần chọn hạt, chia đều theo quadtree), nhưng không khắc phục hoàn toàn hiện tượng tràn biên, vì ranh giới khối vuông cứng của quadtree có thể không khớp với biên thực của đối tượng.

### Bài 5. Liên hệ nghiên cứu (thủy vân số theo vùng)

Trong lược đồ thủy vân dựa trên vùng, vị trí nhúng dấu phụ thuộc vào ranh giới các vùng được phân. Nếu phân vùng trên ảnh gốc và ảnh đã nén JPEG cho kết quả khác nhau (do nén làm thay đổi giá trị pixel, đặc biệt quanh biên khối DCT 8×8), ranh giới vùng nhúng dấu sẽ bị lệch so với lúc nhúng ban đầu, khiến bên trích xuất không xác định đúng vùng chứa dấu — dẫn đến mất đồng bộ và không khôi phục được dấu dù dữ liệu chưa bị phá hủy hoàn toàn. Trong các phương pháp đã học, phân ngưỡng toàn cục (đặc biệt Otsu) có tính ổn định cao hơn so với region growing hay ngưỡng thích nghi cục bộ, vì nó dựa trên thống kê histogram toàn ảnh, ít bị ảnh hưởng bởi các biến động nhỏ cục bộ do nén JPEG gây ra, trong khi region growing và ngưỡng thích nghi rất nhạy với thay đổi giá trị pixel tại vùng lân cận nhỏ.

---

# Phần D

### Bài 1. Ngưỡng lặp

Ảnh 4×4:

```
10  12  15  200
11  14 190  210
13 180  205 220
16 185  198 215
```

**Khởi tạo:** Tổng 16 điểm ảnh = 1894 → T₀ = 1894/16 = **118.375**

**Vòng lặp 1 (T = 118.375):**
- G1 (f > T): {200, 190, 210, 180, 205, 220, 185, 198, 215} → m1 = 1803/9 = 200.333
- G2 (f ≤ T): {10, 12, 15, 11, 14, 13, 16} → m2 = 91/7 = 13
- T_mới = (200.333 + 13)/2 = **106.667**
- |ΔT| = 11.71 > 0.5 → tiếp tục

**Vòng lặp 2 (T = 106.667):**
- Phân nhóm không đổi so với vòng 1
- T_mới = 106.667, |ΔT| = 0 < 0.5 → **dừng**

**Ngưỡng hội tụ: T\* ≈ 106.67**

**Ảnh nhị phân kết quả (g=1 nếu f>T, ngược lại 0):**

```
0  0  0  1
0  0  1  1
0  1  1  1
0  1  1  1
```

### Bài 2. Otsu

Histogram (N = 36): h = [3, 6, 7, 2, 1, 4, 8, 5] với i = 0..7

m_G = (Σ i·h_i)/36 = 133/36 = **3.6944**

| k | ω₀(k) | m(k) | σ²_B(k) |
|---|-------|------|---------|
| 0 | 0.0833 | 0 | 1.24 |
| 1 | 0.2500 | 0.1667 | 3.06 |
| 2 | 0.4444 | 0.5556 | 4.78 |
| 3 | 0.5000 | 0.7222 | **5.06** |
| 4 | 0.5278 | 0.8333 | 5.00 |
| 5 | 0.6389 | 1.3889 | 4.09 |
| 6 | 0.8611 | 2.7222 | 1.76 |

→ **k\* = 3** (σ²_B đạt cực đại = 5.0625)

σ²_G ≈ **5.823**

**Độ đo tách lớp:** η = σ²_B(k\*)/σ²_G = 5.0625/5.823 ≈ **0.869**

### Bài 3. Tách – hợp (Split & Merge)

Ảnh 8×8, vị từ P: max − min ≤ 10, khối nhỏ nhất 2×2.

**(a) Bước tách:**

Toàn ảnh (8×8): max−min = 136 > 10 → tách thành 4 khối 4×4:

| Khối | Vị trí | min | max | max−min | Kết luận |
|------|--------|-----|-----|---------|----------|
| Q1 | hàng0-3, cột0-3 | 20 | 24 | 4 | lá, mean=21.81 |
| Q2 | hàng0-3, cột4-7 | 80 | 85 | 5 | lá, mean=81.94 |
| Q3 | hàng4-7, cột0-3 | 21 | 25 | 4 | lá, mean=22.81 |
| Q4 | hàng4-7, cột4-7 | 60 | 155 | 95 | tách tiếp |

Q4 tách thành 4 khối 2×2:

| Khối | Vị trí | min | max | max−min | mean |
|------|--------|-----|-----|---------|------|
| Q4a | hàng4-5, cột4-5 | 60 | 63 | 3 | 61.50 |
| Q4b | hàng4-5, cột6-7 | 150 | 155 | 5 | 152.00 |
| Q4c | hàng6-7, cột4-5 | 90 | 95 | 5 | 92.75 |
| Q4d | hàng6-7, cột6-7 | 150 | 156 | 6 | 153.25 |

Cây tứ phân: Gốc(8×8) → {Q1, Q2, Q3, Q4} → Q4 → {Q4a, Q4b, Q4c, Q4d} → 7 khối lá.

**(b) Bước hợp:**
- Q1 ∪ Q3 (kề cạnh, dải 20–25, diff=5≤10) → **hợp**
- Q4b ∪ Q4d (kề cạnh, dải 150–156, diff=6≤10) → **hợp**
- Các cặp còn lại chênh lệch giá trị >10 → không hợp

**Kết quả cuối cùng: 5 vùng**

| Vùng | Số điểm | Trung bình |
|------|---------|-----------|
| R1 = Q1∪Q3 | 32 | 22.31 |
| R2 = Q2 | 16 | 81.94 |
| R3 = Q4a | 4 | 61.50 |
| R4 = Q4b∪Q4d | 8 | 152.63 |
| R5 = Q4c | 4 | 92.75 |

### Bài 4. Phát triển vùng

Ảnh 5×5, điểm hạt (2,2) với f(hạt)=56, tiêu chí |f−56|≤10 (f∈[46,66]), 4-liên thông.

**Vùng kết quả (12 điểm, liên thông với hạt):**

```
(0,0)=50  (0,1)=52
(1,0)=48  (1,1)=55  (1,2)=58
(2,0)=47  (2,1)=53  (2,2)=56  (2,3)=60
          (3,1)=51  (3,2)=54  (3,3)=57
```

Các điểm còn lại (ví dụ (0,2)=90, (3,0)=90…) vượt ngưỡng hoặc không liên thông với vùng.

- Số điểm trong vùng: **12**
- Giá trị trung bình vùng: 641/12 ≈ **53.42**

### Bài 5. Gán nhãn thành phần liên thông

Ảnh nhị phân 6×6:

```
1 1 0 0 1 0
1 0 0 1 1 0
0 0 1 0 0 0
0 1 1 0 1 1
0 0 0 0 1 0
1 0 0 0 0 1
```

**Theo 4-liên thông: 6 thành phần**

| Nhãn | Các điểm |
|------|----------|
| A | (0,0),(0,1),(1,0) |
| B | (0,4),(1,3),(1,4) |
| C | (2,2),(3,1),(3,2) |
| D | (3,4),(3,5),(4,4) |
| E | (5,0) |
| F | (5,5) |

**Theo 8-liên thông: 4 thành phần** (B và C gộp vì (1,3)-(2,2) kề chéo; D và F gộp vì (4,4)-(5,5) kề chéo)

| Nhãn | Các điểm |
|------|----------|
| A | (0,0),(0,1),(1,0) |
| BC | (0,4),(1,3),(1,4),(2,2),(3,1),(3,2) |
| DF | (3,4),(3,5),(4,4),(5,5) |
| E | (5,0) |

(Phù hợp lý thuyết: số thành phần 8-liên thông ≤ số thành phần 4-liên thông.)
