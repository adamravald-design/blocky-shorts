// The Knocker (2026-12-26, "Is everybody home?"): taller than a house, a pale, almost human face sunk into wet black fur. Small staring eyes, a jaw that opens far too wide, very long pale fingers.
// He has to be terrifying for two minutes and lovable for the last twenty seconds: the same model does both with pupil (0 pin .. 1 big and dark), lid, mouth and light.
//   "knocker"  size: height of the closed head in studs. All keys [[f, ...], ...]
//     head [f, x, y, z], look [f, pitch, yaw, roll] degrees (0 = looks along +z), mouth [f, 0..1], pupil [f, 0..1], big [f, 0..1] the eyes come forward out of the dark, lid [f, 0..1], gaze [f, x, y] degrees
//     body [f, x, y, z] the hump of the shoulders, hip [f, x, y, z]; hands [[f, x, y, z]...] x2 the wrists; grip [[f, yaw, pitch, roll, curl, spread, index]...] x2 (0 = fingers along +z, palm down; index 1 = only the first finger straight)
//     quick, idle: see alive.ts. parts "all" | "head". fur: density 0..1. eyeglow
// Pure functions of the frame.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { vfx } from "./index";
import { fbm, keyed, noise, smooth } from "./giant";
import { rng } from "../core/rng";
import { alive, glide } from "./alive";
import { limb, part } from "./stalker";

type K = number[][]; const R = THREE.MathUtils.degToRad, V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z), C = (c: string) => new THREE.Color(c), PW = 2.25;
const G = (x: number, y: number, a: number, b: number) => Math.exp(-((x / a) ** 2) - (y / b) ** 2);
const HW = 0.76, EX = 0.285, EY = 0.25, mline = (x: number) => -0.29 + 0.17 * x * x + 0.16 * x ** 6, half = (x: number) => 0.085 * Math.sqrt(Math.max(0, 1 - (x / HW) ** 2)), DROP = 1.05;
const zAt = (x: number, y: number) => Math.pow(Math.max(0, 1 - Math.abs(x) ** PW - Math.abs(y) ** PW), 1 / PW);

