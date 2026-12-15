# Các thuật toán trong dự án phát hiện dầu tràn từ ảnh SAR

**Dành cho:** người chưa học xử lý ảnh hoặc học máy.

**Đối chiếu mã nguồn:** ngày 18/11/2026.

Tài liệu này giải thích chương trình làm gì với một bức ảnh, vì sao cần từng bước và các thuật toán được nối với nhau như thế nào. Bạn không cần biết lập trình để đọc; công thức chỉ dùng để làm rõ ý tưởng và luôn có giải thích đi kèm.

Các ví dụ số nhỏ dưới đây là **ví dụ minh họa**, không phải số liệu thực nghiệm của dự án. Các cấu hình thật được dẫn tới file lưu trong `results/`. Phần mô tả tập trung vào mã đang dùng trong `src/sar_oil/` và `scripts/`; mã tự học và bản cũ trong `legacy/` có vai trò khác.

**Cách đọc:** lần đầu, đọc mục 1–9 rồi xem ví dụ tổng hợp ở mục 14. Mục 10–11 giải thích các nhánh dữ liệu; mục 12–13 giúp hiểu cách kiểm tra chất lượng. Bạn có thể bỏ qua công thức ở lượt đầu và đọc phần diễn giải ngay cạnh chúng.

## 1. Dự án muốn giải quyết việc gì?

Dự án nhận ảnh radar chụp mặt biển và tìm những vùng có khả năng là dầu tràn. Bạn có thể hình dung công việc giống người quan sát một tấm ảnh đen trắng: tìm những vệt đáng chú ý, xem hình dáng và mức độ khác biệt với xung quanh, rồi đưa ra nhận định.

**SAR** là viết tắt của *Synthetic Aperture Radar*, thường gọi là radar khẩu độ tổng hợp. Ảnh SAR biểu diễn tín hiệu radar phản hồi về cảm biến. Độ sáng trong ảnh này không có nghĩa là màu sắc mà mắt người nhìn thấy ngoài biển.

Trong điều kiện phù hợp, dầu làm giảm các gợn sóng nhỏ trên mặt nước, khiến tín hiệu radar phản hồi yếu đi. Vùng có dầu vì thế có thể tối hơn vùng biển xung quanh. Tuy nhiên, vùng gió yếu hoặc những hiện tượng khác cũng có thể tạo vùng tối tương tự. Những vùng giống dầu nhưng không phải dầu được gọi là **look-alike**.

Vì vậy, chương trình cần thực hiện hai việc riêng:

1. **Tìm vùng nghi ngờ:** vị trí nào đủ tối để cần xem xét?
2. **Phân loại vùng:** những vùng đã tìm được có đặc điểm giống dầu hay không?

Nếu bước đầu bỏ sót một vết dầu thì bộ phân loại phía sau không thể tự tìm lại nó. Đây là lý do phải đánh giá cả chuỗi xử lý.

## 2. Sáu khái niệm cần biết trước

| Khái niệm | Giải thích dễ hiểu | Ví dụ trong dự án |
|---|---|---|
| Pixel, hay điểm ảnh | Một ô nhỏ tạo nên ảnh | Ảnh rộng 100 ô, cao 100 ô có 10.000 pixel |
| Ảnh xám | Mỗi pixel chứa một số biểu diễn mức sáng | Sau đổi thang về `[0, 1]`, số gần 0 tối hơn số gần 1 |
| Cửa sổ lân cận | Một ô vuông nhỏ bao quanh pixel đang xét | Cửa sổ `7×7` gồm 49 pixel |
| Mask, hay mặt nạ | Một ảnh đánh dấu vị trí được chọn | `1` là vùng đang xét, `0` là ngoài vùng đó |
| Vùng, hay đối tượng | Một nhóm pixel nối liền nhau | Một vệt tối có thể là một vùng gồm hàng trăm pixel |
| Đặc trưng | Một con số mô tả tính chất của vùng | Độ dài tương đối, độ tối hoặc độ rõ của đường biên |

Ví dụ ảnh xám rất nhỏ:

```text
0,80  0,75  0,78  0,82
0,79  0,18  0,20  0,81
0,77  0,16  0,19  0,80
0,82  0,78  0,79  0,83
```

Bốn ô ở giữa tối hơn xung quanh. Nếu chọn các pixel có giá trị nhỏ hơn `0,30`, ta được mask:

```text
0  0  0  0
0  1  1  0
0  1  1  0
0  0  0  0
```

Đây mới là một vùng tối được chọn, chưa phải kết luận có dầu.

Hai đại lượng được dùng nhiều ở các phần sau:

- **Trung bình:** cộng các giá trị rồi chia cho số lượng; mô tả mức sáng điển hình.
- **Phương sai và độ lệch chuẩn:** mô tả mức độ các giá trị khác nhau. Các pixel gần bằng nhau cho độ lệch chuẩn nhỏ; sáng tối chênh nhau nhiều cho độ lệch chuẩn lớn. Độ lệch chuẩn là căn bậc hai của phương sai.

## 3. Nhìn toàn bộ quy trình trước khi đi vào từng thuật toán

Luồng chính của nhánh SOS, sử dụng ảnh PNG:

```text
Ảnh đầu vào
    ↓
Đổi sang ảnh xám và đưa giá trị về [0, 1]
    ↓
Lọc nhiễu: làm giảm những dao động sáng tối nhỏ
    ↓
Phân ngưỡng: đánh dấu các pixel tối
    ↓
Xử lý mask và bỏ các vùng quá nhỏ
    ↓
Đánh số từng vùng nối liền nhau
    ↓
Đo 8 đặc trưng cho mỗi vùng
    ↓
Cây quyết định hoặc SVM chấm điểm từng vùng
    ↓
Giữ các vùng được dự đoán là dầu
    ↓
Xuất mask, ảnh tô màu kết quả và thông tin từng vùng
```

Chuỗi các bước như vậy được gọi là **pipeline**. Đầu ra của bước trước là đầu vào của bước sau.

Nhánh Sentinel-1 vật lý có thêm bước hiệu chuẩn và xử lý góc tới trước khi lọc. QPOSD có cách chuẩn bị ảnh và nhãn riêng. Các khác biệt được giải thích ở mục 10 và 11.

Mã nối các bước của SOS: [`pipeline.py`](../src/sar_oil/pipeline.py), hai hàm `candidates()` và `predict()`.

## 4. Chuẩn bị ảnh: đổi cách biểu diễn số

### 4.1. Ảnh PNG của SOS

Chương trình đọc ảnh thành ảnh xám rồi chia giá trị cho `255`:

