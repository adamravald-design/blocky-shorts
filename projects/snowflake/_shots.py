# ================================================================ SNOWFLAKE: extra scenes and assets
SNOW_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"lit": 0.8, "z": -90, "wall": "#8a7a6a", "roof": "#e8eef6"}}
NIGHT_SKY = {"top": "#081230", "horizon": "#2c3e70", "gradientHeight": 0.55, "haze": "#3a4c7a", "hazeHeight": 0.05, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3}
SNOW_N = {"sky": NIGHT_SKY, "fog": {"color": "#2a3a62", "density": 0.006}, "post": NIGHT_POST,
          "lights": {"hemi": {"sky": "#8aa0d8", "ground": "#3a4660", "intensity": 1.5}, "key": {"color": "#cfe0ff", "intensity": 2.2, "from": [0.4, 0.8, 0.7], "shadow": True}}}
COLD_SKY = {"top": "#3a4a6a", "horizon": "#8a9ab8", "gradientHeight": 0.5, "haze": "#9aa8c4", "hazeHeight": 0.06, "cloudLight": "#c8d2e4", "cloudDark": "#5a6888", "cloudCover": 0.7, "cloudScale": 1.1, "cloudSeed": 9}
COLD = {"sky": COLD_SKY, "fog": {"color": "#6a7a9a", "density": 0.004}, "post": NIGHT_POST,
        "lights": {"hemi": {"sky": "#b0c0e0", "ground": "#4a5468", "intensity": 1.6}, "key": {"color": "#e6eeff", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
SCENES.update({
    "snow":  dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=SNOW_N, shadow={"focus": [0, 0, -4], "extent": 40}),
    "sky":   dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=COLD, shadow={"focus": [0, 0, -4], "extent": 40}),
})
ICE = "#e8f6ff"

def FLAKE(cx, cy, z, R=2.0, style="star", pop=None, grow=None, branch=None, anim=None, glow=0.55, speck=True):
    """six-armed flake in the XY plane facing the camera. grow=(f0,f1) arms grow out; branch=f side branches pop; anim = shared pos anim"""
    it = []
    def add(p):
        if anim: p["anim"] = dict(anim)
        it.append(p)
    add(P("cyl", [cx, cy, z], [0.26 * R, 0.08 * R], ICE, rotX=90, segments=6, flat=True, glow=glow, opacity=0.95, noShadow=True))
    if speck: add(P("box", [cx, cy, z + 0.06 * R], [0.09 * R, 0.09 * R, 0.09 * R], "#7a5a3a", glow=0.3, rotZ=20, noShadow=True))
    arm_w = {"star": 0.13, "plate": 0.3, "fern": 0.1, "needle": 0.16}[style]
    for k in range(6):
        a = k * 60 + 90; ra = math.radians(a)
        arm = P("box", [cx, cy, z], [arm_w * R, R * (0.55 if style == "plate" else 1.0), 0.06 * R], ICE, rotZ=a - 90, anchor="bottom", glow=glow, opacity=0.95, noShadow=True)
        if grow: arm["anim"] = {"f0": grow[0] + k * 2, "f1": grow[1] + k * 2, "from": {"scale": [1, 0.02, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}
        elif anim: arm["anim"] = dict(anim)
        if pop is not None: arm["pop"] = pop
        it.append(arm)
        if style in ("star", "fern"):
            for d, L in ((0.5, 0.32), (0.75, 0.22)) if style == "star" else ((0.3, 0.3), (0.5, 0.36), (0.7, 0.28), (0.88, 0.16)):
                bx, by = cx + math.cos(ra) * R * d, cy + math.sin(ra) * R * d
                for s in (-1, 1):
                    b = P("box", [bx, by, z], [0.08 * R, L * R, 0.05 * R], ICE, rotZ=a - 90 + s * 60, anchor="bottom", glow=glow, opacity=0.95, noShadow=True)
                    if anim: b["anim"] = dict(anim)
                    if branch is not None: b["pop"] = branch
                    elif pop is not None: b["pop"] = pop
                    it.append(b)
        if style == "plate":
            add(P("cyl", [cx + math.cos(ra) * R * 0.55, cy + math.sin(ra) * R * 0.55, z], [0.16 * R, 0.07 * R], ICE, rotX=90, segments=6, flat=True, glow=glow, opacity=0.95, noShadow=True))
    if pop is not None: it = [dict(i, pop=i.get("pop", pop)) for i in it]
    return it
def SNOWFALL(cx, cz, n=70, box=(24, 16, 10), f1=60, seed=1, size=0.14, y0=8):
    it = []
    for k in range(n):
        x = cx + ((k * 7.31 + seed) % box[0]) - box[0] / 2; y = y0 + ((k * 3.71 + seed * 2) % box[1]) - box[1] / 2; z = cz + ((k * 5.13 + seed) % box[2]) - box[2] / 2
        it.append(P("box", [x, y, z], [size, size, size], "#ffffff", glow=0.6, rotZ=k * 37, rotX=k * 21, noShadow=True,
                    anim={"f0": 0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [((k % 5) - 2) * 0.3, -4 - (k % 4) * 0.8, 0]}, "ease": "linear"}))
    return it
def DROP(x, y, z, s=0.35, **kw): return P("box", [x, y, z], [s, s * 1.1, s], "#5ab4ff", glow=0.6, opacity=0.85, rough=0.1, rotZ=45, rotX=20, noShadow=True, **kw)
def DUST(x, y, z, s=0.5, **kw): return P("box", [x, y, z], [s, s * 0.8, s * 0.9], "#8a6440", rotZ=25, rotX=15, rough=1, noShadow=True, **kw)
def POLLEN(x, y, z, s=0.5, pop=None):
    it = [P("cyl", [x, y, z], [s * 0.6, s * 1.1, s * 0.6], "#f0c030", segments=8, flat=True, glow=0.3, noShadow=True)]
    it += [P("box", [x + math.cos(k * 1.05) * s * 0.65, y + math.sin(k * 1.05) * s * 0.65, z + 0.1], [s * 0.22, s * 0.22, s * 0.22], "#e8a020", rotZ=k * 30, noShadow=True) for k in range(6)]
    return popped(it, pop)
def BACT(x, y, z, s=0.5, pop=None):
    return popped([P("cyl", [x, y, z], [s * 0.35, s * 1.4], "#6ac86a", rotZ=70, segments=12, glow=0.3, noShadow=True),
                   P("box", [x + s * 0.8, y + s * 0.3, z], [s * 0.6, 0.05, 0.05], "#4a9a4a", rotZ=20, noShadow=True)], pop)
def HEX(x, y, z, r=0.6, pop=None, c=ICE, glow=0.6, op=0.9):
    return popped([P("cyl", [x, y, z], [r, 0.12], c, rotX=90, segments=6, flat=True, glow=glow, opacity=op, noShadow=True)], pop)
def SPARKS(x, y, z, f, r=1.2, n=6):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], "#ffffff", glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def COLDTHERMO(*a, **k): return [dict(i, color="#3a8ae8") if i["color"] == "#e02a2a" else i for i in THERMO(*a, **k)]
def PEDS3(items): return PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
FALLING = lambda f0, f1, dy=-1.2, dx=0: {"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [dx, dy, 0]}, "ease": "linear"}
MACRO = lambda x=0, y=12, z=-6, d=7: cam([x, y, z], [x, y - 1.2, z + d], push=0.1, fov=45)   # looks slightly up into the night sky

# ================================================================ HOOK (0-7)
S("hook", at(0), "snow", [KIT(-1.6, 1.0, 20, "hollowShock", [(5, "neutralTalk")], look=[0.0, 0.12])],
  cam([0, 4.8, -1], [0.8, 3.4, 9.5], push=0.15),
  vfx=[props(FLAKE(1.7, 7.4, -1.6, 1.3, "star", anim=FALLING(0, lf(4) + 4, -0.8)), SNOWFALL(0, -6, 90, f1=60))], sfx=[snd("whoosh_air", at=0), snd("bell_pop", 1, gain=-4)])
S("speck", at(4), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 2.4, "star", speck=False), [DUST(0, 12, -5.75, 0.32, pop=lf(5), glow=0.5)], SPARKS(0, 12, -5.8, lf(7), 0.6))],
  sfx=[snd("pop_c", 5)])
