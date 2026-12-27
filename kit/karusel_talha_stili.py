# № 04–06 yeniden: @talhabeylen tasarım dili (tam ekran foto kapak, nesne içinde rakam, kart ızgarası, tema ilerlemesi, siyah vurgu kartı)
import asyncio, os, csv, statistics
from playwright.async_api import async_playwright
KIT = '/home/claude/paranin-dili/kit'
OUT = '/home/claude/pd_work/ocak/out3'; os.makedirs(OUT, exist_ok=True)
FONTS = open(KIT + '/fonts.css').read().replace('url(fonts/', f'url(file://{KIT}/fonts/')
FO = f'file://{KIT}/foto_onayli/'
AV = FO + 'kare/yakin_gulumseyen.jpg'
CSS = FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
.s{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:'Inter Tight';color:#141414}
.abs{position:absolute}
.cream{background:#f6f2ea;background-image:radial-gradient(#d9d2c3 2.2px,transparent 2.4px);background-size:34px 34px}
.top{position:absolute;left:64px;right:64px;top:52px;display:flex;align-items:center;justify-content:space-between}
.top .me{display:flex;align-items:center;gap:16px;font:700 30px 'Inter Tight'}
.top .me i{width:64px;height:64px;border-radius:50%;background:url(AVATAR) center/cover;border:3px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.15)}
.top .pg{font:500 26px 'IBM Plex Mono';letter-spacing:2px;color:#8a857a}
.kick{font:500 24px 'IBM Plex Mono';letter-spacing:3px;color:#8a857a;text-transform:uppercase}
.pill{display:inline-block;font:900 92px/1 'Inter Tight';letter-spacing:-3px;padding:14px 26px 18px;border-radius:18px}
.sub{font:800 46px/1.15 'Inter Tight';letter-spacing:-1px}
.desc{font:500 32px/1.4 'Inter Tight';color:#6d685e}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:#fff;border-radius:24px;padding:20px 24px;box-shadow:0 6px 20px rgba(60,50,30,.08)}
.card .ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;font:900 26px 'Inter Tight';margin-bottom:10px}
.card b{display:block;font:800 36px/1.1 'Inter Tight';letter-spacing:-.5px}
.card .tg{display:inline-block;font:700 18px 'IBM Plex Mono';letter-spacing:1px;padding:4px 10px;border-radius:8px;margin:10px 0 8px}
.card p{font:500 25px/1.3 'Inter Tight';color:#6d685e}
.card .big{font:900 56px/1 'Inter Tight';letter-spacing:-2px;margin-top:6px}
.blk{background:#111;color:#fff;border-radius:24px;padding:22px 28px}
.blk small{display:block;font:500 20px 'IBM Plex Mono';letter-spacing:3px;color:#9a968c;margin-bottom:10px}
.blk b{font:900 38px/1.12 'Inter Tight';letter-spacing:-1px}
.prog{position:absolute;left:64px;right:64px;bottom:54px;display:flex;align-items:center;gap:22px}
.prog .ln{flex:1;display:flex;align-items:center;gap:0}
.prog .ln i{width:18px;height:18px;border-radius:50%;border:3px solid #141414;background:#f6f2ea}
.prog .ln i.on{background:#141414}.prog .ln u{flex:1;height:3px;background:#141414;opacity:.25}.prog .ln u.on{opacity:1}
.prog .lb{font:600 22px 'IBM Plex Mono';letter-spacing:2px}
.prog .go{width:66px;height:66px;border-radius:50%;background:#141414;color:#fff;display:flex;align-items:center;justify-content:center;font:700 34px 'Inter Tight'}
.cv .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.35) 34%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 74%,rgba(0,0,0,.7) 100%)}
.cv .T{font:900 112px/0.98 'Inter Tight';letter-spacing:-4px;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.35)}
.cv .chips{display:flex;gap:12px;flex-wrap:wrap}.cv .chips span{background:rgba(255,255,255,.16);backdrop-filter:blur(8px);border:2px solid rgba(255,255,255,.35);color:#fff;font:700 26px 'Inter Tight';padding:12px 20px;border-radius:999px}
.cv .kay{display:flex;align-items:center;gap:16px;color:#fff;font:600 24px 'IBM Plex Mono';letter-spacing:3px}
.cv .kay span{width:66px;height:66px;border-radius:50%;border:3px solid #fff;display:flex;align-items:center;justify-content:center;font:700 32px 'Inter Tight'}
.cv .top .me,.cv .top .pg{color:#fff}
""".replace('AVATAR', AV)

def top(i, n): return f'<div class="top"><div class="me"><i></i>atamertuysaler</div><div class="pg">{i:02d} / {n:02d}</div></div>'
def prog(i, n, lab, nxt):
    ln = ''.join((f'<u class="{"on" if j < i else ""}"></u>' if j else '') + f'<i class="{"on" if j < i else ""}"></i>' for j in range(n))
    return f'<div class="prog"><div class="ln">{ln}</div><div class="lb">{nxt}</div><div class="go">→</div></div>'
def cover(foto, pos, title, obj, chips, n):
    return (f'<div class="s cv" style="background:url({FO}{foto}.jpg) {pos}/1080px auto no-repeat,#111"><div class="shade"></div>{top(1, n)}'
            f'<div class="abs T" style="left:64px;right:64px;top:130px">{title}</div>{obj}'
            f'<div class="abs chips" style="left:64px;right:220px;bottom:70px">' + ''.join(f'<span>{c}</span>' for c in chips) + '</div>'
            f'<div class="abs kay" style="right:64px;bottom:70px">KAYDIR<span>→</span></div></div>')
def inner(i, n, kick, pill, pc, sub, desc, body, blk, nxt):
    return (f'<div class="s cream">{top(i, n)}<div class="abs kick" style="left:64px;top:150px">{kick}</div>'
            f'<div class="abs" style="left:64px;right:64px;top:196px"><span class="pill" style="background:{pc}">{pill}</span>'
            f'<div class="sub" style="margin-top:22px">{sub}</div><div class="desc" style="margin-top:8px">{desc}</div></div>'
            f'<div class="abs" style="left:64px;right:64px;top:{530 if desc else 480}px">{body}'
            + (f'<div class="blk" style="margin-top:20px">{blk}</div>' if blk else '') + f'</div>{prog(i, n, "", nxt)}</div>')
def cards(items, cols=2):
    out = f'<div class="grid" style="grid-template-columns:repeat({cols},1fr)">'
    for it in items:
        ic, icbg, name, tag, tagc, p, big = (list(it) + [None] * 7)[:7]
        out += (f'<div class="card">' + (f'<div class="ic" style="background:{icbg}">{ic}</div>' if ic else '') + f'<b>{name}</b>'
                + (f'<span class="tg" style="background:{tagc}">{tag}</span>' if tag else '') + (f'<div class="big">{big}</div>' if big else '') + (f'<p>{p}</p>' if p else '') + '</div>')
    return out + '</div>'
def blk(small, text): return f'<small>{small}</small><b>{text}</b>'
def last(n, pc, title, sub, listx, hint, theme_last):
    return (f'<div class="s cream">{top(n, n)}<div class="abs" style="left:64px;right:64px;top:160px"><span class="pill" style="background:{pc}">{title}</span>'
            f'<div class="sub" style="margin-top:22px">{sub}</div></div>'
            f'<div class="abs blk" style="left:64px;right:64px;top:470px;padding:44px 48px"><div style="font:900 62px \'Inter Tight\';letter-spacing:-2px">Kaydet, lazım olunca aç</div>'
            f'<div style="display:flex;align-items:center;gap:22px;margin-top:30px;background:#fff;border-radius:999px;padding:18px 28px;color:#141414">'
            f'<div style="width:52px;height:52px;border-radius:50%;background:url({AV}) center/cover"></div><div style="flex:1;font:600 32px \'Inter Tight\'">@atamertuysaler</div>'
            f'<svg width="44" height="52" viewBox="0 0 24 28"><path d="M3 2h18v24l-9-6-9 6z" fill="{pc}" stroke="#141414" stroke-width="2.4" stroke-linejoin="round"/></svg></div></div>'
            f'<div class="abs grid" style="left:64px;right:64px;top:870px"><div class="card"><div class="kick" style="margin-bottom:12px">BU DOSYADA</div>'
            + ''.join(f'<p style="font:600 28px/1.5 \'Inter Tight\';color:#141414">✓ {x}</p>' for x in listx) +
            f'</div><div class="card"><div class="kick" style="margin-bottom:12px">VAKTİN AZ MI?</div><p style="font:700 32px/1.3 \'Inter Tight\';color:#141414">{hint}</p></div></div>'
            f'<div class="prog"><div class="lb" style="flex:1">{theme_last}</div><div class="lb">TAKİP ET</div><div class="go">+</div></div></div>')

# ---- grafik (rasyo, gerçek veri)
rows = list(csv.reader(open('/home/claude/paranin-dili/videos/2027-01-rasyo-gumus/gunluk_gc_si.csv')))
monthly = {}
for d, g, s in rows:
    try: monthly[d[:7]] = float(g) / float(s)
    except: pass
ks = sorted(monthly); vals = [monthly[k] for k in ks]
med = statistics.median([float(g) / float(s) for d, g, s in rows])
def chart(w=872, h=360, lo=30, hi=130):
    y = lambda v: h - (v - lo) / (hi - lo) * h
    pts = ' '.join(f'{i*w/(len(vals)-1):.1f},{y(v):.1f}' for i, v in enumerate(vals))
    yrs = ''.join(f'<text x="{ks.index(f"{yy}-01")*w/(len(vals)-1):.0f}" y="{h+36}" font-size="22" fill="#8a857a" font-family="IBM Plex Mono">{yy}</text>' for yy in (2005, 2010, 2015, 2020, 2025))
    return (f'<svg width="{w}" height="{h+44}" style="overflow:visible"><rect x="0" y="{y(130)}" width="{w}" height="{y(85)-y(130)}" fill="#d4ff3a" opacity=".35"/>'
            f'<line x1="0" x2="{w}" y1="{y(med)}" y2="{y(med)}" stroke="#8a857a" stroke-width="3" stroke-dasharray="10 10"/>'
            f'<text x="6" y="{y(med)-12}" font-size="22" fill="#6d685e" font-family="IBM Plex Mono">ortanca {str(round(med,1)).replace(".",",")}</text>' +
            f'<polyline points="{pts}" fill="none" stroke="#141414" stroke-width="4" stroke-linejoin="round"/><circle cx="{w}" cy="{y(vals[-1])}" r="13" fill="#d4ff3a" stroke="#141414" stroke-width="4"/>{yrs}</svg>')

G, PK, PU = '#d4ff3a', '#ffc2e6', '#cbbcff'
# ================= № 04 · Rasyo (tema: kuyumcu terazisi, "KEFE")
N = 7
gold = ('<div class="abs" style="left:64px;top:360px;display:flex;align-items:center;gap:18px">'
        '<div style="width:400px;height:150px;clip-path:polygon(9% 0,91% 0,100% 100%,0 100%);background:linear-gradient(180deg,#ffe48a,#d9a521 55%,#a87708);display:flex;align-items:center;justify-content:center;font:900 96px \'Inter Tight\';letter-spacing:-3px;color:#3a2a00">86 KATI</div></div>')
D4 = [
 cover('hoodie_ofis', 'center top', 'Altın,<br>gümüşün', gold, ['Rasyo ne?', '26 yıllık tarih', 'Senaryolar'], N),
 inner(2, N, 'KEFE 1 / 4 · NE DEMEK?', 'Rasyo', G, '1 ons altınla kaç ons gümüş alınır?', '24 Aralık vadeli kapanışlarına göre:',
       cards([('Au', '#ffe48a', 'Altın', 'ONS', '#ffe48a', None, '3.660 $'), ('Ag', '#e4e8ee', 'Gümüş', 'ONS', '#e4e8ee', None, '42,62 $'), ('÷', '#f1ede4', 'Hesap', 'FORMÜL', '#f1ede4', 'Altın fiyatı ÷ gümüş fiyatı'), ('=', G, 'Rasyo', 'BUGÜN', G, None, '85,9')]),
       blk('VAKTİN AZ MI? ŞUNU BİL', 'Rasyo yükseldikçe gümüş altına göre ucuzlar.'), 'SONRAKİ KEFE'),
 inner(3, N, 'KEFE 2 / 4 · TARİH', 'Nadir seviye', PK, "Günlerin %89'unda daha düşüktü", '2000–2026, 6.604 günlük kapanış:',
       f'<div class="card" style="padding:30px">{chart()}</div>', blk('SARI BANT', '85 üstü. Kesikli çizgi: 26 yılın ortancası.'), 'SONRAKİ KEFE'),
 inner(4, N, "KEFE 3 / 4 · 85'İ GEÇİNCE", 'Ne oldu?', PU, '2000–2025, rasyo 85 üstündeyken', 'Sonraki 12 ayda ortanca getiri (dolar):',
       cards([('Au', '#ffe48a', 'Altın', 'ORTANCA', '#ffe48a', None, '+%27'), ('Ag', '#e4e8ee', 'Gümüş', 'ORTANCA', '#e4e8ee', None, '+%42'), ('%', G, 'Gümüş öndeydi', 'GÜNLERİN', G, None, '%72'), ('!', PK, 'Ama 2019', 'UYARI', PK, 'Rasyo 85 → 126 çıktı, gümüş önce %24 düştü.')]),
       blk('VAKTİN AZ MI? ŞUNU BİL', 'Yüksek rasyo tek başına al sinyali değil.'), 'SONRAKİ KEFE'),
 inner(5, N, 'KEFE 4 / 4 · SENARYO', 'Ya olursa?', G, 'Altın 3.660 $ kalırsa gümüş kaç olur?', '',
       cards([('105', '#e4e8ee', '2024 zirvesi', 'RASYO 105', '#e4e8ee', None, '34,9 $'), ('100', '#e4e8ee', 'Daha da açılırsa', 'RASYO 100', '#e4e8ee', None, '36,6 $'), ('75', '#ffe48a', 'Biraz kapanırsa', 'RASYO 75', '#ffe48a', None, '48,8 $'), ('69', G, 'Ortancaya dönerse', 'RASYO 68,6', G, None, '53,4 $')]),
       blk('HESAP', '3.660 ÷ rasyo. Tahmin değil, senaryo.'), 'ÖZET'),
 inner(6, N, 'ÖZET · EKRAN GÖRÜNTÜSÜ AL', 'Tek bakışta', PK, 'Altın/gümüş rasyosu, 24 Aralık', '',
       cards([('1', G, 'Bugün', None, None, None, '85,9'), ('2', PK, '26 yıl ortancası', None, None, None, '68,6'), ('3', PU, "85 üstü, gümüş önde", None, None, None, '%72'), ('4', '#ffe48a', "Ortancaya dönüş", None, None, None, '53,4 $')]),
       blk('UNUTMA', 'Geçmiş getiri geleceği göstermez. Yatırım tavsiyesi değildir.'), 'SON KEFE'),
 last(N, G, 'Son kefe', 'Altın mı gümüş mü? Yorumlara yaz.', ['Rasyo nasıl okunur', '26 yıllık grafik', 'Senaryo tablosu'], 'Sadece 6. slaytı ekran görüntüsü al.', 'KUYUMCUDAN ÖNCE BAK'),
]

# ================= № 05 · Stopaj (tema: banka sırası, "SIRA NO")
fis = ('<div class="abs" style="left:64px;top:430px;width:440px;background:#fffdf6;border-radius:10px;padding:26px 30px;transform:rotate(-4deg);box-shadow:0 20px 50px rgba(0,0,0,.45);font-family:\'IBM Plex Mono\'">'
       '<div style="font:500 22px \'IBM Plex Mono\';letter-spacing:3px;color:#777;text-align:center">SIRA FİŞİ · VERGİ</div>'
       '<div style="font:700 120px/1 \'IBM Plex Mono\';letter-spacing:-6px;text-align:center;margin:10px 0;color:#d62828">%17,5</div>'
       '<div style="border-top:4px dashed #111;padding-top:12px;font:600 24px \'IBM Plex Mono\';text-align:center">FAİZİNDEN KESİLİYOR</div></div>')
D5 = [
 cover('olive_studio', 'center top', 'Mevduat<br>faizinin<br>hepsi senin<br>değil', fis.replace('top:430px', 'top:640px'), ['Stopaj ne?', 'Vadeye göre oran', 'Örnek hesap'], N),
 inner(2, N, 'SIRA NO 1 / 4 · NE?', 'Stopaj', PK, 'Banka faizi yatırmadan önce vergi keser', '',
       cards([('B', '#f1ede4', 'İlandaki oran', 'BRÜT', '#f1ede4', 'Bankanın söylediği faiz'), ('N', G, 'Hesabına geçen', 'NET', G, 'Vergi düşülmüş hali'), ('?', '#e4e8ee', 'Kim keser?', 'OTOMATİK', '#e4e8ee', 'Banka, faizi yatırırken'), ('V', PK, 'Ne zaman?', 'HER VADE', PK, 'Vade sonunda, faizden')]),
       blk('VAKTİN AZ MI? ŞUNU BİL', 'Karşılaştırırken net faize bak.'), 'SIRADAKİ GİŞE'),
 inner(3, N, 'SIRA NO 2 / 4 · ORANLAR', 'Vadeye göre', G, 'Vade uzadıkça kesinti azalıyor', 'TL mevduat, CB kararı:',
       cards([('6A', PK, '6 aya kadar', 'EN YÜKSEK', PK, None, '%17,5'), ('1Y', '#ffe48a', '1 yıla kadar', 'ORTA', '#ffe48a', None, '%15'), ('1Y+', G, '1 yıldan uzun', 'EN DÜŞÜK', G, None, '%10'), ('!', '#e4e8ee', 'Süresi', 'TAKİP', '#e4e8ee', 'Bu oranların süresi 31.12.2026')]),
       blk('VAKTİN AZ MI? ŞUNU BİL', 'Aynı faizde uzun vade, daha az vergi.'), 'SIRADAKİ GİŞE'),
 inner(4, N, 'SIRA NO 3 / 4 · ÖRNEK', 'Hesaplayalım', PU, '100.000 TL, 32 gün, yıllık brüt %43', '',
       cards([('1', '#f1ede4', 'Brüt faiz', '32 GÜN', '#f1ede4', None, '3.770 TL'), ('2', PK, 'Kesinti', '%17,5', PK, None, '−660 TL'), ('3', G, 'Net faiz', 'HESABINA', G, None, '3.110 TL'), ('4', PU, 'Net yıllık', 'YAKLAŞIK', PU, None, '%35,5')]),
       blk('FORMÜL', 'Net oran = brüt × (1 − stopaj)'), 'SIRADAKİ GİŞE'),
 inner(5, N, 'SIRA NO 4 / 4 · DEĞİŞİRSE', 'Oran değişirse', '#ffe48a', 'Açık hesabın ne olur?', '',
       cards([('1', '#e4e8ee', 'Açık hesap', 'VADE DOLANA KADAR', '#e4e8ee', 'Eski oran geçerli'), ('2', G, 'Vade yenilenince', 'YENİ VADE', G, 'O günkü oran uygulanır')]),
       blk('VAKTİN AZ MI? ŞUNU YAP', 'Vade yenileme gününü takvimine yaz.'), 'ÖZET'),
 inner(6, N, 'ÖZET · EKRAN GÖRÜNTÜSÜ AL', 'Tek bakışta', G, 'Mevduat vergisi (stopaj)', '',
       cards([('1', PK, '6 aya kadar', None, None, None, '%17,5'), ('2', '#ffe48a', '1 yıla kadar', None, None, None, '%15'), ('3', G, '1 yıldan uzun', None, None, None, '%10'), ('4', PU, '%43 brüt → net', None, None, None, '%35,5')]),
       blk('UNUTMA', 'Yatırım tavsiyesi değildir.'), 'SON GİŞE'),
 last(N, PK, 'Son gişe', 'Vadeli hesabın kaç günlük? Yorumlara yaz.', ['Stopaj nedir', 'Vadeye göre oranlar', 'Örnek hesap'], 'Sadece 3. slayttaki 3 oranı aklında tut.', 'BANKAYA GİTMEDEN BAK'),
]

# ================= № 06 · Kredi (tema: fiyat etiketi, "ETİKET / KASA")
tag = ('<div class="abs" style="left:64px;top:360px;display:flex;align-items:center;gap:24px">'
       '<div style="position:relative;background:#fff;border-radius:16px 40px 40px 16px;padding:18px 44px 18px 70px;font:900 92px \'Inter Tight\';letter-spacing:-3px;transform:rotate(-3deg)">'
       '<span style="position:absolute;left:22px;top:50%;width:26px;height:26px;margin-top:-13px;border-radius:50%;background:#111"></span>%5</div>'
       '<div style="font:900 80px \'Inter Tight\';color:#fff">→</div>'
       '<div style="background:#ffd400;border-radius:16px;padding:18px 34px;font:900 92px \'Inter Tight\';letter-spacing:-3px;transform:rotate(2deg)">%61</div></div>')
D6 = [
 cover('balikci_yaka', 'center top', 'Kredi faizi<br>aslında', tag, ['Aylık vs yıllık', 'Kredi türleri', 'Gizli maliyet'], N),
 inner(2, N, 'ETİKET 1 / 4 · NASIL SÖYLÜYOR?', 'Bankanın dili', PU, 'Krediyi aylık, mevduatı yıllık söyler', '',
       cards([('K', PK, 'Kredi', 'AYLIK', PK, 'İlanda: aylık %5 civarı. Küçük görünür.'), ('M', G, 'Mevduat', 'YILLIK', G, 'İlanda: yıllık %43 civarı. Büyük görünür.')]),
       blk('VAKTİN AZ MI? ŞUNU YAP', 'Aylık oranı 12 ile çarp.'), 'SONRAKİ ETİKET'),
 inner(3, N, 'ETİKET 2 / 4 · ÇEVİRİNCE', 'Aynı birim', G, 'İhtiyaç kredisi, TCMB ortalaması', '4 Aralık haftası:',
       cards([('×', '#f1ede4', 'İlandaki', 'AYLIK', '#f1ede4', None, '%5,05'), ('=', PK, 'Gerçek boyut', 'YILLIK', PK, None, '%60,6'), ('M', G, 'Mevduat', 'YILLIK', G, None, '%43,3'), ('Δ', PU, 'Aradaki fark', 'BRÜT', PU, None, '17 puan')]),
       blk('NOT', 'Fark brüt; bankanın masrafları da bunun içinde.'), 'SONRAKİ ETİKET'),
 inner(4, N, 'ETİKET 3 / 4 · TÜRLERE GÖRE', 'Kredi türleri', PK, 'Yıllık ortalama faiz', 'TCMB PPK özeti:',
       cards([('İ', PK, 'İhtiyaç', None, None, None, '%60,6'), ('T', '#ffe48a', 'Ticari', None, None, None, '%47,9'), ('A', '#e4e8ee', 'Taşıt', None, None, None, '%47,8'), ('K', G, 'Konut', None, None, None, '%41,1')]),
       blk('KARŞILAŞTIR', 'Mevduat ortalaması %43,3.'), 'SONRAKİ ETİKET'),
 inner(5, N, 'ETİKET 4 / 4 · KASADA', 'Gizli maliyet', '#ffe48a', 'Faizin üstüne vergi gelir', '',
       cards([('K', '#f1ede4', 'KKDF', 'VERGİ', '#f1ede4', 'Faiz üzerinden alınır'), ('B', '#f1ede4', 'BSMV', 'VERGİ', '#f1ede4', 'Faiz üzerinden alınır'), ('₺', PK, 'Masraflar', 'TEKLİFTE', PK, 'Teklifteki tüm kalemleri sor'), ('Σ', G, 'Toplam geri ödeme', 'ASIL RAKAM', G, 'Karar bu rakamla verilir')]),
       blk('VAKTİN AZ MI? ŞUNU SOR', '"Toplam ne kadar geri ödeyeceğim?"'), 'ÖZET'),
 inner(6, N, 'ÖZET · EKRAN GÖRÜNTÜSÜ AL', 'Tek bakışta', PU, 'Kredi teklifini okurken', '',
       cards([('1', PK, 'Aylık × 12', None, None, None, '%60,6'), ('2', G, 'Mevduat', None, None, None, '%43,3'), ('3', '#ffe48a', 'Fark', None, None, None, '17 puan'), ('4', PU, 'Asıl rakam', None, None, None, 'Toplam')]),
       blk('UNUTMA', '12 ile çarpmak kaba hesap; bileşikte daha büyük. Yatırım tavsiyesi değildir.'), 'SON ETİKET'),
 last(N, PU, 'Son etiket', 'Son kredi teklifinde aylık oran kaçtı? Yaz.', ['Aylık/yıllık çevirme', 'Kredi türlerine göre faiz', 'Gizli maliyetler'], 'Teklifte sadece toplam geri ödemeye bak.', 'İMZADAN ÖNCE BAK'),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for key, blocks in [('d4', D4), ('d5', D5), ('d6', D6)]:
            open(OUT + '/t.html', 'w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + ''.join(blocks) + '</body></html>')
            await pg.goto('file://' + OUT + '/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900)
            for e, i in zip(await pg.query_selector_all('.s'), range(len(blocks))): await e.screenshot(path=f'{OUT}/{key}_{i+1}.png')
        await b.close()
asyncio.run(main())
