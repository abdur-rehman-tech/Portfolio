"""Build pixel-aligned portraits from the single source photo (grey studio backdrop).

Outputs (all on the same canvas so the hero blob reveal lines up exactly):
  me-clean.png / .webp        clean head-and-shoulders, transparent background
  me-masked.png / .webp       same portrait + glass AI helmet, mesh, orange circuits, visor
  me-clean-tint.webp          orange-tinted grayscale (cards)
  me-masked-tint.webp         orange-tinted grayscale, masked
  cinematic.webp              wide 21:9 ink still for the Experience opener
  og.jpg                      1200x630 Open Graph image

PLACEHOLDER: the AI mask is drawn procedurally. Replace me-masked.* with an
image-generated version on the same canvas (see README).
"""
import math, sys, random
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageChops

SRC, OUT, FONTS = sys.argv[1], sys.argv[2], sys.argv[3]
INK = (14, 17, 22)
BONE = (235, 232, 224)
ORANGE = (255, 90, 31)

TOP = 120  # rows trimmed from the top of the source
full = Image.open(SRC).convert('RGB')
img = full.crop((0, TOP, full.width, full.height))
W, H = img.size
a = np.asarray(img).astype(np.float32)

# ---------- 1) background removal (flat grey studio backdrop) ----------
lum = a.mean(axis=2)
sat = a.max(axis=2) - a.min(axis=2)
bgish = (lum > 150) & (sat < 22)
# flood fill from the image border through background-like pixels
seen = np.zeros((H, W), bool)
q = deque()
for x in range(W):
    for y in (0, H - 1):
        if bgish[y, x]:
            q.append((y, x)); seen[y, x] = True
for y in range(H):
    for x in (0, W - 1):
        if bgish[y, x] and not seen[y, x]:
            q.append((y, x)); seen[y, x] = True
while q:
    y, x = q.popleft()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = y + dy, x + dx
        if 0 <= ny < H and 0 <= nx < W and not seen[ny, nx] and bgish[ny, nx]:
            seen[ny, nx] = True
            q.append((ny, nx))
bg_mask = seen

# local background colour (smoothly varying backdrop) for soft edges
bg_img = Image.fromarray(np.where(bg_mask[..., None], a, 0).astype(np.uint8))
cnt = Image.fromarray((bg_mask * 255).astype(np.uint8))
big = 61
bg_sum = np.asarray(bg_img.filter(ImageFilter.BoxBlur(big))).astype(np.float32)
c = np.asarray(cnt.filter(ImageFilter.BoxBlur(big))).astype(np.float32)[..., None] / 255.0
bg_col = np.where(c > 0.02, bg_sum / np.maximum(c, 1e-3), np.array([192, 192, 196], np.float32))

