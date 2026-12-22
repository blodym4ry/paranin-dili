#!/usr/bin/env python3
"""Kanca-gövde uyumu kontrolü (Ata 22 Ara 2026).
Kullanım: python3 tools/kanca_govde_qa.py <video.mp4> "anahtar1,anahtar2" [--sn 15]
Videonun ilk N saniyesini (varsayılan 15) whisper ile döker; KANCADAN SONRAKİ kısımda
(ilk cümle hariç) anahtar kelimelerden en az biri geçmiyorsa FAIL verir (çıkış kodu 1)."""
import sys, json, subprocess, tempfile, os
v=sys.argv[1]; keys=[k.strip().lower() for k in sys.argv[2].split(',') if k.strip()]
sn=float(sys.argv[sys.argv.index('--sn')+1]) if '--sn' in sys.argv else 15.0
d=tempfile.mkdtemp(); w=os.path.join(d,'a.wav'); j=os.path.join(d,'a.json')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',v,'-t',str(sn),'-ar','16000','-ac','1',w],check=True)
subprocess.run(['python3','/home/claude/fontscripts/tr.py',w,j],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
segs=json.load(open(j)); texts=[s[1] if isinstance(s,list) else s.get('text','') for s in segs]
tr=lambda x:x.replace('İ','i').replace('I','ı').lower()
govde=tr(' '.join(texts[1:]))
hit=[k for k in keys if tr(k) in govde]
print('DÖKÜM:',' | '.join(texts))
print('GÖVDEDE BULUNAN:',hit or '-')
if not hit: print('FAIL: kanca konusu ilk',sn,'sn gövdede yok'); sys.exit(1)
print('PASS')
