# ==== mountain: "Our whole village is built on a sleeping giant."  Made-up story lane (2026-12-22, owner picked idea 4). No skydive: starts on word 0.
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

# 1. hook: tiptoeing in orange socks; the camera pulls back and back until the hill has a face
at(0); L1 = fr(9) - fr(0); B1 = {"amp": 1.5, "period": 84, "phase": 0.02}
S("hook", at(0), D, [KIT(0, 9, 0, "nervous", [(3, "neutralTalk"), (7, "nervous")], [AT("tiptoe", 0), AT("hush", lf(7))], path=[{"f": 0, "pos": [0, 9.4]}, {"f": L1, "pos": [0, 14.4]}]),
                     CHAR("gran", -7.0, 4.0, 50, "nervous", clips=[AT("hush", 2)]), CHAR("farmer", 6.6, 1.5, -40, "worried", clips=[AT("tiptoe", 0)], path=[{"f": 0, "pos": [6.6, -2.0]}, {"f": L1, "pos": [6.2, 2.2]}])],
  FLY([((1.9, 3.7, 20.2), (0, 3.3, 9.5), 0), ((2.4, 3.6, 22.5), (0, 4.4, 9), 0.2), ((4, 17, 48), (0, 9, -8), 0.52), ((8, 44, 118), (0, -2, -18), 1)], WIDE),
  vfx=WORLD(1, [(0, 10, 4), (-7, 4, 3), (6.5, 0, 4)], heave=B1), crowds=[VIL([-13, -30, 13, -4], 9, 3, 0, HOUSE_BUSY + [(6.6, 0, 4)], mood="stunned")], heave=B1, sfx=[snd("pop_soft", at=1, gain=-6), snd("snore", at=8, gain=-6), snd("whoosh_air", at=12, gain=-10)], dress=False, shadow={"focus": [0, 0, -10], "extent": 70})

# 2. the one rule, on a board; the mountain sleeps behind it
at(9); RX, RZ = 2.7, 1.4
def RULES(two=None, x=RX, z=RZ, yaw=-8):
    q = _rot(x, z, yaw); F = lambda lx, y, t, h, c, mw=5.0, **k: TEXT3D(q(lx, 0.22)[0], y, q(lx, 0.22)[1], t, h, mw, c, yaw, 0.07, name="RULES", **k)
    it = [P("box", [x, 5.0, z], [6.0, 5.2, 0.34], "#8a5a34", rotY=yaw, tex=WOODS, name="RULES"), P("box", [x, 5.0, z + 0.02], [5.4, 4.6, 0.4], "#f4e6c4", rotY=yaw, tex={"kind": "grit", "tile": 3, "strength": 0.4}, name="RULES")] + [P("box", [q(s * 2.7, -0.3)[0], 1.9, q(s * 2.7, -0.3)[1]], [0.36, 4.2, 0.36], "#6e4526", rotY=yaw, tex=WOODS, name="RULES") for s in (-0.9, 0.9)]
    it += GABLE(x, 7.6, z, 6.4, 0.9, yaw, "#6f8f46", None, over=0.3, fascia="#5e3c22", tex={"kind": "strata", "tile": 0.8, "color2": "#4f6e34", "strength": 1})
    if two is None: return it + [F(0, 6.35, "RULE 1", 0.85, "#c8302a"), F(0, 4.9, "DON'T WAKE", 1.0, "#3a2a1e"), F(0, 3.6, "HIM", 1.0, "#3a2a1e")]
    return it + [F(0, 6.65, "1. DON'T WAKE HIM", 0.8, "#3a2a1e", 4.9)] + [F(0, 5.3, "2. ALWAYS MAKE", 0.8, "#c8302a", 4.9, pop=two), F(0, 3.8, "EXTRA BACON", 1.2, "#c8302a", 4.9, pop=two + 5)]
S("rule", at(9), D, [KIT(-3.0, 3.6, 14, "neutralTalk", [(12, "deadpan")], [AT("pointUp", lf(11)), AT("nod", lf(13))])],
  DOF(path([((-0.4, 4.6, 23.0), (0.5, 6.2, 0)), ((0.0, 4.4, 20.4), (0.6, 6.0, 0))], WIDE, ease="easeOutSine"), 0.002, maxblur=0.003),
  vfx=WORLD(2, [(-2.6, 4, 3), (3.3, 1.4, 4), (0, 13, 5)]) + [props(RULES(), ZEDS(3))], heave=BREATH, sfx=[snd("whoosh_short", at=0, gain=-10), snd("pop", at=lf(12), gain=-8)], dress=False)

