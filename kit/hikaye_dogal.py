import asyncio
from playwright.async_api import async_playwright
X='/home/claude/fonttest/x'
links=''.join(f"<link rel=stylesheet href='file://{X}/fontsource-instrument-sans/package/{w}.css'>" for w in ('600','700'))
CSS="""*{margin:0;padding:0;box-sizing:border-box}body{background:transparent}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Instrument Sans','Noto Color Emoji';}
.tb{position:absolute;left:90px;right:90px;text-align:center;font-weight:700;font-size:50px;line-height:1.5}
.tb span{background:#000;color:#fff;padding:6px 22px;border-radius:14px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.tb.w span{background:#fff;color:#000}
.tb.y span{background:#ffd21f;color:#000}
.bg{position:absolute;inset:0;background-size:cover;background-position:center 30%}
.pill{position:absolute;left:50%;transform:translateX(-50%) rotate(-3deg);background:#fff;color:#000;border-radius:26px;padding:22px 34px;font-weight:700;font-size:44px;box-shadow:0 10px 30px rgba(0,0,0,.35);white-space:nowrap}
.pill b{color:#e5484d}
"""
A=f"""<div class=s><div class=bg style="background-image:url(file:///home/claude/pd_work/kapak/olive.jpg);filter:brightness(.78)"></div>
<div class=tb style="top:150px"><span>1 Ocak'ta pasaport, ehliyet ve telefon kaydı harcı</span></div>
<div class="tb y" style="top:310px;font-size:96px;line-height:1.25"><span>%27,83</span></div>
<div class=tb style="top:470px"><span>zamlanıyor.</span></div>
<div class="tb w" style="top:1180px;font-size:44px"><span>Aralık'ta işlemini yaptıran eski tutarı ödüyor.</span></div>
<div class=tb style="top:1420px;font-size:46px"><span>Senin listende hangisi var? Yanıtla 👇</span></div></div>"""
B=f"""<div class=s>
<div class=tb style="top:200px"><span>Bankanın söylediği faizle hesabına yatan aynı değil.</span></div>
<div class=pill style="top:1500px">bu akşam <b>19.45</b> · profilde</div></div>"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1920})
    for n,h in (('A',A),('B',B)):
      open('t.html','w').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'>{links}<style>{CSS}</style></head><body>{h}</body></html>")
      await pg.goto('file:///home/claude/pd_work/native/t.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
      await pg.locator('.s').screenshot(path=f'{n}.png',omit_background=True)
    await b.close()
asyncio.run(main())
