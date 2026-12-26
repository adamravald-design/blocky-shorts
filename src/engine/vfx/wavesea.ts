// The city on a giant wave (2026-12-25, "If We Touch Land, We All Die").
//   "wave"     one endless ridge of water along z, travelling towards +x. Its top is flat at y 0 (the city stands there), the sea lies at y -H.
//              H [[f, studs], ...] height; len: half length of the ridge; speed: how fast the water streams up the face; calm: 0..1 hides ripples; flat [[f, 0..1], ...] sinks it
//   "wavecity" blocks of houses on the deck: rect [x0, z0, x1, z1], clear [[x0, z0, x1, z1], ...], tall (tower chance), seed
//   "coast"    a beach with palms, houses and hills: x [[f, studs], ...] = where the sand begins, y [[f, studs], ...] = sea level
// Pure functions of the frame.
import * as THREE from "three";
import { vfx } from "./index";
import { keyed } from "./giant";
import { rng } from "../core/rng";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";

const val = (k: number | number[][] | undefined, f: number, d: number) => (k === undefined ? d : typeof k === "number" ? k : keyed(k as never, f));
const smooth = THREE.MathUtils.smoothstep;
// cross-section, back of the wave -> front: x in units of H, y 0..1
const PROFILE: [number, number][] = [[-14, 0], [-9, 0], [-5.5, 0.01], [-3.6, 0.1], [-2.4, 0.34], [-1.5, 0.7], [-0.95, 0.94], [-0.68, 1], [-0.3, 1], [0.04, 1], [0.24, 0.992], [0.38, 0.955], [0.48, 0.885], [0.505, 0.83],
  [0.455, 0.8], [0.34, 0.795], [0.2, 0.75], [0.135, 0.62], [0.14, 0.46], [0.215, 0.3], [0.38, 0.16], [0.68, 0.065], [1.2, 0.015], [2.2, 0], [5, 0], [14, 0]];
const NS = 250, NZ = 150;

const NOISE = `
float h21(vec2 p){ p = fract(p * vec2(123.34, 345.45)); p += dot(p, p + 34.345); return fract(p.x * p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), f.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ return vn(p)*0.5 + vn(p*2.03+7.1)*0.27 + vn(p*4.1+3.7)*0.15 + vn(p*8.3+1.9)*0.08; }
`;

