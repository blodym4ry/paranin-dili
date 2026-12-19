import json,subprocess,os
D='/home/claude/pd_work/mie'; ST=f'{D}/st'
AV=os.environ.get('AV',f'{D}/av.mp4')
S={'port':f'{ST}/39925660.mp4','robot':f'{ST}/34775736.mp4','metal':f'{ST}/41720855.mp4','ev':f'{ST}/38847577.mp4','euflag':f'{ST}/38818423.mp4',
   'liste':f'{D}/an_liste.mp4','sayac':f'{D}/an_sayac.mp4','kural':f'{D}/an_kural.mp4','pasta':f'{D}/an_pasta.mp4','harita':f'{D}/an_harita.mp4','takvim':f'{D}/an_takvim.mp4','AV':AV}
DUR=62.12
SEG=[(0,5.3,'AV',None),(5.3,9.2,'liste',0),(9.2,14.7,'sayac',0),(14.7,19.0,'AV',None),(19.0,25.8,'kural',0),(25.8,27.2,'port',1),(27.2,31.6,'pasta',0),(31.6,33.6,'robot',3),(33.6,35.6,'metal',2),(35.6,37.6,'ev',3),(37.6,43.1,'harita',0),(43.1,47.8,'AV',None),(47.8,52.3,'euflag',1),(52.3,55.2,'takvim',0),(55.2,DUR,'AV',None)]
ANIM=('liste','sayac','kural','pasta','harita','takvim')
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
# 'ın / 'un eklerini önceki kelimeye bağla
M=[]
for w in W:
    if w['w'].startswith("'") and M: M[-1]['w']+=w['w']; M[-1]['e']=w['e']
    else: M.append(dict(w))
W=[w for w in M if w['s']<62.1]
fix={}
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
CALL=[(0.0,3.3,'İNGİLTERE: LİSTEDE','Y'),(3.5,5.2,'TÜRKİYE: YOK','R'),(14.9,17.9,'SATMAK YASAK MI?','Y'),(18.0,19.0,'HAYIR','R'),(25.9,27.1,'BU NEDEN BÜYÜK?','Y'),(31.7,33.5,'ASIL TEHLİKE','R'),(33.7,37.5,'YENİ MODEL NEREDE ÜRETİLECEK?','Y'),(43.2,45.7,'ÇOĞU HABERİN ATLADIĞI DETAY','Y'),(45.9,47.7,'HENÜZ YASA DEĞİL','R'),(47.9,52.2,'18 ARALIK: TOPLANTI İPTAL','R'),(55.3,59.0,'TÜRKİYE LİSTEYE GİRECEK Mİ?','Y'),(59.5,62.0,'OTOMOTİVDE ÇALIŞANA GÖNDER','R')]
def on_av(a): return any(x[0]<=a<x[1] and x[2]=='AV' for x in SEG)
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if on_av(a) else 0},,{{\\fad(120,80)}}{txt}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
