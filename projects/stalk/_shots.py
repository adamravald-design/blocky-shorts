# ==== stalk: a short MOVING test of the thing in "hiding" (new movement, src/engine/vfx/alive.ts). Two scenes, for the owner's OK before the new scenes are built.
_W = W; _H = os.path.join(HERE, "..", "hiding"); W = json.load(open(os.path.join(_H, "words.json"), encoding="utf-8"))["words"]
exec(open(os.path.join(_H, "_shots.py"), encoding="utf-8").read().split("\nfor s_ in shots:")[0])      # the whole world of hiding, its scenes thrown away again
W = _W; shots.clear(); CALLOUTS.clear(); END = 0
def STOMPS(steps, amp=1.0):
    """[(frame, 0..1), ...] -> the ground kicks (heave keys: everything that stands on it jumps), the camera shakes, the sound"""
    kick = [k for f, a in steps for k in ((f - 1, 0, 0, 0), (f + 1, -0.42 * a * amp, 0.5 * a * amp, 0.25 * a * amp), (f + 3, 0.26 * a * amp, -0.3 * a * amp, -0.2 * a * amp), (f + 5, -0.12 * a * amp, 0.12 * a * amp, 0.1 * a * amp), (f + 8, 0, 0, 0))]
    return {"heave": {"amp": 0, "keys": [[round(v, 3) for v in k] for k in kick]}, "shake": [{"f0": f, "f1": f + 11, "ampDeg": [round(1.15 * a * amp, 2), round(0.55 * a * amp, 2)], "mode": "alt", "decay": 0.78} for f, a in steps], "sfx": [snd("m_step" if k % 2 == 0 else "m_step2", at=max(0, f), gain=round(9 + 20 * math.log10(a), 1)) for k, (f, a) in enumerate(steps)]}
def GAIT(x, ph, reach, z, stop, y, N=60, up=9, swing=0.36):
    """keys of one limb of a creeping walk: planted, then lifted over; phases 0, .5 hands, .75, .25 feet = one limb in the air at a time"""
    o = []
    for k in range(-3, 9):
        f0 = (k + ph) * N
        if f0 >= stop: break
        a, b, s0 = z(min(f0, stop)) + reach, z(min(f0 + N, stop)) + reach, f0 + N * (1 - swing)
        o.append([f0, x, y, a])
        if s0 >= stop: break
        o += [[s0, x, y, a], [f0 + N * (1 - swing * 0.55), x * 1.08, y + up, a + (b - a) * 0.45]]
    if len(o[-1]) and o[-1][2] != y: o.append([f0 + (N if f0 < stop else 0), x, y, z(stop) + reach])
    return [[round(v, 2) for v in q] for q in o]
# ---- 1. It creeps past behind the village. "Hic." The head comes round, the body does not.
at(0); hc = lf(6); LA = fr(7); zA = lambda f: -11.4 + 0.3 * f; T0 = zA(hc); YG = -5
STEPA = [(5, 1.0), (20, 0.55), (35, 1.0), (47, 0.3)]; SA = STOMPS(STEPA)          # hand, foot, hand, foot; the hands carry him
GA = lambda x, ph, reach: GAIT(x, ph, reach, zA, hc + 3, YG)
S("turn", at(0), H_, [KIT(2.6, -16.5, 0, "hollowShock", [], [AT("breatheIn", -30), AT("jolt", 5), AT("jolt", 35), AT("hic", hc)], talk=None, blink=False)],
  path([((0.4, 5.4, -26.0), (0.4, 24.0, 40)), ((0.3, 5.6, -24.6), (1.4, 25.5, 40))], WIDE, ease="easeInOutSine", shake=SA["shake"] + [{"f0": hc + 5, "f1": hc + 12, "ampDeg": [0.35, 0.35], "mode": "alt", "decay": 0.8}]),
  heave=SA["heave"], vfx=NIGHT(24, [(2.6, -16.5, 3), (0, -24, 5)], lit=False, heave=SA["heave"]) + [SKYN([70, 395, 760, 125], count=900), RIM(2.6, -26, 70), LAMPL(6, 8, -25, 60, 14, "#a8c0ff"), LAMPL(14, 58, 22, 900, 70, "#a8c0ff"),
    STALK(size=27, turn=[90, -21, 0, 58], quick=[[hc + 4, hc + 22]], head=[[-60, 0, 47, zA(-60) + 27], [hc, 0, 47, T0 + 27], [hc + 14, 1, 50, T0 + 26], [LA + 10, 5, 47, T0 + 25]],
      look=[[-60, 12, 0, 0], [hc + 4, 12, 0, 0], [hc + 8, 6, 88, 0], [hc + 26, 6, 88, 0], [hc + 46, 8, 90, 26], [LA + 40, 8, 90, 28]], mouth=[[0, 0]], body=[[-60, 0, 42, zA(-60)], [hc, 0, 42, T0], [hc + 12, 0, 40, T0 + 1.5], [LA, 0, 39, T0 + 2]],
      hands=[GA(-10, 5 / 60, 15), GA(11, 35 / 60, 15)], feet=[GA(-9, 47 / 60, -26), GA(10, 20 / 60, -26)]),
    props(*[PUFF(round(zA(f) + r - 21, 1), YG + 7, 52 - x, f, 14, "#8a94b4", 2.4 * a + 0.4, 10 * a, 4.5 * a, 30) for (f, a), x, r in zip(STEPA, (-10, 10, 11, -9), (15, -26, 15, -26))])],
  sfx=SA["sfx"] + [snd("m_breath", at=8, gain=-3), snd("m_neck", at=hc + 5, gain=10), snd("m_click", at=hc + 14, gain=5)], dress=False, shadow={"focus": [0, 0, 0], "extent": 50})
