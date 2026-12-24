#!/usr/bin/env python3
"""Yorum→DM webhook sunucusu (İSKELET — henüz çalıştırılmadı, Meta uygulaması kurulunca test edilecek).
Çalıştırma (Mac Mini): IG_TOKEN=... IG_USER_ID=... VERIFY_TOKEN=... APP_SECRET=... PDF_BASE_URL=... uvicorn dm.sunucu:app --port 8787
Dışa açma: cloudflared tunnel --url http://localhost:8787  → URL'yi Meta webhook ayarına gir.
"""
import os, json, hmac, hashlib, sqlite3, time, unicodedata, urllib.request
from fastapi import FastAPI, Request, Response, HTTPException

G = 'https://graph.instagram.com/v23.0'
TOKEN, IGID = os.environ.get('IG_TOKEN', ''), os.environ.get('IG_USER_ID', '')
VERIFY, SECRET = os.environ.get('VERIFY_TOKEN', ''), os.environ.get('APP_SECRET', '').encode()
BASE = os.environ.get('PDF_BASE_URL', '')  # PDF'lerin herkese açık adresi
KUR = json.load(open(os.path.join(os.path.dirname(__file__), 'kurallar.json')))
db = sqlite3.connect(os.path.join(os.path.dirname(__file__), 'dm.sqlite'), check_same_thread=False)
db.execute('create table if not exists yanit(comment_id text primary key, user text, anahtar text, ts real)')
app = FastAPI()

def norm(s):  # büyük/küçük, Türkçe İ/ı ve aksan farkını yok say
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))

def bul(metin):
    m = norm(metin)
    for k in KUR['kurallar']:
        if any(norm(a) in m.split() or norm(a) == m.strip() for a in k['anahtar']): return k
    return None

def post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {TOKEN}'})
    with urllib.request.urlopen(req, timeout=20) as r: return json.load(r)

@app.get('/webhook')
def dogrula(request: Request):
    q = request.query_params
    if q.get('hub.mode') == 'subscribe' and q.get('hub.verify_token') == VERIFY:
        return Response(q.get('hub.challenge'))
    raise HTTPException(403)

@app.post('/webhook')
async def olay(request: Request):
    raw = await request.body()
    sig = request.headers.get('x-hub-signature-256', '')
    if not hmac.compare_digest(sig, 'sha256=' + hmac.new(SECRET, raw, hashlib.sha256).hexdigest()):
        raise HTTPException(403)
    for e in json.loads(raw).get('entry', []):
        for ch in e.get('changes', []):
            if ch.get('field') != 'comments': continue
            v = ch['value']; cid, txt = v.get('id'), v.get('text', '')
            if v.get('from', {}).get('id') == IGID: continue  # kendi yorumumuz
            k = bul(txt)
            if not k or db.execute('select 1 from yanit where comment_id=?', (cid,)).fetchone(): continue
            msg = k['dm'] + (f"\n{BASE}/{os.path.basename(k['dosya'])}" if BASE and k.get('dosya') else '')
            try:
                post(f'{G}/{IGID}/messages', {'recipient': {'comment_id': cid}, 'message': {'text': msg}})
                post(f'{G}/{cid}/replies', {'message': KUR['varsayilan_herkese_acik_yanit']})
                db.execute('insert into yanit values(?,?,?,?)', (cid, v.get('from', {}).get('username'), k['anahtar'][0], time.time())); db.commit()
            except Exception as ex:
                print('hata', cid, ex)
    return {'ok': True}
