# Git 提交和推送脚本
Write-Host "正在提交代码到本地仓库..." -ForegroundColor Green
git commit -m "Initial commit: 777 Diary Assistant"

Write-Host "正在连接到远程仓库..." -ForegroundColor Green
git remote add origin https://github.com/treasonkry/diary-assistant.git

Write-Host "重命名分支到 main..." -ForegroundColor Green
git branch -M main

Write-Host "推送到 GitHub..." -ForegroundColor Green
git push -u origin main

Write-Host "完成！项目已成功推送到 GitHub" -ForegroundColor Green