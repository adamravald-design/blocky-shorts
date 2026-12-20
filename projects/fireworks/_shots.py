# ==== fireworks: "Every firework color is a burning metal."  Blue hour over the village (cinematic kit, night mode).
# Kit skydives THROUGH bursting fireworks into the plaza; red / green / blue over the pagoda; the workshop (stars, powders,
# the shell cut open with the katana); the mortar launch; the big boom; the atom; three colours; blue overheats to white; the perfect blue.
NIGHT = "villageNight"
AV = [(0, 3, 1.6), (-7, 6, 3.2), (2.4, 4, 2.0), (3, 0, 1.6)]
WORLD = lambda seed: VILLAGE(seed, avoid=AV, night=True)
TX, TZ = -7.0, 6.0                      # the firework-maker's table
def STALL(x, z):
    t = {"kind": "wood", "tile": 1.6}
    it = [P("box", [x, 2.5, z], [5.2, 0.3, 2.4], "#8a5e3a", tex=t)] + [P("box", [x + sx, 1.2, z + sz], [0.3, 2.4, 0.3], TIMBER) for sx in (-2.3, 2.3) for sz in (-1.0, 1.0)]
    for k, c in enumerate(["#e83a2a", "#3ad84a", "#3a5cf0"]):                  # three bowls of metal salt
        bx = x - 1.6 + k * 1.6
        it += [P("cyl", [bx, 2.9, z - 0.7], [0.55, 0.5, 0.42], "#5a4a3e"), P("cyl", [bx, 3.13, z - 0.7], [0.48, 0.06], c)]
    return it
def PELLETS(x, z, f0, rows=3, cols=6):
    """star pellets popping onto the table row by row (red, green, blue)"""
    return [P("ball", [x - 1.5 + j * 0.6, 2.88, z + 0.1 + i * 0.45], [0.2], ["#ff3a2a", "#3aff4a", "#3a5cff"][i], glow=0.35, detail=1, pop=f0 + i * 6 + j * 2)
            for i in range(rows) for j in range(cols)]

# 1 -- HOOK: Kit skydives face down through red, green and blue bursts and slams into the lantern-lit plaza (0 - 2.4 s)
sf = SKYFALL(0, 3, 0, far="#5e6a4a", world="japan", night=True)
fall = [FIREWORK([-22, 345, 26], 4, "red", n=140, speed=2.6, drag=0.1, life=30, size=0.8, light=110, flash=0.35),
        FIREWORK([24, 255, 30], 13, "green", n=140, speed=2.6, drag=0.1, life=30, size=0.8, light=110, flash=0.35),
        FIREWORK([-20, 170, 34], 22, "blue", n=140, speed=2.6, drag=0.1, life=30, size=0.8, light=110, flash=0.35),
        FIREWORK([-10, 26, -50], 58, "red", n=120, speed=1.3, size=0.42, light=140)]
S("hook", at(0), NIGHT, [KIT(0, 3, 0, "scream", [(6, "bigHappy")], clips=sf["clips"] + [AT("armsUp", sf["land"] + 6)])], sf["camera"],
  vfx=WORLD(1) + sf["vfx"] + fall,
  sfx=sf["sfx"] + FIREWORK_SOUNDS(4, gain=-5) + FIREWORK_SOUNDS(13, gain=-5) + FIREWORK_SOUNDS(22, gain=-5) + FIREWORK_SOUNDS(58, gain=-3),
  lookOverrides={"fog": {"color": "#2c2a4a", "density": 0.0009}}, dress=False)

