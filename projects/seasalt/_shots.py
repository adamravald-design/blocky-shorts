# ==== seasalt: 10 s style demo — "Why is the sea salty?" in the reference look
def ROT(items, yaw, pivot=(0, 0)):
    """rotate a list of props by yaw (deg) round a vertical axis through pivot (x, z)"""
    r = math.radians(yaw); c, s = math.cos(r), math.sin(r); out = []
    for i in items:
        x, y, z = i["pos"]; dx, dz = x - pivot[0], z - pivot[1]
        out.append(dict(i, pos=[pivot[0] + dx * c + dz * s, y, pivot[1] - dx * s + dz * c], rotY=i.get("rotY", 0) + yaw))
    return out
SEA_Z = -26
def ROCK(x, y, z, s=1.0, color="#9c978e"):
    """an irregular boulder: three overlapping rotated blocks with a grit texture, sitting on the ground at (x, z)"""
    t = {"kind": "grit", "tile": 1.5 * s, "color2": "#7e7a72"}
    return [P("box", [x, y + 0.45 * s, z], [1.6 * s, 0.9 * s, 1.3 * s], color, tex=t, rotY=25, rotZ=6),
            P("box", [x + 0.35 * s, y + 0.75 * s, z - 0.1 * s], [0.9 * s, 0.7 * s, 0.9 * s], color, tex=t, rotY=50, rotX=8),
            P("box", [x - 0.5 * s, y + 0.3 * s, z + 0.25 * s], [0.8 * s, 0.6 * s, 0.8 * s], color, tex=t, rotY=10, rotZ=-12)]
def SALT(cx, cy, cz, n=10, spread=0.5, pop=None, s=0.22, seed=1, grow=None):
    """salt crystals. grow=(f0, step): each crystal pushes up out of the surface one after another"""
    import random; r = random.Random(seed); it = []
    for k in range(n):
        q = P("box", [cx + r.uniform(-spread, spread), cy + r.uniform(0, spread * 0.25), cz + r.uniform(-spread, spread) * 0.7], [s, s, s], "#ffffff",
              glow=0.2, rough=0.3, rotX=r.uniform(0, 45), rotY=r.uniform(0, 45), noShadow=True)
        if grow: f = grow[0] + k * grow[1]; q["anim"] = {"f0": f, "f1": f + 6, "from": {"pos": [0, -s * 1.2, 0], "scale": [0.2, 0.2, 0.2]}, "to": {"pos": [0, 0, 0]}, "ease": "back"}
        it.append(q)
    return popped(it, pop) if pop is not None else it
def BOAT(x, z, yaw=30):
    """a rowing boat lying on the sand, tipped a little"""
    hull = [((0, 0.45, 0), (2.2, 0.9, 5.0), "#c84a3a"), ((0, 0.5, 2.9), (1.4, 0.8, 1.0), "#c84a3a"), ((0, 0.78, 0), (1.8, 0.3, 4.6), "#5a3a26"),
            ((0, 0.7, 0.8), (1.9, 0.12, 0.4), "#e8dcc8"), ((0, 0.7, -1.2), (1.9, 0.12, 0.4), "#e8dcc8")]
    r = math.radians(yaw); out = []
    for (dx, dy, dz), size, c in hull:
        out.append(P("box", [x + dx * math.cos(r) + dz * math.sin(r), dy, z - dx * math.sin(r) + dz * math.cos(r)], list(size), c, tex="wood", rotY=yaw, rotZ=6))
    return out
CLIFF = ROT(ROCKFACE(-40, 30, 0, 26, seed=7), 90, (0, 0))
CLIFF = [dict(i, pos=[i["pos"][0] - 24, i["pos"][1], i["pos"][2]]) for i in CLIFF]
RIVER_X = -8
WORLD = ([WET_GROUND(size=900, cz=-8),   # 900: its edge must never show, also not from the sky-fall
 P("box", [6, 0.015, 8], [40, 0.03, 30], DRY_SAND, tex={"kind": "sand", "tile": 4}, noShadow=True)]
         + CLIFF + LADDER(-17.5, -6, 22, 14) + BOAT(6, -14, 40) + BOAT(14, -4, -60)
         + ROCK(-4, 0, -10, 1.6, color="#b0aba2") + ROCK(9, 0, -18, 1.2) + ROCK(-14, 0, 8, 2.0))
WATER = [SEA(SEA_Z), props(FOAM(SEA_Z))]
CLUT = SHELLS([-18, -24, 22, 16], 650, seed=5, avoid=[(0, 0, 1.4), (-4, -10, 2.0)] + [(RIVER_X, -2 - 2 * k, 2.2) for k in range(12)])

PEOPLE = [crowd([14, -22, 28, -16], 12, "water", 180, 5, mood="calm")]
BASE = lambda: [props(WORLD), CLUT] + WATER
RIVER = [P("box", [RIVER_X, 0.05, -14], [2.6, 0.08, 26], "#3f6f96", rough=0.12, metal=0.1), P("box", [RIVER_X, 0.04, -14], [3.4, 0.06, 26], "#6e6250", rough=0.5)]

