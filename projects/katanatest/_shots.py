# ==== katanatest: TRAINING scene for the reference-2 cinematic kit (style/reference_v_34pSNZHxY.md).
# Village plaza at golden hour, a side slash through three bamboo stalks, a slow-motion close-up of the pieces sliding off,
# villagers reacting in sync, the forge with sparks, and a blade diagram with force arrows.
KX, KZ = -2.6, 2.0                       # Kit's mark for the cut (faces +X, the stalks are in front of him)
STALKS = [(1.4, 3.0), (1.5, 2.0), (1.4, 1.0)]   # hit in this order (his right -> his left)
def stalks(f, h=6.5, cut=3.0):
    return [SLICE(x, z, f, "bamboo", h=h, cut=cut, angle=32, dir=80 + 10 * k, delay=k, hover=3) for k, (x, z) in enumerate(STALKS)]
STAND = props(TARGET_STAND(1.45, 2.0, 1.6, 90))
AVOID = [(KX, KZ, 1.5), (0, 2, 1.5), (1.45, 2, 2.0)]
def blade_display(x, z):
    """a katana standing tip-up for the diagram: steel blade, bright hard edge (hamon, +X side), darker soft spine (-X side), gold guard, wrapped handle, wooden stand"""
    return [P("box", [x, 4.7, z], [0.62, 6.8, 0.12], "#d4dae2", metal=0.55, rough=0.28),
            P("box", [x + 0.24, 4.7, z + 0.02], [0.16, 6.8, 0.12], "#ffffff", rough=0.3, glow=0.55),
            P("box", [x - 0.27, 4.7, z + 0.02], [0.1, 6.8, 0.12], "#5a6270", rough=0.5),
            P("box", [x + 0.1, 8.3, z], [0.42, 0.7, 0.12], "#d4dae2", metal=0.55, rough=0.28, rotZ=-35),
            P("cyl", [x, 1.25, z], [0.6, 0.14], "#c8a040", metal=0.7, rough=0.35),
            P("box", [x, 0.75, z], [0.42, 0.9, 0.34], "#1c1a20", tex="fabric"),
            P("box", [x, 0.25, z], [2.6, 0.5, 1.6], TIMBER, tex="wood")]

# 1 -- establishing: the cast in the plaza, pagoda behind, golden rim light
S("plaza", at(0), "village",
  [KIT(0, 2.5, 0, "smug", [(3, "neutralTalk")], [AT("stance", 0)], prop="katana", propAngle=18),
   CHAR("master", -3.3, 0.9, 16, "deadpan", clips=[AT("nod", 20)]),
   CHAR("elder", 3.3, 1.1, -16, "neutralTalk"), CHAR("smith", 6.1, -1.3, -24, "worried", prop="hammer"),
   CHAR("strong", -6.1, -1.5, 24, "smug"), CHAR("ama", -1.5, -4.8, 6, "dotSmile")],
  DOF(path([((3.0, 3.9, 17.5), (0.2, 3.4, 0.5)), ((2.5, 3.8, 15.8), (0.2, 3.4, 0.5))], NORMAL, ease="easeOutSine"), 0.008, maxblur=0.008),
  vfx=VILLAGE(1, avoid=AVOID), dress=False)

