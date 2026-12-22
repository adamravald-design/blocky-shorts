# ==== premiumtest: the ready-made worlds in the LOCKED premium look (copy this pattern: D = PREMIUM("desert", "day")). TRAINING scene for the ready-made worlds (HARBOR, SNOWTOWN, DESERT): for each, the sky-dive into its
# landscape, a wide establishing shot with the cast, and a medium shot. Not a video: stills only.
LOOK = {"harbor": PREMIUM("harbor", "sunset"), "snowtown": PREMIUM("snowtown", "winter"), "desert": PREMIUM("desert", "day")}
AV = [(0, 3, 1.6), (-3.2, 1.2, 1.4), (3.2, 1.2, 1.4)]
def cast3(kf="smug", clips=()):
    return [KIT(0, 3, 0, kf, clips=[AT("stance", 0)] + list(clips)), CHAR("elder", 3.2, 1.2, -16, "neutralTalk"), CHAR("ama", -3.2, 1.0, 14, "dotSmile")]
for name, fn, cues in [("harbor", HARBOR, (0, 8, 11)), ("snowtown", SNOWTOWN, (13, 18, 21)), ("desert", DESERT, (23, 28, 30))]:
    sk = SKYFALL(0, 3, 0, **SKY_WORLD[name])
    S(name + "_sky", at(cues[0]), LOOK[name], [KIT(0, 3, 0, "scream", [(4, "smug")], sk["clips"])], sk["camera"],
      vfx=fn(1, avoid=AV) + sk["vfx"], sfx=sk["sfx"], dress=False, **sk["over"])
    S(name + "_wide", at(cues[1]), LOOK[name], cast3(),
      DOF(path([((10.0, 11.0, 34.0), (0, 4.0, -10)), ((8.0, 10.0, 30.0), (0, 4.0, -10))], WIDE, ease="easeOutSine"), 0.004, maxblur=0.004),
      vfx=fn(2, avoid=AV), dress=False)
    S(name + "_med", at(cues[2]), LOOK[name], cast3("neutralTalk"),
      DOF(path([((-6.0, 4.6, -8.0), (0, 3.6, 2.0)), ((-5.0, 4.5, -7.0), (0, 3.6, 2.0))], NORMAL, ease="easeOutSine"), 0.01, maxblur=0.01),
      vfx=fn(3, avoid=AV), dress=False)

CALLOUT(9, "1,500°C", "number", sub="hotter than lava", y=0.28)
CALLOUT(14, "STRONTIUM", "label", sub="burns red", color="#ff2a1a", y=0.3)
CALLOUT(19, "MYTH", "stamp", y=0.3)
CALLOUT(24, "Hard edge", "check", y=0.3, x=0.5)
CALLOUT(27, "Soft spine", "cross", y=0.3)
story = {"audio": "audio/fireworks.wav", "callouts": CALLOUTS, "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots,
         "hook": {"text": "New worlds", "highlight": "worlds"}}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
