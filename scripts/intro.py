"""Puts Klerk's faceplant intro (sfx/klerk_intro.wav, Little Dude: "AAAAHHH! HOLY FU-" + bleep, "oh SH-" + bleep, "uuugh", "oh!") in front of an episode's narration.
usage: python scripts/intro.py projects/<ep>   (voice.sh runs it; INTRO=0 scripts/voice.sh ... skips it)
Reads audio/narration_body.wav + words_body.json, writes audio/narration.wav + words.json: the intro's 7 caption words first
(word indices 0-6: scream, "HOLY", "FU-", "oh", "SH-", "uuugh", "oh!"), then the narration shifted by the intro length (~4.6 s), so the voice-over starts
the moment he is back on his feet. Pair it with SKYFALL(..., plant=True) in the hook shot."""
import json, os, subprocess, sys, numpy as np, imageio_ffmpeg
D = sys.argv[1]; A = os.path.join(D, "audio"); FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000
meta = json.load(open("sfx/klerk_intro.json"))
rd = lambda p: np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
intro, body = rd("sfx/klerk_intro.wav"), rd(os.path.join(A, "narration_body.wav"))
gap = np.zeros(int(meta["seconds"] * SR) - len(intro), np.float32) if len(intro) < int(meta["seconds"] * SR) else np.zeros(0, np.float32)
out = np.concatenate([intro, gap, body])
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", os.path.join(A, "narration.wav")], input=out.tobytes(), check=True)
wb = json.load(open(os.path.join(D, "words_body.json"))); T = meta["seconds"]
wb["words"] = [w for w in wb["words"] if not (w["w"].startswith("[") and w["w"].endswith("]"))]  # audio tags like [excited] are acted, never captioned
words = [dict(w, intro=True) for w in meta["words"]] + [dict(w, t=round(w["t"] + T, 3), end=round(w["end"] + T, 3)) for w in wb["words"]]
json.dump({"speech_end": round(wb["speech_end"] + T, 3), "intro": T, "words": words}, open(os.path.join(D, "words.json"), "w", encoding="utf-8"), indent=1)
print(f"intro {T:.2f} s in front of the narration: {len(words)} words, speech ends at {wb['speech_end'] + T:.2f} s")
