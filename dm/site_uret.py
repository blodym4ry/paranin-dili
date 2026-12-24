#!/usr/bin/env python3
"""dm/icerik/*.json → site/<slug>/index.html (+PDF). Vercel kök dizini: site/  → dosya.atamertuysaler.com/<slug>
Kullanım: python3 dm/site_uret.py   (tüm içerikleri yeniden üretir)"""
import json, os, glob, html, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, 'site')
CSS = """*{box-sizing:border-box}body{margin:0;background:#0e0f12;color:#f2f2f2;font-family:-apple-system,'Segoe UI',Roboto,sans-serif}
.w{max-width:680px;margin:0 auto;padding:28px 20px 60px}.k{color:#ffd21f;font-weight:700;font-size:12px;letter-spacing:.16em}
h1{font-size:30px;line-height:1.12;margin:12px 0 6px}.s{color:#b8bcc6;font-size:15px;margin-bottom:22px}
h2{color:#ffd21f;font-size:17px;margin:26px 0 8px}li{margin:7px 0;line-height:1.45}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{border-bottom:1px solid #2a2d34;padding:9px 6px;text-align:left}th{color:#ffd21f}
.b{display:block;text-align:center;background:#ffd21f;color:#111;font-weight:700;padding:14px;border-radius:12px;text-decoration:none;margin:26px 0 8px}
.n{margin-top:28px;font-size:12px;color:#8a8f99;line-height:1.5}a.ig{color:#ffd21f}"""
def sayfa(d, slug):
    e = html.escape; p = []
    for b in d['bloklar']:
        p.append(f"<h2>{e(b['baslik'])}</h2>")
        if 'tablo' in b:
            p.append('<table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in b['tablo'][0]) + '</tr>' + ''.join(
                '<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in b['tablo'][1:]) + '</table>')
        else:
            p.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in b['maddeler']) + '</ul>')
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['baslik'])} · Atamert Uysaler</title><meta name="robots" content="noindex"><style>{CSS}</style></head><body><div class="w">
<div class="k">PARANIN DİLİ · @atamertuysaler</div><h1>{e(d['baslik'])}</h1><div class="s">{e(d['alt'])}</div>{''.join(p)}
<a class="b" href="{slug}.pdf" download>PDF olarak indir</a>
<div class="n">{e(d['not'])}<br>Kaynaklar: {e(d['kaynak'])}<br><br>Yenileri için Instagram: <a class="ig" href="https://instagram.com/atamertuysaler">@atamertuysaler</a></div>
</div></body></html>"""
os.makedirs(S, exist_ok=True)
for f in glob.glob(os.path.join(R, 'dm/icerik/*.json')):
    slug = os.path.basename(f)[:-5].split('_')[0]  # rasyo_gumus.json → rasyo
    d = json.load(open(f)); o = os.path.join(S, slug); os.makedirs(o, exist_ok=True)
    open(os.path.join(o, 'index.html'), 'w').write(sayfa(d, slug))
    pdf = os.path.join(R, 'dm/pdf', os.path.basename(f)[:-5] + '.pdf')
    if os.path.exists(pdf): shutil.copy(pdf, os.path.join(o, slug + '.pdf'))
    print('ok', slug)
open(os.path.join(S, 'index.html'), 'w').write(
    "<!doctype html><meta charset=utf-8><meta http-equiv=refresh content='0;url=https://instagram.com/atamertuysaler'>")