# ================================================================ 3 THINGS (8-11)
S("three", at(8), "plaza", [KIT(-3.0, 0.8, 25, "neutralTalk", [(10, "bigHappy")], [("handUpQuick", 10)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3([]))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 10)])
# ================================================================ THING 1: COLD CLOUD (12-27)
S("thing1", at(12), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(15, "bigHappy")], [("handUpQuick", 14)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2),
  vfx=[props(PEDS3([])), {"type": "cloud", "pos": [-3.2, 4.6, -4], "size": 1.4, "dark": 0.3, "rain": 0.0, "appear": lf(14)}], sfx=[snd("transition", at=0), snd("pop_b", 14)])
S("cold_cloud", at(15), "sky", [], cam([2, 24, -20], [4, 20, 4], push=0.12, fov=52),
  vfx=[CLOUD([-6, 28, -34], 26, 0.4, 0.0), props([DROP(-2 + k * 1.6, 23 + (k % 2) * 1.2, -12, 0.45, flicker=0.4) for k in range(5)], [i for k in range(3) for i in SNOWFALL(-6, -28, 20, (20, 8, 6), 60, k + 2, 0.2, 22)])],
  sfx=[snd("whoosh_air", at=0), snd("pop_soft", 18)])
S("liquid", at(20), "sky", [], cam([0, 24, -14], [1.5, 23, -5], push=0.12, fov=50),
  vfx=[CLOUD([0, 30, -40], 30, 0.4, 0.0),
       props([DROP(-3 + (k % 5) * 1.5 + (k // 5) * 0.5, 22.4 + (k // 5) * 1.4, -14 - (k % 3) * 0.8, 0.4,
                   anim={"f0": 0, "f1": 60, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0.3 * ((k % 3) - 1), 0.5 * ((k % 2) * 2 - 1), 0]}}, flicker=0.4) for k in range(15)])],
  sfx=[snd("drip", 24)])
