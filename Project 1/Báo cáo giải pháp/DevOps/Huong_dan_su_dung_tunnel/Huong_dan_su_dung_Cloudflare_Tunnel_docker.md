# Cloudflare Tunnel — Giới thiệu và hướng dẫn sử dụng trong Docker

> Tài liệu này giới thiệu Cloudflare Tunnel là gì, tại sao dùng nó thay vì mở port truyền thống, và cách tích hợp vào Docker Compose cho cả môi trường **dev** (quick tunnel) lẫn **production** (named tunnel với token).

---

## Mục lục

1. [Cloudflare Tunnel là gì?](#1-cloudflare-tunnel-là-gì)
2. [Tại sao dùng Tunnel thay vì mở port?](#2-tại-sao-dùng-tunnel-thay-vì-mở-port)
3. [Hai chế độ hoạt động](#3-hai-chế-độ-hoạt-động)
4. [Chạy Tunnel trong Docker](#4-chạy-tunnel-trong-docker)
5. [Cấu hình cho môi trường Dev](#5-cấu-hình-cho-môi-trường-dev)
6. [Cấu hình cho môi trường Production](#6-cấu-hình-cho-môi-trường-production)
7. [So sánh Dev vs Production](#7-so-sánh-dev-vs-production)
8. [Các lệnh vận hành thường dùng](#8-các-lệnh-vận-hành-thường-dùng)
9. [Xử lý sự cố](#9-xử-lý-sự-cố)

---

## 1. Cloudflare Tunnel là gì?

**Cloudflare Tunnel** (trước đây gọi là *Argo Tunnel*) là dịch vụ cho phép expose một service nội bộ ra Internet mà **không cần mở port nào trên router hay firewall**.

Thay vì cho phép traffic đến từ bên ngoài, Tunnel hoạt động theo chiều ngược lại: một agent (`cloudflared`) chạy trong mạng nội bộ **chủ động kết nối ra** các máy chủ của Cloudflare. Khi có request từ Internet, Cloudflare chuyển tiếp nó qua kết nối outbound đó vào service của bạn.

### Kiến trúc tổng quan

```
[Người dùng Internet]
        │
        ▼
[Cloudflare Edge Network]  ←──  (Cloudflare quản lý DNS, TLS, DDoS protection)
        │
        │  (kết nối được thiết lập từ trong ra, không phải từ ngoài vào)
        ▼
[cloudflared agent — chạy trong Docker container]
        │
        ▼
[Backend service — trong cùng Docker network]
```

`cloudflared` duy trì một kết nối persistent (qua giao thức QUIC/HTTP2) đến Cloudflare. Mọi traffic từ domain của bạn đều đi qua kênh này, không có gì được phép vào thẳng server.

---

## 2. Tại sao dùng Tunnel thay vì mở port?

Cách truyền thống để expose một service ra Internet là mở port trên router (port forwarding) và trỏ DNS về IP công cộng. Cách này có nhiều vấn đề:

| Vấn đề | Mở port truyền thống | Cloudflare Tunnel |
|---|---|---|
| **Bảo mật** | Server IP lộ ra ngoài, dễ bị scan và tấn công | IP server hoàn toàn ẩn, Cloudflare là lớp đệm duy nhất |
| **TLS / HTTPS** | Phải tự cấp và gia hạn certificate | Cloudflare tự xử lý TLS, HTTPS miễn phí |
| **Firewall** | Phải mở port 80/443 trên router | Không cần mở bất kỳ port nào |
| **IP động** | ISP thay đổi IP → phải cập nhật DNS | Không phụ thuộc vào IP, tunnel luôn duy trì kết nối |
| **DDoS** | Server nhận trực tiếp, dễ bị quá tải | Cloudflare lọc và hấp thụ trước |
| **Cài đặt** | Cần cấu hình router, không làm được ở mọi nơi | Chỉ cần chạy một container, không cần quyền router |

Với home server, Cloudflare Tunnel là lựa chọn lý tưởng vì IP thường là **dynamic** và không phải lúc nào cũng có quyền can thiệp router (thuê nhà, văn phòng, ký túc xá...).

---

## 3. Hai chế độ hoạt động

`cloudflared` hỗ trợ hai cách dùng chính, phù hợp cho các mục đích khác nhau:

### Chế độ 1: Quick Tunnel (`tunnel --url`)

```bash
cloudflared tunnel --url http://localhost:8080
```

- **Không cần tài khoản Cloudflare**, không cần cấu hình trước.
- Cloudflare cấp một **subdomain ngẫu nhiên** dạng `https://random-name-xxx.trycloudflare.com`.
- URL thay đổi mỗi lần khởi động lại.
- Dùng để **demo nhanh**, test webhook, chia sẻ tạm thời.
- **Không phù hợp cho production** vì URL không ổn định.

### Chế độ 2: Named Tunnel (`tunnel run` + token)

```bash
cloudflared tunnel run
```

- Cần tài khoản Cloudflare và cấu hình trước trên **Zero Trust Dashboard**.
- Dùng **tunnel token** để xác thực và kết nối đúng tunnel đã đăng ký.
- Sử dụng **domain cố định** của bạn (ví dụ: `api.example.com`).
- Cấu hình routing (subdomain → service) được lưu trên Cloudflare, không phải trong lệnh chạy.
- Đây là chế độ dùng cho **production**.

---

## 4. Chạy Tunnel trong Docker

Thay vì cài `cloudflared` trực tiếp lên host, cách tốt hơn là chạy nó trong Docker container cùng với ứng dụng. Lợi ích:

- Toàn bộ stack (backend + tunnel) **khởi động và dừng cùng nhau** bằng một lệnh.
- Không cần cài thêm phần mềm trên host.
- Dễ cập nhật phiên bản `cloudflared` bằng cách pull image mới.
- Tunnel và backend **giao tiếp qua Docker internal network**, không cần expose port ra host.

Image chính thức: **`cloudflare/cloudflared:latest`**

### Mô hình kết nối trong Docker

```
Internet
   │
   ▼
Cloudflare Edge
   │
   ▼ (outbound connection từ container)
┌─────────────────────────────────────────────┐
│           Docker Bridge Network             │
│                                             │
│  ┌──────────────┐      ┌─────────────────┐  │
│  │  tunnel      │─────►│  backend        │  │
│  │  (cloudflared│      │  :8080          │  │
│  │   container) │      │  (Spring Boot)  │  │
│  └──────────────┘      └─────────────────┘  │
└─────────────────────────────────────────────┘
```

Vì cùng network, `tunnel` gọi `backend` qua **tên service** (`http://backend:8080`), không phải `localhost`.

> **Lưu ý quan trọng:** Trong Docker, `localhost` chỉ trỏ về chính container đó. Để gọi sang container khác cùng network, phải dùng tên service trong `docker-compose.yml`.

---

## 5. Cấu hình cho môi trường Dev

Môi trường dev dùng **Quick Tunnel** — không cần token, không cần cấu hình Cloudflare trước. Phù hợp để kiểm thử nhanh.

### Lệnh tunnel sử dụng

```bash
cloudflared tunnel --url http://backend:8080
```

> Chú ý dùng `http://backend:8080` (tên service trong Docker network), **không phải** `http://localhost:8080`.

### Cấu hình trong `docker-compose.yml`

```yaml
version: "3.8"

services:
  backend:
    image: your-backend-image:latest
    container_name: myapp-backend-dev
    networks:
      - myapp_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/actuator/health"]
      interval: 15s
      timeout: 5s
      retries: 5
      start_period: 20s

  tunnel:
    image: cloudflare/cloudflared:latest
    container_name: myapp-tunnel-dev
    command: tunnel --url http://backend:8080
    depends_on:
      backend:
        condition: service_healthy
    networks:
      - myapp_network
    profiles:
      - cloudflare

networks:
  myapp_network:
    driver: bridge
```

### Cách khởi động

```bash
docker compose -f docker-compose.yml --profile cloudflare up -d
```

### Lấy URL public từ log

Sau khi khởi động, đọc log của tunnel để lấy URL tạm thời:

```bash
docker compose logs tunnel
```

Tìm dòng tương tự:

```
INF +--------------------------------------------------------------------------------------------+
INF |  Your quick Tunnel has been created! Visit it at (it may take some time to be reachable): |
INF |  https://random-abc-123.trycloudflare.com                                                  |
INF +--------------------------------------------------------------------------------------------+
```

URL này hợp lệ cho đến khi container tunnel bị dừng.

---

## 6. Cấu hình cho môi trường Production

Production dùng **Named Tunnel** với token — URL cố định, không thay đổi giữa các lần restart.

### Bước 1: Tạo tunnel trên Cloudflare Zero Trust Dashboard

1. Đăng nhập vào [one.dash.cloudflare.com](https://one.dash.cloudflare.com)
2. Vào **Networks → Tunnels → Create a tunnel**
3. Chọn **Cloudflared**, đặt tên tunnel (ví dụ: `myapp-production`)
4. Cloudflare sẽ cấp một **Tunnel Token** — copy lại

### Bước 2: Cấu hình Public Hostname

Trong dashboard, thêm hostname:

| Subdomain | Domain | Type | URL |
|---|---|---|---|
| `api` | `example.com` | HTTP | `http://backend:8080` |

Hoặc subdomain `dev` nếu đây là môi trường staging:

| Subdomain | Domain | Type | URL |
|---|---|---|---|
| `dev` | `example.com` | HTTP | `http://backend:8080` |

### Bước 3: Lưu token vào file `.env`

```bash
# file .env (production)
CLOUDFLARE_TUNNEL_TOKEN=eyJhIjoixxxx...   # token từ dashboard
```

> Không commit file `.env` lên git. Token này có quyền kiểm soát tunnel của bạn.

### Lệnh tunnel sử dụng

```bash
cloudflared tunnel run
```

`cloudflared` đọc token từ biến môi trường `TUNNEL_TOKEN` và tự biết cần kết nối tunnel nào, routing đến đâu — tất cả được lưu trong cấu hình trên Cloudflare.

### Cấu hình trong `docker-compose.prod.yml`

```yaml
version: "3.8"

services:
  backend:
    image: ${BACKEND_IMAGE:-your-registry/myapp/backend:latest}
    container_name: myapp-backend-prod
    environment:
      - DB_URL=${DB_URL}
      - DB_USER=${DB_USER}
      - DB_PASSWORD=${DB_PASSWORD}
      - JWT_SECRET=${JWT_SECRET}
    networks:
      - myapp_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/actuator/health"]
      interval: 15s
      timeout: 5s
      retries: 5
      start_period: 20s

  tunnel:
    image: cloudflare/cloudflared:latest
    container_name: myapp-tunnel-prod
    command: tunnel run
    environment:
      - TUNNEL_TOKEN=${CLOUDFLARE_TUNNEL_TOKEN}
    depends_on:
      backend:
        condition: service_healthy
    networks:
      - myapp_network
    profiles:
      - cloudflare
    restart: unless-stopped

networks:
  myapp_network:
    driver: bridge
```

### Cách khởi động

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare up -d
```

### Kiểm tra tunnel đang hoạt động

```bash
docker compose -f docker-compose.prod.yml logs tunnel
```

Tunnel hoạt động bình thường khi log hiển thị:

```
INF Connection <uuid> registered connIndex=0 ip=<cloudflare-ip> location=SIN
INF Connection <uuid> registered connIndex=1 ip=<cloudflare-ip> location=NRT
```

`cloudflared` luôn duy trì **4 kết nối song song** đến các edge server của Cloudflare để đảm bảo tính sẵn sàng cao.

---

## 7. So sánh Dev vs Production

| Tiêu chí | Dev (Quick Tunnel) | Production (Named Tunnel) |
|---|---|---|
| **Lệnh** | `tunnel --url http://backend:8080` | `tunnel run` |
| **Token** | Không cần | Bắt buộc (`TUNNEL_TOKEN`) |
| **Domain** | Random, thay đổi mỗi lần restart | Cố định, do bạn sở hữu |
| **Cấu hình routing** | Trong lệnh chạy | Trên Cloudflare Dashboard |
| **Tài khoản Cloudflare** | Không cần | Bắt buộc |
| **Thích hợp cho** | Test nhanh, demo, webhook tạm thời | Sản phẩm thật, người dùng thật |
| **Restart tunnel** | URL thay đổi | URL giữ nguyên |
| **Reliability** | Thấp hơn (không đảm bảo uptime) | Cao (4 kết nối song song đến Cloudflare edge) |

### Cùng một `docker-compose` file, khác nhau ở `.env`

Cách phổ biến là dùng **một file `docker-compose.prod.yml` duy nhất** cho cả hai môi trường, chỉ thay đổi file `.env`:

```
/home/user/
├── myapp/                          # production
│   ├── docker-compose.prod.yml    # cùng file
│   └── .env                       # CLOUDFLARE_TUNNEL_TOKEN=<prod-token>
│
└── myapp-dev/                      # dev / staging
    ├── docker-compose.prod.yml    # symlink hoặc copy
    └── .env                       # CLOUDFLARE_TUNNEL_TOKEN=<dev-token>
```

Trong `docker-compose.prod.yml`, service `tunnel` dùng:

```yaml
tunnel:
  command: >
    tunnel run
  environment:
    - TUNNEL_TOKEN=${CLOUDFLARE_TUNNEL_TOKEN}
```

Khi `CLOUDFLARE_TUNNEL_TOKEN` trống (môi trường dev không muốn dùng named tunnel), bạn có thể override command trong `docker-compose.override.yml`:

```yaml
# docker-compose.override.yml (chỉ có trong thư mục dev)
services:
  tunnel:
    command: tunnel --url http://backend:8080
    environment:
      TUNNEL_TOKEN: ""
```

---

## 8. Các lệnh vận hành thường dùng

### Khởi động cả stack (backend + tunnel)

```bash
# Production
cd /path/to/myapp
docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always

# Dev
cd /path/to/myapp-dev
docker compose -f docker-compose.prod.yml --profile cloudflare up -d --pull always
```

### Khởi động chỉ backend (không có tunnel)

```bash
# Bỏ --profile cloudflare → service tunnel bị bỏ qua
docker compose -f docker-compose.prod.yml up -d
```

### Xem log tunnel realtime

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare logs -f tunnel
```

### Dừng riêng tunnel (giữ backend chạy)

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare stop tunnel
```

### Bật lại tunnel

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare start tunnel
```

### Restart tunnel

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare restart tunnel
# hoặc trực tiếp qua docker:
docker restart myapp-tunnel-prod
```

### Dừng toàn bộ stack

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare down
```

### Cập nhật image cloudflared lên phiên bản mới

```bash
docker compose -f docker-compose.prod.yml --profile cloudflare pull tunnel
docker compose -f docker-compose.prod.yml --profile cloudflare up -d tunnel
```

---

## 9. Xử lý sự cố

### Tunnel không kết nối được

```bash
docker compose -f docker-compose.prod.yml logs tunnel
```

**Các lỗi thường gặp:**

| Lỗi trong log | Nguyên nhân | Giải pháp |
|---|---|---|
| `failed to authenticate tunnel` | Token sai hoặc hết hạn | Kiểm tra `CLOUDFLARE_TUNNEL_TOKEN` trong `.env` |
| `ERR connect: connection refused` | Backend chưa sẵn sàng | Đợi backend healthy, hoặc kiểm tra `depends_on` |
| `no such host` | DNS nội bộ Docker bị lỗi | Kiểm tra cả hai service cùng network |
| Không có dòng `registered` | Cloudflare chưa nhận được kết nối | Kiểm tra kết nối Internet của server |

### Backend chưa healthy, tunnel không chịu khởi động

`depends_on: condition: service_healthy` đảm bảo tunnel chỉ chạy sau khi backend healthy. Nếu backend mãi không healthy:

```bash
# Xem log backend
docker compose -f docker-compose.prod.yml logs backend

# Kiểm tra healthcheck của backend
docker inspect myapp-backend-prod | grep -A 20 '"Health"'
```

### URL quick tunnel không xuất hiện trong log

Quick tunnel cần một chút thời gian để Cloudflare cấp URL. Đọc log với `--follow`:

```bash
docker compose logs -f tunnel
```

Nếu sau 30 giây vẫn không thấy URL, kiểm tra server có kết nối Internet không:

```bash
docker exec myapp-tunnel-dev curl -s https://cloudflare.com -o /dev/null -w "%{http_code}"
```

### Dừng tunnel mà không dừng backend

Hữu ích khi muốn tạm ẩn service khỏi Internet nhưng vẫn giữ backend để debug nội bộ:

```bash
docker stop myapp-tunnel-prod    # tắt tunnel
# ... debug nội bộ ...
docker start myapp-tunnel-prod   # bật lại
```

---

## Tóm tắt

```
┌─────────────────────────────────────────────────────┐
│                   Cloudflare Tunnel                  │
│                                                       │
│  Dev:   tunnel --url http://backend:8080             │
│         → URL ngẫu nhiên, không cần token           │
│         → Dùng để test nhanh                        │
│                                                       │
│  Prod:  tunnel run + TUNNEL_TOKEN                    │
│         → Domain cố định của bạn                    │
│         → Cấu hình routing trên Cloudflare Dashboard │
└─────────────────────────────────────────────────────┘
```

Dù ở chế độ nào, `cloudflared` luôn chạy trong Docker container cùng network với backend, gọi backend qua `http://backend:<port>` (tên service), và không yêu cầu mở bất kỳ port nào trên server hay router.

---

*Tài liệu này mô tả cách tích hợp Cloudflare Tunnel vào Docker Compose. Để biết cách vận hành toàn bộ home server, xem `Huong_dan_su_dung_home_server.md`.*
