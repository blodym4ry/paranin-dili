// TSMC: Apple ve Nvidia'nın çipini yapan şirket. Sinematik FV, koyu zemin, altın vurgu.
// Avatar kartı (HERO) aralıklarında sahne BOŞ: kar başı "Asıl şaşırtıcı rakam ise kârda." , risk başı "Ama bir risk var:", close.
// İçerik alanı x 100–880, y 480–1180; sol alt (x<360, y>1190) PIP'e boş.
import React from "react";
import { blurIn, ease, pop, prog, useScene } from "../../../src/engine";
import { LEAD } from "../../../src/engine/Stage";
import { DIM, MONO, RED, SANS, W, abs, dash } from "../../mythos/scenes/Line";
import { Cam, Flash, Glitch, Label, WD, X0 } from "../../mythos3/scenes/Fx";
import { GOLD, GREEN, Num, Tag } from "../../asgari/scenes/Asgari";

const sec = (fps: number, s: number) => Math.round(s * fps);
const win = (f: number, a: number, b: number, d = 6) => (f < a - d || f > b + d ? 0 : Math.min(prog(f, a - d, d), 1 - prog(f, b, d)));
const cnt = (f: number, start: number, dur: number, from: number, to: number) => (f < start ? from : f >= start + dur ? to : from + (to - from) * Math.min(1, prog(f, start, dur, ease.outHard) / 0.999));
const dec = (v: number, d = 1) => v.toFixed(d).replace(".", ",");

// ---------------------------------------------------------------- çizimler
export const Chip: React.FC<{ size?: number; label?: React.ReactNode; glow?: number; color?: string }> = ({ size = 360, label, glow = 0, color = GOLD }) => {
  const pins = Array.from({ length: 7 }, (_, i) => 52 + i * 16);
  return (
    <div style={{ position: "relative", width: size, height: size }}>
      <svg width={size} height={size} viewBox="0 0 160 160" style={{ position: "absolute", inset: 0, overflow: "visible", filter: glow ? `drop-shadow(0 0 ${24 * glow}px ${color})` : undefined }}>
        {pins.map((p) => (
          <g key={p} stroke={DIM} strokeWidth="3">
            <line x1={p} y1="8" x2={p} y2="28" /><line x1={p} y1="132" x2={p} y2="152" />
            <line x1="8" y1={p} x2="28" y2={p} /><line x1="132" y1={p} x2="152" y2={p} />
          </g>
        ))}
        <rect x="28" y="28" width="104" height="104" rx="10" fill="#0d0d0f" stroke={color} strokeWidth="4" />
        <rect x="42" y="42" width="76" height="76" rx="4" fill="none" stroke="#2c2c30" strokeWidth="2" />
        <path d="M42 70 H62 V90 H86 V58 H118" fill="none" stroke="#2c2c30" strokeWidth="2" />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center" }}>{label}</div>
    </div>
  );
};

export const Island: React.FC<{ w?: number; draw?: number; fill?: string; stroke?: string }> = ({ w = 260, draw = 1, fill = "#121214", stroke = W }) => (
  <svg width={w} height={w * 1.9} viewBox="0 0 120 228" style={{ overflow: "visible" }}>
    <path d="M78 6 C96 14 112 40 110 70 C108 104 96 140 80 170 C68 194 56 214 44 222 C36 200 22 176 14 146 C6 116 8 80 22 50 C34 26 56 2 78 6 Z" fill={fill} stroke={stroke} strokeWidth="3.5" strokeLinejoin="round" {...dash(draw, 620)} />
  </svg>
);

