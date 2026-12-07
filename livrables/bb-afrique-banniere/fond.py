"""Fond seul BB Afrique : rouge uni + dessins boulangerie au trait. 2385 x 300 mm.
python3 fond.py -> fond.html (puis export PNG/PDF)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import DOODLES, W, H  # réutilise les dessins au trait de la bannière

FOND, TRAIT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("#7E141C", "#963039")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><defs>'
       f'<pattern id="p" width="520" height="240" patternUnits="userSpaceOnUse" patternTransform="translate(-30 -10) scale(1.25)">'
       f'<g fill="none" stroke="{TRAIT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{DOODLES}</g></pattern></defs>'
       f'<rect width="{W}" height="{H}" fill="{FOND}"/><rect width="{W}" height="{H}" fill="url(#p)"/></svg>')
here = pathlib.Path(__file__).parent
(here / f"{sys.argv[3] if len(sys.argv) > 3 else 'fond'}.svg").write_text(svg, encoding="utf-8")
name = sys.argv[3] if len(sys.argv) > 3 else "fond"
(here / f"{name}.html").write_text('<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{size:2385mm 300mm;margin:0}'
    f'html,body{{margin:0}}svg{{display:block;width:100vw;height:auto}}</style></head><body>{svg}</body></html>', encoding="utf-8")
