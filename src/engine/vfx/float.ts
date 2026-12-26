// Weightless things (2026-12-22, "Gravity Turns Off At Noon").
//   "mover"  a whole object made of prop items, built round (0, 0, 0), travelling as one body: items; keys [[f, x, y, z, rx, ry, rz], ...]
//            (degrees; ease "smooth" default | "linear" | "catmull"), bob [height, period, phase], tilt [degrees, period, phase]
//   "rope"   a twisted rope between two moving points: a, b = keys [[f, x, y, z], ...], bobA / bobB [height, period, phase], r, sag (how far it hangs),
//            wave (sideways ripple of a loose rope), colors [light, dark], frays (loose hairs), snap: frame it breaks in the middle (the ends whip apart)
//            belt: "a" | "b" = a loop round somebody's waist at that end
//   "clock"  hands for a clock face: pos, r, yaw, time [[f, seconds since midnight], ...]; the second hand ticks; danger [s0, s1] = red wedge on the dial
// Pure functions of the frame.
import * as THREE from "three";
import { vfx } from "./index";
import { keyed } from "./giant";
import { rng } from "../core/rng";

const D = THREE.MathUtils.degToRad;
type Wave = [number, number, number?] | undefined;
const wave = (w: Wave, f: number) => (w ? w[0] * Math.sin(2 * Math.PI * (f / w[1] + (w[2] ?? 0))) : 0);
const linear = (k: number[][], f: number, at: number) => {
  if (f <= k[0][0]) return k[0][at] ?? 0;
  for (let i = 1; i < k.length; i++) if (f <= k[i][0]) return THREE.MathUtils.lerp(k[i - 1][at] ?? 0, k[i][at] ?? 0, (f - k[i - 1][0]) / Math.max(1e-6, k[i][0] - k[i - 1][0]));
  return k[k.length - 1][at] ?? 0;
};
const read = (k: number[][], f: number, at: number, ease?: string) => (ease === "linear" ? linear(k, f, at) : keyed(k.map((q) => [q[0], q[at] ?? 0]), f));

vfx.add("mover", (p, seed) => {
  const inner = vfx.get("props")(p, seed), keys = p.keys as number[][];
  inner.object.userData.collide = { kind: "vfx", type: "props", index: 0, mover: true };   // the collision check reads its parts like any other props
  const update = (f: number, camera?: THREE.Camera) => {
    inner.update(f, camera as never);
    const v = [1, 2, 3, 4, 5, 6].map((a) => read(keys, f, a, p.ease)), t = p.tilt as Wave;
    inner.object.position.set(v[0], v[1] + wave(p.bob, f), v[2]);
    inner.object.rotation.set(D(v[3] + wave(t, f)), D(v[4]), D(v[5] + (t ? wave([t[0] * 0.7, t[1] * 1.3, (t[2] ?? 0) + 0.2], f) : 0)), "YXZ");
  };
  update(0); return { object: inner.object, update };
});

/** a loop round a blocky waist (2 x 1 studs): a rounded rectangle */
const loop = () => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 48 }, (_, i) => { const a = (i / 48) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), q = (v: number) => Math.sign(v) * Math.pow(Math.abs(v), 0.36); return new THREE.Vector3(1.12 * q(c), 0, 0.63 * q(s)); }), true), 120, 0.115, 8, true);

