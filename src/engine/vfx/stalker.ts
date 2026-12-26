// The thing that hunts giants (2026-12-24): tall as a hill, starved, wet black skin, a pale skull of a face with no eyes and far too many teeth.
//   "stalker"  size: height of the head in studs. Everything can move: [[f, ...], ...] (linear with soft ends)
//     head [[f, x, y, z], ...], look [[f, pitch, yaw, roll], ...] degrees (0 = looks along +z), mouth [[f, 0..1], ...]
//     body [[f, x, y, z], ...] the shoulders; hands [[[f, x, y, z], ...], [[...]]] left and right; feet the same; parts: "all" | "head"
//     quick [[f0, f1], ...]: he snaps there instead of creeping; idle 0..1: breathing and swaying. The movement itself is in alive.ts
//     turn [yaw, x, y, z]: all of the above is then in his own frame (he faces his local +z), for walking sideways past the camera
//     Light it from behind and below only: he is scary as an edge in the dark, not as a lit model.
//   "skyeyes"  the sky is his skin: a dark ceiling at pos with one eye as big as the village, main [x, z, size]. open [[f, 0..1], ...], pin (pupil 0 round .. 1 slit), gaze [[f, x, y], ...], target
//   "nightsky" stars and a moon with a halo: moon [x, y, z, radius], count, seed
// Pure functions of the frame.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { vfx } from "./index";
import { fbm, keyed, noise, smooth } from "./giant";
import { rng } from "../core/rng";
import { alive, glide } from "./alive";

type K = number[][]; const R = THREE.MathUtils.degToRad;
export const part = <T extends THREE.Mesh>(m: T): T => { m.castShadow = m.receiveShadow = true; m.userData.part = true; m.frustumCulled = false; return m; };
const hide = () => new THREE.MeshStandardMaterial({ color: "#ffffff", vertexColors: true, roughness: 0.42, metalness: 0.05 });

/** a limb: a skin swept along points [position, radius]; knobbly where bones push through */
export function limb(rows: number, sides: number, knob: number, every: number, seed: number, tone: [string, string]) {
  const g = new THREE.BufferGeometry(), n = rows * (sides + 1), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), ix: number[] = [];
  for (let i = 0; i < rows - 1; i++) for (let j = 0; j < sides; j++) { const a = i * (sides + 1) + j, b = a + sides + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); }
  g.setIndex(ix); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); const A = new THREE.Color(tone[0]), B = new THREE.Color(tone[1]), c = new THREE.Color();
  for (let i = 0; i < rows; i++) for (let j = 0; j <= sides; j++) { const q = noise(i * 0.35 + seed, (j % sides) * 0.7, seed * 2); c.copy(A).lerp(B, q * q); col.set([c.r, c.g, c.b], (i * (sides + 1) + j) * 3); }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); const mesh = part(new THREE.Mesh(g, hide()));
  const shape = (pts: [THREE.Vector3, number][]) => {
    const curve = new THREE.CatmullRomCurve3(pts.map((p) => p[0]), false, "centripetal"), up = new THREE.Vector3(0.13, 0.2, 1).normalize(), t = new THREE.Vector3(), u = new THREE.Vector3(), w = new THREE.Vector3(), p = new THREE.Vector3();
    for (let i = 0; i < rows; i++) {
      const s = i / (rows - 1), k = s * (pts.length - 1), a = Math.min(pts.length - 2, Math.floor(k)), rad = THREE.MathUtils.lerp(pts[a][1], pts[a + 1][1], smooth(0, 1, k - a));
      curve.getPoint(s, p); curve.getTangent(s, t); u.copy(up).addScaledVector(t, -up.dot(t)).normalize(); w.crossVectors(t, u);
      const bone = knob * Math.pow(0.5 + 0.5 * Math.cos((i / every) * Math.PI * 2), 3), q0 = Math.min(1, Math.min(i, rows - 1 - i) / 6), end = Math.max(0.02, Math.sqrt(1 - (1 - q0) ** 2));   // round ends, no flat lids
      for (let j = 0; j <= sides; j++) {
        const an = ((j % sides) / sides) * Math.PI * 2, back = Math.pow(Math.max(0, -Math.cos(an)), 2), r = end * rad * (1 + 0.3 * fbm(i * 0.22 + seed, Math.cos(an) * 1.6, Math.sin(an) * 1.6) + bone * (0.25 + 0.75 * back));
        const q = (i * (sides + 1) + j) * 3; pos[q] = p.x + (u.x * Math.cos(an) + w.x * Math.sin(an)) * r; pos[q + 1] = p.y + (u.y * Math.cos(an) + w.y * Math.sin(an)) * r; pos[q + 2] = p.z + (u.z * Math.cos(an) + w.z * Math.sin(an)) * r;
      }
    }
    g.attributes.position.needsUpdate = true; g.computeVertexNormals();
  };
  return { mesh, shape };
}

