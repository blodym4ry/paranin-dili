# "Türkiye ters yöne gidiyor" ana video kare üreticisi (render.py motorunu kullanır)
# kullanım: python3 render_ters.py OUT.mp4 [TEST t1,t2..]   | ENV AV=av/av.mp4 WORDS=out/hg_words.txt DUR=sn
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, '/home/claude/pd_work/gaz')
import render as R
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = R.W, R.H, R.FPS
D = '/home/claude/pd_work/ters/'
R.D = D
WF = os.environ.get('WORDS', 'out/hg_words.txt')
R.WORDS = []
for ln in open(D + WF):
    p = ln.split()
    if len(p) >= 3: R.WORDS.append((p[0], float(p[1]), float(p[2])))
G = []; cur = []
for w in R.WORDS:
    if cur and (w[1] - cur[-1][2] > 0.32 or len(cur) >= 4): G.append(cur); cur = []
    cur.append(w)
if cur: G.append(cur)
R.GROUPS = G
WHT, YEL, RED, GRN = R.WHT, R.YEL, R.RED, R.GRN
BLU = (90, 170, 255)
F, up, ease, lerp, rr = R.F, R.up, R.ease, R.lerp, R.rr

def lay():
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)

def txt(dr, xy, s, size, col, font=None, a=1.0, anchor='mm', stroke=6):
    dr.text(xy, s, font=F(font or R.ANTON, size), fill=col + (int(255 * a),), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def arrow(dr, cx, cy, upw, col, a=1.0, s=1.0):
    h = 60 * s; w = 46 * s
    if upw: pts = [(cx, cy - h), (cx - w, cy), (cx - w * .4, cy), (cx - w * .4, cy + h), (cx + w * .4, cy + h), (cx + w * .4, cy), (cx + w, cy)]
    else: pts = [(cx, cy + h), (cx - w, cy), (cx - w * .4, cy), (cx - w * .4, cy - h), (cx + w * .4, cy - h), (cx + w * .4, cy), (cx + w, cy)]
    dr.polygon(pts, fill=col + (int(255 * a),), outline=(0, 0, 0, int(255 * a)))

# ---- grafik sahneleri ----
def faiz_scene(img, t):
    l, dr = lay()
    rows = [(17.6, 'ABD', 'Eylül: artırdı', True), (20.0, 'İNGİLTERE', 'Kasım: artırdı', True), (22.5, 'TÜRKİYE', "Ekim: %37'den %36'ya", False)]
    y0 = 760
    for i, (ts, name, sub, upw) in enumerate(rows):
        a = ease((t - ts) / 0.35)
        if a <= 0: continue
        y = y0 + i * 180 + (1 - a) * 30
        tr = not upw
        rr(dr, (120, y, 860, y + 160), 26, ((70, 16, 16) if tr else (16, 40, 70)) + (int(225 * a),), (RED if tr else BLU) + (int(255 * a),), 4)
        arrow(dr, 200, y + 80, upw, (RED if tr else GRN), a, 0.9)
        dr.text((290, y + 58), name, font=F(R.ANTON, 64), fill=(255, 255, 255, int(255 * a)), anchor='lm')
        dr.text((290, y + 118), sub, font=F(R.INTER, 36), fill=(225, 225, 225, int(255 * a)), anchor='lm')
    img.alpha_composite(l)

DOL = [(0.0, 42.96, 'Ocak'), (0.48, 46.66, 'Haziran'), (0.9, 50.0, ''), (0.97, 50.89, ''), (1.0, 51.02, 'Aralık')]
def dolar_scene(img, t, t0):
    l, dr = lay()
    x0, x1, y0, y1 = 140, 840, 830, 1200
    rr(dr, (100, 740, 880, 1300), 28, (14, 14, 18, 215), (90, 90, 96, 255), 3)
    dr.text((130, 780), 'DOLAR/TL · 2026', font=F(R.INTER, 34), fill=(220, 220, 220, 255), anchor='lm')
    def P(x, v): return (x0 + (x1 - x0) * x, y1 - (v - 42) / (52 - 42) * (y1 - y0))
    k = ease((t - t0) / 2.0)
    xs = np.linspace(0, 1, 120)
    vs = np.interp(xs, [p[0] for p in DOL], [p[1] for p in DOL]) + np.sin(xs * 37) * 0.18 * (1 - xs * .3)
    pts = [P(x, v) for x, v in zip(xs, vs) if x <= k]
    if len(pts) > 1:
        dr.line(pts, fill=(255, 90, 70, 255), width=9, joint='curve')
        ex, ey = pts[-1]; dr.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=(255, 255, 255, 255))
        cv = np.interp(min(k, 1), [p[0] for p in DOL], [p[1] for p in DOL])
        dr.text((ex - 10, ey - 46), f'{cv:.2f}'.replace('.', ','), font=F(R.ANTON, 58), fill=(255, 255, 255, 255), anchor='rm', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    for x, v, lab in DOL:
        if lab and x <= k + 0.01:
            px, py = P(x, v); dr.text((px, y1 + 50), lab, font=F(R.INTER, 30), fill=(200, 200, 200, 255), anchor='mm')
    if k >= 1: txt(dr, (150, 850), 'Yılbaşından beri +%18,8', 40, YEL, anchor='lm', stroke=4)
    img.alpha_composite(l)

def fren_scene(img, t):
    l, dr = lay()
    for (ts, x0, lab, val, col, sub) in [(58.8, 110, 'POLİTİKA FAİZİ', '%36', BLU, 'kâğıt üzerinde'), (62.3, 500, 'BANKALARIN', '%39', RED, 'borçlanma maliyeti')]:
        a = ease((t - ts) / 0.35)
        if a <= 0: continue
        y = 740 + (1 - a) * 40
        rr(dr, (x0, y, x0 + 370, y + 430), 30, (250, 250, 247, int(245 * a)))
        rr(dr, (x0, y, x0 + 370, y + 18), 9, col + (int(255 * a),))
        dr.text((x0 + 185, y + 80), lab, font=F(R.INTER, 32), fill=(90, 90, 90, int(255 * a)), anchor='mm')
        dr.text((x0 + 185, y + 225), val, font=F(R.ANTON, 170), fill=col + (int(255 * a),), anchor='mm')
        dr.text((x0 + 185, y + 360), sub, font=F(R.INTER, 32), fill=(110, 110, 110, int(255 * a)), anchor='mm')
    a = ease((t - 64.9) / 0.3)
    if a > 0: txt(dr, (W / 2, 1255), '+3 PUAN', int(lerp(80, 110, a)), RED, a=a)
    img.alpha_composite(l)

def kur_counter(img, t, t0):
    l, dr = lay(); k = ease((t - t0) / 1.0)
    v = 42.96 + (51.02 - 42.96) * k
    txt(dr, (W / 2, 1120), f'{v:.2f} TL'.replace('.', ','), 150, RED if k > 0.98 else WHT)
    txt(dr, (W / 2, 1240), 'TÜM ZAMANLARIN REKORU', 52, YEL, a=ease((t - t0 - 1.0) / .3))
    img.alpha_composite(l)

# ---- sahne listesi (A bölümü 0–79.1) ----
SC = [
    (0.0, 2.55, 'face', None, [(0.0, [('Dolar 6 haftadır', WHT), ('aralıksız yükseliyor', YEL)])], 1180),
    (2.55, 5.45, 'kur', None, [], 0),
    (5.45, 7.45, 'nefes', None, [], 0),
    (7.45, 10.05, 'photo', 'v:ist_traffic', [(7.45, [('Türkiye', WHT, 1.2), ('ters yöne', RED, 1.35), ('gidiyor', WHT, 1.2)])], 900),
    (10.05, 14.6, 'photo', 'v:pump', [(10.05, [('İran savaşı:', WHT), ('petrol 100$ üstü', YEL)]), (12.9, [('Enflasyon', WHT), ('geri geldi', RED)])], 880),
    (14.6, 26.8, 'faiz', 'v:usflag', [(14.6, [('Dünya faiz', WHT), ('artırıyor', GRN)])], 610),
    (26.8, 28.3, 'face', None, [(26.8, [('Bu neden', WHT), ('önemli?', YEL)])], 1180),
    (28.3, 34.3, 'photo', 'v:borsa', [(28.3, [('Yabancı Türkiye’ye', WHT), ('yüksek faiz için geliyordu', YEL)])], 880),
    (34.3, 37.8, 'photo', 'v:stock_look', [(34.3, [('Fark kapanıyor', WHT), ('para çıkıyor', RED)])], 880),
    (37.8, 40.4, 'photo', 'v:dollar_count', [(37.8, [('Aynı hesabı', WHT), ('sen de yapıyorsun', YEL)])], 880),
    (40.4, 44.3, 'photo', 'v:gold', [(40.4, [('TL’den', WHT), ('dolara, altına', YEL)])], 880),
    (44.3, 53.6, 'dolar', 'v:cash_drop', [(44.3, [('İkisi birlikte', WHT), ('doları itiyor', RED)]), (47.2, [('Dolar yükselince', WHT), ('enflasyon yükseliyor', RED)]), (50.8, [('Kasım enflasyonu', WHT), ('%30,08', RED, 1.3)])], 590),
    (53.6, 55.9, 'face', None, [(53.6, [('Peki Merkez Bankası', WHT), ('ne yaptı?', YEL)])], 1180),
    (55.9, 65.8, 'fren', 'v:ist_traffic', [(55.9, [('26 Kasım:', WHT), ('sessiz fren', RED)])], 610),
    (65.8, 71.0, 'face', None, [(65.8, [('İndirdik sandık...', WHT)]), (68.5, [('Fiilen', WHT), ('+3 puan', RED, 1.3)])], 1180),
    (71.0, 75.9, 'photo', 'v:atm', [(71.0, [('Senin cebine', WHT), ('etkisi', YEL)]), (72.4, [('Mevduat faizi', WHT), ('%40’a yaklaşıyor', GRN)])], 880),
    (75.9, 79.3, 'photo', 'v:worry', [(75.9, [('Kredi faizinin', WHT), ('inmesini bekleme', RED)])], 880),
]
EXTRA = []  # B bölümü sahneleri dışarıdan eklenir

def frame(t, fr):
    for s in SC + EXTRA:
        if s[0] <= t < s[1]: break
    t0, t1, kind, arg, tits, cy = s
    if kind == 'face' or kind == 'kur':
        arr = R.face(fr, t, t0, t1)
        g = np.linspace(0, 1, H)[:, None, None]; arr = arr * (1 - 0.6 * np.clip((g - 0.45) / 0.3, 0, 1))
    elif kind == 'nefes':
        x = (t - t0) / (t1 - t0)
        base = Image.fromarray(R.face(fr, t, 0, 7.45, 0.07).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
        arr = np.asarray(base).astype(np.float32) * lerp(0.32, 0.1, ease(x * 2))
    elif kind == 'photo':
        arr = R.video(arg[2:], t, t0, t1)
    else:
        arr = R.video(arg[2:], t, t0, t1, blur=16, dark=0.66)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    if kind == 'nefes':
        l, dr = lay(); a = ease((t - t0 - 0.2) / 0.5)
        dr.text((W / 2, 880), 'SEBEBİ...', font=F(R.ANTON, 150), fill=(255, 255, 255, int(220 * a)), anchor='mm'); img.alpha_composite(l)
    if kind == 'kur': kur_counter(img, t, t0)
    if kind == 'faiz': faiz_scene(img, t)
    if kind == 'dolar': dolar_scene(img, t, t0)
    if kind == 'fren': fren_scene(img, t)
    if callable(arg): arg(img, t)
    cur = None
    for tt, ln in tits:
        if t >= tt: cur = (tt, ln)
    if cur: R.title(img, cur[1], cur[0], t, cy)
    if kind in ('photo', 'faiz', 'dolar', 'fren'): R.pip(img, fr, ease((t - t0) / 0.25))
    if kind != 'nefes': R.caption(ImageDraw.Draw(img), t)
    return img.convert('RGB')

if __name__ == '__main__':
    out = sys.argv[1]
    av = R.Av(D + os.environ.get('AV', 'av/av_a.mp4'))
    if len(sys.argv) > 2 and sys.argv[2] == 'TEST':
        ts = [float(x) for x in sys.argv[3].split(',')]; ims = []
        for t in ts:
            n = int(round(t * FPS)); ims.append(Image.fromarray(R.finish(frame(t, av.get(n)), n)).resize((270, 480)))
        sh = Image.new('RGB', (270 * min(6, len(ims)), 480 * math.ceil(len(ims) / 6)))
        for k, im in enumerate(ims): sh.paste(im, ((k % 6) * 270, (k // 6) * 480))
        sh.save(out); sys.exit()
    N = int(float(os.environ.get('DUR', '79.14')) * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for n in range(N):
        enc.stdin.write(R.finish(frame(n / FPS, av.get(n)), n).tobytes())
        if n % 250 == 0: print(n, N, flush=True)
    enc.stdin.close(); enc.wait()
