# ==== gapstest: TRAINING scene for the gap-closers of 2026-12-22 (not a video, stills only). 1-3 the filled worlds, 4 wings, 5 the study:
# flipping book, number reel, carried pile, 6 thrown back + dodge-roll, 7 climb + eat. Copy patterns from here.
LOOKS = {"harbor": PREMIUM("harbor", "sunset"), "snowtown": PREMIUM("snowtown", "winter"), "desert": PREMIUM("desert", "day")}
IN = PREMIUM("desert", "inside")
AV = [(0, 3, 1.6), (-3.2, 1.2, 1.4), (3.2, 1.2, 1.4), (0, 14, 3), (0, 24, 3)]
def cast3(): return [KIT(0, 3, 0, "smug"), CHAR("elder", 3.2, 1.2, -16, "neutralTalk"), CHAR("ama", -3.2, 1.0, 14, "dotSmile")]
for i, name in enumerate(LOOKS):
    v, c = LUSH(name, 1, AV)
    S(name + "_wide", at(i * 2), LOOKS[name], cast3(), DOF(path([((8.5, 9.0, 30.0), (0, 4.2, -8)), ((7.0, 8.2, 26.0), (0, 4.2, -8))], WIDE), 0.003, maxblur=0.003), vfx=v, crowds=c, dress=False, frames=60)
    S(name + "_med", at(i * 2 + 1), LOOKS[name], cast3(), DOF(path([((-3.6, 4.4, 15.5), (0, 4.0, 0)), ((-3.0, 4.3, 14.0), (0, 4.0, 0))], NORMAL), 0.006, maxblur=0.006), vfx=v, crowds=c, dress=False, frames=60)
v, c = LUSH("desert", 2, AV + [(5.2, -1, 2)])
S("wings", at(6), LOOKS["desert"], [KIT(0, 3, 180, "smug", clips=[AT("stance", 0)], talk=None), CHAR("elder", 5.2, -1.0, -30, "smug")],
  path([((1.5, 5.2, 16.0), (0, 4.6, 2)), ((0.8, 5.0, 14.0), (0, 4.6, 2))], NORMAL), vfx=v + [props(WINGS(0, 3.7, 3, 6.0, 180, flap=22, beat=24))], crowds=c, dress=False, frames=60)
# the study
room = [P("box", [0, -0.1, 0], [30, 0.24, 26], "#9a6a44", tex={"kind": "wood", "tile": 5, "wear": 0.9}, name="FLOOR", soft=True), P("box", [0, 13, -9.7], [40, 26, 0.4], "#b8806a", tex={"kind": "grit", "tile": 5, "strength": 0.5}, name="WALL")]
room += BOOKCASE(-7.4, -8.4, 5, 5.4, yaw=180, seed=3) + BOOKCASE(7.4, -8.4, 5, 5.4, yaw=180, seed=4) + CRATE(-11, -4, 1.6) + CASK(11, -4)
table = [P("box", [-3.4, 2.0, 0.4], [6.4, 0.3, 4.6], "#7a4c30", tex={"kind": "wood", "tile": 4})] + [P("cyl", [-3.4 + a, 0.95, 0.4 + b], [0.22, 1.9], "#5a3826") for a in (-2.8, 2.8) for b in (-1.9, 1.9)]
S("study", at(8), IN, [KIT(4.2, 1.2, -20, "nervous", clips=[AT("carry", 0)]), CHAR("elder", -8.6, 1.0, 60, "neutralTalk", clips=[AT("nod", 0)])],
  path([((0.8, 7.4, 23.5), (-0.2, 4.6, -1)), ((0.4, 7.0, 21.5), (-0.2, 4.6, -1))], NORMAL),
  vfx=[props(room, table, OPEN_BOOK(-3.4, 3.3, 0.6, 2.5, 3.3, 0.4, tilt=-52, flips=9, f0=4, f1=40, lines=[dict(text="GREEK FIRE", side=-1, y=0.3, h=0.3, f=42), dict(text="NEVER", side=1, y=0.18, h=0.42, color="#b01f1a", f=52), dict(text="TELL", side=1, y=-0.08, h=0.42, color="#b01f1a", f=58)]),
             NUMBER_REEL(0, 8.8, -7.4, list("0123456789"), final=[6, 7, 2], f0=4, f1=44), WOBBLE(HELD(4.2, 1.2, -20, BOOK_PILE(7, 2), fwd=1.9, up=2.75), 5, 18)),
       {"type": "lamp", "pos": [0, 9, 5], "color": "#ffc890", "light": 26, "reach": 40}], dress=False, frames=90)
v, c = LUSH("harbor", 3, [(-5, 1, 8), (3, 1, 8), (9, 1.6, 3), (0, 9, 6), (0, 16, 4)])
S("thrown", at(16), LOOKS["harbor"], [KIT(3.2, 2, 90, "scream", clips=[AT("thrownBack", 6)], talk=None), CHAR("strong", 9.0, 1.6, -90, "angryTalk", clips=[AT("point", 0)]), CHAR("ama", -5.0, 8.0, 90, "scream", clips=[AT("dodgeRoll", 6)])],
  path([((1.5, 7.4, 27.0), (-0.5, 3.4, 0)), ((1.0, 7.0, 25.5), (-0.5, 3.4, 0))], WIDE), vfx=v, crowds=c, dress=False, frames=60)
v, c = LUSH("snowtown", 4, [(-4, -1, 5), (3, 2, 5), (0, 14, 4)])
ladder = [P("cyl", [-4 + s * 0.8, 6, -1.6], [0.12, 12], "#8a5c3a", tex="wood", name="LADDER", soft=True) for s in (-1, 1)] + [P("cyl", [-4, 0.7 + k * 0.8, -1.6], [0.09, 1.7], "#a87448", rotZ=90, name="LADDER", soft=True) for k in range(14)]
ladder += [P("box", [-4, 6, -2.6], [5, 12, 1.6], "#c08a5e", tex={"kind": "wood", "tile": 6}, name="TOWER")]
S("climb", at(21), LOOKS["snowtown"], [KIT(-4, 0.8, 180, "scream", clips=[AT("climb", 0)], talk=None, rise=[[0, 0], [60, 6]]), CHAR("elder", 0.6, 3.0, -10, "smug", clips=[AT("eat", 0)], prop="bread"), CHAR("ama", 5.4, 2.0, -20, "smug", clips=[AT("eat", 8)], prop="mug")],
  path([((3.0, 5.5, 21.5), (0.4, 4.6, 0)), ((2.6, 5.2, 20.0), (0.4, 4.8, 0))], WIDE), vfx=v + [props(ladder)], crowds=c, dress=False, frames=60)
story = {"audio": "audio/fireworks.wav", "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
