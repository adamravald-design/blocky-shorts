# ==== strong: "I Get Twice As Strong Every Night" (owner approved the idea 2026-12-25). STAGE: three opening frames, the owner picks one.
# World: Maple Street, a neat autumn suburb: clapboard houses, white fences, red and gold trees, one road that runs straight to the sleeping mountain.
SCENES["maple"] = dict(set="nightField", setParams={"ground": {"dark": "#6f9440", "light": "#90b452", "straw": "#c8b050", "strawCount": 500, "repeat": 60}, "houses": {"count": 0}, "groundY": -0.05}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, -4], "extent": 40})
D = PREMIUM("maple", "day", sky={"top": "#3f8ae0", "horizon": "#cfe8f6", "haze": "#eef4f2", "cloudLight": "#ffffff", "cloudDark": "#b4c8e0", "cloudCover": 0.14}, fog={"color": "#d4e6ee", "density": 0.0022},
            lights={"key": {"color": "#ffeccc", "intensity": 2.7, "from": [0.55, 0.85, 0.8]}}, post={"exposure": 0.8, "grade": {"saturation": 1.1}})
import random
WD = {"kind": "wood", "tile": 3}; CLAP = {"kind": "strata", "tile": 1.1, "color2": "#e8e0d0", "strength": 0.8}; ROOFT = {"kind": "strata", "tile": 0.9, "color2": "#4a4a58", "strength": 1.1}
AUT = (["#e8602a", "#d8481e", "#f08a30", "#c23a1c"], ["#f2b430", "#e89a20", "#f8cc50", "#d88418"], ["#c8322a", "#e04a30", "#a82420", "#f06a3c"], ["#8ab04a", "#b8b848", "#d8c050", "#6f9a40"])
WALLC = ("#f8e2a8", "#a8d4e8", "#f4b8a8", "#f6f2e8", "#b8dcae", "#d8c4ec")
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def HOUSE(x, z, yaw, k, w=13, d=10, h=8.4, hole=False, door=True):
    """a clapboard house, front at local +z: porch, windows with frames and shutters, a door (hole = the door is gone), a gable roof, a chimney"""
    q = _rot(x, z, yaw); wall = WALLC[k % 6]; sh = ("#2f6a8a", "#c84a3a", "#3f7a52", "#3a4a7a")[k % 4]; f = d / 2
    B = lambda lx, yy, lz, s, c, **kw: P("box", [round(q(lx, lz)[0], 3), yy, round(q(lx, lz)[1], 3)], s, c, rotY=yaw, **kw)
    it = []
    if hole:                                                                        # front wall in pieces round the doorway (4.2 wide, 7 high), a lit hall behind
        it += [B(-(w / 4 + 1.05), h / 2, 0, [w / 2 - 2.1, h, d], wall, tex=CLAP), B(w / 4 + 1.05, h / 2, 0, [w / 2 - 2.1, h, d], wall, tex=CLAP), B(0, (h + 7) / 2, 0, [4.2, h - 7, d], wall, tex=CLAP)]
        it += [B(0, 3.5, -f + 0.4, [4.2, 7, 0.4], "#f2c878"), B(0, 0.45, 0, [4.2, 0.2, d], "#a8683c", tex=WD), B(-0.9, 4.6, -f + 0.7, [1.3, 1.6, 0.1], "#5a8ab0"), B(-0.9, 4.6, -f + 0.66, [1.6, 1.9, 0.1], "#fffaf0")]
    else:
        it += [B(0, h / 2, 0, [w, h, d], wall, tex=CLAP)]
        it += [B(0, 3.4, f + 0.1, [3.4, 6.2, 0.24], "#fffaf0"), B(0, 3.3, f + 0.2, [2.8, 5.7, 0.22], sh, tex=WD), P("ball", [q(1.0, f + 0.45)[0], 3.2, q(1.0, f + 0.45)[1]], [0.18], GILT, metal=0.9, rough=0.25)] if door else []
    for a in (-1, 1):                                                                # windows
        wx = a * (w / 2 - 2.2)
        it += [B(wx, 4.4, f + 0.08, [2.5, 3.1, 0.2], "#fffaf0"), B(wx, 4.4, f + 0.16, [2.0, 2.6, 0.16], "#5a7c94", rough=0.12, metal=0.2), B(wx, 4.4, f + 0.26, [0.14, 2.6, 0.08], "#fffaf0"), B(wx, 4.4, f + 0.26, [2.0, 0.14, 0.08], "#fffaf0"), B(wx, 2.6, f + 0.35, [2.7, 0.5, 0.7], "#fffaf0")]
        it += [B(wx + s * 1.62, 4.4, f + 0.12, [0.62, 3.1, 0.16], sh, tex=WD) for s in (-1, 1)] + [B(wx - 0.9 + j * 0.6, 3.05, f + 0.4, [0.45, 0.5, 0.45], ("#e84a5a", "#f8c040", "#ffffff", "#e86aa0")[(j + k) % 4]) for j in range(4)]
    it += [B(0, 0.2, 0, [w + 0.5, 0.5, d + 0.5], "#b8b0a4", tex={"kind": "stone", "tile": 3}), B(0, 0.22, f + 1.7, [6.4, 0.44, 3.2], "#d8c8b0", tex=WD), B(0, 0.1, f + 3.7, [4.6, 0.22, 0.9], "#c8b8a0", tex=WD)]
    it += [B(w / 2 - 2.6, h + 5.2, -1, [1.5, 4.5, 1.5], "#b8583c", tex={"kind": "brick", "tile": 2} if False else {"kind": "stone", "tile": 2})]
    return it + GABLE(x, h, z, w, d, yaw, ("#5a5a6e", "#7a4438", "#4a5e6e")[k % 3], wall, over=0.8, tex=ROOFT, fascia="#fffaf0")