```text
giá trị mới = giá trị xám ban đầu / 255

0   → 0
128 → khoảng 0,502
255 → 1
```

Thao tác này giúp các bước sau làm việc trên cùng một thang số. Nó không tự loại nhiễu, không bổ sung thông tin vật lý và không phải hiệu chỉnh góc tới của radar.

Mask tham chiếu được đọc riêng: giá trị từ `128` trở lên được xem là dầu theo quy ước đọc mask SOS. Ngưỡng này dùng để đọc **đáp án**, không phải ngưỡng phát hiện dầu trong ảnh.

Mã nguồn: [`data.py`](../src/sar_oil/data.py), hàm `read_pair()`.

### 4.2. Công suất tuyến tính và thang log ở các nhánh vật lý

Ở Cantarell và QPOSD, đầu vào chứa các giá trị tín hiệu có thể chênh nhau rất lớn. Chương trình lọc trên **công suất tuyến tính**, tức giá trị trước khi lấy log, rồi mới biến đổi:

```text
dB = 10 × log10(công suất)
```

Ví dụ công suất `1`, `10`, `100` lần lượt thành `0`, `10`, `20 dB`. Thang log nén sự chênh lệch lớn thành khoảng dễ xử lý hơn. Mã dùng một số dương rất nhỏ làm giới hạn dưới để tránh lấy log của 0.

Tiếp theo, chương trình lấy hai mốc phân vị `1%` và `99%` của ảnh log. Có thể hiểu là tìm mức nằm gần đầu tối và mức nằm gần đầu sáng của danh sách pixel đã sắp xếp, để một vài giá trị cực đoan không quyết định toàn bộ thang ảnh.

```text
ảnh chuẩn hóa = (ảnh log − mốc 1%) / (mốc 99% − mốc 1%)
```

Giá trị thấp hơn 0 được đưa về 0; cao hơn 1 được đưa về 1. Nếu hai mốc gần như bằng nhau, chương trình trả ảnh toàn 0. Đây là phép chuẩn bị ảnh cho thuật toán; không thể diễn giải giá trị sau chuẩn hóa như công suất radar gốc.

Mã nguồn: `normalize_power()` trong [`cantarell_pipeline.py`](../scripts/cantarell/cantarell_pipeline.py) và `display_normalize()` trong [`extract_qposd_regions.py`](../scripts/qposd/extract_qposd_regions.py).

## 5. Lọc nhiễu: vì sao cần và có những cách nào?

Ảnh SAR thường có những hạt sáng tối lấm tấm gọi là **nhiễu đốm**, hay *speckle*. Nếu chọn vùng tối ngay trên ảnh nhiều nhiễu, chương trình có thể tạo ra rất nhiều vùng nhỏ vụn.

Bộ lọc xem một pixel cùng các pixel lân cận rồi tính lại giá trị của nó. Cần cân bằng giữa làm ảnh bớt nhiễu và giữ những chi tiết nhỏ có ích.

### 5.1. Lọc trung bình — Mean filter

**Ý tưởng:** thay pixel bằng trung bình của một cửa sổ quanh nó.

Nếu cửa sổ có các số `2, 2, 2, 2, 12`, trung bình là `4`. Giá trị bất thường `12` được giảm ảnh hưởng, nhưng cũng kéo trung bình lên. Trong ảnh thật, thao tác thực hiện trên cửa sổ hai chiều.

Dự án dùng lọc trung bình để tính thống kê cho Lee và Niblack; nhánh Cantarell cũng có cấu hình dùng nó trực tiếp để so sánh.

Hàm `mean_filter()` dùng **bảng tổng tích lũy** (*summed-area table*): tính trước các tổng từ góc ảnh, sau đó lấy tổng mỗi cửa sổ bằng bốn giá trị ở các góc. Cách này tránh cộng lại toàn bộ pixel mỗi lần dịch cửa sổ.

**Hạn chế:** dễ làm mờ biên và chi tiết nhỏ.

### 5.2. Lọc trung vị — Median filter

**Ý tưởng:** sắp xếp các giá trị trong cửa sổ, lấy số nằm giữa.

Với `2, 2, 2, 2, 12`, trung vị là `2`. Một giá trị quá lớn ít chi phối kết quả hơn so với tính trung bình.

Trong dự án, Median là một lựa chọn được đem ra thực nghiệm, với các cửa sổ như `3×3` và `5×5` ở SOS.

**Hạn chế:** vẫn có thể làm mất vùng nhỏ hoặc thay đổi hình dáng; việc hữu ích với một loại nhiễu không đảm bảo tốt nhất cho ảnh SAR đang xét.

### 5.3. Lọc Gaussian

**Ý tưởng:** tính trung bình có trọng số; pixel gần tâm thường có ảnh hưởng lớn hơn pixel xa tâm. Các trọng số có dạng đường cong hình chuông.

Tham số `sigma` điều khiển độ trải rộng của trọng số. Trong mã hiện tại, bộ lọc dùng chiều rộng 5 pixel, chạy một lượt theo hàng rồi một lượt theo cột. Đây là cách tính tách được của Gaussian hai chiều.

**Hạn chế:** làm ảnh mượt hơn nhưng có thể làm nhòe ranh giới giữa vết dầu và nền.

### 5.4. Lọc Lee — thay đổi mức làm mượt theo từng nơi

**Ý tưởng:** ở vùng khá đồng đều, làm mượt nhiều; ở vùng có biến thiên đủ lớn so với mức nhiễu ước lượng, giữ lại nhiều giá trị gốc hơn.

Công thức đúng với bản triển khai hiện tại:

```text
ảnh sau lọc = m + w × (x − m)

nhiễu ước lượng = m² / L
w = max(v − nhiễu ước lượng, 0) / max(v, số rất nhỏ)
```

Trong đó:

- `x`: giá trị pixel ban đầu.
- `m`: trung bình trong cửa sổ quanh pixel.
- `v`: phương sai trong cửa sổ đó.
- `L`, tên trong cấu hình là `looks`: tham số dùng để ước lượng mức nhiễu.
- `w`: trọng số từ 0 đến 1, quyết định giữ lại bao nhiêu thông tin của pixel gốc.

Ví dụ giả sử `x = 0,80`, `m = 0,50`:

| Trọng số `w` | Kết quả | Ý nghĩa |
|---|---|---|
| `0` | `0,50` | Thay hoàn toàn bằng trung bình cục bộ |
| `0,5` | `0,65` | Giữ một phần khác biệt ban đầu |
| Gần `1` | Gần `0,80` | Giữ nhiều giá trị gốc |

