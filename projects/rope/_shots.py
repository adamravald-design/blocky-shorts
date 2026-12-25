# ==== rope: "Never Touch The Rope" (owner picked idea 1 on 2026-12-25: the start of the mountain video, another world). STAGE: three opening frames, the owner picks one.
# World: a round wooden town, crooked colourful houses, hanging over a sea of clouds from ONE giant rope that goes up out of sight.
import random
SCENES["hang"] = dict(set="nightField", setParams={"ground": {"dark": "#e9d3d6", "light": "#fff2e6", "straw": "#fff2e6", "strawCount": 0, "repeat": 14}, "houses": {"count": 0}, "groundY": -190}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 46})
D = PREMIUM("hang", "day", sky={"top": "#3d86d8", "horizon": "#ffe0c4", "haze": "#fff0e0", "cloudLight": "#ffffff", "cloudDark": "#d8b4c4", "cloudCover": 0.16}, fog={"color": "#fbe6da", "density": 0.0019},
            lights={"key": {"color": "#ffe6c0", "intensity": 2.7, "from": [0.6, 0.75, 0.75]}}, post={"exposure": 0.82, "grade": {"saturation": 1.12}})
WD = {"kind": "wood", "tile": 3}; PLK = {"kind": "wood", "tile": 5}; R_ = 19.0
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def HOME(x, z, yaw, k, w=6.4, d=5.4, h=5.0):
    """a tall narrow plank house, two storeys, the upper one bigger and leaning a little; front at local +z"""
    wall, up, roof = (("#f4c25a", "#fff1d0", "#c8463a"), ("#58b8b0", "#e8f6ee", "#e07a34"), ("#ee8a74", "#ffeadc", "#3f6a9c"), ("#8ab4e8", "#f2f6ff", "#b8433c"), ("#a8cc6c", "#fbf6dc", "#8a4a78"))[k % 5]
    q = _rot(x, z, yaw); B = lambda lx, y, lz, s, c, **kw: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], s, c, rotY=yaw, **kw); f = d / 2; h2 = 3.6
    it = [B(0, 0.3, 0, [w + 0.5, 0.6, d + 0.5], "#8d6a48", tex=WD), B(0, 0.6 + h / 2, 0, [w, h, d], wall, tex=PLK), B(0, h + 0.75, 0, [w + 1.1, 0.4, d + 1.1], "#6e4526", tex=WD), B(0, h + 0.9 + h2 / 2, 0, [w + 0.8, h2, d + 0.8], up, tex=PLK)]
    it += [B(sx * (w / 2 + 0.35), h + 0.9 + h2 / 2, f + 0.36, [0.4, h2, 0.4], "#6e4526", tex=WD) for sx in (-1, 1)] + [B(sx * w / 2, 0.6 + h / 2, f, [0.42, h, 0.42], "#6e4526", tex=WD) for sx in (-1, 1)]
    it += [B(-1.2, 2.2, f + 0.08, [1.9, 3.3, 0.2], roof, tex=WD), B(-0.5, 2.1, f + 0.26, [0.2, 0.2, 0.2], "#ffd24a", metal=0.9), B(-1.2, 4.05, f + 0.14, [2.3, 0.3, 0.4], "#fff6e4")]
    for lx, y, ff in ((1.6, 3.0, f), (-1.4, h + 2.8, f + 0.4), (1.4, h + 2.8, f + 0.4)):
        it += [B(lx, y, ff + 0.06, [1.6, 1.7, 0.16], "#fff6e4"), B(lx, y, ff + 0.12, [1.24, 1.34, 0.14], "#ffd98a", glow=0.55), B(lx, y, ff + 0.2, [0.1, 1.34, 0.08], "#fff6e4"), B(lx, y, ff + 0.2, [1.24, 0.1, 0.08], "#fff6e4"), B(lx, y - 1.0, ff + 0.4, [1.8, 0.4, 0.5], "#7a4c2a", tex=WD)]
        it += [P("ball", [q(lx + o, ff + 0.42)[0], y - 0.68, q(lx + o, ff + 0.42)[1]], [0.25], c, detail=2, soft=True) for o, c in ((-0.6, "#ff5a6a"), (-0.2, "#ffd24a"), (0.2, "#ff8ab0"), (0.6, "#ffffff"))]
    it += GABLE(x, h + 0.9 + h2, z, w + 0.8, d + 0.8, yaw, roof, up, over=0.8, tex={"kind": "strata", "tile": 0.9, "color2": "#6a3030", "strength": 1.0}, fascia="#6e4526")
    cx, cz = q(w * 0.28, -0.8); it += [P("box", [cx, h + h2 + 4.4, cz], [1.0, 4.4, 1.0], "#a8584a", tex={"kind": "stone", "tile": 1.4}, rotY=yaw), P("box", [cx, h + h2 + 6.7, cz], [1.3, 0.3, 1.3], "#7a4038", rotY=yaw)]
    return it
