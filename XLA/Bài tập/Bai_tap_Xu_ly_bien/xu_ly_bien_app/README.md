# Edge Detection App 🔍

Ứng dụng dò biên ảnh với 4 thuật toán: **Prewitt · Roberts · Sobel · Laplacian**  
Viết bằng Python + PyQt5 + OpenCV. Chạy được trên **Windows, macOS, Linux**.

---

## 📦 Yêu cầu hệ thống

| Thứ | Yêu cầu |
|---|---|
| Python | **3.9 – 3.12** |
| pip | bất kỳ phiên bản mới |
| OS | Windows 10+, Ubuntu 20.04+, macOS 11+ |

---

## 🚀 Cài đặt & chạy từ source

### Bước 1 — Clone / giải nén project

```bash
# Nếu dùng git:
git clone <repo_url> edge_detection_app
cd edge_detection_app

# Hoặc giải nén zip, rồi:
cd edge_detection_app
```

### Bước 2 — Tạo virtual environment (khuyến nghị)

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### Bước 3 — Cài dependencies

```bash
pip install -r requirements.txt
```

> **Linux:** nếu thiếu thư viện hệ thống cho PyQt5:
> ```bash
> sudo apt install python3-pyqt5 libxcb-xinerama0 -y
> ```

### Bước 4 — Chạy app

```bash
python main.py          # Linux / macOS
python main.py          # Windows
```

---

## 🖥 Hướng dẫn sử dụng

1. Nhấn **"Chọn Ảnh…"** → chọn file ảnh (JPG/PNG/BMP/TIF/WebP)
2. Chọn thuật toán: **Prewitt · Roberts · Sobel · Laplacian**
3. Kéo thanh **Threshold** để điều chỉnh ngưỡng (0 – 500)
4. Nhấn **"▶ Áp Dụng"** → xem kết quả bên phải
5. Nhấn **"💾 Lưu Ảnh Kết Quả"** để xuất file

> Threshold tự động được đề xuất khi mở ảnh mới (= 10% gradient tối đa của ảnh).

---

## 📦 Export thành file thực thi (không cần cài Python)

### Dùng PyInstaller (khuyến nghị — hoạt động trên cả 3 OS)

```bash
# Cài PyInstaller
pip install pyinstaller

# Build (1 file duy nhất)
pyinstaller --onefile --windowed --name EdgeDetection main.py

# Kết quả nằm trong thư mục dist/
#   Windows:  dist/EdgeDetection.exe
#   Linux:    dist/EdgeDetection          ← chạy được không cần cài gì
#   macOS:    dist/EdgeDetection.app
```

> **Linux:** file trong `dist/EdgeDetection` là binary ELF, chạy trực tiếp:
> ```bash
> chmod +x dist/EdgeDetection
> ./dist/EdgeDetection
> ```
> Người dùng Linux khác có thể copy file này và chạy mà **không cần cài Python**.

> **Lưu ý:** build trên OS nào thì chạy được trên OS đó. Muốn có `.exe` thì build trên Windows; muốn Linux binary thì build trên Linux.

---

### (Tùy chọn) Thêm icon

Chuẩn bị file `icon.ico` (Windows) hoặc `icon.png` (Linux/macOS), rồi:

```bash
# Windows
pyinstaller --onefile --windowed --icon icon.ico --name EdgeDetection main.py

# Linux / macOS
pyinstaller --onefile --windowed --icon icon.png --name EdgeDetection main.py
```

---

### Build nhanh — script tự động

**Linux / macOS** — lưu thành `build.sh`:
```bash
#!/bin/bash
pip install pyinstaller
pyinstaller --onefile --windowed --name EdgeDetection main.py
echo "✅ Done! File: dist/EdgeDetection"
```
```bash
chmod +x build.sh && ./build.sh
```

**Windows** — lưu thành `build.bat`:
```bat
@echo off
pip install pyinstaller
pyinstaller --onefile --windowed --name EdgeDetection main.py
echo Done! File: dist\EdgeDetection.exe
pause
```

---

## 📁 Cấu trúc project

```
edge_detection_app/
├── main.py           ← Toàn bộ source code
├── requirements.txt  ← Dependencies
└── README.md         ← Tài liệu này
```

---

## 🔬 Thuật toán

| Thuật toán | Kernel Gx | Kernel Gy | Đặc điểm |
|---|---|---|---|
| **Prewitt** | `[-1 0 1; -1 0 1; -1 0 1]` | `[-1 -1 -1; 0 0 0; 1 1 1]` | Đơn giản, nhạy với nhiễu |
| **Roberts** | `[1 0; 0 -1]` | `[0 1; -1 0]` | Nhanh, biên mỏng, nhiễu nhiều |
| **Sobel** | `[-1 0 1; -2 0 2; -1 0 1]` | `[-1 -2 -1; 0 0 0; 1 2 1]` | Cân bằng tốt, phổ biến nhất |
| **Laplacian** | (second-order, 1 kernel) | — | Dò biên đa hướng, nhạy nhiễu |

**Gradient tổng hợp:** `|G| = √(Gx² + Gy²)`  
**Threshold:** `|G| > T → 255 (biên)`; `|G| ≤ T → 0 (nền)`

---

## ❓ Troubleshoot

| Lỗi | Giải pháp |
|---|---|
| `No module named 'PyQt5'` | `pip install PyQt5` |
| `No module named 'cv2'` | `pip install opencv-python` |
| `qt.qpa.plugin: Could not load…` (Linux) | `sudo apt install libxcb-xinerama0 libxcb-cursor0` |
| App không có cửa sổ (Linux headless) | Cần màn hình thật hoặc X11/Wayland |
