import subprocess,json,os
D='/home/claude/pd_work/hz'; U='/mnt/user-data/uploads/Downloads'; P='/home/claude/paranin-dili'
R=lambda *a: subprocess.run(list(a),check=True)
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
T=[(1,None,0,'PASAPORT: +4.000 TL','R',"Yılbaşından sonra pasaport çıkaracaksan,|dört bin lirayı şimdiden kaybediyorsun."),
   (2,f'{U}/7191511-hd_1080_1920_25fps.mp4',3,'TELEFON KAYDI: +15.100 TL','R',"Yurt dışından aldığın telefonun kaydı,|bir Ocak'ta on beş bin lira pahalanıyor."),
   (3,None,0,'HARCI YATIRMAK YETMEZ','R',"Harcı yatırdım, tamam sanıyorsan yanılıyorsun.|Ocak'ta senden fark isteyecekler."),
   (4,f'{U}/10730754-hd_1080_1920_24fps.mp4',2,'SON GÜN: 31 ARALIK','Y',"Otuz bir Aralık gece yarısına kadar yapmazsan,|aynı iş için binlerce lira fazla ödeyeceksin."),
   (5,None,0,'EHLİYET: +2.500 TL','Y',"Ehliyet almayı düşünüyorsan, Ocak'ı bekleme.|İki bin beş yüz lira fark var.")]
COL={'Y':('&H00000000','&H0033C8F5'),'R':('&H00FFFFFF','&H003030E0')}
BODY0=8.3
SPLIT=(2,4)
for n,src,off,call,c,cap in [t for t in T if not os.environ.get("ONLY") or str(t[0]) in os.environ["ONLY"]]:
    h=f'{D}/tr/h{n}.wav'
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/c{n}.mp4','-vn','-ac','1','-ar','44100',h)
    hd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',h]))
    pc,bc=COL[c]
    l1,l2=cap.split('|')
    ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1
Style: Call,Poppins,96,{pc},{pc},{bc},{bc},1,0,0,0,100,100,0,0,3,20,0,8,80,80,430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.00,0:00:{hd:05.2f},Call,,0,0,0,,{tr_up(call)}
Dialogue: 0,0:00:00.00,0:00:{hd:05.2f},Cap,,0,0,0,,{tr_up(l1)}\\N{tr_up(l2)}
"""
    if n not in SPLIT: ass=ass.replace('0,8,80,80,430,1','0,8,80,80,300,1')
    if n in SPLIT: ass=ass.replace('&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1','&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,860,1')
    open(f'{D}/tr/h{n}.ass','w').write(ass)
    vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.06:saturation=0.92,vignette=PI/5,fps=30,setsar=1,'+f"ass={D}/tr/h{n}.ass:fontsdir=/usr/share/fonts/truetype/google-fonts"
    vf=vf.replace(',eq=contrast=1.06:saturation=0.92,vignette=PI/5','')
    if n in SPLIT:
        assf=f"ass={D}/tr/h{n}.ass:fontsdir=/usr/share/fonts/truetype/google-fonts"
        fc=f"[0:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960,eq=contrast=1.06:saturation=0.92,fps=30,setsar=1[t];[1:v]crop=1080:960:0:150,fps=30,setsar=1[b];[t][b]vstack=inputs=2,{assf}[v]"
        R('ffmpeg','-loglevel','error','-y','-ss',str(off),'-i',src,'-i',f'{D}/c{n}.mp4','-t',f'{hd:.3f}','-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/tr/hv{n}.mp4')
    else:
      R('ffmpeg','-loglevel','error','-y','-i',f'{D}/c{n}.mp4','-t',f'{hd:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/tr/hv{n}.mp4')
    R('ffmpeg','-loglevel','error','-y','-ss',str(BODY0),'-i',f'{D}/vsub.mp4','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'{D}/tr/body.mp4') if n==1 and not os.path.exists(f'{D}/tr/body.mp4') else None
    open(f'{D}/tr/l{n}.txt','w').write(f"file '{D}/tr/hv{n}.mp4'\nfile '{D}/tr/body.mp4'\n")
    R('ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/tr/l{n}.txt','-c','copy',f'{D}/tr/v{n}.mp4')
    # voice: hook + ana from BODY0
    R('ffmpeg','-loglevel','error','-y','-i',h,'-ss',str(BODY0),'-i',f'{D}/ana.wav','-filter_complex','[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1',f'{D}/tr/voice{n}.wav')
    cues=json.load(open(f'{D}/cues.json'))
    sfx=[[0.0,'p_boom',0.3]]+[[round(t-BODY0+hd,2),k,v] for t,k,v in cues['sfx'] if t>=BODY0]
    json.dump({'muzik':0.15,'sus':[],'sfx':sfx},open(f'{D}/tr/cues{n}.json','w'))
    R('python3',f'{P}/tools/ses_tasarim.py',f'{D}/tr/voice{n}.wav',f'{P}/kit/muzik/muzik_A3.m4a',f'{D}/tr/cues{n}.json',f'{D}/tr/raw{n}.wav')
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/tr/raw{n}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',f'{D}/tr/mix{n}.wav')
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/tr/v{n}.mp4','-i',f'{D}/tr/mix{n}.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{P}/public/2027-01-harc-zammi__t{n}.mp4')
    print(n,hd)
