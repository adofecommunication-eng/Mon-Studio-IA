from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys

SRC, OUT = sys.argv[1], sys.argv[2]
S = 4
F = '/usr/share/fonts/opentype/inter/'
def font(name, px): return ImageFont.truetype(F + name, int(px))

src = Image.open(SRC).convert('RGB')
W, H = src.size[0] * S, src.size[1] * S
img = src.resize((W, H), Image.LANCZOS)
img = img.filter(ImageFilter.UnsharpMask(radius=6, percent=90, threshold=2))
img = ImageEnhance.Contrast(img).enhance(1.05)
img = ImageEnhance.Color(img).enhance(1.08)
img = img.convert('RGBA')

def s(v): return int(round(v * S))

def fill_rows(box, lx=None, rx=None):
    """Repaint a rectangle with a row-wise interpolation between its left and right edge colours (clean background)."""
    x0, y0, x1, y1 = [s(v) for v in box]
    a = np.array(img)
    lx = s(lx) if lx is not None else x0 - 2
    rx = s(rx) if rx is not None else x1
    L = a[y0:y1, lx:lx + 2].mean(axis=1)
    R = a[y0:y1, rx:rx + 2].mean(axis=1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = (L[:, None, :] * (1 - t) + R[:, None, :] * t).astype(np.uint8)
    return Image.fromarray(a)

def grad(size, c1, c2, horizontal=False):
    w, h = size
    t = np.linspace(0, 1, w if horizontal else h)
    c = np.array(c1)[None] * (1 - t[:, None]) + np.array(c2)[None] * t[:, None]
    arr = np.tile(c[None], (h, 1, 1)) if horizontal else np.tile(c[:, None], (1, w, 1))
    return Image.fromarray(arr.astype(np.uint8), 'RGB').convert('RGBA')

def paste_shape(shape_fn, size_box, fill_img, shadow=None):
    """shape_fn(draw) draws the mask (in full-canvas coords)."""
    global img
    m = Image.new('L', (W, H), 0)
    shape_fn(ImageDraw.Draw(m))
    if shadow:
        off, blur, alpha = shadow
        sh = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda p: int(p * alpha))
        sl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sl.putalpha(sh)
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); layer.paste(sl, (0, off))
        img = Image.alpha_composite(img, layer)
    full = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x0, y0, x1, y1 = size_box
    full.paste(fill_img.resize((x1 - x0, y1 - y0)), (x0, y0))
    full.putalpha(Image.composite(full.getchannel('A'), Image.new('L', (W, H), 0), m))
    img = Image.alpha_composite(img, full)

