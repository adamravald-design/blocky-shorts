#!/usr/bin/env python3
"""Bakes public/skies/cumulus.webp: a full-circle strip of real 3D cumulus clouds (0..64 degrees up), used by looks with sky.baked.
Each cloud is a heap of puffs with a flat base, roughened with billowy noise, lit by marching through it toward the sun.
R = sunlight, G = light from the sky around, B = opacity. The sun is baked at azimuth 0, elevation 32; the sky shader turns the strip
so it matches the look's own sun. usage: .venv/bin/python scripts/bake_sky.py [out.webp] [--small]"""
import sys, os, numpy as np
from multiprocessing import Pool
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from PIL import Image
SMALL = "--small" in sys.argv
OUT = next((a for a in sys.argv[1:] if not a.startswith("--")), "public/skies/cumulus.webp")
W, H, TOP = (2048, 364, 64.0) if SMALL else (6144, 1092, 64.0)
VOX = 120 if SMALL else 230
SUN = np.array([np.cos(np.radians(32)), np.sin(np.radians(32)), 0.0])

def worley(n, cells, seed):
    r = np.random.default_rng(seed); p = (np.stack(np.meshgrid(*[np.arange(cells)] * 3, indexing="ij"), -1).reshape(-1, 3) + r.random((cells ** 3, 3))) / cells
    g = np.stack(np.meshgrid(*[(np.arange(n) + .5) / n] * 3, indexing="ij"), -1).reshape(-1, 3)
    d = cKDTree(p, boxsize=1.0).query(g)[0] * cells
    return (1 - np.clip(d, 0, 1.1) / 1.1).reshape(n, n, n).astype(np.float32)
def noise():
    return 0.56 * worley(128, 5, 1) + 0.28 * worley(128, 11, 2) + 0.16 * worley(128, 23, 3)
NOISE = noise()
def nz(p, f): return map_coordinates(NOISE, [(p[..., k] * f % 1.0) * 128 for k in range(3)], order=1, mode="grid-wrap")
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

def cloud(a):
    """az centre (deg), base elevation (deg), half width (deg), height factor, seed -> its patch of the strip"""
    az, base, hw, tall, seed = a; r = np.random.default_rng(seed)
    R = 10.0; w = R * np.tan(np.radians(hw)); h = w * tall; dep = w * 0.62
    puffs = []
    # two to four towers of different heights, each a stack of puffs that get smaller toward the top, joined by low puffs
    towers = [(r.uniform(-0.62, 0.62), r.uniform(0.35, 1.0), r.uniform(0.16, 0.34)) for _ in range(int(r.integers(2, 5)))]
    towers[0] = (towers[0][0] * 0.5, 1.0, 0.36)
    for u0, top, wide in towers:
        for k in range(15):
            v = top * (k / 14) ** 0.9; rad = w * wide * (0.42 + 0.34 * r.random()) * (1 - 0.45 * v)
            puffs.append((r.uniform(-0.5, 0.5) * dep * (1 - 0.6 * v), v * h * 0.84 + rad * 0.2, (u0 + r.uniform(-1, 1) * wide * (1 - 0.55 * v)) * w * 0.85, rad))
    for k in range(20):
        u = r.uniform(-1, 1); rad = w * (0.07 + 0.11 * r.random()) * (1 - 0.4 * abs(u)); puffs.append((r.uniform(-0.6, 0.6) * dep, rad * 0.35, u * (w - rad), rad))
    lo = np.array([-dep * 1.1, -0.2 * w, -w * 1.25]); hi = np.array([dep * 1.1, h * 1.25, w * 1.25]); st = (hi - lo).max() / VOX
    n = np.ceil((hi - lo) / st).astype(int); ax = [lo[k] + (np.arange(n[k]) + .5) * st for k in range(3)]
    P = np.stack(np.meshgrid(*ax, indexing="ij"), -1).astype(np.float32)
    k = 20.0 / w; acc = np.zeros(P.shape[:3], np.float32)
    for x, y, z, rad in puffs:
        d = np.sqrt((P[..., 0] - x) ** 2 + (P[..., 1] - y) ** 2 + (P[..., 2] - z) ** 2) - rad; acc += np.exp(-np.clip(d * k, -30, 30))
    sdf = -np.log(acc + 1e-9) / k
    q = P + r.random(3) * 50
    b = nz(q, 0.42 / w) * 0.5 + nz(q, 1.1 / w) * 0.32 + nz(q, 2.6 / w) * 0.18
    sdf = sdf - w * 0.52 * (b - 0.40)
    sdf = np.maximum(sdf, (0.03 * w - P[..., 1]) * 0.5 - (b - .42) * 0.30 * w)          # flat, slightly ragged base
    den = (np.clip(-sdf / (w * 0.06), 0, 1) ** 1.4).astype(np.float32)
    # light: how much cloud stands between each voxel and the sun
    T = np.zeros_like(den); idx = np.stack(np.meshgrid(*[np.arange(m, dtype=np.float32) for m in den.shape], indexing="ij"), 0)
    # the cloud sits at azimuth az: turn the sun into the cloud's own frame (x = away from the viewer, z = to the side)
    ca, sa = np.cos(np.radians(az)), np.sin(np.radians(az)); s = np.array([SUN[0] * ca + SUN[2] * sa, SUN[1], -SUN[0] * sa + SUN[2] * ca])
    step = [1.5, 2.5, 4, 6, 9, 13, 18, 24]; at = 0
    for d in step:
        at += d; T += map_coordinates(den, [idx[k] + s[k] * at * VOX / 230 for k in range(3)], order=1, mode="constant") * d * VOX / 230
    f = 230 / VOX
    lit = 0.70 * np.exp(-T * f * 0.075) + 0.30 * np.exp(-T * f * 0.014)
    amb = np.clip(0.30 + 0.85 * P[..., 1] / h, 0, 1) * (0.55 + 0.45 * np.clip(1 + sdf / (w * 0.10), 0, 1)) + 0.25 * b
    # look at it: one ray per pixel of its patch
    px = W / 360; x0 = int((az - hw * 1.3) * px); x1 = int((az + hw * 1.3) * px)
    el1 = min(TOP, base + np.degrees(np.arctan(h * 1.3 / R)) + 1); y0 = int(H * (1 - el1 / TOP)); y1 = int(H * (1 - max(0, base - hw * 0.4) / TOP))
    A, E = np.meshgrid((np.arange(x0, x1) + .5) / px - az, TOP * (1 - (np.arange(y0, y1) + .5) / H)); A = np.radians(A); E = np.radians(E)
    dirv = np.stack([np.cos(E) * np.cos(A), np.sin(E), np.cos(E) * np.sin(A)], -1).astype(np.float32); by = R * np.tan(np.radians(base))
    N = int(n[0] * 1.15); ts = np.linspace(R - dep * 1.1, R + dep * 1.1, N); dt = (ts[1] - ts[0]) / st * f
    tr = np.ones(A.shape, np.float32); L = np.zeros_like(tr); G = np.zeros_like(tr)
    for t in ts:
        p = dirv * (t / dirv[..., 0:1]); c = [(p[..., 0] - R - lo[0]) / st - .5, (p[..., 1] - by - lo[1]) / st - .5, (p[..., 2] - lo[2]) / st - .5]
        d = map_coordinates(den, c, order=1, mode="constant"); a_ = 1 - np.exp(-d * dt * 0.16); g = tr * a_
        if g.max() > 1e-3:
            L += g * map_coordinates(lit, c, order=1, mode="nearest"); G += g * map_coordinates(amb, c, order=1, mode="nearest")
        tr *= 1 - a_
    return x0, y0, L, G, 1 - tr

