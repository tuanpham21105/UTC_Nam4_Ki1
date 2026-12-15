# Bài làm - Đề thi Xử lý ảnh



## CÂU 1 — Số hóa và biểu diễn ảnh số
**2,0 điểm**

### a) Ảnh màu RGB 1920×1080, 8 bit/kênh — 0,75 điểm

**Dung lượng 1 khung hình:**

```text
Bytes = W × H × 3 kênh × 8 bit / 8
      = 1920 × 1080 × 3 × 1
      = 6 220 800 byte ≈ 5,9326 MB  (1 MB = 2²⁰ byte)
```

**10 giây video 25 fps:**

```text
Số khung = 10 × 25 = 250 khung
Dung lượng = 250 × 6 220 800
           = 1 555 200 000 byte ≈ 1483,15 MB
```

**Thời gian truyền @ 100 Mbps:**

```text
t = (1 555 200 000 × 8) bit / (100 × 10⁶ bit/s)
  = 12 441 600 000 / 100 000 000
  ≈ 124,416 giây
```

**Lượng tử hóa 4 bit/kênh:**

```text
Số màu = (2⁴)³ = 16³ = 4 096 màu
Dung lượng 1 khung = 1920 × 1080 × 3 × 4/8
                   = 3 110 400 byte ≈ 2,97 MB
```

**Hiện tượng thị giác:** *Color Banding* (dải màu). Vì số mức lượng tử giảm từ 256 → 16 mức/kênh, khoảng cách giữa hai mức liền kề tăng lên, khiến các vùng chuyển màu mịn bị phân thành từng dải màu đột ngột. 

### b) Ảnh I 5×5, V = {1, 2}, p=(0,0), q=(4,4) — 1,25 điểm

Ảnh:

```text
1 0 2 2 0
2 1 0 0 2
0 2 0 1 0
3 0 1 0 3
2 2 0 1 1
```

**Khoảng cách:**

```text
De(p,q) = √((4−0)² + (4−0)²) = √32 ≈ 5,6569
D4(p,q) = |4−0| + |4−0| = 8
D8(p,q) = max(|4−0|, |4−0|) = 4
```

**4-kề:** Không tồn tại đường đi 4-kề từ `p` đến `q` qua các pixel thuộc `V={1,2}`.

**8-kề:** Đường đi ngắn nhất:

```text
(0,0) → (1,0) → (2,1) → (3,2) → (4,3) → (4,4)
```

Độ dài = **5**.

**m-kề:**

```text
(0,0) → (1,0) → (1,1) → (2,1) → (3,2) → (4,3) → (4,4)
```

Độ dài = **6**.

**Nhược điểm của 8-kề:** có thể xuất hiện hiện tượng liên thông đôi, tức hai pixel chéo được coi là kề nhau và tạo đường đi “xuyên góc”. m-kề khắc phục bằng cách chỉ cho phép đường chéo khi `N₄(p) ∩ N₄(q) ∩ V = ∅`.

---

## CÂU 2 — Biến đổi điểm và cân bằng histogram
**2,5 điểm**

Ảnh gốc `f` (4×4, `L=8`):

```text
1 1 2 2
1 2 3 3
2 3 3 4
2 3 7 6
```

### a) Ảnh âm bản — 0,25 điểm

```text
s = (L−1) − r = 7 − r
```

Ánh xạ:

```text
1→6, 2→5, 3→4, 4→3, 6→1, 7→0
```

Kết quả:

```text
6 6 5 5
6 5 4 4
5 4 4 3
5 4 0 1
```

### b) Biến đổi Gamma γ=0,5 — 0,5 điểm

```text
s = (L−1) · [r/(L−1)]^γ
  = 7 · (r/7)^0.5
```

| r | 7·(r/7)^0.5 | s (làm tròn) |
|---:|---:|---:|
| 1 | 2,6458 | 3 |
| 2 | 3,7417 | 4 |
| 3 | 4,5826 | 5 |
| 4 | 5,2915 | 5 |
| 6 | 6,4807 | 6 |
| 7 | 7,0000 | 7 |

Kết quả:

```text
3 3 4 4
3 4 5 5
4 5 5 5
4 5 7 6
```

Mức `r=3` và `r=4` cùng cho `s=5`, nên bị gộp. Với `γ<1`, ảnh tối được kéo sáng lên.

### c) Giãn độ tương phản min–max về [0,7] — 0,5 điểm

```text
s = (r − r_min)/(r_max − r_min) × (L−1)
  = (r − 1)/6 × 7
```

Với `r_min=1`, `r_max=7`:

```text
1→0, 2→1, 3→2, 4→4, 6→6, 7→7
```

Kết quả:

```text
0 0 1 1
0 1 2 2
1 2 2 4
1 2 7 6
```

