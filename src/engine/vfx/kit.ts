// The premium asset kit: turned, rounded, richly built pieces for "props" items (shape: ...).
//   "lathe"  profile: [[r, y], ...] turned round its axis (48 sides): poles with rings, finials, domes, flared spires, jars, shields.
//            corners stay crisp when a point is doubled; round: 0.1 softens every corner instead
//   "tree"   size [crown radius, height]: a trunk with branches and thousands of single leaves. colors: [..], leaf: size, count, bare: 0..1
//            form: "cypress" = a slim dark flame of a tree, "pine", "palm" (lean: degrees); snow: 0..1 = snow on the upper sides
//   "hills"  size [length, height, depth]: a long ridge with spurs and gullies, colour varying with slope and height
//   "books"  size [w, h, d]: rows of books of different height, width and colour with gilt spines, no case. rows, colors, scrolls: 0..1
//   "text"   text: "RANK DAY", size [letter height, max width, depth]: solid raised letters (Poppins Bold outlines baked in glyphs.json), centred
//            on pos and facing +z; shrinks to max width. For signs, book pages, carved names: text that belongs to the world
//   "wing"   size [span]: five layers of feathers on a gold-capped arm; side 1 | -1; flap: degrees, beat: frames per stroke
//   "panel"  pts: [[x, y], ...] a flat shape cut from a board of thickness size[0], in the xy plane with rounded edges: plane wings, fins, kites, crests
//   "flipbook" an open book whose pages turn and whose ink writes itself; "reel" a spinning drum of values that clicks to a stop
// They are functions of the frame only. A build may add extra meshes (children) to its main mesh.
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { rng } from "../core/rng";
import { bevelBox } from "../looks/premium";
import { turned } from "./turned";
import glyphs from "./glyphs.json";

export type Built = { geo: THREE.BufferGeometry; mat: THREE.MeshStandardMaterial; extra?: THREE.Object3D[]; update?: (f: number) => void };
type It = Record<string, any>;
const std = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial({ roughness: 0.8, ...o });

function lathe(it: It): Built {
  return { geo: turned(it.profile, it.round ?? 0.05, it.segments ?? 48), mat: std({ color: it.color ?? "#8a7a6a", roughness: it.rough ?? 0.8, metalness: it.metal ?? 0, side: it.double ? THREE.DoubleSide : THREE.FrontSide,
    emissive: it.glow ? new THREE.Color(it.color ?? "#ffffff") : new THREE.Color(0), emissiveIntensity: it.glow ?? 0 }) };
}

function panel(it: It): Built {
  const sh = new THREE.Shape((it.pts as [number, number][]).map(([x, y]) => new THREE.Vector2(x, y))), th = (it.size as number[])[0], b = Math.min(th * 0.45, it.round ?? th * 0.4);
  const geo = new THREE.ExtrudeGeometry(sh, { depth: Math.max(0.001, th - 2 * b), bevelEnabled: true, bevelSize: b, bevelOffset: -b, bevelThickness: b, bevelSegments: 5, curveSegments: 24 }).translate(0, 0, -th / 2 + b);
  return { geo, mat: std({ color: it.color ?? "#dddddd", roughness: it.rough ?? 0.4, metalness: it.metal ?? 0, emissive: it.glow ? new THREE.Color(it.color ?? "#ffffff") : new THREE.Color(0), emissiveIntensity: it.glow ?? 0 }) };
}

function instances(geo: THREE.BufferGeometry, mat: THREE.Material, list: { m: THREE.Matrix4; c: THREE.Color }[], shadow = true) {
  const im = new THREE.InstancedMesh(geo, mat, Math.max(1, list.length)); im.count = list.length;
  list.forEach((x, i) => { im.setMatrixAt(i, x.m); im.setColorAt(i, x.c); });
  im.castShadow = shadow; im.receiveShadow = true; im.frustumCulled = false; im.userData.decor = true;
  return im;
}
const M = (p: THREE.Vector3, q: THREE.Quaternion, s: THREE.Vector3) => new THREE.Matrix4().compose(p, q, s);