vfx.add("wave", (p, seed) => {
  const g = new THREE.Group(), len = p.len ?? 420, R = rng(seed + 11), cols = (p.colors ?? ["#06415e", "#0f86a4", "#49d6cf"]) as string[];
  const curve = new THREE.CatmullRomCurve3(PROFILE.map(([x, y]) => new THREE.Vector3(x, y, 0)), false, "catmullrom", 0.5);
  // more points where the shape bends (the lip and the face)
  const prof = Array.from({ length: NS }, (_, i) => { const t = i / (NS - 1), s = t < 0.12 ? (t / 0.12) * 0.16 : t < 0.9 ? 0.16 + ((t - 0.12) / 0.78) * 0.74 : 0.9 + ((t - 0.9) / 0.1) * 0.1; return curve.getPoint(s); });
  const arc: number[] = [0]; for (let i = 1; i < NS; i++) arc[i] = arc[i - 1] + prof[i].distanceTo(prof[i - 1]);
  const lipI = prof.reduce((b, q, i) => (q.y > 0.5 && q.x > prof[b].x ? i : b), Math.floor(NS / 2)), frontI = prof.findIndex((q, i) => i > lipI && q.y < 0.02);
  const zs = Array.from({ length: NZ }, (_, j) => { const t = (j / (NZ - 1)) * 2 - 1; return Math.sign(t) * (Math.abs(t) * 0.35 + Math.pow(Math.abs(t), 3) * 0.65) * 1700; });
  const N = NS * NZ, pos = new Float32Array(N * 3), info = new Float32Array(N * 4), idx: number[] = [];
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NS; i++) {
    const k = j * NS + i, q = prof[i], face = i >= lipI && i <= frontI ? 1 : 0;
    const lip = Math.exp(-Math.pow((arc[i] - arc[lipI]) / 0.16, 2));
    info.set([arc[i], q.y, face, lip], k * 4);
    if (i < NS - 1 && j < NZ - 1) idx.push(k, k + NS, k + 1, k + 1, k + NS, k + NS + 1);
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("aInfo", new THREE.BufferAttribute(info, 4)); geo.setIndex(idx);
  const u = { uT: { value: 0 }, uH: { value: 100 }, uDeep: { value: new THREE.Color(cols[0]) }, uMid: { value: new THREE.Color(cols[1]) }, uLite: { value: new THREE.Color(cols[2]) }, uGrow: { value: 1 } };
  const mat = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.22, metalness: 0.0, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, u);
    sh.vertexShader = "attribute vec4 aInfo; varying vec4 vInfo; varying float vZ; varying float vTaper;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvInfo = aInfo; vZ = position.z;");
    sh.fragmentShader = "varying vec4 vInfo; varying float vZ; uniform float uT, uH, uGrow; uniform vec3 uDeep, uMid, uLite;\nfloat gFoam;\n" + NOISE + sh.fragmentShader
      .replace("#include <color_fragment>", `#include <color_fragment>
        float a = vInfo.x * uH, hh = vInfo.y * uGrow, face = vInfo.z;
        vec2 fl = vec2(a + uT, vZ);                                   // the water streams from the sea ahead, up the face and over the top
        float warp = fbm(fl * vec2(0.012, 0.03)) * 9.0;
        // body: dark at the foot, light and glassy at the top, with long bands bent along the face
        float band = fbm(vec2(fl.x * 0.018, (fl.y + warp) * 0.085));
        vec3 c = mix(uDeep, uMid, smoothstep(0.02, 0.62, hh + (band - 0.5) * 0.35));
        c = mix(c, uLite, smoothstep(0.6, 1.0, hh + (band - 0.5) * 0.3) * (0.35 + 0.65 * face));
        c *= 0.86 + 0.3 * fbm(vec2(fl.x * 0.05, fl.y * 0.16 + warp * 0.2));
        // foam: thin lines pulled up the face, broken lace on the open sea, thick white along the lip
        float ln = fbm(vec2(fl.x * 0.022, (fl.y + warp * 1.4) * 0.22));
        float lines = smoothstep(0.045, 0.0, abs(ln - 0.5)) * smoothstep(0.08, 0.5, hh) * 0.75;
        float cell = fbm(fl * vec2(0.06, 0.06) + warp * 0.12), lace = smoothstep(0.035, 0.0, abs(cell - 0.52)) * smoothstep(0.42, 0.66, fbm(fl * 0.013 + 4.0));
        float top = smoothstep(0.0, 1.0, vInfo.w * 1.25 + (fbm(fl * vec2(0.05, 0.12)) - 0.5) * 1.1) * smoothstep(0.35, 0.8, uGrow);
        float back = (1.0 - face) * smoothstep(0.55, 0.95, hh) * smoothstep(0.5, 0.62, fbm(fl * vec2(0.035, 0.05)));
        gFoam = clamp(max(max(lines, lace * 0.6), max(top, back * 0.7)), 0.0, 1.0);
        diffuseColor.rgb = mix(c, vec3(0.80, 0.88, 0.91), gFoam);`)
      .replace("#include <roughnessmap_fragment>", "float roughnessFactor = mix(roughness, 0.85, gFoam);")
      .replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>
        { vec2 q = fl * vec2(0.09, 0.14); float e = 0.35; float n0 = fbm(q), nx = fbm(q + vec2(e, 0.0)), ny = fbm(q + vec2(0.0, e));
          float far = clamp(120.0 / max(120.0, length(vViewPosition)), 0.0, 1.0);
          normal = normalize(normal + (vec3((nx - n0), (ny - n0), 0.0)) * 1.1 * far); }`)
      .replace("#include <emissivemap_fragment>", `#include <emissivemap_fragment>
        totalEmissiveRadiance += uLite * face * smoothstep(0.5, 0.95, hh) * (1.0 - gFoam) * 0.22;   // daylight shining through the thin top`);
  };
  const sea = new THREE.Mesh(geo, mat); sea.receiveShadow = true; sea.castShadow = false; sea.frustumCulled = false; g.add(sea);
  // chunky toy foam along the lip, drops falling from it, spray blown back
  const nF = p.foam ?? 3200, ball = new THREE.IcosahedronGeometry(1, 2), white = new THREE.MeshStandardMaterial({ color: "#e4f0f4", roughness: 0.95 });
  // a knobbly lump, like whipped cream: a ball with bumps pushed out of it
  const lump = new THREE.IcosahedronGeometry(1, 5), LP = lump.attributes.position, bumps = Array.from({ length: 26 }, () => new THREE.Vector3(R() - 0.5, R() - 0.35, R() - 0.5).normalize()), lv = new THREE.Vector3();
  for (let i = 0; i < LP.count; i++) { lv.fromBufferAttribute(LP, i).normalize(); let k = 0.74; for (const b of bumps) { const d = lv.distanceTo(b); if (d < 0.5) k = Math.max(k, 0.74 + 0.34 * Math.sqrt(1 - (d / 0.5) ** 2)); } lv.multiplyScalar(k); LP.setXYZ(i, lv.x, lv.y * 0.85, lv.z); }
  lump.computeVertexNormals();
  const foam = new THREE.InstancedMesh(lump, white, nF); foam.castShadow = true; foam.receiveShadow = true; foam.frustumCulled = false; g.add(foam);
  const near = p.foamLen ?? 260, F = Array.from({ length: nF }, () => { const z = (R() * 2 - 1) * near; return { z, r: 0.9 + Math.pow(R(), 2.2) * 2.7, a: (R() - 0.62) * 0.26, out: (R() - 0.45) * 0.5, yaw: R() * 6.3, ph: R(), per: 50 + R() * 60, side: R() - 0.5 }; });
  const nD = p.drops ?? 800, drops = new THREE.InstancedMesh(ball, white, nD); drops.frustumCulled = false; drops.castShadow = false; g.add(drops);
  const Dp = Array.from({ length: nD }, () => ({ z: (R() * 2 - 1) * near, r: 0.1 + R() * R() * 0.5, ph: R(), per: 36 + R() * 34, vx: 0.2 + R() * 0.75, vy: R() * 0.55 - 0.05, vz: (R() - 0.5) * 0.3 }));
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
  const UP = new THREE.Vector3(0, 1, 0), ID = new THREE.Quaternion();
  const taper = (z: number) => 1 - smooth(Math.abs(z + (p.shift ?? 0)), len * 0.55, len * 1.25);
  const calm = p.calm ?? 0, deck = (p.deck ?? [-62, -330, 28, 26]) as number[];
  const quiet = (x: number, z: number) => smooth(Math.max(deck[0] - x, x - deck[2], deck[1] - z, z - deck[3]), 2, 22);
  const ripple = (a: number, z: number, T: number, y: number) => Math.sin((a + T) * 0.05 + z * 0.021) * 1.5 + Math.sin((a + T) * 0.11 - z * 0.047 + 1.7) * 0.8 + Math.sin(z * 0.09 + (a + T) * 0.02) * 0.9 * (0.4 + y);
  const update = (f: number) => {
    const H = val(p.H, f, 110), gone = 1 - val(p.flat, f, 0), T = f * (p.speed ?? 1.5);
    u.uT.value = T; u.uH.value = H; u.uGrow.value = gone;
    const y0 = -H * gone + (p.y ?? -1.7), X = H * (0.55 + 0.45 * gone);
    for (let j = 0; j < NZ; j++) { const z = zs[j], k = taper(z) * gone, bow = Math.pow(Math.max(0, Math.abs(z) - 60) / 400, 2) * -90;       // the ends lag behind: seen from far the ridge is a bow
      for (let i = 0; i < NS; i++) {
        const c = prof[i], o = (j * NS + i) * 3, a = arc[i] * H, x = c.x * X, on = c.y > 0.9 ? quiet(x, z) : 1;
        const far = Math.abs(c.x) > 3 ? 0.4 : 1, w = (1 - calm) * on * far * ripple(a, z, T, c.y);
        const face = info[(j * NS + i) * 4 + 2];
        // on a taper the overhang unrolls into a plain hump
        const bx = THREE.MathUtils.lerp(Math.min(c.x, 0.2 + (1 - c.y) * 1.3), c.x, smooth(k, 0.45, 1)) * X;
        pos[o] = (c.x > 0 && c.y > 0.02 ? bx : x) + bow * smooth(c.y, 0, 0.3) + (face ? w * 0.9 : 0); pos[o + 1] = y0 + c.y * H * k + (face ? w * 0.35 : w); pos[o + 2] = z;
      }
    }
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
    // pieces of foam ride the lip: they roll over it and are replaced at the back
    const at = (aa: number, z: number, o: THREE.Vector3) => { let i = lipI; const target = arc[lipI] + aa; while (i > 1 && arc[i] > target) i--; while (i < NS - 2 && arc[i] < target) i++; const c = prof[i], on = quiet(c.x * X, z), w = (1 - calm) * on * ripple(arc[i] * H, z, T, c.y), fc = i >= lipI; const bx = THREE.MathUtils.lerp(Math.min(c.x, 0.2 + (1 - c.y) * 1.3), c.x, smooth(taper(z) * gone, 0.45, 1)); return o.set(bx * X + Math.pow(Math.max(0, Math.abs(z) - 60) / 400, 2) * -90 + (fc ? w * 0.9 : 0), y0 + c.y * H * taper(z) * gone + (fc ? w * 0.35 : w), z); };
    F.forEach((b, i) => { const t = (f / b.per + b.ph) % 1, e = Math.sin(t * Math.PI); at(b.a * 0.7 + (0.5 - t) * 0.09, b.z, v); v.x += b.out * b.r * 0.7 + Math.sin(f * 0.06 + b.ph * 9) * 0.4; v.y += b.r * 0.02; const r = b.r * (0.35 + 0.65 * Math.pow(e, 0.5)) * Math.min(1, gone * 2 - 0.4) * taper(b.z); m.compose(v, q.setFromAxisAngle(UP, b.yaw), s.setScalar(Math.max(0.001, r))); foam.setMatrixAt(i, m); });
    foam.instanceMatrix.needsUpdate = true;
    Dp.forEach((d, i) => { const t = (f / d.per + d.ph) % 1, n = t * d.per; at(0.02, d.z, v); v.x += d.vx * n; v.y += d.vy * n - 0.016 * n * n; v.z += d.vz * n; m.compose(v, ID, s.setScalar(Math.max(0.001, d.r * (1 - t * t) * Math.min(1, t * 8) * (gone > 0.6 ? 1 : 0)))); drops.setMatrixAt(i, m); });
    drops.instanceMatrix.needsUpdate = true;
  };
  // the wave as a piece that can be placed: x (studs or keys), yaw 180 = coming the other way
  const place = (f: number) => { g.position.x = val(p.x, f, 0); g.rotation.y = ((p.yaw ?? 0) * Math.PI) / 180; };
  update(0); place(0); return { object: g, update: (f: number) => { update(f); place(f); } };
});

