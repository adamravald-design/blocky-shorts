// The truck that hits something that does not move (2026-12-25, "strong"). The metal really bends: every point of the nose is pushed back by the thing in
// front of it, frame by frame, the hood folds up, the tail lifts and slams down, wheels lock, dust, steam, a hubcap rolls away, the road cracks.
//   "truck"  hit (local frame of the contact), speed (studs a frame), z (where the bumper meets the thing), x, half (half width of the thing), crush (studs), lift (degrees)
// Python twin of the motion for the driver: TRUCK_AT in projects/strong/_shots.py. Pure function of the frame. s = studs behind the bumper, +z = driving direction.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { rng } from "../core/rng";
import { billow, vfx } from "./index";
import { noise, shade, smooth } from "./giant";

const L = 5.6, PY = 1.35, PS = 3.3;                                       // nose length; the front axle (height, studs behind the bumper)
export const crushAt = (t: number, v: number, D: number) => t <= 0 ? 0 : D * (1 - Math.exp((-t * v) / D));
export const liftAt = (t: number, A: number) => t <= 1 ? 0 : t < 21 ? A * Math.sin((Math.PI * (t - 1)) / 20) : t < 29 ? 0.17 * A * Math.sin((Math.PI * (t - 21)) / 8) : 0;
const line = (n: number, w: number, r: number) => { const a = [0, r * 0.3, r], m = n - 4; for (let i = 1; i < m; i++) a.push(r + ((w - 2 * r) * i) / m); return [...a, w - r, w - r * 0.3, w].map((x) => x - w / 2); };
/** a rounded box with a fine welded grid, so it can bend */
const sheet = (w: number, h: number, d: number, r: number, nx: number, ny: number, nz: number) => {
  const g = new THREE.BoxGeometry(w, h, d, nx, ny, nz), P = g.attributes.position, X = line(nx, w, r), Y = line(ny, h, r), Z = line(nz, d, r), q = new THREE.Vector3(), c = new THREE.Vector3();
  for (let i = 0; i < P.count; i++) {
    q.set(X[Math.round((P.getX(i) / w + 0.5) * nx)], Y[Math.round((P.getY(i) / h + 0.5) * ny)], Z[Math.round((P.getZ(i) / d + 0.5) * nz)]);
    c.set(THREE.MathUtils.clamp(q.x, r - w / 2, w / 2 - r), THREE.MathUtils.clamp(q.y, r - h / 2, h / 2 - r), THREE.MathUtils.clamp(q.z, r - d / 2, d / 2 - r));
    q.sub(c).normalize().multiplyScalar(r).add(c); P.setXYZ(i, q.x, q.y, q.z);
  }
  g.deleteAttribute("uv"); g.deleteAttribute("normal"); const m = mergeVertices(g, 1e-4); m.computeVertexNormals(); return m;
};

