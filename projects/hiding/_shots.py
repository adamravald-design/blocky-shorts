# ==== hiding: "When the mountain holds its breath, so do we." (owner approved script and creature 2026-12-24). World taken from the mountain short.  Made-up story lane (2026-12-22, owner picked idea 4). No skydive: starts on word 0.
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



# ================================================================ HIDING
# Colour script: dusk (violet and orange) while it is still funny -> blue night with warm windows -> black-blue, the only warm thing is what it stands over.
SCENES["hunt"] = SCENES["giant"]; SCENES["vnight"] = SCENES["giant"]; SCENES["dusk"] = SCENES["giant"]; SCENES["indoor"] = SCENES["giant"]
_NS = {"cloudLight": "#2a3a60", "cloudDark": "#101a34", "baked": 0, "cumulus": 0, "cloudCover": 0.0}
H_ = PREMIUM("hunt", "day", sky={"top": "#0a1230", "horizon": "#3a5488", "haze": "#5672a4", **_NS}, fog={"color": "#22345c", "density": 0.0042},
             lights={"hemi": {"sky": "#5a76b8", "ground": "#141620", "intensity": 0.62}, "key": {"color": "#a8c0ff", "intensity": 1.7, "from": [0.35, 0.55, -0.75]}}, post={"exposure": 1.08, "grade": {"saturation": 1.0}}, env={"intensity": 0.25, "sun": {"color": "#a0b8ff", "gain": 1.5}})
V_ = PREMIUM("vnight", "day", sky={"top": "#101c48", "horizon": "#4a66a4", "haze": "#6a86bc", **_NS}, fog={"color": "#304878", "density": 0.0026},
             lights={"hemi": {"sky": "#8aa2e8", "ground": "#3a3444", "intensity": 0.8}, "key": {"color": "#b8ccff", "intensity": 1.7, "from": [-0.45, 0.7, 0.6]}}, post={"exposure": 1.16, "grade": {"saturation": 1.12}}, env={"intensity": 0.45, "sun": {"color": "#b8ccff", "gain": 2}})
U_ = PREMIUM("dusk", "day", sky={"top": "#3a3a86", "horizon": "#ff9a68", "haze": "#ffb880", "cloudLight": "#ffb890", "cloudDark": "#6a4a8a"}, fog={"color": "#c88a90", "density": 0.002},
             lights={"hemi": {"sky": "#b8a0e8", "ground": "#6a4a4a", "intensity": 0.8}, "key": {"color": "#ffb878", "intensity": 2.6, "from": [0.66, 0.42, 0.7]}}, post={"exposure": 0.94, "grade": {"saturation": 1.1}}, env={"intensity": 0.6, "sun": {"color": "#ffb070", "gain": 5}})
I_ = PREMIUM("indoor", "day", sky={"top": "#0a1230", "horizon": "#3a5488", "haze": "#5672a4", **_NS}, fog={"color": "#22345c", "density": 0.004},
             lights={"hemi": {"sky": "#6a84c4", "ground": "#1c1a24", "intensity": 0.85}, "key": {"color": "#a8c0ff", "intensity": 1.9, "from": [-0.25, 0.42, -0.85]}}, post={"exposure": 1.1, "grade": {"saturation": 1.02}}, env={"intensity": 0.22, "sun": {"color": "#a0b8ff", "gain": 1.5}})
def LAMPL(x, y, z, light, reach, c="#ffb060", **kw): return {"type": "lamp", "pos": [x, y, z], "light": light, "reach": reach, "color": c, "flicker": 0.0, **kw}
RIM = lambda x, z, l=95, c="#a8c0ff": LAMPL(x - 4.5, 8.5, z + 7.5, l, 17, c)
MOON = [70, 585, -700, 180]
def SKYN(moon=None, **kw): return {"type": "nightsky", **({"moon": moon} if moon else {}), **kw}
def STALK(**kw): return {"type": "stalker", "size": 34, **kw}
def STILLAIR(v): return [dict(x, still=True) if x["type"] == "steam" else x for x in v]
def DARKEN(v, f):
    """every window of the village goes out at frame f, house after house"""
    out = []; k = 0
    for x in v:
        if x["type"] != "props": out.append(x); continue
        it = []
        for i in x["items"]:
            if i.get("glow") and i["color"] in ("#ffd890", "#ffe2a8"): d = f + int(abs(i["pos"][0] * 7 + i["pos"][2] * 3)) % 9; i = dict(i, anim={"f0": d, "f1": d + 2, "ease": "linear", "from": {"glow": i["glow"]}, "to": {"glow": 0.0}})
            it.append(i)
        out.append(dict(x, items=it))
    return out
def LIGHTUP(v, f):
    out = DARKEN(v, f)
    for x in out:
        for i in x.get("items", []):
            a = i.get("anim")
            if a and a["to"].get("glow") == 0.0 and i.get("glow"): i["anim"] = dict(a, **{"from": {"glow": 0.0}, "to": {"glow": a["from"]["glow"]}})
    return out
def OFF(v): return DARKEN(v, -40)
def NIGHT(seed, avoid=(), near=False, lit=True, **g):
    v = STILLAIR(WORLD(seed, avoid, lit=True, near=near, snore=False, heave=g.pop("heave", None), **g)); return v if lit else OFF(v)
def NOSE(on=None): return [dict(x, color="#c8d8f4", opacity=0.34) for x in SNORE(9, on)]
def BREATHS(x, y, z, yaw, f, n=7, s=1.0, c="#e4eefc", go=2.6, frames=26):
    """one cloud of breath out of a mouth at (x, y, z), blown along yaw"""
    q = _r.Random(int(x * 31 + z * 17 + f)); a = math.radians(yaw); it = []
    for k in range(n):
        d = go * q.uniform(0.5, 1.1); sd = q.uniform(-0.5, 0.5); sz = 0.34 * s * q.uniform(0.7, 1.2); f0 = f + k
        it.append(P("ball", [x, y, z], [sz, sz * 0.85, sz], c, opacity=0.17, detail=3, noShadow=True, noCollide=True, soft=True, show=[f0, f0 + frames], glow=0.12, anim={"f0": f0, "f1": f0 + frames, "from": {"pos": [0, 0, 0], "scale": [0.4, 0.4, 0.4]}, "to": {"pos": [round(math.sin(a) * d + math.cos(a) * sd, 2), round(q.uniform(0.1, 0.9), 2), round(math.cos(a) * d - math.sin(a) * sd, 2)], "scale": [2.4, 2.2, 2.4]}}))
    return it
import random as _r
_VOLD = VIL
def HOLDERS(area, n, seed, facing=0, avoid=(), **kw): return _VOLD(area, n, seed, facing, avoid, mood=kw.pop("mood", "stunned"), **kw)
def KID(who, x, z, yaw, f, face="holdBreath", s=1.0, pre="bigHappy", **kw): return CHAR(who, x, z, yaw, "neutralTalk", clips=[AT("breatheIn", f)], blink=False, **({"scale": s} if s != 1 else {}), **kw) | {"faces": [{"f": 0, "v": pre}, {"f": f, "v": "mouthSmall"}, {"f": f + 4, "v": face}] if f > 0 else [{"f": 0, "v": face}]}
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}

