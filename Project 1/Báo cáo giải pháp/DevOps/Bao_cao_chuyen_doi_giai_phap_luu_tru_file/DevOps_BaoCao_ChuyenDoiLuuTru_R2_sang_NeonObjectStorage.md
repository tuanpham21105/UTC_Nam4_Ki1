# BÁO CÁO CHUYỂN ĐỔI GIẢI PHÁP LƯU TRỮ FILE
## Từ Cloudflare R2 sang Neon Object Storage
Hệ thống quản lý bài tập và chấm chữa bài tiếng Anh thông minh

---

## 1. Bối cảnh

Trước đây, báo cáo so sánh giải pháp lưu trữ file đã chọn **Cloudflare R2** làm object storage cho hệ thống, với lý do chi phí ban đầu thấp, tương thích S3 và khả năng mở rộng cao.

Tuy nhiên, sau khi tìm hiểu thêm về **Neon Object Storage** — dịch vụ object storage S3-compatible tích hợp sẵn trong nền tảng Neon (đang được sử dụng làm database cho hệ thống) — nhóm quyết định chuyển đổi sang giải pháp này. Báo cáo dưới đây trình bày lý do chuyển đổi, so sánh hai giải pháp và phương án triển khai cụ thể.

---

## 2. Lý do chuyển đổi sang Neon Object Storage

### 2.1. Miễn phí trong giai đoạn hiện tại
Neon Object Storage đang ở giai đoạn **GA (Generally Available)** với mức giá rất thấp và miễn phí trong thời gian beta vừa kết thúc. Ở quy mô demo và prototype, chi phí thực tế gần như bằng 0 — phù hợp với giai đoạn xây dựng và trình bày hệ thống.

### 2.2. Tập trung database và storage trên cùng một nền tảng
Hệ thống đã sử dụng **Neon Postgres** làm database chính. Việc đưa object storage về cùng nền tảng giúp:
- Một tài khoản, một hóa đơn, một bộ credential.
- Một CLI duy nhất (`neon`) quản lý cả database lẫn storage.
- Không phải quản lý thêm tài khoản Cloudflare riêng biệt.

### 2.3. Branch-aware storage — file và database luôn đồng bộ
Tính năng đặc trưng của Neon Object Storage là **branching**: khi tạo một branch Postgres, các bucket object storage cũng được fork theo cùng `branch_id`. File và dữ liệu database luôn nhất quán với nhau trên từng môi trường (dev, staging, production, PR preview).

### 2.4. Tương thích S3 — dễ chuyển đổi
Neon Object Storage triển khai đúng giao thức S3. Toàn bộ code sử dụng AWS SDK, boto3 hoặc AWS CLI đều hoạt động mà không cần thay đổi logic, chỉ cần đổi endpoint và credential. Nếu sau này cần chuyển sang R2, S3 hay B2, chi phí migration rất thấp.

### 2.5. Đơn giản để bắt đầu
Chỉ cần khai báo bucket trong file `neon.ts` và chạy `neon deploy` — Neon tự tạo bucket và ghi credential vào `.env.local`. Không cần đăng nhập thêm tài khoản, không cần cấu hình riêng phần storage.

---

## 3. So sánh Cloudflare R2 và Neon Object Storage

| Tiêu chí | Cloudflare R2 | Neon Object Storage |
|---|---|---|
| Chi phí ban đầu | Miễn phí ở quy mô nhỏ | Miễn phí / rất thấp ở giai đoạn hiện tại |
| S3-compatible | Có | Có (giao thức S3 chuẩn) |
| Tích hợp database | Không — provider riêng biệt | Có — cùng nền tảng với Neon Postgres |
| Branch-aware | Không | Có — storage branch cùng Postgres |
| Quản lý credential | Tài khoản Cloudflare riêng | Cùng credential với Neon |
| Egress miễn phí | Có | Theo chính sách Neon |
| Độ phức tạp thiết lập | Thấp | Rất thấp (khai báo trong neon.ts) |
| Phù hợp demo/prototype | Tốt | Rất tốt |
| Khả năng mở rộng | Rất cao | Cao (đang mở rộng) |
| Availability | Toàn cầu | Hiện tại: us-east-2 |

