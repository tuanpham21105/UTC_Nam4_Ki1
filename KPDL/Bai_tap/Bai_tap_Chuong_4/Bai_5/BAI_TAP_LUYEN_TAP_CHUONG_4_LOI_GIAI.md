# LỜI GIẢI BÀI TẬP LUYỆN TẬP CHƯƠNG 4

---

## Bài 1

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 3.2 | 5.8 | 4.1 | 6.7 | 5.0 | 7.3 | 4.6 | 6.1 | 8.2 | 5.5 | 3.9 | 7.0 |
| Y | 12 | 18 | 15 | 22 | 17 | 25 | 14 | 20 | 28 | 19 | 13 | 24 |

### a. Trung bình, trung vị, mode

**X:** sắp xếp: 3.2, 3.9, 4.1, 4.6, 5.0, 5.5, 5.8, 6.1, 6.7, 7.0, 7.3, 8.2

- Trung bình = Σx/12 = **5.617**
- Trung vị = trung bình cộng của 2 giá trị giữa (vị trí 6, 7) = (5.5 + 5.8)/2 = **5.650**
- Mode: tất cả 12 giá trị khác nhau ⇒ **không có mode**

**Y:** sắp xếp: 12, 13, 14, 15, 17, 18, 19, 20, 22, 24, 25, 28

- Trung bình = **18.917**
- Trung vị = (18 + 19)/2 = **18.500**
- Mode: tất cả giá trị khác nhau ⇒ **không có mode**

### b. Boxplot

Tính 5 số tóm tắt (min, Q1, trung vị, Q3, max) và IQR = Q3 − Q1. Biên trên/dưới (whisker) = Q3 + 1.5·IQR và Q1 − 1.5·IQR; điểm ngoài biên là outlier.

| | Min | Q1 | Trung vị | Q3 | Max | IQR | Biên dưới | Biên trên | Outlier |
|---|---|---|---|---|---|---|---|---|---|
| X | 3.2 | 4.475 | 5.650 | 6.775 | 8.2 | 2.300 | 1.025 | 10.225 | không có |
| Y | 12 | 14.75 | 18.500 | 22.5 | 28 | 7.750 | 3.125 | 34.125 | không có |

Vẽ: một trục số, hộp (box) từ Q1 đến Q3 với vạch ngang tại trung vị, hai "râu" (whisker) kéo tới min và max vì không có giá trị nào vượt quá biên trên/dưới.

### c. Chuẩn hóa min-max về [0, 1]

Công thức: v'ᵢ = (vᵢ − min) / (max − min) × (new_max − new_min) + new_min, với new_min=0, new_max=1, tức là v'ᵢ = (vᵢ − min)/(max − min).

Ví dụ cặp thứ i=1: X₁ = 3.2 (= min) ⇒ X'₁ = (3.2−3.2)/(8.2−3.2) = **0.000**; Y₁ = 12 (= min) ⇒ Y'₁ = (12−12)/(28−12) = **0.000**.

Áp dụng công thức cho toàn bộ dãy (min X=3.2, max X=8.2; min Y=12, max Y=28):

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X' | 0.00 | 0.52 | 0.18 | 0.70 | 0.36 | 0.82 | 0.28 | 0.58 | 1.00 | 0.46 | 0.14 | 0.76 |
| Y' | 0.00 | 0.375 | 0.1875 | 0.625 | 0.3125 | 0.8125 | 0.125 | 0.50 | 1.00 | 0.4375 | 0.0625 | 0.75 |

### d. Làm trơn bằng bin means, chia thùng equal-depth, 3 bin

Equal-depth: sắp xếp dữ liệu rồi chia thành 3 thùng có **số lượng phần tử bằng nhau** (12/3 = 4 phần tử/thùng).

**X đã sắp xếp:** 3.2, 3.9, 4.1, 4.6 | 5.0, 5.5, 5.8, 6.1 | 6.7, 7.0, 7.3, 8.2

| Thùng | Giá trị gốc | Trung bình thùng | Giá trị sau làm trơn |
|---|---|---|---|
| Bin 1 | 3.2, 3.9, 4.1, 4.6 | 3.950 | 3.95, 3.95, 3.95, 3.95 |
| Bin 2 | 5.0, 5.5, 5.8, 6.1 | 5.600 | 5.60, 5.60, 5.60, 5.60 |
| Bin 3 | 6.7, 7.0, 7.3, 8.2 | 7.300 | 7.30, 7.30, 7.30, 7.30 |

**Y đã sắp xếp:** 12, 13, 14, 15 | 17, 18, 19, 20 | 22, 24, 25, 28