Cấu hình SOS đã chọn dùng **Lee `7×7`, `looks = 4`**. Tham số này là lựa chọn trong thí nghiệm; riêng ảnh PNG SOS không cho phép coi `looks = 4` là số lần quan sát thực đã được xác nhận của cảm biến.

Lee có cơ chế hạn chế làm mờ ở nơi biến thiên lớn, nhưng **không bảo đảm giữ nguyên mọi đường biên**. Nếu tín hiệu yếu hoặc cửa sổ không phù hợp, chi tiết vẫn có thể bị mất.

Mã của các bộ lọc: [`core.py`](../src/sar_oil/core.py), `mean_filter()`, `correlate()` và `filter_image()`. Lựa chọn `none` giữ nguyên ảnh để làm mốc so sánh.

## 6. Phân ngưỡng: biến ảnh xám thành vùng nghi ngờ

Phân ngưỡng đặt ra một ranh giới về độ sáng. Pixel tối hơn ranh giới được đánh dấu là ứng viên. Dự án có hai cách: **Otsu** và **Niblack**.

### 6.1. Otsu — tìm một ngưỡng chung cho cả ảnh

Trước hết, chương trình đếm có bao nhiêu pixel ở từng mức sáng. Bảng đếm đó gọi là **histogram**, hay biểu đồ phân bố mức xám.

Otsu thử các cách chia histogram thành hai nhóm tối và sáng. Nó chọn ngưỡng khiến hai nhóm tách biệt tốt theo tiêu chí phương sai giữa nhóm:

```text
điểm phân chia = tỷ lệ nhóm tối × tỷ lệ nhóm sáng
                 × (trung bình nhóm tối − trung bình nhóm sáng)²
```

Không cần thuộc công thức: thuật toán tìm một cách chia mà mức sáng điển hình của hai nhóm khác nhau rõ, đồng thời có xét số lượng pixel của mỗi nhóm.

Mã hiện tại dùng **256 khoảng mức sáng cố định trong `[0, 1]`**. Nếu nhiều ngưỡng cùng đạt điểm cao nhất, nó lấy ngưỡng đầu tiên. Sau đó chọn pixel theo điều kiện `giá trị < ngưỡng`.

**Ưu điểm:** chỉ cần một ngưỡng, cách làm dễ giải thích.

**Hạn chế:** nếu mức sáng nền thay đổi mạnh giữa các phần của ảnh hoặc không có hai nhóm tách biệt rõ, một ngưỡng chung có thể chọn sai nhiều vùng.

### 6.2. Niblack — mỗi nơi có ngưỡng riêng

**Ý tưởng:** so pixel với vùng lân cận của chính nó. Một pixel được xét xem có tối hơn đáng kể so với xung quanh hay không.

Công thức trong dự án:

```text
ngưỡng tại pixel = trung bình cục bộ − k × độ lệch chuẩn cục bộ
```

Ví dụ trung bình cục bộ là `0,60`, độ lệch chuẩn là `0,10`, và `k = 0,5`:

```text
ngưỡng = 0,60 − 0,5 × 0,10 = 0,55
```

Pixel `0,40` được chọn; pixel `0,58` không được chọn.

- `size`: độ rộng cửa sổ để tính thống kê, chẳng hạn `31×31`.
- `k`: mức yêu cầu tối hơn nền. Với cùng cửa sổ và độ lệch chuẩn dương, tăng `k` làm ngưỡng thấp hơn, nên điều kiện chọn khắt khe hơn.

**Ưu điểm:** thích ứng với sự thay đổi mức sáng nền giữa các vị trí.

**Hạn chế:** nhạy với cửa sổ và `k`; cũng có thể sinh nhiều vùng vụn hoặc làm đứt một vết dài. Ngưỡng thích nghi không mặc nhiên cho kết quả tốt hơn Otsu.

Mã nguồn: [`core.py`](../src/sar_oil/core.py), `otsu()` và `threshold()`. Với ảnh gần như đồng nhất, `threshold()` trả mask rỗng.

## 7. Làm sạch mask và gom pixel thành từng vùng

### 7.1. Hình thái học: co, giãn, mở và đóng

Sau phân ngưỡng, mask có thể có chấm vụn, khe hẹp hoặc lỗ nhỏ. **Hình thái học** chỉnh hình dạng của các vùng nhị phân bằng một mẫu lân cận nhỏ, gọi là phần tử cấu trúc.

| Phép toán | Cách hiểu | Tác dụng có thể có |
|---|---|---|
| Co — Erosion | Pixel chỉ còn được chọn khi toàn bộ vị trí trong mẫu lân cận đều được chọn | Làm vùng nhỏ lại, bỏ chấm nhỏ hoặc nối mảnh |
| Giãn — Dilation | Pixel được chọn nếu có ít nhất một vị trí trong mẫu lân cận được chọn | Làm vùng nở ra, có thể nối những phần gần nhau |
| Mở — Opening | Co rồi giãn | Bỏ chi tiết nhỏ, làm đứt nối mảnh |
| Đóng — Closing | Giãn rồi co | Lấp khe hoặc lỗ đủ nhỏ, có thể nối vùng |

Mã hậu xử lý có các lựa chọn `none`, `close` và `open_close`. Với bán kính mặc định 1, phần tử cấu trúc là hình dấu cộng. Bên ngoài ảnh được xem là nền.

Các thao tác này cũng có thể xóa vết dầu nhỏ hoặc nối nhầm hai vùng. **Cấu hình SOS được chọn không dùng mở/đóng**, dù mã có triển khai chúng để thực nghiệm. Điều này không có nghĩa mọi thao tác hình thái đều biến mất: co và giãn còn được dùng khi đo biên và vùng nền ở mục 8.

### 7.2. Gán nhãn liên thông 8 hướng

Để biết có bao nhiêu vùng riêng biệt, chương trình gán một số nguyên cho từng nhóm pixel nối nhau. Quy tắc **8 hướng** coi cả tiếp xúc ngang, dọc và chéo là nối nhau.

```text
Mask:             Nhãn vùng:
1 1 0 0 0         1 1 0 0 0
0 1 0 1 1         0 1 0 2 2
0 0 0 0 1         0 0 0 0 2
```

Nhãn `1` và `2` chỉ là số định danh vùng, chưa phải tên lớp dầu hay không dầu.

Hàm `label()` dùng hai ý tưởng:

