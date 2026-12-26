# ==== home: "Never Tell It Someone Is Missing" (script approved by the owner 2026-12-26; "the monster needs to look shit scary"). STAGE: the monster, then three opening pictures.
# World: a small snowed-in town at night at the edge of a black forest. Colour script: blue-black night, one warm light at a time.
SCENES["home"] = dict(set="nightField", setParams={"ground": {"dark": "#8c9cc0", "light": "#dfe8f8", "straw": "#c8d4ec", "strawCount": 0, "repeat": 9}, "houses": {"count": 0}}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 40})
def NIGHT(key, fog=0.008):
    """blue moonlit snow. Its own scene key: PREMIUM(scene, time) twice with the same time overwrites the first one"""
    SCENES[key] = dict(SCENES["home"], lookOverrides=PREMIUM_LOOK("inside", post={"exposure": 1.35, "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.9}, "grade": {"saturation": 1.12}}, lights={"hemi": {"sky": "#6f8cd8", "ground": "#39456e", "intensity": 0.95}, "key": {"color": "#a8c0ff", "intensity": 1.15, "from": [-0.6, 0.7, 0.25], "shadow": True}}, env={"intensity": 0.16, "ground": "#4a5a8a", "sun": {"color": "#a8c0ff", "gain": 3}}, fog={"color": "#1b2850", "density": fog}, sky={"top": "#060a1e", "horizon": "#24366c", "haze": "#30447e", "hazeHeight": 0.12, "cloudCover": 0.0, "baked": 0.0, "cumulus": 0.0, "cloudLight": "#1a2444", "cloudDark": "#0a1022"})); return key
D, DT = NIGHT("home@night"), NIGHT("home@town", 0.0075)
def LAMPL(x, y, z, light, reach, c="#ffb060", **kw): return {"type": "lamp", "pos": [x, y, z], "light": light, "reach": reach, "color": c, "flicker": 0.0, **kw}
def KNOCK(**kw): return {"type": "knocker", "size": 7, **kw}
def SKYN(moon=None, **kw): return {"type": "nightsky", **({"moon": moon} if moon else {}), **kw}
BODY = dict(body=[[0, 0, 15.5, -9]], hip=[[0, 0, 6, -15]], hands=[[[0, -9.5, 2.0, 2.5]], [[0, 9.5, 2.0, 2.5]]], grip=[[[0, 20, 20, 0, 0.28, 1.2, 0]], [[0, -20, 20, 0, 0.28, 1.2, 0]]])
FL = [LAMPL(3.5, 3.0, 9, 70, 26, "#f0e4dc"), LAMPL(-9, 17, 4, 120, 30, "#88a8ff"), LAMPL(9, 16, -8, 200, 30, "#88a8ff")]
# ---- the town: snow on everything, dark houses, lamps in the snow, the black forest behind
import random as _r
WDS = {"kind": "wood", "tile": 2.2}; SNOWC = "#e8f0fc"
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def LUMP(x, y, z, a, b, c, **kw): return P("ball", [x, y, z], [a, b, c], SNOWC, detail=4, rough=0.9, **kw)
def ROOMY(B, w, d, h, wall, wx=0.26, wy=3.9, ww=2.7, wh=2.7, r=4.6):
    """the front of a house with a real hole for the window and a warm room behind it, so that somebody can stand there"""
    x0, a, b, z = -w / 2, w * wx - ww / 2, w * wx + ww / 2, d / 2 - 0.2; W_ = "#d8a060"
    P4 = lambda u0, u1, v0, v1: B((u0 + u1) / 2, (v0 + v1) / 2, z, [u1 - u0, v1 - v0, 0.4], wall, tex=WDS)
    return [B(0, h / 2, -r / 2, [w, h, d - r], wall, tex=WDS), P4(x0, a, 0, h), P4(b, w / 2, 0, h), P4(a, b, 0, wy - wh / 2), P4(a, b, wy + wh / 2, h)] + [B(s * (w / 2 - 0.2), h / 2, d / 2 - r / 2, [0.4, h, r], wall, tex=WDS, noCollide=True) for s in (-1, 1)] + [B(0, h / 2, d / 2 - r + 0.1, [w - 0.8, h, 0.2], W_, tex=WDS, glow=0.12), B(0, h - 0.1, d / 2 - r / 2, [w - 0.8, 0.2, r - 0.4], "#8a6040")]
def COTTAGE(x, z, w=11, d=9, h=7.2, yaw=0, wall="#6a5648", roof="#eef4fe", seed=1, lit=(1, 0), door="#7a2a24", open_=False, hole=False):
    """a wooden house under heavy snow: planks, posts, a door with a step and a lantern, two windows with crossbars, icicles, chimney. lit = the window right of the door, the window upstairs"""
    q = _rot(x, z, yaw); rr = _r.Random(seed); B = lambda lx, y, lz, sz, c, **k: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], sz, c, rotY=yaw, **k); BL = lambda lx, y, lz, a, b, c, **k: LUMP(q(lx, lz)[0], y, q(lx, lz)[1], a, b, c, rotY=yaw, **k)
    it = [*([B(0, 0.5, 0, [w + 0.5, 1.0, d + 0.5], "#6c6a72", tex={"kind": "stone", "tile": 2.0})] if not hole else [B(0, 0.5, d / 2 + 0.03, [w + 0.5, 1.0, 0.44], "#6c6a72", tex={"kind": "stone", "tile": 2.0}), *[B(s * (w / 2 + 0.03), 0.5, 0, [0.44, 1.0, d], "#6c6a72", tex={"kind": "stone", "tile": 2.0}) for s in (-1, 1)]]), *([B(0, h / 2, 0, [w, h, d], wall, tex=WDS)] if not hole else ROOMY(B, w, d, h, wall))] + [B(sx * w / 2, h / 2, sz * d / 2, [0.5, h, 0.5], "#3c2c24", tex=WDS) for sx in (-1, 1) for sz in (-1, 1)]
    def win(lx, wy, on, ww=2.1, wh=2.1):
        g_ = dict(glow=0.95) if on else dict(rough=0.15)
        return [B(lx + sx * (ww / 2 + 0.12), wy, d / 2 + 0.1, [0.26, wh + 0.5, 0.26], "#cfc6b8") for sx in (-1, 1)] + [B(lx, wy + sy * (wh / 2 + 0.12), d / 2 + 0.1, [ww, 0.26, 0.26], "#cfc6b8") for sy in (-1, 1)] + [B(lx, wy, d / 2 + 0.12, [ww, wh, 0.1], "#ffc470" if on else "#0c1220", name="PANE", **g_), B(lx, wy, d / 2 + 0.2, [0.14, wh, 0.1], "#cfc6b8"), B(lx, wy, d / 2 + 0.2, [ww, 0.14, 0.1], "#cfc6b8"), B(lx, wy - wh / 2 - 0.34, d / 2 + 0.3, [ww + 0.9, 0.24, 0.6], "#8a8078"), BL(lx, wy - wh / 2 - 0.2, d / 2 + 0.34, ww / 2 + 0.36, 0.17, 0.3)] + [B(lx + s * (ww / 2 + 0.75), wy, d / 2 + 0.08, [0.8, wh + 0.4, 0.14], door, tex=WDS) for s in (-1, 1)]
    if not open_: it += [B(-w * 0.2, 2.7, d / 2 + 0.06, [2.9, 4.6, 0.24], "#cfc6b8"), B(-w * 0.2, 2.6, d / 2 + 0.16, [2.3, 4.2, 0.2], door, tex=WDS), B(-w * 0.2 + 0.8, 2.5, d / 2 + 0.32, [0.2, 0.2, 0.2], GILT, metal=0.9, rough=0.3)] + [B(-w * 0.2, yy, d / 2 + 0.28, [1.6, 0.12, 0.06], "#4c1814") for yy in (1.4, 3.6)]
    it += [B(-w * 0.2, 0.3, d / 2 + 1.0, [3.6, 0.6, 1.8], "#77757e", tex={"kind": "stone", "tile": 1.6}), BL(-w * 0.2 - 1.2, 0.62, d / 2 + 1.1, 0.9, 0.2, 0.7)]
    if not hole: it += win(w * 0.26, 3.9, lit[0], 2.7, 2.7)
    else: it += [dict(i) for i in win(w * 0.26, 3.9, 1, 2.7, 2.7) if i.get('name') != 'PANE']
    it += win(0, h + d * 0.27, lit[1], 1.5, 1.5)
    it += GABLE(x, h, z, w, d, yaw, roof, wall, over=1.1, tex={"kind": "grit", "tile": 5, "strength": 0.3}, fascia="#3c2c24")
    if hole: it = [j for i in it for j in ([dict(i, pos=[*[round(v, 3) for v in (q(s * (w / 2 - 0.2), 0)[0],)], i["pos"][1], round(q(s * (w / 2 - 0.2), 0)[1], 3)], size=[0.4, *i["size"][1:]]) for s in (-1, 1)] if i.get("rotX") == 45 and i["size"][1] == i["size"][2] else [i])]    # only the two gable ends: the loft is empty, so nothing hangs down into the room
    cx, cz = q(w * 0.3, -d * 0.22); it += [P("box", [cx, h + d * 0.42, cz], [1.5, d * 0.7, 1.5], "#5e5a62", rotY=yaw, tex={"kind": "stone", "tile": 1.3}), LUMP(cx, h + d * 0.78, cz, 0.95, 0.35, 0.95)]
    e = d / 2 + 1.1; it += [P("cyl", [*(lambda a: (a[0], h - 0.05 - L_ / 2, a[1]))(q(lx, e - 0.1))], [0.09, L_, 0.0], "#cfe4ff", rotY=yaw, rough=0.08, segments=6, flat=True) for lx, L_ in [(-w / 2 + 0.3 + k * 0.52 + rr.uniform(-.15, .15), rr.uniform(0.25, 1.1)) for k in range(int(w / 0.52))]]
    return it
def FIR(x, z, s=1.0, seed=1):
    """a black spruce heavy with snow"""
    rr = _r.Random(seed); it = [P("cyl", [x, 2.2 * s, z], [0.4 * s, 4.4 * s, 0.6 * s], "#1e1714")]
    for k in range(6):
        y = (3.2 + k * 2.0) * s; rad = (3.7 - k * 0.55) * s; it += [P("cyl", [x, y + 1.3 * s, z], [0.12 * s, 3.0 * s, rad], "#101c20", segments=9, flat=True, rotY=rr.uniform(0, 40)), P("cyl", [x, y + 1.62 * s, z], [0.1 * s, 2.5 * s, rad * 0.78], "#8fa4c8", segments=9, flat=True, rotY=rr.uniform(0, 40))]
    return SOFT(it)
def FOREST(seed=2, keep=lambda x, z: True): rr = _r.Random(seed); pts = [(rr.uniform(-75, 75), rr.uniform(-85, -30)) for _ in range(46)]; return [i for k, (x, z) in enumerate(pts) if keep(x, z) for i in FIR(x, z, rr.uniform(1.0, 2.1), k)]
def DRIFTS(seed=3, n=26, area=(-34, 34, -22, 26), avoid=()):
    rr = _r.Random(seed); it = []
    while len(it) < n:
        x, z = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3])
        if any(a <= x <= b and c <= z <= d_ for a, b, c, d_ in avoid): continue
        it.append(LUMP(x, -0.25, z, rr.uniform(2, 5), rr.uniform(0.5, 1.2), rr.uniform(1.6, 3.4), rotY=rr.uniform(0, 180), thru=True))
    return SOFT(it)
def SNOWING(n=150, box=(-16, 16, 0, 26, -8, 18), seed=5, T_=240):
    rr = _r.Random(seed); o = []
    for k in range(n):
        x, y, z = rr.uniform(*box[0:2]), rr.uniform(*box[2:4]), rr.uniform(*box[4:6]); v = rr.uniform(0.045, 0.08) * T_
        o.append(P("ball", [x, y, z], [rr.uniform(0.04, 0.085)] * 3, "#f4f8ff", detail=1, glow=0.35, noShadow=True, noCollide=True, soft=True, anim={"f0": 0, "f1": T_, "ease": "linear", "from": {"pos": [0, v / 2, 0]}, "to": {"pos": [rr.uniform(-2, 2), -v / 2, 0]}}))
    return o
# ---- the town: one winding lane from our house up to the church, houses well apart with their gables to the lane, gardens and firs between them
HILLS = ((6, -30, -112, 150, 56, 92),)
def HILLY(x, z): return max([cy + ry * math.sqrt(max(0, 1 - ((x - cx) / rx) ** 2 - ((z - cz) / rz) ** 2)) for cx, cy, cz, rx, ry, rz in HILLS] + [0])
def LIFT(items, y): return [dict(i, pos=[i["pos"][0], round(i["pos"][1] + y, 3), i["pos"][2]]) for i in items]
LANE_ = ((10, 20), (10, 6), (10, -8), (4, -22), (-7, -36), (-10, -50), (-1, -64), (10, -78), (9, -92), (4, -104))
def LANE(u):
    """the middle of the lane, u = 0 (our house) .. 9 (the church)"""
    k = min(int(u), 8); f = u - k; p = [LANE_[max(0, min(9, k + d_))] for d_ in (-1, 0, 1, 2)]; return tuple(0.5 * (2 * p[1][a] + (p[2][a] - p[0][a]) * f + (2 * p[0][a] - 5 * p[1][a] + 4 * p[2][a] - p[3][a]) * f * f + (3 * p[1][a] - p[0][a] - 3 * p[2][a] + p[3][a]) * f ** 3) for a in (0, 1))
def CHALET(x, z, y=0, w=8.5, d=10, h=6, yaw=0, wall="#8a3f34", door="#2c4a5e", lit=(1, 1, 0), seed=1):
    """a small house with its pointed gable to the front, thick round snow on the roof, a porch, a chimney; the front looks along +z"""
    q = _rot(x, z, yaw); rr = _r.Random(seed); at_ = lambda a, b: [round(v, 3) for v in q(a, b)]
    B = lambda a, yy, b, sz, c, **k: P("box", [at_(a, b)[0], yy, at_(a, b)[1]], sz, c, rotY=yaw, **k); BL = lambda a, yy, b, sz, **k: P("ball", [at_(a, b)[0], yy, at_(a, b)[1]], sz, SNOWC, detail=3, rough=0.9, rotY=yaw, **k)
    T_ = "#efe6d8"; it = [B(0, -1.2, 0, [w + 0.5, 4.0, d + 0.5], "#6c6a72", tex={"kind": "stone", "tile": 2.0}), B(0, h / 2 + 0.4, 0, [w, h, d], wall, tex=WDS)] + [B(s * w / 2, h / 2 + 0.4, d / 2, [0.45, h, 0.45], T_) for s in (-1, 1)]
    r = w / 2 + 1.0; top = h + 0.4
    it += [P("box", [at_(0, 0)[0], top, at_(0, 0)[1]], [d - 0.1, w / math.sqrt(2), w / math.sqrt(2)], wall, tex=WDS, rotY=yaw + 90, rotX=45, order="YXZ")]
    for s in (-1, 1):
        a, b = at_(s * r / 2, 0); it += [P("box", [a, top + r / 2 + 0.1, b], [d + 2.0, 0.4, r * math.sqrt(2)], "#4a342a", rotY=yaw + 90, rotX=s * 45, order="YXZ")]
        a, b = at_(s * (r / 2 + 0.3), 0); it += [P("box", [a, top + r / 2 + 0.55, b], [d + 2.3, 0.75, r * math.sqrt(2) + 0.3], SNOWC, rough=0.9, rotY=yaw + 90, rotX=s * 45, order="YXZ")]
        it += [BL(s * (r + 0.15), top + 0.15, 0, [0.62, 0.5, d / 2 + 1.25])]
        a, b = at_(s * r / 2, d / 2 + 1.05); it += [P("box", [a, top + r / 2 - 0.05, b], [0.22, 0.6, r * math.sqrt(2)], T_, rotY=yaw + 90, rotX=s * 45, order="YXZ")]
    it += [BL(0, top + r + 0.5, 0, [0.75, 0.5, d / 2 + 1.25])]
    def win(a, wy, on, s_, sh=True): return [B(a, wy, d / 2 + 0.06, [s_ + 0.5, s_ + 0.6, 0.2], T_), B(a, wy, d / 2 + 0.15, [s_, s_ + 0.1, 0.14], "#ffc470" if on else "#0c1220", **(dict(glow=0.95) if on else dict(rough=0.15))), B(a, wy, d / 2 + 0.25, [0.13, s_, 0.06], T_), B(a, wy, d / 2 + 0.25, [s_, 0.13, 0.06], T_), BL(a, wy - s_ / 2 - 0.25, d / 2 + 0.3, [s_ / 2 + 0.45, 0.2, 0.35])] + ([B(a + e * (s_ / 2 + 0.62), wy, d / 2 + 0.08, [0.62, s_ + 0.4, 0.14], door, tex=WDS) for e in (-1, 1)] if sh else [])
    m = rr.choice((-1, 1)); it += win(m * w * 0.23, 3.5, lit[0], 2.3) + win(0, top + 1.5, lit[1], 1.8, False)
    dx = -m * w * 0.24; it += [B(dx, 2.6, d / 2 + 0.08, [2.4, 4.6, 0.2], T_), B(dx, 2.5, d / 2 + 0.18, [1.9, 4.2, 0.2], door, tex=WDS), B(dx, 0.4, d / 2 + 1.0, [3.0, 0.7, 1.8], "#77757e"), B(dx, 5.1, d / 2 + 0.9, [3.0, 0.2, 1.9], "#4a342a"), BL(dx, 5.3, d / 2 + 0.9, [1.6, 0.42, 1.05])]
    it += [B(m * w * 0.25, top + r * 0.75 + 1.0, -d * 0.2, [1.3, r * 0.9 + 1.6, 1.3], "#7a4a40", tex={"kind": "stone", "tile": 1.2}), BL(m * w * 0.25, top + r * 1.2 + 1.9, -d * 0.2, [0.95, 0.4, 0.95])]
    it += [BL(s * rr.uniform(w * 0.55, w * 0.75), 0.2, d / 2 + rr.uniform(0.5, 2.5), [rr.uniform(1.2, 1.9), rr.uniform(0.9, 1.4), rr.uniform(1.1, 1.6)]) for s in (-1, 1)]
    return LIFT(it, y)
