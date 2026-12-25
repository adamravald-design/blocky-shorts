// The sleeping giant (2026-12-22): a mountain-sized man of rock and grass, half lying against a ridge, with a village on his chest.
//   "giant"     the whole of him. The village stands on the flat top of his chest (y 0, about 30 studs round 0, -6); his face looks at it from headPos.
//     headPos [x, y, z], headTilt degrees back; eyes / mouth / brow / nod: [[f, 0..1], ...] (linear between); gaze: [[f, yaw, pitch], ...] degrees
//     heave { amp, period, phase }: the chest breathes; give the shot the same "heave" and people, houses and crowds ride on it (reel.ts)
//     body: false = only the head (close-ups render faster), seed
//   "gianthand" a stone hand reaching down with finger and thumb: path [[f, x, y, z], ...] = where the finger tips meet, pinch [[f, 0 open..1 shut], ...], yaw
// Pure functions of the frame. Rock below, moss and grass on everything that faces up.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { vfx } from "./index";
import { KIT } from "./kit";
import { rng } from "../core/rng";
import { applySurface } from "../tex/surface";

type V3 = [number, number, number];
export type Heave = { amp?: number; period?: number; phase?: number; keys?: [number, number, number, number][] };
export const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export const keyed = (k: number[][] | undefined, f: number, at = 1, dflt = 0) => {
  if (!k?.length) return dflt; if (f <= k[0][0]) return k[0][at];
  for (let i = 1; i < k.length; i++) if (f <= k[i][0]) return THREE.MathUtils.lerp(k[i - 1][at], k[i][at], smooth(k[i - 1][0], k[i][0], f));
  return k[k.length - 1][at];
};
/** height and tilt (degrees about x and z) of the chest at frame f */
export const heaveAt = (h: Heave | undefined, f: number): V3 => !h ? [0, 0, 0] :
  [(h.amp ?? 0) * Math.sin(2 * Math.PI * (f / (h.period ?? 100) + (h.phase ?? 0))) + keyed(h.keys, f, 1), keyed(h.keys, f, 2), keyed(h.keys, f, 3)];

// value noise in space
const hash = (x: number, y: number, z: number) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
export const noise = (x: number, y: number, z: number) => {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), s = (t: number) => t * t * (3 - 2 * t), u = s(x - i), v = s(y - j), w = s(z - k), L = THREE.MathUtils.lerp;
  return L(L(L(hash(i, j, k), hash(i + 1, j, k), u), L(hash(i, j + 1, k), hash(i + 1, j + 1, k), u), v), L(L(hash(i, j, k + 1), hash(i + 1, j, k + 1), u), L(hash(i, j + 1, k + 1), hash(i + 1, j + 1, k + 1), u), v), w);
};
export const fbm = (x: number, y: number, z: number) => (noise(x, y, z) + 0.5 * noise(x * 2.1, y * 2.1, z * 2.1) + 0.25 * noise(x * 4.3, y * 4.3, z * 4.3)) / 1.75 - 0.5;

