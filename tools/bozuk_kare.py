# tek karelik bozuk kareleri bulur: önceki ve sonraki kare birbirine benzer, ortadaki ikisinden de çok farklı
import sys, subprocess, numpy as np
src = sys.argv[1]
raw = subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','scale=108:192','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
fr = np.frombuffer(raw,np.uint8).reshape(-1,192,108).astype(np.int16)
fps = 60 if '60' in subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',src]).decode() else 30
bad=[]
for i in range(1,len(fr)-1):
    a=np.abs(fr[i]-fr[i-1]).mean(); b=np.abs(fr[i]-fr[i+1]).mean(); c=np.abs(fr[i-1]-fr[i+1]).mean()
    if min(a,b) > 1.2 and min(a,b) > 4*c: bad.append((round(i/fps,3), round(float(min(a,b)),2), round(float(c),2)))
print(src, len(fr), 'kare · şüpheli:', len(bad)); [print(' ',x) for x in bad[:40]]