# 3. don't wake him: his sleeping face, breath rolling out of his nose
at(14); L3 = fr(17) - fr(14)
S("sleeps", at(14), D, [CHAR("farmer", -1.2, -34, 180, "worried", clips=[AT("tiptoe", 0)], path=[{"f": 0, "pos": [-2.4, -32.5]}, {"f": L3, "pos": [-1.4, -35.5]}])],
  path([((-7, 4.0, -16), (1.0, 17.5, -64)), ((-4.0, 4.6, -20), (1.0, 18.5, -64))], WIDE, ease="easeOutSine"),
  vfx=WORLD(3, [(-2, -34, 4)], near=False, nod=[[0, 0], [12, -1.4], [L3, 0.6]]) + [props(ZEDS(4))], heave=BREATH, sfx=[snd("snore", at=0, gain=0)], dress=False)
CALLOUT(14, "SHHH!", "stamp", y=0.13, rot=-4)

# 4. so we whisper; the smith hammers on a pillow
at(17); L4 = fr(20) - fr(17); AX, AZ = 3.2, 2.2
S("whisper", at(17), D, [CHAR("smith", AX, AZ - 3.6, 8, "deadpan", clips=[AT("hammerLoop", 0)], prop="hammer"), KIT(-4.6, 3.8, 62, "eyesClosedTalk", [], [AT("hush", 0)]), CHAR("girl", -0.9, 5.0, -62, "happyArcs", clips=[AT("nod", 8)])],
  DOF(path([((1.4, 4.6, 20.4), (-0.5, 4.6, 2.6)), ((0.9, 4.4, 18.0), (-0.5, 4.4, 2.6))], WIDE, ease="easeOutSine"), 0.004, maxblur=0.005),
  vfx=WORLD(4, [(AX, 1, 4.4), (-3, 5, 4.6), (0, 13, 5)]) + [props(ANVIL(AX, AZ), PILLOW(AX, 2.55, AZ, 6), PILLOW(AX + 2.6, 0.45, AZ + 1.6, 40, "#cfe4f6"))], heave=BREATH, sfx=[snd("pillow", at=6, gain=-4), snd("pillow", at=18, gain=-6)], dress=False, allowTouch=[["smith", "PILLOW"]])
CALLOUT(19, "psst...", "label", color="#5ac8f0", y=0.12, x=0.32)

# 5. we walk in socks: down at the feet
at(20); L5 = fr(24) - fr(20)
S("socks", at(20), D, [KIT(0.4, 6, 0, "nervous", [], [AT("tiptoe", 0)], path=[{"f": 0, "pos": [0.6, 5.4]}, {"f": L5, "pos": [0.4, 8.8]}]), CHAR("girl", -3.6, 2.6, 0, "nervous", clips=[AT("tiptoe", 5)], path=[{"f": 0, "pos": [-3.6, 1.6]}, {"f": L5, "pos": [-3.5, 4.6]}]), CHAR("elder", 4.6, 0.6, 0, "deadpan", clips=[AT("tiptoe", 9)], path=[{"f": 0, "pos": [4.6, -0.6]}, {"f": L5, "pos": [4.5, 2.4]}])],
  DOF(path([((2.8, 3.0, 13.6), (0.1, 0.9, 5.8)), ((2.3, 3.2, 16.6), (0.0, 1.0, 8.2))], NORMAL, ease="linear"), 0.008, maxblur=0.006),
  vfx=WORLD(5, [(0, 7, 5), (-3.6, 3, 3), (4.6, 1, 3), (1, 14, 4)]), heave=BREATH, sfx=[snd("pop_soft", at=3, gain=-8), snd("pop_soft", at=14, gain=-8), snd("pop_soft", at=24, gain=-8)], dress=False)
CALLOUT(23, "SOCKS ONLY", "check", y=0.76)

