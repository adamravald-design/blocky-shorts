# ================================================================ CANDYCANE: extra scenes and assets
MACRO_SKY = {"top": "#1a0f2a", "horizon": "#3a2440", "gradientHeight": 0.55, "haze": "#4a2e48", "hazeHeight": 0.05, "cloudLight": "#5a3a5a", "cloudDark": "#1a1024", "cloudCover": 0.2, "cloudScale": 1.2, "cloudSeed": 4}
MACRO_N = {"sky": MACRO_SKY, "fog": {"color": "#2a1a30", "density": 0.006}, "post": NIGHT_POST,
           "lights": {"hemi": {"sky": "#d8b8c8", "ground": "#3a2a3a", "intensity": 1.6}, "key": {"color": "#fff0e0", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
XMAS_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"lit": 0.9, "z": -60, "wall": "#8a6a5a", "roof": "#eef2f8"}}
XMAS_SKY = {"top": "#0a1430", "horizon": "#2c3e70", "gradientHeight": 0.55, "haze": "#3a4c7a", "hazeHeight": 0.05, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3}
XMAS_N = {"sky": XMAS_SKY, "fog": {"color": "#2a3a62", "density": 0.006}, "post": NIGHT_POST,
          "lights": {"hemi": {"sky": "#a8b8e8", "ground": "#4a4660", "intensity": 1.7}, "key": {"color": "#ffe6c8", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
SCENES.update({
    "macro": dict(set="nightField", setParams={"houses": {"count": 0}}, look="NIGHT_EMBER", lookOverrides=MACRO_N, shadow={"focus": [0, 0, -4], "extent": 40}),
    "xmas":  dict(set="nightField", setParams=XMAS_G, look="NIGHT_EMBER", lookOverrides=XMAS_N, shadow={"focus": [0, 0, -4], "extent": 30}),
})
SUG = "#fbf8f0"; AMBER = "#f0a83a"; RED = "#e02a2a"; WHITE = "#fdfcf8"

def SUGAR(x, y, z, s=1.0, pop=None):
    """a little pyramid of sugar cubes"""
    it = []; c = 0.24 * s
    for L, n in enumerate((3, 2, 1)):
        for i in range(n):
            for j in range(n):
                off = (n - 1) / 2
                it.append(P("box", [x + (i - off) * c * 1.15, y + c / 2 + L * c, z + (j - off) * c * 1.15], [c, c, c], SUG, glow=0.15, rotY=(i * 17 + j * 29 + L * 11) % 40, noShadow=L > 0))
    return popped(it, pop)
def POT(x, y, z, hot=0.6, sink=None, pop_sugar=None):
    """a dark pot of golden syrup; sink=(f0, f1) the syrup level drops (water boiling off)"""
    syr = P("cyl", [x, y + 1.13, z], [0.82, 0.06], AMBER, glow=hot, flicker=0.15)
    if sink: syr["anim"] = {"f0": sink[0], "f1": sink[1], "from": {"glow": 0.3}, "to": {"glow": 1.3}, "ease": "linear"}; syr["color"] = "#e88a20"
    it = [P("cyl", [x, y + 0.55, z], [0.9, 1.1, 0.75], "#34343a", segments=18, metal=0.4, rough=0.5), syr,
          P("box", [x + 1.35, y + 0.95, z], [0.9, 0.12, 0.16], "#2a2a2a")]
    it += [P("cyl", [x + math.cos(k * 1.3) * 0.45, y + 1.17, z + math.sin(k * 1.3) * 0.45], [0.09, 0.04], "#ffe0a0", glow=0.8, flicker=0.9, noShadow=True) for k in range(5)]
    if pop_sugar is not None:
        it += [P("box", [x - 0.3 + k * 0.3, y + 1.26, z], [0.2, 0.2, 0.2], SUG, glow=0.2, rotY=k * 25, noShadow=True, show=[0, pop_sugar + 10],
                 anim={"f0": pop_sugar - 8 + k * 2, "f1": pop_sugar + k * 2, "from": {"pos": [0, 2.4, 0]}, "to": {"pos": [0, 0, 0]}, "ease": "in"}) for k in range(3)]
    return it
def STOVE(x, z):
    return [P("box", [x, 1.4, z], [3.2, 2.8, 2.4], "#e8e4dc"), P("box", [x, 2.83, z], [3.2, 0.06, 2.4], "#2a2a2e", metal=0.4),
            P("cyl", [x, 2.88, z], [0.85, 0.04], "#ff5a1a", glow=1.2, flicker=0.3), P("box", [x, 1.6, z + 1.21], [2.4, 1.4, 0.04], "#3a3a40", metal=0.3)]
def BOTTLE(x, y, z, s=1.0, pop=None):
    """clear bottle of corn syrup with a yellow label and red cap"""
    it = [P("cyl", [x, y + 0.9 * s, z], [0.42 * s, 1.8 * s], "#f8f0d0", opacity=0.55, rough=0.1, noShadow=True),
          P("cyl", [x, y + 0.75 * s, z], [0.36 * s, 1.45 * s], "#f4dc90", glow=0.35, opacity=0.85),
          P("cyl", [x, y + 0.85 * s, z], [0.44 * s, 0.6 * s], "#e8c83a", glow=0.15),
          P("box", [x, y + 0.85 * s, z + 0.43 * s], [0.4 * s, 0.1 * s, 0.02], RED),
          P("cyl", [x, y + 1.9 * s, z], [0.18 * s, 0.25 * s], RED)]
    return popped(it, pop)
def LATTICE(cx, cy, z, n=4, d=0.8, c=0.42, pop=None, glow=0.3):
    """sugar molecules lined up in a neat crystal grid"""
    it = [P("box", [cx + (i - (n - 1) / 2) * d, cy + (j - (n - 1) / 2) * d, z], [c, c, c], SUG, glow=glow, noShadow=True) for i in range(n) for j in range(n)]
    if pop is not None: it = [dict(t, pop=pop + (k % n) + k // n) for k, t in enumerate(it)]
    return it
def JUMBLE(cx, cy, z, n=18, r=2.0, c=0.42, seed=1, freeze=None, glow=0.3, color=SUG):
    """molecules in a random jumble; freeze=(f0, f1) they jitter in from further out and lock in place"""
    it = []
    for k in range(n):
        a = k * 2.399 + seed; rr = r * math.sqrt((k + 0.5) / n)
        p = P("box", [cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.9, z + ((k * 7) % 3 - 1) * 0.2], [c, c, c], color, glow=glow, rotZ=(k * 37 + seed * 11) % 90, rotX=(k * 23) % 60, noShadow=True)
        if freeze: p["anim"] = {"f0": freeze[0], "f1": freeze[1], "from": {"pos": [math.cos(k * 1.7) * 0.9, math.sin(k * 2.3) * 0.9, 0], "glow": 1.0}, "to": {"pos": [0, 0, 0], "glow": glow}, "ease": "out"}
        it.append(p)
    return it
def BLOCKERS(cx, cy, z, n=6, r=1.4, pop=None):
    """corn-syrup glucose: golden blobs wedging between the sugar"""
    it = [P("cyl", [cx + math.cos(k * 1.05 + 0.5) * r * (0.5 + 0.5 * (k % 2)), cy + math.sin(k * 1.05 + 0.5) * r * (0.5 + 0.5 * (k % 2)), z + 0.15], [0.3, 0.55], "#e8a020",
            segments=8, rotX=90, rotZ=k * 40, glow=0.6, noShadow=True) for k in range(n)]
    if pop is not None: it = [dict(t, pop=pop + k * 2) for k, t in enumerate(it)]
    return it
def REDX(x, y, z, s=1.0, pop=None):
    return popped([P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=45, glow=1.0, noShadow=True), P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=-45, glow=1.0, noShadow=True)], pop)
def SPARKS(x, y, z, f, r=1.2, n=6, c="#ffffff"):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], c, glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def SLAB(x, y, z): return [P("box", [x, y + 0.08, z], [4.2, 0.16, 2.2], "#9aa0aa", metal=0.6, rough=0.3)]
def SHEET(x, y, z, w=2.4, d=1.4, cool=None, glow=0.35):
    """a sheet of amber sugar glass; cool=(f0, f1) glow fades from hot to set"""
    sh = P("box", [x, y + 0.07, z], [w, 0.14, d], AMBER, glow=glow, opacity=0.8, rough=0.08, metal=0.1)
    if cool: sh["anim"] = {"f0": cool[0], "f1": cool[1], "from": {"glow": 1.3}, "to": {"glow": glow}}
    return [sh, P("box", [x - w * 0.15, y + 0.15, z + d * 0.1], [w * 0.4, 0.02, 0.06], "#ffffff", glow=0.9, rotY=-25, noShadow=True)]
def HALF(x, y, z, side, f, w=1.2):
    """one half of a snapped candy sheet; flies apart at f"""
    return [dict(t, anim={"f0": f, "f1": f + 8, "from": {"pos": [0, 0, 0]}, "to": {"pos": [side * 0.9, 0.5, 0]}, "ease": "out"})
            for t in [P("box", [x, y, z], [w, 0.14, 1.4], AMBER, glow=0.35, opacity=0.85, rough=0.08, rotZ=side * 8)]]
def ROPE(x, y, z, L=3.2, r=0.32, color=AMBER, glow=0.4, op=None, pull=None, pop=None):
    """horizontal candy rope; pull=f0 it stretches and folds back twice"""
    p = P("cyl", [x, y, z], [r, L], color, rotZ=90, glow=glow, segments=16, **({"opacity": op} if op else {}))
    if pull is not None: p["anim"] = {"f0": pull, "f1": pull + 26, "from": {"scale": [1.3, 0.75, 1.3]}, "to": {"scale": [0.85, 1.25, 0.85]}, "ease": "linear"}
    if pop is not None: p["pop"] = pop
    return [p]
def BUBBLES(x, y, z, L=3.0, r=0.25, n=24, f0=0, span=20):
    return [P("cyl", [x - L / 2 + (k * 0.618 % 1) * L, y + ((k * 0.37) % 1 - 0.5) * r * 1.4, z + ((k * 0.71) % 1 - 0.5) * r * 1.4 + 0.1], [0.07, 0.14], "#ffffff", segments=10, rotX=90, glow=0.9,
              pop=f0 + int(k * span / n), noShadow=True) for k in range(n)]
def STRIPES(x, y, z, L=3.0, r=0.34, n=7, f0=0, step=2):
    """red diagonal bands wrapping a horizontal rope, popping in left to right"""
    return [P("box", [x - L / 2 + (k + 0.5) * L / n, y, z], [0.16, r * 2.15, r * 2.15], RED, rotZ=30, glow=0.45, pop=f0 + k * step, noShadow=True) for k in range(n)]
def CANE(x, y, z, s=1.0, hook_pop=None, pop=None, glow=0.25, rotY=0):
    """striped candy cane standing upright: shaft of white/red bands + a hook of short arc segments"""
    r = 0.16 * s; L = 2.6 * s; n = 10; R = 0.5 * s
    it = [P("cyl", [x, y + (k + 0.5) * L / n, z], [r, L / n * 1.02], WHITE if k % 2 == 0 else RED, glow=glow, segments=14, rotY=rotY) for k in range(n)]
    m = 8
    for k in range(m):
        th = math.pi - (k + 0.5) * math.pi / m
        seg = P("cyl", [x + R + R * math.cos(th), y + L + R * math.sin(th), z], [r, R * math.pi / m * 1.12], WHITE if k % 2 == 0 else RED, glow=glow, segments=14, rotZ=math.degrees(th))
        if hook_pop is not None: seg["pop"] = hook_pop + k
        it.append(seg)
    return popped(it, pop) if pop is not None else it
def TREE(x, z, s=1.0, canes=(), lights=True):
    it = [P("cyl", [x, 0.6 * s, z], [0.35 * s, 1.2 * s], "#5a3a22")]
    for k, (yy, rr, hh) in enumerate(((1.4, 2.6, 2.6), (3.0, 2.0, 2.3), (4.4, 1.4, 2.0))):
        it.append(P("cyl", [x, (yy + hh / 2) * s, z], [0.0, hh * s, rr * s], ("#1f6a3a", "#237a42", "#2a8a4a")[k], segments=10, flat=True))
    it.append(P("box", [x, 6.6 * s, z], [0.5 * s, 0.5 * s, 0.12], "#ffd84a", glow=1.2, rotZ=45))
    if lights:
        it += [P("box", [x + math.cos(k * 1.9) * (2.2 - k * 0.11) * s, (1.8 + k * 0.28) * s, z + math.sin(k * 1.9) * (2.2 - k * 0.11) * s], [0.14, 0.14, 0.14],
                 ("#ffd84a", "#ff4a4a", "#4ad8ff")[k % 3], glow=1.3, flicker=0.4, noShadow=True) for k in range(16)]
    for c in canes: it += c
    return it
def PEDS3(items): return PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
FLAMEICON = lambda x, y, z, pop=None: popped([P("cyl", [x, y + 0.5, z], [0.0, 1.0, 0.45], "#ff7a1a", glow=1.3, segments=8, flicker=0.3, noShadow=True),
                                              P("cyl", [x, y + 0.35, z + 0.1], [0.0, 0.6, 0.25], "#ffd84a", glow=1.4, segments=8, noShadow=True)], pop)
def CLOCK(x, y, z, pop=None):
    return popped([P("cyl", [x, y, z], [0.75, 0.15], "#f4f2ec", rotX=90, segments=24), P("cyl", [x, y, z - 0.05], [0.85, 0.12], "#1f9e9a", rotX=90, segments=24),
                   P("box", [x, y + 0.22, z + 0.1], [0.08, 0.5, 0.04], "#2a2a2a"), P("box", [x + 0.18, y, z + 0.1], [0.4, 0.07, 0.04], "#2a2a2a", spin=0)], pop)
MAC = lambda x=0, y=12, z=-6, d=7: cam([x, y, z], [x, y - 1.0, z + d], push=0.1, fov=45)
B = (-0.5, -5.2)   # bench (top at y ~2.95)

# ================================================================ HOOK (0-6)
S("hook", at(0), "lab", [KIT(-3.2, -2.6, 35, "hollowShock", [(4, "neutralTalk"), (6, "bigHappy")], [("reachForward", 4)], look=[0.04, 0.03])],
  cam([-1.8, 3.9, -4.2], [4.6, 5.2, 6.4], push=0.18),
  vfx=[props(BENCH(*B), SUGAR(-1.6, 2.95, -5.0, 1.3, pop=lf(4)), popped(PANE(0.8, 4.3, -5.0, 1.8, 2.2, 0, tint="#f6c46a", glow=0.45), lf(6)),
             SPARKS(0.8, 4.3, -4.8, lf(6), 1.4, 8, "#ffe6a0"))],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 4), snd("bell_pop", 6)])
# ================================================================ 3 THINGS (7-10)
S("three", at(7), "plaza", [KIT(-3.0, 0.8, 25, "neutralTalk", [(9, "bigHappy")], [("handUpQuick", 9)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3([]))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 9)])
# ================================================================ THING 1: HEAT (11-26)
S("thing1", at(11), "plaza", [], obj(-3.2, 3.2, -4, dist=6, side=1.2, h=3.8, whip=6, push=0.2),
  vfx=[props(PEDS3(FLAMEICON(-3.2, 2.4, -4, pop=lf(13))))], sfx=[snd("whoosh_short", at=0), snd("bell_pop", 13)])
S("boil", at(14), "labHot", [KIT(-3.6, -2.4, 40, "neutralTalk", [(17, "bigHappy")], [("reachForward", 15)], look=[0.04, 0.03])],
  cam([-0.6, 3.8, -5.0], [5.6, 6.2, 3.6], push=0.18),
  vfx=[props(STOVE(-0.6, -5.2), POT(-0.6, 2.9, -5.2, 0.6, pop_sugar=lf(15)), [P("cyl", [1.6, 3.3, -4.6], [0.4, 0.8], "#5ab4ff", opacity=0.8, glow=0.3)]),
       STEAM([-0.6, 4.2, -5.2], 8, 0.7, "#ffffff", 0.4, 0.5, 3)], sfx=[snd("hiss", at=2, gain=-8), snd("pop_soft", 15), snd("splash", 17, gain=-8)])
S("thermo", at(19), "labHot", [], obj(0.6, 4.6, -5.0, dist=8.5, side=1.0, h=5.6, push=0.15),
  vfx=[props(STOVE(-0.6, -5.2), POT(-0.6, 2.9, -5.2, 0.8), THERMO(1.9, -4.6, 0.92, 0.6, rise=(0, lf(20) + 4))), STEAM([-0.6, 4.2, -5.2], 8, 0.7, "#ffffff", 0.4, 0.5, 3)],
  sfx=[snd("riser", 20, lead=0.6, gain=-8), snd("bell_pop", 20)])
S("boils_away", at(21), "labHot", [], obj(-0.6, 3.9, -5.2, dist=5.6, side=1.0, h=6.2, push=0.12),
  vfx=[props(STOVE(-0.6, -5.2), POT(-0.6, 2.9, -5.2, 0.9, sink=(0, lf(26) + 6))), STEAM([-0.6, 4.0, -5.2], 18, 1.0, "#ffffff", 0.5, 0.6, 5)],
  sfx=[snd("hiss", at=0, gain=-4)])
# ================================================================ THING 2: CORN SYRUP (27-44)
S("thing2", at(27), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(30, "bigHappy")], [("handUpQuick", 30)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2),
  vfx=[props(PEDS3([P("box", [-3.2, 2.7, -4], [0.6, 0.6, 0.6], SUG, glow=0.2)]))], sfx=[snd("transition", at=0), snd("pop_soft_in", 30)])