# alpha: 0 in background, ramp by colour distance near the boundary, 1 inside
dist = np.sqrt(((a - bg_col) ** 2).sum(axis=2))
ramp = np.clip((dist - 10) / 45, 0, 1)
near = np.asarray(Image.fromarray((bg_mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
alpha = np.where(bg_mask, 0.0, np.where(near, np.maximum(ramp, 0.0), 1.0))
alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) / 255
# un-blend the grey backdrop from semi-transparent edge pixels
al = np.clip(alpha, 1e-3, 1)[..., None]
fg = np.clip((a - (1 - al) * bg_col) / al, 0, 255)
rgba = np.dstack([fg, alpha * 255]).astype(np.uint8)
src = Image.fromarray(rgba, 'RGBA')

# ---------- 2) procedural AI mask ----------
CX, CY = 550, 502 - TOP     # face centre (between the eyes)
K = 2.1                     # scale vs. the reference layout
SS = 2                      # supersampling


def P(x, y):
    """Reference-layout point (old 326/168 centred) -> this canvas, supersampled."""
    return (round((CX + (x - 326) * K) * SS), round((CY + (y - 168) * K) * SS))


def L(v):
    return max(1, round(v * K * SS))


ov = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
sx0, sy0 = P(190, 2)
sx1, sy1 = P(462, 330)

# glass shell
d.ellipse([sx0, sy0, sx1, sy1], fill=(235, 232, 224, 30), outline=(255, 255, 255, 160), width=L(1.4))
d.ellipse([sx0 + L(6), sy0 + L(6), sx1 - L(6), sy1 - L(6)], outline=(14, 17, 22, 60), width=L(0.7))

# wireframe mesh clipped to the shell
mesh = Image.new('RGBA', ov.size, (0, 0, 0, 0))
md = ImageDraw.Draw(mesh)
ecx, ecy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
erx, ery = (sx1 - sx0) / 2, (sy1 - sy0) / 2
for k in range(1, 10):
    t = -1 + k * (2 / 10)
    y = ecy + t * ery
    half = erx * math.sqrt(max(0, 1 - t * t))
    bulge = L(9) * (1 - abs(t))
    md.arc([ecx - half, y - bulge, ecx + half, y + bulge], 0, 180, fill=(255, 255, 255, 80), width=L(0.6))
for k in range(-5, 6):
    rx = abs(k) / 5.5 * erx
    if rx < 2:
        md.line([ecx, sy0, ecx, sy1], fill=(255, 255, 255, 80), width=L(0.6))
        continue
    box = [ecx - rx, sy0, ecx + rx, sy1]
    md.arc(box, 90, 270, fill=(255, 255, 255, 80), width=L(0.6)) if k < 0 else md.arc(box, -90, 90, fill=(255, 255, 255, 80), width=L(0.6))
clip = Image.new('L', ov.size, 0)
ImageDraw.Draw(clip).ellipse([sx0, sy0, sx1, sy1], fill=255)
mesh.putalpha(ImageChops.multiply(mesh.getchannel('A'), clip))
ov.alpha_composite(mesh)

# orange circuit traces
traces = [
    [(238, 170), (214, 170), (214, 232), (238, 256)],
    [(414, 170), (440, 170), (440, 226), (420, 250)],
    [(326, 140), (326, 96), (290, 72), (262, 72)],
    [(326, 96), (362, 72), (392, 72)],
    [(262, 205), (262, 238), (290, 262)],
    [(392, 205), (392, 238), (364, 262)],
    [(300, 300), (326, 318), (352, 300)],
    [(222, 120), (250, 120), (262, 132)],
    [(430, 120), (402, 120), (390, 132)],
]
for pts in traces:
    d.line([P(x, y) for x, y in pts], fill=ORANGE + (235,), width=L(1.3), joint='curve')
    for (x, y) in (pts[0], pts[-1]):
        px, py = P(x, y)
        r = L(2.2)
        d.ellipse([px - r, py - r, px + r, py + r], fill=ORANGE + (255,))

# dark reflective visor across the eyes (measured on this photo)
vx0, vy0, vx1, vy1 = 392 * SS, (466 - TOP) * SS, 712 * SS, (540 - TOP) * SS
d.rounded_rectangle([vx0, vy0, vx1, vy1], radius=36 * SS, fill=INK + (234,), outline=(255, 255, 255, 120), width=2 * SS)
rnd = random.Random(7)
for i in range(6):
    y = vy0 + (14 + i * 9) * SS
    x0 = vx0 + (30 + rnd.randint(0, 50)) * SS
    d.line([x0, y, x0 + rnd.randint(40, 120) * SS, y], fill=ORANGE + (120 if i % 2 else 70,), width=SS)
d.line([vx1 - 95 * SS, vy0 + 8 * SS, vx1 - 125 * SS, vy1 - 8 * SS], fill=(255, 255, 255, 70), width=8 * SS)
d.line([vx1 - 70 * SS, vy0 + 10 * SS, vx1 - 92 * SS, vy1 - 22 * SS], fill=(255, 255, 255, 45), width=3 * SS)
for ex in (475, 625):  # eye reticles
    ey = 502 - TOP
    r = 18
    d.ellipse([(ex - r) * SS, (ey - r) * SS, (ex + r) * SS, (ey + r) * SS], outline=ORANGE + (200,), width=2 * SS)
    d.line([(ex - 28) * SS, ey * SS, (ex - 10) * SS, ey * SS], fill=ORANGE + (200,), width=SS)
    d.line([(ex + 10) * SS, ey * SS, (ex + 28) * SS, ey * SS], fill=ORANGE + (200,), width=SS)

# specular highlight
d.arc([sx0 + L(18), sy0 + L(14), sx1 - L(60), sy1 - L(120)], 200, 250, fill=(255, 255, 255, 140), width=L(2))

ov = ov.resize((W, H), Image.LANCZOS)
masked = src.copy()
masked.alpha_composite(ov)


def save(im, name, png=True):
    if png:
        im.save(f'{OUT}/{name}.png', optimize=True)
    im.save(f'{OUT}/{name}.webp', quality=86, method=6)


save(src, 'me-clean')
save(masked, 'me-masked')


def tint(im):
    """Orange-tinted grayscale: luminance mapped ink -> burnt orange -> bone."""
    al = im.getchannel('A')
    g = ImageOps.grayscale(im.convert('RGB'))
    t = ImageOps.colorize(g, black=INK, mid=(160, 88, 60), white=BONE, midpoint=118).convert('RGBA')
    t.putalpha(al)
    return t


save(tint(src), 'me-clean-tint', png=False)
save(tint(masked), 'me-masked-tint', png=False)

# cinematic 21:9: ink field, large tinted masked face on the right, scanlines
CW, CH = 2100, 900
cine = Image.new('RGB', (CW, CH), INK)
face = tint(masked).crop((230, 0, 870, 780))
face = face.resize((int(face.width * 1.25), int(face.height * 1.25)), Image.LANCZOS)
cine.paste(face, (CW - face.width - 160, CH - face.height + 120), face)
cd = ImageDraw.Draw(cine)
for i in range(0, CH, 6):
    cd.line([(0, i), (CW, i)], fill=(10, 12, 16))
cine.save(f'{OUT}/cinematic.webp', quality=82, method=6)

# Open Graph card
og = Image.new('RGB', (1200, 630), BONE)
port = masked.resize((int(W * 0.6), int(H * 0.6)), Image.LANCZOS)
og.paste(port, (1200 - port.width + 30, 630 - port.height), port)
od = ImageDraw.Draw(og)
try:
    serif = ImageFont.truetype(f'{FONTS}/BodoniModa[opsz,wght].ttf', 86)
    serif.set_variation_by_axes([96, 500])
    sans = ImageFont.truetype(f'{FONTS}/MonaSans[wdth,wght].ttf', 96)
    sans.set_variation_by_axes([75, 900])
    small = ImageFont.truetype(f'{FONTS}/MonaSans[wdth,wght].ttf', 26)
    small.set_variation_by_axes([100, 700])
    od.text((64, 140), 'ABDUR', font=serif, fill=INK)
    od.text((64, 232), 'REHMAN', font=sans, fill=INK)
    od.text((64, 380), 'DEVOPS & DEVSECOPS ENGINEER', font=small, fill=INK)
    od.text((64, 420), 'FOUNDER, ARTECHOPS', font=small, fill=ORANGE)
except Exception as e:
    print('og text skipped:', e)
od.rectangle([64, 500, 220, 508], fill=ORANGE)
og.save(f'{OUT}/og.jpg', quality=88)
print('canvas', W, H)
