# Hata raporu: kanca kredi, gövde kredi kartı (DhLJgyQz6-K), 22 Ara 2026

## Ne oldu
- Video: banka-iade T2 denemesi (comic stil), kanca "500 bin kredi çektin, bankan neden 2.500'den fazla kesemez?". Caption yalnız kredi dosya masrafını anlatıyor.
- Döküm (BK_T2.mp4): 0–5,5 sn kredi kancası → 5,6 sn "3 durumda kesilen parayı geri alabilirsin" → 12–36 sn kredi KARTI aidatı (aidatsız kart, kullanılmayan kart, sanal kart) → kredi dosya masrafı ancak 36,5. saniyede.
- Aynı sorun T1'de de var ("Kredi çektiysen bankan sana para borçlu olabilir", DhI5blJAG_1, 6.214 izlenme, ort. izlenme 11,1 sn): izleyici ortalamada kancanın vaat ettiği kısma (36 sn) hiç ulaşmıyor.

## Neden oldu
1. Konu: ana video 3 maddeyi tek videoda topladı (2 kart aidatı + 1 kredi dosya masrafı) = iki ürün, iki kitle. "Tek videoda tek fikir" kuralı (8 Ara) uygulanmadı.
2. Deneme üretimi: trial_bk.py yalnız ilk 5,55 sn'yi değiştirip ana gövdeyi olduğu gibi ekliyor. Kancalar hookscore puanına göre (100/88/81…) seçildi; en yüksek puanlılar 3. maddeden (kredi) geldi. Kancanın vaadi ile gövdenin ilk 10 sn'si arasında uyum kontrolü YOK.
3. Caption kancaya göre yazıldı (sadece kredi), video çoğunlukla kart anlatıyor → caption–video çelişkisi.
4. Teslim kontrolleri teknik (bozuk kare, ses, güvenli alan); içerik tutarlılığı kontrol listesinde yoktu. Ata'ya ana video gösterildi, deneme varyasyonları tek tek izletilmedi.

## Düzeltme önerisi (Ata onayı bekliyor)
- KURAL: Deneme kancası yalnız gövdenin İLK bloğunun konusundan yazılır. Kanca, gövdenin ilk 10 sn'sinde karşılığını bulmuyorsa ya gövde o maddeyle başlayacak şekilde yeniden kurgulanır ya da kanca atılır.
- KURAL: Çok maddeli konularda (liste videoları) her madde ayrı ürün/kitleye dokunuyorsa ayrı video.
- QA: teslimden önce her varyasyonun ilk 15 sn'si whisper ile dökülür; kancadaki anahtar kelime (ör. "kredi") ilk 15 sn dökümünde yoksa FAIL.
- Caption kanca konusuyla değil, videonun tamamıyla uyumlu yazılır.
- Kontrol: 22 Ara Togg (A/B/C) ve Devalüasyon (A/B/C) varyasyonlarında kanca konusu gövdenin ilk bloğuyla aynı → sorun yok.