S("below_zero", at(25), "sky", [], cam([4.4, 5.2, -12], [5.6, 5.0, 4.0], push=0.08, fov=45),
  vfx=[props(COLDTHERMO(5, -12, 0.12, 1.1), [DROP(2.6, 5.0 + k * 1.3, -11.5, 0.45, flicker=0.4) for k in range(3)])], sfx=[snd("drip", 27, gain=-4)])
# ================================================================ THING 2: THE SPECK (28-44)
S("thing2", at(28), "plaza", [], obj(0, 3.2, -5, dist=6, side=-1.2, h=3.6, whip=6, push=0.2),
  vfx=[props(PEDS3([DUST(0, 2.75, -5, 0.6, pop=lf(31))]))], sfx=[snd("whoosh_short", at=0), snd("bell_pop", 31)])
S("dust_pollen", at(32), "snow", [], MACRO(0, 12, -6, 7),
  vfx=[props([DUST(-2.2, 12.2, -6, 0.7, pop=lf(32))], POLLEN(0, 12.4, -6, 0.8, pop=lf(33)), BACT(2.2, 12.1, -6, 0.8, pop=lf(35)), SNOWFALL(0, -10, 40, f1=50, y0=12))],
  sfx=[snd("pop_c", 32), snd("pop_b", 33), snd("pop_soft", 35)])
