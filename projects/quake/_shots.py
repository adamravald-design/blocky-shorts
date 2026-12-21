# ==== quake: "China built an earthquake detector 1,900 years ago."  Ancient Genius lane (2026-12-21).
# A Han-dynasty palace court in loess country (HAN_PALACE, new world). Klerk faceplants beside Zhang Heng's bronze seismoscope:
# eight dragons round a bronze jar, a ball in each mouth, a toad under each with its mouth open. The ground shakes, one ball
# drops - CLANG - into the toad, pointing at the quake. 138 AD: a ball drops, nobody feels a thing, the court laughs ("fraud"),
# days later a rider arrives: a huge quake hundreds of km to the west. Officials sheepish; Europe: 1,500 years later.
D = "han"
JX, JZ = 0.0, -4.0                         # the seismoscope
KX, KZ = -2.5, 6.5                         # where Klerk lands (head toward +z, away from the jar)
PY = 0.5                                   # top of the jar's stone plinth
AV = [(JX, JZ, 7), (KX, KZ + 2, 4)]
WEST = 4                                   # the dragon pointing west (-x): k * 45 deg, k = 4
DRAGON_C, TOAD_C, BALL_C = "#c8a458", "#a8884a", "#f0c860"
BRONZE_KW = dict(metal=0.35, rough=0.42)              # low metal: with no environment map high-metal bronze renders near black in the shade

def CLEAR(vfx, zones):
    """drop world props standing in a shot's line of sight: zones = [(x, z, r)]"""
    out = []
    for v in vfx:
        if v.get("type") == "props":
            v = dict(v, items=[i for i in v["items"] if not any((i["pos"][0] - x) ** 2 + (i["pos"][2] - z) ** 2 < r * r for x, z, r in zones)])
        out.append(v)
    return out
def BAR(p0, p1, w=0.4, color=DRAGON_C, **kw):
    dx, dy, dz = (p1[i] - p0[i] for i in range(3)); L = math.sqrt(dx * dx + dy * dy + dz * dz)
    return P("box", [(p0[i] + p1[i]) / 2 for i in range(3)], [L + w * 0.6, w, w], color, rotY=math.degrees(math.atan2(-dz, dx)), rotZ=math.degrees(math.asin(dy / L)), **kw)
def _rad(k):
    a = math.radians(k * 45); return math.cos(a), math.sin(a), -math.sin(a), math.cos(a)        # radial (x, z), tangent (x, z)
def AT_R(k, r, y, t=0.0, x=JX, z=JZ):
    cx, cz, tx, tz = _rad(k); return [round(x + cx * r + tx * t, 3), y, round(z + cz * r + tz * t, 3)]