| Thùng | Giá trị gốc | Trung bình thùng | Giá trị sau làm trơn |
|---|---|---|---|
| Bin 1 | 12, 13, 14, 15 | 13.500 | 13.5, 13.5, 13.5, 13.5 |
| Bin 2 | 17, 18, 19, 20 | 18.500 | 18.5, 18.5, 18.5, 18.5 |
| Bin 3 | 22, 24, 25, 28 | 24.750 | 24.75, 24.75, 24.75, 24.75 |

**Các bước:** (1) sắp xếp dữ liệu tăng dần; (2) chia thành 3 thùng mỗi thùng 4 phần tử liên tiếp (equal-depth); (3) tính trung bình của mỗi thùng; (4) thay toàn bộ giá trị trong thùng bằng trung bình đó.

### e. Hệ số tương quan

r(X,Y) = Σ(xᵢ−x̄)(yᵢ−ȳ) / [√Σ(xᵢ−x̄)² · √Σ(yᵢ−ȳ)²] ≈ **0.9845** → X và Y có tương quan dương rất mạnh (gần tuyến tính).

---

## Bài 2

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 45 | 52 | 38 | 60 | 47 | 55 | 41 | 63 | 50 | 58 | 44 | 49 |
| Y | 120 | 150 | 95 | 180 | 130 | 165 | 105 | 190 | 140 | 170 | 110 | 125 |

### a. Trung bình, trung vị, mode

**X:** sắp xếp: 38, 41, 44, 45, 47, 49, 50, 52, 55, 58, 60, 63

- Trung bình = **50.167**; Trung vị = (49+50)/2 = **49.500**; Mode: không có (mọi giá trị khác nhau)

**Y:** sắp xếp: 95, 105, 110, 120, 125, 130, 140, 150, 165, 170, 180, 190

- Trung bình = **140.000**; Trung vị = (130+140)/2 = **135.000**; Mode: không có

### b. Boxplot

| | Min | Q1 | Trung vị | Q3 | Max | IQR | Biên dưới | Biên trên | Outlier |
|---|---|---|---|---|---|---|---|---|---|
| X | 38 | 44.75 | 49.50 | 55.75 | 63 | 11.00 | 28.25 | 72.25 | không có |
| Y | 95 | 117.5 | 135.0 | 166.25 | 190 | 48.75 | 44.375 | 239.375 | không có |

Hộp từ Q1–Q3, vạch trung vị bên trong, râu kéo đến min/max vì không có outlier.

### c. Chuẩn hóa tỷ lệ thập phân (decimal scaling)

Công thức: v'ᵢ = vᵢ / 10ʲ, với j là số nguyên nhỏ nhất sao cho max(|v'|) < 1.

- X: max|X| = 63 → cần j = **2** (10² = 100) vì 63/100 = 0.63 < 1. Ví dụ cặp i=1: X'₁ = 45/100 = **0.45**.
- Y: max|Y| = 190 → cần j = **3** (10³ = 1000) vì 190/1000 = 0.19 < 1. Ví dụ cặp i=1: Y'₁ = 120/1000 = **0.12**.

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X' (÷100) | 0.45 | 0.52 | 0.38 | 0.60 | 0.47 | 0.55 | 0.41 | 0.63 | 0.50 | 0.58 | 0.44 | 0.49 |
| Y' (÷1000) | 0.120 | 0.150 | 0.095 | 0.180 | 0.130 | 0.165 | 0.105 | 0.190 | 0.140 | 0.170 | 0.110 | 0.125 |

### d. Làm trơn bằng bin boundaries, equal-depth, 3 bin

Equal-depth: sắp xếp rồi chia 3 thùng, mỗi thùng 4 phần tử. Với **bin boundaries**, mỗi giá trị được thay bằng biên **gần nó hơn** (min hoặc max của thùng).

**X đã sắp xếp:** 38, 41, 44, 45 | 47, 49, 50, 52 | 55, 58, 60, 63

| Thùng | Biên [min, max] | Giá trị gốc → Giá trị sau làm trơn |
|---|---|---|
| Bin 1 | [38, 45] | 38→38, 41→38, 44→45, 45→45 |
| Bin 2 | [47, 52] | 47→47, 49→47, 50→52, 52→52 |
| Bin 3 | [55, 63] | 55→55, 58→55, 60→63, 63→63 |

**Y đã sắp xếp:** 95, 105, 110, 120 | 125, 130, 140, 150 | 165, 170, 180, 190

