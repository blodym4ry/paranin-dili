import json,subprocess,os,re
D='/home/claude/pd_work/togg'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-togg-t6x'
S={'AV':f'{D}/av.mp4'}
for a in ('fiyat','fark','takvim','acik'): S[a]=f'{D}/an/an_{a}.mp4'
MAP={'B':{'drone':'sahil','sehir':'sarj','sarj':'sehir','sahil':'drone'},'C':{'drone':'sehir','sehir':'drone','sarj':'sahil','sahil':'sarj'}}.get(os.environ.get('VAR',''),{})
for a in ('drone','sehir','sarj','sahil'): S[a]=f'{D}/flow/{MAP.get(a,a)}.mp4'
DUR=56.12
VAR=os.environ.get('VAR','')
ANA=f'{D}/ana.wav'; OUT=f'{D}/Togg_T6X_ANA.mp4'; dd=0; HOOKCALL='HERKESE TOGG?'
if VAR:
    hl=json.load(open(f'{D}/var/hlen.json'))['h'+VAR]; dd=hl-2.60
    ANA=f'{D}/var/h{VAR}_ana.wav'; OUT=f'{D}/Togg_T6X_{VAR}.mp4'; S['AV']=f'{D}/var/h{VAR}_avfull.mp4'
    HOOKCALL={'B':'600 BİN TL DAHA UCUZ','C':'1,3 MİLYONA TOGG?'}[VAR]
SEG0=[(0,2.92,'AV'),(2.92,6.92,'drone'),(6.92,10.76,'sehir'),(10.76,13.5,'AV'),(13.5,20.18,'fiyat'),(20.18,28.8,'fark'),
     (28.8,34.8,'sarj'),(34.8,39.84,'takvim'),(39.84,44.0,'AV'),(44.0,48.18,'sahil'),(48.18,51.06,'acik'),(51.06,DUR,'AV')]
SEG=[(0 if a==0 else a+dd,b+dd,k) for a,b,k in SEG0]; DUR=DUR+dd
if VAR and os.path.exists(f'{D}/flow/open_{VAR}.mp4'):
    S['open']=f'{D}/flow/open_{VAR}.mp4'; SEG[0]=(0,SEG[0][1],'open')
FLOW={'drone','sehir','sarj','sahil','open'}
lst=[]; os.makedirs(f'{D}/seg',exist_ok=True)
for i,(a,b,k) in enumerate(SEG):
    o=f'{D}/seg/{i:02d}.mp4'
    vf='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1'
    if k in FLOW: vf+=',eq=contrast=1.04:saturation=1.05'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a if k=='AV' else 0),'-i',S[k],'-t',f'{b-a:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)

R=json.load(open(f'{D}/words_raw.json'))
if VAR:
    R=json.load(open(f'{D}/var/h{VAR}_words.json'))+[dict(w,s=w['s']+dd,e=w['e']+dd) for w in R if w['s']>=2.6]
FIX={'3.':'üçüncü',"Tok'tan":"Togg'dan",'tok':'Togg','TOG,':'Togg,','TOG':'Togg','Hazirana':'Haziran\'a','yönetim':'Yönetim','kurulu':'Kurulu','başkanı':'Başkanı'}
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
        e=min(e,DUR)
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(' '.join(words))}"); g=[carry] if carry else []
CALL=[(0.0,2.9,HOOKCALL,'Y'),(2.95,6.9,'YENİ MODEL: T6X','Y'),(6.95,10.7,'ŞEHİR İÇİ KÜÇÜK SUV','Y'),(10.8,13.45,'NEDEN GÜNDEMDE?','R'),
      (28.85,34.75,'CATL ORTAKLIĞI','Y'),(39.9,43.95,'KESİN DEĞİL, HEDEF','R'),(44.05,48.1,'FİYAT DEĞİŞEBİLİR','R'),(51.1,DUR,'SEN ALIR MIYDIN?','Y')]
CALL=[(a if a==0 else a+dd,b+dd if b<DUR-dd-0.01 else DUR,tx,c) for a,b,tx,c in CALL]
for a,b,tx,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
for a,b,k in SEG:
    if k in FLOW: ev.append(f"Dialogue: 2,{t(a)},{t(b)},Cap,,0,0,0,,{{\\an7\\pos(60,250)\\fs38\\bord4\\shad0\\alpha&H30&}}Görseller temsilidir")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
sw=lambda s:[s,'p_whoosh_kisa',0.22]
cues={"muzik":0.14,"sus":[[39.5,39.84]],"sfx":[[0.0,"p_boom",0.3],sw(2.92),sw(6.92),sw(10.76),sw(13.5),[15.3,"p_boom",0.26],[16.9,"p_tik",0.2],sw(20.18),[21.6,"p_tik",0.2],[24.8,"p_tik",0.2],[27.8,"p_boom",0.26],
      sw(28.8),sw(34.8),[35.5,"p_tik",0.2],[37.4,"p_tik",0.2],sw(39.84),[40.9,"p_boom",0.24],sw(44.0),sw(48.18),[48.3,"p_tik",0.2],[49.0,"p_tik",0.2],[50.0,"p_boom",0.24],sw(51.06)]}
cues['sus']=[[a+dd,b+dd] for a,b in cues['sus']]; cues['sfx']=[[x[0] if x[0]==0 else x[0]+dd]+x[1:] for x in cues['sfx']]
json.dump(cues,open(f'{V}/cues{VAR}.json','w'),ensure_ascii=False)
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',ANA,f'{K}/kit/muzik/'+{'':'muzik_A5','B':'muzik_A3','C':'muzik_A2'}[VAR]+'.m4a',f'{V}/cues{VAR}.json',f'{D}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll.mp4','-i',f'{D}/mix.wav','-vf',f'ass={D}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',OUT],check=True)
print(' | '.join(e.split(',,')[-1] for e in ev if ',Cap,' in e and 'Görseller' not in e))
