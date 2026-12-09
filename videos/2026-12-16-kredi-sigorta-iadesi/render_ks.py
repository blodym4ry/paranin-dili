# Kredi sigorta iadesi — aynı ses + aynı avatar, farklı kurgu stili (haber / neon / comic)
# kullanım: STIL=haber python3 render_ks.py OUT.mp4 [TEST t1,t2..]
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, '/home/claude/pd_work/gaz')
import render as R
import trial as TR
TR.TICKER = '  KREDİ ERKEN KAPAMA  •  HAYAT SİGORTASI PRİM İADESİ  •  YÖNETMELİK m.11: GÜN ESASINA GÖRE İADE  •  E-DEVLET SBM POLİÇE SORGULAMA  •'
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = R.W, R.H, R.FPS
D = '/home/claude/pd_work/ks/'
R.D = D
STIL = os.environ.get('STIL', 'haber')
R.WORDS = [(p[0], float(p[1]), float(p[2])) for p in (l.split() for l in open(D + 'out/hg_words.txt')) if len(p) >= 3]
G = []; cur = []
for w in R.WORDS:
    if cur and (w[1] - cur[-1][2] > 0.32 or len(cur) >= 4): G.append(cur); cur = []
    cur.append(w)
if cur: G.append(cur)
R.GROUPS = G
WHT, YEL, RED, GRN = R.WHT, R.YEL, R.RED, R.GRN
F, ease, lerp, rr = R.F, R.ease, R.lerp, R.rr
AUR = (232, 185, 49)

FC = (540, 760)
def face(fr, t, t0, t1, z0=1.32, z1=1.38):
    x = (t - t0) / max(.1, t1 - t0); z = lerp(z0, z1, ease(x))
    im = Image.fromarray(fr); cw, ch = int(W / z), int(H / z)
    x0 = int(min(max(FC[0] - cw / 2, 0), W - cw)); y0 = int(min(max(FC[1] - ch * 0.45, 0), H - ch))
    return np.asarray(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)).astype(np.float32)

_mask = Image.new('L', (224, 224), 0); ImageDraw.Draw(_mask).ellipse((0, 0, 223, 223), fill=255)
def pip(img, fr):
    c = Image.fromarray(fr).crop((540 - 260, 700 - 260, 540 + 260, 700 + 260)).resize((224, 224), Image.LANCZOS)
    dr = ImageDraw.Draw(img); cx, cy = R.PIPC
    dr.ellipse((cx - 119, cy - 119, cx + 119, cy + 119), fill=(212, 170, 60, 255))
    img.paste(c, (cx - 112, cy - 112), _mask)

_ph = {}
def photo(name, t, t0, t1, dark=0.36):
    if name not in _ph:
        im = Image.open(D + f'img/{name}.jpg').convert('RGB')
        s = max(W * 1.1 / im.width, H * 1.1 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        _ph[name] = im
    im = _ph[name]; x = (t - t0) / max(.1, t1 - t0); z = lerp(1.0, 1.07, x)
    cw, ch = int(W / 1.1 * 1.0 / z * 1.1), int(H / z)
    cw = int(W / z); cx, cy = im.width / 2, im.height / 2
    cr = im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx - cw / 2) + cw, int(cy - ch / 2) + ch)).resize((W, H), Image.BILINEAR)
    return np.asarray(cr).astype(np.float32) * (1 - dark)

def lay():
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)

# ---- kartlar (büyük, ekran ortası, güvenli alan) ----
def vade(img, t, t0):
    l, d = lay()
    for i, (lab, col, ts) in enumerate([('KREDİ · 36 AY', (235, 235, 235), t0 + .2), ('HAYAT SİGORTASI POLİÇESİ · 36 AY', AUR, t0 + 1.6)]):
        a = ease((t - ts) / .6)
        if a <= 0: continue
        y = 840 + i * 210
        d.text((130, y - 40), lab, font=F(R.INTER, 40), fill=(230, 230, 230, int(255 * a)), anchor='lm')
        rr(d, (130, y, 130 + int(720 * a), y + 110), 22, col + (255,))
    a = ease((t - t0 - 2.6) / .3)
    if a > 0: d.text((W / 2, 1250), 'AYNI SÜRE', font=F(R.ANTON, 90), fill=AUR + (int(255 * a),), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, int(255 * a)))
    img.alpha_composite(l)