export const Factory: React.FC<{ w?: number; color?: string; smoke?: number; f?: number }> = ({ w = 220, color = W, smoke = 0, f = 0 }) => (
  <svg width={w} height={w * 0.75} viewBox="0 0 200 150" style={{ overflow: "visible" }}>
    <path d="M10 140 V70 L55 95 V70 L100 95 V70 L145 95 V40 H175 V140 Z" fill="#0d0d0f" stroke={color} strokeWidth="5" strokeLinejoin="round" />
    {[30, 75, 120].map((x) => <rect key={x} x={x} y="110" width="18" height="18" fill={GOLD} opacity="0.8" />)}
    {smoke > 0 && [0, 1, 2].map((i) => {
      const k = ((f / 30 + i * 0.33) % 1);
      return <circle key={i} cx={160 + 10 * k} cy={30 - 50 * k} r={8 + 10 * k} fill="none" stroke={DIM} strokeWidth="2" opacity={smoke * (1 - k)} />;
    })}
  </svg>
);

const Phone: React.FC<{ w?: number }> = ({ w = 150 }) => (
  <svg width={w} height={w * 1.9} viewBox="0 0 100 190" style={{ overflow: "visible" }}>
    <rect x="4" y="4" width="92" height="182" rx="16" fill="#0d0d0f" stroke={W} strokeWidth="4" />
    <rect x="14" y="20" width="72" height="140" rx="4" fill="#060607" stroke="#2c2c30" strokeWidth="2" />
    <rect x="36" y="168" width="28" height="6" rx="3" fill={DIM} />
  </svg>
);

const Gpu: React.FC<{ w?: number }> = ({ w = 300 }) => (
  <svg width={w} height={w * 0.5} viewBox="0 0 300 150" style={{ overflow: "visible" }}>
    <rect x="6" y="20" width="288" height="110" rx="12" fill="#0d0d0f" stroke={W} strokeWidth="4" />
    {[80, 220].map((cx) => (
      <g key={cx}><circle cx={cx} cy="75" r="40" fill="none" stroke={W} strokeWidth="3" />
        {[0, 60, 120, 180, 240, 300].map((a) => <line key={a} x1={cx} y1="75" x2={cx + 36 * Math.cos((a * Math.PI) / 180)} y2={75 + 36 * Math.sin((a * Math.PI) / 180)} stroke={DIM} strokeWidth="3" />)}
      </g>
    ))}
    <path d="M40 130 V146 H200 V130" fill="none" stroke={GOLD} strokeWidth="4" />
  </svg>
);

const Server: React.FC<{ w?: number; f?: number }> = ({ w = 200, f = 0 }) => (
  <svg width={w} height={w * 1.5} viewBox="0 0 120 180" style={{ overflow: "visible" }}>
    <rect x="4" y="4" width="112" height="172" rx="8" fill="#0d0d0f" stroke={W} strokeWidth="4" />
    {[0, 1, 2, 3, 4].map((i) => (
      <g key={i}><rect x="14" y={16 + i * 32} width="92" height="24" rx="3" fill="none" stroke="#2c2c30" strokeWidth="2" />
        <circle cx="96" cy={28 + i * 32} r="4" fill={(Math.floor(f / 6) + i) % 3 === 0 ? GREEN : "#2c2c30"} /></g>
    ))}
  </svg>
);

const Bill: React.FC<{ w?: number; color?: string }> = ({ w = 150, color = GREEN }) => (
  <div style={{ width: w, height: w * 0.5, border: `4px solid ${color}`, borderRadius: 10, background: "#0d0d0f", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SANS, fontWeight: 900, fontSize: w * 0.32, color }}>$</div>
);

const Card: React.FC<{ title: string; sub?: string; color?: string; children?: React.ReactNode; w?: number }> = ({ title, sub, color = W, children, w = 320 }) => (
  <div style={{ width: w, border: `3px solid ${color}`, borderRadius: 18, background: "#0d0d0f", padding: "18px 14px", display: "flex", flexDirection: "column", alignItems: "center", gap: 12 }}>
    {children}
    <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 40, color, letterSpacing: "0.02em" }}>{title}</div>
    {sub && <div style={{ fontFamily: MONO, fontSize: 22, color: DIM, letterSpacing: "0.08em" }}>{sub}</div>}
  </div>
);

