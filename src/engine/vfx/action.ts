// Action effects (reference 2, "The best katana?", style/reference_v_34pSNZHxY.md): clean slices that hover, slide and
// tumble, curved slash ribbons, chips and splinters, falling maple leaves, low ground fog, wet reflective stone.
// Like every effect: a pure function of the frame. Rigid pieces are simulated from their start frame up to the frame asked
// for (small fixed steps), so any frame can be rendered alone and gives the same answer.
import * as THREE from "three";
import { Reflector } from "three/examples/jsm/objects/Reflector.js";
import { vfx } from "./index";
import { hash01, rng } from "../core/rng";
import { softDiscTexture } from "../tex/textures";
import { applySurface } from "../tex/surface";

const d2r = Math.PI / 180;
const G = 0.16;      // gravity, studs / frame^2 (cartoon: a little floatier than Roblox's 0.22)
const STEP = 0.25;   // simulation step in frames
const UP = new THREE.Vector3(0, 1, 0);

// ---------------------------------------------------------------- rigid piece simulation
// A piece flies with velocity v, tumbles about axis k at w rad/frame, bounces on the ground (y = ground) with restitution
// e and friction mu, then settles lying down. ext(theta) = how far its lowest point sits below its centre at tumble angle theta.
type Fly = { p: THREE.Vector3; v: THREE.Vector3; k: THREE.Vector3; th: number; w: number; ext: (th: number) => number; ground: number; e: number; mu: number; rest: number };
const simulate = (s: Fly, frames: number) => {
  const p = s.p.clone(), v = s.v.clone();
  let th = s.th, w = s.w, bounces = 0, settled = false;
  for (let t = 0; t < frames; t += STEP) {
    const dt = Math.min(STEP, frames - t);
    if (settled) {
      // lying on the ground: slide to a stop and ease into the resting angle
      v.multiplyScalar(Math.pow(0.82, dt)); p.addScaledVector(v, dt); v.y = 0;
      th += (s.rest - th) * Math.min(1, 0.35 * dt);
      p.y = s.ground + s.ext(th);
      continue;
    }
    v.y -= G * dt; p.addScaledVector(v, dt); th += w * dt;
    const low = s.ground + s.ext(th);
    if (p.y < low && v.y < 0) {
      p.y = low; bounces++;
      v.y = -v.y * s.e; v.x *= s.mu; v.z *= s.mu; w *= 0.45;
      // snap the resting angle to the nearest "lying" orientation once it hits the ground
      if (bounces >= 2 || Math.abs(v.y) < 0.12) { settled = true; v.y = 0; s.rest = Math.round((th - s.rest) / Math.PI) * Math.PI + s.rest; }
    }
  }
  return { p, th };
};

