"""Shared story helpers (looks, scenes, props, cameras, S()). new_episode.sh copies this to projects/candycane/_head.py;
make_story.py = _head.py + _shots.py. usage: .venv/bin/python projects/candycane/make_story.py"""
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

# ---------------------------------------------------------------- props (assets) v2: more detail, animated
def P(shape, pos, size, color, **kw): return dict(shape=shape, pos=list(pos), size=list(size), color=color, **kw)
def props(*groups):
    items = []
    for g in groups: items += g
    return {"type": "props", "items": items}
def popped(items, f):
    """every item springs in at local frame f (None = already there)"""
    if f is None: return items
    return [dict(i, pop=f) for i in items]
def at(cue): CUE[0] = cue; return cue

def PEDESTAL(x, z):
    return [P("cyl", [x, 0.12, z], [1.3, 0.24], "#c8c4bc"), P("cyl", [x, 1.15, z], [0.9, 1.9, 1.0], "#eceae4", segments=12, flat=True),
            P("cyl", [x, 2.16, z], [1.12, 0.14], "#d8d4cc"), P("cyl", [x, 2.29, z], [1.18, 0.12], "#1f9e9a"),
            P("box", [x, 1.25, z + 0.98], [0.9, 0.45, 0.06], "#f8f6f0"), P("box", [x, 1.25, z + 1.0], [0.6, 0.08, 0.04], "#1f9e9a")]
def SAND(x, y, z, s=1.0, pop=None):
    it = [P("cyl", [x, y + 0.18 * s, z], [1.2 * s, 0.36 * s, 1.45 * s], "#e0c088", segments=14, flat=True),
          P("cyl", [x + 0.05 * s, y + 0.58 * s, z], [0.75 * s, 0.46 * s, 1.15 * s], "#e6c890", segments=12, flat=True),
          P("cyl", [x + 0.1 * s, y + 1.0 * s, z - 0.05 * s], [0.05 * s, 0.42 * s, 0.75 * s], "#ecd29c", segments=10, flat=True)]
    for k in range(9):
        a = k * 2.4; r = (1.45 + 0.25 * (k % 3)) * s
        it.append(P("box", [x + math.cos(a) * r, y + 0.04 * s, z + math.sin(a) * r], [0.12 * s, 0.08 * s, 0.12 * s], ("#d0ae76", "#f0d8a8", "#c8a06a")[k % 3], rotY=k * 37))
    return popped(it, pop)
def SODA(x, y, z, s=1.0, pop=None):
    it = [P("cyl", [x + 0.4 * s, y + 0.35 * s, z + 0.2 * s], [0.25 * s, 0.7 * s, 1.0 * s], "#f8f8f4", segments=12, flat=True),
          P("box", [x - 0.6 * s, y + 1.0 * s, z - 0.5 * s], [1.2 * s, 2.0 * s, 0.75 * s], "#dccca4", rotY=-12),
          P("box", [x - 0.6 * s, y + 2.1 * s, z - 0.5 * s], [1.2 * s, 0.3 * s, 0.4 * s], "#cdbd96", rotY=-12, rotX=-15),
          P("box", [x - 0.62 * s, y + 1.25 * s, z - 0.11 * s], [1.0 * s, 0.45 * s, 0.03 * s], "#2f6fc0", rotY=-12),
          P("box", [x - 0.62 * s, y + 0.75 * s, z - 0.11 * s], [0.6 * s, 0.12 * s, 0.03 * s], "#ffffff", rotY=-12),
          P("cyl", [x + 1.1 * s, y + 0.12 * s, z + 0.6 * s], [0.25 * s, 0.24 * s, 0.2 * s], "#b8bcc4", rough=0.4, metal=0.5)]
    return popped(it, pop)
