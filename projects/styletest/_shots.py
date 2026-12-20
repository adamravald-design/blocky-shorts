# ==== styletest: demo of the STYLE KIT (golden hour, crane, orbit, dolly, telephoto reveal, motes, crowds, scale)
def MOUNTAIN(x, z, h=14, r=12):
    return [P("cyl", [x, h / 2, z], [0.4, h, r], "#7a6e6a", segments=7, flat=True), P("cyl", [x, h * 0.86, z], [0.38, h * 0.28, r * 0.3], "#fff4ea", segments=7, flat=True),
            P("cyl", [x + r * 0.7, h * 0.3, z + 2], [0.3, h * 0.6, r * 0.5], "#6a605c", segments=6, flat=True), P("cyl", [x - r * 0.8, h * 0.25, z - 1], [0.3, h * 0.5, r * 0.45], "#72686a", segments=6, flat=True)]
def CRYSTAL_HERO(x, z, s=1.0):
    it = [P("box", [x, 0.6 * s, z], [3 * s, 1.2 * s, 3 * s], "#8a7a68"), P("box", [x, 1.35 * s, z], [2.2 * s, 0.3 * s, 2.2 * s], "#a8967e")]
    for k, (dx, dz, h, rz) in enumerate([(0, 0, 3.2, 0), (0.5, 0.3, 2.2, 18), (-0.5, -0.2, 2.4, -20), (0.2, -0.6, 1.8, -8), (-0.3, 0.6, 1.6, 12)]):
        it.append(P("cyl", [x + dx * s, (1.5 + h / 2) * s, z + dz * s], [0.32 * s, h * s, 0.32 * s], ("#9ae0ff", "#c8f0ff", "#7ac8ff")[k % 3],
                    segments=6, flat=True, glow=0.6, opacity=0.88, rough=0.1, rotZ=rz, spin=0.15))
    return it
WORLD = (TREE(-14, -20, 1.2) + TREE(-18, -34, 1.4) + TREE(15, -26, 1.3) + TREE(20, -40, 1.5) + TREE(-24, -50, 1.6) + TREE(9, -12, 0.9)
         + FENCE(-20, 20, -6) + ROCKS(0, -30, 18, (40, 30), 3))

S("crane", at(0), "gfield", [],
  crane([0, 6, -60], start=(3, 3.2, 12), end=(7, 18, 26), fov=WIDE),
  vfx=[props(WORLD, MOUNTAIN(-6, -95, 46, 34), MOUNTAIN(30, -120, 36, 26)), MOTES([0, 5, -4], 320, (36, 12, 30))],
  crowds=[crowd([-10, -12, 10, -2], 34, "water", 180, 3, mood="calm"), crowd([-10, -12, 10, -2], 26, "fire", 180, 8, mood="calm")],
  sfx=[snd("whoosh_air", at=0)])
S("orbit", at(6), "gfield", [KIT(6.0, 4.5, -40, "hollowShock", [(8, "bigHappy")], talk=None)],
  orbit([0, 3.2, 0], 10, 4.2, -40, 30, fov=NORMAL),
  vfx=[props(CRYSTAL_HERO(0, 0, 1.2), WORLD), MOTES([0, 4, 0], 220, (20, 8, 20))], sfx=[snd("bell_pop", 8)])
S("dolly", at(9), "gfield", [KIT(1.2, -10, 180, "neutralTalk", talk=None, clips=[("walk", -100)], to=[1.2, -16])],
  dolly((-3.5, 1.1, 2), (-3.5, 1.1, -8), look_ahead=12, fov=WIDE),
  vfx=[props(WORLD, FENCE(-3, -3, -4), [P("box", [-2.4, 0.6, -1 - 2.2 * i], [0.22, 1.2, 0.22], "#7a5a3a") for i in range(5)], MOUNTAIN(-6, -95, 46, 34)),
       MOTES([-2, 3, -6], 260, (16, 8, 20))], sfx=[snd("whoosh_short", at=0)])
S("reveal", at(14), "gfield", [KIT(0, -8, 180, "neutralTalk", talk=None)],
  reveal([0, 15, -95], frm=(1.0, 3.0, 42), to=(1.0, 3.2, 33)),
  vfx=[props(MOUNTAIN(0, -95, 60, 40), WORLD), MOTES([0, 5, 10], 260, (16, 10, 40))], sfx=[snd("riser", 15, gain=-6)])

story = {"audio": "audio/styletest.wav", "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