1. **Run-length:** đọc mỗi hàng thành các đoạn pixel được chọn liên tiếp, thay vì xử lý rời từng pixel.
2. **Union-Find:** khi các đoạn của hai hàng kề nhau nối được với nhau, gộp chúng vào cùng một nhóm. Cuối cùng đánh lại số cho các nhóm.

### 7.3. Bỏ vùng nhỏ bằng `min_area`

Chương trình đếm số pixel của mỗi vùng và bỏ vùng có diện tích nhỏ hơn `min_area`. Với `min_area = 64`, vùng 20 pixel bị bỏ, vùng 64 pixel được giữ.

Đây là **diện tích tính bằng pixel**, không tự động là mét vuông. Ngưỡng 64 cũng không có nghĩa vùng phải có hình vuông `8×8`; vùng có bất kỳ hình dạng nào với đủ số pixel đều đạt.

Bước này giảm vùng vụn, nhưng có thể loại cả vết dầu thật nhỏ. Cấu hình `operation = none` vẫn áp dụng lọc diện tích: nó chỉ tắt mở/đóng hình thái.

Mã nguồn: [`core.py`](../src/sar_oil/core.py), `morph()`, `label()` và `postprocess()`.

## 8. Trích xuất 8 đặc trưng: biến mỗi vùng thành một hàng số

Bộ phân loại trong dự án không trực tiếp đọc toàn bộ ảnh như một mạng học sâu. Nó nhận **8 con số cho từng vùng**. Có thể hình dung đây là phiếu mô tả một vệt tối.

| Tên trong mã | Tên dễ hiểu | Câu hỏi mà nó trả lời |
|---|---|---|
| `area_fraction` | Tỷ lệ diện tích | Vùng chiếm bao nhiêu phần của ảnh? |
| `elongation` | Độ kéo dài | Vùng gần tròn hay dài và hẹp? |
| `extent` | Độ lấp đầy khung bao | Vùng chiếm bao nhiêu phần của hình chữ nhật bao quanh nó? |
| `complexity` | Độ phức tạp đường biên | Biên dài đến đâu so với diện tích? |
| `mean` | Độ sáng trung bình | Toàn vùng tối hay sáng ở mức nào? |
| `std` | Độ lệch chuẩn mức sáng | Bên trong đồng đều hay loang lổ? |
| `boundary_gradient` | Mức thay đổi sáng tối tại biên | Ranh giới vùng có rõ không? |
| `background_contrast` | Tương phản với nền quanh vùng | Vùng tối hơn xung quanh bao nhiêu? |

### 8.1. Diện tích và độ lấp đầy khung bao

```text
area_fraction = số pixel của vùng / tổng số pixel của ảnh
extent = số pixel của vùng / số pixel trong khung chữ nhật bao vùng
```

Ví dụ vùng có 100 pixel trong ảnh 10.000 pixel thì `area_fraction = 0,01`, tức 1%. Nếu khung bao có 200 pixel thì `extent = 0,5`.

Khung bao ở đây là hình chữ nhật theo hàng và cột ảnh. Một vệt chéo mảnh có thể có khung bao lớn nhưng độ lấp đầy thấp.

### 8.2. Độ kéo dài

Chương trình xem tọa độ các pixel trải rộng bao nhiêu theo hai hướng chính. Nó tính ma trận hiệp phương sai tọa độ, rồi tìm hai **trị riêng**: hai con số biểu diễn độ trải rộng theo hai hướng đó.

```text
elongation = căn((độ trải rộng lớn + ε) / (độ trải rộng nhỏ + ε))
```

`ε = 0,000001` là số nhỏ để tránh chia cho 0. Nếu độ trải rộng theo hai hướng gần nhau, kết quả gần 1. Nếu một hướng lớn hơn nhiều hướng còn lại, kết quả lớn hơn 1: vùng có xu hướng dài và hẹp.

Bạn chỉ cần nhớ ý nghĩa hình học; không cần tự tính trị riêng để hiểu pipeline.

### 8.3. Độ phức tạp đường biên

```text
complexity = P² / (4 × π × A)
```

`P` là chu vi, `A` là diện tích, `π` xấp xỉ `3,14159`. Với cùng diện tích, vùng có biên dài hơn nhận giá trị lớn hơn.

Trong mã, chu vi được đo bằng cách đếm **các cạnh ô pixel tiếp xúc với bên ngoài vùng**. Đây là quy ước trên lưới ảnh; không nên đòi hình tròn vẽ bằng pixel phải cho đúng giá trị lý tưởng của hình tròn liên tục.

### 8.4. Độ sáng trung bình và độ lệch chuẩn

Hai vùng có hình dáng giống nhau vẫn có thể khác về mức sáng bên trong. `mean` đo mức sáng chung; `std` đo mức biến thiên. Các giá trị này được đo trên ảnh đã chuẩn bị theo từng nhánh, không phải lúc nào cũng là giá trị radar gốc.

### 8.5. Gradient biên bằng Sobel

**Gradient** diễn tả độ thay đổi mức sáng theo vị trí. Nếu đi từ một pixel sang lân cận mà mức sáng thay đổi mạnh, gradient lớn.

Dự án dùng toán tử **Sobel** để đo thay đổi theo chiều ngang và dọc, rồi kết hợp:

```text
độ lớn gradient = căn(gradient ngang² + gradient dọc²)
```

Sau đó lấy trung bình trên các pixel biên của vùng. Biên được xác định bằng cách lấy vùng ban đầu trừ phần còn lại sau phép co.

Sobel ở đây tạo một **đặc trưng để phân loại**, không trực tiếp kết luận pixel nào là dầu.

### 8.6. Tương phản với nền xung quanh

Chương trình giãn vùng với bán kính 5 pixel rồi lấy các pixel nền nằm trong phần lân cận đó. Những pixel thuộc vùng ứng viên khác bị loại khỏi mẫu nền.

```text
background_contrast = (mức sáng nền − mức sáng vùng)
                      / (trị tuyệt đối mức sáng nền + ε)
```

Ví dụ nền có trung bình `0,60`, vùng có trung bình `0,20`: tương phản xấp xỉ `0,667`. Giá trị dương cho biết vùng tối hơn nền; càng lớn thường biểu thị mức chênh tương đối càng rõ. Nếu không có pixel nền trong vành, mã dùng nền toàn ảnh, hoặc trung bình ảnh nếu toàn ảnh không còn nền.

Không đặc trưng nào tự chứng minh đó là dầu. Bộ phân loại học cách kết hợp chúng từ các mẫu có nhãn.

