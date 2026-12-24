"""The voice and the weight of the creature (owner, 2026-12-24: "needs scarier sound"). Takes made with ElevenLabs Sound Effects v3, layered here.
usage: .venv/bin/python scripts/sfx_monster.py <folder with the takes step1.wav neck1.wav ...>   -> sfx/m_*.wav
Every deep sound gets harmonics between 100 and 600 Hz: a phone speaker plays nothing below about 150 Hz."""
import numpy as np, wave, sys, os
SR = 48000; D = sys.argv[1]; rng = np.random.default_rng(7)
def load(n): w = wave.open(os.path.join(D, n + ".wav")); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
norm = lambda x, p=1.0: x / (np.abs(x).max() + 1e-9) * p
def slow(x, r): return np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x)      # r < 1: longer and deeper
def trim(x, at=0.06, pre=0.006): i = int(np.argmax(np.abs(x) > at * np.abs(x).max())); return x[max(0, i - int(pre * SR)):]
def add(*parts):
    n = max(int(o * SR) + len(x) for x, o in parts); s = np.zeros(n)
    for x, o in parts: i = int(o * SR); s[i:i + len(x)] += x
    return s
env = lambda x, ms=25: np.convolve(np.abs(x), np.ones(int(ms * SR / 1000)) / int(ms * SR / 1000), "same")
def grit(x, drive=6): return band(np.tanh(drive * norm(x) + 0.35) - np.tanh(0.35), 170, 1200)
def save(n, x, out=0.15):
    k = int(out * SR); x = x.copy(); x[-k:] *= np.linspace(1, 0, k) ** 1.5; x[:96] *= np.linspace(0, 1, 96); x = norm(x, 0.89)
    with wave.open(f"sfx/{n}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    P = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); print(f"{n} {len(x) / SR:.2f} s, heard on a phone (over 150 Hz): {100 * P[f > 150].sum() / P.sum():.0f} %")
for n, k in (("m_step", "step1"), ("m_step2", "step4")):
    x = band(trim(load(k)), 48, 9000); e = norm(env(x, 30)); t = np.arange(len(x)) / SR
    stones = band(rng.standard_normal(len(x)), 500, 3800) * e ** 1.5 * (rng.random(len(x) // 480 + 1).repeat(480)[:len(x)] ** 4)
    slam = np.sin(2 * np.pi * np.cumsum(52 + 130 * np.exp(-t / 0.035)) / SR) * np.exp(-t / 0.16)
    save(n, 0.45 * norm(x) + 0.95 * norm(norm(grit(x, 14)) * e) + 0.45 * slam + 0.4 * norm(stones), 0.5)
a, b, c = (trim(load("neck%d" % k)) for k in (1, 3, 2)); save("m_neck", add((norm(a), 0), (0.7 * norm(slow(b, 0.85)), 0.075), (0.9 * norm(slow(c, 0.75)), 0.16), (0.5 * norm(grit(load("step3")))[int(0.2 * SR):int(0.7 * SR)], 0)))
x = trim(slow(load("click2"), 0.86)); save("m_click", norm(x) + 0.55 * norm(band(np.tanh(5 * norm(x)), 180, 3000)))
x, y = trim(slow(load("breath4"), 0.88)), trim(slow(load("breath3"), 0.8)); s = add((norm(x), 0), (0.6 * norm(y), 0.1)); hiss = band(rng.standard_normal(len(s)), 500, 3500) * norm(env(s, 60)); save("m_breath", 0.6 * norm(band(s, 60, 9000)) + 0.9 * norm(grit(s, 6)) + 0.2 * norm(hiss), 0.5)
x = trim(load("claw4")); y = trim(slow(load("claw3"), 0.7)); m = min(len(x), len(y)); u = np.cumsum(np.abs(rng.standard_normal(m // 240 + 1)).repeat(240)[:m]) / SR; stick = 0.25 + 0.75 * (np.sin(2 * np.pi * 34 * u) > -0.2)
scr = band(rng.standard_normal(m), 1800, 9000) * stick * norm(env(x[:m], 40)); save("m_claw", (0.45 * norm(x[:m]) + 0.4 * norm(y[:m])) * stick + 0.5 * norm(scr))
x = trim(load("jaw1")); y = trim(load("jaw3")); save("m_jaw", add((norm(np.tanh(2.5 * norm(x))), 0), (0.7 * norm(np.tanh(3 * norm(slow(y, 0.7)))), 0.1), (0.35 * norm(load("click1")[int(0.5 * SR):int(1.5 * SR)]), 0.1)))
x, y, z = load("scream1"), slow(load("scream3"), 0.72), slow(load("scream4"), 0.5); save("m_scream", add((norm(x), 0), (0.9 * norm(y), 0), (0.5 * norm(z)[:int(1.8 * SR)], 0.01)), 0.6)