# 6. even our dogs bark quietly
at(24); wf = lf(27)
S("dog", at(24), D, [CHAR("gran", -3.4, 2.2, 48, "nervous", clips=[AT("hush", lf(27))])],
  DOF(path([((3.4, 3.0, 15.6), (-0.6, 3.0, 3)), ((2.5, 2.8, 13.8), (-0.5, 2.9, 3.4))], WIDE, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(6, [(1, 4, 3.4), (-3.4, 2, 3), (2, 11, 4)]) + [props(DOG(1.2, 3.6, 12, 1.25, mouth=[wf, wf + 12]))], heave=BREATH, sfx=[snd("woof", at=wf, gain=-6)], dress=False)
CALLOUT(27, "woof.", "label", color="#c8884a", y=0.2, x=0.62)

# 7. last night he stopped snoring
at(29); st = lf(33); L7 = fr(35) - fr(29)
S("silence", at(29), N_, [KIT(-2.6, 0.6, 168, "worried", [(33, "hollowShock")], [AT("headGrab", lf(34))], talk=None), CHAR("gran", 2.6, -1.6, 192, "worried"), CHAR("farmer", 6.0, 1.6, 200, "worried")],
  path([((1.0, 5.6, 13.5), (0, 11.5, -44)), ((0.6, 5.2, 10.5), (0, 13.5, -48))], WIDE, ease="easeInOutSine"),
  vfx=WORLD(7, [(-2.6, 0.6, 3), (2.6, -1.6, 3), (6, 1.6, 3), (0, 9, 5)], lit=True, snore=False, heave={"keys": [[0, 0.5, 0, 0], [st, -0.4, 0, 0]]}, nod=[[0, -1], [st, 0.5]]) + SNORE(9, [0, st + 4]) + [props(ZEDS(4, st))],
  crowds=[VIL([-11, -26, 11, -7], 7, 9, 180, HOUSE_BUSY, mood="stunned")], heave={"keys": [[0, 0.5, 0, 0], [st, -0.4, 0, 0]]}, sfx=[snd("snore", at=0, gain=-4), snd("pop_b", at=st + 2, gain=-8), snd("clock_tick", at=st + 14, gain=-10)], dress=False)
CALLOUT(33, "SILENCE", "stamp", color="#5a7ac8", y=0.16, rot=-4)

# 8. this morning: breakfast on tiptoe
at(35); L8 = fr(41) - fr(35); a8, b8 = (0.0, -6.0), (0.4, 1.2)
def CARRIED(items, a, b, f1, fwd=2.95, up=3.0): return [dict(i, held=True, pos=[i["pos"][0] + a[0], i["pos"][1] + up, i["pos"][2] + a[1] + fwd], anim={"f0": 0, "f1": f1, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [b[0] - a[0], 0, b[1] - a[1]]}}) for i in items]
S("breakfast", at(35), D, [KIT(*a8, 0, "nervous", [(37, "neutralTalk"), (40, "smug")], [AT("tiptoe", 0), AT("tiptoeCarry", 0)], path=[{"f": 0, "pos": list(a8)}, {"f": L8, "pos": list(b8)}]), CHAR("elder", -6.4, -5.0, 60, "nervous", clips=[AT("hush", 6)]), CHAR("girl", 6.2, -8.0, -50, "nervous")],
  path([((3.6, 5.2, 8.5), (0.1, 4.0, -4)), ((3.0, 4.6, 13.5), (0.3, 3.7, 2))], NORMAL, ease="linear"),
  vfx=WORLD(8, [(0, -2, 5), (-6.4, -5, 3), (6.2, -8, 3), (2, 9, 5)], snore=False) + [props(CARRIED(PAN(0, 0, 0), a8, b8, L8)), {"type": "steam", "pos": [0.2, 3.5, 0.4], "count": 6, "spread": 0.8, "rise": 2.4, "size": 0.7, "color": "#ffffff", "opacity": 0.14}],
  heave={"amp": 0.3, "period": 120}, sfx=[snd("sizzle", at=0, gain=-10), snd("pop_soft", at=8, gain=-10), snd("pop_soft", at=24, gain=-10)], dress=False)

# 9. one pan. one loose rock.
at(41); L9 = fr(43) - fr(41)
S("pan", at(41), D, [KIT(0, 2, 0, "smug", [], [AT("tiptoeCarry", 0)])],
  DOF(path([((1.7, 6.9, 9.2), (0, 3.3, 4.7)), ((0.9, 6.4, 8.5), (0, 3.2, 4.8))], NORMAL, ease="easeOutSine"), 0.012, maxblur=0.008),
  vfx=WORLD(9, [(0, 3, 4), (1, 8, 3)], snore=False, near=False) + [props(HELD(0, 2, 0, PAN(0, 0, 0), 2.95, 3.0)), {"type": "steam", "pos": [0, 3.3, 4.5], "count": 6, "spread": 0.9, "rise": 1.8, "size": 0.5, "color": "#ffffff", "opacity": 0.12}], sfx=[snd("sizzle", at=0, gain=-4), snd("pop", at=1, gain=-10)], dress=False)
at(43); L10 = fr(46) - fr(43); ROCK = [P("ball", [0.75, 0.42, 6.4], [0.62, 0.5, 0.56], "#b8a890", detail=2, tex={"kind": "stone", "tile": 1.2}, soft=True, name="ROCK", rock={"about": [0.75, 0, 6.4], "deg": 5, "period": 9})]
S("rock", at(43), D, [KIT(0.2, 3, 0, "nervous", [], [AT("tiptoe", 0), AT("tiptoeCarry", 0)], path=[{"f": 0, "pos": [0.2, 1.6]}, {"f": L10, "pos": [0.2, 5.0]}])],
  DOF(path([((2.9, 2.8, 13.0), (0.6, 1.1, 5.4)), ((2.2, 2.5, 11.8), (0.7, 1.0, 5.6))], NORMAL, ease="easeInOutSine"), 0.014, maxblur=0.01),
  vfx=WORLD(10, [(0.4, 5, 4), (2, 9.6, 2.5)], snore=False, near=False) + [props(ROCK)], sfx=[snd("riser_fear", at=max(0, L10 - 40), gain=-8), snd("click", at=lf(45), gain=-6)], dress=False)
CALLOUT(44, "1 LOOSE ROCK", "cross", y=0.76)

# 11. CLANG
at(46); L11 = fr(47) - fr(46)
FLYB = [i for k, (dx, dz, t) in enumerate(((-2.2, 1.0, 1.25), (0.4, 2.2, -0.75), (2.4, 0.2, 1.5))) for i in TUMBLE(BACON(-0.4 + 0.4 * k, 0.8, 6.6, yaw=10 * k), 0, 26, [dx, 4.4 + k * 0.7, dz], (t, 0.25, 0.3), ease="out")]
S("clang", at(46), D, [KIT(-0.6, 1.4, 0, "scream", [], [AT("thrownBack", -7)] if False else [AT("flapPanic", 0)] if False else [AT("gasp", 0)], talk=None)],
  path([((2.2, 1.5, 14.8), (0.2, 3.0, 5.2)), ((1.7, 1.7, 13.8), (0.2, 3.3, 5.2))], WIDE, shake=IMPACT(1), ease="easeOutQuad"),
  vfx=WORLD(11, [(0, 5, 5), (1.8, 13, 3)], snore=False) + [props([dict(i, rock={"about": [0.3, 0, 6.6], "deg": 9, "period": 7, "both": True}, noCollide=True) for i in PAN(0.3, 0.16, 6.6, 150, bacon=0, egg=False)], [dict(i, noCollide=True) for i in FLYB]), *([SPARKS([0.3, 0.5, 6.6], 0, 40, 14)] if isinstance(SPARKS([0, 0, 0], 0), dict) else SPARKS([0.3, 0.5, 6.6], 0, 40, 14))],
  sfx=[snd("clang", at=0, gain=4), snd("boom", at=0, gain=-10)], dress=False, speed=SLOWMO(3, 20, 0.45))
CALLOUT(46, "CLANG!", "stamp", y=0.15, rot=-7)

# 12. everybody froze: the whole street, statues
at(47); L12 = fr(49) - fr(47); FRZ = [["", ""]]
S("froze", at(47), D, [KIT(0, 4.6, 0, "stunned" if False else "hollowShock", [], [AT("gasp", -30)], talk=None, blink=False), CHAR("gran", -5.2, 0.6, 20, "hollowShock", clips=[AT("hush", -30)], blink=False), CHAR("farmer", 5.2, -1.0, -20, "hollowShock", clips=[AT("tiptoe", 0)], path=[{"f": 0, "pos": [5.2, -1.0]}, {"f": 1, "pos": [5.2, -0.6]}], blink=False), CHAR("smith", -6.2, -7.6, 24, "hollowShock", clips=[AT("armsUp", -30)], blink=False), CHAR("girl", 6.4, -8.4, -24, "scream", clips=[AT("headGrab", -30)], blink=False)],
  path([((0.8, 6.4, 24.0), (0, 6.6, -6)), ((0.3, 5.6, 19.6), (0, 7.2, -8))], WIDE, ease="easeOutCubic"),
  vfx=WORLD(12, [(0, 5, 4), (-5.2, 0.6, 3), (5.2, -1, 3), (-6.2, -7.6, 3), (6.4, -8.4, 3), (0, 14, 4)], snore=False, heave=None) + [props(DOG(-2.6, 7.6, 20, 1.0))], crowds=[VIL([-12, -30, 12, -12], 9, 12, 0, HOUSE_BUSY, mood="stunned")], sfx=[snd("clock_tick", at=6, gain=-8), snd("clock_tick", at=20, gain=-8)], dress=False)

# 13. then the ground moved, the trees tilted
at(49); g0 = lf(51); g1 = lf(55); L13 = fr(56) - fr(49); TILT = {"keys": [[0, 0, 0, 0], [g0 - 2, 0, 0, 0], [g0 + 8, 2.0, 0, 3], [g1 - 6, 2.4, 0, -2.5], [g1 + 6, 3.4, 0, -8.5], [L13, 4.0, 0, -9.5]]}
S("moves", at(49), D, [KIT(0.4, 3.2, 0, "hollowShock", [(53, "scream")], [AT("gasp", 0), AT("flapPanic" if False else "tremble", lf(52))]), CHAR("farmer", -5.4, -1.6, 30, "scream", clips=[AT("headGrab", g0)]), CHAR("girl", 5.4, -3.6, -30, "scream", clips=[AT("armsUp", g0 + 3)])],
  path([((3.6, 3.6, 21.0), (0, 6.6, -4)), ((3.0, 4.6, 24.0), (0, 8.6, -8))], WIDE, shake=[{"f0": g0, "f1": L13, "ampDeg": [0.45, 0.7], "mode": "random"}], ease="easeInOutSine"),
  vfx=WORLD(13, [(0.4, 3.2, 3), (-5.4, -1.6, 3), (5.4, -3.6, 3), (2, 13, 6)], snore=False, heave=TILT, nod=[[g0, 0], [L13, -5]]) + [props(BIRDS(14, g0, g0 + 80, 4), [dict(i, anim={"f0": g1 - 4, "f1": L13 + 6, "ease": "in", "from": {"pos": [0, 0, 0]}, "to": {"pos": [6.5, 0, 0]}}, noCollide=True) for i in CASK(2.0, 8.4)]), {"type": "steam", "pos": [0, 0.5, -2], "count": 16, "spread": 24, "rise": 3, "size": 4, "period": 50, "color": "#e8d8b8", "opacity": 0.34, "on": [g0, 10 ** 6]}],
  crowds=[VIL([-10, -28, 10, -13], 7, 14, 0, HOUSE_BUSY, mood="stunned")], heave=TILT, sfx=[snd("rumble", at=g0 - 3, gain=2), snd("crowd_panic", at=g0 + 6, gain=-12), snd("crackle", at=g1 - 4, gain=-6)], dress=False)

# 14. and two giant eyes opened
at(56); e0 = lf(59) - 4; L14 = fr(61) - fr(56)
S("eyes", at(56), D, [KIT(-1.6, -30, 180, "scream", [], [AT("armsUp", e0 + 6)], talk=None)],
  path([((-3.0, 7.5, -9.0), (0, 21, -64)), ((-1.0, 8.5, -16.0), (0, 23, -64))], WIDE, shake=[{"f0": 0, "f1": L14, "ampDeg": [0.18, 0.25], "mode": "random"}], ease="easeInOutSine"),
  vfx=WORLD(14, [(-1.6, -30, 4)], snore=False, near=False, heave=None, eyes=[[e0, 0], [e0 + 5, 0.24], [e0 + 12, 0.16], [e0 + 20, 1]], brow=[[e0 + 8, 0], [e0 + 20, 1]], gaze=[[0, 0, 2]], nod=[[0, -3], [L14, 2]]) + [props(BIRDS(20, e0 - 4, e0 + 70, 8, (-22, -60, 22, -50), (30, 46)))],
  sfx=[snd("rumble", at=0, gain=-2), snd("boom", at=e0 + 14, gain=-4), snd("riser_burst", at=max(0, e0 - 20), gain=-10)], dress=False)
CALLOUT(59, "HE'S AWAKE", "stamp", y=0.12, rot=-5)

# 15. he looked straight at me: past Klerk's head, the eyes roll down to him
at(61); L15 = fr(66) - fr(61); lk = lf(63)
S("looks", at(61), D, [KIT(0.6, -10, 180, "hollowShock", [], [AT("tremble", 0)], talk=None), CHAR("gran", -5.6, -16, 200, "scream", clips=[AT("headGrab", 0)]), CHAR("smith", 6.0, -17, 160, "scream", clips=[AT("headGrab", 4)])],
  path([((2.6, 5.4, -0.5), (0.2, 14.5, -60)), ((2.0, 5.0, -2.6), (0.2, 16.0, -60))], WIDE, ease="easeInOutSine"),
  vfx=WORLD(15, [(0.6, -10, 3), (-5.6, -16, 3), (6, -17, 3), (2, -2, 3)], snore=False, near=False, heave=None, eyes=1, brow=[[0, 1], [lk, 0.2]], gaze=[[0, 16, -4], [lk - 6, 12, -4], [lk + 3, 0, 24], [L15, 0, 25]], nod=[[0, 2], [L15, 8]], lean=[[lk, 0], [L15, 5]]),
  sfx=[snd("shing", at=lk, gain=-10), snd("rumble", at=lk, gain=-8)], dress=False)

# 16. I thought, this is how I die
at(66)
S("die", at(66), D, [KIT(0, 4, 0, "hollowShock", [(68, "eyesClosedTalk"), (71, "worried")], [AT("tremble", 0), AT("dropArms", lf(70))])],
  DOF(path([((0.7, 4.7, 13.6), (0, 4.9, 3)), ((0.3, 4.5, 10.4), (0, 4.7, 3))], NORMAL, ease="linear"), 0.004, maxblur=0.004),
  vfx=WORLD(16, [(0, 4, 4), (0.5, 10, 4)], snore=False, heave=None, eyes=1, gaze=[[0, 0, 20]], nod=[[0, 7]], headPos=[0, 17, -66]), sfx=[snd("clock_tick", at=0, gain=-8), snd("clock_tick", at=18, gain=-8), snd("clock_tick", at=36, gain=-8)], dress=False)
CALLOUT(70, "R.I.P. KLERK", "stamp", y=0.14, rot=-5)

# 17. then he whispered: Is that...
at(73); L17 = fr(78) - fr(73); m = [lf(w) for w in (76, 77)]
S("whispers", at(73), D, [KIT(-0.8, -30, 180, "worried", [], [AT("tremble", 0)], talk=None)],
  path([((3.4, 4.2, -17.0), (0.4, 14.0, -64)), ((2.4, 4.6, -20.0), (0.4, 14.0, -64))], WIDE, ease="easeInOutSine"),
  vfx=WORLD(17, [(-0.8, -30, 4), (2.6, -20, 3)], snore=False, near=False, heave=None, eyes=[[0, 1], [m[0] - 4, 0.8]], brow=[[m[0] - 8, 0], [m[0], 1]], gaze=[[0, 0, 24]], nod=[[0, 4], [m[0], 9]], lean=[[0, 2], [m[0], 8]], mouth=[[m[0] - 3, 0], [m[0] + 2, 0.7], [m[0] + 7, 0.6], [m[0] + 11, 0.12], [m[1] - 1, 0.12], [m[1] + 3, 1], [m[1] + 12, 0.85], [m[1] + 18, 0.15], [L17, 0.3]]),
 
  sfx=[snd("rumble", at=m[0] - 4, gain=-12)], dress=False)

# 18. ...bacon? (finger and thumb come down for one tiny strip)
at(78); L18 = fr(81) - fr(78); HX, HZ = 0.9, 4.6; KX = HX - 2.95
def SIDEPAN(b=2): return [dict(i, held=True) for i in PAN(HX, 3.0, HZ, 90, bacon=b)]
GRAB = [[0, 15], [20, 3.5], [26, 3.2], [L18, 6.7]]   # height of the finger tips
def STRIP(n=11, w=0.62, dl=0.27):
    """one strip pulled up out of the pan: every piece starts in the pan, the top one follows the finger tips and the rest unrolls below it"""
    it = []; up = GRAB[3][1] - GRAB[2][1] + 1.0
    for k in range(n):
        wx = 0.13 * math.sin(k * 1.25); tl = math.degrees(math.atan2(0.13 * 1.25 * math.cos(k * 1.25), dl)); rise = max(0.12, up - k * dl)
        for dx, ww, c, dz in ((0, w, "#c8402c", 0), (-w * 0.24, w * 0.2, "#ffdcc0", 0.02), (w * 0.3, w * 0.22, "#ffd0b0", 0.02)):
            it.append(P("box", [round(HX + 0.1 + wx + dx, 3), 3.22, round(HZ + 0.25 + dz, 3)], [ww, dl * 1.3, 0.12], c, rotZ=tl, rough=0.45, noShadow=True, name="BACON", noCollide=True, anim={"f0": 26, "f1": L18, "ease": "easeInOutSine", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, round(rise, 3), 0]}}))
    return it
