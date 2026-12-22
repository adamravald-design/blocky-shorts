"""Letter outlines for text built into the world (shape "text" in src/engine/vfx/kit.ts), so every render machine draws the same letters
and nothing waits for a font to load. Run once: pip install fonttools; python scripts/bake_glyphs.py -> src/engine/vfx/glyphs.json"""
import json, os
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = TTFont(os.path.join(R, "public/fonts/Poppins-Bold.ttf")); gs, cmap, em = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
r = lambda p: [round(p[0] / em, 4), round(p[1] / em, 4)]
class Pen(BasePen):
    def __init__(s): super().__init__(gs); s.o = []
    def _moveTo(s, p): s.o.append(["M", *r(p)])
    def _lineTo(s, p): s.o.append(["L", *r(p)])
    def _qCurveToOne(s, c, p): s.o.append(["Q", *r(c), *r(p)])
    def _curveToOne(s, a, b, p): s.o.append(["C", *r(a), *r(b), *r(p)])
out = {}
for ch in [chr(i) for i in range(32, 127)] + list("°×·–—’“”½¼äöåÄÖÅéüßÆæØø€£"):
    if ord(ch) not in cmap: continue
    p = Pen(); g = gs[cmap[ord(ch)]]; g.draw(p); out[ch] = {"w": round(g.width / em, 4), "p": p.o}
json.dump(out, open(os.path.join(R, "src/engine/vfx/glyphs.json"), "w"), separators=(",", ":"), ensure_ascii=False)
print(len(out), "glyphs")
