"""Shared story helpers (looks, scenes, props, cameras, S()). new_episode.sh copies this to projects/snowflake/_head.py;
make_story.py = _head.py + _shots.py. usage: .venv/bin/python projects/snowflake/make_story.py"""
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


# ================================================================ SNOWFLAKE: extra scenes and assets
SNOW_G = {"ground": {"dark": "#b8c6da", "light": "#eef3fa", "straw": "#ffffff", "strawCount": 250, "repeat": 40}, "houses": {"lit": 0.8, "z": -90, "wall": "#8a7a6a", "roof": "#e8eef6"}}
NIGHT_SKY = {"top": "#081230", "horizon": "#2c3e70", "gradientHeight": 0.55, "haze": "#3a4c7a", "hazeHeight": 0.05, "cloudLight": "#4a5a88", "cloudDark": "#141c38", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 3}
SNOW_N = {"sky": NIGHT_SKY, "fog": {"color": "#2a3a62", "density": 0.006}, "post": NIGHT_POST,
          "lights": {"hemi": {"sky": "#8aa0d8", "ground": "#3a4660", "intensity": 1.5}, "key": {"color": "#cfe0ff", "intensity": 2.2, "from": [0.4, 0.8, 0.7], "shadow": True}}}
COLD_SKY = {"top": "#3a4a6a", "horizon": "#8a9ab8", "gradientHeight": 0.5, "haze": "#9aa8c4", "hazeHeight": 0.06, "cloudLight": "#c8d2e4", "cloudDark": "#5a6888", "cloudCover": 0.7, "cloudScale": 1.1, "cloudSeed": 9}
COLD = {"sky": COLD_SKY, "fog": {"color": "#6a7a9a", "density": 0.004}, "post": NIGHT_POST,
        "lights": {"hemi": {"sky": "#b0c0e0", "ground": "#4a5468", "intensity": 1.6}, "key": {"color": "#e6eeff", "intensity": 2.4, "from": [0.4, 0.8, 0.7], "shadow": True}}}
SCENES.update({
    "snow":  dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=SNOW_N, shadow={"focus": [0, 0, -4], "extent": 40}),
    "sky":   dict(set="nightField", setParams=SNOW_G, look="NIGHT_EMBER", lookOverrides=COLD, shadow={"focus": [0, 0, -4], "extent": 40}),
})
ICE = "#e8f6ff"

def FLAKE(cx, cy, z, R=2.0, style="star", pop=None, grow=None, branch=None, anim=None, glow=0.55, speck=True):
    """six-armed flake in the XY plane facing the camera. grow=(f0,f1) arms grow out; branch=f side branches pop; anim = shared pos anim"""
    it = []
    def add(p):
        if anim: p["anim"] = dict(anim)
        it.append(p)
    add(P("cyl", [cx, cy, z], [0.26 * R, 0.08 * R], ICE, rotX=90, segments=6, flat=True, glow=glow, opacity=0.95, noShadow=True))
    if speck: add(P("box", [cx, cy, z + 0.06 * R], [0.09 * R, 0.09 * R, 0.09 * R], "#7a5a3a", glow=0.3, rotZ=20, noShadow=True))
    arm_w = {"star": 0.13, "plate": 0.3, "fern": 0.1, "needle": 0.16}[style]
    for k in range(6):
        a = k * 60 + 90; ra = math.radians(a)
        arm = P("box", [cx, cy, z], [arm_w * R, R * (0.55 if style == "plate" else 1.0), 0.06 * R], ICE, rotZ=a - 90, anchor="bottom", glow=glow, opacity=0.95, noShadow=True)
        if grow: arm["anim"] = {"f0": grow[0] + k * 2, "f1": grow[1] + k * 2, "from": {"scale": [1, 0.02, 1]}, "to": {"scale": [1, 1, 1]}, "ease": "out"}
        elif anim: arm["anim"] = dict(anim)
        if pop is not None: arm["pop"] = pop
        it.append(arm)
        if style in ("star", "fern"):
            for d, L in ((0.5, 0.32), (0.75, 0.22)) if style == "star" else ((0.3, 0.3), (0.5, 0.36), (0.7, 0.28), (0.88, 0.16)):
                bx, by = cx + math.cos(ra) * R * d, cy + math.sin(ra) * R * d
                for s in (-1, 1):
                    b = P("box", [bx, by, z], [0.08 * R, L * R, 0.05 * R], ICE, rotZ=a - 90 + s * 60, anchor="bottom", glow=glow, opacity=0.95, noShadow=True)
                    if anim: b["anim"] = dict(anim)
                    if branch is not None: b["pop"] = branch
                    elif pop is not None: b["pop"] = pop
                    it.append(b)
        if style == "plate":
            add(P("cyl", [cx + math.cos(ra) * R * 0.55, cy + math.sin(ra) * R * 0.55, z], [0.16 * R, 0.07 * R], ICE, rotX=90, segments=6, flat=True, glow=glow, opacity=0.95, noShadow=True))
    if pop is not None: it = [dict(i, pop=i.get("pop", pop)) for i in it]
    return it
