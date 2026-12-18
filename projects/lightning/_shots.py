# ================================================================ LIGHTNING: extra scenes and assets
GREEN = {"ground": {"dark": "#2a3a22", "light": "#4a6a3a", "straw": "#6a8a4a", "strawCount": 700, "repeat": 40}, "houses": {"lit": 0.6, "z": -120}}
GREEN_DAY = {"ground": {"dark": "#4a6a2e", "light": "#7a9a4a", "straw": "#9ab060", "strawCount": 700, "repeat": 40}, "houses": {"lit": 0.0, "z": -120, "wall": "#c8b8a0", "roof": "#8a3a2a"}}
SCENES.update({
    "valley":  dict(set="nightField", setParams=GREEN, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -6], "extent": 50}),
    "vflash":  dict(set="nightField", setParams=GREEN, look="NIGHT_EMBER", lookOverrides=FLASH, shadow={"focus": [0, 0, -6], "extent": 50}),
    "vday":    dict(set="nightField", setParams=GREEN_DAY, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -6], "extent": 50}),
    "home":    dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -4], "extent": 26}),
})
HOME_DRESS = [P("box", [-2, 0.03, -3], [9, 0.06, 6], "#7a2e3a"), P("box", [-2, 0.045, -3], [7.6, 0.06, 4.6], "#b0485a"),
              P("box", [-2, 0.05, -3], [6.4, 0.06, 0.25], "#e8c87a"), P("box", [-2, 0.05, -4.2], [6.4, 0.06, 0.25], "#e8c87a"),
              P("box", [-10.5, 3.2, -10], [5, 6.4, 1.4], "#8a5a3a"), P("box", [-10.5, 4.3, -9.25], [4.6, 0.15, 0.2], "#5a3a26"),
              P("box", [-11.4, 4.9, -9.6], [0.5, 1.0, 0.8], "#3a6ab0"), P("box", [-10.7, 4.85, -9.6], [0.4, 0.9, 0.8], "#c84a3a"), P("box", [-10.1, 4.95, -9.6], [0.45, 1.1, 0.8], "#3a9a6a"),
              P("box", [3, 1.0, -9.4], [5, 2.0, 2.2], "#4a6a8a"), P("box", [3, 2.3, -10.2], [5, 2.6, 0.6], "#4a6a8a"), P("box", [1.2, 2.3, -8.7], [0.9, 0.7, 0.4], "#e8c87a", rotZ=10),
              P("cyl", [8.6, 1.6, -9], [0.12, 3.2], "#2a2a2a"), P("cyl", [8.6, 3.5, -9], [0.0, 0.9, 1.0], "#f4e4c4", glow=0.4), P("cyl", [8.6, 0.06, -9], [0.6, 0.12], "#2a2a2a")]
DRESS["home"] = HOME_DRESS
LAYER.update({"valley": ("rain_light", -6), "vflash": ("rain_heavy", -4)})

def ZIG(pts, z, w=1.0, show=None, color="#f2f6ff", halo="#8ab0ff", glow=3):
    it = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); ang = math.degrees(math.atan2(x1 - x0, y1 - y0))
        it += [P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z], [0.5 * w, L + 0.4 * w, 0.5 * w], color, rotZ=-ang, glow=glow, noShadow=True),
               P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z - 0.3 * w], [1.4 * w, L, 0.2 * w], halo, rotZ=-ang, glow=glow * 0.4, noShadow=True)]
    if show: it = [dict(i, show=list(show)) for i in it] + [dict(i, show=[show[1] + 3, show[1] + 7]) for i in it]
    return it
def BIGBOLT(x, z, top=34, show=None):
    main = [(x, top), (x + 2.4, top * 0.74), (x - 0.9, top * 0.52), (x + 1.8, top * 0.3), (x + 0.2, 0)]
    br = [(x - 0.9, top * 0.52), (x - 3.6, top * 0.38), (x - 4.6, top * 0.22)]; br2 = [(x + 1.8, top * 0.3), (x + 4.0, top * 0.18)]
    return ZIG(main, z, 1.0, show) + ZIG(br, z, 0.55, show) + ZIG(br2, z, 0.4, show)
