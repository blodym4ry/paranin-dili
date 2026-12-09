import json, subprocess, sys
sys.path.insert(0, '/home/claude/pd_work/gaz')
D = '/home/claude/pd_work/gaz/'
k = int(sys.argv[1]); m = json.load(open(D + f'GAZ_T{k}_v.mp4.json'))
he, bs, segs = m['he'], m['bs'], m['segs']
fc = [f"[0]atrim=0:{he},asetpts=PTS-STARTPTS,afade=t=out:st={he-0.04}:d=0.04,aformat=sample_rates=44100:channel_layouts=mono[h]",
      f"anullsrc=r=44100:cl=mono,atrim=0:{bs-he}[n]"]
parts = ['[h]', '[n]']
for i, (o, a, b) in enumerate(segs):
    fc.append(f"[1]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.04}:d=0.04,aformat=sample_rates=44100:channel_layouts=mono[s{i}]"); parts.append(f'[s{i}]')
fc.append(''.join(parts) + f'concat=n={len(parts)}:v=0:a=1[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + f'tr/kanca{k}.wav', '-i', D + 'out/voice_v2.wav', '-filter_complex', ';'.join(fc), '-map', '[o]', D + f'tr/v{k}.wav'], check=True)
sfx = [[he + 0.02, 'p_whoosh_hava', 0.45], [bs, 'p_boom', 0.35]]
for (o, a, b) in segs[1:]: sfx.append([o, 'p_whoosh_kisa', 0.18])
json.dump({'muzik': 0.38, 'sus': [[he, bs]], 'sfx': sfx}, open(D + f'tr/cues{k}.json', 'w'))
mus = ['onayli_3.m4a', 'onayli_1.m4a'][k % 2]
subprocess.run(['python3', '/home/claude/paranin-dili/tools/ses_tasarim.py', D + f'tr/v{k}.wav', '/home/claude/paranin-dili/kit/muzik/' + mus, D + f'tr/cues{k}.json', D + f'tr/mix{k}.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + f'GAZ_T{k}_v.mp4', '-i', D + f'tr/mix{k}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', D + f'GAZ_T{k}.mp4'], check=True)
print('ok', k)