def BALL_START(k): return AT_R(k, 4.3, PY + 4.3)
def BALL_END(k): return AT_R(k, 4.3, PY + 1.8)
def SEISMO(x=JX, z=JZ, drops=None, jaw_open=None):
    """Zhang Heng's seismoscope (132 AD): a bronze wine-jar shape with a domed lid on a stone plinth, eight dragons crawling down
    its shoulder (one per direction), each holding a bronze ball in its jaws, eight squatting toads below with their mouths open.
    drops = {k: (f0, f1)}: dragon k's ball falls during local frames f0..f1 into its toad (negative = already dropped).
    jaw_open = {k: f}: that dragon's lower jaw drops open at frame f."""
    drops = drops or {}; jaw_open = jaw_open or {}
    B = dict(BRONZE_KW)
    it = [P("cyl", [x, PY / 2, z], [5.8, PY, 6.0], "#8e887c", tex={"kind": "stone", "tile": 3}, segments=24),
          P("cyl", [x, PY + 0.25, z], [2.5, 0.5, 2.7], "#a8884a", segments=20, **B),
          P("cyl", [x, PY + 1.6, z], [3.0, 2.2, 2.5], "#b8944e", segments=24, **B),
          P("cyl", [x, PY + 3.6, z], [3.05, 1.8, 3.0], "#b8944e", segments=24, **B),
          P("cyl", [x, PY + 5.1, z], [2.1, 1.2, 3.05], "#b8944e", segments=24, **B),
          P("cyl", [x, PY + 5.9, z], [1.9, 0.4, 2.1], "#a8884a", segments=20, **B),
          P("hemi", [x, PY + 6.1, z], [2.3, 1.3, 2.3], "#b8944e", **B),
          P("cyl", [x, PY + 6.15, z], [2.38, 0.22, 2.38], "#c8a858", segments=24, **B),
          P("ball", [x, PY + 7.55, z], [0.45, 0.5, 0.45], "#c8a858", **B)]
    for yy in (PY + 2.72, PY + 4.5):  # (jar body colour below)                                                       # cast bands
        it.append(P("cyl", [x, yy, z], [3.1, 0.2, 3.1], "#c8a858", segments=24, **B))
    it.append(P("cyl", [x, PY + 3.6, z], [3.08, 0.55, 3.08], "#5a9a7a", segments=24, metal=0.2, rough=0.6))   # green patina frieze
    for k in range(8):
        cx, cz, tx, tz = _rad(k); A = lambda r, y, t=0.0: AT_R(k, r, y, t, x, z)
        ry = math.degrees(math.atan2(-cz, cx))
        # the dragon: a serpentine body down the shoulder, a head pointing out and down, horns, glowing eyes, jaws round a ball
        pts = [A(1.7, PY + 6.6, 0.0), A(2.3, PY + 6.15, 0.28), A(2.85, PY + 5.55, -0.22), A(3.2, PY + 4.95, 0.12)]
        for p0, p1 in zip(pts, pts[1:]): it.append(BAR(p0, p1, 0.46, DRAGON_C, **B))
        it += [P("box", A(3.7, PY + 4.65), [1.15, 0.62, 0.64], DRAGON_C, rotY=ry, rotZ=-14, **B),
               P("box", A(4.25, PY + 4.62), [0.62, 0.3, 0.5], DRAGON_C, rotY=ry, rotZ=-22, **B)]
        for sg in (-1, 1):
            it += [P("box", A(3.35, PY + 5.15, sg * 0.22), [0.7, 0.12, 0.12], "#c8a858", rotY=ry, rotZ=38, **B),
                   P("ball", A(3.95, PY + 4.88, sg * 0.3), [0.1], "#ffd870", glow=0.6)]
        jaw = lambda show=None: P("box", A(4.15, PY + 4.12), [0.56, 0.16, 0.42], DRAGON_C, rotY=ry, rotZ=12, **B, **({"show": show} if show else {}))
        jaw2 = lambda show: P("box", A(4.05, PY + 3.98), [0.56, 0.16, 0.42], DRAGON_C, rotY=ry, rotZ=38, show=show, **B)
        if k in jaw_open: it += [jaw([-10 ** 6, jaw_open[k]]), jaw2([jaw_open[k], 10 ** 6])]
        else: it.append(jaw())
        s, e = A(4.3, PY + 4.3), A(4.3, PY + 1.8)
        if k in drops:
            f0, f1 = drops[k]
            it.append(P("ball", s, [0.27], BALL_C, metal=0.85, rough=0.28, glow=0.08, name=f"ball {k}", noCollide=True,
                        anim={"f0": f0, "f1": f1, "ease": "easeInQuad", "from": {"pos": [0, 0, 0]}, "to": {"pos": [e[i] - s[i] for i in range(3)]}}))
        else:
            it.append(P("ball", s, [0.27], BALL_C, metal=0.85, rough=0.28, glow=0.08, name=f"ball {k}", noCollide=True))   # held in the jaws
        # the toad: squatting, head raised, mouth wide open right under the dragon's ball
        it += [P("ball", A(4.62, PY + 0.55), [0.85, 0.58, 0.8], TOAD_C, **B),
               P("ball", A(4.38, PY + 1.15), [0.62, 0.5, 0.6], TOAD_C, **B),
               P("cyl", A(4.3, PY + 1.6), [0.48, 0.16, 0.42], TOAD_C, segments=14, **B),
               P("cyl", A(4.3, PY + 1.69), [0.36, 0.04, 0.34], "#140e0a", segments=14)]
        for sg in (-1, 1):
            it += [P("ball", A(4.62, PY + 1.52, sg * 0.36), [0.16], "#c8a858", **B),
                   P("box", A(4.02, PY + 0.3, sg * 0.45), [0.26, 0.6, 0.26], TOAD_C, rotY=ry, **B)]
    return it