Mã nguồn: `FEATURES` và `features()` trong [`core.py`](../src/sar_oil/core.py). [`qposd_fast_features.py`](../scripts/qposd/qposd_fast_features.py) gom tọa độ theo nhãn một lần để tính hiệu quả hơn, vẫn dùng cùng định nghĩa 8 đặc trưng.

## 9. Phân loại vùng: cây quyết định và SVM

### 9.1. Học từ đâu, dự đoán thế nào?

**Huấn luyện** là cho mô hình xem các vùng đã biết nhãn để học quy tắc. **Suy luận** là dùng mô hình đã học để dự đoán vùng trong ảnh mới.

Ở SOS, nhãn huấn luyện vùng ứng viên được tạo bằng tỷ lệ pixel dầu tham chiếu nằm trong chính vùng đó:

- Từ `50%` trở lên: mẫu dương, nhãn `1`.
- Không quá `5%`: mẫu âm, nhãn `0`.
- Nằm giữa hai mốc: mẫu chưa rõ, không dùng để huấn luyện bộ phân loại.

Đây là quy tắc riêng của nhánh SOS và **không phải IoU** dùng khi đánh giá ở mục 12. Mẫu âm SOS là nền theo nhãn dầu/nền, không đủ căn cứ gọi mọi mẫu âm là look-alike đã được xác nhận. QPOSD có nhãn dầu và look-alike riêng.

Khi suy luận, hàm dự đoán nhận ảnh, cấu hình và mô hình; không nhận mask đáp án. Mask tham chiếu chỉ được dùng riêng để huấn luyện hoặc chấm kết quả.

### 9.2. Chuẩn hóa đặc trưng trước khi học

Một đặc trưng có thể nhỏ như `0,01`, đặc trưng khác có thể lớn hơn `100`. Để các thang số không chênh lệch quá nhiều, `RegionModel` biến đổi từng cột:

```text
giá trị chuẩn hóa = (giá trị − trung bình trên tập huấn luyện)
                    / độ lệch chuẩn trên tập huấn luyện
```

Các giá trị trung bình và độ lệch chuẩn được lưu cùng mô hình và dùng lại khi dự đoán. Nếu một cột gần như không thay đổi, mã dùng hệ số chia bằng 1 để tránh chia cho 0. Đây là chuẩn hóa **bảng đặc trưng**, khác với chuẩn hóa ảnh ở mục 4.

### 9.3. Cây quyết định CART

**Ý tưởng:** đặt một chuỗi câu hỏi có hai nhánh trả lời, chẳng hạn “tương phản nền có lớn hơn một mốc không?”, rồi tiếp tục hỏi về độ kéo dài hoặc một đặc trưng khác.

Ví dụ tưởng tượng:

```text
Tương phản nền có lớn hơn một ngưỡng không?
    ├─ Không → đi vào nhánh trái
    └─ Có    → đi vào nhánh phải, xét tiếp độ kéo dài
```

Các câu hỏi và ngưỡng thật do quá trình học tìm ra. Mã dùng tiêu chí **Gini** để đo độ lẫn lộn nhãn: một nhóm chỉ có một lớp ít lẫn lộn hơn nhóm chứa cả hai lớp. Nó chọn phép chia làm giảm độ lẫn lộn nhiều nhất tại mỗi bước.

Hai tham số cần hiểu:

- `max_depth`: giới hạn độ sâu của cây, tức độ dài chuỗi quyết định.
- `min_leaf`: số mẫu tối thiểu trong một nút cuối, gọi là lá.

Tại lá, mã tính tỷ lệ mẫu dương trong dữ liệu huấn luyện. Điểm trả ra bằng tỷ lệ đó trừ `0,5`; điểm lớn hơn 0 được dự đoán là dầu. Tỷ lệ quan sát ở lá không phải một xác suất thực địa đã được hiệu chuẩn.

**Ưu điểm:** dễ lần theo các câu hỏi để giải thích quyết định.

**Hạn chế:** cây quá sâu có thể ghi nhớ các chi tiết riêng của tập huấn luyện và dự đoán kém trên dữ liệu mới, thường gọi là *học quá khớp*.

### 9.4. SVM tuyến tính

Hãy tưởng tượng mỗi vùng là một điểm trên biểu đồ: trục ngang là độ kéo dài, trục dọc là tương phản. SVM tìm một đường phân chia hai loại điểm, với mục tiêu phân biệt nhãn và tạo khoảng cách phân chia phù hợp. Trong dự án, điểm có tới 8 đặc trưng nên ranh giới là một mặt phẳng trong không gian nhiều chiều.

Khi dự đoán, mô hình tính:

```text
score = w1 × đặc trưng 1 + ... + w8 × đặc trưng 8 + b
```

Các đặc trưng trong công thức đã được chuẩn hóa. `w1` đến `w8` là trọng số học được; `b` dịch vị trí ranh giới. Trong mã, `b` được biểu diễn bằng cách thêm một cột toàn số 1 vào dữ liệu.

- `score > 0`: dự đoán dầu.
- `score ≤ 0`: dự đoán lớp còn lại.

**Điểm SVM không phải xác suất.** Ví dụ `score = 0,8` không có nghĩa “80% là dầu”.

Bản SVM hiện tại dùng **squared hinge loss**: phạt bình phương mức vi phạm ranh giới an toàn phân lớp. Tham số `C` điều khiển mức coi trọng phần phạt này so với việc giữ trọng số nhỏ. C lớn hơn không đồng nghĩa mô hình tốt hơn.

Để học trọng số, mã lặp các bước điều chỉnh theo gradient, tức hướng cho biết cần thay đổi trọng số thế nào để giảm hàm phạt. Nó có bước tăng tốc, giảm bước đi khi cần và kiểm tra hội tụ. “Hội tụ” nghĩa là phép tối ưu đạt điều kiện dừng, không chứng minh mô hình đã phát hiện dầu chính xác.

Mã mô hình: [`models.py`](../src/sar_oil/models.py), các lớp `CART`, `LinearSVM`, `RegionModel`. Quy tắc nhãn và lấy mẫu SOS: [`experiments.py`](../src/sar_oil/experiments.py).

## 10. Phần bổ sung ở Sentinel-1 vật lý

Người mới có thể đọc mục này sau khi hiểu luồng cơ bản. Các thao tác dưới đây chuẩn bị dữ liệu radar gốc cho nhánh Cantarell.

### 10.1. Nội suy song tuyến tính

Thông tin góc tới và hệ số hiệu chuẩn không nhất thiết có ở từng pixel. **Nội suy** ước lượng giá trị ở vị trí nằm giữa những điểm đã biết.