def PICKET(x0, z0, x1, z1, h=2.3):
    """a white picket fence between two points"""
    n = max(2, round(math.hypot(x1 - x0, z1 - z0) / 0.72)); yaw = -math.degrees(math.atan2(z1 - z0, x1 - x0)); L = math.hypot(x1 - x0, z1 - z0); it = []
    for i in range(n + 1):
        u = i / n; X, Z = x0 + (x1 - x0) * u, z0 + (z1 - z0) * u; it += [P("box", [X, h / 2, Z], [0.42, h, 0.12], "#fffdf6", rotY=yaw), P("box", [X, h, Z], [0.3, 0.3, 0.12], "#fffdf6", rotY=yaw, rotZ=45, order="YXZ")]
    return it + [P("box", [(x0 + x1) / 2, yy, (z0 + z1) / 2], [L, 0.2, 0.1], "#f0ece0", rotY=yaw) for yy in (0.7, 1.7)]
def LEAVES(seed, n, x0, x1, z0, z1, y=0.06):
    r = random.Random(seed); return SOFT([P("box", [r.uniform(x0, x1), y + r.uniform(0, 0.05), r.uniform(z0, z1)], [r.uniform(0.16, 0.34), 0.03, r.uniform(0.16, 0.3)], AUT[r.randrange(3)][r.randrange(4)], rotY=r.uniform(0, 360), noShadow=True) for _ in range(n)])
def MOUNTAIN(x=0, z=-250, s=1.0):
    """far away at the end of the road: the giant asleep (only a mountain here; two closed-eye ledges if you know)"""
    it = [P("cyl", [x + dx * s, h * s / 2 - 4, z + dz * s], [r1 * s, h * s, r2 * s], c, segments=sg, flat=True, rotY=ry, noShadow=True, noCollide=True) for dx, dz, h, r1, r2, sg, ry, c in
          ((0, 0, 104, 9, 72, 9, 10, "#8a9ab4"), (-46, 14, 62, 6, 46, 8, 40, "#7f93ac"), (50, 10, 70, 7, 50, 8, 5, "#8396b0"), (-92, -10, 50, 6, 44, 7, 22, "#90a2ba"), (98, -6, 54, 6, 46, 7, 60, "#90a2ba"))]
    return it + [P("cyl", [x, 88 * s, z], [9 * s, 24 * s, 24 * s], "#f6fafc", segments=9, flat=True, rotY=10, noShadow=True, noCollide=True)]
