// Hayalet arıza: sanayide olmayan arızaya ödenen para. Sinematik FV, koyu zemin, kırmızı/altın.
// HERO (avatar konuşuyor) aralıklarında sahne BOŞ: "ne" sahnesi ve close.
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
const tl = (n: number) => Math.round(n).toLocaleString("tr-TR");

// ---------------------------------------------------------------- çizimler
export const Car: React.FC<{ w?: number; hood?: number; color?: string }> = ({ w = 560, hood = 0, color = W }) => (
  <svg width={w} height={w * 0.5} viewBox="0 0 400 200" style={{ overflow: "visible" }}>
    <path d="M20 140 L30 105 C40 95 70 92 95 90 L135 55 C145 48 160 45 175 45 L255 45 C275 45 290 52 300 62 L330 90 C360 92 380 100 385 115 L385 140 Z" fill="#0d0d0f" stroke={color} strokeWidth="5" strokeLinejoin="round" />
    <path d="M145 88 L170 60 L230 60 L230 88 Z M245 88 L245 60 L285 60 L310 88 Z" fill="none" stroke={DIM} strokeWidth="3" />
    {/* motor kaputu (ön, sağ): açılır */}
    <path d="M330 90 L385 112" stroke={hood > 0 ? RED : color} strokeWidth="5" transform={`rotate(${-38 * hood} 330 90)`} />
    {[95, 310].map((cx) => <g key={cx}><circle cx={cx} cy="145" r="30" fill="#0a0a0b" stroke={color} strokeWidth="5" /><circle cx={cx} cy="145" r="10" fill={DIM} /></g>)}
  </svg>
);

export const Ghost: React.FC<{ size?: number; f?: number; color?: string; o?: number }> = ({ size = 220, f = 0, color = W, o = 1 }) => {
  const wob = Math.sin(f / 8) * 6;
  return (
    <svg width={size} height={size * 1.2} viewBox="0 0 100 120" style={{ overflow: "visible", opacity: o, transform: `translateY(${wob}px)` }}>
      <path d={`M10 60 C10 20 90 20 90 60 L90 108 L78 ${98 + wob / 3} L66 108 L54 ${98 - wob / 3} L42 108 L30 ${98 + wob / 3} L18 108 L10 100 Z`} fill="rgba(237,237,237,.08)" stroke={color} strokeWidth="3.5" strokeLinejoin="round" />
      <circle cx="36" cy="58" r="6" fill={color} /><circle cx="64" cy="58" r="6" fill={color} />
      <ellipse cx="50" cy="78" rx="7" ry="9" fill="none" stroke={color} strokeWidth="3" />
    </svg>
  );
};

const Invoice: React.FC<{ title: string; amount: string; color?: string; w?: number; note?: string; strike?: number }> = ({ title, amount, color = RED, w = 360, note, strike = 0 }) => (
  <div style={{ position: "relative", width: w, background: "#EFEEE9", borderRadius: 6, padding: "20px 22px", boxShadow: `0 0 50px ${color}44` }}>
    <div style={{ fontFamily: MONO, fontSize: 22, color: "#222", textAlign: "center", fontWeight: 700 }}>{title}</div>
    <div style={{ borderTop: "2px dashed #999", margin: "12px 0" }} />
    {["İŞÇİLİK", "PARÇA", "KDV"].map((l) => <div key={l} style={{ display: "flex", justifyContent: "space-between", fontFamily: MONO, fontSize: 20, color: "#555", lineHeight: "32px" }}><span>{l}</span><span>···</span></div>)}
    <div style={{ borderTop: "2px dashed #999", margin: "12px 0" }} />
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
      <span style={{ fontFamily: MONO, fontSize: 22, color: "#111", fontWeight: 700 }}>TOPLAM</span>
      <span style={{ fontFamily: SANS, fontSize: Math.round(w * (amount.length > 8 ? 0.11 : 0.14)), color, fontWeight: 900, fontVariantNumeric: "tabular-nums" }}>{amount}</span>
    </div>
    {note && <div style={{ fontFamily: MONO, fontSize: 18, color: "#666", marginTop: 8, textAlign: "center" }}>{note}</div>}
    {strike > 0 && <svg width={w} height="100%" style={{ position: "absolute", left: 0, top: 0, height: "100%", overflow: "visible" }}><line x1="10" y1="90%" x2={w - 10} y2="10%" stroke={RED} strokeWidth="10" {...(dash(strike, 600) as any)} /></svg>}
  </div>
);

