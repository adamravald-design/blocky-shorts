# ==== camp: "If you count one friend too many, don't say it out loud." Scary, about 60 s (script OK by the owner 2026-12-23). STILLS STAGE: word times are placeholders until the voice is recorded.
# World: a ring of giant pines at night, one fire. Colour script: orange firelight against blue-black; accent = marshmallow white.
# Clues for a second watch: ONE tent, ONE backpack, ONE mug; the four friends never blink, and in the photo their sticks hang in the air.
SCENES["camp"] = dict(set="nightField", setParams={"ground": {"dark": "#3a3024", "light": "#54452f", "straw": "#6a5638", "strawCount": 500, "repeat": 60}, "houses": {"count": 0}, "groundY": 0}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 1], "extent": 20})
_N = dict(sky={"top": "#050a1c", "horizon": "#14264a", "haze": "#1a2e52", "cloudLight": "#1c2a4c", "cloudDark": "#070d1e", "cloudCover": 0.0}, fog={"color": "#0a1428", "density": 0.015}, env={"intensity": 0.18, "sun": {"color": "#8aa8e0", "gain": 1.0}})
D = PREMIUM("camp", "inside", post={"exposure": 1.48, "grade": {"saturation": 1.06}}, lights={"hemi": {"sky": "#4a64a8", "ground": "#2a1c14", "intensity": 0.85}, "key": {"color": "#8aa8f0", "intensity": 0.9, "from": [-0.5, 0.7, -0.35], "shadow": True}}, **_N)
SCENES["campdark"] = SCENES["camp"]
DK = PREMIUM("campdark", "inside", post={"exposure": 1.5, "grade": {"saturation": 1.0}}, lights={"hemi": {"sky": "#3a5490", "ground": "#10121c", "intensity": 0.55}, "key": {"color": "#7a9cf0", "intensity": 1.1, "from": [-0.4, 0.6, -0.7], "shadow": True}}, **_N)
import random as _r
BARK, BARK2 = "#5a4030", "#48342a"
def TRUNK(x, z, r=0.8, h=34, seed=1):
    """a giant pine from the ground up past the top of the frame: bark, roots, broken branches"""
    q = _r.Random(seed); it = [P("cyl", [x, h / 2, z], [r * 0.62, h, r], (BARK, BARK2)[seed % 2], tex={"kind": "bark", "tile": 4}, segments=18, rotZ=q.uniform(-1.6, 1.6))]
    for k in range(5): a = k * 1.257 + q.random(); it.append(P("cyl", [x + math.cos(a) * r * 1.05, 0.35, z + math.sin(a) * r * 1.05], [r * 0.1, 1.5, r * 0.42], BARK2, rotZ=math.degrees(math.cos(a)) * 0.75, rotX=-math.degrees(math.sin(a)) * 0.75, tex={"kind": "bark", "tile": 2}, noCollide=True))
    for k in range(4): y = q.uniform(7, 19); a = q.uniform(0, 6.28); L = q.uniform(1.4, 3.4); it.append(LIMB([x + math.cos(a) * r * 0.6, y, z + math.sin(a) * r * 0.6], [x + math.cos(a) * (r + L), y + q.uniform(-0.5, 0.9), z + math.sin(a) * (r + L)], 0.16, BARK2))
    return it
def LIMB(a, b, t, c="#7a5636", **kw):
    """a straight stick or bone from point a to point b, t thick"""
    d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in d))
    return P("box", [round((a[i] + b[i]) / 2, 3) for i in range(3)], [t, t, round(L, 3)], c, rotY=math.degrees(math.atan2(d[0], d[2])), rotX=-math.degrees(math.asin(d[1] / L)), order="YXZ", noCollide=True, **kw)
