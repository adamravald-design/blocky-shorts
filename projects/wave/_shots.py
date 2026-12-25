# ==== wave: "If We Touch Land, We All Die" (approved by the owner on 2026-12-25). Opening A (picked by the owner): on the lookout arm. STAGE: world and shots as stills.
# World: a whole city on the crest of one giant wave that travels towards +x. Colour script: turquoise + white water, warm houses; accent = gold (the Mayor's statue).
import random
SCENES["wave"] = dict(set="nightField", setParams={"ground": {"dark": "#06415e", "light": "#0b5a78", "straw": "#0b5a78", "strawCount": 0, "repeat": 14}, "houses": {"count": 0}, "groundY": -700}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 60})
D = PREMIUM("wave", "day", sky={"top": "#2f7ad0", "horizon": "#cfe6f4", "haze": "#eef6f8", "cloudLight": "#ffffff", "cloudDark": "#b4c8dc", "cloudCover": 0.22}, fog={"color": "#d4e8f2", "density": 0.0011},
            lights={"key": {"color": "#fff0d0", "intensity": 2.9, "from": [0.75, 0.7, 0.55]}}, post={"exposure": 0.82, "grade": {"saturation": 1.1}})
WD = {"kind": "wood", "tile": 3}
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def WAVE(H=110, **kw): return {"type": "wave", "still": True, "H": H, **kw}
def WAT(H=110, lip=30, **kw):
    """the wave with its lip at x = lip: 30 = right at the edge of the square, 55 = under the lookout arm"""
    h0 = H[0][1] if isinstance(H, list) else H; dx = lip - 0.505 * h0
    return WAVE(H, x=round(dx, 2), deck=[-62 - dx, -330, 25 - dx, 26], **kw)
def CITY(rect=(-58, -330, 2, -22), **kw): return {"type": "wavecity", "rect": list(rect), **kw}
def COAST(x=560, y=-111, **kw): return {"type": "coast", "still": True, "x": x, "y": y, **kw}
def DECK(x0, z0, x1, z1, gap=None, floats=True):
    """the quay of planks the front street stands on: planks, a beam round the edge, white posts with a rope, barrels that keep it afloat"""
    it, n = [], int((z1 - z0) / 1.5)
    for k in range(n): z = z0 + (k + 0.5) * (z1 - z0) / n; it.append(P("box", [(x0 + x1) / 2, -0.35, z], [x1 - x0, 0.7, 1.42], ("#d9a875", "#c4925f", "#e6bd8c", "#cf9e6a")[k * 7 % 4]))
    it += [P("box", [x1 + 0.2, -0.7, (z0 + z1) / 2], [0.7, 1.5, z1 - z0 + 0.6], "#7a4c2a", tex=WD), P("box", [(x0 + x1) / 2, -0.7, z1 + 0.2], [x1 - x0 + 0.6, 1.5, 0.7], "#7a4c2a", tex=WD)]
    posts = [(x1 - 0.2, z0 + k * 3.6) for k in range(int((z1 - z0) / 3.6) + 1)]
    for a, b in zip(posts, posts[1:] + [None]):
        if gap and gap[0] < a[1] < gap[1]: continue
        it += [P("cyl", [a[0], 1.1, a[1]], [0.22, 2.2, 0.26], "#fff4e2"), P("ball", [a[0], 2.3, a[1]], [0.34], "#e0503e", detail=2)]
        if b and not (gap and gap[0] < b[1] < gap[1]): it.append(SPAR([a[0], 1.7, a[1]], [b[0], 1.7, b[1]], 0.16, "#e8cc90"))
    for k in range(int((z1 - z0) / 5) if floats else 0):
        if gap and gap[0] - 2 < z0 + 2.5 + k * 5 < gap[1] + 2: continue
        it.append(P("cyl", [x1 + 1.3, -1.5, z0 + 2.5 + k * 5], [0.9, 3.6, 0.9], ("#e0803a", "#3f6fa8", "#d0503e")[k % 3], rotX=90))
    return SOFT(it)
def GOLDMAN(x, z, y=0, s=3.2, yaw=0):
    """the Mayor's statue of himself: a proud blocky man in a top hat, hand on hip, thumb up"""
    G = dict(metal=0.92, rough=0.28); q = _rot(x, z, yaw); c = "#e8b43c"
    B = lambda lx, ly, lz, w, h, d, **kw: P("box", [q(lx * s, lz * s)[0], y + ly * s, q(lx * s, lz * s)[1]], [w * s, h * s, d * s], c, rotY=yaw, **{**G, **kw})
    it = [P("box", [x, y + 0.9 * s, z], [4.6 * s, 1.8 * s, 3.6 * s], "#e9e2d4", rotY=yaw), P("box", [x, y + 1.95 * s, z], [5 * s, 0.3 * s, 4 * s], "#cfc4b0", rotY=yaw)]; Y = 2.1
    it += [B(-0.52, Y + 1, 0, 0.96, 2, 1), B(0.52, Y + 1, 0, 0.96, 2, 1), B(0, Y + 3, 0, 2, 2, 1), B(0, Y + 4.65, 0, 1.25, 1.2, 1.2), B(0, Y + 5.3, 0, 2.0, 0.16, 2.0), B(0, Y + 6.0, 0, 1.3, 1.3, 1.3)]
    it += [B(1.5, Y + 3.9, 0.5, 0.95, 0.95, 2.0), B(1.5, Y + 4.7, 1.3, 0.3, 0.7, 0.3), B(-1.5, Y + 3.1, 0, 0.95, 1.9, 0.95), B(0, Y + 4.42, 0.62, 0.8, 0.16, 0.1), B(0, Y + 3.2, 0.55, 0.2, 1.5, 0.1)]
    return SOFT(it)
H = lambda rx, rz, y=0: {"keys": [[0, y, rx, rz], [60, y, rx + 0.6, rz - 0.5]]}
def BOOM(z=4, x0=14, x1=74, y=1.2, bell=69):
    """the lookout: a long plank arm out over the lip of the wave, held by two slanting spars, a post with the alarm bell at its end"""
    it = [P("box", [x0 + (k + 0.5) * 2.0, y - 0.25, z], [1.9, 0.5, 5.2 + 0.25 * (k % 3)], ("#d9a875", "#c4925f", "#e6bd8c", "#cf9e6a")[k * 7 % 4]) for k in range(int((x1 - x0) / 2))]
    it += [P("box", [(x0 + x1) / 2, y - 0.85, z + s], [x1 - x0, 0.8, 0.6], "#7a4c2a", tex=WD) for s in (-2.1, 2.1)] + [SPAR([x0 + 6, y - 9, z + s], [x1 - 22, y - 1.2, z + s], 0.8, "#7a4c2a", tex=WD) for s in (-2.1, 2.1)]
    it += [P("box", [bell, y + 4.2, z - 2.2], [0.7, 8.6, 0.7], "#8a5a34", tex=WD), P("box", [bell, y + 8.2, z - 0.9], [0.6, 0.6, 3.4], "#8a5a34", tex=WD)]
    return SOFT(it)
def BELL(x, y, z, s=1.0): return SOFT([TURN([x, y, z], [[0.95 * s, -1.1 * s], [0.8 * s, -0.8 * s], [0.56 * s, 0.1 * s], [0.42 * s, 0.5 * s], [0, 0.6 * s]], "#f0b83a", metal=0.9, rough=0.28), P("ball", [x, y - 1.0 * s, z], [0.26 * s], "#7a4c2a", detail=2), P("cyl", [x, y + 0.75 * s, z], [0.08, 0.5 * s, 0.08], "#5a4632")])
ROW = (-58, -330, 26, -10)
LAND = COAST(210)
# ---- A. Out on the lookout arm: his face, and behind him the whole wave with the city on top
at(0)
S("a", at(0), D, [FACES(KIT(71, 4, 62, clips=[AT("panicStand", 0)], talk=None, blink=False, y=1.2), (0, "scream"))],
  path([((77.2, 4.4, 11.0), (66, 1.6, -4)), ((76.8, 4.4, 10.6), (66, 1.6, -4))], NORMAL + 22),
  vfx=[WAVE(110), CITY(ROW, clear=[[-26, -160, 14, -118]]), props(DECK(-14, -8, 28, 20), BOOM(), SWAY(BELL(69, 7.8, 4.3), 14, 34, 0, [69, 9, 4.3]), GOLDMAN(-6, -138, y=4, s=8, yaw=30))], dress=False, shadow={"focus": [50, 0, -10], "extent": 70})

