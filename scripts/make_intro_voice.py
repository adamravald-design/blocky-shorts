"""Builds Klerk's faceplant intro voice once; every video reuses it, so he sounds the same each time.
Owner, 2026-12-21: Little Dude voice; "when falling be like aaaaaah holy fu- peeep and then when he lands like oh shit uugh oh
did you know that ...". The narration (same voice) then opens with "Did you know that ...".
Input: sfx/klerk_raw/dude_fall1.mp3 (scream + "HOLY FU-") and dude_land2.mp3 ("oh sh-", "uuugh", "Oh!"), ElevenLabs
Little Dude II (fBD19tfE58bkETeiwUoC), eleven_v4. Output: sfx/klerk_intro.wav + sfx/klerk_intro.json (voice only; the
impact thud is a sound effect in SKYFALL). Both swears are bleeped (profanity in the first seconds can limit ads).
The json carries the frames the faceplant clip (src/engine/anim/clips.ts) and camera (_SKYPLANT) are timed to:
land (he hits the sand), lift (his face comes up on "Oh!"), up (he gets up as the narration starts).
Re-run after changing a cut, then re-run make_story.sh for any episode in progress."""
import json, os, subprocess, numpy as np, imageio_ffmpeg
SR = 48000; FPS = 30; PITCH = float(os.environ.get("PITCH", 1.0)); FF = imageio_ffmpeg.get_ffmpeg_exe()
TEMPO = 1.265                                    # the narration's pace (scripts/voice.sh)
PAUSE = float(os.environ.get("PAUSE", 0.75))     # silence between the thud and "oh SH-"
def load(p, t0, t1):
    raw = subprocess.run([FF, "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def voice(x):  # the narration's chain: same pace, optional pitch
    af = f"atempo={round(TEMPO / PITCH, 4)},asetrate={SR}*{PITCH},aresample={SR}"
    return np.frombuffer(subprocess.run([FF, "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-f", "f32le", "-"],
                                        input=x.tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def fade(x, a=0.01, b=0.02):
    n, m = int(a * SR), int(b * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def beep(d=0.28):
    t = np.arange(int(d * SR)) / SR; return fade((0.3 * np.sin(2 * np.pi * 1000 * t)).astype(np.float32), 0.004, 0.006)
R = "sfx/klerk_raw/"
scream = voice(load(R + "dude_fall1.mp3", 0.08, 1.42)); holy = voice(load(R + "dude_fall1.mp3", 1.58, 2.08))
fu = voice(load(R + "dude_fall1.mp3", 2.10, 2.40))
oh = voice(load(R + "dude_land2.mp3", 0.84, 1.15)); sh = voice(load(R + "dude_land2.mp3", 1.15, 1.30))
ugh = voice(load(R + "dude_land2.mp3", 3.08, 4.30)); oh2 = voice(load(R + "dude_land2.mp3", 4.78, 5.16))
out = np.zeros(int(7.0 * SR), np.float32)
def put(x, t): i = int(t * SR); out[i:i + len(x)] += x; return t + len(x) / SR
words = []
def say(x, t, w, a=0.01, b=0.02):
    e = put(fade(x, a, b), t); words.append({"w": w, "t": round(t, 3), "end": round(e, 3)}); return e
e = say(scream, 0.0, "AAAAAHHH!", 0.005, 0.06)
e = say(holy, e + 0.10, "HOLY")
e = say(fu, e + 0.06, "FU-", 0.005, 0.004); e = put(beep(0.28), e); words[-1]["end"] = round(e, 3)
land = int(np.ceil((e + 0.02) * FPS))            # he hits the sand right as the bleep ends
L = land / FPS
e = say(oh, L + PAUSE, "oh")                     # a stunned beat after the thud (owner: 0.5-1.0 s)
e = say(sh, e, "SH-", 0.004, 0.004); e = put(beep(0.26), e); words[-1]["end"] = round(e, 3)
e = say(ugh, e + 0.16, "uuugh…", 0.02, 0.12)
t_oh = e + 0.14; lift = int(round(t_oh * FPS)) - 1
e = say(oh2, t_oh, "oh!", 0.005, 0.03)
END = round(e + 0.06, 3); out = out[: int(END * SR)]
up = int(round(END * FPS)) - 2                    # gets up as "Did you know that ..." starts
pk = np.max(np.abs(out)); out *= 0.89 / pk if pk > 0.89 else 1
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "sfx/klerk_intro.wav"], input=out.tobytes(), check=True)
json.dump({"seconds": END, "land": land, "lift": lift, "up": up, "voice": "fBD19tfE58bkETeiwUoC", "words": words}, open("sfx/klerk_intro.json", "w"), indent=1)
print(f"sfx/klerk_intro.wav {END:.2f}s  land f{land}  lift f{lift}  up f{up}; words:", ", ".join(f"{w['w']}@{w['t']:.2f}" for w in words))