def TENT(x, z, yaw=0, c="#e8803a", c2="#c8602a", lit=True):
    """an orange A-frame tent, flap open, a lamp glowing inside"""
    q = _rot(x, z, yaw); W_, H_, L_ = 2.9, 4.9, 6.4; a = math.degrees(math.atan2(W_, H_)); sl = math.hypot(W_, H_)
    at_ = lambda lx, y, lz: [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)]; K_ = dict(rotY=yaw, order="YXZ")
    it = [P("box", at_(s * W_ / 2, H_ / 2, 0), [0.14, sl + 0.3, L_], c if s < 0 else c2, rotZ=s * a, tex={"kind": "fabric", "tile": 3, "strength": 0.8}, **K_) for s in (-1, 1)]
    it += [P("panel", at_(0, 0, -L_ / 2 + 0.2), [0.1], c2, pts=[[-W_, 0], [W_, 0], [0, H_]], **K_), P("panel", at_(0, 0.02, L_ / 2 - 0.9), [0.06], "#ffb45a" if lit else "#1a1210", pts=[[-W_ + 0.3, 0], [W_ - 0.3, 0], [0, H_ - 0.5]], glow=0.55 if lit else 0, noShadow=True, **K_)]
    it += [P("panel", at_(0, 0, L_ / 2 - 0.15), [0.12], c, pts=[[s * W_, 0], [s * 0.95, 0], [s * 0.28, H_ * 0.62], [0, H_]], **K_) for s in (-1, 1)]
    it += [P("cyl", at_(0, H_ + 0.05, 0), [0.09, L_ + 0.8], "#d8d8d0", rotX=90, **K_)] + [P("cyl", at_(0, H_ / 2, s * (L_ / 2 + 0.05)), [0.08, H_], "#d8d8d0") for s in (-1, 1)]
    return it + [LIMB(at_(0, H_, s * (L_ / 2 + 0.3)), at_(0, 0.1, s * (L_ / 2 + 3.2)), 0.05, "#e8e0c8") for s in (-1, 1)]
def BACKPACK(x, z, yaw=0, c="#2f8a8a"):
    q = _rot(x, z, yaw); B = lambda lx, y, lz, s, col, **kw: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], s, col, rotY=yaw, **kw)
    return [B(0, 1.2, 0, [1.7, 2.3, 1.0], c, tex={"kind": "fabric", "tile": 2}), B(0, 0.85, 0.6, [1.2, 1.0, 0.45], "#246c6e"), B(0, 2.4, 0, [1.8, 0.35, 1.1], "#246c6e"), P("cyl", [x, 2.85, z], [0.36, 2.2], "#e8b84a", rotZ=90, rotY=yaw, order="YXZ"), B(-0.5, 1.6, 0.52, [0.16, 1.7, 0.08], "#f0e0b8"), B(0.5, 1.6, 0.52, [0.16, 1.7, 0.08], "#f0e0b8")]
def SEATLOG(x, z, yaw, L=3.3, r=0.58):
    q = _rot(x, z, yaw); it = [P("cyl", [x, r, z], [r, L, r], "#6a4a32", rotZ=90, rotY=yaw, order="YXZ", tex={"kind": "bark", "tile": 2}, noCollide=True)]
    for s in (-1, 1): e = q(s * (L / 2 + 0.02), 0); it += [P("cyl", [round(e[0], 3), r, round(e[1], 3)], [r * 0.94, 0.06], "#d8b080", rotZ=90, rotY=yaw, order="YXZ", noCollide=True), P("cyl", [round(e[0], 3), r, round(e[1], 3)], [r * 0.5, 0.09], "#b88a58", rotZ=90, rotY=yaw, order="YXZ", noCollide=True)]
    return it
SEATS = {"mia": (-4.5, -0.5, 58), "leo": (-2.45, -4.6, 16), "zoe": (2.45, -4.6, -16), "max": (4.5, -0.5, -58), "kit": (0.0, 5.0, 180)}
def STICK(who, tip=None, y=2.35, seat=None):
    """a marshmallow stick from the seated right hand to the fire"""
    x, z, yaw = seat or SEATS[who]; q = _rot(x, z, yaw); h = q(-1.45, 1.8); hand = [h[0], 2.17, h[1]]; d = math.hypot(*h) or 1; tip = tip or [h[0] / d * 1.05, y, h[1] / d * 1.05]
    u = [tip[i] - hand[i] for i in range(3)]; back = [hand[i] - u[i] * 0.18 for i in range(3)]; end = [tip[i] + u[i] * 0.02 for i in range(3)]; L = math.sqrt(sum(v * v for v in u)); yw = math.degrees(math.atan2(u[0], u[2]))
    return [LIMB(back, end, 0.1, "#a87848"), P("box", tip, [0.44, 0.44, 0.52], "#fff6e8", rotY=yw, rough=0.6, glow=0.12, noCollide=True), P("box", [tip[0], tip[1] - 0.17, tip[2]], [0.46, 0.14, 0.54], "#d89a58", rotY=yw, noCollide=True)]
