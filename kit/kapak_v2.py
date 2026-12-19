#!/usr/bin/env python3
"""Kapak v2 — KURAL (Ata 6 Ara): rakam + en fazla 3 kelime büyük yazı; 3 stil karışık kullanılır.
Kapak v2 — kurumsal/premium seri kapak (Ata 6 Ara 2026: eski emoji+sticker kapaklar "çocuksu").
  python3 kit/kapak_v2.py <stil:terminal|studyo|kart> <cikti.jpg> --foto <kesik.png|foto.png> --ust "BİTCOİN" --rakam "−%58"
        --baslik "Bir uyarı|bir gün" --etiket "KRİPTO" --renk "#e5484d"
Profil ızgarası 3:4 kırpar (y≈240–1680): önemli her şey bu bandın içinde. Emoji/sticker yok."""
import argparse, base64, os, subprocess, tempfile, html

KIT = os.path.dirname(os.path.abspath(__file__))


def b64(p):
    ext = os.path.splitext(p)[1].lstrip('.').replace('jpg', 'jpeg')
    return f"data:image/{ext};base64," + base64.b64encode(open(p, 'rb').read()).decode()


FONTS = open(os.path.join(KIT, 'fonts.css'), encoding='utf-8').read().replace('url(fonts/', 'url(file://' + KIT + '/fonts/')

