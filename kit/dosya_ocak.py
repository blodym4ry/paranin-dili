# Para Dosyası № 01–06 + 22 hikaye (28 Ara 2026 – 7 Oca 2027). Stil: kit/dosya_stil.py
import asyncio, os, sys
src = open('/home/claude/paranin-dili/kit/dosya_stil.py').read().split('def marker')[0]
exec(src)  # links, Y, CSS, D, F, X, async_playwright
OUT = '/home/claude/pd_work/ocak/out'
def marker(c): return '<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M6 22 C90 8 220 14 394 6 L398 70 C300 86 160 96 10 92 Z" fill="'+c+'"/></svg>'
def mk(t, c=None): return f'<span class="mk">{marker(c or Y)}{t}</span>'
def foot(i, n): return '<div class="foot"><span>@atamertuysaler</span><div class="bar">'+''.join(f'<i class="{"on" if j<i else ""}"></i>' for j in range(n))+f'</div><span>{i}/{n}</span></div>'
def meta(no): return f'<div class="meta"><span>PARA DOSYASI <b>№ {no}</b></span><span>PARANIN DİLİ</span></div>'
def item(no, num, h, p, l1, v1, l2, v2, src, i, n):
    return (f'<div class="s"><div class="rule"></div>{meta(no)}<div class="big">{num}</div><div class="src">KAYNAK: {src}</div>'
            f'<div class="it"><h2>{h}</h2><p>{p}</p><div class="duo"><div class="k"><small>{l1}</small>{v1}</div>'
            f'<div class="y"><small>{l2}</small>{v2}</div></div></div>{foot(i, n)}</div>')
def cover(no, title_html, sub, stamp, foto, n, px=132):
    return (f'<div class="s"><div class="rule"></div>{meta(no)}'
            f'<div style="position:absolute;right:0;top:360px;width:640px;height:990px;z-index:1;background:url({F}{D}/{foto}) center 18%/cover;-webkit-mask-image:linear-gradient(to right,transparent 0,#000 38%),linear-gradient(to bottom,transparent 0,#000 22%);-webkit-mask-composite:source-in;mask-composite:intersect;filter:saturate(.95) contrast(1.03)"></div>'
            f'<div class="hd" style="position:absolute;left:76px;top:180px;font-size:{px}px;z-index:2">{title_html}</div>'
            f'<div style="position:absolute;left:76px;top:880px;width:470px;font-size:38px;line-height:1.4;color:#d6d3ca;z-index:2">{sub}</div>'
            f'<div class="stamp" style="left:70px;top:1090px;z-index:3">{stamp}</div>'
            f'<div style="position:absolute;right:64px;top:150px;font-family:\'Saira Condensed\';font-weight:700;font-size:30px;letter-spacing:3px;color:{Y};z-index:3">KAYDIR →</div>'
            f'{foot(1, n)}</div>')
def last(no, title_html, body, cta, n, foto='t7.jpg'):
    return (f'<div class="s"><div class="rule"></div>{meta(no)}'
            f'<div style="position:absolute;left:0;right:0;bottom:190px;height:640px;z-index:1;background:url({F}{D}/{foto}) center 30%/62% auto no-repeat;-webkit-mask-image:radial-gradient(ellipse 42% 62% at 50% 58%,#000 60%,transparent 100%)"></div>'
            f'<div style="position:absolute;inset:auto 0 0 0;height:420px;background:linear-gradient(transparent,#0e0f12 75%);z-index:2"></div>'
            f'<div class="hd" style="position:absolute;left:76px;right:70px;top:150px;font-size:92px;z-index:3">{title_html}</div>'
            f'<div style="position:absolute;left:76px;right:70px;top:520px;font-size:38px;line-height:1.42;color:#d6d3ca;z-index:3">{body}</div>'
            f'<div style="position:absolute;left:76px;right:70px;bottom:120px;display:flex;align-items:center;justify-content:space-between;z-index:3">'
            f'<div style="font-family:\'Saira Condensed\';font-weight:800;font-size:56px;text-transform:uppercase;line-height:1">Takip et,<br><span style="color:{Y}">dosyayı kaçırma</span></div>'
            f'<div style="background:{Y};color:#0e0f12;font-weight:700;font-size:32px;padding:18px 26px;border-radius:40px">{cta}</div></div></div>')

