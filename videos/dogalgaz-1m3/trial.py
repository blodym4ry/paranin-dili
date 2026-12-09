# Doğalgaz denemeleri: farklı kanca + farklı gövde sırası + farklı görsel stil
# kullanım: python3 trial.py K OUT.mp4 [TEST t1,t2..]
import sys, json, subprocess, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import render as R
W, H, FPS = R.W, R.H, R.FPS
D = R.D
SEG = {'K': (5.80, 12.2), 'A1': (12.2, 15.3), 'A2': (15.3, 18.6), 'A3': (18.6, 26.5), 'B': (26.5, 43.4), 'C': (43.4, 53.6),
       'D1': (54.0, 56.93), 'D2': (56.93, 65.58), 'E1': (65.58, 70.03), 'E2': (70.03, 73.12)}
RED2 = (214, 32, 42)
T = {
 1: dict(stil='comic', govde=['A1', 'A2', 'A3', 'C', 'D2', 'E1', 'E2'],
         kanca=[(0.2, [('Komşun', R.WHT), ('259 m³', R.YEL, 1.2)]), (2.5, [('Sen', R.WHT), ('260 m³', R.RED, 1.2)]), (4.2, [('Sen öde:', R.WHT), ('+2.313 TL', R.RED, 1.3)])],
         nefes='1 m³'),
 2: dict(stil='haber', govde=['A1', 'A3', 'B', 'D1', 'D2', 'E2'],
         kanca=[(0.2, [('Ankara', R.WHT), ('421 m³ yakan', R.YEL)]), (2.6, [('420 yakandan', R.WHT)]), (4.6, [('+3.800 TL', R.RED, 1.3), ('fazla öder', R.WHT)])],
         nefes='+3.800 TL'),
 3: dict(stil='neon', govde=['B', 'A1', 'A2', 'A3', 'D1', 'E1', 'E2'],
         kanca=[(0.25, [('Sayacına', R.WHT), ('bak', R.YEL, 1.3)]), (1.7, [('1 m³ fazla =', R.WHT), ('ayın tamamı', R.YEL), ('pahalı tarife', R.RED)])],
         nefes='00260 m³'),
 4: dict(stil='pixel', govde=['A1', 'A2', 'A3', 'B', 'E1', 'E2'],
         kanca=[(0.25, [('Faturan bu ay', R.WHT), ('%50 fazla mı?', R.RED, 1.2)]), (3.3, [('Sebebi kombi', R.WHT), ('değil', R.RED)]), (5.3, [('Bu sınır', R.YEL, 1.3)])],
         nefes='%50'),
 5: dict(stil='kafa', govde=['A2', 'A3', 'B', 'D2', 'E2'],
         kanca=[(0.25, [('Kombiyi kısma', R.WHT)]), (2.2, [('Bu sayıya bak', R.YEL)]), (3.6, [('+2.000 TL', R.GRN, 1.4), ('cebinde kalsın', R.WHT)])],
         nefes='SINIR'),
}

def tr_up(s): return R.up(s)