const SEG = 56, RAD = 10;
const ropeMesh = (r: number, colors: string[], turns: number) => {
  const g = new THREE.BufferGeometry(), n = (SEG + 1) * (RAD + 1), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), idx: number[] = [], a = new THREE.Color(colors[0]), b = new THREE.Color(colors[1]), c = new THREE.Color();
  for (let i = 0; i <= SEG; i++) for (let j = 0; j <= RAD; j++) {
    const s = 0.5 + 0.5 * Math.sin((j / RAD) * Math.PI * 4 + i * turns); c.copy(b).lerp(a, THREE.MathUtils.smoothstep(s, 0.12, 0.6)); col.set([c.r, c.g, c.b], (i * (RAD + 1) + j) * 3);
    if (i < SEG && j < RAD) { const k = i * (RAD + 1) + j; idx.push(k, k + RAD + 1, k + 1, k + 1, k + RAD + 1, k + RAD + 2); }
  }
  g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, side: THREE.DoubleSide })); m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false;
  const T = new THREE.Vector3(), N = new THREE.Vector3(), B = new THREE.Vector3(), P0 = new THREE.Vector3(), P1 = new THREE.Vector3();
  /** lay the rope along a curve; thin(t) scales its thickness */
  const lay = (at: (t: number, o: THREE.Vector3) => THREE.Vector3, thin: (t: number) => number) => {
    for (let i = 0; i <= SEG; i++) {
      const t = i / SEG; at(Math.max(0, t - 0.01), P0); at(Math.min(1, t + 0.01), P1); T.subVectors(P1, P0).normalize();
      N.set(0.13, 0.07, 1).cross(T); if (N.lengthSq() < 1e-4) N.set(1, 0, 0); N.normalize(); B.crossVectors(T, N); at(t, P0);
      for (let j = 0; j <= RAD; j++) { const q = (j / RAD) * Math.PI * 2, lump = 1 + 0.16 * Math.sin(q * 2 + i * turns), k = r * lump * thin(t); const o = (i * (RAD + 1) + j) * 3;
        pos[o] = P0.x + (N.x * Math.cos(q) + B.x * Math.sin(q)) * k; pos[o + 1] = P0.y + (N.y * Math.cos(q) + B.y * Math.sin(q)) * k; pos[o + 2] = P0.z + (N.z * Math.cos(q) + B.z * Math.sin(q)) * k; }
    }
    g.attributes.position.needsUpdate = true; g.computeVertexNormals();
  };
  return { m, lay };
};

