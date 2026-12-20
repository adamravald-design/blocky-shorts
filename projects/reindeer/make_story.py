"""Shared story helpers (looks, scenes, props, cameras, S()). new_episode.sh copies this to projects/reindeer/_head.py;
make_story.py = _head.py + _shots.py. usage: .venv/bin/python projects/reindeer/make_story.py"""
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


# ---------------------------------------------------------------- STYLE KIT (see STYLE.md): reference-short look
# golden-hour light: low warm sun, long shadows, warm haze, bloom on highlights, saturated grade
GOLDEN_SKY = {"top": "#5b86c9", "horizon": "#ffc38a", "gradientHeight": 0.42, "haze": "#ffd6a8", "hazeHeight": 0.09, "cloudLight": "#fff0dc",
              "cloudDark": "#e0a088", "cloudCover": 0.3, "cloudScale": 1.4, "cloudSeed": 4}
GOLDEN = {"sky": GOLDEN_SKY, "fog": {"color": "#f2c9a0", "density": 0.006},
          "lights": {"hemi": {"sky": "#ffe2c0", "ground": "#8a6a50", "intensity": 1.1},
                     "key": {"color": "#ffc68a", "intensity": 3.6, "from": [-0.75, 0.32, -0.55], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.45, "radius": 0.85, "threshold": 0.85}, "ao": {"radius": 1.5, "intensity": 1},
                   "grade": {"saturation": 1.18, "contrast": 1.06, "lift": [0, 0, 0], "gain": [1.08, 1.0, 0.9], "gamma": 1, "vignette": 0.15}}}
NOON = {"sky": BLUE_SKY, "fog": {"color": "#cfe0f2", "density": 0.003},
        "lights": {"hemi": {"sky": "#e6efff", "ground": "#a08c70", "intensity": 1.0}, "key": {"color": "#fff6e8", "intensity": 3.4, "from": [0.35, 0.85, 0.4], "shadow": True}},
        "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.95},
                 "grade": {"saturation": 1.15, "contrast": 1.08, "lift": [0, 0, 0], "gain": [1.02, 1.0, 0.97], "gamma": 1, "vignette": 0.1}}}
# floating dust / pollen motes in the light (use in most outdoor shots)
MOTES = lambda c, n=260, box=(30, 14, 30): {"type": "embers", "count": n, "box": list(box), "centre": list(c), "size": 0.07,
                                            "hot": "#fff6e2", "cool": "#ffdcae", "gain": 0.9, "rise": 0.25, "wind": [0.4, 0.1]}
WIDE, NORMAL, TELE = 62, 47, 24          # vertical fov: ~24 mm wide, ~35 mm, ~85-135 mm telephoto

def path(points, fov=WIDE, shake=None, ease="easeInOutQuad"):
    """camera through several (pos, target) points spread over the shot: cranes, dollies, reveals"""
    n = len(points) - 1
    keys = [{"u": round(i / n, 4), "pos": list(p), "target": list(t), **({} if i == 0 else {"ease": ease if n == 1 else "linear"})}
            for i, (p, t) in enumerate(points)]
    if n > 1: keys[1]["ease"] = "easeInCubic"; keys[-1]["ease"] = "easeOutCubic"
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def crane(target, start, end, fov=WIDE, **kw):
    """rise / sweep: start low and close, end high and further (or the reverse for a crane-down)"""
    return path([(start, target), (end, target)], fov, **kw)
def orbit(target, radius, h, a0, a1, fov=NORMAL, steps=4, **kw):
    """circle round a hero subject from angle a0 to a1 (degrees, 0 = camera at +Z), constant radius and height"""
    pts = [((target[0] + radius * math.sin(math.radians(a0 + (a1 - a0) * i / steps)), h,
             target[2] + radius * math.cos(math.radians(a0 + (a1 - a0) * i / steps))), target) for i in range(steps + 1)]
    return path(pts, fov, ease="linear", **kw)
def dolly(start, end, look_ahead=12, fov=WIDE, **kw):
    """low tracking move along a line, looking ahead where it travels (parallax past foreground objects)"""
    dx, dz = end[0] - start[0], end[2] - start[2]; L = math.hypot(dx, dz) or 1
    ahead = lambda p: (p[0] + dx / L * look_ahead, p[1] - 0.4, p[2] + dz / L * look_ahead)
    return path([(start, ahead(start)), (end, ahead(end))], fov, ease="linear", **kw)
def reveal(target, frm, to, **kw):
    """telephoto scale reveal: long lens, slow push toward something colossal (tiny characters in front)"""
    return path([(frm, target), (to, target)], TELE, ease="easeInOutSine", **kw)
