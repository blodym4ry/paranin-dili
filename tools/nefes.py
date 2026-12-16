#!/usr/bin/env python3
"""Ses standardı (Ata 8 Ara): HeyGen ham sesi, cümle sonu / '...' duraklarına +0,50 sn, kancadan sonra +NEFES sn
yumuşak sessizlik ekler. Kelimelere/hıza dokunmaz. Hizalamayı da kaydırır.
  python3 tools/nefes.py <heygen_json> <voice.wav (ham)> <outdir> [--kanca-cumle 1] [--nefes 1.2] [--ek 0.5]
Çıktı: outdir/voice.wav, voice.mp3, voice.alignment.json, hg_words.txt, nefes.json (eklenen aralar)."""
import json, subprocess, sys, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument('js'); ap.add_argument('wav'); ap.add_argument('out')
ap.add_argument('--kanca-cumle', type=int, default=1); ap.add_argument('--nefes', type=float, default=1.2); ap.add_argument('--ek', type=float, default=0.5)
o = ap.parse_args()
d = json.load(open(o.js)); d = json.loads(d[0]['text']) if isinstance(d, list) else d
ch = d['original_characters']; D = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o.wav]))
# durak noktaları: '.', '?', '!' ya da '...' sonrası boşluk karakterinin ortası
ins = []; n = 0; i = 0
while i < len(ch):
    c = ch[i]['text']
    if c in '.?!':
        j = i
        while j + 1 < len(ch) and ch[j + 1]['text'] in '.?!': j += 1
        if j + 1 < len(ch) and ch[j + 1]['text'] == ' ':
            sp = ch[j + 1]; t = (sp['start_time'] + sp['end_time']) / 2
            is_sentence = not (j > i)  # '...' içi duraklama
            if ch[j]['text'] in '.?!' and (j == i or j - i >= 2): n += 1 if j == i or True else 0
            ins.append([round(t, 3), o.nefes if n == o.kanca_cumle and len(ins) == o.kanca_cumle - 1 else o.ek])
        i = j + 1
    else: i += 1
# ses
pts = [0] + [t for t, _ in ins]; fc = []; parts = []
for k, (t, e) in enumerate(ins + [(None, 0)]):
    a = pts[k]; b = t
    fc.append(f"[0]atrim=start={a}" + (f":end={b}" if b else "") + ",asetpts=PTS-STARTPTS,afade=t=in:d=0.015" + (f",afade=t=out:st={b-a-0.025:.3f}:d=0.025" if b else "") + f",aformat=sample_fmts=s16:channel_layouts=mono:sample_rates=44100[p{k}]")
    parts.append(f"[p{k}]")
    if e: fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{e},aformat=sample_fmts=s16:channel_layouts=mono:sample_rates=44100[s{k}]"); parts.append(f"[s{k}]")
fc.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[o]")
os.makedirs(o.out, exist_ok=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',o.wav,'-filter_complex',';'.join(fc),'-map','[o]',f'{o.out}/voice.wav'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{o.out}/voice.wav','-b:a','192k',f'{o.out}/voice.mp3'],check=True)
sh = lambda t: t + sum(e for p, e in ins if p <= t)
al = {"voice":{"provider":"heygen","voiceId":"53aac87758ba4784bfb3eb88ff0057df","speed":1.0,"pitchVariance":1.7,"note":"ham + duraklara sessizlik"},
      "alignment":{"characters":[c['text'] for c in ch],"character_start_times_seconds":[round(sh(c['start_time']),4) for c in ch],"character_end_times_seconds":[round(sh(c['end_time']),4) for c in ch]}}
json.dump(al, open(f'{o.out}/voice.alignment.json','w'), ensure_ascii=False)
open(f'{o.out}/hg_words.txt','w').write(''.join(f"{w['text']} {sh(w['start_time']):.3f} {sh(w['end_time']):.3f}\n" for w in d['original_words']))
json.dump(ins, open(f'{o.out}/nefes.json','w'))
print('aralar', len(ins), 'ilk', ins[:3], 'süre', round(D + sum(e for _, e in ins), 2))