def FIRE(on=True, light=62, size=3.0, sparks=90):
    ring = [i for i in CAMPFIRE(0, 0, pot=False) if not (i["shape"] == "cyl" and i["pos"][1] == 0.25)] + [P("ball", [math.cos(k * 0.571) * 1.62, 0.16, math.sin(k * 0.571) * 1.62], [0.42 + 0.06 * (k % 3), 0.34 + 0.05 * (k % 2), 0.38], ("#7a7a82", "#64646c", "#8a8890")[k % 3], flat=True, detail=1, rotY=k * 47) for k in range(11)]; logs = [LIMB([math.cos(a) * 1.0, 0.25, math.sin(a) * 1.0], [-math.cos(a) * 0.12, 1.5, -math.sin(a) * 0.12], 0.3, "#4a3222") for a in (0.3, 1.5, 2.8, 4.0, 5.2)]
    if on: return [props(ring, logs), FLAME(0, 0.35, 0, size, 8), {"type": "lamp", "pos": [0, 3.1, 0.2], "light": light, "reach": 30, "color": "#ff9a48", "flicker": 0.12}, EMBERS([0, 5, -0.5], sparks, (5, 11, 4), 0.07)]
    ring = [dict(i, glow=0.8, color="#c8300a") if i.get("glow") else i for i in ring]
    return [props(ring, logs), {"type": "lamp", "pos": [0, 0.9, 0.2], "light": 5, "reach": 7, "color": "#ff4a18", "flicker": 0.3}, STEAM([0, 0.8, 0], 9, 1.5, "#6a7488", 0.28, 0.6, 9)]
_TR = [(-7.6, -5.4, 0.95), (-11.2, 1.5, 1.1), (7.9, -6.2, 1.0), (11.0, 0.8, 1.15), (-4.4, -10.8, 0.8), (1.2, -12.4, 1.0), (5.6, -11.6, 0.75), (-9.6, -12.4, 0.9), (10.8, -12.6, 0.95), (-1.8, -17.0, 0.9), (-14.8, -7.4, 1.1), (15.0, -6.6, 1.1), (7.6, -18.6, 0.9), (-7.4, -19.4, 1.0), (3.2, -22.0, 0.9), (-13.0, 9.6, 1.1), (13.2, 9.0, 1.1), (-10.4, 16.0, 1.0), (10.2, 16.6, 1.0), (-4.6, 19.0, 1.1), (4.4, 20.0, 1.0), (0, 24, 1.2)]
def FOREST(tent=True, near=True):
    """the clearing: a ring of trunks round the fire, small pines and ferns between them, a black wall of forest behind, one tent, one backpack"""
    q = _r.Random(7); it = [i for k, (x, z, r_) in enumerate(_TR) if near or z < 8 for i in TRUNK(x, z, r_, 34, k + 1)]
    for k, (x, z, s_) in enumerate(((-6.0, -14.4, 0.8), (3.8, -15.2, 0.9), (9.6, -9.4, 0.7), (-12.4, -4.0, 0.8), (13.0, -3.0, 0.8), (-2.6, -13.6, 0.55), (12.2, -17.0, 1.1), (-12.0, -16.4, 1.1))): it.append(P("tree", [x, 0, z], [2.9 * s_, 9.6 * s_], "#4a3426", form="pine", colors=["#2f5a44", "#3a6a4c", "#28503c", "#447650"], count=1500, leaf=0.3 * s_, seed=k + 3, soft=True))
    for k in range(34):                                                                                     # the dark wall behind
        a = math.radians(-100 + k * 200 / 33 + q.uniform(-2, 2)); R_ = q.uniform(27, 40); x, z = math.sin(a) * R_, -math.cos(a) * R_; h = q.uniform(16, 27)
        it += [P("cyl", [x + q.uniform(-0.3, 0.3), h * (0.2 + 0.125 * j), z], [0.0 if j == 6 else h * 0.02, h * 0.21, h * (0.19 - 0.022 * j) * q.uniform(0.85, 1.15)], ("#152c26", "#102420", "#1a332a")[(j + k) % 3], segments=9, flat=True, rotY=k * 17 + j * 23, rotZ=q.uniform(-4, 4), noCollide=True, noShadow=True) for j in range(7)] + [P("cyl", [x, h * 0.1, z], [0.5, h * 0.24, 0.7], "#1a1a1c", noCollide=True, noShadow=True)]
    for k in range(26):                                                                                     # ferns and stones round the clearing
        a = q.uniform(0, 6.28); R_ = q.uniform(8.6, 12.5); x, z = math.cos(a) * R_, math.sin(a) * R_ - 1
        if tent and math.hypot(x + 6.8, z + 8.6) < 4.6 or z > 9 or (z > 2.5 and abs(x) < 9): continue
        if k % 3 == 0: it.append(P("cyl", [x, 0.25, z], [0.3, 0.7, 0.6], "#5a5e68", segments=6, flat=True, rotY=k * 31, noCollide=True))
        else: it += [LIMB([x, 0.05, z], [x + math.cos(b) * 0.9, 1.0 + 0.3 * (j % 2), z + math.sin(b) * 0.9], 0.13, ("#3f7048", "#2f5a3c")[j % 2]) for j, b in enumerate([j * 0.9 for j in range(7)])]
    if tent: it += TENT(-6.4, -8.4, 32) + BACKPACK(-3.1, -8.0, 18)
    return it
