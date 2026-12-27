# Paranın Dili PREMIUM — 6 karusel + 22 hikâye (28 Ara 2026 – 7 Oca 2027)
# Siyah #0d0d0d · kırık beyaz #f3efe7 · tek altın #c8a96a · DM Serif Display + Inter Tight + IBM Plex Mono
# Başlık ≤ 8 kelime, alt satır ≤ 14 kelime. Yüzün üstüne hiçbir şey gelmez. Kapakta büyük "Kaydır →".
import asyncio, os, csv, statistics
from playwright.async_api import async_playwright
KIT = '/home/claude/paranin-dili/kit'
OUT = '/home/claude/pd_work/ocak/out5'; os.makedirs(OUT, exist_ok=True)
FONTS = open(KIT + '/fonts.css').read().replace('url(fonts/', f'url(file://{KIT}/fonts/')
FO = f'file://{KIT}/foto_onayli/'
BK, WH, AU = '#0d0d0d', '#f3efe7', '#c8a96a'
CSS = FONTS + f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000}}
.s{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:'Inter Tight'}}.st{{height:1920px}}
.dk{{background:{BK};color:{WH}}}.lt{{background:{WH};color:{BK}}}
.a{{position:absolute}}
.brand{{position:absolute;left:90px;right:90px;top:72px;display:flex;justify-content:space-between;font:500 24px 'IBM Plex Mono';letter-spacing:5px}}
.brand b{{color:{AU};font-weight:500}}
.foot{{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font:500 24px 'IBM Plex Mono';letter-spacing:2px}}
.dots{{display:flex;gap:10px}}.dots i{{width:10px;height:10px;border-radius:50%;background:currentColor;opacity:.25}}.dots i.on{{opacity:1;background:{AU}}}
.K{{font:500 24px 'IBM Plex Mono';letter-spacing:4px;color:{AU}}}
.H{{font:400 100px/1.05 'DM Serif Display';letter-spacing:-1px}}.H em{{font-style:italic;color:{AU}}}
.P{{font:500 40px/1.4 'Inter Tight';opacity:.72}}
.N{{font:400 300px/0.9 'DM Serif Display';color:{AU};letter-spacing:-6px;white-space:nowrap}}
.rule{{height:2px;background:{AU};opacity:.6}}
.row{{display:flex;justify-content:space-between;align-items:baseline;padding:30px 0;border-bottom:2px solid rgba(128,128,128,.25);font:500 40px 'Inter Tight'}}
.row b{{font:400 66px 'DM Serif Display';white-space:nowrap}}.row:last-child{{border:0}}
.op{{border:2px solid {AU};border-radius:999px;padding:26px 0;text-align:center;font:500 44px 'Inter Tight'}}
"""
def brand(no, lab='PARANIN DİLİ'): return f'<div class="brand"><span>{lab}</span><span><b>№ {no}</b></span></div>'
def foot(i, n): return ('<div class="foot"><span>@atamertuysaler</span><div style="display:flex;align-items:center;gap:22px"><div class="dots">'
                        + ''.join(f'<i class="{"on" if j == i-1 else ""}"></i>' for j in range(n)) + '</div>'
                        + (f'<span style="font:400 40px Inter Tight;color:{AU}">→</span>' if i < n else '') + '</div></div>')
def slide(th, no, i, n, inner): return f'<div class="s {th}">{brand(no)}{inner}{foot(i, n)}</div>'

KARE = {'balikci_yaka', 'hoodie_oda', 'yakin_notr', 'yakin_gulumseyen'}
def cover(no, n, foto, pos, title, fs=112):
    ph = (f'<div class="a" style="left:100px;width:880px;top:470px;height:880px;background:url({FO}kare/{foto}.jpg) center/cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18%,#000 82%,transparent 100%)"></div>'
          if foto in KARE else f'<div class="a" style="left:0;right:0;top:470px;bottom:0;background:url({FO}{foto}.jpg) {pos}/cover"></div>')
    return (f'<div class="s dk">{ph}'
            f'<div class="a" style="left:0;right:0;top:440px;height:220px;background:linear-gradient({BK},rgba(13,13,13,0))"></div>'
            f'<div class="a" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(13,13,13,0),{BK} 80%)"></div>{brand(no)}'
            f'<div class="a H" style="left:90px;right:90px;top:150px;font-size:{fs}px">{title}</div>'
            f'<div class="a" style="left:90px;right:90px;bottom:70px;display:flex;align-items:center;justify-content:space-between">'
            f'<span style="font:500 24px \'IBM Plex Mono\';letter-spacing:2px;color:{WH}">@atamertuysaler</span>'
            f'<span style="display:flex;align-items:center;gap:18px;background:{AU};color:{BK};font:700 40px \'Inter Tight\';padding:22px 34px;border-radius:999px">Kaydır <span style="font-size:46px">→</span></span></div></div>')
def stmt(th, no, i, n, h, p='', k='', top=400):
    return slide(th, no, i, n, (f'<div class="a K" style="left:90px;top:{top-70}px">{k}</div>' if k else '')
                 + f'<div class="a H" style="left:90px;right:90px;top:{top}px">{h}</div>'
                 + (f'<div class="a P" style="left:90px;right:90px;top:{top+430}px">{p}</div>' if p else ''))
def num(th, no, i, n, k, big, p, fs=300, sub=''):
    return slide(th, no, i, n, f'<div class="a K" style="left:90px;top:360px">{k}</div><div class="a N" style="left:80px;top:430px;font-size:{fs}px">{big}</div>'
                 + f'<div class="a" style="left:90px;right:90px;top:{430+int(fs*0.95)+60}px"><div class="rule"></div><div class="P" style="margin-top:36px;opacity:.85">{p}</div>'
                 + (f'<div class="P" style="margin-top:14px;font-size:32px">{sub}</div>' if sub else '') + '</div>')
def comp(th, no, i, n, k, a_lab, a, b_lab, b, p):
    return slide(th, no, i, n, f'<div class="a K" style="left:90px;top:300px">{k}</div>'
                 f'<div class="a" style="left:90px;right:90px;top:380px"><div class="P" style="font-size:34px">{a_lab}</div><div style="font:400 170px/1 \'DM Serif Display\';margin-top:10px;opacity:.55">{a}</div>'
                 f'<div style="font:400 60px \'Inter Tight\';color:{AU};margin:16px 0">↓</div><div class="P" style="font-size:34px">{b_lab}</div><div style="font:400 170px/1 \'DM Serif Display\';color:{AU};margin-top:10px">{b}</div>'
                 f'<div class="rule" style="margin-top:50px"></div><div class="P" style="margin-top:30px">{p}</div></div>')
def rows(th, no, i, n, k, h, items, top=250):
    return slide(th, no, i, n, f'<div class="a K" style="left:90px;top:{top}px">{k}</div><div class="a H" style="left:90px;right:90px;top:{top+60}px;font-size:84px">{h}</div>'
                 f'<div class="a" style="left:90px;right:90px;top:{top+250}px">' + ''.join(f'<div class="row"><span>{a}</span><b style="{"color:"+AU if g else ""}">{b}</b></div>' for a, b, g in items) + '</div>')
def close(no, n, h, p, foto='yakin_gulumseyen'):
    return (f'<div class="s dk">{brand(no)}<div class="a" style="left:50%;margin-left:-170px;top:240px;width:340px;height:340px;border-radius:50%;border:6px solid {AU};background:url({FO}kare/{foto}.jpg) center/cover"></div>'
            f'<div class="a H" style="left:90px;right:90px;top:650px;text-align:center;font-size:88px">{h}</div>'
            f'<div class="a P" style="left:90px;right:90px;top:1030px;text-align:center">{p}</div>'
            f'<div class="a" style="left:90px;right:90px;bottom:70px;text-align:center;font:500 24px \'IBM Plex Mono\';letter-spacing:2px;color:{AU}">@atamertuysaler · Yatırım tavsiyesi değildir</div></div>')

# ---- rasyo grafiği (gerçek veri, sade)
rws = list(csv.reader(open('/home/claude/paranin-dili/videos/2027-01-rasyo-gumus/gunluk_gc_si.csv')))
mon = {}
for d, g, s in rws:
    try: mon[d[:7]] = float(g) / float(s)
    except: pass
ks = sorted(mon); vals = [mon[k] for k in ks]; med = statistics.median([float(g)/float(s) for d, g, s in rws])
def chart(w=900, h=480, lo=30, hi=130, col=BK):
    y = lambda v: h - (v - lo) / (hi - lo) * h
    pts = ' '.join(f'{i*w/(len(vals)-1):.1f},{y(v):.1f}' for i, v in enumerate(vals))
    yrs = ''.join(f'<text x="{ks.index(f"{yy}-01")*w/(len(vals)-1):.0f}" y="{h+40}" font-size="22" fill="#8a857a" font-family="IBM Plex Mono">{yy}</text>' for yy in (2005, 2010, 2015, 2020, 2025))
    return (f'<svg width="{w}" height="{h+50}" style="overflow:visible"><line x1="0" x2="{w}" y1="{y(85)}" y2="{y(85)}" stroke="{AU}" stroke-width="2"/>'
            f'<text x="{w}" y="{y(85)-14}" text-anchor="end" font-size="22" fill="{AU}" font-family="IBM Plex Mono">85</text>'
            f'<line x1="0" x2="{w}" y1="{y(med)}" y2="{y(med)}" stroke="#8a857a" stroke-width="2" stroke-dasharray="8 10"/>'
            f'<text x="0" y="{y(med)-14}" font-size="22" fill="#8a857a" font-family="IBM Plex Mono">ortanca 68,6</text>'
            f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/><circle cx="{w}" cy="{y(vals[-1])}" r="12" fill="{AU}"/>{yrs}</svg>')

C = {}
n = 8; C['d1'] = [
 cover('01', n, 'nyc_pencere', '63% 30%', 'Yıl bitmeden<br><em>4 para işi.</em>'),
 stmt('lt', '01', 2, n, '1 Ocak\'ta<br>rakamlar<br><em>değişiyor.</em>', 'Bugün yapılan iş, bugünkü fiyattan.'),
 stmt('dk', '01', 3, n, 'Harçlı işini<br><em>Aralık\'ta</em> bitir.', 'Pasaport, ehliyet: Ocak\'ta %27,83\'e kadar zam.', '01 · HARÇ'),
 stmt('lt', '01', 4, n, 'Telefon kaydını<br><em>Ocak\'a</em> bırakma.', 'IMEI kayıt harcı yeni yılda güncelleniyor.', '02 · TELEFON'),
 stmt('dk', '01', 5, n, 'Vadeli hesabının<br><em>yenileme gününe</em><br>bak.', 'Stopaj oranlarının süresi 31 Aralık\'ta doluyor.', '03 · VADE'),
 stmt('lt', '01', 6, n, 'Kart borcun<br>büyüdüyse<br><em>yapılandır.</em>', '48 aya kadar, aylık en fazla %2,94. Son başvuru 17 Mart.', '04 · BORÇ'),
 rows('dk', '01', 7, n, 'ÖZET · KAYDET', '31 Aralık\'a kadar', [('Harçlı işler', '%27,83', 1), ('Telefon kaydı', 'IMEI', 0), ('Vade günü', 'stopaj', 0), ('Kart borcu', '17 Mart', 1)]),
 close('01', n, 'Hangisini<br><em>Ocak\'a bıraktın?</em>', 'Yorumlara yaz. Her hafta bir Para Dosyası.'),
]
n = 8; C['d2'] = [
 cover('02', n, 'hoodie_ofis', 'center 20%', 'Kur bir gecede<br><em>%20</em> artsa?'),
 stmt('lt', '02', 2, n, 'Aynı gece<br>herkes aynı şeyi<br><em>yaşamaz.</em>', 'Kazananı, paranın durduğu yer belirler.'),
 comp('dk', '02', 3, n, 'TL BİRİKİM · 1.000.000 TL', 'Bugün (dolar 51,6)', '19.400 $', 'Kur %20 artarsa', '16.150 $', 'Rakam aynı kalır, dolar karşılığı erir.'),
 stmt('lt', '02', 4, n, 'Faiz bu kaybı<br><em>kapatır mı?</em>', 'Politika faizi ayda yaklaşık %3. Kayıp bir gecede %17.'),
 comp('dk', '02', 5, n, 'DÖVİZE BAĞLI ÖDEME · 1.000 $', 'Bugün', '51.600 TL', 'Kur %20 artarsa', '61.920 TL', 'Döviz kredisi, dolar bazlı kira: aynı gün artar.'),
 stmt('lt', '02', 6, n, 'Kur koruması<br><em>artık yok.</em>', 'KKM bakiyesi Ağustos 2026\'da sıfırlandı (BDDK).'),
 rows('dk', '02', 7, n, 'ÖZET · KAYDET', 'Kur %20 artarsa', [('TL birikim ($)', '−%17', 0), ('TL borç', 'hafifler', 1), ('Dövize bağlı ödeme', '+%20', 0), ('Döviz ve altın (TL)', '+%20', 1)]),
 close('02', n, 'Senin paran<br><em>hangi kutuda?</em>', 'TL, döviz, altın ya da borç: yorumlara yaz.', 'yakin_notr'),
]
n = 9; C['d3'] = [
 cover('03', n, 'balikci_yaka', 'center 16%', 'Ocak\'ta<br><em>6 rakam</em> değişiyor.'),
 num('lt', '03', 2, n, '01 · ASGARİ ÜCRET', '36.521', 'TL net. 2026\'da 28.075,50 TL\'ydi. 1 Ocak\'tan geçerli.', 280),
 num('dk', '03', 3, n, '02 · TRAFİK CEZALARI', '%27,83', '1.000 TL\'lik ceza ≈ 1.278 TL. Bu kalemde indirim yok.', 260),
 num('lt', '03', 4, n, '03 · MTV VE HARÇLAR · BEKLENEN', '%21', 'Kanundaki oran %27,83. Cumhurbaşkanı kararı bekleniyor.', 300, '2026\'da %18,95 uygulanmıştı.'),
 num('dk', '03', 5, n, '04 · MEVDUAT GÜVENCESİ', '1,6 Mn', 'TL\'ye kadar devlet güvencesinde. Şu an 1,2 milyon.', 260),
 num('lt', '03', 6, n, '05 · SSK VE BAĞ-KUR EMEKLİ', '%9,49', '5 aylık enflasyon. Kesin oran 4 Ocak\'ta.', 280),
 num('dk', '03', 7, n, '06 · MEMUR VE MEMUR EMEKLİSİ', '%7,45', '%5 + enflasyon farkı, 5 aylık. Kesin oran 4 Ocak\'ta.', 280),
 rows('lt', '03', 8, n, 'ÖZET · KAYDET', '2027\'nin ilk rakamları', [('Net asgari ücret', '36.521 TL', 1), ('Trafik cezası', '%27,83', 0), ('MTV (beklenen)', '%21', 0), ('Mevduat güvencesi', '1,6 Mn TL', 0), ('Kesin zam oranları', '4 Ocak', 1)], 200),
 close('03', n, 'Hangisi seni<br><em>en çok etkiliyor?</em>', '4 Ocak\'ta kesin rakamlarla yeni dosya.', 'balikci_yaka'),
]
n = 8; C['d4'] = [
 cover('04', n, 'hoodie_oda', 'center 12%', 'Altın,<br>gümüşün <em>86 katı.</em>'),
 stmt('lt', '04', 2, n, 'Bir ons altınla<br>kaç ons <em>gümüş</em><br>alınır?', 'Altın 3.660 $ ÷ gümüş 42,62 $ (24 Aralık).'),
 num('dk', '04', 3, n, 'ALTIN / GÜMÜŞ RASYOSU', '85,9', '2000\'den beri günlerin %89\'unda bundan düşüktü.', 320),
 slide('lt', '04', 4, n, f'<div class="a K" style="left:90px;top:250px">26 YILLIK VERİ</div><div class="a H" style="left:90px;right:90px;top:310px;font-size:84px">Şimdi <em>burada.</em></div><div class="a" style="left:90px;top:560px">{chart()}</div>'),
 num('dk', '04', 5, n, 'RASYO 85 ÜSTÜNDEYKEN', '%72', 'günlerin %72\'sinde gümüş, 1 yıl içinde altını geçti.', 340),
 stmt('lt', '04', 6, n, 'Ama yol<br><em>düz değil.</em>', '2019\'da 85, 2020\'de 126. Gümüş önce %24 düştü.'),
 rows('dk', '04', 7, n, 'SENARYO · TAHMİN DEĞİL', 'Altın 3.660 $ kalırsa', [('Rasyo 105', '34,9 $', 0), ('Rasyo 100', '36,6 $', 0), ('Rasyo 75', '48,8 $', 1), ('Ortanca 68,6', '53,4 $', 1)]),
 close('04', n, 'Altın mı,<br><em>gümüş mü?</em>', 'Yorumlara yaz. Geçmiş getiri geleceği göstermez.', 'hoodie_oda'),
]
n = 7; C['d5'] = [
 cover('05', n, 'olive_studio', 'center 22%', 'Faizinin <em>%17,5</em>\'i<br>senin değil.'),
 stmt('lt', '05', 2, n, 'Banka faizini<br>yatırmadan önce<br><em>vergiyi keser.</em>', 'Buna stopaj deniyor. Hesabına geçen tutar nettir.'),
 num('dk', '05', 3, n, '6 AYA KADAR VADEDE KESİNTİ', '%17,5', '1 yıla kadar %15 · 1 yıldan uzun %10', 320),
 rows('lt', '05', 4, n, 'ÖRNEK HESAP', '100.000 TL, 32 gün, brüt %43', [('Bankanın söylediği', '3.770 TL', 0), ('Kesinti (%17,5)', '−660 TL', 0), ('Eline geçen', '3.110 TL', 1)]),
 stmt('dk', '05', 5, n, 'Oran değişirse<br><em>ne olur?</em>', 'Açık hesabın vadesi dolana kadar eski oran geçerli.'),
 rows('lt', '05', 6, n, 'ÖZET · KAYDET', 'Mevduat vergisi', [('6 aya kadar', '%17,5', 0), ('1 yıla kadar', '%15', 0), ('1 yıldan uzun', '%10', 0), ('%43 brüt → net', '%35,5', 1)]),
 close('05', n, 'Kaydet.<br><em>Vade gününde lazım olacak.</em>', 'Vadeli hesabın kaç günlük? Yorumlara yaz.'),
]
n = 7; C['d6'] = [
 cover('06', n, 'yakin_notr', 'center 10%', 'Kredi faizi <em>%5</em> değil.<br><em>%61.</em>', 108),
 stmt('lt', '06', 2, n, 'Banka krediyi<br><em>aylık</em>, mevduatı<br><em>yıllık</em> söyler.', 'Bu yüzden %5 küçük, %43 büyük görünür.'),
 comp('dk', '06', 3, n, 'İHTİYAÇ KREDİSİ · TCMB ORTALAMASI', 'İlandaki (aylık)', '%5,05', 'Gerçek boyut (yıllık)', '%60,6', 'Aylık oranı 12 ile çarp. Kaba ama yeterli.'),
 rows('lt', '06', 4, n, 'YILLIK ORTALAMA · 4 ARALIK HAFTASI', 'Kredi türlerine göre', [('İhtiyaç', '%60,6', 1), ('Ticari', '%47,9', 0), ('Taşıt', '%47,8', 0), ('Konut', '%41,1', 0), ('Mevduat', '%43,3', 0)], 200),
 num('dk', '06', 5, n, 'BANKANIN ARADAKİ PAYI', '17 puan', 'Mevduata %43,3 veriyor, krediye %60,6 alıyor. Brüt fark.', 230),
 stmt('lt', '06', 6, n, 'Faize değil,<br><em>toplam geri ödemeye</em><br>bak.', 'Faizin üstüne KKDF ve BSMV de var.'),
 close('06', n, 'Kredi çekecek<br><em>arkadaşına gönder.</em>', 'Son teklifte aylık oran kaçtı? Yorumlara yaz.', 'yakin_notr'),
]

# ================= HİKÂYELER (1080x1920) =================
def st(th, inner, lab='KISA BİLGİ'): return f'<div class="s st {th}"><div class="brand" style="top:120px"><span>PARANIN DİLİ</span><span><b>{lab}</b></span></div>{inner}<div class="a" style="left:90px;bottom:170px;font:500 24px \'IBM Plex Mono\';letter-spacing:2px;opacity:.7">@atamertuysaler</div></div>'
def s_promo(no, img, h):
    return st('dk', f'<div class="a H" style="left:90px;right:90px;top:280px;font-size:96px">{h}</div>'
              f'<img src="file://{OUT}/{img}" style="position:absolute;left:170px;top:720px;width:740px;border:2px solid {AU};box-shadow:0 40px 90px rgba(0,0,0,.6)">'
              f'<div class="a" style="left:0;right:0;top:1680px;text-align:center"><span style="background:{AU};color:{BK};font:700 40px \'Inter Tight\';padding:22px 40px;border-radius:999px">Profilde · kaydet</span></div>', f'YENİ DOSYA № {no}')
def s_num(th, k, big, p, fs=300, src=''):
    return st(th, f'<div class="a K" style="left:90px;top:560px">{k}</div><div class="a N" style="left:80px;top:630px;font-size:{fs}px">{big}</div>'
              f'<div class="a" style="left:90px;right:90px;top:{630+int(fs*0.95)+60}px"><div class="rule"></div><div class="P" style="margin-top:36px;opacity:.85">{p}</div>'
              + (f'<div style="margin-top:30px;font:500 22px \'IBM Plex Mono\';letter-spacing:2px;opacity:.55">KAYNAK: {src}</div>' if src else '') + '</div>')
def s_stmt(th, h, p, k=''):
    return st(th, (f'<div class="a K" style="left:90px;top:560px">{k}</div>' if k else '') + f'<div class="a H" style="left:90px;right:90px;top:630px">{h}</div><div class="a P" style="left:90px;right:90px;top:1120px">{p}</div>')
def s_soru(th, h, ops):
    return st(th, f'<div class="a H" style="left:90px;right:90px;top:520px">{h}</div>'
              f'<div class="a" style="left:90px;right:90px;top:960px;display:grid;grid-template-columns:1fr 1fr;gap:22px">' + ''.join(f'<div class="op">{o}</div>' for o in ops) + '</div>'
              f'<div class="a P" style="left:90px;right:90px;top:1300px;text-align:center">Cevabını mesajla yaz.</div>', 'SORU')
def s_rows(th, k, h, items):
    return st(th, f'<div class="a K" style="left:90px;top:520px">{k}</div><div class="a H" style="left:90px;right:90px;top:580px;font-size:88px">{h}</div>'
              f'<div class="a" style="left:90px;right:90px;top:820px">' + ''.join(f'<div class="row"><span>{a}</span><b style="{"color:"+AU if g else ""}">{b}</b></div>' for a, b, g in items) + '</div>')
HS = {
 'h1228a': s_promo('01', 'd1_1.png', '31 Aralık\'tan önce<br><em>4 para işi.</em>'),
 'h1228b': s_num('lt', '1 OCAK\'TAN İTİBAREN', '36.521', 'TL net asgari ücret. Brüt 42.966 TL, artış yaklaşık %30.', 300, 'ÇSGB, 22.12.2026'),
 'h1229a': s_promo('02', 'd2_1.png', 'Kur %20 artsa<br><em>paran ne olur?</em>'),
 'h1229b': s_soru('lt', 'Birikimin<br><em>hangi kutuda?</em>', ['TL', 'Döviz', 'Altın', 'Borç']),
 'h1230a': s_num('dk', 'MEVDUAT GÜVENCESİ · 2027', '1,6 Mn', 'TL\'ye kadar mevduatın devlet güvencesinde. Şu an 1,2 milyon.', 280, 'TMSF 2026/880 · RG 18.12.2026'),
 'h1230b': s_rows('lt', 'YIL BİTMEDEN · SON 2 GÜN', 'Kontrol listesi', [('Harçlı işler', '%27,83', 1), ('Telefon kaydı', 'IMEI', 0), ('Vade günü', 'stopaj', 0), ('Kart borcu', '17 Mart', 1)]),
 'h1231a': s_promo('03', 'd3_1.png', 'Ocak\'ta<br><em>6 rakam</em> değişiyor.'),
 'h1231b': s_num('dk', '2027\'NİN İLK KRİTİK GÜNÜ', '4 Ocak', 'TÜİK Aralık enflasyonunu açıklıyor. Emekli ve memur zammı netleşiyor.', 280, 'TÜİK'),
 'h0101a': s_stmt('lt', 'Bugünden itibaren<br>asgari ücret<br><em>36.521 TL.</em>', '2026\'da 28.075,50 TL\'ydi. Aylık artış 8.445,60 TL.', 'YENİ YIL'),
 'h0101b': s_soru('dk', '2027\'de paranla<br><em>hedefin ne?</em>', ['Biriktirmek', 'Borç kapatmak', 'Yatırım', 'Henüz yok']),
 'h0102a': s_promo('04', 'd4_1.png', 'Altın,<br>gümüşün <em>86 katı.</em>'),
 'h0102b': s_soru('lt', 'Altın mı,<br><em>gümüş mü?</em>', ['Altın', 'Gümüş', 'İkisi de', 'Hiçbiri']),
 'h0103a': st('lt', f'<div class="a K" style="left:90px;top:520px">26 YILLIK VERİ · ALTIN/GÜMÜŞ</div><div class="a H" style="left:90px;right:90px;top:580px;font-size:96px">Rasyo şimdi<br><em>burada.</em></div><div class="a" style="left:90px;top:900px">{chart(900, 560)}</div>'),
 'h0103b': s_num('dk', 'RASYO 85 ÜSTÜNDEYKEN', '%72', 'günlerin %72\'sinde gümüş 1 yılda altını geçti. Ama 2019\'da önce %24 düştü.', 360, '2000–2025 · YATIRIM TAVSİYESİ DEĞİLDİR'),
 'h0104a': s_stmt('dk', 'Bugün<br><em>saat 10:00.</em>', 'TÜİK Aralık enflasyonunu açıklıyor. Emekli ve memur zammı netleşiyor.', 'TAKVİM'),
 'h0104b': s_promo('05', 'd5_1.png', 'Faizinin ne kadarı<br><em>kesiliyor?</em>'),
 'h0105a': s_soru('lt', 'Vadeli hesabın<br><em>kaç günlük?</em>', ['32 gün', '3 ay', '6 ay', '1 yıl+']),
 'h0105b': s_num('dk', '6 AYA KADAR VADEDE KESİNTİ', '%17,5', '1 yıla kadar %15 · 1 yıldan uzun %10', 360, 'CB KARARI'),
 'h0106a': s_promo('06', 'd6_1.png', 'Kredi faizi %5 değil,<br><em>%61.</em>'),
 'h0106b': s_num('lt', 'BANKANIN ARADAKİ PAYI', '17 puan', 'Mevduata %43,3 veriyor, krediye %60,6 alıyor. Brüt fark.', 250, 'TCMB, 4 ARALIK HAFTASI'),
 'h0107a': s_soru('dk', 'Nerede<br><em>oturuyorsun?</em>', ['Kirada', 'Ev kredim var', 'Ev sahibiyim', 'Ailemle']),
 'h0107b': s_rows('lt', 'KREDİ TEKLİFİ ALINCA', '3 şeye bak', [('Aylık oranı 12 ile çarp', '×12', 1), ('KKDF ve BSMV\'yi sor', 'vergi', 0), ('Toplam geri ödemeyi iste', 'Σ', 1)]),
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        async def shoot(blocks, names):
            open(OUT + '/t.html', 'w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + ''.join(blocks) + '</body></html>')
            await pg.goto('file://' + OUT + '/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900)
            for e, nm in zip(await pg.query_selector_all('.s'), names): await e.screenshot(path=f'{OUT}/{nm}.png')
        for k, bl in C.items(): await shoot(bl, [f'{k}_{i+1}' for i in range(len(bl))])
        await shoot(list(HS.values()), list(HS.keys()))
        await b.close()
asyncio.run(main())