// ---------------------------------------------------------------- slice
// A stalk (cylinder: bamboo, a log, a carrot) or a block (box: tofu, ice, cheese) standing on the ground is cut on a slanted
// plane at frame f. The top piece hovers, slides down the cut, tumbles off, bounces and lies still; the bottom piece wobbles.
// mode "stuck": the blade stops halfway: no separation, the stalk shudders and splinters pop out (the failed straight chop).
//   pos [x, y, z] (base), shape "cyl"|"box", r (cyl radius) or size [w, d] (box), h (height), cut (height of the cut centre),
//   angle (deg from horizontal, 45), dir (deg, the way the top piece slides off; 0 = +Z), f (frame), hover (frames, 3),
//   color, inner (cut-face colour), nodes (bamboo rings, count), ringColor, chips (count), chipColor, kick (extra push),
//   spin (tumble speed factor), ground (y), tex (surface spec for the outside), delay (extra frames before hover, for staggered cuts)
vfx.add("slice", (p, seed) => {
  const base = new THREE.Vector3(...((p.pos ?? [0, 0, 0]) as [number, number, number]));
  const cyl = (p.shape ?? "cyl") === "cyl", r = p.r ?? 0.5, sz = (p.size ?? [1, 1]) as [number, number], h = p.h ?? 6;
  const cut = Math.min(h - 0.2, Math.max(0.2, p.cut ?? h * 0.55)), ang = (p.angle ?? 45) * d2r, dirA = (p.dir ?? 0) * d2r;
  const f0 = (p.f ?? 0) + (p.delay ?? 0), hover = p.hover ?? 3, stuck = p.mode === "stuck";
  const dx = Math.sin(dirA), dz = Math.cos(dirA), slope = Math.tan(ang);
  const planeY = (x: number, z: number) => -slope * (x * dx + z * dz);   // cut plane height (local, origin at the cut centre)
  const outer = new THREE.MeshStandardMaterial({ color: p.color ?? "#7aa83a", roughness: 0.55 });
  if (p.tex) applySurface(outer, p.tex, p.color ?? "#7aa83a", cyl ? [2 * r, h, 2 * r] : [sz[0], h, sz[1]]);
  const inner = new THREE.MeshStandardMaterial({ color: p.inner ?? "#efe2b4", roughness: 0.6, emissive: new THREE.Color(p.inner ?? "#efe2b4"), emissiveIntensity: 0.08 });
  const ringMat = new THREE.MeshStandardMaterial({ color: p.ringColor ?? "#5e8a2c", roughness: 0.5 });
  // a piece between local heights y0 (bottom) and y1 (top), with the cut plane replacing its top (part "low") or bottom (part "high")
  const piece = (part: "low" | "high") => {
    const y0 = part === "low" ? -cut : 0, y1 = part === "low" ? 0 : h - cut, hh = y1 - y0;
    const geo = cyl ? new THREE.CylinderGeometry(r, r, hh, 28, 1) : new THREE.BoxGeometry(sz[0], hh, sz[1], 1, 1, 1);
    geo.translate(0, y0 + hh / 2, 0);
    const pos = geo.getAttribute("position");
    for (let i = 0; i < pos.count; i++) {
      const y = pos.getY(i), x = pos.getX(i), z = pos.getZ(i);
      if (part === "high" && Math.abs(y - y0) < 1e-4) pos.setY(i, planeY(x, z));
      if (part === "low" && Math.abs(y - y1) < 1e-4) pos.setY(i, planeY(x, z));
    }
    geo.computeVertexNormals();
    // groups: cylinder 0 side, 1 top, 2 bottom; box 0..5 = +x -x +y -y +z -z
    const mats: THREE.Material[] = cyl ? [outer, part === "low" ? inner : outer, part === "high" ? inner : outer]
      : [outer, outer, part === "low" ? inner : outer, part === "high" ? inner : outer, outer, outer];
    const m = new THREE.Mesh(geo, mats); m.castShadow = true; m.receiveShadow = true;
    const g = new THREE.Group(); g.add(m);
    // bamboo node rings that belong to this piece
    const n = p.nodes ?? 0;
    for (let k = 1; k <= n; k++) {
      const yk = (h * k) / (n + 1) - cut;   // local height of ring k
      if (yk <= y0 + 0.15 || yk >= y1 - 0.15) continue;
      const ring = new THREE.Mesh(cyl ? new THREE.CylinderGeometry(r * 1.07, r * 1.07, 0.16, 28) : new THREE.BoxGeometry(sz[0] * 1.05, 0.12, sz[1] * 1.05), ringMat);
      ring.position.y = yk; ring.castShadow = true; g.add(ring);
    }
    return { g, y0, y1 };
  };
  const root = new THREE.Group(); root.position.copy(base).add(new THREE.Vector3(0, cut, 0));
  const low = piece("low"), high = piece("high");
  const lowPivot = new THREE.Group(); lowPivot.position.set(0, -cut, 0); low.g.position.set(0, cut, 0); lowPivot.add(low.g); root.add(lowPivot);
  // the top piece turns about its own centre
  const cH = (high.y0 + high.y1) / 2 + (cyl ? 0 : 0), half = (high.y1 - high.y0) / 2;
  const highPivot = new THREE.Group(); high.g.position.set(0, -cH, 0); highPivot.add(high.g); root.add(highPivot);
  const restPos = new THREE.Vector3(0, cH, 0);
  const rad = cyl ? r : Math.max(sz[0], sz[1]) / 2;
  const axis = new THREE.Vector3(dz, 0, -dx).normalize();   // tumbling about this axis tips the top toward dir
  const ext = (th: number) => Math.abs(Math.cos(th)) * half + Math.abs(Math.sin(th)) * rad;
  // slide phase: along the downhill direction of the cut, accelerating, until the piece has moved past the edge
  const along = new THREE.Vector3(dx * Math.cos(ang), -Math.sin(ang), dz * Math.cos(ang));
  const acc = G * Math.sin(ang) * 0.9 + 0.02, slideLen = (rad * 1.35) / Math.cos(ang);
  const tSlide = Math.sqrt((2 * slideLen) / acc), kick = p.kick ?? 0.08, spin = p.spin ?? 1;
  const vOff = along.clone().multiplyScalar(acc * tSlide + kick).add(new THREE.Vector3(0, 0.05, 0));
  const fly: Fly = { p: restPos.clone().addScaledVector(along, slideLen), v: vOff, k: axis, th: 0, w: 0.09 * spin, ext, ground: -cut + (p.ground ?? 0) - base.y, e: 0.32, mu: 0.55, rest: Math.PI / 2 };
  // chips: small splinters bursting out of the cut toward dir and sideways
  const chipN = p.chips ?? 10, r0 = rng(seed + 3), chipGeo = new THREE.BoxGeometry(1, 1, 1);
  const chipMat = new THREE.MeshStandardMaterial({ color: p.chipColor ?? p.inner ?? "#e8d8a8", roughness: 0.7 });
  const chips = Array.from({ length: chipN }, () => {
    const s = 0.08 + r0() * 0.14, m = new THREE.Mesh(chipGeo, chipMat);
    m.scale.set(s, s * 0.5, s * (1.5 + r0() * 2)); m.castShadow = true; m.visible = false; root.add(m);
    const a = dirA + (r0() - 0.5) * 2.4, sp = 0.18 + r0() * 0.35;
    return { m, s, sim: { p: new THREE.Vector3(0, 0, 0), v: new THREE.Vector3(Math.sin(a) * sp, 0.12 + r0() * 0.3, Math.cos(a) * sp), k: new THREE.Vector3(r0() - 0.5, r0() - 0.5, r0() - 0.5).normalize(), th: 0, w: 0.3 + r0() * 0.4, ext: () => s * 0.3, ground: -cut + (p.ground ?? 0) - base.y, e: 0.3, mu: 0.5, rest: 0 } as Fly };
  });
  const q = new THREE.Quaternion();
  return { object: root, update: (f: number) => {
    const t = f - f0;
    lowPivot.rotation.set(0, 0, 0); highPivot.position.copy(restPos); highPivot.quaternion.identity();
    for (const c of chips) c.m.visible = false;
    if (t < 0) return;
    // the stalk shudders after the hit (a decaying wobble about the base)
    const wob = Math.exp(-t / (stuck ? 9 : 6)) * Math.sin(t * 1.9) * (stuck ? 0.07 : 0.035);
    lowPivot.rotation.set(axis.x * wob, 0, axis.z * wob);
    for (const c of chips) {
      if (t > 40) break;
      const st = simulate({ ...c.sim, p: c.sim.p.clone(), v: c.sim.v.clone() }, t);
      c.m.visible = true; c.m.position.copy(st.p); c.m.setRotationFromAxisAngle(c.sim.k, st.th);
    }
    if (stuck) { highPivot.position.copy(restPos); highPivot.rotation.set(axis.x * wob * 1.4, 0, axis.z * wob * 1.4); return; }
    const ts = t - hover;
    if (ts <= 0) { highPivot.position.copy(restPos).add(new THREE.Vector3(0, 0.02 * Math.sin(t * 3), 0)); return; }   // hover: a hair-line shiver
    if (ts < tSlide) {   // slide down the cut plane
      highPivot.position.copy(restPos).addScaledVector(along, 0.5 * acc * ts * ts);
      highPivot.quaternion.copy(q.setFromAxisAngle(axis, 0.12 * (ts / tSlide) ** 2 * spin));
      return;
    }
    const st = simulate({ ...fly, p: fly.p.clone(), v: fly.v.clone(), th: 0.12 * spin }, ts - tSlide);
    highPivot.position.copy(st.p); highPivot.quaternion.copy(q.setFromAxisAngle(axis, st.th));
  } };
});

