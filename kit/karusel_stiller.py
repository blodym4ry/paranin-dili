# 6 farklı karusel stili + hikayeler (28 Ara 2026 – 7 Oca 2027). Yüz fotoğrafı YOK (Ata görsel seçene kadar).
import asyncio, os, csv, statistics
from playwright.async_api import async_playwright
KIT = '/home/claude/paranin-dili/kit'
OUT = '/home/claude/pd_work/ocak/out2'; os.makedirs(OUT, exist_ok=True)
FONTS = open(KIT + '/fonts.css').read().replace('url(fonts/', f'url(file://{KIT}/fonts/')
H = '@atamertuysaler'
BASE = FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
.s{position:relative;overflow:hidden;width:1080px;height:1350px}.st{height:1920px}
.abs{position:absolute}"""

def nums(i, n, col): return f'<div class="abs" style="right:84px;bottom:56px;font:500 28px \'IBM Plex Mono\';color:{col}">{i}/{n}</div>'
def handle(col): return f'<div class="abs" style="left:84px;bottom:56px;font:500 28px \'IBM Plex Mono\';color:{col}">{H}</div>'

# =============== S1 · KAYDET LİSTESİ (krem kâğıt, mavi vurgu, Playfair) — № 01
S1 = """.p1{background:#F4F0E6;color:#0E0F12;font-family:'Inter Tight'}
.p1 .t{font:900 118px/1.02 'Playfair Display';letter-spacing:-1px}.p1 .t i{font-style:italic;font-weight:700;color:#1589EE}
.p1 .h{font:900 76px/1.06 'Playfair Display'}.p1 .h i{font-style:italic;font-weight:700;color:#1589EE}
.p1 .b{font:500 40px/1.42 'Inter Tight';color:#33343a}
.p1 .tag{font:800 26px 'Inter Tight';letter-spacing:4px;color:#1589EE}
.p1 .row{display:flex;gap:28px;align-items:flex-start;margin-bottom:34px}
.p1 .box{flex:0 0 64px;height:64px;border:5px solid #0E0F12;border-radius:12px;position:relative}
.p1 .box.on:after{content:'';position:absolute;left:14px;top:-6px;width:22px;height:44px;border:solid #1589EE;border-width:0 9px 9px 0;transform:rotate(40deg)}
.p1 .li{font:700 44px/1.25 'Inter Tight'}.p1 .li small{display:block;font:500 32px/1.35 'Inter Tight';color:#5a5b60;margin-top:6px}
.p1 .pair{display:flex;gap:20px;margin-top:40px}.p1 .pair div{flex:1;border-radius:20px;padding:26px 28px;font:600 34px/1.3 'Inter Tight'}
.p1 .pair .x{background:#e7e1d3}.p1 .pair .o{background:#1589EE;color:#fff}.p1 .pair small{display:block;font:800 24px 'Inter Tight';letter-spacing:3px;margin-bottom:10px;opacity:.75}
.p1 .circ{width:150px;height:150px;border-radius:50%;background:#0E0F12;color:#F4F0E6;font:900 84px/150px 'Playfair Display';text-align:center}"""
def p1(inner, i, n): return f'<div class="s p1">{inner}{handle("#8a877d")}{nums(i, n, "#8a877d")}</div>'
def p1_item(k, h, b, x, o, src, i, n):
    return p1(f'<div class="abs tag" style="left:84px;top:84px">YIL SONU LİSTESİ</div><div class="abs" style="right:84px;top:76px;font:500 26px \'IBM Plex Mono\';color:#8a877d">KAYNAK: {src}</div>'
              f'<div class="abs circ" style="left:84px;top:190px">{k}</div><div class="abs h" style="left:84px;right:84px;top:400px">{h}</div>'
              f'<div class="abs" style="left:84px;right:84px;top:640px"><div class="b">{b}</div><div class="pair"><div class="x"><small>KAÇIRIRSAN</small>{x}</div><div class="o"><small>ŞİMDİ YAPARSAN</small>{o}</div></div></div>', i, n)
N = 8
D1 = [
 p1('<div class="abs tag" style="left:84px;top:84px">PARA DOSYASI № 01</div>'
    '<div class="abs t" style="left:84px;right:84px;top:200px">Yıl bitmeden<br><i>4 para işi</i></div>'
    '<div class="abs" style="left:84px;right:84px;top:560px">'
    + ''.join(f'<div class="row"><div class="box"></div><div class="li">{x}</div></div>' for x in ["Harç ödeyeceğin işler", "Yurt dışı telefon kaydı", "Vadeli hesabın yenileme günü", "Kart ve kredi borcun"]) +
    '</div><div class="abs" style="left:84px;bottom:130px;font:700 34px \'Inter Tight\';color:#1589EE">Kaydır, 31 Aralık\'tan önce bitir →</div>', 1, N),
 p1('<div class="abs tag" style="left:84px;top:84px">NEDEN ŞİMDİ?</div><div class="abs t" style="left:84px;right:84px;top:230px;font-size:104px">1 Ocak\'ta<br>rakamlar <i>değişiyor.</i></div>'
    '<div class="abs b" style="left:84px;right:84px;top:640px">Harçlar yeni yılın oranıyla güncelleniyor, bazı vergi oranlarının süresi 31 Aralık\'ta doluyor. Bugün yapılan iş, bugünkü fiyattan.</div>', 2, N),
 p1_item('1', "Harç ödeyeceğin işi <i>Aralık'ta</i> bitir", "Pasaport, ehliyet gibi harçlar 1 Ocak'ta artıyor. Kanundaki oran %27,83; bazılarında daha düşük oran belirlenebilir.", "Ocak'ta %27,83'e kadar pahalı", "Bugünkü tutarı ödersin", "VUK TEBLİĞ 599", 3, N),
 p1_item('2', "Telefon kaydını <i>Ocak'a</i> bırakma", "Yurt dışından getirdiğin telefonun IMEI kayıt harcı da yeni yılda güncelleniyor.", "Harç binlerce lira artar", "31 Aralık'a kadar eski tutar", "HARÇLAR KANUNU", 4, N),
 p1_item('3', "Vadeli hesabının <i>yenileme gününe</i> bak", "Mevduat vergisi (stopaj) oranlarının süresi 31 Aralık'ta doluyor. Vadesi yenilenen hesaba o günkü karar uygulanır.", "Yeni oranı sonradan öğrenirsin", "Bugün: 6 aya kadar %17,5", "CB KARARI 11444", 5, N),
 p1_item('4', "Kart borcun büyüdüyse <i>yapılandırmaya</i> bak", "Borç 48 aya kadar bölünebiliyor, aylık faiz en fazla %2,94. Başvurmazsan uygulanmıyor.", "Kart faizi işlemeye devam eder", "Son başvuru 17 Mart 2027", "BDDK 11619", 6, N),
 p1('<div class="abs tag" style="left:84px;top:84px">EKRAN GÖRÜNTÜSÜ AL</div><div class="abs h" style="left:84px;right:84px;top:190px">31 Aralık\'a kadar <i>4 iş</i></div>'
    '<div class="abs" style="left:84px;right:84px;top:420px">'
    + ''.join(f'<div class="row"><div class="box on"></div><div class="li">{a}<small>{b}</small></div></div>' for a, b in [("Harçlı işlerini bitir", "Pasaport, ehliyet: Ocak'ta %27,83'e kadar zam"), ("Telefon kaydını yaptır", "IMEI harcı yeni yılda güncelleniyor"), ("Vade gününe bak", "Stopaj oranlarının süresi 31 Aralık'ta doluyor"), ("Kart borcuna bak", "Yapılandırma son başvuru 17 Mart 2027")]) +
    '</div>', 7, N),
 p1('<div class="abs t" style="left:84px;right:84px;top:260px;font-size:110px">Hangisini<br><i>Ocak\'a</i><br>bıraktın?</div>'
    '<div class="abs b" style="left:84px;right:84px;top:760px">Yorumlara numarasını yaz. Her hafta yeni bir Para Dosyası: seni ilgilendiren karar, rakamıyla.</div>'
    '<div class="abs" style="left:84px;bottom:140px;background:#0E0F12;color:#F4F0E6;font:800 36px \'Inter Tight\';padding:24px 36px;border-radius:999px">Kaydet · Takip et</div>', 8, N),
]

# =============== S2 · KUR PANELİ (koyu lacivert, mono, yeşil/kırmızı çubuk) — № 02
S2 = """.p2{background:#0b1220;color:#e8edf5;font-family:'Space Grotesk'}
.p2 .lab{font:700 26px 'IBM Plex Mono';letter-spacing:3px;color:#5b8cff}
.p2 .t{font:700 112px/1.0 'Space Grotesk';letter-spacing:-3px}.p2 .h{font:700 74px/1.05 'Space Grotesk';letter-spacing:-2px}
.p2 .b{font:500 38px/1.42 'Space Grotesk';color:#aab6c8}
.p2 .g{color:#2ee6a6}.p2 .r{color:#ff5d5d}
.p2 .bar{height:96px;border-radius:14px;display:flex;align-items:center;padding:0 26px;font:700 38px 'IBM Plex Mono';color:#0b1220;margin:14px 0 6px}
.p2 .bl{font:500 28px 'IBM Plex Mono';color:#7f8ca3}
.p2 .tk{display:flex;justify-content:space-between;border-bottom:2px solid #1d2a44;padding:26px 0;font:500 36px 'Space Grotesk'}.p2 .tk b{font:700 38px 'IBM Plex Mono'}"""
def p2(inner, i, n): return f'<div class="s p2"><div class="abs" style="inset:0;background-image:linear-gradient(#13203a 2px,transparent 2px),linear-gradient(90deg,#13203a 2px,transparent 2px);background-size:90px 90px;opacity:.5"></div>{inner}{handle("#5d6a82")}{nums(i, n, "#5d6a82")}</div>'
def p2_case(k, h, b, l1, w1, v1, c1, l2, w2, v2, c2, src, i, n):
    return p2(f'<div class="abs lab" style="left:84px;top:84px">DURUM {k}/6</div><div class="abs bl" style="right:84px;top:84px">{src}</div>'
              f'<div class="abs h" style="left:84px;right:84px;top:200px">{h}</div><div class="abs b" style="left:84px;right:84px;top:450px">{b}</div>'
              f'<div class="abs" style="left:84px;right:84px;top:720px"><div class="bl">{l1}</div><div class="bar" style="width:{w1}%;background:{c1}">{v1}</div>'
              f'<div class="bl" style="margin-top:40px">{l2}</div><div class="bar" style="width:{w2}%;background:{c2}">{v2}</div></div>', i, n)
N = 9
D2 = [
 p2('<div class="abs lab" style="left:84px;top:84px">PARA DOSYASI № 02</div>'
    '<div class="abs" style="left:84px;top:200px;font:700 34px \'IBM Plex Mono\';color:#7f8ca3">USD/TRY</div>'
    '<div class="abs" style="left:84px;top:250px;font:700 150px/1 \'IBM Plex Mono\'">51,60 <span class="r">→</span></div>'
    '<div class="abs r" style="left:84px;top:410px;font:700 150px/1 \'IBM Plex Mono\'">61,92</div>'
    '<div class="abs t" style="left:84px;right:84px;top:640px;font-size:100px">Kur bir gecede %20 artsa paran ne olur?</div>'
    '<div class="abs b" style="left:84px;right:84px;top:1020px">6 durum, rakamıyla. Kendi kutunu bul →</div>', 1, N),
 p2('<div class="abs lab" style="left:84px;top:84px">ÖNCE ŞUNU BİL</div><div class="abs h" style="left:84px;right:84px;top:220px">Aynı gece herkes aynı şeyi yaşamaz.</div>'
    '<div class="abs b" style="left:84px;right:84px;top:520px">Kimin kazanıp kimin kaybettiğini paranın hangi kutuda durduğu belirler. Bu bir tahmin değil, mekanizma.</div>', 2, N),
 p2_case(1, "TL birikimin faizdeyse", "Rakam aynı kalır, dolar karşılığı erir.", "BUGÜN · 1.000.000 TL", 100, "≈ 19.400 $", "#2ee6a6", "KUR +%20 · AYNI 1.000.000 TL", 83, "≈ 16.150 $", "#ff5d5d", "DOLAR 51,6 · 24 ARA", 3, N),
 p2_case(2, "Faiz bu kaybı kapatır mı?", "Politika faizi yıllık %36, ayda yaklaşık %3.", "BİR GECEDE KAYIP (DOLAR BAZINDA)", 85, "−%17", "#ff5d5d", "BİR AYLIK FAİZ", 15, "+%3", "#2ee6a6", "TCMB PPK ARALIK", 4, N),
 p2_case(3, "TL borcun varsa", "Borç rakamı sabit kalır. Gelirin kurla artarsa yük hafifler.", "BUGÜN", 100, "100.000 TL", "#5b8cff", "KUR +%20 SONRASI", 100, "100.000 TL", "#5b8cff", "MEKANİZMA", 5, N),
 p2_case(4, "Dövize bağlı borç ya da ödeme", "Döviz kredisi, dolar bazlı kira ya da taksit: TL karşılığı aynı gün artar.", "BUGÜN · 1.000 $", 83, "51.600 TL", "#2ee6a6", "KUR +%20 · 1.000 $", 100, "61.920 TL", "#ff5d5d", "MEKANİZMA", 6, N),
 p2_case(5, "Maaşın", "Bordrodaki rakam değişmez; ithal ürün, akaryakıt ve elektronik hızla pahalanır.", "MAAŞIN TL RAKAMI", 70, "aynı", "#5b8cff", "İTHAL ÜRÜN ETİKETİ", 100, "yukarı", "#ff5d5d", "MEKANİZMA", 7, N),
 p2('<div class="abs lab" style="left:84px;top:84px">ÖZET · EKRAN GÖRÜNTÜSÜ AL</div><div class="abs h" style="left:84px;right:84px;top:180px">Kur %20 artarsa</div>'
    '<div class="abs" style="left:84px;right:84px;top:340px">'
    + ''.join(f'<div class="tk"><span>{a}</span><b class="{c}">{v}</b></div>' for a, v, c in [("TL birikim (dolar karşılığı)", "−%17", "r"), ("TL borç (gerçek yük)", "hafifler", "g"), ("Dövize bağlı ödeme", "+%20", "r"), ("Maaş (alım gücü)", "düşer", "r"), ("Döviz ve altın (TL karşılığı)", "+%20", "g"), ("Kur koruması (KKM)", "yok", "r")]) +
    '</div><div class="abs bl" style="left:84px;right:84px;top:1130px">KKM bakiyesi Ağustos 2026\'da sıfırlandı (BDDK).</div>', 8, N),
 p2('<div class="abs t" style="left:84px;right:84px;top:250px;font-size:104px">Senin paran hangi kutuda?</div>'
    '<div class="abs b" style="left:84px;right:84px;top:620px">Yorumlara yaz: TL, döviz, altın ya da borç. Yatırım tavsiyesi değildir.</div>'
    '<div class="abs" style="left:84px;bottom:140px;background:#2ee6a6;color:#0b1220;font:700 36px \'Space Grotesk\';padding:24px 36px;border-radius:14px">Kaydet · Takip et</div>', 9, N),
]

# =============== S3 · GAZETE (gazete kâğıdı, DM Serif, kırmızı) — № 03
S3 = """.p3{background:#efe9dc;color:#141414;font-family:'Inter Tight'}
.p3 .mast{position:absolute;left:70px;right:70px;top:60px;border-bottom:6px double #141414;padding-bottom:16px;display:flex;justify-content:space-between;align-items:flex-end}
.p3 .mast b{font:400 54px 'DM Serif Display'}.p3 .mast span{font:500 24px 'IBM Plex Mono';letter-spacing:2px}
.p3 .t{font:400 128px/0.98 'DM Serif Display';letter-spacing:-1px}.p3 .h{font:400 84px/1.02 'DM Serif Display'}
.p3 .b{font:500 38px/1.45 'Inter Tight';color:#2b2b2b;column-gap:50px}
.p3 .kick{font:800 26px 'Inter Tight';letter-spacing:4px;color:#c8102e}
.p3 .num{font:400 230px/0.9 'DM Serif Display';color:#c8102e}
.p3 .vs{display:flex;border-top:3px solid #141414;border-bottom:3px solid #141414;margin-top:36px}.p3 .vs div{flex:1;padding:24px 0;font:400 56px 'DM Serif Display'}.p3 .vs div+div{border-left:2px solid #141414;padding-left:30px}
.p3 .vs small{display:block;font:800 22px 'Inter Tight';letter-spacing:3px;color:#666;margin-bottom:8px}
.p3 .tb{width:100%;border-collapse:collapse}.p3 .tb td{border-bottom:2px solid #141414;padding:22px 0;font:500 34px 'Inter Tight'}.p3 .tb td.n{text-align:right;font:400 46px 'DM Serif Display'}"""
def mast(ed): return f'<div class="mast"><b>Paranın Dili</b><span>{ed}</span></div>'
def p3(inner, i, n, ed='31 ARALIK 2026 · SAYI 03'): return f'<div class="s p3">{mast(ed)}{inner}{handle("#77736a")}{nums(i, n, "#77736a")}</div>'
def p3_item(k, kick, h, b, l1, v1, l2, v2, src, i, n):
    return p3(f'<div class="abs kick" style="left:70px;top:190px">{kick} · KAYNAK: {src}</div><div class="abs num" style="right:70px;top:170px">{k}</div>'
              f'<div class="abs h" style="left:70px;right:300px;top:260px">{h}</div><div class="abs b" style="left:70px;right:70px;top:620px">{b}</div>'
              f'<div class="abs" style="left:70px;right:70px;top:850px"><div class="vs"><div><small>{l1}</small>{v1}</div><div><small>{l2}</small>{v2}</div></div></div>', i, n)
N = 9
D3 = [
 p3('<div class="abs kick" style="left:70px;top:200px">YENİ YIL ÖZEL</div><div class="abs t" style="left:70px;right:70px;top:260px">Ocak\'ta altı rakam değişiyor</div>'
    '<div class="abs" style="left:70px;right:70px;top:690px;border-top:3px solid #141414;padding-top:30px;display:grid;grid-template-columns:1fr 1fr;gap:18px 50px;font:600 38px \'Inter Tight\'">'
    + ''.join(f'<div><span style="color:#c8102e;font-family:\'DM Serif Display\'">{j+1}.</span> {x}</div>' for j, x in enumerate(["Asgari ücret", "Trafik cezaları", "MTV ve harçlar", "Mevduat güvencesi", "Emekli zammı", "Memur zammı"])) +
    '</div><div class="abs" style="left:70px;bottom:130px;font:700 34px \'Inter Tight\'">Tarihi ve kaynağıyla →</div>', 1, N),
 p3_item('1', 'ÇALIŞMA HAYATI', "Asgari ücret net 36.521 lira", "1 Ocak'tan itibaren geçerli. Aylık artış 8.445,60 TL, yaklaşık %30.", "2026", "28.075,50 TL", "2027", "36.521,10 TL", "ÇSGB 22 ARA", 2, N),
 p3_item('2', 'TRAFİK', "Trafik cezaları %27,83 artıyor", "Yeniden değerleme oranı trafik cezalarına doğrudan uygulanıyor; bu kalemde indirim yetkisi yok.", "1.000 TL'LİK CEZA", "2026", "2027'DE", "≈ 1.278 TL", "VUK TEBLİĞ 599", 3, N),
 p3_item('3', 'VERGİ', "MTV ve harçlarda karar bekleniyor", "Kanundaki oran %27,83. Cumhurbaşkanı kararıyla %21'e sınırlanması bekleniyor; 2026'da %18,95 uygulanmıştı.", "KANUNDAKİ ORAN", "%27,83", "BEKLENEN", "%21 (kesin değil)", "GİB", 4, N),
 p3_item('4', 'BANKA', "Mevduat güvencesi 1,6 milyon", "Bir bankadaki mevduatının devlet güvencesindeki kısmı 2027 başından itibaren artıyor.", "ŞU AN", "1.200.000 TL", "2027 BAŞINDAN", "1.600.000 TL", "TMSF 2026/880", 5, N),
 p3_item('5', 'EMEKLİ', "SSK ve Bağ-Kur zammı 4 Ocak'ta", "Ocak zammı 6 aylık enflasyon kadar. 5 ayın toplamı belli, son ay 4 Ocak'ta açıklanacak.", "5 AYLIK", "%9,49", "KESİN ORAN", "4 Ocak", "TÜİK", 6, N),
 p3_item('6', 'KAMU', "Memur zammı da aynı gün", "Ocak'ta toplu sözleşme %5 ve enflasyon farkı birlikte uygulanıyor.", "5 AYLIK TOPLAM", "%7,45", "KESİN ORAN", "4 Ocak", "TÜİK / KAMU HAKEM", 7, N),
 p3('<div class="abs kick" style="left:70px;top:200px">ÖZET · KESİP SAKLA</div><div class="abs h" style="left:70px;right:70px;top:250px">2027\'nin ilk rakamları</div>'
    '<div class="abs" style="left:70px;right:70px;top:420px"><table class="tb">'
    + ''.join(f'<tr><td>{a}</td><td class="n">{b}</td></tr>' for a, b in [("Net asgari ücret", "36.521 TL"), ("Trafik cezası artışı", "%27,83"), ("MTV artışı (beklenen)", "%21"), ("Mevduat güvencesi", "1,6 milyon TL"), ("Emekli zammı (5 ay)", "%9,49 + Aralık"), ("Kesin oranlar", "4 Ocak")]) +
    '</table></div>', 8, N),
 p3('<div class="abs t" style="left:70px;right:70px;top:260px;font-size:120px">Hangisi seni en çok etkiliyor?</div>'
    '<div class="abs b" style="left:70px;right:70px;top:720px">Numarasını yorumlara yaz. 4 Ocak\'ta kesin rakamlar gelince bir sonraki sayıda hesaplıyoruz.</div>'
    '<div class="abs" style="left:70px;bottom:140px;background:#c8102e;color:#fff;font:800 36px \'Inter Tight\';padding:22px 34px">Kaydet · Takip et</div>', 9, N),
]

# =============== S4 · GRAFİK (beyaz, altın/gümüş, gerçek veri grafiği) — № 04
rows = list(csv.reader(open('/home/claude/paranin-dili/videos/2027-01-rasyo-gumus/gunluk_gc_si.csv')))
monthly = {}
for d, g, s in rows:
    try: monthly[d[:7]] = float(g) / float(s)
    except: pass
ks = sorted(monthly); vals = [monthly[k] for k in ks]
med = statistics.median([float(g)/float(s) for d, g, s in rows if d >= '2000'])
def chart(w=912, h=520, lo=30, hi=130):
    pts = ' '.join(f'{i*w/(len(vals)-1):.1f},{h-(v-lo)/(hi-lo)*h:.1f}' for i, v in enumerate(vals))
    y = lambda v: h-(v-lo)/(hi-lo)*h
    yrs = ''.join(f'<text x="{ks.index(f"{yy}-01")*w/(len(vals)-1):.0f}" y="{h+40}" font-size="24" fill="#888" font-family="IBM Plex Mono">{yy}</text>' for yy in (2005, 2010, 2015, 2020, 2025) if f'{yy}-01' in ks)
    return (f'<svg width="{w}" height="{h+50}" viewBox="0 0 {w} {h+50}" style="overflow:visible">'
            f'<rect x="0" y="{y(130)}" width="{w}" height="{y(85)-y(130)}" fill="#c9a227" opacity=".10"/>'
            f'<line x1="0" x2="{w}" y1="{y(med)}" y2="{y(med)}" stroke="#8a96a3" stroke-width="3" stroke-dasharray="10 10"/>'
            f'<text x="8" y="{y(med)-14}" font-size="26" fill="#6b7682" font-family="IBM Plex Mono">ortanca {med:.1f}</text>'
            f'<text x="8" y="{y(85)-14}" font-size="26" fill="#a8861c" font-family="IBM Plex Mono">85 üstü</text>'
            f'<polyline points="{pts}" fill="none" stroke="#111" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="{w}" cy="{y(vals[-1])}" r="14" fill="#c9a227" stroke="#fff" stroke-width="5"/>{yrs}</svg>')
S4 = """.p4{background:#fafaf7;color:#111;font-family:'Inter Tight'}
.p4 .lab{font:700 26px 'IBM Plex Mono';letter-spacing:3px;color:#a8861c}
.p4 .t{font:900 116px/0.98 'Inter Tight';letter-spacing:-4px}.p4 .h{font:900 76px/1.02 'Inter Tight';letter-spacing:-2px}
.p4 .b{font:500 38px/1.42 'Inter Tight';color:#444}
.p4 .au{color:#c9a227}.p4 .ag{color:#8a96a3}
.p4 .kp{display:flex;gap:20px}.p4 .kp div{flex:1;border:3px solid #111;border-radius:22px;padding:24px 28px;font:900 64px 'Inter Tight';letter-spacing:-2px}
.p4 .kp small{display:block;font:700 22px 'IBM Plex Mono';letter-spacing:2px;color:#777;margin-bottom:8px}"""
def p4(inner, i, n): return f'<div class="s p4">{inner}{handle("#9a9a92")}{nums(i, n, "#9a9a92")}</div>'
def p4_item(lab, h, b, l1, v1, l2, v2, i, n, extra=''):
    return p4(f'<div class="abs lab" style="left:84px;top:84px">{lab}</div><div class="abs h" style="left:84px;right:84px;top:170px">{h}</div>'
              f'<div class="abs b" style="left:84px;right:84px;top:410px">{b}</div>{extra}'
              f'<div class="abs kp" style="left:84px;right:84px;top:1000px"><div><small>{l1}</small>{v1}</div><div><small>{l2}</small>{v2}</div></div>', i, n)
N = 8
D4 = [
 p4('<div class="abs lab" style="left:84px;top:84px">PARA DOSYASI № 04</div>'
    '<div class="abs t" style="left:84px;right:84px;top:170px">1 ons <span class="au">altın</span> =<br>86 ons <span class="ag">gümüş</span></div>'
    f'<div class="abs" style="left:84px;top:560px">{chart()}</div>'
    '<div class="abs b" style="left:84px;right:84px;top:1150px">Son 26 yılda nadir görülen seviye. Tarih ne yaptı? →</div>', 1, N),
 p4('<div class="abs lab" style="left:84px;top:84px">NEDEN ÖNEMLİ?</div><div class="abs h" style="left:84px;right:84px;top:200px">Bu oran, iki metalden hangisinin pahalı kaldığını gösterir.</div>'
    '<div class="abs b" style="left:84px;right:84px;top:560px">Rasyo yükseldikçe gümüş altına göre ucuzlar. Ama ucuz olan, ucuz kalmaya devam edebilir.</div>', 2, N),
 p4_item("RASYO NE DEMEK?", "Altının fiyatı ÷ gümüşün fiyatı", "24 Aralık vadeli kapanışlarına göre:", "ALTIN (ONS)", '<span class="au">3.660 $</span>', "GÜMÜŞ (ONS)", '<span class="ag">42,62 $</span>', 3, N,
         '<div class="abs" style="left:84px;top:560px;font:900 260px/1 \'Inter Tight\';letter-spacing:-10px">85,9</div>'),
 p4_item("TARİHİN NERESİNDE?", "Günlerin %89'unda daha düşüktü", "2000'den bu yana 6.604 günlük kapanış verisi:", "2000–2026 ORTANCA", f"{med:.1f}".replace('.', ','), "BUGÜN", '<span class="au">85,9</span>', 4, N,
         f'<div class="abs" style="left:84px;top:540px">{chart(912, 380)}</div>'),
 p4_item("85'İ GEÇİNCE NE OLDU?", "Günlerin %72'sinde gümüş öne geçti", "2000–2025'te rasyo 85 üstündeyken, sonraki 12 ayda ortanca getiri (dolar bazında):", "ORTANCA ALTIN", '<span class="au">+%27</span>', "ORTANCA GÜMÜŞ", '<span class="ag">+%42</span>', 5, N),
 p4_item("AMA YOL DÜZ DEĞİL", "2019'da 85, 2020'de 126", "Mart 2019'da 85'i geçen rasyo bir yılda 126'ya çıktı. Gümüş önce %24 düştü, sonra yükseldi. 16 Kasım'da 82'yi geçtiğinden beri gümüş %8,9 düştü.", "MART 2019", "85", "MART 2020", "~126", 6, N),
 p4('<div class="abs lab" style="left:84px;top:84px">SENARYO · TAHMİN DEĞİL</div><div class="abs h" style="left:84px;right:84px;top:170px">Altın 3.660 $\'da kalırsa gümüş kaç olur?</div>'
    '<div class="abs" style="left:84px;right:84px;top:470px">'
    + ''.join(f'<div style="display:flex;justify-content:space-between;border-bottom:3px solid #111;padding:26px 0;font:700 46px \'Inter Tight\'"><span>Rasyo {a}</span><span class="{c}">{b}</span></div>' for a, b, c in [("105 (2024 zirvesi)", "34,9 $", "ag"), ("100", "36,6 $", "ag"), ("90", "40,7 $", "ag"), ("75", "48,8 $", "au"), ("68,6 (ortanca)", "53,4 $", "au")]) +
    '</div><div class="abs b" style="left:84px;right:84px;top:1130px;font-size:32px">Hesap: 3.660 ÷ rasyo. Ekran görüntüsü al.</div>', 7, N),
 p4('<div class="abs t" style="left:84px;right:84px;top:260px;font-size:110px">Sen hangisini tutuyorsun?</div>'
    '<div class="abs b" style="left:84px;right:84px;top:640px">Altın, gümüş ya da hiçbiri: yorumlara yaz. Geçmiş getiri geleceği göstermez. Yatırım tavsiyesi değildir.</div>'
    '<div class="abs" style="left:84px;bottom:140px;background:#111;color:#fafaf7;font:800 36px \'Inter Tight\';padding:24px 36px;border-radius:999px">Kaydet · Takip et</div>', 8, N),
]

# =============== S5 · FİŞ (makbuz, mono) — № 05
S5 = """.p5{background:#2a2622;color:#111;font-family:'IBM Plex Mono'}
.p5 .rc{position:absolute;left:100px;right:100px;background:#fffdf6;padding:70px 64px;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.p5 .rc:after{content:'';position:absolute;left:0;right:0;bottom:-24px;height:24px;background:linear-gradient(-45deg,transparent 12px,#fffdf6 0) 0 0/24px 24px repeat-x,linear-gradient(45deg,transparent 12px,#fffdf6 0) 0 0/24px 24px repeat-x}
.p5 .ln{display:flex;justify-content:space-between;font:500 42px/1.7 'IBM Plex Mono'}.p5 .ln b{font-weight:700}
.p5 .dash{border-top:5px dashed #111;margin:30px 0}
.p5 .T{font:700 80px/1.08 'IBM Plex Mono';letter-spacing:-2px;text-transform:uppercase}
.p5 .sm{font:500 36px/1.5 'IBM Plex Mono';color:#444}.p5 .red{color:#d62828}
.p5 .out{color:#f3e9d8}"""
def p5(inner, i, n): return f'<div class="s p5">{inner}{handle("#a99f92")}{nums(i, n, "#a99f92")}</div>'
def rc(top, body): return f'<div class="rc" style="top:{top}px">{body}</div>'
N = 7
D5 = [
 p5('<div class="abs out" style="left:84px;top:84px;font:700 26px \'IBM Plex Mono\';letter-spacing:3px;color:#f2c14e">PARA DOSYASI № 05</div>'
    + rc(180, '<div class="sm" style="text-align:center">*** FAİZ DEKONTU ***</div><div class="dash"></div><div class="T">Mevduat faizinin hepsi senin değil</div><div class="dash"></div>'
              '<div class="ln"><span>BRÜT FAİZ</span><b>3.770,00</b></div><div class="ln red"><span>STOPAJ %17,5</span><b>−659,75</b></div><div class="dash"></div><div class="ln" style="font-size:44px"><span>NET</span><b>3.110,25</b></div>'
              '<div class="sm" style="margin-top:20px">100.000 TL · 32 GÜN · YILLIK BRÜT %43</div>')
    , 1, N),
 p5(rc(220, '<div class="T">Banka faizi yatırmadan önce vergi keser.</div><div class="dash"></div><div class="sm">Buna stopaj deniyor. Hesabına geçen tutar nettir. Banka ilanındaki oran ise brüttür.</div><div class="dash"></div>'
              '<div class="ln"><span>İLANDAKİ ORAN</span><b>BRÜT</b></div><div class="ln"><span>HESABINA GEÇEN</span><b>NET</b></div>'), 2, N),
 p5(rc(200, '<div class="T">Vade uzadıkça kesinti azalıyor</div><div class="dash"></div>'
              '<div class="ln"><span>6 AYA KADAR</span><b class="red">%17,5</b></div><div class="ln"><span>1 YILA KADAR</span><b>%15</b></div><div class="ln"><span>1 YILDAN UZUN</span><b>%10</b></div>'
              '<div class="dash"></div><div class="sm">TL mevduat · CB Kararı · bu oranların süresi 31.12.2026</div>'), 3, N),
 p5(rc(200, '<div class="T">Aynı para, farklı vade</div><div class="dash"></div><div class="sm">Brüt faiz 10.000 TL olsa eline geçen:</div><div class="dash"></div>'
              '<div class="ln"><span>6 AYA KADAR</span><b>8.250</b></div><div class="ln"><span>1 YILA KADAR</span><b>8.500</b></div><div class="ln"><span>1 YILDAN UZUN</span><b>9.000</b></div>'
              '<div class="dash"></div><div class="sm">Net tutar. Faiz oranı vadeye göre de değişir.</div>'), 4, N),
 p5(rc(220, '<div class="T">Oran değişirse ne olur?</div><div class="dash"></div><div class="sm">Açık hesabın vadesi dolana kadar eski oran geçerli. Yeni oran vade yenilenince başlar.</div><div class="dash"></div>'
              '<div class="ln"><span>AÇIK HESAP</span><b>ESKİ ORAN</b></div><div class="ln"><span>VADE YENİLENİNCE</span><b>YENİ ORAN</b></div>'), 5, N),
 p5(rc(160, '<div class="sm" style="text-align:center">*** ÖZET · SAKLA ***</div><div class="dash"></div>'
              '<div class="ln"><span>KESİNTİ (6 AYA KADAR)</span><b>%17,5</b></div><div class="ln"><span>KESİNTİ (1 YILA KADAR)</span><b>%15</b></div><div class="ln"><span>KESİNTİ (1 YIL+)</span><b>%10</b></div>'
              '<div class="dash"></div><div class="ln"><span>%43 BRÜT, 32 GÜN</span><b>%35,5 NET</b></div><div class="dash"></div><div class="sm">Net oran = brüt × (1 − stopaj)</div>'), 6, N),
 p5(rc(260, '<div class="T">Vadeli hesabın kaç günlük?</div><div class="dash"></div><div class="sm">Yorumlara yaz: 32 gün, 3 ay, 6 ay ya da 1 yıl. Yatırım tavsiyesi değildir.</div><div class="dash"></div><div class="ln"><span>KAYDET</span><b>TAKİP ET</b></div>'), 7, N),
]

# =============== S6 · İLAN vs GERÇEK (Anton, kırmızı/sarı bloklar) — № 06
S6 = """.p6{background:#111;color:#fff;font-family:'Inter Tight'}
.p6 .top{position:absolute;left:0;right:0;top:0;height:675px;background:#f2f2f2;color:#111;padding:84px}
.p6 .bot{position:absolute;left:0;right:0;top:675px;height:675px;background:#ffd400;color:#111;padding:70px 84px}
.p6 .tg{font:800 28px 'Inter Tight';letter-spacing:5px}
.p6 .A{font:400 190px/1 'Anton';text-transform:uppercase}.p6 .T{font:400 112px/1.02 'Anton';text-transform:uppercase}
.p6 .b{font:600 38px/1.4 'Inter Tight'}"""
def p6(inner, i, n): return f'<div class="s p6">{inner}{handle("#555")}{nums(i, n, "#555")}</div>'
def p6_split(tg1, a1, s1, tg2, a2, s2, i, n):
    return p6(f'<div class="top"><div class="tg">{tg1}</div><div class="A" style="margin-top:40px">{a1}</div><div class="b" style="margin-top:20px">{s1}</div></div>'
              f'<div class="bot"><div class="tg">{tg2}</div><div class="A" style="margin-top:40px">{a2}</div><div class="b" style="margin-top:20px">{s2}</div></div>', i, n)
N = 7
D6 = [
 p6_split("PARA DOSYASI № 06 · İLANDA", "%5", "Aylık kredi faizi. Küçük görünüyor.", "GERÇEKTE", "%61", "Yıllık karşılığı. Kaydır, nedenini göster →", 1, N),
 p6('<div class="abs tg" style="left:84px;top:84px;color:#ffd400">BANKANIN DİLİ</div><div class="abs T" style="left:84px;right:84px;top:200px">Krediyi aylık, mevduatı yıllık söyler.</div>'
    '<div class="abs b" style="left:84px;right:84px;top:700px;color:#ccc">Bu yüzden kredideki %5 küçük, mevduattaki %43 büyük görünür. İkisini aynı birime çevirelim.</div>', 2, N),
 p6_split("İLANDAKİ (AYLIK)", "%5,05", "İhtiyaç kredisi ortalaması ÷ 12", "× 12 = YILLIK", "%60,6", "TCMB, 4 Aralık haftası ortalaması", 3, N),
 p6_split("BANKA SANA VERİYOR", "%43,3", "TL mevduat ortalaması (yıllık)", "BANKA SENDEN ALIYOR", "%60,6", "İhtiyaç kredisi ortalaması. Fark 17 puan, brüt.", 4, N),
 p6('<div class="abs tg" style="left:84px;top:84px;color:#ffd400">KREDİ TÜRÜNE GÖRE · YILLIK · TCMB, 4 ARALIK HAFTASI</div>'
    '<div class="abs" style="left:84px;right:84px;top:200px">'
    + ''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #333;padding:22px 0"><span class="b">{a}</span><span style="font:400 110px \'Anton\';color:{c}">{v}</span></div>' for a, v, c in [("İhtiyaç", "%60,6", "#ffd400"), ("Ticari", "%47,9", "#fff"), ("Taşıt", "%47,8", "#fff"), ("Konut", "%41,1", "#fff"), ("Mevduat", "%43,3", "#7ddc8a")]) +
    '</div>', 5, N),
 p6_split("SADECE FAİZE BAKARSAN", "EKSİK", "Faizin üstüne KKDF ve BSMV de var.", "TOPLAMA BAKARSAN", "GERÇEK", "Aylık oranı 12 ile çarp, toplam geri ödemeyi sor. Ekran görüntüsü al.", 6, N),
 p6('<div class="abs T" style="left:84px;right:84px;top:260px;font-size:120px">Kredi çekecek arkadaşına gönder.</div>'
    '<div class="abs b" style="left:84px;right:84px;top:760px;color:#ccc">12 ile çarpmak kaba hesaptır; bileşik hesapta rakam daha da büyür. Yatırım tavsiyesi değildir.</div>'
    '<div class="abs" style="left:84px;bottom:140px;background:#ffd400;color:#111;font:800 36px \'Inter Tight\';padding:24px 36px">Kaydet · Takip et</div>', 7, N),
]


# =============== Ata'nın onayladığı HeyGen görselleri (kit/foto_onayli)
FO = 'file:///home/claude/paranin-dili/kit/foto_onayli/'
POS = {'olive_studio':'center 30%','yakin_notr':'center 40%','nyc_pencere':'74% 30%','balikci_yaka':'center 32%','yakin_gulumseyen':'center 42%','hoodie_oda':'center 30%','hoodie_ofis':'center 26%'}
STY = {'p1':'border-radius:28px;box-shadow:0 20px 40px rgba(0,0,0,.18)','p2':'border-radius:16px;border:3px solid #2b3c5e','p3':'filter:grayscale(1) contrast(1.08);border:3px solid #141414',
       'p4':'border-radius:28px','p5':'border:16px solid #fffdf6;transform:rotate(3deg);box-shadow:0 30px 60px rgba(0,0,0,.45)','p6':'border:8px solid #ffd400'}
def foto(cls, name, l, t, w, h):
    return f'<div class="abs" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:url({FO}{name}.jpg) {POS[name]}/cover;{STY[cls]}"></div>'
def ek(slide, cls, html):  # foto, el/handle'dan önce eklenir (yazının altında kalmaz, boş alana yerleştirilir)
    i = slide.rfind('<div class="abs" style="left:84px;bottom:56px')
    return slide[:i] + html + slide[i:]
D1[1] = ek(D1[1], 'p1', foto('p1', 'olive_studio', 84, 900, 912, 360))
D1[-1] = ek(D1[-1], 'p1', foto('p1', 'yakin_gulumseyen', 600, 930, 396, 330))
D2[1] = ek(D2[1], 'p2', foto('p2', 'nyc_pencere', 84, 820, 912, 420))
D2[-1] = ek(D2[-1], 'p2', foto('p2', 'yakin_notr', 600, 800, 396, 430))
D3[0] = ek(D3[0], 'p3', foto('p3', 'balikci_yaka', 690, 930, 320, 260))
D3[-1] = ek(D3[-1], 'p3', foto('p3', 'balikci_yaka', 640, 920, 370, 300))
D4[1] = ek(D4[1], 'p4', foto('p4', 'hoodie_ofis', 84, 780, 912, 460))
D4[-1] = ek(D4[-1], 'p4', foto('p4', 'nyc_pencere', 560, 880, 436, 360))
D5[1] = ek(D5[1], 'p5', foto('p5', 'olive_studio', 540, 1020, 360, 230))
D5[-1] = ek(D5[-1], 'p5', foto('p5', 'yakin_gulumseyen', 360, 980, 360, 280))
D6[1] = ek(D6[1], 'p6', foto('p6', 'olive_studio', 84, 900, 912, 360))
D6[-1] = ek(D6[-1], 'p6', foto('p6', 'balikci_yaka', 600, 920, 396, 330))

# =============== Hikayeler — o günün stilinde, yüzsüz
def st_promo(cls, inner_top, img, alt, fg):
    return (f'<div class="s st {cls}">{inner_top}'
            f'<img src="file://{OUT}/{img}" style="position:absolute;left:190px;top:800px;width:700px;transform:rotate(-3deg);box-shadow:0 40px 90px rgba(0,0,0,.45)">'
            f'<div class="abs" style="left:0;right:0;bottom:170px;text-align:center;font:800 50px \'Inter Tight\';color:{fg}">{alt}</div></div>')
HS = {
 # 28 · krem
 'h1228a': st_promo('p1', '<div class="abs tag" style="left:84px;top:180px">YENİ PARA DOSYASI</div><div class="abs t" style="left:84px;right:84px;top:260px;font-size:120px">31 Aralık\'tan önce <i>4 iş</i></div>', 'd1_1.png', 'Profilde · kaydet', '#0E0F12'),
 'h1228b': '<div class="s st p1"><div class="abs tag" style="left:84px;top:220px">KISA BİLGİ</div><div class="abs t" style="left:84px;right:84px;top:300px">Asgari ücret<br><i>36.521 TL</i></div><div class="abs" style="left:84px;right:84px;top:760px">' + ''.join(f'<div class="row"><div class="box on"></div><div class="li">{x}</div></div>' for x in ["Brüt: 42.966 TL", "Aylık artış: 8.445,60 TL", "Zam: yaklaşık %30", "1 Ocak 2027'den itibaren"]) + '</div><div class="abs" style="left:84px;bottom:200px;font:500 28px \'IBM Plex Mono\';color:#8a877d">KAYNAK: ÇSGB, 22.12.2026</div></div>',
 # 29 · panel
 'h1229a': st_promo('p2', '<div class="abs lab" style="left:84px;top:180px">YENİ PARA DOSYASI</div><div class="abs t" style="left:84px;right:84px;top:260px;font-size:110px">Kur %20 artsa paran ne olur?</div>', 'd2_1.png', 'Profilde · 6 durum', '#e8edf5'),
 'h1229b': '<div class="s st p2"><div class="abs lab" style="left:84px;top:220px">SORU</div><div class="abs t" style="left:84px;right:84px;top:320px">Birikimin hangi kutuda?</div><div class="abs" style="left:84px;right:84px;top:820px;display:grid;grid-template-columns:1fr 1fr;gap:24px">' + ''.join(f'<div style="border:3px solid #2b3c5e;border-radius:18px;padding:40px 0;text-align:center;font:700 56px \'IBM Plex Mono\'">{x}</div>' for x in ["TL", "DÖVİZ", "ALTIN", "BORÇ"]) + '</div><div class="abs b" style="left:84px;right:84px;top:1320px">Cevabını mesajla yaz. En çok gelen cevap sıradaki dosya olur.</div></div>',
 # 30 · gazete
 'h1230a': '<div class="s st p3">' + mast('30 ARALIK 2026') + '<div class="abs kick" style="left:70px;top:260px">BANKA</div><div class="abs t" style="left:70px;right:70px;top:320px">Mevduat güvencesi yükseliyor</div><div class="abs" style="left:70px;right:70px;top:820px"><div class="vs"><div><small>ŞU AN</small>1,2 milyon TL</div><div><small>2027 BAŞINDAN</small>1,6 milyon TL</div></div></div><div class="abs b" style="left:70px;right:70px;top:1130px">Bir bankadaki mevduatının devlet güvencesindeki kısmı.</div><div class="abs" style="left:70px;bottom:200px;font:500 26px \'IBM Plex Mono\'">KAYNAK: TMSF 2026/880 · RG 18.12.2026</div></div>',
 'h1230b': '<div class="s st p1"><div class="abs tag" style="left:84px;top:220px">YIL BİTMEDEN</div><div class="abs t" style="left:84px;right:84px;top:300px">Son <i>2 gün</i></div><div class="abs" style="left:84px;right:84px;top:640px">' + ''.join(f'<div class="row"><div class="box"></div><div class="li">{x}</div></div>' for x in ["Harçlı işlerini bitir", "Telefon kaydını yaptır", "Vade gününe bak", "Kart borcuna bak"]) + '</div><div class="abs" style="left:84px;bottom:200px;font:700 34px \'Inter Tight\';color:#1589EE">Liste profilde: Para Dosyası № 01</div></div>',
 # 31 · gazete
 'h1231a': st_promo('p3', mast('31 ARALIK 2026') + '<div class="abs kick" style="left:70px;top:260px">YENİ SAYI</div><div class="abs t" style="left:70px;right:70px;top:320px;font-size:120px">Ocak\'ta altı rakam değişiyor</div>', 'd3_1.png', 'Profilde · kesip sakla', '#141414'),
 'h1231b': '<div class="s st p3">' + mast('31 ARALIK 2026') + '<div class="abs kick" style="left:70px;top:260px">TAKVİM</div><div class="abs num" style="left:70px;top:330px;font-size:400px">4</div><div class="abs t" style="left:70px;right:70px;top:720px">Ocak</div><div class="abs b" style="left:70px;right:70px;top:900px">TÜİK Aralık enflasyonunu açıklıyor. Emekli ve memur zammı o gün netleşiyor.</div><div class="abs" style="left:70px;bottom:200px;font:500 26px \'IBM Plex Mono\'">KAYNAK: TÜİK</div></div>',
 # 1 · gazete + panel
 'h0101a': '<div class="s st p3">' + mast('1 OCAK 2027') + '<div class="abs kick" style="left:70px;top:260px">BUGÜNDEN İTİBAREN</div><div class="abs num" style="left:70px;top:340px;font-size:230px">36.521</div><div class="abs t" style="left:70px;right:70px;top:620px;font-size:100px">lira net asgari ücret</div><div class="abs" style="left:70px;right:70px;top:930px"><div class="vs"><div><small>2026</small>28.075,50 TL</div><div><small>ARTIŞ</small>+8.445,60 TL</div></div></div><div class="abs" style="left:70px;bottom:200px;font:500 26px \'IBM Plex Mono\'">KAYNAK: ÇSGB</div></div>',
 'h0101b': '<div class="s st p1"><div class="abs tag" style="left:84px;top:220px">SORU</div><div class="abs t" style="left:84px;right:84px;top:300px">2027\'de paranla <i>hedefin</i> ne?</div><div class="abs" style="left:84px;right:84px;top:820px">' + ''.join(f'<div class="row"><div class="box"></div><div class="li">{x}</div></div>' for x in ["Biriktirmek", "Borç kapatmak", "Yatırım yapmak", "Henüz yok"]) + '</div><div class="abs b" style="left:84px;right:84px;top:1360px">Cevabını mesajla yaz.</div></div>',
 # 2-3 · grafik
 'h0102a': st_promo('p4', '<div class="abs lab" style="left:84px;top:180px">YENİ PARA DOSYASI</div><div class="abs t" style="left:84px;right:84px;top:260px;font-size:110px">Altın, gümüşün 86 katı</div>', 'd4_1.png', 'Profilde · tarih ne yaptı?', '#111'),
 'h0102b': '<div class="s st p4"><div class="abs lab" style="left:84px;top:220px">SORU</div><div class="abs t" style="left:84px;right:84px;top:320px">Altın mı, gümüş mü?</div><div class="abs" style="left:84px;right:84px;top:760px;display:grid;grid-template-columns:1fr 1fr;gap:24px">' + ''.join(f'<div style="border:4px solid #111;border-radius:22px;padding:44px 0;text-align:center;font:900 60px \'Inter Tight\';color:{c}">{x}</div>' for x, c in [("Altın", "#c9a227"), ("Gümüş", "#8a96a3"), ("İkisi de", "#111"), ("Hiçbiri", "#111")]) + '</div><div class="abs b" style="left:84px;right:84px;top:1260px">Cevabını mesajla yaz. Yatırım tavsiyesi değildir.</div></div>',
 'h0103a': f'<div class="s st p4"><div class="abs lab" style="left:84px;top:220px">26 YILLIK GRAFİK</div><div class="abs t" style="left:84px;right:84px;top:300px;font-size:100px">Rasyo şimdi burada</div><div class="abs" style="left:84px;top:620px">{chart(912, 560)}</div><div class="abs b" style="left:84px;right:84px;top:1320px">Kesikli çizgi 2000\'den beri ortanca: {med:.1f}. Sarı nokta 24 Aralık: 85,9.</div><div class="abs" style="left:84px;bottom:200px;font:500 26px \'IBM Plex Mono\';color:#888">VERİ: GC=F / SI=F AYLIK</div></div>'.replace(f'{med:.1f}.', f'{med:.1f}'.replace('.', ',') + '.'),
 'h0103b': '<div class="s st p4"><div class="abs lab" style="left:84px;top:220px">RASYO 85 ÜSTÜNDEYKEN</div><div class="abs" style="left:70px;top:330px;font:900 400px/1 \'Inter Tight\';letter-spacing:-16px;color:#c9a227">%72</div><div class="abs h" style="left:84px;right:84px;top:780px">günlerin %72\'sinde gümüş 1 yılda altını geçti.</div><div class="abs b" style="left:84px;right:84px;top:1080px">Ama 2019\'da önce %24 düştü. Kesin bir kural değil.</div><div class="abs" style="left:84px;bottom:200px;font:500 26px \'IBM Plex Mono\';color:#888">2000–2025 VERİSİ · YATIRIM TAVSİYESİ DEĞİLDİR</div></div>',
 # 4-5 · fiş
 'h0104a': '<div class="s st p5">' + rc(380, '<div class="sm" style="text-align:center">*** BUGÜN ***</div><div class="dash"></div><div class="T">Saat 10:00</div><div class="dash"></div><div class="ln"><span>TÜİK</span><b>ARALIK ENFLASYONU</b></div><div class="ln"><span>SSK / BAĞ-KUR</span><b>ZAM NETLEŞİYOR</b></div><div class="ln"><span>5 AYLIK</span><b>%9,49</b></div><div class="ln"><span>MEMUR</span><b>AYNI RAKAMA BAĞLI</b></div>') + '</div>',
 'h0104b': st_promo('p5', '<div class="abs out" style="left:84px;top:180px;font:700 26px \'IBM Plex Mono\';letter-spacing:3px;color:#f2c14e">YENİ PARA DOSYASI</div><div class="abs out" style="left:84px;right:84px;top:250px;font:700 84px/1.08 \'IBM Plex Mono\';letter-spacing:-2px;text-transform:uppercase">Faizinin ne kadarı kesiliyor?</div>', 'd5_1.png', 'Profilde · dekont', '#f3e9d8'),
 'h0105a': '<div class="s st p5">' + rc(380, '<div class="sm" style="text-align:center">*** SORU ***</div><div class="dash"></div><div class="T">Vadeli hesabın kaç günlük?</div><div class="dash"></div>' + ''.join(f'<div class="ln"><span>[ ] {x}</span></div>' for x in ["32 GÜN", "3 AY", "6 AY", "1 YIL VE ÜSTÜ"]) + '<div class="dash"></div><div class="sm">Cevabını mesajla yaz.</div>') + '</div>',
 'h0105b': '<div class="s st p5">' + rc(380, '<div class="sm" style="text-align:center">*** KISA BİLGİ ***</div><div class="dash"></div><div class="T">Vade uzadıkça kesinti azalıyor</div><div class="dash"></div><div class="ln"><span>6 AYA KADAR</span><b class="red">%17,5</b></div><div class="ln"><span>1 YILA KADAR</span><b>%15</b></div><div class="ln"><span>1 YIL+</span><b>%10</b></div><div class="dash"></div><div class="sm">TL mevduat · CB kararı</div>') + '</div>',
 # 6-7 · ilan
 'h0106a': st_promo('p6', '<div class="abs tg" style="left:84px;top:180px;color:#ffd400">YENİ PARA DOSYASI</div><div class="abs T" style="left:84px;right:84px;top:250px">Kredi faizi %5 değil, %61</div>', 'd6_1.png', 'Profilde · ilan vs gerçek', '#fff'),
 'h0106b': '<div class="s st p6"><div class="top" style="height:960px;padding-top:240px"><div class="tg">MEVDUATA VERİYOR</div><div class="A" style="font-size:260px;margin-top:30px">%43,3</div></div><div class="bot" style="top:960px;height:960px;padding-top:80px"><div class="tg">KREDİYE ALIYOR</div><div class="A" style="font-size:260px;margin-top:30px">%60,6</div><div class="b" style="margin-top:30px">Aradaki brüt fark 17 puan. TCMB, 4 Aralık haftası.</div></div></div>',
 'h0107a': '<div class="s st p6"><div class="abs tg" style="left:84px;top:220px;color:#ffd400">SORU</div><div class="abs T" style="left:84px;right:84px;top:300px">Nerede oturuyorsun?</div><div class="abs" style="left:84px;right:84px;top:760px;display:grid;grid-template-columns:1fr 1fr;gap:24px">' + ''.join(f'<div style="background:{c};color:#111;padding:44px 0;text-align:center;font:400 64px \'Anton\';text-transform:uppercase">{x}</div>' for x, c in [("Kirada", "#ffd400"), ("Ev kredim var", "#f2f2f2"), ("Ev sahibiyim", "#f2f2f2"), ("Ailemle", "#ffd400")]) + '</div><div class="abs b" style="left:84px;right:84px;top:1260px;color:#ccc">Cevabını mesajla yaz.</div></div>',
 'h0107b': '<div class="s st p6"><div class="abs tg" style="left:84px;top:220px;color:#ffd400">KREDİ TEKLİFİ ALINCA</div><div class="abs T" style="left:84px;right:84px;top:300px">3 şeye bak</div>' + ''.join(f'<div class="abs" style="left:84px;right:84px;top:{620+j*250}px;display:flex;gap:34px;align-items:center"><div style="font:400 160px/1 \'Anton\';color:#ffd400">{j+1}</div><div class="b" style="font-size:48px">{x}</div></div>' for j, x in enumerate(["Aylık oranı 12 ile çarp", "KKDF ve BSMV'yi sor", "Toplam geri ödemeyi iste"])) + '</div>',
}

CSS = BASE + S1 + S2 + S3 + S4 + S5 + S6
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        async def shoot(blocks, names):
            open(OUT + '/t.html', 'w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + ''.join(blocks) + '</body></html>')
            await pg.goto('file://' + OUT + '/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900)
            for e, nm in zip(await pg.query_selector_all('.s'), names): await e.screenshot(path=f'{OUT}/{nm}.png')
        for key, blocks in [('d1', D1), ('d2', D2), ('d3', D3), ('d4', D4), ('d5', D5), ('d6', D6)]:
            await shoot(blocks, [f'{key}_{i+1}' for i in range(len(blocks))])
        await shoot(list(HS.values()), list(HS.keys()))
        await b.close()
asyncio.run(main())
