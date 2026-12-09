# Doğalgaz 1 m³ — Kübra formatı ana video kare üreticisi
# kullanım: python3 render.py OUT.mp4 [TEST t1,t2,...]
import sys, subprocess, math, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 25
D = '/home/claude/pd_work/gaz/'
FD = '/home/claude/paranin-dili/kit/fonts/ttf/'
ANTON = FD + 'anton-latin-400-normal.ttf'
INTER = FD + 'inter-bold-tr.ttf'
_fc = {}
def F(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

def up(s): return s.replace('i', 'İ').replace('ı', 'I').upper().replace('M³', 'm³')
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def lerp(a, b, x): return a + (b - a) * x

YEL, RED, GRN, WHT = (255, 212, 0), (255, 64, 52), (52, 210, 110), (255, 255, 255)

# ---------- kelimeler / altyazı ----------
WORDS = []
for ln in open(D + 'out/hg_words_v2.txt'):
    p = ln.split()
    if len(p) >= 3: WORDS.append((p[0], float(p[1]), float(p[2])))
GROUPS = []
cur = []
for i, w in enumerate(WORDS):
    if cur and (w[1] - cur[-1][2] > 0.32 or len(cur) >= 4): GROUPS.append(cur); cur = []
    cur.append(w)
if cur: GROUPS.append(cur)

def caption(dr, t, y=1352):
    g = None
    for k, gr in enumerate(GROUPS):
        nxt = GROUPS[k + 1][0][1] if k + 1 < len(GROUPS) else 99
        if gr[0][1] - 0.05 <= t < min(nxt, gr[-1][2] + 0.6): g = gr
    if not g: return
    f = F(INTER, 50)
    toks = [w[0] for w in g]
    widths = [dr.textlength(x + ' ', font=f) for x in toks]
    tot = sum(widths); x = W / 2 - tot / 2
    for (w, a, b), wd in zip(g, widths):
        col = YEL if a - 0.03 <= t < b + 0.08 else WHT
        dr.text((x, y), w, font=f, fill=col, anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0))
        x += wd

# ---------- başlık ----------
def title(img, lines, t0, t, cy, size=118):
    a = ease((t - t0) / 0.22)
    if a <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    sc = lerp(0.86, 1.0, a)
    hgt = [int(size * sc * (l[2] if len(l) > 2 else 1)) for l in lines]
    y = cy - (sum(hgt) * 1.08) / 2
    for (txt, col, *rest), h in zip(lines, hgt):
        f = F(ANTON, h); txt = up(txt)
        while dr.textlength(txt, font=f) > 770 and h > 40: h -= 4; f = F(ANTON, h)
        dr.text((W / 2 + 6, y + h / 2 + 7), txt, font=f, fill=(0, 0, 0, 170), anchor='mm')
        dr.text((W / 2, y + h / 2), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 255))
        y += h * 1.08
    if a < 1:
        al = lay.split()[3].point(lambda v: int(v * a)); lay.putalpha(al)
    img.alpha_composite(lay)

# ---------- fotoğraflar ----------
_ph = {}
def photo(pid, t, t0, t1, blur=0, dark=0.38):
    k = (pid, blur)
    if k not in _ph:
        im = Image.open(D + f'img/{pid}.jpg').convert('RGB')
        im = im.resize((int(W * 1.12), int(H * 1.12)), Image.LANCZOS)
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
        _ph[k] = im
    im = _ph[k]
    x = (t - t0) / max(.1, t1 - t0)
    z = lerp(1.0, 1.08, x)
    cw, ch = int(im.width / z / 1.12 * 1.0), int(im.height / z / 1.12)
    cx = im.width / 2 + lerp(-14, 14, x); cy = im.height / 2 + lerp(10, -10, x)
    cr = im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx - cw / 2) + cw, int(cy - ch / 2) + ch)).resize((W, H), Image.BILINEAR)
    arr = np.asarray(cr).astype(np.float32) * (1 - dark)
    return arr

