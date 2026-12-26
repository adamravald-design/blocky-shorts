// Cloth and birds for props: real curved surfaces instead of stacked boxes.
//   shape "sail": a triangle of cloth between three points, bellied by the wind. { pts: [[x,y,z] x3] world points relative to pos (yard end,
//                 yard end, clew), belly: [x,y,z] push of the wind, color, stripe, emblem ("cross" | "crescent"), burnt: true (charred, holed) }
//   shape "flag": waving banner. size [length, height], hangs from its pole edge (x = 0) toward +x; swallow (notched end), color, emblem, trim
//   shape "drape": a hanging in heavy folds. size [w, h], hangs from y = 0 down; point (tapered lower end), color, trim, emblem
//   shape "rug": a woven carpet lying flat. size [w, 0.07, d], color, trim, color2
//   shape "foam": lacy white water (or burning oil: glow) lying flat. size [w, 0.01, d], color, opacity, glow
//   shape "gull": a flapping bird. size [wingspan]; move it with the item's anim
// All are functions of the frame only. mark them soft: the collision checker sees cloth as passable.
import * as THREE from "three";
import { rng } from "../core/rng";
import { finish } from "../looks/finish";

type Built = { geo: THREE.BufferGeometry; mat: THREE.MeshStandardMaterial; update?: (f: number) => void };