// ---------------------------------------------------------------- debris
// Loose bits thrown from a point at frame f: dropped tools, pebbles, splinters, sparks of wood. Same physics as the chips.
//   pos, f, n, size [min, max], colors, speed, up, dir (deg, spread centre), spread (deg), ground, shape "box"|"cyl", metal
vfx.add("debris", (p, seed) => {
  const root = new THREE.Group(), r0 = rng(seed + 9), at = new THREE.Vector3(...((p.pos ?? [0, 1, 0]) as [number, number, number]));
  const cols = (p.colors ?? ["#8a6a48"]) as string[], [s0, s1] = (p.size ?? [0.1, 0.3]) as [number, number];
  const mats = cols.map((c) => new THREE.MeshStandardMaterial({ color: c, roughness: p.metal ? 0.35 : 0.75, metalness: p.metal ?? 0,
    ...(p.glow ? { emissive: new THREE.Color(c), emissiveIntensity: p.glow } : {}) }));   // glow: sparks that bloom
  const life = p.life as number | undefined;                                               // frames before a bit burns out (sparks)
  const geo = p.shape === "cyl" ? new THREE.CylinderGeometry(0.5, 0.5, 1, 8) : new THREE.BoxGeometry(1, 1, 1);
  const spread = (p.spread ?? 360) * d2r, dir = (p.dir ?? 0) * d2r;
  const bits = Array.from({ length: p.n ?? 12 }, (_, i) => {
    const s = s0 + r0() * (s1 - s0), m = new THREE.Mesh(geo, mats[i % mats.length]);
    m.scale.set(s, s * (0.4 + r0() * 0.6), s * (0.8 + r0())); m.castShadow = !p.glow; root.add(m);
    const a = dir + (r0() - 0.5) * spread, sp = (p.speed ?? 0.3) * (0.5 + r0());
    return { m, base: undefined as number | undefined, sim: { p: at.clone(), v: new THREE.Vector3(Math.sin(a) * sp, (p.up ?? 0.35) * (0.5 + r0()), Math.cos(a) * sp), k: new THREE.Vector3(r0() - 0.5, r0() - 0.5, r0() - 0.5).normalize(), th: 0, w: 0.2 + r0() * 0.5, ext: () => s * 0.3, ground: p.ground ?? 0, e: 0.35, mu: 0.5, rest: 0 } as Fly };
  });
  return { object: root, update: (f: number) => {
    const t = f - (p.f ?? 0);
    for (const b of bits) {
      const lt = life ? life * (0.6 + 0.4 * b.sim.w / 0.7) : Infinity;
      b.m.visible = t >= 0 && t < lt;
      if (!b.m.visible) continue;
      const st = simulate({ ...b.sim, p: b.sim.p.clone(), v: b.sim.v.clone() }, t);
      b.m.position.copy(st.p); b.m.setRotationFromAxisAngle(b.sim.k, st.th);
      if (life) { const k = 1 - Math.pow(t / lt, 2); b.m.scale.setScalar(Math.max(0.01, (b.base ??= b.m.scale.x) * k)); }
    }
  } };
});

