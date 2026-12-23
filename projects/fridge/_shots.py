# ==== fridge: "If your fridge knocks at 3 a.m., don't let it out." Rule series (script 2026-12-23). Opening C (owner, 2026-12-23). Word times are placeholders until the voice is recorded.
# World: Klerk's kitchen at 3 a.m.: warm yellow walls, checkered floor, red cabinets, a night window, and one tall mint fridge.
SCENES["kitchen"] = dict(set="nightField", setParams={"ground": {"dark": "#c8b8a0", "light": "#e0d0b8", "straw": "#e0d0b8", "strawCount": 0, "repeat": 60}, "houses": {"count": 0}, "groundY": -0.3}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 2], "extent": 26})
D = PREMIUM("kitchen", "inside", post={"exposure": 1.38, "grade": {"saturation": 1.05}}, lights={"hemi": {"sky": "#5a78b8", "ground": "#241c28", "intensity": 1.05}, "key": {"color": "#9ab4f0", "intensity": 1.3, "from": [-0.5, 0.6, 0.6], "shadow": True}}, env={"intensity": 0.25}, fog={"color": "#101830", "density": 0.004}, sky={"top": "#1a2450", "horizon": "#2a3870", "haze": "#3a4a80", "cloudCover": 0.0})
MINT, MINT2, CHROME = "#8fd8c4", "#72c4b0", "#e8eef4"
def CEIL(c, beam, lampx=0.0):
    """a ceiling with beams and an unlit hanging lamp, so the top of the frame belongs to the room"""
    it = [P("box", [0, 16.3, 4], [30, 0.5, 20], c, noShadow=True)] + [P("box", [0, 15.8, z], [30, 0.8, 0.9], beam, noShadow=True, tex={"kind": "wood", "tile": 3}) for z in (-3.2, 1.4, 6.0)]
    return it + [P("cyl", [lampx, 14.4, 0.6], [0.06, 3.2], "#1c1c22", noShadow=True), P("cyl", [lampx, 12.7, 0.6], [0.5, 1.0, 1.5], "#e8d8b0", noShadow=True), P("ball", [lampx, 12.2, 0.6], [0.45], "#5a5a68", noShadow=True)]
def ROOM():
    it = [P("box", [i * 3.0 - 12, 0.02, j * 3.0 - 3], [3.0, 0.1, 3.0], "#f4ead8" if (i + j) % 2 else "#d8584c", rough=0.45) for i in range(9) for j in range(9)]
    it += [P("box", [0, 18, -5.2], [30, 36, 0.6], "#f6c968", tex={"kind": "grit", "tile": 5, "strength": 0.7}), P("box", [0, 0.6, -4.8], [30, 1.2, 0.3], "#fff4e0")]
    it += [P("box", [s * 11.5, 18, 4], [0.6, 36, 20], "#eeb858", noShadow=True) for s in (-1, 1)]
    for s in (-1, 1):                                                              # cabinets, counter, wall cupboards, tiles
        x = s * 7.4
        it += [P("box", [x, 1.7, -3.4], [7.6, 3.4, 3.0], "#c84a40", tex={"kind": "wood", "tile": 3}), P("box", [x, 3.55, -3.3], [7.9, 0.35, 3.3], "#fff4e0", rough=0.3)]
        it += [P("box", [x + a, 2.4, -1.85], [1.4, 0.18, 0.15], CHROME, metal=0.9, rough=0.25) for a in (-2.4, 0, 2.4)]
        it += [P("box", [x, 10.4, -4.1], [7.6, 3.6, 1.8], "#c84a40", tex={"kind": "wood", "tile": 3})] + [P("box", [x + a, 9.4, -3.15], [0.18, 0.9, 0.15], CHROME, metal=0.9) for a in (-0.5, 0.5)]
        it += [P("box", [x - 3.2 + i * 1.6, 4.5 + j * 1.3, -4.85], [1.5, 1.2, 0.1], "#f8f4ea" if (i + j) % 3 else "#7cc4c0", rough=0.2) for i in range(5) for j in range(3)]
    it += [P("box", [-7.6, 7.6, -4.8], [4.6, 2.0, 0.3], "#fff4e0"), P("box", [-7.6, 7.6, -4.62], [4.0, 1.5, 0.1], "#1c2a5c", glow=0.3), P("ball", [-8.6, 7.8, -4.55], [0.34], "#fff4d0", glow=1.0)]
    it += [P("cyl", [6.2, 4.1, -3.0], [0.55, 0.8], "#f0a030"), P("cyl", [8.4, 4.0, -3.0], [0.45, 0.6], "#5a9ad0"), P("ball", [7.3, 4.1, -2.6], [0.4], "#e8402c"), P("box", [-6.0, 3.95, -2.8], [1.8, 0.35, 1.8], "#e0b878")]
    it += [P("cyl", [7.6, 7.7, -4.75], [1.2, 0.25], "#fffaf0", rotX=90, segments=40), P("box", [8.0, 7.7, -4.55], [0.8, 0.14, 0.06], "#1c1c22"), P("box", [7.6, 8.15, -4.55], [0.12, 0.9, 0.06], "#1c1c22")]
    return it + CEIL("#a87840", "#5a3a28", -4.2)
def FRIDGE(x, z, open_=0.0, w=5.4, h=10.4, d=3.0):
    """a tall round-cornered mint fridge; open_ = how far the door stands open, degrees. Cold light and food inside"""
    it = [P("box", [x, h / 2, z - d / 2 + 0.15], [w, h, 0.3], MINT2), P("box", [x - w / 2 + 0.15, h / 2, z], [0.3, h, d], MINT), P("box", [x + w / 2 - 0.15, h / 2, z], [0.3, h, d], MINT),
          P("box", [x, h - 0.15, z], [w, 0.3, d], MINT), P("box", [x, 0.35, z], [w, 0.7, d], MINT2), P("box", [x, h / 2, z - d / 2 + 0.35], [w - 0.6, h - 0.8, 0.1], "#dff6ff", glow=0.75, noShadow=True)]
    for k, yy in enumerate((2.6, 5.0, 7.4)):
        it += [P("box", [x, yy, z - 0.2], [w - 0.6, 0.12, d - 0.8], "#ffffff", rough=0.15)]
        it += [P("cyl", [x - 1.6 + j * 1.1, yy + 0.5, z - 0.6], [0.3, 0.9], ("#e8402c", "#f0b030", "#5f9a3e", "#ffffff")[(j + k) % 4]) for j in range(4)]
    a = math.radians(open_); hx, hz = x - w / 2, z + d / 2 + 0.2; cx, cz = hx + math.cos(a) * w / 2, hz + math.sin(a) * w / 2; rot = lambda u, v: (hx + math.cos(a) * u - math.sin(a) * v, hz + math.sin(a) * u + math.cos(a) * v)
    D_ = lambda u, v, yy, s, c, **kw: P("box", [round(rot(u, v)[0], 3), yy, round(rot(u, v)[1], 3)], s, c, rotY=-open_, **kw)
    it += [D_(w / 2, 0, h / 2, [w, h, 0.45], MINT, rough=0.3), D_(w / 2, 0.24, h * 0.66, [w - 0.1, 0.12, 0.05], MINT2), D_(w - 0.7, 0.55, h * 0.5, [0.3, 2.4, 0.35], CHROME, metal=0.9, rough=0.2)]
    if open_ < 90: it += [D_(1.4, 0.3, 7.8, [1.3, 1.6, 0.06], "#fffaf0"), D_(1.4, 0.34, 8.6, [0.4, 0.4, 0.1], "#e8402c"), D_(2.8, 0.3, 6.6, [0.9, 0.9, 0.08], "#f0b030")]
    return it
