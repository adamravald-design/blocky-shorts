// The reel program: renders a list of shots (shots.json) back to back. Each shot gets its own stage (scene, camera,
// post chain), built the first time one of its frames is requested. Everything is a pure function of the frame.
import * as THREE from "three";
import { KIT } from "../vfx/kit";
import cast from "../../../data/cast.json";
import { premiumMeshes } from "../looks/premium";
import { finish } from "../looks/finish";
import { castFile } from "../../schema/cast";
import { shotsFile, type ShotSpec } from "../../schema/shots";
import { evalClip, clips, type Pose, GAIT_STRIDE } from "../anim/clips";
import { Avatar } from "../avatar/build";
import { EXPRESSIONS } from "../avatar/faces";
import { cameraSpeed, evalCamera } from "../camera/eval";
import { evalStep } from "../core/ease";
import { programs, type Engine, type Stage } from "../Engine";
import { applyLook, contactShadow, looks } from "../looks";
import { sets } from "../sets";
import { buildCrowd } from "../avatar/crowd";
import { vfx } from "../vfx";
import "../vfx/action";   // slice, slash, debris, leaves, groundfog, wetfloor
import "../vfx/fireworks";
import { heaveAt, keyed, type Heave } from "../vfx/giant";   // the sleeping giant and the breathing ground
import "../vfx/stalker";     // the thing that hunts giants, the sky full of eyes, stars and moon
import "../vfx/walker";      // the night giant: a standing foot and leg of stone and snow
import "../vfx/truck";       // a truck that really folds round what it hits
import "../vfx/float";       // weightless things, ropes, clock hands
import "../vfx/wavesea";     // the city on a giant wave, its houses, the coast
import "../vfx/skycity";     // the flying city: bent plank, houses, propellers, sea of clouds
import "../vfx/knocker";     // the Knocker: pale face in black fur, too many teeth, long fingers
import "../vfx/landscape";   // the world below the sky-dive
import { hash01 } from "../core/rng";
import type { Mouth } from "../avatar/faces";

const STRIDE: Record<string, number> = { walk: 4.6, runLeaning: 6.5, hobble: 3.4, tiptoe: 2.6, ...GAIT_STRIDE }, CLIMB = 2.4; // studs covered by one loop of the clip
const TALK: Mouth[] = ["bigD", "smallD", "o", "smallD"];                 // mouth shapes cycled while a word is spoken, 3 frames each

const SAMPLES = 8; // the reference smears into about 8 discrete ghost copies
const BLUR_DEG = 0.45, BLUR_MOVE = 0.35; // per-frame camera turn (deg) / travel (studs) above which a frame is blurred

export type Built = { stage: Stage; spec: ShotSpec; start: number; update: (local: number) => void; seed: number };

