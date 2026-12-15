# Đề Cương Ôn Thi & Hướng Dẫn Làm Đồ Án – Học Máy Cơ Bản

Dựa trên yêu cầu bài thi cuối kỳ (ảnh BTL\_Thi) và nội dung 6 file slide bài giảng (L1–L6)

## 1. Phân tích yêu cầu đề thi

Từ ảnh đề bài, có 4 yêu cầu chính:

- Huấn luyện một mô hình giải quyết bài toán **phân lớp (classification)** hoặc **hồi quy (regression)**.
- Sử dụng **ít nhất 2 thuật toán** đã học trong học phần Học máy cơ bản (có thể dùng thêm thuật toán khác nếu muốn).
- Tiêu chí chấm điểm tập trung vào **đóng góp trong việc phân tích, xử lý đặc trưng (feature engineering), xử lý dữ liệu và phát triển mô hình** — nghĩa là độ chính xác không phải tiêu chí duy nhất, cách bạn xử lý dữ liệu và giải thích được quá trình mới là điểm cộng lớn.
- Mỗi nhóm chuẩn bị 1 máy có code backend của mô hình, **không được dùng comment trong code** (nên đặt tên hàm/biến rõ ràng thay cho comment).
- Hình thức thi là **vấn đáp dựa trên mô hình đã xây dựng** — bạn cần hiểu rõ từng bước mình đã làm, không chỉ chạy được code.

Với người chưa có nền tảng, nên chọn bài toán **phân lớp nhị phân (binary classification)** vì đơn giản nhất để giải thích và có đủ thuật toán trong slide để áp dụng.

## 2. Đề tài đề xuất: Dự đoán khả năng sống sót hành khách tàu Titanic

Đây là bài toán phân lớp nhị phân: dự đoán một hành khách có sống sót (Survived = 1) hay không (Survived = 0) dựa trên các thông tin cá nhân và vé tàu.

**Vì sao chọn đề tài này:**

- Bài toán cực kỳ phổ biến, dễ tìm tài liệu tham khảo bằng tiếng Việt lẫn tiếng Anh.
- Dataset **mở, miễn phí, không cần tài khoản trả phí**, kích thước vừa phải để chạy nhanh trên máy cá nhân.
- Đặc biệt: chính slide **L2 (Feature Engineering)** đã dùng ví dụ gần như y hệt dữ liệu Titanic — trích từ slide: "Name: Mr John May => tạo feature mới: Title (Mr, Miss,…)" và "Gộp các giá trị hiếm của Title (Rev, Dr, Capital…) thành nhóm Others". Nếu bạn dùng Titanic, bạn có thể áp dụng gần như nguyên văn ví dụ thầy đã giảng để trả lời vấn đáp phần feature engineering, đây là lợi thế rất lớn.
- Dữ liệu có đủ cả đặc trưng dạng **categorical** (Sex, Embarked, Pclass) và **numerical** (Age, Fare, SibSp, Parch) để thực hành đúng phần lý thuyết Feature Engineering trong L2.

**Nguồn dataset (mở, nhiều):**

- Kaggle Titanic Competition: kaggle.com/c/titanic (train.csv \~891 dòng, test.csv \~418 dòng, miễn phí, chỉ cần tài khoản Kaggle để tải).
- Bản mirror công khai không cần đăng nhập: GitHub repo "datasciencedojo/datasets" (file titanic.csv).

**Nếu muốn dataset lớn hơn (nhiều dòng hơn):** có thể đổi sang **Adult Census Income** (UCI Machine Learning Repository, \~48,842 dòng, bài toán phân lớp thu nhập >50K hay <=50K/năm) — dataset này có rất nhiều đặc trưng categorical, rất hợp để minh hoạ Naive Bayes, nhưng phần feature engineering sẽ không trùng khớp với ví dụ trong slide như Titanic.

## 3. Mô tả dữ liệu Titanic

- Các cột đầu vào: PassengerId, Pclass (hạng vé), Name, Sex, Age, SibSp (số anh chị em/vợ chồng đi cùng), Parch (số cha mẹ/con cái đi cùng), Ticket, Fare (giá vé), Cabin, Embarked (cảng lên tàu).
- Nhãn cần dự đoán: Survived (0 = không sống sót, 1 = sống sót).
- Các vấn đề cần xử lý: cột Age và Cabin bị thiếu giá trị (missing value) khá nhiều; cột Name chứa thông tin ẩn (danh xưng/Title); Sex và Embarked là dạng chữ cần encode thành số; Age và Fare nên được chuẩn hoá.

