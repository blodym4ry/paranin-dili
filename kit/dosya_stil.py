import asyncio,os
from playwright.async_api import async_playwright
X='/home/claude/fonttest/x'; D='/home/claude/pd_work/dosya'; F='file://'
links=''.join(f"<link rel=stylesheet href='file://{X}/fontsource-{p}/package/{w}.css'>" for p,w in [('saira-condensed','500'),('saira-condensed','700'),('saira-condensed','800'),('instrument-sans','400'),('instrument-sans','500'),('instrument-sans','600'),('instrument-sans','700')])
Y='#ffd21f'
CSS=f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000}}
.s{{position:relative;overflow:hidden;width:1080px;height:1350px;background:#0e0f12;color:#f3f1ea;font-family:'Instrument Sans';}}
.st{{height:1920px}}
.s:before{{content:'';position:absolute;inset:0;background:url({F}{D}/grain.png);opacity:.9;pointer-events:none;z-index:5}}
.rule{{position:absolute;left:0;top:0;bottom:0;width:14px;background:{Y}}}
.meta{{position:absolute;top:58px;left:76px;right:64px;display:flex;justify-content:space-between;font-family:'Saira Condensed';font-weight:700;font-size:30px;letter-spacing:4px;color:#9a978d}}
.meta b{{color:{Y};font-weight:800}}
.hd{{font-family:'Saira Condensed';font-weight:800;text-transform:uppercase;line-height:1.02;letter-spacing:-.5px}}
.mk{{position:relative;display:inline-block;color:#0e0f12;padding:0 14px;z-index:1}}
.mk svg{{position:absolute;left:-6px;top:-16%;width:calc(100% + 12px);height:120%;z-index:-1}}
.stamp{{position:absolute;font-family:'Saira Condensed';font-weight:800;text-transform:uppercase;color:#ff5a4e;border:5px solid #ff5a4e;outline:2px solid #ff5a4e;outline-offset:6px;padding:10px 22px;font-size:40px;letter-spacing:2px;transform:rotate(-7deg);opacity:.92}}
.foot{{position:absolute;left:76px;right:64px;bottom:52px;display:flex;align-items:center;gap:18px;font-family:'Saira Condensed';font-weight:700;font-size:28px;letter-spacing:2px;color:#9a978d}}
.bar{{flex:1;display:flex;gap:8px}}.bar i{{flex:1;height:6px;background:#2a2b30;border-radius:3px}}.bar i.on{{background:{Y}}}
.big{{position:absolute;left:60px;top:130px;font-family:'Saira Condensed';font-weight:800;font-size:520px;line-height:.8;color:transparent;-webkit-text-stroke:5px {Y};opacity:.95}}
.it{{position:absolute;left:76px;right:70px;top:640px}}
.it h2{{font-family:'Saira Condensed';font-weight:800;font-size:78px;line-height:1.04;text-transform:uppercase}}
.it p{{font-size:38px;line-height:1.42;color:#cfccc3;margin-top:26px}}
.duo{{display:flex;gap:18px;margin-top:34px}}.duo div{{flex:1;border-radius:18px;padding:22px 24px;font-size:31px;line-height:1.35}}
.duo .k{{background:#1d1f24;border:2px solid #34363c}}.duo .y{{background:{Y};color:#0e0f12;font-weight:600}}
.duo small{{display:block;font-family:'Saira Condensed';font-weight:800;font-size:26px;letter-spacing:3px;margin-bottom:8px;opacity:.75}}
.src{{position:absolute;right:70px;top:610px;font-family:'Saira Condensed';font-weight:700;font-size:26px;letter-spacing:2px;color:#6d6b64;transform-origin:right top}}
"""
def marker(w='100%'): return '<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M6 22 C90 8 220 14 394 6 L398 70 C300 86 160 96 10 92 Z" fill="'+Y+'"/></svg>'
def mk(t): return f'<span class="mk">{marker()}{t}</span>'
def foot(i,n,txt='@atamertuysaler'): return f'<div class="foot"><span>{txt}</span><div class="bar">'+''.join(f'<i class="{"on" if j<i else ""}"></i>' for j in range(n))+f'</div><span>{i}/{n}</span></div>'
META='<div class="meta"><span>PARA DOSYASI <b>№ 01</b></span><span>PARANIN DİLİ</span></div>'
N=6
def item(no,h,p,k,y,src,i):
    return f'<div class="s"><div class="rule"></div>{META}<div class="big">{no}</div><div class="src">KAYNAK: {src}</div><div class="it"><h2>{h}</h2><p>{p}</p><div class="duo"><div class="k"><small>KAÇIRIRSAN</small>{k}</div><div class="y"><small>ŞİMDİ YAPARSAN</small>{y}</div></div></div>{foot(i,N)}</div>'
K=[
f'''<div class="s"><div class="rule"></div>{META}
<div style="position:absolute;right:0;top:360px;width:640px;height:990px;z-index:1;background:url({F}{D}/t7.jpg) center 18%/cover;-webkit-mask-image:linear-gradient(to right,transparent 0,#000 38%),linear-gradient(to bottom,transparent 0,#000 22%);-webkit-mask-composite:source-in;mask-composite:intersect;filter:saturate(.95) contrast(1.03)"></div>
<div class="hd" style="position:absolute;left:76px;top:190px;font-size:138px;z-index:2">YIL<br>BİTMEDEN<br>{mk('4 PARA')}<br>{mk('İŞİ')}</div>
<div style="position:absolute;left:76px;top:860px;width:440px;font-size:38px;line-height:1.4;color:#d6d3ca;z-index:2">31 Aralık'tan sonra hepsi daha pahalı ya da daha zor.</div>
<div class="stamp" style="left:70px;top:1060px;z-index:3">31 ARALIK'A 4 GÜN</div>
<div style="position:absolute;right:64px;top:150px;font-family:'Saira Condensed';font-weight:700;font-size:30px;letter-spacing:3px;color:{Y};z-index:3">KAYDIR →</div>
{foot(1,N)}</div>''',
item('1',"Harç ödeyeceğin işi Aralık'ta bitir","Pasaport, ehliyet gibi harçlar 1 Ocak'ta yeniden değerleme oranı kadar artıyor.","Ocak'ta <b>%27,83</b> daha fazla harç","Bugünkü tutarı ödersin","RESMÎ GAZETE",2),
item('2',"Telefon kaydını Ocak'a bırakma","Yurt dışından getirdiğin telefonun IMEI kayıt harcı da aynı oranla artıyor.","Harç binlerce lira yükseliyor","31 Aralık'a kadar eski tutar","RESMÎ GAZETE",3),
item('3',"Vadeli hesabının yenileme gününe bak","Mevduat vergisi (stopaj) oranlarının süresi 31 Aralık'ta doluyor. Vadesi yenilenen hesaba o günkü karar uygulanır.","Yeni oranı sonradan öğrenirsin","Bugün: 6 aya kadar <b>%17,5</b>, 1 yıla kadar <b>%15</b>","CB KARARI 11444",4),
item('4',"Kart borcun büyüdüyse yapılandırmaya bak","Borç 48 aya kadar bölünebiliyor, aylık faiz en fazla %2,94. Başvurmazsan uygulanmıyor.","Kart faizi işlemeye devam eder","Son başvuru <b>17 Mart 2027</b>","BDDK 11619",5),
f'''<div class="s"><div class="rule"></div>{META}
<div style="position:absolute;left:0;right:0;bottom:190px;height:640px;z-index:1;background:url({F}{D}/t8.jpg) center 30%/62% auto no-repeat;-webkit-mask-image:radial-gradient(ellipse 42% 62% at 50% 58%,#000 60%,transparent 100%)"></div>
<div style="position:absolute;inset:auto 0 0 0;height:420px;background:linear-gradient(transparent,#0e0f12 75%);z-index:2"></div>
<div class="hd" style="position:absolute;left:76px;right:70px;top:150px;font-size:96px;z-index:3">Bu dosyayı kaydet.<br>{mk('Sıradakini')}<br>sen seç.</div>
<div style="position:absolute;left:76px;right:70px;top:500px;font-size:38px;line-height:1.42;color:#d6d3ca;z-index:3">Her hafta bir para dosyası: seni ilgilendiren karar, rakamıyla. Bir sonraki dosyanın konusunu yorumlara yaz.</div>
<div style="position:absolute;left:76px;right:70px;bottom:120px;display:flex;align-items:center;justify-content:space-between;z-index:3"><div style="font-family:'Saira Condensed';font-weight:800;font-size:58px;text-transform:uppercase;line-height:1">Takip et,<br><span style="color:{Y}">dosyayı kaçırma</span></div><div style="background:{Y};color:#0e0f12;font-weight:700;font-size:32px;padding:18px 28px;border-radius:40px">@atamertuysaler</div></div>
</div>''']
# hikaye: yeni dosya duyurusu
H=f'''<div class="s st"><div class="rule"></div><div class="meta" style="top:120px"><span>PARANIN DİLİ</span><span>YENİ <b>DOSYA</b></span></div>
<div class="hd" style="position:absolute;left:76px;right:70px;top:250px;font-size:128px">31 ARALIK'TAN<br>ÖNCE {mk('YAPMAN')}<br>{mk('GEREKEN 4 İŞ')}</div>
<img src="{F}{D}/out/k_1.png" style="position:absolute;left:200px;top:780px;width:640px;border-radius:22px;transform:rotate(-4deg);box-shadow:0 40px 90px rgba(0,0,0,.6);z-index:2">
<div class="stamp" style="right:110px;top:720px;z-index:3;font-size:46px">PROFİLDE</div>
<div style="position:absolute;left:0;right:0;bottom:150px;text-align:center;font-family:'Saira Condensed';font-weight:800;font-size:54px;text-transform:uppercase;z-index:3">Kaydet, Aralık bitmeden aç</div></div>'''
async def main():
    os.makedirs(D+'/out',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1920})
        async def shoot(blocks,names):
            open(D+'/t.html','w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'>{links}<style>{CSS}</style></head><body>"+''.join(blocks)+'</body></html>')
            await pg.goto(F+D+'/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
            for e,n in zip(await pg.query_selector_all('.s'),names): await e.screenshot(path=f'{D}/out/{n}.png')
        await shoot(K,[f'k_{i+1}' for i in range(len(K))]); await shoot([H],['h27a_dosya']); await b.close()
asyncio.run(main())
