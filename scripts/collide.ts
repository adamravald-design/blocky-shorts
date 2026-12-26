// The no-trespassing check (owner, 2026-12-21: "make it so that no object can trespass where it shouldn't").
//   npx tsx scripts/collide.ts projects/<ep> [--warn-only] [--step 1]
// Builds every shot of final.json exactly as the renderer does (same engine code, no GPU), plays it frame by frame and tests
// the real 3D shapes against each other:
//   body  - body    characters and crowd members walking / standing / reaching through each other (torso, head, arms, legs)
//   body  - prop    a person inside a solid prop (a block, a wall, a palm trunk); ropes and other thin bars only count against
//                   torso / head / legs (hands hold ropes); a held item never counts against the person holding it
//   prop  - prop    a moving prop driving into another prop, and two separate assets (items tagged with different "asset" ids,
//                   see ASSET() in story_head.py) built into each other
//   camera          inside a person or a prop, under the ground, or something solid right in front of the lens
//   2D              callouts over each other, over the hook title or the captions, or over a character's face
// Prints a report, writes <ep>/collisions.json and exits 1 on any error, so make_story.sh stops before a render.
//   monster         his skin through anything solid, and through people he does not carry (his fur may brush things)
// EVERYTHING of half a stud or more is solid for people, the monster and the camera, also what is marked noCollide (owner, 2026-12-26: "make
// every object so its not penetratable so noone can go through it"). noCollide only means: props may be built into each other.
// Escape hatches (use only when the touch is the point of the shot): item flags soft (sand, water, mud: may be walked into),
// thru (falling snow, snowdrifts), held; per shot allowTouch: [["kit", "jug"], ...] (substring pairs of the names in the report).
import "./lib/dom_stub";   // first: the engine draws textures on canvases at import time
import fs from "node:fs";
import path from "node:path";
import * as THREE from "three";
import { MeshBVH, acceleratedRaycast } from "three-mesh-bvh";
THREE.Mesh.prototype.raycast = acceleratedRaycast;   // also used for every member of an instanced mesh; falls back to the plain test where there is no tree
import { Engine } from "../src/engine/Engine";
import { buildShot, warp } from "../src/engine/programs/reel";
import { castFile } from "../src/schema/cast";
import { shotsFile } from "../src/schema/shots";

const castDefault = JSON.parse(fs.readFileSync(path.resolve("data/cast.json"), "utf8"));

type V3 = THREE.Vector3;

// ---- tolerances (studs)
const TOUCH = 0.08;        // overlaps shallower than this are brushing contact, not trespassing
const LENS_ERR = 0.9;      // something solid closer than this to the lens (in view) = error
const LENS_WARN = 1.6;     // closer than this = warning
const LOOM_ERR = 0.12, LOOM_WARN = 0.08;   // a crowd member's head this big on screen (fraction of the frame height) looms in the lens
const NEAR = 0.3;          // the camera's near plane: a camera this close to a surface cuts into it
const DECAL_TOP = 0.22;    // props whose top is below this lie on the ground (wet patches, tracks): feet walk over them
// "middle of nowhere" (owner, 2026-12-21: "they are pulling a statue in the middle of nowhere ... build a world per video"):
// rays through the frame; the share that lands on bare ground far from the lens (no prop, person, building, water or terrain)
const BARE_FAR = 30;                       // ground further than this from the lens is background
const OPEN = 6;                            // ground with nothing standing within this many studs is open expanse
const BARE_WARN = 0.09, BARE_ERR = 0.12;   // share of the frame that is far, open bare ground (calibrated 2026-12-21: the empty statue road = 14 %, every built shot <= 8 %)

const args = process.argv.slice(2);
const dir = args.find((a) => !a.startsWith("--"));
if (!dir) { console.error("usage: npx tsx scripts/collide.ts projects/<ep> [--warn-only] [--step N]"); process.exit(2); }
const warnOnly = args.includes("--warn-only");
const debugShot = args.includes("--debug") ? args[args.indexOf("--debug") + 1] : "";
const onlyMonster = args.includes("--monster");
const step = Number(args[args.indexOf("--step") + 1]) > 0 && args.includes("--step") ? Number(args[args.indexOf("--step") + 1]) : 1;
// --part i/n checks every n-th shot only and leaves its findings in collisions.part<i>.json; --merge n reads those
// parts back instead of building the shots again, then runs the 2D checks and the report (scripts/collide.sh does both)
const opt = (k: string) => (args.includes(k) ? args[args.indexOf(k) + 1] : "");
const [part, parts] = (opt("--part") || "0/1").split("/").map(Number), merge = Number(opt("--merge")) || 0;
if (!(part >= 0 && part < parts)) { console.error(`--part ${part}/${parts}: parts count from 0 (0/${parts} .. ${parts - 1}/${parts}); from 1 a third of the shots is silently skipped`); process.exit(2); }
const partFile = (i: number) => path.join(dir, `collisions.part${i}.json`);
const final = JSON.parse(fs.readFileSync(path.join(dir, "final.json"), "utf8"));
const file = shotsFile.parse(final.shots);
const CAST = castFile.parse(file.cast ?? castDefault);
const W = file.width, H = file.height;
const fake = { makeCamera: (fov = 47) => new THREE.PerspectiveCamera(Engine.fitFov(fov, W / H), W / H, NEAR, 30000) };

