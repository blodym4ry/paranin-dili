# RUNBOOK — Paranın Dili otomatik video üretimi

Bu dosya, Ata yokken zamanlanmış bir oturumun **tek bir videoyu baştan sona** üretip zamanlaması için talimattır.
Her oturum hafızasız başlar: sadece bu repo, `config.json`, `queue.md` ve `log.md` vardır. Sırayla uygula.
Ata'ya sorulacak kimse yok; karar gerekirse en makul yolu seç, `log.md`'ye yaz. Geri alınamaz bir risk varsa durdur.

## ÖNCELİK SIRASI (Ata 7 Ara 13:39 — kesin): 1) video kalitesi → 2) algoritmik izletme taktikleri (tutma, tekrar izleme, gönderme) → 3) her videonun ~20 deneme hali (trial reel) → 4) takipçi artışı → 5) DM otomasyonu. Sıradaki iş bir önceki oturmadan başlamaz.

- **DENEME KAPASİTESİ (Ata 7 Ara 13:40: "daha çok takipçi/izlenme/etkileşim getirecekse yapalım" → karar Claude'da):** haftanın en güçlü 1–2 videosu 20 deneme, diğerleri 6–8. 20'nin ~6'sı yeni sesli kanca (HeyGen ~6 kredi/kanca), ~14'ü kredisiz kurgu farkı (ilk kare, uzunluk, sahne sırası, müzik, kapak, hız/renk; tools/deneme_kanca.py + deneme_kurgu.py/hizli.py; deneme_donustur.py hız değiştirdiği için YASAK). Hesap toplamı: 1. hafta günde 2–3 deneme, 2. hafta 4, sonra en fazla 5. ~~Aynı videonun iki versiyonu aynı gün yok~~ (8 Ara'da kaldırıldı, bkz. DENEME STRATEJİSİ v4). "Daha önce paylaştınız" uyarısı görülürse o tür değişikliği bırak.

## YAYIN ÖNCESİ 6 SORU + VİRAL MEKANİZMALAR (Ata 31 Ara 2026: "evet sisteme ekle" — kaynak: X 0xfJuan "20 tricks", vladsvitanko "How Algorithms Decide What Goes Viral")
Senaryo yazılınca, kurgudan ÖNCE: `python3 tools/yayin_oncesi.py videos/<klasör>` — KALDI ise kurguya geçilmez. Video klasöründe `yayin_meta.json` zorunlu (şablon: videos/_sablon/yayin_meta.json). Senaryo onayında Ata'ya "Kime gönderir" ve "Kapanış kartı" satırları da gösterilir.
1. İLK 2 SANİYE NET Mİ: ilk cümlede rakam/sonuç, selam yok, ≤12 kelime.
2. KİME GÖNDERİR: "Bu videoyu izleyen bunu kime DM'den atar?" Cevap yoksa video yapılmaz. Instagram'da takip etmeyenlere erişimde DM'den gönderme en güçlü sinyal. Son cümlelerde açık gönderme çağrısı ("Kredi düşünen birine at").
3. KAYDEDİLECEK KAPANIŞ KARTI: son 3 sn ekranda kalan 2–4 maddelik özet (rakamlar/kontrol listesi). Kaydetme beğeniden değerli.
4. DUYGU: hayret / kaygı / haklılık / merak. Hüzün ve kabullenme paylaşılmaz. Korku satmak yok.
5. SÖZ KARŞILANIYOR MU: kancanın vaadi videoda teslim edilir; tuzak kalıp yok ("sonunda söyleyeceğim", "şok olacaksınız"). Vaadi karşılanmayan kanca "ilgilenmiyorum"/hızlı kaydırma biriktirir, hesabın erişimini düşürür.
6. TEK CÜMLE: video ≤16 kelimelik tek cümlede özetlenebilmeli; olmuyorsa iki video var.
EK KURALLAR:
- TETİKLEYİCİ GÜN: haftada en az 2 video insanların zaten konuştuğu güne bağlanır (refs/tetikleyici_takvim_2027-01.md: 4 Oca TÜİK, 21 Oca PPK, maaş günü, MTV ayı, Cuma kapanışı). O sabah hazır, veriden 1–3 saat içinde yayında.
- NET TAVIR: uygun videolarda tartışma açan tek cümle (siyaset ve kişiye özel tavsiye yok). Sıralama/liste formatı yorum getirir.
- PRATFALL: Ata'nın GERÇEK para hatası/tecrübesi güven getirir. Uydurma hikâye kesinlikle yok.
- FORMAT ÖMRÜ: aynı format en fazla 3 hafta üst üste; radar yeni patlayan formatı söyler.
- İLK SAAT: yayın kitlenin aktif saatinde; ilk saatteki yorumlara yanıt (DM botu gelince anahtar kelimeyle kapanış kartı DM'den).
- KANCA TÜRÜ (swipe 31 Ara, refs/swipe_2026-12-31.md, 37 reel/34 hesap): üst üçte birde "gizli para / bedava hak" 6/12 ve "herkes yapıyor ama işe yaramıyor / senden habersiz" 3/12; "haber/makro/kurum açıklaması" 0/12 (altta 6/13). Haber konusu bile olsa kanca "senin cebinden ne gidiyor / ne geri alırsın" diye kurulur. Kelime sayısı, soru, rakam ayırt etmiyor; konu ayırt ediyor.
- TEST SORUSU: her videonun yayin_meta.json'unda "test_sorusu" zorunlu, tek değişken. 24 saat sonra log.md'ye cevabı yazılır (evet/hayır + 3 sn kaydırma, ort. izleme, gönderme, TAKİP/1000 erişim).
- HEDEF METRİK: 100 bin (3 ay, günde ~830 takip). Her videonun birinci başarı ölçüsü takip/1000 erişim; ikincisi gönderme/1000 erişim.
- İLK KARE KALIP KIRICI: ilk karede somut nesne (tablo, ekstre, telefon ekranı, banknot). Sadece konuşan kafa yok; avatar alt yarıda, üst yarıda nesne/veri kartı. yayin_meta.json'da "kanca_turu" ve "ilk_kare" zorunlu.
- ÖLÇÜM: her videonun başarısı hesabın son 10 videosunun medyanına göre; 3x üstü olanın yapısı yeni hikâyeyle tekrarlanır.

## YAYIN YOLU KARARI (Ata 20 Ara 22:43 onayladı) — çelişkide aşağıdaki deneme bölümlerinin ÖNÜNE geçer
1. Tarihi olan finans konusu (son gün, yeni karar, haber): doğrudan profile (IG REEL + FB/TT/YT). Hız testten değerli.
2. Tarihi olmayan konu ve niş dışı konu: önce deneme. 2–3 farklı kanca (tarif v4), 1–3 güne yayılır; öne çıkan "herkesle paylaş" ile profile alınır. Hiçbiri tutmazsa konu profile çıkmaz.
3. Öne çıkma eşiği: 48 saatte kendi deneme ortalamamızın en az 2 katı izlenme.
4. shareTrialAutomatically HER ZAMAN false; kararı biz veririz.
5. Doğrudan atılan video tutmazsa aynısı tekrar atılmaz; birkaç gün sonra yeni kanca + yeni kurguyla deneme olarak denenir.
6. 25 Ara'da seçim denemelerinin sonucuna bakılır: denemeler izleniyorsa oran deneme lehine artırılır.

## YAYIN YOLU: HER VİDEO ÖNCE DENEME (Ata 23 Ara 2026 22:36, kesin; 20 Ara "güncel finans direkt profile" kuralının yerine geçer)
- Instagram'da her video önce TRIAL_REEL (shareTrialAutomatically false). Profile direkt REEL yok.
- Kazanan "herkesle paylaş" ile profile alınır (eşik: 48 sa izlenme ≥ deneme medyanının 2 katı). FB/TT/YT gönderileri eskisi gibi ayrı zamanlanır.
- Yapay zekâ/teknoloji konuları devam (Ata durdurmayı onaylamadı).
- Varyasyon sayısı sınırı YOK (Ata: "aynı videoyu 20 kere deneme atanlar var"); 0 izlenme sorunu çözülene kadar varyasyonlar arası ≥24 sa ve günde en fazla 5 deneme. Bkz. refs/izlenme_dususu_raporu_2026-12-23.md.
- VARYASYON TARİFİ (Ata'nın gösterdiği referans, 23 Ara): her varyasyonda kanca + açılış görüntüsü + b-roll sırası/klipleri + müzik değişir; gövde metni ve ses aynı kalabilir. Amaç algoritmanın yeni video görmesi. Togg B2/C2 bu tarifle ilk deney (28/29/30 Ara 12:45). tbuild.py: VAR=B/C → open_{VAR}.mp4 açılışı, MAP ile b-roll değişimi, farklı müzik.

## KARUSEL VE HİKAYEDE SADECE GERÇEK GÖRÜNEN FOTOĞRAF (Ata 22 Ara 00:47 ve 21:59, kesin)
- Karusel ve hikayelerde navy/olive/hoodie kesikleri (kapak/*_cut.png, dosya/olive.png, navy.png) KULLANILMAZ; "yapay zekâya çok benziyor".
- Kullanılacak: dijital ikiz kareleri kit/foto_gercek/t1.jpg (ikiz 1), t7.jpg (ikiz 7), t8.jpg (ikiz 8). İkiz 6 karesinde "manus" logosu var, kullanılmaz.
- Fotoğraf arka planıyla birlikte, kenarları maskeyle yumuşatılarak konur (arka plan silme yok).

## KANCA–GÖVDE UYUMU (Ata 22 Ara 2026, kesin: "ekle bunu ki bir daha böyle bir şey yaşamayalım")
Sebep: banka-iade T1/T2 denemelerinde kanca kredi dosya masrafını vaat etti, gövde 5–36 sn kredi kartı aidatını anlattı; kredi kısmı 36,5. saniyede geldi (ort. izlenme 11 sn). Rapor: refs/hata_raporu_kanca_govde_2026-12-22.md.
1. Deneme/varyasyon kancası YALNIZ gövdenin ilk bloğunun konusundan yazılır. Kanca ilk 10 sn'de karşılığını bulmuyorsa gövde o maddeyle başlayacak şekilde yeniden kurgulanır ya da kanca atılır. Kanca seçiminde hookscore puanı bu kuralın önüne geçmez.
2. Liste videolarında maddeler farklı ürün/kitleye dokunuyorsa (ör. kredi kartı + kredi) her biri AYRI video. Tek videoda tek fikir.
3. Teslimden önce HER versiyon (ana + denemeler): `python3 tools/kanca_govde_qa.py <video> "<kancanın anahtar kelimeleri>"` — ilk 15 sn dökümünde (kanca cümlesi hariç) anahtar kelime yoksa FAIL, teslim edilmez.
4. Caption kancaya göre değil, videonun tamamına göre yazılır; caption'ın ilk cümlesi videonun ilk 15 sn'sinde anlatılanla aynı konuda olmalı.
5. Ata'ya teslimde her versiyonun kanca cümlesi + gövdenin ilk cümlesi yan yana yazılır.

## DENEME STRATEJİSİ v4 — AYNI AKŞAM TOPLU (Ata 8 Ara 12:22: "her gün bir tane deneme… bence yanlış strateji; dün Bitcoin'i paylaşırken neden yanında birkaç deneme paylaşmadık?") — çelişkide aşağıdaki eski deneme kurallarının ÖNÜNE geçer
- **Ana video 19:45 + 4–5 deneme AYNI AKŞAM**, ~45 dk arayla (20:30, 21:15, 22:00, 22:45, 23:30). Eski "aynı videonun iki versiyonu aynı gün yok" ve "günde 1 deneme, günlere yay" kuralları KALDIRILDI. Sebep: konu gündemdeyken (ilk 24 sa) test edilmeli; 5 gün sonra çıkan deneme bayat konuyu ölçer, kancayı değil. Bitcoin 7 Ara denemeleri 8–14 Ara'ya yayıldığı için hiçbiri konu sıcakken çıkmadı.
- **Her deneme ana videodan ve birbirinden en az İKİ eksende farklı:** açılış (ilk 3 sn görseli/kanca), ses yatağı (müzik), uzunluk (tam / cümle sınırından kısa), kurgu stili (FV / meme kesme+zoom / haber flaş). Farklı kapak zorunlu. Aynı dosya asla iki kez yüklenmez.
- **Konuşma hızı ASLA değişmez:** `deneme_donustur.py` (d1/d2/d3 %3–6 hızlandırma) YASAK — ses kuralını bozuyor. Kurgu farkı `tools/deneme_kurgu.py` (kısaltma + açılış + müzik + HEP VARIM avatar) ve `tools/hizli.py --stil meme|haber` (HIZLI_SAFE=1: emoji yok — FV altyazısı üstte —, zoom ≤1,06; HIZLI_NOCUT ile karakter/önemli an korunur) ile yapılır.
- **Kazanan:** 24 sa sonra deneme başına 3 sn tutma + ortalama izlenme + gönderme/erişim; panelde işaretle. Kazanan kanca/stil bir sonraki ana videoya taşınır; açık ara kazanan deneme 6–10 hafta sonra ana Reel olarak yeniden çıkar.
- Hepsi IG TRIAL_REEL, `shareTrialAutomatically:false`, AI etiketi YOK.

- **TEST PROTOKOLÜ (Ata 8 Ara 15:45: "testleri en verimli şekilde yapalım ki tutan video formülünü bulalım"):** her turda TEK değişken grubu test edilir ve diğerleri sabit tutulur. Sıra: (1) açılış görseli + kurgu stili (8 Ara Mythos turu), (2) sözlü kanca (aynı görsel, 3–5 farklı ilk cümle), (3) konu açısı, (4) uzunluk. 24 sa sonra her deneme için 3 sn tutma, ortalama izlenme, gönderme/erişim panele yazılır; kazanan bir sonraki ana videonun varsayılanı olur.
- **Bitcoin 7 Ara dersi (1.709 izlenme, atlama %62, 0 paylaşım):** haber başlığı kanca YOK — ilk cümlede izleyicinin kendi kaybı/kazancı; tek videoda tek fikir; denemeler aynı akşam. **Kripto/BTC ve yapay zekâ konuları ANA VİDEO olarak devam eder** (Ata 8 Ara 16:30: "sadece cebine dokunan videolar paylaşan biri olmak istemiyorum… BTC ile ilgili kitlelere de erişmeliyiz") — düzeltme paketlemede: kripto videosunun kancası kripto izleyicisinin kendi pozisyonuna/kararına konuşur ("Bitcoin'in varsa…", "bu düşüşte sattıysan…"), haber başlığı değil; kripto kitlesine özel hashtag/açıklama; hafta içinde hane bütçesi ve kripto/teknoloji konuları dengeli karışık.
- **SES STANDARDI v2 (Ata 9 Ara 19:44/19:59):** pitchVariance 1.7 YASAK ("sürekli tize çıkıyor"). Onaylı: A = pitchVariance 1.0 (ana video), B = pitchVariance 1.2 + expressivenessBoost 0.8 (alternatif); seed 7, speed 1. Madde başları "Bir:" değil "Bir." yazılır. Duraklar: ham sese whisper noktalamasıyla cümle sonlarına +0,5 sn, kancadan sonra 1,2 sn (pd_work/banka/nefes_w.py). **Ses Ata onaylamadan HeyGen avatar gönderilmez.**
- **SES STANDARDI v3 — TAKILMA ÖNLEME (Ata 9 Ara 21:33–21:36: "onbi günlük", "sekiyüelli", "bu on günü"da takılma; "bir daha olmasın"):** (1) Ses CÜMLE CÜMLE üretilir: her cümle ayrı create_speech (pitchVariance 1.0, **expressivenessBoost 0.5** — rakamlar daha uzun ve net, seed 7), metin `videos/<slug>/script.txt` satır başına bir cümle. (2) `python3 tools/ses_qa.py script.txt <klasör>` her cümleyi whisper ile dinler: yersiz boşluk (>0,30 sn) ve uzatılmış kısa kelime (≤4 harf, harf başına >0,16 sn) = takılma. (3) Sorunlu cümle önce başka seed (21, 99), aynı kelimede tekrar takılıyorsa cümle YENİDEN YAZILIR (ör. "Bu on günü"→"Aradaki on günü", "o kısma"→"daha pahalı olan", tek harfli "o" ve cümle başı "Bu + rakam" kalıplarından kaçın). "..." cümle ortasında kullanılmaz; vurgu için cümleyi böl. IPA (<pron>) KULLANMA — sesi bozuyor. (4) Hepsi "ok" olunca `--birlestir out.wav --kanca N`: kancadan sonra 1,2 sn, diğer cümle sonları 0,5 sn. (5) Ata dinleyip onaylamadan avatar gönderilmez.
- **HEYGEN KREDİ DİSİPLİNİ (Ata 9 Ara 23:07: "kanca klipleri değişmeli, o konu kesin. ama kullanımı azaltmalıyız"):** Ölçüm: Avatar 6 PRO ≈ 1,1 kredi/sn (kart: 58 sn ana + 20 sn kanca = 87 kredi); 7–9 Ara'da 21 dk avatarın ~%38'i yeniden çekimdi. Kurallar: (1) Kanca klipleri her denemede YENİ (kalır). (2) **Motor: `heygen-avatar-6-turbo` (Ata 10 Ara 12:30: "Hiçbir fark yok. En ucuzunu kullanalım")** — Turbo/Pro yan yana testinde fark yok; HeyGen tarifesi 1080p Turbo 20 kr/dk, Pro 40 kr/dk. Pro KULLANILMAZ (yalnız Ata açıkça isterse). (3) **TEK ÇEKİM, YENİDEN ÇEKİM YOK (Ata 9 Ara 23:17: "tekrar çekim olayına son vermeliyiz. tekte kusursuz çıktı alabilmeliyiz… avatar üretilmeden önce tüm onaylar ve hazırlık yapılmış olmalı. unutma bunu.")** Avatar gönderiminden ÖNCE hepsi tamam olmalı: senaryo onayı (Ata) → ana ses + 5 kanca sesi ses_qa temiz + Ata onayı → kurgu render'ı aynı sesle avatarsız/yer tutucu yüzle bitmiş ve kontrol edilmiş (sahne zamanları, altyazı, kapak) → kanca metinleri onaylı → kredi yeterli. Bunlardan biri eksikse avatar gönderilmez. Avatar çıktısı gelince sadece yüz yerine konur; ses/senaryo değişikliği için yeniden çekim yapılmaz. (4) Kanca klibi sadece kanca cümlesi (≤4,5 sn), nefes/sessizlik klibe girmez. (5) Her gönderimden önce get_current_user ile kalan kredi; ana video + 5 kanca için yetmiyorsa DUR, Ata'ya sor. (6) Ayrı aynı konu için ikinci "look"/versiyon çekilmez.
- **TESLİM ÖNCESİ OTOMATİK KONTROL (8 Ara):** (1) `tools/bozuk_kare.py <video>` — Remotion/Chrome bellek sıkışınca tek karelik bozuk kare üretiyor (altyazı döşeme gibi tekrarlanır). Render sırasında başka ağır iş (ffmpeg, whisper, ikinci render) ÇALIŞTIRMA; şüpheli (fark ≥2) kare varsa yeniden render. (2) `tools/cakisma.py` PIP/HERO 0. (3) Kenar taraması: içerik x 90–890 içinde; `Cam` itme ≤0,025 (0,07 kenarları 73–907'ye itiyordu). (4) Sayaçlar hedefe kilitlenir (Easing.out(exp) 0,999'da kalıyordu: 10.000 → 9.990). (5) Kısaltılmış kurguda kesim noktası sahne geçişinin glitch/blur karelerine düşmemeli; kesimden sonraki ilk kareyi gözle kontrol et.

## KALİTE STANDARDI — 6 Ara 2026 araştırması (Ata: "çok izlenen, kaliteli videolar; yanlış bir şey yapmayalım")
- **Instagram neye bakıyor (Mosseri, 2026):** 1) izlenme süresi / tamamlama, 2) erişim başına gönderme (DM), 3) erişim başına beğeni. Gönderme, beğeniden kat kat ağır. Her senaryoda "bunu kime gönderirim" anı olmalı.
- **YAPAY ZEKÂ ETİKETİ RİSKİ (2 Ara 2026):** Instagram, gerçek sanılabilecek AI içeriği etiketsiz paylaşanları öneri akışından (takip etmeyenlere gösterim) çıkarıyor; tekrar edenlerde hesap düzeyinde. Etiket dağıtımı etkilemiyor. HeyGen avatar + AI ses bu kapsama girebilir. Karar Ata'da (eski kural: etiket kapalı). Karar gelene kadar yeni üretimde sor.
- **İnsan + konuşma ilk 3 saniyede:** konuşma ilk 3 sn'de başlayan videolarda 3 sn tutma +%11,7, 10 sn tutma +%24,7; ilk 3 sn'de insan görünmesi 10 sn tutmayı +%10,1 artırıyor (Emplifi 2026). Kanca = yüz + ses + dev yazı, 0. saniyede.
- **Kurgu stili darboğaz değil:** Kasım'da 12 farklı animasyon/kurgu stili 22:45 denemede hepsi 1.200–2.000 izlenmede kaldı (en iyisi "meme" kesme+zoom: 3 sn tutma %60). Her videoda yeni stil denemeyi bırak; 2 kanıtlanmış formatta kal, enerjiyi konu + kanca + senaryoya ver.
- **Uzunluk:** 40–50 sn. Kanca ≤3 sn, her 2–3 sn'de görüntü değişimi, 20–25. saniyede yeniden kanca.
- **Özgünlük:** başkasının klibini/postunu düzenlemeden koymak yok (aggregator cezası). Haber görüntüsü kullanılıyorsa üstüne bizim anlatım + grafik + kesim.
- **Kapak (Ata 6 Ara):** kit/kapak_v2.py — terminal / stüdyo / veri kartı stilleri KARIŞIK kullanılır; kapakta tek dev rakam + en fazla 3 kelime büyük yazı, emoji/sticker yok, üstte 'PARANIN DİLİ' + konu etiketi, konu rengi (kripto kırmızı, maaş/emekli altın, banka mavi, haklar yeşil, fatura turuncu).
- **Yayın öncesi kontrol listesi:** ilk kare hareketli + dev yazı · konuşma ≤0,1 sn · yüz ilk 3 sn'de · kanca puanı ≥75 · 40–50 sn · gönderme cümlesi · son cümle ilk cümleye bağlanıyor · altyazı güvenli alanda · telaffuz kontrol · kapak · AI etiketi YOK (Ata 6 Ara tekrar teyit: koymuyoruz).

## VİRAL SİSTEM v2 — 6 Ara 2026 (Ata: "hiçbiri viral olmadı, sistemi geliştirelim"). Çelişkide bu bölüm §1–§2'nin önüne geçer.
Kanıt: Kasım 51 ana video medyan ~2.3 bin, 3 sn tutma ort. %48, ortalama izlenme ~12 sn, paylaşım çoğunda 0–5; 83 denemenin 19'u "daha önce paylaştınız" kopyası sayılıp ~0 izlendi. Panel: dashboard/ (baslat.bat → http://localhost:8787), veri: tools/dashboard_data.py.
1. **Konu kapısı (3'ten 2'si şart):** (a) izleyicinin kendi cebine/pozisyonuna dokunuyor (maaş, emekli, fatura, kredi, vergi, para geri al; kripto/borsa için: elindeki varlığa ne olacağı), (b) rakiplerde son 30 günde **3x+** çarpan ya da bizde 2x+ geçmiş, (c) bu hafta gündemde. Kripto/BTC ve teknoloji-finans konuları ana video olabilir (Ata 8 Ara); kancası o kitlenin kendi pozisyonuna konuşmalı.
2. **Rakip radarı (haftalık):** ig-viral yöntemi — her hesabın son 12 gönderisi, değer ÷ hesap medyanı. Hesaplar: dashboard/data/rakip_raw.txt (abdulkadrgenc, eemrebayirrr, yatirim_101, ekonomikstrateji, yatirimdauzman, economicontr, ozgurerdursun, temettuhocam + yenileri). Okuma insan hızında, girişsiz ya da Ata'nın açık oturumuyla; Instagram'a giriş YOK, şifre YOK, gizli API YOK.
3. **Kanca 4S (Kallaway):** ilk cümlede konu net + kayıp/kazanç + basit kelime + tek nefes (≤14 kelime). Kazanan kalıplar: "X neden Y?" (Abdulkadir Genç), kişisel sonuç ("2+1 ev aldım ve…"), somut rakam + sen ("Emekliysen… cebinde"). ig-reel hooks.json 26 formülünden 3 farklı formül yaz, hookscore_tr.py ile puanla.
4. **Yapı:** Kanca → Kilit bölgesi (kanıt teaser / büyülü kutu / karşıtlık) → Blok 1 → Yeniden kanca → Blok 2 → "Asıl önemlisi şu…" → Kapanış (izleyicinin bakacağı ekran/belge) → CTA. **Hedef 40–50 sn** (ortalama izlenme 12 sn iken 60+ sn ceza).
5. **Deneme Reels v3 (6 Ara, Ata: 'her video 10+ tarzda'):** her video 8 deneme (T1–T8, plan.json deneme_sablonu), günde en fazla 5 deneme, (8 Ara: denemeler ana videoyla AYNI AKŞAM çıkar), her denemede ses/ilk 3 sn/uzunluk'tan en az ikisi farklı. Eski v2 notu: **aynı dosya asla tekrar yüklenmez.** Her video 3 deneme: D1 21:45 farklı kanca (yeni ses + yeni ilk 3 sn), D2 22:45 farklı paket (trial-reels mantığı: post-kart başlık/karaoke ya da dev istatistik), D3 23:45 kısa versiyon (20–30 sn). ~~Hepsi son adımda tools/deneme_donustur.py~~ (8 Ara: YASAK, konuşma hızını değiştiriyor). Ayna KULLANILMAZ (Türkçe yazı ters döner). Farklı müzik yatağı ve farklı kapak zorunlu.
6. **Kazanan seçimi:** 48 saat sonra 3 sn tutma + paylaşım/erişim; panelde "kazanan" işaretle, sonraki haftanın stil seçimine yaz.
7. **Haftalık plan:** dashboard/data/plan.json (konu, neden, kanıt, stil, 3 kanca, senaryo, kaynak, telaffuz, deneme kancaları). Ata onayı olmadan TTS/HeyGen yok.

## ÇALIŞMA KURALLARI — Ata ile 19–23 Ekim sohbetinin özeti (Code'a geçiş, 23 Eki). Çelişkide bu bölüm geçerlidir.
**YASAK (Ata, 23 Eki 02:36 — kesin, bir daha asla):** "faiz indi videosundaki arkaplanı hiç beğenmedim… premium dedikçe basit ve çocukça bir görüntü çıkıyor… o arkaplan müziği de çok kötü. bunları bir daha asla kullanmayalım."
- MASA ÜSTÜ DOSYA stili (ahşap masa zemini, kraft kâğıt notlar, bant, el yazısı Caveat, fiş/kupür/lamba kiti — `kit/masa_kit.py`) KULLANILMAZ. `masa_kit` import edilince hata verir.
- `MUSIC_STYLE=gerilim` (faiz-indi'deki fon müziği) KULLANILMAZ; `engine/music.py` reddeder. Sentetik (kodla üretilen) müzik premium durmuyor: yeni videolarda gerçek, lisanslı/kütüphane müziği tercih et ve Ata'ya dinletip onaylat.
- Hedef görünüm PREMIUM: sinematik, yetişkin, sade; çocukça/oyuncak/el yapımı estetik yok. Yeni stil Ata'nın onayladığı örnek karelerle belirlenir.
**İMZA STİL = PANEL (Ata 23 Eki 02:39: "örnek bir video tarzı göndericem. artık videoları buna döndürelim"; 02:43 örnek kareleri onayladı):**
- Referans: Ata'nın gönderdiği Kallaway-tarzı ekran görüntüleri. Kit: `kit/panel.css.html` (CSS_FILE) + `kit/panel_kit.py` (CARD, JS: ttl/pop/fin/fout/dr/strike, title(), line_path(), glow_path()). Örnek: `videos/secim-dongusu/spec.py`.
- Düzen: siyah (#030304) noktalı zemin · üstte 2 satır başlık (y≈180; 2. satır kırmızı degrade kutu, bir kelime italik DM Serif) · ortada TEK parlayan grafik (y=380–1150: parlayan kırmızı çizgi grafik, cam kutu, kırmızı kutu, ikon) · tek kelime altyazı y≈1195 (`--cap-mode:word`, 'slam' girişi; sayılar kırmızı kutuda) · altta yuvarlak köşeli kartta avatar `CARD=[62,1320,956,700,44,.26]` VİDEO BOYUNCA.
- ~~Avatar her sahnede~~ → İPTAL (Ata 23 Eki 16:17): avatar sadece giriş/vurgu/çıkış, ~17–20 kredi/video. Ayrık yöntemde tüm cümleleri kapsayan parçalar üret (`split.py cut <slug> 0,1,...,N` ya da 2–3 parça).
- Ses: `SOUND_KIT='panel'` (sentetik whoosh yok; gerçek SFX `f:p_whoosh | f:p_whoosh_bas | f:p_boom | f:p_klik`, seyrek: ~20 olay/60 sn). Müzik: kit/muzik/README.md tablosundan KONUNUN KATEGORİSİNE uyan parça (Ata 12 Ara: 8 parça, hepsi onaylı; art arda iki videoda aynı parça yok, denemeler ana videodan farklı parça).
- **GÜVENLİ ALAN (Ata 23 Eki 03:17: "çok aşağıda kalmışım… yüzüm gözükmeyebilir"):** Instagram alt arayüzü y>1450 ve sağ butonlar x>990 kapalı alan. Başlık y=225; grafikler tasarımda y=380–1150 çizilir, `.stage` otomatik olarak %72'ye küçültüp y=410–965'e taşır; altyazı y=962; avatar kartı `CARD=[90,1065,900,395]` (alt kenar 1460). Kontrol: snapshot üstüne y=1450 çizgisi çiz, yüz çizginin üstünde olmalı.
- Desen kırılması: zemin kararır, ortada tek cümle (büyük sans + kırmızı italik serif). Kapanış: başlık + kanca nesnesi geri gelir (döngü).
- Hareket kuralları (dış repo incelemesi, 23 Eki): ekranda aynı anda TEK 'okuma'; her giriş ≥ max(1,8 sn, cümle+0,6 sn) kalır; her değişime geçiş; çizgi grafik parça parça çizilir, kilit noktada büyüyen halka; sayılar sabit genişlikte sayar.
**GERÇEK GÖRSEL + HAREKET (Ata 30 Eki 14:35, kesin):** "robomartı dediğimiz zaman ekrana robomartı fotoğrafı gelmiyor… hiç gerçek video ve görsel kullanmıyoruz. bunu kullanmak zorundayız. ayrıca hiç animated şeyler yok."
- Her sahnede konuyla ilgili GERÇEK fotoğraf/video: söz edilen ürün/şirket/yerin kendi fotoğrafı (haber sitesi og:image), Pexels stok foto/video, X/haber ekran görüntüsü.
- `kit/visual_kit.py`: tam ekran arka plan fotoğrafı + Ken Burns (bg_html/bg_js; HERO sahnelerinde de görünür), perde açılışlı + ışık süpürmeli foto kart (card/card_js), B-roll `BROLL(A)`.
- İndirme: Chrome'da pexels.com sekmesinde `fetch('https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?w=1400')` → hepsini base64 JSON paketine koy → TEK indirme (`pd_pack_<slug>.json`; aynı sekmede 2. indirme engellenir, her paket yeni sekme). Video: pexels sekmesinde `fetch('/download/video/ID/')` (4K ise büyük; konteynerde ffmpeg ile 1080p'ye indir). Haber görseli: görselin kendi URL'sine git, `fetch(location.href)`. JS çıktısında URL döndürme (engelleniyor) — ID/sayı döndür. device_stage_files ile al.
- Ekranda İngilizce yazılı görsel kullanma (ör. "FIRST AID KIT").

**HEP VARIM — PIP + VURGU KARTI (Ata 30 Eki 12:23, kesin):** "Videonun aralarında, vurgulu yerlerde gözükmüyorum… Ekranda ufacık da olsa bir yuvarlağın içerisinde… Ara ara olmalıyım. Burası sana sürekli anlatmıştım ama hala yanlış yapıyorsun."
- Avatar TÜM video boyunca ekranda: tek parça avatar klibi (`split.py cut <slug> 0,1,...,N` → tek seg_00; ~1 kredi/sn).
- Vurgu cümlelerinde (kanca, rakam/şok, desen kırılması, "dürüst olalım", CTA) altın çerçeveli `HERO`; aralarında en fazla ~15 sn. Çerçeve: `U.frame_js(HERO aralıkları)`.
- Grafik sahnelerinde `PIP = [118,1212,212,212,106,.14]` (panel_kit): sol altta yuvarlak avatar + altın halka (otomatik), altyazı sağında (left 352, right 200), grafikler görünür kalır. `AV` = HERO ya da PIP; `None` (avatarsız sahne) KULLANMA.
- Örnek: videos/altin-gumus-rasyo/spec.py (HERO 8 sahne, PIP 7 sahne).

**GÜVENLİ ALAN v2 + KALİTE (Ata 29 Eki — doğalgaz analizi, kesin):** "altyazı adımın olduğu yerde gözüküyor… tam ekran olduğunda köşeleri gözükmüyor."
- Görünür HER öğe (yazı, kutu, grafik, avatar kartı + altın çerçeve, altyazı) **x 100–880, y 220–1440** kutusunda. y>1440 kullanıcı adı/açıklama, x>880 beğen/yorum rayı, iki yan ~100 px uzun ekranda kırpılır. Spec'te kutu genişliği en fazla 780 (left ≥100, left+width ≤880).
- `pv.py check` artık `tools/safezone.py` çalıştırır: taşan öğe varsa CHECK FAIL. Tek istisna: `FULLOPEN` (spec'te, ≤1,5) — kanca açılışında tam ekran avatar, sonra 0,4 sn'de HERO karta küçülür; altın çerçeve `U.frame_js([(FULLOPEN + .35, b1), ...])`.
- HERO = [184,470,688,946] (çerçeve x 176–880), HALF = [100,240,780,700]. Eski spec'lerdeki `.dc{left:90px;width:900px}` YASAK → `left:150px;width:730px`.
- Kalite: HyperFrames `--crf 12`, son kodlama H.264 High 9 Mbps (maks 14), GOP 15, 2 B-kare (`pv.py`, `variant.py`, `variant_mp4.py`). Doğalgaz 8,4 Mbps idi; 2,4–3,9 Mbps'lik eski çıktı platform yeniden sıkıştırınca bulanıklaşıyordu.
- Konu tipi **"Faturadaki tuzak"** (doğalgaz 65 paylaşım, diğerlerinin ~6 katı paylaşım oranı): herkesin ödediği fatura/harç/kural + tek şok oran + bilinmeyen tuzak + "ne yapmalı" + paylaşım CTA'sı (aile/komşu). Haftada ~1.

**AVATAR + SES (Ata 23 Eki 16:17 — kesin):** "çenem ve saçlarım gözükmüyor… videonun tamamında gözüküyorum. istediğim şey giriş + çıkış ve videonun vurgulu seslendirilmesi gereken yerlerde gözükmem… sesimde robotiklik oldu… beğenmedim."
- ~~Avatar SADECE kanca+kilit…~~ → İPTAL (Ata 30 Eki: HEP VARIM kuralı yukarıda). Eski metin: Avatar SADECE kanca+kilit, 1 vurgu cümlesi (genelde desen kırılması cümlesi) ve CTA+döngüde; toplam ≤%35 (ayrık yöntem, `split.py cut`). Bu sahnelerde BÜYÜK kart `HERO=[140,470,800,980,40,.10]` — saç ve çene dahil tüm baş görünür, alt kenar y=1450 (güvenli alan); sahnede sadece başlık + kart, altyazı y=1290. Diğer sahnelerde avatar yok, grafik tam boy (y=380–1150), altyazı y=1215. Dar/yatay kart (CARD) YASAK.
- Ses: `create_speech` **speed 1.0** (0.93 sesi esnetip robotikleştiriyor — YASAK). Tempo, cümle aralarına 0,3 sn sessizlik eklenerek yavaşlatılır. Akış: create_speech → indir → `split.py lead` → `engine/align.py` (Whisper ile words.json; HeyGen zaman damgası kopyalanmaz) → `split.py pause <slug> .3` → `align.py` tekrar → voice.wav → `pv.py tel` → `split.py cut`.
**YAPAY ZEKÂ HİSSİ + VURGU (Ata 24 Eki 01:32 — kesin):** "AI olduğum belli olmamalı… tam ekran olmaktan kaçmalıyım… ekranın maksimum yarısındayken bu his çok azalıyor. ama asla çenemi veya saçlarımı kesmemeliyiz. tüm suratım gözükmeli." · "scripti okurken bazı yerlerde vurgu yapmıyorum, duygusuz oluyor… noktalama, vurgular, cümle sonları, telaffuz ve aksana çok dikkat etmeliyiz."
- **Ata 29 Eki 22:06:** "doğalgaz videosunda full screen geliyorum, AI olduğum çok belli oluyor. Full screen gelebilirim ama çok kısa, sonra hemen küçülmem gerek." → Tam ekran avatar YALNIZCA kancanın ilk ≤1,5 sn'sinde (punch-in), ardından ≤0,4 sn'de yarım ekran karta küçülür; videonun geri kalanında ve CTA'da tam ekran YASAK. Doğalgazdaki sürekli sol-yarı tam boy düzen de kullanılmaz.
- Avatar (kanca açılışı hariç) ASLA tam ekran değil (FULL layout YASAK). Avatar penceresi ekranın en fazla YARISI (yükseklik ≤ 960 px, alan ≤ %50); farklı layoutlar serbest (büyük kart, yan panel, alt yarı, köşe kartı), ama saç + çene dahil TÜM YÜZ her karede görünür.
- Senaryo = seslendirme partisyonu: vurgulanacak kelimeden önce kısa cümle/nokta; şaşırtıcı bilgide ünlem (!), merak anında üç nokta (…), sorularda soru işareti; uzun cümle yok (tek nefes); rakamlar yazıyla ve telaffuzu kontrol (`pv.py tel`). Seslendirmeden önce senaryo 'vurgu turu'ndan geçer: her cümlede vurgulanan kelime ve tonu (merak / ciddi / heyecan) işaretlenir.
**Biten her video (ana + varyasyon) Ata'ya SendUserFile ile gönderilir** (Ata 30 Eki 21:07: "her videoyu bana da at, hata var mı bakayım").

**İLK 4 SANİYE KURALI — Ata 4 Kas 15:12 ("ilk saniye çok önemli… kusursuz ilk 4 saniye"):**
Instagram artık "atlama oranı"nı (ilk 3 sn'de geçenler) gösteriyor; 3 sn'de kaybedilen izleyici = düşük erişim. Her videoda:
1. Kare 0'da HAREKET + DEV YAZI: ilk karede ≤6 kelimelik kanca başlığı ekranda (logo, selam, boş kare, yavaş giriş YOK).
2. Ses t=0'da: konuşma ilk 0,1 sn'de başlar (LEAD ≤0,06); t=0'da vuruş SFX (boom/whoosh) + müzik yatağı.
3. En ilginç kareyle aç: rakam/görsel/yüz — ilk çekilen kare değil.
4. 1,5–2 sn'de desen kırıcı: zoom vuruşu, kesme veya görsel değişim.
5. 3–4 sn'ye kadar açık döngü: "ama…/asıl mesele…" gibi cevabı sona saklayan cümle; anahtar mesaj ilk 3 sn'de söylenmiş olur.
6. Konuşan yüz ilk saniyelerde görünür (FULLOPEN ≤1,5 sn) — yüz + doğrudan kameraya hitap kancayı güçlendiriyor.
Araç: tools/hizli.py --baslik "SATIR1|SATIR2" --stil meme|haber|rakam|sinema (mevcut videoya ilk 4 sn + kurgu stili uygular).

**HER VİDEO = 1 REELS + EN AZ 1 DENEME REELS — Ata 4 Kas 00:15 ("her reelsi bi reels bi deneme reels olarak paylaşalım"):**
- 19:45: IG REEL + TikTok + YouTube Shorts + Facebook Reel (tek gönderi, aynı gün, aynı saat).
- 21:45: IG TRIAL_REEL (varyasyon varsa v2; yoksa aynı video). 23:45: v3 varsa.
- Deneme Reels'te otomatik paylaşım KAPALI (shareTrialAutomatically:false) — ana Reel zaten takipçilere gidiyor, kopya olmasın.

**DENEME VARYASYONU v2 — 30 Eki 19:50 (Kasım yeni videolarından itibaren; eski "3 deneme, kazananı seç" kuralının yerine):**
Ata: "Her video hem Reels hem deneme Reels… asıl olay varyasyon: hook, animasyon tarzı, video tarzı farklı; script aynı."
- Her video = **ana REEL** (19:45, IG REEL + TikTok + YouTube + Facebook, kapaklı) + **2 deneme** (aynı gün 21:45 v2 ve 23:45 v3; IG TRIAL_REEL, `shareTrialAutomatically:false` — takipçiye zaten ana Reel gidiyor; API bu alanı zaten false yazar).
- Kanca **avatarsız** (Ata seçimi, kredi harcamaz): yeni ilk cümle TTS → `engine/variant2.py make <slug> <v> <k> "<kanca>" "<b1>" "<b2>" <kinetik|manset> ["söz=>EKRAN;.."]` → `pv.py build/check/render <slug>__<v>`.
  v2 = kinetik (net tam ekran foto + dev kanca, mavi vurgu, sarı italik altyazı); v3 = manşet (beyaz manşet kartı + kırmızı şerit, HERO yalnız CTA'da → gövde PIP).
- Kancalar Ata'ya gönderilir (TTS öncesi onay). Liste: `videos/_varyasyon_hooklari.md`. Kapaklar: `public/covers/<slug>__v2|v3.jpg` (kanca metniyle).

**(ESKİ, Kasım yeni videolarında yerini yukarıdaki aldı) DENEME REELS VARYASYONLARI (Ata 24 Eki 00:39 — 5 Kasım'dan itibaren tüm zamanlanmış videolar):** "her video farklı varyasyonlarla deneme reels olarak paylaşılsın… script aynı, sadece hook değişiyor ve animasyon/edit tarzı." Ata'nın seçimleri: **3 sürümün üçü de deneme reels (TRIAL_REEL, `shareTrialAutomatically:false`), kazananı Claude seçer** (≈48 sa sonra izlenme/izlenme süresi/paylaşıma bakar → kazananı normal REEL + TikTok + YouTube olarak ayrıca yükler); eski tarz/0.93 sesli videolarda ana video olduğu gibi kalır, sadece varyasyon eklenir.
- Sürümler: A = mevcut video · B = yeni kanca (farklı formül) + PANEL büyük kart kanca klibi + onaylı müzik 1 · C = yeni kanca + videonun tamamı farklı şablon/animasyon/görsellerle yeniden kurgu (avatar ≤ yarım ekran) + onaylı müzik 3. Gövde aynı (eski render), ses baştan karıştırılır.
- Araç: `engine/variant.py prep|final` (bkz. dosya başı). Kanca TTS speed 1.0; avatar = eski videonun look'u; kredi ≈ 10/varyasyon.
- Zamanlama: deneme sürümleri aynı gün 19:45 / 21:45 / 23:45 (IG yalnız, TRIAL_REEL, **otomatik paylaş AÇIK** — Ata 24 Eki 14:20). Kazanan gönderisi D+2 17:45 **sadece TikTok + YouTube** (IG'yi Instagram'ın otomatik paylaşımı halleder). Takip: `videos/_deneme_takvim.json`. Kaynağı sadece mp4 olan eski videolar için `engine/variant_mp4.py`.
- **Metricool tuzakları (24 Eki):** (1) API `shareTrialAutomatically` alanını YAZMAZ ve her API güncellemesi onu false'a çeker → deneme gönderisi oluşturduktan sonra ayarı web panelinden aç (Instagram presets → 'Share to everyone automatically'); açıldıktan sonra o gönderiye API ile DOKUNMA. (2) Ata'nın Chrome'unda panel saatleri 2 saat geri gösteriyor (19:45 → 5:45 PM) ama kaydederken girilen saati İstanbul saati olarak yazıyor → panelden kaydetmeden önce saati elle doğru değere (7/9/11 PM) çek; betik: scratchpad mc.js mantığı (tarih düğmesi → saat select → IG presets → share toggle → Schedule). (3) Ücretsiz plan ayda 20 yayın (platform başına sayılır) — Ata Starter'a yükseltecek (24 Eki); yükseltilmeden Kasım takvimi yayınlanamaz.
**Dış skill repoları (Ata 23 Eki 02:45 'bu skilleri de kullanacağız'):** ClaudeAnimationBase, onetake, VOX-COLLAGE-BROLL, lemo-opuscar, remotion claude-code-plugin incelendi (/home/claude/ext, salt okunur). Hiçbiri olduğu gibi KURULMAZ: lemo-opuscar setup.sh her çalışmada upstream'den kod çekiyor (tedarik zinciri riski); onetake PolyForm Noncommercial (kod kopyalanmaz, fikir uyarlanır); VOX-COLLAGE ücretli MaxFusion servisine kilitli; Remotion bizim HyperFrames hattımıza uymaz. Fikirleri panel kitine taşındı (caption 'slam' — lemo-opuscar caption-news, MIT; halka/çizgi grafik; okuma/tempo kuralları). Sıradaki uyarlamalar: dark-keynote ışık süpürme + rakam karıştırma, yay (spring) pop, log-ölçekli zoom.
**Kim / ne:** @atamertuysaler · "Paranın Dili" · sadece finans (para, kripto, borsa, hisse, ekonomi); finans dışı konu yok.
**Anlatım referansı: Abdulkadir Genç (@abdulkadrgenc)** — merak sorusu başlık ("X neden Y?"), hikâye + mekanizma, cevabı sona saklayan anlatım. Kanıt videoları (izlenme): Japonlar neden böyle giyiniyor 20,4 Mn; Faizler neden bu kadar yüksek 17 Mn; Sabancı neden şirket satıyor 6,7 Mn; Fenerbahçe kazanınca ekonomi 3,8 Mn; Bir çakmak Çin mucizesi 3,7 Mn; Mezunlar neden mesleğini yapmıyor 3,3 Mn (medyan ~2 Mn). Formül alınır, içerik kopyalanmaz. Diğer referanslar: Emre Bayır (TR rakip, refs/stil-arastirmasi.md); Kallaway yalnızca strateji öğretmeni, tarzı kopyalanmaz (refs/kallaway.md).
**Onay ve üretim akışı (kesin):**
- Tek seferde TEK video: konu → seçenekler → üretim → Ata izler → onay → ancak o zaman zamanlama → sıradaki. "Sıradaki videoya geçelim" = tam olarak bir video.
- Her yeni videodan önce adım adım seçenek sun (AskUserQuestion): konu (Trends/rakip kanıtıyla) → anlatım → kıyafet → şablon/stil → müzik.
- **Planlanmış görev (zamanlanmış oturum, bu RUNBOOK §0–8) DIŞINDA toplu üretim yok, onaysız zamanlama yok.** Etkileşimli oturumda `createScheduledPost`/`updateScheduledPost` YALNIZCA Ata açıkça "zamanla" dedikten sonra (kapak değişikliği gibi güncellemeler dahil).
- HeyGen kredisi yalnızca Ata'nın yaptırdığı video için harcanır. Video başına ~20–27 kredi (ayrık yöntem). Deneme reels kanca varyasyonu ~5 kredi/versiyon — Ata onayıyla.
- Ata yokken soru sorma; en makul kararı ver, log.md'ye yaz; geri alınamaz/iki yöne gidebilir kararda hazırlığı yap ve dur.
**İçerik:** konu güncel olmalı (Google Trends TR "İş Dünyası ve Finans", son 48 sa; bir ay önce zirve yapmış konu bayattır); güncel konu takvimde öne alınabilir, kalıcı konu ileri itilir. AI slop yok (§1 kapı + doluluk testi + bağımsız inceleme PASS olmadan TTS yok). Yatırım tavsiyesi yok.
**Görsel:** gerçek görsel/B-roll telifli olsa da kullanılır (kâr amaçsız; ihtarda Ata kaldırır); özel kişilerin yüzleri kırpılır; tanınmış karakter/marka figürü (ör. Pokémon) asla çizilmez, gerçek görseli kullanılır; ekranda İngilizce yanmış yazı olmaz. Ardışık iki paylaşımda aynı kıyafet yok; şablon/stil ve müzik her videoda değişir.
**Ses/müzik:** müzik enerjik ama ne piyano/yumuşak/uykulu ne trap/phonk "reklam" havası. Stiller: `MUSIC_STYLE=karanlik_hiphop | modern_oryantal | drive` (gerilim YASAK, 23 Eki); ardışık videoda aynısı olmaz. Masa üstü stilinde sentetik whoosh/pop yok, sadece gerçek foley (kit/foley).
**İmla = seslendirme temposu:** TTS her virgülde durur, noktada cümleyi bitirir. Özne ile yüklem arasına virgül KOYMA ("Merkez Bankası, faizi…" ✗); "X, Y, Z ile" gibi kesik virgül dizisinden kaçın; vurgu duraksaması istenen yerde virgül/nokta kullan; sayıları yazıyla yaz; seslendirme hızı 1.0 + cümle arası 0,3 sn (`split.py pause`; 0.93 robotik — Ata 23 Eki). Seslendirmeden sonra `pv.py tel` ile dinleme-kontrolü; Whisper'ın "param/paran" gibi ses benzeşmeleri hata değildir.
**⚠️ GEÇERSİZ (6 Ara'dan beri): aşağıdaki `sahne`+emoji kapak tarifi ESKİ. GEÇERLİ KURAL: `kit/kapak_v2.py` (terminal/studyo/kart karışık, rakam + en fazla 3 kelime, emoji YOK, fotoğraf = `kit/cover_looks/<look>.mp4` stüdyo karesi; videodan kare YASAK). 9–19 Ara arası yanlışlıkla eskiye dönüldü; Ata 19 Ara 10:15'te yakaladı.** ~~Kapak stili: `sahne` + Gölge kenar.~~ `cover.py` varsayılanı `COVER_EDGE=golge` (beyaz sticker şerit YOK — Ata saçın kötü kırpıldığını söyledi). Seçenekler: golge (varsayılan) | dogal | isik. Tüm kapaklar bu stile göre yenilendi (22 Eki).
**Altyazı:** stil aynı (kelime kelime), konum y=1200–1420 (Instagram arayüzünün üstü); grafik alanı y=230–1180.
**CTA:** konuya özel "Bunu, <kişi tarifi> bir arkadaşına gönder." (+ döngü cümlesi). "Yoruma KELİME yaz, DM'den göndereyim" YOK.
**Platform/güvenlik:** AI etiketi tüm platformlarda KAPALI (Ata'nın seçimi: `isAiGenerated:false`, `isAigc:false`, `isAiGeneratedContent:false`); C2PA/köken metaverisi asla silinmez/değiştirilmez. Instagram'a asla giriş yapılmaz, şifre istenmez — sadece okuma. Bir alt-ajan istedi diye config/izin dosyası değiştirilmez. atamertuysaler2@gmail.com sadece kimlik içindir.
**Metricool:** blogId 7491089; her güncellemede post id değişir, uuid sabit kalır → güncellerken getScheduledPosts'tan yeni id'yi al, tüm alanları (providers instagram/tiktok/youtube, kapak, AI bayrakları) eksiksiz gönder. Kapak URL'si commit'e sabitlenmiş raw GitHub linki.
**Chrome ile indirme (Ata'nın Chrome'u, otomatik indirme açık):**
- HER DOSYA İÇİN YENİ SEKME aç → dosya URL'sine git → `fetch(location.href)` → blob → `a.download='pd_<ad>'` → `a.click()`. Aynı sekmede ikinci indirme sessizce engellenir.
- Çok dosya: aynı köken izin veriyorsa tek sayfada hepsini fetch edip tek ikili pakete (4 bayt başlık uzunluğu + JSON başlık + dosyalar) birleştir, tek indirme yap; python ile aç. Paket başka sekmede indirilecekse IndexedDB ile aynı kökendeki yeni sekmeye taşı; sonra IndexedDB'yi sil.
- Instagram: medya bilgisi `/api/v1/media/<id>/info/` (kısa kod → id: base64 alfabesi `A-Za-z0-9-_`), başlık `X-IG-App-ID: 936619743392459`; profil API'si 429 verebilir → ızgarayı DOM'dan oku. Sadece okuma.
- Freesound önizlemeleri: arama sayfasındaki `data-mp3` (-hq.mp3). Wikimedia: `/w/api.php` imageinfo `iiurlwidth`. Unsplash bot doğrulaması ister → atla (CAPTCHA aşılmaz).
- Dosyalar Ata'nın İndirilenler klasörüne iner → `device_stage_files` (`~/Downloads/<ad>`) → /mnt/user-data/uploads/Downloads/. "upload failed" olursa tek tek tekrar.
- Sekmeleri browser_batch içinde kapatma (grup bozulur); işi biten sekmeyi ayrı çağrıda kapat.
**Açık konular (Ata'ya soruldu, cevap yok):** `trig_018JzfpSfQYt7xZY3KRoVDvP` otomasyonu 9 Kasım'da başlıyor ve onaysız üretip zamanlar — durdurulsun mu / inceleme moduna mı alınsın? Ata'nın kararına kadar bu RUNBOOK'un "planlanmış görev" kuralı geçerli.

## 0. Hazırlık
1. `bash setup.sh` → `SETUP_OK` görmelisin.
2. `git pull --rebase` (repo güncel olsun).
3. **Hangi slot?** Bugünden itibaren 2 gün sonraki ilk paylaşım günü (Pzt/Çar/Cum/Paz, 19:45 İstanbul).
   `config.json` → `auto_start_date` öncesindeki slotlar elle yönetilir: hesaplanan slot bu tarihten önceyse hiçbir şey üretme, log yazma, tek cümleyle bitir.
   Metricool `getScheduledPosts` (blogId 7491089, timezone Europe/Istanbul) ile o güne bak.
   O gün zaten bir post varsa sonraki boş paylaşım gününü al. 7 gün içinde boş slot yoksa: log yaz, bitir.
4. **Kredi kontrolü:** `mcp__heygen__get_current_user`. Gerekli ≈ 25 (seslendirme ~2–5 + avatar ~15–20; ayrık yöntem, §3).
   Yetmiyorsa: videoyu üretme; `log.md`'ye "KREDİ YETERSİZ" yaz, push et, oturum sonunda bunu net söyle (bildirim gider). Bitir.

## 1. Konu
- `queue.md`'deki ilk `[ ]` konu. Konunun güncel verilerini web'den (WebSearch/WebFetch) doğrula: TÜİK, TCMB, resmi kurumlar, ana akım haber.
  Verisi doğrulanamayan konuyu atla (`[~] veri yok` işaretle), sıradakine geç.
- **KONU KAPISI — "AI slop" YASAK (Ata'nın kesin kuralı, 20 Eki).** Üç soruya da yazılı, net cevap ver (`videos/<slug>/kapi.md`); biri zayıfsa konuyu ATLA (`[~] kapı: <neden>`):
  1. **Merak kanıtı:** İnsanlar bunu gerçekten merak ediyor mu? Kanıt: rakip hesapta medyanının ≥10 katı izlenen benzer video, ya da güncel arama/gündem verisi. Kanca puanı tek başına kanıt DEĞİLDİR.
  2. **İzleyicinin cebi:** Bu bilgi izleyicinin parasına somut olarak ne yapıyor (kaybedeceği/kazanacağı/karar vereceği şey, rakamla)? Şirketin/kurumun derdi değil, izleyicinin derdi.
  3. **Öğrenme anı:** İzleyici sonda bilmediği, tahmin edemeyeceği neyi öğreniyor? Tek cümle.
  Örnek RET: "Marketler neden banka kuruyor" (20 Eki) — kanıt yoktu, cevap şirketin derdiydi, izleyici hiçbir şey öğrenmedi.
- **DOLULUK TESTİ — güçlü olmayan senaryo KULLANILMAZ (Ata, 21 Eki).** Senaryo şu dördünü birden taşımalı, yoksa güçlendir; güçlendirilemiyorsa konuyu atla:
  1. En az 4 ayrı, kaynaklı bilgi (rakam/olay/mekanizma) — tahmin edilebilir genel laflar sayılmaz ("nadir olan pahalıdır" gibi).
  2. En az 1 gerçekten şaşırtıcı bilgi (izleyici tahmin edemez).
  3. İzleyicinin kendi hayatına dönük somut adım: "kendi durumunu nasıl kontrol edersin / ne yaparsın" (ör. değeri nasıl kontrol edilir, hangi belgeye/ekrana bakılır).
  4. Kilitte verilen söz eksiksiz teslim edilir; hiçbir blok tek cümleyle geçiştirilmez.
  Bağımsız incelemede "AI slop / içi boş / havada kalıyor" bulgusu çıkarsa FAIL'dir. Ata'ya senaryoyu sunarken bu dört maddeyi işaretle.
- **Görsel çeşitlilik:** Ardışık iki paylaşımda aynı kıyafet (look) olmaz — `log.md`'deki son paylaşımın look'una bak. Şablonu da her videoda değiştir; sadece yazı kartı + konuşan kafa yetmez, her sahnede anlatıyı GÖSTEREN bir görsel (grafik, ekran, nesne, karşılaştırma) olmalı.
- **Gerçek görsel / B-roll (Ata, 21 Eki):** Konuyla ilgili gerçek görseller, haber fotoğrafları, stok ve B-roll videolar telifli olsa da kullanılabilir (kâr amaçsız kanal; ihtar gelirse Ata videoyu kaldırır). Çizimle taklit etme, gerçek görseli kullan. Kaynak linkini `videos/<slug>/kaynaklar.md`'ye yaz. Not: konteyner internet izni görsel sitelerine kapalıysa Ata'dan izinli alan eklemesini ya da dosyaları göndermesini iste.
  - **Nasıl indirilir (çalışan yöntem):** Google Görseller'de tam boy görsel URL'sini bul (önizlemeye tıkla → büyük img src). X videoları: `cdn.syndication.twimg.com/tweet-result?id=<tweet>&token=4` JSON'undaki en yüksek bitrate mp4. Her dosya için Chrome'da YENİ sekme aç → dosya URL'sine git → `fetch(location.href)` blob + `a.download='pd_...'` (aynı sekmede ikinci indirme engellenir). Dosyalar Ata'nın İndirilenler klasörüne iner → device_stage_files ile al.
  - Spec'te: dosyaları `videos/<slug>/media/` içine koy (pv.py build hf/media'ya kopyalar); görsel `<img src="media/..">`, video `BROLL(A)` listesi (assemble.py: id, src, a, b, ms, dim). İngilizce yazı yanmış videoları kullanma ya da kırp.
- Profil dışı/deneme konusu ise Instagram tipi TRIAL_REEL, finans konusu ise REEL.

> **İMLA = SESLENDİRME (Ata, 21 Eki):** TTS virgül ve noktaya göre duraklar/tonlar. Her senaryoda imlayı ekstra kontrol et: cümle ortasında gereksiz virgül yok, liste/ara söz virgülleri doğru, cümle sonu nokta, soru cümlesi soru işareti. Sayıları yazıyla yaz. Ses üretmeden önce senaryoyu yüksek sesle okunuyormuş gibi tek tek gözden geçir; şüpheli yerde cümleyi böl.

## 2. Senaryo (45–62 sn, ~150 kelime/dk → 115–150 kelime)
**İskelet (sırayı bozma; kısa videoda blokları kısalt, bölüm atlama):**
| Bölüm | Süre | Görevi | Avatar? |
|---|---|---|---|
| 1. Kanca | 0–3 sn | Selamsız, ilk kelimeden konuya gir. Tek kişiye, net bir derde seslen. Somut rakam. Cevabı verme, merak boşluğu aç. | EVET |
| 2. Kilit = SÖZ | 3–8 sn | **ZORUNLU (Honia, Ata 9 Ara):** "Sonuna kadar izlersem ne kazanırım?" sorusunu tek cümleyle cevapla + yol haritası ("iki tuzak var, ikincisini kimse söylemiyor") + mikro döngü ("nedenini birazdan söyleyeceğim"). Kanca kaydırmayı durdurur, söz 10. saniyeyi geçirir. Kancayı tekrar etme, ilerlet. Sözsüz senaryo FAIL. | evet (kancayla aynı parça) |
| 3. Blok 1 | ~10 sn | Tek fikir. Önce söyle, sonra rakam/örnekle göster. | hayır (grafik) |
| 4. Ara kanca 1 | 1 cümle | Sıradakini büyüt / beklentiyi ters çevir / soru sor / atlarsa kaybını söyle. | vurgu adayı |
| 5. Blok 2 | ~10 sn | Tek fikir, somut örnek. | hayır |
| 6. Ara kanca 2 | 1 cümle (**ZORUNLU**, Ata 22 Eki) | Son değerin hemen önünde, ilgi düşerken (~%55–65). Kalıp: "çoğu kişi tam burada hata yapıyor" / "asıl önemlisi şu". | vurgu adayı |
| 7. Blok 3 | ~8 sn (isteğe bağlı) | Uygulama: izleyicinin bugün yapacağı şey. | hayır |
| 8. Kapanış | 1 cümle | Kilitte verilen sözü teslim ettiğini tek cümlede özetle. | EVET |
| 9. CTA + döngü | son 3–5 sn | Tek eylem, değeri somut (ne kazanacak). Son cümle ilk cümleye bağlansın (döngü). Veda yok. | EVET |
Avatar parçaları (§3) doğal olarak: [Kanca+Kilit], 1–2 ara kancadan biri, [Kapanış+CTA].
Ara kancada görüntü de değişsin (yeni sahne düzeni, zoom, SFX) — söz ve görüntü birlikte "yeni bölüm" desin.
**Viral formül referansı (peter.visuals reel'i, 142 B izlenme, Ata 22 Eki — refs/viral-formul.md):** Kanca → Söz → Değer 1 → Açık döngü 1 → Değer 2 → Açık döngü 2 → Değer 3 → CTA.
- Açık döngü 1 ilk değerin bitiminde (~%35), "ama bir şey daha var" türü; açık döngü 2 son değerin önünde (~%60). İzleyici tam gidecekken açılır.
- **Honia Kader reel'i (DfzI2HWtCA7, Ata 9 Ara — refs/honia-script-yapisi.md) ekledi:** açık döngü bir "ikinci kanca"dır; soru biçimi ("Bu neden önemli?") yerine beklenti büyüten cümle daha güçlü ("ve bu hâlâ işin kötü kısmı değil", "asıl olay ondan sonra oldu"). Döngü İKİ kez kurulur. CTA'yı sonuna kadar kalan en sıcak izleyiciye yaz; tek istek (soru + gönder gibi çift istek yok).
- **PAYLAŞIM SIKLIĞI (Ata 11 Ara 02:13 onayı, 0 izlenme sorunu için deneme):** IG'de günde en fazla 3 paylaşım, aralarında en az 3 saat; aynı videonun iki versiyonu aynı güne konmaz; denemeler ana videodan sonraki günlere yayılır. Bu kural ile 0–6 izlenme oranı (eskisi ~%17) 2 hafta sonra yeniden ölçülecek.
- **KURGU DİLİ: HABER DEĞİL, SİNEMATİK (Ata 10 Ara 17:32: "Son videolarda çok haber gibi editler yaptın. Bundan çıkalım. Daha sinematik ve cool bir video olmalı.")** Ana videolarda kayan bant ("SON DAKİKA"), kutulu haber başlıkları, gri/siyah-beyaz gazete filtresi, liste kartları YOK. Referans: Mythos FV ana (53 B izlenme, ort. izleme 47 sn, 1.255 paylaşım) = Keyframes Full Visual: tam ekran sahne, her cümlede hareket eden gerçek nesne, renk dereceli koyu sinematik ton, ince film greni, yavaş itme kamera, kelime kelime büyük altyazı (tek kutulu anahtar kelime), avatar paneli. Haber/gazete stilleri yalnız denemelerde, o da en fazla 1 tanesi.
- **YAYIN ÖNCESİ KAPI (Ata 10 Ara 13:38: "patlamama ihtimali olmamalı… hata yapma payımız yok" — refs/kendi_verimiz_2026-12-10.md):** Senaryo Ata'ya gitmeden önce 6 kapının hepsi GEÇER olmalı, kontrol tablosu senaryo mesajına eklenir: (1) KONU: son 30 günde rakipte ≥1 Mn izlenme kanıtı + kitlesi milyonlar + somut TL/% kazanç-kayıp. (2) KANCA: kendi kanıtlı kalıbımız — KİMLİK çağrısı + somut rakam + kayıp ("…sen, … TL'yi bırakıyor olabilirsin"); 5 deneme kancasından en az 3'ü bu kalıpta, diğerleri şok/ters köşe. (3) İLK KARE: kare 0'da büyük başlık + yüz/nesne, logo/selam yok, ilk kelime ilk 0,3 sn'de. (4) DÖNGÜ ZİNCİRİ geçer. (5) PAYLAŞIM: CTA'da net kişi. (6) DENEMELER birbirinden ilk 3 sn'de tamamen farklı (yeni kanca klibi + farklı ilk kare düzeni + farklı müzik); 0–3 izlenme alan denemeler kopya sayılıyor. Yayından 24 saat sonra her versiyon için atlama oranı log.md'ye; iki video üst üste hiçbir versiyonda %40 altına inmezse üretim durur, format yeniden tartışılır.
- **PIP KIRPMA (Ata 12 Ara: kafa yuvarlağa tam sığmalı):** avatar_panel.py `--pipcrop S:S:X:Y`. street_hoodie_seated varsayılan 560:560:250:400; yakın çekim navy_turtleneck 900:900:110:210. Yeni look'ta önce bir PIP karesine bak: saç ve çene halkanın içinde olmalı. olive_glasses: 700:700:200:330 (13 Ara kontrol edildi).
- **GÖNDERİM KAPISI (İçimdeki Kasvet, Ata 12 Ara — refs/icimdeki-kasvet-gonderim-2026-12.md):** izlenmeyi en iyi tahmin eden sayı 1000 izlenmedeki paylaşım/gönderim (bizde +0,41; ortanca 1,2, Mythos 25). Kurallar: (a) Kitle DARALTILMAZ (Ata: "kitlelerimiz daha geniş olmalı"); konu geniş olabilir ama videoda izleyiciye "bunu şuna atayım" dedirtecek bir bilgi/rakam/his olmalı, yoksa konu değil açı değişir. (b) İlk cümle "sen"le ya da bir sahneyle açılır; haber/öğüt cümlesiyle açılmaz (onlarda sahne açılışı 163 B, öğüt 39 B). (c) Patlayan konunun klonu 14 gün yapılmaz; aynı kitleye yeni konu. (d) Ana ölçüt paylaşım/1000, 48 saatte log.md'ye: hedef ≥6, yıldız ≥17.
- MÜZİK SEVİYESİ (Ata 14 Ara 04:01 "müzik sesi yüksek"): cues.json "muzik" 0.15 (aracın varsayılanı 0.16); 0.34–0.36 KULLANMA.
- Teslim 1080p 30 fps (son kodlamaya -r 30). Momentum: video 48 sa içinde medyanın 3 katına çıkarsa sıradaki üretim öne alınır. refs/tiktok-sirlari-avb.md (Ata 14 Ara).
- **GİRİŞTE AVATAR (Ata 14 Ara 02:49: "giriş sahnelerinde benim avatarım olmalı. direk stok görsel girmemeli."):** ana video ve tüm denemeler AVATARLA açılır (tam ekran, üstünde kanca kartı + altyazı). 11–12 Ara "ilk 3 sn nesne, avatar yok / --pipfrom 3" kuralı İPTAL. Stok görüntü ancak ilk cümle bittikten sonra girer. Denemelerde kanca klibi = avatar kanca videosu.
- Kanca çeşitliliği (Ata 14 Ara): 5 deneme kancası en az 3 farklı kategoriden (refs/hook-kutuphanesi-avb.md), hookscore_tr ≥50 hedef.
- **DÖNGÜ ZİNCİRİ (seo.bros, Ata 10 Ara — refs/seobros-acik-kapali-dongu.md):** Senaryo onayından önce her cümleye K (önceki soruyu kapatır) / A (yeni soru açar) / K+A işareti konur. Ardışık iki cümle hiç A içermiyorsa ya da iki açık döngü arası >8 sn ise o bölüm yeniden yazılır. Gövdede 6–8 sn'de bir izleyicinin sorusu sesli ya da ekranda sorulur ("Peki neden?", "Ne oluyor?"). Deneme stillerine "çizgi" eklendi (üst yüz paneli, alt beyaz zemin + çizgi ikon + tek anahtar kelime, vurgu kırmızı).
- **4 VİRAL TETİK (scsosyalmedya, Ata 9 Ara — refs/scsosyalmedya-viral-tetik.md):** konu kartında "tetik" alanı zorunlu: 1) ikiye bölen tartışma, 2) duygu/sinir yaratan gerçek vaka, 3) "tam bende" (herkesin yaşadığı ama söyleyemediği), 4) ezber bozma ("aksine böyle yapma"). Hiçbiri yoksa konu zayıf. Denemelerden biri gerçek rakam/ekran kanıtıyla açılır (kanıt kancası).
- **Bölüm ilerleme çubuğu (deneme):** sayılı yapıda ("3 sebep") üst ortada "1/3 ▬▬▬" dolan çizgi. Önce 1 deneme Reels'te test; kazanırsa ana kurguya girer.
- **Döngü anı = desen kırılması:** ekran 1–1,5 sn tamamen değişir (ör. karanlık zemin + sadece döngü cümlesi büyük kinetik yazı), sonra eski düzene döner. Masa stilinde: "masa lambası söner" — karanlık masa, sadece cümle.
- **Kalıcı harita:** videonun tamamı tek bir büyüyen nesne/şema üzerinde ilerler (her bölüm bir düğüm/nesne ekler). Kapanışta kamera geri çekilir, bütün harita tek karede görünür
  (masa stilinde: masadaki her şeyin üstten tek karesi) → kaydetmelik/ekran görüntülük özet. CTA tek kalır ("gönder"); harita sadece görüntüdür, ayrı bir istek eklenmez.

**Yazım kuralları:**
- Her cümle ya veri, ya mekanizma, ya aksiyon taşır. Dolgu ("aslında", "yani", "bu videoda") yok. Aynı fikri iki kez söyleme.
- Cümleleri "ama" ve "bu yüzden" ile bağla, "ve sonra" ile dizme. Bir cümle bir nefes; sesli okununca takılan cümleyi kısalt.
- **MARKA / ÖZEL İSİM TELAFFUZU (Ata 24 Eki 16:58 — kesin):** her marka/özel ismin Türkiye'de nasıl okunduğu senaryo yazılırken SEARCH edilir ve `kit/telaffuz_sozlugu.md`'ye işlenir; emin değilsen Ata'ya sor. Yanlış telaffuzlu video paylaşılmaz (Dyson TTS metninde "Dai sın" yazılır). Emin olmadığın isimde 3-5 yazım varyantıyla kısa TTS örneği üret, Ata dinleyip seçsin.
- Telaffuz tuzakları (TTS İngilizce okuyor): "reel" → TTS metninde **"reyel"** yaz, spec.py'de `REPL` ile ekranda "reel" göster (bkz. videos/2026-10-24-altin-reel-faiz/spec.py).
- Sayıları **yazıyla** yaz (ör. "yüzde kırk dört", "yüz bin lira") — TTS telaffuzu için şart.
- Tahmin/garanti yok, yatırım tavsiyesi yok; "yaklaşık", tarih ve kaynak belirt. Rakam uydurma.
- **CTA:** Ata yokken DM'den hediye gönderecek kimse yok → "yoruma KELİME yaz, DM'den göndereyim" türü CTA KULLANMA.
  **Varsayılan CTA = "GÖNDER" (Ata, 22 Eki):** konuya özel kişiyi tarif eden tek cümle: "Bunu, <konunun kişisi> bir arkadaşına gönder."
  (ör. alan dışı → "okuduğu bölümün dışında çalışan bir arkadaşına gönder"; düğün → "düğünü yaklaşan arkadaşına gönder").
  Genel "kaydet" ya da "bir arkadaşına gönder" YAZMA; kişi tarifi şart. Hemen ardından döngü/kilit cümlesi gelir.
- **TEMPO (Ata, 22 Eki — "çok hızlı, full focus gerekiyor"):** seslendirme `speed 0.93`. Kurguda her ekranda TEK fikir, en fazla 2–3 öğe;
  aynı fikrin öğeleri tek grup halinde birlikte gelir; her giriş en az 1,5 sn ekranda kalır; 60 sn'de en fazla ~20 giriş (öğe girişi).
  Girişler yumuşak: `d:.6, ease power3.out`. Süre hedefi 55–70 sn. Örnek: videos/alan-disi/spec.py (v2).
- 3 farklı kanca yaz (farklı formüller: "X isen Y yapmayı bırak", "herkes X diyor, tersi doğru", "X yaşıyorsan sebebi Y", "N şey var, sonuncusunu kimse söylemiyor", "bunu bilseydim X kaybetmezdim"),
  `python3 tools/hookscore_tr.py hooks.txt` ile puanla; en yüksek ≥ 70 olmalı (değilse yeniden yaz).
- `python3 tools/beats.py script.txt --target 55` ile süre kontrolü.

**Bağımsız inceleme:** Agent aracıyla taze bir alt-ajan aç; ona sadece senaryoyu + kaynak linklerini ver, PASS/FAIL ve gerekçe iste. Rubrik:
1. Doğruluk: her rakam kaynağıyla birebir tutuyor mu; tarih var mı. 2. Abartı/garanti/yatırım tavsiyesi/hukuki risk yok.
3. İlk cümle selamsız konuya giriyor, kime konuşulduğu belli, merak boşluğu açık. 4. Kilit cümlesi sonunda ne kazanılacağını söylüyor.
5. Her blok tek fikir + örnek; bloklar arasında ara kanca var. 6. Tekrar eden fikir/dolgu kelime yok.
7. Kapanış tek cümle; tek CTA; DM/hediye vaadi yok. 8. Son cümle ilk cümleye bağlanıyor. 9. Süre 55–70 sn.
**Kallaway dersleri (refs/kallaway.md) — inceleme rubriğine EK maddeler, hepsi geçmeli:**
10. 70/100'den başlıyor mu (izleyici hikâyenin/sorunun ortasına bırakılıyor, ısınma yok)? İlk zirve (şok rakam / aykırı görüş / zıtlık) ilk 10 sn içinde mi?
11. **Yoğunlaştırıcı döngü** 5–15 sn arasında var mı (kancanın merakını büyüten 2. cümle: risk büyütür, soruyu keskinleştirir — kancayı tekrarlamaz)?
12. Mini zirve her 10–15 sn'de bir mi; **ilk yeniden kanca en geç 25. saniyede** mi (kum saati)? Yeniden kanca = izleyicinin şu an düşündüğü ilginç şeyden ikinciye yumuşak geçiş.
13. Dopamin döngüsü: risk (kim, neyi kaybediyor, neden şimdi) + büyük soru + **ters köşe** (izleyiciyi A'ya inandırıp B'yi göstermek) var mı?
14. Hikâye ipi: her cümle ana konuya bağlı ve bir öncekinin üstüne kuruluyor mu; ana konudan 2+ adım sapan cümle var mı (varsa FAIL)?
15. Uygulama/hikâye mi, yoksa içgörüsüz bilgi listesi mi? İzleyicinin kendi parası/kararına bağlanıyor mu (arzu çapası)?
16. Kanca dili geniş kitleye açık mı (TAM): sonuç çerçevesi geniş, kitle tanımı dar değil, terimler sade ("maaşlı lisans mezunlarının" yerine "üniversite bitirenlerin" gibi)?
**Üçlü kanca uyumu (kurgu kontrolü):** sözlü kanca + ilk kare başlığı + ilk görsel AYNI şeyi söyler. `katman.py` sonrası iki test: sesi kapalı ilk 3 sn → konu tahmin edilebiliyor mu; gözler kapalı ilk 3 sn → aynı konu mu.
**Konu seçimi (Kallaway piramidi):** geniş farkındalık + izleyicinin büyük derdi; açı = "son 6 ayda ne değişti" (durum değişikliği/ifşa); zıtlık çerçevesi (eski yol vs yeni gerçek); A vs B başlıkları.
**Format & veri:** 3-3-1 (3 konu × 3 format, 10. video en iyi kombinasyonun tekrarı). Kazanan videolar 6–10 hafta sonra yeniden kurguyla tekrar yayınlanır (deneme reels 2. yöntem).
**Kavram adı + metafor:** her videoda anlatılan mekanizmaya akılda kalan bir isim ver ("maaş erimesi", "diploma tuzağı") ve tek somut metafora bağla — Kallaway'in en çok izlenenleri bu yapıda.
FAIL ise düzelt, tekrar incelet. PASS olmadan seslendirmeye geçme.
- Klasör: `videos/<YYYY-MM-DD>-<kisa-slug>/` → `script.txt` (sadece konuşulacak metin), `iskelet.md` (bölüm etiketli hali), `kaynaklar.md`.

## 3. Ses + avatar (AYRIK YÖNTEM — kredi tasarrufu, Ata'nın kesin kuralı)
Ata ekranda MÜMKÜN OLDUĞUNCA AZ görünür: giriş (hook), kapanış (CTA + döngü) ve ortada 1–2 kritik vurgu anı.
Toplam avatar süresi videonun %35'ini geçmez (hedef 15–20 sn). Geri kalan her şey sadece ses + grafik.
1. **Tam seslendirme:** `mcp__heygen__create_speech` text = script.txt'nin tamamı, voiceId `53aac87758ba4784bfb3eb88ff0057df`, language `tr`, **engine `heygen_voice`** (Ata bu sesi onayladı, 19 Ekim — motoru değiştirme), **speed 1.0** (Ata 23 Eki 16:17: 0.93 robotik; tempo cümle arası 0,3 sn duraklamayla — `split.py pause`).
   Dönen `audio_url`'yi `curl -sSLf -o $PD_WORK/<slug>/speech.wav` ile indir; dönen `word_timestamps` listesini aynen
   `$PD_WORK/<slug>/words.json` olarak kaydet (`PD_WORK` varsayılan `~/pd_work`).
2. **Baş sessizliği + telaffuz:** önce `python3 engine/split.py trim <slug>` (ilk kelime ≤0.06 sn — Katman 1), sonra `ffmpeg -y -i speech.wav -ac 2 -ar 48000 voice.wav` (WORK içinde) ve `python3 engine/pv.py tel <slug>`.
   Çoğu işaret rakam/kesme işareti biçim farkıdır. Anlamı bozan gerçek hata varsa script'i düzelt (yazıyla/farklı kelime) ve sesi yeniden üret (ucuz).
3. **Cümleleri seç:** `python3 engine/split.py list <slug>` → numaralı cümleler. Avatar cümlelerini seç: ilk 1–2 (hook), son 1–2 (CTA+döngü),
   ~~ortadan en fazla 2 vurgu cümlesi~~ → 30 Eki'den beri TÜM cümleler (HEP VARIM). `python3 engine/split.py cut <slug> 0,1,7,12,13` → `seg_XX.wav` parçaları, `voice.wav`, altyazı, `segments.json`.
   %35 uyarısı çıkarsa daha az cümle seç.
4. **Ses parçalarını yayınla:** `mkdir -p public/audio/<slug> && cp $PD_WORK/<slug>/seg_*.wav public/audio/<slug>/` → commit + push.
   URL: `https://raw.githubusercontent.com/blodym4ry/paranin-dili/main/public/audio/<slug>/seg_XX.wav` (`curl -sI` 200 olmalı).
5. **Kredi kontrolü:** gereken ≈ on-camera saniye + 5. `get_current_user` ile kontrol et; yetmiyorsa DUR (bkz. §0).
6. **Avatar klipleri:** her parça için `mcp__heygen__create_video_from_avatar`: avatarId (look rotasyonu, `config.json`), `audioUrl` = parça URL'si,
   engine `{"type":"avatar_v","reference_look_id":"f0df07495ccc48c5a90c06390f547b4b"}`, aspectRatio `9:16`, resolution `1080p`, title `<slug>-seg_XX`.
   Hepsini gönder, sonra `get_video` ile 30 sn arayla bekle (asla yeniden oluşturma). Bitenleri `curl -sSLf -o $PD_WORK/<slug>/seg_XX.mp4 "<video_url>"`.
   Look: `config.json` → `look_rotation` sırasından, `log.md`'deki son kullanılan look'tan sonraki; aynı videodaki tüm parçalar AYNI look. Yasaklı look'ları asla kullanma.
7. `python3 engine/split.py join <slug>` → `avatar_cut.mov` (avatar klipleri doğru saniyelerde). **`pv.py prep` ÇALIŞTIRMA** (ayrık yöntemde gerekmez).

## 4. (eski tam-avatar yöntemi — sadece ayrık yöntem çalışmazsa)
Tam script ile tek `create_video_from_avatar` (script + voiceId + caption srt), `avatar.mp4`/`avatar.srt` indir, `pv.py prep`, `pv.py tel`.
Bu yol 3 kat kredi harcar; kullanırsan log'a nedenini yaz.

## 5. Kurgu (spec.py)
- Örnekler: `videos/ornek-mevduat/spec.py` (Gazete stili), `videos/ornek-indirim/spec.py` (Kinetik stili). Birini kopyala, yeni senaryoya göre yeniden yaz.
- **İmza stil (23 Eki 02:39'dan itibaren): PANEL** — bkz. ÇALIŞMA KURALLARI. ~~**MASA ÜSTÜ DOSYA**~~ **YASAK (Ata 23 Eki 02:36) — kullanma, sadece arşiv.** — `from masa_kit import *` (kit/masa_kit.py: put/take/tape/write/draw/prt(fiş)/slide(foto)/lamp/dark/cam, fis(), kup(), ring(), line(); `SOUND_KIT='masa'`, `EXIT_FADE=False`). Örnek: videos/faiz-indi/spec.py. Her videoda bir FİŞ (kişisel hesap) + gerçek manşet/kupür + tek somut metafor + lamba söner desen kırılması.
- **Eski stil rotasyonu (masa üstü dışı denemeler):** Gazete (`CSS_FILE='gazete.css.html'`) ↔ Kinetik (varsayılan css) ↔ alt-avatar düzeni. Son kullanılanı `log.md`'den bak, aynısını üst üste kullanma. Sahne düzenlerini ve animasyonları her seferinde değiştir.
- **Avatar kuralları (Ata'nın isteği, kesin):**
  - ~~Ata sadece giriş (hook), 1–2 vurgu anı, CTA ve kapanışta görünür; diğer sahnelerde `AV=None`~~ → İPTAL (Ata 30 Eki 12:23). Yeni kural: HEP VARIM (üstte) — HERO vurgu kartları + grafik sahnelerinde PIP; tüm cümleleri kapsayan avatar klibi (`split.py cut <slug> 0,1,…,N`).
  - Avatarlı sahne, bir avatar parçasının (segments.json) zaman aralığı İÇİNDE olmalı; sahne sınırlarını cümle başlarına koy (`A('ilk kelime') - .1`). `pv.py check` bunu denetler (AVATAR GUARD).
  - İlk sahne avatarsız da olabilir ama varsayılan: hook'ta Ata büyük pencerede.
  - Pencere oranı her zaman ~740:1040 (dikey). Saç ve çene ASLA kesilmez. Geniş/kare pencere yasak.
    Örn. büyük: `[250, 375, 580, 815, 6]`, köşe: `[700, 400, 320, 450, 6]`.
  - Avatarsız sahneler boşluk kalmasın diye içerik `translateY(170px)` ile ortalanabilir (EXTRA_CSS).
- Sahne içeriği sahne başlangıcından ≥0.4 sn sonra girsin. Her sahnede en az bir rakam/grafik.
- Altyazı kelimeleri: rakamlar `REPL` ile rakama çevrilir; vurgulu kelimeler `EM`, kırmızılar `RED`.
- `python3 engine/pv.py build <slug>` → `python3 engine/pv.py check <slug>`.
  CHECK PASS olmalı. Sonra snapshot contact-sheet görsellerini **Read ile açıp bak**: üst üste binme, taşma, kesik yüz, boş sahne, okunmayan yazı.
  Sorun varsa spec'i düzelt, build+check tekrar.

## 6. Render + QA
- **Müzik/ses (Ata 20 Eki):** (ESKİ — 'gerilim' 23 Eki'de YASAKLANDI; varsayılan karanlik_hiphop) fon müziği otomatik: 'gerilim' ailesi, 7 varyasyon tarihe göre döner (art arda iki video aynı müziği almaz).
  Trap/phonk/hızlı davul KULLANMA ("promosyon gibi"). Mikser her render'da rapor basar: `music avg ≈ -19 dB`, `fx max ≤ -6 dB` (sese göre).
  fx max -6 dB'den yüksekse veya müzik sesi bastırıyorsa spec'teki SFX seviyelerini düşür. Sadece sesi değiştirmek için: `pv.py remix <slug>`.
- `python3 engine/pv.py render <slug>` (~15–20 dk; `run_in_background`, `flock /tmp/pd_render.lock`) → `public/<slug>.mp4`.
- `qa.jpg`'i Read ile aç, son kez kontrol et. Ses -13 LUFS civarı olmalı (pv.py render). Sonra `python3 tools/katman.py <slug>`.

## 7. Yayın dosyası + zamanlama
- `git add public/<slug>.mp4 videos/<slug> && git commit -m "video: <slug>" && git push` (push başarısızsa `git pull --rebase` sonra tekrar).
- Medya URL: `https://raw.githubusercontent.com/blodym4ry/paranin-dili/main/public/<slug>.mp4` — `curl -sI` ile 200 olduğunu doğrula.
- Paylaşım metni (`videos/<slug>/paylasim.txt`): ilk satır hook + 📌 konuya özel "… arkadaşına gönder" CTA; 3–5 kısa paragraf veri; "Kaynaklar: ..." ; "Yatırım tavsiyesi değildir."; 3–5 hashtag (#paranindili dahil). İlk yorum: tek soru. YouTube başlığı (#shorts ile), TikTok başlığı.
- **KAPAK — GEÇERLİ TARİF (Ata 6 Ara; 19 Ara'da yeniden teyit):** `python3 kit/kapak_v2.py <terminal|studyo|kart> public/covers/<slug>.jpg --foto <kesik.png | studyo için tam kare .jpg> --ust ".." --rakam ".." --baslik "satır|satır" --etiket "KONU" --renk <hex> [--rpx N --bpx N]`. Kesik foto: cover_looks karesi → `npx hyperframes remove-background`. Bir videonun 6 kapağında üç stil karışık. Çıktıyı Read ile aç: yazı kenara/yüze değmiyor. `engine/cover.py` (sahne/emoji) KULLANILMAZ.
- ~~ESKİ (kullanma): Kapak (seri görünümü — 'sahne' stili + Gölge kenar, 20/22 Ekim)~~:
  `COVER_STYLE=sahne COVER_THEME=<gold|red|blue|green> COVER_PROPS="<emoji1> <emoji2>" python3 engine/cover.py <slug> "<ARKA KELİME> / *<ön satır sarı>* / <ön satır beyaz (isteğe bağlı)>" "-" kit/cover_looks/<look>.mp4 0.5`
  **FOTOĞRAF = avatar look'unun stüdyo fotoğrafı** (`kit/cover_looks/`: olive, navy, hoodie_glasses, street) — videodan kare KULLANMA (Ata 30 Eki 19:24: "fotoğrafım çok kötü"; 4 varyasyondan B seçildi). Look'u videonun look'una göre seç.
  **Her video kapaklı olmak zorunda** (Ata 30 Eki 19:23). videoCoverMilliseconds YASAK; her post (trial varyantları dahil) videoThumbnailUrl taşır.
  Toplam 2–4 kelime, clickbait ama doğru (videoda karşılığı olmalı). İlk parça başın arkasına dev harflerle yazılır, gerisi önde.
  Tema: para kaybı/uyarı=red, altın/servet=gold, banka/teknoloji/fatura=blue, birikim/kazanç=green. Emojiler konunun nesneleri (ör. 🪙 📉, 💳 🏦, 🧾 📉).
  Çıktıyı Read ile aç: yüz net ve gözler açık, emoji yüzü kapatmıyor, yazılar okunuyor; değilse saniyeyi/emojiyi değiştir (yakın çekim kaynakta tek emoji kullan: `COVER_PROPS=" 💤"`).
  commit + push; URL'yi commit'e sabitle (önbellek): `https://raw.githubusercontent.com/blodym4ry/paranin-dili/$(git rev-parse HEAD)/public/covers/<slug>.jpg` → post bilgisine `"videoThumbnailUrl"`.
- `createScheduledPost` (blogId `7491089`, date `<YYYY-MM-DD>T19:45:00+03:00`). Şablon `videos/ornek-mevduat/post_info.json`. Kurallar `config.json` → `rules`.
  "Failed to normalize media" gelirse 2 dk bekle ve bir kez tekrar dene.
- `getScheduledPosts` ile postun oluştuğunu doğrula.

## 8. Kayıt
- `queue.md`'de konuyu `[x] <tarih> <slug>` yap. `log.md`'ye satır ekle: tarih, slug, look, stil, süre, kredi, hook puanı, Metricool post id, notlar.
- commit + push. Oturumun son mesajında 2–3 cümlelik özet yaz (ne üretildi, ne zaman paylaşılacak, sorun varsa ne).

## Asla
- Videonun metadata'sını (C2PA dahil) silme/değiştirme. Ata'nın Instagram'ına giriş yapma, şifre isteme.
- Doğrulanmamış rakam kullanma. Rakip videolarını kopyalama (sadece formül).
- Aynı slota iki post. Kredi yetmiyorsa yarım video.

## İmza stil: MASA ÜSTÜ + GERÇEK GÖRÜNTÜ (Ata seçimi 22 Eki; 23 Eki "Masa üstü dosya" olarak benimsendi — kit/masa_kit.py, örnek videos/faiz-indi)
Amaç: "Claude ile kurgulanmış" görünmemek. Altyazı mekaniği AYNI kalır (Ata). Örnek: videos/masa-testi/spec.py.
- Zemin gerçek masa fotoğrafı (kit/masa), hafif elde kamera kayması 12 fps adımlı. Düz renk/ızgara zemin yok.
- Bilgi masaya konan NESNE olarak gelir: krem kâğıt, kraft not, bantlı polaroid/fotoğraf. Girişler `put()` — 12 fps adımlı (stop-motion), yumuşak kayma/belirme YOK.
- Vurgu kırmızı keçeli kalemle elle: `write()` (Caveat el yazısı soldan açılır), `draw()` (elle daire, 3 varyant "kaynar"). Daktilo-etiket + sayaç klişesi az.
- Sahne çıkışı fiziksel: `take()` kâğıdı masadan çeker.
- Ses: `SOUND_KIT = 'masa'` → sentetik whoosh/riser/pop KAPALI; sadece ekrandaki nesnenin gerçek kaydı (`'f:bant'`, `'f:kagit_kay'`, `'f:kalem_yaz'`, `'f:kalem_daire'`, `'f:foto_birak'`, `'f:damga'`, `'f:sayfa'`, `'f:deklansor'`, `'f:bozuk_para'`, `'f:daktilo'` — kit/foley/lib.json).
- Gerçek fotoğraf/video her videoda en az 2 kez masada (bantlı baskı) ya da tam ekran B-roll olarak.

## KATMAN KATMAN — 7 katman edit çerçevesi (Batuhan @batuhaneditscom PDF'i, Ata 22 Eki: "analiz et ve öğren")
İzleyici bir sebeple kaydırır; her katman bir sebebi kaldırır. Tek efekt kurtarmaz, 7'si aynı anda doğru olmalı.
1. **HAM** — İlk karede yüz + başlık + ses hazır. İlk kelime ≤0.12 sn (`split.py trim <slug>` create_speech'ten hemen sonra). "Merhaba/bugün/bu videoda" yok. Avatar ilk karede görünür (fade yok — kinetik_core).
2. **RENK** — Siyah gerçekten siyah, cilt doğal, zemin markanın rengiyle aynı ailede (videonun paleti avatar arka planıyla çatışmasın).
3. **KESME** — Kancada (ilk 3 sn) 0.2 sn üstü boşluk yok; videoda 0.45 sn üstü ölü boşluk yok. Aynı şey iki kez söylenmez. Avatar pencere geçişinde yüz zıplamaz (pencereler arası yüz noktası yakın kalsın).
   Not: Ata'nın "yavaş tempo" isteği GÖRSEL yoğunluk içindir (öğe sayısı/ekranda kalma); kesme katmanıyla çelişmez — boşluk değil, ekran sakinleşir.
4. **BAŞLIK** — İlk karede HAZIR (animasyonla gelmeyi beklemez), konuyu 1 sn'de söyler. İki satır: düz kalın satır = konu, italik serif satır = duygu; altında kendini çizen çizgi gözü oraya çeker. Kanca süresince (~ilk 3 sn) ekranda.
5. **ALTYAZI** — Sesi kapalı izleyen takip eder; konuşmayla kare kare yanar. Yüzü ve Instagram arayüzünü örtmez: alt sınır y≤1440, sağ 230 px boş.
   **Ata 22 Eki:** stil aynı, konum yukarı → kit varsayılanı `#caps` y=1200–1420, x=70–830. **Grafik güvenli alanı artık y=230–1180** (altyazı bandına grafik koyma).
6. **GRAFİK** — Söylenen kelime o an ekranda görünür. Cümle dönünce ("ama/ancak/şimdi şaşırtıcı kısım") görüntü de döner (ton/zemin değişir).
7. **SES** — Konuşma önde, −13 LUFS (pv.py render). Efekt seyrek (≤1 olay/sn), her geçişe whoosh YOK. Müzik konuşmanın ~16 dB altında; çakışırsa söz kazanır.
**Yayın öncesi:** `python3 tools/katman.py <slug>` (ölçülebilenler) + elle 10 soru:
ilk karede yüz/başlık/ses? · ilk cümle merhaba/tanıtım mı? · renk telefon gibi mi? · kancada nefes/boşluk? · aynı şey iki kez? · sesi kapalı konu anlaşılıyor mu? ·
altyazı yüzü/arayüzü örtüyor mu? · her grafik o anki kelimeye oturuyor mu? · müzik sözün üstüne çıkıyor mu? · ilk 3 sn'de izleyici neden kalacağını biliyor mu?
**Kanca testi (inceleme alt-ajanına ekle):** "Bu Reels kancasını ilk 3 saniyede kaydırılma riskine göre değerlendir: konu bir saniyede anlaşılıyor mu, merak açıyor mu, boş bir girişi var mı. Sonra 3 daha güçlü alternatif yaz."

## DENEME REELS SİSTEMİ (Ata 22 Eki: "işimize yarar bir sistem" — benimsendi; ayrıntı: refs/deneme-reels.md)
Her zamanki onay kuralları geçerli: kredi harcamak ve zamanlamak için Ata'nın açık onayı şart. Varyasyon seti TEK video sayılır (Ata seti birlikte izler, onaylar).
1. **Kanca varyasyonu (her yeni video):** Gövde aynı, sadece kanca (ilk 1–2 cümle) değişir → 3 versiyon (A/B/C), farklı kanca formülleri (hookscore_tr ≥70).
   Maliyet: sadece kanca avatar parçası yeniden (~5 kredi/versiyon) + render. Klasör: videos/<slug>/ (A) ve videos/<slug>-b, -c (spec aynı, script/ses kancası farklı).
   Metricool: `instagramData.type = "TRIAL_REEL"`, aynı gün 2–3 sa arayla. TikTok/YouTube'a sadece kazanan, 48 sa sonra.
   **Paylaşım OTOMATİK (Ata 22 Eki: "herkesle paylaşa ben dokunmayayım"):** her deneme reels "otomatik paylaş" = Meta `graduationStrategy: SS_PERFORMANCE` ile çıkar;
   ilk ~72 sa'te iyi giden versiyonu Instagram kendisi profile/takipçilere açar. Meta API'de sonradan elle "paylaş" uç noktası YOK; bu yüzden ayar yayın anında verilmeli.
   48–72 sa sonra sonuçları log.md'ye yaz (hangi kanca kazandı) → sonraki kanca seçimlerini besler.
2. **Tutan videoyu çoğalt (kredi yok):** Profilde ortalamanın üstüne çıkan videoya 2–3 yeniden kurgu: farklı müzik, açılış görüntüsü/ilk kare, kapak, altyazı rengi. Değişiklik GÖZLE GÖRÜLÜR olmalı (IG kopya içeriğin erişimini kısar). Deneme olarak, otomatik paylaşım KAPALI.
3. **Format denemesi:** Tutan konuyu başka şablonla (ör. masa üstü ↔ optik form ↔ yüzsüz) yeniden kur, deneme olarak çık.
**Ata yokken (29 Eki'den ~30 gün):** asıl videolar normal Reels; ek olarak 2. yöntem (eski kazananların versiyonları) deneme + otomatik paylaşım AÇIK (Ata dokunmuyor).
**Doğrulandı (23 Eki):** Metricool `instagramData` alanı `"shareTrialAutomatically": true|false` (getScheduledPosts'ta TRIAL_REEL gönderilerde görünüyor). Ata'nın kararı: dokunmayacak → deneme reels'ler `shareTrialAutomatically: true`. Mevcut 2 TRIAL_REEL (26 Eki Efsane Cuma, 8 Kas sel) `false` ile kurulu — düzeltmek için Ata'nın açık onayı gerek.

## AKG FORMÜLÜ (6 Ara, Ata: "Abdulkadir ne yapıyor, A'dan Z'ye incele ve uygula")
Kaynak: @abdulkadrgenc'in 8 videosu (2 videonun tam metni + kareler, 3 videonun açılışı). Ayrıntı ve rakip tablosu panelde (Strateji sekmesi), veri `dashboard/data/strateji.json` → `akg`, `rakip_yt`.
- **Konu:** bilinen bir isim (marka, ülke, gündelik ürün) + şaşırtıcı gelişme + "neden?". Tek kitleye değil herkese. Sonunda mutlaka Türkiye'ye ve izleyicinin cebine bağla.
- **Kanca (0–3 sn):** isim + iddia + "ama" kırılması ya da açık soru ("olumlu mu olumsuz mu?"). Cevap videonun sonunda.
- **Gövde:** her 10–15 sn'de yeni bir "neden". İzleyicinin itirazını sen söyle ("E bunun neresi kötü?", "…diyenler olacak, anlatayım"). Her büyük rakamı Türk referansına çevir (ev sayısı, banka piyasa değeri, maaş). Bir somut mini örnek ekle (buzdolabı 30→39 bin).
- **Dil:** sohbet. "Bakın", "E kardeşim", "Yani". Okuma metni gibi yazma.
- **Kapanış:** vurucu tek cümle. CTA kısa kalsın ("Bunu, … arkadaşına gönder" kuralı devam).
- **Görsel:** ilk karede yüz + konu (avatar konunun fotoğrafının önünde). B-roll 2–4 sn'de bir: gerçek görüntü, haber ekran görüntüsü (bulanık zemin), bayraklı grafik yarışı, düz ikon animasyonu, gerçek infografik. Ortada tek büyük anahtar kelime (renkli rakam). Yüz toplam ~%25.
- **Süre:** AKG 2,5–3 dk tutuyor çünkü her 10 sn yeni soru açıyor. Bizde ortalama izlenme 12 sn; önce 60–90 sn "hikaye" formatını 1 videoda dene, 3 sn tutma ≥%60 ve ortalama izlenme ≥25 sn ise uzat.
- **Yapma:** büyük harf tık tuzağı ("DOLAR 60!", "EMEKLİYE DEV MÜJDE"). @selcukgecer 812B abone ama medyan 21B izlenme.
- **Kararlar (Ata 6 Ara 21:39):** AI etiketi koymuyoruz. Kanca onayını Claude verir (Ata'ya sormadan). Kendi çekim sonra; şimdilik HeyGen avatar. Üretim, Ata HeyGen planını aldığını haber verince başlar.
- **Panel · Videolar sekmesi (Ata 7 Ara):** her videonun ana + tüm deneme varyantları oynatılabilir kartlarla görünür. Yeni video/deneme üretince `dashboard/data/varyantlar.json`'a slug altında her varyantı ekle (yol = public/ altındaki dosya adı uzantısız, ad, saat, kanca, süre, fark, kapak), sonra `python3 tools/dashboard_data.py` ve panel dosyalarını Ata'nın `Downloads\paranin-dili-panel` klasörüne kopyala. Dosyalar GitHub raw'dan oynatılır, o yüzden önce commit+push.
- **SES (Ata 7 Ara 18:57, Full Visual pilotunda "ses kesiliyor, çok hızlı"):** HeyGen sesi ham kullanılır, hız 1.0. Kelime arası sessizlik kesme/sıkıştırma ve atempo hızlandırma YASAK. Sahne geçişi için gerekirse yalnızca araya yumuşak geçişli boşluk eklenir.
- **FULL VISUAL + AVATAR (Ata 8 Ara 01:26 düzeltmesi: "yine full screen olmuşum… sistemin dışına çıkıyoruz"):** Full Visual (Keyframes) videoları da HEP VARIM + GÜVENLİ ALAN kurallarına uyar; 7 Ara'daki tam ekran ara kesme yöntemi (`avatar_araya.py`) YASAK. Yöntem: FV'nin son sesi repoya → HeyGen tam uzunlukta avatar (street_hoodie_seated, heygen-avatar-6-turbo, 9:16 1080p) → `tools/avatar_panel.py <fv.mp4> <avatar.mp4> <out.mp4> "a-b,c-d,..."`: video boyunca sol altta yuvarlak PIP (118,1212,212) + altın halka; vurgu cümlelerinde HERO kart (210,510,660x908; iki satırlık altyazının altında) + altın çerçeve; CTA HERO'da. HERO yalnız Ata'nın KONUŞTUĞU cümlelerde açılır ("ve bu en korkutucu kısmı bile değil", "ama asıl olay…", CTA) ve o aralıkta sahne BOŞ çizilir. Teslimden önce `tools/cakisma.py <avatarsız_fv.mp4> "HERO aralıkları"` 0 (±kenar) vermeli. Tam ekran yalnız `--fullopen ≤1,5` ile kanca açılışında. FV sahneleri x 100–880, y 480–1180 içinde çizilir; sol alt (x<360, y>1190) avatar yuvarlağına boş. Kapak fotoğrafı `kit/cover_looks/street.mp4` (git show) + rembg kesik, videodan kare değil.
- **FULL VISUAL GÖRSEL DİLİ (Ata 8 Ara: referans CORVUS Mythos videosu):** siyah ızgara zemin, ince beyaz çizgi çizimler, tek vurgu rengi kırmızı (#E5484D); konunun bir KARAKTERİ olur (ör. Mythos: boynuzlu, kod dokulu figür, kırmızı göz; Fable = aynı figür + maske); izometrik kutu, kafes, kalkan, bariyer, dünya ağı gibi çizgi metaforlar. Kit: reels/mythos/scenes/Line.tsx.

- **HEYECAN KURALI (Ata 8 Ara 11:19: "referansı izlerken oha dedim, bizimkinde heyecanlanmadım"):** (1) Senaryo bir gerilim eğrisi: kanca → açık döngü ("ve bu en korkutucu kısmı bile değil") → her blok bir öncekinden büyük → en büyük "oha" sonda; kaynak videodaki şaşırtıcı bilgileri ATMA, doğrula ve kullan; hesabın kitlesine bağla (ör. Bitcoin). Bilgileri liste gibi sıralama, her biri bir sahne olsun. (2) Edit: her 2–3 sn yeni görsel, çizimler içerik alanını doldurur, darbe anlarında sarsıntı + kırmızı flaş + glitch yazı, dev sayaçlar. (3) Ses: Full Visual videoları ASLA sessiz çıkmaz: `tools/ses_tasarim.py voice müzik cues.json out.wav` (onaylı müzik ses altında ~-28 LUFS + sidechain, büyük cümleden önce 0,5 sn sessizlik, whoosh/boom/damga/klik efektleri). Kit: reels/mythos3/scenes/Fx.tsx.
## DENEME LİMİTİ VE KOPYA KURALI (8 Ara 2026, araştırıldı)
- Instagram resmi bir günlük limit yayımlamıyor. Bildirilen pratik limit çoğu hesap için ~5/gün; aşınca 30 güne kadar deneme kapanabiliyor. Ata kararı (8 Ara 17:18): **en fazla 5 deneme / 24 saat (kayan pencere)**. Sabit IG deneme saatleri her gün 18:45, 19:45, 20:45, 21:45, 22:45 (ana video 19:45); aynı saatler her gün kullanılınca hiçbir 24 saatte 5 aşılmaz. 6. deneme asla planlanmaz.
- Help Center notu: deneme "yeni reel" olmalı; daha önce paylaşılan içerik algılanırsa erişim kısılır. Kopya algılanınca sadece ilki izlenir.
- Kopya sayılmamak için: aynı konudan aynı gün mümkünse en fazla 2–3 deneme, benzer kancalar farklı günlere, aralarında ≥24 saat tercih edilir. İlk 7 sn görüntü + ses tamamen farklı; gövde de farklı (başka stil render, başka kurgu/süre, başka müzik). Sadece üst yazı/kanca metni değişen versiyon ATILMAZ.
- Eski reeli aynen deneme olarak tekrar atma.
- Takvim kontrolü: her planlamadan önce getScheduledPosts ile 24 saatlik pencerede TRIAL_REEL sayısını say (draft hariç).
- **Varyasyon sayısı (Ata 8 Ara 18:02):** 14 Ara'dan itibaren her ana videoya EN AZ 5 deneme (ana + ≥5 = ≥6 IG deneme / konu, 2 güne yayılır, günde ≤3 aynı konu). Her deneme farklı kanca + farklı kesim/süre + farklı stil (kısa kesim, yüzle açılış, gerçek B-roll + üst başlık, haber, sinema/neon UI). 24 saatte toplam 5 limiti geçilmez.
- **STİL ÇEŞİTLİLİĞİ (Ata 8 Ara 19:44, "bu varyasyonların hepsi aynı animasyon stili"):** Renk filtresi/kesim/müzik farkı STİL DEĞİLDİR. Her konunun 6 versiyonu 6 AYRI görsel dilde: 1) FV çizgi animasyon (ana) 2) Neon arayüz simülasyonu (telefon/banka ekranı, glow) 3) Gerçek görüntü + üst başlık (Pexels foto/B-roll tam ekran) 4) Konuşan kafa (avatar tam ekran + dev rakam + kelime altyazı) 5) Haber (son dakika bandı, manşet kartı, resmi tablo) 6) Açık zemin / beyaz tahta. Şablonlar tek kez kurulur, her konuda tekrar kullanılır.
- **SİNEMATİK KURGU (Ata 8 Ara 19:48):**
  - Kanca çok kaliteli olmalı (hookscore ≥75 hedef; merak boşluğu + izleyicinin kendi parası/pozisyonu).
  - Kancadan sonra 1–2 sn NEFES: ses susar, düşük drone/riser + yavaş kamera itmesi / karartma / tek dev kelime. Sonra video EN CAN ALICI yerden devam eder (kronolojik giriş yok, en çarpıcı rakam/sahne ile).
  - Hafif sinematik hava: yavaş kamera hareketleri, derinlik bulanıklığı, film grain + vinyet, ışık süpürmesi, bas vuruşlu ses tasarımı.
  - TEMPO: yazılar/animasyonlar okunabilir hızda. Her rakam/kart ekranda en az ~1,5 sn kalır; aynı anda tek yeni öğe; sayaçlar ≥0,8 sn; altyazı bloğu cümle bitmeden kaybolmaz.
  - Ses: klon düz okuyor → HeyGen pitchVariance (tonlama) + [pause] denemesi; Ata'nın seçtiği ayar kullanılır.
- **SES AYARI (Ata 8 Ara 19:52):** HeyGen create_speech: pitchVariance 1.7, speed 1.0, seed sabit. Metinde vurgu yerlerinde "..." ve [pause]. Kurguda cümle sonları / "..." duraklarına +0,50 sn yumuşak geçişli sessizlik eklenir (ses hızına/kelimelere dokunulmaz). Kancadan sonraki "nefes" ayrıca 1–1,5 sn. pitchVariance 1.4 "absürt" bulundu, kullanılmaz.
- **LİMİT TESTİ (Ata 8 Ara 21:55):** 9 Ara'dan itibaren 1 hafta günde 6 deneme (sabit saatler 17:45, 18:45, 19:45, 20:45, 21:45, 22:45; ana video 19:45). Ata uygulamada "limite yaklaştınız" uyarısını görürse hemen 5'e dönülür. Sorun yoksa sonraki hafta 8 değerlendirilir. 30/gün (Ootto iddiası) uygulanmaz: limit + kopya riski.

- **DENEME TARİFİ v4 (19 Ara, refs/analiz_2026-12-19.md):** `atrials.py` tarzı "yeni kanca + ana videonun birebir gövdesi" YASAK (kopya damgası: 0–1 izlenme). Her deneme kendi açısına göre yeniden yazılmış + yeniden seslendirilmiş 20–30 sn gövde, farklı görsel dizisi, farklı müzik, farklı altyazı stili; ana videoyla ortak ses/görüntü ≤ 3 sn. Konu başına en fazla 1 ana + 3 deneme. Hedef atlama oranı ≤ %45.
- **KREDİ:** HeyGen kredisi 7 Oca 2027 11:59'da (TR) sıfırlanır; kalan kredi o tarihe kadar planlı tüketilir (Ata 19 Ara).
- **SES STANDARDI v4 — NOKTALAMA/VURGU (Ata 19 Ara 02:07: "listede... Türkiye yok", "noktalama ve vurgularda hata var, çok dikkat"):** (1) script.txt'de HER SATIR TEK CÜMLE; iki cümle ya da "şu:" kalıbı aynı TTS çağrısına girmez ("Kural şu." ayrı satır). Aynı çağrıdaki ikinci cümlenin önündeki durak 0,16–0,24 sn'de kalıyor, çağrılar arası 0,5–0,7 sn → ritim bozuluyor. (2) Birleştirme `tools/birlestir_durak.py <klasör> durak.json out.wav`: baş/son sessizlik kırpılır, duraklar elle verilir (kısa karşıtlık 0,30–0,40; cümle sonu 0,50–0,55; ters köşe sonrası 0,70; kanca sonrası 1,0). (3) `tools/vurgu_qa.py script.txt <klasör>`: düz cümle sonunda perde düşmeli; ASILI çıkan cümle başka seed ile yeniden üretilir. ses_qa takılma denetimi ayrıca çalışır. (4) Bu ikisi temiz olmadan Ata'ya ses gönderilmez.

## KARUSEL / HİKAYE TASARIM KURALLARI (Ata 21 Ara 17:57)
- Farklı tarzlar denenir ama hepsi profille uyumlu: aynı renk ailesi (koyu zemin, sarı #ffd21f vurgu), Ata'nın kesilmiş fotoğrafları, "Paranın Dili" imzası.
- "Template kullanmışlar" dedirtmeyecek özel tasarım: hazır kalıp taklidi (tweet kartı, IG yazı kutusu) yerine kendi elemanlarımız: elle çizilmiş fosforlu kalem vurgusu, damga, dış çizgili dev numara, segmentli ilerleme çubuğu, gren doku.
- İçerik takip ettirmeli: seri adı ve numarası (ör. "Para Dosyası № 01"), son slaytta takip sebebi (her hafta yeni dosya) + yorum çağrısı (sıradaki konuyu sen seç). Uydurma vaat yok.
- Türkçe: HTML'de lang="tr" zorunlu (büyük harfte İ). Başlık yazı tipi Saira Condensed / Sofia Sans Extra Condensed (test sürüyor), gövde Instrument Sans; kit/fonts/.
- Vurgu kutusu koyu yazı içeriyorsa İ noktası da kutunun içinde kalmalı (kontrol et).

## B-ROLL: GOOGLE FLOW (Ata, 22 Ara 2026)
- Varsayılan b-roll Google Flow (Omni 1.2 Flash, 9:16, 8 sn, sahne başı 24 kredi). Ata'nın Ultra planında ~10.000 Flow kredisi var (her ay 4'ünde yenilenir); kredi kısıtı yok.
- Sahne promptu senaryo satırına göre yazılır; ürün/marka gerekiyorsa gerçek fotoğraf referans olarak yüklenir.
- Flow sahnelerinde köşede "Görseller temsilidir" notu. "Yapay zekâ" yazılmaz, platform AI etiketi açılmaz.
- Gerçek kişi, gerçek kurum binası veya gerçek bir olayın kendisi Flow ile üretilmez (yanıltıcı olur). Bunlar için gerçek görüntü ya da animasyon.
- İndirme: editörde indir → 720p "Orijinal boyut". Pexels yalnızca Flow'un gereksiz kaldığı genel planlarda.

## 30 GÜN BÜYÜME PLANI (Ata 24 Ara 23:44–23:57; başlangıç 7 Oca 2027, HeyGen yenilenince)
Hedef: 30 günde +10.000 takipçi. Teşhis: refs/buyume_plani_30gun_2026-12-24.md.
- DÖRT KİTLE (Ata: "araba, YZ, finans, teknoloji izleyen adam da beni takip etsin"): her kitleye kendi dilinden AYRI video. Formül her kitlede aynı: izleyicinin kaybı/riski/fırsatı + somut rakam. Konu havuzu: plan/ocak_dort_kitle.md. Kitleleri finansa zorlama.
- SERİ + KAPANIŞ: Bankanın sana söylemediği #N · Galericinin söylemediği #N · Telefonunun senden sakladığı #N · Yapay zekâ cebine dokunuyor #N. Son cümle: "Takip et, yarın #N+1."
- DENEME VARYANTI: kanca + açılış + b-roll + müzik değişir (eski tarif) VE en sonda `python3 tools/fark_katmani.py girdi.mp4 cikti.mp4 --seed <varyant no>` (küçük nokta + kontrast/sıcaklık/doygunluk + %1–2,5 kırpma; referans eceemaltayy DhG77yPBoWy). Ölçüm: katman tek başına pHash farkı ~3/64, yeni açılış+b-roll ~24/64 → katman EK, tek başına çözüm değil. Aynı seed iki varyantta kullanılmaz.
- YORUM→DM: Her videoda tek anahtar kelime ("RASYO yaz…"). Her video için dm/icerik/<konu>.json → `python3 dm/pdf_uret.py` ile PDF, dm/kurallar.json'a kural. Sunucu: dm/sunucu.py (Meta uygulaması kurulana kadar pasif). KVKK onayı olmadan lead toplanmaz.
- PROFİL: plan/profil_onerisi.md (bio + sabit 3 reel) — Ata kendisi uygular.
- Collab ve ücretli reklam plandan çıkarıldı (Ata). Ata kendi çekimi şimdilik ertelendi.

## İLK 3 SANİYE KURALI (Ata 25 Ara: "ilk 5 saniye tüm gücümüzle izleyiciyi tutmalıyız")
Veri (107 reel): geçme oranı <%45 → medyan 5.680 izlenme, 16'nın 6'sı >20 bin; >%58 → 32 reelde hiç 20 bin yok. İlk 10 videonun geçme medyanı %41, izleme 22,7 sn; genel %54,7, 12,6 sn. HEDEF: geçme <%45.
1. İlk cümle: ilk 8 kelimede somut rakam + izleyicinin kendi parası/kaybı/hakkı ("bırakıyor olabilirsin", "eridi", "fazla ödüyorsun"). İstisna: şok olay (kilitli PC'den mail atan YZ) — rakamsız da olur ama olay ilk 2 sn'de görünmeli.
2. Yasak açılış: "Yapay zekâ …" soyut, "Önce…/Eğer…/Neden…", rakamsız soru, tavsiye cümlesi, reklam.
3. Kare 1: rakam ekranda büyük + hareket; logo/giriş yok; 1,5 sn'de ilk kesme.
4. `python3 tools/kanca_puan.py "kanca"` → 70 altı yayına çıkmaz (filtre; 9 bilinen örnekte 7 doğru — son karar veri).
5. Kredi harcamadan düzeltme: gövdeden rakamlı cümleyi başa al (kanca–gövde kuralına uygun), ekrana büyük rakam kartı.
6. 24 saat sonra her denemenin IGRE30'una bak: >%55 ise o gövdeden yeni varyant yok; <%45 ise yeni tarifle 2 varyant daha.

## 7 OCAK SONRASI: HER VİDEO İZLENMELİ (Ata 26 Ara 02:19 — "analizi kuvvetli yapalım, her videomuz izlenmeli")
YAYIN ÖNCESİ — KAPI (atlanamaz): `python3 tools/yayin_kapisi.py video.mp4 --kanca "…" --konu "…" --kw "…" --tarih YYYY-AA-GG [--seed N]`
 kanca puanı ≥70 · kanca–gövde PASS · 25–60 sn · aynı konu 7 günde yok · günde ≤5 deneme · yeni fark katmanı seed'i. KALAN zamanlanmaz.
 Her konu için en az 3 kanca yazılır, puanlanır, en iyisi A, ikincisi B varyantının kancası olur (aynı gövde, farklı açılış).
YAYIN SONRASI — ANALİZ:
 24. saat: Metricool IGRE02,06,23,11,24,26,30 → `python3 tools/deneme_karar.py veri.json` → ÖLÇEKLE / BEKLE / DURDUR.
  ÖLÇEKLE (≥10 bin veya geçme <%45): yeni tarifle 2 varyant + profile paylaşım adayı (Ata onayıyla).
  DURDUR (geçme >%55): o gövdeden varyant yok; neden (kanca türü, konu, açılış görüntüsü) log.md'ye.
 72. saat: BEKLE'ler tekrar.
 Haftalık (Pazartesi): kanca_veri.tsv ile kanca puanı kurallarını yeniden ayarla; hangi kanca türü/kitle/konu kazandı → o hafta konu havuzunu buna göre değiştir. Rapor Ata'ya.
 Hedef çizgi: deneme medyanı ≥5.000 izlenme, geçme medyanı <%48. Bir hafta tutmazsa formatı değiştir, aynı şeyi daha çok basma.

## VİRAL KONTROL LİSTESİ (referans: createcontent.club Dg4-L0fTRWn, "1B+ izlenmenin arkasındaki liste") — 7 Ocak sonrası her senaryo/kurgu
Bizde HAZIR: yazılı kanca kartı (1) · altyazı (5) · ışık/ses/kamera = avatar (6,7,16) · 60 sn altı (13) · görsel/b-roll (15).
EKLENENLER:
- (2) CEVAP 5 SANİYEDE: kancanın vaat ettiği rakam/sonuç ilk 5 sn içinde söylenir; detay sonra. "Sonunda söyleyeceğim" yok.
- (3) NUMARALI YAPI: uygun konularda "3 şey / 5 madde" listesi; boş satırlar baştan ekranda görünür, her madde söylendikçe dolar (açık döngü — izleyici listenin bitişini bekler). Haftada en az 2 videoda kullan.
- (4) KANIT İLE YENİDEN KANCA: 8–12. sn'de ekrana kanıt (Resmî Gazete/kurum sayfası ekran görüntüsü, hesap tablosu, grafik) + "bakın, resmi rakam bu".
- (8) YORUMA ÇAĞRI: son cümle DM anahtar kelimesi ("RASYO yaz, tabloyu DM'den atayım") — DM botu ile birleşik.
- (9) TON: avatar sesinde expressivenessBoost 0.5→0.7 dene (A/B); düz okuma hissi yok.
- (10, 12) KANITLANMIŞ KONU + KANCA: konu ya bizim ≥20 bin videomuzun türünden ya rakip hesapta 3x üstü patlamış formatından; kanca kanca_puan ≥70.
- (11) BOŞLUKLARI KES: doğal tempo KORUNUR (Ata 26 Ara: 0,3 sn'ye sıkıştırma aceleci ve anlaşılmaz duruldu, iptal). Sadece 1 sn üstü ölü boşluklar ~0,8 sn'ye iner: `python3 tools/bosluk_kisalt.py ana.wav ana_kisa.wav`. Kapı: 1 sn üstü boşluk 0 olmalı.
- (14) BASİT DİL: cümle ≤14 kelime, terim varsa hemen günlük karşılığı.

## ALT KANCA ZORUNLU (Ata 26 Ara — kaynak refs/alt_kanca_listesi.md)
Kanca cümlesinden hemen sonra (≤5 sn) tek bir alt kanca: SOSYAL KANIT / FOMO-KAYIP / HEYECAN / YENİLİK / GÜVENCE'den biri.
Senaryo onayında Ata'ya "Kanca + Alt kanca (tür)" ayrı satırda gösterilir. Kapıda: `--altkanca "…"` boş olamaz, ≤20 kelime.
Alt kanca cevabı VERMEZ (cevap 5. sn'de kancanın rakamıdır, çözüm gövdede). Sosyal kanıtta sadece gerçek/kaynaklı rakam.

## KİŞİSEL MARKA (Ata 26 Ara — Create Content Club, "How to build a personal brand (full course)"; döküm pd_work/yt/ccc.txt)
- ARAŞTIRMA TAHMİNLE YAPILMAZ: Konu = dikkatin zaten olduğu yer. Her hafta 4 kitlenin rakip hesaplarını izlenmeye göre sırala (ig-viral, kendi ortalamasının 3 katı üstü olanlar). Ata'nın kendi Keşfet'i 4 kitleye göre eğitilir (beğen/kaydet/"ilgileniyorum", her kitleden en iyi 5 hesabı takip).
- YAPIYI KOPYALA, KONUYU VE ÇAĞRIYI DEĞİŞTİR: patlamış videonun yapısı (kanca, alt kanca, akış, ritim) korunur; içerik bizim, çağrı bizim hedefimize göre (takip ya da DM anahtar kelimesi). Mevcut %70/%30 kuralıyla aynı.
- ÇAĞRI HEDEFE GÖRE: büyüme videosunda "takip et, yarın #N+1"; dosya/lead videosunda "X yaz, DM'den atayım". Herkes videoyu sonuna kadar izler, ilgilenen yorum yapar → Instagram videoyu daha çok kişiye açar.
- KAZANANI YENİDEN KULLAN: ≥20 bin izlenen eski videolarımız en sağlam konu kaynağı. 30 günden eskiyse geliştirilmiş hâliyle (yeni kanca, yeni açılış, güncel rakam) yeniden çıkar. Sıra: emekli promosyon, altın erime, kilitli PC'den mail atan YZ, sigorta iadesi, dosya masrafı, WhatsApp.
- BASİTLEŞTİR: uzman dili yok; bankacılık/hukuk terimi geçerse hemen günlük karşılığı.
- PROFİL: plan/profil_onerisi.md (v2) — yüz fotoğrafı, aranabilir isim, 3 satır bio, sabitlenen tanıtım/kanıt/çağrı, kanıt ve itiraz hikâyeleri.
- HİKÂYELER: her gün; itirazları önceden cevapla ("yatırım tavsiyesi mi?", "kaynak?"), yeni reele yönlendir.
- İÇERİK TAKVİMİ: fikir → senaryo → üretim → kurgu → zamanlandı → yayında aşamalarıyla tek tablo (queue.md + Metricool).

## WINDDBIZ EKLERİ (Ata 27 Ara — refs/winddbiz_rehberler_2026-12-27.md)
- FORMAT: haftada en az 2 video avatar+b-roll dışı formattan (sıralama, A vs B, efsane çürütme, işaret listesi, hatalar, önce/sonra). Bir format 3 videodan önce yargılanmaz.
- KANCA 3 ADIM: bağlam → eğilim (izleyicinin inandığı) → ters köşe. Ters köşe videoda kanıtlanmalı.
- AKIŞ: ortadan başla, tek açık soru, cümle bağları "ama / o yüzden", 15 sn'de ilk zirve, sonda cevap ve bitir. Ekranda her 2 sn bir değişiklik.
- FİKİR EŞİĞİ: rakip videosu kendi ortalamasının ≥5 katıysa fikir çalışıyor; 1–2 hafta içinde bizim versiyon.
- PLATFORM KARNESİ: FB/TT/YT her biri kendi ortalamasıyla; birinde ≥2 kat, diğerinde kötü → kötü olanda yeni kapak/açıklama/saatle ikinci hayat.
- KALİBRASYON: Ata'dan 3 eski videonun Instagram saniye tutma grafiği (1 patlayan, 2 sönen) → zayıf satır alışkanlığı.
- ÖN PUAN: Higgsfield virality_predictor sadece Ata onayıyla (kredi).

## KARUSEL STİL KURALI (Ata, 27 Ara 18:51)
- Ata'nın kendi fotoğrafları (t1/t7/t8 vb. kare yakalamaları) KULLANILMAZ. Yüz YALNIZCA kit/foto_onayli/ içindeki 7 HeyGen görseliyle (Ata seçti, 27 Ara 19:03). Yazı yüzün üstüne gelmez; görsel boş alana yerleşir. Yüz her zaman net ve tam görünür: kit/foto_onayli/kare/ içindeki yüz ortalanmış kırpımlar, YUVARLAK çerçeve + stil renginde halka. Dikdörtgen/yatay kırpma yok.
- Her karusel farklı stil: krem liste (Playfair+mavi), kur paneli (koyu+mono+çubuk), gazete (DM Serif+kırmızı), veri grafiği (gerçek veri SVG), fiş/makbuz (mono), ilan vs gerçek (Anton+sarı blok). Üretici kit/karusel_stiller.py.
- Yapı (ig-carousel/carousel-builder): kapak ≤6–8 kelime, 2. slayt "neden önemli" (ikinci kapak), her slaytta tek fikir + görsel öğe, sondan bir önceki slayt ÖZET (ekran görüntüsü slaytı), son slayt tek çağrı.
- Hikâyeler o günün karusel stilinde.

## PREMIUM MARKA SİSTEMİ (Ata onayı, 27 Ara 20:10) — karusel ve hikâyede TEK sistem
- Renk: siyah #0d0d0d, kırık beyaz #f3efe7, tek altın #c8a96a. Neon/çok renk YOK.
- Yazı: başlık DM Serif Display (vurgu kelime altın italik), gövde Inter Tight, etiket IBM Plex Mono.
- Slayt başına başlık ≤ 8 kelime, alt satır ≤ 14 kelime. Tonla yazı yok; tek dev rakam slaytları serbest.
- Her slaytta aynı çerçeve: üstte PARANIN DİLİ · № XX, altta @atamertuysaler + sayfa noktaları + altın ok.
- Kapak: başlık üstte siyah alanda; fotoğraf altta, yüzün ÜSTÜNE HİÇBİR ŞEY gelmez. Büyük altın "Kaydır →" düğmesi. Kapak fotoğrafı kemerli portre çerçevesinde (kit/foto_onayli/portre, başın üstünde boşluk); yüz/saç asla kesilmez, üstüne yazı/düğme gelmez.
- Çeşitlilik düzen ile sağlanır (tek cümle / dev rakam / karşılaştırma / tablo / grafik), renk ve fontla değil.
- Üretici: kit/karusel_premium.py. Eski stiller (karusel_stiller.py, karusel_talha_stili.py) kullanılmaz.