const hashed = (k: number) => { const v = Math.sin(k * 127.1 + 3.7) * 43758.5453; return v - Math.floor(v); };
function tree(it: It): Built {
  const [R, H] = it.size as number[], r = rng((it.seed ?? 1) * 131 + 9), bark = std({ color: it.bark ?? "#5a3c28", roughness: 0.95 }), parts: THREE.BufferGeometry[] = [], tips: { p: THREE.Vector3; r: number }[] = [];
  const up = new THREE.Vector3(0, 1, 0);
  const limb = (a: THREE.Vector3, b: THREE.Vector3, ra: number, rb: number) => {
    const d = b.clone().sub(a), g = new THREE.CylinderGeometry(rb, ra, d.length(), 14, 1).translate(0, d.length() / 2, 0);
    g.applyMatrix4(M(a, new THREE.Quaternion().setFromUnitVectors(up, d.clone().normalize()), new THREE.Vector3(1, 1, 1))); parts.push(g);
  };
  if (it.form === "cypress") {
    limb(new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, H * 0.5, 0), H * 0.022, H * 0.012);
    for (let k = 0; k < 16; k++) { const t = k / 15; tips.push({ p: new THREE.Vector3((r() - 0.5) * R * 0.3, H * (0.13 + 0.83 * t), (r() - 0.5) * R * 0.3), r: R * (0.5 + 0.5 * Math.sin(Math.PI * Math.min(1, 0.22 + t * 0.62))) * (1 - 0.72 * t * t) }); }
    return leaves();
  }
  if (it.form === "pine") {                                         // tiers of drooping boughs round a straight trunk
    limb(new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, H * 0.96, 0), H * 0.026, H * 0.004); const tiers = 9;
    for (let k = 0; k < tiers; k++) { const t = k / (tiers - 1), rr = R * Math.pow(1 - t * 0.94, 0.85), y = H * (0.17 + 0.78 * t), m = Math.max(3, Math.round(9 * (1 - t) + 3)), a0 = r() * 6;
      for (let j = 0; j < m; j++) { const b = a0 + (j / m) * Math.PI * 2 + (r() - 0.5) * 0.25, q = 0.9 + 0.2 * r();
        limb(new THREE.Vector3(0, y + rr * 0.1, 0), new THREE.Vector3(Math.cos(b) * rr * 0.8 * q, y - rr * 0.2, Math.sin(b) * rr * 0.8 * q), H * 0.006, H * 0.002);
        for (const e of [0.4, 0.72, 0.98]) tips.push({ p: new THREE.Vector3(Math.cos(b) * rr * e * q, y - rr * 0.24 * e, Math.sin(b) * rr * e * q), r: Math.max(R * 0.07, rr * (0.27 - 0.1 * e)) }); } }
    tips.push({ p: new THREE.Vector3(0, H * 0.97, 0), r: R * 0.08 });
    return leaves();
  }
  if (it.form === "palm") {                                         // a leaning ringed trunk and a crown of arching fronds made of single blades
    const L = ((it.lean ?? 8) * Math.PI) / 180, bend = (t: number) => new THREE.Vector3(Math.sin(L) * H * 0.9 * t * t, H * t, 0), n = 16, blades: { m: THREE.Matrix4; c: THREE.Color }[] = [], top = bend(1);
    for (let k = 0; k < n; k++) { limb(bend(k / n), bend((k + 1) / n), H * (0.036 - 0.012 * (k / n)), H * (0.029 - 0.012 * (k / n))); }
    const cols = (it.colors ?? ["#5e8a34", "#7aa043", "#4a7430", "#8fae50"]).map((c: string) => new THREE.Color(c)), F = 17, e = new THREE.Vector3(), z = new THREE.Vector3(0, 0, 1);
    for (let k = 0; k < F; k++) {
      const a = (k / F) * Math.PI * 2 * 2.4 + r() * 0.3, up2 = 1.0 - 1.15 * (k / F), len = R * (0.85 + 0.3 * r()), dir = new THREE.Vector3(Math.cos(a), 0, Math.sin(a)), sideV = new THREE.Vector3(-dir.z, 0, dir.x), old = k > F - 4;
      const at = (t: number) => top.clone().addScaledVector(dir, len * t * (1 - 0.12 * t)).add(new THREE.Vector3(0, len * (up2 * t - 1.05 * t * t), 0));
      for (let j = 0; j < 4; j++) limb(at(j / 4), at((j + 1) / 4), H * 0.0045 * (1 - j * 0.2), H * 0.0045 * (0.8 - j * 0.2));
      for (let j = 2; j < 34; j++) for (const s of [-1, 1]) {
        const t = j / 34, p = at(t), bl = len * 0.34 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.16 + t * 0.8)), 0.7), tan = at(Math.min(1, t + 0.02)).sub(p).normalize();
        e.copy(sideV).multiplyScalar(s).addScaledVector(tan, 0.75).add(new THREE.Vector3(0, -0.35 - 0.2 * r(), 0)).normalize();
        const q = new THREE.Quaternion().setFromUnitVectors(up, e).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), r() * 1.2)); void z;
        blades.push({ m: M(p.addScaledVector(e, bl / 2), q, new THREE.Vector3(bl * 0.13, bl / 2, bl * 0.13)), c: old ? new THREE.Color("#b49a58").multiplyScalar(0.8 + 0.3 * r()) : cols[Math.floor(r() * cols.length)].clone().multiplyScalar(0.72 + 0.5 * r()) });
      }
    }
    const blade = new THREE.BufferGeometry(); blade.setIndex([0, 1, 2, 0, 2, 3, 3, 2, 4, 1, 4, 2]);
    blade.setAttribute("position", new THREE.Float32BufferAttribute([0, -1, 0, 0.42, -0.2, 0.16, 0, -0.2, 0, -0.42, -0.2, 0.16, 0, 1.05, 0], 3)); blade.computeVertexNormals();
    const dates = [0, 1, 2, 3, 4, 5].map((k) => ({ m: M(top.clone().add(new THREE.Vector3(Math.cos(k * 1.05) * H * 0.05, -H * 0.05, Math.sin(k * 1.05) * H * 0.05)), new THREE.Quaternion(), new THREE.Vector3(H * 0.024, H * 0.04, H * 0.024)), c: new THREE.Color("#b8662a") }));
    return { geo: mergeGeometries(parts), mat: std({ color: it.bark ?? "#9a7a54", roughness: 0.95 }), extra: [instances(blade, std({ roughness: 0.6, side: THREE.DoubleSide }), blades), instances(new THREE.SphereGeometry(1, 12, 8), std({ roughness: 0.6 }), dates)] };
  }
  const fork = new THREE.Vector3((r() - 0.5) * R * 0.2, H * 0.42, (r() - 0.5) * R * 0.2), t0 = H * 0.045;
  limb(new THREE.Vector3(0, 0, 0), new THREE.Vector3(fork.x * 0.4, H * 0.18, fork.z * 0.4), t0 * 1.5, t0); limb(new THREE.Vector3(fork.x * 0.4, H * 0.18, fork.z * 0.4), fork, t0, t0 * 0.8);
  const arms = 8, mid = H * 0.74;
  for (let k = 0; k < arms; k++) {                                  // main boughs, each splitting in three; a clump of leaves at every end
    const a = (k / arms) * Math.PI * 2 + r() * 0.5, out = R * (0.32 + 0.3 * r()), e = new THREE.Vector3(Math.cos(a) * out, mid + (r() - 0.45) * H * 0.26, Math.sin(a) * out);
    limb(fork, e, t0 * 0.55, t0 * 0.28); tips.push({ p: e, r: R * 0.36 });
    for (let j = 0; j < 3; j++) { const b = a + (j - 1) * 0.6, o2 = R * (0.62 + 0.3 * r()), f = new THREE.Vector3(Math.cos(b) * o2, e.y + (r() - 0.5) * H * 0.24, Math.sin(b) * o2); limb(e, f, t0 * 0.26, t0 * 0.1); tips.push({ p: f, r: R * (0.2 + 0.12 * r()) }); }
  }
  tips.push({ p: new THREE.Vector3(fork.x, H * 0.93, fork.z), r: R * 0.34 });
  return leaves();
  function leaves(): Built {
  const colors = (it.colors ?? ["#4a7a2e", "#5f9438", "#37622a", "#7aa845"]).map((c: string) => new THREE.Color(c)), n = it.count ?? 9000, s = it.leaf ?? R * 0.052, list: { m: THREE.Matrix4; c: THREE.Color }[] = [];
  const e = new THREE.Euler(), sum = tips.reduce((q, t) => q + t.r * t.r, 0);
  for (const t of tips) for (let k = Math.round((n * t.r * t.r) / sum); k > 0; k--) {
    const d = new THREE.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).normalize(), q = Math.cbrt(0.25 + 0.75 * r()), z = s * (0.65 + 0.8 * r());
    const p = t.p.clone().addScaledVector(d.multiply(new THREE.Vector3(1.15, 0.8, 1.15)), t.r * q);
    const c = colors[Math.floor(r() * colors.length)].clone().multiplyScalar((0.62 + 0.5 * q * (0.55 + 0.45 * Math.max(-0.4, d.y))) * (0.85 + 0.3 * r()));
    if (it.snow && d.y > -0.15 && hashed(list.length) < it.snow * (0.55 + 0.9 * Math.max(0, d.y))) c.set("#f2f6fc").multiplyScalar(0.86 + 0.14 * hashed(list.length + 7));   // snow lies on what faces up
    list.push({ m: M(p, new THREE.Quaternion().setFromEuler(e.set(r() * 6.3, r() * 6.3, r() * 6.3)), new THREE.Vector3(z, z, z)), c });
  }
  // one leaf: a pointed blade folded a little along its middle, so each one catches the light its own way
  const leaf = new THREE.BufferGeometry(); leaf.setIndex([0, 1, 2, 0, 2, 3, 3, 2, 4, 1, 4, 2]);
  leaf.setAttribute("position", new THREE.Float32BufferAttribute([0, -1, 0, 0.42, 0, 0.16, 0, 0, 0, -0.42, 0, 0.16, 0, 1.05, 0.1], 3)); leaf.computeVertexNormals();
  return { geo: mergeGeometries(parts), mat: bark, extra: [instances(leaf, std({ roughness: 0.62, side: THREE.DoubleSide }), list)] };
  }
}