const STONE = ["#bcb6a6", "#d8d0bd", "#989383"].map((c) => new THREE.Color(c)), GRASS = ["#7fae48", "#a0c858", "#628c38"].map((c) => new THREE.Color(c)), DARK = new THREE.Color("#2a201c");
export const skin = () => {
  const m = new THREE.MeshStandardMaterial({ roughness: 0.95 });
  applySurface(m, { kind: "grit", tile: 9, color2: "#c4c0b8", strength: 1.1 }, "#ffffff", [9, 9, 9]); m.vertexColors = true; return m;
};
/** colours (rock on the steep parts, grass on what faces up) and flowing texture coordinates for a sculpted mesh */
const paint = (g: THREE.BufferGeometry, green = 0.62, dark?: (i: number) => number) => {
  g.computeVertexNormals(); const P = g.attributes.position, N = g.attributes.normal, col = new Float32Array(P.count * 3), uv = new Float32Array(P.count * 2), c = new THREE.Color(), d = new THREE.Color();
  for (let i = 0; i < P.count; i++) {
    const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = fbm(x * 0.12, y * 0.12, z * 0.12), n2 = noise(x * 0.5, y * 0.5, z * 0.5);
    c.copy(STONE[0]).lerp(n > 0 ? STONE[1] : STONE[2], Math.min(1, Math.abs(n) * 2.6)); const strata = 0.5 + 0.5 * Math.sin(y * 1.1 + n * 9); c.multiplyScalar(0.9 + 0.12 * strata);
    d.copy(GRASS[0]).lerp(n2 > 0.5 ? GRASS[1] : GRASS[2], Math.abs(n2 - 0.5) * 1.6);
    c.lerp(d, smooth(green - 0.16, green + 0.12, N.getY(i) + n * 0.7)); if (dark) c.lerp(DARK, dark(i));
    col.set([c.r, c.g, c.b], i * 3); uv.set([(x + z * 0.62) / 9, (y + z * 0.62) / 9], i * 2);
  }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); return g;
};
/** a rounded block of rock, w x h x d, with bumps; edge: 2 = ball .. 6 = nearly a box */
export const boulder = (w: number, h: number, d: number, edge: number, n: number, bump: number, seed: number) => {
  let g: THREE.BufferGeometry = new THREE.BoxGeometry(2, 2, 2, n, n, n); g.deleteAttribute("uv"); g.deleteAttribute("normal"); g = mergeVertices(g, 1e-4); g.clearGroups();
  const P = g.attributes.position;
  for (let i = 0; i < P.count; i++) {
    const v = new THREE.Vector3().fromBufferAttribute(P, i), k = Math.pow(Math.abs(v.x) ** edge + Math.abs(v.y) ** edge + Math.abs(v.z) ** edge, -1 / edge); v.multiplyScalar(k);
    const s = 1 + (bump * fbm(v.x * 2.2 + seed, v.y * 2.2, v.z * 2.2 + seed * 3)); P.setXYZ(i, (v.x * w * s) / 2, (v.y * h * s) / 2, (v.z * d * s) / 2);
  }
  return g;
};
export const shade = <T extends THREE.Mesh>(m: T): T => { m.castShadow = m.receiveShadow = true; m.userData.part = true; return m; };
const treeAt = (parent: THREE.Object3D, p: V3, R: number, H: number, form: string | undefined, seed: number, count: number, tilt = 0) => {
  const b = KIT.tree({ size: [R, H, R], form, seed, count, leaf: H * 0.035, colors: form === "pine" ? ["#2f5a34", "#3f6e3c", "#26492c", "#4f7f42"] : ["#5c8a3a", "#74a048", "#8bb258", "#466e2e"] });
  const m = shade(new THREE.Mesh(b.geo, b.mat)); if (b.extra) m.add(...b.extra); m.position.set(...p); m.rotation.z = tilt; parent.add(m); return m;
};