SMOKE_AT = []
def CHIMNEYS(n=7):
    """smoke from the nearest chimneys of the town"""
    seen = list(dict.fromkeys(SMOKE_AT)); near = sorted(seen, key=lambda p: abs(p[0]) - p[2])[:n]; return [STEAM([x, y, z], 6, 0.9, "#8c9cc8", 0.3, 1.4, 6.0) for x, y, z in near]
def PICKET(x0, z0, x1, z1):
    n = max(2, int(math.hypot(x1 - x0, z1 - z0) / 1.1)); a = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); L = math.hypot(x1 - x0, z1 - z0); y0, y1 = HILLY(x0, z0), HILLY(x1, z1); o = []
    for k in range(n + 1): f = k / n; x, z = x0 + (x1 - x0) * f, z0 + (z1 - z0) * f; o += [P("box", [x, HILLY(x, z) + 0.9, z], [0.42, 2.0, 0.16], "#e6e2da", rotY=a), P("ball", [x, HILLY(x, z) + 1.95, z], [0.3, 0.16, 0.2], SNOWC, detail=2)]
    return o + [P("box", [(x0 + x1) / 2, (y0 + y1) / 2 + v, (z0 + z1) / 2], [L, 0.2, 0.12], "#cfcac0", rotY=a, rotZ=math.degrees(math.atan2(y1 - y0, L)), order="YXZ") for v in (0.7, 1.4)]
def CLOCK(x, z, y, lit=True):
    q = _rot(x, z, 14); f = lambda a, b, yy: [q(a, b)[0], yy, q(a, b)[1]]; B = lambda a, yy, b, sz, c, **k: P("box", f(a, b, yy), sz, c, rotY=14, **k)
    it = [B(0, 11, 0, [7, 30, 7], "#5e5a66", tex={"kind": "stone", "tile": 2.2}), B(0, 26.4, 0, [8.2, 1.0, 8.2], "#3c3a46"), P("cyl", f(0, 0, 32), [0.0, 10.5, 6.6], "#e8f0fe", segments=4, rotY=59, flat=True), P("ball", f(0, 0, 37.6), [0.5] * 3, GILT, metal=0.9, rough=0.3)]
    it += [P("cyl", f(0, 3.6, 21.6), [2.9, 0.3, 2.9], "#3c3a46", rotX=90, rotY=14, segments=32), P("cyl", f(0, 3.72, 21.6), [2.5, 0.3, 2.5], "#ffe2a0", rotX=90, rotY=14, segments=32, **(dict(glow=0.9) if lit else {}))] + [B(0, 22.4, 3.95, [0.28, 1.7, 0.1], "#1a1822"), B(0.5, 21.5, 3.95, [1.3, 0.28, 0.1], "#1a1822")] + [B(0, yy, 3.55, [1.3, 2.6, 0.2], "#ffc470", glow=0.8) for yy in (8, 14)]
    return LIFT(it, y)
HOUSE_C = ("#d0503c", "#e0a048", "#5a86bc", "#6a9a6c", "#e0d0ac", "#b87050", "#8a72b0")
def BIGTOWN(night=True, out=None, seed=11):
    """about thirty houses along the lane and out to the sides. out(y): the frame when the lights at that height go dark"""
    rr = _r.Random(seed); it = [P("ball", [a, b, c], [d_, e, f_], "#dfe8f8", detail=7, rough=0.95, noCollide=True) for a, b, c, d_, e, f_ in HILLS]; G_ = (lambda q, y: GOINGOUT(q, out(y))) if out else (lambda q, y: q)
    for k in range(100): x, z = LANE(k * 0.09); it += [P("ball", [x, HILLY(x, z) - 0.1, z], [3.1, 0.24, 2.2], "#a9b8d8", detail=3, rough=0.7)] if k > 3 else []      # the trodden lane
    pts, lamps = [], []
    for u, s, off in ((3.05, -1, 19), (2.7, 1, 13), (3.75, 1, 14), (3.9, -1, 13), (4.75, 1, 13), (5.0, -1, 14), (5.8, 1, 14), (6.0, -1, 13), (6.9, 1, 13), (7.1, -1, 14)):
        (x, z), (x2, z2) = LANE(u), LANE(u + 0.05); L = math.hypot(x2 - x, z2 - z); nx, nz = -(z2 - z) / L * s, (x2 - x) / L * s; pts.append((x + nx * off, z + nz * off, max(-52, min(52, math.degrees(math.atan2(-nx, -nz)) * 0.62 if abs(math.degrees(math.atan2(-nx, -nz))) < 120 else 40 * -nx))))
    pts += [(x, z, max(-38, min(38, -x * 0.5))) for x, z in ((-44, -6), (46, -8), (-34, -26), (38, -30), (-42, -48), (37, -52), (-54, -28), (60, -26), (-36, -70), (44, -74), (-62, -8), (66, -2), (-60, -62), (64, -56), (-30, -90), (40, -96), (-56, -88), (68, -84))]
    for n, (x, z, a) in enumerate(pts):
        y = HILLY(x, z) - 0.2; w = rr.choice((8, 8.8, 9.6)); h = rr.choice((5.4, 6, 7)); far = y > 30
        it += G_(CHALET(x, z, y, w=w, d=rr.uniform(9, 11), h=h, yaw=a + rr.uniform(-6, 6), wall=HOUSE_C[(n * 3) % 7], door=("#2c4a5e", "#7a2a24", "#3a5a44", "#5e2c4a")[n % 4], lit=(night and rr.random() < 0.85, night and rr.random() < 0.6), seed=n), y)
        if n % 2 == 0: SMOKE_AT.append((x + 1, y + h + w * 0.75 + 3.0, z - 2))
        for k in range(2): bx, bz = x + rr.choice((-1, 1)) * rr.uniform(8.5, 11), z + rr.uniform(-6, 5); it += LIFT(FIR(bx, bz, rr.uniform(0.7, 1.25), n * 3 + k), HILLY(bx, bz) - 0.4) if min(math.hypot(bx - X, bz - Z) for X, Z, _ in pts) > 7.5 and min(math.hypot(bx - LANE(u / 4)[0], bz - LANE(u / 4)[1]) for u in range(36)) > 5 else []
    for k, u in enumerate((2.3, 3.2, 4.1, 5.0, 5.9, 6.8, 7.7)):
        (x, z), (x2, z2) = LANE(u), LANE(u + 0.05); L = math.hypot(x2 - x, z2 - z); s = 1 if k % 2 else -1; x, z = x - (z2 - z) / L * 4.4 * s, z + (x2 - x) / L * 4.4 * s; y = HILLY(x, z); it += G_(LIFT(LAMP_POST(x, z, night) + [P("ball", [x, 7.1, z], [0.75, 0.3, 0.75], SNOWC, detail=2)], y), y)
        pass
    for u, s in ((2.35, 1), (3.3, -1), (4.3, 1), (5.4, -1)):
        q = [];
        for v in (u, u + 0.42): (x, z), (x2, z2) = LANE(v), LANE(v + 0.05); L = math.hypot(x2 - x, z2 - z); q += [x - (z2 - z) / L * 5.6 * s, z + (x2 - x) / L * 5.6 * s]
        it += PICKET(*q)
    cx, cz = 5, -112; it += G_(CLOCK(cx, cz, HILLY(cx, cz) - 1, night) + CHALET(cx + 9, cz - 2, HILLY(cx, cz) - 0.6, w=11, d=16, h=8, yaw=8, wall="#b8a88a", lit=(night, night), seed=3), 60)
    t = [(s * rr.uniform(26, 120), rr.uniform(-150, -104)) for s in (-1, 1) for _ in range(20)] + [(s * rr.uniform(78, 125), rr.uniform(-100, 10)) for s in (-1, 1) for _ in range(14)]
    return it + [i for k, (x, z) in enumerate(t) for i in LIFT(FIR(x, z, rr.uniform(1.1, 2.0), k), HILLY(x, z) - 0.8)]
def SNOWMAN(x, z, s=1.0, yaw=0):
    q = _rot(x, z, yaw); B = lambda a, y, b, sz, c, **k: P("ball", [q(a * s, b * s)[0], y * s, q(a * s, b * s)[1]], [v * s for v in sz], c, detail=4, rough=0.9, rotY=yaw, **k)
    return [B(0, 1.1, 0, [1.35, 1.25, 1.35], SNOWC), B(0, 2.85, 0, [1.0, 0.95, 1.0], SNOWC), B(0, 4.2, 0, [0.72, 0.7, 0.72], SNOWC), B(0, 4.15, 0.95, [0.1, 0.1, 0.42], "#e8782a")] + [B(e * 0.26, 4.42, 0.62, [0.1, 0.12, 0.08], "#14141a") for e in (-1, 1)] + [B(0, y, 0.95 + 0.1 * (y < 3), [0.1, 0.1, 0.08], "#14141a") for y in (2.6, 3.1)] \
        + [P("cyl", [x, 3.62 * s, z], [0.82 * s, 0.34 * s], "#c8342c"), P("cyl", [x, 4.78 * s, z], [0.95 * s, 0.12 * s], "#22242c"), P("cyl", [x, 5.2 * s, z], [0.58 * s, 0.8 * s], "#22242c")]
def WOODPILE(x, z, n=6):
    return [P("cyl", [x, 0.42 + 0.72 * r, z + 0.84 * (k + 0.5 * r)], [0.42, 3.2], ("#7a4c2c", "#8a5a34", "#6a4026")[(k + r) % 3], rotZ=90) for r in range(3) for k in range(n - r)] + [P("ball", [x, 2.35, z + 0.84 * (n - 1) / 2], [1.8, 0.4, 0.42 * n - 0.6], SNOWC, detail=3, rough=0.9)]
def GARDEN(night=True):
    """the gardens in front of the lane: rolling drifts, bushes under snow, a snowman, a woodpile, a sled left out"""
    rr = _r.Random(21); o = []
    for k in range(64):
        x, z = -34 + 70 * ((k * 0.754878) % 1), 21 + 32 * ((k * 0.569840 + 0.3) % 1)
        if abs(x - (10 + 5 * ((z - 20) / 46) ** 2)) < 6.0 or math.hypot(x + 3.4, z - 31) < 4 or math.hypot(x + 12, z - 29) < 4 or math.hypot(x - 0.6, z - 38) < 4: continue
        o += [P("ball", [x, -0.15, z], [rr.uniform(3.2, 5.4), rr.uniform(0.75, 1.35), rr.uniform(1.8, 3.0)], "#d4def2", detail=5, rough=0.95, rotY=rr.uniform(-25, 25))]
        if k % 3 == 0:                                    # a round bush, green low down, with lumps of snow lying on it
            for e, r in ((-1.25, 1.15), (0, 1.5), (1.2, 1.05)): o += [P("ball", [x + e, 0.75 + 0.3 * r, z], [r, r, r], "#2f5240", detail=3), P("ball", [x + e, 0.95 + 0.75 * r, z - 0.05], [r * 0.93, r * 0.62, r * 0.93], SNOWC, detail=4, rough=0.9)]
    return o + LIFT(SNOWMAN(-3.4, 31, 0.95, 20), 0.5) + LIFT(WOODPILE(-12, 27), 0.3) + SLED2(0.6, 38, 35)
FLAMPS = ((-8.5, 36), (19.4, 31))
def FOREGROUND(night=True):
    """what lies in front of our house in the widest views: the lane goes on towards us between fences, lamps and firs"""
    it = [P("ball", [10 + 5 * (k / 24) ** 2 + 1.2 * math.sin(k * 0.4), -0.1, 20 + 1.9 * k], [3.3, 0.24, 2.3], "#a9b8d8", detail=4, rough=0.7) for k in range(25)]
    for s, z0, z1 in ((-1, 25, 36), (1, 34, 50)): it += PICKET(10.5 + s * 6.2, z0, 12.5 + s * 6.6, z1)
    it += [i for k, (x, z, s) in enumerate(((-13, 34, 1.0), (-19, 44, 1.35), (-16, 27, 0.8), (27, 33, 0.9), (32, 45, 1.2), (-27, 36, 1.3), (-7.5, 51, 0.55))) for i in FIR(x, z, s, k + 5)]
    for x, z in FLAMPS: it += LAMP_POST(x, z, night) + [P("ball", [x, 7.1, z], [0.75, 0.3, 0.75], SNOWC, detail=2)]
    it += GARDEN(night)
    return SOFT(it + [P("ball", [x + 0.9 * (k % 2), 0.04, z], [0.75, 0.05, 1.0], "#7c8cb8", detail=3) for x, z0 in ((-9, 20),) for k in range(9) for z in (z0 + 3.4 * k,)])
LANEGLOW = lambda **k: [LAMPL(LANE(u)[0], HILLY(*LANE(u)) + 9, LANE(u)[1], 330, 30, "#ffab5c", **k) for u in (2.8, 4.4, 6.2)] + [LAMPL(-46, 9, 4, 200, 26, "#ffab5c", **k), LAMPL(47, 9, 4, 200, 26, "#ffab5c", **k)] + [LAMPL(x, 5.4, z + 0.6, 95, 20, "#ffab5c", **k) for x, z in FLAMPS]
def GOINGOUT(items, f): f = round(f); return [j for i in items for j in ([dict(i, show=[-999, f]), {**{k: v for k, v in i.items() if k not in ("glow", "noShadow")}, "color": "#10141f", "rough": 0.2, "show": [f, 9999]}] if i.get("glow", 0) > 0.4 else [i])]
WALLS = ("#8a4038", "#4a6a90", "#5c4a40", "#4c5648", "#6a4a40", "#4a5262", "#5e5644")
def STREET(hole=True, lit=(1, 0), near=True):
    it = COTTAGE(0, 0, hole=hole, lit=lit, seed=1)
    for k, (x, z, yaw, w) in enumerate(((-21, -5, 14, 10), (24, -7, -16, 10))): it += COTTAGE(x, z, w=w, yaw=yaw, wall=WALLS[k % 5], seed=k + 4, lit=((0, 1), (1, 0))[k], door=("#2c4a5e", "#5e5a2a", "#5e2c4a", "#2a5e48")[k % 4])
    return it + SOFT(LAMP_POST(9.6, 9.5, True)) + DRIFTS(avoid=((-9, 9, -8, 26), (3, 17, -8, 28)))
