"""Shorts thumbnail (1080x1920 JPEG): renders one clean frame of the episode (no captions) and puts a 2-line title on it.
usage: .venv/bin/python scripts/thumbnail.py <ep> <frame> "<LINE 1>" "<LINE 2 (yellow)>" [--top]
  -> out/<ep>_thumb.jpg. Pick a frame where the hero prop sits mid-frame with dark sky behind it."""
import json, subprocess, sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ep, frame, l1, l2 = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
top = "--top" in sys.argv
d = json.load(open(f"projects/{ep}/final.json"))
d["captions"] = []; d["shots"]["width"], d["shots"]["height"] = 1080, 1920
os.makedirs("out", exist_ok=True); json.dump(d, open(f"out/{ep}_thumb_props.json", "w"))
raw = f"out/{ep}_thumb_raw.jpeg"
subprocess.run(["npx", "remotion", "still", "src/index.ts", "Final", raw, f"--props=out/{ep}_thumb_props.json", f"--frame={frame}",
                "--gl=swangle", "--log=error", "--timeout=180000"], check=True)
im = Image.open(raw).convert("RGB").resize((1080, 1920))
W, H = im.size
# soft dark band behind the text for contrast
band = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(band)
y0 = 120 if top else H - 760
bd.rectangle([0, y0 - 60, W, y0 + 600], fill=150); band = band.filter(ImageFilter.GaussianBlur(70))
im = Image.composite(Image.new("RGB", (W, H), (8, 12, 30)), im, band)
dr = ImageDraw.Draw(im)
font = "public/fonts/Poppins-Bold.ttf"
y = y0
for text, color in ((l1, "#ffffff"), (l2, "#ffd23a")):
    for line in textwrap.wrap(text.upper(), 12):
        size = 150
        while True:
            f = ImageFont.truetype(font, size); w = dr.textlength(line, font=f)
            if w <= W - 120 or size <= 80: break
            size -= 6
        dr.text(((W - w) / 2, y), line, font=f, fill=color, stroke_width=12, stroke_fill="#000000")
        y += int(size * 1.12)
out = f"out/{ep}_thumb.jpg"; im.save(out, quality=88)
print(out, os.path.getsize(out) // 1024, "KB")
