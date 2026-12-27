// The blocky avatar: six rigid parts, measured on the reference (reconstruction report B, section 1).
// Units are studs. Feet at y = 0, facing +Z. "L" = the left of the character = +X.
//   legs 1x2x1 (y 0..2), torso 2x2x1 (y 2..4), arms 1x2x1 hanging from the torso top corners,
//   head = rounded cylinder r 0.6, 1.2 tall, sitting on the torso with no neck. Box edges are hard (no bevel).
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { buildHair } from "./hair";
import { armSide, headTexture, legSide, torsoFront, torsoSide } from "./outfits";

const HEAD_PROFILE: [number, number][] = [[0, 0], [0.36, 0], [0.52, 0.06], [0.59, 0.18], [0.6, 0.3], [0.6, 0.92], [0.57, 1.06], [0.48, 1.16], [0.32, 1.2], [0, 1.2]];
let HEAD: THREE.BufferGeometry | null = null;
export const headGeometry = () => {
  if (HEAD) return HEAD;
  // phiStart = -PI puts u = 0.5 at the front (+Z); v is remapped to be linear in height
  HEAD = new THREE.LatheGeometry(HEAD_PROFILE.map(([r, y]) => new THREE.Vector2(r, y)), 40, -Math.PI, Math.PI * 2);
  const pos = HEAD.getAttribute("position"), uv = HEAD.getAttribute("uv");
  for (let i = 0; i < uv.count; i++) uv.setY(i, pos.getY(i) / 1.2);
  HEAD.computeVertexNormals();
  return HEAD;
};
const LIMB = new THREE.BoxGeometry(1, 2, 1);
const LEG = new THREE.BoxGeometry(0.975, 2, 1); // the two legs touch; a hairline gap reads as the seam
const TORSO = new THREE.BoxGeometry(2, 2, 1);
const BAGGY = new THREE.BoxGeometry(0.99, 1.62, 1.18), CUFF = new THREE.BoxGeometry(0.86, 0.22, 0.92);
const SHOE = new THREE.BoxGeometry(0.98, 0.3, 1.34), SOLE = new THREE.BoxGeometry(1.02, 0.1, 1.38), LACE = new THREE.BoxGeometry(0.5, 0.06, 0.4);
const ROUGH = 0.85; // avatars are matte: no visible specular in the reference
const shadow2 = (m: THREE.Mesh) => { m.castShadow = true; m.receiveShadow = true; return m; };
const mat = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial({ roughness: ROUGH, metalness: 0, ...o });
const d2r = Math.PI / 180;

export class Avatar {
  readonly root = new THREE.Group(); // place and yaw this
  private lean = new THREE.Group(); // torsoPitch + rootY
  private head = new THREE.Group();
  private shoulder: Record<"L" | "R", THREE.Group> = { L: new THREE.Group(), R: new THREE.Group() };
  private hip: Record<"L" | "R", THREE.Group> = { L: new THREE.Group(), R: new THREE.Group() };
  private headMat: THREE.MeshStandardMaterial;
  private expression = "";
  private robe?: THREE.Mesh; private robeRest?: Float32Array;