| Thùng | Biên [min, max] | Giá trị gốc → Giá trị sau làm trơn |
|---|---|---|
| Bin 1 | [95, 120] | 95→95, 105→95, 110→120, 120→120 |
| Bin 2 | [125, 150] | 125→125, 130→125, 140→150, 150→150 |
| Bin 3 | [165, 190] | 165→165, 170→165, 180→190, 190→190 |

**Các bước:** (1) sắp xếp dữ liệu; (2) chia 3 thùng equal-depth (4 phần tử/thùng); (3) với mỗi thùng xác định 2 biên (min, max); (4) mỗi giá trị trong thùng được thay bằng biên gần nó nhất (so khoảng cách tới min và max).

### e. Hệ số tương quan

r(X, Y) ≈ **0.9904** → tương quan dương rất mạnh.

---

## Bài 3

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 2.5 | 3.8 | 4.2 | 5.1 | 2.9 | 6.3 | 4.7 | 3.3 | 5.6 | 4.0 | 6.8 | 3.6 |
| Y | 8 | 11 | 13 | 16 | 9 | 20 | 14 | 10 | 17 | 12 | 22 | 11 |

### a. Trung bình, trung vị, mode

**X:** sắp xếp: 2.5, 2.9, 3.3, 3.6, 3.8, 4.0, 4.2, 4.7, 5.1, 5.6, 6.3, 6.8

- Trung bình = **4.400**; Trung vị = (4.0+4.2)/2 = **4.100**; Mode: không có

**Y:** sắp xếp: 8, 9, 10, 11, 11, 12, 13, 14, 16, 17, 20, 22

- Trung bình = **13.583**; Trung vị = (12+13)/2 = **12.500**; Mode = **11** (xuất hiện 2 lần, còn lại đều 1 lần)

### b. Boxplot

| | Min | Q1 | Trung vị | Q3 | Max | IQR | Biên dưới | Biên trên | Outlier |
|---|---|---|---|---|---|---|---|---|---|
| X | 2.5 | 3.525 | 4.100 | 5.225 | 6.8 | 1.700 | 0.975 | 7.775 | không có |
| Y | 8 | 10.75 | 12.500 | 16.25 | 22 | 5.500 | 2.500 | 24.500 | không có |

### c. Chuẩn hóa min-max về [1, 5]

Công thức: v'ᵢ = (vᵢ − min)/(max − min) × (5 − 1) + 1.

Ví dụ cặp i=1: X₁=2.5 (=min) ⇒ X'₁ = (2.5−2.5)/(6.8−2.5)×4+1 = **1.000**; Y₁=8 (=min) ⇒ Y'₁ = (8−8)/(22−8)×4+1 = **1.000**.

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X' | 1.000 | 2.209 | 2.581 | 3.419 | 1.372 | 4.535 | 3.047 | 1.744 | 3.884 | 2.395 | 5.000 | 2.023 |
| Y' | 1.000 | 1.857 | 2.429 | 3.286 | 1.286 | 4.429 | 2.714 | 1.571 | 3.571 | 2.143 | 5.000 | 1.857 |

### d. Làm trơn bằng bin means, chia thùng equal-width, 3 bin

Equal-width: độ rộng mỗi thùng = (max − min)/3.

**X:** min=2.5, max=6.8 ⇒ bề rộng = 1.433; biên thùng ≈ [2.5, 3.933, 5.367, 6.8]

| Thùng | Khoảng | Giá trị gốc | Trung bình | Sau làm trơn |
|---|---|---|---|---|
| Bin 1 | [2.5, 3.933) | 2.5, 2.9, 3.3, 3.6, 3.8 | 3.220 | tất cả → 3.22 |
| Bin 2 | [3.933, 5.367) | 4.0, 4.2, 4.7, 5.1 | 4.500 | tất cả → 4.50 |
| Bin 3 | [5.367, 6.8] | 5.6, 6.3, 6.8 | 6.233 | tất cả → 6.23 |

**Y:** min=8, max=22 ⇒ bề rộng = 4.667; biên thùng ≈ [8, 12.667, 17.333, 22]

| Thùng | Khoảng | Giá trị gốc | Trung bình | Sau làm trơn |
|---|---|---|---|---|
| Bin 1 | [8, 12.667) | 8, 9, 10, 11, 11, 12 | 10.167 | tất cả → 10.17 |
| Bin 2 | [12.667, 17.333) | 13, 14, 16, 17 | 15.000 | tất cả → 15.00 |
| Bin 3 | [17.333, 22] | 20, 22 | 21.000 | tất cả → 21.00 |

