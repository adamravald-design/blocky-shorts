// Clothing is flat print on the boxes: canvas textures for the torso front, torso sides/back, sleeves and legs.
import * as THREE from "three";
import { finish } from "../looks/finish";
import { rng } from "../core/rng";
import { drawFace, EXPRESSIONS, faceKey, type FaceOpts } from "./faces";

export type TorsoPrint =
  | { kind: "plain"; color: string }
  | { kind: "varsity"; color: string; strip: string; trim?: string } // open jacket over a tee: strip = tee colour
  | { kind: "stripes"; color: string; color2: string; bands?: number }
  | { kind: "plaid"; color: string; color2: string }
  | { kind: "coat"; color: string; trim: string } // buttoned, belted coat with a collar and pockets: trim = buttons, belt, seams
  | { kind: "hoodie"; color: string; logo?: string; logoColor?: string; trim?: string; logoStyle?: "clean" | "brand"; accent?: string }; // trim = drawstrings

export type Outfit = {
  torso: TorsoPrint;
  sleeves?: { color: string; length?: number; cuff?: string; rib?: string }; // length 0..1 of the arm covered (default 1); cuff = varsity-style striped cuff colour; rib = knit cuff
  legs: { color: string; length?: number; shoes?: string; baggy?: boolean; cuff?: string; sole?: string }; // length < 1 = shorts (rest is skin); baggy = joggers
  scarf?: { color: string; stripe?: string }; // a thick knitted scarf round the neck with one end hanging down the front
  bag?: { color: string; strap?: string }; // satchel on a cross-body strap
  habit?: { color: string; cord?: string }; // a monk's robe
};

const cache = new Map<string, THREE.Texture>();
const tex = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  if (finish.premium) key = "P:" + key;                              // premium prints carry painted folds
  let t = cache.get(key);
  if (!t) {
    const c = document.createElement("canvas");
    c.width = w; c.height = h;
    draw(c.getContext("2d")!);
    t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    cache.set(key, t);
  }
  return t;
};

/** premium finish: folds painted into the cloth like an airbrushed shirt template. Light puffs between dark creases, creases that gather
 *  where the cloth really bunches (waist, elbow, knee, ankle), darker edges and a stitched outline. h1 = where the cloth ends (0..1) */