S("bacon", at(78), D, [KIT(KX, HZ, 78, "hollowShock", [(79, "nervous")], [AT("tiptoeCarry", -20)], talk=None)],
  path([((0.9, 4.8, 18.5), (0.5, 4.8, 2)), ((0.8, 4.6, 14.8), (0.5, 4.0, 3))], WIDE, ease="easeOutSine"),
  vfx=WORLD(18, [(0, 4, 6), (1, 15, 3)], snore=False, heave=None, eyes=0.9, brow=1, gaze=[[0, 0, 22]], nod=[[0, 6]], mouth=[[0, 0.7], [16, 0.1]]) + [props(SIDEPAN(2), STRIP()), {"type": "gianthand", "path": [[f, HX + 0.1, y, HZ + 0.25] for f, y in GRAB], "pinch": [[0, 0], [19, 0], [25, 1]], "yaw": 0, "size": 0.46}],
  sfx=[snd("whoosh_air", at=0, gain=-6), snd("pop_soft", at=24, gain=-4), snd("sizzle", at=0, gain=-14)], dress=False)
CALLOUT(78, "BACON?", "number", y=0.13)

# 19. so now we have two rules
at(81); two = lf(83)
S("rules2", at(81), D, [KIT(-3.0, 3.6, 14, "bigHappy", [(84, "smug")], [AT("pointUp", two)]), CHAR("elder", -6.0, -0.4, 34, "happyArcs", clips=[AT("nod", two)])],
  DOF(path([((-0.4, 4.5, 21.6), (0.4, 5.8, 0)), ((0.1, 4.4, 19.4), (0.6, 5.7, 0))], WIDE, ease="easeOutSine"), 0.002, maxblur=0.003),
  vfx=WORLD(19, [(-2.6, 4, 3), (3.3, 1.4, 4), (-6, -0.4, 3), (0, 13, 5)], snore=False, eyes=0, mouth=0) + [props(RULES(two))], heave=BREATH, sfx=[snd("pop", at=two, gain=-4), snd("pop_b", at=two + 5, gain=-6)], dress=False)

