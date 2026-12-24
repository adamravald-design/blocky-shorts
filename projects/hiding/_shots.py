# ==== hiding (creature test, 2026-12-24): the giant is not asleep, he is hiding. World taken from the mountain short.  Made-up story lane (2026-12-22, owner picked idea 4). No skydive: starts on word 0.
# World: a green mountain village on the chest of a giant of rock and grass (vfx/giant.ts, new). Everybody walks in socks.
SCENES["giant"] = dict(set="nightField", setParams={"ground": {"dark": "#4c6a3a", "light": "#6e8c4c", "straw": "#6e8c4c", "strawCount": 0, "repeat": 60}, "houses": {"count": 0}, "groundY": -46.4}, look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -14], "extent": 62})
SUNRISE = {"sky": {"top": "#6f93cc", "horizon": "#ffd2a2", "haze": "#ffe0ba", "cloudLight": "#fff2dc", "cloudDark": "#c89aa0"}, "fog": {"color": "#f2d2b4", "density": 0.0017},
           "lights": {"key": {"color": "#ffe2b4", "intensity": 2.5, "from": [0.62, 0.62, 0.72]}}, "post": {"exposure": 0.9, "grade": {"saturation": 1.08}}, "env": {"sun": {"color": "#ffdca0", "gain": 7}}}
D = PREMIUM("giant", "day", **SUNRISE)
SCENES["giantn"] = SCENES["giant"]
N_ = PREMIUM("giantn", "day", sky={"top": "#1c2a52", "horizon": "#5a6a9a", "haze": "#6a7aa8", "cloudLight": "#8a9ac8", "cloudDark": "#3a4a78"}, fog={"color": "#4a5a88", "density": 0.0022},
             lights={"hemi": {"sky": "#a8b8f0", "ground": "#4a4a5a", "intensity": 0.75}, "key": {"color": "#b8c8ff", "intensity": 1.5, "from": [-0.5, 0.7, 0.6]}}, post={"exposure": 0.95, "grade": {"saturation": 1.1}}, env={"intensity": 0.6, "sun": {"color": "#c0d0ff", "gain": 3}})
BREATH = {"amp": 0.7, "period": 96, "phase": 0.0}
FACE_Z = -64.0                                                                         # the front of his face; eyes at y 26, mouth at y 7
def GIANT(heave=BREATH, eyes=0, mouth=0, **kw):
    k = lambda v: v if isinstance(v, list) else [[0, v]]
    return {"type": "giant", "eyes": k(eyes), "mouth": k(mouth), "gaze": kw.pop("gaze", [[0, 0, 8]]), "heave": heave, **kw}
def SNORE(n=9, on=None): return [{"type": "steam", "pos": [sx * 3.4, 12.0, FACE_Z + 7], "count": n, "spread": 5, "rise": 9, "size": 5.0, "period": 60, "color": "#fff4e6", "opacity": 0.3, "still": True, **({"on": on} if on else {})} for sx in (-1, 1)]
FAR = [P("hills", [-60, -47, -290], [1100, 74, 150], "#5c8046", color2="#94ac70", seed=5, noShadow=True), P("hills", [150, -47, -430], [1400, 210, 220], "#5f7090", color2="#8494ae", snow=0.42, seed=12, noShadow=True)] + [P("hills", [sx * 250, -47, 20], [900, 90, 170], "#5c8046", color2="#94ac70", rotY=90, seed=8 + sx, noShadow=True) for sx in (-1, 1)]
def MIST(): return [{**props(FAR), "still": True}] + [{"type": "steam", "pos": [x_, -30, z_], "count": 7, "spread": 60, "rise": 5, "size": 26, "period": 260, "color": "#fff0dc", "opacity": 0.22, "still": True} for x_, z_ in ((-96, -20), (98, -30), (-80, 90), (84, 100))]

