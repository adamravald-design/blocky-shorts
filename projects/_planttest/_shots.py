# ==== egypt: "Egyptians moved giant stones... with water."  Ancient Genius lane, episode 1 (owner, 2026-12-21: new topic lane).
# Golden afternoon in the desert market town, pyramids on the horizon. Kit skydives in beside a 2-ton block on a wooden sledge;
# on dry sand the crew runs on the spot and the sand piles up in front like a wall; Kit pours water, the grains glue together
# (diagram), the sand goes stiff (he knocks on it), the sledge slides; the 2014 lab test (the pull bar halves); half the crew
# walks off; too much water = mud; the Djehutihotep tomb painting; 172 men and a colossus; Kit is the water guy.
D = "desert"
SX = -6.0                                  # the sledge's centre (x) at the start; it travels along +x on z = 0
KX, KZ = -2.4, 5.6                         # where Kit lands
AV = [(SX, 0, 4.5), (-1, 0, 4), (4, 0, 4), (9, 0, 4), (KX, KZ, 2)]
STONE, WOOD, ROPE_C, SAND_C, WET_C, MUD_C = "#e2d4b0", "#7a5232", "#d2b47a", "#d8b480", "#8a6a44", "#4e3624"
WATER_C = "#5ab4f0"

def SEG(p0, p1, w=0.13, color=ROPE_C, **kw):
    """a straight bar from p0 to p1 (ropes, stripes)"""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3)); L = math.sqrt(dx * dx + dy * dy + dz * dz)
    return P("box", [(p0[i] + p1[i]) / 2 for i in range(3)], [L, w, w], color, rotY=math.degrees(math.atan2(-dz, dx)), rotZ=math.degrees(math.asin(dy / L)), **kw)
def MOVE(items, f0, f1, d, ease="linear"):
    return [dict(i, anim={"f0": f0, "f1": f1, "ease": ease, "from": {"pos": [0, 0, 0]}, "to": {"pos": list(d)}}) for i in items]
def CLEAR(vfx, zones):
    """drop world props standing in a shot's line of sight: zones = [(x, z, r)]"""
    out = []
    for v in vfx:
        if v.get("type") == "props":
            v = dict(v, items=[i for i in v["items"] if not any((i["pos"][0] - x) ** 2 + (i["pos"][2] - z) ** 2 < r * r for x, z, r in zones)])
        out.append(v)
    return out
def SHIFT(items, d):
    return [dict(i, pos=[i["pos"][0] + d[0], i["pos"][1] + d[1], i["pos"][2] + d[2]]) for i in items]

def PYRAMID(x, z, base, h, color="#e4c894"):
    return [P("cyl", [x, h / 2, z], [0.0, h, base / math.sqrt(2)], color, segments=4, rotY=45, flat=True, rough=1)]
def STEP_PYRAMID(x, z, base, h, n=7, color="#d8bc8a"):
    """a pyramid still being built: stepped courses, a mud-brick ramp up one side"""
    it = [P("box", [x, h / n * (k + 0.5), z], [base * (1 - 0.78 * k / n), h / n, base * (1 - 0.78 * k / n)], color,
            tex={"kind": "grit", "tile": 6, "strength": 1.4}) for k in range(n)]
    L = math.hypot(base * 0.9, h)
    it.append(P("box", [x + base * 0.5 + base * 0.45 * 0.5, h / 2 - 1, z + base * 0.3], [L, 2.0, 7], "#b89a6a", rotZ=-math.degrees(math.atan2(h, base * 0.9))))
    return it
def OBELISK(x, z, h=15):
    return [P("box", [x, 0.6, z], [3.4, 1.2, 3.4], "#cdb88e", tex={"kind": "grit", "tile": 2}),
            P("cyl", [x, 1.2 + h / 2, z], [0.95, h, 1.45], "#e0cc9e", segments=4, rotY=45, flat=True, tex={"kind": "grit", "tile": 3}),
            P("cyl", [x, 1.2 + h + 0.7, z], [0.0, 1.4, 0.95], "#f2c040", segments=4, rotY=45, flat=True, metal=0.6, rough=0.35, glow=0.15)]
def BLOCK_PILE(x, z, seed=1):
    import random; r = random.Random(seed); it = []
    for k, (dx, dy, dz) in enumerate([(0, 0, 0), (2.4, 0, 0.3), (1.1, 1, 0.1), (-0.6, 0, 2.5)]):
        it.append(P("box", [x + dx, 1.0 + dy * 2.0, z + dz], [2.2, 2.0, 2.2], r.choice([STONE, "#d8c8a0", "#e8dcbc"]), tex={"kind": "grit", "tile": 3, "strength": 1.4}, rotY=r.uniform(-8, 8)))
    return it
PYRAMID, STEP_PYRAMID, OBELISK, BLOCK_PILE = ASSET(PYRAMID), ASSET(STEP_PYRAMID), ASSET(OBELISK), ASSET(BLOCK_PILE)
EGYPT_BG = PYRAMID(-45, 200, 140, 90) + PYRAMID(-70, -235, 150, 96) + PYRAMID(85, -300, 130, 84, "#dcc08a") + PYRAMID(-180, -330, 90, 58, "#d8bc86") + \
           STEP_PYRAMID(18, -150, 58, 26) + OBELISK(15, -26) + BLOCK_PILE(-12.6, -1.6, 2) + BLOCK_PILE(13.5, 9, 3)