  constructor(readonly def: CharacterDef, expression = "neutralTalk") {
    const { skin, outfit } = def;
    this.root.add(this.lean);
    const shadow = (m: THREE.Mesh) => { m.castShadow = true; m.receiveShadow = true; return m; };

    // torso material order: +x, -x, +y, -y, +z (front), -z
    const side = mat({ map: torsoSide(outfit.torso) }), top = mat({ color: outfit.torso.color });
    const torso = shadow(new THREE.Mesh(TORSO, [side, side, top, top, mat({ map: torsoFront(outfit.torso) }), side]));
    torso.position.y = 3;
    this.lean.add(torso);
    if (outfit.bag) {
      // cross-body strap (front and back) from the left shoulder (+x) to the right hip (-x), and a satchel on the front of the right hip
      const strapM = mat({ color: outfit.bag.strap ?? "#5a3a22" }), bagM = mat({ color: outfit.bag.color });
      const ang = Math.atan2(2, 2.1);
      for (const z of [0.53, -0.53]) {
        const st = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.22, 2.9, 0.05), strapM));
        st.position.set(0, 3, z); st.rotation.z = -ang; this.lean.add(st);
      }
      const bag = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.85, 0.7, 0.3), bagM));
      bag.position.set(-0.55, 2.15, 0.68); this.lean.add(bag);
      const flap = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.89, 0.3, 0.34), strapM));
      flap.position.set(-0.55, 2.36, 0.69); this.lean.add(flap);
    }

    if (outfit.torso.kind === "hoodie") {
      // the hood lying on the back of the neck with its rim along both shoulders, and a ribbed hem band over the hips
      const hc = mat({ color: outfit.torso.color }), shade = new THREE.Color(outfit.torso.color).multiplyScalar(0.78);
      // hood down: a soft bunch below the back of the head (head spans y 3.96-5.16), so the hair still reads from behind
      const hood = shadow(new THREE.Mesh(new THREE.BoxGeometry(1.36, 0.46, 0.42), hc));
      hood.position.set(0, 3.98, -0.68); this.lean.add(hood);
      for (const sx of [-1, 1]) {
        const rim = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.24, 0.92), hc));
        rim.position.set(sx * 0.72, 4.08, -0.14); this.lean.add(rim);
      }
      const hemBand = shadow(new THREE.Mesh(new THREE.BoxGeometry(2.08, 0.28, 1.08), mat({ color: "#" + shade.getHexString() })));
      hemBand.position.set(0, 2.1, 0); this.lean.add(hemBand);
    }
    if (outfit.habit) {
      // a monk's habit: a cowl round the neck with the hood down the back, a rope belt with a knotted end, a wide robe to the ankles
      const hm = mat({ color: outfit.habit.color, side: THREE.DoubleSide }), cord = mat({ color: outfit.habit.cord ?? "#e6d8b4" });
      const cowl = shadow(new THREE.Mesh(new THREE.CylinderGeometry(0.66, 1.02, 0.42, 32, 1).scale(1, 1, 0.74), hm)); cowl.position.set(0, 3.98, 0); this.lean.add(cowl);
      const hood = shadow(new THREE.Mesh(new THREE.SphereGeometry(0.56, 24, 16).scale(1, 0.95, 0.5), hm)); hood.position.set(0, 3.72, -0.66); hood.rotation.x = 0.16; this.lean.add(hood);
      for (const dy of [0, 0.13]) { const b = shadow(new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.11, 1.1), cord)); b.position.set(0, 2.2 + dy, 0); this.lean.add(b); }
      const end = shadow(new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 1.15, 10), cord)); end.position.set(0.5, 1.68, 0.72); this.lean.add(end);
      for (const y of [1.95, 1.6, 1.15]) { const k = shadow(new THREE.Mesh(new THREE.SphereGeometry(0.095, 12, 8), cord)); k.position.set(0.5, y, 0.72); this.lean.add(k); }
      // the robe: a flared box from the belt to the ankles; its hem follows each leg (setPose)
      const g = new THREE.BoxGeometry(2.06, 1.72, 1.08, 10, 8, 6).translate(0, -0.86, 0), P = g.attributes.position;
      for (let i = 0; i < P.count; i++) { const v = -P.getY(i) / 1.72, x = P.getX(i), z = P.getZ(i), rip = 1 + 0.05 * v * Math.sin(x * 9) * Math.sign(z || 1); P.setXYZ(i, x * (1 + 0.13 * v), P.getY(i), z * (1 + 0.2 * v) * rip); }
      g.computeVertexNormals();
      this.robe = shadow(new THREE.Mesh(g, hm)); this.robe.position.set(0, 2.14, 0); this.robeRest = Float32Array.from(P.array); this.lean.add(this.robe);
    }
    if (outfit.scarf) {
      const sc = mat({ color: outfit.scarf.color }), st = mat({ color: outfit.scarf.stripe ?? "#f4e8d8" });
      for (const [r, y, t] of [[0.92, 3.84, 0.2], [0.8, 4.04, 0.15]] as const) { const ring = shadow(new THREE.Mesh(new THREE.TorusGeometry(r, t, 12, 36).rotateX(Math.PI / 2).scale(1, 1.15, 0.86), sc)); ring.position.y = y; this.lean.add(ring); }
      const tail = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.52, 1.5, 0.2), sc)); tail.position.set(0.42, 3.2, 0.68); tail.rotation.z = 0.06; this.lean.add(tail);
      for (const y of [2.62, 2.9]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.54, 0.13, 0.22), st); b.position.set(0.44, y, 0.685); b.rotation.z = 0.06; this.lean.add(b); }
    }
    if (outfit.sash) {
      // belt: a band just wider than the torso at the waist, with a knot on the front-left
      const sm = mat({ color: outfit.sash.color });
      const band = shadow(new THREE.Mesh(new THREE.BoxGeometry(2.06, 0.34, 1.06), sm));
      band.position.set(0, 2.3, 0); this.lean.add(band);
      const knot = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.3, 0.14), sm));
      knot.position.set(0.55, 2.3, 0.58); this.lean.add(knot);
    }
    if (outfit.apron) {
      // apron: a flat panel from the chest to mid-thigh, with a neck strap
      const am = mat({ color: outfit.apron.color });
      const panel = shadow(new THREE.Mesh(new THREE.BoxGeometry(1.7, 2.5, 0.06), am));
      panel.position.set(0, 2.45, 0.54); this.lean.add(panel);
      const pocket = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.5, 0.07), mat({ color: outfit.apron.strap ?? "#3a2a1e" })));
      pocket.position.set(0, 1.85, 0.57); this.lean.add(pocket);
      const tie = shadow(new THREE.Mesh(new THREE.BoxGeometry(2.04, 0.16, 1.04), mat({ color: outfit.apron.strap ?? "#3a2a1e" })));
      tie.position.set(0, 2.55, 0); this.lean.add(tie);
    }

    const armM = mat({ map: armSide(outfit, skin) }), armTop = mat({ color: outfit.sleeves?.color ?? outfit.torso.color }), hand = mat({ color: skin });
    const legM = mat({ map: legSide(outfit, skin) }), legTop = mat({ color: outfit.legs.color }), sole = mat({ color: outfit.legs.shoes ?? "#0c0a0e" });
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      // shoulder pivot at the top corner of the torso; the arm box hangs outside it
      this.shoulder[s].position.set(sx * 1, 4, 0);
      this.shoulder[s].rotation.order = "ZXY";
      const arm = shadow(new THREE.Mesh(LIMB, [armM, armM, armTop, hand, armM, armM]));
      arm.position.set(sx * 0.5, -1, 0);
      this.shoulder[s].add(arm);
      this.lean.add(this.shoulder[s]);
      this.hip[s].position.set(sx * 0.5, 2, 0);
      if (outfit.legs.baggy) {
        // loose joggers (deeper than a plain leg, folds painted on), a tight knit cuff at the ankle, a chunky sneaker with a pale sole
        const pants = shadow(new THREE.Mesh(BAGGY, [legM, legM, legTop, legTop, legM, legM]));
        pants.position.y = -0.81;
        const cuff = shadow(new THREE.Mesh(CUFF, mat({ color: outfit.legs.cuff ?? outfit.legs.color })));
        cuff.position.y = -1.71;
        const shoe = shadow(new THREE.Mesh(SHOE, mat({ color: outfit.legs.shoes ?? "#f2f2f2" })));
        shoe.position.set(0, -1.83, 0.1);
        const sl = shadow(new THREE.Mesh(SOLE, mat({ color: outfit.legs.sole ?? "#c8c8cc" })));
        sl.position.set(0, -1.95, 0.1);
        const lace = shadow(new THREE.Mesh(LACE, mat({ color: outfit.legs.sole ?? "#c8c8cc" })));
        lace.position.set(0, -1.66, 0.55);
        this.hip[s].add(pants, cuff, shoe, sl, lace);
      } else {
        const leg = shadow(new THREE.Mesh(LEG, [legM, legM, legTop, sole, legM, legM]));
        leg.position.y = -1;
        this.hip[s].add(leg);
      }
      this.lean.add(this.hip[s]);
    }

    this.head.position.set(0, 3.96, 0);
    this.headMat = mat({ roughness: 0.7 });
    this.head.add(shadow(new THREE.Mesh(headGeometry(), this.headMat)));
    this.head.add(buildHair(def.hair.style, def.hair.color));
    if (outfit.headband) {
      // hachimaki: an open ring round the forehead and a knot with two short tails at the back
      const hm = mat({ color: outfit.headband.color, side: THREE.DoubleSide });
      const ring = shadow(new THREE.Mesh(new THREE.CylinderGeometry(0.635, 0.63, 0.2, 40, 1, true), hm));
      ring.position.y = 0.97; this.head.add(ring);
      const knot = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.22, 0.16), hm));
      knot.position.set(0, 0.97, -0.66); this.head.add(knot);
      for (const sx of [-1, 1]) {
        const tail = shadow(new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.42, 0.05), hm));
        tail.position.set(sx * 0.12, 0.78, -0.72); tail.rotation.z = sx * 0.35; this.head.add(tail);
      }
    }
    this.lean.add(this.head);
    this.setExpression(expression);
  }

  /** hide everything but the head (used by the expression sheet) */
  showOnlyHead() {
    for (const c of this.lean.children) c.visible = c === this.head;
  }

  /** swap the whole face decal (instant, as in the reference) */
  setExpression(name: string, opts?: FaceOpts) {
    const key = faceKey(name, opts);
    if (key === this.expression) return;
    this.expression = key;
    this.headMat.map = headTexture(this.def.skin, name, opts);
    if (this.headMat.emissiveMap) this.headMat.emissiveMap = this.headMat.map;
    this.headMat.needsUpdate = true;
  }

  /** colour the face (a held breath): t = 0..1 toward the colour, the cheeks swell a little with it */
  setTint(color: string, t: number) { this.headMat.color.set("#ffffff").lerp(new THREE.Color(color).multiplyScalar(1.9), t); if (this.headMat.map && this.headMat.emissiveMap !== this.headMat.map) { this.headMat.emissiveMap = this.headMat.map; this.headMat.needsUpdate = true; } this.headMat.emissive.set(color).multiplyScalar(0.55 * t); this.head.scale.set(1 + 0.07 * t, 1, 1 + 0.05 * t); }

  /** apply a pose (degrees). Missing channels are 0 = rest. */
  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      const pitch = v(`${s}.shoulderPitch`), roll = v(`${s}.shoulderRoll`);
      // roll always opens the arm outward, whether it hangs down or points up
      this.shoulder[s].rotation.set(-pitch * d2r, 0, sx * roll * d2r * (Math.cos(pitch * d2r) >= 0 ? 1 : -1));
      const swing = v(`${s}.shoulderSwing`);                          // a raised arm carried across, toward the middle of the body (a finger on the lips)
      if (swing) this.shoulder[s].quaternion.premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -sx * swing * d2r));
      this.hip[s].rotation.set(-v(`${s}.hipPitch`) * d2r, 0, 0); this.hip[s].position.y = 2 + v(`${s}.hipLift`);   // hipLift: a stepping foot is lifted clear of the ground (stiff legs have no knee)
    }
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    if (this.robe && this.robeRest) {                                 // each side of the robe swings with its leg (a little less), the middle in between
      const P = this.robe.geometry.attributes.position, R = this.robeRest, L = v("L.hipPitch") * d2r * 0.96, Q = v("R.hipPitch") * d2r * 0.96;
      for (let i = 0; i < P.count; i++) {
        const x = R[i * 3], y = R[i * 3 + 1], z = R[i * 3 + 2], u = Math.min(1, Math.max(0, x / 1.6 + 0.5)), a = (Q + (L - Q) * u) * Math.min(1, -y / 0.35), c = Math.cos(a), s = Math.sin(a);
        P.setXYZ(i, x, y * c + z * s, z * c - y * s);
      }
      P.needsUpdate = true; this.robe.geometry.computeVertexNormals();
    }
    this.lean.rotation.x = v("torsoPitch") * d2r;
    this.lean.rotation.y = v("bank") * d2r;                            // roll about the spine: a banking flyer
    this.lean.rotation.z = v("torsoRoll") * d2r;                       // + = over to the own right
    this.lean.position.y = v("rootY");
    this.lean.position.z = v("rootZ");
  }

  /** the body's parts and the meshes in each, for the collision checker (scripts/collide.ts); held props are left out */
  parts(): { part: string; group: THREE.Object3D; meshes: THREE.Mesh[] }[] {
    const own = (g: THREE.Object3D) => g.children.filter((c): c is THREE.Mesh => (c as THREE.Mesh).isMesh);
    const all = (g: THREE.Object3D) => { const out: THREE.Mesh[] = []; g.traverse((c) => { if ((c as THREE.Mesh).isMesh) out.push(c as THREE.Mesh); }); return out; };
    return [{ part: "torso", group: this.lean, meshes: own(this.lean) }, { part: "head", group: this.head, meshes: all(this.head) },
      { part: "arm", group: this.shoulder.L, meshes: own(this.shoulder.L) }, { part: "arm", group: this.shoulder.R, meshes: own(this.shoulder.R) },
      { part: "leg", group: this.hip.L, meshes: own(this.hip.L) }, { part: "leg", group: this.hip.R, meshes: own(this.hip.R) }];
  }

  /** flying gear: a feathered wing strapped along each arm, a small one on each foot, and (tail) a plane's tail behind the feet.
   *  Everything hangs on the limbs, so any clip that moves the arms beats the wings. Returns groups to show or hide */
  wear(o: { span: number; color?: string; color2?: string; arm?: string; feet?: boolean; tail?: string }, make: (it: Record<string, any>) => { geo: THREE.BufferGeometry; mat: THREE.Material; extra?: THREE.Object3D[] }) {
    const out: THREE.Group[] = [];
    const hang = (parent: THREE.Object3D, side: number, span: number, p: [number, number, number], rz: number, seed: number) => {
      const b = make({ size: [span], side: -side, color: o.color ?? "#f4ead6", color2: o.color2 ?? "#c8b08a", arm: o.arm ?? "#8a5a34", seed }), g = new THREE.Group();
      g.add(new THREE.Mesh(b.geo, b.mat), ...(b.extra ?? [])); g.position.set(...p); g.rotation.set(0, Math.PI, rz, "ZYX"); parent.add(g); out.push(g);
    };
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      hang(this.shoulder[s], sx, o.span, [sx * 0.5, 0.1, -0.62], -sx * 1.75, sx + 2);            // along the arm, behind it; the feathers trail toward the feet
      if (o.feet !== false) hang(this.hip[s], sx, o.span * 0.3, [sx * 0.4, -1.5, -0.55], -sx * 0.5, sx + 5);
    }
    if (o.tail) {
      const g = new THREE.Group(), cloth = mat({ color: o.tail, side: THREE.DoubleSide }), wood = mat({ color: "#8a5a34" }), pale = mat({ color: "#f4f0e8" });
      const put = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number, rx = 0, rz = 0) => { const q = shadow2(new THREE.Mesh(geo, m)); q.position.set(x, y, z); q.rotation.set(rx, 0, rz); g.add(q); };
      const fin = (w: number, h: number, sweep: number) => { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(w, -sweep); sh.lineTo(w, -sweep - h * 0.55); sh.lineTo(0, -h); return new THREE.ExtrudeGeometry(sh, { depth: 0.12, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.04, bevelSegments: 3 }); };
      put(new THREE.CylinderGeometry(0.1, 0.1, 3.3, 14), wood, 0, 1.05, -0.86);                   // the boom from his belt past his feet
      for (const sx of [1, -1]) { const f = fin(1.75, 1.35, 0.5); if (sx < 0) f.rotateY(Math.PI); put(f, cloth, 0, 0.75, sx > 0 ? -0.95 : -0.83); put(new THREE.BoxGeometry(1.7, 0.14, 0.16), pale, sx * 0.86, -0.42, -0.89, 0, -sx * 0.06); }
      const up = fin(1.7, 1.45, 0.55).rotateY(Math.PI / 2); put(up, cloth, -0.06, 0.85, -0.9);      // the upright fin points back, away from his legs
      this.lean.add(g); out.push(g);
    }
    return out;
  }

  /** attachment point at the end of an arm (for held props and hand VFX) */
  handAnchor(s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set((s === "L" ? 1 : -1) * 0.5, -2, 0);
    this.shoulder[s].add(a);
    return a;
  }
}