function hills(it: It): Built {
  const [L, H, D] = it.size as number[], nx = it.snow ? 360 : 150, nz = it.snow ? 70 : 26, seed = (it.seed ?? 1) * 17.3, g = new THREE.PlaneGeometry(L, D, nx, nz).rotateX(-Math.PI / 2), P = g.attributes.position;
  const v = (x: number, y: number) => { const h = (a: number, b: number) => { const s = Math.sin(a * 127.1 + b * 311.7 + seed) * 43758.5453; return s - Math.floor(s); }, i = Math.floor(x), j = Math.floor(y), f = x - i, k = y - j, u = f * f * (3 - 2 * f), w = k * k * (3 - 2 * k); return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - w) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * w; };
  const low = new THREE.Color(it.color ?? "#7a7a58"), top = new THREE.Color(it.color2 ?? "#b09a88"), c = new THREE.Color(), cap = new THREE.Color("#f6f9ff"), col = new Float32Array(P.count * 3);
  for (let i = 0; i < P.count; i++) {
    const x = P.getX(i), z = P.getZ(i), u = x / L + 0.5, w = z / D + 0.5, q = 7 / H;                 // features scale with the height
    const crest = 0.5 + 0.5 * v(u * L * q * 0.045, 3), ridge = 1 - Math.abs(v(x * q * 0.09 + 9, z * q * 0.13) * 2 - 1), fine = v(x * q * 0.4, z * q * 0.45);
    const h = Math.pow(Math.sin(Math.PI * Math.min(1, w * 1.02)), 0.9) * Math.pow(Math.sin(Math.PI * u), 0.35) * (crest * 0.66 + ridge * 0.3 * crest + fine * 0.06) * (it.snow ? 0.8 + 0.34 * (1 - Math.abs(v(x * q * 0.55 + 4, z * q * 0.7) * 2 - 1)) + 0.12 * (1 - Math.abs(v(x * q * 1.6, z * q * 1.9 + 8) * 2 - 1)) : 1);   // snowy ranges get crags
    P.setY(i, h * H); c.copy(low).lerp(top, Math.min(1, h * 0.9 + (fine - 0.5) * 0.5)); if (it.snow) { const k = Math.min(1, Math.max(0, (h + (fine - 0.5) * 0.9 + (ridge - 0.5) * 0.7 - it.snow * 0.9) * 8)); c.lerp(cap, k); } col.set([c.r, c.g, c.b], i * 3);
  }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.computeVertexNormals();
  return { geo: g, mat: std({ vertexColors: true, roughness: 1 }) };
}