S("hit", at(36), "snow", [], MACRO(0, 12, -6, 6),
  vfx=[props([DUST(0, 12, -6, 0.6)], [DROP(-2.6, 13.4, -6, 0.55, show=[0, lf(41)], anim={"f0": 0, "f1": lf(41), "from": {"pos": [0, 0, 0]}, "to": {"pos": [2.3, -1.25, 0]}, "ease": "in"})],
             HEX(0, 12, -5.9, 0.75, pop=lf(41)), SPARKS(0, 12, -5.8, lf(41), 1.1))],
  sfx=[snd("whoosh_short", 2), snd("hiss", 41, gain=-6), snd("pop_c", 41)])
S("ice_born", at(42), "snow", [KIT(0, 0, 5, "bigHappy", [(44, "laugh")], [("handUpQuick", 43)])], close(0, 0, side=1.4),
  vfx=[props(HEX(1.6, 6.6, 0.6, 0.45, pop=lf(42)), SPARKS(1.6, 6.6, 0.7, lf(44), 0.7), SNOWFALL(0, -3, 50, f1=50))], sfx=[snd("bell_pop", 44)])
# ================================================================ THING 3: VAPOR (45-62)
S("thing3", at(45), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(47, "bigHappy")], [("handUpQuick", 47)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2),
  vfx=[props(PEDS3([])), STEAM([3.2, 2.4, -4], 8, 0.8, "#e8f2ff", 0.5, 0.5, 3)], sfx=[snd("transition", at=0), snd("hiss", 47, gain=-8)])
S("vapor", at(48), "snow", [], MACRO(0, 12, -6, 6),
  vfx=[props(HEX(0, 12, -6, 0.9),
             [P("box", [math.cos(k * 0.9) * 3.2, 12 + math.sin(k * 0.9) * 3.2, -6], [0.22, 0.22, 0.22], "#8ad0ff", glow=1.0, noShadow=True,
                anim={"f0": k * 3, "f1": k * 3 + 12, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-math.cos(k * 0.9) * (3.2 - 0.95), -math.sin(k * 0.9) * (3.2 - 0.95), 0]}, "ease": "out"}) for k in range(14)]),
       STEAM([0, 10.5, -6.5], 10, 1.0, "#cfe6ff", 0.25, 2.5, 3)],
  sfx=[snd("loading_soft", 49, gain=-8)])
S("molecule", at(51), "snow", [], MACRO(0, 12, -6, 5.5),
  vfx=[props(HEX(0, 12, -6, 0.9), [P("box", [0.9 + 2.2, 12 + (k - 1) * 0.35, -6], [0.22, 0.22, 0.22], "#8ad0ff", glow=1.0, noShadow=True,
                anim={"f0": k * 6, "f1": k * 6 + 8, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-2.2, 0, 0]}, "ease": "out"}) for k in range(3)])],
  sfx=[snd("click", 51), snd("click", 52), snd("click", 53)])
S("hexagons", at(54), "snow", [], MACRO(0, 12, -6, 12),
  vfx=[props([i for k, (dx, dy) in enumerate([(0, 0)] + [(math.cos(math.radians(30 + 60 * j)) * 1.62, math.sin(math.radians(30 + 60 * j)) * 1.62) for j in range(6)])
              for i in HEX(dx, 12 + dy, -6, 0.8, pop=2 + k * 3, op=0.75, glow=0.5)])],
  sfx=[snd("pop_soft", 57), snd("pop_b", 58)])
S("six_arms", at(58), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "needle", grow=(lf(61) - 4, lf(61) + 4)))], sfx=[snd("whoosh_quick", 60), snd("bell_pop", 61)])
# ================================================================ MATCH (63-72)
S("same_air", at(63), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "star", branch=lf(68)),
             [P("box", [-6 + (k % 4) * 0.4, 9.5 + k * 1.0, -7], [1.6, 0.05, 0.05], "#9ad0ff", glow=0.6, opacity=0.45, noShadow=True,
                anim={"f0": 0, "f1": 50, "from": {"pos": [0, 0, 0]}, "to": {"pos": [12, 0, 0]}, "ease": "linear"}) for k in range(6)],
             )],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 68)])
