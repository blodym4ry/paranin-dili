#!/usr/bin/env python3
"""Yayın öncesi 6 soru (Ata 31 Ara 2026: "evet sisteme ekle").
Kaynak: X'te 0xfJuan "20 tricks" ve vladsvitanko "How Algorithms Decide What Goes Viral" analizi.
Senaryo yazılınca, kurgudan ÖNCE çalışır. Video klasöründe script.txt ve yayin_meta.json okur.

Kullanım: python3 tools/yayin_oncesi.py videos/<klasör>
Çıkış kodu 0 = GEÇTİ, 1 = KALDI (senaryo düzeltilmeden kurguya geçilmez).

yayin_meta.json örneği (videos/_sablon/yayin_meta.json):
{
  "kime_gonderir": "zam bekleyen emekli annesine/babasına",   # 1) bu videoyu izleyen kime DM'den atar?
  "gonder_cagrisi": "Emekli birine at, zammını bilsin.",        # videonun sonunda söylenen gönderme çağrısı
  "kapanis_karti": ["%18,6 zam", "16.881 TL taban", "4 Ocak 10:00"],  # 2) son 3 sn ekranda kalan kaydedilecek kart (2–4 madde)
  "duygu": "hayret",                                         # 3) hayret | kaygı | haklılık | merak | öfke(dikkatli) — hüzün/kabullenme olmaz
  "soz": "zammın gerçek rakamını",                           # 4) kancanın verdiği söz; senaryoda teslim edilmeli
  "tek_cumle": "Emekli zammı 4 Ocak'ta belli oluyor, tahmin %18.",  # 5) videonun tek cümlelik özeti (≤16 kelime)
  "tetikleyici": "4 Ocak TÜİK enflasyon",                    # 6) bağlandığı gün/an (yoksa "yok" — haftada en az 2 video bağlı olmalı)
  "tavir": "Bu faizle kredi çeken zarar eder.",              # isteğe bağlı: tartışma açan net cümle (siyaset/kişisel tavsiye yok)
  "format": "sayac-liste",                                   # radar format adı; aynı format 3 haftadan fazla üst üste olmaz
  "kanca_turu": "gizli_para",                                # 7) gizli_para | ise_yaramiyor | habersiz | tablo | haber (swipe 31 Ara: haber 0/12 üstte)
  "ilk_kare": "ekstre satırı, kesinti tutarı kırmızı daire", # 8) ilk karede görünen SOMUT nesne; "konuşan kafa" tek başına olmaz
  "test_sorusu": "Rakamla açılan kanca, soruyla açılandan daha az kaydırılır mı?"  # 9) bu video tek neyi test ediyor (soru işaretiyle biter)
}
"""
import sys, os, re, json

YASAK_DUYGU = {'hüzün', 'huzun', 'kabullenme', 'umutsuzluk'}
GECERLI_DUYGU = {'hayret', 'kaygı', 'kaygi', 'haklılık', 'haklilik', 'merak', 'öfke', 'ofke', 'heyecan', 'güven', 'guven'}
TUZAK = ['sonunda söyleyeceğim', 'sonuna kadar izle', 'kimse bilmiyor ama', 'şok olacaksınız', 'inanamayacaksınız', 'herkes yanılıyor']
KANCA_TURLERI = {'gizli_para', 'ise_yaramiyor', 'habersiz', 'tablo', 'haber'}
TR = str.maketrans('İIŞĞÜÖÇ', 'iışğüöç')

def low(s): return s.translate(TR).lower()