function books(it: It): Built {
  const [w, h, d] = it.size as number[], rows = it.rows ?? 3, r = rng((it.seed ?? 1) * 77 + 3), colors = (it.colors ?? ["#8e1f1c", "#1f5f6a", "#1d2f5a", "#e6dcc2", "#a8622a", "#2e6a4a"]) as string[];
  const body: { m: THREE.Matrix4; c: THREE.Color }[] = [], gilt: typeof body = [], rolls: typeof body = [], q0 = new THREE.Quaternion(), rh = h / rows, gold = new THREE.Color("#e8b850");
  for (let k = 0; k < rows; k++) {
    let x = -w / 2; const y0 = -h / 2 + k * rh;
    while (x < w / 2 - 0.05 * rh) {
      if (r() < (it.scrolls ?? 0)) {                                // a stack of rolled scrolls, ends toward the viewer
        const R0 = rh * 0.13, n = Math.min(3, Math.floor((w / 2 - x) / (2 * R0))); if (n < 1) break;
        for (let a = 0; a < 3; a++) for (let b = 0; b < n - (a % 2) && b * 2 * R0 < w; b++) {
          const c = new THREE.Color(["#f0e4c6", "#e4d2a8", "#f6eed8"][Math.floor(r() * 3)]);
          rolls.push({ m: M(new THREE.Vector3(x + R0 * (1 + 2 * b + (a % 2)), y0 + R0 * (1 + a * 1.75), (r() - 0.5) * d * 0.12), new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, 0)), new THREE.Vector3(R0, d * 0.86, R0)), c });
        }
        x += n * 2 * R0 + rh * 0.05; continue;
      }
      const t = Math.min(rh * (0.1 + 0.13 * r()), w / 2 - x), bh = rh * (0.62 + 0.26 * r()), dd = d * (0.72 + 0.2 * r()), lean = r() < 0.06 ? 0.12 : 0, z = (d - dd) / 2;
      const at = new THREE.Vector3(x + t / 2, y0 + bh / 2, z), c = new THREE.Color(colors[Math.floor(r() * colors.length)]).multiplyScalar(0.85 + 0.3 * r());
      body.push({ m: M(at, lean ? new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, -lean)) : q0, new THREE.Vector3(t * 0.94, bh, dd)), c });
      if (!lean && t > rh * 0.11) for (const u of r() < 0.5 ? [0.32, -0.32] : [0.34, 0.24, -0.34]) gilt.push({ m: M(new THREE.Vector3(at.x, at.y + u * bh, z + dd / 2), q0, new THREE.Vector3(t * 0.95, bh * 0.035, 0.02 * d)), c: gold });
      x += t;
    }
  }
  const extra: THREE.Object3D[] = [instances(bevelBox(1, 1, 1, 0.06), std({ roughness: 0.6 }), body)];
  if (gilt.length) extra.push(instances(new THREE.BoxGeometry(1, 1, 1), std({ roughness: 0.3, metalness: 0.9 }), gilt, false));
  if (rolls.length) extra.push(instances(turned([[0.35, -0.5], [0.35, -0.46], [0.62, -0.46], [0.62, -0.49], [1, -0.49], [1, 0.49], [0.62, 0.49], [0.62, 0.46], [0.35, 0.46], [0.35, 0.5]], 0.02, 18), std({ roughness: 0.85 }), rolls));
  return { geo: new THREE.BoxGeometry(w, h, 0.02).translate(0, 0, -d / 2), mat: std({ color: it.back ?? "#2a1a10" }), extra };
}

