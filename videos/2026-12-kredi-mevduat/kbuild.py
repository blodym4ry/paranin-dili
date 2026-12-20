import json,subprocess,os,re
D='/home/claude/pd_work/kredi'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-kredi-mevduat'
ANIM=('ilan','boy','cevir','fark','vergi','carp'); S={'AV':f'{D}/av.mp4'}
for a in ANIM: S[a]=f'{D}/an_{a}.mp4'
DUR=47.3
SEG=[(0,3.2,'AV'),(3.2,9.3,'ilan'),(9.3,15.5,'boy'),(15.5,18.2,'AV'),(18.2,26.6,'cevir'),(26.6,31.3,'AV'),(31.3,34.4,'fark'),(34.4,37.5,'vergi'),(37.5,44.2,'carp'),(44.2,DUR,'AV')]
lst=[]
for i,(a,b,k) in enumerate(SEG):
    o=f'{D}/seg/{i:02d}.mp4'; os.makedirs(f'{D}/seg',exist_ok=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a if k=='AV' else 0),'-i',S[k],'-t',f'{b-a:.3f}','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
R=json.load(open(f'{D}/words_raw.json')); W=[]
for w in R:
    x=w['w']
    if W and (x.startswith("'") or x.startswith(',')): W[-1]['w']+=x; W[-1]['e']=w['e']; continue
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
CALL=[(0.0,3.1,'%5 DEĞİL, %61','R'),(15.6,18.1,'AYNI BİRİME ÇEVİRELİM','Y'),(26.7,31.2,'%43\'E ALIYOR, %61\'E SATIYOR','R'),(44.3,47.2,'KREDİ ÇEKECEK OLANA GÖNDER','Y')]
for a,b,tx,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
cues={"muzik":0.15,"sus":[[26.2,26.65]],"sfx":[[0.0,"p_boom",0.3],[3.2,"p_whoosh_kisa",0.22],[5.0,"p_tik",0.2],[7.6,"p_tik",0.2],[9.3,"p_whoosh_kisa",0.22],[13.3,"p_boom",0.22],[15.5,"p_whoosh_kisa",0.22],[18.2,"p_whoosh_kisa",0.22],[22.6,"p_boom",0.26],[26.0,"p_tik",0.2],[26.65,"p_boom",0.3],[31.3,"p_whoosh_kisa",0.22],[32.5,"p_tik",0.22],[34.4,"p_whoosh_kisa",0.22],[37.5,"p_whoosh_kisa",0.22],[40.2,"p_tik",0.22],[42.0,"p_boom",0.24],[44.2,"p_whoosh_kisa",0.22]]}
json.dump(cues,open(f'{V}/cues.json','w'),ensure_ascii=False)
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{D}/ana.wav',f'{K}/kit/muzik/muzik_A6.m4a',f'{V}/cues.json',f'{D}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll.mp4','-i',f'{D}/mix.wav','-vf',f'ass={D}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{D}/Kredi_mevduat_ANA.mp4'],check=True)
print(' | '.join(e.split(',,')[-1] for e in ev))