# ---------- stil başlıkları ----------
def title_style(img, lines, t0, t, cy, stil, size=112):
    a = R.ease((t - t0) / 0.22)
    if a <= 0: return
    if stil in ('kafa',): return R.title(img, lines, t0, t, cy, 128)
    if stil == 'pixel':
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); R.title(lay, lines, t0, t, cy, size)
        sm = lay.resize((W // 5, H // 5), Image.NEAREST).resize((W, H), Image.NEAREST)
        img.alpha_composite(sm); return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    sc = R.lerp(0.9, 1.0, a)
    hs = [int(size * sc * (l[2] if len(l) > 2 else 1)) for l in lines]
    y = cy - sum(h * 1.3 for h in hs) / 2
    for (txt, col, *_), h in zip(lines, hs):
        txt = tr_up(txt); f = R.F(R.ANTON, h)
        while dr.textlength(txt, font=f) > 720 and h > 40: h -= 4; f = R.F(R.ANTON, h)
        tw = dr.textlength(txt, font=f); bx0, bx1 = W / 2 - tw / 2 - 30, W / 2 + tw / 2 + 30; by0, by1 = y - h * 0.16, y + h * 1.12
        if stil == 'comic':
            fg = (15, 15, 15) if col == R.WHT else (RED2 if col == R.RED else (15, 15, 15))
            bg = (255, 255, 255) if col == R.WHT else (255, 220, 0) if col == R.YEL else (255, 255, 255)
            dr.rectangle((bx0 + 12, by0 + 12, bx1 + 12, by1 + 12), fill=(0, 0, 0, 255))
            dr.rectangle((bx0, by0, bx1, by1), fill=bg + (255,), outline=(0, 0, 0, 255), width=7)
            dr.text((W / 2, (by0 + by1) / 2 + h * 0.08), txt, font=f, fill=fg, anchor='mm')
        elif stil == 'haber':
            bg = (250, 250, 250) if col == R.WHT else (200, 16, 30)
            fg = (12, 12, 12) if col == R.WHT else (255, 255, 255)
            dr.rectangle((bx0, by0, bx1, by1), fill=bg + (255,))
            dr.text((W / 2, (by0 + by1) / 2 + h * 0.08), txt, font=f, fill=fg, anchor='mm')
        elif stil == 'neon':
            c = (0, 240, 255) if col == R.WHT else ((255, 60, 200) if col == R.RED else (255, 230, 60))
            dr.text((W / 2, (by0 + by1) / 2), txt, font=f, fill=c + (255,), anchor='mm')
        y += h * (1.42 if stil in ('comic', 'haber') else 1.25)
    if stil == 'neon':
        glow = lay.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(glow); img.alpha_composite(glow)
        core = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(core)
        y = cy - sum(h * 1.25 for h in hs) / 2
        for (txt, col, *_), h in zip(lines, hs):
            txt = tr_up(txt); f = R.F(R.ANTON, h)
            while cd.textlength(txt, font=f) > 720 and h > 40: h -= 4; f = R.F(R.ANTON, h)
            cd.text((W / 2, y + h * 0.56), txt, font=f, fill=(255, 255, 255, 235), anchor='mm'); y += h * 1.25
        lay = Image.alpha_composite(lay, core)
    if a < 1: lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(lay)

# ---------- stil zemin ----------
yy, xx = np.mgrid[0:H, 0:W]
DOTS = ((np.sin(xx / 5.0) * np.sin(yy / 5.0)) > 0.55)[..., None]
def bg_style(arr, stil, t):
    if stil == 'comic':
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        q = ImageOps.posterize(im, 3)
        e = im.convert('L').filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 38 else 0)
        a = np.asarray(q).astype(np.float32) * 1.08
        a[np.asarray(e) > 0] = 10
        a = np.where(DOTS, a * 0.86, a)
        return a
    if stil == 'haber':
        g = arr.mean(axis=2, keepdims=True); return (g * 0.75 + arr * 0.25) * 0.9
    if stil == 'neon':
        a = arr * 0.45; a[..., 0] *= 0.55; a[..., 2] = a[..., 2] * 1.25 + 18
        grid = ((xx % 90 < 2) | (yy % 90 < 2))[..., None]
        return np.where(grid, a + np.array([0, 40, 60]), a)
    if stil == 'pixel':
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).resize((W // 12, H // 12), Image.BILINEAR)
        im = im.quantize(24, method=Image.Quantize.MEDIANCUT).convert('RGB').resize((W, H), Image.NEAREST)
        return np.asarray(im).astype(np.float32)
    return arr

def deco(img, stil, t):
    dr = ImageDraw.Draw(img)
    if stil == 'comic':
        dr.rectangle((0, 0, W - 1, H - 1), outline=(0, 0, 0), width=26)
    elif stil == 'haber':
        dr.rectangle((60, 1420, 1020, 1480), fill=(14, 14, 18))
        dr.rectangle((60, 1420, 300, 1480), fill=(200, 16, 30))
        dr.text((180, 1450), 'SON DAKİKA', font=R.F(R.INTER, 30), fill=(255, 255, 255), anchor='mm')
        msg = '  DOĞALGAZDA KADEMELİ TARİFE  •  İSTANBUL ARALIK SINIRI 259 m³  •  ANKARA 420 m³  •  1 m³ AŞIM = TÜM AY KADEME 2  •'
        f = R.F(R.INTER, 30); off = (t * 140) % dr.textlength(msg, font=f)
        lay = Image.new('RGBA', (720, 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.text((-off, 30), msg + msg, font=f, fill=(255, 255, 255), anchor='lm'); img.alpha_composite(lay, (300, 1420))
    elif stil == 'pixel':
        dr.rectangle((24, 24, W - 25, H - 25), outline=(255, 212, 0), width=12)

def pixel_layer(img):
    return img.resize((W // 4, H // 4), Image.NEAREST).resize((W, H), Image.NEAREST)

# ---------- avatar okuyucu (segmentli) ----------
class Seq(R.Clip):
    def __init__(s, path, ss=0.0):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path, '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        s.n = -1; s.last = None

def hook_words(k):
    ws = []
    for ln in open(D + f'tr/k{k}_words.txt'):
        p = ln.split(); ws.append((p[0], float(p[1]), float(p[2])))
    return ws

def cap_words(dr, t, ws, y=1352):
    cur = [w for w in ws if w[1] - 0.05 <= t]
    if not cur: return
    idx = len(cur) - 1; g0 = (idx // 4) * 4; g = ws[g0:g0 + 4]
    if t > g[-1][2] + 0.6: return
    f = R.F(R.INTER, 50); widths = [dr.textlength(w[0] + ' ', font=f) for w in g]; x = W / 2 - sum(widths) / 2
    for (w, a, b), wd in zip(g, widths):
        dr.text((x, y), w, font=f, fill=R.YEL if a - .03 <= t < b + .08 else R.WHT, anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0)); x += wd

def body_frame(s, fr, stil):
    q = 55.0 if 54.0 <= s < 55.0 else s
    for sc in R.SC:
        if sc[0] <= q < sc[1]: break
    t0, t1, kind, arg, tits, cy = sc
    if stil == 'kafa' and kind == 'photo': kind = 'face'
    if kind == 'face':
        arr = R.face(fr, s, t0, t1); g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.55 * np.clip((g - 0.5) / 0.3, 0, 1))
    elif kind == 'photo':
        arr = R.video(arg[2:], s, t0, t1) if isinstance(arg, str) else R.photo(arg, s, t0, t1)
    elif kind == 'kademe':
        arr = (np.asarray(Image.fromarray(fr).filter(ImageFilter.GaussianBlur(16))).astype(np.float32) * 0.4) if stil == 'kafa' else R.video(arg[2:], s, t0, t1, blur=14, dark=0.62)
    elif kind == 'bill':
        arr = (np.asarray(Image.fromarray(fr).filter(ImageFilter.GaussianBlur(16))).astype(np.float32) * 0.4) if stil == 'kafa' else R.video(arg[0][2:], s, t0, t1, blur=16, dark=0.66, ss=3)
    else:
        arr = R.face(fr, s, t0, t1)
    arr = bg_style(arr, stil, s)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if kind == 'kademe': R.kademe(ov, s)
    if kind == 'bill': R.tik_card(ov, s, arg[1])
    if stil == 'pixel': ov = pixel_layer(ov)
    if stil == 'neon' and kind in ('kademe', 'bill'):
        img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
    img.alpha_composite(ov)
    ta = s + 1.0 if 54.0 <= s < 55.0 else s
    cur = None
    for tt, ln in tits:
        if ta >= tt: cur = (tt, ln)
    if cur: title_style(img, cur[1], cur[0], ta, cy, stil)
    if kind in ('photo', 'kademe', 'bill') and stil != 'kafa': R.pip(img, fr, 1.0)
    return img, kind

def build(k, out, test=None):
    cfg = T[k]; stil = cfg['stil']
    meta = json.load(open(D + 'tr/kanca_meta.json'))[str(k)]
    he = meta['end'] + 0.08; bs = he + 1.2
    segs = []; o = bs
    for name in cfg['govde']:
        a, b = SEG[name]; segs.append((o, a, b)); o += b - a
    total = o + 0.3
    ws = hook_words(k)
    ah = Seq(D + f'tr/ah{k}.mp4'); cache = {}
    def src(t):
        for (o0, a, b) in segs:
            if o0 <= t < o0 + (b - a): return a + (t - o0), (o0, a)
        o0, a, b = segs[-1]; return min(b - 0.01, a + (t - o0)), (o0, a)
    def frame(t, n):
        if t < bs:
            hn = int(round(min(t, he) * FPS)); fr = ah.get(hn)
            if t < he:
                arr = R.face(fr, t, 0, he, 0.05); g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.55 * np.clip((g - 0.5) / 0.3, 0, 1))
                arr = bg_style(arr, stil, t) if stil != 'kafa' else arr
                img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
                cur = None
                for tt, ln in cfg['kanca']:
                    if t >= tt: cur = (tt, ln)
                if cur: title_style(img, cur[1], cur[0], t, 1150, stil)
                deco(img, stil, t); cap_words(ImageDraw.Draw(img), t, ws)
            else:
                x = (t - he) / 1.2
                base = Image.fromarray(fr).filter(ImageFilter.GaussianBlur(12))
                arr = np.asarray(base).astype(np.float32) * R.lerp(0.32, 0.1, R.ease(x * 2))
                img = Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                a = R.ease((t - he - 0.12) / 0.45); txt = cfg['nefes']
                f = R.F(R.ANTON, 230)
                while d.textlength(txt, font=f) > 780: f = R.F(R.ANTON, f.size - 10)
                col = {'comic': (255, 220, 0), 'haber': (255, 255, 255), 'neon': (0, 240, 255), 'pixel': (255, 212, 0), 'kafa': (255, 255, 255)}[stil]
                d.text((W / 2, 860), txt, font=f, fill=col + (int(235 * a),), anchor='mm')
                if stil == 'neon': img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(16)))
                img.alpha_composite(lay)
            return img.convert('RGB')
        s, key = src(t)
        if key not in cache:
            for kk in list(cache): cache[kk][0].p.kill()
            [c.p.kill() for c in R._cl.values()]; R._cl.clear()
            cache.clear(); cache[key] = (Seq(D + 'av/av_v2.mp4', key[1]), key[0])
        sq, o0 = cache[key]; fr = sq.get(int(round((t - o0) * FPS)))
        img, kind = body_frame(s, fr, stil)
        deco(img, stil, t)
        R.caption(ImageDraw.Draw(img), s)
        return img.convert('RGB')
    if test:
        ims = [Image.fromarray(R.finish(frame(t, int(t * FPS)), int(t * FPS))).resize((270, 480) if len(test) > 1 else (540, 960)) for t in test]
        sh = Image.new("RGB", (ims[0].width * min(6, len(ims)), ims[0].height * math.ceil(len(ims) / 6)))
        for i, im in enumerate(ims): sh.paste(im, ((i % 6) * im.width, (i // 6) * im.height))
        sh.save(out); return
    N = int(total * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for n in range(N):
        enc.stdin.write(R.finish(frame(n / FPS, n), n).tobytes())
        if n % 250 == 0: print(n, N, flush=True)
    enc.stdin.close(); enc.wait()
    json.dump({'he': he, 'bs': bs, 'segs': segs, 'total': total}, open(out + '.json', 'w'))

if __name__ == '__main__':
    k = int(sys.argv[1]); out = sys.argv[2]
    test = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 3 and sys.argv[3] == 'TEST' else None
    build(k, out, test)