**Các bước:** (1) tính min, max; (2) chia khoảng [min, max] thành 3 đoạn **bằng nhau về độ rộng** (không nhất thiết bằng nhau về số phần tử); (3) xếp từng giá trị vào thùng chứa nó; (4) tính trung bình từng thùng và thay toàn bộ giá trị trong thùng bằng trung bình đó.

### e. Hệ số tương quan

r(X, Y) ≈ **0.9954** → tương quan dương rất mạnh.

---

## Bài 4

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 70 | 82 | 65 | 90 | 75 | 88 | 68 | 95 | 79 | 85 | 72 | 77 |
| Y | 5.5 | 7.0 | 4.8 | 8.5 | 6.2 | 8.0 | 5.0 | 9.0 | 6.8 | 7.5 | 5.4 | 6.5 |

### a. Trung bình, trung vị, mode

**X:** sắp xếp: 65, 68, 70, 72, 75, 77, 79, 82, 85, 88, 90, 95

- Trung bình = **78.833**; Trung vị = (77+79)/2 = **78.000**; Mode: không có

**Y:** sắp xếp: 4.8, 5.0, 5.4, 5.5, 6.2, 6.5, 6.8, 7.0, 7.5, 8.0, 8.5, 9.0

- Trung bình = **6.683**; Trung vị = (6.5+6.8)/2 = **6.650**; Mode: không có

### b. Boxplot

| | Min | Q1 | Trung vị | Q3 | Max | IQR | Biên dưới | Biên trên | Outlier |
|---|---|---|---|---|---|---|---|---|---|
| X | 65 | 71.5 | 78.0 | 85.75 | 95 | 14.25 | 50.125 | 107.125 | không có |
| Y | 4.8 | 5.475 | 6.650 | 7.625 | 9.0 | 2.150 | 2.250 | 10.850 | không có |

### c. Chuẩn hóa tỷ lệ thập phân (decimal scaling)

- X: max|X| = 95 → j = **2** (÷100). Ví dụ i=1: X'₁ = 70/100 = **0.70**.
- Y: max|Y| = 9.0 → j = **1** (÷10). Ví dụ i=1: Y'₁ = 5.5/10 = **0.55**.

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X' (÷100) | 0.70 | 0.82 | 0.65 | 0.90 | 0.75 | 0.88 | 0.68 | 0.95 | 0.79 | 0.85 | 0.72 | 0.77 |
| Y' (÷10) | 0.55 | 0.70 | 0.48 | 0.85 | 0.62 | 0.80 | 0.50 | 0.90 | 0.68 | 0.75 | 0.54 | 0.65 |

### d. Làm trơn bằng bin means, equal-width, 3 bin

**X:** min=65, max=95 ⇒ bề rộng=10; biên [65, 75, 85, 95]

| Thùng | Khoảng | Giá trị gốc | Trung bình | Sau làm trơn |
|---|---|---|---|---|
| Bin 1 | [65, 75) | 65, 68, 70, 72 | 68.75 | tất cả → 68.75 |
| Bin 2 | [75, 85) | 75, 77, 79, 82 | 78.25 | tất cả → 78.25 |
| Bin 3 | [85, 95] | 85, 88, 90, 95 | 89.50 | tất cả → 89.50 |

**Y:** min=4.8, max=9.0 ⇒ bề rộng=1.4; biên [4.8, 6.2, 7.6, 9.0]

| Thùng | Khoảng | Giá trị gốc | Trung bình | Sau làm trơn |
|---|---|---|---|---|
| Bin 1 | [4.8, 6.2) | 4.8, 5.0, 5.4, 5.5 | 5.175 | tất cả → 5.175 |
| Bin 2 | [6.2, 7.6) | 6.2, 6.5, 6.8, 7.0, 7.5 | 6.800 | tất cả → 6.80 |
| Bin 3 | [7.6, 9.0] | 8.0, 8.5, 9.0 | 8.500 | tất cả → 8.50 |

(Lưu ý thùng 2 của Y có 5 phần tử, thùng 1 và 3 cộng lại 7 phần tử — equal-width không bắt buộc số phần tử bằng nhau giữa các thùng.)

**Các bước:** giống Bài 3d nhưng áp dụng cho dữ liệu của Bài 4.

### e. Hệ số tương quan

r(X, Y) ≈ **0.9950** → tương quan dương rất mạnh.

---

## Bài 5

Tập giao dịch: T1={A,B,D}, T2={B,C,E}, T3={A,B,C,E}, T4={B,E}, T5={A,C,D}, T6={A,B,C,E}, T7={B,C,D}, T8={A,B,C,D,E}. n = 8, min_sup = 40% ⇒ ngưỡng đếm ≥ 3.2 ⇒ **≥ 4** giao dịch.

