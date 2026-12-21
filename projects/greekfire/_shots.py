# ==== greekfire: "The Byzantines had a fire that burned on water."  Ancient Genius lane (2026-12-21).
# Constantinople's sea front at night, the 670s (BYZ_HARBOUR, new world): Klerk faceplants onto the deck of a dromon whose bow carries
# the siphon - a bronze tank over a brazier, a pump, a bronze tube ending in a lion's head. Pump - whoosh - liquid fire sprays over the
# sea onto an Arab galley; its sailors throw water on it and it flares; it burns on the waves; the Arab fleet burns. The emperor writes
# the recipe down as a state secret ("never share it"); the recipe is lost; chemists guess crude oil and pine resin; nobody has made it since.
D = "byzsun"                                 # v3 (2026-12-21): sunset + premium finish, see REVISIONS.md
FX, FZ = 0.0, -4.0                          # the flagship (bow at z -23, siphon tank at z -17, pump lever at x 1.75..3.7, z -17)
KX, KZ = 0.0, -6.0                          # where Klerk lands (head toward +z, the stern)
MOUTH = SIPHON_MOUTH(FX, FZ, 0)             # (0, 1.68, -24.8)
E1 = BYZ_E[0]                               # the galley the jet hits: (4, -62), bow toward the flagship
e1 = _rot(E1[0], E1[1], E1[2])              # local (lx, lz) on E1 -> world
def E1W(lx, lz): x_, z_ = e1(lx, lz); return round(x_, 2), round(z_, 2)
E1_FACE = (E1[2] + 180) % 360               # a person on E1 facing its bow
TGT = list(E1W(0, -11)); JET_DIR = [TGT[0] - MOUTH[0], 0.4 - MOUTH[1], TGT[1] - MOUTH[2]]
JET_LEN = round(math.sqrt(sum(c * c for c in JET_DIR)) + 1.5, 1)
AV = [(KX, KZ + 2, 4)]
FIRE_SFX = lambda g=-14: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
JET = lambda start=0, length=JET_LEN: {"type": "jet", "from": MOUTH, "dir": JET_DIR, "length": length, "start": start}
FILL = lambda pos, light=7, reach=12, color="#ffd8a8": {"type": "lamp", "pos": list(pos), "color": color, "light": light, "reach": reach}
def CLEAR(vfx, zones):
    out = []
    for v in vfx:
        if v.get("type") == "props":
            v = dict(v, items=[i for i in v["items"] if not any((i["pos"][0] - x) ** 2 + (i["pos"][2] - z) ** 2 < r * r for x, z, r in zones)])
        out.append(v)
    return out
def ALONG(n, f0, f1, z0=-30.0, z1=None, wob=2.4, seed=5):
    """points on the water under the jet's path from z0 out to the target, with the frame each one catches (the spray reaching it)"""
    import random; r = random.Random(seed); z1 = TGT[1] + 4 if z1 is None else z1; out = []
    for k in range(n):
        u = k / max(1, n - 1); zz = z0 + (z1 - z0) * u; xx = MOUTH[0] + (TGT[0] - MOUTH[0]) * ((zz - MOUTH[2]) / (TGT[1] - MOUTH[2]))
        out.append((round(xx + r.uniform(-wob, wob), 2), round(zz + r.uniform(-1.5, 1.5), 2), round(f0 + (f1 - f0) * u)))
    return out
WORLD = lambda seed, burning=0, avoid=AV, **kw: BYZ_HARBOUR(seed, avoid=avoid, burning=burning, time="sunset", **kw)
FIRE_FIELD = lambda: [(x_, z_) for x_, z_, _ in ALONG(9, 0, 0, -32, TGT[1] + 2, 3.0, 9)]
SEA_FIRE = lambda seed=13: SEA_FLAMES(FIRE_FIELD(), (1.6, 2.8), 1, seed) + [props(sum((FIRE_PATCH(x_, z_, 1.8) for x_, z_ in FIRE_FIELD()), []))]