def layout():
    r = np.random.default_rng(11); out = []
    az = 0.0
    while az < 356:                                          # a standing row of big heaps near the horizon ...
        hw = r.uniform(9, 19); out.append((az + hw, r.uniform(1.0, 5), hw, r.uniform(0.62, 1.0), int(r.integers(1e6)))); az += hw * r.uniform(1.55, 2.5)
    az = 8.0
    while az < 356:                                          # ... middle-sized ones above the gaps, small ones higher up
        hw = r.uniform(5, 11); out.append((az + hw, r.uniform(17, 29), hw, r.uniform(0.45, 0.7), int(r.integers(1e6)))); az += hw * r.uniform(2.6, 5)
    for _ in range(14): out.append((r.uniform(0, 360), r.uniform(33, 52), r.uniform(3, 7), r.uniform(0.35, 0.55), int(r.integers(1e6))))
    for _ in range(18): out.append((r.uniform(0, 360), r.uniform(0.3, 2.0), r.uniform(3, 6), r.uniform(0.4, 0.7), int(r.integers(1e6))))
    return out
if __name__ == "__main__":
    C = layout(); img = np.zeros((H, W, 3), np.float32)
    with Pool(3 if not SMALL else 4) as pool:
        res = pool.map(cloud, C, chunksize=1)
    for i in np.argsort([-c[1] for c in C]):                 # high (far) ones first
        x0, y0, L, G, A = res[i]; xs = np.arange(x0, x0 + L.shape[1]) % W; ys = slice(y0, y0 + L.shape[0]); k = 1 - A
        for ch, v in enumerate((L, G, A)): img[ys, xs, ch] = img[ys, xs, ch] * k + v
    a = np.maximum(img[..., 2:3], 1e-3); img[..., :2] = img[..., :2] / a          # straight (not multiplied) light values
    # carry the light values out past the cloud's edge, so filtering and compression never pull in the empty background there
    from scipy.ndimage import gaussian_filter
    w_ = np.clip(img[..., 2], 0, 1) ** 2; den = gaussian_filter(w_, 14, mode=("nearest", "wrap")) + 1e-6
    for ch in (0, 1): f_ = gaussian_filter(img[..., ch] * w_, 14, mode=("nearest", "wrap")) / den; k_ = np.clip(img[..., 2] * 4, 0, 1); img[..., ch] = img[..., ch] * k_ + f_ * (1 - k_)
    img[..., 2] = np.clip((img[..., 2] - 0.02) / 0.98, 0, 1)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(OUT, quality=95, method=4)
    L, G, A = [np.clip(img[..., k:k + 1], 0, 1) for k in range(3)]
    sky = np.linspace(0, 1, H)[:, None, None]; bg = np.array([70, 120, 205]) * (1 - sky) + np.array([190, 215, 240]) * sky
    col = np.array([120, 132, 160]) * (1 - G) + np.array([176, 188, 212]) * G; col = col * (1 - L) + np.array([255, 252, 244]) * L
    Image.fromarray((bg * (1 - A) + col * A).clip(0, 255).astype(np.uint8)).save("/tmp/claude-0/s/180805285172/scratchpad/look/sky_preview.jpg", quality=92)
    print(len(C), "clouds", OUT, os.path.getsize(OUT) // 1024, "kB")
