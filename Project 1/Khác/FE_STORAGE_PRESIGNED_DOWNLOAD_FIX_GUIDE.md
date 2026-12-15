# HƯỚNG DẪN KHẮC PHỤC TRIỆT ĐỂ LỖI TRUY CẬP TỆP S3/MINIO TRÊN FRONTEND (MIGRATION SANG PRESIGNED DOWNLOAD URL)

> **Mã công việc liên quan**: `[FE-50]`, `[BUG-21]`, `[OPS-37]`, `[FE-AUDIO-S3-AUDIT]`  
> **Tài liệu tham chiếu**:
> - [`docs/features/FE_WRITING_FILE_DISPLAY_AND_STORAGE_ACCESS_AUDIT.md`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/docs/features/FE_WRITING_FILE_DISPLAY_AND_STORAGE_ACCESS_AUDIT.md)
> - [`docs/features/S3_PRIVATE_BUCKET_SPEAKING_AUDIO_AUDIT.md`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/docs/features/S3_PRIVATE_BUCKET_SPEAKING_AUDIO_AUDIT.md)
> - [`production_artifacts/be_to_fe/PRESIGNED_URL_MIGRATION_GUIDE.md`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/production_artifacts/be_to_fe/PRESIGNED_URL_MIGRATION_GUIDE.md)

---

## 1. TỔNG QUAN VẤN ĐỀ & BẢN CHẤT KỸ THUẬT

### 1.1. Hiện trạng lỗi
Hiện tại, khi người dùng thực hiện:
- Bấm **"Xem"** hoặc **"Tải xuống"** tệp bài nộp Writing của học sinh trên trang chấm bài của Giáo viên (`TeacherSubmissionDetails.tsx`).
- Nghe lại tệp âm thanh Speaking của học sinh trên trang giáo viên hoặc trang kết quả học sinh (`StudentSubmissionResult.tsx`).

Trình duyệt gửi trực tiếp yêu cầu GET tới:
```http
GET http://localhost:5173/s3-upload/englishhub-dev/submissions/{submissionId}/module-{moduleId}/essay.pdf
```
Và nhận về phản hồi lỗi từ MinIO:
```xml
<Error>
    <Code>AccessDenied</Code>
    <Message>Access Denied.</Message>
</Error>
```

### 1.2. Nguyên nhân cốt lõi
1. **Bucket ở chế độ Private (`mc anonymous set none` theo OPS-37)**:
   Kho lưu trữ MinIO/S3 hiện tại đã được chuyển sang chế độ bảo mật riêng tư hoàn toàn. Mọi yêu cầu đọc/ghi bắt buộc phải mang chữ ký mật mã AWS HMAC-SHA256 (`?X-Amz-Signature=...`). Yêu cầu tĩnh trần từ FE không có chữ ký nên bị MinIO chặn ngay lập tức với mã lỗi HTTP 403.
2. **Vite Dev Proxy `/s3-upload` là giải pháp tạm thời (Chết trên Production)**:
   Đường dẫn `/s3-upload` chỉ tồn tại trong `frontend/vite.config.ts` để forward request lúc chạy `npm run dev`. Khi đóng gói Docker/Production (chạy qua Nginx hoặc CDN), đường dẫn `/s3-upload` sẽ bị **HTTP 404 Not Found**.
3. **Frontend sử dụng hàm tiện ích cũ đồng bộ**:
   FE đang gọi `resolveAudioUrl(storageKey)` / `resolveStorageUrl(storageKey)` để tự ghép chuỗi `/s3-upload/englishhub-dev/...` nhằm tránh phải xử lý bất đồng bộ (async API call).

---

## 2. KIẾN TRÚC CHUẨN CẦN ÁP DỤNG

