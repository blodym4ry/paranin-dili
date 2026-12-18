"""vurgu_qa.py <script.txt> <klasör>  — noktalama/vurgu denetimi (19 Ara 2026, Ata: "listede... Türkiye yok")
Her cümle sonunda: perde düşüyor mu (düz cümle) ; cümle içi noktada duraklama süresi ; virgülde aşırı durak.
ASILI = nokta/soru işaretinden önceki son kelimede perde düşmüyor (devam tonlaması) -> hata."""
import sys, re, subprocess, numpy as np, parselmouth
def load(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',p,'-ar','16000','-ac','1','-f','s16le','-']), np.int16).astype(np.float32) / 32768
from faster_whisper import WhisperModel
m = WhisperModel('/root/models/whisper-turbo', compute_type='int8')
lines=[l.strip() for l in open(sys.argv[1]) if l.strip()]
def f0stats(snd,t0,t1):
    p=snd.to_pitch(time_step=0.01,pitch_floor=70,pitch_ceiling=350)
    ts=p.xs(); f=p.selected_array['frequency']; k=(ts>=t0)&(ts<=t1)&(f>0)
    return f[k]
bad=0
for i,l in enumerate(lines,1):
    p=f"{sys.argv[2]}/{i:02d}.wav"; snd=parselmouth.Sound(p)
    segs,_=m.transcribe(load(p),language='tr',word_timestamps=True)
    W=[w for s in segs for w in s.words]
    allf=f0stats(snd,0,snd.duration); med=np.median(allf) if len(allf) else 0
    notes=[]
    for j,w in enumerate(W):
        tx=w.word.strip()
        last=(j==len(W)-1)
        if re.search(r'[.?!]$',tx) or last:
            f=f0stats(snd,max(w.start,w.end-0.45),w.end)
            if len(f)>=6:
                a,b=np.median(f[:len(f)//2]),np.median(f[len(f)//2:])
                endrel=b/med
                gap=(W[j+1].start-w.end) if not last else 0
                st=12*np.log2(b/a)
                flag=''
                if not tx.endswith('?') and (st>0.5 or endrel>1.05): flag='ASILI'
                if not last and gap>0.75: flag+=' UZUN-DURAK'
                if not last and gap<0.18: flag+=' DURAKSIZ'
                notes.append(f'"{tx}" eğim {st:+.1f}st son/medyan {endrel:.2f} durak {gap:.2f}s {flag}')
                if flag: bad+=1
        elif tx.endswith(',') or tx.endswith(':'):
            gap=W[j+1].start-w.end if j<len(W)-1 else 0
            if gap>0.55: notes.append(f'"{tx}" durak {gap:.2f}s UZUN-VİRGÜL'); bad+=1
    print(f'{i:02d}', ' | '.join(notes))
print('sorun sayısı:',bad)
