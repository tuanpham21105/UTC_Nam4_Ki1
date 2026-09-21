# Báo Cáo: Triển Khai Cloudflare Tunnel cho Homeserver Docker

> **Mục đích:** Phân tích tính khả thi và hướng dẫn deploy Cloudflare Tunnel để public homeserver chạy bằng Docker trên Linux, sử dụng domain riêng, với chi phí tối thiểu phục vụ demo.

---

## Mục Lục

1. [Tổng Quan](#1-tổng-quan)
2. [Kiến Trúc Hệ Thống](#2-kiến-trúc-hệ-thống)
3. [Đánh Giá Tính Khả Thi](#3-đánh-giá-tính-khả-thi)
4. [Phân Tích Chi Phí](#4-phân-tích-chi-phí)
5. [Yêu Cầu Tiên Quyết](#5-yêu-cầu-tiên-quyết)
6. [Hướng Dẫn Deploy trên Linux](#6-hướng-dẫn-deploy-trên-linux)
7. [Public Docker Container](#7-public-docker-container)
8. [Cấu Hình Domain Riêng](#8-cấu-hình-domain-riêng)
9. [Ví Dụ docker-compose Hoàn Chỉnh](#9-ví-dụ-docker-compose-hoàn-chỉnh)
10. [So Sánh với Các Giải Pháp Khác](#10-so-sánh-với-các-giải-pháp-khác)
11. [Kết Luận & Khuyến Nghị](#11-kết-luận--khuyến-nghị)

<div style="break-after: page;"></div>

---

## 1. Tổng Quan

**Cloudflare Tunnel** (tiền thân là Argo Tunnel) là một dịch vụ cho phép expose server nội bộ ra Internet một cách an toàn thông qua một kết nối **outbound-only** từ server đến Cloudflare Edge. Daemon `cloudflared` chạy trên server tạo kết nối ra ngoài — không yêu cầu mở port hay cấu hình firewall/NAT.

**Điểm nổi bật:**

- Không cần IP tĩnh
- Không cần mở port trên router/firewall
- SSL/TLS tự động miễn phí
- Hỗ trợ nhiều subdomain (nhiều service)
- Tích hợp tốt với Docker
- **Free plan đủ dùng cho mục đích demo**

<div style="break-after: page;"></div>

---

## 2. Kiến Trúc Hệ Thống

```mermaid
flowchart LR
    User(["👤 Người dùng"])

    subgraph CF["☁️ Cloudflare"]
        Tunnel["Cloudflare Tunnel\nSSL · DNS · DDoS"]
    end

    subgraph HS["🖥️ Linux Homeserver"]
        CFD["cloudflared daemon"]

        subgraph Docker["🐳 Docker Network"]
            APP["App Container\nport 3000"]
            API["API Container\nport 8080"]
        end
    end

    User -->|"app.yourdomain.com"| Tunnel
    Tunnel <-->|"Outbound tunnel"| CFD
    CFD --> APP
    CFD --> API
```

<div style="break-after: page;"></div>

---

## 3. Đánh Giá Tính Khả Thi

### 3.1 Ưu Điểm

| # | Ưu điểm | Mô tả |
|---|---------|-------|
| 1 | **Không cần static IP** | Hoạt động tốt sau NAT, ISP động |
| 2 | **Không mở port** | Bảo mật, không expose firewall |
| 3 | **SSL tự động** | Cloudflare cấp và gia hạn cert |
| 4 | **DDoS protection** | Tích hợp sẵn ở Free plan |
| 5 | **Multi-subdomain** | Nhiều service qua một tunnel |
| 6 | **URL cố định** | Không reset như ngrok free |
| 7 | **Docker-native** | Image chính thức `cloudflare/cloudflared` |
| 8 | **Bandwidth không giới hạn** | Free plan không cap bandwidth |

### 3.2 Hạn Chế

| # | Hạn chế | Giải pháp / Ghi chú |
|---|---------|---------------------|
| 1 | **Cần mua domain** | ~$1–5/năm, chi phí duy nhất |
| 2 | **Traffic qua Cloudflare** | Không end-to-end nếu dùng HTTP mode |
| 3 | **Phụ thuộc kết nối internet** | Server cần internet ổn định |
| 4 | **Wildcard subdomain** | Cần Pro plan; Free phải khai báo từng subdomain |
| 5 | **Một số tính năng nâng cao** | Access policies, analytics chi tiết cần trả phí |

### 3.3 Verdict

> ✅ **Khả thi cao** cho mục đích demo. Cloudflare Tunnel là giải pháp trưởng thành, đang được sử dụng rộng rãi trong production, và Free plan hoàn toàn đáp ứng nhu cầu expose homeserver cho demo.

<div style="break-after: page;"></div>

---

## 4. Phân Tích Chi Phí

### 4.1 Chi Phí Theo Thành Phần

| Thành phần | Gói Free | Ghi chú |
|-----------|----------|---------|
| Cloudflare Tunnel | **$0** | Không giới hạn tunnel |
| Cloudflare DNS | **$0** | Quản lý DNS miễn phí |
| SSL Certificate | **$0** | Tự động cấp & gia hạn |
| DDoS Protection | **$0** | Layer 3/4 protection |
| Bandwidth | **$0** | Không giới hạn |
| **Tên miền** | **~$1–5/năm** | Chi phí duy nhất |

### 4.2 Gợi Ý Chọn Domain Rẻ

Với mục đích demo, các TLD giá rẻ trong năm đầu:

```
.xyz     → ~$1–2/năm (năm đầu)
.click   → ~$1–3/năm
.online  → ~$1–5/năm
.site    → ~$1–5/năm
```

> Khuyến nghị: Mua tại **Porkbun** hoặc **Namecheap**, sau đó chuyển nameserver sang Cloudflare.

### 4.3 Tổng Chi Phí

```
Năm đầu:  ~$1–5 USD (domain)
Năm tiếp: ~$5–15 USD/năm (gia hạn domain)
Cloudflare: $0 mãi mãi (Free plan)
```

<div style="break-after: page;"></div>

---

## 5. Yêu Cầu Tiên Quyết

- Linux server (Ubuntu/Debian/Arch/Fedora...) với kết nối Internet
- Docker và Docker Compose đã được cài đặt
- Tên miền đã mua và nameserver trỏ về Cloudflare
- Tài khoản Cloudflare (miễn phí tại cloudflare.com)

<div style="break-after: page;"></div>

---

## 6. Hướng Dẫn Deploy trên Linux

### Bước 1: Thêm Domain vào Cloudflare

1. Đăng ký tài khoản tại [cloudflare.com](https://cloudflare.com)
2. Vào **Websites** → **Add a Site** → nhập domain
3. Chọn Free plan
4. Cập nhật nameserver tại nhà đăng ký domain theo hướng dẫn Cloudflare

### Bước 2: Cài Đặt `cloudflared`

**Ubuntu / Debian:**

```bash
# Thêm Cloudflare GPG key
curl -L https://pkg.cloudflare.com/cloudflare-main.gpg \
  | sudo tee /usr/share/keyrings/cloudflare-main.gpg > /dev/null

# Thêm repository
echo 'deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] \
  https://pkg.cloudflare.com/cloudflared any main' \
  | sudo tee /etc/apt/sources.list.d/cloudflared.list

# Cài đặt
sudo apt update && sudo apt install cloudflared -y
```

**Arch Linux:**

```bash
yay -S cloudflared
# hoặc
paru -S cloudflared
```

**Fedora / RHEL / CentOS:**

```bash
# Tải binary trực tiếp
curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 \
  -o /usr/local/bin/cloudflared
chmod +x /usr/local/bin/cloudflared
```

**Kiểm tra cài đặt:**

```bash
cloudflared --version
```

### Bước 3: Đăng Nhập Cloudflare

```bash
cloudflared tunnel login
```

> Lệnh này mở browser để xác thực. Sau khi chọn domain, file `cert.pem` được lưu tự động tại `~/.cloudflared/cert.pem`.

### Bước 4: Tạo Tunnel

```bash
cloudflared tunnel create my-homeserver
```

Lệnh này tạo ra:
- **Tunnel UUID** (ví dụ: `a1b2c3d4-...`)
- **Credentials file**: `~/.cloudflared/<UUID>.json`

Kiểm tra tunnel đã tạo:

```bash
cloudflared tunnel list
```

### Bước 5: Tạo File Cấu Hình

Tạo file `~/.cloudflared/config.yml`:

```yaml
tunnel: <YOUR-TUNNEL-UUID>
credentials-file: /home/<user>/.cloudflared/<UUID>.json

ingress:
  # Service chính
  - hostname: app.yourdomain.com
    service: http://localhost:3000

  # API service
  - hostname: api.yourdomain.com
    service: http://localhost:8080

  # Catch-all bắt buộc (phải có ở cuối)
  - service: http_status:404
```

> **Lưu ý:** Rule `catch-all` ở cuối là bắt buộc, nếu thiếu cloudflared sẽ báo lỗi khi khởi động.

### Bước 6: Tạo DNS Records

```bash
# Tạo CNAME record cho từng subdomain
cloudflared tunnel route dns my-homeserver app.yourdomain.com
cloudflared tunnel route dns my-homeserver api.yourdomain.com
```

Lệnh này tự động tạo CNAME record trong Cloudflare DNS:
```
app.yourdomain.com → CNAME → <UUID>.cfargotunnel.com (Proxied)
```

### Bước 7: Chạy Tunnel

**Chạy thủ công (test):**

```bash
cloudflared tunnel run my-homeserver
```

**Cài làm systemd service (khuyến nghị cho production):**

```bash
# Cài service
sudo cloudflared service install

# Bật và khởi động
sudo systemctl enable --now cloudflared

# Kiểm tra trạng thái
sudo systemctl status cloudflared

# Xem log
sudo journalctl -u cloudflared -f
```

<div style="break-after: page;"></div>

---

## 7. Public Docker Container

Có hai phương pháp chính để public Docker container qua Cloudflare Tunnel:

### Phương Pháp 1: Port Mapping ra Host (Đơn Giản)

Docker container expose port ra host, cloudflared trỏ vào `localhost:PORT`.

```bash
# Chạy container với port mapping
docker run -d -p 3000:3000 --name myapp your-image

# cloudflared trỏ vào localhost
# config.yml:
# - hostname: app.yourdomain.com
#   service: http://localhost:3000
```

**Phù hợp cho:** 1–2 service đơn giản, test nhanh.

### Phương Pháp 2: cloudflared trong Docker Network (Khuyến Nghị)

`cloudflared` chạy như một container trong cùng Docker network, kết nối trực tiếp với container khác mà **không cần expose port ra host**.

```yaml
# docker-compose.yml
version: "3.8"

networks:
  tunnel_net:
    driver: bridge

services:
  myapp:
    image: your-app-image
    networks:
      - tunnel_net
    # Không có "ports:" — bảo mật hơn, không expose ra host

  cloudflared:
    image: cloudflare/cloudflared:latest
    restart: unless-stopped
    command: tunnel --no-autoupdate run
    environment:
      - TUNNEL_TOKEN=${TUNNEL_TOKEN}
    networks:
      - tunnel_net
```

Config cloudflared dùng tên container thay vì localhost:

```yaml
ingress:
  - hostname: app.yourdomain.com
    service: http://myapp:3000   # Tên container trong Docker network
  - service: http_status:404
```

**Lấy `TUNNEL_TOKEN`:**

1. Vào [Cloudflare Zero Trust Dashboard](https://one.dash.cloudflare.com)
2. Networks → Tunnels → Create a tunnel
3. Chọn **Docker** → Copy token

Lưu token vào file `.env`:

```bash
echo "TUNNEL_TOKEN=your_token_here" > .env
```

> **Bảo mật:** Không commit file `.env` lên Git. Thêm `.env` vào `.gitignore`.

<div style="break-after: page;"></div>

---

## 8. Cấu Hình Domain Riêng

### 8.1 Cấu Trúc Subdomain Gợi Ý

```
yourdomain.com
├── app.yourdomain.com     → Frontend / Web app (port 3000)
├── api.yourdomain.com     → Backend API (port 8080)
├── admin.yourdomain.com   → Admin panel (port 9090)
└── monitor.yourdomain.com → Monitoring dashboard (port 3001)
```

### 8.2 Config File cho Nhiều Service

```yaml
# ~/.cloudflared/config.yml
tunnel: <YOUR-TUNNEL-UUID>
credentials-file: /home/<user>/.cloudflared/<UUID>.json

ingress:
  - hostname: app.yourdomain.com
    service: http://localhost:3000

  - hostname: api.yourdomain.com
    service: http://localhost:8080
    originRequest:
      httpHostHeader: api.yourdomain.com

  - hostname: admin.yourdomain.com
    service: http://localhost:9090

  - hostname: monitor.yourdomain.com
    service: http://localhost:3001

  - service: http_status:404
```

### 8.3 SSL / HTTPS

Cloudflare tự động xử lý SSL với các chế độ:

| Chế độ | Mô tả | Dùng khi |
|--------|-------|----------|
| **Flexible** | HTTPS user → CF, HTTP CF → server | Server không có cert |
| **Full** | HTTPS cả hai chiều | Server có self-signed cert |
| **Full (Strict)** | HTTPS + valid cert | Server có cert hợp lệ |

> Với Cloudflare Tunnel, chọn **Full** hoặc **Full (Strict)** trong SSL/TLS settings của domain.

<div style="break-after: page;"></div>

---

## 9. Ví Dụ docker-compose Hoàn Chỉnh

### 9.1 Stack Demo Đầy Đủ

```yaml
# docker-compose.yml
version: "3.8"

networks:
  tunnel_net:
    driver: bridge

volumes:
  app_data:

services:
  # ── Frontend App ──────────────────────────────
  frontend:
    image: nginx:alpine
    volumes:
      - ./frontend/dist:/usr/share/nginx/html:ro
    networks:
      - tunnel_net
    restart: unless-stopped

  # ── Backend API ───────────────────────────────
  backend:
    image: your-backend-image:latest
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgres://user:pass@db:5432/mydb
    networks:
      - tunnel_net
    depends_on:
      - db
    restart: unless-stopped

  # ── Database ──────────────────────────────────
  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=mydb
    volumes:
      - app_data:/var/lib/postgresql/data
    networks:
      - tunnel_net
    restart: unless-stopped
    # Không expose ra ngoài — chỉ internal

  # ── Cloudflare Tunnel ─────────────────────────
  cloudflared:
    image: cloudflare/cloudflared:latest
    restart: unless-stopped
    command: tunnel --no-autoupdate run
    environment:
      - TUNNEL_TOKEN=${TUNNEL_TOKEN}
    networks:
      - tunnel_net
    depends_on:
      - frontend
      - backend
```

### 9.2 File .env

```bash
# .env (KHÔNG commit lên Git)
TUNNEL_TOKEN=eyJhIjoiMTIz...
```

### 9.3 Cấu Hình Tunnel cho Stack Trên

Tạo config trên Cloudflare Dashboard (nếu dùng TUNNEL_TOKEN) hoặc file `config.yml`:

```yaml
ingress:
  - hostname: yourdomain.com
    service: http://frontend:80

  - hostname: api.yourdomain.com
    service: http://backend:8080

  - service: http_status:404
```

### 9.4 Khởi Động

```bash
# Copy file env
cp .env.example .env
# Điền TUNNEL_TOKEN vào .env

# Khởi động toàn bộ stack
docker compose up -d

# Kiểm tra log cloudflared
docker compose logs -f cloudflared
```

<div style="break-after: page;"></div>

---

## 10. So Sánh với Các Giải Pháp Khác

| Tiêu chí | Cloudflare Tunnel | ngrok (Free) | localtunnel | Tailscale |
|----------|:-----------------:|:------------:|:-----------:|:---------:|
| **Chi phí** | $0 (+ domain ~$2) | $0 | $0 | $0 |
| **URL cố định** | ✅ Domain riêng | ❌ Random URL | ❌ Random URL | ✅ |
| **Không reset** | ✅ | ❌ Sau mỗi session | ❌ | ✅ |
| **SSL tự động** | ✅ | ✅ | ✅ | ✅ |
| **Domain riêng** | ✅ | ❌ (cần trả phí) | ❌ | ❌ |
| **Bandwidth** | Không giới hạn | Giới hạn | Giới hạn | Không giới hạn |
| **DDoS protection** | ✅ | ❌ | ❌ | N/A |
| **Phù hợp demo** | ✅✅✅ | ⚠️ | ⚠️ | ✅ |
| **Docker support** | ✅ Native | ✅ | ✅ | ✅ |
| **Độ phức tạp setup** | Trung bình | Thấp | Thấp | Thấp |

> **Kết luận so sánh:** Cloudflare Tunnel vượt trội ở URL cố định với domain riêng và tính ổn định — hai yếu tố quan trọng nhất cho demo chuyên nghiệp.

<div style="break-after: page;"></div>

---

## 11. Kết Luận & Khuyến Nghị

### Tóm Tắt

Cloudflare Tunnel là giải pháp **tối ưu nhất** để public homeserver Docker cho mục đích demo với các lý do:

1. **Chi phí gần như bằng 0** — chỉ tốn $1–5/năm cho domain
2. **Không cần cấu hình network phức tạp** — không mở port, không cần static IP
3. **URL cố định và chuyên nghiệp** — dùng domain riêng, không phải URL ngẫu nhiên
4. **Bảo mật tốt** — SSL tự động, DDoS protection, không expose port
5. **Phù hợp scale** — từ 1 service đến nhiều service chỉ cần thêm rule

### Khuyến Nghị Triển Khai

```
Mua domain rẻ (.xyz, .click)
    ↓
Thêm vào Cloudflare (đổi nameserver)
    ↓
Tạo tunnel trên Zero Trust Dashboard
    ↓
Thêm cloudflared container vào docker-compose
    ↓
Cấu hình ingress rules cho từng service
    ↓
docker compose up -d → Demo sẵn sàng
```

### Thời Gian Setup Ước Tính

| Bước | Thời gian |
|------|----------|
| Mua domain + đổi nameserver | 10–30 phút (chờ propagate) |
| Cài cloudflared + tạo tunnel | 5–10 phút |
| Cấu hình docker-compose | 10–15 phút |
| Test và verify | 5–10 phút |
| **Tổng** | **~30–60 phút** |

---

*Báo cáo được soạn thảo phục vụ mục đích triển khai demo nội bộ. Các thông tin về giá có thể thay đổi theo thời điểm.*