# ---- the cottage: Klerk's room, one big window toward the giant
RZ_, RW = -5.2, 8.6                                                                    # back wall z, half width
def ROOM(pan=True, glass=True, pan_until=None):
    WOOD = {"kind": "wood", "tile": 2.6}; wall, dark, trim = "#a87a50", "#6e4a30", "#d8b488"
    it = [P("box", [0, 0.06, 2.8], [RW * 2, 0.12, 16.4], "#8a603e", tex={"kind": "wood", "tile": 3.2}, name="ROOM")]
    w0, w1, y0, y1 = -4.6, 4.6, 2.3, 9.6                                                # the window opening
    it += [P("box", [(-RW + w0) / 2, 6, RZ_], [w0 + RW, 12, 0.5], wall, tex=WOOD, name="ROOM"), P("box", [(RW + w1) / 2, 6, RZ_], [RW - w1, 12, 0.5], wall, tex=WOOD, name="ROOM"), P("box", [0, y0 / 2, RZ_], [w1 - w0, y0, 0.5], wall, tex=WOOD, name="ROOM"), P("box", [0, (y1 + 12) / 2, RZ_], [w1 - w0, 12 - y1, 0.5], wall, tex=WOOD, name="ROOM")]
    it += [P("box", [s * RW, 6, 2.8], [0.5, 12, 16.4], wall, tex=WOOD, name="ROOM") for s in (-1, 1)] + [P("box", [0, 12.1, 2.8], [RW * 2, 0.3, 16.4], dark, tex=WOOD, name="ROOM")] + [P("box", [x, 11.6, 2.8], [0.6, 0.7, 16.4], dark, tex=WOOD, name="ROOM") for x in (-5.4, 0, 5.4)]
    it += [P("box", [s * (w1 + 0.14), (y0 + y1) / 2, RZ_ + 0.32], [0.42, y1 - y0 + 0.7, 0.4], trim, tex=WOOD, name="ROOM") for s in (-1, 1)] + [P("box", [0, y1 + 0.16, RZ_ + 0.32], [w1 * 2 + 0.7, 0.42, 0.4], trim, tex=WOOD, name="ROOM"), P("box", [0, y0 - 0.1, RZ_ + 0.55], [w1 * 2 + 1.0, 0.3, 1.0], trim, tex=WOOD, name="ROOM")]
    it += [P("box", [0, (y0 + y1) / 2, RZ_ + 0.1], [0.2, y1 - y0, 0.2], trim, name="ROOM", noCollide=True), P("box", [0, 6.6, RZ_ + 0.1], [w1 * 2, 0.2, 0.2], trim, name="ROOM", noCollide=True)] if glass else []
    for sd in (-1, 1):   # curtains: soft folds side by side, tied back with a gold cord
        for k in range(5): x_ = sd * (4.95 + k * 0.42); it += [P("cyl", [x_, (y1 + 5.9) / 2, RZ_ + 0.85 + 0.09 * (k % 2)], [0.27, y1 - 5.9 + 0.3, 0.2], ("#a83a34", "#96302c")[k % 2], segments=16, tex={"kind": "fabric", "tile": 0.7}, name="ROOM", noCollide=True), P("cyl", [x_, 4.2, RZ_ + 0.85 + 0.09 * (k % 2)], [0.17, 3.5, 0.27], ("#a83a34", "#96302c")[k % 2], segments=16, tex={"kind": "fabric", "tile": 0.7}, name="ROOM", noCollide=True)]
        it += [P("box", [sd * 5.8, 5.92, RZ_ + 0.9], [2.1, 0.2, 0.56], GILT, metal=0.6, name="ROOM", noCollide=True)]
    it += [P("box", [0, y1 + 0.35, RZ_ + 0.85], [14.4, 0.16, 0.16], GILT, metal=0.8, name="ROOM", noCollide=True)]
    # the stove wall: shelf, jars, a hook for THE pan; a table with a blown-out candle; a bed corner; a clock
    it += [P("box", [-6.75, 6.4, RZ_ + 0.7], [2.6, 0.2, 0.9], dark, tex=WOOD, name="SHELF")] + [P("cyl", [-7.6 + k * 0.72, 6.86, RZ_ + 0.7], [0.26, 0.72], c, rough=0.4, name="SHELF") for k, c in enumerate(("#e8d8b0", "#8ab05a", "#c85a3a"))] + [P("box", [6.75, 5.9, RZ_ + 0.36], [0.24, 0.5, 0.24], dark, name="HOOK")]
    if pan: it += [dict(i, **({"show": [0, pan_until]} if pan_until is not None else {})) for i in WALLPAN(6.75, 4.0, RZ_ + 0.5)]
    it += [P("box", [6.4, 1.45, 1.6], [3.2, 0.24, 2.6], "#9a6a44", tex=WOOD, name="TABLE")] + [P("box", [6.4 + a, 0.7, 1.6 + b], [0.26, 1.4, 0.26], dark, name="TABLE") for a in (-1.35, 1.35) for b in (-1.05, 1.05)] + [P("cyl", [6.2, 1.85, 1.5], [0.2, 0.6], "#f0e6d0", name="TABLE"), P("cyl", [6.2, 1.6, 1.5], [0.46, 0.08], GILT, metal=0.8, name="TABLE"), P("cyl", [6.2, 2.22, 1.5], [0.03, 0.16], "#1a1410", name="TABLE")]
    it += [P("box", [-6.6, 0.9, 3.4], [3.2, 0.9, 6.0], dark, tex=WOOD, name="BED"), P("box", [-6.6, 1.55, 3.4], [3.0, 0.7, 5.8], "#e8e0d0", tex={"kind": "fabric", "tile": 1.4}, name="BED"), P("box", [-6.6, 1.75, 4.4], [3.16, 0.6, 3.9], "#3a5c8e", tex={"kind": "fabric", "tile": 1.2}, name="BED"), P("ball", [-6.6, 2.1, 1.3], [1.15, 0.4, 0.75], "#fdf6ea", detail=3, name="BED"), P("box", [-6.6, 2.1, 0.35], [3.2, 2.6, 0.26], dark, tex=WOOD, name="BED")]
    return it + RUG(0.2, 1.6, 6.4, 4.2, "#7a2a34", "#d8a850", y=0.16)
def WALLPAN(x, y, z, s=1.0):
    """the frying pan hanging on its hook, or anywhere upright: bottom toward the viewer"""
    return [P("cyl", [x, y, z], [1.02 * s, 0.24 * s, 1.02 * s], "#2c2c32", rotX=90, metal=0.6, rough=0.4, segments=40, name="PAN", noCollide=True), P("cyl", [x, y, z + 0.13 * s], [0.88 * s, 0.03, 0.88 * s], "#44444c", rotX=90, metal=0.6, rough=0.35, segments=40, name="PAN", noCollide=True), P("box", [x, y + 1.62 * s, z], [0.28 * s, 1.36 * s, 0.16 * s], "#7a4c2a", tex=WOODS, name="PAN", noCollide=True), P("cyl", [x, y + 2.1 * s, z], [0.07 * s, 0.2 * s], "#c8c0b0", rotX=90, metal=0.7, name="PAN", noCollide=True)]
INROOM = [(x, z, 3.6) for x in (-7, -3.5, 0, 3.5, 7) for z in (-4, 0, 4, 8, 11)]
def FACELIGHT(x, y, z, l=34, c="#b8ccff", reach=13): return LAMPL(x, y, z, l, reach, c)

W0 = lambda k: fr(k)
def OPENCASK(x, z, h=3.3, r=1.42):
    b = lambda t: r * (0.86 + 0.2 * math.sin(math.pi * t))
    return [dict(i, name="CASK", noCollide=True) for i in [TURN([x, 0, z], [[b(k / 12), h * k / 12] for k in range(13)] + [[b(1) - 0.16, h]] + [[b(k / 12) - 0.16, h * k / 12] for k in range(12, 0, -1)], "#c08a54", tex={"kind": "wood", "tile": 1.6, "scale": 2}, round=0.02)] + [TURN([x, h * t, z], [[b(t) * 0.94, -0.08], [b(t) + 0.04, -0.08], [b(t) + 0.04, 0.08], [b(t) * 0.94, 0.08]], SUN_GOLD, metal=1, rough=0.24, round=0.02) for t in (0.1, 0.32, 0.7, 0.92)]]
# ---- 1. the hook: over the whole giant at night, down through his village, into Klerk's cheeks. His breath stops, everybody stops
at(0); L1 = fr(9) - fr(0); h5 = lf(3)
S("hook", at(0), V_, [KID("kit", 0.2, 8.6, 0, max(1, h5 + 3), pre="worried"), KID("gran", -4.6, 3.6, 20, h5 + 6, pre="worried"), KID("farmer", 4.9, 2.4, -20, h5 + 8, pre="worried"), KID("girl", -2.7, 5.4, 10, h5 + 5, s=0.8, pre="worried")],
  FLY([((8, 34, 62), (0, 17, -50), 0), ((6.6, 27, 56), (0, 15, -48), 0.2), ((3.6, 13, 38), (0, 7, -20), 0.52), ((1.0, 4.9, 15.6), (0.1, 4.6, 4), 0.84), ((0.9, 4.7, 14.6), (0.1, 4.6, 4), 1)], WIDE),
  vfx=DARKEN(NIGHT(1, [(0, 9, 4), (-4.6, 3.6, 3), (4.9, 2.4, 3), (0, 15, 4)], heave={"keys": [[0, -0.6, 0, 0], [h5, 0.5, 0, 0]]}), h5 + 6) + [SKYN([-155, 250, -700, 100])] + NOSE([-20, h5 + 2]) + [FACELIGHT(2.6, 6.4, 14.5, 46)], heave={"keys": [[0, -0.6, 0, 0], [h5, 0.5, 0, 0]]},
  crowds=[HOLDERS([-12, -30, 12, -4], 12, 3, 0, HOUSE_BUSY + [(-4.6, 3.6, 3), (4.9, 2.4, 3)])], sfx=[snd("whoosh_air", at=0, gain=-8), snd("snore", at=0, gain=-6)], dress=False, shadow={"focus": [0, 0, -10], "extent": 60}, allowTouch=[["world", "bare"]])   # from the air: the valley below is meant to be empty
# ---- 2. "because our mountain is a giant": his sleeping face over the roofs, Klerk points up at it
at(9); L2 = fr(15) - fr(9)
S("giant", at(9), V_, [KIT(-0.7, -29.5, 160, "neutralTalk", [(13, "deadpan")], [AT("point", lf(11))])],
  path([((3.8, 4.4, -17.6), (0.0, 15.0, -64)), ((2.8, 4.2, -19.6), (0.2, 16.0, -64))], WIDE, ease="easeOutSine"),
  vfx=NIGHT(2, [(-0.7, -29.5, 4), (3, -19, 3)], heave=BREATH) + [SKYN()] + NOSE() + [LAMPL(-8, 12, -30, 480, 70, "#ffb878"), FACELIGHT(1.2, 6.5, -21, 46)], heave=BREATH, sfx=[snd("snore", at=0, gain=-4)], dress=False)
