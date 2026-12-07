import os
from panel_kit import JS, HERO, PIP, title, SVG_DEFS
from spec_util import load, FRAME_CSS
from visual_kit import VIS_CSS, bg_html, bg_js, card, card_js
# BITCOIN ŞİFRE PANİĞİ (7 Ara 2026) — AKG formülü (isim + iddia + "ama" kırılması, itirazı izleyici adına sor, rakamı referansa çevir)
# + HEP VARIM (tek parça avatar, HERO vurgu kartları, grafik sahnelerinde PIP) + gerçek görsel her sahnede.
U = load(); T = U.T; W = U.W; DUR = U.DUR
SRT = os.path.join(W, 'avatar_cut.srt')
N = lambda s: s.split()
REPL = [(N('Bitkoin'), 'Bitcoin'), (N("Bitkoin'in"), "Bitcoin'in"), (N('Opın Ey'), 'Open'), (N("Ay'ın"), "AI'ın"), (N('Ay'), 'AI'),
        (N('üç günde'), '3 günde'), (N('yüzde yirmi yedi'), '%27'), (N('yüzde on'), '%10'), (N("İki Aralık'ta"), "2 Aralık'ta"),
        (N('Dört saatte'), '4 saatte'), (N('kırk iki bin'), '42 bin'), (N('bir yıl'), '1 yıl')]
EM = {'düştü.', 'uyarısıydı.', 'paylaşım', 'Hayır.', 'kaldıraçtı.', 'gönder.'}
RED = {'düştü.', 'kaldıraçtı.', 'Hayır.'}
CSS_FILE = 'panel.css.html'
SOUND_KIT = 'panel'
EXIT_FADE = False
FULLOPEN = 1.2

t2 = T('Ve') - .1; t3 = T('Bugün') - .1; t4 = T('İki') - .1; t5 = T('Piyasa') - .1; t6 = T('Asıl') - .1
t7 = T('Opın', t6) - .1; t8 = T('Dört', t7) - .1; t9 = T('Ertesi', t8) - .1; t10 = T('Peki', t9) - .1
t11 = T('Bitkoin', T('Hayır', t10)) - .1; t12 = T('Asıl', t11) - .1; t13 = T('Borçla', t12) - .1
t14 = T('Elinde', t13) - .1; t15 = T('Kaldıraç', t14) - .1; t16 = T('Bunu,', t15) - .1


def scenes(A):
    ts = [0, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, DUR]
    return [(f's{k + 1}', ts[k], ts[k + 1]) for k in range(16)]


HEROS = ['s1', 's3', 's6', 's10', 's12', 's14', 's16']
AV = {f's{k}': PIP for k in range(1, 17)}
AV.update({k: HERO for k in HEROS})

# ---- fiyat grafiği: CoinGecko 00:00 UTC (3 Ara 58.890 · 4 Ara 52.886 · 5 Ara 45.365 · 6 Ara 43.042) + 6 Ara dip 40.952 + 7 Ara ~48.100 (Diken 10:26)
PTS = [('3 ARA', 58890), ('4 ARA', 52886), ('5 ARA', 45365), ('6 ARA', 43042), ('7 ARA', 48100)]
X0, XW, Y0, YH, VMIN, VMAX = 190, 640, 470, 520, 38000, 62000
X = lambda i: X0 + i / (len(PTS) - 1) * XW
Y = lambda v: Y0 + (VMAX - v) / (VMAX - VMIN) * YH
DIP = (2.75, 40952)
P1 = ' '.join(('M' if i == 0 else 'L') + f'{X(i):.0f},{Y(v):.0f}' for i, (_, v) in enumerate(PTS[:4])) + f' L{X(DIP[0]):.0f},{Y(DIP[1]):.0f}'
P2 = f'M{X(DIP[0]):.0f},{Y(DIP[1]):.0f} L{X(4):.0f},{Y(PTS[4][1]):.0f}'