### a. Apriori tìm tập thường xuyên

**Vòng 1 (C₁ → L₁):** đếm support từng mục:

| Mục | A | B | C | D | E |
|---|---|---|---|---|---|
| Đếm | 5 | 7 | 6 | 4 | 5 |

Tất cả ≥ 4 ⇒ L₁ = {A, B, C, D, E} (tất cả đều thường xuyên)

**Vòng 2 (C₂ → L₂):** sinh ứng viên từ L₁ (10 cặp), đếm support:

| Cặp | AB | AC | AD | AE | BC | BD | BE | CD | CE | DE |
|---|---|---|---|---|---|---|---|---|---|---|
| Đếm | 4 | 4 | 3 | 3 | 5 | 3 | 5 | 3 | 4 | 1 |

L₂ (đếm ≥ 4) = {AB, AC, BC, BE, CE}

**Vòng 3 (C₃ → L₃):** sinh ứng viên 3-mục bằng join L₂ với L₂, cắt tỉa (mọi tập con 2-phần tử phải thuộc L₂): C₃ = {ABC, BCE} (các bộ ba khác như ABE bị loại vì AE ∉ L₂; ACE loại vì AE ∉ L₂; BCD loại vì BD, CD ∉ L₂…)

| Tập | ABC | BCE |
|---|---|---|
| Đếm | 3 | 4 |

ABC có đếm = 3 < 4 ⇒ loại. L₃ = {BCE}

**Vòng 4:** không còn ứng viên 4-mục nào có thể sinh ra (chỉ có 1 tập trong L₃) ⇒ dừng.

**→ Tất cả tập thường xuyên:** {A}, {B}, {C}, {D}, {E}, {A,B}, {A,C}, {B,C}, {B,E}, {C,E}, {B,C,E}

### b. Luật kết hợp mạnh (min_sup=40%, min_conf=70%)

Tính confidence = sup(X∪Y)/sup(X) cho mọi luật sinh từ các tập thường xuyên ≥2 phần tử, giữ lại luật có confidence ≥ 70%:

| Luật | Support | Confidence |
|---|---|---|
| A ⇒ B | 50.0% | 80.0% |
| A ⇒ C | 50.0% | 80.0% |
| C ⇒ B | 62.5% | 83.3% |
| B ⇒ C | 62.5% | 71.4% |
| E ⇒ B | 62.5% | **100%** |
| B ⇒ E | 62.5% | 71.4% |
| E ⇒ C | 50.0% | 80.0% |
| E ⇒ B,C | 50.0% | 80.0% |
| B,C ⇒ E | 50.0% | 80.0% |
| B,E ⇒ C | 50.0% | 80.0% |
| C,E ⇒ B | 50.0% | **100%** |

(Các luật khác như B⇒A, C⇒A, B,C⇒ không đạt hoặc trùng; đây là danh sách đầy đủ các luật đạt ngưỡng 70%.)

---

## Bài 6

Tập giao dịch: T1={I1,I2,I3}, T2={I2,I4}, T3={I2,I3,I5}, T4={I1,I2,I4}, T5={I1,I3}, T6={I2,I3}, T7={I1,I3}, T8={I1,I2,I3,I5}, T9={I1,I2,I3}, T10={I2,I3,I4}. n=10, min_sup=30% ⇒ đếm ≥ **3**.

### a. Apriori — ứng viên trước/sau cắt tỉa mỗi vòng

**Vòng 1:**
- C₁ (ứng viên) = {I1, I2, I3, I4, I5}
- Đếm: I1=6, I2=8, I3=8, I4=3, I5=2
- Sau cắt tỉa theo min_sup (loại I5 vì đếm 2 < 3): **L₁ = {I1, I2, I3, I4}**

**Vòng 2:**
- C₂ (sinh từ L₁, trước cắt tỉa) = {I1I2, I1I3, I1I4, I2I3, I2I4, I3I4} — tất cả 6 cặp đều qua được bước cắt tỉa tập con (vì mọi tập con 1-phần tử đều ∈ L₁)
- Đếm: I1I2=4, I1I3=5, I1I4=1, I2I3=6, I2I4=3, I3I4=1
- Sau áp dụng min_sup (loại I1I4, I3I4 vì đếm <3): **L₂ = {I1I2, I1I3, I2I3, I2I4}**

