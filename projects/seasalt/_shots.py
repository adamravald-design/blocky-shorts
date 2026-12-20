# ==== seasalt: 10 s style demo — "Why is the sea salty?" in the reference look
def ROT(items, yaw, pivot=(0, 0)):
    """rotate a list of props by yaw (deg) round a vertical axis through pivot (x, z)"""
    r = math.radians(yaw); c, s = math.cos(r), math.sin(r); out = []
    for i in items:
        x, y, z = i["pos"]; dx, dz = x - pivot[0], z - pivot[1]
        out.append(dict(i, pos=[pivot[0] + dx * c + dz * s, y, pivot[1] - dx * s + dz * c], rotY=i.get("rotY", 0) + yaw))
    return out
SEA_Z = -26
def ROCK(x, y, z, s=1.0, **kw): return P("box", [x, y, z], [1.6 * s, 1.1 * s, 1.3 * s], "#aaa59c", tex={"kind": "stone", "tile": 1.2 * s}, rotY=25, rotZ=6, **kw)
def SALT(cx, cy, cz, n=10, spread=0.5, pop=None, s=0.22, seed=1):
    import random; r = random.Random(seed)
    it = [P("box", [cx + r.uniform(-spread, spread), cy + r.uniform(0, spread * 0.6), cz + r.uniform(-spread, spread) * 0.6], [s, s, s], "#ffffff",
            glow=0.25, rough=0.3, rotX=r.uniform(0, 45), rotY=r.uniform(0, 45), noShadow=True) for _ in range(n)]
    return popped(it, pop) if pop is not None else it
def BOAT(x, z, yaw=30):
    return [P("box", [x, 0.5, z], [2.4, 1.0, 6], "#c84a3a", tex="wood", rotY=yaw, rotZ=12), P("box", [x, 1.05, z], [2.0, 0.12, 5.4], "#e8dcc8", tex="wood", rotY=yaw, rotZ=12)]
CLIFF = ROT(ROCKFACE(-40, 30, 0, 26, seed=7), 90, (0, 0))
CLIFF = [dict(i, pos=[i["pos"][0] - 24, i["pos"][1], i["pos"][2]]) for i in CLIFF]
RIVER_X = -8
WORLD = ([WET_GROUND(cz=-8), P("box", [6, 0.015, 8], [40, 0.03, 30], DRY_SAND, tex={"kind": "sand", "tile": 4}, noShadow=True)]
         + CLIFF + LADDER(-17.5, -6, 22, 14) + BOAT(6, -14, 40) + BOAT(14, -4, -60)
         + [ROCK(-4, 0.4, -10, 1.6), ROCK(9, 0.3, -18, 1.2), ROCK(-12, 0.5, 6, 2.0)])
WATER = [SEA(SEA_Z), props(FOAM(SEA_Z))]
CLUT = SHELLS([-18, -24, 22, 16], 650, seed=5, avoid=[(0, 0, 1.4), (RIVER_X, -5, 2.2)])
POOLS = PUDDLES([(-3, 4, 1.3), (4, 7, 1.0), (-6, -4, 1.6), (7, 2, 1.2)])
PEOPLE = [crowd([10, -22, 24, -14], 14, "water", 180, 5, mood="calm")]
BASE = lambda: [props(WORLD), CLUT, POOLS] + WATER
RIVER = [P("box", [RIVER_X, 0.05, -5 - 10 * k], [2.4 + k * 0.8, 0.06, 10.4], "#5a88b0", rough=0.15, metal=0.2, opacity=0.9) for k in range(2)]

# 0 "The sea is salty because of rocks."  hook: Kit holds a rock up, sea behind
S("hook", at(0), "nbeach", [KIT(0, 0, 10, "bigHappy", [(5, "smug")], [("holdOut", -100)])],
  fast_start(hero(0, 0, 10, angle=22, dist=8.5, h=2.0, ty=3.8, offset=0.9, fov=44, aperture=0.018)),
  vfx=BASE() + [props(HELD(0, 0, 10, [ROCK(0, 0, 0, 0.55)], fwd=1.5, up=2.6))], crowds=PEOPLE, sfx=[snd("whoosh_air", at=0)])
