# ==== fly: "If Our City Slows Down, We All Fall" (story approved by the owner 2026-12-26). STAGE: three opening pictures for the owner to pick from.
# World: a whole city on one enormous bent plank of wood, flying nose first towards +x over a sea of clouds. Colour script: warm wood + toy houses against blue and white; accent = red paint bands.
SCENES["fly"] = dict(set="nightField", setParams={"ground": {"dark": "#3f7a4a", "light": "#7fae6a", "straw": "#c8b878", "strawCount": 500, "repeat": 6}, "houses": {"count": 0}, "groundY": -900}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 120})
D = PREMIUM("fly", "day", sky={"top": "#2a6fd0", "horizon": "#d2e6f6", "haze": "#eef6fb", "cloudLight": "#ffffff", "cloudDark": "#b4c8dc", "cloudCover": 0.16}, fog={"color": "#cfe2f2", "density": 0.00042},
            lights={"key": {"color": "#ffeccb", "intensity": 2.9, "from": [0.7, 0.75, 0.5]}}, post={"exposure": 0.8, "bloom": {"strength": 0.05, "radius": 0.3, "threshold": 1.0}, "grade": {"saturation": 1.12}})
WD = {"kind": "wood", "tile": 3}
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def GOLDMAN(x, z, y=0, s=3.2, yaw=0):
    """the Mayor's statue of himself: a proud blocky man in a top hat, hand on hip, thumb up"""
    G = dict(metal=0.92, rough=0.28); q = _rot(x, z, yaw); c = "#e8b43c"
    B = lambda lx, ly, lz, w, h, d, **kw: P("box", [q(lx * s, lz * s)[0], y + ly * s, q(lx * s, lz * s)[1]], [w * s, h * s, d * s], c, rotY=yaw, **{**G, **kw})
    it = [P("box", [x, y + 0.9 * s, z], [4.6 * s, 1.8 * s, 3.6 * s], "#e9e2d4", rotY=yaw), P("box", [x, y + 1.95 * s, z], [5 * s, 0.3 * s, 4 * s], "#cfc4b0", rotY=yaw)]; Y = 2.1
    it += [B(-0.52, Y + 1, 0, 0.96, 2, 1), B(0.52, Y + 1, 0, 0.96, 2, 1), B(0, Y + 3, 0, 2, 2, 1), B(0, Y + 4.65, 0, 1.25, 1.2, 1.2), B(0, Y + 5.3, 0, 2.0, 0.16, 2.0), B(0, Y + 6.0, 0, 1.3, 1.3, 1.3)]
    it += [B(1.5, Y + 3.9, 0.5, 0.95, 0.95, 2.0), B(1.5, Y + 4.7, 1.3, 0.3, 0.7, 0.3), B(-1.5, Y + 3.1, 0, 0.95, 1.9, 0.95), B(0, Y + 4.42, 0.62, 0.8, 0.16, 0.1), B(0, Y + 3.2, 0.55, 0.2, 1.5, 0.1)]
    return SOFT(it)
def BELL(x, y, z, s=1.0): return SOFT([TURN([x, y, z], [[0.95 * s, -1.1 * s], [0.8 * s, -0.8 * s], [0.56 * s, 0.1 * s], [0.42 * s, 0.5 * s], [0, 0.6 * s]], "#f0b83a", metal=0.9, rough=0.28), P("ball", [x, y - 1.0 * s, z], [0.26 * s], "#7a4c2a", detail=2), P("cyl", [x, y + 0.75 * s, z], [0.08, 0.5 * s, 0.08], "#5a4632")])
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

def SKY(clear=((2, -30, 60, 30),), fans=(), gap=None, cs=5, box=(-160, 6, -70, 90, 60, 70), **kw):
    return [{"type": "plank", "still": True}, {"type": "plankcity", "clear": [list(c) for c in clear], "seed": 3, **({"gap": list(gap)} if gap else {})}, {"type": "cloudsea", "speed": cs, "seed": 2, **kw}, {"type": "windlines", "box": list(box), "speed": 7}] + ([{"type": "fans", "list": [list(f) for f in fans]}] if fans else [])
OFF = 1080
FANS = [(8, 15, -24, 8), (8, 15, 24, 8), (-38, 27, -66, 12), (-38, 27, 66, 12), (-92, 30, -150, 13), (-92, 30, 150, 13)]
def BAKERY(x, y, z, yaw=0):
    """the bakery: a pink house with a bread as big as a car on its roof"""
    it = HOUSE(x, y, z, 11, 9.5, 9, "#f7b8a8", "#d0503e", yaw)
    it += SOFT([P("ball", [x, y + 15.2, z], [4.4, 1.7, 1.9], "#d9913f", rotY=yaw, detail=4)] + [P("box", [x + a, y + 16.6, z], [0.45, 0.5, 2.6], "#f6dba6", rotY=yaw + 28) for a in (-2, 0, 2)])
    return it + SOFT(SIGN(*[x + math.sin(math.radians(yaw)) * 5.1, y + 6.6, z + math.cos(math.radians(yaw)) * 5.1], "BAKERY", 6.4, 1.5, yaw, board="#7a2a1e", name="BAKERYSIGN"))
def TILTED(items, move=(0, 0, 0), rot=(0, 0, 0)):
    """a thing caught in the middle of its fall"""
    c = [round((min(i["pos"][k] for i in items) + max(i["pos"][k] for i in items)) / 2, 3) for k in range(3)]
    return [dict(i, anim={"f0": -2, "f1": 40, "ease": "linear", "about": c, "from": {"pos": list(move), "rot": list(rot)}, "to": {"pos": [move[0] - 9, move[1] - 22, move[2]], "rot": [rot[0] + 40, rot[1] + 10, rot[2] + 25]}}) for i in items]
