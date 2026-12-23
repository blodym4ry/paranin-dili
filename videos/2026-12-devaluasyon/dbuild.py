import json,subprocess,os,re,sys
D='/home/claude/pd_work/deval'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-devaluasyon'
VAR=os.environ.get('VAR','A')
LEAD={'B':0.2765,'C':0.2184}
dd={'A':0.0,'B':0.5966,'C':0.0810}[VAR]
S={'AVA':f'{D}/av/avA.mp4','AVH':f'{D}/av/av{VAR}.mp4'}
for a in ('tanim','hesap','faiz','borc','y2018','kkm'): S[a]=f'{D}/an/an_{a}.mp4'
MAP={'B':{'doviz':'telefon','cuzdan':'doviz','telefon':'cuzdan'},'C':{'doviz':'cuzdan','cuzdan':'telefon','telefon':'doviz'}}.get(VAR,{})
for a in ('doviz','cuzdan','telefon'): S[a]=f'{D}/flow/{MAP.get(a,a)}.mp4'
if VAR!='A' and os.path.exists(f'{D}/flow/open_{VAR}.mp4'): S['open']=f'{D}/flow/open_{VAR}.mp4'
FLOW={'doviz','cuzdan','telefon','open'}
DUR0=67.94
SEG0=[(0,7.82,'AVH',0),(7.82,10.0,'doviz',0.3),(10.0,12.22,'cuzdan',0.5),(12.22,16.30,'tanim',0),(16.30,20.36,'AVA',8.22),
      (20.36,31.58,'hesap',0),(31.58,37.40,'faiz',0),(37.40,44.85,'borc',0),(44.85,48.36,'telefon',0.5),(48.36,54.0,'y2018',0),
      (54.0,60.20,'kkm',0),(60.20,DUR0,'AVA',12.68)]
sh=lambda x: x if x==0 else x+dd
SEG=[(0,b+dd,k,s) if i==0 else (a+dd,b+dd,k,s) for i,(a,b,k,s) in enumerate(SEG0)]
if 'open' in S:
    SEG=[(0,4.2+dd,'open',0),(4.2+dd,7.82+dd,'AVH',4.2+dd)]+SEG[1:]
DUR=DUR0+dd
os.makedirs(f'{D}/seg',exist_ok=True); lst=[]
for i,(a,b,k,src) in enumerate(SEG):
    o=f'{D}/seg/{VAR}{i:02d}.mp4'
    vf='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1'
    if k in FLOW: vf+=',eq=contrast=1.04:saturation=1.03'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(src),'-i',S[k],'-t',f'{b-a:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
open(f'{D}/seg/list{VAR}.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list{VAR}.txt','-c','copy',f'{D}/broll{VAR}.mp4'],check=True)

R=json.load(open(f'{D}/tts/wA.json'))
if VAR!='A':
    H=[dict(w,s=w['s']-LEAD[VAR],e=w['e']-LEAD[VAR]) for w in json.load(open(f'{D}/tts/w{VAR}.json'))]
    R=H+[dict(w,s=w['s']+dd,e=w['e']+dd) for w in R if w['s']>=4.0]
FIX={'Tele':'TL','tele':'TL','hala':'hâlâ','faizli':'faizde'}
for w in R: w['w']=FIX.get(w['w'],w['w'])
M=[]
for w in R:
    if len(M)>=2 and re.match(r'^\d',w['w']) and M[-1]['w']=='bin' and re.match(r'^\d',M[-2]['w']):
        b=M.pop(); M[-1]=dict(M[-1],w=M[-1]['w']+' bin '+w['w'],e=w['e']); continue
    M.append(dict(w))
R=M
W=[]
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
        ev.append(f"Dialogue: 0,{t(s)},{t(min(e,DUR))},Cap,,0,0,0,,{tr_up(' '.join(words))}"); g=[carry] if carry else []
HOOK={'A':'1 MİLYON TL → 16 BİN $?','B':'FAİZDEKİ PARA RİSKTE','C':'DOLAR +%20 OLURSA?'}[VAR]
CALL=[(0.0,4.2+dd,HOOK,'Y'),(4.3+dd,7.8+dd,'İLK KİM KAYBEDER?','R'),(16.35+dd,20.3+dd,'TARİHİ KİMSE BİLEMEZ','Y'),
      (60.25+dd,63.4+dd,'KUR RİSKİ SENDE','R'),(63.5+dd,DUR,'TL Mİ, DÖVİZ Mİ, ALTIN MI?','Y')]
for a,b,tx,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
for a,b,k,_ in SEG:
    if k in FLOW: ev.append(f"Dialogue: 2,{t(a)},{t(b)},Cap,,0,0,0,,{{\\an7\\pos(60,250)\\fs38\\bord4\\shad0\\alpha&H30&}}Görseller temsilidir")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs{VAR}.ass','w').write(hdr+'\n'.join(ev)+'\n')
sw=lambda s:[sh(s),'p_whoosh_kisa',0.22]
cues={"muzik":0.14,"sus":[[sh(59.9),sh(60.2)]],"sfx":[[0.0,"p_boom",0.3],sw(7.82),sw(10.0),sw(12.22),[sh(14.8),"p_boom",0.26],sw(16.30),sw(20.36),[sh(22.3),"p_tik",0.2],[sh(24.1),"p_tik",0.2],[sh(26.4),"p_boom",0.26],[sh(30.8),"p_tik",0.2],
      sw(31.58),[sh(34.2),"p_boom",0.24],sw(37.40),[sh(41.3),"p_tik",0.2],[sh(44.1),"p_boom",0.24],sw(44.85),sw(48.36),[sh(52.2),"p_boom",0.26],sw(54.0),[sh(59.5),"p_boom",0.28],sw(60.20)]}
json.dump(cues,open(f'{V}/cues{VAR}.json','w'),ensure_ascii=False)
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{D}/tts/ana_{VAR}.wav',f'{K}/kit/muzik/'+{'A':'muzik_A2','B':'muzik_A3','C':'muzik_A5'}[VAR]+'.m4a',f'{V}/cues{VAR}.json',f'{D}/mix{VAR}.wav'],check=True,stdout=subprocess.DEVNULL)
OUT=f'{D}/Deval_{VAR}.mp4'
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll{VAR}.mp4','-i',f'{D}/mix{VAR}.wav','-vf',f'ass={D}/subs{VAR}.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',OUT],check=True)
print(' | '.join(e.split(',,')[-1] for e in ev if ',Cap,' in e and 'Görseller' not in e))