Nội suy song tuyến tính lấy bốn điểm ở bốn góc ô bao quanh vị trí cần tính, rồi tính trung bình có trọng số theo khoảng cách trên hai trục. Nếu vị trí ở đúng giữa bốn góc mang giá trị `10, 20, 30, 40`, kết quả là `25`.

Dự án dùng cách này cho lưới metadata và lấy mẫu ảnh. Mã kiểm tra phạm vi lưới; không tự ngoại suy ra ngoài phần dữ liệu được hỗ trợ.

### 10.2. Hiệu chuẩn sigma0 và hiệu chỉnh hình học gamma0

Giá trị số đọc từ ảnh gốc được gọi là **DN**. Bảng hiệu chuẩn, hay **LUT**, chứa hệ số từ metadata để chuyển DN thành đại lượng tán xạ:

```text
sigma0 = DN² / LUT_sigma²
gamma0 = sigma0 / cos(góc tới)
```

**Góc tới** mô tả hướng tia radar so với phương pháp tuyến của bề mặt tham chiếu. Trong mã Cantarell, góc tính bằng độ được đổi sang radian trước khi tính cos.

Có thể hiểu hiệu chuẩn như đổi số đọc của thiết bị sang thang đo thích hợp, còn gamma0 hiệu chỉnh một yếu tố diện tích hình học liên quan đến góc quan sát. Phép này **chưa loại mọi ảnh hưởng của góc tới, gió hay bề mặt biển**, và nhánh hiện tại chưa bổ sung xử lý nhiễu nhiệt.

Script minh họa Sentinel-1 riêng còn tính gamma0 từ LUT gamma rồi đối chiếu với cách chia sigma0 cho cos góc tới. Hai cách này cần được phân biệt khi đọc mã.

### 10.3. Căn chỉnh ảnh bằng tương quan pha

Ảnh tái tạo từ dữ liệu gốc có thể lệch một chút so với ảnh đã xuất trong bộ dữ liệu. Nếu ảnh và nhãn lệch nhau, phép đánh giá sẽ mất ý nghĩa.

Dự án dùng **tương quan pha** (*phase correlation*) để ước lượng cần dịch ảnh bao nhiêu hàng và cột. Nó sử dụng FFT, một phép biến đổi ảnh sang các thành phần tần số, rồi tìm đỉnh tương quan biểu thị độ dịch. Trước đó, mã trừ trung bình và dùng cửa sổ Hann để giảm ảnh hưởng của rìa ảnh.

Bản NumPy kiểm tra độ dịch nguyên pixel với thư viện. Độ dịch nhỏ hơn một pixel được tinh chỉnh bằng `scikit-image`, sau đó dịch ảnh bằng nội suy. Việc căn chỉnh dựa trên ảnh, không dò theo mask dầu để làm tăng điểm đánh giá.

### 10.4. Gió đang có vai trò gì?

Nhánh vật lý ghép thông tin gió ERA5 theo vị trí và thời gian, cung cấp bối cảnh khi xem dữ liệu. **Gió không nằm trong 8 đặc trưng đưa vào bộ phân loại hiện tại.** Việc hiển thị tốc độ gió không có nghĩa mô hình đã học cách dùng gió để nhận diện dầu.

Mã nguồn: [`prepare_cantarell_physical.py`](../scripts/cantarell/prepare_cantarell_physical.py), [`check_cantarell_registration.py`](../scripts/cantarell/check_cantarell_registration.py), [`sentinel_calibration_demo.py`](../scripts/physical/sentinel_calibration_demo.py).

## 11. Các nhánh thật đang dùng thuật toán nào?

Một thuật toán có trong mã không có nghĩa mọi nhánh đều bật nó. Các cấu hình lưu tại thời điểm viết tài liệu là:

| Nhánh | Chuẩn bị và tìm ứng viên | Bộ phân loại |
|---|---|---|
| SOS chính | PNG xám `/255` → Lee `7×7`, `L=4` → Otsu → giữ vùng từ 64 pixel | SVM tuyến tính, `C=10`, đủ 8 đặc trưng |
| SOS ngưỡng thích nghi bổ sung | PNG xám `/255` → Lee `7×7`, `L=1` → Niblack `51×51`, `k=0,2` → giữ vùng từ 64 pixel | CART, `max_depth=3`, `min_leaf=5`, đủ 8 đặc trưng |
| Cantarell vật lý, nhánh có lọc dùng trên Streamlit | Chuẩn bị gamma0 → Lee `7×7`, `L=4` trên công suất tuyến tính → log và chuẩn hóa phân vị → Niblack `31×31`, `k=0,5` → giữ vùng từ 64 pixel | SVM tuyến tính, `C=0,1`, đủ 8 đặc trưng |
| QPOSD | Kênh `T11` → log và chuẩn hóa phân vị → Otsu → giữ vùng từ 64 pixel; ảnh dùng để đo đặc trưng được lọc Lee riêng | CART, `max_depth=5`, `min_leaf=1`, đủ 8 đặc trưng |

Các cấu hình trong bảng đều không dùng mở/đóng ở bước hậu xử lý ứng viên.

**Điểm riêng của QPOSD:** bộ tìm ứng viên đã chọn không lọc ảnh trước phân ngưỡng, nhưng ảnh dùng để tính đặc trưng vẫn qua Lee `7×7`, `L=4` trên công suất tuyến tính rồi log và chuẩn hóa. Hai đường xử lý cùng dùng vị trí vùng ứng viên, không nên gộp thành lời giải thích “QPOSD hoàn toàn không lọc”. Đầu ra QPOSD dùng `0` cho nền, `1` cho dầu và `2` cho look-alike.

Cantarell còn giữ cấu hình thắng ban đầu **gamma0 + không lọc + Niblack + SVM** để đối chiếu. Nhánh có lọc trong bảng được bổ sung theo yêu cầu bài tập ở giai đoạn validation, trước khi chấm test; không phải tuyên bố rằng Lee cho kết quả cao nhất ở Cantarell.

Nguồn cấu hình:

- SOS: [`selected.json`](../results/sos/selected.json).
- SOS thích nghi: [`adaptive/selected.json`](../results/sos/adaptive/selected.json).
- Cantarell có lọc: [`requirements_selection.json`](../results/cantarell/requirements_selection.json); các lựa chọn ban đầu: [`selection.json`](../results/cantarell/selection.json).
- QPOSD: [`detection_selection.json`](../results/qposd/detection_selection.json), [`classifier_selection.json`](../results/qposd/classifier_selection.json) và [`qposd_pipeline.py`](../scripts/qposd/qposd_pipeline.py).

## 12. Biết thuật toán làm đúng bằng cách nào?

