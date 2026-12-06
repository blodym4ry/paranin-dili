@echo off
cd /d "%~dp0"
echo Paranin Dili paneli baslatiliyor...
start "Paranin Dili Panel Sunucusu" powershell -NoProfile -ExecutionPolicy Bypass -NoExit -File "%~dp0sunucu.ps1"
timeout /t 2 /nobreak >nul
start "" "http://localhost:8787"
