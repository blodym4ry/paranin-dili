#!/usr/bin/env python3
"""YAYIN KAPISI — 7 Oca 2027'den itibaren her deneme/ana video yayından önce bundan geçer. Bir madde KALIRSA zamanlanmaz.
Kullanım: python3 tools/yayin_kapisi.py <video.mp4> --kanca "ilk cümle" --konu "kısa konu adı" --kw "k1,k2" --tarih 2027-01-08 [--seed N]
Kontroller: 1) kanca puanı ≥70  2) kanca–gövde QA PASS  3) süre 25–60 sn  4) aynı konu son 7 günde yok (log.md)
5) o gün ≤5 deneme (plan/zamanlama.tsv)  6) varyantsa fark katmanı seed'i daha önce kullanılmamış (plan/seed.tsv)
"""
import argparse, subprocess, sys, os, re, datetime, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
from kanca_puan import puan
def sure(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', p], capture_output=True, text=True).stdout
    return float(json.loads(o)['format']['duration'])
def main():
    a = argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('--kanca', required=True); a.add_argument('--konu', required=True)
    a.add_argument('--kw', required=True); a.add_argument('--tarih', required=True); a.add_argument('--seed', type=int); a.add_argument('--altkanca', default=''); a.add_argument('--ses', help='müziksiz konuşma sesi (wav); boşluk kontrolü bunda yapılır')
    x = a.parse_args(); sonuc = []
    p, n = puan(x.kanca); sonuc.append(('Kanca puanı ≥70', p >= 70, f'{p} {"; ".join(n)}'))
    q = subprocess.run([sys.executable, os.path.join(R, 'tools/kanca_govde_qa.py'), x.video, x.kw], capture_output=True, text=True)
    sonuc.append(('Kanca–gövde QA', q.returncode == 0, q.stdout.strip().splitlines()[-1] if q.stdout.strip() else q.stderr[-200:]))
    ak = x.altkanca.split(); sonuc.append(('Alt kanca var, ≤20 kelime', 0 < len(ak) <= 20, f'{len(ak)} kelime'))
    s = sure(x.video); sonuc.append(('Süre 25–60 sn', 25 <= s <= 60, f'{s:.1f} sn'))
    t = datetime.date.fromisoformat(x.tarih); log = open(os.path.join(R, 'log.md'), encoding='utf-8').read().lower()
    tekrar = [d for d in re.findall(r'(2\d{3}-\d\d-\d\d)[^\n]*' + re.escape(x.konu.lower()), log)
              if 0 <= (t - datetime.date.fromisoformat(d)).days < 7]
    sonuc.append(('Konu son 7 günde yok', not tekrar, ', '.join(tekrar) or 'temiz'))
    zf = os.path.join(R, 'plan/zamanlama.tsv'); gun = 0
    if os.path.exists(zf): gun = sum(1 for l in open(zf, encoding='utf-8') if l.startswith(x.tarih) and '\tTRIAL' in l)
    sonuc.append(('Günde ≤5 deneme', gun < 5, f'o gün zaten {gun}'))
    # 9) Boşlukları kes (referans createcontent.club #11): 0,45 sn üstü sessizlik sayısı
    sd = subprocess.run(['ffmpeg','-hide_banner','-i',x.ses or x.video,'-af','silencedetect=noise=-35dB:d=1.0','-f','null','-'],capture_output=True,text=True).stderr
    bos = [float(m) for m in re.findall(r'silence_duration: ([\d.]+)', sd)]
    sonuc.append(('1 sn üstü ölü boşluk yok', len(bos) == 0, f'{len(bos)} boşluk' + (f', en uzun {max(bos):.2f} sn' if bos else '')))
    if x.seed is not None:
        sf = os.path.join(R, 'plan/seed.tsv'); used = open(sf).read().split() if os.path.exists(sf) else []
        sonuc.append(('Fark katmanı seed yeni', str(x.seed) not in used, f'seed {x.seed}'))
    ok = all(r[1] for r in sonuc)
    for ad, g, d in sonuc: print(('✅' if g else '❌'), ad, '—', d)
    print('KAPI:', 'GEÇTİ' if ok else 'KALDI — zamanlanmaz'); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
