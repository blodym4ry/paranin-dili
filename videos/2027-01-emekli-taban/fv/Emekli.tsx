// Emekli taban maaş: Ocak zammı kök maaşa ekleniyor, taban maaşı kanun belirliyor. Sinematik FV, koyu zemin, altın vurgu.
// HERO (avatar kartı) aralıklarında sahne BOŞ: "asil" ve "nereye" başı (Kök maaşa'dan önce) ve close.
// İçerik alanı x 100–880, y 480–1180; sol alt (x<360, y>1190) PIP'e boş.
import React from "react";
import { blurIn, ease, pop, prog, useScene } from "../../../src/engine";
import { LEAD } from "../../../src/engine/Stage";
import { DIM, MONO, RED, SANS, W, abs, dash } from "../../mythos/scenes/Line";
import { Cam, Flash, Glitch, Label, WD, X0 } from "../../mythos3/scenes/Fx";
import { GOLD, GREEN, Num, Tag } from "../../asgari/scenes/Asgari";

const sec = (fps: number, s: number) => Math.round(s * fps);
const cnt = (f: number, start: number, dur: number, from: number, to: number) => (f < start ? from : f >= start + dur ? to : from + (to - from) * Math.min(1, prog(f, start, dur, ease.outHard) / 0.999));
const tl = (n: number) => Math.round(n).toLocaleString("tr-TR");
const GRAY = "#5a5a60";

// ---------------------------------------------------------------- çizimler
const Slip: React.FC<{ amount: string; w?: number; label?: string; stamp?: React.ReactNode }> = ({ amount, w = 560, label = "EMEKLİ AYLIĞI", stamp }) => (
  <div style={{ position: "relative", width: w, background: "#EFEEE9", borderRadius: 8, padding: "26px 30px", boxShadow: `0 0 60px rgba(232,181,74,.25)` }}>
    <div style={{ display: "flex", justifyContent: "space-between", fontFamily: MONO, fontSize: 22, color: "#333", fontWeight: 700 }}><span>SGK</span><span>OCAK 2027</span></div>
    <div style={{ borderTop: "2px dashed #999", margin: "14px 0" }} />
    <div style={{ fontFamily: MONO, fontSize: 24, color: "#555" }}>{label}</div>
    <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: Math.round(w * 0.2), color: "#111", letterSpacing: "-0.02em", fontVariantNumeric: "tabular-nums" }}>{amount}</div>
    <div style={{ borderTop: "2px dashed #999", margin: "14px 0 0" }} />
    {stamp && <div style={{ position: "absolute", right: -30, top: 40 }}>{stamp}</div>}
  </div>
);

const Person: React.FC<{ s?: number; c?: string }> = ({ s = 30, c = W }) => (
  <svg width={s} height={s * 1.3} viewBox="0 0 20 26"><circle cx="10" cy="6" r="5" fill={c} /><path d="M1 26 C1 15 19 15 19 26 Z" fill={c} /></svg>
);

const Bar: React.FC<{ kok: number; top?: number; max?: number; w?: number; h?: number; showFill?: number }> = ({ kok, top = 23552, max = 26000, w = 220, h = 520, showFill = 1 }) => {
  const hk = (h * kok) / max, ht = (h * top) / max;
  return (
    <div style={{ position: "relative", width: w, height: h }}>
      <div style={{ position: "absolute", left: 0, bottom: 0, width: w, height: hk, background: GRAY, borderRadius: "0 0 10px 10px" }} />
      <div style={{ position: "absolute", left: 0, bottom: hk, width: w, height: Math.max(0, ht - hk) * showFill, background: GOLD, opacity: 0.9, borderRadius: "10px 10px 0 0" }} />
      <div style={{ position: "absolute", left: -30, bottom: ht, width: w + 60, borderTop: `4px dashed ${W}` }} />
    </div>
  );
};

const Meclis: React.FC<{ w?: number; color?: string }> = ({ w = 300, color = W }) => (
  <svg width={w} height={w * 0.7} viewBox="0 0 200 140" style={{ overflow: "visible" }}>
    <path d="M10 50 L100 10 L190 50 Z" fill="#0d0d0f" stroke={color} strokeWidth="5" strokeLinejoin="round" />
    {[30, 62, 94, 126, 158].map((x) => <rect key={x} x={x} y="58" width="14" height="62" fill="#0d0d0f" stroke={color} strokeWidth="4" />)}
    <rect x="10" y="120" width="180" height="14" fill="#0d0d0f" stroke={color} strokeWidth="5" />
  </svg>
);

