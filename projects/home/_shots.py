# ==== home: "Never Tell It Someone Is Missing" (script approved by the owner 2026-12-26; "the monster needs to look shit scary"). STAGE: the monster, then three opening pictures.
# World: a small snowed-in town at night at the edge of a black forest. Colour script: blue-black night, one warm light at a time.
SCENES["home"] = dict(set="nightField", setParams={"ground": {"dark": "#8c9cc0", "light": "#dfe8f8", "straw": "#c8d4ec", "strawCount": 0, "repeat": 9}, "houses": {"count": 0}}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 40})
D = PREMIUM("home", "inside", post={"exposure": 1.35, "bloom": {"strength": 0.12, "radius": 0.5, "threshold": 0.95}, "grade": {"saturation": 1.02}}, lights={"hemi": {"sky": "#32467c", "ground": "#1c2236", "intensity": 0.42}, "key": {"color": "#8aa8f0", "intensity": 0.8, "from": [-0.6, 0.7, -0.5], "shadow": True}}, env={"intensity": 0.12}, fog={"color": "#0c1226", "density": 0.012}, sky={"top": "#04060f", "horizon": "#141d3a", "haze": "#1a2446", "cloudCover": 0.0, "cloudLight": "#1a2444", "cloudDark": "#0a1022"})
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
def ROOMY(B, w, d, h, wall, wx=0.26, wy=3.9, ww=2.7, wh=2.7, r=3.6):
    """the front of a house with a real hole for the window and a warm room behind it, so that somebody can stand there"""
    x0, a, b, z = -w / 2, w * wx - ww / 2, w * wx + ww / 2, d / 2 - 0.2; W_ = "#d8a060"
    P4 = lambda u0, u1, v0, v1: B((u0 + u1) / 2, (v0 + v1) / 2, z, [u1 - u0, v1 - v0, 0.4], wall, tex=WDS)
    return [B(0, h / 2, -r / 2, [w, h, d - r], wall, tex=WDS), P4(x0, a, 0, h), P4(b, w / 2, 0, h), P4(a, b, 0, wy - wh / 2), P4(a, b, wy + wh / 2, h)] + [B(s * (w / 2 - 0.2), h / 2, d / 2 - r / 2, [0.4, h, r], wall, tex=WDS) for s in (-1, 1)] + [B(0, h / 2, d / 2 - r + 0.1, [w - 0.8, h, 0.2], W_, tex=WDS, glow=0.12), B(0, h - 0.1, d / 2 - r / 2, [w - 0.8, 0.2, r - 0.4], "#8a6040")]
