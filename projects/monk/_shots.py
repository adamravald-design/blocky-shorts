# ==== monk: "A monk flew 900 years before the airplane."  Wild True Stories lane (2026-12-22).
# Eilmer of Malmesbury (William of Malmesbury, c. 1125): wings on hands and feet, a leap from a tower, more than a furlong in the air, both legs
# broken, lame ever after, and his own verdict: he forgot the tail. World: a Romanesque abbey in green England (ABBEY, new).
D = PREMIUM("abbey", "day")
TX, TZ, TW, TH = ABBEY_T; FRONT = TZ + TW / 2              # the leap goes from (0, FRONT) toward +z
WING = {"span": 4.4}
AV = [(0, 4, 5), (0, 13, 4)]
def SHADE(z0, z1): return {"focus": [0, 0, (z0 + z1) / 2], "extent": 60}
VIL = lambda area, n, seed, facing=0, **kw: crowd(area, n, "market", facing, seed, **kw)
FLYER = lambda f0, a, f1, b, clip="glide", face="bigHappy", faces=(), who="eilmer", **kw: CHAR(who, a[0], a[2], None, face, faces, kw.pop("clips", [AT(clip, 0)]), path=[{"f": f0, "pos": [a[0], a[2]]}, {"f": f1, "pos": [b[0], b[2]]}], rise=[[f0, a[1]], [f1, b[1]]], wings=WING, contactShadow=0.0, **kw)
def CHASE(a, b, off0, off1, aim0=(0, 0, 0), aim1=(0, 0, 0), fov=NORMAL, shake=None):
    """camera flying with a mover from a to b (linear, like the mover's path), sliding from offset off0 to off1"""
    add = lambda p, q: [round(i + j, 3) for i, j in zip(p, q)]
    return {"fov": fov, "keys": [{"u": 0, "pos": add(a, off0), "target": add(a, aim0)}, {"u": 1, "pos": add(b, off1), "target": add(b, aim1), "ease": "linear"}], **({"shake": shake} if shake else {})}
WIND = lambda c, n=420: {"type": "embers", "count": n, "box": [30, 26, 34], "centre": list(c), "size": 0.07, "hot": "#ffffff", "cool": "#eef4ff", "gain": 0.9, "rise": 0.0, "wind": [0, -3.0]}

# 1. hook: faceplant in the abbey yard; a monk sails across behind him
KX, KZ = 0.0, 4.0
sf = SKYFALL(KX, KZ, 0, dust="#b99c70", **SKY_WORLD["abbey"]); f_ = fr(12)
# he waits underground, out of sight, until his cue (an actor stands at the start of his path from frame 0: v1 had him hanging frozen in the sky)
fa, fb = f_ - 36, fr(14) + 7; CROSSER = FLYER(fa, (-24.6, 13.9, -10.0), fb, (8.5, 10.4, -7))
CROSSER["path"].append({"f": fb + 12, "pos": [15.4, -6.2]}); CROSSER["rise"] = [[0, -60], [fa - 1, -60]] + CROSSER["rise"] + [[fb + 12, 9.6], [fb + 13, -60]]  # gone once he is out of frame, before the barrels
S("hook", at(0), D, [KIT(KX, KZ, 0, sf["face"], sf["faces"] + [(12, "hollowShock"), (17, "bigHappy")], clips=sf["clips"] + [AT("pointUp", f_ + 2)]),
                     CROSSER],
  sf["camera"], vfx=ABBEY(1, AV) + sf["vfx"], sfx=sf["sfx"] + [snd("whoosh_air", at=f_ - 6, gain=-10)], dress=False, **sf["over"])
CALLOUT(14, "900 YEARS", "number", sub="before the airplane", y=0.24)

