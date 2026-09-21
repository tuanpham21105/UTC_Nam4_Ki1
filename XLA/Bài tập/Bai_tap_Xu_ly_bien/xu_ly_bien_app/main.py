"""
Edge Detection App
------------------
Thuật toán: Prewitt | Roberts | Sobel | Laplacian
GUI: PyQt5  |  Xử lý ảnh: OpenCV + NumPy
"""

import sys
import os
import numpy as np
import cv2
import PyQt5
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton,
    QSlider, QFileDialog, QHBoxLayout, QVBoxLayout, QGroupBox,
    QSizePolicy, QFrame, QScrollArea, QMessageBox, QComboBox,
    QSplitter
)
from PyQt5.QtGui import QPixmap, QImage, QFont, QIcon, QPalette, QColor
from PyQt5.QtCore import Qt, QThread, pyqtSignal


# ─────────────────────────────────────────────────────────────
#  EDGE DETECTION CORE
# ─────────────────────────────────────────────────────────────

def apply_prewitt(gray: np.ndarray, threshold: int) -> tuple:
    """Prewitt edge detection thủ công bằng conv2d."""
    Kx = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]], dtype=np.float64)
    Ky = np.array([[-1, -1, -1],
                   [ 0,  0,  0],
                   [ 1,  1,  1]], dtype=np.float64)
    Gx = cv2.filter2D(gray.astype(np.float64), -1, Kx)
    Gy = cv2.filter2D(gray.astype(np.float64), -1, Ky)
    mag = np.sqrt(Gx**2 + Gy**2)
    return mag, _threshold(mag, threshold)


def apply_roberts(gray: np.ndarray, threshold: int) -> tuple:
    """Roberts Cross edge detection."""
    Kx = np.array([[1,  0],
                   [0, -1]], dtype=np.float64)
    Ky = np.array([[ 0, 1],
                   [-1, 0]], dtype=np.float64)
    Gx = cv2.filter2D(gray.astype(np.float64), -1, Kx)
    Gy = cv2.filter2D(gray.astype(np.float64), -1, Ky)
    mag = np.sqrt(Gx**2 + Gy**2)
    return mag, _threshold(mag, threshold)


def apply_sobel(gray: np.ndarray, threshold: int) -> tuple:
    """Sobel edge detection."""
    Gx = cv2.Sobel(gray.astype(np.float64), cv2.CV_64F, 1, 0, ksize=3)
    Gy = cv2.Sobel(gray.astype(np.float64), cv2.CV_64F, 0, 1, ksize=3)
    mag = np.sqrt(Gx**2 + Gy**2)
    return mag, _threshold(mag, threshold)


def apply_laplacian(gray: np.ndarray, threshold: int) -> tuple:
    """Laplacian edge detection (second-order derivative)."""
    lap = cv2.Laplacian(gray.astype(np.float64), cv2.CV_64F, ksize=3)
    mag = np.abs(lap)
    return mag, _threshold(mag, threshold)


def _threshold(mag: np.ndarray, thr: int) -> np.ndarray:
    """Áp ngưỡng: >thr → 255 (trắng/biên), ≤thr → 0 (đen/nền)."""
    return np.where(mag > thr, 255, 0).astype(np.uint8)


ALGORITHMS = {
    "Prewitt":    apply_prewitt,
    "Roberts":    apply_roberts,
    "Sobel":      apply_sobel,
    "Laplacian":  apply_laplacian,
}

ALGO_COLORS = {
    "Prewitt":   "#2979FF",
    "Roberts":   "#00C853",
    "Sobel":     "#FF6D00",
    "Laplacian": "#AA00FF",
}


# ─────────────────────────────────────────────────────────────
#  WORKER THREAD (xử lý không block UI)
# ─────────────────────────────────────────────────────────────
class WorkerThread(QThread):
    done = pyqtSignal(np.ndarray, np.ndarray, str)

    def __init__(self, gray, algo_name, threshold):
        super().__init__()
        self.gray = gray
        self.algo_name = algo_name
        self.threshold = threshold

    def run(self):
        fn = ALGORITHMS[self.algo_name]
        mag, binary = fn(self.gray, self.threshold)
        self.done.emit(mag, binary, self.algo_name)


