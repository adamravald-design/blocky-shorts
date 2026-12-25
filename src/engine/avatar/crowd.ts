// Instanced crowds: hundreds of simplified avatars (two legs, torso, two arms, head with a drawn face, hair cap) in a
// few draw calls. Members stand, cheer, walk or run; walkers really travel across the ground: free walkers go back and
// forth in their own lane (one per lane, so they never meet), a march moves as one team. Nobody is placed inside anybody. Every member has a face (grouped by skin and expression) and blinks.
// Everything is a function of (frame, seed).
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { finish } from "../looks/finish";
import { foldMap } from "./outfits";
import { dressCrowd, WARDROBE } from "./clothes";
import { headGeometry } from "./build";
import { curlGeometry, helmetGeometry } from "./hair";
import { headTexture } from "./outfits";

export const PALETTES: Record<string, { shirts: string[]; legs: string[]; flag: string; hair?: string[]; skins?: number[] }> = {
  fire: { shirts: ["#b3262a", "#f2d31c", "#1c1a1a", "#7a1218", "#8e1622", "#efe9e2", "#c0502a"], legs: ["#2b2726", "#5a3a22", "#3a3d44", "#7a3d22"], flag: "#c8201c" },
  egypt: { shirts: ["#b97a52", "#8a5a3a", "#c98f66", "#a86a44", "#f2ead8", "#9a6440", "#b97a52"], legs: ["#f2ead8", "#e8dcc4", "#f4efe2", "#ece2cc"], flag: "#2a6aa8" },
  han: { shirts: ["#7a1e1e", "#1e1e24", "#24345a", "#3a5a3e", "#8a6a40", "#5a1a2a", "#2a2a30"], legs: ["#1c1c22", "#2a2420", "#3a2a24", "#24242c"], flag: "#a8201c" },   // Han court robes
  byz: { shirts: ["#c0241c", "#1f4a8c", "#a81f1a", "#2a5aa0", "#8a1a1a"], legs: ["#4a3a2a", "#3a3530", "#5a4636"], flag: "#c0241c", hair: ["#c8963e", "#b8863a", "#d8a648"], skins: [0, 1, 2, 4] },   // Byzantine marines: bronze caps
  arab: { shirts: ["#2e6a4a", "#efe6d0", "#1f7a50", "#d8c8a0", "#3a5a44", "#f4eee0"], legs: ["#efe6d0", "#5a4a3a", "#d8ccb0"], flag: "#2e6a4a", hair: ["#f6f2e8", "#efe6d0", "#2e6a4a", "#e0b040"], skins: [1, 2, 3] },   // Umayyad sailors: turbans
  sea: { shirts: ["#2a4a6e", "#e8e2d0", "#b8402e", "#3a6a78", "#d8b45a", "#5a6a72", "#7a8a5a"], legs: ["#2a3440", "#5a4a3a", "#3a4a5a", "#6a5a44"], flag: "#1f4a7a" },   // fishermen and dockers
  winter: { shirts: ["#a83a30", "#3a5a4a", "#34486a", "#8a5a34", "#5a3a4a", "#c08a3a", "#4a5a62"], legs: ["#2a2a34", "#3a3028", "#3a4250", "#4a3a30"], flag: "#a83a30" },   // coats and jumpers
  market: { shirts: ["#e4d2ac", "#b8542e", "#2a7a80", "#c8963a", "#8a3a3a", "#6a7a4a", "#f0e6cc"], legs: ["#7a5a3a", "#e0d0b0", "#5a4634", "#3a4a50"], flag: "#c8963a", hair: ["#17120f", "#3a2418", "#f0e6cc", "#b8542e"], skins: [1, 2, 3, 5] },   // oasis market
  water: { shirts: ["#35b890", "#178a86", "#7ad0e0", "#f2f2f2", "#6a3f9c", "#a8c9a8", "#2a6aa8"], legs: ["#2b2726", "#0a359c", "#577586", "#6c6768"], flag: "#1f7a70" },
};
const SKINS = ["#e8c6a2", "#d7a07c", "#c98f66", "#8a5a3a", "#f0d2b4", "#4a2c22"];
const HAIRS = ["#17120f", "#3a2418", "#7a3a22", "#c9a878", "#e3cf7a", "#c4201a", "#6a6e74"];
/** the faces a crowd wears, by mood */
export const MOODS: Record<string, string[]> = {
  calm: ["happyArcs", "neutralTalk", "dotSmile", "blank", "bigHappy"],
  worried: ["worried", "blank", "nervous", "neutralTalk"],
  panic: ["scream", "worried", "shock", "nervous", "scream"],
  cheer: ["bigHappy", "laugh", "happyArcs", "bigHappy"],
  stunned: ["blank", "hollowShock", "blank", "worried"],
};