const S = 512;
function clothTexture(it: Record<string, any>, kind: "sail" | "flag"): THREE.CanvasTexture {
  if (it.knit) {   // a knitted scarf: ribs of small stitches along it, two pale stripes near the end
    const W = 1024, H = 256, c = document.createElement("canvas"); c.width = W; c.height = H; const g = c.getContext("2d")!; g.fillStyle = it.color ?? "#d8261e"; g.fillRect(0, 0, W, H); g.fillStyle = it.stripe ?? "#f4e8d8"; g.fillRect(W * 0.76, 0, W * 0.05, H); g.fillRect(W * 0.86, 0, W * 0.05, H);
    for (let y = 0; y < H; y += 16) { g.fillStyle = "rgba(0,0,0,0.28)"; g.fillRect(0, y, W, 3); for (let x = 0; x < W; x += 12) { g.strokeStyle = "rgba(0,0,0,0.2)"; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, y + 3); g.lineTo(x + 8, y + 9.5); g.lineTo(x, y + 16); g.stroke(); g.strokeStyle = "rgba(255,255,255,0.13)"; g.beginPath(); g.moveTo(x + 4, y + 4); g.lineTo(x + 11, y + 9.5); g.stroke(); } }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
  }
  const c = document.createElement("canvas"); c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng((it.seed ?? 1) * 97 + 5), base = it.color ?? "#f0e6d0";
  g.fillStyle = base; g.fillRect(0, 0, S, S);
  if (kind === "sail") {
    if (it.stripe) { g.fillStyle = it.stripe; g.fillRect(0, S * 0.42, S, S * 0.13); g.fillRect(0, S * 0.6, S, S * 0.025); g.fillRect(0, S * 0.345, S, S * 0.025); }
    for (let k = 0; k < 11; k++) {                                  // sewn panels: each its own tint, a dark seam with a light thread
      g.fillStyle = `rgba(${r() < 0.5 ? "90,60,30" : "255,250,235"},${0.02 + r() * 0.06})`; g.fillRect((k * S) / 11, 0, S / 11, S);
      g.fillStyle = "rgba(70,45,25,0.35)"; g.fillRect((k * S) / 11, 0, 2.5, S);
      g.fillStyle = "rgba(255,250,235,0.3)"; g.fillRect((k * S) / 11 + 3, 0, 1.5, S);
    }
  } else {
    g.fillStyle = it.trim ?? "#ffc860";
    g.fillRect(0, 0, S, 26); g.fillRect(0, S - 26, S, 26); g.fillRect(0, 0, 18, S);
    if (finish.premium) {                                            // a cream band with steps toward the field, a thin inner line, stitched seams
      const cream = it.band ?? "#f6ead0", q = 34;
      for (const [y, dir] of [[26, 1], [S - 26, -1]] as const) {
        g.fillStyle = cream; g.fillRect(18, dir > 0 ? y : y - 22, S, 22);
        for (let x = 18, k = 0; x < S; x += q, k++) if (k % 2 === 0) g.fillRect(x, dir > 0 ? y + 22 : y - 44, q, 22);
        g.fillStyle = it.trim ?? "#ffc860"; g.fillRect(18, dir > 0 ? y + 58 : y - 64, S, 6);
      }
    }
  }
  if (it.emblem) {
    const cx = S * (kind === "sail" ? 0.62 : 0.42), cy = S * (kind === "sail" ? 0.74 : 0.5), q = S * (kind === "sail" ? 0.13 : finish.premium ? 0.23 : 0.3);
    g.fillStyle = it.emblemColor ?? "#ffc860";
    if (it.emblem === "cross") {                                    // flared arms, like on the coins of the time
      for (let k = 0; k < 4; k++) {
        g.save(); g.translate(cx, cy); g.rotate((k * Math.PI) / 2);
        g.beginPath(); g.moveTo(-q * 0.1, 0); g.lineTo(-q * 0.28, -q); g.lineTo(q * 0.28, -q); g.lineTo(q * 0.1, 0); g.fill(); g.restore();
      }
    } else {
      g.beginPath(); g.arc(cx, cy, q * 0.8, 0, Math.PI * 2); g.fill();
      g.fillStyle = kind === "sail" || !it.stripe ? base : it.stripe; g.beginPath(); g.arc(cx + q * 0.3, cy - q * 0.1, q * 0.65, 0, Math.PI * 2); g.fill();
    }
  }
  for (let k = 0; k < 26; k++) {                                    // salt and weather stains
    const x = r() * S, y = r() * S, R = 20 + r() * 80, gr = g.createRadialGradient(x, y, 0, x, y, R);
    gr.addColorStop(0, `rgba(80,55,30,${0.03 + r() * 0.05})`); gr.addColorStop(1, "rgba(80,55,30,0)"); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R);
  }
  if (it.burnt) {
    g.fillStyle = "rgba(24,16,12,0.72)"; g.fillRect(0, 0, S, S);
    for (let k = 0; k < 13; k++) {                                  // holes with a glowing rim
      const x = r() * S, y = r() * S, R = 14 + r() * 46, blob = (m: number) => { g.beginPath(); for (let a = 0; a <= 14; a++) { const t = (a / 14) * Math.PI * 2, q = R * m * (0.75 + 0.45 * Math.abs(Math.sin(a * 2.3 + k))); a ? g.lineTo(x + Math.cos(t) * q, y + Math.sin(t) * q) : g.moveTo(x + Math.cos(t) * q, y + Math.sin(t) * q); } g.fill(); };
      g.fillStyle = "#0a0604"; blob(1.3); g.fillStyle = "#ff8a30"; blob(1.08);
      g.globalCompositeOperation = "destination-out"; blob(1); g.globalCompositeOperation = "source-over";
    }
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
const cloth = (it: Record<string, any>, kind: "sail" | "flag") => new THREE.MeshStandardMaterial({ map: clothTexture(it, kind), roughness: 0.88, side: THREE.DoubleSide, alphaTest: it.burnt ? 0.5 : 0 });

function sail(it: Record<string, any>): Built {
  const N = 16, [T, F, B] = (it.pts as [number, number, number][]).map((p) => new THREE.Vector3(...p)), belly = new THREE.Vector3(...((it.belly ?? [0, 0, 0]) as [number, number, number]));
  const pos: number[] = [], uv: number[] = [], idx: number[] = [], p = new THREE.Vector3(), row: number[] = [];
  const along = new THREE.Vector3(T.x - F.x, 0, T.z - F.z), len = along.length(); along.normalize();
  const y0 = Math.min(T.y, F.y, B.y), y1 = Math.max(T.y, F.y, B.y);
  for (let i = 0; i <= N; i++) {                                    // i = 0 on the yard (T-F), i = N at the clew B
    row.push(pos.length / 3);
    for (let j = 0; j <= N - i; j++) {
      const c = i / N, s = N - i ? j / (N - i) : 0.5;
      p.copy(T).lerp(F, s).lerp(B, c);
      const u = p.clone().sub(F).dot(along) / len, v = (p.y - y0) / (y1 - y0);
      p.addScaledVector(belly, 4 * c * (1 - c) * (0.35 + 2.6 * s * (1 - s)));   // tied along the yard and at the clew, loose between
      pos.push(p.x, p.y, p.z); uv.push(u, v);
    }
  }
  for (let i = 0; i < N; i++) for (let j = 0; j < N - i; j++) {
    const a = row[i] + j, b = row[i + 1] + j; idx.push(a, a + 1, b);
    if (j < N - i - 1) idx.push(a + 1, b + 1, b);
  }
  const geo = new THREE.BufferGeometry(); geo.setIndex(idx);
  geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); geo.computeVertexNormals();
  return { geo, mat: cloth(it, "sail") };
}

