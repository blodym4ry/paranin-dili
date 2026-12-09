# Türkiye ters yöne — durum (9 Ara 13:05)
- A bölümü: out/voice.wav (79,14 sn, nefes işlenmiş), av/av_a.mp4 (HeyGen 01b0648…), TERS_A_v.mp4 (render_ters.py, sessiz video).
- B bölümü (10 Ara 14:00 TCMB kararından sonra): "Bu hafta Amerika faizi bir kez daha [artırdı/sabit]. Merkez Bankası ise [karar]. Sence faiz ne olacak? Yorumlara yaz. Bunu, kredi çekmeyi bekleyen arkadaşına gönder."
  -> TTS (pitchVariance 1.7 seed 7) + nefes + HeyGen klip + EXTRA sahneler, A ile birleştir, ses_tasarim, kapak.
- Ana: 10 Ara 22:45 IG TRIAL + FB/TT/YT. Denemeler: 11 Ara 20:45, 21:45; 13 Ara 17:45, 18:45, 20:45 (günde ≤6 kontrol et; kredi sigorta oturumu 16 Ara'ya yazdı).
- Deneme kanca adayları (karar sonrası güncelle): Merkez Bankası faizi indirdi sandın... (75) / Kredi bekliyorsan sakın bekleme... (94) / Mevduatın varsa kazanırsın, kredin varsa pahalıya ödersin... (83) / Yılbaşında 43 lira olan dolar bugün 51 lira... (79) / Fed kararı kancası.

## Honia yapısı uygulaması (Ata 9 Ara 14:14 — refs/honia-script-yapisi.md)
- A bölümü denetimi: kanca ✓, açık döngü 1 "Bu neden önemli?" (27 sn, %34) ✓, açık döngü 2 "Peki Merkez Bankası ne yaptı?" (54 sn, %68) ✓, değer 3 "senin cebine etkisi" ✓.
  EKSİK: SÖZ yok (kancadan sonra direkt "Sebebi…"). Döngüler soru biçiminde (zayıf tür) ama seslendirildiği için ana videoda değişmiyor.
- ANA videoya söz eki: B bölümü HeyGen oturumunda ~3 sn'lik ek klip, 4,4 sn'ye (kanca sonu, "Sebebi" öncesi) eklenir:
  "Sonunda bunun senin cebine ne yaptığını söyleyeceğim." Sonraki sahneler +süre kaydırılır.
- B bölümü TEK İSTEK: "Sence faiz ne olacak? Yorumlara yaz." ÇIKTI. Metin: "Bu hafta Amerika faizi bir kez daha [..]. Merkez Bankası ise [..]. Bunu, kredi çekmeyi bekleyen arkadaşına gönder."
- Deneme kancaları (hepsi ≥75, farklı açı) + her birinin arkasına SÖZ cümlesi (aynı HeyGen kanca klibinde):
  T1 kredi (83): "Kredi bekliyorsan sakın bekleme, faiz Türkiye'de ters yöne gidiyor." + "Neden böyle olduğunu ve krediye etkisini bir dakikada anlatıyorum."
  T2 TCMB fren (79, 10 Ara kararına göre güncelle): "Merkez Bankası faizi indirdi sandın ama aslında üç puan artırdı." + "Nasıl olduğunu birazdan göstereceğim, cebine etkisi sonda."
  T3 ters yön (80): "Amerika faizi artırdı, Türkiye indirdi, ama sen pahalıya ödüyorsun." + "Neden böyle olduğunu üç adımda anlatıyorum."
  T4 dolar (94): "Dolar neden elli bir lira oldu? Sakın sadece enflasyon sanma." + "Asıl sebebi birazdan söyleyeceğim, cebine etkisi sonda."
  T5 mevduat (88): "Bankan mevduata neden yüzde kırka yakın faiz veriyor? Sakın bunu iyi haber sanma." + "Kimin kazandığını, kimin kaybettiğini sonda söyleyeceğim."
- T3 denemesinde bölüm ilerleme çubuğu testi ("1/3 ▬▬▬", 3 adım: dünya faizi / para çıkışı / Merkez Bankası).
