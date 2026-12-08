"""Extrait et agrandit x4 les zones photo du visuel source (fond crème uni), bords fondus."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im = Image.open('source_visuel.jpg').convert('RGB')
ImageDraw.Draw(im).rectangle((428, 0, 490, 112), fill=(255, 242, 226))  # efface le début de l'ancien titre
for name, box in {'gauche': (4, 4, 484, 197), 'droite': (1186, 4, 1594, 197)}.items():
    c = im.crop(box); w, h = c.size
    up = c.resize((w*4, h*4), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))
    W, H = up.size; f = 60
    x = np.minimum(np.arange(W), np.arange(W)[::-1]) / f; y = np.minimum(np.arange(H), np.arange(H)[::-1]) / f
    up.putalpha(Image.fromarray((np.clip(np.minimum.outer(y, x), 0, 1) * 255).astype('uint8')))
    up.save(f'produits/{name}.png'); print(name, up.size)