const folds = (g: CanvasRenderingContext2D, W: number, H: number, color: string, part: "front" | "side" | "arm" | "leg", h1 = 1) => {
  if (!finish.premium) return;
  const c = new THREE.Color(color), lum = Math.sqrt(0.3 * c.r + 0.6 * c.g + 0.1 * c.b), r = rng(part.length * 131 + 17), bot = H * h1, u = W / 128;
  const lit = (a: number) => `rgba(255,250,240,${(a * (lum < 0.3 ? 0.62 : lum > 0.75 ? 1.1 : 0.85)).toFixed(3)})`, dim = (a: number) => `rgba(12,8,22,${(a * (lum > 0.75 ? 0.62 : 1)).toFixed(3)})`;
  g.save(); g.beginPath(); g.rect(0, 0, W, bot); g.clip();
  const puff = (x: number, y: number, rx: number, ry: number, rot: number, style: string) => {
    g.save(); g.translate(x * W, y * bot); g.rotate(rot); g.scale(rx * W, ry * bot);
    const q = g.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, style); q.addColorStop(1, style.replace(/[\d.]+\)$/, "0)")); g.fillStyle = q; g.fillRect(-1, -1, 2, 2); g.restore();
  };
  // a fold: a tapered dark crease with a soft lit ridge above it
  const fold = (x0: number, y0: number, x1: number, y1: number, sag: number, w: number, a: number) => {
    const X0 = x0 * W, Y0 = y0 * bot, X1 = x1 * W, Y1 = y1 * bot, mx = (X0 + X1) / 2, my = (Y0 + Y1) / 2 + sag * bot, t = w * u;
    const leaf = (dy: number, k: number, blur: number, style: string) => { g.filter = `blur(${blur * u}px)`; g.fillStyle = style; g.beginPath(); g.moveTo(X0, Y0 + dy); g.quadraticCurveTo(mx, my + dy - t * k, X1, Y1 + dy); g.quadraticCurveTo(mx, my + dy + t * k, X0, Y0 + dy); g.fill(); };
    leaf(-t * 1.5, 1.5, 2.4, lit(a * 0.95)); leaf(t * 0.5, 1.2, 1.8, dim(a * 0.75)); leaf(0, 0.36, 0.5, dim(a * 1.25)); g.filter = "none";
  };
  for (const [side, x0, x1] of [[0, 0, 0.2], [1, 1, 0.8]] as const) { const e = g.createLinearGradient(x0 * W, 0, x1 * W, 0); e.addColorStop(0, dim(0.34)); e.addColorStop(1, dim(0)); g.fillStyle = e; g.fillRect(side ? 0.8 * W : 0, 0, 0.2 * W, bot); }
  const low = g.createLinearGradient(0, 0.7 * bot, 0, bot); low.addColorStop(0, dim(0)); low.addColorStop(1, dim(0.3)); g.fillStyle = low; g.fillRect(0, 0.7 * bot, W, 0.3 * bot);
  if (part === "front") {
    puff(0.24, 0.24, 0.24, 0.2, 0.2, lit(0.2)); puff(0.76, 0.24, 0.24, 0.2, -0.2, lit(0.2)); puff(0.5, 0.8, 0.34, 0.12, 0, lit(0.1));
    fold(0.0, 0.16, 0.27, 0.36, 0.03, 2.4, 0.34); fold(1.0, 0.14, 0.75, 0.37, 0.03, 2.4, 0.34);           // pull from under the arms
    fold(0.0, 0.34, 0.2, 0.46, 0.02, 1.8, 0.26); fold(1.0, 0.36, 0.82, 0.46, 0.02, 1.8, 0.26);
    fold(0.02, 0.7, 0.24, 0.62, 0.03, 2, 0.28); fold(0.98, 0.72, 0.77, 0.63, 0.03, 2, 0.28); fold(0.06, 0.88, 0.38, 0.93, 0.03, 2.2, 0.32); fold(0.94, 0.86, 0.6, 0.93, 0.03, 2.2, 0.32); // bunching at the waist
  } else if (part === "side") {
    puff(0.5, 0.28, 0.36, 0.24, 0, lit(0.18)); fold(0.1, 0.12, 0.5, 0.3, 0.04, 2.4, 0.3); fold(0.92, 0.14, 0.55, 0.34, 0.04, 2.4, 0.3);
    fold(0.08, 0.56, 0.6, 0.62, 0.04, 2.2, 0.26); fold(0.9, 0.72, 0.36, 0.78, 0.04, 2.2, 0.28); fold(0.1, 0.9, 0.7, 0.93, 0.03, 2.2, 0.3);
  } else {
    const j = part === "arm" ? 0.52 : 0.5;                            // elbow / knee
    puff(0.5, 0.2, 0.36, 0.16, 0, lit(0.24)); puff(0.46, j + 0.2, 0.32, 0.1, 0, lit(0.2)); puff(0.5, j, 0.3, 0.05, 0, lit(0.12));
    fold(0.0, 0.05, 0.55, 0.13, 0.03, 2.6, 0.3); fold(1.0, j - 0.12, 0.3, j - 0.04, 0.03, 3, 0.36); fold(0.0, j - 0.03, 0.66, j + 0.05, 0.03, 3.2, 0.4); fold(1.0, j + 0.05, 0.42, j + 0.12, 0.025, 2.6, 0.34);
    fold(0.02, 0.74, 0.6, 0.79, 0.025, 2.6, 0.32); if (part === "leg") { fold(0.98, 0.8, 0.3, 0.86, 0.03, 3, 0.36); fold(0.04, 0.88, 0.7, 0.9, 0.02, 2.4, 0.32); }
  }
  g.globalAlpha = 0.05; for (let k = 0; k < H * 1.6; k++) { g.fillStyle = r() < 0.5 ? "#fff" : "#000"; g.fillRect(r() * W, r() * bot, u * (0.6 + r()), u * 0.6); } g.globalAlpha = 1;   // weave
  g.strokeStyle = dim(0.5); g.lineWidth = 1.6 * u; g.strokeRect(0, 0, W, bot);                                                                          // seam outline, a stitch line inside it
  g.strokeStyle = lit(0.16); g.lineWidth = 0.8 * u; g.setLineDash([3 * u, 2 * u]); g.beginPath(); g.moveTo(0, bot - 5 * u); g.lineTo(W, bot - 5 * u); g.stroke(); g.setLineDash([]);
  g.restore();
};