# 0 "The sea is salty because of rocks."  hook: Kit holds a rock up, sea behind
sf = SKYFALL(0, 0, 10)
S("hook", at(0), "nbeach", [KIT(0, 0, 10, "scream", [(4, "bigHappy"), (5, "smug")], clips=sf["clips"] + [AT("holdOut", sf["land"] + 4)])],
  sf["camera"], vfx=BASE() + sf["vfx"] + [props(APPEAR(HELD(0, 0, 10, ROCK(0, -0.45, 0, 0.75, color="#b8b2a8"), fwd=1.8, up=3.0), sf["land"] + 4))],
  crowds=PEOPLE, sfx=sf["sfx"], **sf["over"])
# 9 "(Rain is) slightly acidic."  the hook covers the long sky-fall  rain cloud over the cliff
S("rain", at(8), "nbeach", [], crane([-15, 12, -6], start=(6, 3, 18), end=(9, 8, 22), fov=WIDE),
  vfx=BASE() + [CLOUD([-15, 26, -6], 16, 0.5, 1.0), RAIN([-15, 12, -6], 900, (12, 24, 10))], crowds=PEOPLE, sfx=[snd("rain_light", at=0)])
# 11 "It dissolves salt out of the rocks."  macro: salt crystals pop out of a wet rock
S("dissolve", at(11), "nbeach", [],
  DOF(path([((-0.6, 2.8, -4.0), (-4, 1.2, -10)), ((-1.4, 2.5, -5.4), (-4, 1.2, -10))], 40, ease="easeOutSine"), 0.022, maxblur=0.022),
  vfx=BASE() + [props(SALT(-4, 1.5, -10, 14, 0.45, s=0.14, seed=3, grow=(2, 2)), SALT(-3.3, 1.75, -10.1, 6, 0.25, s=0.12, seed=6, grow=(8, 2)))],
  sfx=[snd("pop_soft", 13)])
# 18 "Rivers carry it to the sea."  low dolly along a river, salt riding the water
S("river", at(18), "nbeach", [],
  path([((RIVER_X + 3.2, 1.6, 4), (RIVER_X, 0.2, -14)), ((RIVER_X + 2.6, 1.4, -3), (RIVER_X, 0.2, -22))], WIDE, ease="linear"),
  vfx=BASE() + [props(RIVER, [dict(i, anim={"f0": 0, "f1": 45, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, 0, -10]}, "ease": "linear"})
                             for i in SALT(RIVER_X, 0.16, -3, 16, 0.9, s=0.18, seed=8)])], sfx=[snd("splash", at=0, gain=-6)])
# 24 "The sun evaporates the water."  sun over the sea, vapour rising
S("evaporate", at(24), "nbeach", [],
  crane([0, 8, SEA_Z - 30], start=(2, 2.4, -14), end=(2, 4.5, -10), fov=WIDE),
  vfx=BASE() + [props([P("cyl", [-4, 30, SEA_Z - 110], [6, 0.4], "#fff2c8", rotX=90, glow=1.3, segments=32, noShadow=True)]),
                STEAM([-4, 0.3, SEA_Z - 6], 30, 2.4, "#ffffff", 0.5, 8, 9), STEAM([5, 0.3, SEA_Z - 10], 26, 2.4, "#ffffff", 0.45, 8, 9), STEAM([0, 0.3, SEA_Z - 18], 26, 2.8, "#ffffff", 0.4, 10, 9)],
  sfx=[snd("whoosh_air", at=0)])
# 29 "But the salt stays."  close-up: Kit holds a pile of salt
S("stays", at(29), "nbeach", [KIT(0, 0, 160, "bigHappy", [(31, "laugh")], [("holdOut", -100)], talk=None)],
  hero(0, 0, 160, angle=15, dist=7.0, h=2.8, ty=3.9, offset=0.5, fov=40, aperture=0.03),
  vfx=BASE() + [props(HELD(0, 0, 160, SALT(0, 0, 0, 22, 0.45, s=0.2, seed=4), fwd=1.5, up=2.5))], crowds=PEOPLE, sfx=[snd("pop_c", 31)])
# 33 "For millions of years."  telephoto: tiny Kit, huge sea and cliff
S("millions", at(34), "nbeach", [KIT(-3, -16, 200, "neutralTalk", talk=None)],
  reveal([-8, 9, SEA_Z - 30], frm=(8, 4.0, 66), to=(7, 4.2, 56)),
  vfx=BASE(), sfx=[snd("riser", 34, gain=-6)])

story = {"audio": "audio/seasalt.wav", "hook": {"text": "Why is the sea salty?", "highlight": "salty"}, "names": [], "sfx": [], "endHoldFrames": 40, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