_LOGS = [i for k in ("mia", "leo", "zoe", "max", "kit") for i in SEATLOG(*SEATS[k])]
GROUNDLIFE = {"type": "scatter", "area": [-16, -20, 16, 16], "count": 620, "kinds": ["leaf", "stick", "pebble", "grass"], "size": [0.25, 0.65], "y": 0.01, "seed": 5, "avoid": [[0, 0, 2.2]], "colors": ["#6a4a2a", "#8a5a30", "#4a5a34", "#5a5048"]}
def CAMP(*extra, fire=True, light=62, logs=True, tent=True, size=3.0, sparks=90): return [props(FOREST(tent), _LOGS if logs else []), GROUNDLIFE, {"type": "lamp", "pos": [-5.6, 2.4, -5.0], "light": 7 if fire else 0, "reach": 10, "color": "#ffb060"}, {"type": "groundfog", "area": [-16, -24, 16, -8], "count": 16, "size": 9, "opacity": 0.1, "color": "#8aa4d8", "y": 1.2}] + FIRE(fire, light, size, sparks) + list(extra)
def CAM(a, b, fov=WIDE, ap=0.004, at_=None, shake=None): return DOF(path([a, b], fov, ease="easeInOutSine", shake=shake), ap, at=at_, maxblur=0.006)
def K(x, z, yaw=0, face="neutralTalk", clips=(), faces=(), say=False, **kw): return KIT(x, z, yaw, face, faces, list(clips), talk=True if say else None, **kw)
def SIT(who, face="smug", clips=(), phase=0, seat=None, **kw):
    x, z, yaw = seat or SEATS[who]; yaw = kw.pop("yaw", yaw); a = CHAR(who, x, z, yaw, face, (), [AT("sitLog", -phase)] + list(clips), **kw)
    if who != "kit": a["blink"] = False                                                                       # they never blink
    return a
FRIENDS = lambda face="happyArcs", clips=(), **kw: [SIT(w, face, clips, 7 * k, **kw) for k, w in enumerate(("mia", "leo", "zoe", "max"))]
FSTICKS = lambda: [i for w in ("mia", "leo", "zoe", "max") for i in STICK(w)]
def FACELAMP(x, y, z, l=9, c="#ffc490", reach=8): return {"type": "lamp", "pos": [x, y, z], "light": l, "reach": reach, "color": c, "flicker": 0.08}
def NUM(x, y, z, t, c="#fff2d0", h=1.5, pop=None): return [P("text", [x, y, z], [h, 0, 0.22], c, text=t, glow=1.0, noShadow=True, noCollide=True, **({} if pop is None else {"pop": pop}))]
def HUD(C, T, fov, items, dist=1.0):
    """flat things glued to a still camera (a phone screen). items: (u, v, w, h, colour, glow) with u, v, w, h in half-widths / half-heights of the frame"""
    f = [T[i] - C[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in f)); f = [v / L for v in f]; rl = math.hypot(f[0], f[2]); r_ = [-f[2] / rl, 0, f[0] / rl]; up = [r_[1] * f[2] - r_[2] * f[1], r_[2] * f[0] - r_[0] * f[2], r_[0] * f[1] - r_[1] * f[0]]
    hh = math.tan(math.radians(fov / 2)) * dist * 4 / 3; hw = hh * 9 / 16; yaw = math.degrees(math.atan2(-f[0], -f[2])); pit = -math.degrees(math.asin(-f[1])); out = []
    for k, (u, v, w, h, c, gl, *kw) in enumerate(items):
        dd = 1 - 0.0006 * k; out.append(P("box", [round(C[i] + (f[i] * dist + r_[i] * u * hw + up[i] * v * hh) * dd, 4) for i in range(3)], [round(w * hw, 4), round(h * hh, 4), 0.002], c, rotY=yaw, rotX=pit, order="YXZ", glow=gl, noShadow=True, noCollide=True, **(kw[0] if kw else {})))
    return out