**Vòng 3:**
- Ứng viên sinh bằng join L₂ với L₂ (ghép 2 tập chung tiền tố, hợp thành tập 3 phần tử): từ {I1I2, I1I3} → {I1,I2,I3}; {I2I3, I2I4} → {I2,I3,I4}
- **Cắt tỉa (trước khi đếm):** kiểm tra mọi tập con 2-phần tử phải ∈ L₂.
  - {I1,I2,I3}: tập con {I1I2}✓, {I1I3}✓, {I2I3}✓ → giữ lại
  - {I2,I3,I4}: tập con {I2I3}✓, {I2I4}✓, {I3I4}✗ (I3I4 không ∈ L₂) → **loại bỏ**
  - C₃ sau cắt tỉa = {I1,I2,I3}
- Đếm {I1,I2,I3} = 3 ≥ 3 ⇒ **L₃ = {I1,I2,I3}**

**Vòng 4:** không còn đủ 2 tập 3-phần tử chung k−1 phần tử đầu để join ⇒ dừng.

**→ Tất cả tập thường xuyên:** {I1},{I2},{I3},{I4},{I1,I2},{I1,I3},{I2,I3},{I2,I4},{I1,I2,I3}

### b. Luật kết hợp mạnh (min_sup=30%, min_conf=60%)

| Luật | Support | Confidence |
|---|---|---|
| I1 ⇒ I2 | 40% | 66.7% |
| I1 ⇒ I3 | 50% | 83.3% |
| I2 ⇒ I3 | 60% | 75.0% |
| I3 ⇒ I2 | 60% | 75.0% |
| I3 ⇒ I1 | 50% | 62.5% |
| I4 ⇒ I2 | 30% | **100%** |
| I1,I2 ⇒ I3 | 30% | 75.0% |
| I1,I3 ⇒ I2 | 30% | 60.0% |

(I2⇒I1 có confidence = 4/8 = 50% < 60% nên bị loại; I2,I3⇒I1 có confidence = 3/6 = 50% < 60% nên cũng bị loại.)

---

## Bài 7

Giỏ hàng: T1={Sữa,Bánh mì,Trứng}, T2={Bánh mì,Bơ}, T3={Sữa,Bơ,Trứng}, T4={Sữa,Bánh mì,Bơ}, T5={Sữa,Bánh mì,Bơ,Trứng}, T6={Bánh mì,Trứng}. n=6, min_sup=50% ⇒ đếm ≥ **3**.

### a. Apriori tìm tập thường xuyên

**Vòng 1:** đếm: Bánh mì=5, Bơ=4, Sữa=4, Trứng=4 → tất cả ≥3 ⇒ L₁ = {Bánh mì, Bơ, Sữa, Trứng}

**Vòng 2:** 6 cặp ứng viên, đếm:

| Cặp | Bánh mì-Bơ | Bánh mì-Sữa | Bánh mì-Trứng | Bơ-Sữa | Bơ-Trứng | Sữa-Trứng |
|---|---|---|---|---|---|---|
| Đếm | 3 | 3 | 3 | 3 | 2 | 3 |

L₂ (đếm ≥3) = {Bánh mì-Bơ, Bánh mì-Sữa, Bánh mì-Trứng, Bơ-Sữa, Sữa-Trứng} (loại Bơ-Trứng vì đếm=2)

**Vòng 3:** ứng viên 3-mục qua cắt tỉa = {Bánh mì,Bơ,Sữa} và {Bánh mì,Sữa,Trứng}. Đếm: {Bánh mì,Bơ,Sữa}=2, {Bánh mì,Sữa,Trứng}=2 → cả hai < 3 ⇒ **L₃ = ∅**, dừng thuật toán.

**→ Tập thường xuyên:** {Bánh mì},{Bơ},{Sữa},{Trứng},{Bánh mì,Bơ},{Bánh mì,Sữa},{Bánh mì,Trứng},{Bơ,Sữa},{Sữa,Trứng}

### b. Luật kết hợp mạnh (min_conf=70%) và nhận xét

| Luật | Support | Confidence |
|---|---|---|
| Bơ ⇒ Bánh mì | 50% | 75.0% |
| Sữa ⇒ Bánh mì | 50% | 75.0% |
| Trứng ⇒ Bánh mì | 50% | 75.0% |
| Bơ ⇒ Sữa | 50% | 75.0% |
| Sữa ⇒ Bơ | 50% | 75.0% |
| Sữa ⇒ Trứng | 50% | 75.0% |
| Trứng ⇒ Sữa | 50% | 75.0% |

