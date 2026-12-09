# Kredi sigorta iadesi — aynı ses + aynı avatar, farklı kurgu stili (haber / neon / comic)
# kullanım: STIL=haber python3 render_ks.py OUT.mp4 [TEST t1,t2..]
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, '/home/claude/pd_work/gaz')
import render as R
import trial as TR
TR.TICKER = '  KART AİDATI İADESİ  •  6502 m.31: AİDATSIZ KART ZORUNLU  •  SANAL KART VE BANKA KARTINDAN AİDAT ALINAMAZ  •  DOSYA MASRAFI AZAMİ BİNDE 5  •  TÜKETİCİ HAKEM HEYETİ 2026 SINIRI 186.000 TL  •'
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = R.W, R.H, R.FPS
D = '/home/claude/pd_work/bk/'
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


# ---- kartlar ----
def ccard(d, x, y, w, h, col, label, sub, a):
    rr(d, (x, y, x + w, y + h), 28, col + (int(255 * a),))
    rr(d, (x + 40, y + 70, x + 120, y + 130), 10, (230, 200, 90, int(255 * a)))
    d.text((x + 40, y + h - 110), label, font=F(R.ANTON, 64), fill=(255, 255, 255, int(255 * a)), anchor='lm')
    d.text((x + 40, y + h - 45), sub, font=F(R.INTER, 34), fill=(255, 255, 255, int(230 * a)), anchor='lm')

def kart(img, t, t0):
    l, d = lay()
    a = ease((t - t0 - .3) / .5); b = ease((t - t0 - 1.4) / .5)
    if a > 0: ccard(d, 130, 760, 390, 250, (40, 40, 48), 'AİDATLI', '₺ / yıl', a)
    if b > 0: ccard(d, 560, 760, 390, 250, (24, 120, 70), 'AİDATSIZ', '0 TL', b)
    c = ease((t - t0 - 2.4) / .4)
    if c > 0: d.text((W / 2, 1110), 'BANKA SUNMAK ZORUNDA', font=F(R.ANTON, 70), fill=AUR + (int(255 * c),), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * c)))
    if t > t0 + 2.8:
        d.text((W / 2, 1180), '6502 sayılı Kanun m.31/3', font=F(R.INTER, 30), fill=(210, 210, 210, 255), anchor='mm')
    img.alpha_composite(l)

def liste(img, t, items, y0=780, step=165):
    l, d = lay()
    for i, (ts, s, col, mark) in enumerate(items):
        a = ease((t - ts) / .35)
        if a <= 0: continue
        y = y0 + i * step
        rr(d, (120, y, 960, y + 135), 22, (20, 20, 24, int(232 * a)), col + (int(255 * a),), 4)
        cc = col + (int(255 * a),)
        if mark == '✓': d.line([(160, y + 70), (175, y + 88), (200, y + 48)], fill=cc, width=8, joint='curve')
        elif mark == '✕': d.line([(160, y + 50), (196, y + 86)], fill=cc, width=8); d.line([(196, y + 50), (160, y + 86)], fill=cc, width=8)
        else: d.text((178, y + 68), mark, font=F(R.INTER, 54), fill=cc, anchor='mm')
        d.text((235, y + 68), s, font=F(R.INTER, 40), fill=col + (int(255 * a),), anchor='lm')
    img.alpha_composite(l)

