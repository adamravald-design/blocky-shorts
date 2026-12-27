"""Every sound of "lumi" on the word its action happens on. usage: python projects/lumi/sounds.py -> projects/lumi/sounds.json (same numbers as blender/lumi_shots.py)"""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); w = json.load(open(D + "/words.json"))["words"]; W = lambda i: w[i]["t"]; E = lambda i: w[i]["end"]; C = lambda i: W(i) - .07; S = []
EVEN = {"m_breath": -8, "lx_drag": -5, "lx_hum": -6, "lx_hum2": -6, "w_yell": -4, "boom": -3, "lx_hand": -2}                 # long, dense recordings sit lower under the words
def on(t, kind, gain=0): S.append(dict(t=round(max(0, t), 3), type=kind, gain=gain + EVEN.get(kind, 0)))
def bed(a, b, kind, gain=0): S.append(dict(t=round(a, 3), type=kind, dur=round(b - a, 3), gain=gain))
# --- what the place sounds like: cold wind outside, muffled inside, the fire by the stove
for a, b, k, g in ((0, C(17), "hx_wind", 3), (C(17), C(26), "hx_wind", -5), (C(26), W(33), "hx_wind", -2), (W(33), C(39), "hx_wind", 3), (C(39), C(48), "hx_wind", -6), (C(48), C(68), "hx_wind", 2), (C(75), C(86), "hx_wind", 0), (C(86), C(127), "fire", -4), (C(127), C(133), "hx_wind", -4),
    (C(133), C(174), "hx_wind", -8), (C(174), C(188), "hx_wind", -3), (C(198), C(202), "hx_wind", 4), (C(202), C(231), "hx_wind", -5), (C(243), C(264), "hx_wind", -3), (C(264), C(299), "hx_wind", 0), (C(299), C(319), "hx_wind", 7), (C(319), C(330), "hx_wind", -4), (C(330), C(344), "hx_wind", 3), (C(344), C(367), "hx_wind", -3),
    (C(367), C(446), "hx_wind", 1), (C(446), C(460), "hx_wind", -2), (C(476), C(503), "fire", -4), (W(504), W(504) + 1.6, "hx_wind", -6)): bed(a, b, k, g)