/** distance to the nearest crack of a dried, split skin (0 on the crack) */
const crack = (x: number, y: number, z: number) => {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z); let a = 9, b = 9;
  for (let u = -1; u <= 1; u++) for (let v = -1; v <= 1; v++) for (let w = -1; w <= 1; w++) { const p = i + u, q = j + v, r = k + w, h = (n: number) => { const t = Math.sin(p * 127.1 + q * 311.7 + r * 74.7 + n * 53.3) * 43758.5453; return t - Math.floor(t); }, d = Math.hypot(p + h(1) - x, q + h(2) - y, r + h(3) - z); if (d < a) { b = a; a = d; } else if (d < b) b = d; }
  return b - a;
};
const PALE = ["#a9a49c", "#77727a", "#ccc8be"].map((c) => new THREE.Color(c)), PIT = new THREE.Color("#050304"), RAW = new THREE.Color("#4a1614");
type Carved = { a: Float32Array; c: Float32Array };
let CARVED: { base: THREE.BufferGeometry; A: Carved; B: Carved } | undefined;   // the head is carved once at size 2 and scaled for every shot
function skull(p: Record<string, any>) {
  const S = p.size ?? 34, group = new THREE.Group(), wx = 0.6, dz = 0.8;
  const G = (x: number, y: number, a: number, b: number) => Math.exp(-((x / a) ** 2) - (y / b) ** 2);
  const smile = (x: number) => -0.52 + 0.9 * x * x, gap = (x: number, o: number) => (0.045 + 0.2 * o) * Math.sqrt(Math.max(0, 1 - (x / 0.74) ** 2)), drop = (o: number) => -0.13 * o;
  const carve = () => {
  const g0 = new THREE.BoxGeometry(2, 2, 2, 210, 230, 120); g0.deleteAttribute("uv"); g0.deleteAttribute("normal"); g0.clearGroups(); const base = mergeVertices(g0, 1e-4), P0 = base.attributes.position, n = P0.count; const N: [number, number, number][] = [];
  for (let i = 0; i < n; i++) { const v = new THREE.Vector3().fromBufferAttribute(P0, i), k = Math.pow(Math.abs(v.x) ** 2.3 + Math.abs(v.y) ** 2.3 + Math.abs(v.z) ** 2.3, -1 / 2.3); N.push([v.x * k, v.y * k, v.z * k]); }
  /** the face at (x, y): how far the skin stands out, and how dark or raw it is there */
  const face = (x: number, y: number, o: number) => {
    const ax = Math.abs(x), my = smile(x) + drop(o), h = gap(x, o), d = Math.abs(y - my); let z = 0;
    const hole = G(ax - 0.3 + 0.12 * (y - 0.24), y - 0.24, 0.155, 0.15); z -= 0.5 * smooth(0.12, 0.7, hole); z += 0.1 * G(ax - 0.3, y - 0.5, 0.26, 0.09);                  // sunken where eyes should be
    z += 0.13 * G(ax - 0.48, y + 0.06, 0.15, 0.12) - 0.13 * G(ax - 0.46, y + 0.3, 0.13, 0.12);                                                        // cheekbones, starved cheeks
    const nose = G(ax - 0.055, y + 0.05, 0.032, 0.085); z -= 0.16 * nose; z += 0.05 * G(x, y - 0.1, 0.05, 0.14);                                      // two slits
    const lip = smooth(0.8, 0.7, ax) * Math.exp(-(((d - h - 0.035) / 0.035) ** 2)); z += 0.05 * lip; const inside = smooth(0.76, 0.7, ax) * smooth(h + 0.012, h - 0.02, d); z -= inside * (0.1 + 0.34 * o);
    const pull = Math.sin((Math.atan2(y - my, ax - 0.1) + 0.4 * noise(x * 6, y * 6, 1)) * 26) * smooth(0.36, 0.1, d) * (1 - inside) * smooth(0.1, 0.5, ax); z += 0.014 * pull;       // skin pulled back in folds
    z += 0.02 * Math.sin(y * 46 + 3 * noise(x * 5, y * 3, 4)) * smooth(0.42, 0.62, y);                                                                // wrinkled brow
    return { z, pit: Math.min(1, smooth(0.07, 0.24, hole) + smooth(0.15, 0.5, nose) + inside), raw: lip };
  };
  const shape = (o: number) => {
    const a = new Float32Array(n * 3), c = new Float32Array(n * 3), q = new THREE.Color();
    for (let i = 0; i < n; i++) {
      const [x, y, z] = N[i], f = smooth(0.05, 0.5, z), F = face(x, y, o), jaw = drop(o) * 1.5 * smooth(-0.45, -0.75, y), taper = 1 - 0.3 * smooth(-0.1, -1, y), split = 1 - smooth(0.01, 0.10, crack(x * 11 + 1.1 * fbm(x * 6, y * 6, z * 6), y * 8 + fbm(z * 5, x * 5, y * 5), z * 11)), r = 0.03 * fbm(x * 5, y * 5, z * 5) + 0.012 * fbm(x * 17, y * 17, z * 17) - 0.006 * split;
      a.set([x * wx * taper * (1 + r), y * 1.0 + jaw, (z * dz + f * F.z + r + 0.12 * smooth(0.2, -0.8, z) * smooth(-0.4, 0.6, y) * z)], i * 3);
      const m = fbm(x * 4, y * 4, z * 4), vein = Math.pow(1 - Math.abs(2 * noise(x * 7 + 3, y * 7, z * 7) - 1), 9);
      q.copy(PALE[0]).lerp(m > 0 ? PALE[2] : PALE[1], Math.min(1, Math.abs(m) * 1.6)).lerp(new THREE.Color("#3a3038"), 0.45 * vein).lerp(new THREE.Color("#2a1a18"), 0.45 * split).lerp(RAW, f * F.raw * 0.75).lerp(PIT, f * F.pit).lerp(new THREE.Color("#17141a"), smooth(0.15, -0.35, z)); c.set([q.r, q.g, q.b], i * 3);
    }
    return { a, c };
  };
  return { base, A: shape(0), B: shape(1) };
  };
  CARVED ??= carve(); const { base } = CARVED, big = (k: Carved): Carved => ({ a: k.a.map((v) => (v * S) / 2), c: k.c }), A = big(CARVED.A), B = big(CARVED.B), geo = base.clone(), pos = new THREE.BufferAttribute(A.a.slice(), 3), col = new THREE.BufferAttribute(A.c.slice(), 3); geo.setAttribute("position", pos); geo.setAttribute("color", col);
  const m = hide(); m.roughness = 0.5; m.onBeforeCompile = (h) => { h.fragmentShader = h.fragmentShader.replace("#include <opaque_fragment>", "#include <opaque_fragment>\n gl_FragColor.rgb *= smoothstep(0.0018, 0.012, max(vColor.r, max(vColor.g, vColor.b)));"); };   // the holes swallow every light
  const mesh = part(new THREE.Mesh(geo, m)); group.add(mesh);
  // teeth: long, thin, crowded, none the same
  const r = rng(41), tooth = new THREE.CylinderGeometry(0.03, 0.5, 1, 9, 6).translate(0, 0.5, 0), T: { x: number; up: boolean; L: number; w: number; tilt: number; lean: number; back: number }[] = [];
  { const P = tooth.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i), k = 1 + 0.45 * Math.sin(y * Math.PI) ; P.setX(i, P.getX(i) * k); P.setZ(i, P.getZ(i) * 0.7 * k - 0.35 * y * y); } tooth.computeVertexNormals(); }
  for (const up of [true, false]) for (const back of [0, 1]) { const c = up ? 30 : 27; for (let k = 0; k < c; k++) { const x = -0.7 + (1.4 * (k + 0.5 + (r() - 0.5) * 0.5)) / c; T.push({ x, up, back, L: (0.1 + 0.13 * r()) * (1 - 0.45 * (x / 0.74) ** 2) * (up ? 1.1 : 0.9), w: 0.036 + 0.016 * r(), tilt: (r() - 0.5) * 0.3, lean: 0.1 + 0.2 * r() }); } }
  const ivory = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.16, emissive: new THREE.Color("#c8b890"), emissiveIntensity: p.teethGlow ?? 0.05 }), rows = new THREE.InstancedMesh(tooth, ivory, T.length); rows.frustumCulled = false; rows.castShadow = true; rows.userData.decor = true;
  T.forEach((_, i) => rows.setColorAt(i, new THREE.Color("#f0e8d2").lerp(new THREE.Color("#8a6a3a"), r() * r() * 0.9))); group.add(rows);
  // drool between the jaws, wet strings of hair
  const wet = new THREE.MeshStandardMaterial({ color: "#cfd4d8", roughness: 0.08, transparent: true, opacity: 0.6 }), strings = [-0.42, -0.2, 0.07, 0.31, 0.5].map((x, i) => { const s = part(new THREE.Mesh(new THREE.CylinderGeometry(0.006 * S, 0.0035 * S, 1, 6), wet)); s.userData.x = x; s.userData.k = 0.7 + 0.25 * (i % 2); group.add(s); return s; });
  // hair: long thin wet strands. Every frame each one slides down over the skull and then hangs free, however the head is turned
  const black = new THREE.MeshStandardMaterial({ color: "#08070b", roughness: 0.34, side: THREE.DoubleSide }), NP = 16, NR = 4, hairs: { x: number; y: number; z: number; L: number; w: number; k: number }[] = [];
  for (let k = 0; k < 190; k++) { const a = r() * Math.PI * 2, y0 = 0.3 + 0.66 * Math.sqrt(r()), L = 0.9 + 1.7 * r() * r(), w = 0.0045 + 0.0065 * r(), side = Math.cos(a), zz = Math.sin(a), q = Math.pow(Math.max(0, 1 - y0 ** 2.3), 1 / 2.3); if (zz > 0.3 && y0 < 0.86) continue; hairs.push({ x: side * q * wx, y: y0, z: zz * q * dz, L, w, k }); }
  const hg = new THREE.BufferGeometry(), hp = new Float32Array(hairs.length * NP * NR * 3), hn = new Float32Array(hp.length), hi: number[] = [];
  hairs.forEach((_, h) => { for (let i = 0; i < NP - 1; i++) for (let j = 0; j < NR; j++) { const A0 = (h * NP + i) * NR + j, B0 = (h * NP + i) * NR + ((j + 1) % NR); hi.push(A0, A0 + NR, B0, B0, A0 + NR, B0 + NR); } });
  hg.setAttribute("position", new THREE.BufferAttribute(hp, 3)); hg.setAttribute("normal", new THREE.BufferAttribute(hn, 3)); hg.setIndex(hi); const hm = part(new THREE.Mesh(hg, black)); hm.frustumCulled = false; group.add(hm);
  const IQ = new THREE.Quaternion(), G0 = new THREE.Vector3(), p0 = new THREE.Vector3(), p1 = new THREE.Vector3(), d0 = new THREE.Vector3(), u0 = new THREE.Vector3(), v0 = new THREE.Vector3();
  const hang = (f: number) => { IQ.copy(group.quaternion).invert(); let o = 0;
    for (const h of hairs) { const st = h.L / (NP - 1); p0.set(h.x, h.y, h.z); G0.set(0.10 * Math.sin(f * 0.09 + h.k), -1, 0.10 * Math.cos(f * 0.07 + h.k * 1.3)).applyQuaternion(IQ).normalize();
      for (let i = 0; i < NP; i++) { const t = i / (NP - 1);
        p1.copy(p0).addScaledVector(G0, st); p1.x += Math.sin(i * 0.8 + h.k) * 0.012; p1.z += Math.cos(i * 0.7 + h.k * 2) * 0.012;
        const F = Math.abs(p1.x / wx) ** 2.3 + Math.abs(p1.y) ** 2.3 + Math.abs(p1.z / dz) ** 2.3; if (F < 1.06) { const m = Math.pow(1.06 / Math.max(F, 0.05), 1 / 2.3); p1.multiplyScalar(m); d0.subVectors(p1, p0); if (d0.length() > st) p1.copy(p0).addScaledVector(d0.normalize(), st); }
        d0.subVectors(p1, p0).normalize(); u0.set(d0.z, 0.3, -d0.x).cross(d0).normalize(); v0.crossVectors(d0, u0); const w = h.w * (1 - 0.85 * t);
        for (let j = 0; j < NR; j++) { const an = (j / NR) * Math.PI * 2, c = Math.cos(an), s2 = Math.sin(an), nx = u0.x * c + v0.x * s2, ny = u0.y * c + v0.y * s2, nz = u0.z * c + v0.z * s2; hn[o] = nx; hp[o++] = ((p0.x + nx * w) * S) / 2; hn[o] = ny; hp[o++] = ((p0.y + ny * w) * S) / 2; hn[o] = nz; hp[o++] = ((p0.z + nz * w) * S) / 2; }
        p0.copy(p1); } }
    hg.attributes.position.needsUpdate = hg.attributes.normal.needsUpdate = true; };
  const zAt = (x: number, y: number) => dz * Math.pow(Math.max(0, 1 - Math.abs(x) ** 2.3 - Math.abs(y) ** 2.3), 1 / 2.3), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler();
  let was = -1;
  const update = (f: number) => {
    const o = keyed(p.mouth, f); if (o === was) return; was = o; const a = pos.array as Float32Array, c = col.array as Float32Array; for (let i = 0; i < a.length; i++) { a[i] = A.a[i] + (B.a[i] - A.a[i]) * o; c[i] = A.c[i] + (B.c[i] - A.c[i]) * o; }
    pos.needsUpdate = col.needsUpdate = true; geo.computeVertexNormals();
    T.forEach((t, i) => { const my = smile(t.x) + drop(o), h = gap(t.x, o), y = my + (t.up ? h + 0.03 : -h - 0.03), tp = 1 - 0.3 * smooth(-0.1, -1, y), jaw = drop(o) * 1.5 * smooth(-0.45, -0.75, y), s = S / 2;
      Q.setFromEuler(E.set((t.up ? Math.PI - t.lean : t.lean), Math.asin(t.x * 0.8), t.tilt + (t.up ? 1 : -1) * t.x * 0.35, "YXZ")); M.compose(new THREE.Vector3(t.x * wx * tp * s, (y + jaw) * s, (zAt(t.x, y) - 0.045 - 0.09 * t.back) * s), Q, new THREE.Vector3(t.w * s, (t.L * (0.62 + 0.55 * o)) * s, t.w * s)); rows.setMatrixAt(i, M); });
    rows.instanceMatrix.needsUpdate = true;
    for (const d of strings) { const x = d.userData.x as number, h = gap(x, o), my = smile(x) + drop(o), L = Math.max(0.01, 2 * h * d.userData.k); d.visible = o > 0.12; d.scale.y = (L * S) / 2; d.position.set((x * wx * 0.86 * S) / 2, ((my + h - L / 2) * S) / 2, ((zAt(x, my) - 0.05) * S) / 2); }
  };
  return { group, update, hang };
}

