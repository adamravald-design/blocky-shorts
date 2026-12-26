"""Shared story helpers (looks, scenes, props, cameras, S()). new_episode.sh copies this to projects/home/_head.py;
make_story.py = _head.py + _shots.py. usage: .venv/bin/python projects/home/make_story.py"""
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
    if clips: a["clips"] = [(cw if isinstance(cw, dict) else {"clip": cw[0], "word": cw[1]} if cw[1] >= 0 else {"clip": cw[0], "at": cw[1]}) for cw in clips]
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
    sky = [x for x in v if x.get("type") == "landscape" and x.get("show")]
    if sky:
        for x in v:
            if x.get("type") == "props":
                for it in x.get("items", []):
                    if it.get("backdrop"): it["show"] = [sky[0]["show"][1], 10 ** 6]
    if s.get("lookOverrides", {}).get("bevel"): v = [_premium_sea(x, s["lookOverrides"]) for x in v]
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


# ---------------------------------------------------------------- PREMIUM LOOK: the locked house look (owner approved 2026-12-22)
# Every new video uses it: scene = PREMIUM("desert", "day") -> a scene key for S(...). Rules and target numbers: style/PREMIUM_SKILLSET.md
_PREMIUM = {
    "sky": {"top": "#5673a6", "horizon": "#f0a87e", "gradientHeight": 0.5, "haze": "#f4c4a0", "hazeHeight": 0.05, "cloudLight": "#ffe6cc", "cloudDark": "#d08a90",
            "cloudCover": 0.0, "cloudScale": 1.3, "cloudSeed": 31, "baked": 1.0, "bakedTurn": 0, "sunFrom": [0.6, 0.35, 0.7]},
    "fog": {"color": "#dca48c", "density": 0.0013},
    "lights": {"hemi": {"sky": "#e4e0ff", "ground": "#a88a7c", "intensity": 0.8}, "key": {"color": "#ffdcb4", "intensity": 2.5, "from": [0.6, 0.5, 0.7], "shadow": True}},
    "env": {"intensity": 1.1, "ground": "#8a6a5c", "sun": {"color": "#ffb870", "gain": 7}}, "bevel": True,
    "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.12, "radius": 0.6, "threshold": 0.97}, "ao": {"radius": 2.2, "intensity": 1},
             "grade": {"saturation": 0.92, "contrast": 1.08, "lift": [0, 0, 0.01], "gain": [1.0, 1, 1], "gamma": 1.0, "vignette": 0.14, "shoulder": 0.68}}}
_PREMIUM_TIMES = {   # what changes with the time of day; the finish (edges, reflections, clouds, film grade) is always the same
    "sunset": {},
    "day": {"post": {"exposure": 0.88, "grade": {"saturation": 1.14}}, "sky": {"top": "#5a8cd8", "horizon": "#c4dcf4", "haze": "#dcebf8", "cloudLight": "#fffdf6", "cloudDark": "#93a6c6"}, "fog": {"color": "#c8dcf0"},
            "lights": {"hemi": {"sky": "#e8f0ff", "ground": "#a89a8c", "intensity": 0.85}, "key": {"color": "#fff0d8", "intensity": 2.5, "from": [0.6, 0.7, 0.7], "shadow": True}},
            "env": {"sun": {"color": "#fff0d0", "gain": 7}}},
    "winter": {"post": {"exposure": 0.86, "grade": {"saturation": 1.16}}, "sky": {"top": "#4f7cc0", "horizon": "#d2e0f2", "haze": "#e6eef8", "cloudLight": "#ffffff", "cloudDark": "#9fb0cc"}, "fog": {"color": "#d6e2f0", "density": 0.0022},
               "lights": {"hemi": {"sky": "#dfeaff", "ground": "#a8b0c0", "intensity": 0.7}, "key": {"color": "#ffe8cc", "intensity": 1.9, "from": [0.7, 0.42, 0.6], "shadow": True}},
               "env": {"intensity": 0.95, "ground": "#a0a8b8", "sun": {"color": "#ffe4c0", "gain": 6}}},
    "inside": {"fog": {"color": "#c8a890", "density": 0.0004},   # warm rooms (add lamps: {"type": "lamp", "light": 14, "reach": 24}); cut or PLUNGE from a cooler outside
               "lights": {"hemi": {"sky": "#fff0e0", "ground": "#b08a70", "intensity": 1.5}, "key": {"color": "#ffdcb4", "intensity": 2.2, "from": [0.35, 0.6, 0.8], "shadow": True}}}}
def PREMIUM_LOOK(time="day", **over):
    """lookOverrides for the locked look at a time of day; over = {"sky": {...}, "fog": {...}, ...} for the video's own colour script"""
    def mix(a, b): return {**a, **{k: mix(a[k], v) if isinstance(v, dict) and isinstance(a.get(k), dict) else v for k, v in b.items()}}
    return mix(mix(json.loads(json.dumps(_PREMIUM)), _PREMIUM_TIMES[time]), over)
def PREMIUM(scene, time="day", **over):
    """register the premium version of a scene and return its key: D = PREMIUM("harbor", "sunset")"""
    key = f"{scene}@{time}"; SCENES[key] = dict(SCENES[scene], lookOverrides=PREMIUM_LOOK(time, **over))
    if scene in LAYER: LAYER[key] = LAYER[scene]
    if scene in DRESS: DRESS[key] = DRESS[scene]
    return key
def _premium_sea(x, look):
    """water that doesn't set its own reflections gets the premium sea: sky and sun mirrored in fine ripples, no cartoon cell lines"""
    if x.get("type") != "water" or "reflect" in x: return x
    return dict(x, lineAmount=min(x.get("lineAmount", 0.75), 0.04), foamAmount=min(x.get("foamAmount", 0.12), 0.03), reflect=0.7, sky=look["sky"]["horizon"], sunFrom=look["sky"]["sunFrom"], sunColor=look["env"]["sun"]["color"])

RICH = [False, 4400]    # True while LUSH() builds: palms, pines, mountains and dunes come out in their premium version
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
    return [dict(i, pos=[i["pos"][0] + ox, i["pos"][1] + up, i["pos"][2] + oz], held=True) for i in items]   # held: the holder's arms may touch it (collide.ts)
SCENES.update({
    "nbeach": dict(set="nightField", setParams={"ground": {"dark": "#c8aa78", "light": "#ead6a6", "straw": "#c8aa78", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                   look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -6], "extent": 50}),
})
# ---------------------------------------------------------------- OPENING (owner, 2026-12-20: 42.5 % swiped away in the feed)
def fast_start(camera, ease="easeOutQuart"):
    """the first shot must already be moving on frame 1: make its first camera move start fast and settle"""
    if len(camera["keys"]) > 1: camera["keys"][1]["ease"] = ease
    return camera
# ---------------------------------------------------------------- REFERENCE LOOK, part 3 (owner, 2026-12-20): colour separation, low hero angles,
# acting, wet ground with reflections, rough rock faces, readable clutter
# COLOUR RULE: character, ground and background must differ in brightness or hue (never orange on orange).
# Beach: dark cool WET sand in front, pale cliff behind, blue sky; reserve saturated colour for the character and hero props.
BEACH_LOOK = {"sky": {**BLUE_SKY, "cloudCover": 0.45}, "fog": {"color": "#d8e2ec", "density": 0.004},
              "lights": {"hemi": {"sky": "#e2ecff", "ground": "#8a8070", "intensity": 1.15}, "key": {"color": "#fff4e6", "intensity": 3.0, "from": [0.55, 0.6, 0.55], "shadow": True}},
              "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.22, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1},
                       "grade": {"saturation": 1.02, "contrast": 1.06, "lift": [0.01, 0.012, 0.02], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0.12}}}
SCENES["nbeach"] = dict(SCENES["nbeach"], lookOverrides=BEACH_LOOK)
WET_SAND, DRY_SAND, PALE_CLIFF = "#a69680", "#d6c6a6", "#d9cbb4"
def WET_GROUND(color=WET_SAND, size=180, tile=5, cx=0, cz=-30):
    """dark, slightly glossy wet sand with ripples"""
    g = GROUND("sand", color, size, tile, color2="#8e8270", cx=cx, cz=cz); g["rough"] = 0.45
    return g
def PUDDLES(spots, color="#525860"):
    """mirror puddles on wet ground: spots = [(x, z, radius), ...]; they reflect sky and characters"""
    return {"type": "puddles", "spots": [list(s) for s in spots], "color": color, "y": 0.035}
def hero(x, z, yaw=0, angle=35, dist=9.0, h=1.6, ty=3.4, offset=1.3, fov=NORMAL, push=0.12, aperture=0.02, end_angle=None):
    """LOW three-quarter angle on a character: camera near the ground looking slightly up, character large and off-centre.
    angle = degrees round from the character's front; offset shifts the aim sideways so the character sits on a third."""
    def at(a, d):
        r = math.radians(yaw + a)
        return (x + math.sin(r) * d, h, z + math.cos(r) * d)
    ry = math.radians(yaw + angle + 90); tgt = (x + math.sin(ry) * offset, ty, z + math.cos(ry) * offset)
    a1 = angle if end_angle is None else end_angle
    return DOF(path([(at(angle, dist), tgt), (at(a1, dist * (1 - push)), tgt)], fov, ease="easeOutSine"), aperture, maxblur=aperture)
def ROCKFACE(x0, x1, z, h=40, seed=1, color=PALE_CLIFF, color2="#bfae94", depth=10, plants=True):
    """a rough cliff: overlapping uneven rock slabs stepping back with height, ledges, overhangs and plants on the ledges"""
    import random; r = random.Random(seed); it = []
    x = x0
    while x < x1:
        w = r.uniform(5, 11); y = 0
        while y < h:
            hh = r.uniform(4, 9); jut = r.uniform(-1.2, 1.6) - y * 0.04
            it.append(P("box", [x + w / 2 + r.uniform(-0.6, 0.6), y + hh / 2, z + jut], [w * r.uniform(1.0, 1.25), hh, depth], color,
                        tex={"kind": "strata", "tile": 16, "color2": color2, "strength": 1.6}, rotY=r.uniform(-6, 6), rotZ=r.uniform(-3, 3)))
            if plants and r.random() < 0.35:
                for k in range(r.randint(1, 3)):
                    it.append(P("box", [x + r.uniform(0.5, w - 0.5), y + hh + 0.3, z + jut + depth / 2 - 0.3], [r.uniform(0.6, 1.4), r.uniform(0.4, 0.9), 0.8],
                                r.choice(["#5a7a34", "#6e8a3a", "#4a6a2e"]), rotY=r.uniform(0, 90)))
            y += hh
        x += w
    return it
def LADDER(x, z, length=24, tilt=14, width=2.2, lamps=True, color="#8a8e94"):
    """a ladder leaning against a cliff at `tilt` degrees from vertical (foot at x, z; top leans toward -z)"""
    t = math.radians(tilt); dy, dz = math.cos(t), -math.sin(t); it = []
    for sx in (-width / 2, width / 2):
        it.append(P("box", [x + sx, dy * length / 2, z + dz * length / 2], [0.16, length, 0.16], color, rotX=-tilt, metal=0.6, rough=0.4))
    for k in range(int(length / 0.9)):
        d = 0.6 + k * 0.9
        it.append(P("box", [x, dy * d, z + dz * d], [width, 0.1, 0.1], color, metal=0.6, rough=0.4))
    if lamps:
        for d in range(6, int(length), 7):
            it.append(P("box", [x + width / 2 + 0.3, dy * d, z + dz * d], [0.25, 0.4, 0.25], "#ffe2a0", glow=1.4))
    return it
def SHELLS(area, n=320, seed=2, avoid=()):
    """readable beach clutter: fewer, bigger, colourful shells and pebbles spaced out (not a gravel carpet)"""
    return SCATTER(area, n, ("shell", "scallop", "conch", "pebble"), (0.3, 0.8), seed=seed, avoid=avoid,
                   colors={"shell": ["#f4e4d4", "#f2b49a", "#ffffff", "#e8a07a"], "scallop": ["#f08a6a", "#f6c8a8", "#e86a5a", "#fff0e0"],
                           "conch": ["#f6dcc8", "#e8b090"], "pebble": ["#6e6a66", "#8a847c", "#4e4a48", "#a09a92"]})

# ---------------------------------------------------------------- SKY-FALL OPENING (owner, 2026-12-20): EVERY video starts with the
# main character dropping out of the sky into the scene. Use it on the hook shot:
#   sf = SKYFALL(0, 0, 10)
#   S("hook", at(0), "nbeach", [KIT(0, 0, 10, "shocked", [...], clips=sf["clips"] + [AT("holdOut", sf["land"] + 4)])], sf["camera"],
#     vfx=BASE() + sf["vfx"] + [props(APPEAR(HELD(...), sf["land"] + 4))], sfx=sf["sfx"])
# Props the character holds must APPEAR after the landing (they cannot fall with the flailing hands).
def AT(clip, f): return {"clip": clip, "at": f}
def APPEAR(items, f):
    """items pop in at local frame f (e.g. a held prop after the sky-fall landing)"""
    return [dict(i, pop=f) for i in items]
def SKYFALL(x, z, yaw=0, angle=6, dist=8.5, h=3.0, ty=3.6, offset=0.6, fov=44, aperture=0.018, dust="#cbbd9f", ground_y=0.0, clouds=True, far="#bba984",
            world=None, night=False, keep=45, town=260, seed=3, sea=None, plant=True):
    """world = a landscape theme ("japan", "desert", "snow", "beach", "city", "farm", "jungle", "han"): the whole world below the dive (a town
    with streets, lights at night, river, fields, forests, mountains out to ~900 studs), seen only from the sky (gone after the whip).
    Pick the theme that matches the video's set, and never the same world as the last videos (style/CINEMATIC_KIT.md)."""
    """~2 s SKYDIVE hook (owner, 2026-12-20 v2): the camera rides ABOVE Kit looking down at his back while he falls face down through
    clouds at terminal speed, flailing; the ground rushes up; at f30-37 he flips upright and the camera whips down to the hero
    framing; he slams in at f40 (impact shake, dust, boom). Timed to the skyDive clip: land=50, height=480."""
    if plant: return _SKYPLANT(x, z, yaw, angle, dist, h, ty, offset, fov, aperture, dust, ground_y, clouds, far, world, night, keep, town, seed, sea)
    land, height = 50, 480
    base = hero(x, z, yaw, angle=angle, dist=dist, h=h, ty=ty, offset=offset, fov=fov, aperture=aperture)
    k0, k1 = base["keys"][0], base["keys"][-1]; p0 = k0["pos"]
    r_ = math.radians(yaw); fx, fz = math.sin(r_), math.cos(r_)          # Kit's front; lying face down, his head points to +front
    y = lambda f: height * (1 - min(1, f / land))
    chest = lambda f: [x + fx * 3.2, round(y(f) - 0.9, 2), z + fz * 3.2]
    over = lambda f: [x - fx * 4.5, round(y(f) + 22, 2), z - fz * 4.5]  # above his back, a bit toward his feet: head at the top of the frame
    keys = [{"f": 0, "pos": over(0), "target": chest(0)}, {"f": 38, "pos": over(38), "target": chest(38), "ease": "linear"},
            {"f": 40, "pos": list(p0), "target": [x, ty + 1.5, z], "ease": "easeInOutQuad"},        # 2-frame whip cut down to the ground as he flips
            {"f": land, "pos": list(p0), "target": [x, ty - 0.4, z], "ease": "easeOutQuad"},
            {"f": land + 8, "pos": list(p0), "target": list(k0["target"]), "ease": "easeOutCubic"},
            {"u": 1, "pos": list(k1["pos"]), "target": list(k1["target"]), "ease": "easeOutSine"}]
    camera = {"fov": 52, "keys": keys, "shake": IMPACT(land) + [{"f0": 0, "f1": 38, "ampDeg": [0.25, 0.25], "mode": "random"}],
              "dof": dict(base["dof"])}
    import random; r = random.Random(7); puffs = []
    for k in range(12):
        a = k / 12 * math.tau + r.uniform(-0.2, 0.2); d = r.uniform(2.6, 4.4); sz = r.uniform(0.3, 0.5)
        puffs.append(P("ball", [x + math.cos(a) * 1.4, ground_y + 0.25, z + math.sin(a) * 1.4], [sz, sz * 0.8, sz], dust, opacity=0.5, noShadow=True, detail=1, show=[land, land + 9],
                       anim={"f0": land, "f1": land + 9, "from": {"pos": [0, 0, 0], "scale": [0.3, 0.3, 0.3]},
                             "to": {"pos": [math.cos(a) * d, r.uniform(0.3, 1.0), math.sin(a) * d], "scale": [1.3, 1.0, 1.3]}}))
    ring = P("cyl", [x, ground_y + 0.06, z], [1.0, 0.05, 1.0], "#ffffff", opacity=0.22, noShadow=True, show=[land, land + 9],
             anim={"f0": land, "f1": land + 9, "from": {"scale": [0.3, 1, 0.3]}, "to": {"scale": [5.0, 1, 5.0]}})
    v = [props(puffs + [ring])]      # no crater disc: it read as a pale plate under his feet
    # the world seen from 320 studs up: a huge plain under everything so no edge shows (the sea and the set sit on top)
    import random as _r; rr = _r.Random(11); land_ = [P("box", [x, -0.04, z], [1800, 0.02, 1800], far, noShadow=True)]
    # a patchwork seen from altitude (fields, scrub, dunes, a few roads) so height and speed read; kept off the set (>60 studs away)
    for k in range(90):
        px, pz = x + rr.uniform(-560, 560), z + rr.uniform(-60, 560)
        if math.hypot(px - x, pz - z) < 60: continue
        land_.append(P("box", [px, -0.03 + k * 0.0002, pz], [rr.uniform(25, 80), 0.02, rr.uniform(25, 80)],
                       rr.choice(["#7f9a52", "#93a95e", "#6d8a48", "#c9b585", "#a8955f", "#b7a06c", "#5f7a44"]), rotY=rr.uniform(0, 90), noShadow=True))
    for k in range(4):
        land_.append(P("box", [x + rr.uniform(-200, 200), -0.02, z + 220], [5, 0.02, 520], "#8a8478", rotY=rr.uniform(-40, 40), noShadow=True))
    if world:   # the real world below (engine "landscape"): replaces the old patchwork, which the set's ground plane hid anyway
        v.append({"type": "landscape", "centre": [x, z], "keep": keep, "town": town, "theme": world, "night": night, "seed": seed, "show": [0, 40]})
        if sea is not None: v[-1]["sea"] = sea      # a coast: open sea beyond z + sea (HARBOR: sea=HARBOR_EDGE - z)
        camera["dof"] = {**camera.get("dof", {}), "maxblur": 0.004}     # the ground 480 studs down must read sharp, not as a smear
    else:
        v.append(props(land_))
    if clouds:
        cx, cz = x + fx * 3.2, z + fz * 3.2
        # cloud banks rushing past at the sides (never between camera and ground for long), one he punches through at f~13,
        # speed specks that smear into streaks
        for hy, ox, oz, sz in [(440, -60, 25, 44), (380, 56, 40, 36), (300, 0, 2, 16), (240, -62, 60, 46), (180, 60, 80, 40), (120, -56, 100, 36)]:
            v.append({"type": "cloud", "pos": [cx + ox, hy, cz + oz], "size": sz, "height": sz * 0.22, "dark": 0.0, "rain": 0, "glow": 0.12})   # flat, low glow: glowing lumps read as light bulbs from above
        v.append({"type": "embers", "count": 700, "box": [34, 460, 34], "centre": [cx, 250, cz], "size": 0.1, "hot": "#ffffff", "cool": "#e8f0ff", "gain": 1.0, "rise": 0.0, "wind": [0, 0]})
    return {"land": land, "clips": [AT("skyDive", 0)], "camera": camera, "vfx": v,
            "over": {"lookOverrides": {"fog": {"color": "#d6e4f2", "density": 0.0011}},   # clear air: the ground must read from 320 up
                     "motionBlur": [[0, land - 14]]},   # blur only the ride down: from f36 the camera brakes while he still falls ~10 studs a frame (8 samples = a ghost column of him)
            "sfx": [snd("whoosh_air", at=0), snd("whoosh_quick", at=38), snd("thunder", at=land, gain=-9), snd("pop_b", at=land, gain=-4)]}

INTRO = json.load(open(os.path.join(os.path.dirname(HERE), "..", "sfx", "klerk_intro.json"))) if os.path.exists(os.path.join(os.path.dirname(HERE), "..", "sfx", "klerk_intro.json")) else None
def _SKYPLANT(x, z, yaw, angle, dist, h, ty, offset, fov, aperture, dust, ground_y, clouds, far, world, night, keep, town, seed, sea):
    """the FACEPLANT hook (owner, 2026-12-21): Klerk (Little Dude voice) screams all the way down, "AAAAHHH! HOLY FU-" + bleep
    (sfx/klerk_intro.wav, put in front of the narration by scripts/intro.py), slams in FLAT ON HIS FACE at INTRO["land"] (the camera
    above his back rides down with him and stops over the crater: sand bursts, shake, thud), lies there groaning ("oh SH-" + bleep,
    "uuugh") while the camera whips to the ground in front of his face, pops his face up on "oh!" (INTRO["lift"]), and gets up
    stiffly as the narration starts with "Did you know that ..." (INTRO["up"]); the camera cranes up to the hero framing with him.
    Keep ~6 studs clear in front of (x, z) along yaw: he lies with his head 4.6 studs ahead. Use the returned "face" and "faces" on
    KIT (word indices below NI = len(INTRO["words"]) are the intro words; body word i is NI + i), "clips" and "camera"; the shot
    should run >= INTRO["up"] + 40 frames."""
    sf = SKYFALL(x, z, yaw, angle, dist, h, ty, offset, fov, aperture, dust, ground_y, clouds, far, world, night, keep, town, seed, sea, plant=False)
    land, lift, up_ = INTRO["land"], INTRO["lift"], INTRO["up"]
    oh_ = round(next(w["t"] for w in INTRO["words"] if w["w"] == "oh") * 30)       # first word after the thud
    r_ = math.radians(yaw); fx, fz = math.sin(r_), math.cos(r_); sx, sz = math.cos(r_), -math.sin(r_)     # front, right
    y = lambda f: 480 * (1 - min(1, f / land))
    F = lambda d, yy, side=0.0: [round(x + fx * d + sx * side, 3), yy, round(z + fz * d + sz * side, 3)]
    over = lambda f, up: F(-4.5, round(y(f) + up, 2)); chest = lambda f: F(3.2, round(y(f) - 0.9, 2))
    base = hero(x, z, yaw, angle=angle, dist=dist, h=h, ty=ty, offset=offset, fov=fov, aperture=aperture)
    k0, k1 = base["keys"][0], base["keys"][-1]
    keys = [{"f": 0, "pos": over(0, 22), "target": chest(0)}, {"f": land - 6, "pos": over(land - 6, 22), "target": chest(land - 6), "ease": "linear"},
            {"f": land - 2, "pos": over(land - 2, 16), "target": chest(land - 2), "ease": "linear"},
            {"f": land, "pos": F(-2.2, 14.0), "target": F(2.6, 0.3), "ease": "easeOutQuad"},              # stops over the crater, looking down at his back
            {"f": oh_ - 7, "pos": F(-1.6, 11.0), "target": F(2.8, 0.3), "ease": "easeOutSine"},          # holds over him through the stunned beat
            {"f": oh_ - 2, "pos": F(10.2, 1.3, 1.1), "target": F(4.2, 0.9), "ease": "easeInOutQuad"},     # whip to the ground in front of his face
            {"f": lift, "pos": F(9.2, 1.4, 1.0), "target": F(4.1, 1.0), "ease": "easeOutSine"},          # slow push in while he groans
            {"f": up_ + 2, "pos": F(8.6, 1.5, 0.9), "target": F(4.0, 1.7), "ease": "easeOutSine"},        # face up: "oh!"
            {"f": up_ + 20, "pos": list(k0["pos"]), "target": list(k0["target"]), "ease": "easeInOutSine"},  # cranes up with him as he stands
            {"u": 1, "pos": list(k1["pos"]), "target": list(k1["target"]), "ease": "easeOutSine"}]
    cam_ = {"fov": 52, "keys": keys, "shake": IMPACT(land) + [{"f0": 0, "f1": land - 4, "ampDeg": [0.25, 0.25], "mode": "random"}], "dof": dict(sf["camera"]["dof"])}
    import random; r = random.Random(9); burst = []
    for k in range(26):                                                                   # the sand he hits: a burst along his whole body
        u = r.uniform(-0.4, 5.0); a = r.uniform(0, math.tau); d = r.uniform(1.4, 3.4); sz_ = r.uniform(0.18, 0.34)
        px, pz = x + fx * u, z + fz * u
        burst.append(P("ball", [px, ground_y + 0.3, pz], [sz_, sz_ * 0.8, sz_], dust, opacity=0.4, noShadow=True, detail=1, show=[land, land + 12],
                       anim={"f0": land, "f1": land + 12, "from": {"pos": [0, 0, 0], "scale": [0.3, 0.3, 0.3]},
                             "to": {"pos": [math.cos(a) * d, r.uniform(0.5, 1.4), math.sin(a) * d], "scale": [1.3, 0.9, 1.3]}}))
    v = [x_ for x_ in sf["vfx"] if not (x_.get("type") == "props" and any(i.get("show") == [land, land + 9] for i in x_["items"]))] + [props(burst)]
    for x_ in v:
        if x_.get("type") == "landscape": x_["show"] = [0, land]
    sfx = [snd("whoosh_air", at=0, gain=-10), snd("thud", at=land, gain=0), snd("boom", at=land, gain=-7), snd("whoosh_short", at=oh_ - 6, gain=-12)]
    return {"land": land, "clips": [AT("skyDivePlant", 0)], "camera": cam_, "vfx": v, "over": sf["over"], "sfx": sfx,
            "face": "scream", "faces": [(3, "eyesClosedTalk"), (4, "grittedAngry"), (5, "eyesClosedTalk"), (6, "mouthSmall"),
                                        (len(INTRO["words"]), "neutralTalk")], "intro": INTRO}

# ================================================================ CINEMATIC KIT (reference 2, owner 2026-12-20: "The best katana?",
# style/reference_v_34pSNZHxY.md). Keep the Roblox characters; copy the world, light, acting, interactions and camera.
# Golden hour from BEHIND the characters (rim light), wet stone that reflects, autumn colour, depth of field, low fog, leaves.
VILLAGE_SKY = {"top": "#4a82d4", "horizon": "#ffd9a8", "gradientHeight": 0.42, "haze": "#ffe2bc", "hazeHeight": 0.07, "cloudLight": "#fff4e4",
               "cloudDark": "#e8b49a", "cloudCover": 0.32, "cloudScale": 1.3, "cloudSeed": 7}
VILLAGE_LOOK = {"sky": VILLAGE_SKY, "fog": {"color": "#f2dcc6", "density": 0.0028},
                "lights": {"hemi": {"sky": "#ffeedc", "ground": "#8a7462", "intensity": 1.75},
                           "key": {"color": "#ffc480", "intensity": 3.4, "from": [-0.55, 0.42, -0.72], "shadow": True}},
                "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.24, "radius": 0.7, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1},
                         "grade": {"saturation": 1.12, "contrast": 1.07, "lift": [0.0, 0.005, 0.02], "gain": [1.03, 1.0, 0.95], "gamma": 1, "vignette": 0.14}}}
SCENES["village"] = dict(set="nightField", setParams={"ground": {"dark": "#7a746c", "light": "#9a948a", "straw": "#7a746c", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                         look="DAY_SUN", lookOverrides=VILLAGE_LOOK, shadow={"focus": [0, 0, -8], "extent": 44})
TILE_RED, TILE_GREY, PLASTER, TIMBER, PAGODA_RED, BAMBOO_G = "#b8503a", "#545660", "#efe4cc", "#3e2c22", "#c8382a", "#7aa83a"

def CHAR(name, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), talk=None, **kw):
    """any cast member (kit, master, elder, smith, strong, ama). Background characters don't talk unless talk=True."""
    a = KIT(x, z, yaw, face, faces, clips, **kw); a["character"] = name
    if not talk: a.pop("talk", None)
    return a
def ROOF(x, y, z, w, d, yaw=0, color=TILE_GREY, pitch=26, over=1.4, flare=True):
    """a gabled tile roof (ridge along x before yaw), with flared eaves: two slopes, a ridge cap and a lower, flatter eave strip"""
    r = math.radians(yaw); c, s_ = math.cos(r), math.sin(r)
    rot = lambda lx, lz: (x + lx * c + lz * s_, z - lx * s_ + lz * c)
    half = d / 2 + over; L = half / math.cos(math.radians(pitch)); rise = half * math.tan(math.radians(pitch)) * 0.5
    t = {"kind": "strata", "tile": 1.6, "color2": "#2e2e36" if color == TILE_GREY else "#7a2e22", "strength": 1.4}
    it = []
    for sgn in (-1, 1):
        px, pz = rot(0, sgn * half / 2)
        it.append(P("box", [px, y + rise, pz], [w + 2 * over, 0.35, L], color, tex=t, rotY=yaw, rotX=sgn * pitch, order="YXZ"))
        if flare:
            ex, ez = rot(0, sgn * (half + 0.6))
            it.append(P("box", [ex, y - 0.15, ez], [w + 2 * over + 1.0, 0.25, 1.8], color, tex=t, rotY=yaw, rotX=sgn * 10, order="YXZ"))
    rx, rz = rot(0, 0)
    it.append(P("box", [rx, y + 2 * rise + 0.1, rz], [w + 2 * over + 0.6, 0.45, 0.6], "#2a2a30", rotY=yaw))
    for sgn in (-1, 1):   # upturned ridge ends
        ex, ez = rot(sgn * (w / 2 + over + 0.3), 0)
        it.append(P("box", [ex, y + 2 * rise + 0.45, ez], [0.6, 0.9, 0.6], "#2a2a30", rotY=yaw, rotZ=-sgn * 25))
    return it
def HOUSE(x, z, w=10, d=7, h=6, yaw=0, wall=PLASTER, timber=TIMBER, roof=TILE_GREY, lit=True, seed=1):
    """a timber-framed shop: stone plinth, plaster walls, dark posts and beams, glowing shoji windows, a dark doorway, tile roof"""
    r = math.radians(yaw); c, s_ = math.cos(r), math.sin(r)
    rot = lambda lx, lz: (x + lx * c + lz * s_, z - lx * s_ + lz * c)
    it = [P("box", [x, 0.4, z], [w + 0.6, 0.8, d + 0.6], "#8a847a", tex={"kind": "stone", "tile": 3}, rotY=yaw),
          P("box", [x, 0.8 + h / 2, z], [w, h, d], wall, tex={"kind": "fabric", "tile": 6, "strength": 0.6}, rotY=yaw)]
    for k in range(int(w // 3.3) + 1):                       # posts along the front
        lx = -w / 2 + k * (w / int(w // 3.3)); px, pz = rot(lx, d / 2 + 0.05)
        it.append(P("box", [px, 0.8 + h / 2, pz], [0.45, h, 0.3], timber, rotY=yaw))
    for ly in (0.9, 0.8 + h * 0.62, 0.8 + h - 0.2):          # beams
        px, pz = rot(0, d / 2 + 0.08); it.append(P("box", [px, ly, pz], [w + 0.2, 0.35, 0.3], timber, rotY=yaw))
    import random; rr = random.Random(seed)
    for k in range(2):                                        # shoji windows (warm paper, lit from inside) with a lattice
        lx = (-w / 4) + k * (w / 2); px, pz = rot(lx, d / 2 + 0.1); wy = 0.8 + h * 0.62 + 1.2
        it.append(P("box", [px, wy, pz], [2.2, 1.6, 0.12], "#fff2d0", glow=0.55 if lit else 0.0, rotY=yaw))
        for g in (-0.55, 0.0, 0.55):
            qx, qz = rot(lx + g, d / 2 + 0.17); it.append(P("box", [qx, wy, qz], [0.08, 1.6, 0.05], timber, rotY=yaw))
        qx, qz = rot(lx, d / 2 + 0.17); it.append(P("box", [qx, wy, qz], [2.2, 0.08, 0.05], timber, rotY=yaw))
    px, pz = rot(rr.uniform(-1, 1), d / 2 + 0.1)              # doorway with a short noren curtain
    it += [P("box", [px, 0.8 + 1.7, pz], [2.0, 3.4, 0.12], "#2a2018", rotY=yaw),
           P("box", [px, 0.8 + 3.0, pz + 0.02], [2.2, 0.9, 0.1], rr.choice(["#2a3e6a", "#8a2a24", "#3a5a3a"]), rotY=yaw)]
    return it + ROOF(x, 0.8 + h, z, w, d, yaw, roof)
def PAGODA(x, z, tiers=5, s=1.0, body=PAGODA_RED, roof=TILE_GREY, trim="#efe6d6"):
    """a tiered pagoda: stone base, red tiers shrinking upward, wide dark roofs with flared eaves, white trim, a ringed spire"""
    it = [P("box", [x, 0.8 * s, z], [12 * s, 1.6 * s, 12 * s], "#8e887e", tex={"kind": "stone", "tile": 3})]
    y = 1.6 * s
    for k in range(tiers):
        w = (8.0 - k * 1.0) * s; hh = (4.2 - k * 0.35) * s
        it += [P("box", [x, y + hh / 2, z], [w, hh, w], body, tex={"kind": "fabric", "tile": 5, "strength": 0.4}),
               P("box", [x, y + hh * 0.82, z], [w + 0.1, 0.35 * s, w + 0.1], trim)]
        for dx, dz in ((0, 1), (0, -1), (1, 0), (-1, 0)):   # a dark window band on each face
            it.append(P("box", [x + dx * (w / 2 + 0.02), y + hh * 0.45, z + dz * (w / 2 + 0.02)], [1.8 * s if dz else 0.1, 1.3 * s, 0.1 if dz else 1.8 * s], "#2a1a16"))
        ry = y + hh
        rw = w + 4.2 * s
        it += [P("box", [x, ry + 0.25 * s, z], [rw, 0.5 * s, rw], roof, tex={"kind": "strata", "tile": 1.6, "color2": "#2e2e36", "strength": 1.2}),
               P("box", [x, ry + 0.75 * s, z], [rw - 1.6 * s, 0.6 * s, rw - 1.6 * s], roof),
               P("box", [x, ry + 1.2 * s, z], [w - 1.0 * s, 0.4 * s, w - 1.0 * s], "#3a3a44")]
        for dx in (-1, 1):
            for dz in (-1, 1):   # upturned corners
                it.append(P("box", [x + dx * rw / 2, ry + 0.55 * s, z + dz * rw / 2], [0.7 * s, 0.5 * s, 0.7 * s], roof, rotY=45, rotX=dz * 20, rotZ=-dx * 20))
        y = ry + 1.4 * s
    it += [P("cyl", [x, y + 3 * s, z], [0.18 * s, 6 * s], "#c8a040", metal=0.6, rough=0.4)] + \
          [P("cyl", [x, y + (1.2 + k * 0.9) * s, z], [0.5 * s, 0.18 * s], "#c8a040", metal=0.6, rough=0.4) for k in range(5)]
    return it
def MAPLE(x, z, s=1.0, seed=1, colors=("#e0662a", "#d8462a", "#f09a30", "#e8b83a", "#c8381e")):
    """an autumn maple: dark trunk with two branches and a fluffy canopy of overlapping low-poly balls in warm colours"""
    import random; r = random.Random(seed)
    it = [P("cyl", [x, 2.6 * s, z], [0.35 * s, 5.2 * s, 0.5 * s], "#4a3426", tex={"kind": "bark", "tile": 2}),
          P("box", [x + 0.9 * s, 4.8 * s, z], [2.2 * s, 0.3 * s, 0.3 * s], "#4a3426", rotZ=35),
          P("box", [x - 0.8 * s, 5.2 * s, z + 0.2 * s], [2.0 * s, 0.3 * s, 0.3 * s], "#4a3426", rotZ=-40)]
    for k in range(16):
        a = r.uniform(0, math.tau); d = r.uniform(0, 2.6) * s; rad = r.uniform(1.4, 2.4) * s
        it.append(P("ball", [x + math.cos(a) * d, (6.6 + r.uniform(-1.2, 1.8)) * s, z + math.sin(a) * d * 0.8], [rad, rad * 0.85, rad], r.choice(colors), rough=0.85, detail=1, flat=True))
    return it
def BAMBOO(x, z, h=14, r=0.32, lean=0, seed=1, color=BAMBOO_G, leaves=True):
    """one tall bamboo stalk with node rings and leaf tufts near the top"""
    import random; rr = random.Random(seed)
    it = [P("cyl", [x + math.sin(math.radians(lean)) * h / 2, h / 2, z], [r, h, r * 1.08], color, rotZ=-lean, segments=12)]
    for k in range(1, int(h / 1.6)):
        yk = k * 1.6; it.append(P("cyl", [x + math.sin(math.radians(lean)) * yk, yk, z], [r * 1.12, 0.14, r * 1.12], "#5e8a2c", rotZ=-lean, segments=12))
    if leaves:
        for k in range(7):
            ty = h * rr.uniform(0.6, 1.0); a = rr.uniform(0, 360)
            it.append(P("box", [x + math.sin(math.radians(lean)) * ty + math.cos(math.radians(a)) * 0.9, ty, z + math.sin(math.radians(a)) * 0.9],
                        [1.8, 0.05, 0.38], rr.choice(["#6a9a34", "#7eaa3e", "#5a8a2e"]), rotY=a, rotZ=rr.uniform(-25, 10)))
    return it
def BAMBOO_GROVE(x0, x1, z0, z1, n=14, seed=3, h=(11, 17)):
    import random; r = random.Random(seed); it = []
    for k in range(n): it += BAMBOO(r.uniform(x0, x1), r.uniform(z0, z1), r.uniform(*h), r.uniform(0.25, 0.38), r.uniform(-6, 6), seed + k)
    return it
def LANTERNS(x0, x1, y, z, n=6, color="#ffe2a8", rope="#3a2a20", sag=0.8, glow=0.32):
    """a string of glowing paper lanterns hung across a street"""
    it = []; L = x1 - x0
    for k in range(n * 3):
        u0, u1 = k / (n * 3), (k + 1) / (n * 3); xa, xb = x0 + L * u0, x0 + L * u1
        ya, yb = y - sag * 4 * u0 * (1 - u0), y - sag * 4 * u1 * (1 - u1)
        it.append(P("box", [(xa + xb) / 2, (ya + yb) / 2, z], [math.hypot(xb - xa, yb - ya), 0.06, 0.06], rope, rotZ=math.degrees(math.atan2(yb - ya, xb - xa)), noShadow=True))
    for k in range(n):
        u = (k + 0.5) / n; lx = x0 + L * u; ly = y - sag * 4 * u * (1 - u) - 0.9
        it += [P("ball", [lx, ly, z], [0.55, 0.72, 0.55], color, glow=glow, detail=2, noShadow=True),
               P("cyl", [lx, ly + 0.72, z], [0.3, 0.14], "#2a1e18", noShadow=True), P("cyl", [lx, ly - 0.72, z], [0.3, 0.14], "#2a1e18", noShadow=True)]
    return it
def STONE_LANTERN(x, z, s=1.0, lit=True):
    c, t = "#9a958c", {"kind": "stone", "tile": 2}
    return [P("box", [x, 0.3 * s, z], [1.6 * s, 0.6 * s, 1.6 * s], c, tex=t), P("cyl", [x, 1.4 * s, z], [0.32 * s, 1.6 * s], c, tex=t, segments=8),
            P("box", [x, 2.6 * s, z], [1.4 * s, 1.0 * s, 1.4 * s], c, tex=t), P("box", [x, 2.6 * s, z + 0.72 * s], [0.7 * s, 0.6 * s, 0.05], "#ffd890", glow=1.0 if lit else 0, noShadow=True),
            P("cyl", [x, 3.5 * s, z], [0.15 * s, 0.8 * s, 1.3 * s], c, segments=4, rotY=45), P("ball", [x, 4.0 * s, z], [0.22 * s], c)]
def WOOD_FENCE(x0, x1, z, h=2.6, color="#5a4030"):
    n = int(abs(x1 - x0) / 0.55); it = [P("box", [(x0 + x1) / 2, h * 0.75, z], [abs(x1 - x0), 0.22, 0.18], "#3e2c22"), P("box", [(x0 + x1) / 2, h * 0.3, z], [abs(x1 - x0), 0.22, 0.18], "#3e2c22")]
    return it + [P("box", [x0 + (x1 - x0) * k / n, h / 2, z + 0.12], [0.42, h + (0.2 if k % 2 else 0), 0.1], color, tex="wood") for k in range(n + 1)]
def BARREL(x, z, s=1.0, color="#7a5434"):
    return [P("cyl", [x, 1.0 * s, z], [0.85 * s, 2.0 * s, 0.8 * s], color, tex={"kind": "wood", "tile": 1.5}), P("cyl", [x, 0.5 * s, z], [0.86 * s, 0.14 * s], "#2a2a2a", metal=0.5),
            P("cyl", [x, 1.55 * s, z], [0.87 * s, 0.14 * s], "#2a2a2a", metal=0.5)]
def CRATE(x, z, s=1.0, yaw=0): return [P("box", [x, 0.7 * s, z], [1.4 * s, 1.4 * s, 1.4 * s], "#9a7650", tex={"kind": "wood", "tile": 1.5}, rotY=yaw)]
def SWORD_RACK(x, z, yaw=0, n=4):
    r = math.radians(yaw); c, s_ = math.cos(r), math.sin(r); rot = lambda lx: (x + lx * c, z - lx * s_)
    it = [P("box", [*rot(-1.6)[:1], 1.4, rot(-1.6)[1]], [0.3, 2.8, 0.3], TIMBER, rotY=yaw), P("box", [rot(1.6)[0], 1.4, rot(1.6)[1]], [0.3, 2.8, 0.3], TIMBER, rotY=yaw)]
    for k in range(n):
        y = 0.8 + k * 0.55
        it += [P("box", [x, y, z], [3.2, 0.06, 0.18], "#e4eaf0", metal=0.9, rough=0.2, rotY=yaw), P("box", [rot(-1.35)[0], y, rot(-1.35)[1]], [0.9, 0.16, 0.16], "#1c1a1e", rotY=yaw)]
    return it
def FORGE(x, z, yaw=0):
    """a brick furnace with a glowing mouth and a chimney; pair with FLAME + EMBERS vfx at the mouth"""
    t = {"kind": "stone", "tile": 1.4, "color2": "#7a4a38"}
    r = math.radians(yaw); fx, fz = math.sin(r), math.cos(r)
    return [P("box", [x, 2.0, z], [4.5, 4.0, 3.5], "#b0745a", tex=t, rotY=yaw), P("box", [x + fx * 1.76, 1.6, z + fz * 1.76], [1.8, 1.3, 0.1], "#ffb040", glow=2.2, rotY=yaw, noShadow=True),
            P("box", [x, 6.5, z - fz * 0.6], [1.4, 5.0, 1.4], "#6a4a3a", tex=t, rotY=yaw)]
def ANVIL(x, z, yaw=0):
    return [P("cyl", [x, 0.8, z], [0.9, 1.6, 1.0], "#5a4030", tex="bark"), P("box", [x, 1.85, z], [1.8, 0.55, 0.8], "#3a3a42", metal=0.8, rough=0.35, rotY=yaw),
            P("box", [x, 1.45, z], [0.9, 0.5, 0.6], "#33333a", metal=0.8, rough=0.35, rotY=yaw)]
def TARGET_STAND(x, z, w=3.0, yaw=0):
    """the timber stand bamboo targets stand in"""
    return [P("box", [x, 0.25, z], [w, 0.5, 1.2], "#6a4a32", tex="wood", rotY=yaw), P("box", [x, 0.55, z], [w * 0.8, 0.2, 0.9], "#5a3e2a", rotY=yaw)]

def VILLAGE(seed=1, leaves=True, fog=True, avoid=(), night=False):
    """the default plaza: wet stone, a pagoda behind, shops both sides, maples, a bamboo grove, lanterns overhead, leaves and fog.
    Characters stand round (0, 0) facing +Z (the camera). Returns a vfx list."""
    world = (PAGODA(-5, -50, 5, 1.35) + HOUSE(-20, -14, 12, 8, 6, 90, seed=1) + HOUSE(21, -16, 12, 8, 6, -90, roof=TILE_RED, seed=2) + HOUSE(-24, -32, 10, 7, 5.5, 60, roof=TILE_RED, seed=3)
             + HOUSE(18, -36, 12, 8, 6, -20, roof=TILE_RED, seed=4) + HOUSE(-2, -30, 9, 6, 5, 0, roof=TILE_RED, seed=5)
             + MAPLE(-12, -26, 1.2, 1) + MAPLE(10, -24, 1.0, 2) + MAPLE(26, -44, 1.5, 3) + MAPLE(-30, -44, 1.4, 4) + MAPLE(6, -46, 1.1, 5)
             + BAMBOO_GROVE(-17, -11, -6, 2, 10, seed=7) + LANTERNS(-15, 15, 10.5, -10, 7, glow=0.6 if night else 0.32) + LANTERNS(-15, 15, 11, -20, 6, glow=0.6 if night else 0.32)
             + STONE_LANTERN(-8, -12) + STONE_LANTERN(8, -12) + WOOD_FENCE(-30, -14, -22) + BARREL(13, -8) + BARREL(14.4, -7) + CRATE(12.5, -5.5, 1, 20)
             + SWORD_RACK(15, -2, -70))
    v = [{"type": "wetfloor", "area": [-60, -90, 60, 40], "color": "#b6aea2", "color2": "#8c857a", "tile": 7, "wet": 0.24},
         props(world), {"type": "scatter", "area": [-24, -30, 24, 14], "count": 130, "kinds": ["maple"], "size": [0.7, 1.1], "seed": seed, "avoid": [list(a) for a in avoid]}]
    if fog: v.append({"type": "groundfog", "area": [-30, -40, 30, 8], "count": 22, "size": 10, "opacity": 0.1 if night else 0.13, "color": "#8c88b0" if night else "#fff0dc"})
    if night:   # the lantern strings and stone lanterns really light the wet street
        v += [{"type": "lamp", "pos": [lx, 9.2, lz], "color": "#ffb45a", "light": 7, "reach": 20} for lx in (-10, 0, 10) for lz in (-10, -20)]
        v += [{"type": "lamp", "pos": [lx, 2.8, -11.2], "color": "#ffc070", "light": 3, "reach": 9} for lx in (-8, 8)]
    if leaves: v.append({"type": "leaves", "centre": [0, 8, -6], "box": [36, 16, 40], "count": 70, "size": 0.45})
    return v

# ---------------------------------------------------------------- interactions
SLICE_KINDS = {
    "bamboo": dict(shape="cyl", r=0.3, color=BAMBOO_G, inner="#f0e4b8", nodes=4, ringColor="#5e8a2c", chips=10, chipColor="#e8dca8"),
    "log": dict(shape="cyl", r=0.8, color="#7a5636", inner="#e0c08a", tex={"kind": "bark", "tile": 2}, chips=14, chipColor="#d8b880"),
    "carrot": dict(shape="cyl", r=0.35, color="#f08a2a", inner="#ffb860", chips=6, chipColor="#ffb860"),
    "ice": dict(shape="box", size=[1.6, 1.6], color="#cfe8f4", inner="#ffffff", chips=14, chipColor="#e8f6ff"),
    "tofu": dict(shape="box", size=[1.4, 1.4], color="#f4f0e2", inner="#ffffff", chips=6),
    "cheese": dict(shape="box", size=[1.8, 1.4], color="#f4c03a", inner="#ffd860", chips=6),
}
def SLICE(x, z, f, kind="bamboo", h=6.0, cut=None, angle=40, dir=90, mode="clean", hover=3, delay=0, ground=0.0, **kw):
    """a standing object cut at local frame f: the top piece hovers `hover` frames, slides down the cut toward `dir`
    (degrees, 0 = +Z / toward camera, 90 = +X / screen right), tumbles, bounces and lies still; chips fly; the stump wobbles.
    mode="stuck": the blade stops halfway (no separation, shudder + splinters). Stagger several with delay=1,2,3."""
    d = dict(SLICE_KINDS[kind]); d.update(kw)
    return {"type": "slice", "pos": [x, ground, z], "h": h, "cut": cut if cut is not None else h * 0.58, "angle": angle, "dir": dir, "f": f,
            "hover": hover, "delay": delay, "mode": mode, "ground": ground, **d}
def CUT_SOUNDS(f, n=1, land=14, kind="chop"):
    """Foley for SLICE: a chop per piece on the cut frame (+delay) and a thud when the pieces land: sfx=sw["sfx"] + CUT_SOUNDS(24, 3)"""
    return [snd(kind, at=max(0, f + k), gain=-2 - 2 * k) for k in range(n)] + [snd("thud", at=max(0, f + land), gain=-3)]
def HAMMER_SOUNDS(hits): return [snd("clang", at=h, gain=-4) for h in hits]
def DEBRIS(pos, f, n=10, colors=("#8a6a48",), size=(0.1, 0.3), speed=0.3, up=0.35, dir=0, spread=360, metal=0, shape="box"):
    return {"type": "debris", "pos": list(pos), "f": f, "n": n, "colors": list(colors), "size": list(size), "speed": speed, "up": up, "dir": dir, "spread": spread, "metal": metal, "shape": shape}
def SPARKS(pos, f, n=30, life=9):
    """yellow spark burst (anvil hits, steel on steel): glowing bits that fly, bloom and burn out in about `life` frames"""
    return {"type": "debris", "pos": list(pos), "f": f, "n": n, "colors": ["#ffd060", "#ffb030", "#fff0a0"], "size": [0.08, 0.16], "speed": 0.5, "up": 0.45,
            "glow": 3.5, "life": life}
def SLASH(center, radius, a0, a1, f, ax=(1, 0, 0), ay=(0, 1, 0), width=1.1, sweep=2, fade=5, color="#ffffff"):
    """the curved white blade ribbon. The arc lies in the plane spanned by ax (angle 0) and ay (angle 90), round `center`."""
    return {"type": "slash", "center": list(center), "radius": radius, "a0": a0, "a1": a1, "f": f, "ax": list(ax), "ay": list(ay), "width": width, "sweep": sweep, "fade": fade, "color": color}
HIT = lambda f, amp=0.6: [{"f0": f, "f1": f + 3, "ampDeg": [amp, amp * 0.7], "mode": "alt", "decay": 0.55}]   # 2-3 frame micro-shake on every strike
def SWING(x, z, yaw, f, kind="down", tilt=18, radius=5.4, width=1.3, side_tilt=22):
    """a sword strike landing on local frame f by an actor at (x, z) facing yaw, holding prop="katana":
    returns {"clips", "vfx" (the slash ribbon lined up with the blade), "sfx", "shake", "blur"}. Use: KIT(..., prop="katana", clips=sw["clips"])."""
    r = math.radians(yaw); fwd = (math.sin(r), 0, math.cos(r)); right = (-math.cos(r), 0, math.sin(r))
    sh = (x + right[0] * 1.0 + fwd[0] * 1.0, 3.3, z + right[2] * 1.0 + fwd[2] * 1.0)   # the right shoulder mid-lunge
    if kind == "down":
        t = math.radians(tilt); ay = (right[0] * math.sin(t), math.cos(t), right[2] * math.sin(t))   # tilted: a diagonal cut
        slash = SLASH(sh, radius, 175, 25, f - 1, ax=fwd, ay=ay, width=width)
        clip = "slashDown"
    else:
        t = math.radians(side_tilt)   # tilted so the camera sees a crescent, not an edge-on line: high on his right, low on his left
        ax = (right[0] * math.cos(t), math.sin(t), right[2] * math.cos(t))
        slash = SLASH((sh[0], sh[1] - 0.3, sh[2]), radius, -20, 200, f - 1, ax=ax, ay=fwd, width=width)
        clip = "slashSide"
    return {"clips": [AT(clip, f - 4)], "vfx": [slash], "sfx": [snd("whoosh_quick", at=max(0, f - 3)), snd("shing", at=max(0, f), gain=-3)],
            "shake": HIT(f), "blur": [[f - 1, f + 2]]}
def ARROW(p0, p1, color="#e8302a", f=0, w=0.28, head=0.8):
    """a diagram force arrow in the world (red = what fails, green = what works). Pops in at local frame f."""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3)); L = math.sqrt(dx * dx + dy * dy + dz * dz)
    rz = math.degrees(math.asin(dy / L)); ry = math.degrees(math.atan2(-dz, dx)); shaft = L - head
    mid = [p0[0] + dx / L * shaft / 2, p0[1] + dy / L * shaft / 2, p0[2] + dz / L * shaft / 2]
    tip = [p0[0] + dx / L * (shaft + head / 2), p0[1] + dy / L * (shaft + head / 2), p0[2] + dz / L * (shaft + head / 2)]
    return [P("box", mid, [shaft, w, w], color, glow=0.6, rotY=ry, rotZ=rz, pop=f, noShadow=True),
            P("cyl", tip, [0.0, head, w * 2.4], color, glow=0.6, rotY=ry, rotZ=rz - 90, pop=f + 2, noShadow=True)]
def SLOWMO(f0, f1, rate=0.3):
    """slow motion between real local frames f0 and f1 (voice keeps running): S(..., speed=SLOWMO(10, 40))"""
    return [[f0, rate], [f1, 1.0]]
def REAL(s, f0, f1, rate=0.3):
    """the real (sound/caption) frame at which shot-time frame s happens inside SLOWMO(f0, f1, rate): sfx 'at' values are real frames"""
    if s <= f0: return s
    e = f0 + (f1 - f0) * rate                      # shot time reached when the slow motion ends
    return round(f0 + (s - f0) / rate) if s <= e else round(f1 + (s - e))
def DUTCH(camera, deg=8):
    camera["roll"] = deg; return camera
def whip_to(camera, f, frm, to_target, frames=2):
    """append a whip-pan: hold, then swing to look at to_target in `frames` frames from local frame f"""
    k = camera["keys"]; last = k[-1]
    k.append({"f": f, "pos": list(last["pos"]), "target": list(last["target"]), "ease": "linear"})
    k.append({"f": f + frames, "pos": list(frm), "target": list(to_target), "ease": "easeOutQuad"})
    return camera


# ================================================================ NIGHT + FIREWORKS (2026-12-20, "Every firework color is a burning metal")
# Blue hour over the village: deep blue sky with the last orange at the horizon, lanterns lighting the wet street, fireworks
# lighting everything in their colour. VILLAGE(night=True) + scene "villageNight".
DUSK_SKY = {"top": "#0e1844", "horizon": "#d8724e", "gradientHeight": 0.34, "haze": "#6a4a6e", "hazeHeight": 0.05, "cloudLight": "#9a7090",
            "cloudDark": "#262044", "cloudCover": 0.2, "cloudScale": 1.3, "cloudSeed": 7}
VILLAGE_DUSK = {"sky": DUSK_SKY, "fog": {"color": "#2c2a4a", "density": 0.0032},
                "lights": {"hemi": {"sky": "#7a8ad0", "ground": "#3a2a32", "intensity": 1.3},
                           "key": {"color": "#ffa888", "intensity": 1.1, "from": [-0.55, 0.22, -0.8], "shadow": True}},
                "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.45, "radius": 0.8, "threshold": 0.85}, "ao": {"radius": 1.5, "intensity": 1},
                         "grade": {"saturation": 1.18, "contrast": 1.08, "lift": [0.0, 0.0, 0.025], "gain": [1.02, 1.0, 1.02], "gamma": 1, "vignette": 0.2}}}
SCENES["villageNight"] = dict(SCENES["village"], lookOverrides=VILLAGE_DUSK)
METAL = {"red": ["#ff2a1a", "#ff5034"], "green": ["#2aff4a", "#7aff5a"], "blue": ["#2a4cff", "#4a74ff"], "gold": ["#ffc040", "#ffe080"],
         "white": ["#fff4e0"], "purple": ["#b040ff", "#ff40c0"], "mix": ["#ff2a1a", "#2aff4a", "#2a4cff", "#ffc040"]}
def FIREWORK(pos, f, color="red", n=110, speed=1.1, drag=0.07, life=42, size=0.32, launch=None, rise=22, white=None, light=120, trail=7, flash=1.0):
    """one firework: optional launch from `launch` (x, y, z) climbing for `rise` frames, bursting at `pos` on local frame f.
    color = a METAL key or a list of hex colours; white = frames after the burst when it washes out to white (overheated copper)"""
    d = {"type": "firework", "pos": list(pos), "f": f, "colors": METAL.get(color, color) if isinstance(color, str) else list(color),
         "n": n, "speed": speed, "drag": drag, "life": life, "size": size, "light": light, "trail": trail, "flash": flash}
    if launch: d.update({"from": list(launch), "rise": rise})
    if white is not None: d["white"] = white
    return d
def FIREWORK_SOUNDS(f, launch=False, rise=22, gain=0):
    """boom on the burst (+ crackle as the stars burn out), and the launch thump/whistle when it was fired from the ground"""
    out = [snd("boom", at=max(0, f), gain=-3 + gain), snd("crackle", at=max(0, f + 8), gain=-8 + gain)]
    if launch: out.append(snd("launch", at=max(0, f - rise), gain=-4 + gain))
    return out
def PUFF(x, y, z, f, n=8, color="#8a8494", size=0.9, spread=2.2, rise=2.5, frames=18):
    """a quick smoke puff (mortar mouth, a landing): boxes that grow, drift up and vanish"""
    import random; r = random.Random(int(x * 7 + z * 13 + f)); it = []
    for k in range(n):
        a = k / n * math.tau + r.uniform(-0.3, 0.3); sz = size * r.uniform(0.7, 1.2)
        it.append(P("ball", [x, y, z], [sz, sz * 0.8, sz], color, opacity=0.5, noShadow=True, show=[f, f + frames], detail=1,
                    anim={"f0": f, "f1": f + frames, "ease": "easeOutQuad", "from": {"pos": [0, 0, 0], "scale": [0.3, 0.3, 0.3]},
                          "to": {"pos": [math.cos(a) * spread, rise * r.uniform(0.6, 1.2), math.sin(a) * spread], "scale": [1.6, 1.4, 1.6]}}))
    return it
def SPRAY(x, y, z, f, n=26, color="#d6ecf8", spread=2.4, rise=2.6, frames=16, seed=0):
    """a splash of thrown water (premium): many small bright drops flung up and out, not balls of mist"""
    import random; r = random.Random(int(x * 7 + z * 13 + f) + seed); it = []
    for k in range(n):
        a, d, sz = r.uniform(0, math.tau), spread * math.sqrt(r.uniform(0.02, 1)), 0.03 + 0.1 * r.random() ** 2
        it.append(P("ball", [x, y, z], [sz, sz * 1.5, sz], color, rough=0.08, opacity=0.6, noShadow=True, soft=True, show=[f, f + round(frames * r.uniform(0.6, 1))], detail=1,
                    anim={"f0": f, "f1": f + frames, "ease": "easeOutQuad", "from": {"pos": [0, 0, 0]}, "to": {"pos": [round(math.cos(a) * d, 2), round(rise * r.uniform(0.3, 1.2), 2), round(math.sin(a) * d, 2)]}}))
    return it
def SCRAPS(x, y, z, f, n=22, color="#ecdcb4", spread=2.2, rise=2.4, frames=26, seed=0):
    """a page torn to scraps (premium): curling bits of parchment that fly up, tumble and go, a few with a glowing burnt edge"""
    import random; r = random.Random(int(x * 7 + z * 13 + f) + seed); it = []
    for k in range(n):
        a, d, w = r.uniform(0, math.tau), spread * math.sqrt(r.uniform(0.05, 1)), r.uniform(0.1, 0.34); hot = k % 5 == 0
        it.append(P("box", [x + r.uniform(-0.6, 0.6), y, z + r.uniform(-0.3, 0.3)], [w, 0.02, w * r.uniform(0.6, 1.3)], "#ff8a30" if hot else color, glow=1.2 if hot else 0, rotX=r.uniform(-80, 80), rotY=r.uniform(0, 180), rotZ=r.uniform(-80, 80), spin=r.uniform(-9, 9),
                    soft=True, noShadow=True, noCollide=True, show=[f, f + round(frames * r.uniform(0.6, 1))],
                    anim={"f0": f, "f1": f + frames, "ease": "easeOutQuad", "from": {"pos": [0, 0, 0]}, "to": {"pos": [round(math.cos(a) * d, 2), round(rise * r.uniform(0.3, 1.2), 2), round(math.sin(a) * d, 2)]}}))
    return it
def MORTAR(x, z, tilt=0):
    """a firework mortar: a dark tube in a wooden crate, mouth at y ~2.3"""
    return [P("box", [x, 0.6, z], [1.8, 1.2, 1.8], "#7a5434", tex={"kind": "wood", "tile": 1.5}), P("cyl", [x, 1.45, z], [0.55, 1.9, 0.6], "#2a2a30", rough=0.6, rotZ=tilt),
            P("cyl", [x, 2.38, z], [0.62, 0.12, 0.62], "#45454c")]
def SHELL_CUTAWAY(x, y, z, f_open, r=1.8, colors=("#ff2a1a", "#2aff4a", "#2a4cff"), paper="#c8a070", seed=4):
    """a firework shell that splits in two at local frame f_open (halves slide left/right) and shows what's inside:
    a black gunpowder core surrounded by coloured star pellets. The stars glow a little so they read as 'stars'."""
    import random; rr = random.Random(seed); it = []
    mk = lambda rz, dx: P("hemi", [x, y, z], [r, r, r], paper, rotZ=rz, double=True, tex="fabric", rough=0.9,
                          anim={"f0": f_open, "f1": f_open + 8, "ease": "backOut", "from": {"pos": [0, 0, 0]}, "to": {"pos": [dx, 0, 0]}})
    it += [mk(-90, r * 1.25), mk(90, -r * 1.25)]
    it.append(P("ball", [x, y, z], [r * 0.38], "#1a1a1e", rough=0.8, detail=2))          # the gunpowder core
    for k in range(26):                                                                   # star pellets packed round it
        u, v = rr.uniform(-1, 1), rr.uniform(0, math.tau); rad = r * rr.uniform(0.6, 0.82); w = math.sqrt(1 - u * u)
        it.append(P("ball", [x + rad * w * math.cos(v) * 0.55, y + rad * u, z + rad * w * math.sin(v)], [r * 0.15], colors[k % len(colors)], glow=0.5, detail=1))
    return it
def ATOM(x, y, z, f_up, f_down, color="#ff2a1a", r1=1.7, r2=2.9):
    """the light-emission diagram: a nucleus, two orbit rings (facing the camera at +Z), one electron that jumps to the outer
    ring at f_up (heat) and falls back at f_down, where it throws out a burst of `color` light. Returns (props, vfx)."""
    it = []
    for k, (dx, dy, dz) in enumerate([(0, 0, 0), (0.42, 0.1, 0.1), (-0.38, 0.18, 0), (0.05, -0.4, 0.1), (0.1, 0.42, -0.1), (-0.3, -0.3, 0.15), (0.35, -0.25, -0.1)]):
        it.append(P("ball", [x + dx, y + dy, z + dz], [0.36], "#e8503a" if k % 2 == 0 else "#a8a8b8", detail=2, rough=0.5))
    for rad in (r1, r2):
        for k in range(44):
            a = k / 44 * math.tau
            it.append(P("box", [x + rad * math.cos(a), y + rad * math.sin(a), z], [rad * math.tau / 44 * 0.7, 0.07, 0.07], "#8ab8ff", glow=0.9, rotZ=math.degrees(a) + 90, noShadow=True))
    e = dict(glow=2.2, detail=2, noShadow=True)
    it.append(P("ball", [x, y + r1, z], [0.3], "#7ad8ff", show=[-999, f_down], anim={"f0": f_up, "f1": f_up + 5, "ease": "backOut", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, r2 - r1, 0]}}, **e))
    it.append(P("ball", [x, y + r1, z], [0.3], "#7ad8ff", show=[f_down, 9999], anim={"f0": f_down, "f1": f_down + 3, "ease": "easeInQuad", "from": {"pos": [0, r2 - r1, 0]}, "to": {"pos": [0, 0, 0]}}, **e))
    it += ARROW([x + 0.9, y + r1 + 0.1, z + 0.3], [x + 0.9, y + r2 + 0.1, z + 0.3], "#3ad05a", f=f_up, w=0.16, head=0.5)
    fx = [FIREWORK([x, y + r1, z], f_down + 2, [color], n=36, speed=0.45, drag=0.09, life=16, size=0.14, light=25, trail=5, flash=0.5)]
    return it, fx

# ================================================================ WORLDS (owner 2026-12-20: "dont reuse the same background or arena
# for every video"). Ready-made sets in the cinematic style, each with its own scene (light) and sky-dive landscape theme:
#   world fn        scene       SKYFALL(world=...)           what it is
#   VILLAGE()       village     "japan"                      Japanese village plaza (RETIRED: used by katana + fireworks)
#   HARBOR()        harbor      "beach" + sea=-60            stone quay, boats, pier, lighthouse, colourful houses, golden sea
#   SNOWTOWN()      snowtown    "snow"                       alpine village: log cabins, snowy pines, mountains, falling snow
#   DESERT()        desert      "desert"                     oasis market town: adobe houses, palms, spice stalls, dunes
#   HAN_PALACE()    han         "han"                        Han-dynasty palace court: great hall, galleries, bronze tripods, banners
# Characters stand round (0, 0) facing +Z (camera at +Z); the background is toward -Z. Each fn returns a vfx list; pass
# avoid=[(x, z, r), ...] to keep the scatter off the actors' feet. night=True lights the lamps (pair with a night look).
def BACKDROP(items):
    """props behind the camera (z > 45) for reverse angles; S() hides them while a sky-dive landscape shows (they'd sit on the town)"""
    for it in items: it["backdrop"] = True
    return items
def _rot(x, z, yaw):
    r = math.radians(yaw); c, s_ = math.cos(r), math.sin(r)
    return lambda lx, lz: (x + lx * c + lz * s_, z - lx * s_ + lz * c)
def GABLE(x, y, z, w, d, yaw=0, color=TILE_RED, wall=None, over=1.0, tex=None, fascia="#3e2c22"):
    """a 45-degree gable roof whose ends are closed (a wall-coloured diamond under it), ridge along local x"""
    rot = _rot(x, z, yaw); half = d / 2 + over; L = half * math.sqrt(2)
    t = tex if tex is not None else {"kind": "strata", "tile": 1.4, "color2": "#7a2e22", "strength": 1.3}
    it = []
    for sgn in (-1, 1):
        px, pz = rot(0, sgn * half / 2)
        it.append(P("box", [px, y + half / 2, pz], [w + 2 * over, 0.4, L], color, tex=t, rotY=yaw, rotX=sgn * 45, order="YXZ"))
        ex, ez = rot(0, sgn * (half - 0.2))
        it.append(P("box", [ex, y + 0.12, ez], [w + 2 * over + 0.1, 0.3, 0.3], fascia, rotY=yaw))
    if wall: it.append(P("box", [x, y, z], [w - 0.05, d / math.sqrt(2), d / math.sqrt(2)], wall, tex={"kind": "grit", "tile": 4}, rotY=yaw, rotX=45, order="YXZ"))
    rx, rz = rot(0, 0); it.append(P("box", [rx, y + half + 0.15, rz], [w + 2 * over + 0.2, 0.35, 0.5], fascia if color != "#f4f8fc" else "#e8eef4", rotY=yaw))
    return it
def LAMP_POST(x, z, lit=False, h=5.5, color="#2a2a30", glass="#ffe2a8"):
    return [P("cyl", [x, 0.3, z], [0.45, 0.6], color), P("cyl", [x, h / 2, z], [0.13, h, 0.16], color, metal=0.5, rough=0.5),
            P("box", [x, h + 0.45, z], [0.75, 0.9, 0.75], glass, glow=1.6 if lit else 0.25, noShadow=True), P("cyl", [x, h + 1.05, z], [0.0, 0.45, 0.6], color, segments=4, rotY=45)]

# ---------------------------------------------------------------- HARBOR: a fishing harbour at golden hour
HARBOR_WALLS = ("#f2d49a", "#e8a68a", "#a8cce0", "#f4ece0", "#c8dca8", "#e8c0c8")
def TOWNHOUSE(x, z, w=8, d=7, h=7.5, yaw=0, wall="#f2d49a", roof=TILE_RED, shutter="#3a7a9a", lit=False, seed=1, awning=None):
    """a 2-storey harbour house: stone plinth, plaster walls, white-framed windows with coloured shutters, a door, a tile gable roof"""
    rot = _rot(x, z, yaw); import random; rr = random.Random(seed)
    it = [P("box", [x, 0.35, z], [w + 0.4, 0.7, d + 0.4], "#8e8880", tex={"kind": "stone", "tile": 2.5}, rotY=yaw),
          P("box", [x, 0.7 + h / 2, z], [w, h, d], wall, tex={"kind": "grit", "tile": 4, "strength": 1.2}, rotY=yaw)]
    n = max(2, int(w / 3.0)); door_k = rr.randrange(n)
    for fl in range(2):
        wy = 0.7 + (h / 2) * fl + h * 0.27
        for k in range(n):
            lx = -w / 2 + (k + 0.5) * w / n
            if fl == 0 and k == door_k:                                   # the door (with a step and a lamp over it)
                px, pz = rot(lx, d / 2 + 0.06)
                it += [P("box", [px, 0.7 + 1.5, pz], [1.6, 3.0, 0.12], "#5a3a28", tex="wood", rotY=yaw),
                       P("box", [px, 0.7 + 3.2, pz], [1.9, 0.25, 0.2], "#f4f2ec", rotY=yaw)]
                sx, sz = rot(lx, d / 2 + 0.5); it.append(P("box", [sx, 0.75, sz], [2.0, 0.3, 0.8], "#9a948a", tex="stone", rotY=yaw))
                continue
            px, pz = rot(lx, d / 2 + 0.06); gx, gz = rot(lx, d / 2 + 0.1)
            it += [P("box", [px, wy, pz], [1.5, 1.9, 0.1], "#f4f2ec", rotY=yaw),
                   P("box", [gx, wy, gz], [1.15, 1.55, 0.06], "#ffd890" if lit else "#3a4a5a", glow=0.9 if lit else 0.0, rough=0.25, rotY=yaw)]
            for sg in (-1, 1):
                qx, qz = rot(lx + sg * 1.05, d / 2 + 0.1); it.append(P("box", [qx, wy, qz], [0.55, 1.9, 0.08], shutter, tex="wood", rotY=yaw))
            if fl == 1 and rr.random() < 0.5:                             # a flower box under some upper windows
                qx, qz = rot(lx, d / 2 + 0.35); it += [P("box", [qx, wy - 1.1, qz], [1.6, 0.35, 0.5], "#7a4a30", rotY=yaw),
                                                       P("ball", [qx, wy - 0.85, qz], [0.75, 0.3, 0.25], rr.choice(["#e84a5a", "#f0a030", "#e85ab0"]), rotY=yaw, flat=True)]
    if awning:                                                            # a striped shop awning over the ground floor
        for k in range(6):
            lx = -w / 2 + 0.6 + (k + 0.5) * (w - 1.2) / 6; px, pz = rot(lx, d / 2 + 0.9)
            it.append(P("box", [px, 0.7 + h * 0.47, pz], [(w - 1.2) / 6, 0.08, 1.8], awning if k % 2 == 0 else "#f4f2ec", rotY=yaw, rotX=18, order="YXZ"))
    return it + GABLE(x, 0.7 + h, z, w, d, yaw, roof, wall)
def BOAT(x, z, yaw=0, hull="#2a5a8a", s=1.0, seed=1, mast=True):
    """a small fishing boat: pointed hull with a white stripe, a deck, a little wheelhouse, a mast; sits in the water at y 0"""
    rot = _rot(x, z, yaw); import random; rr = random.Random(seed)
    L, W_, H = 9 * s, 3.2 * s, 1.5 * s
    bx, bz = rot(0, L / 2 - W_ / 2 * 0.2)
    it = [P("box", [x, H / 2 - 0.3 * s, z], [W_, H, L - W_ * 0.7], hull, tex={"kind": "wood", "tile": 1.5}, rotY=yaw),
          P("box", [bx, H / 2 - 0.3 * s, bz], [W_ / math.sqrt(2), H, W_ / math.sqrt(2)], hull, tex={"kind": "wood", "tile": 1.5}, rotY=yaw + 45),
          P("box", [x, H - 0.45 * s, z], [W_ + 0.08, 0.25 * s, L - W_ * 0.7 + 0.08], "#f4f2ec", rotY=yaw),
          P("box", [x, H - 0.3 * s, z], [W_ - 0.4, 0.1, L - W_ * 0.9], "#a87a50", tex="wood", rotY=yaw)]
    cx_, cz_ = rot(0, -L * 0.18)
    it += [P("box", [cx_, H + 0.7 * s, cz_], [W_ * 0.7, 1.6 * s, 2.4 * s], "#f4f2ec", rotY=yaw),
           P("box", [cx_, H + 1.6 * s, cz_], [W_ * 0.8, 0.2 * s, 2.7 * s], rr.choice(["#c8382a", "#2a5a8a", "#3a3a40"]), rotY=yaw)]
    wx, wz = rot(0, -L * 0.18 + 1.22 * s); it.append(P("box", [wx, H + 1.0 * s, wz], [W_ * 0.55, 0.6 * s, 0.05], "#3a4a5a", rough=0.2, rotY=yaw))
    if mast:
        mx, mz = rot(0, L * 0.12)
        it += [P("cyl", [mx, H + 3.2 * s, mz], [0.1 * s, 6.4 * s], "#e8e4dc"), P("box", [mx, H + 5.6 * s, mz], [0.08, 0.08, 2.6 * s], "#e8e4dc", rotY=yaw)]
    for k in range(3):                                                    # fenders on the side
        fx_, fz_ = rot(W_ / 2 + 0.15, -L * 0.25 + k * L * 0.22); it.append(P("cyl", [fx_, H * 0.5, fz_], [0.22 * s, 0.7 * s], "#e8e4dc"))
    return it
def PIER(x, z0, z1, w=4.0, y=0.9):
    """a wooden pier on posts running from the quay (z0) out over the water (z1 < z0), bollards and a rail on one side"""
    L = z0 - z1; zc = (z0 + z1) / 2
    it = [P("box", [x, y, zc], [w, 0.3, L], "#9a7650", tex={"kind": "wood", "tile": 1.2}),
          P("box", [x - w / 2 + 0.1, y + 1.0, zc], [0.15, 0.15, L], "#6a4a32")]
    for k in range(int(L / 3.0) + 1):
        pz = z0 - k * 3.0
        for sx in (-1, 1): it.append(P("cyl", [x + sx * (w / 2 - 0.2), (y + 0.2) / 2 - 0.4, pz], [0.28, y + 1.2], "#4a3a2c", tex="bark"))
        it.append(P("box", [x - w / 2 + 0.1, y + 0.55, pz], [0.18, 1.0, 0.18], "#6a4a32"))
    for k in range(3): it += [P("cyl", [x + w / 2 - 0.5, y + 0.5, z0 - 4 - k * L / 3], [0.3, 0.7], "#2a2a30", metal=0.4)]
    return it
def LIGHTHOUSE(x, z, s=1.0, lit=False):
    """a red-and-white striped lighthouse on a heap of rocks, with a glass lantern room"""
    import random; rr = random.Random(5); it = []
    for k in range(14):
        a = rr.uniform(0, math.tau); d = rr.uniform(0, 7) * s; rad = rr.uniform(2.2, 4.4) * s
        it.append(P("ball", [x + math.cos(a) * d, rad * 0.35, z + math.sin(a) * d], [rad, rad * 0.7, rad], rr.choice(["#6a6862", "#7a7670", "#5a5852"]), flat=True, detail=0))
    y = 2.0 * s
    for k in range(6):
        r0, r1 = (3.0 - k * 0.28) * s, (3.0 - (k + 1) * 0.28) * s
        it.append(P("cyl", [x, y + 2.0 * s, z], [r1, 4.0 * s, r0], "#c8302a" if k % 2 == 0 else "#f4f2ec", rough=0.6))
        y += 4.0 * s
    it += [P("cyl", [x, y + 0.2 * s, z], [2.3 * s, 0.4 * s], "#2a2a30"), P("cyl", [x, y + 1.6 * s, z], [1.4 * s, 2.4 * s], "#ffe8b0", glow=2.0 if lit else 0.5, rough=0.2),
           P("cyl", [x, y + 3.4 * s, z], [0.0, 1.6 * s, 1.8 * s], "#c8302a", segments=12), P("ball", [x, y + 4.3 * s, z], [0.3 * s], "#2a2a30")]
    return it
def NETS(x, z, yaw=0, color="#4a6a5a"):
    """a heap of fishing net with floats, and a rope coil"""
    return [P("ball", [x, 0.3, z], [1.4, 0.45, 1.0], color, tex="fabric", rough=1, flat=True, rotY=yaw),
            P("ball", [x + 0.6, 0.6, z + 0.3], [0.2], "#f0a030"), P("ball", [x - 0.5, 0.55, z - 0.2], [0.2], "#f0a030"), P("ball", [x + 0.1, 0.7, z + 0.5], [0.2], "#e84a3a"),
            P("cyl", [x + 2.0, 0.15, z + 0.4], [0.7, 0.3], "#c8a878", tex="fabric"), P("cyl", [x + 2.0, 0.32, z + 0.4], [0.3, 0.06], "#8a7050")]
def FISH_CRATE(x, z, yaw=0, fish="#a8b8c8"):
    return [P("box", [x, 0.35, z], [1.6, 0.7, 1.0], "#5a8ab0", rotY=yaw), P("box", [x, 0.66, z], [1.45, 0.1, 0.85], "#d8e8f0", rough=0.3, rotY=yaw)] + \
           [P("ball", [x + (k - 1) * 0.42, 0.74, z], [0.55, 0.13, 0.17], fish, metal=0.4, rough=0.3, rotY=yaw + 15 * (k - 1)) for k in range(3)]
def BOLLARD(x, z): return [P("cyl", [x, 0.5, z], [0.38, 1.0, 0.45], "#2a2a30", metal=0.4, rough=0.5), P("cyl", [x, 1.05, z], [0.55, 0.18], "#2a2a30", metal=0.4)]
HARBOR_SKY = {"top": "#4a7ccc", "horizon": "#ffd2a0", "gradientHeight": 0.4, "haze": "#ffdcb4", "hazeHeight": 0.08, "cloudLight": "#fff2e0",
              "cloudDark": "#e0aa94", "cloudCover": 0.3, "cloudScale": 1.4, "cloudSeed": 11}
HARBOR_LOOK = {"sky": HARBOR_SKY, "fog": {"color": "#f0d8c0", "density": 0.0024},
               "lights": {"hemi": {"sky": "#ffeedc", "ground": "#8a7a6a", "intensity": 1.8},
                          "key": {"color": "#ffc888", "intensity": 3.3, "from": [-0.45, 0.4, -0.8], "shadow": True}},
               "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.26, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1},
                        "grade": {"saturation": 1.12, "contrast": 1.06, "lift": [0.0, 0.006, 0.02], "gain": [1.03, 1.0, 0.96], "gamma": 1, "vignette": 0.14}}}
SCENES["harbor"] = dict(set="nightField", setParams={"ground": {"dark": "#8a847a", "light": "#a49e94", "straw": "#8a847a", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                        look="DAY_SUN", lookOverrides=HARBOR_LOOK, shadow={"focus": [0, 0, -10], "extent": 48})
HARBOR_EDGE = -18     # the quay edge (z); the sea starts here
def HARBOR(seed=1, avoid=(), night=False, mist=True):
    """a fishing harbour: stone quay (the stage) ending at z -18, the sea behind with moored boats, a pier on the right, a lighthouse
    on rocks far left, colourful houses down both sides, a hilly far shore with a village. Golden sun from over the sea (rim light)."""
    E = HARBOR_EDGE; rr = __import__("random").Random(seed)
    world = []
    for k, (hx, hz, w, yaw) in enumerate([(-22, 6, 8, 90), (-23, -5.2, 9, 90), (-22, 17, 8, 90), (22, 4, 9, -90), (23, -7.4, 8, -90), (22, 15.6, 8, -90)]):
        world += TOWNHOUSE(hx, hz, w, 7, rr.uniform(6.8, 8.2), yaw, HARBOR_WALLS[k % len(HARBOR_WALLS)], TILE_RED if k % 3 else "#8a4a3a",
                           rr.choice(["#3a7a9a", "#2a5a3a", "#8a3a2a", "#3a4a7a"]), lit=night, seed=seed + k, awning=["#c8382a", "#2a6a9a", None][k % 3])
    world += [P("box", [0, 0.3, E + 0.6], [120, 0.6, 1.2], "#9a948a", tex={"kind": "stone", "tile": 2})]          # the quay edge
    for bx in range(-40, 41, 9): world += BOLLARD(bx + 2.5, E + 1.6)
    world += PIER(14, E, E - 34) + BOAT(4, E - 9, 80, "#2a5a8a", 1.0, 1) + BOAT(-12, E - 11, 100, "#c8402a", 1.1, 2) + BOAT(21, E - 20, 0, "#2a6a4a", 0.9, 3) + \
             BOAT(-26, E - 26, 60, "#e8e0d0", 1.0, 4) + BOAT(32, E - 40, 120, "#3a3a44", 1.2, 5, mast=False)
    world += LIGHTHOUSE(-46, E - 70, 1.3, lit=night)
    for hx, hz, r_, h_ in [(-120, -260, 90, 34), (-20, -300, 120, 46), (110, -270, 100, 38), (200, -320, 110, 30), (-220, -300, 120, 40)]:   # the far shore
        world.append(P("hemi", [hx, 0, hz], [r_, h_, r_ * 0.5], rr.choice(["#6a8a48", "#7a9a52", "#5e7e44"]), flat=True))
    for k in range(18):
        hx, hz = rr.uniform(-140, 140), -236 - rr.uniform(0, 14)
        world += [P("box", [hx, 3, hz], [6, 6, 5], rr.choice(HARBOR_WALLS)), P("box", [hx, 6.6, hz], [6.6, 1.2, 5.6], rr.choice([TILE_RED, "#8a4a3a"]))]
    world += NETS(-9, E + 4, 20) + FISH_CRATE(6, E + 3.6, 10) + FISH_CRATE(8.3, E + 3.2, -12, "#c8a8a0") + CRATE(-15, E + 3, 1, ry=15) + CRATE(-14.6, E + 3.4, 0.8, y=1.0, ry=40) + \
             BARREL(-16.5, E + 5) + BARREL(16.5, E + 5.5) + BARREL(18.8, E + 4.4, 0.9, "#5a7a9a")
    for lx in (-12, 12): world += LAMP_POST(lx, E + 3, lit=night)
    back = []                                                                     # the row behind the camera (reverse angles)
    for k, hx in enumerate((-15, -5, 5, 15)):
        back += TOWNHOUSE(hx, 54, 9.5, 7, rr.uniform(7, 9), 180, HARBOR_WALLS[(k + 2) % len(HARBOR_WALLS)], TILE_RED, "#3a7a9a", lit=night, seed=seed + 10 + k)
    back += [P("hemi", [hx, 0, 190], [r_, h_, r_ * 0.5], "#6a8a48", flat=True) for hx, r_, h_ in ((-80, 110, 50), (60, 130, 60))]
    world += BACKDROP(back)
    world += [P("ball", [8.5, 0.45, E - 6], [0.45], "#e84a3a"), P("ball", [-5, 0.45, E - 14], [0.45], "#f4f2ec"), P("ball", [-18, 0.45, E - 7], [0.45], "#f0a030")]   # buoys
    v = [{"type": "wetfloor", "kind": "flag", "area": [-60, E, 60, 40], "color": "#aaa298", "color2": "#857e74", "tile": 6, "wet": 0.18},
         {**SEA(E), "glint": "#fff0d0", "glintGain": 1.4, "deep": "#2a6a8a", "light": "#5aa0b8", "line": "#e8f4f8", "lineAmount": 0.45},
         props(world),
         {"type": "scatter", "area": [-20, E + 2, 20, 16], "count": 90, "kinds": ["pebble", "shell", "plank"], "size": [0.25, 0.6], "seed": seed,
          "colors": ["#8a847a", "#c8bca8", "#7a6a58"], "avoid": [list(a) for a in avoid]}]
    if mist: v.append({"type": "groundfog", "area": [-60, E - 80, 60, E - 6], "count": 16, "size": 14, "opacity": 0.09, "color": "#fff0dc", "y": 0.4})
    if night: v += [{"type": "lamp", "pos": [lx, 5.9, E + 3], "color": "#ffc070", "light": 6, "reach": 18} for lx in (-12, 12)]
    return v

# ---------------------------------------------------------------- SNOWTOWN: an alpine village on a bright cold morning
SNOW, SNOW2, LOG = "#f4f8fc", "#d8e2ec", "#8a5a3a"
def LOG_CABIN(x, z, w=9, d=7, h=4.6, yaw=0, lit=True, seed=1, chimney=True):
    """a log cabin: stone plinth, log walls (round logs on the front and sides), glowing windows with snowy sills, a door,
    a steep snow-covered roof with icicles, a stone chimney. Returns (props, chimney_top) - put STEAM at chimney_top."""
    rot = _rot(x, z, yaw); import random; rr = random.Random(seed)
    it = [P("box", [x, 0.4, z], [w + 0.5, 0.8, d + 0.5], "#7a7672", tex={"kind": "stone", "tile": 2}, rotY=yaw),
          P("box", [x, 0.8 + h / 2, z], [w, h, d], LOG, tex={"kind": "wood", "tile": 2}, rotY=yaw)]
    for k in range(int(h / 0.62)):                                        # logs: front face + both sides
        y = 1.1 + k * 0.62; c = rr.choice(["#8a5a3a", "#7a4e32", "#94623e"])
        fx_, fz_ = rot(0, d / 2 + 0.12); it.append(P("cyl", [fx_, y, fz_], [0.32, w + 0.8, 0.32], c, tex="bark", rotZ=90, rotY=yaw, order="YXZ", segments=8))
        for sg in (-1, 1):
            sx, sz = rot(sg * (w / 2 + 0.12), 0); it.append(P("cyl", [sx, y + 0.31, sz], [0.32, d + 0.8, 0.32], c, tex="bark", rotX=90, rotY=yaw, order="YXZ", segments=8))
    for k, lx in enumerate((-w / 4, w / 4)):                              # windows
        px, pz = rot(lx, d / 2 + 0.3); wy = 0.8 + h * 0.55
        it += [P("box", [px, wy, pz], [1.8, 1.6, 0.1], "#ffd890" if lit else "#3a4a5a", glow=1.1 if lit else 0, rotY=yaw),
               P("box", [px, wy, pz + 0.0], [0.12, 1.6, 0.16], "#4a3020", rotY=yaw), P("box", [px, wy, pz], [1.8, 0.12, 0.16], "#4a3020", rotY=yaw)]
        sx, sz = rot(lx, d / 2 + 0.45); it += [P("box", [sx, wy - 0.9, sz], [2.1, 0.2, 0.5], "#5a3a26", rotY=yaw), P("box", [sx, wy - 0.75, sz], [2.1, 0.14, 0.5], SNOW, rotY=yaw)]
    px, pz = rot(rr.choice((-0.2, 0.2)) * w / 4 * 0 + 0, d / 2 + 0.3)
    it.append(P("box", [px, 0.8 + 1.5, pz], [1.7, 3.0, 0.14], "#4a2e1e", tex="wood", rotY=yaw))
    it += GABLE(x, 0.8 + h, z, w, d, yaw, SNOW, LOG, over=1.2, tex={"kind": "grit", "tile": 4, "strength": 0.8}, fascia="#4a3020")
    half = d / 2 + 1.2
    for k in range(9):                                                    # icicles along the front eave
        lx = -w / 2 - 0.8 + (k + 0.5) * (w + 1.6) / 9; ix, iz = rot(lx, half - 0.25); ln = rr.uniform(0.4, 1.1)
        it.append(P("cyl", [ix, 0.8 + h - 0.1 - ln / 2, iz], [0.1, ln, 0.0], "#e8f4ff", rough=0.15, segments=6, noShadow=True))
    top = None
    if chimney:
        cx_, cz_ = rot(w / 2 - 1.4, -d / 4); ch = h + half + 1.6
        it += [P("box", [cx_, 0.8 + ch / 2 + h / 2, cz_], [1.3, ch - h, 1.3], "#8a847e", tex={"kind": "stone", "tile": 1.5}, rotY=yaw),
               P("box", [cx_, 0.8 + h / 2 + ch + 0.1, cz_], [1.5, 0.25, 1.5], SNOW, rotY=yaw)]
        top = [cx_, 0.8 + h / 2 + ch + 0.4, cz_]
    return it, top
def PINE(x, z, s=1.0, snow=True, seed=1):
    """a snowy pine: trunk and four stacked dark cones, each with a snow cap"""
    if RICH[0]: return [P("tree", [x, 0, z], [2.9 * s, 9.6 * s, 2.9 * s], "#4a3426", form="pine", colors=["#24443a", "#2f5444", "#1f3a32", "#3a6350"], snow=0.62 if snow else 0, count=int(RICH[1] * (1 if z > -30 else 0.3)), leaf=0.3 * s * (1 if z > -30 else 1.5), seed=seed, soft=True), P("cyl", [x, 2.0 * s, z], [0.1 * s, 4 * s, 0.2 * s], "#4a3426")]
    it = [P("cyl", [x, 1.2 * s, z], [0.28 * s, 2.4 * s, 0.36 * s], "#4a3426", tex="bark")]
    for k in range(4):
        r_ = (3.0 - k * 0.62) * s; hh = 2.8 * s; y = (2.2 + k * 1.55) * s + hh / 2
        it.append(P("cyl", [x, y, z], [0.0, hh, r_], ["#2a4636", "#2e4c3a", "#26402e"][(seed + k) % 3], segments=8, rotY=seed * 17 + k * 22, flat=True))
        if snow: it.append(P("cyl", [x, y + hh * 0.2, z], [0.0, hh * 0.62, r_ * 0.66], SNOW, segments=8, rotY=seed * 17 + k * 22, flat=True))
    return it
def PINES(x0, x1, z0, z1, n=10, seed=4, s=(0.8, 1.4)):
    import random; r = random.Random(seed); it = []
    if RICH[0]:                                                                  # crowns never grow through each other
        got = []
        for _ in range(n * 40):
            x, z, q = r.uniform(x0, x1), r.uniform(z0, z1), r.uniform(*s)
            if len(got) < n and all(math.hypot(x - a, z - b) > 2.5 * (q + c) for a, b, c in got): got.append((x, z, q))
        return [i for k, (x, z, q) in enumerate(got) for i in PINE(x, z, q, seed=seed + k)]
    for k in range(n): it += PINE(r.uniform(x0, x1), r.uniform(z0, z1), r.uniform(*s), seed=seed + k)
    return it
def MOUNTAIN(x, z, r_, h, color="#8a94a8", cap=SNOW, seg=7, yaw=0):
    """a low-poly mountain with a snow cap (a similar cone over the top third)"""
    if RICH[0]: return []                                          # LUSH puts one long carved range there instead
    return [P("cyl", [x, h / 2, z], [0.0, h, r_], color, segments=seg, rotY=yaw, flat=True, rough=1),
            P("cyl", [x, h - h * 0.19, z], [0.0, h * 0.38 + 0.4, r_ * 0.38 + 0.6], cap, segments=seg, rotY=yaw, flat=True, rough=1)]
def SNOWMAN(x, z, yaw=0):
    rot = _rot(x, z, yaw); nx, nz = rot(0, 0.75); ex1, ez1 = rot(-0.25, 0.62); ex2, ez2 = rot(0.25, 0.62)
    return [P("ball", [x, 1.0, z], [1.1], SNOW, detail=2), P("ball", [x, 2.4, z], [0.8], SNOW, detail=2), P("ball", [x, 3.45, z], [0.58], SNOW, detail=2),
            P("cyl", [nx, 3.42, nz], [0.0, 0.7, 0.12], "#f07a20", rotX=90, rotY=yaw, order="YXZ"), P("ball", [ex1, 3.62, ez1], [0.08], "#1a1a1e"), P("ball", [ex2, 3.62, ez2], [0.08], "#1a1a1e"),
            P("cyl", [x, 4.1, z], [0.42, 0.6], "#2a2a30"), P("cyl", [x, 3.82, z], [0.62, 0.08], "#2a2a30"),
            P("cyl", [x, 2.95, z], [0.62, 0.3, 0.7], "#c8302a")]
def SLED(x, z, yaw=0):
    rot = _rot(x, z, yaw); it = [P("box", [x, 0.55, z], [1.3, 0.14, 3.0], "#a8343a", tex="wood", rotY=yaw)]
    for sg in (-1, 1):
        rx, rz = rot(sg * 0.55, 0); it.append(P("box", [rx, 0.22, rz], [0.1, 0.12, 3.3], "#3a3a40", metal=0.6, rotY=yaw))
        for k in (-1, 1): px, pz = rot(sg * 0.55, k * 1.0); it.append(P("box", [px, 0.38, pz], [0.1, 0.34, 0.1], "#3a3a40", rotY=yaw))
    return it
def WOODPILE(x, z, yaw=0, n=12):
    rot = _rot(x, z, yaw); it = []
    for k in range(n):
        row = k // 4; px, pz = rot((k % 4 - 1.5) * 0.62 + (row % 2) * 0.3, 0)
        it.append(P("cyl", [px, 0.3 + row * 0.55, pz], [0.3, 1.8, 0.3], "#9a6a44", tex="bark", rotX=90, rotY=yaw, order="YXZ", segments=8))
    return it + [P("box", [x, 0.3 + (n // 4) * 0.55 + 0.1, z], [2.6, 0.18, 1.9], SNOW, rotY=yaw)]
SNOW_SKY = {"top": "#3e78d0", "horizon": "#cfe2f6", "gradientHeight": 0.45, "haze": "#e8f0f8", "hazeHeight": 0.08, "cloudLight": "#ffffff",
            "cloudDark": "#b8c8dc", "cloudCover": 0.28, "cloudScale": 1.3, "cloudSeed": 13}
SNOW_LOOK = {"sky": SNOW_SKY, "fog": {"color": "#dce8f4", "density": 0.0022},
             "lights": {"hemi": {"sky": "#e8f0ff", "ground": "#a8b4c4", "intensity": 1.5},
                        "key": {"color": "#fff0dc", "intensity": 2.8, "from": [-0.5, 0.5, -0.7], "shadow": True}},
             "post": {"toneMapping": "none", "exposure": 0.96, "bloom": {"strength": 0.2, "radius": 0.7, "threshold": 0.93}, "ao": {"radius": 1.5, "intensity": 1},
                      "grade": {"saturation": 1.08, "contrast": 1.08, "lift": [0.0, 0.006, 0.02], "gain": [0.99, 1.0, 1.03], "gamma": 1, "vignette": 0.14}}}
SCENES["snowtown"] = dict(set="nightField", setParams={"ground": {"dark": "#dce4ec", "light": "#eef2f6", "straw": "#dce4ec", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                          look="DAY_SUN", lookOverrides=SNOW_LOOK, shadow={"focus": [0, 0, -8], "extent": 46})
def SNOWTOWN(seed=1, avoid=(), night=False, snowfall=True):
    """an alpine village: a trodden snowy square (the stage), log cabins with smoking chimneys both sides and behind, snowy pines,
    a snowman, a sled, a woodpile, lamp posts, huge snow-capped mountains behind, falling snow."""
    world, smoke = [], []
    for k, (hx, hz, w, yaw) in enumerate([(-20, 2, 9, 90), (-22, -14, 10, 70), (20, -2, 9, -90), (22, -18, 10, -65), (-4, -34, 11, 0), (14, -40, 9, -15)]):
        it, top = LOG_CABIN(hx, hz, w, 7, 4.6, yaw, lit=True, seed=seed + k, chimney=k % 2 == 0 or k == 4)
        world += it
        if top: smoke.append(top)
    world += PINES(-40, -26, -50, 10, 9, seed=seed + 3) + PINES(26, 40, -50, 10, 9, seed=seed + 5) + PINES(-30, 30, -70, -52, 12, seed=seed + 7, s=(1.1, 1.8))
    world += PINE(-10, -18, 1.1, seed=2) + PINE(11, -22, 1.0, seed=3)
    world += BACKDROP(PINES(-34, 34, 52, 72, 9, seed=seed + 9, s=(1.0, 1.6)) + MOUNTAIN(-120, 360, 170, 200, "#8a94a8", seg=7) + MOUNTAIN(140, 400, 200, 240, "#8a94a8", seg=6))
    for mx, mz, r_, h, seg in [(-150, -420, 170, 230, 7), (40, -480, 220, 300, 8), (230, -430, 170, 220, 6), (-320, -470, 200, 250, 7), (380, -500, 220, 260, 7), (-40, -380, 110, 140, 6)]:
        world += MOUNTAIN(mx, mz, r_, h, "#8a94a8", seg=seg, yaw=mx % 40)
    world += SNOWMAN(-9, -7, 25) + SLED(8, -6, -30) + WOODPILE(13.5, -10, -10) + LAMP_POST(-12, 4, lit=night, color="#2a2a30") + LAMP_POST(12, 6, lit=night) + \
             WOOD_FENCE(-18, -8, -26) + BARREL(-15.5, -9, 0.9)
    world += [P("box", [0, 0.025, -10], [7, 0.02, 90], "#c4ccd6", tex={"kind": "grit", "tile": 3}, noShadow=True)]      # the trodden path
    v = [{"type": "wetfloor", "kind": "sand", "area": [-60, -90, 60, 40], "color": SNOW, "color2": SNOW2, "tile": 8, "wet": 0.05, "strength": 0.8},
         props(world),
         {"type": "scatter", "area": [-24, -30, 24, 14], "count": 120, "kinds": ["pebble"], "size": [0.4, 1.1], "seed": seed, "colors": [SNOW, "#e4ecf4", SNOW2],
          "avoid": [list(a) for a in avoid]}]
    v += [STEAM(t, 8, 1.6, "#e8ecf0", 0.35, 0.8, 6) for t in smoke]
    if snowfall: v.append({"type": "embers", "count": 900, "box": [60, 26, 60], "centre": [0, 12, -8], "size": 0.13, "hot": "#ffffff", "cool": "#dce8ff",
                           "gain": 0.75, "rise": -1.6, "wind": [0.7, 0.25]})
    v.append({"type": "groundfog", "area": [-40, -60, 40, 0], "count": 14, "size": 12, "opacity": 0.08, "color": "#f4f8ff"})
    if night: v += [{"type": "lamp", "pos": [lx, 5.9, lz], "color": "#ffc070", "light": 6, "reach": 18} for lx, lz in ((-12, 4), (12, 6))]
    return v

# ---------------------------------------------------------------- DESERT: an oasis market town in the late-afternoon heat
ADOBE_C = ("#d8b48a", "#e0c098", "#cca47a", "#e8ccaa")
def ADOBE(x, z, w=9, d=8, h=5.5, yaw=0, color="#d8b48a", seed=1, upper=True, lit=False):
    """a flat-roofed adobe house: rounded plaster walls, a parapet, wooden beam ends (vigas), a dark arched doorway with a wooden
    door, small windows with blue shutters, sometimes a smaller upper storey"""
    rot = _rot(x, z, yaw); import random; rr = random.Random(seed); t = {"kind": "grit", "tile": 4, "strength": 1.6}
    it = [P("box", [x, h / 2, z], [w, h, d], color, tex=t, rotY=yaw)]
    for lx, lz, sw, sd in ((0, d / 2 - 0.2, w, 0.4), (0, -d / 2 + 0.2, w, 0.4), (w / 2 - 0.2, 0, 0.4, d), (-w / 2 + 0.2, 0, 0.4, d)):   # parapet
        px, pz = rot(lx, lz); it.append(P("box", [px, h + 0.35, pz], [sw, 0.7, sd], color, tex=t, rotY=yaw))
    for k in range(int(w / 1.3)):                                         # vigas
        lx = -w / 2 + 0.8 + k * 1.3; px, pz = rot(lx, d / 2 + 0.4)
        it.append(P("cyl", [px, h - 0.7, pz], [0.16, 0.9, 0.16], "#5a3e28", tex="bark", rotX=90, rotY=yaw, order="YXZ", segments=8))
    dl = rr.uniform(-w / 4, w / 4); px, pz = rot(dl, d / 2 + 0.04)       # door: dark arch + wooden door + a step
    it += [P("box", [px, 1.4, pz], [1.8, 2.8, 0.1], "#3a2a1e", rotY=yaw), P("cyl", [px, 2.8, pz], [0.9, 0.1], "#3a2a1e", rotX=90, rotY=yaw, order="YXZ"),
           P("box", [px, 1.3, pz + 0.0], [1.4, 2.5, 0.14], "#7a5034", tex="wood", rotY=yaw)]
    for lx in (-w / 2 + 1.6, w / 2 - 1.6):
        if abs(lx - dl) < 2.0: continue
        px, pz = rot(lx, d / 2 + 0.05); wy = h * 0.55
        it += [P("box", [px, wy, pz], [1.0, 1.2, 0.08], "#ffd8a0" if lit else "#2a2018", glow=0.9 if lit else 0, rotY=yaw)]
        for sg in (-1, 1): qx, qz = rot(lx + sg * 0.75, d / 2 + 0.1); it.append(P("box", [qx, wy, qz], [0.5, 1.2, 0.06], "#2a6a9a", tex="wood", rotY=yaw))
    if upper and rr.random() < 0.6:                                       # a smaller upper storey at the back
        ux, uz = rot(rr.uniform(-w / 5, w / 5), -d / 5); uw, ud, uh = w * 0.5, d * 0.5, h * 0.55
        it.append(P("box", [ux, h + uh / 2, uz], [uw, uh, ud], color, tex=t, rotY=yaw))
        it.append(P("box", [ux, h + uh + 0.3, uz], [uw + 0.1, 0.6, ud + 0.1], color, tex=t, rotY=yaw))
    if rr.random() < 0.5:                                                 # a cloth shade over the door
        px, pz = rot(dl, d / 2 + 1.0); it.append(P("box", [px, 3.2, pz], [2.8, 0.06, 2.0], rr.choice(["#c8402a", "#2a6a9a", "#e0a030"]), tex="fabric", rotY=yaw, rotX=14, order="YXZ"))
    return it
def PALM(x, z, h=10, lean=8, seed=1, dir_=0):
    """a date palm: a curved ringed trunk, a crown of drooping fronds, a few dates"""
    if RICH[0]: return [P("tree", [x, 0, z], [h * 0.46, h, h * 0.46], "#9a7a54", form="palm", lean=lean + 3, rotY=-dir_, seed=seed, soft=True), P("cyl", [x, h * 0.22, z], [0.1, h * 0.44, 0.24], "#9a7a54")]
    import random; rr = random.Random(seed); it = []
    a = math.radians(dir_); n = 7; px, py, pz = x, 0.0, z
    for k in range(n):
        t = (k + 0.5) / n; dx = math.sin(math.radians(lean * t * 1.6)); seg = h / n
        cx_, cy_ = x + math.cos(a) * h * 0.18 * t * t * (lean / 8), seg * (k + 0.5)
        cz_ = z + math.sin(a) * h * 0.18 * t * t * (lean / 8)
        it.append(P("cyl", [cx_, cy_, cz_], [0.36 - 0.03 * k, seg * 1.04, 0.42 - 0.03 * k], "#8a6a48", tex="bark", rotZ=-math.cos(a) * lean * t, rotX=math.sin(a) * lean * t, segments=9))
        px, py, pz = cx_, cy_ + seg / 2, cz_
    for k in range(10):
        ang = k * 36 + rr.uniform(-10, 10); L = rr.uniform(4.2, 5.4); droop = rr.uniform(-38, -22); ra = math.radians(ang)
        it.append(P("box", [px + math.cos(ra) * L * 0.45, py - 0.4 + math.sin(math.radians(droop)) * L * 0.42 * 0.5, pz - math.sin(ra) * L * 0.45],
                    [L, 0.07, 0.95], rr.choice(["#5a8a34", "#6a9a3a", "#4e7a2e"]), rotY=ang, rotZ=droop))
    it += [P("ball", [px + 0.4 * math.cos(k * 2.1), py - 0.7, pz + 0.4 * math.sin(k * 2.1)], [0.32, 0.45, 0.32], "#a8682a") for k in range(3)]
    return it
def STALL(x, z, yaw=0, c1="#c8382a", c2="#f4ead8", seed=1):
    """a market stall: four posts, a striped awning, a table of spice heaps in bowls, clay pots, a hanging rug"""
    rot = _rot(x, z, yaw); import random; rr = random.Random(seed); it = []
    for lx, lz in ((-2.2, 1.5), (2.2, 1.5), (-2.2, -1.5), (2.2, -1.5)):
        px, pz = rot(lx, lz); it.append(P("cyl", [px, 2.0 if lz < 0 else 1.7, pz], [0.12, 4.0 if lz < 0 else 3.4], "#6a4a30", tex="bark"))
    for k in range(7):
        lx = -2.4 + (k + 0.5) * 4.8 / 7; px, pz = rot(lx, 0)
        it.append(P("box", [px, 3.75, pz], [4.8 / 7, 0.06, 3.6], c1 if k % 2 == 0 else c2, tex="fabric", rotY=yaw, rotX=9, order="YXZ"))
    tx, tz = rot(0, 0.5); it.append(P("box", [tx, 1.05, tz], [4.4, 0.2, 1.7], "#8a6440", tex="wood", rotY=yaw))
    it.append(P("box", [tx, 0.5, tz], [4.2, 0.9, 1.5], "#6a4a30", tex="wood", rotY=yaw))
    for k in range(5):                                                    # spice heaps
        lx = -1.7 + k * 0.85; px, pz = rot(lx, 0.6); c = ["#c8401e", "#e8a020", "#e0c030", "#7a4a2a", "#6a8a2e"][(k + seed) % 5]
        it += [P("cyl", [px, 1.25, pz], [0.38, 0.22, 0.3], "#a87a50"), P("cyl", [px, 1.55, pz], [0.0, 0.5, 0.36], c, segments=12, rough=1)]
    for k in range(3):
        px, pz = rot(-2.8 + rr.uniform(-0.2, 0.2), 1.2 - k * 0.9); s = rr.uniform(0.7, 1.0)
        it += [P("ball", [px, 0.6 * s, pz], [0.55 * s, 0.6 * s, 0.55 * s], "#b8603a", rough=0.8), P("cyl", [px, 1.25 * s, pz], [0.25 * s, 0.3 * s], "#a8502e")]
    rx, rz = rot(0, -1.55); it.append(P("box", [rx, 2.3, rz], [3.4, 2.4, 0.06], rr.choice(["#8a2a3a", "#2a4a7a", "#7a3a8a"]), tex="fabric", rotY=yaw))
    return it
def DUNE(x, z, r_, h, color="#e0bc84", yaw=0): return [] if RICH[0] else [P("hemi", [x, 0, z], [r_, h, r_ * 0.55], color, tex={"kind": "sand", "tile": 14, "color2": "#c8a06a"}, rotY=yaw)]
DESERT_SKY = {"top": "#3a76c8", "horizon": "#ffd6a0", "gradientHeight": 0.4, "haze": "#ffe0b0", "hazeHeight": 0.1, "cloudLight": "#fff4e4",
              "cloudDark": "#e8c0a0", "cloudCover": 0.12, "cloudScale": 1.4, "cloudSeed": 17}
DESERT_LOOK = {"sky": DESERT_SKY, "fog": {"color": "#f0d4a8", "density": 0.0026},
               "lights": {"hemi": {"sky": "#ffecd0", "ground": "#a8845a", "intensity": 1.7},
                          "key": {"color": "#ffc078", "intensity": 3.6, "from": [-0.5, 0.45, -0.72], "shadow": True}},
               "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.24, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1},
                        "grade": {"saturation": 1.1, "contrast": 1.08, "lift": [0.01, 0.006, 0.0], "gain": [1.04, 1.0, 0.93], "gamma": 1, "vignette": 0.16}}}
SCENES["desert"] = dict(set="nightField", setParams={"ground": {"dark": "#c8a470", "light": "#dcbc88", "straw": "#c8a470", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                        look="DAY_SUN", lookOverrides=DESERT_LOOK, shadow={"focus": [0, 0, -8], "extent": 46})
def DESERT(seed=1, avoid=(), night=False, dust=True):
    """an oasis market town: a sandy square (the stage), adobe houses both sides and behind, market stalls, palms, an oasis pool
    back left with reeds, big dunes on the horizon, drifting dust in the low sun."""
    rr = __import__("random").Random(seed); world = []
    for k, (hx, hz, w, d, h, yaw) in enumerate([(-20, 2, 9, 8, 5.5, 90), (-21, -12, 10, 8, 6.2, 90), (20, 0, 10, 8, 5.8, -90), (21, -15, 9, 8, 6.5, -90),
                                                 (4, -36, 12, 9, 6.0, 0), (22, -34, 9, 8, 5.2, -30), (-36, -24, 9, 8, 5.0, 60)]):
        world += ADOBE(hx, hz, w, d, h, yaw, ADOBE_C[k % len(ADOBE_C)], seed + k, lit=night)
    world += STALL(-11, -6, 70, "#c8382a", "#f4ead8", 1) + STALL(11, -8, -70, "#2a6a9a", "#f4ead8", 2) + STALL(8, -22, -20, "#e0a030", "#8a3a2a", 3)
    pool = (-18, -36)
    world += PALM(pool[0] - 9, pool[1] + 4, 11, 10, 1, 20) + PALM(pool[0] + 10, pool[1] + 5, 9.5, 12, 2, 160) + PALM(pool[0] - 4, pool[1] - 8, 12.5, 6, 3, 80) + \
             PALM(pool[0] + 5, pool[1] - 9, 10.5, 9, 4, 120) + PALM(14, -16, 10, 8, 5, 200) + PALM(-14, 10, 9, 10, 6, 300)
    for k in range(16):                                                   # stones round the pool
        a = k / 16 * math.tau; world.append(P("ball", [pool[0] + math.cos(a) * 13, 0.25, pool[1] + math.sin(a) * 7.5], [rr.uniform(0.7, 1.2), 0.45, 0.8], "#a8906a", flat=True, detail=0))
    for dx, dz, r_, h, c in [(-160, -320, 140, 34, "#e0bc84"), (20, -360, 180, 46, "#d8b47a"), (200, -330, 150, 38, "#e4c290"), (-330, -380, 170, 40, "#dab680"),
                             (360, -400, 190, 44, "#d4ae78"), (-60, -250, 80, 16, "#e6c692")]:
        world += DUNE(dx, dz, r_, h, c, rr.uniform(-20, 20))
    world += BACKDROP(ADOBE(-9, 54, 10, 8, 5.5, 180, ADOBE_C[1], seed + 20) + ADOBE(9, 55, 11, 8, 6.2, 180, ADOBE_C[2], seed + 21) +
                      DUNE(-60, 240, 160, 40, "#dab680") + DUNE(120, 280, 180, 46, "#e0bc84"))           # behind the camera
    world += BARREL(-15, 5, 0.9, "#8a5a3a") + CRATE(15.5, 6, 1, 25) + CRATE(16.2, 7.5, 0.8, 5) + LAMP_POST(-9, 8, lit=night, color="#3a2a20") + LAMP_POST(9, 9, lit=night, color="#3a2a20")
    world += [P("ball", [-5 + k * 0.9, 0.5, -14 + (k % 2) * 0.6], [0.5, 0.6, 0.5], "#b8603a", rough=0.8) for k in range(3)]   # a row of clay pots
    v = [{"type": "wetfloor", "kind": "sand", "area": [-60, -90, 60, 40], "color": "#d8ba8a", "color2": "#c4a272", "tile": 9, "wet": 0.04, "strength": 0.9},
         {"type": "water", "pos": [pool[0], 0.08, pool[1]], "size": [24, 13], "deep": "#1e6a78", "light": "#3aa0a8", "line": "#cfeff0", "lineAmount": 0.4,
          "glint": "#fff0d0", "glintGain": 1.0, "scale": 0.8},
         props(world),
         {"type": "scatter", "area": [pool[0] - 14, pool[1] - 9, pool[0] + 14, pool[1] + 9], "count": 140, "kinds": ["grass"], "size": [1.2, 2.2], "seed": seed + 1,
          "colors": ["#6a8a3a", "#7a9a42", "#8aa04a"], "avoid": [[pool[0], pool[1], 11]]},
         {"type": "scatter", "area": [-24, -30, 24, 14], "count": 90, "kinds": ["pebble", "stick"], "size": [0.25, 0.6], "seed": seed,
          "colors": ["#b89a70", "#a88a60", "#8a6a48"], "avoid": [list(a) for a in avoid]}]
    if dust: v.append({"type": "embers", "count": 260, "box": [50, 12, 50], "centre": [0, 5, -8], "size": 0.06, "hot": "#fff2d8", "cool": "#e8c890",
                       "gain": 0.6, "rise": 0.25, "wind": [1.6, 0.3]})
    v.append({"type": "groundfog", "area": [-50, -80, 50, -20], "count": 14, "size": 14, "opacity": 0.08, "color": "#ffe4c0"})
    if night: v += [{"type": "lamp", "pos": [lx, 5.9, lz], "color": "#ffc070", "light": 6, "reach": 18} for lx, lz in ((-9, 8), (9, 9))]
    return v

# ---------------------------------------------------------------- HAN PALACE (2026-12-21, "quake"): a Han-dynasty palace courtyard in
# loess country, 2nd century AD. Stone-paved court, a great hall on a rammed-earth terrace (red pillars, painted brackets, grey tile
# roof), roofed galleries both sides, bronze tripods with incense, red banners, cypresses, a gate between two que towers behind the
# camera, a three-storey watchtower and ochre hills beyond. Characters stand round (0, 0) facing +Z.
HAN_RED, HAN_WOOD, HAN_EARTH, HAN_TEAL, BRONZE = "#a8281e", "#4a2a1e", "#c4a272", "#2e7a6a", "#8c7440"
HAN_SKY = {"top": "#4a7ec8", "horizon": "#f6d6a8", "gradientHeight": 0.42, "haze": "#f2dcb8", "hazeHeight": 0.08, "cloudLight": "#fff4e2",
           "cloudDark": "#e0bc9c", "cloudCover": 0.26, "cloudScale": 1.3, "cloudSeed": 23}
HAN_LOOK = {"sky": HAN_SKY, "fog": {"color": "#ecd4b0", "density": 0.0026},
            "lights": {"hemi": {"sky": "#ffeedc", "ground": "#8a7458", "intensity": 1.7},
                       "key": {"color": "#ffc888", "intensity": 3.4, "from": [-0.5, 0.48, -0.72], "shadow": True}},
            "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.24, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1},
                     "grade": {"saturation": 1.1, "contrast": 1.08, "lift": [0.0, 0.004, 0.012], "gain": [1.04, 1.0, 0.94], "gamma": 1, "vignette": 0.15}}}
SCENES["han"] = dict(set="nightField", setParams={"ground": {"dark": "#9a8a70", "light": "#b0a084", "straw": "#9a8a70", "strawCount": 0, "repeat": 40}, "houses": {"count": 0}},
                     look="DAY_SUN", lookOverrides=HAN_LOOK, shadow={"focus": [0, 0, -8], "extent": 46})
def HAN_HALL(x, z, w=34, d=12, h=8, terrace=3.0, roof=TILE_GREY, yaw=0, steps=True):
    """a palace hall: rammed-earth terrace with a stone edge and a central stair, red pillars, lattice screens, a painted bracket
    band (teal and red), a wide grey tile roof with flared eaves and a raised ridge"""
    rot = _rot(x, z, yaw); it = []; t = {"kind": "grit", "tile": 5, "strength": 1.3}
    it += [P("box", [x, terrace / 2, z], [w + 8, terrace, d + 8], HAN_EARTH, tex=t, rotY=yaw),
           P("box", [*(lambda q: [q[0], terrace + 0.12, q[1]])(rot(0, 0))], [w + 8.4, 0.25, d + 8.4], "#9a958a", tex={"kind": "stone", "tile": 3}, rotY=yaw)]
    if steps:
        for k in range(6):                                                   # the central stair down to the court
            px, pz = rot(0, (d + 8) / 2 + 0.45 + k * 0.9)
            it.append(P("box", [px, terrace - (k + 0.5) * terrace / 6, pz], [9, terrace / 6, 0.9], "#a8a296", tex={"kind": "stone", "tile": 2}, rotY=yaw))
        for sx_ in (-4.9, 4.9):                                              # balustrade cheeks
            px, pz = rot(sx_, (d + 8) / 2 + 2.7); it.append(P("box", [px, terrace / 2 + 0.3, pz], [0.6, terrace * 0.7, 5.6], "#8a857a", rotY=yaw, rotX=-28, order="YXZ"))
    y0 = terrace + 0.25
    n = int(w // 4.2)
    for k in range(n + 1):                                                   # front and back pillars
        lx = -w / 2 + k * w / n
        for lz in (d / 2, -d / 2):
            px, pz = rot(lx, lz); it += [P("cyl", [px, y0 + h / 2, pz], [0.42, h, 0.46], HAN_RED, segments=12, rough=0.55),
                                         P("cyl", [px, y0 + 0.2, pz], [0.62, 0.4, 0.7], "#8a857a", segments=10)]
    px, pz = rot(0, -d / 2 + 0.3); it.append(P("box", [px, y0 + h / 2, pz], [w, h, 0.4], HAN_WOOD, tex={"kind": "wood", "tile": 3}, rotY=yaw))   # back wall
    for sgn in (-1, 1):
        px, pz = rot(sgn * (w / 2 - 0.2), 0); it.append(P("box", [px, y0 + h / 2, pz], [0.4, h, d - 0.4], HAN_WOOD, tex={"kind": "wood", "tile": 3}, rotY=yaw))
    for k in range(n):                                                       # lattice screens set back between the front pillars
        lx = -w / 2 + (k + 0.5) * w / n; px, pz = rot(lx, d / 2 - 1.2)
        open_ = abs(lx) < w / n * 0.6
        it.append(P("box", [px, y0 + h * 0.42, pz], [w / n - 0.9, h * 0.84, 0.2], "#1e140e" if open_ else "#7a3a26", tex=None if open_ else {"kind": "wood", "tile": 1.5}, rotY=yaw))
        if not open_:
            for g in (-0.3, 0.0, 0.3):
                qx, qz = rot(lx + g * (w / n - 0.9), d / 2 - 1.05); it.append(P("box", [qx, y0 + h * 0.48, qz], [0.08, h * 0.6, 0.06], "#e8d6a8", glow=0.15, rotY=yaw))
            qx, qz = rot(lx, d / 2 - 1.05); it.append(P("box", [qx, y0 + h * 0.48, qz], [w / n - 1.1, 0.08, 0.06], "#e8d6a8", glow=0.15, rotY=yaw))
    px, pz = rot(0, 0)
    it += [P("box", [px, y0 + h + 0.35, pz], [w + 1.0, 0.7, d + 1.0], HAN_WOOD, rotY=yaw),                       # architrave
           P("box", [px, y0 + h + 0.95, pz], [w + 1.6, 0.5, d + 1.6], HAN_TEAL, rotY=yaw)]                        # painted bracket band
    for k in range(n * 2 + 1):                                               # bracket blocks (dougong) under the eaves
        lx = -w / 2 - 0.4 + k * (w + 0.8) / (n * 2)
        for lz in (d / 2 + 0.85, -d / 2 - 0.85):
            qx, qz = rot(lx, lz); it.append(P("box", [qx, y0 + h + 0.95, qz], [0.5, 0.55, 0.5], HAN_RED if k % 2 else "#d8b040", rotY=yaw))
    return it + ROOF(x, y0 + h + 1.3, z, w + 1.6, d + 1.6, yaw, roof, pitch=24, over=3.0)
def HAN_GALLERY(x, z0, z1, side=1, roof=TILE_GREY):
    """a roofed gallery along a court side (z0 -> z1 at x): stone plinth, two rows of red pillars, a rammed-earth back wall"""
    L = z1 - z0; zc = (z0 + z1) / 2; it = []; n = max(2, int(L // 4))
    it.append(P("box", [x, 0.3, zc], [5.4, 0.6, L + 1.2], "#a8a296", tex={"kind": "stone", "tile": 3}))
    it.append(P("box", [x + side * 2.6, 3.2, zc], [0.6, 5.2, L], HAN_EARTH, tex={"kind": "grit", "tile": 4, "strength": 1.3}))
    for k in range(n + 1):
        pz = z0 + k * L / n
        it += [P("cyl", [x - side * 2.0, 2.95, pz], [0.28, 4.7, 0.3], HAN_RED, segments=10, rough=0.55)]
    it += [P("box", [x, 5.4, zc], [5.0, 0.4, L + 0.6], HAN_WOOD), P("box", [x, 5.75, zc], [5.4, 0.3, L + 1.0], HAN_TEAL)]
    return it + ROOF(x, 6.0, zc, L + 0.6, 5.2, 90, roof, pitch=22, over=1.2)
def HAN_WALL(x0, z0, x1, z1, h=5.5, th=1.4):
    """a rammed-earth wall with tamping lines and a small grey tile coping"""
    L = math.hypot(x1 - x0, z1 - z0); ry = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
    it = [P("box", [mx, h / 2, mz], [L, h, th], HAN_EARTH, tex={"kind": "strata", "tile": 2.2, "color2": "#a8865a", "strength": 1.2}, rotY=ry),
          P("box", [mx, h + 0.25, mz], [L + 0.4, 0.5, th + 1.0], TILE_GREY, rotY=ry), P("box", [mx, h + 0.6, mz], [L + 0.4, 0.3, 0.5], "#2a2a30", rotY=ry)]
    return it
def QUE(x, z, s=1.0):
    """a que gate tower: stacked rammed-earth blocks, a timber gallery, two small tile roofs"""
    it = [P("box", [x, 4.5 * s, z], [5.5 * s, 9 * s, 5.5 * s], HAN_EARTH, tex={"kind": "strata", "tile": 2.2, "color2": "#a8865a", "strength": 1.2}),
          P("box", [x, 9.6 * s, z], [6.4 * s, 1.2 * s, 6.4 * s], HAN_WOOD), P("box", [x, 11.2 * s, z], [4.8 * s, 2.0 * s, 4.8 * s], HAN_RED),
          P("box", [x, 12.4 * s, z], [5.6 * s, 0.5 * s, 5.6 * s], HAN_TEAL)]
    it += ROOF(x, 12.7 * s, z, 5.6 * s, 5.6 * s, 0, TILE_GREY, pitch=26, over=1.4 * s)
    return it
def LOU(x, z, s=1.0, floors=3):
    """a Han watchtower (lou): stacked storeys, each with a balcony band and a flared tile eave"""
    it = [P("box", [x, 1.2 * s, z], [9 * s, 2.4 * s, 9 * s], HAN_EARTH, tex={"kind": "grit", "tile": 3})]; y = 2.4 * s
    for k in range(floors):
        w = (7.0 - k * 1.3) * s; hh = 4.2 * s
        it += [P("box", [x, y + hh / 2, z], [w, hh, w], HAN_RED if k % 2 == 0 else "#efe2c8", tex={"kind": "fabric", "tile": 4, "strength": 0.4}),
               P("box", [x, y + hh * 0.45, z + w / 2 + 0.02], [w * 0.4, hh * 0.45, 0.1], "#1e140e")]
        it += ROOF(x, y + hh + 0.2, z, w, w, 0, TILE_GREY, pitch=26, over=1.6 * s); y += hh + 1.6 * s
    return it
def DING(x, z, s=1.0, yaw=0):
    """a bronze ding tripod cauldron: deep round bowl on three legs, two upright loop handles, a cast band"""
    it = [P("cyl", [x, 2.0 * s, z], [1.25 * s, 1.3 * s, 1.0 * s], BRONZE, metal=0.7, rough=0.42, segments=18),
          P("cyl", [x, 2.62 * s, z], [1.32 * s, 0.14 * s, 1.32 * s], "#a8904a", metal=0.7, rough=0.4, segments=18),
          P("cyl", [x, 2.3 * s, z], [1.28 * s, 0.22 * s, 1.28 * s], "#4e7a62", metal=0.3, rough=0.6, segments=18),
          P("hemi", [x, 1.38 * s, z], [1.0 * s, 0.5 * s, 1.0 * s], BRONZE, metal=0.7, rough=0.42, rotX=180)]
    for k in range(3):
        a = math.radians(yaw + k * 120); it.append(P("cyl", [x + math.cos(a) * 0.7 * s, 0.7 * s, z + math.sin(a) * 0.7 * s], [0.16 * s, 1.4 * s, 0.22 * s], BRONZE, metal=0.7, rough=0.45))
    for sg in (-1, 1):
        a = math.radians(yaw); hx, hz = x + math.cos(a) * sg * 1.0 * s, z + math.sin(a) * sg * 1.0 * s
        it += [P("box", [hx, 3.05 * s, hz], [0.14 * s, 0.8 * s, 0.6 * s], BRONZE, metal=0.7, rough=0.45, rotY=-yaw)]
    return it
def BANNER(x, z, h=10, color=HAN_RED, yaw=0, seed=1):
    """a tall pole with a long hanging banner (black border, a gold disc)"""
    rot = _rot(x, z, yaw)
    it = [P("cyl", [x, h / 2, z], [0.14, h, 0.18], "#2a1e16"), P("ball", [x, h + 0.2, z], [0.28], "#d8b040", metal=0.6, rough=0.4),
          P("box", [x, h - 0.3, z], [0.12, 0.12, 1.8], "#2a1e16", rotY=yaw)]
    bx, bz = rot(0, 0.85)
    it += [P("box", [bx, h - 3.2, bz], [0.06, 5.6, 1.5], color, tex={"kind": "fabric", "tile": 2, "strength": 0.6}, rotY=yaw),
           P("box", [bx, h - 3.2, bz], [0.05, 5.8, 1.7], "#1a1414", rotY=yaw),
           P("cyl", [bx, h - 1.9, bz], [0.42, 0.08, 0.42], "#d8b040", rotZ=90, rotY=yaw, glow=0.1)]
    return it
def CYPRESS(x, z, s=1.0, seed=1):
    """a Chinese cypress: a short trunk and a tall dark-green cone of stacked tufts"""
    import random; r = random.Random(seed)
    it = [P("cyl", [x, 1.0 * s, z], [0.3 * s, 2.0 * s, 0.4 * s], "#4a3426", tex="bark")]
    for k in range(4):
        rr = (2.2 - k * 0.45) * s; hh = 3.0 * s
        it.append(P("cyl", [x + r.uniform(-0.15, 0.15), (1.6 + k * 2.1) * s + hh / 2, z + r.uniform(-0.15, 0.15)], [0.0, hh, rr], r.choice(["#2e4a30", "#34523a", "#2a442c"]),
                    segments=9, flat=True, rough=0.9))
    return it
def WAR_DRUM(x, z, yaw=0):
    """a big drum on a timber frame (the court's alarm drum)"""
    rot = _rot(x, z, yaw)
    it = [P("cyl", [x, 3.0, z], [1.6, 2.0, 1.6], HAN_RED, rotZ=90, rotY=yaw, segments=20), P("cyl", [x, 3.0, z], [1.5, 2.08, 1.5], "#e8d8b0", rotZ=90, rotY=yaw, segments=20)]
    for lx in (-1.3, 1.3):
        px, pz = rot(lx, 0); it += [P("box", [px, 2.4, pz], [0.3, 4.8, 0.3], HAN_WOOD)]
    px, pz = rot(0, 0); it += [P("box", [px, 4.85, pz], [3.2, 0.3, 0.4], HAN_WOOD, rotY=yaw)]
    return it
def HAN_HOUSE(x, z, w=12, d=8, h=5.2):
    """a plain rammed-earth house with a grey tile roof (the town beyond the palace walls)"""
    return [P("box", [x, h / 2, z], [w, h, d], HAN_EARTH, tex={"kind": "grit", "tile": 4})] + ROOF(x, h, z, w, d, 0, TILE_GREY, pitch=24, over=1.2)
def HAN_PALACE(seed=1, avoid=(), smoke=True, dust=True):
    """the palace court (see the block comment above). The hall's stair foot is at z = -16.6; galleries at x = +-27 from z = -16 to +18
    (inner pillars at x = +-25); the gate (between two que towers) at z = +46, behind the camera."""
    world = HAN_HALL(0, -32, 34, 12, 8) + HAN_GALLERY(-27, -16, 18, -1) + HAN_GALLERY(27, -16, 18, 1)
    world += HAN_WALL(-32.7, -46, 32.7, -46) + HAN_WALL(-32, -44.5, -32, -19.6) + HAN_WALL(32, -44.5, 32, -19.6)
    world += DING(-11, -11, 1.0, 20) + DING(11, -11, 1.0, -20)
    for bx in (-21, -15, 15, 21): world += BANNER(bx, -15.5, 10, HAN_RED if abs(bx) > 18 else "#1e1e24", 0, int(abs(bx)))
    world += CYPRESS(-18, -19.6, 1.0, 1) + CYPRESS(18, -19.6, 1.0, 2) + CYPRESS(-19.5, 14, 0.9, 3) + CYPRESS(19.5, 14.5, 1.0, 4)
    world += WAR_DRUM(-21, 4, 90)
    world += LOU(36, -64, 1.2) + LOU(-44, -70, 1.0)
    for hx, hz, w, d in [(-60, -64, 12, 8), (-12, -66, 14, 8), (14, -70, 12, 8), (60, -60, 12, 8), (-36, -92, 16, 9), (30, -96, 14, 9)]:
        world += HAN_HOUSE(hx, hz, w, d)
    world += BACKDROP(QUE(-10, 46) + QUE(10, 46) + HAN_WALL(-32.7, 46, -13, 46) + HAN_WALL(13, 46, 32.7, 46) +
                      [P("box", [0, 7.4, 46], [14.6, 1.0, 2.0], HAN_WOOD)] + ROOF(0, 8.1, 46, 14.6, 3.0, 0, TILE_GREY, pitch=24, over=1.0) +
                      HAN_WALL(-32, 19.8, -32, 45.3) + HAN_WALL(32, 19.8, 32, 45.3) + CYPRESS(-17, 40, 1.0, 9) + CYPRESS(17, 40, 1.0, 10))
    for dx, dz, r_, h in [(-200, -330, 150, 60), (40, -380, 190, 80), (260, -340, 160, 64), (-380, -400, 180, 70), (420, -420, 200, 76)]:
        world += MOUNTAIN(dx, dz, r_, h, "#a89068", cap="#b8a078", seg=9)
    v = [{"type": "wetfloor", "kind": "stone", "area": [-60, -90, 60, 50], "color": "#b0a892", "color2": "#8e8674", "tile": 8, "wet": 0.06},
         props(world),
         {"type": "scatter", "area": [-24, -14, 24, 16], "count": 70, "kinds": ["pebble", "stick"], "size": [0.2, 0.5], "seed": seed,
          "colors": ["#8a7a60", "#9a8a6a", "#6a5a44"], "avoid": [list(a) for a in avoid]}]
    if smoke: v += [STEAM([-11, 2.9, -11], 6, 0.9, "#e8e0d4", 0.3, 0.5, 6), STEAM([11, 2.9, -11], 6, 0.9, "#e8e0d4", 0.3, 0.5, 6)]
    if dust: v.append({"type": "embers", "count": 220, "box": [50, 12, 50], "centre": [0, 5, -8], "size": 0.06, "hot": "#fff2d8", "cool": "#e8c890",
                       "gain": 0.55, "rise": 0.2, "wind": [1.2, 0.3]})
    v.append({"type": "groundfog", "area": [-50, -80, 50, -24], "count": 12, "size": 14, "opacity": 0.08, "color": "#ffe4c0"})
    return v

# ---------------------------------------------------------------- BYZ_HARBOUR: Constantinople's sea walls at night, the 670s AD (greekfire, 2026-12-21)
# The sea is LOW: the water is at y = BYZ_SEA (-1.2) and the set's ground plane at -6 under it, so ship decks and the land are at
# y 0 and actors (who always stand at y 0) can stand on a warship. Ships point their bow to local -z. The city is behind (+z):
# the sea walls rise out of the water at z = BYZ_QUAY, land (y 0) behind them with houses, domed churches and the palace terrace.
BYZ_SEA, BYZ_QUAY = -1.2, 40
BYZ_STONE, BYZ_BRICK, BYZ_TERRA, BYZ_PURPLE, BYZ_GOLD, BYZ_BRONZE, BYZ_HULL = "#d8ccb0", "#a8503a", "#b8603a", "#5a1a6a", "#e8b830", "#c89850", "#4a3022"
BYZ_SKY = {"top": "#0a1232", "horizon": "#b8583a", "gradientHeight": 0.32, "haze": "#4a2a40", "hazeHeight": 0.05, "cloudLight": "#8a6080",
           "cloudDark": "#1a1830", "cloudCover": 0.25, "cloudScale": 1.3, "cloudSeed": 31}
BYZ_LOOK = {"sky": BYZ_SKY, "fog": {"color": "#241e36", "density": 0.0028},
            "lights": {"hemi": {"sky": "#8a98d8", "ground": "#4a2a24", "intensity": 1.5},
                       "key": {"color": "#c0ccff", "intensity": 1.1, "from": [0.45, 0.5, 0.75], "shadow": True}},
            "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.45, "radius": 0.8, "threshold": 0.85}, "ao": {"radius": 1.5, "intensity": 1},
                     "grade": {"saturation": 1.15, "contrast": 1.08, "lift": [0.0, 0.0, 0.02], "gain": [1.03, 1.0, 1.0], "gamma": 1, "vignette": 0.2}}}
SCENES["byz"] = dict(set="nightField", setParams={"ground": {"dark": "#1a2030", "light": "#222838", "straw": "#1a2030", "strawCount": 0, "repeat": 40},
                                                  "houses": {"count": 0}, "groundY": -6},
                     look="DAY_SUN", lookOverrides=BYZ_LOOK, shadow={"focus": [0, 0, -6], "extent": 50})
def SPAR(p0, p1, w=0.35, color="#5a3a26", **kw):
    """a straight beam (box) from world point p0 to p1 (oars, yards, levers, curling posts)"""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3)); L = math.sqrt(dx * dx + dy * dy + dz * dz)
    return P("box", [round((p0[i] + p1[i]) / 2, 3) for i in range(3)], [L + w * 0.5, w, w], color,
             rotY=math.degrees(math.atan2(-dz, dx)), rotZ=math.degrees(math.asin(max(-1, min(1, dy / L)))), **kw)
def _loc(x, z, yaw):
    rot = _rot(x, z, yaw)
    def Q(lx, y, lz, size, color, shape="box", ry=0, **kw):
        wx, wz = rot(lx, lz); return P(shape, [round(wx, 3), y, round(wz, 3)], size, color, rotY=yaw + ry, **kw)
    W3 = lambda lx, y, lz: (lambda a: [round(a[0], 3), y, round(a[1], 3)])(rot(lx, lz))
    return Q, W3
SIPHON_TIP = 19.0                                   # local z of the lion's mouth ahead of the bow tip is -(L/2 + 1.8)
def SIPHON_MOUTH(x, z, yaw=0, L=38):
    _, W3 = _loc(x, z, yaw); return W3(0, 1.68, -(L / 2 + 1.8))
def DROMON(x, z, yaw=0, L=38, W=12, hull=BYZ_HULL, stripe="#a8302a", sail="#e8dcc0", sail2="#a8302a", shields=("#a8302a", "#2a4a7a"),
           siphon=True, oars=12, lamps=True, sail_turn=32, burnt=False, pump=None, seed=1, emblem="cross"):
    """a Byzantine dromon (or, with siphon=False and other colours, an Arab warship): a long low galley, deck at y 0 (the sea is at
    BYZ_SEA), the bow toward local -z with a bronze ram, a curling sternpost, a rail hung with round shields, a bank of oars each side
    dipping into the sea, one mast (local z -8) with a lateen sail (stepped triangle) on a long slanting yard, sheeted sail_turn degrees
    off the hull so it reads from ahead. siphon: the Greek-fire siphon on the bow - a bronze tank over a glowing brazier (local z -13),
    a pump on its right with a lever pointing aft (the pumper stands at local (1.9, -9.9)), a bronze tube on trestles to a lion's head over the bow; the fire leaves SIPHON_MOUTH(x, z, yaw, L).
    pump = local frames where the lever flips (down, up, down, ...). burnt: a charred, holed sail and a scorched deck."""
    Q, W3 = _loc(x, z, yaw); import random; rr = random.Random(seed)
    mid, R2 = L - W, math.sqrt(2); dk = "#6a4a30" if not burnt else "#3a2a20"
    it = [Q(0, -1.65, 0, [W, 3.3, mid], hull, tex={"kind": "wood", "tile": 1.5}),
          Q(0, -0.08, 0, [W - 0.5, 0.2, mid], dk, tex={"kind": "wood", "tile": 1.0}),
          Q(0, -0.55, 0, [W + 0.06, 0.35, mid], stripe)]
    for sg in (-1, 1):                                                    # pointed bow and stern: a square turned 45 degrees
        it += [Q(0, -1.65, sg * mid / 2, [W / R2, 3.3, W / R2], hull, ry=45, tex={"kind": "wood", "tile": 1.5}),
               Q(0, -0.08, sg * mid / 2, [(W - 0.5) / R2, 0.2, (W - 0.5) / R2], dk, ry=45, tex={"kind": "wood", "tile": 1.0}),
               Q(0, -0.55, sg * mid / 2, [W / R2 + 0.05, 0.35, W / R2 + 0.05], stripe, ry=45)]
        for sx in (-1, 1):
            it.append(Q(sx * (W / 4 - 0.08), 0.5, sg * (mid / 2 + W / 4 - 0.08), [0.24, 1.0, W / R2], hull, ry=(sx * 45 if sg < 0 else -sx * 45)))
    for sx in (-1, 1):
        it.append(Q(sx * (W / 2 - 0.12), 0.5, 0, [0.24, 1.0, mid], hull))
        it.append(Q(sx * (W / 2 - 0.12), 1.04, 0, [0.34, 0.1, mid], "#8a6a48"))
        n = int(mid / 2.1)
        for k in range(n):                                                # shields hung on the rail, a boss on each
            lz = -mid / 2 + 1.0 + k * (mid - 2.0) / max(1, n - 1)
            it += [Q(sx * (W / 2 + 0.06), 0.45, lz, [0.72, 0.12, 0.72], shields[k % 2], shape="cyl", rotZ=90, segments=12),
                   Q(sx * (W / 2 + 0.14), 0.45, lz, [0.18], BYZ_GOLD, shape="ball", metal=0.3)]
        for k in range(oars):                                             # the oar bank: shafts out of oar ports into the sea
            lz = -mid / 2 + 1.6 + k * (mid - 3.2) / max(1, oars - 1)
            it += [Q(sx * (W / 2 + 0.02), -1.05, lz, [0.06, 0.34, 0.34], "#1a120c"),
                   SPAR(W3(sx * (W / 2 - 0.4), -0.95, lz), W3(sx * (W / 2 + 6.2), BYZ_SEA - 0.15, lz + 0.6), 0.15, "#8a6a48"),
                   Q(sx * (W / 2 + 6.3), BYZ_SEA - 0.05, lz + 0.62, [1.3, 0.1, 0.42], "#7a5a3c")]
    it.append(Q(0, -0.95, -(L / 2 + 1.4), [0.7, 0.7, 3.4], BYZ_BRONZE, metal=0.35, rough=0.4))          # the ram at the waterline
    stern = [(0, 0.3, L / 2 - 0.4), (0, 2.4, L / 2 + 0.5), (0, 4.4, L / 2 + 0.3), (0, 5.7, L / 2 - 0.6), (0, 6.0, L / 2 - 1.5)]
    for a, b in zip(stern, stern[1:]): it.append(SPAR(W3(*a), W3(*b), 0.5, hull))
    it.append(P("ball", W3(0, 5.95, L / 2 - 1.7), [0.38], BYZ_GOLD, metal=0.3))
    if not siphon:
        bow = [(0, 0.3, -(L / 2 - 0.4)), (0, 2.0, -(L / 2 + 0.3)), (0, 3.2, -(L / 2 + 0.2))]
        for a, b in zip(bow, bow[1:]): it.append(SPAR(W3(*a), W3(*b), 0.45, hull))
    # mast and lateen sail
    MZ = -8.0; it.append(Q(0, 8.6, MZ, [0.26, 17.2, 0.36], "#5a3a26", shape="cyl", tex="bark"))
    mx, mz = _rot(x, z, yaw)(0, MZ); S2 = _rot(mx, mz, yaw + sail_turn)
    sw = lambda u, y: [round(S2(0.45, u)[0], 3), y, round(S2(0.45, u)[1], 3)]
    T, F, B = (6.5, 19.5), (-12.5, 10.0), (3.6, 4.2)                       # (u along the sail, y): aft-high yard end, fore-low yard end, clew
    it.append(SPAR(sw(F[0] - 0.6, F[1] - 0.3), sw(T[0] + 0.6, T[1] + 0.3), 0.3, "#5a3a26"))
    pt = [sw(*T), sw(*F), sw(*B)]; cx_ = [round(sum(q[i] for q in pt) / 3, 3) for i in range(3)]; wx0, wx1 = S2(0, 0), S2(1.7, 0)
    it.append(P("sail", cx_, [max(q[i] for q in pt) - min(q[i] for q in pt) for i in range(3)], sail, pts=[[round(q[i] - cx_[i], 3) for i in range(3)] for q in pt],
                belly=[round(wx1[0] - wx0[0], 3), 0, round(wx1[1] - wx0[1], 3)], stripe=sail2, emblem=emblem, emblemColor=sail2 if emblem == "crescent" else BYZ_GOLD,
                burnt=burnt, seed=seed, soft=True, noCollide=True))
    # standing rigging: shrouds with ratlines each side, a forestay and a backstay
    for sx in (-1, 1):
        ft = [(sx * (W / 2 - 0.2), 1.05, MZ + dz) for dz in (-1.5, 0.0, 1.5)]
        for q in ft: it.append(SPAR(W3(*q), W3(0, 15.2, MZ), 0.07, "#4a3424", noCollide=True))
        for k in range(1, 9):
            t = k / 11.0; e_ = [[ft[j][i] + ((0, 15.2, MZ)[i] - ft[j][i]) * t for i in range(3)] for j in (0, 2)]
            it.append(SPAR(W3(*e_[0]), W3(*e_[1]), 0.05, "#5a4030", noCollide=True))
    it += [SPAR(W3(0, 16.6, MZ), W3(0, 1.2, L / 2 - 2), 0.07, "#4a3424", noCollide=True)]
    if siphon:
        it += [Q(0, 0.4, -13, [2.2, 0.8, 2.2], "#3a2a22", tex={"kind": "stone", "tile": 2}),
               Q(0, 0.82, -13, [1.9, 0.08, 1.9], "#ff6a2a", glow=1.6, flicker=0.3),
               Q(0, 2.0, -13, [1.05, 2.4, 1.1], BYZ_BRONZE, shape="cyl", metal=0.35, rough=0.4, segments=16),
               Q(0, 3.2, -13, [1.05, 0.7, 1.05], BYZ_BRONZE, shape="hemi", metal=0.35, rough=0.4),
               Q(0, 3.95, -13, [0.22], "#e0b860", shape="ball", metal=0.35),
               Q(0, 1.2, -13, [1.12, 0.16, 1.12], "#e0b860", shape="cyl", metal=0.35, segments=16),
               Q(0, 2.8, -13, [1.12, 0.16, 1.12], "#e0b860", shape="cyl", metal=0.35, segments=16),
               Q(0, 1.9, -16.4, [0.32, 6.8, 0.32], BYZ_BRONZE, shape="cyl", rotX=90, order="YXZ", metal=0.35, rough=0.4, segments=12)]
        for lz in (-15.0, -17.0, -19.0): it.append(Q(0, 1.9, lz, [0.42, 0.18, 0.42], "#e0b860", shape="cyl", rotX=90, order="YXZ", metal=0.35, segments=12))
        for lz, w_ in ((-15.6, 1.6), (-17.8, 1.0)): it += [Q(0, 0.78, lz, [w_, 1.56, 0.28], "#5a3a26", tex="wood"), Q(0, 1.55, lz, [0.7, 0.12, 0.5], "#3a2a1e")]
        hz = -(L / 2 + 1.0)                                               # the lion's head over the bow
        it += [Q(0, 1.95, hz + 0.45, [0.95, 0.5, 0.95], "#b8843a", shape="cyl", rotX=90, order="YXZ", metal=0.3, segments=10),     # mane
               Q(0, 1.95, hz, [1.05, 1.0, 1.0], BYZ_BRONZE, metal=0.35, rough=0.4),
               Q(0, 1.72, hz - 0.62, [0.62, 0.42, 0.5], BYZ_BRONZE, metal=0.35, rough=0.4),
               Q(0, 1.38, hz - 0.55, [0.58, 0.14, 0.56], "#a87a3a", metal=0.35),
               Q(0, 1.58, hz - 0.84, [0.4, 0.2, 0.12], "#1a0c06"),
               Q(0, 1.86, hz - 0.88, [0.2, 0.1, 0.06], "#2a1a12")]
        for sx in (-1, 1):
            it += [Q(sx * 0.26, 2.2, hz - 0.51, [0.17, 0.12, 0.06], "#ffcc40", glow=0.9),
                   Q(sx * 0.36, 2.55, hz + 0.05, [0.24, 0.3, 0.2], "#b8843a", metal=0.3),
                   Q(sx * 0.2, 1.5, hz - 0.86, [0.08, 0.16, 0.08], "#f4ecd8")]                               # fangs
        it += [Q(1.75, 1.15, -13, [0.3, 2.3, 0.32], BYZ_BRONZE, shape="cyl", metal=0.35, rough=0.4, segments=10),
               Q(0.95, 1.35, -13, [0.14, 1.2, 0.14], "#a87a3a", shape="cyl", rotZ=90, metal=0.35),
               Q(1.75, 2.55, -13, [0.2, 0.5, 0.2], "#5a3a26")]
        flips = sorted(pump or []); edges = [-10 ** 6] + flips + [10 ** 6]
        for k in range(len(edges) - 1):
            down = k % 2 == 1
            show = None if not flips else [edges[k], edges[k + 1]]
            if not flips and k > 0: break
            kw = {"show": show} if show else {}
            it.append(SPAR(W3(1.75, 2.75, -13), W3(1.75, 2.75 + (-0.55 if down else 0.65), -11.4), 0.16, "#5a3a26", **kw))   # the lever points aft: the pumper stands behind it
    if lamps:
        for sx in (-1, 1):
            it += [Q(sx * 4.4, 1.7, 10.5, [0.12, 3.4, 0.12], "#3a2a1e"), Q(sx * 4.4, 3.55, 10.5, [0.5, 0.6, 0.5], "#ffd890", glow=1.4, flicker=0.15),
                   Q(sx * 4.4, 3.95, 10.5, [0.62, 0.14, 0.62], "#2a1a12")]
    for k, (lx, lz) in enumerate(((-3.9, -5.2), (-3.3, -4.0), (-4.1, -3.0), (3.9, 4.2))):   # amphorae and a coil of rope
        it += [Q(lx, 0.75, lz, [0.42, 1.2, 0.3], "#b8704a", shape="cyl", segments=10), Q(lx, 1.45, lz, [0.16, 0.3, 0.22], "#a8603e", shape="cyl")]
    it += [Q(3.6, 0.15, 6.5, [0.85, 0.3, 0.85], "#c8a878", shape="cyl", tex="fabric")]
    return it
def ENEMY_SHIP(x, z, yaw=180, burnt=False, seed=2, sail="#efe6d0"):
    """an Arab (Umayyad) war galley: smaller, lighter hull, green-and-white shields, a cream sail with a green band, no siphon"""
    return DROMON(x, z, yaw, L=30, W=10, hull="#6a4a2e", stripe="#2e6a4a", sail=sail, sail2="#2e6a4a", shields=("#2e6a4a", "#e8e0d0"),
                  siphon=False, oars=10, lamps=False, burnt=burnt, seed=seed, emblem="crescent")
def BYZ_TOWER(x, z, w=7, h=17, d=7, lit=True):
    it = [P("box", [x, (h + 2) / 2 - 2, z], [w, h + 2, d], BYZ_STONE, tex={"kind": "stone", "tile": 3})]
    for yy in (3.5, 8.0, 12.5): it.append(P("box", [x, yy, z], [w + 0.12, 0.7, d + 0.12], BYZ_BRICK, tex={"kind": "grit", "tile": 2}))
    for k in range(4):
        for sx in (-1, 1): it.append(P("box", [x + sx * (w / 2 - 0.5), h + 0.6, z - d / 2 + 0.5 + k * (d - 1) / 3], [1.0, 1.2, 1.0], BYZ_STONE))
        it.append(P("box", [x - w / 2 + 0.5 + k * (w - 1) / 3, h + 0.6, z - d / 2 + 0.5], [1.0, 1.2, 1.0], BYZ_STONE))
    for yy in (6.0, 10.5, 14.8): it.append(P("box", [x, yy, z - d / 2 - 0.03], [0.6, 1.4, 0.1], "#ffb860" if lit else "#2a2220", glow=1.2 if lit else 0))
    return it
def SEA_WALL(x0, x1, z=BYZ_QUAY, h=11, lit=True, step=26):
    """the sea walls rising straight out of the water: pale stone with red brick bands, merlons, square towers every `step`"""
    L = x1 - x0; it = [P("box", [(x0 + x1) / 2, (h + 2) / 2 - 2, z + 2], [L, h + 2, 4], BYZ_STONE, tex={"kind": "stone", "tile": 3})]
    for yy in (2.5, 6.5): it.append(P("box", [(x0 + x1) / 2, yy, z - 0.02], [L, 0.6, 0.1], BYZ_BRICK))
    n = int(L / 2.2)
    for k in range(n): it.append(P("box", [x0 + 1.1 + k * 2.2, h + 0.5, z + 0.5], [1.1, 1.0, 1.0], BYZ_STONE))
    t = x0 + step / 2
    while t < x1: it += BYZ_TOWER(t, z + 1.5, lit=lit); t += step
    return it
def DOMED_CHURCH(x, z, s=1.0, dome="#8a929a", lit=True, half=True):
    """a Byzantine church: a pale cube, a windowed drum, a lead-grey dome with a gold cross, half-domes, lit arched windows"""
    it = [P("box", [x, 4.5 * s, z], [14 * s, 9 * s, 14 * s], BYZ_STONE, tex={"kind": "stone", "tile": 3}),
          P("box", [x, 2.2 * s, z], [14.15 * s, 0.6 * s, 14.15 * s], BYZ_BRICK),
          P("cyl", [x, 10.5 * s, z], [5.2 * s, 3 * s, 5.4 * s], BYZ_STONE, segments=16),
          P("hemi", [x, 12 * s, z], [5.4 * s, 4.6 * s, 5.4 * s], dome, metal=0.2, rough=0.5),
          P("box", [x, 17.4 * s, z], [0.3 * s, 1.8 * s, 0.3 * s], BYZ_GOLD, metal=0.3), P("box", [x, 17.8 * s, z], [1.1 * s, 0.3 * s, 0.3 * s], BYZ_GOLD, metal=0.3)]
    if half:
        for sx in (-1, 1): it.append(P("hemi", [x + sx * 7 * s, 9 * s, z], [3.6 * s, 3.2 * s, 5 * s], dome, metal=0.2, rough=0.5))
    for k in range(8):
        a = k / 8 * math.tau
        it.append(P("box", [x + math.sin(a) * 5.3 * s, 10.6 * s, z + math.cos(a) * 5.3 * s], [0.6 * s, 1.4 * s, 0.6 * s], "#ffc070" if lit else "#2a2220", glow=1.0 if lit else 0, rotY=math.degrees(a)))
    for k in range(3):
        for sz_ in (-1,):
            it.append(P("box", [x - 4 * s + k * 4 * s, 5 * s, z + sz_ * 7.05 * s], [1.2 * s, 2.6 * s, 0.1], "#ffc070" if lit else "#2a2220", glow=1.0 if lit else 0))
    return it
def BYZ_HOUSE(x, z, w=9, d=7, h=7, yaw=0, lit=True, seed=1):
    import random; rr = random.Random(seed)
    wall = rr.choice(["#e0d4bc", "#d8c8a8", "#e8dcc4", "#c8b490"])
    it = [P("box", [x, h / 2, z], [w, h, d], wall, tex={"kind": "grit", "tile": 4}, rotY=yaw)]
    rot = _rot(x, z, yaw)
    for k in range(int(w / 2.6)):
        for fl in range(int(h / 3.2)):
            if rr.random() < 0.55:
                wx, wz = rot(-w / 2 + 1.4 + k * 2.6, -d / 2 - 0.03)
                it.append(P("box", [wx, 2.0 + fl * 3.2, wz], [0.9, 1.3, 0.1], "#ffc070" if (lit and rr.random() < 0.7) else "#2a2220", glow=1.0 if lit else 0, rotY=yaw))
    return it + GABLE(x, h, z, w, d, yaw, BYZ_TERRA, wall, over=0.6)
def BYZ_CYPRESS(x, z, s=1.0, seed=1):
    import random; r = random.Random(seed)
    return [P("cyl", [x, 1.0 * s, z], [0.3 * s, 2 * s, 0.35 * s], "#3a2a1e", tex="bark"),
            P("cyl", [x + r.uniform(-0.2, 0.2), 6.5 * s, z], [0.2 * s, 10 * s, 1.5 * s], r.choice(["#24402a", "#2a462e", "#203a26"]), segments=8, flat=True)]
EX, EZ = -30.0, 58.0                               # the emperor's terrace behind the sea wall (the desk; the colonnade behind at EZ + 7)
def COLUMN(x, z, h=8, r=0.55):
    return [P("cyl", [x, 0.25, z], [r + 0.35, 0.5, r + 0.4], "#e8e2d6", segments=10), P("cyl", [x, h / 2 + 0.5, z], [r, h, r], "#ece6da", segments=12, rough=0.35),
            P("box", [x, h + 0.75, z], [1.6 * r + 0.6, 0.5, 1.6 * r + 0.6], BYZ_GOLD, metal=0.3)]
def DESK(x=EX, z=EZ, scroll=True, scroll_show=None, f_write=None):
    """the emperor's writing desk: dark wood with gold trim, an unrolled scroll held by two rolls, an inkpot, a quill, an oil lamp"""
    it = [P("box", [x, 2.1, z], [4.4, 0.24, 2.2], "#3a1e14", rough=0.4), P("box", [x, 2.0, z], [4.5, 0.1, 2.3], BYZ_GOLD, metal=0.3)]
    for lx in (-1.9, 1.9):
        for lz in (-0.85, 0.85): it.append(P("box", [x + lx, 1.0, z + lz], [0.3, 2.0, 0.3], "#2a140e"))
    kw = {"show": scroll_show} if scroll_show else {}
    if scroll:
        it += [P("box", [x, 2.25, z - 0.1], [2.2, 0.03, 1.5], "#efe2c0", tex={"kind": "fabric", "tile": 2, "strength": 0.3}, **kw),
               P("cyl", [x - 1.15, 2.3, z - 0.1], [0.12, 1.6, 0.12], "#d8c8a0", rotX=90, **kw), P("cyl", [x + 1.15, 2.3, z - 0.1], [0.12, 1.6, 0.12], "#d8c8a0", rotX=90, **kw)]
        for k in range(5): it.append(P("box", [x - 0.1 + (k % 2) * 0.15, 2.275, z - 0.6 + k * 0.24], [1.5 - (k % 3) * 0.3, 0.01, 0.07], "#3a2a40", **kw))
    it += [P("cyl", [x + 1.7, 2.4, z + 0.5], [0.2, 0.36, 0.22], "#1a1a22"), SPAR([x + 1.7, 2.45, z + 0.5], [x + 1.4, 3.25, z + 0.75], 0.05, "#f4f0e6"),
           P("cyl", [x - 1.7, 2.3, z + 0.55], [0.28, 0.16, 0.2], "#c89850", metal=0.3), P("ball", [x - 1.7, 2.55, z + 0.55], [0.12, 0.2, 0.12], "#ffd070", glow=2.0, flicker=0.2)]
    return it
def TERRACE(x=EX, z=EZ):
    """the palace terrace: a marble floor, a colonnade with purple hangings behind the desk, a gold-and-purple banner, lamp stands"""
    it = [P("box", [x, 0.05, z + 1], [22, 0.1, 16], "#d8d0c4", tex={"kind": "stone", "tile": 4})]
    for k in range(6):
        cx = x - 10 + k * 4; it += COLUMN(cx, z + 7)
        if k < 5: it.append(P("box", [cx + 2, 5.2, z + 7.3], [3.0, 7.6, 0.15], BYZ_PURPLE if k % 2 == 0 else "#7a2a7a", tex="fabric", double=True, hanging=True))
    it.append(P("box", [x, 9.6, z + 7], [24, 1.0, 1.6], "#e8e2d6"))
    for sx in (-1, 1):
        it += [P("cyl", [x + sx * 6.5, 1.8, z - 1.5], [0.1, 3.6, 0.1], "#8a6a3a", metal=0.3), P("cyl", [x + sx * 6.5, 3.7, z - 1.5], [0.45, 0.25, 0.3], BYZ_BRONZE, metal=0.3),
               P("ball", [x + sx * 6.5, 4.1, z - 1.5], [0.22, 0.4, 0.22], "#ffd070", glow=2.2, flicker=0.2)]
    return it
def FIRE_PATCH(x, z, r=1.6, pop=None, seed=1):
    """burning liquid floating on the sea: lacy glowing slicks just above the water, a hot heart (pop = local frame it catches)"""
    kw = {"pop": pop} if pop is not None else {}
    s_ = seed + int(abs(x * 7 + z * 13))
    return [P("foam", [x, BYZ_SEA + 0.05, z], [r * 3.4, 0.01, r * 2.6], "#e2470f", glow=0.75, opacity=0.95, flicker=0.3, seed=s_, noShadow=True, soft=True, **kw),
            P("foam", [x + 0.1 * r, BYZ_SEA + 0.08, z], [r * 1.8, 0.01, r * 1.4], "#ffa63c", glow=1.0, opacity=0.95, flicker=0.4, seed=s_ + 3, noShadow=True, soft=True, **kw)]
def SEA_FLAMES(points, size=(1.8, 3.4), lights=3, seed=1, on=None, y=BYZ_SEA):
    """flames standing on the water at each (x, z); only the first `lights` carry a light (render cost)"""
    import random; r = random.Random(seed); out = []
    for k, (fx, fz) in enumerate(points):
        v = FLAME(fx, y, fz, round(r.uniform(*size), 2), 14 if k < lights else 0)
        if on: v["on"] = list(on)
        out.append(v)
    return out
SKY_SEA = lambda sf: [dict(v, seaY=BYZ_SEA - 0.05) if v.get("type") == "landscape" else v for v in sf]   # SKY_SEA(sf["vfx"]) for the BYZ sky-dive
BYZ_E = [(4, -62, 172), (-28, -84, 196), (30, -96, 152), (-6, -124, 186), (54, -132, 164), (-52, -140, 194)]   # the Arab fleet (x, z, yaw)
def BYZ_HARBOUR(seed=1, avoid=(), burning=0, flagship=True, pump=None, mist=True, lights=True, time="night"):
    """Constantinople's sea front at night: the flagship dromon (centre (0, -4), bow at z -23, deck at y 0) with its siphon, two more
    dromons beside it, the Arab fleet out to sea (BYZ_E), the sea walls and towers at z = 40 with the city behind (houses, cypresses,
    domed churches, a great dome), the Asian shore's hills far out. burning: 0 = the battle far off (two distant ships ablaze),
    1 = also the nearest enemy (BYZ_E[0]) and the sea around it on fire, 2 = most of the Arab fleet burning."""
    rr = __import__("random").Random(seed); world = []
    if flagship: world += DROMON(0, -4, 0, pump=pump, seed=1)
    world += DROMON(-32, 8, -8, siphon=True, seed=2, sail_turn=-28) + DROMON(34, 12, 10, siphon=True, seed=3)
    for k, (ex, ez, ey) in enumerate(BYZ_E): world += ENEMY_SHIP(ex, ez, ey, burnt=(k == 0 and burning >= 2) or (k > 0 and burning >= 2 and k % 2 == 1) or (k >= 4), seed=10 + k)
    world += SEA_WALL(-170, 170)
    world += [P("box", [0, -1.5, BYZ_QUAY + 160], [700, 3, 320], "#6a6258")]                       # the land behind the wall (top at y 0)
    taken = [(-41, 49, -19, 68), (-102, 69, -78, 87), (58, 63, 82, 87), (-19, 100, 39, 140)]     # terrace, churches: no houses there
    free = lambda hx, hz, w, d: not any(hx + w / 2 > a and hx - w / 2 < c and hz + d / 2 > b and hz - d / 2 < e for a, b, c, e in taken)
    for k in range(26):
        hx = -150 + k * 12 + rr.uniform(-2, 2); hz = BYZ_QUAY + 16 + rr.uniform(0, 14); w = rr.uniform(8, 10.5)
        if free(hx, hz, w + 2, 9): world += BYZ_HOUSE(hx, hz, w, 7, rr.uniform(6, 12), 180, lit=True, seed=seed + k); taken.append((hx - w / 2 - 1, hz - 4.5, hx + w / 2 + 1, hz + 4.5))
    for k in range(14):
        cx = -140 + k * 21 + rr.uniform(-4, 4)
        if abs(cx - EX) > 14: world += BYZ_CYPRESS(cx, BYZ_QUAY + 8.5 + rr.uniform(0, 1.5), rr.uniform(0.9, 1.2), k)
    world += DOMED_CHURCH(-90, 78, 1.1) + DOMED_CHURCH(70, 75, 1.0) + DOMED_CHURCH(10, 120, 2.6, dome="#9aa0a8")
    for k in range(18):
        hx = -180 + k * 21 + rr.uniform(-3, 3); hz = BYZ_QUAY + 54 + rr.uniform(0, 30); w = rr.uniform(9, 12.5)
        if free(hx, hz, w + 2, 10): world += BYZ_HOUSE(hx, hz, w, 8, rr.uniform(8, 14), 180, lit=True, seed=seed + 40 + k); taken.append((hx - w / 2 - 1, hz - 5, hx + w / 2 + 1, hz + 5))
    world += TERRACE()
    for hx, hz, r_, h_ in [(-220, -340, 140, 40), (-40, -380, 170, 52), (160, -350, 150, 44), (330, -400, 160, 40)]:
        world.append(P("hemi", [hx, BYZ_SEA - 1, hz], [r_, h_, r_ * 0.45], rr.choice(["#2a3428", "#26302a", "#2e3a2c"]), flat=True))
    for k in range(14):
        world.append(P("box", [rr.uniform(-260, 300), 0.6 + rr.uniform(0, 0.3), -306 - rr.uniform(0, 12)], [0.9, 0.9, 0.3], "#ffb860", glow=1.6))   # far-shore lights
    v = [{"type": "water", "pos": [0, BYZ_SEA, -150], "size": [900, 500], "deep": "#0c1e38", "light": "#1e3a62", "line": "#7a9ac8", "lineAmount": 0.28,
          "glint": "#ffb070", "glintGain": 1.2, "scale": 0.36},
         props(world)]
    far = [(-6, -124), (54, -132)] if burning < 2 else []
    if burning >= 2: far = [(ex, ez) for ex, ez, _ in BYZ_E[1:]]
    for k, (fx, fz) in enumerate(far):
        v += SEA_FLAMES([(fx + dx, fz + dz) for dx, dz in ((0, 0), (2.5, 4), (-2, -5), (3, -9), (-3.5, 7))], (2.6, 4.6), 1, seed + k, y=0.2)
        v += SEA_FLAMES([(fx + dx, fz + dz) for dx, dz in ((7, 2), (-8, -3), (5, 11))], (1.6, 2.8), 0, seed + 7 + k)
        v.append(STEAM([fx, 6, fz], 6, 5.0, "#2a2226", 0.35, 3.0, 26))
    if burning >= 1:
        ex, ez, _ = BYZ_E[0]
        v += SEA_FLAMES([(ex + dx, ez + dz) for dx, dz in ((-1, 12), (2, 8), (-2, 3))], (2.4, 3.6), 2, seed + 30, y=0.2)
        v += SEA_FLAMES([(ex + dx, ez + dz) for dx, dz in ((-7, 14), (6, 13), (-8, 6), (8, 4), (-3, 19), (5, 21), (10, -2), (-9, -4))], (1.4, 2.6), 1, seed + 31)
        v.append(STEAM([ex, 4, ez + 6], 8, 4.0, "#2a2226", 0.35, 3.0, 22))
    if mist: v.append({"type": "groundfog", "area": [-90, -200, 90, -30], "count": 12, "size": 18, "opacity": 0.06, "color": "#6a5a7a", "y": BYZ_SEA + 0.6})
    if lights: v += [{"type": "lamp", "pos": [sx * 4.4, 3.6, 6.5], "color": "#ffc070", "light": 5, "reach": 12} for sx in (-1, 1)] if flagship else []
    return BYZ_AT_SUNSET(v, seed, burning) if time == "sunset" else v

# ---- the same harbour at sunset, with the premium finish (owner's pick 2026-12-21, after the SensBlox comparison): SCENES["byzsun"],
# BYZ_HARBOUR(..., time="sunset"), SKY_WORLD["byzsun"]; add BYZ_DECK(clear=actor and camera spots) and crowds=BYZ_CREWS(burning) to every shot
BYZ_SUN_LOOK = PREMIUM_LOOK("sunset")
SCENES["byzsun"] = dict(SCENES["byz"], lookOverrides=BYZ_SUN_LOOK)
SUN_GOLD, SUN_NAVY, SUN_RED = "#ffc860", "#1c2f5a", "#c0241c"
_SUNSET = {"#4a3022": "#8a5c3a", "#6a4a30": "#c8a070", "#e8dcc0": "#f4ead2", "#a8302a": "#c0241c", "#2a4a7a": "#1f4a8c", "#c89850": "#e0a040", "#8a6a48": "#b0824e",
           "#5a3a26": "#7a5030", "#6a4a2e": "#94663e", "#2e6a4a": "#1f7a50", "#e8b830": "#ffc860", "#2a3428": "#8a6a70", "#26302a": "#84666e", "#2e3a2c": "#907074", "#6a6258": "#b89a7c"}
GILT = "#ffb24a"                                   # gold that stays gold (not green) when it mirrors a blue sky
# ---- the premium asset kit (owner 2026-12-21: "make all our assets as close as possible lookalike as his"): the same build quality as the
# SensBlox reference (turned metal, gold bands, single leaves, packed shelves), our own designs. Shapes: src/engine/vfx/kit.ts, cloth.ts
def TURN(pos, profile, color, **kw):
    """a turned (lathe) piece: profile = [[radius, y], ...] from the bottom up"""
    R = max(q[0] for q in profile); ys = [q[1] for q in profile]
    return P("lathe", pos, [2 * R, max(ys) - min(ys), 2 * R], color, profile=[[round(a, 3), round(b, 3)] for a, b in profile], **kw)
def GOLD_RING(x, y, z, r, h=0.16):
    return TURN([x, y, z], [[r * 0.9, -h / 2], [r * 1.22, -h / 2], [r * 1.34, 0], [r * 1.22, h / 2], [r * 0.9, h / 2]], GILT, metal=1, rough=0.22, round=h * 0.3)
def POLE(x, z, h=8, r=0.16, y0=0, color="#24457e", finial=True):
    """a polished painted metal pole: a stepped gold foot, pairs of gold rings, a gold ball-and-spike finial"""
    it = [TURN([x, y0, z], [[0, 0], [r, 0], [r, h], [0, h]], color, metal=0.95, rough=0.3), TURN([x, y0, z], [[0, 0], [r * 2.1, 0], [r * 2.1, r * 0.7], [r * 1.5, r * 0.9], [r * 1.3, r * 2.2], [r, r * 2.6]], GILT, metal=1, rough=0.22)]
    for t in ([0.33, 0.66, 0.97] if h > 5 else [0.5, 0.96]): it += [GOLD_RING(x, y0 + h * t - r * 0.75, z, r, r), GOLD_RING(x, y0 + h * t + r * 0.75, z, r, r)]
    if finial: it.append(TURN([x, y0 + h, z], [[0, 0], [r * 1.5, 0], [r * 1.5, r * 0.5], [r * 0.6, r * 0.9], [r * 1.5, r * 1.9], [r * 1.75, r * 2.7], [r * 1.4, r * 3.6], [r * 0.5, r * 4.2], [r * 0.32, r * 5.4], [0, r * 7.4]], GILT, metal=1, rough=0.22, round=r * 0.35))
    return it
def SHIELD(x, y, z, r, color, rotY=0, rim=GILT, **kw):
    """a round shield facing local +z: a domed painted face, a rolled gold rim, a gold boss"""
    k = dict(rotX=90, rotY=rotY, order="YXZ", **kw)
    return [TURN([x, y, z], [[0, -0.05], [r * 0.95, -0.05], [r * 0.95, 0.03], [r * 0.7, 0.1 * r + 0.03], [r * 0.4, 0.19 * r + 0.03], [0, 0.22 * r + 0.03]], color, rough=0.42, round=0.06, **k),
            TURN([x, y, z], [[r * 0.86, -0.07], [r * 1.03, -0.07], [r * 1.08, 0.02], [r * 1.02, 0.1], [r * 0.9, 0.11], [r * 0.86, 0.04]], rim, metal=1, rough=0.24, round=0.03, **k),
            TURN([x, y, z], [[r * 0.3, 0.17 * r], [r * 0.3, 0.27 * r], [r * 0.17, 0.42 * r], [0, 0.48 * r]], rim, metal=1, rough=0.22, round=0.04, **k)]
def SPIRE(x, z, r=2.2, h=8, y0=0, roof="#1f4f63", wall="#efe4cc", roof_h=None):
    """a round turret: pale wall with gold bands and slim dark windows, a flared pointed roof with gold rings and a needle"""
    rh = roof_h or r * 3.6; y = y0 + h
    it = [TURN([x, y0, z], [[0, 0], [r, 0], [r, h - 0.9 * r], [r * 1.16, h - 0.55 * r], [r * 1.16, h], [0, h]], wall, rough=0.75),
          TURN([x, y, z], [[r * 1.36, 0], [r * 1.38, r * 0.05], [r * 1.0, r * 0.42], [r * 0.68, rh * 0.32], [r * 0.4, rh * 0.58], [r * 0.18, rh * 0.82], [r * 0.05, rh], [0, rh * 1.0]], roof, rough=0.38, metal=0.25, round=0.12),
          TURN([x, y, z], [[r * 0.055, rh * 0.98], [r * 0.12, rh * 1.0], [r * 0.12, rh * 1.05], [r * 0.03, rh * 1.09], [0, rh * 1.3]], GILT, metal=1, rough=0.22, round=0.02)]
    it += [GOLD_RING(x, y + 0.06 * r, z, r * 1.08, r * 0.16), GOLD_RING(x, y0 + h - 0.95 * r, z, r * 0.84, r * 0.14), GOLD_RING(x, y + rh * 0.32, z, r * 0.54, r * 0.09), GOLD_RING(x, y + rh * 0.6, z, r * 0.31, r * 0.08)]
    for k in range(8):
        a = k / 8 * math.tau; ca, sa = math.sin(a), math.cos(a)
        it.append(P("box", [round(x + ca * r * 1.0, 3), y0 + h - 1.75 * r, round(z + sa * r * 1.0, 3)], [r * 0.26, r * 0.95, 0.14], "#1c2433", rotY=math.degrees(a), rough=0.25))
        it.append(TURN([round(x + ca * r * 1.0, 3), y0 + h - 1.75 * r + r * 0.475, round(z + sa * r * 1.0, 3)], [[0, -0.07], [r * 0.13, -0.07], [r * 0.13, 0.07], [0, 0.07]], "#1c2433", rotX=90, rotY=math.degrees(a), order="YXZ", rough=0.25, round=0, segments=20))
    return it
JUDAS = ["#d8447e", "#c22f6a", "#ee6f9c", "#a82258", "#f58fb2"]        # the Judas tree: pink blossom all along the Bosphorus in spring
def TREE(x, z, R=3.2, H=8, colors=JUDAS, seed=1, count=4200, y0=0, **kw): return [P("tree", [x, y0, z], [R, H, R], "#5a3c28", colors=list(colors), seed=seed, count=count, soft=True, **kw)]
def CYPRESS_T(x, z, H=12, seed=1, count=1500, y0=0): return [P("tree", [x, y0, z], [H * 0.115, H, H * 0.115], "#4a3424", form="cypress", colors=["#2f5a3a", "#3c6b43", "#264a30", "#4a7a4c"], leaf=H * 0.022, seed=seed, count=count, soft=True)]
def URN(x, z, s=1.0, y0=0, color="#f0e8da"):
    """a turned stone urn with gold bands (put a tree in it: y0 = 1.5 * s)"""
    return [TURN([x, y0, z], [[0, 0], [0.52 * s, 0], [0.52 * s, 0.14 * s], [0.3 * s, 0.24 * s], [0.26 * s, 0.4 * s], [0.62 * s, 0.72 * s], [0.82 * s, 1.15 * s], [0.74 * s, 1.42 * s], [0.9 * s, 1.5 * s], [0.9 * s, 1.62 * s], [0.68 * s, 1.62 * s], [0.6 * s, 1.5 * s], [0, 1.5 * s]], color, rough=0.45, round=0.06 * s),
            GOLD_RING(x, y0 + 1.42 * s, z, 0.62 * s, 0.1 * s), GOLD_RING(x, y0 + 0.36 * s, z, 0.24 * s, 0.09 * s)]
def AMPHORA(x, z, s=1.0, y0=0, color="#c4744a", yaw=0):
    it = [TURN([x, y0, z], [[0, 0], [0.16 * s, 0], [0.2 * s, 0.08 * s], [0.42 * s, 0.7 * s], [0.44 * s, 0.95 * s], [0.3 * s, 1.22 * s], [0.13 * s, 1.36 * s], [0.12 * s, 1.6 * s], [0.2 * s, 1.7 * s], [0.2 * s, 1.78 * s], [0.1 * s, 1.78 * s], [0, 1.7 * s]], color, rough=0.6, round=0.05 * s),
          TURN([x, y0 + 0.92 * s, z], [[0.4 * s, -0.09 * s], [0.452 * s, -0.09 * s], [0.452 * s, 0.09 * s], [0.4 * s, 0.09 * s]], "#f0dcb8", rough=0.6, round=0.01)]
    for sg in (-1, 1):
        a = math.radians(yaw); q = lambda d: (round(x + sg * d * s * math.cos(a), 3), round(z - sg * d * s * math.sin(a), 3))
        (ax, az), (bx, bz) = q(0.36), q(0.13); it += [SPAR([bx, y0 + 1.52 * s, bz], [ax, y0 + 1.42 * s, az], 0.07 * s, color), SPAR([ax, y0 + 1.45 * s, az], [ax, y0 + 1.1 * s, az], 0.07 * s, color)]
    return it
def BOOKCASE(x, z, w=3.4, h=5.2, d=1.1, yaw=0, rows=4, scrolls=0.35, seed=1, wood="#8a5230"):
    """a gilt-trimmed case packed with books and scrolls, open toward local -z"""
    q = _rot(x, z, yaw); W3 = lambda lx, y, lz: [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)]; B = lambda lx, y, lz, size, c, **kw: P("box", W3(lx, y, lz), size, c, rotY=yaw, **kw)
    ih = h - 0.7; it = [B(0, h / 2, d / 2 - 0.05, [w, h, 0.1], "#5a3420"), B(0, 0.14, -0.04, [w + 0.16, 0.28, d + 0.1], wood), B(0, h - 0.12, -0.05, [w + 0.24, 0.24, d + 0.16], wood), B(0, h - 0.3, -d / 2 - 0.04, [w + 0.1, 0.07, 0.07], GILT, metal=1, rough=0.25)]
    for sx in (-1, 1): it += [B(sx * (w / 2 - 0.08), h / 2, 0, [0.16, h - 0.3, d], wood), B(sx * (w / 2 - 0.08), h / 2, -d / 2 - 0.02, [0.07, h - 0.6, 0.05], GILT, metal=1, rough=0.25)]
    for k in range(rows):
        y = 0.28 + ih * k / rows
        if k: it.append(B(0, y, 0, [w - 0.2, 0.1, d - 0.06], wood))
        it.append(P("books", W3(0, round(y + 0.05 + (ih / rows - 0.1) / 2, 3), 0.02), [w - 0.36, ih / rows - 0.12, d - 0.2], "#2a1a10", rotY=yaw + 180, rows=1, scrolls=scrolls, seed=seed * 10 + k))
    return it
def DRAPE(x, y, z, w=3, h=6, color=SUN_RED, yaw=0, emblem=True, point=False, seed=1):
    return [P("drape", [x, y, z], [w, h, 0.3], color, rotY=yaw, emblem=emblem, point=point, seed=seed, soft=True, noCollide=True)]
def CRATE(x, z, s=1.3, y=0, ry=0):
    return [P("box", [x, y + s / 2, z], [s, s, s], "#b88850", rotY=ry, tex={"kind": "wood", "tile": 0.9})] + \
           [P("box", [x, y + h, z], [s + 0.1, 0.18, s + 0.1], "#8a5e38", rotY=ry) for h in (0.09, s - 0.09)] + \
           [P("box", [x, y + s / 2, z], [0.2, s, s + 0.08], "#8a5e38", rotY=ry), P("box", [x, y + s / 2, z], [s + 0.08, s, 0.2], "#8a5e38", rotY=ry)]
def CASK(x, z, h=1.7, r=0.62):
    """a bellied barrel with gilt hoops"""
    b = lambda t: r * (0.84 + 0.2 * math.sin(math.pi * t))
    return [TURN([x, 0, z], [[0, 0.06 * h], [b(0) * 0.92, 0.06 * h], [b(0) * 0.92, 0]] + [[b(k / 12), h * k / 12] for k in range(13)] + [[b(1) * 0.92, h], [b(1) * 0.92, h * 0.94], [0, h * 0.94]], "#c08a54", tex={"kind": "wood", "tile": 1.6, "scale": 2}, round=0.02)] + \
           [TURN([x, h * t, z], [[b(t) * 0.94, -0.06], [b(t) + 0.03, -0.06], [b(t) + 0.03, 0.06], [b(t) * 0.94, 0.06]], SUN_GOLD, metal=1, rough=0.24, round=0.02) for t in (0.1, 0.3, 0.7, 0.9)]
def ROPE_COIL(x, z, r=0.75):
    return [P("cyl", [x + math.cos(t) * (r - 0.05 * k), 0.12 + 0.2 * k, z + math.sin(t) * (r - 0.05 * k)], [0.11, 0.42, 0.11], "#d8b880", rotX=90, rotZ=math.degrees(t), segments=8)
            for k in range(3) for t in [a / 14 * 2 * math.pi for a in range(14)]]
def SEA_BANNER(x, z, h=7.5, color=SUN_RED, yaw=0, emblem="cross", seed=1, size=(3.2, 2.0), y0=0):
    """a gold-knobbed pole with a waving swallow-tailed banner flying toward local +x"""
    return POLE(x, z, h, 0.15 * max(1, size[1] / 2.6), y0) + [P("flag", [x + 0.12, y0 + h - 0.35 - size[1] / 2, z], list(size), color, rotY=yaw, emblem=emblem, swallow=True, seed=seed, soft=True, noCollide=True)]
def SHIP_TRIM(x, z, yaw=0, L=38, W=12, post=SUN_NAVY):
    """gold beading along both rails, a row of painted posts with gold knobs, and white water along the hull"""
    Q, W3 = _loc(x, z, yaw); mid = L - W; it = []
    for sx in (-1, 1):
        it += [Q(sx * (W / 2 - 0.12), 1.14, 0, [0.42, 0.12, mid], SUN_GOLD, metal=1, rough=0.28), Q(sx * (W / 2 - 0.3), 0.35, 0, [0.1, 0.16, mid], SUN_GOLD, metal=1, rough=0.28)]
        for k in range(8):
            lz = -mid / 2 + 0.5 + k * (mid - 1) / 7
            px, _, pz = W3(sx * (W / 2 - 0.12), 0, lz)
            it += [Q(sx * (W / 2 - 0.12), 1.35, lz, [0.5, 0.55, 0.5], post, metal=0.6, rough=0.35), TURN([px, 1.62, pz], [[0, 0], [0.3, 0], [0.3, 0.08], [0.12, 0.14], [0.24, 0.32], [0.26, 0.46], [0.18, 0.62], [0, 0.7]], SUN_GOLD, metal=1, rough=0.22)]
        for k in range(9):
            lz = -mid / 2 + (k + 0.5) * mid / 9
            it.append(Q(sx * (W / 2 + 0.5 + 0.35 * (k % 2)), BYZ_SEA + 0.05 + 0.004 * k, lz, [3.4 + 0.7 * (k % 3), 0.01, 4.4], "#fff6ee", shape="foam", opacity=0.6, seed=k, noShadow=True, soft=True, noCollide=True))
    return it
def BYZ_DECK(clear=(), r=2.3, bow_banner=True):
    """the flagship's deck cargo, each group left out where someone (or the camera) in `clear` = [(x, z), ...] would touch it"""
    groups = [((-4.6, -13.4), CRATE(-4.6, -13.4) + CRATE(-4.5, -13.3, 0.9, 1.3, 20)), ((4.6, -12.4), CASK(4.6, -12.2)), ((3.4, -10.9), CASK(4.7, -10.5, 1.5, 0.55)),
              ((-3.3, -11.3), ROPE_COIL(-4.3, -10.9)), ((-4.7, -1.2), CRATE(-4.7, -0.9, 1.4, 0, 8)), ((-4.8, 1.0), CASK(-4.8, 1.0)), ((4.7, -2.6), CASK(4.7, -2.6)),
              ((4.6, -0.6), CRATE(4.6, -1.05, 1.0, 0, 14)), ((4.7, -7.0), ROPE_COIL(4.6, -6.6, 0.65)), ((-5.0, 7.5), SEA_BANNER(-5.0, 7.5, 8.5, SUN_NAVY, seed=4)), ((5.0, 7.5), SEA_BANNER(5.0, 7.5, 8.5, seed=5))]
    if bow_banner: groups += [((-5.0, -17.0), SEA_BANNER(-4.4, -17.6, seed=2)), ((4.6, -17.6), SEA_BANNER(4.2, -18.0, 7.0, SUN_NAVY, seed=3))]
    return sum((g for (gx, gz), g in groups if not any((gx - c[0]) ** 2 + (gz - c[1]) ** 2 < r * r for c in clear)), [])
def BYZ_CREWS(burning=0, seed=1, flagship=True):
    """people on every deck near enough to see: marines on the three dromons, Arab sailors on the nearest galleys (gone from the burning ones)"""
    out = []
    def on(x, z, yaw, lz, n, pal, hw=2.2, hl=2.7, **kw):
        cx, cz = _rot(x, z, yaw)(0, lz); out.append(crowd([round(cx - hw, 2), round(cz - hl, 2), round(cx + hw, 2), round(cz + hl, 2)], n, pal, yaw + 180, seed + len(out), ranks=2, **kw))
    on(-32, 8, -8, 4.5, 6, "byz", spears=0.3, cheer=0.3, mood="cheer"); on(34, 12, 10, 4.5, 6, "byz", spears=0.3, cheer=0.3, mood="cheer")
    if flagship: on(0, -4, 0, 12.6, 4, "byz", 2.2, 1.3, spears=0, cheer=0.4, mood="cheer")
    for k, (ex, ez, ey) in enumerate(BYZ_E[:4]):
        if burning >= 2 and (k == 0 or k % 2 == 1): continue
        on(ex, ez, ey, 5.0, 6, "arab", 2.2, 2.7, cheer=0.6 if burning and k == 0 else 0.2, spears=0.2, mood="panic" if burning and k == 0 else "worried")
    return out
def _finer(i):
    """one item of the night harbour -> its premium pieces"""
    sh, sz, c, pos = i["shape"], i["size"], i["color"], i["pos"]; t = i.get("tex")
    if sh == "cyl" and i.get("rotZ") == 90 and sz[0] == 0.72:            # a shield on the rail (drawn both ways round: the hull hides the back)
        return [dict(TURN(pos, [[0, -0.2], [0.3, -0.18], [0.52, -0.12], [0.7, -0.05], [0.7, 0.05], [0.52, 0.12], [0.3, 0.18], [0, 0.2]], c, rough=0.42, round=0.05), rotZ=90, rotY=i.get("rotY", 0), order=i.get("order", "XYZ")),
                dict(TURN(pos, [[0.62, -0.09], [0.74, -0.09], [0.8, 0], [0.74, 0.09], [0.62, 0.09]], SUN_GOLD, metal=1, rough=0.24, round=0.03), rotZ=90, rotY=i.get("rotY", 0), order=i.get("order", "XYZ"))]
    if sh == "cyl" and sz == [0.42, 1.2, 0.3]: return AMPHORA(pos[0], pos[2], 1.05)
    if sh == "cyl" and t == "fabric" and sz == [0.85, 0.3, 0.85]: return []   # (the old flat rope coil: the crew stands there)
    if sh == "cyl" and sz == [0.16, 0.3, 0.22]: return []                # (the neck of the old jar)
    if sh == "cyl" and i.get("flat") and sz[1] > 5 and sz[0] < 0.5: return CYPRESS_T(pos[0], pos[2], sz[1] * 1.2, seed=int(abs(pos[0])))
    if sh == "cyl" and t == "bark" and sz[1] < 3: return []              # (its trunk)
    if sh == "box" and isinstance(t, dict) and t.get("kind") == "stone" and sz[1] > 6: return [dict(i, tex={"kind": "flag", "tile": 5, "color2": "#c8b494"})]     # dressed blocks, not cobbles
    if sh == "hemi" and i.get("metal") == 0.2: return [dict(i, color="#5f8fa6", metal=0.55, rough=0.34)] + ([GOLD_RING(pos[0], pos[1] + 0.1, pos[2], sz[0] * 0.8, sz[0] * 0.07)] if sz[0] == sz[2] else [])
    if isinstance(t, dict) and t.get("kind") == "wood" and t.get("tile", 4) <= 1.5: return [dict(i, tex={"kind": "wood", "tile": 3.2 if t["tile"] == 1.0 else 4.0})]   # boards a hand wide, not splinters
    if i.get("hanging"): return DRAPE(pos[0], pos[1] + sz[1] / 2, pos[2], sz[0] + 0.3, sz[1], "#5a1a6a" if c == BYZ_PURPLE else "#8a1f4a", 180, seed=int(abs(pos[0])))
    if sh == "box" and sz == [22, 0.1, 16]: return [dict(i, color="#efd6bc", tex={"kind": "slab", "tile": 11, "color2": "#d9b596"})]
    if sh == "cyl" and c == "#ece6da": r_ = sz[0]; h_ = sz[1]; return [TURN([pos[0], pos[1] - h_ / 2, pos[2]], [[0, 0], [r_ * 1.12, 0], [r_ * 1.04, h_ * 0.3], [r_ * 0.9, h_], [0, h_]], "#f2eadc", rough=0.4)] + [GOLD_RING(pos[0], pos[1] + e * h_ / 2 - e * 0.3, pos[2], r_ * (0.78 if e > 0 else 0.92), 0.2) for e in (-1, 1)]
    return [i]
def BYZ_AT_SUNSET(v, seed, burning):
    rr = __import__("random").Random(seed + 77); out = []
    for x in v:
        if x["type"] == "water": x = dict(x, deep="#143252", light="#235478", line="#ffdcb8", lineAmount=0.0, foamAmount=0.0, glint="#ffd0a0", sky="#dc9c88", reflect=0.75, sunFrom=[0.6, 0.35, 0.7], sunColor="#ffd9a0")
        if x["type"] == "groundfog": x = dict(x, color="#ffcaa8", opacity=0.05)
        if x["type"] == "lamp": x = dict(x, light=x["light"] * 0.5)
        if x["type"] == "props": x = dict(x, items=[j for i in x["items"] if not (i["shape"] == "hemi" and i["size"][0] > 100)
                                                   for j in _finer(dict(i, color=_SUNSET.get(i["color"], i["color"]), **({"stripe": _SUNSET.get(i["stripe"], i["stripe"])} if i.get("stripe") else {})))])
        out.append(x)
    it = SHIP_TRIM(0, -4) + SHIP_TRIM(-32, 8, -8) + SHIP_TRIM(34, 12, 10) + SHIP_TRIM(*BYZ_E[0], L=30, W=10, post="#1f5a40")
    for k, (gx, gy, gz) in enumerate([(-9, 11, -34), (-5, 13.5, -40), (12, 12, -44), (16, 10, -38), (-16, 15, -60), (3, 17, -66), (22, 16, -72), (-22, 12, 10), (18, 14, 20), (-8, 16, 26)]):   # gulls
        d = rr.uniform(10, 18) * (1 if k % 2 else -1)
        it.append(P("gull", [gx, gy, gz], [rr.uniform(1.8, 2.6), 0.2, 1], "#fbf8f2", rotY=90 if d > 0 else -90, seed=k, soft=True, noCollide=True, noShadow=True, anim={"f0": 0, "f1": 240, "from": {"pos": [0, 0, 0]}, "to": {"pos": [d, 1.0, 0]}, "ease": "linear"}))
    for k in range(7):                                                    # a banner on every other sea-wall tower
        it += SEA_BANNER(-157 + k * 52, BYZ_QUAY - 0.5, 8.5, SUN_RED if k % 2 else SUN_NAVY, seed=k + 6, size=(6.0, 3.6), y0=17)
    if burning:                                                           # wreckage drifting between the ships
        for k in range(16):
            wx, wz = rr.uniform(-12, 16), rr.uniform(-54, -31)
            it.append(P("box", [wx, BYZ_SEA + 0.08, wz], [rr.uniform(1.0, 3.2), 0.16, rr.uniform(0.3, 0.6)], rr.choice(["#8a5c3a", "#6a4630", "#4a3224"]), rotY=rr.uniform(0, 180), rotX=rr.uniform(-5, 5), tex="wood", soft=True))
            if k % 5 == 0: it += [P("cyl", [wx + 1.4, BYZ_SEA + 0.12, wz + 0.9], [0.75, 0.12, 0.75], "#1f7a50", segments=16, soft=True), P("ball", [wx + 1.4, BYZ_SEA + 0.2, wz + 0.9], [0.2, 0.14, 0.2], SUN_GOLD, metal=1, rough=0.25, soft=True)]
    it += [P("hills", [-60, BYZ_SEA - 1, -350], [760, 58, 120], "#a87c74", color2="#d8a08c", seed=3, noShadow=True), P("hills", [140, BYZ_SEA - 1, -430], [900, 92, 130], "#b88a8a", color2="#e0ac9c", seed=8, noShadow=True)]
    for k in range(7):                                                    # turrets and blossom along the city front
        if k != 3: it += SPIRE(-150 + k * 50 + rr.uniform(-6, 6), BYZ_QUAY + 38 + rr.uniform(-3, 3), 2.6, 21 + rr.uniform(-3, 4), roof=("#1f4f63", "#8a2a24", "#24457e")[k % 3])
    for tx in (-131, -79, -53, 25, 51, 103, 129): it += SPIRE(tx, BYZ_QUAY + 1.8, 1.7, 5.5, 16.5, roof=("#1f4f63", "#8a2a24")[(tx // 26) % 2])     # on the sea-wall towers
    for tx, tz, R in ((-14, 50.5, 3.4), (12, 49.5, 3.0), (40, 51, 3.4), (-58, 50, 3.0), (-46, 54, 3.4)): it += TREE(tx, tz, R, R * 4.2, seed=int(tz + tx), count=2600, leaf=R * 0.1)
    x_, z_ = EX, EZ                                                       # the terrace: a woven rug, urns with blossom trees, cases of books and scrolls
    it.append(P("rug", [x_, 0.135, z_ + 0.6], [9.5, 0.07, 6.5], "#a81f1a", trim="#e8b048"))
    for sx in (-1, 1):
        it += BOOKCASE(x_ + sx * 4.0, z_ + 5.6, 3.5, 5.6, 1.1, 0, 4, 0.35, seed=3 + sx)
        it += URN(x_ + sx * 8.0, z_ + 1.5, 1.0) + TREE(x_ + sx * 8.0, z_ + 1.5, 1.9, 5.2, seed=5 + sx, count=3000, y0=1.4)
    out.append(props(it)); return out

# which sky-dive landscape goes with which world (SKYFALL(..., **SKY_WORLD["harbor"]))
SKY_WORLD = {"abbey": {"world": "abbey", "keep": 66, "town": 210}, "village": {"world": "japan"}, "villageNight": {"world": "japan", "night": True}, "harbor": {"world": "beach", "sea": HARBOR_EDGE - 6},
             "snowtown": {"world": "snow"}, "desert": {"world": "desert"}, "han": {"world": "han"},
             "byz": {"world": "byz", "night": True, "sea": 34}, "byzsun": {"world": "byz", "night": False, "sea": 34}}   # BYZ: also set the landscape's "seaY" to BYZ_SEA - 0.05 (see SKY_SEA)

# ---------------------------------------------------------------- on-screen callouts (reference 3, style/reference_xKDHbRca_gk.md)
# Every key number / material / verdict gets a 2D graphic ON ITS WORD, with its own pop sound: oversized numbers, label cards,
# slammed stamps, check / cross badges. Put "callouts": CALLOUTS in the story dict. x, y = fractions of the 1080x1920 frame
# ---------------------------------------------------------------- MOTION KIT (owner approved 2026-12-22; rules: style/PREMIUM_SKILLSET.md, study: style/reference_94Vk_o0FM-o.md)
def FLY(points, fov=WIDE, shake=None):
    """one flowing camera flight through several (pos, target) or (pos, target, u) points, no stop at a point: door to door, between buildings,
    down a stairwell. u = share of the shot (0..1) at which it is there; without u the points are spread by distance, so the speed stays even"""
    d = [0.0]
    for a, b in zip(points, points[1:]): d.append(d[-1] + max(0.1, math.dist(a[0], b[0])))
    keys = [{"u": round(p[2] if len(p) > 2 else d[i] / d[-1], 4), "pos": list(p[0]), "target": list(p[1])} for i, p in enumerate(points)]
    return {"fov": fov, "keys": keys, "fly": True, **({"shake": shake} if shake else {})}
def PLUNGE(x, z, y0, y1, end, end_target, start=None, start_target=None, u=(0.18, 0.6), fov=WIDE, shake=None):
    """the drop between floors: look at the top set, tip over the edge, fall down the shaft at (x, z) from height y0 to y1 past every storey, and settle
    on the bottom set in the same shot (use instead of a cut when the story goes from the top to the bottom of something). Add WHOOSH at u[0]"""
    s, st = start or (x, y0 + 4, z + 9), start_target or (x, y0 + 3, z - 8)
    return FLY([(s, st, 0), ((x, y0 + 3.4, z + 0.6), (x, y0 - 8, z - 1.2), u[0]), ((x, (y0 + y1) / 2, z), (x, y1 - 6, z - 1.6), sum(u) / 2 - 0.02),
                ((x + (end[0] - x) * 0.5, y1 + 7.2, z + (end[2] - z) * 0.5), (end_target[0], y1 + 1.6, end_target[2]), u[1]), (end, end_target, 1)], fov, shake)
def HOVER(items, height=0.18, period=54, phase=0.0, turn=0):
    """badges, relics and floating signs: a slow bob; turn = degrees per frame of slow spin (round things only: text has to stay readable)"""
    return [dict(i, bob=[height, period, phase], **({"spin": turn} if turn else {})) for i in items]
def _span(items, k): return min(i["pos"][k] - (i["size"][k] / 2 if k < len(i["size"]) and i["shape"] == "box" else 0) for i in items), max(i["pos"][k] + (i["size"][k] / 2 if k < len(i["size"]) and i["shape"] == "box" else 0) for i in items)
def SWAY(items, deg=3, period=70, phase=0.0, hook=None):
    """hanging things (lamps, signs, buckets): all items swing as one from the hook (default: the top of the group)"""
    c = hook or [sum(_span(items, 0)) / 2, max(i["pos"][1] + (i["size"][1] / 2 if i["shape"] in ("box", "cyl") and len(i["size"]) > 1 else 0) for i in items), sum(_span(items, 2)) / 2]
    return [dict(i, rock={"about": [round(v, 3) for v in c], "deg": deg, "period": period, "phase": phase}) for i in items]
def WOBBLE(items, deg=5, period=16, phase=0.0, hold=None):
    """things carried or stacked (a tower of books, a full tray, a jar on a head): the pile rocks both ways about where it is held (default: its foot)"""
    c = hold or [sum(_span(items, 0)) / 2, min(i["pos"][1] for i in items), sum(_span(items, 2)) / 2]
    return [dict(i, rock={"about": [round(v, 3) for v in c], "deg": deg, "period": period, "phase": phase, "both": True}) for i in items]
def BOOK_PILE(n=5, seed=1, w=1.7, d=1.2, colors=("#8e1f1c", "#1f5f6a", "#1d2f5a", "#a8622a", "#2e6a4a", "#6a3f7c")):
    """a leaning tower of books built round (0, 0, 0): put it in HELD(...) or on a table, WOBBLE it when somebody carries it"""
    r = __import__("random").Random(seed); it = []; y = 0.0
    for k in range(n):
        h = r.uniform(0.24, 0.4); a = r.uniform(-14, 14); x = r.uniform(-0.12, 0.12); c = colors[(k * 2 + seed) % len(colors)]
        it += [P("box", [x, y + h / 2, 0], [w, h, d], c, rotY=a, rough=0.5), P("box", [x + 0.05, y + h / 2, 0.02], [w - 0.02, h * 0.66, d + 0.02], "#f0e4c6", rotY=a)]; y += h
    return it
def WINGS(x, y, z, S=5, yaw=0, color="#fbf7ee", color2="#a9c6de", flap=16, beat=26, seed=1):
    """a pair of wings on the back of someone standing at (x, z) facing yaw; y = the shoulders (3.6 on the ground). flap 0 = held still"""
    r = math.radians(yaw); bx, bz = x - 0.72 * math.sin(r), z - 0.72 * math.cos(r)
    return [P("wing", [bx + sd * 0.35 * math.cos(r), y, bz - sd * 0.35 * math.sin(r)], [S], color, color2=color2, side=-sd, rotY=yaw + 180, flap=flap, beat=beat, seed=seed + (sd > 0), soft=True, noCollide=True) for sd in (1, -1)]
def OPEN_BOOK(x, y, z, w=3, h=4.2, t=0.5, yaw=0, tilt=-62, flips=0, f0=0, f1=30, lines=(), color="#7a1f1a"):
    """a big open book; tilt -90 = flat on a table, -62 = on a lectern, 0 = upright. flips pages turn between f0 and f1 (sound: snd("whoosh_quick") per few pages),
    then lines = [dict(text=, side=-1|1, y=0.25, h=0.35, color=, f=)] write themselves in ink"""
    return [P("flipbook", [x, y, z], [w, h, t], color, rotX=tilt, rotY=yaw, order="YXZ", flips=flips, f0=f0, f1=f1, lines=[dict(l) for l in lines], name="BOOK")]
def NUMBER_REEL(x, y, z, values, final=0, f0=0, f1=45, w=2.4, h=2.4, yaw=0, turns=None, color="#24457e", colors=None, windows=1, glow=0.0):
    """a counter whose drum spins, clicks and locks on values[final] at frame f1 (put snd("click") on the last values, snd("thud") and HIT(f1) at the stop). For several digits
    pass final as a list, one window each, stopping one after another (6 frames apart)"""
    r = math.radians(yaw); fin = list(final) if isinstance(final, (list, tuple)) else [final]; n = len(fin); W = n * w + (n + 1) * 0.35; it = []
    N = len(values); R = h * 1.03; at_ = lambda lx, lz: [round(x + lx * math.cos(r) + lz * math.sin(r), 3), round(z - lx * math.sin(r) + lz * math.cos(r), 3)]
    def box(lx, ly, lz, size, c, **k): q = at_(lx, lz); it.append(P("box", [q[0], y + ly, q[1]], size, c, rotY=yaw, name="REEL", **k))
    side = R - h * 0.46                                                         # the plates over and under the window hide the rest of the drum
    for sg in (-1, 1):
        box(0, sg * (h * 0.46 + side / 2 + 0.06), R * 0.56, [W, side + 0.12, R * 0.62], color, rough=0.4)
        box(0, sg * h * 0.5, R * 0.9, [W * 0.99, 0.16, 0.14], GILT, metal=0.9, rough=0.3); box(0, sg * (R + 0.12), R * -0.1, [W + 0.3, 0.26, R * 2.1], GILT, metal=0.9, rough=0.3)
    for k in range(n + 1): box(-W / 2 + 0.175 + k * (w + 0.35), 0, R * 0.38, [0.35, R * 2.05, R * 1.02], color, rough=0.4)
    box(0, 0, -R * 0.62, [W, R * 2.05, R * 1.0], color, rough=0.4)
    for k, v in enumerate(fin):
        q = at_(-W / 2 + 0.35 + w / 2 + k * (w + 0.35), 0); it.append(P("reel", [q[0], y, q[1]], [w, h], "#f4ead2", rotY=yaw, values=[str(u) for u in values], final=v, f0=f0, f1=f1 + 6 * k, turns=turns or N * 3 + k * 2, colors=colors or {}, glow=glow, name="REEL", noCollide=True))
    return it
def TUMBLE(items, f0, f1, move, turns=(1, 0.5, 0.25), ease="in"):
    """thrown or falling things: from their place at frame f0 along move (dx, dy, dz) to f1, turning over and over as one body (turns about x, y, z;
    end on quarter turns, 0.25 steps, so a box lands flat)"""
    c = [round((min(i["pos"][k] for i in items) + max(i["pos"][k] for i in items)) / 2, 3) for k in range(3)]
    return [dict(i, anim={"f0": f0, "f1": f1, "ease": ease, "about": c, "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": list(move), "rot": [t * 360 for t in turns]}}) for i in items]
def SLIDEOFF(items, f0, edge, half, high, slide=16, tip=62, start=0.0, floor=0.0, g=0.09, spin=1.0):
    """a heavy thing (a house, a statue) leaves a deck the way it would: it slides out along +x until its weight is past the edge (slide frames),
    tips over that edge, slips off at `tip` degrees and falls free, still turning. edge = x of the deck's rim, half = half its width along x,
    high = height of its centre of weight over the floor, start = speed it already has (studs a frame: it was hit)"""
    c = [round((min(i["pos"][k] for i in items) + max(i["pos"][k] for i in items)) / 2, 3) for k in range(3)]; c[1] = floor + high
    need = max(0.1, edge + 0.25 * half - c[0]); K = [[f0, 0, 0, 0, 0]]
    acc = 2 * (need - start * slide) / slide ** 2; f = 0
    if acc < 0: slide = need / start; acc = 0
    while f < slide: f += 1; t = min(f, slide); K.append([f0 + f, start * t + acc * t * t / 2, 0, 0, 0])
    v = min(max(0.55, start), start + acc * slide); a, w, out = 0.0, start * 1.2, need                     # over the rim: turn about it, the floor of the thing resting on the edge
    while a < tip and f < slide + 40:
        f += 1; w = min(w + 0.32 + 0.012 * a, 5.0); a += w; out += v * 0.5; r = math.radians(a); d = c[0] + out - edge
        K.append([f0 + f, edge + d * math.cos(r) + high * math.sin(r) - c[0], floor - d * math.sin(r) + high * math.cos(r) - c[1], 0, -a])
    vx, vy, w = (K[-1][k] - K[-2][k] for k in (1, 2, 4)); x, y, an = K[-1][1], K[-1][2], K[-1][4]
    for _ in range(60): f += 1; vy -= g; x += vx; y += vy; an += w * spin; K.append([f0 + f, x, y, 0, an])
    K = [[round(v, 2) for v in k] for n, k in enumerate(K) if n % 2 == 0 or n == len(K) - 1]
    return [dict(i, fall={"about": c, "keys": K}) for i in items]
def BREAKOFF(groups, hinge, f0, tilt=(16, 34), g=0.1):
    """a piece of deck with houses on it cracks at its inner edge (hinge = x, y), hangs, swings down as ONE body, tears loose and falls; then each group
    (a list of items; the deck first) keeps its own turning and drifts apart, so nothing ever hovers. tilt = (frames, degrees) before it tears"""
    out = []
    for n, items in enumerate(groups):
        c = [round((min(i["pos"][k] for i in items) + max(i["pos"][k] for i in items)) / 2, 3) for k in range(3)]; rx, ry = c[0] - hinge[0], c[1] - hinge[1]; K = [[f0, 0, 0, 0, 0]]
        for f in range(1, tilt[0] + 1):
            a = tilt[1] * (f / tilt[0]) ** 2.4 + (1.2 if f < 6 else 0) * math.sin(math.pi * f / 6); r = math.radians(a)          # a jolt first, then it goes
            K.append([f0 + f, rx * math.cos(r) + ry * math.sin(r) - rx, -rx * math.sin(r) + ry * math.cos(r) - ry, 0, -a])
        vx, vy, w = (K[-1][k] - K[-2][k] for k in (1, 2, 4)); x, y, z, an = K[-1][1], K[-1][2], 0, K[-1][4]; vx += 0.12 + 0.1 * (n > 0) + 0.03 * n; vz = 0 if n == 0 else 0.05 * ((n % 3) - 1); w *= (0.45, 1.0, 1.35, 0.8, 1.2)[n % 5]
        for f in range(tilt[0] + 1, tilt[0] + 60):
            vy -= g * (1 if n == 0 else 0.93); x += vx; y += vy; z += vz; an += w; K.append([f0 + f, x, y, z, an])
        K = [[round(v, 2) for v in k] for m, k in enumerate(K) if m % 2 == 0 or m == len(K) - 1]; out += [dict(i, fall={"about": c, "keys": K}) for i in items]
    return out
def TEXT3D(x, y, z, text, h=0.8, max_w=0, color="#f4ead2", yaw=0, depth=0.08, **kw):
    """solid letters that belong to the world, facing +z before yaw"""
    return P("text", [x, y, z], [h, max_w, depth], color, text=text, rotY=yaw, **kw)
def SIGN(x, y, z, text, w=6, h=1.8, yaw=0, board="#5a3a24", color="#ffd890", frame=GILT, tex="wood", glow=0.0, posts=False, name="SIGN"):
    """a board with raised letters and a frame (shop signs, arena boards, maps, warnings): what a callout says, built into the set. posts=True stands it on the ground"""
    r = math.radians(yaw); at_ = lambda lx, lz: (x + lx * math.cos(r) + lz * math.sin(r), z - lx * math.sin(r) + lz * math.cos(r)); it = []
    def box(lx, ly, lz, size, c, **k): px, pz = at_(lx, lz); it.append(P("box", [px, y + ly, pz], size, c, rotY=yaw, name=name, **k))
    box(0, 0, 0, [w, h, 0.22], board, **({"tex": {"kind": tex, "tile": 3}} if tex else {}))
    for sx, sy, size in [(0, h / 2, [w + 0.3, 0.18, 0.34]), (0, -h / 2, [w + 0.3, 0.18, 0.34]), (w / 2, 0, [0.18, h, 0.34]), (-w / 2, 0, [0.18, h, 0.34])]: box(sx, sy, 0, size, frame, metal=0.7, rough=0.35)
    px, pz = at_(0, 0.12); it.append(TEXT3D(px, y, pz, text, h * 0.5, w * 0.86, color, yaw, 0.09, glow=glow, name=name))
    if posts:
        for sx in (-w * 0.38, w * 0.38): box(sx, -(y + h / 2) / 2, -0.2, [0.3, y - h / 2 + h, 0.3], board)
    return it
def BADGE(x, y, z, text, color="#b478ff", r=0.9, phase=0.0, rim=GILT):
    """a floating medal over a head or a thing (a rank, a question mark, a number): hovers gently, always faces +z"""
    c = P("cyl", [x, y, z], [r, 0.22], color, rotX=90, segments=40, metal=0.3, rough=0.35, name="BADGE", noShadow=True)
    ring = P("cyl", [x, y, z - 0.03], [r * 1.14, 0.18], rim, rotX=90, segments=40, metal=0.8, rough=0.3, name="BADGE", noShadow=True)
    return HOVER([ring, c, TEXT3D(x, y, z + 0.1, text, r * 1.05, r * 1.5, "#ffffff", glow=0.25, name="BADGE", noShadow=True)], 0.16, 54, phase)

# ---------------------------------------------------------------- LUSH WORLDS (2026-12-22): the ready-made places filled up to the premium standard
def _heap(x, z, w, h, d, color=SNOW, seed=1):
    """a drift of snow or sand against something: overlapping soft mounds"""
    r = __import__("random").Random(seed); return [P("ball", [x + r.uniform(-0.4, 0.4) * w, h * 0.12, z + r.uniform(-0.3, 0.3) * d], [w * r.uniform(0.3, 0.5), h * r.uniform(0.6, 1.0), d * r.uniform(0.35, 0.55)], color, detail=3, rough=1, soft=True) for _ in range(5)]
def BUNTING(x0, x1, y, z, n=14, colors=("#c0382a", "#f2e6c8", "#1f5a7a", "#e0a030"), sag=1.1, z1=None):
    """little flags on a rope from (x0, z) to (x1, z1)"""
    z1 = z if z1 is None else z1; it = []; pt = lambda u: [x0 + (x1 - x0) * u, y - sag * 4 * u * (1 - u), z + (z1 - z) * u]; yaw = -math.degrees(math.atan2(z1 - z, x1 - x0))
    for k in range(n):
        a, b = pt(k / n), pt((k + 1) / n); m = pt((k + 0.5) / n)
        it.append(P("box", m, [math.dist(a, b) * 1.02, 0.05, 0.05], "#5a4634", rotY=yaw, rotZ=math.degrees(math.atan2(b[1] - a[1], math.hypot(b[0] - a[0], b[2] - a[2]))), order="YXZ", noShadow=True, noCollide=True))
        it.append(P("cyl", [m[0], m[1] - 0.45, m[2]], [0.42, 0.8, 0.0], colors[k % len(colors)], segments=3, rotY=yaw + 0, noCollide=True, soft=True, sway=[7, 40 + k % 5 * 4, k * 0.13]))
    return it
def RUG(x, z, w=5, d=3.2, color="#a81f1a", trim="#e8b048", yaw=0, y=0.05): return [P("rug", [x, y, z], [w, 0.07, d], color, trim=trim, rotY=yaw, soft=True, noCollide=True)]
def BASKET(x, z, r=0.6, h=0.7, fill="#c8542a", y=0):
    import random; q = random.Random(int(x * 7 + z * 13)); return [TURN([x, y, z], [[0, 0], [r * 0.72, 0], [r * 0.95, h * 0.6], [r, h], [r * 1.08, h * 1.04], [r * 0.94, h * 1.04], [r * 0.9, h * 0.8], [0, h * 0.8]], "#b8894e", tex={"kind": "fabric", "tile": 0.8})] + \
        [P("ball", [x + q.uniform(-0.55, 0.55) * r, y + h * (0.9 + 0.16 * q.random()), z + q.uniform(-0.55, 0.55) * r], [r * 0.3], fill, detail=2, rough=0.55) for _ in range(9)]
def FOOT(i, pad=0.0):
    """the ground a prop stands on: (x0, z0, x1, z1), or None when people can pass (soft, flat, or above their heads)"""
    sz, (x, y, z), sh = i["size"], i["pos"], i["shape"]
    if i.get("soft") or i.get("noCollide") or i.get("backdrop"): return None
    if sh in ("tree", "lathe"): w, h, d, y0 = 2 * sz[0], sz[1], 2 * sz[-1], y
    elif sh == "cyl": w = d = 2 * max(sz[0], sz[2] if len(sz) > 2 else sz[0]); h = sz[1]; y0 = y - h / 2
    elif sh in ("ball", "hemi"): w, h, d = 2 * sz[0], 2 * (sz[1] if len(sz) > 1 else sz[0]), 2 * (sz[2] if len(sz) > 2 else sz[0]); y0 = y - h / 2
    elif sh == "box": w, h, d = sz; y0 = y - h / 2
    else: return None
    if i.get("rotZ") or i.get("rotX"): m = max(h, w) if i.get("rotZ") else w; d = max(h, d) if i.get("rotX") else d; y0 = min(y0, y - w / 2); h = max(h, w) if i.get("rotZ") else h; w = m
    if y0 > 5.6 or y0 + h < 0.12: return None
    a = math.radians(i.get("rotY", 0)); c, q = abs(math.cos(a)), abs(math.sin(a)); W, D = (w * c + d * q) / 2 + pad, (w * q + d * c) / 2 + pad
    return (x - W, z - D, x + W, z + D)
def _hit(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
def PLACE(group, busy, reach=6.0):
    """slide a group of props to the nearest free ground (busy = footprints already taken); nothing free within reach = leave it out"""
    f = [q for q in (FOOT(i, 0.08) for i in group) if q]
    for k in range(0, 260):
        r = reach * k / 260; a = k * 2.4; dx, dz = r * math.cos(a), r * math.sin(a)
        if not any(_hit((q[0] + dx, q[1] + dz, q[2] + dx, q[3] + dz), b) for q in f for b in busy):
            return [dict(i, pos=[round(i["pos"][0] + dx, 3), i["pos"][1], round(i["pos"][2] + dz, 3)]) for i in group] if k else group
    return []
def CROWD_AT(crowd, busy):
    """give every member of a crowd a free place between the props (and off the characters' spots) inside its area; members who don't fit stay home"""
    r = __import__("random").Random(crowd.get("seed", 1) * 31 + 5); x0, z0, x1, z1 = crowd["area"]; got = []
    for _ in range(4000):
        if len(got) >= crowd["count"]: break
        x, z, yaw = r.uniform(x0, x1), r.uniform(z0, z1), crowd.get("facing", 0) + r.uniform(-16, 16); a = math.radians(yaw); c, q = abs(math.cos(a)), abs(math.sin(a))
        W, D = 2.12 * c + 1.0 * q, 2.12 * q + 1.0 * c; me = (x - W, z - D, x + W, z + D)
        if not any(_hit(me, b) for b in busy) and not any(_hit(me, g[1]) for g in got): got.append(([round(x, 2), round(z, 2), round(yaw, 1)], me))
    busy.extend(g[1] for g in got)
    return {**crowd, "count": max(1, len(got)), **({"spots": [g[0] for g in got]} if got else {})}
def LUSH(name, seed=1, avoid=(), burn=0):
    """a ready-made world at the premium standard -> (vfx list, crowds). name: "harbor" | "snowtown" | "desert". Characters stand round (0, 0);
    avoid = [(x, z, r)] keeps their places clear. S(..., PREMIUM(name, time), actors, camera, vfx=v, crowds=c)"""
    RICH[0] = True
    try: v = {"harbor": HARBOR, "snowtown": SNOWTOWN, "desert": DESERT}[name](seed, avoid=avoid)
    finally: RICH[0] = False
    rr = __import__("random").Random(seed * 7 + 1); free = lambda x, z, r=1.2: all(math.hypot(x - a, z - b) > r + c for a, b, c in avoid); it = []; crowds = []
    for x in v:                                                                  # drop the cartoon far shore, then finer materials on what stays
        if x.get("type") == "props": x["items"] = [i for i in x["items"] if not (abs(i["pos"][2]) > 150 and i["shape"] in ("hemi", "box")) and not (i["shape"] == "box" and i["size"][2] == 90)]
    busy = [f for x in v if x.get("type") == "props" for f in map(FOOT, x["items"]) if f] + [(a - c, b - c, a + c, b + c) for a, b, c in avoid]
    def put(g): r_ = PLACE(g, busy); busy.extend(f for f in map(FOOT, r_) if f); return r_
    if name == "harbor":
        E = HARBOR_EDGE; v[0].update(kind="slab", tile=9, color="#d2c2ae", color2="#a89888", wear=0.8, wet=0.1)
        for k in range(26):                                                      # the town across the bay
            hx, hz, w_ = -150 + k * 12 + rr.uniform(-4, 4), -238 - rr.uniform(0, 16), rr.uniform(7, 11); hh = rr.uniform(7, 14); c_ = rr.choice(HARBOR_WALLS)
            it += [P("box", [hx, hh / 2, hz], [w_, hh, 7], c_, noShadow=True), P("cyl", [hx, hh + 1.7, hz], [0.0, 3.6, w_ * 0.78], rr.choice(["#a8482e", "#8a3a2a", "#b85a38"]), segments=4, rotY=45, flat=True, noShadow=True)] + \
                  [P("box", [hx + a * w_ * 0.26, hh * b, hz + 3.6], [w_ * 0.16, 1.5, 0.2], "#4a4640", noShadow=True) for a in (-1, 0, 1) for b in (0.3, 0.68)]
        it += [P("hills", [-40, -2, -330], [900, 62, 130], "#7a7e62", color2="#a89a84", seed=4, noShadow=True), P("hills", [120, -2, -430], [1100, 104, 150], "#8a8a92", color2="#b8a8a4", seed=9, noShadow=True)]
        it += put(STALL(-13.5, -10.5, 62, "#1f4a7a", "#f4ead8", 4)) + put(STALL(13.8, -11, -62, "#b8402e", "#f4ead8", 5))
        it += put(SIGN(-7.2, 5.4, E + 2.2, "FISH MARKET", 6, 1.7, yaw=8, board="#1f3f5c", posts=True)) + BUNTING(-19, 0, 10.6, -7, 16, z1=-15) + BUNTING(0, 19, 10.6, -15, 16, z1=-7) + POLE(0, -15, 11, 0.16)
        for x, z in ((-15.5, 1.5), (-16.4, 9), (15.6, 1.0), (16.6, 9.5)): it += put(CASK(x, z)) + put(CASK(x + 1.4, z + 0.9, 1.4, 0.52)) + put(CRATE(x - 0.2, z - 2.2, 1.5, ry=rr.uniform(-20, 20))) + put(CRATE(x + 0.1, z - 2.1, 1.0, y=1.5, ry=rr.uniform(-30, 30)))
        for x, z, f in ((-10.8, -4.6, "#c8d4dc"), (-9.6, -5.8, "#e0a060"), (11.2, -5.0, "#c8d4dc"), (12.6, -3.8, "#d86a4a"), (10.2, -6.6, "#a8b8c8")): it += put(BASKET(x, z, 0.7, 0.75, f))
        for x, z in ((-8.5, -13), (4.2, -14), (9.4, -13.2)): it += put(ROPE_COIL(x, z))
        for x, z, s in ((-18.2, -12.5, 1), (18.4, -13.5, 2), (-18.6, 19, 3), (18.6, 20, 4)): it += put(TREE(x, z, 3.0, 8.2, ["#5a7a3a", "#6f8f48", "#86a058", "#48662e"], seed=s, count=3600))
        for k, (gx, gy, gz) in enumerate([(-9, 12, -34), (-4, 14, -42), (10, 11, -30), (16, 13, -46), (-17, 15, -58), (4, 9.5, -26), (-20, 12, 6), (15, 14, 14)]): it.append(P("gull", [gx, gy, gz], [rr.uniform(1.8, 2.5), 0.2, 1], "#fbf8f2", rotY=90 if k % 2 else -90, seed=k, soft=True, noCollide=True, noShadow=True, anim={"f0": 0, "f1": 240, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [(1 if k % 2 else -1) * rr.uniform(9, 17), rr.uniform(-1, 2), 0]}}))
        crowds = [{"palette": "sea", "count": 11, "area": [-13, -17, 13, -6.6], "facing": 8, "seed": seed + 2, "walk": 0.0, "cheer": 0.0}, {"palette": "sea", "count": 3, "area": [-17, -8, -8.5, 4], "facing": 90, "seed": seed + 5}, {"palette": "sea", "count": 3, "area": [8.5, -8, 17, 4], "facing": -90, "seed": seed + 8}]
    if name == "snowtown":
        v[0].update(kind="grit", tile=11, color="#e9eff7", color2="#cfdbe9", strength=0.55, wear=0.8, wet=0.03, soft=True)
        it += [P("hills", [-60, -6, -330], [980, 130, 190], "#3f4c66", color2="#5e6e8a", snow=0.62, seed=5, noShadow=True), P("hills", [170, -6, -460], [1300, 230, 240], "#4a5a78", color2="#6e80a0", snow=0.6, seed=12, noShadow=True)]
        it += BUNTING(-15, 15, 9.4, -9, 24, ("#c8382a", "#f4f0e6", "#2a5a4a", "#d8a040"), 1.6) + POLE(-15, -9, 9.8, 0.16, color="#5a3a26") + POLE(15, -9, 9.8, 0.16, color="#5a3a26")
        it += LANTERNS(-15, 15, 10.4, -20, 9, "#ffd890", glow=0.6) + put(SIGN(-5.2, 5.2, -22, "FROST INN", 5.6, 1.7, yaw=6, board="#5a2e22", posts=True))
        it += put(STALL(-12.6, -13.5, 50, "#a8302a", "#f2ece0", 6)) + put(STALL(12.2, -14.5, -52, "#2a5a4a", "#f2ece0", 7))
        for x, z in ((-14.2, 0.5), (14.6, 1.6), (-13.8, 9.5), (14.4, 10.5)): it += put(CASK(x, z)) + put(CRATE(x + (1.7 if x < 0 else -1.7), z - 0.6, 1.3, ry=rr.uniform(-25, 25))) + _heap(x, z + 1.4, 3.4, 0.7, 1.7, seed=int(x + z))
        for x, z, w in ((-15.6, -4.5, 4), (15.8, -5.0, 4), (-7.4, -29, 5), (6, -30, 5), (-10.8, -8.2, 2.4), (9.2, -11.5, 2.6)): it += _heap(x, z, w, 0.95, 2.2, seed=int(x * 3 + z))
        RICH[0] = True; it += put(PINE(-17.2, -24, 1.25, seed=21)) + put(PINE(17.4, -27, 1.35, seed=22)) + put(PINE(-17.8, 15, 1.2, seed=23)) + put(PINE(18, 17, 1.1, seed=24)); RICH[0] = False
        crowds = [{"palette": "winter", "count": 12, "area": [-13, -27, 13, -12.5], "facing": 4, "seed": seed + 1}, {"palette": "winter", "count": 3, "area": [-16, -10, -8, 3], "facing": 70, "seed": seed + 4}, {"palette": "winter", "count": 3, "area": [8, -10, 16, 3], "facing": -70, "seed": seed + 6}]
    if name == "desert":
        v[0].update(tile=9, color="#e6c896", color2="#d0ab78", strength=0.9, wear=0.8, wet=0.0)
        it += [P("hills", [-90, -3, -300], [900, 46, 170], "#d2a878", color2="#ecccA0".lower(), seed=6, noShadow=True), P("hills", [150, -3, -420], [1200, 96, 200], "#c08a68", color2="#e0b494", seed=14, noShadow=True)]
        it += RUG(-7.6, -6.2, 5.4, 3.4, "#a8281e", yaw=18) + RUG(7.8, -7.6, 5.2, 3.2, "#1f5a6e", yaw=-16) + RUG(-1.2, -11.6, 6.4, 3.6, "#7a2a4a", trim="#f0d8a0", yaw=4)
        it += put(SIGN(-4.6, 6.0, -18.5, "SPICE MARKET", 6.6, 1.8, yaw=6, board="#6a3a22", posts=True)) + BUNTING(-16, 0, 9.2, -5, 14, ("#c8502a", "#f2dcae", "#1f6a78", "#d8a030"), z1=-14) + BUNTING(0, 16, 9.2, -14, 14, ("#c8502a", "#f2dcae", "#1f6a78", "#d8a030"), z1=-5) + POLE(0, -14, 9.6, 0.16, color="#6a4630")
        for k, (x, z) in enumerate([(-9.6, -7.4), (-6.0, -7.8), (6.2, -9.2), (9.8, -8.6), (0.4, -13.6), (-3.0, -13.4)]): it += put(AMPHORA(x, z, 1.15, color=("#c4744a", "#d8a878", "#8a4a34")[k % 3], yaw=k * 40))
        for k, (x, z) in enumerate([(-8.2, -5.0), (-7.0, -5.4), (8.6, -6.4), (7.2, -6.6), (-1.8, -10.6), (-0.4, -10.8), (12.6, -3.6), (-13.2, -1.8)]): it += put(BASKET(x, z, 0.62, 0.66, ("#d8782a", "#a82a2a", "#e8b83a", "#6a8a3a")[k % 4], y=0.05))
        for x, z, c in ((-13.4, 3.4, "#e8d6b0"), (13.6, 2.6, "#c4744a"), (-14.0, 11, "#c4744a"), (14.2, 12, "#e8d6b0")): it += put(URN(x, z, 1.3, color=c)) + put(CASK(x + (1.8 if x < 0 else -1.8), z + 1.2, 1.4, 0.54))
        for x, z, s_ in ((-16.5, -4.5, 1), (16.6, -5.5, 2), (-15.6, 17, 3), (16.2, 18, 4)): it += put(TREE(x, z, 2.7, 6.6, ["#6f8a4a", "#8aa05e", "#5a763c", "#a4b474"], seed=s_ + 5, count=3000))
        it += DRAPE(-15.6, 5.0, 0.2, 3, 4.2, "#1f5a6e", 90, seed=3) + DRAPE(15.6, 5.0, -2.0, 3, 4.2, "#8a2a2a", -90, seed=4)
        crowds = [{"palette": "market", "count": 11, "area": [-11, -26, 11, -15.8], "facing": 5, "seed": seed + 1}, {"palette": "market", "count": 3, "area": [-16, -13, -8, 2], "facing": 60, "seed": seed + 3}, {"palette": "market", "count": 3, "area": [8, -13, 16, 2], "facing": -60, "seed": seed + 6}]
    v.append(props(it)); return v, [c for c in (CROWD_AT(c, busy) for c in crowds) if c.get("spots")]


# (default centre, 30 % down: clear of the hook at 22 % in the first 2 s and the captions at 66 %). At most 4 per 30 s video, never two at once.
CALLOUTS = []
def CALLOUT(word, text, kind="label", sub=None, color=None, x=0.5, y=0.3, rot=None, dur=None, sound=None, carry=None):
    """kind: "number" (huge yellow digits + a sub line), "label" (white card with a colour dot), "stamp" (slammed red frame),
    "check" / "cross" (green tick / red cross badge + text). word = absolute word index (W) it pops in on.
    A callout ends at the next cut; carry=True lets it run over the cut (e.g. a number the next shot is about)."""
    if dur is None: dur = round(30 * max(1.5, 0.8 + 0.3 * len(f"{text} {sub or ''}".split())))   # long enough to find and read (scripts/pace.py)
    c = {"word": word, "kind": kind, "text": text, "x": x, "y": y, "dur": dur}
    for k_, v_ in (("sub", sub), ("color", color), ("rot", rot), ("sound", sound), ("carry", carry)):
        if v_ is not None: c[k_] = v_
    CALLOUTS.append(c); return c

# ---------------------------------------------------------------- ancient work sites (owner, 2026-12-21: "they are pulling a statue in the middle of
# nowhere": every place the story goes is a built place). Quarry, river, workers' camp: put them round any big ancient job.
def ROT_ITEMS(items, cx, cz, yaw):
    """turn prop items about the point (cx, cz) by yaw degrees (each item's own rotY turns with them)"""
    rt = _rot(cx, cz, yaw); out = []
    for i in items:
        nx, nz = rt(i["pos"][0] - cx, i["pos"][2] - cz)
        out.append(dict(i, pos=[nx, i["pos"][1], nz], rotY=i.get("rotY", 0) + yaw))
    return out
# ---------------------------------------------------------------- ABBEY: a Romanesque abbey in green medieval England (2026-12-22, the flying monk)
ABBEY_T = (0.0, -34.0, 12.0, 41.0)      # the bell tower: x, z, width, height of the deck you can stand on (front face at z -28)
AB_STONE, AB_PALE, AB_DARK = "#d6c39c", "#eadbb8", "#1d222c"
SCENES["abbey"] = dict(set="nightField", setParams={"ground": {"dark": "#55753a", "light": "#7d9c4e", "straw": "#9ab060", "strawCount": 1200, "repeat": 46}, "houses": {"count": 0}},
                       look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -10], "extent": 60})
def ARCHED(x, y, z, w, h, yaw=0, depth=0.3, fill=AB_DARK, trim=AB_PALE, sill=True):
    """a round-headed Romanesque opening on a wall facing yaw; (x, y, z) = middle of its bottom edge on the wall face"""
    q = _rot(x, z, yaw); r = w / 2; it = []
    for k, (rr_, col, d) in enumerate(((r + 0.34, trim, depth), (r, fill, depth + 0.08))):
        px, pz = q(0, d / 2 - 0.1)
        it.append(P("box", [px, y + (h - r) / 2, pz], [2 * rr_, h - r, d], col, rotY=yaw, **({"tex": {"kind": "stone", "tile": 2.2}} if not k else {"rough": 0.3})))
        it.append(P("cyl", [px, y + h - r, pz], [rr_, d, rr_], col, rotX=90, rotY=yaw, order="YXZ", segments=36, **({} if not k else {"rough": 0.3})))
    if sill: sx, sz = q(0, 0.12); it.append(P("box", [sx, y - 0.12, sz], [w + 1.1, 0.26, depth + 0.4], trim, rotY=yaw))
    return it
def ABBEY_TOWER(x=ABBEY_T[0], z=ABBEY_T[1], w=ABBEY_T[2], h=ABBEY_T[3], gap=3.6):
    """square bell tower: stepped base, corner buttresses, string courses, arcades, belfry openings, a battlemented deck with a gap in the front wall"""
    st = {"kind": "flag", "tile": 7.0, "strength": 0.9, "wear": 0.8, "scale": 1, "color2": "#b8a47c"}; it = [P("box", [x, h / 2, z], [w, h, w], AB_STONE, tex=st, name="TOWER"), P("box", [x, 0.8, z], [w + 1.6, 1.6, w + 1.6], AB_PALE, tex=st, name="TOWER")]
    for sx in (-1, 1):
        for sz in (-1, 1):
            for lv, (b, t, s_) in enumerate(((1.6, h * 0.42, 2.3), (h * 0.42, h * 0.72, 1.9), (h * 0.72, h - 1.2, 1.5))): it.append(P("box", [x + sx * (w / 2 - 0.35), (b + t) / 2, z + sz * (w / 2 - 0.35)], [s_, t - b, s_], AB_PALE, tex=st, name="TOWER"))
    for y in (h * 0.24, h * 0.42, h * 0.6, h * 0.72, h - 1.1): it.append(P("box", [x, y, z], [w + 0.9, 0.5, w + 0.9], AB_PALE, tex={"kind": "stone", "tile": 3}, name="TOWER"))
    for yaw in (0, 90, 180, 270):
        q = _rot(x, z, yaw); F = lambda lx: q(lx, w / 2)
        for lx in (-2.5, 2.5): px, pz = F(lx); it += ARCHED(px, h * 0.755, pz, 2.6, 6.6, yaw)
        for lx in (-3.4, -1.13, 1.13, 3.4): px, pz = F(lx); it += ARCHED(px, h * 0.62, pz, 1.35, 3.6, yaw, fill="#a08c68", sill=False)
        px, pz = F(0); it += ARCHED(px, h * 0.45, pz, 1.8, 4.6, yaw)
        for lx in [-w / 2 + 0.35 + k * (w - 0.7) / 6 for k in range(7)]:                 # the battlements
            if yaw == 0 and abs(lx) < gap / 2 + 0.4: continue
            px, pz = q(lx, w / 2 - 0.1); it.append(P("box", [px, h + 1.35, pz], [1.15, 1.3, 0.9], AB_PALE, tex={"kind": "stone", "tile": 2.4}, rotY=yaw, name="TOWER"))
        for sg in ((-1, 1) if yaw == 0 else (0,)):
            L = (w - gap) / 2 if sg else w; px, pz = q(sg * (gap / 2 + L / 2) if sg else 0, w / 2 - 0.1); it.append(P("box", [px, h + 0.35, pz], [L, 0.9, 0.9], AB_STONE, tex=st, rotY=yaw, name="TOWER"))
    px = x; it += ARCHED(px, 0, z + w / 2 + 0.8, 3.6, 6.4, 0, 0.5, fill="#4a3020", sill=False)
    return it
def COTTAGE(x, z, w=9, d=6.5, h=4.2, yaw=0, seed=1):
    """a timber-framed cottage under deep thatch"""
    q = _rot(x, z, yaw); rr = __import__("random").Random(seed); B = lambda lx, y, lz, size, c, **k: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], size, c, rotY=yaw, **k)
    it = [B(0, 0.35, 0, [w + 0.3, 0.7, d + 0.3], "#a89a80", tex={"kind": "stone", "tile": 2.2}), B(0, h / 2 + 0.3, 0, [w, h, d], rr.choice(["#efe2c4", "#e8d2a4", "#f0dcc0"]), tex={"kind": "grit", "tile": 3.5})]
    for lz in (-1, 1):
        for k in range(5): it.append(B(-w / 2 + 0.2 + k * (w - 0.4) / 4, h / 2 + 0.3, lz * (d / 2 + 0.03), [0.32, h, 0.16], "#5e4028", tex="wood"))
        it += [B(0, y, lz * (d / 2 + 0.04), [w, 0.3, 0.16], "#5e4028", tex="wood") for y in (h * 0.55, h + 0.15)]
    it += [B(-w * 0.12, 1.75, d / 2 + 0.1, [1.5, 2.9, 0.16], "#7a4e2c", tex="wood"), B(w * 0.26, 2.6, d / 2 + 0.1, [1.3, 1.2, 0.14], "#2a3038", rough=0.3), B(w * 0.26, 2.6, d / 2 + 0.16, [0.12, 1.2, 0.08], "#5e4028"), B(w * 0.26, 2.6, d / 2 + 0.16, [1.3, 0.12, 0.08], "#5e4028")]
    return it + GABLE(x, h + 0.3, z, w, d, yaw, "#c2a062", "#efe2c4", over=1.1, tex={"kind": "strata", "tile": 0.8, "color2": "#8a6a3a", "strength": 1.4}, fascia="#7a5c34")
def DRYWALL(x0, z0, x1, z1, h=1.7):
    L = math.hypot(x1 - x0, z1 - z0); yaw = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); c = [(x0 + x1) / 2, (z0 + z1) / 2]
    return [P("box", [c[0], h / 2, c[1]], [L, h, 0.9], "#b8a888", tex={"kind": "stone", "tile": 2.4, "strength": 1.2}, rotY=yaw), P("box", [c[0], h + 0.1, c[1]], [L, 0.22, 1.15], "#cdbd9a", tex={"kind": "stone", "tile": 1.6}, rotY=yaw)]
ABBEY_OAKS = ["#5c8a3a", "#74a048", "#8bb258", "#466e2e"]
def ABBEY(seed=1, avoid=(), country=False, near=True):
    """the abbey yard (stage round (0, 4), camera looks toward -z at the tower), nave and transept behind, cloister wall, thatched village down both sides,
    oaks, hedged hills. country=True lays the whole countryside round it (flights and views from the tower)"""
    x, z, w, h = ABBEY_T; rr = __import__("random").Random(seed); st = {"kind": "flag", "tile": 7.0, "strength": 0.9, "wear": 0.8, "scale": 1, "color2": "#b8a47c"}; it = ABBEY_TOWER()
    it += [P("box", [0, 9, -69], [17, 18, 58], AB_STONE, tex=st, name="NAVE"), P("box", [0, 8, -62], [46, 16, 13], AB_STONE, tex=st, name="NAVE")]
    it += GABLE(0, 18, -69, 58, 17, 90, "#7c8794", AB_STONE, over=0.8, tex={"kind": "strata", "tile": 2.2, "color2": "#5e6874", "strength": 0.8}, fascia="#5a5046") + GABLE(0, 16, -62, 46, 13, 0, "#7c8794", AB_STONE, over=0.8, tex={"kind": "strata", "tile": 2.2, "color2": "#5e6874", "strength": 0.8}, fascia="#5a5046")
    for sx in (-1, 1):
        for wx in (11.5, 18.5): it += ARCHED(sx * wx, 6.0, -55.5, 2.4, 7.0)
        it.append(P("box", [sx * 22.4, 8, -55.6], [1.6, 16, 1.6], AB_PALE, tex=st))
    it += DRYWALL(-46, -24, -9.5, -26) + DRYWALL(9.5, -26, 46, -24)
    for k, (cx, cz, yaw) in enumerate([(-22, -8, 66), (-24, 6, 88), (-23, 20, 100), (23, -9, -64), (25, 5, -90), (23, 19, -98)]): it += COTTAGE(cx, cz, rr.uniform(8, 10), 6.5, rr.uniform(3.8, 4.6), yaw, seed + k)
    for k, (tx, tz, s_) in enumerate([(-14.5, -20, 1.0), (15, -20.5, 1.15), (-34, -14, 1.5), (35, -16, 1.4), (-31, -40, 1.7), (32, -42, 1.6), (-17, 30, 1.1), (18, 31, 1.2), (-40, 12, 1.5), (41, 14, 1.4)]):
        if all(math.hypot(tx - a, tz - b) > 4 + c for a, b, c in avoid): it += TREE(tx, tz, 4.0 * s_, 9.5 * s_, ABBEY_OAKS, seed=k + 3, count=3400)
    if near:
        for g in (CASK(-9.6, -13), CASK(-11.2, -12.2, 1.4, 0.52), CRATE(10.5, -13.4, 1.5, ry=14), CRATE(12.3, -12.6, 1.2, ry=-20), BASKET(9.6, -11.6, 0.7, 0.7, "#c84a34"), BASKET(11.0, -11.0, 0.62, 0.62, "#8aa84a"), HAYSTACK(-12.6, -4.5), HAYSTACK(13.4, 9.5)):
            q = [i for i in g]; 
            if all(math.hypot(q[0]["pos"][0] - a, q[0]["pos"][2] - b) > 1.6 + c for a, b, c in avoid): it += q
    it += [P("hills", [-80, -3, -300], [1000, 54, 170], "#6c9048", color2="#94b06a", seed=5, noShadow=True), P("hills", [140, -3, -430], [1300, 104, 190], "#6f9468", color2="#a0b894", seed=11, noShadow=True), P("hills", [60, -3, 420], [1100, 52, 170], "#6c9048", color2="#94b06a", seed=8, noShadow=True), P("hills", [-60, -3, 560], [1500, 110, 200], "#6f9468", color2="#a0b894", seed=9, noShadow=True)] + [P("hills", [sx * 420, -3, 60], [1000, 66, 180], "#6c9048", color2="#94b06a", rotY=90, seed=12 + sx, noShadow=True) for sx in (-1, 1)]
    for k in range(6): it.append(P("gull", [rr.uniform(-22, 22), rr.uniform(20, 34), rr.uniform(-30, 10)], [rr.uniform(1.3, 1.9), 0.2, 1], "#2a2c34", rotY=90 if k % 2 else -90, seed=k, soft=True, noCollide=True, noShadow=True, anim={"f0": 0, "f1": 240, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [(1 if k % 2 else -1) * rr.uniform(14, 24), rr.uniform(-2, 2), 0]}}))   # jackdaws
    v = [{"type": "wetfloor", "kind": "grit", "area": [-5.4, -27, 5.4, 300 if country else 60], "color": "#e2c79c", "color2": "#c6a878", "tile": 9, "strength": 0.7, "wet": 0.0, "wear": 0.35, "soft": True}, props(it),
         SCATTER([-20, -24, 20, 34], 1500, ("grass", "grass", "grass", "flower"), (0.5, 1.15), seed=seed + 3, avoid=[(0, zz, 5.2) for zz in range(-26, 40, 6)] + list(avoid)), SCATTER([-6, -24, 6, 34], 420, ("pebble", "stick", "leaf", "grass"), (0.18, 0.5), seed=seed + 4, avoid=[(a, b, min(c, 2.5)) for a, b, c in avoid])]
    if country:                                                                   # the meadows he flies over: hedgerows, oaks, haystacks, sheep-cropped fields
        far = []; cut = country.get("clear", []) if isinstance(country, dict) else []
        ok = lambda a, b, r_=5: not any(x0 - r_ < a < x1 + r_ and z0 - r_ < b < z1 + r_ for x0, z0, x1, z1 in cut) and all(math.hypot(a - p_, b - q_) > r_ + c for p_, q_, c in avoid)
        for k in range(30):
            a, b = (-1 if k % 2 else 1) * rr.uniform(9, 52), 38 + (k // 2) * 11 + rr.uniform(-3, 3)
            if ok(a, b): far += TREE(a, b, rr.uniform(3.4, 5.2), rr.uniform(8, 12), ABBEY_OAKS, seed=k + 40, count=1500)
        for k in range(16):
            a, b = (-1 if k % 2 else 1) * rr.uniform(8, 34), 36 + k * 9 + rr.uniform(-3, 3)
            if ok(a, b, 3): far += HAYSTACK(a, b, rr.uniform(0.9, 1.3))
        for k in range(9):
            b = 44 + k * 18
            for sx in (-1, 1):
                if ok(sx * 24, b, 1): far += [P("ball", [sx * (9 + j * 3.1), 0.7, b + rr.uniform(-0.5, 0.5) + j * 0.35 * sx], [rr.uniform(2.3, 2.8), rr.uniform(1.2, 1.7), rr.uniform(1.2, 1.6)], rr.choice(["#a8d47c", "#b4dc88", "#9cc86e"]), tex={"kind": "grit", "tile": 1.4, "color2": "#80ae58", "strength": 1.2}, rotY=rr.uniform(-12, 12), detail=2) for j in range(12)]
        v += [props(far), SCATTER([-34, 34, 34, 120], 1800, ("grass", "grass", "flower"), (0.6, 1.3), seed=seed + 8, avoid=[((a + c) / 2, (b + d) / 2, 60) for a, b, c, d in cut])]
        v.append({"type": "landscape", "centre": [0, 25], "keep": 112, "town": 250, "theme": "abbey", "seed": 4, "hills": False, **(country if isinstance(country, dict) else {})})
    return v
def HAYSTACK(x, z, s=1.0):
    return [TURN([x, 0, z], [[0, 0], [1.9 * s, 0], [2.1 * s, 0.8 * s], [1.8 * s, 1.9 * s], [0.9 * s, 2.9 * s], [0.12 * s, 3.4 * s], [0, 3.4 * s]], "#f6dc94", tex={"kind": "strata", "tile": 0.7, "color2": "#d0a850", "strength": 1.2}, rough=0.95)]
def AIRLINER(x, y, z, yaw=0, s=1.0, tail="#8a4dff", glow=0.0):
    """a jet seen from outside, nose toward local +z: tube fuselage, windows, swept wings with engines, the tail in its own colour"""
    q = _rot(x, z, yaw); W3 = lambda lx, ly, lz: [round(q(lx * s, lz * s)[0], 3), round(y + ly * s, 3), round(q(lx * s, lz * s)[1], 3)]; K = dict(noCollide=True)
    prof = [[0, -22], [0.35, -21.6], [0.9, -19], [1.9, -13], [2.5, -7], [2.6, 0], [2.6, 14], [2.4, 17.5], [1.8, 20], [0.9, 21.7], [0, 22.2]]
    it = [P("lathe", W3(0, 0, 0), [5.2 * s, 44.2 * s, 5.2 * s], "#f6f7fa", profile=[[a * s, b * s] for a, b in prof], rotX=90, rotY=yaw, order="YXZ", rough=0.28, metal=0.1, **K)]
    def wing_(sg, y0, pts, th, col, up=0, **kw):                                                  # a swept wing: pts = [(out from the middle, forward)]
        return P("panel", W3(0, y0, 0), [th * s], col, pts=[[sg * a * s, -b * s] for a, b in (pts if sg > 0 else pts[::-1])], rotX=90, rotZ=0, rotY=yaw, order="YXZ", **K, **kw)
    for sg in (-1, 1):
        it.append(wing_(sg, -0.9, [(1.6, -1.2), (1.6, 8.0), (3.4, 6.2), (19.6, -5.6), (20.2, -7.6), (18.6, -8.0), (7.0, -2.2)], 0.5, "#e4e8ef", rough=0.3))
        it.append(P("panel", W3(sg * 19.6, -0.6, -6.9), [0.3 * s], tail, pts=[[1.2 * s, 0], [-1.0 * s, 0], [-1.7 * s, 2.4 * s], [-0.7 * s, 2.4 * s]] if sg else [], rotY=yaw + 90, rough=0.3, **K))
        it += [P("lathe", W3(sg * 7.2, -2.5, 2.4), [2.5 * s, 5.0 * s, 2.5 * s], tail, profile=[[0, -2.6 * s], [0.5 * s, -2.6 * s], [0.95 * s, -1.4 * s], [1.22 * s, 0.4 * s], [1.22 * s, 1.9 * s], [1.08 * s, 2.3 * s], [0.9 * s, 2.3 * s], [0.86 * s, 1.7 * s], [0, 1.7 * s]], rotX=90, rotY=yaw, order="YXZ", rough=0.3, **K),
               P("lathe", W3(sg * 7.2, -2.5, 4.2), [1.7 * s, 0.6 * s, 1.7 * s], "#20242e", profile=[[0, -0.1 * s], [0.86 * s, -0.1 * s], [0.86 * s, 0.05 * s], [0.25 * s, 0.1 * s], [0, 0.6 * s]], rotX=90, rotY=yaw, order="YXZ", **K), P("box", W3(sg * 7.2, -1.35, 2.2), [0.3 * s, 1.1 * s, 3.0 * s], "#d4d8e0", rotY=yaw, **K)]
        it.append(wing_(sg, 1.2, [(0.6, -20.4), (0.6, -15.6), (7.4, -20.2), (7.7, -21.6), (6.9, -21.9)], 0.34, tail, rough=0.3, glow=glow))
        for k in range(17): it.append(P("box", W3(sg * 2.52, 0.75, -9 + k * 1.45), [0.22 * s, 0.75 * s, 0.55 * s], "#26303f", rotY=yaw, rough=0.15, **K))
    it.append(P("panel", W3(0, 0, 0), [0.46 * s], tail, pts=[[12.4 * s, 2.0 * s], [15.4 * s, 2.5 * s], [19.4 * s, 9.8 * s], [22.4 * s, 9.8 * s], [21.0 * s, 1.4 * s]], rotY=yaw + 90, rough=0.3, glow=glow, **K))
    it += [P("box", W3(0, 1.45, 18.7), [2.6 * s, 0.8 * s, 1.5 * s], "#26303f", rotY=yaw, rotX=22, order="YXZ", rough=0.12, **K)]
    return it
def QUARRY(x, z0, z1, h=28, seed=1):
    """a limestone quarry wall whose face is at x looking +x, from z0 to z1: stepped cut faces, half-cut blocks in the foot, cut lines"""
    import random; r = random.Random(seed)
    rock = ROCKFACE(0, max(4, z1 - z0 - 8), 0, h, seed, color="#d2b688", color2="#a88a5e", depth=10, plants=False)   # -8: the last slab overshoots
    it = SHIFT(ROT_ITEMS(rock, 0, 0, 90), (x - 6, 0, z1))
    zz = z0 + 3
    while zz < z1 - 3:                                                         # blocks half cut out of the foot of the wall
        if r.random() < 0.6:
            it += [P("box", [x + 1.4, 1.1, zz], [2.4, 2.2, 2.3], "#ecdcb8", tex={"kind": "grit", "tile": 3, "strength": 1.4}),
                   P("box", [x + 2.62, 1.1, zz + 1.2], [0.06, 2.2, 0.08], "#8a7454"), P("box", [x + 2.62, 2.22, zz], [0.06, 0.06, 2.3], "#8a7454")]
        zz += r.uniform(3.2, 5.0)
    for k in range(3):                                                         # cut terraces stepping up the wall
        it.append(P("box", [x - 1.0 - k * 2.0, 4.5 + k * 4.5, (z0 + z1) / 2 + r.uniform(-6, 6)], [4, 0.6, (z1 - z0) * r.uniform(0.35, 0.6)], "#dccaa0", tex={"kind": "grit", "tile": 4}))
    return it
def SCAFFOLD(x, z, h=9, w=6, yaw=0):
    """a lashed timber scaffold with two plank decks (against a quarry wall or a statue)"""
    rt = _rot(x, z, yaw); it = []
    for lx in (-w / 2, w / 2):
        for lz in (-0.9, 0.9):
            px, pz = rt(lx, lz); it.append(P("cyl", [px, h / 2, pz], [0.13, h, 0.15], "#7a5a3a", segments=8))
    for y in (h * 0.45, h * 0.9):
        px, pz = rt(0, 0); it.append(P("box", [px, y, pz], [w + 0.6, 0.18, 2.2], "#9a7650", tex={"kind": "wood", "tile": 1.5}, rotY=yaw))
    return it
def UNFINISHED_OBELISK(x, z, L=22, yaw=0):
    """a giant obelisk still lying in its trench in the quarry floor (like the one at Aswan)"""
    rt = _rot(x, z, yaw); tx, tz = rt(0, L / 2 + 0.9)
    return [P("box", [x, 0.03, z], [5.0, 0.04, L + 4], "#9a8460", noShadow=True, rotY=yaw),                       # the trench floor
            P("box", [x, 1.2, z], [2.6, 2.4, L], "#efe2c0", tex={"kind": "grit", "tile": 5, "strength": 1.2}, rotY=yaw),
            P("cyl", [tx, 1.2, tz], [0.0, 1.8, 1.6], "#efe2c0", segments=4, rotX=90, rotY=yaw, flat=True)]
def BARGE(x, z, yaw=0, s=2.2):
    """the big flat stone barge waiting at the bank for the statue: a wide deck, cabin, steering oars, no sail"""
    rt = _rot(x, z, yaw); it = REED_BOAT(x, z, yaw, s, sail=False)
    it.append(P("box", [x, 0.78 * s, z], [7.0 * s, 0.16 * s, 2.6 * s], "#8a6a44", tex={"kind": "wood", "tile": 3}, rotY=yaw))
    cx_, cz_ = rt(-2.6 * s, 0); it.append(P("box", [cx_, 1.3 * s, cz_], [1.4 * s, 0.9 * s, 1.6 * s], "#c8a878", rotY=yaw))
    for sd in (-1, 1):
        ox, oz = rt(-4.2 * s, sd * 0.9 * s); it.append(P("box", [ox, 0.9 * s, oz], [3.2 * s, 0.12, 0.2], "#5a3e24", rotY=yaw + sd * 18, rotZ=-25))
    return it
def REED_BOAT(x, z, yaw=0, s=1.0, sail=True):
    """a Nile boat: a long curved hull with tall upturned ends, a mast and a square linen sail"""
    rt = _rot(x, z, yaw); L = 9 * s; it = [P("box", [x, 0.35 * s, z], [L, 0.7 * s, 2.0 * s], "#6a4a2a", tex={"kind": "wood", "tile": 2}, rotY=yaw)]
    for sd in (-1, 1):
        px, pz = rt(sd * (L / 2 + 0.7 * s), 0)
        it.append(P("box", [px, 1.0 * s, pz], [2.0 * s, 0.5 * s, 1.4 * s], "#6a4a2a", rotY=yaw, rotZ=sd * 32))
    if sail:
        it += [P("cyl", [x, 3.6 * s, z], [0.1 * s, 6.4 * s, 0.12 * s], "#5a3e24"),
               P("box", [x, 4.4 * s, z], [0.06, 3.4 * s, 3.6 * s], "#f2ead6", rotY=yaw + 12)]
    return it
def MUD_HUT(x, z, w=5, d=4, h=3, yaw=0, color="#b8946a"):
    """a workers' mud-brick hut: flat palm-thatch roof, a dark doorway"""
    rt = _rot(x, z, yaw); dx, dz = rt(0, d / 2 + 0.03)
    return [P("box", [x, h / 2, z], [w, h, d], color, tex={"kind": "grit", "tile": 3, "strength": 1.5}, rotY=yaw),
            P("box", [x, h + 0.12, z], [w + 0.6, 0.24, d + 0.6], "#a08a4a", rotY=yaw),
            P("box", [dx, 0.9, dz], [1.0, 1.8, 0.06], "#2a1e16", rotY=yaw)]
def BREAD_OVEN(x, z): return [P("hemi", [x, 0, z], [1.1, 1.2, 1.1], "#a87a52", tex={"kind": "grit", "tile": 2}), P("box", [x, 0.4, z + 1.02], [0.5, 0.5, 0.1], "#2a1a12")]
def JAR_ROW(x, z, n=5, yaw=0, s=0.8):
    """water jars standing in a row (for the water carriers)"""
    rt = _rot(x, z, yaw); it = []
    for k in range(n):
        px, pz = rt((k - (n - 1) / 2) * 1.15 * s, 0)
        it += [P("ball", [px, 0.62 * s, pz], [0.5 * s, 0.62 * s, 0.5 * s], "#b8603a", rough=0.8), P("cyl", [px, 1.25 * s, pz], [0.24 * s, 0.36 * s, 0.3 * s], "#a8502e")]
    return it
def AWNING(x, z, w=6, d=4, yaw=0, color="#e8dcc0"):
    """a linen sun shade on four poles (overseers, scribes)"""
    rt = _rot(x, z, yaw); it = []
    for lx, lz in ((-w / 2, -d / 2), (w / 2, -d / 2), (-w / 2, d / 2), (w / 2, d / 2)):
        px, pz = rt(lx, lz); it.append(P("cyl", [px, 1.6, pz], [0.1, 3.2, 0.12], "#6a4a30", segments=6))
    it.append(P("box", [x, 3.25, z], [w + 0.4, 0.08, d + 0.4], color, rotY=yaw))
    return it
def NILE(z, x0, x1, width=30, seed=1, bank=1):
    """the river along x at z (bank = +1: the near bank is on its +z side): water, palms and reeds on the bank, sailing boats.
    Returns vfx entries."""
    import random; r = random.Random(seed); edge = z + bank * width / 2; items = []
    x = x0 + r.uniform(0, 8)
    while x < x1:
        items += PALM(x, edge + bank * r.uniform(2.5, 6), r.uniform(9, 13), r.uniform(4, 12), r.randint(1, 99), r.uniform(0, 360)); x += r.uniform(9, 16)
    for k in range(3): items += REED_BOAT(x0 + (x1 - x0) * (0.2 + 0.3 * k) + r.uniform(-10, 10), z + r.uniform(-width * 0.25, width * 0.25), r.uniform(-10, 10), r.uniform(0.9, 1.3))
    lo, hi = sorted((edge - bank * 1.5, edge + bank * 2.0))
    return [{"type": "water", "pos": [(x0 + x1) / 2, 0.06, z], "size": [x1 - x0, width], "deep": "#1e5a6a", "light": "#3a90a0", "line": "#cfeff0", "lineAmount": 0.3,
             "glint": "#fff0d0", "glintGain": 0.8, "scale": 0.8},
            props(items),
            {"type": "scatter", "area": [x0, lo, x1, hi], "count": int((x1 - x0) * 2.2), "kinds": ["grass"], "size": [1.6, 2.6], "seed": seed + 3,
             "colors": ["#6a8a3a", "#7a9a42", "#5a7a2e"]}]
def WORK_CAMP(x0, x1, z, seed=1, side=1):
    """the workers' village along a haul road: mud huts, bread ovens, cooking fires, jar rows, an overseers' awning (side: +1 = the camp spreads to +z)"""
    import random; r = random.Random(seed); it = []; x = x0
    while x < x1:
        k = r.random()
        if k < 0.45: it += MUD_HUT(x + 2.5, z + side * r.uniform(3, 6), r.uniform(4.5, 6), r.uniform(3.5, 4.5), r.uniform(2.6, 3.4), r.uniform(-8, 8), r.choice(["#b8946a", "#c4a070", "#a88660"])); x += 8
        elif k < 0.6: it += BREAD_OVEN(x + 1.2, z + side * 2.5) + BREAD_OVEN(x + 3.6, z + side * 3.2); x += 6
        elif k < 0.75: it += CAMPFIRE(x + 2, z + side * 3.5); x += 6
        elif k < 0.88: it += JAR_ROW(x + 2.5, z + side * 1.5, 5); x += 6
        else: it += AWNING(x + 3, z + side * 4, 6, 4); x += 8
    return it

# ---------------------------------------------------------------- assets for the no-trespassing check (scripts/collide.ts)
# Every item a builder returns gets one asset id ("PALM#3"), so the checker can tell two separate things built into each other
# (a crate inside a wall) from the parts of one thing (a palm's trunk and leaves overlap on purpose). The outermost builder wins.
def ASSET(fn, name=None, terrain=False):
    """terrain=True: ground forms (dunes, mountains) that other things may stand in and that may merge with each other"""
    nm = name or fn.__name__; count = [0]
    def tagged(*a, **kw):
        out = fn(*a, **kw)
        if not (isinstance(out, list) and out and all(isinstance(i, dict) and "shape" in i for i in out)): return out
        count[0] += 1; tag = f"{nm}#{count[0]}"
        return [dict(i, asset=tag, **({"terrain": True} if terrain else {})) for i in out]
    tagged.__name__ = nm; tagged.__doc__ = fn.__doc__
    return tagged
for _n in ("PEDESTAL", "CAMPFIRE", "FURNACE", "BENCH", "CRUCIBLE", "TREE", "LADDER", "HOUSE", "PAGODA", "MAPLE", "BAMBOO", "STONE_LANTERN",
           "BARREL", "CRATE", "SWORD_RACK", "FORGE", "ANVIL", "TARGET_STAND", "LAMP_POST", "TOWNHOUSE", "BOAT", "PIER", "LIGHTHOUSE", "FISH_CRATE",
           "BOLLARD", "LOG_CABIN", "PINE", "SNOWMAN", "SLED", "WOODPILE", "ADOBE", "PALM", "STALL",
           "SCAFFOLD", "UNFINISHED_OBELISK", "REED_BOAT", "BARGE", "MUD_HUT", "BREAD_OVEN", "JAR_ROW", "AWNING",
           "HAN_HALL", "HAN_GALLERY", "HAN_WALL", "QUE", "LOU", "DING", "BANNER", "CYPRESS", "WAR_DRUM", "HAN_HOUSE",
           "DROMON", "ENEMY_SHIP", "BYZ_TOWER", "DOMED_CHURCH", "BYZ_HOUSE", "BYZ_CYPRESS", "COLUMN", "DESK"):
    if _n in globals(): globals()[_n] = ASSET(globals()[_n])
for _n in ("DUNE", "MOUNTAIN", "ROCKFACE", "QUARRY"):
    if _n in globals(): globals()[_n] = ASSET(globals()[_n], terrain=True)


# ==== home: "Never Tell It Someone Is Missing" (script approved by the owner 2026-12-26; "the monster needs to look shit scary"). STAGE: the monster, then three opening pictures.
# World: a small snowed-in town at night at the edge of a black forest. Colour script: blue-black night, one warm light at a time.
SCENES["home"] = dict(set="nightField", setParams={"ground": {"dark": "#8c9cc0", "light": "#dfe8f8", "straw": "#c8d4ec", "strawCount": 0, "repeat": 9}, "houses": {"count": 0}}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 40})
def NIGHT(key, fog=0.008):
    """blue moonlit snow. Its own scene key: PREMIUM(scene, time) twice with the same time overwrites the first one"""
    SCENES[key] = dict(SCENES["home"], lookOverrides=PREMIUM_LOOK("inside", post={"exposure": 1.35, "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.9}, "grade": {"saturation": 1.12}}, lights={"hemi": {"sky": "#6f8cd8", "ground": "#39456e", "intensity": 0.95}, "key": {"color": "#a8c0ff", "intensity": 1.15, "from": [-0.6, 0.7, 0.25], "shadow": True}}, env={"intensity": 0.16, "ground": "#4a5a8a", "sun": {"color": "#a8c0ff", "gain": 3}}, fog={"color": "#1b2850", "density": fog}, sky={"top": "#060a1e", "horizon": "#24366c", "haze": "#30447e", "hazeHeight": 0.12, "cloudCover": 0.0, "baked": 0.0, "cumulus": 0.0, "cloudLight": "#1a2444", "cloudDark": "#0a1022"})); return key
D, DT = NIGHT("home@night"), NIGHT("home@town", 0.0075)
def LAMPL(x, y, z, light, reach, c="#ffb060", **kw): return {"type": "lamp", "pos": [x, y, z], "light": light, "reach": reach, "color": c, "flicker": 0.0, **kw}
def KNOCK(**kw): return {"type": "knocker", "size": 7, **kw}
def SKYN(moon=None, **kw): return {"type": "nightsky", **({"moon": moon} if moon else {}), **kw}
BODY = dict(body=[[0, 0, 15.5, -9]], hip=[[0, 0, 6, -15]], hands=[[[0, -9.5, 2.0, 2.5]], [[0, 9.5, 2.0, 2.5]]], grip=[[[0, 20, 20, 0, 0.28, 1.2, 0]], [[0, -20, 20, 0, 0.28, 1.2, 0]]])
FL = [LAMPL(3.5, 3.0, 9, 70, 26, "#f0e4dc"), LAMPL(-9, 17, 4, 120, 30, "#88a8ff"), LAMPL(9, 16, -8, 200, 30, "#88a8ff")]
# ---- the town: snow on everything, dark houses, lamps in the snow, the black forest behind
import random as _r
WDS = {"kind": "wood", "tile": 2.2}; SNOWC = "#e8f0fc"
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def LUMP(x, y, z, a, b, c, **kw): return P("ball", [x, y, z], [a, b, c], SNOWC, detail=4, rough=0.9, **kw)
def ROOMY(B, w, d, h, wall, wx=0.26, wy=3.9, ww=2.7, wh=2.7, r=4.6):
    """the front of a house with a real hole for the window and a warm room behind it, so that somebody can stand there"""
    x0, a, b, z = -w / 2, w * wx - ww / 2, w * wx + ww / 2, d / 2 - 0.2; W_ = "#d8a060"
    P4 = lambda u0, u1, v0, v1: B((u0 + u1) / 2, (v0 + v1) / 2, z, [u1 - u0, v1 - v0, 0.4], wall, tex=WDS)
    return [B(0, h / 2, -r / 2, [w, h, d - r], wall, tex=WDS), P4(x0, a, 0, h), P4(b, w / 2, 0, h), P4(a, b, 0, wy - wh / 2), P4(a, b, wy + wh / 2, h)] + [B(s * (w / 2 - 0.2), h / 2, d / 2 - r / 2, [0.4, h, r], wall, tex=WDS, noCollide=True) for s in (-1, 1)] + [B(0, h / 2, d / 2 - r + 0.1, [w - 0.8, h, 0.2], W_, tex=WDS, glow=0.12), B(0, h - 0.1, d / 2 - r / 2, [w - 0.8, 0.2, r - 0.4], "#8a6040")]
def COTTAGE(x, z, w=11, d=9, h=7.2, yaw=0, wall="#6a5648", roof="#eef4fe", seed=1, lit=(1, 0), door="#7a2a24", open_=False, hole=False):
    """a wooden house under heavy snow: planks, posts, a door with a step and a lantern, two windows with crossbars, icicles, chimney. lit = the window right of the door, the window upstairs"""
    q = _rot(x, z, yaw); rr = _r.Random(seed); B = lambda lx, y, lz, sz, c, **k: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], sz, c, rotY=yaw, **k); BL = lambda lx, y, lz, a, b, c, **k: LUMP(q(lx, lz)[0], y, q(lx, lz)[1], a, b, c, rotY=yaw, **k)
    it = [*([B(0, 0.5, 0, [w + 0.5, 1.0, d + 0.5], "#6c6a72", tex={"kind": "stone", "tile": 2.0})] if not hole else [B(0, 0.5, d / 2 + 0.03, [w + 0.5, 1.0, 0.44], "#6c6a72", tex={"kind": "stone", "tile": 2.0}), *[B(s * (w / 2 + 0.03), 0.5, 0, [0.44, 1.0, d], "#6c6a72", tex={"kind": "stone", "tile": 2.0}) for s in (-1, 1)]]), *([B(0, h / 2, 0, [w, h, d], wall, tex=WDS)] if not hole else ROOMY(B, w, d, h, wall))] + [B(sx * w / 2, h / 2, sz * d / 2, [0.5, h, 0.5], "#3c2c24", tex=WDS) for sx in (-1, 1) for sz in (-1, 1)]
    def win(lx, wy, on, ww=2.1, wh=2.1):
        g_ = dict(glow=0.95) if on else dict(rough=0.15)
        return [B(lx + sx * (ww / 2 + 0.12), wy, d / 2 + 0.1, [0.26, wh + 0.5, 0.26], "#cfc6b8") for sx in (-1, 1)] + [B(lx, wy + sy * (wh / 2 + 0.12), d / 2 + 0.1, [ww, 0.26, 0.26], "#cfc6b8") for sy in (-1, 1)] + [B(lx, wy, d / 2 + 0.12, [ww, wh, 0.1], "#ffc470" if on else "#0c1220", name="PANE", **g_), B(lx, wy, d / 2 + 0.2, [0.14, wh, 0.1], "#cfc6b8"), B(lx, wy, d / 2 + 0.2, [ww, 0.14, 0.1], "#cfc6b8"), B(lx, wy - wh / 2 - 0.34, d / 2 + 0.3, [ww + 0.9, 0.24, 0.6], "#8a8078"), BL(lx, wy - wh / 2 - 0.2, d / 2 + 0.34, ww / 2 + 0.36, 0.17, 0.3)] + [B(lx + s * (ww / 2 + 0.75), wy, d / 2 + 0.08, [0.8, wh + 0.4, 0.14], door, tex=WDS) for s in (-1, 1)]
    if not open_: it += [B(-w * 0.2, 2.7, d / 2 + 0.06, [2.9, 4.6, 0.24], "#cfc6b8"), B(-w * 0.2, 2.6, d / 2 + 0.16, [2.3, 4.2, 0.2], door, tex=WDS), B(-w * 0.2 + 0.8, 2.5, d / 2 + 0.32, [0.2, 0.2, 0.2], GILT, metal=0.9, rough=0.3)] + [B(-w * 0.2, yy, d / 2 + 0.28, [1.6, 0.12, 0.06], "#4c1814") for yy in (1.4, 3.6)]
    it += [B(-w * 0.2, 0.3, d / 2 + 1.0, [3.6, 0.6, 1.8], "#77757e", tex={"kind": "stone", "tile": 1.6}), BL(-w * 0.2 - 1.2, 0.62, d / 2 + 1.1, 0.9, 0.2, 0.7)]
    if not hole: it += win(w * 0.26, 3.9, lit[0], 2.7, 2.7)
    else: it += [dict(i) for i in win(w * 0.26, 3.9, 1, 2.7, 2.7) if i.get('name') != 'PANE']
    it += win(0, h + d * 0.27, lit[1], 1.5, 1.5)
    it += GABLE(x, h, z, w, d, yaw, roof, wall, over=1.1, tex={"kind": "grit", "tile": 5, "strength": 0.3}, fascia="#3c2c24")
    if hole: it = [j for i in it for j in ([dict(i, pos=[*[round(v, 3) for v in (q(s * (w / 2 - 0.2), 0)[0],)], i["pos"][1], round(q(s * (w / 2 - 0.2), 0)[1], 3)], size=[0.4, *i["size"][1:]]) for s in (-1, 1)] if i.get("rotX") == 45 and i["size"][1] == i["size"][2] else [i])]    # only the two gable ends: the loft is empty, so nothing hangs down into the room
    cx, cz = q(w * 0.3, -d * 0.22); it += [P("box", [cx, h + d * 0.42, cz], [1.5, d * 0.7, 1.5], "#5e5a62", rotY=yaw, tex={"kind": "stone", "tile": 1.3}), LUMP(cx, h + d * 0.78, cz, 0.95, 0.35, 0.95)]
    e = d / 2 + 1.1; it += [P("cyl", [*(lambda a: (a[0], h - 0.05 - L_ / 2, a[1]))(q(lx, e - 0.1))], [0.09, L_, 0.0], "#cfe4ff", rotY=yaw, rough=0.08, segments=6, flat=True) for lx, L_ in [(-w / 2 + 0.3 + k * 0.52 + rr.uniform(-.15, .15), rr.uniform(0.25, 1.1)) for k in range(int(w / 0.52))]]
    return it
def FIR(x, z, s=1.0, seed=1):
    """a black spruce heavy with snow"""
    rr = _r.Random(seed); it = [P("cyl", [x, 2.2 * s, z], [0.4 * s, 4.4 * s, 0.6 * s], "#1e1714")]
    for k in range(6):
        y = (3.2 + k * 2.0) * s; rad = (3.7 - k * 0.55) * s; it += [P("cyl", [x, y + 1.3 * s, z], [0.12 * s, 3.0 * s, rad], "#101c20", segments=9, flat=True, rotY=rr.uniform(0, 40)), P("cyl", [x, y + 1.62 * s, z], [0.1 * s, 2.5 * s, rad * 0.78], "#8fa4c8", segments=9, flat=True, rotY=rr.uniform(0, 40))]
    return SOFT(it)
def FOREST(seed=2, keep=lambda x, z: True): rr = _r.Random(seed); pts = [(rr.uniform(-75, 75), rr.uniform(-85, -30)) for _ in range(46)]; return [i for k, (x, z) in enumerate(pts) if keep(x, z) for i in FIR(x, z, rr.uniform(1.0, 2.1), k)]
def DRIFTS(seed=3, n=26, area=(-34, 34, -22, 26), avoid=()):
    rr = _r.Random(seed); it = []
    while len(it) < n:
        x, z = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3])
        if any(a <= x <= b and c <= z <= d_ for a, b, c, d_ in avoid): continue
        it.append(LUMP(x, -0.25, z, rr.uniform(2, 5), rr.uniform(0.5, 1.2), rr.uniform(1.6, 3.4), rotY=rr.uniform(0, 180), thru=True))
    return SOFT(it)
def SNOWING(n=150, box=(-16, 16, 0, 26, -8, 18), seed=5, T_=240):
    rr = _r.Random(seed); o = []
    for k in range(n):
        x, y, z = rr.uniform(*box[0:2]), rr.uniform(*box[2:4]), rr.uniform(*box[4:6]); v = rr.uniform(0.045, 0.08) * T_
        o.append(P("ball", [x, y, z], [rr.uniform(0.04, 0.085)] * 3, "#f4f8ff", detail=1, glow=0.35, noShadow=True, noCollide=True, soft=True, anim={"f0": 0, "f1": T_, "ease": "linear", "from": {"pos": [0, v / 2, 0]}, "to": {"pos": [rr.uniform(-2, 2), -v / 2, 0]}}))
    return o
# ---- the town: one winding lane from our house up to the church, houses well apart with their gables to the lane, gardens and firs between them
HILLS = ((6, -30, -112, 150, 56, 92),)
def HILLY(x, z): return max([cy + ry * math.sqrt(max(0, 1 - ((x - cx) / rx) ** 2 - ((z - cz) / rz) ** 2)) for cx, cy, cz, rx, ry, rz in HILLS] + [0])
def LIFT(items, y): return [dict(i, pos=[i["pos"][0], round(i["pos"][1] + y, 3), i["pos"][2]]) for i in items]
LANE_ = ((10, 20), (10, 6), (10, -8), (4, -22), (-7, -36), (-10, -50), (-1, -64), (10, -78), (9, -92), (4, -104))
def LANE(u):
    """the middle of the lane, u = 0 (our house) .. 9 (the church)"""
    k = min(int(u), 8); f = u - k; p = [LANE_[max(0, min(9, k + d_))] for d_ in (-1, 0, 1, 2)]; return tuple(0.5 * (2 * p[1][a] + (p[2][a] - p[0][a]) * f + (2 * p[0][a] - 5 * p[1][a] + 4 * p[2][a] - p[3][a]) * f * f + (3 * p[1][a] - p[0][a] - 3 * p[2][a] + p[3][a]) * f ** 3) for a in (0, 1))
def CHALET(x, z, y=0, w=8.5, d=10, h=6, yaw=0, wall="#8a3f34", door="#2c4a5e", lit=(1, 1, 0), seed=1):
    """a small house with its pointed gable to the front, thick round snow on the roof, a porch, a chimney; the front looks along +z"""
    q = _rot(x, z, yaw); rr = _r.Random(seed); at_ = lambda a, b: [round(v, 3) for v in q(a, b)]
    B = lambda a, yy, b, sz, c, **k: P("box", [at_(a, b)[0], yy, at_(a, b)[1]], sz, c, rotY=yaw, **k); BL = lambda a, yy, b, sz, **k: P("ball", [at_(a, b)[0], yy, at_(a, b)[1]], sz, SNOWC, detail=3, rough=0.9, rotY=yaw, **k)
    T_ = "#efe6d8"; it = [B(0, -1.2, 0, [w + 0.5, 4.0, d + 0.5], "#6c6a72", tex={"kind": "stone", "tile": 2.0}), B(0, h / 2 + 0.4, 0, [w, h, d], wall, tex=WDS)] + [B(s * w / 2, h / 2 + 0.4, d / 2, [0.45, h, 0.45], T_) for s in (-1, 1)]
    r = w / 2 + 1.0; top = h + 0.4
    it += [P("box", [at_(0, 0)[0], top, at_(0, 0)[1]], [d - 0.1, w / math.sqrt(2), w / math.sqrt(2)], wall, tex=WDS, rotY=yaw + 90, rotX=45, order="YXZ")]
    for s in (-1, 1):
        a, b = at_(s * r / 2, 0); it += [P("box", [a, top + r / 2 + 0.1, b], [d + 2.0, 0.4, r * math.sqrt(2)], "#4a342a", rotY=yaw + 90, rotX=s * 45, order="YXZ")]
        a, b = at_(s * (r / 2 + 0.3), 0); it += [P("box", [a, top + r / 2 + 0.55, b], [d + 2.3, 0.75, r * math.sqrt(2) + 0.3], SNOWC, rough=0.9, rotY=yaw + 90, rotX=s * 45, order="YXZ")]
        it += [BL(s * (r + 0.15), top + 0.15, 0, [0.62, 0.5, d / 2 + 1.25])]
        a, b = at_(s * r / 2, d / 2 + 1.05); it += [P("box", [a, top + r / 2 - 0.05, b], [0.22, 0.6, r * math.sqrt(2)], T_, rotY=yaw + 90, rotX=s * 45, order="YXZ")]
    it += [BL(0, top + r + 0.5, 0, [0.75, 0.5, d / 2 + 1.25])]
    def win(a, wy, on, s_, sh=True): return [B(a, wy, d / 2 + 0.06, [s_ + 0.5, s_ + 0.6, 0.2], T_), B(a, wy, d / 2 + 0.15, [s_, s_ + 0.1, 0.14], "#ffc470" if on else "#0c1220", **(dict(glow=0.95) if on else dict(rough=0.15))), B(a, wy, d / 2 + 0.25, [0.13, s_, 0.06], T_), B(a, wy, d / 2 + 0.25, [s_, 0.13, 0.06], T_), BL(a, wy - s_ / 2 - 0.25, d / 2 + 0.3, [s_ / 2 + 0.45, 0.2, 0.35])] + ([B(a + e * (s_ / 2 + 0.62), wy, d / 2 + 0.08, [0.62, s_ + 0.4, 0.14], door, tex=WDS) for e in (-1, 1)] if sh else [])
    m = rr.choice((-1, 1)); it += win(m * w * 0.23, 3.5, lit[0], 2.3) + win(0, top + 1.5, lit[1], 1.8, False)
    dx = -m * w * 0.24; it += [B(dx, 2.6, d / 2 + 0.08, [2.4, 4.6, 0.2], T_), B(dx, 2.5, d / 2 + 0.18, [1.9, 4.2, 0.2], door, tex=WDS), B(dx, 0.4, d / 2 + 1.0, [3.0, 0.7, 1.8], "#77757e"), B(dx, 5.1, d / 2 + 0.9, [3.0, 0.2, 1.9], "#4a342a"), BL(dx, 5.3, d / 2 + 0.9, [1.6, 0.42, 1.05])]
    it += [B(m * w * 0.25, top + r * 0.75 + 1.0, -d * 0.2, [1.3, r * 0.9 + 1.6, 1.3], "#7a4a40", tex={"kind": "stone", "tile": 1.2}), BL(m * w * 0.25, top + r * 1.2 + 1.9, -d * 0.2, [0.95, 0.4, 0.95])]
    it += [BL(s * rr.uniform(w * 0.55, w * 0.75), 0.2, d / 2 + rr.uniform(0.5, 2.5), [rr.uniform(1.2, 1.9), rr.uniform(0.9, 1.4), rr.uniform(1.1, 1.6)]) for s in (-1, 1)]
    return LIFT(it, y)
SMOKE_AT = []
def CHIMNEYS(n=7):
    """smoke from the nearest chimneys of the town"""
    seen = list(dict.fromkeys(SMOKE_AT)); near = sorted(seen, key=lambda p: abs(p[0]) - p[2])[:n]; return [STEAM([x, y, z], 6, 0.9, "#8c9cc8", 0.3, 1.4, 6.0) for x, y, z in near]
def PICKET(x0, z0, x1, z1):
    n = max(2, int(math.hypot(x1 - x0, z1 - z0) / 1.1)); a = math.degrees(math.atan2(-(z1 - z0), x1 - x0)); L = math.hypot(x1 - x0, z1 - z0); y0, y1 = HILLY(x0, z0), HILLY(x1, z1); o = []
    for k in range(n + 1): f = k / n; x, z = x0 + (x1 - x0) * f, z0 + (z1 - z0) * f; o += [P("box", [x, HILLY(x, z) + 0.9, z], [0.42, 2.0, 0.16], "#e6e2da", rotY=a), P("ball", [x, HILLY(x, z) + 1.95, z], [0.3, 0.16, 0.2], SNOWC, detail=2)]
    return o + [P("box", [(x0 + x1) / 2, (y0 + y1) / 2 + v, (z0 + z1) / 2], [L, 0.2, 0.12], "#cfcac0", rotY=a, rotZ=math.degrees(math.atan2(y1 - y0, L)), order="YXZ") for v in (0.7, 1.4)]
def CLOCK(x, z, y, lit=True):
    q = _rot(x, z, 14); f = lambda a, b, yy: [q(a, b)[0], yy, q(a, b)[1]]; B = lambda a, yy, b, sz, c, **k: P("box", f(a, b, yy), sz, c, rotY=14, **k)
    it = [B(0, 11, 0, [7, 30, 7], "#5e5a66", tex={"kind": "stone", "tile": 2.2}), B(0, 26.4, 0, [8.2, 1.0, 8.2], "#3c3a46"), P("cyl", f(0, 0, 32), [0.0, 10.5, 6.6], "#e8f0fe", segments=4, rotY=59, flat=True), P("ball", f(0, 0, 37.6), [0.5] * 3, GILT, metal=0.9, rough=0.3)]
    it += [P("cyl", f(0, 3.6, 21.6), [2.9, 0.3, 2.9], "#3c3a46", rotX=90, rotY=14, segments=32), P("cyl", f(0, 3.72, 21.6), [2.5, 0.3, 2.5], "#ffe2a0", rotX=90, rotY=14, segments=32, **(dict(glow=0.9) if lit else {}))] + [B(0, 22.4, 3.95, [0.28, 1.7, 0.1], "#1a1822"), B(0.5, 21.5, 3.95, [1.3, 0.28, 0.1], "#1a1822")] + [B(0, yy, 3.55, [1.3, 2.6, 0.2], "#ffc470", glow=0.8) for yy in (8, 14)]
    return LIFT(it, y)
HOUSE_C = ("#d0503c", "#e0a048", "#5a86bc", "#6a9a6c", "#e0d0ac", "#b87050", "#8a72b0")
def BIGTOWN(night=True, out=None, seed=11):
    """about thirty houses along the lane and out to the sides. out(y): the frame when the lights at that height go dark"""
    rr = _r.Random(seed); it = [P("ball", [a, b, c], [d_, e, f_], "#dfe8f8", detail=7, rough=0.95, noCollide=True) for a, b, c, d_, e, f_ in HILLS]; G_ = (lambda q, y: GOINGOUT(q, out(y))) if out else (lambda q, y: q)
    for k in range(100): x, z = LANE(k * 0.09); it += [P("ball", [x, HILLY(x, z) - 0.1, z], [3.1, 0.24, 2.2], "#a9b8d8", detail=3, rough=0.7)] if k > 3 else []      # the trodden lane
    pts, lamps = [], []
    for u, s, off in ((3.05, -1, 19), (2.7, 1, 13), (3.75, 1, 14), (3.9, -1, 13), (4.75, 1, 13), (5.0, -1, 14), (5.8, 1, 14), (6.0, -1, 13), (6.9, 1, 13), (7.1, -1, 14)):
        (x, z), (x2, z2) = LANE(u), LANE(u + 0.05); L = math.hypot(x2 - x, z2 - z); nx, nz = -(z2 - z) / L * s, (x2 - x) / L * s; pts.append((x + nx * off, z + nz * off, max(-52, min(52, math.degrees(math.atan2(-nx, -nz)) * 0.62 if abs(math.degrees(math.atan2(-nx, -nz))) < 120 else 40 * -nx))))
    pts += [(x, z, max(-38, min(38, -x * 0.5))) for x, z in ((-44, -6), (46, -8), (-34, -26), (38, -30), (-42, -48), (37, -52), (-54, -28), (60, -26), (-36, -70), (44, -74), (-62, -8), (66, -2), (-60, -62), (64, -56), (-30, -90), (40, -96), (-56, -88), (68, -84))]
    for n, (x, z, a) in enumerate(pts):
        y = HILLY(x, z) - 0.2; w = rr.choice((8, 8.8, 9.6)); h = rr.choice((5.4, 6, 7)); far = y > 30
        it += G_(CHALET(x, z, y, w=w, d=rr.uniform(9, 11), h=h, yaw=a + rr.uniform(-6, 6), wall=HOUSE_C[(n * 3) % 7], door=("#2c4a5e", "#7a2a24", "#3a5a44", "#5e2c4a")[n % 4], lit=(night and rr.random() < 0.85, night and rr.random() < 0.6), seed=n), y)
        if n % 2 == 0: SMOKE_AT.append((x + 1, y + h + w * 0.75 + 3.0, z - 2))
        for k in range(2): bx, bz = x + rr.choice((-1, 1)) * rr.uniform(8.5, 11), z + rr.uniform(-6, 5); it += LIFT(FIR(bx, bz, rr.uniform(0.7, 1.25), n * 3 + k), HILLY(bx, bz) - 0.4) if min(math.hypot(bx - X, bz - Z) for X, Z, _ in pts) > 7.5 and min(math.hypot(bx - LANE(u / 4)[0], bz - LANE(u / 4)[1]) for u in range(36)) > 5 else []
    for k, u in enumerate((2.3, 3.2, 4.1, 5.0, 5.9, 6.8, 7.7)):
        (x, z), (x2, z2) = LANE(u), LANE(u + 0.05); L = math.hypot(x2 - x, z2 - z); s = 1 if k % 2 else -1; x, z = x - (z2 - z) / L * 4.4 * s, z + (x2 - x) / L * 4.4 * s; y = HILLY(x, z); it += G_(LIFT(LAMP_POST(x, z, night) + [P("ball", [x, 7.1, z], [0.75, 0.3, 0.75], SNOWC, detail=2)], y), y)
        pass
    for u, s in ((2.35, 1), (3.3, -1), (4.3, 1), (5.4, -1)):
        q = [];
        for v in (u, u + 0.42): (x, z), (x2, z2) = LANE(v), LANE(v + 0.05); L = math.hypot(x2 - x, z2 - z); q += [x - (z2 - z) / L * 5.6 * s, z + (x2 - x) / L * 5.6 * s]
        it += PICKET(*q)
    cx, cz = 5, -112; it += G_(CLOCK(cx, cz, HILLY(cx, cz) - 1, night) + CHALET(cx + 9, cz - 2, HILLY(cx, cz) - 0.6, w=11, d=16, h=8, yaw=8, wall="#b8a88a", lit=(night, night), seed=3), 60)
    t = [(s * rr.uniform(26, 120), rr.uniform(-150, -104)) for s in (-1, 1) for _ in range(20)] + [(s * rr.uniform(78, 125), rr.uniform(-100, 10)) for s in (-1, 1) for _ in range(14)]
    return it + [i for k, (x, z) in enumerate(t) for i in LIFT(FIR(x, z, rr.uniform(1.1, 2.0), k), HILLY(x, z) - 0.8)]
def SNOWMAN(x, z, s=1.0, yaw=0):
    q = _rot(x, z, yaw); B = lambda a, y, b, sz, c, **k: P("ball", [q(a * s, b * s)[0], y * s, q(a * s, b * s)[1]], [v * s for v in sz], c, detail=4, rough=0.9, rotY=yaw, **k)
    return [B(0, 1.1, 0, [1.35, 1.25, 1.35], SNOWC), B(0, 2.85, 0, [1.0, 0.95, 1.0], SNOWC), B(0, 4.2, 0, [0.72, 0.7, 0.72], SNOWC), B(0, 4.15, 0.95, [0.1, 0.1, 0.42], "#e8782a")] + [B(e * 0.26, 4.42, 0.62, [0.1, 0.12, 0.08], "#14141a") for e in (-1, 1)] + [B(0, y, 0.95 + 0.1 * (y < 3), [0.1, 0.1, 0.08], "#14141a") for y in (2.6, 3.1)] \
        + [P("cyl", [x, 3.62 * s, z], [0.82 * s, 0.34 * s], "#c8342c"), P("cyl", [x, 4.78 * s, z], [0.95 * s, 0.12 * s], "#22242c"), P("cyl", [x, 5.2 * s, z], [0.58 * s, 0.8 * s], "#22242c")]
def WOODPILE(x, z, n=6):
    return [P("cyl", [x, 0.42 + 0.72 * r, z + 0.84 * (k + 0.5 * r)], [0.42, 3.2], ("#7a4c2c", "#8a5a34", "#6a4026")[(k + r) % 3], rotZ=90) for r in range(3) for k in range(n - r)] + [P("ball", [x, 2.35, z + 0.84 * (n - 1) / 2], [1.8, 0.4, 0.42 * n - 0.6], SNOWC, detail=3, rough=0.9)]
def GARDEN(night=True):
    """the gardens in front of the lane: rolling drifts, bushes under snow, a snowman, a woodpile, a sled left out"""
    rr = _r.Random(21); o = []
    for k in range(64):
        x, z = -34 + 70 * ((k * 0.754878) % 1), 21 + 32 * ((k * 0.569840 + 0.3) % 1)
        if abs(x - (10 + 5 * ((z - 20) / 46) ** 2)) < 6.0 or math.hypot(x + 3.4, z - 31) < 4 or math.hypot(x + 12, z - 29) < 4 or math.hypot(x - 0.6, z - 38) < 4: continue
        o += [P("ball", [x, -0.15, z], [rr.uniform(3.2, 5.4), rr.uniform(0.75, 1.35), rr.uniform(1.8, 3.0)], "#d4def2", detail=5, rough=0.95, rotY=rr.uniform(-25, 25))]
        if k % 3 == 0:                                    # a round bush, green low down, with lumps of snow lying on it
            for e, r in ((-1.25, 1.15), (0, 1.5), (1.2, 1.05)): o += [P("ball", [x + e, 0.75 + 0.3 * r, z], [r, r, r], "#2f5240", detail=3), P("ball", [x + e, 0.95 + 0.75 * r, z - 0.05], [r * 0.93, r * 0.62, r * 0.93], SNOWC, detail=4, rough=0.9)]
    return o + LIFT(SNOWMAN(-3.4, 31, 0.95, 20), 0.5) + LIFT(WOODPILE(-12, 27), 0.3) + SLED2(0.6, 38, 35)
FLAMPS = ((-8.5, 36), (19.4, 31))
def FOREGROUND(night=True):
    """what lies in front of our house in the widest views: the lane goes on towards us between fences, lamps and firs"""
    it = [P("ball", [10 + 5 * (k / 24) ** 2 + 1.2 * math.sin(k * 0.4), -0.1, 20 + 1.9 * k], [3.3, 0.24, 2.3], "#a9b8d8", detail=4, rough=0.7) for k in range(25)]
    for s, z0, z1 in ((-1, 25, 36), (1, 34, 50)): it += PICKET(10.5 + s * 6.2, z0, 12.5 + s * 6.6, z1)
    it += [i for k, (x, z, s) in enumerate(((-13, 34, 1.0), (-19, 44, 1.35), (-16, 27, 0.8), (27, 33, 0.9), (32, 45, 1.2), (-27, 36, 1.3), (-7.5, 51, 0.55))) for i in FIR(x, z, s, k + 5)]
    for x, z in FLAMPS: it += LAMP_POST(x, z, night) + [P("ball", [x, 7.1, z], [0.75, 0.3, 0.75], SNOWC, detail=2)]
    it += GARDEN(night)
    return SOFT(it + [P("ball", [x + 0.9 * (k % 2), 0.04, z], [0.75, 0.05, 1.0], "#7c8cb8", detail=3) for x, z0 in ((-9, 20),) for k in range(9) for z in (z0 + 3.4 * k,)])
LANEGLOW = lambda **k: [LAMPL(LANE(u)[0], HILLY(*LANE(u)) + 9, LANE(u)[1], 330, 30, "#ffab5c", **k) for u in (2.8, 4.4, 6.2)] + [LAMPL(-46, 9, 4, 200, 26, "#ffab5c", **k), LAMPL(47, 9, 4, 200, 26, "#ffab5c", **k)] + [LAMPL(x, 5.4, z + 0.6, 95, 20, "#ffab5c", **k) for x, z in FLAMPS]
def GOINGOUT(items, f): f = round(f); return [j for i in items for j in ([dict(i, show=[-999, f]), {**{k: v for k, v in i.items() if k not in ("glow", "noShadow")}, "color": "#10141f", "rough": 0.2, "show": [f, 9999]}] if i.get("glow", 0) > 0.4 else [i])]
WALLS = ("#8a4038", "#4a6a90", "#5c4a40", "#4c5648", "#6a4a40", "#4a5262", "#5e5644")
def STREET(hole=True, lit=(1, 0), near=True):
    it = COTTAGE(0, 0, hole=hole, lit=lit, seed=1)
    for k, (x, z, yaw, w) in enumerate(((-21, -5, 14, 10), (24, -7, -16, 10))): it += COTTAGE(x, z, w=w, yaw=yaw, wall=WALLS[k % 5], seed=k + 4, lit=((0, 1), (1, 0))[k], door=("#2c4a5e", "#5e5a2a", "#5e2c4a", "#2a5e48")[k % 4])
    return it + SOFT(LAMP_POST(9.6, 9.5, True)) + DRIFTS(avoid=((-9, 9, -8, 26), (3, 17, -8, 28)))
NIGHTAIR = [SKYN([-60, 150, -420, 34], count=500)]
def TOWN(*extra, hole=True, lit=(1, 0), night=True): return NIGHTAIR + [{**props(STREET(hole, lit)), "still": True}, {**props(BIGTOWN(night)), "still": True}, props(SNOWING()), LAMPL(9.6, 6.0, 9.5, 46, 17, "#ffc888")] + ([LAMPL(2.9, 6.0, 3.4, 60, 10, "#ffb050"), LAMPL(2.9, 3.6, 5.6, 14, 7, "#ffb050")] if hole else []) + list(extra)
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
# ==== THE WHOLE STORY (storyboard 2026-12-26)
WPAPER = dict(tex={"kind": "fabric", "tile": 1.2}); IN_ = "#7a4a34"
def GLASSROOM(*extra):
    """our dark front room, seen towards the window"""
    return NIGHTAIR + [props([P("box", [-7.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [9.2, 6, 3], [8, 14, 0.5], IN_, **WPAPER), P("box", [1.0, 1.0, 3], [9, 3.0, 0.5], IN_, **WPAPER), P("box", [1.0, 13.2, 3], [9, 5.2, 0.5], IN_, **WPAPER), P("box", [1.0, 2.55, 3.4], [8.6, 0.4, 1.2], "#5a524a"), P("box", [0, 0.1, 8], [24, 0.2, 10], "#6a4a34", tex=WDS)] + [P("box", [x, 6.5, 3.3], [0.5, 7.8, 0.4], "#d8cfc0") for x in (-3.0, 5.0)] + [P("box", [1.0, 10.5, 3.3], [8.5, 0.5, 0.4], "#d8cfc0")] + SNOWING(60, (-4, 6, 0, 14, -1, 2.6)) + FOREST()),
        LAMPL(-9, 14, 0, 160, 26, "#7f9fff"), LAMPL(9, 12, -6, 160, 26, "#7f9fff")] + list(extra)

import re as _re
_norm = lambda t: _re.sub(r"[^a-z']", "", t.lower()); _WS = [_norm(x["w"]) for x in W]; _POS = [0]
def I(phrase, k=0):
    """index of a phrase's first word, searched forward from the last hit (the script order); +k words"""
    q = [_norm(t) for t in phrase.split()]
    for i in range(_POS[0], len(_WS)):
        if _WS[i:i + len(q)] == q: _POS[0] = i; return i + k
    raise SystemExit("not in the script: " + phrase)
def FRW(i): return fr(i) if i < len(W) else round(W[-1]["end"] * 30)
SHOTLIST = []
def SHOT(id, phrase, scene, actors, camera, vfx=(), **kw):
    """starts on the first word of `phrase`; actors with carried vfx -1 hang on the first knocker"""
    vfx = list(vfx); kn = next((k for k, v in enumerate(vfx) if v["type"] == "knocker"), None); a = SHOTLIST[-1][1]
    actors = [dict(x, carried=dict(x["carried"], vfx=kn)) if x.get("carried") else x for x in actors]
    S(id, a, scene, actors, camera, vfx=vfx, dress=False, **kw)
def CUT(phrase, k=0):
    """the next shot begins on this phrase; returns the first word's index"""
    i = I(phrase, k); at(i); SHOTLIST.append((phrase, i)); return i
def LENTO(phrase, k=0):
    p = _POS[0]; n = I(phrase, k); _POS[0] = p; return FRW(n) - FRW(SHOTLIST[-1][1])
def F_(phrase, k=0):
    """local frame of a word inside the shot being written"""
    p = _POS[0]; n = I(phrase, k); _POS[0] = p; return fr(n) - fr(SHOTLIST[-1][1])
def CM(p0, t0, p1=None, t1=None, fov=NORMAL, ease="easeInOutSine", **kw): return path([(p0, t0), (p1 or p0, t1 or t0)], fov, ease=ease, **kw)
def WHO(n, x, z, yaw=0, face="neutralTalk", clips=(), faces=(), **kw):
    a = CHAR(n, x, z, yaw, face, (), clips=[AT(c, f) for c, f in clips], talk=None, **({"blink": False} | kw)); return FACES(a, (0, face), *faces) if faces else a
def K_(x, z, yaw=0, face="neutralTalk", clips=(), faces=(), **kw): return WHO("kit", x, z, yaw, face, clips, faces, **kw)
def HANG(n, face="scream", clips=(("floatPanic", -9),), yaw=0, at=(0, -1.15, 3.55), grip=4.1, on=None, **kw): return WHO(n, 0, 0, yaw, face, clips, contactShadow=0, carried={"vfx": -1, "part": "mouth", "at": list(at), "grip": grip, **({"on": on} if on else {})}, **kw)
def RIDE(n, x, z, face="laugh", clips=(("cheerLoop", 0),), y=2.6, yaw=0, **kw): return WHO(n, 0, 0, yaw, face, clips, contactShadow=0, carried={"vfx": -1, "part": "back", "at": [x, y, z], "grip": 1.6}, **kw)
def MON(h, l=(6, 0, 0), m=0.1, p=0.04, h2=None, l2=None, m2=None, p2=None, T=60, t0=0, g=(0, -4), big=0, yaw=0, by=4.3, bz=-6.5, hip=(0, -3.0, -13), hands=None, grip=None, **kw):
    """him, standing or drifting from one pose to another: h = centre of the face, l = pitch, yaw, roll; the body follows behind the head"""
    r_ = lambda q, dx, dy, dz: [round(q[0] + dx * math.cos(math.radians(yaw)) + dz * math.sin(math.radians(yaw)), 3), round(q[1] + dy, 3), round(q[2] - dx * math.sin(math.radians(yaw)) + dz * math.cos(math.radians(yaw)), 3)]
    h2 = h2 or h; l2 = l2 or l; m2 = m if m2 is None else m2; p2 = p if p2 is None else p2; ks = lambda a, b: [[-60, *a], [t0, *a], [t0 + T, *b]]; lk = lambda q: (q[0], q[1] + yaw, q[2])
    H = [[*r_(h, s * 5.6, 0, -1.2)] for s in (-1, 1)]; hands = hands or [[[0, a[0], 1.7, a[2]]] for a in H]; grip = grip or [[[0, yaw + s * -14, 24, 0, 0.3, 1.2, 0]] for s in (-1, 1)]
    return KNOCK(**({"head": ks(h, h2), "look": ks(lk(l), lk(l2)), "mouth": ks((m,), (m2,)), "pupil": ks((p,), (p2,)), "gaze": [[0, *g]], "big": [[0, big]], "body": ks(r_(h, 0, by, bz), r_(h2, 0, by, bz)), "hip": ks(r_(h, *hip), r_(h2, *hip)), "hands": hands, "grip": grip} | kw))
KIND = dict(p=0.9, big=0.85, m=0.05, lid=[[0, 0.24]], g=(0, -4), eyeglow=0.12)
def WALKER(p0, p1, T, hy=9.0, hz=-13.5, N=30, side=4.6, lift=2.6, l=(10, 0, 0), m=0.1, p=0.04, by=3.6, bz=-6.5, g=(0, -4), big=0, bob=0.5, t0=0, **kw):
    """him walking on his hands from p0 to p1 (x, z) in T frames: a hand stays where it stands until it is lifted; the head bobs with the steps"""
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]; D_ = math.hypot(dx, dz); ux, uz = dx / D_, dz / D_; yaw = math.degrees(math.atan2(dx, dz)); X = lambda f, a, s, y: [round(f, 1), round(p0[0] + ux * (D_ * (f - t0) / T + a) + uz * s, 3), round(y, 3), round(p0[1] + uz * (D_ * (f - t0) / T + a) - ux * s, 3)]
    fs = list(range(-30, int(T + t0) + 40, 6)); wv = lambda f, k=0: math.sin(2 * math.pi * (f / N) + k); st = D_ / T * N; H = []
    for s, ph in ((-1, 0.0), (1, 0.5)):
        ks = []
        for k in range(-2, int((T + t0) / N) + 3):
            f0 = (k + ph) * N; a = X(f0, 2.4 + st * 0.35, s * side, 1.6)[1:]; b = X(f0 + N, 2.4 + st * 0.35, s * side, 1.6)[1:]; ks += [[f0, *a], [f0 + N * 0.6, *a], [f0 + N * 0.8, (a[0] + b[0]) / 2, 1.6 + lift, (a[2] + b[2]) / 2]]
        H.append(ks)
    return KNOCK(**({"head": [X(f, 0, 0.35 * wv(f), hy + bob * wv(f * 2)) for f in fs], "look": [[f, l[0] + 2 * wv(f * 2, 1), yaw + l[1] + 2 * wv(f), l[2] + 3 * wv(f, 1)] for f in fs], "mouth": [[0, m]], "pupil": [[0, p]], "gaze": [[0, *g]], "big": [[0, big]], "body": [X(f, bz, 0.5 * wv(f, 0.8), hy + by + 0.4 * wv(f * 2, 0.7)) for f in fs], "hip": [X(f, hz, 0.7 * wv(f, 1.6), 3.6) for f in fs], "hands": H,
        "grip": [[[0, yaw + 10, 22, 0, 0.3, 1.2, 0]], [[0, yaw - 10, 22, 0, 0.3, 1.2, 0]]]} | kw))
WDI = {"kind": "grit", "tile": 1.6, "strength": 0.4}; WDF = {"kind": "wood", "tile": 6}
FAR = lambda x0, x1, z0, z1, n=16, seed=6: [i for k in range(n) for i in FIR(x0 + (x1 - x0) * ((k * 0.618) % 1), z0 + (z1 - z0) * ((k * 0.381) % 1), 1.3 + 0.12 * (k % 5), k + seed)]
# ---- small things
WARM, COLD = "#ffb878", "#88a8ff"
def RING(p, r=8, w=90, c="#7f9fff"): return [LAMPL(p[0] - r, p[1] + 5, p[2] - 4, w, r * 3, c), LAMPL(p[0] + r, p[1] + 4, p[2] - 5, w, r * 3, c)]
def CHAIR(x, z, yaw=0, c="#a06c3e"): q = _rot(x, z, yaw); B = lambda a, y, b, sz, col=c: P("box", [q(a, b)[0], y, q(a, b)[1]], sz, col, rotY=yaw, tex=WDI, noCollide=True); return [B(0, 0.17, 0.1, [1.9, 0.12, 1.7])] + [B(a, 0.07, b, [0.2, 0.14, 0.2]) for a in (-.8, .8) for b in (-.6, .8)] + [B(a, 2.1, -1.32, [0.2, 3.9, 0.2]) for a in (-.8, .8)] + [B(0, y, -1.32, [1.6, 0.42, 0.14]) for y in (1.7, 2.7, 3.7)]   # seat just under a sitter (thighs at 0.5), back behind his back
def LOWER(items, d=0.32): return [{**i, "pos": [i["pos"][0], round(i["pos"][1] - (d if i["pos"][1] > 2.4 else d / 2 if i.get("size", [0, 0])[1] == 2.5 else 0), 3), i["pos"][2]], **({"size": [i["size"][0], 2.5 - d, *i["size"][2:]]} if i.get("size", [0, 0])[1] == 2.5 else {})} for i in items]   # a table one can rest one's hands on
def PLATE(x, y, z, food=True, s=1.0, c="#f2efe8", **k): return SOFT([TURN([x, y, z], [[0, 0], [0.4 * s, 0], [0.72 * s, 0.1 * s], [0.7 * s, 0.13 * s], [0.4 * s, 0.05 * s], [0, 0.05 * s]], c, rough=0.25, **k)] + ([P("ball", [x - 0.16 * s, y + 0.14 * s, z], [0.3 * s, 0.16 * s, 0.24 * s], "#b06a34", detail=3), P("ball", [x + 0.24 * s, y + 0.12 * s, z + 0.1 * s], [0.16 * s, 0.13 * s, 0.16 * s], "#5a9a3a", detail=2), P("ball", [x + 0.16 * s, y + 0.12 * s, z - 0.2 * s], [0.15 * s, 0.12 * s, 0.15 * s], "#e88a2a", detail=2)] if food else []))
def COOKIE(x, y, z, s=0.3): return SOFT([P("ball", [x, y, z], [s, s * 0.34, s], "#c98a48", detail=3, tex={"kind": "grit", "tile": 0.4, "strength": 0.4})] + [P("ball", [x + s * a, y + s * 0.28, z + s * b], [s * 0.15] * 3, "#3a1c10", detail=2) for a, b in ((-.4, .2), (.3, .4), (.1, -.4), (.5, -.15))])
def HAT(x, y, z, **k): return SOFT([P("cyl", [x, y, z], [0.67, 0.42, 0.67], "#f8f4ec", segments=28, **k)] + [P("ball", [round(x + 0.36 * math.cos(i * 0.9), 3), y + 0.44, round(z + 0.36 * math.sin(i * 0.9), 3)], [0.33] * 3, "#f8f4ec", detail=3, **k) for i in range(7)])
def LANTERN(x, y, z, s=1.0, on=True): return SOFT([P("box", [x, y + 0.5 * s, z], [0.5 * s, 0.7 * s, 0.5 * s], "#ffd080", glow=1.5 if on else 0.05, noShadow=True), P("box", [x, y + 0.1 * s, z], [0.7 * s, 0.14 * s, 0.7 * s], "#2a2a30"), P("cyl", [x, y + 1.0 * s, z], [0.1 * s, 0.3 * s, 0.5 * s], "#2a2a30", segments=4, rotY=45)] + [P("box", [x + a * s, y + 0.5 * s, z + b * s], [0.07 * s, 0.8 * s, 0.07 * s], "#2a2a30") for a in (-.27, .27) for b in (-.27, .27)])
def PAPERS(n, c, f0=0, seed=3, size=(0.8, 0.02, 0.55), spread=5.0, fall=7, T=70, cols=("#f6f0e0", "#ffffff", "#f0d8c0")):
    """letters or homework in the air, each turning on its own way down"""
    rr = _r.Random(seed); return SOFT([P("box", [c[0] + rr.uniform(-1, 1), c[1] + rr.uniform(-1, 1), c[2] + rr.uniform(-1, 1)], list(size), rr.choice(cols), rotY=rr.uniform(0, 180), rotX=rr.uniform(-60, 60), anim={"f0": f0 - rr.randint(4, 30), "f1": f0 + T, "ease": "linear", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [rr.uniform(-spread, spread), -rr.uniform(0.3, 1) * fall, rr.uniform(-spread * .5, spread * .7)], "rot": [rr.uniform(-300, 300), rr.uniform(-200, 200), 0]}}) for _ in range(n)])
def TEAR(x, y, z, f=0, T=40): return P("ball", [x, y, z], [0.055, 0.085, 0.04], "#cfe8ff", detail=3, rough=0.05, glow=0.25, noCollide=True, show=[f, 9999], anim={"f0": f, "f1": f + T, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -0.5, 0.02]}})
def PARROT(x, y, z, s=1.0, yaw=0):
    q = _rot(x, z, yaw); B = lambda a, h_, b, r_, c, **k: P("ball", [q(a * s, b * s)[0], y + h_ * s, q(a * s, b * s)[1]], [v * s for v in r_], c, rotY=yaw, detail=4, **k)
    return SOFT([B(0, 0.75, 0, (0.42, 0.72, 0.42), "#2fae4a"), B(0, 1.55, 0.08, (0.4, 0.4, 0.4), "#e23a2a"), B(0, 1.44, 0.46, (0.15, 0.2, 0.2), "#f2b83a"), B(0, 1.28, 0.42, (0.11, 0.1, 0.13), "#c8862a"), B(-0.4, 0.75, -0.05, (0.14, 0.6, 0.32), "#2a6ae0"), B(0.4, 0.75, -0.05, (0.14, 0.6, 0.32), "#2a6ae0"), B(0, 0.1, -0.35, (0.16, 0.75, 0.12), "#f2c83a", rotX=20)]
        + [B(a, 1.66, 0.38, (0.12, 0.12, 0.08), "#ffffff") for a in (-.2, .2)] + [B(a, 1.66, 0.45, (0.055, 0.055, 0.04), "#101014") for a in (-.2, .2)] + [B(a, 2.0, -0.05, (0.06, 0.2, 0.06), "#f2c83a") for a in (-.1, 0, .1)])
def CAT(x, y, z, s=1.0, yaw=0, c="#d88a3a", kitten=True):
    """a cat with a kitten hanging from its mouth"""
    q = _rot(x, z, yaw); B = lambda sh, a, h_, b, sz, col, **k: P(sh, [q(a * s, b * s)[0], y + h_ * s, q(a * s, b * s)[1]], [v * s for v in sz], col, rotY=yaw, **({"detail": 4} if sh == "ball" else {}), **k); it = []
    def one(ox, oy, oz, k, col, legs=True):
        b = lambda sh, a, h_, d, sz, cc, **kw: B(sh, ox + a * k, oy + h_ * k, oz + d * k, [v * k for v in sz], cc, **kw)
        o = [b("ball", 0, 0.95, 0, (0.36, 0.38, 0.8), col), b("ball", 0, 1.45, 0.85, (0.42, 0.38, 0.38), col), b("ball", 0, 1.33, 1.2, (0.17, 0.12, 0.1), "#fff4e4"), b("ball", 0, 1.4, 1.29, (0.05, 0.04, 0.03), "#d86a6a")] + [b("cyl", a, 1.86, 0.8, (0.0, 0.34, 0.17), col, segments=4) for a in (-.24, .24)] + [b("ball", a, 1.52, 1.17, (0.08, 0.1, 0.05), "#1a1a14") for a in (-.17, .17)] + [b("ball", 0, 1.3 + 0.22 * j, -0.8 - 0.1 * math.sin(j), (0.1, 0.2, 0.1), col) for j in range(4)]
        return o + [b("cyl", a, 0.35, d, (0.1, 0.8, 0.1), col) for a in (-.2, .2) for d in (-.5, .5)]
    it = one(0, 0, 0, 1, c)
    if kitten: it += one(0, 0.62, 1.42, 0.46, "#f0e4d0")
    return SOFT(it)
def SCARF(x, y, z, L=2.6, w=0.62, yaw=0, c="#d8261e", lean=0.0):
    """Dad's red scarf hanging down: real cloth that moves, two white stripes and a fringe at its end"""
    q = _rot(x, z, yaw); o = [P("flag", [x, y, z], [L, w], c, rotZ=-90 + lean, rotY=yaw, seed=2, knit=True)]
    return SOFT(o)
def SLED2(x, z, yaw=0): return SOFT(SLED(x, z, yaw))
def SHAKE(fs, a=0.5): return [{"f0": f, "f1": f + 8, "ampDeg": [a, a * 0.6], "mode": "alt", "decay": 0.72} for f in fs]
def KEYSH(fs, d=0.2): return [[-9, 0, 0, 0, 0, 0, 0]] + [k for f in fs for k in ([f - 1, 0, 0, 0, 0, 0, 0], [f + 1, 0, 0, d, 0, 0, 0], [f + 4, 0, 0, -d * 0.3, 0, 0, 0], [f + 7, 0, 0, 0, 0, 0, 0])]
def DOORLEAF(x, z, c, w=3.6, h=6.6, s=1, hole=False):
    """a plank door seen from inside: cross boards, iron hinges, a brass handle with a keyhole under it; the hinges are at x - w/2"""
    return SOFT([P("box", [x - w / 2 + w / 5 * (k + 0.5), h / 2 + 0.1, z], [w / 5, h, 0.3], c, tex=WDI) for k in range(5)] + [P("box", [x - w / 2 + w / 5 * k, h / 2 + 0.1, z + 0.14 * s], [0.05, h, 0.06], "#241410") for k in range(1, 5)] + [P("box", [x, y, z + 0.2 * s], [w - 0.3, 0.55, 0.14], c, tex=WDI) for y in (1.4, 5.4)] + [P("box", [x - w / 2 + 0.6, y, z + 0.3 * s], [1.2, 0.16, 0.06], "#2a2a30", metal=0.6, rough=0.5) for y in (1.4, 5.4)] + [P("box", [x + w / 2 - 0.5, 3.1, z + 0.18 * s], [0.42, 0.95, 0.08], "#b8862f", metal=0.8, rough=0.35), P("ball", [x + w / 2 - 0.5, 2.85, z + 0.23 * s], [0.07, 0.11, 0.04], "#080608", detail=3)])
def HANDLE(x, z, f=None, w=3.6, s=1, deg=-42, T=14):
    a = {} if f is None else {"anim": {"f0": f, "f1": f + T, "ease": "in", "from": {"rot": [0, 0, 0]}, "to": {"rot": [0, 0, deg]}, "about": [x + w / 2 - 0.5, 3.3, z + 0.4 * s]}}; hx = x + w / 2 - 0.5
    return SOFT([P("cyl", [hx, 3.3, z + 0.36 * s], [0.11, 0.3, 0.11], "#d8a83a", rotX=90, metal=0.9, rough=0.25), P("box", [hx - 0.42, 3.3, z + 0.5 * s], [1.0, 0.17, 0.15], "#d8a83a", metal=0.9, rough=0.25, **a), P("ball", [hx - 0.95, 3.3, z + 0.5 * s], [0.13, 0.13, 0.12], "#d8a83a", metal=0.9, rough=0.25, detail=3, **a)])
def SWING_(items, f, T=16, deg=-104, about=(0, 0, 0)): return [dict(i, anim={"f0": f, "f1": f + T, "ease": "inOut", "from": {"rot": [0, 0, 0]}, "to": {"rot": [0, deg, 0]}, "about": list(about)}) for i in items]
def WALLHOLE(x0, x1, h, z, dx, dw, dh, c, tex=None, t=0.5):
    tx = {"tex": tex or {"kind": "fabric", "tile": 1.2}}; a, b = dx - dw / 2, dx + dw / 2; return [P("box", [(x0 + a) / 2, h / 2, z], [a - x0, h, t], c, **tx), P("box", [(b + x1) / 2, h / 2, z], [x1 - b, h, t], c, **tx), P("box", [dx, (h + dh) / 2, z], [dw, h - dh, t], c, **tx)]
def FRAME_(dx, dw, dh, z, c="#d8cfc0"): return SOFT([P("box", [dx + s * (dw / 2 + 0.2), dh / 2, z], [0.45, dh + 0.4, 0.24], c) for s in (-1, 1)] + [P("box", [dx, dh + 0.22, z], [dw + 0.9, 0.45, 0.24], c)])
def PICTURE(x, y, z, w=1.6, h=1.3, art=("#88b8d8", "#5a8a4a"), yaw=0): q = _rot(x, z, yaw); B = lambda a, b, d, sz, c, **k: P("box", [q(a, d)[0], y + b, q(a, d)[1]], sz, c, rotY=yaw, **k); return SOFT([B(0, 0, 0, [w, h, 0.12], "#a8762a", metal=0.5, rough=0.4), B(0, h * 0.14, 0.06, [w - 0.3, h * 0.55, 0.05], art[0]), B(0, -h * 0.27, 0.06, [w - 0.3, h * 0.28, 0.05], art[1])])
# ---- our house, inside: door in the back wall (x -4), the table to the right, the fire in the wall behind the camera
DX, DZ, HZ = -4.0, -6.0, 10.0
def TABLESET(x=5.0, z=-0.5, plates=(1, 1, 1), dadfood=False, dadchair=True, chair2=True, cx=5.3):
    it = SOFT([P("box", [x, 2.62, z], [6.6, 0.26, 3.2], "#b07a48", tex=WDI), P("box", [x, 2.77, z], [6.9, 0.05, 1.3], "#b8342c", tex={"kind": "fabric", "tile": 0.6})] + [P("box", [x + a, 1.25, z + b], [0.36, 2.5, 0.36], "#8e5c34", tex=WDI) for a, b in ((-3.25, -1.2), (3.25, -1.2), (-3.1, 1.2), (2.3, 1.2))] + [P("cyl", [x - 0.1, 3.15, z - 0.2], [0.13, 0.7], "#f4ead0"), P("ball", [x - 0.1, 3.64, z - 0.2], [0.08, 0.17, 0.08], "#ffc860", glow=2.0, detail=3, noShadow=True)])
    ch = CHAIR(x - 1.9, z - 3.3, 0) + (CHAIR(x + 2.0, z - 3.3, 0) if chair2 else []) + (CHAIR(x + cx, z + 1.2, -80, "#9a5a2c") if dadchair else [])
    for on, (px, pz), food in zip(plates, ((x - 1.9, z - 0.95), (x + 2.0, z - 0.95), (x + 2.6, z + 0.75)), (True, True, dadfood)): it += PLATE(px, 2.8, pz, food) if on else []
    return LOWER([i for i in it if i not in ch]) + ch
def HOMEIN(open_=None, plates=(1, 1, 1), dadchair=True, dadfood=False, handle=None, door=True, back=False, dark=False, knock=None, table=True, chair2=True, cx=5.3):
    """walls all round, so that the camera can stand at the door and see the faces of those who look at it"""
    WL, WD2 = "#8a9a78", "#a8744a"; it = WALLHOLE(-12, 12, 11, DZ, DX, 3.8, 6.8, WL) + [P("box", [s * 12, 5.5, 2], [0.5, 11, 16.6], WL, tex={"kind": "fabric", "tile": 1.2}) for s in (-1, 1)] + [P("box", [0, 5.5, HZ], [24.5, 11, 0.5], WL, tex={"kind": "fabric", "tile": 1.2}), P("box", [0, 0.05, 2], [24, 0.12, 16.4], "#a87448", tex=WDF), P("box", [0, 11.1, 2], [24.5, 0.3, 16.6], "#7a5a40", tex=WDF)] + SOFT([P("box", [x, 10.7, 2], [0.5, 0.6, 16.4], "#5a3a24", tex=WDI) for x in (-8, -2.6, 2.8, 8.2)])
    it += SOFT([P("box", [(-12 - 5.9) / 2, 1.2, DZ + 0.32], [6.1, 2.4, 0.16], WD2, tex=WDI), P("box", [(12 - 2.1) / 2, 1.2, DZ + 0.32], [14.1, 2.4, 0.16], WD2, tex=WDI), P("box", [0, 1.2, HZ - 0.32], [24, 2.4, 0.16], WD2, tex=WDI)] + [P("box", [s * 11.7, 1.2, 2], [0.16, 2.4, 16], WD2, tex=WDI) for s in (-1, 1)])
    it += FRAME_(DX, 3.8, 6.8, DZ + 0.3) + SOFT([P("box", [DX, 0.14, DZ + 1.9], [3.6, 0.08, 2.0], "#8a3a34", tex={"kind": "fabric", "tile": 0.5})])
    it += SOFT([P("box", [-9.2, 5.2, DZ + 0.36], [3.2, 0.2, 0.3], "#6a4426")] + [P("cyl", [-10.2 + k * 1.0, 5.0, DZ + 0.6], [0.06, 0.4], "#c8a03a", rotX=90, metal=0.8) for k in range(3)]) + SOFT([P("box", [-10.2, 3.7, DZ + 0.62], [1.1, 2.6, 0.4], "#e8a030", tex={"kind": "fabric", "tile": 0.5}), P("box", [-9.2, 4.0, DZ + 0.6], [0.9, 2.0, 0.4], "#1c1c22", tex={"kind": "fabric", "tile": 0.5})])
    it += SOFT([P("box", [3.6, 6.2, DZ + 0.3], [3.0, 2.8, 0.1], "#101a34", rough=0.1), P("box", [3.6, 6.2, DZ + 0.4], [0.16, 2.8, 0.1], "#d8cfc0"), P("box", [3.6, 6.2, DZ + 0.4], [3.0, 0.16, 0.1], "#d8cfc0")] + [P("box", [3.6 + s * 1.6, 6.2, DZ + 0.42], [0.24, 3.2, 0.2], "#d8cfc0") for s in (-1, 1)] + [P("box", [3.6, 6.2 + s * 1.5, DZ + 0.42], [3.4, 0.24, 0.2], "#d8cfc0") for s in (-1, 1)] + [P("box", [3.6 + s * 1.95, 6.0, DZ + 0.55], [0.9, 3.9, 0.2], "#a83a34", tex={"kind": "fabric", "tile": 0.6}) for s in (-1, 1)])
    it += PICTURE(8.6, 6.4, DZ + 0.36, 2.0, 1.6) + PICTURE(-8.6, 7.6, DZ + 0.36, 1.3, 1.6, ("#e8c88a", "#a85a3a"))
    # the fire in the front wall: seen when the camera looks from the door
    it += SOFT([P("box", [s * 2.2 + 3, 2.2, HZ - 0.7], [1.0, 4.4, 1.2], "#8a8078", tex={"kind": "stone", "tile": 1.2}) for s in (-1, 1)] + [P("box", [3, 4.6, HZ - 0.8], [6.2, 0.5, 1.6], "#6a4426", tex=WDI), P("box", [3, 7.9, HZ - 0.5], [4.4, 6.2, 0.8], "#8a8078", tex={"kind": "stone", "tile": 1.2}), P("box", [3, 2.1, HZ - 0.3], [3.6, 4.2, 0.2], "#140c0a")] + [P("cyl", [3 + a, 0.5, HZ - 0.8], [0.22, 2.4], "#3a2418", rotZ=90, rotY=b) for a, b in ((0, 12), (0.2, -20))] + ([] if dark else [P("ball", [3 + a, 1.1 + b, HZ - 0.7], [0.4, 0.7, 0.2], "#ff9030", glow=1.6, detail=3, flicker=0.3, noShadow=True) for a, b in ((-.5, 0), (.1, .25), (.6, 0))]))
    it += PICTURE(-5.5, 6.2, HZ - 0.36, 2.2, 1.8, yaw=180) + PICTURE(-8.6, 5.6, HZ - 0.36, 1.4, 1.7, ("#c86a5a", "#e8c89a"), yaw=180) + SOFT([P("box", [-7, 3.0, HZ - 1.0], [4.6, 0.2, 1.4], "#6a4426", tex=WDI)] + [P("box", [-7 + a, 1.5, HZ - 1.0], [0.2, 3.0, 1.3], "#6a4426", tex=WDI) for a in (-2.2, 2.2)] + [P("cyl", [-7.6, 3.7, HZ - 1.0], [0.34, 1.1, 0.24], "#4a7a9a"), P("ball", [-7.6, 4.6, HZ - 1.0], [0.6, 0.5, 0.6], "#4a8a3a", detail=3)])
    if back: it += SOFT([P("box", [(-14 + DX - 1.9) / 2, 4.3, DZ - 0.4], [DX - 1.9 + 14, 8.6, 0.3], "#6a5648", tex=WDI), P("box", [(14 + DX + 1.9) / 2, 4.3, DZ - 0.4], [14 - DX - 1.9, 8.6, 0.3], "#6a5648", tex=WDI), P("box", [DX, 9.0, DZ - 0.4], [3.8, 4.4, 0.3], "#6a5648", tex=WDI), P("box", [0, 9.6, DZ - 1.6], [28, 0.5, 3.4], "#eef4fe", rotX=-28), P("box", [DX, -0.17, DZ - 2.0], [4.6, 0.5, 2.6], "#77757e", tex={"kind": "stone", "tile": 1.6})] + [P("cyl", [-12 + k * 0.62, 8.35 - 0.2 * (k % 4), DZ - 2.9], [0.09, 0.5 + 0.4 * (k % 4), 0.0], "#cfe4ff", segments=6, flat=True) for k in range(40)]) + FRAME_(DX, 3.8, 6.8, DZ - 0.62) + SOFT([P("box", [3.6, 5.6, DZ - 0.6], [2.8, 2.8, 0.1], "#ffc470" if not dark else "#101a2c", glow=0 if dark else 0.7), P("box", [3.6, 5.6, DZ - 0.7], [0.16, 2.8, 0.1], "#cfc6b8"), P("box", [3.6, 5.6, DZ - 0.7], [2.8, 0.16, 0.1], "#cfc6b8")]) + SOFT([TEXT3D(DX + 2.9, 5.2, DZ - 0.62, "7", 1.0, 1.2, "#f0c860", 180, 0.1, glow=0.4, name="NUM")])
    if table: it += TABLESET(plates=plates, dadchair=dadchair, dadfood=dadfood, chair2=chair2, cx=cx)
    leaf = DOORLEAF(DX, DZ, "#8a3228") + HANDLE(DX, DZ, handle); out = [props(it)]
    if door is True and open_ is None: out.append({"type": "mover", "items": leaf, "keys": KEYSH(knock or [], 0.24)})
    elif open_ is not None: out.append(props(SWING_(leaf, *open_, about=(DX - 1.8, 0, DZ)) if open_[0] > -50 else SWING_(leaf, -20, 1, -104, (DX - 1.8, 0, DZ))))
    return out
def OUTSIDE(*extra): return NIGHTAIR + [props(SNOWING(70, (-12, 6, 0, 16, -22, -7)) + [i for k, (x, z) in enumerate([(-16, -34), (-9, -40), (-2, -36), (5, -42), (12, -35), (-22, -44), (18, -45), (-5, -52)]) for i in FIR(x, z, 1.3 + 0.1 * (k % 4), k)] + DRIFTS(5, 14, (-20, 14, -30, -9)))] + list(extra)
FIRE = LAMPL(3, 2.6, 7.6, 90, 18, "#ff9a4a"); TLAMP = LAMPL(5, 6.4, 0.4, 70, 15, "#ffc080")
HLIGHT = [FIRE, TLAMP, LAMPL(-3, 8.5, 2, 60, 18, "#ffb070")]
# ---- other people's doors
def VEST(wall, door, dress=(), knock=(), keyhole=False, floor="#a87448"):
    it = WALLHOLE(-9, 9, 16, -4, 0, 3.8, 6.8, wall) + [P("box", [s * 8.8, 8, 3], [0.5, 16, 14.5], wall, tex={"kind": "fabric", "tile": 1.2}) for s in (-1, 1)] + [P("box", [0, 0.05, 3], [18, 0.12, 14.4], floor, tex=WDF)] + FRAME_(0, 3.8, 6.8, -3.7) + SOFT([P("box", [s * 5.5, 0.4, -3.68], [6.8, 0.8, 0.14], "#d8cfc0") for s in (-1, 1)] + [P("box", [0, 0.14, -1.6], [3.8, 0.08, 2.4], "#6a5a8a", tex={"kind": "fabric", "tile": 0.5})])
    leaf = DOORLEAF(0, -4, door) + HANDLE(0, -4) + ([P("ball", [1.3, 2.85, -3.75], [0.09, 0.13, 0.05], "#ffe27a", glow=2.4, detail=3, noCollide=True)] if keyhole else [])
    return [props(it + list(dress)), {"type": "mover", "items": leaf, "keys": KEYSH(knock, 0.24)}]
# ---- the woods
def WOODS(seed=4, n=46, gap=5.5, z0=-60, z1=12, fog=True, x1=30, far=1.0, still=True):
    rr = _r.Random(seed); it = []; k = 0
    while k < n:
        x, z = rr.uniform(-x1, x1), rr.uniform(z0, z1)
        if abs(x) < gap + 1.5: continue
        it += FIR(x, z, rr.uniform(1.1, 2.0) * far, k + seed); k += 1
    return NIGHTAIR + [{**props(it + DRIFTS(seed, 22, (-x1 * 0.7, x1 * 0.7, z0 * 0.6, z1), avoid=((-3, 3, -60, 30),))), "still": True}, props(SNOWING(110, (-12, 12, 0, 20, -14, 9)))] + ([{"type": "groundfog", "area": [-24, -40, 24, 4], "count": 26, "size": 9, "opacity": 0.16, "color": "#8fa4d8", "y": 4.6}] if fog else [])
# ---- the place where everybody is: a hollow under the biggest tree in the forest
def DEN(cookies=True, big=1.0, bench=True):
    rr = _r.Random(8); it = [P("box", [0, 9 * big, -21 * big], [60, 30 * big, 1], "#4a3424"), P("box", [0, 19 * big, -6 * big], [60, 1, 34 * big], "#3a281c"), P("box", [-22, 9 * big, -6 * big], [1, 30 * big, 34 * big], "#4a3424"), P("box", [22, 9 * big, -6 * big], [1, 30 * big, 34 * big], "#4a3424"), P("box", [0, 0.02, -8 * (big - 1)], [44, 0.12, 34 + 16 * (big - 1)], "#8a6446", tex={"kind": "grit", "tile": 5, "strength": 0.7}), P("box", [0, 0.1, 0.5], [21, 0.08, 9], "#8a3a3a", tex={"kind": "fabric", "tile": 0.7}), P("box", [0, 0.13, 0.5], [19.4, 0.06, 7.6], "#c88a4a", tex={"kind": "fabric", "tile": 0.7})]
    for k in range(64):
        a = math.radians(-14 + 208 * k / 63); R_ = 17 + rr.uniform(-1.2, 1.6); y = rr.uniform(0, 14); it.append(P("ball", [R_ * math.cos(a), y, -2 - R_ * 0.78 * big * math.sin(a)], [rr.uniform(2.6, 4.2), rr.uniform(2.2, 3.4), 2.4], rr.choice(("#7a5a40", "#86654a", "#6e5038")), detail=3, tex={"kind": "grit", "tile": 3, "strength": 0.9}))
    for k in range(13):          # roots that come down the walls
        a = math.radians(6 + 168 * k / 12); x, z = 14.6 * math.cos(a), -2 - 11.2 * big * math.sin(a); pts = [(x * 0.35, 16.5 * big, z * (0.35 if big == 1 else 0.8)), (x * 0.8, 13 * big, z * (0.8 if big == 1 else 0.95)), (x * 1.0, 7, z), (x * 0.96, 0, z * 0.96)]
        for p0, p1 in zip(pts, pts[1:]): it.append(SPAR(p0, p1, 0.95 - 0.02 * k, "#94683e", tex=WDI)); it.append(P("ball", list(p1), [0.62] * 3, "#94683e", detail=3))
    tb = [P("box", [0, 2.62, 0.5], [17, 0.3, 3.4], "#b87c48", tex=WDI)] + [P("cyl", [x, 1.25, 0.5 + b], [0.3, 2.5, 0.36], "#6e4224") for x in (-7.6, 0, 7.6) for b in (-1.1, 1.1)] + [P("box", [0, 2.8, 0.5], [17.2, 0.04, 1.3], "#3f7a5a", tex={"kind": "fabric", "tile": 0.6})]
    for k, x in enumerate((-6.6, -3.4, -0.2, 3.0, 6.2)): tb += PLATE(x, 2.82, 1.4, True, 0.85, ("#f2efe8", "#a8d0e8", "#f2d8a8")[k % 3]) + [P("cyl", [x + 0.95, 3.15, 0.9], [0.2, 0.55, 0.17], ("#d8483a", "#3a7ab0", "#e8b43c")[k % 3])]
    for x in (-5, -1.6, 1.7, 5): tb += [P("cyl", [x, 3.15, 0.4], [0.12, 0.6], "#f4ead0"), P("ball", [x, 3.58, 0.4], [0.07, 0.15, 0.07], "#ffc860", glow=2.0, detail=3, noShadow=True)]
    if cookies: tb += [P("cyl", [-3.6, 2.92, 0.3], [0.95, 0.1], "#c8a878", segments=28)] + [i for a, h_, b in ((-.4, 0, .1), (.3, 0, .3), (.1, 0, -.4), (0, .16, 0)) for i in COOKIE(-3.6 + a, 3.05 + h_, 0.3 + b, 0.34)]
    it += LOWER(tb) + ([P("box", [0.6, 0.17, -2.7], [6.6, 0.14, 1.2], "#8a5a34", tex=WDI)] + [P("box", [x, 0.05, -2.7], [0.3, 0.12, 1.0], "#6e4224") for x in (-2.2, 3.4)] if bench else [])
    for k in range(9):          # lanterns on a string from root to root
        x = -12 + 3 * k; y = 10.6 - 1.2 * math.sin(math.pi * ((k % 4) + 0.5) / 4); it += LANTERN(x, y - 1.0, -5.5, 0.8) + [SPAR((x, y, -5.5), (x + 3, 10.6 - 1.2 * math.sin(math.pi * (((k + 1) % 4) + 0.5) / 4), -5.5), 0.05, "#2a1c14")]
    it += SOFT([P("ball", [x, 0.8, -6.5], [2.4, 0.9, 1.6], c, detail=4, tex={"kind": "fabric", "tile": 0.7}) for x, c in ((-9.5, "#4a6a9a"), (9.5, "#9a4a6a"))])
    return [{**props(SOFT(it)), "still": True}, LAMPL(-5, 6.6, 2.6, 60, 16, "#ffb468"), LAMPL(5, 6.6, 2.6, 60, 16, "#ffb468"), LAMPL(0, 9.4, -4.5, 90, 20, "#ff9e50"), LAMPL(0, 5, 8, 34, 15, "#ffd0a0"), LAMPL(9, 7, -2, 46, 14, "#ffae60"), LAMPL(-9, 7, -2, 46, 14, "#ffae60")]
def SCHOOL(day=False):
    it = [P("box", [0, 6, -6], [26, 12, 0.5], "#7a8a6a" if not day else "#b8c89a", tex={"kind": "grit", "tile": 4}), P("box", [-12, 6, 2], [0.5, 12, 17], "#8a9a78", tex={"kind": "grit", "tile": 4}), P("box", [12, 6, 2], [0.5, 12, 17], "#8a9a78", tex={"kind": "grit", "tile": 4}), P("box", [0, 0.05, 2], [24, 0.12, 17], "#b88450", tex=WDF), P("box", [0, 5.6, -5.6], [12, 4.6, 0.2], "#1f4438"), P("box", [0, 3.2, -5.4], [12.4, 0.2, 0.5], "#8a5a34")] + SOFT([P("box", [s * 6.1, 5.6, -5.55], [0.25, 4.9, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [0, 8.0, -5.55], [12.4, 0.25, 0.3], "#8a5a34"), TEXT3D(0, 6.6, -5.45, "HOMEWORK", 1.0, 10, "#f4f4ec", 0, 0.04, name="CHALK"), TEXT3D(0, 5.0, -5.45, "7 + 7 = ?", 0.9, 9, "#ffe27a", 0, 0.04, name="CHALK")])
    for x in (-7.5, -2.5, 2.5, 7.5):
        for z in (3.2,): it += SOFT([P("box", [x, 2.1, z], [2.8, 0.2, 1.7], "#c88a4a", tex=WDI), P("box", [x, 1.55, z], [2.5, 0.9, 1.3], "#a8703a", tex=WDI)] + [P("box", [x + a, 0.8, z + b], [0.16, 1.6, 0.16], "#4a4a52") for a in (-1.2, 1.2) for b in (-.6, .6)])
    return it + SOFT([P("box", [-7.8, 2.6, -3.0], [4.6, 0.25, 2.0], "#8a5a34", tex=WDI), P("box", [-7.8, 1.3, -3.0], [4.2, 2.6, 1.6], "#7a4c2a", tex=WDI), P("ball", [-9.2, 3.0, -3.0], [0.3] * 3, "#d8322a", detail=4)] + [P("box", [-6.8, 2.85 + k * 0.22, -3.0], [1.1, 0.2, 0.8], c, rotY=8 * k) for k, c in enumerate(("#3a7ab0", "#d8a83a", "#a83a4a"))])
def ROOFSNOW(fs, seed=9):
    """at each knock snow breaks off the eave in uneven lumps, big ones first, then dust"""
    rr = _r.Random(seed); o = []
    for f in fs:
        for _c in range(6):
            cx, cf = rr.uniform(-5.4, 1.0), f + rr.randint(0, 6)
            for k in range(rr.randint(4, 9)):
                big = k == 0; r_ = rr.uniform(0.2, 0.34) if big else rr.uniform(0.04, 0.15); d_ = cf + (0 if big else rr.randint(0, 9)); T_ = rr.randint(14, 24); y = 7.25 + rr.uniform(-0.3, 0.2)
                o.append(P("ball", [round(cx + rr.gauss(0, 0.35), 2), y, round(5.6 + rr.uniform(-.3, .4), 2)], [r_ * rr.uniform(0.8, 1.4), r_ * 0.75, r_], SNOWC, detail=2, noCollide=True, soft=True, show=[d_, d_ + T_], anim={"f0": d_, "f1": d_ + T_, "ease": "in", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [rr.uniform(-.7, .7), 0.35 - y, rr.uniform(-.1, 1.2)], "rot": [rr.uniform(-200, 200), 0, 0]}}))
    return o
D2 = PREMIUM("home", "winter", sky={"top": "#5a8cd0", "horizon": "#ffe2c0", "haze": "#fff0dc"}, fog={"color": "#e8e4ec", "density": 0.0035}, lights={"key": {"color": "#ffe0b0", "intensity": 2.4, "from": [0.6, 0.45, 0.65]}})
D3 = PREMIUM("home", "sunset", sky={"top": "#2c3c74", "horizon": "#f0a078", "haze": "#c88a90"}, fog={"color": "#8a7898", "density": 0.012}, lights={"hemi": {"sky": "#8a90c8", "ground": "#5a5068", "intensity": 0.75}, "key": {"color": "#ffb888", "intensity": 1.5, "from": [0.6, 0.4, 0.55], "shadow": True}}, post={"exposure": 0.95})
DI = PREMIUM("home", "inside", post={"exposure": 1.4, "bloom": {"strength": 0.12, "radius": 0.5, "threshold": 0.95}, "grade": {"saturation": 1.1}}, lights={"hemi": {"sky": "#b89a88", "ground": "#6a5044", "intensity": 0.95}, "key": {"color": "#ffcf9a", "intensity": 0.8, "from": [0.35, 0.8, 0.7], "shadow": True}}, env={"intensity": 0.25}, fog={"color": "#1a1210", "density": 0.002}, sky={"top": "#04060f", "horizon": "#141d3a", "haze": "#1a2446", "cloudCover": 0.0, "baked": 0.0, "cumulus": 0.0})
IN = {"shadow": {"focus": [0, 0, 0], "extent": 26}}
# ======== every night
CUT("Every night")
SHOT("b", 0, D, [K_(0.7, 7.2, 14, "scream", [("tremble", 0), ("jolt", 1), ("jolt", 13), ("jolt", 24)], swing=[3.2, 4, 0, 0])], CM((1.9, 5.0, 13.4), (0.9, 5.95, 0), (1.8, 5.2, 12.0), (1.0, 6.3, 0), shake=[{"f0": 0, "f1": 60, "ampDeg": [0.2, 0.15], "mode": "alt", "decay": 1.0}]),
  GLASSROOM(LAMPL(3.6, 5.6, 12.6, 62, 9, "#ffd8b0"), LAMPL(-2.4, 7.5, 11, 26, 9, "#ffb878"), LAMPL(1.4, 1.5, 4.8, 42, 14, "#dfe6ff"),
    KNOCK(quick=[[13, 24]], head=[[-60, 2.4, 8.4, -2.4], [0, 2.1, 8.1, -1.6], [12, 1.9, 7.9, -1.1], [40, 1.8, 7.8, -0.4]], look=[[-60, 4, 6, -8], [12, 6, 4, -6], [16, 6, 4, 22], [40, 7, 3, 25]], mouth=[[0, 0.12], [14, 0.14], [22, 0.34], [40, 0.4]], pupil=[[0, 0.06], [14, 0.06], [18, 0.0]], gaze=[[0, -14, -10], [12, -14, -10], [15, 2, -3]], body=[[0, 0.6, 12.4, -7.5], [40, 0.8, 12.0, -6.6]], hip=[[0, 0.6, 4.5, -12]],
      hands=[[[-60, -4.0, 5.0, 1.4], [40, -4.0, 5.0, 1.4]], [[-60, 6.5, 6.2, 1.2], [40, 6.5, 6.2, 1.2]]], grip=[[[0, 34, -28, -30, 0.5, 1.2, 0], [14, 34, -28, -30, 0.5, 1.2, 0], [24, 34, -28, -30, 0.8, 1.0, 0]], [[0, -34, -28, 30, 0.5, 1.2, 0], [16, -34, -28, 30, 0.5, 1.2, 0], [26, -34, -28, 30, 0.8, 1.0, 0]]])))
CUT("a monster knocks")
KN = (14, 32, 50); W0, W1 = (-6.45, 5.1, 7.8), (-9.4, 7.0, 10.6); hk = [[-60, *W1]]; gk = [[0, 118, -26, 0, 0.95, 0.15, 1]]
for f_ in KN: hk += [[f_ - 10, *W1], [f_ - 5, W1[0] - 0.5, W1[1] + 0.5, W1[2] + 0.4], [f_ - 1, *W0], [f_ + 2, *W0]]; gk += [[f_ - 5, 118, -34, 0, 0.95, 0.15, 1], [f_ - 1, 118, 18, 0, 0.95, 0.15, 1], [f_ + 2, 118, 18, 0, 0.95, 0.15, 1], [f_ + 7, 118, -26, 0, 0.95, 0.15, 1]]
hk += [[66, -7.4, 5.4, 8.8], [90, -7.0, 6.6, 9.0]]; gk += [[74, 100, 20, 0, 0.35, 1.0, 0]]
SHOT("a", 0, DT, [K_(2.2, 2.85, -4, "hollowShock", [("jolt", f_) for f_ in KN], [(KN[0], "scream"), (KN[0] + 9, "hollowShock"), (KN[1], "scream"), (KN[1] + 9, "hollowShock"), (KN[2], "scream")])],
  CM((1.4, 2.6, 30), (-1.0, 8.7, 0), (0.9, 2.6, 27.0), (0.3, 8.3, 0), shake=SHAKE(KN)),
  TOWN(LAMPL(-0.5, 2.6, 14, 80, 19, "#dfe6ff"), LAMPL(-13, 24, 3, 260, 34, "#7f9fff"), LAMPL(12, 22, -10, 260, 34, "#7f9fff"), LAMPL(2.8, 3.6, 7.6, 9, 6, "#ffcf98"), props(ROOFSNOW(KN)),
    KNOCK(quick=[[f_ - 4, f_ + 2] for f_ in KN] + [[58, 66]], head=[[-60, 0.0, 12.9, 7.6], [55, -0.2, 12.6, 7.8], [64, 0.8, 12.3, 8.4], [94, 2.6, 10.1, 9.4]], look=[[-60, 24, -10, -8], [56, 26, -11, -10], [64, 28, 14, 10], [94, 36, 8, 18]], mouth=[[0, 0.1], [58, 0.12], [94, 0.3]], pupil=[[0, 0.03]], gaze=[[0, -4, -4], [56, -4, -4], [60, 2, 0]], body=[[0, -0.6, 18.6, -4.2], [56, -0.6, 18.6, -4.2], [94, -0.3, 18.5, -2.6]], hip=[[0, -1.2, 9.5, -12]], hands=[hk, [[-60, 6.0, 10.3, 3.2], [94, 6.0, 10.3, 3.2]]], grip=[gk, [[0, 6, 34, -14, 0.42, 1.2, 0]]])))
CUT("And it asks"); q_ = F_("Is everybody home?"); e_ = LENTO("And you always")
SHOT("under", 0, D, [K_(0.4, 6.6, 6, "worried", [("handsOnMouth", -30)], [(q_, "scream")], y=-2.3, contactShadow=0)], CM((1.5, 3.7, 13.6), (1.0, 5.3, 0), (1.3, 3.5, 11.9), (1.0, 5.5, 0)),
  GLASSROOM(LAMPL(3.2, 4.2, 12.0, 40, 9, "#ffd8b0"), LAMPL(1.2, 2.0, 5.2, 46, 14, "#dfe6ff"), LAMPL(-2.0, 9.5, 3.4, 26, 12, "#8fb0ff"),
    KNOCK(head=[[-60, 0.2, 15.5, -1.4], [0, 0.4, 13.0, -1.4], [q_ - 14, 0.8, 7.9, -1.2], [q_, 1.4, 7.8, -0.9], [e_, 1.2, 8.7, -0.4]], look=[[-60, 20, 0, -10], [0, 18, 0, -12], [q_ - 14, 6, -14, -6], [q_ - 4, 18, 0, 12], [e_, 21, 0, 15]], mouth=[[0, 0.1], [q_ - 2, 0.12], [q_ + 5, 0.35], [q_ + 11, 0.2], [q_ + 17, 0.5], [q_ + 23, 0.3], [q_ + 30, 0.7], [q_ + 40, 0.4]], pupil=[[0, 0.05], [q_ - 4, 0.0]], gaze=[[0, 0, -20], [q_ - 18, -26, -6], [q_ - 6, 26, -6], [q_ - 2, 0, -14]], body=[[0, 0.4, 16.5, -7], [q_ - 10, 0.6, 12.8, -7]], hip=[[0, 0.6, 4.5, -12]],
      hands=[[[-60, -4.0, 8.4, 1.4]], [[-60, 6.4, 9.0, 1.2]]], grip=[[[0, 34, -10, -30, 0.55, 1.2, 0]], [[0, -34, -10, 30, 0.55, 1.2, 0]]])))
CUT("And you always"); y_ = F_("yes")
SHOT("yes", 0, DI, [WHO("mom", -5.65, 3.2, 178, "worried", [("sadStand", 0)], [(y_, "neutralTalk"), (y_ + 8, "nervous")]), K_(-2.5, 1.35, 184, "nervous", [("tremble", 0)])], CM((-3.8, 4.7, -5.4), (-3.9, 4.3, 0), (-3.8, 4.6, -5.0), (-3.9, 4.3, 0), 56), HOMEIN() + HLIGHT + [LAMPL(-3.8, 6.0, -3.6, 40, 13, "#ffd8b0")], **IN)
CUT("Even if it's")
SHOT("lie", 0, DI, [K_(0.5, -0.2, -84, "nervous", [("sadStand", 0)], look=[0.05, 0.0])], CM((-5.2, 5.0, -0.9), (4.0, 4.0, -0.7), (-4.6, 4.95, -0.9), (4.0, 4.0, -0.7), NORMAL), HOMEIN(plates=(1, 1, 1), dadfood=True) + HLIGHT + [LAMPL(-1.6, 6.0, 1.0, 26, 11, "#ffd8b0"), LAMPL(9.5, 6.5, 0.5, 20, 7, "#ffd8b0")], **IN)
CUT("Because one night"); L_ = LENTO("We could hear"); fg = F_("fog")
SHOT("fog", 0, D, [WHO("baker", 0.2, 1, 0, "worried", [("walk", 0), ("torchUp", 0)], [(fg, "scream")], path=[{"f": 0, "pos": [0.5, -3.1]}, {"f": L_, "pos": [0, 3.2]}])], CM((2.0, 3.2, 12.5), (0.2, 6.6, -4), (1.6, 3.0, 11.6), (0.2, 7.0, -4)),
  WOODS(4) + [{"type": "mover", "items": LANTERN(-1.5, 2.6, 2.0, 1.0), "keys": [[0, 0.4, 0, -4, 0, 0, 0], [L_, 0, 0, 1.6, 0, 0, 0]]}, LAMPL(-1.2, 4.0, 3.6, 60, 15, "#ffb868"), *RING((0, 14, -6), 10, 120), LAMPL(0, 11, -7, 34, 14, "#a8c0ff"), MON((1.4, 13.4, -14), (24, 0, -14), 0.12, 0.02, h2=(0.9, 12.4, -11.5), l2=(28, -2, 10), m2=0.3, T=L_)])
CUT("We could hear")
SHOT("hear", 0, DT, [K_(0.2, 10.6, 4, "worried", [("tremble", 0)], look=[-0.02, 0]), WHO("mom", -2.3, 8.2, 12, "shock", [("handsOnMouth", 0)]), WHO("wife", 2.5, 8.2, -10, "worried")], CM((0.9, 4.2, 22.4), (0.1, 5.2, 4), (0.6, 4.2, 21.0), (0.1, 5.2, 4)), TOWN(LAMPL(-3, 5, 15, 60, 14, "#ffc890"), LAMPL(4, 3, 16, 30, 12, "#a8bcff"), *RING((0, 10, 0), 12, 160)))
CUT("Then we saw"); t_ = F_("teeth"); L_ = LENTO("And the calling")
SHOT("teeth", 0, D, [HANG("baker")], CM((3.4, 2.4, 14.5), (0.2, 7.0, -4), (3.0, 2.2, 13.0), (0.3, 10.2, -4)), WOODS(9) + [LAMPL(3.5, 6, 5, 90, 18, "#ffd0a0"), LAMPL(-4, 3, 6, 40, 16, "#a8c0ff"), *RING((0, 14, -8), 10, 190), props(LANTERN(-2.8, 0.1, 2.0)), MON((0.2, 6.4, -4.5), (20, 4, -6), 0.22, 0.02, h2=(0.3, 12.0, -4.5), l2=(12, 2, 8), T=L_)])
CUT("And the calling")
SHOT("hat", 0, D, [], CM((2.6, 1.6, 8.0), (0.2, 0.9, 0), (2.2, 1.4, 6.8), (0.2, 0.9, 0)), WOODS(9) + [props(HAT(0.2, 0.5, 1.4) + LANTERN(-1.7, 0.15, 0.6) + SOFT([P("ball", [a, 0.12, -1.5 - 2.6 * k], [0.4, 0.05, 0.6], "#5a6a94", detail=3) for k in range(9) for a in (-.6 + .5 * (k % 2), .7 + .5 * (k % 2))])), LAMPL(-1.7, 1.6, 1.4, 12, 8, "#ffb060"), LAMPL(2, 5, 6, 30, 14, "#c8d4ff"), *RING((0, 12, -8), 9, 90)])
CUT("That same night"); L_ = LENTO("Is everybody home?")
SHOT("everydoor", 0, DT, [], CM((14, 5.0, 38), (-1, 8.6, 6), (22, 25, 70), (1, 14, -20), 50), TOWN(*LANEGLOW(), *CHIMNEYS(), {**props(FOREGROUND()), "still": True}, LAMPL(4, 5, 20, 150, 30, "#c8d4ff"), LAMPL(-16, 26, 6, 320, 38, "#7f9fff"), LAMPL(20, 24, -2, 260, 36, "#7f9fff"), WALKER((-5, 13), (7, 12), L_, hy=9.6, l=(-4, -64, 0), by=3.4), hole=False, lit=(1, 0)), allowTouch=[["world", "bare"]])   # the trodden lane is flat, so the check reads it as bare ground
CUT("Is everybody home?"); y_ = F_("Yes"); BREAD = SOFT([P("box", [s * 5.2, y, -3.2], [4.0, 0.2, 1.0], "#7a4c2a", tex=WDI) for s in (-1, 1) for y in (3.4, 5.6)] + [i for s in (-1, 1) for y in (3.4, 5.6) for k in range(3) for i in [P("ball", [s * 5.2 - 1.3 + 1.3 * k, y + 0.45, -3.1], [0.56, 0.36, 0.42], "#d2944c", detail=4), P("ball", [s * 5.2 - 1.3 + 1.3 * k, y + 0.76, -3.05], [0.36, 0.07, 0.1], "#fff0c8", detail=3)]])
SHOT("wife", 0, DI, [WHO("wife", 0, -2.2, 0, "scream", [("pushArms", -40), ("tremble", 0)], [(y_ - 4, "worried")])], CM((1.0, 4.9, 6.2), (0, 4.7, -3), (0.7, 4.8, 4.2), (0, 4.7, -3)), VEST("#a8604a", "#5e4a2a", BREAD, [y_ - 13, y_ - 5]) + [LAMPL(2.5, 6.5, 2.5, 46, 13, "#ffc890"), LAMPL(-5, 3, 2, 14, 10, "#ff9a50"), props([TEAR(-0.32, 4.6, -1.96, y_), TEAR(0.34, 4.55, -1.96, y_ + 8)])], **IN)
# ======== the others
CUT("Then it got the")
SHOT("mail", 0, DT, [HANG("mail")], CM((3.4, 3.4, 22), (0, 9.0, 2), (3.0, 3.2, 20.5), (0, 9.8, 2)), TOWN(LAMPL(3, 6, 12, 90, 18, "#ffd0a0"), *RING((0, 15, 4), 11, 200), props(SOFT([P("cyl", [-3.4, 1.4, 7.5], [0.16, 2.8], "#5a3a24"), P("box", [-3.4, 3.1, 7.5], [1.1, 0.9, 1.7], "#c83a2a"), P("cyl", [-3.4, 3.55, 7.5], [0.55, 1.7], "#c83a2a", rotX=90)]) + PAPERS(24, (0.4, 6.4, 7.4), 0, 3, spread=4.5, fall=6)), MON((0.2, 11.0, 5.4), (12, -4, 12), 0.22, 0.02, h2=(0.2, 12.0, 5.4), by=9.0, bz=-6.5, hip=(-0.6, 3.6, -14), hands=[[[0, -8.0, 1.7, 7.0]], [[0, 8.0, 1.7, 7.0]]]), hole=False, lit=(0, 0)))
CUT("Then it got my")
SHOT("teacher", 0, DI, [HANG("teacher")], CM((2.4, 3.6, 11.5), (0, 6.4, -4), (2.0, 3.4, 10.5), (0, 6.9, -4)), [props(SCHOOL()), props(PAPERS(20, (0, 7, 1), 0, 6, (0.7, 0.02, 0.95))), LAMPL(3, 7, 5, 70, 16, "#ffd0a0"), LAMPL(-7, 9, 2, 90, 20, "#88a8ff"), LAMPL(8, 10, -2, 90, 20, "#88a8ff"), MON((0.2, 8.4, -1.6), (12, 3, -12), 0.22, 0.02, h2=(0.2, 9.2, -1.6), bz=-3.2, by=5.5, hip=(0, 6, -6))])
CUT("We had no")
SHOT("nohomework", 0, D2, [K_(0, 3.2, 4, "laugh", [("cheerLoop", 0)], y=2.2)], CM((2.2, 4.2, 12.5), (0, 6.0, 0), (1.8, 4.0, 11.5), (0, 6.2, 0)), [props(SCHOOL(True)), props([p for p in PAPERS(60, (0, 10, 1.4), 0, 4, (0.7, 0.02, 0.95), spread=6, fall=10) if abs(p["pos"][0] + p["anim"]["to"]["pos"][0] * 0.6) > 1.9]), LAMPL(3, 8, 8, 40, 18, "#fff0d8")])
# ======== the tricks
CUT("So now everybody"); y_ = F_("keyhole")
SHOT("gran", 0, DI, [WHO("gran", -0.9, -0.95, 116, "neutralTalk", [("sadStand", 0)], [(y_ - 10, "shock")], lean=16)], CM((5.4, 4.0, 3.6), (0.4, 3.7, -3.2), (4.7, 3.8, 2.6), (0.6, 3.6, -3.2)), VEST("#9a8aba", "#5a8a5a", PICTURE(-4.6, 6, -3.7, 1.8, 2.2, ("#e8c8d8", "#a86a8a")) + PICTURE(4.4, 6.4, -3.7, 1.4, 1.4), [2, 9, 16], keyhole=True) + [LAMPL(3.6, 6, 1.4, 46, 13, "#ffc890"), LAMPL(1.3, 2.9, -3.0, 5, 4, "#ffe27a")], **IN)
CUT("The Mayor says"); k_ = F_("knocks")
SHOT("mayor", 0, DI, [WHO("mayor", 0, -1.4, 0, "scream", [("handUpQuick", 0)], [(k_, "hollowShock")])], CM((1.6, 4.0, 7.4), (0, 4.9, -2), (1.3, 3.9, 6.2), (0, 4.9, -2)), VEST("#8a2a34", "#2a2a5a", PICTURE(-4.8, 5.8, -3.7, 2.8, 3.6, ("#e8b43c", "#2c3f7a")) + PICTURE(4.8, 5.8, -3.7, 2.8, 3.6, ("#e8b43c", "#2c3f7a")) + SOFT([P("cyl", [s * 7.4, 1.6, -2], [0.6, 3.2], GILT, metal=0.9, rough=0.3) for s in (-1, 1)]), [k_]) + [LAMPL(2.5, 7, 3, 60, 14, "#ffd8a0")], **IN)
CUT("One guy taught"); s_ = F_("say")
SHOT("parrot", 0, DI, [WHO("parrotman", -1.5, -2.6, 14, "holdTight", [("headGrab", 0), ("tremble", 0)])], CM((0.6, 4.6, 8.4), (-0.1, 4.3, -2), (0.7, 4.6, 7.2), (0.1, 4.3, -2)), VEST("#5aa0a0", "#c8783a", (), [s_ - 6]) + [{"type": "mover", "items": PARROT(1.35, 3.6, -0.6, 1.05, -14), "keys": [[0, 0, 0, 0, 0, 0, 0]], "tilt": [5, 16], "bob": [0.08, 8]}, props(SOFT([P("cyl", [1.35, 1.8, -0.6], [0.09, 3.6], "#8a5c34"), P("cyl", [1.35, 3.6, -0.6], [0.09, 1.7], "#8a5c34", rotZ=90), P("cyl", [1.35, 0.15, -0.6], [0.7, 0.2], "#8a5c34")])), LAMPL(3, 6.5, 4, 60, 13, "#ffd0a0")], **IN)
CUT("But nobody ever"); L_ = LENTO("Then last winter")
SHOT("why", 0, DT, [], CM((-1.5, 3.4, 35.5), (0.3, 6.6, 9.5), (-1.0, 3.2, 31.5), (0.4, 6.4, 9.5)), TOWN(LAMPL(2, 6, 27.5, 60, 18, "#c8d4ff"), *RING((0, 12, 13.5), 14, 220), MON((0.4, 7.2, 18.5), (10, -4, 4), 0.05, 0.3, l2=(16, -4, 20), T=L_, p2=0.55, big=0.25, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -5.0, 1.5, 18.9]], [[0, 5.8, 1.5, 18.9]]]), hole=False, lit=(0, 0)))
# ======== Dad
CUT("Then last winter"); STUCK = SOFT([P("cyl", [1.6, 1.0, -1.4], [0.75, 9, 0.9], "#4a3428", rotZ=84, rotY=14, tex=WDI), LUMP(1.6, 1.75, -1.4, 3.6, 0.35, 0.8, rotY=14)])
SHOT("stuck", 0, D3, [K_(-2.3, 2.9, 36, "grittedAngry", [("yankLoop", 0)])], CM((-0.2, 3.8, 14.2), (-0.8, 3.4, 0), (-0.4, 3.6, 13.2), (-0.8, 3.4, 0)), WOODS(12, fog=False) + [props(SLED2(1.9, 0.8, -62) + SOFT([P("cyl", [2.6, 1.0, -0.6], [0.7, 9, 0.85], "#6a4a38", rotZ=84, rotY=14, tex=WDI), LUMP(2.6, 1.72, -0.6, 3.4, 0.32, 0.75, rotY=14), SPAR((-0.9, 3.0, 2.6), (0.7, 0.7, 1.4), 0.07, "#d8c8a0")])), LAMPL(-1, 6, 8, 44, 15, "#ffd0a8")])
CUT("And my dad went"); L_ = LENTO("The sled came")
SHOT("dadgoes", 0, D3, [WHO("dad", 0, 2, 0, "bigHappy", [("waveOn", 0)])], CM((1.4, 4.4, 11.0), (0.0, 4.4, 0), (1.1, 4.3, 9.8), (0.0, 4.5, 0)), WOODS(14, fog=False) + [LAMPL(-3, 6, 7, 40, 14, "#ffd0a8"), props(LANTERN(-1.5, 1.1, 2.6, 0.9)), LAMPL(-1.5, 2.2, 3.6, 10, 8, "#ffb060")])
CUT("The sled came"); h_ = F_("He didn't"); L_ = LENTO("That night")
SHOT("sledback", 0, D3, [K_(-1.7, 2.6, 10, "bigHappy", faces=[(h_ - 14, "neutralTalk"), (h_, "worried")], look=[0.04, 0.03])], CM((0.6, 3.4, 13.0), (0.3, 3.3, 0), (0.4, 3.5, 11.0), (0.0, 3.5, 0)), WOODS(16, z0=-60) + [{"type": "mover", "items": SLED2(0, 0, 0), "keys": [[-10, 2.0, 0, -26, 0, 0, 0], [h_ - 12, 1.9, 0, 3.4, 0, 14, 0]]}, LAMPL(-3, 6, 7, 40, 14, "#ffd0a8")])
CUT("That night it knocked"); kn_ = F_("knocked"); KF = [kn_ + 13, kn_ + 22, kn_ + 31]
SHOT("firstnight", 0, DI, [WHO("mom", 2.95, -3.8, 0, "shock", [("sitTable", 0)], look=[-0.04, 0]), K_(7.15, -3.8, -6, "scream", [("sitTable", 0)], look=[-0.04, 0])], CM((5.0, 5.3, 8.65), (5.1, 4.1, -3), (5.0, 5.1, 7.6), (5.1, 4.1, -3), shake=SHAKE(KF, 0.35)), HOMEIN(knock=KF, dadfood=True) + HLIGHT + [LAMPL(1, 6, 5, 26, 14, "#ffc890")], **IN)
CUT("Mom looked at his")
SHOT("chair", 0, DI, [WHO("mom", 2.95, -3.8, 0, "worried", [("sitTable", 0)], look=[0.03, 0.02])], CM((4.4, 5.4, 4.6), (8.9, 3.2, -0.4), (5.0, 5.1, 3.8), (9.4, 3.2, -0.3)), HOMEIN(cx=4.3, dadfood=True) + HLIGHT + [LAMPL(8, 7, 3.2, 60, 11, "#ffd0a0")], **IN)
CUT("And she said yes")
SHOT("momyes", 0, DI, [WHO("mom", 2.95, -3.8, 6, "worried", [("sitTable", 0)])], CM((3.9, 4.4, 1.9), (3.1, 4.0, -3), (3.8, 4.3, 0.9), (3.1, 4.0, -3), 40), HOMEIN(dadfood=True) + HLIGHT + [LAMPL(5.4, 5.6, 1.4, 22, 9, "#ffd0a0"), props([TEAR(2.83, 4.45, -3.0, 2)])], **IN)
CUT("We still put out")
SHOT("plate", 0, DI, [WHO("mom", 7.7, -3.6, 0, "worried", [("holdOut", 0)]), K_(3.3, -3.8, 8, "worried", [("sitTable", 0)], look=[0.03, 0])], CM((5.0, 6.4, 8.0), (5.5, 3.5, -1.6), (5.2, 6.1, 7.0), (5.6, 3.5, -1.6)), HOMEIN(chair2=False) + HLIGHT + [LAMPL(8, 6.5, 2.0, 30, 10, "#ffd0a0")], **IN, allowTouch=[['mom#0:arm', 'lathe@7.0,-1.4']])
CUT("And every night she")
SHOT("quieter", 0, DI, [WHO("mom", -4.0, -4.6, 0, "worried", [("sadStand", 0)])], CM((-2.9, 4.4, 3.4), (-4, 4.2, -5), (-3.1, 4.2, 1.4), (-4, 4.1, -5)), HOMEIN(knock=[6]) + [FIRE, LAMPL(-2.2, 6.0, 0.0, 26, 10, "#ffb880"), LAMPL(-7, 7, -3, 20, 12, "#6a88e0")], **IN)
# ======== last night
CUT("Until last night"); q_ = F_("Is everybody home?"); PORCH = dict(hole=False, lit=(1, 0))
SHOT("lastnight", 0, DT, [], CM((7.8, 3.8, 8.0), (-1.6, 5.4, 8.4), (7.0, 3.7, 8.0), (-1.6, 5.2, 8.4), 58), TOWN(LAMPL(5.5, 6.4, 7.5, 34, 15, "#dfe6ff"), LAMPL(-9, 12, 12, 170, 24, "#7f9fff"), LAMPL(2, 5, 6.5, 12, 7, "#ffb468"), MON((-2.2, 5.4, 9.8), (4, -28, 0), 0.08, 0.02, m2=0.4, T=30, t0=q_ - 6, yaw=180, by=5.2, bz=-6.5, hands=[[[0, 2.0, 1.6, 19.0]], [[0, -8.4, 1.6, 10.0]]], hip=(0, -3, -14)), **PORCH))
CUT("And Mom couldn't")
SHOT("momcant", 0, DI, [WHO("mom", -4.5, -0.6, 178, "shock", [("handsOnMouth", 0), ("tremble", 0)]), K_(-2.2, 1.6, 190, "worried", look=[-0.03, 0])], CM((-4.0, 5.0, -5.35), (-4.2, 4.7, 0), (-4.1, 4.9, -5.15), (-4.2, 4.7, 0), 56), HOMEIN() + HLIGHT + [LAMPL(-3.2, 5.6, -4.8, 24, 10, "#ffd0a8"), props([TEAR(-4.2, 4.85, -1.34, 6)])], **IN)
CUT("The handle turned")
SHOT("handle", 0, DI, [], CM((-1.6, 4.1, -2.0), (-2.9, 3.2, -6), (-1.8, 3.9, -2.6), (-2.9, 3.2, -6), 40), HOMEIN(handle=4, door=True) + [FIRE, LAMPL(-1.0, 5.5, -3.2, 16, 8, "#ffc890"), LAMPL(-5, 4, -4.4, 8, 7, "#88a8ff")], **IN)
CUT("So I opened"); o_ = F_("opened"); DR = [(o_, 16)]
FACEIN = dict(by=4.0, bz=-6.0, hip=(0, -2.5, -12), hands=[[[0, -9.6, 1.6, -9.4]], [[0, 1.8, 1.6, -9.4]]])
SHOT("open", 0, DI, [K_(-1.5, -3.1, 238, "nervous", [("reachForwardL", 0), ("tremble", 0)], [(o_ + 9, "scream")])], CM((-4.0, 5.0, 3.6), (-3.1, 4.2, -6), (-3.8, 4.9, 2.6), (-3.2, 4.2, -6), 56), HOMEIN(open_=(o_, 16)) + OUTSIDE(LAMPL(-2.8, 3.6, -5.6, 9, 9, "#c8d4ff"), LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [FIRE, LAMPL(-2, 6.5, 0, 40, 11, "#ffc890"), MON((-4.0, 3.9, -9.2), (6, 8, 4), 0.14, 0.02, **FACEIN)], **IN)
CUT("I could see")
SHOT("allteeth", 0, DI, [], CM((-3.6, 4.4, -1.4), (-4, 3.7, -9), (-3.8, 4.0, -3.2), (-4, 3.4, -9)), HOMEIN(open_=(-99, 1)) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [LAMPL(-2.6, 5.6, -4.6, 34, 10, "#ffd8b8"), MON((-4.0, 4.3, -9.2), (14, 0, 4), 0.25, 0.0, m2=0.6, T=34, **FACEIN)], **IN)
CUT("And my dad's scarf"); 
SHOT("scarf", 0, DI, [], CM((-3.0, 3.6, -3.9), (-3.5, 2.6, -7.4), (-3.1, 3.3, -4.5), (-3.4, 2.4, -7.4), 40), HOMEIN(open_=(-99, 1)) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [LAMPL(-2.4, 5.0, -4.6, 26, 8, "#ffe0c8"), props(SCARF(-3.2, 3.12, -5.98, 2.0, 0.44, 8)), MON((-4.0, 4.3, -9.0), (12, 0, 4), 0.3, 0.0, **FACEIN)], **IN)
CUT("Is everybody home? No I said"); n_ = F_("No I")
SHOT("no", 0, D, [K_(-4.0, -6.8, 180, "worried", [("tremble", 0)], [(n_, "neutralTalk")], y=0.28)], CM((-3.2, 5.2, -14.6), (-3.95, 4.0, -6), (-3.4, 5.1, -13.2), (-3.95, 4.0, -6)), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(60, (-12, 6, 0, 14, -15, -8))), FIRE, TLAMP, LAMPL(-4, 4.4, -11.5, 34, 12, "#dfe6ff"), LAMPL(-12, 12, -14, 200, 26, "#7f9fff"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
CUT("My dad is missing")
SHOT("missing", 0, D, [K_(-4.0, -7.3, 180, "worried", [("sadStand", 0)])], CM((-3.5, 5.0, -12.9), (-4.0, 4.1, -6.7), (-3.7, 4.9, -11.9), (-4.0, 4.1, -6.7), 40), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(50, (-9, 2, 0, 10, -11, -7)) + [TEAR(-4.32, 4.72, -8.32, 0), TEAR(-3.68, 4.68, -8.32, 7)]), FIRE, TLAMP, LAMPL(-2.6, 5.6, -10.0, 26, 9, "#e8e4ff"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
# ======== taken
CUT("Every light on"); L_ = LENTO("It bent all")
def STREETOUT(L):
    it = GOINGOUT(COTTAGE(0, 0, lit=(1, 1), seed=1), 0.62 * L)
    for k, (x, z, yaw, w) in enumerate(((-21, -5, 14, 10), (24, -7, -16, 10))): it += GOINGOUT(COTTAGE(x, z, w=w, yaw=yaw, wall=WALLS[k % 5], seed=k + 4, lit=(1, 1), door=("#2c4a5e", "#5e5a2a", "#5e2c4a", "#2a5e48")[k % 4]), (0.1, 0.4, 0.02, 0.5, 0.2, 0.3)[k] * L)
    return it + GOINGOUT(SOFT(LAMP_POST(9.6, 9.5, True) + LAMP_POST(-10.5, 9.5, True) + LAMP_POST(24, 8, True)), 0.52 * L) + DRIFTS(avoid=((-9, 9, -8, 26), (3, 17, -8, 28)))
SHOT("lightsout", 0, DT, [], CM((7, 17, 60), (1, 13.0, -10), (6, 15, 55), (0, 12.6, -10), 56), NIGHTAIR + [*LANEGLOW(on=[-50, round(0.3 * L_)]), *CHIMNEYS(), props(GOINGOUT(FOREGROUND(), 0.56 * L_)), props(STREETOUT(L_)), props(BIGTOWN(out=lambda y: L_ * (0.04 + 0.42 * (1 - min(y, 50) / 50)))), props(SNOWING())] + [LAMPL(x, 6, 9.5, 60, 18, "#ffc888", on=[-50, round(0.52 * L_)]) for x in (9.6, -10.5, 24)] + [LAMPL(-20, 5, 4, 40, 14, "#ffb050", on=[-50, round(0.1 * L_)]), LAMPL(23, 5, 2, 40, 14, "#ffb050", on=[-50, round(0.4 * L_)]), LAMPL(4.5, 5, 13, 50, 14, "#ffb050", on=[-50, round(0.62 * L_)]), LAMPL(6, 9, 18, 60, 14, "#a8c0ff"), *RING((0, 26, 8), 22, 360), MON((0.4, 7.2, 12.4), (6, -58, 6), 0.2, 0.02, yaw=95, by=3.4, bz=-6.5, hip=(0, -3.4, -13), hands=[[[0, 1.0, 1.7, 16.4]], [[0, 0.6, 1.7, 7.6]]])], allowTouch=[["world", "bare"]])   # the trodden lane is flat, so the check reads it as bare ground
CUT("It bent all"); L_ = LENTO("It opened its")
SHOT("bends", 0, D, [K_(-4.0, -7.6, 180, "scream", [("tremble", 0)], y=0.28)], CM((5.4, 3.8, -16.2), (-3.4, 7.2, -10.6), (4.6, 3.5, -15.6), (-3.4, 5.4, -10.6)), HOMEIN(open_=(-99, 1), back=True, dark=True) + NIGHTAIR + [props(SNOWING(60, (-12, 6, 0, 14, -18, -8)) + FAR(-70, -20, 4, 60) + FAR(26, 75, 14, 60, 16, 3)), LAMPL(1.0, 5, -14, 34, 14, "#c8d4ff"), LAMPL(-12, 12, -16, 220, 28, "#7f9fff"), LAMPL(2, 15, -18, 120, 24, "#7f9fff"), MON((-4.0, 13.5, -16.5), (30, 0, 0), 0.12, 0.02, h2=(-4.0, 5.4, -13.2), l2=(8, 6, 10), m2=0.3, T=L_ - 4, by=5.6)], shadow={"focus": [-4, 0, -10], "extent": 26})
CUT("It opened its"); L_ = LENTO("It ran into")
SHOT("took", 0, D, [], CM((-3.9, 4.6, -6.0), (-4, 5.0, -14), (-3.9, 4.4, -6.4), (-4, 4.2, -14), shake=[{"f0": 0, "f1": 200, "ampDeg": [0.25, 0.2], "mode": "alt", "decay": 1.0}]), HOMEIN(open_=(-99, 1), dark=True) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff"), LAMPL(2, 9, -13, 110, 22, "#7f9fff")) + [LAMPL(-3.2, 5.4, -5.2, 26, 12, "#dfe6ff"), MON((-4.0, 5.6, -13.6), (16, 0, 8), 0.25, 0.0, h2=(-3.95, 7.0, -8.2), l2=(22, 0, 0), m2=1.0, T=L_ - 6, by=4.2)], **IN)
CUT("It ran into"); L_ = LENTO("It was so dark")
SHOT("run", 0, D, [HANG("kit", yaw=-26, at=(0.4, -1.15, 3.7))], CM((-3, 3.6, 17), (-7.0, 6.6, 0), (22, 3.6, 17), (13, 6.6, 0), shake=[{"f0": 0, "f1": 200, "ampDeg": [0.35, 0.25], "mode": "alt", "decay": 1.0}]), WOODS(21, n=70, gap=9, z0=-60, z1=-20, x1=60) + [*RING((0, 14, 4), 16, 260), LAMPL(-6, 6, 9, 90, 20, "#c8d4ff"), LAMPL(10, 6, 9, 90, 20, "#c8d4ff"), WALKER((-12, -1), (20, -1), L_ + 8, hy=9.0, N=20, l=(10, -44, 0), m=0.22, p=0.0, lift=2.6, side=4.8)])
def JAWS(o=1.0):
    """from inside the mouth: his teeth above and below, black all round"""
    rr = _r.Random(4); return SOFT([P("cyl", [x, 7.0 - 0.055 * x * x * 0.5 + rr.uniform(-.2, .2), 3.4 + rr.uniform(-.3, .3)], [0.3, rr.uniform(1.4, 2.4), 0.0], "#d8ccb0", rough=0.2, rotZ=rr.uniform(-6, 6)) for x in [-3.6 + 0.62 * k for k in range(13)]] + [P("cyl", [x, 1.7 + 0.03 * x * x, 3.4 + rr.uniform(-.3, .3)], [0.0, rr.uniform(1.2, 2.1), 0.3], "#d8ccb0", rough=0.2, rotZ=rr.uniform(-6, 6)) for x in [-3.6 + 0.62 * k for k in range(13)]] + [P("box", [0, 5, -7], [40, 40, 0.5], "#050407"), P("box", [0, 0.1, 0], [40, 0.1, 40], "#050407"), P("ball", [0, -0.6, 0.5], [3.6, 1.4, 4.4], "#5a1a22", detail=5, rough=0.25)])
CUT("It was so dark"); c_ = F_("I closed my eyes"); w_ = F_("And I waited"); L_ = LENTO("And then I smelled")
SHOT("dark", 0, D, [K_(0, 0, 4, "scream", [("tremble", 0)], [(c_, "holdTight")], y=0.9, contactShadow=0)], CM((0.5, 5.0, 7.0), (0, 5.2, 0), (0.4, 5.0, 6.2), (0, 5.2, 0)), [props(JAWS()), LAMPL(2.6, 6.2, 5.2, 26, 9, "#8fa8ff"), LAMPL(-3.0, 2.8, 4.6, 6, 8, "#b0b8ff")])
CUT("And then I smelled"); c_ = F_("cookies")
SHOT("smell", 0, D, [K_(0, 0, 10, "holdTight", [("sadStand", 0)], [(c_ - 8, "oneEye"), (c_ + 4, "shock")], y=0.9, contactShadow=0)], CM((0.7, 4.7, 6.8), (0, 4.6, 0), (0.6, 4.7, 5.6), (0, 4.6, 0)), [props(JAWS()), LAMPL(3.6, 5.2, 4.8, 90, 12, "#ffa850"), LAMPL(-3.0, 4.8, 4.6, 6, 8, "#b0b8ff"), STEAM([1.9, 3.4, 2.4], 6, 0.6, "#ffe0b8", 0.3, 0.5, 2.6)])
# ======== the place under the tree
SW = [("sitTable", 0)]; DN = {"shadow": {"focus": [0, 0, 0], "extent": 34}}
def TRAY(x, y, z): return SOFT([P("cyl", [x, y, z], [1.15, 0.12], "#a86a3a", segments=30, tex=WDI)]) + [i for a, h_, b in ((-.5, 0, .2), (.45, 0, .3), (0, 0, -.45), (-.55, 0, -.5), (.6, 0, -.35), (0, .2, .05)) for i in COOKIE(x + a, y + 0.16 + h_, z + b, 0.33)]
CUT("Want one")
SHOT("wantone", 0, DI, [WHO("baker", 0, 4.6, 2, "bigHappy", [("holdOut", 0)])], CM((0.8, 4.6, 12.2), (0.1, 4.5, 0), (0.6, 4.6, 11.0), (0.1, 4.5, 0)), DEN(False) + [props(TRAY(0.1, 3.4, 6.7)), STEAM([0.1, 3.9, 6.7], 5, 0.6, "#fff0dc", 0.3, 0.6, 2.2), LAMPL(2.6, 6.2, 9.4, 34, 11, "#ffd8a8")], **DN, allowTouch=[['baker#0:arm', 'cyl@0.1,6.7']])
CUT("The mailman was"); t_ = F_("My teacher"); L_ = LENTO("Where's your homework")
FOLK = lambda **k: [WHO("mail", -6.0, -2.2, 4, k.get("mail", "bigHappy"), [("waveOn", 0)] if k.get("wave") else SW), WHO("teacher", -1.6, -2.65, 2, k.get("teacher", "smug"), k.get("tclip", SW)), WHO("baker", 2.8, -2.65, -2, "happyArcs", SW)]
SHOT("mailteach", 0, DI, FOLK(wave=True), {"fov": NORMAL, "keys": [{"f": 0, "pos": [-5.4, 4.9, 6.2], "target": [-6.0, 4.3, -1.7]}, {"f": max(4, t_ - 5), "pos": [-5.3, 4.9, 5.8], "target": [-5.9, 4.3, -1.7], "ease": "linear"}, {"f": t_, "pos": [-1.1, 4.9, 5.8], "target": [-1.6, 4.3, -1.7], "ease": "easeInOutSine"}, {"f": L_, "pos": [-1.2, 4.8, 5.4], "target": [-1.6, 4.3, -1.7], "ease": "linear"}]}, DEN() + [LAMPL(-2, 6.4, 4, 40, 12, "#ffd8a8")], **DN)
CUT("Where's your homework")
SHOT("homework", 0, DI, [WHO("teacher", -1.2, -2.3, 10, "angryTalk", [("point", 0)]), K_(2.6, 3.7, 318, "nervous", [("tremble", 0)], look=[-0.05, 0])], CM((-0.2, 5.2, 9.6), (0.5, 4.2, -1), (-0.1, 5.1, 8.8), (0.5, 4.2, -1)), DEN(bench=False) + [LAMPL(0, 6.4, 5, 50, 13, "#ffd8a8")], **DN)
CUT("And at the end"); d_ = F_("my dad")
SHOT("dadthere", 0, DI, FOLK()[1:] + [WHO("dadbare", 10.4, 0.5, -84, "happyArcs", [("holdOut", d_ - 2)])], CM((-0.4, 5.6, 6.6), (4.4, 4.2, 0), (2.6, 5.0, 6.0), (10.0, 4.3, 0.4)), DEN() + [props(CHAIR(13.0, 0.5, -90)), LAMPL(8, 6.4, 4, 50, 12, "#ffd8a8")], **DN)
CUT("It never ate"); L_ = LENTO("It finds people")
SHOT("hug", 0, DI, [WHO("dadbare", 1.3, 6.2, -6, "happyArcs"), K_(-1.5, 6.2, 90, "happyArcs", [("holdOut", 0)])], CM((0.1, 4.6, 14.4), (-0.1, 5.6, 0), (0.0, 5.0, 15.6), (-0.1, 6.6, 0)), DEN(big=1.6) + [LAMPL(2.4, 6.4, 11, 50, 13, "#ffd8a8"), LAMPL(0, 8.4, 0.5, 40, 12, "#ffc890"), MON((0.3, 9.8, -4.4), (12, 0, 10), h2=(0.3, 9.4, -3.6), l2=(14, 0, 14), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -7), hands=[[[0, -7.4, 3.4, -1.8]], [[0, 7.4, 3.4, -1.8]]], **KIND)], **DN)
CUT("It finds people"); k_ = F_("and it carries"); L_ = LENTO("Dad told it")
SHOT("carries", 0, D, [HANG("dad", "bigHappy", [("sitFloat", 0)], yaw=-20, at=(0.3, -1.15, 3.7))], CM((-0.5, 2.8, 20.0), (-3.6, 5.2, 0), (7.5, 2.8, 19.0), (5.4, 5.0, 0)), WOODS(23, n=70, gap=9, z0=-60, z1=-8, x1=56) + [*RING((0, 14, 2), 14, 230), LAMPL(-4, 6, 9, 90, 19, "#ffd0a0"), LAMPL(8, 5, 8, 60, 16, "#c8d4ff"), WALKER((-7, -1), (5, -0.6), L_, hy=8.4, N=36, l=(12, -50, 0), m=0.16, bob=0.3, side=5.3, lift=1.8, **{k: v for k, v in KIND.items() if k != "m"}), {"type": "mover", "items": CAT(0, 0, 0, 1.0, 78), "keys": [[0, -4.6, 0, 8.0, 0, 0, 0], [L_, 7.0, 0, 8.0, 0, 0, 0]], "bob": [0.07, 9], "ease": "linear"}])
CUT("Dad told it"); L_ = LENTO("But it can't")
CHALK7 = SOFT([P("box", [-2.0, 5.0, 3.4], [4.0, 3.4, 0.2], "#1f4438"), TEXT3D(-2.9, 5.0, 3.54, "7", 2.0, 2, "#ffffff", 0, 0.05, name="CHALK")] + [P("box", [-1.2, 4.5, 3.54], [1.3, 1.1, 0.05], "#f4f4ec"), P("box", [-1.2, 5.25, 3.53], [1.0, 1.0, 0.04], "#e86a5a", rotZ=45), P("box", [-1.2, 4.3, 3.58], [0.36, 0.7, 0.04], "#7a4c2a")] + [P("box", [-2.0 + s * 2.05, 5.0, 3.4], [0.2, 3.7, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [-2.0, 5.0 + s * 1.75, 3.4], [4.3, 0.2, 0.3], "#8a5a34") for s in (-1, 1)] + [P("box", [-2.0 + s * 1.5, 1.7, 3.2], [0.2, 3.4, 0.2], "#8a5a34") for s in (-1, 1)])
SHOT("seven", 0, DI, [WHO("dadbare", 1.4, 4.4, -40, "neutralTalk", [("reachForward", 2)])], CM((-0.4, 5.2, 16.0), (-0.5, 6.4, 0), (-0.4, 5.2, 15.0), (-0.5, 6.5, 0)), DEN(big=1.6) + [props(CHALK7), LAMPL(2, 6.4, 9, 50, 13, "#ffd8a8"), LAMPL(0, 8.4, 0.5, 40, 12, "#ffc890"), MON((1.0, 9.8, -4.2), (14, -10, -4), h2=(0.7, 9.5, -3.6), l2=(16, -12, -16), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -7), hands=[[[0, -7.4, 3.4, -1.8]], [[0, 7.4, 3.4, -1.8]]], **(KIND | {"g": (-16, -10)}))], **DN)
CUT("But it can't"); L_ = LENTO("So it knocked")
SHOT("count", 0, DI, [], CM((0.4, 6.4, 16.4), (0.2, 7.0, 0), (0.3, 6.5, 15.2), (0.2, 7.0, 0)), DEN(big=1.6) + [LAMPL(2, 9, 8, 60, 14, "#ffd8a8"), MON((0.2, 8.9, 0.8), (6, 0, 0), l2=(8, 6, 20), T=L_, by=2.6, bz=-4.5, hip=(0, -5, -8), hands=[[[0, -2.5, 3.5, 5.4]], [[0, 2.9, 3.5, 5.4]]], grip=[[[0, 20, -78, 0, 0.0, 1.5, 0], [L_, 30, -78, 0, 0.35, 1.2, 0]], [[0, -20, -78, 0, 0.0, 1.5, 0]]], **(KIND | {"g": (0, 12)}))], **DN)
CUT("So it knocked"); L_ = LENTO("And every door"); hk = [[-60, 0.9, 6.0, 9.8]]
for f_ in (10, 26, 42): hk += [[f_ - 6, 0.9, 6.0, 9.8], [f_ - 1, 0.1, 4.6, 7.6], [f_ + 2, 0.1, 4.6, 7.6]]
SHOT("askswho", 0, DT, [], CM((8.4, 4.0, 29.5), (-0.8, 6.2, 15.5), (7.6, 3.8, 28.1), (-0.8, 6.2, 15.5)), TOWN(LAMPL(3.5, 6, 23, 100, 18, "#ffdcc0"), LAMPL(-8, 12, 12, 170, 24, "#7f9fff"), *RING((0, 16, 11.5), 14, 160), MON((-1.4, 8.0, 19.1), (16, 66, 0), l2=(20, 60, 12), T=L_, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -6.4, 1.6, 18.5]], [[k[0], k[1], k[2], k[3] + 9.5] for k in hk]], grip=[[[0, 130, 24, 0, 0.3, 1.2, 0]], [[0, 205, 10, 0, 0.95, 0.15, 1]]], **KIND), hole=False, lit=(1, 0)))
CUT("And every door"); L_ = LENTO("In the morning")
SHOT("sad", 0, D, [], CM((1.6, 4.0, 30.5), (0.3, 5.8, 17.5), (1.2, 3.9, 28.1), (0.3, 5.6, 17.5)), TOWN(LAMPL(3, 6, 25.5, 60, 15, "#d8dcff"), *RING((0, 12, 15.5), 13, 200), MON((0.4, 6.8, 18.5), (10, -8, 0), h2=(0.4, 5.6, 18.9), l2=(22, -2, 8), T=L_, by=4.3, bz=-6.5, hip=(0, -3.0, -9), hands=[[[0, -5.0, 1.5, 19.9]], [[0, 5.8, 1.5, 19.9]]], **(KIND | {"lid": [[0, 0.25], [L_, 0.5]]})), hole=False, lit=(0, 0)))
# ======== everybody home
DAYTOWN = lambda *e, **k: [x for x in TOWN(*e, night=False, **k)[1:] if x["type"] != "lamp" or x.get("keep")]
CUT("In the morning"); L_ = LENTO("The baker's wife")
SHOT("morning", 0, D2, [RIDE("baker", -5.0, 0.4, y=3.2), RIDE("kit", 0.0, 1.6, "laugh", y=3.6), RIDE("teacher", 5.0, 0.4, "bigHappy", y=3.2), RIDE("mail", -2.6, -3.0, "bigHappy", [("waveOn", 0)], y=6.0), RIDE("dadbare", 2.6, -3.0, "happyArcs", [("waveOn", 0)], y=6.0)], CM((5.0, 4.6, 51), (-1.4, 8.4, 15), (3.6, 4.4, 49), (-0.8, 8.2, 17)), DAYTOWN(WALKER((-1.5, 21), (0, 25.5), L_, hz=-10, hy=6.4, N=36, by=2.6, l=(10, 6, 0), bob=0.25, **KIND), hole=False, lit=(0, 0)), allowTouch=[["monster", "baker"], ["monster", "teacher"]], crowds=[crowd([-15, 14, -9, 27], 4, "winter", 70, 3, mood="happy", cheer=0.7), crowd([9, 14, 15, 25], 4, "winter", -60, 5, mood="happy", cheer=0.7)])
CUT("The baker's wife")
SHOT("bakerhome", 0, D2, [WHO("baker", 1.2, 9.1, -6, "happyArcs"), WHO("wife", -1.45, 9.1, 90, "happyArcs", [("holdOut", 0)])], CM((0.4, 4.3, 17.8), (-0.4, 4.6, 6), (0.2, 4.3, 16.6), (-0.4, 4.6, 6)), DAYTOWN(hole=False, lit=(0, 0)))
CUT("We got all"); m_ = F_("mail"); rr_ = _r.Random(5)
HEAP = SOFT([P("box", [0.2 + rr_.gauss(0, 1.5), 0.2 + rr_.uniform(0, 2.4) * max(0.1, 1 - k / 200), 9.6 + rr_.gauss(0, 0.9)], [0.95, 0.06, 0.62], rr_.choice(("#f6f0e0", "#ffffff", "#f0d8c0", "#d8e4f4")), rotY=rr_.uniform(0, 180), rotX=rr_.uniform(-30, 30), rotZ=rr_.uniform(-25, 25)) for k in range(190)])
SHOT("allmail", 0, D2, [K_(0.2, 9, 4, "shock", [("armsUp", 0)], y=-1.0, contactShadow=0), WHO("mail", 3.0, 7.6, -24, "laugh", [("pourOver", 0)])], CM((1.8, 3.8, 18.4), (1.0, 3.9, 6), (1.6, 3.7, 17.2), (1.0, 3.9, 6)), DAYTOWN(props(HEAP + PAPERS(14, (2.3, 8.4, 8.6), 0, 8, spread=0.9)), hole=False, lit=(0, 0)))
CUT("And Mom dropped"); p_ = F_("plate"); L_ = LENTO("That night it knocked")
SHERDS = [P("box", [-0.4, 0.75, 12.0], [0.42, 0.08, 0.34], "#f2efe8", rotY=40 * k, rough=0.25, noCollide=True, show=[p_ + 6, 9999], anim={"f0": p_ + 6, "f1": p_ + 18, "from": {"pos": [0, 0, 0]}, "to": {"pos": [1.5 * math.cos(k * 0.8), 0.0, 1.0 * math.sin(k * 0.8)]}}) for k in range(8)]
FALLP = [dict(i, show=[-50, p_ + 6], anim={"f0": p_ - 3, "f1": p_ + 6, "ease": "in", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0, -2.4, 0]}}) for i in PLATE(-0.4, 3.2, 12.0, False, 1.2)]
SHOT("momplate", 0, D2, [WHO("mom", -0.6, 10.4, 6, "shock", [("holdOut", -20), ("standStill", p_ + 9)], [(p_ + 8, "bigHappy"), (p_ + 26, "happyArcs")]), WHO("dadbare", 7, 11.4, None, "happyArcs", [("walk", 0), ("holdOut", p_ + 14), ("standStill", p_ + 27), ("holdOut", p_ + 27)], path=[{"f": 0, "pos": [round(7 + 0.1 * (p_ + 6), 2), 11.9]}, {"f": p_ + 6, "pos": [6.2, 10.4]}, {"f": p_ + 26, "pos": [2.25, 10.4]}]), K_(-6, 11.0, None, "laugh", [("walk", 0), ("holdOut", p_ + 16), ("standStill", p_ + 31), ("holdOut", p_ + 31)], path=[{"f": 0, "pos": [round(-7.3 - 0.1 * (p_ + 10), 2), 10.4]}, {"f": p_ + 10, "pos": [-7.3, 10.4]}, {"f": p_ + 30, "pos": [-3.65, 10.4]}])], CM((0.2, 4.2, 21.0), (-0.6, 3.9, 10), (0.0, 4.2, 23.4), (-0.7, 4.1, 10)), DAYTOWN(props(SHERDS + FALLP + [TEAR(-0.86, 4.75, 11.06, p_ + 8)]), hole=False, lit=(1, 0)), allowTouch=[['mom#0:arm', 'lathe']])
CUT("That night it knocked"); kn_ = F_("knocked"); KF = [kn_ + 13, kn_ + 22, kn_ + 31]
SHOT("allhome", 0, DI, [WHO("mom", 2.95, -3.8, 0, "happyArcs", SW), K_(7.15, -3.8, -4, "laugh", SW), WHO("dadbare", 10.3, 0.7, -80, "bigHappy", SW)], CM((4.6, 5.6, 8.3), (7.1, 3.6, -2), (4.7, 5.4, 7.9), (7.1, 3.6, -2), 64, shake=SHAKE(KF, 0.25)), HOMEIN(knock=KF, dadfood=True) + HLIGHT + [LAMPL(4, 6, 5, 40, 14, "#ffc890")], **IN)
CUT("Mom looked at me"); d_ = F_("She looked at"); y_ = F_("Yes")
SHOT("momyes2", 0, DI, [WHO("mom", 2.95, -3.8, 5, "happyArcs", SW, [(y_, "bigHappy")], look=[0.03, 0]), K_(7.15, -3.8, -5, "dotSmile", SW, look=[-0.03, 0]), WHO("dadbare", 10.3, 0.7, -80, "dotSmile", SW)], CM((3.7, 5.0, 3.6), (4.6, 3.7, -3), (4.6, 5.3, 7.4), (7.1, 3.6, -2), 62), HOMEIN(dadfood=True) + HLIGHT + [LAMPL(6, 6, 2.5, 40, 13, "#ffd0a0")], **IN)
CUT("And it turned"); L_ = LENTO("Wait I said")
SHOT("alone", 0, DT, [WHO("mom", -9.6, 9.4, 24, "worried"), K_(-6.4, 11.0, 24, "worried")], CM((2.6, 3.8, 45), (-1.8, 6.0, 9), (2.2, 3.6, 51), (-1.6, 5.8, 9)), TOWN(LAMPL(5, 6, 38, 60, 17, "#c8d0ff"), LAMPL(-6, 5, 14.5, 46, 11, "#ffb468"), *RING((0, 14, 22), 14, 230), WALKER((4.0, 18.5), (4.6, 28.0), L_, hz=-9.5, hy=7.6, N=44, l=(24, 0, 6), by=2.8, bob=0.25, **(KIND | {"lid": [[0, 0.45]]})), hole=False, lit=(1, 0)))
CUT("Wait I said"); n_ = F_("No You're")
SHOT("wait", 0, D, [K_(-4.0, -7.0, 180, "scream", [("waveOn", 0)], [(n_, "bigHappy")])], CM((-2.6, 4.8, -13.6), (-4.0, 4.7, -6), (-3.0, 4.8, -12.2), (-4.0, 4.7, -6)), HOMEIN(open_=(-99, 1), back=True) + NIGHTAIR + [props(SNOWING(50, (-9, 2, 0, 10, -11, -7))), FIRE, TLAMP, LAMPL(-2.4, 6, -11, 40, 11, "#ffe0c0"), LAMPL(-4, 6.5, -3.5, 50, 12, "#ffb060")], shadow={"focus": [-4, 0, -8], "extent": 26})
CUT("It doesn't fit"); o_ = F_("So now")
SHOT("fit", 0, DI, [WHO("mom", -9.2, -2.4, 160, "laugh", [("laughLoop", 0)]), WHO("dadbare", 0.2, -2.4, 205, "laugh", [("laughLoop", 0)])], CM((-3.2, 5.0, 5.4), (-4.0, 4.2, -6), (-3.4, 4.9, 4.6), (-4.0, 4.1, -6)), HOMEIN(open_=(-99, 1), table=False) + OUTSIDE(LAMPL(-9, 10, -12, 150, 24, "#7f9fff")) + [FIRE, LAMPL(-3, 6.6, -1, 60, 13, "#ffd0a0"), MON((-4.0, 3.7, -7.6), (2, 0, 6), h2=(-4.0, 3.7, -7.2), l2=(2, 0, -8), T=24, hands=[[[0, -9.6, 1.6, -9.4]], [[0, 1.8, 1.6, -9.4]]], **KIND)], **IN)
CUT("So now we"); L_ = FRW(len(W)) - FRW(SHOTLIST[-1][1])
OUTTABLE = LOWER(SOFT([P("box", [0, 2.62, 23.9], [10.0, 0.26, 3.0], "#b07a48", tex=WDI), P("box", [0, 2.77, 23.9], [10.2, 0.05, 1.2], "#b8342c", tex={"kind": "fabric", "tile": 0.6})] + [P("box", [a, 1.25, 23.9 + b], [0.36, 2.5, 0.36], "#8e5c34", tex=WDI) for a, b in ((-2.1, -1), (2.1, -1), (-4.3, 1), (4.3, 1))]) + [i for x in (-3.9, 0, 3.9) for i in PLATE(x, 2.8, 23.3)] + [i for x in (-3.7, 3.7) for i in PLATE(x, 2.8, 24.5)] + [i for x in (-2, 2) for i in LANTERN(x, 2.8, 23.7, 0.8)])
SHOT("outside", 0, DT, [WHO("mom", -4.2, 20.9, 4, "happyArcs", SW), K_(0, 20.9, 0, "laugh", SW), WHO("dad", 4.2, 20.9, -4, "happyArcs", SW), WHO("baker", -7.4, 25.3, 62, "laugh", SW), WHO("teacher", 7.4, 25.3, -62, "bigHappy", SW)], CM((0.9, 5.4, 48.5), (0.0, 6.6, 20.5), (0.8, 5.8, 51.5), (0.0, 7.2, 20.5)),
  TOWN(LAMPL(-4, 5.0, 28.1, 70, 14, "#ffc080"), LAMPL(4, 5.0, 28.1, 70, 14, "#ffc080"), LAMPL(1.5, 9, 27.5, 70, 15, "#ffd8b0"), *RING((0, 18, 14.5), 15, 200), props(OUTTABLE), MON((0.2, 10.4, 18.5), (12, 2, 8), l2=(16, 0, 14), T=L_, by=1.4, bz=-5.4, hip=(0, -5, -7), hands=[[[0, -8.2, 3.4, 20.1]], [[0, 8.2, 3.4, 20.1]]], grip=[[[0, 30, 40, 0, 0.3, 0.9, 0]], [[0, -30, 40, 0, 0.3, 0.9, 0]]], **KIND), hole=False, lit=(1, 1)))
# ---- sounds: one per action, on its frame. AIR = the wind outside, HEARTH = the fire inside, PURR = him, once we know him
AIR = lambda g=0: {"type": "hx_wind", "at": 0, "dur": "shot", "gain": g}
HEARTH = lambda g=-3: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
PURR = lambda g=0: {"type": "hx_purr", "at": 0, "dur": "shot", "gain": g}


ST = {s_["id"].split("_", 1)[1]: i_ for s_, (_p, i_) in zip(shots, SHOTLIST)}
def L(id, word, k=0, end=False):
    """local frame of the k-th `word` from the start of a shot (end: when it has been said)"""
    i = [j for j in range(ST[id], len(W)) if _WS[j] == word][k]; return round((W[i]["end"] if end else W[i]["t"]) * 30) - fr(ST[id]) if end else fr(i) - fr(ST[id])
KNK = lambda fs, g=7: [snd("hx_knock", at=f, gain=g + 1.5 * k) for k, f in enumerate(fs)]
STEPS = lambda n, g=3, k0=0, m=8: [snd("hx_step", at=round(k0 + n * k), gain=g) for k in range(m)]
kn1 = L("firstnight", "knocked"); kn2 = L("allhome", "knocked"); wy = L("wife", "yes")
SFX = {
  "b": [AIR(-2), *KNK((1, 13, 24), 6)], "a": [AIR(0), *KNK((14, 32, 50), 6)], "under": [AIR(-3), snd("m_breath", at=26, gain=0)],
  "yes": [HEARTH()], "lie": [HEARTH()],
  "fog": [AIR(3), snd("m_breath", at=L("fog", "lost"), gain=1)], "hear": [AIR(2), snd("hx_hello", at=3, gain=2)],
  "teeth": [AIR(1), snd("whoosh_air", at=0, gain=2), snd("teeth", at=L("teeth", "teeth") - 5, gain=2)], "hat": [AIR(-5)],
  "everydoor": [AIR(0), *STEPS(15, 5, 6, 5)], "wife": [HEARTH(-5), *KNK((wy - 13, wy - 5), 7)],
  "mail": [AIR(0), snd("hx_paper", at=0, gain=3)], "teacher": [snd("whoosh_air", at=0, gain=0), snd("hx_paper", at=4, gain=2)], "nohomework": [snd("hx_paper", at=0, gain=-1)],
  "gran": [HEARTH(), snd("m_breath", at=L("gran", "keyhole") - 10, gain=0)], "mayor": [HEARTH(), snd("hx_knock", at=L("mayor", "knocks"), gain=8)],
  "parrot": [HEARTH(-5), snd("hx_parrot", at=L("parrot", "say"), gain=6)], "why": [AIR(2), snd("m_neck", at=10, gain=5)],
  "stuck": [AIR(-3), snd("rope_creak", at=0, gain=1), snd("rope_creak", at=42, gain=1)], "dadgoes": [AIR(-9)],
  "sledback": [AIR(-2), snd("hx_sled", at=max(0, L("sledback", "he") - 12 - 76), gain=-1)],
  "firstnight": [HEARTH(), *KNK((kn1 + 13, kn1 + 22, kn1 + 31), 7)], "chair": [HEARTH(-2)], "momyes": [HEARTH(-4)], "plate": [HEARTH(-3), snd("click", at=2, gain=-2)],
  "quieter": [HEARTH(-5), snd("hx_knock", at=6, gain=5)], "lastnight": [AIR(3), snd("m_step", at=2, gain=4), snd("m_jaw", at=L("lastnight", "is") - 10, gain=2)],
  "momcant": [HEARTH(-6)], "handle": [HEARTH(-8), snd("hx_handle", at=4, gain=8)], "open": [AIR(-1), snd("hx_door", at=L("open", "opened"), gain=6)],
  "allteeth": [AIR(-5), snd("m_breath", at=10, gain=2)], "scarf": [AIR(-3), snd("drip", at=L("scarf", "stuck"), gain=2)],
  "no": [AIR(-3)], "missing": [AIR(-6)], "lightsout": [AIR(0), snd("hx_lights", at=2, gain=8), snd("thud", at=40, gain=4)],
  "bends": [AIR(1), snd("m_neck", at=0, gain=9)], "took": [AIR(-2), snd("m_jaw", at=4, gain=6), snd("w_yell", at=L("took", "me", end=True) + 2, gain=10)],
  "run": [AIR(5), *STEPS(10, 7, 4, 5)], "dark": [snd("m_breath", at=0, gain=4), snd("drip", at=L("dark", "teeth", end=True) + 8, gain=2)],
  "smell": [snd("sniff", at=L("smell", "cookies") - 30, gain=6)],
  "wantone": [HEARTH(1), snd("pop_soft", at=1, gain=2)], "mailteach": [HEARTH(1)], "homework": [HEARTH(0), snd("whoosh_quick", at=0, gain=-3)],
  "dadthere": [HEARTH(0)], "hug": [HEARTH(0), PURR(2), snd("pillow", at=2, gain=5)], "carries": [AIR(-4), PURR(2), *STEPS(18, -2, 5, 7)],
  "seven": [HEARTH(0), PURR(-1)], "count": [HEARTH(0), PURR(1)], "askswho": [AIR(-2), snd("hx_knock", at=L("askswho", "knocked"), gain=5)], "sad": [AIR(-1), snd("breath_out", at=10, gain=5)],
  "morning": [AIR(-6), PURR(0), snd("w_bell", at=0, gain=2), snd("crowd_cheer", at=24, gain=2)], "bakerhome": [AIR(-8), snd("pillow", at=0, gain=2)],
  "allmail": [AIR(-8), snd("hx_paper", at=L("allmail", "mail") - 4, gain=4)], "momplate": [AIR(-8), snd("hx_plate", at=L("momplate", "plate") + 6, gain=8), snd("pillow", at=L("momplate", "plate") + 28, gain=5)],
  "allhome": [HEARTH(), *KNK((kn2 + 13, kn2 + 22, kn2 + 31), 5)], "momyes2": [HEARTH(-2)], "alone": [AIR(2), *STEPS(22, 1, 8, 5)], "wait": [AIR(-3)],
  "fit": [HEARTH(-2), snd("creak", at=0, gain=6)], "outside": [AIR(-7), PURR(4), snd("hx_laugh", at=0, gain=4)]}
for s_ in shots: s_["sfx"] = SFX.pop(s_["id"].split("_", 1)[1])
assert not SFX, SFX
story = {"audio": "audio/home.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 33, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