Nhận xét: dải `[1,7] → [0,7]` chỉ giãn nhẹ; pixel 7 là một giá trị sáng bất thường kéo `r_max` lên. Có thể dùng giãn theo phân vị hoặc kết hợp cân bằng histogram.

### d) Cân bằng histogram — 1,0 điểm

```text
sk = round[(L−1)·CDF(rk)]
```

Với `N=16`, `L=8`:

| rk | nk | pr(rk)=nk/16 | CDF | sk |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0,0000 | 0,0000 | 0 |
| 1 | 3 | 0,1875 | 0,1875 | 1 |
| 2 | 5 | 0,3125 | 0,5000 | 4 |
| 3 | 5 | 0,3125 | 0,8125 | 6 |
| 4 | 1 | 0,0625 | 0,8750 | 6 |
| 5 | 0 | 0,0000 | 0,8750 | 6 |
| 6 | 1 | 0,0625 | 0,9375 | 7 |
| 7 | 1 | 0,0625 | 1,0000 | 7 |

Ảnh sau cân bằng:

```text
1 1 4 4
1 4 6 6
4 6 6 6
4 6 7 7
```

Histogram kết quả:

| Mức xám | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số pixel | 0 | 3 | 0 | 0 | 5 | 0 | 6 | 2 |

### e) Vì sao histogram không phẳng? — 0,25 điểm

Trong ảnh rời rạc, nhiều mức `r_k` có thể bị gộp vào cùng một `s_k`, trong khi một số mức `s` không được ánh xạ tới. Số mức xám hữu hạn cũng không đủ để phân bổ đều 16 pixel.

---

## CÂU 3 — Lọc trong miền không gian
**2,5 điểm**

Ảnh `A` 5×5 có nhiễu xung:

```text
10 12 11 13 12
11 255 12 14 13
12 13 12 0  14
13 12 14 13 15
12 14 13 15 14
```

Chỉ tính vùng trong, hàng 1–3 và cột 1–3.

### a) Lọc trung bình 3×3 — 0,75 điểm

```text
g(x,y) = (1/9)·Σ f(x+i, y+j),  i,j ∈ {-1,0,1}
```

Kết quả:

```text
39 38 11
39 38 12
13 12 12
```

Các giá trị tại `(1,1)`, `(1,2)`, `(2,1)`, `(2,2)` bị ảnh hưởng mạnh bởi `255`, nên tăng lên khoảng 38–39.

### b) Lọc trung vị 3×3 — 0,75 điểm

```text
g(x,y) = median{f(x+i, y+j) | i,j ∈ {-1,0,1}}
```

Kết quả:

```text
12 12 12
12 13 13
13 13 14
```

Lọc trung vị loại bỏ hiệu quả các giá trị cực trị `0` và `255`, giữ nền gần `12–14`.

### c) Làm sắc nét Laplace — 0,5 điểm

Mặt nạ:

```text
K =
[ 0  1  0
  1 -4  1
  0  1  0 ]
```

```text
∇²f(x,y) =
f(x-1,y) + f(x+1,y) + f(x,y-1) + f(x,y+1)
− 4f(x,y)

g = f − ∇²f
```

Tại `(1,1)`, `f=255`:

```text
∇²f(1,1) = 12 + 13 + 11 + 12 − 4×255
          = 48 − 1020
          = −972

g(1,1) = 255 − (−972)
       = 1227
       → clip → 255
```

Tại `(2,3)`, `f=0`:

```text
∇²f(2,3) = 14 + 13 + 12 + 14 − 4×0
          = 53

g(2,3) = 0 − 53
       = −53
       → clip → 0
```

Nên khử nhiễu trước, sau đó mới làm sắc nét; Laplace khuếch đại cả biên lẫn nhiễu.

### d) Lọc Gauss 7×7 trên ảnh 1024×1024 — 0,5 điểm

Số điểm ảnh cần tính, bỏ qua biên:

```text
(1024−7+1)² = 1018² = 1 036 324 điểm
```

**Tích chập trực tiếp 2D:**

```text
N_ops = 1018² × 7²
      = 1 036 324 × 49
      = 50 779 876 phép nhân
```

**Tách thành hai lọc 1D:**

```text
N_ops = 2 × 1018² × 7
      = 14 508 536 phép nhân
```

Tiết kiệm khoảng **3,5 lần**.

Điều kiện tách được là mặt nạ 2D có `rank = 1`, tức `H = v·uᵀ`. Bộ lọc Gauss 2D thỏa mãn vì `G(x,y)=G(x)·G(y)`. 

---

## CÂU 4 — Biến đổi Fourier và lọc trong miền tần số
**3,0 điểm**

### a) DFT của `f=[1,2,0,3]`, N=4 — 0,75 điểm

```text
F(u) = Σ f(x)·e^(−j2πux/N)
```