# ============================================================ helpers for the story
import re as _re
_norm = lambda t: _re.sub(r"[^a-z']", "", t.lower().replace("\u2019", "'"))
_WS = [_norm(x["w"]) for x in W]; _POS = [0]
def AT_(phrase, k=0):
    """index of a phrase's first word, searched forward from the last hit (the script order); +k words"""
    q = [_norm(t) for t in phrase.split()]
    for i in range(_POS[0], len(_WS)):
        if _WS[i:i + len(q)] == q: _POS[0] = i; return i + k
    raise SystemExit("not in the script: " + phrase)
def LEN(a, b): return (fr(b) if b < len(W) else round(W[-1]["end"] * 30)) - fr(a)
SQ = (-40, -46, 28, 26)                                                              # the square on the crest where the story is played
def SQUARE(gap=None): return DECK(*SQ, gap=gap)
BACK = (-58, -330, 26, -54); FRONT = (-58, 34, 26, 330)                              # the city on both sides of the square
def DRESSING(avoid=()):
    """what stands about on the square: barrels, crates, lamp posts, flower tubs, fish baskets (avoid: [(x, z, radius), ...])"""
    tub = lambda x, z, c: [P("cyl", [x, 0.6, z], [0.95, 1.2, 0.8], "#7a4c2a"), P("ball", [x, 1.5, z], [1.05, 0.8, 1.05], "#4f9a48", detail=2)] + [P("ball", [x + a, 2.0, z + b], [0.26], c, detail=2) for a, b in ((-0.5, 0.3), (0.4, 0.5), (0.1, -0.4), (0.6, -0.2))]
    G = [(-34, -20, CASK(-34, -20)), (-32.4, -17.5, CASK(-32.4, -17.5, 1.4, 0.52)), (-30, -40, CRATE(-30, -40, 2.0, ry=14)), (-27.4, -41, CRATE(-27.4, -41, 1.5, ry=-20)), (-21, -30, LAMP_POST(-21, -30, h=6)), (20, -12, LAMP_POST(20, -12, h=6)), (-20, -8, LAMP_POST(-20, -8, h=6)), (-2, -43, tub(-2, -43, "#e84a5a")), (3.5, -43, tub(3.5, -43, "#ffd24a")),
         (-15, -42, tub(-15, -42, "#ff8ab0")), (22, -42, CASK(22, -42)), (20.2, -43.6, CRATE(20.2, -43.6, 1.6, ry=8)), (-13, -17, BASKET(-13, -17, 0.9, 0.8, "#c84a34")), (-10.8, -18.4, BASKET(-10.8, -18.4, 0.8, 0.8, "#8aa84a")), (14, -22, tub(14, -22, "#ffffff")), (8, -12, CRATE(8, -12, 1.5, ry=30)), (-9, -8, tub(-9, -8, "#ffd24a")), (23, -24, tub(23, -24, "#e84a5a"))]
    return SOFT([i for x, z, g in G if all(math.hypot(x - a, z - b) > r for a, b, r in avoid) for i in g])
def BASE(H=110, city=(BACK,), sq=True, extra=(), clear=None, dr=((0, 0, 99),), **kw): return [WAT(H, **kw)] + [CITY(c, seed=k + 1, **({"clear": clear} if clear else {})) for k, c in enumerate(city)] + ([props(SQUARE())] if sq else []) + ([props(*extra)] if extra else []) + ([props(DRESSING(dr))] if sq and dr != ((0, 0, 99),) else [])
def HOUSE(x, y, z, w=9, d=8, h=8, wall="#f2a48c", roof="#3f6fa8", yaw=0, door=0):
    """a toy house you can throw: walls, trim, pointed roof, windows with frames, a door, a chimney"""
    q = _rot(x, z, yaw); B = lambda lx, ly, lz, sz, c, **k: P("box", [round(q(lx, lz)[0], 3), y + ly, round(q(lx, lz)[1], 3)], sz, c, rotY=yaw, **k)
    it = [B(0, 0.35, 0, [w + 0.5, 0.7, d + 0.5], "#8a7a68"), B(0, h / 2, 0, [w, h, d], wall), B(0, h + 0.2, 0, [w + 0.9, 0.45, d + 0.9], "#fff6e6"), P("cyl", [x, y + h + 0.4 + d * 0.32, z], [0.0, d * 0.64, (w + 1.4) * 0.7072], roof, segments=4, rotY=yaw + 45, flat=True), B(w * 0.26, h + d * 0.3, -d * 0.2, [0.9, d * 0.5, 0.9], "#a8584a")]
    rows = max(1, int((h - 1.2) / 3))
    for a in range(rows):
        wy = 2.5 + a * ((h - 1.4) / rows)
        for sx in (-0.3, 0, 0.3):
            if a == 0 and sx == 0: it += [B(0, 1.9, d / 2 + 0.05, [1.8, 3.2, 0.24], roof), B(0.55, 1.9, d / 2 + 0.2, [0.2, 0.2, 0.14], GILT)]; continue
            it += [B(sx * w, wy, d / 2 + 0.04, [1.6, 1.8, 0.18], "#fff8ea"), B(sx * w, wy, d / 2 + 0.1, [1.15, 1.35, 0.18], "#ffd98a" if (a + (sx > 0)) % 2 else "#4a7a98")]
        for sz in (-0.27, 0.27): it += [B(w / 2 + 0.04, wy, sz * d, [0.18, 1.8, 1.6], "#fff8ea"), B(w / 2 + 0.1, wy, sz * d, [0.18, 1.35, 1.15], "#4a7a98" if (a + (sz > 0)) % 2 else "#ffd98a")]
    return SOFT(it)
def BOWL(x, y, z, s=1.0, steam=False):
    return SOFT([TURN([x, y, z], [[0, 0], [0.42 * s, 0], [0.5 * s, 0.1 * s], [0.86 * s, 0.62 * s], [0.78 * s, 0.62 * s], [0.4 * s, 0.14 * s], [0, 0.14 * s]], "#f4efe2", rough=0.35), P("cyl", [x, y + 0.5 * s, z], [0.74 * s, 0.06, 0.7 * s], "#e8762a", rough=0.25)] + [P("ball", [x + a * s, y + 0.54 * s, z + b * s], [0.12 * s], c, detail=2) for a, b, c in ((-0.3, 0.2, "#6ab84a"), (0.28, 0.3, "#fff0c8"), (0.1, -0.3, "#6ab84a"))])