SEISMO = ASSET(SEISMO)
DROPPED = lambda: SEISMO(drops={WEST: (-12, -2)}, jaw_open={WEST: -20})      # after the 138 AD drop: the west ball sits in its toad

def CUP(s=1.0):
    """a red-and-black Han lacquer ear-cup of wine (held)"""
    return [P("ball", [0, 0, 0], [0.42 * s, 0.22 * s, 0.32 * s], "#a8201c", rough=0.3), P("cyl", [0, 0.12 * s, 0], [0.36 * s, 0.03 * s, 0.26 * s], "#4a1410", rough=0.15, glow=0.05),
            P("box", [0.48 * s, 0.1 * s, 0], [0.16 * s, 0.05 * s, 0.22 * s], "#1a1414"), P("box", [-0.48 * s, 0.1 * s, 0], [0.16 * s, 0.05 * s, 0.22 * s], "#1a1414")]
CUP = ASSET(CUP)
def HORSE(x, z, yaw=0, color="#7a4a2a", mane="#2a1a12"):
    """a blocky bay horse standing, saddled (the rider's, at the gate)"""
    rot = _rot(x, z, yaw); it = []
    def q(lx, y, lz, size, c, **kw):
        px, pz = rot(lx, lz); return P("box", [px, y, pz], size, c, rotY=yaw, **kw)
    it += [q(0, 3.4, 0, [1.5, 1.6, 4.0], color), q(0, 4.5, 2.0, [1.0, 2.2, 1.0], color, rotX=-30, order="YXZ"),
           q(0, 5.4, 2.85, [0.9, 0.8, 1.8], color), q(0, 5.4, 3.75, [0.7, 0.6, 0.3], "#3a2418"),
           q(0, 5.0, 1.8, [0.3, 1.9, 0.9], mane, rotX=-30, order="YXZ"), q(0, 3.6, -2.2, [0.4, 1.6, 0.4], mane, rotX=25, order="YXZ"),
           q(0, 4.25, 0.1, [1.7, 0.35, 1.6], "#a8281e"), q(0, 4.0, 0.1, [1.75, 0.6, 1.3], "#d8b040")]
    for sg in (-1, 1):
        it += [q(sg * 0.3, 6.0, 2.4, [0.15, 0.4, 0.15], color), q(sg * 0.46, 5.55, 3.2, [0.06, 0.12, 0.12], "#101010")]
        for lz in (1.5, -1.5):
            it += [q(sg * 0.5, 1.3, lz, [0.42, 2.6, 0.42], color), q(sg * 0.5, 0.12, lz, [0.48, 0.24, 0.5], "#2a1a12")]
    return it
