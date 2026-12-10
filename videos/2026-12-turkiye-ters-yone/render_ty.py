# Kredi sigorta iadesi — aynı ses + aynı avatar, farklı kurgu stili (haber / neon / comic)
# kullanım: STIL=haber python3 render_ks.py OUT.mp4 [TEST t1,t2..]
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, '/home/claude/pd_work/gaz')
import render as R
import trial as TR
TR.TICKER = '  FED FAİZİ %4,00–4,25  •  TCMB POLİTİKA FAİZİ %36  •  GECELİK BORÇ VERME %39  •  REPO İHALELERİ 26 KASIM\'DAN BERİ DURDU  •  DOLAR/TL ~51,10  •'
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = R.W, R.H, R.FPS
D = '/home/claude/pd_work/ty/'
R.D = D
STIL = os.environ.get('STIL', 'haber')
def _caption(dr, t, y=1352):
    g = None
    for k, gr in enumerate(R.GROUPS):
        nxt = R.GROUPS[k + 1][0][1] if k + 1 < len(R.GROUPS) else 99
        if gr[0][1] - 0.05 <= t < min(nxt, gr[-1][2] + 0.6): g = gr
    if not g: return
    sz = 50
    while True:
        f = R.F(R.INTER, sz); widths = [dr.textlength(w[0] + ' ', font=f) for w in g]; tot = sum(widths)
        if tot <= 820 or sz <= 44: break
        sz -= 2
    x = W / 2 - tot / 2
    for (w, a, b), wd in zip(g, widths):
        col = R.YEL if a - 0.03 <= t < b + 0.08 else R.WHT
        dr.text((x, y), w, font=f, fill=col, anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0))
        x += wd
R.caption = _caption

R.WORDS = [(p[0], float(p[1]), float(p[2])) for p in (l.split() for l in open(D + 'out/hg_words.txt')) if len(p) >= 3]
G = []; cur = []
for w in R.WORDS:
    if cur and (w[1] - cur[-1][2] > 0.32 or len(cur) >= 4 or cur[-1][0][-1] in '.?!' or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > 28): G.append(cur); cur = []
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
def zaman(img, t, t0, mode):
    l, d = lay(); x0, x1, y = 150, 930, 860
    a = ease((t - t0 - .2) / .5)
    d.line([(x0, y), (x0 + (x1 - x0) * a, y)], fill=(230, 230, 230, 255), width=8)
    if a > .05:
        d.ellipse((x0 - 16, y - 16, x0 + 16, y + 16), fill=AUR + (255,)); d.text((x0, y - 60), 'HESAP KESİM', font=F(R.INTER, 32), fill=(255, 255, 255, 255), anchor='mm')
    if a > .95:
        xs = x0 + (x1 - x0) * 0.72
        d.ellipse((xs - 16, y - 16, xs + 16, y + 16), fill=(255, 255, 255, 255)); d.text((xs, y - 60), 'SON ÖDEME', font=F(R.INTER, 32), fill=(255, 255, 255, 255), anchor='mm')
        d.text(((x0 + xs) / 2, y + 70), '10 GÜN', font=F(R.ANTON, 70), fill=AUR + (255,), anchor='mm')
        if mode in ('faizsiz', 'tuzak'):
            b = ease((t - t0 - .4) / .5)
            col = (60, 200, 110) if mode == 'faizsiz' else (229, 72, 77)
            rr(d, (x0, y + 130, x0 + (xs - x0) * b, y + 190), 14, col + (230,))
            lab = 'FAİZSİZ?' if mode == 'faizsiz' else 'FAİZ BURADAN BAŞLIYOR'
            if b > .9: d.text((x0 + 10, y + 160), lab, font=F(R.INTER, 34), fill=(255, 255, 255, 255), anchor='lm')
        if mode == 'tuzak':
            c = ease((t - t0 - 1.6) / .4)
            if c > 0:
                xe = xs + 70
                d.line([(xs, y + 260), (xe, y + 260)], fill=(229, 72, 77, int(255 * c)), width=8)
                d.text((xe + 10, y + 260), '+1 GÜN', font=F(R.INTER, 34), fill=(229, 72, 77, int(255 * c)), anchor='lm')
    img.alpha_composite(l)

