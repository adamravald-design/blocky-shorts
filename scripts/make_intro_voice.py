"""Builds Klerk's faceplant intro voice once (owner, 2026-12-21: "start with a scream, then a thud when he lands face down ...
aah shit ... then start the voiceover"). Reused by every video, so he sounds the same each time.
Input: sfx/klerk_raw/scream1.wav, ouch1.wav (ElevenLabs Liam, eleven_v4). Output: sfx/klerk_intro.wav + sfx/klerk_intro.json
(voice only, pitched like the narration; the impact thud is a sound effect in SKYFALL). The swear is bleeped: "sh-" + beep,
since profanity in the first seconds can limit ads on YouTube. BLEEP=0 keeps the word.
Timeline (s): scream 0 -> cut by the impact at 1.667 (f50) | lies still | groan 2.00 | "oh," | "sh-" + beep | narration right after (~3.5 s)."""
import json, os, subprocess, numpy as np, imageio_ffmpeg
SR = 48000; PITCH = float(os.environ.get("PITCH", 1.25)); FF = imageio_ffmpeg.get_ffmpeg_exe()
def load(p, t0, t1):
    raw = subprocess.run([FF, "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def voice(x):  # the narration's chain (scripts/voice.sh): same pace, pitched up
    af = f"atempo={round(1.265 / PITCH, 4)},asetrate={SR}*{PITCH},aresample={SR}"
    return np.frombuffer(subprocess.run([FF, "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-f", "f32le", "-"],
                                        input=x.tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def fade(x, a=0.01, b=0.02):
    n, m = int(a * SR), int(b * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
R = "sfx/klerk_raw/"
scream = voice(load(R + "scream1.wav", 0.15, 2.14)); groan = voice(load(R + "ouch1.wav", 0.12, 0.88))
oh = voice(load(R + "ouch1.wav", 3.26, 3.72)); sh = voice(load(R + "ouch1.wav", 3.74, 3.84 if os.environ.get("BLEEP", "1") != "0" else 4.32))
LAND = 50 / 30
out = np.zeros(int(4.0 * SR), np.float32)
def put(x, t): i = int(t * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x; return t + len(x) / SR
put(fade(scream[: int(LAND * SR)], 0.005, 0.012), 0.0)           # the slam cuts the scream off
g1 = put(fade(groan), 1.95)
o1 = put(fade(oh), g1 + 0.08)
s1 = put(fade(sh, 0.005, 0.004), o1 + 0.03)
words = [{"w": "AAAAAHHH!", "t": 0.02, "end": LAND - 0.05}, {"w": "ugh…", "t": 1.95, "end": g1}, {"w": "oh,", "t": g1 + 0.08, "end": o1}]
if os.environ.get("BLEEP", "1") != "0":
    t = np.arange(int(0.32 * SR)) / SR; beep = (0.35 * np.sin(2 * np.pi * 1000 * t)).astype(np.float32)
    e = put(fade(beep, 0.004, 0.006), s1); words.append({"w": "SH*T", "t": o1 + 0.03, "end": e})
else: e = s1; words.append({"w": "shit.", "t": o1 + 0.03, "end": s1})
END = round(e + 0.07, 3); out = out[: int(END * SR)]
pk = np.max(np.abs(out)); out *= 0.89 / pk if pk > 0.89 else 1
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "sfx/klerk_intro.wav"], input=out.tobytes(), check=True)
json.dump({"seconds": END, "land": LAND, "words": words}, open("sfx/klerk_intro.json", "w"), indent=1)
print(f"sfx/klerk_intro.wav {END:.2f}s; words:", ", ".join(f"{w['w']}@{w['t']:.2f}" for w in words))