def SNOWFALL(cx, cz, n=70, box=(24, 16, 10), f1=60, seed=1, size=0.14, y0=8):
    it = []
    for k in range(n):
        x = cx + ((k * 7.31 + seed) % box[0]) - box[0] / 2; y = y0 + ((k * 3.71 + seed * 2) % box[1]) - box[1] / 2; z = cz + ((k * 5.13 + seed) % box[2]) - box[2] / 2
        it.append(P("box", [x, y, z], [size, size, size], "#ffffff", glow=0.6, rotZ=k * 37, rotX=k * 21, noShadow=True,
                    anim={"f0": 0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [((k % 5) - 2) * 0.3, -4 - (k % 4) * 0.8, 0]}, "ease": "linear"}))
    return it
def DROP(x, y, z, s=0.35, **kw): return P("box", [x, y, z], [s, s * 1.1, s], "#5ab4ff", glow=0.6, opacity=0.85, rough=0.1, rotZ=45, rotX=20, noShadow=True, **kw)
def DUST(x, y, z, s=0.5, **kw): return P("box", [x, y, z], [s, s * 0.8, s * 0.9], "#8a6440", rotZ=25, rotX=15, rough=1, noShadow=True, **kw)
def POLLEN(x, y, z, s=0.5, pop=None):
    it = [P("cyl", [x, y, z], [s * 0.6, s * 1.1, s * 0.6], "#f0c030", segments=8, flat=True, glow=0.3, noShadow=True)]
    it += [P("box", [x + math.cos(k * 1.05) * s * 0.65, y + math.sin(k * 1.05) * s * 0.65, z + 0.1], [s * 0.22, s * 0.22, s * 0.22], "#e8a020", rotZ=k * 30, noShadow=True) for k in range(6)]
    return popped(it, pop)
def BACT(x, y, z, s=0.5, pop=None):
    return popped([P("cyl", [x, y, z], [s * 0.35, s * 1.4], "#6ac86a", rotZ=70, segments=12, glow=0.3, noShadow=True),
                   P("box", [x + s * 0.8, y + s * 0.3, z], [s * 0.6, 0.05, 0.05], "#4a9a4a", rotZ=20, noShadow=True)], pop)
def HEX(x, y, z, r=0.6, pop=None, c=ICE, glow=0.6, op=0.9):
    return popped([P("cyl", [x, y, z], [r, 0.12], c, rotX=90, segments=6, flat=True, glow=glow, opacity=op, noShadow=True)], pop)
def SPARKS(x, y, z, f, r=1.2, n=6):
    return [P("box", [x + math.cos(k * 6.28 / n) * r, y + math.sin(k * 6.28 / n) * r, z + 0.2], [0.14, 0.14, 0.14], "#ffffff", glow=1.4, pop=f, show=[f, f + 10], noShadow=True) for k in range(n)]
def COLDTHERMO(*a, **k): return [dict(i, color="#3a8ae8") if i["color"] == "#e02a2a" else i for i in THERMO(*a, **k)]
def PEDS3(items): return PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + items
FALLING = lambda f0, f1, dy=-1.2, dx=0: {"f0": f0, "f1": f1, "from": {"pos": [0, 0, 0]}, "to": {"pos": [dx, dy, 0]}, "ease": "linear"}
MACRO = lambda x=0, y=12, z=-6, d=7: cam([x, y, z], [x, y - 1.2, z + d], push=0.1, fov=45)   # looks slightly up into the night sky