// ---------------------------------------------------------------- HOOK: baba Apple, sen Nvidia, çipi kim yapıyor?
export const Hook: React.FC = () => {
  const { f, cue } = useScene();
  const tApple = cue("Apple'ı"), tNv = cue("Nvidia'yı"), tCip = cue("çipini"), tAd = cue("adını"), tDuy = cue("duymadı.");
  const line = (x1: number, y1: number, p: number) => <path d={`M${x1} ${y1} C ${x1} 880, 490 880, 490 830`} fill="none" stroke={GOLD} strokeWidth="4" strokeDasharray="10 10" opacity={p} />;
  return (
    <Cam f={f} from={0} hits={[tDuy]}>
      {/* kare 0: büyük soru + çip */}
      <div style={{ ...abs(X0, 520), width: WD, textAlign: "center" }}><Tag text="BU ÇİPİ KİM YAPIYOR?" color={GOLD} size={50} /></div>
      <div style={{ ...abs(330, 620), transform: `scale(${0.92 + 0.08 * prog(f, 0, 20)})`, transformOrigin: "160px 160px" }}>
        <Chip size={320} glow={f >= tDuy ? 1 : 0.3} label={f >= tDuy ? <Glitch f={f} at={tDuy} text="???" size={96} color={RED} /> : <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 96, color: W }}>?</div>} />
      </div>
      <svg width="1080" height="1920" style={abs(0, 0)}>
        {f >= tCip - 3 && line(240, 940, prog(f, tCip - 3, 10))}
        {f >= tCip && line(740, 940, prog(f, tCip, 10))}
      </svg>
      {f >= tApple - 3 && (
        <div style={{ ...abs(110, 900), ...pop(f, tApple - 3, { from: 0.6 }) }}>
          <Card title="APPLE" sub="BABAN" w={260}><Phone w={60} /></Card>
        </div>
      )}
      {f >= tNv - 3 && (
        <div style={{ ...abs(600, 900), ...pop(f, tNv - 3, { from: 0.6 }) }}>
          <Card title="NVIDIA" sub="SEN" w={270}><Gpu w={150} /></Card>
        </div>
      )}
      {f >= tAd && f < tDuy && <div style={{ ...abs(X0, 1145), width: WD, opacity: prog(f, tAd, 8) }}><Label text="ADI: ··········" color={DIM} size={30} /></div>}
      <Flash f={f} at={[tDuy]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- ADI: ??? → TSMC, Tayvan adası, fabrika
export const Adi: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tT = cue("TSMC."), tTay = cue("Tayvan'da,"), tBas = cue("başkasının"), tUre = cue("üreten"), tFab = cue("fabrika");
  return (
    <Cam f={f} from={s0} hits={[tT, tFab]}>
      <div style={{ ...abs(110, 600), ...blurIn(f, s0) }}>
        <Chip size={320} glow={f >= tT ? 1 : 0.2} label={f >= tT ? <Glitch f={f} at={tT} text="TSMC" size={60} color={GOLD} /> : <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 96, color: RED }}>???</div>} />
      </div>
      {f >= tBas - 3 && (
        <div style={{ ...abs(110, 960), width: 320, opacity: prog(f, tBas - 3, 8) }}>
          <Label text="TASARIM: BAŞKASI" color={DIM} size={26} />
          <div style={{ height: 10 }} />
          {f >= tUre - 2 && <Label text="ÜRETİM: TSMC" color={GOLD} size={30} />}
        </div>
      )}
      {f >= tTay - 4 && (
        <div style={{ ...abs(600, 560), ...blurIn(f, tTay - 4) }}>
          <Island w={230} draw={prog(f, tTay - 4, 24, ease.out)} />
          <div style={{ ...abs(-40, 450), width: 310 }}><Label text="TAYVAN" color={W} size={32} /></div>
        </div>
      )}
      {f >= tFab - 3 && (
        <div style={{ ...abs(630, 760), ...pop(f, tFab - 3, { from: 0.4 }) }}><Factory w={170} smoke={1} f={f} color={GOLD} /></div>
      )}
      <Flash f={f} at={[tT]} color={GOLD} />
    </Cam>
  );
};