// ---- oriented boxes with a penetration depth (separating-axis test over the 15 axes)
type Box = { c: V3; u: [V3, V3, V3]; e: [number, number, number] };
/** a local axis-aligned box carried into the world by a matrix (rotation, scale and the box's own offset from the origin) */
const obbOf = (lb: THREE.Box3, m: THREE.Matrix4): Box => {
  const c = lb.getCenter(new THREE.Vector3()).applyMatrix4(m), h = lb.getSize(new THREE.Vector3()).multiplyScalar(0.5), el = m.elements;
  const u = [new THREE.Vector3(el[0], el[1], el[2]), new THREE.Vector3(el[4], el[5], el[6]), new THREE.Vector3(el[8], el[9], el[10])] as [V3, V3, V3];
  const e = [h.x, h.y, h.z].map((v, i) => { const l = u[i].length(); u[i].divideScalar(l || 1); return v * l; }) as Box["e"];
  return { c, u, e };
};
const _ax = new THREE.Vector3(), _t = new THREE.Vector3();
/** how deep two boxes overlap (<= 0: apart) */
const depth = (a: Box, b: Box) => {
  _t.subVectors(b.c, a.c);
  let best = Infinity;
  const test = (L: V3) => {
    const len = L.length();
    if (len < 1e-6) return true;
    L.divideScalar(len);
    const ra = a.e[0] * Math.abs(a.u[0].dot(L)) + a.e[1] * Math.abs(a.u[1].dot(L)) + a.e[2] * Math.abs(a.u[2].dot(L));
    const rb = b.e[0] * Math.abs(b.u[0].dot(L)) + b.e[1] * Math.abs(b.u[1].dot(L)) + b.e[2] * Math.abs(b.u[2].dot(L));
    const ov = ra + rb - Math.abs(_t.dot(L));
    if (ov < best) best = ov;
    return ov > 0;
  };
  for (let i = 0; i < 3; i++) if (!test(_ax.copy(a.u[i]))) return best;
  for (let i = 0; i < 3; i++) if (!test(_ax.copy(b.u[i]))) return best;
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) if (!test(_ax.crossVectors(a.u[i], b.u[j]))) return best;
  return best;
};
const radius = (b: Box) => Math.hypot(b.e[0], b.e[1], b.e[2]);
const topY = (b: Box) => b.c.y + Math.abs(b.u[0].y) * b.e[0] + Math.abs(b.u[1].y) * b.e[1] + Math.abs(b.u[2].y) * b.e[2];
/** distance from a point to a box, and whether the point is inside */
const dist = (p: V3, b: Box) => {
  let d2 = 0;
  _t.subVectors(p, b.c);
  for (let i = 0; i < 3; i++) { const x = Math.abs(_t.dot(b.u[i])) - b.e[i]; if (x > 0) d2 += x * x; }
  return Math.sqrt(d2);
};
const closest = (p: V3, b: Box) => {
  const d = new THREE.Vector3().subVectors(p, b.c), out = b.c.clone();
  for (let i = 0; i < 3; i++) out.addScaledVector(b.u[i], Math.max(-b.e[i], Math.min(b.e[i], d.dot(b.u[i]))));
  return out;
};

// ---- the shapes in a shot
type Body = { who: string; part: string; box: () => Box; holder?: boolean };
type Prop = { name: string; it: Record<string, any>; mesh: THREE.Mesh; local: THREE.Box3; group: string; moving: boolean; kind: "prop" | "set"; waived?: boolean; still?: Box };
type Finding = { level: "error" | "warn"; shot: string; what: string; a: string; b: string; f0: number; f1: number; depth: number; at: number[]; parts?: string[] };

const localBox = (geo: THREE.BufferGeometry) => { geo.computeBoundingBox(); return geo.boundingBox!.clone(); };
/** props are not all boxes: shrink balls, domes and cones toward the volume they really fill, so a body brushing a palm canopy's corner is no hit */
const shapeBox = (p: Prop): Box => {
  p.mesh.updateWorldMatrix(true, false);
  const b = obbOf(p.local, p.mesh.matrixWorld), it = p.it, s = it.size ?? [1, 1, 1];
  if (it.shape === "ball" || it.shape === "hemi") { b.e = b.e.map((v) => v * 0.8) as Box["e"]; }
  if (it.shape === "cyl") {
    const cone = Math.min(s[0], s[2] ?? s[0]) < 0.5 * Math.max(s[0], s[2] ?? s[0]);
    const k = cone ? 0.62 : 0.88;                          // a round post fills ~0.88 of its square; a cone or pyramid much less
    b.e[0] *= k; b.e[2] *= k;
  }
  return b;
};

const label = (it: Record<string, any>) => `${it.name ?? String(it.asset ?? it.shape).replace(/#\d+$/, "")}@${(it.pos?.[0] ?? 0).toFixed(1)},${(it.pos?.[2] ?? 0).toFixed(1)}`;
const findings: Finding[] = [];
const add = (f: Omit<Finding, "f0" | "f1" | "at" | "parts"> & { f: number; parts?: string }) => {
  const key = (x: { level: string; shot: string; what: string; a: string; b: string }) => [x.level, x.shot, x.what, x.a, x.b].join("|");
  const k = key(f), old = findings.find((x) => key(x) === k);
  if (old) {
    old.f1 = Math.max(old.f1, f.f); old.f0 = Math.min(old.f0, f.f); if (f.depth > old.depth) old.depth = f.depth; if (old.at.length < 400) old.at.push(f.f);
    if (f.parts && !old.parts!.includes(f.parts)) old.parts!.push(f.parts);
  } else findings.push({ level: f.level, shot: f.shot, what: f.what, a: f.a, b: f.b, depth: f.depth, f0: f.f, f1: f.f, at: [f.f], parts: f.parts ? [f.parts] : [] });
};