def COTTAGE(x, z, w=11, d=9, h=7.2, yaw=0, wall="#6a5648", roof="#eef4fe", seed=1, lit=(1, 0), door="#7a2a24", open_=False, hole=False):
    """a wooden house under heavy snow: planks, posts, a door with a step and a lantern, two windows with crossbars, icicles, chimney. lit = the window right of the door, the window upstairs"""
    q = _rot(x, z, yaw); rr = _r.Random(seed); B = lambda lx, y, lz, sz, c, **k: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], sz, c, rotY=yaw, **k); BL = lambda lx, y, lz, a, b, c, **k: LUMP(q(lx, lz)[0], y, q(lx, lz)[1], a, b, c, rotY=yaw, **k)
    it = [B(0, 0.5, 0, [w + 0.5, 1.0, d + 0.5], "#6c6a72", tex={"kind": "stone", "tile": 2.0}), *([B(0, h / 2, 0, [w, h, d], wall, tex=WDS)] if not hole else ROOMY(B, w, d, h, wall))] + [B(sx * w / 2, h / 2, sz * d / 2, [0.5, h, 0.5], "#3c2c24", tex=WDS) for sx in (-1, 1) for sz in (-1, 1)]
    def win(lx, wy, on, ww=2.1, wh=2.1):
        g_ = dict(glow=0.95) if on else dict(rough=0.15)
        return [B(lx + sx * (ww / 2 + 0.12), wy, d / 2 + 0.1, [0.26, wh + 0.5, 0.26], "#cfc6b8") for sx in (-1, 1)] + [B(lx, wy + sy * (wh / 2 + 0.12), d / 2 + 0.1, [ww, 0.26, 0.26], "#cfc6b8") for sy in (-1, 1)] + [B(lx, wy, d / 2 + 0.12, [ww, wh, 0.1], "#ffc470" if on else "#0c1220", name="PANE", **g_), B(lx, wy, d / 2 + 0.2, [0.14, wh, 0.1], "#cfc6b8"), B(lx, wy, d / 2 + 0.2, [ww, 0.14, 0.1], "#cfc6b8"), B(lx, wy - wh / 2 - 0.34, d / 2 + 0.3, [ww + 0.9, 0.24, 0.6], "#8a8078"), BL(lx, wy - wh / 2 - 0.2, d / 2 + 0.34, ww / 2 + 0.36, 0.17, 0.3)] + [B(lx + s * (ww / 2 + 0.75), wy, d / 2 + 0.08, [0.8, wh + 0.4, 0.14], door, tex=WDS) for s in (-1, 1)]
    if not open_: it += [B(-w * 0.2, 2.7, d / 2 + 0.06, [2.9, 4.6, 0.24], "#cfc6b8"), B(-w * 0.2, 2.6, d / 2 + 0.16, [2.3, 4.2, 0.2], door, tex=WDS), B(-w * 0.2 + 0.8, 2.5, d / 2 + 0.32, [0.2, 0.2, 0.2], GILT, metal=0.9, rough=0.3)] + [B(-w * 0.2, yy, d / 2 + 0.28, [1.6, 0.12, 0.06], "#4c1814") for yy in (1.4, 3.6)]
    it += [B(-w * 0.2, 0.3, d / 2 + 1.0, [3.6, 0.6, 1.8], "#77757e", tex={"kind": "stone", "tile": 1.6}), BL(-w * 0.2 - 1.2, 0.62, d / 2 + 1.1, 0.9, 0.2, 0.7)]
    if not hole: it += win(w * 0.26, 3.9, lit[0], 2.7, 2.7)
    else: it += [dict(i) for i in win(w * 0.26, 3.9, 1, 2.7, 2.7) if i.get('name') != 'PANE']
    it += win(0, h + d * 0.27, lit[1], 1.5, 1.5)
    it += GABLE(x, h, z, w, d, yaw, roof, wall, over=1.1, tex={"kind": "grit", "tile": 5, "strength": 0.3}, fascia="#3c2c24")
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
        it.append(LUMP(x, -0.25, z, rr.uniform(2, 5), rr.uniform(0.5, 1.2), rr.uniform(1.6, 3.4), rotY=rr.uniform(0, 180)))
    return SOFT(it)
def SNOWING(n=150, box=(-16, 16, 0, 26, -8, 18), seed=5, T_=240):
    rr = _r.Random(seed); o = []
    for k in range(n):
        x, y, z = rr.uniform(*box[0:2]), rr.uniform(*box[2:4]), rr.uniform(*box[4:6]); v = rr.uniform(0.045, 0.08) * T_
        o.append(P("ball", [x, y, z], [rr.uniform(0.04, 0.085)] * 3, "#f4f8ff", detail=1, glow=0.35, noShadow=True, noCollide=True, soft=True, anim={"f0": 0, "f1": T_, "ease": "linear", "from": {"pos": [0, v / 2, 0]}, "to": {"pos": [rr.uniform(-2, 2), -v / 2, 0]}}))
    return o
