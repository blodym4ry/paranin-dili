# Deneme: yeni kanca klibi (yüz + başlık, stil) + 1,2 sn nefes + ana gövde (stil render'ından 5.55 sn sonrası)
import sys, os, json, subprocess, numpy as np, math
os.environ['STIL'] = sys.argv[2]
sys.path.insert(0, '/home/claude/pd_work/ty')
import render_ty as B
R, TR = B.R, B.TR
from PIL import Image, ImageDraw
i, stil = int(sys.argv[1]), sys.argv[2]
title = json.loads(sys.argv[3]); music = sys.argv[4]
D = '/home/claude/pd_work/ty/'; CUT = 6.55
hook = D + f'hooks/h{i}.mp3'; clip = D + f'hooks/c{i}.mp4'
HL = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',hook]))
L = round(HL + 1.2, 2)
# hook kelimeleri
os.environ['HF_HUB_OFFLINE'] = '1'
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',hook,'-ar','16000','-ac','1','-f','s16le','-']), np.int16).astype(np.float32) / 32768
m = WhisperModel('/root/models/whisper-turbo', compute_type='int8')
W = [(w.word.strip(), w.start, w.end) for s in m.transcribe(a, language='tr', word_timestamps=True)[0] for w in s.words]
M2 = []
for w in W:
    if M2 and (((w[0].startswith('.') or w[0].startswith(',')) and w[0][1:2].isdigit()) or w[0].startswith("'")): M2[-1] = (M2[-1][0] + w[0], M2[-1][1], w[2])
    else: M2.append(w)
W = M2
R.WORDS = W
G = []; cur = []
for w in W:
    if cur and (w[1] - cur[-1][2] > 0.32 or len(cur) >= 4): G.append(cur); cur = []
    cur.append(w)
if cur: G.append(cur)
R.GROUPS = G
col = {'W': B.WHT, 'Y': B.YEL, 'R': B.RED, 'G': B.GRN}
lines = [(t, col[c]) for t, c in title]
av = R.Av(clip); N = int(L * R.FPS); nclip = int(HL * R.FPS) - 2
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{R.W}x{R.H}','-r',str(R.FPS),'-i','-','-c:v','libx264','-b:v','7M','-preset','veryfast','-pix_fmt','yuv420p',D+f'tr{i}_hook.mp4'], stdin=subprocess.PIPE)
last = None
for n in range(N):
    t = n / R.FPS
    fr = av.get(n) if n <= nclip else None
    if fr is not None: last = fr
    fr = last
    z1 = 1.38 if t < HL else 1.38 + 0.12 * (t - HL) / 1.2
    arr = B.face(fr, t, 0, HL, 1.30, z1); g = np.linspace(0, 1, R.H)[:, None, None]; arr = arr * (1 - 0.6 * np.clip((g - 0.45) / 0.3, 0, 1))
    if t > HL: arr = arr * (1 - 0.35 * min(1, (t - HL) / 0.6))
    arr = arr if stil == 'pixel' else TR.bg_style(arr, stil, t)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    TR.title_style(img, lines, 0.0, t, 1180, stil)
    TR.deco(img, stil, t)
    if t < HL + 0.1: R.caption(ImageDraw.Draw(img), t)
    enc.stdin.write(R.finish(img.convert('RGB'), n).tobytes())
enc.stdin.close(); enc.wait()
# gövde
body = D + (f'TY_{stil}.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(CUT),'-i',body,'-an','-c:v','libx264','-b:v','7M','-preset','veryfast','-pix_fmt','yuv420p',D+f'tr{i}_body.mp4'], check=True)
open(D+f'tr{i}_list.txt','w').write(f"file 'tr{i}_hook.mp4'\nfile 'tr{i}_body.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+f'tr{i}_list.txt','-c','copy',D+f'tr{i}_v.mp4'], check=True)
# ses
subprocess.run(['ffmpeg','-v','error','-y','-i',hook,'-i',D+'voice.wav','-filter_complex',f"[0]aresample=48000,aformat=channel_layouts=mono,apad=whole_dur={L}[a];[1]aresample=48000,aformat=channel_layouts=mono,atrim=start={CUT},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]",'-map','[o]',D+f'tr{i}_voice.wav'], check=True)
cues = json.load(open(D+'cues.json')); sh = L - CUT
cues['sfx'] = [[HL + 0.05, 'p_whoosh_hava', 0.4], [L - 0.05, 'p_boom', 0.32]] + [[t + sh, n, g] for t, n, g in cues['sfx'] if t >= CUT]
cues['sus'] = [[HL, L]]
json.dump(cues, open(D+f'tr{i}_cues.json','w'))
subprocess.run(['python3','/home/claude/paranin-dili/tools/ses_tasarim.py',D+f'tr{i}_voice.wav',music,D+f'tr{i}_cues.json',D+f'tr{i}_mix.wav'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+f'tr{i}_v.mp4','-i',D+f'tr{i}_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest',D+f'TY_T{i}.mp4'], check=True)
print('ok', i, L)
