import os
from panel_kit import JS, HERO, PIP, title, SVG_DEFS
from spec_util import load, FRAME_CSS
from visual_kit import VIS_CSS, bg_html, bg_js
# KREDİ ERKEN KAPAMA → HAYAT SİGORTASI PRİM İADESİ (plan.json 16 Ara). PANEL + HEP VARIM (HERO vurgu kartı + PIP), olive_glasses.
# Kaynak: Bireysel Kredilerle Bağlantılı Sigortalar Uygulama Esasları Yönetmeliği m.10/m.11; Şikâyetvar 149; e-Devlet SBM (kaynaklar.md).
U = load(); T = U.T; W = U.W; DUR = U.DUR
SRT = os.path.join(W, 'avatar_cut.srt')
N = lambda s: s.split()
REPL = [(N('yüz kırk dokuz'), '149')]
EM = {'dikkat...', 'baştan', 'iade', 'senin.', 'kendiliğinden', 'yazılı', 'gönder.'}
RED = {'yatmıyor.', 'yatmamışsa,'}
CSS_FILE = 'panel.css.html'
SOUND_KIT = 'panel'
EXIT_FADE = False
# FULLOPEN yok: kare 0'da başlık + HERO kart görünsün (İLK 4 SANİYE kuralı 1)

t2 = T('Peşin') - .1; t3 = T('Kredideki') - .1; t4 = T('Primi') - .1; t5 = T('Peki') - .1; t6 = T('Yönetmelik') - .1
t7 = T('Oteli') - .1; t8 = T('Asıl') - .1; t9 = T('bu', t8 + .5) - .1; t10 = T('Bir', t9) - .1
t11 = T("e-Devlet'te") - .1; t12 = T('Poliçe', T('aç.', t11)) - .1; t13 = T('Bunu,') - .1


def scenes(A):
    ts = [0, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, DUR]
    return [(f's{k + 1}', ts[k], ts[k + 1]) for k in range(13)]


HEROS = ['s1', 's2', 's5', 's9', 's10', 's13']
AV = {f's{k}': PIP for k in range(1, 14)}
AV.update({k: HERO for k in HEROS})

EXTRA_CSS = '<style>' + FRAME_CSS + VIS_CSS + r'''
.chip{position:absolute;padding:14px 24px;border-radius:14px;font:800 34px 'Inter Tight';white-space:nowrap}
.chip.g{border:1.5px solid rgba(255,255,255,.45);background:rgba(255,255,255,.04);color:#fff}
.chip.au{border:1.5px solid rgba(232,185,49,.8);background:rgba(232,185,49,.08);color:#e8b931}
.labx{position:absolute;left:150px;font:700 26px 'IBM Plex Mono';letter-spacing:.06em;color:rgba(255,255,255,.7)}
.vb{position:absolute;left:150px;width:730px;height:92px;border-radius:16px;transform-origin:0 50%;display:flex;align-items:center;padding-left:28px;box-sizing:border-box;font:800 38px 'Inter Tight'}
.vb.w{background:linear-gradient(90deg,rgba(255,255,255,.9),rgba(255,255,255,.35));color:#0b0b0d}
.vb.au{background:linear-gradient(90deg,#e8b931,rgba(232,185,49,.35));color:#1a1408;box-shadow:0 0 40px rgba(232,185,49,.3)}
.cell{position:absolute;width:50px;height:58px;border-radius:9px;border:1.5px solid rgba(255,255,255,.28);background:rgba(255,255,255,.03)}
.cut{position:absolute;width:8px;background:#ff3b30;box-shadow:0 0 18px #ff3b30;transform:scaleY(0);transform-origin:50% 0}
.night{position:absolute;width:92px;height:150px;border-radius:16px;border:1.5px solid rgba(255,255,255,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font:800 26px 'IBM Plex Mono';color:#fff}
.night svg{width:44px;height:44px}
.ui{position:absolute;left:150px;width:730px;border-radius:24px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.35);box-sizing:border-box;padding:26px 28px;font:700 30px/1.25 'Inter Tight';color:#fff}
.ui .hd{font:700 24px 'IBM Plex Mono';letter-spacing:.05em;color:rgba(255,255,255,.65);margin-bottom:14px}
.ui .row{border-radius:14px;padding:16px 20px;margin-top:12px;border:1.5px solid rgba(255,255,255,.18)}
.ui .row.hl{border-color:#e8b931;background:rgba(232,185,49,.1)}
.badge{display:inline-block;padding:4px 14px;border-radius:10px;background:#ff3b30;color:#fff;font:800 26px 'Inter Tight';margin-left:10px}
.chk{position:absolute;left:150px;width:730px;display:flex;align-items:center;gap:22px;font:800 40px 'Inter Tight';color:#fff}
.chk b{width:50px;height:50px;border:4px solid #fff;border-radius:12px;display:flex;align-items:center;justify-content:center;flex:none;font:800 34px 'Inter Tight'}
.gold{color:#e8b931}
</style>'''

