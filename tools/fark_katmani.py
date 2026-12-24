#!/usr/bin/env python3
"""Benzerlik kırma katmanı (deneme varyantları için).
Referans: eceemaltayy DhG77yPBoWy — videoya küçük "..." koy + kontrast/sıcaklık gibi ayarlarla oyna.
Kullanım: python3 tools/fark_katmani.py girdi.mp4 cikti.mp4 --seed 3 [--olc]
Seed'e göre deterministik: köşede küçük nokta işareti, kontrast/doygunluk/parlaklık/gamma,
renk sıcaklığı, %1-2.5 kırpma+yeniden ölçek, hafif keskinlik. Ses değişmez (dudak senkronu bozulmasın).
--olc: orijinal ile çıktının perceptual hash farkını (pHash, 8 kare ortalaması) yazar.
"""
import argparse, random, subprocess, json, os, tempfile

FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def params(seed):
    r = random.Random(seed * 7919 + 13)
    return dict(
        contrast=round(r.uniform(1.04, 1.12) * r.choice([1, 1]), 3),
        saturation=round(r.uniform(0.88, 1.14), 3),
        brightness=round(r.uniform(-0.03, 0.03), 3),
        gamma=round(r.uniform(0.94, 1.06), 3),
        temp=int(r.choice([r.uniform(5200, 6100), r.uniform(6900, 7900)])),
        crop=round(r.uniform(0.012, 0.025), 4),
        cx=round(r.uniform(0.2, 0.8), 2), cy=round(r.uniform(0.2, 0.8), 2),
        mark=r.choice(['...', '·', '..', '.']),
        corner=r.choice(['tl', 'tr', 'br']),
        alpha=round(r.uniform(0.35, 0.6), 2),
        sharp=round(r.uniform(0.2, 0.5), 2),
    )

def probe(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height:format=duration', '-of', 'json', p], capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]
    return s['width'], s['height'], float(j['format']['duration'])

def build(inp, out, seed):
    w, h, _ = probe(inp); P = params(seed)
    cw, ch = int(w * (1 - P['crop'])) // 2 * 2, int(h * (1 - P['crop'])) // 2 * 2
    x = int((w - cw) * P['cx']); y = int((h - ch) * P['cy'])
    # nokta: güvenli bölge dışına taşmayan, altyazı/arayüzle çakışmayan küçük köşe
    pos = {'tl': ('70', '250'), 'tr': ('w-tw-260', '250'), 'br': ('w-tw-260', 'h-th-520')}[P['corner']]
    vf = (f"crop={cw}:{ch}:{x}:{y},scale={w}:{h}:flags=lanczos,"
          f"eq=contrast={P['contrast']}:saturation={P['saturation']}:brightness={P['brightness']}:gamma={P['gamma']},"
          f"colortemperature=temperature={P['temp']}:mix=0.6,"
          f"unsharp=5:5:{P['sharp']},"
          f"drawtext=fontfile={FONT}:text='{P['mark']}':fontsize=34:fontcolor=white@{P['alpha']}:x={pos[0]}:y={pos[1]}")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', inp, '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart',
                    '-map_metadata', '-1', out], check=True)
    return P

def phash_diff(a, b, n=8):
    import imagehash
    from PIL import Image
    _, _, d = probe(a); tot = 0
    with tempfile.TemporaryDirectory() as t:
        for i in range(n):
            ts = d * (i + 0.5) / n
            for k, p in (('a', a), ('b', b)):
                subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ts:.2f}', '-i', p, '-frames:v', '1', '-y', f'{t}/{k}{i}.png'], check=True)
            tot += imagehash.phash(Image.open(f'{t}/a{i}.png')) - imagehash.phash(Image.open(f'{t}/b{i}.png'))
    return tot / n

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--seed', type=int, default=1); ap.add_argument('--olc', action='store_true')
    a = ap.parse_args(); P = build(a.inp, a.out, a.seed); print(json.dumps(P, ensure_ascii=False))
    if a.olc: print('pHash farkı (0=aynı, 64 maks):', round(phash_diff(a.inp, a.out), 1))