K = {}
# ---------- № 01 · 28 Ara · Yıl bitmeden 4 para işi
n = 6
K['d1'] = [
 cover('01', f"YIL<br>BİTMEDEN<br>{mk('4 PARA')}<br>{mk('İŞİ')}", "31 Aralık'tan sonra hepsi daha pahalı ya da daha zor.", "31 ARALIK'A 3 GÜN", 't7.jpg', n, 138),
 item('01','1',"Harç ödeyeceğin işi Aralık'ta bitir","Pasaport, ehliyet gibi harçlar 1 Ocak'ta artıyor. Kanundaki oran %27,83; bazılarında daha düşük oran belirlenebilir.",
      "KAÇIRIRSAN","Ocak'ta <b>%27,83'e kadar</b> pahalı","ŞİMDİ YAPARSAN","Bugünkü tutarı ödersin","VUK TEBLİĞ 599",2,n),
 item('01','2',"Telefon kaydını Ocak'a bırakma","Yurt dışından getirdiğin telefonun IMEI kayıt harcı da yeni yılda güncelleniyor.",
      "KAÇIRIRSAN","Harç binlerce lira yükseliyor","ŞİMDİ YAPARSAN","31 Aralık'a kadar eski tutar","HARÇLAR KANUNU",3,n),
 item('01','3',"Vadeli hesabının yenileme gününe bak","Mevduat vergisi (stopaj) oranlarının süresi 31 Aralık'ta doluyor. Vadesi yenilenen hesaba o günkü karar uygulanır.",
      "KAÇIRIRSAN","Yeni oranı sonradan öğrenirsin","BUGÜN","6 aya kadar <b>%17,5</b>, 1 yıla kadar <b>%15</b>","CB KARARI 11444",4,n),
 item('01','4',"Kart borcun büyüdüyse yapılandırmaya bak","Borç 48 aya kadar bölünebiliyor, aylık faiz en fazla %2,94. Başvurmazsan uygulanmıyor.",
      "KAÇIRIRSAN","Kart faizi işlemeye devam eder","ŞİMDİ YAPARSAN","Son başvuru <b>17 Mart 2027</b>","BDDK 11619",5,n),
 last('01', f"Bu dosyayı kaydet.<br>{mk('Sıradakini')}<br>sen seç.", "Her hafta bir para dosyası: seni ilgilendiren karar, rakamıyla. Bir sonraki dosyanın konusunu yorumlara yaz.", "@atamertuysaler", n, 't8.jpg'),
]
# ---------- № 02 · 29 Ara · Kur %20 artsa
n = 8
K['d2'] = [
 cover('02', f"KUR BİR<br>GECEDE %20<br>ARTSA {mk('PARAN')}<br>{mk('NE OLUR?')}", "6 durum, rakamıyla. Kendi kutunu bul.", "KAYDET, LAZIM OLUR", 't1.jpg', n, 124),
 item('02','1',"TL birikimin faizdeyse","Rakam aynı kalır, dolar karşılığı erir. Örnek: dolar 51,6 TL iken.",
      "BUGÜN","1.000.000 TL ≈ <b>19.400 $</b>","KUR +%20 OLURSA","Yine 1.000.000 TL ≈ <b>16.150 $</b>","DOLAR/TL 24 ARA",2,n),
 item('02','2',"Faiz bu kaybı kapatır mı?","Politika faizi yıllık %36. Bu, ayda yaklaşık %3 eder.",
      "BİR GECEDE","Dolar bazında <b>-%17</b>","FAİZLE","Kapatması <b>aylar</b> sürer","TCMB PPK ARALIK",3,n),
 item('02','3',"TL borcun varsa","Borç rakamı sabit kalır. Gelirin kurla birlikte artarsa yükü hafifler.",
      "BUGÜN","100.000 TL borç","KUR +%20 OLURSA","Yine 100.000 TL, enflasyonla erir","MEKANİZMA",4,n),
 item('02','4',"Dövize bağlı borç ya da ödeme","Döviz kredisi, dolar bazlı kira ya da taksit: TL karşılığı aynı gün artar.",
      "BUGÜN","1.000 $ = <b>51.600 TL</b>","KUR +%20 OLURSA","1.000 $ = <b>61.920 TL</b>","MEKANİZMA",5,n),
 item('02','5',"Maaşın","Bordrodaki rakam değişmez. İthal ürün, akaryakıt ve elektronik hızla pahalanır.",
      "AYNI KALAN","Maaşın TL rakamı","PAHALANAN","Telefon, benzin, ithal ne varsa","MEKANİZMA",6,n),
 item('02','6',"Kur koruması artık yok","2021'de kur farkını devlet ödüyordu. O sistem tamamen kapandı.",
      "2021–2026","Kur korumalı mevduat","AĞUSTOS 2026","Bakiye <b>0 TL</b>, sistem kapandı","BDDK BÜLTEN",7,n),
 last('02', f"Bu dosyayı kaydet.<br>{mk('Paran hangi')}<br>{mk('kutuda?')}", "Yorumlara yaz: TL, döviz, altın ya da borç. Bu tahmin değil, mekanizma. Yatırım tavsiyesi değildir.", "@atamertuysaler", n),
]
# ---------- № 03 · 31 Ara · Ocak'ta 6 rakam
n = 8
K['d3'] = [
 cover('03', f"OCAK'TA<br>{mk('6 RAKAM')}<br>DEĞİŞİYOR", "Cebine dokunan altısı, tarihi ve kaynağıyla.", "YARIN BAŞLIYOR", 't8.jpg', n, 140),
 item('03','1',"Asgari ücret net 36.521 TL","1 Ocak'tan itibaren geçerli. Aylık artış 8.445,60 TL, yaklaşık %30.",
      "2026","<b>28.075,50 TL</b>","2027","<b>36.521,10 TL</b>","ÇSGB, 22 ARA",2,n),
 item('03','2',"Trafik cezaları %27,83 artıyor","Yeniden değerleme oranı trafik cezalarına doğrudan uygulanıyor. Bu kalemde indirim yetkisi yok.",
      "2026'DA","<b>1.000 TL</b> olan bir ceza","2027'DE","Yaklaşık <b>1.278 TL</b>","VUK TEBLİĞ 599",3,n),
 item('03','3',"MTV ve harçlar: oran kararı bekleniyor","Kanundaki oran %27,83. Cumhurbaşkanı kararıyla %21'e sınırlanması bekleniyor; 2026'da %18,95 uygulanmıştı.",
      "KANUNDAKİ ORAN","<b>%27,83</b>","BEKLENEN","<b>%21</b> (kesin değil)","GİB / MTV KANUNU",4,n),
 item('03','4',"Mevduat güvencesi yükseliyor","Bir bankadaki mevduatının devlet güvencesindeki kısmı 2027 başından itibaren artıyor.",
      "ŞU AN","<b>1.200.000 TL</b>","2027 BAŞINDAN","<b>1.600.000 TL</b>","TMSF 2026/880, RG 18 ARA",5,n),
 item('03','5',"SSK ve Bağ-Kur emekli zammı","Ocak zammı 6 aylık enflasyon kadar. 5 ayın toplamı belli, son ay 4 Ocak'ta açıklanacak.",
      "5 AYLIK","<b>%9,49</b>","KESİN ORAN","<b>4 Ocak 2027</b>","TÜİK",6,n),
 item('03','6',"Memur ve memur emeklisi","Ocak'ta toplu sözleşme %5 ve enflasyon farkı birlikte uygulanıyor.",
      "5 AYLIK TOPLAM","<b>%7,45</b> (%5 + fark)","KESİN ORAN","<b>4 Ocak 2027</b>","TÜİK / KAMU HAKEM",7,n),
 last('03', f"Hangisi seni<br>{mk('en çok')}<br>etkiliyor?", "Numarasını yorumlara yaz. 4 Ocak'ta kesin rakamlar gelince bir sonraki dosyada hesaplıyoruz.", "@atamertuysaler", n, 't1.jpg'),
]
# ---------- № 04 · 2 Oca · Altın/gümüş rasyosu
n = 7
K['d4'] = [
 cover('04', f"ALTIN,<br>GÜMÜŞÜN<br>{mk('86 KATI')}", "Bu oran son 26 yılın %89'unda daha düşüktü. Tarih ne yaptı?", "VERİ, TAVSİYE DEĞİL", 't7.jpg', n, 140),
 item('04','1',"Rasyo ne demek?","1 ons altınla kaç ons gümüş alınır? 24 Aralık kapanışında cevap 85,9.",
      "ALTIN (ONS)","<b>3.660 $</b>","GÜMÜŞ (ONS)","<b>42,62 $</b>","VADELİ KAPANIŞ 24 ARA",2,n),
 item('04','2',"Bugün tarihin neresinde?","2000'den beri günlerin %89'unda rasyo bundan düşüktü.",
      "2000–2026 ORTANCA","<b>68,6</b>","BUGÜN","<b>85,9</b>","6.604 GÜNLÜK VERİ",3,n),
 item('04','3',"Rasyo 85'i geçince ne oldu?","2000–2025'te bu günlerin %72'sinde gümüş sonraki 12 ayda altından iyi getiri verdi.",
      "ORTANCA ALTIN","<b>+%27</b>","ORTANCA GÜMÜŞ","<b>+%42</b>","2000–2025, 867 GÜN",4,n),
 item('04','4',"Ama yol düz değil","Mart 2019'da 85'i geçen rasyo bir yılda 126'ya çıktı. Gümüş önce %24 düştü, sonra yükseldi.",
      "MART 2019","Rasyo <b>85</b>","MART 2020","Rasyo <b>~126</b>","GÜNLÜK KAPANIŞ VERİSİ",5,n),
 item('04','5',"Altın sabit kalırsa gümüş kaç olur?","Altın 3.660 $'da kalsa, rasyoya göre gümüşün karşılığı:",
      "RASYO 100 OLURSA","<b>36,6 $</b>","ORTANCAYA DÖNERSE","<b>53,4 $</b>","SENARYO, TAHMİN DEĞİL",6,n),
 last('04', f"Sen hangisini<br>{mk('tutuyorsun?')}", "Altın, gümüş ya da hiçbiri: yorumlara yaz. Geçmiş getiri geleceği göstermez. Yatırım tavsiyesi değildir.", "@atamertuysaler", n, 't8.jpg'),
]
# ---------- № 05 · 4 Oca · Mevduat vergisi (YAYINDAN ÖNCE 2027 stopaj kararını doğrula)
n = 6
K['d5'] = [
 cover('05', f"MEVDUAT<br>FAİZİNİN<br>{mk('HEPSİ SENİN')}<br>{mk('DEĞİL')}", "Banka faizi yatırmadan önce vergi kesiyor. Ne kadar?", "HESABINA BAK", 't1.jpg', n, 128),
 item('05','1',"Faizden vergi kesiliyor","Buna stopaj deniyor. Banka keser, hesabına net tutar geçer.",
      "BANKANIN SÖYLEDİĞİ","<b>Brüt</b> faiz","HESABINA GEÇEN","<b>Net</b> faiz","GVK GEÇİCİ 67",2,n),
 item('05','2',"Vade uzadıkça vergi düşüyor","1 yıla kadar vadede oran %15.",
      "6 AYA KADAR","<b>%17,5</b>","1 YILDAN UZUN","<b>%10</b>","CB KARARI",3,n),
 item('05','3',"100.000 TL, 32 gün","Yıllık brüt %43 ile (TCMB ortalaması %43,3):",
      "BRÜT FAİZ","<b>3.770 TL</b>","%17,5 KESİNTİDEN SONRA","<b>3.110 TL</b>","ÖRNEK HESAP",4,n),
 item('05','4',"Oran değişirse ne olur?","Açık hesabın vadesi dolana kadar eski oran geçerli. Yeni oran vade yenilenince başlar.",
      "AÇIK HESAP","Eski oran","VADE YENİLENİNCE","Yeni oran","CB KARARI",5,n),
 last('05', f"Vadeli hesabın<br>{mk('kaç günlük?')}", "Yorumlara yaz: 32 gün, 3 ay, 6 ay ya da 1 yıl. Yatırım tavsiyesi değildir.", "@atamertuysaler", n),
]
# ---------- № 06 · 6 Oca · Kredi faizi
n = 6
K['d6'] = [
 cover('06', f"KREDİ FAİZİ<br>{mk('%5 DEĞİL,')}<br>{mk('%61')}", "Banka krediyi aylık, mevduatı yıllık söyler. Aynı birime çevirdik.", "TEKLİFTEN ÖNCE OKU", 't8.jpg', n, 132),
 item('06','1',"Aynı birime çevir","Aylık oranı 12 ile çarp. Kaba hesap ama farkı hemen görürsün.",
      "İLANDAKİ","Aylık <b>%5,05</b>","YILLIK KARŞILIĞI","<b>%60,6</b>","TCMB, 4 ARA HAFTASI",2,n),
 item('06','2',"Banka paranı kaça alıp kaça satıyor?","Aynı haftanın ortalamaları. Aradaki fark brüt; bankanın masrafları da bunun içinde.",
      "MEVDUAT","<b>%43,3</b>","İHTİYAÇ KREDİSİ","<b>%60,6</b>","TCMB PPK ÖZETİ",3,n),
 item('06','3',"Kredi türüne göre","Ticari kredi ortalaması %47,9.",
      "KONUT","<b>%41,1</b>","TAŞIT","<b>%47,8</b>","TCMB PPK ÖZETİ",4,n),
 item('06','4',"Faizin üstüne vergi var","İhtiyaç kredisinde faiz üzerinden KKDF ve BSMV alınır. Teklifte toplam geri ödemeye bak.",
      "SADECE FAİZ","Eksik resim","TOPLAM GERİ ÖDEME","Gerçek maliyet","MEVZUAT",5,n),
 last('06', f"Kredi çekecek<br>{mk('arkadaşına')}<br>gönder.", "Teklif aldığında aylık oranı 12 ile çarp. Bileşik hesapta rakam daha da büyür. Yatırım tavsiyesi değildir.", "@atamertuysaler", n, 't1.jpg'),
]

