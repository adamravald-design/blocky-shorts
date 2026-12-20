# ================================================================ MISTLETOE: extra scenes and assets
SNOW_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"lit": 0.8, "z": -90, "wall": "#8a7a6a", "roof": "#e8eef6"}}
NIGHT_SKY = {"top": "#081230", "horizon": "#2c3e70", "gradientHeight": 0.55, "haze": "#3a4c7a", "hazeHeight": 0.05, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3}
SNOW_N = {"sky": NIGHT_SKY, "fog": {"color": "#2a3a62", "density": 0.006}, "post": NIGHT_POST,
          "lights": {"hemi": {"sky": "#a8b8e8", "ground": "#4a4660", "intensity": 1.8}, "key": {"color": "#ffe6c8", "intensity": 2.6, "from": [0.4, 0.8, 0.7], "shadow": True}}}
MACRO_SKY = {"top": "#0f1a14", "horizon": "#23382a", "gradientHeight": 0.55, "haze": "#2e4634", "hazeHeight": 0.05, "cloudLight": "#3a5a44", "cloudDark": "#0f1a14", "cloudCover": 0.2, "cloudScale": 1.2, "cloudSeed": 4}
MACRO_N = {"sky": MACRO_SKY, "fog": {"color": "#1a2a20", "density": 0.006}, "post": NIGHT_POST,
           "lights": {"hemi": {"sky": "#d8e8d0", "ground": "#3a3a2a", "intensity": 1.7}, "key": {"color": "#fff0e0", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
XMAS_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"lit": 0.9, "z": -60, "wall": "#8a6a5a", "roof": "#eef2f8"}}
SCENES.update({
    "snow":  dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=SNOW_N, shadow={"focus": [0, 0, -4], "extent": 40}),
    "macro": dict(set="nightField", setParams={"houses": {"count": 0}}, look="NIGHT_EMBER", lookOverrides=MACRO_N, shadow={"focus": [0, 0, -4], "extent": 40}),
    "xmas":  dict(set="nightField", setParams=XMAS_G, look="NIGHT_EMBER", lookOverrides=SNOW_N, shadow={"focus": [0, 0, -4], "extent": 30}),
})
LEAF = "#5aa83a"; LEAF2 = "#7ac04a"; BERRY = "#f6f4e6"; BARK = "#5a3a22"; WOOD = "#c8a070"; GOO = "#e6f0a0"; WATER = "#4ab4ff"; RED = "#e02a2a"; YEL = "#e8c040"

