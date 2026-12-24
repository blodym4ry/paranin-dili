# DM botu — Mac Mini kurulumu (10 dk)
1) Bu klasörü Mac Mini'de ana klasöre `dmbot` adıyla koy (~/dmbot). (kopru gibi)
2) Terminal: `bash ~/dmbot/kur.sh` → .env oluşur.
3) .env'i aç: `open -e ~/dmbot/.env` → IG_TOKEN ve IG_USER_ID'yi yaz (Meta uygulamasından; Claude adım adım yardım eder). DRY_RUN=1 kalsın.
4) Tekrar: `bash ~/dmbot/kur.sh` → bot arka planda başlar, Mac açıldığında kendiliğinden açılır.
5) İzle: `tail -f ~/dmbot/bot.log` — DRY satırları doğruysa .env'de DRY_RUN=0 yap ve `bash ~/dmbot/kur.sh` ile yeniden başlat.
Durdurmak: `launchctl unload ~/Library/LaunchAgents/com.paranindili.dmbot.plist`
Notlar: Yoklama yöntemi (90 sn) — dışa açık adres/tünel gerekmez. Token haftada bir kendiliğinden yenilenir. Kurallar GitHub'daki dm/kurallar.json'dan her turda çekilir; yeni video için sadece o dosya güncellenir, Mac Mini'ye dokunmak gerekmez.
