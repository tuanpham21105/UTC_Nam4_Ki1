# Hướng Dẫn Thực Chiến Sử Dụng 1 Domain Duy Nhất: `hotung9108.me` Cho Toàn Bộ Hệ Thống

Tài liệu này giải thích cụ thể cách tận dụng **chỉ 1 tên miền duy nhất `hotung9108.me`** bạn đã có từ Namecheap để tạo ra đầy đủ 4 hệ thống riêng biệt (Frontend & Backend cho cả Production và Staging, kèm Swagger UI cho Tester) mà không tốn thêm một xu nào.

---

## 1. Giải Thích Bản Chất: 1 Domain `hotung9108.me` Dùng Thế Nào?

> [!TIP]
> **Quy tắc cơ bản của Internet**: Tên miền gốc `hotung9108.me` giống như một mảnh đất lớn. Trên mảnh đất đó, bạn được phép cất **bao nhiêu ngôi nhà con (Subdomain) tùy thích** hoàn toàn miễn phí chỉ bằng cách thêm tiền tố phía trước!

Chỉ với 1 domain `hotung9108.me`, hệ thống EnglishHub của bạn sẽ được chia thành:

| Dịch Vụ | Tên Miền Con (Subdomain) | Mục Đích Thực Tế | Nơi Chạy |
| :--- | :--- | :--- | :--- |
| **Frontend Production** | `https://hotung9108.me` hoặc `https://app.hotung9108.me` | Web chính thức cho học sinh, giáo viên dùng | Vercel Edge |
| **Backend Production** | `https://api.hotung9108.me` | API cấp dữ liệu cho web chính thức | Máy chủ (Port 8080) |
| **Swagger UI Prod** | `https://api.hotung9108.me/swagger-ui/index.html` | Xem danh sách API bản chính | Máy chủ (Port 8080) |
| **Frontend Staging** | `https://staging.hotung9108.me` | Web thử nghiệm tính năng mới | Vercel Staging |
| **Backend Staging** | `https://api-staging.hotung9108.me` | API cấp dữ liệu cho web thử nghiệm | Máy chủ (Port 8082) |
| **Swagger UI Staging** | `https://api-staging.hotung9108.me/swagger-ui/index.html` | **Link gửi cho Tester vào test API** | Máy chủ (Port 8082) |

---

## 2. Hướng Dẫn Cấu Hình Từng Bước Thực Tế Cho `hotung9108.me`

### Bước 1: Thêm `hotung9108.me` Vào Cloudflare & Đổi Nameservers Trên Namecheap