# 2 -- "Red is strontium": a red burst over the pagoda, Ama laughing and cheering under it
S("red", at(8), NIGHT, [CHAR("ama", 3.6, 5.4, -12, "laugh", clips=[AT("cheerLoop", 0)]), CHAR("master", -3.4, 1.0, 20, "smug")],
  DOF(path([((2.6, 2.3, 14.0), (-1.5, 9.5, -20)), ((2.2, 2.4, 12.8), (-1.5, 10.5, -20))], WIDE, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(2) + [FIREWORK([-6, 32, -48], -3, "red", n=150, speed=1.4, size=0.5, light=180)], sfx=[snd("crackle", at=2, gain=-8)], dress=False)

# 3 -- "Green is barium": green burst, the elder and the smith gasp
S("green", at(10), NIGHT, [CHAR("elder", -1.6, 4.6, -24, "hollowShock", clips=[AT("gasp", 3)]), CHAR("smith", 1.9, 3.0, -35, "hollowShock", clips=[AT("gasp", 4)])],
  DOF(path([((-5.5, 2.6, 13.5), (3.0, 10.0, -24)), ((-5.0, 2.7, 12.4), (3.0, 11.0, -24))], WIDE, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(3) + [FIREWORK([9, 34, -46], 2, "green", n=150, speed=1.4, size=0.5, light=180)], sfx=FIREWORK_SOUNDS(2, gain=-6), dress=False)

# 4 -- "Blue is copper. The hardest one.": a small, weak blue burst; Kit and the strongman puzzle over it
S("blue", at(13), NIGHT, [KIT(0, 3, 12, "neutralTalk", [(16, "worried")]), CHAR("strong", 2.6, 2.2, -12, "deadpan", [(16, "worried")])],
  DOF(path([((1.8, 4.6, 12.5), (1.2, 5.6, 1.5)), ((1.6, 4.6, 11.4), (1.2, 5.8, 1.5))], NORMAL, ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=WORLD(4) + [FIREWORK([-2, 20, -30], 3, "blue", n=60, speed=0.9, life=30, size=0.36, light=90)], sfx=FIREWORK_SOUNDS(3, gain=-7), dress=False)

# 5 -- "First, roll tiny pellets called stars.": the smith at the workshop table, star pellets popping on row by row
S("stars", at(19), NIGHT, [CHAR("smith", TX, TZ - 2.0, 0, "neutralTalk", clips=[AT("inspect", 0)])],
  DOF(path([((TX + 2.0, 5.6, TZ + 7.5), (TX, 3.6, TZ)), ((TX + 1.6, 5.4, TZ + 6.6), (TX, 3.6, TZ))], NORMAL, ease="easeOutSine"), 0.014, maxblur=0.014),
  vfx=WORLD(5) + [props(STALL(TX, TZ) + PELLETS(TX, TZ, lf(22))), {"type": "lamp", "pos": [TX, 6.5, TZ + 1], "color": "#ffc070", "light": 6, "reach": 12}],
  sfx=[snd("pop_soft", at=lf(22)), snd("pop_c", at=lf(22) + 6), snd("pop_soft_in", at=lf(22) + 12)], dress=False)

# 6 -- "Metal salt, fuel and an oxidizer, packed tight.": three heaps pop in on their words, then squeeze into one glowing star
def HEAP(x, z, color, f, f_gone):
    return P("cyl", [x, 3.0, z], [0.0, 0.7, 0.6], color, rough=0.95, pop=f, show=[f, f_gone])
at(25); pk = lf(31)
S("powders", at(25), NIGHT, [],
  DOF(path([((TX + 0.6, 5.6, TZ + 8.2), (TX, 3.0, TZ + 0.2)), ((TX + 0.5, 5.2, TZ + 7.2), (TX, 3.0, TZ + 0.2))], 40, ease="easeOutSine"), 0.022, maxblur=0.022),
  vfx=WORLD(6) + [props(STALL(TX, TZ) + [HEAP(TX - 1.5, TZ + 0.3, "#e8402a", lf(26), pk), HEAP(TX, TZ + 0.3, "#3a3a44", lf(27), pk), HEAP(TX + 1.5, TZ + 0.3, "#f2f2f6", lf(30), pk),
                                         P("ball", [TX, 3.1, TZ + 0.3], [0.42], "#ff4a2a", glow=0.8, detail=2, pop=pk + 1)]),
                  {"type": "lamp", "pos": [TX, 6.5, TZ + 1], "color": "#ffc070", "light": 6, "reach": 12}],
  sfx=[snd("pop_b", at=lf(26)), snd("pop_c", at=lf(27)), snd("pop_soft", at=lf(30)), snd("bell_pop", at=pk + 1, gain=-3)], dress=False)

# 7 -- "Pack them round a gunpowder core in a paper shell.": Kit cuts a shell in half with the katana: core + stars inside
SX, SY, SZ = 2.0, 3.4, 4.0
cutf = 5
sw = SWING(-2.4, 4.0, 90, cutf, "down", radius=3.6, width=1.1)
S("shell", at(33), NIGHT, [KIT(-2.4, 4.0, 90, "angryFrown", clips=[AT("stance", -20)] + sw["clips"] + [AT("point", lf(37) + 2)], prop="katana", talk=None)],
  DOF(path([((0.7, 4.5, 15.6), (0.5, 3.6, 4.0)), ((0.8, 4.4, 14.4), (0.7, 3.6, 4.0))], 48, shake=sw["shake"], ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=WORLD(7) + [props([P("cyl", [SX, 0.8, SZ], [0.35, 1.6], TIMBER), P("cyl", [SX, 1.62, SZ], [0.9, 0.1], TIMBER)] + SHELL_CUTAWAY(SX, SY, SZ, cutf, 1.4)
                      + ARROW([SX - 3.6, SY + 2.4, SZ + 0.6], [SX - 0.55, SY + 0.3, SZ + 0.6], "#ffd040", f=lf(38), w=0.14, head=0.5)
                      + ARROW([SX + 1.2, SY + 3.8, SZ + 0.6], [SX + 1.2, SY + 1.7, SZ + 0.6], "#ffd040", f=lf(41), w=0.14, head=0.5)),
              {"type": "lamp", "pos": [SX - 0.5, 6, SZ + 3.5], "color": "#ffd8a0", "light": 8, "reach": 14}] + sw["vfx"],
  sfx=sw["sfx"] + [snd("thud", at=cutf + 6, gain=-6), snd("pop_soft", at=lf(38)), snd("pop_soft_in", at=lf(41))], motionBlur=sw["blur"], dress=False)

# 8 -- "Black powder blasts it up to...": the mortar fires (lit, sharp), the camera tilts after the shell's spark trail
MX, MZ = 3.0, 0.0
at(43); lt = lf(45)
RISE, TOP = 60, 46.0
def shell_y(t):                     # same ease-out climb as the engine's launch (mouth 2.4 -> TOP over RISE frames)
    u = min(1, max(0, t / RISE)); return 2.4 + (TOP - 2.4) * (1 - (1 - u) ** 2.2)
L8 = fr(49) - fr(43)
LAUNCH_KEYS = [{"f": 0, "pos": [MX + 5.5, 2.2, MZ + 12.0], "target": [MX, 2.4, MZ]}, {"f": lt + 4, "pos": [MX + 5.4, 2.2, MZ + 11.8], "target": [MX, 2.8, MZ], "ease": "linear"}]
for k, t in enumerate([10, 16, 22, L8 - lt]):
    u = (t / (L8 - lt)) ** 0.8
    LAUNCH_KEYS.append({"f": lt + t, "pos": [MX + 5.4 + 1.6 * u, 2.2 + 1.6 * u, MZ + 11.8 + 9 * u], "target": [MX, max(3.0, shell_y(t) - 3), MZ - 4 * min(1, t / RISE)],
                        "ease": "easeInOutSine" if k == 0 else "linear"})
S("launch", at(43), NIGHT, [CHAR("smith", MX - 3.8, MZ + 0.2, 75, "grittedAngry", clips=[AT("point", 0), AT("gasp", lt)]),
                             CHAR("elder", MX - 5.0, MZ - 2.4, 35, "scream", clips=[AT("headGrab", lt + 1)]), CHAR("ama", MX - 7.2, MZ - 4.2, 30, "hollowShock", clips=[AT("headGrab", lt + 2)])],
  {"fov": WIDE, "keys": LAUNCH_KEYS, "shake": HIT(lt, 0.5), "dof": {"aperture": 0.004, "maxblur": 0.004}},
  vfx=WORLD(8) + [props(MORTAR(MX, MZ) + PUFF(MX, 2.6, MZ, lt, 12, "#9a94a4", 1.4, 2.4, 4.5, 24)), SPARKS([MX, 2.5, MZ], lt, 40, 10),
              FIREWORK([MX, TOP, MZ - 4], lt + RISE, "mix", launch=[MX, 2.4, MZ], rise=RISE),
              {"type": "lamp", "pos": [MX + 1.2, 3.6, MZ + 2.6], "color": "#ffc070", "light": 14, "reach": 10}],
  sfx=[snd("launch", at=lt, gain=-2)], dress=False)

# 8b -- "...300 meters.": a drone shot high above the town: the shell climbs toward us over the lantern-lit streets
S("rise", at(49), NIGHT, [],
  {"fov": 52, "keys": [{"u": 0, "pos": [MX + 12, 118, MZ + 26], "target": [MX, 36, MZ - 3]}, {"u": 1, "pos": [MX + 12, 128, MZ + 28], "target": [MX, 44, MZ - 3], "ease": "linear"}]},
  vfx=WORLD(15) + [{"type": "landscape", "centre": [0, 3], "keep": 45, "town": 260, "theme": "japan", "night": True, "seed": 3},
                   FIREWORK([MX, 104, MZ - 5], 44, "mix", launch=[MX, 28, MZ - 3], rise=44)],
  sfx=[snd("whoosh_air", at=0, gain=-6)], dress=False)

# 9 -- "Then a fuse lights the core.": inside the shell at the top of its climb: the fuse spark runs down to the gunpowder core
FX, FY, FZ = 0.0, 60.0, -20.0
at(51); ign = lf(56)
spark = lambda t: [FX, FY + 2.5 - 1.8 * min(1, max(0, (t - 4) / max(1, ign - 4))), FZ + 0.25]
S("fuse", at(51), NIGHT, [],
  DOF(path([((1.0, 60.7, -12.8), (0.0, 60.0, -20.0)), ((0.8, 60.6, -13.8), (0.0, 60.0, -20.0))], 40, ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=[props(SHELL_CUTAWAY(FX, FY, FZ, -20, 1.8) + [P("cyl", [FX, FY + 2.2, FZ + 0.25], [0.09, 0.9], "#c8a070"),
                P("ball", [FX, FY, FZ + 0.25], [0.18], "#ffe080", glow=3.5, detail=1, noShadow=True, show=[4, ign + 1],
                  anim={"f0": 4, "f1": ign, "ease": "linear", "from": {"pos": [0, 2.5, 0]}, "to": {"pos": [0, 0.7, 0]}}),
                P("ball", [FX, FY, FZ], [0.72], "#ffb040", glow=3.0, detail=2, noShadow=True, pop=ign)])]
       + [SPARKS(spark(t), t, 6, 6) for t in range(6, ign, 5)]
       + [FIREWORK([FX, FY, FZ + 0.3], ign + 2, "gold", n=50, speed=0.32, drag=0.1, life=10, size=0.12, light=60, trail=4, flash=1.2),
          {"type": "lamp", "pos": [1.5, 63.0, -15.0], "color": "#ffd8a0", "light": 8, "reach": 14}],
  sfx=[snd("hiss", at=4, gain=-6), snd("pop_c", at=ign, gain=-2)], dress=False)

# 9b -- "Boom.": the shell breaks over the whole village, slow motion so the burst fills the sky
S("boom", at(57), NIGHT, [CHAR("master", -3.0, 6.0, 180, "hollowShock", clips=[AT("gasp", 2)]), CHAR("elder", -0.6, 7.0, 176, "hollowShock", clips=[AT("gasp", 3)]),
                           CHAR("ama", 2.0, 6.4, 184, "laugh", clips=[AT("gasp", 2)]), CHAR("strong", 4.6, 7.6, 186, "hollowShock", clips=[AT("gasp", 4)]),
                           KIT(0.9, 8.2, 178, "bigHappy", clips=[AT("gasp", 3)], talk=None)],
  DOF(path([((1.6, 2.8, 19.5), (0.0, 24.0, -30)), ((1.4, 3.0, 18.5), (0.0, 26.0, -30))], WIDE, shake=HIT(1, 0.9), ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(9) + [FIREWORK([1, 44, -34], 1, "mix", n=240, speed=1.7, size=0.55, life=50, light=260, flash=0.25)],
  sfx=FIREWORK_SOUNDS(1, gain=0), speed=[[3, 0.6]], dress=False)

# 10-11 -- "The heat kicks the metal's electrons up. When they fall back, they shoot out light.": the atom over the plaza
AX, AY, AZ = 0.0, 14.0, -2.0
at(60); a10, fx10 = ATOM(AX, AY, AZ, lf(63), 999)
S("atom", at(60), NIGHT, [],
  DOF(path([((0.6, 13.6, 10.0), (0.0, 13.4, AZ)), ((0.4, 13.6, 8.6), (0.0, 13.4, AZ))], 46, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(10) + [props(a10), FLAME(AX, AY - 4.9, AZ, 1.6, 10)], sfx=[snd("whoosh_quick", at=lf(63)), snd("pop_c", at=lf(64))], dress=False)
at(65); cur = fr(65)
a11, fx11 = ATOM(AX, AY, AZ, fr(63) - cur, lf(67))
S("light", at(65), NIGHT, [],
  DOF(path([((0.4, 13.6, 8.6), (0.0, 13.4, AZ)), ((0.3, 13.6, 7.4), (0.0, 13.4, AZ))], 46, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(11) + [props(a11), FLAME(AX, AY - 4.9, AZ, 1.6, 10)] + fx11 + [FIREWORK([AX, AY + 1.7, AZ], lf(70), "red", n=60, speed=0.7, drag=0.09, life=22, size=0.2, light=60, trail=6)],
  sfx=[snd("pop_soft", at=lf(67)), snd("boom", at=lf(70), gain=-10), snd("crackle", at=lf(70) + 3, gain=-10)], dress=False)

# 12 -- "Every metal shoots its own color.": red, green, blue in a row over the pagoda; the whole cast watching, backs to us
S("colors", at(73), NIGHT, [CHAR(n, x, z, 180 + (x * 1.5), "neutralTalk") for n, x, z in [("master", -5.0, 4.0), ("elder", -2.6, 4.6), ("smith", 2.4, 4.4), ("ama", 4.8, 3.8), ("strong", 7.0, 4.8)]]
                                + [KIT(0, 5.2, 180, "bigHappy", talk=None)],
  DOF(path([((0.5, 3.4, 20.0), (0.0, 20.0, -40)), ((0.5, 3.6, 18.6), (0.0, 21.0, -40))], WIDE, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(12) + [FIREWORK([-16, 34, -50], lf(73) + 2, "red", n=130, speed=1.2, size=0.45, light=140), FIREWORK([0, 40, -56], lf(75), "green", n=130, speed=1.2, size=0.45, light=140),
               FIREWORK([16, 34, -50], lf(78), "blue", n=130, speed=1.2, size=0.45, light=140)],
  sfx=FIREWORK_SOUNDS(lf(73) + 2, gain=-6) + FIREWORK_SOUNDS(lf(75), gain=-6) + FIREWORK_SOUNDS(lf(78), gain=-5), dress=False)

# 13 -- "But blue is fragile.": close on Kit, lit blue, worried
S("fragile", at(79), NIGHT, [KIT(0, 3, 8, "worried", clips=[AT("gasp", 4)])],
  DOF(path([((1.4, 4.7, 12.0), (0.2, 4.6, 3.0)), ((1.2, 4.7, 10.8), (0.2, 4.6, 3.0))], 40, ease="easeOutSine"), 0.018, maxblur=0.018),
  vfx=WORLD(13) + [FIREWORK([-6, 22, -30], 0, "blue", n=120, speed=1.1, size=0.4, light=200), {"type": "lamp", "pos": [2, 8, 10], "color": "#4a6cff", "light": 5, "reach": 16}],
  sfx=[snd("crackle", at=4, gain=-9)], dress=False)

# 14 -- "Too hot, and the copper breaks apart. The blue turns white.": a blue burst overheats and washes out to white
at(83); wt = lf(90) - 3
S("white", at(83), NIGHT, [CHAR("elder", -2.4, 2.8, 12, "worried", [(88, "scream")], [AT("headGrab", lf(88))]), CHAR("strong", 1.4, 3.6, -6, "worried", [(93, "hollowShock")], [AT("dropArms", lf(93))]),
                           KIT(4.2, 2.2, -16, "worried", [(93, "disgust")], talk=None)],
  DOF(path([((1.0, 3.2, 15.0), (0.6, 9.0, -12)), ((0.9, 3.3, 13.8), (0.6, 9.5, -12))], WIDE, ease="easeOutSine"), 0.008, maxblur=0.008),
  vfx=WORLD(14) + [FIREWORK([0, 34, -42], 3, "blue", n=170, speed=1.3, size=0.5, life=80, light=200, white=wt - 3, flash=1.6)],
  sfx=FIREWORK_SOUNDS(3, gain=-5) + [snd("hiss", at=lf(88), gain=-8)], dress=False)

# 15 -- "That's why perfect blue fireworks are so rare.": the perfect deep blue, everyone cheering, the camera cranes up to the sky
S("rare", at(94), NIGHT, [CHAR(n, x, z, yw, "bigHappy", clips=[AT("cheerLoop", 4 + k)]) for k, (n, x, z, yw) in enumerate([("master", -4.6, 1.6, 16), ("elder", -2.2, 2.6, 8), ("smith", 2.4, 2.4, -8), ("ama", 4.8, 1.4, -16), ("strong", 6.8, 0.2, -22)])]
                          + [KIT(0, 4.0, 0, "smug", clips=[AT("nod", 8)], talk=None)],
  DOF(path([((1.2, 3.0, 14.5), (0.4, 5.0, 2.0)), ((1.0, 8.5, 16.0), (0.0, 22.0, -30))], WIDE, ease="easeInOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(15) + [FIREWORK([0, 40, -40], 8, "blue", n=200, speed=1.5, size=0.55, life=60, light=240), FIREWORK([-14, 32, -52], 22, "blue", n=120, speed=1.1, size=0.42, light=120),
               FIREWORK([14, 32, -52], 30, "blue", n=120, speed=1.1, size=0.42, light=120), FIREWORK([-8, 30, -34], 46, "blue", n=140, speed=1.2, size=0.45, light=140),
               FIREWORK([10, 38, -42], 58, "blue", n=160, speed=1.4, size=0.5, light=160), FIREWORK([-2, 26, -28], 70, "blue", n=140, speed=1.2, size=0.45, light=140),
               FIREWORK([-14, 40, -46], 80, "blue", n=120, speed=1.2, size=0.45, light=120)],
  sfx=FIREWORK_SOUNDS(8, gain=-3) + FIREWORK_SOUNDS(22, gain=-8) + FIREWORK_SOUNDS(30, gain=-8) + FIREWORK_SOUNDS(46, gain=-6) + FIREWORK_SOUNDS(58, gain=-6) + FIREWORK_SOUNDS(70, gain=-7) + [snd("crowd_cheer", at=10, gain=-10)], dress=False)

story = {"audio": "audio/fireworks.wav", "hook": {"text": "Every color is a metal", "highlight": "metal"}, "names": [], "sfx": [], "endHoldFrames": 24, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