NIGHTAIR = [SKYN([-60, 150, -420, 34], count=500)]
def TOWN(*extra, hole=True, lit=(1, 0), night=True): return NIGHTAIR + [{**props(STREET(hole, lit)), "still": True}, {**props(BIGTOWN(night)), "still": True}, props(SNOWING()), LAMPL(9.6, 6.0, 9.5, 46, 17, "#ffc888")] + ([LAMPL(2.9, 6.0, 3.4, 60, 10, "#ffb050"), LAMPL(2.9, 3.6, 5.6, 14, 7, "#ffb050")] if hole else []) + list(extra)
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
# ==== THE WHOLE STORY (storyboard 2026-12-26)
WPAPER = dict(tex={"kind": "fabric", "tile": 1.2}); IN_ = "#7a4a34"
def GLASSROOM(*extra):
    """our dark front room, seen towards the window"""
    return NIGHTAIR + [props([P("box", [-7.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [9.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [1.0, 1.0, 3], [9, 3.0, 0.5], IN_, **WPAPER), P("box", [1.0, 13.2, 3], [9, 5.2, 0.5], IN_, **WPAPER), P("box", [1.0, 2.55, 3.4], [8.6, 0.4, 1.2], "#5a524a"), P("box", [0, 0.1, 8], [24, 0.2, 10], "#6a4a34", tex=WDS)] + [P("box", [x, 6.5, 3.3], [0.5, 7.8, 0.4], "#d8cfc0") for x in (-3.0, 5.0)] + [P("box", [1.0, 10.5, 3.3], [8.5, 0.5, 0.4], "#d8cfc0")] + SNOWING(60, (-4, 6, 0, 14, -1, 2.6)) + FOREST()),
        LAMPL(-9, 14, 0, 160, 26, "#7f9fff"), LAMPL(9, 12, -6, 160, 26, "#7f9fff")] + list(extra)

import re as _re
_norm = lambda t: _re.sub(r"[^a-z']", "", t.lower()); _WS = [_norm(x["w"]) for x in W]; _POS = [0]
def I(phrase, k=0):
    """index of a phrase's first word, searched forward from the last hit (the script order); +k words"""
    q = [_norm(t) for t in phrase.split()]
    for i in range(_POS[0], len(_WS)):
        if _WS[i:i + len(q)] == q: _POS[0] = i; return i + k
    raise SystemExit("not in the script: " + phrase)
def FRW(i): return fr(i) if i < len(W) else round(W[-1]["end"] * 30)
SHOTLIST = []
def SHOT(id, phrase, scene, actors, camera, vfx=(), **kw):
    """starts on the first word of `phrase`; actors with carried vfx -1 hang on the first knocker"""
    vfx = list(vfx); kn = next((k for k, v in enumerate(vfx) if v["type"] == "knocker"), None); a = SHOTLIST[-1][1]
    actors = [dict(x, carried=dict(x["carried"], vfx=kn)) if x.get("carried") else x for x in actors]
    S(id, a, scene, actors, camera, vfx=vfx, dress=False, **kw)
def CUT(phrase, k=0):
    """the next shot begins on this phrase; returns the first word's index"""
    i = I(phrase, k); at(i); SHOTLIST.append((phrase, i)); return i
def LENTO(phrase, k=0):
    p = _POS[0]; n = I(phrase, k); _POS[0] = p; return FRW(n) - FRW(SHOTLIST[-1][1])
def F_(phrase, k=0):
    """local frame of a word inside the shot being written"""
    p = _POS[0]; n = I(phrase, k); _POS[0] = p; return fr(n) - fr(SHOTLIST[-1][1])
def CM(p0, t0, p1=None, t1=None, fov=NORMAL, ease="easeInOutSine", **kw): return path([(p0, t0), (p1 or p0, t1 or t0)], fov, ease=ease, **kw)
def WHO(n, x, z, yaw=0, face="neutralTalk", clips=(), faces=(), **kw):
    a = CHAR(n, x, z, yaw, face, (), clips=[AT(c, f) for c, f in clips], talk=None, **({"blink": False} | kw)); return FACES(a, (0, face), *faces) if faces else a
def K_(x, z, yaw=0, face="neutralTalk", clips=(), faces=(), **kw): return WHO("kit", x, z, yaw, face, clips, faces, **kw)
def HANG(n, face="scream", clips=(("floatPanic", -9),), yaw=0, at=(0, -1.15, 3.55), grip=4.1, on=None, **kw): return WHO(n, 0, 0, yaw, face, clips, contactShadow=0, carried={"vfx": -1, "part": "mouth", "at": list(at), "grip": grip, **({"on": on} if on else {})}, **kw)
def RIDE(n, x, z, face="laugh", clips=(("cheerLoop", 0),), y=2.6, yaw=0, **kw): return WHO(n, 0, 0, yaw, face, clips, contactShadow=0, carried={"vfx": -1, "part": "back", "at": [x, y, z], "grip": 1.6}, **kw)
def MON(h, l=(6, 0, 0), m=0.1, p=0.04, h2=None, l2=None, m2=None, p2=None, T=60, t0=0, g=(0, -4), big=0, yaw=0, by=4.3, bz=-6.5, hip=(0, -3.0, -13), hands=None, grip=None, **kw):
    """him, standing or drifting from one pose to another: h = centre of the face, l = pitch, yaw, roll; the body follows behind the head"""
    r_ = lambda q, dx, dy, dz: [round(q[0] + dx * math.cos(math.radians(yaw)) + dz * math.sin(math.radians(yaw)), 3), round(q[1] + dy, 3), round(q[2] - dx * math.sin(math.radians(yaw)) + dz * math.cos(math.radians(yaw)), 3)]
    h2 = h2 or h; l2 = l2 or l; m2 = m if m2 is None else m2; p2 = p if p2 is None else p2; ks = lambda a, b: [[-60, *a], [t0, *a], [t0 + T, *b]]; lk = lambda q: (q[0], q[1] + yaw, q[2])
    H = [[*r_(h, s * 5.6, 0, -1.2)] for s in (-1, 1)]; hands = hands or [[[0, a[0], 1.7, a[2]]] for a in H]; grip = grip or [[[0, yaw + s * -14, 24, 0, 0.3, 1.2, 0]] for s in (-1, 1)]
    return KNOCK(**({"head": ks(h, h2), "look": ks(lk(l), lk(l2)), "mouth": ks((m,), (m2,)), "pupil": ks((p,), (p2,)), "gaze": [[0, *g]], "big": [[0, big]], "body": ks(r_(h, 0, by, bz), r_(h2, 0, by, bz)), "hip": ks(r_(h, *hip), r_(h2, *hip)), "hands": hands, "grip": grip} | kw))
KIND = dict(p=0.9, big=0.85, m=0.05, lid=[[0, 0.24]], g=(0, -4), eyeglow=0.12)
def WALKER(p0, p1, T, hy=9.0, hz=-13.5, N=30, side=4.6, lift=2.6, l=(10, 0, 0), m=0.1, p=0.04, by=3.6, bz=-6.5, g=(0, -4), big=0, bob=0.5, t0=0, **kw):
    """him walking on his hands from p0 to p1 (x, z) in T frames: a hand stays where it stands until it is lifted; the head bobs with the steps"""
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]; D_ = math.hypot(dx, dz); ux, uz = dx / D_, dz / D_; yaw = math.degrees(math.atan2(dx, dz)); X = lambda f, a, s, y: [round(f, 1), round(p0[0] + ux * (D_ * (f - t0) / T + a) + uz * s, 3), round(y, 3), round(p0[1] + uz * (D_ * (f - t0) / T + a) - ux * s, 3)]
    fs = list(range(-30, int(T + t0) + 40, 6)); wv = lambda f, k=0: math.sin(2 * math.pi * (f / N) + k); st = D_ / T * N; H = []
    for s, ph in ((-1, 0.0), (1, 0.5)):
        ks = []
        for k in range(-2, int((T + t0) / N) + 3):
            f0 = (k + ph) * N; a = X(f0, 2.4 + st * 0.35, s * side, 1.6)[1:]; b = X(f0 + N, 2.4 + st * 0.35, s * side, 1.6)[1:]; ks += [[f0, *a], [f0 + N * 0.6, *a], [f0 + N * 0.8, (a[0] + b[0]) / 2, 1.6 + lift, (a[2] + b[2]) / 2]]
        H.append(ks)
    return KNOCK(**({"head": [X(f, 0, 0.35 * wv(f), hy + bob * wv(f * 2)) for f in fs], "look": [[f, l[0] + 2 * wv(f * 2, 1), yaw + l[1] + 2 * wv(f), l[2] + 3 * wv(f, 1)] for f in fs], "mouth": [[0, m]], "pupil": [[0, p]], "gaze": [[0, *g]], "big": [[0, big]], "body": [X(f, bz, 0.5 * wv(f, 0.8), hy + by + 0.4 * wv(f * 2, 0.7)) for f in fs], "hip": [X(f, hz, 0.7 * wv(f, 1.6), 3.6) for f in fs], "hands": H,
        "grip": [[[0, yaw + 10, 22, 0, 0.3, 1.2, 0]], [[0, yaw - 10, 22, 0, 0.3, 1.2, 0]]]} | kw))
WDI = {"kind": "grit", "tile": 1.6, "strength": 0.4}; WDF = {"kind": "wood", "tile": 6}
FAR = lambda x0, x1, z0, z1, n=16, seed=6: [i for k in range(n) for i in FIR(x0 + (x1 - x0) * ((k * 0.618) % 1), z0 + (z1 - z0) * ((k * 0.381) % 1), 1.3 + 0.12 * (k % 5), k + seed)]
# ---- small things
WARM, COLD = "#ffb878", "#88a8ff"
def RING(p, r=8, w=90, c="#7f9fff"): return [LAMPL(p[0] - r, p[1] + 5, p[2] - 4, w, r * 3, c), LAMPL(p[0] + r, p[1] + 4, p[2] - 5, w, r * 3, c)]
def CHAIR(x, z, yaw=0, c="#a06c3e"): q = _rot(x, z, yaw); B = lambda a, y, b, sz, col=c: P("box", [q(a, b)[0], y, q(a, b)[1]], sz, col, rotY=yaw, tex=WDI, noCollide=True); return [B(0, 0.17, 0.1, [1.9, 0.12, 1.7])] + [B(a, 0.07, b, [0.2, 0.14, 0.2]) for a in (-.8, .8) for b in (-.6, .8)] + [B(a, 2.1, -1.32, [0.2, 3.9, 0.2]) for a in (-.8, .8)] + [B(0, y, -1.32, [1.6, 0.42, 0.14]) for y in (1.7, 2.7, 3.7)]   # seat just under a sitter (thighs at 0.5), back behind his back
def LOWER(items, d=0.32): return [{**i, "pos": [i["pos"][0], round(i["pos"][1] - (d if i["pos"][1] > 2.4 else d / 2 if i.get("size", [0, 0])[1] == 2.5 else 0), 3), i["pos"][2]], **({"size": [i["size"][0], 2.5 - d, *i["size"][2:]]} if i.get("size", [0, 0])[1] == 2.5 else {})} for i in items]   # a table one can rest one's hands on
def PLATE(x, y, z, food=True, s=1.0, c="#f2efe8", **k): return SOFT([TURN([x, y, z], [[0, 0], [0.4 * s, 0], [0.72 * s, 0.1 * s], [0.7 * s, 0.13 * s], [0.4 * s, 0.05 * s], [0, 0.05 * s]], c, rough=0.25, **k)] + ([P("ball", [x - 0.16 * s, y + 0.14 * s, z], [0.3 * s, 0.16 * s, 0.24 * s], "#b06a34", detail=3), P("ball", [x + 0.24 * s, y + 0.12 * s, z + 0.1 * s], [0.16 * s, 0.13 * s, 0.16 * s], "#5a9a3a", detail=2), P("ball", [x + 0.16 * s, y + 0.12 * s, z - 0.2 * s], [0.15 * s, 0.12 * s, 0.15 * s], "#e88a2a", detail=2)] if food else []))
def COOKIE(x, y, z, s=0.3): return SOFT([P("ball", [x, y, z], [s, s * 0.34, s], "#c98a48", detail=3, tex={"kind": "grit", "tile": 0.4, "strength": 0.4})] + [P("ball", [x + s * a, y + s * 0.28, z + s * b], [s * 0.15] * 3, "#3a1c10", detail=2) for a, b in ((-.4, .2), (.3, .4), (.1, -.4), (.5, -.15))])
def HAT(x, y, z, **k): return SOFT([P("cyl", [x, y, z], [0.67, 0.42, 0.67], "#f8f4ec", segments=28, **k)] + [P("ball", [round(x + 0.36 * math.cos(i * 0.9), 3), y + 0.44, round(z + 0.36 * math.sin(i * 0.9), 3)], [0.33] * 3, "#f8f4ec", detail=3, **k) for i in range(7)])
def LANTERN(x, y, z, s=1.0, on=True): return SOFT([P("box", [x, y + 0.5 * s, z], [0.5 * s, 0.7 * s, 0.5 * s], "#ffd080", glow=1.5 if on else 0.05, noShadow=True), P("box", [x, y + 0.1 * s, z], [0.7 * s, 0.14 * s, 0.7 * s], "#2a2a30"), P("cyl", [x, y + 1.0 * s, z], [0.1 * s, 0.3 * s, 0.5 * s], "#2a2a30", segments=4, rotY=45)] + [P("box", [x + a * s, y + 0.5 * s, z + b * s], [0.07 * s, 0.8 * s, 0.07 * s], "#2a2a30") for a in (-.27, .27) for b in (-.27, .27)])
def PAPERS(n, c, f0=0, seed=3, size=(0.8, 0.02, 0.55), spread=5.0, fall=7, T=70, cols=("#f6f0e0", "#ffffff", "#f0d8c0")):
    """letters or homework in the air, each turning on its own way down"""
    rr = _r.Random(seed); return SOFT([P("box", [c[0] + rr.uniform(-1, 1), c[1] + rr.uniform(-1, 1), c[2] + rr.uniform(-1, 1)], list(size), rr.choice(cols), rotY=rr.uniform(0, 180), rotX=rr.uniform(-60, 60), anim={"f0": f0 - rr.randint(4, 30), "f1": f0 + T, "ease": "linear", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [rr.uniform(-spread, spread), -rr.uniform(0.3, 1) * fall, rr.uniform(-spread * .5, spread * .7)], "rot": [rr.uniform(-300, 300), rr.uniform(-200, 200), 0]}}) for _ in range(n)])
def TEAR(x, y, z, f=0, T=40): return P("ball", [x, y, z], [0.055, 0.085, 0.04], "#cfe8ff", detail=3, rough=0.05, glow=0.25, noCollide=True, show=[f, 9999], anim={"f0": f, "f1": f + T, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -0.5, 0.02]}})
def PARROT(x, y, z, s=1.0, yaw=0):
    q = _rot(x, z, yaw); B = lambda a, h_, b, r_, c, **k: P("ball", [q(a * s, b * s)[0], y + h_ * s, q(a * s, b * s)[1]], [v * s for v in r_], c, rotY=yaw, detail=4, **k)
    return SOFT([B(0, 0.75, 0, (0.42, 0.72, 0.42), "#2fae4a"), B(0, 1.55, 0.08, (0.4, 0.4, 0.4), "#e23a2a"), B(0, 1.44, 0.46, (0.15, 0.2, 0.2), "#f2b83a"), B(0, 1.28, 0.42, (0.11, 0.1, 0.13), "#c8862a"), B(-0.4, 0.75, -0.05, (0.14, 0.6, 0.32), "#2a6ae0"), B(0.4, 0.75, -0.05, (0.14, 0.6, 0.32), "#2a6ae0"), B(0, 0.1, -0.35, (0.16, 0.75, 0.12), "#f2c83a", rotX=20)]
        + [B(a, 1.66, 0.38, (0.12, 0.12, 0.08), "#ffffff") for a in (-.2, .2)] + [B(a, 1.66, 0.45, (0.055, 0.055, 0.04), "#101014") for a in (-.2, .2)] + [B(a, 2.0, -0.05, (0.06, 0.2, 0.06), "#f2c83a") for a in (-.1, 0, .1)])
def CAT(x, y, z, s=1.0, yaw=0, c="#d88a3a", kitten=True):
    """a cat with a kitten hanging from its mouth"""
    q = _rot(x, z, yaw); B = lambda sh, a, h_, b, sz, col, **k: P(sh, [q(a * s, b * s)[0], y + h_ * s, q(a * s, b * s)[1]], [v * s for v in sz], col, rotY=yaw, **({"detail": 4} if sh == "ball" else {}), **k); it = []
    def one(ox, oy, oz, k, col, legs=True):
        b = lambda sh, a, h_, d, sz, cc, **kw: B(sh, ox + a * k, oy + h_ * k, oz + d * k, [v * k for v in sz], cc, **kw)
        o = [b("ball", 0, 0.95, 0, (0.36, 0.38, 0.8), col), b("ball", 0, 1.45, 0.85, (0.42, 0.38, 0.38), col), b("ball", 0, 1.33, 1.2, (0.17, 0.12, 0.1), "#fff4e4"), b("ball", 0, 1.4, 1.29, (0.05, 0.04, 0.03), "#d86a6a")] + [b("cyl", a, 1.86, 0.8, (0.0, 0.34, 0.17), col, segments=4) for a in (-.24, .24)] + [b("ball", a, 1.52, 1.17, (0.08, 0.1, 0.05), "#1a1a14") for a in (-.17, .17)] + [b("ball", 0, 1.3 + 0.22 * j, -0.8 - 0.1 * math.sin(j), (0.1, 0.2, 0.1), col) for j in range(4)]
        return o + [b("cyl", a, 0.35, d, (0.1, 0.8, 0.1), col) for a in (-.2, .2) for d in (-.5, .5)]
    it = one(0, 0, 0, 1, c)
    if kitten: it += one(0, 0.62, 1.42, 0.46, "#f0e4d0")
    return SOFT(it)
def SCARF(x, y, z, L=2.6, w=0.62, yaw=0, c="#d8261e", lean=0.0):
    """Dad's red scarf hanging down: real cloth that moves, two white stripes and a fringe at its end"""
    q = _rot(x, z, yaw); o = [P("flag", [x, y, z], [L, w], c, rotZ=-90 + lean, rotY=yaw, seed=2, knit=True)]
    return SOFT(o)
def SLED2(x, z, yaw=0): return SOFT(SLED(x, z, yaw))
def SHAKE(fs, a=0.5): return [{"f0": f, "f1": f + 8, "ampDeg": [a, a * 0.6], "mode": "alt", "decay": 0.72} for f in fs]
def KEYSH(fs, d=0.2): return [[-9, 0, 0, 0, 0, 0, 0]] + [k for f in fs for k in ([f - 1, 0, 0, 0, 0, 0, 0], [f + 1, 0, 0, d, 0, 0, 0], [f + 4, 0, 0, -d * 0.3, 0, 0, 0], [f + 7, 0, 0, 0, 0, 0, 0])]
def DOORLEAF(x, z, c, w=3.6, h=6.6, s=1, hole=False):
    """a plank door seen from inside: cross boards, iron hinges, a brass handle with a keyhole under it; the hinges are at x - w/2"""
    return SOFT([P("box", [x - w / 2 + w / 5 * (k + 0.5), h / 2 + 0.1, z], [w / 5, h, 0.3], c, tex=WDI) for k in range(5)] + [P("box", [x - w / 2 + w / 5 * k, h / 2 + 0.1, z + 0.14 * s], [0.05, h, 0.06], "#241410") for k in range(1, 5)] + [P("box", [x, y, z + 0.2 * s], [w - 0.3, 0.55, 0.14], c, tex=WDI) for y in (1.4, 5.4)] + [P("box", [x - w / 2 + 0.6, y, z + 0.3 * s], [1.2, 0.16, 0.06], "#2a2a30", metal=0.6, rough=0.5) for y in (1.4, 5.4)] + [P("box", [x + w / 2 - 0.5, 3.1, z + 0.18 * s], [0.42, 0.95, 0.08], "#b8862f", metal=0.8, rough=0.35), P("ball", [x + w / 2 - 0.5, 2.85, z + 0.23 * s], [0.07, 0.11, 0.04], "#080608", detail=3)])
def HANDLE(x, z, f=None, w=3.6, s=1, deg=-42, T=14):
    a = {} if f is None else {"anim": {"f0": f, "f1": f + T, "ease": "in", "from": {"rot": [0, 0, 0]}, "to": {"rot": [0, 0, deg]}, "about": [x + w / 2 - 0.5, 3.3, z + 0.4 * s]}}; hx = x + w / 2 - 0.5
    return SOFT([P("cyl", [hx, 3.3, z + 0.36 * s], [0.11, 0.3, 0.11], "#d8a83a", rotX=90, metal=0.9, rough=0.25), P("box", [hx - 0.42, 3.3, z + 0.5 * s], [1.0, 0.17, 0.15], "#d8a83a", metal=0.9, rough=0.25, **a), P("ball", [hx - 0.95, 3.3, z + 0.5 * s], [0.13, 0.13, 0.12], "#d8a83a", metal=0.9, rough=0.25, detail=3, **a)])
def SWING_(items, f, T=16, deg=-104, about=(0, 0, 0)): return [dict(i, anim={"f0": f, "f1": f + T, "ease": "inOut", "from": {"rot": [0, 0, 0]}, "to": {"rot": [0, deg, 0]}, "about": list(about)}) for i in items]
def WALLHOLE(x0, x1, h, z, dx, dw, dh, c, tex=None, t=0.5):
    tx = {"tex": tex or {"kind": "fabric", "tile": 1.2}}; a, b = dx - dw / 2, dx + dw / 2; return [P("box", [(x0 + a) / 2, h / 2, z], [a - x0, h, t], c, **tx), P("box", [(b + x1) / 2, h / 2, z], [x1 - b, h, t], c, **tx), P("box", [dx, (h + dh) / 2, z], [dw, h - dh, t], c, **tx)]