// ---------------------------------------------------------------- slash
// The curved white ribbon a blade leaves: a crescent drawn along an arc in `sweep` frames (head first), thick in the middle
// and tapered at both ends, with a bright outer edge and a soft inner edge; then the tail catches up and it fades.
//   center [x,y,z], radius, a0 -> a1 (deg along the arc; 0 = +X, 90 = +Y in the arc's plane), tilt [rx, ry, rz] (deg: turns
//   the arc's plane; [0,0,0] = vertical plane facing +Z), f (start frame), sweep (2), fade (5), width (1.1), color, glow, lines (speed lines)
vfx.add("slash", (p) => {
  const N = 48, center = (p.center ?? [0, 3, 0]) as [number, number, number], R = p.radius ?? 3;
  const a0 = (p.a0 ?? 160) * d2r, a1 = (p.a1 ?? -20) * d2r, f0 = p.f ?? 0, sweep = Math.max(1, p.sweep ?? 2), fade = Math.max(1, p.fade ?? 5);
  const W = p.width ?? 1.1, col = new THREE.Color(p.color ?? "#ffffff");
  const geo = new THREE.BufferGeometry();
  const pos = new Float32Array(N * 3 * 3), colr = new Float32Array(N * 3 * 4), idx: number[] = [];
  for (let i = 0; i < N - 1; i++) for (let j = 0; j < 2; j++) {
    const a = i * 3 + j, b = a + 1, c = a + 3, d = a + 4;
    idx.push(a, c, b, b, c, d);
  }
  geo.setIndex(idx);
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  geo.setAttribute("color", new THREE.BufferAttribute(colr, 4));
  const mat = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false });
  const mesh = new THREE.Mesh(geo, mat); mesh.frustumCulled = false; mesh.renderOrder = 5;
  const g = new THREE.Group(); g.add(mesh);
  g.position.set(...center);
  if (p.ax && p.ay) {
    // the arc's plane given directly: ax = world direction of angle 0, ay = world direction of angle 90
    const X = new THREE.Vector3(...(p.ax as [number, number, number])).normalize(), Y0 = new THREE.Vector3(...(p.ay as [number, number, number]));
    const Y = Y0.sub(X.clone().multiplyScalar(Y0.dot(X))).normalize(), Z = new THREE.Vector3().crossVectors(X, Y);
    g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z));
  } else {
    const tilt = (p.tilt ?? [0, 0, 0]) as [number, number, number];
    g.rotation.set(tilt[0] * d2r, tilt[1] * d2r, tilt[2] * d2r);
  }
  const glow = p.glow ?? 1.6;
  // thin speed lines trailing behind the head (as in the reference's slice frame)
  const lineN = p.lines ?? 4, lines: THREE.Mesh[] = [];
  const lineMat = new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(glow), transparent: true, depthWrite: false, fog: false, toneMapped: false });
  for (let k = 0; k < lineN; k++) { const l = new THREE.Mesh(new THREE.BoxGeometry(1, 0.05, 0.05), lineMat); l.visible = false; g.add(l); lines.push(l); }
  return { object: g, update: (f: number) => {
    const t = f - f0;
    if (t < 0 || t > sweep + fade) { mesh.visible = false; lines.forEach((l) => (l.visible = false)); return; }
    mesh.visible = true;
    const head = Math.min(1, t / sweep), tail = t <= sweep ? 0 : Math.min(0.92, ((t - sweep) / fade) ** 0.8);
    const alpha = t <= sweep ? 1 : 1 - ((t - sweep) / fade) ** 1.5;
    for (let i = 0; i < N; i++) {
      const u = tail + (head - tail) * (i / (N - 1));            // 0 = arc start, 1 = arc end
      const a = a0 + (a1 - a0) * u, cs = Math.cos(a), sn = Math.sin(a);
      const k = (i / (N - 1));                                     // position inside the visible part: 0 tail .. 1 head
      const w = W * Math.pow(Math.sin(Math.PI * Math.min(1, k * 0.85 + 0.08)), 0.8);
      const rows = [R - w, R - w * 0.25, R + w * 0.12];
      const al = [0, 0.95, 0.55];
      for (let j = 0; j < 3; j++) {
        const o = (i * 3 + j) * 3, c = (i * 3 + j) * 4;
        pos[o] = cs * rows[j]; pos[o + 1] = sn * rows[j]; pos[o + 2] = 0;
        const fadeTail = Math.min(1, k * 3);
        colr[c] = col.r * glow; colr[c + 1] = col.g * glow; colr[c + 2] = col.b * glow; colr[c + 3] = al[j] * alpha * fadeTail;
      }
    }
    geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true;
    lines.forEach((l, k) => {
      const ah = a0 + (a1 - a0) * head, back = 0.25 + 0.12 * k, len = R * (0.5 + 0.15 * k);
      l.visible = alpha > 0.05;
      const rr = R + (k - lineN / 2) * 0.18, aa = ah - Math.sign(a1 - a0) * back;
      l.position.set(Math.cos(aa) * rr, Math.sin(aa) * rr, 0.02 * k);
      l.rotation.set(0, 0, aa + Math.PI / 2); l.scale.set(len * alpha, 1, 1);
      (l.material as THREE.MeshBasicMaterial).opacity = 0.6 * alpha;
    });
  } };
});

