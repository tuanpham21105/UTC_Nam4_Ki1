Bài 1:  Làm sạch bảng metadata cấp episode
Dữ liệu sử dụng: chỉ manifest.csv (không cần đọc JSON replay). 

Các cột: episode_id, create_time, avg_score, min_score, sum_score, agent_count, size_bytes.

Mục tiêu: Rèn kỹ năng làm sạch dữ liệu bảng cơ bản: giá trị thiếu, trùng lặp, sai kiểu dữ lieu, kiểm tra tính nhất quán giữa các cột (cross-field consistency), outlier đơn biến.

Yêu cầu cụ thể:

1. Đọc dữ liệu, in ra schema, kiểu dữ liệu từng cột, và số lượng giá trị thiếu (missing) theo cột.

2. Chuẩn hóa kiểu dữ liệu: chuyển create_time về datetime; đảm bảo avg_score, min_score, sum_score, agent_count, size_bytes đúng kiểu số (phát hiện các dòng bị lỗi định dạng, ví dụ số bị đọc thành chuỗi do ký tự lạ).

3. Phát hiện và xử lý dòng trùng lặp: trùng hoàn toàn và trùng theo episode_id (đến từ việc dataset gộp nhiều ngày crawl). Quyết định giữ bản ghi nào và giải thích lý do.

4. Kiểm tra tính nhất quán giữa các cột — đây là điểm quan trọng nhất của bài này:

    - Về mặt logic, sum_score phải xấp xỉ avg_score × agent_count. Tính độ lệch giữa hai vế, xác định ngưỡng lệch chấp nhận được (do làm tròn), và lập danh sách các dòng vi phạm rõ rệt — đây là dấu hiệu dữ liệu bị lỗi ghi log chứ không phải outlier thống kê thông thường.
    
     - Về mặt logic, min_score phải nhỏ hơn hoặc bằng avg_score. Tìm các dòng vi phạm và đề xuất cách xử lý (loại bỏ hay gắn cờ để kiểm tra thêm).
     - Nếu agent_count = 1, kiểm tra xem avg_score, min_score, sum_score có bằng nhau không (về lý thuyết phải bằng nhau) — đây cũng là một sanity check tương tự.   

5. Xử lý agent_count: liệt kê các giá trị duy nhất và tần suất xuất hiện; xác định đâu là giá trị hợp lệ (ví dụ ván 2 người là chuẩn), đâu là giá trị hiếm/bất thường cần xem xét riêng (giá trị bằng 0, âm, hoặc quá lớn so với phần còn lại).
    
6. Với cột size_bytes: phát hiện các giá trị bất thường nhỏ (nghi ngờ file JSON bị cắt cụt/lỗi tải) bằng ít nhất 2 phương pháp khác nhau (ví dụ IQR và phân vị/percentile thấp), so sánh kết quả hai phương pháp.
    
7. Với cột avg_score: phát hiện outlier bằng ít nhất 2 phương pháp khác nhau (ví dụ IQR và z-score), so sánh kết quả, và đề xuất cách xử lý (loại, giữ nguyên có gắn cờ, hay winsorize). Giải thích rõ vì sao không nên tự động xóa outlier điểm cao — vì dataset này vốn được chọn lọc theo rating cao, "điểm cao bất thường" có thể là tín hiệu thật chứ không phải lỗi.
    
8. Xuất ra file manifest_clean.csv kèm một đoạn mô tả ngắn (README) liệt kê từng bước làm sạch đã áp dụng, số dòng bị ảnh hưởng ở mỗi bước, và lý do quyết định.
    
Sản phẩm nộp: notebook + file dữ liệu đã làm sạch + README ngắn.
     