# ---- what they really are: the same four, taller, black against the trees; only the eyes and the grin give light
def GRIN(x, y0, z, s=1.0, tilt=24, yaw=0, w=0.56, glow=1.7, hat=0.03):
    """a glowing grin far too wide and two pinprick eyes on the head of a figure standing at (x, z), scale s, feet at y0, head tipped by `tilt`"""
    t = math.radians(tilt); q = _rot(x, z, yaw); it = []
    def B(u, v, sz, c, g, rz=0):
        dz = math.sqrt(max(0.0, 0.6 ** 2 - u * u)) + 0.035; X, Y = u * math.cos(t) - v * math.sin(t), u * math.sin(t) + v * math.cos(t); a = q(X * s, dz * s)
        it.append(P("box", [round(a[0], 3), round(y0 + (3.96 + Y) * s, 3), round(a[1], 3)], [e * s for e in sz], c, rotY=yaw + math.degrees(math.asin(max(-1, min(1, u / 0.62)))) * 0.8, rotZ=tilt + rz, order="YXZ", glow=g, noShadow=True, noCollide=True))
    n = 13
    for k in range(n):
        u = (k / (n - 1) * 2 - 1) * w; c_ = 0.52 * (u / w) ** 2 * 0.62; op = 0.2 * (1 - 0.75 * (u / w) ** 2); B(u, 0.2 + c_ + op * 0.62, [0.076, 0.17 - 0.07 * abs(u / w) + 0.03 * (k % 2), 0.05], "#eef8ff", glow, u * 40); B(u, 0.2 + c_ - op * 0.62, [0.072, 0.15 - 0.07 * abs(u / w) + 0.03 * ((k + 1) % 2), 0.05], "#eef8ff", glow, u * 40)
    for u in (-0.21, 0.21):
        dz = math.sqrt(0.36 - u * u) + hat; X, Y = u * math.cos(t) - 0.7 * math.sin(t), u * math.sin(t) + 0.7 * math.cos(t); a = q(X * s, dz * s); it.append(P("ball", [round(a[0], 3), round(y0 + (3.96 + Y) * s, 3), round(a[1], 3)], [0.062 * s] * 3, "#ffffff", glow=3.0, detail=2, noShadow=True, noCollide=True))
    return it
def DARKONE(who, x, z, yaw=0, s=1.45, tilt=24, clips=(), w=0.56): return CHAR(who + "dark", x, z, yaw, "hollowShock", (), [AT("headTip", -20)] + list(clips), scale=s, blink=False), GRIN(x, 0, z, s, tilt, yaw, w, hat=0.16 if who == "max" else 0.03)

_W = [dict(x, w=x["w"].replace('"', "")) for x in json.load(open(os.path.join(HERE, "words.json")))["words"]]
SENT = [0] + [i + 1 for i, w in enumerate(_W[:-1]) if w["w"][-1] in ".?!"]
def cue(k): at(SENT[k]); return SENT[k]
# ---- OPENING A: he counts, and he is number five
a = cue(0); N4 = lambda pop=None: [q for k, (x, y, z) in enumerate(((-4.4, 5.3, -0.4), (-2.4, 5.7, -4.5), (2.45, 5.7, -4.5), (4.3, 5.3, -0.4))) for q in NUM(x, y, z, str(k + 1), h=1.35, pop=None if pop is None else pop[k])]
S("openA", a, D, FRIENDS() + [K(0.0, 9.6, 2, "nervous")], CAM(((0.5, 10.0, 20.4), (0.0, 2.5, 1.0)), ((0.4, 9.8, 19.6), (0, 2.5, 1.0)), fov=NORMAL, ap=0.002, at_=(0, 4.5, 5)),
  vfx=CAMP(props(FSTICKS(), N4(), NUM(0, 5.72, 9.6, "5", "#e01808", 0.95)), FACELAMP(1.6, 5.6, 14.0, 22, reach=9)), dress=False)