WALLS = ("#5c4a40", "#4c5648", "#6a4a40", "#4a5262", "#5e5644")
def STREET(hole=True, lit=(1, 0), near=True):
    it = COTTAGE(0, 0, hole=hole, lit=lit, seed=1)
    for k, (x, z, yaw, w) in enumerate(((-17, -3, 12, 10), (17.5, -4, -12, 10), (-33, 1, 24, 11), (34, -1, -22, 11), (-9, -21, 6, 10), (12, -23, -8, 11))): it += COTTAGE(x, z, w=w, yaw=yaw, wall=WALLS[k % 5], seed=k + 4, lit=((0, 0), (1, 0), (1, 1), (0, 1), (0, 1), (1, 0))[k], door=("#2c4a5e", "#5e5a2a", "#5e2c4a", "#2a5e48")[k % 4])
    return it + SOFT(LAMP_POST(9.6, 9.5, True)) + DRIFTS(avoid=((-9, 9, -8, 26),)) + FOREST()
NIGHTAIR = [SKYN([-60, 150, -420, 34], count=500)]
def TOWN(*extra, hole=True, lit=(1, 0)): return NIGHTAIR + [{**props(STREET(hole, lit)), "still": True}, props(SNOWING()), LAMPL(9.6, 6.0, 9.5, 46, 17, "#ffc888")] + ([LAMPL(2.9, 6.0, 3.4, 60, 10, "#ffb050"), LAMPL(2.9, 3.6, 5.6, 14, 7, "#ffb050")] if hole else []) + list(extra)
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
# ---- A: the street: he bends over our house and knocks with one finger; Klerk in the little window
S("a", at(0), D, [FACES(KIT(2.75, 3.1, -4, talk=None, blink=False), (0, "scream"))], path([((1.4, 2.6, 30), (-1.0, 8.7, 0)), ((1.3, 2.6, 29.6), (-1.0, 8.7, 0))], NORMAL),
  vfx=TOWN(LAMPL(-0.5, 2.6, 14, 80, 19, "#dfe6ff"), LAMPL(-13, 24, 3, 260, 34, "#7f9fff"), LAMPL(12, 22, -10, 260, 34, "#7f9fff"), LAMPL(2.8, 3.6, 7.6, 9, 6, "#ffcf98"),
    KNOCK(head=[[0, 0.4, 12.7, 7.8]], look=[[0, 24, 6, -12]], mouth=[[0, 0.24]], pupil=[[0, 0.03]], gaze=[[0, 4, 4]], body=[[0, 0, 17.4, -4.2]], hip=[[0, -1, 6.5, -11]], hands=[[[0, -6.45, 5.1, 7.8]], [[0, 6.0, 10.3, 3.2]]], grip=[[[0, 118, 16, 0, 0.95, 0.15, 1]], [[0, 6, 34, -14, 0.42, 1.2, 0]]])), dress=False)