// ---------------------------------------------------------------- HOOK: bordro 23.552 TL → zam otomatik değil
export const Hook: React.FC = () => {
  const { f, cue } = useScene();
  const tTab = cue("taban"), tOcak = cue("Ocak"), tKen = cue("kendiliğinden");
  return (
    <Cam f={f} from={0} hits={[tKen]}>
      <div style={{ ...abs(X0, 520), width: WD, textAlign: "center" }}><Tag text="OCAK ZAMMI" color={GOLD} size={54} /></div>
      <div style={{ ...abs(260, 650), transform: `rotate(${-2 + 2 * prog(f, 0, 30)}deg) scale(${0.95 + 0.05 * prog(f, 0, 24)})` }}>
        <Slip amount="23.552 TL" label={f >= tTab ? "TABAN AYLIK" : "EMEKLİ AYLIĞI"} w={560}
          stamp={f >= tKen ? <div style={pop(f, tKen, { from: 1.8 })}><div style={{ transform: "rotate(12deg)", border: `6px solid ${RED}`, borderRadius: 10, padding: "8px 16px", fontFamily: SANS, fontWeight: 900, fontSize: 44, color: RED, background: "rgba(10,10,10,.85)" }}>ZAM ✕</div></div> : undefined} />
      </div>
      {f >= tOcak && f < tKen && <div style={{ ...abs(X0, 1060), width: WD, textAlign: "center", opacity: prog(f, tOcak, 8) }}><Label text="+ %9,49 ?" color={GOLD} size={46} /></div>}
      {f >= tKen && <div style={{ ...abs(X0, 1060), width: WD, textAlign: "center", ...pop(f, tKen + 6, { from: 1.3 }) }}><Tag text="OTOMATİK DEĞİL" color={RED} size={48} /></div>}
      <Flash f={f} at={[tKen]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- BEŞ MİLYON: kişi ızgarası, 23.552 TL
export const Bes: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t5 = cue("5"), t23 = cue("23.552");
  const n = 60, shown = Math.round(n * prog(f, t5 - 4, sec(fps, 1.2), ease.out));
  return (
    <Cam f={f} from={s0} hits={[t23]}>
      <div style={{ ...abs(150, 540), width: 700, display: "flex", flexWrap: "wrap", gap: 12, justifyContent: "center" }}>
        {Array.from({ length: n }, (_, i) => <div key={i} style={{ opacity: i < shown ? 1 : 0.08 }}><Person s={40} c={i < shown ? W : GRAY} /></div>)}
      </div>
      <div style={{ ...abs(X0, 900), width: WD }}><Num v={`${tl(cnt(f, t5 - 4, sec(fps, 1.2), 0, 5000000))}`} size={110} color={W} /></div>
      {f >= t23 - 3 && <div style={{ ...abs(X0, 1050), width: WD, textAlign: "center", ...pop(f, t23 - 3, { from: 1.3 }) }}><Tag text="HEPSİ 23.552 TL" color={GOLD} size={46} /></div>}
      <Flash f={f} at={[t23]} color={GOLD} />
    </Cam>
  );
};

// ---------------------------------------------------------------- ASIL: avatar kartı konuşuyor
export const Asil: React.FC = () => null;

// ---------------------------------------------------------------- KÖK: 9.130 kök + devlet farkı = 23.552
export const Kok: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t08 = cue("2008'den"), tKok = cue("kök"), t9 = cue("9.130"), tFark = cue("farkı"), tDev = cue("devlet");
  const kok = cnt(f, t9 - 4, sec(fps, 0.8), 0, 9130);
  return (
    <Cam f={f} from={s0} hits={[t9, tDev]}>
      <div style={{ ...abs(X0, 560), width: WD, ...blurIn(f, s0) }}><Label text={f >= t08 ? "SSK · 2008 SONRASI EMEKLİ" : "ÖRNEK EMEKLİ"} color={DIM} size={28} /></div>
      <div style={{ ...abs(170, 580) }}><Bar kok={kok} showFill={prog(f, tFark - 3, 14)} h={500} /></div>
      <div style={{ ...abs(150, 1092), width: 260, textAlign: "center" }}><Label text="23.552 TL" color={W} size={30} /></div>
      {f >= tKok - 3 && (
        <div style={{ ...abs(450, 840), ...blurIn(f, tKok - 3) }}>
          <Label text="KÖK MAAŞ" color={DIM} size={30} />
          <Num v={`${tl(kok)} TL`} size={86} color={W} />
        </div>
      )}
      {f >= tFark - 3 && (
        <div style={{ ...abs(450, 600), ...pop(f, tFark - 3, { from: 0.7 }) }}>
          <Label text={f >= tDev ? "DEVLET TAMAMLIYOR" : "FARK"} color={GOLD} size={30} />
          <Num v="14.422 TL" size={86} color={GOLD} />
        </div>
      )}
      <Flash f={f} at={[tDev]} color={GOLD} />
    </Cam>
  );
};

// ---------------------------------------------------------------- NEREYE: (HERO) → "Kök maaşa." ok
export const Nereye: React.FC = () => {
  const { f, cue } = useScene();
  const tKok = cue("Kök");
  if (f < tKok - 4) return null;
  return (
    <Cam f={f} from={tKok} hits={[tKok]}>
      <div style={{ ...abs(170, 580), ...blurIn(f, tKok - 4) }}><Bar kok={9130} h={500} /></div>
      <div style={{ ...abs(470, 900), ...pop(f, tKok, { from: 0.6 }) }}>
        <svg width="220" height="90" viewBox="0 0 220 90"><path d="M210 45 L30 45 M60 15 L30 45 L60 75" fill="none" stroke={GREEN} strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <div style={{ marginTop: 6 }}><Tag text="ZAM BURAYA" color={GREEN} size={40} /></div>
      </div>
      <Flash f={f} at={[tKok]} color={GREEN} />
    </Cam>
  );
};

// ---------------------------------------------------------------- ZAM: %9,49 → kök 9.130 → ~10.000, taban çizgisi uzakta
export const Zam: React.FC = () => {
  const { f, fps, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t949 = cue("9,49"), tKes = cue("kesinleşti."), t9 = cue("9.130"), t10 = cue("10"), tAlt = cue("23.552'nin");
  const kok = cnt(f, t10 - 4, sec(fps, 0.8), 9130, 9996);
  return (
    <Cam f={f} from={s0} hits={[t949, tAlt]}>
      {f < t9 - 4 && (
        <div style={{ opacity: 1 - prog(f, t9 - 8, 6), ...blurIn(f, s0) }}>
          <div style={{ ...abs(X0, 580), width: WD }}><Label text="TEMMUZ–KASIM 2026 ENFLASYONU" color={DIM} size={28} /></div>
          <div style={{ ...abs(X0, 660), width: WD }}><Num v={`%${cnt(f, t949 - 4, sec(fps, 0.8), 0, 9.49).toFixed(2).replace(".", ",")}`} size={170} color={GOLD} /></div>
          {f >= tKes && <div style={{ ...abs(X0, 900), width: WD, textAlign: "center", ...pop(f, tKes, { from: 1.3 }) }}><Tag text="KESİNLEŞTİ" color={GREEN} size={50} /></div>}
        </div>
      )}
      {f >= t9 - 4 && (
        <div style={blurIn(f, t9 - 4)}>
          <div style={{ ...abs(170, 580) }}><Bar kok={kok} showFill={0} h={500} /></div>
          <div style={{ ...abs(150, 1092), width: 260, textAlign: "center" }}><Label text="TABAN 23.552" color={W} size={28} /></div>
          <div style={{ ...abs(450, 840) }}>
            <Label text="KÖK + ZAM" color={DIM} size={30} />
            <Num v={`${tl(kok)} TL`} size={86} color={f >= t10 ? GREEN : W} />
          </div>
          {f >= tAlt - 3 && (
            <div style={{ ...abs(450, 600), ...pop(f, tAlt - 3, { from: 0.6 }) }}>
              <Label text="TABANA KALAN" color={RED} size={30} />
              <Num v="13.556 TL" size={86} color={RED} />
            </div>
          )}
        </div>
      )}
      <Flash f={f} at={[tAlt]} color={RED} />
    </Cam>
  );
};

// ---------------------------------------------------------------- KANUN: Meclis → para değişmiyor → Temmuz zaman çizgisi
export const Kanun: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const tCik = cue("çıkarmazsa,"), tDeg = cue("değişmiyor."), tTem = cue("Temmuz'da"), tAc = cue("açıklandı,"), tKan = cue("kanunla"), tAgu = cue("Ağustos'ta");
  const steps = [{ t: tAc, d: "TEMMUZ BAŞI", l: "ZAM AÇIKLANDI" }, { t: tKan, d: "31 TEMMUZ", l: "KANUN · TABAN 23.552" }, { t: tAgu, d: "7 AĞUSTOS", l: "FARKLAR YATTI" }];
  return (
    <Cam f={f} from={s0} hits={[tDeg, tAgu]}>
      {f < tTem - 2 && (
        <div style={{ opacity: 1 - prog(f, tTem - 6, 6), ...blurIn(f, s0) }}>
          <div style={{ ...abs(340, 580) }}><Meclis w={400} color={f >= tCik ? RED : W} /></div>
          {f >= tCik && <div style={{ ...abs(X0, 880), width: WD, textAlign: "center", ...pop(f, tCik, { from: 1.3 }) }}><Tag text="KANUN YOKSA" color={RED} size={44} /></div>}
          {f >= tDeg - 3 && <div style={{ ...abs(X0, 990), width: WD, ...pop(f, tDeg - 3, { from: 0.7 }) }}><Num v="23.552 → 23.552" size={84} color={W} /></div>}
        </div>
      )}
      {f >= tTem - 4 && (
        <div style={blurIn(f, tTem - 4)}>
          <div style={{ ...abs(X0, 560), width: WD }}><Label text="TEMMUZ 2026'DA NE OLDU?" color={DIM} size={30} /></div>
          <div style={{ ...abs(170, 660), width: 4, height: 440, background: "#2a2a2e" }} />
          {steps.map((s, i) => f >= s.t - 3 ? (
            <div key={i} style={{ ...abs(150, 660 + i * 170), display: "flex", alignItems: "center", gap: 30, ...pop(f, s.t - 3, { from: 0.6 }) }}>
              <div style={{ width: 44, height: 44, borderRadius: "50%", background: i === 2 ? GREEN : GOLD }} />
              <div><div style={{ fontFamily: MONO, fontSize: 26, color: DIM }}>{s.d}</div><div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 46, color: W }}>{s.l}</div></div>
            </div>
          ) : null)}
        </div>
      )}
      <Flash f={f} at={[tAgu]} color={GREEN} />
    </Cam>
  );
};