/** the same folds on white cloth: multiplied by each crowd member's own shirt / trouser colour */
export const foldMap = (part: "front" | "arm" | "leg") =>
  tex("fm" + part, 256, part === "front" ? 256 : 512, (g) => {
    const W = g.canvas.width, H = g.canvas.height; g.fillStyle = "#f4f4f4"; g.fillRect(0, 0, W, H); folds(g, W, H, "#ffffff", part);
    if (part !== "front") return;
    g.strokeStyle = "rgba(12,8,22,0.4)"; g.lineWidth = 3; g.beginPath(); g.ellipse(W / 2, 0, W * 0.2, H * 0.1, 0, 0, Math.PI); g.stroke();     // a neckline
  });

/** a knitted band: vertical ribs, a shadow where it grips the cloth */
const ribs = (g: CanvasRenderingContext2D, W: number, y0: number, y1: number) => {
  if (!finish.premium) return;
  const n = 14; for (let k = 0; k < n; k++) { g.fillStyle = "rgba(0,0,0,0.3)"; g.fillRect((k * W) / n, y0, W / n * 0.4, y1 - y0); g.fillStyle = "rgba(255,255,255,0.14)"; g.fillRect(((k + 0.5) * W) / n, y0, W / n * 0.25, y1 - y0); }
  const q = g.createLinearGradient(0, y0 - (y1 - y0) * 0.4, 0, y0 + 3); q.addColorStop(0, "rgba(0,0,0,0)"); q.addColorStop(1, "rgba(0,0,0,0.42)"); g.fillStyle = q; g.fillRect(0, y0 - (y1 - y0) * 0.4, W, (y1 - y0) * 0.4 + 3);
};

const hem = (g: CanvasRenderingContext2D, S: number, trim: string, u0 = 0, u1 = 1) => {
  g.fillStyle = trim;
  g.fillRect(u0 * S, 0.935 * S, (u1 - u0) * S, 0.012 * S);
  g.fillRect(u0 * S, 0.968 * S, (u1 - u0) * S, 0.012 * S);
};

const body = (g: CanvasRenderingContext2D, S: number, p: TorsoPrint) => {
  g.fillStyle = p.color; g.fillRect(0, 0, S, S);
  if (p.kind === "stripes") {
    const n = p.bands ?? 7; g.fillStyle = p.color2;
    for (let i = 0; i < n; i++) g.fillRect(0, ((i * 2 + 1) / (n * 2)) * S, S, S / (n * 2));
  }
  if (p.kind === "plaid") {
    g.fillStyle = p.color2; g.globalAlpha = 0.55;
    for (let i = 0; i < 4; i++) { g.fillRect(((i * 2 + 1) / 8) * S, 0, S / 8, S); g.fillRect(0, ((i * 2 + 1) / 8) * S, S, S / 8); }
    g.globalAlpha = 1;
  }
};

/** a clean geometric lowercase wordmark drawn as strokes (no font file, so every render machine draws the same logo).
 *  Glyphs k l e r are hand-drawn; any other letter falls back to the browser's bold sans. h = x-height in px. */
