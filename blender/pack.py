"""Packs a bake for the PC kit: numbers as 16 bit steps from frame to frame (about a tenth of the size).  python blender/pack.py <bakedir> <outdir>"""
import json, sys, shutil, os, numpy as np
B, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); info = json.load(open(B + "/info.json")); F = info["frames"]; M = info["meshes"]; n = len(F)
D = [np.fromfile(f"{B}/f{f['f']}.f32", np.float32) for f in F]; Z = {}
def q16(name, a):                                                     # a: frames x points x k
    lo, hi = a.min((0, 1)), a.max((0, 1)); s = np.maximum(hi - lo, 1e-6) / 65535; u = np.round((a - lo) / s).astype(np.uint16); d = u.copy(); d[1:] -= u[:-1]; raw = d.transpose(2, 1, 0).tobytes()
    Z[name] = np.frombuffer(raw, np.uint8).reshape(-1, 2).T.copy(); Z[name + "_r"] = np.array([lo, s], np.float64); Z[name + "_s"] = np.array(a.shape)
W = np.stack([[D[k][s:s + 16].reshape(4, 4).T for s in f["m"]] for k, f in enumerate(F)]).astype(np.float32); Z["world"] = W; Z["vis"] = np.array([f["vis"] for f in F], np.uint8)
Z["cam"] = np.array([np.array(f["cam"]).reshape(4, 4).T for f in F]); Z["fov"] = np.array([f["fov"] for f in F]); Z["frames"] = np.array([f["f"] for f in F])
for i, m in enumerate(M):
    if m["inst"]:
        c = m["inst"]; A = np.stack([np.einsum("ij,njk->nik", W[k, i], D[k][f["inst"][str(i)]:][:16 * c].reshape(c, 4, 4).transpose(0, 2, 1)) if f["vis"][i] else np.zeros((c, 4, 4)) for k, f in enumerate(F)])
        if m["n"] == 21: q16(f"hair{i}", np.concatenate([A[:, :, :3, 3], A[:, :, :3, 1], A[:, :, :3, 2], np.linalg.norm(A[:, :, :3, 0], axis=2)[..., None]], 2))
        else: Z[f"inst{i}"] = A[:, :, :3].astype(np.float32); Z[f"base{i}"] = np.fromfile(f"{B}/base{i}.f32", np.float32).reshape(-1, 3); Z[f"ix{i}"] = np.fromfile(f"{B}/ix{i}.u32", np.uint32).reshape(-1, 3)
        Z[f"ic{i}"] = np.fromfile(f"{B}/ic{i}.f32", np.float32).reshape(c, 3)
    elif any(str(i) in f["pts"] for f in F[1:]):
        last = None; P = []
        for k, f in enumerate(F):
            if str(i) in f["pts"]: s = f["pts"][str(i)]; last = D[k][s:s + 3 * m["n"]].reshape(-1, 3)
            P.append(last if last is not None else np.zeros((m["n"], 3), np.float32))
        q16(f"pts{i}", np.stack(P))
np.savez_compressed(O + "/acting.npz", **Z); json.dump(M, open(O + "/meshes.json", "w")); shutil.copy(B + "/cast.glb", O + "/cast.glb"); print(n, "frames:", os.path.getsize(O + "/acting.npz") >> 20, "MB")