def MISTLE(x, y, z, s=1.0, pop=None, berries=True, glow=0.15, grow=None):
    """a round clump of forked mistletoe twigs with paired leaves and white berries"""
    it = []
    for k in range(14):
        a = k * 2.399; e = ((k * 0.37) % 1 - 0.5) * 2.4
        dx, dy, dz = math.cos(a) * 0.75 * s, e * 0.4 * s, math.sin(a) * 0.75 * s * 0.6
        it.append(P("box", [x + dx, y + dy, z + dz], [0.62 * s, 0.22 * s, 0.1 * s], LEAF if k % 2 else LEAF2, rotZ=math.degrees(a) % 180 - 90 + 30, rotY=(k * 41) % 90, glow=glow, noShadow=True))
    it.append(P("box", [x, y, z], [0.9 * s, 0.9 * s, 0.7 * s], "#3f7a2a", glow=glow, rotZ=20, noShadow=True))
    if berries:
        it += [P("cyl", [x + math.cos(k * 1.7) * 0.5 * s, y + math.sin(k * 1.7) * 0.45 * s, z + 0.45 * s], [0.14 * s, 0.2 * s], BERRY, segments=12, rotX=90, glow=0.12, noShadow=True) for k in range(6)]
    if grow: it = [dict(t, anim={"f0": grow[0], "f1": grow[1], "from": {"scale": [0.25, 0.25, 0.25]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}) for t in it]
    return popped(it, pop)
def OAK(x, z, s=1.0, clumps=(), snow=True):
    """bare winter host tree: trunk + forked branches (+ mistletoe clumps)"""
    it = [P("cyl", [x, 2.4 * s, z], [0.45 * s, 4.8 * s, 0.6 * s], BARK)]
    for k, (ang, L, h) in enumerate(((35, 3.2, 4.2), (-40, 3.0, 4.6), (10, 2.6, 5.4), (-15, 2.2, 3.4), (55, 2.0, 5.2))):
        ra = math.radians(ang)
        it.append(P("cyl", [x + math.sin(ra) * L * 0.5 * s, (h + math.cos(ra) * L * 0.5) * s, z + ((k % 3) - 1) * 0.4], [0.16 * s, L * s, 0.24 * s], BARK, rotZ=-ang))
        if snow: it.append(P("box", [x + math.sin(ra) * L * 0.45 * s, (h + math.cos(ra) * L * 0.45 + 0.2) * s, z + ((k % 3) - 1) * 0.4], [0.3 * s, 0.08, L * 0.15 * s], "#f4f8fc", rotZ=-ang, noShadow=True))
    for c in clumps: it += c
    return it
def PINE(x, z, s=1.0):
    it = [P("cyl", [x, 0.8 * s, z], [0.3 * s, 1.6 * s], BARK)]
    for k, (yy, rr, hh) in enumerate(((1.4, 2.2, 2.4), (2.8, 1.7, 2.1), (4.0, 1.2, 1.8))):
        it.append(P("cyl", [x, (yy + hh / 2) * s, z], [0.0, hh * s, rr * s], ("#1f5a3a", "#236a42", "#2a7a4a")[k], segments=8, flat=True))
    return it
def BIRD(x, y, z, s=1.0, face=1, anim=None, pop=None, flap=None):
    """blocky thrush: grey-brown body, speckled cream belly, orange beak; face=+1 looks right"""
    it = [P("box", [x, y, z], [1.0 * s, 0.6 * s, 0.6 * s], "#8a7a62"),
          P("box", [x + 0.05 * face * s, y - 0.08 * s, z + 0.25 * s], [0.7 * s, 0.38 * s, 0.14 * s], "#f0e4c4"),
          P("box", [x + 0.55 * face * s, y + 0.3 * s, z], [0.46 * s, 0.44 * s, 0.46 * s], "#7a6a54"),
          P("box", [x + 0.86 * face * s, y + 0.26 * s, z], [0.22 * s, 0.1 * s, 0.12 * s], "#f0902a"),
          P("box", [x + 0.68 * face * s, y + 0.38 * s, z + 0.24 * s], [0.08 * s, 0.08 * s, 0.03], "#111111"),
          P("box", [x - 0.62 * face * s, y + 0.12 * s, z], [0.4 * s, 0.12 * s, 0.34 * s], "#6a5a46", rotZ=20 * face)]
    it += [P("box", [x + (0.1 * k - 0.1) * s, y - 0.06 * s + (k % 2) * 0.1 * s, z + 0.33 * s], [0.07 * s, 0.07 * s, 0.02], "#5a4a3a", noShadow=True) for k in range(3)]
    wing = P("box", [x - 0.05 * face * s, y + 0.1 * s, z + 0.34 * s], [0.62 * s, 0.4 * s, 0.08 * s], "#6a5a46", rotZ=-10 * face)
    if flap: wing["anim"] = {"f0": flap[0], "f1": flap[1], "from": {"scale": [1, 1, 1]}, "to": {"scale": [1, -1, 1]}, "ease": "linear"}
    it.append(wing)
    it += [P("box", [x + 0.1 * s, y - 0.5 * s, z], [0.05 * s, 0.4 * s, 0.05 * s], "#d08a3a"), P("box", [x - 0.15 * s, y - 0.5 * s, z], [0.05 * s, 0.4 * s, 0.05 * s], "#d08a3a")]
    if anim: it = [dict(t, anim=dict(anim)) for t in it]
    return popped(it, pop)
def SEED(x, y, z, s=1.0, pop=None, goo=True, stretch=None, anim=None):
    it = [P("box", [x, y, z], [0.5 * s, 0.7 * s, 0.4 * s], "#2f6a1e", glow=0.1, rotZ=10, noShadow=True), P("box", [x - 0.1 * s, y + 0.15 * s, z + 0.22 * s], [0.12 * s, 0.2 * s, 0.02], "#cfe8a0", glow=0.4, noShadow=True)]
    if goo:
        g = P("cyl", [x, y, z], [0.62 * s, 1.0 * s], GOO, segments=14, opacity=0.3, glow=0.1, noShadow=True)
        it.append(g)
        for k in range(3):
            st = P("box", [x + (k - 1) * 0.35 * s, y - 0.5 * s, z + 0.1], [0.06 * s, 1.2 * s, 0.06 * s], GOO, glow=0.5, opacity=0.8, anchor="bottom", rotX=180, noShadow=True)
            if stretch: st["anim"] = {"f0": stretch[0], "f1": stretch[1], "from": {"scale": [1, 0.1, 1]}, "to": {"scale": [1, 1.6 + k * 0.4, 1]}, "ease": "out"}
            it.append(st)
    if anim: it = [dict(t, anim=dict(anim)) if "anim" not in t else t for t in it]
    return popped(it, pop)
def SPARKS(x, y, z, f, r=1.2, n=6, c="#ffffff"):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], c, glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def REDX(x, y, z, s=1.0, pop=None):
    return popped([P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=45, glow=1.0, noShadow=True), P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=-45, glow=1.0, noShadow=True)], pop)