BASE = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>__F__
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'Inter Tight';color:#fff;position:relative}
.brand{position:absolute;left:84px;right:84px;top:262px;display:flex;justify-content:space-between;align-items:center;font:500 26px 'IBM Plex Mono';letter-spacing:.22em;color:rgba(255,255,255,.72)}
.brand b{color:#fff;font-weight:700}
.tag{border:1.5px solid var(--a);color:var(--a);padding:8px 18px;border-radius:999px;letter-spacing:.18em}
__CSS__</style></head><body style="--a:__A__">__BODY__</body></html>"""

CSS = {
'terminal': """
body{background:#080b10}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:90px 90px}
.glow{position:absolute;left:-200px;right:-200px;top:820px;height:900px;background:radial-gradient(closest-side,color-mix(in srgb,var(--a) 28%,transparent),transparent)}
svg.chart{position:absolute;left:0;top:980px;width:1080px;height:520px;opacity:.5}
.rule{position:absolute;left:84px;top:330px;width:120px;height:4px;background:var(--a)}
.ust{display:none}
.rakam{position:absolute;left:74px;top:380px;font:900 250px/1 'Inter Tight';letter-spacing:-.045em;color:var(--a)}
.baslik{position:absolute;left:84px;top:650px;width:920px;font:900 118px/.98 'Inter Tight';letter-spacing:-.02em;text-transform:uppercase;z-index:3;text-shadow:0 6px 30px rgba(0,0,0,.7)}
.foto{position:absolute;left:50%;transform:translateX(-30%);bottom:200px;height:1080px;filter:saturate(.85) contrast(1.05);-webkit-mask-image:linear-gradient(#000 70%,transparent 96%)}
.alt{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,#080b10 70%)}
.imza{position:absolute;left:84px;bottom:262px;font:500 26px 'IBM Plex Mono';letter-spacing:.2em;color:rgba(255,255,255,.6)}
""",
'studyo': """
body{background:#000}
.bg{position:absolute;inset:0;background-size:cover;background-position:50% 30%;filter:saturate(.8) contrast(1.08) brightness(.82)}
.v1{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.88) 0%,rgba(0,0,0,.35) 34%,rgba(0,0,0,.05) 52%,rgba(0,0,0,.75) 78%,#000 100%)}
.v2{position:absolute;inset:0;background:radial-gradient(120% 60% at 50% 40%,transparent 40%,rgba(0,0,0,.55))}
.ust{display:none}
.rakam{position:absolute;left:72px;top:360px;font:900 270px/1 'Inter Tight';letter-spacing:-.045em;text-shadow:0 10px 60px rgba(0,0,0,.5)}
.baslik{position:absolute;left:84px;right:60px;top:1300px;font:400 132px/.98 'DM Serif Display';letter-spacing:-.015em}
.baslik i{color:var(--a)}
.cizgi{position:absolute;left:84px;top:1265px;width:90px;height:4px;background:var(--a)}
.imza{position:absolute;left:84px;bottom:262px;font:500 24px 'IBM Plex Mono';letter-spacing:.2em;color:rgba(255,255,255,.55)}
""",
'kart': """
body{background:radial-gradient(120% 80% at 30% 20%,color-mix(in srgb,var(--a) 22%,#0a0d12),#06080b 70%)}
.noise{position:absolute;inset:0;opacity:.06;background-image:repeating-radial-gradient(circle at 0 0,#fff 0 1px,transparent 1px 3px)}
.card{position:absolute;left:84px;right:84px;top:340px;height:600px;border-radius:44px;background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.03));border:1.5px solid rgba(255,255,255,.16);box-shadow:0 40px 120px rgba(0,0,0,.45);overflow:hidden}
.card .k{display:none;position:absolute;left:56px;top:50px;font:500 30px 'IBM Plex Mono';letter-spacing:.2em;color:rgba(255,255,255,.7)}
.card .r{position:absolute;left:48px;top:100px;font:900 250px/1 'Inter Tight';letter-spacing:-.045em;color:var(--a)}
.card svg{position:absolute;left:0;bottom:0;width:100%;height:230px}
.baslik{position:absolute;left:84px;width:560px;top:1000px;text-shadow:0 6px 30px rgba(0,0,0,.6);font:900 116px/.98 'Inter Tight';letter-spacing:-.02em;text-transform:uppercase}
.foto{position:absolute;left:50%;transform:translateX(-18%);bottom:200px;height:900px;filter:saturate(.9);-webkit-mask-image:linear-gradient(#000 72%,transparent 96%)}
.imza{position:absolute;left:84px;bottom:262px;font:500 26px 'IBM Plex Mono';letter-spacing:.2em;color:rgba(255,255,255,.6)}
"""}

CHART_DOWN = '<polyline fill="none" stroke="var(--a)" stroke-width="6" points="0,80 120,60 220,120 320,100 420,180 520,160 620,260 720,300 820,280 920,400 1080,470"/>'


def body(st, a):
    b, r, u, t, e = (html.escape(x) for x in (a.baslik, a.rakam, a.ust, a.etiket, a.etiket))
    lines = b.split('|')
    brand = f'<div class="brand"><span><b>PARANIN DİLİ</b></span><span class="tag">{t}</span></div>'
    img = b64(a.foto)
    if st == 'terminal':
        return (f'<div class="grid"></div><div class="glow"></div><svg class="chart" viewBox="0 0 1080 520">{CHART_DOWN}</svg>'
                f'<img class="foto" src="{img}"><div class="alt"></div>{brand}<div class="rule"></div>'
                f'<div class="ust">{u}</div><div class="rakam">{r}</div><div class="baslik">{"<br>".join(lines)}</div>'
                f'<div class="imza">@ATAMERTUYSALER</div>')
    if st == 'studyo':
        bl = lines[:-1] + [f'<i>{lines[-1]}</i>'] if len(lines) > 1 else lines
        return (f'<div class="bg" style="background-image:url({img})"></div><div class="v1"></div><div class="v2"></div>{brand}'
                f'<div class="ust">{u}</div><div class="rakam">{r}</div><div class="cizgi"></div>'
                f'<div class="baslik">{"<br>".join(bl)}</div><div class="imza">@ATAMERTUYSALER</div>')
    return (f'<div class="noise"></div>{brand}<div class="card"><div class="k">{u}</div><div class="r">{r}</div>'
            f'<svg viewBox="0 0 1080 230" preserveAspectRatio="none"><polyline fill="none" stroke="var(--a)" stroke-width="5" opacity=".8" '
            f'points="0,40 140,60 260,30 380,90 500,80 620,140 740,130 860,190 1080,210"/></svg></div>'
            f'<img class="foto" src="{img}"><div class="baslik">{"<br>".join(lines)}</div><div class="imza">@ATAMERTUYSALER</div>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('stil', choices=CSS); ap.add_argument('cikti')
    for k in ('foto', 'ust', 'rakam', 'baslik', 'etiket'): ap.add_argument('--' + k, required=True)
    ap.add_argument('--renk', default='#e7b84a')
    ap.add_argument('--bpx', type=int, default=0, help='başlık punto (taşma/yüzle çakışma için küçült)')
    ap.add_argument('--rpx', type=int, default=0, help='rakam punto')
    a = ap.parse_args()
    ek = (f'.baslik{{font-size:{a.bpx}px!important}}' if a.bpx else '') + (f'.rakam,.card .r{{font-size:{a.rpx}px!important;white-space:nowrap}}' if a.rpx else '')
    doc = BASE.replace('__F__', FONTS).replace('__CSS__', CSS[a.stil] + ek).replace('__A__', a.renk).replace('__BODY__', body(a.stil, a))
    tmp = tempfile.mkdtemp(); h = os.path.join(tmp, 'k.html'); open(h, 'w', encoding='utf-8').write(doc)
    png = os.path.join(tmp, 'k.png')
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});"
          f"await p.goto('file://{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{png}'}});await b.close()}})()")
    subprocess.run(['node', '-e', js], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-q:v', '2', a.cikti], check=True)
    print(a.cikti)


if __name__ == '__main__':
    main()