const Dashcam: React.FC<{ w?: number; f: number; children?: React.ReactNode }> = ({ w = 640, f, children }) => (
  <div style={{ position: "relative", width: w, height: w * 0.62, border: `3px solid ${W}`, borderRadius: 14, background: "#060607", overflow: "hidden" }}>
    <div style={{ position: "absolute", left: 20, top: 16, display: "flex", alignItems: "center", gap: 10, fontFamily: MONO, fontSize: 24, color: W }}>
      <div style={{ width: 18, height: 18, borderRadius: "50%", background: Math.floor(f / 20) % 2 ? RED : "#5a1d1f" }} />REC
    </div>
    <div style={{ position: "absolute", right: 20, top: 16, fontFamily: MONO, fontSize: 22, color: DIM }}>ARAÇ KAMERASI</div>
    {[0, 1, 2].map((i) => <div key={i} style={{ position: "absolute", left: 0, right: 0, top: `${30 + i * 20}%`, height: 1, background: "#1a1a1d" }} />)}
    {children}
  </div>
);

const Wave: React.FC<{ f: number; w?: number; color?: string }> = ({ f, w = 520, color = RED }) => (
  <svg width={w} height="120" viewBox={`0 0 ${w} 120`}>
    {Array.from({ length: 40 }, (_, i) => { const h = 10 + 90 * Math.abs(Math.sin(i * 0.7 + f / 5) * Math.cos(i * 0.31 + f / 9)); return <rect key={i} x={i * (w / 40)} y={60 - h / 2} width={w / 40 - 4} height={h} rx="3" fill={color} />; })}
  </svg>
);