# ---- OPENING B: marshmallows over the fire, seen from the flames; everybody smiles except him
a = cue(1); SB = {"mia": (-4.0, -1.6, 40), "leo": (-2.75, -5.0, 14), "zoe": (2.75, -5.0, -14), "max": (4.0, -1.6, -40)}; KB = (0, -7.7, 0)
S("openB", a, D, [SIT(w, "happyArcs", (), 5 * k, seat=SB[w]) for k, w in enumerate(SB)] + [K(KB[0], KB[1], 0, "nervous", [AT("holdReachR", 0)])], CAM(((0.0, 4.4, 8.6), (0, 3.5, -2.6)), ((0.0, 4.4, 7.8), (0, 3.6, -2.6)), fov=54, ap=0.002, at_=(0, 3.6, -4)),
  vfx=CAMP(props([i for w in SB for i in STICK(w, seat=SB[w])], [i for w in SB for i in SEATLOG(*SB[w])], [LIMB([-1.5, 3.0, -6.0], [-0.3, 3.1, -1.6], 0.1, "#a87848"), P("box", [-0.3, 3.1, -1.5], [0.44, 0.44, 0.52], "#fff6e8", noCollide=True)]), FACELAMP(0, 5.0, -3.0, 8), logs=False, light=46, size=2.1, sparks=40), dress=False)
# ---- OPENING C: he whispers to you; behind him all four heads have tipped, and all four look at him
a = cue(2)
S("openC", a, D, [SIT(w, "smug", [AT("headTip", -20)], 5 * k, yaw=yw) for k, (w, yw) in enumerate((("mia", 24), ("leo", 8), ("zoe", -8), ("max", -24)))] + [K(-0.2, 10.4, 4, "worried", look=[0.05, 0.0])],
  CAM(((0.6, 7.6, 18.4), (0.1, 3.0, 5.0)), ((0.5, 7.5, 17.6), (0.1, 3.0, 5.0)), fov=NORMAL, ap=0.002, at_=(0, 4.4, 8)), vfx=CAMP(props(FSTICKS()), FACELAMP(1.6, 5.4, 14.6, 20, reach=9)), dress=False)
# ---- KEY SCENES: counting heads over his shoulder
a = cue(4)
S("count", a, D, FRIENDS("bigHappy") + [SIT("kit", "worried", [AT("point", 0)])], CAM(((1.0, 9.0, 15.8), (0, 2.9, -0.6)), ((0.8, 8.8, 14.8), (0, 2.9, -0.6)), fov=NORMAL, ap=0.002, at_=(0, 3, -1)),
  vfx=CAMP(props(FSTICKS(), N4()), FACELAMP(2.0, 4.0, 8.4, 5)), dress=False)
# ---- say cheese: a selfie from above, the four crowd in behind him, everyone with a marshmallow
PC, PT, PF = (0.3, 8.4, 15.8), (0.05, 3.55, 5.0), 53; GS = {"mia": (-3.0, 4.7, 10), "leo": (-0.8, 2.55, 4), "zoe": (1.25, 3.7, -4), "max": (3.15, 5.0, -10)}; KS = (0.0, 9.0, 4)
TIPS = {"mia": (-3.15, 5.9, 5.5), "leo": (-1.85, 6.5, 2.9), "zoe": (0.15, 6.5, 4.0), "max": (2.05, 6.1, 5.3)}
CORNERS = [q for su in (-1, 1) for sv in (-1, 1) for q in ((su * 0.8, sv * 0.86, 0.22, 0.008, "#ffffff", 1.0), (su * 0.9, sv * 0.832, 0.016, 0.062, "#ffffff", 1.0))]
def UPSTICK(seat, tip, side=-1):
    """a marshmallow stick held up in the hand of a straight arm (62 degrees); tip = where the marshmallow is"""
    x, z, yaw = seat; q = _rot(x, z, yaw); h = q(side * 1.5, 1.72); hand = [h[0], 2.75, h[1]]; low = [hand[i] - (tip[i] - hand[i]) * 0.14 for i in range(3)]
    return [LIMB(low, tip, 0.11, "#b8864e"), P("box", tip, [0.5, 0.56, 0.5], "#fff6e8", rotY=yaw, rough=0.6, glow=0.15, noCollide=True), P("box", [tip[0], tip[1] + 0.24, tip[2]], [0.53, 0.14, 0.53], "#d89a58", rotY=yaw, noCollide=True)]
