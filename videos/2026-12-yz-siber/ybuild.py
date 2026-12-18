import json,subprocess,os
D='/home/claude/pd_work/yz'; ST=f'{D}/st'
AV=os.environ.get('AV',f'/home/claude/pd_work/altin/av_placeholder.mp4')
S={'hack':f'{ST}/5377683.mp4','lap':f'{ST}/8523642.mp4','code':f'{ST}/5925286.mp4','dash':f'{ST}/5377697.mp4','call':f'{ST}/6931573.mp4','worry':f'{ST}/8052328.mp4','phone':f'{ST}/7567650.mp4',
   'kilit':f'{D}/an_kilit.mp4','ikiyuz':f'{D}/an_ikiyuz.mp4','kural':f'{D}/an_kural.mp4','bildirim':f'{D}/an_bildirim.mp4','AV':AV}
DUR=58.36
SEG=[(0,7.6,'AV',None),(7.6,11.7,'hack',3),(11.7,15.2,'lap',2),(15.2,17.6,'code',1),(17.6,22.9,'kilit',0),(22.9,27.0,'ikiyuz',0),(27.0,32.7,'AV',None),(32.7,36.8,'call',1),(36.8,38.9,'worry',2),(38.9,45.5,'kural',0),(45.5,49.3,'phone',1),(49.3,54.3,'bildirim',0),(54.3,DUR,'AV',None)]
ANIM=('kilit','ikiyuz','kural','bildirim')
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
W=[w for w in M if w['s']<58.3]
fix={'zekası':'zekâsı','zeka':'zekâ','demem':'demen'}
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
CALL=[(0.0,4.6,'48 SAATTE 100+ GÜVENLİK AÇIĞI','R'),(4.7,7.5,'ÜRETİCİLERİN HABERİ YOKTU','Y'),(7.9,11.6,'İLK KİM BULACAK?','R'),(11.9,15.1,'CHROME: 140 AÇIK DAHA','Y'),(15.4,17.5,'KAÇI KAPATILDI? BELLİ DEĞİL','R'),(27.1,29.0,'SENİN PARAN NEREDE?','Y'),(29.1,32.6,'SENİ KANDIRMAK KOLAY','R'),(32.9,36.7,'SESİNİN BİRKAÇ SANİYESİ YETİYOR','R'),(36.9,38.8,'"ALO" DEMEN BİLE','Y'),(45.7,49.2,'FARK ETTİĞİN AN BİLDİR','Y'),(54.4,58.2,'MESAJLARI SİLEN ARKADAŞINA GÖNDER','R')]
def on_av(a): return any(x[0]<=a<x[1] and x[2]=='AV' for x in SEG)
for a,b,txt,c in CALL: ev.append(f"Dialogue: 1,{t(a)},{t(b)},Call{c},,0,0,{300 if on_av(a) else 0},,{{\\fad(120,80)}}{txt}")
hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
open(f'{D}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