def chart():
    h = (f'<div class="lab" style="position:absolute;left:{X0}px;top:{Y0 - 64}px">BITCOIN · DOLAR</div>'
         f'<svg style="position:absolute;left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920">')
    for v in (60000, 50000, 40000):
        h += (f'<line x1="{X0}" x2="{X0 + XW}" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="rgba(255,255,255,.18)" stroke-width="2" stroke-dasharray="8 10"/>'
              f'<text x="{X0 - 12}" y="{Y(v) + 9:.0f}" text-anchor="end" fill="rgba(255,255,255,.6)" font-family="IBM Plex Mono" font-size="24">{v // 1000}B</text>')
    for i, (lb, _) in enumerate(PTS):
        h += f'<text x="{X(i):.0f}" y="{Y0 + YH + 42}" text-anchor="middle" fill="rgba(255,255,255,.65)" font-family="IBM Plex Mono" font-size="24">{lb}</text>'
    for pid, d, col in [('cp1', P1, '#ff3b30'), ('cp2', P2, '#3fd18b')]:
        h += (f'<path id="{pid}_g" d="{d}" pathLength="1" fill="none" stroke="{col}" stroke-width="16" filter="url(#glf)" opacity=".7" style="stroke-dasharray:1;stroke-dashoffset:1"/>'
              f'<path id="{pid}" d="{d}" pathLength="1" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" style="stroke-dasharray:1;stroke-dashoffset:1"/>')
    h += '</svg>'
    h += f'<div class="mk" id="mk0" style="left:{X(0) - 17:.0f}px;top:{Y(PTS[0][1]) - 17:.0f}px;opacity:0"></div>'
    h += f'<div class="mk red" id="mkd" style="left:{X(DIP[0]) - 17:.0f}px;top:{Y(DIP[1]) - 17:.0f}px;opacity:0"></div>'
    h += f'<div class="tag" id="tg0" style="left:{X(0) - 10:.0f}px;top:{Y(PTS[0][1]) - 92:.0f}px;opacity:0">58.890 $</div>'
    h += f'<div class="tag red" id="tgd" style="left:{X(DIP[0]) - 150:.0f}px;top:{Y(DIP[1]) + 30:.0f}px;opacity:0">DİP 40.952 $</div>'
    h += f'<div class="tag grn" id="tg7" style="left:{X(4) - 300:.0f}px;top:{Y(PTS[4][1]) - 100:.0f}px;opacity:0">BUGÜN ~48.100 $</div>'
    return h


EXTRA_CSS = '<style>' + FRAME_CSS + VIS_CSS + r'''
.chip{position:absolute;padding:14px 24px;border-radius:14px;font:800 34px 'Inter Tight';white-space:nowrap}
.chip.g{border:1.5px solid rgba(255,255,255,.45);background:rgba(255,255,255,.05);color:#fff}
.chip.r{border:2px solid #ff3b30;background:rgba(255,59,48,.10);color:#ff6b61}
.chip.gr{border:2px solid #3fd18b;background:rgba(63,209,139,.10);color:#3fd18b}
.dc{position:absolute;left:150px;width:730px;box-sizing:border-box;border-radius:18px;padding:18px 26px;border:1.5px solid rgba(255,255,255,.4);background:rgba(10,10,12,.72)}
.dc .q{font:700 26px 'IBM Plex Mono';color:rgba(255,255,255,.7);letter-spacing:.05em}
.dc .r{font:800 42px 'Inter Tight';margin-top:8px;color:#fff;line-height:1.15}
.dc.red{border-color:rgba(255,59,48,.8)} .dc.grn{border-color:rgba(63,209,139,.8)}
.big{position:absolute;left:150px;width:730px;text-align:center;font:900 190px 'Inter Tight';color:#ff3b30;text-shadow:0 0 50px rgba(255,59,48,.55);letter-spacing:-.04em}
.mk{position:absolute;width:34px;height:34px;border-radius:50%;border:4px solid #0b0b0d;background:#fff;box-shadow:0 0 18px rgba(255,255,255,.6)}
.mk.red{background:#ff3b30;box-shadow:0 0 26px rgba(255,59,48,.9)}
.tag{position:absolute;padding:10px 18px;border-radius:12px;background:rgba(0,0,0,.75);border:1.5px solid rgba(255,255,255,.5);font:800 32px 'IBM Plex Mono';color:#fff;white-space:nowrap}
.tag.red{border-color:#ff3b30;color:#ff6b61} .tag.grn{border-color:#3fd18b;color:#3fd18b}
.redt{color:#ff3b30} .grnt{color:#3fd18b}
.stamp{position:absolute;left:200px;width:620px;text-align:center;font:900 150px 'Inter Tight';color:#3fd18b;border:10px solid #3fd18b;border-radius:30px;padding:10px 0;transform:rotate(-6deg);text-shadow:0 0 40px rgba(63,209,139,.5);box-shadow:0 0 40px rgba(63,209,139,.35)}
.logo{position:absolute;left:150px;width:730px;height:120px;display:flex;align-items:center;justify-content:center}
.logo img{height:100px;filter:invert(1) brightness(1.2)}
.cas{position:absolute;left:150px;width:730px;height:110px;box-sizing:border-box;border-radius:16px;border:2px solid rgba(255,59,48,.75);background:rgba(255,59,48,.08);
  display:flex;align-items:center;justify-content:space-between;padding:0 28px;font:800 38px 'Inter Tight';color:#fff}
.cas b{font:900 54px 'Inter Tight';color:#ff3b30}
.qs{position:absolute;left:150px;width:730px;box-sizing:border-box;min-height:140px;border-radius:18px;border:2px solid rgba(232,185,49,.7);background:rgba(232,185,49,.06);
  display:flex;align-items:center;gap:26px;padding:16px 28px;font:800 40px 'Inter Tight';color:#fff;line-height:1.15}
.qs b{font:800 76px 'DM Serif Display';color:#e8b931;min-width:60px}
</style>'''

