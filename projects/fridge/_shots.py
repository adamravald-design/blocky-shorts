# ==== fridge: "If your fridge knocks at 3 a.m., don't let it out." Rule series (script 2026-12-23). OPENING STILLS: three choices.
# World: Klerk's kitchen at 3 a.m.: warm yellow walls, checkered floor, red cabinets, a night window, and one tall mint fridge.
SCENES["kitchen"] = dict(set="nightField", setParams={"ground": {"dark": "#c8b8a0", "light": "#e0d0b8", "straw": "#e0d0b8", "strawCount": 0, "repeat": 60}, "houses": {"count": 0}, "groundY": -0.3}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, 2], "extent": 26})
D = PREMIUM("kitchen", "inside", post={"exposure": 1.05, "grade": {"saturation": 1.05}}, lights={"hemi": {"sky": "#5a78b8", "ground": "#241c28", "intensity": 0.55}, "key": {"color": "#8aa8e8", "intensity": 0.8, "from": [-0.5, 0.6, 0.6], "shadow": True}}, env={"intensity": 0.25}, fog={"color": "#101830", "density": 0.004}, sky={"top": "#1a2450", "horizon": "#2a3870", "haze": "#3a4a80", "cloudCover": 0.0})
MINT, MINT2, CHROME = "#8fd8c4", "#72c4b0", "#e8eef4"
def ROOM():
    it = [P("box", [i * 3.0 - 12, 0.02, j * 3.0 - 3], [3.0, 0.1, 3.0], "#f4ead8" if (i + j) % 2 else "#d8584c", rough=0.45) for i in range(9) for j in range(9)]
    it += [P("box", [0, 18, -5.2], [30, 36, 0.6], "#f6c968", tex={"kind": "grit", "tile": 5, "strength": 0.7}), P("box", [0, 0.6, -4.8], [30, 1.2, 0.3], "#fff4e0")]
    it += [P("box", [s * 11.5, 18, 4], [0.6, 36, 20], "#eeb858") for s in (-1, 1)]
    for s in (-1, 1):                                                              # cabinets, counter, wall cupboards, tiles
        x = s * 7.4
        it += [P("box", [x, 1.7, -3.4], [7.6, 3.4, 3.0], "#c84a40", tex={"kind": "wood", "tile": 3}), P("box", [x, 3.55, -3.3], [7.9, 0.35, 3.3], "#fff4e0", rough=0.3)]
        it += [P("box", [x + a, 2.4, -1.85], [1.4, 0.18, 0.15], CHROME, metal=0.9, rough=0.25) for a in (-2.4, 0, 2.4)]
        it += [P("box", [x, 10.4, -4.1], [7.6, 3.6, 1.8], "#c84a40", tex={"kind": "wood", "tile": 3})] + [P("box", [x + a, 9.4, -3.15], [0.18, 0.9, 0.15], CHROME, metal=0.9) for a in (-0.5, 0.5)]
        it += [P("box", [x - 3.2 + i * 1.6, 4.5 + j * 1.3, -4.85], [1.5, 1.2, 0.1], "#f8f4ea" if (i + j) % 3 else "#7cc4c0", rough=0.2) for i in range(5) for j in range(3)]
    it += [P("box", [-7.6, 7.6, -4.8], [4.6, 2.0, 0.3], "#fff4e0"), P("box", [-7.6, 7.6, -4.62], [4.0, 1.5, 0.1], "#1c2a5c", glow=0.3), P("ball", [-8.6, 7.8, -4.55], [0.34], "#fff4d0", glow=1.0)]
    it += [P("cyl", [6.2, 4.1, -3.0], [0.55, 0.8], "#f0a030"), P("cyl", [8.4, 4.0, -3.0], [0.45, 0.6], "#5a9ad0"), P("ball", [7.3, 4.1, -2.6], [0.4], "#e8402c"), P("box", [-6.0, 3.95, -2.8], [1.8, 0.35, 1.8], "#e0b878")]
    it += [P("cyl", [7.6, 7.7, -4.75], [1.2, 0.25], "#fffaf0", rotX=90, segments=40), P("box", [8.0, 7.7, -4.55], [0.8, 0.14, 0.06], "#1c1c22"), P("box", [7.6, 8.15, -4.55], [0.12, 0.9, 0.06], "#1c1c22")]
    return it
