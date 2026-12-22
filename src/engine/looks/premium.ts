// Premium finish (opt-in per look: look.env, look.bevel). What the SensBlox reference has and flat rendering lacks:
//   env   = the sky lights everything from all sides and shows up in metal (image-based lighting), drawn from the look's own colours
//   bevel = every hard box edge becomes a small rounded one that catches the light
import * as THREE from "three";
import type { SkyParams } from "./sky";
import { turned } from "../vfx/turned";

export interface EnvParams {
  intensity: number;
  /** colour bounced up from below (deck, sand, sea) */
  ground: string;
  /** sun disc colour and strength in reflections */
  sun?: { color: string; gain: number };
}

/** an equirectangular HDR sky built on the CPU, so every render tab gets the same one; three filters it per roughness itself */
export function skyEnvironment(sky: SkyParams, env: EnvParams, from: [number, number, number]): THREE.DataTexture {
  const W = 256, H = 128, data = new Uint16Array(W * H * 4), half = THREE.DataUtils.toHalfFloat;
  const top = new THREE.Color(sky.top), hor = new THREE.Color(sky.horizon), haze = new THREE.Color(sky.haze), gnd = new THREE.Color(env.ground);
  const cloud = new THREE.Color(sky.cloudLight), sun = new THREE.Color(env.sun?.color ?? "#fff2d8"), dir = new THREE.Vector3(...from).normalize(), d = new THREE.Vector3(), c = new THREE.Color();
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const v = (y + 0.5) / H, u = (x + 0.5) / W, el = (v - 0.5) * Math.PI, az = (u - 0.5) * Math.PI * 2;
    d.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
    if (d.y >= 0) {
      c.copy(hor).lerp(top, THREE.MathUtils.smoothstep(d.y, 0, sky.gradientHeight)).lerp(haze, 1 - THREE.MathUtils.smoothstep(d.y, 0, 0.08));
      const puff = Math.sin(az * 3 + 1) * Math.sin(az * 5 + el * 6) * 0.5 + 0.5;                      // broad cloud patches: metal needs something to reflect
      c.lerp(cloud, sky.cloudCover * puff * THREE.MathUtils.smoothstep(d.y, 0.05, 0.3) * 0.9);
    } else c.copy(haze).lerp(gnd, THREE.MathUtils.smoothstep(-d.y, 0, 0.1)).multiplyScalar(1 - 0.62 * THREE.MathUtils.smoothstep(-d.y, 0.02, 0.16) * (1 - 0.6 * THREE.MathUtils.smoothstep(-d.y, 0.45, 0.8)));   // a dark band below the horizon: polished metal needs something dark to mirror next to the bright sky
    const s = Math.max(0, d.dot(dir)), g = (env.sun?.gain ?? 6) * (Math.pow(s, 220) + 0.06 * Math.pow(s, 12)), i = (y * W + x) * 4;
    data[i] = half(c.r + sun.r * g); data[i + 1] = half(c.g + sun.g * g); data[i + 2] = half(c.b + sun.b * g); data[i + 3] = half(1);
  }
  const t = new THREE.DataTexture(data, W, H, THREE.RGBAFormat, THREE.HalfFloatType);
  t.mapping = THREE.EquirectangularReflectionMapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = THREE.RepeatWrapping; t.needsUpdate = true;
  return t;
}

/** a turned post, cone or disc with soft rims in place of a coarse cylinder; pieces with an image on them only get more sides */
function smoothCylinder(g: THREE.CylinderGeometry, plain: boolean, turnedFn: typeof turned): THREE.BufferGeometry | null {
  const { radiusTop: a, radiusBottom: b, height: h, radialSegments: n, openEnded, thetaLength } = g.parameters, R = Math.max(a, b);
  if (n < 8 || thetaLength < 6.28) return null;                      // four to seven sides are meant to be corners (roofs, bolts)
  const sides = R < 0.12 ? 14 : R < 0.5 ? 28 : 48;
  if (openEnded || !plain) return n >= sides ? null : new THREE.CylinderGeometry(a, b, h, sides, 1, openEnded);
  return turnedFn([[0, -h / 2], [b, -h / 2], [a, h / 2], [0, h / 2]], Math.min(0.09, 0.3 * Math.min(h, R)), sides);
}

/** a box with rounded edges: same size, same six material groups, same flat texture mapping as BoxGeometry */
export function bevelBox(w: number, h: number, d: number, r: number, STEPS = 3): THREE.BufferGeometry {
  const n = STEPS * 2 + 1, g = new THREE.BoxGeometry(w, h, d, n, n, n), pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv;
  const half = [w / 2, h / 2, d / 2], size = [w, h, d], p = [0, 0, 0], q = new THREE.Vector3(), core = new THREE.Vector3();
  // u and v axes (index, sign) of each face, in BoxGeometry's order +x -x +y -y +z -z
  const axes: [number, number, number, number][] = [[2, -1, 1, 1], [2, 1, 1, 1], [0, 1, 2, -1], [0, 1, 2, 1], [0, 1, 1, 1], [0, -1, 1, 1]], per = (n + 1) * (n + 1);
  for (let i = 0; i < pos.count; i++) {
    for (let a = 0; a < 3; a++) {
      const k = Math.round(((pos.getComponent(i, a) + half[a]) / size[a]) * n);                         // grid line 0..n
      p[a] = k <= STEPS ? -half[a] + (r * k) / STEPS : half[a] - (r * (n - k)) / STEPS;
    }
    const [ua, us, va, vs] = axes[Math.floor(i / per)];
    uv.setXY(i, 0.5 + (us * p[ua]) / size[ua], 0.5 + (vs * p[va]) / size[va]);
    core.set(...(p.map((x, a) => THREE.MathUtils.clamp(x, -half[a] + r, half[a] - r)) as [number, number, number]));
    q.set(p[0], p[1], p[2]).sub(core).normalize();
    nor.setXYZ(i, q.x, q.y, q.z); pos.setXYZ(i, core.x + q.x * r, core.y + q.y * r, core.z + q.z * r);
  }
  return g;
}