function flag(it: Record<string, any>): Built {
  const [w, h] = it.size as number[], geo = new THREE.PlaneGeometry(w, h, 18, 8).translate(w / 2, 0, 0), pos = geo.attributes.position, rest = Float32Array.from(pos.array as ArrayLike<number>), ph = (it.seed ?? 1) * 1.7;
  if (it.swallow) for (let i = 0; i < pos.count; i++) { const u = rest[i * 3] / w, v = Math.abs((rest[i * 3 + 1] / h) * 2); rest[i * 3] -= w * 0.28 * Math.pow(u, 3) * (1 - v); }
  const update = (f: number) => {
    for (let i = 0; i < pos.count; i++) {
      const x = rest[i * 3], y = rest[i * 3 + 1], u = x / w, a = (finish.premium ? 0.1 + 0.12 * u : 0.16 * u) * w * Math.min(1, u * 4);
      pos.setXYZ(i, x * (1 - 0.04 * u), y - 0.1 * h * u * u + 0.05 * h * u * Math.sin(u * 5 - f * 0.2 + ph), a * Math.sin(u * 6.5 - f * 0.28 + ph + y * 0.25));
    }
    pos.needsUpdate = true; geo.computeVertexNormals();
  };
  update(0); return { geo, mat: cloth(it, "flag"), update };
}

function gull(it: Record<string, any>): Built {
  const s = (it.size as number[])[0], ph = (it.seed ?? 1) * 2.1, geo = new THREE.BufferGeometry();
  // body: nose, tail, two sides; wings: an inner and an outer panel each side
  const V = [[0, 0, 0.3], [0.05, 0.02, 0], [-0.05, 0.02, 0], [0, 0, -0.26], [0.24, 0, 0.09], [0.22, 0, -0.07], [0.5, 0, -0.06], [-0.24, 0, 0.09], [-0.22, 0, -0.07], [-0.5, 0, -0.06], [0.04, 0, 0.14], [-0.04, 0, 0.14]];
  geo.setIndex([0, 1, 2, 3, 2, 1, 10, 4, 5, 10, 5, 1, 4, 6, 5, 11, 8, 7, 11, 2, 8, 7, 8, 9]);
  geo.setAttribute("position", new THREE.Float32BufferAttribute(V.flat().map((v) => v * s), 3));
  const pos = geo.attributes.position;
  const update = (f: number) => {
    const flap = Math.sin(f * 0.42 + ph) * (0.6 + 0.4 * Math.sin(f * 0.05 + ph));
    V.forEach(([x, y], i) => { const k = Math.abs(x); pos.setY(i, (y + (k > 0.1 ? flap * (k < 0.3 ? 0.09 : 0.2) + 0.03 : 0)) * s); });
    pos.needsUpdate = true; geo.computeVertexNormals();
  };
  update(0); return { geo, mat: new THREE.MeshStandardMaterial({ color: it.color ?? "#f6f4ee", roughness: 0.8, side: THREE.DoubleSide }), update };
}