# ---------- video B-roll ----------
class Clip:
    def __init__(s, vid, blur=0, ss=0.0):
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
        if blur: vf += f",gblur=sigma={blur}"
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-stream_loop', '-1', '-ss', str(ss), '-i', D + f'vid/{vid}.mp4', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        s.n = -1; s.last = None
    def get(s, n):
        while s.n < n:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.n += 1
        return s.last
_cl = {}
def video(vid, t, t0, t1, blur=0, dark=0.30, ss=0.0):
    k = (vid, t0, blur)
    if k not in _cl: _cl[k] = Clip(vid, blur, ss)
    fr = _cl[k].get(int(round((t - t0) * FPS)))
    x = (t - t0) / max(.1, t1 - t0); z = 1 + 0.05 * x
    im = Image.fromarray(fr)
    if z > 1.002:
        cw, ch = int(W / z), int(H / z); im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
    return np.asarray(im).astype(np.float32) * (1 - dark)

# ---------- avatar ----------
class Av:
    def __init__(s, path):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-r', str(FPS), '-'], stdout=subprocess.PIPE)
        s.n = -1; s.last = None
    def get(s, n):
        while s.n < n:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.n += 1
        return s.last

def face(fr, t, t0, t1, push=0.04):
    x = (t - t0) / max(.1, t1 - t0); z = 1 + push * ease(x)
    if z <= 1.001: return fr.astype(np.float32)
    im = Image.fromarray(fr); cw, ch = int(W / z), int(H / z)
    x0, y0 = int(585 - cw * 585 / W), int(640 - ch * 640 / H)
    return np.asarray(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)).astype(np.float32)

PIPR = 112; PIPC = (752, 352)
_mask = Image.new('L', (PIPR * 2, PIPR * 2), 0); ImageDraw.Draw(_mask).ellipse((0, 0, PIPR * 2 - 1, PIPR * 2 - 1), fill=255)
def pip(img, fr, a=1.0):
    if a <= 0: return
    c = Image.fromarray(fr).crop((585 - 330, 660 - 330, 585 + 330, 660 + 330)).resize((PIPR * 2, PIPR * 2), Image.LANCZOS)
    m = _mask if a >= 1 else _mask.point(lambda v: int(v * a))
    dr = ImageDraw.Draw(img)
    dr.ellipse((PIPC[0] - PIPR - 7, PIPC[1] - PIPR - 7, PIPC[0] + PIPR + 7, PIPC[1] + PIPR + 7), fill=(212, 170, 60, int(255 * a)))
    img.paste(c, (PIPC[0] - PIPR, PIPC[1] - PIPR), m)

# ---------- kart / sayaç / bar ----------
def fmt(v): return f'{int(round(v)):,}'.replace(',', '.')

def rr(dr, box, r, fill, outline=None, w=0): dr.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)

def odo(dr, val, cx, cy, roll=0.0):
    s = f'{val:05d}'; bw, bh = 92, 120; x0 = cx - (bw * 5 + 8 * 4) / 2
    rr(dr, (x0 - 22, cy - bh / 2 - 22, x0 + bw * 5 + 32 + 22, cy + bh / 2 + 22), 22, (24, 24, 28, 235), (90, 90, 96, 255), 3)
    for i, ch in enumerate(s):
        bx = x0 + i * (bw + 8)
        rr(dr, (bx, cy - bh / 2, bx + bw, cy + bh / 2), 10, (8, 8, 10, 255) if i < 4 else (150, 20, 16, 255))
        if i == 4 and roll > 0:
            cell = Image.new('RGBA', (bw, bh), (150, 20, 16, 255)); cd = ImageDraw.Draw(cell)
            prev = str((int(ch) - 1) % 10)
            cd.text((bw / 2, bh / 2 - (1 - roll) * bh), prev, font=F(INTER, 84), fill=WHT, anchor='mm')
            cd.text((bw / 2, bh / 2 + roll * bh), ch, font=F(INTER, 84), fill=WHT, anchor='mm')
            dr._image.paste(cell, (int(bx), int(cy - bh / 2)))
            continue
        dr.text((bx + bw / 2, cy), ch, font=F(INTER, 84), fill=WHT, anchor='mm')

