#!/usr/bin/env python3
"""Paranın Dili yorum→DM botu (Mac Mini, 7/24). Webhook YOK: her 90 sn son 7 günün reellerindeki yorumları okur.
Anahtar kelime eşleşirse: yorumcuya özel DM (Instagram private reply) + yoruma kısa herkese açık yanıt.
Bağımlılık yok (sadece Python 3 standart kütüphane). Ayarlar: aynı klasördeki .env
DRY_RUN=1 iken hiçbir şey göndermez, sadece log'a yazar.
"""
import os, json, time, sqlite3, unicodedata, urllib.request, urllib.parse, urllib.error, datetime, traceback

D = os.path.dirname(os.path.abspath(__file__))
def env():
    e = {}
    for l in open(os.path.join(D, '.env'), encoding='utf-8'):
        l = l.strip()
        if l and not l.startswith('#') and '=' in l:
            k, v = l.split('=', 1); e[k.strip()] = v.strip()
    return e
E = env()
G = 'https://graph.instagram.com'
DRY = E.get('DRY_RUN', '1') == '1'
KURAL_URL = E.get('KURAL_URL', '')  # GitHub raw kurallar.json (her video için ben güncellerim)
db = sqlite3.connect(os.path.join(D, 'bot.sqlite'))
db.execute('create table if not exists yanit(comment_id text primary key, media text, user text, anahtar text, durum text, ts text)')
db.execute('create table if not exists ayar(k text primary key, v text)')

def log(*a):
    s = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S ') + ' '.join(map(str, a))
    print(s, flush=True)
    open(os.path.join(D, 'bot.log'), 'a', encoding='utf-8').write(s + '\n')

def token():
    r = db.execute("select v from ayar where k='token'").fetchone()
    return r[0] if r else E['IG_TOKEN']

def api(path, params=None, post=None):
    params = dict(params or {}); params['access_token'] = token()
    url = f"{G}/{path}?{urllib.parse.urlencode(params)}"
    data = json.dumps(post).encode() if post is not None else None
    req = urllib.request.Request(url, data=data, method='POST' if post is not None else 'GET',
                                 headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
    except urllib.error.HTTPError as ex:
        raise RuntimeError(f'{ex.code} {ex.read().decode()[:400]}')

def tazele_token():  # uzun ömürlü token 60 gün; haftada bir yenile
    r = db.execute("select v from ayar where k='token_ts'").fetchone()
    if r and time.time() - float(r[0]) < 6 * 86400: return
    j = api('refresh_access_token', {'grant_type': 'ig_refresh_token'})
    db.execute("insert or replace into ayar values('token',?)", (j['access_token'],))
    db.execute("insert or replace into ayar values('token_ts',?)", (str(time.time()),)); db.commit()
    log('token yenilendi, geçerlilik sn:', j.get('expires_in'))

def kurallar():
    try:
        if KURAL_URL:
            with urllib.request.urlopen(KURAL_URL + f'?t={int(time.time())}', timeout=20) as r:
                k = json.load(r); json.dump(k, open(os.path.join(D, 'kurallar.json'), 'w'), ensure_ascii=False); return k
    except Exception as ex:
        log('kural indirilemedi, yerel kopya:', ex)
    return json.load(open(os.path.join(D, 'kurallar.json'), encoding='utf-8'))

def norm(s):
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    s = ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))
    return ''.join(c if c.isalnum() else ' ' for c in s).split()

def esle(metin, K):
    w = norm(metin)
    for k in K['kurallar']:
        if any(norm(a)[0] in w for a in k['anahtar']): return k
    return None

def tur(K):
    me = E['IG_USER_ID']
    medya = api(f'{me}/media', {'fields': 'id,timestamp,permalink', 'limit': 30}).get('data', [])
    sinir = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7)
    for m in medya:
        t = datetime.datetime.strptime(m['timestamp'], '%Y-%m-%dT%H:%M:%S%z')
        if t < sinir: continue
        yor = api(f"{m['id']}/comments", {'fields': 'id,text,username,timestamp,from', 'limit': 50}).get('data', [])
        for c in yor:
            if c.get('username') == E.get('IG_USERNAME') or db.execute('select 1 from yanit where comment_id=?', (c['id'],)).fetchone():
                continue
            k = esle(c.get('text', ''), K)
            if not k: continue
            msg = k['dm'] + (f"\n\n{K['dosya_base']}/{k['dosya']}" if k.get('dosya') else '')
            if DRY:
                durum = 'DRY'
            else:
                try:
                    api(f'{me}/messages', post={'recipient': {'comment_id': c['id']}, 'message': {'text': msg}})
                    api(f"{c['id']}/replies", post={'message': K.get('herkese_acik', "DM'ine gönderdim 📩")})
                    durum = 'OK'
                except Exception as ex:
                    durum = 'HATA ' + str(ex)[:200]
            db.execute('insert or replace into yanit values(?,?,?,?,?,?)',
                       (c['id'], m['id'], c.get('username'), k['anahtar'][0], durum, datetime.datetime.now().isoformat()))
            db.commit(); log(durum, '@' + str(c.get('username')), k['anahtar'][0], m.get('permalink'))
            time.sleep(3)

if __name__ == '__main__':
    log('bot başladı', 'DRY_RUN' if DRY else 'CANLI')
    while True:
        try:
            if not DRY: tazele_token()
            tur(kurallar())
        except Exception as ex:
            log('tur hatası:', ex); traceback.print_exc()
        time.sleep(int(E.get('ARALIK_SN', '90')))