def bignum(img, t, t0, n, label, sub, col):
    l, d = lay(); a = ease((t - t0 - .3) / .5)
    if a > 0:
        d.text((W / 2, 900), n, font=F(R.ANTON, 230), fill=col + (int(255 * a),), anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
        d.text((W / 2, 1060), label, font=F(R.INTER, 50), fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
        if sub: d.text((W / 2, 1130), sub, font=F(R.INTER, 32), fill=(210, 210, 210, int(255 * a)), anchor='mm')
    img.alpha_composite(l)

def hesap(img, t, t0):
    l, d = lay()
    rows = [(t0 + .2, 'Kredi', '500.000 TL', (255, 255, 255)), (t0 + 1.4, 'Azami dosya masrafı', '2.500 TL', AUR), (t0 + 3.4, 'Fazlası kesildiyse', 'FARK SENİN', (60, 200, 110))]
    for i, (ts, k, v, col) in enumerate(rows):
        a = ease((t - ts) / .4)
        if a <= 0: continue
        y = 790 + i * 170
        rr(d, (120, y, 960, y + 140), 22, (250, 250, 247, int(240 * a)))
        d.text((160, y + 70), k, font=F(R.INTER, 38), fill=(40, 40, 40, int(255 * a)), anchor='lm')
        d.text((920, y + 70), v, font=F(R.ANTON, 64), fill=((20, 20, 20) if col == (255, 255, 255) else (col if col != AUR else (170, 120, 0))) + (int(255 * a),), anchor='rm')
    if t > t0 + 1.8: d.text((W / 2, 1310 - 20), '(binde 5 + BSMV)', font=F(R.INTER, 30), fill=(210, 210, 210, 255), anchor='mm')
    img.alpha_composite(l)

def adim(img, t, t0):
    l, d = lay()
    steps = ['Bankaya yazılı itiraz', "Olmazsa e-Devlet:", 'Tüketici Hakem Heyeti\nbaşvurusu']
    for i, s in enumerate(steps):
        a = ease((t - t0 - [0.1, 2.2, 3.4][i]) / .35)
        if a <= 0: continue
        y = 790 + i * 172
        rr(d, (130, y, 950, y + 150), 24, (250, 250, 247, int(245 * a)))
        d.ellipse((160, y + 45, 220, y + 105), fill=(200, 16, 30, int(255 * a)))
        d.text((190, y + 75), str(i + 1), font=F(R.ANTON, 44), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        d.multiline_text((250, y + 75), s, font=F(R.INTER, 38 if '\n' not in s else 34), fill=(20, 20, 20, int(255 * a)), anchor='lm', spacing=6)
    img.alpha_composite(l)

G_ = (60, 200, 110); W_ = (255, 255, 255)
SC = [
    (0.0, 2.1, 'face', None, [(0.0, [('Kart aidatını', WHT), ('neden ödüyorsun?', YEL, 1.15)])], 1180),
    (2.1, 5.55, 'kart', 'atm', [(2.1, [('Aidatsız kart', WHT), ('hakkın var', GRN)])], 600),
    (5.55, 11.85, 'face', None, [(5.55, [('3 durumda', YEL, 1.2), ('kesinti geri gelir', WHT)]), (8.95, [('Başvuru yolu', WHT), ('videonun sonunda', YEL)])], 1180),
    (11.85, 19.95, 'd1', 'calc', [(11.85, [('1', AUR, 1.6)])], 520),
    (19.95, 22.15, 'face', None, [(19.95, [('Çoğu kişinin', WHT), ('bilmediği...', YEL)])], 1180),
    (22.15, 30.55, 'd2', 'cash_drop', [(22.15, [('2', AUR, 1.6)])], 520),
    (30.55, 33.9, 'd2b', 'dollar_count', [(30.55, [('Bu kartlardan', WHT), ('aidat alınamaz', RED)])], 600),
    (33.9, 36.05, 'face', None, [(33.9, [('Asıl büyük para', WHT), ('üçüncüde', GRN, 1.2)])], 1180),
    (36.05, 41.95, 'd3', 'market', [(36.05, [('3', AUR, 1.6)])], 520),
    (41.95, 47.85, 'hesap', 'calc', [(41.95, [('Kendi kredini', WHT), ('hesapla', YEL)])], 600),
    (47.85, 53.85, 'adim', 'atm', [(47.85, [('Nasıl geri', WHT), ('alırsın?', YEL)])], 600),
    (53.85, 59.45, 'avantaj', 'worry', [(53.85, [('Hakem heyeti', WHT)])], 600),
    (59.45, 99, 'face', None, [(59.45, [('Her yıl aidata söylenen', WHT), ('arkadaşına gönder', YEL)])], 1180),
]

def frame(t, fr):
    for s in SC:
        if s[0] <= t < s[1]: break
    t0, t1, kind, arg, tits, cy = s
    if kind == 'face':
        arr = face(fr, t, t0, t1); g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.6 * np.clip((g - 0.45) / 0.3, 0, 1))
    elif STIL == 'kafa': arr = np.asarray(Image.fromarray(face(fr, t, t0, t1, 1.0, 1.04).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))).astype(np.float32) * 0.4
    else: arr = R.video(arg, t, t0, t1, blur=16, dark=0.68)
    arr = TR.bg_style(arr, STIL, t)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if kind == 'kart': kart(ov, t, t0)
    if kind == 'd1': liste(ov, t, [(t0 + .5, 'Aidatsız kart sunulmadıysa', W_, '?'), (t0 + 4.2, 'Sorulmadan aidatlı verildiyse', W_, '?'), (t0 + 6.4, 'Kesinti İADE edilebilir', G_, '✓')], 700)
    if kind == 'd2': liste(ov, t, [(t0 + 1.6, 'Hiç kullanılmamış kart', W_, '✕'), (t0 + 3.0, 'Aidat: 0 TL', G_, '✓'), (t0 + 5.0, 'Ücret ilk harcamadan sonra', AUR, '!')], 700)
    if kind == 'd2b': liste(ov, t, [(t0 + .1, 'Sanal kart: 0 TL', G_, '✓'), (t0 + 1.4, 'Banka kartı: 0 TL', G_, '✓')], 800)
    if kind == 'd3': liste(ov, t, [(t0 + 1.4, 'Kredi dosya masrafı', W_, '₺'), (t0 + 3.2, "Azami: kredinin binde 5'i", AUR, '!')], 720)
    if kind == 'hesap': hesap(ov, t, t0)
    if kind == 'adim': adim(ov, t, t0)
    if kind == 'avantaj': liste(ov, t, [(t0 + .1, 'Ücretsiz', G_, '✓'), (t0 + 1.4, 'Avukat gerekmez', G_, '✓'), (t0 + 3.3, '10 yıl geriye dönük', AUR, '✓')], 760)
    if STIL == 'pixel': ov = TR.pixel_layer(ov)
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
    N = int(63.25 * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', D + 'av.mp4',
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
    for n in range(N):
        enc.stdin.write(R.finish(frame(n / FPS, av.get(n)), n).tobytes())
    enc.stdin.close(); enc.wait()
