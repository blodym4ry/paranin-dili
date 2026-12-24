# Yorum → DM otomasyonu (Paranın Dili)
Akış: Reel'in sonunda "ANAHTAR yaz" → biri yorumda anahtar kelimeyi yazar → webhook yorumu alır →
(1) yoruma kısa herkese açık yanıt (link YOK) (2) yorumcuya private reply DM: kısa mesaj + o videonun PDF'i/linki →
(3) PDF'teki/DM'deki kayıt sayfası (e-posta/Telegram + KVKK onayı) → lead tablosu.

## Meta tarafı (Ata'nın kendisinin yapacağı adımlar)
- developers.facebook.com → uygulama oluştur → "Instagram API with Instagram Login".
- İzinler: instagram_business_basic, instagram_business_manage_comments, instagram_business_manage_messages.
  Sadece kendi hesabımız için kullanılacak (uygulama rolüne @atamertuysaler eklenir).
- Webhook: "comments" alanına abone ol; callback URL = Mac Mini'de çalışan sunucu (Cloudflare Tunnel ile dışa açılır).
- Kurallar: yoruma özel yanıt yorumdan sonraki 7 gün içinde, yorum başına 1 kez; saatte üst sınır var. DM'de PDF eki gönderilebiliyor.
- Token ve uygulama sırrı .env'de durur, repoya girmez.

## Bu klasör
- kurallar.json: video/anahtar kelime → mesaj + dosya eşlemesi (her yeni videoda ben eklerim)
- pdf_uret.py: video klasöründeki kaynaklardan tek sayfalık PDF üretir (marka: koyu zemin, #ffd21f)
- sunucu.py: webhook sunucusu iskeleti (FastAPI) — yorum al, eşleştir, yanıtla, logla. HENÜZ ÇALIŞTIRILMADI.
- KVKK: kayıt sayfası aydınlatma metni + açık rıza kutusu olmadan yayına alınmaz.