# 20. don't wake him: asleep again, with a full tummy, bacon crumbs
at(85); L20 = fr(88) - fr(85)
S("again", at(85), D, [CHAR("smith", -2.0, -32, 0, "nervous", clips=[AT("tiptoe", 0)], path=[{"f": 0, "pos": [-3.0, -35.0]}, {"f": L20, "pos": [-2.8, -32.6]}]), CHAR("girl", 3.0, -34, 0, "happyArcs", clips=[AT("tiptoe", 7)], path=[{"f": 0, "pos": [2.6, -36.4]}, {"f": L20, "pos": [2.6, -34.2]}])],
  path([((5.5, 5.0, -15), (0, 16.5, -64)), ((4.0, 5.0, -17), (0, 17, -64))], WIDE, ease="easeOutSine"),
  vfx=WORLD(20, [(-3, -34, 4), (2.6, -35, 3)], near=False, nod=[[0, 0], [L20, -1.2]], mouth=0.08, brow=0.5) + [props(ZEDS(4, x=6.5), [i for k, (x_, y_, r_) in enumerate(((-6.8, 3.4, 70), (5.4, 2.0, 112))) for i in ROT_ITEMS(BACON(x_, y_, -57.6, yaw=90, s=2.6), x_, -57.6, 0)])], heave=BREATH, sfx=[snd("snore", at=0, gain=0)], dress=False)