## 4. Lộ trình thực hiện (quy trình xây dựng mô hình ML – theo L1)

1. **Thu thập và khám phá dữ liệu (EDA):** xem phân bố Survived, kiểm tra missing value, thống kê mô tả cho từng cột.
2. **Tiền xử lý & Feature Engineering (theo L2):**

- Xử lý missing value cho Age (điền trung vị theo nhóm Title/Pclass) và Embarked (điền giá trị phổ biến nhất).
- Trích xuất feature mới **Title** từ cột Name (Mr, Mrs, Miss, Master…), gộp các title hiếm (Rev, Dr, Col…) thành nhóm "Others" — đúng như ví dụ trong slide L2.
- Encode các cột categorical: Sex, Embarked, Title thành dạng số (Label Encoding hoặc One-Hot Encoding).
- Tạo thêm feature FamilySize = SibSp + Parch + 1 (tuỳ chọn, giúp mô hình tốt hơn).
- Chuẩn hoá (scale) Age và Fare nếu dùng SVM hoặc Neural Network.

3. **Chia tập dữ liệu** bằng phương pháp Hold-out (2/3 train, 1/3 test) hoặc k-fold Cross Validation (k=5 hoặc 10) — lý thuyết nằm trong L2.
4. **Huấn luyện ít nhất 2 thuật toán** (xem mục 5 bên dưới).
5. **Đánh giá mô hình** bằng Accuracy, Precision, Recall, F1-score và Confusion Matrix — công thức trong L2.
6. **So sánh kết quả giữa các thuật toán**, phân tích xem mô hình có bị overfitting/underfitting không (lý thuyết L2, L3).
7. **Viết báo cáo ngắn gọn** mô tả từng bước và chuẩn bị trả lời vấn đáp.

## 5. Thuật toán sử dụng & nguồn tài liệu tương ứng

| Thuật toán | File PDF nguồn | Ghi chú |
| --- | --- | --- |
| Decision Tree (ID3, Entropy, Information Gain) | **L3\_Decision Trees.pdf** | Dễ cài đặt (sklearn `DecisionTreeClassifier`), slide có đầy đủ công thức Entropy và Information Gain để giải thích khi vấn đáp |
| Naive Bayes (Bayes Theorem, MAP, MLE) | **L4\_Naive Bayes.pdf** | Rất hợp vì Titanic có nhiều đặc trưng categorical (Sex, Pclass, Embarked, Title) |
| SVM (Linear SVM, Soft Margin, Kernel) | **L5\_SVMs.pdf** | Thuật toán mở rộng (tuỳ chọn), khó hơn vì có Lagrange, margin |
| Neural Network / Perceptron, Gradient Descent, Back-propagation | **L6\_Neural Network.pdf** | Thuật toán mở rộng (tuỳ chọn), có thể dùng `MLPClassifier` của sklearn |
| Phương pháp đánh giá: Hold-out, k-fold, Accuracy, Precision/Recall/F1, Confusion Matrix | **L2\_Problems in ML & Performance Evaluation.pdf** | Bắt buộc dùng để đánh giá mọi mô hình |
| Quy trình ML tổng quát, khái niệm Overfitting, Feature Engineering | **L1\_Overview.pdf** và **L2\_Problems in ML & Performance Evaluation.pdf** | Dùng để trả lời các câu hỏi tổng quan |

**Gợi ý lựa chọn (để đơn giản và tiết kiệm thời gian ôn luyện):** chọn **Decision Tree + Naive Bayes** làm 2 thuật toán chính, vì đây là 2 thuật toán có công thức rõ ràng, dễ giải thích bằng tay trong buổi vấn đáp (Entropy, Information Gain, Bayes Theorem). Nếu còn thời gian, có thể thêm SVM hoặc Neural Network (dùng thư viện sklearn có sẵn) để tăng điểm, nhưng không bắt buộc — tiêu chí chấm nhấn mạnh vào xử lý đặc trưng/dữ liệu hơn là số lượng thuật toán.

## 6. Cấu trúc code backend gợi ý (không dùng comment)

Vì đề bài yêu cầu không dùng comment, hãy đặt tên biến/hàm rõ nghĩa để code tự giải thích:

```
titanic_project/
 data_loader.py        -> hàm load_raw_data(), load_titanic_dataset()
 preprocessing.py       -> hàm extract_title_from_name(), fill_missing_age(), encode_categorical_features()
 feature_engineering.py -> hàm create_family_size_feature(), group_rare_titles()
 model_decision_tree.py -> hàm train_decision_tree_model(), predict_with_decision_tree()
 model_naive_bayes.py   -> hàm train_naive_bayes_model(), predict_with_naive_bayes()
 evaluation.py          -> hàm compute_accuracy_precision_recall_f1(), plot_confusion_matrix()
 main.py                -> điều phối toàn bộ pipeline từ load dữ liệu đến đánh giá
```

Có thể dùng thư viện `pandas` (xử lý dữ liệu), `scikit-learn` (các thuật toán và đánh giá), `matplotlib`/`seaborn` (vẽ biểu đồ nếu cần).

## 7. Chuẩn bị vấn đáp – câu hỏi dự kiến và nơi tìm câu trả lời

| Câu hỏi có thể gặp | Nguồn trả lời |
| --- | --- |
| Bài toán của bạn thuộc Task (T), Experience (E), Performance measure (P) nào theo định nghĩa của Tom Mitchell? | L1\_Overview.pdf |
| Vì sao cần Feature Engineering? Bạn đã xử lý cột Name như thế nào? | L2\_Problems in ML.pdf |
| Entropy là gì? Cách tính Information Gain cho một thuộc tính (ví dụ Sex)? | L3\_Decision Trees.pdf |
| Thuật toán ID3 chọn thuộc tính tốt nhất dựa trên tiêu chí gì? Nhược điểm của ID3 là gì? | L3\_Decision Trees.pdf |
| Naive Bayes giả định gì về các thuộc tính? Công thức Bayes Theorem, MAP là gì? | L4\_Naive Bayes.pdf |
| Vì sao cần dùng Laplace smoothing (m-estimate) trong Naive Bayes? | L4\_Naive Bayes.pdf |
| Bạn chia tập train/test bằng phương pháp nào, vì sao chọn phương pháp đó? | L2\_Problems in ML.pdf |
| Giải thích Confusion Matrix, Precision, Recall, F1-score của mô hình bạn | L2\_Problems in ML.pdf |
| Mô hình của bạn có bị overfitting không? Vì sao? Cách khắc phục? | L2\_Problems in ML.pdf, L3\_Decision Trees.pdf (pruning) |
| (nếu dùng SVM) Margin là gì? Vì sao SVM tối đa hoá margin? Kernel function dùng để làm gì? | L5\_SVMs.pdf |
| (nếu dùng Neural Network) Gradient Descent và Back-propagation hoạt động như thế nào? | L6\_Neural Network.pdf |

**Lưu ý khi vấn đáp:** luôn giải thích được *tại sao* chọn cách xử lý đó, chứ không chỉ *làm gì* — đúng với tiêu chí chấm điểm là "đóng góp trong việc phân tích, xử lý đặc trưng, xử lý dữ liệu".

## 8. Lịch ôn tập rút gọn (gợi ý 5-7 ngày)

- **Ngày 1:** Đọc L1 + L2 để nắm khái niệm cơ bản (Learning Machine, Loss Function, Feature Engineering, Overfitting). Setup môi trường code, tải dataset Titanic, làm EDA sơ bộ.
- **Ngày 2:** Thực hành Feature Engineering (xử lý missing value, trích Title, encode categorical, chia train/test).
- **Ngày 3:** Đọc kỹ L3\_Decision Trees.pdf, cài đặt và huấn luyện Decision Tree, đánh giá kết quả bằng các chỉ số trong L2.
- **Ngày 4:** Đọc kỹ L4\_Naive Bayes.pdf, cài đặt và huấn luyện Naive Bayes, so sánh kết quả với Decision Tree.
- **Ngày 5 (nếu còn thời gian):** Thêm một thuật toán mở rộng (SVM hoặc Neural Network) bằng scikit-learn.
- **Ngày 6:** Viết báo cáo ngắn gọn, tổng hợp bảng so sánh các mô hình (Accuracy, Precision, Recall, F1), chuẩn bị slide hoặc notes để trình bày.
- **Ngày 7:** Ôn lại công thức tay (Entropy, Information Gain, Bayes Theorem, Precision/Recall/F1), chạy lại toàn bộ code một lượt để đảm bảo chạy mượt khi vấn đáp.
