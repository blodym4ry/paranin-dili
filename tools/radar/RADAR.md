# Rakip radarı (2 günde bir, sadece Instagram)

Kural (Ata, 27 Ara 2026): 5 niş (yz, otomobil, teknoloji, kripto, finans), ~150 hesap, son 14 gün, alt sınır 500.000 izlenme.
Hesap listesi: refs/hesaplar.json (hesaplar[].hesap). Geçmiş taramalar: refs/tarama_*.json, kuyruk: refs/klon_kuyrugu_*.md.

## Adımlar
1. Ata'nın Chrome'unda (Claude in Chrome) yeni sekme aç. Instagram'a GİRİŞ YAPMA, şifre isteme. Oturum kapalıysa dur ve bildir.
2. localStorage.pd_scan yoksa tools/radar/radar_fonksiyonlari.js içindeki "// pd_scan" bloğunu localStorage.pd_scan'e yaz.
   Önceki sonucu temizle: localStorage.pd_tarama = '{}'.
3. Her hesap için: https://www.instagram.com/<hesap>/reels/ aç → `await eval(localStorage.pd_scan)('<hesap>')`.
   browser_batch başına en fazla 6 hesap. Instagram'ın özel API uçlarını çağırma; sadece sayfa DOM'u. CAPTCHA/kısıt çıkarsa dur.
4. pd_tarama'yı Blob ile C:\Users\ATAMERT\Downloads\pd_tarama.json olarak indir → device_stage_files → `rm ~/mnt/Downloads/pd_tarama.json`.
5. Patlayan = izlenme ≥500.000, 14 gün içinde, ve (≥2x hesap medyanı veya ≥3 Mn). Önceki kuyrukta olan linkleri tekrar yazma.
6. refs/tarama_<tarih>.json + refs/klon_kuyrugu_<tarih>.md yaz, hesaplar.json'da f/med güncelle, commit+push.
7. Klon kuralı: konu + kanca kalıbı + yapı + format klonlanır; cümle, rakam, görsel, ses bizim. En iyi 5 için Türkçe "bizim versiyonumuz" kanca önerisi yaz (kanca_puan.py ≥70).