# ---------- Hikayeler (1080x1920)
CSS += f"""
.st .meta{{top:120px}}
.st .bigs{{position:absolute;left:60px;right:40px;font-family:'Saira Condensed';font-weight:800;line-height:.86;color:transparent;-webkit-text-stroke:5px {Y}}}
.card{{background:#1d1f24;border:2px solid #34363c;border-radius:22px;padding:26px 30px;font-size:40px;line-height:1.35;margin-bottom:18px}}
.card.y{{background:{Y};color:#0e0f12;font-weight:600;border-color:{Y}}}
.src{{top:572px!important}}
.op{{background:#1d1f24;border:3px solid #3a3c42;border-radius:26px;padding:34px 20px;text-align:center;font-family:'Saira Condensed';font-weight:800;font-size:56px;text-transform:uppercase}}
"""
def s_promo(no, title, img, alt):
    return (f'<div class="s st"><div class="rule"></div><div class="meta"><span>PARANIN DİLİ</span><span>YENİ <b>DOSYA № {no}</b></span></div>'
            f'<div class="hd" style="position:absolute;left:76px;right:70px;top:250px;font-size:118px">{title}</div>'
            f'<img src="{F}{OUT}/{img}" style="position:absolute;left:210px;top:820px;width:620px;border-radius:22px;transform:rotate(-4deg);box-shadow:0 40px 90px rgba(0,0,0,.6);z-index:2">'
            f'<div class="stamp" style="right:100px;top:760px;z-index:3;font-size:46px">PROFİLDE</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:170px;text-align:center;font-family:\'Saira Condensed\';font-weight:800;font-size:54px;text-transform:uppercase;z-index:3">{alt}</div></div>')
