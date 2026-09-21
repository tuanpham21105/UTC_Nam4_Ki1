@echo off
REM Windows: build EdgeDetection.exe (1 file) vao thu muc dist\
setlocal

set "PROJECT_DIR=%~dp0"

REM PyInstaller loi voi duong dan chua ky tu khong phai ASCII (vd: "Bai tap")
REM => build trong thu muc ASCII thay the
set "BUILD_DIR=%TEMP%\edge_build_ascii"
if exist "%BUILD_DIR%" rmdir /s /q "%BUILD_DIR%"
mkdir "%BUILD_DIR%"
copy "%PROJECT_DIR%main.py" "%BUILD_DIR%\"
copy "%PROJECT_DIR%requirements.txt" "%BUILD_DIR%\"

if not exist "%BUILD_DIR%\venv\Scripts\python.exe" (
    python -m venv "%BUILD_DIR%\venv"
    "%BUILD_DIR%\venv\Scripts\python.exe" -m pip install -q -U pip
    "%BUILD_DIR%\venv\Scripts\python.exe" -m pip install -q -r "%BUILD_DIR%\requirements.txt" pyinstaller
)

cd /d "%BUILD_DIR%"
"%BUILD_DIR%\venv\Scripts\pyinstaller.exe" --noconfirm --onefile --windowed --name EdgeDetection main.py

if not exist "%PROJECT_DIR%dist" mkdir "%PROJECT_DIR%dist"
copy /y "%BUILD_DIR%\dist\EdgeDetection.exe" "%PROJECT_DIR%\dist\EdgeDetection.exe"
echo Done: %PROJECT_DIR%dist\EdgeDetection.exe
pause