let start = 0;
const t0 = Date.now();
const bareLog: string[] = [];
for (const [si, spec] of file.shots.entries()) {
  if (merge || si % parts !== part) { start += spec.frames; continue; }
  const built = buildShot(fake, spec, start, si, CAST);
  const scene = built.stage.scene, cam = built.stage.camera;
  const allow = ((spec as Record<string, unknown>).allowTouch as [string, string][] | undefined) ?? [];
  const allowed = (a: string, b: string) => allow.some(([p, q]) => (a.includes(p) && b.includes(q)) || (a.includes(q) && b.includes(p)));

  // people: actors (Avatar parts) and crowd members (instanced parts)
  const people: { who: string; parts: Body[]; actor?: number }[] = [];
  const props: Prop[] = [];
  const mat = new THREE.Matrix4();
  // actors: buildShot keeps each Avatar on its root (userData.avatar)
  scene.traverse((o) => {
    const av = o.userData.avatar as { parts(): { part: string; group: THREE.Object3D; meshes: THREE.Mesh[] }[] } | undefined;
    if (!av) return;
    const who = (o.userData.collide as { name: string }).name, parts: Body[] = [];
    for (const { part, group, meshes } of av.parts()) {
      const lb = new THREE.Box3();
      group.updateWorldMatrix(true, true);
      const inv = new THREE.Matrix4().copy(group.matrixWorld).invert();
      for (const m of meshes) { const b = localBox(m.geometry).applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld)); lb.union(b); }
      if (lb.isEmpty()) continue;
      parts.push({ who, part, box: () => { group.updateWorldMatrix(true, false); return obbOf(lb, group.matrixWorld); } });
    }
    people.push({ who, parts, actor: people.length });
  });
  for (const o of scene.children.flatMap((c) => (c.userData.deck ? c.children : [c]))) {   // deck: a ground that moves with everything on it
    const tag = o.userData.collide as { kind: string; index?: number; type?: string } | undefined;
    if (tag?.kind === "crowd") {
      const byMember = new Map<number, Body[]>();
      for (const im of o.children as THREE.InstancedMesh[]) {
        const part = im.userData.part as string | undefined;
        if (!part || !(im as { isInstancedMesh?: boolean }).isInstancedMesh) continue;
        const lb = localBox(im.geometry), members = im.userData.members as number[] | undefined;
        for (let k = 0; k < im.count; k++) {
          const i = members ? members[k] : k;
          const who = `crowd${tag.index}#${i}`;
          if (!byMember.has(i)) byMember.set(i, []);
          byMember.get(i)!.push({ who, part, box: () => { im.getMatrixAt(k, mat); o.updateWorldMatrix(true, false); return obbOf(lb, new THREE.Matrix4().multiplyMatrices(o.matrixWorld, mat)); } });
        }
      }
      for (const [i, parts] of byMember) people.push({ who: `crowd${tag.index}#${i}`, parts });
    }
    if (tag?.kind === "vfx" && tag.type === "props") {
      const mover = !!(tag as { mover?: boolean }).mover;            // doors and sleds: solid too, wherever they are right now
      for (const m of o.children as THREE.Mesh[]) {
        const it = m.userData.item as Record<string, any> | undefined;
        if (!it || !(m as { isMesh?: boolean }).isMesh) continue;
        if (it.backdrop || it.thru) continue;              // thru: things a body may really pass (falling snow, drifts, cloth, paper, tears)
        const anim = it.fall ? JSON.stringify(it.fall.about) : it.anim && (it.anim.from?.pos || it.anim.to?.pos || it.anim.from?.scale || it.anim.to?.scale) ? JSON.stringify(it.anim) : it.spin ? `spin${it.spin}` : "";
        props.push({ name: label(it), it, mesh: m, local: localBox(m.geometry), group: mover ? `mover:${o.id}` : anim ? `move:${tag.index}:${anim}` : `static:${it.asset ?? "-"}`, moving: !!anim || mover, kind: "prop", waived: !!it.noCollide });
      }
    }
    if (tag?.kind === "set") {
      o.traverse((m) => {
        const mesh = m as THREE.Mesh;
        if (!(mesh as { isMesh?: boolean }).isMesh || (mesh as { isInstancedMesh?: boolean }).isInstancedMesh) return;
        const mt = mesh.material as { transparent?: boolean; side?: number; opacity?: number };
        if (mt.transparent || mt.side === THREE.BackSide || (mt.opacity ?? 1) < 1) return;
        const lb = localBox(mesh.geometry), sz = lb.getSize(new THREE.Vector3());
        if (Math.max(sz.x, sz.y, sz.z) > 150) return;          // ground planes, sky domes
        props.push({ name: `set:${mesh.name || mesh.geometry.type}`, it: { shape: "box", size: [sz.x, sz.y, sz.z] }, mesh, local: lb, group: "set", moving: false, kind: "set" });
      });
    }
  }
  // which actor holds a held item: the nearest one at frame 0
  const actorRoots = people.filter((p) => p.actor !== undefined);
  built.update(0); scene.updateMatrixWorld(true);
  const holderOf = new Map<Prop, string>();
  for (const p of props) if (p.it.held) {
    const c = shapeBox(p).c;
    let best = "", bd = 3.5;
    for (const a of actorRoots) { const t = a.parts.find((q) => q.part === "torso")!.box().c; const d = Math.hypot(t.x - c.x, t.z - c.z); if (d < bd) { bd = d; best = a.who; } }
    holderOf.set(p, best);
  }

  if (debugShot && spec.id.includes(debugShot)) for (const p of people) for (const q of p.parts) { const b = q.box(); console.log(p.who, q.part, b.c.toArray().map((v) => v.toFixed(2)).join(","), b.e.map((v) => v.toFixed(2)).join(",")); }
  const carried = new Set((spec.actors ?? []).flatMap((a, i) => ((a as Record<string, unknown>).carried ? [`${(a as { character: string }).character}#${i}`] : [])));
  const slight = (x: { b: Box }) => Math.max(...x.b.e) < 0.5;   // crumbs, knobs, twigs: under half a stud, marked noCollide
  const flesh: [string, THREE.Object3D][] = []; scene.traverse((o) => { if (o.userData.flesh) flesh.push(...(o.userData.flesh as [string, THREE.Object3D][])); });
  for (let L = 0; L < spec.frames; L += step) {
    const local = warp(spec.speed as [number, number][] | undefined, L) + (spec.startAt ?? 0), F = start + L;
    built.update(local);
    scene.updateMatrixWorld(true);
    cam.updateMatrixWorld(true);
    const P = people.map((p) => ({ ...p, boxes: p.parts.map((q) => ({ q, b: q.box() })) }));
    const centre = (p: (typeof P)[number]) => (p.boxes.find((x) => x.q.part === "torso") ?? p.boxes[0]).b.c;
    const visible = (m: THREE.Object3D) => { for (let o: THREE.Object3D | null = m; o; o = o.parent) if (!o.visible) return false; return true; };
    const live = props.filter((p) => visible(p.mesh) && p.mesh.scale.x * p.mesh.scale.y * p.mesh.scale.z > 1e-3).map((p) => {
      const b = p.still ?? shapeBox(p), s = p.it.size ?? [1, 1, 1]; if (!p.moving && !p.still && !(spec as Record<string, unknown>).heave && !p.it.held) p.still = b;   // a thing that stands still is measured once
      const thin = p.it.shape === "box" ? Math.min(...s.map((v: number) => Math.abs(v))) < 0.25 : p.it.shape === "cyl" ? Math.max(s[0], s[2] ?? s[0]) < 0.13 : false;
      return { p, b, r: radius(b), thin, decal: topY(b) < DECAL_TOP, ghost: (p.it.opacity ?? 1) < 1, soft: !!p.it.soft };
    });

    // 0. a big creature's body inside a building (owner, 2026-12-26: "He is inside the house"): the skin's own points against every solid prop
    if (L % 4 === 0 || L === spec.frames - 1) for (const [part, root] of flesh) root.traverse((o) => {
      const m = o as THREE.Mesh; if (!(m as { isMesh?: boolean }).isMesh || !visible(m)) return;
      const at = m.geometry.attributes.position as THREE.BufferAttribute, pts: THREE.Vector3[] = [], bb = new THREE.Box3();
      for (let i = 0; i < at.count; i += Math.max(1, Math.floor(at.count / 700))) { const v = new THREE.Vector3().fromBufferAttribute(at, i).applyMatrix4(m.matrixWorld); pts.push(v); bb.expandByPoint(v); }
      for (const q of live) {
        if (q.ghost || q.soft || q.decal || q.thin || q.p.it.held || (q.p.waived && slight(q)) || bb.distanceToPoint(q.b.c) > q.r) continue;
        let deep = 0; for (const v of pts) { const d = v.clone().sub(q.b.c); deep = Math.max(deep, Math.min(...q.b.e.map((e, k) => e - Math.abs(d.dot(q.b.u[k]))))); }
        if (deep > 0.3 && !allowed(`monster ${part}`, q.p.name)) add({ level: "error", shot: spec.id, what: "monster through a thing", a: `monster ${part}`, b: q.p.name, depth: +deep.toFixed(2), f: F });
      }
      for (const w of P) for (const A of w.boxes) {        // and through people; whoever he carries or who rides on him belongs to him
        if (carried.has(w.who) && part !== "arm" && part !== "hand") continue;
        if (bb.distanceToPoint(A.b.c) > radius(A.b)) continue;
        let deep = 0; for (const v of pts) { const d = v.clone().sub(A.b.c); deep = Math.max(deep, Math.min(...A.b.e.map((e, k) => e - Math.abs(d.dot(A.b.u[k]))))); }
        if (deep > 0.15 && !allowed(`monster ${part}`, w.who)) add({ level: "error", shot: spec.id, what: "monster through a person", a: `monster ${part}`, b: w.who, depth: +deep.toFixed(2), f: F, parts: A.q.part });
      }
    });

    if (onlyMonster) continue;                        // --monster: just this test, for a quick look while posing him
    // 1. body - body (a grid over the ground so 172 men cost almost nothing)
    const cell = 8, grid = new Map<string, number[]>();
    P.forEach((p, i) => { const c = centre(p), k = `${Math.floor(c.x / cell)},${Math.floor(c.z / cell)}`; (grid.get(k) ?? grid.set(k, []).get(k)!).push(i); });
    for (let i = 0; i < P.length; i++) {
      const c = centre(P[i]), gx = Math.floor(c.x / cell), gz = Math.floor(c.z / cell);
      for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) for (const j of grid.get(`${gx + dx},${gz + dz}`) ?? []) {
        if (j <= i || centre(P[j]).distanceTo(c) > 7.6) continue;
        for (const A of P[i].boxes) for (const B of P[j].boxes) {
          const d = depth(A.b, B.b);
          if (d <= TOUCH) continue;
          const a = `${P[i].who}:${A.q.part}`, b = `${P[j].who}:${B.q.part}`;
          if (allowed(a, b)) continue;
          add({ level: "error", shot: spec.id, what: "body through body", a: P[i].who, b: P[j].who, depth: +d.toFixed(2), f: F, parts: `${A.q.part}/${B.q.part}` });
        }
      }
    }
    // 2. body - prop
    for (const p of P) {
      const c = centre(p);
      for (const x of live) {
        if (x.decal || x.ghost || x.soft || c.distanceTo(x.b.c) > x.r + 4 || (x.p.waived && slight(x))) continue;
        const mine = x.p.it.held && holderOf.get(x.p) === p.who;
        for (const A of p.boxes) {
          if ((x.thin || mine) && A.q.part === "arm") continue;    // hands hold ropes, poles and the holder's own jug
          const d = depth(A.b, x.b);
          if (d <= TOUCH) continue;
          const a = `${p.who}:${A.q.part}`;
          if (allowed(a, x.p.name)) continue;
          add({ level: "error", shot: spec.id, what: x.p.kind === "set" ? "body inside set" : "body inside prop", a: p.who, b: x.p.name, depth: +d.toFixed(2), f: F, parts: A.q.part });
        }
      }
    }
    // 3. prop - prop: anything moving vs anything else, and separate assets built into each other
    for (let i = 0; i < live.length; i++) {
      const A = live[i];
      if (A.decal || A.ghost || A.soft || A.p.waived) continue;
      for (let j = i + 1; j < live.length; j++) {
        const B = live[j];
        if (B.decal || B.ghost || B.soft || B.p.waived || A.p.group === B.p.group) continue;
        // terrain (dunes, mountains) is ground: things may sit in it and it may merge with other terrain
        const assets = !A.p.moving && !B.p.moving && A.p.it.asset && B.p.it.asset && A.p.it.asset !== B.p.it.asset && !A.p.it.terrain && !B.p.it.terrain;
        if (!(A.p.moving || B.p.moving) && !assets) continue;
        if (A.p.it.held || B.p.it.held) continue;
        if (A.b.c.distanceTo(B.b.c) > A.r + B.r) continue;
        const d = depth(A.b, B.b);
        if (d <= TOUCH || allowed(A.p.name, B.p.name)) continue;
        add({ level: "error", shot: spec.id, what: assets ? "asset inside asset" : "moving prop through prop", a: A.p.name, b: B.p.name, depth: +d.toFixed(2), f: F });
      }
    }
    // 4. the camera
    const eye = cam.position.clone(), fwd = cam.getWorldDirection(new THREE.Vector3());
    const frustum = new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    // a shot with a giant wave has its sea far below the city (vfx "wave"): the camera may go down there, as long as there is water under it
    const seas: THREE.Object3D[] = []; if (eye.y < 0.25) scene.traverse((o) => { if ((o.userData.collide as { type?: string } | undefined)?.type === "wave") seas.push(o); });
    const overSea = seas.length > 0 && new THREE.Raycaster(eye, new THREE.Vector3(0, -1, 0)).intersectObjects(seas.flatMap((o) => o.children.filter((c) => (c as THREE.Mesh).isMesh && !(c as THREE.InstancedMesh).isInstancedMesh)), false).some((h) => h.distance > 1);
    if (eye.y < 0.25 && !overSea) add({ level: "error", shot: spec.id, what: "camera under the ground", a: "camera", b: `y=${eye.y.toFixed(2)}`, depth: +(0.25 - eye.y).toFixed(2), f: F });
    const lens = (name: string, b: Box) => {
      const d = dist(eye, b);
      if (d < NEAR + 0.05) { add({ level: "error", shot: spec.id, what: "camera inside", a: "camera", b: name, depth: +(NEAR + 0.05 - d).toFixed(2), f: F }); return; }
      if (d >= LENS_WARN) return;
      const q = closest(eye, b);
      if (q.clone().sub(eye).dot(fwd) <= 0 || !frustum.containsPoint(q)) return;
      if (allowed("camera", name)) return;
      add({ level: d < LENS_ERR ? "error" : "warn", shot: spec.id, what: "right in front of the lens", a: "camera", b: name, depth: +(LENS_WARN - d).toFixed(2), f: F });
    };
    for (const p of P) { if (centre(p).distanceTo(eye) < 8) for (const A of p.boxes) lens(`${p.who}:${A.q.part}`, A.b); }
    // extras looming in the lens: a crowd member whose head fills a big part of the frame is a blurred blob in a corner
    // (measured on screen, so a telephoto lens counts too; actors may be close: they are the subject)
    const tanV = Math.tan(THREE.MathUtils.degToRad(cam.fov) / 2);
    for (const p of P) if (p.actor === undefined) {
      const head = p.boxes.find((x) => x.q.part === "head");
      if (!head) continue;
      const v = head.b.c.clone().sub(eye), d = v.dot(fwd);
      if (d <= NEAR || !frustum.containsPoint(head.b.c) || allowed("camera", p.who)) continue;
      const frac = (2 * Math.max(...head.b.e)) / (2 * d * tanV);     // the head's size as a fraction of the frame height
      if (frac < LOOM_WARN) continue;
      add({ level: frac >= LOOM_ERR ? "error" : "warn", shot: spec.id, what: "extra looming in the lens", a: "camera", b: p.who, depth: +frac.toFixed(2), f: F });   // depth = the head's share of the frame height
    }
    for (const x of live) if (!x.decal && !x.ghost && !(x.p.waived && slight(x)) && x.b.c.distanceTo(eye) < x.r + LENS_WARN) {
      if (x.p.kind === "prop" && x.p.it.shape !== "box") {
        // round things: test the true surface (ellipsoid / dome / tapered post) rather than the box around it
        const inv = new THREE.Matrix4().copy(x.p.mesh.matrixWorld).invert(), q = eye.clone().applyMatrix4(inv), s = x.p.it.size ?? [1, 1, 1];
        const sc = new THREE.Vector3().setFromMatrixScale(x.p.mesh.matrixWorld), m = NEAR / Math.max(1e-3, Math.min(sc.x, sc.y, sc.z));
        let inside = false;
        if (x.p.it.shape === "ball" || x.p.it.shape === "hemi") inside = (q.x / (s[0] + m)) ** 2 + (q.y / ((s[1] ?? s[0]) + m)) ** 2 + (q.z / ((s[2] ?? s[0]) + m)) ** 2 < 1 && (x.p.it.shape === "ball" || q.y > -m);
        else if (x.p.it.shape === "cyl") { const h = s[1], y0 = x.p.it.anchor === "bottom" ? 0 : -h / 2, u = (q.y - y0) / h, rr = s[2] ?? s[0], r = rr + (s[0] - rr) * Math.min(1, Math.max(0, u)); inside = u > -m / h && u < 1 + m / h && Math.hypot(q.x, q.z) < r + m; }
        if (inside) add({ level: "error", shot: spec.id, what: "camera inside", a: "camera", b: x.p.name, depth: 0.1, f: F });
        else if (dist(eye, x.b) < LENS_WARN) lens(x.p.name, x.b);
      } else lens(x.p.name, x.b);
    }
  }
  // 5. the world around the action: sample the start, middle and end of the shot
  {
    const targets: THREE.Object3D[] = [];
    scene.traverse((o) => {
      const m = o as THREE.Mesh;
      if (!(m as { isMesh?: boolean }).isMesh) return;
      const mt = (Array.isArray(m.material) ? m.material[0] : m.material) as { transparent?: boolean; side?: number; opacity?: number; visible?: boolean };
      if (!mt || mt.transparent || mt.side === THREE.BackSide || (mt.opacity ?? 1) < 1 || mt.visible === false) return;
      targets.push(m);
    });
    const waterOf = (o: THREE.Object3D) => { for (let x: THREE.Object3D | null = o; x; x = x.parent) if (["water", "wave", "tubwater", "wavecity", "coast", "seaburst"].includes((x.userData.collide as { type?: string } | undefined)?.type ?? "")) return true; return false; };
    const visible = (o: THREE.Object3D) => { for (let x: THREE.Object3D | null = o; x; x = x.parent) if (!x.visible) return false; return true; };
    const rc = new THREE.Raycaster(), COLS = 18, ROWS = 32;
    let worst = 0, worstF = start;
    for (const L of [0, Math.floor(spec.frames / 2), spec.frames - 1]) {
      built.update(warp(spec.speed as [number, number][] | undefined, L) + (spec.startAt ?? 0));
      scene.updateMatrixWorld(true); cam.updateMatrixWorld(true);
      if (cam.position.y > 40) continue;                 // an aerial view (the sky-dive) sees the whole world from far: not a background
      for (const t of targets) if ((t as { isInstancedMesh?: boolean }).isInstancedMesh) (t as THREE.InstancedMesh).boundingSphere = null;   // members move
      const live = targets.filter(visible);
      // a search tree per detailed shape: the same hits as testing every triangle, hundreds of times faster. Rebuilt when the shape moved its points
      for (const t of live) { const g = (t as THREE.Mesh).geometry as THREE.BufferGeometry & { boundsTree?: MeshBVH }, pa = g.attributes.position as THREE.BufferAttribute; if (!pa || (g.index ? g.index.count : pa.count) < 600) continue; if (!g.boundsTree || g.userData.bvhAt !== pa.version) { g.boundsTree = new MeshBVH(g); g.userData.bvhAt = pa.version; } }
      // what stands on the ground right now: people, solid props (not decals), set pieces. Ground with something within
      // OPEN studs is a street, a yard, the road between the pullers; ground with nothing near is open expanse
      const occ = new Set<string>(), C = 2, key = (x: number, z: number) => `${Math.floor(x / C)},${Math.floor(z / C)}`;
      for (const p of people) { const t = (p.parts.find((q) => q.part === "torso") ?? p.parts[0]).box().c; occ.add(key(t.x, t.z)); }
      for (const p of props) {
        if (!visible(p.mesh)) continue;
        const b = shapeBox(p);
        if (topY(b) < DECAL_TOP) continue;
        const hx = Math.abs(b.u[0].x) * b.e[0] + Math.abs(b.u[1].x) * b.e[1] + Math.abs(b.u[2].x) * b.e[2];
        const hz = Math.abs(b.u[0].z) * b.e[0] + Math.abs(b.u[1].z) * b.e[1] + Math.abs(b.u[2].z) * b.e[2];
        for (let x = Math.floor((b.c.x - hx) / C); x <= Math.floor((b.c.x + hx) / C); x++) for (let z = Math.floor((b.c.z - hz) / C); z <= Math.floor((b.c.z + hz) / C); z++) occ.add(`${x},${z}`);
      }
      const R = Math.ceil(OPEN / C);
      const open = (x: number, z: number) => {
        const gx = Math.floor(x / C), gz = Math.floor(z / C);
        for (let i = -R; i <= R; i++) for (let j = -R; j <= R; j++) if (occ.has(`${gx + i},${gz + j}`)) return false;
        return true;
      };
      let bare = 0;
      for (let i = 0; i < COLS; i++) for (let j = 0; j < ROWS; j++) {
        rc.setFromCamera(new THREE.Vector2(((i + 0.5) / COLS) * 2 - 1, ((j + 0.5) / ROWS) * 2 - 1), cam);
        rc.far = 3000;
        const h = rc.intersectObjects(live, false)[0];
        if (h && h.point.y < 0.3 && h.distance > BARE_FAR && !waterOf(h.object) && !h.object.userData.item?.fall && open(h.point.x, h.point.z)) { bare++; if (debugShot && spec.id.includes(debugShot)) console.log(`bare f${L} col ${i} row ${j} at ${h.point.x.toFixed(0)},${h.point.z.toFixed(0)} d=${h.distance.toFixed(0)}`); }
      }
      const frac = bare / (COLS * ROWS);
      if (frac > worst) { worst = frac; worstF = start + L; }
    }
    if (worst >= BARE_WARN && !allowed("world", "bare"))
      add({ level: worst >= BARE_ERR ? "error" : "warn", shot: spec.id, what: "middle of nowhere", a: "background", b: `${Math.round(worst * 100)}% of the frame is far open bare ground`, depth: +worst.toFixed(2), f: worstF });
    bareLog.push(`${spec.id}:${Math.round(worst * 100)}%`);
  }
  start += spec.frames;
  process.stdout.write(`\r  checked ${si + 1}/${file.shots.length} shots`);
}
process.stdout.write("\n");
if (parts > 1) { fs.writeFileSync(partFile(part), JSON.stringify({ findings, bareLog })); process.exit(0); }
for (let i = 0; i < merge; i++) {
  const p = JSON.parse(fs.readFileSync(partFile(i), "utf8")) as { findings: Finding[]; bareLog: string[] };
  findings.push(...p.findings); bareLog.push(...p.bareLog);
  fs.unlinkSync(partFile(i));
}
if (merge && bareLog.length !== file.shots.length) { console.error(`collide: ${bareLog.length} of ${file.shots.length} shots came back from the parts`); process.exit(2); }