BGS = [('bg1', 'bitcoin_6764554.jpg', 0), ('bg2', 'crash_8048194.jpg', 1), ('bg3', 'bitcoin_6771671.jpg', 0), ('bg4', 'dc_4705378.jpg', 1),
       ('bg5', 'crash_39494584.jpg', 1), ('bg6', 'phone_32117277.jpg', 0), ('bg7', 'server_5203849.jpg', 1), ('bg8', 'crash_38905596.jpg', 1),
       ('bg9', 'phone_6943446.jpg', 1), ('bg10', 'quantum_34576700.jpg', 0), ('bg11', 'code_6424587.jpg', 1), ('bg12', 'panic_7567429.jpg', 0),
       ('bg13', 'crash_39494584.jpg', 1), ('bg14', 'bitcoin_11646613.jpg', 0), ('bg15', 'bitcoin_6771671.jpg', 1), ('bg16', 'bitcoin_6764554.jpg', 0)]
BGMAP = {'s' + b[0][2:]: b[0] for b in BGS}

SCENE_HTML = bg_html(BGS) + r'''
  <svg style="position:absolute;width:0;height:0">''' + SVG_DEFS + r'''</svg>
  <section id="s1" class="scene clip">''' + title('t1', 'Bitcoin 3 Günde', '<i>%27</i> Düştü') + r'''</section>
  <section id="s2" class="scene clip">
    ''' + title('t2', 'Sebep', '<i>Hack</i> Değil') + r'''
    <div class="big" id="b2" style="top:470px;opacity:0">-%27</div>
    <div class="chip r" id="c21" style="left:150px;top:800px;opacity:0">✗ HACK</div>
    <div class="chip gr" id="c22" style="left:430px;top:800px;opacity:0">✓ ŞİFRE UYARISI</div>
    <div class="dc" id="d21" style="top:930px;opacity:0"><div class="q">2 ARA → 5 ARA KAPANIŞ</div><div class="r">58.868 $ → <span class="redt">43.018 $</span></div></div>
  </section>
  <section id="s3" class="scene clip">''' + title('t3', 'Bugün', '<i>%10</i> Geri Döndü') + r'''</section>
  <section id="s4" class="scene clip">
    ''' + title('t4', '2 Aralık', 'Amerikan <i>İstihbaratı</i>') + r'''
    ''' + card('p4', 'media/nsa_hq.jpg', 470, 420, 'ULUSAL GÜVENLİK AJANSI · MARYLAND') + r'''
    <div class="dc red" id="d41" style="top:930px;opacity:0"><div class="q">UYARI</div><div class="r">Şifreleri <span class="redt">kuantuma dayanıklı</span> hale getirmeyi hızlandırın</div></div>
  </section>
  <section id="s5" class="scene clip">
    ''' + title('t5', 'Piyasa O Gün', '<i>Kıpırdamadı</i>') + r'''
    <div class="big" id="b5" style="top:520px;opacity:0;color:#fff;text-shadow:none;font-size:170px">-%1,3</div>
    <div class="dc" id="d51" style="top:820px;opacity:0;text-align:center"><div class="q">2 ARALIK GÜNLÜK KAPANIŞ</div><div class="r">58.868 $</div></div>
  </section>
  <section id="s6" class="scene clip">''' + title('t6', 'Çöküşü', 'Bir <i>Paylaşım</i> Başlattı') + r'''</section>
  <section id="s7" class="scene clip">
    ''' + title('t7', 'Sosyal Medyada', 'Bir <i>İddia</i>') + r'''
    <div class="logo" id="lg7" style="top:480px;opacity:0"><img src="media/openai_logo.png"></div>
    <div class="dc red" id="d71" style="top:650px;opacity:0"><div class="q">İDDİA · 4 ARALIK 20:54</div><div class="r">OpenAI, şifreleri kırabilecek bir buluşu <span class="redt">istihbarata bildirdi</span></div></div>
    <div class="chip g" id="c71" style="left:150px;top:930px;opacity:0">KANIT YOK</div>
  </section>
  <section id="s8" class="scene clip">
    ''' + title('t8', '4 Saatte', '<i>42 Bin $</i> Altı') + chart() + r'''
  </section>
  <section id="s9" class="scene clip">
    ''' + title('t9', 'Ertesi Sabah', '<i>Yalanlama</i>') + r'''
    <div class="logo" id="lg9" style="top:480px;opacity:0"><img src="media/openai_logo.png"></div>
    <div class="dc grn" id="d91" style="top:650px;opacity:0"><div class="q">MARK CHEN · OPENAI · 5 ARA 02:57</div><div class="r">"Böyle bir şey <span class="grnt">kanıtlamadık.</span>"</div></div>
  </section>
  <section id="s10" class="scene clip">''' + title('t10', 'Şifre', '<i>Kırıldı mı?</i>') + r'''</section>
  <section id="s11" class="scene clip">
    ''' + title('t11', 'Cevap', '<i>Hayır</i>') + r'''
    <div class="stamp" id="st11" style="top:470px;opacity:0">HAYIR</div>
    <div class="dc grn" id="d111" style="top:760px;opacity:0"><div class="q">9 BITCOIN GELİŞTİRİCİSİ · 3 ARA</div><div class="r">"Somut bir saldırıdan <span class="grnt">haberimiz yok.</span>"</div></div>
  </section>
  <section id="s12" class="scene clip">''' + title('t12', 'Asıl Önemlisi', 'Korku Değil, <i>Kaldıraç</i>') + r'''</section>
  <section id="s13" class="scene clip">
    ''' + title('t13', 'Zincirleme', '<i>Zorla Satış</i>') + r'''
    <div class="cas" id="k1" style="top:470px;opacity:0">Borçlu pozisyon kapanır<b>↓</b></div>
    <div class="cas" id="k2" style="top:600px;opacity:0">Fiyat biraz düşer<b>↓</b></div>
    <div class="cas" id="k3" style="top:730px;opacity:0">Sıradaki pozisyon kapanır<b>↓</b></div>
    <div class="cas" id="k4" style="top:860px;opacity:0;border-color:#ff3b30;background:rgba(255,59,48,.2)">Fiyat daha da düşer<b>↓↓</b></div>
  </section>
  <section id="s14" class="scene clip">''' + title('t14', 'Elinde Kripto Varsa', 'Kendine <i>Sor</i>') + r'''</section>
  <section id="s15" class="scene clip">
    ''' + title('t15', 'İki', '<i>Soru</i>') + r'''
    <div class="qs" id="q1" style="top:480px;opacity:0"><b>1</b>Kaldıraç kullanıyor muyum?</div>
    <div class="qs" id="q2" style="top:660px;opacity:0"><b>2</b>Bu paraya 1 yıl içinde ihtiyacım var mı?</div>
  </section>
  <section id="s16" class="scene clip">''' + title('t16', 'Panikleyen', 'Arkadaşına <i>Gönder</i>') + r'''</section>
'''