NTAG = [0]
def TAG(items): NTAG[0] += 1; return [dict(i, asset=f"home{NTAG[0]}") for i in items]    # one built thing: its parts may touch each other
WOODS = {"kind": "wood", "tile": 3}
def CHALET(x, z, w=8, d=6.4, h=4.4, yaw=0, seed=1, wall="#a8703e", roof="#6f8f46", lit=False):
    """a mountain cottage: stone foot, timber walls, a deep turf or shingle roof, flower boxes, a balcony rail, a stone chimney"""
    q = _rot(x, z, yaw); rr = __import__("random").Random(seed); B = lambda lx, y, lz, size, c, **k: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], size, c, rotY=yaw, **k)
    it = [B(0, 0.6, 0, [w + 0.4, 1.2, d + 0.4], "#a09a8c", tex={"kind": "stone", "tile": 2.2}), B(0, 1.2 + h / 2, 0, [w, h, d], wall, tex={"kind": "wood", "tile": 2.4})]
    it += [B(sx * w / 2, 1.2 + h / 2, sz * d / 2, [0.44, h, 0.44], "#6e4526", tex=WOODS) for sx in (-1, 1) for sz in (-1, 1)] + [B(0, 1.2 + h * 0.98, sz * d / 2, [w + 0.2, 0.36, 0.36], "#6e4526", tex=WOODS) for sz in (-1, 1)]
    it += [B(-w * 0.2, 2.55, d / 2 + 0.08, [1.7, 2.9, 0.18], "#5a3820", tex=WOODS), B(-w * 0.2 + 0.5, 2.5, d / 2 + 0.22, [0.16, 0.16, 0.16], GILT, metal=0.9), B(-w * 0.2, 0.45, d / 2 + 0.7, [2.2, 0.5, 1.0], "#b0a898", tex={"kind": "stone", "tile": 1.6})]
    glow = dict(glow=0.9) if lit else dict(rough=0.25)
    for lx, wy in ((w * 0.27, 3.5),): it += [B(lx, wy, d / 2 + 0.06, [1.6, 1.5, 0.14], "#ffd890" if lit else "#3a4c5c", **glow), B(lx, wy, d / 2 + 0.14, [0.12, 1.5, 0.08], "#f0e6d0"), B(lx, wy, d / 2 + 0.14, [1.6, 0.12, 0.08], "#f0e6d0"), B(lx, wy - 0.98, d / 2 + 0.36, [1.9, 0.42, 0.56], "#7a4c2a", tex=WOODS)] + \
        [P("ball", [q(lx + o, d / 2 + 0.38)[0], wy - 0.68, q(lx + o, d / 2 + 0.38)[1]], [0.24], rr.choice(["#e84a5a", "#ffd24a", "#ff8ab0", "#ffffff"]), detail=2, soft=True) for o in (-0.7, -0.35, 0, 0.35, 0.7)] + [B(lx + sd * 1.1, wy, d / 2 + 0.1, [0.5, 1.6, 0.12], ("#3f7a6a", "#b8503a", "#3a5c8e")[seed % 3], tex=WOODS) for sd in (-1, 1)]
    it += GABLE(x, 1.2 + h, z, w, d, yaw, roof, wall, over=1.2, tex={"kind": "strata", "tile": 0.9, "color2": "#5c8238" if roof == "#7fa850" else "#8a4028", "strength": 1.2}, fascia="#5e3c22")
    cx, cz = q(w * 0.28, -d * 0.2); it += [P("box", [cx, 1.2 + h + d / 2 + 0.6, cz], [1.2, d / 2 + 2.6, 1.2], "#9a948a", tex={"kind": "stone", "tile": 1.4}, rotY=yaw), P("box", [cx, 1.2 + h + d * 0.75 + 2.0, cz], [1.5, 0.3, 1.5], "#7e786e", rotY=yaw)]
    return it