/** premium headwear: per palette a few real shapes in place of one cap for everybody (the member's number picks one) */
const headwear = (palette: string, big: boolean): { geos: THREE.BufferGeometry[]; metal?: boolean } => {
  const dome = (h = 0.75, r = 0.68) => new THREE.SphereGeometry(r, 24, 10, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, h, 1), strip = (g: THREE.BufferGeometry) => { g.deleteAttribute("uv"); return g.index ? g.toNonIndexed() : g; };
  if (palette === "byz") return { metal: true, geos: [helmetGeometry()] };
  if (palette === "arab") return { geos: [mergeGeometries([dome(0.7), new THREE.TorusGeometry(0.62, 0.15, 10, 28).rotateX(Math.PI / 2 + 0.14).translate(0, 0.06, 0), new THREE.TorusGeometry(0.55, 0.15, 10, 28).rotateX(Math.PI / 2 - 0.16).translate(0, 0.22, 0), new THREE.TorusGeometry(0.4, 0.14, 10, 24).rotateX(Math.PI / 2 + 0.1).translate(0, 0.38, 0), new THREE.BoxGeometry(0.3, 0.75, 0.08).rotateX(0.15).translate(0.1, -0.2, -0.68)].map(strip))] };
  if (big) return { geos: [dome()] };
  const curls = curlGeometry(64, 1, 9).translate(0, -0.76, 0);
  return { geos: [mergeGeometries([dome(0.72, 0.69), new THREE.SphereGeometry(0.3, 14, 8).scale(1.35, 0.5, 1).translate(0.2, 0.22, 0.36)].map(strip)), curls, mergeGeometries([dome(0.74, 0.7), new THREE.BoxGeometry(1.36, 0.95, 0.5).translate(0, -0.3, -0.42)].map(strip))] };
};

export type CrowdSpec = {
  palette: "fire" | "water" | "egypt" | "han" | "byz" | "arab" | "sea" | "winter" | "market";
  count: number;
  /** ground rectangle [x0, z0, x1, z1] */
  area: [number, number, number, number];
  /** degrees; 0 faces +Z */
  facing?: number;
  /** fraction that cheer (arms-up loop), and fraction carrying spears */
  cheer?: number;
  /** exact places [x, z, degrees], one per member (CROWD_AT in story_head.py finds free ones between the props) */
  spots?: [number, number, number][];
  spears?: number;
  seed?: number;
  /** which faces the members wear (default calm; cheer > 0.4 defaults to cheer) */
  mood?: string;
  /** fraction that walk (0..1); they travel along walkDir (degrees, default = facing), half of them the other way if bothWays */
  walk?: number;
  walkDir?: number;
  bothWays?: boolean;
  /** studs per frame (walk 0.2, run 0.42) and running pose */
  speed?: number;
  run?: boolean;
  /** a team moving together (rope pullers, a parade): every walker goes the same way at the same speed and never turns
   *  back, spread evenly along the walk direction, so nobody walks through anybody */
  march?: boolean;
  /** studs per leg cycle (default walk 4.6, run 6.5; slow heavy steps ~1.6) */
  stride?: number;
  /** degrees both arms reach forward while walking (holding a rope ~50) */
  hold?: number;
  /** degrees walkers lean forward (pulling ~12) */
  lean?: number;
  /** spacing between marchers along the walk direction (default 2.0) */
  gap?: number;
  /** standers in tidy ranks this many across, spread evenly over the area */
  ranks?: number;
};

