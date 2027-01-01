"""YZ 2027 tahmin videosu: canvas motoru -> kareler -> mp4 (müzik + sfx).
Kullanım: python3 build.py tr|gl [--preview]"""
import asyncio, json, os, subprocess, sys

KIT = '/home/claude/paranin-dili/kit'
SFX = '/home/claude/pd_work/sfx'
W, H, FPS = 1080, 1920, 24
INTRO, ITEM, OUTRO = 3.6, 4.6, 7.5

ver = sys.argv[1]
preview = '--preview' in sys.argv
D = json.load(open('data.json', encoding='utf-8'))[ver]
N = len(D['items'])
DUR = INTRO + N * ITEM + OUTRO
OUT = f'/home/claude/pd_work/yz27/{ver}'
os.makedirs(OUT + '/f', exist_ok=True)

fonts = open(KIT + '/fonts.css').read().replace('url(fonts/', f'url(file://{KIT}/fonts/')

JS = r"""
const C=document.getElementById('c'),X=C.getContext('2d');
const W=1080,H=1920, D=DATA, N=D.items.length;
const GOLD='#C9A86A', BK='#0B0B0C', WH='#F4F1EA', RED='#E0483C';
const INTRO=%INTRO%, ITEM=%ITEM%, OUTRO=%OUTRO%;
// deterministik rastgele
let s=7; const R=()=>{s=(s*16807)%2147483647;return (s-1)/2147483646};
const NP=5200;
const base=[...Array(NP)].map(()=>({x:R()*W,y:260+R()*680,ph:R()*6.28,sp:.4+R()*1.2,sz:1.3+R()*2.2}));
// şekil hedefleri: offscreen metin örnekleme
function sample(txt){
  const o=document.createElement('canvas');o.width=W;o.height=700;const g=o.getContext('2d');
  let fs=420; g.font=`400 ${fs}px Anton`;
  while(g.measureText(txt).width>900&&fs>120){fs-=10;g.font=`400 ${fs}px Anton`;}
  g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,W/2,350);
  const d=g.getImageData(0,0,W,700).data, pts=[];
  for(let y=0;y<700;y+=4)for(let x=0;x<W;x+=4)if(d[(y*W+x)*4+3]>128)pts.push([x,y+260]);
  const out=[];for(let i=0;i<NP;i++){const p=pts[Math.floor(R()*pts.length)]||[W/2,600];out.push([p[0]+(R()-.5)*3,p[1]+(R()-.5)*3]);}
  return out;
}
let SH=null;
function prep(){ SH=[sample('2027')].concat(D.items.map(it=>sample(it.shape))).concat([sample('2027')]); }
const ease=t=>t<0?0:t>1?1:t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const cl=(a,b,t)=>Math.max(a,Math.min(b,t));
function seg(t){ if(t<INTRO)return {k:'intro',i:-1,lt:t};
  const j=Math.floor((t-INTRO)/ITEM); if(j<N)return {k:'item',i:j,lt:t-INTRO-j*ITEM};
  return {k:'outro',i:N,lt:t-INTRO-N*ITEM}; }
function particles(t,S){
  let from,to,p;
  if(S.k==='intro'){from=null;to=SH[0];p=ease((t-0.2)/1.6);}
  else if(S.k==='item'){from=SH[S.i];to=SH[S.i+1];p=ease(S.lt/0.9);}
  else {from=SH[N];to=null;p=ease(S.lt/1.2);}
  const col=S.k==='outro'?`rgba(201,168,106,${0.18*(1-p)+0.05})`:null;
  for(let i=0;i<NP;i++){const b=base[i];
    const nx=b.x+Math.sin(t*b.sp+b.ph)*14, ny=b.y+Math.cos(t*b.sp*.8+b.ph)*14;
    let ax=from?from[i][0]:nx, ay=from?from[i][1]:ny, bx=to?to[i][0]:nx, by=to?to[i][1]:ny;
    // geçişte patlama: yolun ortasında dışarı it
    const burst=Math.sin(Math.PI*p)*(from&&to?60:0);
    let x=ax+(bx-ax)*p+Math.cos(b.ph)*burst, y=ay+(by-ay)*p+Math.sin(b.ph)*burst;
    if(to&&p>=1){x+=Math.sin(t*2+b.ph)*1.2;y+=Math.cos(t*2+b.ph)*1.2;}
    const a=.55+.45*(.5+.5*Math.sin(t*3+b.ph));
    X.fillStyle=col||(i%9===0?`rgba(244,241,234,${a})`:`rgba(201,168,106,${a})`);
    X.fillRect(x,y,b.sz,b.sz);}
}
function glow(){const g=X.createRadialGradient(W/2,600,40,W/2,600,620);g.addColorStop(0,'rgba(201,168,106,.13)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,200,W,900);}
function wrap(txt,font,maxw){X.font=font;const w=txt.split(' ');const L=[];let cur='';
  for(const x of w){const tt=cur?cur+' '+x:x; if(X.measureText(tt).width>maxw&&cur){L.push(cur);cur=x;}else cur=tt;} if(cur)L.push(cur);return L;}
function ustBant(t){
  X.fillStyle=WH;X.font='500 30px "IBM Plex Mono"';X.textAlign='left';X.textBaseline='alphabetic';
  X.letterSpacing='6px';X.fillText('PARANIN DİLİ',60,110);X.letterSpacing='0px';
  // rozet
  X.fillStyle=RED;X.fillRect(700,72,320,56);X.fillStyle=WH;X.font='400 34px Anton';X.textAlign='center';X.fillText('2027 · YZ SİMÜLASYONU',860,113);
  // kayan bant
  X.fillStyle='rgba(255,255,255,.06)';X.fillRect(0,160,W,54);X.fillStyle=GOLD;X.fillRect(0,160,8,54);
  X.save();X.beginPath();X.rect(0,160,W,54);X.clip();X.font='500 26px "IBM Plex Mono"';X.fillStyle='rgba(244,241,234,.8)';X.textAlign='left';
  const tk=D.ticker+'   ·   '; const tw=X.measureText(tk).width; let off=-(t*90)%tw;
  for(let x=off;x<W;x+=tw)X.fillText(tk,x+30,197); X.restore();
}
function item(S,t){const it=D.items[S.i], lt=S.lt;
  const a=cl(0,1,(lt-0.35)/0.35)*cl(0,1,(ITEM-lt)/0.25);
  X.globalAlpha=a;
  // tarih rozeti
  const sl=(1-ease((lt-0.35)/0.5))*-120;
  X.fillStyle=RED;X.fillRect(60+sl,980,150,52);X.fillStyle=WH;X.font='400 38px Anton';X.textAlign='center';X.fillText(it.m,135+sl,1020);
  X.fillStyle=WH;X.fillRect(60+sl,1032,150,96);X.fillStyle=BK;X.font='400 84px Anton';X.fillText(it.d,135+sl,1116);
  X.fillStyle=GOLD;X.font='500 26px "IBM Plex Mono"';X.textAlign='left';X.letterSpacing='4px';X.fillText(it.cat,236,1012);X.letterSpacing='0px';
  // başlık bandı
  const L=wrap(it.h.toLocaleUpperCase('tr-TR'),'400 62px Anton',560);
  const bw=ease((lt-0.45)/0.45);
  X.fillStyle=WH;X.fillRect(226,1028,(850-226)*bw,Math.max(100,L.length*70+30));
  X.save();X.beginPath();X.rect(226,1028,(850-226)*bw,400);X.clip();
  X.fillStyle=BK;X.font='400 62px Anton';L.forEach((l,k)=>X.fillText(l,248,1096+k*70));X.restore();
  // oran kutuları
  const yb=Math.max(1250,1028+Math.max(100,L.length*70+30)+36), c=ease((lt-0.9)/0.9);
  box(60,yb,380,'YAPAY ZEKÂ','%'+Math.round(it.ai*c),'Claude\'un olasılığı',GOLD,lt);
  box(460,yb,380,D.market_label,it.mk,it.mks,WH,lt);
  // sayaç
  X.fillStyle='rgba(244,241,234,.5)';X.font='500 24px "IBM Plex Mono"';X.textAlign='left';X.fillText(`${S.i+1}/${N}`,60,1470);
  X.globalAlpha=1;
}
function box(x,y,w,lab,val,sub,col,lt){const a=cl(0,1,(lt-0.8)/0.3);X.save();X.globalAlpha*=a;
  X.strokeStyle='rgba(244,241,234,.25)';X.lineWidth=2;X.strokeRect(x,y,w,170);
  X.fillStyle=col;X.fillRect(x,y,w,6);
  X.fillStyle='rgba(244,241,234,.7)';X.font='500 24px "IBM Plex Mono"';X.textAlign='left';X.letterSpacing='3px';X.fillText(lab,x+22,y+44);X.letterSpacing='0px';
  X.fillStyle=col;X.font='400 76px "DM Serif Display"';X.fillText(val,x+22,y+124);
  X.fillStyle='rgba(244,241,234,.55)';X.font='500 22px "Inter Tight"';X.fillText(sub,x+22,y+156);X.restore();}
function intro(S,t){const lt=S.lt;const a=cl(0,1,(lt-1.2)/0.4)*cl(0,1,(INTRO-lt)/0.3);X.globalAlpha=a;
  const L=wrap(D.hook,'400 76px Anton',900);X.fillStyle=WH;X.fillRect(60,990,960,L.length*86+40);
  X.fillStyle=BK;X.font='400 76px Anton';X.textAlign='left';L.forEach((l,k)=>X.fillText(l.toLocaleUpperCase('tr-TR'),84,1070+k*86));
  X.fillStyle=GOLD;X.font='500 32px "Inter Tight"';X.fillText(D.sub,62,1070+L.length*86+50);X.globalAlpha=1;}
function outro(S,t){const lt=S.lt;const a=cl(0,1,(lt-0.5)/0.5);X.globalAlpha=a;
  X.fillStyle='rgba(11,11,12,.86)';X.fillRect(40,250,1000,1260);
  X.fillStyle=WH;X.font='400 64px Anton';X.textAlign='left';X.fillText('2027, '+N+' BAŞLIKTA',70,340);
  X.font='500 22px "IBM Plex Mono"';X.fillStyle='rgba(244,241,234,.6)';X.textAlign='right';X.fillText('YZ',800,340);X.fillText('PİYASA',990,340);
  const rh=Math.min(104,1000/N);
  D.items.forEach((it,k)=>{const y=400+k*rh; const ra=cl(0,1,(lt-0.7-k*0.12)/0.3);X.globalAlpha=a*ra;
    X.fillStyle='rgba(244,241,234,.12)';X.fillRect(70,y+rh-12,920,2);
    X.textAlign='left';X.fillStyle=GOLD;X.font='500 24px "IBM Plex Mono"';X.fillText(it.m+' '+it.d,70,y+38);
    const L=wrap(it.h,'600 30px "Inter Tight"',520);X.fillStyle=WH;X.font='600 30px "Inter Tight"';L.slice(0,2).forEach((l,j)=>X.fillText(l,200,y+38+j*36));
    X.textAlign='right';X.fillStyle=GOLD;X.font='400 44px "DM Serif Display"';X.fillText('%'+it.ai,800,y+46);
    X.fillStyle=WH;X.fillText(it.mk,990,y+46);});
  X.globalAlpha=a*cl(0,1,(lt-2.2)/0.4);X.textAlign='left';X.fillStyle='rgba(244,241,234,.7)';X.font='500 26px "Inter Tight"';
  X.fillText('Simülasyondur. Yatırım tavsiyesi değildir.',70,1430);
  X.fillStyle=GOLD;X.font='400 44px Anton';X.fillText('31 ARALIK 2027: KİM HAKLI ÇIKTI?',70,1485);
  X.globalAlpha=1;}
window.render=function(t){X.fillStyle=BK;X.fillRect(0,0,W,H);glow();const S=seg(t);particles(t,S);ustBant(t);
  if(S.k==='intro')intro(S,t);else if(S.k==='item')item(S,t);else outro(S,t);
  // görseller temsilidir
  X.fillStyle='rgba(244,241,234,.35)';X.font='500 20px "Inter Tight"';X.textAlign='left';X.fillText('@atamertuysaler · Görseller temsilidir',60,1520);};
"""
JS = JS.replace('%INTRO%', str(INTRO)).replace('%ITEM%', str(ITEM)).replace('%OUTRO%', str(OUTRO))
html = f"""<!doctype html><html><head><meta charset=utf-8><style>{fonts} body{{margin:0;background:#000}}</style></head>
<body><canvas id=c width={W} height={H}></canvas><script>const DATA={json.dumps(D, ensure_ascii=False)};{JS}</script></body></html>"""
open(OUT + '/p.html', 'w', encoding='utf-8').write(html)


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        await pg.goto('file://' + OUT + '/p.html')
        await pg.evaluate("Promise.all(['400 40px Anton','500 20px \"IBM Plex Mono\"','600 20px \"Inter Tight\"','500 20px \"Inter Tight\"','400 40px \"DM Serif Display\"'].flatMap(f=>[document.fonts.load(f,'abc'),document.fonts.load(f,'İŞĞÜÇÖışğüçöâ₿')]))")
        await pg.evaluate('prep()')
        times = ([1.5, INTRO + 2.5, INTRO + 3 * ITEM + 2.5, DUR - 1.0] if preview else [i / FPS for i in range(int(DUR * FPS))])
        cv = await pg.query_selector('#c')
        for k, t in enumerate(times):
            await pg.evaluate(f'render({t})')
            await cv.screenshot(path=f'{OUT}/f/{k:05d}.jpg', type='jpeg', quality=92)
        await b.close()
    return len(times)