def s_rakam(k, num, px, text, srcx):
    return (f'<div class="s st"><div class="rule"></div><div class="meta"><span>PARANIN DİLİ</span><span><b>{k}</b></span></div>'
            f'<div class="bigs" style="top:480px;font-size:{px}px">{num}</div>'
            f'<div style="position:absolute;left:76px;right:70px;top:{480+int(px*0.95)+40}px;font-family:\'Saira Condensed\';font-weight:800;font-size:76px;line-height:1.06;text-transform:uppercase">{text}</div>'
            f'<div style="position:absolute;left:76px;right:70px;bottom:200px;font-family:\'Saira Condensed\';font-weight:700;font-size:30px;letter-spacing:2px;color:#8d8a80">KAYNAK: {srcx}</div></div>')
def s_soru(h, ops, cta):
    return (f'<div class="s st"><div class="rule"></div><div class="meta"><span>PARANIN DİLİ</span><span><b>SORU</b></span></div>'
            f'<div style="position:absolute;right:40px;top:300px;font-family:\'Saira Condensed\';font-weight:800;font-size:520px;line-height:.8;color:transparent;-webkit-text-stroke:5px #34363c">?</div>'
            f'<div class="hd" style="position:absolute;left:76px;right:70px;top:640px;font-size:110px">{h}</div>'
            f'<div style="position:absolute;left:76px;right:70px;top:1130px;display:grid;grid-template-columns:1fr 1fr;gap:22px">'+''.join(f'<div class="op">{o}</div>' for o in ops)+'</div>'
            f'<div style="position:absolute;left:76px;right:70px;top:1540px;font-size:42px;line-height:1.4;color:#d6d3ca">{cta}</div></div>')
