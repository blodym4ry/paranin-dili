#!/bin/bash
# Mac Mini kurulum: bu klasörü ~/dmbot olarak koy, sonra: bash ~/dmbot/kur.sh
set -e
cd "$(dirname "$0")"
[ -f .env ] || { cp .env.ornek .env; echo ".env oluşturuldu — IG_TOKEN ve IG_USER_ID'yi doldurup tekrar çalıştır."; exit 0; }
PY=$(command -v python3)
PL=~/Library/LaunchAgents/com.paranindili.dmbot.plist
cat > "$PL" <<P
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.paranindili.dmbot</string>
<key>ProgramArguments</key><array><string>$PY</string><string>$(pwd)/bot.py</string></array>
<key>WorkingDirectory</key><string>$(pwd)</string>
<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
<key>StandardOutPath</key><string>$(pwd)/launchd.out</string>
<key>StandardErrorPath</key><string>$(pwd)/launchd.err</string>
</dict></plist>
P
launchctl unload "$PL" 2>/dev/null || true
launchctl load "$PL"
echo "Bot kuruldu ve çalışıyor. Log: tail -f $(pwd)/bot.log"