vfx.add("stalker", (p) => {
  const g = new THREE.Group(), S = p.size ?? 34, H = skull(p), all = p.parts !== "head", ink: [string, string] = ["#121016", "#2e2830"]; g.add(H.group);
  const neck = limb(110, 22, 0.32, 7, 1, ink), torso = limb(90, 30, 0.2, 8, 2, ink), arms = [0, 1].map((k) => limb(120, 16, 0.28, 40, 5 + k, ink)), legs = [0, 1].map((k) => limb(100, 16, 0.3, 50, 9 + k, ink));
  const fingers = [0, 1].flatMap((k) => [0, 1, 2, 3, 4].map((j) => limb(40, 10, 0.4, 13, 20 + k * 5 + j, ["#1c181e", "#4a4044"]))); g.add(neck.mesh); if (all) g.add(torso.mesh, ...arms.map((a) => a.mesh), ...legs.map((a) => a.mesh), ...fingers.map((a) => a.mesh));
  // shade 0..1: the head as a shape only (0.05 = black against the moon), for scenes before the face may be seen
  if (p.shade !== undefined) H.group.traverse((o) => { const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined; if (m?.isMeshStandardMaterial) { m.color.multiplyScalar(p.shade); m.emissive.multiplyScalar(p.shade); m.roughness = 1; m.metalness = 0; } });
  const u = S / 34, v3 = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z), body = p.body ?? [[0, 0, 90, -40]], hands: K[] = p.hands ?? [[[0, -40, 0, 0]], [[0, 40, 0, 0]]], feet: K[] = p.feet ?? [[[0, -26, -46, -70]], [[0, 26, -46, -70]]];
  const pose = alive({ head: p.head, look: p.look, body, hands, quick: p.quick, idle: p.idle }, u), at3 = (a: number[]) => v3(a[0], a[1], a[2]), G = (k: K, f: number) => v3(glide(k, f, 1), glide(k, f, 2), glide(k, f, 3));
  const update = (f: number) => {
    const P = pose(f), late = pose(f - 4); H.update(f); const h = at3(P.head), b = at3(P.body), pull = at3(P.pull); H.group.position.copy(h); H.group.rotation.set(R(P.look[0]), R(P.look[1]), R(P.look[2]), "YXZ"); H.hang(f);
    const back = v3(0, 0.1, -0.62).applyEuler(H.group.rotation).multiplyScalar(S / 2), n0 = h.clone().add(back), away = v3(0, 0.25, -1).applyEuler(H.group.rotation).normalize(), D = n0.distanceTo(b);
    neck.shape([[n0, 5.2 * u], [n0.clone().addScaledVector(away, D * 0.22), 3.9 * u], [n0.clone().lerp(b, 0.55).add(v3(0, D * 0.2, 0)).addScaledVector(pull, -2.5), 4.4 * u], [b.clone().add(v3(0, 6 * u, 0)), 7 * u], [b, 9 * u]]);
    if (!all) return;
    const hip = G(feet[0], f).add(G(feet[1], f)).multiplyScalar(0.5); hip.set(THREE.MathUtils.lerp(b.x, hip.x, 0.7), b.y * 0.52 + hip.y * 0.48, hip.z);
    torso.shape([[b.clone().add(v3(0, 5 * u, 2 * u)), 6 * u], [b.clone().add(v3(0, -4 * u, -2 * u)), (11.5 + 0.7 * P.breath) * u], [b.clone().lerp(hip, 0.45), 8.4 * u], [b.clone().lerp(hip, 0.75), 4.6 * u], [hip, 7 * u]]);
    [-1, 1].forEach((s, k) => {
      const up = P.lift[k], sh = b.clone().add(v3(s * 13 * u, (3 + 0.6 * P.breath + 3 * up) * u, 0)), w = at3(P.hands[k]), wl = at3(late.hands[k]), el = sh.clone().lerp(wl, 0.46).add(v3(s * 15 * u, 17 * u, -9 * u)); arms[k].shape([[b.clone().add(v3(s * 6 * u, 1 * u, 0)), 6 * u], [sh, 4.4 * u], [el, 2.5 * u], [el.clone().lerp(w, 0.55), 2.0 * u], [w, 2.2 * u]]);
      for (let j = 0; j < 5; j++) { const a = (j - 2) * 0.42 + s * (j === 0 ? -0.5 : 0) * (k ? 1 : 1), dir = v3(Math.sin(a), 0, Math.cos(a)), L = (j === 0 || j === 4 ? 13 : 18) * (1 - 0.22 * up) * u, tap = (1 - up) * 2.6 * Math.pow(Math.max(0, Math.sin(f * 0.085 - j * 0.55 + k * 2.1)), 8), curl = (5 * up - tap) * u; fingers[k * 5 + j].shape([[w.clone(), 1.7 * u], [w.clone().addScaledVector(dir, L * 0.36).add(v3(0, 5.5 * u, 0)), 1.25 * u], [w.clone().addScaledVector(dir, L * 0.78).add(v3(0, 1.5 * u - 0.5 * curl, 0)), 0.95 * u], [w.clone().addScaledVector(dir, L).add(v3(0, -4.5 * u - curl, 0)), 0.12 * u]]); }
      const ft = G(feet[k], f), kn = hip.clone().lerp(ft, 0.45).add(v3(s * 12 * u, 6 * u, 16 * u)); legs[k].shape([[hip.clone().add(v3(s * 5 * u, 0, 0)), 7 * u], [kn, 3.8 * u], [kn.clone().lerp(ft, 0.6), 3 * u], [ft, 4 * u]]);
    });
  };
  if (p.turn) { g.rotation.y = R(p.turn[0]); g.position.set(p.turn[1] ?? 0, p.turn[2] ?? 0, p.turn[3] ?? 0); }
  update(0); return { object: g, update };
});