def SOCKLINE(x0, z0, x1, z1, y=5.2, n=7, seed=1):
    """a washing line full of socks between two poles"""
    rr = __import__("random").Random(seed); yaw = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); L = math.hypot(x1 - x0, z1 - z0); it = [P("cyl", [a, y / 2, b], [0.13, y + 0.4, 0.16], "#7a5030", tex="wood") for a, b in ((x0, z0), (x1, z1))]
    it.append(P("cyl", [(x0 + x1) / 2, y, (z0 + z1) / 2], [0.035, L], "#efe6d0", rotZ=90, rotY=yaw, order="YXZ", noCollide=True))
    for k in range(n):
        t = (k + 0.7) / (n + 0.4); a, b = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t; c = ["#ff8a3c", "#5ac8f0", "#f05a4a", "#f2e25a", "#8ad05a", "#e85a8a", "#ffffff"][(k + seed) % 7]; r = _rot(a, b, yaw); fx, fz = r(0.2, 0)
        it += SWAY([P("box", [a, y - 0.62, b], [0.42, 1.2, 0.2], c, rotY=yaw, tex={"kind": "fabric", "tile": 0.6}, noCollide=True), P("box", [a, y - 0.16, b], [0.46, 0.24, 0.24], "#fff6e8", rotY=yaw, noCollide=True), P("box", [fx, y - 1.2, fz], [0.78, 0.36, 0.24], c, rotY=yaw, tex={"kind": "fabric", "tile": 0.6}, noCollide=True)], 5, 62, k * 0.17, [a, y, b])
    return it
def ROPE_BRIDGE(p0, p1, sag=2.2, w=2.6):
    (x0, y0, z0), (x1, y1, z1) = p0, p1; L = math.hypot(x1 - x0, z1 - z0); yaw = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); n = int(L / 0.95); it = []; at_ = lambda t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - sag * 4 * t * (1 - t), z0 + (z1 - z0) * t); r = math.radians(yaw)
    for k in range(n + 1): a = at_(k / n); it.append(P("box", list(a), [0.7, 0.16, w], ("#a8784a", "#8e6238", "#b88a58")[k % 3], rotY=yaw, tex=WOODS, soft=True))
    for sd in (-1, 1):
        o = (sd * w / 2 * math.sin(r), sd * w / 2 * math.cos(r))
        for k in range(12):
            a, b = at_(k / 12), at_((k + 1) / 12); it.append(dict(SPAR([a[0] + o[0], a[1] + 1.9, a[2] + o[1]], [b[0] + o[0], b[1] + 1.9, b[2] + o[1]], 0.12, "#e2cfa0"), soft=True)); it.append(P("box", [a[0] + o[0], a[1] + 0.95, a[2] + o[1]], [0.07, 1.9, 0.07], "#e2cfa0", soft=True))
        for e in (p0, p1): it.append(P("cyl", [e[0] + o[0], e[1] + 1.1, e[2] + o[1]], [0.22, 3.0, 0.26], "#6e4526", tex="bark", soft=True))
    return it
def WELL(x, z):
    return [TURN([x, 0, z], [[1.0, 0], [1.6, 0], [1.6, 1.5], [1.75, 1.5], [1.75, 1.8], [1.0, 1.8]], "#a8a294", tex={"kind": "stone", "tile": 1.6})] + [P("box", [x + s * 1.45, 3.1, z], [0.26, 3.2, 0.26], "#6e4526", tex=WOODS) for s in (-1, 1)] + GABLE(x, 4.6, z, 3.0, 2.0, 0, "#6f8f46", None, over=0.4, fascia="#5e3c22", tex={"kind": "strata", "tile": 0.8, "color2": "#4f6e34", "strength": 1}) + [P("cyl", [x, 3.9, z], [0.12, 2.8], "#8a5c3a", rotZ=90, tex="wood")]
