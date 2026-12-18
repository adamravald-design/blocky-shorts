"""Writes story.json for 'What It Takes To Make Glass'. One line per shot, cued on word indices.
usage (from the studio folder): python3 projects/glass/make_story.py"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []
CUE = [0]
lf = lambda w: fr(w) - fr(CUE[0])          # local frame of word w inside the current shot

# ---------------------------------------------------------------- looks
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY_L = {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 1.0}, "key": {"color": "#fff0d8", "intensity": 3.0, "from": [0.5, 0.62, 0.62], "shadow": True}}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004}, "lights": DAY_L,
       "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.2, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
NIGHT_POST = {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.36, "radius": 0.8, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.98, 0.93], "gamma": 1, "vignette": 0}}
FIRE_N = {"post": NIGHT_POST, "lights": {"hemi": {"sky": "#9a6a60", "ground": "#3a2018", "intensity": 1.4}, "key": {"color": "#ffd8c0", "intensity": 2.6, "from": [0.5, 0.55, 0.8], "shadow": True}}}
STORM_SKY = {"top": "#1a2030", "horizon": "#4a5670", "gradientHeight": 0.5, "haze": "#56607a", "hazeHeight": 0.05, "cloudLight": "#6a7490", "cloudDark": "#1c2230", "cloudCover": 0.75, "cloudScale": 1.1, "cloudSeed": 7}
STORM = {"sky": STORM_SKY, "fog": {"color": "#3a4458", "density": 0.005}, "post": NIGHT_POST,
         "lights": {"hemi": {"sky": "#7a88aa", "ground": "#2a2a34", "intensity": 1.5}, "key": {"color": "#d8e4ff", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
FLASH = {**STORM, "post": {**NIGHT_POST, "exposure": 1.1, "bloom": {"strength": 0.3, "radius": 0.8, "threshold": 0.93}},
         "lights": {"hemi": {"sky": "#c8d4ff", "ground": "#4a4a5a", "intensity": 2.4}, "key": {"color": "#eef4ff", "intensity": 3.6, "from": [-0.3, 0.9, 0.5], "shadow": True}}}
KITCH_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.5}, "key": {"color": "#ffe6c0", "intensity": 2.4, "from": [0.5, 0.65, 0.7], "shadow": True}}}
KITCH_HOT = {"lights": {"hemi": {"sky": "#e8c8a8", "ground": "#7a4a30", "intensity": 1.3}, "key": {"color": "#ffc890", "intensity": 2.6, "from": [-0.6, 0.5, 0.6], "shadow": True}},
             "post": {**NIGHT_POST, "bloom": {"strength": 0.22, "radius": 0.6, "threshold": 0.96}}}
KITCH_COOL = {"lights": {"hemi": {"sky": "#d8e2ec", "ground": "#7a7a80", "intensity": 1.6}, "key": {"color": "#e8f0ff", "intensity": 2.2, "from": [0.5, 0.65, 0.7], "shadow": True}}}
RAIN_L = {"lights": {"hemi": {"sky": "#b0bacc", "ground": "#70757f", "intensity": 1.9}, "key": {"color": "#e6ecf8", "intensity": 1.2, "from": [0.4, 0.8, 0.7], "shadow": False}},
          "fog": {"color": "#8a93a4", "density": 0.012}}
BEACH_G = {"ground": {"dark": "#b89a68", "light": "#ead6a6", "straw": "#c8aa78", "strawCount": 300, "repeat": 40}, "houses": {"count": 0}}
PLAZA_P = {"sign": {"x": -9.55, "y": -80, "z": -18, "w": 4, "h": 7, "panel": "#786a92", "trim": "#847690", "glyph": "#8f8068", "yaw": 0}}

SCENES = {
    "plaza":   dict(set="tabletPlaza", setParams=PLAZA_P, look="DAY_COOL", lookOverrides=DAY, shadow={"focus": [0, 0, -3], "extent": 30}),
    "camp":    dict(set="nightField", setParams={"houses": {"lit": 0.5}}, look="NIGHT_EMBER", lookOverrides=FIRE_N, shadow={"focus": [0, 0, 0], "extent": 20}),
    "lab":     dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "labHot":  dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_HOT, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "labCool": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_COOL, shadow={"focus": [-4, 3, -4], "extent": 26}),
    "rain":    dict(set="waterStreet", setParams={"houses": {"lit": 0.3}}, look="RAIN_OVERCAST", lookOverrides=RAIN_L, shadow={"focus": [2, 0, -6], "extent": 40}),
    "town":    dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.2}}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -10], "extent": 50}),
    "storm":   dict(set="nightField", setParams=BEACH_G, look="NIGHT_EMBER", lookOverrides=STORM, shadow={"focus": [0, 0, -6], "extent": 40}),
    "flash":   dict(set="nightField", setParams=BEACH_G, look="NIGHT_EMBER", lookOverrides=FLASH, shadow={"focus": [0, 0, -6], "extent": 40}),
    "beach":   dict(set="nightField", setParams=BEACH_G, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -4], "extent": 40}),
}

# ---------------------------------------------------------------- props (assets)
def P(shape, pos, size, color, **kw): return dict(shape=shape, pos=list(pos), size=list(size), color=color, **kw)
def props(*groups):
    items = []
    for g in groups: items += g
    return {"type": "props", "items": items}

def PEDESTAL(x, z):
    return [P("cyl", [x, 1.1, z], [0.95, 2.2, 1.05], "#eceae4"), P("cyl", [x, 2.28, z], [1.15, 0.16], "#1f9e9a"), P("cyl", [x, 0.08, z], [1.25, 0.16], "#c8c4bc")]
def SAND(x, y, z, s=1.0):
    return [P("cyl", [x, y + 0.45 * s, z], [0.35 * s, 0.9 * s, 1.35 * s], "#e3c48c"), P("cyl", [x + 0.2 * s, y + 1.0 * s, z + 0.1 * s], [0.05 * s, 0.25 * s, 0.4 * s], "#d6b47a"),
            P("box", [x + 1.0 * s, y + 0.05 * s, z + 0.6 * s], [0.18 * s, 0.1 * s, 0.18 * s], "#d0ae76", rotY=30), P("box", [x - 1.1 * s, y + 0.05 * s, z + 0.3 * s], [0.15 * s, 0.1 * s, 0.15 * s], "#e8cc96", rotY=60)]
def SODA(x, y, z, s=1.0):
    return [P("cyl", [x, y + 0.4 * s, z], [0.3 * s, 0.8 * s, 1.2 * s], "#f6f6f2"),
            P("box", [x - 0.8 * s, y + 1.0 * s, z - 0.6 * s], [1.1 * s, 2.0 * s, 0.7 * s], "#d8c8a0", rotY=-15), P("box", [x - 0.8 * s, y + 1.2 * s, z - 0.24 * s], [1.12 * s, 0.4 * s, 0.05 * s], "#3a7ac8", rotY=-15)]
def LIME(x, y, z, s=1.0):
    rocks = [(0, 0.45, 0, 0.9, 25, 10, "#b8b4a8"), (0.75, 0.35, 0.35, 0.7, 50, -15, "#a8a498"), (-0.7, 0.32, 0.3, 0.65, 10, 20, "#c4c0b4"), (0.15, 1.05, 0.1, 0.55, 70, 30, "#bcb8ac")]
    it = [P("box", [x + dx * s, y + dy * s, z + dz * s], [r * s, r * s, r * s], c, rotY=ry, rotZ=rz) for dx, dy, dz, r, ry, rz, c in rocks]
    return it + [P("cyl", [x + 1.3 * s, y + 0.2 * s, z + 0.9 * s], [0.15 * s, 0.4 * s, 0.6 * s], "#e8e6e0")]
def PANE(x, y, z, w=2.2, h=2.8, yaw=0, tint="#bfe6ee", glow=0.3, broken=0.0):
    it = [P("box", [x, y, z], [w, h * (1 - broken), 0.12], tint, rotY=yaw, glow=glow)]
    if not broken: it += [P("box", [x, y + h / 2 - 0.25, z + 0.07], [w * 0.7, 0.08, 0.02], "#ffffff", rotY=yaw, glow=1.2, rotZ=-25)]
    return it
def THERMO(x, z, level, s=1.0, top=1700):
    h = 8 * s; base = 0.4 * s
    return [P("cyl", [x, base + h / 2, z], [0.42 * s, h], "#f4f4f4"), P("cyl", [x, base, z + 0.05], [0.85 * s, 0.9 * s], "#e02a2a", glow=0.8),
            P("cyl", [x, base + h * level / 2, z + 0.3 * s], [0.24 * s, h * level], "#e02a2a", glow=0.9),
            P("box", [x, base + h * 0.97, z], [1.4 * s, 0.12 * s, 0.6 * s], "#2a2a2a")] + \
           [P("box", [x + 0.55 * s, base + h * f, z + 0.1], [0.35 * s, 0.06 * s, 0.1], "#3a3a3a") for f in (0.2, 0.4, 0.6, 0.8)]
def CRYSTALS(x, z, s=1.0):
    spec = [(0, 0, 2.6, 0, 0, "#f4eef6"), (1.1, 0.4, 1.8, 20, -18, "#f6dcea"), (-1.0, 0.3, 2.0, -15, 22, "#eef2f8"), (0.4, -0.9, 1.4, 35, 10, "#e8e0f0"), (-0.5, 1.0, 1.1, 10, -30, "#fae8f0")]
    it = []
    for dx, dz, h, rz, rx, c in spec:
        it += [P("box", [x + dx * s, h * s / 2, z + dz * s], [0.55 * s, h * s, 0.55 * s], c, rotZ=rz, rotX=rx, rotY=45, glow=0.12),
               P("box", [x + dx * s - math.sin(math.radians(rz)) * h * s / 2, h * s + 0.05, z + dz * s], [0.3 * s, 0.45 * s, 0.3 * s], c, rotZ=rz + 45, rotX=rx, rotY=45, glow=0.12)]
    return it + [P("cyl", [x, 0.08, z], [2.2 * s, 0.16, 2.4 * s], "#e3c48c")]
def CAMPFIRE(x, z, pot=True, hot=False):
    it = [P("box", [x + math.cos(a) * 1.5, 0.22, z + math.sin(a) * 1.5], [0.5, 0.44, 0.5], "#6a6a70", rotY=math.degrees(a)) for a in [k * math.pi / 4 for k in range(8)]]
    it += [P("box", [x - 0.4, 0.25, z + 0.2], [1.8, 0.3, 0.3], "#5a3a22", rotY=35), P("box", [x + 0.4, 0.25, z + 0.2], [1.8, 0.3, 0.3], "#5a3a22", rotY=-35),
           P("box", [x, 0.4, z - 0.3], [1.7, 0.3, 0.3], "#4a2e1a", rotY=90)]
    if pot:
        it += [P("box", [x - 1.0, 1.3, z], [0.12, 2.6, 0.12], "#2a2a2a"), P("box", [x + 1.0, 1.3, z], [0.12, 2.6, 0.12], "#2a2a2a"), P("box", [x, 2.55, z], [2.2, 0.1, 0.1], "#2a2a2a"),
               P("cyl", [x, 1.75, z], [0.75, 0.9, 0.55], "#34343a"), P("cyl", [x, 2.2, z], [0.68, 0.06], "#e8b878" if hot else "#e3c48c")]
    return it
def FURNACE(x, z, hot=True):
    it = [P("box", [x, 2.6, z], [4.6, 5.2, 3.6], "#7a3a2a"), P("box", [x, 5.4, z], [5.0, 0.5, 4.0], "#5a2a1e"),
          P("cyl", [x + 1.2, 8.5, z - 0.5], [0.6, 6, 0.7], "#4a4440"), P("box", [x, 2.2, z + 1.82], [2.4, 1.8, 0.1], "#ff7a1a" if hot else "#3a2a22", glow=1.4 if hot else 0),
          P("box", [x, 3.3, z + 1.85], [2.8, 0.25, 0.12], "#3a3a3a"), P("box", [x, 1.1, z + 1.85], [2.8, 0.25, 0.12], "#3a3a3a")]
    it += [P("box", [x + dx, 0.6 + dy, z + 1.81], [1.1, 0.04, 0.02], "#5a2a1e") for dx in (-1.6, 1.6) for dy in (0.9, 1.8, 2.7, 3.6)]
    return it
def BENCH(x, z):
    return [P("box", [x, 2.75, z], [6, 0.3, 2.6], "#8a6a48"), P("box", [x, 2.92, z], [5.6, 0.05, 2.2], "#3a3a40")] + \
           [P("box", [x + sx, 1.3, z + sz], [0.3, 2.6, 0.3], "#5a4030") for sx in (-2.7, 2.7) for sz in (-1.1, 1.1)]
def CRUCIBLE(x, y, z, hot=0.0):
    c = "#ff8a20" if hot else "#e3c48c"
    return [P("cyl", [x, y + 0.45, z], [0.7, 0.9, 0.5], "#4a4a52"), P("cyl", [x, y + 0.88, z], [0.62, 0.06], c, glow=1.1 * hot)]
def HONEY(x, y, z):
    return [P("cyl", [x, y, z], [0.1, 4.5], "#8a8a92", rotZ=80), P("cyl", [x + 1.6, y - 0.1, z], [0.55, 0.8, 0.45], "#ff9a2a", glow=1.0),
            P("cyl", [x + 1.6, y - 0.8, z], [0.18, 0.9, 0.08], "#ffb04a", glow=1.1), P("cyl", [x + 1.6, y - 1.45, z], [0.14, 0.28, 0.14], "#ffc060", glow=1.2)]
def BOLT(x, z, top=30, ground=0.0):
    pts = [(x, top), (x + 2.2, top * 0.72), (x - 0.8, top * 0.5), (x + 1.6, top * 0.28), (x + 0.2, ground)]
    it = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); ang = math.degrees(math.atan2(x1 - x0, y1 - y0))
        it += [P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z], [0.5, L + 0.4, 0.5], "#f2f6ff", rotZ=-ang, glow=3), P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z - 0.3], [1.4, L, 0.2], "#8ab0ff", rotZ=-ang, glow=1.2)]
    return it
def TUBES(x, z, s=1.0, hot=True):
    c, g = ("#ffd890", 0.55) if hot else ("#d8d0b8", 0.2)
    spec = [(0, 0, 1.6, 10, 0), (0.5, 0.3, 1.0, -35, 20), (-0.4, 0.2, 1.1, 30, -10), (0.2, -0.4, 0.8, 60, 30), (-0.7, -0.2, 0.7, -60, 0)]
    return [P("cyl", [x + dx * s, 0.25 + h * s * 0.3, z + dz * s], [0.13 * s, h * s, 0.1 * s], c, rotZ=rz, rotX=rx, glow=g) for dx, dz, h, rz, rx in spec] + \
           [P("cyl", [x, 0.06, z], [1.6 * s, 0.12, 1.8 * s], "#5a4a3a")]
SEA = lambda z=-24: {"type": "water", "pos": [0, 0.06, z - 150], "size": [500, 300]}
SEA_N = lambda z=-24: {"type": "water", "pos": [0, 0.06, z - 150], "size": [500, 300], "deep": "#0f2a4a", "light": "#2a4a7a", "line": "#8ab0e0", "lineAmount": 0.3}
def HOUSE_WINDOWS(): return []

# ---------------------------------------------------------------- actors, cameras, effects
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "happyArcs": "dotSmile", "hollowShock": "blank", "scream": "hollowShock", "disgust": "deadpan", "eyesClosedTalk": "neutralTalk", "dotSmile": "happyArcs"}
def KIT(x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": "kit", "pos": [x, z], "yaw": yaw, "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in clips]
    a.update(kw); return a
def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.07) if near else push) for i in range(3)]
    p1[1] += rise
    if not to: p1[0] += 0.7 * (1 if len(shots) % 2 else -1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys += [{"u": 1, "pos": p1, "target": t, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.5, dist=8.0, h=4.9, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=9, ty=4, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def obj(x, y, z, dist=7, side=2, h=None, **kw): return cam([x, y, z], [x + side, (h if h is not None else y + 2.2), z + dist], **kw)
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=40: [{"f0": f, "f1": f + n, "ampDeg": [0.04, 0.4], "mode": "alt", "bursts": 2}]
FLAME = lambda x, y, z, size=2.2, light=9: {"type": "flame", "pos": [x, y, z], "size": size, "light": light}
EMBERS = lambda c, n=140, box=(8, 10, 8), size=0.11: {"type": "embers", "count": n, "box": list(box), "centre": list(c), "size": size}
RAIN = lambda c, n=1500, box=(30, 24, 18): {"type": "rain", "count": n, "box": list(box), "centre": list(c)}
STEAM = lambda pos, n=10, size=1.2, color="#f2efe9", op=0.45, spread=1.2, rise=5: {"type": "steam", "pos": list(pos), "count": n, "spread": spread, "rise": rise, "size": size, "color": color, "opacity": op}
CLOUD = lambda pos, size=15, dark=0.9, rain=1.0, glow=0.22: {"type": "cloud", "pos": list(pos), "size": size, "dark": dark, "rain": rain, "glow": glow}
def crowd(area, n, pal="water", facing=0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": 0, "seed": seed, **kw}
TOWNFOLK = lambda seed=1, mood="calm": [crowd([-6, -70, 12, -16], 30, "water", 0, seed, mood=mood, walk=0.5, walkDir=0, bothWays=True),
                                       crowd([-6, -70, 12, -16], 22, "fire", 0, seed + 5, mood=mood, walk=0.5, walkDir=0, bothWays=True)]
PLAZA_DRESS = [P("box", [-12, 0.8, -14], [1.6, 1.6, 1.6], "#8a6a48", rotY=25), P("box", [-11.8, 2.2, -14.2], [1.1, 1.1, 1.1], "#9a7a54"),
               P("cyl", [12, 0.9, -16], [0.75, 1.8, 0.65], "#6a4a30"), P("cyl", [13.4, 0.9, -15.4], [0.75, 1.8, 0.65], "#6a4a30"),
               P("cyl", [-14, 5, -22], [0.14, 10], "#4a3a30"), P("box", [-13.1, 8.2, -22], [1.7, 3.2, 0.08], "#1f9e9a"),
               P("cyl", [14, 5, -22], [0.14, 10], "#4a3a30"), P("box", [14.9, 8.2, -22], [1.7, 3.2, 0.08], "#e8b83a")]
LAB_DRESS = [P("box", [-10.5, 3.2, -10], [5, 6.4, 1.4], "#8a5a3a"), P("box", [-10.5, 4.3, -9.25], [4.6, 0.15, 0.2], "#5a3a26"), P("box", [-10.5, 2.1, -9.25], [4.6, 0.15, 0.2], "#5a3a26"),
             P("cyl", [-11.6, 4.75, -9.6], [0.3, 0.8], "#4a7a9a"), P("cyl", [-10.6, 4.7, -9.6], [0.35, 0.7], "#e8e8e0"), P("cyl", [-9.5, 4.8, -9.6], [0.25, 0.9], "#5a8a4a"),
             P("cyl", [-11.2, 2.6, -9.6], [0.4, 0.8], "#c8502a"), P("box", [-9.8, 2.5, -9.6], [1.2, 0.6, 0.6], "#d8c8a0"),
             P("box", [3, 7.2, -10.8], [3.4, 2.4, 0.15], "#f4f0e6"), P("box", [2.2, 7.6, -10.7], [1.2, 0.12, 0.05], "#1f9e9a"), P("box", [3.6, 6.8, -10.7], [1.6, 0.12, 0.05], "#e02a2a"),
             P("box", [8.5, 4.6, -10.6], [4.2, 0.2, 0.9], "#6a4a30"), P("cyl", [7.4, 5.1, -10.6], [0.4, 0.8], "#4a7a9a"), P("cyl", [9.7, 5.15, -10.6], [0.3, 0.9], "#5a8a4a"),
             P("box", [-2, 0.03, -4], [11, 0.06, 7], "#3a5a6a"), P("box", [-2, 0.045, -4], [9.6, 0.06, 5.6], "#5a7a8a")]
BEACH_DRESS = [P("cyl", [9, 2.5, -10], [0.25, 5], "#8a6a48"), P("box", [9, 5.2, -10], [4, 0.2, 4], "#e84a3a", rotZ=8),
               P("box", [-8, 0.4, -6], [1.2, 0.8, 0.9], "#6a6a70", rotY=30), P("box", [-9.2, 0.3, -5.2], [0.8, 0.6, 0.7], "#7a7a80", rotY=10),
               P("box", [5, 0.08, -3], [1.6, 0.12, 3.4], "#2f8fd8", rotY=-20), P("cyl", [-4, 0.15, -12], [0.5, 0.3], "#f0e8d8")]
DRESS = {"plaza": PLAZA_DRESS, "lab": LAB_DRESS, "labHot": LAB_DRESS, "labCool": LAB_DRESS, "beach": BEACH_DRESS, "storm": BEACH_DRESS[:4], "flash": BEACH_DRESS[:4]}
LAYER = {"camp": ("fire", -3), "rain": ("rain_heavy", -2), "storm": ("rain_light", -4), "flash": ("rain_light", -4), "labHot": ("fire", -10)}

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), sound=None, dress=True, **over):
    CUE[0] = cue
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    v = list(vfx)
    if dress and scene in DRESS: v.append(props(DRESS[scene]))
    if v: s["vfx"] = v
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, val in over.items():
        if isinstance(val, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **val}
        else: s[k] = val
    sx = list(sfx)
    if scene in LAYER: sx.append({"type": LAYER[scene][0], "at": 0, "dur": "shot", "gain": LAYER[scene][1]})
    if sx: s["sfx"] = sx
    shots.append(s)

def live(shot_last_word):
    """give every actor a second face half-way through a shot if it only has one"""
    pass

def snd(t, w=None, at=None, gain=None, lead=None):
    d = {"type": t}
    if w is not None: d["word"] = w
    if at is not None: d["at"] = at
    if gain is not None: d["gain"] = gain
    if lead is not None: d["lead"] = lead
    return d

# ================================================================ HOOK (0-16)
PEDS = lambda n, fill=True: PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + \
    ((SAND(-3.2, 2.36, -4, 0.7) if n >= 1 else []) + (SODA(0, 2.36, -5, 0.7) if n >= 2 else []) + (LIME(3.2, 2.36, -4, 0.7) if n >= 3 else []) if fill else [])
S("hook", 0, "plaza", [KIT(-1.2, 0, 15, "neutralTalk", [(3, "bigHappy")], [("presentPlate", -10)])],
  med(-0.6, -1.0, side=1.5, dist=13, ty=3.8, whip=-9, push=0.25), vfx=[props(PEDS(0), PANE(0.9, 3.5, 1.4, 1.6, 2.0, 15, glow=0.4))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 2)])
S("three", 3, "plaza", [KIT(-1.0, 0, 10, "bigHappy", [(6, "smug")], [("handUpQuick", 6)])],
  close(-1.0, 0, side=1.2), vfx=[props(PEDS(0))], sfx=[snd("pop_c", 6)])
S("most", 8, "plaza", [KIT(0, 0, -10, "smug", [(11, "deadpan")])],
  med(0, 0, side=-2.5, dist=12.5), crowds=[crowd([-12, -26, 12, -12], 16, "water", 0, 4, mood="stunned")], vfx=[props(PEDS(0))], sfx=[snd("click", 12)])
S("sand_hero", 13, "plaza", [], obj(-3.2, 3.0, -4, dist=6, side=1.5, h=3.4, push=0.2, whip=6), vfx=[props(PEDS(1))], sfx=[snd("bell_pop", 13), snd("whoosh_short", at=0)])
S("plain_sand", 14, "plaza", [KIT(-1.0, -1.5, 30, "neutralTalk", [(16, "deadpan")], [("reachForward", 15)])],
  med(-2.0, -2.5, side=3.5, dist=11), vfx=[props(PEDS(1), SAND(-3.6, 0, -0.2, 1.2))], sfx=[snd("pop_soft", 16)])
# ================================================================ QUARTZ (17-31)
S("quartz", 17, "plaza", [KIT(-4.5, -1, 35, "neutralTalk", [(21, "bigHappy")], look=[0.04, 0.0])],
  wide(0.5, -3, side=3, dist=17, h=5.5, ty=3, whip=8, push=0.25), vfx=[props(CRYSTALS(1.5, -3.5, 1.6))], sfx=[snd("whoosh_air", at=0), snd("bell_pop", 24)])
S("melts", 25, "plaza", [KIT(-2.2, -1, 20, "neutralTalk", [(29, "hollowShock")], [("pointUp", 27)])],
  med(-0.6, -1.5, side=2.5, dist=13.5, ty=4.6), vfx=[props(THERMO(1.8, -2.5, 0.0))], sfx=[snd("pop_c", 26)])
S("1700", 30, "plaza", [], cam([1.8, 6.8, -2.5], [3.2, 6.0, 6.5], push=0.12, shake=IMPACT(lf(31))),
  vfx=[props(THERMO(1.8, -2.5, 0.98))], sfx=[snd("riser", 31, lead=1.0), snd("camera_shutter", 31)], sound="hit")
# ================================================================ CAMPFIRE (32-53)
S("campfire", 32, "camp", [KIT(-2.4, 0.4, 35, "bigHappy", [(34, "neutralTalk")], [("reachForward", 34)])],
  wide(-0.4, 0, side=4, dist=14, h=6, ty=2.8, push=0.25), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2))], sfx=[snd("transition", at=0)])
S("nothing", 37, "camp", [KIT(-2.4, 0.4, 25, "blank", [(37, "deadpan")])], close(-2.4, 0.4, side=2.0), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2))],
  sfx=[snd("pop_soft", 37)])
S("1000", 38, "camp", [KIT(-3.0, 0.4, 30, "neutralTalk", [(44, "worried")])],
  med(-0.3, 0.2, side=1.8, dist=12, ty=3.6), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2), THERMO(4.0, -0.4, 0.55, 0.7))], sfx=[snd("pop_b", 44)])
S("warm", 46, "camp", [], obj(1.2, 2.2, 0.2, dist=4.5, side=1.2, h=3.6, push=0.15),
  vfx=[FLAME(1.2, 0.8, 0.2, 1.6, 7), EMBERS([1.2, 4, 0.2], 90, (5, 6, 5), 0.1), STEAM([1.2, 2.4, 0.2], 6, 0.6, "#d8d0c8", 0.35, 0.4, 3), props(CAMPFIRE(1.2, 0.2, hot=True))], sfx=[snd("hiss", at=4, gain=-8)])
S("very_warm", 50, "camp", [KIT(-1.6, 0.6, 45, "worried", [(51, "nervous")], [("shrugOut", 51)])], close(-1.6, 0.6, side=2.4),
  vfx=[FLAME(1.2, 0.8, 0.2, 2.0), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2, hot=True))], sfx=[snd("pop_c", 51)])
S("still_sand", 52, "camp", [KIT(-1.6, 0.6, 15, "deadpan", [(53, "blank")])], close(-1.6, 0.6, side=0.8, dist=7.8),
  vfx=[FLAME(1.2, 0.8, 0.2, 1.8), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2, hot=True))], sfx=[snd("camera_shutter", 53)])
# ================================================================ SODA (54-72)
S("thing2", 54, "plaza", [KIT(-3.0, 0.8, 25, "smug", [(58, "bigHappy")], [("handUpQuick", 58)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS(1))], sfx=[snd("transition", at=0), snd("pop_soft_in", 58)])
S("soda", 61, "plaza", [], obj(0, 3.1, -5, dist=6, side=-1.2, h=3.6, whip=6, push=0.2), vfx=[props(PEDS(2))], sfx=[snd("bell_pop", 61), snd("whoosh_short", at=0)])
S("mix", 63, "lab", [KIT(-3.2, -2.8, 40, "neutralTalk", [(67, "bigHappy")], [("reachForward", 63)])],
  cam([-1.2, 3.6, -4.6], [8.0, 5.2, 3.2], push=0.2), vfx=[props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0), SAND(1.4, 2.95, -5.2, 0.45), SODA(-2.4, 2.95, -5.6, 0.45))],
  sfx=[snd("loading_soft", 64, gain=-4), snd("pop_soft", 68)])
# ================================================================ FURNACE (73-87)
S("furnace", 73, "labHot", [KIT(-1.0, -1.5, -70, "neutralTalk", [(75, "bigHappy")], look=[-0.04, 0.0])],
  cam([-6.0, 3.4, -6], [4.5, 5.2, 7.5], push=0.22, whip=7), vfx=[FLAME(-9.0, 2.2, -6.4, 1.2, 8), props(FURNACE(-9.0, -8.4), BENCH(-0.5, -5.2))],
  sfx=[snd("whoosh_air", at=0), snd("riser_burst", 77, lead=2.31)])
S("glowed", 77, "labHot", [], obj(-0.8, 3.6, -5.0, dist=6.2, side=1.4, h=6.0, push=0.12, shake=IMPACT(0)),
  vfx=[STEAM([-0.8, 4.2, -5.0], 8, 0.7, "#ffd8b0", 0.3, 0.5, 4), props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0, hot=1.0))], sfx=[snd("hiss", at=2, gain=-6)])
S("gooey", 79, "labHot", [KIT(-3.0, -2.6, 35, "bigHappy", [(80, "laugh")], [("castUpBoth", 79)])], close(-3.0, -2.6, side=1.6, ty=5.0, h=5.2),
  vfx=[props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0, hot=1.0))], sfx=[snd("pop_b", 79)])
S("honey", 80, "labHot", [], obj(-0.2, 3.9, -5.0, dist=7.0, side=1.0, h=4.8, push=0.15),
  vfx=[props(BENCH(-0.5, -5.2), HONEY(-1.2, 4.6, -5.0), CRUCIBLE(0.4, 2.95, -5.0, hot=1.0))], sfx=[snd("drip", 81, gain=-4)])
S("cool", 83, "labCool", [KIT(-2.6, -2.4, 30, "neutralTalk", [(86, "happyArcs")])],
  cam([-1.4, 3.8, -4.4], [5.5, 5.0, 6.5], push=0.2), vfx=[props(BENCH(-0.5, -5.2), PANE(-0.3, 4.0, -5.2, 2.4, 2.0, 0))], sfx=[snd("clock_tick", 84, gain=-6)])
S("glass", 87, "labCool", [KIT(-1.8, -2.4, 20, "bigHappy", [(87, "laugh")], [("cheerLoop", 87)])], med(-1.2, -3.2, side=2.0, dist=11.5, ty=4.2, push=0.1),
  vfx=[props(BENCH(-0.5, -5.6), PANE(-0.3, 4.0, -5.6, 2.4, 2.0, 0))], sfx=[snd("pop_c", 87), snd("camera_shutter", at=6)])
# ================================================================ RAIN (88-107)
S("rained", 88, "rain", [KIT(2.0, -6, 20, "happyArcs", [(90, "worried")], look=[0, -0.05])],
  wide(2.0, -6, side=-5, dist=24, h=8, ty=4, push=0.22), vfx=[RAIN([2, 10, -14], 700, (40, 26, 24)), props(PANE(4.0, 1.2, -6.5, 1.8, 1.6, -20))], crowds=TOWNFOLK(3, "worried"),
  sfx=[snd("transition", at=0), snd("thunder", 90, gain=-6)])
S("dissolve", 91, "rain", [], obj(4.0, 1.0, -6.5, dist=5.5, side=1.8, h=2.6, push=0.15),
  vfx=[RAIN([4, 6, -11], 350, (14, 12, 8)), STEAM([4.0, 1.0, -6.4], 10, 0.6, "#e8f0f4", 0.4, 0.8, 2), {"type": "water", "pos": [4.0, 0.04, -6.0], "size": [5, 4]},
       props(PANE(4.0, 0.7, -6.5, 1.8, 1.4, -20, tint="#a8d0d8", glow=0.15, broken=0.35))], sfx=[snd("drip", 93), snd("drip", 95), snd("hiss", 96, gain=-8)])
S("yep", 97, "rain", [KIT(2.0, -4, 10, "deadpan", [(97, "deadpan")])], close(2.0, -4, side=1.0),
  vfx=[RAIN([2, 9, -11], 450, (16, 14, 8))], sfx=[snd("pop_soft", 97)])
S("water_eats", 98, "rain", [KIT(-0.6, -5.2, 25, "neutralTalk", [(105, "disgust")])],
  med(1.2, -6.0, side=2.4, dist=12, ty=3.4), vfx=[RAIN([1, 10, -12], 600, (24, 20, 12)), {"type": "water", "pos": [3.2, 0.04, -6.0], "size": [6, 4]},
  props(SAND(2.2, 0, -6.8, 0.8), SODA(4.4, 0, -6.6, 0.8), PANE(3.4, 0.4, -5.4, 1.4, 0.8, 0, "#a8d0d8", 0.1, 0.4))], sfx=[snd("pop_c", 98), snd("pop_b", 100), snd("splash", 105, gain=-6)])
# ================================================================ LIME (108-127)
S("thing3", 108, "plaza", [KIT(-3.0, 0.8, 25, "smug", [(113, "bigHappy")], [("handUpQuick", 113)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2), vfx=[props(PEDS(2))], sfx=[snd("transition", at=0), snd("pop_soft_in", 113)])
S("lime", 114, "plaza", [], obj(3.2, 3.2, -4, dist=6, side=-1.5, h=3.6, whip=-6, push=0.2), vfx=[props(PEDS(3))], sfx=[snd("bell_pop", 114), snd("whoosh_short", at=0)])
S("crushed", 115, "plaza", [KIT(-2.2, -0.6, 35, "neutralTalk", [(116, "smug")], [("reachForward", 116)])],
  med(-0.4, -1.4, side=2.6, dist=11.5), vfx=[props(PEDS(3), LIME(0.6, 0, 0.6, 1.4))], sfx=[snd("pop_c", 116)])
S("locks", 117, "labCool", [KIT(-3.0, -2.6, 35, "neutralTalk", [(118, "smug")], [("presentPlate", 118)])],
  close(-2.4, -3.0, side=2.6, dist=8.6, ty=4.4), vfx=[props(BENCH(-0.5, -5.2), PANE(-0.8, 4.3, -3.6, 1.6, 1.8, 30, glow=0.35), LIME(1.6, 2.95, -5.2, 0.4))],
  sfx=[snd("click", 118), snd("pop_soft", 121)])
S("rain_shine", 122, "rain", [KIT(1.2, -4.4, 20, "smug", [(124, "happyArcs")], [("presentPlate", -10)])],
  med(1.8, -4.8, side=2.2, dist=11.5), vfx=[RAIN([1, 10, -13], 500, (24, 20, 10)), props(PANE(2.6, 4.0, -3.4, 1.4, 1.6, 20, glow=0.4))], sfx=[snd("pop_b", 124)])
S("trio", 125, "plaza", [], cam([0, 3.0, -4.6], [0.5, 5.2, 7.5], push=0.15), vfx=[props(PEDS(3))],
  sfx=[snd("pop_c", 125), snd("pop_b", 126), snd("bell_pop", 127)])
# ================================================================ EVERY WINDOW (128-134)
S("windows", 128, "town", [KIT(3.0, -6, -15, "neutralTalk", [(131, "bigHappy")], [("pointUp", 130)])],
  cam([0, 6, -20], [8, 4.6, 6], to=[12, 14, 20], fov=50), crowds=TOWNFOLK(5), sfx=[snd("whoosh_air", at=0), snd("money", 131, gain=-4)])
# ================================================================ THE WEIRD PART (135-157)
S("weird", 135, "storm", [KIT(0, 0, 0, "smug", [(138, "smug")])], close(0, 0, side=1.4),
  vfx=[SEA_N(), CLOUD([-10, 28, -60], 18, 0.9, 0.5)], sfx=[snd("transition", at=0), snd("riser_fear", 146, lead=4.0, gain=-3)])
S("nature", 140, "storm", [KIT(0.8, 2.5, 165, "worried", [(143, "nervous")], look=[0, -0.05])],
  cam([-6, 9, -40], [3.5, 3.4, 16], push=0.15, fov=50), vfx=[SEA_N(), CLOUD([-6, 26, -42], 18, 0.95, 1.0), RAIN([0, 10, -14], 450, (36, 22, 16))],
  sfx=[snd("thunder", 142, gain=-10)])
S("strike", 146, "flash", [KIT(7.5, 4, 220, "hollowShock", [(148, "scream")])],
  cam([-2, 11, -24], [9, 3.4, 16], push=0.1, fov=52, shake=IMPACT(lf(147)) + RUMBLE(lf(148), 30)),
  vfx=[SEA_N(), CLOUD([-3, 32, -26], 20, 0.95, 0.8), props(BOLT(-3, -24, 32)), EMBERS([-3, 1.5, -24], 200, (6, 3, 6), 0.2), RAIN([0, 10, -14], 450, (36, 22, 16))],
  sfx=[snd("thunder", 147, gain=4)], sound="hit", motionBlur="off")
S("tubes", 151, "storm", [], obj(0, 0.8, -2, dist=4.6, side=1.6, h=2.8, push=0.15),
  vfx=[STEAM([0, 0.8, -2], 12, 0.8, "#c8ccd8", 0.4, 1.2, 4), props(TUBES(0, -2, 1.2, True), [P("cyl", [0, 0.03, -2], [3.2, 0.06], "#d8c08a")])],
  sfx=[snd("hiss", at=0, gain=-4), snd("pop_soft_in", 156)])
# ================================================================ CODA (158-172)
S("beach", 158, "beach", [KIT(0, 0, 10, "neutralTalk", [(165, "blank")], look=[0, 0.05])],
  med(0, 0, side=2.5, dist=12, ty=3.8), vfx=[SEA(), props(TUBES(1.6, 1.6, 0.5, False))], sfx=[snd("transition", at=0), snd("pop_soft", 165)])
S("billion", 167, "beach", [KIT(0, 0, 10, "bigHappy", [(171, "smug")])],
  cam([0, 3.5, 0], [3, 5, 9], to=[10, 26, 32], fov=50),
  vfx=[SEA(), EMBERS([0, 0.3, -2], 380, (40, 0.4, 30), 0.12), props(TUBES(1.6, 1.6, 0.5, False))],
  sfx=[snd("whoosh_air", at=0), snd("bell_pop", 171), snd("camera_shutter", 172)])

story = {"audio": "audio/glass.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
