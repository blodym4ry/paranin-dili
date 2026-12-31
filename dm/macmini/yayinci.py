#!/usr/bin/env python3
"""Paranın Dili otomatik yayıncı (Metricool yerine, ücretsiz). Mac Mini'de 7/24 çalışır.
Her 60 sn GitHub'daki yayin/kuyruk.json'u okur; zamanı gelen paylaşımı Instagram Content Publishing API ile yayınlar.
Desteklenen türler: POST (tek görsel), CAROUSEL (2–10 görsel), STORY (görsel/video), REEL, TRIAL_REEL (deneme; profile elle paylaşılır).
İlk yorum varsa paylaşımdan sonra yazar. Bağımlılık yok. Aynı .env ve token'ı DM botuyla paylaşır.
DRY_RUN=1 iken hiçbir şey yayınlamaz, ne yapacağını log'a yazar.
"""
import sys, os, json, time, sqlite3, urllib.request, urllib.parse, urllib.error, datetime, traceback
from zoneinfo import ZoneInfo

D = os.path.dirname(os.path.abspath(__file__))
def env():  # .env (Mac Mini) + ortam değişkenleri (GitHub Actions gizli anahtarları); ortam değişkeni önceliklidir
    e = {}
    f = os.path.join(D, '.env')
    if os.path.exists(f):
        for l in open(f, encoding='utf-8'):
            l = l.strip()
            if l and not l.startswith('#') and '=' in l:
                k, v = l.split('=', 1); e[k.strip()] = v.strip()
    for k in ('IG_TOKEN', 'IG_USER_ID', 'FB_PAGE_ID', 'DRY_RUN', 'GRAPH_HOST', 'GRAPH_VER', 'KUYRUK_URL', 'KUYRUK_YOLU', 'DB_YOLU', 'DURUM_YOLU', 'GEC_KALMA_SN'):
        if os.environ.get(k): e[k] = os.environ[k]
    return e
E = env()
G = E.get('GRAPH_HOST', 'https://graph.facebook.com') + '/' + E.get('GRAPH_VER', 'v23.0')
IG = E.get('IG_USER_ID', '')  # boşsa Facebook sayfasından bulunur (ig_id())
DRY = E.get('DRY_RUN', '1') == '1'
KUYRUK_URL = E.get('KUYRUK_URL', 'https://raw.githubusercontent.com/blodym4ry/paranin-dili/main/yayin/kuyruk.json')
TZ = ZoneInfo('Europe/Istanbul')
GEC_KALMA_SN = int(E.get('GEC_KALMA_SN', str(6 * 3600)))  # bundan fazla geciken paylaşım atlanır (bilgisayar kapalı kaldıysa)
db = sqlite3.connect(E.get('DB_YOLU') or os.path.join(D, 'bot.sqlite'))
db.execute('create table if not exists ayar(k text primary key, v text)')
db.execute('create table if not exists yayin(id text primary key, durum text, media_id text, deneme int, mesaj text, ts text)')
db.commit()

def log(*a):
    s = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S ') + ' '.join(map(str, a))
    print(s, flush=True)
    open(os.path.join(D, 'yayinci.log'), 'a', encoding='utf-8').write(s + '\n')

def token():
    # Unified login (graph.facebook.com): sistem kullanıcısı anahtarı süresiz, her zaman .env'deki kullanılır
    if 'graph.instagram.com' not in G: return E['IG_TOKEN']
    r = db.execute("select v from ayar where k='token'").fetchone()
    return r[0] if r else E['IG_TOKEN']