def FRAME_(dx, dw, dh, z, c="#d8cfc0"): return SOFT([P("box", [dx + s * (dw / 2 + 0.2), dh / 2, z], [0.45, dh + 0.4, 0.24], c) for s in (-1, 1)] + [P("box", [dx, dh + 0.22, z], [dw + 0.9, 0.45, 0.24], c)])
def PICTURE(x, y, z, w=1.6, h=1.3, art=("#88b8d8", "#5a8a4a"), yaw=0): q = _rot(x, z, yaw); B = lambda a, b, d, sz, c, **k: P("box", [q(a, d)[0], y + b, q(a, d)[1]], sz, c, rotY=yaw, **k); return SOFT([B(0, 0, 0, [w, h, 0.12], "#a8762a", metal=0.5, rough=0.4), B(0, h * 0.14, 0.06, [w - 0.3, h * 0.55, 0.05], art[0]), B(0, -h * 0.27, 0.06, [w - 0.3, h * 0.28, 0.05], art[1])])
# ---- our house, inside: door in the back wall (x -4), the table to the right, the fire in the wall behind the camera
DX, DZ, HZ = -4.0, -6.0, 10.0
def TABLESET(x=5.0, z=-0.5, plates=(1, 1, 1), dadfood=False, dadchair=True, chair2=True, cx=5.3):
    it = SOFT([P("box", [x, 2.62, z], [6.6, 0.26, 3.2], "#b07a48", tex=WDI), P("box", [x, 2.77, z], [6.9, 0.05, 1.3], "#b8342c", tex={"kind": "fabric", "tile": 0.6})] + [P("box", [x + a, 1.25, z + b], [0.36, 2.5, 0.36], "#8e5c34", tex=WDI) for a, b in ((-3.25, -1.2), (3.25, -1.2), (-3.1, 1.2), (2.3, 1.2))] + [P("cyl", [x - 0.1, 3.15, z - 0.2], [0.13, 0.7], "#f4ead0"), P("ball", [x - 0.1, 3.64, z - 0.2], [0.08, 0.17, 0.08], "#ffc860", glow=2.0, detail=3, noShadow=True)])
    ch = CHAIR(x - 1.9, z - 3.3, 0) + (CHAIR(x + 2.0, z - 3.3, 0) if chair2 else []) + (CHAIR(x + cx, z + 1.2, -80, "#9a5a2c") if dadchair else [])
    for on, (px, pz), food in zip(plates, ((x - 1.9, z - 0.95), (x + 2.0, z - 0.95), (x + 2.6, z + 0.75)), (True, True, dadfood)): it += PLATE(px, 2.8, pz, food) if on else []
    return LOWER([i for i in it if i not in ch]) + ch
def HOMEIN(open_=None, plates=(1, 1, 1), dadchair=True, dadfood=False, handle=None, door=True, back=False, dark=False, knock=None, table=True, chair2=True, cx=5.3):
    """walls all round, so that the camera can stand at the door and see the faces of those who look at it"""
    WL, WD2 = "#8a9a78", "#a8744a"; it = WALLHOLE(-12, 12, 11, DZ, DX, 3.8, 6.8, WL) + [P("box", [s * 12, 5.5, 2], [0.5, 11, 16.6], WL, tex={"kind": "fabric", "tile": 1.2}) for s in (-1, 1)] + [P("box", [0, 5.5, HZ], [24.5, 11, 0.5], WL, tex={"kind": "fabric", "tile": 1.2}), P("box", [0, 0.05, 2], [24, 0.12, 16.4], "#a87448", tex=WDF), P("box", [0, 11.1, 2], [24.5, 0.3, 16.6], "#7a5a40", tex=WDF)] + SOFT([P("box", [x, 10.7, 2], [0.5, 0.6, 16.4], "#5a3a24", tex=WDI) for x in (-8, -2.6, 2.8, 8.2)])
    it += SOFT([P("box", [(-12 - 5.9) / 2, 1.2, DZ + 0.32], [6.1, 2.4, 0.16], WD2, tex=WDI), P("box", [(12 - 2.1) / 2, 1.2, DZ + 0.32], [14.1, 2.4, 0.16], WD2, tex=WDI), P("box", [0, 1.2, HZ - 0.32], [24, 2.4, 0.16], WD2, tex=WDI)] + [P("box", [s * 11.7, 1.2, 2], [0.16, 2.4, 16], WD2, tex=WDI) for s in (-1, 1)])
    it += FRAME_(DX, 3.8, 6.8, DZ + 0.3) + SOFT([P("box", [DX, 0.14, DZ + 1.9], [3.6, 0.08, 2.0], "#8a3a34", tex={"kind": "fabric", "tile": 0.5})])
    it += SOFT([P("box", [-9.2, 5.2, DZ + 0.36], [3.2, 0.2, 0.3], "#6a4426")] + [P("cyl", [-10.2 + k * 1.0, 5.0, DZ + 0.6], [0.06, 0.4], "#c8a03a", rotX=90, metal=0.8) for k in range(3)]) + SOFT([P("box", [-10.2, 3.7, DZ + 0.62], [1.1, 2.6, 0.4], "#e8a030", tex={"kind": "fabric", "tile": 0.5}), P("box", [-9.2, 4.0, DZ + 0.6], [0.9, 2.0, 0.4], "#1c1c22", tex={"kind": "fabric", "tile": 0.5})])
    it += SOFT([P("box", [3.6, 6.2, DZ + 0.3], [3.0, 2.8, 0.1], "#101a34", rough=0.1), P("box", [3.6, 6.2, DZ + 0.4], [0.16, 2.8, 0.1], "#d8cfc0"), P("box", [3.6, 6.2, DZ + 0.4], [3.0, 0.16, 0.1], "#d8cfc0")] + [P("box", [3.6 + s * 1.6, 6.2, DZ + 0.42], [0.24, 3.2, 0.2], "#d8cfc0") for s in (-1, 1)] + [P("box", [3.6, 6.2 + s * 1.5, DZ + 0.42], [3.4, 0.24, 0.2], "#d8cfc0") for s in (-1, 1)] + [P("box", [3.6 + s * 1.95, 6.0, DZ + 0.55], [0.9, 3.9, 0.2], "#a83a34", tex={"kind": "fabric", "tile": 0.6}) for s in (-1, 1)])
    it += PICTURE(8.6, 6.4, DZ + 0.36, 2.0, 1.6) + PICTURE(-8.6, 7.6, DZ + 0.36, 1.3, 1.6, ("#e8c88a", "#a85a3a"))
    # the fire in the front wall: seen when the camera looks from the door
    it += SOFT([P("box", [s * 2.2 + 3, 2.2, HZ - 0.7], [1.0, 4.4, 1.2], "#8a8078", tex={"kind": "stone", "tile": 1.2}) for s in (-1, 1)] + [P("box", [3, 4.6, HZ - 0.8], [6.2, 0.5, 1.6], "#6a4426", tex=WDI), P("box", [3, 7.9, HZ - 0.5], [4.4, 6.2, 0.8], "#8a8078", tex={"kind": "stone", "tile": 1.2}), P("box", [3, 2.1, HZ - 0.3], [3.6, 4.2, 0.2], "#140c0a")] + [P("cyl", [3 + a, 0.5, HZ - 0.8], [0.22, 2.4], "#3a2418", rotZ=90, rotY=b) for a, b in ((0, 12), (0.2, -20))] + ([] if dark else [P("ball", [3 + a, 1.1 + b, HZ - 0.7], [0.4, 0.7, 0.2], "#ff9030", glow=1.6, detail=3, flicker=0.3, noShadow=True) for a, b in ((-.5, 0), (.1, .25), (.6, 0))]))
    it += PICTURE(-5.5, 6.2, HZ - 0.36, 2.2, 1.8, yaw=180) + PICTURE(-8.6, 5.6, HZ - 0.36, 1.4, 1.7, ("#c86a5a", "#e8c89a"), yaw=180) + SOFT([P("box", [-7, 3.0, HZ - 1.0], [4.6, 0.2, 1.4], "#6a4426", tex=WDI)] + [P("box", [-7 + a, 1.5, HZ - 1.0], [0.2, 3.0, 1.3], "#6a4426", tex=WDI) for a in (-2.2, 2.2)] + [P("cyl", [-7.6, 3.7, HZ - 1.0], [0.34, 1.1, 0.24], "#4a7a9a"), P("ball", [-7.6, 4.6, HZ - 1.0], [0.6, 0.5, 0.6], "#4a8a3a", detail=3)])
    if back: it += SOFT([P("box", [(-14 + DX - 1.9) / 2, 4.3, DZ - 0.4], [DX - 1.9 + 14, 8.6, 0.3], "#6a5648", tex=WDI), P("box", [(14 + DX + 1.9) / 2, 4.3, DZ - 0.4], [14 - DX - 1.9, 8.6, 0.3], "#6a5648", tex=WDI), P("box", [DX, 9.0, DZ - 0.4], [3.8, 4.4, 0.3], "#6a5648", tex=WDI), P("box", [0, 9.6, DZ - 1.6], [28, 0.5, 3.4], "#eef4fe", rotX=-28), P("box", [DX, -0.17, DZ - 2.0], [4.6, 0.5, 2.6], "#77757e", tex={"kind": "stone", "tile": 1.6})] + [P("cyl", [-12 + k * 0.62, 8.35 - 0.2 * (k % 4), DZ - 2.9], [0.09, 0.5 + 0.4 * (k % 4), 0.0], "#cfe4ff", segments=6, flat=True) for k in range(40)]) + FRAME_(DX, 3.8, 6.8, DZ - 0.62) + SOFT([P("box", [3.6, 5.6, DZ - 0.6], [2.8, 2.8, 0.1], "#ffc470" if not dark else "#101a2c", glow=0 if dark else 0.7), P("box", [3.6, 5.6, DZ - 0.7], [0.16, 2.8, 0.1], "#cfc6b8"), P("box", [3.6, 5.6, DZ - 0.7], [2.8, 0.16, 0.1], "#cfc6b8")]) + SOFT([TEXT3D(DX + 2.9, 5.2, DZ - 0.62, "7", 1.0, 1.2, "#f0c860", 180, 0.1, glow=0.4, name="NUM")])
    if table: it += TABLESET(plates=plates, dadchair=dadchair, dadfood=dadfood, chair2=chair2, cx=cx)
    leaf = DOORLEAF(DX, DZ, "#8a3228") + HANDLE(DX, DZ, handle); out = [props(it)]
    if door is True and open_ is None: out.append({"type": "mover", "items": leaf, "keys": KEYSH(knock or [], 0.24)})
    elif open_ is not None: out.append(props(SWING_(leaf, *open_, about=(DX - 1.8, 0, DZ)) if open_[0] > -50 else SWING_(leaf, -20, 1, -104, (DX - 1.8, 0, DZ))))
    return out
def OUTSIDE(*extra): return NIGHTAIR + [props(SNOWING(70, (-12, 6, 0, 16, -22, -7)) + [i for k, (x, z) in enumerate([(-16, -34), (-9, -40), (-2, -36), (5, -42), (12, -35), (-22, -44), (18, -45), (-5, -52)]) for i in FIR(x, z, 1.3 + 0.1 * (k % 4), k)] + DRIFTS(5, 14, (-20, 14, -30, -9)))] + list(extra)
FIRE = LAMPL(3, 2.6, 7.6, 90, 18, "#ff9a4a"); TLAMP = LAMPL(5, 6.4, 0.4, 70, 15, "#ffc080")
HLIGHT = [FIRE, TLAMP, LAMPL(-3, 8.5, 2, 60, 18, "#ffb070")]
# ---- other people's doors
def VEST(wall, door, dress=(), knock=(), keyhole=False, floor="#a87448"):
    it = WALLHOLE(-9, 9, 16, -4, 0, 3.8, 6.8, wall) + [P("box", [s * 8.8, 8, 3], [0.5, 16, 14.5], wall, tex={"kind": "fabric", "tile": 1.2}) for s in (-1, 1)] + [P("box", [0, 0.05, 3], [18, 0.12, 14.4], floor, tex=WDF)] + FRAME_(0, 3.8, 6.8, -3.7) + SOFT([P("box", [s * 5.5, 0.4, -3.68], [6.8, 0.8, 0.14], "#d8cfc0") for s in (-1, 1)] + [P("box", [0, 0.14, -1.6], [3.8, 0.08, 2.4], "#6a5a8a", tex={"kind": "fabric", "tile": 0.5})])
    leaf = DOORLEAF(0, -4, door) + HANDLE(0, -4) + ([P("ball", [1.3, 2.85, -3.75], [0.09, 0.13, 0.05], "#ffe27a", glow=2.4, detail=3, noCollide=True)] if keyhole else [])
    return [props(it + list(dress)), {"type": "mover", "items": leaf, "keys": KEYSH(knock, 0.24)}]
# ---- the woods
def WOODS(seed=4, n=46, gap=5.5, z0=-60, z1=12, fog=True, x1=30, far=1.0, still=True):
    rr = _r.Random(seed); it = []; k = 0
    while k < n:
        x, z = rr.uniform(-x1, x1), rr.uniform(z0, z1)
        if abs(x) < gap + 1.5: continue
        it += FIR(x, z, rr.uniform(1.1, 2.0) * far, k + seed); k += 1
    return NIGHTAIR + [{**props(it + DRIFTS(seed, 22, (-x1 * 0.7, x1 * 0.7, z0 * 0.6, z1), avoid=((-3, 3, -60, 30),))), "still": True}, props(SNOWING(110, (-12, 12, 0, 20, -14, 9)))] + ([{"type": "groundfog", "area": [-24, -40, 24, 4], "count": 26, "size": 9, "opacity": 0.16, "color": "#8fa4d8", "y": 4.6}] if fog else [])
# ---- the place where everybody is: a hollow under the biggest tree in the forest
def DEN(cookies=True, big=1.0, bench=True):
    rr = _r.Random(8); it = [P("box", [0, 9 * big, -21 * big], [60, 30 * big, 1], "#4a3424"), P("box", [0, 19 * big, -6 * big], [60, 1, 34 * big], "#3a281c"), P("box", [-22, 9 * big, -6 * big], [1, 30 * big, 34 * big], "#4a3424"), P("box", [22, 9 * big, -6 * big], [1, 30 * big, 34 * big], "#4a3424"), P("box", [0, 0.02, -8 * (big - 1)], [44, 0.12, 34 + 16 * (big - 1)], "#8a6446", tex={"kind": "grit", "tile": 5, "strength": 0.7}), P("box", [0, 0.1, 0.5], [21, 0.08, 9], "#8a3a3a", tex={"kind": "fabric", "tile": 0.7}), P("box", [0, 0.13, 0.5], [19.4, 0.06, 7.6], "#c88a4a", tex={"kind": "fabric", "tile": 0.7})]
    for k in range(64):
        a = math.radians(-14 + 208 * k / 63); R_ = 17 + rr.uniform(-1.2, 1.6); y = rr.uniform(0, 14); it.append(P("ball", [R_ * math.cos(a), y, -2 - R_ * 0.78 * big * math.sin(a)], [rr.uniform(2.6, 4.2), rr.uniform(2.2, 3.4), 2.4], rr.choice(("#7a5a40", "#86654a", "#6e5038")), detail=3, tex={"kind": "grit", "tile": 3, "strength": 0.9}))
    for k in range(13):          # roots that come down the walls
        a = math.radians(6 + 168 * k / 12); x, z = 14.6 * math.cos(a), -2 - 11.2 * big * math.sin(a); pts = [(x * 0.35, 16.5 * big, z * (0.35 if big == 1 else 0.8)), (x * 0.8, 13 * big, z * (0.8 if big == 1 else 0.95)), (x * 1.0, 7, z), (x * 0.96, 0, z * 0.96)]
        for p0, p1 in zip(pts, pts[1:]): it.append(SPAR(p0, p1, 0.95 - 0.02 * k, "#94683e", tex=WDI)); it.append(P("ball", list(p1), [0.62] * 3, "#94683e", detail=3))
    tb = [P("box", [0, 2.62, 0.5], [17, 0.3, 3.4], "#b87c48", tex=WDI)] + [P("cyl", [x, 1.25, 0.5 + b], [0.3, 2.5, 0.36], "#6e4224") for x in (-7.6, 0, 7.6) for b in (-1.1, 1.1)] + [P("box", [0, 2.8, 0.5], [17.2, 0.04, 1.3], "#3f7a5a", tex={"kind": "fabric", "tile": 0.6})]
    for k, x in enumerate((-6.6, -3.4, -0.2, 3.0, 6.2)): tb += PLATE(x, 2.82, 1.4, True, 0.85, ("#f2efe8", "#a8d0e8", "#f2d8a8")[k % 3]) + [P("cyl", [x + 0.95, 3.15, 0.9], [0.2, 0.55, 0.17], ("#d8483a", "#3a7ab0", "#e8b43c")[k % 3])]
    for x in (-5, -1.6, 1.7, 5): tb += [P("cyl", [x, 3.15, 0.4], [0.12, 0.6], "#f4ead0"), P("ball", [x, 3.58, 0.4], [0.07, 0.15, 0.07], "#ffc860", glow=2.0, detail=3, noShadow=True)]
    if cookies: tb += [P("cyl", [-3.6, 2.92, 0.3], [0.95, 0.1], "#c8a878", segments=28)] + [i for a, h_, b in ((-.4, 0, .1), (.3, 0, .3), (.1, 0, -.4), (0, .16, 0)) for i in COOKIE(-3.6 + a, 3.05 + h_, 0.3 + b, 0.34)]
    it += LOWER(tb) + ([P("box", [0.6, 0.17, -2.7], [6.6, 0.14, 1.2], "#8a5a34", tex=WDI)] + [P("box", [x, 0.05, -2.7], [0.3, 0.12, 1.0], "#6e4224") for x in (-2.2, 3.4)] if bench else [])
    for k in range(9):          # lanterns on a string from root to root
        x = -12 + 3 * k; y = 10.6 - 1.2 * math.sin(math.pi * ((k % 4) + 0.5) / 4); it += LANTERN(x, y - 1.0, -5.5, 0.8) + [SPAR((x, y, -5.5), (x + 3, 10.6 - 1.2 * math.sin(math.pi * (((k + 1) % 4) + 0.5) / 4), -5.5), 0.05, "#2a1c14")]
    it += SOFT([P("ball", [x, 0.8, -6.5], [2.4, 0.9, 1.6], c, detail=4, tex={"kind": "fabric", "tile": 0.7}) for x, c in ((-9.5, "#4a6a9a"), (9.5, "#9a4a6a"))])
    return [{**props(SOFT(it)), "still": True}, LAMPL(-5, 6.6, 2.6, 60, 16, "#ffb468"), LAMPL(5, 6.6, 2.6, 60, 16, "#ffb468"), LAMPL(0, 9.4, -4.5, 90, 20, "#ff9e50"), LAMPL(0, 5, 8, 34, 15, "#ffd0a0"), LAMPL(9, 7, -2, 46, 14, "#ffae60"), LAMPL(-9, 7, -2, 46, 14, "#ffae60")]