hero_ranges = []
for sid, a, b in scenes(None):
    if sid in HEROS:
        hero_ranges.append((FULLOPEN + .35 if sid == 's1' else a + .35, b))

tk = T('kırk', t8)
SCENE_JS = JS + U.frame_js(hero_ranges) + bg_js(BGMAP, scenes(None)) + f'''
tl.set('#t1',{{opacity:1}},0);
ttl('#t2',{t2 + .1}); pop('#b2',{t2 + .3}); pop('#c21',{T('hack', t2) - .1}); pop('#c22',{T('şifre', t2) - .1}); fin('#d21',{T('şifre', t2) + .5});
ttl('#t3',{t3 + .1});
ttl('#t4',{t4 + .1}); {card_js('p4', t4 + .4)} fin('#d41',{T('devlet', t4) - .1});
ttl('#t5',{t5 + .1}); pop('#b5',{t5 + .3}); fin('#d51',{T('kıpırdamadı', t5)});
ttl('#t6',{t6 + .1});
ttl('#t7',{t7 + .1}); pop('#lg7',{t7 + .3}); fin('#d71',{T('şifreleri', t7) - .1}); pop('#c71',{T('iddia', t7) - .1});
ttl('#t8',{t8 + .1}); pop('#mk0',{t8 + .2}); pop('#tg0',{t8 + .3}); dr('#cp1, #cp1_g',{t8 + .4},{max(1.0, tk - t8 - .2):.2f},'power1.in');
pop('#mkd',{tk + .3},{{s:.4}}); pop('#tgd',{tk + .4}); dr('#cp2, #cp2_g',{tk + .9},.7,'power2.out'); pop('#tg7',{tk + 1.4});
ttl('#t9',{t9 + .1}); pop('#lg9',{t9 + .3}); fin('#d91',{T('iddiayı', t9) - .2});
ttl('#t10',{t10 + .1});
ttl('#t11',{t11 - .4}); tl.fromTo('#st11',{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.35,ease:'power4.in'}},{t11 - .3}); fin('#d111',{T('somut', t11) - .2});
ttl('#t12',{t12 + .1});
ttl('#t13',{t13 + .1}); fin('#k1',{t13 + .2}); fin('#k2',{T('zorla', t13)}); fin('#k3',{T('her', t13)}); fin('#k4',{T('aşağı', t13) - .2});
ttl('#t14',{t14 + .1});
ttl('#t15',{t15 + .1}); fin('#q1',{t15 + .2}); fin('#q2',{T('Bu', t15) - .1});
ttl('#t16',{t16 + .1});
'''


