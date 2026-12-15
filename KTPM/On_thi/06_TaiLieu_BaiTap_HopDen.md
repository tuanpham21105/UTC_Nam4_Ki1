# Cẩm nang Giải Bài tập Kiểm thử Hộp đen (LMS + Phong cách Cá nhân)

Tài liệu này hợp nhất lý thuyết 5 kỹ thuật từ LMS (`5_Kiểm thử hộp đen`, `BaiTap chuong 5.docx`) với **kỹ năng & khuôn mẫu trình bày bài làm cá nhân** trong `docs/BaiLam_KiemThuHopDen_3.docx`.

---

## PHẦN 1: QUY TRÌNH & NGUYÊN TẮC 5 KỸ THUẬT HỘP ĐEN

### 1. Phân lớp tương đương (*Equivalence Partitioning*)
- **Bước 1**: Phân tích từng trường đầu vào, lập bảng các lớp **Hợp lệ (`V1, V2, ...`)** và **Không hợp lệ (`I1, I2, ...`)** (bao gồm kiểu dữ liệu sai, rỗng, ngoài miền).
- **Bước 2 — Nguyên tắc chọn ca kiểm thử**:
  - *Hợp lệ*: Gộp tất cả các lớp hợp lệ vào **càng ít ca càng tốt** (nếu các trường độc lập, chỉ cần 1 ca chứa toàn bộ `V1..Vn`; nếu đầu ra phụ thuộc các khoảng khác nhau như giá vé theo chiều cao, mỗi khoảng hợp lệ cần 1 ca).
  - *Không hợp lệ*: **Mỗi lớp không hợp lệ tạo 1 ca riêng biệt**, các trường còn lại giữ giá trị hợp lệ để **tránh lỗi này che lỗi khác**.
- **Bước 3**: Tính tổng số ca kiểm thử và lập bảng test case (`ID | Mô tả / Lớp bao phủ | Input | Expected Output`).

### 2. Phân tích giá trị biên (*Boundary Value Analysis*) — Kết hợp EP
- Với miền `[min, max]` (kiểu nguyên): chọn `min-1` (I), `min` (V), `min+1` (V), `nom` (V), `max-1` (V), `max` (V), `max+1` (I).
- **Nguyên tắc giảm ca theo giả thiết lỗi đơn**:
  - Lấy **1 ca danh định (`nom`)** cho tất cả các biến ở giá trị bình thường.
  - Lần lượt cho **từng biến** nhận các giá trị biên (cả hợp lệ và ngoài biên), các biến còn lại giữ nguyên giá trị danh định.
  - Bổ sung các ca kiểu dữ liệu không hợp lệ (chữ, số thực nếu yêu cầu nguyên, rỗng).