def grid(img, t, t0, mode):
    l, d = lay(); cw, chh, gap = 64, 76, 12; x0 = W / 2 - (12 * cw + 11 * gap) / 2; y0 = 830
    for k in range(36):
        r, c = divmod(k, 12); x = x0 + c * (cw + gap); y = y0 + r * (chh + gap)
        if mode == 'pesin':
            a = ease((t - t0 - k * 0.04) / .25); col = AUR + (int(255 * a),); ol = None
        else:
            used = k < 12; a = 1
            col = (150, 150, 150, 255) if used else ((60, 200, 110, int(255 * ease((t - t0 - 1.2) / .5))) if t > t0 + 1.2 else (60, 60, 60, 255))
        rr(d, (x, y, x + cw, y + chh), 12, col)
    lab = 'TEK SEFERDE · 36 AYIN PRİMİ' if mode == 'pesin' else '12. AYDA KAPANDI: KALAN 24 AYIN PRİMİ İADE'
    f = F(R.INTER, 40 if mode == 'pesin' else 34)
    d.text((W / 2, y0 + 3 * (chh + gap) + 70), lab, font=f, fill=(255, 255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    if mode == 'iade': d.text((W / 2, y0 + 3 * (chh + gap) + 130), 'Yönetmelik m.11 · gün esasına göre', font=F(R.INTER, 30), fill=(200, 200, 200, 255), anchor='mm')
    img.alpha_composite(l)

def edevlet(img, t, t0):
    l, d = lay()
    steps = ['e-Devlet', 'Sigorta Bilgi ve Gözetim Merkezi', 'Hayat Sigortası Poliçe ve\nTazminat Bilgileri Sorgulama']
    for i, s in enumerate(steps):
        a = ease((t - t0 - i * .6) / .35)
        if a <= 0: continue
        y = 800 + i * 172
        rr(d, (130, y, 950, y + 150), 24, (250, 250, 247, int(245 * a)))
        d.ellipse((160, y + 45, 220, y + 105), fill=(200, 16, 30, int(255 * a)))
        d.text((190, y + 75), str(i + 1), font=F(R.ANTON, 44), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        d.multiline_text((250, y + 75), s, font=F(R.INTER, 38 if '\n' not in s else 32), fill=(20, 20, 20, int(255 * a)), anchor='lm', spacing=6)
    img.alpha_composite(l)

def kontrol(img, t, t0):
    l, d = lay()
    items = [(t0 + .1, 'Poliçe hâlâ yaşıyor mu?', (255, 255, 255)), (t0 + 2.2, 'Bitti ama para yatmadı mı?', (255, 255, 255)), (50.3, 'Bankana YAZILI iade talebi ver', AUR)]
    for i, (ts, s, col) in enumerate(items):
        a = ease((t - ts) / .35)
        if a <= 0: continue
        y = 800 + i * 160
        rr(d, (120, y, 960, y + 130), 22, (20, 20, 24, int(230 * a)), col + (int(255 * a),), 4)
        d.text((175, y + 65), '!' if i == 2 else '?', font=F(R.INTER, 54), fill=col + (int(255 * a),), anchor='mm')
        d.text((230, y + 65), s, font=F(R.INTER, 42), fill=col + (int(255 * a),), anchor='lm')
    img.alpha_composite(l)

SC = [
    (0.0, 1.85, 'face', None, [(0.0, [('Krediyi erken', WHT), ('kapattın mı?', YEL, 1.2)])], 1180),
    (1.85, 5.5, 'video', 'cash_drop', [(1.85, [('Sigorta paran', WHT), ('geri yattı mı?', RED)])], 880),
    (5.5, 8.6, 'face', None, [(5.5, [('O para hâlâ', WHT), ('senin olabilir', GRN, 1.15)])], 1180),
    (8.6, 12.0, 'video', 'calc', [(8.6, [('Nereye bakacağını', WHT), ('sonunda söylüyorum', YEL)])], 880),
    (12.0, 16.1, 'vade', 'dollar_count', [(12.0, [('Poliçe süresi', WHT), ('= kredi vadesi', YEL)])], 610),
    (16.1, 20.4, 'pesin', 'cash_drop', [(16.1, [('Prim peşin:', WHT), ('baştan ödendi', YEL)])], 610),
    (20.4, 22.8, 'face', None, [(20.4, [('Peki kredi', WHT), ('erken biterse?', YEL)])], 1180),
    (22.8, 29.4, 'iade', 'dollar_count', [(22.8, [('Kalan günlerin', WHT), ('primi iade', GRN)])], 610),
    (29.4, 32.5, 'photo', 'piggy', [(29.4, [('Oteli erken boşalttın', WHT), ('kalan geceler senin', GRN)])], 880),
    (32.5, 37.4, 'face', None, [(32.5, [('Asıl önemlisi...', WHT)]), (34.1, [('İade otomatik', WHT), ('yatmıyor', RED, 1.2)])], 1180),
    (37.4, 42.6, 'photo', 'stress', [(37.4, [('Tek başlıkta', WHT), ('149 şikâyet', RED, 1.35)])], 880),
    (42.6, 46.1, 'edev', 'atm', [(42.6, [("e-Devlet'te", WHT), ('kontrol et', YEL)])], 610),
    (46.1, 51.9, 'kontrol', 'worry', [(46.1, [('Bu durumdaysan', WHT)])], 590),
    (51.9, 99, 'face', None, [(51.9, [('Kredisini erken kapatan', WHT), ('arkadaşına gönder', YEL)])], 1180),
]

def frame(t, fr):
    for s in SC:
        if s[0] <= t < s[1]: break
    t0, t1, kind, arg, tits, cy = s
    if kind == 'face':
        arr = face(fr, t, t0, t1); g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.6 * np.clip((g - 0.45) / 0.3, 0, 1))
    elif kind == 'video': arr = R.video(arg, t, t0, t1)
    elif kind == 'photo': arr = photo(arg, t, t0, t1)
    else: arr = R.video(arg, t, t0, t1, blur=16, dark=0.68)
    arr = TR.bg_style(arr, STIL, t)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if kind == 'vade': vade(ov, t, t0)
    if kind == 'pesin': grid(ov, t, t0, 'pesin')
    if kind == 'iade': grid(ov, t, t0, 'iade')
    if kind == 'edev': edevlet(ov, t, t0)
    if kind == 'kontrol': kontrol(ov, t, t0)
    if STIL == 'neon': img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
    img.alpha_composite(ov)
    cur = None
    for tt, ln in tits:
        if t >= tt: cur = (tt, ln)
    if cur: TR.title_style(img, cur[1], cur[0], t, cy, STIL)
    if kind != 'face': pip(img, fr)
    TR.deco(img, STIL, t)
    R.caption(ImageDraw.Draw(img), t)
    return img.convert('RGB')

if __name__ == '__main__':
    out = sys.argv[1]; av = R.Av(D + 'av.mp4')
    if len(sys.argv) > 2 and sys.argv[2] == 'TEST':
        ts = [float(x) for x in sys.argv[3].split(',')]; ims = []
        for t in ts:
            n = int(round(t * FPS)); ims.append(Image.fromarray(R.finish(frame(t, av.get(n)), n)).resize((270, 480)))
        sh = Image.new('RGB', (270 * min(7, len(ims)), 480 * math.ceil(len(ims) / 7)))
        for k, im in enumerate(ims): sh.paste(im, ((k % 7) * 270, (k // 7) * 480))
        sh.save(out); sys.exit()
    N = int(58.9 * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', D + 'av.mp4',
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
    for n in range(N):
        enc.stdin.write(R.finish(frame(n / FPS, av.get(n)), n).tobytes())
    enc.stdin.close(); enc.wait()