def kosul(img, t, t0):
    l, d = lay(); a = ease((t - t0 - .3) / .4)
    if a > 0:
        rr(d, (140, 780, 940, 1060), 30, (250, 250, 247, int(245 * a)))
        d.text((W / 2, 860), 'Faizsiz dönem SADECE', font=F(R.INTER, 44), fill=(30, 30, 30, int(255 * a)), anchor='mm')
        d.text((W / 2, 960), 'TAMAMINI ÖDERSEN', font=F(R.ANTON, 90), fill=(200, 16, 30, int(255 * a)), anchor='mm')
    img.alpha_composite(l)

def hesap2(img, t, rows):
    l, d = lay()
    for i, (ts, k, v, col) in enumerate(rows):
        a = ease((t - ts) / .4)
        if a <= 0: continue
        y = 790 + i * 160
        rr(d, (120, y, 960, y + 135), 22, (250, 250, 247, int(240 * a)))
        d.text((160, y + 68), k, font=F(R.INTER, 36), fill=(40, 40, 40, int(255 * a)), anchor='lm')
        d.text((920, y + 68), v, font=F(R.ANTON, 62), fill=col + (int(255 * a),), anchor='rm')
    img.alpha_composite(l)

def notu(img, t, s, y=1275):
    l, d = lay(); d.multiline_text((W / 2, y), s, font=F(R.INTER, 26), fill=(215, 215, 215, 235), anchor='mm', align='center', spacing=6); img.alpha_composite(l)

K = (20, 20, 20); RD = (200, 16, 30); GD = (170, 120, 0); GR = (24, 140, 70)
def kural(img, t, t0):
    l, d = lay(); a = ease((t - t0 - .3) / .4); b = ease((t - t0 - 2.4) / .4)
    if a > 0:
        rr(d, (140, 760, 940, 1080), 30, (250, 250, 247, int(245 * a)))
        d.text((W / 2, 840), 'Asgari ödeme', font=F(R.INTER, 44), fill=(30, 30, 30, int(255 * a)), anchor='mm')
        d.text((W / 2, 925), 'HARCAMANA GÖRE', font=F(R.ANTON, 66), fill=(120, 120, 120, int(255 * a)), anchor='mm')
        if b > 0:
            d.line([(250, 925), (250 + 580 * b, 925)], fill=(200, 16, 30, 255), width=10)
        if t > t0 + 3.4:
            d.text((W / 2, 1015), 'LİMİTİNE GÖRE', font=F(R.ANTON, 80), fill=(200, 16, 30, 255), anchor='mm')
    img.alpha_composite(l)

def sms(img, t, t0):
    l, d = lay(); a = ease((t - t0 - .3) / .4)
    if a > 0:
        rr(d, (150, 760, 930, 1070), 40, (235, 235, 240, int(250 * a)))
        d.text((200, 805), 'BANKA  ·  şimdi', font=F(R.INTER, 30), fill=(110, 110, 120, int(255 * a)), anchor='lm')
        d.multiline_text((200, 925), 'Kart limitiniz 105.000 TL\'ye\nyükseltilecektir. İtiraz için\n15 gün içinde bize ulaşın.', font=F(R.INTER, 38), fill=(20, 20, 20, int(255 * a)), anchor='lm', spacing=10)
    c = ease((t - t0 - 5.6) / .4)
    if c > 0:
        d.text((W / 2, 1150), 'OKUMADAN SİLİNDİ', font=F(R.ANTON, 76), fill=(229, 72, 77, int(255 * c)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * c)))
    img.alpha_composite(l)