def ROAD():
    it = [P("box", [0, 0.02, -70], [11, 0.1, 220], "#5c606c", tex={"kind": "grit", "tile": 6, "strength": 0.8}, rough=0.95)] + [P("box", [0, 0.09, 30 - 7 * i], [0.4, 0.03, 3.2], "#f8d860", noShadow=True) for i in range(26)]
    for s in (-1, 1): it += [P("box", [s * 5.8, 0.14, -70], [0.6, 0.32, 220], "#d0ccc4"), P("box", [s * 8.0, 0.1, -70], [3.8, 0.22, 220], "#dcd4c6", tex={"kind": "flag", "tile": 4})]
    return SOFT(it)
def POST(x, z, side): return [P("cyl", [x, 4.2, z], [0.13, 8.4, 0.2], "#2f4a4a", metal=0.4), P("box", [x - side * 0.9, 8.3, z], [2.0, 0.16, 0.16], "#2f4a4a"), P("ball", [x - side * 1.8, 7.9, z], [0.5], "#fff4d0", glow=0.3, detail=2)]
def MAILBOX(x, z, c="#d8402c"): return [P("box", [x, 1.2, z], [0.24, 2.4, 0.24], "#8a6a48", tex=WD), P("box", [x, 2.7, z], [0.8, 0.8, 1.4], c), P("box", [x + 0.46, 3.0, z + 0.3], [0.08, 0.7, 0.16], "#f8d860")]
def STREET(k0=0, near=True):
    """the road runs away from the camera; houses on both sides look at it"""
    it = ROAD() + MOUNTAIN() + LEAVES(3, 260, -13, 13, -40, 14)
    for i in range(5):
        z = -14 - 19 * i
        for s in (-1, 1):
            it += HOUSE(s * 19.5, z, -s * 90, k0 + i * 2 + (s > 0)); it += PICKET(s * 11.0, z - 8.6, s * 11.0, z - 1.8) + PICKET(s * 11.0, z + 1.8, s * 11.0, z + 8.6) + TREE(s * 12.8, z + 9.4, 3.4, 9.5, AUT[(i + (s > 0) * 2) % 4], seed=i * 2 + (s > 0) + 1, count=3000)
            if i < 3: it += POST(s * 6.7, z + 4, s) + MAILBOX(s * 9.6, z + 2.6, ("#d8402c", "#2f6ab0")[i % 2])
    for i in range(12): it += TREE((-1) ** i * (32 + 7 * (i % 3)), -8 - 9 * i, 5.0, 13, AUT[i % 4], seed=20 + i, count=2200)
    return it
def SKYV(): return [{"type": "groundfog", "area": [-60, -190, 60, -120], "count": 14, "size": 26, "opacity": 0.10, "color": "#eef6fa", "y": 4}]
def DAY(w, n, x=0.5, y=0.13): CALLOUT(w, f"DAY {n}", "number", x=x, y=y, dur=50)

