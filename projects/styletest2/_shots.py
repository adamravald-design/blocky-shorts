# ==== styletest2: detail kit demo (textured sand + cliff, shell/pebble clutter, close-up with background blur, bright daylight)
CLIFF_Z = -34
def CLIFF():
    it = [P("box", [0, 30, CLIFF_Z - 6], [200, 60, 12], "#ead4b4", tex={"kind": "strata", "tile": 34, "color2": "#d4b08c", "strength": 1.8}),
          P("box", [0, 60.4, CLIFF_Z - 6], [200, 0.8, 12.4], "#6a8a3a", tex="grit"),
          P("box", [-30, 9, CLIFF_Z + 1], [26, 18, 6], "#d8b084", tex={"kind": "strata", "tile": 24, "color2": "#bf9068", "strength": 1.8}, rotY=8),
          P("box", [34, 7, CLIFF_Z + 2], [22, 14, 6], "#dcb488", tex={"kind": "strata", "tile": 24, "color2": "#c4946a", "strength": 1.8}, rotY=-10)]
    for k in range(34):   # ladder up the cliff
        it.append(P("box", [6, 0.8 + k * 1.7, CLIFF_Z + 0.4], [2.4, 0.18, 0.18], "#7a5a3a", tex="wood"))
    it += [P("box", [4.8, 29, CLIFF_Z + 0.4], [0.22, 58, 0.22], "#6a4a30", tex="wood"), P("box", [7.2, 29, CLIFF_Z + 0.4], [0.22, 58, 0.22], "#6a4a30", tex="wood")]
    it += [P("cyl", [4.4, 6 + 7 * k, CLIFF_Z + 0.6], [0.25, 0.6], "#ffd890", glow=1.2) for k in range(7)]
    return it
def BOAT(x, z, yaw=30):
    return [P("box", [x, 0.6, z], [2.4, 1.0, 6], "#c84a3a", tex="wood", rotY=yaw, rotZ=14), P("box", [x, 1.15, z], [2.0, 0.12, 5.4], "#e8dcc8", tex="wood", rotY=yaw, rotZ=14)]
def BIGSHELL(s=1.0):   # a scallop: fan of ribs
    return [P("box", [math.sin(math.radians(a)) * 0.45 * s, 0.05 * s, -math.cos(math.radians(a)) * 0.45 * s + 0.3 * s], [0.22 * s, 0.14 * s, 1.0 * s],
              ("#f6d6c0", "#f0a890")[k % 2], rotY=-a, rough=0.5) for k, a in enumerate(range(-60, 61, 15))] + [P("box", [0, 0.04, 0.5 * s], [0.5 * s, 0.12 * s, 0.3 * s], "#e8b8a0")]
BEACH = [GROUND("sand", "#f0dcb4", color2="#e2c89c", tile=5), *CLIFF(), *BOAT(-9, -14), *BOAT(14, -22, -50),
         P("box", [-4, 0.25, -26], [3, 0.5, 2], "#8a8478", tex="stone"), P("box", [10, 0.4, -12], [2, 0.8, 1.6], "#7a7468", tex="stone", rotY=30)]
CLUTTER = SCATTER([-24, -32, 24, 14], 2200, ("pebble", "pebble", "shell", "scallop", "conch", "stick"), (0.15, 0.45), seed=4, avoid=[(0, 0, 1.6)])
PEOPLE = [crowd([-22, -30, -6, -20], 22, "water", 0, 5, mood="calm"), crowd([7, -30, 22, -20], 20, "fire", 0, 9, mood="calm")]

S("hook", at(0), "nbeach", [KIT(0, 0, 0, "neutralTalk", talk=None)],
  crane([0, 16, CLIFF_Z], start=(3, 1.4, 14), end=(10, 10, 34), fov=WIDE), vfx=[props(BEACH), CLUTTER], crowds=PEOPLE, sfx=[snd("whoosh_air", at=0)])
S("nobody", at(6), "nbeach", [KIT(0, 0, 20, "hollowShock", [(8, "nervous")])],
  closeup(0, 0, 20), vfx=[props(BEACH), CLUTTER], crowds=PEOPLE)
S("shells", at(10), "nbeach", [KIT(0, 0, 0, "bigHappy", clips=[("reachForward", -100)], talk=None)],
  DOF(path([((3.0, 1.1, 8.0), (0, 0.6, 3.2)), ((-2.0, 1.0, 7.4), (0, 0.6, 3.2))], NORMAL, ease="easeInOutSine"), 0.03),
  vfx=[props(BEACH, [dict(i, pos=[i["pos"][0], i["pos"][1] + 0.5, i["pos"][2] + 3.2]) for i in BIGSHELL(0.9)]), CLUTTER,
       SCATTER([-6, 0, 6, 9], 700, ("shell", "scallop", "conch", "pebble"), (0.12, 0.35), seed=9, avoid=[(0, 3.2, 1.0)])], crowds=PEOPLE)
S("huge", at(14), "nbeach", [KIT(0, 0, 180, "neutralTalk", talk=None)],
  reveal([0, 16, CLIFF_Z], frm=(1.0, 2.0, 70), to=(1.0, 2.2, 60)), vfx=[props(BEACH), CLUTTER], crowds=PEOPLE, sfx=[snd("riser", 15, gain=-6)])

story = {"audio": "audio/styletest2.wav", "hook": {"text": "The sea vanishes every 100 years", "highlight": "vanishes"}, "names": [], "sfx": [], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
