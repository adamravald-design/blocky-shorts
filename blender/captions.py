# python captions.py <words.json> <font.ttf> <outdir> [names]     One picture per spoken word (house caption look, 1080 wide) and index.json: [[first second, picture, x, y]].
import sys, json, re, os
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; K = W / 720; SIZE = 36 / .548 * K; BASE = (160 + 682) * K; OUT = 4 * K; SH = 2 * K
def text(w, names):
    b = re.sub(r"[^\w'’:,-]|[:,](?!\d)", "", w).replace("’", "'"); n = next((x for x in names if x.lower() == b.lower()), None)
    return n or b.lower()
def main(words, font, out, names="I,Lumi,Tobias,Dad,Mom,Thursday"):
    names = names.split(","); names += [n + s for n in names for s in ("'s", "'m", "'d", "'ll", "'ve")]; os.makedirs(out, exist_ok=True); F = ImageFont.truetype(font, round(SIZE)); seen = {}; idx = []
    D = json.load(open(words))
    for w in D["words"] if isinstance(D, dict) else D:
        s = text(w["w"], names)
        if not s: continue
        if s not in seen:
            p = 14; l, t, r, b = F.getbbox(s, stroke_width=round(OUT), anchor="ms"); im = Image.new("RGBA", (r - l + 2 * p, b - t + 2 * p)); d = ImageDraw.Draw(im); o = (p - l, p - t)
            d.text((o[0] + SH, o[1] + SH), s, font=F, fill="#000", stroke_width=round(OUT), stroke_fill="#000", anchor="ms"); d.text(o, s, font=F, fill="#FCFCFC", stroke_width=round(OUT), stroke_fill="#000", anchor="ms")
            if im.width > W * .96: im = im.resize((int(W * .96), int(im.height * W * .96 / im.width)), Image.LANCZOS)
            n = f"c{len(seen):03d}.png"; im.save(f"{out}/{n}"); seen[s] = (n, W // 2 - im.width // 2, round(BASE - o[1]))
        idx.append([w["t"], *seen[s], s])
    json.dump(idx, open(f"{out}/index.json", "w")); print(len(idx), "words,", len(seen), "pictures")
if __name__ == "__main__": main(*sys.argv[1:])
