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
def FIRE(on=True, light=62, size=3.0, sparks=90, gain=1.5, flames=True):
    ring = [i for i in CAMPFIRE(0, 0, pot=False) if not (i["shape"] == "cyl" and i["pos"][1] == 0.25)] + [P("ball", [math.cos(k * 0.571) * 1.62, 0.16, math.sin(k * 0.571) * 1.62], [0.42 + 0.06 * (k % 3), 0.34 + 0.05 * (k % 2), 0.38], ("#7a7a82", "#64646c", "#8a8890")[k % 3], flat=True, detail=1, rotY=k * 47) for k in range(11)]; logs = [LIMB([math.cos(a) * 1.0, 0.25, math.sin(a) * 1.0], [-math.cos(a) * 0.12, 1.5, -math.sin(a) * 0.12], 0.3, "#4a3222") for a in (0.3, 1.5, 2.8, 4.0, 5.2)]
    if on: return [props(ring, logs)] + ([dict(FLAME(0, 0.35, 0, size, 8), gain=gain)] if flames else []) + [{"type": "lamp", "pos": [0, 3.1, 0.2], "light": light, "reach": 30, "color": "#ff9a48", "flicker": 0.12}, EMBERS([0, 5, -0.5], sparks, (5, 11, 4), 0.07)][:1 if sparks == 0 else 2]
    ring = [dict(i, glow=0.8, color="#c8300a") if i.get("glow") else i for i in ring]
    return [props(ring, logs), {"type": "lamp", "pos": [0, 0.9, 0.2], "light": 12, "reach": 10, "color": "#ff4a18", "flicker": 0.3}, STEAM([0, 0.8, 0], 9, 1.5, "#6a7488", 0.28, 0.6, 9)]
_TR = [(-7.6, -5.4, 0.95), (-11.2, 1.5, 1.1), (7.9, -6.2, 1.0), (11.0, 0.8, 1.15), (-4.4, -10.8, 0.8), (1.2, -12.4, 1.0), (5.6, -11.6, 0.75), (-9.6, -12.4, 0.9), (10.8, -12.6, 0.95), (-1.8, -17.0, 0.9), (-14.8, -7.4, 1.1), (15.0, -6.6, 1.1), (7.6, -18.6, 0.9), (-7.4, -19.4, 1.0), (3.2, -22.0, 0.9), (-13.0, 9.6, 1.1), (13.2, 9.0, 1.1), (-10.4, 16.0, 1.0), (10.2, 16.6, 1.0), (-4.6, 19.0, 1.1), (4.4, 20.0, 1.0), (0, 24, 1.2)]
def FOREST(tent=True, near=True, skip=(), skip2=()):
    """the clearing: a ring of trunks round the fire, small pines and ferns between them, a black wall of forest behind, one tent, one backpack"""
    q = _r.Random(7); it = [i for k, (x, z, r_) in enumerate(_TR) if (near or z < 8) and k not in skip for i in TRUNK(x, z, r_, 34, k + 1)]
    for k, (x, z, s_) in enumerate(((-6.0, -14.4, 0.8), (3.8, -15.2, 0.9), (9.6, -9.4, 0.7), (-12.4, -4.0, 0.8), (13.0, -3.0, 0.8), (-2.6, -13.6, 0.55), (12.2, -17.0, 1.1), (-12.0, -16.4, 1.1))): k in skip2 or it.append(P("tree", [x, 0, z], [2.9 * s_, 9.6 * s_], "#4a3426", form="pine", colors=["#2f5a44", "#3a6a4c", "#28503c", "#447650"], count=1500, leaf=0.3 * s_, seed=k + 3, soft=True))
    for k in range(62):                                                                                     # the dark wall behind
        a = math.radians(-180 + k * 360 / 62 + q.uniform(-2, 2)); R_ = q.uniform(27, 40); x, z = math.sin(a) * R_, -math.cos(a) * R_; h = q.uniform(16, 27)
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
def CAMP(*extra, fire=True, light=62, logs=True, tent=True, size=3.0, sparks=90, gain=1.5, flames=True): return [props(FOREST(tent), _LOGS if logs else []), GROUNDLIFE, {"type": "lamp", "pos": [-5.6, 2.4, -5.0], "light": 7 if fire else 0, "reach": 10, "color": "#ffb060"}, {"type": "groundfog", "area": [-16, -24, 16, -8], "count": 26, "size": 6, "opacity": 0.09, "color": "#8aa4d8", "y": 2.1}] + FIRE(fire, light, size, sparks, gain, flames) + list(extra)
def CAM(a, b, fov=WIDE, ap=0.004, at_=None, shake=None): return DOF(path([a, b], fov, ease="easeInOutSine", shake=shake), ap, at=at_, maxblur=0.006)
def K(x, z, yaw=0, face="neutralTalk", clips=(), faces=(), say=False, **kw): return KIT(x, z, yaw, face, faces, list(clips), **{"talk": True if say else None, **kw})
_CHAR = CHAR
def CHAR(*a, talk=None, **kw):
    """as in the kit, but talk can also be [first word, last word]"""
    c = _CHAR(*a, talk=bool(talk), **kw)
    if isinstance(talk, (list, tuple)): c["talk"] = list(talk)
    return c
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
SENT = [0] + [i + 1 for i, w in enumerate(_W[:-1]) if w["w"][-1] in ".?!"]; END = 27
def word(k, w): return next(i for i in range(SENT[k], len(_W)) if _W[i]["w"].lower().strip(".,?!") == w)
class T_:                                                                                                   # T(k) = local frame of sentence k, T(k, "word") = of a word in it
    def __call__(s, k, w=None): return lf(SENT[k] if w is None else word(k, w))
