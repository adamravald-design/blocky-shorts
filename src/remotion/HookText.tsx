// Big hook title over the first ~2 s (for viewers scrolling with the sound off): 1-2 lines, upper third,
// white with a thick black outline, one optional highlighted word in yellow. Pops in on frame 0 (no fade from blank).
import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { useCaptionFont } from "./Captions";

export type Hook = { text: string; until: number; highlight?: string; y?: number };   // y: top of the title as a share of the height (default: upper third)

export const HookText: React.FC<{ hook?: Hook }> = ({ hook }) => {
  const frame = useCurrentFrame();
  const { height, width } = useVideoConfig();
  const ready = useCaptionFont();
  if (!hook || !ready || frame >= hook.until) return null;
  const k = width / 720, a = Math.min(1, (width / height) / 0.75), y0 = (height * (1 - a)) / 2, out = Math.min(1, Math.max(0, (hook.until - frame) / 4));
  const pop = frame < 5 ? 0.86 + 0.14 * Math.sin((frame / 5) * Math.PI * 0.5) + 0.05 * Math.sin((frame / 5) * Math.PI) : 1;
  const hl = (hook.highlight ?? "").toUpperCase();
  const words = hook.text.toUpperCase().split(/\s+/);
  return (
    <div style={{ position: "absolute", left: 0, top: hook.y !== undefined ? height * hook.y : y0 + 120 * (height * a / 960), width, display: "flex", justifyContent: "center", opacity: out }}>
      <div style={{ maxWidth: width * 0.86, textAlign: "center", fontFamily: "CaptionFont", fontWeight: 700, fontSize: 58 * k, lineHeight: 1.12,
        color: "#FCFCFC", WebkitTextStroke: `${10 * k}px #000`, paintOrder: "stroke fill", textShadow: `0 ${4 * k}px 0 #000`,
        transform: `scale(${pop}) rotate(-2deg)` }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: hl && w.replace(/[^\p{L}\p{N}]/gu, "") === hl.replace(/[^\p{L}\p{N}]/gu, "") ? "#FFD83A" : undefined }}>{w}{i < words.length - 1 ? " " : ""}</span>
        ))}
      </div>
    </div>
  );
};
