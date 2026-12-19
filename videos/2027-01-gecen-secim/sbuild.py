import json,subprocess,os,re
D='/home/claude/pd_work/secim'; AV=f'{D}/av.mp4'
S={'borsa':f'{D}/st/7579943.mp4','AV':AV}
ANIM=('uc','zarar','yaris','ocak','dolar','faiz')
for a in ANIM: S[a]=f'{D}/an_{a}.mp4'
DUR=55.09
SEG=[(0,4.3,'AV',None),(4.3,8.45,'uc',0),(8.45,12.2,'zarar',0),(12.2,14.3,'AV',None),(14.3,21.2,'yaris',0),(21.2,24.6,'AV',None),(24.6,29.2,'ocak',0),(29.2,30.6,'borsa',2),(30.6,37.6,'dolar',0),(37.6,40.5,'AV',None),(40.5,49.1,'faiz',0),(49.1,DUR,'AV',None)]
if os.environ.get('CUT'):
    lst=[]
    for i,(a,b,k,off) in enumerate(SEG):
        o=f'{D}/seg/{i:02d}.mp4'; dur=b-a; ss=a if k=='AV' else off
        vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
        if k not in ('AV',)+ANIM: vf+=',gblur=sigma=5,eq=brightness=-0.16:saturation=0.85,vignette=PI/5'
        vf+=',fps=30,setsar=1'
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(ss),'-i',S[k],'-t',f'{dur:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
        lst.append(f"file '{o}'")
    open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
R=json.load(open(f'{D}/words_raw.json')); W=[]
for w in R:
    x=w['w']
    if W and (x.lower().rstrip('.,') == 'bin' and re.match(r'^\d+$',W[-1]['w'])): W[-1]['w']+=' '+x; W[-1]['e']=w['e']; continue
    if W and x.startswith(','): W[-1]['w']+=x; W[-1]['e']=w['e']; continue
    W.append(dict(w))
fix={'resmi':'resmî'}
json.dump(W,open(f'{D}/words_list.json','w'),ensure_ascii=False)
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
ev=[]; grp=[]
for i,w in enumerate(W):
    grp.append(w); end=w['w'][-1] in '.?,!:'
    carry=None
    if len(grp)>=3 and not end and i<len(W)-1 and re.match(r'^[%\d]',w['w']): carry=grp.pop()
    if len(grp)>=3 or end or i==len(W)-1 or carry:
        words=[fix.get(x['w'].rstrip('.,?!:'),x['w'].rstrip('.,?!:')) for x in grp]
        s=grp[0]['s']; nx=carry['s'] if carry else (W[i+1]['s'] if i+1<len(W) else 1e9); e=nx if nx-grp[-1]['e']<0.6 else grp[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(' '.join(words))}"); grp=[carry] if carry else []
CALL=[(0.0,4.2,'GEÇEN SEÇİMDEN 2 GÜN ÖNCE','Y'),(12.3,14.2,'PEKİ 2 AY SONRA?','Y'),(21.3,24.5,'SEÇİMDEN ÖNCE KAZANILMADI','R'),(29.3,30.5,'NEDEN HEP SEÇİMDEN SONRA?','Y'),(37.7,40.4,'YİNE ERKEN SEÇİM KONUŞULUYOR','Y'),(49.2,52.2,'AYNI FİLM OYNAMAYABİLİR','R'),(52.4,55.0,'SEÇİMİ BEKLEYENE GÖNDER','Y')]
def on_av(a): return any(x[0]<=a<x[1] and x[2]=='AV' for x in SEG)
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if on_av(a) else 0},,{{\\fad(120,80)}}{txt}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
print('\n'.join(e.split(',,')[-1] for e in ev[:60]))
