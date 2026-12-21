#!/usr/bin/env python3
"""Akış sayfasını üretir: dashboard/akis.html (tek dosya, veri gömülü).
  python3 tools/akis_data.py [--kredi 126]
Girdiler: dashboard/data/akis_evol.json (Metricool IG günlük), akis_plan.json (Metricool takvim),
akis_statik.json (elle tutulan pano/ajan/yol haritası), log.md (son kayıtlar)."""
import json, os, re, sys, datetime as dt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'dashboard', 'data')
S = json.load(open(os.path.join(D, 'akis_statik.json'), encoding='utf-8'))
kredi = None
if '--kredi' in sys.argv: kredi = int(sys.argv[sys.argv.index('--kredi') + 1]); S['kredi'] = kredi
elif os.path.exists(os.path.join(D, 'akis_kredi.json')): S['kredi'] = json.load(open(os.path.join(D, 'akis_kredi.json')))['kalan']
if kredi is not None: json.dump({'kalan': kredi, 't': dt.datetime.now().strftime('%Y-%m-%d %H:%M')}, open(os.path.join(D, 'akis_kredi.json'), 'w'))

# ---- Instagram günlük → haftalık / aylık
e = json.load(open(os.path.join(D, 'akis_evol.json')))
cols = e['headers'][0]['columns']
num = lambda v: float(v) if v not in (None, '') else None
days = []
for r in sorted(e['rows'], key=lambda r: r[-1]):
    x = dict(zip(cols, r)); d = dt.datetime.strptime(x['evdate'], '%Y%m%d').date()
    days.append({'d': d, 'tak': num(x['IGEV01']), 'reels': num(x['IGEV22']) or 0, 'izl': num(x['IGEV23']) or 0, 'etk': num(x['IGEV25']) or 0,
                 'yor': num(x['IGEV28']) or 0, 'pay': num(x['IGEV39']) or 0, 'yeni': num(x['IGEV43']) or 0, 'hik': num(x['IGEV16']) or 0})
son = days[-1]['d']
haftalar = {}
for x in days:
    w = x['d'] - dt.timedelta(days=x['d'].weekday())
    h = haftalar.setdefault(w, {'hafta': w.isoformat(), 'reels': 0, 'izl': 0, 'etk': 0, 'yor': 0, 'pay': 0, 'yeni': 0, 'gun': 0})
    for k in ('reels', 'izl', 'etk', 'yor', 'pay', 'yeni'): h[k] += x[k]
    h['gun'] += 1
H = [haftalar[k] for k in sorted(haftalar)][-10:]
def toplam(a, b):
    t = {'reels': 0, 'izl': 0, 'etk': 0, 'yor': 0, 'pay': 0, 'yeni': 0}
    for x in days:
        if a <= x['d'] <= b:
            for k in t: t[k] += x[k]
    return t
bu_ay = toplam(son.replace(day=1), son)
gecen_son = (son.replace(day=1) - dt.timedelta(days=1))
gecen_ay = toplam(gecen_son.replace(day=1), gecen_son.replace(day=min(son.day, gecen_son.day)))
tak = [x for x in days if x['tak']]
ozet = {'son_gun': son.isoformat(), 'takipci': tak[-1]['tak'] if tak else None,
        'takipci_30g_once': next((x['tak'] for x in tak if x['d'] >= son - dt.timedelta(days=30)), None),
        'bu_ay': bu_ay, 'gecen_ay': gecen_ay, 'gun_sayisi': son.day,
        'ay_adi': ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'][son.month-1],
        'gecen_ay_adi': ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'][gecen_son.month-1]}

# ---- takvim
TIP = {'REEL': 'Ana video', 'TRIAL_REEL': 'Deneme', 'POST': 'Karusel', 'STORY': 'Hikaye'}
plan = []
for p in json.load(open(os.path.join(D, 'akis_plan.json'), encoding='utf-8')):
    if p['draft']: continue
    if p['nets'] != ['instagram'] and 'instagram' not in p['nets']:
        continue  # FB/TT/YT eşi: ana videonun ikizi, tek satırda gösterilir
    ilk = re.split(r'(?<=[.?!])\s', p['text'].strip())[0] if p['text'].strip() else ''
    plan.append({'id': str(p['id']), 't': p['t'], 'tip': TIP.get(p['ig'], p['ig'] or ''), 'baslik': ilk[:110] or ({'STORY': 'Hikaye görseli'}.get(p['ig'], '')),
                 'yayinda': 'PUBLISHED' in (p['durum'] or [])})
ikiz = {p['t'] for p in json.load(open(os.path.join(D, 'akis_plan.json'), encoding='utf-8')) if not p['draft'] and 'tiktok' in p['nets']}
for p in plan: p['coklu'] = p['t'] in ikiz
plan.sort(key=lambda p: p['t'])

# ---- log (son kayıtlar)
loglar = []
for l in open(os.path.join(ROOT, 'log.md'), encoding='utf-8'):
    m = re.match(r'-\s+(\d{1,2} Ara(?:\s\d{1,2}[:.]\d\d)?)\s*(.*)', l.strip())
    if m: loglar.append({'z': m.group(1), 'm': m.group(2)[:420]})
loglar = loglar[-40:]

out = {'olusturma': dt.datetime.now().strftime('%Y-%m-%d %H:%M'), 'ozet': ozet, 'haftalar': H, 'plan': plan, 'log': loglar, **S}
tpl = open(os.path.join(ROOT, 'dashboard', 'akis_sablon.html'), encoding='utf-8').read()
html = tpl.replace('/*AKIS_DATA*/null', json.dumps(out, ensure_ascii=False))
open(os.path.join(ROOT, 'dashboard', 'akis.html'), 'w', encoding='utf-8').write(html)
print('akis.html', len(html), 'bayt · plan', len(plan), '· log', len(loglar), '· hafta', len(H))
