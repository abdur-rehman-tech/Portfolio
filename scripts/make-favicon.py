"""Build the favicon set: near-black rounded square with an orange bold serif "AR".

The letters are converted to SVG paths (no font needed at render time) straight from a
TrueType font's glyf table, so this needs only the Python standard library.
PNG / ICO rasters are rendered from that SVG with ImageMagick (`magick`).

    python3 scripts/make-favicon.py /usr/share/fonts/liberation-serif-fonts/LiberationSerif-Bold.ttf public
"""
import struct, subprocess, sys
from pathlib import Path

FONT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
INK, ORANGE = '#0E1116', '#FF5A1F'   # --ink / --orange in app/assets/css/main.css
TEXT, BOX, CAP_FILL, WIDTH_FILL = 'AR', 64, 0.44, 0.70   # max share of the box for letter height / width

data = FONT.read_bytes()
tables = {}
for i in range(struct.unpack('>H', data[4:6])[0]):
    tag, _, off, ln = struct.unpack('>4sIII', data[12 + 16 * i: 28 + 16 * i])
    tables[tag.decode()] = (off, ln)

def tbl(name): o, l = tables[name]; return data[o:o + l]

head = tbl('head'); upem = struct.unpack('>H', head[18:20])[0]; loc_long = struct.unpack('>h', head[50:52])[0]
num_glyphs = struct.unpack('>H', tbl('maxp')[4:6])[0]
num_hmetrics = struct.unpack('>H', tbl('hhea')[34:36])[0]
hmtx = tbl('hmtx')
loca_raw = tbl('loca')
loca = ([struct.unpack('>I', loca_raw[4 * i:4 * i + 4])[0] for i in range(num_glyphs + 1)] if loc_long
        else [2 * struct.unpack('>H', loca_raw[2 * i:2 * i + 2])[0] for i in range(num_glyphs + 1)])
glyf = tbl('glyf')

def cmap_lookup(ch: str) -> int:
    cmap = tbl('cmap')
    for i in range(struct.unpack('>H', cmap[2:4])[0]):
        pid, eid, off = struct.unpack('>HHI', cmap[4 + 8 * i: 12 + 8 * i])
        if (pid, eid) in ((3, 1), (0, 3)) and struct.unpack('>H', cmap[off:off + 2])[0] == 4:
            t = cmap[off:]
            segx2 = struct.unpack('>H', t[6:8])[0]; n = segx2 // 2
            ends = struct.unpack(f'>{n}H', t[14:14 + segx2])
            starts = struct.unpack(f'>{n}H', t[16 + segx2:16 + 2 * segx2])
            deltas = struct.unpack(f'>{n}h', t[16 + 2 * segx2:16 + 3 * segx2])
            ro_off = 16 + 3 * segx2
            c = ord(ch)
            for k in range(n):
                if starts[k] <= c <= ends[k]:
                    ro = struct.unpack('>H', t[ro_off + 2 * k: ro_off + 2 * k + 2])[0]
                    if ro == 0: return (c + deltas[k]) & 0xFFFF
                    p = ro_off + 2 * k + ro + 2 * (c - starts[k])
                    g = struct.unpack('>H', t[p:p + 2])[0]
                    return (g + deltas[k]) & 0xFFFF if g else 0
    raise SystemExit(f'no cmap entry for {ch!r}')

def advance(g: int) -> int:
    i = min(g, num_hmetrics - 1)
    return struct.unpack('>H', hmtx[4 * i:4 * i + 2])[0]

