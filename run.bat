@echo off
chcp 65001 >nul
echo ========================================
echo    📔 777日记精灵 - 启动中...
echo ========================================
echo.

cd /d "%~dp0"

echo 正在启动 Streamlit 服务器...
echo 请稍候...
echo.

.venv\Scripts\streamlit.exe run app.py --server.port 8501

pause
