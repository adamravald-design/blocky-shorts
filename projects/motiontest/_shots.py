# ==== motiontest: TRAINING scene for the MOTION KIT (not a video, stills only). 1 the drop between floors (PLUNGE), 2 the flight between
# buildings (FLY), 3 signs, badges, sway and tumble. Copy patterns from here.
IN = PREMIUM("desert", "inside"); OUT = PREMIUM("desert", "day"); F1, F2 = 13, 26
def STOREY(y, wall, floor):
    """one floor of the library tower: boards with a 5-stud shaft in the middle, back and side walls"""
    it = [P("box", [sx * 6, y - 0.2, 0], [7, 0.4, 19], floor, tex={"kind": "wood", "tile": 5}, name="FLOOR") for sx in (-1, 1)]
    it += [P("box", [0, y - 0.2, sz * 6], [5, 0.4, 7], floor, tex={"kind": "wood", "tile": 5}, name="FLOOR") for sz in (-1, 1)]
    it += [P("box", [sx * 2.55, y + 0.02, 0], [0.22, 0.5, 5.3], GILT, metal=0.8, rough=0.3, name="FLOOR") for sx in (-1, 1)] + [P("box", [0, y + 0.02, sz * 2.55], [5.3, 0.5, 0.22], GILT, metal=0.8, rough=0.3, name="FLOOR") for sz in (-1, 1)]
    it += [P("box", [0, y + 6.3, -9.7], [19.6, 12.6, 0.4], wall, tex={"kind": "grit", "tile": 5}, name="WALL")]
    return it + [P("box", [sx * 9.7, y + 6.3, 0], [0.4, 12.6, 19], wall, tex={"kind": "grit", "tile": 5}, name="WALL") for sx in (-1, 1)]
def LAMP(x, y, z, k=0): return SWAY([P("cyl", [x, y, z], [0.04, 2.2], "#4a3424", noCollide=True), P("ball", [x, y - 1.3, z], [0.42, 0.5, 0.42], "#ffd890", glow=0.9, detail=3, noShadow=True, noCollide=True)], 4, 80, k * 0.3)
ground = [P("box", [0, -0.1, 0], [19, 0.24, 19], "#8a5c3a", tex={"kind": "wood", "tile": 5}, name="FLOOR", soft=True)]
UP = lambda items, y: [dict(i, pos=[i["pos"][0], i["pos"][1] + y, i["pos"][2]]) for i in items]
tower = ground + [i for i in STOREY(0, "#8a5a4a", "#8a5c3a") if i["name"] == "WALL"] + STOREY(F1, "#e6cfa8", "#a8744a") + STOREY(F2, "#efe4cc", "#c89a66")
tower += UP(BOOKCASE(-6.2, -8.2, 5, 7, yaw=180, seed=3) + BOOKCASE(6.2, -8.2, 5, 7, yaw=180, seed=4), F2) + UP(BOOKCASE(-6.2, -8.2, 5, 6, yaw=180, seed=5) + BOOKCASE(6.2, -8.2, 5, 6, yaw=180, seed=6), F1)
tower += SIGN(0, F2 + 7.6, -9.2, "SKY LIBRARY", 8, 2) + SIGN(0, F1 + 7.4, -9.2, "SCROLLS", 6, 1.7, board="#24457e") + SIGN(0, 7.2, -9.2, "FORBIDDEN", 8, 2, board="#7a1f1a", glow=0.3)
tower += CRATE(-7.9, -7.6, 1.8) + CRATE(-8.2, -4.6, 1.3, ry=20) + CASK(6.6, -6.8) + CASK(7.8, -5.2) + [i for k, (x, y) in enumerate([(-4.5, F2 + 10), (4.5, F2 + 10), (-4.5, F1 + 10), (4.5, F1 + 10), (-4.5, 10), (4.5, 10)]) for i in LAMP(x, y, -5, k)]
S("plunge", at(0), IN,
  [KIT(0, -4.6, 0, "scream", clips=[AT("gasp", 58)], talk=None), CHAR("elder", -4.6, -5.8, 10, "smug", clips=[AT("stance", 0)]),
   CHAR("ama", 5.0, -4.6, -30, "smug", clips=[AT("laughLoop", 0)], y=F2), CHAR("master", -5.0, -4.6, 30, "neutralTalk", clips=[AT("point", 0)], y=F2),
   CHAR("smith", -5.2, -4.4, 30, "neutralTalk", clips=[AT("thinkChin", 0)], y=F1), CHAR("strong", 5.2, -4.4, -30, "neutralTalk", clips=[AT("nod", 0)], y=F1)],
  PLUNGE(0, 0, F2, 0, (0, 3.6, 8.4), (0, 3.9, -5)), vfx=[props(tower), *[{"type": "lamp", "pos": [0, y + 8.5, 3], "color": "#ffc890", "light": 14, "reach": 26} for y in (0, F1, F2)]],
  sfx=[snd("whoosh_air", at=12, gain=2)], dress=False, frames=84)
AV = [(0, 3, 1.6), (-3.2, 1.2, 1.4), (3.2, 1.2, 1.4), (0, 14, 3), (0, 24, 3)]
S("fly", at(11), OUT, [KIT(0, 3, 0, "smug", clips=[AT("wave", 40)]), CHAR("elder", 3.2, 1.2, -16, "neutralTalk"), CHAR("ama", -3.2, 1.0, 14, "dotSmile")],
  FLY([((-14, 16, 44), (0, 6, -10)), ((-3, 6.5, 27), (0, 4, 0)), ((2.6, 3.0, 15), (0, 3.6, 3)), ((0, 4.2, 11.5), (0, 4.0, 3))]),
  vfx=DESERT(2, avoid=AV) + [props(BADGE(0, 7.6, 3, "?"), BADGE(-3.2, 7.4, 1.0, "2", "#3a7ad0", 0.75, 0.3), BADGE(3.2, 7.4, 1.2, "1", "#e0a020", 0.75, 0.6))], dress=False, frames=70)
S("signs", at(23), OUT, [KIT(-1.8, 3, 15, "scream", clips=[AT("gasp", 8)], talk=None)],
  DOF(path([((1.5, 3.6, 15.5), (0.4, 4.0, 1)), ((1.0, 3.8, 13.2), (0.4, 4.2, 1))], NORMAL), 0.006, maxblur=0.006),
  vfx=DESERT(3, avoid=AV) + [props(SIGN(2.2, 7.4, -1.5, "NO WAY OUT", 6.0, 1.9, yaw=-10, posts=True), TUMBLE(CRATE(2.4, 5.0, 1.1, y=8), 0, 26, (-0.3, -7.45, 0), (0.75, 0.25, 0.5)))], dress=False, frames=60)
story = {"audio": "audio/fireworks.wav", "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