// ---------------------------------------------------------------- leaves
// Maple leaves drifting down through a box (an endless field): they sway, flutter and turn; colours from a palette.
//   centre [x,y,z], box [w,h,d], count, size, colors, wind [x,z] (studs/frame), fall (studs/frame)
let LEAF: THREE.Texture | null = null;
const leafTexture = () => {
  if (LEAF) return LEAF;
  const S = 128, c = document.createElement("canvas"); c.width = c.height = S;
  const g = c.getContext("2d")!; g.translate(S / 2, S / 2); g.fillStyle = "#ffffff";
  g.beginPath();
  // five lobes: a maple-leaf star with pointed tips
  for (let i = 0; i <= 10; i++) {
    const a = -Math.PI / 2 + (i / 10) * Math.PI * 2, rr = i % 2 === 0 ? S * 0.46 : S * 0.2;
    const lobe = i % 2 === 0 && (i === 4 || i === 6) ? 0.75 : 1;
    g.lineTo(Math.cos(a) * rr * lobe, Math.sin(a) * rr * lobe);
  }
  g.closePath(); g.fill();
  g.fillRect(-S * 0.02, S * 0.1, S * 0.04, S * 0.36);   // stem
  return (LEAF = new THREE.CanvasTexture(c));
};
vfx.add("leaves", (p, seed) => {
  const n = p.count ?? 60, box = (p.box ?? [30, 16, 30]) as [number, number, number], c = (p.centre ?? [0, 8, 0]) as [number, number, number];
  const cols = (p.colors ?? ["#d8502a", "#e8862a", "#c43a22", "#f0b030", "#b8301e"]) as string[];
  const geo = new THREE.PlaneGeometry(1, 1);
  const mat = new THREE.MeshStandardMaterial({ map: leafTexture(), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.7 });
  const inst = new THREE.InstancedMesh(geo, mat, n); inst.frustumCulled = false; inst.castShadow = false;
  const r0 = rng(seed + 21), L = Array.from({ length: n }, (_, i) => ({
    x: r0(), y: r0(), z: r0(), ph: r0() * 100, s: (p.size ?? 0.45) * (0.7 + r0() * 0.6), fall: (p.fall ?? 0.045) * (0.7 + r0() * 0.6),
    k: new THREE.Vector3(r0() - 0.5, r0() - 0.5, r0() - 0.5).normalize(), col: new THREE.Color(cols[i % cols.length]),
  }));
  L.forEach((l, i) => inst.setColorAt(i, l.col));
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  const wind = (p.wind ?? [0.03, 0.01]) as [number, number];
  const wrap = (u: number) => u - Math.floor(u);
  return { object: inst, update: (f: number) => {
    L.forEach((l, i) => {
      const t = f + l.ph * 10;
      const y = wrap(l.y - (t * l.fall) / box[1]);
      const x = wrap(l.x + (t * wind[0]) / box[0] + 0.02 * Math.sin(t * 0.09 + l.ph));
      const z = wrap(l.z + (t * wind[1]) / box[2] + 0.02 * Math.cos(t * 0.07 + l.ph));
      v.set(c[0] + (x - 0.5) * box[0], c[1] + (y - 0.5) * box[1], c[2] + (z - 0.5) * box[2]);
      q.setFromAxisAngle(l.k, t * 0.09 + l.ph);
      m.compose(v, q, sc.set(l.s, l.s, l.s)); inst.setMatrixAt(i, m);
    });
    inst.instanceMatrix.needsUpdate = true;
  } };
});

