#!/usr/bin/env python3
"""Dashboard verisini üretir: dashboard/data/*.tsv|txt|json -> dashboard/data.js
  python3 tools/dashboard_data.py
Viral skor (0-100) = 40*min(çarpan/5,1) + 30*clamp((3sn tutma-40)/30) + 30*min(paylaşım_binde/5,1)
çarpan = izlenme / aynı türün (ana ya da deneme) son 30 gün medyanı."""
import json, os, re, statistics, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dashboard')
D = os.path.join(R, 'data')

def slot(ts):  # UTC saat -> İstanbul yayın slotu
    h = int(ts[8:10]) + 3
    return {19: 'ana 19:45', 21: 'deneme 21:45', 22: 'deneme 22:45', 23: 'deneme 23:45'}.get(h, f'{h}:xx')

hooks = dict(l.rstrip('\n').split('\t', 1) for l in open(os.path.join(D, 'ig_hooks.tsv'), encoding='utf-8') if '\t' in l)
rows = []
lines = open(os.path.join(D, 'ig_metrics.tsv'), encoding='utf-8').read().strip().split('\n')
hdr = lines[0].split('\t')
for l in lines[1:]:
    r = dict(zip(hdr, l.split('\t')))
    for k in ('views', 'reach', 'shares', 'saves', 'comments', 'likes'): r[k] = int(r[k])
    for k in ('awt', 'hold'): r[k] = float(r[k])
    r['slot'] = slot(r['ts']); r['tur'] = 'ana' if r['slot'].startswith('ana') else 'deneme'
    r['tarih'] = f"{r['ts'][:4]}-{r['ts'][4:6]}-{r['ts'][6:8]}"
    r['hook'] = hooks.get(r['id'], '')
    r['url'] = f"https://www.instagram.com/reel/{r['id']}/"
    r['duplicate'] = r['tur'] == 'deneme' and r['views'] < 200
    rows.append(r)
for tur in ('ana', 'deneme'):
    base = [r['views'] for r in rows if r['tur'] == tur and not r['duplicate']]
    med = statistics.median(base) if base else 1
    for r in rows:
        if r['tur'] != tur: continue
        r['medyan'] = med
        r['carpan'] = round(r['views'] / med, 2) if med else 0
        spk = r['shares'] / r['reach'] * 1000 if r['reach'] else 0
        r['paylasim_binde'] = round(spk, 2)
        hold = max(0, min(1, (r['hold'] - 40) / 30)) if r['views'] else 0
        r['skor'] = round(40 * min(r['carpan'] / 5, 1) + 30 * hold + 30 * min(spk / 5, 1))

# rakipler
rak, acct, fol = [], None, ''
for l in open(os.path.join(D, 'rakip_raw.txt'), encoding='utf-8'):
    l = l.strip()
    if l.startswith('## '):
        p = [x.strip() for x in l[3:].split('|')]; acct, fol = p[0], p[1] if len(p) > 1 else ''; continue
    m = re.match(r'([\d.,]+)(Mn|B|K)?\s', l)
    if not l or not m: continue
    if acct == 'abdulkadrgenc':
        if 'pinned' in l or 'deneme' in l: continue
        v = l.split(' ‖')[0].replace(',', '.'); mult = 1e6 if 'Mn' in v else 1e3 if 'B' in v else 1
        val = float(re.sub(r'[^\d.]', '', v)) * mult; metr = 'izlenme'
        txt = re.sub(r'^.*?\d{4}-\d\d-\d\d ', '', l)
    else:
        s = m.group(1).replace(',', '').replace('.', ''); val = float(s) * ({'K': 1e3, 'B': 1e3}.get(m.group(2), 1)); metr = 'beğeni'
        txt = re.sub(r'^\S+\s+\S+\s+\S+\s', '', l)
    dm = re.search(r'(\d\d)-(\d\d)', l)
    rak.append({'hesap': acct, 'takipci': fol, 'deger': int(val), 'metrik': metr, 'tarih': dm.group(0) if dm else '', 'kanca': txt})
for a in {x['hesap'] for x in rak}:
    vs = [x['deger'] for x in rak if x['hesap'] == a]; med = statistics.median(vs)
    for x in rak:
        if x['hesap'] == a: x['medyan'] = int(med); x['carpan'] = round(x['deger'] / med, 1) if med else 0
rak.sort(key=lambda x: -x['carpan'])

plan = json.load(open(os.path.join(D, 'plan.json'), encoding='utf-8'))
strateji = json.load(open(os.path.join(D, 'strateji.json'), encoding='utf-8'))
out = {'olusturma': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'reels': rows, 'rakip': rak, 'plan': plan, 'strateji': strateji}
open(os.path.join(R, 'data.js'), 'w', encoding='utf-8').write('window.PD = ' + json.dumps(out, ensure_ascii=False) + ';\n')
dup = [r for r in rows if r['duplicate']]
print('reels', len(rows), 'duplicate deneme', len(dup), 'rakip', len(rak), 'plan', len(plan.get('gunler', [])))