---

## 4. Hạn chế cần lưu ý

- **Region giới hạn**: Neon Object Storage hiện chỉ khả dụng trên project mới tại region `us-east-2`. Nếu yêu cầu region khác hoặc đa vùng trong tương lai, cần đánh giá lại.
- **Sản phẩm còn mới**: Neon Object Storage mới GA gần đây, hệ sinh thái và tài liệu đang tiếp tục phát triển.
- **Chưa phù hợp nếu không dùng Neon Postgres**: Lợi thế lớn nhất (branching + cùng nền tảng) chỉ có ý nghĩa khi hệ thống đã dùng Neon làm database.

Với hệ thống hiện tại đang sử dụng Neon Postgres, các hạn chế trên không ảnh hưởng đáng kể.

---

## 5. Kiến trúc lưu trữ sau chuyển đổi

Kiến trúc tổng thể không thay đổi so với phương án ban đầu. Spring Boot vẫn xử lý nghiệp vụ và tạo presigned URL; chỉ thay endpoint storage từ Cloudflare R2 sang Neon Object Storage.

**Luồng upload:**
```
Client → Spring Boot → tạo presigned URL (Neon S3 endpoint) → Client upload trực tiếp lên Neon Object Storage
```

**Luồng download:**
```
Client → Spring Boot → tạo presigned GET URL → Client tải file trực tiếp từ Neon Object Storage
```

**Database chỉ lưu metadata:**

| Trường | Mô tả |
|---|---|
| `file_key` | Key của object trên Neon (ví dụ: `submissions/2026/08/assignment-123/student-456/speaking.mp3`) |
| `file_name` | Tên file gốc |
| `content_type` | MIME type (audio/mpeg, application/pdf, ...) |
| `file_size` | Kích thước file (byte) |
| `bucket_name` | Tên bucket trên Neon |
| `uploaded_by` | ID người nộp |
| `uploaded_at` | Thời gian upload |

---

## 6. Cấu hình Neon Object Storage

### 6.1. Khai báo bucket trong `neon.ts`

```ts
import { defineConfig } from '@neon/config/v1';

export default defineConfig({
  preview: {
    buckets: {
      'submissions': {},               // private — file bài nộp của học sinh
      'assignments': {},               // private — file đề bài của giáo viên
      'public-assets': { access: 'public_read' }, // public — tài liệu tham khảo công khai
    },
  },
});
```

Sau khi chạy `neon deploy`, Neon tự tạo bucket và ghi các biến môi trường AWS vào `.env.local`:

```env
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_ENDPOINT_URL_S3=https://<project-id>.s3.us-east-2.neon.tech
AWS_REGION=us-east-2
```

### 6.2. Cấu hình Spring Boot

Không thay đổi dependency — vẫn dùng AWS SDK for Java. Chỉ cập nhật `application.properties`:

```properties
# Neon Object Storage (S3-compatible)
cloud.aws.credentials.access-key=${AWS_ACCESS_KEY_ID}
cloud.aws.credentials.secret-key=${AWS_SECRET_ACCESS_KEY}
cloud.aws.s3.endpoint=${AWS_ENDPOINT_URL_S3}
cloud.aws.region.static=us-east-2

# Bucket names
storage.bucket.submissions=submissions
storage.bucket.assignments=assignments
storage.bucket.public-assets=public-assets
```

### 6.3. Ví dụ tạo presigned URL trong Spring Boot

