// Surface detail for props: a colour map, a normal map and a roughness map, generated in code from a height field.
// Kinds: "sand" (wind ripples), "strata" (layered cliff rock), "wood" (grain + plank joints), "stone" (cobbles),
// "grit" (fine noise for soil, concrete, plaster), "bark", "fabric", "flag" (big rectangular flagstones in a running bond:
// flat tops so wet stone gives a smooth sheen instead of glitter, recessed grout, every slab its own tint).
// Canvases are cached per (kind, colour, seed); every material gets its own Texture objects (stages dispose theirs).
import * as THREE from "three";
import { finish } from "../looks/finish";
import { wearDown } from "../looks/worn";
import { noiseField, normalCanvas, stoneCells, type Field } from "./relief";

export type SurfaceSpec = { kind: string; tile?: number; strength?: number; color2?: string; seed?: number; scale?: number;
  /** premium: 0..1 worn patches, grime and cracks laid over the whole floor (looks/worn.ts) */
  wear?: number;
  /** worn like snow or earth: drift and trodden patches, no cracks */
  soft?: boolean };
type Maps = { albedo: HTMLCanvasElement; normal: HTMLCanvasElement; rough: HTMLCanvasElement };
const cache = new Map<string, Maps>();
const S = 256;
const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const fract = (x: number) => x - Math.floor(x);
const hash2 = (a: number, b: number) => fract(Math.sin(a * 127.1 + b * 311.7) * 43758.5453);
/** flagstone layout: 2 slabs across and 3 rows per texture repeat (x k), every other row shifted half a slab */
function flagCell(u: number, v: number, k: number) {
  const rows = 3 * k, cols = 2 * k, r = Math.floor(v * rows), sh = (r % 2) * 0.5 + hash2(r, 7) * 0.2;
  const cu = u * cols + sh, c = Math.floor(cu), lu = fract(cu), lv = fract(v * rows);
  const e = Math.min(Math.min(lu, 1 - lu) / cols, Math.min(lv, 1 - lv) / rows);   // distance to the nearest joint, in uv
  return { r, c: ((c % cols) + cols) % cols, e };
}

function heightOf(kind: string, seed: number, scale: number): Field {
  const n = noiseField(S, seed, 4, 4), fine = noiseField(S, seed + 7, 32, 2), data = new Float32Array(S * S);
  const k = Math.max(1, Math.round(scale)), cracked = kind === "slab";   // "slab" = "flag" with cracks
  if (kind === "wood" && finish.premium) {                         // premium: real planks. Four boards per repeat, each its own cut, long fine streaks, a crisp gap, nails
    const streak = noiseField(S, seed + 19, 24, 3);
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
      const v = (y / S) * 4 * k, b = Math.floor(v), lv = fract(v), u = x / S, off = Math.floor(hash2(b % (4 * k), 5) * S);
      const sx = ((Math.round(22 * Math.sin(u * Math.PI * 2 + b * 2.1)) + off) % S + S) % S, sy = (y + Math.round((n.data[y * S + x] - 0.5) * 7) + S) % S;   // stretched along the board, a slight wander
      const gap = smooth(0.0, 0.055, Math.min(lv, 1 - lv)), end = Math.min(...[0, 1].map((q) => Math.abs(u - fract(hash2(b % (4 * k), 9) + q * 0.5)))), butt = smooth(0.001, 0.007, end);
      const nail = Math.hypot((end - 0.022) * 4, Math.abs(lv - 0.5) - 0.26) < 0.034 ? 0.35 : 0;
      data[y * S + x] = Math.max(0, gap * butt * (0.62 + 0.38 * streak.data[sy * S + sx]) - nail);
    }
    return { data, size: S };
  }
  if (kind === "flag" || cracked) {
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
      const i = y * S + x, { r, c, e } = flagCell(x / S, y / S, k);
      const tilt = (hash2(r, c) - 0.5) * 0.06;                     // slabs sit very slightly uneven
      let crack = 0;
      if (cracked && hash2(r + 11, c + 3) < 0.8) {                  // a hairline crack wandering across some slabs
        const a = hash2(r + 1, c + 9) * Math.PI, d = Math.abs((x / S) * Math.cos(a) + (y / S) * Math.sin(a) - (hash2(c + 2, r + 5) * 0.8) + (n.data[i] - 0.5) * 0.24 + (fine.data[i] - 0.5) * 0.02);
        crack = 1 - smooth(0.0012, 0.0052, d);
      }
      data[i] = Math.min(1, Math.max(0, (cracked ? 0.3 + 0.7 * smooth(0.0008, 0.005, e) - crack * 0.55 : smooth(0.003, 0.014, e)) * (0.86 + tilt) + n.data[i] * 0.05 + fine.data[i] * (cracked ? 0.03 + 0.16 * smooth(0.5, 0.72, n.data[i]) : 0.012)));   // slabs: worn, pitted patches
    }
    return { data, size: S };
  }
  if (kind === "stone") {
    const st = stoneCells(S, seed, 5 * k, { jitter: 0.8, dome: 0.6 });
    for (let i = 0; i < S * S; i++) data[i] = st.height.data[i] * 0.85 + fine.data[i] * 0.15;
    return { data, size: S };
  }
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const i = y * S + x, u = x / S, v = y / S, N = n.data[i], F = fine.data[i];
    let h: number;
    switch (kind) {
      case "sand": { // asymmetric wind ripples, slightly wavy
        const p = fract(v * 6 * k + (N - 0.5) * 0.9 + Math.sin(u * Math.PI * 2 * 2) * 0.12);
        h = (p < 0.7 ? smooth(0, 0.7, p) : 1 - smooth(0.7, 1, p)) * 0.8 + F * 0.2; break;
      }
      case "strata": { // horizontal rock layers with ledges
        const p = v * 7 * k + (N - 0.5) * 1.6;
        h = (0.5 + 0.5 * Math.sin(p * Math.PI * 2)) * 0.4 + N * 0.35 + F * 0.25; break;
      }
      case "wood": { // grain along u, plank joints every 1/4 in v
        const grain = 0.5 + 0.5 * Math.sin((v * 40 * k + N * 6) * Math.PI);
        const joint = fract(v * 4 * k) < 0.025 ? 0 : 1;
        h = (grain * 0.35 + 0.55 + F * 0.1) * joint; break;
      }
      case "bark": { const p = 0.5 + 0.5 * Math.sin((u * 18 * k + N * 5) * Math.PI); h = Math.pow(p, 0.6) * 0.8 + F * 0.2; break; }
      case "fabric": { h = 0.5 + 0.25 * Math.sin(u * S * 0.5) * Math.sin(v * S * 0.5) + F * 0.25; break; }
      default: h = N * 0.55 + F * 0.45; // grit
    }
    data[i] = Math.min(1, Math.max(0, h));
  }
  return { data, size: S };
}