def SLICE(x, y, z, yaw=0): return [P("cyl", [x, y, z], [0.95, 0.22], "#ffcc50", segments=3, rotY=yaw, flat=True), P("cyl", [x, y + 0.16, z], [0.24, 0.1], "#c8382a"), P("cyl", [x + 0.25, y + 0.16, z + 0.3], [0.18, 0.1], "#c8382a")]
def KITCHEN(*extra): return [props(ROOM()), {"type": "lamp", "pos": [-5, 8, 11], "light": 9, "reach": 24, "color": "#a0b8f0"}] + list(extra)
def COLD(x, z): return {"type": "lamp", "pos": [x, 5, z], "light": 34, "reach": 17, "color": "#b8f0ff"}

SKIN, SKIN2, VOID, TOOTH = "#c4d4da", "#98acb8", "#06030a", "#f6f0d8"
def LIMB(a, b, t, c=SKIN):
    """a bone from point a to point b, t thick"""
    d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in d))
    return P("box", [round((a[i] + b[i]) / 2, 3) for i in range(3)], [t, t, round(L + t * 0.4, 3)], c, rotY=math.degrees(math.atan2(d[0], d[2])), rotX=-math.degrees(math.asin(d[1] / L)), order="YXZ", noCollide=True)
def HAND(w, to, s=1.0):
    """a palm at w with four long fingers curling towards `to` (a direction)"""
    it = [P("box", list(w), [0.8 * s, 0.8 * s, 0.5 * s], SKIN, noCollide=True)]
    for k in range(4):
        o = (k - 1.5) * 0.26 * s; m = [w[0] + to[0] * 1.0 * s + o * 1.5, w[1] + to[1] * 1.0 * s + 0.15, w[2] + to[2] * 1.0 * s + 0.3 * s]; e = [m[0] + to[0] * 0.7 * s, m[1] - 0.75 * s, m[2] + 0.25 * s]
        base = [w[0] + o, w[1], w[2] + 0.2 * s]; it += [LIMB(base, m, 0.2 * s), LIMB(m, e, 0.16 * s), LIMB(e, [e[0], e[1] - 0.3 * s, e[2]], 0.09 * s, VOID)]
    return it
def HEAD(x, y, z, s=1.0, tilt=14):
    """a long pale head, tipped to one side: black sockets with a white pinprick, a grin far too wide"""
    t = math.radians(tilt); R = lambda u, v, dz: [round(x + (u * math.cos(t) - v * math.sin(t)) * s, 3), round(y + (u * math.sin(t) + v * math.cos(t)) * s, 3), round(z + dz * s, 3)]
    B = lambda u, v, dz, sz, c, **kw: P("box", R(u, v, dz), [q * s for q in sz], c, rotZ=tilt, noCollide=True, **kw)
    it = [B(0, 0.25, 0, [2.3, 2.9, 1.7], SKIN), B(0, 1.8, -0.1, [1.9, 0.4, 1.5], SKIN2)]
    for u in (-0.55, 0.55): it += [B(u, 0.6, 0.86, [0.75, 0.85, 0.06], VOID), B(u * 0.82, 0.55, 0.92, [0.14, 0.14, 0.05], "#ffffff", glow=2.2, noShadow=True)]
    it += [B(0, -0.62, 0.86, [2.05, 0.78, 0.08], VOID)]
    for k in range(9): u = -0.88 + k * 0.22; it += [B(u, -0.33, 0.93, [0.13, 0.3 + 0.08 * (k % 2), 0.08], TOOTH), B(u + 0.08, -0.92, 0.93, [0.12, 0.24 + 0.1 * ((k + 1) % 2), 0.08], TOOTH)]
    for u in (-1.12, 1.12): it += [B(u, -0.36, 0.9, [0.35, 0.16, 0.06], VOID)]
    it += [B((k - 3.5) * 0.3, 1.5 - (k % 3) * 0.5, 0.9, [0.07, 1.3 + (k % 3) * 0.5, 0.05], "#1a1420") for k in (0, 1, 6, 7)]
    return it
def FACELIGHT(x, y, z, l=7): return {"type": "lamp", "pos": [x, y, z], "light": l, "reach": 7, "color": "#d8f4ff"}
def KLIGHT(x, z, l=6): return {"type": "lamp", "pos": [x, 3.0, z], "light": l, "reach": 8, "color": "#a8d8ff"}


_W = [dict(x, w=x["w"].replace('"', "")) for x in json.load(open(os.path.join(HERE, "words.json")))["words"]]
SENT = [0] + [i + 1 for i, w in enumerate(_W[:-1]) if w["w"][-1] in ".?!"]           # first word of every sentence
def sent(*first):
    """word index of the sentence that starts with these words"""
    low = [w["w"].lower().strip(".,?!") for w in _W]
    return next(i for i in SENT if low[i:i + len(first)] == list(first))
def CAM(a, b, fov=WIDE, ap=0.004, at_=None, shake=None):
    return DOF(path([a, b], fov, ease="easeInOutSine", shake=shake), ap, at=at_, maxblur=0.006)
def FACE(x, z, y=4.3, dist=8.6, side=0.4, push=1.0): return CAM(((x + side, y + 0.7, z + dist), (x, y - 0.2, z)), ((x + side * 0.6, y + 0.7, z + dist - push), (x, y, z)), fov=NORMAL, at_=(x, 4.9, z))
def K(x, z, yaw=0, face="neutralTalk", clips=(), faces=(), say=False, **kw): return KIT(x, z, yaw, face, faces, list(clips), talk=True if say else None, **kw)
def FRIDGEP(x=0.4, z=0.0, open_=0.0, *extra): return props(FRIDGE(x, z, open_), *extra)
ICE1, ICE2, ICE3 = "#f2fbff", "#cdeefb", "#a4dcf4"
def DOORMAP(x, z, open_=0.0, w=5.4, d=3.0):
    """(u across the door 0..w, y, v out of its face) -> a world position"""
    a = math.radians(open_); hx, hz = x - w / 2, z + d / 2 + 0.2
    return lambda u, y, v: [round(hx + math.cos(a) * u - math.sin(a) * v, 3), round(y, 3), round(hz + math.sin(a) * u + math.cos(a) * v, 3)]
def FERN(out, at_, yaw, rr, u, y, ang, L, wd, t0, speed, v, box, depth=0):
    """one frost feather on a flat face: a stem in short pieces that bends a little, barbs at 60 degrees that carry their own barbs"""
    n = max(3, int(L / 0.24)); seg = L / n
    for k in range(n):
        u2, y2 = u + math.cos(ang) * seg, y + math.sin(ang) * seg
        if not (box[0] < u2 < box[1] and box[2] < y2 < box[3]): return
        f = k / n; t = t0 + (k * seg) / speed; w_ = wd * (1 - 0.75 * f)
        out.append(P("box", at_((u + u2) / 2, (y + y2) / 2, v + rr.uniform(0, 0.02)), [round(seg * 1.15, 3), round(w_, 3), 0.05], (ICE1, ICE2)[k % 3 == 2], rotY=yaw, rotZ=round(math.degrees(ang), 1), order="YXZ", rough=0.2, glow=0.22, noCollide=True, noShadow=True, **({} if t0 is None or speed > 900 else {"pop": int(t)})))
        if depth < 2 and k > 0:
            for sd in (-1, 1): FERN(out, at_, yaw, rr, u2, y2, ang + sd * math.radians(58 + rr.uniform(-6, 6)), L * (0.46 if depth == 0 else 0.4) * (1 - 0.8 * f) * rr.uniform(0.75, 1.1), wd * 0.62, t + 1, speed, v + 0.012, box, depth + 1)
        u, y = u2, y2; ang += rr.uniform(-0.09, 0.09)
