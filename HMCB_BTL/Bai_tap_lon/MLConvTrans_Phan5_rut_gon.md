# PHẦN 5 — KẾT QUẢ NGHIÊN CỨU
*Kịch bản thuyết trình rút gọn – Slide 52–66*

## 1. Thiết lập huấn luyện và đánh giá (Slide 52–54)

### Slide 52 — Cấu hình huấn luyện

Trước tiên, nhóm tác giả sử dụng các tham số huấn luyện như sau:

- **Optimizer = Adam:** Thuật toán tối ưu dùng để cập nhật trọng số của mạng, giúp mô hình giảm sai số trong quá trình học.
- **Learning rate = 0.0001:** Tốc độ học, quyết định mức độ thay đổi trọng số sau mỗi lần cập nhật. Giá trị nhỏ giúp quá trình học ổn định và hạn chế việc mô hình cập nhật quá mạnh.
- **Batch size = 64:** Mỗi lần cập nhật trọng số, mô hình xử lý 64 mẫu dữ liệu. Batch size ảnh hưởng đến tốc độ huấn luyện và độ ổn định của quá trình tối ưu.
- **Maximum epochs = 200:** Mô hình được phép duyệt qua toàn bộ tập huấn luyện tối đa 200 lần. Mỗi lần duyệt hết dữ liệu được gọi là một epoch.
- **Loss function = Cross-entropy:** Hàm đo mức độ khác biệt giữa dự đoán của mô hình và nhãn thực tế. Mục tiêu huấn luyện là giảm giá trị hàm mất mát này.

Ngoài ra, nhóm tác giả sử dụng class-weighted training để tăng trọng số cho những hoạt động có ít mẫu, hạn chế tình trạng mô hình thiên lệch về các lớp phổ biến.

Các thí nghiệm được thực hiện trên TensorFlow, sử dụng GPU Nvidia Tesla V100 16 GB và lặp lại 10 lần độc lập để tính kết quả trung bình.

### Slide 53 — Hai giai đoạn hoạt động

Mô hình có hai chế độ:

- **Training:** Có nhãn thực tế để tính loss, cập nhật trọng số bằng Adam và sử dụng dropout để hạn chế overfitting.
- **Inference:** Dùng mô hình đã huấn luyện để dự đoán dữ liệu mới. Trọng số được giữ cố định và dropout được tắt.

### Slide 54 — Các chỉ số đánh giá

Bài báo sử dụng bốn chỉ số chính:

- **Precision:** Trong các mẫu được dự đoán thuộc một lớp, có bao nhiêu mẫu đúng.
- **Recall:** Trong các mẫu thực sự thuộc một lớp, mô hình nhận diện được bao nhiêu mẫu.
- **F1-score:** Trung bình điều hòa của Precision và Recall, giúp đánh giá cân bằng giữa nhận diện đúng và hạn chế bỏ sót.
- **Accuracy:** Tỷ lệ tổng số mẫu được dự đoán chính xác.

Mô hình được so sánh với 9 phương pháp thuộc ba nhóm: CNN, CNN-LSTM và Transformer.

## 2. Kết quả chính trên sáu bộ dữ liệu (Slide 55)

Kết quả cho thấy MLConvTrans đạt Accuracy lần lượt là:

- UCI-HAR: 98.26%.
- MotionSense: 98.87%.
- HAPT: 93.15%.
- KU-HAR: 96.82%.
- SHL2018: 81.34%.
- PAMAP2: 97.21%.

Đồng thời, mô hình đạt F1-score cao nhất trong cả sáu bộ dữ liệu khi so sánh với 9 phương pháp còn lại.

Điều này cho thấy sự kết hợp giữa CNN và Transformer giúp mô hình vừa trích xuất được đặc trưng cảm biến, vừa học được mối quan hệ giữa các thời điểm trong chuỗi tín hiệu.

## 3. Kiểm định chéo 5-fold (Slide 56)

