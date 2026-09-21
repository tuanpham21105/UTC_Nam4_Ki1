#!/bin/bash
# Linux: build EdgeDetection thành 1 file binary (ELF) trong thư mục dist/
set -e

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

# PyInstaller lỗi với đường dẫn chứa ký tự không phải ASCII (vd: "Bài tập")
# => build trong thư mục ASCII thay thế
BUILD_DIR="${TMPDIR:-/tmp}/edge_build_ascii"
rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR"
cp "$PROJECT_DIR/main.py" "$BUILD_DIR/"
cp "$PROJECT_DIR/requirements.txt" "$BUILD_DIR/"

if [ ! -d "$BUILD_DIR/venv" ]; then
    python3 -m venv "$BUILD_DIR/venv"
    "$BUILD_DIR/venv/bin/pip" install -q -U pip
    "$BUILD_DIR/venv/bin/pip" install -q -r "$BUILD_DIR/requirements.txt" pyinstaller
fi

cd "$BUILD_DIR"
"$BUILD_DIR/venv/bin/pyinstaller" --noconfirm --onefile --windowed --name EdgeDetection main.py

mkdir -p "$PROJECT_DIR/dist"
cp "$BUILD_DIR/dist/EdgeDetection" "$PROJECT_DIR/dist/EdgeDetection"
chmod +x "$PROJECT_DIR/dist/EdgeDetection"
echo "✅ Done: $PROJECT_DIR/dist/EdgeDetection"