def bill(dr, box, city, m3, tl, col, cnt=1.0, small=False):
    x0, y0, x1, y1 = box
    rr(dr, box, 34, (250, 250, 247, 245))
    rr(dr, (x0, y0, x1, y0 + 16), 8, col + (255,))
    cx = (x0 + x1) / 2; s = 0.62 if small else 1.0
    dr.text((cx, y0 + 70 * s), up(city), font=F(INTER, int(38 * s)), fill=(110, 110, 110), anchor='mm')
    dr.text((cx, y0 + 175 * s), f'{m3} m³', font=F(ANTON, int(118 * s)), fill=(20, 20, 22), anchor='mm')
    dr.line((x0 + 50, y0 + 265 * s, x1 - 50, y0 + 265 * s), fill=(215, 215, 210), width=3)
    dr.text((cx, y0 + 320 * s), 'FATURA', font=F(INTER, int(36 * s)), fill=(110, 110, 110), anchor='mm')
    if cnt > 0:
        dr.text((cx, y0 + 420 * s), fmt(tl * ease(cnt)) + ' TL', font=F(ANTON, int(120 * s)), fill=col, anchor='mm')

def tik_card(img, t, P):
    """P: city,a_m3,a_tl,b_m3,b_tl,tA(m3 göster),tAc(sayaç),tB,tBc,tC(karşılaştır),diff"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    city, am, atl, bm, btl, tA, tAc, tB, tBc, tC, diff = P
    if t < tC:
        if t < tB:
            odo(dr, am, W / 2, 560); a = ease((t - tA) / .3)
            bill(dr, (160, 700 + 60 * (1 - a), 860, 1200 + 60 * (1 - a)), city + ' · ARALIK', am, atl, (30, 160, 80), (t - tAc) / 1.2 if t >= tAc else 0)
        else:
            r = ease((t - tB) / .5); odo(dr, bm, W / 2, 560, roll=1 - r if r < 1 else 0)
            a = ease((t - tB) / .3)
            bill(dr, (160 + 40 * (1 - a), 700, 860 + 40 * (1 - a), 1200), city + ' · ARALIK', bm, btl, (225, 45, 35), (t - tBc) / 1.2 if t >= tBc else 0)
    else:
        a = ease((t - tC) / .35)
        bill(dr, (110, 520, 480, 840), city, am, atl, (30, 160, 80), 1, small=True)
        bill(dr, (500, 520, 870, 840), city, bm, btl, (225, 45, 35), 1, small=True)
        dr.text((W / 2, 960), up('tek 1 m³ farkı'), font=F(INTER, 46), fill=WHT, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
        f = F(ANTON, int(lerp(120, 170, a)))
        dr.text((W / 2, 1110), '+' + diff + ' TL', font=f, fill=RED, anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0))
    dr.text((W / 2, 1270), 'Yaklaşık, vergiler dahil · Aralık 2026 tarifeleri', font=F(INTER, 26), fill=(200, 200, 200), anchor='mm')
    img.alpha_composite(lay)

def kademe(img, t):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    x0, x1, y0, y1 = 130, 850, 1020, 1120; lim = 690
    dr.text((x0, y0 - 40), 'AYLIK TÜKETİM', font=F(INTER, 34), fill=(220, 220, 220), anchor='lm')
    rr(dr, (x0, y0, x1, y1), 18, (30, 30, 34, 230), (120, 120, 126, 255), 3)
    fill = lerp(x0, lim, ease((t - 18.7) / 0.9))
    over = t >= 20.15
    if over: fill = lim + 26 * ease((t - 20.15) / .25)
    col = (225, 45, 35) if over else (40, 180, 90)
    if over and t < 20.6 and int(t * 12) % 2: col = (255, 120, 100)
    rr(dr, (x0 + 6, y0 + 6, max(x0 + 30, fill), y1 - 6), 14, col + (255,))
    dr.line((lim, y0 - 24, lim, y1 + 24), fill=YEL, width=6)
    dr.text((lim, y1 + 52), 'SINIR', font=F(INTER, 34), fill=YEL, anchor='mm')
    if over:
        dr.text((fill + 4, y0 - 40), '+1 m³', font=F(INTER, 36), fill=RED, anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
        k = ease((t - 20.4) / .3)
        if k > 0:
            dr.text((W / 2, 1220), 'TÜM AY: KADEME 2', font=F(ANTON, 76), fill=(255, 90, 70, int(255 * k)), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    else:
        dr.text((W / 2, 1220), 'KADEME 1 FİYATI', font=F(ANTON, 76), fill=(90, 220, 130), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    img.alpha_composite(lay)

# ---------- sahneler ----------
IST = ('İstanbul', 259, 4637, 260, 6950, 31.7, 33.4, 35.9, 38.3, 40.4, '2.313')
ANK = ('Ankara', 420, 7350, 421, 11150, 45.7, 47.1, 49.78, 52.12, 53.4, '3.800')
SC = [
    (0.0, 4.62, 'face', None, [(0.0, [('Doğalgazda', WHT), ('1 metreküp şoku', YEL)]), (2.75, [('Bu ay faturan', WHT), ('+2.000 TL', RED, 1.25)])], 1180),
    (4.62, 5.85, 'nefes', None, [], 0),
    (5.85, 7.65, 'photo', 'v:7593918', [(5.85, [('Kombiyi neredeyse', WHT), ('hiç açmadım', YEL)])], 880),
    (7.65, 10.2, 'photo', 'v:6831473', [(7.65, [('ama fatura', WHT), ('ateş pahası', (255, 140, 40), 1.2)])], 880),
    (10.2, 12.2, 'face', None, [(10.2, [('Sebebi büyük', WHT), ('ihtimalle bu', YEL)])], 1180),
    (12.2, 15.3, 'photo', 'v:35841840', [(12.2, [("Nisan'dan beri", WHT), ('kademeli tarife', YEL)])], 880),
    (15.3, 18.6, 'photo', 16832204, [(15.3, [('Her il, her ay', WHT), ('bir tüketim sınırı', YEL)])], 880),
    (18.6, 26.5, 'kademe', 'v:35667878', [(18.6, [('Sınırı 1 m³', WHT), ('geçersen...', YEL)]), (21.6, [('Sadece fazlası', WHT), ('değil', RED)]), (23.8, [('Ayın tamamı', WHT), ('pahalı tarifeden', RED)])], 700),
    (26.5, 31.65, 'photo', 'v:35368102', [(26.5, [('Örnek:', WHT), ('İstanbul', YEL, 1.25)]), (28.5, [('Aralık sınırı', WHT), ('259 m³', YEL, 1.3)])], 880),
    (31.65, 43.4, 'bill', ('v:35506326', IST), [], 0),
    (43.4, 45.65, 'photo', 'v:34426353', [(43.4, [("Ankara'da", WHT), ('fark daha büyük', RED)])], 880),
    (45.65, 55.0, 'bill', ('v:34426353', ANK), [], 0),
    (55.0, 56.93, 'face', None, [(55.0, [('Yetkililer:', WHT), ('Kural değişmeyecek', YEL)])], 1180),
    (56.93, 60.93, 'photo', 5872386, [(56.93, [('Ayın ortasında', WHT), ('sayacına bak', YEL)])], 880),
    (60.93, 65.58, 'photo', 'v:6269000', [(60.93, [('Sınırın yarısını', WHT), ('geçtiysen', WHT), ('kombiyi ayarla', YEL)])], 880),
    (65.58, 70.03, 'photo', 'v:35502214', [(65.58, [('Senin şehrinde', WHT), ('Aralık sınırı kaç?', YEL)]), (68.33, [('Yorumlara', WHT), ('yaz', YEL, 1.3)])], 880),
    (70.03, 99, 'face', None, [(70.03, [('Kombiyi açmaya korkan', WHT), ('arkadaşına gönder', YEL)])], 1180),
]

def frame(t, fr):
    for s in SC:
        if s[0] <= t < s[1]: break
    t0, t1, kind, arg, tits, cy = s
    if kind == 'face':
        arr = face(fr, t, t0, t1)
        g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.55 * np.clip((g - 0.5) / 0.3, 0, 1))
    elif kind == 'nefes':
        x = (t - t0) / (t1 - t0)
        base = Image.fromarray(face(fr, t, 0, 4.62 + 1.23, 0.07).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
        arr = np.asarray(base).astype(np.float32) * lerp(0.35, 0.12, ease(x * 2))
    elif kind in ('photo',):
        arr = video(arg[2:], t, t0, t1) if isinstance(arg, str) else photo(arg, t, t0, t1)
    elif kind == 'kademe':
        arr = video(arg[2:], t, t0, t1, blur=14, dark=0.62) if isinstance(arg, str) else photo(arg, t, t0, t1, blur=14, dark=0.62)
    elif kind == 'bill':
        arr = video(arg[0][2:], t, t0, t1, blur=16, dark=0.66, ss=3) if isinstance(arg[0], str) else photo(arg[0], t, t0, t1, blur=16, dark=0.66)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    if kind == 'nefes':
        a = ease((t - t0 - 0.15) / 0.5)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.text((W / 2, 860), '1 m³', font=F(ANTON, int(lerp(250, 290, (t - t0) / 1.23))), fill=(255, 255, 255, int(235 * a)), anchor='mm')
        img.alpha_composite(lay)
    if kind == 'kademe': kademe(img, t)
    if kind == 'bill': tik_card(img, t, arg[1])
    cur = None
    for tt, ln in tits:
        if t >= tt: cur = (tt, ln)
    if cur: title(img, cur[1], cur[0], t, cy)
    if kind in ('photo', 'kademe', 'bill'): pip(img, fr, ease((t - t0) / 0.25))
    if kind not in ('nefes',): caption(ImageDraw.Draw(img), t)
    return img.convert('RGB')

# ---------- sinematik: vinyet + grain ----------
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.42 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1))[..., None].astype(np.float32)
rng = np.random.default_rng(7)
GR = [rng.normal(0, 7, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
def finish(img, n):
    a = np.asarray(img).astype(np.float32) * VIG
    g = GR[n % 6].repeat(2, 0).repeat(2, 1)[..., None]
    return np.clip(a + g, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    out = sys.argv[1]
    av = Av(D + 'av/av_v2.mp4')
    if len(sys.argv) > 2 and sys.argv[2] == 'TEST':
        ts = [float(x) for x in sys.argv[3].split(',')]
        ims = []
        for t in ts:
            n = int(round(t * FPS)); fr = av.get(n)
            ims.append(Image.fromarray(finish(frame(t, fr), n)).resize((270, 480)))
        sh = Image.new('RGB', (270 * min(6, len(ims)), 480 * math.ceil(len(ims) / 6)))
        for k, im in enumerate(ims): sh.paste(im, ((k % 6) * 270, (k // 6) * 480))
        sh.save(out); sys.exit()
    N = int(73.13 * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for n in range(N):
        t = n / FPS; fr = av.get(n)
        enc.stdin.write(finish(frame(t, fr), n).tobytes())
        if n % 250 == 0: print(n, flush=True)
    enc.stdin.close(); enc.wait()