def SFX(A):
    S = [[t2, 'f:p_whoosh', -13, 0, 'sebep'], [T('hack', t2), 'f:p_klik', -12, 0, 'hack'], [t3, 'f:p_whoosh_bas', -11, 1, 'bugun'],
         [t4, 'f:p_whoosh', -13, 0, 'nsa'], [t5, 'f:p_whoosh', -13, 0, 'piyasa'], [t6, 'f:p_boom', -10, 1, 'paylasim'],
         [t7, 'f:p_whoosh', -13, 0, 'iddia'], [t8, 'f:p_whoosh', -13, 0, 'grafik'], [tk + .3, 'f:p_boom', -10, 1, 'dip'],
         [t9, 'f:p_whoosh', -13, 0, 'yalanlama'], [t10, 'f:p_whoosh_bas', -11, 1, 'kirildi'], [t11 - .3, 'f:p_boom', -10, 1, 'hayir'],
         [t12, 'f:p_whoosh_bas', -11, 1, 'kaldirac'], [t13, 'f:p_whoosh', -13, 0, 'zincir'], [t14, 'f:p_whoosh', -13, 0, 'sor'],
         [t15, 'f:p_klik', -12, 0, 'soru'], [t16, 'f:p_whoosh', -13, 0, 'cta']]
    return S


def RISERS(A): return []