# ================================================================ HOOK (0-7)
S("hook", at(0), "snow", [KIT(-1.6, 1.0, 20, "hollowShock", [(5, "neutralTalk")], look=[0.0, 0.12])],
  cam([0, 4.8, -1], [0.8, 3.4, 9.5], push=0.15),
  vfx=[props(FLAKE(1.7, 7.4, -1.6, 1.3, "star", anim=FALLING(0, lf(4) + 4, -0.8)), SNOWFALL(0, -6, 90, f1=60))], sfx=[snd("whoosh_air", at=0), snd("bell_pop", 1, gain=-4)])
S("speck", at(4), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 2.4, "star", speck=False), [DUST(0, 12, -5.75, 0.32, pop=lf(5), glow=0.5)], SPARKS(0, 12, -5.8, lf(7), 0.6))],
  sfx=[snd("pop_c", 5)])
# ================================================================ 3 THINGS (8-11)
S("three", at(8), "plaza", [KIT(-3.0, 0.8, 25, "neutralTalk", [(10, "bigHappy")], [("handUpQuick", 10)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS3([]))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 10)])
# ================================================================ THING 1: COLD CLOUD (12-27)
S("thing1", at(12), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(15, "bigHappy")], [("handUpQuick", 14)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2),
  vfx=[props(PEDS3([])), {"type": "cloud", "pos": [-3.2, 4.6, -4], "size": 1.4, "dark": 0.3, "rain": 0.0, "appear": lf(14)}], sfx=[snd("transition", at=0), snd("pop_b", 14)])
S("cold_cloud", at(15), "sky", [], cam([2, 24, -20], [4, 20, 4], push=0.12, fov=52),
  vfx=[CLOUD([-6, 28, -34], 26, 0.4, 0.0), props([DROP(-2 + k * 1.6, 23 + (k % 2) * 1.2, -12, 0.45, flicker=0.4) for k in range(5)], [i for k in range(3) for i in SNOWFALL(-6, -28, 20, (20, 8, 6), 60, k + 2, 0.2, 22)])],
  sfx=[snd("whoosh_air", at=0), snd("pop_soft", 18)])
S("liquid", at(20), "sky", [], cam([0, 24, -14], [1.5, 23, -5], push=0.12, fov=50),
  vfx=[CLOUD([0, 30, -40], 30, 0.4, 0.0),
       props([DROP(-3 + (k % 5) * 1.5 + (k // 5) * 0.5, 22.4 + (k // 5) * 1.4, -14 - (k % 3) * 0.8, 0.4,
                   anim={"f0": 0, "f1": 60, "from": {"pos": [0, 0, 0]}, "to": {"pos": [0.3 * ((k % 3) - 1), 0.5 * ((k % 2) * 2 - 1), 0]}}, flicker=0.4) for k in range(15)])],
  sfx=[snd("drip", 24)])
S("below_zero", at(25), "sky", [], cam([4.4, 5.2, -12], [5.6, 5.0, 4.0], push=0.08, fov=45),
  vfx=[props(COLDTHERMO(5, -12, 0.12, 1.1), [DROP(2.6, 5.0 + k * 1.3, -11.5, 0.45, flicker=0.4) for k in range(3)])], sfx=[snd("drip", 27, gain=-4)])
# ================================================================ THING 2: THE SPECK (28-44)
S("thing2", at(28), "plaza", [], obj(0, 3.2, -5, dist=6, side=-1.2, h=3.6, whip=6, push=0.2),
  vfx=[props(PEDS3([DUST(0, 2.75, -5, 0.6, pop=lf(31))]))], sfx=[snd("whoosh_short", at=0), snd("bell_pop", 31)])
S("dust_pollen", at(32), "snow", [], MACRO(0, 12, -6, 7),
  vfx=[props([DUST(-2.2, 12.2, -6, 0.7, pop=lf(32))], POLLEN(0, 12.4, -6, 0.8, pop=lf(33)), BACT(2.2, 12.1, -6, 0.8, pop=lf(35)), SNOWFALL(0, -10, 40, f1=50, y0=12))],
  sfx=[snd("pop_c", 32), snd("pop_b", 33), snd("pop_soft", 35)])
S("hit", at(36), "snow", [], MACRO(0, 12, -6, 6),
  vfx=[props([DUST(0, 12, -6, 0.6)], [DROP(-2.6, 13.4, -6, 0.55, show=[0, lf(41)], anim={"f0": 0, "f1": lf(41), "from": {"pos": [0, 0, 0]}, "to": {"pos": [2.3, -1.25, 0]}, "ease": "in"})],
             HEX(0, 12, -5.9, 0.75, pop=lf(41)), SPARKS(0, 12, -5.8, lf(41), 1.1))],
  sfx=[snd("whoosh_short", 2), snd("hiss", 41, gain=-6), snd("pop_c", 41)])
S("ice_born", at(42), "snow", [KIT(0, 0, 5, "bigHappy", [(44, "laugh")], [("handUpQuick", 43)])], close(0, 0, side=1.4),
  vfx=[props(HEX(1.6, 6.6, 0.6, 0.45, pop=lf(42)), SPARKS(1.6, 6.6, 0.7, lf(44), 0.7), SNOWFALL(0, -3, 50, f1=50))], sfx=[snd("bell_pop", 44)])
# ================================================================ THING 3: VAPOR (45-62)
S("thing3", at(45), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(47, "bigHappy")], [("handUpQuick", 47)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2),
  vfx=[props(PEDS3([])), STEAM([3.2, 2.4, -4], 8, 0.8, "#e8f2ff", 0.5, 0.5, 3)], sfx=[snd("transition", at=0), snd("hiss", 47, gain=-8)])