def STEAMY(x, y, z, on=None): return {"type": "steam", "pos": [x, y, z], "count": 5, "spread": 0.5, "rise": 2.2, "size": 0.9, "period": 40, "color": "#ffffff", "opacity": 0.34, **({"on": on} if on else {})}
def TUB(x, z, y=0, duck=True):
    """a white tub on gold feet, long side along x; the water itself is vfx tubwater"""
    it = [P("box", [x, y + 1.3, z + s * 1.75], [7.0, 1.9, 0.4], "#fbf6ee", rough=0.3) for s in (-1, 1)] + [P("box", [x + s * 3.3, y + 1.3, z], [0.4, 1.9, 3.9], "#fbf6ee", rough=0.3) for s in (-1, 1)]
    it += [P("box", [x, y + 0.45, z], [6.9, 0.3, 3.8], "#efe8dc")] + [P("box", [x, y + 2.3, z + s * 1.8], [7.4, 0.24, 0.62], "#ffffff", rough=0.25) for s in (-1, 1)] + [P("box", [x + s * 3.4, y + 2.3, z], [0.62, 0.24, 4.2], "#ffffff", rough=0.25) for s in (-1, 1)]
    it += [P("ball", [x + a * 2.7, y + 0.2, z + b * 1.5], [0.36], "#e8b43c", detail=2, metal=0.9, rough=0.3) for a in (-1, 1) for b in (-1, 1)]
    if duck: it += DUCK(x + 2.3, y + 2.42, z + 1.75)
    return SOFT(it)
def DUCK(x, y, z, s=1.0): return [P("ball", [x, y + 0.24 * s, z], [0.42 * s, 0.3 * s, 0.3 * s], "#ffd23c", detail=3), P("ball", [x - 0.2 * s, y + 0.62 * s, z], [0.26 * s], "#ffd23c", detail=3), P("box", [x - 0.48 * s, y + 0.58 * s, z], [0.2 * s, 0.1 * s, 0.22 * s], "#f0762a"), P("ball", [x - 0.36 * s, y + 0.7 * s, z + 0.16 * s], [0.05 * s], "#1a1414", detail=1), P("ball", [x - 0.36 * s, y + 0.7 * s, z - 0.16 * s], [0.05 * s], "#1a1414", detail=1)]
def BATHWATER(x, z, y=0, meet=(24,), **kw): return {"type": "tubwater", "pos": [x, y + 1.95, z], "w": 6.3, "d": 3.1, "meet": list(meet), **kw}
def TELESCOPE(p, d, s=1.0):
    """a brass telescope from the eye p along the unit direction d"""
    e = lambda a: [p[i] + d[i] * a * s for i in range(3)]; ry = math.degrees(math.atan2(-d[2], d[0])); rz = math.degrees(math.asin(d[1]))
    seg = lambda a, b, r, c, **k: P("cyl", [(e(a)[i] + e(b)[i]) / 2 for i in range(3)], [r * s, (b - a) * s, r * s], c, rotZ=rz - 90, rotY=ry, order="YXZ", **k)
    return SOFT([seg(0, 0.9, 0.2, "#7a4c2a"), seg(0.85, 1.9, 0.27, "#e8b43c", metal=0.9, rough=0.25), seg(1.85, 3.1, 0.36, "#7a4c2a"), seg(3.0, 3.25, 0.44, "#e8b43c", metal=0.9, rough=0.25), seg(3.2, 3.28, 0.37, "#9fe0ff", glow=0.4, rough=0.1)])
def CASTLE(x, y, z, s=1.0):
    sand, d = "#e8c882", "#d8b46c"; it = [P("box", [x, y + 0.5 * s, z], [2.6 * s, 1.0 * s, 2.6 * s], sand)]
    for a in (-1, 1):
        for b in (-1, 1): it += [P("cyl", [x + a * 1.2 * s, y + 0.85 * s, z + b * 1.2 * s], [0.42 * s, 1.7 * s, 0.48 * s], sand), P("cyl", [x + a * 1.2 * s, y + 1.95 * s, z + b * 1.2 * s], [0.0, 0.6 * s, 0.52 * s], d)]
    it += [P("cyl", [x, y + 1.4 * s, z], [0.6 * s, 2.0 * s, 0.7 * s], sand), P("cyl", [x, y + 2.7 * s, z], [0.0, 0.8 * s, 0.72 * s], d), P("cyl", [x, y + 3.4 * s, z], [0.04 * s, 0.9 * s, 0.04 * s], "#7a4c2a"), P("box", [x + 0.3 * s, y + 3.65 * s, z], [0.6 * s, 0.36 * s, 0.04], "#e84a3a"), P("box", [x, y + 0.42 * s, z - 1.32 * s], [0.6 * s, 0.8 * s, 0.08], "#a8844a")]
    return SOFT(it)
def BUCKET(x, y, z, s=1.0, c="#e84a3a"): return SOFT([TURN([x, y, z], [[0, 0], [0.42 * s, 0], [0.56 * s, 0.9 * s], [0.48 * s, 0.9 * s], [0.36 * s, 0.1 * s], [0, 0.1 * s]], c, rough=0.4)])
def TAN(items, dx=0, dy=0, dz=0, f0=0, f1=20, ease="inOut", rot=(0, 0, 0)):
    """move a group as one body"""
    return [dict(i, anim={"f0": f0, "f1": f1, "ease": ease, "from": {"pos": [0, 0, 0]}, "to": {"pos": [dx, dy, dz]}}) for i in items] if rot == (0, 0, 0) else TUMBLE(items, f0, f1, (dx, dy, dz), tuple(t / 360 for t in rot), ease)
STATUE = dict(x=12, z=-36, s=3.6)                                                    # the gold Mayor stands on the square, near the front edge
def STAT(yaw=20, **kw): return GOLDMAN(STATUE["x"], STATUE["z"], y=0, s=STATUE["s"], yaw=yaw)
def SHOT(id, a, b, *args, **kw):
    global L; L = LEN(a, b); return S(id, a, D, *args, dress=False, **{"shadow": {"focus": [6, 0, -6], "extent": 70}, **kw})
RUN = lambda area, n, yaw, seed=1, mood="panic", **kw: crowd(list(area), n, "market", yaw, seed, mood=mood, walk=1, walkDir=yaw, run=True, march=True, speed=0.5, **kw)
SEA_AHEAD = lambda x, z=0, **kw: COAST(x, z=z, **kw)
def I(p, k=0): return AT_(p, k)
def LJ(a, phrase): _POS[0] = a; return LEN(a, AT_(phrase))   # frames from word a to a phrase later in the shot

# ---- word indices
i_on = I("on top of one"); i_land = I("And if we ever"); i_last = I("Last time we"); i_used = I("We used to"); i_now = I("Now we're on"); i_bell = I("So when the"); i_every = I("everybody runs"); i_lean = I("The city leans"); i_gran = I("Grandma never"); i_mayor = I("And the Mayor"); i_big = I("It's bigger")
i_bath = I("I just play"); i_two = I("Two ripples meet"); i_flat1 = I("flat"); i_rang = I("Then the bell"); i_ten = I("Land Ten miles"); i_left = I("We ran left"); i_right = I("We ran right"); i_five = I("Five miles"); i_house = I("Grandma's house"); i_catch = I("I caught her"); i_tele = I("Two miles I"); i_beach = I("It was a beach"); i_town = I("And behind him"); i_us = I("From us")
i_life = I("All my life"); i_mon = I("Nobody told me"); i_one = I("One mile"); i_rip2 = I("Two ripples flat"); i_flat2 = I("flat"); i_push = I("Push the statue"); i_not = I("Not the statue"); i_all = I("We all pushed"); i_soup = I("Then Grandma put"); i_boom = I("BOOM"); i_second = I("A second wave"); i_met = I("They met"); i_flat3 = I("flat"); i_soft = I("Our city came"); i_inch = I("one inch from"); i_kid = I("The kid looked"); i_nicer = I("You're way nicer"); i_what = I("What others"); END = len(W)

