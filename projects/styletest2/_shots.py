# ==== styletest2: the reference's ocean frames rebuilt with the detail kit (colour separation, low hero angles, acting,
# wet sand + puddles, rough rock face, leaning ladder, readable shells, close-up with blur, hook title)
CZ = -34   # cliff foot
def BOAT(x, z, yaw=30):
    return [P("box", [x, 0.5, z], [2.4, 1.0, 6], "#c84a3a", tex="wood", rotY=yaw, rotZ=12), P("box", [x, 1.05, z], [2.0, 0.12, 5.4], "#e8dcc8", tex="wood", rotY=yaw, rotZ=12)]
def BIGSHELL(s=1.0):   # scallop: fan of ribs, tipped up to face the camera
    return [P("box", [math.sin(math.radians(a)) * 0.45 * s, 0.45 * s * math.cos(math.radians(a)) * 0.9, 0.1 * s], [0.2 * s, 1.0 * s, 0.14 * s],
              ("#f6d6c0", "#f08a6a")[k % 2], rotZ=-a, rough=0.5) for k, a in enumerate(range(-60, 61, 15))] + [P("box", [0, -0.05 * s, 0.12 * s], [0.5 * s, 0.3 * s, 0.18 * s], "#e8b8a0")]
WORLD = ([WET_GROUND(), P("box", [0, 0.015, CZ + 3], [200, 0.03, 8], DRY_SAND, tex={"kind": "sand", "tile": 4}, noShadow=True)]
         + ROCKFACE(-70, 70, CZ - 5, 24, seed=3) + LADDER(4, CZ + 4.5, 26, 12) + BOAT(-8, -6, 35) + BOAT(16, -12, -55))
CLUT = SHELLS([-20, -28, 20, 14], 600, seed=5, avoid=[(0, 0, 1.4), (1.4, CZ + 6.5, 1.4)])
POOLS = PUDDLES([(-2.5, 3.5, 1.6), (2.8, 6, 1.2), (-5, -2, 2.0), (6, 1, 1.4), (1, -6, 1.6)])
PEOPLE = [crowd([-26, -14, -12, -8], 12, "water", 0, 5, mood="calm"), crowd([12, -14, 26, -8], 12, "fire", 0, 9, mood="calm")]

S("hook", at(0), "nbeach", [KIT(0, 0, 15, "bigHappy", [(3, "neutralTalk")], [("wave", 0), ("wave", 4)])],
  fast_start(hero(0, 0, 15, angle=28, dist=11, h=1.4, ty=4.6, offset=1.1, aperture=0.012)),
  vfx=[props(WORLD), CLUT, POOLS], crowds=PEOPLE, sfx=[snd("whoosh_air", at=0)])
S("ladder", at(6), "nbeach", [KIT(1.4, CZ + 6.5, 20, "neutralTalk", talk=None)],
  crane([2.5, 8, CZ], start=(-6, 3, CZ + 26), end=(-3, 6, CZ + 18), fov=NORMAL),
  vfx=[props(WORLD), CLUT, POOLS], crowds=PEOPLE)
S("hold", at(10), "nbeach", [KIT(0, 0, 0, "hollowShock", [(12, "bigHappy")], [("holdOut", -100)], talk=None)],
  hero(0, 0, 0, angle=-12, dist=7.5, h=2.8, ty=3.9, offset=0.5, fov=40, aperture=0.03),
  vfx=[props(WORLD, HELD(0, 0, 0, BIGSHELL(0.9), fwd=1.5, up=2.5)), CLUT, POOLS], crowds=PEOPLE)
S("shells", at(14), "nbeach", [KIT(7, -7, 200, "neutralTalk", clips=[("bendPick", -100)], talk=None)],
  DOF(path([((-2.5, 3.6, 7.5), (0.3, 0.0, 1.5)), ((-1.0, 3.2, 6.6), (0.3, 0.0, 1.5))], NORMAL, ease="easeInOutSine"), 0.012, maxblur=0.015),
  vfx=[props(WORLD), CLUT, POOLS, SCATTER([-3, -1, 4, 5], 70, ("shell", "scallop", "conch"), (0.35, 0.8), seed=11,
       colors={"shell": ["#f4e4d4", "#f2b49a", "#ffffff"], "scallop": ["#f08a6a", "#f6c8a8", "#e86a5a"], "conch": ["#f6dcc8", "#e8b090"]})], crowds=PEOPLE)

story = {"audio": "audio/styletest2.wav", "hook": {"text": "The sea vanishes every 100 years", "highlight": "vanishes"}, "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
