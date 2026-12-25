#!/usr/bin/env python3
"""24/72 saat analizi: Metricool reels verisinden (IGRE02,IGRE06,IGRE23,IGRE11,IGRE24,IGRE26,IGRE30 sırasıyla) her deneme için karar.
Kullanım: python3 tools/deneme_karar.py metricool.json  → tablo + karar; kanca verisini tools/kanca_veri.tsv'ye ekler (puan aracını yeniden ayarlamak için).
Kararlar (kendi verimiz: geçme <%45 → patlama ihtimali yüksek, >%58 → hiç patlamadı):
  ÖLÇEKLE: izlenme ≥10.000 veya geçme <%45 → aynı gövdeden yeni tarifle 2 varyant + profile paylaş adayı
  BEKLE:   geçme %45–55 ve izleme süresi ≥%40 → 72. saatte tekrar bak
  DURDUR:  geçme >%55 → o gövdeden varyant yok; kancayı kural dışı say, nedenini log'a yaz
"""
import json, sys, os, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(sys.argv[1])); rows = d['rows']
out = []
for r in rows:
    t, url, v, reach, aw, dur, sk = (r + [None] * 7)[:7]
    v = int(float(v or 0)); sk = float(sk) if sk not in (None, '') else None; aw = float(aw or 0)
    if sk is None: k = 'VERİ YOK'
    elif v >= 10000 or sk < 45: k = 'ÖLÇEKLE'
    elif sk <= 55: k = 'BEKLE'
    else: k = 'DURDUR'
    out.append((t[:12], url.split('/')[-2], v, sk, round(aw, 1), k))
for o in sorted(out): print(f'{o[0]}  {o[1]}  izlenme {o[2]:>7}  geçme {o[3] if o[3] is not None else "-":>5}  izleme {o[4]:>5} sn  → {o[5]}')
with open(os.path.join(R, 'tools/kanca_veri.tsv'), 'a', encoding='utf-8') as f:
    for o in out: f.write('\t'.join(map(str, o)) + '\n')