def FLAGS(): return [P("box", [0.5 * math.sin(k * 2.1), 0.05, 20 - k * 2.05], [2.5 + 0.5 * math.sin(k * 1.7), 0.1, 1.7], ("#e6dcc6", "#d2c8b2", "#f0e6d0")[k % 3], rotY=8 * math.sin(k * 3.3), tex={"kind": "stone", "tile": 2.4}, noCollide=True) for k in range(28)]
HOMES = [(-19, 6, 82, "#d09a5c", "#7fa850"), (-20.5, -8, 70, "#e0b074", "#c0603c"), (-17.5, -23, 48, "#c48c50", "#7fa850"), (19, 4, -80, "#e0b074", "#c0603c"), (20.5, -10, -70, "#d09a5c", "#7fa850"), (17.5, -25, -46, "#d8a468", "#c0603c")]
def TOWN(seed=1, avoid=(), lit=False, near=True):
    """the village on his chest: chalets down both sides of a flagstone path that leads to his chin. Stage round (0, 4), camera looks toward -z"""
    it = []; ok = lambda a, b, r=2.0: all(math.hypot(a - p, b - q) > r + c for p, q, c in avoid)
    for k, (x, z, yaw, wall, roof) in enumerate(HOMES): it += TAG(CHALET(x, z, 8 + (k % 3) * 0.6, 6.4, 4.2 + (k % 2) * 0.7, yaw, seed=k + 1, wall=wall, roof=roof, lit=lit))
    it += FLAGS()
    for k, g in enumerate((WELL(-9.8, -14), SOCKLINE(8.6, -17.5, 15.4, -14.0, seed=2), SOCKLINE(-14.5, 13.5, -8.4, 15.5, seed=5), CASK(10.8, -6.4), CASK(12.2, -5.8, 1.4, 0.52), CRATE(-11.4, -4.6, 1.5, ry=14), CRATE(-11.0, -2.8, 1.1, ry=-20), BASKET(10.6, 1.2, 0.7, 0.7, "#c84a34"), BASKET(12.2, 2.5, 0.62, 0.62, "#8aa84a"), HAYSTACK(12.6, 13.4, 0.9))):
        m = g[0]["pos"]; n = g[1]["pos"] if len(g) > 1 else m
        if near and ok(m[0], m[2]) and ok(n[0], n[2]): it += TAG(g)
    for k, (tx, tz, R, H, f) in enumerate([(-27, 0, 3.2, 9, 0), (27, -3, 3.4, 9.5, 0), (-26, -16, 2.6, 11, 1), (26.5, -18, 2.6, 12, 1), (-12, -33, 2.6, 11, 1), (12.5, -34, 2.8, 12, 1), (-24.5, 15, 3.0, 8.5, 0), (24.5, 14, 3.0, 8.5, 0)]):
        if ok(tx, tz, 3): it += [dict(i, form="pine", colors=["#2f5a34", "#3f6e3c", "#26492c", "#4f7f42"]) if f else i for i in TREE(tx, tz, R, H, ABBEY_OAKS, seed=k + 3, count=2600)]
    it += ROPE_BRIDGE((-24, 0.2, -28), (-45, 3.4, -52)) + ROPE_BRIDGE((24, 0.2, -30), (45, 3.4, -54)) + [i for a, b in ((-5.6, -11), (5.6, -22), (-5.6, -30), (5.8, 9.5)) if near and ok(a, b, 1) for i in TAG(LAMP_POST(a, b, lit=True, h=4.6))]
    v = [props(it), SCATTER([-27, -38, 27, 22], 2300, ("grass", "grass", "grass", "flower"), (0.5, 1.2), seed=seed + 3, avoid=[(0, zz, 2.6) for zz in range(-36, 24, 3)] + [(a, b, min(c, 3)) for a, b, c in avoid])]
    if near: v += [{"type": "steam", "pos": [_rot(x, z, yaw)(2.3, -1.3)[0], 11.6, _rot(x, z, yaw)(2.3, -1.3)[1]], "count": 5, "spread": 1.0, "rise": 5, "size": 1.3, "color": "#fff2e2", "opacity": 0.32} for x, z, yaw, *_ in HOMES[1:5:3]]
    return v