const wordmark = (g: CanvasRenderingContext2D, text: string, cx: number, base: number, h: number, color: string) => {
  const w = h * 0.24, asc = h * 1.42, gap = h * 0.34;
  const adv: Record<string, number> = { k: h * 0.64, l: 0, e: h, r: h * 0.5 };
  const width = [...text].reduce((a, ch, i) => a + (adv[ch] ?? h * 0.7) + (i ? gap : 0), 0);
  g.save(); g.strokeStyle = color; g.fillStyle = color; g.lineWidth = w; g.lineCap = "round"; g.lineJoin = "round";
  let x = cx - width / 2;
  const line = (pts: [number, number][]) => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) g.lineTo(p[0], p[1]); g.stroke(); };
  for (const ch of text) {
    const a = adv[ch] ?? h * 0.7;
    if (ch === "k") { line([[x, base], [x, base - asc]]); line([[x + a, base - h + w * 0.2], [x + w * 0.2, base - h * 0.42]]); line([[x + h * 0.22, base - h * 0.58], [x + a, base]]); }
    else if (ch === "l") line([[x, base], [x, base - asc]]);
    else if (ch === "e") {
      const r = h / 2 - w / 2, cy = base - h / 2, c = x + h / 2;
      g.beginPath(); g.arc(c, cy, r, 0, 0.27 * Math.PI, true); g.stroke(); line([[c - r, cy], [c + r, cy]]);
    } else if (ch === "r") { line([[x, base], [x, base - h + w / 2]]); g.beginPath(); g.moveTo(x, base - h * 0.5); g.quadraticCurveTo(x + h * 0.04, base - h + w / 2, x + a, base - h + w / 2); g.stroke(); }
    else { g.font = `800 ${h * 1.45}px sans-serif`; g.textBaseline = "alphabetic"; g.textAlign = "left"; g.fillText(ch, x, base); }
    x += a + gap;
  }
  g.restore();
};

/** the KLERK brand mark (owner, 2026-12-21, from the channel banner): slanted uppercase brush letters in silver-white with dry-brush
 *  streaks, a purple outline crown tilted over the last letters and a purple brush swoosh underneath. Hand-drawn strokes, no font file.
 *  (cx, base) = centre and baseline, H = cap height in px. */