def LIME(x, y, z, s=1.0, pop=None):
    rocks = [(0, 0.45, 0, 0.95, 25, 10, "#bdb8aa"), (0.8, 0.35, 0.35, 0.72, 50, -15, "#aca796"), (-0.75, 0.32, 0.3, 0.66, 10, 20, "#c8c4b6"),
             (0.15, 1.05, 0.1, 0.55, 70, 30, "#c0bcae"), (-0.3, 0.2, 0.9, 0.4, 15, 40, "#b0ac9c")]
    it = [P("cyl", [x + dx * s, y + dy * s, z + dz * s], [r * 0.55 * s, r * s, r * 0.7 * s], c, segments=5, flat=True, rotY=ry, rotZ=rz) for dx, dy, dz, r, ry, rz, c in rocks]
    it += [P("cyl", [x + 1.35 * s, y + 0.18 * s, z + 0.9 * s], [0.12 * s, 0.36 * s, 0.6 * s], "#eeece6", segments=10, flat=True)]
    it += [P("box", [x + (1.0 + 0.3 * k) * s, y + 0.05 * s, z + (1.4 - 0.2 * k) * s], [0.1 * s, 0.08 * s, 0.1 * s], "#e8e6e0", rotY=k * 30) for k in range(4)]
    return popped(it, pop)
def PANE(x, y, z, w=2.2, h=2.8, yaw=0, tint="#bfe6ee", glow=0.3, frame=True, dissolve=None):
    """a glass pane: tinted, see-through, a highlight streak and a thin edge; dissolve = (f0, f1) shrinks and sinks it"""
    it = [P("box", [x, y, z], [w, h, 0.1], tint, rotY=yaw, glow=glow, opacity=0.8, rough=0.08, metal=0.2, noShadow=True),
          P("box", [x - w * 0.18, y + h * 0.18, z + 0.06], [w * 0.5, 0.07, 0.02], "#ffffff", rotY=yaw, glow=1.0, rotZ=-28),
          P("box", [x + w * 0.1, y + h * 0.05, z + 0.06], [w * 0.28, 0.05, 0.02], "#ffffff", rotY=yaw, glow=0.8, rotZ=-28)]
    if frame: it += [P("box", [x, y - h / 2, z], [w + 0.04, 0.06, 0.14], "#9fd0d8", rotY=yaw, glow=0.2)]
    if dissolve:
        f0, f1 = dissolve
        it = [dict(i, anim={"f0": f0, "f1": f1, "from": {"scale": [1, 1, 1]}, "to": {"scale": [0.75, 0.25, 1], "pos": [0, -h * 0.38, 0]}, "ease": "linear"}) for i in it]
    return it
