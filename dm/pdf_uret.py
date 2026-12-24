#!/usr/bin/env python3
"""Tek sayfalık DM dosyası üretir. Kullanım: python3 dm/pdf_uret.py dm/icerik/rasyo_gumus.json dm/pdf/rasyo_gumus.pdf"""
import json, sys, asyncio, html
from playwright.async_api import async_playwright
CSS = """@page{size:A4;margin:0}body{margin:0;background:#0e0f12;color:#f2f2f2;font-family:'Instrument Sans','Inter',sans-serif}
.w{padding:56px 60px}.k{color:#ffd21f;font:700 14px/1 sans-serif;letter-spacing:.18em}
h1{font-family:'Saira Condensed','Sofia Sans Extra Condensed',sans-serif;font-size:46px;line-height:1.05;margin:14px 0 8px}
.s{color:#b8bcc6;font-size:15px;margin-bottom:26px}h2{color:#ffd21f;font-size:18px;margin:26px 0 8px}
li{margin:6px 0;font-size:15px;line-height:1.45}table{border-collapse:collapse;width:100%;font-size:15px}
td,th{border-bottom:1px solid #2a2d34;padding:9px 6px;text-align:left}th{color:#ffd21f}
.n{margin-top:30px;font-size:12px;color:#8a8f99;line-height:1.5}.cta{margin-top:24px;background:#ffd21f;color:#111;padding:14px 18px;border-radius:10px;font-weight:700}"""
def render(d):
    e = html.escape
    p = [f"<div class='w'><div class='k'>PARANIN DİLİ · @atamertuysaler</div><h1>{e(d['baslik'])}</h1><div class='s'>{e(d['alt'])}</div>"]
    for b in d['bloklar']:
        p.append(f"<h2>{e(b['baslik'])}</h2>")
        if 'tablo' in b:
            p.append('<table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in b['tablo'][0]) + '</tr>' +
                     ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in b['tablo'][1:]) + '</table>')
        else:
            p.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in b['maddeler']) + '</ul>')
    if d.get('cta'): p.append(f"<div class='cta'>{e(d['cta'])}</div>")
    p.append(f"<div class='n'>{e(d['not'])}<br>Kaynaklar: {e(d['kaynak'])}</div></div>")
    return f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(p)}</body></html>"
async def main(src, out):
    d = json.load(open(src)); import os; h = os.path.abspath(out.replace('.pdf', '.html')); open(h, 'w').write(render(d))
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(); await pg.goto('file://' + h); await pg.pdf(path=out, format='A4', print_background=True); await b.close()
if __name__ == '__main__': asyncio.run(main(sys.argv[1], sys.argv[2]))