const brandmark = (g: CanvasRenderingContext2D, text: string, cx: number, base: number, H: number, color: string, accent: string) => {
  const S = g.canvas.width, lw = H * 0.2, gap = H * 0.13, slant = -0.24;
  type St = [number, number][];
  const glyph: Record<string, { adv: number; strokes: St[]; bowl?: boolean }> = {
    K: { adv: 0.66, strokes: [[[0, 0], [0, 1]], [[0.64, 0], [0.06, 0.58]], [[0.24, 0.42], [0.68, 1]]] },
    L: { adv: 0.5, strokes: [[[0, 0], [0, 1]], [[0, 1], [0.52, 0.97]]] },
    E: { adv: 0.54, strokes: [[[0, 0], [0, 1]], [[0, 0], [0.56, -0.02]], [[0, 0.49], [0.44, 0.48]], [[0, 1], [0.58, 0.98]]] },
    R: { adv: 0.6, strokes: [[[0, 0], [0, 1]], [[0.24, 0.52], [0.64, 1]]], bowl: true },
  };
  const word = text.toUpperCase(), width = [...word].reduce((a, ch, i) => a + (glyph[ch]?.adv ?? 0.6) * H + (i ? gap : 0), 0);
  const x0 = cx - width / 2;
  // letters on their own canvas, so the brush streaks cut only the letters
  const c = document.createElement("canvas"); c.width = S; c.height = S; const t = c.getContext("2d")!;
  t.setTransform(1, 0, slant, 1, -slant * base, 0);                                    // italic slant about the baseline
  const grad = t.createLinearGradient(0, base - H, 0, base); grad.addColorStop(0, "#ffffff"); grad.addColorStop(0.55, color); grad.addColorStop(1, "#a9a9b6");
  t.strokeStyle = grad; t.lineCap = "round"; t.lineJoin = "round";
  let x = x0, k = 0;
  for (const ch of word) {
    const gl = glyph[ch]; const X = (u: number) => x + u * H, Y = (v: number) => base - H + v * H;
    if (!gl) { t.fillStyle = grad; t.font = `900 ${H * 1.3}px sans-serif`; t.fillText(ch, x, base); x += 0.6 * H + gap; continue; }
    for (const st of gl.strokes) {
      t.lineWidth = lw * (1 + 0.12 * Math.sin(++k * 2.3));                            // brush pressure varies stroke to stroke
      t.beginPath(); t.moveTo(X(st[0][0]), Y(st[0][1])); for (const q of st.slice(1)) t.lineTo(X(q[0]), Y(q[1])); t.stroke();
    }
    if (gl.bowl) { t.lineWidth = lw; t.beginPath(); t.moveTo(X(0), Y(0)); t.lineTo(X(0.3), Y(0)); t.bezierCurveTo(X(0.72), Y(0), X(0.72), Y(0.52), X(0.3), Y(0.52)); t.lineTo(X(0), Y(0.52)); t.stroke(); }
    x += gl.adv * H + gap;
  }
  t.setTransform(1, 0, 0, 1, 0, 0); t.globalCompositeOperation = "destination-out";   // dry-brush streaks across the letters
  for (let i = 0; i < 4; i++) {
    const y = base - H * (0.16 + 0.2 * i) + Math.sin(i * 7.1) * H * 0.03;
    t.lineWidth = H * (0.012 + 0.01 * ((i * 5) % 3)); t.beginPath();
    t.moveTo(x0 - H * 0.4 + ((i * 37) % 5) * H * 0.3, y); t.lineTo(x0 + width * (0.35 + ((i * 3) % 4) * 0.14), y - H * 0.02); t.stroke();
  }
  // swoosh: a tapered purple brush stroke under the word, rising to the right, with a glow
  g.save(); g.shadowColor = accent; g.shadowBlur = H * 0.35;
  const sx0 = x0 - H * 0.42, sx1 = x0 + width + H * 0.5, sy = base + H * 0.3;
  const sg = g.createLinearGradient(sx0, 0, sx1, 0); sg.addColorStop(0, accent); sg.addColorStop(0.55, "#d4b0ff"); sg.addColorStop(1, "#7a3df0");
  g.fillStyle = sg; g.beginPath(); g.moveTo(sx0, sy + H * 0.02);
  g.quadraticCurveTo(cx, sy - H * 0.14, sx1, sy - H * 0.24);                           // top edge
  g.quadraticCurveTo(cx + width * 0.1, sy + H * 0.12, sx0 + H * 0.5, sy + H * 0.24);   // bottom edge back, thick in the middle
  g.closePath(); g.fill(); g.restore();
  // drop shadow, then the letters
  g.save(); g.globalAlpha = 0.55; g.filter = "brightness(0)"; g.drawImage(c, H * 0.05, H * 0.06); g.restore();
  g.drawImage(c, 0, 0);
  // crown: purple outline, three points with dots, tilted, over the last two letters
  const kx = x0 + width - H * 0.62, ky = base - H * 1.3, cw = H * 0.74, ch = H * 0.42;
  g.save(); g.translate(kx, ky); g.rotate(-0.12); g.strokeStyle = accent; g.fillStyle = accent; g.lineWidth = H * 0.065; g.lineJoin = "round";
  g.shadowColor = accent; g.shadowBlur = H * 0.2;
  g.beginPath(); g.moveTo(-cw / 2, ch / 2); g.lineTo(-cw / 2, -ch / 2); g.lineTo(-cw / 4, 0); g.lineTo(0, -ch / 2 - H * 0.04); g.lineTo(cw / 4, 0);
  g.lineTo(cw / 2, -ch / 2); g.lineTo(cw / 2, ch / 2); g.closePath(); g.stroke();
  for (const [u, v] of [[-cw / 2, -ch / 2], [0, -ch / 2 - H * 0.04], [cw / 2, -ch / 2]]) { g.beginPath(); g.arc(u, v - H * 0.07, H * 0.05, 0, Math.PI * 2); g.fill(); }
  g.restore();
};