def WORLD(seed=1, avoid=(), lit=False, near=True, snore=True, heave=BREATH, **g): return [GIANT(heave, **g)] + TOWN(seed, avoid, lit, near) + (SNORE() if snore else []) + MIST()
def PAN(x, y, z, yaw=0, bacon=3, egg=True, tilt=0, **kw):
    """a cast-iron pan built round its middle; the handle points along local -z (toward whoever holds it when they face +z)"""
    q = _rot(x, z, yaw); T = lambda pr, c, **k: TURN([x, y, z], pr, c, **{**kw, **k}); it = [T([[0, 0], [1.05, 0], [1.3, 0.34], [1.2, 0.34], [1.0, 0.09], [0, 0.09]], "#2c2c32", metal=0.6, rough=0.42, name="PAN")]
    hx, hz = q(0, -1.62); it.append(P("box", [hx, y + 0.26, hz], [0.28, 0.16, 0.85], "#7a4c2a", rotY=yaw, tex=WOODS, name="PAN", **kw))
    for k in range(bacon): it += BACON(*[round(v, 3) for v in (q(-0.42 + 0.36 * k, 0.1)[0], y + 0.14, q(-0.42 + 0.36 * k, 0.1)[1])], yaw=yaw + 6 * (k - 1), **kw)
    if egg: ex, ez = q(0.55, 0.35); it += [P("cyl", [ex, y + 0.13, ez], [0.4, 0.07, 0.42], "#fffaf0", rough=0.4, noShadow=True, name="PAN", **kw), P("ball", [ex, y + 0.17, ez], [0.17, 0.12, 0.17], "#ffb81e", detail=2, rough=0.3, name="PAN", **kw)]
    return it
def BACON(x, y, z, yaw=0, L=1.3, w=0.28, s=1.0, **kw):
    """one wavy strip lying along local z: red meat with two pale stripes of fat"""
    q = _rot(x, z, yaw); it = []; n = 9
    for k in range(n):
        lz = (k - (n - 1) / 2) * L * s / n; h = 0.07 * s * math.sin(k * 1.55); tl = 24 * math.cos(k * 1.55)
        for lx, ww, c in ((0, w, "#c8402c"), (-w * 0.24, w * 0.2, "#ffdcc0"), (w * 0.3, w * 0.22, "#ffd0b0")): px, pz = q(lx * s, lz); it.append(P("box", [round(px, 3), round(y + h, 3), round(pz, 3)], [ww * s, (0.075 if c == "#c8402c" else 0.105) * s, L * s / n * 1.16], c, rotX=-tl, rotY=yaw, order="YXZ", rough=0.45, noShadow=s < 1.5, name="BACON", **kw))
    return it
def DOG(x, z, yaw=0, s=1.0, fur="#c8884a", mouth=None):
    q = _rot(x, z, yaw); B = lambda lx, y, lz, size, c, **k: P("box", [round(q(lx * s, lz * s)[0], 3), y * s, round(q(lx * s, lz * s)[1], 3)], [v * s for v in size], c, rotY=yaw, name="DOG", **k); cream = "#f4e4c8"
    it = [B(0, 1.25, 0, [1.15, 1.05, 2.1], fur), B(0, 0.98, 0.3, [1.18, 0.5, 1.2], cream)] + [B(sx * 0.36, 0.42, sz, [0.36, 0.85, 0.36], fur) for sx in (-1, 1) for sz in (-0.75, 0.72)] + [B(sx * 0.36, 0.14, sz + 0.05, [0.44, 0.28, 0.52], c) for sx, sz, c in ((-1, -0.75, "#5ac8f0"), (1, -0.75, "#f05a4a"), (-1, 0.72, "#f2e25a"), (1, 0.72, "#ff8a3c"))]
    it += [B(0, 2.25, 1.15, [1.3, 1.15, 1.1], fur), B(0, 2.02, 1.85, [0.72, 0.56, 0.6], cream), B(0, 2.24, 2.16, [0.3, 0.2, 0.12], "#1a1414"), B(0, 1.62, 1.0, [1.2, 0.2, 0.9], "#c8302a"), B(0, 1.5, 1.5, [0.24, 0.24, 0.1], GILT, metal=0.9)]
    it += [B(sx * 0.34, 2.5, 1.71, [0.2, 0.26, 0.06], "#1a1414") for sx in (-1, 1)] + [B(sx * 0.62, 2.55, 1.05, [0.2, 0.8, 0.5], "#8a5428") for sx in (-1, 1)]
    if mouth: it.append(B(0, 1.86, 2.13, [0.4, 0.2, 0.1], "#8a2a2a", show=mouth))
    tx, tz = q(0, -1.15 * s); return it + SWAY([P("box", [tx, 2.0 * s, tz], [0.26 * s, 1.0 * s, 0.26 * s], fur, rotY=yaw, name="DOG")], 22, 14, 0, [tx, 1.6 * s, tz])