function build(spec: SurfaceSpec, color: string): Maps {
  const seed = spec.seed ?? 3, kind = spec.kind, key = `${finish.premium}|${kind}|${color}|${spec.color2 ?? ""}|${seed}|${spec.strength ?? ""}|${spec.scale ?? 1}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const h = heightOf(kind, seed, spec.scale ?? 1);
  const c1 = new THREE.Color(color), c2 = new THREE.Color(spec.color2 ?? color).multiplyScalar(spec.color2 ? 1 : 0.72);
  const tint = noiseField(S, seed + 31, 3, 3);
  const albedo = document.createElement("canvas"), rough = document.createElement("canvas");
  albedo.width = albedo.height = rough.width = rough.height = S;
  const ga = albedo.getContext("2d")!, ia = ga.createImageData(S, S), gr = rough.getContext("2d")!, ir = gr.createImageData(S, S);
  const tmp = new THREE.Color();
  for (let i = 0; i < S * S; i++) {
    const hv = h.data[i], fc = kind === "flag" || kind === "slab" ? flagCell((i % S) / S, Math.floor(i / S) / S, Math.max(1, Math.round(spec.scale ?? 1))) : null;
    const board = kind === "wood" && finish.premium ? Math.floor((Math.floor(i / S) / S) * 4 * Math.max(1, Math.round(spec.scale ?? 1))) : -1;
    const band = board >= 0 ? hash2(board, 21) * 0.55 + tint.data[i] * 0.2 : fc ? hash2(fc.r + 3, fc.c + 5) * 0.75 + tint.data[i] * 0.25 : kind === "strata" ? (0.5 * fract(Math.floor((i / S / S) * 7 * (spec.scale ?? 1) * 2 + tint.data[i] * 1.5) * 0.37) + 0.5 * tint.data[i]) : tint.data[i];
    tmp.copy(c1).lerp(c2, Math.min(1, band * 0.9)).multiplyScalar(board >= 0 ? 0.42 + 0.72 * hv : kind === "slab" ? (0.6 + 0.42 * hv) * (0.84 + 0.32 * tint.data[i]) : 0.84 + 0.24 * hv);
    ia.data[i * 4] = Math.min(255, tmp.r * 255); ia.data[i * 4 + 1] = Math.min(255, tmp.g * 255); ia.data[i * 4 + 2] = Math.min(255, tmp.b * 255); ia.data[i * 4 + 3] = 255;
    ir.data[i * 4] = 255; ir.data[i * 4 + 1] = (0.95 - 0.25 * hv) * 255; ir.data[i * 4 + 2] = 0; ir.data[i * 4 + 3] = 255;
  }
  ga.putImageData(ia, 0, 0); gr.putImageData(ir, 0, 0);
  const strength = spec.strength ?? ({ sand: 2.5, strata: 2.6, wood: 2, stone: 4, grit: 2, bark: 3, fabric: 1.5, flag: 1.6, slab: 1.0 } as Record<string, number>)[kind] ?? 2;
  const m = { albedo, normal: normalCanvas(h, strength), rough };
  cache.set(key, m);
  return m;
}

const bases = new WeakMap<HTMLCanvasElement, THREE.Texture>();
const tex = (c: HTMLCanvasElement, rep: [number, number], srgb: boolean) => {
  let base = bases.get(c); if (!base) bases.set(c, (base = new THREE.CanvasTexture(c)));
  const t = base.clone();                                          // clones share one upload to the graphics card; each keeps its own repeat
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rep[0], rep[1]);
  t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

/** put surface maps on a prop material. `size` = the prop's world size; `tile` = studs per texture repeat (default 4). */
export function applySurface(mat: THREE.MeshStandardMaterial, spec: SurfaceSpec | string, color: string, size: number[]) {
  const sp: SurfaceSpec = typeof spec === "string" ? { kind: spec } : spec;
  const m = build(sp, color), tile = sp.tile ?? 4;
  const rep: [number, number] = [Math.max(0.25, Math.max(size[0], size[2] ?? size[0]) / tile), Math.max(0.25, Math.max(size[1], size[2] ?? 0) / tile)];
  mat.map = tex(m.albedo, rep, true);
  mat.normalMap = tex(m.normal, rep, false);
  mat.roughnessMap = tex(m.rough, rep, false);
  mat.color.set("#ffffff");
  mat.roughness = 1;
  if (finish.premium && sp.wear) wearDown(mat, sp.wear, sp.soft || sp.kind === "sand" || sp.kind === "fabric");
  mat.needsUpdate = true;
}