| u | F(u) | \|F(u)\| |
|---:|---|---:|
| 0 | 6+0j | 6,0000 |
| 1 | 1+j | √2 ≈ 1,4142 |
| 2 | −4 | 4,0000 |
| 3 | 1−j | √2 ≈ 1,4142 |

**Kiểm tra Parseval:**

```text
Σ|f(x)|² = 1² + 2² + 0² + 3² = 14

(1/N)·Σ|F(u)|²
= (1/4)·(36 + 2 + 16 + 2)
= 14 ✓
```

Vì `f(x)` thực:

```text
F(3) = 1−j = conj(1+j) = F*(1) ✓
```

`F(0)` và `F(2)` là số thực nên tự liên hợp. 

### b) DFT 2D của `g=[1 3; 5 7]` — 0,5 điểm

```text
G(u,v) = Σx Σy g(x,y)·e^(−j2π(ux/M + vy/N))
```

| Thành phần | Tính | Kết quả | \|G\| |
|---|---|---:|---:|
| G(0,0) | 1+3+5+7 | 16 | 16 |
| G(0,1) | (1−3)+(5−7) | −4 | 4 |
| G(1,0) | (1+3)−(5+7) | −8 | 8 |
| G(1,1) | (1−3)−(5−7) | 0 | 0 |

`G(0,0)=16` là thành phần DC. Ngoài ra `|G(1,0)|=8 > |G(0,1)|=4`, thể hiện biến thiên theo hàng mạnh hơn biến thiên theo cột trong ví dụ. 

### c) ILPF, BLPF bậc 2, GLPF — D₀=2, tâm (4,4) — 1,0 điểm

```text
D(u,v) = √[(u−4)² + (v−4)²]

ILPF:
H = 1 nếu D ≤ D₀
    0 nếu ngược lại

BLPF:
H = 1 / [1 + (D/D₀)^(2n)], với n=2

GLPF:
H = e^(−D²/(2D₀²))
```

| (u,v) | D | ILPF | BLPF (n=2) | GLPF |
|---|---:|---:|---:|---:|
| (4,4) | 0 | 1,0000 | 1,0000 | 1,0000 |
| (4,5) | 1 | 1,0000 | 0,9412 | 0,8825 |
| (4,6) | 2 | 1,0000 | 0,5000 | 0,6065 |
| (6,6) | 2√2≈2,828 | 0,0000 | 0,2000 | 0,3679 |
| (0,0) | 4√2≈5,657 | 0,0000 | 0,0154 | 0,0183 |

ILPF có bước nhảy đột ngột `1→0`, tương ứng với hàm chữ nhật trong miền tần số; biến đổi Fourier nghịch liên quan đến hàm sinc nên có thể gây ringing/Gibbs. GLPF chuyển về 0 liên tục và mượt nên không tạo dao động phụ theo cơ chế này.

### d) Lọc trong miền tần số: Padding và quy trình — 0,75 điểm

**Kích thước padding tối thiểu:**

```text
P = M + m − 1
  = 8 + 3 − 1
  = 10

→ Padding tối thiểu: 10×10
→ Thực tế nên dùng lũy thừa 2 gần nhất ≥ 10: 16×16
```

Padding đủ giúp tránh hiện tượng wrap-around/aliasing do tích chập tuần hoàn của DFT.

**Quy trình lọc đầy đủ:**

| Bước | Thao tác | Kích thước | Tâm phổ |
|---:|---|---|---|
| 1 | Zero-padding ảnh `f` (8×8) → `F_pad` | 10×10 hoặc 16×16 | — |
| 2 | Zero-padding kernel `h` (3×3) → `H_pad`, căn tâm | 10×10 hoặc 16×16 | — |
| 3 | DFT 2D: `F = DFT(F_pad)` | 10×10 | (0,0) |
| 4 | DFT 2D: `H = DFT(H_pad)` | 10×10 | (0,0) |
| 5 | Dịch tâm phổ: `F_shift = fftshift(F)` | 10×10 | (5,5) |
| 6 | Nhân: `G_shift = F_shift × H_shift` | 10×10 | (5,5) |
| 7 | Dịch ngược: `G = ifftshift(G_shift)` | 10×10 | (0,0) |
| 8 | IDFT: `g_pad = IDFT(G)` | 10×10 | — |
| 9 | Cắt lấy vùng 8×8 góc trái trên | 8×8 | — |

Bước dịch tâm có thể thay bằng phép nhân ảnh với `(-1)^(x+y)` trước DFT.

---

## Tóm tắt

Tài liệu gồm 4 câu, tập trung vào:

1. Số hóa ảnh, dung lượng, khoảng cách và tính liên thông.
2. Biến đổi điểm, Gamma, giãn tương phản và cân bằng histogram.
3. Lọc không gian: trung bình, trung vị, Laplace và Gauss tách được.
4. DFT 1D/2D, bộ lọc ILPF/BLPF/GLPF và quy trình lọc tần số có padding.