# golden-hour versions of the common sets (reference look); NOON_* for crisp daytime contrast
SCENES.update({
    "gplaza": dict(set="tabletPlaza", setParams=PLAZA_P, look="DAY_SUN", lookOverrides=GOLDEN, shadow={"focus": [0, 0, -3], "extent": 40}),
    "gtown":  dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.3}}, look="DAY_SUN", lookOverrides=GOLDEN, shadow={"focus": [0, 0, -10], "extent": 55}),
    "gfield": dict(set="nightField", setParams={"ground": {"dark": "#5a6a2e", "light": "#9aa04a", "straw": "#c8b060", "strawCount": 900, "repeat": 40},
                                                "houses": {"lit": 0.0, "z": -110, "wall": "#e0c8a0", "roof": "#a04a2a"}},
                   look="DAY_SUN", lookOverrides=GOLDEN, shadow={"focus": [0, 0, -6], "extent": 60}),
    "nfield": dict(set="nightField", setParams={"ground": {"dark": "#4a6a2e", "light": "#7a9a4a", "straw": "#9ab060", "strawCount": 900, "repeat": 40},
                                                "houses": {"lit": 0.0, "z": -110, "wall": "#c8b8a0", "roof": "#8a3a2a"}},
                   look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -6], "extent": 60}),
})
DRESS["gplaza"] = PLAZA_DRESS
def TREE(x, z, s=1.0, c="#4f7a32"):
    return [P("cyl", [x, 1.4 * s, z], [0.28 * s, 2.8 * s], "#6a4a30"), P("box", [x, 3.6 * s, z], [2.6 * s, 2.2 * s, 2.6 * s], c),
            P("box", [x + 0.3 * s, 4.9 * s, z - 0.2 * s], [1.7 * s, 1.2 * s, 1.7 * s], c)]
def FENCE(x0, x1, z, step=1.6):
    n = int(abs(x1 - x0) / step); it = [P("box", [(x0 + x1) / 2, 0.9, z], [abs(x1 - x0), 0.14, 0.14], "#8a6a48")]
    return it + [P("box", [x0 + i * step * (1 if x1 > x0 else -1), 0.6, z], [0.2, 1.2, 0.2], "#7a5a3a") for i in range(n + 1)]
def ROCKS(cx, cz, n=12, spread=(20, 14), seed=1):
    import random; r = random.Random(seed)
    return [P("box", [cx + r.uniform(-spread[0], spread[0]) / 2, 0.25, cz + r.uniform(-spread[1], spread[1]) / 2],
              [r.uniform(0.5, 1.4), r.uniform(0.3, 0.8), r.uniform(0.5, 1.2)], r.choice(["#8a8478", "#9a9488", "#7a7468"]), rotY=r.uniform(0, 90)) for _ in range(n)]
# ---------------------------------------------------------------- DETAIL KIT (reference look, part 2): textures, clutter, close-ups, depth of field
# surface textures on any prop: P(..., tex="sand"|"strata"|"wood"|"stone"|"grit"|"bark"|"fabric") or tex={"kind": .., "tile": studs, "color2": "#..", "strength": ..}
def GROUND(kind="sand", color="#e2c89a", size=180, tile=6, color2=None, cx=0, cz=-30):
    """a textured ground slab over the set's own ground (sand ripples, grit soil, stone paving)"""
    return P("box", [cx, 0.01, cz], [size, 0.02, size], color, tex={"kind": kind, "tile": tile, **({"color2": color2} if color2 else {})}, noShadow=True)
def SCATTER(area, n=600, kinds=("pebble", "shell", "scallop"), size=(0.25, 0.7), seed=1, avoid=(), colors=None, y=0.0):
    """hundreds of small objects on the ground (one draw call per kind). avoid = [(x, z, r)] spots to keep clear"""
    d = {"type": "scatter", "area": list(area), "count": n, "kinds": list(kinds), "size": list(size), "seed": seed, "y": y, "avoid": [list(a) for a in avoid]}
    if colors: d["colors"] = colors
    return d
def DOF(camera, aperture=0.025, at=None, maxblur=0.03):
    """background blur on any camera dict; focus = the camera target (or `at`)"""
    camera["dof"] = {"aperture": aperture, "maxblur": maxblur, **({"at": list(at)} if at else {})}
    return camera
def closeup(x, z, yaw=0, side=1.6, dist=11.0, h=4.9, ty=4.2, push=0.12, aperture=0.03, fov=38):
    """chest-up shot of a character standing at (x, z) facing `yaw` (0 = +Z), background blurred"""
    r = math.radians(yaw); fx, fz = math.sin(r), math.cos(r); sx, sz = math.cos(r), -math.sin(r)
    pos = (x + fx * dist + sx * side, h, z + fz * dist + sz * side); tgt = (x, ty, z)
    end = (x + fx * dist * (1 - push) + sx * side, h, z + fz * dist * (1 - push) + sz * side)
    return DOF(path([(pos, tgt), (end, tgt)], fov, ease="easeOutSine"), aperture, maxblur=aperture)
def HELD(x, z, yaw, items, fwd=1.25, up=3.1):
    """move prop items (built around 0,0,0) into a character's hands at (x, z) facing yaw"""
    r = math.radians(yaw); ox, oz = x + math.sin(r) * fwd, z + math.cos(r) * fwd
    return [dict(i, pos=[i["pos"][0] + ox, i["pos"][1] + up, i["pos"][2] + oz]) for i in items]