# 1. hook: the faceplant onto the warship's deck (the battle burning far off)
sf = SKYFALL(KX, KZ, 0, dust="#a8845a", **SKY_WORLD["byzsun"])
S("hook", at(0), D, [KIT(KX, KZ, 0, sf["face"], sf["faces"] + [(15, "hollowShock"), (19, "bigHappy")], clips=sf["clips"]),
                     CHAR("crew1", 2.1, -14.3, 180, "neutralTalk"), CHAR("crew2", -2.7, -15.2, 170, "neutralTalk")],
  sf["camera"], vfx=WORLD(1) + SKY_SEA(sf["vfx"]) + [FILL([1.5, 4.5, 0.5], 6, 12)], sfx=sf["sfx"] + [FIRE_SFX(-20)], dress=False, **sf["over"])

# 2. 672 AD: the fleet before the sea walls
at(20)
S("fleet", at(20), D, [KIT(-1.8, -9.6, 160, "neutralTalk", talk=None), CHAR("crew1", 2.1, -14.3, 180), CHAR("crew2", -2.7, -15.2, 170)],
  DOF(path([((-34, 13, -52), (0, 5, -2)), ((-30, 16, -46), (2, 4, 4))], WIDE, ease="easeInOutSine"), 0.002, maxblur=0.002),
  vfx=WORLD(2), sfx=[snd("whoosh_air", at=0, gain=-12), FIRE_SFX(-22)], dress=False)
CALLOUT(23, "672 AD", "number", sub="Constantinople", y=0.25)

# 3. the bronze tube with the lion's head
at(26); lion = [MOUTH[0], 1.95, MOUTH[2] + 0.6]
S("tubes", at(26), D, [CHAR("crew2", -2.7, -15.2, 170, "smug")],
  DOF(path([((4.6, 2.9, -29.8), lion), ((3.9, 3.3, -21.5), (0, 1.9, -18.0))], 44, ease="easeInOutSine"), 0.02, maxblur=0.02),
  vfx=WORLD(3) + [FILL([3.0, 3.6, -26.5], 8, 10), FILL([2.6, 3.4, -18.5], 5, 8)], sfx=[snd("shing", at=lf(27), gain=-12), FIRE_SFX(-22)], dress=False)
CALLOUT(27, "SIPHON", "label", sub="a bronze fire tube", color="#e8b830", y=0.25)