/** where the point (x, y, z) of the round head ends up with the mouth open o, and what is there: in = inside the mouth, lip, socket */
function place(x: number, y: number, z: number, o: number) {
  const ax = Math.abs(x), front = smooth(0.02, 0.45, z), my = mline(x), h = half(x), v = h > 0 ? THREE.MathUtils.clamp((my + h - y) / (2 * h), 0, 1) : y < my ? 1 : 0, inside = h > 0.004 && Math.abs(y - my) < h ? front : 0;
  const lipD = Math.pow(Math.max(0, 1 - (x / HW) ** 2), 0.42), below = Math.max(0, my - h - y), D = (o * DROP * (lipD + (1 - 0.2 * ax - lipD) * smooth(0, 0.5, below)) - (1 - o) * 1.72 * h) * v;
  let d = 0;                                                                                                                                   // how far the skin stands out
  const s = G(ax - EX + 0.12 * (y - EY), y - EY, 0.19, 0.185); d -= 0.12 * G(ax - EX, y - EY + 0.05, 0.24, 0.27) + 0.42 * smooth(0.2, 0.8, s); d += 0.05 * G(ax - EX, y - EY - 0.27, 0.24, 0.06) + 0.025 * G(ax - EX, y - EY + 0.25, 0.18, 0.05);
  d += 0.045 * G(x, y - 0.12, 0.05, 0.2) - 0.14 * G(ax - 0.045 - 0.25 * (0.02 - y) * 0.3, y + 0.02, 0.022, 0.065);                                                         // the thin bridge and two slits: hardly a nose
  d += 0.06 * G(ax - 0.52, y - 0.02, 0.16, 0.12) - 0.16 * G(ax - 0.5, y + 0.2, 0.13, 0.13) * (1 + 0.6 * o) - 0.08 * G(ax - 0.62, y - 0.5, 0.12, 0.25);                                      // cheekbones over starved cheeks
  const dl = Math.abs(y - my) - h, lip = smooth(HW + 0.03, HW - 0.06, ax) * Math.exp(-(((dl - 0.02) / 0.022) ** 2)); d += 0.035 * lip * (1 - 0.6 * o);
  const near = smooth(0.4, 0.05, Math.max(0, dl)) * (1 - (inside ? 1 : 0)); d += 0.011 * Math.sin((Math.atan2(y - my, ax - 0.2) + 0.9 * noise(x * 5, y * 5, 2)) * 21) * near * smooth(0.12, 0.45, ax) * smooth(HW + 0.02, HW - 0.14, ax);
  if (inside) d -= (0.05 + 1.15 * o) * Math.pow(Math.sin(Math.PI * v), 0.55);
  const jaw = smooth(0, 0.35, v * (below + 0.02)) * o, wide = 0.61 * (1 - 0.45 * smooth(0.0, -1, y) * (1 - 0.15 * o)) * (1 + 0.05 * smooth(0.1, 0.7, y)), n = 0.02 * fbm(x * 5, y * 5, z * 5) + 0.006 * fbm(x * 16, y * 16, z * 16);
  return { p: [x * wide * (1 + n), y * 1.02 - D * front - D * (1 - front) * 0.35, z * 0.82 + front * d + n - 0.3 * jaw * front], inside, lip: lip * front, socket: smooth(0.16, 0.5, s) * front, v, front };
}
type Carved = { a: Float32Array; c: Float32Array }; let CARVED: { base: THREE.BufferGeometry; N: number[][]; K: Carved[] } | undefined;
function carve() {
  const g0 = new THREE.BoxGeometry(2, 2, 2, 190, 260, 90); g0.deleteAttribute("uv"); g0.deleteAttribute("normal"); g0.clearGroups(); const base = mergeVertices(g0, 1e-4), P = base.attributes.position, N: number[][] = [], q = new THREE.Color();
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), k = Math.pow(Math.abs(x) ** PW + Math.abs(y) ** PW + Math.abs(z) ** PW, -1 / PW); N.push([x * k, y * k, z * k]); }
  const A = C("#d6d0c8"), B = C("#aba6ac"), L = C("#efe9de"), VEIN = C("#4c465e"), DARK = C("#020102"), GUM = C("#5a1414"), PIT = C("#040102"), FUR = C("#0b0a0f");
  const K = [0, 0.5, 1].map((o) => { const a = new Float32Array(N.length * 3), c = new Float32Array(N.length * 3);
    N.forEach(([x, y, z], i) => { const r = place(x, y, z, o), m = fbm(x * 4, y * 4, z * 4), vein = Math.pow(1 - Math.abs(2 * noise(x * 9 + 3 + fbm(x * 9, y * 9, 1), y * 6, z * 6) - 1), 16), sag = G(Math.abs(x) - EX, y - EY + 0.05, 0.25, 0.24); a.set(r.p, i * 3);
      q.copy(A).lerp(m > 0 ? L : B, Math.min(1, Math.abs(m) * 1.8)).lerp(VEIN, 0.4 * vein * vein).lerp(VEIN, 0.55 * smooth(0.3, 0.9, sag) * r.front).lerp(DARK, r.socket).lerp(GUM, 0.6 * r.lip);
      if (r.inside) { const deep = Math.sin(Math.PI * r.v); q.copy(GUM).lerp(PIT, smooth(0.1, 0.55, deep)); }
      q.lerp(FUR, smooth(0.3, 0.05, z)); c.set([q.r, q.g, q.b], i * 3); }); return { a, c }; });
  return { base, N, K };
}

