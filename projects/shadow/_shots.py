# ==== shadow: "In my town, your shadow leaves at midnight." Made-up rule lane (script draft 2026-12-22). OPENING STILLS: three choices.
# World: Lantern Row, a crooked old street at night: warm windows, iron lamps, a clock tower at midnight, a huge moon.
SCENES["row"] = dict(set="nightField", setParams={"ground": {"dark": "#2a2c48", "light": "#3a3e60", "straw": "#3a3e60", "strawCount": 0, "repeat": 60}, "houses": {"count": 0}, "groundY": -0.3}, look="DAY_SUN", lookOverrides={}, shadow={"focus": [0, 0, -4], "extent": 50})
D = PREMIUM("row", "day", sky={"top": "#0c1440", "horizon": "#34508c", "haze": "#4a64a0", "cloudLight": "#6a80bc", "cloudDark": "#1c2a5c", "cloudCover": 0.1}, fog={"color": "#2e4478", "density": 0.0035},
            lights={"hemi": {"sky": "#8aa0f0", "ground": "#3a3450", "intensity": 1.3}, "key": {"color": "#b8ccff", "intensity": 2.3, "from": [-0.55, 0.65, 0.55], "shadow": True}},
            post={"exposure": 1.34, "grade": {"saturation": 1.15}}, env={"intensity": 0.5, "sun": {"color": "#b0c4ff", "gain": 2.5}})
WALL = ("#8a78b0", "#b8786c", "#6a94a8", "#a8a078", "#9a6a8c", "#7a8ac0"); ROOFC = ("#4a3a6a", "#6a3448", "#2c4a68")
def FRONT(x, z, w, d, h, yaw, k):
    """a tall crooked house front: stone foot, plaster, lit and dark windows with shutters, a door with a step, gable roof, chimney"""
    q = _rot(x, z, yaw); B = lambda lx, y, lz, s, c, **kw: P("box", [round(q(lx, lz)[0], 3), y, round(q(lx, lz)[1], 3)], s, c, rotY=yaw, **kw)
    it = [B(0, h / 2, 0, [w, h, d], WALL[k % 6], tex={"kind": "grit", "tile": 4, "strength": 1.0}), B(0, 0.6, 0.1, [w + 0.3, 1.2, d + 0.2], "#6a6478", tex={"kind": "stone", "tile": 3}),
          B(0, 4.9, d / 2 + 0.2, [w + 0.3, 0.35, 0.5], "#3a2c3a"), B(-w * 0.22, 2.1, d / 2 + 0.1, [1.9, 3.6, 0.2], "#4a2c34", tex={"kind": "wood", "tile": 3}), B(-w * 0.22, 0.2, d / 2 + 0.7, [2.6, 0.4, 1.2], "#7a7488")]
    wins = [(w * 0.2, 2.6)] + [(a * w, yy) for a in (-0.24, 0.24) for yy in (6.6, 10.0) if yy < h - 1.2]
    for j, (lx, yy) in enumerate(wins):
        on = (j * 3 + k) % 4 != 0
        it += [B(lx, yy, d / 2 + 0.06, [1.8, 2.1, 0.12], "#2a2032"), B(lx, yy, d / 2 + 0.13, [1.45, 1.75, 0.1], "#ffc76a" if on else "#26345c", glow=0.9 if on else 0.0, noShadow=True),
               B(lx, yy, d / 2 + 0.2, [0.1, 1.75, 0.06], "#2a2032"), B(lx, yy, d / 2 + 0.2, [1.45, 0.1, 0.06], "#2a2032"), B(lx, yy - 1.2, d / 2 + 0.3, [2.0, 0.25, 0.6], "#c8bcd0")]
        it += [B(lx + s * 1.18, yy, d / 2 + 0.1, [0.5, 2.0, 0.14], ROOFC[(k + 1) % 3]) for s in (-1, 1)]
    it += [B(w * 0.28, h + 2.6, -d * 0.2, [1.0, 3.4, 1.0], "#7a5a6a"), B(w * 0.28, h + 4.4, -d * 0.2, [1.4, 0.35, 1.4], "#3a2c3a")]
    return it + GABLE(x, h, z, w, d, yaw, ROOFC[k % 3], WALL[k % 6], over=0.7, tex={"kind": "strata", "tile": 0.9, "color2": "#241c3a", "strength": 1.0}, fascia="#c8bcd0")