def SCHOOL(day=False):
    it = [P("box", [0, 6, -6], [26, 12, 0.5], "#7a8a6a" if not day else "#b8c89a", tex={"kind": "grit", "tile": 4}), P("box", [-12, 6, 2], [0.5, 12, 17], "#8a9a78", tex={"kind": "grit", "tile": 4}), P("box", [12, 6, 2], [0.5, 12, 17], "#8a9a78", tex={"kind": "grit", "tile": 4}), P("box", [0, 0.05, 2], [24, 0.12, 17], "#b88450", tex=WDF), P("box", [0, 5.6, -5.6], [12, 4.6, 0.2], "#1f4438"), P("box", [0, 3.2, -5.4], [12.4, 0.2, 0.5], "#8a5a34")] + SOFT([P("box", [s * 6.1, 5.6, -5.55], [0.25, 4.9, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [0, 8.0, -5.55], [12.4, 0.25, 0.3], "#8a5a34"), TEXT3D(0, 6.6, -5.45, "HOMEWORK", 1.0, 10, "#f4f4ec", 0, 0.04, name="CHALK"), TEXT3D(0, 5.0, -5.45, "7 + 7 = ?", 0.9, 9, "#ffe27a", 0, 0.04, name="CHALK")])
    for x in (-7.5, -2.5, 2.5, 7.5):
        for z in (3.2,): it += SOFT([P("box", [x, 2.1, z], [2.8, 0.2, 1.7], "#c88a4a", tex=WDI), P("box", [x, 1.55, z], [2.5, 0.9, 1.3], "#a8703a", tex=WDI)] + [P("box", [x + a, 0.8, z + b], [0.16, 1.6, 0.16], "#4a4a52") for a in (-1.2, 1.2) for b in (-.6, .6)])
    return it + SOFT([P("box", [-7.8, 2.6, -3.0], [4.6, 0.25, 2.0], "#8a5a34", tex=WDI), P("box", [-7.8, 1.3, -3.0], [4.2, 2.6, 1.6], "#7a4c2a", tex=WDI), P("ball", [-9.2, 3.0, -3.0], [0.3] * 3, "#d8322a", detail=4)] + [P("box", [-6.8, 2.85 + k * 0.22, -3.0], [1.1, 0.2, 0.8], c, rotY=8 * k) for k, c in enumerate(("#3a7ab0", "#d8a83a", "#a83a4a"))])
def ROOFSNOW(fs, seed=9):
    """at each knock snow breaks off the eave in uneven lumps, big ones first, then dust"""
    rr = _r.Random(seed); o = []
    for f in fs:
        for _c in range(6):
            cx, cf = rr.uniform(-5.4, 1.0), f + rr.randint(0, 6)
            for k in range(rr.randint(4, 9)):
                big = k == 0; r_ = rr.uniform(0.2, 0.34) if big else rr.uniform(0.04, 0.15); d_ = cf + (0 if big else rr.randint(0, 9)); T_ = rr.randint(14, 24); y = 7.25 + rr.uniform(-0.3, 0.2)
                o.append(P("ball", [round(cx + rr.gauss(0, 0.35), 2), y, round(5.6 + rr.uniform(-.3, .4), 2)], [r_ * rr.uniform(0.8, 1.4), r_ * 0.75, r_], SNOWC, detail=2, noCollide=True, soft=True, show=[d_, d_ + T_], anim={"f0": d_, "f1": d_ + T_, "ease": "in", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [rr.uniform(-.7, .7), 0.35 - y, rr.uniform(-.1, 1.2)], "rot": [rr.uniform(-200, 200), 0, 0]}}))
    return o
D2 = PREMIUM("home", "winter", sky={"top": "#5a8cd0", "horizon": "#ffe2c0", "haze": "#fff0dc"}, fog={"color": "#e8e4ec", "density": 0.0035}, lights={"key": {"color": "#ffe0b0", "intensity": 2.4, "from": [0.6, 0.45, 0.65]}})
D3 = PREMIUM("home", "sunset", sky={"top": "#2c3c74", "horizon": "#f0a078", "haze": "#c88a90"}, fog={"color": "#8a7898", "density": 0.012}, lights={"hemi": {"sky": "#8a90c8", "ground": "#5a5068", "intensity": 0.75}, "key": {"color": "#ffb888", "intensity": 1.5, "from": [0.6, 0.4, 0.55], "shadow": True}}, post={"exposure": 0.95})
DI = PREMIUM("home", "inside", post={"exposure": 1.4, "bloom": {"strength": 0.12, "radius": 0.5, "threshold": 0.95}, "grade": {"saturation": 1.1}}, lights={"hemi": {"sky": "#b89a88", "ground": "#6a5044", "intensity": 0.95}, "key": {"color": "#ffcf9a", "intensity": 0.8, "from": [0.35, 0.8, 0.7], "shadow": True}}, env={"intensity": 0.25}, fog={"color": "#1a1210", "density": 0.002}, sky={"top": "#04060f", "horizon": "#141d3a", "haze": "#1a2446", "cloudCover": 0.0, "baked": 0.0, "cumulus": 0.0})
IN = {"shadow": {"focus": [0, 0, 0], "extent": 26}}
# ======== every night
CUT("Every night")
SHOT("b", 0, D, [K_(0.7, 7.2, 14, "scream", [("tremble", 0), ("jolt", 1), ("jolt", 13), ("jolt", 24)], swing=[3.2, 4, 0, 0])], CM((1.9, 5.0, 13.4), (0.9, 5.95, 0), (1.8, 5.2, 12.0), (1.0, 6.3, 0), shake=[{"f0": 0, "f1": 60, "ampDeg": [0.2, 0.15], "mode": "alt", "decay": 1.0}]),
  GLASSROOM(LAMPL(3.6, 5.6, 12.6, 62, 9, "#ffd8b0"), LAMPL(-2.4, 7.5, 11, 26, 9, "#ffb878"), LAMPL(1.4, 1.5, 4.8, 42, 14, "#dfe6ff"),
    KNOCK(quick=[[13, 24]], head=[[-60, 2.4, 8.4, -2.4], [0, 2.1, 8.1, -1.6], [12, 1.9, 7.9, -1.1], [40, 1.8, 7.8, -0.4]], look=[[-60, 4, 6, -8], [12, 6, 4, -6], [16, 6, 4, 22], [40, 7, 3, 25]], mouth=[[0, 0.12], [14, 0.14], [22, 0.34], [40, 0.4]], pupil=[[0, 0.06], [14, 0.06], [18, 0.0]], gaze=[[0, -14, -10], [12, -14, -10], [15, 2, -3]], body=[[0, 0.6, 12.4, -7.5], [40, 0.8, 12.0, -6.6]], hip=[[0, 0.6, 4.5, -12]],
      hands=[[[-60, -4.0, 5.0, 1.4], [40, -4.0, 5.0, 1.4]], [[-60, 6.5, 6.2, 1.2], [40, 6.5, 6.2, 1.2]]], grip=[[[0, 34, -28, -30, 0.5, 1.2, 0], [14, 34, -28, -30, 0.5, 1.2, 0], [24, 34, -28, -30, 0.8, 1.0, 0]], [[0, -34, -28, 30, 0.5, 1.2, 0], [16, -34, -28, 30, 0.5, 1.2, 0], [26, -34, -28, 30, 0.8, 1.0, 0]]])))
CUT("a monster knocks")
KN = (14, 32, 50); W0, W1 = (-6.45, 5.1, 7.8), (-9.4, 7.0, 10.6); hk = [[-60, *W1]]; gk = [[0, 118, -26, 0, 0.95, 0.15, 1]]
for f_ in KN: hk += [[f_ - 10, *W1], [f_ - 5, W1[0] - 0.5, W1[1] + 0.5, W1[2] + 0.4], [f_ - 1, *W0], [f_ + 2, *W0]]; gk += [[f_ - 5, 118, -34, 0, 0.95, 0.15, 1], [f_ - 1, 118, 18, 0, 0.95, 0.15, 1], [f_ + 2, 118, 18, 0, 0.95, 0.15, 1], [f_ + 7, 118, -26, 0, 0.95, 0.15, 1]]
hk += [[66, -7.4, 5.4, 8.8], [90, -7.0, 6.6, 9.0]]; gk += [[74, 100, 20, 0, 0.35, 1.0, 0]]
SHOT("a", 0, DT, [K_(2.2, 2.85, -4, "hollowShock", [("jolt", f_) for f_ in KN], [(KN[0], "scream"), (KN[0] + 9, "hollowShock"), (KN[1], "scream"), (KN[1] + 9, "hollowShock"), (KN[2], "scream")])],
  CM((1.4, 2.6, 30), (-1.0, 8.7, 0), (0.9, 2.6, 27.0), (0.3, 8.3, 0), shake=SHAKE(KN)),
  TOWN(LAMPL(-0.5, 2.6, 14, 80, 19, "#dfe6ff"), LAMPL(-13, 24, 3, 260, 34, "#7f9fff"), LAMPL(12, 22, -10, 260, 34, "#7f9fff"), LAMPL(2.8, 3.6, 7.6, 9, 6, "#ffcf98"), props(ROOFSNOW(KN)),
    KNOCK(quick=[[f_ - 4, f_ + 2] for f_ in KN] + [[58, 66]], head=[[-60, 0.0, 12.9, 7.6], [55, -0.2, 12.6, 7.8], [64, 0.8, 12.3, 8.4], [94, 2.6, 10.1, 9.4]], look=[[-60, 24, -10, -8], [56, 26, -11, -10], [64, 28, 14, 10], [94, 36, 8, 18]], mouth=[[0, 0.1], [58, 0.12], [94, 0.3]], pupil=[[0, 0.03]], gaze=[[0, -4, -4], [56, -4, -4], [60, 2, 0]], body=[[0, -0.6, 18.6, -4.2], [56, -0.6, 18.6, -4.2], [94, -0.3, 18.5, -2.6]], hip=[[0, -1.2, 9.5, -12]], hands=[hk, [[-60, 6.0, 10.3, 3.2], [94, 6.0, 10.3, 3.2]]], grip=[gk, [[0, 6, 34, -14, 0.42, 1.2, 0]]])))
CUT("And it asks"); q_ = F_("Is everybody home?"); e_ = LENTO("And you always")
SHOT("under", 0, D, [K_(0.4, 6.6, 6, "worried", [("handsOnMouth", -30)], [(q_, "scream")], y=-2.3, contactShadow=0)], CM((1.5, 3.7, 13.6), (1.0, 5.3, 0), (1.3, 3.5, 11.9), (1.0, 5.5, 0)),
  GLASSROOM(LAMPL(3.2, 4.2, 12.0, 40, 9, "#ffd8b0"), LAMPL(1.2, 2.0, 5.2, 46, 14, "#dfe6ff"), LAMPL(-2.0, 9.5, 3.4, 26, 12, "#8fb0ff"),
    KNOCK(head=[[-60, 0.2, 15.5, -1.4], [0, 0.4, 13.0, -1.4], [q_ - 14, 0.8, 7.9, -1.2], [q_, 1.4, 7.8, -0.9], [e_, 1.2, 8.7, -0.4]], look=[[-60, 20, 0, -10], [0, 18, 0, -12], [q_ - 14, 6, -14, -6], [q_ - 4, 18, 0, 12], [e_, 21, 0, 15]], mouth=[[0, 0.1], [q_ - 2, 0.12], [q_ + 5, 0.35], [q_ + 11, 0.2], [q_ + 17, 0.5], [q_ + 23, 0.3], [q_ + 30, 0.7], [q_ + 40, 0.4]], pupil=[[0, 0.05], [q_ - 4, 0.0]], gaze=[[0, 0, -20], [q_ - 18, -26, -6], [q_ - 6, 26, -6], [q_ - 2, 0, -14]], body=[[0, 0.4, 16.5, -7], [q_ - 10, 0.6, 12.8, -7]], hip=[[0, 0.6, 4.5, -12]],
      hands=[[[-60, -4.0, 8.4, 1.4]], [[-60, 6.4, 9.0, 1.2]]], grip=[[[0, 34, -10, -30, 0.55, 1.2, 0]], [[0, -34, -10, 30, 0.55, 1.2, 0]]])))
CUT("And you always"); y_ = F_("yes")
SHOT("yes", 0, DI, [WHO("mom", -5.65, 3.2, 178, "worried", [("sadStand", 0)], [(y_, "neutralTalk"), (y_ + 8, "nervous")]), K_(-2.5, 1.35, 184, "nervous", [("tremble", 0)])], CM((-3.8, 4.7, -5.4), (-3.9, 4.3, 0), (-3.8, 4.6, -5.0), (-3.9, 4.3, 0), 56), HOMEIN() + HLIGHT + [LAMPL(-3.8, 6.0, -3.6, 40, 13, "#ffd8b0")], **IN)
CUT("Even if it's")
SHOT("lie", 0, DI, [K_(0.5, -0.2, -84, "nervous", [("sadStand", 0)], look=[0.05, 0.0])], CM((-5.2, 5.0, -0.9), (4.0, 4.0, -0.7), (-4.6, 4.95, -0.9), (4.0, 4.0, -0.7), NORMAL), HOMEIN(plates=(1, 1, 1), dadfood=True) + HLIGHT + [LAMPL(-1.6, 6.0, 1.0, 26, 11, "#ffd8b0"), LAMPL(9.5, 6.5, 0.5, 20, 7, "#ffd8b0")], **IN)
CUT("Because one night"); L_ = LENTO("We could hear"); fg = F_("fog")
SHOT("fog", 0, D, [WHO("baker", 0.2, 1, 0, "worried", [("walk", 0), ("torchUp", 0)], [(fg, "scream")], path=[{"f": 0, "pos": [0.5, -3.1]}, {"f": L_, "pos": [0, 3.2]}])], CM((2.0, 3.2, 12.5), (0.2, 6.6, -4), (1.6, 3.0, 11.6), (0.2, 7.0, -4)),
  WOODS(4) + [{"type": "mover", "items": LANTERN(-1.5, 2.6, 2.0, 1.0), "keys": [[0, 0.4, 0, -4, 0, 0, 0], [L_, 0, 0, 1.6, 0, 0, 0]]}, LAMPL(-1.2, 4.0, 3.6, 60, 15, "#ffb868"), *RING((0, 14, -6), 10, 120), LAMPL(0, 11, -7, 34, 14, "#a8c0ff"), MON((1.4, 13.4, -14), (24, 0, -14), 0.12, 0.02, h2=(0.9, 12.4, -11.5), l2=(28, -2, 10), m2=0.3, T=L_)])