/** a bird's wing seen from behind: a gold-capped arm, long primaries fanned from the wrist, secondaries along the forearm, three rows of coverts
 *  that overlap like scales, a thumb feather. Every feather has its own length, tilt and shade, a pale shaft and split barbs. flap: degrees, beat: frames */
function wing(it: It): Built {
  const S = (it.size as number[])[0], side = it.side ?? 1, r = rng((it.seed ?? 1) * 53 + 1), list: { m: THREE.Matrix4; c: THREE.Color }[] = [];
  const light = new THREE.Color(it.color ?? "#fbf7ee"), cool = new THREE.Color(it.color2 ?? "#a9c6de"), tip = new THREE.Color(it.tip ?? it.color2 ?? "#8fb2d0");
  const arm = (u: number) => new THREE.Vector3(side * S * (0.03 + 0.5 * u), S * (0.42 * Math.sin(u * Math.PI * 0.58)), 0);
  const feather = (u: number, len: number, wide: number, spread: number, z: number, drop: number, shade: number) => {
    const a = -side * spread, q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0.03 + 0.09 * r(), side * (-0.22 - 0.16 * r()), Math.PI - a, "ZYX"));
    list.push({ m: M(arm(u).add(new THREE.Vector3(0, -drop * S, z * S)), q, new THREE.Vector3(S * wide, S * len, S * 0.026)), c: light.clone().lerp(shade > 0.5 ? tip : cool, Math.min(1, shade * (0.75 + 0.5 * r()))) });
  };
  for (let k = 0; k < 13; k++) { const t = k / 12; feather(0.7 + 0.3 * t, 0.66 + 0.34 * Math.sin(Math.PI * (0.25 + 0.5 * t)) - 0.12 * t * t, 0.036, 0.32 + 1.32 * Math.pow(t, 1.15) + 0.03 * (r() - 0.5), 0.002 + k * 0.0016, 0, 0.42 + 0.2 * r()); }   // primaries
  for (let k = 0; k < 17; k++) { const t = k / 16; feather(0.04 + 0.7 * t, 0.42 + 0.24 * t + 0.04 * r(), 0.036, 0.04 + 0.34 * t * t + 0.05 * (r() - 0.5), 0.0 + k * 0.0009, 0.0, 0.3 + 0.2 * r()); }      // secondaries
  for (const [n, len, wide, z, drop, shade] of [[24, 0.36, 0.034, 0.03, 0.0, 0.2], [26, 0.23, 0.031, 0.048, -0.008, 0.1], [28, 0.13, 0.027, 0.066, -0.014, 0.02]] as const)
    for (let k = 0; k < n; k++) { const t = (k + 0.5) / n; feather(0.02 + 0.98 * t, len * (0.82 + 0.3 * r()) * (0.8 + 0.35 * t), wide, 0.02 + 1.2 * Math.pow(t, 2.1) + 0.16 * (r() - 0.5), z + (k % 2) * 0.006, drop, shade); }
  for (let k = 0; k < 4; k++) feather(0.72 + 0.03 * k, 0.2 - 0.02 * k, 0.024, 0.9 + 0.12 * k, 0.082 + k * 0.004, -0.02, 0.05);                                                                            // the thumb
  // one feather: a slim vane, dished, one side wider than the other, notches where the barbs split, a raised shaft; darker toward the tip
  const nx = 8, ny = 22, g = new THREE.PlaneGeometry(2, 1, nx, ny).translate(0, 0.5, 0), P = g.attributes.position, col = new Float32Array(P.count * 3);
  for (let i = 0; i < P.count; i++) {
    const x = P.getX(i), v = P.getY(i), out = Math.abs(x) > 0.99, w = Math.pow(Math.sin(Math.PI * Math.min(1, 0.1 + v * 0.55)), 0.6) * Math.sqrt(Math.max(0, 1 - Math.pow(Math.max(0, v - 0.76) / 0.24, 2)));
    const notch = out && [6, 7, 12, 13, 17].includes(Math.round(v * ny) + (x > 0 ? 2 : 0)) ? 0.8 : 1;
    P.setXYZ(i, x * w * notch * (x > 0 ? 1.12 : 0.82), v, 0.42 * (1 - x * x) * w + 0.5 * Math.exp(-x * x * 90) * (1 - v * 0.8));
    const s = (0.8 + 0.2 * Math.min(1, v * 3)) * (1 - 0.22 * v * v) * (1 - 0.13 * Math.pow(Math.abs(x), 3)) + (Math.abs(x) < 0.05 ? 0.12 : 0); col.set([s, s, s * 1.02], i * 3);
  }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.computeVertexNormals();
  const tube = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0, 0.2, 0.4, 0.6, 0.8, 1].map((u) => arm(u).add(new THREE.Vector3(0, S * 0.012, S * 0.06)))), 32, S * 0.026, 14);
  const gold = std({ color: it.arm ?? "#e8b040", roughness: 0.28, metalness: 0.95 }), cap = new THREE.Mesh(tube, gold), knob = new THREE.Mesh(new THREE.SphereGeometry(S * 0.036, 20, 14), gold); knob.position.copy(arm(1)).add(new THREE.Vector3(0, S * 0.012, S * 0.06)); cap.castShadow = knob.castShadow = true;
  const fan = new THREE.Group(); fan.add(Object.assign(instances(g, std({ roughness: 0.62, side: THREE.DoubleSide, vertexColors: true }), list), { receiveShadow: true }), cap, knob);
  const flap = ((it.flap ?? 0) * Math.PI) / 180, beat = it.beat ?? 24;
  return { geo: new THREE.SphereGeometry(S * 0.042, 20, 12).translate(0, 0, S * 0.05), mat: gold, extra: [fan],
    update: flap ? (f) => { const t = (f / beat + (it.phase ?? 0)) * Math.PI * 2; fan.rotation.y = side * flap * (0.5 + 0.5 * Math.sin(t)) * -1; fan.rotation.z = side * flap * 0.35 * Math.sin(t - 0.6); } : undefined };
}