const Step: React.FC<{ n: string; title: string; on: number; done?: boolean; children?: React.ReactNode }> = ({ n, title, on, done, children }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 22, opacity: 0.35 + 0.65 * on, transform: `translateX(${(1 - on) * 30}px)` }}>
    <div style={{ width: 92, height: 92, borderRadius: 18, border: `4px solid ${done ? GREEN : GOLD}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SANS, fontWeight: 900, fontSize: 56, color: done ? GREEN : GOLD, background: "#0d0d0f" }}>{done ? "✓" : n}</div>
    <div>
      <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 48, color: W, letterSpacing: "-0.01em" }}>{title}</div>
      {children}
    </div>
  </div>
);

// ---------------------------------------------------------------- HOOK: araba → 5 haneli fatura → hayalet
export const Hook: React.FC = () => {
  const { f, cue } = useScene();
  const tFat = cue("fatura"), tOlm = cue("olmayan"), tAr = cue("arızayı"), tOl = cue("olabilirsin.");
  return (
    <Cam f={f} from={0} hits={[tOlm, tOl]}>
      <div style={{ ...abs(X0, 520), width: WD, textAlign: "center" }}><Tag text="SANAYİ FATURASI" color={RED} size={50} /></div>
      <div style={{ ...abs(150, 660), transform: `scale(${0.94 + 0.06 * prog(f, 0, 24)})`, transformOrigin: "280px 140px" }}><Car w={560} hood={prog(f, tOlm, 14)} /></div>
      {f >= tFat - 3 && (
        <div style={{ ...abs(520, 860), transform: `rotate(${4 - 4 * prog(f, tFat - 3, 14)}deg)`, ...pop(f, tFat - 3, { from: 0.5 }) }}>
          <Invoice title="SERVİS FATURASI" amount={f < tOlm ? "?? ???₺" : "??.???₺"} w={330} />
        </div>
      )}
      {f >= tOlm && (
        <div style={{ ...abs(560, 520 - 40 * prog(f, tOlm, 20)), opacity: prog(f, tOlm, 10) }}><Ghost size={190} f={f} /></div>
      )}
      {f >= tAr && <div style={{ ...abs(120, 1010), ...pop(f, tAr, { from: 1.4 }) }}><Tag text="ARIZA YOK" color={RED} size={46} /></div>}
      <Flash f={f} at={[tOlm]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- FARK: 270.000 ₺ ↔ 1.500 ₺
export const Fark: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t270 = cue("270"), tIst = cue("istendi."), tBas = cue("Başka"), t1500 = cue("1500"), tYap = cue("yaptı.");
  return (
    <Cam f={f} from={s0} hits={[tIst, t1500]}>
      <div style={{ ...abs(110, 600), transform: `rotate(-3deg)`, ...blurIn(f, s0) }}>
        <Invoice title="1. SERVİS" amount={`${tl(cnt(f, t270 - 3, sec(fps, 0.8), 0, 270000))}₺`} w={360} strike={f >= tYap ? prog(f, tYap, 10) : 0} />
      </div>
      {f >= tBas - 3 && (
        <div style={{ ...abs(520, 700), transform: "rotate(3deg)", ...pop(f, tBas - 3, { from: 0.6 }) }}>
          <Invoice title="2. USTA" amount={f >= t1500 - 2 ? "1.500₺" : "…"} color={GREEN} w={340} />
        </div>
      )}
      {f >= tYap && <div style={{ ...abs(X0, 1060), width: WD, textAlign: "center", ...pop(f, tYap, { from: 1.5 }) }}><Tag text="180 KAT FARK" color={RED} size={56} /></div>}
      <Flash f={f} at={[tIst]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- AD: HAYALET ARIZA
export const Ad: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tHay = cue("hayalet");
  return (
    <Cam f={f} from={s0} hits={[tHay]}>
      <div style={{ ...abs(370, 600), ...blurIn(f, s0) }}><Ghost size={300} f={f} color={f >= tHay ? RED : W} /></div>
      {f >= tHay && <div style={{ ...abs(X0, 1000), width: WD }}><Glitch f={f} at={tHay} text="HAYALET ARIZA" size={104} color={RED} /></div>}
      <Flash f={f} at={[tHay]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- KONYA: kaput açılacak 60.000 ₺ → ekspertiz: boru 2.500 ₺
export const Konya: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tAc = cue("açılacak"), t60 = cue("60"), tEks = cue("Ekspertizde"), t25 = cue("2500"), tBoru = cue("boru");
  return (
    <Cam f={f} from={s0} hits={[t60, tBoru]}>
      <div style={{ ...abs(X0, 560), width: WD, ...blurIn(f, s0) }}><Label text="KONYA · TEMMUZ 2026" color={DIM} size={28} /></div>
      {f < tEks && (
        <div style={{ opacity: win(f, s0, tEks - 4) }}>
          <div style={{ ...abs(160, 640) }}><Car w={560} hood={prog(f, tAc, 16)} color={f >= tAc ? RED : W} /></div>
          {f >= tAc && <div style={{ ...abs(520, 600), ...pop(f, tAc, { from: 1.3 }) }}><Tag text="KAPAK AÇILACAK" color={RED} size={34} /></div>}
          {f >= t60 - 3 && <div style={{ ...abs(X0, 960), width: WD, ...pop(f, t60 - 3, { from: 0.6 }) }}><Num v={`${tl(cnt(f, t60 - 3, sec(fps, 0.7), 0, 60000))} ₺`} size={130} color={RED} /></div>}
        </div>
      )}
      {f >= tEks - 4 && (
        <div style={blurIn(f, tEks - 4)}>
          <div style={{ ...abs(130, 640), width: 360, border: `3px solid ${W}`, borderRadius: 14, background: "#0d0d0f", padding: "18px 20px" }}>
            <div style={{ fontFamily: MONO, fontSize: 24, color: GOLD }}>EKSPERTİZ RAPORU</div>
            <div style={{ height: 2, background: "#2a2a2e", margin: "12px 0" }} />
            <div style={{ fontFamily: MONO, fontSize: 22, color: DIM, lineHeight: "36px" }}>MOTOR ······ SAĞLAM<br />SİBOPLAR ··· SAĞLAM</div>
            {f >= tBoru - 6 && <div style={{ fontFamily: MONO, fontSize: 24, color: RED, lineHeight: "40px", fontWeight: 700 }}>BENZİN BORUSU · ÇATLAK</div>}
          </div>
          <div style={{ ...abs(540, 700), width: 320, textAlign: "center" }}>
            <div style={{ position: "relative", display: "inline-block" }}>
              <Num v="60.000 ₺" size={66} color={DIM} />
              <svg width="320" height="70" style={abs(0, 0)}><line x1="0" y1="40" x2="300" y2="30" stroke={RED} strokeWidth="8" {...(dash(prog(f, t25 - 3, 8), 320) as any)} /></svg>
            </div>
            {f >= t25 - 3 && <div style={{ marginTop: 26, ...pop(f, t25 - 3, { from: 1.4 }) }}><Num v="2.500 ₺" size={110} color={GREEN} /></div>}
          </div>
          {f >= tBoru && (
            <svg width="420" height="80" style={abs(170, 1030)} viewBox="0 0 420 80">
              <path d="M10 40 C 120 0, 220 80, 410 40" fill="none" stroke={W} strokeWidth="16" strokeLinecap="round" />
              <path d="M200 26 L212 42 L204 50 L218 64" fill="none" stroke={RED} strokeWidth="5" {...dash(prog(f, tBoru, 10), 80)} />
            </svg>
          )}
        </div>
      )}
      <Flash f={f} at={[t60]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- ŞİŞLİ: 12.000 ₺, araç kamerası kaydetti, 3 gözaltı
export const Sisli: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t12 = cue("12"), tKam = cue("kamerası,"), tUyd = cue("uydurduğu"), t3 = cue("3"), tGoz = cue("gözaltına");
  return (
    <Cam f={f} from={s0} hits={[tUyd, t3]}>
      <div style={{ ...abs(X0, 560), width: WD, ...blurIn(f, s0) }}><Label text="İSTANBUL ŞİŞLİ · KASIM 2026" color={DIM} size={28} /></div>
      {f < tKam - 2 && (
        <div style={{ opacity: win(f, s0, tKam - 6) }}>
          <div style={{ ...abs(150, 650) }}>
            <svg width="300" height="300" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="#0d0d0f" stroke={W} strokeWidth="5" /><circle cx="50" cy="50" r="22" fill="none" stroke={DIM} strokeWidth="4" />{[0, 60, 120, 180, 240, 300].map((a) => <line key={a} x1={50 + 22 * Math.cos(a * Math.PI / 180)} y1={50 + 22 * Math.sin(a * Math.PI / 180)} x2={50 + 40 * Math.cos(a * Math.PI / 180)} y2={50 + 40 * Math.sin(a * Math.PI / 180)} stroke={DIM} strokeWidth="3" />)}</svg>
            <div style={{ marginTop: 8 }}><Label text="LASTİK + ROT BALANS" color={W} size={24} /></div>
          </div>
          {f >= t12 - 3 && <div style={{ ...abs(470, 760), width: 400, ...pop(f, t12 - 3, { from: 0.6 }) }}><Num v={`${tl(cnt(f, t12 - 3, sec(fps, 0.6), 0, 12000))} ₺`} size={110} color={RED} /></div>}
        </div>
      )}
      {f >= tKam - 4 && (
        <div style={{ ...abs(170, 640), ...blurIn(f, tKam - 4) }}>
          <Dashcam w={640} f={f}>
            {f >= tUyd - 2 && <div style={{ position: "absolute", left: 60, top: 140 }}><Wave f={f} /></div>}
            {f >= tUyd && <div style={{ position: "absolute", left: 0, right: 0, bottom: 26, textAlign: "center", fontFamily: MONO, fontSize: 26, color: W }}>SES KAYDI · ÇALIŞANLAR</div>}
          </Dashcam>
        </div>
      )}
      {f >= tGoz - 4 && <div style={{ ...abs(X0, 1080), width: WD, textAlign: "center", ...pop(f, tGoz - 4, { from: 1.5 }) }}><Tag text="3 ÇALIŞAN GÖZALTINDA" color={RED} size={46} /></div>}
      <Flash f={f} at={[tUyd]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- NE: avatar kartı konuşuyor, sahne boş
export const Ne: React.FC = () => null;

// ---------------------------------------------------------------- ADIM: 3 adım listesi, sırayla yanar
export const Adim: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t1 = cue("1."), tVer = cue("verme."), tEks = cue("ekspertize"), t2 = cue("2."), tYaz = cue("yazılı"), t3 = cue("3."), t186 = cue("186"), tED = cue("e-Devlet'ten"), tUc = cue("ücretsiz");
  const on1 = prog(f, t1 - 4, 10), on2 = prog(f, t2 - 4, 10), on3 = prog(f, t3 - 4, 10);
  return (
    <Cam f={f} from={s0} hits={[tVer, tYaz, tUc]}>
      <div style={{ ...abs(110, 600), display: "flex", flexDirection: "column", gap: 54, ...blurIn(f, s0) }}>
        <Step n="1" title="İKİNCİ GÖZ" on={on1} done={f >= t2}>{f >= tEks - 3 && f < t2 && <div style={{ opacity: prog(f, tEks - 3, 8) }}><Label text="EKSPERTİZ · BAŞKA USTA" color={GOLD} size={26} /></div>}</Step>
        <Step n="2" title="YAZILI İŞ EMRİ" on={on2} done={f >= t3}>{f >= tYaz - 3 && f < t3 && <div style={{ opacity: prog(f, tYaz - 3, 8) }}><Label text="ARIZA + İŞLEM + TESLİM FİŞİ" color={GOLD} size={26} /></div>}</Step>
        <Step n="3" title="HAKEM HEYETİ" on={on3}>
          {f >= t186 - 3 && <div style={{ display: "flex", gap: 12, marginTop: 8, opacity: prog(f, t186 - 3, 8) }}>
            <Tag text="186.000 ₺ ALTI" color={GOLD} size={28} />
            {f >= tED && <Tag text="E-DEVLET" color={W} size={28} />}
          </div>}
        </Step>
      </div>
      {f >= tVer && f < t2 - 4 && <div style={{ ...abs(600, 590), ...pop(f, tVer, { from: 1.4 }) }}><Tag text="ONAY VERME" color={RED} size={38} /></div>}
      {f >= tUc && <div style={{ ...abs(X0, 1100), width: WD, textAlign: "center", ...pop(f, tUc, { from: 1.5 }) }}><Tag text="ÜCRETSİZ" color={GREEN} size={60} /></div>}
      <Flash f={f} at={[tUc]} color={GREEN} />
    </Cam>
  );
};

// ---------------------------------------------------------------- KAYSERİ: 95.074 ₺ → 162.052 ₺, fark 66.978 ₺ iade
export const Kayseri: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tYuk = cue("yükselttiği"), t67 = cue("67"), tFar = cue("farkını,"), tAl = cue("aldı.");
  const back = prog(f, tAl - 4, sec(fps, 0.7), ease.out);
  return (
    <Cam f={f} from={s0} hits={[tFar, tAl]}>
      <div style={{ ...abs(X0, 560), width: WD, ...blurIn(f, s0) }}><Label text="KAYSERİ · TÜKETİCİ HAKEM HEYETİ KARARI" color={DIM} size={26} /></div>
      <div style={{ ...abs(110, 650), ...blurIn(f, s0 + 4) }}><Invoice title="1. İŞ EMRİ" amount="95.074₺" color="#111" w={330} /></div>
      {f >= tYuk - 3 && <div style={{ ...abs(530, 650), ...pop(f, tYuk - 3, { from: 0.6 }) }}><Invoice title="2. İŞ EMRİ" amount="162.052₺" color={RED} w={340} /></div>}
      {f >= t67 - 3 && (
        <div style={{ ...abs(280, 1000), width: 420, textAlign: "center", ...pop(f, t67 - 3, { from: 0.6 }) }}>
          <Tag text={`FARK ${tl(cnt(f, t67 - 3, sec(fps, 0.7), 0, 66978))} ₺`} color={f >= tAl ? GREEN : RED} size={40} />
        </div>
      )}
      {f >= tAl && <div style={{ ...abs(X0, 1110), width: WD, textAlign: "center", ...pop(f, tAl, { from: 1.5 }) }}><Tag text="İADE ✓" color={GREEN} size={56} /></div>}
      <Flash f={f} at={[tAl]} color={GREEN} />
    </Cam>
  );
};

// ---------------------------------------------------------------- OYUN: kombi, klima, beyaz eşya → ikinci göz
const Appliance: React.FC<{ kind: "kombi" | "klima" | "esya"; w?: number }> = ({ kind, w = 200 }) => (
  <svg width={w} height={w} viewBox="0 0 100 100" style={{ overflow: "visible" }}>
    {kind === "kombi" && <g><rect x="22" y="8" width="56" height="78" rx="6" fill="#0d0d0f" stroke={W} strokeWidth="3.5" /><circle cx="50" cy="62" r="9" fill="none" stroke={DIM} strokeWidth="3" /><rect x="34" y="22" width="32" height="12" rx="2" fill="none" stroke={GOLD} strokeWidth="3" /><path d="M40 86 V96 M60 86 V96" stroke={W} strokeWidth="3" /></g>}
    {kind === "klima" && <g><rect x="6" y="30" width="88" height="34" rx="8" fill="#0d0d0f" stroke={W} strokeWidth="3.5" /><path d="M16 54 H84" stroke={DIM} strokeWidth="3" />{[0, 1, 2].map((i) => <path key={i} d={`M${30 + i * 20} 70 q 4 8 0 16`} fill="none" stroke="#4a90e2" strokeWidth="3" />)}</g>}
    {kind === "esya" && <g><rect x="18" y="6" width="64" height="88" rx="6" fill="#0d0d0f" stroke={W} strokeWidth="3.5" /><circle cx="50" cy="58" r="22" fill="none" stroke={W} strokeWidth="3.5" /><circle cx="50" cy="58" r="12" fill="none" stroke={DIM} strokeWidth="3" /><path d="M26 20 H58" stroke={DIM} strokeWidth="3" /></g>}
  </svg>
);

export const Oyun: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tKl = cue("klimada"), tEs = cue("eşyada"), tDur = cue("Dürüst"), tUcz = cue("ucuzdur.");
  const items = [{ k: "kombi" as const, t: s0 + 4, x: 110 }, { k: "klima" as const, t: tKl - 3, x: 380 }, { k: "esya" as const, t: tEs - 3, x: 650 }];
  return (
    <Cam f={f} from={s0} hits={[tUcz]}>
      {items.map((it, i) => f >= it.t ? (
        <div key={i} style={{ ...abs(it.x, 640), ...pop(f, it.t, { from: 0.6 }) }}>
          <Appliance kind={it.k} w={210} />
          {f < tDur && <div style={{ ...abs(130, -40), opacity: 0.85 }}><Ghost size={80} f={f + i * 20} color={RED} /></div>}
        </div>
      ) : null)}
      {f >= tDur - 2 && (
        <div style={{ ...abs(350, 920), ...blurIn(f, tDur - 2) }}>
          <svg width="260" height="260" viewBox="0 0 100 100" style={{ overflow: "visible" }}>
            <circle cx="42" cy="42" r="28" fill="rgba(232,181,74,.08)" stroke={GOLD} strokeWidth="6" />
            <path d="M62 62 L88 88" stroke={GOLD} strokeWidth="10" strokeLinecap="round" />
          </svg>
        </div>
      )}
      {f >= tUcz && <div style={{ ...abs(560, 1000), ...pop(f, tUcz, { from: 1.5 }) }}><Tag text="İKİNCİ GÖZ" color={GOLD} size={46} /></div>}
      <Flash f={f} at={[tUcz]} color={GOLD} />
    </Cam>
  );
};

export const Close: React.FC = () => null;
