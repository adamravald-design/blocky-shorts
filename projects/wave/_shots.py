# ==== wave: "If We Touch Land, We All Die" (approved by the owner on 2026-12-25). Opening: A (picked by the owner): on the lookout arm. STAGE: world and shots as stills.
# World: a whole city on the crest of one giant wave that travels towards +x. Colour script: turquoise + white water, warm houses; accent = gold (the Mayor's statue).
import random
SCENES["wave"] = dict(set="nightField", setParams={"ground": {"dark": "#06415e", "light": "#0b5a78", "straw": "#0b5a78", "strawCount": 0, "repeat": 14}, "houses": {"count": 0}, "groundY": -700}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 0], "extent": 60})
D = PREMIUM("wave", "day", sky={"top": "#2f7ad0", "horizon": "#cfe6f4", "haze": "#eef6f8", "cloudLight": "#ffffff", "cloudDark": "#b4c8dc", "cloudCover": 0.22}, fog={"color": "#d4e8f2", "density": 0.0011},
            lights={"key": {"color": "#fff0d0", "intensity": 2.9, "from": [0.75, 0.7, 0.55]}}, post={"exposure": 0.82, "grade": {"saturation": 1.1}})
WD = {"kind": "wood", "tile": 3}
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def SOFT(items): return [dict(i, noCollide=True) for i in items]
def WAVE(H=110, **kw): return {"type": "wave", "still": True, "H": H, **kw}
def CITY(rect=(-58, -330, 2, -22), **kw): return {"type": "wavecity", "rect": list(rect), **kw}
def COAST(x=560, y=-111, **kw): return {"type": "coast", "still": True, "x": x, "y": y, **kw}
def DECK(x0, z0, x1, z1, gap=None):
    """the quay of planks the front street stands on: planks, a beam round the edge, white posts with a rope, barrels that keep it afloat"""
    it, n = [], int((z1 - z0) / 1.5)
    for k in range(n): z = z0 + (k + 0.5) * (z1 - z0) / n; it.append(P("box", [(x0 + x1) / 2, -0.35, z], [x1 - x0, 0.7, 1.42], ("#d9a875", "#c4925f", "#e6bd8c", "#cf9e6a")[k * 7 % 4]))
    it += [P("box", [x1 + 0.2, -0.7, (z0 + z1) / 2], [0.7, 1.5, z1 - z0 + 0.6], "#7a4c2a", tex=WD), P("box", [(x0 + x1) / 2, -0.7, z1 + 0.2], [x1 - x0 + 0.6, 1.5, 0.7], "#7a4c2a", tex=WD)]
    posts = [(x1 - 0.2, z0 + k * 3.6) for k in range(int((z1 - z0) / 3.6) + 1)]
    for a, b in zip(posts, posts[1:] + [None]):
        if gap and gap[0] < a[1] < gap[1]: continue
        it += [P("cyl", [a[0], 1.1, a[1]], [0.22, 2.2, 0.26], "#fff4e2"), P("ball", [a[0], 2.3, a[1]], [0.34], "#e0503e", detail=2)]
        if b and not (gap and gap[0] < b[1] < gap[1]): it.append(SPAR([a[0], 1.7, a[1]], [b[0], 1.7, b[1]], 0.16, "#e8cc90"))
    for k in range(int((z1 - z0) / 5)): it.append(P("cyl", [x1 + 1.3, -1.5, z0 + 2.5 + k * 5], [0.9, 3.6, 0.9], ("#e0803a", "#3f6fa8", "#d0503e")[k % 3], rotX=90))
    return SOFT(it)
def GOLDMAN(x, z, y=0, s=3.2, yaw=0):
    """the Mayor's statue of himself: a proud blocky man in a top hat, hand on hip, thumb up"""
    G = dict(metal=0.92, rough=0.28); q = _rot(x, z, yaw); c = "#e8b43c"
    B = lambda lx, ly, lz, w, h, d, **kw: P("box", [q(lx * s, lz * s)[0], y + ly * s, q(lx * s, lz * s)[1]], [w * s, h * s, d * s], c, rotY=yaw, **{**G, **kw})
    it = [P("box", [x, y + 0.9 * s, z], [4.6 * s, 1.8 * s, 3.6 * s], "#e9e2d4", rotY=yaw), P("box", [x, y + 1.95 * s, z], [5 * s, 0.3 * s, 4 * s], "#cfc4b0", rotY=yaw)]; Y = 2.1
    it += [B(-0.52, Y + 1, 0, 0.96, 2, 1), B(0.52, Y + 1, 0, 0.96, 2, 1), B(0, Y + 3, 0, 2, 2, 1), B(0, Y + 4.65, 0, 1.25, 1.2, 1.2), B(0, Y + 5.3, 0, 2.0, 0.16, 2.0), B(0, Y + 6.0, 0, 1.3, 1.3, 1.3)]
    it += [B(1.5, Y + 3.9, 0.5, 0.95, 0.95, 2.0), B(1.5, Y + 4.7, 1.3, 0.3, 0.7, 0.3), B(-1.5, Y + 3.1, 0, 0.95, 1.9, 0.95), B(0, Y + 4.42, 0.62, 0.8, 0.16, 0.1), B(0, Y + 3.2, 0.55, 0.2, 1.5, 0.1)]
    return SOFT(it)
