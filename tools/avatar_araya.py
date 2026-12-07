#!/usr/bin/env python3
"""Full Visual render'ının belli anlarına HeyGen avatarını keser.
Ses FV'den gelir (avatar aynı sesle lipsync edildi, zaman ekseni ortak).
Avatar anlarında FV'nin üst altyazı bandı avatarın üstüne 'lighten' ile bindirilir.
Kullanım: avatar_araya.py <fv.mp4> <avatar.mp4> <out.mp4> "4.70-7.40,19.30-21.55,..." [--sikis 1,3]
--sikis: hangi segmentler (0 tabanlı) yakın plan (1.14x) olsun."""
import sys, subprocess, os
from PIL import Image
fv, av, out, segs = sys.argv[1:5]
tight = set()
if '--sikis' in sys.argv: tight = {int(x) for x in sys.argv[sys.argv.index('--sikis')+1].split(',')}
S = [tuple(map(float, s.split('-'))) for s in segs.split(',')]
grad = '/tmp/av_grad3.png'
if not os.path.exists(grad):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); px = im.load()
    for y in range(0, 800):
        a = 215 if y < 380 else int(215 * max(0, 1 - (y - 380) / 420) ** 1.3)
        for x in range(1080): px[x, y] = (8, 8, 8, a)
    im.save(grad)
B0, BH = 230, 280  # altyazı bandı
def en(lst): return '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in lst) or '0'
norm = [s for i, s in enumerate(S) if i not in tight]; tig = [s for i, s in enumerate(S) if i in tight]
fc = (
 f"[1:v]fps=60,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,split[an][at0];"
 f"[at0]scale=1232:2190,crop=1080:1920:76:150[at];"
 f"[an][at]overlay=enable='{en(tig)}'[a1];"
 f"[a1][2:v]overlay=0:0[a2];"
 f"[0:v]split[f0][f1];[f1]crop=1080:{BH}:0:{B0}[band];"
 f"[band]split[bc][bm];[bm]format=gray,lut=y='clip((val-30)*5,0,255)'[m];"
 f"[bc]format=yuva444p[bc2];[bc2][m]alphamerge[bt];[a2][bt]overlay=0:{B0}[acomp];"
 f"[f0][acomp]overlay=enable='{en(S)}'[v]"
)
cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-i', fv, '-i', av, '-loop', '1', '-i', grad,
       '-filter_complex', fc, '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium',
       '-b:v', '9M', '-maxrate', '12M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-r', '60',
       '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True); print('ok', out)