### 12.1. Ground truth là đáp án tham chiếu

**Ground truth**, viết tắt **GT**, là nhãn tham chiếu cho biết vùng nào được gán là dầu trong bộ dữ liệu. Chương trình so dự đoán với GT để chấm điểm. Khi có ảnh mà không có GT, ta có thể chạy dự đoán và xem kết quả, nhưng chưa tính được độ chính xác thật trên ảnh đó.

### 12.2. IoU: đo mức chồng khớp

```text
IoU = diện tích giao nhau / diện tích hợp lại
```

Giả sử vùng dự đoán có 100 pixel, vùng GT có 80 pixel, phần giao có 60 pixel:

```text
diện tích hợp = 100 + 80 − 60 = 120
IoU = 60 / 120 = 0,5
```

Đánh giá đối tượng trong dự án chấp nhận cặp dự đoán–GT có `IoU ≥ 0,5`. Việc chỉ chạm một vài pixel vào vết dầu thật chưa đủ để được tính phát hiện đúng.

### 12.3. Ghép một–một giữa dự đoán và đáp án

Mỗi vùng dự đoán chỉ được ghép với tối đa một vùng GT và ngược lại. Thuật toán ghép ưu tiên:

1. Ghép được nhiều cặp đạt ngưỡng IoU nhất.
2. Trong các cách có cùng số cặp, chọn tổng IoU lớn hơn.

Mã dùng `scipy.optimize.linear_sum_assignment` để giải bài toán phân công này. Nhờ đó, hai dự đoán cùng trùm lên một vết dầu không được tính thành hai lần phát hiện đúng.

Với QPOSD, phép chấm theo lớp còn yêu cầu đúng lớp dầu/look-alike. Nhánh này có thêm ghép theo vị trí để phân tích nhầm lớp, là một phép phân tích riêng.

### 12.4. Precision, Recall và F1

| Ký hiệu | Ý nghĩa |
|---|---|
| TP | Vùng dự đoán ghép đúng với GT |
| FP | Vùng dự đoán không ghép đúng, tức báo thừa theo quy tắc chấm |
| FN | Vùng GT không được ghép đúng, tức bỏ sót theo quy tắc chấm |

```text
Precision = TP / (TP + FP)
Recall    = TP / (TP + FN)
F1        = 2 × TP / (2 × TP + FP + FN)
```

- **Precision:** trong những vùng chương trình báo là dầu, bao nhiêu vùng đúng?
- **Recall:** trong những vết dầu tham chiếu, chương trình tìm được bao nhiêu?
- **F1:** kết hợp Precision và Recall; cần xét cả báo thừa lẫn bỏ sót.

Ví dụ có 10 vùng GT, chương trình đưa ra 8 vùng dự đoán và ghép đúng 6 cặp: `TP=6`, `FP=2`, `FN=4`. Khi đó Precision là `0,75`, Recall là `0,60`, F1 khoảng `0,667`.

Nếu mẫu số bằng 0, mã trả `None` ở các phép tính liên quan; không tự biến trường hợp không xác định thành điểm hoàn hảo.

### 12.5. Điểm theo pixel khác điểm theo đối tượng

**Pixel IoU** xét phần diện tích giao và hợp trên toàn mask. **Dice** tính hai lần phần giao chia cho tổng diện tích dự đoán và GT. Hai chỉ số này quan tâm đến mức khớp diện tích.

**F1 đối tượng** lại xét những vùng riêng biệt và các cặp ghép. Một dự đoán có thể che đúng phần lớn diện tích của một vệt lớn nhưng gộp nhiều vệt nhỏ thành một vùng, nên đạt mức khớp pixel khá mà điểm đối tượng vẫn thấp.

QPOSD còn báo **Macro-F1 theo lớp**: tính F1 riêng cho dầu và look-alike rồi lấy trung bình hai lớp. Đây cũng không phải F1 trung bình theo ảnh.

### 12.6. Phân loại khi đã biết vùng khác với tự tìm dầu từ ảnh

Nếu đưa sẵn đúng vị trí từng vùng cho bộ phân loại, bài toán chỉ còn chọn nhãn. Khi chạy toàn bộ pipeline, chương trình còn phải tự tìm đúng vùng trước.

Vì vậy, điểm phân loại trên vùng có sẵn không thể dùng thay cho điểm phát hiện tự động. Đây là phân biệt quan trọng khi đọc báo cáo QPOSD.

Mã đánh giá: [`evaluation.py`](../src/sar_oil/evaluation.py) và [`qposd_metrics.py`](../scripts/qposd/qposd_metrics.py).

## 13. Vì sao chọn một cấu hình và làm sao kiểm tra bản tự viết?

### 13.1. Chia dữ liệu thành ba phần

| Phần dữ liệu | Vai trò | Cách hình dung |
|---|---|---|
| Train | Học trọng số hoặc cây | Bài luyện có đáp án |
| Validation | So sánh thuật toán, chọn tham số | Bài kiểm tra để chọn phương pháp học |
| Test | Đánh giá cấu hình đã chọn | Bài thi cuối |

Dự án thử các tổ hợp bộ lọc, ngưỡng, diện tích tối thiểu, nhóm đặc trưng và mô hình. Việc thử một danh sách tổ hợp được gọi là **tìm kiếm trên lưới cấu hình**. Nhánh SOS sàng lọc trước rồi mới thử sâu hơn trên các cấu hình giữ lại, không thử mọi tổ hợp có thể có trên đời.

Quy tắc xếp hạng SOS coi các cấu hình nằm trong khoảng `0,005` so với F1 tốt nhất là nhóm gần nhau, rồi ưu tiên Recall và thời gian chạy. Vì thế, “được chọn” không nhất thiết là “có F1 cao nhất tuyệt đối”.

Khi đã xem test, chỉnh tham số để làm điểm test tăng rồi tiếp tục gọi đó là đánh giá độc lập sẽ không còn đúng ý nghĩa phép thử. SOS cũng thiếu mã cảnh gốc nên chưa đảm bảo các tập hoàn toàn độc lập theo cảnh chụp.

### 13.2. Đối chứng NumPy với thư viện

Phần lớn thuật toán ảnh cốt lõi và hai bộ phân loại có bản tự cài bằng NumPy. Dự án đối chiếu với các công cụ tương ứng:

- **SciPy:** lọc, hình thái học, gán nhãn và nội suy.
- **scikit-image:** Otsu, Niblack, thuộc tính vùng và căn chỉnh ảnh.
- **scikit-learn:** cây quyết định và SVM tuyến tính.

