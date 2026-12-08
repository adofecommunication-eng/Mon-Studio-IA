"""Bandeau BB Afrique « Café • Jus naturels • Glaces » 238,5 x 30 cm (1 unité = 1 mm).
python3 build.py -> bandeau.html (photos issues de source_visuel.jpg, textes refaits en vectoriel)"""
import pathlib
HERE = pathlib.Path(__file__).parent
W, H, K = 2385, 300, 2385 / 1600  # K : mm par pixel du visuel source
BG = "#FFF2E2"
F = "../bb-afrique-banniere/fonts"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">
<defs><style>
 @font-face{{font-family:"Titan One";src:url("{F}/TitanOne.ttf")}}
 @font-face{{font-family:"Baloo 2";font-weight:600;src:url("{F}/Baloo2-600.ttf")}}
 .t{{font-family:"Titan One";letter-spacing:2px}}
 .s{{font-family:"Baloo 2";font-weight:600;fill:#A84A14}}
</style>
<linearGradient id="gT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B8561C"/><stop offset="1" stop-color="#94400F"/></linearGradient>
<linearGradient id="gL" x1="0" x2="1"><stop offset="0" stop-color="#A84A14" stop-opacity="0"/><stop offset=".15" stop-color="#A84A14"/><stop offset=".85" stop-color="#A84A14"/><stop offset="1" stop-color="#A84A14" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<image href="produits/gauche.png" x="{4*K:.1f}" y="{4*K:.1f}" width="{480*K:.1f}" height="{193*K:.1f}"/>
<image href="produits/droite.png" x="{1186*K:.1f}" y="{4*K:.1f}" width="{408*K:.1f}" height="{193*K:.1f}"/>
<text x="1192" y="112" text-anchor="middle" class="t" font-size="64" fill="url(#gT)" id="titre">CAFÉ • JUS NATURELS • GLACES</text>
<rect x="860" y="134" width="664" height="4.5" rx="2" fill="url(#gL)"/>
<text x="1192" y="196" text-anchor="middle" class="s" font-size="44" id="s1">Espresso • Jus d’Orange • Cappuccino • Cocktail fruit</text>
<text x="1192" y="244" text-anchor="middle" class="s" font-size="44">Crème blanche ou Chocolat</text>
</svg>'''
(HERE / "bandeau.svg").write_text(svg, encoding="utf-8")
(HERE / "bandeau.html").write_text(
    f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>BB Afrique – Bandeau Café Jus Glaces</title>'
    f'<style>@page{{size:{W}mm {H}mm;margin:0}}html,body{{margin:0}}svg{{display:block;width:100vw;height:auto}}</style>'
    f'</head><body>{svg}</body></html>', encoding="utf-8")
print("ok")