def SPARK(x, y, z, s=0.25, show=None):
    pts = [(x, y + 1.0 * s), (x + 0.5 * s, y + 0.55 * s), (x - 0.3 * s, y + 0.3 * s), (x + 0.2 * s, y)]
    return ZIG(pts, z, 0.3 * s, show, "#ffffff", "#9ad0ff", 1.6)
def ICECUBE(x, y, z, s=0.6, pop=None):
    return popped([P("box", [x, y, z], [s, s, s], "#d8f0ff", opacity=0.82, rough=0.1, metal=0.1, glow=0.15, rotY=20, rotX=10),
                   P("box", [x - s * 0.15, y + s * 0.2, z + s * 0.51], [s * 0.4, s * 0.06, 0.02], "#ffffff", glow=1.0, rotY=20, rotZ=-25)], pop)
def SOCKS(x, z):
    def sock(x, z, rot, c, c2):
        r = math.radians(rot)
        return [P("box", [x, 0.12, z], [0.55, 0.22, 1.6], c, rotY=rot), P("box", [x + math.sin(r) * 0.55, 0.12, z + math.cos(r) * 0.55 + 0.25], [0.55, 0.22, 0.7], c, rotY=rot + 70),
                P("box", [x, 0.13, z - 0.3], [0.57, 0.22, 0.18], c2, rotY=rot), P("box", [x, 0.13, z - 0.65], [0.57, 0.22, 0.18], c2, rotY=rot)]
    return sock(x, z, 15, "#3a6ab0", "#f2f2f2") + sock(x + 1.1, z + 0.4, -20, "#3a6ab0", "#f2f2f2")
def DOOR(x, z):
    return [P("box", [x, 4.0, z], [3.6, 8.0, 0.3], "#8a5a3a"), P("box", [x, 8.15, z + 0.05], [4.2, 0.3, 0.4], "#6a4028"),
            P("box", [x - 1.95, 4.0, z + 0.05], [0.3, 8.0, 0.4], "#6a4028"), P("box", [x + 1.95, 4.0, z + 0.05], [0.3, 8.0, 0.4], "#6a4028"),
            P("box", [x, 5.6, z + 0.17], [2.6, 2.6, 0.05], "#7a4e30"), P("box", [x, 2.2, z + 0.17], [2.6, 2.6, 0.05], "#7a4e30"),
            P("cyl", [x + 1.3, 3.9, z + 0.3], [0.32, 0.36], "#e8c040", rotX=90, metal=0.8, rough=0.25), P("cyl", [x + 1.3, 3.9, z + 0.2], [0.2, 0.25], "#c8a030", rotX=90, metal=0.8)]
def MOUNTAIN(x, z, h=14, r=12):
    return [P("cyl", [x, h / 2, z], [0.4, h, r], "#6a6a74", segments=7, flat=True), P("cyl", [x, h * 0.86, z], [0.38, h * 0.28, r * 0.3], "#f4f6fa", segments=7, flat=True),
            P("cyl", [x + r * 0.7, h * 0.3, z + 2], [0.3, h * 0.6, r * 0.5], "#5a5a64", segments=6, flat=True), P("cyl", [x - r * 0.8, h * 0.25, z - 1], [0.3, h * 0.5, r * 0.45], "#62626c", segments=6, flat=True)]
