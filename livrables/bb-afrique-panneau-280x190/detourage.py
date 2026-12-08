"""Détoure les produits du visuel source (fond crème uni) et les agrandit x4 pour l'impression."""
import numpy as np, pathlib
from PIL import Image, ImageFilter
from scipy import ndimage

BG = np.array([255, 242, 226])
here = pathlib.Path(__file__).parent / "produits"
for f in sorted(here.glob("*_brut.png")):
    src = Image.open(f).convert("RGB")
    a = np.asarray(src).astype(int)
    fg = np.abs(a - BG).sum(2) > 30
    fg = ndimage.binary_opening(fg, structure=np.ones((3, 3)), iterations=2)  # efface les traits fins des dessins
    fg = ndimage.binary_closing(fg, iterations=2)
    lab, n = ndimage.label(fg)
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    keep = np.zeros_like(fg)
    for i, s in enumerate(sizes, 1):
        comp = lab == i
        ys, xs = np.nonzero(comp)
        fill = s / ((np.ptp(ys) + 1) * (np.ptp(xs) + 1))
        if s > .12 * sizes.max() and fill > .25:  # garde les produits, jette les traits fins des dessins
            keep |= comp
    keep = ndimage.binary_dilation(ndimage.binary_fill_holes(keep), iterations=1)
    alpha = Image.fromarray((keep * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
    src.putalpha(alpha)
    src = src.crop(src.getbbox())
    w, h = src.size
    up = src.resize((w * 4, h * 4), Image.LANCZOS)
    rgb = up.convert("RGB").filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))
    rgb.putalpha(up.getchannel("A"))
    rgb.save(here / f.name.replace("_brut", ""))
    print(f.name, rgb.size)
