"""Do the feet stand still? Reads a packed bake (pack.py) and finds, for every foot, when it is planted, where, and how far it slides or sinks.
usage: python blender/feet.py <packed dir>      steps(dir) gives the footprints for the snow: [(first frame, last frame, x, z, heading, side)]"""
import json, sys, numpy as np
def soles(d):
    Z = np.load(d + "/acting.npz"); M = json.load(open(d + "/meshes.json")); W = Z["world"]; F = Z["frames"]; low = [(W[:, i, 1, 3].min(), i) for i, m in enumerate(M) if m["geo"] == "BoxGeometry" and Z["vis"][0, i]]; ids = [i for _, i in sorted(low)[:2]]
    return W, F, sorted(ids, key=lambda i: W[0, i, 0, 3])
def steps(d, box=((-.51, .51), (-.05, .05), (-.69, .69)), eps=.045, rows=None):
    W, F, ids = soles(d); out = []; C = np.array([[x, y, z, 1] for x in box[0] for y in box[1] for z in box[2]])
    for side, i in enumerate(ids):
        P = np.einsum("fij,cj->fci", W[:, i].astype(float), C)[..., :3]; down = P[..., 1].min(1) < eps; f = 0
        while f < len(F):
            if not down[f]: f += 1; continue
            e = f
            while e + 1 < len(F) and down[e + 1]: e += 1
            slip = 0
            for k in range(f, e): c = P[k, :, 1].argmin(); c2 = P[k + 1, :, 1].argmin(); a = P[k + 1, c, [0, 2]] - P[k, c, [0, 2]]; b = P[k + 1, c2, [0, 2]] - P[k, c2, [0, 2]]; slip += min(np.hypot(*a), np.hypot(*b))      # the corner that carries him, heel then toe
            k = f + int(np.argmin(np.abs(P[f:e + 1, :, 1].max(1) - P[f:e + 1, :, 1].min(1)))); c = P[k].mean(0); h = W[k, i, :3, 2]; out.append((int(F[f]), int(F[e]), float(c[0]), float(c[2]), float(np.arctan2(h[0], h[2])), side))
            if rows is not None: rows.append((int(F[f]), int(F[e]), side, slip, float(P[f:e + 1, :, 1].min())))
            f = e + 1
    return sorted(out)
if __name__ == "__main__":
    rows = []; steps(sys.argv[1], rows=rows); print("foot  frames   slides  sinks"); [print(" LR"[s + 1], f"  {a:3d}-{b:3d}  {sl:.2f}   {-lo:.2f}") for a, b, s, sl, lo in sorted(rows)]
    bad = [r for r in rows if r[3] > .25 or r[4] < -.06]; print("OK" if not bad else f"{len(bad)} of {len(rows)} steps slide or sink"); sys.exit(bool(bad))