def ICICLE(pos, L, r=0.11, c=ICE2): return P("cyl", [pos[0], pos[1] - L / 2, pos[2]], [r, round(L, 3), 0.012], c, rough=0.1, glow=0.2, segments=6, flat=True, noCollide=True)
def RIME(x, z, open_=0.0, grow=None, seed=4, amount=1.0, w=5.4, h=10.4):
    """the frozen fridge door: a thick icy crust round its rim, feathers creeping in from it, icicles on the ledges. grow = frames until it has covered the door (None: already there)"""
    rr = __import__("random").Random(seed); at_ = DOORMAP(x, z, open_); it = []; box = (0.02, w - 0.02, 0.05, h - 0.02); v = 0.26; sp = 9999 if grow is None else 3.0 * amount / max(grow, 1) * 1.15
    pop = lambda t: {} if grow is None else {"pop": int(t)}
    rim = [(0.0, y / 10, 0.0) for y in range(2, 104, 3)] + [(w, y / 10, math.pi) for y in range(2, 104, 3)] + [(u / 10, h, -math.pi / 2) for u in range(1, 54, 3)] + [(u / 10, 0.1, math.pi / 2) for u in range(1, 54, 3)]
    for u, y, a in rim:                                                          # crust: overlapping chips, thick at the rim
        for k in range(2):
            d_ = rr.uniform(0, 0.26) * amount + k * 0.12; s_ = rr.uniform(0.16, 0.36) * (1 - 0.3 * k)
            it.append(P("box", at_(min(max(u + math.cos(a) * d_, 0.05), w - 0.05), min(max(y + math.sin(a) * d_ + rr.uniform(-0.1, 0.1), 0.1), h - 0.02), v - 0.02 + 0.03 * (1 - k)), [round(s_, 3), round(s_ * rr.uniform(0.6, 1.0), 3), 0.14 - 0.04 * k], (ICE1, ICE2, ICE1)[rr.randrange(3)], rotY=-open_, rotZ=rr.uniform(0, 90), order="YXZ", rough=0.35, glow=0.12, noCollide=True, noShadow=True, **pop(rr.uniform(0, 8))))
    starts = [(0.05, 9.9, -42, 3.4), (0.05, 8.0, 8, 2.1), (0.05, 6.3, -12, 2.5), (0.05, 4.3, 14, 2.6), (0.05, 2.2, 6, 2.2), (0.1, 0.4, 48, 3.2), (w - 0.05, 9.9, 222, 3.0), (w - 0.05, 7.9, 176, 1.9), (w - 0.05, 3.4, 170, 2.2), (w - 0.1, 0.4, 130, 3.0), (2.0, 10.3, -84, 1.9), (3.6, 10.3, -96, 1.6), (2.7, 0.15, 92, 2.0)]
    for u, y, a, L in starts: FERN(it, at_, -open_, rr, u, y, math.radians(a + rr.uniform(-6, 6)), L * amount, 0.12, 2 + rr.uniform(0, 5), sp, v + 0.03, box)
    for k in range(8): it.append(dict(ICICLE(at_(0.4 + k * 0.64 + rr.uniform(-0.25, 0.25), h * 0.66 - 0.02, 0.36), rr.choice([0.25, 0.4, 0.6, 1.1]) * amount, rr.uniform(0.06, 0.12)), **pop(10 + rr.uniform(0, 14))))
    for k in range(12): it.append(dict(ICICLE([x - w / 2 + 0.2 + k * 0.46, h - 0.25, z + 1.98] if open_ > 40 else at_(0.2 + k * 0.45, h - 0.1, 0.36), rr.choice([0.3, 0.5, 0.8, 1.4]) * amount, rr.uniform(0.08, 0.16)), **pop(6 + rr.uniform(0, 12))))
    return it
def SNOWGROUND(x, z, r=3.4, seed=8, n=26):
    """frost spilled on the floor in front of the door"""
    rr = __import__("random").Random(seed); it = []
    for k in range(n):
        a = rr.uniform(0, math.pi); q = r * rr.random() ** 0.7; s_ = 0.9 * (1 - q / (r * 1.25))
        it.append(P("cyl", [x + math.cos(a) * q * 1.1, 0.1 + 0.004 * k, z + math.sin(a) * q * 0.7], [round(max(0.18, s_), 3), 0.05], (ICE1, ICE2)[k % 2], segments=6, flat=True, rotY=rr.uniform(0, 60), rough=0.4, noCollide=True, noShadow=True))
    return it
def MIST(x, z, w=3.2, n=9, op=0.22, size=2.6): return {"type": "groundfog", "area": [x - w, z - 0.6, x + w, z + 2.8], "count": n, "size": size, "opacity": op, "color": "#dff4ff", "y": 0.7}
def WALLRIME(x, y, t0, seed=5):
    """frost bursting over the bedroom wall from behind her, one ring of feathers"""
    rr = __import__("random").Random(seed); it = []; at_ = lambda u, y_, v: [round(u, 3), round(y_, 3), round(-4.85 + v, 3)]
    for k in range(13):
        a = math.radians(-20 + k * 220 / 12 + rr.uniform(-5, 5)); FERN(it, at_, 0, rr, x + math.cos(a) * 1.2, y + math.sin(a) * 1.2, a, rr.uniform(5.5, 8.0), 0.17, t0 + rr.uniform(0, 5), 0.17, 0.05 + 0.01 * (k % 3), (-11, 11, 2, 15.5))
    return it
def SWING(x, z, a0, a1, f0, f1, *more, w=5.4, d=3.0, ease="easeOutQuad", amount=1, lair=True, spill=None):
    """the fridge with its frozen door really moving from a0 to a1 degrees open during frames f0-f1; `more` = extra door items built at a1"""
    all_ = FRIDGE(x, z, a1); body, door = LAIR(x, z) + (SPILL(x, z) if spill is None else TUMBLE(SPILL(x, z), spill) if spill >= 0 else []) if lair else all_[:21], all_[21:]; hinge = [round(x - w / 2, 3), 0, round(z + d / 2 + 0.2, 3)]
    door += RIME(x, z, a1, amount=amount) if amount else []; an = {"f0": f0, "f1": f1, "about": hinge, "from": {"rot": [0, a1 - a0, 0]}, "to": {"rot": [0, 0, 0]}, "ease": ease}
    return body + [dict(i, anim=an, noCollide=True) for i in door + list(more)]