**Vì sao không có tập thường xuyên 3-mục:** vì chỉ 6 giao dịch, ngưỡng hỗ trợ 50% đòi hỏi mỗi tập phải xuất hiện trong ≥3/6 giỏ hàng. Hai tổ hợp 3-mục khả dĩ (từ L₂) chỉ xuất hiện đúng 2 lần mỗi tổ hợp (chỉ trong T4,T5 và T1,T5 tương ứng) — không đủ ngưỡng. Dữ liệu quá nhỏ và các mặt hàng không "đi cùng nhau" đủ thường xuyên theo bộ ba nên L₃ rỗng, thuật toán Apriori dừng lại ở các cặp.

---

## Bài 8. Cà phê và trà

Bảng chéo: Mua cà phê (A): 750; Mua trà (B): 600; A∩B = 400; n = 2000.

| Độ đo | Công thức | Giá trị |
|---|---|---|
| support(A) | 750/2000 | 37.5% |
| support(B) | 600/2000 | 30.0% |
| support(A,B) | 400/2000 | 20.0% |
| confidence(A⇒B) | 400/750 | 53.3% |
| confidence(B⇒A) | 400/600 | 66.7% |
| **lift(A,B)** | 0.20/(0.375×0.30) | **1.778** |
| Giá trị kỳ vọng ô (A,B) | 750×600/2000 | 225 (quan sát = 400) |
| χ² | Σ(obs−exp)²/exp | 311.1 |

**Kết luận:** lift = 1.778 > 1 (và quan sát 400 >> kỳ vọng 225) ⇒ A và B **tương quan thuận (positively correlated)**: khách mua cà phê có xu hướng mua trà nhiều hơn mức ngẫu nhiên. χ² = 311.1 rất lớn, xác nhận mối liên hệ này không phải ngẫu nhiên.

---

## Bài 9. Sữa và bánh mì

Sữa (A)=500; Bánh mì (B)=400; A∩B=200; n=1000.

| Độ đo | Giá trị |
|---|---|
| support(A,B) | 20.0% |
| confidence(A⇒B) | 200/500 = 40.0% |
| confidence(B⇒A) | 200/400 = 50.0% |
| **lift(A,B)** | 0.20/(0.5×0.4) = **1.000** |
| Kỳ vọng ô (A,B) | 500×400/1000 = 200 (= quan sát) |
| χ² | 0 |

**Nhận xét:** confidence(A⇒B)=40% nghe có vẻ cao, nhưng **đây không phải luật thú vị**. Lý do: lift = 1 đúng bằng support(B) = 40% — nghĩa là xác suất mua bánh mì **không đổi** dù biết hay không biết khách có mua sữa hay không (P(B|A) = P(B) = 40%). χ²=0 xác nhận A và B **độc lập thống kê**. Confidence cao chỉ phản ánh việc bánh mì vốn đã phổ biến (support(B)=40%), không phải vì có mối liên hệ nhân-quả/tương quan giữa sữa và bánh mì. Đây là ví dụ kinh điển cho thấy chỉ dùng support-confidence có thể gây hiểu nhầm, cần xét thêm lift/χ².

---

## Bài 10. Trò chơi điện tử và thể thao

Chơi game (A)=500; Chơi thể thao (B)=400; A∩B=100; n=1000.

| Độ đo | Giá trị |
|---|---|
| support(A,B) | 10.0% |
| confidence(A⇒B) | 100/500 = 20.0% |
| confidence(B⇒A) | 100/400 = 25.0% |
| **lift(A,B)** | 0.10/(0.5×0.4) = **0.500** |
| Kỳ vọng ô (A,B) | 500×400/1000 = 200 |
| Quan sát ô (A,B) | 100 |
| χ² | 166.7 |

**Kết luận:** lift = 0.5 < 1 và giá trị quan sát (100) nhỏ hơn hẳn kỳ vọng (200) ⇒ A và B **tương quan nghịch (negatively correlated)**: học sinh chơi game có xu hướng **ít** chơi thể thao hơn mức ngẫu nhiên (và ngược lại). χ²=166.7 lớn cho thấy mối liên hệ nghịch này có ý nghĩa thống kê, không phải do ngẫu nhiên.

---

## Bài 11. Giao dịch rỗng (tính bất biến null-invariance)

A = Sữa, B = Cà phê.

| Tập | A∩B | A¬B | ¬AB | ¬A¬B | n |
|---|---|---|---|---|---|
| D1 | 1000 | 100 | 100 | 100000 | 101200 |
| D2 | 1000 | 100 | 100 | 100 | 1300 |

Với mỗi tập: A = (A∩B)+(A¬B) = 1100; B = (A∩B)+(¬AB) = 1100 (như nhau ở cả hai tập vì chỉ ô ¬A¬B thay đổi).