def ICEBITS(cx, cy, cz, n=60, box=(16, 10, 10), rise=None, seed=1, size=0.22):
    it = []
    for k in range(n):
        x = cx + ((k * 7.31 + seed) % box[0]) - box[0] / 2; y = cy + ((k * 3.71 + seed * 2) % box[1]) - box[1] / 2; z = cz + ((k * 5.13 + seed) % box[2]) - box[2] / 2
        p = P("cyl", [x, y, z], [size, size * 1.8, size], ("#e8f6ff", "#cfeaff", "#ffffff")[k % 3], segments=6, flat=True, glow=0.35, rotX=k * 37, rotZ=k * 23, noShadow=True, spin=2 + k % 5)
        if rise: p["anim"] = {"f0": rise[0], "f1": rise[1], "from": {"pos": [0, 0, 0]}, "to": {"pos": [((k % 5) - 2) * 0.4, rise[2] * (0.6 + (k % 4) * 0.15), 0]}, "ease": "linear"}
        it.append(p)
    return it
def HAIL(x, y, z, r=0.6, **kw): return P("cyl", [x, y, z], [r * 0.8, r * 1.6, r * 0.8], "#e4eaf0", segments=8, flat=True, rough=0.7, **kw)
def CRYSTAL(x, y, z, r=0.35, **kw): return P("cyl", [x, y, z], [r, r * 2.4, r], "#dff4ff", segments=6, flat=True, glow=0.4, opacity=0.9, rough=0.15, **kw)
def COLLIDE(x, y, z, f_hit, gap=3.0, approach=10):
    """a crystal and a hail pellet fly together and hit on f_hit, with a little spark"""
    a = {"f0": f_hit - approach, "f1": f_hit, "ease": "in"}
    return [CRYSTAL(x, y, z, anim={**a, "from": {"pos": [-gap, 0.8, 0]}, "to": {"pos": [-0.45, 0, 0]}}),
            HAIL(x, y, z, anim={**a, "from": {"pos": [gap, -0.8, 0]}, "to": {"pos": [0.55, 0, 0]}})] + \
           [P("box", [x + dx, y + dy, z + 0.3], [0.12, 0.12, 0.12], "#fff2a0", glow=3, pop=f_hit, show=[f_hit, f_hit + 8], noShadow=True) for dx, dy in ((0, 0.6), (0.4, -0.3), (-0.4, -0.2), (0.1, 0.9))]
def SIGN(x, y, z, plus=True, pop=None, s=1.0):
    c = "#e8403a" if plus else "#3a7ae8"
    it = [P("box", [x, y, z], [1.0 * s, 0.26 * s, 0.2], c, glow=1.2, noShadow=True)]
    if plus: it.append(P("box", [x, y, z], [0.26 * s, 1.0 * s, 0.2], c, glow=1.2, noShadow=True))
    return popped(it, pop)
def CLOUDSLAB(x, y, z, w=14, h=10):
    return [P("box", [x, y, z], [w, h, 3], "#9aa4b8", opacity=0.35, rough=1, noShadow=True), P("box", [x, y + h / 2, z], [w + 1, 0.4, 3.2], "#c8d0e0", opacity=0.5, noShadow=True),
            P("box", [x, y - h / 2, z], [w + 1, 0.4, 3.2], "#5a6478", opacity=0.6, noShadow=True)]
def BATTERY(x, y, z, fill=None):
    bar = P("box", [x, y - 2.4, z + 1.62], [2.2, 4.8, 0.1], "#5ae86a", glow=1.2, anchor="bottom")
    if fill: bar["anim"] = {"f0": fill[0], "f1": fill[1], "from": {"scale": [1, 0.05, 1]}, "to": {"scale": [1, 1, 1]}}
    return [P("cyl", [x, y, z], [1.6, 6.0], "#2a2a30", segments=24, metal=0.4, rough=0.4), P("cyl", [x, y + 1.8, z], [1.62, 2.2], "#e8b83a", segments=24, metal=0.3),
            P("cyl", [x, y + 3.25, z], [0.55, 0.5], "#c8c8c8", metal=0.7, rough=0.3), P("box", [x, y - 0.2, z + 1.58], [2.6, 5.4, 0.08], "#1a1a1e"), bar] + \
           SIGN(x, y + 1.8, z + 1.7, True, s=0.8) + SIGN(x, y - 3.6, z + 1.0, False, s=0.6)
