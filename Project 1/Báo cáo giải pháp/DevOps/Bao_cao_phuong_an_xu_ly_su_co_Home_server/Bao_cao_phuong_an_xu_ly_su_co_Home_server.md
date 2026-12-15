# So sánh phương án dự phòng khi server chính (home server) gặp sự cố

**Trạng thái:** Draft để review | **Người thực hiện:** DevOps | **Ngày:** 30/09/2026

---

## 1. Bối cảnh & vấn đề

Hiện toàn bộ hệ thống chạy trên **1 home server** (Docker + PostgreSQL). Đây là single point of failure (SPOF), rủi ro đến từ:

- Mất điện, mất mạng ISP, đổi IP / CGNAT
- Hỏng phần cứng (ổ đĩa, PSU, mainboard)
- Sự cố vật lý (nước, nhiệt, trộm) hoặc lỗi cấu hình/vận hành

**Mục tiêu:** có phương án để dịch vụ khôi phục được khi home server không còn hoạt động, với chi phí và độ phức tạp phù hợp đội 2 DevOps.

### Giả định (cần xác nhận, sửa lại nếu khác)

| Hạng mục | Giả định hiện tại |
|---|---|
| Triển khai | Docker / Docker Compose trên 1 máy, chưa có orchestration |
| Database | 1 instance PostgreSQL trong container, dữ liệu ở Docker volume |
| Kích thước DB | Vài GB đến vài chục GB (chưa phải TB) |
| Mạng | IP nhà dân, có thể sau NAT/CGNAT |
| Backup hiện tại | Chưa có backup ngoài máy (hoặc chỉ backup cùng máy) |
| SLA | Chưa cam kết chặt; chấp nhận downtime vài chục phút đến vài giờ khi có sự cố |

### Chỉ số dùng để so sánh

- **RPO** (Recovery Point Objective): tối đa mất bao nhiêu dữ liệu.
- **RTO** (Recovery Time Objective): mất bao lâu để hệ thống chạy lại.

---

## 2. Các phương án

### Phương án A: Backup offsite + restore script (cold standby)

**Cách làm**
- Dùng **pgBackRest** hoặc **WAL-G**: full backup định kỳ (hằng ngày) + **liên tục đẩy WAL** lên object storage bên ngoài (Backblaze B2, Cloudflare R2, S3...). Kết nối chỉ cần **outbound**, nên chạy tốt sau NAT/CGNAT.
- Phương án tối giản hơn: `pg_dump` hằng đêm lên object storage (RPO = 24h, không khuyến nghị làm giải pháp chính).
- Backup thêm: `docker-compose.yml`, file `.env` (đã mã hóa), config, volume ứng dụng (file upload...). Toàn bộ hạ tầng dưới dạng code trong Git.
- Viết **restore script** + runbook: dựng VPS mới, cài Docker, kéo compose, restore DB từ backup, đổi DNS.
- **Bắt buộc** test restore định kỳ (mỗi tháng/quý), nếu không backup chỉ là giả định.

**Ưu điểm**
- Rẻ nhất, đơn giản nhất, làm được ngay.
- Bảo vệ cả trường hợp lỗi logic/xóa nhầm dữ liệu (point-in-time recovery, PITR), điều mà replica không làm được.
- Không phụ thuộc kết nối liên tục giữa nhà và cloud.

**Nhược điểm**
- RTO dài (khoảng 1-4 giờ), phần lớn là dựng máy và restore.
- Phải có người thao tác khi sự cố.

**Chỉ số:** RPO ≈ vài phút (có WAL archiving) hoặc 24h (chỉ pg_dump) | RTO ≈ 1-4 giờ

---

### Phương án B: Warm standby (replica) trên cloud VPS + promote thủ công

**Cách làm**
- Thuê 1 VPS nhỏ ở cloud, chạy PostgreSQL ở chế độ **hot/warm standby**.
- Đồng bộ dữ liệu bằng 1 trong 2 cách:
  1. **Streaming replication** qua tunnel **WireGuard/Tailscale** (standby kết nối tới home server; cần tunnel vì home server nằm sau NAT).
  2. **Log shipping từ WAL archive** (kết hợp phương án A): standby liên tục replay WAL từ object storage. Ít phụ thuộc mạng hơn, RPO cao hơn một chút.