S("vapor", at(48), "snow", [], MACRO(0, 12, -6, 6),
  vfx=[props(HEX(0, 12, -6, 0.9),
             [P("box", [math.cos(k * 0.9) * 3.2, 12 + math.sin(k * 0.9) * 3.2, -6], [0.22, 0.22, 0.22], "#8ad0ff", glow=1.0, noShadow=True,
                anim={"f0": k * 3, "f1": k * 3 + 12, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-math.cos(k * 0.9) * (3.2 - 0.95), -math.sin(k * 0.9) * (3.2 - 0.95), 0]}, "ease": "out"}) for k in range(14)]),
       STEAM([0, 10.5, -6.5], 10, 1.0, "#cfe6ff", 0.25, 2.5, 3)],
  sfx=[snd("loading_soft", 49, gain=-8)])
S("molecule", at(51), "snow", [], MACRO(0, 12, -6, 5.5),
  vfx=[props(HEX(0, 12, -6, 0.9), [P("box", [0.9 + 2.2, 12 + (k - 1) * 0.35, -6], [0.22, 0.22, 0.22], "#8ad0ff", glow=1.0, noShadow=True,
                anim={"f0": k * 6, "f1": k * 6 + 8, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-2.2, 0, 0]}, "ease": "out"}) for k in range(3)])],
  sfx=[snd("click", 51), snd("click", 52), snd("click", 53)])
S("hexagons", at(54), "snow", [], MACRO(0, 12, -6, 12),
  vfx=[props([i for k, (dx, dy) in enumerate([(0, 0)] + [(math.cos(math.radians(30 + 60 * j)) * 1.62, math.sin(math.radians(30 + 60 * j)) * 1.62) for j in range(6)])
              for i in HEX(dx, 12 + dy, -6, 0.8, pop=2 + k * 3, op=0.75, glow=0.5)])],
  sfx=[snd("pop_soft", 57), snd("pop_b", 58)])
S("six_arms", at(58), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "needle", grow=(lf(61) - 4, lf(61) + 4)))], sfx=[snd("whoosh_quick", 60), snd("bell_pop", 61)])
# ================================================================ MATCH (63-72)
S("same_air", at(63), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "star", branch=lf(68)),
             [P("box", [-6 + (k % 4) * 0.4, 9.5 + k * 1.0, -7], [1.6, 0.05, 0.05], "#9ad0ff", glow=0.6, opacity=0.45, noShadow=True,
                anim={"f0": 0, "f1": 50, "from": {"pos": [0, 0, 0]}, "to": {"pos": [12, 0, 0]}, "ease": "linear"}) for k in range(6)],
             )],
  sfx=[snd("whoosh_air", at=0), snd("pop_c", 68)])