# 2 -- the cut: side slash through three stalks, micro-shake on the strike, slices hover then slide
sw = SWING(KX, KZ, 90, 24, "side", radius=3.9, width=1.2)
S("slash", at(6), "village",
  [KIT(KX, KZ, 90, "angryFrown", [(9, "grittedAngry")], [AT("stance", 0)] + sw["clips"], prop="katana", talk=None),
   CHAR("elder", 4.5, -4.5, -30, "neutralTalk"), CHAR("ama", 6.6, -6.0, -40, "worried")],
  DOF(path([((6.0, 4.4, 15.5), (-0.5, 2.9, 2.0)), ((5.2, 4.2, 13.6), (-0.5, 2.9, 2.0))], NORMAL, shake=sw["shake"], ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=VILLAGE(2, avoid=AVOID) + [STAND] + stalks(24) + sw["vfx"], sfx=sw["sfx"] + CUT_SOUNDS(24, 3), motionBlur=sw["blur"], dress=False)

# 3 -- slow-motion close-up: the cut pieces hover, slide down the 32-degree cut and tumble off
sw3 = SWING(KX, KZ, 90, 3, "side", radius=3.9, width=1.2)
S("slicecu", at(10), "village",
  [KIT(KX, KZ, 90, "grittedAngry", clips=[AT("stance", -10)] + sw3["clips"], prop="katana", talk=None)],
  DUTCH(DOF(path([((6.4, 3.8, 9.8), (1.1, 3.1, 2.0)), ((5.8, 3.6, 8.8), (1.1, 2.9, 2.0))], 32, shake=sw3["shake"], ease="easeOutSine"), 0.02, maxblur=0.02), -6),
  vfx=VILLAGE(3, avoid=AVOID) + [STAND] + stalks(3) + sw3["vfx"], sfx=[snd("whoosh_quick", at=REAL(0, 0, 34)), snd("shing", at=REAL(3, 0, 34), gain=-3)] + CUT_SOUNDS(REAL(3, 0, 34), 3, land=REAL(14, 0, 34) - REAL(3, 0, 34)),
  speed=SLOWMO(0, 34, 0.3), dress=False)

# 4 -- the reaction: every villager reacts in sync (jaw drop, hands on head, pointing and laughing)
S("react", at(13), "village",
  [CHAR("elder", 2.6, -2.0, 0, "scream", clips=[AT("headGrab", 2)]), CHAR("smith", 5.2, -3.2, -12, "hollowShock", clips=[AT("gasp", 3)], prop="hammer"),
   CHAR("ama", -0.6, -3.4, 10, "laugh", clips=[AT("point", 4)]), CHAR("strong", -3.6, -2.6, 18, "hollowShock", clips=[AT("dropArms", 2)]),
   CHAR("master", 0.8, -6.2, 0, "smug", clips=[AT("nod", 6)]),
   KIT(KX, KZ, 150, "smug", clips=[AT("stance", -40)], prop="katana", talk=None)],
  DOF(path([((2.6, 4.3, 13.5), (1.0, 3.3, -2.6)), ((2.2, 4.1, 11.8), (1.0, 3.3, -2.6))], NORMAL, ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=VILLAGE(4, avoid=AVOID) + [STAND] + stalks(-80), dress=False)

# 5 -- the forge: the smith hammers hot steel, a spark burst and a micro-shake on every blow
FX, FZ = 9.0, -10.0
hits = [10, 25, 40, 55, 70]
S("forge", at(18), "village",
  [CHAR("smith", FX + 2.0, FZ + 3.5, -90, "grittedAngry", clips=[AT("hammerLoop", 0)], prop="hammer"),
   CHAR("elder", FX - 2.6, FZ + 1.2, 50, "neutralTalk", clips=[AT("thinkChin", 4)])],
  DOF(path([((FX - 6.0, 3.3, FZ + 11.5), (FX + 1.0, 2.6, FZ + 3.3)), ((FX - 5.2, 3.2, FZ + 10.4), (FX + 1.0, 2.6, FZ + 3.3))], NORMAL,
           shake=sum((HIT(h, 0.45) for h in hits), []), ease="easeOutSine"), 0.014, maxblur=0.014),
  vfx=VILLAGE(5, avoid=AVOID) + [props(FORGE(FX, FZ) + ANVIL(FX, FZ + 3.5)), FLAME(FX, 1.4, FZ + 1.9, 1.4, 11),
                                 EMBERS([FX, 3, FZ + 2], 90, (5, 6, 5), 0.09)] + [SPARKS([FX, 2.15, FZ + 3.5], h) for h in hits],
  sfx=HAMMER_SOUNDS(hits), dress=False)

# 6 -- the science: hard edge (green, it cuts) vs soft spine (it bends instead of snapping)
BX, BZ = 0.0, 5.0
S("edge", at(24), "village", [],
  DOF(path([((BX + 0.4, 5.0, BZ + 11.0), (BX + 0.2, 4.7, BZ)), ((BX + 0.3, 4.9, BZ + 10.0), (BX + 0.2, 4.7, BZ))], 44, ease="easeOutSine"), 0.016, maxblur=0.016),
  vfx=VILLAGE(6, avoid=AVOID) + [props(blade_display(BX, BZ) + ARROW([BX + 3.0, 5.6, BZ + 0.3], [BX + 0.5, 5.6, BZ + 0.3], "#3ad05a", f=6)
                                       + ARROW([BX - 3.0, 3.6, BZ + 0.3], [BX - 0.45, 3.6, BZ + 0.3], "#e8302a", f=30))], dress=False)

story = {"audio": "audio/katanatest.wav", "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots,
         "hook": {"text": "Why is a katana SO sharp?", "highlight": "sharp?"}}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