// ---------------------------------------------------------------- ground fog
// Low wisps hugging the ground: big soft discs a stud or two up, drifting slowly. area [x0, z0, x1, z1], count, size, opacity, color, y
let FOG: THREE.Texture | null = null;
vfx.add("groundfog", (p, seed) => {
  FOG ??= softDiscTexture(128, 0.0);
  const g = new THREE.Group(), r0 = rng(seed + 33), a = (p.area ?? [-20, -30, 20, 10]) as [number, number, number, number];
  const puffs = Array.from({ length: p.count ?? 26 }, () => {
    const mat = new THREE.SpriteMaterial({ map: FOG, color: new THREE.Color(p.color ?? "#fff4e6"), transparent: true, depthWrite: false, opacity: (p.opacity ?? 0.16) * (0.6 + r0() * 0.6) });
    const s = new THREE.Sprite(mat), size = (p.size ?? 9) * (0.6 + r0() * 0.8);
    s.scale.set(size * 1.8, size * 0.45, 1); g.add(s);
    return { s, x: a[0] + r0() * (a[2] - a[0]), z: a[1] + r0() * (a[3] - a[1]), y: (p.y ?? 0.7) + r0() * 0.8, ph: r0() * 6.28, sp: 0.01 + r0() * 0.015 };
  });
  return { object: g, update: (f: number) => {
    for (const u of puffs) u.s.position.set(u.x + Math.sin(f * u.sp + u.ph) * 2 + f * 0.01, u.y + Math.sin(f * 0.02 + u.ph) * 0.15, u.z + Math.cos(f * u.sp + u.ph) * 1.2);
  } };
});