export const buildCrowd = (spec: CrowdSpec) => {
  const n = spec.count, seed = spec.seed ?? 1, r = rng(seed), pal = PALETTES[spec.palette];
  const g = new THREE.Group();
  const m = (roughness = 0.85) => new THREE.MeshStandardMaterial({ roughness });
  const mk = (geo: THREE.BufferGeometry, count = n) => {
    const im = new THREE.InstancedMesh(geo, m(), count);
    im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false;
    g.add(im);
    return im;
  };
  const leg = () => new THREE.BoxGeometry(0.975, 2, 1).translate(0, -1, 0); // pivot at the hip
  const legL = mk(leg()), legR = mk(leg()), torso = mk(new THREE.BoxGeometry(2, 2, 1));
  const armL = mk(new THREE.BoxGeometry(1, 2, 1).translate(0.5, -1, 0)), armR = mk(new THREE.BoxGeometry(1, 2, 1).translate(-0.5, -1, 0));
  const wear = finish.premium ? headwear(spec.palette, n > 60) : { geos: [new THREE.SphereGeometry(0.68, 10, 5, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, 0.75, 1)] as THREE.BufferGeometry[], metal: false };
  const hairs = wear.geos.map((q) => mk(q)), styleOf = (i: number) => Math.floor(hash01(i * 11 + 4, seed) * hairs.length), none = new THREE.Matrix4().makeScale(0, 0, 0);
  if (wear.metal) for (const h of hairs) Object.assign(h.material as THREE.MeshStandardMaterial, { metalness: 0.92, roughness: 0.3 });
  hairs.forEach((h, k) => { for (let i = 0; i < n; i++) if (styleOf(i) !== k) h.setMatrixAt(i, none); });
  // collision checker tags: which body part each instanced mesh draws (instance i = member i unless "members" maps it)
  if (finish.premium) for (const [x, part] of [[legL, "leg"], [legR, "leg"], [torso, "front"], [armL, "arm"], [armR, "arm"]] as const) (x.material as THREE.MeshStandardMaterial).map = foldMap(part);
  legL.userData.part = legR.userData.part = "leg"; torso.userData.part = "torso"; armL.userData.part = armR.userData.part = "arm";
  const [x0, z0, x1, z1] = spec.area, W = Math.max(0.01, x1 - x0), D = Math.max(0.01, z1 - z0);
  const faces = MOODS[spec.mood ?? ((spec.cheer ?? 0) > 0.4 ? "cheer" : "calm")] ?? MOODS.calm;
  const baseYaw = ((spec.facing ?? 0) * Math.PI) / 180, walkYaw = ((spec.walkDir ?? spec.facing ?? 0) * Math.PI) / 180;
  const speed = spec.speed ?? (spec.run ? 0.42 : 0.2), stride = spec.stride ?? (spec.run ? 6.5 : 4.6);
  const who = Array.from({ length: n }, (_, i) => {
    const walking = r() < (spec.walk ?? 0), back = !spec.march && !!spec.bothWays && r() < 0.5;
    return {
      x: x0 + r() * W, z: z0 + r() * D, yaw: baseYaw + (r() - 0.5) * 0.5, walking, travel: walkYaw + (back ? Math.PI : 0),
      cheer: false, spear: r() < (spec.spears ?? 0), phase: r() * 12, rate: spec.march ? 1 : 0.8 + r() * 0.45, i,
      skin: (pal.skins ?? SKINS.map((_, k) => k))[Math.floor(r() * (pal.skins ?? SKINS).length)], face: Math.floor(r() * faces.length), slot: 0,
    };
  });
  // ---- placement: nobody stands inside anybody (a member is 4 wide across the arms and ~1.3 deep)
  const walkAlongX = Math.abs(Math.sin(walkYaw)) > Math.abs(Math.cos(walkYaw));
  const L = walkAlongX ? W : D, Pw = walkAlongX ? D : W;               // extent along / across the walk direction
  const setAP = (w: { x: number; z: number }, along: number, perp: number) => {
    if (walkAlongX) { w.x = x0 + along; w.z = z0 + perp; } else { w.z = z0 + along; w.x = x0 + perp; }
  };
  const walkers = who.filter((w) => w.walking), lanes: number[] = [];
  if (spec.march && spec.run) {
    // a crowd running away together: loose files, everybody at nearly the same speed, nobody in step
    const nr = Math.max(1, Math.floor(Pw / 4.7)), nc = Math.max(1, Math.floor(L / 4.9)), cells = Array.from({ length: nr * nc }, (_, k) => k).sort((a, b) => hash01(a, seed + 3) - hash01(b, seed + 3));
    walkers.forEach((w, k) => {
      if (k >= cells.length) { w.walking = false; return; }
      const c = cells[k] % nc, q = Math.floor(cells[k] / nc); w.rate = 0.98 + r() * 0.04;
      setAP(w, (c + 0.5 + (q % 2 ? 0.25 : -0.25)) * (L / nc) + (r() - 0.5) * 0.9, ((q + 0.5) * Pw) / nr + (r() - 0.5) * 0.3); lanes.push(((q + 0.5) * Pw) / nr);
    });
  } else if (spec.march) {
    // a team: rows across, evenly spaced files along the walk; all move at one speed, so the spacing never changes
    const gap = spec.gap ?? 2.0, cols = Math.max(1, Math.min(walkers.length, Math.floor(L / gap) || 1)), rows = Math.ceil(walkers.length / cols);
    walkers.forEach((w, k) => {
      const col = k % cols, row = Math.floor(k / cols), cell = L / cols;
      setAP(w, (col + 0.5) * cell + (r() - 0.5) * cell * 0.04, rows > 1 ? ((row + 0.5) * Pw) / rows : r() * Pw);   // tiny jitter: arms on the rope reach the man in front
      lanes.push(rows > 1 ? ((row + 0.5) * Pw) / rows : (walkAlongX ? w.z - z0 : w.x - x0));
    });
  } else if (walkers.length) {
    // free walkers go back and forth: one walker per lane, lanes 4.2 apart, so walkers never meet; the rest stand
    const nl = Math.max(1, Math.floor(Pw / 4.2));
    walkers.forEach((w, k) => {
      if (k >= nl) { w.walking = false; return; }
      const perp = nl > 1 ? ((k + 0.5) * Pw) / nl : Pw / 2;
      setAP(w, r() * L, perp); lanes.push(perp);
    });
  }
  // standers: best of several random spots, keeping clear of each other and of the walkers' lanes
  for (const w of who) w.cheer = !w.walking && r() < (spec.cheer ?? 0.15);   // decided first: a cheerer's raised arms tilt ~0.85 ahead / behind him
  const placed: { x: number; z: number; yaw: number; cheer: boolean }[] = [];
  const tries = n > 400 ? 6 : n > 100 ? 24 : 96;          // small crowds can afford a thorough search: nobody stands in anybody
  if (spec.ranks) who.forEach((w, k) => {                           // ranks: cell centres with a little sway, so a small deck never packs people into each other
    const c = Math.min(spec.ranks!, n), rows = Math.ceil(n / c), col = k % c, row = Math.floor(k / c);
    w.x = x0 + (c > 1 ? (col / (c - 1)) * W : W / 2) + (r() - 0.5) * 0.1; w.z = z0 + (rows > 1 ? (row / (rows - 1)) * D : D / 2) + (r() - 0.5) * 0.2; w.yaw = baseYaw + (r() - 0.5) * 0.12;
  });
  else for (const w of who) {
    if (w.walking) continue;
    let best = { x: w.x, z: w.z, score: -1 };
    for (let t = 0; t < tries; t++) {
      const x = t === 0 ? w.x : x0 + r() * W, z = t === 0 ? w.z : z0 + r() * D;
      let score = 99;
      const perp = walkAlongX ? z - z0 : x - x0;
      for (const ln of lanes) score = Math.min(score, Math.abs(perp - ln) / 3.0);
      const c0 = Math.cos(w.yaw), s0 = Math.sin(w.yaw);
      for (const o of placed) {
        // clear in BOTH men's frames: each is 4 wide across his own arms, and the two can face up to 0.5 rad apart
        const dx = o.x - x, dz = o.z - z, lat = Math.abs(dx * c0 - dz * s0), fwd = Math.abs(dx * s0 + dz * c0);
        const c1 = Math.cos(o.yaw), s1 = Math.sin(o.yaw), lat1 = Math.abs(dx * c1 - dz * s1), fwd1 = Math.abs(dx * s1 + dz * c1);
        const deep = w.cheer || o.cheer ? 2.1 : 1.3;
        score = Math.min(score, Math.max(lat / 4.0, fwd / deep), Math.max(lat1 / 4.0, fwd1 / deep));
        if (score < best.score) break;
      }
      if (score > best.score) best = { x, z, score };
      if (score >= 1) break;
    }
    w.x = best.x; w.z = best.z; placed.push({ x: w.x, z: w.z, yaw: w.yaw, cheer: w.cheer });
  }
  if (spec.spots) who.forEach((w, i) => { const q = spec.spots![i % spec.spots!.length]; w.x = q[0]; w.z = q[1]; w.yaw = (q[2] * Math.PI) / 180; });
  const c = new THREE.Color();
  who.forEach((w, i) => {
    const shirt = pal.shirts[Math.floor(r() * pal.shirts.length)], legc = pal.legs[Math.floor(r() * pal.legs.length)];
    torso.setColorAt(i, c.set(shirt)); armL.setColorAt(i, c.set(shirt)); armR.setColorAt(i, c.set(shirt));
    legL.setColorAt(i, c.set(legc)); legR.setColorAt(i, c.set(legc));
    hairs[styleOf(i)].setColorAt(i, c.set((pal.hair ?? HAIRS)[Math.floor(r() * (pal.hair ?? HAIRS).length)]));
  });
  // premium: every member their own garment, sleeve length, second colour, bare hands and shoes
  if (finish.premium) {
    const wd = WARDROBE[spec.palette], pick = <T,>(a: T[], i: number, k: number) => a[Math.floor(hash01(i * 13 + k * 101 + 7, seed) * a.length)], c2 = new THREE.Color(), hsl = { h: 0, s: 0, l: 0 };
    const attrs = [0, 1, 2].map(() => new Float32Array(n * 3)), A = { torso: [new Float32Array(n * 3), attrs[1], attrs[2]], leg: [new Float32Array(n * 3), new Float32Array(n * 3), new Float32Array(n * 3)] };
    who.forEach((w, i) => {
      torso.getColorAt(i, c); c.getHSL(hsl); const l1 = hsl.l;
      let acc = pick(wd.accents, i, 1); for (let t = 2; t < 6; t++) { c2.set(acc).getHSL(hsl); if (Math.abs(hsl.l - l1) > 0.16) break; acc = pick(wd.accents, i, t); }   // a second colour that shows
      c2.set(acc); A.torso[1].set([c2.r, c2.g, c2.b], i * 3); A.torso[0].set([pick(wd.torso, i, 11), pick(wd.sleeves, i, 12), 0.8 + 0.5 * hash01(i * 5 + 3, seed)], i * 3);
      c2.set(SKINS[w.skin]); A.torso[2].set([c2.r, c2.g, c2.b], i * 3);
      const lg = pick(wd.legs, i, 13); if (lg !== 5) c2.set(pick(wd.accents, i, 14)); A.leg[1].set([c2.r, c2.g, c2.b], i * 3); A.leg[0].set([lg, hash01(i, seed), 0.8 + 0.5 * hash01(i * 5 + 4, seed)], i * 3);
      c2.set(pick(wd.shoes, i, 15)); A.leg[2].set([c2.r, c2.g, c2.b], i * 3);
    });
    for (const [im, a, part] of [[torso, A.torso, "front"], [armL, A.torso, "arm"], [armR, A.torso, "arm"], [legL, A.leg, "leg"], [legR, A.leg, "leg"]] as const) {
      ["aPat", "aC2", "aC3"].forEach((name, k) => im.geometry.setAttribute(name, new THREE.InstancedBufferAttribute(a[k], 3)));
      dressCrowd(im.material as THREE.MeshStandardMaterial, part);
    }
  }
  // heads: one instanced mesh per (skin, face), so every member has a drawn face and the group can blink
  const groups = new Map<string, { im: THREE.InstancedMesh; mat: THREE.MeshStandardMaterial; skin: string; face: string; k: number }>();
  const tally = new Map<string, number>();
  for (const w of who) { const key = w.skin + ":" + w.face; w.slot = tally.get(key) ?? 0; tally.set(key, w.slot + 1); }
  let gi = 0;
  for (const [key, count] of tally) {
    const [s, f] = key.split(":").map(Number), mat = new THREE.MeshStandardMaterial({ roughness: 0.7, map: headTexture(SKINS[s], faces[f]) });
    const im = new THREE.InstancedMesh(headGeometry(), mat, count);
    im.castShadow = true; im.frustumCulled = false; g.add(im);
    im.userData.part = "head"; im.userData.members = who.filter((w) => w.skin + ":" + w.face === key).sort((p, q) => p.slot - q.slot).map((w) => w.i);
    groups.set(key, { im, mat, skin: SKINS[s], face: faces[f], k: gi++ });
  }
  // spears: pole + square flag, standing beside the carrier
  const carriers = who.filter((w) => w.spear && !w.walking);
  if (carriers.length) {
    const poles = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.09, 0.09, 8.5, 6).translate(0, 4.25, 0), new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 }), carriers.length);
    const flags = new THREE.InstancedMesh(new THREE.BoxGeometry(1.3, 0.9, 0.05).translate(0.7, 7.7, 0), new THREE.MeshStandardMaterial({ color: pal.flag, roughness: 0.8 }), carriers.length);
    const tips = new THREE.InstancedMesh(new THREE.ConeGeometry(0.2, 0.8, 5).translate(0, 8.9, 0), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }), carriers.length);
    const M = new THREE.Matrix4();
    carriers.forEach((w, k) => {
      M.makeRotationY(w.yaw).setPosition(w.x + Math.cos(w.yaw) * 1.6, 0, w.z - Math.sin(w.yaw) * 1.6);
      poles.setMatrixAt(k, M); flags.setMatrixAt(k, M); tips.setMatrixAt(k, M);
    });
    for (const im of [poles, flags, tips]) { im.castShadow = true; im.frustumCulled = false; im.userData.part = "spear"; im.userData.members = carriers.map((w) => w.i); g.add(im); }
  }

  const base = new THREE.Matrix4(), local = new THREE.Matrix4(), rot = new THREE.Matrix4(), out = new THREE.Matrix4(), tilt = new THREE.Matrix4();
  const put = (im: THREE.InstancedMesh, i: number, x: number, y: number, z: number, rx = 0) => {
    local.makeTranslation(x, y, z);
    if (rx) local.multiply(rot.makeRotationX(rx));
    im.setMatrixAt(i, out.multiplyMatrices(base, local));
  };
  const wrap = (v: number, lo: number, span: number) => lo + ((((v - lo) % span) + span) % span);
  const update = (f: number) => {
    for (const w of who) {
      let up = 0, upR = 0, bob = 0, swing = 0, x = w.x, z = w.z, yaw = w.yaw;
      if (w.walking && spec.march && spec.run) {
        const dist = speed * w.rate * f, ph = (dist / stride + w.phase / 12) * Math.PI * 2;
        x = w.x + Math.sin(w.travel) * dist; z = w.z + Math.cos(w.travel) * dist; yaw = w.travel + 0.07 * Math.sin(f * 0.09 + w.phase);
        swing = Math.sin(ph) * 0.96; bob = 0.22 * Math.abs(Math.cos(ph));
        if (hash01(w.i, seed + 9) < 0.4) { up = 2.6 + 0.35 * Math.sin(ph * 2 + w.phase); upR = 2.6 + 0.35 * Math.cos(ph * 2 + w.phase); }   // hands in the air
        else { up = 0.55 - swing * 0.9; upR = 0.55 + swing * 0.9; }                                                                      // arms pump against the legs
      } else if (w.walking && spec.march) {
        // the team moves as one: same distance for everybody, legs out of step, arms on the rope
        const dist = speed * f;
        x = w.x + Math.sin(w.travel) * dist; z = w.z + Math.cos(w.travel) * dist; yaw = w.travel;
        const ph = (dist / stride + w.phase / 12) * Math.PI * 2;
        swing = Math.sin(ph) * 0.35; bob = 0.05 * Math.abs(Math.sin(ph));
        const hold = ((spec.hold ?? 0) * Math.PI) / 180;
        up = hold ? hold + 0.06 * Math.sin(ph) : -swing * 0.85; upR = hold ? hold - 0.06 * Math.sin(ph) : swing * 0.85;
      } else if (w.walking) {
        const dist = speed * w.rate * f + w.phase * 3;
        // walk to the end of the rectangle, turn round, walk back (no popping from one end to the other)
        const alongX = Math.abs(Math.sin(w.travel)) > Math.abs(Math.cos(w.travel)), L = alongX ? W : D, sign = (alongX ? Math.sin(w.travel) : Math.cos(w.travel)) >= 0 ? 1 : -1;
        const s0 = alongX ? w.x - x0 : w.z - z0, u = wrap(s0 + sign * dist, 0, 2 * L), fwd = u < L, s = fwd ? u : 2 * L - u;
        if (alongX) x = x0 + s; else z = z0 + s;
        yaw = alongX ? (fwd ? Math.PI / 2 : -Math.PI / 2) : fwd ? 0 : Math.PI;
        const ph = (dist / stride) * Math.PI * 2;
        swing = Math.sin(ph) * (spec.run ? 0.96 : 0.61); bob = 0.08 * Math.abs(Math.sin(ph));
        up = spec.run ? -0.7 : -swing * 0.85; upR = spec.run ? -0.7 : swing * 0.85;
      } else if (w.cheer) {
        const t = ((f * w.rate + w.phase) / 12) * Math.PI * 2;
        up = (162 + 12 * Math.sin(t)) * (Math.PI / 180); upR = up * 0.93;
        bob = 0.15 * Math.abs(Math.sin(t));
      } else if (hash01(w.i, seed) < 0.25) up = upR = 0.1; // a few hold their arms slightly forward
      base.makeRotationY(yaw).setPosition(x, bob, z);
      if (w.walking && spec.run) base.multiply(tilt.makeRotationX(spec.march ? 0.24 : 0.42)); // lean into the run
      else if (w.walking && spec.lean) base.multiply(tilt.makeRotationX((spec.lean * Math.PI) / 180));
      put(legL, w.i, 0.5, 2, 0, -swing); put(legR, w.i, -0.5, 2, 0, swing);
      put(torso, w.i, 0, 3, 0); put(hairs[styleOf(w.i)], w.i, 0, 4.72, 0);
      put(armL, w.i, 1, 4, 0, -up); put(armR, w.i, -1, 4, 0, -upR);
      const grp = groups.get(w.skin + ":" + w.face)!;
      put(grp.im, w.slot, 0, 3.96, 0);
    }
    for (const im of [legL, legR, torso, armL, armR, ...hairs]) im.instanceMatrix.needsUpdate = true;
    const k = Math.ceil(f);
    for (const grp of groups.values()) {
      grp.im.instanceMatrix.needsUpdate = true;
      // each face group blinks on its own schedule: 3 frames shut about every 2.5 to 4 seconds
      const period = 75 + Math.floor(hash01(grp.k * 13 + 5, seed) * 45), off = Math.floor(hash01(grp.k * 7 + 1, seed) * period);
      const blink = ((k + off) % period) < 3;
      const map = headTexture(grp.skin, grp.face, blink ? { blink: true } : undefined);
      if (grp.mat.map !== map) { grp.mat.map = map; grp.mat.needsUpdate = true; }
    }
  };
  update(0);
  return { object: g, update };
};