CUT("We could hear")
SHOT("hear", 0, DT, [K_(0.2, 10.6, 4, "worried", [("tremble", 0)], look=[-0.02, 0]), WHO("mom", -2.3, 8.2, 12, "shock", [("handsOnMouth", 0)]), WHO("wife", 2.5, 8.2, -10, "worried")], CM((0.9, 4.2, 22.4), (0.1, 5.2, 4), (0.6, 4.2, 21.0), (0.1, 5.2, 4)), TOWN(LAMPL(-3, 5, 15, 60, 14, "#ffc890"), LAMPL(4, 3, 16, 30, 12, "#a8bcff"), *RING((0, 10, 0), 12, 160)))
CUT("Then we saw"); t_ = F_("teeth"); L_ = LENTO("And the calling")
SHOT("teeth", 0, D, [HANG("baker")], CM((3.4, 2.4, 14.5), (0.2, 7.0, -4), (3.0, 2.2, 13.0), (0.3, 10.2, -4)), WOODS(9) + [LAMPL(3.5, 6, 5, 90, 18, "#ffd0a0"), LAMPL(-4, 3, 6, 40, 16, "#a8c0ff"), *RING((0, 14, -8), 10, 190), props(LANTERN(-2.8, 0.1, 2.0)), MON((0.2, 6.4, -4.5), (20, 4, -6), 0.22, 0.02, h2=(0.3, 12.0, -4.5), l2=(12, 2, 8), T=L_)])
CUT("And the calling")
SHOT("hat", 0, D, [], CM((2.6, 1.6, 8.0), (0.2, 0.9, 0), (2.2, 1.4, 6.8), (0.2, 0.9, 0)), WOODS(9) + [props(HAT(0.2, 0.5, 1.4) + LANTERN(-1.7, 0.15, 0.6) + SOFT([P("ball", [a, 0.12, -1.5 - 2.6 * k], [0.4, 0.05, 0.6], "#5a6a94", detail=3) for k in range(9) for a in (-.6 + .5 * (k % 2), .7 + .5 * (k % 2))])), LAMPL(-1.7, 1.6, 1.4, 12, 8, "#ffb060"), LAMPL(2, 5, 6, 30, 14, "#c8d4ff"), *RING((0, 12, -8), 9, 90)])
CUT("That same night"); L_ = LENTO("Is everybody home?")
SHOT("everydoor", 0, DT, [], CM((14, 5.0, 38), (-1, 8.6, 6), (22, 25, 70), (1, 14, -20), 50), TOWN(*LANEGLOW(), *CHIMNEYS(), {**props(FOREGROUND()), "still": True}, LAMPL(4, 5, 20, 150, 30, "#c8d4ff"), LAMPL(-16, 26, 6, 320, 38, "#7f9fff"), LAMPL(20, 24, -2, 260, 36, "#7f9fff"), WALKER((-5, 13), (7, 12), L_, hy=9.6, l=(-4, -64, 0), by=3.4), hole=False, lit=(1, 0)), allowTouch=[["world", "bare"]])   # the trodden lane is flat, so the check reads it as bare ground
CUT("Is everybody home?"); y_ = F_("Yes"); BREAD = SOFT([P("box", [s * 5.2, y, -3.2], [4.0, 0.2, 1.0], "#7a4c2a", tex=WDI) for s in (-1, 1) for y in (3.4, 5.6)] + [i for s in (-1, 1) for y in (3.4, 5.6) for k in range(3) for i in [P("ball", [s * 5.2 - 1.3 + 1.3 * k, y + 0.45, -3.1], [0.56, 0.36, 0.42], "#d2944c", detail=4), P("ball", [s * 5.2 - 1.3 + 1.3 * k, y + 0.76, -3.05], [0.36, 0.07, 0.1], "#fff0c8", detail=3)]])
SHOT("wife", 0, DI, [WHO("wife", 0, -2.2, 0, "scream", [("pushArms", -40), ("tremble", 0)], [(y_ - 4, "worried")])], CM((1.0, 4.9, 6.2), (0, 4.7, -3), (0.7, 4.8, 4.2), (0, 4.7, -3)), VEST("#a8604a", "#5e4a2a", BREAD, [y_ - 13, y_ - 5]) + [LAMPL(2.5, 6.5, 2.5, 46, 13, "#ffc890"), LAMPL(-5, 3, 2, 14, 10, "#ff9a50"), props([TEAR(-0.32, 4.6, -1.96, y_), TEAR(0.34, 4.55, -1.96, y_ + 8)])], **IN)
# ======== the others
CUT("Then it got the")
SHOT("mail", 0, DT, [HANG("mail")], CM((3.4, 3.4, 22), (0, 9.0, 2), (3.0, 3.2, 20.5), (0, 9.8, 2)), TOWN(LAMPL(3, 6, 12, 90, 18, "#ffd0a0"), *RING((0, 15, 4), 11, 200), props(SOFT([P("cyl", [-3.4, 1.4, 7.5], [0.16, 2.8], "#5a3a24"), P("box", [-3.4, 3.1, 7.5], [1.1, 0.9, 1.7], "#c83a2a"), P("cyl", [-3.4, 3.55, 7.5], [0.55, 1.7], "#c83a2a", rotX=90)]) + PAPERS(24, (0.4, 6.4, 7.4), 0, 3, spread=4.5, fall=6)), MON((0.2, 11.0, 5.4), (12, -4, 12), 0.22, 0.02, h2=(0.2, 12.0, 5.4), by=9.0, bz=-6.5, hip=(-0.6, 3.6, -14), hands=[[[0, -8.0, 1.7, 7.0]], [[0, 8.0, 1.7, 7.0]]]), hole=False, lit=(0, 0)))
CUT("Then it got my")
SHOT("teacher", 0, DI, [HANG("teacher")], CM((2.4, 3.6, 11.5), (0, 6.4, -4), (2.0, 3.4, 10.5), (0, 6.9, -4)), [props(SCHOOL()), props(PAPERS(20, (0, 7, 1), 0, 6, (0.7, 0.02, 0.95))), LAMPL(3, 7, 5, 70, 16, "#ffd0a0"), LAMPL(-7, 9, 2, 90, 20, "#88a8ff"), LAMPL(8, 10, -2, 90, 20, "#88a8ff"), MON((0.2, 8.4, -1.6), (12, 3, -12), 0.22, 0.02, h2=(0.2, 9.2, -1.6), bz=-3.2, by=5.5, hip=(0, 6, -6))])
CUT("We had no")
SHOT("nohomework", 0, D2, [K_(0, 3.2, 4, "laugh", [("cheerLoop", 0)], y=2.2)], CM((2.2, 4.2, 12.5), (0, 6.0, 0), (1.8, 4.0, 11.5), (0, 6.2, 0)), [props(SCHOOL(True)), props([p for p in PAPERS(60, (0, 10, 1.4), 0, 4, (0.7, 0.02, 0.95), spread=6, fall=10) if abs(p["pos"][0] + p["anim"]["to"]["pos"][0] * 0.6) > 1.9]), LAMPL(3, 8, 8, 40, 18, "#fff0d8")])
# ======== the tricks
CUT("So now everybody"); y_ = F_("keyhole")
SHOT("gran", 0, DI, [WHO("gran", -0.9, -0.95, 116, "neutralTalk", [("sadStand", 0)], [(y_ - 10, "shock")], lean=16)], CM((5.4, 4.0, 3.6), (0.4, 3.7, -3.2), (4.7, 3.8, 2.6), (0.6, 3.6, -3.2)), VEST("#9a8aba", "#5a8a5a", PICTURE(-4.6, 6, -3.7, 1.8, 2.2, ("#e8c8d8", "#a86a8a")) + PICTURE(4.4, 6.4, -3.7, 1.4, 1.4), [2, 9, 16], keyhole=True) + [LAMPL(3.6, 6, 1.4, 46, 13, "#ffc890"), LAMPL(1.3, 2.9, -3.0, 5, 4, "#ffe27a")], **IN)
CUT("The Mayor says"); k_ = F_("knocks")
SHOT("mayor", 0, DI, [WHO("mayor", 0, -1.4, 0, "scream", [("handUpQuick", 0)], [(k_, "hollowShock")])], CM((1.6, 4.0, 7.4), (0, 4.9, -2), (1.3, 3.9, 6.2), (0, 4.9, -2)), VEST("#8a2a34", "#2a2a5a", PICTURE(-4.8, 5.8, -3.7, 2.8, 3.6, ("#e8b43c", "#2c3f7a")) + PICTURE(4.8, 5.8, -3.7, 2.8, 3.6, ("#e8b43c", "#2c3f7a")) + SOFT([P("cyl", [s * 7.4, 1.6, -2], [0.6, 3.2], GILT, metal=0.9, rough=0.3) for s in (-1, 1)]), [k_]) + [LAMPL(2.5, 7, 3, 60, 14, "#ffd8a0")], **IN)
CUT("One guy taught"); s_ = F_("say")
SHOT("parrot", 0, DI, [WHO("parrotman", -1.5, -2.6, 14, "holdTight", [("headGrab", 0), ("tremble", 0)])], CM((0.6, 4.6, 8.4), (-0.1, 4.3, -2), (0.7, 4.6, 7.2), (0.1, 4.3, -2)), VEST("#5aa0a0", "#c8783a", (), [s_ - 6]) + [{"type": "mover", "items": PARROT(1.35, 3.6, -0.6, 1.05, -14), "keys": [[0, 0, 0, 0, 0, 0, 0]], "tilt": [5, 16], "bob": [0.08, 8]}, props(SOFT([P("cyl", [1.35, 1.8, -0.6], [0.09, 3.6], "#8a5c34"), P("cyl", [1.35, 3.6, -0.6], [0.09, 1.7], "#8a5c34", rotZ=90), P("cyl", [1.35, 0.15, -0.6], [0.7, 0.2], "#8a5c34")])), LAMPL(3, 6.5, 4, 60, 13, "#ffd0a0")], **IN)
CUT("But nobody ever"); L_ = LENTO("Then last winter")
SHOT("why", 0, DT, [], CM((-1.5, 3.4, 35.5), (0.3, 6.6, 9.5), (-1.0, 3.2, 31.5), (0.4, 6.4, 9.5)), TOWN(LAMPL(2, 6, 27.5, 60, 18, "#c8d4ff"), *RING((0, 12, 13.5), 14, 220), MON((0.4, 7.2, 18.5), (10, -4, 4), 0.05, 0.3, l2=(16, -4, 20), T=L_, p2=0.55, big=0.25, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -5.0, 1.5, 18.9]], [[0, 5.8, 1.5, 18.9]]]), hole=False, lit=(0, 0)))
# ======== Dad
CUT("Then last winter"); STUCK = SOFT([P("cyl", [1.6, 1.0, -1.4], [0.75, 9, 0.9], "#4a3428", rotZ=84, rotY=14, tex=WDI), LUMP(1.6, 1.75, -1.4, 3.6, 0.35, 0.8, rotY=14)])
SHOT("stuck", 0, D3, [K_(-2.3, 2.9, 36, "grittedAngry", [("yankLoop", 0)])], CM((-0.2, 3.8, 14.2), (-0.8, 3.4, 0), (-0.4, 3.6, 13.2), (-0.8, 3.4, 0)), WOODS(12, fog=False) + [props(SLED2(1.9, 0.8, -62) + SOFT([P("cyl", [2.6, 1.0, -0.6], [0.7, 9, 0.85], "#6a4a38", rotZ=84, rotY=14, tex=WDI), LUMP(2.6, 1.72, -0.6, 3.4, 0.32, 0.75, rotY=14), SPAR((-0.9, 3.0, 2.6), (0.7, 0.7, 1.4), 0.07, "#d8c8a0")])), LAMPL(-1, 6, 8, 44, 15, "#ffd0a8")])
CUT("And my dad went"); L_ = LENTO("The sled came")
SHOT("dadgoes", 0, D3, [WHO("dad", 0, 2, 0, "bigHappy", [("waveOn", 0)])], CM((1.4, 4.4, 11.0), (0.0, 4.4, 0), (1.1, 4.3, 9.8), (0.0, 4.5, 0)), WOODS(14, fog=False) + [LAMPL(-3, 6, 7, 40, 14, "#ffd0a8"), props(LANTERN(-1.5, 1.1, 2.6, 0.9)), LAMPL(-1.5, 2.2, 3.6, 10, 8, "#ffb060")])
CUT("The sled came"); h_ = F_("He didn't"); L_ = LENTO("That night")
SHOT("sledback", 0, D3, [K_(-1.7, 2.6, 10, "bigHappy", faces=[(h_ - 14, "neutralTalk"), (h_, "worried")], look=[0.04, 0.03])], CM((0.6, 3.4, 13.0), (0.3, 3.3, 0), (0.4, 3.5, 11.0), (0.0, 3.5, 0)), WOODS(16, z0=-60) + [{"type": "mover", "items": SLED2(0, 0, 0), "keys": [[-10, 2.0, 0, -26, 0, 0, 0], [h_ - 12, 1.9, 0, 3.4, 0, 14, 0]]}, LAMPL(-3, 6, 7, 40, 14, "#ffd0a8")])
CUT("That night it knocked"); kn_ = F_("knocked"); KF = [kn_ + 13, kn_ + 22, kn_ + 31]
SHOT("firstnight", 0, DI, [WHO("mom", 2.95, -3.8, 0, "shock", [("sitTable", 0)], look=[-0.04, 0]), K_(7.15, -3.8, -6, "scream", [("sitTable", 0)], look=[-0.04, 0])], CM((5.0, 5.3, 8.65), (5.1, 4.1, -3), (5.0, 5.1, 7.6), (5.1, 4.1, -3), shake=SHAKE(KF, 0.35)), HOMEIN(knock=KF, dadfood=True) + HLIGHT + [LAMPL(1, 6, 5, 26, 14, "#ffc890")], **IN)
CUT("Mom looked at his")
SHOT("chair", 0, DI, [WHO("mom", 2.95, -3.8, 0, "worried", [("sitTable", 0)], look=[0.03, 0.02])], CM((4.4, 5.4, 4.6), (8.9, 3.2, -0.4), (5.0, 5.1, 3.8), (9.4, 3.2, -0.3)), HOMEIN(cx=4.3, dadfood=True) + HLIGHT + [LAMPL(8, 7, 3.2, 60, 11, "#ffd0a0")], **IN)
CUT("And she said yes")
SHOT("momyes", 0, DI, [WHO("mom", 2.95, -3.8, 6, "worried", [("sitTable", 0)])], CM((3.9, 4.4, 1.9), (3.1, 4.0, -3), (3.8, 4.3, 0.9), (3.1, 4.0, -3), 40), HOMEIN(dadfood=True) + HLIGHT + [LAMPL(5.4, 5.6, 1.4, 22, 9, "#ffd0a0"), props([TEAR(2.83, 4.45, -3.0, 2)])], **IN)
CUT("We still put out")
SHOT("plate", 0, DI, [WHO("mom", 7.7, -3.6, 0, "worried", [("holdOut", 0)]), K_(3.3, -3.8, 8, "worried", [("sitTable", 0)], look=[0.03, 0])], CM((5.0, 6.4, 8.0), (5.5, 3.5, -1.6), (5.2, 6.1, 7.0), (5.6, 3.5, -1.6)), HOMEIN(chair2=False) + HLIGHT + [LAMPL(8, 6.5, 2.0, 30, 10, "#ffd0a0")], **IN, allowTouch=[['mom#0:arm', 'lathe@7.0,-1.4']])
CUT("And every night she")
SHOT("quieter", 0, DI, [WHO("mom", -4.0, -4.6, 0, "worried", [("sadStand", 0)])], CM((-2.9, 4.4, 3.4), (-4, 4.2, -5), (-3.1, 4.2, 1.4), (-4, 4.1, -5)), HOMEIN(knock=[6]) + [FIRE, LAMPL(-2.2, 6.0, 0.0, 26, 10, "#ffb880"), LAMPL(-7, 7, -3, 20, 12, "#6a88e0")], **IN)
# ======== last night
CUT("Until last night"); q_ = F_("Is everybody home?"); PORCH = dict(hole=False, lit=(1, 0))
SHOT("lastnight", 0, DT, [], CM((7.8, 3.8, 8.0), (-1.6, 5.4, 8.4), (7.0, 3.7, 8.0), (-1.6, 5.2, 8.4), 58), TOWN(LAMPL(5.5, 6.4, 7.5, 34, 15, "#dfe6ff"), LAMPL(-9, 12, 12, 170, 24, "#7f9fff"), LAMPL(2, 5, 6.5, 12, 7, "#ffb468"), MON((-2.2, 5.4, 9.8), (4, -28, 0), 0.08, 0.02, m2=0.4, T=30, t0=q_ - 6, yaw=180, by=5.2, bz=-6.5, hands=[[[0, 2.0, 1.6, 19.0]], [[0, -8.4, 1.6, 10.0]]], hip=(0, -3, -14)), **PORCH))
CUT("And Mom couldn't")
SHOT("momcant", 0, DI, [WHO("mom", -4.5, -0.6, 178, "shock", [("handsOnMouth", 0), ("tremble", 0)]), K_(-2.2, 1.6, 190, "worried", look=[-0.03, 0])], CM((-4.0, 5.0, -5.35), (-4.2, 4.7, 0), (-4.1, 4.9, -5.15), (-4.2, 4.7, 0), 56), HOMEIN() + HLIGHT + [LAMPL(-3.2, 5.6, -4.8, 24, 10, "#ffd0a8"), props([TEAR(-4.2, 4.85, -1.34, 6)])], **IN)
CUT("The handle turned")
SHOT("handle", 0, DI, [], CM((-1.6, 4.1, -2.0), (-2.9, 3.2, -6), (-1.8, 3.9, -2.6), (-2.9, 3.2, -6), 40), HOMEIN(handle=4, door=True) + [FIRE, LAMPL(-1.0, 5.5, -3.2, 16, 8, "#ffc890"), LAMPL(-5, 4, -4.4, 8, 7, "#88a8ff")], **IN)
CUT("So I opened"); o_ = F_("opened"); DR = [(o_, 16)]
FACEIN = dict(by=4.0, bz=-6.0, hip=(0, -2.5, -12), hands=[[[0, -9.6, 1.6, -9.4]], [[0, 1.8, 1.6, -9.4]]])
SHOT("open", 0, DI, [K_(-1.5, -3.1, 238, "nervous", [("reachForwardL", 0), ("tremble", 0)], [(o_ + 9, "scream")])], CM((-4.0, 5.0, 3.6), (-3.1, 4.2, -6), (-3.8, 4.9, 2.6), (-3.2, 4.2, -6), 56), HOMEIN(open_=(o_, 16)) + OUTSIDE(LAMPL(-2.8, 3.6, -5.6, 9, 9, "#c8d4ff"), LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [FIRE, LAMPL(-2, 6.5, 0, 40, 11, "#ffc890"), MON((-4.0, 3.9, -9.2), (6, 8, 4), 0.14, 0.02, **FACEIN)], **IN)
CUT("I could see")
SHOT("allteeth", 0, DI, [], CM((-3.6, 4.4, -1.4), (-4, 3.7, -9), (-3.8, 4.0, -3.2), (-4, 3.4, -9)), HOMEIN(open_=(-99, 1)) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [LAMPL(-2.6, 5.6, -4.6, 34, 10, "#ffd8b8"), MON((-4.0, 4.3, -9.2), (14, 0, 4), 0.25, 0.0, m2=0.6, T=34, **FACEIN)], **IN)
CUT("And my dad's scarf"); 
SHOT("scarf", 0, DI, [], CM((-3.0, 3.6, -3.9), (-3.5, 2.6, -7.4), (-3.1, 3.3, -4.5), (-3.4, 2.4, -7.4), 40), HOMEIN(open_=(-99, 1)) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [LAMPL(-2.4, 5.0, -4.6, 26, 8, "#ffe0c8"), props(SCARF(-3.2, 3.12, -5.98, 2.0, 0.44, 8)), MON((-4.0, 4.3, -9.0), (12, 0, 4), 0.3, 0.0, **FACEIN)], **IN)
CUT("Is everybody home? No I said"); n_ = F_("No I")
SHOT("no", 0, D, [K_(-4.0, -6.8, 180, "worried", [("tremble", 0)], [(n_, "neutralTalk")], y=0.28)], CM((-3.2, 5.2, -14.6), (-3.95, 4.0, -6), (-3.4, 5.1, -13.2), (-3.95, 4.0, -6)), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(60, (-12, 6, 0, 14, -15, -8))), FIRE, TLAMP, LAMPL(-4, 4.4, -11.5, 34, 12, "#dfe6ff"), LAMPL(-12, 12, -14, 200, 26, "#7f9fff"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
CUT("My dad is missing")
SHOT("missing", 0, D, [K_(-4.0, -7.3, 180, "worried", [("sadStand", 0)])], CM((-3.5, 5.0, -12.9), (-4.0, 4.1, -6.7), (-3.7, 4.9, -11.9), (-4.0, 4.1, -6.7), 40), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(50, (-9, 2, 0, 10, -11, -7)) + [TEAR(-4.32, 4.72, -8.32, 0), TEAR(-3.68, 4.68, -8.32, 7)]), FIRE, TLAMP, LAMPL(-2.6, 5.6, -10.0, 26, 9, "#e8e4ff"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
# ======== taken
CUT("Every light on"); L_ = LENTO("It bent all")
def STREETOUT(L):
    it = GOINGOUT(COTTAGE(0, 0, lit=(1, 1), seed=1), 0.62 * L)
    for k, (x, z, yaw, w) in enumerate(((-21, -5, 14, 10), (24, -7, -16, 10))): it += GOINGOUT(COTTAGE(x, z, w=w, yaw=yaw, wall=WALLS[k % 5], seed=k + 4, lit=(1, 1), door=("#2c4a5e", "#5e5a2a", "#5e2c4a", "#2a5e48")[k % 4]), (0.1, 0.4, 0.02, 0.5, 0.2, 0.3)[k] * L)
    return it + GOINGOUT(SOFT(LAMP_POST(9.6, 9.5, True) + LAMP_POST(-10.5, 9.5, True) + LAMP_POST(24, 8, True)), 0.52 * L) + DRIFTS(avoid=((-9, 9, -8, 26), (3, 17, -8, 28)))
SHOT("lightsout", 0, DT, [], CM((7, 17, 60), (1, 13.0, -10), (6, 15, 55), (0, 12.6, -10), 56), NIGHTAIR + [*LANEGLOW(on=[-50, round(0.3 * L_)]), *CHIMNEYS(), props(GOINGOUT(FOREGROUND(), 0.56 * L_)), props(STREETOUT(L_)), props(BIGTOWN(out=lambda y: L_ * (0.04 + 0.42 * (1 - min(y, 50) / 50)))), props(SNOWING())] + [LAMPL(x, 6, 9.5, 60, 18, "#ffc888", on=[-50, round(0.52 * L_)]) for x in (9.6, -10.5, 24)] + [LAMPL(-20, 5, 4, 40, 14, "#ffb050", on=[-50, round(0.1 * L_)]), LAMPL(23, 5, 2, 40, 14, "#ffb050", on=[-50, round(0.4 * L_)]), LAMPL(4.5, 5, 13, 50, 14, "#ffb050", on=[-50, round(0.62 * L_)]), LAMPL(6, 9, 18, 60, 14, "#a8c0ff"), *RING((0, 26, 8), 22, 360), MON((0.4, 7.2, 12.4), (6, -58, 6), 0.2, 0.02, yaw=95, by=3.4, bz=-6.5, hip=(0, -3.4, -13), hands=[[[0, 1.0, 1.7, 16.4]], [[0, 0.6, 1.7, 7.6]]])], allowTouch=[["world", "bare"]])   # the trodden lane is flat, so the check reads it as bare ground
CUT("It bent all"); L_ = LENTO("It opened its")
SHOT("bends", 0, D, [K_(-4.0, -7.6, 180, "scream", [("tremble", 0)], y=0.28)], CM((5.4, 3.8, -16.2), (-3.4, 7.2, -10.6), (4.6, 3.5, -15.6), (-3.4, 5.4, -10.6)), HOMEIN(open_=(-99, 1), back=True, dark=True) + NIGHTAIR + [props(SNOWING(60, (-12, 6, 0, 14, -18, -8)) + FAR(-70, -20, 4, 60) + FAR(26, 75, 14, 60, 16, 3)), LAMPL(1.0, 5, -14, 34, 14, "#c8d4ff"), LAMPL(-12, 12, -16, 220, 28, "#7f9fff"), LAMPL(2, 15, -18, 120, 24, "#7f9fff"), MON((-4.0, 13.5, -16.5), (30, 0, 0), 0.12, 0.02, h2=(-4.0, 5.4, -13.2), l2=(8, 6, 10), m2=0.3, T=L_ - 4, by=5.6)], shadow={"focus": [-4, 0, -10], "extent": 26})
CUT("It opened its"); L_ = LENTO("It ran into")
SHOT("took", 0, D, [], CM((-3.9, 4.6, -6.0), (-4, 5.0, -14), (-3.9, 4.4, -6.4), (-4, 4.2, -14), shake=[{"f0": 0, "f1": 200, "ampDeg": [0.25, 0.2], "mode": "alt", "decay": 1.0}]), HOMEIN(open_=(-99, 1), dark=True) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff"), LAMPL(2, 9, -13, 110, 22, "#7f9fff")) + [LAMPL(-3.2, 5.4, -5.2, 26, 12, "#dfe6ff"), MON((-4.0, 5.6, -13.6), (16, 0, 8), 0.25, 0.0, h2=(-3.95, 7.0, -8.2), l2=(22, 0, 0), m2=1.0, T=L_ - 6, by=4.2)], **IN)
CUT("It ran into"); L_ = LENTO("It was so dark")
SHOT("run", 0, D, [HANG("kit", yaw=-26, at=(0.4, -1.15, 3.7))], CM((-3, 3.6, 17), (-7.0, 6.6, 0), (22, 3.6, 17), (13, 6.6, 0), shake=[{"f0": 0, "f1": 200, "ampDeg": [0.35, 0.25], "mode": "alt", "decay": 1.0}]), WOODS(21, n=70, gap=9, z0=-60, z1=-20, x1=60) + [*RING((0, 14, 4), 16, 260), LAMPL(-6, 6, 9, 90, 20, "#c8d4ff"), LAMPL(10, 6, 9, 90, 20, "#c8d4ff"), WALKER((-12, -1), (20, -1), L_ + 8, hy=9.0, N=20, l=(10, -44, 0), m=0.22, p=0.0, lift=2.6, side=4.8)])
def JAWS(o=1.0):
    """from inside the mouth: his teeth above and below, black all round"""
    rr = _r.Random(4); return SOFT([P("cyl", [x, 7.0 - 0.055 * x * x * 0.5 + rr.uniform(-.2, .2), 3.4 + rr.uniform(-.3, .3)], [0.3, rr.uniform(1.4, 2.4), 0.0], "#d8ccb0", rough=0.2, rotZ=rr.uniform(-6, 6)) for x in [-3.6 + 0.62 * k for k in range(13)]] + [P("cyl", [x, 1.7 + 0.03 * x * x, 3.4 + rr.uniform(-.3, .3)], [0.0, rr.uniform(1.2, 2.1), 0.3], "#d8ccb0", rough=0.2, rotZ=rr.uniform(-6, 6)) for x in [-3.6 + 0.62 * k for k in range(13)]] + [P("box", [0, 5, -7], [40, 40, 0.5], "#050407"), P("box", [0, 0.1, 0], [40, 0.1, 40], "#050407"), P("ball", [0, -0.6, 0.5], [3.6, 1.4, 4.4], "#5a1a22", detail=5, rough=0.25)])
CUT("It was so dark"); c_ = F_("I closed my eyes"); w_ = F_("And I waited"); L_ = LENTO("And then I smelled")
SHOT("dark", 0, D, [K_(0, 0, 4, "scream", [("tremble", 0)], [(c_, "holdTight")], y=0.9, contactShadow=0)], CM((0.5, 5.0, 7.0), (0, 5.2, 0), (0.4, 5.0, 6.2), (0, 5.2, 0)), [props(JAWS()), LAMPL(2.6, 6.2, 5.2, 26, 9, "#8fa8ff"), LAMPL(-3.0, 2.8, 4.6, 6, 8, "#b0b8ff")])
CUT("And then I smelled"); c_ = F_("cookies")
SHOT("smell", 0, D, [K_(0, 0, 10, "holdTight", [("sadStand", 0)], [(c_ - 8, "oneEye"), (c_ + 4, "shock")], y=0.9, contactShadow=0)], CM((0.7, 4.7, 6.8), (0, 4.6, 0), (0.6, 4.7, 5.6), (0, 4.6, 0)), [props(JAWS()), LAMPL(3.6, 5.2, 4.8, 90, 12, "#ffa850"), LAMPL(-3.0, 4.8, 4.6, 6, 8, "#b0b8ff"), STEAM([1.9, 3.4, 2.4], 6, 0.6, "#ffe0b8", 0.3, 0.5, 2.6)])
# ======== the place under the tree
SW = [("sitTable", 0)]; DN = {"shadow": {"focus": [0, 0, 0], "extent": 34}}
def TRAY(x, y, z): return SOFT([P("cyl", [x, y, z], [1.15, 0.12], "#a86a3a", segments=30, tex=WDI)]) + [i for a, h_, b in ((-.5, 0, .2), (.45, 0, .3), (0, 0, -.45), (-.55, 0, -.5), (.6, 0, -.35), (0, .2, .05)) for i in COOKIE(x + a, y + 0.16 + h_, z + b, 0.33)]
CUT("Want one")
SHOT("wantone", 0, DI, [WHO("baker", 0, 4.6, 2, "bigHappy", [("holdOut", 0)])], CM((0.8, 4.6, 12.2), (0.1, 4.5, 0), (0.6, 4.6, 11.0), (0.1, 4.5, 0)), DEN(False) + [props(TRAY(0.1, 3.4, 6.7)), STEAM([0.1, 3.9, 6.7], 5, 0.6, "#fff0dc", 0.3, 0.6, 2.2), LAMPL(2.6, 6.2, 9.4, 34, 11, "#ffd8a8")], **DN, allowTouch=[['baker#0:arm', 'cyl@0.1,6.7']])
CUT("The mailman was"); t_ = F_("My teacher"); L_ = LENTO("Where's your homework")
FOLK = lambda **k: [WHO("mail", -6.0, -2.2, 4, k.get("mail", "bigHappy"), [("waveOn", 0)] if k.get("wave") else SW), WHO("teacher", -1.6, -2.65, 2, k.get("teacher", "smug"), k.get("tclip", SW)), WHO("baker", 2.8, -2.65, -2, "happyArcs", SW)]
SHOT("mailteach", 0, DI, FOLK(wave=True), {"fov": NORMAL, "keys": [{"f": 0, "pos": [-5.4, 4.9, 6.2], "target": [-6.0, 4.3, -1.7]}, {"f": max(4, t_ - 5), "pos": [-5.3, 4.9, 5.8], "target": [-5.9, 4.3, -1.7], "ease": "linear"}, {"f": t_, "pos": [-1.1, 4.9, 5.8], "target": [-1.6, 4.3, -1.7], "ease": "easeInOutSine"}, {"f": L_, "pos": [-1.2, 4.8, 5.4], "target": [-1.6, 4.3, -1.7], "ease": "linear"}]}, DEN() + [LAMPL(-2, 6.4, 4, 40, 12, "#ffd8a8")], **DN)
CUT("Where's your homework")
SHOT("homework", 0, DI, [WHO("teacher", -1.2, -2.3, 10, "angryTalk", [("point", 0)]), K_(2.6, 3.7, 318, "nervous", [("tremble", 0)], look=[-0.05, 0])], CM((-0.2, 5.2, 9.6), (0.5, 4.2, -1), (-0.1, 5.1, 8.8), (0.5, 4.2, -1)), DEN(bench=False) + [LAMPL(0, 6.4, 5, 50, 13, "#ffd8a8")], **DN)
CUT("And at the end"); d_ = F_("my dad")
SHOT("dadthere", 0, DI, FOLK()[1:] + [WHO("dadbare", 10.4, 0.5, -84, "happyArcs", [("holdOut", d_ - 2)])], CM((-0.4, 5.6, 6.6), (4.4, 4.2, 0), (2.6, 5.0, 6.0), (10.0, 4.3, 0.4)), DEN() + [props(CHAIR(13.0, 0.5, -90)), LAMPL(8, 6.4, 4, 50, 12, "#ffd8a8")], **DN)
CUT("It never ate"); L_ = LENTO("It finds people")
SHOT("hug", 0, DI, [WHO("dadbare", 1.3, 6.2, -6, "happyArcs"), K_(-1.5, 6.2, 90, "happyArcs", [("holdOut", 0)])], CM((0.1, 4.6, 14.4), (-0.1, 5.6, 0), (0.0, 5.0, 15.6), (-0.1, 6.6, 0)), DEN(big=1.6) + [LAMPL(2.4, 6.4, 11, 50, 13, "#ffd8a8"), LAMPL(0, 8.4, 0.5, 40, 12, "#ffc890"), MON((0.3, 9.8, -4.4), (12, 0, 10), h2=(0.3, 9.4, -3.6), l2=(14, 0, 14), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -7), hands=[[[0, -7.4, 3.4, -1.8]], [[0, 7.4, 3.4, -1.8]]], **KIND)], **DN)
CUT("It finds people"); k_ = F_("and it carries"); L_ = LENTO("Dad told it")
SHOT("carries", 0, D, [HANG("dad", "bigHappy", [("sitFloat", 0)], yaw=-20, at=(0.3, -1.15, 3.7))], CM((-0.5, 2.8, 20.0), (-3.6, 5.2, 0), (7.5, 2.8, 19.0), (5.4, 5.0, 0)), WOODS(23, n=70, gap=9, z0=-60, z1=-8, x1=56) + [*RING((0, 14, 2), 14, 230), LAMPL(-4, 6, 9, 90, 19, "#ffd0a0"), LAMPL(8, 5, 8, 60, 16, "#c8d4ff"), WALKER((-7, -1), (5, -0.6), L_, hy=8.4, N=36, l=(12, -50, 0), m=0.16, bob=0.3, side=5.3, lift=1.8, **{k: v for k, v in KIND.items() if k != "m"}), {"type": "mover", "items": CAT(0, 0, 0, 1.0, 78), "keys": [[0, -4.6, 0, 8.0, 0, 0, 0], [L_, 7.0, 0, 8.0, 0, 0, 0]], "bob": [0.07, 9], "ease": "linear"}])
CUT("Dad told it"); L_ = LENTO("But it can't")
CHALK7 = SOFT([P("box", [-2.0, 5.0, 3.4], [4.0, 3.4, 0.2], "#1f4438"), TEXT3D(-2.9, 5.0, 3.54, "7", 2.0, 2, "#ffffff", 0, 0.05, name="CHALK")] + [P("box", [-1.2, 4.5, 3.54], [1.3, 1.1, 0.05], "#f4f4ec"), P("box", [-1.2, 5.25, 3.53], [1.0, 1.0, 0.04], "#e86a5a", rotZ=45), P("box", [-1.2, 4.3, 3.58], [0.36, 0.7, 0.04], "#7a4c2a")] + [P("box", [-2.0 + s * 2.05, 5.0, 3.4], [0.2, 3.7, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [-2.0, 5.0 + s * 1.75, 3.4], [4.3, 0.2, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [-2.0 + s * 1.5, 1.7, 3.2], [0.2, 3.4, 0.2], "#8a5a34") for s in (-1, 1)])
SHOT("seven", 0, DI, [WHO("dadbare", 1.4, 4.4, -40, "neutralTalk", [("reachForward", 2)])], CM((-0.4, 5.2, 16.0), (-0.5, 6.4, 0), (-0.4, 5.2, 15.0), (-0.5, 6.5, 0)), DEN(big=1.6) + [props(CHALK7), LAMPL(2, 6.4, 9, 50, 13, "#ffd8a8"), LAMPL(0, 8.4, 0.5, 40, 12, "#ffc890"), MON((1.0, 9.8, -4.2), (14, -10, -4), h2=(0.7, 9.5, -3.6), l2=(16, -12, -16), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -7), hands=[[[0, -7.4, 3.4, -1.8]], [[0, 7.4, 3.4, -1.8]]], **(KIND | {"g": (-16, -10)}))], **DN)
CUT("But it can't"); L_ = LENTO("So it knocked")
SHOT("count", 0, DI, [], CM((0.4, 6.4, 16.4), (0.2, 7.0, 0), (0.3, 6.5, 15.2), (0.2, 7.0, 0)), DEN(big=1.6) + [LAMPL(2, 9, 8, 60, 14, "#ffd8a8"), MON((0.2, 8.9, 0.8), (6, 0, 0), l2=(8, 6, 20), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -8), hands=[[[0, -2.5, 3.5, 5.4]], [[0, 2.9, 3.5, 5.4]]], grip=[[[0, 20, -78, 0, 0.0, 1.5, 0], [L_, 30, -78, 0, 0.35, 1.2, 0]], [[0, -20, -78, 0, 0.0, 1.5, 0]]], **(KIND | {"g": (0, 12)}))], **DN)
CUT("So it knocked"); L_ = LENTO("And every door"); hk = [[-60, 0.9, 6.0, 9.8]]
for f_ in (10, 26, 42): hk += [[f_ - 6, 0.9, 6.0, 9.8], [f_ - 1, 0.1, 4.6, 7.6], [f_ + 2, 0.1, 4.6, 7.6]]
SHOT("askswho", 0, DT, [], CM((8.4, 4.0, 29.5), (-0.8, 6.2, 15.5), (7.6, 3.8, 28.1), (-0.8, 6.2, 15.5)), TOWN(LAMPL(3.5, 6, 23, 100, 18, "#ffdcc0"), LAMPL(-8, 12, 12, 170, 24, "#7f9fff"), *RING((0, 16, 11.5), 14, 160), MON((-1.4, 8.0, 19.1), (16, 66, 0), l2=(20, 60, 12), T=L_, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -6.4, 1.6, 18.5]], [[k[0], k[1], k[2], k[3] + 9.5] for k in hk]], grip=[[[0, 130, 24, 0, 0.3, 1.2, 0]], [[0, 205, 10, 0, 0.95, 0.15, 1]]], **KIND), hole=False, lit=(1, 0)))
CUT("And every door"); L_ = LENTO("In the morning")
SHOT("sad", 0, D, [], CM((1.6, 4.0, 30.5), (0.3, 5.8, 17.5), (1.2, 3.9, 28.1), (0.3, 5.6, 17.5)), TOWN(LAMPL(3, 6, 25.5, 60, 15, "#d8dcff"), *RING((0, 12, 15.5), 13, 200), MON((0.4, 6.8, 18.5), (10, -8, 0), h2=(0.4, 5.6, 18.9), l2=(22, -2, 8), T=L_, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -5.0, 1.5, 19.9]], [[0, 5.8, 1.5, 19.9]]], **(KIND | {"lid": [[0, 0.25], [L_, 0.5]]})), hole=False, lit=(0, 0)))
# ======== everybody home
DAYTOWN = lambda *e, **k: [x for x in TOWN(*e, night=False, **k)[1:] if x["type"] != "lamp" or x.get("keep")]
CUT("In the morning"); L_ = LENTO("The baker's wife")
SHOT("morning", 0, D2, [RIDE("baker", -5.0, 0.4, y=3.2), RIDE("kit", 0.0, 1.6, "laugh", y=3.6), RIDE("teacher", 5.0, 0.4, "bigHappy", y=3.2), RIDE("mail", -2.6, -3.0, "bigHappy", [("waveOn", 0)], y=6.0), RIDE("dadbare", 2.6, -3.0, "happyArcs", [("waveOn", 0)], y=6.0)], CM((5.0, 4.6, 51), (-1.4, 8.4, 15), (3.6, 4.4, 49), (-0.8, 8.2, 17)), DAYTOWN(WALKER((-1.5, 21), (0, 25.5), L_, hz=-10, hy=6.4, N=36, by=2.6, l=(10, 6, 0), bob=0.25, **KIND), hole=False, lit=(0, 0)), allowTouch=[["monster", "baker"], ["monster", "teacher"]], crowds=[crowd([-15, 14, -9, 27], 4, "winter", 70, 3, mood="happy", cheer=0.7), crowd([9, 14, 15, 25], 4, "winter", -60, 5, mood="happy", cheer=0.7)])
CUT("The baker's wife")
SHOT("bakerhome", 0, D2, [WHO("baker", 1.2, 9.1, -6, "happyArcs"), WHO("wife", -1.45, 9.1, 90, "happyArcs", [("holdOut", 0)])], CM((0.4, 4.3, 17.8), (-0.4, 4.6, 6), (0.2, 4.3, 16.6), (-0.4, 4.6, 6)), DAYTOWN(hole=False, lit=(0, 0)))
CUT("We got all"); m_ = F_("mail"); rr_ = _r.Random(5)
HEAP = SOFT([P("box", [0.2 + rr_.gauss(0, 1.5), 0.2 + rr_.uniform(0, 2.4) * max(0.1, 1 - k / 200), 9.6 + rr_.gauss(0, 0.9)], [0.95, 0.06, 0.62], rr_.choice(("#f6f0e0", "#ffffff", "#f0d8c0", "#d8e4f4")), rotY=rr_.uniform(0, 180), rotX=rr_.uniform(-30, 30), rotZ=rr_.uniform(-25, 25)) for k in range(190)])
SHOT("allmail", 0, D2, [K_(0.2, 9, 4, "shock", [("armsUp", 0)], y=-1.0, contactShadow=0), WHO("mail", 3.0, 7.6, -24, "laugh", [("pourOver", 0)])], CM((1.8, 3.8, 18.4), (1.0, 3.9, 6), (1.6, 3.7, 17.2), (1.0, 3.9, 6)), DAYTOWN(props(HEAP + PAPERS(14, (2.3, 8.4, 8.6), 0, 8, spread=0.9)), hole=False, lit=(0, 0)))
CUT("And Mom dropped"); p_ = F_("plate"); L_ = LENTO("That night it knocked")
SHERDS = [P("box", [-0.4, 0.75, 12.0], [0.42, 0.08, 0.34], "#f2efe8", rotY=40 * k, rough=0.25, noCollide=True, show=[p_ + 6, 9999], anim={"f0": p_ + 6, "f1": p_ + 18, "from": {"pos": [0, 0, 0]}, "to": {"pos": [1.5 * math.cos(k * 0.8), 0.0, 1.0 * math.sin(k * 0.8)]}}) for k in range(8)]
FALLP = [dict(i, show=[-50, p_ + 6], anim={"f0": p_ - 3, "f1": p_ + 6, "ease": "in", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -2.4, 0]}}) for i in PLATE(-0.4, 3.2, 12.0, False, 1.2)]
SHOT("momplate", 0, D2, [WHO("mom", -0.6, 10.4, 6, "shock", [("holdOut", -20), ("standStill", p_ + 9)], [(p_ + 8, "bigHappy"), (p_ + 26, "happyArcs")]), WHO("dadbare", 7, 11.4, None, "happyArcs", [("walk", 0), ("holdOut", p_ + 14), ("standStill", p_ + 27), ("holdOut", p_ + 27)], path=[{"f": 0, "pos": [round(7 + 0.1 * (p_ + 6), 2), 11.9]}, {"f": p_ + 6, "pos": [6.2, 10.4]}, {"f": p_ + 26, "pos": [2.25, 10.4]}]), K_(-6, 11.0, None, "laugh", [("walk", 0), ("holdOut", p_ + 16), ("standStill", p_ + 31), ("holdOut", p_ + 31)], path=[{"f": 0, "pos": [round(-7.3 - 0.1 * (p_ + 10), 2), 10.4]}, {"f": p_ + 10, "pos": [-7.3, 10.4]}, {"f": p_ + 30, "pos": [-3.65, 10.4]}])], CM((0.2, 4.2, 21.0), (-0.6, 3.9, 10), (0.0, 4.2, 23.4), (-0.7, 4.1, 10)), DAYTOWN(props(SHERDS + FALLP + [TEAR(-0.86, 4.75, 11.06, p_ + 8)]), hole=False, lit=(1, 0)), allowTouch=[['mom#0:arm', 'lathe']])
CUT("That night it knocked"); kn_ = F_("knocked"); KF = [kn_ + 13, kn_ + 22, kn_ + 31]
SHOT("allhome", 0, DI, [WHO("mom", 2.95, -3.8, 0, "happyArcs", SW), K_(7.15, -3.8, -4, "laugh", SW), WHO("dadbare", 10.3, 0.7, -80, "bigHappy", SW)], CM((4.6, 5.6, 8.3), (7.1, 3.6, -2), (4.7, 5.4, 7.9), (7.1, 3.6, -2), 64, shake=SHAKE(KF, 0.25)), HOMEIN(knock=KF, dadfood=True) + HLIGHT + [LAMPL(4, 6, 5, 40, 14, "#ffc890")], **IN)
CUT("Mom looked at me"); d_ = F_("She looked at"); y_ = F_("Yes")
SHOT("momyes2", 0, DI, [WHO("mom", 2.95, -3.8, 5, "happyArcs", SW, [(y_, "bigHappy")], look=[0.03, 0]), K_(7.15, -3.8, -5, "dotSmile", SW, look=[-0.03, 0]), WHO("dadbare", 10.3, 0.7, -80, "dotSmile", SW)], CM((3.7, 5.0, 3.6), (4.6, 3.7, -3), (4.6, 5.3, 7.4), (7.1, 3.6, -2), 62), HOMEIN(dadfood=True) + HLIGHT + [LAMPL(6, 6, 2.5, 40, 13, "#ffd0a0")], **IN)
CUT("And it turned"); L_ = LENTO("Wait I said")
SHOT("alone", 0, DT, [WHO("mom", -9.6, 9.4, 24, "worried"), K_(-6.4, 11.0, 24, "worried")], CM((2.6, 3.8, 45), (-1.8, 6.0, 9), (2.2, 3.6, 51), (-1.6, 5.8, 9)), TOWN(LAMPL(5, 6, 38, 60, 17, "#c8d0ff"), LAMPL(-6, 5, 14.5, 46, 11, "#ffb468"), *RING((0, 14, 22), 14, 230), WALKER((4.0, 18.5), (4.6, 28.0), L_, hz=-9.5, hy=7.6, N=44, l=(24, 0, 6), by=2.8, bob=0.25, **(KIND | {"lid": [[0, 0.45]]})), hole=False, lit=(1, 0)))
CUT("Wait I said"); n_ = F_("No You're")
SHOT("wait", 0, D, [K_(-4.0, -7.0, 180, "scream", [("waveOn", 0)], [(n_, "bigHappy")])], CM((-2.6, 4.8, -13.6), (-4.0, 4.7, -6), (-3.0, 4.8, -12.2), (-4.0, 4.7, -6)), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(50, (-9, 2, 0, 10, -11, -7))), FIRE, TLAMP, LAMPL(-2.4, 6, -11, 40, 11, "#ffe0c0"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
CUT("It doesn't fit"); o_ = F_("So now")
SHOT("fit", 0, DI, [WHO("mom", -9.2, -2.4, 160, "laugh", [("laughLoop", 0)]), WHO("dadbare", 0.2, -2.4, 205, "laugh", [("laughLoop", 0)])], CM((-3.2, 5.0, 5.4), (-4.0, 4.2, -6), (-3.4, 4.9, 4.6), (-4.0, 4.1, -6)), HOMEIN(open_=(-99, 1), table=False) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [FIRE, LAMPL(-3, 6.6, -1, 60, 13, "#ffd0a0"), MON((-4.0, 3.7, -7.6), (2, 0, 6), h2=(-4.0, 3.7, -7.2), l2=(2, 0, -8), T=24, hands=[[[0, -9.6, 1.6, -9.4]], [[0, 1.8, 1.6, -9.4]]], **KIND)], **IN)
CUT("So now we"); L_ = FRW(len(W)) - FRW(SHOTLIST[-1][1])
OUTTABLE = LOWER(SOFT([P("box", [0, 2.62, 23.9], [10.0, 0.26, 3.0], "#b07a48", tex=WDI), P("box", [0, 2.77, 23.9], [10.2, 0.05, 1.2], "#b8342c", tex={"kind": "fabric", "tile": 0.6})] + [P("box", [a, 1.25, 23.9 + b], [0.36, 2.5, 0.36], "#8e5c34", tex=WDI) for a, b in ((-2.1, -1), (2.1, -1), (-4.3, 1), (4.3, 1))]) + [i for x in (-3.9, 0, 3.9) for i in PLATE(x, 2.8, 23.3)] + [i for x in (-3.7, 3.7) for i in PLATE(x, 2.8, 24.5)] + [i for x in (-2, 2) for i in LANTERN(x, 2.8, 23.7, 0.8)])
SHOT("outside", 0, DT, [WHO("mom", -4.2, 20.9, 4, "happyArcs", SW), K_(0, 20.9, 0, "laugh", SW), WHO("dad", 4.2, 20.9, -4, "happyArcs", SW), WHO("baker", -7.4, 25.3, 62, "laugh", SW), WHO("teacher", 7.4, 25.3, -62, "bigHappy", SW)], CM((0.9, 5.4, 48.5), (0.0, 6.6, 20.5), (0.8, 5.8, 51.5), (0.0, 7.2, 20.5)),
  TOWN(LAMPL(-4, 5.0, 28.1, 70, 14, "#ffc080"), LAMPL(4, 5.0, 28.1, 70, 14, "#ffc080"), LAMPL(1.5, 9, 27.5, 70, 15, "#ffd8b0"), *RING((0, 18, 14.5), 15, 200), props(OUTTABLE), MON((0.2, 10.4, 18.5), (12, 2, 8), l2=(16, 0, 14), T=L_, by=1.4, bz=-5.4, hip=(0, -5, -7), hands=[[[0, -8.2, 3.4, 20.1]], [[0, 8.2, 3.4, 20.1]]], grip=[[[0, 30, 40, 0, 0.3, 0.9, 0]], [[0, -30, 40, 0, 0.3, 0.9, 0]]], **KIND), hole=False, lit=(1, 1)))
# ---- sounds: one per action, on its frame. AIR = the wind outside, HEARTH = the fire inside, PURR = him, once we know him
AIR = lambda g=0: {"type": "hx_wind", "at": 0, "dur": "shot", "gain": g}
HEARTH = lambda g=-3: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
PURR = lambda g=0: {"type": "hx_purr", "at": 0, "dur": "shot", "gain": g}


ST = {s_["id"].split("_", 1)[1]: i_ for s_, (_p, i_) in zip(shots, SHOTLIST)}
def L(id, word, k=0, end=False):
    """local frame of the k-th `word` from the start of a shot (end: when it has been said)"""
    i = [j for j in range(ST[id], len(W)) if _WS[j] == word][k]; return round((W[i]["end"] if end else W[i]["t"]) * 30) - fr(ST[id]) if end else fr(i) - fr(ST[id])
KNK = lambda fs, g=7: [snd("hx_knock", at=f, gain=g + 1.5 * k) for k, f in enumerate(fs)]
STEPS = lambda n, g=3, k0=0, m=8: [snd("hx_step", at=round(k0 + n * k), gain=g) for k in range(m)]
kn1 = L("firstnight", "knocked"); kn2 = L("allhome", "knocked"); wy = L("wife", "yes")
SFX = {
  "b": [AIR(-2), *KNK((1, 13, 24), 6)], "a": [AIR(0), *KNK((14, 32, 50), 6)], "under": [AIR(-3), snd("m_breath", at=26, gain=0)],
  "yes": [HEARTH()], "lie": [HEARTH()],
  "fog": [AIR(3), snd("m_breath", at=L("fog", "lost"), gain=1)], "hear": [AIR(2), snd("hx_hello", at=3, gain=2)],
  "teeth": [AIR(1), snd("whoosh_air", at=0, gain=2), snd("teeth", at=L("teeth", "teeth") - 5, gain=2)], "hat": [AIR(-5)],
  "everydoor": [AIR(0), *STEPS(15, 5, 6, 5)], "wife": [HEARTH(-5), *KNK((wy - 13, wy - 5), 7)],
  "mail": [AIR(0), snd("hx_paper", at=0, gain=3)], "teacher": [snd("whoosh_air", at=0, gain=0), snd("hx_paper", at=4, gain=2)], "nohomework": [snd("hx_paper", at=0, gain=-1)],
  "gran": [HEARTH(), snd("m_breath", at=L("gran", "keyhole") - 10, gain=0)], "mayor": [HEARTH(), snd("hx_knock", at=L("mayor", "knocks"), gain=8)],
  "parrot": [HEARTH(-5), snd("hx_parrot", at=L("parrot", "say"), gain=6)], "why": [AIR(2), snd("m_neck", at=10, gain=5)],
  "stuck": [AIR(-3), snd("rope_creak", at=0, gain=1), snd("rope_creak", at=42, gain=1)], "dadgoes": [AIR(-9)],
  "sledback": [AIR(-2), snd("hx_sled", at=max(0, L("sledback", "he") - 12 - 76), gain=-1)],
  "firstnight": [HEARTH(), *KNK((kn1 + 13, kn1 + 22, kn1 + 31), 7)], "chair": [HEARTH(-2)], "momyes": [HEARTH(-4)], "plate": [HEARTH(-3), snd("click", at=2, gain=-2)],
  "quieter": [HEARTH(-5), snd("hx_knock", at=6, gain=5)], "lastnight": [AIR(3), snd("m_step", at=2, gain=4), snd("m_jaw", at=L("lastnight", "is") - 10, gain=2)],
  "momcant": [HEARTH(-6)], "handle": [HEARTH(-8), snd("hx_handle", at=4, gain=8)], "open": [AIR(-1), snd("hx_door", at=L("open", "opened"), gain=6)],
  "allteeth": [AIR(-5), snd("m_breath", at=10, gain=2)], "scarf": [AIR(-3), snd("drip", at=L("scarf", "stuck"), gain=2)],
  "no": [AIR(-3)], "missing": [AIR(-6)], "lightsout": [AIR(0), snd("hx_lights", at=2, gain=8), snd("thud", at=40, gain=4)],
  "bends": [AIR(1), snd("m_neck", at=0, gain=9)], "took": [AIR(-2), snd("m_jaw", at=4, gain=6), snd("w_yell", at=L("took", "me", end=True) + 2, gain=10)],
  "run": [AIR(5), *STEPS(10, 7, 4, 5)], "dark": [snd("m_breath", at=0, gain=4), snd("drip", at=L("dark", "teeth", end=True) + 8, gain=2)],
  "smell": [snd("sniff", at=L("smell", "cookies") - 30, gain=6)],
  "wantone": [HEARTH(1), snd("pop_soft", at=1, gain=2)], "mailteach": [HEARTH(1)], "homework": [HEARTH(0), snd("whoosh_quick", at=0, gain=-3)],
  "dadthere": [HEARTH(0)], "hug": [HEARTH(0), PURR(2), snd("pillow", at=2, gain=5)], "carries": [AIR(-4), PURR(2), *STEPS(18, -2, 5, 7)],
  "seven": [HEARTH(0), PURR(-1)], "count": [HEARTH(0), PURR(1)], "askswho": [AIR(-2), snd("hx_knock", at=L("askswho", "knocked"), gain=5)], "sad": [AIR(-1), snd("breath_out", at=10, gain=5)],
  "morning": [AIR(-6), PURR(0), snd("w_bell", at=0, gain=2), snd("crowd_cheer", at=24, gain=2)], "bakerhome": [AIR(-8), snd("pillow", at=0, gain=2)],
  "allmail": [AIR(-8), snd("hx_paper", at=L("allmail", "mail") - 4, gain=4)], "momplate": [AIR(-8), snd("hx_plate", at=L("momplate", "plate") + 6, gain=8), snd("pillow", at=L("momplate", "plate") + 28, gain=5)],
  "allhome": [HEARTH(), *KNK((kn2 + 13, kn2 + 22, kn2 + 31), 5)], "momyes2": [HEARTH(-2)], "alone": [AIR(2), *STEPS(22, 1, 8, 5)], "wait": [AIR(-3)],
  "fit": [HEARTH(-2), snd("creak", at=0, gain=6)], "outside": [AIR(-7), PURR(4), snd("hx_laugh", at=0, gain=4)]}
for s_ in shots: s_["sfx"] = SFX.pop(s_["id"].split("_", 1)[1])
assert not SFX, SFX
story = {"audio": "audio/home.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 33, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