def SUN(x, y, z, r=6, pop=None): return popped([P("cyl", [x, y, z], [r, 0.4], "#ffb02a", rotX=90, glow=2.0, segments=32, noShadow=True),
                                               P("cyl", [x, y, z - 0.3], [r * 1.35, 0.3], "#ff7a1a", rotX=90, glow=0.8, opacity=0.5, segments=32, noShadow=True)], pop)
def SUNS(x, y, z, f0, n=5, gap=2.6):
    return [dict(i, pop=f0 + k * 3) for k in range(n) for i in SUN(x + (k - (n - 1) / 2) * gap, y, z, 0.85)]
def ARROWS(x, z, n=5, f0=0, f1=60, h=6):
    it = []
    for k in range(n):
        ax = x + (k - (n - 1) / 2) * 2.2; a = {"f0": f0, "f1": f1, "from": {"pos": [0, -2 - (k % 2) * 1.5, 0]}, "to": {"pos": [0, 4 + (k % 2) * 1.5, 0]}, "ease": "linear"}
        it += [P("box", [ax, 3 + h / 2, z], [0.35, h, 0.35], "#8ad0ff", glow=0.9, opacity=0.85, anim=a, noShadow=True),
               P("cyl", [ax, 3 + h + 0.6, z], [0.0, 1.2, 0.8], "#8ad0ff", segments=4, glow=0.9, opacity=0.85, anim=a, noShadow=True)]
    return it
def POSTS(x0, z0, x1, z1, f0, step=4):
    it = []
    for k in range(3):
        t = (k + 1) / 4; x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
        it += popped([P("cyl", [x, 1.6, z], [0.14, 3.2], "#f4f2ec"), P("box", [x + 0.6, 2.9, z], [1.2, 0.7, 0.06], "#1f9e9a"), P("box", [x + 0.6, 2.9, z + 0.04], [0.5, 0.12, 0.02], "#ffffff")],
                     f0 + k * step)
    return it
def TINYCLOUD(x, z, appear): return {"type": "cloud", "pos": [x, 7.6, z], "size": 1.6, "dark": 0.55, "rain": 0.5, "appear": appear}
def PEDS3(items):
    return PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items

# ================================================================ COLD OPEN (0-10)
S("strike_open", at(0), "vflash", [KIT(5.2, -1.0, -20, "deadpan", [(2, "deadpan")])],
  cam([0, 9, -16], [6.5, 4.6, 16], push=0.12, shake=IMPACT(2)), vfx=[CLOUD([-2, 30, -18], 18, 0.95, 0.8), props(BIGBOLT(-2, -18, 30, show=(1, 16)), ICECUBE(6.9, 5.4, -0.4, 0.7)),
  RAIN([0, 10, -10], 250, (36, 22, 14))], sfx=[snd("thunder", at=1, gain=2)], sound="hit", motionBlur="off")
S("sun", at(2), "vday", [], cam([0, 12, -30], [2, 3, 6], push=0.15, fov=50),
  vfx=[props(SUN(-5, 16, -32, 5, pop=lf(5) - 6), BIGBOLT(6, -30, 24, show=(0, lf(6))))], sfx=[snd("bell_pop", 5)])
S("ice", at(6), "vday", [KIT(-0.6, 0, 15, "neutralTalk", [(10, "smug")], look=[0.04, 0.03])],
  close(0, 0, side=1.4), vfx=[props(ICECUBE(1.5, 5.2, 0.6, 0.8, pop=lf(10)))], sfx=[snd("pop_c", 10)])
# ================================================================ 3 THINGS, SOCKS (11-44)
S("three", at(11), "plaza", [KIT(-3.0, 0.8, 25, "neutralTalk", [(17, "bigHappy")], [("handUpQuick", 17)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3([]))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 17)])
S("socks_first", at(19), "home", [KIT(-3.0, -2.4, 30, "smug", [(21, "neutralTalk")], look=[0.03, 0.05])],
  cam([-2.0, 3.0, -3.0], [6.5, 4.8, 6.0], push=0.2), vfx=[props(SOCKS(0.5, -1.5))], sfx=[snd("transition", at=0), snd("pop_soft", 21)])