1. Đăng nhập [Cloudflare Dashboard](https://dash.cloudflare.com/) ➔ Bấm **Add a site**.
2. Nhập chính xác: `hotung9108.me` ➔ Bấm **Continue**.
3. Cuộn xuống dưới chọn gói **Free (0$)** ➔ Bấm **Continue**.
4. Cloudflare sẽ quét bản ghi và đưa ra **2 địa chỉ Nameservers**, ví dụ:
   - `ns1.cloudflare.com` (hoặc tên tương tự như `alan.ns.cloudflare.com`)
   - `ns2.cloudflare.com` (hoặc tên tương tự như `zoe.ns.cloudflare.com`)
5. Mở tab mới vào [Namecheap Dashboard](https://ap.www.namecheap.com/):
   - Vào **Domain List** ➔ Tìm dòng `hotung9108.me` ➔ Bấm nút **Manage**.
   - Tại mục **Nameservers**: Chọn **Custom DNS**.
   - Dán 2 địa chỉ Nameserver Cloudflare vừa cấp vào 2 dòng.
   - Bấm **dấu tích màu xanh (Save)**.
6. Quay lại Cloudflare bấm **Check nameservers now**. Trạng thái domain sẽ chuyển sang **Active** (Xanh lá).

---

### Bước 2: Tạo Cloudflare Tunnel & Cấu Hình Định Tuyến Cho Backend

1. Truy cập trang [Cloudflare Zero Trust](https://one.dash.cloudflare.com/).
2. Chọn menu **Networks** ➔ **Tunnels** ➔ Bấm **Create a tunnel**.
3. Chọn **Cloudflared** ➔ Đặt tên là `englishhub-tunnel` ➔ Bấm **Save tunnel**.
4. Tại bước cài đặt connector, chọn tab **Docker**:
   - Copy lại đoạn chuỗi Token dài phía sau `--token` (bắt đầu bằng `eyJhIjoi...`).
   - Đây chính là `CLOUDFLARE_TUNNEL_TOKEN`.
5. Chuyển sang tab **Public Hostname** (trong cấu hình Tunnel):

#### Thêm Hostname 1 (Cho Backend Production):
- **Subdomain**: `api`
- **Domain**: chọn `hotung9108.me`
- ➔ Tên miền tạo ra: `api.hotung9108.me`
- **Type**: `HTTP`
- **URL**: `localhost:8080` (hoặc `englishhub-backend-prod:8080`)
- Bấm **Save hostname**.

#### Thêm Hostname 2 (Cho Backend Staging & Tester):
- Bấm **Add a public hostname**
- **Subdomain**: `api-staging`
- **Domain**: chọn `hotung9108.me`
- ➔ Tên miền tạo ra: `api-staging.hotung9108.me`
- **Type**: `HTTP`
- **URL**: `localhost:8082` (cổng staging)
- Bấm **Save hostname**.

---

### Bước 3: Cấu Hình File `.env` Trên Máy Chủ Của Bạn

Để hai phiên bản Prod và Staging cùng chạy trên 1 máy tính mà không xung đột cổng:

1. **Trên thư mục Production (`/home/$USER/englishhub/.env`)**:
   ```env
   BACKEND_PORT=8080
   CLOUDFLARE_TUNNEL_TOKEN=eyJhIjoi... (Token từ Bước 2)
   CORS_ALLOWED_ORIGINS=https://hotung9108.me,https://app.hotung9108.me,https://api.hotung9108.me
   ```
2. **Trên thư mục Staging (`/home/$USER/englishhub-dev/.env`)**:
   ```env
   BACKEND_PORT=8082
   CORS_ALLOWED_ORIGINS=https://staging.hotung9108.me,https://api-staging.hotung9108.me
   ```

Khi bạn chạy docker compose:
```bash
# Ở thư mục production: khởi động cả backend prod và tunnel
docker compose -f docker-compose.prod.yml --profile cloudflare up -d

# Ở thư mục staging: chỉ khởi động backend staging cổng 8082
docker compose -f docker-compose.prod.yml up -d
```
*(Lưu ý: Chỉ cần 1 container tunnel chạy ở bản Prod là nó đã tự động chuyển tiếp cả `api.hotung9108.me` vào cổng 8080 và `api-staging.hotung9108.me` vào cổng 8082).*

---

### Bước 4: Cấu Hình Vercel Cho Frontend

1. **Frontend Production**:
   - Trong Vercel: Vào Project Frontend Prod ➔ **Settings** ➔ **Domains** ➔ Thêm `app.hotung9108.me` (hoặc `hotung9108.me`).
   - Vào **Environment Variables** ➔ Đặt:
     ```env
     VITE_API_BASE_URL=https://api.hotung9108.me/api/v1
     ```
2. **Frontend Staging**:
   - Trong Vercel: Vào Project Frontend Staging ➔ **Settings** ➔ **Domains** ➔ Thêm `staging.hotung9108.me`.
   - Vào **Environment Variables** ➔ Đặt:
     ```env
     VITE_API_BASE_URL=https://api-staging.hotung9108.me/api/v1
     ```
3. **Thêm 2 bản ghi trên Cloudflare DNS** ([dash.cloudflare.com](https://dash.cloudflare.com/) ➔ `hotung9108.me` ➔ **DNS** ➔ **Records**):
   - Bản ghi 1: Type `CNAME` | Name `app` | Target `cname.vercel-dns.com` | Proxy status: **DNS Only** (icon đám mây màu xám)
   - Bản ghi 2: Type `CNAME` | Name `staging` | Target `cname.vercel-dns.com` | Proxy status: **DNS Only** (icon đám mây màu xám)

---

## 3. Đường Link Bàn Giao Cho Tester

Sau khi thiết lập xong, bạn có thể gửi ngay cho Tester:

> **Link Swagger UI Staging**:  
> 🔗 `https://api-staging.hotung9108.me/swagger-ui/index.html`

Tester chỉ cần click vào link là sẽ thấy toàn bộ các API của hệ thống EnglishHub, có thể bấm "Try it out" để kiểm thử trực tiếp!