# ---- 3. "he isn't sleeping. He's hiding": one lid opens a crack, the eye flicks left, right, and shuts
at(15); hd = lf(19); L3 = fr(21) - fr(15)
S("hiding", at(15), V_, [], path([((5.5, 17.0, -30.0), (6.5, 25.0, -64)), ((7.6, 18.6, -34.5), (8.4, 25.6, -64))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(3, [], heave=None, eyes=[[hd - 8, 0], [hd, 0.34], [L3 - 7, 0.34], [L3 - 2, 0]], gaze=[[hd - 8, 0, 6], [hd + 3, -26, 4], [hd + 13, -26, 4], [hd + 17, 24, 4], [L3 - 6, 24, 4]], brow=[[hd - 8, 0], [hd, 0.7]]) + [SKYN(), LAMPL(-4, 16, -34, 620, 60, "#ffb878")], sfx=[snd("rumble", at=hd - 6, gain=-10)], dress=False)
# ---- 4. "every night, something walks over our village": you see only what comes down between the houses
at(21); st1 = lf(24); L4 = fr(28) - fr(21)
def STEPS(x, y, z, f, up=26, dur=9): return [[f - dur, x, y + up, z - 10], [f, x, y, z], [f + 400, x, y, z]]
S("walks", at(21), H_, [], path([((-1.4, 2.0, 19.0), (1.4, 10.6, -14)), ((-1.0, 2.0, 17.0), (1.4, 12.4, -14))], WIDE, shake=[{"f0": st1, "f1": st1 + 14, "ampDeg": [0.9, 0.6], "mode": "alt", "decay": 0.8}, {"f0": st1 + 26, "f1": st1 + 36, "ampDeg": [0.5, 0.4], "mode": "alt", "decay": 0.8}], ease="easeOutSine"),
  vfx=NIGHT(4, [(3.4, -10, 7), (0, 14, 5)], lit=False) + [SKYN([-60, 260, -640, 95]), STALK(size=44, head=[[0, 6, 150, 90]], look=[[0, 40, 0, 0]], mouth=[[0, 0]], body=[[0, 2, 132, 44]], hands=[STEPS(5.2, 3.6, -14, st1), STEPS(-13.5, 3.0, -31, st1 + 26)], feet=[[[0, -24, -46, 170]], [[0, 26, -46, 170]]]), LAMPL(-6, 16, -34, 460, 56, "#7aa0ff"), LAMPL(10, 9, 4, 110, 30, "#8ab0ff"), props(PUFF(5.2, 0.6, -6, st1, 14, "#8a94b4", 1.6, 7, 2.6, 26), PUFF(3.0, 0.6, -12, st1, 10, "#8a94b4", 1.6, 6, 2.6, 26))],
  sfx=[snd("boom", at=st1, gain=2), snd("boom", at=st1 + 26, gain=-3), snd("crackle", at=st1 + 2, gain=-8)], dress=False, shadow={"focus": [2, 0, -10], "extent": 34})
# ---- 5. "it has no eyes. But it can hear you breathe": the old warning board; on "breathe" his breath shows, and claws come over the roof behind him
at(28); BX, BZ = 2.9, 0.6; ne = lf(31); br = lf(37); hr = lf(35); L5 = fr(38) - fr(28)
def WARNING(x=BX, z=BZ, yaw=-9, cross=0):
    q = _rot(x, z, yaw); at_ = lambda lx, y, lz=0.24: [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)]; ink = "#2a1c16"
    it = [P("box", [x, 5.2, z], [5.6, 6.2, 0.34], "#6e4a30", rotY=yaw, tex=WOODS, name="BOARD"), P("box", [x, 5.2, z + 0.03], [5.0, 5.6, 0.4], "#d8c49a", rotY=yaw, tex={"kind": "grit", "tile": 3, "strength": 0.6}, name="BOARD")] + [P("box", [q(s * 2.4, -0.3)[0], 1.9, q(s * 2.4, -0.3)[1]], [0.36, 4.0, 0.36], "#4e3422", rotY=yaw, tex=WOODS, name="BOARD") for s in (-1, 1)]
    L = lambda a, b, t=0.16, c=ink, d=0.24, **k: P("box", at_((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, d), [round(math.dist(a, b) + t * 0.6, 3), t, 0.05], c, rotY=yaw, rotZ=round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), 2), order="YXZ", name="BOARD", noCollide=True, **k)
    # a child's charcoal drawing: a long thin thing bent over three little houses, a head with teeth and two crossed-out eyes
    for a, b, t in (((-0.1, 3.4), (-0.5, 5.4), 0.2), ((-0.5, 5.4), (0.3, 6.6), 0.26), ((0.9, 3.4), (0.2, 5.2), 0.2), ((0.2, 5.2), (0.3, 6.6), 0.26), ((0.3, 6.5), (-1.5, 5.4), 0.15), ((-1.5, 5.4), (-1.7, 3.5), 0.15), ((0.3, 6.5), (1.9, 5.3), 0.15), ((1.9, 5.3), (2.0, 3.5), 0.15)): it.append(L(a, b, t))
    it += [P("cyl", at_(0.3, 7.05, 0.25), [0.62, 0.05], ink, rotX=90, rotZ=0, segments=28, name="BOARD", noCollide=True)] if yaw == 0 else [P("ball", at_(0.3, 7.05, 0.25), [0.66, 0.78, 0.05], ink, rotY=yaw, detail=3, name="BOARD", noCollide=True)]
    it += [P("box", at_(0.3 + dx, 6.72 + 0.05 * abs(dx * 4), 0.31), [0.07, 0.2, 0.04], "#efe2c0", rotY=yaw, name="BOARD", noCollide=True) for dx in (-0.36, -0.24, -0.12, 0, 0.12, 0.24, 0.36)]
    for s in (-1, 1): c = (0.3 + s * 0.24, 7.28); it += [L((c[0] - 0.15, c[1] - 0.15), (c[0] + 0.15, c[1] + 0.15), 0.09, "#d8342a", 0.33, pop=cross + 3 * (s + 1) // 2), L((c[0] - 0.15, c[1] + 0.15), (c[0] + 0.15, c[1] - 0.15), 0.09, "#d8342a", 0.33, pop=cross + 1 + 3 * (s + 1) // 2)]
    for h in (-1.9, -0.6, 1.5): it += [L((h - 0.3, 2.95), (h + 0.3, 2.95), 0.5), L((h - 0.42, 3.2), (h, 3.62), 0.1), L((h + 0.42, 3.2), (h, 3.62), 0.1)]
    return it
S("board", at(28), H_, [FACES(KIT(-2.5, 3.8, 22, "worried", (), [AT("point", max(0, ne - 8)), AT("handsOnMouth", br + 6)]), (0, "worried"), (hr, "nervous"), (br + 6, "holdBreath"))],
  DOF(path([((-0.3, 4.9, 20.6), (0.5, 5.4, 0)), ((-0.6, 4.8, 16.8), (0.0, 5.3, 0))], WIDE, ease="easeInOutSine"), 0.002, maxblur=0.003),
  vfx=NIGHT(5, [(-2.5, 4, 3), (3, 1, 4), (0, 12, 5)], lit=False) + [SKYN(), props(WARNING(cross=ne), BREATHS(-1.35, 4.35, 5.0, 72, br - 2, 9, 0.8)), RIM(-3, 3), LAMPL(-5, 17, -14, 110, 22, "#8ab0ff"), LAMPL(1.4, 6.8, 9.5, 95, 15, "#ffd8b0"), STALK(size=30, head=[[0, -95, 70, -90]], look=[[0, 24, 26, 0]], mouth=[[0, 0]], body=[[0, -64, 70, -84]], hands=[[[0, -30, 40, -40], [hr, -30, 40, -40], [hr + 14, -10.5, 10.4, -24], [L5, -10.5, 10.4, -24]], [[0, -80, 40, -90]]], feet=[[[0, -54, -46, -130]], [[0, -14, -46, -130]]])],
  sfx=[snd("click", at=ne, gain=-6), snd("click", at=ne + 3, gain=-6), snd("riser_fear", at=max(0, br - 30), gain=-10)], dress=False)
# ---- 6. "so when he stops, everybody stops": the whole street stops on the word, lights out
at(38); s1 = lf(41); s2 = lf(43); L6 = fr(44) - fr(38)
S("stops", at(38), V_, [CHAR("smith", -4.4, -1.6, 0, "neutralTalk", clips=[AT("walk", 0), AT("breatheIn", s2)], path=[{"f": 0, "pos": [-4.6, -6.0]}, {"f": s2, "pos": [-4.4, -0.8]}], blink=False) | {"faces": [{"f": 0, "v": "happyArcs"}, {"f": s2, "v": "mouthSmall"}, {"f": s2 + 4, "v": "holdBreath"}]}, CHAR("farmer", 4.2, -5.0, 0, "happyArcs", clips=[AT("walk", 0), AT("breatheIn", s2)], path=[{"f": 0, "pos": [4.6, -8.6]}, {"f": s2, "pos": [4.2, -3.4]}], blink=False) | {"faces": [{"f": 0, "v": "bigHappy"}, {"f": s2, "v": "mouthSmall"}, {"f": s2 + 4, "v": "holdBreath"}]}, KID("kit", -0.6, 3.4, 8, s2 + 1, pre="neutralTalk"), KID("elder", 6.6, 1.8, -24, s2 + 2, pre="worried")],
  path([((1.6, 6.6, 23.6), (0, 7.2, -8)), ((0.9, 5.6, 18.6), (0, 7.6, -8))], WIDE, ease="easeOutCubic"),
  vfx=DARKEN(NIGHT(6, [(-4.5, -3, 4), (4.4, -6, 4), (-0.6, 3.4, 3), (6.6, 1.8, 3), (0, 13, 5)], heave=None), s2 + 2) + [SKYN([-120, 250, -640, 70])] + NOSE([-30, s1 + 4]) + [FACELIGHT(1.5, 7, 11, 60)], crowds=[HOLDERS([-12, -30, 12, -13], 9, 12, 0, HOUSE_BUSY)], sfx=[snd("snore", at=0, gain=-6), snd("pop_soft", at=s2, gain=-4), snd("clock_tick", at=s2 + 6, gain=-8)], dress=False)
# ---- 7. "Kids. Grandma. Even the dog.": three stops, everybody with their cheeks full
at(44); kg, kd = lf(45), lf(48); L7 = fr(49) - fr(44)
def PUFFDOG(x, z, yaw, s):
    q = _rot(x, z, yaw); return DOG(x, z, yaw, s) + [P("ball", [round(q(sx * 0.42 * s, 1.88 * s)[0], 3), 1.9 * s, round(q(sx * 0.42 * s, 1.88 * s)[1], 3)], [0.36 * s, 0.34 * s, 0.32 * s], "#f0cfae", detail=3, soft=True, noCollide=True, name="DOG") for sx in (-1, 1)] + [P("box", [round(q(sx * 0.34 * s, 1.75 * s)[0], 3), 2.62 * s, round(q(sx * 0.34 * s, 1.75 * s)[1], 3)], [0.09 * s, 0.1 * s, 0.05 * s], "#ffffff", glow=0.4, rotY=yaw, name="DOG", noCollide=True) for sx in (-1, 1)]
S("kids", at(44), V_, [KID("girl", -8.4, 3.4, 10, 0, s=0.84), KID("boy", -5.3, 1.0, -8, 0, s=0.78), KID("gran", 0.0, 2.6, 0, 0, face="holdTight")],
  {"fov": NORMAL, "keys": [{"f": 0, "pos": [-6.5, 4.4, 13.8], "target": [-7.1, 3.6, 2.6]}, {"f": max(1, kg - 4), "pos": [-6.4, 4.4, 13.4], "target": [-7.1, 3.6, 2.6], "ease": "linear"}, {"f": kg + 1, "pos": [0.6, 4.8, 11.6], "target": [0.0, 4.4, 2.6], "ease": "easeInOutQuad"}, {"f": max(kg + 2, kd - 4), "pos": [0.5, 4.8, 11.2], "target": [0.0, 4.4, 2.6], "ease": "linear"}, {"f": kd + 1, "pos": [7.5, 3.2, 10.6], "target": [7.0, 2.6, 3.6], "ease": "easeInOutQuad"}, {"f": L7, "pos": [7.4, 3.1, 9.6], "target": [7.0, 2.7, 3.6], "ease": "linear"}]},
  vfx=NIGHT(7, [(-7, 3, 4), (0, 3, 3), (7, 4, 4), (-6, 9, 4), (0, 9, 4), (7, 9, 4)], lit=False) + [SKYN(), props(PUFFDOG(7.0, 3.6, -4, 1.3)), FACELIGHT(-5.5, 7, 9.5, 48), FACELIGHT(2, 7, 9.5, 44), FACELIGHT(9, 6, 9.5, 40)], sfx=[snd("whoosh_short", at=max(0, kg - 4), gain=-10), snd("whoosh_short", at=max(0, kd - 4), gain=-10)], dress=False)
# ---- 8. "nobody has ever messed it up": the counting board, everybody proud (dusk now, before it gets dark)
at(49); L8 = fr(55) - fr(49); CX_, CZ_ = 2.6, 0.4
def NIGHTSBOARD(x=CX_, z=CZ_, yaw=-7):
    q = _rot(x, z, yaw); F = lambda y, t, h, c, **k: TEXT3D(q(0, 0.24)[0], y, q(0, 0.24)[1], t, h, 5.0, c, yaw, 0.07, name="COUNT", **k)
    it = [P("box", [x, 5.2, z], [6.4, 5.4, 0.34], "#8a5a34", rotY=yaw, tex=WOODS, name="COUNT"), P("box", [x, 5.2, z + 0.02], [5.8, 4.8, 0.4], "#f4e6c4", rotY=yaw, tex={"kind": "grit", "tile": 3, "strength": 0.4}, name="COUNT")] + [P("box", [q(s * 2.7, -0.3)[0], 1.9, q(s * 2.7, -0.3)[1]], [0.36, 4.2, 0.36], "#6e4526", rotY=yaw, tex=WOODS, name="COUNT") for s in (-1, 1)]
    return it + GABLE(x, 7.9, z, 6.8, 0.9, yaw, "#6f8f46", None, over=0.3, fascia="#5e3c22", tex={"kind": "strata", "tile": 0.8, "color2": "#4f6e34", "strength": 1}) + [F(6.85, "NIGHTS WITHOUT", 0.66, "#3a2a1e"), F(6.0, "A SOUND", 0.66, "#3a2a1e"), F(4.3, "3 6 5 0", 1.7, "#c8302a")]
S("proud", at(49), U_, [KIT(-3.1, 3.8, 16, "smug", [(50, "bigHappy"), (53, "smug")], [AT("point", lf(51))]), CHAR("elder", -6.4, -1.4, 34, "happyArcs", clips=[AT("nod", 6)]), CHAR("gran", 7.4, -1.0, -34, "happyArcs")],
  DOF(path([((-0.3, 4.6, 22.0), (0.2, 5.7, 0)), ((0.1, 4.5, 19.6), (0.3, 5.6, 0))], WIDE, ease="easeOutSine"), 0.002, maxblur=0.003),
  vfx=WORLD(8, [(-3, 4, 3), (3, 1, 4.6), (-6.4, -1.4, 3), (7.4, -1, 3), (0, 13, 5)], lit=True) + [props(NIGHTSBOARD())], heave=BREATH, sfx=[snd("pop", at=lf(52), gain=-8)], dress=False)
# ---- 9. "and tonight, I got the hiccups": hic!
at(55); hc = lf(60); L9 = fr(61) - fr(55)
S("hiccup", at(55), U_, [FACES(KIT(0.0, 4.2, 0, "neutralTalk", (), [AT("shrugOut", lf(57)), AT("hic", hc + 1)]), (0, "neutralTalk"), (hc + 1, "scream"), (hc + 7, "nervous")), FACES(CHAR("smith", -3.9, -1.2, 26, "happyArcs"), (0, "happyArcs"), (hc + 4, "scream")), FACES(CHAR("girl", 3.6, -0.6, -26, "happyArcs", scale=0.84), (0, "happyArcs"), (hc + 5, "nervous"))],
  DOF(path([((1.0, 5.0, 16.4), (0, 4.6, 3.4)), ((0.6, 4.8, 12.0), (0, 4.7, 3.4))], NORMAL, ease="linear"), 0.006, at=(0, 4.6, 4.6), maxblur=0.006),
  vfx=WORLD(9, [(0, 4, 4), (-3.9, -1.2, 3), (3.6, -0.6, 3), (1, 10, 4)], lit=True), heave=BREATH, sfx=[snd("pop_b", at=hc + 1, gain=-2)], dress=False)
# ---- 10. "I drank water upside down": on his head in the tub, legs kicking
at(61); L10 = fr(66) - fr(61); TB = (0.0, 3.0)
def TUB(x, z, r=1.18, h=1.75): return [P("cyl", [x, h / 2, z], [r, h, r * 0.94], "#bfe6f4", opacity=0.26, rough=0.06, segments=48, noShadow=True, noCollide=True, soft=True, name="TUB"), P("cyl", [x, h * 0.44, z], [r * 0.95, h * 0.8, r * 0.9], "#58b4e0", opacity=0.42, rough=0.08, segments=48, noShadow=True, noCollide=True, soft=True, name="TUB"), P("cyl", [x, 0.09, z], [r * 1.05, 0.18], "#9a6a42", segments=40, noCollide=True, name="TUB")] + [TURN([x, h - 0.02, z], [[r - 0.03, 0], [r + 0.07, 0], [r + 0.07, 0.12], [r - 0.03, 0.12]], "#e8f6fc", rough=0.1, noCollide=True, name="TUB")]
BUBB = lambda x, z, n=14: [P("ball", [x + 0.75 * math.sin(k * 2.4), 0.5, z + 0.75 * math.cos(k * 2.4)], [0.07 + 0.05 * (k % 3)] * 3, "#ffffff", opacity=0.7, rough=0.05, detail=2, noShadow=True, noCollide=True, soft=True, show=[k * 3 % 17, 999], anim={"f0": k * 3 % 17, "f1": k * 3 % 17 + 14, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, 1.15, 0]}}) for k in range(n)]
S("water", at(61), U_, [FACES(KIT(TB[0], TB[1], 180, "holdBreath", (), [AT("headstand", 0)], talk=None, blink=False, contactShadow=0.2), (0, "holdBreath")), FACES(CHAR("gran", 4.3, 0.4, -40, "worried", clips=[AT("tremble", 0)]), (0, "worried"))],
  DOF(path([((2.2, 3.5, 13.6), (0.4, 2.9, 2.6)), ((1.6, 3.1, 11.6), (0.35, 2.8, 2.6))], WIDE, ease="easeOutSine"), 0.006, at=(0, 2, 3.6), maxblur=0.006),
  vfx=WORLD(10, [(0, 3, 4), (4.3, 0.4, 3), (1, 9, 4)], lit=True, near=True) + [props(TUB(*TB), BUBB(*TB), [i for k in range(4) for i in SPRAY(0, 1.8, 3, k * 9, 12, spread=2.2, rise=1.8, seed=k)])], heave=BREATH, sfx=[snd("bubbles", at=0, gain=-4), snd("splash", at=0, gain=-6)], dress=False)