S("rub", at(23), "home", [KIT(-5.5, -3.2, None, "bigHappy", [(29, "laugh")], [("walk", -100)], to=[-1.0, -2.6])],
  track([-4.0, 3.2, -3.0], [2.0, 4.4, 7.0], [3.8, 0, 0.5]), vfx=[props(DOOR(3.6, -7.0))], sfx=[snd("whoosh_short", 25), snd("whoosh_short", 28)])
S("knob", at(30), "home", [KIT(1.6, -4.4, 40, "neutralTalk", [(33, "nervous")], [("reachForward", 30)])],
  cam([2.6, 4.2, -5.6], [5.8, 4.8, 3.6], push=0.15), vfx=[props(DOOR(3.6, -7.0))], sfx=[snd("riser", 34, lead=1.0, gain=-4)])
S("zap", at(34), "home", [], obj(4.6, 3.9, -6.6, dist=5.2, side=0.8, h=4.4, push=0.05, shake=IMPACT(0)),
  vfx=[props(DOOR(3.6, -7.0), SPARK(4.3, 3.5, -6.3, 1.4, show=(0, 16)))], sfx=[snd("click", 34), snd("pop_c", 34)], sound="hit", motionBlur="off")
S("like_lightning", at(35), "home", [KIT(1.6, -4.4, 20, "hollowShock", [(38, "smug")])], close(1.6, -4.4, side=1.4), sfx=[snd("pop_soft", 38)])
S("small", at(41), "home", [KIT(1.6, -4.4, 15, "deadpan", [(44, "deadpan")], [("handUpQuick", 42)])], close(1.6, -4.4, side=-1.2, dist=7.8),
  vfx=[props(SPARK(2.6, 5.0, -3.9, 0.35, show=(lf(43), lf(43) + 5)))], sfx=[snd("pop_soft_in", 43)])
# ================================================================ THING 1: THE CLOUD (45-60)
S("thing1", at(45), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(53, "bigHappy")], [("handUpQuick", 53)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2), vfx=[props(PEDS3([])), {"type": "cloud", "pos": [-3.2, 4.6, -4], "size": 1.4, "dark": 0.7, "rain": 0.0, "appear": lf(53)}],
  sfx=[snd("transition", at=0), snd("pop_b", 53)])
S("everest", at(54), "valley", [], cam([0, 18, -60], [8, 4, 14], push=0.1, rise=6, fov=55),
  vfx=[props(MOUNTAIN(-8, -60, 30, 24)), CLOUD([6, 44, -66], 40, 0.95, 0.5), RAIN([0, 10, -16], 120, (36, 22, 12))], sfx=[snd("whoosh_air", at=0), snd("thunder", 59, gain=-10)])
# ================================================================ THING 2: ICE (61-72)
S("thing2", at(61), "plaza", [], obj(0, 3.2, -5, dist=6, side=-1.2, h=3.6, whip=6, push=0.2),
  vfx=[props(PEDS3(popped([CRYSTAL(-0.4, 2.9, -5, 0.3), CRYSTAL(0.3, 2.85, -4.8, 0.25, rotZ=25), CRYSTAL(0.1, 3.1, -5.3, 0.33, rotZ=-15), HAIL(0.6, 2.7, -5.4, 0.4)], lf(64))))],
  sfx=[snd("whoosh_short", at=0), snd("bell_pop", 64)])
S("inside", at(65), "valley", [], cam([0, 30, -20], [2, 22, 2], push=0.2, rise=4, fov=55),
  vfx=[props(ICEBITS(0, 30, -20, 120, (30, 18, 18), seed=3)), CLOUD([0, 30, -45], 40, 0.85, 0.0)], sfx=[snd("loading_anim", 65, gain=-6)])