/** torso front (2x2 studs). Varsity layout measured on the reference hero (report B 1.6). */
export const torsoFront = (p: TorsoPrint) =>
  tex("tf" + JSON.stringify(p), 512, 512, (g) => {
    const S = 512;
    body(g, S, p); folds(g, S, S, p.color, "front");
    if (p.kind === "varsity") {
      const trim = p.trim ?? "#f2efec";
      g.fillStyle = p.strip; g.fillRect(0.38 * S, 0, 0.205 * S, S);
      g.fillStyle = trim;
      for (const v of [0.09, 0.27, 0.45, 0.62, 0.79, 0.96]) { g.beginPath(); g.arc(0.36 * S, v * S, 0.015 * S, 0, Math.PI * 2); g.fill(); }
      for (const [u, lean] of [[0.17, 1], [0.87, -1]] as const) {
        g.save(); g.translate(u * S, 0.72 * S); g.rotate((lean * 6 * Math.PI) / 180); g.fillRect(-0.01 * S, -0.15 * S, 0.02 * S, 0.3 * S); g.restore();
      }
      hem(g, S, trim, 0, 0.33); hem(g, S, trim, 0.64, 1);
    }
    if (p.kind === "coat") {
      const dark = "rgba(0,0,0,0.28)", light = "rgba(255,255,255,0.16)";
      g.fillStyle = light; g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.2 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();        // collar, two lapels
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();
      g.strokeStyle = dark; g.lineWidth = 0.014 * S; g.beginPath(); g.moveTo(0.2 * S, 0); g.lineTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.stroke();
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.5 * S, S); g.stroke();                                                                   // front seam
      g.fillStyle = p.trim; for (const v of [0.4, 0.52, 0.76, 0.88]) { g.beginPath(); g.arc(0.56 * S, v * S, 0.024 * S, 0, Math.PI * 2); g.fill(); } // buttons
      g.fillStyle = dark; g.fillRect(0, 0.6 * S, S, 0.085 * S);                                                                                       // belt
      g.fillStyle = p.trim; g.fillRect(0.44 * S, 0.59 * S, 0.12 * S, 0.105 * S); g.fillStyle = p.color; g.fillRect(0.465 * S, 0.615 * S, 0.07 * S, 0.055 * S);
      g.strokeStyle = dark; for (const u of [0.1, 0.68]) g.strokeRect(u * S, 0.76 * S, 0.22 * S, 0.16 * S);                                           // pockets
      g.fillStyle = light; for (const u of [0.1, 0.68]) g.fillRect(u * S, 0.76 * S, 0.22 * S, 0.045 * S);
    }
    if (p.kind === "hoodie") {
      const dark = "rgba(0,0,0,0.32)", light = "rgba(255,255,255,0.07)", cord = p.trim ?? "#eeeeee";
      const sh = g.createLinearGradient(0, 0, 0, S); sh.addColorStop(0, light); sh.addColorStop(0.5, "rgba(0,0,0,0)"); sh.addColorStop(1, "rgba(0,0,0,0.12)");
      g.fillStyle = sh; g.fillRect(0, 0, S, S);                                                                                                         // soft cloth shading
      g.fillStyle = dark; g.beginPath(); g.ellipse(0.5 * S, 0, 0.3 * S, 0.075 * S, 0, 0, Math.PI); g.fill();                                       // neckline under the hood
      g.strokeStyle = cord; g.lineWidth = 0.016 * S; g.lineCap = "round";                                                                         // drawstrings + aglets
      for (const [u, d] of [[0.43, 0.2], [0.57, 0.17]] as const) {
        g.beginPath(); g.moveTo(u * S, 0.06 * S); g.quadraticCurveTo((u + (u < 0.5 ? -0.01 : 0.012)) * S, (d * 0.6) * S, (u + (u < 0.5 ? -0.006 : 0.008)) * S, d * S); g.stroke();
        g.fillStyle = cord; g.fillRect((u - 0.012 + (u < 0.5 ? -0.006 : 0.008)) * S, d * S, 0.024 * S, 0.04 * S);
      }
      if (p.logo && p.logoStyle === "brand") brandmark(g, p.logo, 0.515 * S, 0.5 * S, 0.135 * S, p.logoColor ?? "#ececf2", p.accent ?? "#9d5cff");
      else if (p.logo) wordmark(g, p.logo, 0.5 * S, 0.49 * S, 0.105 * S, p.logoColor ?? "#f6f6f6");                                                     // the chest logo
      g.fillStyle = "rgba(0,0,0,0.16)"; g.beginPath(); g.moveTo(0.26 * S, 0.64 * S); g.lineTo(0.74 * S, 0.64 * S); g.lineTo(0.8 * S, 0.9 * S); g.lineTo(0.2 * S, 0.9 * S); g.closePath(); g.fill();   // kangaroo pocket
      g.strokeStyle = dark; g.lineWidth = 0.012 * S;
      g.beginPath(); g.moveTo(0.26 * S, 0.64 * S); g.lineTo(0.74 * S, 0.64 * S); g.stroke();
      for (const [a, b] of [[0.26, 0.2], [0.74, 0.8]] as const) { g.beginPath(); g.moveTo(a * S, 0.64 * S); g.lineTo(b * S, 0.9 * S); g.stroke(); }
    }
  });

