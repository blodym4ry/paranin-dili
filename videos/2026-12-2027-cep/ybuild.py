import json,subprocess,os,re
D='/home/claude/pd_work/y2027'; K='/home/claude/paranin-dili'; V=f'{K}/videos/2026-12-2027-cep'
ANIM=('hedef','butce','deflator','memur','harc','ekmek'); S={'AV':f'{D}/av.mp4'}
for a in ANIM: S[a]=f'{D}/an/an_{a}.mp4'
DUR=68.03
SEG=[(0,7.3,'AV'),(7.3,15.3,'hedef'),(15.3,18.5,'AV'),(18.5,28.9,'butce'),(28.9,34.4,'deflator'),(34.4,37.2,'AV'),(37.2,46.1,'memur'),(46.1,51.5,'harc'),(51.5,53.0,'AV'),(53.0,61.3,'ekmek'),(61.3,DUR,'AV')]
lst=[]
os.makedirs(f'{D}/seg',exist_ok=True)
for i,(a,b,k) in enumerate(SEG):
    o=f'{D}/seg/{i:02d}.mp4'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(a if k=='AV' else 0),'-i',S[k],'-t',f'{b-a:.3f}','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
R=json.load(open(f'{D}/words_raw.json'))
FIX={'ayı':'ay','zammı.':'zammı,','Ocakta':'ocakta','Temmuz\'da':'temmuzda','Orta':'Orta','vadeli':'Vadeli','programda':'Program\'da'}
for i,w in enumerate(R):
    if w['w']=='programda' and i>3 and R[i-1]['w']=='önceki': continue
    w['w']=FIX.get(w['w'],w['w'])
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
CALL=[(0.0,3.9,'MAAŞ ↑  EKMEK ↓','R'),(3.95,7.25,'DEVLETİN KENDİ RAKAMLARI','Y'),(15.35,18.45,'2027 BÜTÇESİ','Y'),(34.45,37.15,'MAAŞIN NEYE GÖRE ARTIYOR?','Y'),(61.35,64.3,'ALIM GÜCÜN ERİYOR','R'),(64.35,68.0,'ZAMMINI ENFLASYONLA KIYASLA','Y')]
for a,b,tx,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,300,,{{\\fad(120,80)}}{tx}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
sw=lambda s:[s,'p_whoosh_kisa',0.22]
cues={"muzik":0.14,"sus":[[51.1,51.5]],"sfx":[[0.0,"p_boom",0.3],sw(7.3),[10.6,"p_tik",0.2],[13.9,"p_tik",0.2],[14.4,"p_boom",0.26],sw(15.3),sw(18.5),[18.9,"p_tik",0.2],[20.9,"p_tik",0.2],[22.9,"p_tik",0.2],[25.9,"p_boom",0.24],sw(28.9),[30.3,"p_tik",0.2],sw(34.4),sw(37.2),[40.2,"p_tik",0.2],[41.5,"p_tik",0.2],[42.8,"p_boom",0.22],sw(46.1),[48.9,"p_boom",0.28],sw(51.5),sw(53.0),[53.8,"p_tik",0.2],[56.8,"p_tik",0.2],[59.8,"p_boom",0.26],sw(61.3),[64.35,"p_tik",0.22]]}
json.dump(cues,open(f'{V}/cues.json','w'),ensure_ascii=False)
subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{D}/ana.wav',f'{K}/kit/muzik/muzik_A3.m4a',f'{V}/cues.json',f'{D}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/broll.mp4','-i',f'{D}/mix.wav','-vf',f'ass={D}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{D}/2027_cebin_ANA.mp4'],check=True)
print(' | '.join(e.split(',,')[-1] for e in ev))
