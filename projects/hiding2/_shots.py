# ==== hiding2: "Every night, my whole town stops breathing." (owner approved the script 2026-12-24). Same world as hiding, faster, the monster in almost every picture.
_W = W; _H = os.path.join(HERE, "..", "hiding"); W = json.load(open(os.path.join(_H, "words.json"), encoding="utf-8"))["words"]
exec(open(os.path.join(_H, "_shots.py"), encoding="utf-8").read().split("\nfor s_ in shots:")[0])      # the world of hiding; its scenes are thrown away again
W = _W; shots.clear(); CALLOUTS.clear(); CUE[0] = 0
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

def LOAF(x, y, z, yaw=0, L=3.0, r=0.62, **kw):
    """one whole country loaf, its long axis along yaw; golden crust, four pale cuts across the top"""
    q = _rot(x, z, yaw); o = dict(noCollide=True, soft=True, name="LOAF", **kw)
    return [P("ball", [x, y, z], [r, r * 0.86, L / 2], "#d2944c", rotY=yaw, detail=4, tex={"kind": "grit", "tile": 0.5, "strength": 0.35}, **o)] + [P("ball", [round(q(0, k * L * 0.19)[0], 3), y + r * (0.8 - 0.075 * abs(k) ** 1.6), round(q(0, k * L * 0.19)[1], 3)], [r * 0.8, r * 0.13, L * 0.062], "#fff0c8", rotY=yaw + 38, detail=3, **o) for k in (-1.5, -0.5, 0.5, 1.5)]
def MOVES(items, keys, until=10 ** 5):
    """one body through several places: keys [(frame, dx, dy, dz), ...] measured from where the items stand"""
    out = [dict(i, show=[-50, keys[0][0]], pos=[i["pos"][k] + keys[0][k + 1] for k in range(3)]) for i in items]
    for a, b in zip(keys, keys[1:]): out += [dict(i, show=[a[0], b[0]], anim={"f0": a[0], "f1": b[0], "ease": "easeOutQuad", "from": {"pos": list(a[1:])}, "to": {"pos": list(b[1:])}}) for i in items]
    return out + [dict(i, show=[keys[-1][0], until], pos=[i["pos"][k] + keys[-1][k + 1] for k in range(3)]) for i in items]
def CEILDUST(fs, n=44, area=(-7, 7, -3.5, 4), y=11.6, until=46):
    return [P("box", [round(_r.Random(k).uniform(area[0], area[1]), 2), y, round(_r.Random(k + 90).uniform(area[2], area[3]), 2)], [0.09 + 0.02 * (k % 4), 0.09, 0.09], "#d8c4a0", noShadow=True, noCollide=True, show=[fs[k % len(fs)] + k % 5, fs[k % len(fs)] + 34 + k % 7], anim={"f0": fs[k % len(fs)] + k % 5, "f1": fs[k % len(fs)] + 32 + k % 7, "ease": "easeInQuad", "from": {"pos": [0, 0, 0]}, "to": {"pos": [0.3 * (k % 3), -y + 0.3, 0]}}) for k in range(n)]
DUSTC = "#8a94b4"

# ---- 1. "Every night, my whole town stops breathing. Because it's right above us.": a hand slams down between the houses, all cheeks fill, the camera looks up
at(0); sb = lf(5); up_ = lf(7); ab = lf(10); L1 = fr(12); S1 = STOMPS([(9, 1.0), (42, 0.7)])
C1, T1a, T1b = (1.3, 2.7, 17.0), (0.0, 6.4, -8), (0.6, 47.0, -27)
S("open", at(0), H_, [KID("kit", 0.1, 7.2, 4, sb + 1, pre="worried"), KID("gran", -4.0, 3.0, 14, sb + 5, pre="worried"), KID("farmer", 4.3, 2.0, -14, sb + 8, pre="worried"), KID("girl", 3.5, 4.4, -12, sb + 11, s=0.8, pre="worried"), KID("elder", -2.6, -2.4, 6, sb + 7, pre="worried")],
  {"fov": WIDE, "keys": [{"f": 0, "pos": list(C1), "target": list(T1a)}, {"f": up_ - 4, "pos": [1.1, 2.6, 15.6], "target": [0.0, 7.4, -8], "ease": "linear"}, {"f": ab + 8, "pos": [1.0, 2.4, 14.8], "target": list(T1b), "ease": "easeInOutSine"}, {"f": L1, "pos": [1.0, 2.4, 14.2], "target": [0.6, 49.0, -27], "ease": "linear"}], "shake": S1["shake"]},
  heave=S1["heave"], vfx=DARKEN(NIGHT(1, [(0, 7, 4), (-4, 3, 3), (4.3, 2, 3), (0, 14, 5), (-10, -8, 6), (10.5, -16, 6)], heave=S1["heave"]), sb) + [SKYN([34, 560, -500, 150], count=700), RIM(0.5, 6.4, 170), FACELIGHT(2.4, 6.2, 13.2, 60),
    STALK(size=25, shade=0.04, quick=[[0, 14]], idle=1.0, head=[[-60, -14, 92, -40], [up_ - 6, -14, 88, -40], [ab + 2, 1.5, 53, -27], [L1 + 10, 2.5, 49, -24]], look=[[-60, 40, 50, 0], [up_, 50, 46, 0], [ab + 2, 62, 6, -6], [L1 + 10, 64, 0, 16]], mouth=[[0, 0]], body=[[-60, 0, 66, -46], [L1, 0, 64, -42]],
      hands=[[[-60, -12, 60, -30], [-2, -12, 34, -20], [9, -10.2, 0.6, -9], [L1, -10.2, 0.6, -9]], [[-60, 14, 0.8, -40], [28, 14, 0.8, -40], [36, 12, 12, -28], [42, 10.8, 0.6, -17], [L1, 10.8, 0.6, -17]]], feet=[[[0, -20, -46, -130]], [[0, 20, -46, -130]]]),
    props(PUFF(-10, 1.0, -8, 9, 12, DUSTC, 1.3, 6, 1.6, 26), PUFF(10.6, 1.0, -16, 42, 10, DUSTC, 1.2, 5, 1.4, 24))],
  sfx=S1["sfx"] + [snd("m_breath", at=ab - 4, gain=2), snd("m_click", at=ab + 18, gain=4)], dress=False, shadow={"focus": [0, 0, -4], "extent": 34})