export const HEAD = { w: 48, h: 54, d: 40, eyeX: 10.6, eyeY: 5.2, eyeR: 5.6 };
function buildHead(p: Record<string, any>) {
  const { w: W, h: H, d: D, eyeX, eyeY, eyeR } = HEAD, head = new THREE.Group(), N = 96, base = boulder(W, H, D, 3.6, N, 0.05, 3), P0 = base.attributes.position, n = P0.count;
  // what the face looks like at a point (x, y) of its front: how far the rock stands out; open = 0..1 mouth
  const G = (x: number, y: number, sx: number, sy: number) => Math.exp(-((x / sx) ** 2) - (y / sy) ** 2);
  const front = (x: number, y: number, o: number) => {
    const ax = Math.abs(x), my = -14.2 - 1.6 * o, half = 0.75 + 3.6 * o, wide = 10.5 - 1.5 * o, lip = Math.max(0, 1 - (x / (wide + 1)) ** 2), curve = my + 0.9 * (x / wide) ** 2;
    let z = 3.4 * smooth(3.2, 5.2, y - eyeY - 0.1 * ax) * smooth(12.5, 8.5, y - eyeY) * smooth(21, 16, ax);                           // the brow ridge
    z -= 5.6 * G(ax - eyeX, y - eyeY, 6.6, 5.6);                                                                                        // eye sockets
    z += 8.6 * smooth(5.4, 2.2, ax - 0.16 * (4 - y)) * smooth(9, -4, y) * smooth(-9.4, -7.0, y) + 2.4 * G(ax - 4.6, y + 6.2, 2.4, 2.2); // nose and nostril wings
    z -= 2.8 * G(ax - 2.7, y + 8.6, 1.4, 0.9);
    z += 3.4 * G(ax - 14.5, y + 4.6, 5.4, 5.2) - 1.6 * G(ax - 13.4, y + 13, 3, 6);                                                      // cheeks, the folds beside the mouth
    z += lip * (2.5 * G(0, y - curve - half - 1.5, 1, 1.7) + 2.9 * G(0, y - curve + half + 1.7, 1, 2.0));                              // lips
    const inside = smooth(wide, wide - 1.6, ax) * smooth(half + 0.4, half - 0.35, Math.abs(y - curve)); z -= inside * (2.2 + 6.5 * o);
    z += 4.2 * G(x, y + 22.4 + 2.6 * o, 8, 3.6);                                                                                        // chin
    return { z, inside };
  };
  const shape = (o: number) => {
    const a = new Float32Array(n * 3), ink = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const x = P0.getX(i), y = P0.getY(i), z = P0.getZ(i), f = smooth(0.12, 0.62, z / (D / 2)), q = front(x, y, o), jaw = o * 3.4 * smooth(-15.5, -20, y);
      const r = f * 0.9 * fbm(x * 0.3, y * 0.3, z * 0.3) * 2.2 + (1 - f) * 3 * fbm(x * 0.16 + 5, y * 0.16, z * 0.16);
      a.set([x * (1 - 0.13 * smooth(-10, -27, y)) + r * 0.3, y - jaw, z + f * q.z + r], i * 3); ink[i] = f * q.inside;
    }
    return { a, ink };
  };
  // "puff" 0..1: he holds his breath, both cheeks blown up like balloons and the lips pressed together
  const BL = (x: number, y: number, f: number): V3 => {
    const ax = Math.abs(x), k = f * G(ax - 16.5, y + 8.5, 6.8, 7.6), lipBand = f * Math.exp(-(((y + 14.4) / 4.4) ** 2)) * smooth(13.5, 9.5, ax);
    return [Math.sign(x) * 5.2 * k - x * 0.52 * lipBand, 0.8 * k - 2.6 * lipBand * Math.min(1, (x / 9) ** 2), 10.5 * k + 3.4 * f * G(x, y + 14.2, 4.6, 2.6)];
  };
  const blow = new Float32Array(n * 3);
  if (p.puff) for (let i = 0; i < n; i++) blow.set(BL(P0.getX(i), P0.getY(i), smooth(-0.1, 0.5, P0.getZ(i) / (D / 2))), i * 3);
  const shut = shape(0), wideOpen = shape(1), geo = base.clone(), pos = new THREE.BufferAttribute(shut.a.slice(), 3); geo.setAttribute("position", pos);
  paint(geo, 0.66, (i) => shut.ink[i] * 0.75); const colShut = (geo.attributes.color.array as Float32Array).slice();
  const g2 = base.clone(); g2.setAttribute("position", new THREE.BufferAttribute(wideOpen.a, 3)); paint(g2, 0.66, (i) => wideOpen.ink[i]); const colOpen = g2.attributes.color.array as Float32Array;
  const face = shade(new THREE.Mesh(geo, skin())); head.add(face);
  // the surface height of the closed face at (x, y): things that grow on it
  const zAt = (x: number, y: number) => (D / 2) * Math.pow(Math.max(0, 1 - Math.abs((2 * x) / W) ** 3.6 - Math.abs((2 * y) / H) ** 3.6), 1 / 3.6) + front(x, y, 0).z;

  // eyes: amber lamps under rock lids
  const eyes: { ball: THREE.Group; up: THREE.Group; low: THREE.Group; glow: THREE.MeshStandardMaterial }[] = [];
  for (const sx of [-1, 1]) {
    const c = new THREE.Vector3(sx * eyeX, eyeY, zAt(sx * eyeX, eyeY) - eyeR + 4.4), ball = new THREE.Group(); ball.position.copy(c);
    const lens = (r: number, a: number, m: THREE.Material) => { const q = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 20, 0, Math.PI * 2, 0, a), m); q.rotation.x = Math.PI / 2; q.userData.part = true; return q; };
    const glow = new THREE.MeshStandardMaterial({ color: "#ffb020", emissive: new THREE.Color("#ff9a10"), emissiveIntensity: 0.8, roughness: 0.35 });
    ball.add(lens(eyeR, Math.PI, new THREE.MeshStandardMaterial({ color: "#f6ecd0", emissive: new THREE.Color("#ffdf98"), emissiveIntensity: 0.22, roughness: 0.3 })), lens(eyeR * 1.012, 0.66, new THREE.MeshStandardMaterial({ color: "#7a3c08", roughness: 0.4 })),
      lens(eyeR * 1.02, 0.6, glow), lens(eyeR * 1.03, 0.29, new THREE.MeshStandardMaterial({ color: "#120a06", roughness: 0.15 })));
    const spark = new THREE.Mesh(new THREE.SphereGeometry(eyeR * 0.1, 16, 12), new THREE.MeshBasicMaterial({ color: "#ffffff" })); spark.position.set(-1.35, 1.7, eyeR * 0.98); ball.add(spark);
    const lid = (low: boolean) => {
      let g: THREE.BufferGeometry = new THREE.SphereGeometry(eyeR * 1.09, 64, 26, 0, Math.PI * 2, 0, Math.PI / 2); g.deleteAttribute("uv"); g.deleteAttribute("normal"); g = mergeVertices(g, 1e-3);
      const P = g.attributes.position; for (let i = 0; i < P.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(P, i), e = v.y < 0.6 ? 1.035 : 1; v.multiplyScalar(e + 0.05 * fbm(v.x * 0.6, v.y * 0.6, v.z * 0.6 + sx)); P.setXYZ(i, v.x, low ? -v.y : v.y, v.z); }
      if (low) { const ix = g.index!.array as Uint16Array; for (let i = 0; i < ix.length; i += 3) [ix[i], ix[i + 1]] = [ix[i + 1], ix[i]]; }
      paint(g, 2); const m = skin(); m.side = THREE.DoubleSide; const h = new THREE.Group(); h.add(shade(new THREE.Mesh(g, m))); h.position.copy(c); return h;
    };
    const up = lid(false), low = lid(true); head.add(ball, up, low); eyes.push({ ball, up, low, glow });
  }
  // eyebrows of pines, a forest for hair, moss under the chin
  const r = rng((p.seed ?? 1) * 97 + 5), brows: { m: THREE.Mesh; y: number }[] = [];
  for (const sx of [-1, 1]) for (let k = 0; k < 9; k++) {
    const x = 3.6 + k * 1.75, y = eyeY + 5.7 + 1.5 * Math.sin((k / 8) * Math.PI * 0.8) - k * 0.1, m = treeAt(head, [sx * x, y - 0.7, zAt(sx * x, y) - 0.9], 2.5, 4.4 + r() * 1.0, undefined, 20 + k + (sx > 0 ? 10 : 0), 900, -sx * (0.1 + 0.05 * k)); m.rotation.x = 0.35; brows.push({ m, y });
  }
  for (let k = 0; k < 26; k++) {
    const x = (r() - 0.5) * W * 0.86, z = (r() - 0.86) * D * 0.6, y = (H / 2) * Math.pow(Math.max(0.05, 1 - Math.abs((2 * x) / W) ** 3.6 - Math.abs((2 * z) / D) ** 3.6), 1 / 3.6) - 0.8, pine = r() < 0.55;
    treeAt(head, [x, y, z], pine ? 2.8 : 3.4, pine ? 9 + r() * 4 : 7 + r() * 3, pine ? "pine" : undefined, 40 + k, pine ? 320 : 700);
  }
  const beard: { m: THREE.Matrix4; c: THREE.Color }[] = [], q = new THREE.Quaternion(), e = new THREE.Euler();
  for (let k = 0; k < 1500; k++) {
    const x = (r() - 0.5) * 36, t = Math.abs(x) / 18, y = -21 - 5 * r() + 13 * t * t * (0.75 + 0.5 * r()); if (Math.abs(x) < 9 && y > -20) continue;
    const L = 1.6 + 2.6 * r(); beard.push({ m: new THREE.Matrix4().compose(new THREE.Vector3(x, y, zAt(x, Math.max(-25.5, y)) + 0.2 - Math.max(0, -25.5 - y)), q.setFromEuler(e.set(0.3 * r(), r() * 3, 0.4 * (r() - 0.5))).clone(), new THREE.Vector3(0.7, L, 0.7)), c: GRASS[Math.floor(r() * 3)].clone().multiplyScalar(0.75 + 0.35 * r()) });
  }
  const bg = new THREE.ConeGeometry(0.62, 1.4, 5).rotateX(Math.PI).translate(0, -0.5, 0), im = new THREE.InstancedMesh(bg, new THREE.MeshStandardMaterial({ roughness: 1 }), beard.length); beard.forEach((b, i) => { im.setMatrixAt(i, b.m); im.setColorAt(i, b.c); });
  im.castShadow = im.receiveShadow = true; im.userData.decor = true; im.frustumCulled = false; const chin = new THREE.Group(); chin.add(im); head.add(chin);
  for (const sx of [-1, 1]) { const ear = shade(new THREE.Mesh(paint(boulder(7, 15, 10, 2.6, 14, 0.12, 8 + sx), 0.6), skin())); ear.position.set(sx * (W / 2 + 0.8), 0, -1); ear.rotation.set(0, sx * 0.35, sx * -0.1); head.add(ear); }

  let was = -1, wasB = -1; const col = geo.attributes.color as THREE.BufferAttribute;
  const update = (f: number) => {
    const o = keyed(p.mouth, f), lid = keyed(p.eyes, f), b = keyed(p.brow, f), yaw = keyed(p.gaze, f, 1), pitch = keyed(p.gaze, f, 2), R = THREE.MathUtils.degToRad;
    const bl = p.puff ? keyed(p.puff, f) : 0;
    if (o !== was || bl !== wasB) {
      was = o; wasB = bl; const A = pos.array as Float32Array, C = col.array as Float32Array; for (let i = 0; i < A.length; i++) { A[i] = shut.a[i] + (wideOpen.a[i] - shut.a[i]) * o + blow[i] * bl; C[i] = colShut[i] + (colOpen[i] - colShut[i]) * o; }
      pos.needsUpdate = col.needsUpdate = true; geo.computeVertexNormals(); chin.position.y = -3.4 * o;
      if (p.puff) { const mm = new THREE.Matrix4(), t = new THREE.Vector3(); beard.forEach((b, i) => { mm.copy(b.m); t.setFromMatrixPosition(b.m); const d = BL(t.x, t.y, bl); t.x += d[0]; t.y += d[1]; t.z += d[2]; mm.setPosition(t); im.setMatrixAt(i, mm); }); im.instanceMatrix.needsUpdate = true; }
    }
    for (const x of eyes) { x.up.rotation.x = -R(THREE.MathUtils.lerp(-24, 30, lid)); x.low.rotation.x = -R(THREE.MathUtils.lerp(-24, -44, lid)); x.ball.rotation.set(R(pitch), R(yaw), 0, "YXZ"); x.ball.visible = lid > 0.02; x.glow.emissiveIntensity = 0.55 + 0.5 * lid; }
    for (const x of brows) x.m.position.y = x.y + 2.2 * b;
    head.rotation.set(R(-(p.headTilt ?? 6) + keyed(p.nod, f)), R(keyed(p.turn, f)), 0);
    const h = heaveAt(p.heave, f)[0]; const hp = (p.headPos ?? [0, 21, -84]) as V3; head.position.set(hp[0], hp[1] + h * 0.35 + keyed(p.lift, f), hp[2] + keyed(p.lean, f));
  };
  return { head, update };
}

