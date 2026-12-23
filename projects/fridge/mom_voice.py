"""Swap Klerk's "Sweetie" lines for mom: line 1 muffled inside the fridge, line 2 in the bedroom with a low double creeping in under it. Adds breaths after a few lines. Run after voice.sh (INTRO=0). usage: mom_voice.py [A|B] [A|B]"""
import json, os, shutil, subprocess, sys, numpy as np, imageio_ffmpeg
D = "projects/fridge"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; T1, T2 = (sys.argv[1:] + ["A", "A"][len(sys.argv) - 1:])[:2]
def rd(p, af=None): return np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, *(["-af", af] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
if "--fresh" in sys.argv or not os.path.exists(A + "/klerk_only.wav"): shutil.copy(A + "/narration.wav", A + "/klerk_only.wav"); shutil.copy(D + "/words.json", D + "/words_klerk.json")
v = rd(A + "/klerk_only.wav"); W = json.load(open(D + "/words_klerk.json")); w = W["words"]; f = int(0.008 * SR)
low = [x["w"].lower().strip('".,?!') for x in w]; sw = [i for i, x in enumerate(low) if x == "sweetie"]; a1, a2 = sw; assert low[a2 + 1:a2 + 4] == ["she", "said", "why"]
lvl = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.02 * np.abs(x).max()] ** 2))
def cut(k):                                                       # the quietest 20 ms between word k and the next
    a, b = int((w[k]["end"] - 0.06) * SR), int((w[k + 1]["t"] + 0.02) * SR); n = int(0.02 * SR); c = [np.mean(v[i:i + n] ** 2) for i in range(a, max(a + 1, b - n), 240)]; return a + int(np.argmin(c)) * 240 + n // 2
def edge(p): p = p.copy(); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); return p
def echo(m, taps, tail): o = np.concatenate([m, np.zeros(int(tail * SR), np.float32)]); [o.__setitem__(slice(int(d * SR), int(d * SR) + len(m)), o[int(d * SR):int(d * SR) + len(m)] + k * m) for d, k in taps]; return o
def mom(n, take, p, q, extra=0.0):
    """words p..q of a take -> (samples, [(t, end)])"""
    ws = json.load(open(f"{D}/mom_{n}{take}.json"))["words"]; m = rd(f"{A}/mom{n}{take}.wav")
    s = max(0, int((ws[p]["t"] - 0.03) * SR)); nxt = ws[q + 1]["t"] - 0.05 if q + 1 < len(ws) else len(m) / SR
    e = int(min(ws[q]["end"] + 0.25, nxt) * SR); return edge(m[s:e]), [(ws[i]["t"] - s / SR, ws[i]["end"] - s / SR) for i in range(p, q + 1)]
def filt(m, af): return np.frombuffer(subprocess.run([FF, "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], input=m.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
L = lvl(v)
m1, s1 = mom(1, T1, 0, 4); m1 = filt(m1, "highpass=f=220,lowpass=f=2600,equalizer=f=520:t=q:w=1.2:g=5,equalizer=f=1500:t=q:w=1:g=3"); m1 = echo(m1, ((0.017, 0.45), (0.031, 0.32), (0.053, 0.24), (0.094, 0.15), (0.15, 0.08)), 0.25); m1 *= L * 1.05 / lvl(m1)
m2, s2 = mom(2, T2, 0, 0); m2 *= L * 0.95 / lvl(m2)
m3, s3 = mom(2, T2, 1, 7); m3 *= L * 1.0 / lvl(m3); sub = filt(m3, f"asetrate={int(SR * 0.62)},aresample={SR},atempo={1 / 0.62:.4f},lowpass=f=1400"); n = min(len(m3), len(sub)); sub = sub[:n] * np.linspace(0.1, 1.0, n) ** 1.3
m3[:n] += 0.8 * sub; m3 = echo(m3, ((0.07, 0.16), (0.15, 0.1), (0.27, 0.06)), 0.5); m3 *= L * 1.1 / lvl(m3)
z = lambda s: np.zeros(int(s * SR), np.float32); out = []; nw = []; pos = 0; N = lambda: sum(map(len, out))
def klerk(i, j):                                                  # Klerk's words i..j, cut in the silences
    a = cut(i - 1) if i else 0; b = cut(j); base = N() / SR - a / SR; out.append(edge(v[a:b]))
    for k in range(i, j + 1): nw.append({**w[k], "t": round(w[k]["t"] + base, 3), "end": round(w[k]["end"] + base, 3)})
def her(m, sp, i, tail):                                          # her samples from word i; the next piece starts `tail` s before the echo ends
    base = N() / SR; out.append(m[:len(m) - int(tail * SR)])
    for k, (p, q) in enumerate(sp): nw.append({**w[i + k], "t": round(base + p, 3), "end": round(base + q, 3)})
ix = lambda *s: next(i for i in range(len(low)) if low[i:i + len(s)] == list(s)); NOPE = ix("nope"); STOP = ix("knocking", "stopped") + 1; SM = ix("and", "smiled") + 1
klerk(0, a1 - 1); out.append(z(0.62)); her(m1, s1, a1, 0.15); out.append(z(0.12))
klerk(a1 + 5, a1 + 9); out.append(z(0.25)); klerk(a1 + 10, NOPE); out.append(z(0.30)); klerk(NOPE + 1, NOPE + 5); out.append(z(0.20)); klerk(NOPE + 6, STOP); out.append(z(0.38)); klerk(STOP + 1, SM); out.append(z(0.20))
her(m2, s2, a2, 0.0); klerk(a2 + 1, a2 + 2); out.append(z(0.25)); her(m3, s3, a2 + 3, 0.0)
o = np.clip(np.concatenate(out), -0.95, 0.95); subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=o.tobytes(), check=True)
assert len(nw) == len(w) and all(p["t"] <= q["t"] for p, q in zip(nw, nw[1:])); json.dump({**W, "speech_end": nw[-1]["end"], "words": nw}, open(D + "/words.json", "w"), indent=1)
print(f"mom {T1}/{T2}: in at {nw[a1]['t']:.2f} and {nw[a2]['t']:.2f}, speech ends {nw[-1]['end']:.2f} s, file {len(o) / SR:.2f} s, peak {np.abs(o).max():.2f}")