# ---- 2. "Then it stopped at my window. And smiled. Hic.": the claws first, then it leans in from the side
DUST = [P("box", [round(_r.Random(k).uniform(-7, 7), 2), 11.6, round(_r.Random(k + 90).uniform(-3.5, 4), 2)], [0.09 + 0.02 * (k % 4), 0.09, 0.09], "#d8c4a0", noShadow=True, noCollide=True, show=[(2, 12)[k % 2] + k % 5, 46], anim={"f0": (2, 12)[k % 2] + k % 5, "f1": 44, "ease": "easeInQuad", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0.3 * (k % 3), -11.2, 0]}}) for k in range(44)]
SB = STOMPS([(0, 0.6), (13, 1.0)])                                              # two steps, and then it STOPS: nothing but claws and breath
at(7); sm = lf(14); h2 = lf(15); LB = 285 - fr(7)
S("window", at(7), I_, [FACES(KIT(-1.7, 3.0, 4, "holdTight", (), [AT("breatheIn", -30), AT("handsOnMouth", -30), AT("hicOff", h2)], **KROOM), (0, "holdTight"), (30, "holdBreath"), (h2 - 1, "scream")) | {"tint": {"color": PURPLE, "keys": [[0, 1], [h2, 1], [h2 + 8, 0.25]]}}],
  path([((0.5, 5.4, 11.2), (0.2, 5.4, 0)), ((0.3, 5.4, 9.4), (0.0, 5.6, 0))], WIDE, ease="easeInOutSine", shake=SB["shake"] + [{"f0": h2 + 2, "f1": h2 + 26, "ampDeg": [0.5, 0.5], "mode": "random", "decay": 0.9}]),
  vfx=INWORLD(20, LAMPL(1.0, 8.4, -2.6, 70, 15, "#d8e4ff"), FACELIGHT(-0.6, 6.4, 8.8, 140, "#e6e2ff", 11), *WINL, props(DUST), LAMPL(-4.6, 7.6, -8.4, 85, 9, "#b8c8ff"),
    STALK(size=13.5, idle=0.55, quick=[[h2, h2 + 8]], head=[[-10, 17, 12.5, FZ - 1], [14, 17, 12.5, FZ - 1], [54, 3.6, 8.2, FZ], [80, 1.5, 7.3, FZ + 0.6], [h2, 1.4, 7.2, FZ + 1.2], [h2 + 5, 0.9, 6.4, FZ + 2.6], [LB + 10, 0.7, 6.3, FZ + 2.9]],
      look=[[0, 6, -46, -24], [28, 6, -40, -22], [58, 5, -8, -10], [84, 3, -4, 12], [h2 - 3, 2, -4, 19], [h2 + 4, 0, -6, -12], [LB + 10, 0, -5, -17]], mouth=[[0, 0], [sm - 4, 0], [sm + 14, 0.85], [h2, 0.9], [h2 + 5, 1]],
      body=[[0, 24, 30, -44], [14, 24, 30, -44], [68, 8, 27, -40], [h2, 6, 26.5, -39], [h2 + 8, 5, 25, -37]], hands=[[[0, -10, -3, -15], [2, -10, -3, -15], [15, -6, 7.2, -13], [22, -3.3, 4.3, -11.9]], [[0, 26, 3, -16], [34, 26, 3, -16], [48, 16, 9, -14], [58, 8.6, 5.4, -12]]],
      feet=[[[0, 18, -46, -120]], [[0, 46, -46, -120]]])),
  sfx=SB["sfx"] + [snd("m_claw", at=20, gain=2), snd("m_breath", at=28, gain=-1), snd("m_jaw", at=sm + 4, gain=9), snd("m_click", at=sm + 13, gain=3), snd("m_scream", at=h2 + 3, gain=9)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
for s_ in shots:
    for v_ in s_["vfx"]:
        if v_["type"] == "giant": v_["heave"] = s_.get("heave")
story = {"audio": "audio/stalk.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