def THERMO(x, z, level, s=1.0, rise=None, level0=0.05):
    """glass thermometer; with rise=(f0, f1) the red column climbs from level0 to level"""
    h = 8 * s; base = 0.9 * s
    fill = P("cyl", [x, base, z + 0.05], [0.2 * s, h * level], "#e02a2a", glow=0.9, anchor="bottom")
    if rise: fill["anim"] = {"f0": rise[0], "f1": rise[1], "from": {"scale": [1, level0 / level, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}
    it = [P("box", [x, base + h / 2, z - 0.5 * s], [1.8 * s, h + 1.4 * s, 0.2 * s], "#f4f2ec"), P("box", [x, base + h / 2, z - 0.42 * s], [1.6 * s, h + 1.2 * s, 0.05 * s], "#1f9e9a"),
          P("cyl", [x, base + h / 2, z], [0.38 * s, h], "#e8f4f8", opacity=0.5, rough=0.1, noShadow=True),
          P("cyl", [x, base - 0.1 * s, z], [0.75 * s, 0.95 * s], "#e02a2a", glow=0.8, segments=24), fill,
          P("cyl", [x, base + h + 0.1, z], [0.38 * s, 0.2 * s], "#c8c8c8", metal=0.6, rough=0.3)]
    it += [P("box", [x + 0.48 * s, base + h * f, z], [(0.5 if k % 2 == 0 else 0.3) * s, 0.07 * s, 0.06], "#2a2a2a") for k, f in enumerate((0.1, 0.25, 0.4, 0.55, 0.7, 0.85, 0.98))]
    return it
def CRYSTALS(x, z, s=1.0, pop=None):
    """quartz: six-sided prisms with six-sided pointed tips, slightly see-through, on a bed of sand"""
    spec = [(0, 0, 2.8, 0, 0, "#f6f0f8"), (1.15, 0.4, 1.9, 22, -16, "#f6dcea"), (-1.05, 0.3, 2.1, -16, 20, "#eef2fa"), (0.45, -0.9, 1.5, 34, 10, "#ece2f2"),
            (-0.55, 1.0, 1.2, 12, -28, "#fae8f2"), (0.9, 1.0, 0.9, -30, -20, "#f2eef8")]
    it = []
    for k, (dx, dz, h, rz, rx, c) in enumerate(spec):
        r = 0.32 * s * (0.8 + h / 6); hh = h * s; tip = r * 1.6
        sx, sy = math.sin(math.radians(rz)), math.cos(math.radians(rz))
        cx, cy = x + dx * s - sx * hh / 2, hh / 2 * sy
        tx, ty = x + dx * s - sx * (hh + tip / 2), (hh + tip / 2) * sy
        kw = dict(segments=6, flat=True, rough=0.2, metal=0.15, opacity=0.9, glow=0.14, rotZ=rz, rotX=rx)
        grp = [P("cyl", [cx, cy, z + dz * s], [r, hh, r], c, **kw), P("cyl", [tx, ty, z + dz * s], [0.0, tip, r], c, **kw)]
        it += popped(grp, None if pop is None else pop + k * 2)
    it += [P("cyl", [x, 0.1, z], [2.0 * s, 0.2, 2.5 * s], "#e3c48c", segments=14, flat=True)]
    it += [P("box", [x + math.cos(k * 1.9) * 2.6 * s, 0.05, z + math.sin(k * 1.9) * 2.6 * s], [0.14, 0.1, 0.14], "#f0eaf4", rotY=k * 40, glow=0.1) for k in range(7)]
    return it
def CAMPFIRE(x, z, pot=True, heat=None):
    """stone ring, crossed logs, glowing coals, a tripod with a pot of sand; heat=(f0, f1) warms the sand to a dull glow"""
    it = [P("cyl", [x + math.cos(a) * 1.55, 0.25, z + math.sin(a) * 1.55], [0.32, 0.5, 0.42], ("#6a6a70", "#7a7a80", "#5a5a62")[k % 3], segments=6, flat=True, rotY=k * 23)
          for k, a in enumerate([k * math.pi / 5 for k in range(10)])]
    it += [P("cyl", [x - 0.35, 0.3, z + 0.15], [0.17, 2.0], "#5a3a22", rotZ=90, rotY=35), P("cyl", [x + 0.35, 0.3, z + 0.15], [0.17, 2.0], "#4e3220", rotZ=90, rotY=-35),
           P("cyl", [x, 0.45, z - 0.35], [0.16, 1.8], "#6a4428", rotZ=90, rotY=90), P("cyl", [x, 0.08, z], [1.05, 0.12], "#3a2a22"),
           P("box", [x - 0.3, 0.16, z + 0.3], [0.3, 0.15, 0.3], "#ff6a1a", glow=1.2, flicker=0.4, rotY=20), P("box", [x + 0.4, 0.16, z - 0.1], [0.28, 0.14, 0.28], "#ff8a2a", glow=1.1, flicker=0.5, rotY=50),
           P("box", [x + 0.05, 0.16, z + 0.55], [0.22, 0.12, 0.22], "#ff5a10", glow=1.0, flicker=0.6)]
    if pot:
        sand = P("cyl", [x, 2.2, z], [0.68, 0.06], "#e3c48c")
        if heat: sand.update(glow=0.0, color="#e8a868", anim={"f0": heat[0], "f1": heat[1], "from": {"glow": 0.0}, "to": {"glow": 0.35}})
        it += [P("cyl", [x - 1.1, 1.35, z + 0.3], [0.06, 2.8], "#2a2a2a", rotZ=-8), P("cyl", [x + 1.1, 1.35, z + 0.3], [0.06, 2.8], "#2a2a2a", rotZ=8),
               P("cyl", [x, 1.35, z - 0.9], [0.06, 2.8], "#2a2a2a", rotX=-10), P("cyl", [x, 2.62, z], [0.03, 0.6], "#3a3a3a"),
               P("cyl", [x, 1.75, z], [0.75, 0.9, 0.55], "#34343a", segments=16, metal=0.4, rough=0.5), P("cyl", [x, 2.2, z], [0.8, 0.08], "#4a4a52", metal=0.4), sand]
    return it
def FURNACE(x, z, hot=True):
    it = [P("box", [x, 2.6, z], [4.6, 5.2, 3.6], "#8a3e2c"), P("box", [x, 5.4, z], [5.0, 0.5, 4.0], "#5a2a1e"), P("box", [x, 0.2, z], [5.0, 0.4, 4.0], "#4a2418"),
          P("cyl", [x + 1.2, 8.6, z - 0.5], [0.6, 6, 0.7], "#4a4440", metal=0.3), P("cyl", [x + 1.2, 11.7, z - 0.5], [0.75, 0.3], "#3a3430"),
          P("box", [x, 2.3, z + 1.82], [2.4, 1.9, 0.1], "#ff7a1a" if hot else "#3a2a22", glow=1.4 if hot else 0, flicker=0.25 if hot else 0),
          P("cyl", [x, 3.25, z + 1.82], [1.2, 0.1], "#ff9a3a" if hot else "#3a2a22", rotX=90, glow=1.2 if hot else 0, flicker=0.25 if hot else 0),
          P("box", [x, 3.95, z + 1.86], [3.0, 0.25, 0.12], "#3a3a3a", metal=0.6), P("box", [x, 1.15, z + 1.86], [3.0, 0.25, 0.12], "#3a3a3a", metal=0.6)]
    it += [P("box", [x + dx, 0.6 + dy, z + 1.81], [1.0, 0.05, 0.02], "#5a2a1e") for dx in (-1.75, 1.75) for dy in (0.9, 1.8, 2.7, 3.6, 4.4)]
    it += [P("box", [x + dx, 1.05 + dy, z + 1.81], [0.04, 0.85, 0.02], "#5a2a1e") for dx in (-1.75, 1.75) for dy in (0, 1.8, 3.4)]
    it += [P("cyl", [x + 3.0, 0.35, z + 1.2], [0.5, 0.7, 0.9], "#1e1a18", segments=7, flat=True), P("box", [x + 2.8, 2.0, z + 2.0], [0.12, 4.0, 0.12], "#5a5a62", rotZ=-12, metal=0.6),
           P("box", [x + 3.1, 2.0, z + 2.0], [0.12, 4.0, 0.12], "#5a5a62", rotZ=-8, metal=0.6)]
    return it
def BENCH(x, z):
    return [P("box", [x, 2.75, z], [6, 0.3, 2.6], "#8a6a48"), P("box", [x, 2.92, z], [5.6, 0.05, 2.2], "#4a4a52", metal=0.5, rough=0.4)] + \
           [P("box", [x + sx, 1.3, z + sz], [0.3, 2.6, 0.3], "#5a4030") for sx in (-2.7, 2.7) for sz in (-1.1, 1.1)] + \
           [P("box", [x, 0.8, z], [5.4, 0.2, 2.0], "#6a5038"), P("box", [x + 2.1, 3.0, z + 0.7], [0.9, 0.12, 0.5], "#2a2a2a"), P("box", [x + 2.1, 3.12, z + 0.7], [0.7, 0.12, 0.35], "#1f9e9a"),
            P("cyl", [x - 2.3, 3.3, z + 0.6], [0.22, 0.6, 0.28], "#e8f0f4", opacity=0.6, rough=0.1), P("cyl", [x - 2.3, 3.15, z + 0.6], [0.24, 0.25], "#7ac8e0", opacity=0.8)]
def CRUCIBLE(x, y, z, hot=0.0, ramp=None):
    c = "#ff8a20" if hot or ramp else "#e3c48c"
    melt = P("cyl", [x, y + 0.92, z], [0.64, 0.08], c, glow=1.1 * hot)
    if ramp: melt["anim"] = {"f0": ramp[0], "f1": ramp[1], "from": {"glow": 0.0}, "to": {"glow": 1.1}, "ease": "in"}
    return [P("cyl", [x, y + 0.45, z], [0.7, 0.9, 0.5], "#4a4a52", segments=16, metal=0.3, rough=0.5), melt,
            P("box", [x + 0.95, y + 0.75, z], [0.5, 0.08, 0.12], "#5a5a62", metal=0.5)]
def HONEY(x, y, z, drip=None):
    it = [P("cyl", [x, y, z], [0.1, 4.5], "#8a8a92", rotZ=80, metal=0.6, rough=0.3), P("cyl", [x - 2.3, y + 0.4, z], [0.18, 0.8], "#3a2a22", rotZ=80),
          P("cyl", [x + 1.6, y - 0.1, z], [0.55, 0.8, 0.45], "#ff9a2a", glow=1.0, segments=16), P("cyl", [x + 1.6, y + 0.3, z], [0.4, 0.2, 0.55], "#ffa83a", glow=1.0, segments=16)]
    d1 = P("cyl", [x + 1.6, y - 0.8, z], [0.18, 0.9, 0.08], "#ffb04a", glow=1.1)
    d2 = P("cyl", [x + 1.6, y - 1.45, z], [0.14, 0.28, 0.14], "#ffc060", glow=1.2)
    if drip:
        d1["anim"] = {"f0": drip[0], "f1": drip[1], "from": {"scale": [1, 0.4, 1], "pos": [0, 0.3, 0]}, "to": {"scale": [1, 1.6, 1], "pos": [0, -0.25, 0]}}
        d2["anim"] = {"f0": drip[0], "f1": drip[1], "from": {"pos": [0, 0.6, 0]}, "to": {"pos": [0, -1.1, 0]}, "ease": "in"}
    return it + [d1, d2]
def BOLT(x, z, top=30, ground=0.0, show=None):
    pts = [(x, top), (x + 2.2, top * 0.72), (x - 0.8, top * 0.5), (x + 1.6, top * 0.28), (x + 0.2, ground)]
    branch = [(x - 0.8, top * 0.5), (x - 3.4, top * 0.36), (x - 4.2, top * 0.22)]
    it = []
    for seq, w in ((pts, 1.0), (branch, 0.55)):
        for (x0, y0), (x1, y1) in zip(seq, seq[1:]):
            L = math.hypot(x1 - x0, y1 - y0); ang = math.degrees(math.atan2(x1 - x0, y1 - y0))
            it += [P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z], [0.5 * w, L + 0.4, 0.5 * w], "#f2f6ff", rotZ=-ang, glow=3, noShadow=True),
                   P("box", [(x0 + x1) / 2, (y0 + y1) / 2, z - 0.3], [1.4 * w, L, 0.2], "#8ab0ff", rotZ=-ang, glow=1.2, noShadow=True)]
    if show:
        it = [dict(i, show=list(show)) for i in it] + [dict(i, show=[show[1] + 3, show[1] + 7]) for i in it]   # strike, then a second flicker
    return it
