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

# ================================================================ HOOK (0-16)
def PEDS(n, popn=None):
    """three pedestals; ingredient n (1..3) springs in at local frame popn"""
    pf = lambda k: popn if k == n else None
    return PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + \
        (SAND(-3.2, 2.36, -4, 0.7, pf(1)) if n >= 1 else []) + (SODA(0, 2.36, -5, 0.7, pf(2)) if n >= 2 else []) + (LIME(3.2, 2.36, -4, 0.7, pf(3)) if n >= 3 else [])
S("hook", at(0), "plaza", [KIT(-1.2, 0, 15, "neutralTalk", [(3, "bigHappy")], [("presentPlate", -10)], look=[0, 0])],
  med(-0.6, -1.0, side=1.5, dist=13, ty=3.8, whip=-9, push=0.25), vfx=[props(PEDS(0), PANE(0.9, 3.5, 1.4, 1.6, 2.0, 15, glow=0.4))], sfx=[snd("whoosh_air", at=0), snd("pop_soft_in", 2)])
S("three", at(3), "plaza", [KIT(-1.0, 0, 10, "bigHappy", [(6, "smug")], [("handUpQuick", 6)])],
  close(-1.0, 0, side=1.2), vfx=[props(PEDS(0))], sfx=[snd("pop_c", 6)])
S("most", at(8), "plaza", [KIT(0, 0, -10, "smug", [(11, "deadpan")], look=[0.03, 0])],
  med(0, 0, side=-2.5, dist=12.5), crowds=[crowd([-12, -26, 12, -12], 16, "water", 0, 4, mood="stunned")], vfx=[props(PEDS(0))], sfx=[snd("click", 12)])
S("sand_hero", at(13), "plaza", [], obj(-3.2, 3.0, -4, dist=6, side=1.5, h=3.4, push=0.2, whip=6), vfx=[props(PEDS(1, popn=2))], sfx=[snd("bell_pop", 13), snd("whoosh_short", at=0)])
S("plain_sand", at(14), "plaza", [KIT(-1.0, -1.5, 30, "neutralTalk", [(16, "deadpan")], [("reachForward", 15)], look=[-0.04, 0.03])],
  med(-2.0, -2.5, side=3.5, dist=11), vfx=[props(PEDS(1), SAND(-3.6, 0, -0.2, 1.2, lf(15)))], sfx=[snd("pop_soft", 15)])
# ================================================================ QUARTZ (17-31)
S("quartz", at(17), "plaza", [KIT(-4.5, -1, 35, "neutralTalk", [(21, "bigHappy")], look=[0.04, 0.0])],
  wide(0.5, -3, side=3, dist=17, h=5.5, ty=3, whip=8, push=0.25), vfx=[props(CRYSTALS(1.5, -3.5, 1.6, pop=lf(19)))], sfx=[snd("whoosh_air", at=0), snd("bell_pop", 19), snd("pop_c", 24)])
S("melts", at(25), "plaza", [KIT(-2.2, -1, 20, "neutralTalk", [(29, "hollowShock")], [("pointUp", 27)], look=[0.04, -0.04])],
  med(-0.6, -1.5, side=2.5, dist=13.5, ty=4.6), vfx=[props(THERMO(1.8, -2.5, 0.25, rise=(lf(27), lf(30))))], sfx=[snd("loading_soft", 27, gain=-4)])
S("1700", at(30), "plaza", [], cam([1.8, 6.8, -2.5], [3.2, 6.0, 6.5], push=0.12, shake=IMPACT(lf(31))),
  vfx=[props(THERMO(1.8, -2.5, 0.98, rise=(0, lf(31)), level0=0.25)), STEAM([1.8, 9.6, -2.5], 6, 0.8, "#ffffff", 0.4, 0.6, 3)], sfx=[snd("riser", 31, lead=1.0), snd("camera_shutter", 31)], sound="hit")