WORLD = lambda seed: DESERT(seed, avoid=AV) + [props(EGYPT_BG + HAUL)] + HAUL_FX

def SLEDGE(x, z=0.0, block=True, s=1.0):
    """a wooden sledge along +x: two runners with upturned tips, cross-beams, a limestone block lashed on with rope"""
    t = {"kind": "wood", "tile": 1.4}; it = []
    for sz in (-0.95, 0.95):
        it += [P("box", [x, 0.22 * s, z + sz * s], [4.6 * s, 0.42 * s, 0.42 * s], WOOD, tex=t),
               P("box", [x + 2.6 * s, 0.4 * s, z + sz * s], [0.9 * s, 0.38 * s, 0.42 * s], WOOD, tex=t, rotZ=28)]
    it += [P("box", [x - 1.9 * s + k * 0.95 * s, 0.53 * s, z], [0.36 * s, 0.2 * s, 2.5 * s], "#5e3c22", tex=t) for k in range(5)]
    if block:
        by = 0.63 * s + 1.15 * s
        it += [P("box", [x, by, z], [3.2 * s, 2.3 * s, 2.3 * s], STONE, tex={"kind": "grit", "tile": 3, "strength": 1.5})]
        for lx in (-0.9, 0.9):                                                 # rope lashing over the block
            it += [P("box", [x + lx * s, by + 1.17 * s, z], [0.16 * s, 0.08 * s, 2.36 * s], ROPE_C),
                   P("box", [x + lx * s, by, z + 1.17 * s], [0.16 * s, 2.36 * s, 0.08 * s], ROPE_C), P("box", [x + lx * s, by, z - 1.17 * s], [0.16 * s, 2.36 * s, 0.08 * s], ROPE_C)]
    return it
SLEDGE = ASSET(SLEDGE)
# ---- the haul road behind the town (owner: "they are pulling a statue in the middle of nowhere"): one world for the whole video.
# The colossus is dragged from the quarry it was cut in (west) toward the Nile (south bank), past the workers' camp (north side).
CX, CZ = -2.0, -66.0                       # the colossus sledge centre (in the open sand behind the town)
def ROLLERS(x, z):
    """spare timber rollers stacked by the road (two below, one on top)"""
    return [P("cyl", [x, 0.33, z - 0.36], [0.33, 3.4], WOOD, rotZ=90, tex={"kind": "wood", "tile": 1}), P("cyl", [x, 0.33, z + 0.36], [0.33, 3.4], WOOD, rotZ=90, tex={"kind": "wood", "tile": 1}),
            P("cyl", [x + 0.2, 0.95, z], [0.33, 3.4], "#8a6440", rotZ=90, tex={"kind": "wood", "tile": 1})]
ROLLERS = ASSET(ROLLERS)
def ROADSIDE():
    """both edges of the haul road, between the rope teams (outer hands at +-12.6) and the onlookers (from +-15.8): water jars for wetting
    the sand, spare rollers"""
    it = []
    for k, x in enumerate(range(int(CX + 16), int(CX + 96), 8)):
        for sd in (1, -1):
            it += JAR_ROW(x + (4 if sd < 0 else 0), CZ + sd * 14.2, 4) if (k + (sd < 0)) % 2 == 0 else ROLLERS(x + (4 if sd < 0 else 0), CZ + sd * 14.2)
    return it
QUARRY_FLOOR = [P("box", [CX - 30.5, 0.03, CZ - 1], [37, 0.03, 46], "#e6d6b2", rough=1, noShadow=True)]          # pale limestone chips underfoot
HAUL = QUARRY(CX - 47, CZ - 20, CZ + 26, 30, 4) + QUARRY_FLOOR + UNFINISHED_OBELISK(CX - 34, CZ - 10, 20) + SCAFFOLD(CX - 43.5, CZ + 14, 12, 7, 90) + \
       BLOCK_PILE(CX - 26, CZ + 12, 5) + BLOCK_PILE(CX - 40, CZ - 4, 6) + SLEDGE(CX - 24, CZ + 4) + \
       WORK_CAMP(CX + 18, CX + 80, CZ + 21, 5, 1) + ROADSIDE()
HAUL_FX = NILE(CZ - 44, -200, 160, 28, 7, 1) + [props(BARGE(CX - 62, CZ - 40, 8))] + [
    {"type": "scatter", "area": [CX - 47, CZ - 22, CX - 13, CZ + 22], "count": 220, "kinds": ["pebble"], "size": [0.3, 0.9], "seed": 11,
     "colors": ["#efe2c4", "#e0d0ac", "#d4c098"]}]
