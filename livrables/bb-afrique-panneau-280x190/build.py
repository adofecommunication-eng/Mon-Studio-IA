"""Panneau BB Afrique 280 x 190 cm (1 unité SVG = 1 mm).
python3 detourage.py  (une fois)  puis  python3 build.py -> panneau.html
"""
import math, pathlib
from PIL import Image

HERE = pathlib.Path(__file__).parent
W, H = 2800, 1900
BG, BROWN = "#FFF2E2", "#AD4100"


def croissant(x, y, rot, s=1):
    """Croissant au trait : 5 lobes sur un arc, hachures dans chaque lobe."""
    lobes = [(-165, 75, 50, 20, -62), (-108, 5, 62, 40, -38), (0, -32, 74, 62, 0), (108, 5, 62, 40, 38), (165, 75, 50, 20, 62)]
    order = [0, 4, 1, 3, 2]
    out = ""
    for i in order:
        cx, cy, rx, ry, a = lobes[i]
        out += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({a} {cx} {cy})" fill="{BG}"/>'
        for k in (-.45, 0, .45):
            out += (f'<path d="M{cx + k*rx*.9:.1f},{cy - ry*.75:.1f} Q{cx + k*rx*1.25:.1f},{cy:.1f} {cx + k*rx*.9:.1f},{cy + ry*.75:.1f}" '
                    f'transform="rotate({a} {cx} {cy})" stroke-width="4"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{out}</g>'


def ble(x, y, rot, s=1):
    """Épi de blé au trait."""
    out = '<path d="M0,120 C2,40 0,-60 0,-150"/>'
    for i in range(6):
        yy = 60 - i * 38
        for sd in (-1, 1):
            cx = sd * 20
            out += (f'<ellipse cx="{cx}" cy="{yy}" rx="16" ry="30" transform="rotate({sd*28} {cx} {yy})" fill="{BG}"/>'
                    f'<path d="M{cx+sd*14:.0f},{yy-24} L{cx+sd*48:.0f},{yy-80}" stroke-width="3.5"/>')
    out += f'<ellipse cx="0" cy="-170" rx="14" ry="30" fill="{BG}"/><path d="M0,-198 L0,-260" stroke-width="3.5"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{out}</g>'


doodles = (ble(170, 40, 150, 1.0) + croissant(1400, -20, 180, 1.2) + ble(2630, 40, -150, 1.0)
           + croissant(30, 560, 75, 1.0) + croissant(2790, 520, -80, 1.05)
           + croissant(20, 1260, 70, 1.05) + croissant(2800, 1350, -75, 1.0)
           + ble(170, 1890, 25, 1.0) + croissant(1400, 1930, 0, 1.2) + ble(2630, 1890, -25, 1.0))

# grille produits : 4 x 2
ORDER = [["brioche", "sesame", "pain", "choco"], ["fraise", "raisin", "mie", "baguettes"]]
GRID_X0, CELL_W = 220, 590
ROWS_Y = [925, 1420]  # centre vertical de chaque rangée
BOX_W, BOX_H = 560, 450
prods = ""
for r, row in enumerate(ORDER):
    for c, name in enumerate(row):
        w, h = Image.open(HERE / "produits" / f"{name}.png").size
        k = min(BOX_W / w, BOX_H / h)
        pw, ph = w * k, h * k
        cx, cy = GRID_X0 + CELL_W * c + CELL_W / 2, ROWS_Y[r]
        prods += (f'<ellipse cx="{cx}" cy="{cy + ph/2 - 6:.0f}" rx="{pw*.42:.0f}" ry="18" fill="#7A3A10" opacity=".14" filter="url(#flou)"/>'
                  f'<image href="produits/{name}.png" x="{cx - pw/2:.1f}" y="{cy - ph/2:.1f}" width="{pw:.1f}" height="{ph:.1f}"/>')

tel_icon = (f'<circle r="52" fill="{BROWN}"/>'
            '<path d="M-22,-26 c-5,0 -8,3 -8,8 c0,28 22,50 50,50 c5,0 8,-3 8,-8 v-11 l-15,-6 l-7,8 c-9,-4 -16,-11 -20,-20 l8,-7 l-6,-15z" fill="#fff"/>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">
<defs><style>
 @font-face{{font-family:"Titan One";src:url("../bb-afrique-banniere/fonts/TitanOne.ttf")}}
 .t{{font-family:"Titan One";fill:{BROWN};letter-spacing:4px}}
</style><filter id="flou" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<g fill="none" stroke="{BROWN}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" opacity=".9">{doodles}</g>
<text x="{W/2}" y="355" text-anchor="middle" class="t" font-size="142">BOULANGERIE • GLACIER</text>
<text x="{W/2}" y="560" text-anchor="middle" class="t" font-size="142" id="l2">VIENNOISERIE • CAFÉ EXPRESS</text>
{prods}
<g transform="translate(503 1745)">{tel_icon}</g>
<text x="583" y="1782" class="t" font-size="104" id="tel">07 09 93 96 04 - 05 06 33 38 10</text>
</svg>'''
(HERE / "panneau.svg").write_text(svg, encoding="utf-8")
(HERE / "panneau.html").write_text(
    f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>BB Afrique – Panneau 280x190</title>'
    f'<style>@page{{size:{W}mm {H}mm;margin:0}}html,body{{margin:0}}svg{{display:block;width:100vw;height:auto}}</style>'
    f'</head><body>{svg}</body></html>', encoding="utf-8")
print("ok")
