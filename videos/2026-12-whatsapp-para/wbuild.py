import json,subprocess,os,re
D='/home/claude/pd_work/wa'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-whatsapp-para'
ANIM=('uyari','rehber','kod','bahane','ayar','cihaz','ara'); S={'AV':f'{D}/av.mp4'}
for a in ANIM: S[a]=f'{D}/an_{a}.mp4'
DUR=47.44
SEG=[(0,3.75,'AV'),(3.75,7.55,'uyari'),(7.55,12.75,'rehber'),(12.75,14.65,'AV'),(14.65,20.85,'kod'),(20.85,23.9,'bahane'),(23.9,26.95,'AV'),(26.95,36.85,'ayar'),(36.85,41.3,'cihaz'),(41.3,45.3,'ara'),(45.3,DUR,'AV')]
lst=[]
for i,(a,b,k) in enumerate(SEG):
    o=f'{D}/seg/{i:02d}.mp4'; os.makedirs(f'{D}/seg',exist_ok=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a if k=='AV' else 0),'-i',S[k],'-t',f'{b-a:.3f}','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
R=[w for w in json.load(open(f'{D}/words_raw.json')) if w['s']<47.3]
FIX={"WhatsApp'ta":'WhatsApp da','adımı':'adımlı'}
for w in R: w['w']=FIX.get(w['w'],w['w'])
W=[]
for w in R:
    x=w['w']
    if W and (x.startswith("'") or x.startswith(',') or x.startswith('.')): W[-1]['w']+=x; W[-1]['e']=w['e']; continue
    W.append(dict(w))
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
ev=[]; g=[]
for i,w in enumerate(W):
    g.append(w); end=w['w'][-1] in '.?,!:'; carry=None
    if len(g)>=3 and not end and i<len(W)-1 and re.match(r'^[%\d]',w['w']) and len(g)>1: carry=g.pop()
    if len(g)>=3 or end or i==len(W)-1 or carry:
        words=[x['w'].rstrip('.,?!:') for x in g]; s=g[0]['s']
        nx=carry['s'] if carry else (W[i+1]['s'] if i+1<len(W) else 1e9); e=nx if nx-g[-1]['e']<0.6 else g[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(' '.join(words))}"); g=[carry] if carry else []
CALL=[(0.0,3.7,'PARAN DEĞİL, ANNENİN PARASI','R'),(12.8,14.6,'NASIL ALIYOR?','Y'),(23.95,26.9,'KODU SÖYLEDİN = HESAP GİTTİ','R'),(45.35,47.4,'ANNENE, BABANA GÖNDER','Y')]
for a,b,tx,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
cues={"muzik":0.14,"sus":[[23.45,23.9]],"sfx":[[0.0,"p_boom",0.3],[3.75,"p_whoosh_kisa",0.22],[4.2,"p_boom",0.22],[7.55,"p_whoosh_kisa",0.22],[8.0,"p_tik",0.2],[9.2,"p_tik",0.2],[10.2,"p_tik",0.2],[11.0,"p_boom",0.26],[12.75,"p_whoosh_kisa",0.22],[14.65,"p_whoosh_kisa",0.22],[17.6,"p_tik",0.2],[20.85,"p_whoosh_kisa",0.22],[22.8,"p_boom",0.24],[23.9,"p_boom",0.3],[26.95,"p_whoosh_kisa",0.22],[30.4,"p_tik",0.2],[32.4,"p_tik",0.22],[33.4,"p_boom",0.22],[36.85,"p_whoosh_kisa",0.22],[38.5,"p_tik",0.2],[39.5,"p_boom",0.22],[41.3,"p_whoosh_kisa",0.22],[42.4,"p_boom",0.22],[45.3,"p_whoosh_kisa",0.22]]}
json.dump(cues,open(f'{V}/cues.json','w'),ensure_ascii=False)
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{D}/ana.wav',f'{K}/kit/muzik/muzik_A5.m4a',f'{V}/cues.json',f'{D}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll.mp4','-i',f'{D}/mix.wav','-vf',f'ass={D}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{D}/WhatsApp_para_DENEME.mp4'],check=True)
print(' | '.join(e.split(',,')[-1] for e in ev))