- Khi home server sập: chạy `pg_ctl promote` (hoặc `pg_promote()`) trên standby, bật app container, **đổi DNS** (TTL thấp, ví dụ 60s) hoặc dùng Cloudflare Tunnel.
- Có thể dùng standby làm **read-replica** để chạy report/analytics (tận dụng tài nguyên).

**Ưu điểm**
- RTO ngắn (10-30 phút), RPO gần bằng 0 (giây) với streaming.
- Standby luôn "nóng", ít rủi ro "restore không chạy" vì được replay liên tục.
- Đủ đơn giản, không cần công cụ phức tạp.

**Nhược điểm**
- Tốn thêm 1 VPS chạy 24/7.
- Replica **không cứu được** lỗi logic (DROP TABLE, xóa nhầm sẽ bị replicate ngay), nên vẫn cần backup/PITR của phương án A.
- Failover vẫn thủ công, cần có người trực và runbook rõ ràng.
- Cần quản lý tunnel, replication slot (slot bị tồn đọng có thể làm đầy đĩa primary), giám sát replication lag.
- Sau failover, muốn quay lại home server phải re-sync (pg_rewind / base backup lại).

**Chỉ số:** RPO ≈ giây đến vài chục giây | RTO ≈ 10-30 phút

---

### Phương án C: Multi-instance + failover tự động (Patroni/etcd hoặc managed DB)

**Cách làm**
- **C1, tự dựng HA:** Patroni + etcd + HAProxy/VIP, tối thiểu 3 node (2 PG + 1 etcd witness) ở các vị trí khác nhau.
- **C2, dùng managed DB:** chuyển DB sang dịch vụ managed (AWS RDS Multi-AZ, Neon, Supabase, DigitalOcean/Aiven...), app chạy nhiều instance (cloud + home) sau load balancer.

**Ưu điểm**
- RTO gần như tự động (giây đến vài phút), RPO ≈ 0.
- C2 giảm hẳn công việc vận hành DB (backup, patch, failover do nhà cung cấp lo).

**Nhược điểm**
- C1: phức tạp cao (split-brain, fencing, etcd quorum, network giữa nhà và cloud không ổn định), **quá tải cho đội 2 người** nếu chưa có kinh nghiệm Patroni. Home server làm 1 node trong cluster HA khiến cluster kém ổn định vì mạng nhà.
- C2: chi phí cao và cần migrate; có thể phụ thuộc nhà cung cấp (vendor lock-in), độ trễ nếu app vẫn ở nhà.
- Cả hai đều vượt nhu cầu nếu chưa có SLA nghiêm ngặt.

**Chỉ số:** RPO ≈ 0 | RTO ≈ giây đến vài phút

---

## 3. Bảng so sánh tổng hợp

Chi phí là **ước tính tham khảo** ở mức giá phổ biến (USD/tháng), cần kiểm tra lại bảng giá nhà cung cấp trước khi chốt.

| Tiêu chí | A. Backup offsite + restore | B. Warm standby cloud | C1. Patroni HA | C2. Managed DB |
|---|---|---|---|---|
| RPO | Vài phút (WAL) / 24h (dump) | Giây | ≈ 0 | ≈ 0 |
| RTO | 1-4 giờ | 10-30 phút | Giây-phút (tự động) | Giây-phút |
| Chi phí hạ tầng / tháng | **~$1-10** (object storage) | **~$10-30** (VPS 2vCPU/4GB + storage) | ~$40-100+ (2-3 VPS) | ~$25-150+ tùy gói |
| Công triển khai ban đầu (2 DevOps) | **~2-4 ngày-người** | **~4-7 ngày-người** (gồm A) | ~15-25 ngày-người | ~7-15 ngày-người (migrate + test) |
| Công vận hành hằng tháng | Thấp (~0.5 ngày, test restore) | Trung bình (~1-2 ngày, giám sát lag/slot) | Cao (~3-5 ngày) | Thấp |
| Độ phức tạp | Thấp | Trung bình | **Cao** | Trung bình |
| Bảo vệ khỏi lỗi logic/xóa nhầm | **Có** (PITR) | Không | Không | Tùy gói (có PITR) |
| Chạy tốt sau NAT/CGNAT | Có | Cần tunnel hoặc dùng WAL archive | Khó | Cần app kết nối ra cloud |
| Phù hợp đội 2 DevOps | **Rất phù hợp** | **Phù hợp** | Không khuyến nghị | Phù hợp nếu ngân sách cho phép |