# ---- B: from inside: Klerk's face big, and right behind him, in the window, the face
WPAPER = dict(tex={"kind": "fabric", "tile": 1.2}); IN_ = "#7a4a34"
S("b", at(1), D, [FACES(KIT(0.7, 7.2, 14, talk=None, blink=False), (0, "scream"))], path([((1.9, 5.1, 13.1), (0.9, 6.0, 0)), ((1.9, 5.1, 12.9), (0.9, 6.0, 0))], NORMAL),
  vfx=NIGHTAIR + [props([P("box", [-7.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [9.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [1.0, 1.0, 3], [9, 3.0, 0.5], IN_, **WPAPER), P("box", [1.0, 13.2, 3], [9, 5.2, 0.5], IN_, **WPAPER), P("box", [1.0, 2.55, 3.4], [8.6, 0.4, 1.2], "#d8cfc0"), P("box", [0, 0.1, 8], [24, 0.2, 10], "#6a4a34", tex=WDS)] + [P("box", [x, 6.5, 3.3], [0.5, 7.8, 0.4], "#d8cfc0") for x in (-3.0, 5.0)] + [P("box", [1.0, 10.5, 3.3], [8.5, 0.5, 0.4], "#d8cfc0")] + SNOWING(60, (-4, 6, 0, 14, -1, 2.6)) + FOREST()),
    LAMPL(3.6, 5.6, 12.6, 62, 9, "#ffd8b0"), LAMPL(-2.4, 7.5, 11, 26, 9, "#ffb878"), LAMPL(1.4, 1.5, 4.8, 42, 14, "#dfe6ff"), LAMPL(-9, 14, 0, 160, 26, "#7f9fff"), LAMPL(9, 12, -6, 160, 26, "#7f9fff"),
    KNOCK(head=[[0, 1.9, 7.9, -1.0]], look=[[0, 6, 4, 13]], mouth=[[0, 0.26]], pupil=[[0, 0.03]], gaze=[[0, -4, -6]], body=[[0, 0.6, 12.4, -7.5]], hip=[[0, 0.6, 4.5, -12]], hands=[[[0, -4.0, 5.0, 1.4]], [[0, 6.5, 6.2, 1.2]]], grip=[[[0, 34, -28, -30, 0.5, 1.2, 0]], [[0, -34, -28, 30, 0.5, 1.2, 0]]])], dress=False)
# ---- C: the whole street from far away: a man-high door, a thing taller than the roofs, the moon behind him
S("c", at(2), D, [FACES(KIT(2.75, 3.1, 0, talk=None, blink=False), (0, "scream"))], path([((9, 3.0, 40), (-1.8, 9.9, 0)), ((8.8, 3.0, 39.6), (-1.8, 9.9, 0))], NORMAL),
  vfx=[dict(NIGHTAIR[0], moon=[-166, 190, -420, 80])] + TOWN(LAMPL(1, 3, 17, 110, 24, "#dfe6ff"), LAMPL(-16, 26, 0, 340, 36, "#7f9fff"), LAMPL(12, 26, -10, 300, 36, "#7f9fff"))[1:] + [
    KNOCK(head=[[0, -1.0, 12.9, 8.4]], look=[[0, 22, 16, 12]], mouth=[[0, 0.9]], pupil=[[0, 0.03]], body=[[0, -5, 18.6, -2.5]], hip=[[0, -6.5, 7, -9]], hands=[[[0, -10.5, 1.2, 10]], [[0, 6.0, 10.3, 3.2]]], grip=[[[0, 20, 20, 0, 0.3, 1.2, 0]], [[0, 6, 34, -14, 0.42, 1.2, 0]]])], dress=False)
# ---- D: the last scene: the same monster, eyes big, sitting in the snow outside our door
S("d", at(3), D, [FACES(KIT(-3.6, 12.6, 24, talk=None, blink=False), (0, "happyArcs"))], path([((1.4, 4.2, 28), (-0.6, 6.4, 6)), ((1.4, 4.2, 27.7), (-0.6, 6.4, 6))], NORMAL),
  vfx=TOWN(LAMPL(-2.5, 5.0, 19, 85, 20, "#ffdcb8"), LAMPL(4.5, 3.0, 15, 40, 14, "#ffb468"), LAMPL(-13, 24, 3, 160, 34, "#7f9fff"), LAMPL(12, 22, -6, 160, 34, "#7f9fff"),
    KNOCK(head=[[0, 2.0, 6.0, 10.2]], look=[[0, 8, -14, 15]], mouth=[[0, 0]], pupil=[[0, 1]], big=[[0, 1]], lid=[[0, 0.2]], gaze=[[0, -10, -8]], body=[[0, 3.4, 9.4, 4.4]], hip=[[0, 3.8, 3, 1.4]], hands=[[[0, -6.6, 0.7, 7.0]], [[0, 8.0, 0.7, 11.0]]], grip=[[[0, 30, 0, 0, 0.3, 0.8, 0]], [[0, -30, 0, 0, 0.3, 0.8, 0]]])), dress=False)
story = {"audio": "audio/home.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