/** an open book lying in the xy plane, spine up, facing +z. size [page width, page height, thickness]. flips: pages that turn between f0 and f1, slowing down
 *  at the end. lines: [{ text, side: -1 | 1, y, h, color, f }] = ink that writes itself on a page from frame f (after the last page has turned) */
function flipbook(it: It): Built {
  const [W, H, T] = it.size as number[], cover = it.color ?? "#7a1f1a", paper = std({ color: it.paper ?? "#f2e6c8", roughness: 0.95, side: THREE.DoubleSide }), gold = std({ color: "#e8b850", roughness: 0.3, metalness: 0.9 });
  const extra: THREE.Object3D[] = [], add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number) => { const q = new THREE.Mesh(g, m); q.position.set(x, y, z); q.castShadow = q.receiveShadow = true; extra.push(q); return q; };
  const top = (x: number) => T * (0.25 + 0.75 * Math.pow(Math.min(1, Math.abs(x) / (W * 0.22)), 0.5)) * (1 - 0.12 * Math.pow(Math.abs(x) / W, 2));   // pages dip into the spine
  for (const s of [-1, 1]) {
    const g = new THREE.BoxGeometry(W, H, T, 24, 1, 1), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i) + W / 2; P.setX(i, s * x); P.setZ(i, P.getZ(i) > 0 ? top(x) : 0); }
    if (s < 0) { const ix = g.index!; for (let i = 0; i < ix.count; i += 3) { const a = ix.getX(i); ix.setX(i, ix.getX(i + 1)); ix.setX(i + 1, a); } } g.computeVertexNormals(); add(g, paper, 0, 0, 0);
    for (const y of [-1, 1]) add(new THREE.BoxGeometry(W * 0.14, W * 0.14, 0.05), gold, s * (W * 0.985), y * (H / 2 - 0.0), -0.05).rotation.z = Math.PI / 4;
    for (let k = 1; k < 5; k++) add(new THREE.BoxGeometry(W * 0.98, H * 1.003, 0.006), std({ color: "#c8b48a", roughness: 1 }), s * W * 0.5, 0, T * 0.17 * k);   // page edges
  }
  const n = it.flips ?? 0, f0 = it.f0 ?? 0, f1 = it.f1 ?? f0 + 30, pages: { m: THREE.Mesh; at: number; len: number; g: THREE.PlaneGeometry }[] = [];
  for (let k = 0; k < n; k++) { const g = new THREE.PlaneGeometry(W * 0.97, H * 0.98, 16, 1), u = n > 1 ? k / (n - 1) : 0, dur = 6 + 7 * u * u; pages.push({ m: add(g, paper, 0, 0, 0.01), at: f0 + (f1 - f0 - 13) * Math.pow(u, 1.5), len: dur, g }); }
  const ink = ((it.lines ?? []) as It[]).map((l) => {
    const b = text({ text: l.text, size: [l.h ?? H * 0.07, W * 0.78, 0.012], color: l.color ?? "#3a2418", glow: l.glow, rough: 0.9 }), m = new THREE.Mesh(b.geo, b.mat); m.position.set((l.side ?? 1) * W * 0.52, (l.y ?? 0) * H, T * 0.985); extra.push(m);
    return { m, f: l.f ?? 0, dur: Math.max(8, String(l.text).length * 1.1), n: b.geo.attributes.position?.count ?? 0 };
  });
  const update = (f: number) => {
    for (const p of pages) {
      const t = Math.min(1, Math.max(0, (f - p.at) / p.len)), e = t * t * (3 - 2 * t), a = Math.PI * e, P = p.g.attributes.position, bend = 1.1 * Math.sin(Math.PI * e);
      for (let i = 0; i < P.count; i++) { const row = Math.floor(i / 17), u = (i % 17) / 16; let x = 0, z = 0; const th = (v: number) => a - bend * (v - 0.35); for (let q = 0; q < 6; q++) { const v = (u * (q + 0.5)) / 6; x += (Math.cos(th(v)) * u) / 6; z += (Math.sin(th(v)) * u) / 6; } P.setXYZ(i, x * W * 0.97, (0.5 - row) * H * 0.98, Math.max(0.012, z * W) + top(x * W) + 0.004); }
      P.needsUpdate = true; p.g.computeVertexNormals(); p.m.visible = t > 0 && t < 1;
    }
    for (const l of ink) { const k = Math.min(1, Math.max(0, (f - l.f) / l.dur)); l.m.visible = k > 0; l.m.geometry.setDrawRange(0, Math.floor((l.n * k) / 3) * 3); }
  };
  update(0);
  return { geo: new THREE.BoxGeometry(W * 2.08, H * 1.06, 0.1).translate(0, 0, -0.06), mat: std({ color: cover, roughness: 0.55 }), extra, update };
}