# ---- 2. "Our mountain is a giant. And even he is holding his breath.": claws come down on his forehead, his cheeks fill too
at(12); gi2 = lf(16); hb = lf(20); L2 = fr(24) - fr(12); S2 = STOMPS([(hb - 14, 0.55)])
S("giant", at(12), V_, [FACES(KIT(-1.5, -2.6, 14, "holdBreath", (), [AT("breatheIn", -30), AT("point", gi2 - 4)], talk=None, blink=False), (0, "holdBreath"))],
  path([((2.2, 5.6, 11.4), (0.6, 18.0, -64)), ((1.5, 5.6, 7.4), (0.4, 19.0, -64))], WIDE, ease="easeInOutSine", shake=S2["shake"]),
  heave={"keys": [[0, 0, 0, 0], [hb, 0, 0, 0], [hb + 12, 0.7, 0, 0]]}, vfx=NIGHT(2, [(-1.5, -2.6, 4), (3, 4, 3), (-12, -33, 4), (12.5, -34, 4)], heave=None, eyes=[[0, 0.15], [gi2 - 6, 0.15], [gi2 + 1, 1]], brow=[[gi2 - 6, 0], [gi2 + 1, 1]], gaze=[[0, 0, 0], [hb - 14, 0, 0], [hb - 8, 8, -26], [L2, 8, -26]], puff=[[0, 0], [hb - 2, 0], [hb + 9, 1.06], [hb + 14, 1]]) + [SKYN([-150, 300, -700, 80], count=500), LAMPL(-6, 9, -32, 560, 66, "#a8c0ff"), LAMPL(9, 14, -36, 420, 56, "#ffc890"), FACELIGHT(0.8, 6.6, 5.0, 60),
    STALK(size=34, quick=[[hb - 22, hb - 10]], head=[[0, 40, 150, -60]], look=[[0, 20, 0, 0]], mouth=[[0, 0]], body=[[0, 26, 92, -82]], hands=[[[-60, 14, 86, -60], [hb - 26, 14, 86, -60], [hb - 14, 7, 41, -59.5], [L2, 7, 41, -59.5]], [[0, 90, 60, -80]]], feet=[[[0, 40, -46, -190]], [[0, 90, -46, -190]]])],
  sfx=[snd("snore", at=0, gain=-8), *S2["sfx"], snd("creak", at=hb, gain=-2)], dress=False, shadow={"focus": [0, 0, -14], "extent": 40})
# ---- 3. "It has no eyes. But it hears everything.": straight into the empty sockets; on "hears" the head cracks over to one side
at(24); hr = lf(30); L3 = fr(32) - fr(24)
S("face", at(24), H_, [], path([((3.4, 13.0, 10.5), (0.8, 18.6, -18)), ((1.2, 15.6, 3.4), (0.2, 19.6, -18))], WIDE, ease="easeInOutSine", shake=[{"f0": hr, "f1": hr + 7, "ampDeg": [0.45, 0.35], "mode": "alt", "decay": 0.8}]),
  vfx=NIGHT(3, [], lit=False) + [SKYN([-190, 330, -640, 100], count=600), STALK(size=15, idle=0.6, quick=[[hr - 1, hr + 9]], head=[[-60, 3.4, 22, -20], [0, 2.0, 20.6, -18.6], [hr - 2, 0.6, 19.6, -17.4], [L3 + 10, 0.2, 19.2, -16.4]], look=[[-60, 6, -26, 0], [0, 8, -14, 0], [lf(27), 10, 4, 0], [hr - 1, 10, 5, 0], [hr + 6, 8, 8, 38], [L3 + 10, 8, 8, 43]], mouth=[[0, 0.06], [hr, 0.06], [L3, 0.2]], body=[[0, 5, 36, -44], [L3, 4, 35, -41]], hands=[[[0, -13, 9.6, -20]], [[0, 15, 9, -24]]], feet=[[[0, -14, -46, -110]], [[0, 20, -46, -110]]]),
    LAMPL(1.4, 9.5, -7.5, 95, 22, "#ffb878"), LAMPL(-9, 26, -13, 260, 30, "#7aa0ff"), LAMPL(11, 24, -15, 200, 30, "#a8c0ff")],
  sfx=[snd("m_breath", at=2, gain=2), snd("m_neck", at=hr, gain=10), snd("m_click", at=hr + 12, gain=6)], dress=False, shadow={"focus": [0, 8, -18], "extent": 30})
# ---- 4. "Last night, the baker sneezed. Now we have no baker.": one shot, no cut: flour, the sneeze, the hand, and only his hat comes back down
at(32); sn = lf(36); hit = sn + 27; nw_ = lf(37); hatl = lf(41) + 2; L4 = fr(42) - fr(32); BKX, BKZ = 0.2, 0.6; S4 = STOMPS([(hit, 1.15)])
def BAKERY(x=BKX, z=BKZ):
    """an open bake stall under a striped awning: counter with dough and flour, shelves of loaves behind, the oven's glow, a carved sign"""
    WD = {"kind": "wood", "tile": 2.2}; it = [P("box", [x + s * 4.5, 3.9, z - 2.4], [0.36, 7.8, 0.36], "#6e4526", tex=WOODS, name="BAKERY") for s in (-1, 1)] + [P("box", [x, 3.3, z - 3.5], [9.4, 6.6, 0.3], "#a87848", tex=WD, name="BAKERY")]
    it += [P("box", [x, y, z - 3.0], [8.6, 0.18, 1.0], "#7a4c2a", tex=WOODS, name="BAKERY") for y in (3.1, 4.9)] + [i for y in (3.1, 4.9) for k in range(5) for i in [dict(j, name="BAKERY") for j in LOAF(x - 3.5 + k * 1.75, y + 0.44, z - 2.6, 90 + 7 * ((k * 7) % 5 - 2), 1.6, 0.42)]]
    it += [P("box", [x - 4.9 + k * 1.09, 7.35, z - 1.0], [1.09, 0.14, 3.6], ("#d8483a", "#f6ecd8")[k % 2], rotX=17, tex={"kind": "fabric", "tile": 0.8}, name="BAKERY") for k in range(10)]
    it += [P("box", [x, 1.35, z + 2.2], [7.6, 2.7, 1.5], "#9a6638", tex=WD, name="COUNTER"), P("box", [x, 2.78, z + 2.2], [8.0, 0.2, 1.9], "#d8b488", tex=WD, name="COUNTER")]
    it += [P("ball", [x - 1.9, 2.98, z + 2.3], [0.72, 0.36, 0.6], "#f2e2c0", detail=3, name="COUNTER"), P("cyl", [x + 2.9, 3.3, z + 2.2], [0.5, 0.85], "#e8dcc4", tex={"kind": "fabric", "tile": 0.5}, segments=24, name="COUNTER"), P("ball", [x + 2.9, 3.74, z + 2.2], [0.46, 0.2, 0.46], "#ffffff", detail=3, name="COUNTER")] + [dict(i, name="COUNTER") for k in range(2) for i in LOAF(x - 3.3 + k * 0.2, 3.2 + 0.0 * k, z + 1.9 + k * 0.9, 70, 1.2, 0.4)]
    return it + SIGN(x, 8.9, z + 0.9, "BAKERY", w=6.4, h=1.7)