# 2. his plan: wings on the bench, brothers who fear the worst
at(19)
bench = [P("box", [3.6, 1.9, 3.6], [3.4, 0.26, 2.2], "#8a5a34", tex={"kind": "wood", "tile": 3})] + [P("box", [3.6 + a, 0.9, 3.6 + b], [0.24, 1.8, 0.24], "#6a4428", tex="wood") for a in (-1.4, 1.4) for b in (-0.8, 0.8)] + \
        [P("box", [3.4, 2.06, 3.9], [1.5, 0.05, 1.1], "#f0e2bc", rotY=12), P("box", [4.6, 2.12, 3.2], [0.9, 0.16, 0.24], "#5a3a24", rotY=40)]
rack = [P("cyl", [x_, 2.9, 0.2], [0.13, 5.8], "#7a5030", tex="wood") for x_ in (2.0, 7.0)] + [P("cyl", [4.5, 5.6, 0.2], [0.12, 5.6], "#7a5030", tex="wood", rotZ=90)] + \
       [P("wing", [4.5 + sd * 0.12, 4.0, 0.5], [3.6], "#f4ead6", color2="#c8b08a", arm="#8a5a34", side=sd, seed=4 + sd, soft=True, noCollide=True) for sd in (-1, 1)]
S("plan", at(19), D, [CHAR("eilmer", 0, 4, 4, "smug", [(22, "neutralTalk"), (25, "bigHappy")], [AT("nod", lf(21)), AT("wave", lf(24))]), CHAR("monka", -3.6, 0.6, 28, "worried"), CHAR("monkb", -6.2, -1.6, 34, "deadpan")],
  DOF(path([((-1.0, 5.4, 17.5), (0.7, 3.9, 2)), ((-0.4, 4.9, 14.0), (0.7, 4.0, 2))], NORMAL, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=ABBEY(2, [(0, 4, 4), (-5, -1, 3), (4, 3, 4), (0, 13, 5)]) + [props(bench, rack)], crowds=[VIL([-14, -22, -7.6, -8], 4, 3, 30)], sfx=[snd("pop", at=lf(22), gain=-12)], dress=False)
CALLOUT(22, "EILMER", "label", sub="monk of Malmesbury", color="#8a5a34", y=0.2)

# 3. wings tied to hands and feet
at(28)
S("strapped", at(28), D, [CHAR("eilmer", 0, 4, 0, "bigHappy", [(33, "smug")], [AT("wingsOut", 0)], wings=WING), CHAR("monka", -5.9, 5.6, 72, "nervous", clips=[AT("castForward", 0)]), CHAR("monkb", 5.9, 5.6, -72, "worried", clips=[AT("castForward", 6)])],
  DOF(path([((3.2, 2.6, 24.0), (0, 4.2, 4)), ((-1.6, 4.4, 20.5), (0, 4.4, 4))], NORMAL, ease="easeInOutSine"), 0.006, maxblur=0.006),
  vfx=ABBEY(3, [(0, 5, 7.5), (0, 16, 5), (0, 26, 5)]), sfx=[snd("click", at=lf(30), gain=-8), snd("click", at=lf(33), gain=-8), snd("click", at=lf(35), gain=-8)], dress=False)

# 4. up the tower
at(36); L4 = fr(41) - fr(36); LZ = FRONT + 1.5
ladder = [P("cyl", [s * 0.85, 20, LZ], [0.13, 40], "#8a5c3a", tex="wood", name="LADDER", soft=True) for s in (-1, 1)] + [P("cyl", [0, 0.7 + k * 0.9, LZ], [0.09, 1.8], "#a87448", rotZ=90, name="LADDER", soft=True) for k in range(44)]
S("climb", at(36), D, [CHAR("eilmer", 0, LZ + 1.5, 180, "grittedAngry", clips=[AT("climb", 0)], rise=[[0, 9], [L4, 16]], wings=WING, contactShadow=0.0)],
  path([((7.5, 5.0, -10.0), (0, 14.5, FRONT)), ((9.0, 9.0, -9.0), (0, 23.0, FRONT))], WIDE, ease="easeInOutSine"),
  vfx=ABBEY(4, AV) + [props(ladder)], sfx=[snd("whoosh_short", at=1, gain=-14), snd("click", at=10, gain=-12), snd("click", at=20, gain=-12)], dress=False)
CALLOUT(38, "THE TOWER", "label", sub="Malmesbury Abbey", color="#c8a458", y=0.2)

# 5. and jumped: over his shoulder, England far below
at(41); L5 = fr(43) - fr(41); j0 = 3
S("jump", at(41), D, [CHAR("eilmer", 0, FRONT - 1.6, 0, "bigHappy", clips=[AT("leapOff", j0)], wings=WING, contactShadow=0.0, path=[{"f": 0, "pos": [0, FRONT - 1.6]}, {"f": j0 + 6, "pos": [0, FRONT - 1.4]}, {"f": L5, "pos": [0, FRONT + 11]}],
                          rise=[[0, TH], [j0 + 7, TH], [j0 + 12, TH + 1.8], [L5, TH - 0.5]])],
  path([((3.4, TH + 8.5, FRONT - 13.5), (0, TH + 1.0, FRONT + 6)), ((2.4, TH + 9.5, FRONT - 11.0), (0, TH - 6.0, FRONT + 15))], WIDE, ease="easeInSine"),
  vfx=ABBEY(5, AV, country=True), crowds=[VIL([-4.4, -8, 4.4, 14], 9, 5, 180, mood="stunned")], sfx=[snd("whoosh_quick", at=j0 + 7, gain=-4)], dress=False)

# 6. it worked!
at(43); a6, b6 = (0, 39, -14), (0, 36, -2)
S("worked", at(43), D, [FLYER(0, a6, fr(45) - fr(43), b6, face="scream", faces=[(44, "bigHappy")])],
  CHASE(a6, b6, (-3.0, -0.5, 13.5), (2.4, 1.4, 11.5), (0, 0.6, 2), (0, 0.6, 2), NORMAL),
  vfx=ABBEY(6, AV, country=True), sfx=[snd("whoosh_air", at=0, gain=-8), snd("crowd_cheer", at=4, gain=-16)], dress=False)
CALLOUT(44, "IT WORKED!", "stamp", y=0.2, rot=-5)

# 7. the chronicle says 200 meters: gliding over the village
at(45); L7 = fr(52) - fr(45); a7, b7 = (2, 27, 2), (0, 19, 46)
S("glide", at(45), D, [FLYER(0, a7, L7, b7, faces=[(49, "laugh")])],
  CHASE(a7, b7, (-9.5, 8.5, -11.5), (-12.5, 5.0, 3.0), (1.0, -1.2, 5), (0.5, -0.8, 3), WIDE),
  vfx=ABBEY(7, AV, country=True), crowds=[VIL([-4.6, -14, 4.6, 40], 22, 6, 180, mood="stunned")], sfx=[snd("whoosh_air", at=0, gain=-9)], dress=False)
CALLOUT(50, "200 METERS", "number", sub="over a furlong", y=0.22)

# 8. two football fields, from above, laid end to end on the meadow
at(52); L8 = fr(56) - fr(52)
def PITCH(cz, L=54.0, Wd=35.0, pop=0):
    y = 0.42; ln = lambda x_, z_, w_, d_: P("box", [x_, y + 0.05, cz + z_], [w_, 0.05, d_], "#ffffff", glow=0.35, noShadow=True, noCollide=True, pop=pop)
    it = [P("box", [0, y - 0.03, cz - L / 2 + (k + 0.5) * L / 8], [Wd, 0.05, L / 8], "#4f9a3e" if k % 2 else "#62b04a", noCollide=True, pop=pop) for k in range(8)]
    it += [ln(sx * Wd / 2, 0, 0.7, L) for sx in (-1, 1)] + [ln(0, z_, Wd, 0.7) for z_ in (-L / 2, 0, L / 2)] + [P("cyl", [0, y + 0.02, cz], [5.4, 0.05, 5.4], "#ffffff", glow=0.35, noCollide=True, noShadow=True, pop=pop), P("cyl", [0, y + 0.05, cz], [4.75, 0.05, 4.75], "#58a444", noCollide=True, noShadow=True, pop=pop)]
    for sg in (-1, 1): it += [ln(0, sg * (L / 2 - 8.5), 19, 0.6)] + [ln(sx * 9.5, sg * (L / 2 - 4.25), 0.6, 8.5) for sx in (-1, 1)] + [P("box", [sx * 3.0, 1.6, cz + sg * L / 2], [0.4, 2.4, 0.4], "#ffffff", noCollide=True, pop=pop) for sx in (-1, 1)] + [P("box", [0, 2.8, cz + sg * L / 2], [6.4, 0.4, 0.4], "#ffffff", noCollide=True, pop=pop)]
    return it
a8, b8 = (0, 24, 88), (0, 20, 148)
S("pitches", at(52), D, [FLYER(0, a8, L8, b8, faces=[(54, "laugh")])],
  path([((-5, 74, 84), (0, 0, 128)), ((4, 84, 96), (0, 0, 137))], WIDE, ease="easeInOutSine"),
  vfx=ABBEY(8, AV, country={"clear": [[-21, 76, 21, 193]]}, near=False) + [props(PITCH(107, pop=lf(53)), PITCH(162, pop=lf(53) + 6))], sfx=[snd("pop", at=lf(53), gain=-6), snd("pop_b", at=lf(53) + 6, gain=-6)], dress=False)
CALLOUT(53, "2 FOOTBALL FIELDS", "label", color="#4f9a3e", y=0.2)

# 9. then the wind hit
at(56); L9 = fr(63) - fr(56); a9, b9 = (0, 21, 20), (4.5, 8, 40); w9 = lf(58)
S("wind", at(56), D, [FLYER(0, a9, L9, b9, face="bigHappy", faces=[(58, "hollowShock"), (60, "scream")], clips=[AT("glide", 0), AT("flapPanic", w9)])],
  CHASE(a9, b9, (-5.0, 3.0, 14.5), (3.0, 4.0, 12.5), (0, 0.6, 1), (0, 0.4, 1), WIDE, shake=[{"f0": w9, "f1": L9, "ampDeg": [1.1, 0.9], "mode": "random"}]),
  vfx=ABBEY(9, AV, country=True) + [WIND((2, 15, 32), 160), {"type": "leaves", "count": 90, "box": [26, 24, 34], "centre": [2, 14, 32], "colors": ["#8bb258", "#c9b464", "#5c8a3a"], "size": 0.45}],
  crowds=[CROWD_AT(VIL([-4.2, -20, 4.2, 20], 9, 8, 0, mood="stunned"), [])], sfx=[snd("whoosh_air", at=w9 - 2, gain=0), snd("whoosh_quick", at=w9 + 8, gain=-6), snd("riser", at=max(0, L9 - 24), gain=-10)], dress=False)

# 10. crunch
at(63); CX, CZ = 1.0, 6.0; L10 = fr(64) - fr(63)
DUST = [{"type": "steam", "pos": [CX, 0.6, CZ + 1.5], "count": 9, "spread": 8, "rise": 1.6, "size": 2.6, "period": 40, "color": "#e4d2ae", "opacity": 0.4, "on": [8, 10 ** 6]}, SCATTER([CX - 5, CZ - 3, CX + 5, CZ + 6], 40, ("stick", "leaf"), (0.4, 0.9), seed=3)]
S("crunch", at(63), D, [CHAR("eilmer", CX, CZ - 5, 0, "scream", [(63, "scream")], [AT("crashLegs", 0)], wings=WING, path=[{"f": 0, "pos": [CX, CZ - 8]}, {"f": 8, "pos": [CX, CZ]}, {"f": 14, "pos": [CX, CZ + 1.6]}], rise=[[0, 9], [8, 0]]),
                        CHAR("monka", -4.6, -3.0, 40, "scream", clips=[AT("headGrab", 0)]), CHAR("monkb", 5.4, -4.4, -35, "scream", clips=[AT("headGrab", 3)])],
  path([((4.4, 2.4, 19.5), (0.6, 4.2, 4)), ((3.8, 2.6, 18.5), (0.8, 2.6, 6))], NORMAL, shake=IMPACT(8), ease="easeOutQuad"),
  vfx=ABBEY(10, [(1, 6, 7), (3, 15, 4)]) + DUST, sfx=[snd("thud", at=8, gain=2), snd("boom", at=8, gain=-8), snd("crackle", at=9, gain=-4)], dress=False)
CALLOUT(63, "CRUNCH!", "stamp", y=0.13, rot=-6)

# 11. both legs: splints
at(64)
def LEGWRAP(x, z, yaw):
    q = _rot(x, z, yaw); it = []
    for sx in (-0.5, 0.5):
        for d in (0.5, 0.95, 1.4, 1.85): px, pz = q(sx, d + 0.1); it.append(P("box", [px, 0.56, pz], [1.16, 1.24, 0.26], "#f4efe2", rotY=yaw, tex={"kind": "fabric", "tile": 0.6}, noCollide=True, held=True))
        for o in (-0.36, 0.36): px, pz = q(sx + o, 1.35); it.append(P("box", [px, 1.24, pz], [0.18, 0.14, 2.3], "#d8a060", rotY=yaw, tex="wood", noCollide=True, held=True))
    return it
S("broken", at(64), D, [CHAR("eilmer", -1.7, 4, 72, "grittedAngry", [(66, "scream"), (67, "grittedAngry")], [AT("sitHurt", 0)]), CHAR("abbot", -4.2, 0.6, 30, "disgust", [(66, "deadpan")], [AT("headGrab", lf(66))]), CHAR("monka", 3.4, 1.2, -38, "worried"), CHAR("monkc", -0.4, -1.6, 4, "nervous")],
  DOF(path([((2.6, 7.4, 17.0), (-0.2, 2.6, 3.8)), ((1.6, 6.6, 13.6), (-0.1, 2.3, 4.0))], NORMAL, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=ABBEY(11, [(0, 3, 6), (2, 13, 5)]) + [props(LEGWRAP(-1.7, 4, 72))], sfx=[snd("pop", at=lf(65), gain=-10)], dress=False)
CALLOUT(65, "BOTH LEGS", "cross", y=0.2)

# 12. never walked right again
at(67); L12 = fr(72) - fr(67)
S("lame", at(67), D, [CHAR("eilmer", -3.6, 0.6, 34, "worried", [(70, "deadpan")], [AT("hobble", 0)], path=[{"f": 0, "pos": [-2.6, 0.6]}, {"f": L12, "pos": [0.6, 5.4]}], prop="crutches"), CHAR("monkb", -5.6, -3.4, 60, "worried"), CHAR("monkc", 5.6, -3.2, -40, "neutralTalk")],
  DOF(path([((1.6, 3.8, 15.6), (-1.6, 3.4, 1.4)), ((2.6, 3.6, 18.0), (0.6, 3.3, 5.2))], NORMAL, ease="easeInOutSine"), 0.005, maxblur=0.005),
  vfx=ABBEY(12, [(0, 3, 7), (2, 13, 5)]), crowds=[VIL([-16, -23, -8, -15.5], 4, 9, 40)], sfx=[snd("click", at=6, gain=-10), snd("click", at=24, gain=-10)], dress=False)

# 13-14. he knew: the board with his flying man, no tail
BZ = -1.0
def BOARD(tail_at=None):
    ink = "#3a2a1e"; it = [P("box", [3.0, 4.9, BZ], [6.4, 6.6, 0.3], "#7a4e2c", tex={"kind": "wood", "tile": 3}, name="BOARD"), P("box", [3.0, 4.9, BZ + 0.18], [5.8, 6.0, 0.08], "#f2e4be", tex={"kind": "grit", "tile": 3, "strength": 0.4}, name="BOARD")]
    it += [P("box", [3.0 + sx * 2.6, 0.9, BZ - 0.3], [0.3, 2.0, 0.3], "#6a4428", tex="wood", name="BOARD") for sx in (-1, 1)]
    Z = BZ + 0.26; B = lambda x_, y_, w_, h_, r=0, c=ink, **k: P("box", [3.0 + x_, 4.9 + y_, Z], [w_, h_, 0.07], c, rotZ=r, noShadow=True, name="BOARD", **k)
    it += [P("cyl", [3.0, 6.75, Z], [0.42, 0.07, 0.42], ink, rotX=90, noShadow=True, name="BOARD"), B(0, 0.75, 0.5, 1.7), B(-0.24, -0.75, 0.2, 1.4, -6), B(0.24, -0.75, 0.2, 1.4, 6)]
    for sg in (-1, 1): it += [B(sg * 1.25, 1.35, 2.2, 0.16, sg * 14)] + [B(sg * (0.55 + 0.42 * k), 0.98 + 0.1 * k - 0.05 * k * k * 0.3, 0.1, 1.0 - 0.08 * k, sg * (6 + 5 * k)) for k in range(5)]
    if tail_at is not None:
        red = "#d8261c"; k = dict(pop=tail_at, glow=0.35)
        it += [B(0.62 * math.sin(math.radians(a_)), -1.4 - 0.62 * math.cos(math.radians(a_)), 0.17, 1.25, a_, red, **k) for a_ in (-52, -26, 0, 26, 52)]
        it += [P("cyl", [3.0 + 1.75 * math.sin(math.radians(a_)), 3.78 - 1.75 * math.cos(math.radians(a_)) + 0.35, Z], [0.1, 0.07, 0.1], red, rotX=90, noShadow=True, name="BOARD", **k) for a_ in range(-150, 151, 15)]
    return it
at(72)
S("knew", at(72), D, [CHAR("eilmer", -1.6, 3.2, 14, "deadpan", [(75, "smug")], [AT("pointUp", lf(74))]), CHAR("monka", -5.2, -0.6, 40, "neutralTalk")],
  DOF(path([((-0.2, 4.7, 13.4), (-1.1, 4.3, 2.8)), ((-0.4, 4.6, 11.4), (-1.2, 4.4, 2.8))], 42, ease="easeOutSine"), 0.012, maxblur=0.01),
  vfx=ABBEY(13, [(0, 2, 7), (0, 12, 4)]) + [props(BOARD())], sfx=[snd("pop", at=lf(74), gain=-12)], dress=False)
at(79); tl = lf(82) - 2
S("tail", at(79), D, [CHAR("eilmer", -1.6, 1.4, 22, "deadpan", [(82, "eyesClosedTalk")], [AT("headGrab", tl + 2)])],
  DOF(path([((0.0, 5.0, 17.5), (0.9, 4.2, 0)), ((0.9, 4.7, 14.0), (1.5, 3.6, 0))], NORMAL, ease="easeInOutSine"), 0.006, maxblur=0.006),
  vfx=ABBEY(14, [(0, 2, 7), (0, 12, 4)]) + [props(BOARD(tl))], sfx=[snd("shing", at=tl, gain=-8)], dress=False)
CALLOUT(82, "NO TAIL", "cross", y=0.16)

# 15. almost every plane has one: Klerk rides the tail of a jet
at(83); L15 = fr(94) - fr(83); PX, PY, PZ = 0, 190, 0
cl = [{"type": "cloud", "pos": [x_, y_, z_], "size": s_, "height": s_ * 0.3, "dark": 0.0, "rain": 0, "glow": 0.1} for x_, y_, z_, s_ in ((-60, 172, -70, 30), (52, 166, -110, 36), (-34, 160, 30, 20), (0, 150, -170, 56), (-110, 182, -160, 44), (90, 190, -190, 34), (-70, 168, 10, 24))]
g15 = lf(90)
S("jet", at(83), D, [KIT(PX, PZ - 19.0, 40, "bigHappy", [(87, "smug"), (90, "bigHappy")], [AT("wave", lf(90))], y=PY + 9.75, contactShadow=0.0, talk=None)],
  FLY([((15, PY + 7, 43), (0, PY + 1, 8), 0), ((24, PY + 9, 4), (0, PY + 3, -8), 0.5), ((12.5, PY + 14.5, 1.0), (0, PY + 8.6, -18.5), 1)], NORMAL),
  vfx=ABBEY(15, AV, country=True, near=False) + cl + [props([dict(i, noShadow=True) for i in AIRLINER(PX, PY, PZ)]), WIND((6, PY + 5, 5), 260)], sfx=[snd("whoosh_air", at=0, gain=-6), snd("pop", at=g15, gain=-8)], dress=False)
CALLOUT(90, "THE TAIL", "check", y=0.1)

# 16. so I built one too. Watch this. (he leaps: the last frame falls into the first one)
at(94); jump = lf(99) + 2; END = 26; L16 = fr(100) + 12 + END - fr(94); KW = {"span": 4.4, "color": "#f6f2ff", "color2": "#b79aff", "arm": "#2a2a32", "tail": "#8a4dff", "feet": False}
S("mine", at(94), D, [KIT(0, FRONT - 1.7, 0, "smug", [(98, "bigHappy"), (99, "smug"), (100, "scream")], [AT("wingsOut", 0), AT("leapOff", jump - 5)], wings=KW, contactShadow=0.0, path=[{"f": 0, "pos": [0, FRONT - 1.7]}, {"f": jump + 2, "pos": [0, FRONT - 1.5]}, {"f": jump + 26, "pos": [0, FRONT + 11.5]}, {"f": L16, "pos": [0, FRONT + 18]}],
                        rise=[[0, TH], [jump + 2, TH], [jump + 7, TH + 1.6], [jump + 14, TH - 1], [jump + 26, TH - 18], [L16, TH - 34]])],
  {"fov": NORMAL, "fly": True, "keys": [{"f": 0, "pos": [9.0, TH + 5.0, FRONT + 11.5], "target": [0, TH + 2.9, FRONT - 1.6]}, {"f": round(jump * 0.6), "pos": [13.6, TH + 5.6, FRONT - 0.5], "target": [0, TH + 2.8, FRONT - 2.0]}, {"f": jump, "pos": [8.6, TH + 6.4, FRONT - 9.0], "target": [0, TH + 3.0, FRONT - 0.6]},
                           {"f": jump + 14, "pos": [4.0, TH + 9.0, FRONT - 6.5], "target": [0, TH - 2, FRONT + 8], "ease": "easeInOutSine"}, {"f": jump + 26, "pos": [2.0, TH + 9.5, FRONT - 1.0], "target": [0, TH - 24, FRONT + 13]}, {"f": L16, "pos": [0.6, TH + 5.0, FRONT + 6.0], "target": [0, TH - 36, FRONT + 18.5]}]},
  vfx=ABBEY(16, AV, country=True), sfx=[snd("whoosh_quick", at=jump + 3, gain=-2), snd("whoosh_air", at=jump + 6, gain=-6)], dress=False)
CALLOUT(97, "KLERK 1", "label", sub="now with a tail", color="#8a4dff", y=0.18)

story = {"audio": "audio/monk.wav", "hook": {"text": "THE MONK WHO FLEW", "highlight": "FLEW"}, "names": ["Eilmer"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