# --- 1-5
on(0, "w_yell", 0); on(.02, "lx_hand", 5); on(1.15, "whoosh_air", 2); on(2.3, "m_breath", 2)
on(W(21) + .02, "lx_hand", 6); on(E(25) + .02, "m_breath", 5); on(W(28), "lx_tick", 0); on(W(31), "drip", -2); on(W(32) + .2, "drip", -4); on(W(33) - .05, "whoosh_air", 1); on(W(34) + .1, "lx_drag", 4); on(W(36), "lx_drag", 3); on(W(38) + .05, "lx_hand", 7)
on(W(41), "whoosh_quick", -3); on(W(43), "whoosh_quick", -5)
on(W(49), "whoosh_quick", 0); on(W(50) - .1, "lx_tap", 6); on(W(52), "lx_sash", 6); on(W(52) + .1, "w_yell", 1); on(W(52) + .1, "lx_drag", 4)
# --- 6-9
for k in range(4): on(C(55) + .15 + .42 * k, "lx_step", -4)
on(W(60), "lx_freeze", 2); on(W(64), "whoosh_quick", -2); on(W(72), "snore", -5); on(W(76), "whoosh_air", 0); on(W(80), "whoosh_quick", -2); on(W(83) - .08, "pop_soft_in", 0); on(W(84), "sizzle", -8)
# --- 10-14
on(W(87) - .1, "whoosh_quick", -5)
for k in range(9): on(W(88) + .16 * k, "sand", -13)
on(W(92), "teeth", -8); on(W(107), "whoosh_quick", -5)
for d in (W(122) + .17, W(123) + .20, W(124) + .27): on(d, "w_plip", -1); on(d, "lx_tick", -10)
on(W(130), "pop_soft_in", -4); on(W(135), "whoosh_quick", -6); on(W(138), "bell_pop", -8)
# --- 15-19
on(W(155) + .1, "lx_drag", 0); bed(W(156), W(162), "lx_stairs", 0); on(W(159), "whoosh_quick", -2); on(W(165), "knock", -4)
on(W(179) + .16, "lx_hand", 11); on(W(179) + .16, "boom", 4); on(W(181), "glass_break", -14); on(W(180) + .4, "creak", -2); on(W(186), "drip", 0); on(W(187), "drip", -3); on(W(187) + .25, "drip", -5)
bed(C(188), W(194), "lx_stairs", 2); on(W(194) + .2, "whoosh_quick", 0)
# --- 20-24: the second hand, the eyes
on(W(199), "whoosh_air", 3); on(W(201), "boom", 3); on(W(201), "m_breath", 3); on(W(204), "whoosh_quick", -5); on(W(207), "lx_tap", 2)
on(W(217) - .05, "lx_freeze", 7); on(W(222) + .3, "m_neck", 1); on(W(225), "m_breath", 5); on(W(229), "m_click", -2)
on(W(231), "whoosh_quick", 0); on(W(232), "w_yell", 0); bed(W(234), C(243), "lx_stairs", 4); on(W(234) + .1, "m_scream", 1)
on(W(239), "lx_freeze", 6); on(W(240), "whoosh_air", 0)
# --- 26-31: the door, the finger, the mitten
c0, c1 = W(246) - .02, W(249) + .1; on(c0, "lx_crack", 9); on(c0 + .25, "lx_crack2", 6); on(c1 - .1, "lx_crack2", 9); on(W(251), "whoosh_quick", -3)
for k in range(7): on(W(259) + .13 * k, "teeth", -8)
on(W(265) - .05, "creak", 5); on(W(266), "m_claw", 1); on(W(268), "lx_drag", -1); on(E(272) + .05, "m_breath", 3); on(W(276) + .05, "bell_pop", -4); on(W(280), "whoosh_quick", -5); on(W(286) + .1, "pop_soft_in", -4); on(W(289), "bell_pop", -3)
# --- 32-34
for k in range(5): on(C(299) + .1 + .45 * k, "lx_step", -2)
on(W(305), "whoosh_quick", -2); on(W(307), "m_breath", 0); bed(W(312), C(319), "lx_run", 5); on(W(315), "lx_drag", 1); on(W(323) - .1, "clang", -8); on(W(323) - .1, "thud", 2); on(W(326), "sniff", -4)
on(C(330) + .1, "lx_drag", 4); on(W(333) - .1, "whoosh_air", 0); on(W(340), "lx_hum", 0)
# --- 35-37
on(W(345) + .05, "lx_tap", 4); on(W(347) - .1, "lx_freeze", 6); on(W(351) + .35, "whoosh_quick", -1); on(W(353) + .12, "lx_tap", 4); on(W(357) - .12, "lx_freeze", 6); on(W(359), "hx_lights", -2)
on(E(362) + .02, "w_yell", 0); on(W(362) + .05, "pop_soft", -4); on(W(364) - .1, "lx_giggle", 2); on(W(365) + .1, "lx_hum", 3)
on(W(369), "lx_drag", 2); on(W(370), "whoosh_air", -1); on(W(373), "lx_drag", 5); on(W(377) - .1, "lx_drag", 3)
# --- 38-44: let go
on(W(380) - .08, "chop", -3); on(W(381), "whoosh_quick", 0); on(W(384), "lx_freeze", 6); on(W(388), "lx_freeze", 5); on(W(392), "lx_crack2", -2); on(W(394), "whoosh_quick", 0); on(W(396), "whoosh_quick", -3)
on(W(406), "m_neck", -4); on(W(408), "lx_hum", 2); on(W(411), "lx_hum2", 0); on(W(415), "lx_tick", -4)
on(W(423), "lx_hum", 2); on(W(424) + .12, "lx_shatter", 6); on(W(425), "whoosh_quick", -4); on(W(428), "lx_drag", 1); on(W(429) + .3, "lx_step", -3); on(W(431) + .1, "lx_step", -3); on(W(436) - .05, "bell_pop", -3)
for k in range(4): on(W(438) + .2 + .75 * k, "lx_drag", 2 - 1.5 * k)
on(W(446) + .3, "lx_step", 0); on(W(448), "whoosh_air", -2); on(W(451), "lx_hum2", 3)
# --- the happy end
on(W(454), "lx_tap", -4); on(W(456), "whoosh_air", -2); on(W(458), "lx_hum", 0); on(W(464) + .1, "hx_sled", 0); on(W(465), "crowd_cheer", -14); on(W(467) + .06, "lx_step", 2); on(W(471), "whoosh_quick", -3); on(W(473), "lx_tap", 0); on(W(474), "lx_freeze", -3)
for k in range(6): on(W(478) + .16 * k, "teeth", -9)
for k in range(8): on(W(487) + .16 * k, "sand", -13)
on(W(499), "lx_giggle", -5); on(W(502) - .1, "lx_sash", 4); on(W(504) + .15, "lx_hum", 3); on(W(504) + .9, "lx_giggle", -4)
json.dump(sorted(S, key=lambda s: s["t"]), open(D + "/sounds.json", "w"), indent=0); print(len(S), "sounds")