/** a drum of values behind a window (slot machine, counter, dial). size [window width, value height]. values: ["E", "D", ...], final: index it stops on,
 *  f0..f1: spins fast, slows down in clicks, overshoots a little and locks. turns: how many values pass. The housing is NUMBER_REEL's job (story_head.py) */
function reel(it: It): Built {
  // six faces only (a slim drum); every face carries all values and shows the one whose turn it is
  const [w, h] = it.size as number[], vals = (it.values as string[]).map(String), n = 6, R = h / (2 * Math.tan(Math.PI / n)), extra: THREE.Object3D[] = [], drum = new THREE.Group();
  const face = std({ color: it.color ?? "#f4ead2", roughness: 0.55 }), line = std({ color: "#8a6a3a", roughness: 0.6 }), ink = vals.map((v) => text({ text: v, size: [h * 0.66, w * 0.82, 0.05], color: (it.colors ?? {})[v] ?? it.ink ?? "#2a2018", glow: it.glow }));
  const last = it.final ?? 0, total = it.turns ?? vals.length * 3, start = last - total, sides: THREE.Mesh[][] = [];
  for (let k = 0; k < n; k++) {
    const hold = new THREE.Group(), plate = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.1), face); plate.position.z = R - 0.05; hold.add(plate);
    sides.push(ink.map((b) => { const q = new THREE.Mesh(b.geo, b.mat); q.position.z = R + 0.01; hold.add(q); return q; }));
    const bar = new THREE.Mesh(new THREE.BoxGeometry(w * 0.98, h * 0.03, 0.05), line); bar.position.set(0, h / 2, R); hold.add(bar);
    hold.rotation.x = (k / n) * Math.PI * 2; drum.add(hold);
  }
  extra.push(drum);
  const f0 = it.f0 ?? 0, f1 = it.f1 ?? 45;
  const update = (f: number) => {
    const t = Math.min(1, Math.max(0, (f - f0) / (f1 - f0))), e = 1 - Math.pow(1 - t, 3); let v = start + total * e;
    const left = last - v; if (left < 4 && t < 1) { const c = Math.floor(v), x = v - c; v = c + (x < 0.45 ? 0.06 * x : Math.min(1, Math.pow((x - 0.45) / 0.45, 2))); }                 // the last ones click past one at a time
    if (t >= 1) v = last + 0.16 * Math.exp(-(f - f1) / 2.2) * Math.cos((f - f1) * 1.6);
    drum.rotation.x = -(v / n) * Math.PI * 2;
    sides.forEach((q, k) => { const j = Math.round((v - k) / n) * n + k, m = ((j % vals.length) + vals.length) % vals.length; q.forEach((x, i) => { x.visible = i === m; }); });
  };
  update(0);
  return { geo: new THREE.BoxGeometry(0.02, 0.02, 0.02), mat: face, extra, update };
}