# 4. pump ... WHOOSH
at(31); ws = lf(32); flips = [2, 8, 14, 20, ws - 3, ws + 3, ws + 9, ws + 15]
S("pump", at(31), D, [CHAR("crew1", 2.1, -14.3, 180, "grittedAngry", clips=[AT("yankLoop", 0)]), CHAR("crew2", -2.7, -15.2, 170, "grittedAngry")],
  DOF(path([((4.6, 6.6, -12.0), (0.0, 1.6, -32)), ((4.2, 6.2, -13.4), (0.4, 1.4, -36))], WIDE, shake=IMPACT(ws), ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(4, flagship=False) + [props(DROMON(FX, FZ, 0, pump=flips, seed=1)), JET(ws), FILL([-1.5, 4.5, -14], 6, 12)],
  sfx=[snd("click", at=2, gain=-8), snd("click", at=8, gain=-8), snd("click", at=14, gain=-8), snd("whoosh_quick", at=ws - 1, gain=-2),
       snd("fire", at=ws, gain=-6), FIRE_SFX(-20)], dress=False)
CALLOUT(32, "WHOOSH!", "stamp", y=0.24, rot=-6)

# 5. liquid fire across the sea: the spray reaches the galley, the water catches behind it
at(33); L5 = fr(39) - fr(33); pts = ALONG(9, 2, L5 - 18, -34)
S("spray", at(33), D, [KIT(-3.5, -11.9, 170, "hollowShock", talk=None), CHAR("crew2", -2.7, -15.2, 170, "grittedAngry")],
  DOF(path([((8.0, 6.0, -14.0), (3.0, 0.8, -46)), ((7.0, 5.4, -17.0), (3.0, 0.8, -50))], WIDE, ease="easeOutSine"), 0.002, maxblur=0.002),
  vfx=WORLD(5) + [JET(-20)] + [props(sum((FIRE_PATCH(x_, z_, 1.8, pop=f_) for x_, z_, f_ in pts), []))] +
      [dict(v, on=[f_ + 2, 10 ** 6]) for (x_, z_, f_), v in zip(pts, SEA_FLAMES([(x_, z_) for x_, z_, _ in pts], (1.6, 3.0), 3, 7))] +
      SEA_FLAMES([E1W(dx, -12 + dz) for dx, dz in ((-1, 0), (1.5, 2), (-0.5, 4))], (2.2, 3.4), 1, 8, on=[L5 - 16, 10 ** 6], y=0.2),
  sfx=[snd("fire", at=0, gain=-6), snd("hiss", at=10, gain=-10), snd("crackle", at=L5 - 16, gain=-8), FIRE_SFX(-14)], dress=False)

# 6. the galley's crew throw water on it ... and it flares up
at(39); th = lf(41) - 2; sp = lf(42)
foes = [((-1.8, -5.2), "foe1"), ((-0.4, -2.4), "foe2"), ((3.0, -0.4), "foe3")]
bucket = [P("cyl", [0, 0, 0], [0.42, 0.7, 0.34], "#8a6a48", tex="wood"), P("cyl", [0, 0.33, 0], [0.44, 0.06, 0.44], "#3a3a40", metal=0.4)]
acts = []; held = []
for k, ((lx, lz), who) in enumerate(foes):
    wx, wz = E1W(lx, lz)
    acts.append(CHAR(who, wx, wz, E1_FACE, "worried", [(42, "hollowShock"), (44, "scream")], [AT("castForward", th + k * 2)]))
    held += [dict(i, show=[0, th + k * 2 + 4]) for i in HELD(wx, wz, E1_FACE, bucket, fwd=1.2, up=2.6)]
fire_at = [E1W(dx, -11 + dz) for dx, dz in ((-1.2, 0), (1.0, -1), (0, 1.5))]
splash = sum((SPRAY(fx_, 1.2, fz_, sp) for fx_, fz_ in fire_at), [])
c6a, c6b, c6t = E1W(-15.0, -5.0), E1W(-14.0, -6.0), E1W(0.5, -6.5)
S("buckets", at(39), D, acts,
  DOF(path([((c6a[0], 7.0, c6a[1]), (c6t[0], 1.8, c6t[1])), ((c6b[0], 6.6, c6b[1]), (c6t[0], 1.8, c6t[1]))], WIDE, shake=HIT(sp, 0.5), ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(6, burning=0) + [props(held + splash)] +
      SEA_FLAMES(fire_at, (1.8, 2.6), 2, 11, on=[0, sp + 3], y=0.15) + SEA_FLAMES(fire_at, (3.4, 4.8), 2, 12, on=[sp + 3, 10 ** 6], y=0.15) +
      [STEAM([fire_at[0][0], 1.5, fire_at[0][1]], 10, 1.6, "#e8eef2", 0.45, 2.0, 7)] + SEA_FIRE(),
  sfx=[snd("whoosh_short", at=th, gain=-10), snd("splash", at=sp, gain=-4), snd("hiss", at=sp + 1, gain=-6), snd("fire", at=sp + 3, gain=-4),
       snd("crowd_panic", at=sp + 6, gain=-16), FIRE_SFX(-12)], dress=False)

# 7. Big mistake (Klerk deadpan, the sea burning behind him)
at(45)
S("mistake", at(45), D, [KIT(-3.4, -14.6, 15, "deadpan", [(46, "smug")], clips=[AT("shrugOut", 4)])],
  closeup(-3.4, -14.6, 15, side=1.4, dist=9.0, push=0.08, aperture=0.03, fov=40),
  vfx=WORLD(7, burning=1) + SEA_FIRE() + [FILL([-1.6, 5.0, -8.5], 6, 10)],
  sfx=[snd("thud", at=lf(46), gain=-10), FIRE_SFX(-12)], dress=False)
CALLOUT(46, "BIG MISTAKE", "stamp", y=0.24, rot=-5)

# 8. it kept burning, right on the waves: low over the water
at(47); wv = ALONG(12, 0, 0, -38, -68, 5.0, 21)
S("waves", at(47), D, [],
  DOF(path([((9.0, 1.1, -30.0), (2.0, 0.0, -56)), ((7.0, 0.9, -40.0), (3.0, 0.4, -60))], WIDE, ease="linear"), 0.004, maxblur=0.004),
  vfx=WORLD(8, burning=1) + SEA_FLAMES([(x_, z_) for x_, z_, _ in wv], (1.4, 3.0), 3, 21) + [props(sum((FIRE_PATCH(x_, z_, 2.0) for x_, z_, _ in wv), []))] +
      [{"type": "embers", "count": 160, "box": [24, 8, 30], "centre": [4, 2, -48], "size": 0.09, "hot": "#ffd070", "cool": "#ff6a2a", "gain": 1.4, "rise": 0.5, "wind": [0.4, 0.2]}],
  sfx=[snd("fire", at=0, gain=-4), snd("crackle", at=20, gain=-8), FIRE_SFX(-10)], dress=False)

# 9. the Arab fleet smashed
at(54)
S("smash", at(54), D, [KIT(-1.6, -9.4, 180, "bigHappy", clips=[AT("cheerLoop", lf(56))], talk=None), CHAR("crew1", 2.1, -14.3, 180, "bigHappy", clips=[AT("armsUp", lf(56) + 4)]),
                       CHAR("crew2", -3.2, -16.4, 170, "bigHappy", clips=[AT("cheerLoop", lf(58))])],
  DOF(path([((18, 9, 2), (2, 2, -40)), ((30, 34, 16), (0, 0, -90))], WIDE, ease="easeInOutSine"), 0.002, maxblur=0.002),
  vfx=WORLD(9, burning=2) + SEA_FIRE(),
  sfx=[snd("boom", at=lf(56), gain=-6), snd("crowd_cheer", at=lf(58), gain=-14), FIRE_SFX(-12)], dress=False)
CALLOUT(59, "CITY SAVED", "check", sub="the siege broke by 678 AD", y=0.25)

# 10. the recipe: a state secret - the emperor writes "never share it"
at(62); ED = (EX, EZ + 2.7)
TERR_L = lambda: [FILL([EX - 6.5, 4.3, EZ - 1.5], 7, 14, "#ffc070"), FILL([EX + 6.5, 4.3, EZ - 1.5], 7, 14, "#ffc070"), FILL([EX - 1.7, 3.0, EZ + 0.2], 4, 6, "#ffd070")]
S("secret", at(62), D, [CHAR("emperor", ED[0], ED[1], 180, "neutralTalk", [(70, "angryTalk")], [AT("inspect", 0), AT("point", lf(70) - 3)]),
                        KIT(EX - 5.0, EZ + 0.9, 140, "smug", [(66, "hollowShock"), (70, "nervous")], clips=[AT("thinkChin", 6)], talk=None)],
  DOF(path([((EX - 1.4, 5.6, EZ - 8.6), (EX - 2.4, 3.2, EZ + 0.8)), ((EX - 1.6, 5.2, EZ - 7.4), (EX - 2.4, 3.2, EZ + 0.8))], WIDE, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(10, burning=1) + [props(DESK())] + TERR_L(),
  sfx=[snd("pop_soft", at=4, gain=-10), snd("thud", at=lf(70), gain=-8)], dress=False)
CALLOUT(66, "TOP SECRET", "stamp", y=0.24, rot=-7)

# 11. then the empire lost it: the scroll puffs away, Klerk shrugs
at(73); lo = lf(76)
S("lost", at(73), D, [KIT(EX + 3.9, EZ - 0.8, 230, "neutralTalk", [(76, "hollowShock"), (77, "deadpan")], clips=[AT("shrugOut", lo + 4)], talk=None)],
  DOF(path([((EX + 1.4, 4.8, EZ - 9.5), (EX + 2.2, 3.2, EZ - 0.4)), ((EX + 1.4, 4.6, EZ - 8.4), (EX + 2.2, 3.2, EZ - 0.4))], WIDE, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(11, burning=1) + [props(DESK(scroll_show=[0, lo]) + SCRAPS(EX, 2.4, EZ - 0.1, lo))] + TERR_L(),
  sfx=[snd("pop_b", at=lo, gain=-6), snd("whoosh_short", at=lo, gain=-10)], dress=False)
CALLOUT(76, "RECIPE LOST", "cross", sub="nobody wrote it down again", y=0.25)

# 12. today: chemists guess crude oil + pine resin
at(78); TX, TZ = 1.5, 2.6
JARS = [P("box", [TX, 0.95, TZ], [2.6, 0.2, 1.4], "#5a3a26", tex="wood"), P("box", [TX - 1.1, 0.45, TZ], [0.25, 0.9, 1.2], "#3a2a1e"), P("box", [TX + 1.1, 0.45, TZ], [0.25, 0.9, 1.2], "#3a2a1e"),
        P("cyl", [TX - 0.6, 1.65, TZ], [0.42, 1.2, 0.36], "#2a2a32", rough=0.08, metal=0.2, pop=lf(81)), P("cyl", [TX - 0.6, 2.3, TZ], [0.2, 0.2, 0.3], "#1a1a1a", pop=lf(81)),
        P("ball", [TX - 0.6, 1.07, TZ + 0.5], [0.3, 0.04, 0.24], "#0a0a0a", rough=0.1, pop=lf(81)),
        P("cyl", [TX + 0.6, 1.6, TZ], [0.4, 1.1, 0.36], "#d8902a", rough=0.2, opacity=0.9, glow=0.25, pop=lf(84)), P("cyl", [TX + 0.6, 2.2, TZ], [0.18, 0.2, 0.28], "#c87a20", pop=lf(84)),
        P("cyl", [TX + 1.0, 1.15, TZ + 0.4], [0.04, 0.9, 0.04], "#5a3a26", rotZ=70, pop=lf(84))] + \
       [P("cyl", [TX + 1.1 + k * 0.18, 1.2, TZ + 0.45], [0.0, 0.3, 0.12], "#2e5a32", rotZ=-60, pop=lf(84)) for k in range(4)]
S("chemists", at(78), D, [KIT(-1.4, 3.6, 160, "neutralTalk", [(81, "smug"), (85, "bigHappy")], clips=[AT("thinkChin", 0), AT("point", lf(81) - 2)])],
  DOF(path([((-0.6, 3.9, -8.0), (0.0, 3.6, 3.0)), ((-0.4, 3.8, -6.6), (0.0, 3.6, 3.0))], NORMAL, ease="easeOutSine"), 0.014, maxblur=0.014),
  vfx=WORLD(12, burning=2) + [props(JARS), FILL([0.0, 5.0, -2.0], 7, 12), FILL([1.0, 3.4, 0.6], 5, 6)],
  sfx=[snd("pop_c", at=lf(81), gain=-8), snd("pop_c", at=lf(84), gain=-8), FIRE_SFX(-18)], dress=False)
CALLOUT(81, "OIL + PINE RESIN?", "label", sub="the best modern guess", color="#ff8a2a", y=0.19)

# 13. nobody has made the real thing since: crane up over the burning sea
at(86)
S("outro", at(86), D, [KIT(2.0, -8.6, 12, "neutralTalk", [(90, "smug")], clips=[AT("shrugOut", 20)]), CHAR("crew1", 3.6, -15.3, 200), CHAR("crew2", -2.6, -15.4, 165)],
  DOF(path([((3.6, 4.6, 0.6), (1.6, 3.6, -12)), ((5.6, 8.4, 4.6), (1.4, 2.4, -20))], WIDE, ease="easeInOutSine"), 0.004, maxblur=0.004),
  vfx=WORLD(13, burning=2) + SEA_FIRE(),
  sfx=[snd("riser", at=0, gain=-14), FIRE_SFX(-12)], dress=False)

# deck cargo and crews on every shot, kept clear of that shot's people and camera
for k, s_ in enumerate(shots):
    burning = {"hook": 0, "fleet": 0, "tubes": 0, "pump": 0, "spray": 0, "buckets": 0, "mistake": 1, "waves": 1, "secret": 1, "lost": 1}.get(s_["id"][3:], 2)
    spots = [a["pos"] for a in s_["actors"]] + [[q["pos"][0], q["pos"][2]] for q in s_["camera"]["keys"] if q["pos"][1] < 12]
    s_["vfx"].append(props(BYZ_DECK(spots, bow_banner=s_["id"][3:] not in ("tubes", "pump", "spray"))))
    s_["crowds"] = BYZ_CREWS(burning, seed=k + 1)

story = {"audio": "audio/greekfire.wav", "hook": {"text": "FIRE THAT BURNS ON WATER", "highlight": "WATER"}, "callouts": CALLOUTS,
         "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written, {len(CALLOUTS)} callouts")
