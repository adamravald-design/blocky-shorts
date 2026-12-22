# ==== gravity: "In our town, gravity turns off for one minute every day at noon."  Made-up story lane (owner picked idea 1, script approved 2026-12-22).
# World: Noonside, a bright seaside hill town: colourful houses climbing three terraces on both sides, a giant clock tower, the bay behind it. Everything is tied down.
SCENES["noon"] = dict(set="nightField", setParams={"ground": {"dark": "#6a8a48", "light": "#8fae5c", "straw": "#8fae5c", "strawCount": 0, "repeat": 60}, "houses": {"count": 0}, "groundY": -0.3}, look="DAY_SUN", lookOverrides=NOON, shadow={"focus": [0, 0, -8], "extent": 62})
D = PREMIUM("noon", "day", sky={"top": "#3f86d8", "horizon": "#bfe4f4", "haze": "#e4f3f6", "cloudLight": "#ffffff", "cloudDark": "#a8c0dc", "cloudCover": 0.12}, fog={"color": "#cfe6f0", "density": 0.0021}, lights={"key": {"color": "#fff0d4", "intensity": 2.6, "from": [0.5, 0.95, 0.75]}}, post={"exposure": 0.76, "grade": {"saturation": 1.08}})
WOODS = {"kind": "wood", "tile": 3}; TX, TZ, TW, CY = 0.0, -42.0, 11.0, 29.0; CZ = TZ + TW / 2 + 0.75      # the tower, the height of its clock, the front of the dial
RX, RZ = 0.0, 7.0                                                                        # Klerk's iron ring in the middle of the square
HX, HZ = 10.6, 5.0                                                                       # the haystack
NTAG = [0]
def TAG(items): NTAG[0] += 1; return [dict(i, asset=f"home{NTAG[0]}") for i in items]
def UP(items, dy): return [dict(i, pos=[i["pos"][0], i["pos"][1] + dy, i["pos"][2]]) for i in items]
def CALM(items): return [dict(i, noCollide=True) for i in items]
LT = lambda h, g=0.5: "#" + "".join(f"{round(255 * (int(h[i:i + 2], 16) / 255) ** g):02x}" for i in (1, 3, 5))   # textured surfaces come out darker than their colour
WALLS = tuple(LT(c) for c in ("#f6c66a", "#f08a72", "#7cc4e0", "#fbf0de", "#a8d890", "#f0a8c0", "#e8785a", "#8ab0e8")); ROOFS = ("#ee8058", "#e8744a", "#f29468")
WALLT = {"kind": "grit", "tile": 4, "strength": 1.0}
def COTTAGE(x, y, z, w, d, h, yaw, k):
    """a hillside house seen from the square or the air: plaster, tile roof, shutters, a door"""
    q = _rot(x, z, yaw); B = lambda lx, yy, lz, s, c, **kw: P("box", [round(q(lx, lz)[0], 3), y + yy, round(q(lx, lz)[1], 3)], s, c, rotY=yaw, **kw)
    sh = ("#2f7a8a", "#3a5c9e", "#c84a3a", "#3f7a52")[k % 4]; it = [B(0, h / 2, 0, [w, h, d], WALLS[k % 8], tex={"kind": "grit", "tile": 4, "strength": 1.0}), B(0, 0.4, 0, [w + 0.3, 0.8, d + 0.3], "#c8bca8")]
    for a in (-0.28, 0.28):
        for b in (0.3, 0.74):
            if b < 0.5 and a < 0: it += [B(a * w, 1.5, d / 2 + 0.06, [1.5, 2.8, 0.14], sh, tex=WOODS)]; continue
            it += [B(a * w, h * b, d / 2 + 0.05, [1.5, 1.7, 0.12], "#fbf6ea"), B(a * w, h * b, d / 2 + 0.1, [1.15, 1.4, 0.1], "#3f5566", rough=0.2)] + [B(a * w + s * 1.02, h * b, d / 2 + 0.08, [0.5, 1.75, 0.12], sh) for s in (-1, 1)]
    it += [B(w * 0.27, h + 3.2, -d * 0.2, [1.1, 3.8, 1.1], "#d8b48c", tex=WALLT), B(w * 0.27, h + 5.2, -d * 0.2, [1.5, 0.4, 1.5], "#a8583c")]
    if k % 2: it += [B(0, h * 0.54, d / 2 + 0.7, [w * 0.6, 0.3, 1.3], "#fff0d4"), B(0, h * 0.54 + 0.9, d / 2 + 1.3, [w * 0.6, 0.12, 0.12], "#4a4a52")] + [B(s * w * 0.09, h * 0.54 + 0.5, d / 2 + 1.25, [0.6, 0.8, 0.4], ("#e84a5a", "#5f9a3e")[(s + 3) // 2 % 2]) for s in (-3, -1, 1, 3)]
    return it + GABLE(x, y + h, z, w, d, yaw, ROOFS[k % 3], WALLS[k % 8], over=0.7, tex={"kind": "strata", "tile": 0.9, "color2": "#a83e24", "strength": 1.1}, fascia="#f4e8d4")
def TOWER(time, danger=False):
    """the clock tower: honey stone, a huge white dial with gold rim, an open belfry with a bronze bell, a teal spire"""
    S1, S2, W2 = {"kind": "flag", "tile": 7, "color2": "#f2d8a4"}, {"kind": "flag", "tile": 4, "color2": "#fff0d0"}, TW / 2; it = []; r = 4.7
    it += [P("box", [TX, 1.6, TZ], [TW + 2.4, 3.2, TW + 2.4], "#e8d8b8", tex=S1), P("box", [TX, 19, TZ], [TW, 38, TW], "#fdeac2", tex=S1), P("box", [TX, 3.4, TZ], [TW + 1.4, 0.7, TW + 1.4], "#fff0d4")]
    it += [P("box", [TX + a * (W2 - 0.4), 19, TZ + b * (W2 - 0.4)], [1.7, 38, 1.7], "#fff0d4", tex=S2) for a in (-1, 1) for b in (-1, 1)] + [P("box", [TX, yy, TZ], [TW + 1.6, 0.9, TW + 1.6], "#fff0d4") for yy in (13.5, 22.2, 36.0)]
    it += [P("box", [TX, 3.2, TZ + W2 + 0.2], [3.4, 6.0, 0.5], "#2f6a72", tex=WOODS), P("cyl", [TX, 6.2, TZ + W2 + 0.2], [1.7, 0.5], "#2f6a72", rotX=90), P("box", [TX - 2.0, 3.4, TZ + W2 + 0.3], [0.5, 6.2, 0.7], "#fff0d4"), P("box", [TX + 2.0, 3.4, TZ + W2 + 0.3], [0.5, 6.2, 0.7], "#fff0d4")]
    for yy in (10.4, 17.6): it += [P("box", [TX + a, yy, TZ + W2 + 0.08], [1.5, 3.0, 0.3], "#3a4c5e", rough=0.25) for a in (-2.2, 2.2)] + [P("box", [TX + a, yy - 1.8, TZ + W2 + 0.3], [2.1, 0.4, 0.7], "#fff0d4") for a in (-2.2, 2.2)]
    for zz, sg in ((TZ + W2, 1),):                                                         # the dial
        it += [P("cyl", [TX, CY, zz + 0.25], [r + 0.75, 0.5], "#c89030", rotX=90, metal=0.9, rough=0.3, segments=64), P("cyl", [TX, CY, zz + 0.42], [r + 0.2, 0.5], "#fffaf0", rotX=90, segments=64, rough=0.6, glow=0.06)]
        for k in range(60):
            a = math.tau * k / 60; big = k % 5 == 0; R_ = r - (0.45 if big else 0.22); it.append(P("box", [TX + math.sin(a) * R_, CY + math.cos(a) * R_, zz + 0.72], [0.3 if big else 0.1, 0.8 if big else 0.36, 0.08], "#1c2434", rotZ=-math.degrees(a)))
        it += [TEXT3D(TX + math.sin(math.tau * h / 12) * (r - 1.45), CY + math.cos(math.tau * h / 12) * (r - 1.45), zz + 0.74, str(h), 1.0, 0, "#1c2434", depth=0.08) for h in range(1, 13)]
    it += [P("box", [TX + a * (W2 - 0.8), 40.6, TZ + b * (W2 - 0.8)], [1.5, 8.6, 1.5], "#fdeac2", tex=S2) for a in (-1, 1) for b in (-1, 1)] + [P("box", [TX, 45.2, TZ], [TW + 1.4, 1.0, TW + 1.4], "#fff0d4")]
    it += SWAY([TURN([TX, 38.6, TZ], [[2.3, 0], [2.1, 0.5], [1.5, 1.6], [1.2, 3.2], [0.5, 3.8], [0, 3.9]], "#c08838", metal=0.95, rough=0.28), P("ball", [TX, 38.6, TZ], [0.5], "#5a3c1c", detail=2)], 17, 34, 0, [TX, 44.0, TZ])
    it += [P("cyl", [TX, 51.6, TZ], [0.0, 12, (TW + 0.6) / math.sqrt(2)], "#2f8a8e", segments=4, rotY=45, flat=True, tex={"kind": "strata", "tile": 1.2, "color2": "#226a70", "strength": 1}), P("ball", [TX, 58, TZ], [0.6], GILT, detail=3, metal=1, rough=0.2), P("cyl", [TX, 59.6, TZ], [0.09, 3.0], GILT, metal=1)]
    return [props(TAG(it)), {"type": "clock", "pos": [TX, CY, TZ + W2 + 0.78], "r": 4.0, "time": time, **({"danger": [50, 60]} if danger else {})}]
def RING(x, z): return CALM([P("cyl", [x, 0.12, z], [0.62, 0.24, 0.7], "#5a5e68", metal=0.7, rough=0.4), TURN([x, 0.25, z], [[0.16, 0], [0.26, 0], [0.26, 0.4], [0.16, 0.4]], "#3a3e48", metal=0.8, rough=0.35)])
def MOSAIC(x, z, R=6.4):
    """a sun of coloured tiles laid round Klerk's ring"""
    it = [P("cyl", [x, 0.03, z], [R, 0.06], "#2f8a9e", segments=48, tex={"kind": "flag", "tile": 3}), P("cyl", [x, 0.045, z], [R - 0.5, 0.06], "#fff0d4", segments=48, tex={"kind": "flag", "tile": 3})]
    for k in range(16):
        a = math.tau * k / 16; L = 3.5 if k % 2 == 0 else 2.2; it.append(P("box", [x + math.sin(a) * (1.5 + L / 2), 0.07 + 0.004 * (k % 2), z + math.cos(a) * (1.5 + L / 2)], [0.62, 0.05, L], ("#f0a030", "#e8603a")[k % 2], rotY=math.degrees(a)))
    return CALM(it + [P("cyl", [x, 0.085, z], [1.7, 0.06], "#ffd668", segments=40)])
SHUT = ("#2f7a8a", "#3a5c9e", "#c84a3a", "#3f7a52", "#8a5a3a"); GR = {"kind": "grit", "tile": 4, "strength": 1.0}; RT = {"kind": "strata", "tile": 0.9, "color2": "#a83e24", "strength": 1.1}; ST = {"kind": "stone", "tile": 5}
FQ = lambda k, pos, size, c, **kw: P(k, [round(v, 2) for v in pos], size, c, noShadow=True, **kw)
def FIG(x, y, z, k, up=False):
    """a tiny townsperson for the far streets (arms up when floating)"""
    c = ("#e8503a", "#2f8a9e", "#f0b030", "#7a5ab0", "#4f9a52", "#f4f0e4")[k % 6]; sk = ("#e8b48c", "#a86c44", "#f0c8a4")[k % 3]
    return [FQ("box", [x, y + 0.7, z], [0.95, 1.4, 0.55], ("#3a4a6a", "#5a4a3a", "#4a5a4a")[k % 3]), FQ("box", [x, y + 2.05, z], [1.15, 1.4, 0.65], c), FQ("box", [x, y + 3.2, z], [0.8, 0.8, 0.8], sk), FQ("box", [x, y + 3.65, z], [0.9, 0.35, 0.9], ("#3a2a20", "#c89a50", "#6a3a24")[k % 3])] + \
           [FQ("box", [x + s * (1.0 if up else 0.8), y + (2.9 if up else 2.0), z], [0.42, 1.4, 0.5], c, rotZ=(-s * 40 if up else 0)) for s in (-1, 1)]
def FARHOUSE(x, y, z, w, d, h, yaw, k, rr):
    """a house across the bay; no two alike: gable to the side or the front, flat roof with washing, or a tower house; shutters, door, balcony, chimney, plants"""
    q = _rot(x, z, yaw); n = 3 if w > 10.5 else 2; fl = 3 if h > 10.5 else 2; wall = WALLS[k % 8]; sh = SHUT[(k // 3) % 5]
    B = lambda lx, yy, lz, s, c, **kw: FQ("box", [q(lx, lz)[0], y + yy, q(lx, lz)[1]], s, c, rotY=yaw, **kw)
    it = [B(0, h / 2 - 1.5, 0, [w, h + 3, d], wall, tex=GR), B(0, 0.3, 0, [w + 0.4, 1.4, d + 0.4], "#c8bca8")]; form = k % 5
    if form in (0, 1, 2):                                                                 # ridge along the street, or facing it (form 2)
        fr_ = form == 2; W, D_ = (d, w) if fr_ else (w, d); half = D_ / 2 + 0.7; yw = yaw + (90 if fr_ else 0); q2 = _rot(x, z, yw); a = 36
        for sg in (-1, 1):
            px, pz = q2(0, sg * half / 2); it.append(FQ("box", [px, y + h + half * 0.36, pz], [W + 1.3, 0.45, half / math.cos(math.radians(a))], ROOFS[k % 3], tex=RT, rotY=yw, rotX=sg * a, order="YXZ"))
        e = D_ * 0.5 / math.sqrt(1.0); it.append(FQ("box", [x, y + h - 0.4, z], [W - 0.1, e * 1.15, e * 1.15], wall, tex=GR, rotY=yw, rotX=45, order="YXZ"))
        cx, cz = q(w * 0.28, -d * 0.18); it += [FQ("box", [cx, y + h + 2.6, cz], [1.1, 3.6, 1.1], "#d8b48c"), FQ("box", [cx, y + h + 4.5, cz], [1.4, 0.4, 1.4], "#a8583c")]
    elif form == 3:                                                                       # flat roof: parapet, washing line, a roof tree
        it += [B(0, h + 0.3, 0, [w + 0.6, 0.6, d + 0.6], "#fff0d4"), B(0, h + 0.65, 0, [w - 0.6, 0.12, d - 0.6], "#c8886a")] + [B(s * w * 0.36, h + 1.8, 0.6, [0.15, 2.6, 0.15], "#6a4a32") for s in (-1, 1)] + [B((j - 1.5) * w * 0.16, h + 2.3, 0.6, [w * 0.12, 1.4, 0.08], ("#ffffff", "#f0a030", "#7cc4e0", "#e8705a")[(j + k) % 4]) for j in range(4)]
        a, b = q(w * 0.3, -d * 0.25); it.append(FQ("ball", [a, y + h + 1.7, b], [1.2, 1.3, 1.2], "#5f9a3e", flat=True, detail=1))
    else:                                                                                 # a tower house with a hipped roof
        it += [B(0, h + 0.2, 0, [w + 1, 0.5, d + 1], "#fff0d4"), FQ("cyl", [x, y + h + 2.6, z], [0.3, 4.6, w * 0.78], ROOFS[(k + 1) % 3], segments=4, rotY=yaw + 45, tex=RT)]
    door = k % n
    for i in range(n):
        for j in range(fl):
            lx, wy = (i - (n - 1) / 2) * w / n, h * (j + 0.56) / fl
            if j == 0 and i == door: it += [B(lx, 1.7, d / 2 + 0.08, [1.7, 3.2, 0.2], sh), B(lx, 0.2, d / 2 + 0.9, [2.2, 0.4, 1.4], "#d8ccb4")]; continue
            it += [B(lx, wy, d / 2 + 0.06, [2.7, 1.9, 0.14], sh), B(lx, wy, d / 2 + 0.12, [1.3, 1.9, 0.16], "#3f5566", rough=0.2), B(lx, wy - 1.1, d / 2 + 0.22, [1.9, 0.25, 0.5], "#fbf6ea")]
    if k % 3 == 0: it += [B(0, h * 1.08 / fl, d / 2 + 0.7, [w * 0.62, 0.3, 1.3], "#fff0d4"), B(0, h * 1.08 / fl + 0.8, d / 2 + 1.3, [w * 0.62, 0.14, 0.14], "#4a4a52")] + [B(w * (0.08 * s), h * 1.08 / fl + 0.45, d / 2 + 1.3, [0.5, 0.8, 0.4], ("#e84a5a", "#5f9a3e")[s % 2]) for s in (-3, -1, 1, 3)]
    if k % 4 == 1: it += [B((j - 1.5) * w * 0.2, h * 0.5, d / 2 + 1.0, [w * 0.2, 0.12, 2.0], (sh, "#fff4e0")[j % 2], rotX=20, order="YXZ") for j in range(4)]
    return it
def FTREE(x, y, z, k, s=1.0):
    """a small far tree: umbrella pine, round tree or cypress"""
    c = ("#4c8234", "#5f9a3e", "#6fa848", "#3c6b43")[k % 4]
    if k % 3 == 0: return [FQ("cyl", [x, y + 2.4 * s, z], [0.22, 5 * s, 0.35], "#6a4a32"), FQ("ball", [x, y + 5.6 * s, z], [3.0 * s, 1.1 * s, 2.6 * s], c, flat=True, detail=1), FQ("ball", [x + 0.9, y + 6.3 * s, z], [1.8 * s, 0.9 * s, 1.7 * s], "#6fa848", flat=True, detail=1)]
    if k % 3 == 1: return [FQ("cyl", [x, y + 1.2 * s, z], [0.25, 2.6 * s, 0.4], "#6a4a32"), FQ("ball", [x, y + 3.5 * s, z], [1.9 * s, 2.0 * s, 1.8 * s], c, flat=True, detail=1), FQ("ball", [x + 0.9 * s, y + 4.3 * s, z + 0.3], [1.2 * s, 1.2 * s, 1.2 * s], "#7ab850", flat=True, detail=1)]
    return [FQ("ball", [x, y + 4.4 * s, z], [1.05 * s, 4.6 * s, 1.05 * s], "#3c6b43", flat=True, detail=1)]
SHORE = -168
def FARCITY(off=False):
    """the rest of the city, on the hill across the bay. Uneven terraces, stairs from the quay up to the cathedral and the castle, a waterfront with stalls and people, a stone bridge back to the square. off=True: gravity is off there too"""
    rr = __import__("random").Random(77); it = []; NC = 14                                 # terraces are cut in 13-wide columns, each a bit higher/lower and further in/out
    nz = lambda c, t: math.sin(c * 1.7 + t * 2.3) * 0.5 + math.sin(c * 0.6 - t * 1.1) * 0.5
    Y = lambda t, c: 4.2 if t == 0 else 4.2 + t * 8.2 * (0.88 + 0.20 * math.sin(c / 2.9 + 0.8)) + 1.3 * nz(c, t); Z = lambda t, c: SHORE - 9 - t * 14.5 + (2.2 * nz(c + 3, t) if t else 0)
    LANE = {-3: (0, 1, 2), 3: (0, 1, 2, 3, 4, 5)}                                          # columns kept free for the stairs
    for t in range(7):
        for c in range(-NC, NC + 1):
            x, y, z = c * 13, Y(t, c), Z(t, c); it += [FQ("box", [x, y / 2 - 2, z - 8], [13.1, y + 4, 24], ("#d8c4a0", "#ccb890", "#e0cca8")[(c + t) % 3], tex=ST), FQ("box", [x, y + 0.1, z - 8], [13.3, 0.5, 24.2], ("#d9c6a2", "#94b464", "#84a854", "#cfbc98")[(c * 3 + t) % 4 if t else 0], tex={"kind": "grit", "tile": 5, "strength": 0.8})]
            if t and rr.random() < 0.6: it.append(FQ("box", [x, y + 0.9, z + 3.7], [13, 1.2, 0.5], "#f0e0c0", tex=ST))     # a garden wall on the edge
            if c in LANE and t in LANE[c]:                                                 # a flight of stairs up to the next terrace
                y2 = Y(t + 1, c); z2 = Z(t + 1, c) + 4.0; m = 8
                for k in range(m): it.append(FQ("box", [x + (2.2 if t % 2 else -2.2), y + (k + 0.5) * (y2 - y) / m - 1, z2 + 7.6 - k * 1.05], [4.6, (y2 - y) / m + 2, 1.3], "#fbeed2"))
                it += [FQ("box", [x + (2.2 if t % 2 else -2.2) + s * 2.6, (y + y2) / 2 + 0.6, z2 + 4], [0.5, 1.0, math.hypot(8.6, y2 - y)], "#e8d4ac", rotX=math.degrees(math.atan2(y2 - y, 8.6)), order="YXZ") for s in (-1, 1)]
                it += FTREE(x - (4.6 if t % 2 else -4.6), y, z - 1, c + t, 0.9) + FIG(x + (1.6 if t % 2 else -1.6), y, z + 2.2, c + t); continue
            if (t in (3,) and c in (-4, -3, -2)) or (t == 6 and 1 <= c <= 5): continue     # the cathedral's square, the castle
            k = rr.randrange(240)
            if rr.random() < 0.13: it += FTREE(x - 3.2, y, z, k) + FTREE(x + 2.8, y, z - 2, k + 1, 1.15) + FTREE(x + 0.4, y, z + 1.6, k + 2, 0.7); continue
            w = rr.uniform(8.6, 11.6); it += FARHOUSE(x + rr.uniform(-0.6, 0.6), y, z - 2.6 + rr.uniform(-1.4, 1.2) - (3 if t == 0 else 0), w, 8, rr.choice((6.8, 7.6, 8.4, 9.6, 11.4, 13)), rr.uniform(-9, 9), k, rr)
            if rr.random() < 0.55: it += FTREE(x + 6.4, y, z + 1.2, k, 0.75)
            if t < 4 and rr.random() < 0.4: it += FIG(x + rr.uniform(-5, 5), y, z + 2.9, k)
    for c in range(-NC, NC + 1):                                                           # the waterfront: arches in the quay wall, awnings, lamps, people, small boats
        x = c * 13; it += [FQ("box", [x, 1.0, SHORE - 3], [13.1, 6.4, 12], "#d8c4a0", tex=ST), FQ("box", [x, 4.25, SHORE - 3], [13.2, 0.3, 12.2], ("#e6d3b2", "#d9c6a2")[c % 2], tex=ST), FQ("box", [x, 0.6, SHORE + 3.05], [3.4, 2.8, 0.4], "#5a5044"), FQ("cyl", [x, 1.9, SHORE + 3.0], [1.7, 0.4, 1.7], "#5a5044", rotX=90, segments=20), FQ("box", [x + 6.5, 2.0, SHORE + 3.3], [1.4, 5.4, 1.2], "#f0dcb4", tex=ST), FQ("cyl", [x + 6.5, 6.6, SHORE + 1.4], [0.14, 5, 0.2], "#2f3a44"), FQ("ball", [x + 6.5, 9.3, SHORE + 1.4], [0.5], "#fff0c0")]
        u = ("#e8503a", "#2f8a9e", "#f0b030", "#7a5ab0")[c % 4]
        if c not in LANE and c % 2 == 0: it += [FQ("cyl", [x - 2, 6.2, SHORE - 1], [0.1, 3.8], "#8a6a4a"), FQ("cyl", [x - 2, 8.3, SHORE - 1], [0.1, 1.3, 2.7], u, segments=8), FQ("box", [x - 2, 5.0, SHORE - 1], [2.2, 1.0, 1.2], "#a87a50")]
        for j in range(2): it += FIG(x + rr.uniform(-6, 6), 4.4, SHORE + rr.uniform(-3, 1.6), c * 2 + j + 40)
    cx, cz = -39, Z(3, -3) - 7; y = min(Y(3, c) for c in (-4, -3, -2)) + 0.2                # the cathedral, with steps and a round window
    it += [FQ("box", [cx, y + 8.5, cz], [25, 19, 17], "#fff4dc", tex=GR), FQ("box", [cx, y + 18.4, cz], [27, 1.3, 19], "#f0dcb0"), FQ("cyl", [cx, y + 22.6, cz], [8.7, 7.6, 8.7], "#fff4dc", segments=24), FQ("cyl", [cx, y + 26.8, cz], [9.4, 1.0, 9.4], "#f0dcb0", segments=24), FQ("ball", [cx, y + 27, cz], [8.2, 9.4, 8.2], "#2f8a86"), FQ("cyl", [cx, y + 37.6, cz], [1.4, 3, 1.4], "#fff4dc", segments=12), FQ("cyl", [cx, y + 41, cz], [0.05, 4.4, 1.7], "#f0b83a", metal=0.6, rough=0.3)]
    it += [FQ("box", [cx + math.sin(a) * 8.7, y + 22.6, cz + math.cos(a) * 8.7], [1.5, 4.6, 0.4], "#46586a", rotY=math.degrees(a)) for a in (-1.1, -0.55, 0, 0.55, 1.1)] + [FQ("box", [cx + math.sin(a) * 8.2, y + 31 - abs(a), cz + math.cos(a) * 7.4], [0.5, 9, 0.5], "#f0dcb0", rotY=math.degrees(a), rotX=-20, order="YXZ") for a in (-0.9, -0.3, 0.3, 0.9)]
    for sg in (-1, 1): it += [FQ("box", [cx + sg * 12.4, y + 12, cz + 8], [5.6, 27, 5.6], "#fbe8c4", tex=GR), FQ("box", [cx + sg * 12.4, y + 25.8, cz + 8], [6.6, 0.9, 6.6], "#fff4dc"), FQ("cyl", [cx + sg * 12.4, y + 31.4, cz + 8], [0.05, 10.6, 4.5], "#2f8a86", segments=4, rotY=45), FQ("box", [cx + sg * 12.4, y + 21.6, cz + 10.9], [2, 4.6, 0.3], "#46586a"), FQ("ball", [cx + sg * 12.4, y + 21, cz + 11], [0.8, 0.9, 0.4], "#c8902a", metal=0.5)]
    it += [FQ("box", [cx + dx, y + 8, cz + 8.6], [2.0, 6.4, 0.3], "#46586a") for dx in (-6.4, 6.4)] + [FQ("box", [cx, y + 3.4, cz + 8.7], [3.6, 6.4, 0.4], "#6a4030"), *[FQ("box", [cx, y + 13.4, cz + 8.5 + d_], [q_, q_, 0.5], c_, rotZ=r_) for q_, d_, c_ in ((5.6, 0.1, "#fff4dc"), (4.3, 0.3, "#5ab0c8")) for r_ in (0, 45)], FQ("box", [cx, y + 13.4, cz + 9.1], [0.35, 5, 0.2], "#fff4dc"), FQ("box", [cx, y + 13.4, cz + 9.1], [5, 0.35, 0.2], "#fff4dc")] + [FQ("box", [cx, y + 0.6 - j * 0.45, cz + 9.6 + j * 0.9], [12 + j, 0.6, 1.4], "#fbeed2") for j in range(3)]
    cx, cz = 40, Z(6, 3) - 7; y = min(Y(6, c) for c in range(1, 6))                         # the castle on the top, flags out
    it += [FQ("box", [cx, y + 5, cz], [48, 17, 13], "#ecdcc0", tex=ST), FQ("box", [cx + 3, y + 15, cz - 2], [18, 26, 10], "#f4e6cc", tex=ST), FQ("box", [cx + 3, y + 4, cz + 6.7], [5.4, 9, 0.5], "#5a4030"), FQ("cyl", [cx + 3, y + 8.5, cz + 6.6], [2.7, 0.5, 2.7], "#5a4030", rotX=90)] + [FQ("box", [cx - 22 + k * 3.7, y + 14.4, cz + 5.9], [2, 2.2, 1.2], "#ecdcc0") for k in range(13)] + [FQ("box", [cx + 3 - 7.5 + k * 3.7, y + 28.8, cz + 2.4], [2, 2, 1.2], "#f4e6cc") for k in range(5)]
    it += [FQ("box", [cx + dx, y + 20 + (j % 2) * 4, cz + 3.1], [1.2, 2.6, 0.3], "#46586a") for j, dx in enumerate((-3, 0, 3, 6, 9))]
    for j, (dx, h, R) in enumerate(((-24, 24, 4.6), (24, 26, 4.6), (-7, 34, 4.2), (13, 41, 4.4))): it += [FQ("cyl", [cx + dx, y + h / 2 - 2, cz + 2], [R, h, R * 1.06], "#f4e6cc", segments=16, tex=ST), FQ("cyl", [cx + dx, y + h - 1.4, cz + 2], [R + 0.7, 1.6, R + 0.2], "#fff4dc", segments=16), FQ("cyl", [cx + dx, y + h + 4.6, cz + 2], [0.05, 10.6, R + 1.3], "#c8503a", segments=16, tex=RT), FQ("cyl", [cx + dx, y + h + 11.4, cz + 2], [0.12, 4], "#5a4a3a"), FQ("box", [cx + dx + 1.8, y + h + 12.4, cz + 2], [3.4, 1.8, 0.12], ("#f0b030", "#2f8a9e")[j % 2])] + [FQ("box", [cx + dx, y + h * f, cz + 2 + R], [1.2, 3.0, 0.5], "#46586a") for f in (0.45, 0.78)]
    # the bridge: from the corner of the square to the far quay
    bx, z0, z1 = -43, -60, SHORE + 4; L = z0 - z1; m = 7; sp = L / m; dy = 7.4
    it += [FQ("box", [bx, dy, (z0 + z1) / 2], [7.4, 1.3, L + 6], "#e8d4ac", tex=ST), FQ("box", [bx, dy + 0.75, (z0 + z1) / 2], [6.2, 0.2, L + 6], "#c4ac88", tex=ST)] + [FQ("box", [bx + s * 3.5, dy + 1.4, (z0 + z1) / 2], [0.6, 1.5, L + 6], "#fbeed2") for s in (-1, 1)]
    for k in range(m + 1):
        z = z0 - k * sp; it += [FQ("box", [bx, 2.4, z], [8.2, 10, 3.0], "#dcc498", tex=ST), FQ("box", [bx, -0.2, z], [9.6, 2.2, 4.4], "#b8a078", tex=ST)] + [FQ("cyl", [bx + s * 3.6, dy + 3.6, z], [0.12, 4.4, 0.18], "#2f3a44") for s in (-1, 1)] + [FQ("ball", [bx + s * 3.6, dy + 6, z], [0.45], "#fff0c0") for s in (-1, 1)]
        if k < m: it += [FQ("box", [bx, dy - 2.0 + j * 0.65, z - sp / 2 + s * (sp / 2 - 1.8 - j * 1.3)], [7.6, 1.7, 2.2], "#e0ca9e", tex=ST) for s in (-1, 1) for j in range(3)] + FIG(bx + (1.4 if k % 2 else -1.4), dy + 0.85, z - sp * 0.4, k + 3)
    for z in (z0 + 1, z1 - 1): it += [FQ("box", [bx + s * 4.6, 8.5, z], [3.2, 17, 4.2], "#f0dcb4", tex=ST) for s in (-1, 1)] + [FQ("box", [bx, 15.4, z], [12.6, 3.2, 4.4], "#f0dcb4", tex=ST)] + [FQ("cyl", [bx + s * 4.6, 20, z], [0.05, 6, 3.0], "#c8503a", segments=4, rotY=45) for s in (-1, 1)]
    for sx in (-1, 1):                                                                     # both arms of the bay: the city goes all the way round
        for t in range(3):
            X = sx * (92 + t * 15); yy = 5 + t * 9; it += [FQ("box", [X + sx * (6 + t * 0), yy / 2 - 2, -115], [27, yy + 4, 118], "#d4c09c", tex=ST), FQ("box", [X + sx * 6, yy + 0.1, -115], [27.2, 0.5, 118.2], ("#cfbc98", "#8cb05c", "#94b464")[t], tex={"kind": "grit", "tile": 5, "strength": 0.8})]
            for k in range(9):
                z = -64 - k * 12.6; kk = rr.randrange(240)
                it += FTREE(X, yy, z, kk) + FTREE(X + sx * 3, yy, z + 4, kk + 1) if rr.random() < 0.16 else FARHOUSE(X, yy, z, rr.uniform(8.6, 11), 8, rr.choice((7, 8.4, 9.6, 11.4)), -90 * sx + rr.uniform(-8, 8), kk, rr)
    return CALM(it)
def BAY(off=False, seed=5):
    """boats on the water; when gravity is off they hang over the bay on their anchor ropes, and so does half the far quay"""
    B = [(9, -78, 78, "#e8503a", 1.3, 1), (-10, -84, 110, "#2f7ac0", 1.3, 2), (-29, -96, 40, "#f4f0e4", 1.4, 4), (34, -104, 130, "#2f8a72", 1.6, 3), (-62, -132, 60, "#e8b03a", 1.7, 6), (27, -140, 100, "#e8503a", 1.7, 7), (-18, -126, 70, "#2f7ac0", 1.6, 8), (4, -150, 95, "#f0b030", 1.3, 9), (52, -152, 80, "#c84a3a", 1.3, 10)]
    small = [(-30 + k * 11.5 + (k % 3) * 2, SHORE + 11 + (k % 2) * 5, 80 + k * 23 % 50, ("#e8503a", "#2f7ac0", "#f4f0e4", "#3f8a5a")[k % 4], 0.7, 20 + k) for k in range(9)]
    if not off: return [props(CALM(sum([BOAT(*b) for b in B + small], [])))]
    out = []; rr = __import__("random").Random(seed); loose = []
    for k, (x, z, yaw, c, s, sd) in enumerate(B):
        up = (4.5, 7, 9, 6, 12, 10, 8, 13, 9)[k]; t = [rr.uniform(-9, 9), yaw, rr.uniform(-13, 13)]
        out += [MOVER(CALM(BOAT(0, 0, 0, c, s, sd)), [[0, x, up, z, *t], [240, x + 0.6, up + 1.4, z, t[0] + 3, yaw + 6, t[2] - 4]], bob=[0.35, 70 + k * 6, k * 9])]; loose.append(FQ("cyl", [x, up / 2, z], [0.13, up + 0.6], "#e8d4a4")); loose.append(FQ("ball", [x, 0.2, z], [1.0, 0.6, 1.0], "#e8503a"))
    for k, b in enumerate(small): loose += UP(BOAT(*b), 2 + (k * 7 % 5) * 1.3)
    for k in range(46):                                                                    # people, crates, umbrellas and fruit over the far streets
        x, z = rr.uniform(-92, 92), rr.uniform(SHORE - 34, SHORE + 6); y = 11 + max(0, SHORE - z) * 0.62 + rr.uniform(4, 15)
        if k % 3 == 0: loose += FIG(x, y, z, k, up=True) + [FQ("cyl", [x, y - 3.4, z], [0.09, 7], "#e8d4a4")]
        elif k % 3 == 1: loose.append(FQ("box", [x, y, z], [2.0, 2.0, 2.0], "#b07a48", rotX=k * 31, rotY=k * 47, tex=WOODS))
        else: loose += [FQ("cyl", [x, y, z], [0.1, 1.3, 2.7], ("#e8503a", "#2f8a9e", "#f0b030")[k // 3 % 3], segments=8, rotZ=k * 29 % 60 - 30)]
    return out + [MOVER(CALM(loose), [[0, 0, 0, 0, 0, 0, 0], [240, 0.4, 2.2, 0, 0, 0, 0]], bob=[0.3, 80, 0])]
ROW = [(-27.0, -26, 90), (-27.4, -14.5, 90), (-27, -3, 90), (-27.3, 8.5, 90), (-27, 20, 90), (27.0, -26, -90), (27.4, -14.5, -90), (27, -3, -90), (27.3, 8.5, -90), (27, 20, -90)]
def TOWN(time=((0, 43202), (300, 43212)), seed=1, avoid=(), danger=False, stalls=True, back=False, detail=True):
    """the whole town. Square: x -21..21, z -34..30; the bay starts at z -62"""
    it = []; rr = __import__("random").Random(seed); ok = lambda a, b, r=1.6: all(math.hypot(a - p, b - q) > r + c for p, q, c in avoid)
    for k, (x, z, yaw) in enumerate(ROW):
        it += TAG(TOWNHOUSE(x, z, 8.9, 7.5, 8.2 + (k * 7 % 4) * 0.7, yaw, WALLS[(k * 3 + 1) % 8], ROOFS[k % 3], ("#2f7a8a", "#3a5c9e", "#c84a3a", "#3f7a52")[k % 4], seed=k + 3, awning=("#e8503a", None, "#2f8a9e", "#f0b030", None)[k % 5]) if detail else COTTAGE(x, 0, z, 10, 7.5, 9, yaw, k * 3 + 1))
    it += MOSAIC(RX, RZ + 1)
    n = 0
    for sx in (-1, 1):                                                                    # terraces
        for t, (x0, w_, y_) in enumerate(((33.5, 15, 8), (48.5, 15, 17.5), (63.5, 16, 27))):
            it += [P("box", [sx * (x0 + w_ / 2 + (20 if t == 2 else 0)), y_ / 2 - 0.4, -4], [w_ + (40 if t == 2 else 0), y_, 104], "#cdb996", tex={"kind": "stone", "tile": 3.2}, noCollide=True), P("box", [sx * (x0 + w_ / 2 + (20 if t == 2 else 0)), y_ - 0.3, -4], [w_ + 0.5 + (40 if t == 2 else 0), 0.5, 104.5], "#84a854", tex={"kind": "grit", "tile": 5, "strength": 0.8}, noCollide=True)]
            for k in range(24):                                                           # the lane in front of the houses: flags, garden beds, pots, people
                z = -54 + k * 4.4; e = sx * (x0 + 1.5); it.append(FQ("box", [e, y_ + 0.02, z], [2.8, 0.2, 4.3], ("#e0cca8", "#d4be98")[k % 2], tex=ST))
                if k % 3 == 0: it += CALM(FTREE(sx * (x0 + 12.6), y_, z, k + t, 0.8))
                if k % 4 == 1: it += CALM(FIG(e, y_ + 0.1, z, k + t))
                if k % 2: it += CALM([FQ("box", [sx * (x0 + 0.3), y_ + 0.6, z], [0.6, 1.2, 4.2], "#f0e0c0", tex=ST), FQ("ball", [sx * (x0 + 0.4), y_ + 1.5, z], [0.7, 0.6, 1.4], ("#e84a5a", "#5f9a3e", "#f0a030", "#e85ab0")[k // 2 % 4], flat=True, detail=1)])
            for k in range(10):
                z = -50 + k * 10.2 + rr.uniform(-0.3, 0.3); n += 1
                if (k + t * 3) % 9 == 8: it += CYPRESS_T(sx * (x0 + 5), z, 9 + rr.random() * 3, seed=n, count=700, y0=y_ - 0.2) + CYPRESS_T(sx * (x0 + 9), z + 2.6, 8, seed=n + 40, count=600, y0=y_ - 0.2); continue
                it += CALM(COTTAGE(sx * (x0 + 7.4 + rr.uniform(-0.8, 0.8)), y_ - 0.1, z, 8.2 + rr.random() * 0.6, 7, 7.0 + rr.random() * 5.0, -90 * sx, n * 3 + t))
    off = 43200 <= time[0][1] < 43259; it += FARCITY(off)
    for k in range(4): it += CALM(COTTAGE((-56, -28, 28, 44)[k], 0, -57, 9, 7, 9.6 + k % 2 * 2.4, 0, k * 5 + 2)) + (CALM(COTTAGE((-30, -10, 10, 30)[k], 0, 52, 11, 8, 8.5 + k % 2, 180, k * 3 + 1)) if back else [])
    it += [P("box", [0, 0.2, -62.5], [240, 1.4, 1.4], "#d8c8a8", tex={"kind": "stone", "tile": 2}, noCollide=True)] + CALM(PIER(18, -62, -96) + PIER(-20, -62, -88) + LIGHTHOUSE(64, -120, 1.5))
    it += [P("hills", [-120, -3, -340], [620, 58, 120], "#6f9a58", color2="#a8bc80", seed=4, noShadow=True), P("hills", [150, -3, -440], [900, 110, 160], "#7a94b0", color2="#a0b4c8", seed=9, noShadow=True)] + [P("hills", [sx * 190, -4, 10], [560, 74, 150], "#6f9a50", color2="#9cb870", rotY=90, seed=11 + sx, noShadow=True) for sx in (-1, 1)]
    if back: it += [P("hills", [0, -4, 210], [700, 84, 150], "#6f9a50", color2="#9cb870", seed=17, noShadow=True)]
    bits = [CASK(-19.6, -7.4), CASK(-18.4, -6.0, 1.4, 0.52), CRATE(19.4, -8.8, 1.5, ry=12), CRATE(17.8, -9.6, 1.2, ry=-20), BASKET(18.8, -6.6, 0.75, 0.8, "#f08a2a"), CASK(19.6, 14.4), CRATE(-19.2, 14.2, 1.5, ry=-10), BASKET(-17.6, 15.2, 0.7, 0.7, "#7ab04a"), LAMP_POST(-14, -21), LAMP_POST(14, -21), LAMP_POST(-19.5, 2.8), LAMP_POST(19.5, 2.8)] if stalls else []
    if stalls: bits += [STALL(-16.5, -14, 62, "#e8503a", "#fff4e0", 4), STALL(16.6, -15, -62, "#2f8a9e", "#fff4e0", 5)]
    for g in bits:
        if ok(g[0]["pos"][0], g[0]["pos"][2]): it += TAG(g)
    for x, z, s in ((-20.5, -20.5, 3), (20.5, -21, 5), (-20, 25.5, 7), (20.4, 26, 9)):
        if ok(x, z, 3): it += TREE(x, z, 2.7, 7.4, ["#5f9a3e", "#79b04c", "#4c8234", "#94c25e"], seed=s, count=2400)
    it += CALM(BUNTING(-22, 0, 11.6, -20, 15, ("#e8503a", "#fff4e0", "#2f8a9e", "#f0b030"), z1=-33) + BUNTING(0, 22, 11.6, -33, 15, ("#e8503a", "#fff4e0", "#2f8a9e", "#f0b030"), z1=-20))
    return [{"type": "wetfloor", "kind": "slab", "tile": 7, "area": [-34, -62, 34, 46], "color": "#e6d3b2", "color2": "#c4ac88", "wear": 0.6, "wet": 0.0}, {**SEA(-63), "size": [900, 300], "glint": "#ffffff", "glintGain": 1.2, "deep": "#1f86a8", "light": "#58c0cc", "line": "#eefaf8", "lineAmount": 0.4}, props(it)] + BAY(off) + TOWER([list(t) for t in time], danger)
# ---- things that float
def COW(chew=True, bell=True, drift=0, spots=1, look=0.0):
    """a small round-eyed cow, built round (0, 0, 0) at her feet, facing +z, 3.4 long. drift = degrees her legs paddle"""
    W_, K, PK, HF = "#fffaf2", "#2a2428", "#f4a8a4", "#4a3a34"; B = lambda x, y, z, s, c, **k: P("box", [x, y, z], s, c, name="COW", **k); it = [B(0, 2.35, -0.1, [2.1, 1.9, 3.3], W_)]
    pat = [([-1.07, 2.6, -0.7], [0.08, 1.1, 1.3]), ([1.07, 2.3, 0.4], [0.08, 1.2, 1.2]), ([0.3, 3.32, -0.6], [1.3, 0.08, 1.4]), ([1.07, 2.75, -1.2], [0.08, 0.8, 0.7]), ([-1.07, 2.1, 0.95], [0.08, 0.8, 0.7]), ([-0.5, 3.32, 0.8], [0.8, 0.08, 0.7])]
    it += [B(*p_, s, K) for p_, s in (pat if spots == 1 else [([-p_[0], p_[1], -p_[2] - 0.2], s) for p_, s in pat])] + [B(0, 1.36, -0.9, [0.9, 0.35, 0.8], PK)]
    for k, (sx, sz) in enumerate(((-1, -1.3), (1, -1.3), (-1, 1.1), (1, 1.1))):
        leg = [B(sx * 0.68, 0.95, sz, [0.62, 1.3, 0.62], W_), B(sx * 0.68, 0.2, sz, [0.68, 0.4, 0.68], HF)]; hip = [sx * 0.68, 1.5, sz]
        it += [dict(i, rock={"about": hip, "deg": 0.0, "period": 60, "phase": 0}) if not drift else dict(i, rock={"about": hip, "deg": drift * 0.5, "period": 44 + 5 * k, "phase": k * 0.27, "both": True}) for i in leg]
    hd = [B(0, 3.4, 2.05, [1.45, 1.45, 1.25], W_), B(-0.45, 3.7, 2.05, [0.62, 0.9, 1.29], K), B(0, 2.98, 2.78, [1.3, 0.72, 0.5], PK)] + [B(sx * 0.3, 3.05, 3.05, [0.16, 0.2, 0.06], "#b86a6c") for sx in (-1, 1)]
    hd += [B(sx * 0.4, 3.72, 2.7, [0.42, 0.42, 0.08], "#ffffff", rough=0.3) for sx in (-1, 1)] + [B(sx * 0.4 + look * 0.1, 3.68, 2.75, [0.2, 0.24, 0.06], "#17141a", rough=0.2) for sx in (-1, 1)] + [B(sx * 0.4, 3.87, 2.76, [0.46, 0.17, 0.1], (K if sx < 0 else "#e8dccc")) for sx in (-1, 1)]
    hd += [B(sx * 1.0, 3.85, 1.95, [0.7, 0.34, 0.2], (K if sx < 0 else W_), rotZ=-14 * sx) for sx in (-1, 1)] + [P("cyl", [sx * 0.5, 4.35, 1.95], [0.05, 0.55, 0.15], "#f0dcb0", rotZ=-16 * sx, name="COW") for sx in (-1, 1)]
    if chew: hd.append(B(0, 2.6, 2.72, [0.95, 0.22, 0.42], "#e89490", bob=[0.07, 22, 0]))
    if bell: hd += [B(0, 2.7, 1.55, [1.35, 0.26, 0.5], "#d8402e"), P("cyl", [0, 2.28, 1.85], [0.2, 0.42, 0.3], GILT, metal=0.95, rough=0.25, name="COW")]
    return it + hd + SWAY([B(0, 2.5, -1.85, [0.16, 1.3, 0.16], W_), B(0, 1.8, -1.85, [0.3, 0.4, 0.3], K)], 16, 50, 0, [0, 3.1, -1.8])
def MOVER(items, keys, **kw): return {"type": "mover", "items": items, "keys": [list(k) for k in keys], **kw}
BOB = [0.35, 60, 0]
def ROPE(a, b, **kw):
    k = lambda v: [list(q) for q in v] if isinstance(v[0], (list, tuple)) else [[0, *v]]
    return {"type": "rope", "a": k(a), "b": k(b), **kw}
def TIED(x, z, y0=2.6, y1=None, f0=0, f1=30, sag=0.0, dx=0.0, **kw):
    """ring in the ground, rope and belt for somebody who floats at (x, z); feet height y1 -> list of vfx"""
    y1 = y0 if y1 is None else y1; return [props(RING(x + dx, z + 0.2)), ROPE((x + dx, 0.4, z + 0.2), [[f0, x, y0 + 2.2, z], [f1, x, y1 + 2.2, z]], bobB=BOB, belt="b", sag=sag, r=0.12, **kw)]
def FLOATER(who, x, z, yaw, y, face="neutralTalk", faces=(), clip="floatTied", f0=0, y0=None, f1=30, **kw):
    """somebody on the end of a rope: (actor); add TIED(...) at the same place"""
    return CHAR(who, x, z, yaw, face, faces, kw.pop("clips", [AT(clip, 0)]), rise=[[0, y if y0 is None else y0], [f0, y if y0 is None else y0], [f1, y]], contactShadow=0.25, **kw)
def ROCKER():
    c = "#8a5430"; B = lambda x, y, z, s, **k: P("box", [x, y, z], s, k.pop("c", c), tex=WOODS, name="CHAIR", **k)
    it = [B(0, 1.05, 0.35, [2.3, 0.24, 2.1])] + [B(k * 0.52 - 1.04, 2.7, -0.82, [0.24, 3.2, 0.18]) for k in range(5)] + [B(0, 4.35, -0.82, [2.6, 0.5, 0.26]), B(0, 1.5, -0.82, [2.4, 0.26, 0.22])]
    it += [B(sx * 1.32, 2.15, 0.35, [0.3, 0.2, 2.2]) for sx in (-1, 1)] + [B(sx * 1.32, 1.5, 1.2, [0.2, 1.2, 0.2]) for sx in (-1, 1)] + [B(sx * 1.1, 0.55, z, [0.22, 1.0, 0.22]) for sx in (-1, 1) for z in (-0.6, 1.2)]
    it += [B(sx * 1.1, 0.1 + 0.05 * k * k, k * 0.62 + 0.3, [0.24, 0.2, 0.72], rotX=-9 * k) for sx in (-1, 1) for k in (-2, -1, 0, 1, 2)]
    return CALM(it)
def STRAPS(): return CALM([P("box", [0, y, 0.0], [2.12, 0.3, 1.14], "#e8503a", name="CHAIR", tex={"kind": "fabric", "tile": 0.6}) for y in (2.45, 3.2)] + [P("box", [0, y, 0.6], [0.4, 0.42, 0.08], GILT, metal=0.9, name="CHAIR") for y in (2.45, 3.2)])
def DOGM(fur="#c8884a", cream="#f6e6c8", mouth=None):
    B = lambda x, y, z, s, c, **k: P("box", [x, y, z], s, c, name="DOG", **k)
    it = [B(0, 1.25, 0, [1.15, 1.05, 2.1], fur), B(0, 0.98, 0.3, [1.18, 0.5, 1.2], cream), B(0, 2.25, 1.15, [1.3, 1.15, 1.1], fur), B(0, 2.02, 1.85, [0.72, 0.56, 0.6], cream), B(0, 2.24, 2.16, [0.3, 0.2, 0.12], "#1a1414"), B(0, 1.62, 1.0, [1.2, 0.2, 0.9], "#2f8a9e"), B(0, 1.72, 2.1, [0.34, 0.5, 0.1], "#f07a80")]
    for k, (sx, sz) in enumerate(((-1, -0.75), (1, -0.75), (-1, 0.72), (1, 0.72))): it += [dict(i, rock={"about": [sx * 0.36, 0.8, sz], "deg": 32, "period": 14, "phase": k * 0.5, "both": False}) for i in [B(sx * 0.36, 0.42, sz, [0.36, 0.85, 0.36], fur), B(sx * 0.36, 0.1, sz + 0.05, [0.42, 0.24, 0.48], cream)]]
    it += [B(sx * 0.34, 2.5, 1.71, [0.2, 0.26, 0.06], "#1a1414") for sx in (-1, 1)] + SWAY([B(-0.72, 2.6, 1.05, [0.2, 0.8, 0.5], "#8a5428")], 24, 18, 0, [-0.62, 2.7, 1.05]) + SWAY([B(0.72, 2.6, 1.05, [0.2, 0.8, 0.5], "#8a5428")], -24, 18, 0, [0.62, 2.7, 1.05])
    return it + SWAY([B(0, 2.0, -1.15, [0.26, 1.0, 0.26], fur)], 26, 12, 0, [0, 1.6, -1.15])
def CART():
    it = [P("box", [0, 1.7, 0], [3.0, 0.24, 4.6], "#a86a3c", tex=WOODS, name="CART")] + [P("box", [sx * 1.5, 2.3, 0], [0.18, 1.1, 4.6], "#3a8aa0", tex=WOODS, name="CART") for sx in (-1, 1)] + [P("box", [0, 2.3, -2.3], [3.0, 1.1, 0.18], "#3a8aa0", tex=WOODS, name="CART")] + [P("box", [sx * 1.0, 1.7, 3.6], [0.2, 0.2, 3.0], "#8a5430", tex=WOODS, name="CART") for sx in (-1, 1)]
    for sx in (-1, 1): it += [TURN([sx * 1.85, 1.2, -0.4], [[0.95, -0.12], [1.2, -0.12], [1.2, 0.12], [0.95, 0.12]], "#6a3f22", rotZ=90, name="CART"), P("cyl", [sx * 1.85, 1.2, -0.4], [0.24, 0.4], "#d8a040", rotZ=90, name="CART")] + [P("box", [sx * 1.85, 1.2, -0.4], [0.12, 2.0, 0.16], "#c8864c", rotX=a, name="CART") for a in (0, 45, 90, 135)]
    q = __import__("random").Random(4); return it + [P("ball", [q.uniform(-1.1, 1.1), 2.3 + q.random() * 0.8, q.uniform(-1.9, 1.9)], [0.36], q.choice(["#e8402c", "#f08a2a", "#d83828"]), detail=2, rough=0.4, name="CART") for _ in range(26)]
def LOOSE(n, f0, dur, area=(-17, -26, 17, 4), seed=1, up=(7, 26), y0=0.4, avoid=(), start=0.0):
    """apples, buckets, hats, melons and crates that lift off the ground and drift up, each with its own turn. start = share of the climb already done at frame 0"""
    r = __import__("random").Random(seed); out = []
    for k in range(n):
        for _ in range(60):
            x, z = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
            if all(math.hypot(x - a, z - b) > c for a, b, c in avoid): break
        else: continue
        h = r.uniform(*up); t0 = f0 + r.uniform(0, 14); an = lambda sp: {"anim": {"f0": t0, "f1": t0 + dur, "ease": "linear", "from": {"pos": [0, h * start, 0], "rot": [0, 0, 0]}, "to": {"pos": [r.uniform(-2, 2) * 0, h, 0], "rot": [sp[0], sp[1], sp[2]]}, "about": [x, y0, z]}}
        sp = [r.uniform(-160, 160) for _ in range(3)]; kd = k % 6; a = an(sp)
        if kd in (0, 3, 5): its = [P("ball", [x, y0, z], [0.42], ("#e8402c", "#f0a030", "#8ac040")[k % 3], detail=3, rough=0.35), P("cyl", [x, y0 + 0.46, z], [0.04, 0.24], "#5a3a20")]
        elif kd == 1: its = [TURN([x, y0 - 0.4, z], [[0, 0], [0.5, 0], [0.68, 1.0], [0.74, 1.0], [0.74, 1.08], [0.6, 1.08], [0.44, 0.1], [0, 0.1]], "#8fa4b4", metal=0.7, rough=0.35)]
        elif kd == 2: its = [P("cyl", [x, y0, z], [1.0, 0.1], "#e8c878", tex={"kind": "fabric", "tile": 0.4}), P("cyl", [x, y0 + 0.3, z], [0.5, 0.55, 0.58], "#e8c878", tex={"kind": "fabric", "tile": 0.4}), P("cyl", [x, y0 + 0.14, z], [0.6, 0.16], "#c8402e")]
        else: its = [P("box", [x, y0 + 0.3, z], [1.2, 1.2, 1.2], "#c08a52", tex={"kind": "wood", "tile": 0.9})] + [P("box", [x, y0 + 0.3 + s * 0.5, z], [1.3, 0.18, 1.3], "#8a5e38") for s in (-1, 1)]
        out += [dict(i, **a, noCollide=True) for i in its]
    return out
def STACK(s=1.7, n=900):
    """the haystack: a soft heap thatched with loose straws that hang down its sides"""
    r = __import__("random").Random(5); prof = [(1.95, 0.0), (2.1, 0.8), (1.8, 1.9), (0.95, 2.9), (0.1, 3.4)]; it = [dict(i, soft=True, name="HAY", color="#fdeab0") for i in HAYSTACK(HX, HZ, s)]
    for k in range(n):
        h = r.random() ** 1.15 * 3.35; j = next(q for q in range(4) if h <= prof[q + 1][1]); t = (h - prof[j][1]) / (prof[j + 1][1] - prof[j][1]); R = prof[j][0] + (prof[j + 1][0] - prof[j][0]) * t; sl = math.degrees(math.atan2(prof[j][0] - prof[j + 1][0], prof[j + 1][1] - prof[j][1]))
        a = r.uniform(0, 360); x, z = HX + math.sin(math.radians(a)) * (R * s + 0.04), HZ + math.cos(math.radians(a)) * (R * s + 0.04)
        it.append(P("box", [round(x, 3), round(h * s, 3), round(z, 3)], [0.12, r.uniform(0.9, 1.9), 0.05], r.choice(["#ffe9a0", "#f6d878", "#e8c058", "#fff2bc", "#d8ac48"]), rotY=a, rotX=-sl + r.uniform(-16, 10), rotZ=r.uniform(-26, 26), order="YXZ", noCollide=True, noShadow=k % 3 > 0))
    return it
def STRAW(x, z, n=60, seed=1, r=4.2): return CALM([P("box", [x + rr_.gauss(0, r * 0.5), 0.07, z + rr_.gauss(0, r * 0.5)], [0.07, 0.05, 0.9], rr_.choice(["#f2d680", "#d8b050", "#ffe8a0"]), rotY=rr_.uniform(0, 180)) for rr_ in [__import__("random").Random(seed)] for _ in range(n)])
def PUFFS(y0, n=9, seed=2, spread=70, near=16, z=(-70, 30)): 
    r = __import__("random").Random(seed); return [{"type": "steam", "pos": [sx * r.uniform(near, spread), y0 + r.uniform(-9, 9), r.uniform(*z)], "count": 7, "spread": 9, "rise": 1.6, "size": 6.5, "period": 300, "color": "#ffffff", "opacity": 0.42} for k in range(n) for sx in [(-1, 1)[k % 2]]]
def GULLS(n, y, seed=1, x=(-14, 14), z=(-22, 0), f1=240, dx=30):
    r = __import__("random").Random(seed); return [P("gull", [r.uniform(*x), r.uniform(*y), r.uniform(*z)], [r.uniform(1.8, 2.6), 0.2, 1], "#fbf8f2", rotY=90 if k % 2 else -90, seed=k, soft=True, noCollide=True, noShadow=True, anim={"f0": 0, "f1": f1, "ease": "linear", "from": {"pos": [0, 0, 0]}, "to": {"pos": [(dx if k % 2 else -dx), r.uniform(-1, 3), r.uniform(-4, 4)]}}) for k in range(n)]
OLD = ["#c8a06a", "#6e4a2a"]                                                              # his rope: thin, brown, older than everybody else's
SH = lambda x, z, e=30: {"shadow": {"focus": [x, 0, z], "extent": e}}
dur = lambda a, b: fr(b) - fr(a)
N_ON = [[0, 43202], [300, 43212]]                                                         # just after noon

# 1. hook: the clock strikes twelve and everything that isn't tied down leaves the ground
at(0); L1 = dur(0, 13)
S("hook", at(0), D, [FLOATER("kit", RX, RZ + 1, 0, 3.3, "scream", [(2, "nervous"), (3, "bigHappy"), (7, "neutralTalk"), (12, "smug")], f0=0, y0=2.0, f1=16, talk=True), FLOATER("girl", -7.4, -1.5, 24, 3.6, "bigHappy", f0=0, y0=1.6, f1=26), FLOATER("smith", 7.6, -4.0, -20, 3.0, "deadpan", f0=0, y0=1.2, f1=30), FLOATER("ama", -4.4, -12, 10, 4.2, "neutralTalk", f0=0, y0=2.4, f1=30), FLOATER("farmer", 5.0, -14, -8, 3.6, "bigHappy", f0=0, y0=1.8, f1=28)],
  FLY([((1.8, 2.7, 19.0), (0, 6.0, 6), 0), ((2.6, 5.4, 22.5), (0, 5.7, 2), 0.3), ((5, 15, 36), (0, 11.0, -16), 0.66), ((7, 24, 45), (0, 11.5, -24), 1)], WIDE),
  vfx=TOWN([[0, 43200.2], [L1, 43200.2 + L1 / 30]], 1, [(0, 9, 5), (-7, -1, 3), (7, -4, 3)]) + TIED(RX, RZ + 1, 2.0, 3.3, 0, 16, colors=OLD) + TIED(-7.4, -1.5, 1.6, 3.6, 0, 26) + TIED(7.6, -4, 1.2, 3.0, 0, 30) + TIED(-4.4, -12, 2.4, 4.2, 0, 30) + TIED(5, -14, 1.8, 3.6, 0, 28) +
  [props(LOOSE(46, -14, L1 + 40, start=0.12, seed=3, avoid=[(0, 8, 3.4), (-7.4, -1.5, 2.6), (7.6, -4, 2.6), (-4.4, -12, 2.6), (5, -14, 2.6)], area=(-18, -28, 18, 14))), props(LOOSE(20, -14, L1 + 40, start=0.12, seed=23, area=(-15, 13, 15, 34), up=(5, 14), avoid=[(2, 18, 5.5), (3, 24, 3.5), (5, 35, 6)])), props(TAG(BASKET(-9.5, 21, 0.9, 0.9, "#f08a2a")), TAG(CASK(-12, 24)), TAG(CASK(12.5, 27)), TAG(CRATE(11, 20, 1.6, ry=14)), TAG(CRATE(-13.5, 31, 1.7, ry=-12)), TAG(BASKET(14, 33, 0.9, 0.9, "#8ac040"))), MOVER(CALM(CART()), [[0, -7.6, 6.2, 5, -14, 40, -16], [L1 + 20, -12, 15, 3, 24, 74, -14]], ease="linear"), props(GULLS(5, (20, 32), 5))],
  sfx=[snd("bell_big", at=1, gain=-2), snd("whoosh_air", at=4, gain=-8), snd("bell_big", at=48, gain=-7)], dress=False, shadow={"focus": [0, 0, -8], "extent": 62})

# 2. one minute earlier: the clock says 11:59, the town ties itself down
at(13); L2 = dur(13, 20)
KNOT = [AT("yankLoop", 0)]
S("ties", at(13), D, [CHAR("smith", -5.2, 1.5, 28, "nervous", clips=[AT("yankLoop", 0)]), CHAR("girl", 0.4, -3.0, 0, "worried", clips=[AT("yankLoop", 3)]), CHAR("farmer", 5.6, 2.2, -30, "nervous", clips=[AT("yankLoop", 4)]), CHAR("ama", -8.8, -7.5, 30, "worried", clips=[AT("yankLoop", 6)]), CHAR("strong", 9.0, -7.0, -24, "deadpan", clips=[AT("yankLoop", 7)])],
  FLY([((0.6, 21.5, -8), (0, CY - 0.6, -36), 0), ((0.8, 19.5, -1), (0, 26.5, -36), 0.3), ((1.4, 7.6, 15), (0, 8.0, -10), 0.72), ((1.6, 4.0, 17.5), (0, 4.6, 0), 1)], WIDE),
  vfx=TOWN([[0, 43140 + 8], [L2, 43148 + L2 / 30]], 2, [(-5, 2, 4), (0, -3, 3), (6, 2, 4), (-9, -7, 3), (9, -7, 3)]) + [props(sum([RING(x, z) for x, z in ((-3.0, 5.2), (1.9, -0.9), (3.2, 5.6), (-6.6, -4.4), (6.6, -4.0))], []))] +
  [ROPE((-3.0, 0.4, 5.2), (-5.2, 2.2, 1.5), belt="b", beltYaw=28, sag=0.25), ROPE((1.9, 0.4, -0.9), (0.4, 2.2, -3.0), belt="b", sag=0.7), ROPE((3.2, 0.4, 5.6), (5.6, 2.2, 2.2), belt="b", beltYaw=-30, sag=0.25), ROPE((-6.6, 0.4, -4.4), (-8.8, 2.2, -7.5), belt="b", beltYaw=30, sag=0.7), ROPE((6.6, 0.4, -4), (9, 2.2, -7), belt="b", beltYaw=-24, sag=0.3)],
  crowds=[CROWD_AT(crowd([-13, -31, 13, -13], 10, "market", 0, 6, mood="stunned"), [(-15, -22, -13, -20), (13, -22, 15, -20)])],
  sfx=[snd("clock_tick", at=0, gain=-4), snd("clock_tick", at=30, gain=-6), snd("rope_creak", at=round(L2 * 0.6), gain=-4)], dress=False)

# 3. Grandma. The dog. Almost every cow. (one flight past all three, each centred on its word)
at(20); L3 = dur(20, 26); d3, c3 = lf(21) / L3, lf(23) / L3; GX, DX_ = -13.0, 0.0; COWX = (8.0, 12.2, 16.4, 20.2); QZ = -2.0
cow3 = []
for k, x in enumerate(COWX):
    if k == 2: cow3 += [ROPE((x, 0.4, QZ - 1.6), (x + 0.3, 4.6, QZ - 0.6), bobB=[0.3, 50, 0.3], wave=0.5, r=0.12), MOVER(CALM([TURN([0, 0, 0], [[0.78, -0.17], [0.92, -0.17], [0.92, 0.17], [0.78, 0.17]], "#d8402e"), P("cyl", [0, -0.45, 0.85], [0.24, 0.5, 0.36], GILT, metal=0.95, rough=0.25)]), [[0, x + 0.3, 4.6, QZ + 0.3, 14, 0, 10]], bob=[0.3, 50, 0.3], tilt=[9, 46, 0]), props(RING(x, QZ - 1.6))]
    else: cow3 += [MOVER(CALM(COW(drift=26, spots=1 + k % 2)), [[0, x, 2.0 + 0.5 * (k % 2), QZ, 0, -4 + 5 * k, 0]], bob=[0.35, 60, 0.2 * k], tilt=[3, 80, 0.3 * k]), props(RING(x, QZ - 1.6)), ROPE((x, 0.4, QZ - 1.6), (x, 3.6 + 0.5 * (k % 2), QZ - 0.6), bobB=[0.35, 60, 0.2 * k], r=0.12)]
S("three", at(20), D, [CHAR("gran", GX, QZ, 6, "happyArcs", clips=[AT("sitFloat", 0)], y=2.4, contactShadow=0.2)],
  FLY([((GX + 1.4, 4.4, 11.5), (GX + 0.3, 5.6, QZ), 0), ((GX + 2.4, 4.3, 11.2), (GX + 0.6, 5.6, QZ), max(0.05, d3 - 0.07)), ((1.4, 3.6, 12.0), (0.2, 6.4, QZ), min(d3 + 0.13, c3 - 0.14)), ((2.2, 3.7, 12.0), (0.5, 6.3, QZ), c3 - 0.06), ((13.6, 3.9, 17.0), (15.0, 4.9, QZ), min(0.86, c3 + 0.2)), ((14.4, 3.8, 16.2), (15.5, 4.9, QZ), 1)], NORMAL),
  vfx=TOWN(N_ON, 3, [(GX, QZ, 6), (0, QZ, 5), (8, QZ, 4), (12, QZ, 5), (16, QZ, 5), (20, QZ, 4)], back=False) + [MOVER(ROCKER() + STRAPS(), [[0, GX, 2.4, QZ, 0, 6, 0]], bob=BOB)] + sum([[props(RING(GX + s * 2.6, QZ + 0.6)), ROPE((GX + s * 2.6, 0.4, QZ + 0.6), (GX + s * 1.15, 3.0, QZ + 0.4), bobB=BOB, r=0.12)] for s in (-1, 1)], []) +
  [MOVER(CALM([P("ball", [0, 0, 0], [0.5], "#e85a8a", detail=2)]), [[0, GX + 2.4, 5.2, QZ + 1.6, 0, 0, 0], [L3, GX + 2.7, 7.2, QZ + 1.6, 200, 90, 0]], ease="linear"), ROPE((GX + 0.3, 5.0, QZ + 1.8), [[0, GX + 2.4, 5.2, QZ + 1.6], [L3, GX + 2.7, 7.2, QZ + 1.6]], r=0.035, sag=0.5, colors=["#ff8ab0", "#e85a8a"]),
   MOVER(CALM(DOGM()), [[0, 0, 5.0, QZ, 0, 22, 0]], bob=[0.5, 44, 0], tilt=[7, 40, 0]), ROPE((-1.6, 0.4, QZ + 0.4), (0.3, 6.7, QZ + 0.9), bobB=[0.5, 44, 0], r=0.07, wave=0.15, colors=["#e8503a", "#a83020"]), props(RING(-1.6, QZ + 0.4)), props(LOOSE(16, -40, 400, (-17, -24, 17, -8), 8, (8, 20)))] + cow3,
  sfx=[snd("pop_soft", at=1, gain=-8), snd("whoosh_short", at=max(0, lf(21) - 6), gain=-9), snd("woof", at=lf(22), gain=-6), snd("whoosh_short", at=max(0, lf(23) - 6), gain=-9), snd("rope_creak", at=lf(25), gain=-6)], dress=False, shadow={"focus": [3, 0, -4], "extent": 44})

# 4. I use the same old rope: he shows it, proud. It is held together with a plaster
at(26); L4 = dur(26, 32); KZ = RZ + 1
S("oldrope", at(26), D, [KIT(-1.0, KZ, 14, "smug", [(29, "bigHappy"), (31, "smug")], [AT("holdOut", 2)]), CHAR("strong", 6.6, -6, -24, "deadpan", clips=[AT("yankLoop", 0)]), CHAR("girl", -7.2, -6.5, 24, "worried")],
  DOF(path([((2.6, 3.6, 18.6), (0.2, 2.2, KZ)), ((2.2, 4.6, 17.0), (-0.3, 3.6, KZ))], NORMAL, ease="easeInOutSine"), 0.006, maxblur=0.006),
  vfx=TOWN([[0, 43188], [L4, 43188 + L4 / 30]], 4, [(0, KZ, 5), (3, 12, 4), (6.6, -6, 3), (-7, -6, 3)]) + [props(RING(3.0, KZ + 1.4), CALM([P("box", [-0.85, 3.02, KZ + 2.68], [0.62, 0.36, 0.36], "#f4b8a0", rotY=14)])), ROPE((3.0, 0.4, KZ + 1.4), (1.05, 3.0, KZ + 2.3), colors=OLD, r=0.1, sag=0.9, frays=26), ROPE((-1.65, 3.02, KZ + 2.95), (1.05, 3.0, KZ + 2.3), colors=OLD, r=0.1, sag=0.12, frays=18), ROPE((-1.65, 3.02, KZ + 2.95), (-1.0, 2.2, KZ), colors=OLD, r=0.1, sag=0.3, belt="b", beltYaw=14),
   ROPE((5.0, 0.4, -3.4), (6.6, 2.2, -6), belt="b", beltYaw=-24, sag=0.3), ROPE((-5.6, 0.4, -4), (-7.2, 2.2, -6.5), belt="b", beltYaw=24, sag=0.6), props(RING(5, -3.4), RING(-5.6, -4))],
  sfx=[snd("rope_creak", at=8, gain=-4), snd("clock_tick", at=2, gain=-8), snd("clock_tick", at=32, gain=-8)], dress=False)

# 5. today, it snapped: the last threads let go
at(32); L5 = dur(32, 35); sn = lf(34) + 4
S("snap", at(32), D, [KIT(RX, KZ, 0, "worried", [(33, "hollowShock"), (34, "scream")], [AT("floatTied", 0), AT("lookDown", 0)], rise=[[0, 3.6], [sn, 3.8], [L5, 9.5]], contactShadow=0.2)],
  DOF(path([((2.6, 3.0, 20.6), (0.0, 4.9, KZ)), ((2.0, 2.7, 18.6), (0.0, 5.2, KZ))], NORMAL, ease="easeInOutSine", shake=[{"f0": sn, "f1": sn + 9, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]), 0.008, at=(0, 3, KZ), maxblur=0.008),
  vfx=TOWN(N_ON, 5, [(0, KZ, 5), (1.5, 13, 3)]) + [props(RING(RX, KZ + 0.2), LOOSE(18, -60, 420, (-16, -26, 16, 0), 12, (10, 26))), ROPE((RX, 0.4, KZ + 0.2), [[0, RX, 5.8, KZ], [sn, RX, 6.0, KZ], [L5, RX, 11.7, KZ]], bobB=BOB, belt="b", colors=OLD, r=0.2, frays=54, snap=sn, free=5.0)],
  sfx=[snd("rope_creak", at=0, gain=0), snd("snap", at=sn, gain=2), snd("whoosh_quick", at=sn + 3, gain=-5)], dress=False)

# 6. up he goes: one shot, past the roofs, the birds and a cow who is not bothered at all
at(35); L6 = dur(35, 49); UPX, UPZ = 0.0, 2.0; rf, bf, cf = lf(40), lf(43), lf(46); RISE6 = [[0, 5.0], [rf, 19], [bf, 41], [cf, 63.5], [L6, 70.5]]; COW6 = (5.6, 63.0, -1.0)
ka = lambda f: next((a[1] + (b[1] - a[1]) * (f - a[0]) / (b[0] - a[0]) for a, b in zip(RISE6, RISE6[1:]) if f <= b[0]), RISE6[-1][1])
S("up", at(35), D, [KIT(UPX, UPZ, 12, "scream", [(38, "nervous"), (41, "worried"), (44, "scream"), (47, "nervous")], [AT("floatPanic", 0)], rise=RISE6, contactShadow=0.0)],
  FLY([((6.4, ka(0) + 4.6, UPZ + 13), (0.4, ka(0) + 3.0, UPZ), 0), ((7.4, ka(rf) + 7.0, UPZ + 14), (0.2, ka(rf) + 1.6, UPZ), rf / L6), ((3.0, ka(bf) + 8.5, UPZ + 15), (0.4, ka(bf) + 1.8, UPZ), bf / L6), ((0.4, ka(cf) + 6.4, UPZ + 15.5), (2.6, ka(cf) + 2.0, UPZ), cf / L6), ((-0.4, ka(L6) + 2.4, UPZ + 15.5), (2.8, ka(L6) - 0.4, UPZ), 1)], WIDE),
  vfx=TOWN(N_ON, 6, [(0, 4, 5)], back=False) + PUFFS(46, 10, 3, 60, 17) + [props(LOOSE(30, -80, 400, (-18, -28, 18, 8), 15, (14, 44)), GULLS(12, (33, 49), 6, (-12, 13), (-7, 5), 220, 26)), MOVER(CALM(COW(drift=30, look=-1.2, bell=False)), [[0, *COW6, 0, -34, 0], [L6, COW6[0] - 0.3, COW6[1] + 1.4, COW6[2], 0, -22, 0]], bob=[0.4, 70, 0], tilt=[6, 100, 0]), ROPE((UPX - 0.2, 4.6, UPZ + 1), (UPX - 0.2, 7.2, UPZ + 0.7), r=0.12, colors=OLD) if False else props([])],
  sfx=[snd("whoosh_air", at=0, gain=-4), snd("whoosh_short", at=max(0, rf - 4), gain=-8), snd("gull", at=max(0, bf - 6), gain=-6), snd("moo", at=cf + 4, gain=-3)], dress=False)

# 7. the clock: over his shoulder, then right into the dial. Ten seconds left
at(49); L7 = dur(49, 57); tk = lf(54); K7 = (-1.6, 40.0, -5.0)
S("clock", at(49), D, [KIT(K7[0], K7[2], 184, "hollowShock", [], [AT("floatPanic", 0)], y=K7[1], talk=None, contactShadow=0.0)],
  FLY([((1.6, 47.4, 7.5), (-0.6, 35.5, -26), 0), ((1.9, 45.4, 3.5), (-0.2, 33.5, -30), max(0.2, tk / L7 - 0.14)), ((0.9, 33.0, -15.0), (0, CY + 0.2, CZ), min(0.85, tk / L7 + 0.16)), ((0.5, 31.6, -18.0), (0, CY + 0.1, CZ), 1)], NORMAL),
  vfx=TOWN([[0, 43250 - tk / 30 + 0.02], [tk, 43250.02], [L7, 43250.02 + (L7 - tk) / 30]], 7, danger=True) + [props(LOOSE(26, -80, 400, (-18, -30, 18, 4), 21, (12, 40), avoid=[(0, -26, 7), (0, -14, 5)]), GULLS(3, (30, 40), 9, (-26, -12), (-34, -20), 220, 12))],
  sfx=[snd("clock_tick", at=1, gain=-6), snd("whoosh_quick", at=max(0, tk - 6), gain=-8), snd("clock_tick", at=tk, gain=4), snd("clock_tick", at=tk + 30, gain=4)], dress=False, shadow={"focus": [0, 20, -36], "extent": 40})
CALLOUT(54, "10", "number", sub="SECONDS", y=0.14)

# 8. and gravity always comes back: he looks down, and the town is very small
at(57); L8 = dur(57, 62); Y8 = 74.0
S("back", at(57), D, [KIT(-0.6, 4, 8, "neutralTalk", [(58, "worried"), (60, "nervous")], [AT("floatTied", 0), AT("lookDown", 0), AT("lookUp", lf(60) - 3)], y=Y8, contactShadow=0.0)],
  path([((2.0, Y8 + 14.5, 14.2), (-0.4, Y8 + 1.2, 3.0)), ((1.4, Y8 + 12.2, 12.0), (-0.5, Y8 + 2.0, 3.4))], WIDE, ease="easeInOutSine"),
  vfx=TOWN([[0, 43254], [L8, 43254 + L8 / 30]], 8, back=True) + PUFFS(48, 8, 5, 60, 22) + [props(LOOSE(30, -80, 400, (-22, -40, 22, 26), 33, (18, 62), avoid=[(0, 6, 6)]), GULLS(5, (34, 50), 12, (-20, 20), (-20, 16), 240, 24))],
  sfx=[snd("whoosh_air", at=0, gain=-8), snd("clock_tick", at=4, gain=-5), snd("clock_tick", at=34, gain=-4), snd("riser_fear", at=0, gain=-12)], dress=False)

# 9. so he grabs the cow; she chews
at(62); L9 = dur(62, 67); gf = lf(64); CW = (1.5, Y8, 3.0)
S("grab", at(62), D, [KIT(-0.2, 0.9, 8, "scream", [(63, "worried"), (65, "eyesClosedTalk"), (66, "nervous")], [AT("floatPanic", 0), AT("hugOver", gf)], rise=[[0, Y8 + 5.5], [max(4, gf - 3), Y8 + 3.4], [gf + 5, Y8 + 0.35], [L9, Y8 + 0.4]], path=[{"f": 0, "pos": [-4.6, -0.6]}, {"f": max(4, gf - 3), "pos": [-2.2, 0.2]}, {"f": gf + 5, "pos": [CW[0] - 1.0, CW[2] - 1.45]}, {"f": L9, "pos": [CW[0] - 1.0, CW[2] - 1.45]}], contactShadow=0.0)],
  path([((2.4, Y8 + 5.6, 17.5), (1.2, Y8 + 3.6, 3.0)), ((3.2, Y8 + 4.6, 15.2), (1.6, Y8 + 3.2, 3.0))], NORMAL, ease="easeInOutSine"),
  vfx=TOWN([[0, 43257], [L9, 43257 + L9 / 30]], 9) + PUFFS(66, 12, 7, 60, 20, (-90, -10)) + [MOVER(CALM(COW(drift=22, look=-0.4, bell=False)), [[0, *CW, 0, 50, 0], [gf + 3, *CW, 0, 50, 0], [gf + 8, CW[0] + 0.1, CW[1] - 0.5, CW[2] + 0.1, 0, 52, 0], [L9, *CW, 0, 50, 0]], bob=[0.08, 50, 0]), props(GULLS(5, (Y8 - 14, Y8 + 4), 14, (-22, 22), (-40, -14), 220, 20))],
  sfx=[snd("whoosh_quick", at=max(0, gf - 3), gain=-6), snd("pillow", at=gf + 4, gain=-2), snd("moo", at=gf + 14, gain=-1)], dress=False)

# 10. gravity is back
at(67); L10 = dur(67, 68); hit = L10 - 9; g0 = 7
fall = [[0, Y8], [g0, Y8 + 0.4]] + [[round(g0 + (hit - g0) * t, 2), round(Y8 + 0.4 - (Y8 - 4.4) * t ** 1.7, 2)] for t in (0.12, 0.25, 0.4, 0.55, 0.7, 0.85, 1.0)]; fx_ = lambda y: HX * (1 - (y - 4.8) / (Y8 - 4.8)); fz_ = lambda y: 3.0 + (HZ - 3.0) * (1 - (y - 4.8) / (Y8 - 4.8))
S("fall", at(67), D, [KIT(-1.0, 3, 8, "scream", [], [AT("hugOver", 0), AT("lookUp", 0)], rise=fall, path=[{"f": f, "pos": [round(-0.8 + fx_(y) * 0.92, 2), round(fz_(y) - 1.45, 2)]} for f, y in fall], contactShadow=0.0)],
  {"fov": WIDE, "fly": True, "keys": [{"f": f, "pos": [round(fx_(y) * 0.92 + 2.2, 2), round(max(17.0, y + 12.5 + 3 * k / 9), 2), round(fz_(y) + 7.5 + k * 0.35, 2)], "target": [round(fx_(y) * 0.92 + 0.1, 2), round(max(4.0, y - 3), 2), round(fz_(y) - 0.6, 2)]} for k, (f, y) in enumerate(fall)] + [{"f": L10, "pos": [HX * 0.92 + 2.2, 15.5, HZ + 11], "target": [HX * 0.92 + 0.1, 3.4, HZ]}], "shake": [{"f0": hit, "f1": hit + 9, "ampDeg": [0.9, 0.9], "mode": "alt", "decay": 0.78}]},
  vfx=TOWN([[0, 43260], [L10, 43260 + L10 / 30]], 10, [(HX, HZ, 6)], back=True) + PUFFS(44, 9, 9, 50, 14) + [props(STACK(), STRAW(HX, HZ, 90)), MOVER(CALM(COW(drift=16, bell=False)), [[f, round(fx_(y) * 0.92 + 0.3, 2), y - 0.35, round(fz_(y), 2), 0, 50, 0] for f, y in fall], ease="linear", tilt=[1.5, 40, 0]),
   {"type": "debris", "pos": [HX, 5.0, HZ], "f": hit, "n": 130, "colors": ["#f6dc84", "#e0b850", "#fff0b0"], "size": [0.1, 0.42], "speed": 0.6, "up": 0.7, "seed": 3}, {"type": "steam", "pos": [HX, 3.5, HZ], "count": 12, "spread": 5, "rise": 5, "size": 3.4, "color": "#f8e8b0", "opacity": 0.5, "on": [hit, 999]}],
  sfx=[snd("bell_big", at=2, gain=-6), snd("whoosh_air", at=g0, gain=0), snd("pillow", at=hit, gain=5), snd("boom", at=hit, gain=-6)], dress=False)

# 11. we landed in hay
at(68); L11 = dur(68, 72); TOPY = 5.3
S("hay", at(68), D, [KIT(HX - 1.5, HZ + 1.75, -8, "deadpan", [(69, "neutralTalk"), (71, "smug")], [AT("shrugOut", 0)], y=1.25, contactShadow=0.0)],
  DOF(path([((HX - 3.0, 5.0, 21.4), (HX - 0.5, 5.6, HZ)), ((HX - 2.4, 4.6, 18.8), (HX - 0.5, 5.7, HZ))], NORMAL, ease="easeOutSine"), 0.005, maxblur=0.006),
  vfx=TOWN([[0, 43262], [L11, 43262 + L11 / 30]], 11, [(HX, HZ, 6), (HX - 2, 14, 4)]) + [props(STACK(), STRAW(HX - 1, HZ + 2, 160, 4, 6)), MOVER(CALM(COW(drift=0, look=0.4, bell=False)), [[0, HX + 0.5, TOPY - 1.0, HZ, 0, -14, 6], [8, HX + 0.5, TOPY - 1.35, HZ, 0, -14, 4], [16, HX + 0.5, TOPY - 1.2, HZ, 0, -14, 4]]),
   props(CALM([P("box", [HX - 1.5 + a, y_, HZ + 1.75 + c], [0.08, 0.07, 1.0], q_, rotY=r_, rotX=t_) for a, y_, c, r_, t_, q_ in ((-0.3, 7.5, 0.1, 20, 20, "#f6dc84"), (0.25, 7.55, 0.2, -50, -24, "#ffe9a0"), (0.4, 7.45, -0.1, 80, 30, "#e8c058"), (-0.1, 7.6, 0, 130, -10, "#ffe9a0"), (0.9, 5.4, 0.1, 70, 10, "#f6dc84"), (-0.9, 5.4, 0.1, -60, 6, "#ffe9a0"))])),
   {"type": "leaves", "area": [HX - 9, HZ - 3, HX + 6, HZ + 8], "count": 60, "colors": ["#f6dc84", "#e0b850", "#fff0b0"], "size": [0.16, 0.36], "height": 12}],
  sfx=[snd("pop_soft", at=2, gain=-8), snd("pillow", at=6, gain=-8), snd("moo", at=lf(71) + 8, gain=-6)], dress=False)

# 12. now they share a rope... because it's noon again (runs into the first line)
END = 34; at(72); L12 = fr(77) - fr(72) + END + 14; nf = lf(77); C12 = (4.5, RZ - 0.4)
S("share", at(72), D, [KIT(RX - 1.4, RZ + 1, 6, "smug", [(74, "bigHappy"), (76, "smug"), (77, "neutralTalk")], [AT("shrugOut", lf(75)), AT("floatTied", nf + 6)], rise=[[0, 0], [nf + 6, 0], [nf + 46, 3.2]], contactShadow=0.4), CHAR("gran", -8.6, -4.5, 26, "happyArcs", clips=[AT("wave", 4)]), CHAR("smith", 9.6, -7.0, -26, "deadpan")],
  path([((2.8, 3.4, 20.5), (1.4, 4.4, 6)), ((2.2, 3.4, 19.8), (0.9, 5.9, 6))], WIDE, ease="easeInOutSine"),
  vfx=TOWN([[0, 43200 - nf / 30 + 0.02], [nf, 43200.02], [L12 + 30, 43201.02 + (L12) / 30]], 12, [(0, 8, 5), (4.5, 7, 5), (-8.6, -4, 3), (9.6, -7, 3)]) + [MOVER(CALM(COW(drift=14, look=-0.6)), [[0, C12[0], 0, C12[1], 0, -16, 0], [nf + 8, C12[0], 0, C12[1], 0, -16, 0], [nf + 50, C12[0] + 0.2, 3.0, C12[1], 0, -16, 4]], tilt=[1.5, 80, 0]), props(RING(1.6, RZ + 2.6)),
   ROPE((1.6, 0.4, RZ + 2.6), [[0, RX - 1.4, 2.2, RZ + 1], [nf + 6, RX - 1.4, 2.2, RZ + 1], [nf + 46, RX - 1.4, 5.4, RZ + 1]], belt="b", beltYaw=6, sag=0.3, r=0.17), ROPE((1.6, 0.4, RZ + 2.6), [[0, C12[0] - 0.7, 2.7, C12[1] + 1.5], [nf + 8, C12[0] - 0.7, 2.7, C12[1] + 1.5], [nf + 50, C12[0] - 0.5, 5.7, C12[1] + 1.5]], sag=0.3, r=0.17), props(LOOSE(30, nf + 4, 200, (-18, -28, 18, 0), 41, (10, 26), avoid=[(-8.6, -4.5, 3), (9.6, -7, 3), (0, 6, 6), (5, 6, 5)]))],
  sfx=[snd("pop_soft", at=2, gain=-8), snd("moo", at=lf(76) + 12, gain=-5), snd("bell_big", at=nf, gain=-2)], dress=False)

for s_ in shots: s_.setdefault("shadow", {"focus": [0, 0, -8], "extent": 62})
story = {"audio": "audio/gravity.wav", "hook": {"text": "GRAVITY TURNS OFF AT NOON", "highlight": "OFF", "y": 0.1}, "names": ["Klerk"], "sfx": [], "endHoldFrames": END, "callouts": CALLOUTS, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), separators=(",", ":"))
print(f"{len(shots)} shots written")
