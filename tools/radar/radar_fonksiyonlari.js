// pd_scan
(async(U)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
const num=s=>{if(!s)return 0; s=s.trim().replace(/\s/g,''); const m=s.match(/([\d.,]+)(Mn|B|K|M|bin)?/i); if(!m)return 0; let x=parseFloat(m[1].replace(/\./g,'').replace(',','.')); const u=(m[2]||'').toLowerCase(); if(u==='mn'||u==='m')x*=1e6; else if(u==='b'||u==='k'||u==='bin')x*=1e3; return Math.round(x)};
for(let i=0;i<8;i++){ if(document.querySelectorAll('a[href*="/reel/"]').length>=9) break; await sl(700);}
const meta=document.querySelector('meta[name=description]')?.content||''; const f=num((meta.match(/^([^ ]+)\s*Takip/)||[])[1]);
const as=[...document.querySelectorAll('a[href*="/reel/"]')].slice(0,18); const vs=as.map(a=>num(a.innerText.split('\n')[0]));
const s=[...vs].filter(v=>v>0).sort((a,b)=>a-b); const med=s.length?s[Math.floor(s.length/2)]:0;
const db=JSON.parse(localStorage.getItem('pd_tarama')||'{}'); const rec={f,med,n:vs.length,items:[]};
const now=Date.now(); let out=[];
for(let i=0;i<as.length;i++){ if(vs[i]<500000) continue;
 as[i].click(); let d=null; for(let k=0;k<10;k++){ await sl(500); d=document.querySelector('div[role=dialog] time[datetime]'); if(d) break;}
 const dt=d?d.getAttribute('datetime'):''; const dlg=document.querySelector('div[role=dialog]');
 const cap=dlg?([...dlg.querySelectorAll('h1,span')].map(e=>e.innerText).find(t=>t&&t.length>25)||'').slice(0,220):'';
 const age=dt?(now-Date.parse(dt))/864e5:999;
 if(age<=14){ rec.items.push({v:vs[i],dt:dt.slice(0,10),cap,h:location.pathname}); out.push(Math.round(vs[i]/1e3)+'B/'+dt.slice(5,10)+'/'+(med?(vs[i]/med).toFixed(1):'?')+'x');}
 const cl=[...document.querySelectorAll('svg[aria-label]')].find(x=>/Kapat|Close/i.test(x.getAttribute('aria-label'))); if(cl) cl.closest('button,div[role=button]')?.click(); else document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})); await sl(900);
}
db[U]=rec; localStorage.setItem('pd_tarama',JSON.stringify(db)); return U+' f'+Math.round(f/1e3)+'B m'+Math.round(med/1e3)+'B n'+vs.length+(out.length?' >> '+out.join(' '):'')})

// pd_fn
(async(NICHE)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms)); await sl(3500);
const f=document.querySelector('a[href*="/reel/"],a[href*="/p/"]'); if(!f) return 'yok'; f.click(); await sl(2500);
const db=JSON.parse(localStorage.getItem('pd_kesif')||'{}'); let n=0;
for(let i=0;i<22;i++){ const d=document.querySelector('div[role=dialog]'); if(!d) break;
 const a=[...d.querySelectorAll('a[href^="/"]')].map(x=>x.getAttribute('href')).find(h=>/^\/[A-Za-z0-9._]+\/$/.test(h)&&!/^\/(explore|reels|direct|accounts)\//.test(h));
 if(a){const u=a.replace(/\//g,''); db[u]=db[u]||{n:0,k:{}}; db[u].n++; db[u].k[NICHE]=(db[u].k[NICHE]||0)+1; n++;}
 const nx=[...d.querySelectorAll('svg[aria-label]')].find(s=>/Sonraki|Next/i.test(s.getAttribute('aria-label'))); if(!nx) break; nx.closest('button,div[role=button]')?.click(); await sl(1100);}
localStorage.setItem('pd_kesif',JSON.stringify(db)); return n+' / '+Object.keys(db).length})