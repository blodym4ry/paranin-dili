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

# ---- videolar + tüm varyantlar (Ata 7 Ara: "dashboardda her videonun tüm varyasyonlarını görebileyim")
import subprocess
RAW = 'https://raw.githubusercontent.com/blodym4ry/paranin-dili/main/'
files = subprocess.check_output(['git', '-C', os.path.dirname(R), 'ls-tree', '-r', '--name-only', 'HEAD', 'public'], text=True).split()
mp4 = [f[7:-4] for f in files if f.endswith('.mp4')]
covers = {f[14:-4] for f in files if f.startswith('public/covers/') and f.endswith('.jpg')}
aralik = {}
for l in open(os.path.join(os.path.dirname(R), 'videos', '_aralik_plan.md'), encoding='utf-8'):
    m = re.match(r'\| (\d+) Ara \| ([^ |]+) \|', l)
    if m: aralik[f'2026-12-{int(m.group(1)):02d}'] = m.group(2)
man = json.load(open(os.path.join(D, 'varyantlar.json'), encoding='utf-8'))
TUR = {'v2': 'Deneme · farklı kanca (v2)', 'v3': 'Deneme · farklı paket (v3)', '_v2': 'Deneme · 21:45 kanca', '_hz': 'Deneme · 22:45 hızlı kurgu',
       'hizli': 'Hızlı kurgu', 'anim': 'Animasyon', 'remix': 'Remix'}
vids = {}
tarihler = {}
def add(base, key, tur):
    vids.setdefault(base, []).append({'yol': key, 'tur': tur})
for k in mp4:
    if k.startswith('deneme/'): continue
    if k.startswith('aralik/'):
        d = k[7:17]; base = aralik.get(d, d); suf = k[17:]; tarihler[base] = d
        add(base, k, TUR.get(suf, 'Ana video') if suf else 'Ana video')
    elif '/' in k:
        kind, name = k.split('/', 1); add(name, k, TUR.get(kind, kind))
    elif '__' in k:
        base, suf = k.split('__'); add(base, k, TUR.get(suf, suf))
    else:
        add(k, k, 'Ana video')
for slug, m in man.items():
    for k in [k for k in vids if k == slug or any(v['yol'] in m['varyantlar'] for v in vids[k])]: vids.pop(k)
    vids[slug] = [{'yol': slug if y == 'ana' else y, **v} for y, v in m['varyantlar'].items()]
# tarihli anim/hizli grupları aynı tarihli ana videoya bağlanır
for b in [b for b in vids if re.fullmatch(r'\d{4}-\d\d-\d\d', b)]:
    hedef = next((x for x in vids if x != b and x.startswith(b + '-')), None) or next((x for x, t in tarihler.items() if t == b and x != b), None)
    if hedef: vids[hedef] += vids.pop(b)
def baslik(slug):
    f = os.path.join(os.path.dirname(R), 'videos', slug, 'paylasim.txt')
    if os.path.exists(f):
        for l in open(f, encoding='utf-8'):
            l = l.strip()
            if l and not l.endswith(':') and not l.startswith('UZUN'): return re.split(r'(?<=[.!?]) ', l)[0][:110]
    if re.fullmatch(r'\d{4}-\d\d-\d\d', slug): return 'O günün deneme kurguları (animasyon + hızlı)'
    return re.sub(r'^\d{4}-\d\d-\d\d-', '', slug).replace('-', ' ').capitalize()
videolar = []
for base, vs in vids.items():
    m = man.get(base, {})
    dm = re.match(r'(\d{4}-\d\d-\d\d)', base)
    for v in vs:
        v['url'] = RAW + 'public/' + v['yol'] + '.mp4'
        cv = v.get('kapak') or (v['yol'] if v['yol'] in covers else base if base in covers else None)
        if cv and cv in covers: v['kapak_url'] = RAW + 'public/covers/' + cv + '.jpg'
        v.setdefault('ad', v.get('tur', ''))
    vs.sort(key=lambda v: (0 if v['ad'].startswith('Ana') else 1, v['yol']))
    videolar.append({'slug': base, 'analiz': m.get('analiz', ''), 'baslik': m.get('baslik') or baslik(base), 'tarih': m.get('tarih') or (dm.group(1) if dm else tarihler.get(base, '')), 'varyantlar': vs})
videolar.sort(key=lambda x: x['tarih'] or '0', reverse=True)
out['videolar'] = videolar

open(os.path.join(R, 'data.js'), 'w', encoding='utf-8').write('window.PD = ' + json.dumps(out, ensure_ascii=False) + ';\n')
dup = [r for r in rows if r['duplicate']]
print('reels', len(rows), 'duplicate deneme', len(dup), 'rakip', len(rak), 'plan', len(plan.get('gunler', [])))