export const buildShot = (e: Pick<Engine, "makeCamera">, spec: ShotSpec, start: number, index: number, CAST: ReturnType<typeof castFile.parse>): Built => {
  const scene = new THREE.Scene();
  const camera = e.makeCamera(spec.camera.fov ?? 47);
  const look = { ...looks.get(spec.look), ...(spec.lookOverrides as object | undefined) } as ReturnType<typeof looks.get>;
  finish.premium = !!look.bevel;
  const focus = spec.actors[0] ? new THREE.Vector3(spec.actors[0].pos[0], 2, spec.actors[0].pos[1]) : new THREE.Vector3(0, 2, 0);
  applyLook(scene, look, spec.shadow ? new THREE.Vector3(...spec.shadow.focus) : focus, spec.shadow?.extent ?? 14);
  const before = scene.children.length;
  const setFx = sets.get(spec.set)(scene, spec.setParams ?? {}, index * 7919 + 13) ?? [];
  for (const o of scene.children.slice(before)) o.userData.collide ??= { kind: "set" };   // the collision checker (scripts/collide.ts) reads these tags
  const actors = spec.actors.map((a) => {
    const def = CAST[a.character];
    if (!def) throw new Error(`shot ${spec.id}: unknown character "${a.character}". Known: ${Object.keys(CAST).join(", ")}`);
    for (const c of a.clips ?? []) clips.get(c.clip); // fail early on unknown clips
    for (const f of a.faces ?? []) if (!EXPRESSIONS[f.v]) throw new Error(`shot ${spec.id}: unknown expression "${f.v}"`);
    const av = new Avatar(def, a.faces?.[0]?.v ?? "neutralTalk");
    av.root.position.set(a.pos[0], a.y ?? 0, a.pos[1]);
    av.root.rotation.y = THREE.MathUtils.degToRad(a.yaw ?? 0);
    if (a.scale) av.root.scale.setScalar(a.scale);
    if (a.lean) { av.root.rotation.order = "YXZ"; av.root.rotation.x = THREE.MathUtils.degToRad(a.lean); }
    av.root.userData.collide = { kind: "actor", name: `${a.character}#${spec.actors.indexOf(a)}` };
    av.root.userData.avatar = av;
    scene.add(av.root);
    if (a.prop === "spear") {
      // a pole standing on the ground beside the hand, with a small square flag (the arm stays down in the reference)
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const wood = new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 });
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 9, 8), wood);
      pole.position.y = 2.5;
      const tip = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.9, 6), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }));
      tip.position.y = 7.45;
      const flag = new THREE.Mesh(new THREE.BoxGeometry(0.45, 1.2, 0.05), new THREE.MeshStandardMaterial({ color: a.propColor ?? "#c8201c", roughness: 0.8 }));
      flag.position.set(-0.38, 5.4, 0); // small narrow flag below the tip, as on f01779
      g.add(pole, tip, flag);
      g.position.set(-0.05, 0, 0.66); // measured on f01779: the pole stands 1.55 studs from the body centre, in front of the arm
      g.traverse((o) => { o.castShadow = true; });
      hand.add(g);
    }
    if (a.prop === "katana" || a.prop === "hammer") {
      // held in the right fist, sticking out forward (+Z of the hand) at a right angle to the arm, so arm swings sweep it
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const dark = new THREE.MeshStandardMaterial({ color: "#1c1a1e", roughness: 0.6 });
      const box = (w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
        const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); g.add(b); return b;
      };
      if (a.prop === "katana") {
        box(0.2, 0.2, 1.1, dark, 0, -0.12, 0.2);                                                        // wrapped handle
        const guard = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.08, 16), new THREE.MeshStandardMaterial({ color: a.propColor ?? "#b8902a", roughness: 0.35, metalness: 0.8 }));
        guard.rotation.x = Math.PI / 2; guard.position.set(0, -0.12, 0.8); g.add(guard);
        const steel = new THREE.MeshStandardMaterial({ color: "#e4eaf0", roughness: 0.18, metalness: 0.9, emissive: new THREE.Color("#9fb4c8"), emissiveIntensity: 0.25 });
        const blade = box(0.06, 0.24, 4.0, steel, 0, -0.08, 2.85); blade.rotation.x = -0.05;             // slight curve upward
        box(0.05, 0.12, 0.5, steel, 0, 0.02, 4.95).rotation.x = -0.35;                                    // tip
      } else {
        const wood = new THREE.MeshStandardMaterial({ color: "#7a5434", roughness: 0.8 });
        box(0.18, 0.18, 2.4, wood, 0, -0.1, 0.8);
        box(0.62, 1.15, 0.62, new THREE.MeshStandardMaterial({ color: a.propColor ?? "#3a3a40", roughness: 0.4, metalness: 0.7 }), 0, -0.1, 2.1);
      }
      // grip tilt: the blade/handle leans down along the arm (60 degrees for a katana) so a forward arm swing sweeps it out level,
      // like a real two-handed grip; propAngle (degrees) overrides it per actor
      g.rotation.x = THREE.MathUtils.degToRad(a.propAngle ?? (a.prop === "katana" ? 58 : 34));
      g.traverse((o) => { o.castShadow = true; });
      hand.add(g);
    }
    if (a.prop === "bread" || a.prop === "mug" || a.prop === "torch") {
      const hand = av.handAnchor("R"), g = new THREE.Group(), m = (color: string, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.75, ...o });
      const put = (geo: THREE.BufferGeometry, x: THREE.Material, px: number, py: number, pz: number) => { const b = new THREE.Mesh(geo, x); b.position.set(px, py, pz); g.add(b); return b; };
      if (a.prop === "bread") { put(new THREE.SphereGeometry(0.42, 20, 12).scale(0.9, 0.62, 1.45), m(a.propColor ?? "#c88a48"), 0, -0.12, 0.35); for (const z of [0.02, 0.36, 0.7]) put(new THREE.BoxGeometry(0.42, 0.05, 0.1), m("#f0cf98"), 0, 0.12 - Math.abs(z - 0.36) * 0.12, z).rotation.y = 0.5; }
      else if (a.prop === "mug") { put(new THREE.CylinderGeometry(0.34, 0.3, 0.72, 24), m(a.propColor ?? "#a8653a"), 0, 0.0, 0.62); put(new THREE.CylinderGeometry(0.29, 0.29, 0.05, 24), m("#f4ead0"), 0, 0.36, 0.62); put(new THREE.TorusGeometry(0.2, 0.06, 8, 18), m(a.propColor ?? "#a8653a"), 0.4, 0.02, 0.62); g.rotation.x = -0.5; }
      else { put(new THREE.CylinderGeometry(0.13, 0.09, 2.6, 12), m("#6a4428"), 0, 0.9, 0.1); put(new THREE.SphereGeometry(0.3, 16, 12).scale(1, 1.7, 1), m(a.propColor ?? "#ffb040", { emissive: new THREE.Color(a.propColor ?? "#ff9a30"), emissiveIntensity: 1.1 }), 0, 2.5, 0.1).name = "torchHead"; g.rotation.x = 1.1; }
      g.traverse((o) => { o.castShadow = true; }); g.name = "held";
      hand.add(g);
    }
    if (a.prop === "pan") {   // a cast-iron frying pan held by its handle, sticking out forward; "propUntil" lets it fly
      const hand = av.handAnchor("R"), g = new THREE.Group(), iron = new THREE.MeshStandardMaterial({ color: "#2c2c32", roughness: 0.4, metalness: 0.6 }), put = (geo: THREE.BufferGeometry, m: THREE.Material, z: number, y = 0) => { const b = new THREE.Mesh(geo, m); b.position.set(0, y, z); b.castShadow = true; g.add(b); };
      put(new THREE.BoxGeometry(0.26, 0.16, 1.25), new THREE.MeshStandardMaterial({ color: "#7a4c2a", roughness: 0.8 }), 0.35, -0.1); put(new THREE.CylinderGeometry(1.0, 0.84, 0.26, 40), iron, 1.85, -0.1); put(new THREE.CylinderGeometry(0.84, 0.84, 0.03, 40), new THREE.MeshStandardMaterial({ color: "#4a4a52", roughness: 0.35, metalness: 0.6 }), 1.85, 0.04);
      g.rotation.x = THREE.MathUtils.degToRad(a.propAngle ?? 10); g.name = "held"; hand.add(g);
    }
    if (a.prop === "crutches") for (const s of ["L", "R"] as const) {
      const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: a.propColor ?? "#a8713f", roughness: 0.75 });
      const put = (geo: THREE.BufferGeometry, y: number) => { const b = new THREE.Mesh(geo, m); b.position.y = y; b.castShadow = true; g.add(b); };
      put(new THREE.CylinderGeometry(0.1, 0.085, 3.7, 14), 0.0); put(new THREE.CylinderGeometry(0.13, 0.13, 0.9, 14).rotateX(Math.PI / 2), 1.85); put(new THREE.CylinderGeometry(0.1, 0.1, 0.7, 12).rotateX(Math.PI / 2), 0.05);
      g.position.set(0, 0.06, 0.62); av.handAnchor(s).add(g);
    }
    const gear = a.wings ? av.wear(a.wings, KIT.wing as never) : [];
    // climbing: height above the floor and the height covered so far
    const rise = (f: number): [number, number] => {
      const k = a.rise; if (!k?.length) return [0, 0];
      let y = k[0][1], sum = 0;
      for (let i = 1; i < k.length; i++) { const u = Math.min(1, Math.max(0, (f - k[i - 1][0]) / Math.max(1e-6, k[i][0] - k[i - 1][0]))), dy = k[i][1] - k[i - 1][1]; y = k[i - 1][1] + dy * u; sum += Math.abs(dy) * u; if (u < 1) break; }
      return [y, sum];
    };
    const blob = contactShadow(3.4, a.contactShadow ?? 0.7);
    blob.position.set(a.pos[0], (a.y ?? 0) + 0.02, a.pos[1]);
    scene.add(blob);
    // where the actor is at local frame f, and how far they have travelled by then
    const path = a.path && a.path.length > 1 ? a.path : null;
    const at = (f: number): [number, number, number, number] => {   // x, z, distance so far, heading (radians)
      if (!path) return [a.pos[0], a.pos[1], 0, THREE.MathUtils.degToRad(a.yaw ?? 0)];
      let dist = 0, x = path[0].pos[0], z = path[0].pos[1], head = THREE.MathUtils.degToRad(a.yaw ?? 0);
      for (let i = 1; i < path.length; i++) {
        const p = path[i - 1], q = path[i], dx = q.pos[0] - p.pos[0], dz = q.pos[1] - p.pos[1], len = Math.hypot(dx, dz);
        const u = q.f === p.f ? 1 : Math.min(1, Math.max(0, (f - p.f) / (q.f - p.f)));
        if (len > 0.001 && (u > 0 || i === 1)) head = Math.atan2(dx, dz);
        x = p.pos[0] + dx * u; z = p.pos[1] + dz * u; dist += len * u;
        if (u < 1) break;
      }
      return [x, z, dist, a.yaw !== undefined ? THREE.MathUtils.degToRad(a.yaw) : head];
    };
    return { av, a, at, blob, path, rise, gear };
  });
  const seed = index * 7919 + 13;
  const fx = (spec.vfx ?? []).map((v, k) => {
    const built = vfx.get(v.type)(v as Record<string, any>, seed + k * 101);
    built.object.userData.collide ??= { kind: "vfx", type: v.type, index: k };
    scene.add(built.object);
    const q = v as Record<string, any>;   // "follow": index of the actor this effect travels with, "lag": frames it trails behind
    // "on": [f0, f1] shows any effect only during those local frames (fire that catches mid-shot); its light goes with it
    return { ...built, follow: typeof q.follow === "number" ? (q.follow as number) : -1, lag: (q.lag as number) ?? 0, on: q.on as [number, number] | undefined, torch: !!q.torch, hold: q.hold as number | undefined,
      carry: q.carry ? built.object.position.clone() : undefined };   // "carry": true with "follow" keeps the place the effect was given (a torch flame, its lamp)
  });
  const crowds = (spec.crowds ?? []).map((c, k) => {
    const built = buildCrowd({ ...c, seed: c.seed ?? seed + k });
    built.object.userData.collide = { kind: "crowd", index: k };
    scene.add(built.object);
    return built;
  });
  if (look.bevel) {
    const ks = spec.camera.keys, eyes: THREE.Vector3[] = [];
    ks.forEach((k, i) => { const a = new THREE.Vector3(...k.pos), b = ks[i + 1] ? new THREE.Vector3(...ks[i + 1].pos) : a, n = Math.min(24, Math.max(1, Math.ceil(a.distanceTo(b) / 4))); for (let j = 0; j < n; j++) eyes.push(a.clone().lerp(b, j / n)); });
    premiumMeshes(scene, eyes, 960 / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  // the ground itself moves (a village on a breathing giant): everything but the lights, the set and the giant rides on it
  const heave = spec.heave as Heave | undefined, deck = new THREE.Group(); deck.userData.deck = true;
  if (heave) { deck.add(...[...actors.flatMap((a) => [a.av.root, a.blob]), ...fx.filter((_, k) => !["giant", "gianthand", "stalker", "skyeyes", "nightsky", "cloud", "landscape"].includes(spec.vfx![k].type) && !(spec.vfx![k] as Record<string, any>).still).map((v) => v.object), ...crowds.map((c) => c.object)]); scene.add(deck); }
  const dofSpec = (spec.camera as { dof?: { aperture: number; maxblur?: number; at?: [number, number, number] } }).dof;
  const stage: Stage = { scene, camera, post: dofSpec && look.post ? { ...look.post, dof: dofSpec } : look.post };
  const update = (local: number) => {
    actors.forEach(({ av, a, at, blob, path, rise, gear }, ai) => {
      if (a.wings?.show) for (const g of gear) g.visible = local >= a.wings.show[0] && local < a.wings.show[1];
      const [x, z, dist, heading] = at(local), [lift, climbed] = rise(local);
      av.root.position.set(x, (a.y ?? 0) + lift, z); av.root.rotation.y = heading; if (a.swing) { const [d, per, dec = 0, stay = 0] = a.swing; av.root.rotation.z = THREE.MathUtils.degToRad(dec ? stay + (d - stay) * Math.exp(-local / dec) : d) * Math.sin((2 * Math.PI * local) / per); } blob.position.set(x, (a.y ?? 0) + 0.02, z);
      if (a.propUntil !== undefined) { const held = av.root.getObjectByName("held"); if (held) held.visible = local < a.propUntil; }   // put down (a torch left in the fire)
      const seen = a.show; if (seen) av.root.visible = blob.visible = local >= seen[0] && local < seen[1];   // "show": there only during those frames (snatched away)
      const pose: Pose = {};
      for (const c of [...(a.clips ?? [])].sort((p, q) => p.at - q.at)) if (local >= c.at) {
        // a walker's steps follow the ground: the loop advances with the distance covered, not with time
        const t = a.rise && c.clip === "climb" ? (climbed / CLIMB) * 20 : path && STRIDE[c.clip] ? (dist / STRIDE[c.clip]) * (clips.get(c.clip).period ?? 20) : local - c.at;
        Object.assign(pose, evalClip(c.clip, t));
      }
      if (a.tint) av.setTint(a.tint.color, keyed(a.tint.keys, local));
      const k = Math.ceil(local);                                   // faces change on whole frames
      const word = (a.talk ?? []).find(([f0, f1]) => k >= f0 && k < f1);
      const mouth = word ? TALK[(Math.floor((k - word[0]) / 3) + (word[1] - word[0] > 9 ? 0 : 1)) % TALK.length] : undefined;
      if (word && k - word[0] < 3) pose.headPitch = (pose.headPitch ?? 0) + 4;   // a small nod on each word
      const period = 78 + Math.floor(hash01(ai * 17 + 3, seed) * 44), off = Math.floor(hash01(ai * 29 + 11, seed) * period);
      const blink = a.blink !== false && ((k + off) % period) < 3;
      av.setPose(pose);
      if (pose.rootZ) { blob.position.x += Math.sin(heading) * pose.rootZ; blob.position.z += Math.cos(heading) * pose.rootZ; }   // the shadow stays under a thrown or rolling body
      av.setExpression(a.faces?.length ? evalStep(a.faces, k) : "neutralTalk", mouth || blink || a.look ? { mouth, blink, look: a.look } : undefined);
    });
    evalCamera(camera, spec.camera, local, seed);
    if (dofSpec) { const t = dofSpec.at ?? camera.userData.target; stage.focus = camera.position.distanceTo(new THREE.Vector3(t[0], t[1], t[2])); }
    for (const c of crowds) c.update(local);
    for (const v of fx) {
      if (v.follow >= 0 && actors[v.follow]) {
        const who = actors[v.follow], [x, z] = who.at(local - v.lag);
        const b = v.carry; v.object.position.set((b?.x ?? 0) + x - who.a.pos[0], b?.y ?? 0, (b?.z ?? 0) + z - who.a.pos[1]);
      }
      if (v.torch && actors[v.follow]) {                              // "torch": true with "follow": the flame sits on the head of the torch in that hand, wherever the arm swings it
        const root = actors[v.follow].av.root, head = root.getObjectByName("torchHead");
        if (head) { root.updateWorldMatrix(true, true); head.getWorldPosition(v.object.position); v.object.position.y -= 0.3; }
      }
      v.update(v.hold ?? local, camera);   // "hold": n keeps this effect standing at frame n (fire and sparks inside a photo)
      if (v.on) v.object.visible = local >= v.on[0] && local < v.on[1];
    }
    actors.forEach(({ av, a, blob }) => {   // "carried": hanging from a creature's teeth or riding on its back
      const c = a.carried; if (c) blob.visible = true; if (!c || (c.on && (local < c.on[0] || local >= c.on[1]))) return;
      const mount = fx[c.vfx].object.userData.mounts?.[c.part] as THREE.Object3D; if (!mount) throw new Error("carried: vfx " + c.vfx + " has nothing to hold on to");
      mount.updateWorldMatrix(true, false); const o = c.at ?? [0, 0, 0], p = mount.localToWorld(new THREE.Vector3(o[0], o[1], o[2])), e = new THREE.Euler().setFromRotationMatrix(mount.matrixWorld, "YXZ"), r = av.root, w = c.part === "mouth" ? 5 * Math.sin(local * 0.21) : 0;
      r.rotation.set(THREE.MathUtils.degToRad((c.tip ?? 0) + w * 0.5), e.y + THREE.MathUtils.degToRad(a.yaw ?? 0), THREE.MathUtils.degToRad(w), "YXZ"); r.position.copy(p).sub(new THREE.Vector3(0, c.grip ?? 0, 0).applyEuler(r.rotation)); blob.visible = false;
    });
    for (const v of setFx) v.update(local, camera);
    if (heave) { const [y, rx, rz] = heaveAt(heave, local); deck.position.y = y; deck.rotation.set(THREE.MathUtils.degToRad(rx), 0, THREE.MathUtils.degToRad(rz)); }
  };
  return { stage, spec, start, update, seed };
};

/** the shot's own time at real local frame L, given speed segments [[f, rate], ...] (rate 1 before the first) */
export const warp = (speed: [number, number][] | undefined, L: number) => {
  if (!speed?.length) return L;
  const seg = [...speed].sort((p, q) => p[0] - q[0]);
  let t = 0, f = 0, rate = 1;
  for (const [f1, r] of seg) {
    if (L <= f1) break;
    t += (f1 - f) * rate; f = f1; rate = r;
  }
  return t + (L - f) * rate;
};

programs.add("reel", (e, props) => {
  const file = shotsFile.parse(props);
  const CAST = castFile.parse(file.cast ?? cast); // a video brings its own characters; data/cast.json is only the fallback
  const starts: number[] = [];
  let total = 0;
  for (const s of file.shots) { starts.push(total); total += s.frames; }
  const built = new Map<number, Built>();
  // a time t in (n-1, n] belongs to whole frame n, so sub-frame samples never cross a cut
  const at = (t: number) => {
    const n = Math.min(total - 1, Math.max(0, Math.ceil(t)));
    let i = starts.length - 1;
    while (i > 0 && starts[i] > n) i--;
    let b = built.get(i);
    if (!b) {
      // keep at most two shots alive (the one being drawn and its neighbour); a 100-shot video would otherwise exhaust the GPU
      for (const [k, old] of built) if (built.size >= 2 && k !== i) { e.release(old.stage); built.delete(k); }
      built.set(i, (b = buildShot(e, file.shots[i], starts[i], i, CAST)));
    }
    return b;
  };
  return {
    update: (t) => {
      const b = at(t);
      b.update(warp(b.spec.speed as [number, number][] | undefined, t - b.start) + (b.spec.startAt ?? 0));
      e.setStage(b.stage);
    },
    samples: (frame) => {
      const b = at(frame), mb = b.spec.motionBlur ?? "auto", local = warp(b.spec.speed as [number, number][] | undefined, frame - b.start) + (b.spec.startAt ?? 0);
      if (mb === "off") return 1;
      if (Array.isArray(mb)) return mb.some(([a, z]) => local >= a && local <= z) ? SAMPLES : 1;
      const sp = cameraSpeed(b.stage.camera, b.spec.camera, local, b.seed);
      return sp.deg > BLUR_DEG || sp.move > BLUR_MOVE ? SAMPLES : 1;
    },
  };
});