def RATTLE(x, z, *hits, deg=5, light=False):
    """the closed door is hit from inside: on every knock it jumps ajar for 3 frames, the whole fridge hops, cold light flashes out of the gap"""
    it = []; t = 0; closed = FRIDGE(x, z, 0)
    hop = lambda k: [dict(i, pos=[i["pos"][0] + 0.07 * (-1) ** k, i["pos"][1], i["pos"][2] + 0.05]) for i in FRIDGE(x, z, deg)[:21] + FRIDGE(x, z, deg)[21:]]
    for k, h in enumerate(hits):
        it += [dict(i, show=[t, h]) for i in closed] + [dict(i, show=[h, h + 3], noCollide=True) for i in hop(k)]; t = h + 3
        if light: it += [P("box", [x + 2.8, 5.3, z + 1.95], [0.34, 9.9, 0.12], "#c8f6ff", glow=3.4, noShadow=True, noCollide=True, show=[h, h + 4])]
    return it + [dict(i, show=[t, 10 ** 6]) for i in closed]
def FLIP(fn, f0, f1, ease=lambda t: t * t * (3 - 2 * t)):
    """one drawn pose per frame: fn(0..1) -> items. For limbs that bend while they move"""
    out = []
    for f in range(f0, f1 + 1): out += [dict(i, show=[f if f > f0 else 0, f + 1 if f < f1 else 10 ** 6]) for i in fn(ease((f - f0) / (f1 - f0)))]
    return out
def MIX(a, b, t): return [a[i] + (b[i] - a[i]) * t for i in range(3)]
def CURVE(a, m, b, t): return MIX(MIX(a, m, t), MIX(m, b, t), t)
def REACH(t):
    """the long arm: from the edge of the door, up and over, down over his hair"""
    S0 = [2.5, 5.6, -0.2]; H = CURVE([3.0, 7.4, 3.4], [3.6, 9.6, 6.4], [-0.4, 8.6, 9.2], t); E = CURVE([3.0, 5.9, 1.4], [3.3, 7.6, 3.0], [3.6, 9.9, 4.4], t); M = MIX(S0, E, 0.5); M = [M[0] + 0.2, M[1] - 0.5 * t, M[2]]
    to = MIX([-0.3, 0.1, 0.3], [-0.5, -0.3, 0.25], t)
    return [LIMB(S0, M, 0.6), LIMB(M, E, 0.6), LIMB(E, H, 0.5), P("box", E, [0.75, 0.75, 0.75], SKIN2, noCollide=True)] + HAND(H, to, 1.15)
def COMING(items, off, f0, f1, ease="easeInOutSine"): return [dict(i, anim={"f0": f0, "f1": f1, "from": {"pos": list(off)}, "to": {"pos": [0, 0, 0]}, "ease": ease}) for i in items]
DARKSKIN = "#7c8e9a"
def LAIR(x, z=0.0, w=5.4, h=10.4, d=3.0):
    """the fridge after IT moved in: no whole shelf left, only snapped ends on the walls, frost and slime on the glowing back"""
    it = FRIDGE(x, z, 0)[:6]; it[5] = dict(it[5], color="#8fdcec", glow=0.5); N_ = dict(noCollide=True)
    for y, sd, L, tilt in ((7.9, -1, 0.9, -16), (7.6, 1, 0.6, 12), (5.2, 1, 0.8, 22), (4.9, -1, 0.6, -24), (2.4, -1, 0.9, 14), (2.7, 1, 0.7, -12)):
        it.append(P("box", [x + sd * (w / 2 - 0.3 - L / 2), y, z - 0.2], [L, 0.12, d - 0.9], "#f4fbff", rotZ=tilt, rough=0.15, **N_))
        it.append(P("box", [x + sd * (w / 2 - 0.3 - L - 0.1), y - math.sin(math.radians(tilt)) * -sd * L * 0.5, z + 0.3], [0.3, 0.1, 0.5], "#d8f0f8", rotZ=tilt + 35 * sd, rough=0.15, **N_))
    return it
def SPILL(x, z=0.0):
    """what it threw out: cans on their side, a snapped shelf and a milk puddle on the floor right of the fridge"""
    X, Z = x + 3.9, z + 2.7; N_ = dict(noCollide=True)
    it = [P("cyl", [X, 0.09, Z + 0.5], [1.1, 0.04], "#f8fbff", rough=0.1, **N_), P("cyl", [X + 0.8, 0.095, Z + 0.9], [0.6, 0.04], "#f8fbff", rough=0.1, **N_), P("box", [X - 0.2, 0.75, Z - 0.4], [0.75, 1.3, 0.75], "#f4f6fa", rotZ=78, rotY=24, **N_), P("box", [X + 1.0, 0.16, Z - 0.5], [2.0, 0.12, 1.3], "#eaf6fc", rotY=32, rotX=4, rough=0.15, **N_)]
    return it + [P("cyl", [X + a, 0.36, Z + b], [0.3, 0.9], c, rotX=90, rotY=0, rotZ=r, **N_) for a, b, c, r in ((-0.8, 0.9, "#e8402c", 40), (0.5, 1.5, "#f0b030", -25), (1.5, 0.7, "#5f9a3e", 70))]