HORSE = ASSET(HORSE)
MX, MZ = 0.0, 12.0                         # the map table (in the court, south of the jar)
def MAP_TABLE(x=MX, z=MZ, f_crack=None, f_arrow=None):
    """a low lacquered table with a silk map: the Yellow River's bend, mountains, the capital (Luoyang, east) and, in the west,
    the quake: a red crack that pops in, and an arrow from the capital out to it"""
    it = [P("box", [x, 2.0, z], [8.4, 0.3, 5.2], "#3a1a14", rough=0.35)]
    for lx in (-3.8, 3.8):
        for lz in (-2.2, 2.2): it.append(P("box", [x + lx, 0.93, z + lz], [0.4, 1.85, 0.4], "#2a1410"))
    it.append(P("box", [x, 2.18, z], [7.6, 0.04, 4.5], "#ead8b0", tex={"kind": "fabric", "tile": 2, "strength": 0.4}))
    river = [(-3.4, 0.9), (-2.0, 1.4), (-0.6, 1.6), (0.6, 1.1), (1.2, -0.2), (2.2, -0.6), (3.6, -0.3)]
    for (ax, az), (bx, bz) in zip(river, river[1:]):
        L = math.hypot(bx - ax, bz - az)
        it.append(P("box", [x + (ax + bx) / 2, 2.215, z + (az + bz) / 2], [L + 0.1, 0.02, 0.2], "#c8a050", rotY=math.degrees(math.atan2(-(bz - az), bx - ax))))
    for ax, az in [(-2.8, -1.4), (-2.2, -1.0), (-1.6, -1.6), (-0.4, -1.5), (0.4, 0.2), (-1.2, 0.2)]:
        it.append(P("cyl", [x + ax, 2.38, z + az], [0.0, 0.38, 0.32], "#7a6a4a", segments=5, flat=True))
    it += [P("box", [x + 2.7, 2.24, z + 0.6], [0.6, 0.1, 0.6], "#a8201c"), P("box", [x + 2.7, 2.3, z + 0.6], [0.34, 0.06, 0.34], "#e8c060")]   # Luoyang
    if f_crack is not None:
        zig = [(-3.3, -0.2), (-3.0, 0.15), (-2.75, -0.1), (-2.45, 0.25)]
        for (ax, az), (bx, bz) in zip(zig, zig[1:]):
            L = math.hypot(bx - ax, bz - az)
            it.append(P("box", [x + (ax + bx) / 2, 2.24, z + (az + bz) / 2], [L + 0.06, 0.06, 0.12], "#e8302a", glow=0.6,
                        rotY=math.degrees(math.atan2(-(bz - az), bx - ax)), pop=f_crack))
    if f_arrow is not None: it += ARROW([x + 2.3, 2.55, z + 0.5], [x - 2.3, 2.55, z + 0.1], "#e8302a", f=f_arrow, w=0.14, head=0.5)
    return it
MAP_TABLE = ASSET(MAP_TABLE)

WORLD = lambda seed, avoid=AV, **kw: HAN_PALACE(seed, avoid=avoid, **kw)
FILL = lambda pos, light=7, reach=12: {"type": "lamp", "pos": list(pos), "color": "#ffd8a8", "light": light, "reach": reach}   # bounce light on the shaded side of the jar for macros
COURT = lambda seed=1, mood="calm": [crowd([17, -9, 23, 8], 9, "han", 270, seed, mood=mood), crowd([-23, -10, -17, -1], 6, "han", 90, seed + 1, mood=mood)]

# ---------------------------------------------------------------- 1. HOOK: Klerk faceplants into the palace court next to the bronze jar (0 - 9.1 s)
sf = SKYFALL(KX, KZ, 0, **SKY_WORLD["han"])
S("hook", at(0), D, [KIT(KX, KZ, 0, sf["face"], sf["faces"] + [(16, "bigHappy"), (17, "neutralTalk")], clips=sf["clips"])], sf["camera"],
  vfx=WORLD(1) + sf["vfx"] + [props(SEISMO())], crowds=COURT(1), sfx=sf["sfx"], dress=False, **sf["over"])
CALLOUT(16, "1,900", "number", sub="years ago", y=0.27)