| Độ đo | D1 | D2 |
|---|---|---|
| support(A,B) | 0.99% | 76.9% |
| confidence(A⇒B)=confidence(B⇒A) | 90.9% | 90.9% |
| **lift** | **83.64** | **1.074** |
| χ² | 83 452.6 | 217.6 |
| **Jaccard** = AB/(A+B−AB) | **0.833** | **0.833** |
| **cosine** = AB/√(A·B) | **0.909** | **0.909** |
| **Kulczynski** = ½(conf(A⇒B)+conf(B⇒A)) | **0.909** | **0.909** |
| **IR** (Imbalance Ratio) = \|A−B\|/(A+B−AB) | **0** | **0** |

**Nhận xét:**
- **Thay đổi mạnh khi số giao dịch rỗng thay đổi:** lift (83.64 → 1.074) và **χ²** (83452.6 → 217.6) — vì cả hai công thức đều phụ thuộc vào tổng số giao dịch n (hoặc ô ¬A¬B), nên khi số giao dịch "không mua gì trong A,B" (null transactions) tăng rất lớn (D1), lift và χ² bị thổi phồng giả tạo, không phản ánh đúng mối liên hệ thực giữa A và B.
- **Không đổi (null-invariant):** **Jaccard, cosine, Kulczynski, IR** đều giữ nguyên giữa D1 và D2 — vì các công thức này chỉ dùng support(A), support(B), support(A,B) theo tỉ lệ nội tại giữa A, B và A∩B (không chứa ô ¬A¬B / n trong công thức), nên không bị ảnh hưởng bởi số giao dịch rỗng.
- **Kết luận:** nên ưu tiên các độ đo bất biến null (Jaccard, cosine, Kulczynski, IR) khi dữ liệu có nhiều giao dịch "rỗng" (không chứa cả A lẫn B), vì lift và χ² có thể gây hiểu nhầm nghiêm trọng trong trường hợp này.

---

## Bài 12 (đề ghi là "Bài 5" — Dữ liệu mất cân bằng). Laptop và chuột

Laptop (A)=900; Chuột (B)=3800; A∩B=800; n=10000.

| Độ đo | Giá trị |
|---|---|
| support(A) | 9.0% |
| support(B) | 38.0% |
| support(A,B) | 8.0% |
| **P(A\|B)** = confidence(B⇒A) | 800/3800 = **21.05%** |
| **P(B\|A)** = confidence(A⇒B) | 800/900 = **88.89%** |
| **lift** | 0.08/(0.09×0.38) = **2.339** |
| Kỳ vọng ô (A,B) | 900×3800/10000 = 342 (quan sát = 800) |
| χ² | 1087.1 |
| Jaccard | 800/(900+3800−800) = 0.205 |
| cosine | 800/√(900×3800) = 0.433 |
| **Kulczynski** = ½(P(A\|B)+P(B\|A)) | ½(21.05%+88.89%) = **54.97%** |
| **IR** = \|A−B\|/(A+B−AB) | \|900−3800\|/3900 = **0.744** |

**Vì sao nên báo cáo Kulczynski cùng IR thay vì chỉ dùng lift:**

- lift = 2.339 > 1 cho thấy A, B tương quan thuận — nhưng lift chỉ là **một con số duy nhất**, không nói lên được dữ liệu đang **mất cân bằng** (support(A)=9% rất nhỏ so với support(B)=38%).
- Hai confidence/chiều rất khác nhau: P(B|A)=88.9% (hầu hết người mua laptop cũng mua chuột) nhưng P(A|B) chỉ 21.1% (đa số người mua chuột không mua laptop). Nếu chỉ nhìn một lift tổng hợp, ta **không thấy được sự bất đối xứng** này.
- **Kulczynski** (trung bình 2 confidence theo cả 2 chiều = 54.97%) phản ánh mức độ liên kết trung bình một cách cân bằng hơn giữa hai hướng A⇒B và B⇒A.
- **IR = 0.744** (gần 1) cho biết **mức độ mất cân bằng support giữa A và B rất lớn** — đây chính là thông tin mà Kulczynski một mình không thể hiện rõ (Kulczynski có thể ở mức trung bình dù hai support cực kỳ lệch nhau).
- Do đó, cặp **(Kulczynski, IR)** bổ sung cho nhau: Kulczynski đo **mức độ liên kết cân bằng** giữa A và B, còn IR đo **độ lệch (bất cân xứng)** giữa support của A và B — cùng dùng để tránh kết luận sai lầm mà chỉ một lift (vốn nhạy với dữ liệu mất cân bằng/null-invariant kém trong một số trường hợp) không thể cảnh báo được.

