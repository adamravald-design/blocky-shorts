// Exports the people of a story ONCE for Blender: every part of the body in its own joint's space, and every face as a flat transparent picture.
// The acting itself then lives in blender/rig.py, in the same world as the camera and the giant, so hands and feet can be put exactly where they belong.
import * as THREE from "three";
import { Avatar } from "../src/engine/avatar/build";
import { drawFace, EXPRESSIONS } from "../src/engine/avatar/faces";
import { finish, loadImages } from "../src/engine/looks/finish";
import { premiumMeshes } from "../src/engine/looks/premium";
import { GLTFExporter } from "three/examples/jsm/exporters/GLTFExporter.js";
const post = (n: string, b: BlobPart) => fetch("/save?" + n, { method: "POST", body: new Blob([b]) });
(window as any).people = async (cast: Record<string, any>, faces: [string, string, any][]) => {
  await loadImages({ cumulus: "cumulus.webp" }); (finish as any).premium = true; const out: any = {};
  for (const [name, def] of Object.entries(cast)) {
    const a = new Avatar(def), any = a as any, S = new THREE.Scene(); a.root.updateMatrixWorld(true);
    // a head without a face: the skin with its shading only
    const base = any.headMat.map.image as HTMLCanvasElement, c = document.createElement("canvas"); c.width = base.width; c.height = base.height; const g = c.getContext("2d")!; g.fillStyle = def.skin; g.fillRect(0, 0, c.width, c.height);
    const top = g.createLinearGradient(0, 0, 0, 150); top.addColorStop(0, "rgba(60,25,18,0.34)"); top.addColorStop(1, "rgba(60,25,18,0)"); g.fillStyle = top; g.fillRect(0, 0, 1024, 150);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = any.headMat.map.flipY; any.headMat.map = t; any.headMat.emissiveMap = null; any.headMat.emissive?.set(0);
    const joints: [string, THREE.Object3D][] = [["torso", any.lean], ["head", any.head], ["armL", any.shoulder.L], ["armR", any.shoulder.R], ["legL", any.hip.L], ["legR", any.hip.R]]; let n = 0;
    for (const [j, grp] of joints) { const inv = grp.matrixWorld.clone().invert(); const skip = j === "torso" ? new Set(joints.slice(1).map((x) => x[1])) : new Set<THREE.Object3D>();
      const walk = (o: THREE.Object3D) => { if (skip.has(o)) return; const m = o as THREE.Mesh; if (m.isMesh) { const q = new THREE.Mesh(m.geometry.clone().applyMatrix4(inv.clone().multiply(m.matrixWorld)), m.material); q.geometry.morphAttributes = {}; q.name = `${j}__${n++}` + (m.material === any.headMat ? "_face" : ""); S.add(q); } o.children.forEach(walk); }; walk(grp); }
    premiumMeshes(S); await post(`${name}.glb`, await new GLTFExporter().parseAsync(S, { binary: true, maxTextureSize: 1024 }) as ArrayBuffer); out[name] = n;
  }
  for (const [key, ex, opts] of faces) { const F = 768, c = document.createElement("canvas"); c.width = c.height = F; const g = c.getContext("2d")!; drawFace(g, F, EXPRESSIONS[ex], opts ?? {});
    if (opts?.tears) for (const [x, k] of [[0.27, 0.0], [0.73, 0.05]]) { const y0 = 0.57, l = 0.27 + k; g.fillStyle = "rgba(120,200,255,0.92)"; g.strokeStyle = "rgba(255,255,255,0.9)"; g.lineWidth = 0.008 * F; g.beginPath(); g.moveTo((x - 0.022) * F, y0 * F); g.lineTo((x - 0.03) * F, (y0 + l) * F); g.arc(x * F, (y0 + l) * F, 0.03 * F, Math.PI, 0, true); g.lineTo((x + 0.022) * F, y0 * F); g.closePath(); g.fill(); g.beginPath(); g.moveTo((x - 0.01) * F, (y0 + 0.03) * F); g.lineTo((x - 0.013) * F, (y0 + l * 0.8) * F); g.stroke(); } const b: Blob = await new Promise((ok) => c.toBlob((x) => ok(x!), "image/png")); await fetch("/save?face_" + key + ".png", { method: "POST", body: b }); }
  return out;
};