# ---- 1. opening A, then one long flight back until the whole wave is in the picture
L = LEN(0, i_land); shots[0]["actors"][0] = FACES(KIT(71, 4, 62, clips=[AT("panicStand", 0)], blink=False, y=1.2), (0, "scream"))
shots[0]["camera"] = FLY([((77.2, 4.4, 11.0), (66, 1.6, -4), 0), ((78.0, 4.6, 12.4), (66, 1.6, -4), 0.26), ((112, -8, 52), (40, -6, -16), 0.5), ((178, -62, 128), (6, -23, -40), 0.8), ((196, -70, 142), (4, -25, -42), 1)], NORMAL + 22)
shots[0]["vfx"][1] = CITY(BACK, clear=[[-26, -160, 14, -118]]); shots[0]["vfx"].insert(2, CITY(FRONT, seed=2)); shots[0]["shadow"] = {"focus": [20, -10, -30], "extent": 150}
# ---- 3. land ahead: he looks back at us
SHOT("land", i_land, i_last, [FACES(KIT(71.6, 4, -48, clips=[AT("panicStand", 0)], blink=False, y=1.2), (0, "scream"), (LJ(i_land, "we're all dead"), "shock"))],
  path([((64.2, 11.0, 10.4), (73.0, 1.2, 2.2)), ((65.6, 9.6, 8.8), (73.2, 1.6, 2.2))], NORMAL + 20),
  vfx=[WAVE(110), COAST(260), props(DECK(-14, -8, 28, 20), BOOM(y=1.2, bell=66.5), BELL(66.5, 7.8, 4.3))], shadow={"focus": [70, 0, 0], "extent": 70})
# ---- 4. the front street falls off
_POS[0] = i_last; f_ = LJ(i_last, "the front street"); hs = [(24, -26, "#f2a48c", "#3f6fa8", 8), (24, -15, "#9ed8d0", "#d0503e", 10), (24, -4, "#f6d08a", "#2f8a80", 7.4), (24, 7, "#a9c8f0", "#e0803a", 9)]
fall = BREAKOFF([DECK(16.6, -31, 28, 12)] + [HOUSE(x, 0, z, 9, 8.4, h, wl, rf, yaw=90) for x, z, wl, rf, h in hs], (16.6, 0), f_)
SHOT("street", i_last, i_used, [FACES(KIT(6, 4, 62, clips=[AT("panicStand", f_)], talk=True), (0, "worried"), (f_, "scream")), FACES(CHAR("girl", 4, -9, 90, clips=[AT("headGrab", f_ + 3)]), (0, "worried"), (f_ + 3, "scream")), FACES(CHAR("farmer", 7, -19, 90, clips=[AT("armsUp", f_ + 6)]), (0, "worried"), (f_ + 6, "scream"))],
  path([((52, 15, 32), (16, 0, -8)), ((49, 13, 29), (18, -3, -8))], WIDE, shake=[{"f0": f_, "f1": f_ + 16, "ampDeg": [0.7, 0.5], "mode": "alt", "decay": 0.9}]),
  vfx=[WAT(110), CITY(BACK), props(DECK(-40, -46, 16, 26)), props(fall)] + [{"type": "steam", "pos": [22, 0, z], "count": 8, "spread": 5, "rise": 6, "size": 4, "period": 44, "color": "#fff4e2", "opacity": 0.4, "on": [f_, f_ + 40]} for z in (-22, -8, 6)])
# ---- 5. Street Nine -> on the edge
j_ = LEN(i_used, i_now)
SHOT("edge", i_used, i_bell, [FACES(KIT(23.6, 1.5, 40, clips=[AT("pointUp", LJ(i_used, "Street Nine")), AT("lookDown", j_ + 2), AT("tremble", j_ + 8)]), (0, "neutralTalk"), (j_, "nervous"))],
  path([((40.0, 9.5, 14.0), (22, 2.8, 0)), ((37.5, 8.6, 12.4), (22.6, 2.2, 0.4))], NORMAL + 14),
  vfx=BASE(dr=((17, -5, 8), (22, 1, 5)), extra=(HOUSE(17, 0, -5, 9, 8.4, 8, "#f6d08a", "#d0503e", yaw=60), SIGN(20.4, 6.0, 1.2, "STREET 9", 5.4, 1.5, 40, board="#2f6a9c", color="#ffffff", frame="#fff6e6", posts=True), popped(SIGN(20.6, 7.7, 1.5, "STREET 1", 5.4, 1.5, 36, board="#d0402e", color="#ffffff", frame="#fff6e6"), j_ + 4))))
# ---- 6. the bell
SHOT("bell", i_bell, i_every, [FACES(KIT(-3.0, 1.0, 30, clips=[AT("pointUp", 4)]), (0, "nervous"))], path([((3.4, 3.0, 13.4), (0.4, 7.0, 0)), ((3.0, 3.0, 12.4), (0.4, 7.2, 0))], NORMAL + 12),
  vfx=BASE(dr=((0, 0, 8),), extra=(SOFT([P("box", [3.4, 5.6, 0], [0.7, 11.2, 0.7], "#8a5a34", tex=WD), P("box", [1.8, 10.8, 0], [4.4, 0.6, 0.6], "#8a5a34", tex=WD)]), SWAY(BELL(0.8, 8.6, 0, 1.7), 24, 22, 0, [0.8, 10.6, 0]))), shadow={"focus": [0, 0, 0], "extent": 30})
# ---- 7. everybody runs left (seen from behind the front: left = towards the back city)
RUNCAM = lambda sgn=-1: path([((-10, 6.2, -10 + sgn * 24), (7, 2.6, -10 - sgn * 4)), ((-13, 5.8, -10 + sgn * 29), (5, 2.6, -10 - sgn * 1))], WIDE - 6)
def RUNNERS(sgn, L):
    """Klerk, the farmer and the girl in front of the crowd, nearest to the camera; z mirrored about -10"""
    d, out = (180 if sgn < 0 else 0), []
    for n, x, z, v, off in (("kit", -3.0, 5, 0.50, 0), ("farmer", 2.6, 9, 0.50, 7), ("girl", -8.0, 12, 0.50, 11)):
        z0 = -10 - sgn * z; out.append(FACES(CHAR(n, x, 0, d, clips=[{"clip": "runLeaning", "at": -off}], path=[{"f": 0, "pos": [x, z0]}, {"f": L, "pos": [x, z0 + sgn * v * L]}], **({"talk": True} if n == "kit" else {})), (0, "scream")))
    return out
def RUNCROWD(sgn, seed): return [RUN((8, -44, 26, 24), 36, 180 if sgn < 0 else 0, seed), RUN((-24, 6, 5, 25) if sgn < 0 else (-24, -45, 5, -26), 17, 180 if sgn < 0 else 0, seed + 3)]
SHOT("runleft", i_every, i_lean, RUNNERS(-1, LEN(i_every, i_lean)), RUNCAM(), vfx=BASE(city=(BACK, FRONT)), crowds=RUNCROWD(-1, 3))
# ---- 8. the city leans and the wave turns
SHOT("lean", i_lean, i_gran, [], path([((150, 10, 170), (0, -14, -30)), ((165, 6, 150), (0, -14, -30))], NORMAL + 6),
  vfx=BASE(city=(BACK, FRONT), clear=[[-30, -120, 20, -90]], extra=(GOLDMAN(0, -104, s=9, yaw=60),)), heave={"keys": [[0, 0, 0, 0], [12, 0, 0, 0], [LEN(i_lean, i_gran) - 4, 1, -5, -3.5]]}, shadow={"focus": [0, -20, -40], "extent": 200})
# ---- 9. Grandma and her soup
Lg = LEN(i_gran, i_mayor)
SHOT("soup", i_gran, i_mayor, [FACES(CHAR("gran", 0, 6, 24, clips=[AT("carry", 0)]), (0, "deadpan")), FACES(KIT(-7, -3, 180, clips=[AT("runLeaning", 0)], talk=None, path=[{"f": 0, "pos": [-6, 0]}, {"f": Lg, "pos": [-6, -24]}]), (0, "scream"))],
  path([((4.8, 6.6, 16.6), (0.1, 3.5, 5)), ((3.8, 6.2, 14.4), (0.2, 3.5, 5.4))], NORMAL),
  vfx=BASE(dr=((-17, -12, 14), (8, -18, 12), (0, 4, 6), (0, -30, 12)), extra=(HELD(0, 6, 24, BOWL(0, 0, 0), 1.7, 2.3),)) + [STEAMY(0.7, 3.2, 7.55)], crowds=[RUN((-24, -30, -10.5, 6), 10, 180, 5), RUN((3, -34, 20, 0), 16, 180, 8)], heave={"keys": [[0, 0, -4, 3], [Lg, 0, -5, 4]]}, shadow={"focus": [0, 0, 2], "extent": 40})