Nhóm tác giả tiếp tục sử dụng kiểm định chéo 5-fold để đánh giá khả năng tổng quát hóa.

Dữ liệu được chia thành 5 phần, giữ nguyên tỷ lệ các lớp hoạt động. Mỗi lần sử dụng 4 phần để huấn luyện và 1 phần để kiểm tra, thực hiện tổng cộng 5 lần.

Kết quả cho thấy Accuracy vượt 95% trên UCI-HAR, MotionSense, KU-HAR và PAMAP2; vượt 90% trên HAPT và vượt 80% trên SHL2018.

Như vậy, mô hình duy trì kết quả tốt khi thay đổi tập dữ liệu kiểm tra.

## 4. Phân tích ma trận nhầm lẫn (Slide 57–59)

Ma trận nhầm lẫn giúp xác định những hoạt động mà mô hình dễ phân loại sai.

- **UCI-HAR và MotionSense:** Chủ yếu nhầm giữa đứng và ngồi vì hai hoạt động có tín hiệu cảm biến tương đối giống nhau.
- **HAPT:** Khó phân biệt các hoạt động chuyển tư thế như đứng sang ngồi hoặc ngồi sang nằm, do tín hiệu tương tự và số lượng mẫu ít.
- **PAMAP2:** Kết quả tốt hơn nhờ số lượng dữ liệu lớn và sử dụng ba thiết bị IMU.
- **SHL2018:** Khó phân biệt ô tô, xe buýt, tàu hỏa và tàu điện ngầm vì người dùng ít chuyển động, tín hiệu chủ yếu phản ánh rung động của phương tiện.

Như vậy, độ khó phân loại phụ thuộc không chỉ vào kiến trúc mô hình mà còn vào đặc điểm và chất lượng dữ liệu.

## 5. Ablation Study — Đánh giá các tham số và thành phần mô hình (Slide 60–64)

### Slide 60 — Vai trò của CNN và Transformer

Nhóm tác giả thử nghiệm ba phiên bản: chỉ sử dụng MLConvNet, chỉ sử dụng TransEncoder và mô hình kết hợp MLConvTrans.

Kết quả cho thấy mô hình kết hợp luôn đạt Accuracy cao nhất trên cả sáu bộ dữ liệu.

Điều này chứng minh CNN và Transformer có vai trò bổ trợ: CNN trích xuất đặc trưng cục bộ và kết hợp thông tin cảm biến, còn Transformer học mối quan hệ dài hạn giữa các thời điểm.

### Slide 61 — Kích thước Kernel

Kernel size là kích thước cửa sổ bộ lọc tích chập, quyết định phạm vi dữ liệu mà mỗi phép tích chập quan sát.

Nhóm tác giả thử nghiệm ba cấu hình:

- **K-Sizes 1:** Kernel = 3 ở cả Conv Embedding và RAB.
- **K-Sizes 2:** Kernel = 3 ở Conv Embedding và Kernel = 5 ở RAB.
- **K-Sizes 3:** Kernel = 5 ở cả hai khối.

Kết quả cho thấy K-Sizes 2 tốt nhất trên cả sáu bộ dữ liệu.

Lý do là ở mức đầu, kernel 3 giúp trích xuất đặc trưng cục bộ của từng cảm biến. Ở mức sau, kernel 5 mở rộng vùng quan sát, giúp kết hợp thông tin và học đặc trưng tổng quát hơn.

Vì vậy, nhóm tác giả lựa chọn Kernel 3 cho Conv Embedding và Kernel 5 cho RAB.

### Slide 62 — Số lượng Attention Head

Attention Head là số nhánh chú ý hoạt động song song trong cơ chế Multi-Head Self-Attention.

Mỗi head có thể học những mối quan hệ khác nhau giữa các vị trí trong chuỗi dữ liệu. Sau đó, kết quả từ các head được ghép lại để tạo biểu diễn chung.

Nhóm tác giả thử nghiệm 2, 4 và 8 head.