# ================================================================ CAMPFIRE (32-53)
S("campfire", at(32), "camp", [KIT(-3.6, -2.6, None, "bigHappy", [(34, "neutralTalk")], [("walk", -100)], to=[-2.4, 0.4])],
  wide(-1.0, 0.4, side=4, dist=14, h=6, ty=2.8, push=0.25), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), SMOKE([1.2, 5.5, 0.2]), props(CAMPFIRE(1.2, 0.2))],
  sfx=[snd("transition", at=0)])
S("nothing", at(37), "camp", [KIT(-2.4, 0.4, 25, "blank", [(37, "deadpan")], look=[0.04, 0.02])], close(-2.4, 0.4, side=2.0), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2))],
  sfx=[snd("pop_soft", 37)])
S("1000", at(38), "camp", [KIT(-3.0, 0.4, 30, "neutralTalk", [(44, "worried")], look=[0.04, -0.02])],
  med(-0.3, 0.2, side=1.8, dist=12, ty=3.6), vfx=[FLAME(1.2, 0.8, 0.2, 2.2), EMBERS([1.2, 5, 0.2]), SMOKE([1.2, 5.5, 0.2]),
  props(CAMPFIRE(1.2, 0.2), THERMO(4.0, -0.4, 0.55, 0.7, rise=(lf(40), lf(45)), level0=0.05))], sfx=[snd("loading_soft", 41, gain=-5), snd("pop_b", 44)])
S("warm", at(46), "camp", [], obj(1.2, 2.2, 0.2, dist=4.5, side=1.2, h=3.6, push=0.15),
  vfx=[FLAME(1.2, 0.8, 0.2, 1.6, 7), EMBERS([1.2, 4, 0.2], 90, (5, 6, 5), 0.1), STEAM([1.2, 2.4, 0.2], 6, 0.6, "#d8d0c8", 0.35, 0.4, 3),
       props(CAMPFIRE(1.2, 0.2, heat=(0, lf(50))))], sfx=[snd("hiss", at=4, gain=-8)])
S("very_warm", at(50), "camp", [KIT(-1.6, 0.6, 45, "worried", [(51, "nervous")], [("shrugOut", 51)], look=[0.05, 0.02])], close(-1.6, 0.6, side=2.4),
  vfx=[FLAME(1.2, 0.8, 0.2, 2.0), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2, heat=(-60, 0)))], sfx=[snd("pop_c", 51)])
S("still_sand", at(52), "camp", [KIT(-1.6, 0.6, 15, "deadpan", [(53, "blank")])], close(-1.6, 0.6, side=0.8, dist=7.8),
  vfx=[FLAME(1.2, 0.8, 0.2, 1.8), EMBERS([1.2, 5, 0.2]), props(CAMPFIRE(1.2, 0.2, heat=(-60, 0)))], sfx=[snd("camera_shutter", 53)])
# ================================================================ SODA (54-72)
S("thing2", at(54), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(58, "bigHappy")], [("handUpQuick", 58)])],
  wide(-1.4, -2.2, side=2, dist=16, h=5.5, ty=3.4, whip=-8, push=0.2), vfx=[props(PEDS(1))], sfx=[snd("transition", at=0), snd("pop_soft_in", 58)])
S("soda", at(61), "plaza", [], obj(0, 3.1, -5, dist=6, side=-1.2, h=3.6, whip=6, push=0.2), vfx=[props(PEDS(2, popn=2))], sfx=[snd("bell_pop", 61), snd("whoosh_short", at=0)])
S("mix", at(63), "lab", [KIT(-3.2, -2.8, 40, "neutralTalk", [(67, "bigHappy")], [("reachForward", 63)], look=[0.04, 0.03])],
  cam([-1.2, 3.6, -4.6], [8.0, 5.2, 3.2], push=0.2), vfx=[props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0), SAND(1.4, 2.95, -5.2, 0.45), SODA(-2.4, 2.95, -5.6, 0.45)),
  STEAM([-0.8, 3.9, -5.0], 6, 0.5, "#ffffff", 0.4, 0.4, 1.5)], sfx=[snd("loading_soft", 64, gain=-4), snd("pop_soft", 68)])