def TUBES(x, z, s=1.0, cool=None, hot=True):
    """fulgurites: branching glassy tubes half buried in a scorched patch; cool=(f0, f1) fades the glow"""
    c, g = ("#ffd890", 1.0) if hot else ("#d8d0b8", 0.12)
    spec = [(0, 0, 1.6, 10, 0), (0.5, 0.3, 1.0, -35, 20), (-0.4, 0.2, 1.1, 30, -10), (0.2, -0.4, 0.8, 60, 30), (-0.7, -0.2, 0.7, -60, 0), (0.8, -0.5, 0.6, -70, -20)]
    it = []
    for dx, dz, h, rz, rx in spec:
        t = P("cyl", [x + dx * s, 0.25 + h * s * 0.3, z + dz * s], [0.13 * s, h * s, 0.1 * s], c, rotZ=rz, rotX=rx, glow=g, segments=7, flat=True, rough=0.3)
        if cool: t["anim"] = {"f0": cool[0], "f1": cool[1], "from": {"glow": 1.0}, "to": {"glow": 0.25}}
        it += [t, P("cyl", [x + dx * s - math.sin(math.radians(rz)) * h * s * 0.5, 0.25 + h * s * 0.3 + math.cos(math.radians(rz)) * h * s * 0.5, z + dz * s],
                    [0.06 * s, 0.05, 0.06 * s], "#3a2a1a", rotZ=rz, rotX=rx)]
    return it + [P("cyl", [x, 0.05, z], [1.6 * s, 0.1, 1.9 * s], "#4a3a2a", segments=12, flat=True), P("cyl", [x, 0.06, z], [1.0 * s, 0.1, 1.2 * s], "#2a2018", segments=9, flat=True)]
