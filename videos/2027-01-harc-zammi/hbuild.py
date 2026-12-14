import json,subprocess,os
D='/home/claude/pd_work/hz'; U='/mnt/user-data/uploads/Downloads'
S={'fire':f'{U}/10730754-hd_1080_1920_24fps.mp4','stamp':f'{U}/7308229-hd_1080_1920_24fps.mp4','phone':f'{U}/7191511-hd_1080_1920_25fps.mp4','pass':f'{U}/7009542-hd_1080_1920_25fps.mp4','airport':f'{U}/15230034_1080_1920_30fps.mp4','drive':f'{U}/9518194-hd_1080_2048_25fps.mp4','term':f'{U}/13652990_1080_1920_60fps.mp4','money':f'{U}/13736697-hd_1080_1920_24fps.mp4','counter':f'{D}/an_counter.mp4','check':f'{D}/an_check.mp4','bars':f'{D}/an_bars.mp4','AV':f'{D}/av.mp4'}
SEG=[(0,8.3,'AV',None),(8.3,12.9,'fire',2),(12.9,18.8,'stamp',1),(18.8,22.9,'phone',3),(22.9,26.8,'counter',0),(26.8,33.3,'check',0),(33.3,37.5,'pass',1),(37.5,41.9,'airport',1),(41.9,48.5,'AV',None),(48.5,52.0,'drive',2),(52.0,55.9,'bars',0),(55.9,60.1,'term',0),(60.1,63.3,'pass',6.5),(63.3,68.6,'AV',None),(68.6,73.0,'money',1),(73.0,77.61,'AV',None)]
ANIM=('counter','check','bars')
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
W=json.load(open(f'{D}/words_list.json'))
# Sözlü metinle uyumlu yazım düzeltmeleri
fix={'resmi':'Resmî','gazetede':"Gazete'de",'ocağa':"Ocak'a",'Ocağa':"Ocak'a",'yayınlandı':'yayımlandı','Aralığa':"Aralık'a"}
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
# kelimeleri birleştir: "%27" ",83" -> "%27,83"; "13" "bin" "400" sayı kalıpları; "Aralık" "'a" -> "Aralık'a"; "kadar" "ki" -> "kadarki"
M=[]
for w in W:
    x=w['w']
    if M and (x.startswith(',') and x[1:2].isdigit() or x.startswith("'")):
        M[-1]['w']+=x; M[-1]['e']=w['e']; continue
    if M and x=='ki' and M[-1]['w']=='kadar':
        M[-1]['w']='kadarki'; M[-1]['e']=w['e']; continue
    if M and x.startswith('.') and x[1:2].isdigit():
        M[-1]['w']+=x; M[-1]['e']=w['e']; continue
    M.append(dict(w))
W=M
M=[]
i=0
while i<len(W):
    w=W[i]
    if i+2<len(W) and w['w'].isdigit() and W[i+1]['w']=='bin' and W[i+2]['w'].rstrip('.,').isdigit() and len(W[i+2]['w'].rstrip('.,'))==3:
        M.append({'w':w['w']+'.'+W[i+2]['w'],'s':w['s'],'e':W[i+2]['e']}); i+=3; continue
    if M and w['w'].rstrip('.,')=='da' and M[-1]['w']=='çıkışlar':
        M[-1]['w']='çıkışlarda'+w['w'][2:]; M[-1]['e']=w['e']; i+=1; continue
    M.append(dict(w)); i+=1
W=M
ev=[]; grp=[]
for i,w in enumerate(W):
    grp.append(w)
    end_sent=w['w'][-1] in '.?,!:'
    if len(grp)>=3 or end_sent or i==len(W)-1:
        words=[]
        for x in grp:
            core=x['w'].rstrip('.,?!:'); core=fix.get(core,core); words.append(core)
        txt=' '.join(words)
        s=grp[0]['s']; e=W[i+1]['s'] if i+1<len(W) and W[i+1]['s']-grp[-1]['e']<0.6 else grp[-1]['e']+0.15
        ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(txt)}"); grp=[]
CALL=[(0.0,8.3,"1 OCAK'TAN ÖNCE YETİŞ",'Y'),(8.6,12.9,'HARÇLARA ~%28 ZAM','R'),(13.2,18.8,'RESMÎ GAZETE: %27,83','Y'),(19.0,22.9,'TELEFON KAYIT HARCI','R'),(33.6,37.5,'PASAPORT HARCI: 17.000+ TL','R'),(37.7,41.9,'DEFTERLE FARK ~4.000 TL','R'),(42.2,48.5,"RANDEVU OCAK'A KALIRSA: FARK",'R'),(48.7,52.0,'EHLİYET (OTOMOBİL)','Y'),(56.1,63.3,"HARÇ PULU: 31 ARALIK'A KADAR",'Y'),(63.6,68.6,'ORAN DÜŞÜRÜLEBİLİR','Y'),(68.8,73.0,'BEKLEMEK PAHALI','R')]
def on_av(a): return any(x[0]<=a<x[1] and x[2]=='AV' for x in SEG)
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if on_av(a) else 0},,{{\\fad(120,80)}}{txt}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1
Style: CallY,Poppins,84,&H00000000,&H00000000,&H0033C8F5,&H0033C8F5,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1
Style: CallR,Poppins,84,&H00FFFFFF,&H00FFFFFF,&H003030E0,&H003030E0,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1
Style: CallG,Poppins,84,&H00FFFFFF,&H00FFFFFF,&H0050A030,&H0050A030,1,0,0,0,100,100,0,0,3,18,0,8,90,90,430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
print(len(ev),'events')
for l in ev[:60]: print(l.split(',,')[-1])
