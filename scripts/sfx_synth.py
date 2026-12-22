"""Synthesised Foley for the cinematic kit (no licences needed): blade "shing", wood "chop", landing "thud", anvil "clang".
usage: .venv/bin/python scripts/sfx_synth.py   -> sfx/shing.wav, chop.wav, thud.wav, clang.wav, boom.wav, crackle.wav, launch.wav (48 kHz mono 16-bit)"""
import numpy as np, wave, os
SR = 48000
rng = np.random.default_rng(7)
def t(sec): return np.arange(int(SR * sec)) / SR
def env(x, a, d): return (1 - np.exp(-x / a)) * np.exp(-x / d)
def noise(n): return rng.standard_normal(n)
def lp(x, k):   # one-pole low-pass, k in (0, 1): smaller = darker
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += k * (v - acc); y[i] = acc
    return y
def hp(x, k): return x - lp(x, k)
def save(name, x, peak=0.89):
    x = x / (np.abs(x).max() + 1e-9) * peak
    with wave.open(os.path.join("sfx", name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(name, f"{len(x) / SR:.2f} s")
# blade: a bright metallic ring with inharmonic partials and a short swish of noise in front
x = t(0.9); s = np.zeros_like(x)
for f, a, d in [(2210, 1.0, 0.32), (3470, 0.7, 0.22), (5190, 0.5, 0.15), (6820, 0.35, 0.1), (8930, 0.2, 0.07)]:
    s += a * np.sin(2 * np.pi * f * x * (1 + 0.004 * np.exp(-x / 0.05))) * env(x, 0.002, d)
s += 0.6 * hp(noise(len(x)), 0.35) * env(x, 0.004, 0.035)
save("shing", s)
# chop: wood being cut: a hollow knock (pitch falling) plus a crack of bright noise
x = t(0.35); s = np.sin(2 * np.pi * (240 * x - 160 * x * x)) * env(x, 0.001, 0.05) + 0.5 * np.sin(2 * np.pi * 470 * x) * env(x, 0.001, 0.025)
s += 0.9 * hp(lp(noise(len(x)), 0.5), 0.08) * env(x, 0.0005, 0.018)
save("chop", s)
# thud: a heavy piece landing on stone: low thump and a little gritty tail
x = t(0.45); s = np.sin(2 * np.pi * (95 * x - 40 * x * x)) * env(x, 0.002, 0.09) + 0.35 * lp(noise(len(x)), 0.06) * env(x, 0.001, 0.05)
save("thud", s)
# clang: hammer on hot steel over an anvil: a hard click then a long ringing chord
x = t(1.4); s = np.zeros_like(x)
for f, a, d in [(812, 1.0, 0.5), (1236, 0.8, 0.42), (1795, 0.55, 0.3), (2547, 0.4, 0.22), (3310, 0.25, 0.15)]:
    s += a * np.sin(2 * np.pi * f * x) * env(x, 0.001, d)
s += 1.2 * hp(noise(len(x)), 0.3) * env(x, 0.0003, 0.008)
save("clang", s)
# boom: a firework shell breaking: a sharp crack, a deep thump and a long rolling echo
x = t(2.2); s = 1.4 * hp(noise(len(x)), 0.4) * env(x, 0.0003, 0.012) + np.sin(2 * np.pi * (62 * x - 12 * x * x)) * env(x, 0.002, 0.18)
s += 0.55 * lp(noise(len(x)), 0.02) * env(x, 0.01, 0.6) + 0.25 * lp(noise(len(x)), 0.008) * env(x, 0.15, 0.9)
save("boom", s)
# crackle: the stars sizzling and popping as they burn out
x = t(1.6); s = 0.08 * hp(noise(len(x)), 0.6) * env(x, 0.05, 0.5)
for k in range(60):
    st = int(rng.uniform(0.05, 1.45) * SR); L = int(0.006 * SR); a = rng.uniform(0.3, 1.0) * (1 - st / len(x)) ** 0.5
    s[st:st + L] += a * hp(noise(L), 0.5) * np.exp(-np.arange(L) / (0.0015 * SR))
save("crackle", s)
# launch: the mortar thump and a rising whistle of sparks as the shell climbs
x = t(1.3); f = 900 + 1400 * x / 1.3
s = 1.2 * np.sin(2 * np.pi * (80 * x - 30 * x * x)) * env(x, 0.001, 0.06) + 0.9 * hp(noise(len(x)), 0.3) * env(x, 0.0005, 0.02)
s += 0.35 * hp(noise(len(x)), 0.5) * (1 - np.exp(-x / 0.1)) * np.exp(-x / 0.9) + 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-x / 0.15)) * np.exp(-x / 0.7)
save("launch", s)
# ---- the sleeping giant (2026-12-22): snore, rumble, a very small woof, a hammer on a pillow, bacon in a pan
x = t(2.6); br = np.clip(np.sin(np.pi * x / 1.25), 0, 1) ** 0.7 * (x < 1.25) + 0.45 * np.clip(np.sin(np.pi * (x - 1.4) / 1.1), 0, 1) * (x > 1.4)
fl = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(27 + 5 * np.sin(2 * np.pi * 0.8 * x)) / SR)); saw = 2 * ((np.cumsum(58 + 9 * br) / SR) % 1) - 1
s = lp((0.8 * saw + 1.6 * lp(noise(len(x)), 0.12)) * (0.35 + 0.65 * lp(fl, 0.01)) * (x < 1.3), 0.06) * br + 0.5 * hp(lp(noise(len(x)), 0.1), 0.01) * br * (x > 1.35)
save("snore", s)
x = t(2.4); s = lp(lp(noise(len(x)), 0.01), 0.02) * 9 * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * x)) + 0.5 * np.sin(2 * np.pi * 38 * x + 2 * np.sin(2 * np.pi * 3 * x)); save("rumble", s * np.clip(x / 0.25, 0, 1) * np.clip((2.4 - x) / 0.9, 0, 1))
x = t(0.22); f0 = 620 - 1500 * np.abs(x - 0.05); s = (2 * ((np.cumsum(f0) / SR) % 1) - 1) * env(x, 0.006, 0.05) + 0.25 * noise(len(x)) * env(x, 0.004, 0.03); save("woof", lp(lp(s, 0.22), 0.3), 0.6)
x = t(0.3); save("pillow", lp(noise(len(x)), 0.04) * env(x, 0.004, 0.05) + 0.5 * np.sin(2 * np.pi * (110 * x - 90 * x * x)) * env(x, 0.003, 0.05), 0.7)
x = t(2.0); s = 0.25 * hp(noise(len(x)), 0.45)
for k in range(150): st = int(rng.uniform(0, 1.95) * SR); L = int(0.004 * SR); s[st:st + L] += rng.uniform(0.3, 1.0) * hp(noise(L), 0.5)[: len(s[st:st + L])] * np.exp(-np.arange(len(s[st:st + L])) / (0.001 * SR))
save("sizzle", s * np.clip(x / 0.05, 0, 1) * np.clip((2 - x) / 0.3, 0, 1), 0.6)