S("syrup", at(32), "plaza", [], obj(0, 3.3, -5, dist=5.4, side=-1.2, h=3.8, whip=6, push=0.2),
  vfx=[props(PEDS3(BOTTLE(0, 2.35, -5, 0.9, pop=0)))], sfx=[snd("whoosh_short", at=0), snd("bell_pop", 2)])
S("jams", at(34), "macro", [], MAC(0, 12, -6, 8.5),
  vfx=[props(JUMBLE(0, 12, -6, 14, 2.4, seed=2), BLOCKERS(0, 12, -6, 7, 2.0, pop=lf(35)))], sfx=[snd("pop_c", 35), snd("pop_b", 37), snd("pop_soft", 39)])
S("crystals", at(40), "macro", [], MAC(0, 12, -6, 8.5),
  vfx=[props(LATTICE(0, 12, -6.2, 4, 0.8, pop=0, glow=0.25), REDX(0, 12, -5.2, 1.2, pop=lf(44)))], sfx=[snd("click", 41), snd("click", 42), snd("pop_c", 44)])
# ================================================================ THING 3: SPEED (45-69)
S("thing3", at(45), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(47, "bigHappy")], [("handUpQuick", 47)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2),
  vfx=[props(PEDS3([P("box", [-3.2, 2.7, -4], [0.6, 0.6, 0.6], SUG, glow=0.2)] + BOTTLE(0, 2.35, -5, 0.6) + CLOCK(3.2, 3.4, -4, pop=lf(47))))],
  sfx=[snd("transition", at=0), snd("clock_tick", 47)])
