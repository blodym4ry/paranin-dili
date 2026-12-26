#!/usr/bin/env python3
"""Konuşma sesindeki ölü boşlukları kısaltır (SADECE 1 sn üstü sessizlikler ~0,8 sn (Ata 26 Ara: sıkı kısaltma aceleci duruldu, doğal tempo korunur)). HeyGen'e göndermeden ÖNCE çalıştır
(avatar bu sesten üretildiği için dudak senkronu bozulmaz). Kullanım: python3 tools/bosluk_kisalt.py ana.wav ana_kisa.wav"""
import subprocess, sys, json
def sure(p): return float(json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',p],capture_output=True,text=True).stdout)['format']['duration'])
i, o = sys.argv[1], sys.argv[2]
subprocess.run(['ffmpeg','-y','-v','error','-i',i,'-af',
  'silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05:stop_periods=-1:stop_duration=1.0:stop_threshold=-35dB:stop_silence=0.7',
  o], check=True)
print(f'{sure(i):.2f} sn → {sure(o):.2f} sn')
