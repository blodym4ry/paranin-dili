"""birlestir_durak.py <klasör> <duraklar.json> <out.wav> — her dosyanın baş/son sessizliğini kırpar, araya TAM istenen durağı koyar.
duraklar.json: [0.30, 0.40, ...] (son eleman 0). 19 Ara 2026: cümle içi/cümle arası durak tutarsızlığını gidermek için."""
import sys, json, subprocess, numpy as np, wave
d,pj,out=sys.argv[1:4]; P=json.load(open(pj)); SR=44100
def load(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',p,'-ar',str(SR),'-ac','1','-f','s16le','-']),np.int16).astype(np.float32)/32768
parts=[]
for i,p in enumerate(P,1):
    a=load(f'{d}/{i:02d}.wav'); e=np.abs(a); w=int(.01*SR)
    env=np.convolve(e,np.ones(w)/w,'same'); idx=np.where(env>10**(-38/20))[0]
    a=a[max(0,idx[0]-int(.02*SR)):min(len(a),idx[-1]+int(.06*SR))]
    f=int(.008*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
    parts+= [a, np.zeros(int(p*SR),np.float32)]
x=np.concatenate(parts); w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
print('süre',round(len(x)/SR,2))