def GLINTS(cx, cz, n=40, spread=(24, 18), f0=0):
    """sand grains catching the sun: tiny white sparks that twinkle in turn"""
    it = []
    for k in range(n):
        x = cx + ((k * 7.31) % spread[0]) - spread[0] / 2; z = cz + ((k * 4.17) % spread[1]) - spread[1] / 2
        it.append(P("box", [x, 0.06, z], [0.15, 0.04, 0.15], "#ffffff", glow=2.6, flicker=0.9, rotY=k * 31, pop=f0 + (k % 12) * 2, noShadow=True))
    return it
SEA = lambda z=-24: {"type": "water", "pos": [0, 0.06, z - 150], "size": [500, 300]}
SEA_N = lambda z=-24: {"type": "water", "pos": [0, 0.06, z - 150], "size": [500, 300], "deep": "#0f2a4a", "light": "#2a4a7a", "line": "#8ab0e0", "lineAmount": 0.3}
FOAM = lambda z=-24: [P("box", [0, 0.09, z + 0.4], [500, 0.04, 0.8], "#f4f8fa", glow=0.3, noShadow=True), P("box", [0, 0.08, z + 1.6], [500, 0.03, 1.6], "#d8c49a", noShadow=True)]
def SHELLS():
    spec = [(-3, 4, "#f4e0d0"), (3.5, 2.5, "#f8ece0"), (-5.5, -1, "#e8c8b8"), (6, -4, "#f0d8c8"), (1.8, 6, "#fff4e8"), (-1.5, -6, "#e8d0c0")]
    return [P("cyl", [x, 0.1, z], [0.0, 0.18, 0.35], c, segments=5, flat=True, rotY=k * 41) for k, (x, z, c) in enumerate(spec)] + \
           [P("box", [x + 0.9, 0.05, z - 0.6], [0.5, 0.06, 0.12], "#e8885a", rotY=k * 72) for k, (x, z, c) in enumerate(spec[:2])]