def BRANCHBAR(x, y, z, L=8, r=0.5): return [P("cyl", [x, y, z], [r, L, r * 1.2], BARK, rotZ=90, segments=10), P("box", [x, y + r * 0.95, z], [L, 0.12, r * 1.3], "#f4f8fc", noShadow=True)]
def SECTION(x, y, z, drill=None, water=None):
    """cut-away of a branch: dark bark on top, tan wood, blue water tubes; drill=(f0,f1) a green root drills down"""
    it = [P("box", [x, y + 0.5, z], [9, 1.0, 1.0], "#4a2e1a"), P("box", [x, y - 1.6, z], [9, 3.2, 1.0], WOOD),
          P("box", [x, y + 1.02, z + 0.1], [9, 0.06, 1.0], "#3a2414", noShadow=True)]
    for k in range(3):
        tube = P("cyl", [x, y - 0.8 - k * 0.9, z + 0.55], [0.18, 9, 0.18], WATER, rotZ=90, glow=0.5, opacity=0.85, segments=10, noShadow=True)
        if water: tube["anim"] = {"f0": water[0], "f1": water[1], "from": {"glow": 0.4}, "to": {"glow": 1.2}}
        it.append(tube)
    root = P("cyl", [x, y + 1.0, z + 0.55], [0.0, 2.2, 0.35], "#6ac84a", segments=8, glow=0.5, rotX=180, anchor="bottom", noShadow=True)
    if drill: root["anim"] = {"f0": drill[0], "f1": drill[1], "from": {"scale": [1, 0.05, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}
    it.append(root)
    return it
def SIPS(x, y, z, f0, f1, n=6):
    """blue water drops climbing from the tubes up the root"""
    return [P("box", [x + ((k % 2) - 0.5) * 0.15, y - 2.6, z + 0.75], [0.2, 0.26, 0.2], WATER, glow=1.0, rotZ=45, noShadow=True, show=[f0 + k * 3, f1 + 20],
              anim={"f0": f0 + k * 3, "f1": f0 + k * 3 + 18, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, 4.6, 0]}, "ease": "in"}) for k in range(n)]
def DWARF(x, y, z, s=1.0):
    """dwarf mistletoe: little yellow-olive jointed shoots on a pine branch"""
    return [P("box", [x + (k - 2) * 0.45 * s, y + 0.5 * s, z + ((k % 2) - 0.5) * 0.3], [0.16 * s, (0.8 + (k % 3) * 0.25) * s, 0.16 * s], "#b8a83a", rotZ=(k - 2) * 12, anchor="bottom", glow=0.25, noShadow=True) for k in range(5)]
