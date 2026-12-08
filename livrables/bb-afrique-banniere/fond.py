"""Fond seul BB Afrique : couleur unie + dessins boulangerie au trait.
Exemples :
  python3 fond.py                                   -> fond.html (rouge, 2385 x 300 mm)
  python3 fond.py "#F7EEDD" "#E2D0AE" fond-creme    -> crème, 2385 x 300 mm
  python3 fond.py "#F7EEDD" "#E2D0AE" fond-creme-3x3 3000 3000 2.5
Arguments : couleur fond, couleur trait, nom, largeur mm, hauteur mm, échelle des dessins.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import DOODLES  # réutilise les dessins au trait de la bannière

a = sys.argv[1:]
FOND = a[0] if len(a) > 0 else "#7E141C"
TRAIT = a[1] if len(a) > 1 else "#963039"
NAME = a[2] if len(a) > 2 else "fond"
W = float(a[3]) if len(a) > 3 else 2385
H = float(a[4]) if len(a) > 4 else 300
SCALE = float(a[5]) if len(a) > 5 else 1.25

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}mm" height="{H:g}mm"><defs>'
       f'<pattern id="p" width="520" height="240" patternUnits="userSpaceOnUse" patternTransform="translate(-30 -10) scale({SCALE})">'
       f'<g fill="none" stroke="{TRAIT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{DOODLES}</g></pattern></defs>'
       f'<rect width="{W:g}" height="{H:g}" fill="{FOND}"/><rect width="{W:g}" height="{H:g}" fill="url(#p)"/></svg>')
here = pathlib.Path(__file__).parent
(here / f"{NAME}.svg").write_text(svg, encoding="utf-8")
(here / f"{NAME}.html").write_text(
    f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{{size:{W:g}mm {H:g}mm;margin:0}}'
    f'html,body{{margin:0}}svg{{display:block;width:100vw;height:auto}}</style></head><body>{svg}</body></html>', encoding="utf-8")
print(NAME, W, H)