HAT = lambda x, y, z, **k: [P("cyl", [x, y, z], [0.67, 0.42, 0.67], "#f8f4ec", segments=28, noCollide=True, soft=True, **k)] + [P("ball", [round(x + 0.36 * math.cos(i * 0.9), 3), y + 0.44, round(z + 0.36 * math.sin(i * 0.9), 3)], [0.33, 0.33, 0.33], "#f8f4ec", detail=3, noCollide=True, soft=True, **k) for i in range(7)] + [P("ball", [x + 0.06, y + 0.56, z], [0.46, 0.38, 0.46], "#f8f4ec", detail=3, noCollide=True, soft=True, **k)]
def FLOUR(x, y, z, f, n=230):
    """a sneeze into a heap of flour: a fine cloud, dense in the middle, thin at the edge, falling as dust"""
    q = _r.Random(11); it = []
    for k in range(n):
        a, d, h = q.uniform(0, 6.283), 3.6 * math.sqrt(q.random()), q.uniform(-0.3, 2.6); s_ = q.uniform(0.10, 0.26); f0 = f + int(q.uniform(0, 5))
        it.append(P("ball", [x, y, z], [s_, s_ * 0.9, s_], "#fbf6ea", opacity=round(q.uniform(0.22, 0.5), 2), detail=2, noShadow=True, noCollide=True, soft=True, show=[f0, f0 + 24 + k % 14], anim={"f0": f0, "f1": f0 + 24 + k % 14, "ease": "easeOutCubic", "from": {"pos": [0, 0, 0], "scale": [2.6, 2.4, 2.6]}, "to": {"pos": [round(d * math.cos(a), 2), round(h, 2), round(0.6 * d * math.sin(a) + 0.8, 2)], "scale": [0.25, 0.25, 0.25]}}))
    return it + [P("box", [x, y, z], [w, w, w], "#ffffff", glow=0.2, noShadow=True, noCollide=True, show=[f, f + 30], anim={"f0": f, "f1": f + 30, "ease": "easeOutCubic", "from": {"pos": [0, 0, 0]}, "to": {"pos": [round(q.uniform(-4.6, 4.6), 2), round(q.uniform(-2.2, 3.0), 2), round(q.uniform(-0.5, 4.5), 2)]}}) for k in range(120) for w in [round(q.uniform(0.04, 0.1), 3)]]
def FALLHAT(f0, f1):
    a, b = (BKX + 0.9, 15.0, BKZ + 3.0), (BKX + 0.5, 3.1, BKZ + 2.6); m = f0 + round((f1 - f0) * 0.72)
    return [dict(i, show=[f0, 10 ** 5]) for i in TUMBLE(HAT(*a), f0, f1, tuple(b[k] - a[k] for k in range(3)), (0, 1.5, 0), ease="easeInQuad")]
S("baker", at(32), H_, [FACES(CHAR("baker", BKX, BKZ, 6, "neutralTalk", clips=[AT("stuff", -2), AT("sneeze", sn - 1)], blink=False), (0, "holdBreath"), (sn - 1, "mouthSmall"), (sn + 6, "eyesClosedTalk"), (sn + 14, "scream"), (sn + 20, "hollowShock")) | {"show": [-5, hit + 1]}],
  path([((1.5, 5.6, 14.6), (0.2, 4.9, 0)), ((0.9, 5.4, 12.8), (0.2, 4.9, 0))], WIDE, ease="easeInOutSine", shake=S4["shake"]),
  heave=S4["heave"], vfx=NIGHT(4, [(0, 1, 6), (0, 11, 6)], lit=False, heave=S4["heave"]) + [SKYN([120, 300, -640, 90]), props(BAKERY(), FALLHAT(nw_ - 2, hatl), FLOUR(BKX, 3.4, BKZ + 2.4, sn + 14), FLOUR(BKX, 3.0, BKZ + 2.4, hit, 90)),
    LAMPL(-1.2, 5.4, 4.6, 70, 13, "#ffc080"), FACELIGHT(2.6, 6.6, 9.0, 95, "#ffdcb0"), LAMPL(-7, 16, -12, 200, 30, "#7aa0ff"),
    STALK(size=17, quick=[[hit - 9, hit + 3], [nw_ - 4, nw_ + 12]], idle=0.3, head=[[0, 6, 60, -30]], look=[[0, 40, 0, 0]], mouth=[[0, 0]], body=[[0, 8, 46, -34]], hands=[[[-60, 1.5, 34, 2], [hit - 8, 1.5, 30, 2], [hit, 0.6, 3.6, 2.2], [nw_ - 3, 0.6, 3.6, 2.2], [nw_ + 9, 2.0, 32, -4], [L4, 2.0, 40, -8]], [[0, 24, 0.8, -26]]], feet=[[[0, -14, -46, -110]], [[0, 26, -46, -110]]])],
  sfx=[snd("sneeze", at=sn - 5, gain=10), *S4["sfx"], snd("whoosh_short", at=hit - 6, gain=-2), snd("whoosh_air", at=nw_ - 2, gain=-4), snd("pop_soft", at=hatl, gain=0)], dress=False, shadow={"focus": [0, 0, 0], "extent": 20}, allowTouch=[["baker", "COUNTER"]])   # his hands knead on the counter, then he falls face first into the flour
