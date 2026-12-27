"""Turns real human movement (GLB animations, for example the CC0 Universal Animation Library by Quaternius) into moves for our blocky people.
usage: python -I blender/mocap.py <out.npz> <a.glb> [b.glb ...]     Our people have no knees, elbows or waist, so what is kept is: how the chest and the head turn,
where each arm and leg points, how much a leg is drawn up, and how high the body is off the ground. 30 frames a second. Z up, facing -Y, their left is +X."""
import json, struct, sys, numpy as np
NM = {"hips": ("DEF-hips", "pelvis"), "neck": ("DEF-neck", "neck_01"), "head": ("DEF-head", "Head")}
for S, s in (("L", "l"), ("R", "r")):
    for k, a, b in (("arm", "DEF-upper_arm.", "upperarm_"), ("hand", "DEF-hand.", "hand_"), ("leg", "DEF-thigh.", "thigh_"), ("foot", "DEF-foot.", "foot_"), ("toe", "DEF-toe.", "ball_")): NM[k + S] = (a + S, b + s)
C = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
def load(path):
    b = open(path, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[20 + n + 8:]
    def acc(i):
        a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); assert a["componentType"] == 5126
        return np.frombuffer(B, np.float32, a["count"] * k, o).reshape(a["count"], k).astype(float)
    return J, acc
def mats(q, t, s):
    x, y, z, w = q.T; R = np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1).reshape(-1, 3, 3)
    M = np.tile(np.eye(4), (len(q), 1, 1)); M[:, :3, :3] = R * s[:, None]; M[:, :3, 3] = t; return M
def sample(T, X, tt, quat):
    i = np.clip(np.searchsorted(T, tt, "right") - 1, 0, max(0, len(T) - 2)); j = np.minimum(i + 1, len(T) - 1); u = np.clip((tt - T[i]) / np.maximum(T[j] - T[i], 1e-9), 0, 1)[:, None]; a, b = X[i], X[j]
    if quat: b = np.where((a * b).sum(1, keepdims=True) < 0, -b, b)
    r = a + (b - a) * u; return r / np.linalg.norm(r, axis=1, keepdims=True) if quat else r
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def main(out, files):
    Z = {}
    for path in files:
        J, acc = load(path); N = J["nodes"]; par = {c: i for i, n in enumerate(N) for c in n.get("children", [])}; idx = {n.get("name"): i for i, n in enumerate(N)}; J_ = {k: next(idx[a] for a in v if a in idx) for k, v in NM.items()}
        need = set()
        for i in J_.values():
            while i is not None: need.add(i); i = par.get(i)
        order = sorted(need, key=lambda i: (lambda f: f(f, i))(lambda f, i: 0 if i not in par else 1 + f(f, par[i]))); rest = None
        for A in sorted(J["animations"], key=lambda a: a["name"] != "A_TPose"):
            ch = {}; end = 0
            for c in A["channels"]:
                if c["target"]["node"] in need: s = A["samplers"][c["sampler"]]; T = acc(s["input"])[:, 0]; ch[(c["target"]["node"], c["target"]["path"])] = (T, acc(s["output"])); end = max(end, T[-1])
            n = max(1, round(end * 30)) + 1; tt = np.linspace(0, end, n); W = {}
            for i in order:
                nd = N[i]; g = lambda p, d: sample(*ch[(i, p)], tt, p == "rotation") if (i, p) in ch else np.tile(np.array(nd.get(p, d), float), (n, 1))
                if "matrix" in nd: L = np.tile(np.array(nd["matrix"], float).reshape(4, 4).T, (n, 1, 1))
                else: L = mats(g("rotation", [0, 0, 0, 1]), g("translation", [0, 0, 0]), g("scale", [1, 1, 1]))
                W[i] = W[par[i]] @ L if i in par else L
            P = {k: W[i][:, :3, 3] @ C.T for k, i in J_.items()}; Q = {k: C @ (lambda m: m / np.linalg.norm(m, axis=1, keepdims=True))(W[i][:, :3, :3]) for k, i in J_.items()}
            up = unit(P["neck"] - (P["legL"] + P["legR"]) / 2); x = unit(P["armL"] - P["armR"]); x = unit(x - up * (x * up).sum(1, keepdims=True)); y = np.cross(up, x); Tm = np.stack([x, y, up], -1)          # chest
            if rest is None: rest = Q["head"][0].copy(); L0 = np.linalg.norm(P["legL"][0] - P["footL"][0]); f0 = min(P["footL"][0, 2], P["footR"][0, 2]); t0 = min(P["toeL"][0, 2], P["toeR"][0, 2]); h0 = P["hips"][0, 2]
            Hw = Q["head"] @ rest.T; loc = lambda v: np.einsum("nji,nj->ni", Tm, v); o = {"T": Tm, "H": np.einsum("nji,njk->nik", Tm, Hw)}
            for S in "LR":
                o["a" + S] = unit(loc(P["hand" + S] - P["arm" + S])); lg = P["foot" + S] - P["leg" + S]; o["l" + S] = unit(lg); o["d" + S] = np.clip(1 - np.linalg.norm(lg, axis=1) / L0, 0, 1)
            o["air"] = np.maximum(0, np.minimum(np.minimum(P["footL"][:, 2], P["footR"][:, 2]) - f0, np.minimum(P["toeL"][:, 2], P["toeR"][:, 2]) - t0)) / h0 * 2; o["hip"] = (P["hips"] - P["hips"][0] * [1, 1, 0]) / h0 * 2; name = A["name"]
            for k, v in o.items(): Z[name + "/" + k] = v.astype(np.float32)
    np.savez_compressed(out, **Z); names = sorted({k.split("/")[0] for k in Z}); print(len(names), "moves"); [print(f"  {n:28s}{len(Z[n + '/T']):4d} frames") for n in names]
main(sys.argv[1], sys.argv[2:])