### 2.1. Luồng dữ liệu chuẩn (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor User as Giáo viên / Học sinh
    participant FE as Frontend (React Component)
    participant BE as Backend (/api/v1/submission-modules/...)
    participant S3 as MinIO / AWS S3 (Private Bucket)

    User->>FE: Bấm "Xem" hoặc "Tải xuống" / Mở bài Speaking
    FE->>BE: GET /api/v1/submission-modules/{id}/document-download-url?mode=preview|download<br/>(Kèm Header Authorization: Bearer JWT)
    Note over BE: 1. Kiểm tra JWT token<br/>2. Kiểm tra RBAC (verifyReadAccess)<br/>3. Ký AWS Presigned URL (TTL 15 phút)
    BE-->>FE: Trả về: { downloadUrl: "http://minio:9000/englishhub-dev/...?X-Amz-Signature=...", fileName: "bai_lam.pdf" }
    Note over FE: normalizeStorageUrl(downloadUrl)<br/>(Chuyển sang /s3-upload giữ nguyên toàn bộ query chữ ký nếu ở dev local)
    FE->>S3: GET downloadUrl (Mang đầy đủ query X-Amz-Signature)
    S3-->>FE: 200 OK (Truyền luồng dữ liệu nhị phân: File PDF/Word/Audio)
```

### 2.2. Các Endpoint Backend đã hỗ trợ sẵn

| Thao tác | Endpoint Backend | Tham số | Mục đích |
| :--- | :--- | :--- | :--- |
| **Xem tệp tài liệu** | `GET /api/v1/submission-modules/{id}/document-download-url` | `?mode=preview` | Trả về Presigned URL xem trực tiếp (Header `Content-Disposition: inline`). |
| **Tải về tệp tài liệu** | `GET /api/v1/submission-modules/{id}/document-download-url` | `?mode=download` | Trả về Presigned URL tải về kèm tên gốc học viên nộp (`Content-Disposition: attachment; filename="..."`). |
| **Nghe/Tải audio** | `GET /api/v1/submission-modules/{id}/audio-download-url` | Không | Trả về Presigned URL phát luồng âm thanh bài Speaking. |

---

## 3. HƯỚNG DẪN CÁC BƯỚC CODE SỬA ĐỔI CHI TIẾT

### 3.1. Sửa `TeacherSubmissionDetails.tsx` (Trang chấm bài của Giáo viên)

#### Bước 1: Xóa alias cũ
Tại đầu file [`frontend/src/pages/TeacherSubmissionDetails.tsx`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/frontend/src/pages/TeacherSubmissionDetails.tsx):
```typescript
// ❌ XÓA HOẶC KHÔNG SỬ DỤNG DÒNG NÀY:
// const resolveStorageUrl = resolveAudioUrl;
```

#### Bước 2: Thêm State quản lý tải Presigned Audio URL
Thay vì tính `audioUrl` đồng bộ bằng `resolveAudioUrl(audioStorageKey)`, sử dụng `useEffect` bất đồng bộ:

```typescript
// ✅ THAY THẾ:
// const audioUrl = audioStorageKey ? resolveAudioUrl(audioStorageKey) : null;

// BẰNG CƠ CHẾ NẠP BẤT ĐỒNG BỘ CÓ CHỮ KÝ:
const [presignedAudioUrl, setPresignedAudioUrl] = useState<string | null>(null);
const [isAudioLoading, setIsAudioLoading] = useState<boolean>(false);

useEffect(() => {
  let isMounted = true;
  const currentModuleId = activeModule?.id;
  
  // Chỉ nạp khi là module Speaking và có file âm thanh
  if (!isSpeaking || !currentModuleId || !audioStorageKey) {
    setPresignedAudioUrl(null);
    return;
  }

  setIsAudioLoading(true);
  submissionService
    .getAudioDownloadUrl(currentModuleId)
    .then((res) => {
      if (isMounted && res.downloadUrl) {
        setPresignedAudioUrl(res.downloadUrl);
      }
    })
    .catch((err) => {
      console.error('Không thể lấy liên kết âm thanh bài nói:', err);
      if (isMounted) {
        setPresignedAudioUrl(null);
        showToast(isVi ? 'Không thể nạp tệp âm thanh bài nói.' : 'Failed to load speaking audio.');
      }
    })
    .finally(() => {
      if (isMounted) setIsAudioLoading(false);
    });

  return () => {
    isMounted = false;
  };
}, [activeModule?.id, isSpeaking, audioStorageKey]);
```

#### Bước 3: Sửa `handleViewDocument` và `handleDownloadDocument`
Thay thế toàn bộ logic cũ trong [`TeacherSubmissionDetails.tsx#L166-L185`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/frontend/src/pages/TeacherSubmissionDetails.tsx#L166-L185):