# ---- 11. "I ate a whole bag of sugar": the sack empties into his open mouth
at(66); L11 = fr(73) - fr(66); r7 = _r.Random(7)
def SACK(x, y, z, tilt=122):
    """a paper-and-cloth sack tipped over sideways: its open end is at the left, over his mouth; SUGAR printed along its side"""
    a = math.radians(tilt); R_ = lambda dx, dy, dz: [round(x + dx * math.cos(a) - dy * math.sin(a), 3), round(y + dx * math.sin(a) + dy * math.cos(a), 3), z + dz]; CL = {"kind": "fabric", "tile": 0.35, "strength": 0.4}; o = dict(rotZ=tilt, held=True, name="SACK", soft=True)
    return [P("ball", R_(0, -0.35, 0), [1.12, 1.55, 0.82], "#f2ead8", detail=4, tex=CL, **o), P("cyl", R_(0, 1.05, 0), [0.66, 0.9, 0.5], "#eadfc8", segments=28, tex=CL, **o), P("cyl", R_(0, 1.52, 0), [0.74, 0.1, 0.56], "#d8ccb0", segments=28, tex=CL, **o), P("cyl", R_(0, 1.575, 0), [0.6, 0.02, 0.44], "#ffffff", segments=28, glow=0.2, **o),
        P("box", R_(0, -0.35, 0.74), [1.0, 2.0, 0.16], "#3a6cc0", rotZ=tilt, held=True, name="SACK", round=0.2), P("text", R_(0, -0.35, 0.84), [0.62, 1.8, 0.05], "#ffffff", text="SUGAR", rotZ=tilt - 90, held=True, noShadow=True, name="SACK", glow=0.15)]