// his body as ground: flat on the chest where the village is, falling away to the valley floor all round
const FLOOR = -46;
export const bodyHeight = (x: number, z: number) => {
  const ax = Math.abs(x), n = fbm(x * 0.045, 2, z * 0.045), fine = fbm(x * 0.17, 7, z * 0.17);
  const chest = Math.pow(Math.max(0, 1 - Math.pow(ax / 72, 3.4) - Math.pow(Math.abs(z + 8) / 74, 3.6)), 0.55), flat = smooth(1, 0.72, Math.hypot(x / 40, (z + 8) / 46));
  let h = FLOOR + 46 * Math.min(1, chest * 1.06);
  h = Math.max(h, FLOOR + 40 * Math.sqrt(Math.max(0, 1 - ((ax - 52) / 26) ** 2)) * smooth(-96, -80, z) * smooth(-16, -46, z) + 14 * smooth(40, 56, ax) * smooth(-34, -52, z) * smooth(78, 60, ax));     // shoulders
  h = Math.max(h, FLOOR + (33 + 9 * Math.exp(-(((z - 128) / 22) ** 2))) * Math.sqrt(Math.max(0, 1 - ((ax - 21) / 20) ** 2)) * smooth(40, 58, z) * smooth(214, 190, z));                                 // legs, knees up a little
  h = Math.max(h, FLOOR + 48 * Math.sqrt(Math.max(0, 1 - ((ax - 21) / 13) ** 2)) * Math.sqrt(Math.max(0, 1 - ((z - 206) / 13) ** 2)));                                                                    // feet
  h += (1 - flat) * (n * 9 + fine * 2.4) * smooth(FLOOR, FLOOR + 6, h);
  return THREE.MathUtils.lerp(h, 0, flat) + smooth(-58, -72, z) * smooth(20, 10, ax) * -8;
};
const rides = (x: number, z: number, h: number) => smooth(FLOOR + 4, -4, h) * smooth(96, 60, z) * smooth(-74, -50, z);   // how much of the breath a point of the body takes