# ---- 10. the Mayor and his statue
SHOT("mayor", i_mayor, i_big, [FACES(CHAR("mayor", 7.0, -20, 24, clips=[AT("presentPlate", LJ(i_mayor, "gold statue"))]), (0, "smug"), (LJ(i_mayor, "gold statue"), "bigHappy"))],
  path([((13.0, 2.2, -5.0), (8.2, 6.4, -22)), ((14.6, 1.8, -1.0), (9.4, 11.0, -26))], NORMAL + 10, ease="easeInOutSine"), vfx=BASE(dr=((12, -36, 11), (7, -20, 5), (14, -8, 8)), extra=(STAT(16),)), shadow={"focus": [10, 0, -28], "extent": 50})
# ---- 11. bigger than the school
SHOT("school", i_big, i_bath, [FACES(CHAR("mayor", 19, -21, 30, clips=[AT("nod", 4)]), (0, "smug")), FACES(CHAR("boy", -4.5, -22, 60, clips=[AT("lookUp", 3)]), (0, "deadpan")), FACES(CHAR("girl", -8.0, -22, 70, clips=[AT("lookUp", 6)]), (0, "worried"))],
  path([((9, 9, 23), (4, 11, -34)), ((9, 8.4, 20), (4, 11.4, -34))], NORMAL + 12), vfx=BASE(dr=((12, -36, 11), (-10, -33, 10), (9, 5, 20), (19, -21, 5), (-6, -22, 5), (6, -14, 6)), extra=(STAT(6), HOUSE(-10, 0, -33, 11, 9, 7, "#fff0d6", "#d0503e"), SIGN(-10, 6.6, -28.2, "SCHOOL", 6.2, 1.5, 0, board="#2f6a9c", color="#ffffff", frame="#fff6e6"))), shadow={"focus": [2, 0, -28], "extent": 60})
# ---- 12. the bath: what ripples do
SHOT("bath", i_bath, i_two, [FACES(KIT(-2.0, 2.0, 60, clips=[AT("sitLog", 0), AT("pointSelf", 3)], y=0.35, contactShadow=0), (0, "happyArcs"), (LJ(i_bath, "Look"), "bigHappy"))],
  path([((5.8, 6.6, 12.2), (-0.3, 2.9, 2)), ((5.0, 6.2, 10.8), (-0.2, 2.9, 2))], NORMAL + 2), vfx=BASE(dr=((0, 2, 7),), extra=(TUB(0, 2),)) + [BATHWATER(0, 2, meet=(200,))], shadow={"focus": [0, 0, 2], "extent": 30})
m1 = LEN(i_two, i_flat1)
SHOT("ripples", i_two, i_rang, [FACES(KIT(-0.2, -1.4, 0, clips=[AT("gasp", m1 + 2)], look=[0, 0.05], blink=False), (0, "dotSmile"), (m1, "bigHappy"))],
  path([((0.2, 7.2, 8.8), (0, 2.5, 1.2)), ((0.1, 6.6, 7.6), (0, 2.5, 1.2))], NORMAL + 2), vfx=BASE(dr=((0, 2, 7),), extra=(TUB(0, 2),)) + [BATHWATER(0, 2, meet=(m1,), lead=m1 - 1, amp=0.7)], shadow={"focus": [0, 0, 2], "extent": 30})
# ---- 13. the bell, land, ten miles
SHOT("rang", i_rang, i_ten, [FACES(KIT(-3.0, 1.0, 30, clips=[AT("gasp", 3)], talk=None), (0, "dotSmile"), (4, "shock"))], path([((3.0, 3.0, 11.6), (0.4, 7.0, 0)), ((2.6, 3.2, 10.2), (0.4, 7.2, 0))], NORMAL + 14),
  vfx=BASE(dr=((0, 0, 8),), extra=(SOFT([P("box", [3.4, 5.6, 0], [0.7, 11.2, 0.7], "#8a5a34", tex=WD), P("box", [1.8, 10.8, 0], [4.4, 0.6, 0.6], "#8a5a34", tex=WD)]), SWAY(BELL(0.8, 8.6, 0, 1.7), 34, 13, 0, [0.8, 10.6, 0]))), shadow={"focus": [0, 0, 0], "extent": 30})
SHOT("ten", i_ten, i_left, [FACES(KIT(63.5, 4.4, 72, clips=[AT("point", 2)], y=1.2), (0, "scream")), FACES(CHAR("gran", 58.6, 3.4, 90, clips=[AT("carry", 0)], y=1.2), (0, "worried"))],
  path([((51, 9.0, 13.5), (74, 1.5, -3)), ((53, 8.4, 12), (76, 1.5, -3.5))], NORMAL + 12), vfx=[WAVE(110), COAST(700), props(SQUARE(), BOOM(), BELL(69, 7.8, 4.3), HELD(58.6, 3.4, 90, BOWL(0, 0, 0), 1.7, 3.5))], shadow={"focus": [62, 0, 0], "extent": 60})
CALLOUT(i_ten + 1, "10", "number", sub="MILES", y=0.2)
# ---- 14. left: more land. right: more land
SHOT("left", i_left, i_right, RUNNERS(-1, LEN(i_left, i_right)), RUNCAM(), vfx=BASE(city=(BACK, FRONT)) + [COAST(620)], crowds=RUNCROWD(-1, 13), heave={"keys": [[0, 0, 0, 0], [30, 0, -3, 0]]})
SHOT("right", i_right, i_five, RUNNERS(1, LEN(i_right, i_five)), RUNCAM(1), vfx=BASE(city=(BACK, FRONT)) + [COAST(480, seed=9)], crowds=RUNCROWD(1, 23), heave={"keys": [[0, 0, 0, 0], [30, 0, 3, 0]]})
# ---- 15. five miles: the wave grows
L15 = LEN(i_five, i_house); g1 = LJ(i_five, "got taller")
SHOT("taller", i_five, i_house, [], path([((230, -92, 150), (0, -30, -30)), ((210, -138, 140), (0, -50, -30))], NORMAL + 10, ease="easeInOutSine"),
  vfx=BASE(H=[[0, 110], [g1 - 4, 112], [g1 + 12, 140], [g1 + 26, 144], [L15, 185]], city=(BACK, FRONT), clear=[[-30, -120, 20, -90]], extra=(GOLDMAN(0, -104, s=9, yaw=60),)), shadow={"focus": [0, -20, -40], "extent": 200})