# ---- A. DAY 4: he only wanted to open the door. It is in his hand; Mom stands in the hole
at(0); hz = -6.0; f = hz + 5.0
S("a", at(0), D, [FACES(KIT(-1.05, 6.4, 4, clips=[AT("shrugOut", -20)], talk=None, blink=False), (0, "nervous")), FACES(CHAR("mom", 0.9, f + 1.2, 0, clips=[AT("armsOff", -14)], y=0.44), (0, "scream"))],
  path([((0.7, 5.6, 19.0), (0.6, 4.7, 0)), ((0.65, 5.5, 18.4), (0.6, 4.7, 0))], NORMAL),
  vfx=[props(HOUSE(0.6, hz, 0, 3, w=19, h=11.5, hole=True) + LEAVES(5, 120, -12, 12, 2, 13) + PICKET(-14, 3.4, -4.2, 3.4) + PICKET(6.2, 3.4, 14, 3.4) + TREE(-13.5, -2, 4, 11, AUT[0], seed=4, count=3600) + TREE(14, -1, 4, 11, AUT[1], seed=6, count=3600)
             + SOFT([P("box", [0.6, 0.1, 7], [5, 0.16, 12], "#d8ccb8", tex={"kind": "flag", "tile": 4})]
                    + [P("box", [2.95, 3.75, 6.7], [3.4, 6.4, 0.34], "#d8402c", tex=WD, rotZ=-9), P("box", [3.18, 5.25, 6.92], [2.2, 2.0, 0.1], "#b8301e", rotZ=-9), P("box", [2.74, 2.35, 6.92], [2.2, 2.2, 0.1], "#b8301e", rotZ=-9), P("ball", [1.6, 3.1, 7.05], [0.24], GILT, metal=0.9, rough=0.2, detail=2)]
                    + [P("box", [4.65 + 0.5 * a, 3.4 + a * 2.6, 7.0], [0.5, 0.7, 0.2], "#8a8e98", metal=0.8, rough=0.3, rotZ=20 * a) for a in (0.8, -0.4)]
                    + [P("box", [sx + 0.6, yy, f + 0.1], [0.3, L, 0.3], "#f6dca8", rotZ=rz) for sx, yy, L, rz in ((-2.2, 6.4, 1.6, 24), (2.25, 5.6, 1.8, -20), (-2.1, 2.0, 1.4, -28), (2.2, 1.7, 1.5, 26), (-0.9, 7.0, 1.3, 70), (1.1, 6.9, 1.5, 112))]
                    + [P("box", [dx, dy, dz], [0.3, 0.12, 0.8], ("#f6dca8", "#fffaf0", "#d8402c")[k % 3], rotY=k * 47, rotZ=k * 31) for k, (dx, dy, dz) in enumerate(((-3.0, 0.4, 4.8), (4.6, 0.3, 6.4), (3.6, 1.0, 3.8), (-2.4, 2.2, 3.4), (5.4, 0.3, 9), (-3.6, 0.3, 8.4)))]))] + SKYV(),
  dress=False, shadow={"focus": [0, 0, 2], "extent": 26})
DAY(0, 4)

# ---- B. DAY 6: one high five. A boy-shaped hole in every fence, and two legs in the last hedge
def BOYHOLE(u, y, cx=0.0, y0=0.6):
    """inside the outline of a flying blocky boy (arms and legs spread)?"""
    a, b = abs(u - cx), y - y0
    return (a < 0.8 and 3.9 <= b < 5.2) or (a < 1.1 and 1.9 <= b < 3.9) or (1.1 <= a < 2.5 and 2.9 + (a - 1.1) * 0.55 <= b < 3.9 + (a - 1.1) * 0.55) or (0.15 + (1.9 - b) * 0.3 < a < 1.1 + (1.9 - b) * 0.36 and 0 <= b < 1.9)