S("cool_fast", at(48), "labCool", [KIT(-3.4, -2.4, 40, "neutralTalk", [(50, "bigHappy")], [("reachForward", 48)], look=[0.04, 0.03])],
  cam([-0.4, 3.4, -5.0], [5.0, 5.6, 3.0], push=0.18),
  vfx=[props(BENCH(*B), SLAB(-0.4, 2.95, -5.0), SHEET(-0.4, 3.11, -5.0, cool=(0, lf(52) + 6))), STEAM([-0.4, 3.4, -5.0], 10, 0.8, "#ffffff", 0.45, 1.0, 2.5)],
  sfx=[snd("hiss", at=1, gain=-4)])
S("jumble", at(52), "macro", [], MAC(0, 12, -6, 8.5),
  vfx=[props(JUMBLE(0, 12, -6, 22, 2.6, seed=5, freeze=(0, lf(57) + 2), color="#f6d08a"))], sfx=[snd("whoosh_quick", at=0), snd("click", 57)])
S("no_crystals", at(58), "macro", [], MAC(0, 12, -6, 7.5),
  vfx=[props(JUMBLE(0, 12, -6, 22, 2.6, seed=5, color="#f6d08a"), REDX(0, 12, -5.2, 0.9, pop=lf(58)))], sfx=[snd("pop_b", 58)])
