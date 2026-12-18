import subprocess,json,os
D='/home/claude/pd_work/altin'; U='/mnt/user-data/uploads/Downloads'; P='/home/claude/paranin-dili'
R=lambda *a: subprocess.run(list(a),check=True)
def tr_up(x): return x.replace('i','İ').replace('ı','I').upper()
T=[(1,None,0,"27 OCAK'I TAKVİME YAZ",'Y',"Altının varsa, 27 Ocak'ı takvimine yaz.|Satmak mı beklemek mi, o gün belli olacak."),
   (2,f'{U}/7082895-hd_1080_1920_24fps.mp4',1,'3 AYDA 321 TON ALTIN','Y',"Devletler 3 ayda 321 ton altın aldı.|Fiyat yine de düştü. Neden?"),
   (3,None,0,'FİYATI KİM BELİRLİYOR?','R',"Altını düştü diye satıyorsan, önce şunu bil.|Fiyatı ne sen belirliyorsun, ne devletler."),
   (4,f'{U}/8480284-hd_1080_1920_25fps.mp4',2,'+%20 Mİ, −%15 Mİ?','R',"Altın %20 de yükselebilir, %15 de düşebilir.|Hangisi olacağı tek bir karara bağlı."),
   (5,None,0,'100 GRAM: −90.000 TL?','R',"100 gram altının için 90 bin lira daha gidebilir.|Tam tersi de olabilir.")]
COL={'Y':('&H00000000','&H0033C8F5'),'R':('&H00FFFFFF','&H003030E0')}
BODY0=5.95; SPLIT=(2,4)
if not os.path.exists(f'{D}/tr/body.mp4'):
    R('ffmpeg','-loglevel','error','-y','-ss',str(BODY0),'-i',f'{D}/vsub.mp4','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'{D}/tr/body.mp4')
for n,src,off,call,c,cap in T:
    h=f'{D}/tr/h{n}.wav'
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/c{n}.mp4','-vn','-ac','1','-ar','44100',h)
    hd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',h]))
    pc,bc=COL[c]; l1,l2=cap.split('|')
    capmv=860 if n in SPLIT else 560; callmv=430 if n in SPLIT else 300
    ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,80,80,{capmv},1
Style: Call,Poppins,92,{pc},{pc},{bc},{bc},1,0,0,0,100,100,0,0,3,20,0,8,80,80,{callmv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.00,0:00:{hd:05.2f},Call,,0,0,0,,{tr_up(call)}
Dialogue: 0,0:00:00.00,0:00:{hd/2:05.2f},Cap,,0,0,0,,{tr_up(l1)}
Dialogue: 0,0:00:{hd/2:05.2f},0:00:{hd:05.2f},Cap,,0,0,0,,{tr_up(l2)}
"""
    open(f'{D}/tr/h{n}.ass','w').write(ass)
    assf=f"ass={D}/tr/h{n}.ass:fontsdir=/usr/share/fonts/truetype/google-fonts"
    if n in SPLIT:
        fc=f"[0:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960,eq=contrast=1.06:saturation=0.92,fps=30,setsar=1[t];[1:v]crop=1080:960:0:150,fps=30,setsar=1[b];[t][b]vstack=inputs=2,{assf}[v]"
        R('ffmpeg','-loglevel','error','-y','-ss',str(off),'-i',src,'-i',f'{D}/c{n}.mp4','-t',f'{hd:.3f}','-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/tr/hv{n}.mp4')
    else:
        R('ffmpeg','-loglevel','error','-y','-i',f'{D}/c{n}.mp4','-t',f'{hd:.3f}','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,'+assf,'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/tr/hv{n}.mp4')
    open(f'{D}/tr/l{n}.txt','w').write(f"file '{D}/tr/hv{n}.mp4'\nfile '{D}/tr/body.mp4'\n")
    R('ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/tr/l{n}.txt','-c','copy',f'{D}/tr/v{n}.mp4')
    R('ffmpeg','-loglevel','error','-y','-i',h,'-ss',str(BODY0),'-i',f'{D}/ana.wav','-filter_complex','[0:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=0.25[a];[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1',f'{D}/tr/voice{n}.wav')
    cues=json.load(open(f'{D}/cues.json'))
    sh=hd-BODY0
    sfx=[[0.0,'p_boom',0.3]]+[[round(t+sh,2),k,v] for t,k,v in cues['sfx'] if t>=BODY0]
    json.dump({'muzik':0.15,'sus':[[a+sh,b+sh] for a,b in cues['sus']],'sfx':sfx},open(f'{D}/tr/cues{n}.json','w'))
    R('python3',f'{P}/tools/ses_tasarim.py',f'{D}/tr/voice{n}.wav',f'{P}/kit/muzik/muzik_A1.m4a',f'{D}/tr/cues{n}.json',f'{D}/tr/raw{n}.wav')
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/tr/raw{n}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',f'{D}/tr/mix{n}.wav')
    R('ffmpeg','-loglevel','error','-y','-i',f'{D}/tr/v{n}.mp4','-i',f'{D}/tr/mix{n}.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{P}/public/2027-01-altin__t{n}.mp4')
    print(n,round(hd,2))