```typescript
// ❌ CODE CŨ (GÂY LỖI 403):
// const handleViewDocument = (storageKey: string) => {
//   const url = resolveStorageUrl(storageKey);
//   if (!url) return;
//   window.open(url, '_blank', 'noopener,noreferrer');
// };
// const handleDownloadDocument = (storageKey: string) => { ... }

// ✅ CODE MỚI CHUẨN XÁC:
const [isDocumentActionLoading, setIsDocumentActionLoading] = useState(false);

const handleViewDocument = async () => {
  const moduleId = activeModule?.id;
  if (!moduleId) return;

  try {
    setIsDocumentActionLoading(true);
    showToast(isVi ? 'Đang chuẩn bị xem tài liệu...' : 'Opening document...');
    const res = await submissionService.getDocumentDownloadUrl(moduleId, 'preview');
    if (res.downloadUrl) {
      window.open(res.downloadUrl, '_blank', 'noopener,noreferrer');
    }
  } catch (error) {
    console.error('Lỗi lấy liên kết xem tài liệu:', error);
    showToast(isVi ? 'Không thể mở tài liệu bài làm.' : 'Unable to view submission document.');
  } finally {
    setIsDocumentActionLoading(false);
  }
};

const handleDownloadDocument = async () => {
  const moduleId = activeModule?.id;
  if (!moduleId) return;

  try {
    setIsDocumentActionLoading(true);
    showToast(isVi ? 'Đang tạo liên kết tải tài liệu...' : 'Preparing download...');
    const res = await submissionService.getDocumentDownloadUrl(moduleId, 'download');
    if (!res.downloadUrl) return;

    const link = document.createElement('a');
    link.href = res.downloadUrl;
    link.download = res.fileName || 'bai-lam.pdf';
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  } catch (error) {
    console.error('Lỗi tải tài liệu bài làm:', error);
    showToast(isVi ? 'Không thể tải xuống tài liệu bài làm.' : 'Unable to download submission document.');
  } finally {
    setIsDocumentActionLoading(false);
  }
};
```