Kết quả cho thấy:
- Tăng từ 2 lên 4 head giúp Accuracy cải thiện rất mạnh.
- Tăng từ 4 lên 8 head chỉ cải thiện khoảng 0.09–0.70 điểm phần trăm.
- Số tham số tăng từ 1.576.924 lên 1.985.848, tức tăng hơn 26%.

Do đó, nhóm tác giả chọn 4 head vì đạt sự cân bằng tốt giữa độ chính xác và chi phí tính toán.

### Slide 63 — Bổ sung cảm biến từ kế

Nhóm tác giả thử nghiệm ba tổ hợp:
- Gia tốc kế + con quay hồi chuyển.
- Gia tốc kế + từ kế.
- Gia tốc kế + con quay hồi chuyển + từ kế.

Kết quả cho thấy sử dụng cả ba cảm biến cho F1-score cao nhất, nhưng chỉ cải thiện 0.12 điểm trên MotionSense và 1.18 điểm trên PAMAP2 so với hai cảm biến ban đầu.

Vì mức cải thiện không lớn, nhóm tác giả lựa chọn gia tốc kế và con quay hồi chuyển để giảm chi phí và độ phức tạp khi triển khai.

### Slide 64 — Hiệu quả tính toán

Ba tham số được sử dụng để đánh giá chi phí tính toán:

- **Parameters:** Tổng số tham số có thể học của mô hình, chủ yếu là các trọng số và hệ số được cập nhật trong quá trình huấn luyện. Số lượng càng lớn thường đòi hỏi nhiều bộ nhớ hơn.
- **FLOPs:** Số phép toán dấu phẩy động cần thực hiện. Chỉ số này phản ánh khối lượng tính toán của mô hình.
- **Inference Time:** Thời gian mô hình cần để đưa ra dự đoán. Thời gian càng thấp thì tốc độ suy luận càng nhanh.

Kết quả trên UCI-HAR cho thấy MLConvTrans có:
- 1.576.924 parameters.
- 16.348.952 FLOPs.
- 3.52 ms inference time.
- 98.26% Accuracy.

Cả ba chỉ số về chi phí tính toán đều thấp nhất trong nhóm Transformer được so sánh, trong khi Accuracy lại cao nhất.

Lưu ý: Thời gian 3.52 ms được đo trên GPU Tesla V100, chưa phải thời gian thực tế trên smartwatch.

## 6. Hạn chế và hướng phát triển (Slide 65)

Bài báo còn một số hạn chế:

Thứ nhất, chưa làm rõ hoàn toàn cách chia dữ liệu theo người tham gia, nên cần kiểm tra nguy cơ rò rỉ dữ liệu giữa tập huấn luyện và kiểm tra.

Thứ hai, một số thông số cấu trúc mạng chưa được mô tả đầy đủ, gây khó khăn khi tái lập mô hình.

Thứ ba, công thức hàm mất mát được trình bày chưa thực sự khớp với bài toán phân loại nhiều lớp.

Cuối cùng, tốc độ suy luận mới được đo trên GPU, cần kiểm tra thêm trên thiết bị đeo thực tế.

## 7. Kết luận (Slide 66)

MLConvTrans kết hợp hai thành phần chính:

- **MLConvNet:** Trích xuất đặc trưng cục bộ và dung hợp thông tin từ nhiều cảm biến.
- **TransEncoder:** Học các mối quan hệ dài hạn trong chuỗi tín hiệu.

Thực nghiệm trên sáu bộ dữ liệu cho thấy mô hình đạt độ chính xác cao và có chi phí tính toán thấp hơn các phương pháp Transformer được so sánh.

Hướng phát triển tiếp theo là tiếp tục giảm số tham số và FLOPs để triển khai mô hình trực tiếp trên các thiết bị đeo thông minh.

Tóm lại, điểm nổi bật của MLConvTrans là kết hợp khả năng trích xuất đặc trưng của CNN với khả năng học quan hệ dài hạn của Transformer, qua đó nâng cao hiệu quả nhận diện hoạt động con người.