def BOARDS(z, x0, x1, h, cx, y0, color, tag=0):
    """a solid board fence with the hole cut out of it in small steps"""
    it = []; w = 0.3; n = round((x1 - x0) / w)
    for i in range(n):
        X = x0 + (i + 0.5) * w; run = None; dy = 0.15
        for j in range(round(h / dy) + 1):
            y = (j + 0.5) * dy; solid = y < h and not BOYHOLE(X, y, cx, y0)
            if solid and run is None: run = j * dy
            if not solid and run is not None: it.append(P("box", [X, (run + j * dy) / 2, z + 0.03 * ((i // 4) % 2)], [w * (0.86 if i % 4 == 3 else 1.0), j * dy - run, 0.22], color)); run = None
    return it
at(1); GRASSY = LEAVES(9, 160, -14, 14, -26, 12)
S("b", at(1), D, [FACES(KIT(-0.95, 6.6, 6, clips=[AT("headGrab", -20)], talk=None, blink=False), (0, "scream"))],
  path([((0.6, 5.4, 16.6), (0.6, 4.7, 0)), ((0.6, 5.35, 16.0), (0.6, 4.7, 0))], NORMAL + 2),
  vfx=[props(SOFT(BOARDS(0.5, -11, 13, 9.0, 2.5, 3.0, "#fff8ea") + BOARDS(-10, -16, 20, 9.0, 3.84, 2.85, "#f0924a"))
             + MOUNTAIN(-10, -260) + GRASSY + TREE(-11, -5, 3.8, 12, AUT[0], seed=3, count=3600) + TREE(13, -6, 3.8, 12.5, AUT[1], seed=5, count=3600) + TREE(-15, -17, 4.4, 15, AUT[2], seed=7, count=3000) + TREE(16, -18, 4.6, 14, AUT[3], seed=8, count=3000)
             + SOFT([P("box", [4, 7, -34], [60, 14, 3], "#4f8a3a", tex={"kind": "grit", "tile": 2, "strength": 1.6})]
                    + [P("box", [6.3 + a * 1.7, 5.6 + b, -31.0], [1.7, 1.7, 4.4], c, rotZ=12 * a) for a, b, c in ((-0.8, 0.2, "#4a5a8a"), (0.8, -0.1, "#4a5a8a"))] + [P("box", [6.3 + a * 1.7, 5.6 + b, -28.5], [1.9, 2.3, 1.0], "#e8402c", rotZ=12 * a) for a, b in ((-0.8, 0.2), (0.8, -0.1))]
                    + [P("box", [2.5 + math.cos(k * 2.4) * (2.9 + k % 3), 6.0 + math.sin(k * 2.4) * (3.0 + k % 2), 1.4 + (k % 5) * 0.5], [0.22, 0.9 + 0.3 * (k % 3), 0.12], "#fff8ea", rotZ=k * 53, rotY=k * 31) for k in range(16)]))] + SKYV(),
  dress=False, shadow={"focus": [0, 0, 0], "extent": 30})
DAY(1, 6)

# ---- C. DAY 11: the truck hit him. The truck lost
def TRUCK(x, z, lift=10, c="#2f86d0", c2="#1f62a4"):
    """a delivery truck, nose towards the camera, its front folded round the thing it hit; tail in the air"""
    a = math.radians(lift); pv = z - 1.0
    def B(lx, ly, lz, s, col, rx=0, ry=0, rz=0, shape="box", **kw):                    # local: lz = distance behind the bumper; turned round the front axle
        Y, Zb = ly * math.cos(a) + lz * math.sin(a), lz * math.cos(a) - ly * math.sin(a); return P(shape, [x + lx, Y, pv - Zb], s, col, rotX=rx + lift, rotY=ry, rotZ=rz, order="XYZ", **kw)
    M = dict(metal=0.35, rough=0.3); it = []
    for s in (-1, 1):                                                                  # the nose is bent back in the middle like a V
        it += [B(s * 2.3, 2.9, 1.2, [3.7, 2.9, 3.8], c, ry=s * -30, **M), B(s * 2.2, 5.1, 1.6, [3.6, 0.25, 3.8], c2, ry=s * -30, rz=s * -24, **M), B(s * 2.7, 1.5, -0.7, [3.7, 0.9, 0.5], "#d8dce4", ry=s * -30, rz=-s * 6, metal=0.9, rough=0.2)]
        it += [B(s * 3.2, 3.0, -0.95, [0.62, 0.35, 0.62], "#fff6d8", rx=90, shape="cyl", glow=0.9), B(s * 3.2, 3.0, -0.8, [0.76, 0.3, 0.76], "#d8dce4", rx=90, shape="cyl", metal=0.9)]
        it += [B(s * 3.5, 1.0, 3.4, [1.35, 1.0, 1.35], "#22242c", rz=90, shape="cyl"), B(s * 4.02, 1.0, 3.4, [0.7, 0.1, 0.7], "#d8dce4", rz=90, shape="cyl", metal=0.8), B(s * 3.6, 1.0, 14.5, [1.35, 1.2, 1.35], "#22242c", rz=90, shape="cyl")]
        it += [B(s * 4.5, 6.6, 4.4, [0.3, 1.4, 0.8], "#22242c"), B(s * 3.45, 6.4, 5.2, [0.4, 3.6, 0.4], c, **M)]
    it += [B(0, 3.6, 6.4, [7.2, 3.2, 3.6], c, **M), B(0, 8.3, 6.6, [7.2, 0.5, 3.6], c, **M), B(0, 6.5, 8.0, [7.0, 3.4, 0.3], "#3a4250"), B(0, 6.5, 4.95, [6.6, 3.2, 0.08], "#cfeaf6", opacity=0.24, rough=0.05, noShadow=True)]
    it += [B(0, 7.0, 13.6, [8.4, 10.4, 10.4], "#fbf6ea", rough=0.5), B(0, 12.3, 13.6, [8.8, 0.5, 10.8], "#e8602a"), B(0, 1.4, 12, [6.6, 0.8, 13], "#3a3e48")]
    it += [B(sx, 5.6 + 0.9 * (k % 2), 4.86, [0.06, 1.6, 0.05], "#ffffff", rz=rz, noShadow=True) for k, (sx, rz) in enumerate(((-0.6, 30), (0.3, -40), (0.9, 62), (-1.2, -65)))]
    return it
at(2); TZ = 3.6; r_ = random.Random(4) if "random" in globals() else None
S("c", at(2), D, [FACES(KIT(0, 5.6, 0, clips=[AT("shrugOut", -20)], talk=None, blink=False), (0, "nervous")), FACES(CHAR("smith", 1.7, -2.6, 0, clips=[AT("armsOff", -10)], y=4.3, scale=0.8), (0, "scream"))],
  path([((2.6, 3.9, 16.4), (0.2, 5.2, 0)), ((2.5, 3.8, 15.7), (0.2, 5.2, 0))], NORMAL + 8),
  vfx=[props(STREET(1) + SOFT(TRUCK(0, TZ, 9)
             + [P("box", [(-1) ** k * (3.0 + (k % 4) * 0.8), 0.4 + (k * 0.77) % 6.0, 4.6 + (k % 6) * 0.6], [0.14 + 0.1 * (k % 3), 0.5, 0.12], ("#d8dce4", "#2f86d0", "#fff6d8", "#cfeaf6")[k % 4], rotZ=k * 41, rotY=k * 67, metal=0.5, rough=0.3) for k in range(24)]
             + [P("box", [math.sin(k * 0.9) * (1.4 + 0.45 * k), 0.12, 5.6 + math.cos(k * 0.9) * (0.8 + 0.3 * k)], [0.16, 0.05, 1.6 + 0.1 * k], "#23252c", rotY=math.degrees(k * 0.9)) for k in range(9)]) + PUFF(-3.4, 1, 3.4, 34, 9, "#e8ecf0", 1.0, 3, 3.5, 60) + PUFF(3.4, 1, 3.4, 36, 9, "#e8ecf0", 1.0, 3, 3.5, 60))] + SKYV(),
  dress=False, shadow={"focus": [0, 0, 0], "extent": 30})
DAY(2, 11)
story = {"audio": "audio/strong.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
