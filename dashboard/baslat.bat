@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Paranin Dili paneli: http://localhost:8787
start "" http://localhost:8787
where python >nul 2>nul && (python -m http.server 8787 & goto :eof)
where py >nul 2>nul && (py -m http.server 8787 & goto :eof)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0sunucu.ps1"