S("match", at(70), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 1.9, "star"), SPARKS(0, 12, -5.8, lf(72), 2.1, 12))], sfx=[snd("bell_pop", 72)])
# ================================================================ 30 MINUTES, 100,000 DROPLETS (73-83)
S("thirty", at(73), "sky", [], cam([0, 20, -14], [0, 18, 4], push=0.1, fov=52),
  vfx=[CLOUD([0, 30, -30], 26, 0.4, 0.0), props(FLAKE(0, 24, -14, 1.6, "star", anim=FALLING(0, lf(77) + 4, -6, 0.6)))], sfx=[snd("clock_tick", 74), snd("clock_tick", 76)])
S("droplets", at(77), "snow", [], MACRO(0, 12, -6, 8),
  vfx=[props(FLAKE(0, 12, -6, 2.3, "star"),
             [DROP(math.cos(k * 0.73) * (4 + k % 3), 12 + math.sin(k * 0.73) * (3.5 + k % 2), -6.3, 0.3, show=[0, k + 18],
                   anim={"f0": k, "f1": k + 18, "from": {"pos": [0, 0, 0]}, "to": {"pos": [-math.cos(k * 0.73) * (4 + k % 3) * 0.8, -math.sin(k * 0.73) * (3.5 + k % 2) * 0.8, 0]}, "ease": "in"}) for k in range(30)])],
  sfx=[snd("drip", 79), snd("pop_soft", 80), snd("drip", 82)])
S("quintillion", at(80), "snow", [KIT(0, 0, 10, "hollowShock", [(82, "hollowShock")], look=[0, 0.08])], close(0, 0, side=1.2, shake=IMPACT(lf(82))),
  vfx=[props(SNOWFALL(0, -2, 120, (16, 12, 8), 50))], sfx=[snd("riser", 82, lead=1.0, gain=-6), snd("pop_c", 82)])
# ================================================================ EVERY ONE DIFFERENT (84-96)
S("paths", at(84), "snow", [], cam([0, 9, -8], [0, 6.5, 8], push=0.1, fov=50),
  vfx=[props(FLAKE(-1.2, 13, -8, 0.9, "star", anim=FALLING(0, lf(92) + 6, -6, -3.5)), FLAKE(1.2, 13, -8, 0.9, "fern", anim=FALLING(0, lf(92) + 6, -6, 3.2)),
             SNOWFALL(0, -12, 40, f1=60))], sfx=[snd("whoosh_air", 87), snd("whoosh_short", 90)])
S("different", at(92), "snow", [], MACRO(0, 12, -6, 12.5),
  vfx=[props(FLAKE(-2.7, 13.4, -6, 1.15, "star", pop=lf(92)), FLAKE(0, 13.4, -6, 1.15, "plate", pop=lf(93)), FLAKE(2.7, 13.4, -6, 1.15, "fern", pop=lf(95)),
             FLAKE(-1.35, 10.7, -6, 1.1, "needle", pop=lf(96)), FLAKE(1.35, 10.7, -6, 1.1, "plate", pop=lf(96) + 3))],
  sfx=[snd("pop_c", 92), snd("pop_b", 93), snd("pop_soft", 95), snd("bell_pop", 96)])
# ================================================================ CODA (97-103)
S("because", at(97), "snow", [KIT(-0.6, 0, 20, "smug", [(99, "bigHappy")], [("handUpQuick", 98)], look=[0.04, 0.06])], close(-0.6, 0, side=1.6),
  vfx=[props(FLAKE(0.9, 6.4, 0.5, 0.5, "star", anim=FALLING(0, 10, -0.4)), SNOWFALL(0, -3, 60, f1=40))], sfx=[snd("transition", at=0)])
S("one_speck", at(100), "snow", [], MACRO(0, 12, -6, 6.5),
  vfx=[props(FLAKE(0, 12, -6, 2.4, "star", speck=False), [DUST(0, 12, -5.75, 0.32, glow=0.5, anim={"f0": lf(101), "f1": lf(103), "from": {"glow": 0.4}, "to": {"glow": 1.5}})],
             SPARKS(0, 12, -5.8, lf(103), 0.6))], sfx=[snd("bell_pop", 103)])

story = {"audio": "audio/snowflake.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