> Gợi ý điền thêm: chi phí điện/ISP hiện tại của home server để so sánh với chi phí chuyển hẳn lên VPS.

---

## 4. Khuyến nghị cuối cùng

**Chọn lộ trình 2 giai đoạn: A trước, rồi B. Chưa triển khai C.**

### Giai đoạn 1 (tuần 1): Phương án A, bắt buộc, làm ngay
1. Cài **pgBackRest hoặc WAL-G**: full backup hằng ngày + WAL archiving liên tục lên object storage ngoài nhà (nên chọn nhà cung cấp khác nhà cung cấp VPS).
2. Đưa toàn bộ compose/config vào Git; secrets lưu bằng công cụ mã hóa (sops/age hoặc password manager).
3. Viết **restore script + runbook**, thực hành khôi phục lên 1 VPS thử. Đo RTO thực tế.
4. Đặt **cảnh báo** khi backup thất bại/quá hạn; lịch test restore hằng tháng.

### Giai đoạn 2 (tuần 2-3): Phương án B
1. Dựng 1 VPS nhỏ làm **warm standby** (ưu tiên log shipping từ WAL archive của giai đoạn 1; nếu cần RPO thấp hơn thì thêm streaming qua WireGuard/Tailscale).
2. Giám sát replication lag, dung lượng đĩa/replication slot.
3. Viết **runbook failover** (promote → bật app → đổi DNS), hạ TTL DNS xuống ~60s, diễn tập ít nhất 1 lần.

### Lý do
- **Lấp SPOF nhanh, chi phí thấp:** A chỉ tốn vài USD/tháng nhưng đã biến "mất sạch dữ liệu" thành "mất vài phút dữ liệu"; B thêm ~$10-30/tháng để RTO còn dưới 30 phút.
- **Vừa sức đội 2 DevOps:** cả A và B dùng công cụ chuẩn của PostgreSQL, không cần thêm hệ thống mới; C1 (Patroni) đòi hỏi công vận hành cao và dễ gây lỗi hơn chính sự cố nó phòng ngừa.
- **Phù hợp thực tế home server:** mạng nhà không ổn định làm HA tự động dễ failover nhầm/split-brain. Failover thủ công có runbook an toàn hơn.
- **Bổ trợ nhau:** A chống lỗi logic và mất dữ liệu; B chống sập máy nhanh. Không phương án nào thay thế được cái còn lại.
- **Đường nâng cấp rõ ràng:** khi có SLA nghiêm ngặt hoặc ngân sách, chuyển sang C2 (managed DB) dễ hơn vì đã có backup và quy trình restore.

### Khi nào nên xem xét lại (chuyển sang C)
- Có cam kết SLA với khách hàng yêu cầu RTO < 5 phút.
- Doanh thu/thiệt hại mỗi giờ downtime vượt xa chi phí HA.
- Đội có thêm nhân lực hoặc kinh nghiệm vận hành Patroni.
- Cân nhắc **chuyển hẳn production lên cloud** và giữ home server làm môi trường dev/staging, vì đây là cách giải quyết gốc rễ vấn đề "home server không bền".

---

## 5. Rủi ro & lưu ý

- **Backup không test = không có backup.** Lên lịch drill restore.
- Mã hóa backup (client-side) và bảo vệ khóa; lưu khóa giải mã ở nơi khác với backup.
- Ngoài DB: nhớ backup **volume file người dùng, cấu hình, secrets, chứng chỉ, DNS records**.
- Giám sát sức khỏe **từ bên ngoài** (uptime check ngoài nhà) để biết home server sập mà không phải chờ người dùng báo.
- Nếu app có state ngoài PostgreSQL (Redis, queue, file), cần bổ sung vào kế hoạch.

## 6. Việc cần làm tiếp / câu hỏi mở

- [ ] Xác nhận giả định ở mục 1 (dung lượng DB, tốc độ ghi, có IP tĩnh/CGNAT không).
- [ ] Chốt RPO/RTO mục tiêu cùng stakeholder.
- [ ] Chọn nhà cung cấp object storage và VPS (ưu tiên vùng gần người dùng).
- [ ] Chốt ngân sách hằng tháng.
- [ ] Phân công: 1 người phụ trách backup/restore, 1 người phụ trách standby/DNS.
