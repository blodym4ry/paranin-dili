#!/usr/bin/env python3
"""Avatar çakışma kontrolü: avatarsız FV render'ında PIP bölgesi (her an) ve HERO bölgesi (HERO aralıklarında)
boş mu? Boş değilse zaman damgalarını listeler. Kullanım: cakisma.py <fv.mp4> "a-b,c-d" [adim=0.2]"""
import sys, subprocess, numpy as np
fv, segs = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
H = [tuple(map(float, s.split('-'))) for s in segs.split(',') if s]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fv]))
w, h = 270, 480
raw = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-i', fv, '-vf', f'fps={1/step},scale={w}:{h},format=gray', '-f', 'rawvideo', '-'])
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w)
s = w / 1080
pip = (int(100 * s), int(1195 * s), int(345 * s), int(1440 * s))
hero = (int(202 * s), int(502 * s), int(878 * s), int(1426 * s))
bad_p, bad_h = [], []
for i, f in enumerate(fr):
    t = i * step
    inH = any(a <= t <= b for a, b in H)
    x0, y0, x1, y1 = hero if inH else pip
    reg = f[y0:y1, x0:x1].astype(int)
    if (reg > 70).mean() > 0.004:
        (bad_h if inH else bad_p).append(round(t, 1))
print(f'süre {dur:.1f}s · PIP bölgesine giren kareler: {len(bad_p)} · HERO sırasında arkada kalan içerik: {len(bad_h)}')
if bad_p: print('PIP:', bad_p[:60])
if bad_h: print('HERO:', bad_h[:60])