#### Bước 4: Cập nhật hàm gọi component `FileItem`
Tại [`TeacherSubmissionDetails.tsx#L1678-L1687`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/frontend/src/pages/TeacherSubmissionDetails.tsx#L1678-L1687):

```tsx
<FileItem
  key={ans.id}
  name={fileName}
  extension={extension}
  size={isVi ? 'Tệp bài làm' : 'Submission file'}
  details={t('submissionDetails.submittedOn')}
  onView={handleViewDocument}
  onDownload={handleDownloadDocument}
/>
```

---

### 3.2. Sửa `StudentSubmissionResult.tsx` (Trang kết quả của Học viên)

#### Bước 1: Nạp Presigned URL cho bài nói (Speaking)
Tương tự như giáo viên, thay thế `resolveAudioUrl(audioStorageKey)` bằng `submissionService.getAudioDownloadUrl(selectedModuleId)`.

```typescript
const [speakingPresignedUrl, setSpeakingPresignedUrl] = useState<string | null>(null);

useEffect(() => {
  let isMounted = true;
  if (selectedSkill !== 'SPEAKING' || !selectedModuleId || !audioStorageKey) {
    setSpeakingPresignedUrl(null);
    return;
  }

  submissionService
    .getAudioDownloadUrl(selectedModuleId)
    .then((res) => {
      if (isMounted) setSpeakingPresignedUrl(res.downloadUrl);
    })
    .catch((err) => {
      console.error('Lỗi nạp audio bài làm của học sinh:', err);
      if (isMounted) setSpeakingPresignedUrl(null);
    });

  return () => {
    isMounted = false;
  };
}, [selectedSkill, selectedModuleId, audioStorageKey]);
```

#### Bước 2: Bổ sung nút Tải/Xem file bài nộp Writing của học sinh
Tại [`StudentSubmissionResult.tsx#L953-L958`](file:///home/tuan-pham/Documents/School_Projects/EnglishHub/frontend/src/pages/StudentSubmissionResult.tsx#L953-L958), thay vì chỉ hiển thị chuỗi tĩnh `attachedDocKey`, cung cấp nút bấm tương tác:

```tsx
{attachedDocKey ? (
  <div className="result-doc-card">
    <File size={36} className="result-doc-icon" />
    <div className="result-doc-title">{t('studentResult.attachedSubmissionFile')}</div>
    <div className="result-doc-name">{displayOriginalFileName}</div>
    <div className="result-doc-actions flex gap-8 mt-12">
      <Button
        variant="secondary"
        size="sm"
        onClick={() => handleStudentViewDocument(selectedModuleId!)}
      >
        <Eye size={14} className="mr-4" /> Xem tệp
      </Button>
      <Button
        variant="primary"
        size="sm"
        onClick={() => handleStudentDownloadDocument(selectedModuleId!)}
      >
        <Download size={14} className="mr-4" /> Tải về
      </Button>
    </div>
  </div>
) : ( ... )}
```

---

## 4. QUY TRÌNH KIỂM THỬ & XÁC MINH (VERIFICATION)

Sau khi hoàn tất chỉnh sửa mã nguồn, thực hiện kiểm tra theo checklist sau:

### 4.1. Chạy Unit Test Frontend
```bash
npm --prefix frontend run test -- submission.service.test.ts
npm --prefix frontend run test -- TeacherSubmissionDetails.test.tsx
```
Đảm bảo tất cả các bài test đều vượt qua 100%.

### 4.2. Kiểm tra thực tế trên trình duyệt (E2E Manual Test)

1. **Kiểm tra chức năng Xem bài nộp Writing (PDF/Word)**:
   - Đăng nhập tài khoản Giáo viên (`teacher1` / mật khẩu hợp lệ).
   - Mở bài nộp của học sinh có nộp file PDF đính kèm.
   - Bấm nút **"Xem"**:
     - Mở tab mới.
     - URL trên tab mới có dạng: `http://localhost:5173/s3-upload/englishhub-dev/submissions/...?...&X-Amz-Signature=...`.
     - File PDF hiển thị bình thường trong trình đọc PDF của trình duyệt, **hoàn toàn không còn thông báo `<Code>AccessDenied</Code>`**.
   - Bấm nút **"Tải xuống"**:
     - Trình duyệt tải file về máy.
     - Tên file tải về đúng tên gốc học sinh đã nộp (ví dụ `IELTS_Task_2.pdf`), không bị đổi thành `essay.pdf`.

2. **Kiểm tra phát âm thanh bài Nói (Speaking)**:
   - Mở bài tập Speaking của học sinh đã nộp file ghi âm.
   - Trình phát âm thanh hiển thị waveform / thanh audio controls.
   - Bấm Play: Âm thanh phát mượt mà, không gặp lỗi `MEDIA_ELEMENT_ERROR: 403 Forbidden`.

3. **Kiểm tra Network Tab trên DevTools**:
   - Trước khi file được tải, thấy 1 request HTTP:
     ```http
     GET /api/v1/submission-modules/{id}/document-download-url?mode=download
     Status: 200 OK
     ```
   - Sau đó mới có request tải file từ S3 với đầy đủ chữ ký query.