S("match", at(70), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "star"), SPARKS(0, 12, -5.8, lf(72), 2.1, 12))], sfx=[snd("bell_pop", 72)])
# ================================================================ 30 MINUTES, 100,000 DROPLETS (73-83)
S("thirty", at(73), "sky", [], cam([0, 20, -14], [0, 18, 4], push=0.1, fov=52),
  vfx=[CLOUD([0, 30, -30], 26, 0.4, 0.0), props(FLAKE(0, 24, -14, 1.6, "star", anim=FALLING(0, lf(77) + 4, -6, 0.6)))], sfx=[snd("clock_tick", 74), snd("clock_tick", 76)])
S("droplets", at(77), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 2.3, "star"),
             [DROP(math.cos(k * 0.73) * (4 + k % 3), 12 + math.sin(k * 0.73) * (3.5 + k % 2), -6.3, 0.3, show=[0, k + 18],
                   anim={"f0": k, "f1": k + 18, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-math.cos(k * 0.73) * (4 + k % 3) * 0.8, -math.sin(k * 0.73) * (3.5 + k % 2) * 0.8, 0]}, "ease": "in"}) for k in range(30)])],
  sfx=[snd("drip", 79), snd("pop_soft", 80), snd("drip", 82)])
S("quintillion", at(80), "snow", [KIT(0, 0, 10, "hollowShock", [(82, "hollowShock")], look=[0, 0.08])], close(0, 0, side=1.2, shake=IMPACT(lf(82))),
  vfx=[props(SNOWFALL(0, -2, 120, (16, 12, 8), 50))], sfx=[snd("riser", 82, lead=1.0, gain=-6), snd("pop_c", 82)])
# ================================================================ EVERY ONE DIFFERENT (84-96)
S("paths", at(84), "snow", [], cam([0, 9, -8], [0, 6.5, 8], push=0.1, fov=50),
  vfx=[props(FLAKE(-1.2, 13, -8, 0.9, "star", anim=FALLING(0, lf(92) + 6, -6, -3.5)), FLAKE(1.2, 13, -8, 0.9, "fern", anim=FALLING(0, lf(92) + 6, -6, 3.2)),
             SNOWFALL(0, -12, 40, f1=60))], sfx=[snd("whoosh_air", 87), snd("whoosh_short", 90)])
S("different", at(92), "snow", [], MACRO(0, 12, -6, 12.5),
  vfx=[props(FLAKE(-2.7, 13.4, -6, 1.15, "star", pop=lf(92)), FLAKE(0, 13.4, -6, 1.15, "plate", pop=lf(93)), FLAKE(2.7, 13.4, -6, 1.15, "fern", pop=lf(95)),
             FLAKE(-1.35, 10.7, -6, 1.1, "needle", pop=lf(96)), FLAKE(1.35, 10.7, -6, 1.1, "plate", pop=lf(96) + 3))],
  sfx=[snd("pop_c", 92), snd("pop_b", 93), snd("pop_soft", 95), snd("bell_pop", 96)])
# ================================================================ CODA (97-103)
S("because", at(97), "snow", [KIT(-0.6, 0, 20, "smug", [(99, "bigHappy")], [("handUpQuick", 98)], look=[0.04, 0.06])], close(-0.6, 0, side=1.6),
  vfx=[props(FLAKE(0.9, 6.4, 0.5, 0.5, "star", anim=FALLING(0, 10, -0.4)), SNOWFALL(0, -3, 60, f1=40))], sfx=[snd("transition", at=0)])
S("one_speck", at(100), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 2.4, "star", speck=False), [DUST(0, 12, -5.75, 0.32, glow=0.5, anim={"f0": lf(101), "f1": lf(103), "from": {"glow": 0.4}, "to": {"glow": 1.5}})],
             SPARKS(0, 12, -5.8, lf(103), 0.6))], sfx=[snd("bell_pop", 103)])

story = {"audio": "audio/snowflake.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