def FOOTPRINTS(x0, z0, x1, z1, n=8):
    return [P("box", [x0 + (x1 - x0) * k / n + (0.35 if k % 2 else -0.35), 0.035, z0 + (z1 - z0) * k / n], [0.55, 0.02, 0.85], "#c8a872", noShadow=True) for k in range(n)]

# ---------------------------------------------------------------- actors, cameras, effects
def KIT(x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": "kit", "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "talk": True, "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in clips]
    a.update(kw)
    if a.get("talk") is None: del a["talk"]
    return a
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
def track(target, frm, delta, fov=47):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] for i in range(3)]
    return {"fov": fov, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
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
SMOKE = lambda pos: STEAM(pos, 8, 2.2, "#3a3230", 0.35, 1.5, 10)
CLOUD = lambda pos, size=15, dark=0.9, rain=1.0, glow=0.22: {"type": "cloud", "pos": list(pos), "size": size, "dark": dark, "rain": rain, "glow": glow}
def crowd(area, n, pal="water", facing=0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": 0, "seed": seed, **kw}
TOWNFOLK = lambda seed=1, mood="calm": [crowd([-6, -70, 12, -16], 30, "water", 0, seed, mood=mood, walk=0.5, walkDir=0, bothWays=True),
                                       crowd([-6, -70, 12, -16], 22, "fire", 0, seed + 5, mood=mood, walk=0.5, walkDir=0, bothWays=True)]
PLAZA_DRESS = [P("box", [-12, 0.8, -14], [1.6, 1.6, 1.6], "#8a6a48", rotY=25), P("box", [-11.8, 2.2, -14.2], [1.1, 1.1, 1.1], "#9a7a54"),
               P("cyl", [12, 0.9, -16], [0.75, 1.8, 0.65], "#6a4a30"), P("cyl", [13.4, 0.9, -15.4], [0.75, 1.8, 0.65], "#6a4a30"),
               P("cyl", [-14, 5, -22], [0.14, 10], "#4a3a30"), P("box", [-13.1, 8.2, -22], [1.7, 3.2, 0.08], "#1f9e9a"),
               P("cyl", [14, 5, -22], [0.14, 10], "#4a3a30"), P("box", [14.9, 8.2, -22], [1.7, 3.2, 0.08], "#e8b83a"),
               P("box", [-7, 0.04, 3], [14, 0.04, 0.3], "#c8c4bc"), P("box", [7, 0.04, 3], [14, 0.04, 0.3], "#c8c4bc"),
               P("box", [-9, 2.2, -10], [3.2, 4.4, 0.15], "#f4f2ec"), P("box", [-9, 3.4, -9.9], [2.4, 0.3, 0.05], "#1f9e9a"), P("box", [-9, 2.6, -9.9], [2.6, 0.12, 0.05], "#2a2a2a"),
               P("box", [-9, 2.1, -9.9], [2.0, 0.12, 0.05], "#2a2a2a"), P("cyl", [-10.4, 0.0, -10], [0.08, 0.1], "#4a3a30")]
LAB_DRESS = [P("box", [-10.5, 3.2, -10], [5, 6.4, 1.4], "#8a5a3a"), P("box", [-10.5, 4.3, -9.25], [4.6, 0.15, 0.2], "#5a3a26"), P("box", [-10.5, 2.1, -9.25], [4.6, 0.15, 0.2], "#5a3a26"),
             P("cyl", [-11.6, 4.75, -9.6], [0.3, 0.8], "#4a7a9a", opacity=0.8), P("cyl", [-10.6, 4.7, -9.6], [0.35, 0.7], "#e8e8e0"), P("cyl", [-9.5, 4.8, -9.6], [0.25, 0.9], "#5a8a4a", opacity=0.8),
             P("cyl", [-11.2, 2.6, -9.6], [0.4, 0.8], "#c8502a"), P("box", [-9.8, 2.5, -9.6], [1.2, 0.6, 0.6], "#d8c8a0"),
             P("box", [3, 7.2, -10.8], [3.4, 2.4, 0.15], "#f4f0e6"), P("box", [2.2, 7.6, -10.7], [1.2, 0.12, 0.05], "#1f9e9a"), P("box", [3.6, 6.8, -10.7], [1.6, 0.12, 0.05], "#e02a2a"),
             P("box", [3.0, 7.2, -10.7], [0.12, 1.6, 0.05], "#2a2a2a"),
             P("box", [8.5, 4.6, -10.6], [4.2, 0.2, 0.9], "#6a4a30"), P("cyl", [7.4, 5.1, -10.6], [0.4, 0.8], "#4a7a9a", opacity=0.8), P("cyl", [9.7, 5.15, -10.6], [0.3, 0.9], "#5a8a4a", opacity=0.8),
             P("box", [-2, 0.03, -4], [11, 0.06, 7], "#3a5a6a"), P("box", [-2, 0.045, -4], [9.6, 0.06, 5.6], "#5a7a8a"),
             P("box", [6, 2.0, -9.6], [2.4, 4.0, 1.6], "#c8ccd2", metal=0.3), P("box", [6, 3.4, -8.78], [0.12, 0.8, 0.05], "#2a2a2a")]
BEACH_DRESS = [P("cyl", [9, 2.5, -10], [0.18, 5], "#8a6a48"), P("cyl", [9, 5.0, -10], [0.0, 0.9, 3.2], "#e84a3a", segments=8),
               P("cyl", [-8, 0.4, -6], [0.5, 0.8, 0.7], "#6a6a70", segments=6, flat=True, rotY=30), P("cyl", [-9.2, 0.3, -5.2], [0.35, 0.6, 0.5], "#7a7a80", segments=5, flat=True),
               P("box", [5, 0.08, -3], [1.6, 0.12, 3.4], "#2f8fd8", rotY=-20), P("box", [5.1, 0.15, -3], [1.4, 0.04, 0.4], "#ffffff", rotY=-20),
               P("cyl", [-4, 0.25, -12], [0.45, 0.5], "#e8c83a"), P("box", [-4, 0.55, -12], [0.12, 0.25, 0.9], "#e8c83a", rotX=0)] + SHELLS()
DRESS = {"plaza": PLAZA_DRESS, "lab": LAB_DRESS, "labHot": LAB_DRESS, "labCool": LAB_DRESS, "beach": BEACH_DRESS, "storm": BEACH_DRESS[:4], "flash": BEACH_DRESS[:4]}
LAYER = {"camp": ("fire", -3), "rain": ("rain_heavy", -2), "storm": ("rain_light", -4), "flash": ("rain_light", -4), "labHot": ("fire", -10)}

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), sound=None, dress=True, **over):
    CUE[0] = cue
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    v = list(vfx)
    if dress and scene in DRESS: v.append(props(DRESS[scene]))
    if scene == "beach": v += [props(FOAM())]
    if scene in ("storm", "flash"): v += [props(FOAM())]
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
def snd(t, w=None, at=None, gain=None, lead=None):
    d = {"type": t}
    if w is not None: d["word"] = w
    if at is not None: d["at"] = at
    if gain is not None: d["gain"] = gain
    if lead is not None: d["lead"] = lead
    return d
def nxt(w): return lf(w)                     # alias: local frame of word w in the shot being written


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
