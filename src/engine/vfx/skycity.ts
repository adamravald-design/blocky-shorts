// The flying city (2026-12-26, "If Our City Slows Down, We All Fall"): a town on one enormous bent piece of wood. It flies towards +x, nose first.
//   "plank"     the bent wood; its top is flat at y 0. t runs -1..1 from tip to tip, the nose (the bend) is at t 0
//   "plankcity" houses in rows along both arms, a rope fence round the rim, flags; clear [[x0, z0, x1, z1], ...], seed
//   "props"     is taken; "fans" = big wooden propellers on masts: list [[x, y, z, radius], ...], speed 0..1 or [[f, v], ...]
//   "cloudsea"  clouds under and round the city streaming past: y, speed (studs a frame) or [[f, v], ...], count
//   "windlines" thin streaks of air: box [x0, y0, z0, x1, y1, z1], speed, count
// Pure functions of the frame.
import * as THREE from "three";
import { vfx } from "./index";
import { keyed } from "./giant";
import { rng } from "../core/rng";
import { build, house, type Inst } from "./wavesea";

type K = number | number[][] | undefined;
const val = (k: K, f: number, d: number) => (k === undefined ? d : typeof k === "number" ? k : keyed(k, f));
/** the way covered at frame f when the speed is keyed */
const run = (k: K, f: number, d: number) => { if (k === undefined || typeof k === "number") return (k ?? d) * f; let s = 0; const n = Math.floor(f); for (let i = 0; i < n; i++) s += keyed(k, i); return s + (f - n) * keyed(k, n); };
export const PLANK = { A: 250, e: 0.25, B: 320, W: 86, T: 15 };
const mid = (t: number) => ({ x: -PLANK.A * (Math.sqrt(t * t + PLANK.e * PLANK.e) - PLANK.e), z: PLANK.B * t });
/** middle line, outward (forward) normal and half width at t */
const frame = (t: number) => {
  const dx = -PLANK.A * t / Math.sqrt(t * t + PLANK.e * PLANK.e), dz = PLANK.B, l = Math.hypot(dx, dz), a = Math.abs(t);
  const w = (PLANK.W / 2) * (1 - 0.16 * a * a) * (a > 0.9 ? Math.sqrt(Math.max(0, 1 - ((a - 0.9) / 0.1) ** 2)) : 1);
  return { ...mid(t), nx: dz / l, nz: -dx / l, w };
};
const NOISE = `
float h21(vec2 p){ p = fract(p * vec2(123.34, 345.45)); p += dot(p, p + 34.345); return fract(p.x * p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), f.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ return vn(p)*0.5 + vn(p*2.03+7.1)*0.27 + vn(p*4.1+3.7)*0.15 + vn(p*8.3+1.9)*0.08; }
`;