def PILLOW(x, y, z, yaw=0, c="#fdf6ea"): return [P("ball", [x, y, z], [1.25, 0.42, 0.85], c, detail=3, rotY=yaw, tex={"kind": "fabric", "tile": 1.0}, soft=True, name="PILLOW")] + [P("ball", [_rot(x, z, yaw)(a, b)[0], y, _rot(x, z, yaw)(a, b)[1]], [0.24], "#e85a8a", detail=2, soft=True) for a in (-1.05, 1.05) for b in (-0.65, 0.65)]
def ZEDS(n=4, stop=None, x=7.5, z=-58): return [TEXT3D(x + 2.2 * k + 0.8 * math.sin(k * 2), 17 + 5.0 * k, z, "Z", 3.0 + 1.1 * k, 0, "#ffffff", depth=0.6, glow=0.55, noShadow=True, noCollide=True, bob=[0.7, 50, k * 0.2], rotZ=-10, **({"anim": {"f0": stop + k * 2, "f1": stop + 7 + k * 2, "ease": "in", "from": {"scale": [1, 1, 1]}, "to": {"scale": [0, 0, 0]}}} if stop is not None else {})) for k in range(n)]
def BIRDS(n, f0, f1, seed=1, area=(-16, -58, 16, -34), y=(16, 40)):
    r = __import__("random").Random(seed); return [P("gull", [r.uniform(area[0], area[2]), r.uniform(*y), r.uniform(area[1], area[3])], [r.uniform(1.6, 2.6), 0.2, 1], "#2a2c34", rotY=r.choice((-90, 90)), seed=k, soft=True, noCollide=True, noShadow=True, anim={"f0": f0, "f1": f1, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [r.uniform(-44, 44), r.uniform(14, 34), r.uniform(8, 40)]}}) for k in range(n)]
VIL = lambda area, n, seed, facing=0, avoid=(), **kw: CROWD_AT(crowd(area, n, "market", facing, seed, **kw), [(a - c, b - c, a + c, b + c) for a, b, c in avoid])
HOUSE_BUSY = [(x, z, 5.4) for x, z, *_ in HOMES] + [(-9.8, -14, 1.9), (12, -16, 2.4), (11.4, -6, 1.6), (-11.2, -3.7, 1.4), (11.2, 1.6, 1.4), (-11.4, 14.5, 2.4), (12.6, 13.4, 2.4)]
SH = lambda x, z, e=30: {"shadow": {"focus": [x, 0, z], "extent": e}}
EYES = {"nod": [[0, 0]]}


SCENES["hunt"] = SCENES["giant"]
H_ = PREMIUM("hunt", "day", sky={"top": "#0a1230", "horizon": "#3a5488", "haze": "#5672a4", "cloudLight": "#2a3a60", "cloudDark": "#101a34", "baked": 0, "cumulus": 0, "cloudCover": 0.0}, fog={"color": "#22345c", "density": 0.0042},
             lights={"hemi": {"sky": "#5a76b8", "ground": "#141620", "intensity": 0.5}, "key": {"color": "#a8c0ff", "intensity": 1.5, "from": [0.35, 0.55, -0.75]}}, post={"exposure": 1.0, "grade": {"saturation": 1.0}}, env={"intensity": 0.22, "sun": {"color": "#a0b8ff", "gain": 1.5}})
