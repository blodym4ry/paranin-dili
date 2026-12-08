#!/usr/bin/env python3
"""Deneme varyasyonu kurgusu (hız/perde DEĞİŞMEZ; Ata'nın sesi ham kalır):
FV render + aynı sesle avatar + ses → [cümle sınırından kısaltma] → HEP VARIM avatar (PIP+HERO, istersen ≤1,5 sn yüzle açılış)
→ müzik + efekt (zaman damgaları kısaltmaya göre kaydırılır) → mp4.
  deneme_kurgu.py --fv FV.mp4 --avatar AV.mp4 --voice voice.mp3 --muzik muzik.m4a --cues cues.json \
      --hero "a-b,c-d" [--keep "0-30.02,34.32-36.7,43.23-999"] [--fullopen 1.2] --out OUT.mp4"""
import argparse, json, os, subprocess, tempfile
ap = argparse.ArgumentParser()
for a in ('fv', 'avatar', 'voice', 'muzik', 'cues', 'hero', 'out'): ap.add_argument('--' + a, required=True)
ap.add_argument('--keep', default=''); ap.add_argument('--fullopen', type=float, default=0)
o = ap.parse_args(); T = tempfile.mkdtemp(); TOOLS = os.path.dirname(os.path.abspath(__file__))
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
D = dur(o.voice)
keep = [tuple(min(float(x), D) for x in s.split('-')) for s in o.keep.split(',')] if o.keep else [(0, D)]
def m(t):
    acc = 0
    for a, b in keep:
        if a <= t <= b: return acc + t - a
        acc += b - a
    return None
fv, av, vo = o.fv, o.avatar, o.voice
if o.keep:
    def cut(src, dst, kind):
        # her parça ayrı kodlanır (tek filtre grafiğinde çoklu trim RAM'i patlatıyordu) → concat demuxer
        parts = []
        for i, (a, b) in enumerate(keep):
            o = os.path.join(T, f'{kind}{i}.' + ('mkv' if kind == 'v' else 'wav'))
            if kind == 'v':
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{a:.4f}', '-i', src, '-t', f'{b - a:.4f}', '-an',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', o], check=True)
            else:
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{a:.4f}', '-i', src, '-t', f'{b - a:.4f}', '-vn',
                                '-af', f'afade=t=in:d=0.02,afade=t=out:st={b - a - 0.02:.4f}:d=0.02', '-c:a', 'pcm_s16le', '-ar', '48000', o], check=True)
            parts.append(o)
        lst = os.path.join(T, kind + '.txt'); open(lst, 'w').write(''.join(f"file '{x}'\n" for x in parts))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', dst], check=True)
    fv2 = os.path.join(T, 'fv.mp4'); av2 = os.path.join(T, 'av.mp4'); vo2 = os.path.join(T, 'vo.wav')
    cut(fv, fv2, 'v'); cut(av, av2, 'v'); cut(vo, vo2, 'a')
    # avatar_panel ses haritalar 0:a ister: kesilmiş FV'ye sessiz değil, kesilmiş ses eklenir
    fva = os.path.join(T, 'fva.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', fv2, '-i', vo2, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-shortest', fva], check=True)
    fv, av, vo = fva, av2, vo2
hero = []
for s in o.hero.split(','):
    a, b = map(float, s.split('-')); b = min(b, D - 0.01); ma, mb = m(a), m(b)
    if ma is not None and mb is not None: hero.append(f'{ma:.2f}-{mb:.2f}')
c = json.load(open(o.cues))
c['sfx'] = [[m(t), n, g] for t, n, g in c['sfx'] if m(t) is not None]
c['sus'] = [[m(a), m(b)] for a, b in c.get('sus', []) if m(a) is not None and m(b) is not None]
cj = os.path.join(T, 'cues.json'); json.dump(c, open(cj, 'w'))
pan = os.path.join(T, 'pan.mp4'); mix = os.path.join(T, 'mix.wav')
cmd = ['python3', os.path.join(TOOLS, 'avatar_panel.py'), fv, av, pan, ','.join(hero)] + (['--fullopen', str(o.fullopen)] if o.fullopen else [])
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
subprocess.run(['python3', os.path.join(TOOLS, 'ses_tasarim.py'), vo, o.muzik, cj, mix], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', pan, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', o.out], check=True)
print('ok', o.out, round(dur(o.out), 2), 'sn', 'HERO:', ','.join(hero))