vfx.add("rope", (p, seed) => {
  const g = new THREE.Group(), R = rng(seed + 3), r = (p.r as number) ?? 0.13, colors = (p.colors as string[]) ?? ["#f0dcae", "#a8804a"], A = p.a as number[][], Bk = p.b as number[][], snap = p.snap as number | undefined;
  const len = Math.hypot(...[1, 2, 3].map((k) => Bk[Bk.length - 1][k] - A[0][k])) || 1, turns = Math.max(0.55, (len / SEG) * 1.7 / Math.max(0.05, r) * 0.55);
  const main = ropeMesh(r, colors, Math.min(1.4, turns)), rest = snap !== undefined ? ropeMesh(r, colors, Math.min(1.4, turns)) : undefined; g.add(main.m); if (rest) g.add(rest.m);
  const hairs = Array.from({ length: (p.frays as number) ?? 0 }, () => { const L = 0.16 + R() * 0.5, m = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.017, L, 5).translate(0, L / 2, 0), new THREE.MeshStandardMaterial({ color: R() > 0.5 ? colors[0] : colors[1], roughness: 1 })); m.rotation.set(R() * 2.4 - 1.2, R() * 6.3, R() * 2.4 - 1.2); g.add(m); return { m, t: 0.5 + (R() - 0.5) * 0.24 * (R() < 0.7 ? 0.5 : 1), a: R() * 6.3 }; });
  const belt = p.belt ? new THREE.Group() : undefined;
  if (belt) { for (const dy of [-0.13, 0.13]) { const t = new THREE.Mesh(loop(), new THREE.MeshStandardMaterial({ color: colors[0], roughness: 0.95 })); t.position.y = dy; t.castShadow = true; belt.add(t); }
    const k = new THREE.Mesh(new THREE.IcosahedronGeometry(0.27, 2), new THREE.MeshStandardMaterial({ color: colors[1], roughness: 0.95 })); k.position.set(0, 0, 0.68); belt.add(k); belt.rotation.y = D((p.beltYaw as number) ?? 0); g.add(belt); }
  const a = new THREE.Vector3(), b = new THREE.Vector3(), sag = (p.sag as number) ?? 0, side = (p.wave as number) ?? 0, off = D((p.beltYaw as number) ?? 0);
  const whole = (f: number) => (t: number, o: THREE.Vector3) => { o.lerpVectors(a, b, t); const e = 4 * t * (1 - t); o.y -= sag * e; const w = side * e; o.x += w * Math.sin(t * 9 + f * 0.09); o.z += w * 0.7 * Math.cos(t * 7 + f * 0.07); return o; };
  const update = (f: number) => {
    a.set(read(A, f, 1, p.ease), read(A, f, 2, p.ease) + wave(p.bobA, f), read(A, f, 3, p.ease)); b.set(read(Bk, f, 1, p.ease), read(Bk, f, 2, p.ease) + wave(p.bobB, f), read(Bk, f, 3, p.ease));
    if (belt) { const e = p.belt === "a" ? a : b; belt.position.copy(e); e.x += Math.sin(off) * 0.68; e.z += Math.cos(off) * 0.68; }
    const curve = whole(f);
    if (snap === undefined || f < snap) {
      const wear = (p.frays as number) ? (t: number) => 1 - (snap !== undefined ? 0.35 + 0.4 * Math.min(1, Math.max(0, f / snap)) : 0.35) * Math.exp(-Math.pow((t - 0.5) / 0.05, 2)) : () => 1;
      main.lay(curve, wear); if (rest) rest.m.visible = false; hairs.forEach((h) => { h.m.visible = true; curve(h.t, h.m.position); });
    } else {
      // broken: each half keeps its own end and curls away from the break
      const k = f - snap, L = Math.max(1.5, (p.free as number) ?? a.distanceTo(b)) / 2, ease = 1 - Math.exp(-k / 5), whip = Math.exp(-k / 14);
      const low = (t: number, o: THREE.Vector3) => { const h = 1 - ease; o.set(a.x + (b.x - a.x) * 0.5 * t * h + ease * (Math.sin(t * 5 + k * 0.5) * 0.9 * whip * t + t * L * 0.55), a.y + L * t * h + ease * (0.5 * Math.sin(Math.PI * t) * L * 0.7 * whip + 0.1 * t), a.z + Math.sin(t * 7 - k * 0.6) * 0.5 * whip * t * ease + t * 0.5 * ease); return o; };
      const high = (t: number, o: THREE.Vector3) => { o.set(b.x + Math.sin(t * 6 - k * 0.45) * t * (0.25 + 0.8 * whip), b.y - L * t * (0.92 - 0.3 * whip), b.z + Math.cos(t * 5 - k * 0.38) * t * (0.2 + 0.5 * whip)); return o; };
      const tip = (t: number) => (t > 0.9 ? 1 + (t - 0.9) * 5 : 1); main.lay(low, tip); rest!.m.visible = true; rest!.lay(high, tip);
      hairs.forEach((h, i) => (i % 2 ? low : high)(1, h.m.position));
    }
  };
  update(0); return { object: g, update };
});