# ================================================================ THING 3: UPDRAFT (73-88)
S("thing3", at(73), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(75, "bigHappy")], [("handUpQuick", 75)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3(ARROWS(3.2, -4, 1, lf(75), lf(81), 1.2)))], sfx=[snd("transition", at=0), snd("pop_soft_in", 75)])
S("updraft", at(76), "valley", [], cam([0, 9, -10], [3, 2.5, 14], push=0.1, rise=5, fov=52),
  vfx=[props(ARROWS(0, -10, 5, 0, lf(81) + 10)), STEAM([0, 2, -10], 18, 2.5, "#c8d0e0", 0.35, 6, 20), CLOUD([0, 30, -14], 24, 0.9, 0.2)], sfx=[snd("whoosh_air", at=0), snd("riser_burst", 81, lead=2.31, gain=-4)])
S("throws", at(81), "valley", [], cam([0, 22, -16], [3, 18, 4], push=0.15, fov=55),
  vfx=[props(ICEBITS(0, 18, -16, 90, (26, 14, 14), rise=(0, lf(86), 9), seed=5)), CLOUD([0, 30, -40], 40, 0.85, 0.0)], sfx=[snd("whoosh_short", 82)])
for k, w in enumerate((86, 87, 88)):
    S(f"bump{k + 1}", at(w), "valley", [], cam([0, 20, -14], [1.5 - 3 * (k % 2), 20.5 + k, -6], push=0.08, shake=IMPACT(lf(w) + 4)),
      vfx=[props(COLLIDE(0, 20, -14, 4, 3.2), ICEBITS(0, 20, -20, 30, (20, 10, 6), seed=7 + k)), CLOUD([0, 30, -40], 40, 0.85, 0.0)],
      sfx=[snd(("pop_c", "pop_b", "bell_pop")[k], at=4)])
# ================================================================ CHARGE (89-116)
S("charge", at(89), "valley", [], cam([0, 20, -14], [0.5, 20.6, -7], push=0.08),
  vfx=[props(COLLIDE(0, 20, -14, 6, 3.0), COLLIDE(-2.5, 18.8, -16, 18, 2.8), COLLIDE(2.4, 21.2, -17, 30, 2.6)), CLOUD([0, 30, -40], 40, 0.85, 0.0)],
  sfx=[snd("pop_soft", at=6), snd("pop_soft", at=18), snd("pop_soft", at=30)])
SLAB = lambda: [P("box", [0, 20, -16], [30, 22, 1], "#2a3244", rough=1, noShadow=True), P("box", [0, 25.6, -15.4], [16, 0.12, 0.1], "#8a96b0", glow=0.3, noShadow=True), P("box", [0, 14.4, -15.4], [16, 0.12, 0.1], "#8a96b0", glow=0.3, noShadow=True)]
S("top", at(96), "valley", [], cam([0, 20, -12], [0, 20, 6], push=0.1, fov=55),
  vfx=[props(SLAB(), [CRYSTAL(-5 + k * 1.7, 16.5, -11.5, 0.3, anim={"f0": 0, "f1": lf(102) + 6, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, 8 - (k % 3) * 0.6, 0]}}) for k in range(7)],
              [i for k in range(4) for i in SIGN(-4.5 + k * 3, 24.8, -10.2, True, lf(102) + k * 2, 0.8)])], sfx=[snd("loading_soft", 97, gain=-6), snd("pop_c", 102)])
S("bottom", at(103), "valley", [], cam([0, 20, -12], [0, 20, 6], push=0.1, fov=55),
  vfx=[props(SLAB(),
              [i for k in range(4) for i in SIGN(-4.5 + k * 3, 24.8, -10.2, True, None, 0.8)],
              [HAIL(-5 + k * 2.0, 22.5, -11.5, 0.5, anim={"f0": 0, "f1": lf(109) + 6, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -7.2 + (k % 2) * 0.5, 0]}, "ease": "in"}) for k in range(6)],
              [i for k in range(4) for i in SIGN(-4.5 + k * 3, 15.2, -10.2, False, lf(109) + k * 2, 0.8)])], sfx=[snd("pop_b", 109)])