# ================================================================ FURNACE (73-87)
S("furnace", at(73), "labHot", [KIT(-1.0, -1.5, -70, "neutralTalk", [(75, "bigHappy")], look=[-0.04, 0.0])],
  cam([-6.0, 3.4, -6], [4.5, 5.2, 7.5], push=0.22, whip=7), vfx=[FLAME(-9.0, 2.2, -6.4, 1.2, 8), SMOKE([-7.8, 12, -8.9]), props(FURNACE(-9.0, -8.4), BENCH(-0.5, -5.2))],
  sfx=[snd("whoosh_air", at=0), snd("riser_burst", 77, lead=2.31)])
S("glowed", at(77), "labHot", [], obj(-0.8, 3.6, -5.0, dist=6.2, side=1.4, h=6.0, push=0.12, shake=IMPACT(0)),
  vfx=[STEAM([-0.8, 4.2, -5.0], 8, 0.7, "#ffd8b0", 0.3, 0.5, 4), props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0, ramp=(0, 12)))], sfx=[snd("hiss", at=2, gain=-6)])
S("gooey", at(79), "labHot", [KIT(-3.0, -2.6, 35, "bigHappy", [(80, "laugh")], [("castUpBoth", 79)])], close(-3.0, -2.6, side=1.6, ty=5.0, h=5.2),
  vfx=[props(BENCH(-0.5, -5.2), CRUCIBLE(-0.8, 2.95, -5.0, hot=1.0))], sfx=[snd("pop_b", 79)])
S("honey", at(80), "labHot", [], obj(-0.2, 3.9, -5.0, dist=7.0, side=1.0, h=4.8, push=0.15),
  vfx=[props(BENCH(-0.5, -5.2), HONEY(-1.2, 4.6, -5.0, drip=(0, lf(83))), CRUCIBLE(0.4, 2.95, -5.0, hot=1.0))], sfx=[snd("drip", 82, gain=-4)])
S("cool", at(83), "labCool", [KIT(-2.6, -2.4, 30, "neutralTalk", [(86, "happyArcs")], look=[0.04, 0.03])],
  cam([-1.4, 3.8, -4.4], [5.5, 5.0, 6.5], push=0.2), vfx=[props(BENCH(-0.5, -5.2), PANE(-0.3, 4.0, -5.2, 2.4, 2.0, 0)), STEAM([-0.3, 5.0, -5.2], 5, 0.6, "#ffffff", 0.3, 0.8, 2)],
  sfx=[snd("clock_tick", 84, gain=-6)])
S("glass", at(87), "labCool", [KIT(-1.8, -2.4, 20, "bigHappy", [(87, "laugh")], [("cheerLoop", 87)])], med(-1.2, -3.2, side=2.0, dist=11.5, ty=4.2, push=0.1),
  vfx=[props(BENCH(-0.5, -5.6), PANE(-0.3, 4.0, -5.6, 2.4, 2.0, 0))], sfx=[snd("pop_c", 87), snd("camera_shutter", at=6)])
# ================================================================ RAIN (88-107)
S("rained", at(88), "rain", [KIT(2.0, -6, 20, "happyArcs", [(90, "worried")], look=[0, -0.05])],
  wide(2.0, -6, side=-5, dist=24, h=8, ty=4, push=0.22), vfx=[RAIN([2, 10, -14], 700, (40, 26, 24)), props(PANE(4.0, 1.2, -6.5, 1.8, 1.6, -20))], crowds=TOWNFOLK(3, "worried"),
  sfx=[snd("transition", at=0), snd("thunder", 90, gain=-6)])
S("dissolve", at(91), "rain", [], obj(4.0, 1.0, -6.5, dist=5.5, side=1.8, h=2.6, push=0.15),
  vfx=[RAIN([4, 6, -11], 350, (14, 12, 8)), STEAM([4.0, 1.0, -6.4], 10, 0.6, "#e8f0f4", 0.4, 0.8, 2), {"type": "water", "pos": [4.0, 0.04, -6.0], "size": [5, 4]},
       props(PANE(4.0, 1.2, -6.5, 1.8, 1.6, -20, tint="#a8d0d8", glow=0.15, dissolve=(lf(93), lf(97))))], sfx=[snd("drip", 93), snd("drip", 95), snd("hiss", 96, gain=-8)])
