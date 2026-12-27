"""Cuts the recordings of the episode "lumi" into the clips the mix uses (sfx/l*.wav). usage: python scripts/sfx_lumi.py"""
import subprocess, wave, numpy as np
SR = 32000
CUTS = {  # name: (file, from s, seconds, fade out s, extra filter)
    "lx_freeze": ("lm_freeze", 2.85, 2.5, .5, "acompressor=threshold=-34dB:ratio=6:attack=2:release=60"), "lx_tick": ("lm_freeze", 3.85, .5, .2, "acompressor=threshold=-30dB:ratio=4:attack=2:release=60"),
    "lx_hand": ("lm_hand", 0.0, 1.2, .5, "bass=g=6:f=90"), "lx_tap": ("lm_hand", 2.86, .5, .2, "anull"), "lx_crack": ("lm_door", .96, 1.35, .3, "acompressor=threshold=-28dB:ratio=3"), "lx_crack2": ("lm_door", 4.44, .9, .4, "anull"),
    "lx_giggle": ("lm_giggle", .36, 1.05, .15, "anull"), "lx_drag": ("lm_drag", 11.6, 1.75, .35, "bass=g=5:f=100"), "lx_snow": ("lm_drag", 6.0, 5.0, 0, "anull"), "lx_run": ("lm_snowrun", .7, 6.8, 0, "anull"), "lx_step": ("lm_snowrun", 1.36, .26, .08, "anull"),
    "lx_hum": ("lm_hum", .9, 2.2, .5, "anull"), "lx_hum2": ("lm_hum", 3.3, 1.6, .5, "asetrate=36000,aresample=32000"), "lx_sash": ("lm_sash", 3.75, 1.35, .4, "anull"), "lx_stairs": ("lm_stairs", 2.0, 5.8, 0, "bass=g=4:f=120"), "lx_shatter": ("lm_shatter", .44, 1.3, .4, "anull")}
for n, (f, a, d, k, fl) in CUTS.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f"sfx/{f}.mp3", "-ac", "1", "-ar", str(SR), "-af", fl, "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
    if k: q = int(k * SR); x[-q:] *= np.linspace(1, 0, q); p = int(0.003 * SR); x[:p] *= np.linspace(0, 1, p)
    x *= 0.9 / abs(x).max(); w = wave.open(f"sfx/{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
    print(n, round(len(x) / SR, 2), "s, loudest at", round(int(abs(x).argmax()) / SR, 2), "rms", round(20 * float(np.log10(np.sqrt((x ** 2).mean()))), 1))
