#!/usr/bin/env python3
"""Deneme Reels dönüştürücü — Instagram'ın "bu içeriği daha önce paylaştınız" kopyası tespitini aşmak için
her denemeye birden fazla parmak izi değişikliği uygular (Ata 6 Ara 2026: Kasım'da 83 denemenin 19'u ~0 izlendi;
en kötüsü yalnızca kancası değişen 21:45 denemeleriydi).

  python3 tools/deneme_donustur.py <girdi.mp4> <cikti.mp4> --profil d1|d2|d3 [--muzik yatak.mp3] [--kes BAS-SON]

Profiller (hepsi yeniden kodlar, metadata'yı siler, ilk kareyi değiştirir):
  d1  %6 yakınlaştırma (merkez kırpma) + %4 hız (ses perdesi korunur) + hafif sıcak ton + ince film greni
  d2  %8 yakınlaştırma (üstten kırpma) + %6 hız + soğuk ton/kontrast + vinyet
  d3  kısa versiyon: --kes ile parça seç (örn. 0-8.5,21-34) + %5 yakınlaştırma + %3 hız
Ayna (hflip) YOK: ekrandaki Türkçe yazı ters döner.
Kural: yeni kanca sesi / yeni ilk 3 sn / yeni müzik bu araçtan ÖNCE kurguda yapılır; bu araç son katmandır."""
import sys
sys.exit('deneme_donustur.py YASAK (Ata 8 Ara): konuşma hızını değiştiriyor. tools/deneme_kurgu.py veya tools/hizli.py kullan.')
import argparse, subprocess, tempfile, os, json

P = {
    'd1': dict(z=1.06, y='(ih-oh)/2', s=1.04, eq='eq=saturation=1.08:gamma_r=1.03:gamma_b=0.97', extra='noise=alls=4:allf=t'),
    'd2': dict(z=1.08, y='(ih-oh)*0.35', s=1.06, eq='eq=contrast=1.06:saturation=0.95:gamma_b=1.04', extra='vignette=PI/5'),
    'd3': dict(z=1.05, y='(ih-oh)/2', s=1.03, eq='eq=saturation=1.04', extra='noise=alls=3:allf=t'),
}


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def kes(src, parcalar, tmp):
    lst = os.path.join(tmp, 'k.txt'); fs = []
    for i, p in enumerate(parcalar.split(',')):
        a, b = map(float, p.split('-')); f = os.path.join(tmp, f'k{i}.mp4'); fs.append(f)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a}', '-to', f'{b}', '-i', src, '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '18', '-c:a', 'aac', '-ar', '48000', '-ac', '2', f], check=True)
    open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
    out = os.path.join(tmp, 'kes.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('girdi'); ap.add_argument('cikti')
    ap.add_argument('--profil', default='d1', choices=P); ap.add_argument('--muzik'); ap.add_argument('--kes')
    a = ap.parse_args(); c = P[a.profil]; tmp = tempfile.mkdtemp(prefix='dd_')
    src = kes(a.girdi, a.kes, tmp) if a.kes else a.girdi
    z = c['z']
    vf = (f"scale=iw*{z}:ih*{z},crop=1080:1920:(iw-1080)/2:{c['y']},"
          f"setpts=PTS/{c['s']},{c['eq']},{c['extra']},fps=30,format=yuv420p,setsar=1")
    af = f"atempo={c['s']}"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src]
    if a.muzik:
        cmd += ['-stream_loop', '-1', '-i', a.muzik]
        fc = f"[0:v]{vf}[v];[0:a]{af}[va];[1:a]volume=0.12[m];[va][m]amix=inputs=2:duration=first:normalize=0[a]"
        cmd += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]']
    else:
        cmd += ['-vf', vf, '-af', af]
    cmd += ['-map_metadata', '-1', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '160k',
            '-ar', '48000', '-movflags', '+faststart', a.cikti]
    subprocess.run(cmd, check=True)
    print(json.dumps({'cikti': a.cikti, 'profil': a.profil, 'sure': round(dur(a.cikti), 2), 'kaynak_sure': round(dur(a.girdi), 2)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