vfx.add("giant", (p) => {
  const g = new THREE.Group(), H = buildHead(p); g.add(H.head); const moves: ((f: number) => void)[] = [H.update];
  if (p.body !== false) {
    const nx = 150, nz = 230, X = 210, Z0 = -112, Z1 = 236, geo = new THREE.PlaneGeometry(X, Z1 - Z0, nx, nz).rotateX(-Math.PI / 2).translate(0, 0, (Z0 + Z1) / 2), P = geo.attributes.position, w = new Float32Array(P.count);
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), h = bodyHeight(x, z); P.setY(i, h - 0.02); w[i] = rides(x, z, h); }
    geo.clearGroups(); paint(geo, 0.7); const rest = (P.array as Float32Array).slice(), mesh = shade(new THREE.Mesh(geo, skin())); mesh.castShadow = false; mesh.frustumCulled = false; g.add(mesh);
    // woods on his sides, belly and legs
    const r = rng(77), spots: V3[] = [], q = new THREE.Quaternion(), dummy = new THREE.Vector3(), c = new THREE.Color();
    for (let k = 0; k < 9000 && spots.length < 900; k++) { const x = (r() - 0.5) * 196, z = -90 + r() * 310, h = bodyHeight(x, z); if (h > FLOOR + 5 && Math.hypot(x / 44, (z + 8) / 50) > 1 && !(Math.abs(x) < 16 && z < -48) && Math.abs(bodyHeight(x + 1, z) - h) + Math.abs(bodyHeight(x, z + 1) - h) < 2.6) spots.push([x, h, z]); }
    const tiers = [[1.7, 3.4, 1.9], [1.35, 3.0, 3.5], [0.95, 2.7, 5.0]].map(([R, L, y]) => new THREE.ConeGeometry(R, L, 9).translate(0, y, 0)), wood = new THREE.CylinderGeometry(0.22, 0.32, 1.6, 6).translate(0, 0.6, 0);
    const mk = (gg: THREE.BufferGeometry, tone: (k: number) => THREE.Color) => { const im = new THREE.InstancedMesh(gg, new THREE.MeshStandardMaterial({ roughness: 1 }), spots.length); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; im.userData.decor = true; spots.forEach((_, k) => im.setColorAt(k, tone(k))); g.add(im); return im; };
    const pines = [...tiers.map((t, j) => mk(t, (k) => c.set(["#2f5a34", "#3f6e3c", "#4f7f42", "#5c8a3a"][k % 4]).multiplyScalar(0.86 + 0.12 * j).clone())), mk(wood, () => new THREE.Color("#5a3c28"))], size = spots.map(() => 0.8 + r() * 0.9), m4 = new THREE.Matrix4();
    // arms along his sides, hands folded over his belly
    const limb = (a: V3, b: V3, t: number, s: number) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), L = A.distanceTo(B) + t * 0.8, m = shade(new THREE.Mesh(boulder(t, L, t * 0.92, 2.7, 26, 0.12, s), skin())); m.position.copy(A).add(B).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.sub(A).normalize()); m.updateMatrix(); m.geometry.applyMatrix4(m.matrix); m.position.set(0, 0, 0); m.quaternion.identity(); paint(m.geometry, 0.6); g.add(m); return m; };
    const arms = [-1, 1].flatMap((s) => [limb([s * 66, -12, -44], [s * 74, -27, 22], 23, 4 + s), limb([s * 74, -27, 24], [s * 25, -9, 62], 18, 9 + s), limb([s * 25, -8, 62], [s * 10, -6, 65], 15, 14 + s), ...[0, 1, 2, 3].map((k) => limb([s * (12 - k), -4 - k * 3.4, 58 + k * 4.6], [s * -4, -5 - k * 3.6, 60 + k * 4.8], 4.6, 20 + k + s * 7))]);
    let last = ""; moves.push((f) => {
      const [y, rx, rz] = heaveAt(p.heave, f), key = `${y.toFixed(3)},${rx},${rz}`; if (key === last) return; last = key; const A = P.array as Float32Array, a = Math.tan(THREE.MathUtils.degToRad(rx)), b = Math.tan(THREE.MathUtils.degToRad(rz)), lift = (x: number, z: number, k: number) => k * (y - z * a + x * b);
      for (let i = 0; i < w.length; i++) A[i * 3 + 1] = rest[i * 3 + 1] + (w[i] ? lift(rest[i * 3], rest[i * 3 + 2], w[i]) : 0); P.needsUpdate = true;
      spots.forEach(([x, h, z], k) => { m4.compose(dummy.set(x, h - 0.2 + lift(x, z, rides(x, z, h)), z), q, new THREE.Vector3(size[k], size[k], size[k])); pines.forEach((t) => t.setMatrixAt(k, m4)); }); pines.forEach((t) => (t.instanceMatrix.needsUpdate = true));
      arms.forEach((m) => (m.position.y = y * 0.7));
    });
    // the ridge he leans against
    const ridge = KIT.hills({ size: [420, 62, 120], color: "#6b7f52", color2: "#8f8f7e", seed: 6 }), back = shade(new THREE.Mesh(ridge.geo, ridge.mat)); back.castShadow = false; back.position.set(0, FLOOR, -142); g.add(back);
  }
  const update = (f: number) => moves.forEach((m) => m(f)); update(0);
  return { object: g, update };
});