// two seas slam together: a wall of white water thrown up along a line. pos [x, y], z [from, to], at: frame of the hit, up: studs it reaches, spread, size, count, speed: how fast the burst runs along the line
vfx.add("seaburst", (p, seed) => {
  const R = rng(seed * 31 + 9), n = p.count ?? 900, [z0, z1] = (p.z ?? [-300, 150]) as number[], at = p.at ?? 0, up = p.up ?? 110, g = p.g ?? 0.42, spread = p.spread ?? 1.6, size = p.size ?? 7, zc = p.zc ?? (z0 + z1) / 2;
  const lump = mergeVertices(new THREE.IcosahedronGeometry(1, 4).deleteAttribute("normal").deleteAttribute("uv")), P = lump.attributes.position, B = Array.from({ length: 18 }, () => new THREE.Vector3(R() - 0.5, R() - 0.5, R() - 0.5).normalize()), v = new THREE.Vector3();
  for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).normalize(); let k = 0.74; for (const b of B) { const d = v.distanceTo(b); if (d < 0.55) k = Math.max(k, 0.74 + 0.36 * Math.sqrt(1 - (d / 0.55) ** 2)); } P.setXYZ(i, v.x * k, v.y * k, v.z * k); } lump.computeVertexNormals();
  const mesh = new THREE.InstancedMesh(lump, new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.95 }), n); mesh.frustumCulled = false; mesh.castShadow = false; mesh.receiveShadow = true;
  const c = new THREE.Color(), A = Array.from({ length: n }, (_, i) => { const h = Math.pow(R(), 1.5), z = z0 + (z1 - z0) * R(); mesh.setColorAt(i, c.set(R() < 0.12 ? "#cfeef3" : R() < 0.5 ? "#eaf6f9" : "#ffffff"));
    return { z, vy: Math.sqrt(2 * g * up * (0.12 + 0.88 * h)), vx: (R() - 0.5) * 2 * spread * (1.25 - h), vz: (R() - 0.5) * 0.9, r: size * (0.25 + 0.75 * Math.pow(R(), 1.6)) * (1.15 - 0.6 * h), x: (R() - 0.5) * 10, t0: at + Math.abs(z - zc) / (p.speed ?? 60) + R() * 5, yaw: R() * 6.3 }; });
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), [x, y] = (p.pos ?? [0, 0]) as number[];
  const update = (f: number) => { A.forEach((a, i) => { const t = f - a.t0, y1 = a.vy * t - 0.5 * g * t * t, life = p.drop ? (a.vy + Math.sqrt(a.vy * a.vy + 2 * g * p.drop)) / g : (2 * a.vy) / g, k = t <= 0 || t > life ? 0 : Math.min(1, t / 4) * Math.min(1, (life - t) / 7);
    m.compose(v.set(x + a.x + a.vx * t, y + y1, a.z + a.vz * t), q.setFromAxisAngle(UP, a.yaw + t * 0.03), s.setScalar(Math.max(0.001, a.r * k * (1 + Math.max(0, t) * 0.012)))); mesh.setMatrixAt(i, m); }); mesh.instanceMatrix.needsUpdate = true; };
  update(0); return { object: mesh, update };
});