export const torsoSide = (p: TorsoPrint) =>
  tex("ts" + JSON.stringify(p), 256, 256, (g) => {
    body(g, 256, p); folds(g, 256, 256, p.color, "side");
    if (p.kind === "varsity") hem(g, 256, p.trim ?? "#f2efec");
    if (p.kind === "coat") { g.fillStyle = "rgba(0,0,0,0.28)"; g.fillRect(0, 0.6 * 256, 256, 0.085 * 256); }
    if (p.kind === "hoodie") { const sh = g.createLinearGradient(0, 0, 0, 256); sh.addColorStop(0, "rgba(255,255,255,0.06)"); sh.addColorStop(1, "rgba(0,0,0,0.12)"); g.fillStyle = sh; g.fillRect(0, 0, 256, 256); }
  });

/** one arm side face (1x2 studs, v = 0 at the shoulder) */
export const armSide = (o: Outfit, skin: string) => {
  const s = o.sleeves ?? { color: o.torso.color };
  return tex("as" + JSON.stringify(s) + skin, 128, 256, (g) => {
    const len = s.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    g.fillStyle = s.color; g.fillRect(0, 0, 128, 256 * len); folds(g, 128, 256, s.color, "arm", len);
    if (s.cuff) {
      g.fillStyle = s.cuff; g.fillRect(0, 256 * 0.87, 128, 256 * 0.13);
      g.fillStyle = s.color; g.fillRect(0, 256 * 0.905, 128, 4); g.fillRect(0, 256 * 0.95, 128, 4);
    }
    if (s.rib && len > 0.5) {                        // knit cuff: a darker ribbed band at the wrist (a shorter sleeve shows the hand below it), a crease above it
      const e = 256 * len;
      g.fillStyle = s.rib; g.fillRect(0, e - 256 * 0.14, 128, 256 * 0.14);
      g.fillStyle = "rgba(255,255,255,0.06)"; for (let x = 6; x < 128; x += 12) g.fillRect(x, e - 256 * 0.14, 4, 256 * 0.14);
      g.fillStyle = "rgba(0,0,0,0.22)"; if (finish.premium) ribs(g, 128, e - 256 * 0.14, e); else { g.fillRect(0, e - 256 * 0.4, 128, 3); g.fillRect(0, e - 256 * 0.26, 128, 3); }
    }
  });
};

