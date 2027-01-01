"""YZ 2027 tahmin videosu: canvas motoru -> kareler -> mp4 (müzik + sfx).
Kullanım: python3 build.py tr|gl [--preview]"""
import asyncio, json, os, subprocess, sys

KIT = '/home/claude/paranin-dili/kit'
SFX = '/home/claude/pd_work/sfx'
W, H, FPS = 1080, 1920, 24
INTRO, ITEM, OUTRO = 2.6, 3.6, 8.0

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

function wrapW(txt,font,maxw){return wrap(txt,font,maxw);}
function fitText(txt,font,maxw){X.font=font;let t=txt;while(X.measureText(t).width>maxw&&t.length>3)t=t.slice(0,-2)+'…';return t;}
const BX=60, BR=850; // sağ 230 px IG arayüzüne açık kalır
function item(S,t){const it=D.items[S.i], lt=S.lt;
  const a=cl(0,1,(lt-0.25)/0.3)*cl(0,1,(ITEM-lt)/0.22); X.globalAlpha=a;
  const HF='400 68px Anton', LH=78, L=wrap(it.h.toLocaleUpperCase('tr-TR'),HF,BR-BX-56);
  const hH=L.length*LH+34, boxH=176, gap=18, rowA=58;
  const total=rowA+gap+hH+gap+boxH, top=1440-total;
  // satır A: tarih rozeti + kategori + sayaç
  const sl=(1-ease((lt-0.25)/0.45))*-80;
  X.fillStyle=RED;X.fillRect(BX+sl,top,190,rowA);
  X.fillStyle=WH;X.font='400 40px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(it.m+' '+it.d,BX+95+sl,top+rowA/2+2);
  X.textAlign='left';X.fillStyle=GOLD;X.font='500 28px "IBM Plex Mono"';X.letterSpacing='4px';X.fillText(it.cat,BX+214,top+rowA/2+1);X.letterSpacing='0px';
  X.textAlign='right';X.fillStyle='rgba(244,241,234,.8)';X.font='500 26px "IBM Plex Mono"';X.fillText(`${S.i+1}/${N}`,BR,top+rowA/2+1);
  X.textBaseline='alphabetic';
  // satır B: başlık bandı
  const yB=top+rowA+gap, bw=ease((lt-0.35)/0.4);
  X.fillStyle=WH;X.fillRect(BX,yB,(BR-BX)*bw,hH);
  X.save();X.beginPath();X.rect(BX,yB,(BR-BX)*bw,hH);X.clip();X.fillStyle=BK;X.font=HF;X.textAlign='left';
  L.forEach((l,k)=>X.fillText(l,BX+28,yB+17+LH*(k+1)-14));X.restore();
  // satır C: iki kutu
  const yC=yB+hH+gap, c=ease((lt-0.7)/0.7), w2=(BR-BX-gap)/2;
  const v1=it.t==='p'?('%'+Math.round(it.ai*c)):it.aiv;
  box(BX,yC,w2,boxH,it.t==='p'?'YZ OLASILIĞI':'YZ TAHMİNİ',v1,'Claude · 2027',GOLD,lt);
  box(BX+w2+gap,yC,w2,boxH,it.mkl,it.mk,it.mks,WH,lt);
  X.globalAlpha=1;}
function box(x,y,w,h,lab,val,sub,col,lt){const a=cl(0,1,(lt-0.6)/0.3);X.save();X.globalAlpha*=a;
  X.fillStyle='rgba(11,11,12,.78)';X.fillRect(x,y,w,h);
  X.strokeStyle='rgba(244,241,234,.28)';X.lineWidth=2;X.strokeRect(x,y,w,h);X.fillStyle=col;X.fillRect(x,y,w,6);
  X.textAlign='left';X.fillStyle='rgba(244,241,234,.9)';X.font='500 25px "IBM Plex Mono"';X.letterSpacing='3px';X.fillText(fitText(lab,'500 25px "IBM Plex Mono"',w-40),x+22,y+46);X.letterSpacing='0px';
  let vf=72;X.font=`400 ${vf}px "DM Serif Display"`;while(X.measureText(val).width>w-40&&vf>40){vf-=4;X.font=`400 ${vf}px "DM Serif Display"`;}
  X.fillStyle=col;X.fillText(val,x+22,y+120);
  X.fillStyle='rgba(244,241,234,.82)';X.font='500 24px "Inter Tight"';X.fillText(fitText(sub,'500 24px "Inter Tight"',w-40),x+22,y+158);X.restore();}