// ---------------------------------------------------------------- ÜRETİM: üç tasarım kartı ✕ üretim → TSMC fabrikası
export const Uretim: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tNv = cue("Nvidia"), tAmd = cue("AMD"), tTas = cue("tasarlıyor,"), tUrm = cue("üretmiyor."), tUre = cue("Üretimi"), tT = cue("TSMC");
  const cards = [{ n: "APPLE", t: s0 + 4, x: 100 }, { n: "NVIDIA", t: tNv - 3, x: 370 }, { n: "AMD", t: tAmd - 3, x: 640 }];
  return (
    <Cam f={f} from={s0} hits={[tUrm, tT]}>
      {cards.map((c, i) => f >= c.t ? (
        <div key={i} style={{ ...abs(c.x, 560), width: 240, ...pop(f, c.t, { from: 0.6 }) }}>
          <div style={{ border: `3px dashed ${f >= tTas ? "#4a90e2" : W}`, borderRadius: 14, padding: "16px 0", background: "#0a1220", display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
            <Chip size={110} color="#4a90e2" />
            <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 34, color: W }}>{c.n}</div>
            {f >= tTas && <div style={{ fontFamily: MONO, fontSize: 20, color: "#4a90e2" }}>TASARIM ✓</div>}
          </div>
          {f >= tUrm && f < tUre && <div style={{ ...abs(40, 90), ...pop(f, tUrm + i * 3, { from: 1.6 }) }}><Tag text="ÜRETİM ✕" color={RED} size={30} /></div>}
        </div>
      ) : null)}
      {f >= tUre - 4 && (
        <div style={blurIn(f, tUre - 4)}>
          <svg width="1080" height="1920" style={abs(0, 0)}>
            {[220, 490, 760].map((x, i) => <path key={i} d={`M${x} 840 L490 950`} stroke={GOLD} strokeWidth="4" fill="none" {...dash(prog(f, tUre - 4 + i * 2, 12), 400)} />)}
          </svg>
          <div style={{ ...abs(330, 940), display: "flex", alignItems: "center", gap: 18 }}>
            <Factory w={200} color={GOLD} smoke={1} f={f} />
          </div>
          {f >= tT && <div style={{ ...abs(560, 1000), ...pop(f, tT, { from: 1.4 }) }}><Tag text="TSMC" color={GOLD} size={56} /></div>}
        </div>
      )}
      <Flash f={f} at={[tUrm]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- PAY: her 4 dolardan 3'ü
export const Pay: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tBuy = cue("büyüklüğü"), tDun = cue("Dünyada"), t4 = cue("4"), t3 = cue("3"), tSir = cue("şirkete");
  const slide = prog(f, t3, sec(fps, 0.7), ease.out);
  return (
    <Cam f={f} from={s0} hits={[t3, tSir]}>
      {f < tDun && (
        <div style={{ ...abs(X0, 640), width: WD, display: "flex", justifyContent: "center", opacity: win(f, s0, tDun - 4), ...blurIn(f, s0) }}>
          <div style={{ transform: `scale(${1 + 0.15 * prog(f, tBuy, 20)})` }}><Chip size={340} glow={0.6} label={<div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 64, color: GOLD }}>TSMC</div>} /></div>
        </div>
      )}
      {f >= tDun - 4 && (
        <div style={blurIn(f, tDun - 4)}>
          <div style={{ ...abs(X0, 560), width: WD }}><Label text="SİPARİŞLE ÇİP ÜRETİMİ · DÜNYA PAZARI" color={DIM} size={26} /></div>
          {/* TSMC kutusu ve diğerleri */}
          <div style={{ ...abs(110, 900), width: 520, height: 260, border: `3px solid ${GOLD}`, borderRadius: 18, background: "rgba(232,181,74,.06)" }}><div style={{ ...abs(0, 214), width: 520 }}><Label text="TSMC" color={GOLD} size={34} /></div></div>
          <div style={{ ...abs(680, 900), width: 200, height: 260, border: `3px solid ${DIM}`, borderRadius: 18 }}><div style={{ ...abs(0, 214), width: 200 }}><Label text="DİĞERLERİ" color={DIM} size={24} /></div></div>
          {f >= t4 - 3 && [0, 1, 2, 3].map((i) => {
            const x0 = 115 + i * 195, y0 = 660;
            const x1 = i < 3 ? 140 + i * 160 : 705, y1 = 960;
            const x = x0 + (x1 - x0) * slide, y = y0 + (y1 - y0) * slide;
            return <div key={i} style={{ ...abs(x, y), ...pop(f, t4 - 3 + i * 2, { from: 0.5 }) }}><Bill w={150} color={i < 3 ? GOLD : DIM} /></div>;
          })}
          {f >= tSir && <div style={{ ...abs(X0, 800), width: WD, textAlign: "center", ...pop(f, tSir, { from: 1.4 }) }}><Tag text="%72,5 · TRENDFORCE, 2Ç 2026" color={GOLD} size={40} /></div>}
        </div>
      )}
      <Flash f={f} at={[t3]} color={GOLD} />
    </Cam>
  );
};