// two bumps of water in a tub run at each other, meet, and the water lies flat: pos, w (along x), d, meet [frames], amp
vfx.add("tubwater", (p) => {
  const w = p.w ?? 5, d = p.d ?? 2.6, nx = 120, nz = 12, geo = new THREE.PlaneGeometry(w, d, nx, nz).rotateX(-Math.PI / 2), P0 = geo.attributes.position, n = P0.count, amp = p.amp ?? 0.5, meets = (p.meet ?? [24]) as number[], lead = p.lead ?? 22;
  const mat = new THREE.MeshStandardMaterial({ color: p.color ?? "#58d4e4", roughness: 0.12, vertexColors: true }), col = new Float32Array(n * 3); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  const mesh = new THREE.Mesh(geo, mat); mesh.position.set(...(p.pos as [number, number, number])); mesh.receiveShadow = true;
  const update = (f: number) => {
    for (let i = 0; i < n; i++) {
      const x = P0.getX(i), z = P0.getZ(i); let y = 0.018 * Math.sin(x * 4 + f * 0.12) * Math.cos(z * 3 - f * 0.09) * (f > meets[meets.length - 1] ? 0.15 : 1);
      for (const m of meets) { const u = (m - f) / lead; if (u > 1 || u < -0.18) continue; const a = amp * smooth(1 - u, 0, 0.25) * (u < 0 ? 1 + u / 0.18 : 1); for (const sd of [-1, 1]) { const c = sd * Math.max(0, u) * w * 0.46; y += a * Math.exp(-(((x - c) / (w * 0.055)) ** 2)) * (u < 0 ? 0.5 : 1); } }
      P0.setY(i, y); const k = Math.min(1, Math.max(0, y / amp)); col.set([1 + k * 0.6, 1 + k * 0.35, 1 + k * 0.3], i * 3);
    }
    P0.needsUpdate = true; geo.attributes.color.needsUpdate = true; geo.computeVertexNormals();
  };
  update(0); return { object: mesh, update };
});

