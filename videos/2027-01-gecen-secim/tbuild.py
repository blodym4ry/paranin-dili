import json,subprocess,re,sys
D='/home/claude/pd_work/secim'; K='/home/claude/paranin-dili'
CFG={'t1':dict(hook=5.6,dur=29.48,grp=2,muz='A1',style="Style: Cap,Poppins,96,&H0033C8F5,&H0033C8F5,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,2,2,80,80,400,1",
        cues={"muzik":0.14,"sus":[[13.2,13.6]],"sfx":[[0.0,"p_boom",0.3],[5.6,"p_whoosh_kisa",0.22],[9.7,"p_tik",0.2],[13.6,"p_boom",0.28],[17.4,"p_tik",0.22],[19.2,"p_whoosh_kisa",0.22],[21.5,"p_tik",0.2],[23.2,"p_whoosh_kisa",0.22],[26.7,"p_whoosh_kisa",0.22]]}),
     't2':dict(hook=3.8,dur=24.63,grp=3,muz='A5',style="Style: Cap,Poppins,84,&H00FFFFFF,&H00FFFFFF,&H00151515,&H00151515,1,0,0,0,100,100,0,0,3,16,0,2,80,80,330,1",
        cues={"muzik":0.14,"sus":[[16.4,16.85]],"sfx":[[0.0,"p_boom",0.3],[3.8,"p_whoosh_kisa",0.22],[6.2,"p_tik",0.22],[8.8,"p_tik",0.22],[11.2,"p_tik",0.22],[12.6,"p_whoosh_kisa",0.22],[16.9,"p_boom",0.28],[20.5,"p_tik",0.22],[22.0,"p_whoosh_kisa",0.22]]}),
     't3':dict(hook=0,dur=25.79,grp=3,muz='A3',style="Style: Cap,Poppins,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,8,80,80,300,1",
        cues={"muzik":0.15,"sus":[],"sfx":[[0.0,"p_boom",0.26],[0.7,"p_tik",0.22],[1.6,"p_tik",0.22],[2.25,"p_tik",0.22],[4.2,"p_whoosh_kisa",0.22],[8.0,"p_whoosh_kisa",0.22],[9.1,"p_tik",0.2],[11.5,"p_tik",0.2],[14.1,"p_tik",0.2],[17.2,"p_boom",0.26],[19.2,"p_whoosh_kisa",0.22],[22.3,"p_whoosh_kisa",0.22]]})}
def t(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
for T in (sys.argv[1:] or CFG):
    c=CFG[T]; d=f'{D}/{T}'
    R=json.load(open(f'{d}/words_raw.json')); W=[]
    for w in R:
        x=w['w']
        if W and ((x.lower().rstrip('.,')=='bin' and re.match(r'^\d+$',W[-1]['w'])) ):
            W[-1]['w']+=' '+x; W[-1]['e']=w['e']; continue
        if W and (x.startswith(',') or x.startswith("'") or (x in('da','mı,','mı') and False)):
            W[-1]['w']+=x; W[-1]['e']=w['e']; continue
        if W and x.rstrip(',') in ('mı','mi','mu','mü'): W[-1]['w']+=' '+x; W[-1]['e']=w['e']; continue
        if W and x=='da' and W[-1]['w']=='Dolar': W[-1]['w']='Dolarda'; W[-1]['e']=w['e']; continue
        W.append(dict(w))
    ev=[]; g=[]
    for i,w in enumerate(W):
        g.append(w); end=w['w'][-1] in '.?,!:'; carry=None
        if len(g)>=c['grp'] and not end and i<len(W)-1 and re.match(r'^[%\d]',w['w']) and len(g)>1: carry=g.pop()
        if len(g)>=c['grp'] or end or i==len(W)-1 or carry:
            words=[x['w'].rstrip('.,?!:') for x in g]; s=g[0]['s']
            nx=carry['s'] if carry else (W[i+1]['s'] if i+1<len(W) else 1e9); e=nx if nx-g[-1]['e']<0.6 else g[-1]['e']+0.15
            ev.append(f"Dialogue: 0,{t(s)},{t(e)},Cap,,0,0,0,,{tr_up(' '.join(words))}"); g=[carry] if carry else []
    hdr=open('/home/claude/pd_work/hz/subs.ass').read().split('[Events]')[0]
    hdr='\n'.join(c['style'] if l.startswith('Style: Cap,') else l for l in hdr.split('\n'))+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    open(f'{d}/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
    json.dump(c['cues'],open(f'{K}/videos/2027-01-gecen-secim/{T}/cues.json','w'),ensure_ascii=False)
    vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
    enc=['-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p']
    if c['hook']>0:
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{d}/hook.mp4','-t',str(c['hook']),'-vf',vf]+enc+[f'{d}/p0.mp4'],check=True)
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(c['hook']),'-i',f'{d}/anim.mp4','-vf',vf]+enc+[f'{d}/p1.mp4'],check=True)
        open(f'{d}/list.txt','w').write(f"file '{d}/p0.mp4'\nfile '{d}/p1.mp4'\n")
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{d}/list.txt','-c','copy',f'{d}/broll.mp4'],check=True)
    else:
        subprocess.run(['cp',f'{d}/anim.mp4',f'{d}/broll.mp4'],check=True)
    subprocess.run(['python3',f'{K}/tools/ses_tasarim.py',f'{d}/ana.wav',f'{K}/kit/muzik/muzik_{c["muz"]}.m4a',f'{K}/videos/2027-01-gecen-secim/{T}/cues.json',f'{d}/mix.wav'],check=True,stdout=subprocess.DEVNULL)
    out=f'{D}/Gecen_secim_{T.upper()}.mp4'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{d}/broll.mp4','-i',f'{d}/mix.wav','-vf',f'ass={d}/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',out],check=True)
    print(T,' | '.join(e.split(',,')[-1] for e in ev))