n = asyncio.run(main())
print('kare', n)
if preview:
    sys.exit()

# ses: müzik + her geçişte whoosh, oran sayarken klik, sonda boom
mus = f"{KIT}/muzik/{D['music']}.m4a"
ev = [(0.15, 'p_whoosh_bas', 0.9)]
for j in range(N):
    t0 = INTRO + j * ITEM
    ev += [(t0, 'p_whoosh_kisa', 0.8), (t0 + 0.9, 'p_tik', 0.5)]
ev += [(INTRO + N * ITEM, 'p_boom', 0.8)]
inputs = ['-i', mus] + sum([['-i', f'{SFX}/{e[1]}.wav'] for e in ev], [])
flt = [f"[0:a]atrim=0:{DUR},afade=t=in:d=0.5,afade=t=out:st={DUR-1.5}:d=1.5,volume=0.55[m]"]
for k, (t, f, v) in enumerate(ev):
    flt.append(f"[{k+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={v}[s{k}]")
flt.append('[m]' + ''.join(f'[s{k}]' for k in range(len(ev))) + f'amix=inputs={len(ev)+1}:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(flt), '-map', '[a]', '-t', str(DUR), f'{OUT}/ses.m4a'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{OUT}/f/%05d.jpg', '-i', f'{OUT}/ses.m4a',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{OUT}/yz2027_{ver}.mp4'], check=True)
print('tamam', f'{OUT}/yz2027_{ver}.mp4', DUR)