S("battery", at(110), "vday", [KIT(-1.8, 1.5, 25, "smug", [(116, "bigHappy")])], cam([0.0, 4.2, -3], [1.0, 5.0, 14], push=0.15),
  vfx=[props(BATTERY(1.9, 3.1, -3, fill=(lf(112), lf(117))))], sfx=[snd("loading_anim", 112, gain=-4), snd("bell_pop", 116)])
# ================================================================ BUILD-UP AND STRIKE (117-148)
GROUND_PLUS = lambda f0: [i for k in range(6) for i in SIGN(-10 + k * 4, 0.6, -14 + (k % 2) * 2, True, None if f0 is None else f0 + k * 2, 1.2)]
CLOUD_MINUS = lambda: [i for k in range(6) for i in SIGN(-10 + k * 4, 17, -16, False, None, 1.4)]
S("pull", at(117), "valley", [], cam([0, 9, -16], [6, 3.2, 14], push=0.15, fov=52),
  vfx=[CLOUD([0, 26, -18], 26, 0.95, 0.3), props(CLOUD_MINUS(), GROUND_PLUS(lf(121)))], sfx=[snd("riser_fear", 130, lead=5.0, gain=-3), snd("pop_soft", 121)])
S("harder", at(126), "valley", [KIT(0, 0, 10, "nervous", [(126, "worried")])], close(0, 0, side=1.2, shake=[{"f0": 0, "f1": 30, "ampDeg": [0.25, 0.35], "mode": "random"}]),
  vfx=[CLOUD([0, 30, -40], 26, 0.95, 0.3)], sfx=[snd("thunder", 126, gain=-14)])
S("and_harder", at(127), "valley", [], cam([0, 9, -16], [6, 3.2, 14], push=0.25, shake=RUMBLE(0, 40)),
  vfx=[CLOUD([0, 26, -18], 26, 0.95, 0.4), props(CLOUD_MINUS(), GROUND_PLUS(None), [P("box", [-6 + k * 3, 1.5 + (k % 3), -14], [0.1, 0.1, 0.1], "#fff2a0", glow=3, flicker=1.0, noShadow=True) for k in range(5)])])
S("then", at(129), "valley", [KIT(0, 0, 0, "hollowShock", [(129, "hollowShock")])], close(0, 0, side=0.6, dist=7.6), vfx=[CLOUD([0, 30, -40], 26, 0.95, 0.4)])
S("crack", at(130), "vflash", [], cam([-1, 12, -18], [8, 3.4, 16], push=0.1, fov=52, shake=IMPACT(1) + RUMBLE(8, 30)),
  vfx=[CLOUD([-2, 30, -18], 24, 0.95, 0.8), props(BIGBOLT(-2, -18, 30, show=(1, 18)), CLOUD_MINUS()), EMBERS([-2, 1.5, -18], 220, (6, 3, 6), 0.2), RAIN([0, 10, -10], 500, (36, 22, 14))],
  sfx=[snd("thunder", at=1, gain=5)], sound="hit", motionBlur="off")
S("30000", at(131), "vflash", [], cam([4, 9, -10], [5.5, 8.2, -1], push=0.12, shake=IMPACT(lf(138))),
  vfx=[props(THERMO(4, -10, 0.98, 1.2, rise=(lf(135), lf(138)), level0=0.05), BIGBOLT(-4, -18, 30, show=(lf(138) - 2, lf(138) + 4)))],
  sfx=[snd("riser", 138, lead=1.84), snd("camera_shutter", 139)], motionBlur="off")
S("five_suns", at(140), "vday", [KIT(-0.9, 4, 15, "neutralTalk", [(148, "hollowShock")], look=[0.04, -0.04])], cam([0.5, 7.5, -10], [0.5, 6.0, 13], push=0.12, fov=52),
  vfx=[props(SUNS(0.5, 11.5, -12, lf(140), 5, 2.9))], sfx=[snd("pop_c", 140), snd("pop_b", 141), snd("pop_soft", 142), snd("pop_c", 143), snd("bell_pop", 148)])
