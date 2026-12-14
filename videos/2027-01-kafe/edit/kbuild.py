import json,subprocess,os
D='/home/claude/pd_work/kf'; U='/mnt/user-data/uploads/Downloads'
S={'tav':f'{U}/10943541-hd_1080_1920_30fps.mp4','tav2':f'{U}/14537819_1080_1920_60fps.mp4','street':f'{U}/12567118_1080_1920_59fps.mp4','latte':f'{U}/14664329_1080_1920_30fps.mp4','money':f'{U}/13736697-hd_1080_1920_24fps.mp4','empty':f'{U}/14804296_1080_1920_30fps.mp4','tea':f'{U}/12539652_1080_1920_60fps.mp4','bar':f'{U}/8935791-hd_1080_1920_25fps.mp4','job':f'{U}/6980758-hd_1080_2048_30fps.mp4','AV':f'{D}/av.mp4'}
SEG=[(0,5.3,'AV',None),(5.3,7.4,'tav',1),(7.4,10.2,'tav2',0),(10.2,15.5,'street',2),(15.5,21.0,'AV',None),(21.0,26.4,'latte',2),(26.4,29.3,'AV',None),(29.3,33.2,'money',1),(33.2,36.1,'empty',2),(36.1,41.5,'tea',2),(41.5,46.9,'bar',2),(46.9,52.7,'job',3),(52.7,55.72,'AV',None)]
lst=[]
for i,(a,b,k,off) in (enumerate(SEG) if os.environ.get('CUT') else []):
    o=f'{D}/seg/{i:02d}.mp4'; dur=b-a; ss=a if k=='AV' else off
    if k=='nurse': vf='scale=-2:1920,crop=1080:1920'
    else: vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
    if k!='AV': vf+=',eq=contrast=1.06:saturation=0.92,vignette=PI/5'
    vf+=',fps=30,setsar=1'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(ss),'-i',S[k],'-t',f'{dur:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',o],check=True)
    lst.append(f"file '{o}'")
os.environ.get('CUT') and open(f'{D}/seg/list.txt','w').write('\n'.join(lst))
os.environ.get('CUT') and subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/seg/list.txt','-c','copy',f'{D}/broll.mp4'],check=True)
# ---- ASS
W=json.load(open(f'{D}/words_list.json'))
fix={'Tepava':"TEPAV'a",'kağıt':'kâğıt','5':'beşinci'}
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
ev=[]; grp=[]
for i,w in enumerate(W):
    grp.append(w)
    end_sent=w['w'][-1] in '.?,!:'
    if len(grp)>=3 or end_sent or i==len(W)-1:
        txt=' '.join(fix.get(x['w'].strip('.,?!:'),x['w'].strip('.,?!:')) if True else '' for x in grp).replace(" .000","000").replace(" 'e","'e").replace(" 'nin","'nin").replace("62000","62.000").replace("159000","159.000")
        s=grp[0]['s']; e=W[i+1]['s'] if i+1<len(W) and W[i+1]['s']-grp[-1]['e']<0.6 else grp[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(txt)}"); grp=[]
CALL=[(0.0,5.3,'KAHVEHANE → KAFE','Y'),(7.4,10.2,'3.000+ KAHVEHANE KAPANDI','R'),(12.0,15.5,'62 BİN → 159 BİN','G'),(21.8,26.4,'LATTE 200 TL · KAHVE ~20 TL','Y'),(29.3,33.2,'KİRA · PERSONEL · MAKİNE','R'),(36.6,41.5,'DAR GELİRLİ UZAKLAŞIYOR','R'),(42.6,46.9,"HER 12 YENİ İŞTEN 1'İ",'Y')]
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if a==0.0 else 0},,{{\\fad(120,80)}}{txt}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1
Style: CallY,Poppins,92,&H00000000,&H00000000,&H0033C8F5,&H0033C8F5,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1
Style: CallR,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H003030E0,&H003030E0,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1
Style: CallG,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H0050A030,&H0050A030,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1
Style: Src,Poppins,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,2,0,8,90,90,580,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
print(len(ev),'events')
