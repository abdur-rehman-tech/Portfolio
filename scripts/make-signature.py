"""Convert a word set in Yellowtail into a single SVG path (for stroke-dashoffset drawing)."""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

font = TTFont(sys.argv[1])
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font['head'].unitsPerEm


def word_path(text):
    pen = SVGPathPen(gs)
    bpen = BoundsPen(gs)
    x = 0
    for ch in text:
        g = cmap[ord(ch)]
        # flip y (font units are y-up)
        tp = TransformPen(pen, (1, 0, 0, -1, x, 0))
        gs[g].draw(tp)
        gs[g].draw(TransformPen(bpen, (1, 0, 0, -1, x, 0)))
        x += gs[g].width
    xmin, ymin, xmax, ymax = bpen.bounds
    pad = 20
    return {
        'd': pen.getCommands(),
        'viewBox': f'{round(xmin - pad)} {round(ymin - pad)} {round(xmax - xmin + 2 * pad)} {round(ymax - ymin + 2 * pad)}',
    }


out = {w: word_path(w) for w in sys.argv[2:]}
print(json.dumps(out))