/** swap every plain box in the scene for a rounded one, and let real metal be metal now that it has a sky to reflect */
// Detail follows the distance: `eyes` = where the camera is during the shot, pixels = how many pixels one stud covers one stud away. A piece
// gets only the edges and sides that can show (error under about a third of a pixel), which cuts the triangles several times over.
export function premiumMeshes(root: THREE.Object3D, eyes: THREE.Vector3[] = [], pixels = 1700) {
  const at = new THREE.Vector3(), scl = new THREE.Vector3();
  const near = (m: THREE.Mesh) => {                                    // pixels per stud where this piece comes closest to the camera
    if (!eyes.length || m.userData.part) return pixels;
    const it = m.userData.item; m.updateWorldMatrix(true, false); if (!m.geometry.boundingSphere) m.geometry.computeBoundingSphere();
    at.copy(m.geometry.boundingSphere!.center).applyMatrix4(m.matrixWorld); scl.setFromMatrixScale(m.matrixWorld);
    let R = m.geometry.boundingSphere!.radius * Math.max(scl.x, scl.y, scl.z);
    for (const q of [it?.anim?.from?.pos, it?.anim?.to?.pos]) if (q) R = Math.max(R, m.geometry.boundingSphere!.radius + Math.hypot(q[0], q[1], q[2]));   // it travels
    return pixels / Math.max(1, Math.min(...eyes.map((e) => e.distanceTo(at))) - R);
  };
  const sidesFor = (R: number, px: number, max: number) => Math.min(max, Math.max(8, Math.ceil(Math.PI * Math.sqrt((R * px) / 0.6))));
  const done = new Map<THREE.BufferGeometry, THREE.BufferGeometry>(), size = new THREE.Vector3(), mid = new THREE.Vector3();
  root.traverse((o) => {
    const m = o as THREE.Mesh;
    if (!m.isMesh || ((m as unknown as THREE.InstancedMesh).isInstancedMesh && !m.userData.part)) return;   // of the instanced things only the crowd
    for (const x of Array.isArray(m.material) ? m.material : [m.material]) {
      const s = x as THREE.MeshStandardMaterial;
      if (s.isMeshStandardMaterial && s.metalness >= 0.3) { s.metalness = Math.max(s.metalness, 0.9); s.roughness = Math.min(s.roughness, 0.34) * 0.8; }
    }
    const turn = m.geometry.userData.turned as { profile: [number, number][]; round: number; sides: number } | undefined;
    if (turn && !(m as unknown as THREE.InstancedMesh).isInstancedMesh) {
      const px = near(m), R = Math.max(...turn.profile.map((q) => q[0])), n = sidesFor(R, px, turn.sides), rd = turn.round * px < 1 ? 0 : turn.round;
      if (n < turn.sides || rd !== turn.round) { const old = m.geometry; m.geometry = turned(turn.profile, rd, n); old.dispose(); }
      return;
    }
    const one = (Array.isArray(m.material) ? null : m.material) as THREE.MeshStandardMaterial | null, any = m.geometry;
    if (any.type === "CylinderGeometry" || any.type === "IcosahedronGeometry") {
      if (!one?.isMeshStandardMaterial || one.flatShading || m.userData.part) return;
      let b = done.get(any);
      if (!b) {
        any.computeBoundingBox(); any.boundingBox!.getSize(size); any.boundingBox!.getCenter(mid);
        if (any.type === "CylinderGeometry") b = smoothCylinder(any as THREE.CylinderGeometry, !one.map, (p, r, s) => { const px = near(m); return turned(p, r! * px < 1 ? 0 : r, sidesFor(Math.max(...p.map((q) => q[0])), px, s!)); })?.translate(mid.x, mid.y, mid.z) ?? any;
        else { const d = (any as THREE.IcosahedronGeometry).parameters.detail; const n = sidesFor(Math.max(size.x, size.z) / 2, near(m), 32); b = d >= 1 && d < 3 ? new THREE.SphereGeometry(0.5, n, Math.max(6, Math.round(n * 0.62))).scale(size.x, size.y, size.z).translate(mid.x, mid.y, mid.z) : any; }
        done.set(any, b);
      }
      m.geometry = b; return;
    }
    const g = m.geometry as THREE.BoxGeometry;
    if (g.type !== "BoxGeometry" || g.parameters.widthSegments !== 1) return;
    let b = done.get(g);
    if (!b) {
      g.computeBoundingBox(); g.boundingBox!.getSize(size); g.boundingBox!.getCenter(mid);
      const r = Math.min(0.09, Math.min(size.x, size.y, size.z) * 0.3);
      const rp = r * near(m);                                        // the rounding in pixels
      b = r < 0.012 || rp < 0.8 ? g : bevelBox(size.x, size.y, size.z, r, rp < 4 ? 1 : rp < 12 ? 2 : 3).translate(mid.x, mid.y, mid.z);
      if (b !== g) for (const [k, a] of Object.entries(g.attributes)) if ((a as THREE.InstancedBufferAttribute).isInstancedBufferAttribute) b.setAttribute(k, a);   // a crowd's garments
      done.set(g, b);
    }
    m.geometry = b;
  });
}