# ---------------------------------------------------------------- 2. "A bronze jar with eight dragons,": low crane up the jar, Klerk looking up at it
at(19)
S("jar", at(19), D, [KIT(-6.6, 1.8, 120, "hollowShock", [(23, "bigHappy")], clips=[AT("pointUp", lf(23) - 4)], talk=None)],
  DOF(path([((-2.5, 1.2, 9.5), (JX, PY + 2.2, JZ)), ((-3.6, 9.5, 8.4), (JX, PY + 5.6, JZ))], WIDE, ease="easeInOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(2) + [props(SEISMO())], crowds=COURT(2), sfx=[snd("whoosh_air", at=0, gain=-10), snd("shing", at=lf(23), gain=-10)], dress=False)
CALLOUT(23, "8", "number", sub="bronze dragons", y=0.25)

# ---------------------------------------------------------------- 3. "...each holding a ball.": macro on the dragon facing camera, ball glinting in its jaws
at(25); k_ = 2; h_ = AT_R(k_, 4.1, PY + 4.4)
S("dragon", at(25), D, [],
  DOF(path([((h_[0] + 2.2, h_[1] + 0.9, h_[2] + 6.4), h_), ((h_[0] + 1.6, h_[1] + 0.7, h_[2] + 5.2), h_)], 40, ease="easeOutSine"), 0.02, maxblur=0.02),
  vfx=WORLD(3) + [props(SEISMO()), FILL([h_[0] + 2.0, h_[1] + 1.5, h_[2] + 4.0]), {"type": "embers", "count": 30, "box": [1.2, 0.6, 1.2], "centre": BALL_START(k_), "size": 0.04, "hot": "#fff4c0", "cool": "#ffd870", "gain": 1.2, "rise": 0.05}],
  sfx=[snd("bell_pop", at=lf(28) - 2, gain=-8)], dress=False)

# ---------------------------------------------------------------- 4. "Under every dragon, a toad with its mouth wide open.": low macro, Klerk peeks at a toad
at(29); k_ = 1; t_ = AT_R(k_, 4.4, PY + 1.3); kk = AT_R(k_, 8.0, 0, 3.0)
S("toad", at(29), D, [KIT(kk[0], kk[2], math.degrees(math.atan2(JX - kk[0], JZ - kk[2])), "hollowShock", [(36, "laugh")], clips=[AT("inspect", 2)], talk=None)],
  DOF(path([(AT_R(k_, 9.4, 2.2, -3.0), t_), (AT_R(k_, 8.6, 2.0, -2.6), t_)], 44, ease="easeOutSine"), 0.018, maxblur=0.018),
  vfx=WORLD(4) + [props(SEISMO()), FILL(AT_R(k_, 7.0, 3.5, -1.5))], sfx=[snd("pop_soft", at=lf(33), gain=-8), snd("pop_c", at=lf(36), gain=-8)], dress=False)

# ---------------------------------------------------------------- 5. "When the ground shakes,": the whole court shakes, dust off the roofs, Klerk wobbles
at(39)
S("shake", at(39), D, [KIT(-6.0, 3.0, 20, "scream", clips=[AT("armsUp", 0)], talk=None)],
  DOF(path([((-14, 11, 24), (JX, 3.0, JZ - 2)), ((-13, 10.6, 22.5), (JX, 3.0, JZ - 2))], WIDE, shake=RUMBLE(0, 40), ease="linear"), 0.003, maxblur=0.003),
  vfx=WORLD(5) + [props(SEISMO()),
                  DEBRIS([-8, 12.4, -24.5], 2, 16, colors=("#545660", "#c4a272"), size=(0.15, 0.4), speed=0.12, up=0.1),
                  DEBRIS([9, 12.4, -24.5], 6, 16, colors=("#545660", "#c4a272"), size=(0.15, 0.4), speed=0.12, up=0.1),
                  DEBRIS([JX, 0.4, JZ + 6], 0, 14, colors=("#c4a272", "#9a8a6a"), size=(0.1, 0.25), speed=0.2, up=0.3)],
  crowds=COURT(5, "panic"), sfx=[snd("thunder", at=0, gain=-8), snd("boom", at=2, gain=-10), snd("crowd_panic", at=2, gain=-14)], dress=False)

# ---------------------------------------------------------------- 6. "...one dragon drops its ball.": the west dragon's jaw drops open, the ball falls
at(43); L6 = fr(48) - fr(43); rel = L6 - 8; jo = lf(45) - 2
hd = AT_R(WEST, 4.2, PY + 3.4)
S("drop", at(43), D, [],
  DOF(path([((hd[0] - 3.4, hd[1] + 0.8, hd[2] + 5.4), hd), ((hd[0] - 2.8, hd[1] + 0.6, hd[2] + 4.6), hd)], 40, shake=RUMBLE(0, 14), ease="easeOutSine"), 0.022, maxblur=0.022),
  vfx=WORLD(6) + [props(SEISMO(drops={WEST: (rel, rel + 10)}, jaw_open={WEST: jo})), FILL([hd[0] - 2.5, hd[1] + 1.5, hd[2] + 3.5])],
  sfx=[snd("click", at=jo, gain=-4), snd("whoosh_quick", at=rel, gain=-8)], dress=False)

# ---------------------------------------------------------------- 7. "Clang!": macro on the toad, the ball slams into its mouth: sparks, ring
at(48); hit = 2; tm = BALL_END(WEST)
S("clang", at(48), D, [],
  DOF(path([((tm[0] - 3.4, tm[1] + 1.8, tm[2] + 3.6), [tm[0], tm[1] + 0.6, tm[2]]), ((tm[0] - 2.9, tm[1] + 1.6, tm[2] + 3.0), [tm[0], tm[1] + 0.6, tm[2]])], 42,
       shake=HIT(hit, 0.9), ease="easeOutSine"), 0.03, maxblur=0.03),
  vfx=WORLD(7) + [props(SEISMO(drops={WEST: (hit - 10, hit)}, jaw_open={WEST: -10})), SPARKS([tm[0], tm[1] + 0.1, tm[2]], hit, 16, 7), FILL([tm[0] - 2.4, tm[1] + 2.0, tm[2] + 2.4])],
  sfx=[snd("clang", at=hit, gain=0), snd("bell_pop", at=hit + 1, gain=-6)], dress=False)
CALLOUT(48, "CLANG!", "stamp", y=0.25, rot=-6)

# ---------------------------------------------------------------- 8. "Right into the toad, pointing at the quake.": top-down, a red arrow runs west from the toad
at(49); pt = lf(53); tw = BALL_END(WEST)
S("point", at(49), D, [KIT(-7.2, 3.2, 270, "smug", clips=[AT("point", pt - 4)], talk=None)],
  DOF(path([((JX + 3.0, 22, JZ + 9), (JX - 3.0, 0, JZ)), ((JX + 2.0, 26, JZ + 7), (JX - 5.0, 0, JZ))], NORMAL, ease="easeInOutSine"), 0.004, maxblur=0.004),
  vfx=WORLD(8) + [props(DROPPED() + ARROW([tw[0] - 1.0, 0.5, tw[2] - 1.2], [tw[0] - 12.0, 0.5, tw[2] - 1.2], "#e8302a", f=pt, w=0.42, head=1.4))],
  crowds=COURT(8), sfx=[snd("whoosh_short", at=pt, gain=-6), snd("pop_b", at=pt + 2, gain=-6)], dress=False)
CALLOUT(54, "WEST!", "check", sub="the quake's direction", y=0.24)

# ---------------------------------------------------------------- 9. "In the year 138,": the court gathered round the jar
def OFF(fe="neutralTalk", fs="neutralTalk", fa="neutralTalk"):
    return [CHAR("elder", -6.8, 1.2, 110, fe), CHAR("smith", -8.0, -4.2, 90, fs), CHAR("ama", 7.8, -5.0, 270, fa)]
def ZH(face="neutralTalk", faces=(), clips=(), x=6.8, z=0.8, yaw=240): return CHAR("master", x, z, yaw, face, faces, clips)
at(57)
S("court", at(57), D, OFF() + [ZH("smug", clips=[AT("presentPlate", 4)]), KIT(1.6, 6.4, 0, "neutralTalk", talk=None)],
  DOF(path([((2.5, 7.5, 24), (JX, 3.0, JZ + 1)), ((2.0, 6.8, 20.5), (JX, 3.0, JZ + 1))], NORMAL, ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(9) + [props(SEISMO())], crowds=COURT(9), sfx=[snd("whoosh_air", at=0, gain=-12)], dress=False)
CALLOUT(60, "138 AD", "number", sub="a ball drops...", y=0.25)

# ---------------------------------------------------------------- 10. "...a ball dropped,": the west ball drops again: the court turns to look
at(61); d10 = 2
S("drop2", at(61), D, [o for o in OFF("hollowShock", "hollowShock", "hollowShock") if o["character"] != "smith"] + [ZH("bigHappy")],
  DOF(path([((-11.5, 6.6, 0.8), AT_R(WEST, 4.3, PY + 3.0)), ((-10.6, 6.3, 0.2), AT_R(WEST, 4.3, PY + 3.0))], 40, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(10) + [props(SEISMO(drops={WEST: (d10, d10 + 9)}, jaw_open={WEST: d10 - 1})), SPARKS(BALL_END(WEST), d10 + 9, 14, 6)],
  sfx=[snd("clang", at=d10 + 9, gain=-3)], dress=False)

# ---------------------------------------------------------------- 11. "...but nobody felt a thing.": dead still; a cup of wine without a ripple; Klerk shrugs
at(64); el = (-3.0, 7.2, 20)
S("nothing", at(64), D, [CHAR("elder", el[0], el[1], el[2], "deadpan", clips=[AT("holdOut", 0)]), CHAR("smith", -6.6, 4.0, 30, "blank"),
                         KIT(2.4, 6.2, -20, "deadpan", clips=[AT("shrugOut", lf(66))], talk=None)],
  DOF(path([((0.4, 4.6, 18.0), (-0.4, 3.4, 6.6)), ((0.2, 4.5, 16.4), (-0.4, 3.4, 6.6))], NORMAL, ease="easeOutSine"), 0.012, maxblur=0.012),
  vfx=WORLD(11) + [props(DROPPED() + HELD(el[0], el[1], el[2], CUP(1.0), fwd=1.3, up=3.0))],
  crowds=COURT(11), sfx=[snd("clock_tick", at=2, gain=-8), snd("clock_tick", at=16, gain=-8)], dress=False)

# ---------------------------------------------------------------- 12. "The court called its inventor a fraud.": they point and laugh at Zhang Heng
at(69); fr_ = lf(75)
S("fraud", at(69), D, [CHAR("elder", -0.6, 6.6, 65, "angryTalk", [(75, "laugh")], [AT("point", 2)]), CHAR("smith", -2.6, 3.8, 70, "laugh", clips=[AT("laughLoop", 0)]),
                       CHAR("ama", -2.6, 10.8, 60, "laugh", clips=[AT("laughLoop", 4)]), ZH("worried", [(75, "nervous")], [AT("headGrab", fr_ - 2)], x=6.0, z=6.2, yaw=295)],
  DOF(path([((1.8, 5.2, 21.0), (1.6, 3.4, 5.8)), ((1.7, 5.0, 19.4), (1.6, 3.4, 5.8))], WIDE, shake=HIT(fr_, 0.5), ease="easeOutSine"), 0.006, maxblur=0.006),
  vfx=WORLD(12) + [props(DROPPED())], crowds=COURT(12, "cheer"),
  sfx=[snd("crowd_cheer", at=2, gain=-16), snd("thud", at=fr_, gain=-4)], dress=False)
CALLOUT(75, "FRAUD", "stamp", y=0.25, rot=-8)

# ---------------------------------------------------------------- 13. "Days later, a rider arrived:": reverse angle on the gate, the rider runs in, his horse behind
at(76); L13 = fr(81) - fr(76)
S("rider", at(76), D, [CHAR("strong", 0.6, 44.0, 180, "scream", clips=[AT("runLeaning", 0)],
                            path=[{"f": 0, "pos": [0.6, 44.0]}, {"f": L13 + 10, "pos": [1.2, 21.0]}])],
  DOF(path([((3.6, 2.6, 8.0), (0.8, 3.2, 30.0)), ((3.2, 2.4, 9.4), (1.0, 3.2, 26.0))], NORMAL, ease="linear"), 0.006, maxblur=0.006),
  vfx=WORLD(13) + [props(HORSE(-3.4, 50.5, 160) + PUFF(0.6, 0.5, 44.5, 0, 6, "#c4a272", 0.8, 1.4, 1.2, 14) + PUFF(0.9, 0.5, 34.0, round(L13 * 0.45), 6, "#c4a272", 0.7, 1.2, 1.0, 14)),
                   {"type": "embers", "count": 90, "box": [8, 3, 30], "centre": [1, 1.2, 34], "size": 0.07, "hot": "#e8d0a0", "cool": "#c4a272", "gain": 0.4, "rise": 0.1, "wind": [0.2, 0.1]}],
  sfx=[snd("thud", at=0, gain=-12), snd("thud", at=6, gain=-14), snd("thud", at=12, gain=-12), snd("thud", at=18, gain=-14), snd("whoosh_air", at=0, gain=-10)], dress=False)

# ---------------------------------------------------------------- 14. "...a huge quake, hundreds of kilometres away.": the map: a crack in the west, an arrow from the capital
at(81); ck, ar = lf(83), lf(84)
S("map", at(81), D, [CHAR("strong", MX - 1.0, MZ + 4.4, 180, "scream", [(84, "neutralTalk")], [AT("point", 4)]), CHAR("elder", MX - 5.6, MZ - 1.0, 90, "hollowShock"),
                     ZH("smug", x=MX + 5.6, z=MZ - 0.6, yaw=270), CHAR("ama", MX + 1.6, MZ - 4.4, 0, "hollowShock")],
  DOF(path([((MX + 1.0, 11.5, MZ + 5.6), (MX - 0.2, 2.2, MZ + 0.2)), ((MX + 0.6, 10.2, MZ + 4.6), (MX - 0.4, 2.2, MZ + 0.2))], NORMAL, ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=CLEAR(WORLD(14), [(MX, MZ, 7)]) + [props(DROPPED() + MAP_TABLE(f_crack=ck, f_arrow=ar))],
  sfx=[snd("boom", at=ck, gain=-8), snd("whoosh_short", at=ar, gain=-8)], dress=False)
CALLOUT(84, "HUNDREDS OF KM", "label", sub="to the west", color="#e8302a", y=0.25)

# ---------------------------------------------------------------- 15. "Somebody owes that guy an apology.": Klerk smug, thumb at Zhang Heng; the court sheepish
at(88)
S("apology", at(88), D, [KIT(-1.2, 8.6, 15, "smug", [(93, "laugh")], clips=[AT("point", 4)]), ZH("smug", clips=[AT("presentPlate", 6)], x=5.8, z=3.0, yaw=320),
                         CHAR("elder", -6.6, 2.2, 70, "nervous", clips=[AT("nod", 8)]), CHAR("smith", -8.2, -1.8, 80, "nervous", clips=[AT("nod", 12)])],
  closeup(-1.2, 8.6, 15, side=-1.6, dist=10.5, push=0.1, aperture=0.016, fov=44),
  vfx=WORLD(15) + [props(DROPPED())], crowds=COURT(15), sfx=[snd("pop_soft", at=4, gain=-8)], dress=False)

# ---------------------------------------------------------------- 16. "Europe built its first one 1,500 years later.": crane up and out over the court
at(94)
S("outro", at(94), D, [KIT(-1.0, 7.0, 0, "neutralTalk", [(101, "bigHappy")], clips=[AT("cheerLoop", lf(101))]), ZH("bigHappy", x=6.4, z=2.6, yaw=330),
                       CHAR("elder", -6.8, 1.8, 120, "neutralTalk"), CHAR("ama", 7.6, -5.4, 300, "happyArcs")],
  DOF(path([((2.0, 4.0, 18.0), (JX, 3.6, JZ + 3)), ((6.0, 22.0, 34.0), (JX, 2.0, JZ - 6))], WIDE, ease="easeInOutSine"), 0.003, maxblur=0.003),
  vfx=WORLD(16) + [props(DROPPED())], crowds=COURT(16, "cheer"),
  sfx=[snd("riser", at=0, gain=-14), snd("crowd_cheer", at=lf(101), gain=-14)], dress=False)
CALLOUT(99, "1,500", "number", sub="years later: Europe", y=0.25)

story = {"audio": "audio/quake.wav", "hook": {"text": "1,900-YEAR-OLD QUAKE ALARM", "highlight": "QUAKE"}, "callouts": CALLOUTS,
         "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written, {len(CALLOUTS)} callouts")
