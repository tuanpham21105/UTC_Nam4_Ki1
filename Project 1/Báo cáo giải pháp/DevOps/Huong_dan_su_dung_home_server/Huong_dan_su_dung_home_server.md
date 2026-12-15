# Home Server — Tài liệu hệ thống

> Tài liệu này giúp bạn hiểu cách hệ thống hoạt động và biết cách thực hiện các thao tác thường ngày: kết nối vào server, xem trạng thái dịch vụ, xử lý sự cố cơ bản.

---

## Mục lục

1. [Tổng quan hệ thống](#1-tổng-quan-hệ-thống)
2. [Kết nối vào server qua Tailscale](#2-kết-nối-vào-server-qua-tailscale)
3. [Làm quen với môi trường server](#3-làm-quen-với-môi-trường-server)
4. [Hai môi trường: Production và Dev](#4-hai-môi-trường-production-và-dev)
5. [Quản lý dịch vụ](#5-quản-lý-dịch-vụ)
6. [Public endpoint qua Cloudflare](#6-public-endpoint-qua-cloudflare)
7. [Thao tác thường ngày](#7-thao-tác-thường-ngày)
8. [Khi có sự cố](#8-khi-có-sự-cố)

---

## 1. Tổng quan hệ thống

Server chạy **Ubuntu Linux** (chỉ CLI, không có giao diện đồ hoạ). Mọi tương tác với server đều qua terminal.

### Cách các thành phần phối hợp

```
[Bạn]  ──Tailscale VPN──►  [Home Server]  ──Docker──►  [Backend + Cloudflared]
                                                               │
                                                               └──►  [Cloudflare]  ──►  [Internet]
```

**Tailscale** là lớp truy cập quản trị. Mọi kết nối SSH vào server đều đi qua đây — không cần biết IP thật của server, không cần mở port trên router.

**Docker** là môi trường chạy dịch vụ. Cả backend lẫn Cloudflare Tunnel (`cloudflared`) đều chạy trong container, được định nghĩa và khởi động cùng nhau qua `docker-compose.prod.yml`.

**Cloudflare Tunnel** là lớp public. Container `tunnel` (image `cloudflare/cloudflared`) kết nối ra Cloudflare và chuyển tiếp traffic vào backend — không cần mở port, firewall server giữ nguyên mặc định.

### Services trong `docker-compose.prod.yml`

Cả hai môi trường (production và dev) đều dùng **cùng một file** `docker-compose.prod.yml`, chỉ khác nhau ở file `.env` đi kèm và ở tên container.

| Service trong compose | Image | Container name (prod) | Container name (dev) |
|---|---|---|---|
| `backend` | `${BACKEND_IMAGE:-ghcr.io/hotung9108/englishhub/backend:latest}` | `englishhub-backend-prod` | `englishhub-backend-dev` |
| `tunnel` | `cloudflare/cloudflared:latest` | `englishhub-tunnel-prod` | `englishhub-tunnel-dev` |

Ghi chú:
- `tunnel` nằm trong `profile: cloudflare` → phải thêm cờ `--profile cloudflare` khi `up`, nếu không compose sẽ bỏ qua nó.
- Cả hai service cùng nối vào bridge network tên `englishhub_network`, nên `tunnel` gọi backend bằng tên service `http://backend:8080`.
- `tunnel` có `depends_on: backend` với điều kiện `service_healthy` — tunnel chỉ chạy sau khi backend healthy.
- Backend có healthcheck gọi `http://localhost:8080/actuator/health` (interval 15s, timeout 5s, retries 5, start period 20s).

### Thông tin cơ bản

| Thông tin | Giá trị |
|---|---|
| OS | Ubuntu Server 22.04 LTS |
| Tailscale hostname | `<tên-server>` |
| Tailscale IP | `100.x.x.x` |
| SSH user | `pmtuan` |
| Thư mục production | `/home/pmtuan/englishhub/` |
| Thư mục dev | `/home/pmtuan/englishhub-dev/` |

---

## 2. Kết nối vào server qua Tailscale

### Điều kiện

Máy tính của bạn phải đã cài Tailscale và đăng nhập cùng tài khoản (hoặc được thêm vào cùng tailnet). Nếu chưa, tải tại [tailscale.com/download](https://tailscale.com/download) và đăng nhập.

Sau khi vào cùng mạng Tailscale, bạn và server "thấy" nhau trực tiếp — dù server ở nhà, bạn ở bất kỳ đâu.

### SSH vào server

```bash
ssh pmtuan@<tên-server>
```

Nếu đã cấu hình `~/.ssh/config` trên máy, lệnh rút gọn còn:

```bash
ssh homeserver
```

Lần đầu kết nối, terminal hỏi xác nhận fingerprint — gõ `yes`. Sau đó không hỏi lại.

### Auth Key — cách server được thêm vào mạng

Server không đăng nhập Tailscale bằng browser. Thay vào đó, nó dùng **auth key** — một chuỗi token được cấp từ [admin.tailscale.com](https://admin.tailscale.com) và truyền vào lệnh `tailscale up` khi cài đặt lần đầu.

Auth key có ưu điểm rõ:
- Không cần tương tác người dùng, phù hợp với server headless
- Có thể đặt thời hạn hết hạn hoặc dùng mãi
- Một key có thể dùng cho nhiều server (reusable)
- Dễ thu hồi từ admin console nếu cần

Bạn không cần quan tâm đến auth key trong thao tác hàng ngày. Nó chỉ cần thiết khi thêm một máy mới vào mạng.

### Kiểm tra kết nối Tailscale trên server

```bash
tailscale status
```

Output sẽ liệt kê các thiết bị trong mạng và trạng thái của chúng. Server của bạn sẽ được đánh dấu là `self`.

---

## 3. Làm quen với môi trường server

Sau khi SSH thành công, bạn đang ở trong shell của server. Đây là Ubuntu CLI thuần — không có desktop, không có chuột.

### Điều hướng cơ bản

```bash
pwd            # bạn đang ở đâu
ls -la         # xem file trong thư mục hiện tại
cd ~/englishhub      # vào thư mục production
cd ~/englishhub-dev  # vào thư mục dev
```

### Xem tài nguyên hệ thống

```bash
df -h        # dung lượng ổ đĩa
free -h      # RAM
uptime       # server đã chạy bao lâu, load trung bình
htop         # monitor CPU/RAM realtime (bấm q để thoát)
```

### Cấu trúc thư mục

Hai môi trường được đặt song song nhau, cùng cấu trúc:

```
/home/pmtuan/
├── englishhub/                       # môi trường production
│   ├── docker-compose.prod.yml       # định nghĩa toàn bộ services (backend + tunnel)
│   ├── .env                          # biến môi trường production
│   └── env.production.example        # file mẫu để tạo .env
│
└── englishhub-dev/                   # môi trường dev / kiểm thử
    ├── docker-compose.prod.yml       # cùng file, chỉ khác .env
    ├── .env                          # biến môi trường dev (DB riêng, tunnel riêng, port riêng)
    └── env.production.example        # file mẫu để tạo .env
```

> **Không có thư mục `data/` trên server.** Database là Neon PostgreSQL (cloud) và file lưu trữ là S3-compatible storage — cấu hình qua `.env`, không nằm trong container. Vì vậy `docker compose down` không mất dữ liệu.

> File `.env` chứa thông tin nhạy cảm (mật khẩu database, tunnel token, API key). Không chia sẻ file này, không commit lên git.

---

## 4. Hai môi trường: Production và Dev

### Vai trò của từng môi trường

| | Production (`englishhub`) | Dev (`englishhub-dev`) |
|---|---|---|
| **Compose file** | `docker-compose.prod.yml` | `docker-compose.prod.yml` (cùng file) |
| **Container backend** | `englishhub-backend-prod` | `englishhub-backend-dev` |
| **Container tunnel** | `englishhub-tunnel-prod` | `englishhub-tunnel-dev` |
| **Mục đích** | Phục vụ người dùng thật | Kiểm thử tính năng mới |
| **Dữ liệu** | Database Neon thật | Database Neon riêng, dữ liệu giả |
| **Domain** | domain chính | subdomain dev (vd: `dev.domain.com`) |
| **Tunnel** | `CLOUDFLARE_TUNNEL_TOKEN` production | `CLOUDFLARE_TUNNEL_TOKEN` riêng |
| **Port host** | `BACKEND_PORT` production | `BACKEND_PORT` khác (đặt trong `.env`) |
| **Thay đổi** | Cẩn thận, cần test trước | Tự do thử nghiệm |

Hai môi trường **hoàn toàn độc lập** — database riêng, tunnel riêng, container riêng. Thay đổi ở dev không ảnh hưởng production.

### Cấu hình qua file `.env`

Mỗi thư mục có file `.env` riêng điều chỉnh hành vi của toàn bộ stack trong môi trường đó. File mẫu trong repo là `env.production.example` — tạo `.env` từ đó rồi điền giá trị thật:

```bash
cd /home/pmtuan/englishhub
cp env.production.example .env

cd /home/pmtuan/englishhub-dev
cp env.production.example .env
```

Các biến compose đọc từ `.env`:

| Biến | Bắt buộc | Mặc định | Ý nghĩa |
|---|---|---|---|
| `BACKEND_IMAGE` | không | `ghcr.io/hotung9108/englishhub/backend:latest` | Image backend sẽ chạy |
| `BACKEND_PORT` | không | `8080` | Port host publish ra ngoài (`${BACKEND_PORT}:8080`) |
| `DB_URL` | **có** | — | JDBC URL Neon PostgreSQL, bắt buộc `sslmode=require` |
| `DB_USER` | **có** | — | Username database |
| `DB_PASSWORD` | **có** | — | Password database |
| `JWT_SECRET` | **có** | — | JWT signing key, tối thiểu 32 ký tự |
| `OPENAI_API_KEY` | không | rỗng | API key cho AI Grading Engine |
| `JAVA_TOOL_OPTIONS` | không | `-Xms256m -Xmx768m` | Giới hạn RAM cho JVM Spring Boot |
| `CLOUDFLARE_TUNNEL_TOKEN` | không (chỉ cần khi bật profile `cloudflare`) | rỗng | Token tunnel, lấy từ Cloudflare Zero Trust dashboard |
| `STORAGE_S3_ENABLED` | không | `true` | Bật/tắt S3-compatible storage |
| `STORAGE_S3_ENDPOINT` | không | rỗng | Endpoint S3 (AWS S3, Cloudflare R2, MinIO...) |
| `STORAGE_S3_REGION` | không | rỗng | Region của bucket |
| `STORAGE_S3_ACCESS_KEY_ID` | không | rỗng | Access key |
| `STORAGE_S3_SECRET_ACCESS_KEY` | không | rỗng | Secret key |
| `STORAGE_S3_BUCKET` | không | rỗng | Tên bucket |
| `STORAGE_S3_PATH_STYLE` | không | `true` | Path-style addressing (bắt buộc với MinIO/R2) |

Ba biến `DB_URL`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET` dùng cú pháp `${VAR:?...}` trong compose — thiếu bất kỳ biến nào thì `docker compose up` **báo lỗi ngay** và không khởi động.

Xem nội dung file `.env` (không chỉnh sửa trực tiếp nếu chưa chắc):

```bash
cat ~/englishhub/.env
cat ~/englishhub-dev/.env
```

Để chỉnh sửa:

```bash
nano ~/englishhub/.env        # chỉnh production
nano ~/englishhub-dev/.env    # chỉnh dev
```

Sau khi sửa `.env`, cần khởi động lại stack để áp dụng:

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare down
docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always
```

---

## 5. Quản lý dịch vụ

`docker-compose.prod.yml` trong mỗi thư mục định nghĩa toàn bộ stack của môi trường đó: service `backend` và service `tunnel` (image `cloudflare/cloudflared`). Tất cả khởi động và dừng cùng nhau.

### Tên service vs tên container

`docker compose` nhận **tên service** (`backend`, `tunnel`) cho các lệnh `logs`, `restart`, `stop`, `start`. Tên **container** (`englishhub-backend-prod`, ...) là thứ bạn thấy trong `docker ps` và dùng khi thao tác bằng `docker` trực tiếp.

| | Lệnh compose | Lệnh docker trực tiếp |
|---|---|---|
| Backend (prod) | `backend` | `docker logs englishhub-backend-prod` |
| Tunnel (prod) | `tunnel` | `docker logs englishhub-tunnel-prod` |
| Backend (dev) | `backend` | `docker logs englishhub-backend-dev` |
| Tunnel (dev) | `tunnel` | `docker logs englishhub-tunnel-dev` |

### Khởi động một môi trường

**Production:**

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always
```

**Dev:**

```bash
cd /home/pmtuan/englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always
```

Flag `-d` là "detached" — container chạy nền, terminal trả về ngay. Cờ `--profile cloudflare` là bắt buộc nếu muốn chạy cả tunnel; bỏ nó thì chỉ có `backend` được khởi động.

> Có thể chạy cả hai môi trường cùng lúc, miễn là port host khác nhau — đặt qua biến `BACKEND_PORT` trong từng file `.env`.

### Dừng một môi trường

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare down

# hoặc dev
cd /home/pmtuan/englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare down
```

`docker compose down` dừng và xóa container, nhưng **không** xóa dữ liệu — database nằm ở Neon, storage nằm ở S3-compatible, đều ngoài container.

### Xem trạng thái

```bash
# Trạng thái production
cd /home/pmtuan/englishhub && docker compose -f docker-compose.prod.yml --profile cloudflare ps

# Trạng thái dev
cd /home/pmtuan/englishhub-dev && docker compose -f docker-compose.prod.yml --profile cloudflare ps
```

Cột `STATUS` sẽ hiện `(healthy)` cho backend khi healthcheck `actuator/health` pass, và `Up` cho tunnel.

Hoặc xem tất cả container đang chạy trên server (cả hai môi trường):

```bash
docker ps
```

### Xem logs

```bash
# Logs production, theo dõi realtime
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f

# Logs của một service cụ thể trong dev
cd /home/pmtuan/englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f backend

# Logs kèm timestamp, 50 dòng cuối
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare logs --timestamps --tail=50
```

Nhấn `Ctrl+C` để thoát chế độ theo dõi realtime.

### Khởi động lại một service

Dùng tên **service**, không dùng tên container:

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare restart backend   # chỉ restart backend
docker compose -f docker-compose.prod.yml --profile cloudflare restart tunnel    # chỉ restart tunnel
```

Hoặc thao tác trực tiếp trên container (không cần `-f`, không cần `--profile`):

```bash
docker restart englishhub-backend-prod   # production
docker restart englishhub-backend-dev    # dev
```

### Cập nhật lên phiên bản mới

```bash
cd /home/pmtuan/englishhub        # hoặc englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare pull                # kéo image mới
docker compose -f docker-compose.prod.yml --profile cloudflare up -d               # restart với image mới
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f --tail=30   # kiểm tra khởi động ổn không
```

---

## 6. Public endpoint qua Cloudflare

Thay vì chạy `cloudflared` như một systemd service trên host, hệ thống này chạy `cloudflared` **trong Docker** — cùng stack với backend. Điều này giúp toàn bộ môi trường (tunnel + backend) khởi động và dừng cùng nhau bằng một lệnh duy nhất.

Trong compose, service này tên là **`tunnel`** (image `cloudflare/cloudflared:latest`), chạy lệnh `tunnel run`, và nhận token qua biến môi trường `TUNNEL_TOKEN` được nạp từ `CLOUDFLARE_TUNNEL_TOKEN` trong `.env`.

### Cơ chế hoạt động

Khi `docker compose --profile cloudflare up -d` được chạy, Docker khởi động backend trước, chờ backend báo healthy, rồi mới khởi động container `tunnel`. Container `tunnel` đọc tunnel token từ biến môi trường trong `.env`, kết nối ra Cloudflare, và bắt đầu nhận traffic từ domain được cấu hình.

```
Internet  ──►  Cloudflare  ──►  [container: englishhub-tunnel-prod]  ──►  [container: englishhub-backend-prod]
                                          (cùng Docker network: englishhub_network)
```

Vì `tunnel` và backend cùng nằm trong bridge network `englishhub_network`, `tunnel` trỏ thẳng vào tên service của backend (`http://backend:8080`) thay vì `localhost`. Cổng 8080 là cổng **trong container**; cổng publish ra host là `BACKEND_PORT`.

### Kiểm tra tunnel

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare logs tunnel
```

Tunnel đang hoạt động bình thường khi log hiển thị dòng tương tự:
```
INF Connection <id> registered connIndex=0 ...
```

### Khi muốn tạm dừng public access mà không dừng backend

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare stop tunnel   # dừng riêng tunnel
docker compose -f docker-compose.prod.yml --profile cloudflare start tunnel  # bật lại
```

Hoặc trực tiếp trên container:

```bash
docker stop englishhub-tunnel-prod     # production
docker stop englishhub-tunnel-dev      # dev
```

---

## 7. Thao tác thường ngày

### Khởi động nhanh

```bash
# Production
cd /home/pmtuan/englishhub && docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always

# Production
cd /home/pmtuan/englishhub && docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always

# Dev
cd /home/pmtuan/englishhub-dev && docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always
```

### Deploy cập nhật lên production

```bash
ssh homeserver
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare pull
docker compose -f docker-compose.prod.yml --profile cloudflare up -d
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f --tail=20
```

### Kiểm tra tính năng mới trên dev trước

```bash
ssh homeserver
cd /home/pmtuan/englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare pull
docker compose -f docker-compose.prod.yml --profile cloudflare up -d
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f --tail=20
# kiểm tra xong, nếu ổn mới deploy lên production
```

### Xem nhanh tình trạng toàn hệ thống

```bash
docker ps                      # tất cả container đang chạy (thấy cả -prod lẫn -dev)
docker stats --no-stream       # CPU/RAM của từng container
df -h                          # dung lượng ổ đĩa
```

### Dọn dẹp định kỳ

Docker tích lũy image cũ và cache theo thời gian. Dọn định kỳ để tránh đầy ổ:

```bash
docker system prune -f         # xóa image/container/network không dùng
docker image prune -a -f       # xóa tất cả image không được container nào dùng
```

### Thoát SSH

```bash
exit
# hoặc Ctrl+D
```

---

## 8. Khi có sự cố

### Dịch vụ không phản hồi

```bash
cd /home/pmtuan/englishhub      # hoặc englishhub-dev
docker compose -f docker-compose.prod.yml --profile cloudflare ps                 # container có đang chạy không?
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f backend   # có lỗi gì trong logs không?
docker compose -f docker-compose.prod.yml --profile cloudflare restart backend   # thử restart
```

Nếu backend cứ ở trạng thái `(unhealthy)` hoặc restart loop, kiểm tra kết nối Neon:
```bash
docker compose -f docker-compose.prod.yml logs --tail=100 backend
```

### Tunnel Cloudflare bị đứt

Vì `cloudflared` chạy trong Docker với tên service `tunnel`, kiểm tra và restart qua compose:

```bash
cd /home/pmtuan/englishhub
docker compose -f docker-compose.prod.yml --profile cloudflare logs tunnel     # đọc lỗi
docker compose -f docker-compose.prod.yml --profile cloudflare restart tunnel  # restart tunnel
```

Trường hợp `CLOUDFLARE_TUNNEL_TOKEN` bị sai hoặc thiếu trong `.env`, tunnel sẽ không kết nối được — kiểm tra lại biến này trong `.env` của đúng môi trường.

### Không SSH được vào server

Khả năng Tailscale trên server bị mất kết nối. Nếu có thể truy cập server trực tiếp (màn hình hoặc console):

```bash
sudo systemctl status tailscaled
sudo tailscale up
```

### Ổ đĩa đầy

```bash
df -h                               # xem phân vùng nào đầy
docker system prune -f              # dọn Docker
sudo journalctl --vacuum-size=500M  # giới hạn log hệ thống
```

### Container tự khởi động lại liên tục (restart loop)

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare logs --tail=100 <tên-service>  # đọc lỗi
docker compose -f docker-compose.prod.yml --profile cloudflare ps   # cột STATUS cho biết số lần restart
```

`<tên-service>` là `backend` hoặc `tunnel` (tên service trong compose, không phải tên container).

Thường là do lỗi trong code, thiếu biến môi trường trong `.env` (`DB_URL`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET` — compose sẽ báo lỗi ngay nếu thiếu), hoặc database chưa sẵn sàng khi service khởi động.

### Muốn reset hoàn toàn một môi trường

```bash
cd /home/pmtuan/englishhub-dev   # chỉ làm trên dev, không làm trên production
docker compose -f docker-compose.prod.yml --profile cloudflare down --volumes   # xóa cả container lẫn volume
docker compose -f docker-compose.prod.yml --profile cloudflare up -d             # khởi động lại từ đầu
```

> Stack này **không có volume dữ liệu** — database nằm ở Neon, storage ở S3-compatible. `down --volumes` chỉ xóa container và network `englishhub_network`; dữ liệu nằm ngoài nên **không** bị xóa. Nếu thật sự muốn xóa dữ liệu thì phải xử lý ở Neon/S3, không làm ở đây.

---

*Tài liệu này mô tả hệ thống đang chạy — không phải hướng dẫn cài đặt từ đầu. Cập nhật khi có thay đổi về cấu trúc hoặc cách vận hành.*