def SHOTS(x, y, z, f, n=5):
    """seeds fired out: streaks flying right/up very fast"""
    it = []
    for k in range(n):
        ang = math.radians(15 + k * 14); d = 14
        a = {"f0": f + k, "f1": f + k + 8, "from": {"pos": [0, 0, 0]}, "to": {"pos": [math.cos(ang) * d, math.sin(ang) * d, 0]}, "ease": "out"}
        it += [P("box", [x, y + 0.6, z + 0.2], [0.3, 0.2, 0.2], "#e6f0a0", glow=1.4, anim=a, show=[f + k, f + k + 14], noShadow=True),
               P("box", [x - 0.4, y + 0.6, z + 0.2], [0.9, 0.06, 0.06], "#ffffff", glow=1.2, opacity=0.7, anim=a, show=[f + k, f + k + 14], rotZ=math.degrees(ang), noShadow=True)]
    return it
def DIAL(x, y, z, f0, steps=5, step=3):
    """speedometer: dark dial, red zone, needle that clicks up to the red"""
    it = [P("cyl", [x, y, z], [1.8, 0.2], "#1e2230", rotX=90, segments=28), P("cyl", [x, y, z + 0.06], [1.95, 0.15], "#e8e8e0", rotX=90, segments=28)]
    for k in range(9):
        a = math.radians(210 - k * 30)
        it.append(P("box", [x + math.cos(a) * 1.45, y + math.sin(a) * 1.45, z + 0.14], [0.08, 0.32, 0.04], RED if k >= 7 else "#f4f2ec", rotZ=math.degrees(a) - 90, glow=0.6 if k >= 7 else 0.3, noShadow=True))
    for i in range(steps + 1):
        a = math.radians(210 - i * (240 / steps)); r = 0.65
        sh = [f0 + i * step, f0 + (i + 1) * step] if i < steps else [f0 + i * step, 9999]
        if i == 0: sh = [0, f0 + step]
        it.append(P("box", [x + math.cos(a) * r, y + math.sin(a) * r, z + 0.18], [0.1, 1.3, 0.04], "#ff5a2a", rotZ=math.degrees(a) - 90, glow=1.0, show=sh, noShadow=True))
    it.append(P("cyl", [x, y, z + 0.2], [0.18, 0.06], "#f4f2ec", rotX=90, noShadow=True))
    return it
def HEART(x, y, z, s=1.0, pop=None):
    return popped([P("box", [x - 0.28 * s, y + 0.15 * s, z], [0.6 * s, 0.6 * s, 0.2 * s], "#ff4a6a", glow=0.9, rotZ=45, noShadow=True),
                   P("box", [x + 0.28 * s, y + 0.15 * s, z], [0.6 * s, 0.6 * s, 0.2 * s], "#ff4a6a", glow=0.9, rotZ=45, noShadow=True),
                   P("box", [x, y - 0.15 * s, z], [0.72 * s, 0.72 * s, 0.2 * s], "#ff4a6a", glow=0.9, rotZ=45, noShadow=True)], pop)
def ARCH(x, z):
    """a doorway with a red ribbon and a hanging mistletoe sprig"""
    return [P("box", [x - 2.4, 3.8, z], [0.5, 7.6, 0.5], "#8a5a3a"), P("box", [x + 2.4, 3.8, z], [0.5, 7.6, 0.5], "#8a5a3a"), P("box", [x, 7.8, z], [5.4, 0.5, 0.6], "#8a5a3a"),
            P("box", [x, 7.25, z + 0.1], [0.06, 0.8, 0.06], RED, noShadow=True), P("box", [x, 7.5, z + 0.32], [0.5, 0.25, 0.08], RED, glow=0.5, noShadow=True)]