### 3. Bảng quyết định (*Decision Table*)
- **Bước 1**: Liệt kê các **Điều kiện (`C1, C2, ...`)** và **Hành động (`A1, A2, ...`)**.
- **Bước 2**: Tính số luật đầy đủ (`2^k` hoặc tích số nhánh từng điều kiện).
- **Bước 3 — Rút gọn bảng quyết định**: Gộp các luật cho cùng hành động khi khác nhau ở điều kiện không ảnh hưởng, thay bằng ký hiệu **`–`** (*Don't care*).
- **Bước 4**: Nếu biến đầu vào có miền giá trị giới hạn (ví dụ điểm `[0; 4]`, ĐRL `[0; 100]`), bổ sung các ca **dữ liệu ngoài miền**. Chọn giá trị đại diện ở sát biên để tăng hiệu quả phát hiện lỗi.

### 4. Sơ đồ & Bảng chuyển trạng thái (*State Transition*)
- **Bước 1**: Ký hiệu rõ các trạng thái (`S0, S1, ...`, chỉ rõ bắt đầu/kết thúc) và các sự kiện (`e1, e2, ...`).
- **Bước 2**: Vẽ lược đồ chuyển trạng thái và lập **Bảng chuyển trạng thái** kích thước `|S| × |E|`, đếm rõ số chuyển tiếp **hợp lệ** và **không hợp lệ**.
- **Bước 3**: Xác định các **đường đi cơ bản** từ trạng thái đầu đến trạng thái cuối (nếu có vòng lặp `S1 ⇄ S2`, đi qua tối đa 1 lần để bao phủ mọi trạng thái và chuyển tiếp hợp lệ).
- **Bước 4**: Thiết kế bộ test case gồm: (a) Bao phủ trạng thái & chuyển tiếp hợp lệ; (b) Kiểm thử chuyển tiếp không hợp lệ (negative tests).

### 5. Lược đồ nhân quả (*Cause-Effect Graphing*)
- Xác định các **Nguyên nhân (`Cᵢ`)** và **Kết quả (`Eⱼ`)** → Vẽ đồ thị logic (`AND`, `OR`, `NOT` + ràng buộc `E, I, O, R, M`) → Chuyển sang bảng quyết định → Sinh bộ test case.

---

## PHẦN 2: BÀI TẬP MẪU TỪ LMS (`BaiTap chuong 5.docx`)

### Bài mẫu 1: Bán vé Đầm Sen — Phân lớp tương đương (`BaiTap chuong 5.docx` — Bài 1)

**Đề bài**: Ràng buộc chiều cao `h > 0`:
- `50cm <= h < 100cm`: Miễn phí vé.
- `100cm <= h < 140cm`: 60.000 đồng.
- `140cm <= h < 200cm`: 90.000 đồng.

#### 1. Xác định các lớp tương đương
- **Lớp hợp lệ (3 lớp)**:
  - `V1`: `50 <= h < 100` (Miễn phí)
  - `V2`: `100 <= h < 140` (60.000đ)
  - `V3`: `140 <= h < 200` (90.000đ)
- **Lớp không hợp lệ (4 lớp)**:
  - `I1`: `h <= 0` (chiều cao không dương / không hợp lệ)
  - `I2`: `0 < h < 50` (dưới ngưỡng quy định 50cm)
  - `I3`: `h >= 200` (vượt ngưỡng 200cm)
  - `I4`: Sai kiểu dữ liệu (nhập chữ/ký tự, để trống)
- ⇒ **Số ca kiểm thử** = `3 (hợp lệ) + 4 (không hợp lệ) = 7 ca`.

#### 2. Bảng các ca kiểm thử

| ID | Lớp bao phủ | Input (`h` - cm) | Expected Output |
| --- | --- | --- | --- |
| TC1 | V1 | `75` | Miễn phí vé (`0đ`) |
| TC2 | V2 | `120` | Giá vé `60.000đ` |
| TC3 | V3 | `170` | Giá vé `90.000đ` |
| TC4 | I1 | `-10` | Báo lỗi chiều cao không hợp lệ (`h > 0`) |
| TC5 | I2 | `30` | Báo lỗi ngoài phạm vi phục vụ (`< 50cm`) |
| TC6 | I3 | `210` | Báo lỗi ngoài phạm vi phục vụ (`>= 200cm`) |
| TC7 | I4 | `"abc"` | Báo lỗi sai định dạng số |

---

### Bài mẫu 2: Cửa hàng sách khuyến mại — Bảng quyết định (`BaiTap chuong 5.docx` — Bài 4)

**Đề bài**:
- Mua ngày sinh nhật: giảm `20%`.
- Có thẻ khách hàng thân thiết: giảm `15%`.
- Đơn hàng `> 2.000.000đ`: giảm `30%`.
- Không áp dụng đồng thời; nếu có nhiều ưu đãi thì áp dụng mức **cao nhất**.

#### 1. Xác định điều kiện & hành động
- **Điều kiện**:
  - `C1`: Đơn hàng `> 2.000.000đ` (`Y/N`)
  - `C2`: Mua vào ngày sinh nhật (`Y/N`)
  - `C3`: Có thẻ khách hàng thân thiết (`Y/N`)
- **Hành động**: `A1`: Giảm 30%; `A2`: Giảm 20%; `A3`: Giảm 15%; `A4`: Không giảm (0%).
- Bảng quyết định đầy đủ có `2 × 2 × 2 = 8` luật. Rút gọn còn **4 luật** nhờ quy tắc ưu đãi cao nhất:

| Luật | R1 | R2 | R3 | R4 |
| --- | --- | --- | --- | --- |
| `C1`: Đơn > 2 triệu | Y | N | N | N |
| `C2`: Sinh nhật | – | Y | N | N |
| `C3`: Thẻ thân thiết | – | – | Y | N |
| **Hành động** | **Giảm 30%** | **Giảm 20%** | **Giảm 15%** | **Giảm 0%** |

#### 2. Bảng các ca kiểm thử (theo bảng rút gọn + 1 ca biên giá trị đơn hàng âm/bằng 0)

| ID | Luật | Input (`Tổng đơn`, `Sinh nhật`, `Thẻ`) | Expected Output |
| --- | --- | --- | --- |
| TC1 | R1 | `2.500.000đ`, `Có`, `Có` | Giảm 30% (ưu tiên mức cao nhất) |
| TC2 | R2 | `1.000.000đ`, `Có`, `Có` | Giảm 20% (sinh nhật > thẻ 15%) |
| TC3 | R3 | `1.000.000đ`, `Không`, `Có` | Giảm 15% |
| TC4 | R4 | `1.000.000đ`, `Không`, `Không` | Giảm 0% (không ưu đãi) |
| TC5 | Ngoài miền | `0đ`, `Không`, `Không` | Báo lỗi giá trị đơn hàng không hợp lệ |

---

### Bài mẫu 3: Chức năng Upload file — Bảng quyết định (`BaiTap chuong 5.docx` — Bài 6)

**Điều kiện**: `C1`: Số lượng = 1 file (`Y/N`); `C2`: Định dạng `*.jpg` (`Y/N`); `C3`: Dung lượng `< 300MB` (`Y/N`).
**Hành động**: `A1`: Upload thành công; `A2`: Từ chối upload (báo lỗi).

| Luật | R1 | R2 | R3 | R4 |
| --- | --- | --- | --- | --- |
| `C1`: Đúng 1 file | Y | N | Y | Y |
| `C2`: Đúng `*.jpg` | Y | – | N | Y |
| `C3`: `< 300MB` | Y | – | – | N |
| **Kết quả** | **Thành công** | **Từ chối** | **Từ chối** | **Từ chối** |

| ID | Luật | Input (`Số file`, `Định dạng`, `Dung lượng`) | Expected Output |
| --- | --- | --- | --- |
| TC1 | R1 | `1 file`, `anh.jpg`, `10MB` | Upload thành công |
| TC2 | R2 | `2 file`, `anh1.jpg, anh2.jpg`, `10MB` | Từ chối: chỉ cho phép upload 1 file/lần |
| TC3 | R3 | `1 file`, `tailieu.png`, `10MB` | Từ chối: chỉ chấp nhận định dạng `*.jpg` |
| TC4 | R4 | `1 file`, `anh_lon.jpg`, `300MB` | Từ chối: dung lượng phải `< 300MB` (biên 300MB) |

---

## PHẦN 3: TỔNG HỢP CÔNG THỨC TÍNH SỐ CA & BÀI MẪU ATM 6 KỸ THUẬT (`KTPM/`)

Nguồn đầy đủ 6 kỹ thuật trên cùng một đề bài **Rút tiền ATM**: [Bài tập mẫu Kiểm thử hộp đen - 6 kỹ thuật.md](file:///D:/Codin/utc-code/HK4_1/KiemThuPhanMem/THI/KTPM/Bài%20tập%20mẫu%20Kiểm%20thử%20hộp%20đen%20-%206%20kỹ%20thuật.md).

| Kỹ thuật | Nguyên tắc tính số ca (trên bài mẫu ATM) | Số ca |
| --- | --- | --- |
| 1. Phân lớp tương đương | `1` ca gộp mọi lớp hợp lệ (`V1–V4`) + `12` ca (mỗi lớp không hợp lệ `I1–I12` một ca) | `13` |
| 2. Phân tích giá trị biên | `1` ca danh định + các giá trị biên (`min-1, min, min+1, max-1, max, max+1` của `S`, biên `PIN`, `D`, `K`) | `15` |
| 3. Kết hợp EP + BVA | `1` ca danh định + biên hợp lệ/không hợp lệ + lớp định dạng lỗi của từng trường | `17` |
| 4. Bảng quyết định | Số luật sau rút gọn (`–`) | `5` (rút gọn từ `16`) |
| 5. Bảng chuyển trạng thái | Phủ 100% trạng thái + chuyển tiếp hợp lệ + kiểm tra chuyển tiếp không hợp lệ | `5` |
| 6. Lược đồ nhân quả | Số cột bảng quyết định suy ra từ đồ thị nhân quả | `5` |

---

## PHẦN 4: CÁC BÀI CHỮA CHUẨN TRÊN BẢNG LỚP (`KTPM/`)

### Bài bảng 1: Tính giá cước giao hàng TMĐT — Bảng quyết định (`a58ea3ae`)

**Điều kiện**:
- `A`: Đơn hàng `>= 500.000 VNĐ` (`T/F`)
- `B`: Khách hàng VIP / Thân thiết (`T/F`)
- `C`: Khu vực giao hàng (`T`: Nội thành / `F`: Ngoại thành)

**Bảng quyết định rút gọn** (`2 × 2 × 2 = 8` luật → rút gọn còn `5` luật):

| Luật | R1 | R2 | R3 | R4 | R5 |
| --- | --- | --- | --- | --- | --- |
| `A`: Đơn `>= 500k` | T | T | T | F | F |
| `B`: Khách VIP | T | F | F | T | – |
| `C`: Nội thành | – | T | F | T | F (hoặc B=F) |
| **Phí ship** | **0đ** | **0đ** | **20.000đ** | **10.000đ** | **30.000đ** |

| ID | Luật | Input (`Đơn hàng`, `Loại KH`, `Khu vực`) | Expected Output |
| --- | --- | --- | --- |
| TC1 | R1 | `600.000đ, VIP, Ngoại thành` | Miễn phí (`0 VNĐ`) |
| TC2 | R2 | `500.000đ, Thường, Nội thành` | Miễn phí (`0 VNĐ`) |
| TC3 | R3 | `500.000đ, Thường, Ngoại thành` | `20.000 VNĐ` |
| TC4 | R4 | `300.000đ, VIP, Nội thành` | `10.000 VNĐ` |
| TC5 | R5 | `300.000đ, VIP, Ngoại thành` | `30.000 VNĐ` |
| TC6 | R5 | `300.000đ, Thường, Nội thành` | `30.000 VNĐ` |

---

### Bài bảng 2: Máy bán nước tự động — Chuyển trạng thái (`eb9ee474`, `a29fdb08`, `4f7afd25`, `61b2ee6e`)

#### 1. Các trạng thái
- `S1`: Chờ khách hàng (bắt đầu)
- `S2`: Chờ thanh toán
- `S3`: Đã thanh toán
- `S4`: Hoàn thành (xuất sản phẩm, kết thúc)
- `S5`: Kết thúc do hết hàng (hoàn tiền, kết thúc)

#### 2. Lược đồ chuyển trạng thái
```mermaid
stateDiagram-v2
    [*] --> S1
    S1 --> S2: Chọn nước
    S2 --> S2: Chưa đủ tiền
    S2 --> S1: Hủy GD
    S2 --> S3: Đủ tiền
    S3 --> S4: Còn hàng
    S3 --> S5: Hết hàng
    S4 --> [*]
    S5 --> [*]
```

#### 3. Bảng chuyển trạng thái
| Trạng thái \ Sự kiện | Chọn nước | Hủy GD | Đủ tiền | Chưa đủ tiền | Còn hàng | Hết hàng |
| --- | --- | --- | --- | --- | --- | --- |
| `S1` (Chờ KH) | `S2` | – | – | – | – | – |
| `S2` (Chờ TT) | – | `S1` | `S3` | `S2` | – | – |
| `S3` (Đã TT) | – | – | – | – | `S4` | `S5` |
| `S4` (Hoàn thành) | – | – | – | – | – | – |
| `S5` (Hết hàng) | – | – | – | – | – | – |

#### 4. Các đường đi chính & Bảng Testcase (khuôn mẫu trên bảng lớp)
- `P1` (mua thành công): `S1 -> S2 -> S3 -> S4`
- `P2` (thanh toán đủ nhưng hết hàng): `S1 -> S2 -> S3 -> S5`
- `P3` (hủy giao dịch khi đang chờ thanh toán): `S1 -> S2 -> S1`
- `P4` (nạp tiền nhiều lần rồi mới thanh toán đủ): `S1 -> S2 -> S2 -> S3 -> S4`

| ID | Steps | Expected Output | Notes |
| --- | --- | --- | --- |
| TC01 | 1. Chọn loại nước 10k; 2. Nạp 10.000đ | Ở trạng thái Chờ TT, sau khi TT thì xuất sản phẩm, end | `P1` (còn hàng, mua thành công) |
| TC02 | 1. Chọn loại nước 20k; 2. Nạp 20.000đ | Đã TT, máy hoàn tiền, end do hết hàng | `P2` (TT đủ, hết hàng) |
| TC03 | 1. Chọn loại nước; 2. Hủy GD | Quay về `S1` và hoàn tiền (nếu có) | `P3` (hủy GD khi chờ TT) |
| TC04 | 1. Chọn nước 10k; 2. Nạp 5k; 3. Nạp thêm 5k | Máy sang màn hình chờ TT, báo chưa đủ, nạp thêm đủ -> xuất SP -> KT | `P4` (nạp tiền nhiều lần) |

---

### Bài bảng 3: Đăng ký thi — Lược đồ nhân quả & Ma trận ĐK–KQ (`8a32cf7a`, `3760c731`)

#### 1. Nguyên nhân (`C`) và Kết quả (`E`)
- **Nguyên nhân**: `C1`: Đã hoàn thành học phí; `C2`: Đủ điều kiện chuyên cần; `C3`: Không trùng lịch thi.
- **Kết quả**:
  - `E1`: Đăng ký thành công (`C1 ∧ C2 ∧ C3`)
  - `E2`: Báo chưa hoàn thành học phí, ĐK thất bại (`~C1`)
  - `E3`: Báo không đủ chuyên cần, ĐK thất bại (`~C2`)
  - `E4`: Thông báo trùng lịch thi, ĐK thất bại (`~C3`)

#### 2. Ma trận Điều kiện – Kết quả (`2^3 = 8` tổ hợp)
| Tổ hợp | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C1` (Học phí) | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| `C2` (Chuyên cần) | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| `C3` (Không trùng lịch) | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| **`E1` (Thành công)** | **1** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **`E2` (Chưa đóng HP)** | 0 | 0 | 0 | 0 | **1** | **1** | **1** | **1** |
| **`E3` (Không đủ CC)** | 0 | 0 | **1** | **1** | 0 | 0 | **1** | **1** |
| **`E4` (Trùng lịch)** | 0 | **1** | 0 | **1** | 0 | **1** | 0 | **1** |

#### 3. Bộ 8 Test case
| TC | Học phí | Chuyên cần | Lịch thi | Kết quả mong đợi |
| --- | --- | --- | --- | --- |
| 1 | Đã hoàn thành | Đủ | Không trùng | Đăng ký thành công (`E1`) |
| 2 | Đã hoàn thành | Đủ | Trùng | Báo trùng lịch, không ĐK (`E4`) |
| 3 | Đã hoàn thành | Không đủ | Không trùng | Báo không đủ CC, không ĐK (`E3`) |
| 4 | Đã hoàn thành | Không đủ | Trùng | Báo `E3, E4`, không ĐK |
| 5 | Chưa hoàn thành | Đủ | Không trùng | Báo chưa đóng học phí, không ĐK (`E2`) |
| 6 | Chưa hoàn thành | Đủ | Trùng | Báo `E2` và `E4`, không ĐK |
| 7 | Chưa hoàn thành | Không đủ | Không trùng | Báo `E2` và `E3`, không ĐK |
| 8 | Chưa hoàn thành | Không đủ | Trùng | Báo `E2, E3` và `E4`, không ĐK |
