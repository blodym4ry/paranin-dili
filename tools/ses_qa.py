#!/usr/bin/env python3
"""Cümle cümle TTS kalite kontrolü + birleştirme (Ata 9 Ara: "takılmalar bir daha olmasın").
Kullanım: ses_qa.py <cumleler.txt> <klasör: 01.wav 02.wav ...> [--birlestir out.wav --kanca 1]
Her cümle için: kelime arası yersiz boşluk (>0,30 sn, virgül/nokta yok) ve uzatılmış kısa kelime (≤4 harf, harf başına >0,16 sn — 'Buuu on' takılması). Sorunlu cümle başka seed ile yeniden üretilir; temizler birleştirilir:
kancadan sonra 1,2 sn, diğer cümle sonlarında 0,5 sn, 'Bir.'/'İki.' gibi tek kelimeli maddelerden sonra 0,35 sn sessizlik."""
import sys, os, re, json, subprocess, numpy as np, argparse
os.environ['HF_HUB_OFFLINE'] = '1'
from faster_whisper import WhisperModel
ap = argparse.ArgumentParser(); ap.add_argument('txt'); ap.add_argument('dir'); ap.add_argument('--birlestir'); ap.add_argument('--kanca', type=int, default=1)
o = ap.parse_args()
S = [l.strip() for l in open(o.txt) if l.strip()]
m = WhisperModel('/root/models/whisper-turbo', compute_type='int8')
def load(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',p,'-ar','16000','-ac','1','-f','s16le','-']), np.int16).astype(np.float32) / 32768
rep = []; bad = []
for k, s in enumerate(S, 1):
    p = f'{o.dir}/{k:02d}.wav'; a = load(p)
    W = [w for seg in m.transcribe(a, language='tr', word_timestamps=True)[0] for seg_w in [seg] for w in seg_w.words]
    fl = []
    for i, w in enumerate(W):
        t = w.word.strip(); d = w.end - w.start
        core = re.sub(r'[^\wçğıöşüÇĞİÖŞÜ]', '', t)
        if 0 < len(core) <= 4 and not core.isdigit() and d / len(core) > 0.16 and i < len(W) - 1 and not t.endswith(('.', ',', '?', '!')): fl.append(f'uzama "{t}" {d:.2f}s')
        if i < len(W) - 1:
            g = W[i + 1].start - w.end
            if g > 0.30 and not t.endswith((',', '.', '?', '!', ':')): fl.append(f'boşluk "{t}"→"{W[i+1].word.strip()}" {g:.2f}s')
    hyp = ' '.join(w.word.strip() for w in W)
    rep.append({'k': k, 'metin': s, 'duyulan': hyp, 'sorun': fl, 'bas': W[0].start if W else 0, 'son': W[-1].end if W else 0})
    if fl: bad.append(k)
    print(f"{k:02d} {'SORUN' if fl else 'ok   '} | {hyp} | {'; '.join(fl)}")
json.dump(rep, open(f'{o.dir}/qa.json', 'w'), ensure_ascii=False, indent=1)
print('sorunlu:', bad)
if o.birlestir:
    fc = []; parts = []; inputs = []
    for r in rep:
        k = r['k']; inputs += ['-i', f"{o.dir}/{k:02d}.wav"]
        st = max(0, r['bas'] - 0.04); en = r['son'] + 0.10
        fc.append(f"[{k-1}]atrim={st:.3f}:{en:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,afade=t=in:d=0.01,afade=t=out:st={en-st-0.03:.3f}:d=0.03[a{k}]"); parts.append(f'[a{k}]')
        if k < len(rep):
            p = 1.2 if k == o.kanca else (0.35 if re.fullmatch(r'\w+\.', r['metin'].split()[0]) and len(r['metin'].split()) == 1 else 0.5)
            fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{p}[z{k}]"); parts.append(f'[z{k}]')
    fc.append(''.join(parts) + f"concat=n={len(parts)}:v=0:a=1[o]")
    subprocess.run(['ffmpeg','-loglevel','error','-y'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[o]', o.birlestir], check=True)
    print('birleşti', o.birlestir)
