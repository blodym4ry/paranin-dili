#!/usr/bin/env python3
"""Ses tasarımı: ses (ham, dokunulmaz) + onaylı müzik (sidechain ile kısılır, belirli anlarda susar) + tek seferlik efektler.
Kullanım: ses_tasarim.py <voice> <music> <cues.json> <out.wav>
cues.json: {"sfx": [[sn, "ad", kazanç], ...], "sus": [[a, b], ...], "muzik": 0.16}"""
import sys, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000
def load(p):
    raw = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'])
    return np.frombuffer(raw, np.float32).copy()
voice, music_p, cues_p, out = sys.argv[1:5]
v = load(voice); cues = json.load(open(cues_p)); n = len(v)
m = load(music_p)
if len(m) < n: m = np.tile(m, n // len(m) + 1)
m = m[:n] / (np.max(np.abs(m)) + 1e-9)
# sidechain: ses zarfına göre müziği kıs
env = np.convolve(np.abs(v), np.ones(int(.08 * SR)) / int(.08 * SR), 'same')
env = env / (env.max() + 1e-9)
duck = 1 - 0.55 * np.clip(env * 4, 0, 1)
g = np.full(n, cues.get('muzik', 0.16)) * duck
for a, b in cues.get('sus', []):
    i0, i1 = int(a * SR), int(b * SR); r = int(.12 * SR)
    g[i0:i1] *= 0.05
    g[max(0, i0 - r):i0] *= np.linspace(1, .05, len(g[max(0, i0 - r):i0]))
    g[i1:i1 + r] *= np.linspace(.05, 1, len(g[i1:i1 + r]))
g[:int(.2 * SR)] *= np.linspace(0, 1, int(.2 * SR)); g[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))
mix = v + m * g
cache = {}
for t, name, gain in cues['sfx']:
    if name not in cache: s = load(f'/home/claude/pd_work/sfx/{name}.wav'); cache[name] = s / (np.max(np.abs(s)) + 1e-9)
    s = cache[name] * gain; i = int(t * SR); j = min(n, i + len(s))
    if i < n: mix[i:j] += s[:j - i]
import os
if os.environ.get("BED"): mix = mix - v
mix = mix / max(1.0, np.max(np.abs(mix)) / 0.97)
wavfile.write(out, SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16)); print('ok', out, len(cues['sfx']), 'efekt')
