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
    this.headMat.needsUpdate = true;
  }

  /** apply a pose (degrees). Missing channels are 0 = rest. */
  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      const pitch = v(`${s}.shoulderPitch`), roll = v(`${s}.shoulderRoll`);
      // roll always opens the arm outward, whether it hangs down or points up
      this.shoulder[s].rotation.set(-pitch * d2r, 0, sx * roll * d2r * (Math.cos(pitch * d2r) >= 0 ? 1 : -1));
      this.hip[s].rotation.set(-v(`${s}.hipPitch`) * d2r, 0, 0);
    }
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.lean.rotation.x = v("torsoPitch") * d2r;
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

  /** attachment point at the end of an arm (for held props and hand VFX) */
  handAnchor(s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set((s === "L" ? 1 : -1) * 0.5, -2, 0);
    this.shoulder[s].add(a);
    return a;
  }
}
