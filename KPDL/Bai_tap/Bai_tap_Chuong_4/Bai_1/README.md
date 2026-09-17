
# README — Quá trình làm sạch manifest.csv

**Tổng số dòng ban đầu:** 667

**Tổng số dòng sau làm sạch:** 667

---

## Bước 1 — Đọc dữ liệu
- Đọc toàn bộ file dưới dạng chuỗi (dtype=str) để phát hiện lỗi định dạng.
- In schema, kiểu dữ liệu, số lượng giá trị thiếu theo cột.

## Bước 2 — Chuẩn hóa kiểu dữ liệu
- `create_time` → datetime (errors='coerce').
- Các cột số → to_numeric (errors='coerce').
- Phát hiện lỗi định dạng: {'avg_score': 0, 'min_score': 0, 'sum_score': 0, 'agent_count': 0, 'size_bytes': 0}.
  - Các ký tự lạ (#, 'bytes', chữ) khiến ô không parse được → chuyển thành NaN.

## Bước 3 — Xử lý trùng lặp
- Dòng trùng hoàn toàn: 0 dòng → XÓA.
- Trùng theo episode_id: 0 dòng → GIỮ bản create_time mới nhất.
  - Lý do: dữ liệu crawl nhiều đợt, bản mới nhất phản ánh cập nhật gần nhất.

## Bước 4 — Nhất quán giữa các cột
- **sum_score ≈ avg_score × agent_count**: ngưỡng sai số 0.5 × agent_count.
  - 0 dòng vi phạm → gắn cờ `flag_sum_inconsistent`.
- **min_score ≤ avg_score**: 0 dòng vi phạm → gắn cờ `flag_min_gt_avg`.
- **agent_count = 1 → avg = min = sum**: 0 dòng vi phạm → gắn cờ `flag_single_agent_inconsistent`.
- Tất cả vi phạm được GẮN CỜ (không xóa) để phân tích thêm.

## Bước 5 — agent_count
- Giá trị hợp lệ: 2-10.
- Giá trị bất thường (≤ 0 hoặc > 10): 0 dòng → gắn cờ `flag_agent_invalid`.

## Bước 6 — size_bytes
- Phương pháp IQR: ngưỡng dưới Q1 − 1.5×IQR.
- Phương pháp Percentile P5: dưới phân vị thứ 5.
- 92 dòng bất thường (file nhỏ, nghi bị cắt cụt) → gắn cờ `flag_size_small`.

## Bước 7 — avg_score
- Phương pháp IQR & Z-score (|z| > 3).
- Outlier thấp (0 dòng): gắn cờ `flag_avg_low_outlier`. Điểm âm → nên xóa sau khi xác nhận.
- Outlier cao (31 dòng): gắn cờ `flag_avg_high_outlier`. KHÔNG xóa.
  - Lý do: dataset được chọn lọc theo rating cao → điểm cao bất thường là tín hiệu thật.

---
**File đầu ra:** `manifest_clean.csv` — 667 dòng, bổ sung 7 cột flag.