S("yep", at(97), "rain", [KIT(2.0, -4, 10, "deadpan", [(97, "deadpan")])], close(2.0, -4, side=1.0),
  vfx=[RAIN([2, 9, -11], 450, (16, 14, 8))], sfx=[snd("pop_soft", 97)])
S("water_eats", at(98), "rain", [KIT(-0.6, -5.2, 25, "neutralTalk", [(105, "disgust")], look=[0.05, 0.03])],
  med(1.2, -6.0, side=2.4, dist=12, ty=3.4), vfx=[RAIN([1, 10, -12], 600, (24, 20, 12)), {"type": "water", "pos": [3.2, 0.04, -6.0], "size": [6, 4]},
  props(SAND(2.2, 0, -6.8, 0.8, lf(98)), SODA(4.4, 0, -6.6, 0.8, lf(100)), PANE(3.4, 0.6, -5.4, 1.4, 0.8, 0, "#a8d0d8", 0.1, dissolve=(lf(104), lf(108))))],
  sfx=[snd("pop_c", 98), snd("pop_b", 100), snd("splash", 105, gain=-6)])
# ================================================================ LIME (108-127)
S("thing3", at(108), "plaza", [KIT(-3.0, 0.8, 25, "smug", [(113, "bigHappy")], [("handUpQuick", 113)])],
  wide(-1.0, -2.2, side=-2, dist=16, h=5.5, ty=3.4, whip=8, push=0.2), vfx=[props(PEDS(2))], sfx=[snd("transition", at=0), snd("pop_soft_in", 113)])
S("lime", at(114), "plaza", [], obj(3.2, 3.2, -4, dist=6, side=-1.5, h=3.6, whip=-6, push=0.2), vfx=[props(PEDS(3, popn=2))], sfx=[snd("bell_pop", 114), snd("whoosh_short", at=0)])
S("crushed", at(115), "plaza", [KIT(-2.2, -0.6, 35, "neutralTalk", [(116, "smug")], [("reachForward", 116)], look=[0.04, 0.03])],
  med(-0.4, -1.4, side=2.6, dist=11.5), vfx=[props(PEDS(3), LIME(0.6, 0, 0.6, 1.4, lf(116)))], sfx=[snd("pop_c", 116)])
S("locks", at(117), "labCool", [KIT(-3.0, -2.6, 35, "neutralTalk", [(118, "smug")], [("presentPlate", 118)])],
  close(-2.4, -3.0, side=2.6, dist=8.6, ty=4.4), vfx=[props(BENCH(-0.5, -5.2), PANE(-0.8, 4.3, -3.6, 1.6, 1.8, 30, glow=0.35), LIME(1.6, 2.95, -5.2, 0.4))],
  sfx=[snd("click", 118), snd("pop_soft", 121)])
S("rain_shine", at(122), "rain", [KIT(1.2, -4.4, 20, "smug", [(124, "happyArcs")], [("presentPlate", -10)])],
  med(1.8, -4.8, side=2.2, dist=11.5), vfx=[RAIN([1, 10, -13], 500, (24, 20, 10)), props(PANE(2.6, 4.0, -3.4, 1.4, 1.6, 20, glow=0.4))], sfx=[snd("pop_b", 124)])
S("trio", at(125), "plaza", [], cam([0, 3.0, -4.6], [0.5, 5.2, 7.5], push=0.15),
  vfx=[props(PEDESTAL(-3.2, -4) + PEDESTAL(0, -5) + PEDESTAL(3.2, -4) + SAND(-3.2, 2.36, -4, 0.7, 0) + SODA(0, 2.36, -5, 0.7, lf(126)) + LIME(3.2, 2.36, -4, 0.7, lf(127)))],
  sfx=[snd("pop_c", 125), snd("pop_b", 126), snd("bell_pop", 127)])