function drape(it: Record<string, any>): Built {
  const [w, h] = it.size as number[], geo = new THREE.PlaneGeometry(w, h, 40, 10).translate(0, -h / 2, 0), pos = geo.attributes.position, ph = (it.seed ?? 1) * 1.3, n = it.folds ?? 5;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), u = x / w + 0.5, v = -y / h, deep = w * 0.035 * (0.4 + 0.9 * v);
    pos.setZ(i, deep * (Math.sin(u * n * Math.PI * 2 + ph + v * 0.5) + 0.35 * Math.sin(u * n * Math.PI * 4.6 + ph * 2)));
    if (it.point) pos.setY(i, y - v * h * 0.16 * (1 - Math.abs(u * 2 - 1)) + v * h * 0.08);
  }
  geo.computeVertexNormals();
  const c = document.createElement("canvas"); c.width = 256; c.height = 512; const g = c.getContext("2d")!, r = rng((it.seed ?? 1) * 41);
  g.fillStyle = it.color ?? "#5a1a6a"; g.fillRect(0, 0, 256, 512);
  g.strokeStyle = it.trim ?? "#ffc860"; g.lineWidth = 9; g.strokeRect(13, -20, 230, 512); g.lineWidth = 2.5; g.strokeRect(28, -20, 200, 497);
  g.fillStyle = it.trim ?? "#ffc860";
  for (let k = 0; k < 10; k++) { g.beginPath(); g.moveTo(40 + k * 19.5, 468); g.lineTo(46 + k * 19.5, 456); g.lineTo(52 + k * 19.5, 468); g.lineTo(46 + k * 19.5, 474); g.fill(); }
  if (it.emblem) {                                                   // a flared cross in a double ring with dots round it
    g.save(); g.translate(128, 235); g.strokeStyle = it.trim ?? "#ffc860"; g.lineWidth = 6; g.beginPath(); g.arc(0, 0, 66, 0, 7); g.stroke(); g.lineWidth = 2; g.beginPath(); g.arc(0, 0, 75, 0, 7); g.stroke();
    for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(-4, 0); g.lineTo(-15, -52); g.lineTo(15, -52); g.lineTo(4, 0); g.fill(); g.rotate(Math.PI / 4); g.beginPath(); g.arc(0, -36, 5.5, 0, 7); g.fill(); g.rotate(Math.PI / 4); }
    g.restore();
  }
  for (let k = 0; k < 900; k++) { g.fillStyle = `rgba(${r() < 0.5 ? "0,0,0" : "255,255,255"},0.05)`; g.fillRect(r() * 256, r() * 512, 1, 6 + r() * 14); }   // the weave
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return { geo, mat: new THREE.MeshStandardMaterial({ map: t, roughness: 0.75, side: THREE.DoubleSide }) };
}