GSTICKS = lambda: [i for w in GS for i in UPSTICK(GS[w], TIPS[w])] + UPSTICK(KS, (1.75, 4.5, 11.0), 1)
SELFIE = lambda face: K(*KS, face, [AT("holdPhone", -10), AT("holdHandleL", 0)])
a = cue(17)
S("cheese", a, D, [CHAR(w, *GS[w], "bigHappy", (), [AT("holdReachR", 0)], blink=False) for w in GS] + [SELFIE("nervous")], path([(PC, PT), (PC, PT)], PF), vfx=CAMP(props(GSTICKS(), HUD(PC, PT, PF, CORNERS)), FACELAMP(0.6, 7.4, 13.4, 40, reach=16)), dress=False)
# ---- the photo: same picture, only him. The four sticks hang in the air
a = cue(26); BZ = [(0, 0.97, 2.0, 0.07, "#000000", 0), (0, -0.96, 2.0, 0.085, "#000000", 0), (-0.97, 0, 0.07, 2.0, "#000000", 0), (0.97, 0, 0.07, 2.0, "#000000", 0)]
S("photo", a, D, [SELFIE("nervous")], path([(PC, PT), (PC, PT)], PF), vfx=CAMP(props(GSTICKS(), HUD(PC, PT, PF, BZ)), {"type": "lamp", "pos": [0.28, 7.5, 13.8], "light": 85, "reach": 34, "color": "#eef4ff"}), dress=False)
# ---- four smiles in the dark
RIM = [{"type": "lamp", "pos": [0, 8.0, -7.0], "light": 120, "reach": 22, "color": "#5a86e0"}, {"type": "lamp", "pos": [-7.5, 8, 1.0], "light": 60, "reach": 14, "color": "#5a86e0"}, {"type": "lamp", "pos": [7.5, 8, 1.0], "light": 60, "reach": 14, "color": "#5a86e0"}]
a = cue(32); X4 = [DARKONE("mia", -3.9, 1.6, 14), DARKONE("leo", -1.85, -2.4, 5, 1.7), DARKONE("zoe", 2.1, -5.3, -5, 1.85), DARKONE("max", 3.9, 1.6, -14)]
S("smiles", a, DK, [x[0] for x in X4] + [K(0.0, 9.4, 0, "scream", [AT("tremble", 0)])], CAM(((0.3, 5.6, 20.0), (0, 5.2, 3.0)), ((0.2, 5.6, 19.0), (0, 5.3, 3.0)), fov=NORMAL, ap=0.001, at_=(0, 5, 5)),
  vfx=CAMP(props(*[x[1] for x in X4]), FACELAMP(0.2, 3.4, 12.0, 9, "#a8ccff", 7), *RIM, fire=False), dress=False)
# ---- "you said it out loud"
a = cue(33); M4 = DARKONE("max", 1.6, 6.7, -14, 1.25, 26)
S("loud", a, DK, [M4[0], K(-1.0, 8.6, 14, "scream")], CAM(((0.6, 5.2, 17.0), (0.15, 4.9, 7.0)), ((0.5, 5.2, 15.8), (0.25, 5.0, 7.0)), fov=NORMAL, ap=0.002, at_=(0.4, 5, 7)),
  vfx=CAMP(props(M4[1]), FACELAMP(-0.6, 3.6, 11.4, 8, "#a8ccff", 6), {"type": "lamp", "pos": [4.6, 7.4, 3.4], "light": 60, "reach": 13, "color": "#5a86e0"}, fire=False), dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, 1], "extent": 20})
story = {"audio": "audio/camp.wav", "hook": {"text": "DON'T SAY IT OUT LOUD", "highlight": "LOUD", "y": 0.1}, "names": [], "sfx": [], "endHoldFrames": 24, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