# ─────────────────────────────────────────────────────────────
#  IMAGE LABEL (zoomable)
# ─────────────────────────────────────────────────────────────
class ImageLabel(QLabel):
    def __init__(self, placeholder="Chưa có ảnh"):
        super().__init__()
        self._pixmap_orig = None
        self.setAlignment(Qt.AlignCenter)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setMinimumSize(320, 240)
        self.setText(placeholder)
        self.setStyleSheet("""
            QLabel {
                color: #4A5568;
                font-size: 13px;
                background: #0D1117;
                border: 1px solid #30363D;
                border-radius: 6px;
            }
        """)

    def set_image(self, arr: np.ndarray):
        """Nhận numpy array (gray hoặc BGR), hiển thị lên label."""
        if arr is None:
            self._pixmap_orig = None
            self.setText("Chưa có ảnh")
            return

        if arr.ndim == 2:
            h, w = arr.shape
            norm = cv2.normalize(arr, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
            qi = QImage(norm.tobytes(), w, h, w, QImage.Format_Grayscale8)
        else:
            h, w, ch = arr.shape
            rgb = cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)
            qi = QImage(rgb.tobytes(), w, h, w * ch, QImage.Format_RGB888)

        self._pixmap_orig = QPixmap.fromImage(qi)
        self._refresh()

    def _refresh(self):
        if self._pixmap_orig is None:
            return
        scaled = self._pixmap_orig.scaled(
            self.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        self.setPixmap(scaled)
        self.setText("")

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._refresh()


# ─────────────────────────────────────────────────────────────
#  MAIN WINDOW
# ─────────────────────────────────────────────────────────────
class EdgeDetectionApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Edge Detection  —  Prewitt / Roberts / Sobel / Laplacian")
        self.setMinimumSize(1100, 700)
        self.resize(1280, 760)

        self._img_orig  = None   # BGR numpy array
        self._img_gray  = None   # grayscale float
        self._img_path  = None
        self._worker    = None
        self._cur_algo  = "Sobel"
        self._cur_thr   = 50

        self._build_ui()
        self._apply_dark_theme()

    # ── BUILD UI ─────────────────────────────────────────────
    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # ── LEFT: control panel ──────────────────────────────
        ctrl = self._build_control_panel()
        root.addWidget(ctrl, 0)

        # ── RIGHT: image panels ──────────────────────────────
        img_area = self._build_image_area()
        root.addWidget(img_area, 1)

    def _build_control_panel(self):
        panel = QFrame()
        panel.setFixedWidth(240)
        panel.setObjectName("CtrlPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(12)

        # ── Logo / title ─────────────────────────────────────
        title = QLabel("🔍  Edge Detection")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 13, QFont.Bold))
        title.setStyleSheet("color: #90CAF9; padding: 6px 0;")
        layout.addWidget(title)

        sep = self._separator()
        layout.addWidget(sep)

        # ── Mở ảnh ───────────────────────────────────────────
        grp_file = QGroupBox("📂  Ảnh Đầu Vào")
        gl = QVBoxLayout(grp_file)
        gl.setSpacing(6)

        self.btn_open = QPushButton("🖼  Chọn Ảnh…")
        self.btn_open.setObjectName("BtnOpen")
        self.btn_open.clicked.connect(self._open_image)
        gl.addWidget(self.btn_open)

        self.lbl_filename = QLabel("Chưa chọn ảnh")
        self.lbl_filename.setWordWrap(True)
        self.lbl_filename.setAlignment(Qt.AlignCenter)
        self.lbl_filename.setStyleSheet("color: #718096; font-size: 11px; font-style: italic;")
        gl.addWidget(self.lbl_filename)

        self.lbl_size = QLabel("")
        self.lbl_size.setAlignment(Qt.AlignCenter)
        self.lbl_size.setStyleSheet("color: #4A5568; font-size: 10px;")
        gl.addWidget(self.lbl_size)

        layout.addWidget(grp_file)

        # ── Thuật toán ────────────────────────────────────────
        grp_algo = QGroupBox("⚙  Thuật Toán")
        al = QVBoxLayout(grp_algo)
        al.setSpacing(6)

        self._algo_btns = {}
        for name, color in ALGO_COLORS.items():
            btn = QPushButton(f"▶  {name}")
            btn.setCheckable(True)
            btn.setObjectName(f"Algo_{name}")
            btn.setProperty("algoColor", color)
            btn.clicked.connect(lambda checked, n=name: self._select_algo(n))
            btn.setStyleSheet(f"""
                QPushButton {{
                    background: #1A2035;
                    color: #A0AEC0;
                    border: 1.5px solid #2D3748;
                    border-radius: 6px;
                    padding: 7px;
                    font-size: 11px;
                    font-weight: bold;
                    text-align: left;
                }}
                QPushButton:checked {{
                    background: {color}22;
                    color: {color};
                    border: 1.5px solid {color};
                }}
                QPushButton:hover {{
                    background: {color}18;
                    border: 1.5px solid {color}88;
                    color: #E2E8F0;
                }}
            """)
            al.addWidget(btn)
            self._algo_btns[name] = btn

        layout.addWidget(grp_algo)

        # ── Threshold ─────────────────────────────────────────
        grp_thr = QGroupBox("🎚  Threshold")
        tl = QVBoxLayout(grp_thr)
        tl.setSpacing(4)

        thr_row = QHBoxLayout()
        thr_lbl = QLabel("Giá trị:")
        thr_lbl.setStyleSheet("color: #A0AEC0; font-size: 11px;")
        self.lbl_thr_val = QLabel("50")
        self.lbl_thr_val.setAlignment(Qt.AlignRight)
        self.lbl_thr_val.setStyleSheet("color: #90CAF9; font-size: 13px; font-weight: bold;")
        thr_row.addWidget(thr_lbl)
        thr_row.addWidget(self.lbl_thr_val)
        tl.addLayout(thr_row)

        self.slider_thr = QSlider(Qt.Horizontal)
        self.slider_thr.setMinimum(0)
        self.slider_thr.setMaximum(500)
        self.slider_thr.setValue(50)
        self.slider_thr.setTickInterval(50)
        self.slider_thr.valueChanged.connect(self._on_threshold_change)
        self.slider_thr.setStyleSheet("""
            QSlider::groove:horizontal {
                height: 5px; background: #2D3748; border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: #90CAF9; width: 14px; height: 14px;
                margin: -5px 0; border-radius: 7px;
            }
            QSlider::sub-page:horizontal { background: #2979FF; border-radius: 3px; }
        """)
        tl.addWidget(self.slider_thr)

        hint = QLabel("> ngưỡng → biên (255)   ≤ ngưỡng → nền (0)")
        hint.setWordWrap(True)
        hint.setStyleSheet("color: #4A5568; font-size: 9.5px;")
        tl.addWidget(hint)

        layout.addWidget(grp_thr)

        # ── Nút Áp dụng ──────────────────────────────────────
        self.btn_run = QPushButton("▶  Áp Dụng")
        self.btn_run.setObjectName("BtnRun")
        self.btn_run.setEnabled(False)
        self.btn_run.clicked.connect(self._run_detection)
        self.btn_run.setFixedHeight(42)
        layout.addWidget(self.btn_run)

        # ── Lưu kết quả ──────────────────────────────────────
        self.btn_save = QPushButton("💾  Lưu Ảnh Kết Quả")
        self.btn_save.setObjectName("BtnSave")
        self.btn_save.setEnabled(False)
        self.btn_save.clicked.connect(self._save_result)
        layout.addWidget(self.btn_save)

        layout.addStretch()

        # ── Status ────────────────────────────────────────────
        self.lbl_status = QLabel("Sẵn sàng…")
        self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet("""
            color: #48BB78; font-size: 10px;
            background: #0D1117; border-radius: 4px;
            padding: 6px;
        """)
        layout.addWidget(self.lbl_status)

        # ── Version ───────────────────────────────────────────
        ver = QLabel("Edge Detection v2.0  |  Python + PyQt5")
        ver.setAlignment(Qt.AlignCenter)
        ver.setStyleSheet("color: #2D3748; font-size: 9px;")
        layout.addWidget(ver)

        # Chọn mặc định
        self._select_algo("Sobel")
        return panel

    def _build_image_area(self):
        splitter = QSplitter(Qt.Horizontal)

        # Panel ảnh gốc
        orig_box = QGroupBox("Ảnh Gốc")
        orig_box.setObjectName("ImgGroup")
        ol = QVBoxLayout(orig_box)
        ol.setContentsMargins(6, 6, 6, 6)
        self.lbl_orig = ImageLabel("📂  Chọn ảnh để bắt đầu")
        ol.addWidget(self.lbl_orig)

        # Panel kết quả
        res_box = QGroupBox("Kết Quả Dò Biên")
        res_box.setObjectName("ImgGroup")
        rl = QVBoxLayout(res_box)
        rl.setContentsMargins(6, 6, 6, 6)
        self.lbl_result = ImageLabel("⚙  Chọn thuật toán và nhấn Áp Dụng")
        rl.addWidget(self.lbl_result)

        splitter.addWidget(orig_box)
        splitter.addWidget(res_box)
        splitter.setSizes([500, 500])

        return splitter

    def _separator(self):
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("color: #2D3748;")
        return sep

    # ── THEME ─────────────────────────────────────────────────
    def _apply_dark_theme(self):
        self.setStyleSheet("""
            QMainWindow, QWidget {
                background: #0D1117;
                color: #C9D1D9;
                font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
            }
            QGroupBox {
                color: #8B949E;
                font-weight: bold;
                font-size: 11px;
                border: 1px solid #21262D;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 6px;
            }
            QFrame#CtrlPanel {
                background: #161B22;
                border: 1px solid #21262D;
                border-radius: 10px;
            }
            QGroupBox#ImgGroup {
                color: #8B949E;
                border: 1px solid #21262D;
                border-radius: 8px;
            }
            QPushButton#BtnOpen {
                background: #1F6FEB;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton#BtnOpen:hover { background: #388BFD; }
            QPushButton#BtnOpen:pressed { background: #1158C7; }

            QPushButton#BtnRun {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2979FF, stop:1 #AA00FF);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton#BtnRun:hover { background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #448AFF, stop:1 #BB33FF); }
            QPushButton#BtnRun:disabled { background: #21262D; color: #4A5568; }

            QPushButton#BtnSave {
                background: #1A2035;
                color: #90CAF9;
                border: 1.5px solid #2979FF44;
                border-radius: 6px;
                padding: 7px;
                font-size: 11px;
            }
            QPushButton#BtnSave:hover { background: #2979FF22; border-color: #2979FF; }
            QPushButton#BtnSave:disabled { color: #4A5568; border-color: #21262D; }

            QSplitter::handle { background: #21262D; width: 2px; }
        """)

    # ── LOGIC ─────────────────────────────────────────────────
    def _open_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Chọn ảnh",
            os.path.expanduser("~"),
            "Ảnh (*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp);;Tất cả (*.*)"
        )
        if not path:
            return

        img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
        if img is None:
            QMessageBox.critical(self, "Lỗi", f"Không thể đọc file:\n{path}")
            return

        # Đảm bảo là BGR 8-bit
        if img.dtype != np.uint8:
            img = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
        if img.ndim == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

        self._img_orig = img
        self._img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float64)
        self._img_path = path

        fname = os.path.basename(path)
        h, w = img.shape[:2]
        self.lbl_filename.setText(fname)
        self.lbl_filename.setStyleSheet("color: #48BB78; font-size: 11px;")
        self.lbl_size.setText(f"{w} × {h} px")

        # Threshold gợi ý tự động
        Gx = cv2.Sobel(self._img_gray, cv2.CV_64F, 1, 0, ksize=3)
        Gy = cv2.Sobel(self._img_gray, cv2.CV_64F, 0, 1, ksize=3)
        mag_max = np.max(np.sqrt(Gx**2 + Gy**2))
        auto_thr = int(0.10 * mag_max)
        auto_thr = max(10, min(auto_thr, 500))
        self.slider_thr.setValue(auto_thr)

        self.lbl_orig.set_image(img)
        self.lbl_result.set_image(None)
        self.btn_run.setEnabled(True)
        self.btn_save.setEnabled(False)
        self._result_arr = None

        self._set_status(f"✔ Đã tải: {fname}", color="#48BB78")

    def _select_algo(self, name: str):
        self._cur_algo = name
        for n, btn in self._algo_btns.items():
            btn.setChecked(n == name)
        color = ALGO_COLORS[name]
        self.lbl_thr_val.setStyleSheet(
            f"color: {color}; font-size: 13px; font-weight: bold;"
        )
        # Cập nhật màu slider handle
        self.slider_thr.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px; background: #2D3748; border-radius: 3px;
            }}
            QSlider::handle:horizontal {{
                background: {color}; width: 14px; height: 14px;
                margin: -5px 0; border-radius: 7px;
            }}
            QSlider::sub-page:horizontal {{ background: {color}88; border-radius: 3px; }}
        """)
        # Tự chạy lại nếu đang có ảnh và kết quả cũ
        if self._img_gray is not None and self.btn_save.isEnabled():
            self._run_detection()

    def _on_threshold_change(self, val: int):
        self._cur_thr = val
        self.lbl_thr_val.setText(str(val))
        # Tự chạy lại realtime nếu đang có ảnh
        if self._img_gray is not None and self.btn_save.isEnabled():
            self._run_detection()

    def _run_detection(self):
        if self._img_gray is None:
            return

        self.btn_run.setEnabled(False)
        self._set_status(f"⏳ Đang xử lý {self._cur_algo}…", color="#F6AD55")

        self._worker = WorkerThread(self._img_gray, self._cur_algo, self._cur_thr)
        self._worker.done.connect(self._on_result)
        self._worker.start()

    def _on_result(self, mag: np.ndarray, binary: np.ndarray, algo: str):
        self._result_arr = binary
        self.lbl_result.set_image(binary)
        edge_pct = 100 * np.count_nonzero(binary) / binary.size

        color = ALGO_COLORS[algo]
        self.lbl_result.setStyleSheet(f"""
            QLabel {{
                color: #4A5568; font-size: 13px;
                background: #0D1117;
                border: 1px solid {color}66;
                border-radius: 6px;
            }}
        """)

        # Cập nhật title group box
        self.lbl_result.parentWidget().setTitle(
            f"Kết Quả: {algo}  |  T={self._cur_thr}  |  Biên: {edge_pct:.1f}%"
        )

        self.btn_run.setEnabled(True)
        self.btn_save.setEnabled(True)
        self._set_status(
            f"✔ {algo}  |  Threshold={self._cur_thr}\n"
            f"Pixel biên: {edge_pct:.1f}%",
            color="#48BB78"
        )

    def _save_result(self):
        if self._result_arr is None:
            return
        default_name = f"edge_{self._cur_algo.lower()}_t{self._cur_thr}.png"
        path, _ = QFileDialog.getSaveFileName(
            self, "Lưu ảnh kết quả",
            os.path.join(os.path.expanduser("~"), default_name),
            "PNG (*.png);;JPEG (*.jpg);;BMP (*.bmp)"
        )
        if path:
            cv2.imwrite(path, self._result_arr)
            self._set_status(f"💾 Đã lưu:\n{os.path.basename(path)}", color="#90CAF9")

    def _set_status(self, msg: str, color: str = "#48BB78"):
        self.lbl_status.setText(msg)
        self.lbl_status.setStyleSheet(f"""
            color: {color}; font-size: 10px;
            background: #0D1117; border-radius: 4px; padding: 6px;
        """)


# ─────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────
def main():
    # Cho phép scale HiDPI
    os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = os.path.join(
        os.path.dirname(os.path.abspath(PyQt5.__file__)),
        "Qt5", "plugins", "platforms",
    )
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setApplicationName("Edge Detection")
    app.setStyle("Fusion")

    # Dark palette toàn cục
    pal = QPalette()
    pal.setColor(QPalette.Window,          QColor(13, 17, 23))
    pal.setColor(QPalette.WindowText,      QColor(201, 209, 217))
    pal.setColor(QPalette.Base,            QColor(22, 27, 34))
    pal.setColor(QPalette.AlternateBase,   QColor(13, 17, 23))
    pal.setColor(QPalette.ToolTipBase,     QColor(22, 27, 34))
    pal.setColor(QPalette.ToolTipText,     QColor(201, 209, 217))
    pal.setColor(QPalette.Text,            QColor(201, 209, 217))
    pal.setColor(QPalette.Button,          QColor(22, 27, 34))
    pal.setColor(QPalette.ButtonText,      QColor(201, 209, 217))
    pal.setColor(QPalette.BrightText,      QColor(255, 255, 255))
    pal.setColor(QPalette.Link,            QColor(41, 121, 255))
    pal.setColor(QPalette.Highlight,       QColor(41, 121, 255))
    pal.setColor(QPalette.HighlightedText, QColor(255, 255, 255))
    app.setPalette(pal)

    win = EdgeDetectionApp()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