# ---- 5. "And tonight, I got the hiccups. Hic. Its head turned.": steps, silence, and then the head comes round. The body does not.
at(42); hc = lf(48) + 1; LA = fr(52) - fr(42); sp_ = lf(49) - 4; zA = lambda f: -11.4 + 0.3 * f; T0 = zA(hc); YG = -5
STEPA = [(5, 1.0), (20, 0.55), (35, 1.0), (47, 0.3)]; SA = STOMPS(STEPA)          # hand, foot, hand, foot; the hands carry him
GA = lambda x, ph, reach: GAIT(x, ph, reach, zA, hc + 3, YG)
S("turn", at(42), H_, [KIT(2.6, -16.5, 0, "hollowShock", [], [AT("breatheIn", -30), AT("jolt", 5), AT("jolt", 35), AT("hic", hc)], talk=None, blink=False)],
  path([((0.4, 5.4, -26.0), (0.4, 24.0, 40)), ((0.3, 5.6, -24.6), (1.4, 25.5, 40))], WIDE, ease="easeInOutSine", shake=SA["shake"] + [{"f0": sp_ + 1, "f1": sp_ + 8, "ampDeg": [0.35, 0.35], "mode": "alt", "decay": 0.8}]),
  heave=SA["heave"], vfx=NIGHT(24, [(2.6, -16.5, 3), (0, -24, 5)], lit=False, heave=SA["heave"]) + [SKYN([70, 395, 760, 125], count=900), RIM(2.6, -26, 70), LAMPL(6, 8, -25, 60, 14, "#a8c0ff"), LAMPL(14, 58, 22, 900, 70, "#a8c0ff"),
    STALK(size=27, turn=[90, -21, 0, 58], quick=[[hc, hc + 6], [sp_, sp_ + 16]], head=[[-60, 0, 47, zA(-60) + 27], [hc, 0, 47, T0 + 27], [sp_ - 1, 0, 47, T0 + 27], [sp_ + 9, 1, 50, T0 + 26], [LA + 10, 5, 47, T0 + 25]],
      look=[[-60, 12, 0, 0], [sp_, 12, 0, 0], [sp_ + 5, 6, 88, 0], [sp_ + 14, 6, 88, 0], [LA, 8, 90, 26], [LA + 40, 8, 90, 28]], mouth=[[0, 0]], body=[[-60, 0, 42, zA(-60)], [hc, 0, 42, T0], [hc + 12, 0, 40, T0 + 1.5], [LA, 0, 39, T0 + 2]],
      hands=[GA(-10, 5 / 60, 15), GA(11, 35 / 60, 15)], feet=[GA(-9, 47 / 60, -26), GA(10, 20 / 60, -26)]),
    props(*[PUFF(round(zA(f) + r - 21, 1), YG + 2.5, 50 - x, f, 14, "#8a94b4", 1.7 * a + 0.3, 9 * a, 2.2 * a, 30) for (f, a), x, r in zip(STEPA, (-10, 10, 11, -9), (15, -26, 15, -26))])],
  sfx=SA["sfx"] + [snd("m_breath", at=8, gain=-3), snd("m_neck", at=sp_, gain=11), snd("m_click", at=sp_ + 12, gain=6)], dress=False, shadow={"focus": [0, 0, 0], "extent": 50})
