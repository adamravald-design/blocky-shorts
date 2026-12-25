# ==== reflector: "Never Lose Your Reflector At Night" (owner approved idea and script 2026-12-25). STAGE: three opening frames, the owner picks one.
# World: a snowy town at night. Colour script: deep blue night, warm windows; the accent is the white-yellow shine of the reflectors, nothing else shines.
import random as _r
_NS = {"cloudLight": "#2a3a60", "cloudDark": "#101a34", "baked": 0, "cumulus": 0, "cloudCover": 0.0}
SCENES["snowstreet"] = SCENES["snowtown"]
N_ = PREMIUM("snowstreet", "day", sky={"top": "#0c1636", "horizon": "#3c568c", "haze": "#5470a4", **_NS}, fog={"color": "#2c4272", "density": 0.0062},
             lights={"hemi": {"sky": "#7a94d8", "ground": "#39415c", "intensity": 0.66}, "key": {"color": "#a8c0ff", "intensity": 1.25, "from": [0.45, 0.6, -0.6]}}, post={"exposure": 1.05, "grade": {"saturation": 1.08}}, env={"intensity": 0.28, "sun": {"color": "#a0b8ff", "gain": 1.5}})
SHINE = "#fff6c8"
def LAMPL(x, y, z, light, reach, c="#ffb060", **kw): return {"type": "lamp", "pos": [x, y, z], "light": light, "reach": reach, "color": c, "flicker": 0.0, **kw}
def SKYN(moon=None, **kw): return {"type": "nightsky", **({"moon": moon} if moon else {}), **kw}
def FACES(a, *fs): return a | {"faces": [{"f": max(0, f), "v": v} for f, v in fs]}
def REFL(x, y, z, r=0.42, yaw=0, L=0.9, tilt=0, glow=1.5):
    """a Finnish hang-tag reflector: a white rim, six bright petals, on a string (y = middle of the disc)"""
    q = _rot(x, z, yaw); o = dict(noCollide=True, soft=True, noShadow=True); it = [P("cyl", [x, y, z], [r, 0.1, r], SHINE, glow=glow, rotX=90, rotY=yaw, order="YXZ", segments=6, **o), P("cyl", [x, y + r + L / 2, z], [0.02, L, 0.02], "#8a90a8", segments=6, **o)]
    for k in range(6):
        a = k * math.pi / 3; px, pz = q(0.55 * r * math.cos(a), 0.07); it.append(P("ball", [px, y + 0.55 * r * math.sin(a), pz], [r * 0.2, r * 0.2, 0.05], "#ffb43c", glow=0.9, detail=2, rotY=yaw, **o))
    return it
def STREET(seed, avoid, folk=False):
    """the snow town at night: every window lit, no fog of the day world, snow falling"""
    v, c = LUSH("snowtown", seed, avoid=avoid); out = []
    for x in v:
        if x["type"] == "groundfog": x = dict(x, color="#8aa4d8", opacity=0.07)
        if x["type"] == "steam": x = dict(x, color="#8a9cc8", opacity=0.22)
        if x["type"] == "embers": x = dict(x, hot="#dfe8ff", cool="#9ab0e0", gain=0.8)
        if x["type"] == "wetfloor": x = dict(x, color="#dfe8f6", color2="#bccbe2")
        if x["type"] == "props": x = dict(x, items=[i for i in x["items"] if not (6.6 < i["pos"][1] < 11 and abs(i["pos"][0]) < 15.6 and -24 < i["pos"][2] < -4 and max(i["size"]) < 5)])      # no strings across the street: his foot needs the room
        out.append(x)
    return out + [LAMPL(sx * 14, 4.6, z, 60, 17, "#ffb870") for sx, z in ((-1, 2), (1, -2), (-1, -14), (1, -18))], (c if folk else [])
def LEG(f0, a, f1, b, pitch=(16, 0), curl=(0.7, 0.1), **kw): return {"type": "giantleg", "path": [[f0, *a], [f1, *b]], "pitch": [[f0, pitch[0]], [f1, pitch[1]]], "curl": [[f0, curl[0]], [f1, curl[1]]], **kw}
def KIDR(name, x, z, yaw, face="worried", s=1.0, clips=("lookUp",), **kw): return FACES(CHAR(name, x, z, yaw, clips=[AT(c, -20) for c in clips], **({"scale": s} if s != 1 else {}), **kw), (0, face))

