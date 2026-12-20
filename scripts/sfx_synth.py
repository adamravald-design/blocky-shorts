"""Synthesised Foley for the cinematic kit (no licences needed): blade "shing", wood "chop", landing "thud", anvil "clang".
usage: .venv/bin/python scripts/sfx_synth.py   -> sfx/shing.wav, chop.wav, thud.wav, clang.wav (48 kHz mono 16-bit)"""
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
