"""rough sound for the motion test projects/wavetest (one sound per big action, no voice). usage: .venv/bin/python scripts/wavetest_mix.py <cues.json>"""
import json, subprocess, sys, numpy as np, wave
SR = 48000; c = json.load(open(sys.argv[1])); at = json.load(open("projects/wavetest/starts.json")); T = at.pop("total") / 30
out = np.zeros(int(T * SR) + 1)
names = list(at); end = {n: (at[names[i + 1]] if i + 1 < len(names) else T * 30) for i, n in enumerate(names)}
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True); return np.frombuffer(r.stdout, "f4").astype(float)
def put(p, shot, f=0, skip=0.0, dur=None, db=0.0, cut=True, fade=0.12):
    """file p on local frame f of a shot, from `skip` s into the file, peak set to db below full"""
    x = load(p)[int(skip * SR):]; t0 = (at[shot] + f) / 30
    n = int((dur if dur else (end[shot] / 30 - t0 if cut else T - t0)) * SR); x = x[:n].copy(); x *= 10 ** (db / 20) / (abs(x).max() + 1e-9)
    k = min(int(fade * SR), len(x)); x[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); x = x[:len(out) - i]; out[i:i + len(x)] += x
R = "sfx/wave_roar.mp3"
for shot, db, skip in (("a", -9, 0), ("street", -15, 4), ("runleft", -20, 7), ("slide", -16, 9), ("slipper", -13, 12), ("pushing", -22, 15), ("soupdown", -24, 18), ("boom", -22, 20), ("second", -11, 22), ("meet", -12, 5), ("others", -10, 2)): put(R, shot, 0, skip, None, db)
put("sfx/klerk_scream.mp3", "a", 0, 0, None, -4)
put("sfx/wave_street.mp3", "street", c["f"], 4.47, 3.4, -3)                   # the deck tears loose 16 frames later: its crack is 5 s into the file
put("sfx/klerk_scream.mp3", "street", c["f"] + 4, 5.0, None, -12)
put("sfx/wave_crowd.mp3", "runleft", 0, 4.0, None, -5)
put("sfx/creak.wav", "slide", 2, 0, None, -7); put("sfx/thud.wav", "slide", 26, 0, None, -8); put("sfx/wave_crowd.mp3", "slide", 0, 9.0, None, -14)
put("sfx/rope_creak.wav", "slipper", 0, 0, None, -12)
put("sfx/creak.wav", "pushing", 0, 0, None, -9)
put("sfx/pop_soft.wav", "soupdown", c["dn"] + 5, 0, None, -7)
put("sfx/wave_statue.mp3", "boom", 5, 0.46, None, -2)
put("sfx/wave_meet.mp3", "meet", c["hit"], 2.24, 3.6, -1)
put("sfx/thud.wav", "inch", c["ld"], 0, None, -4)
put("sfx/klerk_scream.mp3", "others", 12, 0, None, -4)
out /= max(1, abs(out).max() / 0.92)
w = wave.open("public/audio/wavetest.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes()); w.close(); print(round(len(out) / SR, 2), "s")