// ---- 2D: callouts vs each other, the hook title, the captions and the characters' faces
type Rect = { x0: number; y0: number; x1: number; y1: number };
const calloutRect = (c: Record<string, any>): Rect => {
  const n = String(c.text).length, k = W / 1080, sub = c.sub ? String(c.sub).length : 0;
  let w = 0, h = 0;
  if (c.kind === "number") { w = Math.max(n * 118 * 0.62, sub * 40 * 0.55); h = 118 + (c.sub ? 50 : 0); }
  else if (c.kind === "label") { w = 22 + 24 + Math.max(n * 50 * 0.6, sub * 30 * 0.55) + 60; h = 50 * 1.05 + (c.sub ? 33 : 0) + 40; }
  else if (c.kind === "stamp") { w = n * 78 * 0.72 + 60; h = 78 * 1.05 + 40; }
  else { w = 96 + 20 + n * 60 * 0.62; h = 96; }
  w *= k; h *= k;
  const x = (c.x ?? 0.5) * W, y = (c.y ?? 0.3) * H;
  return { x0: x - w / 2, x1: x + w / 2, y0: y - h / 2, y1: y + h / 2 };
};
const hit = (a: Rect, b: Rect) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;
const callouts = (final.callouts ?? []) as Record<string, any>[];
const shotAt = (f: number) => { let s = 0; for (const sp of file.shots) { if (f < s + sp.frames) return sp.id; s += sp.frames; } return file.shots.at(-1)!.id; };
const CAPTIONS: Rect = { x0: 0.08 * W, x1: 0.92 * W, y0: 0.6 * H, y1: 0.72 * H };
const HOOK: Rect = { x0: 0.05 * W, x1: 0.95 * W, y0: 0.16 * H, y1: 0.28 * H };
callouts.forEach((c, i) => {
  const r = calloutRect(c);
  if (hit(r, CAPTIONS)) add({ level: "error", shot: shotAt(c.f), what: "callout over the captions", a: c.text, b: "captions", depth: 0, f: c.f });
  if (final.hook && c.f < (final.hook.until ?? 60) && hit(r, HOOK)) add({ level: "error", shot: shotAt(c.f), what: "callout over the hook title", a: c.text, b: final.hook.text, depth: 0, f: c.f });
  callouts.forEach((d, j) => {
    if (j <= i || d.f >= c.until || c.f >= d.until) return;
    if (hit(r, calloutRect(d))) add({ level: "error", shot: shotAt(Math.max(c.f, d.f)), what: "callout over callout", a: c.text, b: d.text, depth: 0, f: Math.max(c.f, d.f) });
  });
});
// faces under callouts: project each actor's head while the callout is up
{
  let s0 = 0;
  for (const [si, spec] of file.shots.entries()) {
    const up = callouts.filter((c) => c.f < s0 + spec.frames && c.until > s0);
    if (up.length && spec.actors.length) {
      const built = buildShot(fake, spec, s0, si, CAST), cam = built.stage.camera;
      for (const c of up) {
        const r = calloutRect(c);
        for (let F = Math.max(c.f, s0); F < Math.min(c.until, s0 + spec.frames); F += 2) {
          built.update(warp(spec.speed as [number, number][] | undefined, F - s0) + (spec.startAt ?? 0));
          built.stage.scene.updateMatrixWorld(true); cam.updateMatrixWorld(true);
          built.stage.scene.traverse((o) => {
            const av = o.userData.avatar as { parts(): { part: string; group: THREE.Object3D }[] } | undefined;
            if (!av) return;
            const head = av.parts().find((p) => p.part === "head")!.group, p = new THREE.Vector3(0, 0.6, 0).applyMatrix4(head.matrixWorld);
            const d = p.clone().sub(cam.position).dot(cam.getWorldDirection(new THREE.Vector3()));
            const ndc = p.project(cam);
            if (d <= 0 || Math.abs(ndc.x) > 1 || Math.abs(ndc.y) > 1) return;
            const sx = (ndc.x * 0.5 + 0.5) * W, sy = (1 - (ndc.y * 0.5 + 0.5)) * H;
            if (sx > r.x0 && sx < r.x1 && sy > r.y0 && sy < r.y1) add({ level: "warn", shot: spec.id, what: "callout over a face", a: c.text, b: (o.userData.collide as { name: string }).name, depth: 0, f: F });
          });
        }
      }
    }
    s0 += spec.frames;
  }
}