def text(xy, t, f, fill, anchor='mm', skew=0.0, spacing=0, stroke=0, stroke_fill=None, shadow=None):
    """Draw text supersampled on its own layer (supports italic skew and letter spacing)."""
    global img
    # measure
    if spacing:
        ws = [f.getlength(c) for c in t]
        tw = sum(ws) + spacing * (len(t) - 1)
    else:
        tw = f.getlength(t)
    asc, desc = f.getmetrics()
    pad = int(f.size * 0.6)
    lw, lh = int(tw + 2 * pad + f.size * abs(skew)), asc + desc + 2 * pad
    layer = Image.new('RGBA', (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if spacing:
        x = pad
        for c, w in zip(t, ws):
            d.text((x, pad), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
            x += w + spacing
    else:
        d.text((pad, pad), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    if skew:
        layer = layer.transform(layer.size, Image.AFFINE, (1, skew, -skew * lh / 2, 0, 1, 0), Image.BICUBIC)
    bb = layer.getbbox()
    layer = layer.crop(bb)
    cx, cy = xy
    x = int(cx - layer.width / 2) if anchor[0] == 'm' else int(cx)
    y = int(cy - layer.height / 2)
    if shadow:
        off, blur, alpha = shadow
        sa = layer.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda p: int(p * alpha))
        sl = Image.new('RGBA', layer.size, (0, 0, 0, 0)); sl.putalpha(sa)
        img.alpha_composite(sl, (x, y + off))
    img.alpha_composite(layer, (x, y))
    return layer.size

def fit(fontname, t, maxw, maxh):
    px = maxh * 1.6
    while True:
        f = font(fontname, px)
        bb = f.getbbox(t)
        if bb[2] - bb[0] <= maxw and bb[3] - bb[1] <= maxh: return f
        px -= 2

ORANGE_T, ORANGE_B = (255, 112, 8), (226, 40, 2)
BLACK = (18, 18, 20)

# ---------------- LOGO TEXT ----------------
img = img.convert('RGB')
img = fill_rows((92, 98, 394, 108), lx=40, rx=402)
img = fill_rows((56, 108, 394, 200), lx=40, rx=402)
img = img.convert('RGBA')
f = fit('Inter-Black.otf', 'JE VEUX', s(314), s(51))
text((s(228), s(126.5)), 'JE VEUX', f, BLACK)
f = fit('Inter-ExtraBold.otf', 'LOCATION', s(170), s(25))
text((s(222), s(178)), 'LOCATION', f, (238, 52, 10), spacing=s(5.5))
d = ImageDraw.Draw(img)
for x0, x1 in ((68, 96), (348, 376)):
    d.rounded_rectangle((s(x0), s(176.5), s(x1), s(179.5)), radius=s(1.5), fill=(238, 52, 10))

# ---------------- TITLE ----------------
img = img.convert('RGB')
img = fill_rows((452, 18, 945, 196))
img = fill_rows((502, 196, 882, 234), lx=500, rx=883)
img = img.convert('RGBA')
k = 0.12  # slant
def para(x0, y0, x1, y1, r=0):
    sl = (y1 - y0) * k
    return [(s(x0 + sl), s(y0)), (s(x1 + sl), s(y0)), (s(x1), s(y1)), (s(x0), s(y1))]
# white badge
pw = para(486, 27, 876, 88)
paste_shape(lambda d: d.polygon(pw, fill=255), (s(486), s(27), s(890), s(88)),
            grad((10, 10), (255, 255, 255), (232, 232, 236)), shadow=(s(3), s(5), 0.35))
# orange band
po = para(460, 78, 920, 168)
paste_shape(lambda d: d.polygon(po, fill=255), (s(460), s(78), s(935), s(168)),
            grad((10, 10), ORANGE_T, ORANGE_B), shadow=(s(5), s(7), 0.45))
# black pill
pb = para(574, 176, 800, 218)
paste_shape(lambda d: d.polygon(pb, fill=255), (s(574), s(176), s(810), s(218)),
            grad((10, 10), (45, 45, 48), (8, 8, 10)), shadow=(s(3), s(5), 0.4))
f = fit('InterDisplay-BlackItalic.otf', 'MITSUBISHI', s(300), s(40))
text((s(686), s(57)), 'MITSUBISHI', f, BLACK, skew=-0.0, )
f = fit('InterDisplay-BlackItalic.otf', 'PAJERO', s(330), s(62))
text((s(693), s(123)), 'PAJERO', f, (255, 255, 255), shadow=(s(2), s(3), 0.35))
f = fit('InterDisplay-BlackItalic.otf', '7 PLACES', s(160), s(27))
text((s(690), s(197)), '7 PLACES', f, (255, 255, 255))
# re-slant MITSUBISHI: use italic font instead
# (drawn upright above; overlay italic version)

# ---------------- PRICE PANEL ----------------

panel = (24, 858, 956, 1036)
paste_shape(lambda d: d.rounded_rectangle([s(v) for v in panel], radius=s(22), fill=255),
            (s(24), s(858), s(956), s(1036)), grad((10, 10), (255, 255, 255), (238, 238, 242)),
            shadow=(s(6), s(10), 0.35))
d = ImageDraw.Draw(img)
d.rounded_rectangle([s(v) for v in panel], radius=s(22), outline=(255, 255, 255), width=s(2))
# dividers
for x, y0, y1, c in ((268, 905, 1020, (150, 150, 150)), (495, 880, 1024, (40, 40, 40)), (725, 905, 1020, (150, 150, 150))):
    d.rectangle((s(x) - S // 2, s(y0), s(x) + S // 2, s(y1)), fill=c)

def tab(cx, label):
    x0, x1, y0, y1 = cx - 152, cx + 152, 836, 894
    paste_shape(lambda dd: dd.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(18), fill=255),
                (s(x0), s(y0), s(x1), s(y1)), grad((10, 10), ORANGE_T, ORANGE_B), shadow=(s(3), s(5), 0.35))
    ff = fit('Inter-ExtraBoldItalic.otf', label, s(225), s(24))
    text((s(cx), s(865)), label, ff, (255, 255, 255), shadow=(s(1), s(2), 0.3))
tab(271, 'DANS ABIDJAN')
tab(718, 'HORS ABIDJAN')

cols = [(155, 'AVEC CHAUFFEUR', '60.000'), (377, 'SANS CHAUFFEUR', '50.000'),
        (612, 'AVEC CHAUFFEUR', '80.000'), (838, 'SANS CHAUFFEUR', '70.000')]
lab_f = fit('Inter-ExtraBold.otf', 'SANS CHAUFFEUR', s(196), s(16))
for cx, lab, price in cols:
    text((s(cx), s(919)), lab, lab_f, BLACK)
    x0, x1, y0, y1 = cx - 104, cx + 104, 936, 1018
    paste_shape(lambda dd: dd.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(16), fill=255),
                (s(x0), s(y0), s(x1), s(y1)), grad((10, 10), ORANGE_T, ORANGE_B), shadow=(s(4), s(6), 0.4))
    # price line: big number + smaller FCFA
    fn = font('Inter-Black.otf', s(36)); fc = font('Inter-ExtraBold.otf', s(24))
    wn, wc, gap = fn.getlength(price), fc.getlength('FCFA'), s(8)
    tot = wn + gap + wc
    if tot > s(190):
        sc = s(190) / tot
        fn = font('Inter-Black.otf', s(36) * sc); fc = font('Inter-ExtraBold.otf', s(24) * sc)
        wn, wc, gap = fn.getlength(price), fc.getlength('FCFA'), gap * sc
        tot = wn + gap + wc
    left = s(cx) - tot / 2
    base = s(978)  # baseline
    d = ImageDraw.Draw(img)
    for dx, dy, a in ((0, S, 70),):
        d.text((left + dx, base + dy), price, font=fn, fill=(120, 20, 0, a), anchor='ls')
    d.text((left, base), price, font=fn, fill=(255, 255, 255), anchor='ls')
    d.text((left + wn + gap, base), 'FCFA', font=fc, fill=(255, 255, 255), anchor='ls')
    fj = font('Inter-Bold.otf', s(15.5))
    d.text((s(cx), s(1004)), '/ JOUR', font=fj, fill=(255, 255, 255), anchor='mm')

img.convert('RGB').save(OUT, quality=97, subsampling=0)
print(img.size)
