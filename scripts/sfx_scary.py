"""Synthesised sounds for the creature shorts (no licences needed): bubbles, sand, creak, breath, breath_out, sniff, screech, teeth, glass_break.
usage: .venv/bin/python scripts/sfx_scary.py   -> sfx/*.wav (48 kHz mono 16-bit)"""
import numpy as np, wave, os
SR = 48000; rng = np.random.default_rng(23); t = lambda s: np.arange(int(SR * s)) / SR; noise = lambda n: rng.standard_normal(n)
def band(x, lo, hi):   # smooth band-pass in the frequency domain
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def save(name, x, peak=0.85):
    n = int(0.004 * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); x = x / (np.abs(x).max() + 1e-9) * peak
    with wave.open(os.path.join("sfx", name + ".wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(name, f"{len(x) / SR:.2f} s")
x = t(1.4); s = 0.05 * band(noise(len(x)), 200, 900)
for k in range(38):
    st = int(rng.uniform(0, 1.28) * SR); L = int(rng.uniform(0.03, 0.09) * SR); u = np.arange(L) / SR; f0 = rng.uniform(260, 720); s[st:st + L] += (rng.uniform(0.3, 1) * np.sin(2 * np.pi * (f0 * u + f0 * 5 * u * u)) * np.sin(np.pi * np.arange(L) / L))[:len(s[st:st + L])]
save("bubbles", s, 0.7)
x = t(1.7); s = band(noise(len(x)), 2500, 11000) * (0.7 + 0.3 * band(noise(len(x)), 1, 14) / 0.02 * 0.02) * np.clip(x / 0.12, 0, 1) * np.clip((1.7 - x) / 0.5, 0, 1); save("sand", s, 0.5)
# creak: old wood taking a weight: slow stick-slip knocks whose pitch climbs
x = t(1.5); s = np.zeros_like(x); p = 0.05
while p < 1.35:
    st = int(p * SR); L = int(0.05 * SR); u = np.arange(L) / SR; f0 = 190 + 120 * p + rng.uniform(-12, 12); s[st:st + L] += (rng.uniform(0.5, 1) * (np.sin(2 * np.pi * f0 * u) + 0.6 * np.sin(2 * np.pi * f0 * 2.76 * u) + 0.3 * np.sin(2 * np.pi * f0 * 5.1 * u)) * np.exp(-u / 0.011))[:len(s[st:st + L])]; p += 0.014 + 0.028 * abs(np.sin(p * 4.2)) + rng.uniform(0, 0.006)
save("creak", s * np.clip(x / 0.2, 0, 1) * np.clip((1.5 - x) / 0.3, 0, 1), 0.7)
# breath: something huge breathing on the glass: a low wet rattle inside the air
def air(sec, up, lo, hi, rattle):
    x = t(sec); e = np.clip(x / up, 0, 1) ** 1.5 * np.clip((sec - x) / (sec - up), 0, 1) ** 1.3; r = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(23 + 6 * np.sin(2 * np.pi * 1.3 * x)) / SR)); return (band(noise(len(x)), lo, hi) * (1 - rattle + rattle * band(r, 1, 300)) + 0.5 * band(noise(len(x)), 40, 160) * r * rattle) * e
save("breath", np.concatenate([air(0.9, 0.55, 180, 1500, 0.55), air(1.3, 0.25, 90, 900, 0.75)]))
save("breath_out", air(1.1, 0.08, 350, 3800, 0.0), 0.7)
# sniff: three short pulls through a nose the size of a door, the last one long
save("sniff", np.concatenate([air(0.2, 0.13, 300, 2600, 0.35), np.zeros(int(0.05 * SR)), air(0.2, 0.13, 330, 2900, 0.35), np.zeros(int(0.05 * SR)), air(0.62, 0.45, 260, 2400, 0.45)]))
# screech: torn metal and a throat: detuned saws that slide, rough, with noise in the high end
x = t(1.25); f = np.interp(x, [0, 0.07, 0.35, 1.25], [420, 1180, 980, 520]) * (1 + 0.03 * np.sin(2 * np.pi * 31 * x)); s = sum(a * (2 * ((np.cumsum(f * d) / SR) % 1) - 1) for d, a in ((1, 1), (1.063, 0.8), (1.498, 0.6), (0.5, 0.9), (2.09, 0.35)))
s = np.tanh(1.6 * band(s + 0.8 * band(noise(len(x)), 900, 6000), 220, 5200)) * (0.7 + 0.3 * np.sin(2 * np.pi * 47 * x)) * np.clip(x / 0.03, 0, 1) * np.clip((1.25 - x) / 0.7, 0, 1) ** 1.4; save("screech", s, 0.85)
# teeth: a wet, slow crackle of a mouth that opens too far
x = t(0.9); s = 0.12 * band(noise(len(x)), 120, 700) * np.sin(np.pi * x / 0.9)
for k in range(26): st = int((0.05 + 0.75 * (k / 26) ** 0.8 + rng.uniform(0, 0.02)) * SR); L = int(0.03 * SR); u = np.arange(L) / SR; s[st:st + L] += (rng.uniform(0.3, 1) * (np.sin(2 * np.pi * rng.uniform(700, 2100) * u) * np.exp(-u / 0.003) + 0.7 * noise(L) * np.exp(-u / 0.0015)))[:len(s[st:st + L])]
save("teeth", band(s, 90, 6000), 0.8)
x = t(1.3); s = 1.3 * band(noise(len(x)), 1800, 14000) * np.exp(-x / 0.035)
for k in range(70): st = int(rng.exponential(0.22) * SR); L = int(0.14 * SR); u = np.arange(L) / SR; f0 = rng.uniform(2300, 9500); seg = s[st:st + L]; seg += (rng.uniform(0.1, 0.6) * (1 - min(1, st / SR / 1.2)) * np.sin(2 * np.pi * f0 * u) * np.exp(-u / rng.uniform(0.01, 0.05)))[:len(seg)]
save("glass_break", s, 0.85)