// ---------------------------------------------------------------- KÂR: (HERO) → 46,7 Mr $ satış, 23,6 Mr $ kâr, her 2 dolardan 1'i
export const Kar: React.FC = () => {
  const { f, fps, cue } = useScene();
  const tUc = cue("Üçüncü"), t46 = cue("46,7"), t23 = cue("23,6"), tYani = cue("Yani"), tBir = cue("birini,"), tTut = cue("tutuyor.");
  if (f < tUc - 4) return null;
  return (
    <Cam f={f} from={tUc} hits={[t23, tBir]}>
      {f < tYani - 2 && (
        <div style={{ opacity: win(f, tUc - 4, tYani - 6), ...blurIn(f, tUc - 4) }}>
          <div style={{ ...abs(X0, 560), width: WD }}><Label text="TSMC · TEMMUZ–EYLÜL 2026" color={DIM} size={28} /></div>
          <div style={{ ...abs(X0, 640), width: WD }}><Label text="SATIŞ" color={W} size={34} /></div>
          <div style={{ ...abs(X0, 690), width: WD }}><Num v={`${dec(cnt(f, t46 - 3, sec(fps, 1), 0, 46.7))} Mr $`} size={140} color={W} /></div>
          {f >= t23 - 3 && (
            <div style={pop(f, t23 - 3, { from: 0.7 })}>
              <div style={{ ...abs(X0, 900), width: WD }}><Label text="NET KÂR" color={GOLD} size={34} /></div>
              <div style={{ ...abs(X0, 950), width: WD }}><Num v={`${dec(cnt(f, t23 - 3, sec(fps, 1), 0, 23.6))} Mr $`} size={140} color={GOLD} /></div>
            </div>
          )}
        </div>
      )}
      {f >= tYani - 4 && (
        <div style={blurIn(f, tYani - 4)}>
          <div style={{ ...abs(X0, 560), width: WD }}><Label text="HER 2 DOLARLIK SATIŞ" color={DIM} size={30} /></div>
          {[0, 1].map((i) => {
            const keep = i === 1 && f >= tBir;
            return (
              <div key={i} style={{ ...abs(170 + i * 400, 680), transform: `translateY(${i === 0 && f >= tBir ? -40 * prog(f, tBir, 12) : 0}px)`, opacity: i === 0 && f >= tBir ? 1 - 0.65 * prog(f, tBir, 12) : 1 }}>
                <div style={{ width: 240, height: 240, borderRadius: "50%", border: `8px solid ${keep ? GOLD : W}`, background: keep ? "rgba(232,181,74,.15)" : "#0d0d0f", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SANS, fontWeight: 900, fontSize: 130, color: keep ? GOLD : W, boxShadow: keep ? `0 0 60px ${GOLD}` : "none" }}>$</div>
                <div style={{ marginTop: 18 }}><Label text={i === 0 ? "MASRAF" : keep ? "KÂR" : "?"} color={keep ? GOLD : DIM} size={34} /></div>
              </div>
            );
          })}
          {f >= tTut && <div style={{ ...abs(X0, 1080), width: WD, textAlign: "center", ...pop(f, tTut, { from: 1.4 }) }}><Tag text="NET KÂR MARJI %51,1" color={GOLD} size={46} /></div>}
        </div>
      )}
      <Flash f={f} at={[t23]} color={GOLD} />
    </Cam>
  );
};