```java
@Service
public class NeonStorageService {

    private final S3Presigner presigner;

    public String generateUploadUrl(String bucket, String key, String contentType) {
        PutObjectRequest objectRequest = PutObjectRequest.builder()
            .bucket(bucket)
            .key(key)
            .contentType(contentType)
            .build();

        PutObjectPresignRequest presignRequest = PutObjectPresignRequest.builder()
            .signatureDuration(Duration.ofMinutes(15))
            .putObjectRequest(objectRequest)
            .build();

        return presigner.presignPutObject(presignRequest).url().toString();
    }

    public String generateDownloadUrl(String bucket, String key) {
        GetObjectRequest objectRequest = GetObjectRequest.builder()
            .bucket(bucket)
            .key(key)
            .build();

        GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
            .signatureDuration(Duration.ofMinutes(60))
            .getObjectRequest(objectRequest)
            .build();

        return presigner.presignGetObject(presignRequest).url().toString();
    }
}
```

---

## 7. Chiến lược đặt tên key (object key convention)

Để dễ quản lý và tra cứu, key của object nên theo cấu trúc:

```
{loai-file}/{nam}/{thang}/{assignment-id}/{student-id}/{ten-file}
```

Ví dụ:
```
submissions/2026/09/assignment-42/student-101/speaking.mp3
submissions/2026/09/assignment-42/student-101/writing.pdf
assignments/2026/09/assignment-42/instructions.pdf
```

---

## 8. Kế hoạch triển khai

| Bước | Nội dung |
|---|---|
| 1 | Tạo Neon project mới tại region `us-east-2` (nếu chưa có) |
| 2 | Khai báo bucket trong `neon.ts`, chạy `neon deploy` |
| 3 | Cập nhật biến môi trường trong VPS và môi trường CI/CD |
| 4 | Cập nhật `application.properties` trong Spring Boot |
| 5 | Kiểm thử upload/download với AWS SDK trỏ vào Neon endpoint |
| 6 | Kiểm thử presigned URL upload từ client (frontend/mobile) |
| 7 | Deploy lên môi trường staging, kiểm tra toàn luồng |
| 8 | Triển khai production |

---

## 9. Kiến trúc tổng quát sau chuyển đổi

```text
Frontend / Mobile / Client
        ↓
Spring Boot API trên VPS
  ├── Authentication / Authorization
  ├── Assignment / Submission / Grading
  ├── File metadata → Neon Postgres
  └── Tạo Presigned URL (S3-compatible)
        ↓
Neon Object Storage (us-east-2)
  ├── Bucket: submissions  (MP3, WAV, PDF, DOCX — bài nộp học sinh)
  ├── Bucket: assignments  (PDF, TXT, DOCX — đề bài giáo viên)
  └── Bucket: public-assets (tài liệu tham khảo công khai)

[Cùng nền tảng Neon]
  ├── Neon Postgres  — metadata file, dữ liệu nghiệp vụ
  └── Neon Object Storage — binary file
```

---

## 10. Kết luận

Việc chuyển đổi từ Cloudflare R2 sang Neon Object Storage phù hợp với giai đoạn phát triển hiện tại của hệ thống vì các lý do sau:

- **Miễn phí và chi phí rất thấp** ở quy mô demo, phù hợp để trình bày sản phẩm.
- **Tập trung quản lý**: database và storage trên cùng một nền tảng, giảm số lượng tài khoản và credential cần quản lý.
- **Tương thích S3**: không thay đổi logic ứng dụng, chỉ đổi endpoint. Có thể chuyển sang R2, S3 hay B2 bất kỳ lúc nào nếu cần với chi phí migration thấp.
- **Đơn giản để bắt đầu**: vài dòng cấu hình trong `neon.ts` là đủ để có bucket hoạt động.
- **Branch-aware**: file và database đồng bộ theo từng branch — hữu ích khi cần môi trường test hoặc preview độc lập.

Khi hệ thống phát triển lên quy mô lớn hơn hoặc có yêu cầu đa region, nhóm sẽ đánh giá lại và có thể chuyển sang Cloudflare R2 hoặc Amazon S3 mà không cần thay đổi kiến trúc đáng kể, nhờ tính tương thích S3 của toàn bộ stack.