def STALK(**kw): return {"type": "stalker", "size": 34, **kw}
def LAMPL(x, y, z, light, reach, c="#ffb060"): return {"type": "lamp", "pos": [x, y, z], "light": light, "reach": reach, "color": c, "flicker": 0.0}
SKYN = lambda moon=None, **kw: {"type": "nightsky", **({"moon": moon} if moon else {}), **kw}
def NIGHT(seed, avoid=(), near=False, **g): return [dict(v, still=True) if v["type"] == "steam" else v for v in WORLD(seed, avoid, lit=True, near=near, snore=False, heave=None, **g)]
F = [fr(0), fr(90), fr(114), fr(155)]
RIM = lambda x, z: LAMPL(x - 4.5, 8.5, z + 7.5, 95, 17, "#a8c0ff")                               # a cold edge on Klerk, so he never drowns in the dark
# A. something stands behind the giant, its hands on his forehead, in front of the moon
at(0)
S("intro", at(0), H_, [KIT(0, 4, 0, "hollowShock", talk=None)], path([((0, 5, 16), (0, 5, 0)), ((0, 5, 16), (0, 5, 0))], WIDE), vfx=[], dress=False)
at(88)
S("moon", at(88), H_, [KIT(-2.2, 5, 172, "hollowShock", [], [AT("gasp", -30)], talk=None)], path([((1.8, 2.6, 17.5), (2, 41, -50)), ((1.6, 2.6, 17.0), (2, 41, -50))], WIDE),
  vfx=NIGHT(2, [(-2.2, 5, 4), (0, 13, 5)]) + [SKYN([70, 585, -700, 180]), RIM(-3.5, 1), STALK(size=52, head=[[0, 4, 137, -160]], look=[[0, 12, 78, 0]], mouth=[[0, 1]], body=[[0, -40, 152, -205]], hands=[[[0, -21, 50, -98]], [[0, 24, 49, -100]]], feet=[[[0, -34, -46, -280]], [[0, 34, -46, -280]]])], dress=False)
# B. it comes down between the houses
at(114)
S("sniff", at(114), H_, [KIT(-3.0, 7.2, 128, "hollowShock", [], [AT("tremble", 0)], talk=None)], path([((1.8, 3.0, 17.5), (0.9, 10.2, -14)), ((1.6, 3.0, 17.0), (0.9, 10.2, -14))], WIDE),
  vfx=NIGHT(3, [(-3, 7.2, 3), (1, 14, 5), (0, -14, 9)]) + [SKYN([-120, 170, -560, 40]), RIM(-4.6, 3.6), STALK(size=25, head=[[0, 2.0, 17.0, -14.5]], look=[[0, 6, 4, 13]], mouth=[[0, 0.75]], body=[[0, 10, 50, -62]], hands=[[[0, -12, 4, -5]], [[0, 14, 4, -7]]], feet=[[[0, -24, -46, -130]], [[0, 26, -46, -130]]]), LAMPL(4.5, 1.2, -3.0, 120, 40, "#ffb070"), LAMPL(-20, 26, -34, 700, 70, "#6f98ff"), LAMPL(18, 22, -30, 300, 60, "#6f98ff")], dress=False)
# C. the sky opens its eye
at(155)
S("blink", at(155), H_, [KIT(0, 4, 180, "hollowShock", [], [AT("gasp", -30)], talk=None)], path([((0.8, 2.6, 14.5), (0, 30, -30)), ((0.8, 2.6, 14.2), (0, 30, -30))], WIDE),
  vfx=NIGHT(4, [(0, 4, 4), (0, 12, 5)]) + [SKYN(count=0), RIM(-1.6, 0.6), {"type": "skyeyes", "pos": [0, 150, -80], "span": [420, 300], "main": [4, -50, 74], "target": [0, 3, 14], "open": [[0, 1]], "pin": [[0, 0.8]], "gaze": [[0, 0.0, -0.05]]}], dress=False)
story = {"audio": "audio/mountain.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 6, "callouts": [], "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written", F)
