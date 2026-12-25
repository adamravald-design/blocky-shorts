// The night walker (2026-12-25, "reflector"): a giant of blue-grey stone and snow who steps over the town. Only his foot, ankle and shin are ever near.
//   "giantleg"  path [[f, x, y, z], ...] = the middle of the sole (y 0 = standing on the ground), pitch [[f, deg], ...] toes up (+) or down (-),
//               curl [[f, 0..1], ...] toes spread and lift, yaw degrees (0 = toes toward +z), size (1 = a foot 30 studs long), left: true mirrors it
// Pure functions of the frame. Stone below, snow on everything that faces up.
import * as THREE from "three";
import { vfx } from "./index";
import { applySurface } from "../tex/surface";
import { boulder, fbm, keyed, noise, shade, smooth } from "./giant";

type V3 = [number, number, number];
const ROCK = ["#7f8aa0", "#a3adbf", "#5d677c"].map((c) => new THREE.Color(c)), SNOW = [new THREE.Color("#f2f7ff"), new THREE.Color("#d3e0f2")], CRACK = new THREE.Color("#262c3a");
const skin = () => { const m = new THREE.MeshStandardMaterial({ roughness: 0.95 }); applySurface(m, { kind: "grit", tile: 9, color2: "#d4dae6", strength: 0.45 }, "#ffffff", [9, 9, 9]); m.vertexColors = true; return m; };
const frost = (g: THREE.BufferGeometry, line: number, sole = false) => {
  g.computeVertexNormals(); const P = g.attributes.position, N = g.attributes.normal, col = new Float32Array(P.count * 3), uv = new Float32Array(P.count * 2), c = new THREE.Color(), s = new THREE.Color();
  for (let i = 0; i < P.count; i++) {
    const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = fbm(x * 0.14, y * 0.14, z * 0.14), n2 = noise(x * 0.6, y * 0.6, z * 0.6);
    c.copy(ROCK[0]).lerp(n > 0 ? ROCK[1] : ROCK[2], Math.min(1, Math.abs(n) * 2.8)).multiplyScalar(0.9 + 0.1 * Math.sin(y * 1.3 + n * 9));
    const vein = Math.abs(fbm(x * 0.09 + 9, y * 0.09, z * 0.09)); c.lerp(CRACK, 0.75 * smooth(0.022, 0.006, vein));
    if (sole) c.lerp(CRACK, 0.25 * smooth(-0.2, -0.8, N.getY(i)));
    s.copy(SNOW[0]).lerp(SNOW[1], n2); c.lerp(s, smooth(line - 0.12, line + 0.1, N.getY(i) + n * 0.6));
    col.set([c.r, c.g, c.b], i * 3); uv.set([(x + z * 0.62) / 9, (y + z * 0.62) / 9], i * 2);
  }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); return g;
};
/** bend a block of rock into the shape a function gives each of its points */
const bend = (g: THREE.BufferGeometry, fn: (x: number, y: number, z: number) => V3) => { const P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setXYZ(i, ...fn(P.getX(i), P.getY(i), P.getZ(i))); return g; };

vfx.add("giantleg", (p) => {
  const g = new THREE.Group(), foot = new THREE.Group(), S = p.size ?? 1; g.add(foot); foot.scale.set(p.left ? -S : S, S, S); foot.rotation.order = "YXZ";
  const mesh = (geo: THREE.BufferGeometry, line = 0.62, sole = false) => { const mat = skin(); if (p.left) mat.side = THREE.DoubleSide; return shade(new THREE.Mesh(frost(geo, line, sole), mat)); };
  // the foot: heel at z -13, ball at z 9; an arch below, the instep rising to the ankle
  const L = (z: number) => (z + 14) / 24, body = bend(boulder(13.5, 10, 25, 3.0, 64, 0.05, 21), (x, y, z) => {
    const t = Math.min(1, Math.max(0, L(z))), wide = 0.78 + 0.34 * smooth(0.25, 0.95, t), top = 1.35 - 0.78 * smooth(0.2, 1.0, t), arch = 1.6 * Math.exp(-(((t - 0.48) / 0.2) ** 2)) * smooth(3, -4, x);
    return [x * wide, y > 0 ? 4.6 + y * top : Math.max(0, 4.6 + y * 0.94) + arch, z - 2];
  }); foot.add(mesh(body, 0.5, true));
  // five toes, the big one on the inside; each hinges at its knuckle
  const toes = [[-5.0, 5.4, 8.4, 5.0, 9.6], [-0.9, 3.7, 7.2, 3.9, 10.2], [2.3, 3.4, 6.4, 3.6, 9.5], [5.1, 3.1, 5.6, 3.3, 8.2], [7.5, 2.9, 4.8, 3.0, 6.4]].map(([x, w, l, h, z], k) => {
    const j = new THREE.Group(); j.position.set(x, 2.5, z - 1.6); const pad = mesh(bend(boulder(w, h, l, 2.7, 26, 0.06, 31 + k), (a, b, c) => [a * (1 + 0.12 * smooth(0, l / 2, c)), b * (1 + 0.1 * smooth(0, l / 2, c)), c]), 0.7, true); pad.position.set(0, h / 2 - 2.5, l / 2 - 0.4); j.add(pad);
    const nail = shade(new THREE.Mesh(new THREE.SphereGeometry(1, 28, 16).scale(w * 0.31, h * 0.24, l * 0.13), new THREE.MeshStandardMaterial({ color: "#c3c6c8", roughness: 0.42 }))); nail.position.set(0, h * 0.36, l * 0.415); nail.rotation.x = 0.75; pad.add(nail);
    j.rotation.y = (k - 1.2) * 0.045; foot.add(j); return j;
  });
  for (const sx of [-1, 1]) { const b = mesh(boulder(4.4, 5, 5, 2.2, 18, 0.08, 50 + sx), 0.7); b.position.set(sx * 5.3, 12, -8); foot.add(b); }          // ankle bones
  // the shin goes up out of the picture; it stays upright while the foot tilts
  const leg = new THREE.Group(); leg.position.set(0, 9.5, -8); foot.add(leg);
  const shin = mesh(bend(boulder(12, 92, 12.5, 2.9, 60, 0.05, 61), (x, y, z) => { const t = (y + 46) / 92, k = 0.86 + 0.42 * smooth(0.05, 0.5, t); return [x * k, y + 42, z * k - 3.4 * Math.sin(Math.PI * Math.min(1, t * 1.3)) * (z < 0 ? 1 : 0.2)]; }), 0.55); leg.add(shin);
  const cuff = mesh(boulder(17, 7, 17, 2.3, 34, 0.22, 71), 0.25); cuff.position.y = 26; leg.add(cuff);                                                       // a ledge of rock with snow lying on it
  g.traverse((o) => { o.userData.giantPart = true; });
  const R = THREE.MathUtils.degToRad, update = (f: number) => {
    foot.position.set(keyed(p.path, f, 1), keyed(p.path, f, 2), keyed(p.path, f, 3)); const a = -R(keyed(p.pitch, f)), c = keyed(p.curl, f); foot.rotation.set(a, R(p.yaw ?? 0), 0); leg.rotation.x = -a * 0.85;
    toes.forEach((t, k) => { t.rotation.x = -c * (0.42 + 0.05 * k); t.rotation.y = (k - 1.2) * (0.045 + 0.05 * c); });
  };
  update(0); return { object: g, update };
});