SC = [
    (0.0, 6.6, 'face', None, [(0.0, [('Türkiye', WHT), ('TERS YÖNE GİDİYOR', RED, 1.15)])], 1180),
    (6.6, 9.8, 'face', None, [(6.6, [('Cebine etkisi', WHT), ('sonda', YEL)])], 1180),
    (9.8, 13.6, 'fed', 'market', [(9.8, [('Amerika', WHT), ('yine artırdı', RED)])], 600),
    (13.6, 17.2, 'face', None, [(13.6, [('Herkes neden artırıyor?', WHT)])], 1180),
    (17.2, 23.2, 'petrol', 'market', [(17.2, [('Zincirleme zam', WHT)])], 600),
    (23.2, 26.1, 'ters', 'calc', [(23.2, [('Türkiye', WHT), ('ters yönde', RED)])], 600),
    (26.1, 28.5, 'face', None, [(26.1, [('Sakıncası ne?', WHT)])], 1180),
    (28.5, 36.8, 'dolar', 'dollar_count', [(28.5, [('Dövize kaçış', WHT)])], 600),
    (36.8, 39.2, 'face', None, [(36.8, [('Merkez Bankası', WHT), ('ne yaptı?', YEL)])], 1135),
    (39.2, 50.0, 'fonlama', 'atm', [(39.2, [('Sessiz hamle', RED, 1.1)])], 600),
    (50.0, 53.4, 'face', None, [(50.0, [('Kâğıtta indirim', WHT), ('gerçekte fren', RED)])], 1135),
    (53.4, 60.8, 'cep', 'worry', [(53.4, [('Cebine etkisi', YEL, 1.1)])], 600),
    (60.8, 65.3, 'kim', 'cash_drop', [(60.8, [('Kim kaybediyor?', WHT)])], 600),
    (65.3, 99, 'face', None, [(65.3, [('Faiz düşsün diye bekleyen', WHT), ('arkadaşına gönder', YEL)])], 1180),
]

def frame(t, fr):
    for s in SC:
        if s[0] <= t < s[1]: break
    t0, t1, kind, arg, tits, cy = s
    if kind == 'face':
        arr = face(fr, t, t0, t1); g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.6 * np.clip((g - 0.45) / 0.3, 0, 1))
    elif STIL == 'kafa': arr = np.asarray(Image.fromarray(face(fr, t, t0, t1, 1.0, 1.04).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))).astype(np.float32) * 0.4
    else: arr = R.video(arg, t, t0, t1, blur=16, dark=0.68)
    arr = (arr * 0.95) if (os.environ.get('RENK') and STIL == 'haber') else TR.bg_style(arr, STIL, t)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if kind == 'fed': bignum(ov, t, t0, '%4,25', 'ABD faizi, 9 Aralık', 'yılın ikinci artışı: +0,25 puan', RED)
    if kind == 'petrol': liste(ov, t, [(17.4, 'Savaş: petrol pahalandı', (229, 72, 77), '1'), (19.8, 'Petrol: nakliye pahalandı', AUR, '2'), (21.3, 'Nakliye: gıda pahalandı', AUR, '3')], 790)
    if kind == 'ters': hesap2(ov, t, [(23.3, 'Amerika (Fed)', 'ARTIRDI', RD), (24.3, 'Türkiye (Ekim)', 'İNDİRDİ', GR)])
    if kind == 'dolar':
        bignum(ov, t, t0, '51 TL', '1 dolar', '10 Aralık 2026', RED)
    if kind == 'fonlama':
        hesap2(ov, t, [(39.6, 'Politika faizi', '%36', K), (44.8, '26 Kasım', 'İHALE DURDU', RD), (47.4, 'Bankaların maliyeti', '%39', RD)])
    if kind == 'cep': liste(ov, t, [(55.3, 'Kredi faizi: inmesi gecikiyor', (229, 72, 77), '✕'), (56.9, 'Kart faizi: inmesi gecikiyor', (229, 72, 77), '✕'), (58.6, 'Mevduat faizi: yüksek kalıyor', G_, '✓')], 790)
    if kind == 'kim': liste(ov, t, [(61.0, 'Borcu olan: pahalıya ödüyor', (229, 72, 77), '✕'), (63.0, 'Birikimi olan: faizden kazanıyor', G_, '✓')], 820)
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
    N = int(float(os.environ.get("DUR","69.4")) * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', D + 'av.mp4',
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
    for n in range(N):
        enc.stdin.write(R.finish(frame(n / FPS, av.get(n)), n).tobytes())
    enc.stdin.close(); enc.wait()