RING = [(a, R_ - 5.6, k) for k, a in enumerate((180, 232, 284, 128, 76))]                 # degrees round the middle; 0 = towards the camera, kept free
def HULL():
    """the round floor: planks, iron hoop, a bowl of beams below, lanterns and ropes hanging under it"""
    it = [TURN([0, 0, 0], [[0, -8.6], [3.2, -8.4], [9.5, -6.2], [15.5, -3.2], [R_ - 0.4, -1.5], [R_, -1.2], [R_, 0], [0, 0]], "#a06a3c", tex={"kind": "wood", "tile": 4}, noCollide=True),
          TURN([0, -0.62, 0], [[R_ - 0.1, -0.35], [R_ + 0.22, -0.35], [R_ + 0.22, 0.35], [R_ - 0.1, 0.35]], "#4a4e5a", metal=0.7, rough=0.4, noCollide=True)]
    for k in range(25): xw = (k - 12) * 1.5; L = 2 * math.sqrt(max(1, (R_ - 0.5) ** 2 - xw * xw)); it.append(P("box", [xw, 0.06, 0], [1.42, 0.16, L], ("#e2b078", "#d49c60", "#eec28c", "#daa86c")[k * 7 % 4], tex=WD, noCollide=True))
    for k in range(14):
        a = math.radians(k * 360 / 14 + 9); s, c = math.sin(a), math.cos(a); it += SOFT([SPAR([s * 18.6, -1.4, c * 18.6], [s * 3.4, -8.3, c * 3.4], 0.6, "#7a4c2a"), P("cyl", [s * 18.0, -4.4, c * 18.0], [0.05, 5.4], "#e8d2a0"), P("ball", [s * 18.0, -7.5, c * 18.0], [0.62, 0.78, 0.62], ("#ffcf6a", "#ff9a6a", "#8ae0d0")[k % 3], glow=0.9, detail=2)])
    it += SOFT([P("cyl", [0, -9.4, 0], [1.6, 2.2, 0.5], "#4a4e5a", metal=0.7, rough=0.4), P("ball", [0, -11, 0], [1.1], "#ffd24a", metal=0.9, rough=0.25, detail=3)])
    n = 44
    for k in range(n):                                                                        # a railing; open at the front, where the town has lost a piece of it
        a = 360 * k / n; aa = math.radians(a); s, c = math.sin(aa) * (R_ - 0.5), math.cos(aa) * (R_ - 0.5)
        if min(a, 360 - a) < 24: continue
        b = math.radians(a + 360 / n); it.append(P("box", [s, 0.95, c], [0.26, 1.9, 0.26], "#fff1d8", rotY=a, tex=WD, noCollide=True))
        if min((a + 360 / n) % 360, 360 - (a + 360 / n) % 360) >= 24: it += SOFT([SPAR([s, y, c], [math.sin(b) * (R_ - 0.5), y, math.cos(b) * (R_ - 0.5)], 0.17, "#f2d89a") for y in (1.0, 1.7)])
    return it
def KNOT():
    """where the one rope is tied: an iron ring plate and fat turns of rope in the middle of the square"""
    it = [TURN([0, 0.14, 0], [[0, 0], [3.3, 0], [3.3, 0.3], [2.9, 0.5], [0, 0.5]], "#4a4e5a", metal=0.7, rough=0.4)]
    for k, (r, y) in enumerate(((2.15, 0.95), (2.0, 1.75), (1.75, 2.5), (1.5, 3.15))): it.append(TURN([0, y, 0], [[r - 0.75, -0.45], [r, -0.42], [r + 0.3, 0], [r, 0.42], [r - 0.75, 0.45]], ("#e4c384", "#d4ae68")[k % 2], tex={"kind": "bark", "tile": 1.1}))
    return SOFT(it)