function rug(it: Record<string, any>): Built {
  const [w, , d] = it.size as number[], W = 1024, H = Math.round((1024 * d) / w), c = document.createElement("canvas"); c.width = W; c.height = H;
  const g = c.getContext("2d")!, base = it.color ?? "#a81f1a", gold = it.trim ?? "#e8b048", c2 = it.color2 ?? "#1c2f5a", r = rng(9);
  const band = (i: number, col: string) => { g.fillStyle = col; g.fillRect(i, i, W - 2 * i, H - 2 * i); };
  band(0, gold); band(10, c2); band(70, gold); band(80, base); band(100, gold); band(105, base);
  const dia = (x: number, y: number, q: number, col: string) => { g.fillStyle = col; g.beginPath(); g.moveTo(x, y - q); g.lineTo(x + q, y); g.lineTo(x, y + q); g.lineTo(x - q, y); g.fill(); };
  const edge = (n: number, L: number, f: (t: number) => [number, number][]) => { for (let k = 0; k < n; k++) for (const [x, y] of f(((k + 0.5) / n) * (L - 80) + 40)) { dia(x, y, 21, gold); dia(x, y, 13, k % 2 ? base : "#f0e2c0"); dia(x, y, 5, c2); } };
  edge(Math.round(W / 64), W, (t) => [[t, 40], [t, H - 40]]); edge(Math.round(H / 64), H, (t) => [[40, t], [W - 40, t]]);
  for (let y = 165; y < H - 130; y += 74) for (let x = 165 + ((Math.round((y - 165) / 74) % 2) * 60); x < W - 130; x += 120) { dia(x, y, 20, gold); dia(x, y, 14, base); dia(x, y, 6, gold); }
  g.save(); g.translate(W / 2, H / 2); const R = Math.min(W, H) * 0.24;
  for (const [q, col] of [[1, gold], [0.95, c2], [0.72, gold], [0.68, base], [0.4, gold], [0.35, c2]] as [number, string][]) { g.fillStyle = col; g.beginPath(); for (let k = 0; k <= 32; k++) { const a = (k / 32) * Math.PI * 2, z = R * q * (k % 2 ? 0.88 : 1.06); g.lineTo(Math.cos(a) * z * 1.35, Math.sin(a) * z); } g.fill(); }
  g.restore();
  for (let y = 0; y < H; y += 3) { g.fillStyle = `rgba(0,0,0,${0.05 + 0.06 * r()})`; g.fillRect(0, y, W, 1); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16;
  const geo = new THREE.BoxGeometry(w, 0.07, d), mat = new THREE.MeshStandardMaterial({ map: t, roughness: 0.95 });
  return { geo, mat };
}

let LACE: HTMLCanvasElement | null = null;
function foam(it: Record<string, any>): Built {
  const [w, , d] = it.size as number[];
  if (!LACE) {                                                       // bubbles eaten out of a soft patch: dense at the middle, lace at the rim
    LACE = document.createElement("canvas"); LACE.width = LACE.height = 256; const g = LACE.getContext("2d")!, r = rng(77);
    for (let k = 0; k < 90; k++) { const a = r() * 7, q = Math.sqrt(r()) * 92, x = 128 + Math.cos(a) * q, y = 128 + Math.sin(a) * q, R = 10 + r() * 22, gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, "rgba(255,255,255,0.75)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
    g.globalCompositeOperation = "destination-out";
    for (let k = 0; k < 900; k++) { const a = r() * 7, q = Math.pow(r(), 0.35) * 122, R = 1 + Math.pow(r(), 2.2) * 9, x = 128 + Math.cos(a) * q, y = 128 + Math.sin(a) * q, h = g.createRadialGradient(x, y, R * 0.35, x, y, R); h.addColorStop(0, `rgba(0,0,0,${0.25 + 0.5 * r()})`); h.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = h; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
  }
  const t = new THREE.CanvasTexture(LACE); t.colorSpace = THREE.SRGBColorSpace;
  const geo = new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2).rotateY((it.seed ?? 0) * 1.9);
  return { geo, mat: new THREE.MeshStandardMaterial({ map: t, color: it.color ?? "#ffffff", transparent: true, depthWrite: false, opacity: it.opacity ?? 0.8, roughness: 0.9, emissive: new THREE.Color(it.glow ? it.color : "#000000"), emissiveMap: it.glow ? t : null, emissiveIntensity: it.glow ?? 0 }) };
}

export const CLOTH: Record<string, (it: Record<string, any>) => Built> = { sail, flag, gull, drape, rug, foam };