export type Inst = { b: "box" | "roof" | "ball" | "cone" | "trunk"; x: number; y: number; z: number; s: [number, number, number]; c: string; yaw?: number; k?: number; glow?: boolean };
export const build = (list: Inst[]) => {
  const g = new THREE.Group(), geos = { box: new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), roof: new THREE.CylinderGeometry(0.0001, 0.7072, 1, 4, 1).rotateY(Math.PI / 4).translate(0, 0.5, 0), ball: new THREE.IcosahedronGeometry(1, 2), cone: new THREE.ConeGeometry(1, 1, 9, 2).translate(0, 0.5, 0), trunk: new THREE.CylinderGeometry(0.35, 0.5, 1, 8).translate(0, 0.5, 0) };
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
  for (const name of Object.keys(geos) as Inst["b"][]) for (const glow of [false, true]) {
    const L = list.filter((i) => i.b === name && !!i.glow === glow); if (!L.length) continue;
    const mat = glow ? new THREE.MeshStandardMaterial({ roughness: 0.4, emissive: new THREE.Color("#ffc868"), emissiveIntensity: 0.55 }) : new THREE.MeshStandardMaterial({ roughness: 0.82 });
    const im = new THREE.InstancedMesh(geos[name], mat, L.length);
    L.forEach((i, n) => { im.setMatrixAt(n, m.compose(v.set(i.x, i.y, i.z), q.setFromEuler(e.set(0, i.yaw ?? 0, 0)), s.set(...i.s))); im.setColorAt(n, new THREE.Color(i.c).multiplyScalar(i.k ?? 1)); });
    im.castShadow = im.receiveShadow = true; im.frustumCulled = false; g.add(im);
  }
  return g;
};
const WALLS = ["#f6d08a", "#fff0d6", "#f2a48c", "#9ed8d0", "#a9c8f0", "#f7e6b0", "#e8b8d0", "#c4e0a0"], ROOFS = ["#d0503e", "#e0803a", "#3f6fa8", "#8a4a78", "#2f8a80", "#b8403c"];
/** one toy house: walls, trim, roof, windows in rows, a door and a chimney; windows on the two sides a camera can see */
export const house = (L: Inst[], r: () => number, x: number, z: number, y: number, w: number, d: number, h: number) => {
  const wall = WALLS[Math.floor(r() * WALLS.length)], roof = ROOFS[Math.floor(r() * ROOFS.length)], k = 0.92 + r() * 0.12;
  L.push({ b: "box", x, y, z, s: [w + 0.5, 0.7, d + 0.5], c: "#8a7a68" }, { b: "box", x, y, z, s: [w, h, d], c: wall, k }, { b: "box", x, y: y + h, z, s: [w + 0.9, 0.45, d + 0.9], c: "#fff6e6" }, { b: "roof", x, y: y + h + 0.45, z, s: [w + 1.3, Math.min(w, d) * (0.55 + r() * 0.25), d + 1.3], c: roof, k },
    { b: "box", x: x + w * 0.26, y: y + h + 0.6, z: z - d * 0.2, s: [0.9, Math.min(w, d) * 0.5, 0.9], c: "#a8584a" });
  const rows = Math.max(1, Math.floor((h - 1.2) / 3)), nx = Math.max(2, Math.floor(w / 2.6)), nz = Math.max(2, Math.floor(d / 2.6));
  for (let a = 0; a < rows; a++) {
    const wy = y + 1.7 + a * ((h - 1.4) / rows);
    for (let i = 0; i < nx; i++) { const X = x + ((i + 0.5) / nx - 0.5) * w * 0.9; if (a === 0 && i === 0) { L.push({ b: "box", x: X, y: y + 0.7, z: z + d / 2 + 0.02, s: [1.4, 2.5, 0.2], c: roof, k: 0.8 }); continue; }
      L.push({ b: "box", x: X, y: wy, z: z + d / 2 + 0.02, s: [1.45, 1.6, 0.16], c: "#fff8ea" }, { b: "box", x: X, y: wy + 0.18, z: z + d / 2 + 0.08, s: [1.05, 1.24, 0.16], c: r() < 0.45 ? "#ffd98a" : "#4a7a98", glow: false }); }
    for (let i = 0; i < nz; i++) { const Z = z + ((i + 0.5) / nz - 0.5) * d * 0.9; L.push({ b: "box", x: x + w / 2 + 0.02, y: wy, z: Z, s: [0.16, 1.6, 1.45], c: "#fff8ea" }, { b: "box", x: x + w / 2 + 0.08, y: wy + 0.18, z: Z, s: [0.16, 1.24, 1.05], c: r() < 0.45 ? "#ffd98a" : "#4a7a98" }, { b: "box", x: x - w / 2 - 0.02, y: wy, z: Z, s: [0.16, 1.6, 1.45], c: "#fff8ea" }, { b: "box", x: x - w / 2 - 0.08, y: wy + 0.18, z: Z, s: [0.16, 1.24, 1.05], c: a % 2 ? "#ffd98a" : "#4a7a98" }); }
  }
};
vfx.add("wavecity", (p, seed) => {
  const r = rng((p.seed ?? seed) * 7 + 5), L: Inst[] = [], [x0, z0, x1, z1] = (p.rect ?? [-58, -320, 2, -20]) as number[], clear = (p.clear ?? []) as number[][];
  const cell = p.cell ?? 14, street = 5;
  for (let z = z1 - cell / 2; z > z0; z -= cell) for (let x = x0 + cell / 2; x < x1; x += cell) {
    if (clear.some(([a, b, c, d]) => x > a - 4 && x < c + 4 && z > b - 4 && z < d + 4)) continue;
    const up = (1 - Math.abs((x - (x0 + x1) / 2) / ((x1 - x0) / 2))) * (p.hill ?? 5), w = cell - street + r() * 1.6, d = cell - street + r() * 1.6, tower = r() < (p.tall ?? 0.14) * smooth(z1 - z, 20, 110);
    if (up > 0.6) L.push({ b: "box", x, y: 0, z, s: [cell, up, cell], c: "#b8a894", k: 0.95 + r() * 0.08 });
    if (r() < 0.1) { L.push({ b: "trunk", x, y: up, z, s: [1.4, 3, 1.4], c: "#7a5234" }, { b: "ball", x, y: up + 5.2, z, s: [3.2, 3, 3.2], c: "#4f9a48" }, { b: "ball", x: x + 1.8, y: up + 4.2, z: z + 1, s: [2, 1.8, 2], c: "#68b354" }); continue; }
    house(L, r, x + (r() - 0.5), z + (r() - 0.5), up, w, d, tower ? 18 + r() * 16 : 5 + r() * 7);
  }
  const city = build(L); city.position.y = p.y ?? 0; return { object: city, update: () => {} };
});
vfx.add("coast", (p, seed) => {
  const r = rng((p.seed ?? seed) * 13 + 3), L: Inst[] = [], G = p.green ?? "#5fae52", W = p.width ?? 1500;
  // sand, then grass, then hills; the shore line wobbles
  const M = 1500; for (let k = 0; k < M; k++) { const z = ((k + 0.5) / M - 0.5) * W, o = Math.sin(z * 0.022) * 12 + Math.sin(z * 0.068 + 1) * 5 + Math.sin(z * 0.19) * 1.6, w = W / M + 0.5;
    L.push({ b: "box", x: 64 + o, y: -3, z, s: [120, 4.4, w], c: "#f0d69a" }, { b: "box", x: 54 + o, y: -3, z, s: [120, 3.9, w], c: "#dfc083" }, { b: "box", x: 48 + o, y: -3, z, s: [120, 3.5, w], c: "#c9ab74" }, { b: "box", x: -13 + o + Math.sin(z * 0.4) * 1.5, y: -3, z, s: [5 + 2 * Math.sin(z * 0.11), 3.35, w], c: "#e6f1f4" }, { b: "box", x: -23 + o * 0.8 + Math.sin(z * 0.23) * 3, y: -3, z, s: [2.2, 3.2, w], c: "#bfe0e8" });
    if (k % 9 === 0) { const g = Math.sin(z * 0.03 + 2) * 9; L.push({ b: "box", x: 330 + g, y: -3, z, s: [440, 6.5, w * 9], c: G }); } }
  for (let k = 0; k < 46; k++) { const h = 40 + r() * 110; L.push({ b: "ball", x: 330 + r() * 260, y: -8, z: (r() - 0.5) * W, s: [h * 1.3, h, h * 1.4], c: ["#4f9a48", "#5fae52", "#3f8644", "#7ab85a"][Math.floor(r() * 4)] }); }
  for (let k = 0; k < 130; k++) { const x = 95 + r() * 60, z = (r() - 0.5) * W * 0.8, h = 9 + r() * 7; L.push({ b: "trunk", x, y: 0, z, s: [1.6, h, 1.6], c: "#a07a4e" }); for (let j = 0; j < 6; j++) { const a = (j / 6) * Math.PI * 2 + r(); L.push({ b: "ball", x: x + Math.cos(a) * 2.6, y: h - 0.2, z: z + Math.sin(a) * 2.6, s: [3, 0.55, 1.1], yaw: -a, c: j % 2 ? "#3f9a4a" : "#5cb84e" }); } }
  for (let k = 0; k < 90; k++) house(L, r, 150 + r() * 150, (r() - 0.5) * W * 0.5, 3, 9 + r() * 4, 9 + r() * 4, 5 + r() * 9);
  const g = build(L); const update = (f: number) => { g.position.set(val(p.x, f, 600), val(p.y, f, -110), p.z ?? 0); };
  update(0); return { object: g, update };
});