def api(path, params=None, post=None):
    params = dict(params or {}); params['access_token'] = token()
    url = f"{G}/{path}?{urllib.parse.urlencode(params)}"
    data = json.dumps(post).encode() if post is not None else None
    req = urllib.request.Request(url, data=data, method='POST' if post is not None else 'GET', headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as ex:
        raise RuntimeError(f'{ex.code} {ex.read().decode()[:500]}')

def tazele_token():  # sadece eski yöntemde (graph.instagram.com, 60 günlük token); yeni yöntemde hiçbir şey yapmaz
    if 'graph.instagram.com' not in G: return
    r = db.execute("select v from ayar where k='token_ts'").fetchone()
    if r and time.time() - float(r[0]) < 6 * 86400: return
    j = api('refresh_access_token', {'grant_type': 'ig_refresh_token'}) if 'graph.instagram.com' in G else None
    if not j: return
    db.execute("insert or replace into ayar values('token',?)", (j['access_token'],))
    db.execute("insert or replace into ayar values('token_ts',?)", (str(time.time()),)); db.commit()
    log('token yenilendi')

def bekle_hazir(cid, sure=600):  # video konteyneri işlenene kadar bekle
    t0 = time.time()
    while time.time() - t0 < sure:
        s = api(cid, {'fields': 'status_code,status'})
        if s.get('status_code') == 'FINISHED': return
        if s.get('status_code') in ('ERROR', 'EXPIRED'): raise RuntimeError(f'konteyner {s}')
        time.sleep(10)
    raise RuntimeError('konteyner zaman aşımı')

def video_mu(u): return u.lower().split('?')[0].endswith(('.mp4', '.mov'))

def konteyner(item):
    tur, medya, cap = item['tur'], item['medya'], item.get('aciklama', '')
    if tur == 'CAROUSEL':
        cocuk = []
        for u in medya[:10]:
            p = {'is_carousel_item': 'true'}
            if video_mu(u): p.update(media_type='VIDEO', video_url=u)
            else: p['image_url'] = u
            cid = api(f'{IG}/media', p, {})['id']
            if video_mu(u): bekle_hazir(cid)
            cocuk.append(cid)
        return api(f'{IG}/media', {'media_type': 'CAROUSEL', 'children': ','.join(cocuk), 'caption': cap}, {})['id']
    if tur == 'POST':
        return api(f'{IG}/media', {'image_url': medya[0], 'caption': cap}, {})['id']
    if tur == 'STORY':
        p = {'media_type': 'STORIES'}
        if video_mu(medya[0]): p['video_url'] = medya[0]
        else: p['image_url'] = medya[0]
        cid = api(f'{IG}/media', p, {})['id']
        if video_mu(medya[0]): bekle_hazir(cid)
        return cid
    if tur in ('REEL', 'TRIAL_REEL'):
        p = {'media_type': 'REELS', 'video_url': medya[0], 'caption': cap, 'share_to_feed': 'true'}
        if item.get('kapak'): p['cover_url'] = item['kapak']
        if tur == 'TRIAL_REEL':  # deneme: önce takip etmeyenlere; profile otomatik GEÇMEZ (Ata kuralı)
            p['trial_params'] = json.dumps({'graduation_strategy': 'MANUAL'})
        cid = api(f'{IG}/media', p, {})['id']
        bekle_hazir(cid)
        return cid
    raise RuntimeError(f'bilinmeyen tür {tur}')

def yayinla(item):
    if DRY:
        log('[DRY] yayınlanırdı:', item['id'], item['tur'], len(item['medya']), 'medya'); return 'dry'
    cid = konteyner(item)
    mid = api(f'{IG}/media_publish', {'creation_id': cid}, {})['id']
    if item.get('ilk_yorum') and item['tur'] != 'STORY':
        try: api(f'{mid}/comments', {'message': item['ilk_yorum']}, {})
        except Exception as ex: log('ilk yorum yazılamadı', item['id'], ex)
    return mid

def kuyruk():
    if E.get('KUYRUK_YOLU'):  # GitHub Actions: repodaki dosya doğrudan okunur
        return json.load(open(E['KUYRUK_YOLU'], encoding='utf-8'))
    try:
        with urllib.request.urlopen(KUYRUK_URL + f'?t={int(time.time())}', timeout=30) as r:
            k = json.load(r); json.dump(k, open(os.path.join(D, 'kuyruk.json'), 'w'), ensure_ascii=False); return k
    except Exception as ex:
        log('kuyruk indirilemedi, yerel kopya:', ex)
        try: return json.load(open(os.path.join(D, 'kuyruk.json'), encoding='utf-8'))
        except Exception: return {'paylasimlar': []}

def tur_():
    simdi = datetime.datetime.now(TZ)
    for it in kuyruk().get('paylasimlar', []):
        if it.get('iptal'): continue
        zaman = datetime.datetime.fromisoformat(it['zaman']).replace(tzinfo=TZ) if '+' not in it['zaman'] else datetime.datetime.fromisoformat(it['zaman'])
        if zaman > simdi: continue
        r = db.execute('select durum, deneme from yayin where id=?', (it['id'],)).fetchone()
        if r and r[0] in ('tamam', 'atlandi', 'dry', 'hata_son'): continue
        deneme = (r[1] if r else 0) + 1
        if (simdi - zaman).total_seconds() > GEC_KALMA_SN:
            db.execute('insert or replace into yayin values(?,?,?,?,?,?)', (it['id'], 'atlandi', '', deneme, 'geç kalındı', simdi.isoformat())); db.commit()
            log('ATLANDI (geç):', it['id']); continue
        try:
            mid = yayinla(it)
            if mid == 'dry': continue  # deneme modu kuyruğu tüketmez; canlıya geçince zamanı gelen (≤6 sa) paylaşılır
            db.execute('insert or replace into yayin values(?,?,?,?,?,?)', (it['id'], 'dry' if mid == 'dry' else 'tamam', mid, deneme, '', simdi.isoformat())); db.commit()
            log('YAYINLANDI:', it['id'], it['tur'], mid)
        except Exception as ex:
            durum = 'hata_son' if deneme >= 3 else 'hata'
            db.execute('insert or replace into yayin values(?,?,?,?,?,?)', (it['id'], durum, '', deneme, str(ex)[:500], simdi.isoformat())); db.commit()
            log('HATA', deneme, it['id'], ex)
    # durum raporu (yerel): son 50 kayıt
    rows = db.execute('select id,durum,media_id,deneme,mesaj,ts from yayin order by ts desc limit 50').fetchall()
    json.dump([dict(zip(['id', 'durum', 'media_id', 'deneme', 'mesaj', 'ts'], r)) for r in rows], open(E.get('DURUM_YOLU') or os.path.join(D, 'yayin_durum.json'), 'w'), ensure_ascii=False, indent=1)

def gorunen():  # sistem kullanıcısı anahtarının gördüğü Instagram hesapları (Unified login)
    try: return api('me/assigned_instagram_accounts', {'fields': 'id,username', 'limit': 100}).get('data', [])
    except Exception as ex: log('assigned_instagram_accounts okunamadı:', ex); return []

def ig_id():  # IG_USER_ID verilmemişse: anahtarın gördüğü hesaplardan IG_USERNAME (varsayılan atamertuysaler) seçilir
    global IG
    if IG: return IG
    ad = E.get('IG_USERNAME', 'atamertuysaler').lower()
    for a in gorunen():
        if str(a.get('username', '')).lower() == ad: IG = a['id']; return IG
    try:  # yedek: Facebook sayfasına bağlı işletme hesabı
        IG = api(E.get('FB_PAGE_ID', '911948295568742'), {'fields': 'instagram_business_account'})['instagram_business_account']['id']
    except Exception as ex: log('sayfa üzerinden bulunamadı:', ex)
    if not IG: raise RuntimeError(f'@{ad} bu anahtarla görünmüyor; görünen hesaplar: ' + ', '.join('@' + str(a.get('username')) for a in gorunen()))
    return IG

def test():  # sadece okuma: anahtar hangi hesaba ait, günlük paylaşım hakkı ne durumda. Hiçbir şey paylaşmaz.
    print('Adres:', G)
    print('Anahtarın gördüğü hesaplar:', ', '.join('@' + str(a.get('username')) for a in gorunen()) or '-')
    ig_id()
    j = api(IG, {'fields': 'id,username,name,followers_count,media_count'})
    print('Hesap:', '@' + j.get('username', '?'), '| id', j.get('id'), '| takipçi', j.get('followers_count'), '| gönderi', j.get('media_count'))
    try:
        k = api(f'{IG}/content_publishing_limit', {'fields': 'config,quota_usage'})
        d = (k.get('data') or [{}])[0]
        print('Son 24 saat paylaşım:', d.get('quota_usage'), '/', (d.get('config') or {}).get('quota_total'))
    except Exception as ex:
        print('Paylaşım hakkı okunamadı (izin eksik olabilir):', ex)
    try:
        m = api(f'{IG}/media', {'fields': 'id,media_product_type,timestamp', 'limit': 1}).get('data', [])
        if m:
            ins = api(f"{m[0]['id']}/insights", {'metric': 'reach,saved,shares,views'}).get('data', [])
            print('İstatistik izni: VAR (son gönderi:', ', '.join(f"{x['name']}={x['values'][0]['value']}" for x in ins), ')')
    except Exception as ex:
        print('İstatistik izni: YOK ya da eksik →', str(ex)[:200])
    print('TEST TAMAM — hiçbir şey paylaşılmadı.')

if __name__ == '__main__' and '--test' in sys.argv:
    test(); sys.exit(0)

if __name__ == '__main__' and '--once' in sys.argv:  # GitHub Actions: tek tur çalış, çık
    log('tek tur', 'DRY_RUN' if DRY else 'CANLI')
    ig_id(); tur_(); sys.exit(0)

if __name__ == '__main__':
    log('yayıncı başladı', 'DRY_RUN' if DRY else 'CANLI')
    while True:
        try:
            tazele_token(); ig_id(); tur_()
        except Exception:
            log('döngü hatası', traceback.format_exc()[-800:])
        time.sleep(int(E.get('YAYIN_ARALIK_SN', '60')))
