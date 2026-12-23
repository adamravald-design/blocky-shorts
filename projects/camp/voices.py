"""Klerk's take plus Max: the whisper, four times the same "Cheeeese", the last line with something else speaking under it. Adds the scary pauses.
Run after klerk_only.wav + words_klerk.json exist. usage: voices.py  -> audio/narration.wav + words.json"""
import json, subprocess, numpy as np, imageio_ffmpeg
D = "projects/camp"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000
def ff(inp, af, data=None):
    return np.frombuffer(subprocess.run([FF, "-v", "error", *inp, *(["-af", af] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], input=data, capture_output=True, check=True).stdout, np.float32).copy()
rd = lambda n, af=None: ff(["-i", f"{A}/{n}.wav"], af)
filt = lambda m, af: ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"], af, m.astype(np.float32).tobytes())
lvl = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.05 * np.abs(x).max()] ** 2)); f = int(0.008 * SR)
v = rd("klerk_only"); W = json.load(open(D + "/words_klerk.json")); w = W["words"]; low = [x["w"].lower().strip('".,?!') for x in w]; L = lvl(v)
def ix(*s): return next(i for i in range(len(low)) if low[i:i + len(s)] == list(s))
def cut(k):
    if k + 1 >= len(w): return len(v)
    a, b = int((w[k]["end"] - 0.05) * SR), int((w[k + 1]["t"] + 0.02) * SR); n = int(0.02 * SR); c = [np.mean(v[i:i + n] ** 2) for i in range(a, max(a + 1, b - n), 240)]; return a + int(np.argmin(c)) * 240 + n // 2
def edge(p): p = p.copy(); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); return p
def echo(m, taps, tail):
    o = np.concatenate([m, np.zeros(int(tail * SR), np.float32)])
    for d, k in taps: a = int(d * SR); o[a:a + len(m)] += k * m
    return o
def stack(parts):                                                 # [(samples, delay s, gain)]
    n = max(len(p) + int(d * SR) for p, d, g in parts); o = np.zeros(n, np.float32)
    for p, d, g in parts: a = int(d * SR); o[a:a + len(p)] += g * p
    return o
def trim(m, thr=0.02):
    e = np.nonzero(np.abs(m) > thr * np.abs(m).max())[0]; return m[max(0, e[0] - 960):e[-1] + 2400]
pitch = lambda m, r: filt(m, f"asetrate={int(SR * r)},aresample={SR},atempo={1 / r:.5f}")
out, nw = [], []; N = lambda: sum(map(len, out)) / SR; z = lambda s: out.append(np.zeros(int(s * SR), np.float32))
def klerk(i, j, gain=1.0):
    a = cut(i - 1) if i else 0; b = cut(j); base = N() - a / SR; out.append(edge(v[a:b]) * gain)
    for k in range(i, j + 1): nw.append({**w[k], "t": round(w[k]["t"] + base, 3), "end": round(w[k]["end"] + base, 3)})
def other(m, words, back=0.0):
    b = N(); out.append(edge(m[:len(m) - int(back * SR)])); nw.extend({"w": t, "t": round(b + p, 3), "end": round(b + q, 3)} for t, p, q in words)
def rel(n, off, k): return [(x["w"], (x["t"] - off) / k, (x["end"] - off) / k) for x in json.load(open(f"{D}/{n}.json"))["words"]]
FIVE1 = ix("sticks", "five") + 1; HEADS = ix("so", "i", "counted"); FIVE2 = ix("four", "five") + 1; US = ix("come", "with", "us") + 2; MAX = ix("over", "to", "max") + 2; REAL = ix("isn't", "real") + 1
CHEW = ix("stopped", "chewing") + 1; CH = ix("say", "cheese") + 1; VOICE = ix("same", "voice") + 1; FL = VOICE + 1; STICKS = ix("five", "sticks") + 1; ME = ix("only", "me") + 1; UP = ix("look", "up") + 1; OUT = ix("went", "out") + 1; DARK = ix("the", "dark") + 1
klerk(0, FIVE1 - 1); z(0.30); klerk(FIVE1, FIVE1, 1.5); z(0.12)
klerk(HEADS, HEADS + 3); z(0.05)
for k in range(HEADS + 4, FIVE2): klerk(k, k, 1.6 if low[k] in ("three", "four") else 1.25); z(0.16)
z(0.30); klerk(FIVE2, FIVE2, 0.85); z(0.30)
klerk(FIVE2 + 1, US); z(0.25); klerk(US + 1, MAX); z(0.15); klerk(MAX + 1, REAL, 2.0); z(0.40); klerk(REAL + 1, CHEW); z(0.40)
s = rd("shhA", "atempo=1.12,highpass=f=90"); s = s * L * 1.0 / lvl(s); other(s, rel("shh_A", 0, 1.12)); z(0.15)
klerk(CHEW + 1, CH); z(0.42)
c = trim(rd("cheeseB", "highpass=f=110")); c2 = trim(rd("cheeseA", "highpass=f=110")); c2 *= lvl(c) / lvl(c2)
c = stack([(c, 0, 1), (pitch(c, 0.985), 0.012, 0.8), (pitch(c, 1.012), 0.021, 0.8), (c2, 0.006, 0.8), (pitch(c, 0.5), 0.0, 0.35)]); c = echo(c, ((0.11, 0.18), (0.23, 0.1)), 0.35); c *= L * 1.15 / lvl(c)
other(c, [("Cheeeese.", 0.03, 1.55)], 0.1); z(0.40)
klerk(CH + 1, VOICE); z(0.45); klerk(FL, FL); z(0.75); klerk(FL + 1, STICKS); z(0.50); klerk(STICKS + 1, ME, 1.15); z(0.55); klerk(ME + 1, UP, 2.4); z(0.40); klerk(UP + 1, OUT); z(1.05); klerk(OUT + 1, DARK); z(0.45); klerk(DARK + 1, len(w) - 1, 2.0); z(0.45)
a = rd("loudA", "highpass=f=90"); e = rd("entA", "atempo=1.18"); a *= 1 / lvl(a); e *= 1 / lvl(e); lo = pitch(e, 0.6); R = lambda m, p, q: m * np.linspace(p, q, len(m))
m = stack([(a, 0, 0.9), (R(e, 0.15, 0.85), 0, 1), (R(lo, 0.0, 0.8), 0.01, 1)]); m = echo(m, ((0.09, 0.2), (0.19, 0.13), (0.33, 0.08), (0.5, 0.05)), 0.7); m *= L * 1.1 / lvl(m)
other(m, rel("loud_A", 0, 1))
o = np.concatenate(out); o = np.tanh(o / 0.9) * 0.9; subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=o.astype(np.float32).tobytes(), check=True)
full = open(D + "/script.txt").read().split(); assert len(nw) == len(full) and all(p["t"] <= q["t"] for p, q in zip(nw, nw[1:])), (len(nw), len(full))
for x, t in zip(nw, full): assert x["w"].strip('"') == t.strip('"') or "Chee" in t, (x["w"], t); x["w"] = t
json.dump({"speech_end": nw[-1]["end"], "words": nw}, open(D + "/words.json", "w"), indent=1); print(f"speech ends {nw[-1]['end']:.2f} s, file {len(o) / SR:.2f} s, peak {np.abs(o).max():.2f}")