# ================================================================ EVERY WINDOW (128-134)
S("windows", at(128), "town", [KIT(3.0, -6, -15, "neutralTalk", [(131, "bigHappy")], [("pointUp", 130)])],
  cam([0, 6, -20], [8, 4.6, 6], to=[12, 14, 20], fov=50), crowds=TOWNFOLK(5), sfx=[snd("whoosh_air", at=0), snd("bell_pop", 131, gain=-4)])
# ================================================================ THE WEIRD PART (135-157)
S("weird", at(135), "storm", [KIT(0, 0, 0, "smug", [(138, "smug")])], close(0, 0, side=1.4),
  vfx=[SEA_N(), CLOUD([-10, 28, -60], 18, 0.9, 0.5)], sfx=[snd("transition", at=0), snd("riser_fear", 146, lead=4.0, gain=-3)])
S("nature", at(140), "storm", [KIT(0.8, 2.5, 165, "worried", [(143, "nervous")], look=[0, -0.05], talk=None)],
  cam([-6, 9, -40], [3.5, 3.4, 16], push=0.15, fov=50), vfx=[SEA_N(), CLOUD([-6, 26, -42], 18, 0.95, 1.0), RAIN([0, 10, -14], 450, (36, 22, 16))],
  sfx=[snd("thunder", 142, gain=-10)])
S("strike", at(146), "flash", [KIT(7.5, 4, 220, "hollowShock", [(148, "scream")], talk=None)],
  cam([-2, 11, -24], [9, 3.4, 16], push=0.1, fov=52, shake=IMPACT(lf(147)) + RUMBLE(lf(148), 30)),
  vfx=[SEA_N(), CLOUD([-3, 32, -26], 20, 0.95, 0.8), props(BOLT(-3, -24, 32, show=(lf(147), lf(147) + 9))), EMBERS([-3, 1.5, -24], 200, (6, 3, 6), 0.2), RAIN([0, 10, -14], 450, (36, 22, 16))],
  sfx=[snd("thunder", 147, gain=4)], sound="hit", motionBlur="off")
S("tubes", at(151), "storm", [], obj(0, 0.8, -2, dist=4.6, side=1.6, h=2.8, push=0.15),
  vfx=[STEAM([0, 0.8, -2], 12, 0.8, "#c8ccd8", 0.4, 1.2, 4), props(TUBES(0, -2, 1.2, cool=(lf(152), lf(158))), [P("cyl", [0, 0.03, -2], [3.2, 0.06], "#d8c08a")])],
  sfx=[snd("hiss", at=0, gain=-4), snd("pop_soft_in", 156)])
# ================================================================ CODA (158-172)
S("beach", at(158), "beach", [KIT(-1.5, -3.5, None, "neutralTalk", [(165, "blank")], [("walk", -100)], to=[0, 0], look=[0, 0.05])],
  track([-1.5, 3.6, -3.5], [1.0, 4.6, 9.0], [1.5, 0, 3.5]), vfx=[SEA(), props(TUBES(1.6, 1.6, 0.5, hot=False), FOOTPRINTS(-3.0, -8.0, -1.5, -3.5, 6))],
  sfx=[snd("transition", at=0), snd("pop_soft", 165)])
S("billion", at(167), "beach", [KIT(0, 0, 10, "bigHappy", [(171, "smug")])],
  cam([0, 3.5, 0], [3, 5, 9], to=[10, 26, 32], fov=50),
  vfx=[SEA(), props(TUBES(1.6, 1.6, 0.5, hot=False), FOOTPRINTS(-3.0, -8.0, -0.3, -0.7, 9), GLINTS(0, -1, 110, (30, 22), f0=lf(169)))],
  sfx=[snd("whoosh_air", at=0), snd("bell_pop", 171), snd("camera_shutter", 172)])

story = {"audio": "audio/glass.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
