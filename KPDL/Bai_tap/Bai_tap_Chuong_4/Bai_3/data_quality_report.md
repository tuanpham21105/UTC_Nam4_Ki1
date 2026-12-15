# Báo Cáo Chất Lượng Dữ Liệu — Kaggriculture Episodes
_Sinh lúc: 2026-09-26 09:19:54_

## 1. Thống kê Trước/Sau Làm Sạch
| Chỉ số | Trước | Sau |
|--------|-------|-----|
| Số episode | 667 | 667 |
| Số turn (valid) | N/A | 960,480 |
| Số episode bị loại | — | 0 |

### Tỉ lệ thiếu theo trường (sau làm sạch)
| Trường | % Thiếu |
|--------|---------|
| module_version | 100.00% |

## 2. De-duplication Qua Thời Gian
- Chiến lược: `last`
- Số episode có nhiều bản crawl: 0
- Số dòng loại bỏ: 0

## 3. Số Bản Ghi Bị Gắn Cờ Theo Lý Do
_Không có bản ghi bị gắn cờ._

## 4. Cột Bổ Sung & Traceability
| Cột | Ý nghĩa |
|-----|---------|
| `rule_flagged` | True nếu vi phạm ít nhất một rule |
| `rule_flags` | Danh sách lý do (pipe-separated) |
| `stat_flagged` | True nếu là outlier thống kê |
| `stat_flags` | Loại outlier (zscore/iqr + tên cột) |
| `first_seen_date` | Ngày crawl sớm nhất của episode |
| `last_seen_date` | Ngày crawl gần nhất |
| `normalized_avg_score` | avg_score / startingMoney |
| `config_group` | Nhóm cấu hình game |