function intro(S,t){const a=cl(0,1,(S.lt-1.0)/0.4)*cl(0,1,(INTRO-S.lt)/0.3);X.globalAlpha=a;
  X.textAlign='center';X.fillStyle=GOLD;X.font='500 30px "IBM Plex Mono"';X.letterSpacing='6px';X.fillText(D.label,W/2,1020);X.letterSpacing='0px';X.globalAlpha=1;}
function outro(S,t){const lt=S.lt, per=(N<=10?N:8), pages=Math.ceil(N/per), pd=OUTRO/pages;
  const pg=Math.min(pages-1,Math.floor(lt/pd)), plt=lt-pg*pd;
  const a=cl(0,1,plt/0.35)*(pg<pages-1?cl(0,1,(pd-plt)/0.3):1);X.globalAlpha=a;
  X.fillStyle='rgba(11,11,12,.9)';X.fillRect(40,250,1000,1230);
  X.textAlign='left';X.fillStyle=WH;X.font='400 66px Anton';X.fillText('2027, '+N+' TAHMİN',70,345);
  X.fillStyle='rgba(244,241,234,.75)';X.font='500 24px "IBM Plex Mono"';X.fillText((pg+1)+'/'+pages,70,385);
  X.textAlign='right';X.fillText('YZ',760,385);X.fillText('BUGÜN',990,385);
  const rows=D.items.slice(pg*per,pg*per+per), rh=Math.min(118,Math.floor(920/per));
  rows.forEach((it,k)=>{const y=410+k*rh, ra=cl(0,1,(plt-0.3-k*0.09)/0.25);X.globalAlpha=a*ra;
    X.fillStyle='rgba(244,241,234,.14)';X.fillRect(70,y+rh-8,920,2);
    X.textAlign='left';X.fillStyle=GOLD;X.font='500 24px "IBM Plex Mono"';X.fillText(it.m+' '+it.d,70,y+36);
    let tf=32;X.font=`600 ${tf}px "Inter Tight"`;while(X.measureText(it.h).width>500&&tf>22){tf-=1;X.font=`600 ${tf}px "Inter Tight"`;}X.fillStyle=WH;X.fillText(fitText(it.h,X.font,500),70,y+76);
    const v1=it.t==='p'?('%'+it.ai):it.aiv;
    X.textAlign='right';let f=46;X.font=`400 ${f}px "DM Serif Display"`;while(X.measureText(v1).width>220&&f>28){f-=3;X.font=`400 ${f}px "DM Serif Display"`;}
    X.fillStyle=GOLD;X.fillText(v1,760,y+74);
    f=40;X.font=`400 ${f}px "DM Serif Display"`;while(X.measureText(it.mk).width>200&&f>26){f-=3;X.font=`400 ${f}px "DM Serif Display"`;}
    X.fillStyle=WH;X.fillText(it.mk,990,y+74);});
  X.globalAlpha=(pg===pages-1)?a*cl(0,1,(plt-1.0)/0.4):0;X.textAlign='left';
  X.fillStyle='rgba(244,241,234,.85)';X.font='500 28px "Inter Tight"';X.fillText('Simülasyondur. Yatırım tavsiyesi değildir.',70,1410);
  X.fillStyle=GOLD;X.font='400 46px Anton';X.fillText('31 ARALIK 2027: KİM HAKLI ÇIKACAK?',70,1462);
  X.globalAlpha=1;}
window.render=function(t){X.fillStyle=BK;X.fillRect(0,0,W,H);glow();const S=seg(t);particles(t,S);ustBant(t);
  if(S.k==='intro')intro(S,t);else if(S.k==='item')item(S,t);else outro(S,t);
  // görseller temsilidir
  X.fillStyle='rgba(244,241,234,.6)';X.font='500 22px "Inter Tight"';X.textAlign='left';X.fillText('@atamertuysaler · Görseller temsilidir',60,1500);};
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
        times = ([1.8, INTRO + 2.5, INTRO + 6 * ITEM + 2.5, INTRO + 12 * ITEM + 2.5, INTRO + N*ITEM + 2.0, DUR - 0.5] if preview else [i / FPS for i in range(int(DUR * FPS))])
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
    ev += [(t0, 'p_whoosh_kisa', 0.7), (t0 + 0.7, 'p_tik', 0.45)]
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