# ================================================================ THUNDER (149-157)
S("explodes", at(149), "vflash", [], cam([-2, 6, -18], [6, 4, 10], push=0.25, shake=IMPACT(lf(155)) + RUMBLE(lf(155) + 4, 26)),
  vfx=[props(BIGBOLT(-2, -18, 30, show=(0, 10))), STEAM([-2, 4, -18], 30, 4.0, "#e8ecf4", 0.4, 7, 6), EMBERS([-2, 3, -18], 260, (12, 6, 12), 0.18)],
  sfx=[snd("whoosh_air", 152), snd("thunder", 155, gain=3)])
S("thunder", at(156), "valley", [KIT(0, 0, 10, "scream", [(157, "hollowShock")], [("armsUp", 156)])], close(0, 0, side=1.4, shake=IMPACT(0)), vfx=[RAIN([0, 9, -10], 400, (16, 14, 8))],
  sfx=[snd("pop_c", 157)])
# ================================================================ THE WEIRD PART (158-181)
S("weird", at(158), "valley", [KIT(0, 0, 0, "smug", [(161, "smug")])], close(0, 0, side=1.4), vfx=[CLOUD([-10, 28, -60], 18, 0.9, 0.5)],
  sfx=[snd("transition", at=0), snd("riser", 163, lead=1.84, gain=-6)])
S("count", at(163), "valley", [],
  cam([-14, 7, -90], [4, 4.2, 14], push=0.1, fov=50), vfx=[CLOUD([-14, 32, -92], 24, 0.95, 0.6), props(BIGBOLT(-14, -92, 32, show=(lf(168), lf(168) + 6)))],
  sfx=[snd("clock_tick", 165, gain=-4), snd("thunder", 171, gain=-4)])
S("divide", at(172), "vday", [KIT(0, 6, 180, "neutralTalk", [(179, "bigHappy")], talk=None)], cam([0, 3, -40], [2, 9, 20], to=[4, 20, 34], fov=52),
  vfx=[props(POSTS(0, 4, 0, -60, lf(174), 6), BIGBOLT(0, -62, 22, show=(0, 5))), CLOUD([0, 26, -64], 18, 0.9, 0.4)],
  sfx=[snd("click", 174), snd("pop_soft", 176), snd("pop_soft", 178), snd("bell_pop", 179)])
# ================================================================ CODA (182-197)
S("socks_again", at(182), "home", [KIT(1.6, -4.4, 40, "neutralTalk", [(187, "hollowShock")], [("reachForward", 186)])],
  cam([2.6, 4.2, -5.6], [5.8, 4.8, 3.6], push=0.15), vfx=[props(DOOR(3.6, -7.0), SOCKS(-0.5, -2.5), SPARK(4.5, 3.6, -6.2, 1.2, show=(lf(187), lf(187) + 12)))],
  sfx=[snd("transition", at=0), snd("click", 187)])
S("dont_panic", at(189), "home", [KIT(1.6, -4.4, 15, "deadpan", [(190, "deadpan")])], close(1.6, -4.4, side=1.0), sfx=[snd("pop_soft", 190)])
S("tiny_storm", at(191), "home", [KIT(-1.0, -2.6, 20, "smug", [(195, "bigHappy")], look=[0, -0.05])], cam([-1.0, 5.2, -2.6], [1.4, 5.6, 10.0], push=0.12),
  vfx=[TINYCLOUD(-1.0, -2.6, lf(193)), props(SOCKS(1.0, -1.0), SPARK(-1.0, 6.6, -2.2, 0.5, show=(lf(196), lf(196) + 6)))],
  sfx=[snd("pop_b", 193), snd("bell_pop", 196), snd("camera_shutter", 197)])

story = {"audio": "audio/lightning.wav", "names": ["Everest"], "sfx": ["ZAP", "CRACK"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