// ---------------------------------------------------------------- SON: 5 Ocak takvim + Meclis
export const Son: React.FC = () => {
  const { f, cue, scene } = useScene();
  const s0 = scene.from - LEAD;
  const t5 = cue("5"), tMec = cue("Meclis.");
  return (
    <Cam f={f} from={s0} hits={[t5, tMec]}>
      <div style={{ ...abs(130, 620), ...blurIn(f, s0) }}>
        <div style={{ width: 300, border: `4px solid ${W}`, borderRadius: 18, overflow: "hidden", background: "#0d0d0f", textAlign: "center" }}>
          <div style={{ background: RED, fontFamily: SANS, fontWeight: 900, fontSize: 40, color: W, padding: "10px 0" }}>OCAK</div>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 170, color: W, lineHeight: "220px" }}>5</div>
        </div>
        <div style={{ marginTop: 18, width: 300 }}><Label text="ZAM ORANI" color={GOLD} size={32} /></div>
      </div>
      {f >= tMec - 4 && (
        <div style={{ ...abs(520, 660), ...blurIn(f, tMec - 4) }}>
          <Meclis w={320} color={GOLD} />
          <div style={{ marginTop: 18, width: 320 }}><Label text="TABAN MAAŞ" color={GOLD} size={32} /></div>
        </div>
      )}
      <Flash f={f} at={[tMec]} color={GOLD} />
    </Cam>
  );
};

export const Close: React.FC = () => null;