SCENES.update({
    "nbeach": dict(set="nightField", setParams={"ground": {"dark": "#c8aa78", "light": "#ead6a6", "straw": "#c8aa78", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                   look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -6], "extent": 50}),
})

# ==== reindeer: why reindeer eyes turn gold -> blue in the Arctic winter (tapetum lucidum)
# ---------------------------------------------------------------- looks: polar-night twilight, summer golden hour, dark macro
ARC_SKY = {"top": "#0a1634", "horizon": "#b8708a", "gradientHeight": 0.5, "haze": "#7a6a9a", "hazeHeight": 0.07, "cloudLight": "#5a5a8a", "cloudDark": "#141c3a", "cloudCover": 0.25, "cloudScale": 1.3, "cloudSeed": 6}
ARC_L = {"sky": ARC_SKY, "fog": {"color": "#3a3e6a", "density": 0.005}, "post": {**NIGHT_POST, "bloom": {"strength": 0.5, "radius": 0.8, "threshold": 0.85}},
         "lights": {"hemi": {"sky": "#b0c0f0", "ground": "#5a5a78", "intensity": 1.9}, "key": {"color": "#ffc8d0", "intensity": 2.4, "from": [-0.7, 0.3, -0.6], "shadow": True}}}
SNOW_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"count": 0}}
MAC_SKY = {"top": "#070b18", "horizon": "#141c34", "gradientHeight": 0.55, "haze": "#1a2440", "hazeHeight": 0.05, "cloudLight": "#2a3458", "cloudDark": "#070b18", "cloudCover": 0.1, "cloudScale": 1.2, "cloudSeed": 4}
MAC_L = {"sky": MAC_SKY, "fog": {"color": "#0e1428", "density": 0.004}, "post": NIGHT_POST,
         "lights": {"hemi": {"sky": "#d8e0f8", "ground": "#3a3a4a", "intensity": 1.8}, "key": {"color": "#fff4e8", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
SCENES.update({
    "arctic": dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=ARC_L, shadow={"focus": [0, 0, -4], "extent": 50}),
    "macro":  dict(set="nightField", setParams={"houses": {"count": 0}}, look="NIGHT_EMBER", lookOverrides=MAC_L, shadow={"focus": [0, 0, -4], "extent": 40}),
})
GOLD = "#ffc23a"; BLUE = "#3aa8ff"; FUR = "#8e6a4a"; FUR_D = "#56402e"; CREAM = "#ece2d0"; ANTLER = "#d8c8a8"; RED = "#e02a2a"

def STICK(p0, p1, r, color, **kw):
    """a cylinder from p0 to p1 (any direction)"""
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]; L = math.sqrt(dx * dx + dy * dy + dz * dz)
    th = -math.degrees(math.asin(dx / L)); ph = math.degrees(math.atan2(dz, dy))
    return P("cyl", [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2], [r, L, r], color, rotZ=th, rotX=ph, segments=8, **kw)
def EYES(hx, hy, hz, s, eye, switch, glow):
    """eyeshine on both sides of the head: gold, blue, or gold switching to blue at local frame `switch`"""
    it = []
    for zz in (-0.33, 0.33):
        p = [hx, hy, hz + zz * s]; sz = [0.2 * s, 0.2 * s, 0.05 * s]
        if switch is None: it.append(P("box", p, sz, GOLD if eye == "gold" else BLUE, glow=glow, noShadow=True))
        else: it += [P("box", p, sz, GOLD, glow=glow, show=[0, switch], noShadow=True), P("box", p, sz, BLUE, glow=glow, show=[switch, 9999], noShadow=True)]
    return it
def REINDEER(x, z, s=1.0, face=1, eye="blue", switch=None, glow=1.4, nose="#2a1e18", snow=True, walk=None):
    """blocky reindeer, head toward +x (face=1) or -x; glowing eyeshine; antlers"""
    f = face
    X = lambda lx: x + lx * s * f
    it = [P("box", [X(0), 2.6 * s, z], [3.0 * s, 1.5 * s, 1.3 * s], FUR),
          P("box", [X(0.1), 2.0 * s, z], [2.4 * s, 0.35 * s, 1.1 * s], CREAM),
          P("box", [X(-1.45), 2.75 * s, z], [0.25 * s, 1.1 * s, 1.1 * s], "#f4ece0"),
          P("box", [X(-1.6), 3.15 * s, z], [0.25 * s, 0.3 * s, 0.3 * s], "#f4ece0"),
          P("box", [X(1.55), 3.75 * s, z], [0.7 * s, 1.5 * s, 0.7 * s], FUR, rotZ=-30 * f),
          P("box", [X(1.35), 3.2 * s, z], [0.75 * s, 0.8 * s, 0.8 * s], CREAM, rotZ=-30 * f),
          P("box", [X(2.05), 4.4 * s, z], [0.95 * s, 0.65 * s, 0.62 * s], FUR),
          P("box", [X(2.65), 4.2 * s, z], [0.6 * s, 0.45 * s, 0.5 * s], "#8a6a4e"),
          P("box", [X(2.97), 4.25 * s, z], [0.12 * s, 0.24 * s, 0.32 * s], nose, glow=1.5 if nose == RED else 0, noShadow=nose == RED)]
    for zz in (-0.36, 0.36): it.append(P("box", [X(1.7), 4.78 * s, z + zz * s], [0.32 * s, 0.14 * s, 0.14 * s], FUR_D, rotX=20 if zz > 0 else -20))
    for lx in (-1.15, -0.7, 0.75, 1.15):
        zz = -0.42 if lx in (-1.15, 0.75) else 0.42
        it += [P("box", [X(lx), 0.95 * s, z + zz * s], [0.28 * s, 1.9 * s, 0.28 * s], FUR_D), P("box", [X(lx), 0.1 * s, z + zz * s], [0.34 * s, 0.2 * s, 0.36 * s], "#1e1612")]
    hx, hy = 1.85, 4.75
    for side in (-1, 1):
        b0 = (X(hx - 0.1), hy * s, z + side * 0.2 * s); b1 = (X(hx - 0.65), 6.0 * s, z + side * 0.75 * s); b2 = (X(hx + 0.15), 6.95 * s, z + side * 0.95 * s)
        t0 = (X(hx - 0.45), 5.55 * s, z + side * 0.58 * s); t1 = (X(hx + 0.35), 6.1 * s, z + side * 0.65 * s)
        u0 = (X(hx - 0.25), 5.1 * s, z + side * 0.35 * s); u1 = (X(hx + 0.4), 5.25 * s, z + side * 0.35 * s)
        v0 = (X(hx - 0.6), 6.55 * s, z + side * 0.85 * s); v1 = (X(hx - 1.1), 7.2 * s, z + side * 0.95 * s)
        it += [STICK(b0, b1, 0.08 * s, ANTLER), STICK(b1, b2, 0.07 * s, ANTLER), STICK(t0, t1, 0.06 * s, ANTLER), STICK(u0, u1, 0.06 * s, ANTLER), STICK(v0, v1, 0.055 * s, ANTLER)]
    it += EYES(X(2.2), 4.55 * s, z, s, eye, switch, glow)
    if snow: it.append(P("box", [X(0), 3.37 * s, z], [2.6 * s, 0.06 * s, 1.1 * s], "#f4f8fc", noShadow=True))
    if walk: it = [dict(t, anim=dict(walk)) for t in it]
    return it
def PINE(x, z, s=1.0):
    it = [P("cyl", [x, 0.8 * s, z], [0.3 * s, 1.6 * s], "#5a3a22", tex="bark")]
    for k, (yy, rr, hh) in enumerate(((1.4, 2.2, 2.4), (2.8, 1.7, 2.1), (4.0, 1.2, 1.8))):
        it += [P("cyl", [x, (yy + hh / 2) * s, z], [0.0, hh * s, rr * s], ("#1f4a3a", "#235a42", "#2a6a4a")[k], segments=8, flat=True),
               P("cyl", [x, (yy + hh * 0.78) * s, z], [0.0, hh * 0.3 * s, rr * 0.4 * s], "#f4f8fc", segments=8, flat=True, noShadow=True)]
    return it
def MOUNTAIN(x, z, h=14, r=12):
    return [P("cyl", [x, h / 2, z], [0.4, h, r], "#5a5a78", segments=7, flat=True), P("cyl", [x, h * 0.8, z], [0.38, h * 0.42, r * 0.42], "#eef2fa", segments=7, flat=True),
            P("cyl", [x + r * 0.7, h * 0.3, z + 2], [0.3, h * 0.6, r * 0.5], "#4e4e6a", segments=6, flat=True), P("cyl", [x - r * 0.8, h * 0.25, z - 1], [0.3, h * 0.5, r * 0.45], "#525270", segments=6, flat=True)]
def AURORA(z=-130, y=50, n=48, x0=-80, x1=80):
    it = []
    for k in range(n):
        xx = x0 + (x1 - x0) * k / (n - 1)
        it.append(P("box", [xx, y + math.sin(k * 0.55) * 5, z + math.cos(k * 0.4) * 10], [(x1 - x0) / n * 2.2, 14 + 4 * math.sin(k * 0.9), 0.5], ("#4affb0", "#5ae0ff")[k % 5 == 0], glow=0.9, opacity=0.12, flicker=0.15, noShadow=True))
    return it
def SPARKS(x, y, z, f, r=1.2, n=6, c="#ffffff"):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], c, glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def REDX(x, y, z, s=1.0, pop=None):
    return popped([P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=45, glow=1.0, noShadow=True), P("box", [x, y, z], [0.3 * s, 2.6 * s, 0.1], RED, rotZ=-45, glow=1.0, noShadow=True)], pop)