def FRIDGE(x, z, open_=0.0, w=5.4, h=10.4, d=3.0):
    """a tall round-cornered mint fridge; open_ = how far the door stands open, degrees. Cold light and food inside"""
    it = [P("box", [x, h / 2, z - d / 2 + 0.15], [w, h, 0.3], MINT2), P("box", [x - w / 2 + 0.15, h / 2, z], [0.3, h, d], MINT), P("box", [x + w / 2 - 0.15, h / 2, z], [0.3, h, d], MINT),
          P("box", [x, h - 0.15, z], [w, 0.3, d], MINT), P("box", [x, 0.35, z], [w, 0.7, d], MINT2), P("box", [x, h / 2, z - d / 2 + 0.35], [w - 0.6, h - 0.8, 0.1], "#dff6ff", glow=0.75, noShadow=True)]
    for k, yy in enumerate((2.6, 5.0, 7.4)):
        it += [P("box", [x, yy, z - 0.2], [w - 0.6, 0.12, d - 0.8], "#ffffff", rough=0.15)]
        it += [P("cyl", [x - 1.6 + j * 1.1, yy + 0.5, z - 0.6], [0.3, 0.9], ("#e8402c", "#f0b030", "#5f9a3e", "#ffffff")[(j + k) % 4]) for j in range(4)]
    a = math.radians(open_); hx, hz = x - w / 2, z + d / 2 + 0.2; cx, cz = hx + math.cos(a) * w / 2, hz + math.sin(a) * w / 2; rot = lambda u, v: (hx + math.cos(a) * u - math.sin(a) * v, hz + math.sin(a) * u + math.cos(a) * v)
    D_ = lambda u, v, yy, s, c, **kw: P("box", [round(rot(u, v)[0], 3), yy, round(rot(u, v)[1], 3)], s, c, rotY=-open_, **kw)
    it += [D_(w / 2, 0, h / 2, [w, h, 0.45], MINT, rough=0.3), D_(w / 2, 0.24, h * 0.66, [w - 0.1, 0.12, 0.05], MINT2), D_(w - 0.7, 0.55, h * 0.5, [0.3, 2.4, 0.35], CHROME, metal=0.9, rough=0.2)]
    if open_ < 40: it += [D_(1.4, 0.3, 7.8, [1.3, 1.6, 0.06], "#fffaf0"), D_(1.4, 0.34, 8.6, [0.4, 0.4, 0.1], "#e8402c"), D_(2.8, 0.3, 6.6, [0.9, 0.9, 0.08], "#f0b030")]
    return it
def SLICE(x, y, z, yaw=0): return [P("cyl", [x, y, z], [0.95, 0.22], "#ffcc50", segments=3, rotY=yaw, flat=True), P("cyl", [x, y + 0.16, z], [0.24, 0.1], "#c8382a"), P("cyl", [x + 0.25, y + 0.16, z + 0.3], [0.18, 0.1], "#c8382a")]
def KITCHEN(*extra): return [props(ROOM()), {"type": "lamp", "pos": [-5, 8, 11], "light": 5, "reach": 20, "color": "#8aa8e0"}] + list(extra)
def COLD(x, z): return {"type": "lamp", "pos": [x, 5, z], "light": 34, "reach": 17, "color": "#b8f0ff"}

SKIN, SKIN2, VOID, TOOTH = "#c4d4da", "#98acb8", "#06030a", "#f6f0d8"
def LIMB(a, b, t, c=SKIN):
    """a bone from point a to point b, t thick"""
    d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in d))
    return P("box", [round((a[i] + b[i]) / 2, 3) for i in range(3)], [t, t, round(L + t * 0.4, 3)], c, rotY=math.degrees(math.atan2(d[0], d[2])), rotX=-math.degrees(math.asin(d[1] / L)), order="YXZ", noCollide=True)
def HAND(w, to, s=1.0):
    """a palm at w with four long fingers curling towards `to` (a direction)"""
    it = [P("box", list(w), [0.8 * s, 0.8 * s, 0.5 * s], SKIN, noCollide=True)]
    for k in range(4):
        o = (k - 1.5) * 0.26 * s; m = [w[0] + to[0] * 1.0 * s + o * 1.5, w[1] + to[1] * 1.0 * s + 0.15, w[2] + to[2] * 1.0 * s + 0.3 * s]; e = [m[0] + to[0] * 0.7 * s, m[1] - 0.75 * s, m[2] + 0.25 * s]
        base = [w[0] + o, w[1], w[2] + 0.2 * s]; it += [LIMB(base, m, 0.2 * s), LIMB(m, e, 0.16 * s), LIMB(e, [e[0], e[1] - 0.3 * s, e[2]], 0.09 * s, VOID)]
    return it