// ---------------------------------------------------------------- BÜYÜME: 3Ç25 → 3Ç26 net kâr, +%68,7, yapay zekâ çipleri
export const Buyume: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t68 = cue("68,7"), tYap = cue("yapay"), tCog = cue("çoğu"), tFab = cue("fabrikalardan");
  const base = 1120, H = 430;
  const h1 = H * (452 / 763) * prog(f, s0 + 4, 18, ease.out), h2 = H * prog(f, t68 - 6, sec(fps, 0.8), ease.out);
  return (
    <Cam f={f} from={s0} hits={[t68, tFab]}>
      {f < tYap + 4 && (
        <div style={{ opacity: win(f, s0, tYap - 2), ...blurIn(f, s0) }}>
          <div style={{ ...abs(X0, 560), width: WD }}><Label text="NET KÂR · TEMMUZ–EYLÜL" color={DIM} size={28} /></div>
          <div style={{ ...abs(200, base - h1), width: 220, height: h1, background: "#3a3a3e", borderRadius: "10px 10px 0 0" }} />
          <div style={{ ...abs(560, base - h2), width: 220, height: h2, background: GOLD, borderRadius: "10px 10px 0 0" }} />
          <div style={{ ...abs(200, base + 10), width: 220 }}><Label text="2025" color={W} size={32} /></div>
          <div style={{ ...abs(560, base + 10), width: 220 }}><Label text="2026" color={GOLD} size={32} /></div>
          {f >= t68 && <div style={{ ...abs(520, base - h2 - 100), ...pop(f, t68, { from: 1.4 }) }}><Tag text="+%68,7" color={GREEN} size={60} /></div>}
        </div>
      )}
      {f >= tYap - 4 && (
        <div style={blurIn(f, tYap - 4)}>
          <div style={{ ...abs(330, 560) }}><Chip size={320} glow={0.5 + 0.5 * Math.sin(f / 6) ** 2} label={<div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 70, color: GOLD }}>YZ</div>} /></div>
          {f >= tCog - 3 && <div style={{ ...abs(X0, 900), width: WD, opacity: prog(f, tCog - 3, 8) }}><Label text="YAPAY ZEKÂ ÇİPLERİ" color={W} size={32} /></div>}
          {f >= tFab - 4 && (
            <div style={{ ...abs(150, 960), display: "flex", alignItems: "flex-end", gap: 30, ...blurIn(f, tFab - 4) }}>
              <Factory w={190} color={GOLD} smoke={1} f={f} />
              {[0, 1, 2].map((i) => { const k = ((f - tFab) / 40 + i / 3) % 1; return <div key={i} style={{ transform: `translateX(${k * 120}px)`, opacity: 1 - k }}><Chip size={70} /></div>; })}
            </div>
          )}
        </div>
      )}
      <Flash f={f} at={[t68]} color={GREEN} />
    </Cam>
  );
};

