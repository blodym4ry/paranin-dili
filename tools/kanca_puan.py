#!/usr/bin/env python3
"""İlk 3 saniye (kanca) puanı — kendi verimizden çıkarıldı (15 Kas–23 Ara, 107 reel, Metricool IGRE30 geçme oranı).
Geçme <%45 olan 16 reelin medyan izlenmesi 5.680 (6'sı >20 bin); geçme >%58 olan 32 reelde hiç 20 bin yok.
Düşük geçmeli kancaların ortak yanı: ilk cümlede somut rakam + izleyicinin kendi parası/kaybı ("bırakıyor olabilirsin", "eridi").
Kullanım: python3 tools/kanca_puan.py "kanca cümlesi" ["kanca 2" ...]   → 0–100, 70 altı yayına çıkmaz.
"""
import re, sys
SEN = r"\b(sen|senin|sana|seni|cebin|cebinden|paran|maaşın|kartın|kredin|araban|telefonun|hesabın|borcun|limitin|evin|faturan)\w*|\w+(sın|sin|sun|sün|ıyorsun|iyorsun|uyorsun|üyorsun|dın|din|dun|dün|tın|tin)\b"
KAYIP = r"(erid|kayb|kaybed|bırak|kaçır|fazla öd|kesil|gider|yan(ar|ıyor)|boşa|zarar|el(in)?den|çal(ın|dı)|borç|ceza|iade|geri al|hakkın|sakl)"
SOYUT = r"^(yapay zek|eğer |önce |bil(iyor|mek)|neden |hiç düşündün|merak|bugün |bu video)"
def puan(h):
    t = h.strip(); low = t.lower(); w = t.split(); p = 0; notlar = []
    ilk8 = ' '.join(w[:8])
    if re.search(r'\d', ilk8) or re.search(r'\b(iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|yirmi|otuz|kırk|elli|altmış|yetmiş|seksen|doksan|yüz|bin|milyon|milyar|yüzde)\b|%', ilk8.lower()): p += 35
    else: notlar.append('ilk 8 kelimede rakam yok')
    if re.search(SEN, low): p += 25
    else: notlar.append('izleyiciye dokunmuyor (sen/paran/kartın…)')
    if re.search(KAYIP, low): p += 20
    else: notlar.append('kayıp/hak/risk yok')
    if len(w) <= 16: p += 10
    else: notlar.append(f'{len(w)} kelime, 16 üstü')
    if re.search(SOYUT, low): p -= 20; notlar.append('soyut/genel açılış (veride en çok geçilenler)')
    else: p += 10
    if '?' in t and not re.search(r'\d', t): p -= 10; notlar.append('rakamsız soru')
    return max(0, min(100, p)), notlar
if __name__ == '__main__':
    for h in sys.argv[1:]:
        s, n = puan(h); print(f"{s:3d} {'GEÇER' if s >= 70 else 'ZAYIF'} | {h[:80]}" + (f"  ← {'; '.join(n)}" if n else ''))
