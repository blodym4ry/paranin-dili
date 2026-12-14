import json,subprocess,os
D='/home/claude/pd_work/ms'; U='/mnt/user-data/uploads/Downloads'
S={'cash':f'{U}/9046233-hd_1080_1920_24fps.mp4','queue':f'{U}/15717532_1080_1920_60fps.mp4','code':f'{U}/14188115_1080_1920_25fps.mp4',
'farm':f'{U}/14863434_1080_1920_30fps.mp4','cons':f'{U}/16472362_1080_1920_30fps.mp4','nurse':f'{U}/6130120-hd_1920_1080_30fps.mp4',
'office':f'{U}/9464873-hd_1080_2048_30fps.mp4','fact':f'{U}/14742963_1080_1920_60fps.mp4','intv':f'{U}/7644024-hd_1080_2048_25fps.mp4','AV':f'{D}/av.mp4'}
SEG=[(0,5.9,'AV',None),(5.9,7.1,'cash',0.5),(7.1,15.2,'AV',None),(15.2,18.7,'queue',1.5),(18.7,22.15,'code',0),(22.15,23.65,'farm',2),
(23.65,25.1,'cons',5),(25.1,27.4,'nurse',1),(27.4,30.9,'office',0),(30.9,34.35,'code',5.5),(34.35,37.55,'AV',None),(37.55,42.0,'fact',3),
(42.0,45.6,'AV',None),(45.6,50.3,'intv',1),(50.3,54.15,'office',8),(54.15,57.4,'cash',6),(57.4,66.44,'AV',None)]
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
fix={'yazılımında':'yazılımda','zeka':'zekâ'}
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
ev=[]; grp=[]
for i,w in enumerate(W):
    grp.append(w)
    end_sent=w['w'][-1] in '.?,!:'
    if len(grp)>=3 or end_sent or i==len(W)-1:
        txt=' '.join(fix.get(x['w'].strip('.,?!:'),x['w'].strip('.,?!:')) if True else '' for x in grp).replace(" 'ye","'ye").replace(" 'ü","'ü")
        s=grp[0]['s']; e=W[i+1]['s'] if i+1<len(W) and W[i+1]['s']-grp[-1]['e']<0.6 else grp[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(txt)}"); grp=[]
CALL=[(0.0,5.9,'EN ÇOK KAYBOLACAK İŞ','Y'),(7.3,15.0,'1.500+ İŞVEREN · 2032','Y'),(16.0,18.6,'KASİYER: −11 MİLYON','R'),(19.3,22.1,'YAZILIM DEĞİL','Y'),
(22.4,23.65,'TARLA +12 MİLYON','G'),(23.9,25.1,'ŞANTİYE +10 MİLYON','G'),(25.4,27.4,'HASTANE +8 MİLYON','G'),(31.9,34.3,'WEB GELİŞTİRİCİ −%22','R'),
(38.4,42.0,'+19 MİLYON / −18 MİLYON','Y'),(51.8,54.1,'%44’Ü DE KÜÇÜLÜYOR','R'),(55.0,57.4,'BÜYÜYEN BENZER İŞ: YOK','R')]
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,0,,{{\\fad(120,80)}}{txt}")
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