def main(klasor):
    sc = open(os.path.join(klasor, 'script.txt'), encoding='utf-8').read().strip()
    mp = os.path.join(klasor, 'yayin_meta.json')
    if not os.path.exists(mp):
        print('KALDI: yayin_meta.json yok (şablon: videos/_sablon/yayin_meta.json)'); return 1
    m = json.load(open(mp, encoding='utf-8'))
    cumleler = [c.strip() for c in re.split(r'(?<=[.!?…])\s+|\n+', sc) if c.strip()]
    ilk = cumleler[0] if cumleler else ''
    son = ' '.join(cumleler[-3:])
    sorun, uyari = [], []

    # 1) İlk 2 saniye net mi: ilk cümlede rakam, selam yok, ≤12 kelime
    if not re.search(r'\d', ilk): sorun.append('1) İlk cümlede rakam yok (ilk karede somut rakam/sonuç)')
    if re.match(r'(?i)\s*(merhaba|selam|herkese|arkadaşlar|bugün)', ilk): sorun.append('1) Selam/giriş ile başlıyor')
    if len(ilk.split()) > 12: uyari.append(f'1) İlk cümle {len(ilk.split())} kelime (≤12 hedef; 2 sn ≈ 5–6 kelime ekranda)')

    # 2) Kime gönderilir + gönderme çağrısı videoda var mı
    if not m.get('kime_gonderir', '').strip(): sorun.append('2) "kime_gonderir" boş — cevap yoksa video paylaşılmaz')
    gc = m.get('gonder_cagrisi', '').strip()
    if not gc: sorun.append('2) "gonder_cagrisi" boş')
    elif not re.search(r'\b(at|atın|gönder\w*|paylaş\w*|yolla\w*)\b', low(son)): uyari.append('2) Son cümlelerde gönderme çağrısı görünmüyor')

    # 3) Kaydedilecek kapanış kartı
    kart = [k for k in (m.get('kapanis_karti') or []) if str(k).strip()]
    if not (2 <= len(kart) <= 4): sorun.append('3) "kapanis_karti" 2–4 madde olmalı (son 3 sn ekranda kalır)')
    elif any(len(str(k).split()) > 5 for k in kart): uyari.append('3) Kapanış kartında 5 kelimeyi geçen madde var')

    # 4) Duygu türü
    d = low(m.get('duygu', ''))
    if d in YASAK_DUYGU: sorun.append(f'4) Duygu "{d}" paylaşım getirmez (hayret/kaygı/haklılık/merak)')
    elif d not in GECERLI_DUYGU: uyari.append(f'4) Duygu "{d}" tanımsız')

    # 5) Söz karşılanıyor mu + tuzak kalıp yok
    soz = m.get('soz', '').strip()
    if not soz: sorun.append('5) "soz" boş — kancanın vaadi yazılmalı')
    for t in TUZAK:
        if t in low(sc): sorun.append(f'5) Tuzak kalıp: "{t}" (olumsuz sinyal; cevap ilk 5 sn\'de)')

    # 6) Tek cümlede özetlenebiliyor mu
    tc = m.get('tek_cumle', '').strip()
    if not tc: sorun.append('6) "tek_cumle" boş — tek cümlede anlatılamıyorsa iki video var demektir')
    elif len(tc.split()) > 16: sorun.append(f'6) Tek cümle {len(tc.split())} kelime (≤16)')

    # 7) Kanca türü (refs/swipe_2026-12-31.md): gizli para / işe yaramıyor üstte, haber altta
    kt = low(m.get('kanca_turu', ''))
    if kt not in KANCA_TURLERI: sorun.append('7) "kanca_turu" yok/tanımsız (gizli_para|ise_yaramiyor|habersiz|tablo|haber)')
    elif kt == 'haber': uyari.append('7) Kanca türü "haber": swipe\'ta 2–4x\'te kaldı. Haberi "senin cebine ne oluyor"a çevir (gizli_para/habersiz)')

    # 8) İlk kare somut nesne mi (kalıp kırıcı)
    ik = low(m.get('ilk_kare', ''))
    if not ik.strip(): sorun.append('8) "ilk_kare" boş: ilk karede görünen somut nesneyi yaz (tablo, ekstre, telefon...)')
    elif re.fullmatch(r'\s*(konuşan kafa|avatar|yüz|talking head)\s*', ik): sorun.append('8) İlk kare sadece konuşan kafa: üstte somut nesne/veri kartı olmalı')

    # 9) Test sorusu: her deneme tek bir şeyi öğretmeli (refs/plan_8_ocak_sonrasi.md)
    ts = (m.get('test_sorusu') or '').strip()
    if not ts: sorun.append('9) "test_sorusu" boş: bu video tek neyi test ediyor? (ör. kanca türü, ilk kare, süre)')
    elif not ts.endswith('?'): uyari.append('9) test_sorusu bir soru olmalı ("?" ile bitsin), sonuç log.md\'de bu soruya cevap olarak yazılır')

    # Ek: cümle uzunluğu, tetikleyici, tavır
    uzun = [c for c in cumleler if len(c.split()) > 14]
    if uzun: uyari.append(f'Basit dil: 14 kelimeyi geçen {len(uzun)} cümle var (ör. "{uzun[0][:60]}…")')
    if low(m.get('tetikleyici', 'yok')) in ('', 'yok'): uyari.append('Tetikleyici gün yok (haftada en az 2 video bir güne bağlı olmalı — refs/tetikleyici_takvim_*.md)')
    if not m.get('tavir'): uyari.append('Tartışma açan net cümle (tavir) yok — yorum için faydalı, zorunlu değil')

    print('YAYIN ÖNCESİ 6 SORU —', os.path.basename(os.path.normpath(klasor)))
    print('  İlk cümle :', ilk)
    print('  Kime      :', m.get('kime_gonderir', '-'))
    print('  Tek cümle :', tc or '-')
    for u in uyari: print('  UYARI ', u)
    for s in sorun: print('  SORUN ', s)
    print('KALDI' if sorun else 'GEÇTİ')
    return 1 if sorun else 0

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