MOON = '<svg viewBox="0 0 40 40"><path d="M27,6 A15,15 0 1 0 34,28 A12,12 0 1 1 27,6 Z" fill="currentColor"/></svg>'


def cells(pre, top, mode):
    """36 aylık ızgara (12 sütun x 3 satır, ay sırası sütun sütun: ilk 12 ay = ilk 4 sütun). mode: 'off' boş · 'all' tümü altın (s4) · 'split' ilk 12 beyaz, kalan 24 iade (s6)"""
    h = ''
    for k in range(36):
        x = 150 + (k % 12) * 61; y = top + (k // 12) * 70
        h += f'<div class="cell" id="{pre}{k}" style="left:{x}px;top:{y}px"></div>'
    return h


def nights():
    h = ''
    for k in range(7):
        col = '#fff' if k < 3 else '#e8b931'
        h += (f'<div class="night" id="n{k}" style="left:{150 + k * 106}px;top:560px;color:{col};border-color:{col};opacity:0">'
              f'{MOON}<span>{k + 1}</span></div>')
    return h


BGS = [('bg1', 'stress.jpg', 0), ('bg2', 'lira2.jpg', 0), ('bg5', 'counter3.jpg', 0), ('bg9', 'mob2.jpg', 0),
       ('bg10', 'waiting.jpg', 0), ('bg13', 'piggy.jpg', 0)]
BGMAP = {'s' + b[0][2:]: b[0] for b in BGS}

SCENE_HTML = bg_html(BGS) + r'''
  <svg style="position:absolute;width:0;height:0">''' + SVG_DEFS + r'''</svg>
  <section id="s1" class="scene clip">''' + title('t1', 'Krediyi Erken', '<i>Kapattın</i> mı?') + r'''</section>
  <section id="s2" class="scene clip">''' + title('t2', 'Sigorta Paran', '<i>Geri</i> Yattı mı?') + r'''</section>
  <section id="s3" class="scene clip">
    ''' + title('t3', 'Poliçe Süresi', '= <i>Kredi Vadesi</i>') + r'''
    <div class="labx" style="top:510px">KREDİ VADESİ</div>
    <div class="vb w" id="v31" style="top:550px">KREDİ</div>
    <div class="labx" style="top:700px">HAYAT SİGORTASI POLİÇESİ</div>
    <div class="vb au" id="v32" style="top:740px">POLİÇE</div>
    <div class="chip g" id="c31" style="left:150px;top:900px;opacity:0">AYNI SÜRE</div>
    <div class="labx" id="l31" style="top:1040px;font-size:22px;opacity:0">YÖNETMELİK m.10 · RG 13.03.2015</div>
  </section>
  <section id="s4" class="scene clip">
    ''' + title('t4', 'Peşin Prim', '<i>Baştan</i> Ödendi') + r'''
    <div class="labx" style="top:470px">ÖRNEK · 36 AYLIK KREDİ</div>
    ''' + cells('a', 520, 'all') + r'''
    <div class="chip au" id="c41" style="left:150px;top:780px;opacity:0">TEK SEFERDE · TÜM AYLAR</div>
    <div class="chip g" id="c42" style="left:150px;top:900px;opacity:0">İLERİKİ AYLAR DA ÖDENDİ</div>
  </section>
  <section id="s5" class="scene clip">''' + title('t5', 'Kredi', '<i>Erken</i> Biterse?') + r'''</section>
  <section id="s6" class="scene clip">
    ''' + title('t6', 'Kalan Günlerin', 'Primi <i>İade</i>') + r'''
    <div class="labx" style="top:470px">ÖRNEK · 12. AYDA KAPANDI</div>
    ''' + cells('b', 520, 'split') + r'''
    <div class="cut" id="cut6" style="left:390px;top:508px;height:220px"></div>
    <div class="chip g" id="c61" style="left:150px;top:780px;opacity:0">12 AY KULLANILDI</div>
    <div class="chip au" id="c62" style="left:150px;top:890px;opacity:0">KALAN 24 AY → İADE</div>
    <div class="labx" id="l61" style="top:1030px;font-size:22px;opacity:0">YÖNETMELİK m.11 · GÜN ESASI ÜZERİNDEN</div>
  </section>
  <section id="s7" class="scene clip">
    ''' + title('t7', 'Oteli Erken', '<i>Boşalttın</i>') + r'''
    <div class="labx" style="top:500px">7 GECE ÖDEDİN</div>
    ''' + nights() + r'''
    <div class="chip g" id="c71" style="left:150px;top:760px;opacity:0">3 GECE KALDIN</div>
    <div class="chip au" id="c72" style="left:500px;top:760px;opacity:0">4 GECE SENİN</div>
  </section>
  <section id="s8" class="scene clip">
    <div class="a" id="dk" style="left:100px;width:780px;top:600px;text-align:center;opacity:0">
      <div style="font:800 92px/1.02 'Inter Tight';letter-spacing:-.03em">Asıl önemlisi</div>
      <div style="font:italic 400 120px 'DM Serif Display';color:#ff3b30;text-shadow:0 0 30px rgba(255,59,48,.5)">şu…</div></div>
  </section>
  <section id="s9" class="scene clip">''' + title('t9', 'İade', '<i>Otomatik</i> Değil') + r'''</section>
  <section id="s10" class="scene clip">''' + title('t10', 'Tek Başlıkta', '<i>149</i> Şikâyet') + r'''</section>
  <section id="s11" class="scene clip">
    ''' + title('t11', 'e-Devlet\'te', '<i>Kontrol</i> Et') + r'''
    <div class="ui" id="ui1" style="top:470px;opacity:0">
      <div class="hd">E-DEVLET · SİGORTA BİLGİ VE GÖZETİM MERKEZİ</div>
      <div class="row hl" id="ur1">Hayat Sigortası Poliçe ve Tazminat Bilgileri Sorgulama</div>
      <div class="row" id="ur2" style="opacity:0">Kredi bağlantılı hayat poliçesi<br><span style="color:rgba(255,255,255,.65)">Durum:</span><span class="badge">YAŞIYOR</span></div>
    </div>
    <div class="labx" id="l111" style="top:1050px;font-size:22px;opacity:0">TEMSİLİ EKRAN</div>
  </section>
  <section id="s12" class="scene clip">
    ''' + title('t12', 'Bu Durumdaysan', '<i>Yazılı</i> Talep') + r'''
    <div class="chk" id="k1" style="top:480px;opacity:0"><b style="border-color:#e8b931;color:#e8b931">✓</b>Kredi kapandı</div>
    <div class="chk" id="k2" style="top:590px;opacity:0"><b>?</b>Poliçe hâlâ yaşıyor</div>
    <div class="chk" id="k3" style="top:700px;opacity:0"><b>?</b>Bitti ama para yatmadı</div>
    <div class="rbox" id="r12" style="left:150px;top:850px;width:730px;height:120px;border-radius:18px;font-size:44px;opacity:0">BANKANA YAZILI İADE TALEBİ</div>
  </section>
  <section id="s13" class="scene clip">''' + title('t13', 'Krediyi Erken', 'Kapatan <i>Arkadaşına</i>') + title('t13b', 'Sigorta Parası', '<i>Hâlâ</i> Onun Olabilir') + r'''</section>
'''

hero_ranges = []
for sid, a, b in scenes(None):
    if sid in HEROS:
        hero_ranges.append((0 if sid == 's1' else a + .35, b))
mr = []
for a, b in hero_ranges:
    if mr and a - mr[-1][1] < .6: mr[-1] = (mr[-1][0], b)
    else: mr.append((a, b))

tK = T('peşin', t4); tB = T('baştan', t4)
tS = T('sonlanırsa,', t6); tKG = T('kalan', t6); tG = T('gün', tKG + .3)
tKal = T('kalan', t7)

# s4: tüm hücreler sırayla altın; s6: önceden çizili (beyaz ilk 12 + altın), kesik çizgisi, kalan 24 altın
js4 = ''.join(f"tl.to('#a{k}',{{background:'rgba(232,185,49,.85)',borderColor:'#e8b931',boxShadow:'0 0 14px rgba(232,185,49,.45)',duration:.18}},{tK + (k % 12) * .05 + (k // 12) * .02:.3f});" for k in range(36))
js6 = ''.join(f"tl.set('#b{k}',{{background:'rgba(255,255,255,.55)',borderColor:'#fff'}},{t6 + .02:.2f});" for k in range(36) if k % 12 < 4)
js6 += ''.join(f"tl.set('#b{k}',{{background:'rgba(255,255,255,.04)'}},{t6 + .02:.2f});" for k in range(36) if k % 12 >= 4)
js6 += ''.join(f"tl.to('#b{k}',{{background:'rgba(232,185,49,.85)',borderColor:'#e8b931',boxShadow:'0 0 14px rgba(232,185,49,.45)',duration:.2}},{tKG + (k % 12 - 4) * .05 + (k // 12) * .02:.3f});" for k in range(36) if k % 12 >= 4)

SCENE_JS = JS + U.frame_js(mr) + bg_js(BGMAP, scenes(None)) + f'''
tl.set('#t1',{{opacity:1}},0); ttl('#t2',{t2 + .1});
ttl('#t3',{t3 + .1}); tl.fromTo('#v31',{{scaleX:0}},{{scaleX:1,duration:.8,ease:'power3.out'}},{T('kredinin', t3)}); tl.fromTo('#v32',{{scaleX:0}},{{scaleX:1,duration:.8,ease:'power3.out'}},{T('vadesine', t3) + .1});
pop('#c31',{T('yapılır.', t3)}); fin('#l31',{T('yapılır.', t3) + .3});
ttl('#t4',{t4 + .1}); {js4} pop('#c41',{T('seferde', t4)}); pop('#c42',{T('ileriki', t4)});
ttl('#t5',{t5 + .1});
ttl('#t6',{t6 + .1}); {js6} tl.fromTo('#cut6',{{scaleY:0}},{{scaleY:1,duration:.35,ease:'power3.out'}},{tS}); pop('#c61',{tS + .2});
pop('#c62',{tKG + .3}); fin('#l61',{tG});
ttl('#t7',{t7 + .1}); {''.join(f"pop('#n{k}',{t7 + .3 + k * .08:.2f},{{s:.7}});" for k in range(7))} pop('#c71',{T('boşalttın,', t7)}); pop('#c72',{tKal});
tl.to('.bg',{{opacity:.25,duration:.3}},{t8}); fin('#dk',{t8 + .15},{{y:20,d:.45}}); tl.to('#dk',{{opacity:0,duration:.25}},{t9 - .2}); tl.to('.bg',{{opacity:1,duration:.4}},{t9 - .15});
ttl('#t9',{t9 + .1});
ttl('#t10',{t10 + .1});
ttl('#t11',{t11 + .1}); fin('#ui1',{t11 + .3}); fin('#ur2',{T('aç.', t11) - .1},{{y:16}}); fin('#l111',{T('aç.', t11)});
ttl('#t12',{t12 + .1}); fin('#k1',{t12 + .2},{{y:10}}); fin('#k2',{T('yaşıyorsa,', t12) - .1},{{y:10}}); fin('#k3',{T('bitmiş', t12) - .1},{{y:10}});
pop('#r12',{T('bankana', t12) - .1});
ttl('#t13',{t13 + .1}); fout('#t13',{T('O', t13 + 1) - .3},.25); ttl('#t13b',{T('O', t13 + 1)});
'''


def SFX(A):
    return [[t2, 'f:p_whoosh', -13, 0, 'sigorta'], [t3, 'f:p_whoosh', -13, 0, 'vade'], [T('vadesine', t3), 'f:p_klik', -12, 0, 'bar'],
            [t4, 'f:p_whoosh', -13, 0, 'pesin'], [tK, 'f:p_klik', -12, 0, 'hucre'], [t5, 'f:p_whoosh_bas', -11, 1, 'erken biterse'],
            [t6, 'f:p_whoosh', -13, 0, 'yonetmelik'], [tS, 'f:p_boom', -10, 1, 'kesik'], [tKG + .3, 'f:p_klik', -11, 0, 'iade'],
            [t7, 'f:p_whoosh', -13, 0, 'otel'], [tKal, 'f:p_klik', -11, 0, 'senin'], [t8, 'f:p_boom', -8, 1, 'desen kirilmasi'],
            [t9, 'f:p_whoosh_bas', -11, 1, 'otomatik degil'], [T('yüz', t10), 'f:p_boom', -10, 1, '149'], [t11, 'f:p_whoosh', -13, 0, 'edevlet'],
            [T('aç.', t11) - .1, 'f:p_klik', -11, 0, 'yasiyor'], [t12, 'f:p_whoosh', -13, 0, 'liste'], [T('bankana', t12) - .1, 'f:p_whoosh_bas', -11, 1, 'talep'],
            [t13, 'f:p_whoosh', -13, 0, 'cta'], [T('O', t13 + 1), 'f:p_whoosh', -13, 0, 'dongu']]


def RISERS(A): return []