// ---------------------------------------------------------------- wet stone floor
// Polished wet flagstones: a mirror just under a stone floor that lets some of it through, so the sky, buildings and
// characters reflect softly in the stones (strongest where it is wettest). area [x0, z0, x1, z1], color, color2, tile, wet (0..1), tint
vfx.add("wetfloor", (p) => {
  const a = (p.area ?? [-40, -60, 40, 30]) as [number, number, number, number], w = a[2] - a[0], d = a[3] - a[1];
  const g = new THREE.Group();
  // a very long floor is cut into tiles: huge triangles lose depth precision in the software renderer
  const long = Math.max(w, d) > 150, plane = () => new THREE.PlaneGeometry(w, d, long ? Math.ceil(w / 12) : 1, long ? Math.ceil(d / 12) : 1);
  const mirror = new Reflector(plane(), { textureWidth: 1024, textureHeight: 1024, color: new THREE.Color(p.tint ?? "#7a7a80") });
  mirror.rotation.x = -Math.PI / 2; mirror.position.set((a[0] + a[2]) / 2, 0.004, (a[1] + a[3]) / 2);
  g.add(mirror);
  const mat = new THREE.MeshStandardMaterial({ color: p.color ?? "#a8a29a", roughness: 0.32, metalness: 0.05, transparent: true, opacity: 1 - (p.wet ?? 0.3), depthWrite: true });
  applySurface(mat, { kind: p.kind ?? "flag", tile: p.tile ?? 7, color2: p.color2 ?? "#8a847c", strength: p.strength ?? 1.4, wear: p.wear ?? 0.75, soft: p.soft }, p.color ?? "#a8a29a", [w, d, 0]);
  mat.roughness = p.rough ?? 0.8;   // the mirror underneath gives the wet look; a glossy top layer turns the low sun into a blown-out glare
  const floor = new THREE.Mesh(plane(), mat);
  floor.rotation.x = -Math.PI / 2; floor.position.set((a[0] + a[2]) / 2, 0.012, (a[1] + a[3]) / 2); floor.receiveShadow = true;
  g.add(floor);
  return { object: g, update: () => {} };
});

// hash01 is re-exported for builders that want per-item randomness without their own rng
export { hash01 };