def HEAD(x, y, z, s=1.0, tilt=14):
    """a long pale head, tipped to one side: black sockets with a white pinprick, a grin far too wide"""
    t = math.radians(tilt); R = lambda u, v, dz: [round(x + (u * math.cos(t) - v * math.sin(t)) * s, 3), round(y + (u * math.sin(t) + v * math.cos(t)) * s, 3), round(z + dz * s, 3)]
    B = lambda u, v, dz, sz, c, **kw: P("box", R(u, v, dz), [q * s for q in sz], c, rotZ=tilt, noCollide=True, **kw)
    it = [B(0, 0.25, 0, [2.3, 2.9, 1.7], SKIN), B(0, 1.8, -0.1, [1.9, 0.4, 1.5], SKIN2)]
    for u in (-0.55, 0.55): it += [B(u, 0.6, 0.86, [0.75, 0.85, 0.06], VOID), B(u * 0.82, 0.55, 0.92, [0.14, 0.14, 0.05], "#ffffff", glow=2.2, noShadow=True)]
    it += [B(0, -0.62, 0.86, [2.05, 0.78, 0.08], VOID)]
    for k in range(9): u = -0.88 + k * 0.22; it += [B(u, -0.33, 0.93, [0.13, 0.3 + 0.08 * (k % 2), 0.08], TOOTH), B(u + 0.08, -0.92, 0.93, [0.12, 0.24 + 0.1 * ((k + 1) % 2), 0.08], TOOTH)]
    for u in (-1.12, 1.12): it += [B(u, -0.36, 0.9, [0.35, 0.16, 0.06], VOID)]
    it += [B((k - 3.5) * 0.3, 1.5 - (k % 3) * 0.5, 0.9, [0.07, 1.3 + (k % 3) * 0.5, 0.05], "#1a1420") for k in (0, 1, 6, 7)]
    return it
def FACELIGHT(x, y, z, l=7): return {"type": "lamp", "pos": [x, y, z], "light": l, "reach": 7, "color": "#d8f4ff"}
def KLIGHT(x, z, l=6): return {"type": "lamp", "pos": [x, 3.0, z], "light": l, "reach": 8, "color": "#a8d8ff"}

# A. he holds the door with his back; a long hand is already curling over him
S("a_hold", 0, D, [KIT(-0.2, 4.8, 6, "scream", clips=[AT("floatTied", -20)], talk=None)],
  DOF(path([((0.4, 4.6, 17.0), (0.2, 5.6, 3.0))] * 2, WIDE), 0.004, at=(0, 5, 4.8), maxblur=0.005),
  vfx=KITCHEN(props(FRIDGE(0.4, 0.6, 26), [LIMB([3.0, 9.6, 0.4], [4.4, 9.9, 3.2], 0.6), LIMB([4.4, 9.9, 3.2], [1.5, 8.6, 5.0], 0.5)], HAND([1.4, 8.5, 5.1], (-0.55, -0.1, 0.3), 1.25), HEAD(3.9, 7.6, 1.6, 0.8, -24)), COLD(3.4, 2.4), FACELIGHT(3.6, 6.4, 4.4), KLIGHT(-2.4, 8.0)), dress=False)
# B. behind you: it folds out of the fridge, the arm reaching past his shoulder
S("b_out", 8, D, [KIT(2.0, 9.0, -10, "scream", clips=[AT("floatTied", -20)], talk=None)],
  DOF(path([((0.2, 4.9, 18.6), (0.0, 5.3, 4.0))] * 2, WIDE), 0.004, at=(0, 5.6, 5), maxblur=0.006),
  vfx=KITCHEN(props(FRIDGE(-1.8, 0.0, 112), [LIMB([-1.8, 2.0, 0.4], [-1.6, 6.2, 1.2], 1.0, SKIN2)], HEAD(-1.0, 8.0, 3.0, 1.15, 20),
                    [LIMB([-1.6, 6.4, 1.4], [-4.0, 6.8, 3.0], 0.65), LIMB([-4.0, 6.8, 3.0], [-2.6, 3.6, 5.4], 0.55)], HAND([-2.6, 3.5, 5.5], (0.3, -0.2, 0.6), 1.1),
                    [LIMB([-1.2, 6.4, 1.4], [2.0, 9.4, 4.4], 0.65), LIMB([2.0, 9.4, 4.4], [3.3, 7.4, 8.0], 0.5)], HAND([3.3, 7.3, 8.1], (-0.3, -0.35, 0.3), 0.95)), COLD(-1.8, 2.0), FACELIGHT(-1.0, 6.2, 5.6), KLIGHT(3.6, 12.0)), dress=False)
# C. his face up close; behind him the grin fills the fridge
S("c_grin", 16, D, [KIT(-1.6, 9.6, 14, "scream", talk=None)],
  DOF(path([((0.0, 5.0, 17.4), (0.2, 5.3, 5.0))] * 2, WIDE), 0.004, at=(-1, 5.6, 7), maxblur=0.008),
  vfx=KITCHEN(props(FRIDGE(1.0, 0.0, 118), HEAD(1.0, 6.9, 1.4, 1.75, -12), HAND([-1.3, 9.2, 1.9], (-0.1, -0.2, 0.4), 1.2), HAND([3.4, 4.0, 2.0], (0.1, -0.2, 0.5), 1.2)), COLD(1.0, 2.6), FACELIGHT(1.0, 4.2, 4.6, 10), KLIGHT(-3.8, 12.6)), dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, 3], "extent": 24})
story = {"audio": "audio/fridge.wav", "hook": {"text": "DON'T LET IT OUT", "highlight": "OUT", "y": 0.1, "frames": 999}, "names": [], "sfx": [], "endHoldFrames": 10, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