vfx.add("skyeyes", (p) => {
  const g = new THREE.Group(); g.position.set(...((p.pos ?? [0, 120, -40]) as [number, number, number]));
  // the eye: a wet ball under two heavy lids, painted on one big sheet that fades out into the skin of the night
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { seen: { value: 1 }, open: { value: 0 }, look: { value: new THREE.Vector2() }, pin: { value: 0 }, gain: { value: p.gain ?? 1 } },
    vertexShader: "varying vec2 q; void main(){ q = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: `varying vec2 q; uniform float open, gain, pin, seen; uniform vec2 look;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      float fb(vec2 p){ return 0.5*n(p) + 0.25*n(p*2.1) + 0.125*n(p*4.3) + 0.0625*n(p*8.7); }
      void main(){
        float w = max(0., 1. - q.x*q.x), up = 0.60 * open * pow(w, 0.62) + 0.05 * q.x * open, lo = -0.42 * open * pow(w, 0.8), e = min(up - q.y, q.y - lo); vec2 d = q - look; float r = length(d), a = atan(d.y, d.x);
        // the ball
        vec3 c = mix(vec3(0.34, 0.34, 0.35), vec3(0.12, 0.06, 0.07), smoothstep(0.45, 1.0, length(q * vec2(1., 1.5))));
        float warp = fb(q * 5.) * 1.4, v1 = pow(1. - abs(2. * n(vec2(a * 7. + warp * 3., r * 3.)) - 1.), 12.), v2 = pow(1. - abs(2. * n(vec2(a * 17. - warp * 4., r * 7. + 5.)) - 1.), 9.); c = mix(c, vec3(0.42, 0.02, 0.02), clamp((v1 + 0.6 * v2) * smoothstep(0.40, 0.85, r), 0., 0.9));
        float R = 0.40, t = r / R, fib = fb(vec2(a * 22., r * 5.)) * 0.8 + fb(vec2(a * 60., r * 9.)) * 0.6; vec3 ir = mix(vec3(0.90, 0.62, 0.20), vec3(0.50, 0.10, 0.02), smoothstep(0.25, 0.85, t + 0.25 * (fib - 0.6))) * (0.35 + 1.1 * fib); ir *= 1. - 0.9 * smoothstep(0.80, 1.0, t);
        c = mix(c, ir, smoothstep(1.0, 0.965, t)); c *= mix(1., 0.72, smoothstep(1.12, 1.0, t) * step(1., t));
        float slit = length(d * vec2(mix(2.1, 5.2, pin), 0.95)); c *= smoothstep(0.17, 0.205, slit + 0.02 * fib);
        c *= 0.06 + 0.94 * smoothstep(0.0, 0.42, up - q.y); c *= 0.55 + 0.45 * smoothstep(0., 0.10, q.y - lo); c += vec3(0.85, 0.92, 1.) * (0.9 * smoothstep(0.055, 0.035, length((q - look * 0.5 - vec2(-0.13, 0.17)) * vec2(1., 1.25))) + 0.25 * smoothstep(0.03, 0.0, abs(q.y - lo - 0.02)) * step(lo, q.y));
        // the lids: folds that follow the slit, wet rims, dark skin round them
        float o = -e, k = fb(q * 7.), fold = 0.5 + 0.5 * sin(pow(max(o, 0.), 0.7) * 34. + 3. * k + 1.5 * abs(q.x)); vec3 s = mix(vec3(0.030, 0.026, 0.036), vec3(0.150, 0.120, 0.135), pow(fold, 2.) * (0.3 + 0.7 * k)); s = mix(s, vec3(0.30, 0.09, 0.08), smoothstep(0.045, 0.0, o)); s += vec3(0.30, 0.34, 0.44) * pow(fold, 6.) * smoothstep(0.45, 0., o) * 0.10;
        float edge = length(q * vec2(0.74, 1.05)), alpha = max(smoothstep(-0.004, 0.006, e), smoothstep(1.15, 0.5, edge + 0.35 * k)); gl_FragColor = vec4(mix(s, c * gain, smoothstep(-0.004, 0.006, e)), alpha * seen);
        #include <colorspace_fragment>
      }` });
  const eye = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.6), mat), main = p.main ?? [0, -20, 60]; eye.scale.setScalar(main[2]); eye.position.set(main[0], p.drop ?? -70, main[1]); eye.userData.decor = true; eye.renderOrder = 5; g.add(eye);
  const target = new THREE.Vector3(...((p.target ?? [0, 4, 0]) as [number, number, number]));
  const update = (f: number) => { mat.uniforms.open.value = keyed(p.open ?? [[0, 1]], f); mat.uniforms.pin.value = keyed(p.pin, f); mat.uniforms.seen.value = keyed(p.seen ?? [[0, 1]], f); mat.uniforms.look.value.set(keyed(p.gaze, f, 1), keyed(p.gaze, f, 2)); eye.lookAt(target); };
  update(0); return { object: g, update };
});

vfx.add("nightsky", (p) => {
  const g = new THREE.Group(), r = rng((p.seed ?? 1) * 37), n = p.count ?? 900, pos = new Float32Array(n * 3), col = new Float32Array(n * 3), R0 = 2600;
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, y = r() ** 1.3 * 0.95 + 0.03, q = Math.sqrt(1 - y * y), b = 0.25 + 1.1 * r() ** 4; pos.set([Math.cos(a) * q * R0, y * R0, Math.sin(a) * q * R0], i * 3); col.set([0.8 * b, 0.88 * b, b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ size: p.star ?? 9, vertexColors: true, fog: false, transparent: true, depthWrite: false })); pts.frustumCulled = false; pts.userData.decor = true; g.add(pts);
  if (p.moon) {
    const [x, y, z, s] = p.moon as number[], m = new THREE.Mesh(new THREE.PlaneGeometry(s * 8, s * 8), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { tint: { value: new THREE.Color(p.moonColor ?? "#dfe8ff") }, halo: { value: p.halo ?? 0.5 } },
      vertexShader: "varying vec2 q; void main(){ q = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: `varying vec2 q; uniform vec3 tint; uniform float halo; float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
        void main(){ float s = ${(s as number).toFixed(1)}, r = length(q) / s, disc = smoothstep(1., 0.985, r), m = 0.78 + 0.3 * n(q / s * 2.6 + 4.) - 0.14 * n(q / s * 7.); float a = max(disc, halo * pow(max(0., 1. - r / 4.), 2.6)); gl_FragColor = vec4(tint * mix(1., m, disc), a);
          #include <colorspace_fragment>
        }` })); m.position.set(x, y, z); m.lookAt(0, 6, 20); m.userData.decor = true; m.renderOrder = -1; g.add(m);
  }
  // stars big enough to count, each with the frame it goes out at: [[x, y, z, size, frame], ...]
  const big = ((p.stars ?? []) as number[][]).map(([x, y, z, s, out], k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s * 6, s * 6), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { gain: { value: 1 } }, vertexShader: "varying vec2 q; void main(){ q = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: `varying vec2 q; uniform float gain; void main(){ float r = length(q), a = pow(max(0., 1. - r), 5.) * 0.9 + smoothstep(0.13, 0.09, r) + 0.55 * pow(max(0., 1. - abs(q.x) * 16.), 2.) * pow(max(0., 1. - abs(q.y)), 2.) + 0.55 * pow(max(0., 1. - abs(q.y) * 16.), 2.) * pow(max(0., 1. - abs(q.x)), 2.); gl_FragColor = vec4(vec3(0.93, 0.96, 1.), min(1., a) * gain);
      #include <colorspace_fragment>
    }` })); m.position.set(x, y, z); m.lookAt(0, 4, 14); m.userData.decor = true; g.add(m); return { m, out, k }; });
  return { object: g, update: (f: number) => { for (const { m, out, k } of big) (m.material as THREE.ShaderMaterial).uniforms.gain.value = f < out - 3 ? 0.82 + 0.18 * Math.sin(f * 0.35 + k * 2) : Math.max(0, 1.5 * (1 - (f - out + 3) / 4)); } };
});