// ---- report
// breathing ground: a giant's body that moves differently from the deck (the shot's heave) swallows the paving and the feet on it
for (const sh of file.shots as { id: string; heave?: unknown; vfx?: { type: string; heave?: unknown }[] }[]) for (const v of sh.vfx ?? [])
  if (v.type === "giant" && JSON.stringify(v.heave ?? null) !== JSON.stringify(sh.heave ?? null)) findings.push({ level: "error", shot: sh.id, what: "ground moves apart from what stands on it", a: "giant.heave", b: "shot.heave", depth: 1, f0: 0, f1: 0, at: [0], parts: [] });
const errors = findings.filter((f) => f.level === "error"), warns = findings.filter((f) => f.level === "warn");
const ranges = (at: number[]) => {
  const s = [...new Set(at)].sort((a, b) => a - b), out: string[] = [];
  for (let i = 0; i < s.length;) { let j = i; while (j + 1 < s.length && s[j + 1] - s[j] <= step) j++; out.push(s[i] === s[j] ? `${s[i]}` : `${s[i]}-${s[j]}`); i = j + 1; }
  return out.length > 4 ? `${out.slice(0, 4).join(", ")} +${out.length - 4} more` : out.join(", ");
};
const print = (f: Finding) => `  ${f.level === "error" ? "ERROR" : "warn "} ${f.shot.padEnd(f.shot.length > 14 ? 0 : 14)} ${f.what.padEnd(26)} ${f.a}  x  ${f.b}   frames ${ranges(f.at)}${f.depth ? `   depth ${f.depth}` : ""}${f.parts?.length ? `   [${f.parts.slice(0, 4).join(" ")}]` : ""}`;
// one line per (shot, what, a-group, b-group) is plenty when a whole crowd row is involved
const squash = (list: Finding[]) => {
  const byKey = new Map<string, Finding[]>();
  for (const f of list) { const k = [f.level, f.shot, f.what, f.a.replace(/#\d+$/, "#*"), f.b.replace(/#\d+$/, "#*")].join("|"); (byKey.get(k) ?? byKey.set(k, []).get(k)!).push(f); }
  return [...byKey.values()].map((g) => g.length === 1 ? g[0] : { ...g[0], a: g[0].a.replace(/#\d+$/, "#*"), b: g[0].b.replace(/#\d+$/, "#*") + `  (${g.length} pairs)`, depth: Math.max(...g.map((x) => x.depth)), at: g.flatMap((x) => x.at), parts: [...new Set(g.flatMap((x) => x.parts ?? []))] });
};
fs.writeFileSync(path.join(dir, "collisions.json"), JSON.stringify({ checked: new Date().toISOString(), errors: errors.length, warnings: warns.length, findings }, null, 1));
// the same world problem shows in every shot of that world: one line, all the shots
const acrossShots = (list: Finding[]) => {
  const by = new Map<string, Finding[]>();
  for (const f of list) { const k = [f.level, f.what, f.a, f.b].join("|"); (by.get(k) ?? by.set(k, []).get(k)!).push(f); }
  return [...by.values()].map((g) => g.length === 1 ? g[0] : { ...g[0], shot: g.length > 3 ? `${g.length} shots (${g[0].shot}..)` : g.map((x) => x.shot).join(","), depth: Math.max(...g.map((x) => x.depth)), at: g.flatMap((x) => x.at) });
};
for (const f of acrossShots(squash(errors))) console.log(print(f));
for (const f of acrossShots(squash(warns))) console.log(print(f));
console.log(`  far open bare ground per shot: ${bareLog.join("  ")}`);
console.log(`collisions: ${errors.length} errors, ${warns.length} warnings in ${file.shots.length} shots (${((Date.now() - t0) / 1000).toFixed(1)} s) -> ${path.join(dir, "collisions.json")}`);
if (errors.length && !warnOnly) { console.log("fix these (or mark a deliberate touch: item soft / noCollide, shot allowTouch) before rendering"); process.exit(1); }
