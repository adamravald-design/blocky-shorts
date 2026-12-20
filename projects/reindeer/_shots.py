# ==== reindeer: why reindeer eyes turn gold -> blue in the Arctic winter (tapetum lucidum)
# ---------------------------------------------------------------- looks: polar-night twilight, summer golden hour, dark macro
ARC_SKY = {"top": "#0a1634", "horizon": "#b8708a", "gradientHeight": 0.5, "haze": "#7a6a9a", "hazeHeight": 0.07, "cloudLight": "#5a5a8a", "cloudDark": "#141c3a", "cloudCover": 0.25, "cloudScale": 1.3, "cloudSeed": 6}
ARC_L = {"sky": ARC_SKY, "fog": {"color": "#3a3e6a", "density": 0.005}, "post": {**NIGHT_POST, "bloom": {"strength": 0.5, "radius": 0.8, "threshold": 0.85}},
         "lights": {"hemi": {"sky": "#b0c0f0", "ground": "#5a5a78", "intensity": 1.9}, "key": {"color": "#ffc8d0", "intensity": 2.4, "from": [-0.7, 0.3, -0.6], "shadow": True}}}
SNOW_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"count": 0}}
MAC_SKY = {"top": "#070b18", "horizon": "#141c34", "gradientHeight": 0.55, "haze": "#1a2440", "hazeHeight": 0.05, "cloudLight": "#2a3458", "cloudDark": "#070b18", "cloudCover": 0.1, "cloudScale": 1.2, "cloudSeed": 4}
MAC_L = {"sky": MAC_SKY, "fog": {"color": "#0e1428", "density": 0.004}, "post": NIGHT_POST,
         "lights": {"hemi": {"sky": "#d8e0f8", "ground": "#3a3a4a", "intensity": 1.8}, "key": {"color": "#fff4e8", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
SCENES.update({
    "arctic": dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=ARC_L, shadow={"focus": [0, 0, -4], "extent": 50}),
    "macro":  dict(set="nightField", setParams={"houses": {"count": 0}}, look="NIGHT_EMBER", lookOverrides=MAC_L, shadow={"focus": [0, 0, -4], "extent": 40}),
})
GOLD = "#ffc23a"; BLUE = "#3aa8ff"; FUR = "#8e6a4a"; FUR_D = "#56402e"; CREAM = "#ece2d0"; ANTLER = "#d8c8a8"; RED = "#e02a2a"

def STICK(p0, p1, r, color, **kw):
    """a cylinder from p0 to p1 (any direction)"""
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]; L = math.sqrt(dx * dx + dy * dy + dz * dz)
    th = -math.degrees(math.asin(dx / L)); ph = math.degrees(math.atan2(dz, dy))
    return P("cyl", [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2], [r, L, r], color, rotZ=th, rotX=ph, segments=8, **kw)
def EYES(hx, hy, hz, s, eye, switch, glow):
    """eyeshine on both sides of the head: gold, blue, or gold switching to blue at local frame `switch`"""
    it = []
    for zz in (-0.33, 0.33):
        p = [hx, hy, hz + zz * s]; sz = [0.2 * s, 0.2 * s, 0.05 * s]
        if switch is None: it.append(P("box", p, sz, GOLD if eye == "gold" else BLUE, glow=glow, noShadow=True))
        else: it += [P("box", p, sz, GOLD, glow=glow, show=[0, switch], noShadow=True), P("box", p, sz, BLUE, glow=glow, show=[switch, 9999], noShadow=True)]
    return it
def REINDEER(x, z, s=1.0, face=1, eye="blue", switch=None, glow=1.4, nose="#2a1e18", snow=True, walk=None):
    """blocky reindeer, head toward +x (face=1) or -x; glowing eyeshine; antlers"""
    f = face
    X = lambda lx: x + lx * s * f
    it = [P("box", [X(0), 2.6 * s, z], [3.0 * s, 1.5 * s, 1.3 * s], FUR),
          P("box", [X(0.1), 2.0 * s, z], [2.4 * s, 0.35 * s, 1.1 * s], CREAM),
          P("box", [X(-1.45), 2.75 * s, z], [0.25 * s, 1.1 * s, 1.1 * s], "#f4ece0"),
          P("box", [X(-1.6), 3.15 * s, z], [0.25 * s, 0.3 * s, 0.3 * s], "#f4ece0"),
          P("box", [X(1.55), 3.75 * s, z], [0.7 * s, 1.5 * s, 0.7 * s], FUR, rotZ=-30 * f),
          P("box", [X(1.35), 3.2 * s, z], [0.75 * s, 0.8 * s, 0.8 * s], CREAM, rotZ=-30 * f),
          P("box", [X(2.05), 4.4 * s, z], [0.95 * s, 0.65 * s, 0.62 * s], FUR),
          P("box", [X(2.65), 4.2 * s, z], [0.6 * s, 0.45 * s, 0.5 * s], "#8a6a4e"),
          P("box", [X(2.97), 4.25 * s, z], [0.12 * s, 0.24 * s, 0.32 * s], nose, glow=1.5 if nose == RED else 0, noShadow=nose == RED)]
    for zz in (-0.36, 0.36): it.append(P("box", [X(1.7), 4.78 * s, z + zz * s], [0.32 * s, 0.14 * s, 0.14 * s], FUR_D, rotX=20 if zz > 0 else -20))
    for lx in (-1.15, -0.7, 0.75, 1.15):
        zz = -0.42 if lx in (-1.15, 0.75) else 0.42
        it += [P("box", [X(lx), 0.95 * s, z + zz * s], [0.28 * s, 1.9 * s, 0.28 * s], FUR_D), P("box", [X(lx), 0.1 * s, z + zz * s], [0.34 * s, 0.2 * s, 0.36 * s], "#1e1612")]
    hx, hy = 1.85, 4.75
    for side in (-1, 1):
        b0 = (X(hx - 0.1), hy * s, z + side * 0.2 * s); b1 = (X(hx - 0.65), 6.0 * s, z + side * 0.75 * s); b2 = (X(hx + 0.15), 6.95 * s, z + side * 0.95 * s)
        t0 = (X(hx - 0.45), 5.55 * s, z + side * 0.58 * s); t1 = (X(hx + 0.35), 6.1 * s, z + side * 0.65 * s)
        u0 = (X(hx - 0.25), 5.1 * s, z + side * 0.35 * s); u1 = (X(hx + 0.4), 5.25 * s, z + side * 0.35 * s)
        v0 = (X(hx - 0.6), 6.55 * s, z + side * 0.85 * s); v1 = (X(hx - 1.1), 7.2 * s, z + side * 0.95 * s)
        it += [STICK(b0, b1, 0.08 * s, ANTLER), STICK(b1, b2, 0.07 * s, ANTLER), STICK(t0, t1, 0.06 * s, ANTLER), STICK(u0, u1, 0.06 * s, ANTLER), STICK(v0, v1, 0.055 * s, ANTLER)]
    it += EYES(X(2.2), 4.55 * s, z, s, eye, switch, glow)
    if snow: it.append(P("box", [X(0), 3.37 * s, z], [2.6 * s, 0.06 * s, 1.1 * s], "#f4f8fc", noShadow=True))
    if walk: it = [dict(t, anim=dict(walk)) for t in it]
    return it
def PINE(x, z, s=1.0):
    it = [P("cyl", [x, 0.8 * s, z], [0.3 * s, 1.6 * s], "#5a3a22", tex="bark")]
    for k, (yy, rr, hh) in enumerate(((1.4, 2.2, 2.4), (2.8, 1.7, 2.1), (4.0, 1.2, 1.8))):
        it += [P("cyl", [x, (yy + hh / 2) * s, z], [0.0, hh * s, rr * s], ("#1f4a3a", "#235a42", "#2a6a4a")[k], segments=8, flat=True),
               P("cyl", [x, (yy + hh * 0.78) * s, z], [0.0, hh * 0.3 * s, rr * 0.4 * s], "#f4f8fc", segments=8, flat=True, noShadow=True)]
    return it
def MOUNTAIN(x, z, h=14, r=12):
    return [P("cyl", [x, h / 2, z], [0.4, h, r], "#5a5a78", segments=7, flat=True), P("cyl", [x, h * 0.8, z], [0.38, h * 0.42, r * 0.42], "#eef2fa", segments=7, flat=True),
            P("cyl", [x + r * 0.7, h * 0.3, z + 2], [0.3, h * 0.6, r * 0.5], "#4e4e6a", segments=6, flat=True), P("cyl", [x - r * 0.8, h * 0.25, z - 1], [0.3, h * 0.5, r * 0.45], "#525270", segments=6, flat=True)]
def AURORA(z=-130, y=50, n=48, x0=-80, x1=80):
    it = []
    for k in range(n):
        xx = x0 + (x1 - x0) * k / (n - 1)
        it.append(P("box", [xx, y + math.sin(k * 0.55) * 5, z + math.cos(k * 0.4) * 10], [(x1 - x0) / n * 2.2, 14 + 4 * math.sin(k * 0.9), 0.5], ("#4affb0", "#5ae0ff")[k % 5 == 0], glow=0.9, opacity=0.12, flicker=0.15, noShadow=True))
    return it
def SPARKS(x, y, z, f, r=1.2, n=6, c="#ffffff"):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], c, glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def REDX(x, y, z, s=1.0, pop=None):
    return popped([P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=45, glow=1.0, noShadow=True), P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=-45, glow=1.0, noShadow=True)], pop)
