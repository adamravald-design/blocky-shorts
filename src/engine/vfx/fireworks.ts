// Fireworks (2026-12-20, "Every firework color is a burning metal"): a shell climbing on a spark trail, then a spherical burst
// of stars with trailing streaks, air drag, a little gravity, twinkle at the end of their life and a coloured flash that lights
// the world (wet stone shows it). Also "lamp": a plain point light for lantern-lit night streets.
// Like every effect: a pure function of the frame.
import * as THREE from "three";
import { vfx } from "./index";
import { hash01 } from "../core/rng";
import { softDiscTexture } from "../tex/textures";

const GF = 0.006;   // gravity on stars, studs / frame^2 (floaty, like the real thing seen from far away)

/** directions spread evenly over a sphere (golden-angle spiral), jittered */
const sphereDirs = (n: number, seed: number) => Array.from({ length: n }, (_, i) => {
  const y = 1 - (2 * (i + 0.5)) / n, r = Math.sqrt(1 - y * y), a = i * 2.399963 + seed;
  const j = 0.12, d = new THREE.Vector3(Math.cos(a) * r + (hash01(seed + i * 3) - 0.5) * j, y + (hash01(seed + i * 5) - 0.5) * j, Math.sin(a) * r + (hash01(seed + i * 7) - 0.5) * j);
  return d.normalize();
});

