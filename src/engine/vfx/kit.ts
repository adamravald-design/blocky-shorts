// The premium asset kit: turned, rounded, richly built pieces for "props" items (shape: ...).
//   "lathe"  profile: [[r, y], ...] turned round its axis (48 sides): poles with rings, finials, domes, flared spires, jars, shields.
//            corners stay crisp when a point is doubled; round: 0.1 softens every corner instead
//   "tree"   size [crown radius, height]: a trunk with branches and thousands of single leaves. colors: [..], leaf: size, count, bare: 0..1
//            form: "cypress" = a slim dark flame of a tree
//   "hills"  size [length, height, depth]: a long ridge with spurs and gullies, colour varying with slope and height
//   "books"  size [w, h, d]: rows of books of different height, width and colour with gilt spines, no case. rows, colors, scrolls: 0..1
//   "text"   text: "RANK DAY", size [letter height, max width, depth]: solid raised letters (Poppins Bold outlines baked in glyphs.json), centred
//            on pos and facing +z; shrinks to max width. For signs, book pages, carved names: text that belongs to the world
//   "wing"   size [span]: layered feathers on a gold-capped arm; side 1 | -1; flap: degrees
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

function instances(geo: THREE.BufferGeometry, mat: THREE.Material, list: { m: THREE.Matrix4; c: THREE.Color }[], shadow = true) {
  const im = new THREE.InstancedMesh(geo, mat, Math.max(1, list.length)); im.count = list.length;
  list.forEach((x, i) => { im.setMatrixAt(i, x.m); im.setColorAt(i, x.c); });
  im.castShadow = shadow; im.receiveShadow = true; im.frustumCulled = false; im.userData.decor = true;
  return im;
}
const M = (p: THREE.Vector3, q: THREE.Quaternion, s: THREE.Vector3) => new THREE.Matrix4().compose(p, q, s);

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
    list.push({ m: M(p, new THREE.Quaternion().setFromEuler(e.set(r() * 6.3, r() * 6.3, r() * 6.3)), new THREE.Vector3(z, z, z)), c });
  }
  // one leaf: a pointed blade folded a little along its middle, so each one catches the light its own way
  const leaf = new THREE.BufferGeometry(); leaf.setIndex([0, 1, 2, 0, 2, 3, 3, 2, 4, 1, 4, 2]);
  leaf.setAttribute("position", new THREE.Float32BufferAttribute([0, -1, 0, 0.42, 0, 0.16, 0, 0, 0, -0.42, 0, 0.16, 0, 1.05, 0.1], 3)); leaf.computeVertexNormals();
  return { geo: mergeGeometries(parts), mat: bark, extra: [instances(leaf, std({ roughness: 0.62, side: THREE.DoubleSide }), list)] };
  }
}

function hills(it: It): Built {
  const [L, H, D] = it.size as number[], nx = 150, nz = 26, seed = (it.seed ?? 1) * 17.3, g = new THREE.PlaneGeometry(L, D, nx, nz).rotateX(-Math.PI / 2), P = g.attributes.position;
  const v = (x: number, y: number) => { const h = (a: number, b: number) => { const s = Math.sin(a * 127.1 + b * 311.7 + seed) * 43758.5453; return s - Math.floor(s); }, i = Math.floor(x), j = Math.floor(y), f = x - i, k = y - j, u = f * f * (3 - 2 * f), w = k * k * (3 - 2 * k); return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - w) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * w; };
  const low = new THREE.Color(it.color ?? "#7a7a58"), top = new THREE.Color(it.color2 ?? "#b09a88"), c = new THREE.Color(), col = new Float32Array(P.count * 3);
  for (let i = 0; i < P.count; i++) {
    const x = P.getX(i), z = P.getZ(i), u = x / L + 0.5, w = z / D + 0.5, q = 7 / H;                 // features scale with the height
    const crest = 0.5 + 0.5 * v(u * L * q * 0.045, 3), ridge = 1 - Math.abs(v(x * q * 0.09 + 9, z * q * 0.13) * 2 - 1), fine = v(x * q * 0.4, z * q * 0.45);
    const h = Math.pow(Math.sin(Math.PI * Math.min(1, w * 1.02)), 0.9) * Math.pow(Math.sin(Math.PI * u), 0.35) * (crest * 0.66 + ridge * 0.3 * crest + fine * 0.06);
    P.setY(i, h * H); c.copy(low).lerp(top, Math.min(1, h * 0.9 + (fine - 0.5) * 0.5)); col.set([c.r, c.g, c.b], i * 3);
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

function wing(it: It): Built {
  const S = (it.size as number[])[0], side = it.side ?? 1, r = rng((it.seed ?? 1) * 53 + 1), list: { m: THREE.Matrix4; c: THREE.Color }[] = [];
  const light = new THREE.Color(it.color ?? "#fbf7ee"), cool = new THREE.Color(it.color2 ?? "#bcd6ea");
  // the arm: out and up, then a bend; feathers hang from it in three layers, long ones at the tip
  const arm = (u: number) => new THREE.Vector3(side * S * (0.04 + 0.5 * u), S * (0.4 * Math.sin(u * Math.PI * 0.6)), 0);
  const layers: [number, number, number, number][] = [[14, 1.0, 0, 0], [15, 0.56, 0.03, 0.01], [15, 0.28, 0.06, 0.03]];
  for (const [n, len, z, y] of layers) for (let k = 0; k < n; k++) {
    const u = (k + 0.5) / n, p = arm(u), a = -side * (0.08 + 1.5 * Math.pow(u, 1.35)), L = S * len * (0.46 + 0.36 * Math.pow(u, 0.7)) * (0.88 + 0.2 * r());
    const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0.04 + 0.05 * r(), side * -0.25, Math.PI - a, "ZYX"));
    list.push({ m: M(p.add(new THREE.Vector3(0, -y * S, z * S + k * 0.0011 * S)), q, new THREE.Vector3(S * 0.034 * (1 + 0.35 * len), L, S * 0.03)), c: light.clone().lerp(cool, len === 1 ? 0.22 + 0.4 * r() : 0.25 * r()) });
  }
  // one feather: a rounded vane, dished, with a groove at the quill
  const g = new THREE.PlaneGeometry(2, 1, 6, 10).translate(0, 0.5, 0), P = g.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), v = P.getY(i), w = Math.pow(Math.sin(Math.PI * Math.min(1, 0.12 + v * 0.62)), 0.7) * Math.sqrt(Math.max(0, 1 - Math.pow(Math.max(0, v - 0.72) / 0.28, 2))); P.setXYZ(i, x * w, v, 0.3 * (1 - x * x) * w - 0.12 * Math.exp(-x * x * 40)); }
  g.computeVertexNormals();
  const tube = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0, 0.25, 0.5, 0.75, 1].map((u) => arm(u).add(new THREE.Vector3(0, 0, S * 0.08)))), 24, S * 0.035, 12);
  const cap = new THREE.Mesh(tube, std({ color: it.arm ?? "#e8b040", roughness: 0.28, metalness: 0.95 })); cap.castShadow = true;
  return { geo: new THREE.SphereGeometry(S * 0.05, 20, 12).translate(0, 0, S * 0.06), mat: std({ color: it.arm ?? "#e8b040", roughness: 0.28, metalness: 0.95 }), extra: [Object.assign(instances(g, std({ roughness: 0.7, side: THREE.DoubleSide }), list), { receiveShadow: false }), cap] };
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

export const KIT: Record<string, (it: It) => Built> = { text, lathe, tree, books, wing, hills };
