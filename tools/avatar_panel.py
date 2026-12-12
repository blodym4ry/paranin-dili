#!/usr/bin/env python3
"""HEP VARIM avatar katmanı (RUNBOOK: PIP + HERO, güvenli alan x100–880 y220–1440).
Full Visual render'ının üstüne aynı sesle lipsync edilmiş tam boy avatar videosunu yerleştirir:
- Video boyunca sol altta yuvarlak PIP (118,1212,212) + altın halka.
- Vurgu aralıklarında HERO kart (210,510,660x908, köşe 40; iki satırlık altyazının altında kalır) + altın çerçeve; o sırada PIP gizli.
- İsteğe bağlı --fullopen S: ilk S sn (≤1,5) tam ekran, 0,4 sn'de HERO'ya küçülür (yalnız kanca açılışı).
Tam ekran avatar başka hiçbir yerde YOK.
Kullanım: avatar_panel.py <fv.mp4> <avatar.mp4> <out.mp4> "a-b,c-d" [--fullopen 1.0] [--pipfrom 3.0] [--pipcrop S:S:X:Y]"""
import sys, subprocess, os
from PIL import Image, ImageDraw
fv, av, out, segs = sys.argv[1:5]
fo = float(sys.argv[sys.argv.index('--fullopen') + 1]) if '--fullopen' in sys.argv else 0.0
H = [tuple(map(float, s.split('-'))) for s in segs.split(',') if s]
if fo: H = [(0.0, max(fo + 0.4, H[0][1] if H and H[0][0] < fo + 0.5 else fo + 0.4))] + [h for h in H if h[0] >= fo + 0.4]
GOLD = (232, 185, 49, 255)
T = '/tmp/avp'; os.makedirs(T, exist_ok=True)
def mk():
    m = Image.new('L', (212, 212), 0); ImageDraw.Draw(m).ellipse((0, 0, 211, 211), fill=255); m.save(f'{T}/pipmask.png')
    r = Image.new('RGBA', (232, 232), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
    for k, a in ((14, 40), (10, 70), (6, 110)): d.ellipse((10 - k // 2, 10 - k // 2, 221 + k // 2, 221 + k // 2), outline=(232, 185, 49, a), width=2)
    d.ellipse((5, 5, 226, 226), outline=GOLD, width=6); r.save(f'{T}/pipring.png')
    m = Image.new('L', (660, 908), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 659, 907), 40, fill=255); m.save(f'{T}/heromask.png')
    r = Image.new('RGBA', (676, 924), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
    d.rounded_rectangle((2, 2, 673, 921), 46, outline=GOLD, width=6); r.save(f'{T}/heroframe.png')
mk()
en = lambda L: '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in L) or '0'
hero = [h for h in H if not (fo and h[0] == 0.0)] if fo else H
heroall = H
PC = sys.argv[sys.argv.index('--pipcrop') + 1].replace('x', ':') if '--pipcrop' in sys.argv else '560:560:250:400'  # look'a göre: yakın çekim navy_turtleneck için 900:900:110:210 (Ata 12 Ara: kafa yuvarlağa sığmalı)
pf = float(sys.argv[sys.argv.index('--pipfrom') + 1]) if '--pipfrom' in sys.argv else 0.0
pip_off = en(heroall) + (f'+between(t,0,{pf:.3f})' if pf else '')  # --pipfrom S: ilk S sn avatar yok (Ata 11 Ara: ilk 3 sn nesne + iddia)
fc = [
 "[1:v]fps=60,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1," + ("split=3[a1][a2][a3]" if fo else "split=2[a1][a2]"),
 f"[a1]crop={PC},scale=212:212,format=yuva444p[p0];[p0][2:v]alphamerge[pip]",
 "[a2]crop=1080:1486:0:260,scale=660:908,format=yuva444p[h0];[h0][4:v]alphamerge[hero]",
 f"[0:v][pip]overlay=118:1212:enable='not({pip_off})'[v1]",
 f"[v1][3:v]overlay=108:1202:enable='not({pip_off})'[v2]",
]
if fo:
    # tam ekran açılış: 0..fo tam, fo..fo+0.4 HERO'ya küçülme (ölçek + konum interpolasyonu)
    fc += [
     f"[v2][hero]overlay=210:510:enable='between(t,{fo + 0.4:.3f},{H[0][1]:.3f})+{en(hero)}'[v3]",
     f"[v3][5:v]overlay=202:502:enable='between(t,{fo + 0.4:.3f},{H[0][1]:.3f})+{en(hero)}'[v4]",
     f"[a3]trim=0:{fo + 0.4:.3f},setpts=PTS-STARTPTS,scale=w='if(lt(t,{fo}),1080,1080-(1080-688)*(t-{fo})/0.4)':h='if(lt(t,{fo}),1920,1920-(1920-946)*(t-{fo})/0.4)':eval=frame[fz]",
     f"[v4][fz]overlay=x='if(lt(t,{fo}),0,184*(t-{fo})/0.4)':y='if(lt(t,{fo}),0,470*(t-{fo})/0.4)':eof_action=pass[v]",
    ]
else:
    fc += [f"[v2][hero]overlay=210:510:enable='{en(hero)}'[v3]", f"[v3][5:v]overlay=202:502:enable='{en(hero)}'[v]"]
cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-i', fv, '-i', av, '-loop', '1', '-i', f'{T}/pipmask.png', '-loop', '1', '-i', f'{T}/pipring.png',
       '-loop', '1', '-i', f'{T}/heromask.png', '-loop', '1', '-i', f'{T}/heroframe.png', '-filter_complex', ';'.join(fc),
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'medium', '-b:v', '7.5M', '-maxrate', '10M', '-bufsize', '18M',
       '-g', '15', '-bf', '2', '-pix_fmt', 'yuv420p', '-r', '60', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True); print('ok', out)