def POUR(x, y0, y1, z, n=170):
    """a thick white stream: a solid core and hundreds of crystals around it"""
    return [P("cyl", [x, (y0 + y1) / 2, z], [0.1, y0 - y1, 0.1], "#ffffff", glow=0.3, noShadow=True, noCollide=True, soft=True, segments=14)] + [P("box", [x + r7.uniform(-0.24, 0.24), y0, z + r7.uniform(-0.2, 0.2)], [r7.uniform(0.07, 0.15)] * 3, "#ffffff", glow=0.25, rotX=r7.uniform(0, 90), rotY=r7.uniform(0, 90), noShadow=True, noCollide=True, soft=True, show=[f, f + 7], anim={"f0": f, "f1": f + 7, "ease": "in", "from": {"pos": [0, 0, 0]}, "to": {"pos": [r7.uniform(-0.2, 0.2), y1 - y0, r7.uniform(-0.1, 0.35)]}}) for k in range(n) for f in [round(k * 0.38 - 6)]]
SUGARHEAP = [TURN([0.1, 0.05, 4.7], [[1.35, 0], [1.05, 0.08], [0.7, 0.24], [0.35, 0.44], [0.02, 0.52]], "#ffffff", glow=0.12, tex={"kind": "grit", "tile": 0.25, "strength": 0.5}, noCollide=True, soft=True, anim={"f0": 0, "f1": 40, "about": [0.1, 0.05, 4.7], "from": {"scale": [0.15, 0.1, 0.15]}, "to": {"scale": [1, 1, 1]}})] + [P("box", [0.1 + d * math.cos(a), 0.1 + max(0, 0.5 * (1 - d / 1.35)), 4.7 + d * 0.7 * math.sin(a)], [w, w, w], "#ffffff", glow=0.1, rotY=k * 31, rotX=k * 17, noCollide=True, show=[round(4 + d * 16), 999]) for k in range(170) for d, a, w in [(r7.uniform(0.05, 2.1), r7.uniform(0, 6.28), r7.uniform(0.08, 0.2))]]
S("sugar", at(66), U_, [FACES(KIT(0.0, 3.0, 0, "scream", (), [AT("pourOver", 0)], talk=None, blink=False), (0, "scream")), FACES(CHAR("farmer", -4.2, 0.2, 30, "disgust"), (0, "worried"), (12, "disgust"))],
  DOF(path([((1.7, 8.6, 13.4), (0.35, 5.4, 3.2)), ((1.2, 8.3, 11.2), (0.35, 5.5, 3.2))], WIDE, ease="easeOutSine"), 0.006, at=(0, 5, 4), maxblur=0.006),
  vfx=WORLD(11, [(0, 3, 4), (-4.2, 0.2, 3), (1, 9, 4)], lit=True) + [props(SACK(1.48, 8.25, 4.1), POUR(0.16, 7.4, 5.12, 4.0), SUGARHEAP)], heave=BREATH, sfx=[snd("sand", at=0, gain=-4)], dress=False)
# ---- 12. "Grandma even jumped out of a barrel. Hic.": lid flies, gran flies, he only hiccups
at(73); jp = lf(75); h2 = lf(80); L12 = fr(81) - fr(73); BR = (2.7, 2.4)
S("barrel", at(73), U_, [FACES(KIT(-1.9, 3.4, 40, "nervous", (), [AT("gasp", jp + 3), AT("hic", h2)]), (0, "nervous"), (jp + 3, "scream"), (h2 - 6, "worried"), (h2, "scream"), (h2 + 7, "deadpan")), CHAR("gran", BR[0], BR[1], -24, "scream", clips=[AT("cheerLoop", jp)], rise=[[0, -3.9], [jp, -3.9], [jp + 5, 1.7], [jp + 11, 0.5], [10 ** 5, 0.5]], blink=False, contactShadow=0) | {"faces": [{"f": 0, "v": "scream"}, {"f": h2 + 2, "v": "deadpan"}]}],
  DOF(path([((0.6, 5.0, 17.6), (0.3, 4.6, 2.6)), ((0.5, 4.8, 14.4), (0.3, 4.6, 2.6))], WIDE, ease="easeOutSine", shake=[{"f0": jp, "f1": jp + 8, "ampDeg": [0.5, 0.4], "mode": "alt", "decay": 0.75}]), 0.004, at=(0, 4.4, 3), maxblur=0.005),
  vfx=WORLD(12, [(-2, 3.4, 3), (2.7, 2.4, 4), (0.5, 11, 4)], lit=True) + [props(OPENCASK(*BR), TUMBLE([P("cyl", [BR[0], 3.36, BR[1]], [1.36, 0.2], "#a87444", tex=WOODS, segments=32, noCollide=True, soft=True)], jp, jp + 20, (10.5, 11.0, -3.0), (1.4, 0.5, 1.1), ease="linear"), PUFF(BR[0], 3.4, BR[1], jp, 9, "#e8d8c0", 0.7, 2.4, 2.0, 18))], heave=BREATH, sfx=[snd("pop", at=jp, gain=2), snd("whoosh_short", at=jp, gain=-6), snd("pop_b", at=h2, gain=-2)], dress=False, allowTouch=[["gran", "CASK"]])

# ================================================================ the night: no more jokes until the pan
def SKYPT(C, T, fov, u, v, dist=900):
    """a point in the sky that sits at (u, v) of the frame (-1..1 each way) for a camera at C looking at T"""
    f = [T[i] - C[i] for i in range(3)]; L = math.sqrt(sum(k * k for k in f)); f = [k / L for k in f]; rl = math.hypot(f[0], f[2]); r_ = [-f[2] / rl, 0, f[0] / rl]; up = [r_[1] * f[2] - r_[2] * f[1], r_[2] * f[0] - r_[0] * f[2], r_[0] * f[1] - r_[1] * f[0]]
    hh = math.tan(math.radians(fov / 2)) * dist * (4 / 3 if False else 1); hw = hh * 9 / 16; return [round(C[i] + f[i] * dist + r_[i] * u * hw + up[i] * v * hh, 2) for i in range(3)]