H = lambda rx, rz, y=0: {"keys": [[0, y, rx, rz], [60, y, rx + 0.6, rz - 0.5]]}
def BOOM(z=4, x0=14, x1=74, y=1.2, bell=69):
    """the lookout: a long plank arm out over the lip of the wave, held by two slanting spars, a post with the alarm bell at its end"""
    it = [P("box", [x0 + (k + 0.5) * 2.0, y - 0.25, z], [1.9, 0.5, 5.2 + 0.25 * (k % 3)], ("#d9a875", "#c4925f", "#e6bd8c", "#cf9e6a")[k * 7 % 4]) for k in range(int((x1 - x0) / 2))]
    it += [P("box", [(x0 + x1) / 2, y - 0.85, z + s], [x1 - x0, 0.8, 0.6], "#7a4c2a", tex=WD) for s in (-2.1, 2.1)] + [SPAR([x0 + 6, y - 9, z + s], [x1 - 22, y - 1.2, z + s], 0.8, "#7a4c2a", tex=WD) for s in (-2.1, 2.1)]
    it += [P("box", [bell, y + 4.2, z - 2.2], [0.7, 8.6, 0.7], "#8a5a34", tex=WD), P("box", [bell, y + 8.2, z - 0.9], [0.6, 0.6, 3.4], "#8a5a34", tex=WD)]
    return SOFT(it)
def BELL(x, y, z, s=1.0): return SOFT([TURN([x, y, z], [[0.95 * s, -1.1 * s], [0.8 * s, -0.8 * s], [0.56 * s, 0.1 * s], [0.42 * s, 0.5 * s], [0, 0.6 * s]], "#f0b83a", metal=0.9, rough=0.28), P("ball", [x, y - 1.15 * s, z], [0.24 * s], "#7a4c2a", detail=2), P("cyl", [x, y + 0.75 * s, z], [0.08, 0.5 * s, 0.08], "#5a4632")])
ROW = (-58, -330, 26, -10)
LAND = COAST(210)
# ---- A. Out on the lookout arm: his face, and behind him the whole wave with the city on top
at(0)
S("a", at(0), D, [FACES(KIT(71, 4, 62, clips=[AT("panicStand", 0)], talk=None, blink=False, y=1.2), (0, "scream"))],
  path([((77.2, 4.4, 11.0), (66, 1.6, -4)), ((76.8, 4.4, 10.6), (66, 1.6, -4))], NORMAL + 22),
  vfx=[WAVE(110), CITY(ROW, clear=[[-26, -160, 14, -118]]), props(DECK(-14, -8, 28, 20), BOOM(), BELL(69, 7.8, 4.3), GOLDMAN(-6, -138, y=4, s=8, yaw=30))], dress=False, shadow={"focus": [50, 0, -10], "extent": 70})
# ---- B. Hanging from the arm: under his shoes there is nothing but wave, and the land is ahead
at(1)
S("b", at(1), D, [FACES(KIT(74.95, 4.2, 82, clips=[AT("edgeGrip", 0)], talk=None, blink=False, y=-4.7, contactShadow=0), (0, "scream"))],
  path([((80.9, 4.6, 6.9), (73.4, -4.2, 1.6)), ((80.5, 4.3, 6.6), (73.4, -4.2, 1.6))], NORMAL + 24),
  vfx=[WAVE(110), CITY(ROW), props(DECK(-14, -8, 28, 20), BOOM())], dress=False, shadow={"focus": [60, 0, 0], "extent": 70})
# ---- C. The land is right there: he looks back at us, the beach town lies under the wave
at(2)
S("c", at(2), D, [FACES(KIT(71.6, 4, -48, clips=[AT("panicStand", 0)], talk=None, blink=False, y=1.2), (0, "scream"))],
  path([((64.2, 11.0, 10.4), (73.0, 1.2, 2.2)), ((64.5, 10.8, 10.1), (73.0, 1.2, 2.2))], NORMAL + 20),
  vfx=[WAVE(110), LAND, props(DECK(-14, -8, 28, 20), BOOM(y=1.2, bell=66.5), BELL(66.5, 7.8, 4.3))], dress=False, shadow={"focus": [70, 0, 0], "extent": 70})
# ---- D. The whole wave, seen from the sea in front of it (for the motion test)
at(3)
S("d", at(3), D, [], path([((300, -84, 210), (0, -34, -40)), ((278, -84, 200), (0, -34, -40))], NORMAL + 6),
  vfx=[WAVE(110), CITY(ROW, clear=[[-26, -160, 14, -118]]), props(DECK(-14, -8, 28, 20), BOOM(), BELL(69, 7.8, 4.3), GOLDMAN(-6, -138, y=4, s=8, yaw=60))], dress=False, shadow={"focus": [0, -20, -40], "extent": 200})
story = {"audio": "audio/wave.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