def TUMBLE(items, f):
    """the spilled food flies out of the fridge from frame f and lands one piece after the other; the puddle spreads last"""
    out = []
    for k, i in enumerate(items):
        if k < 2: out.append(dict(i, show=[f + 13, 10 ** 6], anim={"f0": f + 13, "f1": f + 26, "from": {"scale": [0.1, 1, 0.1]}, "to": {"scale": [1, 1, 1]}, "ease": "easeOutQuad"}))
        else: out.append(dict(i, show=[f + k // 2, 10 ** 6], anim={"f0": f + k // 2, "f1": f + 11 + 2 * (k // 2), "from": {"pos": [-3.0, 3.4 + 0.5 * (k % 3), -2.0]}, "to": {"pos": [0, 0, 0]}, "ease": "easeInQuad"}))
    return out
def CLAW(edge, y, z, sd, s=1.0):
    """long fingers hooked round the edge of the fridge frame from inside. edge = x of the frame's outer face, sd = -1 left / 1 right"""
    it = [P("box", [edge - sd * 0.75 * s, y, z - 0.35], [0.9 * s, 1.5 * s, 0.7 * s], SKIN, noCollide=True)]
    for k in range(4):
        q = y + (1.5 - k) * 0.42 * s; it += [LIMB([edge - sd * 0.7 * s, q, z - 0.2], [edge - sd * 0.1, q + 0.08, z + 0.42], 0.27 * s), LIMB([edge - sd * 0.1, q + 0.08, z + 0.42], [edge + sd * 0.42 * s, q - 0.1, z + 0.05], 0.22 * s), LIMB([edge + sd * 0.42 * s, q - 0.1, z + 0.05], [edge + sd * 0.5 * s, q - 0.16, z - 0.35], 0.13 * s, VOID)]
    return it
def BEAST(x, head, s=1.0, tilt=-14, z=0.0, left=8.4, right=4.6, w=5.4, turn=None):
    """IT, folded up inside the fridge: hips and knees jammed against the walls, ribs, hunched shoulders, a long neck that carries the head out of the door, both hands holding the frame (None = that arm is drawn elsewhere)"""
    N_ = dict(noCollide=True); hx, hy, hz = head; sy = 5.6; it = []
    it += [P("box", [x, 1.6, z - 0.4], [2.6, 1.6, 1.5], DARKSKIN, **N_), P("box", [x + 0.1, 3.3, z - 0.5], [1.7, 2.4, 1.2], SKIN2, rotZ=-4, **N_), P("box", [x + 0.1, 5.0, z - 0.4], [3.0, 1.9, 1.5], SKIN2, rotZ=5, **N_)]
    it += [P("box", [x + 0.1, 4.45 + 0.42 * k, z + 0.38], [2.5 - 0.1 * abs(k - 1), 0.17, 0.12], SKIN, rotZ=5, **N_) for k in range(4)] + [P("box", [x + 0.1, 5.0, z + 0.4], [0.28, 1.8, 0.14], SKIN, rotZ=5, **N_)]
    for sd in (-1, 1): it += [LIMB([x + sd * 0.8, 1.7, z], [x + sd * 1.75, 4.1, z + 0.95], 0.72, SKIN2), LIMB([x + sd * 1.75, 4.1, z + 0.95], [x + sd * 1.3, 0.95, z + 1.0], 0.55), P("box", [x + sd * 1.75, 4.15, z + 1.0], [0.8, 0.7, 0.7], SKIN, **N_), P("box", [x + sd * 1.3, 0.95, z + 1.25], [0.8, 0.4, 1.2], SKIN, **N_)]
    n0, n1, n2 = [x + 0.1, sy + 0.2, z - 0.2], [x + (hx - x) * 0.4 - 0.2, (sy + hy) / 2 + 0.5, z + 0.35], [hx, hy - 0.5 * s, hz - 0.6 * s]
    it += [LIMB(n0, n1, 0.8, SKIN2), LIMB(n1, n2, 0.7, SKIN2)]
    for sd, y in ((-1, left), (1, right)):
        if y is None:
            it += [LIMB([x + sd * 1.4, sy, z - 0.1], [x + sd * 2.05, 7.2, z + 0.75], 0.6, SKIN2), LIMB([x + sd * 2.05, 7.2, z + 0.75], [x + sd * 1.75, 9.3, z + 0.2], 0.5), P("box", [x + sd * 1.7, 9.6, z + 0.25], [0.95, 0.4, 0.9], SKIN, **N_)]
            continue
        if y == 0: continue                                       # drawn elsewhere (it is reaching out)
        S0, E0, H0 = [x + sd * 1.4, sy, z - 0.1], [x + sd * 1.95, (sy + y) / 2 + (0.9 if y < sy else -0.6), z + 0.7], [x + sd * (w / 2 - 0.75), y, z + 1.15]
        it += [LIMB(S0, E0, 0.62, SKIN2), LIMB(E0, H0, 0.52)] + CLAW(x + sd * w / 2, y, z + 1.5, sd)
    hd = HEAD(hx, hy, hz, s, tilt)
    if turn: hd = [dict(i, anim={"f0": turn[0], "f1": turn[1], "about": n2, "from": {"rot": [0, 0, turn[2]]}, "to": {"rot": [0, 0, 0]}, "ease": "easeInOutSine"}) for i in hd]
    return it + hd
def TAPE(x, z):
    z_ = z + 2.12
    return [P("box", [x, y, z_], [6.0, 0.6, 0.06], "#d8b860", rotZ=r, noCollide=True) for y, r in ((7.4, 28), (7.4, -28), (4.6, 6), (2.6, -9))]
def TABLE(x, z):
    return [P("box", [x, 2.7, z], [5.6, 0.35, 2.6], "#a86a38", tex={"kind": "wood", "tile": 3})] + [P("box", [x + a, 1.3, z + b], [0.3, 2.6, 0.3], "#8a5228") for a in (-2.5, 2.5) for b in (-1.0, 1.0)]
def BEDROOM():
    it = [P("box", [0, 0.02, 3], [28, 0.1, 20], "#8a5c40", tex={"kind": "wood", "tile": 4}), P("box", [0, 18, -5.2], [30, 36, 0.6], "#6a6aa8", tex={"kind": "grit", "tile": 5, "strength": 0.7})]
    it += [P("box", [s * 11.5, 18, 4], [0.6, 36, 20], "#5c5c98", noShadow=True) for s in (-1, 1)]
    it += [P("box", [0, 1.0, -0.5], [11.4, 1.2, 5.0], "#6a3c28", tex={"kind": "wood", "tile": 3}), P("box", [0, 0.24, -0.5], [11.2, 0.42, 4.8], "#4a281c"), P("box", [0, 2.05, -0.5], [11.0, 0.9, 4.7], "#f4f0e8"), P("box", [-5.9, 2.9, -0.5], [0.5, 4.2, 5.2], "#6a3c28"),
           P("box", [-3.6, 2.8, -0.6], [2.6, 0.6, 3.0], "#ffffff")]
    it += [P("box", [6.6, 8.6, -4.8], [4.2, 4.6, 0.3], "#fff4e0"), P("box", [6.6, 8.6, -4.62], [3.6, 4.0, 0.1], "#22346a", glow=0.35), P("ball", [7.4, 9.6, -4.5], [0.55], "#fff4d0", glow=1.1),
           P("box", [6.6, 8.6, -4.5], [0.15, 4.0, 0.05], "#fff4e0")] + [P("box", [6.6 + s * 2.6, 8.6, -4.5], [0.9, 5.4, 0.25], "#c85a78") for s in (-1, 1)]
    it += [P("box", [-8.6, 1.4, -3.6], [2.4, 2.8, 2.0], "#6a3c28"), P("cyl", [-8.6, 3.3, -3.6], [0.2, 1.0], "#c8a060"), P("cyl", [-8.6, 4.2, -3.6], [0.6, 1.0, 1.0], "#f0c890"),
           P("box", [-3.0, 8.4, -4.82], [2.2, 2.8, 0.2], "#d8b040"), P("box", [-3.0, 8.4, -4.68], [1.8, 2.4, 0.1], "#8ac0d8"), P("box", [1.0, 9.0, -4.82], [1.8, 2.0, 0.2], "#d8b040"), P("box", [1.0, 9.0, -4.68], [1.4, 1.6, 0.1], "#f0a8b8")]
    it += [P("box", [1.5, 0.12, 5.0], [8.0, 0.12, 4.0], "#c85a5a", rough=0.9)]
    return it + CEIL("#54548c", "#3a3a68", 2.0)
BLANKET = lambda: [P("box", [2.1, 3.0, -0.5], [6.2, 1.7, 4.85], "#4a86b8", tex={"kind": "fabric", "tile": 3, "strength": 0.8}), P("box", [-0.95, 3.05, -0.5], [0.9, 1.75, 4.9], "#f4f0e8")]
def BEDSET():
    """mom lies in the bed on purpose, so the bed itself is left out of the no-trespassing check (Klerk's distance was checked with it in, 2026-12-23)"""
    return [dict(i, noCollide=True) if abs(i["pos"][0]) < 6.2 and i["pos"][1] < 3.3 and -0.7 < i["pos"][2] < -0.4 else i for i in BEDROOM() + BLANKET()]
def BED(*extra): return [props(BEDSET()), {"type": "lamp", "pos": [6, 9, 4], "light": 26, "reach": 26, "color": "#a8c4ff"}, {"type": "lamp", "pos": [-5, 8, 8], "light": 14, "reach": 20, "color": "#ffc890"}] + list(extra)
def MOMLIE(face="happyArcs", faces=()): return CHAR("mom", 2.6, -0.5, 90, face, faces, y=3.05, lean=-86, contactShadow=0.0, blink=False)
def WASHROOM():
    it = [P("box", [i * 3.0 - 12, 0.02, j * 3.0 - 3], [3.0, 0.1, 3.0], "#d8e4e4" if (i + j) % 2 else "#6a8a98", rough=0.4) for i in range(9) for j in range(9)]
    it += [P("box", [0, 18, -5.2], [30, 36, 0.6], "#7aa0a8", tex={"kind": "grit", "tile": 5, "strength": 0.7})] + [P("box", [s * 11.5, 18, 4], [0.6, 36, 20], "#6c9098", noShadow=True) for s in (-1, 1)]
    X, Z = 1.0, -1.4
    it += [P("box", [X, 3.1, Z], [6.0, 6.2, 4.0], "#eef2f4", rough=0.25), P("box", [X, 5.6, Z + 2.05], [5.6, 0.9, 0.12], "#c8d4dc"), P("cyl", [X - 1.9, 5.6, Z + 2.15], [0.3, 0.2], "#2a2a30", rotX=90),
           P("box", [X + 1.4, 5.6, Z + 2.15], [1.6, 0.5, 0.1], "#40e0b0", glow=0.9), P("cyl", [X, 2.7, Z + 2.05], [2.3, 0.3], "#aab6c0", rotX=90, metal=0.9, rough=0.25, segments=48),
           P("cyl", [X, 2.7, Z + 2.12], [1.9, 0.3], "#101c28", rotX=90, segments=48, rough=0.15)]
    it += [P("box", [-6.6, 2.4, -2.6], [4.0, 4.8, 3.6], "#dce4e8"), P("box", [6.8, 0.9, -2.4], [3.0, 1.8, 2.6], "#c8904a", tex={"kind": "wood", "tile": 2}), P("box", [6.8, 2.1, -2.4], [2.6, 0.9, 2.2], "#e8704a"),
           P("box", [6.2, 2.7, -2.0], [1.4, 0.6, 1.2], "#f4f0e8"), P("box", [0, 9.4, -4.3], [18, 0.35, 1.6], "#c8904a")]
    it += [P("cyl", [-6 + k * 2.3, 10.4, -4.3], [0.55, 1.5], ("#e8504a", "#4a90d8", "#f0c040", "#6ac080")[k % 4]) for k in range(6)]
    return it + CEIL("#587880", "#38505a", -2.0)
def WASH(*extra): return [props(WASHROOM()), {"type": "lamp", "pos": [-5, 9, 9], "light": 20, "reach": 24, "color": "#c8e0f8"}] + list(extra)
def WBEAST(taps=(), turn=None):
    """IT, folded into the drum: the head rolls over on its neck, the hand hits the glass on every tap"""
    arm, head, hand = [LIMB([0.5, 1.2, 0.9], [0.8, 2.2, 0.95], 0.5, DARKSKIN), LIMB([0.6, 1.15, 0.95], [1.9, 1.15, 1.05], 0.3, DARKSKIN), LIMB([1.9, 1.15, 1.05], [2.3, 2.0, 1.12], 0.26, SKIN2)], HEAD(0.95, 2.95, 0.6, 0.72, -14), HAND([2.3, 2.1, 1.15], (-0.12, 0.05, 0.12), 0.5)
    if turn: head = [dict(i, anim={"f0": turn[0], "f1": turn[1], "about": [0.8, 2.2, 0.6], "from": {"rot": [0, 0, turn[2]]}, "to": {"rot": [0, 0, 0]}, "ease": "easeInOutSine"}) for i in head]
    out = []; t = 0
    for h in taps:
        out += [dict(i, show=[t, h]) for i in hand] + [dict(i, show=[h, h + 3], pos=[i["pos"][0] - 0.12, i["pos"][1] + 0.22, i["pos"][2] + 0.3]) for i in hand]; t = h + 3
    return arm + head + out + [dict(i, show=[t, 10 ** 6]) for i in hand]
def peek(x, y, z, s=0.5, tilt=-10): return HEAD(x, y, z, s, tilt)

# 1. the hook: only a closed fridge, and something knocking from the inside
ORDER = [sent("if"), sent("mine"), sent("sweetie", "it's"), sent("that"), sent("my"), sent("so"), sent("a"), sent("nope"), sent("i", "slammed"), sent("the"), sent("then"), sent("from"), sent("okay"), sent("i", "ran"), sent("she"), sent("sweetie", "she")]
dur = lambda a, b: round(_W[b]["t"] * 30) - round(_W[a]["t"] * 30)
def span(i): a = ORDER[i]; return a, (dur(a, ORDER[i + 1]) if i + 1 < len(ORDER) else dur(a, len(_W) - 1) + 24)
a, n = span(0); at(a)
HK = [2, 10, lf(a + 3), lf(a + 3) + 8, lf(a + 9) + 2, n - 9]
S("hook", a, D, [K(-1.1, 9.4, 14, "nervous", [AT("gasp", HK[4])], faces=[(a + 9, "scream")])], CAM(((1.5, 5.0, 18.4), (-0.1, 5.6, 3.0)), ((1.1, 5.1, 16.6), (-0.3, 5.7, 3.0)), at_=(-0.6, 5.4, 7), shake=[{"f0": f, "f1": f + 6, "ampDeg": [0.5 + 0.12 * k, 0.5 + 0.12 * k], "mode": "alt"} for k, f in enumerate(HK)]),
  vfx=KITCHEN(props(RATTLE(1.4, 0.0, *HK, deg=10, light=True)), MIST(1.4, 2.2, op=0.16), FACELIGHT(0.4, 5.4, 13.4, 7), KLIGHT(-3.4, 13.0), KLIGHT(2.6, 7.0, 7)), sfx=[snd("knock", at=f, gain=12) for f in HK] + [snd("rumble", at=0, gain=-10)], dress=False)
def SHAKE(*fs, a=0.4): return [{"f0": f, "f1": f + 6, "ampDeg": [a, a], "mode": "alt"} for f in fs]
# 2. mine knocked last night
a, n = span(1); at(a); KN = round((_W[a + 3]["end"] - _W[a]["t"]) * 30) + 3
S("knock", a, D, [K(-2.0, 6.0, 30, "nervous", [AT("gasp", KN + 1)], faces=[(a + 3, "worried")])], CAM(((-0.6, 5.0, 17.4), (-0.4, 5.0, 2.0)), ((-0.3, 5.0, 15.2), (0.0, 5.2, 2.0)), shake=SHAKE(KN, KN + 8)),
  vfx=KITCHEN(props(RATTLE(1.6, 0.0, KN, KN + 8)), KLIGHT(-3.4, 10.0)), sfx=[snd("knock", at=KN, gain=15), snd("knock", at=KN + 8, gain=15)], dress=False)
# 3. "sweetie? it's cold in here": he listens at the door, frost creeping round its edge
a, n = span(2); at(a)
S("voice", a, D, [K(-1.7, 4.6, 34, "worried", look=[0.04, 0])], CAM(((0.6, 5.2, 14.6), (-0.4, 5.0, 3.0)), ((0.0, 5.2, 11.8), (-0.8, 5.0, 3.0)), fov=NORMAL),
  vfx=KITCHEN(FRIDGEP(1.8, 0.0, 0, RIME(1.8, 0.0, 0, grow=n - 14)), MIST(1.8, 2.6), KLIGHT(-3.6, 9.0), FACELIGHT(-0.6, 6.5, 4.2, 4)), sfx=[snd("hiss", at=2, gain=-14)], dress=False)
# 4. that was my mom's voice
a, n = span(3); at(a)
S("face", a, D, [K(-0.4, 7.6, 4, "nervous", faces=[(a + 3, "worried")])], FACE(-0.4, 7.6, dist=7.6),
  vfx=KITCHEN(FRIDGEP(2.6, -0.5, 0, RIME(2.6, -0.5, 0, amount=1)), KLIGHT(-3.0, 11.0)), sfx=[snd("rumble", at=0, gain=-12)], dress=False)
# 5. my mom was asleep upstairs
a, n = span(4); at(a)
S("asleep", a, D, [MOMLIE()], CAM(((3.2, 9.6, 12.4), (-0.8, 4.2, -0.5)), ((1.6, 8.8, 9.6), (-1.6, 4.0, -0.5))),
  vfx=[dict(v, items=[dict(i, bob=[0.07, 44]) if i["pos"][1] >= 2.95 and i["pos"][0] > -1.2 and abs(i["pos"][2] + 0.5) < 0.01 else i for i in v["items"]]) if v["type"] == "props" else v for v in BED(FACELIGHT(-2.4, 6.6, 1.0, 5))], sfx=[snd("snore", at=4, gain=-8)], dress=False)
# 6. so I opened it. just a crack: long fingers are already round the edge
a, n = span(5); at(a)
GRIP = [q for k in range(4) for q in (LIMB([3.5, 8.5 - k * 0.55, 3.1], [3.2, 8.45 - k * 0.55, 4.05], 0.26), LIMB([3.2, 8.45 - k * 0.55, 4.05], [2.1, 8.2 - k * 0.55, 3.8], 0.2), LIMB([2.1, 8.2 - k * 0.55, 3.8], [1.85, 8.1 - k * 0.55, 3.85], 0.12, VOID))]
OP = lf(a + 2)
S("crack", a, D, [K(0.7, 4.3, 100, "nervous", [AT("reachForwardL", 0), AT("tiptoe", OP), AT("holdHandleL", OP), AT("standStill", OP + 17), AT("holdHandleL", OP + 17)], path=[{"f": OP, "pos": [0.7, 4.3]}, {"f": OP + 16, "pos": [0.2, 5.9]}])], CAM(((5.4, 5.4, 16.0), (1.4, 5.4, 3.0)), ((5.2, 5.8, 12.6), (2.0, 6.0, 3.0))),
  vfx=KITCHEN(props(SWING(0.8, 0.0, 0, 22, OP, OP + 16, spill=-1), [dict(q, pop=lf(a + 4) + 3 + 4 * (k // 3)) for k, q in enumerate(GRIP)]), dict(COLD(2.6, 0.9), light=13), MIST(2.0, 2.6), FACELIGHT(4.6, 7.6, 6.4, 7), KLIGHT(-1.6, 9.6)), sfx=[snd("rope_creak", at=OP, gain=-6), snd("riser_fear", at=lf(a + 4), gain=-10)], dress=False)
# 7. a hand came out. way too long
a, n = span(6); at(a)
S("hand", a, D, [K(-1.5, 10.0, 14, "scream", [AT("gasp", 0)])], CAM(((0.8, 5.2, 19.0), (0.3, 5.4, 4.0)), ((0.2, 5.4, 16.4), (0.0, 5.6, 4.0))),
  vfx=KITCHEN(props(SWING(0.8, 0.0, 22, 40, 0, 10, ease="easeOutCubic", spill=-1)), props(FLIP(REACH, 2, lf(a + 6) + 6)), dict(COLD(1.4, -0.9), light=7, reach=12), MIST(1.6, 2.4), FACELIGHT(2.6, 5.6, 8.6, 10), KLIGHT(-3.8, 10.6)), sfx=[snd("riser_burst", at=0, gain=-6)], dress=False)
# 8. "nope"
a, n = span(7); at(a)
S("nope", a, D, [K(-1.5, 10.0, 6, "blank")], FACE(-0.9, 10.0, dist=9.6, push=0.5),
  vfx=KITCHEN(props(SWING(0.8, 0.0, 40, 74, 0, 9, ease="easeOutCubic", spill=3), BEAST(0.8, (1.3, 7.0, 2.3), 1.05, -14, left=None, right=0, turn=(3, 20, -46))), props(REACH(1.0)), dict(COLD(1.4, -0.9), light=7, reach=12), MIST(1.6, 2.4), FACELIGHT(2.6, 5.6, 8.6, 10), KLIGHT(-3.8, 14.0)), sfx=[snd("riser_burst", at=0, gain=-8)], dress=False)
# 9. I slammed it. taped it: both hands on the door, then every strip goes on with a slap of his arm
a, n = span(8); at(a); b_ = a + 5; n = dur(a, b_); HIT = [lf(a + 3) - 5 + 8 * k for k in range(4)]
STRIPS = [(5.6, 24), (5.6, -24), (7.6, 8), (3.4, -8)]
def STRIP(x, z, k, f=None):
    y, r = STRIPS[k]; t = P("box", [x, y, z + 2.12 + 0.03 * k], [6.0, 0.62, 0.06], "#e0bc58", rotZ=r, noCollide=True); c_, s_ = math.cos(math.radians(r)), math.sin(math.radians(r)); return t if f is None else dict(t, show=[f, 10 ** 6], anim={"f0": f - 1, "f1": f + 5, "from": {"pos": [-3 * c_, -3 * s_, 0], "scale": [0.02, 1, 1]}, "to": {"pos": [0, 0, 0], "scale": [1, 1, 1]}, "ease": "easeOutQuad"})   # pulled across from his hand
TAPED = lambda x, z: [STRIP(x, z, k) for k in range(4)]
S("tape", a, D, [K(-3.0, 4.9, 116, "grittedAngry", [AT("hammerHit", -1)] + [AT(("tapeR", "tapeL")[k % 2], HIT[k]) for k in range(4)])],
  CAM(((8.0, 5.8, 12.4), (-0.6, 5.2, 3.0)), ((6.6, 5.6, 11.0), (-0.5, 5.3, 3.0)), shake=SHAKE(3, *[h + 4 for h in HIT], a=0.3)),
  vfx=KITCHEN(props(SWING(1.4, 0.0, 70, 0, 0, 4, ease="easeInQuad"), [dict(i, show=[0, 5]) for i in BEAST(1.4, (1.7, 7.2, 0.6), 0.95, -14, left=None, right=None)], [STRIP(1.4, 0.0, k, HIT[k] + 4) for k in range(4)]), KLIGHT(1.6, 8.0, 12), FACELIGHT(5.6, 6.0, 7.4, 8)),
  sfx=[snd("boom", at=4, gain=-6)] + [snd("snap", at=h + 4, gain=-6) for h in HIT], dress=False)
# 10. pushed the table against it. the knocking stopped: he shoves, then turns to us
a = b_; at(a); T_ = lf(ORDER[9]); n = dur(a, ORDER[10])
S("push", a, D, [K(-9.7, 4.5, None, "grittedAngry", [AT("runLeaning", 0), AT("pushArms", 1), AT("standStill", T_ - 1), AT("walk", T_), AT("standStill", T_ + 7), AT("shrugOut", T_ + 9)], faces=[(ORDER[9], "smug")], path=[{"f": 0, "pos": [-9.7, 4.5]}, {"f": T_ - 3, "pos": [-5.2, 4.5]}, {"f": T_ + 7, "pos": [-4.6, 6.4]}])],
  CAM(((-2.4, 5.8, 18.4), (-3.4, 4.8, 3.0)), ((-1.7, 5.4, 16.2), (-2.5, 4.7, 3.4)), shake=SHAKE(T_ - 4)),
  vfx=KITCHEN(FRIDGEP(1.4, 0.0, 0, RIME(1.4, 0.0, 0, amount=1), TAPED(1.4, 0.0), SPILL(1.4), [dict(t, anim={"f0": 0, "f1": T_ - 3, "from": {"pos": [-4.5, 0, 0]}, "to": {"pos": [0, 0, 0]}, "ease": "linear"}) for t in TABLE(1.4, 4.4)]), KLIGHT(-4.4, 10.4)),
  sfx=[snd("rope_creak", at=2, gain=-10), snd("thud", at=T_ - 4, gain=-4), snd("clock_tick", at=T_ + 8, gain=-8), snd("clock_tick", at=T_ + 38, gain=-8)], dress=False)
# 11. then I heard it again. knock. knock
a, n = span(10); at(a)
S("again", a, D, [K(-0.3, 8.0, -16, "neutralTalk", [AT("gasp", lf(a + 6) + 1)], faces=[(a + 4, "worried"), (a + 5, "nervous")])], FACE(-0.3, 8.0, dist=8.4, side=-0.5, push=1.8),
  vfx=KITCHEN(FRIDGEP(2.8, -0.6, 0, RIME(2.8, -0.6, 0, amount=1), TAPED(2.8, -0.6), SPILL(2.8, -0.6)), KLIGHT(-3.2, 11.4)), sfx=[snd("knock", at=lf(a + 5), gain=9), snd("knock", at=lf(a + 6), gain=9)], dress=False)
# 12. from inside the washing machine
a, n = span(11); at(a)
S("washer", a, D, [K(-4.9, 3.0, 44, "scream", [AT("gasp", 0)])], CAM(((-1.2, 4.8, 16.2), (-1.5, 4.0, 0.6)), ((1.3, 3.4, 8.2), (1.1, 3.0, 0.6)), at_=(1.0, 3.0, 1.0)),
  vfx=WASH(props(WBEAST((n - 14, n - 6), (4, n - 16, 34))), FACELIGHT(1.0, 3.4, 3.4, 6), KLIGHT(-4.6, 9.0)), sfx=[snd("boom", at=4, gain=-9), snd("knock", at=n - 14, gain=8), snd("knock", at=n - 6, gain=8)], dress=False)
# 13. "okay. new plan"
a, n = span(12); at(a)
S("plan", a, D, [K(-1.9, 7.0, 6, "angryTalk", [AT("pointUp", lf(a + 1))], say=True)], FACE(-1.2, 7.0, dist=9.6),
  vfx=WASH(props(WBEAST((), (2, 26, 22))), FACELIGHT(1.0, 3.4, 3.4, 6), KLIGHT(-4.0, 10.8)), sfx=[snd("whoosh_quick", at=lf(a + 1), gain=-8)], dress=False)
# 14. I ran upstairs and woke up mom
a, n = span(13); at(a)
WK = lf(a + 4)
def SHAKEN(v, f): return dict(v, items=[q for i in v["items"] for q in ([dict(i, show=[0, f]), dict(i, pos=[i["pos"][0], i["pos"][1] + 0.08, i["pos"][2]], show=[f, 10 ** 6], bob=[0.08, 6])] if i["pos"][1] >= 2.95 and i["pos"][0] > -1.2 and abs(i["pos"][2] + 0.5) < 0.01 else [i])]) if v["type"] == "props" else v
S("run", a, D, [K(8.4, 6.0, None, "scream", [AT("walk", 0), AT("reachForward", WK - 2), AT("standStill", WK + 1), AT("holdReachR", WK + 1), AT("tremble", WK + 3)], path=[{"f": 0, "pos": [8.4, 6.0]}, {"f": WK - 4, "pos": [2.3, 5.0]}, {"f": WK + 1, "pos": [1.7, 4.3]}]), MOMLIE()], CAM(((3.4, 7.6, 17.0), (0.6, 4.6, 1.0)), ((-0.6, 7.8, 12.8), (-0.4, 4.0, 1.0))),
  vfx=[SHAKEN(v, WK) for v in BED(FACELIGHT(-2.4, 6.6, 1.0, 5), KLIGHT(1.6, 9.0))], sfx=[snd("whoosh_quick", at=2, gain=-8), snd("thud", at=WK, gain=-10)], dress=False)
# 15. she opened one eye and smiled: from above the blanket, looking down at her
a, n = span(14); at(a)
S("smile", a, D, [MOMLIE("happyArcs", [(a + 1, "oneEye"), (a + 5, "bigHappy")])], CAM(((1.0, 10.4, -0.5), (-2.0, 3.6, -0.5)), ((-0.2, 8.6, -0.5), (-2.2, 3.6, -0.5)), fov=NORMAL, ap=0.002),
  vfx=BED(FACELIGHT(-0.6, 6.4, 0.8, 5)), sfx=[snd("riser_fear", at=0, gain=-7)], dress=False)
# 16. "sweetie," she said. "why is it so cold in here?": it was never mom. The long arms come out of the bed
a, n = span(15); END = 24; at(a); MX, MZ = 2.0, -0.6
UNFOLD = lambda items, sd, f0, f1: [dict(i, anim={"f0": f0, "f1": f1, "about": [MX + sd * 1.7, 5.2, -0.2], "from": {"rot": [0, 0, -sd * 110], "pos": [-sd * 1.6, -5.4, -4.6]}, "to": {"rot": [0, 0, 0], "pos": [0, 0, 0]}, "ease": "easeInOutSine"}, bob=[0.1, 46, 0.2 * sd]) for i in items]
ARMS = UNFOLD([LIMB([MX - 1.7, 5.2, -0.2], [-0.7, 10.6, 1.2], 0.55), LIMB([-0.7, 10.6, 1.2], [-1.1, 8.6, 4.2], 0.45)] + HAND([-1.1, 8.4, 4.4], (0.1, -0.3, 0.35), 1.1), -1, lf(a + 1) + 4, lf(a + 3) + 6) + UNFOLD([LIMB([MX + 1.7, 5.2, -0.2], [4.4, 9.8, 1.0], 0.55), LIMB([4.4, 9.8, 1.0], [2.9, 6.0, 4.4], 0.45)] + HAND([2.8, 5.8, 4.6], (-0.35, -0.2, 0.4), 1.1), 1, lf(a + 1) + 14, lf(a + 3) + 16)
S("cold", a, D, [CHAR("momcold", MX, MZ, -6, "hollowShock", talk=True, y=-0.6, lean=6, blink=False, scale=1.65), K(-0.7, 5.6, 14, "scream")],
  CAM(((1.0, 5.4, 18.0), (0.8, 5.8, 1.0)), ((0.7, 5.8, 13.6), (0.9, 6.2, 0.4)), at_=(MX, 6.6, 0.2)),
  vfx=BED(props(ARMS, WALLRIME(2.6, 6.0, lf(a + 3)), [ICICLE([-3.6 + k * 0.62, 2.0, 1.95], 0.4 + 0.5 * ((k * 7) % 5) / 5, 0.12) for k in range(14)]), MIST(1.6, 4.2, 4.2, 10, 0.1, 2.0), FACELIGHT(1.6, 5.6, 4.0, 8), KLIGHT(-1.6, 9.6)), sfx=[snd("hiss", at=0, gain=-10), snd("boom", at=lf(a + 6), gain=-8)], dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, 3], "extent": 24})
story = {"audio": "audio/fridge.wav", "hook": {"text": "DON'T LET IT OUT", "highlight": "OUT", "y": 0.1}, "names": [], "sfx": [], "endHoldFrames": END, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