def PEDALS(x, z, yaw=90):
    """a wooden pedal stand: post, saddle, handlebar, crank wheel with a gold hub (nobody knows yet that it drives nothing)"""
    q = _rot(x, z, yaw); B = lambda lx, ly, lz, sz, c, **k: P("box", [round(q(lx, lz)[0], 3), ly, round(q(lx, lz)[1], 3)], sz, c, rotY=yaw, **k)
    return SOFT([B(0, 0.2, 0.7, [1.5, 0.4, 4.2], "#7a4c2a", tex=WD), B(0, 1.0, -0.5, [0.5, 1.7, 0.5], "#a8683a"), B(0, 1.85, -0.35, [1.5, 0.35, 1.3], "#d0503e"), B(0, 1.9, 2.3, [0.42, 3.4, 0.42], "#a8683a"), B(0, 3.5, 2.2, [2.9, 0.3, 0.3], "#e8b43c", metal=0.8, rough=0.3),
        P("cyl", [q(0, 1.6)[0], 1.15, q(0, 1.6)[1]], [0.95, 0.3, 0.95], "#3f6fa8", rotZ=90, rotY=yaw, order="YXZ"), P("cyl", [q(0, 1.6)[0], 1.15, q(0, 1.6)[1]], [0.3, 0.44, 0.3], "#e8b43c", rotZ=90, rotY=yaw, order="YXZ", metal=0.8, rough=0.3)])
def SPRIT(x0=34, x1=70, y=1.2, z=0, w=4.4):
    """the lookout: a plank walk sticking out over the nose, held by two slanting spars; a bell at its end"""
    it = [P("box", [x0 + (k + 0.5) * 2.0, y - 0.25, z], [1.9, 0.5, w + 0.25 * (k % 3)], ("#d9a875", "#c4925f", "#e6bd8c", "#cf9e6a")[k * 7 % 4]) for k in range(int((x1 - x0) / 2))]
    return SOFT(it + [P("box", [(x0 + x1) / 2, y - 0.85, z + q], [x1 - x0, 0.8, 0.6], "#7a4c2a", tex=WD) for q in (-1.7, 1.7)] + [SPAR([x0 + 8, y - 9, z + q], [x1 - 12, y - 1.2, z + q], 0.8, "#7a4c2a", tex=WD) for q in (-1.7, 1.7)])
# ---- A. Out on the lookout: his face, behind him the city sweeps away over the clouds, the bakery goes over the edge
at(0)
S("a", at(0), D, [FACES(KIT(66.4, 0.6, 40, clips=[AT("panicStand", 0)], talk=None, blink=False, y=1.2), (0, "scream"))],
  path([((71.0, 6.9, 6.7), (62.9, 3.0, -7.5)), ((70.8, 6.9, 6.5), (62.9, 3.0, -7.5))], NORMAL + 26),
  vfx=SKY(fans=FANS, box=(-60, -30, -120, 110, 40, 0)) + [props(SPRIT()), props(TILTED(BAKERY(30, 0, -46, 40), (33.5, -15.5, 6), (6, 14, -24)))], dress=False, shadow={"focus": [35, 0, -20], "extent": 90})
# ---- B. Everybody pedals on the rim: Klerk in front, Grandma knits, the city and the clouds behind
at(1)
_B = [("gran", 35.5, -11.5), ("mayor", 29.5, -19), ("baker", 18.5, -30.5), ("farmer", 28, -7), ("girl", 21, -15), ("smith", 10, -23)]
S("b", at(1), D, [FACES(KIT(36, -1.5, 40, clips=[AT("pedal", 3)], talk=None, blink=False, y=0.35), (0, "scream"))] + [FACES(CHAR(n, x, z, 62, clips=[AT("pedal", 5 * k)], talk=None, y=0.35), (0, "grittedAngry" if n != "gran" else "happyArcs")) for k, (n, x, z) in enumerate(_B)],
  path([((42.8, 8.0, 5.6), (36.6, 3.0, -6.6)), ((42.6, 8.0, 5.4), (36.6, 3.0, -6.6))], NORMAL + 26),
  vfx=SKY(clear=((2, -44, 60, 30),), fans=FANS[2:], gap=(20, -30, 60, 14), box=(-60, -30, -120, 110, 40, 0)) + [props(*[PEDALS(x, z, 62 if n else 40) for n, x, z in [(0, 36, -1.5)] + _B])], dress=False, shadow={"focus": [20, 0, -10], "extent": 80})
# ---- C. Hanging from the lookout: under his shoes there is only sky, the huge wooden nose of the city behind him
at(2)
S("c", at(2), D, [FACES(KIT(70.95, 0, 70, clips=[AT("edgeGrip", 0)], talk=None, blink=False, y=-4.7, contactShadow=0), (0, "scream"))],
  path([((76.6, 2.4, 5.6), (68.4, -4.4, -3.6)), ((76.4, 2.3, 5.4), (68.4, -4.4, -3.6))], NORMAL + 28),
  vfx=SKY(fans=FANS, box=(-60, -60, -120, 110, 20, 0), offset=OFF, open=-0.25) + [props(SPRIT())], dress=False, shadow={"focus": [45, 0, 0], "extent": 80})
# ---- D. The whole city from in front (to judge the world)
at(3)
S("d", at(3), D, [], path([((250, 150, 190), (-70, -40, -20)), ((246, 148, 188), (-70, -40, -20))], NORMAL + 14), vfx=SKY(fans=FANS), dress=False, shadow={"focus": [-60, 0, 0], "extent": 330})
story = {"audio": "audio/fly.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