/** wet black locks: each one is tied to a vertex of a moving skin, springs out of it and hangs */
// coat: "light" = the same coat, about 40% cheaper to draw (measured 2026-12-26): one strip per hair instead of two, 20% fewer, turned towards the camera but lit the way it grew, and no hair painted that is
// outside the picture or on the far side. Needs post.ao.res 0.5 for the rest of the gain. Default "full" keeps older videos as they were.
let LIGHT = false; const tune = { fewer: 0.8, wide: 0.68, aim: 0.6, splay: 0.75, far: 0.85, tip: 0.25 };
function fur(src: THREE.BufferGeometry, pick: number[], len: (i: number, r: () => number) => number, w: number, seed: number, next = 0) {
  const light = LIGHT, NB = light ? 4 : 6, bl = new THREE.BufferGeometry(), p: number[] = [], nn: number[] = [], ix: number[] = [];
  for (let i = 0; i <= NB; i++) { const t = i / NB, k = (1 - t ** 1.6) * (0.65 + 0.7 * Math.sin(Math.min(1, t * 1.7) * Math.PI) * 0.5), z = 0.55 * Math.sin(t * Math.PI * 0.9) * (1 - 0.35 * t); for (const s of [-1, 0, 1]) { p.push(s * k, t, z * 0.3 + (s ? -0.004 : 0.01)); nn.push(s * 0.6, 0.15, 0.8); } }
  for (let i = 0; i < NB; i++) for (const s of [0, 1]) { const a = i * 3 + s; ix.push(a, a + 1, a + 3, a + 1, a + 4, a + 3); }
  if (light) { for (let i = 0; i <= NB; i++) for (const s of [0, 2]) p[(i * 3 + s) * 3] += (s - 1) * tune.tip; ix.length = 0; for (let i = 0; i < NB; i++) { const a = i * 3, b = a + 2; ix.push(a, b, a + 3, b, a + 5, a + 3); } }
  bl.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); bl.setAttribute("normal", new THREE.Float32BufferAttribute(nn, 3)); bl.setIndex(ix);
  const m = new THREE.InstancedMesh(bl, new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.46, metalness: 0.1, side: THREE.DoubleSide }), pick.length), r = rng(seed); m.frustumCulled = false; m.castShadow = true; m.receiveShadow = true; m.userData.part = true;
  const S = pick.map((i) => ({ i, L: len(i, r), w: w * (0.5 + 1.0 * r()), t: next ? r() : 0, j: [r() - 0.5, r() - 0.5, r() - 0.5], k: r() * 9, c: [noise(i * 0.013, 1, seed) - 0.5, noise(i * 0.013, 7, seed) - 0.5] })), tone = [C("#07070b"), C("#15141c"), C("#262430")]; S.forEach((_, i) => m.setColorAt(i, tone[r() < 0.6 ? 0 : r() < 0.7 ? 1 : 2]));
  // black fur never shines white: a hair that brushes past a lamp would flash and bloom over the whole picture (home, shot 36)
  const dim = (h: { fragmentShader: string }) => { h.fragmentShader = h.fragmentShader.replace("#include <opaque_fragment>", "outgoingLight *= min(1.0, 0.3 / max(0.001, max(outgoingLight.r, max(outgoingLight.g, outgoingLight.b))));\n#include <opaque_fragment>"); }; (m.material as THREE.MeshStandardMaterial).onBeforeCompile = dim;
  const lit = new Float32Array(light ? S.length * 3 : 0), aLit = new THREE.InstancedBufferAttribute(lit, 3); if (light) { bl.setAttribute("aLit", aLit); const mt = m.material as THREE.MeshStandardMaterial; mt.side = THREE.FrontSide; mt.shadowSide = THREE.DoubleSide;   // turned to the camera, but lit the way it grew
    mt.onBeforeCompile = (h) => { dim(h); h.vertexShader = h.vertexShader.replace("#include <common>", "#include <common>\nattribute vec3 aLit;").replace("#include <defaultnormal_vertex>", `#include <defaultnormal_vertex>\n transformedNormal = normalMatrix * normalize(aLit + ${tune.splay.toFixed(3)} * sign(normal.x) * normalize(instanceMatrix[0].xyz));`); }; mt.customProgramCacheKey = () => "coat-light"; }
  const all = new Float32Array(light ? S.length * 16 : 0), nrm = new Float32Array(light ? S.length * 3 : 0), tones = light ? Float32Array.from(m.instanceColor!.array as Float32Array) : new Float32Array(0), eye = V(0, 0, 0), inv = new THREE.Matrix4(), pv = new THREE.Matrix4(), frustum = new THREE.Frustum(), ball = new THREE.Sphere(); let dirty = false, shown = S.length;
  if (light) { m.onBeforeShadow = () => { m.count = S.length; }; m.onAfterShadow = () => { m.count = shown; }; }
  const arrange = (cam: THREE.Camera) => {   // called when the scene is about to be drawn: choose and turn the hairs for this camera
    if (!dirty) return; dirty = false; m.updateWorldMatrix(true, false); eye.setFromMatrixPosition(cam.matrixWorld).applyMatrix4(inv.copy(m.matrixWorld).invert()); frustum.setFromProjectionMatrix(pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse).multiply(m.matrixWorld));
    const A = m.instanceMatrix.array as Float32Array, B = m.instanceColor!.array as Float32Array; let c = 0, z = S.length;   // the painted hairs first, the hidden ones last: those only throw their shadow
    for (let i = 0; i < S.length; i++) {
      const o = i * 16, L = S[i].L, w = S[i].w * tune.wide, px = all[o + 12], py = all[o + 13], pz = all[o + 14]; let ex = eye.x - px, ey = eye.y - py, ez = eye.z - pz; const D = Math.hypot(ex, ey, ez); ex /= D; ey /= D; ez /= D;
      ball.center.set(px + all[o + 4] / 2, py + all[o + 5] / 2, pz + all[o + 6] / 2); ball.radius = L * 0.8;
      const hidden = -(ex * nrm[i * 3] + ey * nrm[i * 3 + 1] + ez * nrm[i * 3 + 2]) > tune.far || !frustum.intersectsSphere(ball), k = hidden ? --z : c++, q = k * 16; for (let j = 0; j < 16; j++) A[q + j] = all[o + j]; for (let j = 0; j < 3; j++) B[k * 3 + j] = tones[i * 3 + j]; if (hidden) continue;
      const dx = all[o + 4] / L, dy = all[o + 5] / L, dz = all[o + 6] / L, a = tune.aim, b = (1 - a) / L, side = Math.sign(ex * all[o + 8] + ey * all[o + 9] + ez * all[o + 10]) || 1; for (let j = 0; j < 3; j++) lit[k * 3 + j] = side * all[o + 8 + j] / L; ex = a * ex + b * all[o + 8]; ey = a * ey + b * all[o + 9]; ez = a * ez + b * all[o + 10]; let X = dy * ez - dz * ey, Y = dz * ex - dx * ez, Z = dx * ey - dy * ex; const l = Math.hypot(X, Y, Z); if (l < 1e-3) continue; X /= l; Y /= l; Z /= l;
      A[q] = X * w; A[q + 1] = Y * w; A[q + 2] = Z * w; A[q + 8] = (Y * dz - Z * dy) * L; A[q + 9] = (Z * dx - X * dz) * L; A[q + 10] = (X * dy - Y * dx) * L; }
    shown = c; m.count = c; aLit.needsUpdate = m.instanceMatrix.needsUpdate = m.instanceColor!.needsUpdate = true; };
  const hook = () => { let root: THREE.Object3D = m; while (root.parent) root = root.parent; const set = (root.userData.coats ??= new Set()) as Set<unknown>; if (set.has(arrange)) return; set.add(arrange); const was = root.onBeforeRender as (...a: any[]) => void; root.onBeforeRender = function (this: unknown, ...a: any[]) { was.apply(this, a); arrange(a[2]); } as typeof root.onBeforeRender; };
  const M = new THREE.Matrix4(), q0 = V(0, 0, 0), q1 = V(0, 0, 0), n = V(0, 0, 0), d = V(0, 0, 0), x = V(0, 0, 0), z = V(0, 0, 0);
  return { m, update(f: number, down: THREE.Vector3, puff = 0.62) {
    const P = src.attributes.position, Q = src.attributes.normal;
    S.forEach((s, i) => { n.fromBufferAttribute(Q as THREE.BufferAttribute, s.i); q0.fromBufferAttribute(P as THREE.BufferAttribute, s.i); if (next) { q1.fromBufferAttribute(P as THREE.BufferAttribute, s.i + next); q0.lerp(q1, s.t); } d.copy(n).multiplyScalar(puff).add(down); d.x += 0.9 * s.c[0] + 0.45 * s.j[0] + 0.05 * Math.sin(f * 0.06 + s.k); d.y += 0.35 * s.j[1]; d.z += 0.9 * s.c[1] + 0.45 * s.j[2] + 0.05 * Math.cos(f * 0.05 + s.k); d.normalize(); x.crossVectors(d, n); if (x.lengthSq() < 1e-5) x.set(1, 0, 0); x.normalize(); z.crossVectors(x, d);
      M.makeBasis(x.multiplyScalar(s.w), d.multiplyScalar(s.L), z.multiplyScalar(s.L)); M.setPosition(q0.x - n.x * s.w * 0.6, q0.y - n.y * s.w * 0.6, q0.z - n.z * s.w * 0.6); if (light) { M.toArray(all, i * 16); nrm[i * 3] = n.x; nrm[i * 3 + 1] = n.y; nrm[i * 3 + 2] = n.z; } else m.setMatrixAt(i, M); }); if (light) { dirty = true; hook(); } else m.instanceMatrix.needsUpdate = true; } };
}