def TOWNR(skip=(), extra=()):
    it = HULL() + KNOT()
    for a, r, k in RING:
        if k not in skip: s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); it += SOFT(HOME(s * r, c * r, a + 180, k, h=5.0 + 0.7 * (k % 3)))
    for a, r in ((206, 14.5), (258, 15), (308, 15.5), (102, 15), (154, 14.5), (52, 15.5)):
        s, c = math.sin(math.radians(a)) * r, math.cos(math.radians(a)) * r; it += SOFT(LAMP_POST(s, c, lit=True, h=4.4))
    col = ("#ff6a5a", "#ffd24a", "#5ac8c0", "#ffffff", "#ff9ac0")
    for a0, a1 in ((232, 284), (128, 180), (180, 232), (76, 128)):                            # little flags between the houses
        p, q = [(math.sin(math.radians(a)) * 10.6, math.cos(math.radians(a)) * 10.6) for a in (a0, a1)]
        for k in range(9): t = (k + 0.5) / 9; it.append(P("box", [p[0] + (q[0] - p[0]) * t, 8.2 - 4 * t * (1 - t) * 1.3, p[1] + (q[1] - p[1]) * t], [0.62, 0.8, 0.06], col[k % 5], rotZ=45, rotY=(a0 + a1) / 2, noCollide=True, noShadow=True))
    return it + list(extra)
def SKYSEA(seed=1, low=-62):
    r = random.Random(seed); v = []
    for k in range(20):
        a = k * 2.399; d = 26 + 15 * math.sqrt(k) * 1.9; v.append({"type": "cloud", "pos": [math.sin(a) * d, low - r.uniform(0, 26), math.cos(a) * d - 20], "size": r.uniform(44, 84), "dark": 0.02, "rain": 0, "glow": 0.12})
    return v
def BIGROPE(top=130, x=0, z=0, y0=2.0, **kw): return {"type": "bigrope", "still": True, "x": x, "z": z, "y0": y0, "y1": top, "r": 1.15, **kw}
def DAYV(): return []
H = lambda rx, rz, y=0: {"keys": [[0, y, rx, rz], [60, y, rx + 0.6, rz - 0.5]]}

# ---- A. The town has tipped and he hangs from its edge
at(0)
S("a", at(0), D, [FACES(KIT(-0.4, R_ + 0.75, 5, clips=[AT("edgeHang", 0)], talk=None, blink=False, y=-5.6, contactShadow=0), (0, "scream")),
                  FACES(CHAR("gran", 5.4, 15.2, -10, clips=[AT("armsOff", -12)]), (0, "scream")), FACES(CHAR("boy", -6.6, 14.4, 16, clips=[AT("armsOff", -5)]), (0, "scream"))],
  path([((5.4, -4.4, 32.6), (0.1, 2.7, 12)), ((5.0, -4.3, 31.9), (0.1, 2.8, 12))], NORMAL + 12),
  vfx=[props(TOWNR()), BIGROPE()] + SKYSEA(3) + DAYV(), dress=False, heave=H(9, -11), shadow={"focus": [0, 0, 4], "extent": 40})
# ---- B. He climbs the rope; his whole town is a plate far below him
at(1)
S("b", at(1), D, [FACES(KIT(0, 1.75, 10, clips=[AT("ropeCling", 0)], talk=None, blink=False, y=48, contactShadow=0), (0, "scream"))],
  path([((3.0, 59.0, 9.2), (0.1, 50.3, 1.2)), ((2.9, 58.6, 9.0), (0.1, 50.3, 1.2))], NORMAL + 14),
  vfx=[props(TOWNR()), BIGROPE()] + SKYSEA(5, -70) + DAYV(), dress=False, shadow={"focus": [0, 20, 0], "extent": 60})
# ---- C. One finger on the rope. Everybody screams
at(2)
S("c", at(2), D, [FACES(KIT(-3.35, 1.5, 72, clips=[AT("touchRope", 0)], talk=None, blink=False), (0, "nervous")),
                  FACES(CHAR("gran", 4.9, -2.4, -24, clips=[AT("headGrab", -12)]), (0, "scream")), FACES(CHAR("baker", 7.6, 0.6, -34, clips=[AT("armsOff", -8)]), (0, "scream")), FACES(CHAR("girl", 2.9, -5.0, -8, clips=[AT("armsOff", -3)]), (0, "scream"))],
  path([((0.4, 3.9, 15.4), (-0.1, 4.9, 0)), ((0.3, 3.9, 14.8), (-0.1, 4.9, 0))], NORMAL + 8),
  vfx=[props(TOWNR()), BIGROPE()] + SKYSEA(7) + DAYV(), dress=False, heave=H(0, 4), shadow={"focus": [0, 0, 0], "extent": 36})
story = {"audio": "audio/rope.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
