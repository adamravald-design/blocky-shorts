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
sf = SKYFALL(KX, KZ, 0, **SKY_WORLD["desert"])
S("hook", at(0), D, [KIT(KX, KZ, 0, "scream", [(4, "bigHappy")], clips=sf["clips"] + [AT("holdOut", sf["land"] + 4)])], sf["camera"],
  vfx=WORLD(1) + sf["vfx"] + [props(SLEDGE(SX) + APPEAR(HELD(KX, KZ, 0, JUG(0.8), fwd=1.4, up=2.7), sf["land"] + 4))],
  sfx=sf["sfx"] + [snd("pop_soft", at=sf["land"] + 4, gain=-6)], dress=False, **sf["over"])

# ---------------------------------------------------------------- 2. "...sled with a 2-ton block": low hero push on the block, the crew taking the ropes
S("block", at(8), D, CREW(SX, "neutralTalk") + [CHAR("elder", SX + 2.4, -3.4, 315, "angryTalk", clips=[AT("point", 2)])],
  DOF(path([((SX + 3.6, 1.0, 6.6), (SX + 0.2, 2.0, 0.0)), ((SX + 2.9, 0.9, 5.4), (SX + 0.2, 2.1, 0.0))], WIDE, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(2) + [props(SLEDGE(SX) + ROPES(SX))], sfx=[snd("thud", at=lf(11), gain=-6)], dress=False)
CALLOUT(11, "2 TONS", "number", sub="one stone block", y=0.27)

# ---------------------------------------------------------------- 3. "...over dry sand, and it digs in.": the crew runs on the spot, the sledge barely creeps and sinks
at(14); dig = lf(18)
S("dry", at(14), D, CREW(SX, "grittedAngry", clips=[AT("runLeaning", 0)]) + [CHAR("elder", SX + 2.6, -3.6, 70, "scream", clips=[AT("headGrab", dig + 2)])],
  DOF(path([((SX + 19.0, 11.0, 6.4), (SX + 3.2, 0.4, 0.0)), ((SX + 17.8, 10.2, 5.8), (SX + 3.2, 0.4, 0.0))], NORMAL, shake=HIT(dig, 0.4), ease="easeOutSine"), 0.005, maxblur=0.005),
  vfx=WORLD(3) + [props(MOVE(SLEDGE(SX) + ROPES(SX), 0, dig, (0.4, -0.12, 0), "out") + BERM(SX + 3.5, 0, dig - 6, dig + 20)),
                  DEBRIS([SX + 3.3, 0.3, 0], dig, 14, colors=(SAND_C, "#c4a06a"), size=(0.1, 0.22), speed=0.18, up=0.3)],
  sfx=[snd("hiss", at=4, gain=-12), snd("thud", at=dig, gain=-3)], dress=False)
CALLOUT(14, "DRY SAND", "cross", y=0.27)

# ---------------------------------------------------------------- 4. "The sand piles up in front, like a wall.": low macro on the runner tips, the berm grows
at(20); wall = lf(28)
S("berm", at(20), D, CREW(SX + 0.4, "grittedAngry", clips=[AT("runLeaning", 0)], skip=[(0, 1), (1, 1), (2, 1)]),
  DOF(path([((SX + 5.4, 0.9, 4.6), (SX + 3.2, 0.6, 0.0)), ((SX + 4.9, 0.8, 3.9), (SX + 3.2, 0.6, 0.0))], 44, ease="easeOutSine"), 0.02, maxblur=0.02),
  vfx=WORLD(4) + [props(SHIFT(SLEDGE(SX) + ROPES(SX, sides=(-1,)), (0.4, -0.12, 0)) + BERM(SX + 3.9, 0, 0, wall)
                        + ARROW([SX + 3.9, 3.4, 1.2], [SX + 3.9, 1.3, 0.6], "#e8302a", f=wall - 2, w=0.16, head=0.55)),
                  DEBRIS([SX + 3.6, 0.5, 0], 8, 10, colors=(SAND_C,), size=(0.08, 0.18), speed=0.12, up=0.25),
                  DEBRIS([SX + 3.6, 0.6, 0], wall - 4, 12, colors=(SAND_C,), size=(0.08, 0.2), speed=0.16, up=0.3)],
  sfx=[snd("hiss", at=lf(22), gain=-9), snd("thud", at=wall, gain=-4)], dress=False)

# ---------------------------------------------------------------- 5. "Now pour water on the sand first.": Kit pours in front of the sledge, a dark wet patch spreads
at(29); po = lf(30); WX, WZ = SX + 3.6, -2.4; PX, PZ = WX + 0.45, -1.3
WETP = lambda f0=0, f1=1: PATCH(WX + 0.2, -0.7, f0, f1, r=1.9, w=1.0)
S("pour", at(29), D, [KIT(WX, WZ, 0, "smug", clips=[AT("holdOut", 0)], talk=None)],
  DOF(path([((WX + 4.2, 3.4, 8.2), (WX + 0.3, 2.3, -1.6)), ((WX + 3.6, 3.2, 7.0), (WX + 0.3, 2.2, -1.6))], NORMAL, ease="easeOutSine"), 0.014, maxblur=0.014),
  vfx=WORLD(5) + [props(SLEDGE(SX) + HELD(WX, WZ, 0, JUG(0.8, tilt=-55), fwd=1.1, up=2.7) + POUR(PX, PZ, po, 999, top=2.5)
                        + [WETP(po + 3, po + 40)]), SPLASH(PX, PZ, po + 3), SPLASH(PX, PZ, po + 16, 10)],
  sfx=[snd("splash", at=po + 2, gain=-4), snd("drip", at=po + 14, gain=-6)], dress=False)

# ---------------------------------------------------------------- 6. "The water glues the grains together.": giant sand grains; blue water bridges pop between them; they pull tight
at(36); GX, GY, GZ = SX + 3.0, 3.3, 3.0; gl, tog = lf(38), lf(41)
grains, bridges = [], []
cols, rows, sp = 3, 4, 1.0
gpos = {(i, j): (GX + (i - (cols - 1) / 2) * sp + (0.12 if j % 2 else 0), GY + (j - (rows - 1) / 2) * sp * 0.92) for i in range(cols) for j in range(rows)}
for (i, j), (gx, gy) in gpos.items():
    off = [(gx - GX) * 0.35, (gy - GY) * 0.35, 0]
    grains.append(P("ball", [gx, gy, GZ], [0.46, 0.42, 0.44], ["#e0bc84", "#d4a86e", "#ead0a0"][(i + j) % 3], detail=1, flat=True, rough=0.9,
                    anim={"f0": tog - 8, "f1": tog + 6, "from": {"pos": off}, "to": {"pos": [0, 0, 0]}}))
    for (di, dj) in ((1, 0), (0, 1)):
        if (i + di, j + dj) not in gpos: continue
        hx, hy = gpos[(i + di, j + dj)]; mx, my = (gx + hx) / 2, (gy + hy) / 2
        ang = math.degrees(math.atan2(hy - gy, hx - gx))
        bridges.append(P("cyl", [mx, my, GZ + 0.05], [0.13, 0.42, 0.13], WATER_C, glow=0.9, opacity=0.9, noShadow=True, rotZ=ang - 90, pop=gl + 1 + len(bridges) % 6 * 2))
S("grains", at(36), D, [],
  DOF(path([((GX + 0.6, GY + 0.4, GZ + 8.6), (GX, GY, GZ)), ((GX + 0.4, GY + 0.3, GZ + 7.4), (GX, GY, GZ))], 40, ease="easeOutSine"), 0.03, maxblur=0.03),
  vfx=WORLD(6) + [props(SLEDGE(SX) + [WETP()] + grains + bridges),
                  DEBRIS([GX, GY + 1.6, GZ], gl - 2, 16, colors=(WATER_C, "#9ad8ff"), size=(0.06, 0.12), speed=0.08, up=0.02, shape="ball")],
  sfx=[snd("drip", at=gl, gain=-5), snd("pop_soft", at=gl + 4, gain=-6), snd("pop_soft_in", at=gl + 10, gain=-6), snd("bell_pop", at=tog + 4, gain=-4)], dress=False)
CALLOUT(38, "WATER BRIDGES", "label", sub="hold the grains", color="#3a9ae8", y=0.26)

# ---------------------------------------------------------------- 7. "The sand gets twice as stiff,": Kit knocks on the wet sand like a door
at(42); kn = lf(44)
S("knock", at(42), D, [KIT(WX + 0.2, -3.2, 0, "smug", [(45, "hollowShock")], clips=[AT("bendPick", kn - 8)], talk=None)],
  DOF(path([((WX + 4.6, 4.0, 7.8), (WX + 0.4, 2.4, -1.8)), ((WX + 3.9, 3.8, 6.8), (WX + 0.4, 2.3, -1.8))], 44, ease="easeOutSine"), 0.016, maxblur=0.016),
  vfx=WORLD(7) + [props(SLEDGE(SX) + [WETP()])],
  sfx=[snd("thud", at=kn, gain=-2), snd("thud", at=kn + 6, gain=-2), snd("click", at=kn + 12, gain=-8)], dress=False)
CALLOUT(45, "2×", "number", sub="stiffer sand", y=0.17)

# ---------------------------------------------------------------- 8. "...and the sled just slides.": the crew strolls, the sledge glides along a wet track
at(48); L8 = fr(53) - fr(48); D8 = 4.0
WET_TRACK = [P("box", [SX + 9, 0.045, 0], [24, 0.03, 3.0], WET_C, rough=0.62, noShadow=True)]
S("slide", at(48), D, CREW(SX, "bigHappy", clips=[AT("walk", 0)], path=[(0, 0), (L8, D8)]) + [KIT(SX + 3.0, 4.8, 60, "bigHappy", clips=[AT("cheerLoop", 2)], talk=None)],
  DOF(path([((SX + 20.0, 11.0, 6.6), (SX + 4.0, 0.4, 0.0)), ((SX + 23.5, 10.6, 6.2), (SX + 7.5, 0.4, 0.0))], NORMAL, ease="linear"), 0.005, maxblur=0.005),
  vfx=WORLD(8) + [props(WET_TRACK + MOVE(SLEDGE(SX) + ROPES(SX), 0, L8, (D8, 0, 0)))],
  sfx=[snd("whoosh_air", at=2, gain=-6), snd("whoosh_short", at=lf(52), gain=-6)], dress=False)
CALLOUT(52, "WET SAND", "check", y=0.27)

# ---------------------------------------------------------------- 9-10. the 2014 lab test: a sand tray, a mini sledge on a string, two pull bars
LX, LZ = 4.0, 8.0                          # the scientist's table (in the square, a fun time-jump)
def LAB(f_wet=None, f_half=None):
    it = [P("box", [LX, 2.2, LZ], [6.4, 0.18, 2.6], "#e8e8e4", rough=0.5)] + [P("box", [LX + sx, 1.1, LZ + sz], [0.14, 2.2, 0.14], "#8a9098", metal=0.6, rough=0.4)
          for sx in (-3.0, 3.0) for sz in (-1.1, 1.1)]
    it += [P("box", [LX - 1.0, 2.42, LZ], [3.8, 0.26, 1.5], "#9a9aa0", rough=0.5), P("box", [LX - 1.0, 2.5, LZ], [3.6, 0.14, 1.3], SAND_C, tex={"kind": "sand", "tile": 2})]
    if f_wet is not None:
        it.append(P("box", [LX - 1.0, 2.52, LZ], [3.6, 0.14, 1.3], WET_C, rough=0.3, soft=True, name="wet tray", show=[f_wet, 10 ** 6], anim={"f0": f_wet, "f1": f_wet + 8, "from": {"scale": [0.1, 1, 1]}, "to": {"scale": [1, 1, 1]}}))
    it += SHIFT(SLEDGE(0, 0, True, 0.22), (LX - 2.0, 2.58, LZ))                               # the mini sledge
    it += [SEG((LX - 1.35, 2.78, LZ), (LX + 1.0, 2.9, LZ), w=0.04, color="#f4f4f4"),            # string -> force gauge
           P("cyl", [LX + 1.3, 2.9, LZ], [0.2, 0.7, 0.2], "#e8b020", rotZ=90, metal=0.3, rough=0.4), P("box", [LX + 1.9, 2.9, LZ], [0.5, 0.16, 0.16], "#3a3a40")]
    it += [P("box", [LX - 2.6, 2.33, LZ - 0.5], [1.6, 0.06, 1.1], "#2a2a30"), P("box", [LX - 2.6, 2.85, LZ - 1.05], [1.6, 1.0, 0.06], "#1a1a20", rotX=-12),
           P("box", [LX - 2.6, 2.85, LZ - 1.01], [1.4, 0.8, 0.02], "#4ab0e8", glow=0.6, rotX=-12)]   # a laptop
    for k, (bx, col) in enumerate([(LX + 2.3, "#e8402a"), (LX + 3.4, "#3ac85a")]):            # two pull bars: dry (red) and wet (green)
        it += [P("box", [bx, 2.3 + 1.75, LZ - 0.4], [0.9, 3.5, 0.5], "#2a2a30", rough=0.4),
               P("box", [bx, 2.5, LZ - 0.12], [0.62, 3.1, 0.12], col, glow=0.5, anchor="bottom", noShadow=True,
                 **({"anim": {"f0": f_half - 10, "f1": f_half + 4, "ease": "out", "from": {"scale": [1, 1, 1]}, "to": {"scale": [1, 0.5, 1]}}} if (k == 1 and f_half is not None) else {}))]
        it.append(P("ball", [bx, 6.3, LZ - 0.3], [0.28, 0.34, 0.28], ["#d8b480", WATER_C][k], glow=0.3 * k))
    return it
LAB = ASSET(LAB)
at(53)
S("lab", at(53), D, [CHAR("master", LX - 0.6, LZ - 2.9, 0, "neutralTalk", [(56, "smug")], clips=[AT("inspect", 2)]),
                     ],
  DOF(path([((LX - 0.4, 4.6, LZ + 10.5), (LX - 0.6, 3.2, LZ - 0.5)), ((LX - 0.3, 4.4, LZ + 9.2), (LX - 0.6, 3.2, LZ - 0.5))], NORMAL, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(9) + [props(LAB())], sfx=[snd("camera_shutter", at=lf(56), gain=-6)], dress=False)
CALLOUT(54, "TESTED IN 2014", "stamp", y=0.28)
at(58); hf = lf(67)
S("half", at(58), D, [CHAR("master", LX - 0.6, LZ - 2.9, 0, "neutralTalk", [(67, "bigHappy")], clips=[AT("point", hf - 4)])],
  DOF(path([((LX + 2.0, 5.4, LZ + 10.0), (LX + 1.6, 3.4, LZ - 0.3)), ((LX + 2.1, 5.2, LZ + 8.8), (LX + 1.8, 3.4, LZ - 0.3))], 42, ease="easeOutSine"), 0.018, maxblur=0.018),
  vfx=WORLD(10) + [props(LAB(f_wet=lf(61), f_half=hf)), SPLASH(LX - 1.0, LZ, lf(61), 10, 0.5)],
  sfx=[snd("drip", at=lf(61), gain=-6), snd("riser", at=hf - 14, gain=-12), snd("pop_b", at=hf, gain=-4)], dress=False)
CALLOUT(67, "½", "number", sub="the pulling force", y=0.2, carry=True)   # "half the workers" is about this number

# ---------------------------------------------------------------- 11. "That's half the workers.": three let go and stroll off; the sledge keeps going
at(68); L11 = fr(72) - fr(68); D0 = 4.0; D11 = 2.2; lg = 6
leavers = [(0, 1), (1, 1), (2, 1)]          # the near (+z) row lets go, turns and strolls back in single file, waving with the outer hand (side by side they would clash)
S("workers", at(68), D, CREW(SX + D0, "bigHappy", clips=[AT("walk", 0)], path=[(0, 0), (L11, D11)], skip=leavers)
                        + [CHAR(["smith", "strong"][(i + j) % 2], SX + D0 + PULL_X[i], ROW_Z, None, "smug", clips=[AT("walk", 0), AT("waveL", lg + 2)],
                                path=[{"f": 0, "pos": [SX + D0 + PULL_X[i], ROW_Z]}, {"f": lg, "pos": [SX + D0 + PULL_X[i] - (0.9 if i == 0 else 1.4), ROW_Z + (1.3 if i == 0 else 0.5)]},
                                      {"f": L11 + 30, "pos": [SX + D0 + PULL_X[i] - 9.0, ROW_Z + (3.2 if i == 0 else 2.6)]}])   # the first one passes the sledge: wider
                           for i, j in leavers],
  DOF(path([((SX + D0 + 21.0, 15.0, 13.0), (SX + D0 + 8.0, 0.6, 2.6)), ((SX + D0 + 21.4, 14.4, 12.2), (SX + D0 + 8.6, 0.6, 2.8))], NORMAL, ease="linear"), 0.004, maxblur=0.004),
  vfx=CLEAR(WORLD(11), [(9, 9, 1.6), (15.8, 6.8, 2.4), (13.5, 9, 3.6)]) + [props(WET_TRACK + MOVE(SLEDGE(SX + D0) + ROPES(SX + D0, sides=(-1,)), 0, L11, (D11, 0, 0))
                        + [dict(i, show=[0, lg]) for i in MOVE(ROPES(SX + D0, sides=(1,)), 0, L11, (D11, 0, 0))]
                        + MOVE([SEG((SX + D0 + 2.9, 0.6, 0.95), (SX + D0 + PULL_X[-1] + 0.8, 0.08, 0.7), show=[lg, 10 ** 6], name="dropped rope")], 0, L11, (D11, 0, 0)))],
  sfx=[snd("pop_c", at=lf(69), gain=-6), snd("whoosh_short", at=lg, gain=-8)], dress=False)

# ---------------------------------------------------------------- 12. "Too much water? Stuck again.": Ama dumps a whole jar, mud, the sledge sinks
at(72); dump, stuck = lf(73), lf(75); MX = SX + 8.6; AZ = -3.0
S("mud", at(72), D, CREW(SX + 6.2, "grittedAngry", [(75, "scream")], clips=[AT("runLeaning", 0)])
                    + [CHAR("ama", MX, AZ, 0, "laugh", [(75, "hollowShock")], clips=[AT("holdOut", 0), AT("headGrab", stuck + 2)]),
                       KIT(SX + 6.6, 3.6, 25, "worried", [(75, "disgust")], clips=[AT("headGrab", stuck + 3)], talk=None)],
  DOF(path([((MX + 2.6, 3.8, 10.5), (MX - 1.8, 1.6, -1.0)), ((MX + 2.3, 3.6, 9.4), (MX - 1.8, 1.5, -1.0))], WIDE, shake=HIT(stuck, 0.5), ease="easeOutSine"), 0.008, maxblur=0.008),
  vfx=WORLD(12) + [props(WET_TRACK + MOVE(SLEDGE(SX + 6.2) + ROPES(SX + 6.2), stuck - 2, stuck + 6, (0, -0.38, 0), "out")
                         + MOVE(HELD(MX, AZ, 0, JUG(1.25, tilt=-80), fwd=1.65, up=2.9), stuck - 1, stuck + 4, (0.3, -2.25, 0.5), "in")   # she lets go to grab her head: the jug drops
                         + POUR(MX + 0.6, AZ + 1.65, dump, stuck - 1, top=2.8, thick=0.3)
                         + [PATCH(MX - 1.0, -0.6, dump + 2, stuck + 4, r=4.4, w=0.85, color=MUD_C, y=0.06)]),
                  SPLASH(MX + 0.6, AZ + 1.65, dump + 2, 22, 1.5), DEBRIS([SX + 9.1, 0.3, 0], stuck, 16, colors=(MUD_C, "#6a4a30"), size=(0.1, 0.24), speed=0.2, up=0.4, shape="ball")],
  sfx=[snd("splash", at=dump + 1, gain=-1), snd("thud", at=stuck, gain=-2), snd("thud", at=stuck + 4, gain=-10)], dress=False)
CALLOUT(75, "TOO WET", "cross", y=0.27)

# ---------------------------------------------------------------- 13-14. the tomb of Djehutihotep: a torch-lit wall painting of the statue on its sledge
TOMB_LOOK = {"lights": {"hemi": {"sky": "#ffd8a8", "ground": "#6a4a30", "intensity": 1.5}, "key": {"color": "#ffc890", "intensity": 0.9, "from": [0.25, 0.45, 1.0], "shadow": False}},
             "fog": {"color": "#2a1a0e", "density": 0.006}}
OCHRE, INK, RED_B, KILT = "#d6bc88", "#2a1a12", "#a8502e", "#f2ead8"
def FIGURE(x, y, z, s=0.55, pour=False):
    """one painted worker in profile, walking left (-x), leaning into a rope (thin boxes on the wall)"""
    q = lambda dx, dy, w, h, c, rz=0: P("box", [x + dx * s, y + dy * s, z], [w * s, h * s, 0.03], c, rotZ=rz, noShadow=True)
    if pour:
        return [q(0, 1.55, 0.55, 1.1, RED_B), q(0.1, 2.35, 0.55, 0.55, INK), q(0, 0.85, 0.7, 0.45, KILT), q(-0.15, 0.3, 0.18, 0.9, RED_B), q(0.15, 0.3, 0.18, 0.9, RED_B),
                q(0.5, 1.9, 0.7, 0.16, RED_B, 30), q(0.9, 2.05, 0.4, 0.5, "#8a4a2a"), q(1.05, 0.9, 0.1, 1.9, "#3a8ae0")]   # arm, jar, water
    return [q(0, 1.55, 0.55, 1.1, RED_B, -12), q(-0.2, 2.35, 0.55, 0.55, INK), q(0.02, 0.85, 0.7, 0.45, KILT),       # body, head, kilt
            q(-0.25, 0.3, 0.18, 0.9, RED_B, -25), q(0.25, 0.3, 0.18, 0.9, RED_B, 20), q(-0.55, 1.75, 0.8, 0.16, RED_B, 18)]   # legs, arm forward
def TOMB():
    W_Z = -3.0; z = W_Z + 0.27; it = []
    t = {"kind": "grit", "tile": 5, "strength": 1.2}
    it += [P("box", [0, 4, W_Z], [28, 8, 0.5], OCHRE, tex=t), P("box", [0, 8.2, 5], [28, 0.4, 17], "#6a4a2e", tex=t),                  # painted wall, ceiling
           P("box", [-13.5, 4, 5], [0.5, 8, 17], "#a88a5a", tex=t), P("box", [13.5, 4, 5], [0.5, 8, 17], "#a88a5a", tex=t), P("box", [0, 4, 13.5], [28, 8, 0.5], "#a88a5a", tex=t),
           P("box", [0, 0.06, 5], [28, 0.12, 17], "#8a7050", tex={"kind": "grit", "tile": 6})]
    it += [P("box", [0, 7.35, z], [26, 0.22, 0.03], "#2a5a9a"), P("box", [0, 7.0, z], [26, 0.22, 0.03], RED_B), P("box", [0, 0.55, z], [26, 0.3, 0.03], INK)]   # border bands
    cx = 5.5                                                                                                                            # the colossus on its sledge
    it += [P("box", [cx, 1.2, z], [5.6, 0.3, 0.03], "#7a4a2a"), P("box", [cx + 2.9, 1.35, z], [0.7, 0.3, 0.03], "#7a4a2a", rotZ=25)]
    it += [P("box", [cx - 0.6, 2.6, z], [2.6, 2.4, 0.03], "#efe6d0"), P("box", [cx + 0.6, 3.0, z], [1.4, 0.6, 0.03], "#efe6d0"),
           P("box", [cx + 1.1, 2.1, z], [0.6, 1.4, 0.03], "#efe6d0"), P("box", [cx - 0.8, 4.6, z], [1.4, 2.2, 0.03], "#efe6d0"),
           P("box", [cx - 0.7, 6.1, z], [1.2, 1.1, 0.03], "#efe6d0"), P("box", [cx - 1.1, 6.0, z], [0.9, 1.4, 0.03], "#2a5a9a"),
           P("box", [cx - 0.3, 6.25, z + 0.005], [0.18, 0.12, 0.03], INK),
           P("box", [cx - 0.8, 5.55, z + 0.006], [1.5, 0.22, 0.03], "#2a5a9a"), P("box", [cx - 0.8, 5.3, z + 0.006], [1.5, 0.14, 0.03], RED_B),   # collar
           P("box", [cx - 0.8, 3.65, z + 0.006], [1.5, 0.16, 0.03], "#d8a830"), P("box", [cx - 0.6, 2.6, z + 0.006], [2.6, 0.06, 0.03], INK),     # belt, seat line
           P("box", [cx - 1.92, 2.6, z + 0.006], [0.06, 2.4, 0.03], INK), P("box", [cx + 0.72, 2.6, z + 0.006], [0.06, 2.4, 0.03], INK),
           P("box", [cx - 0.1, 4.6, z + 0.006], [0.06, 2.2, 0.03], INK), P("box", [cx - 1.5, 4.6, z + 0.006], [0.06, 2.2, 0.03], INK)]
    for row, ry in enumerate((1.25, 2.75, 4.25)):                                                                                       # rows of pullers on ropes
        it.append(P("box", [-3.2, ry + 1.05, z + 0.004], [15.2, 0.07, 0.03], "#5a3a22"))
        for k in range(9): it += FIGURE(-10.0 + k * 1.55 + (row % 2) * 0.4, ry, z + 0.008)
    it += FIGURE(cx + 3.4, 1.3, z + 0.008, pour=True)                                                                                   # the man pouring water
    for k in range(18):                                                                                                                 # hieroglyph columns
        it.append(P("box", [-12.2 + (k % 3) * 0.5, 2 + (k // 3) * 0.75, z], [0.3, 0.3, 0.03], [INK, "#2a5a9a", RED_B][k % 3]))
        it.append(P("box", [10.6 + (k % 3) * 0.5, 2 + (k // 3) * 0.75, z], [0.3, 0.3, 0.03], [INK, RED_B, "#2a5a9a"][k % 3]))
    for tx in (-7.5, 9.5):                                                                                                              # torch brackets
        it += [P("cyl", [tx, 4.6, W_Z + 0.6], [0.12, 1.2, 0.18], "#3a2a1a"), P("cyl", [tx, 5.25, W_Z + 0.6], [0.26, 0.25, 0.18], "#2a1a10")]
    return it
TOMB = ASSET(TOMB)
TOMB_FX = lambda: [props(TOMB()), FLAME(-7.5, 5.55, -2.4, 0.8, 9), FLAME(9.5, 5.55, -2.4, 0.8, 9),
                   {"type": "lamp", "pos": [-7.5, 5.8, -1.6], "color": "#ffb060", "light": 18, "reach": 22},
                   {"type": "lamp", "pos": [9.5, 5.8, -1.6], "color": "#ffb060", "light": 18, "reach": 22},
                   {"type": "lamp", "pos": [0.0, 5.0, 6.0], "color": "#ffc888", "light": 10, "reach": 20},
                   {"type": "embers", "count": 120, "box": [24, 7, 10], "centre": [0, 4, 2], "size": 0.05, "hot": "#ffe8c0", "cool": "#c8a070", "gain": 0.5, "rise": 0.1, "wind": [0.2, 0.05]}]
at(77)
S("tomb", at(77), D, [KIT(-0.5, 4.2, 180, "neutralTalk", [(81, "hollowShock")], clips=[AT("point", lf(81))], talk=None)],
  DOF(path([((1.6, 4.6, 11.5), (0.0, 3.6, -3.0)), ((1.2, 4.4, 9.6), (0.0, 3.6, -3.0))], WIDE, ease="easeOutSine"), 0.008, maxblur=0.008),
  vfx=TOMB_FX(), sfx=[snd("fire", at=0, gain=-14), snd("whoosh_air", at=0, gain=-10)], dress=False, lookOverrides=TOMB_LOOK)
at(85)
S("painting", at(85), D, [],
  DOF(path([((-6.0, 3.6, 6.4), (-6.0, 3.4, -3.0)), ((1.5, 3.8, 7.0), (3.5, 3.6, -3.0)), ((5.8, 3.9, 7.6), (6.6, 3.7, -3.0))], 44, ease="linear"), 0.008, maxblur=0.008),
  vfx=TOMB_FX(), sfx=[snd("riser", at=6, gain=-14)], dress=False, lookOverrides=TOMB_LOOK)
CALLOUT(86, "~4,000", "number", sub="years old", y=0.25)

# ---------------------------------------------------------------- 15-17. the real thing: a colossus on a giant sledge, rows of men on ropes, Kit pouring water
def COLOSSUS(x, z, s=1.25):
    """a seated king, facing +x, on a giant sledge"""
    c, t = "#ece2cc", {"kind": "grit", "tile": 4, "strength": 1.2}; Y0 = 1.3
    sl = [P("box", [x, 0.55, z + sz], [16, 1.1, 1.2], WOOD, tex={"kind": "wood", "tile": 2}) for sz in (-2.6, 2.6)] + \
         [P("box", [x + 8.8, 0.9, z + sz], [2.4, 1.0, 1.2], WOOD, rotZ=26, tex={"kind": "wood", "tile": 2}) for sz in (-2.6, 2.6)] + \
         [P("box", [x - 6 + k * 2.4, 1.2, z], [0.9, 0.5, 6.6], "#5e3c22") for k in range(6)]
    q = lambda dx, dy, w, h, d, col=c: P("box", [x + dx * s, Y0 + dy * s, z], [w * s, h * s, d * s], col, tex=t)
    st = [q(-1.0, 1.0, 7.0, 2.0, 6.0, "#d8c8a4"),                                   # plinth
          q(-1.4, 4.4, 4.4, 4.8, 4.8), q(2.0, 4.4, 1.6, 4.8, 3.8), q(0.6, 7.3, 4.4, 1.4, 3.8),   # seat, shins, thighs
          q(-1.6, 10.2, 2.4, 5.0, 4.0), q(-1.4, 13.9, 2.2, 2.4, 2.2),               # torso, head
          q(-1.8, 14.1, 2.2, 2.8, 3.4, "#e0cc8a"), q(-0.2, 12.4, 0.5, 1.2, 0.5)]    # headdress, beard
    st += [P("box", [x + (-1.4 + 1.12) * s, Y0 + 14.2 * s, z + sz * s], [0.06, 0.22 * s, 0.4 * s], INK) for sz in (-0.5, 0.5)]   # eyes
    for sz in (-1.0, 1.0):                                                           # forearms on the knees, upper arms, headdress lappets
        st += [P("box", [x + 0.6 * s, Y0 + 8.6 * s, z + sz * 1.5 * s], [2.8 * s, 0.9 * s, 0.9 * s], c, tex=t),
               P("box", [x - 1.4 * s, Y0 + 10.4 * s, z + sz * 2.2 * s], [0.9 * s, 2.8 * s, 0.9 * s], c, tex=t),
               P("box", [x - 0.9 * s, Y0 + 12.6 * s, z + sz * 1.35 * s], [0.7 * s, 2.6 * s, 0.6 * s], "#e0cc8a", tex=t)]
    return sl + st
COLOSSUS = ASSET(COLOSSUS)
# 172 men = 6 rope teams of 28-29. Lanes 4.2 apart (a man is 4 wide across the arms), each rope runs along its team's outer
# hands; a team marches as one (engine crowd "march"), so nobody walks through anybody and the whole mass moves with the statue
LANES = (-10.6, -6.4, -2.2, 2.2, 6.4, 10.6); TEAM = (28, 29, 29, 29, 29, 28); GAP = 2.5; ROPE_Y = 2.7   # 2.5: arms held out 42 deg reach 1.7 ahead
ROPE_Z = tuple(lz + (1.5 if lz > 0 else -1.5) for lz in LANES)
def BIG_ROPES(x, x1=None):
    it = []
    for rz in ROPE_Z:
        xe = x1 if x1 is not None else x + 15.0 + max(TEAM) * GAP + 1.0
        it += [SEG((x + 9.5, 1.2, rz * 0.3), (x + 15.0, ROPE_Y, rz), w=0.18), SEG((x + 15.0, ROPE_Y, rz), (xe, ROPE_Y, rz), w=0.18)]
    return it
V_PULL = 0.025                              # studs per frame: statue, sledge, ropes and all 172 men move together
GANG = lambda mood="worried", seed=1, v=V_PULL: [crowd([CX + 16.0, CZ + lz - 0.05, CX + 16.0 + TEAM[k] * GAP, CZ + lz + 0.05], TEAM[k], "egypt", 90, seed + k,
                                                       mood=mood, walk=1.0, walkDir=90, march=True, speed=v, stride=1.2, hold=42, lean=12, gap=GAP)
                                                 for k, lz in enumerate(LANES)]
STATUE_ITEMS = lambda: COLOSSUS(CX, CZ) + SHIFT(BIG_ROPES(CX), (0, 0, CZ))
WET_ROAD = lambda: [P("box", [CX + 40, 0.045, CZ], [70, 0.03, 26], WET_C, rough=0.62, noShadow=True)]
SHADOW_C = {"focus": [CX + 16, 0, CZ], "extent": 48}
at(89); L15 = fr(95) - fr(89); kx, kz = CX + 12.0, CZ + 0.0          # Kit = the water guy, on the track just in front of the sledge's tip
S("statue", at(89), D, [KIT(kx + 2.0, kz, 90, "neutralTalk", clips=[AT("holdOut", 0)], talk=None)],
  DOF(path([((CX + 102, 11.0, CZ + 19), (CX + 18, 9.0, CZ)), ((CX + 106, 19.0, CZ + 23), (CX + 18, 9.0, CZ))], 32, ease="easeInOutSine"), 0.003, maxblur=0.003),   # back far enough that no puller's head looms (collide.ts)
  vfx=WORLD(15) + [props(MOVE(STATUE_ITEMS(), 0, L15, (V_PULL * L15, 0, 0)) + WET_ROAD()),
                   props(HELD(kx + 2.0, kz, 90, JUG(0.8, tilt=-55), fwd=1.1, up=2.7) + POUR(kx + 3.5, kz, 0, 999, top=2.5))],
  crowds=GANG("worried", 3) + HAUL_CROWDS(40), sfx=[snd("crowd_panic", at=0, gain=-16), snd("thud", at=lf(91), gain=-8)], dress=False, shadow=SHADOW_C)
CALLOUT(89, "172", "number", sub="men pulling", y=0.25)
# the two close-ups look back at Kit from inside the gap between the inner teams: the teams are behind the camera, so they are left out
at(95)
S("water_guy", at(95), D, [KIT(kx, kz, 90, "dotSmile", clips=[AT("holdOut", 0)], talk=None)],
  DOF(path([((kx + 6.4, 1.6, kz - 0.6), (kx + 0.6, 3.2, kz)), ((kx + 5.4, 1.5, kz - 0.6), (kx + 0.6, 3.4, kz))], 46, ease="easeOutSine"), 0.016, maxblur=0.016),
  vfx=WORLD(16) + [props(STATUE_ITEMS() + WET_ROAD()),
                   props(HELD(kx, kz, 90, JUG(0.8, tilt=-55), fwd=1.1, up=2.7) + POUR(kx + 1.5, kz, 0, 999, top=2.5) + [PATCH(kx + 1.7, kz, 0, 20, r=1.4)]),
                   SPLASH(kx + 1.5, kz, 2), SPLASH(kx + 1.5, kz, 16, 10)], crowds=HAUL_CROWDS(40),
  sfx=[snd("crowd_panic", at=0, gain=-18), snd("splash", at=1, gain=-8), snd("drip", at=14, gain=-8)], dress=False, shadow=SHADOW_C)
at(100)
S("easiest", at(100), D, [KIT(kx, kz, 90, "smug", clips=[AT("holdOut", 0), AT("nod", lf(101))], talk=None)],
  DOF(path([((kx + 6.6, 4.0, kz - 0.6), (kx, 3.4, kz)), ((kx + 5.2, 4.0, kz - 0.6), (kx, 3.45, kz))], NORMAL, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(17) + [props(STATUE_ITEMS() + WET_ROAD()), props(HELD(kx, kz, 90, JUG(0.8), fwd=1.9, up=2.15))], crowds=HAUL_CROWDS(40),   # jug low and forward, camera aimed so the klerk logo sits above the caption
  sfx=[snd("crowd_cheer", at=0, gain=-20), snd("pop_soft", at=lf(101), gain=-8)], dress=False, shadow=SHADOW_C)

story = {"audio": "audio/egypt.wav", "hook": {"text": "Their secret: WATER", "highlight": "WATER"}, "callouts": CALLOUTS,
         "names": [], "sfx": [], "endHoldFrames": 24, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written, {len(CALLOUTS)} callouts")