CALLOUT(i_five, "5", "number", sub="MILES", y=0.2)
# ---- 16. Grandma's house slides off
L16 = LEN(i_house, i_catch); s0 = 4
SHOT("slide", i_house, i_catch, [FACES(KIT(8, 17, 130, clips=[AT("runLeaning", 0), AT("standStill", 34), AT("armsUp", 34)], path=[{"f": 0, "pos": [8, 17]}, {"f": 34, "pos": [22, 5.6]}], talk=True), (0, "shock"), (6, "scream"))],
  path([((46, 13, 24), (20, 3, -4)), ((45, 11, 22), (25, -2, -4))], NORMAL + 14, shake=HIT(s0 + 14, 0.8)),
  vfx=[WAT(150), CITY(BACK), props(SQUARE((-14, 6)), DRESSING(((21, -4, 9), (12, 11, 8))) + SOFT(CRATE(8, -21, 1.7, ry=20) + CRATE(10.2, -20, 1.4, ry=-14) + CASK(3, -8) + CASK(4.6, -9.6, 1.4, 0.52) + CRATE(-3, -28, 1.8, ry=9) + LAMP_POST(14, -30, h=6) + CASK(-6, -2) + CRATE(16, -36, 1.8, ry=30))), props(SLIDEOFF(HOUSE(20.5, 0, -4, 11, 9.5, 9, "#e8b8d0", "#8a4a78", yaw=90) + SIGN(26.0, 7.4, -4, "GRANDMA", 6, 1.4, 90, board="#8a4a78", color="#ffffff", frame="#fff6e6"), s0, 28.5, 5, 5, slide=20))], crowds=[RUN((-30, -34, 10, 18), 20, 270, 7)])
# ---- 17. by the slipper
SHOT("slipper", i_catch, i_tele, [FACES(KIT(24.3, 2, 90, clips=[AT("reachDown", 0)], lean=90, y=0.55, contactShadow=0, swing=[1.3, 9]), (0, "grittedAngry"), (10, "scream")), FACES(CHAR("gran", 28.7, 2, -90, clips=[AT("carry", 0)], lean=180, y=-1.1, contactShadow=0, swing=[17, 34, 40, 5]), (0, "deadpan"))],
  path([((42.5, -0.6, 9.0), (28.4, -3.6, 1.6)), ((40.0, -0.8, 7.8), (28.4, -3.6, 1.6))], NORMAL + 8), vfx=[WAT(150, 6), CITY(BACK), props(DECK(*SQ, gap=(-2, 6), floats=False), [dict(i, rock={"about": [28.7, -1.1, 2], "deg": 17, "period": 34, "decay": 40, "stay": 5, "axis": "x"}) for i in BOWL(30.4, -4.7, 2)])] + [STEAMY(30.4, -3.3, 2)], allowTouch=[["kit", "gran"]], shadow={"focus": [26, 0, 2], "extent": 30})
# ---- 18. the telescope
SHOT("telescope", i_tele, i_beach, [FACES(KIT(68, 4, 82, clips=[AT("scopeHold", 0)], y=1.2, blink=False), (0, "oneEye"))],
  path([((78.5, 6.6, 10.4), (69.4, 5.2, 4.2)), ((76.0, 6.2, 7.6), (69.6, 5.6, 4.3))], NORMAL), vfx=[WAT(150, 55), CITY(BACK), props(SQUARE(), BOOM(), BELL(64, 7.8, 4.3), TELESCOPE((68.95, 5.95, 4.35), (0.975, 0.12, 0.187), 0.9))], shadow={"focus": [68, 0, 4], "extent": 30})
CALLOUT(i_tele, "2", "number", sub="MILES", y=0.16)
# ---- 19. through the lens: a beach, a kid, a town running
def LENS(cam, tgt, r=1.0, dist=3.2):
    d = [tgt[i] - cam[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in d)); d = [v / n for v in d]; p = [cam[i] + d[i] * dist for i in range(3)]
    return SOFT([TURN(p, [[r, -0.02], [9, -0.02], [9, 0.02], [r, 0.02], [r, -0.02]], "#0a0806", rotZ=math.degrees(math.asin(d[1])) - 90, rotY=math.degrees(math.atan2(-d[2], d[0])), order="YXZ", noShadow=True, segments=96)])
SHORE = lambda: [COAST(0, y=-1.4, seed=4), CITY((74, -70, 130, 70), seed=6, tall=0, hill=0)]
cb, tb = (-6, 6.4, 3), (22, 2.6, 0)
SHOT("beach", i_beach, i_town, [FACES(CHAR("kid", 17, 0.6, -98, clips=[AT("waveOn", 6)]), (0, "bigHappy"))], path([(cb, tb), ((-6, 6.4, 2.9), (22, 2.6, -0.1))], TELE + 10), vfx=SHORE() + [props(CASTLE(17.5, 0, -4.2), BUCKET(14.5, 0, 3.4), LENS(cb, tb, 0.95))], shadow={"focus": [20, 0, 0], "extent": 40})
cb, tb = (-6, 8.4, 4), (34, 2.2, 0)
SHOT("town", i_town, i_us, [FACES(CHAR("kid", 13, 1.2, -98, clips=[AT("waveOn", 0)]), (0, "happyArcs"))], path([(cb, tb), ((-5.9, 8.4, 3.9), (34, 2.4, 0))], TELE + 14), vfx=SHORE() + [props(CASTLE(15.0, 0, -3.4), LENS(cb, tb, 1.1))], crowds=[RUN((26, -24, 70, 24), 70, 90, 4)], shadow={"focus": [34, 0, 0], "extent": 60})
# ---- 21. scared of the land / we were the monster
u_ = LEN(i_us, i_life)
SHOT("life", i_us, i_mon, [FACES(KIT(68, 4, 66, clips=[AT("dropArms", 0), AT("sadStand", u_ + 4)], y=1.2, blink=False), (0, "shock"), (u_ + 4, "worried"))], path([((75.8, 6.4, 9.6), (68, 5.4, 4)), ((73.4, 6.0, 7.6), (68, 5.3, 4))], NORMAL - 2), vfx=[WAT(150, 55), CITY(BACK), props(SQUARE(), BOOM(), BELL(63, 7.8, 4.3))], shadow={"focus": [66, 0, 4], "extent": 30})
SHOT("monster", i_mon, i_one, [FACES(CHAR("kid", 194, 2, -90, clips=[AT("lookUp", 0)], y=-149.6), (0, "blank"))], path([((220, -143.5, 9), (128, -106, -8)), ((212, -145.5, 6.5), (108, -92, -8))], WIDE, ease="easeOutSine"),
  vfx=[WAVE(150, x=[[0, -52], [LEN(i_mon, i_one), -44]], deck=[-20, -330, 72, 330]), CITY((-58, -330, 28, -20), tall=0.4, hill=8), CITY((-58, 20, 28, 330), seed=2, tall=0.4, hill=8), COAST(172, y=-151, seed=4), props(SQUARE(), GOLDMAN(16, 0, s=8, yaw=80), CASTLE(191, -149.6, -5.5), BUCKET(196.4, -149.6, 5.2))], shadow={"focus": [190, -149, 0], "extent": 60})