function head(p: Record<string, any>) {
  LIGHT = p.coat === "light"; if (LIGHT) p = { ...p, fur: (p.fur ?? 1) * tune.fewer };
  const S = (p.size ?? 9) / 2, g = new THREE.Group(); CARVED ??= carve(); const { base, N } = CARVED, KK = CARVED.K, geo = base.clone(), pos = new THREE.BufferAttribute(new Float32Array(N.length * 3), 3), col = new THREE.BufferAttribute(new Float32Array(N.length * 3), 3); geo.setAttribute("position", pos); geo.setAttribute("color", col);
  const hide = new THREE.MeshStandardMaterial({ color: "#ffffff", vertexColors: true, roughness: 0.42 }); hide.onBeforeCompile = (h) => { h.fragmentShader = h.fragmentShader.replace("#include <opaque_fragment>", "#include <opaque_fragment>\n gl_FragColor.rgb *= smoothstep(0.004, 0.09, max(vColor.r, max(vColor.g, vColor.b)));"); };   // holes and throat swallow the light
  g.add(part(new THREE.Mesh(geo, hide))); const r = rng(77);
  // eyes: too small for their holes, wet, never blinking, not quite the same size
  const eyes = [-1, 1].map((s) => { const e = new THREE.Group(), rad = (s < 0 ? 0.088 : 0.079) * S, at = place(s * EX, EY, zAt(EX, EY), 0).p; e.position.set(at[0] * S, at[1] * S, (at[2] + 0.05) * S); e.userData.z = at[2];
    const ball = new THREE.SphereGeometry(rad, 40, 30), bc = new Float32Array(ball.attributes.position.count * 3), q = new THREE.Color(); for (let i = 0; i < bc.length / 3; i++) { const v = V(0, 0, 0).fromBufferAttribute(ball.attributes.position as THREE.BufferAttribute, i).divideScalar(rad), an = Math.atan2(v.y, v.x), out = Math.hypot(v.x, v.y), w = Math.pow(1 - Math.abs(2 * noise(an * 4 + 2 * noise(v.x * 4, v.y * 4, 1), out * 2, s + 5) - 1), 7); q.set("#f2ecdc").lerp(C("#a81818"), 0.8 * w * smooth(0.35, 0.95, out)).lerp(C("#7a3a30"), 0.6 * smooth(0.75, 1, out)); bc.set([q.r, q.g, q.b], i * 3); }
    ball.setAttribute("color", new THREE.BufferAttribute(bc, 3)); const glow = p.eyeglow ?? 0.5, look = new THREE.Group(); look.add(new THREE.Mesh(ball, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.08, emissive: C("#fff0d0"), emissiveIntensity: glow })));
    const cap = (c: string, k: number, em = 0) => { const cg = new THREE.RingGeometry(0.0005, 1, 40, 10); const cm = new THREE.Mesh(new THREE.BufferGeometry().copy(cg as THREE.BufferGeometry), new THREE.MeshStandardMaterial({ color: c, roughness: 0.05, emissive: C(c), emissiveIntensity: em })), src = cg.attributes.position; look.add(cm);
      return (ang: number) => { const P = cm.geometry.attributes.position, Q = cm.geometry.attributes.normal; for (let i = 0; i < P.count; i++) { const x = src.getX(i), y = src.getY(i), l = Math.hypot(x, y) || 1e-6, a = l * ang, sx = (x / l) * Math.sin(a), sy = (y / l) * Math.sin(a), c2 = Math.cos(a); P.setXYZ(i, sx * rad * k, sy * rad * k, c2 * rad * k); Q.setXYZ(i, sx, sy, c2); } P.needsUpdate = Q.needsUpdate = true; }; };
    const iris = cap("#d8a83a", 1.006, 0.45), pupil = cap("#020203", 1.012), lid = part(new THREE.Mesh(new THREE.SphereGeometry(rad * 1.07, 30, 20, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: "#6e6668", roughness: 0.5, side: THREE.DoubleSide }))); e.add(look, lid);
    const glint = new THREE.Mesh(new THREE.SphereGeometry(rad * 0.12, 10, 8), new THREE.MeshBasicMaterial({ color: "#ffffff" })); glint.position.set(-rad * 0.32, rad * 0.36, rad * 0.9); e.add(glint); g.add(e); return { e, look, iris, pupil, lid, glint }; });
  // teeth: long needles in two crowded rows, none the same
  const tooth = new THREE.CylinderGeometry(0.02, 0.5, 1, 9, 7).translate(0, 0.5, 0); { const P = tooth.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i); P.setZ(i, P.getZ(i) - 1.5 * y * y * 0.5); } tooth.computeVertexNormals(); }
  const T: { x: number; up: boolean; back: number; L: number; w: number; t: number }[] = []; for (const up of [true, false]) for (const back of [0, 1, 2]) { const n = [27, 23, 19][back]; for (let k = 0; k < n; k++) { const x = -0.7 + (1.4 * (k + 0.5 + (r() - 0.5) * 0.6)) / n; T.push({ x, up, back, L: (0.13 + 0.2 * r() * r() + (r() < 0.14 ? 0.12 : 0)) * (1 - 0.5 * (x / HW) ** 2), w: 0.03 + 0.014 * r(), t: (r() - 0.5) * 0.34 }); } }
  const rows = new THREE.InstancedMesh(tooth, new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.14, emissive: C("#c8b890"), emissiveIntensity: p.teethglow ?? 0.06 }), T.length); rows.frustumCulled = false; rows.castShadow = true; rows.userData.decor = true; T.forEach((_, i) => rows.setColorAt(i, C("#efe6cc").lerp(C("#7a5426"), r() * r()))); g.add(rows);
  const spit = new THREE.MeshStandardMaterial({ color: "#d8dcdc", roughness: 0.05, transparent: true, opacity: 0.5 }), strings = [-0.5, -0.33, -0.1, 0.16, 0.29, 0.52].map((x, i) => { const s = part(new THREE.Mesh(new THREE.CylinderGeometry(0.009 * S, 0.004 * S, 1, 6), spit)); s.userData = { x, k: [0.45, 0.95, 0.35, 0.6, 1, 0.5][i], part: true }; g.add(s); return s; });
  // the ruff round the face, long over the back
  const all: number[] = []; N.forEach(([x, y, z], i) => { if (z < 0.12 + 0.56 * smooth(0.05, 0.92, y) - 0.25 * smooth(-0.35, -0.7, y) + 0.06 * (r() - 0.5)) all.push(i); }); const pick: number[] = []; const want = Math.round(6500 * (p.fur ?? 1)); while (pick.length < want) pick.push(all[Math.floor(r() * all.length)]);
  const ruff = fur(geo, pick, (i, q) => S * (0.34 + 0.55 * q()) * (N[i][2] > 0.18 ? 0.7 : 1.15), 0.015 * S, 5); g.add(ruff.m);
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), IQ = new THREE.Quaternion(); let was = -1;
  const update = (f: number) => {
    const o = keyed(p.mouth, f);
    if (o !== was) { was = o; const k = o < 0.5 ? 0 : 1, t = o * 2 - k, A = KK[k], B = KK[k + 1], a = pos.array as Float32Array, c = col.array as Float32Array; for (let i = 0; i < a.length; i++) { a[i] = (A.a[i] + (B.a[i] - A.a[i]) * t) * S; c[i] = A.c[i] + (B.c[i] - A.c[i]) * t; } pos.needsUpdate = col.needsUpdate = true; geo.computeVertexNormals();
      T.forEach((t2, i) => { const my = mline(t2.x), h = half(t2.x) * (1 + 0.02), y = my + (t2.up ? h : -h), w = place(t2.x, y, zAt(t2.x, y), o).p, L = t2.L * (0.62 + 0.75 * o); Q.setFromEuler(E.set(t2.up ? Math.PI - 0.12 - 0.12 * t2.back : 0.12 + 0.1 * t2.back - 0.25 * o, Math.asin(t2.x * 0.85) * (t2.up ? 1 : 1), t2.t + (t2.up ? 1 : -1) * t2.x * 0.3, "YXZ")); M.compose(V(w[0] * S, (w[1] + (t2.up ? 0.015 : -0.015)) * S, (w[2] - 0.035 - 0.085 * t2.back) * S), Q, V(t2.w * S, L * S, t2.w * S)); rows.setMatrixAt(i, M); }); rows.instanceMatrix.needsUpdate = true;
      for (const s of strings) { const x = s.userData.x, my = mline(x), h = half(x), A2 = place(x, my + h, zAt(x, my + h), o).p, B2 = place(x, my - h, zAt(x, my - h), o).p, full = A2[1] - B2[1], L = Math.max(0.01, full * s.userData.k); s.visible = o > 0.15; s.scale.y = L * S; s.position.set(A2[0] * S, (A2[1] - L / 2) * S, (A2[2] + (B2[2] - A2[2]) * s.userData.k * 0.5 - 0.02) * S); } }
    const pu = keyed(p.pupil ?? [[0, 0.1]], f), li = keyed(p.lid ?? [[0, 0]], f), gx = keyed(p.gaze ?? [[0, 0, 0]], f, 1), gy = keyed(p.gaze ?? [[0, 0, 0]], f, 2);
    const big = keyed(p.big ?? [[0, 0]], f); eyes.forEach((e, i) => { const k = 0.44 + 1.16 * big; e.e.scale.setScalar(k); e.e.position.z = (e.e.userData.z + 0.02 + 0.1 * big) * S; e.iris(0.42 + 0.72 * pu); e.pupil(0.13 + 0.66 * pu); e.glint.scale.setScalar(1 + 1.3 * big); e.look.rotation.set(R(-gy), R(gx) + (i ? -0.05 : 0.05), 0); e.lid.rotation.x = -Math.PI * 0.32 + li * Math.PI * 0.62; });
    IQ.copy(g.quaternion).invert(); ruff.update(f, V(0, -1, -0.1).applyQuaternion(IQ), 0.85);
  };
  return { g, update };
}