vfx.add("truck", (p, seed) => {
  const H = p.hit ?? 12, V = p.speed ?? 1.7, D = p.crush ?? 3.7, A = p.lift ?? 12, zc = p.z ?? -0.7, x0 = p.x ?? 0, half = p.half ?? 1.9, r = rng(seed);
  const g = new THREE.Group(), car = new THREE.Group(); g.add(car);
  const mat = (color: string, metalness = 0, roughness = 0.5, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color, metalness, roughness, ...o });
  const blue = mat(p.color ?? "#2f86d0", 0.35, 0.3), deep = mat(p.color2 ?? "#1f62a4", 0.35, 0.3), chrome = mat("#dfe3ea", 0.9, 0.2), dark = mat("#22252e", 0.2, 0.6), rubber = mat("#1f2128", 0, 0.9), white = mat("#fbf6ea", 0, 0.5), orange = mat("#e8602a", 0, 0.5), inside = mat("#5a6474", 0, 0.8);
  const lampL = mat("#fff6d8", 0, 0.3, { emissive: new THREE.Color("#ffe9b0"), emissiveIntensity: 1.6 }), lampR = lampL.clone();
  const put = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, s: number, to: THREE.Object3D = car) => { const q = shade(new THREE.Mesh(geo, m)); q.position.set(x, y - PY, PS - s); q.frustumCulled = false; to.add(q); return q; };
  const box = (x: number, y: number, s: number, w: number, h: number, d: number, m: THREE.Material, e = 0.12) => put(sheet(w, h, d, Math.min(e, 0.45 * Math.min(w, h, d)), 6, 6, 6), m, x, y, s);

  // ---- the nose: bends
  const wrap = (x: number) => 1.25 * Math.max(0, Math.abs(x) - half) + 0.1 * Math.max(0, Math.abs(x) - 0.4);
  const bend = (x: number, y: number, s: number, C: number): [number, number, number] => {
    const d = Math.max(0, C - wrap(x)); if (d <= 0) return [x, y, s];
    const u = Math.min(1, Math.max(0, s / L)), w = Math.pow(1 - u, 1.15), fold = (1 - Math.abs(2 * u - 0.9)) * d, up = smooth(3.4, 4.8, y), n = 0.095 * d * Math.min(1, 4 * (1 - u));
    return [x + Math.sign(x) * smooth(0.5, 3, Math.abs(x)) * 0.13 * Math.max(0, fold) + n * noise(x * 1.3 + 7, y * 1.3, s * 1.3),
      y + up * 0.44 * Math.max(0, fold) * (1 - 0.12 * Math.abs(x)) - (1 - up) * 0.1 * d * w + n * noise(x * 1.3, 5, s * 1.3), s + d * w + n * noise(x * 1.3, y * 1.3, s * 1.3 + 9)];
  };
  type Bent = { m: THREE.Mesh; rest: Float32Array; x: number; y: number; s: number }; const bents: Bent[] = [], rigid: { m: THREE.Object3D; x: number; y: number; s: number }[] = [];
  const metal = (x: number, y: number, s: number, w: number, h: number, d: number, m: THREE.Material, n: [number, number, number], e = 0.14) => { const q = put(sheet(w, h, d, Math.min(e, 0.45 * Math.min(w, h, d)), ...n), m, 0, PY, PS); q.position.set(0, 0, 0); bents.push({ m: q, rest: Float32Array.from(q.geometry.attributes.position.array), x, y, s }); };
  metal(0, 2.98, 2.85, 7.5, 2.56, 5.3, blue, [30, 12, 20], 0.3);
  metal(0, 4.78, 2.75, 7.2, 0.42, 5.4, deep, [30, 6, 20], 0.16);
  metal(0, 1.45, 0.1, 8.3, 0.85, 0.7, chrome, [34, 7, 7], 0.2);
  metal(0, 3.15, 0.18, 4.3, 1.6, 0.22, dark, [22, 8, 6], 0.08);
  for (let k = 0; k < 4; k++) metal(0, 2.6 + k * 0.37, 0.04, 4.1, 0.13, 0.14, chrome, [22, 6, 6], 0.05);
  const lamp = (x: number, m: THREE.Material) => { const h = new THREE.Group(); car.add(h); for (const [R, d, z, q] of [[0.74, 0.34, 0, chrome], [0.58, 0.2, 0.14, m]] as const) { const c = shade(new THREE.Mesh(new THREE.CylinderGeometry(R, R, d, 36).rotateX(Math.PI / 2), q)); c.position.z = z; h.add(c); } rigid.push({ m: h, x, y: 3.2, s: 0.12 }); };
  lamp(-2.9, lampL); lamp(2.9, lampR);

  // ---- the cab and the load: stiff
  box(0, 3.2, 7.1, 7.4, 3.3, 3.7, blue, 0.2); box(0, 8.35, 7.0, 7.6, 0.6, 4.0, blue, 0.2); box(0, 6.5, 8.8, 7.0, 3.6, 0.3, inside); box(0, 5.05, 5.85, 6.8, 0.5, 0.9, dark);
  for (const s of [-1, 1]) { box(s * 3.5, 6.6, 5.55, 0.42, 3.6, 0.42, blue); box(s * 3.5, 6.6, 8.7, 0.42, 3.6, 0.5, blue); box(s * 4.55, 6.4, 5.4, 0.28, 1.5, 0.85, dark); box(s * 4.05, 6.4, 5.5, 0.9, 0.14, 0.14, dark); }
  const wheelRing = put(new THREE.TorusGeometry(0.72, 0.1, 10, 28), dark, p.driverX ?? 1.6, 5.75, 6.0); wheelRing.rotation.x = -0.9;
  const glass = put(new THREE.BoxGeometry(6.7, 3.2, 0.06), mat("#cfeaf6", 0, 0.05, { transparent: true, opacity: 0.2, depthWrite: false }), 0, 6.6, 5.5); glass.castShadow = false;
  box(0, 7.1, 14.2, 8.6, 10.2, 10.4, white, 0.2); box(0, 12.35, 14.2, 9.0, 0.5, 10.8, orange, 0.16); box(0, 9.9, 9.0, 8.62, 0.7, 0.14, orange, 0.05); box(0, 1.6, 12.4, 6.4, 0.8, 13, dark);
  // ---- wheels turn, then lock
  const wheels = [[-1, 3.3], [1, 3.3], [-1, 15.8], [1, 15.8]].map(([sx, s]) => {
    const w = new THREE.Group(); w.rotation.order = "YXZ"; w.position.set(sx * 3.55, 0, PS - s); car.add(w);
    const add = (geo: THREE.BufferGeometry, m: THREE.Material, x = 0) => { const q = shade(new THREE.Mesh(geo.rotateZ(Math.PI / 2), m)); q.position.x = x * sx; w.add(q); return q; };
    add(new THREE.CylinderGeometry(1.35, 1.35, 1.0, 44), rubber); add(new THREE.CylinderGeometry(0.75, 0.75, 0.12, 32), dark, 0.5);
    for (let k = 0; k < 5; k++) { const q = shade(new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.55, 0.2), chrome)); const a = (k / 5) * 6.283; q.position.set(sx * 0.56, Math.cos(a) * 0.4, Math.sin(a) * 0.4); q.rotation.x = a; w.add(q); } return w;
  });
  // ---- a hubcap jumps off and rolls away towards the viewer, wobbles and lies down
  const cap = shade(new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.62, 0.16, 36).rotateZ(Math.PI / 2), mat("#c4c9d2", 0.7, 0.48))); cap.rotation.order = "YZX"; g.add(cap);
  // ---- dust from the hit and steam from the engine
  const puffs = Array.from({ length: 34 }, (_, k) => {
    const steam = k >= 18, m = new THREE.SpriteMaterial({ map: billow(k), color: steam ? "#f4f6fa" : "#cfc8bc", transparent: true, depthWrite: false, opacity: 0, rotation: k * 2.4 }), q = new THREE.Sprite(m); g.add(q);
    const a = r() * 6.283, sx = k % 2 ? 1 : -1; return { q, m, steam, at: steam ? 5 + (k - 18) * 3.1 : r() * 1.5, life: steam ? 30 + r() * 14 : 20 + r() * 12, x: steam ? sx * (1.6 + r() * 1.8) : sx * (2.2 + r() * 1.6), y: steam ? 4.6 : 0.5 + r() * 1.2, z: steam ? -2.6 + r() * 0.8 : 0.2 - r() * 2.5, dx: steam ? sx * (0.6 + r()) : sx * (2.2 + r() * 3), dy: steam ? 5 + r() * 3 : 0.6 + r() * 1.6, dz: steam ? 0 : Math.sin(a) * 2, R: steam ? 3.0 + r() : 2.6 + r() * 1.6 };
  });
  // ---- the road gives way under the feet: cracks run out, slabs tip up
  const crackM = mat("#0d0f15", 0, 1), slabM = mat("#3a3e4c", 0, 0.9), cracks: { m: THREE.Mesh; a: number }[] = [], slabs: { m: THREE.Mesh; h: number; tilt: number; a: number }[] = [];
  for (let k = 0; k < 11; k++) { let a = (k / 11) * 6.283 + r() * 0.3, x = x0 + Math.sin(a) * 1.5, z = 0.1 + Math.cos(a) * 1.0; for (let j = 0; j < 4; j++) { const l = 0.9 + r() * 0.9, b = a + (r() - 0.5) * 1.1, m = shade(new THREE.Mesh(new THREE.BoxGeometry(0.2 * (1 - j * 0.2), 0.03, l), crackM)); m.castShadow = false; m.position.set(x + (Math.sin(b) * l) / 2, 0.1, z + (Math.cos(b) * l) / 2); m.rotation.y = b; x += Math.sin(b) * l; z += Math.cos(b) * l; g.add(m); cracks.push({ m, a: j * 0.8 }); } }
  for (let k = 0; k < 9; k++) { const a = (k / 9) * 6.283 + 0.35, m = shade(new THREE.Mesh(sheet(0.9 + r() * 0.6, 0.34, 0.7 + r() * 0.5, 0.05, 5, 5, 5), slabM)); m.position.set(x0 + Math.sin(a) * 2.15, 0, 0.1 + Math.cos(a) * 1.7); m.rotation.order = "YXZ"; g.add(m); slabs.push({ m, h: 0.1 + r() * 0.16, tilt: 0.2 + r() * 0.3, a }); }
  g.traverse((o) => { o.userData.giantPart = true; });

  let last = -1; const update = (f: number) => {
    const t = f - H, C = crushAt(t, V, D), a = THREE.MathUtils.degToRad(liftAt(t, A)), back = 0.35 * smooth(20, 25, t), zb = zc + Math.min(0, t) * V + C - back, land = t > 21 ? 0.16 * Math.exp(-(t - 21) / 4) * Math.cos((t - 21) * 0.9) : 0;
    car.position.set(x0, PY - land * 0.8, zb - PS); car.rotation.x = a; car.rotation.z = t > 0 ? 0.022 * Math.sin(t * 0.8) * Math.exp(-t / 12) : 0;
    if (C !== last) { last = C; for (const b of bents) { const P = b.m.geometry.attributes.position as THREE.BufferAttribute, R = b.rest; for (let i = 0; i < P.count; i++) { const [x, y, s] = bend(R[i * 3] + b.x, R[i * 3 + 1] + b.y, b.s - R[i * 3 + 2], C); P.setXYZ(i, x, y - PY, PS - s); } P.needsUpdate = true; b.m.geometry.computeVertexNormals(); }
      for (const q of rigid) { const [x, y, s] = bend(q.x, q.y, q.s, C), s2 = bend(q.x + Math.sign(q.x) * 0.5, q.y, q.s, C)[2]; q.m.position.set(x, y - PY, PS - s); q.m.rotation.y = Math.sign(q.x) * Math.atan2(s2 - s, 0.5) * 0.8; } }
    lampL.emissiveIntensity = t < 1 ? 1.6 : t < 9 ? (Math.floor(t) % 3 ? 0.1 : 1.6) : 0.02; lampR.emissiveIntensity = t < 30 ? 1.6 : Math.floor(t * 0.7) % 4 ? 1.3 : 0.4;
    glass.visible = t < 0.6; const roll = ((t < 0 ? t * V : C) / 1.35); wheels.forEach((w, k) => { if (k < 2) { w.position.z = PS - 3.3 - 0.27 * C; w.rotation.y = (k ? 1 : -1) * 0.05 * C; } w.rotation.x = k > 1 && t > 0 ? t * 0.5 * Math.exp(-t / 14) + C / 1.35 : roll; });
    const u = Math.max(0, t - 1), T = 34, q = Math.min(1, u / T), run = 1 - (1 - q) * (1 - q), hop = u < 9 ? 1.6 * Math.sin((Math.PI * u) / 9) : u < 14 ? 0.35 * Math.sin((Math.PI * (u - 9)) / 5) : 0, fall = smooth(0.72, 1, q); cap.visible = t >= 1;
    cap.position.set(x0 + 4.0 - 0.6 * run - 1.2 * q * q, 0.75 * (1 - fall) + 0.14 * fall + hop, -1.6 + 5.6 * run); cap.rotation.set((5.6 * run) / 0.75, -0.15 - 0.9 * q * q, (Math.PI / 2) * fall + 0.12 * Math.sin(u * 0.9) * (1 - fall));
    for (const s of puffs) { const v = (t - s.at) / s.life, on = v > 0 && v < 1; s.q.visible = on; if (!on) continue; const e = 1 - Math.pow(1 - v, 2.6); s.q.position.set(x0 + s.x + s.dx * e, s.y + s.dy * (s.steam ? v : e), s.z + s.dz * e); s.q.scale.setScalar(s.R * (0.35 + 0.9 * e)); s.m.opacity = (s.steam ? 0.85 : 0.9) * Math.min(1, v * 9) * Math.pow(1 - v, 1.3); }
    for (const c of cracks) { const k = smooth(c.a, c.a + 1, t); c.m.visible = k > 0; c.m.scale.set(1, 1, Math.max(0.01, k)); }
    for (const s of slabs) { const k = smooth(0, 1.6, t); s.m.visible = k > 0; s.m.position.y = -0.2 + (s.h + 0.12) * k; s.m.rotation.set(-s.tilt * k, s.a, 0); }
  };
  update(0); return { object: g, update };
});