# ---- 22. one mile: the idea
m2 = LEN(i_one, i_flat2); r2 = LEN(i_one, i_rip2)
SHOT("again", i_one, i_push, [FACES(KIT(-0.2, -1.4, 0, clips=[AT("tremble", 0), AT("gasp", m2 + 4)], look=[0, 0.05], blink=False), (0, "worried"), (m2, "shock"), (m2 + 12, "bigHappy"))], path([((1.4, 6.8, 9.8), (0.2, 3.4, 0.6)), ((0.1, 5.8, 6.8), (0, 3.0, 0.9))], NORMAL + 2), vfx=BASE(dr=((0, 2, 7),), H=150, extra=(TUB(0, 2),)) + [BATHWATER(0, 2, meet=(m2,), lead=m2 - r2, amp=0.7)], shadow={"focus": [0, 0, 2], "extent": 30})
CALLOUT(i_one, "1", "number", sub="MILE", y=0.14)
# ---- 23. push the statue / not the statue
SHOT("push", i_push, i_not, [FACES(KIT(6.4, -14.5, 34, clips=[AT("pointUp", 1)], blink=False), (0, "scream"))], path([((8.5, 3.6, 1.5), (8.6, 6.6, -24)), ((8.2, 3.4, -1.5), (8.6, 7.2, -24))], NORMAL + 14), vfx=BASE(dr=((12, -36, 11), (6, -14, 7), (8, -4, 8)), H=150, extra=(STAT(6),)), shadow={"focus": [10, 0, -26], "extent": 50})
SHOT("not", i_not, i_all, [FACES(CHAR("mayor", 11.5, -26.6, 8, clips=[AT("armsUp", 1)], talk=True), (0, "scream"))], path([((16, 4.4, -13.6), (11.6, 5.2, -28)), ((15, 4.4, -15.6), (11.6, 5.2, -28))], NORMAL + 6), vfx=BASE(dr=((12, -36, 11), (13, -20, 9)), H=150, extra=(STAT(0),)), shadow={"focus": [12, 0, -28], "extent": 40})
# ---- 24. they all push
P0 = [("kit", 1.3, -31.8), ("farmer", 1.3, -36.0), ("strong", 1.3, -40.2)]; L24 = LEN(i_all, i_soup); st = LJ(i_all, "It didn't move")
SHOT("pushing", i_all, i_soup, [FACES(CHAR(n, x, z, 90, clips=[{"clip": "pushHard", "at": -7 * k}], **({"talk": True} if n == "kit" else {})), (0, "grittedAngry"), (st + 3 * k, "worried")) for k, (n, x, z) in enumerate(P0)] + [FACES(CHAR("mayor", 5.4, -25, 200, clips=[AT("headGrab", 0)]), (0, "scream"))],
  path([((-7.5, 5.6, -14.5), (3.6, 4.2, -34)), ((-6.2, 5.2, -17), (3.4, 4.0, -34))], NORMAL + 10), vfx=BASE(dr=((12, -36, 11), (0, -34, 9), (-6, -18, 9), (5, -25, 5)), H=150, extra=(STAT(0),)), shadow={"focus": [3, 0, -34], "extent": 40})
# ---- 25. the soup goes down
L25 = LEN(i_soup, i_boom); dn = LJ(i_soup, "soup down")
SHOT("soupdown", i_soup, i_boom, [FACES(CHAR("gran", -6, -30, 30, clips=[AT("carry", 0), AT("bendPick", dn - 6)]), (0, "deadpan"), (dn + 4, "angryFrown"))],
  path([((0.6, 4.2, -18.6), (-5.6, 3.2, -30)), ((-0.8, 3.0, -20.6), (-5.4, 2.2, -29))], NORMAL), vfx=BASE(dr=((-6, -30, 6), (0, -22, 7), (12, -36, 11)), H=150, extra=(TAN(HELD(-6, -30, 30, BOWL(0, 0, 0), 1.7, 2.3), dy=-2.8, dz=0.3, f0=dn - 5, f1=dn + 5),)), shadow={"focus": [-5, 0, -29], "extent": 30})
# ---- 26. BOOM: over the edge
L26 = LEN(i_boom, i_second)
SHOT("boom", i_boom, i_second, [FACES(CHAR("gran", 1.8, -34, 74, clips=[{"clip": "castForward", "at": -3}]), (0, "angryTalk"), (34, "smug")), FACES(KIT(-1.7, -30.2, 80, clips=[AT("gasp", 3)], talk=None), (0, "shock")), FACES(CHAR("mayor", 0.6, -40.4, 80, clips=[AT("headGrab", 3)]), (0, "scream"))],
  FLY([((8.5, 5.4, -3), (9.0, 7.0, -36), 0), ((9.5, 5.6, -3), (10.5, 7.0, -36), 0.14), ((22, 6.8, -3), (25, 6.0, -37), 0.5), ((13.4, 4.9, -23), (1.2, 4.1, -35), 0.84), ((12.8, 4.9, -23.6), (1.2, 4.1, -35), 1)], NORMAL + 14, shake=HIT(5, 1.6)), vfx=[WAT(150), CITY(BACK), props(SQUARE((-50, -26))), props(SLIDEOFF(GOLDMAN(12, -36, s=3.6, yaw=0), 5, 28.5, 8.3, 11, start=1.15, tip=50)), props(PUFF(4.4, 1.0, -36, 5, 18, "#fff2dc", 1.0, 5, 3)), {"type": "steam", "pos": [50, -20, -48], "count": 16, "spread": 9, "rise": 34, "size": 9, "period": 30, "color": "#ffffff", "opacity": 0.6, "on": [30, 50]}], shadow={"focus": [14, 0, -36], "extent": 60})
# ---- 27. the second wave; they meet; flat
L27 = LEN(i_second, i_met); X0 = 620
CITYHI = (BACK, FRONT)
SHOT("second", i_second, i_met, [FACES(KIT(66, 4, 118, clips=[AT("panicStand", 0)], y=1.2), (0, "scream"))], path([((57, 9.5, 12), (90, 0, -10)), ((58, 9.0, 10.5), (92, 0, -10))], NORMAL + 14),
  vfx=[WAT(150, 55), WAVE(150, x=[[0, 640], [L27, 420]], yaw=180, foam=1600, drops=300, seed=5, deck=[0, 0, 0, 0]), props(SQUARE(), BOOM(), BELL(62, 7.8, 4.3))], shadow={"focus": [66, 0, 0], "extent": 60})
i_andf = i_flat3 - 1; L28 = LEN(i_met, i_andf); hit = 20
SHOT("meet", i_met, i_andf, [], FLY([((62, -92, 330), (62, -48, -20), 0), ((62, -88, 316), (62, -22, -20), hit / L28), ((62, -92, 306), (62, -8, -20), 1)], NORMAL + 18, shake=[{"f0": hit, "f1": L28, "ampDeg": [1.8, 1.5], "mode": "alt", "decay": 0.95}]),
  vfx=[WAVE(150, x=[[0, -46], [hit, -14]], deck=[-20, -330, 72, 330]), WAVE(150, x=[[0, 330], [hit, 138]], y=-2.4, yaw=180, foam=1800, drops=300, seed=5, deck=[0, 0, 0, 0]), CITY(BACK), CITY(FRONT, seed=2), props(SQUARE()),
    {"type": "seaburst", "pos": [62, -8], "z": [-300, 300], "zc": 200, "at": hit - 1, "up": 70, "count": 1500, "size": 5, "spread": 1.1, "speed": 60}, {"type": "seaburst", "pos": [62, -14], "z": [-200, 300], "zc": 260, "at": hit, "up": 5, "g": 0.5, "drop": 70, "count": 1300, "size": 5, "spread": 1.2, "speed": 40, "seed": 3}],
  shadow={"focus": [60, -60, 0], "extent": 260})
L28b = LEN(i_andf, i_soft); fl = LEN(i_andf, i_flat3); fe = fl + 8
SHOT("flat", i_andf, i_soft, [], FLY([((128, 26, 300), (60, 20, -20), 0), ((124, 48, 280), (62, 6, -20), fe / L28b), ((120, 52, 262), (58, 0, -20), 1)], NORMAL + 14, shake=[{"f0": 0, "f1": 14, "ampDeg": [0.8, 0.6], "mode": "alt", "decay": 0.9}]),
  vfx=[WAVE(150, x=[[0, -14], [fe, -14]], flat=[[0, 0.25], [fe, 1]], deck=[-20, -330, 72, 330]), WAVE(150, x=138, y=-2.4, yaw=180, flat=[[0, 0.3], [fe - 1, 1]], foam=1800, drops=300, seed=5, deck=[0, 0, 0, 0]), CITY(BACK), CITY(FRONT, seed=2), props(SQUARE()),
    {"type": "seaburst", "pos": [62, -30], "z": [-320, 230], "zc": 0, "at": -16, "up": 120, "count": 2000, "size": 6.5, "spread": 1.0, "speed": 90}, {"type": "seaburst", "pos": [62, -20], "z": [-300, 230], "zc": 0, "at": -6, "up": 40, "count": 900, "size": 7, "spread": 2.2, "speed": 90, "seed": 3}],
  shadow={"focus": [60, -60, 0], "extent": 260})