PEDS3 = lambda items: PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
MACRO = lambda x=0, y=12, z=-6, d=7: cam([x, y, z], [x, y - 1.0, z + d], push=0.1, fov=45)
POOP = lambda x, y, z, f0, f1, dy: [P("box", [x, y, z], [0.32, 0.36, 0.3], "#f4f2e8", glow=0.3, rotZ=20, noShadow=True, show=[f0, 9999],
                                        anim={"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, dy, 0]}, "ease": "in"}),
                                      P("box", [x, y + 0.05, z + 0.12], [0.14, 0.14, 0.1], "#2a3a22", noShadow=True, show=[f0, 9999],
                                        anim={"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, dy, 0]}, "ease": "in"})]
TREE_A = lambda: OAK(2.4, -5, 1.0, clumps=[MISTLE(3.6, 6.4, -5.0, 1.0)])

# ================================================================ HOOK (0-10)
S("hook", at(0), "snow", [KIT(-2.4, 0.6, 30, "hollowShock", [(3, "worried")], look=[0.04, 0.16])],
  med(0.4, -2.0, side=2.0, dist=14, h=4.8, ty=5.2, push=0.15),
  vfx=[props(OAK(2.4, -5, 1.0, clumps=[MISTLE(3.0, 5.8, -4.2, 1.6, pop=lf(2), glow=0.2)]), SPARKS(3.0, 5.8, -3.6, lf(2), 1.9, 8, "#e6f0a0"))],
  sfx=[snd("whoosh_air", at=0), snd("bell_pop", 2)])
S("birds", at(4), "snow", [], obj(3.0, 6.0, -5.0, dist=7.5, side=1.2, h=6.4, push=0.12),
  vfx=[props(TREE_A(), BIRD(2.0, 6.0, -4.6, 0.9, face=1, anim={"f0": 0, "f1": lf(7), "from": {"pos": [-5, 3, 0]}, "to": {"pos": [0, 0, 0]}, "ease": "out"}, flap=(0, lf(7))),
             POOP(1.4, 5.8, -4.6, lf(9), lf(10) + 4, -1.4), SPARKS(1.4, 4.4, -4.4, lf(10) + 4, 0.6, 6, "#f4f2e8"))],
  sfx=[snd("whoosh_short", at=0), snd("drip", 10)])
# ================================================================ 3 THINGS (11-14)
S("three", at(11), "plaza", [KIT(-3.0, 0.8, 25, "neutralTalk", [(14, "bigHappy")], [("handUpQuick", 13)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3([]))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 14)])
# ================================================================ THING 1: BIRD (15-29)
S("thing1", at(15), "plaza", [], obj(-3.2, 3.2, -4, dist=6, side=1.2, h=3.8, whip=6, push=0.2),
  vfx=[props(PEDS3(BIRD(-3.2, 3.1, -4, 0.9, face=1, pop=lf(16))))], sfx=[snd("whoosh_short", at=0), snd("bell_pop", 16)])
S("eats", at(20), "macro", [], MACRO(0, 12, -6, 7),
  vfx=[props(MISTLE(0.8, 12, -6.6, 1.6, glow=0.25),
             BIRD(-2.0, 12.4, -5.8, 1.4, face=1, anim={"f0": lf(21), "f1": lf(22), "from": {"pos": [0, 0, 0]}, "to": {"pos": [0.6, -0.3, 0]}, "ease": "out"}),
             [P("cyl", [0.0, 12.3, -5.3], [0.25, 0.3], BERRY, segments=12, rotX=90, glow=0.15, show=[0, lf(23)], noShadow=True)])],
  sfx=[snd("pop_soft", 21), snd("pop_c", 23)])
S("flies", at(26), "snow", [], wide(0, -6, side=1.0, dist=16, h=6.2, ty=5.6, push=0.12),
  vfx=[props(OAK(-5, -6, 1.0, clumps=[MISTLE(-3.8, 6.4, -6.0, 1.0)]), OAK(5, -7, 1.0),
             BIRD(-3.6, 6.4, -4.6, 1.5, face=1, anim={"f0": 0, "f1": lf(29) + 4, "from": {"pos": [0, 0, 0]}, "to": {"pos": [7.2, -0.4, 0]}, "ease": "inOut"}, flap=(0, 30)))],
  sfx=[snd("whoosh_air", 26)])
# ================================================================ THING 2: GLUE (30-56)
S("thing2", at(30), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(32, "bigHappy")], [("handUpQuick", 32)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2),
  vfx=[props(PEDS3(BIRD(-3.2, 3.1, -4, 0.7, face=1) + SEED(0, 3.3, -5, 1.1, pop=lf(32))))], sfx=[snd("transition", at=0), snd("pop_soft_in", 32)])
S("wrapped", at(33), "macro", [], MACRO(0, 12, -6, 8),
  vfx=[props(BIRD(-3.2, 13.4, -7.4, 1.0, face=1), SEED(0.8, 12.0, -6, 1.8, pop=lf(34)), SPARKS(0.8, 12.0, -5.6, lf(36), 1.6, 6, GOO))],
  sfx=[snd("pop_soft", 34), snd("pop_soft_in", 36)])
S("sticky", at(38), "macro", [], MACRO(0, 11.6, -6, 6.0),
  vfx=[props(SEED(0, 12.2, -6, 2.2, stretch=(lf(38), lf(41))), SPARKS(0, 12.2, -5.6, lf(41), 2.0, 8, GOO))],
  sfx=[snd("drip", 38), snd("bell_pop", 41)])
S("back_end", at(42), "snow", [], obj(0.6, 5.4, -2.8, dist=6.0, side=-1.8, h=6.0, push=0.1),
  vfx=[props(OAK(2.4, -6.5, 1.0, clumps=[MISTLE(3.6, 6.4, -6.5, 1.0)]), BRANCHBAR(0.6, 4.6, -2.8, 5, 0.22), BIRD(1.0, 5.4, -2.8, 1.0, face=1),
             POOP(0.35, 5.25, -2.75, lf(47), lf(50) - 2, -0.5), SEED(0.35, 4.95, -2.6, 0.35, pop=lf(50) - 2))],
  sfx=[snd("pop_b", 47), snd("drip", 50)])
S("glues", at(51), "macro", [], MACRO(0, 12, -6, 7),
  vfx=[props(BRANCHBAR(0, 10.6, -6.2, 9, 0.6),
             SEED(0, 12.0, -6, 1.6, stretch=(lf(54), lf(56) + 2), anim={"f0": 0, "f1": lf(54), "from": {"pos": [0, 4.5, 0]}, "to": {"pos": [0, 0, 0]}, "ease": "in"}),
             SPARKS(0, 11.3, -5.6, lf(56), 1.6, 8, GOO))],
  sfx=[snd("whoosh_quick", 0), snd("splash", 54, gain=-6), snd("pop_c", 56)])
# ================================================================ THING 3: HOST TREE (57-80)
S("thing3", at(57), "plaza", [], obj(3.2, 3.6, -4, dist=8, side=-1.2, h=4.6, whip=-6, push=0.2),
  vfx=[props(PEDS3(BIRD(-3.2, 3.1, -4, 0.7, face=1) + SEED(0, 3.3, -5, 0.9) + popped(OAK(3.2, -4, 0.38, snow=False), lf(59))))],
  sfx=[snd("transition", at=0), snd("bell_pop", 59)])
S("sprout", at(62), "macro", [], MACRO(0, 12.4, -6, 7),
  vfx=[props(BRANCHBAR(0, 10.8, -6.2, 9, 0.6), MISTLE(0, 11.9, -5.8, 0.6, grow=(lf(64), lf(66) + 4), berries=False, glow=0.3), SPARKS(0, 12.0, -5.6, lf(64), 1.2, 6, LEAF2))],
  sfx=[snd("pop_soft_in", 64)])
S("drill", at(67), "macro", [], MACRO(0, 11, -6, 9.5),
  vfx=[props(SECTION(0, 11, -6, drill=(0, lf(72) + 4)), SEED(0, 12.3, -5.4, 1.0, goo=False))],
  sfx=[snd("riser", 67, lead=0.4, gain=-8), snd("click", 69), snd("click", 71)])
S("drinks", at(73), "macro", [], MACRO(0, 12, -6, 9),
  vfx=[props(SECTION(0, 11, -6, water=(lf(77), lf(78) + 4)), SIPS(0, 11, -6, lf(75), lf(80)), MISTLE(0, 13.0, -5.6, 0.8, glow=0.3))],
  sfx=[snd("drip", 75), snd("drip", 78), snd("pop_soft", 79)])
S("years", at(80), "snow", [], obj(3.6, 6.4, -5.0, dist=9.0, side=1.6, h=6.6, push=0.12),
  vfx=[props(OAK(2.4, -5, 1.0, clumps=[MISTLE(3.6, 6.4, -5.0, 1.5, grow=(0, 18), glow=0.25), MISTLE(1.2, 7.4, -5.2, 0.9, grow=(4, 18))]))],
  sfx=[snd("clock_tick", 0), snd("clock_tick", 6)])
# ================================================================ TWIST: DWARF MISTLETOE (81-97)
S("no_bird", at(81), "plaza", [], obj(0, 3.4, -5, dist=6.5, side=-1.4, h=4.0, whip=-6, push=0.2),
  vfx=[props(PEDS3(BIRD(0, 3.1, -5, 0.9, face=1) + REDX(0, 3.2, -4.2, 0.8, pop=lf(85))))], sfx=[snd("transition", at=0), snd("pop_c", 85)])
S("dwarf", at(88), "macro", [], MACRO(-1, 12, -6, 7),
  vfx=[props(BRANCHBAR(0, 11.0, -6.4, 9, 0.45), [P("box", [-3 + k * 1.1, 11.6, -6.6], [0.08, 0.9, 0.08], "#2a6a3a", rotZ=35 + k * 7) for k in range(6)],
             DWARF(-1.6, 11.0, -6.0, 1.2), SHOTS(-1.6, 11.6, -6.0, lf(90) + 2, 5))],
  sfx=[snd("pop_c", 90, gain=2), snd("whoosh_quick", 91), snd("pop_b", 92)])
S("sixty", at(94), "macro", [], MACRO(0, 12, -6, 7.5),
  vfx=[props(DIAL(0, 12, -6.4, 0, 5, 3), SPARKS(0, 12, -5.6, 18, 2.3, 10, "#ffe6a0"))],
  sfx=[snd("riser", 94, lead=0.3, gain=-6), snd("bell_pop", 97)])
# ================================================================ CODA (98-109)
S("kiss", at(98), "xmas", [KIT(-0.8, 0.6, 15, "bigHappy", [(103, "smug")], [("handUpQuick", 102)], look=[0.03, 0.1])],
  med(-0.6, -0.2, side=1.8, dist=12.5, ty=5.0, h=5.0, push=0.12),
  vfx=[props(ARCH(-0.6, -0.8), MISTLE(-0.6, 6.6, -0.6, 0.6, glow=0.2), HEART(1.4, 4.6, 0.4, 0.7, pop=lf(100)), PINE(4.6, -4.0, 0.9))],
  sfx=[snd("transition", at=0), snd("pop_soft", 100)])
S("parasite", at(104), "xmas", [KIT(-1.4, 0.6, 20, "smug", [(108, "laugh")], [("reachForward", 106)], look=[0.03, 0.14])],
  close(-0.6, 0.6, side=1.4, dist=10.0, ty=5.6, h=5.2),
  vfx=[props(ARCH(-0.6, -0.8), MISTLE(-0.2, 6.6, -0.6, 0.75, glow=0.25), REDX(-0.2, 6.6, -0.1, 0.6, pop=lf(108)), SPARKS(-0.2, 6.6, -0.2, lf(108), 1.2, 8, RED))],
  sfx=[snd("pop_c", 109), snd("bell_pop", 110 if len(W) > 110 else 109)])

story = {"audio": "audio/mistletoe.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
