@echo off
echo ========================================
echo    📔 777日记精灵 - 推送到GitHub
echo ========================================
echo.

echo 1. 提交代码到本地仓库...
git commit -m "Initial commit: 777 Diary Assistant"

if %errorlevel% neq 0 (
    echo 提交失败，请检查错误信息
    pause
    exit /b 1
)

echo.
echo 2. 连接到远程仓库...
git remote add origin https://github.com/treasonkry/diary-assistant.git

if %errorlevel% neq 0 (
    echo 远程仓库已存在，跳过添加
)

echo.
echo 3. 重命名分支到 main...
git branch -M main

echo.
echo 4. 推送到 GitHub...
git push -u origin main

if %errorlevel% neq 0 (
    echo 推送失败，请检查网络连接或权限
    pause
    exit /b 1
)

echo.
echo ✅ 完成！项目已成功推送到 GitHub
echo 访问：https://github.com/treasonkry/diary-assistant
echo.
pause