def contours(g: int):
    """Simple glyphs only (A and R are simple in Liberation Serif)."""
    raw = glyf[loca[g]:loca[g + 1]]
    nc = struct.unpack('>h', raw[0:2])[0]
    if nc < 0: raise SystemExit('composite glyph not supported')
    ends = struct.unpack(f'>{nc}H', raw[10:10 + 2 * nc]); npts = ends[-1] + 1
    p = 10 + 2 * nc; ilen = struct.unpack('>H', raw[p:p + 2])[0]; p += 2 + ilen
    flags = []
    while len(flags) < npts:
        f = raw[p]; p += 1; flags.append(f)
        if f & 8: r = raw[p]; p += 1; flags.extend([f] * r)
    def coords(short_bit, same_bit):
        nonlocal p
        v, out = 0, []
        for f in flags:
            if f & short_bit: d = raw[p]; p += 1; v += d if f & same_bit else -d
            elif not f & same_bit: v += struct.unpack('>h', raw[p:p + 2])[0]; p += 2
            out.append(v)
        return out
    xs = coords(2, 16); ys = coords(4, 32)
    res, s = [], 0
    for e in ends:
        res.append([(xs[i], ys[i], bool(flags[i] & 1)) for i in range(s, e + 1)]); s = e + 1
    return res

def to_path(cs, ox, oy, k):
    X = lambda x: round(ox + x * k, 2)
    Y = lambda y: round(oy - y * k, 2)
    d = []
    for pts in cs:
        if not pts[0][2]:   # start on an on-curve point
            i = next((j for j, q in enumerate(pts) if q[2]), None)
            pts = pts[i:] + pts[:i] if i is not None else [((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2, True)] + pts
        d.append(f'M{X(pts[0][0])} {Y(pts[0][1])}')
        ring = pts[1:] + [pts[0]]
        ctrl = None
        for x, y, on in ring:
            if on:
                d.append(f'Q{X(ctrl[0])} {Y(ctrl[1])} {X(x)} {Y(y)}' if ctrl else f'L{X(x)} {Y(y)}'); ctrl = None
            else:
                if ctrl:
                    mx, my = (ctrl[0] + x) / 2, (ctrl[1] + y) / 2
                    d.append(f'Q{X(ctrl[0])} {Y(ctrl[1])} {X(mx)} {Y(my)}')
                ctrl = (x, y)
        if ctrl: d.append(f'Q{X(ctrl[0])} {Y(ctrl[1])} {X(pts[0][0])} {Y(pts[0][1])}')
        d.append('Z')
    return ''.join(d)

glyphs = [cmap_lookup(c) for c in TEXT]
all_pts = [(gi, c) for gi, g in enumerate(glyphs) for c in contours(g)]
# measure ink box in font units (pen advances between glyphs)
pen, xmin, xmax, ymin, ymax = 0, 1e9, -1e9, 1e9, -1e9
offsets = []
for g in glyphs:
    offsets.append(pen)
    for c in contours(g):
        for x, y, _ in c:
            xmin, xmax = min(xmin, pen + x), max(xmax, pen + x); ymin, ymax = min(ymin, y), max(ymax, y)
    pen += advance(g)
k = min(BOX * CAP_FILL / (ymax - ymin), BOX * WIDTH_FILL / (xmax - xmin))
ox = (BOX - (xmax - xmin) * k) / 2 - xmin * k          # centre horizontally on the ink box
oy = (BOX + (ymax - ymin) * k) / 2 + ymin * k          # centre vertically on the ink box
d = ''.join(to_path(contours(g), ox + offsets[i] * k, oy, k) for i, g in enumerate(glyphs))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BOX} {BOX}">'
       f'<rect width="{BOX}" height="{BOX}" rx="14" fill="{INK}"/>'
       f'<path fill="{ORANGE}" d="{d}"/></svg>\n')
(OUT / 'favicon.svg').write_text(svg)

def render(size, name):
    subprocess.run(['magick', '-background', 'none', '-density', str(max(72, 72 * size // BOX * 4)),
                    str(OUT / 'favicon.svg'), '-resize', f'{size}x{size}', '-strip', str(OUT / name)], check=True)

for size, name in [(16, 'favicon-16x16.png'), (32, 'favicon-32x32.png'), (180, 'apple-touch-icon.png'),
                   (512, 'favicon-512x512.png'), (48, '_fav48.png')]:
    render(size, name)
subprocess.run(['magick', str(OUT / 'favicon-16x16.png'), str(OUT / 'favicon-32x32.png'), str(OUT / '_fav48.png'),
                str(OUT / 'favicon.ico')], check=True)
(OUT / '_fav48.png').unlink()
print('ok', FONT.name, f'scale={k:.4f}')
