#!/usr/bin/env python3
"""Deneme kancası birleştirici (7 Ara 2026): yeni kanca avatar klibi (kendi sesiyle) + ana videonun seçilen parçaları.
  python3 tools/deneme_kanca.py <cikti.mp4> --ana ana.mp4 [--kanca klip.mp4 --yazi "ÜST|ALT"] --parca 5.34-58.8[,a-b...] [--rakam "-%27"]
Kanca kısmı: tam ekran avatar + üstte dev başlık (y 250–520, güvenli alan) + isteğe bağlı dev rakam; altında farklı müzik yatağı (onayli_1).
Sonra tools/deneme_donustur.py ile parmak izi profili uygulanır (bu araç sadece kurgu)."""
import argparse, os, subprocess, tempfile

R = '/home/claude/paranin-dili'
FB = f'{R}/kit/fonts/ttf/inter-tight-latin-900-normal.ttf'
FI = f'{R}/kit/fonts/ttf/inter-bold-tr.ttf'
MUZ = os.environ.get('DK_MUZIK', f'{R}/kit/muzik/onayli_1.m4a')


def run(c): subprocess.run(c, check=True)


def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def esc(t): return t.replace('\\', '\\\\').replace("'", '’').replace(':', '\\:').replace(',', '\\,')


def norm(src, out, a=None, b=None):
    cmd = ['ffmpeg', '-v', 'error', '-y']
    if a is not None: cmd += ['-ss', f'{a}', '-to', f'{b}']
    cmd += ['-i', src, '-vf', 'scale=1080:1920,fps=30,format=yuv420p', '-af', 'aresample=48000,aformat=channel_layouts=stereo',
            '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', out]
    run(cmd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--ana', required=True); ap.add_argument('--kanca'); ap.add_argument('--yazi', default='')
    ap.add_argument('--rakam', default=''); ap.add_argument('--parca', required=True)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='dk_', dir='/home/claude/pd_work'); parts = []
    if a.kanca:
        H = dur(a.kanca)
        l1, l2 = (a.yazi.split('|') + [''])[:2]
        vf = 'scale=1080:1920,fps=30,eq=contrast=1.04:saturation=1.05'
        vf += f",drawbox=x=0:y=200:w=1080:h=420:color=black@0.0:t=fill"
        if l1: vf += f",drawtext=expansion=none:fontfile={FI}:text='{esc(l1)}':fontsize=64:fontcolor=white:borderw=8:bordercolor=black@0.8:x=(w-text_w)/2:y=270"
        if l2: vf += (f",drawtext=expansion=none:fontfile={FI}:text='{esc(l2)}':fontsize=84:fontcolor=white:box=1:boxcolor=0xC8102E@0.95:boxborderw=22"
                      f":x=(w-text_w)/2:y=380")
        if a.rakam: vf += (f",drawtext=expansion=none:fontfile={FI}:text='{esc(a.rakam)}':fontsize=260:fontcolor=0xFF3B30:borderw=10:bordercolor=black@0.85"
                           f":x=(w-text_w)/2:y=1020:enable='lt(t\\,{min(H, 3.2):.2f})'")
        vf += ',format=yuv420p'
        k = os.path.join(tmp, 'k.mp4')
        run(['ffmpeg', '-v', 'error', '-y', '-i', a.kanca, '-stream_loop', '-1', '-i', MUZ, '-filter_complex',
             f'[0:v]{vf}[v];[1:a]atrim=0:{H:.3f},volume=0.09,afade=t=in:d=0.3,afade=t=out:st={H - .5:.3f}:d=0.5[m];'
             f'[0:a]aresample=48000[va];[va][m]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[a]',
             '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-t', f'{H:.3f}', k])
        parts.append(k)
    for i, p in enumerate(a.parca.split(',')):
        s, e = map(float, p.split('-')); f = os.path.join(tmp, f'p{i}.mp4'); norm(a.ana, f, s, e); parts.append(f)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', a.out])
    print(a.out, round(dur(a.out), 2))


if __name__ == '__main__':
    main()