T = T_()
def cue(k): at(SENT[k]); return SENT[k]
def GONE(v, f): return [dict(x, on=[0, f]) for x in v]
def FROM(v, f): return [dict(x, on=[f, 9999]) for x in v]
FIRESND = lambda g=-16: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
SIMPLE = lambda f0, f1, a="smug", b="mouthSmall", st=4: [{"f": f, "v": (a, b)[(f - f0) // st % 2]} for f in range(f0, f1, st)]   # chewing
def TALKF(first, last): return [first, last]
# ---- 1. the rule (opening 3, owner 2026-12-23): he whispers to you; behind him all four heads have tipped, and all four look at him
a = cue(0); q_ = lf(word(0, "don't"))
S("rule", a, D, [SIT(w, "smug", [AT("headTip", -20)], 5 * k, yaw=yw) for k, (w, yw) in enumerate((("mia", 24), ("leo", 8), ("zoe", -8), ("max", -24)))] + [K(-0.2, 10.4, 4, "worried", [AT("standStill", 0), AT("shushUp", q_)], faces=[(word(0, "don't"), "nervous")], say=True)],
  CAM(((0.6, 7.6, 18.4), (0.1, 3.0, 5.0)), ((0.4, 6.7, 17.2), (0.0, 3.4, 5.0)), fov=NORMAL, ap=0.002, at_=(0, 4.4, 8)), vfx=CAMP(props(FSTICKS()), FACELAMP(1.6, 5.4, 14.6, 20, reach=9)), sfx=[FIRESND(), snd("riser_fear", at=0, gain=-14)], dress=False)
# ---- 2. "four of us went camping": they come through the trees behind his torch. Count them
a = cue(1); n = T(2)
def WALKER(who, x, z, dz, face, ph, also=(), **kw): return CHAR(who, x, z, 0, face, (), [AT("walk", -ph), *also], path=[{"f": 0, "pos": [x, z]}, {"f": n, "pos": [x, z + dz]}], **kw)
S("walk", a, D, [WALKER("kit", 0.0, -2.0, 7.6, "bigHappy", 0, also=[AT("torchUp", 0)], prop="torch", talk=None)] + [WALKER(w, x, z, 7.6, "happyArcs", 4 * k, blink=False) for k, (w, x, z) in enumerate((("mia", -2.5, -5.4), ("leo", 2.5, -8.6), ("zoe", -4.5, -12.0), ("max", 2.3, -15.6)))],
  CAM(((0.6, 9.6, 17.0), (0.0, 2.6, -2.5)), ((0.5, 9.6, 19.6), (0.0, 2.6, 0.5)), fov=NORMAL, ap=0.002, at_=(0, 4, 2)),
  vfx=[props(FOREST(False, skip=(4, 5, 9), skip2=(5, 1))), GROUNDLIFE, {"type": "groundfog", "area": [-16, -24, 16, 4], "count": 30, "size": 6, "opacity": 0.1, "color": "#8aa4d8", "y": 2.1}, {"type": "flame", "pos": [0, 0, 0], "size": 1.2, "light": 0, "gain": 1.2, "follow": 0, "torch": True, "halo": False}, {"type": "lamp", "pos": [-1.2, 6.2, 2.2], "light": 75, "reach": 24, "color": "#ffa050", "flicker": 0.1, "follow": 0, "carry": True}, {"type": "lamp", "pos": [0.0, 8.0, -6.0], "light": 95, "reach": 22, "color": "#ff9a50", "flicker": 0.1, "follow": 0, "carry": True}],
  sfx=[snd("snap", at=8, gain=-16), snd("snap", at=34, gain=-18)], dress=False)
# ---- 3. "we made a fire" (his torch goes in, it catches on the word), "we told scary stories" (he is the ghost)
a = cue(2); SB = {"mia": (-4.3, -1.6, 40), "leo": (-3.0, -5.2, 14), "zoe": (3.2, -6.1, -14), "max": (4.5, -1.6, -40)}; F_ = T(2, "fire"); G_ = T(3, "scary")
_fire = FIRE(True, 46, 2.1, 40)
S("fire", a, D, [SIT(w, "smug", (), 5 * k, seat=SB[w], ) | {"faces": [{"f": 0, "v": "dotSmile"}, {"f": F_ + 2, "v": "happyArcs"}, {"f": G_ + 4, "v": "bigHappy"}]} for k, w in enumerate(SB)] + [K(0.2, -3.0, 0, "neutralTalk", [AT("standStill", 0), AT("torchDip", max(0, F_ - 9)), AT("torchLeave", F_ + 8), AT("armsUp", G_)], faces=[(word(2, "fire"), "bigHappy"), (word(3, "scary"), "laugh")], prop="torch", propUntil=F_ + 8)],
  CAM(((0.0, 4.4, 8.8), (0, 3.4, -2.6)), ((0.0, 4.4, 7.8), (0, 3.7, -2.6)), fov=54, ap=0.002, at_=(0, 3.6, -4)),
  vfx=[props(FOREST(True), [i for w in SB for i in SEATLOG(*SB[w])]), GROUNDLIFE, _fire[0], *FROM(_fire[1:], F_), props([dict(LIMB([-0.9, 0.55, -1.75], [-0.05, 1.0, -0.1], 0.13, "#6a4428"), show=[F_ + 8, 9999])]), {"type": "flame", "pos": [0, 0, 0], "size": 1.2, "light": 0, "gain": 1.2, "follow": 4, "torch": True, "halo": False, "on": [0, F_ + 8]}, {"type": "lamp", "pos": [-0.8, 4.4, -0.6], "light": 26, "reach": 16, "color": "#ffa050", "flicker": 0.1}, FACELAMP(0, 5.6, -0.6, 7)], sfx=[snd("sizzle", at=F_, gain=-10), snd("crackle", at=F_ + 3, gain=-4), snd("whoosh_air", at=G_, gain=-14)], dress=False)
# ---- 4. "I counted the marshmallow sticks. Five.": seen from his seat, a number lands on each marshmallow
def TIP(who): x, z, yaw = SEATS[who]; d = math.hypot(x, z); return [round(x / d * 1.75, 3), 2.45, round(z / d * 1.75, 3)]
a = cue(4); w5 = [lf(word(4, w)) for w in ("i", "counted", "marshmallow", "sticks")] + [T(5)]; SITTERS = ("mia", "leo", "zoe", "max", "kit")
NUMS = lambda: [q for k, w in enumerate(SITTERS) for q in NUM(TIP(w)[0], TIP(w)[1] + (1.05 if k == 4 else 0.85), TIP(w)[2], str(k + 1), "#ff3a2a" if k == 4 else "#fff2d0", 0.92 if k == 4 else 0.7, pop=w5[k])]
S("sticks", a, D, [SIT(w, "happyArcs", (), 7 * k) for k, w in enumerate(SITTERS[:4])], CAM(((0.0, 7.6, 8.4), (0, 1.7, -0.5)), ((0.0, 7.2, 7.4), (0, 1.8, -0.4)), fov=NORMAL, ap=0.003, at_=(0, 2.6, 0)),
  vfx=CAMP(props([i for w in SITTERS for i in STICK(w, tip=TIP(w))], NUMS()), FACELAMP(0.6, 6.0, 5.2, 12), light=34, size=1.5, sparks=0, gain=0.8), sfx=[FIRESND()] + [snd("pop_soft", at=f, gain=-2) for f in w5[:4]] + [snd("thud", at=w5[4], gain=-8)], dress=False)
# ---- 5. "so I counted heads. one. two. three. four...": each one stops laughing when the finger lands on them
a = cue(6); w4 = [T(7), T(8), T(9), T(10)]
N4 = lambda pop=None: [q for k, (x, y, z) in enumerate(((-4.4, 5.3, -0.4), (-2.4, 5.7, -4.5), (2.45, 5.7, -4.5), (4.3, 5.3, -0.4))) for q in NUM(x, y, z, str(k + 1), h=1.35, pop=None if pop is None else pop[k])]
S("count", a, D, [SIT(w, "bigHappy", (), 7 * k) | {"faces": [{"f": 0, "v": "bigHappy"}, {"f": w4[k] + 2, "v": "blank"}]} for k, w in enumerate(SITTERS[:4])] + [SIT("kit", "worried", [AT("countOff", f - 3) for f in w4], talk=True)], CAM(((1.0, 9.0, 15.8), (0, 2.9, -0.6)), ((0.8, 8.8, 15.0), (0, 3.0, -0.6)), fov=NORMAL, ap=0.002, at_=(0, 3, -1)),
  vfx=CAMP(props(FSTICKS(), N4(w4)), FACELAMP(2.0, 4.0, 8.4, 5)), sfx=[FIRESND()] + [snd("pop_soft", at=f, gain=0) for f in w4], dress=False)
# ---- 6. "five.": it is him
a = cue(11)
S("five", a, D, [SIT("kit", "nervous", [AT("pointSelf", 2)], talk=True) | {"faces": [{"f": 0, "v": "nervous"}, {"f": 16, "v": "worried"}]}], CAM(((-0.5, 5.0, -2.6), (0.0, 3.8, 5.0)), ((-0.4, 4.9, -1.4), (0.0, 3.9, 5.0)), fov=NORMAL, ap=0.004, at_=(0, 3.8, 5)),
  vfx=CAMP(props([dict(i, rotY=180) for i in NUM(0.0, 5.5, 5.0, "5", "#ff3a2a", 1.3, pop=2)]), FACELAMP(-0.6, 4.4, 0.6, 9), sparks=0, flames=False, light=44), sfx=[FIRESND(-20), snd("boom", at=2, gain=-10)], dress=False)
# ---- 7. "I knew every face. every name.": along the four faces, a name tag on each
a = cue(12); n = T(14); _st = [0, round(n * 0.26), round(n * 0.51), round(n * 0.76)]; tg = [1] + [f - 1 for f in _st[1:]]   # the camera STOPS on every face (a pan that never stops smears the eyes), five frames of whip between
_FC = [((0.6, 4.9, 3.6), (-4.6, 4.1, -0.7)), ((0.3, 4.9, 3.6), (-2.5, 4.2, -4.6)), ((-0.3, 4.9, 3.6), (2.5, 4.2, -4.6)), ((-0.6, 4.9, 3.6), (4.6, 4.1, -0.7))]
def _faces():
    ks = []
    for k, (p, t) in enumerate(_FC):
        end = _st[k + 1] - 5 if k < 3 else n - 1; near = [round(p[i] + (t[i] - p[i]) * 0.05, 3) for i in range(3)]   # a slow push while it looks
        ks += [{"f": _st[k], "pos": list(p), "target": list(t), **({"ease": "easeInOutQuad"} if k else {})}, {"f": end, "pos": near, "target": list(t), "ease": "linear"}]
    return {"fov": NORMAL, "keys": ks}
TAG = lambda x, y, z, t, f, yaw: [P("text", [x, y, z], [0.62, 0, 0.12], "#ffffff", text=t, glow=0.9, rotY=yaw, noShadow=True, noCollide=True, pop=f)]
S("faces", a, D, FRIENDS("dotSmile"), DOF(_faces(), 0.002, maxblur=0.005, at=(0, 4, -4)),
  vfx=CAMP(props(FSTICKS(), TAG(-4.4, 5.3, -0.4, "MIA", tg[0], 50), TAG(-2.4, 5.6, -4.5, "LEO", tg[1], 18), TAG(2.4, 5.6, -4.5, "ZOE", tg[2], -18), TAG(4.4, 5.3, -0.4, "MAX", tg[3], -50)), size=1.3, sparks=0, light=50, gain=0.6), sfx=[FIRESND()] + [snd("pop_soft", at=f, gain=-3) for f in tg], dress=False)
# ---- 8. "I couldn't remember who didn't come": past two of them; their heads tip together, he does not see it
a = cue(14)
S("remember", a, D, [SIT(w, "dotSmile", [AT("headTip", T(14, "who"))], 0, yaw=yw) for w, yw in (("mia", 24), ("leo", 8), ("zoe", -8), ("max", -24))] + [SIT("kit", "worried", [AT("wonder", 0)], seat=(0.0, 7.4, 4), talk=True, look=[0.04, -0.04])],
  CAM(((-1.2, 5.6, 16.2), (0.0, 3.5, 4.0)), ((-0.8, 5.4, 14.8), (0, 3.6, 4.0)), fov=NORMAL, ap=0.003, at_=(0, 3.6, 7.4)), vfx=CAMP(props(FSTICKS(), SEATLOG(0.0, 7.4, 4)), FACELAMP(1.2, 5.0, 11.6, 12)), sfx=[FIRESND(), snd("rope_creak", at=T(14, "who"), gain=-12)], dress=False)
# ---- 9. "I leaned over to Max: one of us isn't real"
MP, KP = (3.05, 4.3, 186), (-1.7, 5.3, 180); LG = lambda: SEATLOG(MP[0], MP[1], MP[2]) + SEATLOG(KP[0], KP[1], KP[2]); BITE = lambda f0=0, f1=9999: [dict(i, show=[f0, f1]) for i in (lambda h: [LIMB([h[0], h[1] - 1.0, h[2] + 0.1], [h[0], h[1] + 0.5, h[2]], 0.1, "#a87848"), P("box", [h[0], h[1] + 0.62, h[2]], [0.44, 0.4, 0.44], "#fff6e8", noCollide=True), P("box", [h[0], h[1] + 0.82, h[2]], [0.46, 0.1, 0.46], "#d89a58", noCollide=True)])((MP[0] + 0.78, 3.85, MP[1] - 2.0))]
a = cue(15); L_ = T(15, "leaned") - 4; R_ = T(16, "real")
S("lean", a, D, [SIT("kit", "worried", [AT("leanAside", L_)], seat=KP, talk=[word(16, "one"), word(16, "real")], look=[-0.05, 0.0]), SIT("max", "smug", [AT("chew", 0)], seat=MP) | {"faces": SIMPLE(0, 200)}],
  CAM(((0.65, 5.0, -6.0), (0.65, 3.6, 5.0)), ((0.6, 4.8, -5.2), (0.6, 3.7, 5.0)), fov=NORMAL, ap=0.003, at_=(0.4, 3.6, 5)), vfx=CAMP(props(LG(), BITE()), FACELAMP(0.4, 4.6, 0.4, 14, reach=9), logs=False, sparks=0, flames=False, light=44), sfx=[FIRESND()], dress=False)
# ---- 10. "Max stopped chewing"
a = cue(17); C_ = lf(word(17, "stopped"))
S("chew", a, D, [SIT("max", "smug", [AT("chew", 0), AT("chewStop", C_)], seat=MP) | {"faces": SIMPLE(0, C_) + [{"f": C_, "v": "blank"}]}],
  CAM(((1.6, 4.0, -3.0), (3.0, 3.7, 4.3)), ((2.5, 3.9, -1.7), (3.0, 3.75, 4.3)), fov=40, ap=0.004, at_=(2.3, 3.7, 4.2)), vfx=CAMP(props(LG(), BITE()), FACELAMP(1.4, 4.4, 0.6, 9), logs=False, sparks=0, flames=False, light=44), sfx=[FIRESND(-22), snd("pop_soft", at=C_, gain=-8)], dress=False)
# ---- 11. "shhh. take a photo. they never show up in photos."
a = cue(18)
S("shhh", a, D, [SIT("max", "deadpan", [AT("shush", 0), AT("unshush", T(19) - 7)], seat=MP, talk=True) | {"faces": [{"f": 0, "v": "mouthSmall"}, {"f": T(19), "v": "neutralTalk"}, {"f": lf(SENT[21] - 1) + 14, "v": "smug"}]}],
  CAM(((0.4, 4.0, -3.4), (2.7, 3.6, 4.3)), ((1.9, 3.8, -0.4), (3.0, 3.7, 4.3)), fov=NORMAL, ap=0.004, at_=(2.3, 3.7, 4.2)), vfx=CAMP(props(LG(), [dict(i, pos=[i["pos"][0] - 2.43, i["pos"][1] - 1.45, i["pos"][2] + 0.2]) for i in BITE()]), FACELAMP(1.2, 4.4, 0.8, 10), logs=False, sparks=0, flames=False, light=44), sfx=[FIRESND(-22)], dress=False)
# ---- 12. "I held up my phone. everybody say cheese!": they step in behind him
PC, PT, PF = (0.3, 8.4, 15.8), (0.05, 3.55, 5.0), 53; GS = {"mia": (-3.25, 5.7, 8), "leo": (-0.6, 2.6, 3), "zoe": (1.4, 3.95, -3), "max": (3.4, 5.9, -8)}; KS = (0.0, 9.0, 4)
TIPS = {"mia": (-2.75, 5.8, 6.6), "leo": (-1.75, 6.7, 3.2), "zoe": (0.1, 6.6, 4.4), "max": (2.0, 6.1, 6.3)}
def PROJ(C, T0, fov, p):
    """where a point of the world lands on the phone screen, in half-widths / half-heights"""
    f = [T0[i] - C[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in f)); f = [v / L for v in f]; rl = math.hypot(f[0], f[2]); r_ = [-f[2] / rl, 0, f[0] / rl]; up = [r_[1] * f[2] - r_[2] * f[1], r_[2] * f[0] - r_[0] * f[2], r_[0] * f[1] - r_[1] * f[0]]
    d = [p[i] - C[i] for i in range(3)]; z = sum(a * b for a, b in zip(d, f)); hh = math.tan(math.radians(fov / 2)) * 4 / 3; return sum(a * b for a, b in zip(d, r_)) / z / hh / (9 / 16), sum(a * b for a, b in zip(d, up)) / z / hh
def BRACKET(u, v, w, h, c="#ffd23a", g=1.0, t=0.016, L=0.3, **kw):
    """four corner marks round a box on the phone screen (what the phone has recognised)"""
    asp = 9 / 16; return [q for su in (-1, 1) for sv in (-1, 1) for q in ((u + su * w * (1 - L / 2), v + sv * h, w * L, t * asp, c, g, kw), (u + su * w, v + sv * (h - w * L * asp / 2), t, w * L * asp, c, g, kw))]
CORNERS = BRACKET(0, 0, 0.88, 0.87, "#ffffff", 1.0, L=0.22)
def UPSTICK(seat, tip, side=-1):
    """a marshmallow stick held up in the hand of a straight arm (62 degrees); tip = where the marshmallow is"""
    x, z, yaw = seat; q = _rot(x, z, yaw); h = q(side * 1.5, 1.72); hand = [h[0], 2.75, h[1]]; low = [hand[i] - (tip[i] - hand[i]) * 0.14 for i in range(3)]
    return [LIMB(low, tip, 0.11, "#b8864e"), P("box", tip, [0.5, 0.56, 0.5], "#fff6e8", rotY=yaw, rough=0.6, glow=0.15, noCollide=True), P("box", [tip[0], tip[1] + 0.24, tip[2]], [0.53, 0.14, 0.53], "#d89a58", rotY=yaw, noCollide=True)]
GSTICKS = lambda: [i for w in GS for i in UPSTICK(GS[w], TIPS[w])] + UPSTICK(KS, (1.75, 4.5, 11.0), 1)
def PHONEP(x, y, z, yaw=0, tilt=0, s=0.72):
    """a phone, lens side toward +Z before yaw, screen glowing toward its owner; tilt leans the top"""
    t = math.radians(tilt); q = _rot(x, z, yaw); K_ = dict(rotY=yaw, rotX=tilt, order="YXZ", noCollide=True)
    def A(lx, ly, lz): ly, lz = ly * s, lz * s; ly, lz = ly * math.cos(t) - lz * math.sin(t), ly * math.sin(t) + lz * math.cos(t); w_ = q(lx * s, lz); return [round(w_[0], 3), round(y + ly, 3), round(w_[1], 3)]
    m = lambda *v: [round(e * s, 3) for e in v]
    return [P("box", A(0, 0, 0), m(1.0, 1.9, 0.14), "#2c2e36", rough=0.5, **K_), P("box", A(0, 0, -0.08), m(0.9, 1.76, 0.03), "#cfe4ff", glow=1.2, noShadow=True, **K_), P("box", A(-0.24, 0.6, 0.09), m(0.4, 0.44, 0.06), "#1c1e24", **K_)] + [P("ball", A(-0.33 + 0.18 * k, 0.6, 0.13), m(0.08, 0.08, 0.08), "#0a0c14", rough=0.1, **K_) for k in range(2)]
SELFIE = lambda face, **kw: K(*KS, face, [AT("holdPhone", -10), AT("holdHandleL", 0)], **kw)
GROUP = lambda face="bigHappy", clips=(), **kw: [CHAR(w, *GS[w], face, (), [AT("holdReachR", 0)] + list(clips), blink=False, **kw) for w in GS]
a = cue(21); H_ = T(21, "held") - 2; CZ = T(22, "cheese")
S("phone", a, D, GROUP("smug", [AT("headTip", CZ - 2)]) + [K(*KS, "nervous", [AT("standStill", 0), AT("holdPhone", H_)], faces=[(word(22, "everybody"), "bigHappy")], talk=[word(22, "everybody"), word(22, "cheese")])],
  CAM(((3.0, 5.8, 18.4), (-0.9, 3.9, 7.4)), ((2.2, 5.6, 17.2), (-0.8, 4.0, 7.4)), fov=NORMAL, ap=0.002, at_=(-0.5, 4.4, 9)),
  vfx=CAMP(props(GSTICKS()[:-3], [dict(i, pop=H_ + 1) for i in PHONEP(-1.75, 5.1, 11.05, 4, -8)]), FACELAMP(0.8, 6.4, 13.4, 26, reach=13)), sfx=[FIRESND(), snd("click", at=H_ + 2, gain=-4)], dress=False)
# ---- 13. "cheeeese": the phone finds ONE face
FACEBOX = lambda **kw: BRACKET(*PROJ(PC, PT, PF, (0.05, 4.55, 9.5)), 0.27, 0.13, **kw)
a = cue(23)
S("cheese", a, D, GROUP("dotSmile") + [SELFIE("nervous", talk=None)], path([(PC, PT), (PC, PT)], PF), vfx=CAMP(props(GSTICKS(), HUD(PC, PT, PF, CORNERS + FACEBOX(pop=10))), FACELAMP(0.6, 7.4, 13.4, 40, reach=16)), sfx=[FIRESND(-22), snd("click", at=10, gain=-8)], dress=False)
for x in shots[-1]["actors"][:4]: x["faces"] = [{"f": 0, "v": "dotSmile"}, {"f": 1, "v": "bigHappy"}]
# ---- 14. "all of them. at the same time. in the same voice.": the grins stay, the heads tip together
a = cue(24); t1, t2 = T(25), T(26); _h = _rot(0, 0, -KS[2])(-1.75 - KS[0], 11.05 - KS[1]); _h = _rot(-0.2, 11.0, 14)(*_h); _ph14 = (round(_h[0], 3), 5.1, round(_h[1], 3), 4 - KS[2] + 14, -8)   # the phone is still in his hand, as in shot 12
S("same", a, D, [CHAR(w, x, z, yw, "bigHappy", (), [AT("standStill", 0), AT("headTip", t1), AT("headTipBack", t2)], blink=False) for w, x, z, yw in (("mia", -3.8, 5.4, 14), ("leo", -2.15, 3.1, 6), ("zoe", 2.15, 3.1, -4), ("max", 3.8, 5.4, -12))] + [K(-0.2, 11.0, 14, "nervous", [AT("standStill", 0), AT("holdPhone", -10)], talk=None, look=[0.05, 0.0])],
  CAM(((0.7, 8.2, 21.0), (0.1, 3.3, 5.0)), ((0.5, 7.8, 19.4), (0.0, 3.5, 5.0)), fov=NORMAL, ap=0.002, at_=(0, 4.4, 8)), vfx=CAMP(props(PHONEP(*_ph14)), FACELAMP(0.0, 6.4, 9.0, 22, reach=11), FACELAMP(1.4, 5.4, 14.6, 16, reach=9)), sfx=[FIRESND(-22), snd("rope_creak", at=t1, gain=-12), snd("rope_creak", at=t2, gain=-10), snd("riser_fear", at=0, gain=-12)], dress=False)
# ---- 15. "flash."
a = cue(27); FL = 3
S("flash", a, D, GROUP("bigHappy", [AT("headTip", -20)]) + [SELFIE("nervous", talk=None)], path([(PC, PT), (PC, PT)], PF), vfx=CAMP(props(GSTICKS(), HUD(PC, PT, PF, CORNERS + FACEBOX() + [(0, 0, 2.2, 2.2, "#ffffff", 1.6, {"show": [FL, FL + 4]})])), FACELAMP(0.6, 7.4, 13.4, 40, reach=16), {"type": "lamp", "pos": [0.28, 7.5, 13.8], "light": 170, "reach": 34, "color": "#eef4ff", "flicker": 0, "on": [FL, FL + 13]}), sfx=[snd("camera_shutter", at=FL - 1, gain=4)], dress=False)
# ---- 16. "I looked at the photo."
a = cue(28); DP = {"mia": (-3.9, 5.4, 10), "leo": (-2.15, 3.1, 4), "zoe": (2.15, 3.1, -4), "max": (3.9, 5.4, -10)}
S("look", a, D, [CHAR(w, *DP[w], "bigHappy", (), [AT("standStill", 0), AT("headTip", -20)], blink=False) for w in DP] + [K(0.0, 9.6, 6, "nervous", [AT("standStill", 0), AT("readPhone", 0)], talk=None, look=[0.0, 0.05])],
  CAM(((1.6, 5.4, 17.6), (0.1, 3.9, 8.0)), ((1.2, 5.2, 16.2), (0.05, 3.9, 8.0)), fov=NORMAL, ap=0.003, at_=(0, 4.2, 9.8)), vfx=CAMP(props(PHONEP(0.2, 3.25, 11.6, 6, -38)), {"type": "lamp", "pos": [0.2, 4.0, 11.4], "light": 7, "reach": 5, "color": "#bcd8ff", "flicker": 0}, FACELAMP(1.4, 6.0, 14.0, 9)), sfx=[FIRESND(-22)], dress=False)
# ---- 17. the photo: the phone marks the tent, the fire, the five sticks
BZ = [(0, 0.97, 2.0, 0.07, "#000000", 0), (0, -0.96, 2.0, 0.085, "#000000", 0), (-0.97, 0, 0.07, 2.0, "#000000", 0), (0.97, 0, 0.07, 2.0, "#000000", 0)]
STILL_ = lambda v: [dict(x, hold=20) if x["type"] in ("flame", "lamp", "embers", "groundfog", "steam") else x for x in v]
PHOTO = lambda C, T0, f, items, *more: STILL_(CAMP(props(GSTICKS(), HUD(C, T0, f, items + BZ)), {"type": "lamp", "pos": [0.28, 7.5, 13.8], "light": 85, "reach": 34, "color": "#eef4ff", "flicker": 0}, *more))
STB = [PROJ(PC, PT, PF, p) for p in list(TIPS.values()) + [(1.75, 4.6, 11.0)]]
a = cue(29); E_ = 9999; f1, f2, f3 = T(29) + 3, T(30), T(31)   # after cue(): local times count from the shot that is open
S("photo", a, D, [SELFIE("nervous", talk=None, blink=False)], path([(PC, PT), (PC, PT)], PF), vfx=PHOTO(PC, PT, PF, BRACKET(*PROJ(PC, PT, PF, (-5.6, 2.6, -6.6)), 0.34, 0.17, show=[f1, f2]) + BRACKET(*PROJ(PC, PT, PF, (0, 2.3, 0)), 0.24, 0.15, show=[f2, f3]) + [q for k, (u, v) in enumerate(STB) for q in BRACKET(u, v, 0.11, 0.062, show=[f3 + 3 * k, E_])]), sfx=[snd("click", at=f, gain=-4) for f in (f1, f2)] + [snd("click", at=f3 + 3 * k, gain=-6) for k in range(5)], dress=False)
# ---- 18. "and only me.": closer on the photo
a = cue(32); P2, T2, F2 = (0.3, 6.6, 15.8), (0.05, 4.0, 5.0), 33; O_ = T(32, "only")
S("onlyme", a, D, [SELFIE("nervous", talk=None, blink=False)], path([(P2, T2), (P2, T2)], F2), vfx=PHOTO(P2, T2, F2, BRACKET(*PROJ(P2, T2, F2, (0.05, 4.6, 9.5)), 0.42, 0.2, pop=O_)), sfx=[snd("click", at=O_, gain=-2), snd("boom", at=O_, gain=-12)], dress=False)
# ---- 19. "I didn't want to look up.": they have come closer
a = cue(33); BK = {"mia": (-3.6, 6.4, 14), "leo": (-2.6, 3.5, 5), "zoe": (2.6, 3.5, -5), "max": (3.6, 6.4, -14)}
S("lookup", a, D, [CHAR(w + "dark", *BK[w], "hollowShock", (), [AT("standStill", 0), AT("headTip", -20)], blink=False, scale=1.22) for w in BK] + [K(0.0, 10.4, 2, "worried", [AT("standStill", 0), AT("tremble", 0), AT("readPhone", -12)], talk=True, look=[0.0, 0.06])],
  CAM(((0.5, 6.0, 18.2), (0.0, 4.4, 8.0)), ((0.4, 5.8, 16.8), (0.0, 4.5, 8.0)), fov=NORMAL, ap=0.003, at_=(0, 4.2, 10.6)), vfx=CAMP(props(PHONEP(0.05, 3.25, 12.4, 2, -38)), {"type": "lamp", "pos": [0.05, 4.0, 12.2], "light": 9, "reach": 5, "color": "#bcd8ff", "flicker": 0}, light=46), sfx=[FIRESND(-20), snd("riser_fear", at=0, gain=-8)], dress=False)
# ---- 20. "then the fire went out.": the logs are empty
a = cue(34); O_ = T(34, "out") + 3; _dead = FIRE(False); FALLEN = lambda: [i for (p, q) in (((-3.6, 0.12, 1.2), (-2.2, 0.12, 2.6)), ((-2.6, 0.12, -2.6), (-1.7, 0.12, -1.9)), ((2.9, 0.12, -2.4), (1.8, 0.12, -1.7)), ((3.4, 0.12, 1.6), (2.3, 0.12, 3.0))) for i in (LIMB(list(p), list(q), 0.1, "#a87848"), P("box", [q[0], 0.25, q[2]], [0.44, 0.44, 0.5], "#fff6e8", noCollide=True, rotY=30))]
_live = FIRE(True, 54, 2.8, 70)
S("fireout", a, DK, [], CAM(((0.2, 3.0, 9.6), (0, 2.4, 0.0)), ((0.1, 2.6, 8.0), (0, 2.3, 0.0)), fov=NORMAL, ap=0.002, at_=(0, 1.5, 0)),
  vfx=[props(FOREST(True), [i for w in ("mia", "leo", "zoe", "max") for i in SEATLOG(*SEATS[w])], FALLEN()), GROUNDLIFE, _dead[0], *GONE(_live[1:], O_), *FROM(_dead[1:], O_)], sfx=[dict(FIRESND(-10), dur=round(O_ / 30, 2)), snd("whoosh_air", at=O_ - 4, gain=-2), snd("hiss", at=O_, gain=-6)], dress=False)
# ---- 21. four smiles in the dark, one after the other
RIM = [{"type": "lamp", "pos": [0, 8.0, -7.0], "light": 120, "reach": 22, "color": "#5a86e0", "flicker": 0}, {"type": "lamp", "pos": [-7.5, 8, 1.0], "light": 60, "reach": 14, "color": "#5a86e0", "flicker": 0}, {"type": "lamp", "pos": [7.5, 8, 1.0], "light": 60, "reach": 14, "color": "#5a86e0", "flicker": 0}]
a = cue(35); X4 = [DARKONE("mia", -3.9, 1.6, 14), DARKONE("leo", -1.85, -2.4, 5, 1.7), DARKONE("zoe", 2.1, -5.3, -5, 1.85), DARKONE("max", 3.9, 1.6, -14)]; g_ = [2, 9, 16, 23]
S("smiles", a, DK, [x[0] for x in X4] + [K(0.0, 9.4, 0, "nervous", [AT("standStill", 0), AT("tremble", g_[3] + 6)], faces=[(word(35, "glowing"), "scream")], talk=None)], CAM(((0.3, 5.6, 20.0), (0, 5.2, 3.0)), ((0.2, 5.6, 18.2), (0, 5.4, 3.0)), fov=NORMAL, ap=0.001, at_=(0, 5, 5)),
  vfx=CAMP(props(*[[dict(i, show=[f, 9999]) for i in x[1]] for x, f in zip(X4, g_)]), FACELAMP(0.2, 3.4, 12.0, 9, "#a8ccff", 7), *RIM, fire=False), sfx=[snd("thud", at=f, gain=-6) for f in g_] + [snd("rumble", at=0, gain=-8)], dress=False)
# ---- 22. "you said it out loud."
a = cue(36); Y_ = lf(word(36, "you")); M4 = DARKONE("max", 1.6, 6.7, -14, 1.25, 26); TOT = round(_W[-1]["end"] * 30) - fr(a) + END; BLACK = TOT - 13
S("loud", a, DK, [M4[0], K(-1.0, 8.6, 14, "nervous", [AT("standStill", 0), AT("tremble", 0)], faces=[(word(36, "loud"), "scream")], talk=None, look=[0.05, 0.0])], path([((0.6, 5.2, 17.0), (0.15, 4.9, 7.0)), ((0.6, 5.4, 15.4), (0.4, 5.2, 7.0)), ((1.5, 5.9, 12.6), (1.5, 5.2, 7.0))], NORMAL),
  vfx=[dict(v, on=[0, BLACK]) if v["type"] == "lamp" else v for v in CAMP(props([dict(i, flicker=0.12) for i in M4[1]]), FACELAMP(-0.6, 3.6, 11.4, 8, "#a8ccff", 6), {"type": "lamp", "pos": [4.6, 7.4, 3.4], "light": 60, "reach": 13, "color": "#5a86e0", "flicker": 0}, fire=False)], sfx=[snd("rumble", at=0, gain=-10), snd("boom", at=BLACK, gain=-2)], dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, 1], "extent": 20})
story = {"audio": "audio/camp.wav", "hook": {"text": "DON'T SAY IT OUT LOUD", "highlight": "LOUD", "y": 0.1}, "names": [], "sfx": [], "endHoldFrames": END, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