# ---- 6. "I held my nose. Hic.": home, back to us, cheeks full; and then something lands on the house
at(52); nh = lf(53); h6 = lf(56); L6 = fr(57) - fr(52); th6 = h6 + 14; S6 = STOMPS([(th6, 1.0)])
S("nose", at(52), I_, [FACES(KIT(-0.3, 3.2, 6, "holdBreath", y=0.17, clips=[AT("breatheIn", -30), AT("pinchNose", nh - 2), AT("hicOff", h6), AT("lookUp", th6 + 3)], **KROOM), (0, "holdBreath"), (h6 - 1, "scream"), (th6 + 2, "worried"), (th6 + 8, "scream"))],
  path([((0.9, 5.2, 9.6), (-0.1, 5.0, 1)), ((0.5, 5.0, 8.8), (-0.1, 5.3, 1))], WIDE, ease="easeInOutSine", shake=S6["shake"]),
  heave=S6["heave"], vfx=INWORLD(6, FACELIGHT(1.6, 6.4, 8.6, 150, "#e6e2ff", 12), LAMPL(0, 3.2, -9, 150, 20, "#7aa0ff"), props(CEILDUST([th6, th6 + 3], 54)), heave=S6["heave"]),
  sfx=[*S6["sfx"], snd("creak", at=th6 + 6, gain=0)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 7. "It was on my roof.": outside: it sits on the little house like a spider, and its head comes down over the edge
at(57); rf = lf(61); L7 = fr(62) - fr(57); HX, HZ = 0.0, -7.0
S("roof", at(57), H_, [], path([((5.4, 3.0, 17.0), (0.4, 9.6, -6)), ((3.8, 3.0, 14.4), (0.6, 9.8, -6))], WIDE, ease="easeOutSine", shake=[{"f0": rf, "f1": rf + 9, "ampDeg": [0.6, 0.4], "mode": "alt", "decay": 0.8}]),
  vfx=NIGHT(7, [(0, -7, 8), (0, 6, 6)], lit=False) + [SKYN([66, 250, -640, 150], count=700), props(TAG([dict(i, **({"glow": 0.0} if i.get("glow") else {})) for i in CHALET(HX, HZ, 10, 7, 4.8, 0, seed=2, wall="#d09a5c", roof="#c0603c")])),
    STALK(size=10.5, idle=0.8, quick=[[rf - 2, rf + 6]], head=[[-60, 6, 21, -5], [0, 4.8, 19.4, -2.6], [rf - 3, 3.4, 17.2, -0.6], [rf + 5, 2.2, 13.0, 0.8], [L7 + 10, 2.0, 12.4, 1.0]], look=[[-60, 10, 30, 0], [0, 20, 26, 0], [rf - 3, 30, 16, 8], [rf + 5, 22, 10, 24], [L7 + 10, 20, 10, 28]], mouth=[[0, 0.1], [rf, 0.15], [L7, 0.6]], body=[[-60, 0, 20, -12], [L7, 0, 19, -11]],
      hands=[[[0, -5.0, 8.4, -3.0]], [[0, 6.2, 8.4, -2.8]]], feet=[[[0, -8.0, 9.0, -13]], [[0, 8.4, 9.0, -13]]]),
    props([P("box", [HX + _r.Random(k).uniform(-5, 6), 8.4, HZ + 4.6], [0.5, 0.12, 0.4], "#8a4028", rotY=k * 40, noCollide=True, show=[k * 3 % 20, 60], anim={"f0": k * 3 % 20, "f1": k * 3 % 20 + 15, "ease": "easeInQuad", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [0.4, -8.1, 1.6], "rot": [260, 40, 120]}}) for k in range(12)]),
    LAMPL(-9, 20, 2, 330, 34, "#7aa0ff"), LAMPL(5, 9.0, 9.5, 85, 20, "#ffd8b0"), LAMPL(11, 26, -4, 260, 34, "#a8c0ff")],
  sfx=[snd("m_claw", at=0, gain=0), snd("creak", at=2, gain=0), snd("m_neck", at=rf - 2, gain=6), snd("m_click", at=rf + 6, gain=6)], dress=False, shadow={"focus": [0, 4, -7], "extent": 24})
# ---- 8. "Grandma stuffed a whole loaf of bread in my mouth."
at(62); st = lf(63); L8 = fr(72) - fr(62); KY = 58; LY = 82; dx, dz = math.sin(math.radians(LY)), math.cos(math.radians(LY)); KX, KZ = -2.2, 2.6; GX, GZ = KX + 4.5 * math.sin(math.radians(98)), KZ + 4.5 * math.cos(math.radians(98)); MY = 4.30
P8 = [lf(65), lf(66) + 3, lf(68), lf(71)]; D8 = [3.55, 2.15, 1.75, 1.45, 1.15]                      # how far the middle of the loaf is from his head: in one shove, then deeper and deeper
S("bread", at(62), I_, [FACES(KIT(KX, KZ, KY, "scream", (), [AT("armsOff", 0)], **KROOM), (0, "scream"), (st + 5, "holdBreath")), FACES(CHAR("gran", GX, GZ, -74, "grittedAngry", clips=[AT("stuff", st - 60)], blink=False), (0, "grittedAngry"))],
  path([((1.4, 5.3, 12.2), (0.4, 4.6, 1.5)), ((0.8, 5.2, 10.2), (0.0, 4.6, 1.5))], WIDE, ease="easeInOutSine", shake=[{"f0": st + 3, "f1": st + 10, "ampDeg": [0.5, 0.4], "mode": "alt", "decay": 0.75}]),
  vfx=INWORLD(8, FACELIGHT(-1.2, 6.4, 9.4, 150, "#ffe6d0", 14), LAMPL(0, 3.2, -9, 150, 20, "#7aa0ff"), props(MOVES(LOAF(KX, MY, KZ, LY, 3.0, 0.56), [(st - 3, D8[0] * dx, 0, D8[0] * dz), (st + 4, D8[1] * dx, 0, D8[1] * dz)] + [k_ for f_, a_, b_ in zip(P8, D8[1:], D8[2:]) for k_ in ((f_, a_ * dx, 0, a_ * dz), (f_ + 5, b_ * dx, 0, b_ * dz))])),
    props(CEILDUST([4, 34], 26)), STALK(size=13.5, idle=0.4, head=[[0, 0, 60, -40]], look=[[0, 0, 0, 0]], mouth=[[0, 0]], body=[[0, 4, 34, -30]], hands=[[[-60, 2.4, 17, -10.4], [18, 2.4, 16, -10.4], [44, 2.2, 9.6, -10.6], [L8, 2.2, 8.4, -10.6]], [[0, 26, 3, -16]]], feet=[[[0, 18, -46, -120]], [[0, 46, -46, -120]]])),
  sfx=[snd("pop", at=st + 3, gain=2), *[snd("pillow", at=f_ + 1, gain=0) for f_ in P8], snd("creak", at=30, gain=-4)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 9. "Ten seconds. Twenty.": the loaf in his face, he goes purple, long fingers feel their way down the glass behind him
def FACELOAF(x, z, yaw, y=MY, d=1.35): a = math.radians(yaw + 44); return LOAF(x + d * math.sin(a), y - 0.06, z + d * math.cos(a), yaw + 44, 2.7, 0.5)
at(72); tw = lf(74); L9 = fr(75) - fr(72); K9 = (-1.3, 3.0, 24)
S("purple", at(72), I_, [FACES(KIT(*K9, "holdBreath", (), [AT("armsOff", 0)], **KROOM), (0, "holdBreath")) | {"tint": {"color": PURPLE, "keys": [[2, 0], [L9, 1]]}}],
  path([((0.9, 5.4, 11.0), (0.2, 5.0, 1.0)), ((0.6, 5.2, 9.2), (0.1, 5.0, 1.0))], WIDE, ease="easeInOutSine"),
  vfx=INWORLD(9, FACELIGHT(1.6, 6.4, 8.6, 150, "#e6e2ff", 12), *WINL, props(FACELOAF(*K9)), LAMPL(4.6, 6.4, -7.6, 34, 9, "#b8c8ff"),
    STALK(size=13.5, idle=0.5, head=[[0, 4, 40, -22]], look=[[0, 0, 0, 0]], mouth=[[0, 0]], body=[[0, 6, 34, -30]], hands=[[[-60, 2.2, 8.4, -10.6], [6, 2.2, 8.4, -10.6], [22, 3.0, 9.8, -11.2], [34, 2.6, 5.4, -10.4], [L9, 2.6, 4.8, -10.4]], [[0, 26, 3, -16]]], feet=[[[0, 18, -46, -120]], [[0, 46, -46, -120]]])),
  sfx=[snd("clock_tick", at=0, gain=-2), snd("clock_tick", at=15, gain=-2), snd("clock_tick", at=30, gain=-2), snd("clock_tick", at=45, gain=-2), snd("m_claw", at=26, gain=-4)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
CALLOUT(72, "10", "number", sub="SECONDS", y=0.14, dur=fr(74) - fr(72) - 1); CALLOUT(74, "20", "number", sub="SECONDS", y=0.14)
# ---- 10. "Then it stopped at my window. And smiled. Hic.": steps, claws, the face from the side, all the teeth; the loaf shoots out of his mouth
at(75); ww = lf(80); sm = lf(82) + 1; h2 = lf(83); LB = fr(84) - fr(75); SB = STOMPS([(0, 0.6), (lf(77) + 3, 1.0)]); K10 = (-2.0, 3.0, 12); FL = FACELOAF(*K10, MY + 0.17)
SHOT_ = TUMBLE(FL, h2 + 1, h2 + 17, (7.0, 1.5, 0.3), (0.5, 0.25, 1.25), ease="linear")         # across the room, past the face in the window, never into the lens
S("window", at(75), I_, [FACES(KIT(*K10, "holdBreath", (), [AT("armsOff", 0), AT("hicOff", h2)], **KROOM), (0, "holdBreath"), (h2 - 1, "scream")) | {"y": 0.17, "tint": {"color": PURPLE, "keys": [[0, 1], [h2, 1], [h2 + 8, 0.25]]}}],
  path([((0.5, 5.4, 11.2), (0.3, 5.4, 0)), ((0.4, 5.4, 9.2), (0.2, 5.7, 0))], WIDE, ease="easeInOutSine", shake=SB["shake"] + [{"f0": h2 + 2, "f1": h2 + 30, "ampDeg": [0.55, 0.55], "mode": "random", "decay": 0.92}]),
  heave=SB["heave"], vfx=INWORLD(20, LAMPL(1.0, 8.4, -2.6, 70, 15, "#d8e4ff"), FACELIGHT(-0.6, 6.4, 8.8, 140, "#e6e2ff", 11), *WINL, props(CEILDUST([2, 10], 44), [dict(i, show=[-50, h2 + 1]) for i in FL], [dict(i, show=[h2 + 1, h2 + 17]) for i in SHOT_]), LAMPL(-4.0, 6.6, -7.8, 42, 8, "#b8c8ff"),
    STALK(size=13.5, idle=0.55, quick=[[h2, h2 + 8]], head=[[-10, 17, 12.5, FZ - 1], [12, 17, 12.5, FZ - 1], [50, 3.6, 8.2, FZ], [sm + 4, 1.5, 7.3, FZ + 0.6], [h2, 1.4, 7.2, FZ + 1.2], [h2 + 5, 0.9, 6.4, FZ + 2.6], [LB + 10, 0.6, 6.2, FZ + 3.1]],
      look=[[0, 6, -46, -24], [26, 6, -40, -22], [54, 5, -8, -10], [sm + 6, 3, -4, 12], [h2 - 3, 2, -4, 19], [h2 + 4, 0, -6, -12], [LB + 10, 0, -5, -19]], mouth=[[0, 0], [sm - 4, 0], [sm + 14, 0.85], [h2, 0.9], [h2 + 5, 1]],
      body=[[0, 24, 30, -44], [14, 24, 30, -44], [64, 8, 27, -40], [h2, 6, 26.5, -39], [h2 + 8, 5, 25, -37]], hands=[[[0, -6, -1, -15], [8, -6, 2, -15], [16, -3.2, 7.4, -13], [ww + 2, -1.4, 4.6, -11.9]], [[0, 26, 3, -16], [32, 26, 3, -16], [46, 16, 9, -14], [56, 8.6, 5.4, -12]]], feet=[[[0, 18, -46, -120]], [[0, 46, -46, -120]]]), heave=SB["heave"]),
  sfx=SB["sfx"] + [snd("m_claw", at=ww + 1, gain=2), snd("m_breath", at=ww + 9, gain=1), snd("m_jaw", at=sm + 3, gain=9), snd("m_scream", at=h2 + 4, gain=9), snd("whoosh_short", at=h2 + 2, gain=-4)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 21. "I threw my frying pan": off the hook, back over the head, straight through the glass
at(84); th = lf(85); rl = th + 11; L21 = fr(89) - fr(84); r21 = _r.Random(3)
PX, PZ_ = 2.6, 1.4; HOLE = (3.0, 7.2, RZ_)
SHARDS = [P("cyl", [HOLE[0] + r21.uniform(-1.5, 1.5), HOLE[1] + r21.uniform(-1.4, 1.4), HOLE[2] + 0.2], [w, 0.035], "#d4ecfa", segments=3, rough=0.04, glow=0.12, opacity=0.6, rotX=r21.uniform(40, 130), rotY=r21.uniform(0, 180), rotZ=r21.uniform(-40, 40), noShadow=True, noCollide=True, soft=True, show=[rl + 5, 999], anim={"f0": rl + 5, "f1": rl + 28, "ease": "in", "from": {"pos": [0, 0, 0], "rot": [0, 0, 0]}, "to": {"pos": [r21.uniform(-2.6, 2.6), -6.6, r21.uniform(0.4, 3.4)], "rot": [r21.uniform(-300, 300), 0, r21.uniform(-300, 300)]}}) for w in [abs(r21.gauss(0.1, 0.2)) + 0.05 for _ in range(48)]]
def FLYPAN(a, b, f0, f1, turns=(1.5, 0.25, 0.5), ease="linear", **kw): return [dict(i, noCollide=True, show=[f0, f1 + 1], **kw) for i in TUMBLE([dict(j, pos=[j["pos"][0], j["pos"][1], j["pos"][2]]) for j in WALLPAN(*a)], f0, f1, tuple(b[k] - a[k] for k in range(3)), turns, ease)]
S("throw", at(84), I_, [FACES(KIT(PX, PZ_, 176, "scream", (), [AT("stance", 0), AT("throwFar", th)], talk=None, blink=False, prop="pan", propUntil=rl), (0, "scream"))],
  path([((-1.6, 5.6, 11.4), (1.6, 5.8, -4)), ((-1.2, 5.8, 9.8), (1.9, 6.2, -4))], WIDE, ease="easeOutSine", shake=[{"f0": rl + 4, "f1": rl + 12, "ampDeg": [0.8, 0.6], "mode": "alt", "decay": 0.75}]),
  vfx=[dict(v, items=[i for i in v["items"] if i.get("name") != "PAN"]) if v["type"] == "props" else v for v in INWORLD(21, LAMPL(-1.0, 8.4, -2.6, 60, 15, "#d8e4ff"), LAMPL(4.4, 8.0, 8.0, 210, 14, "#dfe2ff"), *WINL)] + [ATWIN([[0, -1.6, 6.6, FZ + 2.7], [rl, -1.6, 6.6, FZ + 2.4], [rl + 9, -1.2, 7.4, FZ + 1.0]], [[0, 2, 10, -8], [rl + 3, 2, 10, -8], [rl + 10, -6, 150, 0]], [[0, 1]]), props(FLYPAN((PX + 1.2, 6.0, PZ_ - 1.6), (3.6, 11.5, -30), rl, rl + 14), SHARDS)],
  sfx=[snd("whoosh_short", at=th + 8, gain=0), snd("glass_break", at=rl + 5, gain=0)], dress=False, shadow={"focus": [0, 2, 0], "extent": 16})
# ---- 22. "as far as I could": the pan sails across the moon, high over the village
at(89); L22 = fr(94) - fr(89); Q0, Q1 = (-3, 25, -14), (6, 33, 44)
S("sail", at(89), H_, [], {"fov": WIDE, "keys": [{"f": 0, "pos": [13, 34, -1], "target": [-4, 23, -15]}, {"f": L22, "pos": [16, 31, 30], "target": [5.4, 33.6, 44], "ease": "linear"}]},
  vfx=NIGHT(22, [], lit=False) + [SKYN([-430, 235, 640, 120], count=900), props([dict(i, noCollide=True) for i in TUMBLE(WALLPAN(*Q0, 1.7), 0, L22, tuple(Q1[k] - Q0[k] for k in range(3)), (2.5, 0.5, 1.0), "linear")]), LAMPL(8, 34, -4, 520, 40, "#c8d8ff"), LAMPL(16, 38, 34, 620, 40, "#c8d8ff"), LAMPL(-10, 22, -18, 500, 40, "#8fb0ff")], sfx=[snd("whoosh_air", at=0, gain=-2)], dress=False, allowTouch=[["world", "bare"]])   # the pan flies out over the empty valley
# ---- 23. "Clang!": far away, on bare rock (we look away from the village, over his knees)
at(94); L23 = fr(95) - fr(94); r23 = _r.Random(9)
ROCKS23 = [P("ball", [r23.uniform(-9, 9), 0.1, 34 + r23.uniform(-5, 12)], [r23.uniform(0.5, 1.9), r23.uniform(0.4, 1.2), r23.uniform(0.5, 1.7)], ("#8a8c98", "#747684", "#9a9ca8")[k % 3], detail=2, flat=True, rotY=k * 40, noCollide=True) for k in range(26)] + [P("ball", [0.2, 0.3, 32], [2.9, 1.5, 2.3], "#8a8c98", detail=3, tex={"kind": "stone", "tile": 2}, noCollide=True)]
_SP = SPARKS([0.3, 1.9, 31.4], 0, 46, 14); _SP = [_SP] if isinstance(_SP, dict) else _SP
S("clang", at(94), H_, [], path([((3.4, 2.3, 21.5), (0.2, 2.8, 32)), ((3.0, 2.5, 22.6), (0.2, 3.0, 32))], WIDE, shake=IMPACT(0), ease="easeOutQuad"),
  vfx=[GIANT(None, gaze=[[0, 0, 0]]), {**props(FAR), "still": True}, SKYN([-190, 330, 760, 90], count=900), props(ROCKS23, [dict(i, rock={"about": [0.3, 1.5, 31.2], "deg": 17, "period": 7, "both": True, "decay": 12}, noCollide=True) for i in ROT_ITEMS(WALLPAN(0.3, 2.75, 31.2, 1.25), 0.3, 31.2, 180)]), LAMPL(5, 7, 24, 190, 26, "#c8d8ff"), *_SP],
  sfx=[snd("clang", at=0, gain=5), snd("boom", at=0, gain=-10)], dress=False, shadow={"focus": [0, 0, 32], "extent": 18})
CALLOUT(94, "CLANG!", "stamp", y=0.15, rot=-7)
# ---- 14. "And it ran after the pan": it gallops past behind the village on all fours, sideways across the moon; every landing kicks the ground
at(95); L24 = fr(101) - fr(95); NG = 16; zg = lambda f: -46 + 2.3 * f; SG = STOMPS([(1, 0.9), (9, 0.5), (17, 1.0), (25, 0.5), (33, 0.8), (41, 0.35)])
def GALLOP2(x, ph, reach, up=13):
    """hands and feet of a gallop: on the ground for 40 % of the beat, then thrown far forward"""
    o = []
    for k in range(-3, L24 // NG + 3):
        f0 = (k + ph) * NG; a, b = zg(f0) + reach, zg(f0 + NG) + reach; o += [[round(f0, 1), x, YG, round(a, 1)], [round(f0 + NG * 0.4, 1), x, YG, round(a, 1)], [round(f0 + NG * 0.7, 1), x * 1.1, YG + up, round(a + (b - a) * 0.5, 1)]]
    return o
RF = range(-60, L24 + 6, 2)
S("runs", at(95), H_, [KIT(3.0, -16.5, 0, "hollowShock", [], [AT("breatheIn", -30), AT("jolt", 1), AT("jolt", 17), AT("jolt", 33)], talk=None, blink=False), CHAR("gran", -3.6, -17.0, 0, "hollowShock", clips=[AT("breatheIn", -30), AT("jolt", 2), AT("jolt", 18), AT("jolt", 34)], blink=False)],
  path([((0.4, 5.6, -26.5), (-2.0, 21.0, 40)), ((0.4, 5.6, -26.0), (4.0, 21.5, 40))], WIDE, ease="easeInOutSine", shake=SG["shake"]),
  heave=SG["heave"], vfx=NIGHT(24, [(3, -16.5, 3), (-3.6, -17, 3), (0, -24, 5)], lit=False, heave=SG["heave"]) + [SKYN([40, 360, 760, 135], count=900), RIM(3, -26, 70), LAMPL(6, 8, -25, 60, 14, "#a8c0ff"), LAMPL(14, 58, 22, 900, 70, "#a8c0ff"), LAMPL(-20, 40, 20, 500, 60, "#a8c0ff"),
    STALK(size=24, turn=[90, -21, 0, 58], idle=0.2, quick=[[-60, 999]], head=[[f, 0, round(33 + 3.5 * math.sin(f * 0.393 + 0.6), 2), round(zg(f) + 31, 1)] for f in RF], look=[[f, round(6 + 9 * math.sin(f * 0.393), 1), 0, 0] for f in RF], mouth=[[0, 0.9]], body=[[f, 0, round(33 + 4.5 * math.sin(f * 0.393 + 1.8), 2), round(zg(f), 1)] for f in RF], hands=[GALLOP2(-9, 0.06, 20), GALLOP2(10, 0.2, 24)], feet=[GALLOP2(-9, 0.56, -20), GALLOP2(10, 0.68, -16)]),
    props(*[PUFF(round(zg(f_) + r_ - 21, 1), YG + 2.5, 50, f_, 12, DUSTC, 1.8 * a_, 8 * a_, 2.4 * a_, 24) for (f_, a_), r_ in zip([(1, 0.9), (9, 0.5), (17, 1.0), (25, 0.5), (33, 0.8)], (20, -18, 22, -18, 22))])],
  sfx=SG["sfx"] + [snd("m_breath", at=0, gain=2)], dress=False, shadow={"focus": [0, 0, 0], "extent": 50})
# ---- 25. "Everybody breathed out": one white cloud over the whole street, the lamps come back
at(101); ex = lf(102); L25 = fr(104) - fr(101)
OUT = [("kit", 0.0, 4.6, 0), ("gran", -4.4, 1.6, 14), ("farmer", 4.6, 0.6, -14), ("girl", -2.6, -2.8, 8), ("smith", 3.0, -5.4, -8), ("elder", -7.0, -4.6, 20)]
S("breatheout", at(101), V_, [CHAR(w, x, z, y_, "holdBreath", clips=[AT("breatheIn", -30), AT("breatheOut", ex + k)], **({"scale": 0.84} if w == "girl" else {})) | {"faces": [{"f": 0, "v": "holdBreath"}, {"f": ex + k, "v": "mouthSmall"}, {"f": ex + k + 16, "v": "happyArcs"}]} for k, (w, x, z, y_) in enumerate(OUT)],
  path([((0.9, 6.0, 20.6), (0, 5.4, -4)), ((0.6, 5.4, 16.8), (0, 5.2, -4))], WIDE, ease="easeOutCubic"),
  vfx=LIGHTUP(NIGHT(25, [(x, z, 3) for _, x, z, _y in OUT] + [(0, 12, 5)], heave=None, eyes=1, brow=1, gaze=[[0, 0, -24]]), ex + 4) + [SKYN([-120, 250, -640, 70]), props(*[BREATHS(x + (0.75 if k % 2 else -0.75), 4.25 * (0.84 if w == "girl" else 1), z + 0.9, 74 if k % 2 else -74, ex + k, 12, 0.85, go=2.7) for k, (w, x, z, y_) in enumerate(OUT)]), FACELIGHT(2, 7.2, 12, 60)],
  crowds=[HOLDERS([-12, -30, 12, -13], 9, 12, 0, HOUSE_BUSY, mood="calm")], sfx=[snd("breath_out", at=ex, gain=2)], dress=False)
# ---- 16. "Except the giant.": everybody else breathes. He is still blown up like a balloon, his eyes still up
at(104); L16 = fr(107) - fr(104)
S("except", at(104), H_, [], path([((-3.6, 7.0, -4.0), (-0.4, 19.0, -64)), ((-3.0, 7.4, -9.5), (-0.3, 18.6, -64))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(26, [(0, -30, 4), (0, -14, 5), (-12, -33, 4), (12.5, -34, 4)], heave=None, eyes=1, brow=1, gaze=[[0, 0, -26], [8, -16, -26], [20, 16, -26], [L16, 14, -26]], puff=[[0, 1]]) + [SKYN([150, 330, -700, 80], count=300), LAMPL(-3, 13.0, -40, 420, 30, "#9ab4ff"), LAMPL(9, 14, -36, 330, 50, "#8fb0ff")], sfx=[snd("clock_tick", at=2, gain=-4), snd("clock_tick", at=17, gain=-4)], dress=False)
# ---- 26. "Except the giant. He looked at me and whispered: there are two": one long push-in, no cut
at(107); gi = 0; lk = lf(108); m = [lf(113), lf(114), lf(115)]; L26 = fr(116) - fr(107)
S("whisper", at(107), H_, [KIT(0.0, -30.5, 174, "worried", [], [AT("headTip", gi), AT("tremble", m[0])], talk=None)],
  path([((3.0, 5.0, -11.0), (0.0, 13.6, -64)), ((1.8, 5.0, -23.0), (0.3, 11.6, -64))], WIDE, ease="easeInOutSine"),
  vfx=NIGHT(27, [(0, -30, 4), (3, -20, 4)], heave=None, eyes=[[0, 1], [m[0] - 4, 0.86]], brow=1, gaze=[[0, 0, -24], [lk, 0, -24], [lk + 7, 0, 25], [m[2] + 8, 0, 25], [m[2] + 13, 0, -26]], puff=[[0, 1], [m[0] - 9, 1], [m[0] - 2, 0]], nod=[[lk, 0], [lk + 9, 7]], lean=[[lk, 0], [m[0], 6]], mouth=[[m[0] - 3, 0], [m[0] + 3, 0.85], [m[0] + 10, 0.7], [m[1] - 3, 0.12], [m[1] + 3, 0.7], [m[1] + 10, 0.55], [m[2] - 3, 0.1], [m[2] + 4, 1], [m[2] + 14, 0.8], [m[2] + 22, 0.05]]) + [SKYN(count=300), RIM(1.5, -30, 230), LAMPL(0.5, 13.0, -41, 330, 27, "#9ab4ff"), LAMPL(-6, 10, -34, 540, 60, "#8fb0ff")], sfx=[snd("breath_out", at=m[0] - 8, gain=-6), snd("rumble", at=m[0] - 4, gain=-12)], dress=False)
# ---- 27. "And then, the sky blinked."
at(116); op = lf(120) - 2; END = 16
S("blink", at(116), H_, [KIT(0, 4, 180, "hollowShock", [], [AT("lookUp", 4), AT("gasp", op + 2)], talk=None)], path([((0.8, 2.6, 14.5), (0, 30, -30)), ((0.8, 2.6, 13.6), (0, 30, -30))], WIDE, ease="linear"),
  vfx=NIGHT(28, [(0, 4, 4), (0, 12, 5)], lit=False) + [SKYN(count=140), RIM(0, 1, 260), {"type": "skyeyes", "pos": [0, 150, -80], "span": [420, 300], "main": [2, -44, 78], "drop": -62, "target": [0, 3, 14], "open": [[op - 6, 0], [op, 0.16], [op + 5, 1], [op + 10, 1], [op + 13, 0.0], [op + 15, 0.0], [op + 19, 1]], "seen": [[op - 14, 0], [op - 4, 1]], "pin": [[0, 0.2], [op + 5, 0.2], [op + 9, 0.9]], "gaze": [[0, 0.0, -0.05]]}], sfx=[snd("boom", at=op, gain=2), snd("rumble", at=max(0, op - 20), gain=-4)], dress=False)

for s_ in shots:
    for v_ in s_["vfx"]:
        if v_["type"] == "giant": v_["heave"] = s_.get("heave")
story = {"audio": "audio/hiding2.wav", "names": ["Klerk"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
