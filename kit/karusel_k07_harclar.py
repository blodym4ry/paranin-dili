import asyncio, re
src = open('/home/claude/paranin-dili/kit/karusel_premium.py', encoding='utf-8').read()
head = src.split('# ---- rasyo grafiği')[0]
head = re.sub(r"OUT = .*?\n", "OUT = '/home/claude/pd_work/k07/out'; os.makedirs(OUT, exist_ok=True)\n", head, count=1)
exec(head)
NO, n = '07', 7
TARIH = '1 Ocak 2027'
def foot2(i):
    return ('<div class="foot"><span>@atamertuysaler · ' + TARIH + '</span><div style="display:flex;align-items:center;gap:22px"><div class="dots">'
            + ''.join(f'<i class="{"on" if j == i-1 else ""}"></i>' for j in range(n)) + '</div>'
            + (f'<span style="font:400 40px Inter Tight;color:{AU}">→</span>' if i < n else '') + '</div></div>')
def tablo(items, top, not_=''):
    h = (f'<div class="a" style="left:90px;right:90px;top:{top}px">'
         f'<div style="display:flex;font:500 24px IBM Plex Mono;letter-spacing:3px;opacity:.6;padding-bottom:14px;border-bottom:2px solid {AU}">'
         f'<span style="flex:1">KALEM</span><span style="width:230px;text-align:right">2026</span><span style="width:260px;text-align:right;color:{AU};opacity:1">2027</span></div>')
    for a, s, e, *alt in items:
        sub = f'<div style="font:500 26px Inter Tight;opacity:.55;margin-top:4px">{alt[0]}</div>' if alt else ''
        h += (f'<div style="display:flex;align-items:center;padding:30px 0;border-bottom:2px solid rgba(128,128,128,.22)">'
              f'<div style="flex:1;font:600 38px Inter Tight">{a}{sub}</div>'
              f'<div style="width:230px;text-align:right;font:500 36px Inter Tight;opacity:.55">{s}</div>'
              f'<div style="width:260px;text-align:right;font:400 54px DM Serif Display;color:{AU}">{e}</div></div>')
    if not_: h += f'<div style="font:500 28px Inter Tight;opacity:.6;margin-top:26px">{not_}</div>'
    return h + '</div>'
def veri(th, i, k, h, items, not_='', fs=84):
    return (f'<div class="s {th}">{brand(NO)}'
            f'<div class="a K" style="left:90px;top:190px">{k} · {i}/{n}</div>'
            f'<div class="a H" style="left:90px;right:90px;top:250px;font-size:{fs}px">{h}</div>'
            + tablo(items, 560, not_) + foot2(i) + '</div>')
kapak = (f'<div class="s dk">{brand(NO)}'
         f'<div class="a" style="right:90px;top:170px;width:170px;height:170px;border-radius:50%;border:5px solid {AU};background:url({FO}kare/balikci_yaka.jpg) center/cover"></div>'
         f'<div class="a K" style="left:90px;top:200px">VERGİ VE HARÇLAR · {TARIH.upper()}</div>'
         f'<div class="a H" style="left:90px;right:300px;top:262px;font-size:92px">Bugün hepsine<br><em>%27,83</em> zam.</div>'
         + tablo([('10 yıllık pasaport', '13.410', '17.142'), ('B sınıfı ehliyet', '6.755', '8.634'), ('Yurt dışı çıkış', '1.250', '1.590')], 600, 'Harç tutarları, TL. Kaynak: 31 Aralık 2026 Resmî Gazete.')
         + f'<div class="a" style="left:90px;right:90px;bottom:70px;display:flex;align-items:center;justify-content:space-between">'
         f'<span style="font:500 24px IBM Plex Mono;letter-spacing:2px">@atamertuysaler · 1/{n}</span>'
         f'<span style="display:flex;align-items:center;gap:18px;background:{AU};color:{BK};font:700 40px Inter Tight;padding:22px 34px;border-radius:999px">Kaydır <span style="font-size:46px">→</span></span></div></div>')
S = [
 kapak,
 veri('lt', 2, 'PASAPORT', 'Defter bedeli de<br><em>1.727 TL</em> oldu.', [('6 ay', '2.806,50', '3.587,50'), ('1 yıl', '4.103', '5.245'), ('3 yıl', '9.516', '12.164'), ('10 yıl', '13.410', '17.142,50')], 'Harç + defter bedeli birlikte ödenir. 10 yıllık toplam: 18.869,50 TL.'),
 veri('dk', 3, 'EHLİYET', 'B ehliyet, kartla<br><em>10.794 TL</em>.', [('B sınıfı harç', '6.754,60', '8.634,40'), ('A, A1, A2 harç', '2.239,90', '2.863,20'), ('Ehliyet kart bedeli', '1.690', '2.160'), ('Yenileme vakıf payı', '17,80', '22,80')], 'Harç + kart bedeli. Sınav ve kurs ücreti hariç.'),
 veri('lt', 4, 'ARAÇ · MTV', '1.300 cc araçta<br>MTV <em>7.350 TL</em>.', [('1.300 cc\'ye kadar', '5.750', '7.350', '1–3 yaş, en düşük değer dilimi'), ('1.301–1.600 cc', '10.016', '12.803', '1–3 yaş, en düşük değer dilimi')], 'Yıllık tutar, iki taksit. İlk taksitte son gün 1 Şubat.<br>Otomobilde yıllık MTV 758 TL ile 350.784 TL arası. Elektrikli araçta tarifenin %25\'i.'),
 veri('dk', 5, 'TELEFON · KİMLİK', 'Yurt dışı telefon kaydı<br><em>69.358 TL</em>.', [('IMEI kayıt harcı', '54.258', '69.358'), ('Yeni hat iletişim vergisi', '700', '890'), ('Kimlik yenileme', '220', '281'), ('Kayıp kimlik', '440', '562')], fs=80),
 (f'<div class="s lt">{brand(NO)}<div class="a K" style="left:90px;top:190px">KAYDET · 6/{n}</div>'
  f'<div class="a H" style="left:90px;right:90px;top:250px;font-size:92px">Bu zammı<br><em>ödemeyebilirsin.</em></div>'
  f'<div class="a P" style="left:90px;right:90px;top:560px;opacity:.85">Yurt dışı çıkış harcını 2026\'da 1.250 TL\'den ödediysen ve <b>10 Ocak sonuna kadar</b> çıkıyorsan, 340 TL fark istenmiyor.</div>'
  f'<div class="a" style="left:90px;right:90px;top:880px"><div class="rule"></div>'
  f'<div class="K" style="margin-top:34px">HARÇ HİÇ ÖDEMEYENLER</div>'
  f'<div class="P" style="margin-top:18px;font-size:36px;line-height:1.6;opacity:.8">7 yaşından küçük çocuklar · Kimlikle KKTC\'ye gidenler · Yurt dışında oturma izni olanlar</div></div>{foot2(6)}</div>'),
 close(NO, n, 'Sence en çok hangisi<br><em>cebini yakıyor?</em>', 'Yorumlara yaz. Pasaport ya da ehliyet alacak birine gönder.').replace('portre/yakin_gulumseyen.jpg', 'kare/nyc_pencere.jpg'),
]
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        open(OUT + '/t.html', 'w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + ''.join(S) + '</body></html>')
        await pg.goto('file://' + OUT + '/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900)
        for i, e in enumerate(await pg.query_selector_all('.s')): await e.screenshot(path=f'{OUT}/k07_{i+1}.png')
        await b.close()
asyncio.run(main())