vfx.add("knocker", (p) => {
  const g = new THREE.Group(), S = p.size ?? 9, H = head(p), all = p.parts !== "head"; g.add(H.g); const D = (p.fur ?? 1) * (p.coat === "light" ? tune.fewer : 1), skin: [string, string] = ["#cdc6be", "#8a838c"], ink: [string, string] = ["#08070b", "#15131a"];
  const body = p.body ?? [[0, 0, 22, -12]], hip = p.hip ?? [[0, 0, 9, -22]], hands: K[] = p.hands ?? [[[0, -12, 0.6, 0]], [[0, 12, 0.6, 0]]], grip: K[] = p.grip ?? [[[0, 0, 0, 0, 0.2, 1, 0]], [[0, 0, 0, 0, 0.2, 1, 0]]];
  const pose = alive({ head: p.head, look: p.look, body, hands, quick: p.quick, idle: p.idle }, S / 22, 3), v3 = (a: number[]) => V(a[0], a[1], a[2]), key = (k: K, f: number) => V(glide(k, f, 1), glide(k, f, 2), glide(k, f, 3));
  const fade = (l: ReturnType<typeof limb>, rowsN: number, sides: number, at: number, to: [string, string], dark0 = 1.1) => { const c = l.mesh.geometry.attributes.color as THREE.BufferAttribute, q = new THREE.Color(), a = C(to[0]), b = C(to[1]); for (let i = 0; i < rowsN; i++) for (let j = 0; j <= sides; j++) { const k = i * (sides + 1) + j, t = i / (rowsN - 1), m = noise(i * 0.3, (j % sides) * 0.7, at * 9), s = smooth(at - 0.12, at + 0.12, t); q.setRGB(c.getX(k), c.getY(k), c.getZ(k)).lerp(a.clone().lerp(b, m), s).lerp(C("#0a0809"), smooth(dark0 - 0.04, dark0 + 0.02, t)); c.setXYZ(k, q.r, q.g, q.b); } return l; };
  const neck = limb(60, 24, 0.05, 9, 1, ink), torso = limb(80, 34, 0.08, 8, 2, ink), arms = [0, 1].map((k) => fade(limb(110, 18, 0.22, 36, 5 + k, ink), 110, 18, 0.56, skin)), fingers = [0, 1].flatMap((k) => [0, 1, 2, 3, 4].map((j) => fade(limb(44, 12, 0.42, 14, 20 + k * 5 + j, skin), 44, 12, -1, skin, 0.84))), palms = [0, 1].map((k) => limb(24, 16, 0.1, 9, 40 + k, skin));
  const bind = (l: ReturnType<typeof limb>, rowsN: number, sides: number, a: number, b: number, n: number, len: (t: number, q: () => number) => number, seed: number) => { const r = rng(seed), pick = Array.from({ length: Math.round(n * D) }, () => Math.floor((a + (b - a) * r()) * (rowsN - 2)) * (sides + 1) + Math.floor(r() * sides)); return fur(l.mesh.geometry, pick, (i, q) => S * len(Math.floor(i / (sides + 1)) / (rowsN - 1), q), 0.012 * S, seed + 1, sides + 1); };
  g.add(neck.mesh); const coat = [bind(neck, 60, 24, 0.22, 1, 2600, (_, q) => 0.3 + 0.4 * q(), 91)];
  if (all) { g.add(torso.mesh, ...arms.map((a) => a.mesh), ...fingers.map((a) => a.mesh), ...palms.map((a) => a.mesh)); coat.push(bind(torso, 80, 34, 0, 1, 9000, (t, q) => 0.35 + 0.5 * q() + 0.25 * t, 93), ...arms.map((a, k) => bind(a, 110, 18, 0.02, 0.6, 3000, (t, q) => (0.3 + 0.4 * q()) * (1 - 0.45 * smooth(0.35, 0.6, t)), 95 + 2 * k))); }
  g.add(...coat.map((c) => c.m)); const down = V(0, -1, 0);
  const back = new THREE.Object3D();
  const update = (f: number) => {   // his left and right follow the way he faces
    const P = pose(f), h = v3(P.head), b = v3(P.body), hp = key(hip, f); back.position.copy(b); back.rotation.y = Math.atan2(b.x - hp.x, b.z - hp.z); const side = (x: number, y: number, z: number) => V(x, y, z).applyEuler(back.rotation);
    H.g.position.copy(h); H.g.rotation.set(R(P.look[0]), R(P.look[1]), R(P.look[2]), "YXZ"); H.g.updateMatrix(); H.update(f);
    const n0 = h.clone().add(V(0, 0.05, -0.28).applyEuler(H.g.rotation).multiplyScalar(S)), away = V(0, 0.2, -1).applyEuler(H.g.rotation).normalize(), dd = n0.distanceTo(b);
    neck.shape([[n0, 0.2 * S], [n0.clone().addScaledVector(away, dd * 0.25), 0.24 * S], [n0.clone().lerp(b, 0.6).add(V(0, dd * 0.12, 0)), 0.34 * S], [b, 0.52 * S]]);
    if (all) {
      torso.shape([[b.clone().add(V(0, 0.1 * S, 0.3 * S)), 0.3 * S], [b.clone(), (0.66 + 0.025 * P.breath) * S], [b.clone().lerp(hp, 0.4), (0.74 + 0.03 * P.breath) * S], [b.clone().lerp(hp, 0.8), 0.6 * S], [hp, 0.4 * S]]);
      [-1, 1].forEach((s, k) => {
        const w = v3(P.hands[k]), sh = b.clone().add(side(s * 0.62 * S, 0.02 * S, 0.1 * S)), span = sh.distanceTo(w), el = sh.clone().lerp(w, 0.48).add(side(s * 0.32 * S, 0.1 * S + 0.12 * span, -0.12 * S)); arms[k].shape([[b.clone().add(side(s * 0.2 * S, 0, 0)), 0.34 * S], [sh, 0.24 * S], [el, 0.115 * S], [el.clone().lerp(w, 0.55), 0.085 * S], [w, 0.066 * S]]);
        const q = grip[k], e = new THREE.Euler(R(glide(q, f, 2)), R(glide(q, f, 1)), R(glide(q, f, 3)), "YXZ"), curl = glide(q, f, 4), spr = glide(q, f, 5), idx = glide(q, f, 6), dir = (x: number, y: number, z: number) => V(x, y, z).applyEuler(e), kn = w.clone().addScaledVector(dir(0, 0.05, 1), 0.2 * S);
        palms[k].shape([[w.clone().addScaledVector(dir(0, 0, -1), 0.03 * S), 0.06 * S], [w.clone().addScaledVector(dir(0, 0.03, 1), 0.1 * S), 0.085 * S], [kn, 0.075 * S]]);
        for (let j = 0; j < 5; j++) { const th = j === 4, jj = s < 0 ? 1.5 - j : j - 1.5, c = th ? 0.25 + 0.5 * curl : j === 0 ? curl * (1 - idx) : curl + (1 - curl) * idx * 0.9, tap = 0.06 * Math.pow(Math.max(0, Math.sin(f * 0.085 - j * 0.6 + k * 2)), 8) * (1 - idx), L = S * (th ? 0.36 : [0.56, 0.62, 0.58, 0.46][j]), side = th ? (s < 0 ? 1 : -1) * 0.95 : jj * 0.2 * spr;
          let a = th ? 0.1 : -0.18 + 0.5 * c, pt = th ? w.clone().addScaledVector(dir((s < 0 ? 1 : -1) * 0.06, 0, 0.07), S) : kn.clone().addScaledVector(dir(jj * 0.052, 0, 0), S); const pts: [THREE.Vector3, number][] = [[pt.clone(), 0.043 * S]]; [0.4, 0.34, 0.26].forEach((l, m) => { a += m ? (0.28 + 1.25 * c) * (1 - 0.8 * (j === 0 ? idx : 0)) - tap : 0; const dv = dir(Math.sin(side) * Math.cos(a), -Math.sin(a), Math.cos(side) * Math.cos(a)); pt = pt.clone().addScaledVector(dv, l * L); pts.push([pt, [0.036, 0.029, 0.006][m] * S]); }); fingers[k * 5 + j].shape(pts); }
      });
    }
    coat.forEach((c) => c.update(f, down));
  };
  g.add(back); g.userData.mounts = { mouth: H.g, back }; g.userData.flesh = [["head", H.g], ["neck", neck.mesh], ...(all ? [["torso", torso.mesh], ["arm", arms[0].mesh], ["arm", arms[1].mesh], ["hand", palms[0].mesh], ["hand", palms[1].mesh], ...fingers.map((a) => ["finger", a.mesh])] : [])];   // the no-trespassing check tests these against walls and roofs
    // people hang from his teeth or ride on his shoulders ("carried" on an actor)
  if (p.turn) { g.rotation.y = R(p.turn[0]); g.position.set(p.turn[1] ?? 0, p.turn[2] ?? 0, p.turn[3] ?? 0); }
  update(0); return { object: g, update };
});