def BEAM(p0, p1, f0, f1, c="#fff6c8", w=0.16, glow=1.4):
    """a light ray from p0 to p1 (in the x-y plane) that is visible from f0 to f1 and grows from p0"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy)
    return P("box", [p0[0], p0[1], p0[2]], [L, w, w], c, glow=glow, rotZ=math.degrees(math.atan2(dy, dx)), show=[f0, f1], noShadow=True, anchor="left",
             anim={"f0": f0, "f1": f0 + 6, "from": {"scale": [0.02, 1, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"})
def EYESEC(x, y, z, R=3.0, switch=None, colour="gold", squeeze=None, glow=0.9):
    """cut-away of an eyeball, pupil/lens on the left (-x); the tapetum is a glowing arc at the back (right).
    switch = local frame where the gold tapetum turns blue; squeeze = (f0, f1) the arc gets pressed thinner"""
    it = [P("cyl", [x, y, z - 0.3], [R, 0.4, R], "#e8e2d6", rotX=90, segments=36),
          P("cyl", [x, y, z - 0.05], [R * 0.9, 0.3, R * 0.9], "#1a2238", rotX=90, segments=36),
          P("cyl", [x - R * 0.93, y, z - 0.4], [R * 0.42, 0.4, R * 0.42], "#bfe6f4", rotX=90, segments=24, opacity=0.5),
          P("cyl", [x - R * 0.8, y, z + 0.15], [R * 0.26, 0.3, R * 0.26], "#cfeefa", rotX=90, segments=20, opacity=0.8, glow=0.3),
          P("box", [x - R * 0.88, y + R * 0.33, z + 0.12], [0.18, R * 0.3, 0.2], "#4a3626"), P("box", [x - R * 0.88, y - R * 0.33, z + 0.12], [0.18, R * 0.3, 0.2], "#4a3626")]
    for k in range(13):
        a = math.radians(-66 + k * 11)
        for c, sh in ((GOLD, [0, switch if switch is not None else 9999]), (BLUE, [switch, 9999])) if colour == "gold" else ((BLUE, [0, 9999]),):
            if sh[0] is None: continue
            seg = P("box", [x + math.cos(a) * R * 0.82, y + math.sin(a) * R * 0.82, z + 0.15], [0.32, R * 0.2, 0.12], c, rotZ=math.degrees(a), glow=glow, show=sh, noShadow=True)
            if squeeze: seg["anim"] = {"f0": squeeze[0], "f1": squeeze[1], "from": {"scale": [1, 1, 1]}, "to": {"scale": [0.45, 1, 1]}, "ease": "inOut"}
            it.append(seg)
        it.append(P("box", [x + math.cos(a) * R * 0.74, y + math.sin(a) * R * 0.74, z + 0.13], [0.12, R * 0.2, 0.1], "#d87a7a", rotZ=math.degrees(a), noShadow=True))
    return it
def PRESS(x, y, z, R, f0, f1):
    """red arrows pushing in on the eye from top, bottom and back"""
    it = []
    for a in (90, -90, 0, 45, -45):
        ra = math.radians(a); ox, oy = math.cos(ra), math.sin(ra)
        it.append(P("cyl", [x + ox * (R + 1.6), y + oy * (R + 1.6), z + 0.3], [0.0, 0.9, 0.55], RED, segments=3, rotZ=a + 90, glow=0.9, noShadow=True,
                    anim={"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-ox * 0.9, -oy * 0.9, 0]}, "ease": "inOut"}))
    return it
def FIBRES(x, y, z, f_pack, f_blue, n=5, gap=1.25, tight=0.62):
    """collagen fibres seen end-on: a grid of rods that pack closer, then switch gold -> blue"""
    it = []
    c = (n - 1) / 2
    for i in range(n):
        for j in range(n):
            ox, oy = (i - c) * gap, (j - c) * gap
            a = {"f0": f_pack, "f1": f_pack + 14, "from": {"pos": [0, 0, 0]}, "to": {"pos": [ox * (tight - 1), oy * (tight - 1), 0]}, "ease": "inOut"}
            it += [P("cyl", [x + ox, y + oy, z], [0.42, 1.2, 0.42], GOLD, rotX=90, segments=14, glow=0.8, show=[0, f_blue], anim=a, noShadow=True),
                   P("cyl", [x + ox, y + oy, z], [0.42, 1.2, 0.42], BLUE, rotX=90, segments=14, glow=1.0, show=[f_blue, 9999], anim=a, noShadow=True)]
    return it
def DIAL(x, y, z, f0, steps=5, step=3):
    """pressure gauge: dark dial, red zone, needle that clicks up to the red"""
    it = [P("cyl", [x, y, z], [1.8, 0.2], "#1e2230", rotX=90, segments=28), P("cyl", [x, y, z + 0.06], [1.95, 0.15], "#e8e8e0", rotX=90, segments=28)]
    for k in range(9):
        a = math.radians(210 - k * 30)
        it.append(P("box", [x + math.cos(a) * 1.45, y + math.sin(a) * 1.45, z + 0.14], [0.08, 0.32, 0.04], RED if k >= 7 else "#f4f2ec", rotZ=math.degrees(a) - 90, glow=0.6 if k >= 7 else 0.3, noShadow=True))
    for i in range(steps + 1):
        a = math.radians(210 - i * (240 / steps)); r = 0.65
        sh = [f0 + i * step, f0 + (i + 1) * step] if i < steps else [f0 + i * step, 9999]
        if i == 0: sh = [0, f0 + step]
        it.append(P("box", [x + math.cos(a) * r, y + math.sin(a) * r, z + 0.18], [0.1, 1.3, 0.04], "#ff5a2a", rotZ=math.degrees(a) - 90, glow=1.0, show=sh, noShadow=True))
    it.append(P("cyl", [x, y, z + 0.2], [0.18, 0.06], "#f4f2ec", rotX=90, noShadow=True))
    return it
def MIRROR(x, y, z, s=1.0, pop=None, tint="#dfe8f2"):
    return popped([P("box", [x, y, z], [1.5 * s, 1.9 * s, 0.14 * s], "#8a6a3a", tex="wood"), P("box", [x, y, z + 0.08 * s], [1.2 * s, 1.6 * s, 0.04], tint, glow=0.7, rough=0.05, noShadow=True),
                   P("box", [x - 0.3 * s, y + 0.3 * s, z + 0.11 * s], [0.12 * s, 0.9 * s, 0.02], "#ffffff", glow=1.2, rotZ=-25, noShadow=True),
                   P("box", [x, y - 1.05 * s, z], [0.9 * s, 0.2 * s, 0.6 * s], "#6a4a2a")], pop)
def LAMP(x, y, z, s=1.0, pop=None, c="#fff2c0"):
    return popped([P("cyl", [x, y, z], [0.45 * s, 0.6 * s, 0.45 * s], c, glow=1.5, segments=14, noShadow=True), P("cyl", [x, y - 0.42 * s, z], [0.5 * s, 0.24 * s], "#3a3a44"),
                   P("cyl", [x, y + 0.42 * s, z], [0.3 * s, 0.22 * s], "#3a3a44")], pop)
def METER(x, z, f0, n=10, step=2, h=0.7):
    """a tall light-sensitivity bar: segments light up one after another, the top ones blue"""
    it = [P("box", [x, n * h / 2 + 0.6, z], [1.7, n * h + 0.6, 0.6], "#20243a"), P("box", [x, 0.3, z], [2.4, 0.6, 1.2], "#3a3e52")]
    for k in range(n):
        c = BLUE if k >= n - 3 else ("#ffd25a" if k < 4 else "#bfe8ff")
        it += [P("box", [x, 0.9 + k * h + h / 2, z + 0.32], [1.3, h * 0.72, 0.1], "#363a50", noShadow=True),
               P("box", [x, 0.9 + k * h + h / 2, z + 0.36], [1.3, h * 0.72, 0.1], c, glow=1.3, pop=f0 + k * step, show=[f0 + k * step, 9999], noShadow=True)]
    return it
BACK = [P("box", [0, 12, -8], [120, 70, 0.5], "#0c1428", noShadow=True), P("box", [0, 0.05, -6], [120, 0.1, 40], "#0e1630", noShadow=True)]
PEDS3 = lambda items: PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
SNOWGROUND = [GROUND("sand", "#eef3fa", color2="#d4deec", tile=7)]
SNOWBITS = SCATTER([-30, -40, 30, 14], 1800, ("pebble", "pebble", "grass", "stick"), (0.15, 0.45), seed=7, avoid=[(0, 0, 2.0), (3, -2, 3.0)],
                   colors={"pebble": ["#f4f8fc", "#dfe8f4", "#c8d2e2", "#6a6a7a"], "grass": ["#b8a878", "#a89868"], "stick": ["#5a4a3a"]})
WORLD = (SNOWGROUND + PINE(-12, -16, 1.3) + PINE(-16, -26, 1.6) + PINE(13, -20, 1.4) + PINE(18, -32, 1.7) + PINE(-24, -40, 1.8) + PINE(9, -10, 0.9)
         + ROCKS(0, -24, 14, (40, 26), 3) + MOUNTAIN(-20, -110, 34, 30) + MOUNTAIN(26, -130, 44, 34) + AURORA())
HERD = (REINDEER(-6, -14, 0.7, 1, snow=True) + REINDEER(-2, -19, 0.65, -1) + REINDEER(4.5, -16, 0.72, -1) + REINDEER(8, -22, 0.6, 1)
        + REINDEER(-9, -24, 0.6, 1) + REINDEER(1, -27, 0.55, 1))
MOT = lambda c, n=200, box=(26, 10, 26): {**MOTES(c, n, box), "hot": "#ffffff", "cool": "#dfe8ff"}   # falling-snow sparkle
SUMMER = (TREE(-12, -16, 1.3) + TREE(-16, -28, 1.5) + TREE(14, -22, 1.4) + TREE(19, -36, 1.6) + FENCE(-18, 18, -8)
          + ROCKS(0, -26, 14, (40, 26), 3))
SUMBITS = SCATTER([-30, -40, 30, 14], 1800, ("grass", "grass", "flower", "pebble"), (0.2, 0.55), seed=5, avoid=[(0, 0, 2.0)])
SUMHERD = REINDEER(-7, -16, 0.7, 1, eye="gold", snow=False) + REINDEER(6, -20, 0.65, -1, eye="gold", snow=False)

# ================================================================ HOOK (0-7): question + the eyes switch gold -> blue
S("hook", at(0), "arctic", [],
  crane([1.4, 4.3, -2], start=(8.5, 1.4, 11), end=(5.2, 4.9, 4.4), fov=WIDE),
  vfx=[props(WORLD, HERD, REINDEER(-0.5, -2, 1.1, 1, switch=lf(5), glow=1.6), SPARKS(1.9, 5.0, -1.2, lf(5), 0.8, 6, BLUE)), SNOWBITS, MOT([0, 4, -4])],
  sfx=[snd("whoosh_air", at=0), snd("bell_pop", 5)])
# ================================================================ ARCTIC NIGHT (8-15): the sun sinks, polar night
S("night", at(8), "arctic", [],
  reveal([0, 7, -80], frm=(2.0, 2.6, 34), to=(2.0, 2.8, 24)),
  vfx=[props(WORLD, HERD, [P("cyl", [0, 10, -80], [6.0, 0.4, 6.0], "#ffb070", rotX=90, segments=28, glow=1.8, noShadow=True,
                             anim={"f0": 0, "f1": lf(15) + 10, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -14, 0]}, "ease": "inOut"})]), SNOWBITS, MOT([0, 4, 0], 200, (20, 10, 40))],
  sfx=[snd("riser", 13, lead=0.3, gain=-10)])
# ================================================================ 3 THINGS (16-20)
S("three", at(16), "arctic", [KIT(-3.6, 1.0, 25, "neutralTalk", [(19, "bigHappy")], [("handUpQuick", 19)])],
  wide(-1.2, -2.4, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2),
  vfx=[props(PEDS3([]), WORLD), SNOWBITS, MOT([0, 4, -2])], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 19)])
# ================================================================ THING 1: A MIRROR (21-39)
S("thing1", at(21), "arctic", [], obj(-3.2, 3.6, -4, dist=8.0, side=1.4, h=4.6, whip=6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.9, pop=lf(22))), WORLD, SPARKS(-3.2, 3.7, -3.6, lf(24), 1.3, 6, "#e8f2ff")), MOT([-3, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("whoosh_short", at=0), snd("bell_pop", 24)])
S("tapetum", at(25), "macro", [],
  path([((-2.5, 12.6, 12.5), (0.0, 12, -6)), ((0.6, 12.2, 10.0), (0.3, 12, -6))], NORMAL, ease="easeInOutSine"),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, glow=0.2), [dict(t, pop=lf(34), glow=1.2) for t in EYESEC(0, 12, -6, 3.2)[6:] if t["color"] == GOLD], SPARKS(2.6, 12, -5.6, lf(34), 1.6, 8, GOLD))],
  sfx=[snd("transition", at=0), snd("bell_pop", 34)])
S("summer", at(35), "gfield", [],
  orbit([0, 3.8, -2], 9.5, 4.6, -30, 15, fov=NORMAL),
  vfx=[props(SUMMER, SUMHERD, REINDEER(-1.2, -2, 1.1, 1, eye="gold", glow=1.6, snow=False), SPARKS(1.4, 5.0, -1.3, lf(39), 0.9, 6, GOLD)), SUMBITS, MOTES([0, 4, -4], 260, (24, 10, 24))],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 39)])
# ================================================================ THING 2: PRESSURE (40-58)
S("thing2", at(40), "arctic", [], obj(0, 3.8, -5, dist=8.0, side=-1.2, h=4.6, whip=-6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.8) + popped(DIAL(0, 4.3, -5, lf(42), 5, 3), lf(41))), WORLD), MOT([0, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("transition", at=0), snd("click", 42), snd("click", 44)])
S("squeeze", at(43), "macro", [],
  cam([0.3, 12, -6], [0.6, 12.4, 11.0], push=0.12, fov=45),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, squeeze=(lf(47), lf(50) + 4)), PRESS(0, 12, -6, 3.2, lf(47), lf(50) + 4))],
  sfx=[snd("riser", 45, lead=0.3, gain=-8), snd("pop_b", 50)])
S("fibres", at(51), "macro", [],
  cam([0, 12, -6], [0.4, 12.4, 7.5], push=0.18, fov=45, shake=IMPACT(0) and [{"f0": lf(58), "f1": lf(58) + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]),
  vfx=[props(BACK, FIBRES(0, 12, -6, lf(53), lf(58)), SPARKS(0, 12, -5.4, lf(58), 3.4, 10, BLUE))],
  sfx=[snd("whoosh_quick", 53), snd("bell_pop", 58)])
# ================================================================ THING 3: EVERY SCRAP OF LIGHT (59-74)
S("thing3", at(59), "arctic", [], obj(3.2, 3.6, -4, dist=8.0, side=-1.4, h=4.6, whip=6, push=0.2),
  vfx=[props(PEDS3(MIRROR(-3.2, 3.7, -4, 0.8) + DIAL(0, 4.3, -5, -100, 5, 3) + LAMP(3.2, 3.2, -4, 1.0, pop=lf(60))), WORLD,
       SPARKS(3.2, 3.3, -3.6, lf(62), 1.2, 8, "#fff2c0")), MOT([3, 4, -4], 120, (10, 6, 10))],
  sfx=[snd("transition", at=0), snd("pop_soft_in", 61)])
S("bounce", at(65), "macro", [],
  cam([-1.5, 12, -6], [-1.2, 12.4, 10.5], push=0.1, fov=45),
  vfx=[props(BACK, EYESEC(0, 12, -6, 3.2, colour="blue", glow=1.1),
             [BEAM((-9, 12.6, -5.6), (2.55, 12.6, -5.6), lf(68), 9999, "#fff2c0", 0.18),
              BEAM((2.55, 12.6, -5.55), (-9, 11.2, -5.55), lf(68) + 7, 9999, "#7ac8ff", 0.18),
              BEAM((-9, 11.4, -5.6), (2.6, 11.6, -5.6), lf(71), 9999, "#fff2c0", 0.12),
              BEAM((2.6, 11.6, -5.55), (-9, 10.6, -5.55), lf(71) + 6, 9999, "#7ac8ff", 0.12)],
             SPARKS(2.6, 12.4, -5.4, lf(68) + 6, 0.8, 6, BLUE))],
  sfx=[snd("whoosh_quick", 68), snd("pop_soft", 71)])
# ================================================================ RESULT: 1,000x (75-83)
S("result", at(75), "arctic", [],
  path([((-7.5, 3.0, 9.0), (0.5, 3.6, -8)), ((-4.5, 3.6, 6.0), (0.5, 3.6, -8))], WIDE, ease="easeInOutSine"),
  vfx=[props(WORLD, HERD, REINDEER(1.5, -4, 1.0, -1, glow=1.6)), SNOWBITS, MOT([0, 4, -4])],
  sfx=[snd("whoosh_air", at=0)])
S("thousand", at(80), "arctic", [KIT(-1.9, 0.4, 30, "hollowShock", [(83, "bigHappy")], talk=None)],
  cam([0.2, 4.4, -2], [1.2, 4.2, 10.5], push=0.12, fov=47, shake=[{"f0": lf(83), "f1": lf(83) + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]),
  vfx=[props(METER(1.8, -3, 0, 10, 2), WORLD, SPARKS(1.8, 7.9, -2.6, lf(83), 1.6, 10, BLUE)), MOT([0, 4, -3], 140, (14, 8, 14))],
  sfx=[snd("riser", 80, lead=0.2, gain=-6), snd("bell_pop", 83)])
# ================================================================ THE PRICE: BLURRY (84-87)
S("blurry", at(84), "arctic", [],
  DOF(path([((-1.0, 4.4, 7.0), (1.0, 4.2, -6)), ((-0.2, 4.4, 6.0), (1.0, 4.2, -6))], NORMAL, ease="easeOutSine"), 0.05, at=(0, 4.4, 4.6), maxblur=0.05),
  vfx=[props(WORLD, HERD, REINDEER(2.0, -6, 0.9, -1, glow=1.5)), SNOWBITS, MOT([0, 4, -2], 160)],
  sfx=[snd("whoosh_short", at=0), snd("pop_soft", 86)])
# ================================================================ CODA (88-99): forget the red nose -> blue eyes
S("rednose", at(88), "arctic", [],
  DOF(cam([2.6, 4.4, -2], [5.6, 4.6, 4.4], push=0.15, fov=40), 0.02),
  vfx=[props(WORLD, REINDEER(0, -2, 1.0, 1, nose=RED, glow=1.4), REDX(2.97, 4.25, -1.4, 0.5, pop=lf(92)), SPARKS(2.97, 4.25, -1.3, lf(92), 0.8, 6, RED)), MOT([0, 4, -2], 160)],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 92)])
S("superpower", at(93), "arctic", [KIT(-3.4, 1.2, 30, "smug", [(96, "bigHappy")], [("handUpQuick", 95)], look=[0.03, 0.12])],
  orbit([0.6, 4.4, -2], 10.5, 5.0, 25, -10, fov=NORMAL),
  vfx=[props(WORLD, HERD, REINDEER(-0.4, -2, 1.1, 1, glow=1.6), SPARKS(2.0, 5.0, -1.2, lf(96), 1.0, 8, BLUE)), SNOWBITS, MOT([0, 4, -2])],
  sfx=[snd("bell_pop", 96)])
S("blue_eyes", at(97), "arctic", [],
  DOF(cam([2.2, 5.0, -2], [4.8, 5.3, 5.2], push=0.18, fov=40), 0.025),
  vfx=[props(WORLD, HERD, REINDEER(-0.4, -2, 1.1, 1, glow=1.6), SPARKS(2.0, 5.0, -1.2, lf(98), 0.9, 8, BLUE)), MOT([0, 4, -2], 160)],
  sfx=[snd("pop_c", 98), snd("bell_pop", 99)])

story = {"audio": "audio/reindeer.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