vfx.add("gianthand", (p) => {
  const g = new THREE.Group(), S = p.size ?? 1, part = (w: number, h: number, d: number, s: number, e = 2.8) => shade(new THREE.Mesh(paint(boulder(w * S, h * S, d * S, e, 22, 0.09, s), 0.72), skin()));
  const seg = (parent: THREE.Object3D, t: number, L: number, s: number, at: V3) => { const j = new THREE.Group(); j.position.set(at[0] * S, at[1] * S, at[2] * S); const m = part(t, L + t * 0.55, t, s); m.position.y = (-L / 2) * S; j.add(m); parent.add(j); return j; };
  // everything hangs from the knuckles; the tips of finger and thumb meet at the origin
  const finger = seg(g, 4.4, 8, 1, [-2.2, 15.6, 0]), f2 = seg(finger, 3.8, 6.4, 2, [0, -8, 0]), thumb = seg(g, 4.8, 7, 3, [5.6, 13.4, 0.6]), t2 = seg(thumb, 4.1, 6.2, 4, [0, -7, 0]);
  const nails = [f2, t2].map((j, i) => { const n = shade(new THREE.Mesh(new THREE.SphereGeometry(1, 24, 14).scale((i ? 1.25 : 1.15) * S, 1.5 * S, 0.5 * S), new THREE.MeshStandardMaterial({ color: "#c9c2ae", roughness: 0.5 }))); n.position.set((i ? 0.3 : -0.2) * S, (i ? -5.2 : -5.6) * S, 1.78 * S); j.add(n); return n; }); void nails;
  const curled = [0, 1, 2].map((k) => { const a = seg(g, 4.3 - k * 0.2, 7.4 - k * 0.6, 6 + k, [-3.0 + k * 0.5, 16.2 - k * 0.2, -4.4 - k * 4.3]), b = seg(a, 3.8 - k * 0.2, 5, 9 + k, [0, -7.4 + k * 0.6, 0]); a.rotation.z = -0.35 - 0.1 * k; b.rotation.z = 1.5; return a; }); void curled;
  const palm = part(13, 12, 18, 12, 3.4); palm.position.set(1.6 * S, 20 * S, -6 * S); g.add(palm); const wrist = part(12, 46, 13, 15, 2.8); wrist.position.set(3 * S, 44 * S, -14 * S); wrist.rotation.x = -0.28; g.add(wrist);
  g.traverse((o) => { o.userData.giantPart = true; });
  const update = (f: number) => {
    const o = 1 - keyed(p.pinch, f, 1, 1), hinge = 0.36 * o; g.position.set(keyed(p.path, f, 1), keyed(p.path, f, 2), keyed(p.path, f, 3)); g.rotation.y = THREE.MathUtils.degToRad(p.yaw ?? 0);
    // closed: the pads press together; open: mostly the thumb swings out
    finger.rotation.z = -0.16 - hinge * 0.22; f2.rotation.z = 0.5 + hinge * 0.05; thumb.rotation.z = 0.04 + hinge * 1.1; t2.rotation.z = -0.75 + hinge * 0.2;
  };
  update(0); return { object: g, update };
});
