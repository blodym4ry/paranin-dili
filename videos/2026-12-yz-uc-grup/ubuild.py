import json,subprocess,re
D='/home/claude/pd_work/ucgrup'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-yz-uc-grup'
HOOK=5.75; ZOOM=3.9
R=json.load(open(f'{D}/words_raw.json')); W=[]
fix={'zekayı':'zekâyı','zeka':'zekâ','hala':'hâlâ','Gile,':"Gil'e",'-2':'İKİ','1':None}
for i,w in enumerate(R):
    x=w['w']
    if x=='1' and i+1<len(R) and R[i+1]['w']=='-2': W.append({'w':'BİR','s':w['s'],'e':w['e']}); continue
    if x=='-2': W.append({'w':'İKİ','s':w['s'],'e':w['e']}); continue
    if W and (x.startswith("'") or x.startswith(',')): W[-1]['w']+=x; W[-1]['e']=w['e']; continue
    if W and x.lower().rstrip('.,')=='milyar' and re.match(r'^\d+$',W[-1]['w']): W[-1]['w']+=' '+x; W[-1]['e']=w['e']; continue
    w=dict(w); w['w']=fix.get(x,x) or x; W.append(w)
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
for a,b,tx,c in [(0.0,3.8,'1–2 YIL GERİDESİN','R'),(4.0,5.7,'SEN HANGİ GRUPTASIN?','Y')]:
    ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]
st="Style: Cap,Poppins,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,2,2,80,80,420,1"
hdr='\n'.join(st if l.startswith('Style: Cap,') else l for l in hdr.split('\n'))+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
cues={"muzik":0.14,"sus":[[3.75,4.3],[25.4,26.05]],"sfx":[[0.0,"p_boom",0.3],[4.0,"p_boom",0.22],[5.75,"p_whoosh_kisa",0.22],[9.0,"p_tik",0.22],[10.3,"p_whoosh_kisa",0.22],[13.9,"p_tik",0.24],[15.2,"p_whoosh_kisa",0.22],[19.5,"p_whoosh_kisa",0.22],[22.1,"p_boom",0.28],[26.05,"p_boom",0.3],[31.2,"p_tik",0.24],[35.1,"p_whoosh_kisa",0.22],[37.5,"p_tik",0.24],[38.9,"p_whoosh_kisa",0.22],[42.0,"p_whoosh_kisa",0.22]]}
json.dump(cues,open(f'{V}/cues.json','w'),ensure_ascii=False)
base='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
enc=['-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p']
run=lambda a: subprocess.run(a,check=True)
run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/hook.mp4','-t',str(ZOOM),'-vf',base+',fps=30,setsar=1']+enc+[f'{D}/p0.mp4'])
run(['ffmpeg','-loglevel','error','-y','-ss',str(ZOOM),'-i',f'{D}/hook.mp4','-t',f'{HOOK-ZOOM:.3f}','-vf',base+',scale=1210:2151,crop=1080:1920:65:60,fps=30,setsar=1']+enc+[f'{D}/p0b.mp4'])
run(['ffmpeg','-loglevel','error','-y','-ss',str(HOOK),'-i',f'{D}/anim.mp4','-vf',base+',fps=30,setsar=1']+enc+[f'{D}/p1.mp4'])
open(f'{D}/list.txt','w').write(f"file '{D}/p0.mp4'\nfile '{D}/p0b.mp4'\nfile '{D}/p1.mp4'\n")
run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/list.txt','-c','copy',f'{D}/broll.mp4'])
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{D}/ana.wav',f'{K}/kit/muzik/muzik_A4.m4a',f'{V}/cues.json',f'{D}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll.mp4','-i',f'{D}/mix.wav','-vf',f'ass={D}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{D}/YZ_hangi_grup_DENEME.mp4'])
print(' | '.join(e.split(',,')[-1] for e in ev))