# people along the road: onlookers both sides (clear of the outer ropes at +-12.1), quarry men at the unfinished obelisk
HAUL_CROWDS = lambda seed=1: [crowd([CX - 10, CZ + 16.5, CX + 70, CZ + 20.3], 20, "egypt", 180, seed, cheer=0.25),
                              crowd([CX - 10, CZ - 20.3, CX + 70, CZ - 16.5], 18, "egypt", 0, seed + 1, cheer=0.25),
                              crowd([CX - 31, CZ - 20, CX - 22, CZ - 4], 6, "egypt", 270, seed + 2)]
PULL_X = (5.0, 8.4, 11.8)                  # pullers' distance ahead of the sledge centre (3.4 apart: leaning runners reach ~2.8 ahead)
ROW_Z, ROPE_Z_CREW = 2.1, 0.6              # the two rows stand at z = +-2.1 (inner arms 0.2 apart); each rope runs through the inner hands
def ROPES(x, sides=(-1, 1), y=3.25, n=3):
    """a rope from each runner tip up into the pullers' inner hands (collide.ts: clear of every torso)"""
    it = []
    for sd in sides:
        rz = ROPE_Z_CREW * sd; x0 = x + PULL_X[0]; x1 = x + PULL_X[n - 1] + 0.8
        it += [SEG((x + 2.9, 0.6, 0.95 * sd), (x0, y, rz)), SEG((x0, y, rz), (x1, y, rz))]
    return it
def CREW(x, face="neutralTalk", faces=(), clips=(), path=None, yaw=90, skip=()):
    """six pullers on two ropes, facing the way the sledge goes (+x)"""
    out = []
    for i, px in enumerate(PULL_X):
        for j, pz in enumerate((-ROW_Z, ROW_Z)):
            if (i, j) in skip: continue
            a = CHAR(["smith", "strong"][(i + j) % 2], x + px, pz, yaw, face, faces, clips)
            if path: a["path"] = [{"f": f, "pos": [x + px + dx, pz]} for f, dx in path]
            out.append(a)
    return out
def JUG(s=1.0, tilt=0):
    return [P("ball", [0, 0, 0], [0.5 * s, 0.62 * s, 0.5 * s], "#b8603a", rough=0.8, rotZ=tilt), P("cyl", [0.0, 0.62 * s, 0], [0.24 * s, 0.36 * s, 0.3 * s], "#a8502e", rotZ=tilt),
            P("box", [0, 0.1 * s, 0], [1.02 * s, 0.12 * s, 1.02 * s], "#e8d8b0", rotZ=tilt)]
JUG = ASSET(JUG)
def POUR(x, z, f0, f1, top=2.6, thick=0.1):
    """a stream of water from a jug lip at height `top` to the ground at (x, z)"""
    return [P("cyl", [x, top / 2, z], [thick, top, thick * 0.7], WATER_C, glow=0.35, opacity=0.85, noShadow=True, show=[f0, f1],
              anim={"f0": f0, "f1": f0 + 4, "from": {"scale": [1, 0.05, 1], "pos": [0, top * 0.48, 0]}, "to": {"scale": [1, 1, 1], "pos": [0, 0, 0]}})]
def SPLASH(x, z, f, n=14, big=1.0):
    return dict(life=14) | DEBRIS([x, 0.15, z], f, n, colors=(WATER_C, "#9ad8ff", "#e8f6ff"), size=(0.08 * big, 0.18 * big), speed=0.22 * big, up=0.42 * big, shape="ball")
def PATCH(x, z, f0, f1, r=1.6, color=WET_C, w=1.4, y=0.05):
    """a dark wet patch spreading on the sand"""
    return P("cyl", [x, y, z], [r, 0.03, r * w], color, rough=0.62, noShadow=True, soft=True, anim={"f0": f0, "f1": f1, "from": {"scale": [0.08, 1, 0.08]}, "to": {"scale": [1, 1, 1]}})
def BERM(x, z, f0, f1):
    """the sand pushed up in front of the runners: grows into a wall"""
    return [P("hemi", [x, 0.0, z], [1.0, 0.9, 1.75], SAND_C, tex={"kind": "sand", "tile": 3, "color2": "#c4a06a"}, rough=1, soft=True, name="berm",
              anim={"f0": f0, "f1": f1, "from": {"scale": [0.3, 0.15, 0.55]}, "to": {"scale": [1, 1, 1]}})]

# ---------------------------------------------------------------- 1. HOOK: Kit skydives into Egypt and slams down beside the block (0 - 3.3 s)
sf = SKYFALL(KX, KZ, 0, **SKY_WORLD["desert"])           # plant=True (default): scream, faceplant, "oh, sh-" + bleep
S("hook", at(0), D, [KIT(KX, KZ, 0, sf["face"], sf["faces"] + [(len(INTRO["words"]) + 9, "bigHappy")], clips=sf["clips"])], sf["camera"],
  vfx=WORLD(1) + sf["vfx"] + [props(SLEDGE(SX))], sfx=sf["sfx"], dress=False, **sf["over"])
story = {"audio": "audio/_planttest.wav", "hook": {"text": "Their secret: WATER", "highlight": "WATER"}, "callouts": CALLOUTS,
         "names": [], "sfx": [], "endHoldFrames": 12, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written, {len(CALLOUTS)} callouts")