S("window", at(62), "labCool", [],
  cam([-0.4, 4.2, -5.0], [4.6, 5.0, 4.6], push=0.15),
  vfx=[props(BENCH(*B), PANE(1.1, 4.2, -5.2, 1.6, 2.2, 0, glow=0.3), PANE(-1.2, 4.2, -5.2, 1.6, 2.2, 0, tint="#f6c46a", glow=0.4), SPARKS(-0.05, 4.2, -5.0, lf(64), 0.5, 4))],
  sfx=[snd("pop_soft", 64)])
S("snaps", at(66), "labCool", [], obj(-0.4, 3.4, -5.0, dist=6.6, side=0.8, h=5.4, push=0.1, shake=IMPACT(lf(69))),
  vfx=[props(BENCH(*B), SLAB(-0.4, 2.95, -5.0), HALF(-1.0, 3.18, -5.0, -1, lf(69)), HALF(0.2, 3.18, -5.0, 1, lf(69)), SPARKS(-0.4, 3.4, -4.8, lf(69), 0.8, 8, "#ffe6a0"))],
  sfx=[snd("pop_c", 69, gain=2), snd("click", 69)])
# ================================================================ PULL, WHITE, STRIPE, HOOK (70-89)
S("pull", at(70), "lab", [KIT(-2.6, -2.6, 50, "bigHappy", [(73, "laugh")], [("reachForward", 70), ("reachForward", 73)], look=[0.04, 0.03])],
  cam([-0.4, 3.9, -5.0], [5.4, 5.6, 3.6], push=0.15),
  vfx=[props(BENCH(*B), [P("box", [1.6, 4.4, -5.6], [0.2, 2.6, 0.2], "#8a8a92", metal=0.6), P("cyl", [1.6, 5.6, -5.2], [0.12, 0.8], "#8a8a92", rotX=90, metal=0.6)],
             ROPE(0.0, 4.6, -5.2, 3.2, 0.3, AMBER, 0.45, pull=0), ROPE(0.0, 4.0, -5.2, 3.2, 0.3, "#f6c070", 0.4, pull=8))],
  sfx=[snd("whoosh_short", 1), snd("whoosh_short", 73)])