# ---- 13. "then the mountain went quiet": his breath stops, his eyes fly open, he is as scared as we are
at(81); qt = lf(84); L13 = fr(86) - fr(81)
S("quiet", at(81), H_, [KIT(-0.2, -30.5, 170, "worried", [], [AT("lookUp", 2), AT("breatheIn", qt + 10)], talk=None)],
  path([((3.6, 4.2, -17.0), (0.2, 14.5, -64)), ((2.4, 4.6, -20.5), (0.2, 16.0, -64))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(13, [(-1.5, -30, 4), (2.6, -20, 3)], heave=None, eyes=[[qt - 2, 0], [qt + 5, 1]], brow=[[qt - 2, 0], [qt + 5, 1]], gaze=[[0, 0, 6], [qt + 8, 0, 6], [qt + 14, 0, -24]]) + [SKYN()] + NOSE([-30, qt - 2]) + [RIM(1.5, -30, 230), LAMPL(-6, 10, -34, 520, 60, "#8fb0ff")],
  sfx=[snd("snore", at=0, gain=-4), snd("clock_tick", at=qt + 10, gain=-8)], dress=False)
# ---- 14. "one by one, the stars went out"
at(86); L14 = fr(93) - fr(86); C14, T14 = (0.6, 2.4, 13.5), (0.0, 26.0, -26); o0 = lf(86) + 8; r14 = _r.Random(4)
_ST = [(-0.72, 0.52), (-0.42, 0.80), (-0.30, 0.44), (-0.10, 0.66), (0.10, 0.88), (0.16, 0.38), (0.36, 0.62), (0.46, 0.84), (0.66, 0.46), (0.76, 0.72), (-0.60, 0.22), (0.52, 0.18)]
STARS14 = [[*SKYPT(C14, T14, WIDE, u, v), 7 + 5 * r14.random(), o0 + round(k * (L14 - o0 - 4) / len(_ST))] for k, (u, v) in enumerate(_ST)]
S("stars", at(86), H_, [KIT(-0.5, 5, 180, "hollowShock", [], [AT("breatheIn", -20), AT("lookUp", 0)], talk=None, blink=False)], path([(C14, T14), ((0.5, 2.3, 13.1), (0.0, 26.6, -26))], WIDE, ease="linear"),
  vfx=NIGHT(14, [(-0.5, 5, 4), (0, 13, 5)], lit=False) + [SKYN(count=260, stars=STARS14), RIM(-1, 1.6, 260)], sfx=[snd("click", at=s_[4], gain=-14) for s_ in STARS14[::2]], dress=False)
# ---- 15. "it was standing right over us": a thin black shape bends in front of the moon
at(93); L15 = fr(99) - fr(93)
S("moon", at(93), H_, [KIT(-1.6, 4.6, 172, "hollowShock", [], [AT("breatheIn", -20), AT("lookUp", -20)], talk=None, blink=False)], path([((1.8, 2.6, 17.5), (2, 41, -50)), ((1.6, 2.6, 16.6), (2, 42, -50))], WIDE, ease="linear"),
  vfx=NIGHT(15, [(-2.2, 5, 4), (0, 13, 5)], lit=False) + [SKYN(MOON, count=160), RIM(-0.5, 2, 260), STALK(size=46, head=[[0, -34, 178, -172], [L15 - 8, 6, 141, -160]], look=[[0, -10, 60, 0], [L15 - 8, 14, 78, 0], [L15 + 10, 20, 72, 8]], mouth=[[0, 0.5], [L15, 1]], body=[[0, -50, 160, -215], [L15, -44, 152, -208]], hands=[[[0, -34, 76, -112], [L15 - 14, -34, 76, -112], [L15 - 4, -21, 50, -98]], [[0, 24, 49, -100]]], feet=[[[0, -34, -46, -280]], [[0, 34, -46, -280]]])],
  sfx=[snd("rumble", at=0, gain=-4), snd("boom", at=L15 - 4, gain=-2)], dress=False)
# ---- 16. "it bent down, and sniffed every chimney": it sucks the smoke out of one, then the next
at(99); c1, c2 = lf(103), lf(105) + 2; L16 = fr(106) - fr(99)
def CHIM(k):
    x, z, yaw, *_x = HOMES[k]; w = 8 + (k % 3) * 0.6; h = 4.2 + (k % 2) * 0.7; q = _rot(x, z, yaw)(w * 0.28, -6.4 * 0.2); return [round(q[0], 2), round(1.2 + h + 6.4 * 0.75 + 2.3, 2), round(q[1], 2)]
A_, B_ = CHIM(2), CHIM(1); NO = lambda c, dx=5.2, dy=6.6, dz=-1.0: [c[0] + dx, c[1] + dy, c[2] + dz]
S("sniff", at(99), H_, [], path([((4.4, 6.2, 11.0), (-12.4, 14.6, -20)), ((3.6, 6.4, 10.0), (-12.2, 13.4, -15))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(16, [], lit=False) + [SKYN([-330, 330, -640, 80], count=200), STALK(size=19, head=[[0, -6, 46, -44], [lf(100) - 4, -6, 46, -44], [c1 - 4, *NO(A_)], [c1 + 8, *NO(A_)], [c2, *NO(B_)], [c2 + 60, *NO(B_)]], look=[[0, 20, -60, 0], [c1 - 4, 44, -74, 0], [c1 + 8, 40, -74, 6], [c2, 44, -80, -6], [L16, 40, -76, -8]], mouth=[[0, 0.12]], body=[[0, 10, 58, -76], [c1, 8, 44, -58], [c2, 8, 42, -46]], hands=[[[0, -8, 60, -40], [c1 - 8, -6.5, 3, -30]], [[0, 10, 3.5, -26], [c1 + 4, 10, 3.5, -26], [c1 + 12, 9, 12, -16], [c2 + 2, 7, 3.2, -9]]], feet=[[[0, -14, -46, -130]], [[0, 26, -46, -130]]]),
    {"type": "steam", "pos": A_, "count": 9, "spread": 0.7, "rise": 4, "size": 1.5, "period": 40, "color": "#e8eefc", "opacity": 0.5, "to": [A_[0] + 2.6, A_[1] + 4.4, A_[2] - 0.6], "on": [0, c1 + 6]}, {"type": "steam", "pos": B_, "count": 9, "spread": 0.8, "rise": 6, "size": 1.5, "period": 50, "color": "#e8eefc", "opacity": 0.42, "on": [0, c2 - 3]}, {"type": "steam", "pos": B_, "count": 9, "spread": 0.7, "rise": 4, "size": 1.5, "period": 34, "color": "#e8eefc", "opacity": 0.5, "to": [B_[0] + 2.6, B_[1] + 4.4, B_[2] - 0.6], "on": [c2 - 3, 999]},
    LAMPL(-8, 22, -4, 240, 34, "#8ab0ff"), LAMPL(-24, 26, -34, 700, 60, "#6f98ff")],
  sfx=[snd("sniff", at=c1 - 6, gain=2), snd("sniff", at=c2, gain=2), snd("boom", at=c1 - 8, gain=-8)], dress=False, shadow={"focus": [-10, 0, -14], "extent": 34})
# ---- 17. "Ten seconds. Twenty. My face turned purple."
PURPLE = "#6238f0"; C17 = ((0.7, 5.6, 13.0), (0.0, 5.0, 1.0)); at(106); cl = lf(108); p0, p1 = lf(109), lf(112) + 6; L17 = fr(113) - fr(106)
def INWORLD(seed, *more, **g): return NIGHT(seed, INROOM, lit=False, **g) + [SKYN([-120, 250, -640, 70], count=500), props(ROOM(**{k: v for k, v in (("glass", True),)})), *more]
KROOM = dict(talk=None, blink=False)
S("purple", at(106), I_, [FACES(KIT(-0.2, 3.0, 0, "holdBreath", (), [AT("breatheIn", -20), AT("tremble", p0)], **KROOM), (0, "holdBreath"), (p0 + 14, "holdTight")) | {"tint": {"color": PURPLE, "keys": [[p0, 0], [p1, 1]]}}],
  path([C17, ((0.3, 5.1, 7.9), (0.0, 4.9, 1.6))], WIDE, ease="easeInOutSine"),
  vfx=INWORLD(17, FACELIGHT(1.6, 6.4, 8.6, 150, "#e6e2ff", 12), LAMPL(0, 8, -9, 130, 20, "#7aa0ff"), STALK(size=30, head=[[0, 0, 90, -60]], look=[[0, 0, 0, 0]], mouth=[[0, 0]], body=[[0, 20, 60, -70]], hands=[[[0, 26, 7.5, -16], [cl - 4, 26, 7.5, -16], [cl + 10, 6.5, 6.2, -14.5], [L17, -3, 5.8, -14]], [[0, 60, 3, -40]]], feet=[[[0, -14, -46, -130]], [[0, 26, -46, -130]]])),
  sfx=[snd("clock_tick", at=0, gain=-4), snd("clock_tick", at=cl, gain=-4), snd("creak", at=cl + 6, gain=-6)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
CALLOUT(106, "10", "number", sub="SECONDS", y=0.14, dur=fr(108) - fr(106) - 2); CALLOUT(108, "20", "number", sub="SECONDS", y=0.14)
# ---- 18. "then it stopped at my window": he looks at us, it comes down behind him
at(113); w0 = lf(115); L18 = fr(119) - fr(113); FZ = -13.6
def ATWIN(head, look, mouth): return STALK(size=13.5, head=head, look=look, mouth=mouth, body=[[0, 3, 34, -46]], hands=[[[0, -7.6, 3.2, -9.2]], [[0, 8.2, 3.2, -9.4]]], feet=[[[0, -14, -46, -90]], [[0, 16, -46, -90]]])
WINL = [LAMPL(0, 2.6, -8.2, 60, 16, "#ffb070"), LAMPL(-9, 14, -20, 130, 34, "#7aa0ff"), LAMPL(9, 13, -20, 200, 34, "#7aa0ff")]
S("window", at(113), I_, [FACES(KIT(-1.7, 3.0, 4, "holdTight", (), [AT("breatheIn", -30), AT("handsOnMouth", -30)], **KROOM), (0, "holdTight"), (w0 + 8, "holdBreath")) | {"tint": {"color": PURPLE, "keys": [[0, 1]]}}],
  path([((0.5, 5.4, 11.2), (0.2, 5.4, 0)), ((0.5, 5.5, 10.4), (0.3, 5.6, 0))], WIDE, ease="easeInOutSine"),
  vfx=INWORLD(18, FACELIGHT(-0.6, 6.4, 8.8, 140, "#e6e2ff", 11), *WINL, ATWIN([[0, 1.6, 26, FZ - 3], [2, 1.6, 26, FZ - 3], [w0 + 6, 1.5, 7.6, FZ], [L18, 1.5, 7.3, FZ + 0.6]], [[0, 0, 0, 0], [w0 + 6, 4, -4, 0], [L18, 4, -4, 14]], [[0, 0]])),
  sfx=[snd("creak", at=0, gain=-4), snd("breath", at=w0 + 6, gain=0)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 19. "And smiled."
at(119); sm = lf(120); L19 = fr(121) - fr(119)
S("smiled", at(119), I_, [], path([((0.3, 6.2, 1.0), (1.9, 6.7, -14)), ((1.0, 6.2, -0.8), (2.0, 6.6, -14))], WIDE, ease="easeInOutSine"),
  vfx=INWORLD(19, LAMPL(0.6, 3.2, -4.0, 46, 16, "#ffb878"), *WINL[1:], ATWIN([[0, 1.5, 7.3, FZ + 0.6], [L19, 1.5, 7.2, FZ + 1.6]], [[0, 4, -4, 14], [L19, 2, -4, 18]], [[0, 0], [sm - 4, 0], [sm + 10, 0.9]])),
  sfx=[snd("teeth", at=sm - 4, gain=0)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 20. "Hic." ... and the head turns
at(121); L20 = fr(122) - fr(121)
S("hic", at(121), I_, [FACES(KIT(-1.7, 3.0, 4, "holdTight", (), [AT("handsOnMouth", -30), AT("hic", 1)], **KROOM), (0, "scream")) | {"tint": {"color": PURPLE, "keys": [[1, 1], [9, 0.25]]}}],
  path([((0.0, 5.3, 9.8), (-0.4, 5.4, 0)), ((0.0, 5.3, 9.4), (-0.3, 5.5, 0))], WIDE, ease="linear", shake=[{"f0": 8, "f1": L20 + 10, "ampDeg": [0.4, 0.4], "mode": "random"}]),
  vfx=INWORLD(20, LAMPL(1.0, 8.4, -2.6, 70, 15, "#d8e4ff"), FACELIGHT(-0.6, 6.4, 8.8, 140, "#e6e2ff", 11), *WINL, ATWIN([[0, 1.5, 7.2, FZ + 1.6], [5, 1.5, 7.2, FZ + 1.6], [14, 1.3, 6.4, FZ + 2.7]], [[0, 2, -4, 18], [4, 2, -4, 18], [9, 2, -4, -8]], [[0, 0.9], [5, 0.9], [12, 1]])),
  sfx=[snd("pop_b", at=1, gain=0), snd("screech", at=9, gain=2)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 21. "I threw my frying pan": off the hook, back over the head, straight through the glass
at(122); th = lf(123); rl = th + 11; L21 = fr(127) - fr(122); r21 = _r.Random(3)
PX, PZ_ = 2.6, 1.4; HOLE = (3.0, 7.2, RZ_)
SHARDS = [P("cyl", [HOLE[0] + r21.uniform(-1.5, 1.5), HOLE[1] + r21.uniform(-1.4, 1.4), HOLE[2] + 0.2], [w, 0.035], "#d4ecfa", segments=3, rough=0.04, glow=0.12, opacity=0.6, rotX=r21.uniform(40, 130), rotY=r21.uniform(0, 180), rotZ=r21.uniform(-40, 40), noShadow=True, noCollide=True, soft=True, show=[rl + 5, 999], anim={"f0": rl + 5, "f1": rl + 28, "ease": "in", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [r21.uniform(-2.6, 2.6), -6.6, r21.uniform(0.4, 3.4)], "rot": [r21.uniform(-300, 300), 0, r21.uniform(-300, 300)]}}) for w in [abs(r21.gauss(0.1, 0.2)) + 0.05 for _ in range(48)]]
def FLYPAN(a, b, f0, f1, turns=(1.5, 0.25, 0.5), ease="linear", **kw): return [dict(i, noCollide=True, show=[f0, f1 + 1], **kw) for i in TUMBLE([dict(j, pos=[j["pos"][0], j["pos"][1], j["pos"][2]]) for j in WALLPAN(*a)], f0, f1, tuple(b[k] - a[k] for k in range(3)), turns, ease)]
S("throw", at(122), I_, [FACES(KIT(PX, PZ_, 176, "scream", (), [AT("stance", 0), AT("throwFar", th)], talk=None, blink=False, prop="pan", propUntil=rl), (0, "scream"))],
  path([((-1.6, 5.6, 11.4), (1.6, 5.8, -4)), ((-1.2, 5.8, 9.8), (1.9, 6.2, -4))], WIDE, ease="easeOutSine", shake=[{"f0": rl + 4, "f1": rl + 12, "ampDeg": [0.8, 0.6], "mode": "alt", "decay": 0.75}]),
  vfx=[dict(v, items=[i for i in v["items"] if i.get("name") != "PAN"]) if v["type"] == "props" else v for v in INWORLD(21, LAMPL(-1.0, 8.4, -2.6, 60, 15, "#d8e4ff"), LAMPL(4.4, 8.0, 8.0, 210, 14, "#dfe2ff"), *WINL)] + [ATWIN([[0, -1.6, 6.6, FZ + 2.7], [rl, -1.6, 6.6, FZ + 2.4], [rl + 9, -1.2, 7.4, FZ + 1.0]], [[0, 2, 10, -8], [rl + 3, 2, 10, -8], [rl + 10, -6, 150, 0]], [[0, 1]]), props(FLYPAN((PX + 1.2, 6.0, PZ_ - 1.6), (3.6, 11.5, -30), rl, rl + 14), SHARDS)],
  sfx=[snd("whoosh_short", at=th + 8, gain=0), snd("glass_break", at=rl + 5, gain=0)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 22. "as far as I could": the pan sails across the moon, high over the village
at(127); L22 = fr(132) - fr(127); Q0, Q1 = (-3, 25, -14), (6, 33, 44)
S("sail", at(127), H_, [], {"fov": WIDE, "keys": [{"f": 0, "pos": [13, 34, -1], "target": [-4, 23, -15]}, {"f": L22, "pos": [16, 31, 30], "target": [5.4, 33.6, 44], "ease": "linear"}]},
  vfx=NIGHT(22, [], lit=False) + [SKYN([-430, 235, 640, 120], count=900), props([dict(i, noCollide=True) for i in TUMBLE(WALLPAN(*Q0, 1.7), 0, L22, tuple(Q1[k] - Q0[k] for k in range(3)), (2.5, 0.5, 1.0), "linear")]), LAMPL(8, 34, -4, 520, 40, "#c8d8ff"), LAMPL(16, 38, 34, 620, 40, "#c8d8ff"), LAMPL(-10, 22, -18, 500, 40, "#8fb0ff")], sfx=[snd("whoosh_air", at=0, gain=-2)], dress=False, allowTouch=[["world", "bare"]])   # the pan flies out over the empty valley
# ---- 23. "Clang!": far away, on bare rock (we look away from the village, over his knees)
at(132); L23 = fr(133) - fr(132); r23 = _r.Random(9)
ROCKS23 = [P("ball", [r23.uniform(-9, 9), 0.1, 34 + r23.uniform(-5, 12)], [r23.uniform(0.5, 1.9), r23.uniform(0.4, 1.2), r23.uniform(0.5, 1.7)], ("#8a8c98", "#747684", "#9a9ca8")[k % 3], detail=2, flat=True, rotY=k * 40, noCollide=True) for k in range(26)] + [P("ball", [0.2, 0.3, 32], [2.9, 1.5, 2.3], "#8a8c98", detail=3, tex={"kind": "stone", "tile": 2}, noCollide=True)]
_SP = SPARKS([0.3, 1.9, 31.4], 0, 46, 14); _SP = [_SP] if isinstance(_SP, dict) else _SP
S("clang", at(132), H_, [], path([((3.4, 2.3, 21.5), (0.2, 2.8, 32)), ((3.0, 2.5, 22.6), (0.2, 3.0, 32))], WIDE, shake=IMPACT(0), ease="easeOutQuad"),
  vfx=[GIANT(None, gaze=[[0, 0, 0]]), {**props(FAR), "still": True}, SKYN([-190, 330, 760, 90], count=900), props(ROCKS23, [dict(i, rock={"about": [0.3, 1.5, 31.2], "deg": 17, "period": 7, "both": True, "decay": 12}, noCollide=True) for i in ROT_ITEMS(WALLPAN(0.3, 2.75, 31.2, 1.25), 0.3, 31.2, 180)]), LAMPL(5, 7, 24, 190, 26, "#c8d8ff"), *_SP],
  sfx=[snd("clang", at=0, gain=5), snd("boom", at=0, gain=-10)], dress=False, shadow={"focus": [0, 0, 32], "extent": 18})
CALLOUT(132, "CLANG!", "stamp", y=0.15, rot=-7)
# ---- 24. "And it ran after the pan": on all fours, over his belly and away, everybody watching from behind the fence
at(133); L24 = fr(139) - fr(133); Z0R, Z1R = 26.0, 168.0; zr = lambda f: Z0R + (Z1R - Z0R) * f / L24
def GALLOP(ph, dx, reach, n=13):
    """keys for one hand or foot: planted, then swung forward over the ground, period n frames"""
    out = []; sp = (Z1R - Z0R) / L24; ground = lambda z: 2.0 if z < 34 else max(-12.0, 2.0 - (z - 34) * 0.32) if z < 78 else -12.0
    for k in range(-1, L24 // n + 2):
        f0 = (k + ph) * n; a = zr(f0) + reach; out += [[round(f0, 1), dx, ground(a), round(a, 1)], [round(f0 + n * 0.45, 1), dx, ground(a), round(a, 1)], [round(f0 + n * 0.75, 1), dx * 1.2, ground(a) + 15, round(a + sp * n * 0.5, 1)]]
    return out
S("runs", at(133), H_, [KIT(-3.0, -16.5, 0, "hollowShock", [], [AT("breatheIn", -30)], talk=None, blink=False), CHAR("gran", 3.4, -17.5, 0, "hollowShock", clips=[AT("breatheIn", -30)], blink=False)],
  path([((0.4, 6.2, -26.0), (1.0, 9.0, 30)), ((0.2, 6.6, -26.6), (1.5, 9.5, 60))], WIDE, ease="easeOutSine", shake=[{"f0": 0, "f1": L24, "ampDeg": [0.35, 0.3], "mode": "random"}]),
  vfx=NIGHT(24, [(-3, -16.5, 3), (3.4, -17.5, 3), (0, -24, 5)], lit=False) + [SKYN([120, 420, 760, 130], count=900), RIM(-3, -26, 70), LAMPL(6, 8, -25, 60, 14, "#a8c0ff"),
    STALK(size=22, head=[[f, 1.5 + 2.5 * math.sin(f * 0.48), 40 + 4 * math.sin(f * 0.48 + 1) - 14 * f / L24, round(zr(f) + 30, 1)] for f in range(0, L24 + 2, 2)], look=[[f, 12 + 10 * math.sin(f * 0.48), 0, 6 * math.sin(f * 0.24)] for f in range(0, L24 + 2, 2)], mouth=[[0, 0.8]], body=[[f, 1, 40 + 5 * math.sin(f * 0.48) - 16 * f / L24, round(zr(f) + 6, 1)] for f in range(0, L24 + 2, 2)], hands=[GALLOP(0.0, -11, 26), GALLOP(0.18, 13, 26)], feet=[GALLOP(0.5, -12, -22), GALLOP(0.66, 13, -22)])],
  sfx=[snd("boom", at=k, gain=-4 - k / 8) for k in range(0, L24, 13)], dress=False, shadow={"focus": [0, 0, 0], "extent": 50})
# ---- 25. "Everybody breathed out": one white cloud over the whole street, the lamps come back
at(139); ex = lf(140); L25 = fr(142) - fr(139)
OUT = [("kit", 0.0, 4.6, 0), ("gran", -4.4, 1.6, 14), ("farmer", 4.6, 0.6, -14), ("girl", -2.6, -2.8, 8), ("smith", 3.0, -5.4, -8), ("elder", -7.0, -4.6, 20)]
S("breatheout", at(139), V_, [CHAR(w, x, z, y_, "holdBreath", clips=[AT("breatheIn", -30), AT("breatheOut", ex + k)], **({"scale": 0.84} if w == "girl" else {})) | {"faces": [{"f": 0, "v": "holdBreath"}, {"f": ex + k, "v": "mouthSmall"}, {"f": ex + k + 16, "v": "happyArcs"}]} for k, (w, x, z, y_) in enumerate(OUT)],
  path([((0.9, 6.0, 20.6), (0, 5.4, -4)), ((0.6, 5.4, 16.8), (0, 5.2, -4))], WIDE, ease="easeOutCubic"),
  vfx=LIGHTUP(NIGHT(25, [(x, z, 3) for _, x, z, _y in OUT] + [(0, 12, 5)], heave=None, eyes=1, brow=1, gaze=[[0, 0, -24]]), ex + 4) + [SKYN([-120, 250, -640, 70]), props(*[BREATHS(x + (0.75 if k % 2 else -0.75), 4.25 * (0.84 if w == "girl" else 1), z + 0.9, 74 if k % 2 else -74, ex + k, 12, 0.85, go=2.7) for k, (w, x, z, y_) in enumerate(OUT)]), FACELIGHT(2, 7.2, 12, 60)],
  crowds=[HOLDERS([-12, -30, 12, -13], 9, 12, 0, HOUSE_BUSY, mood="calm")], sfx=[snd("breath_out", at=ex, gain=2)], dress=False)
# ---- 26. "Except the giant. He looked at me and whispered: there are two": one long push-in, no cut
at(142); gi = lf(144); lk = lf(146); m = [lf(151), lf(152), lf(153)]; L26 = fr(154) - fr(142)
S("whisper", at(142), H_, [KIT(0.0, -30.5, 174, "worried", [], [AT("headTip", gi), AT("tremble", m[0])], talk=None)],
  path([((3.8, 4.4, -16.0), (0.0, 13.0, -64)), ((1.8, 5.0, -23.0), (0.3, 11.6, -64))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(27, [(0, -30, 4), (3, -20, 4)], heave=None, eyes=[[0, 1], [m[0] - 4, 0.86]], brow=1, gaze=[[0, 0, -24], [lk, 0, -24], [lk + 7, 0, 25], [m[2] + 8, 0, 25], [m[2] + 13, 0, -26]], nod=[[lk, 0], [lk + 9, 7]], lean=[[lk, 0], [m[0], 6]], mouth=[[m[0] - 3, 0], [m[0] + 3, 0.85], [m[0] + 10, 0.7], [m[1] - 3, 0.12], [m[1] + 3, 0.7], [m[1] + 10, 0.55], [m[2] - 3, 0.1], [m[2] + 4, 1], [m[2] + 14, 0.8], [m[2] + 22, 0.05]]) + [SKYN(count=300), RIM(1.5, -30, 230), LAMPL(0.5, 13.0, -41, 330, 27, "#9ab4ff"), LAMPL(-6, 10, -34, 540, 60, "#8fb0ff")], sfx=[snd("clock_tick", at=2, gain=-6), snd("clock_tick", at=gi, gain=-6), snd("rumble", at=m[0] - 4, gain=-12)], dress=False)
# ---- 27. "And then, the sky blinked."
at(154); op = lf(158) - 2; END = 16
S("blink", at(154), H_, [KIT(0, 4, 180, "hollowShock", [], [AT("lookUp", 4), AT("gasp", op + 2)], talk=None)], path([((0.8, 2.6, 14.5), (0, 30, -30)), ((0.8, 2.6, 13.6), (0, 30, -30))], WIDE, ease="linear"),
  vfx=NIGHT(28, [(0, 4, 4), (0, 12, 5)], lit=False) + [SKYN(count=140), RIM(0, 1, 260), {"type": "skyeyes", "pos": [0, 150, -80], "span": [420, 300], "main": [2, -44, 78], "drop": -62, "target": [0, 3, 14], "open": [[op - 6, 0], [op, 0.16], [op + 5, 1], [op + 10, 1], [op + 13, 0.0], [op + 15, 0.0], [op + 19, 1]], "seen": [[op - 14, 0], [op - 4, 1]], "pin": [[0, 0.2], [op + 5, 0.2], [op + 9, 0.9]], "gaze": [[0, 0.0, -0.05]]}], sfx=[snd("boom", at=op, gain=2), snd("rumble", at=max(0, op - 20), gain=-4)], dress=False)

for s_ in shots:
    for v_ in s_["vfx"]:
        if v_["type"] == "giant": v_["heave"] = s_.get("heave")
story = {"audio": "audio/mountain.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
