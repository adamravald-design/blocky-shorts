// On-screen callouts (reference 3, xKDHbRca_gk: "every key noun and number gets an on-screen asset the moment it is said"):
// oversized numbers, label cards, slammed stamps and check / cross badges that pop in on their word with a rubber-band
// scale, hold, and pop out. 2D over the 3D render, under the captions. Sized by frame width, placed in fractions of the frame.
//   { f, until, kind: "number" | "label" | "stamp" | "check" | "cross", text, sub?, color?, x?, y?, rot? }
import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";

export type Callout = { f: number; until: number; kind: "number" | "label" | "stamp" | "check" | "cross"; text: string; sub?: string;
                        color?: string; x?: number; y?: number; rot?: number };

const FONT = "CaptionFont";
const rubber = (t: number) => {            // 0 -> overshoot 1.18 -> settle 1, over ~7 frames
  if (t <= 0) return 0;
  if (t >= 7) return 1;
  const u = t / 7;
  return 1 + 0.18 * Math.sin(u * Math.PI) * (1 - u) * 2.2 - (1 - u) * (1 - u) * (1 - u);
};

const One: React.FC<{ c: Callout; frame: number; k: number; width: number; height: number }> = ({ c, frame, k, width, height }) => {
  const t = frame - c.f, left = c.until - frame;
  if (t < 0 || left <= 0) return null;
  const slam = c.kind === "stamp";
  let s = slam ? (t < 4 ? 2.2 - 1.2 * (t / 4) : 1) : rubber(t);
  if (left < 5) s *= left / 5;                                          // pop out
  const shake = slam && t >= 4 && t < 9 ? (t % 2 ? 1 : -1) * 4 * k * (9 - t) / 5 : 0;
  const color = c.color ?? (c.kind === "stamp" || c.kind === "cross" ? "#E8302A" : c.kind === "check" ? "#2EC45A" : "#FFD23A");
  const rot = c.rot ?? (c.kind === "stamp" ? -9 : c.kind === "label" ? -3 : 0);
  const x = (c.x ?? 0.5) * width, y = (c.y ?? 0.3) * height;
  const outline = (w: number) => ({ WebkitTextStroke: `${w * k}px #000`, paintOrder: "stroke fill" as const, textShadow: `0 ${5 * k}px 0 #000` });
  let body: React.ReactNode;
  if (c.kind === "number") {
    body = (
      <div style={{ textAlign: "center" }}>
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 118 * k, lineHeight: 1, color, letterSpacing: -2 * k, ...outline(14) }}>{c.text}</div>
        {c.sub ? <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40 * k, lineHeight: 1.1, color: "#FCFCFC", marginTop: 6 * k, ...outline(9) }}>{c.sub}</div> : null}
      </div>
    );
  } else if (c.kind === "label") {
    body = (
      <div style={{ background: "#FCFCFC", border: `${5 * k}px solid #111`, borderRadius: 18 * k, padding: `${10 * k}px ${22 * k}px`,
                    boxShadow: `0 ${7 * k}px 0 #111`, display: "flex", alignItems: "center", gap: 14 * k }}>
        <div style={{ width: 22 * k, height: 22 * k, borderRadius: 11 * k, background: color, border: `${4 * k}px solid #111`, flex: "none" }} />
        <div>
          <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 50 * k, lineHeight: 1.05, color: "#111", whiteSpace: "nowrap" }}>{c.text}</div>
          {c.sub ? <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 30 * k, lineHeight: 1.1, color: "#555", whiteSpace: "nowrap" }}>{c.sub}</div> : null}
        </div>
      </div>
    );
  } else if (c.kind === "stamp") {
    body = (
      <div style={{ border: `${9 * k}px solid ${color}`, borderRadius: 14 * k, padding: `${6 * k}px ${24 * k}px`, background: "rgba(255,255,255,0.12)",
                    fontFamily: FONT, fontWeight: 800, fontSize: 78 * k, lineHeight: 1.05, color, letterSpacing: 3 * k, textTransform: "uppercase",
                    textShadow: `0 ${4 * k}px 0 rgba(0,0,0,0.55)`, whiteSpace: "nowrap" }}>{c.text}</div>
    );
  } else {
    const mark = c.kind === "check" ? "✓" : "✕";
    body = (
      <div style={{ display: "flex", alignItems: "center", gap: 16 * k }}>
        <div style={{ width: 96 * k, height: 96 * k, borderRadius: 48 * k, background: color, border: `${6 * k}px solid #111`, boxShadow: `0 ${6 * k}px 0 #111`,
                      display: "flex", alignItems: "center", justifyContent: "center", fontSize: 66 * k, fontWeight: 900, color: "#fff", fontFamily: "sans-serif", flex: "none" }}>{mark}</div>
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 52 * k, lineHeight: 1.05, color: "#FCFCFC", whiteSpace: "nowrap", ...outline(10) }}>{c.text}</div>
      </div>
    );
  }
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) translateX(${shake}px) rotate(${rot}deg) scale(${Math.max(0, s)})` }}>
      {body}
    </div>
  );
};

export const Callouts: React.FC<{ callouts?: Callout[] }> = ({ callouts }) => {
  const frame = useCurrentFrame(), { width, height } = useVideoConfig();
  if (!callouts?.length) return null;
  const k = width / 720;
  return <>{callouts.map((c, i) => <One key={i} c={c} frame={frame} k={k} width={width} height={height} />)}</>;
};
