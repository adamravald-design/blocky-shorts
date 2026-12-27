// Bakes the acting of a video out of our own engine for Blender: every visible mesh once (GLB with materials), then for every frame
// its place and, if it bends, its points. Characters, faces and the monster stay exactly as our engine plays them. Not baked yet: face textures that change (talking).
import * as THREE from "three";
import { Engine } from "../src/engine/Engine";
import "../src/engine/programs";
import { loadImages } from "../src/engine/looks/finish";
import { GLTFExporter } from "three/examples/jsm/exporters/GLTFExporter.js";
const post = (n: string, b: BlobPart) => fetch("/save?" + n, { method: "POST", body: new Blob([b]) });
(window as any).bake = async (props: any, frames: number[]) => {
  await loadImages({ cumulus: "cumulus.webp" });
  const e = new Engine(document.createElement("canvas"), 1080, 1920, "reel", props, 0.1) as any;
  e.renderFrame(frames[0]); const sc = e.stage.scene as THREE.Scene, list: any[] = [];
  sc.traverse((o: any) => { if (!o.isMesh || !o.geometry?.attributes.position) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; if (ms.some((m: any) => m.isShaderMaterial || m.visible === false)) return;
    let tag = "set"; for (let q = o; q; q = q.parent) if (q.userData?.collide) { tag = q.userData.collide.name ?? q.userData.collide.type ?? q.userData.collide.kind; break; } if (tag === "set" && !(window as any).keepSet) return; list.push({ o, tag }); });
  const glb = new THREE.Scene(), info: any = { frames: [], meshes: list.map(({ o, tag }, i) => { const m = Array.isArray(o.material) ? o.material[0] : o.material, g = new THREE.Mesh(o.geometry.clone(), o.material); g.geometry.morphAttributes = {}; g.name = "m" + i; glb.add(g);
    return { tag, n: o.geometry.attributes.position.count, inst: o.isInstancedMesh ? o.count : 0, geo: o.geometry.type, rough: m.roughness, col: m.color?.toArray(), op: m.opacity, vc: !!m.vertexColors, em: m.emissiveIntensity }; }) };
  await post("cast.glb", await new GLTFExporter().parseAsync(glb, { binary: true, onlyVisible: false, maxTextureSize: 1024 }) as ArrayBuffer);
  for (let i = 0; i < list.length; i++) { const o = list[i].o; if (o.isInstancedMesh) { await post(`base${i}.f32`, new Float32Array(o.geometry.attributes.position.array)); await post(`ix${i}.u32`, new Uint32Array(o.geometry.index?.array ?? [...Array(o.geometry.attributes.position.count).keys()])); if (o.instanceColor) await post(`ic${i}.f32`, new Float32Array(o.instanceColor.array)); } }
  const last: (Float32Array | null)[] = list.map(() => null);
  for (const f of frames) {
    e.renderFrame(f); sc.updateMatrixWorld(true); const fr: any = { f, vis: [], m: [], pts: {}, inst: {} }, bufs: Float32Array[] = []; let at = 0;
    const put = (a: Float32Array) => { bufs.push(a); const s = at; at += a.length; return s; };
    list.forEach(({ o }, i) => { let v = true; for (let q = o; q; q = q.parent) if (!q.visible) v = false; fr.vis.push(v ? 1 : 0); fr.m.push(put(new Float32Array(o.matrixWorld.elements))); if (!v) return;
      if (o.isInstancedMesh) { fr.inst[i] = put(new Float32Array(o.instanceMatrix.array)); return; }
      const p = o.geometry.attributes.position.array as Float32Array, l = last[i]; if (!l || l.some((x, k) => x !== p[k])) { fr.pts[i] = put(new Float32Array(p)); last[i] = new Float32Array(p); } });
    const c = e.stage.camera as THREE.PerspectiveCamera; fr.cam = c.matrixWorld.elements.slice(); fr.fov = c.fov;
    const all = new Float32Array(at); let k = 0; for (const b of bufs) { all.set(b, k); k += b.length; } await post(`f${f}.f32`, all); info.frames.push(fr);
  }
  return info;
};
