import json,subprocess,os,sys
D='/home/claude/pd_work/altin'; U='/mnt/user-data/uploads/Downloads'
AV=os.environ.get('AV',f'{D}/av_placeholder.mp4')
S={'hands':f'{U}/7361127-hd_1080_1920_25fps.mp4','coins':f'{U}/7082895-hd_1080_1920_24fps.mp4','chart':f'{U}/8480284-hd_1080_1920_25fps.mp4','meet':f'{U}/7644024-hd_1080_2048_25fps.mp4','nums':f'{U}/16320066_1080_1920_30fps.mp4','flag':f'{U}/4793914-hd_1080_1920_30fps.mp4','tablet':f'{U}/15005697_1080_1920_25fps.mp4',
   'takvim':f'{D}/an_takvim.mp4','ok':f'{D}/an_ok.mp4','senaryo':f'{D}/an_senaryo.mp4','sayac':f'{D}/an_sayac.mp4','AV':AV}
DUR=60.44
SEG=[(0,6.0,'AV',None),(6.0,8.1,'hands',1),(8.1,10.8,'takvim',0),(10.8,16.6,'coins',1),(16.6,20.1,'chart',2),(20.1,23.4,'meet',1),(23.4,26.1,'nums',1),(26.1,30.4,'ok',0),(30.4,32.6,'AV',None),(32.6,36.2,'flag',1),(36.2,39.5,'tablet',1),(39.5,47.5,'senaryo',0),(47.5,51.6,'sayac',0),(51.6,DUR,'AV',None)]
ANIM=('takvim','ok','senaryo','sayac')
if os.environ.get('CUT'):
    lst=[]
    for i,(a,b,k,off) in enumerate(SEG):
        o=f'{D}/seg/{i:02d}.mp4'; dur=b-a; ss=a if k=='AV' else off
        vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
        if k not in ('AV',)+ANIM: vf+=',eq=contrast=1.06:saturation=0.92,vignette=PI/5'
        vf+=',fps=30,setsar=1'
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(ss),'-i',S[k],'-t',f'{dur:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
        lst.append(f"file '{o}'")
    open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
W=[w for w in json.load(open(f'{D}/words_list.json')) if w['s']<60.25]
fix={'ocaktaki':"Ocak'taki",'düşür':'düşüş','altına':'altını','175':'175','ocak':'Ocak'}
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
ev=[]; grp=[]
for i,w in enumerate(W):
    grp.append(w); end=w['w'][-1] in '.?,!:'
    if len(grp)>=3 or end or i==len(W)-1:
        words=[fix.get(x['w'].rstrip('.,?!:'),x['w'].rstrip('.,?!:')) for x in grp]
        s=grp[0]['s']; e=W[i+1]['s'] if i+1<len(W) and W[i+1]['s']-grp[-1]['e']<0.6 else grp[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(' '.join(words))}"); grp=[]
CALL=[(0.0,5.6,'100 GRAM ALTIN: −175.000 TL','R'),(6.1,8.0,'SAT MI, BEKLE Mİ?','Y'),(11.0,16.5,'3 AYDA 321 TON ALTIN','Y'),(16.8,20.0,'FİYAT NEDEN DÜŞTÜ?','R'),(20.3,23.3,'FİYATI FONLAR BELİRLİYOR','Y'),(24.9,26.0,'FAİZ','R'),(30.5,32.5,"27 OCAK'TA NE VAR?",'Y'),(32.8,36.1,'AMERİKA: YILIN İLK FAİZ KARARI','Y'),(36.4,39.4,'DÜNYA ALTIN KONSEYİ: 2 YOL','Y'),(51.8,56.9,'BAK: 27 OCAK FAİZ KARARI','Y'),(57.2,60.3,'ALTINI OLANA GÖNDER','R')]
def on_av(a): return any(x[0]<=a<x[1] and x[2]=='AV' for x in SEG)
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if on_av(a) else 0},,{{\\fad(120,80)}}{txt}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
for l in ev: print(l.split(',,')[-1])