# 7 "Rain is slightly acidic."  rain cloud over the cliff
S("rain", at(7), "nbeach", [], crane([-22, 14, -6], start=(4, 3, 18), end=(8, 9, 22), fov=WIDE),
  vfx=BASE() + [CLOUD([-22, 30, -6], 18, 0.85, 1.0), RAIN([-20, 14, -6], 900, (20, 28, 18))], crowds=PEOPLE, sfx=[snd("rain_light", at=0)])
# 11 "It dissolves salt out of the rocks."  macro: salt crystals pop out of a wet rock
S("dissolve", at(11), "nbeach", [],
  DOF(path([((-1.6, 2.6, -6.4), (-4, 1.2, -10)), ((-2.4, 2.3, -7.4), (-4, 1.2, -10))], 40, ease="easeOutSine"), 0.025, maxblur=0.025),
  vfx=BASE() + [props(SALT(-4, 1.36, -10, 16, 0.6, s=0.12, pop=lf(13), seed=3))], sfx=[snd("pop_soft", 13)])
# 18 "Rivers carry it to the sea."  low dolly along a river, salt riding the water
S("river", at(18), "nbeach", [],
  dolly((RIVER_X + 2.6, 1.0, 6), (RIVER_X + 2.0, 1.0, -6), look_ahead=14, fov=WIDE),
  vfx=BASE() + [props(RIVER, [dict(i, anim={"f0": 0, "f1": 60, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, 0, -9]}, "ease": "linear"})
                             for i in SALT(RIVER_X, 0.15, 0, 18, 1.0, seed=8)])], sfx=[snd("whoosh_short", at=0)])
# 24 "The sun evaporates the water."  sun over the sea, vapour rising
S("evaporate", at(24), "nbeach", [],
  crane([0, 6, SEA_Z - 30], start=(3, 2.0, 12), end=(4, 5.5, 16), fov=WIDE),
  vfx=BASE() + [props([P("cyl", [-6, 22, SEA_Z - 90], [9, 0.4], "#fff2c8", rotX=90, glow=2.2, segments=32, noShadow=True)]),
                STEAM([0, 0.5, SEA_Z - 6], 40, 4.5, "#ffffff", 0.55, 16, 14), STEAM([-12, 0.5, SEA_Z - 14], 30, 4.0, "#ffffff", 0.5, 14, 14), STEAM([12, 0.5, SEA_Z - 10], 30, 4.0, "#ffffff", 0.5, 14, 14)],
  crowds=PEOPLE, sfx=[snd("whoosh_air", at=0)])
# 29 "But the salt stays."  close-up: Kit holds a pile of salt
S("stays", at(29), "nbeach", [KIT(0, 0, 160, "hollowShock", [(31, "bigHappy")], [("holdOut", -100)], talk=None)],
  hero(0, 0, 160, angle=15, dist=7.0, h=2.8, ty=3.9, offset=0.5, fov=40, aperture=0.03),
  vfx=BASE() + [props(HELD(0, 0, 160, SALT(0, 0, 0, 22, 0.45, s=0.2, seed=4), fwd=1.5, up=2.5))], crowds=PEOPLE, sfx=[snd("pop_c", 31)])
# 33 "For millions of years."  telephoto: tiny Kit, huge sea and cliff
S("millions", at(34), "nbeach", [KIT(0, -14, 200, "neutralTalk", talk=None)],
  reveal([-4, 8, SEA_Z - 40], frm=(5, 2.6, 58), to=(5, 2.8, 50)),
  vfx=BASE(), crowds=PEOPLE, sfx=[snd("riser", 34, gain=-6)])

story = {"audio": "audio/seasalt.wav", "hook": {"text": "Why is the sea salty?", "highlight": "salty"}, "names": [], "sfx": [], "endHoldFrames": 40, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