vfx.add("plank", (p) => {
  const sec: [number, number][] = [], q = 12, top = 16;                                  // cross-section: [across -1..1, down 0..1] with round edges
  const r = (PLANK.T / PLANK.W);                                                          // edge radius in units of the half width
  for (let i = 0; i <= top; i++) sec.push([-(1 - r) + (2 * (1 - r) * i) / top, 0]);
  for (let i = 1; i < q; i++) { const a = (i / q) * Math.PI; sec.push([1 - r + Math.sin(a) * r, (1 - Math.cos(a)) / 2]); }
  for (let i = 0; i <= top; i++) sec.push([1 - r - (2 * (1 - r) * i) / top, 1]);
  for (let i = 1; i < q; i++) { const a = (i / q) * Math.PI; sec.push([-(1 - r) - Math.sin(a) * r, (1 + Math.cos(a)) / 2]); }
  const NT = 260, M = sec.length, pos: number[] = [], info: number[] = [], idx: number[] = [];
  let arc = 0, px = 0, pz = 0;
  for (let j = 0; j <= NT; j++) {
    const s = (j / NT) * 2 - 1, t = Math.sign(s) * Math.min(1, 1 - Math.pow(1 - Math.abs(s), 1.25)), c = frame(t); if (j) arc += Math.hypot(c.x - px, c.z - pz); px = c.x; pz = c.z;
    sec.forEach(([u, d]) => { pos.push(c.x + c.nx * c.w * u, -d * PLANK.T, c.z + c.nz * c.w * u); info.push(arc, u * c.w + d * PLANK.T * 1.3, t, d); });
    if (j < NT) for (let i = 0; i < M; i++) { const a = j * M + i, b = j * M + ((i + 1) % M); idx.push(a, a + M, b, b, a + M, b + M); }
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute("aInfo", new THREE.Float32BufferAttribute(info, 4)); geo.setIndex(idx); geo.computeVertexNormals();
  const mat = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.62, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => {
    sh.vertexShader = "attribute vec4 aInfo; varying vec4 vI;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvI = aInfo;");
    sh.fragmentShader = "varying vec4 vI;\n" + NOISE + sh.fragmentShader.replace("#include <color_fragment>", `#include <color_fragment>
      float w = fbm(vec2(vI.x * 0.012, vI.y * 0.05)) * 14.0;
      float ring = fbm(vec2(vI.x * 0.006, (vI.y + w) * 0.42)), fine = fbm(vec2(vI.x * 0.05, (vI.y + w * 0.6) * 2.6));
      vec3 wood = mix(vec3(0.33, 0.145, 0.05), vec3(0.72, 0.42, 0.18), smoothstep(0.28, 0.7, ring));
      wood *= 0.78 + 0.42 * fine;
      wood = mix(wood, vec3(0.20, 0.08, 0.03), smoothstep(0.035, 0.0, abs(ring - 0.47)) * 0.55);
      float a = abs(vI.z) + (fbm(vI.xy * 0.2) - 0.5) * 0.004;                              // old paint: bands round both arms
      float red = step(0.52, a) * step(a, 0.6) + step(0.84, a) * step(a, 0.88), pale = step(0.615, a) * step(a, 0.64) + step(0.48, a) * step(a, 0.505), blue = step(0.655, a) * step(a, 0.69);
      float worn = 0.93 * smoothstep(0.3, 0.42, fbm(vI.xy * vec2(0.09, 0.5)));
      wood = mix(wood, vec3(0.62, 0.075, 0.045), red * worn); wood = mix(wood, vec3(0.86, 0.76, 0.56), pale * worn); wood = mix(wood, vec3(0.05, 0.22, 0.42), blue * worn);
      diffuseColor.rgb = wood;`)
      .replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>
      { float far = clamp(90.0 / max(90.0, length(vViewPosition)), 0.0, 1.0), e = 0.12; vec2 q = vec2(vI.x * 0.05, vI.y * 1.6); float n0 = fbm(q); normal = normalize(normal + vec3(fbm(q + vec2(e, 0.0)) - n0, fbm(q + vec2(0.0, e)) - n0, 0.0) * 0.9 * far); }`);
  };
  const m = new THREE.Mesh(geo, mat); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.position.y = p.y ?? -0.02; return { object: m, update: () => {} };
});

vfx.add("plankcity", (p, seed) => {
  const r = rng((p.seed ?? seed) * 7 + 5), L: Inst[] = [], clear = (p.clear ?? [[2, -30, 60, 30]]) as number[][], g = new THREE.Group();
  const blocked = (x: number, z: number, m: number) => clear.some(([a, b, c, d]) => x > a - m && x < c + m && z > b - m && z < d + m);
  const cell = 14.5, rows = [-26, -11.5, 3, 17.5];
  // equal steps along the middle line
  const T: number[] = []; for (let t = -0.96, last = -1e9, s = 0; t < 0.96; t += 0.001) { const a = mid(t), b = mid(t + 0.001); s += Math.hypot(a.x - b.x, a.z - b.z); if (s - last > cell) { T.push(t); last = s; } }
  for (const t of T) { const c = frame(t), yaw = Math.atan2(-c.nz, c.nx), cs = Math.cos(yaw), sn = Math.sin(yaw);
    for (const n of rows) {
      if (Math.abs(n) > c.w - 9) continue; const X = c.x + c.nx * n, Z = c.z + c.nz * n; if (blocked(X, Z, 5)) { r(); continue; }
      const o: Inst[] = [], in_ = 1 - Math.abs(n + 4) / 34, tower = r() < 0.2 * in_ + 0.03, up = in_ * 4;
      if (up > 0.6) o.push({ b: "box", x: 0, y: 0, z: 0, s: [cell - 0.4, up, cell + 0.2], c: "#b8a894", k: 0.95 + r() * 0.08 });
      if (r() < 0.1) o.push({ b: "trunk", x: 0, y: up, z: 0, s: [1.4, 3, 1.4], c: "#7a5234" }, { b: "ball", x: 0, y: up + 5.2, z: 0, s: [3.4, 3.1, 3.4], c: "#4f9a48" }, { b: "ball", x: 1.8, y: up + 4.2, z: 1, s: [2.1, 1.9, 2.1], c: "#68b354" });
      else house(o, r, (r() - 0.5) * 0.8, (r() - 0.5) * 0.8, up, 9 + r() * 1.8, 9 + r() * 1.8, tower ? 20 + r() * 20 : 6 + r() * 8);
      for (const i of o) L.push({ ...i, x: X + i.x * cs + i.z * sn, z: Z - i.x * sn + i.z * cs, yaw: (i.yaw ?? 0) + yaw });
    } }
  // the rope fence along both rims
  for (const sd of [-1, 1]) { let P: number[] | null = null; for (let j = 0; j <= 190; j++) { const t = -0.965 + (1.93 * j) / 190, c = frame(t), x = c.x + c.nx * (c.w - 7) * sd, z = c.z + c.nz * (c.w - 7) * sd;
    L.push({ b: "box", x, y: 0, z, s: [0.42, 2.5, 0.42], c: "#fff4e2" }, { b: "ball", x, y: 2.7, z, s: [0.42, 0.42, 0.42], c: "#e0503e" });
    if (P) { const dx = x - P[0], dz = z - P[1], l = Math.hypot(dx, dz); for (const y of [1.0, 1.95]) L.push({ b: "box", x: (x + P[0]) / 2, y, z: (z + P[1]) / 2, s: [0.17, 0.17, l], c: "#e8cc90", yaw: Math.atan2(dx, dz) }); } P = [x, z]; } }
  if (p.gap) for (let i = L.length - 1; i >= 0; i--) { const [a, b, c, d] = p.gap as number[]; if (L[i].x > a && L[i].x < c && L[i].z > b && L[i].z < d) L.splice(i, 1); }
  g.add(build(L));
  // flags on tall poles, blown straight back
  const poles: Inst[] = [], flags: { m: THREE.Mesh; ph: number; l: number }[] = [], cols = ["#e0503e", "#f2b63c", "#3f8fd0", "#ffffff", "#4fae6a"];
  T.forEach((t, i) => { if (i % 2) return; const c = frame(t), n = i % 4 ? 28 : -33, x = c.x + c.nx * n, z = c.z + c.nz * n; if (Math.abs(n) > c.w - 3 || blocked(x, z, 1)) return; const h = 17 + r() * 9, l = 8 + r() * 4;
    poles.push({ b: "box", x, y: 0, z, s: [0.5, h, 0.5], c: "#fff4e2" }, { b: "ball", x, y: h + 0.2, z, s: [0.6, 0.6, 0.6], c: "#e8b43c" });
    const geo = new THREE.PlaneGeometry(l, 3.4, 18, 3).translate(-l / 2, 0, 0), m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: cols[Math.floor(r() * cols.length)], side: THREE.DoubleSide, roughness: 0.9 })); m.position.set(x - 0.3, h - 2, z); m.castShadow = true; g.add(m); flags.push({ m, ph: r() * 9, l }); });
  g.add(build(poles));
  const update = (f: number) => { const s = run(p.wind as K, f, 1), k = val(p.wind as K, f, 1); for (const q of flags) { const P = q.m.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const u = -P.getX(i) / q.l; P.setZ(i, Math.sin(u * 7 - s * 0.95 + q.ph) * 0.95 * u); } P.needsUpdate = true; q.m.geometry.computeVertexNormals(); q.m.rotation.z = (1 - Math.min(1, k)) * 1.2; } };
  update(0); return { object: g, update };
});

vfx.add("fans", (p) => {
  const g = new THREE.Group(), blades: THREE.Object3D[] = [], wood = (c: string) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.6 });
  for (const [x, y, z, R] of p.list as number[][]) {
    const mast = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.07, R * 0.1, y, 12).translate(0, y / 2, 0), wood("#7a4c2a")); mast.position.set(x, 0, z); mast.castShadow = true; g.add(mast);
    const hub = new THREE.Group(); hub.position.set(x + R * 0.16, y, z);
    const nose = new THREE.Mesh(new THREE.SphereGeometry(R * 0.15, 20, 14), new THREE.MeshStandardMaterial({ color: "#e8b43c", metalness: 0.85, roughness: 0.3 })); nose.castShadow = true; hub.add(nose);
    for (let k = 0; k < 4; k++) { const a = new THREE.Group(); a.rotation.x = (k * Math.PI) / 2;
      const b = new THREE.Mesh(new THREE.BoxGeometry(R * 0.05, R * 0.82, R * 0.24), wood("#c4843f")), tip = new THREE.Mesh(new THREE.BoxGeometry(R * 0.055, R * 0.16, R * 0.245), wood(k % 2 ? "#e0503e" : "#fff4e2"));
      b.position.y = R * 0.52; tip.position.y = R * 0.93; const pitch = new THREE.Group(); pitch.rotation.y = 0.45; pitch.add(b, tip); b.castShadow = tip.castShadow = true; a.add(pitch); hub.add(a); }
    g.add(hub); blades.push(hub);
  }
  const update = (f: number) => { const a = run(p.speed as K, f, 0.42); blades.forEach((b, i) => (b.rotation.x = a + i * 0.6)); };
  update(0); return { object: g, update };
});

vfx.add("cloudsea", (p, seed) => {
  const R = rng(seed * 13 + 3), g = new THREE.Group(), n = p.count ?? 900, X = p.half ?? 1300, y0 = p.y ?? -135, mat = new THREE.MeshStandardMaterial({ color: "#eef2f8", roughness: 1, vertexColors: true, emissive: new THREE.Color("#7fa6d8"), emissiveIntensity: 0.16 });
  const kinds = Array.from({ length: 3 }, () => { const geo = new THREE.IcosahedronGeometry(1, 9), P = geo.attributes.position, v = new THREE.Vector3(), B = Array.from({ length: 30 }, () => ({ d: new THREE.Vector3(R() - 0.5, R() * 0.8 - 0.25, R() - 0.5).normalize(), r: 0.34 + R() * 0.3 }));
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).normalize(); let k = 0.7; for (const b of B) { const d = v.distanceTo(b.d); if (d < b.r) k = Math.max(k, 0.7 + b.r * 0.85 * Math.sqrt(1 - (d / b.r) ** 2)); } P.setXYZ(i, v.x * k, v.y * k * 0.62, v.z * k); }
    const m = mergeN(geo), N = m.attributes.normal, col = new Float32Array(N.count * 3), lo = new THREE.Color("#8fb0dc"), hi = new THREE.Color("#ffffff"), c = new THREE.Color();      // blue shade under every bulge
    for (let i = 0; i < N.count; i++) { c.lerpColors(lo, hi, THREE.MathUtils.smoothstep(N.getY(i), -0.55, 0.5)); col.set([c.r, c.g, c.b], i * 3); } m.setAttribute("color", new THREE.BufferAttribute(col, 3)); return new THREE.InstancedMesh(m, mat, Math.ceil(n / 3)); });
  const hole = (x: number, z: number) => Math.sin(x * 0.0145 + 1.3) * Math.sin(z * 0.017 + 0.4) + 0.5 * Math.sin(x * 0.031 - z * 0.023);      // openings: the land far below shows through
  const list = Array.from({ length: Math.ceil(n / 3) * 3 }, (_, i) => { let x = 0, z = 0; for (let k = 0; k < 9; k++) { x = (R() * 2 - 1) * X; z = (R() * 2 - 1) * X; if (hole(x, z) < (p.open ?? 0.42)) break; } const far = Math.max(0, Math.abs(z) - 420) / (X - 420), pile = R() < 0.2 ? 1 : 0;      // towers of cloud stand far out at both sides
    return { x, z, y: y0 - 18 + R() * 26 + pile * (18 + far * 210 * R()), s: 34 + R() * R() * 60 + pile * (12 + far * 90), sy: 0.7 + R() * 0.35 + pile * 0.25, yaw: R() * 6.3, i }; });
  for (const k of kinds) { k.frustumCulled = false; k.receiveShadow = false; k.castShadow = false; g.add(k); }
  // the land far below: a patchwork of fields with a river and little woods
  const u = { uT: { value: 0 } }, land = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 1 });
  land.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, u); sh.vertexShader = "varying vec2 vL;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvL = position.xz;");
    sh.fragmentShader = "varying vec2 vL; uniform float uT;\n" + NOISE + sh.fragmentShader.replace("#include <color_fragment>", `#include <color_fragment>
      vec2 w = vec2(vL.x + uT, vL.y), b = w + (vec2(fbm(w * 0.004), fbm(w * 0.004 + 9.0)) - 0.5) * 120.0; vec2 k = vec2(b.x / 95.0 + floor(b.y / 70.0) * 0.37, b.y / 70.0), id = floor(k), fr = fract(k); float h = h21(id);
      vec3 c = h < 0.3 ? vec3(0.17, 0.38, 0.09) : h < 0.55 ? vec3(0.30, 0.48, 0.12) : h < 0.78 ? vec3(0.66, 0.52, 0.16) : vec3(0.10, 0.27, 0.09);
      c *= 0.88 + 0.12 * sin((h > 0.5 ? b.x : b.y) * 0.9) + (fbm(w * 0.06) - 0.5) * 0.3; float hedge = min(min(fr.x, 1.0 - fr.x) * 95.0, min(fr.y, 1.0 - fr.y) * 70.0); c = mix(vec3(0.05, 0.16, 0.05), c, smoothstep(2.0, 3.6, hedge));
      float river = abs(w.y - 90.0 * sin(w.x * 0.006) - 40.0 * sin(w.x * 0.017) + 40.0); c = mix(vec3(0.08, 0.36, 0.62), mix(vec3(0.72, 0.62, 0.36), c, smoothstep(20.0, 25.0, river)), smoothstep(15.0, 17.0, river));
      diffuseColor.rgb = c;`); };
  const lm = new THREE.Mesh(new THREE.PlaneGeometry(5000, 5000, 60, 60).rotateX(-Math.PI / 2), land); lm.position.y = p.land ?? -520; lm.receiveShadow = false; lm.frustumCulled = false; g.add(lm);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);
  const update = (f: number) => { const T = run(p.speed as K, f, 5) + (p.offset ?? 0); u.uT.value = T; for (const c of list) { let x = (c.x - T + X) % (2 * X); if (x < 0) x += 2 * X; x -= X; const e = Math.min(1, (X - Math.abs(x)) / 160), k = kinds[c.i % 3];
    k.setMatrixAt(Math.floor(c.i / 3), m.compose(v.set(x, c.y - (1 - e) * 60, c.z), q.setFromAxisAngle(UP, c.yaw), s.set(c.s, c.s * c.sy, c.s))); } for (const k of kinds) k.instanceMatrix.needsUpdate = true; };
  update(0); return { object: g, update };
});
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
const mergeN = (geo: THREE.BufferGeometry) => { geo.deleteAttribute("normal"); geo.deleteAttribute("uv"); const m = mergeVertices(geo, 1e-4); m.computeVertexNormals(); return m; };

vfx.add("windlines", (p, seed) => {
  const R = rng(seed * 17 + 1), n = p.count ?? 40, [x0, y0, z0, x1, y1, z1] = p.box as number[], W = x1 - x0;
  const mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: p.opacity ?? 0.42, depthWrite: false, fog: false }), n); mesh.frustumCulled = false;
  const L = Array.from({ length: n }, () => ({ x: R() * W, y: y0 + R() * (y1 - y0), z: z0 + R() * (z1 - z0), l: 8 + R() * 18, v: 0.8 + R() * 0.5, t: 0.05 + R() * 0.07 })), m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
  const update = (f: number) => { const T = run(p.speed as K, f, 7), k = Math.min(1, val(p.speed as K, f, 7) / 5); L.forEach((l, i) => { let x = (l.x - T * l.v) % W; if (x < 0) x += W; const e = Math.sin((x / W) * Math.PI); mesh.setMatrixAt(i, m.compose(v.set(x0 + x, l.y, l.z), q, s.set(Math.max(0.01, l.l * k * e), l.t * e, l.t * e))); }); mesh.instanceMatrix.needsUpdate = true; };
  update(0); return { object: mesh, update };
});