Riêng Lee tham chiếu được ghép từ các toán tử SciPy theo cùng công thức, không phải một API Lee độc lập.

Cần tách hai câu hỏi: **“Bản tự viết có tính đúng theo quy ước đã chọn không?”** và **“Phương pháp đó có phát hiện dầu tốt trên dữ liệu này không?”** Hai bản tính gần nhau không đồng nghĩa khả năng nhận diện dầu cao. Cũng không nên gọi toàn bộ dự án là chỉ dùng NumPy, vì đánh giá và nhiều phần hỗ trợ vẫn dùng thư viện.

### 13.3. Bootstrap theo cảnh để xem chênh lệch có ổn định không

Nhánh Cantarell so sánh kết quả gamma0 và sigma0 bằng **bootstrap ghép cặp theo cảnh**:

1. Chọn lại ngẫu nhiên các cảnh, cho phép một cảnh được chọn nhiều lần.
2. Dùng cùng danh sách cảnh đó cho hai cách xử lý.
3. Tính chênh lệch F1, lặp nhiều lần; mặc định là 2.000 lần.
4. Lấy khoảng từ phân vị `2,5%` đến `97,5%` của các chênh lệch hợp lệ.

Việc lấy cả cảnh giúp giữ các ảnh nhỏ cùng cảnh đi cùng nhau. Nếu khoảng chênh lệch còn bao gồm 0, phép phân tích này chưa cho thấy lợi ích rõ ràng. Kết quả hiện tại chưa chứng minh gamma0 làm tăng F1; số cảnh ít cũng giới hạn kết luận.

Mã nguồn: [`experiments.py`](../src/sar_oil/experiments.py), [`reference.py`](../src/sar_oil/reference.py), [`evaluate_cantarell.py`](../scripts/cantarell/evaluate_cantarell.py).

## 14. Một ví dụ đi xuyên suốt pipeline

**Ví dụ giả định**, nhằm nối các khái niệm; các điểm số dưới đây không phải đầu ra của mô hình đã lưu.

Giả sử có ảnh 100×100 pixel:

1. **Chuẩn bị ảnh:** đổi giá trị về `[0, 1]`.
2. **Lee:** giảm dao động sáng tối nhỏ quanh từng pixel.
3. **Otsu:** giả sử tìm được ngưỡng `0,35`; đánh dấu pixel tối hơn mức này.
4. **Liên thông:** gom mask thành ba vùng A, B, C với diện tích lần lượt 120, 20 và 90 pixel.
5. **Lọc diện tích:** với `min_area=64`, bỏ B; A và C còn lại.
6. **Đặc trưng:** đo 8 con số cho A và 8 con số cho C.
7. **Phân loại:** giả sử SVM cho A điểm `+0,7`, C điểm `−0,2`; giữ A làm vùng dầu dự đoán.
8. **Xuất kết quả:** mask cuối đánh dấu A; ảnh overlay tô màu A trên ảnh gốc.
9. **Đánh giá riêng:** nếu có GT, tính IoU và ghép vùng để xác định A có được tính là phát hiện đúng hay không.

Nếu B thực ra là dầu thì nó đã bị loại ở bước diện tích. SVM không còn nhận B để xét. Nếu A được dự đoán là dầu nhưng không khớp đủ với GT, nó vẫn có thể bị tính là báo thừa khi chấm theo đối tượng.

Đó là lý do cải thiện một bước chưa chắc làm cả pipeline tốt hơn.

## 15. Những điều nên nhớ khi giải thích dự án

- Vùng tối là dấu hiệu để tìm ứng viên; không phải bằng chứng chắc chắn có dầu.
- Lọc tốt cần giữ cân bằng giữa giảm nhiễu và giữ chi tiết. Không có căn cứ nói Lee luôn tốt nhất.
- Otsu dùng một ngưỡng toàn ảnh; Niblack tính ngưỡng theo từng lân cận.
- Các số `7×7`, `k`, `looks`, `64` hay `C` là tham số có ý nghĩa khác nhau, không phải các hằng số đúng cho mọi ảnh SAR.
- Tám đặc trưng mô tả hình dạng, mức sáng và tương phản; CART hoặc SVM dùng chúng để phân loại vùng.
- Một bước có trong mã chưa chắc được bật trong cấu hình cuối. Đọc file lựa chọn của đúng nhánh để biết chuỗi thật.
- Kết quả trên SOS, QPOSD và Cantarell không thể cộng lại thành bằng chứng rằng một pipeline Sentinel-1 duy nhất đã làm tốt mọi yêu cầu.
- Các nhánh hiện tại phục vụ học tập và thực nghiệm; chưa chứng minh khả năng cảnh báo thực tế tại miền Trung. Mô phỏng trôi dầu trong `study_guide/` là minh họa riêng, chưa phải chức năng đã tích hợp và kiểm chứng của chuỗi phát hiện.

## 16. Đọc mã nguồn theo thứ tự nào?

| Thứ tự | File | Nên xem gì? |
|---|---|---|
| 1 | [`src/sar_oil/pipeline.py`](../src/sar_oil/pipeline.py) | Thứ tự các bước từ ảnh đến dự đoán |
| 2 | [`src/sar_oil/core.py`](../src/sar_oil/core.py) | Bộ lọc, ngưỡng, hình thái, liên thông và 8 đặc trưng |
| 3 | [`src/sar_oil/models.py`](../src/sar_oil/models.py) | Chuẩn hóa đặc trưng, CART và SVM |
| 4 | [`src/sar_oil/evaluation.py`](../src/sar_oil/evaluation.py) | IoU, ghép đối tượng, Precision, Recall và F1 |
| 5 | [`src/sar_oil/experiments.py`](../src/sar_oil/experiments.py) | Nhãn huấn luyện, thử cấu hình và chọn mô hình |
| 6 | [`scripts/cantarell/cantarell_pipeline.py`](../scripts/cantarell/cantarell_pipeline.py) | Thứ tự lọc công suất, log, ngưỡng và phân loại ở nhánh vật lý |
| 7 | [`scripts/qposd/qposd_pipeline.py`](../scripts/qposd/qposd_pipeline.py) | Hai đường chuẩn bị ảnh cho tìm vùng và đo đặc trưng |

Muốn xem các bài tự học nhỏ, mở [`study_guide/README.md`](../study_guide/README.md). Muốn biết phần nào đã có bằng chứng và phần nào còn thiếu, đọc [đánh giá dự án và đối chiếu Đề 18](DANH_GIA_DU_AN_VA_DOI_CHIEU_DE_18.md).