# 21. and always make extra bacon: a mountain of it
at(88); L21 = fr(93) - fr(88); r_ = __import__("random").Random(5)
HEAP = [i for k in range(46) for i in (lambda a, rr_, lv: BACON(1.2 + rr_ * math.cos(a), 2.6 + lv * 0.42, 1.2 + rr_ * 0.8 * math.sin(a), yaw=r_.uniform(0, 180), s=1.75))(r_.uniform(0, 6.28), r_.uniform(0, 1.9) * (1 - (k // 7) / 7.5), k // 7)]
TABLE = [P("box", [1.2, 2.1, 1.2], [8.4, 0.4, 5.2], "#a8703e", tex=WOODS, name="TABLE")] + [P("box", [1.2 + a, 0.95, 1.2 + b], [0.5, 1.9, 0.5], "#7a4c2a", tex=WOODS, name="TABLE") for a in (-3.7, 3.7) for b in (-2.1, 2.1)] + [TURN([1.2, 2.3, 1.2], [[0, 0], [2.6, 0], [3.0, 0.24], [2.6, 0.12], [0, 0.12]], "#f4f0e6", rough=0.4, name="TABLE")]
S("extra", at(88), D, [KIT(-4.9, 3.6, 40, "bigHappy", [(90, "laugh"), (92, "smug")], [AT("presentPlate", lf(90))]), CHAR("gran", 7.6, 2.0, -55, "happyArcs", clips=[AT("cheerLoop", 4)]), CHAR("farmer", 6.0, -4.4, -28, "bigHappy", clips=[AT("cheerLoop", 9)]), CHAR("girl", -4.4, -3.8, 40, "bigHappy", clips=[AT("cheerLoop", 0)])],
  path([((4.6, 7.2, 20.5), (0.8, 4.6, 0)), ((1.4, 6.0, 17.6), (0.7, 5.0, 0))], WIDE, ease="easeInOutSine"),
  vfx=WORLD(21, [(1.2, 1.2, 6), (-4.9, 3.6, 3), (7.6, 2, 3), (6, -4.4, 3), (-4.4, -3.8, 3), (2, 14, 4)]) + [props(TABLE, HEAP), {"type": "steam", "pos": [1.2, 5.2, 1.2], "count": 8, "spread": 2.4, "rise": 3.4, "size": 1.0, "color": "#fff6ea", "opacity": 0.32}],
  crowds=[VIL([-11, -27, 11, -11], 8, 21, 0, HOUSE_BUSY, cheer=0.6)], heave=BREATH, sfx=[snd("pop", at=lf(91), gain=-8), snd("sizzle", at=0, gain=-8), snd("pop_c", at=lf(92), gain=-8)], dress=False)
CALLOUT(91, "EXTRA BACON", "check", y=0.15)

# 22. because... he turns, a finger on his lips, and tiptoes off: the last frame is the first one of the hook
at(93); END = 6; L22 = fr(93) + 21 + END - fr(93)
B22 = {**B1, "phase": 0.02 - 25 / B1["period"]}   # the chest is where the hook starts when the video loops
S("because", at(93), D, [KIT(0, 8.0, 0, "nervous", [], [AT("tiptoe", 0)], path=[{"f": 0, "pos": [0, 7.6]}, {"f": L22 + 4, "pos": [0, 9.4]}]), CHAR("gran", -7.0, 4.0, 50, "nervous", clips=[AT("hush", -20)]), CHAR("farmer", 6.6, -3.0, 0, "worried", clips=[AT("tiptoe", 0)], path=[{"f": 0, "pos": [6.7, -3.6]}, {"f": L22 + 4, "pos": [6.6, -2.0]}])],
  path([((3.4, 4.2, 20.5), (0, 4.2, 7)), ((1.9, 3.7, 20.2), (0, 3.3, 9.5))], WIDE, ease="easeInOutSine"),
  vfx=WORLD(1, [(0, 10, 4), (-7, 4, 3), (6.5, 0, 4)], heave=B22), crowds=[VIL([-13, -30, 13, -4], 9, 3, 0, HOUSE_BUSY + [(6.6, 0, 4)], mood="stunned")], heave=B22, sfx=[snd("whoosh_short", at=0, gain=-12), snd("pop_soft", at=10, gain=-8)], dress=False)

# the ground (the giant's body) must move exactly as the deck that carries the stones and the people, or the grass swallows the flagstones
for s_ in shots:
    for v_ in s_["vfx"]:
        if v_["type"] == "giant": v_["heave"] = s_.get("heave")
story = {"audio": "audio/mountain.wav", "hook": {"text": "WE LIVE ON A GIANT", "highlight": "GIANT"}, "names": ["Klerk"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