vfx.add("clock", (p) => {
  const g = new THREE.Group(), r = (p.r as number) ?? 4; g.position.set(...(p.pos as [number, number, number])); g.rotation.y = D(p.yaw ?? 0);
  const mat = (c: string, glow = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.4, metalness: 0.1, emissive: new THREE.Color(c), emissiveIntensity: glow });
  const hand = (w: number, L: number, back: number, z: number, m: THREE.Material, tip = true) => { const h = new THREE.Group(), b = new THREE.Mesh(new THREE.BoxGeometry(w, L + back, 0.12), m); b.position.y = (L - back) / 2; h.add(b); if (tip) { const t = new THREE.Mesh(new THREE.ConeGeometry(w * 1.3, w * 3, 4), m); t.position.y = L + w; t.scale.z = 0.3; h.add(t); } h.position.z = z; h.traverse((o) => (o.castShadow = true)); g.add(h); return h; };
  if (p.danger) { const [s0, s1] = p.danger as [number, number], w = new THREE.Mesh(new THREE.RingGeometry(r * 0.16, r * 0.72, 40, 1, Math.PI / 2 - (s1 / 60) * Math.PI * 2, ((s1 - s0) / 60) * Math.PI * 2), mat("#e8402c", 0.25)); w.position.z = 0.04; g.add(w); }
  const H = hand(r * 0.085, r * 0.44, r * 0.1, 0.14, mat("#1c2434")), M = hand(r * 0.065, r * 0.68, r * 0.12, 0.27, mat("#1c2434")), S = hand(r * 0.03, r * 0.74, r * 0.2, 0.4, mat("#d8281c", 0.2), false);
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.08, r * 0.08, 0.6, 24).rotateX(Math.PI / 2), mat("#d8a840")); disc.position.z = 0.2; g.add(disc);
  const time = p.time as number[][];
  const update = (f: number) => {
    const s = linear(time, f, 1), whole = Math.floor(s), k = Math.min(1, (s - whole) * 5), tick = whole - 1 + k + 0.18 * Math.sin(k * Math.PI);   // jumps on the second, with a tiny overshoot
    S.rotation.z = -((tick % 60) / 60) * Math.PI * 2; M.rotation.z = -((s / 60) % 60 / 60) * Math.PI * 2; H.rotation.z = -((s / 3600) % 12 / 12) * Math.PI * 2;
  };
  update(0); return { object: g, update };
});

const CurveBase = THREE.Curve as unknown as new () => THREE.Curve<THREE.Vector3>;   // three's types hide this constructor
// A giant laid rope: three fat strands really wound round each other. x, z, y0..y1, r (whole radius), turn (studs for one full twist), slip [[f, y], ...] moves it up or down
vfx.add("bigrope", (p) => {
  const g = new THREE.Group(), R = p.r ?? 1.1, y0 = p.y0 ?? 0, y1 = p.y1 ?? 120, turn = p.turn ?? 6.5, cols = (p.colors as string[]) ?? ["#ecd09a", "#dcb878", "#f4dcaa"], rs = R * 0.56, off = R * 0.52, n = Math.ceil(((y1 - y0) / turn) * 22);
  for (let k = 0; k < 3; k++) {
    class Helix extends CurveBase { getPoint(t: number, o = new THREE.Vector3()) { const y = y0 + (y1 - y0) * t, a = (y / turn + k / 3) * Math.PI * 2; return o.set(Math.cos(a) * off, y, Math.sin(a) * off); } getPointAt(t: number, o?: THREE.Vector3) { return this.getPoint(t, o); } getTangentAt(t: number, o?: THREE.Vector3) { return this.getTangent(t, o); } }
    const geo = new THREE.TubeGeometry(new Helix(), n, rs, 16), P = geo.attributes.position, N = geo.attributes.normal, c = new Float32Array(P.count * 3), base = new THREE.Color(cols[k % cols.length]), dark = new THREE.Color("#8a5c2c"), q = new THREE.Color();
    for (let i = 0; i < P.count; i++) { const d = Math.hypot(P.getX(i), P.getZ(i)), ring = i % 17, yarn = 0.5 + 0.5 * Math.cos((ring / 16) * Math.PI * 2 * 5 + Math.floor(i / 17) * 0.55); q.copy(base).lerp(dark, 0.8 * Math.pow(Math.max(0, 1 - (d - off * 0.6) / (R * 0.55)), 1.5) + 0.2 * yarn); c.set([q.r, q.g, q.b], i * 3); void N; }   // dark in the grooves, thin yarns along each strand
    geo.setAttribute("color", new THREE.BufferAttribute(c, 3)); const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 })); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.userData.part = true; g.add(m);
  }
  g.position.set(p.x ?? 0, 0, p.z ?? 0); const s = p.slip as number[][] | undefined;
  return { object: g, update: (f) => { if (s) g.position.y = read(s, f, 1); } };
});