def STREET():
    it = [P("box", [0, -0.1, -14], [17, 0.3, 84], "#8a86a8", tex={"kind": "flag", "tile": 5, "color2": "#b0a8c8"})] + [P("box", [s * 9.0, 0.15, -14], [1.2, 0.5, 84], "#6a6488", tex={"kind": "stone", "tile": 3}) for s in (-1, 1)]
    for s in (-1, 1):
        for i in range(8): it += FRONT(s * 13.4, 16 - i * 8.6, 8.4, 7.0, 10.5 + (i * 5 + (s > 0) * 2) % 4 * 1.3, -90 * s, i * 2 + (s > 0))
        for i in range(6): it += LAMP_POST(s * 8.2, 8 - i * 10.5, lit=True, h=6.4, color="#1c1a28", glass="#ffc870")
        for i in range(5): it += [P("box", [s * 9.0, 0.7, 12 - i * 9.3 - 2.6], [0.9, 1.0, 0.9], "#5a3c30", tex={"kind": "wood", "tile": 2}), P("cyl", [s * 8.9, 0.85, 12 - i * 9.3 - 3.8], [0.45, 1.4], "#6a4434")]
    for z in (-6, -30):                                                                     # washing lines with little flags
        it += [P("box", [0, 9.4, z], [19, 0.06, 0.06], "#2a2438", noShadow=True)] + [P("box", [-8 + j * 1.45, 8.95 - (j % 2) * 0.1, z], [0.6, 0.8, 0.05], ("#e8c870", "#c87088", "#70a8c0")[j % 3], noShadow=True) for j in range(12)]
    TZ = -58                                                                                # the clock tower closes the street
    it += [P("box", [0, 17, TZ], [10, 34, 10], "#8a7a9a", tex={"kind": "stone", "tile": 5}), P("box", [0, 34.4, TZ], [12, 1.0, 12], "#d8c8d8"), P("cyl", [0, 39.6, TZ], [0.0, 9.5, 8.0], "#3a2c58", segments=4, rotY=45, flat=True),
           P("cyl", [0, 27, TZ + 5.2], [4.3, 0.4], "#c89838", rotX=90, metal=0.8, rough=0.3, segments=48), P("cyl", [0, 27, TZ + 5.35], [3.8, 0.4], "#fff2c8", rotX=90, glow=0.55, segments=48),
           P("box", [0, 28.4, TZ + 5.7], [0.3, 3.0, 0.1], "#1c1630"), P("box", [0, 27.8, TZ + 5.75], [0.5, 1.8, 0.1], "#1c1630"), P("box", [0, 3.2, TZ + 5.2], [3.4, 6.4, 0.4], "#4a2c34")]
    rr = __import__("random").Random(4)
    for i in range(70):                                                                     # the town behind, window lights on
        x, z = rr.uniform(14, 60) * rr.choice((-1, 1)), rr.uniform(-96, -48); h = rr.uniform(7, 17)
        it += [P("box", [x, h / 2, z], [6, h, 6], WALL[i % 6], noCollide=True), P("cyl", [x, h + 2, z], [0.0, 4, 4.6], ROOFC[i % 3], segments=4, rotY=45, flat=True, noCollide=True)]
        it += [P("box", [x + a, h * 0.55 + b, z + 3.05], [0.9, 1.1, 0.1], "#ffc76a", glow=0.9, noShadow=True, noCollide=True) for a in (-1.4, 1.4) for b in (-1.6, 1.4) if rr.random() < 0.55]
    it += [P("ball", [-24, 46, -110], [9.0], "#fff4d8", glow=1.0, noShadow=True, noCollide=True, detail=3)]
    it += [P("ball", [rr.uniform(-90, 90), rr.uniform(32, 110), -130], [rr.uniform(0.12, 0.3)], "#ffffff", glow=1.3, noShadow=True, noCollide=True) for _ in range(140)]
    return it
def NIGHT(*extra): return [props(STREET())] + [{"type": "lamp", "pos": [s * 7.6, 6.2, z], "light": 24, "reach": 22, "color": "#ffb860"} for s, z in ((-1, 8), (1, -2.5), (-1, -13), (1, -23.5))] + list(extra)
def SH(x, z, yaw, face, **kw): return CHAR("shadow", x, z, yaw, face, **kw)

# A. the giant behind him: Klerk big in front, his own shadow standing up over him, nearly three times his size
S("a_loom", 0, D, [KIT(-0.3, 8.0, 6, "scream", y=0.9, clips=[AT("floatTied", -20)], talk=None), SH(1.2, -1.5, -10, "smug", scale=2.6, lean=12, clips=[AT("reachForward", -10)])],
  DOF(path([((0.6, 3.6, 17.2), (0.1, 5.6, 6.0))] * 2, WIDE), 0.004, at=(0, 5, 8), maxblur=0.005), vfx=NIGHT({"type": "lamp", "pos": [-3, 7, 11], "light": 14, "reach": 14, "color": "#ffd8a0"}), dress=False)
# B. dragged: the shadow bolts and Klerk flies along behind it, holding on
S("b_drag", 8, D, [KIT(-2.6, 6.0, 18, "scream", y=3.6, lean=40, clips=[AT("floatPanic", -13)], contactShadow=0.3, talk=None), SH(2.4, 6.6, 34, "smug", scale=1.15, lean=24, clips=[AT("floatPanic", -26)])],
  DOF(path([((-0.4, 4.4, 17.6), (0.0, 4.6, 5.0))] * 2, WIDE), 0.004, at=(-0.5, 5, 7), maxblur=0.005), vfx=NIGHT({"type": "lamp", "pos": [-2, 8, 11], "light": 16, "reach": 14, "color": "#ffd8a0"}), dress=False)
# C. face to face: nose to nose with himself, in the middle of the street at midnight
S("c_face", 16, D, [KIT(-2.1, 8.0, 48, "scream", clips=[AT("floatTied", -20)], talk=None), SH(2.3, 8.0, -54, "smug", scale=1.18, lean=7)],
  DOF(path([((0.0, 4.5, 16.6), (0.0, 4.6, 8.0))] * 2, WIDE), 0.006, at=(0, 4.8, 8), maxblur=0.007), vfx=NIGHT({"type": "lamp", "pos": [0, 7.5, 11.5], "light": 16, "reach": 14, "color": "#ffd8a0"}), dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, -4], "extent": 50})
story = {"audio": "audio/shadow.wav", "hook": {"text": "YOUR SHADOW LEAVES AT MIDNIGHT", "highlight": "MIDNIGHT", "y": 0.1, "frames": 999}, "names": [], "sfx": [], "endHoldFrames": 10, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