def s_bilgi(title, lines, srcx, foto='t1.jpg'):
    cards = ''.join(f'<div class="card{" y" if i == len(lines)-1 else ""}">{l}</div>' for i, l in enumerate(lines))
    return (f'<div class="s st"><div style="position:absolute;left:0;right:0;top:0;height:1010px;background:url({F}{D}/{foto}) center 30%/cover"></div>'
            f'<div style="position:absolute;left:0;right:0;top:700px;height:330px;background:linear-gradient(rgba(14,15,18,0),#0e0f12)"></div><div class="rule"></div>'
            f'<div class="meta" style="z-index:3"><span>PARANIN DİLİ</span><span><b>KISA BİLGİ</b></span></div>'
            f'<div class="hd" style="position:absolute;left:76px;right:70px;top:1000px;font-size:86px;z-index:3">{title}</div>'
            f'<div style="position:absolute;left:76px;right:70px;top:1250px;z-index:3">{cards}</div>'
            f'<div style="position:absolute;left:76px;right:70px;bottom:90px;font-family:\'Saira Condensed\';font-weight:700;font-size:28px;letter-spacing:2px;color:#8d8a80;z-index:3">KAYNAK: {srcx}</div></div>')

DM = "Cevabını mesaj olarak yaz. En çok gelen cevap bir sonraki dosyanın konusu olur."
H = {
 'h1228a': s_promo('01', f"31 ARALIK'TAN<br>ÖNCE {mk('YAPMAN')}<br>{mk('GEREKEN 4 İŞ')}", 'd1_1.png', "Kaydet, Aralık bitmeden aç"),
 'h1228b': s_bilgi(f"ASGARİ ÜCRET<br>{mk('NET 36.521 TL')}", ["Brüt: 42.966 TL", "Aylık artış: 8.445,60 TL (yaklaşık %30)", "1 Ocak 2027'den itibaren geçerli"], "ÇSGB, 22 ARALIK 2026", 't7.jpg'),
 'h1229a': s_promo('02', f"KUR %20<br>ARTSA {mk('PARAN')}<br>{mk('NE OLUR?')}", 'd2_1.png', "6 durum, rakamıyla"),
 'h1229b': s_soru(f"BİRİKİMİN<br>{mk('HANGİ KUTUDA?')}", ["TL", "Döviz", "Altın", "Borç"], DM),
 'h1230a': s_rakam("MEVDUAT GÜVENCESİ", "1.600.000", 210, f"TL'ye kadar: bir bankadaki<br>mevduatın {mk('devlet güvencesinde')}<br>(2027 başından itibaren)", "TMSF 2026/880 · RG 18.12.2026"),
 'h1230b': s_bilgi(f"YIL BİTMEDEN<br>{mk('SON 2 GÜN')}", ["Harç ödeyeceğin işler", "Yurt dışı telefon kaydı (IMEI)", "Vadeli hesabının yenileme günü"], "PARA DOSYASI № 01", 't8.jpg'),
 'h1231a': s_promo('03', f"OCAK'TA<br>{mk('6 RAKAM')}<br>DEĞİŞİYOR", 'd3_1.png', "Kaydet, yarın lazım olacak"),
 'h1231b': s_rakam("2027'NİN İLK KRİTİK GÜNÜ", "4 OCAK", 300, f"TÜİK Aralık enflasyonunu<br>açıklıyor. {mk('Emekli ve memur')}<br>zammı o gün netleşiyor.", "TÜİK"),
 'h0101a': s_rakam("BUGÜNDEN İTİBAREN", "36.521", 330, f"TL net asgari ücret.<br>2026'da {mk('28.075,50 TL')}'ydi.", "ÇSGB, 22.12.2026"),
 'h0101b': s_soru(f"2027'DE PARANLA<br>{mk('HEDEFİN NE?')}", ["Biriktirmek", "Borç kapatmak", "Yatırım", "Henüz yok"], DM),
 'h0102a': s_promo('04', f"ALTIN,<br>GÜMÜŞÜN<br>{mk('86 KATI')}", 'd4_1.png', "Tarih ne yaptı? Profilde"),
 'h0102b': s_soru(f"ALTIN MI<br>{mk('GÜMÜŞ MÜ?')}", ["Altın", "Gümüş", "İkisi de", "Hiçbiri"], DM),
 'h0103a': s_bilgi(f"RASYO<br>{mk('NE DEMEK?')}", ["1 ons altın = 85,9 ons gümüş (24 Aralık)", "2000'den beri ortanca değer: 68,6", "Yüksek rasyo tek başına al sinyali değil"], "VADELİ KAPANIŞLAR, 2000–2026", 't1.jpg'),
 'h0103b': s_rakam("RASYO 85 ÜSTÜNDEYKEN", "%72", 380, f"günlerin %72'sinde gümüş<br>1 yılda altını geçti.<br>Ama 2019'da önce {mk('%24 düştü.')}", "2000–2025 VERİSİ · YATIRIM TAVSİYESİ DEĞİLDİR"),
 'h0104a': s_bilgi(f"BUGÜN<br>{mk('SAAT 10:00')}", ["TÜİK Aralık enflasyonunu açıklıyor", "SSK ve Bağ-Kur zammı netleşiyor (5 ay: %9,49)", "Memur zammı da bu rakama bağlı"], "TÜİK", 't8.jpg'),
 'h0104b': s_promo('05', f"MEVDUAT<br>FAİZİNİN {mk('HEPSİ')}<br>{mk('SENİN DEĞİL')}", 'd5_1.png', "Ne kadar kesiliyor? Profilde"),
 'h0105a': s_soru(f"VADELİ HESABIN<br>{mk('KAÇ GÜNLÜK?')}", ["32 gün", "3 ay", "6 ay", "1 yıl+"], DM),
 'h0105b': s_rakam("6 AYA KADAR VADEDE", "%17,5", 380, f"faizinden vergi kesiliyor.<br>1 yıldan uzun vadede<br>{mk('%10.')}", "CB KARARI (YAYIN GÜNÜ DOĞRULA)"),
 'h0106a': s_promo('06', f"KREDİ FAİZİ<br>{mk('%5 DEĞİL,')}<br>{mk('%61')}", 'd6_1.png', "Teklif almadan önce oku"),
 'h0106b': s_rakam("BANKANIN ARADAKİ PAYI", "17 PUAN", 300, f"Mevduata ortalama %43,3,<br>ihtiyaç kredisine<br>{mk('%60,6.')}", "TCMB PPK ÖZETİ · BRÜT FARK"),
 'h0107a': s_soru(f"NEREDE<br>{mk('OTURUYORSUN?')}", ["Kirada", "Ev kredim var", "Ev sahibiyim", "Ailemle"], DM),
 'h0107b': s_bilgi(f"KREDİ TEKLİFİNİ<br>{mk('NASIL OKURSUN?')}", ["Aylık oranı 12 ile çarp", "KKDF ve BSMV'yi sor", "Toplam geri ödemeye bak"], "PARA DOSYASI № 06", 't7.jpg'),
}

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        async def shoot(blocks, names):
            open(OUT+'/t.html','w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'>{links}<style>{CSS}</style></head><body>"+''.join(blocks)+'</body></html>')
            await pg.goto(F+OUT+'/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
            for e, nm in zip(await pg.query_selector_all('.s'), names): await e.screenshot(path=f'{OUT}/{nm}.png')
        for key, blocks in K.items(): await shoot(blocks, [f'{key}_{i+1}' for i in range(len(blocks))])
        await shoot(list(H.values()), list(H.keys()))
        await b.close()
asyncio.run(main())