# ---- A. the foot is coming down on the street right behind him; he runs at us, his reflector swinging
at(0); A0 = [(0.8, 4.8, 3), (0, -20, 12), (-5.5, -4, 3), (6.2, -5, 3)]; v, c = STREET(3, A0)
S("a", at(0), N_, [FACES(KIT(0.9, 5.0, 4, clips=[AT("runLeaning", -6)], talk=None, blink=False), (0, "scream"))],
  path([((-0.5, 2.6, 13.6), (0.2, 7.6, -4)), ((-0.5, 2.6, 13.2), (0.2, 7.0, -4))], WIDE),
  vfx=v + [SKYN([-120, 420, -640, 60], count=700), LEG(0, (-0.2, 13.0, -26), 40, (-0.2, 0, -26), pitch=(17, 0), size=1.36),
    LAMPL(-6, 3, -4, 560, 44, "#b8ccff"), LAMPL(10, 30, -8, 900, 56, "#8ab0ff"), LAMPL(2.4, 5.4, 10.2, 60, 11, "#ffe8c0"), props(REFL(2.2, 2.55, 6.9, 0.42, 0, 0.55), PUFF(-0.5, 1, -18, -6, 16, "#c8d6f0", 1.2, 9, 1.8, 40))],
  dress=False, shadow={"focus": [0, 0, -6], "extent": 34})
# ---- B. from the roofs: small shining dots all over a dark street, and one enormous foot between them
at(1); PB = [("kit", 1.4, 7.6, 0), ("girl", -5.6, 8.0, 20), ("boy", 7.4, 10.4, -20), ("elder", -3.2, 13.4, 5), ("farmer", 11.6, 4.0, -60), ("gran", -11.8, 2.6, 60), ("ama", 3.6, 15.0, -5), ("smith", -9.4, 13.8, 25)]
v, c = STREET(5, [(x, z, 1.8) for _, x, z, _ in PB] + [(0, -14, 13)])
S("b", at(1), N_, [KIDR(n, x, z, y, "scream" if n == "kit" else "worried", clips=("lookUp",)) for n, x, z, y in PB],
  path([((4.2, 32, 29), (0.2, 3.0, -1.5)), ((4.0, 31, 28.4), (0.2, 3.0, -1.5))], NORMAL + 3),
  vfx=v + [SKYN(count=300), LEG(0, (0, 0, -14), 40, (0, 0, -14), pitch=(0, 0), curl=(0.1, 0.1), size=1.0), LAMPL(12, 26, 6, 380, 48, "#8ab0ff"), props(*[REFL(x + 1.7, 2.6, z + 0.5, 0.62, 0, 0.5, glow=2.0) for _, x, z, _ in PB]), *[LAMPL(x + 1.8, 2.4, z + 1.2, 26, 6, "#fff0b8") for _, x, z, _ in PB]],
  dress=False, shadow={"focus": [0, 0, 0], "extent": 34})
# ---- C. his face, lit by the reflector he holds up; behind him five toes stand in the fog
at(2); v, c = STREET(7, [(0, 6, 4), (0, -30, 15), (-4, -8, 5), (4, -8, 5)])
S("c", at(2), N_, [FACES(KIT(-0.5, 7.0, 6, clips=[AT("lookUp", -20)], talk=None, blink=False), (0, "nervous"))],
  path([((0.5, 9.0, 14.2), (0.1, 6.0, -2)), ((0.45, 8.9, 13.8), (0.1, 6.0, -2))], WIDE),
  vfx=v + [SKYN(count=300), LEG(0, (-0.4, 0, -29), 40, (-0.4, 0, -29), pitch=(0, 0), curl=(0.2, 0.2), size=1.35), {"type": "groundfog", "area": [-18, -16, 18, -6], "count": 24, "size": 6, "opacity": 0.09, "color": "#9ab4e8", "y": 3.2},
    LAMPL(-9, 14, -2, 620, 38, "#9abaff"), LAMPL(1.8, 4.6, 10.4, 60, 9, "#fff0b8"), props(REFL(1.55, 2.9, 7.6, 0.42, 8, 0.6, glow=1.7))],
  dress=False, shadow={"focus": [0, 0, -4], "extent": 30})
story = {"audio": "audio/reflector.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": 3, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