# ---- 28. down, one inch from the sandcastle
L29 = LEN(i_soft, i_kid); ld = LEN(i_soft, i_inch) + 2
FLATSEA = lambda: WAVE(110, flat=1, y=-1.9, calm=0.6)
LANDED = lambda: [FLATSEA(), COAST(2, y=-1.65, seed=4), CITY((100, -70, 156, 70), seed=6, tall=0, hill=0, still=True)]
SHOT("inch", i_soft, i_kid, [FACES(CHAR("kid", 37.4, 1.4, -90, clips=[AT("lookUp", 0)], y=-0.25), (0, "blank"), (ld, "bigHappy")), FACES(KIT(24.6, -1.4, 90, clips=[AT("lookDown", ld), AT("breatheOut", ld + 6)], talk=None, y=0), (0, "scream"), (ld, "shock"))],
  path([((37.5, 5.8, 14.0), (29.8, 3.2, -1)), ((34.6, 2.0, 7.6), (29.2, 1.7, -1.5))], NORMAL + 8, shake=HIT(ld, 0.7)), vfx=LANDED() + [CITY(BACK), props(SQUARE((-9, 8))), {**props(CASTLE(30.45, -0.25, -1.6)), "still": True}], heave={"keys": [[0, 9, 0, 0], [ld - 6, 2.2, 0, 0], [ld, 0, 0, 0], [ld + 5, 0.35, 0, 0], [ld + 10, 0, 0, 0]]}, shadow={"focus": [30, 0, 0], "extent": 40})
# ---- 29. the kid
SHOT("kid", i_kid, i_nicer, [FACES(CHAR("kid", 34.0, 1.2, -100, clips=[AT("lookUp", 0)], y=-0.25), (0, "dotSmile")), FACES(KIT(26.4, 3.4, 92, clips=[AT("waveOn", 4)], talk=None), (0, "nervous"))], path([((41.5, 5.8, 3.4), (28, 3.9, 2.5)), ((40.4, 5.6, 3.2), (27.6, 4.0, 2.6))], NORMAL + 2), vfx=LANDED() + [CITY(BACK), props(SQUARE((-9, 8)), CASTLE(30.45, -0.25, -4.2), BUCKET(33.0, -0.25, 6.4))], shadow={"focus": [30, 0, 0], "extent": 36})
SHOT("nicer", i_nicer, i_what, [FACES(CHAR("kid", 34, 1.6, -66, y=-0.25, clips=[AT("lookUp", 0), AT("shrugOut", LJ(i_nicer, "the others"))], talk=True), (0, "bigHappy"))], path([((26.6, 7.6, 5.6), (34.1, 3.6, 1.6)), ((27.6, 7.2, 5.1), (34.1, 3.6, 1.6))], NORMAL), vfx=[COAST(2, y=-1.65, seed=4), CITY((92, -70, 148, 70), seed=6, tall=0, hill=0), props(CASTLE(37.5, -0.25, -3.4), BUCKET(38.0, -0.25, 1.6))], shadow={"focus": [34, 0, 0], "extent": 30})
# ---- 30. what others?
SHOT("others", i_what, END, [FACES(KIT(22, 1.6, 82, clips=[AT("shrugOut", 0), AT("gaspFromShrug", 19)], blink=False), (0, "worried"), (20, "scream"))], path([((29.6, 3.6, 2.4), (20, 5.2, 0.8)), ((32.4, 2.8, 2.8), (18, 6.6, 0.4))], NORMAL + 18),
  vfx=[FLATSEA(), props(SQUARE((-12, 12)))] + [v for x, H, ln, z in ((-250, 130, 90, 40), (-420, 190, 130, -150), (-560, 170, 120, 190)) for v in (WAVE(H, x=[[0, x], [60, x + 14]], len=ln, shift=-z, foam=500, foamLen=260, drops=60, y=H - 6, deck=[0, 0, 0, 0]), CITY((-60 + x, z - 60, 26 + x, z + 60), y=H - 5, hill=6, tall=0.35, seed=int(H)))], shadow={"focus": [22, 0, 2], "extent": 30})
# ---- sounds: one per action, on its frame. ROAR = the wave underneath, louder when it is the danger
ROAR = lambda g=0: {"type": "w_roar", "at": 0, "dur": "shot", "gain": g}
SEA = lambda g=0: {"type": "w_beach", "at": 0, "dur": "shot", "gain": g}
SFX = {
  "a": [ROAR(5)], "land": [ROAR(0)],
  "street": [ROAR(0), snd("w_street", at=f_, gain=9), snd("w_yell", at=LJ(i_last, "off") + 9, gain=13)],
  "edge": [ROAR(-2), snd("pop_soft", at=j_ + 4, gain=2)],
  "bell": [ROAR(-6), snd("w_bell", at=1, gain=5)],
  "runleft": [ROAR(-4), snd("w_crowd", at=0, gain=6)],
  "lean": [ROAR(5), snd("creak", at=0, gain=5)],
  "soup": [ROAR(-6), snd("w_crowd2", at=0, gain=-4)],
  "mayor": [ROAR(-8), snd("shing", at=LJ(i_mayor, "gold statue"), gain=0)],
  "school": [ROAR(-8)],
  "bath": [ROAR(-10), snd("w_ripple", at=LJ(i_bath, "Look"), gain=2)],
  "ripples": [ROAR(-10), snd("w_ripple", at=0, gain=2), snd("w_plip", at=m1, gain=1)],
  "rang": [ROAR(-6), snd("w_bell", at=1, gain=6)],
  "ten": [ROAR(0), snd("boom", at=0, gain=3)],
  "left": [ROAR(0), snd("w_crowd", at=0, gain=5)], "right": [ROAR(0), snd("w_crowd2", at=0, gain=5)],
  "taller": [ROAR(9), snd("rumble", at=g1, gain=3)],
  "slide": [ROAR(0), snd("creak", at=2, gain=6), snd("thud", at=26, gain=6), snd("w_yell", at=LJ(i_house, "edge") + 11, gain=10)],
  "slipper": [ROAR(3), snd("rope_creak", at=0, gain=4)],
  "telescope": [ROAR(-3), snd("click", at=1, gain=2)],
  "beach": [SEA(-1)], "town": [SEA(-2), snd("w_crowd2", at=LJ(i_town, "Running"), gain=0)],
  "life": [ROAR(-8), snd("breath_out", at=u_ + 4, gain=2)], "monster": [ROAR(3)],
  "again": [ROAR(-6), snd("w_ripple", at=r2, gain=3), snd("w_plip", at=m2, gain=1)],
  "push": [ROAR(-3), snd("whoosh_quick", at=1, gain=0)], "not": [ROAR(-3)],
  "pushing": [ROAR(-9), snd("w_push", at=0, gain=5)],
  "soupdown": [ROAR(-8), snd("thud", at=dn + 5, gain=1)],
  "boom": [ROAR(-3), snd("w_statue", at=5, gain=11)],
  "second": [ROAR(8), snd("splash", at=0, gain=5)],
  "meet": [ROAR(8), snd("w_meet", at=hit, gain=18)],
  "flat": [SEA(-10), snd("w_plip", at=fl + 3, gain=-2)],
  "inch": [SEA(0), snd("thud", at=ld, gain=7)],
  "kid": [SEA(-1)], "nicer": [SEA(-1)],
  "others": [ROAR(10), snd("w_scream", at=20, gain=15)]}
for s_ in shots: s_["sfx"] = SFX.pop(s_["id"].split("_", 1)[1])
assert not SFX, SFX
story = {"audio": "audio/wave.wav", "hook": {"text": "MY CITY RIDES A WAVE", "highlight": "WAVE", "y": 0.115}, "names": ["Klerk"], "sfx": [], "endHoldFrames": 34, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