// ---------------------------------------------------------------- RİSK: (HERO) → tek ada, kırmızı halka → Arizona
export const Risk: React.FC = () => {
  const { f, cue } = useScene();
  const tUr = cue("üretimin"), tAda = cue("adada."), tAm = cue("Amerika"), tAri = cue("Arizona'da"), tKur = cue("kurduruyor.");
  if (f < tUr - 4) return null;
  const toUS = prog(f, tAm, 24, ease.out);
  return (
    <Cam f={f} from={tUr} hits={[tAda, tKur]}>
      <div style={{ ...abs(380 - 210 * toUS, 580), ...blurIn(f, tUr - 4) }}>
        <Island w={210 - 40 * toUS} fill="#151517" stroke={f >= tAda ? RED : W} />
        {f >= tAda && [0, 1, 2].map((i) => { const k = ((f - tAda) / 45 + i / 3) % 1; return <div key={i} style={{ ...abs(105 - 40 * toUS - 180 * k, 200 - 180 * k), width: 360 * k, height: 360 * k, borderRadius: "50%", border: `4px solid ${RED}`, opacity: (1 - k) * 0.8 }} />; })}
        {f >= tAda && <div style={{ ...abs(-60, 420), width: 330, ...pop(f, tAda, { from: 1.4 }) }}><Tag text="TEK ADA" color={RED} size={44} /></div>}
      </div>
      {f >= tAm - 2 && (
        <div style={blurIn(f, tAm - 2)}>
          <svg width="1080" height="1920" style={abs(0, 0)}><path d="M330 760 C 440 620, 560 620, 640 720" fill="none" stroke={GOLD} strokeWidth="5" strokeDasharray="14 10" {...dash(prog(f, tAm, 20), 500)} /></svg>
          {f >= tAri - 3 && (
            <div style={{ ...abs(560, 740), ...pop(f, tAri - 3, { from: 0.6 }) }}>
              <Card title="ARİZONA" sub="ABD" color={GOLD} w={300}><Factory w={160} color={GOLD} smoke={1} f={f} /></Card>
            </div>
          )}
          {f >= tKur && <div style={{ ...abs(520, 1100), ...pop(f, tKur, { from: 1.4 }) }}><Tag text="YENİ FABRİKALAR" color={GOLD} size={38} /></div>}
        </div>
      )}
      <Flash f={f} at={[tAda]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- YOL: telefon ve sunucu → Tayvan
export const Yol: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tCh = cue("ChatGPT'yi"), tYol = cue("yolu,"), tTay = cue("Tayvan'dan");
  const lp = prog(f, tYol - 3, 24, ease.out);
  return (
    <Cam f={f} from={s0} hits={[tTay]}>
      <div style={{ ...abs(160, 560), ...blurIn(f, s0) }}><Phone w={150} /><div style={{ marginTop: 10 }}><Label text="TELEFONUN" color={W} size={26} /></div></div>
      {f >= tCh - 3 && <div style={{ ...abs(660, 560), ...blurIn(f, tCh - 3) }}><Server w={170} f={f} /><div style={{ marginTop: 10 }}><Label text="YAPAY ZEKÂ" color={W} size={26} /></div></div>}
      {f >= tYol - 3 && (
        <svg width="1080" height="1920" style={abs(0, 0)}>
          <path d="M235 900 C 235 1000, 430 980, 470 1040" fill="none" stroke={GOLD} strokeWidth="5" strokeDasharray="12 10" {...dash(lp, 400)} />
          <path d="M745 860 C 745 1000, 560 980, 520 1040" fill="none" stroke={GOLD} strokeWidth="5" strokeDasharray="12 10" {...dash(lp, 400)} />
        </svg>
      )}
      {f >= tYol && (
        <div style={{ ...abs(440, 1000), ...blurIn(f, tYol) }}>
          <div style={{ transform: "rotate(90deg)", transformOrigin: "60px 60px" }}><Island w={90} fill={f >= tTay ? GOLD : "#151517"} stroke={GOLD} /></div>
        </div>
      )}
      {f >= tTay && <div style={{ ...abs(X0, 1130), width: WD, textAlign: "center", ...pop(f, tTay, { from: 1.4 }) }}><Tag text="TAYVAN" color={GOLD} size={46} /></div>}
      <Flash f={f} at={[tTay]} color={GOLD} />
    </Cam>
  );
};

export const Close: React.FC = () => null;