// { type: "firework", pos: [x, y, z] (burst point), f: burst frame, colors: ["#ff3a2a"], n: 110 stars, speed: 1.1 (studs/frame),
//   drag: 0.07, life: 42 frames, size: 0.32, trail: 7 (streak length in samples), from: [x, y, z] + rise: 22 (launch climb; 0 = none),
//   light: 120 (flash), reach: 260, white: frame after the burst at which the colour washes out to white (an overheated blue),
//   twinkle: true, flash: 1 (the bright bloom ball at the centre) }
vfx.add("firework", (p, seed) => {
  const at = new THREE.Vector3(...((p.pos ?? [0, 60, -40]) as [number, number, number]));
  const f0 = p.f ?? 0, n = p.n ?? 110, sp = p.speed ?? 1.1, k = p.drag ?? 0.07, life = p.life ?? 42, size = p.size ?? 0.32;
  const K = p.trail ?? 7, cols = ((p.colors ?? ["#ff3a2a"]) as string[]).map((c) => new THREE.Color(c));
  const white = p.white as number | undefined, rise = p.rise ?? 0;
  const from = p.from ? new THREE.Vector3(...(p.from as [number, number, number])) : null;
  const g = new THREE.Group();
  const geo = new THREE.IcosahedronGeometry(1, 1);
  const mk = () => new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, fog: false });
  const stars = new THREE.InstancedMesh(geo, mk(), n * K);
  stars.instanceMatrix.setUsage(THREE.DynamicDrawUsage); stars.frustumCulled = false;
  stars.setColorAt(0, new THREE.Color(0)); g.add(stars);
  const dirs = sphereDirs(n, seed % 1000), speeds = dirs.map((_, i) => sp * (0.82 + 0.36 * hash01(seed + i * 11)));
  // the launch: a gold head with a fading spark trail, decelerating up to the burst point
  const TL = 12, shell = new THREE.InstancedMesh(geo, mk(), TL); shell.frustumCulled = false; shell.setColorAt(0, new THREE.Color(0));
  if (from && rise > 0) g.add(shell);
  const flashTex = softDiscTexture(128, 0.0);
  const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, color: cols[0].clone().lerp(new THREE.Color("#ffffff"), 0.4), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, fog: false }));
  flash.position.copy(at); g.add(flash);
  const light = new THREE.PointLight(cols[0], 0, p.reach ?? 260, 1);
  light.position.copy(at); g.add(light);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), pos = new THREE.Vector3(), c = new THREE.Color();
  const WHITE = new THREE.Color("#fff6e8"), GOLD = new THREE.Color("#ffc46a");
  const starPos = (i: number, t: number, out: THREE.Vector3) => {
    const travel = (speeds[i] * (1 - Math.exp(-k * t))) / k;
    return out.copy(at).addScaledVector(dirs[i], travel).add(new THREE.Vector3(0, -0.5 * GF * t * t, 0));
  };
  const shellPos = (t: number, out: THREE.Vector3) => {   // t in [0, rise]: ease-out climb with a slight wobble
    const u = Math.min(1, Math.max(0, t / rise)), e = 1 - Math.pow(1 - u, 2.2);
    out.copy(from!).lerp(at, e); out.x += Math.sin(t * 0.9 + seed) * 0.25 * (1 - u); return out;
  };
  const hide = (mesh: THREE.InstancedMesh, count: number) => { m.makeScale(0, 0, 0); for (let i = 0; i < count; i++) mesh.setMatrixAt(i, m); mesh.instanceMatrix.needsUpdate = true; };
  return {
    object: g,
    update: (f) => {
      const t = f - f0;
      // ---- launch
      if (from && rise > 0) {
        const tl = t + rise;
        if (tl < 0 || t >= 0) hide(shell, TL);
        else {
          for (let j = 0; j < TL; j++) {
            const tj = tl - j * 1.5;
            if (tj < 0) { m.makeScale(0, 0, 0); shell.setMatrixAt(j, m); continue; }
            shellPos(tj, pos); const sc = j === 0 ? 0.6 : 0.34 * (1 - j / TL);
            pos.x += (hash01(seed + j * 13 + Math.floor(f)) - 0.5) * 0.25 * j / TL;
            m.compose(pos, q, s.setScalar(sc)); shell.setMatrixAt(j, m);
            shell.setColorAt(j, c.copy(GOLD).multiplyScalar((j === 0 ? 3 : 1.6) * Math.pow(1 - j / TL, 1.4)));
          }
          shell.instanceMatrix.needsUpdate = true; if (shell.instanceColor) shell.instanceColor.needsUpdate = true;
        }
      }
      // ---- burst
      if (t < 0 || t > life + K) { hide(stars, n * K); flash.visible = false; light.intensity = 0; return; }
      flash.visible = t < 10;
      const fl = Math.exp(-t / 3.2) * (p.flash ?? 1);
      flash.scale.setScalar(6 + 26 * (1 - Math.exp(-t / 1.5))); (flash.material as THREE.SpriteMaterial).opacity = Math.min(1, fl * 1.4);
      light.intensity = (p.light ?? 120) * (0.25 + 0.75 * Math.exp(-t / 7)) * Math.max(0, 1 - t / (life * 0.9));
      for (let i = 0; i < n; i++) {
        const base = cols[i % cols.length];
        for (let j = 0; j < K; j++) {
          const idx = i * K + j, tj = t - j * 1.15;
          if (tj < 0) { m.makeScale(0, 0, 0); stars.setMatrixAt(idx, m); continue; }
          const age = tj / life;
          let b = age > 1 ? 0 : (1 - age * age) * (tj < 3 ? 2.2 : 1.5);
          if ((p.twinkle ?? true) && age > 0.55 && j === 0) b *= hash01(seed + i * 17 + Math.floor(f / 2) * 7) > 0.45 ? 1.6 : 0.15;
          b *= Math.pow(1 - j / K, 1.6) * (j === 0 ? 1 : 0.75);
          starPos(i, tj, pos);
          m.compose(pos, q, s.setScalar(size * (j === 0 ? 1 : 0.8 - 0.4 * j / K) * (1 - 0.35 * age)));
          stars.setMatrixAt(idx, m);
          c.copy(base);
          if (white !== undefined && tj > white) c.lerp(WHITE, Math.min(1, (tj - white) / 5));
          else if (tj < 2) c.lerp(WHITE, 0.5 * (1 - tj / 2));
          stars.setColorAt(idx, c.multiplyScalar(b));
        }
      }
      stars.instanceMatrix.needsUpdate = true; if (stars.instanceColor) stars.instanceColor.needsUpdate = true;
      if (white !== undefined && t > white) light.color.copy(cols[0]).lerp(WHITE, Math.min(1, (t - white) / 5));
    },
  };
});

// { type: "lamp", pos: [x, y, z], color: "#ffb860", light: 6, reach: 16, flicker: 0.05, path: [[f, x, y, z], ...] } -- a lantern's light on the street
vfx.add("lamp", (p, seed) => {
  const light = new THREE.PointLight(p.color ?? "#ffb860", p.light ?? 6, p.reach ?? 16, 2);
  light.position.set(...((p.pos ?? [0, 3, 0]) as [number, number, number]));
  const base = light.intensity, fl = p.flicker ?? 0.05;
  const path = p.path as [number, number, number, number][] | undefined;   // a lantern that is carried: [frame, x, y, z], straight between them
  return { object: light, update: (f) => { light.intensity = base * (1 - fl + fl * Math.sin(f * 0.43 + seed) * Math.sin(f * 0.17 + seed * 2));
    if (path) { let k = 1; while (k < path.length - 1 && f > path[k][0]) k++; const a = path[k - 1], b = path[k] ?? a, u = Math.min(1, Math.max(0, (f - a[0]) / Math.max(1, b[0] - a[0]))); light.position.set(a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u); } } };
});
