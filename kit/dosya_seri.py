# Para Dosyası serisi: № 02 (devalüasyon) ve № 03 (Ocak değişiklikleri). Stil: kit/dosya_stil.py ile aynı.
import asyncio, os, sys
src = open('/home/claude/paranin-dili/kit/dosya_stil.py').read().split('def marker')[0]
exec(src)  # links, Y, CSS, D, F, X
OUT = D + '/out2'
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

# ---------- № 02: Devalüasyon (29 Ara) ----------
N2 = 8
K2 = [
 cover('02', f"KUR BİR<br>GECEDE %20<br>ARTSA {mk('PARAN')}<br>{mk('NE OLUR?')}",
       "6 durum, rakamıyla. Kendi kutunu bul.", "KAYDET, LAZIM OLUR", 't1.jpg', N2, 124),
 item('02','1',"TL birikimin faizdeyse","Rakam aynı kalır, dolar karşılığı erir. Örnek: dolar 51 TL iken.",
      "BUGÜN","1.000.000 TL ≈ <b>19.600 $</b>","KUR +%20 OLURSA","Yine 1.000.000 TL ≈ <b>16.300 $</b>","DOLAR/TL 11 ARA",2,N2),
 item('02','2',"Faiz bu kaybı kapatır mı?","Politika faizi yıllık %36. Bu, ayda yaklaşık %3 eder.",
      "BİR GECEDE","Dolar bazında <b>-%17</b>","FAİZLE","Kapatması <b>aylar</b> sürer","TCMB PPK 10 ARA",3,N2),
 item('02','3',"TL borcun varsa","Borç rakamı sabit kalır. Gelirin kurla birlikte artarsa yükü hafifler.",
      "BUGÜN","100.000 TL borç","KUR +%20 OLURSA","Yine 100.000 TL, enflasyonla erir","MEKANİZMA",4,N2),
 item('02','4',"Dövize bağlı borç ya da ödeme","Döviz kredisi, dolar bazlı kira ya da taksit: TL karşılığı aynı gün artar.",
      "BUGÜN","1.000 $ = <b>51.000 TL</b>","KUR +%20 OLURSA","1.000 $ = <b>61.200 TL</b>","MEKANİZMA",5,N2),
 item('02','5',"Maaşın","Bordrodaki rakam değişmez. İthal ürün, akaryakıt ve elektronik hızla pahalanır.",
      "AYNI KALAN","Maaşın TL rakamı","PAHALANAN","Telefon, benzin, ithal ne varsa","MEKANİZMA",6,N2),
 item('02','6',"Kur koruması artık yok","2021'de kur farkını devlet ödüyordu. O sistem tamamen kapandı.",
      "2021–2026","Kur korumalı mevduat","AĞUSTOS 2026","Bakiye <b>0 TL</b>, sistem kapandı","BDDK BÜLTEN",7,N2),
 last('02', f"Bu dosyayı kaydet.<br>{mk('Paran hangi')}<br>{mk('kutuda?')}",
      "Yorumlara yaz: TL, döviz, altın ya da borç. Bu tahmin değil, mekanizma. Yatırım tavsiyesi değildir.",
      "@atamertuysaler", N2),
]

# ---------- № 03: Ocak'ta değişenler (31 Ara) ----------
N3 = 7
K3 = [
 cover('03', f"OCAK'TA<br>{mk('5 RAKAM')}<br>DEĞİŞİYOR",
       "Cebine dokunan beşi, tarihi ve kaynağıyla.", "YARIN BAŞLIYOR", 't8.jpg', N3, 140),
 item('03','1',"Harç ve cezalar %27,83 artıyor","Pasaport, ehliyet, IMEI kaydı, trafik cezaları yeniden değerleme oranıyla güncelleniyor.",
      "2026'DA","<b>1.000 TL</b> olan bir harç","2027'DE","Yaklaşık <b>1.278 TL</b>","VUK TEBLİĞ 599",2,N3),
 item('03','2',"MTV ilk taksiti Ocak'ta","Artış %27,83 bekleniyor. Cumhurbaşkanı farklı oran belirleyebilir; 2026'da %18,95'te tutulmuştu.",
      "BEKLENEN ARTIŞ","<b>%27,83</b> (kesin değil)","1. TAKSİT SON GÜN","<b>1 Şubat 2027</b>","GİB / MTV KANUNU",3,N3),
 item('03','3',"Mevduat güvencesi yükseliyor","Bir bankadaki mevduatının devlet güvencesindeki kısmı 2027 başından itibaren artıyor.",
      "ŞU AN","<b>1.200.000 TL</b>","2027 BAŞINDAN","<b>1.600.000 TL</b>","TMSF 2026/880, RG 18 ARA",4,N3),
 item('03','4',"SSK ve Bağ-Kur emekli zammı","Ocak zammı 6 aylık enflasyon kadar. 5 ayın toplamı belli, son ay 4 Ocak'ta açıklanacak.",
      "5 AYLIK","<b>%9,49</b>","KESİN ORAN","<b>4 Ocak 2027</b>","TÜİK",5,N3),
 item('03','5',"Memur ve memur emeklisi","Ocak'ta toplu sözleşme %5 ve enflasyon farkı birlikte uygulanıyor.",
      "5 AYLIK TOPLAM","<b>%7,45</b> (%5 + fark)","KESİN ORAN","<b>4 Ocak 2027</b>","TÜİK / KAMU HAKEM",6,N3),
 last('03', f"Hangisi seni<br>{mk('en çok')}<br>etkiliyor?",
      "Numarasını yorumlara yaz. 4 Ocak'ta kesin rakamlar gelince bir sonraki dosyada hesaplıyoruz.",
      "@atamertuysaler", N3, 't1.jpg'),
]

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = await b.new_page(viewport={'width':1080,'height':1920})
        async def shoot(blocks, names):
            open(D+'/t2.html','w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'>{links}<style>{CSS}</style></head><body>"+''.join(blocks)+'</body></html>')
            await pg.goto(F+D+'/t2.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
            for e, n in zip(await pg.query_selector_all('.s'), names): await e.screenshot(path=f'{OUT}/{n}.png')
        await shoot(K2, [f'd2_{i+1}' for i in range(len(K2))])
        await shoot(K3, [f'd3_{i+1}' for i in range(len(K3))])
        await b.close()
asyncio.run(main())