def BEAM(p0, p1, f0, f1, c="#fff6c8", w=0.16, glow=1.4):
    """a light ray from p0 to p1 (in the x-y plane) that is visible from f0 to f1 and grows from p0"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy)
    return P("box", [p0[0], p0[1], p0[2]], [L, w, w], c, glow=glow, rotZ=math.degrees(math.atan2(dy, dx)), show=[f0, f1], noShadow=True, anchor="left",
             anim={"f0": f0, "f1": f0 + 6, "from": {"scale": [0.02, 1, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"})
def EYESEC(x, y, z, R=3.0, switch=None, colour="gold", squeeze=None, glow=0.9):
    """cut-away of an eyeball, pupil/lens on the left (-x); the tapetum is a glowing arc at the back (right).
    switch = local frame where the gold tapetum turns blue; squeeze = (f0, f1) the arc gets pressed thinner"""
    it = [P("cyl", [x, y, z - 0.3], [R, 0.4, R], "#e8e2d6", rotX=90, segments=36),
          P("cyl", [x, y, z - 0.05], [R * 0.9, 0.3, R * 0.9], "#1a2238", rotX=90, segments=36),
          P("cyl", [x - R * 0.93, y, z - 0.4], [R * 0.42, 0.4, R * 0.42], "#bfe6f4", rotX=90, segments=24, opacity=0.5),
          P("cyl", [x - R * 0.8, y, z + 0.15], [R * 0.26, 0.3, R * 0.26], "#cfeefa", rotX=90, segments=20, opacity=0.8, glow=0.3),
          P("box", [x - R * 0.88, y + R * 0.33, z + 0.12], [0.18, R * 0.3, 0.2], "#4a3626"), P("box", [x - R * 0.88, y - R * 0.33, z + 0.12], [0.18, R * 0.3, 0.2], "#4a3626")]
    for k in range(13):
        a = math.radians(-66 + k * 11)
        for c, sh in ((GOLD, [0, switch if switch is not None else 9999]), (BLUE, [switch, 9999])) if colour == "gold" else ((BLUE, [0, 9999]),):
            if sh[0] is None: continue
            seg = P("box", [x + math.cos(a) * R * 0.82, y + math.sin(a) * R * 0.82, z + 0.15], [0.32, R * 0.2, 0.12], c, rotZ=math.degrees(a), glow=glow, show=sh, noShadow=True)
            if squeeze: seg["anim"] = {"f0": squeeze[0], "f1": squeeze[1], "from": {"scale": [1, 1, 1]}, "to": {"scale": [0.45, 1, 1]}, "ease": "inOut"}
            it.append(seg)
        it.append(P("box", [x + math.cos(a) * R * 0.74, y + math.sin(a) * R * 0.74, z + 0.13], [0.12, R * 0.2, 0.1], "#d87a7a", rotZ=math.degrees(a), noShadow=True))
    return it
def PRESS(x, y, z, R, f0, f1):
    """red arrows pushing in on the eye from top, bottom and back"""
    it = []
    for a in (90, -90, 0, 45, -45):
        ra = math.radians(a); ox, oy = math.cos(ra), math.sin(ra)
        it.append(P("cyl", [x + ox * (R + 1.6), y + oy * (R + 1.6), z + 0.3], [0.0, 0.9, 0.55], RED, segments=3, rotZ=a + 90, glow=0.9, noShadow=True,
                    anim={"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-ox * 0.9, -oy * 0.9, 0]}, "ease": "inOut"}))
    return it
def FIBRES(x, y, z, f_pack, f_blue, n=5, gap=1.25, tight=0.62):
    """collagen fibres seen end-on: a grid of rods that pack closer, then switch gold -> blue"""
    it = []
    c = (n - 1) / 2
    for i in range(n):
        for j in range(n):
            ox, oy = (i - c) * gap, (j - c) * gap
            a = {"f0": f_pack, "f1": f_pack + 14, "from": {"pos": [0, 0, 0]}, "to": {"pos": [ox * (tight - 1), oy * (tight - 1), 0]}, "ease": "inOut"}
            it += [P("cyl", [x + ox, y + oy, z], [0.42, 1.2, 0.42], GOLD, rotX=90, segments=14, glow=0.8, show=[0, f_blue], anim=a, noShadow=True),
                   P("cyl", [x + ox, y + oy, z], [0.42, 1.2, 0.42], BLUE, rotX=90, segments=14, glow=1.0, show=[f_blue, 9999], anim=a, noShadow=True)]
    return it
def DIAL(x, y, z, f0, steps=5, step=3):
    """pressure gauge: dark dial, red zone, needle that clicks up to the red"""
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
def MIRROR(x, y, z, s=1.0, pop=None, tint="#dfe8f2"):
    return popped([P("box", [x, y, z], [1.5 * s, 1.9 * s, 0.14 * s], "#8a6a3a", tex="wood"), P("box", [x, y, z + 0.08 * s], [1.2 * s, 1.6 * s, 0.04], tint, glow=0.7, rough=0.05, noShadow=True),
                   P("box", [x - 0.3 * s, y + 0.3 * s, z + 0.11 * s], [0.12 * s, 0.9 * s, 0.02], "#ffffff", glow=1.2, rotZ=-25, noShadow=True),
                   P("box", [x, y - 1.05 * s, z], [0.9 * s, 0.2 * s, 0.6 * s], "#6a4a2a")], pop)
def LAMP(x, y, z, s=1.0, pop=None, c="#fff2c0"):
    return popped([P("cyl", [x, y, z], [0.45 * s, 0.6 * s, 0.45 * s], c, glow=1.5, segments=14, noShadow=True), P("cyl", [x, y - 0.42 * s, z], [0.5 * s, 0.24 * s], "#3a3a44"),
                   P("cyl", [x, y + 0.42 * s, z], [0.3 * s, 0.22 * s], "#3a3a44")], pop)
def METER(x, z, f0, n=10, step=2, h=0.7):
    """a tall light-sensitivity bar: segments light up one after another, the top ones blue"""
    it = [P("box", [x, n * h / 2 + 0.6, z], [1.7, n * h + 0.6, 0.6], "#20243a"), P("box", [x, 0.3, z], [2.4, 0.6, 1.2], "#3a3e52")]
    for k in range(n):
        c = BLUE if k >= n - 3 else ("#ffd25a" if k < 4 else "#bfe8ff")
        it += [P("box", [x, 0.9 + k * h + h / 2, z + 0.32], [1.3, h * 0.72, 0.1], "#363a50", noShadow=True),
               P("box", [x, 0.9 + k * h + h / 2, z + 0.36], [1.3, h * 0.72, 0.1], c, glow=1.3, pop=f0 + k * step, show=[f0 + k * step, 9999], noShadow=True)]
    return it
BACK = [P("box", [0, 12, -8], [120, 70, 0.5], "#0c1428", noShadow=True), P("box", [0, 0.05, -6], [120, 0.1, 40], "#0e1630", noShadow=True)]
PEDS3 = lambda items: PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
SNOWGROUND = [GROUND("sand", "#eef3fa", color2="#d4deec", tile=7)]
SNOWBITS = SCATTER([-30, -40, 30, 14], 1800, ("pebble", "pebble", "grass", "stick"), (0.15, 0.45), seed=7, avoid=[(0, 0, 2.0), (3, -2, 3.0)],
                   colors={"pebble": ["#f4f8fc", "#dfe8f4", "#c8d2e2", "#6a6a7a"], "grass": ["#b8a878", "#a89868"], "stick": ["#5a4a3a"]})
WORLD = (SNOWGROUND + PINE(-12, -16, 1.3) + PINE(-16, -26, 1.6) + PINE(13, -20, 1.4) + PINE(18, -32, 1.7) + PINE(-24, -40, 1.8) + PINE(9, -10, 0.9)
         + ROCKS(0, -24, 14, (40, 26), 3) + MOUNTAIN(-20, -110, 34, 30) + MOUNTAIN(26, -130, 44, 34) + AURORA())
HERD = (REINDEER(-6, -14, 0.7, 1, snow=True) + REINDEER(-2, -19, 0.65, -1) + REINDEER(4.5, -16, 0.72, -1) + REINDEER(8, -22, 0.6, 1)
        + REINDEER(-9, -24, 0.6, 1) + REINDEER(1, -27, 0.55, 1))
MOT = lambda c, n=200, box=(26, 10, 26): {**MOTES(c, n, box), "hot": "#ffffff", "cool": "#dfe8ff"}   # falling-snow sparkle
SUMMER = (TREE(-12, -16, 1.3) + TREE(-16, -28, 1.5) + TREE(14, -22, 1.4) + TREE(19, -36, 1.6) + FENCE(-18, 18, -8)
          + ROCKS(0, -26, 14, (40, 26), 3))
SUMBITS = SCATTER([-30, -40, 30, 14], 1800, ("grass", "grass", "flower", "pebble"), (0.2, 0.55), seed=5, avoid=[(0, 0, 2.0)])
SUMHERD = REINDEER(-7, -16, 0.7, 1, eye="gold", snow=False) + REINDEER(6, -20, 0.65, -1, eye="gold", snow=False)

# ================================================================ HOOK (0-7): question + the eyes switch gold -> blue
S("hook", at(0), "arctic", [],
  crane([1.4, 4.3, -2], start=(8.5, 1.4, 11), end=(5.2, 4.9, 4.4), fov=WIDE),
  vfx=[props(WORLD, HERD, REINDEER(-0.5, -2, 1.1, 1, switch=lf(5), glow=1.6), SPARKS(1.9, 5.0, -1.2, lf(5), 0.8, 6, BLUE)), SNOWBITS, MOT([0, 4, -4])],
  sfx=[snd("whoosh_air", at=0), snd("bell_pop", 5)])
# ================================================================ ARCTIC NIGHT (8-15): the sun sinks, polar night
S("night", at(8), "arctic", [],
  reveal([0, 7, -80], frm=(2.0, 2.6, 34), to=(2.0, 2.8, 24)),
  vfx=[props(WORLD, HERD, [P("cyl", [0, 10, -80], [6.0, 0.4, 6.0], "#ffb070", rotX=90, segments=28, glow=1.8, noShadow=True,
                             anim={"f0": 0, "f1": lf(15) + 10, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -14, 0]}, "ease": "inOut"})]), SNOWBITS, MOT([0, 4, 0], 200, (20, 10, 40))],
  sfx=[snd("riser", 13, lead=0.3, gain=-10)])
# ================================================================ 3 THINGS (16-20)
S("three", at(16), "arctic", [KIT(-3.6, 1.0, 25, "neutralTalk", [(19, "bigHappy")], [("handUpQuick", 19)])],
  wide(-1.2, -2.4, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2),
  vfx=[props(PEDS3([]), WORLD), SNOWBITS, MOT([0, 4, -2])], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 19)])
# ================================================================ THING 1: A MIRROR (21-39)
S("thing1", at(21), "arctic", [], obj(-3.2, 3.6, -4, dist=8.0, side=1.4, h=4.6, whip=6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.9, pop=lf(22))), WORLD, SPARKS(-3.2, 3.7, -3.6, lf(24), 1.3, 6, "#e8f2ff")), MOT([-3, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("whoosh_short", at=0), snd("bell_pop", 24)])
S("tapetum", at(25), "macro", [],
  path([((-2.5, 12.6, 12.5), (0.0, 12, -6)), ((0.6, 12.2, 10.0), (0.3, 12, -6))], NORMAL, ease="easeInOutSine"),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, glow=0.2), [dict(t, pop=lf(34), glow=1.2) for t in EYESEC(0, 12, -6, 3.2)[6:] if t["color"] == GOLD], SPARKS(2.6, 12, -5.6, lf(34), 1.6, 8, GOLD))],
  sfx=[snd("transition", at=0), snd("bell_pop", 34)])
S("summer", at(35), "gfield", [],
  orbit([0, 3.8, -2], 9.5, 4.6, -30, 15, fov=NORMAL),
  vfx=[props(SUMMER, SUMHERD, REINDEER(-1.2, -2, 1.1, 1, eye="gold", glow=1.6, snow=False), SPARKS(1.4, 5.0, -1.3, lf(39), 0.9, 6, GOLD)), SUMBITS, MOTES([0, 4, -4], 260, (24, 10, 24))],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 39)])
# ================================================================ THING 2: PRESSURE (40-58)
S("thing2", at(40), "arctic", [], obj(0, 3.8, -5, dist=8.0, side=-1.2, h=4.6, whip=-6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.8) + popped(DIAL(0, 4.3, -5, lf(42), 5, 3), lf(41))), WORLD), MOT([0, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("transition", at=0), snd("click", 42), snd("click", 44)])
S("squeeze", at(43), "macro", [],
  cam([0.3, 12, -6], [0.6, 12.4, 11.0], push=0.12, fov=45),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, squeeze=(lf(47), lf(50) + 4)), PRESS(0, 12, -6, 3.2, lf(47), lf(50) + 4))],
  sfx=[snd("riser", 45, lead=0.3, gain=-8), snd("pop_b", 50)])
S("fibres", at(51), "macro", [],
  cam([0, 12, -6], [0.4, 12.4, 7.5], push=0.18, fov=45, shake=IMPACT(0) and [{"f0": lf(58), "f1": lf(58) + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]),
  vfx=[props(BACK, FIBRES(0, 12, -6, lf(53), lf(58)), SPARKS(0, 12, -5.4, lf(58), 3.4, 10, BLUE))],
  sfx=[snd("whoosh_quick", 53), snd("bell_pop", 58)])
# ================================================================ THING 3: EVERY SCRAP OF LIGHT (59-74)
S("thing3", at(59), "arctic", [], obj(3.2, 3.6, -4, dist=8.0, side=-1.4, h=4.6, whip=6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.8) + DIAL(0, 4.3, -5, -100, 5, 3) + LAMP(3.2, 3.2, -4, 1.0, pop=lf(60))), WORLD,
       SPARKS(3.2, 3.3, -3.6, lf(62), 1.2, 8, "#fff2c0")), MOT([3, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("transition", at=0), snd("pop_soft_in", 61)])
S("bounce", at(65), "macro", [],
  cam([-1.5, 12, -6], [-1.2, 12.4, 10.5], push=0.1, fov=45),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, colour="blue", glow=1.1),
             [BEAM((-9, 12.6, -5.6), (2.55, 12.6, -5.6), lf(68), 9999, "#fff2c0", 0.18),
              BEAM((2.55, 12.6, -5.55), (-9, 11.2, -5.55), lf(68) + 7, 9999, "#7ac8ff", 0.18),
              BEAM((-9, 11.4, -5.6), (2.6, 11.6, -5.6), lf(71), 9999, "#fff2c0", 0.12),
              BEAM((2.6, 11.6, -5.55), (-9, 10.6, -5.55), lf(71) + 6, 9999, "#7ac8ff", 0.12)],
             SPARKS(2.6, 12.4, -5.4, lf(68) + 6, 0.8, 6, BLUE))],
  sfx=[snd("whoosh_quick", 68), snd("pop_soft", 71)])
# ================================================================ RESULT: 1,000x (75-83)
S("result", at(75), "arctic", [],
  path([((-7.5, 3.0, 9.0), (0.5, 3.6, -8)), ((-4.5, 3.6, 6.0), (0.5, 3.6, -8))], WIDE, ease="easeInOutSine"),
  vfx=[props(WORLD, HERD, REINDEER(1.5, -4, 1.0, -1, glow=1.6)), SNOWBITS, MOT([0, 4, -4])],
  sfx=[snd("whoosh_air", at=0)])
S("thousand", at(80), "arctic", [KIT(-1.9, 0.4, 30, "hollowShock", [(83, "bigHappy")], talk=None)],
  cam([0.2, 4.4, -2], [1.2, 4.2, 10.5], push=0.12, fov=47, shake=[{"f0": lf(83), "f1": lf(83) + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]),
  vfx=[props(METER(1.8, -3, 0, 10, 2), WORLD, SPARKS(1.8, 7.9, -2.6, lf(83), 1.6, 10, BLUE)), MOT([0, 4, -3], 140, (14, 8, 14))],
  sfx=[snd("riser", 80, lead=0.2, gain=-6), snd("bell_pop", 83)])
# ================================================================ THE PRICE: BLURRY (84-87)
S("blurry", at(84), "arctic", [],
  DOF(path([((-1.0, 4.4, 7.0), (1.0, 4.2, -6)), ((-0.2, 4.4, 6.0), (1.0, 4.2, -6))], NORMAL, ease="easeOutSine"), 0.05, at=(0, 4.4, 4.6), maxblur=0.05),
  vfx=[props(WORLD, HERD, REINDEER(2.0, -6, 0.9, -1, glow=1.5)), SNOWBITS, MOT([0, 4, -2], 160)],
  sfx=[snd("whoosh_short", at=0), snd("pop_soft", 86)])
# ================================================================ CODA (88-99): forget the red nose -> blue eyes
S("rednose", at(88), "arctic", [],
  DOF(cam([2.6, 4.4, -2], [5.6, 4.6, 4.4], push=0.15, fov=40), 0.02),
  vfx=[props(WORLD, REINDEER(0, -2, 1.0, 1, nose=RED, glow=1.4), REDX(2.97, 4.25, -1.4, 0.5, pop=lf(92)), SPARKS(2.97, 4.25, -1.3, lf(92), 0.8, 6, RED)), MOT([0, 4, -2], 160)],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 92)])
S("superpower", at(93), "arctic", [KIT(-3.4, 1.2, 30, "smug", [(96, "bigHappy")], [("handUpQuick", 95)], look=[0.03, 0.12])],
  orbit([0.6, 4.4, -2], 10.5, 5.0, 25, -10, fov=NORMAL),
  vfx=[props(WORLD, HERD, REINDEER(-0.4, -2, 1.1, 1, glow=1.6), SPARKS(2.0, 5.0, -1.2, lf(96), 1.0, 8, BLUE)), SNOWBITS, MOT([0, 4, -2])],
  sfx=[snd("bell_pop", 96)])
S("blue_eyes", at(97), "arctic", [],
  DOF(cam([2.2, 5.0, -2], [4.8, 5.3, 5.2], push=0.18, fov=40), 0.025),
  vfx=[props(WORLD, HERD, REINDEER(-0.4, -2, 1.1, 1, glow=1.6), SPARKS(2.0, 5.0, -1.2, lf(98), 0.9, 8, BLUE)), MOT([0, 4, -2], 160)],
  sfx=[snd("pop_c", 98), snd("bell_pop", 99)])

story = {"audio": "audio/reindeer.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