S("bubbles", at(76), "macro", [], MAC(0, 12, -6, 6.5),
  vfx=[props(ROPE(0, 12, -6, 5.0, 0.9, AMBER, 0.45, op=0.7), BUBBLES(0, 12, -6, 4.4, 1.0, 30, 0, lf(79)),
             [dict(t, anim={"f0": lf(79), "f1": lf(81) + 4, "from": {"scale": [0.02, 0.02, 0.02]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}) for t in ROPE(0, 12, -6, 5.05, 0.92, "#ece6dc", 0.08)])],
  sfx=[snd("pop_soft", 77), snd("pop_soft", 79), snd("bell_pop", 81)])
S("stripe", at(82), "macro", [], MAC(0, 12, -6, 6.5),
  vfx=[props(ROPE(0, 12, -6, 5.0, 0.9, "#ece6dc", 0.05), STRIPES(0, 12, -6, 5.0, 0.92, 8, lf(85) - 4, 2))], sfx=[snd("whoosh_quick", 84), snd("pop_c", 85)])
S("bend", at(87), "macro", [], MAC(0.4, 12.4, -6, 7.0),
  vfx=[props(CANE(-0.3, 10.2, -6, 1.5, hook_pop=lf(89) - 6), SPARKS(1.2, 15.0, -5.8, lf(89) + 4, 1.0, 6, "#ffe6a0"))], sfx=[snd("whoosh_short", 88), snd("bell_pop", 89)])
# ================================================================ CODA (90-104)
S("tree", at(90), "xmas", [KIT(-2.6, 0.6, 30, "neutralTalk", [(96, "smug")], [("handUpQuick", 94)], look=[0.04, 0.05])],
  med(-0.2, -1.0, side=2.0, dist=12.5, ty=3.8, push=0.12),
  vfx=[props(TREE(1.4, -2.2, 1.0, canes=[CANE(1.0, 3.2, -0.3, 0.55, glow=0.5), CANE(2.6, 2.2, -1.0, 0.5, glow=0.5), CANE(0.2, 4.6, -1.4, 0.45, glow=0.5)])),
       EMBERS([0, 6, -2], 80, (14, 10, 8), 0.08)], sfx=[snd("transition", at=0), snd("bell_pop", 93)])
S("glass_eat", at(97), "xmas", [KIT(-0.8, 0.6, 15, "bigHappy", [(101, "laugh")], [("presentPlate", 99)], look=[0.03, 0.04])],
  close(-0.4, 0.6, side=1.4, dist=8.6),
  vfx=[props(CANE(1.5, 3.3, 1.2, 0.75, glow=0.6), SPARKS(1.9, 4.8, 1.4, lf(101), 0.9, 8, "#ffe6a0"), TREE(3.6, -3.0, 0.9))], sfx=[snd("pop_c", 101), snd("bell_pop", 104)])

story = {"audio": "audio/candycane.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