/** one leg side face (1x2 studs, v = 0 at the hip) */
export const legSide = (o: Outfit, skin: string) =>
  tex("ls" + JSON.stringify(o.legs) + skin, 128, 256, (g) => {
    const len = o.legs.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    g.fillStyle = o.legs.color; g.fillRect(0, 0, 128, 256 * len); folds(g, 128, 256, o.legs.color, "leg", len);
    if (o.legs.baggy && finish.premium) return;
    if (o.legs.baggy) {                                            // loose joggers: soft folds at the knee, bunching above the ankle cuff (shoes are 3D)
      g.strokeStyle = "rgba(0,0,0,0.2)"; g.lineWidth = 5; g.lineCap = "round";
      for (const [x0, y0, x1, y1] of [[20, 120, 70, 140], [60, 150, 110, 132], [14, 205, 64, 214], [58, 222, 116, 210], [30, 238, 100, 240]]) {
        g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2, Math.min(y0, y1) - 8, x1, y1); g.stroke();
      }
      g.fillStyle = "rgba(255,255,255,0.05)"; g.fillRect(0, 0, 128, 40);
      return;
    }
    g.fillStyle = o.legs.shoes ?? "#0c0a0e"; g.fillRect(0, 256 * 0.9, 128, 256 * 0.1);
  });

/**
 * Head texture: wraps the full 360 degrees (u = 0.5 is the front), skin colour with the face decal projected onto the
 * front half so that it looks like the flat drawing when seen from the front (x_projected = sin(angle)).
 */
export const headTexture = (skin: string, expression: string, opts?: FaceOpts) =>
  tex("hd" + skin + faceKey(expression, opts), 1024, 512, (g) => {
    const spec = EXPRESSIONS[expression];
    if (!spec) throw new Error(`unknown expression "${expression}". Known: ${Object.keys(EXPRESSIONS).join(", ")}`);
    g.fillStyle = skin; g.fillRect(0, 0, 1024, 512);
    // depth painted into the skin: darker toward the sides and back, a shadow under the hairline and under the chin
    for (let x = 0; x < 1024; x += 4) { const ang = Math.abs((x / 1024 - 0.5) * Math.PI * 2), k = Math.min(1, Math.max(0, (ang - 0.75) / 1.3)); g.fillStyle = `rgba(70,30,22,${(0.3 * k * k).toFixed(3)})`; g.fillRect(x, 0, 4, 512); }
    const top = g.createLinearGradient(0, 0, 0, 150); top.addColorStop(0, "rgba(60,25,18,0.34)"); top.addColorStop(1, "rgba(60,25,18,0)"); g.fillStyle = top; g.fillRect(0, 0, 1024, 150);
    const chin = g.createLinearGradient(0, 430, 0, 512); chin.addColorStop(0, "rgba(60,25,18,0)"); chin.addColorStop(1, "rgba(60,25,18,0.36)"); g.fillStyle = chin; g.fillRect(0, 430, 1024, 82);
    const F = 512, face = document.createElement("canvas");
    face.width = face.height = F;
    drawFace(face.getContext("2d")!, F, spec, opts);
    // columns covering angles -80..80 degrees around the front
    for (let x = 0; x < 1024; x++) {
      const ang = (x / 1024 - 0.5) * Math.PI * 2;
      if (Math.abs(ang) > 1.4) continue;
      const sx = (0.5 + Math.sin(ang) / 2) * F;
      g.drawImage(face, sx, 0, 1, F, x, 0, 1, 512);
    }
  });