type Glyph = { w: number; p: (string | number)[][] };
function text(it: It): Built {
  const [cap, maxW, depth] = [it.size[0], it.size[1] || Infinity, it.size[2] ?? 0.06] as number[], G = glyphs as unknown as Record<string, Glyph>, gap = it.spacing ?? 0.02;
  const chars = [...String(it.text)].map((c) => { const g = G[c]; if (!g) throw new Error(`no letter shape for "${c}": add it in scripts/bake_glyphs.py`); return g; });
  const width = chars.reduce((a, g) => a + g.w + gap, -gap), k = Math.min(cap / 0.7, maxW / width), parts: THREE.BufferGeometry[] = [];   // 0.7 em = height of a capital
  let x = -width / 2;
  for (const g of chars) {
    const path = new THREE.ShapePath();
    for (const [c, ...n] of g.p as [string, ...number[]][]) {
      const q = n.map((v, i) => (i % 2 ? v - 0.35 : v + x) * k);
      if (c === "M") path.moveTo(q[0], q[1]); else if (c === "L") path.lineTo(q[0], q[1]);
      else if (c === "Q") path.quadraticCurveTo(q[0], q[1], q[2], q[3]); else path.bezierCurveTo(q[0], q[1], q[2], q[3], q[4], q[5]);
    }
    if (g.p.length) parts.push(new THREE.ExtrudeGeometry(path.toShapes(), { depth, curveSegments: 5, bevelEnabled: true, bevelThickness: depth * 0.25, bevelSize: k * 0.008, bevelSegments: 1 }));
    x += g.w + gap;
  }
  return { geo: parts.length ? mergeGeometries(parts)! : new THREE.BufferGeometry(), mat: std({ color: it.color ?? "#f4ead2", roughness: it.rough ?? 0.6, metalness: it.metal ?? 0,
    emissive: it.glow ? new THREE.Color(it.color ?? "#ffffff") : new THREE.Color(0), emissiveIntensity: it.glow ?? 0 }) };
}

export const KIT: Record<string, (it: It) => Built> = { panel, text, lathe, tree, books, wing, hills, flipbook, reel };
