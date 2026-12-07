"""Génère la bannière BB Afrique « Café · Jus naturel · Glace ».
Format : 2385 x 300 mm (1 unité SVG = 1 mm).  python3 build.py -> banniere.svg + banniere.html
"""
import math, pathlib

HERE = pathlib.Path(__file__).parent
W, H = 2385, 300

RED, RED_D, CHAR, ORANGE, CREAM = "#A0292A", "#7B1B1E", "#2B2E33", "#F7941D", "#FFF8EC"
BLUE, BLUE_D, RED_BG = "#1984A8", "#0F5E7A", "#8E2226"


def scoop(cx, cy, r, grad):
    p = (f"M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy} "
         f"Q{cx+.85*r},{cy+.36*r} {cx+.6*r},{cy+.2*r} Q{cx+.4*r},{cy+.48*r} {cx+.15*r},{cy+.22*r} "
         f"Q{cx-.1*r},{cy+.44*r} {cx-.35*r},{cy+.2*r} Q{cx-.6*r},{cy+.42*r} {cx-.8*r},{cy+.18*r} "
         f"Q{cx-.95*r},{cy+.2*r} {cx-r},{cy} Z")
    return (f'<path d="{p}" fill="url(#{grad})"/>'
            f'<ellipse cx="{cx-.38*r}" cy="{cy-.48*r}" rx="{.26*r}" ry="{.13*r}" fill="#fff" opacity=".5" '
            f'transform="rotate(-35 {cx-.38*r} {cy-.48*r})"/>')


def bean(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<ellipse rx="7" ry="10" fill="#5B2C12"/><ellipse rx="5" ry="8" cx="-1.5" cy="-1" fill="#7A3E1C"/>'
            f'<path d="M0,-8 Q-3.5,0 0,8" stroke="#2A1005" stroke-width="1.6" fill="none"/></g>')


def orange_slice(x, y, r, rot=0):
    seg = "".join(
        f'<line x1="0" y1="0" x2="{.8*r*math.cos(a):.2f}" y2="{.8*r*math.sin(a):.2f}" stroke="#FFE7B0" stroke-width="{r*.07:.2f}"/>'
        for a in [i * math.pi / 5 for i in range(10)])
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<circle r="{r}" fill="#EF7A00"/><circle r="{.9*r}" fill="#FFF1D0"/>'
            f'<circle r="{.82*r}" fill="url(#gPulp)"/>{seg}<circle r="{.12*r}" fill="#FFE7B0"/></g>')


def kiwi(x, y, r):
    seeds = "".join(
        f'<ellipse cx="{.5*r*math.cos(a):.2f}" cy="{.5*r*math.sin(a):.2f}" rx="{.06*r:.2f}" ry="{.12*r:.2f}" '
        f'fill="#2B1B0E" transform="rotate({math.degrees(a)+90:.1f} {.5*r*math.cos(a):.2f} {.5*r*math.sin(a):.2f})"/>'
        for a in [i * math.pi / 8 for i in range(16)])
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="#6D8B2A"/><circle r="{.9*r}" fill="#8BC34A"/>'
            f'<circle r="{.62*r}" fill="#A5D160"/>{seeds}<ellipse rx="{.28*r}" ry="{.2*r}" fill="#F1F8E2"/></g>')


def strawberry(x, y, s=1, rot=0):
    seeds = "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="1" ry="1.6" fill="#FFE082"/>'
                    for sx, sy in [(-6, -4), (2, -6), (8, -1), (-3, 3), (4, 5), (-8, 6), (0, 12), (6, 10)])
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M0,-12 C14,-15 19,-3 13,8 C9,16 3,21 0,23 C-3,21 -9,16 -13,8 C-19,-3 -14,-15 0,-12Z" fill="url(#gBerry)"/>'
            f'{seeds}<path d="M0,-11 L-9,-17 L-3,-14 L-4,-21 L0,-15 L4,-21 L3,-14 L9,-17Z" fill="#3E8E2F"/></g>')


def leaf(x, y, rot, s=1, col="#3E8E2F"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M0,0 C6,-10 20,-12 30,-4 C20,4 8,6 0,0Z" fill="{col}"/>'
            f'<path d="M0,0 C10,-4 20,-5 28,-4" stroke="#2C6B20" stroke-width="1" fill="none"/></g>')


def steam(dx=0):
    out = ""
    for i, ox in enumerate([-16, 0, 16]):
        h = 62 - abs(ox) * .8
        out += (f'<path d="M{ox+dx},-120 c-9,-12 9,-20 0,-32 c-9,-12 9,-20 0,{-h+52:.0f}" stroke="#9C7A62" '
                f'stroke-width="4" stroke-linecap="round" fill="none" opacity=".35"/>')
    return out


def glow(x, grad):
    return (f'<circle cx="{x}" cy="154" r="88" fill="#5E1215" opacity=".35"/>'
            f'<circle cx="{x}" cy="150" r="88" fill="#fff"/><circle cx="{x}" cy="150" r="83" fill="url(#{grad})"/>'
            f'<circle cx="{x}" cy="150" r="77" fill="none" stroke="{BLUE}" stroke-width="2" opacity=".55" stroke-dasharray="2 6" stroke-linecap="round"/>')


def pill(x, text, w=156, fs=12.5):
    return (f'<g><rect x="{x-w/2}" y="258" width="{w}" height="26" rx="13" fill="{BLUE}" stroke="#fff" stroke-width="2"/>'
            f'<rect x="{x-w/2+4}" y="262" width="{w-8}" height="18" rx="9" fill="none" stroke="#fff" stroke-width=".8" opacity=".5"/>'
            f'<text x="{x}" y="276" text-anchor="middle" class="pill" font-size="{fs}">{text.upper()}</text></g>')


# ---------------------------------------------------------------- produits
def espresso(x):
    cup = "M-50,-108 L50,-108 C50,-55 35,-22 0,-22 C-35,-22 -50,-55 -50,-108Z"
    return f'''<g transform="translate({x} 250)">
  <ellipse cx="0" cy="-4" rx="78" ry="9" fill="#000" opacity=".12"/>
  <ellipse cx="0" cy="-11" rx="76" ry="15" fill="url(#gWhite)" stroke="#D4CEC6" stroke-width="1"/>
  <ellipse cx="0" cy="-14" rx="44" ry="8" fill="#ECE7E0"/>
  <path d="M46,-92 C82,-96 80,-50 38,-46" stroke="#D9D4CC" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M46,-92 C78,-95 76,-52 38,-48" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="{cup}" fill="url(#gWhite)" stroke="#D4CEC6" stroke-width="1"/>
  <g clip-path="url(#clipEsp)"><rect x="-60" y="-80" width="120" height="13" fill="{RED}"/><rect x="-60" y="-64" width="120" height="3" fill="{ORANGE}"/></g>
  <text x="0" y="-45" text-anchor="middle" class="cupLogo" font-size="17">BB</text>
  <ellipse cx="0" cy="-108" rx="50" ry="12" fill="#fff" stroke="#D4CEC6" stroke-width="1"/>
  <ellipse cx="0" cy="-107" rx="44" ry="9" fill="url(#gCrema)"/>
  <ellipse cx="-12" cy="-109" rx="12" ry="3" fill="#E9B57A" opacity=".55"/>
  {steam()}
  {bean(-66,-30,-30)}{bean(-82,-12,20,.9)}{bean(70,-30,40,.9)}
</g>'''


def cappuccino(x):
    return f'''<g transform="translate({x} 250)">
  <ellipse cx="0" cy="-4" rx="84" ry="9" fill="#000" opacity=".12"/>
  <ellipse cx="0" cy="-11" rx="82" ry="16" fill="url(#gWhite)" stroke="#D4CEC6" stroke-width="1"/>
  <ellipse cx="0" cy="-14" rx="50" ry="9" fill="#ECE7E0"/>
  <path d="M58,-90 C96,-94 92,-44 46,-42" stroke="{RED_D}" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M58,-90 C92,-92 88,-46 46,-44" stroke="{RED}" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M-64,-108 L64,-108 C62,-52 42,-22 0,-22 C-42,-22 -62,-52 -64,-108Z" fill="url(#gCupRed)"/>
  <path d="M-52,-100 C-50,-70 -40,-45 -24,-34" stroke="#fff" stroke-width="5" opacity=".35" fill="none" stroke-linecap="round"/>
  <text x="0" y="-55" text-anchor="middle" class="cupLogo" font-size="22" fill="#fff">BB</text>
  <ellipse cx="0" cy="-108" rx="64" ry="15" fill="#FBF4EA"/>
  <ellipse cx="0" cy="-107" rx="57" ry="12" fill="url(#gFoam)"/>
  <path d="M0,-98 C-24,-104 -30,-113 -16,-116 C-8,-117 -2,-113 0,-110 C2,-113 8,-117 16,-116 C30,-113 24,-104 0,-98Z" fill="#FFFDF8"/>
  <path d="M0,-101 C-14,-105 -16,-110 -8,-111 C-4,-112 -1,-110 0,-108 C1,-110 4,-112 8,-111 C16,-110 14,-105 0,-101Z" fill="#E4C298"/>
  {steam(4)}
  <g transform="translate(-76 -18) rotate(-12)"><rect x="-26" y="-5" width="52" height="10" rx="5" fill="#8B4A22"/><rect x="-26" y="-5" width="52" height="4" rx="2" fill="#A9622F"/></g>
  {bean(78,-26,30,.9)}
</g>'''


def jus_orange(x):
    drops = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="2" ry="3.2" fill="#fff" opacity=".7"/>'
                    for dx, dy in [(-24, -120), (-18, -80), (22, -60), (14, -140), (-26, -40), (24, -100)])
    return f'''<g transform="translate({x} 250)">
  <ellipse cx="0" cy="-3" rx="80" ry="8" fill="#000" opacity=".12"/>
  <path d="M-41,-192 L41,-192 L35,-8 Q35,0 27,0 L-27,0 Q-35,0 -35,-8Z" fill="url(#gGlass)" stroke="#C9B9A2" stroke-width="1.2"/>
  <path d="M-37,-166 L37,-166 L32,-12 L-32,-12Z" fill="url(#gOJ)"/>
  <ellipse cx="0" cy="-166" rx="37" ry="5" fill="#FFD36B"/>
  <path d="M-32,-12 L32,-12 L31,-6 Q30,-3 24,-3 L-24,-3 Q-30,-3 -31,-6Z" fill="#E9DCC6" opacity=".8"/>
  <g transform="rotate(16 0 -160)"><rect x="4" y="-232" width="9" height="90" rx="4" fill="#fff"/>
   <path d="M4,-226 h9 v8 h-9z M4,-208 h9 v8 h-9z M4,-190 h9 v8 h-9z M4,-172 h9 v8 h-9z" fill="{RED}"/></g>
  <path d="M-33,-180 L-28,-24" stroke="#fff" stroke-width="6" opacity=".55" stroke-linecap="round"/>
  <path d="M-23,-182 L-21,-150" stroke="#fff" stroke-width="3" opacity=".5" stroke-linecap="round"/>
  {drops}
  <g clip-path="url(#clipRimL)">{orange_slice(-40,-186,30,-10)}</g>
  {leaf(-48,-210,-120,.8)}
  <circle cx="58" cy="-28" r="28" fill="url(#gOrange)"/>
  <ellipse cx="50" cy="-40" rx="8" ry="5" fill="#fff" opacity=".35" transform="rotate(-30 50 -40)"/>
  {leaf(60,-55,-60,.7)}
  <g transform="translate(-62 -16)"><ellipse rx="26" ry="15" fill="#E66A00"/><ellipse cy="-3" rx="24" ry="12" fill="#FFF1D0"/>
   <ellipse cy="-3" rx="21" ry="10" fill="url(#gPulp)"/>
   <path d="M0,-3 L0,-13 M0,-3 L15,-9 M0,-3 L18,0 M0,-3 L-15,-9 M0,-3 L-18,0 M0,-3 L10,5 M0,-3 L-10,5" stroke="#FFE7B0" stroke-width="1.6"/></g>
</g>'''


def cocktail(x):
    return f'''<g transform="translate({x} 250)">
  <ellipse cx="0" cy="-3" rx="84" ry="8" fill="#000" opacity=".12"/>
  <path d="M-46,-178 C-50,-130 -30,-100 -28,-60 L-30,-8 Q-30,0 -22,0 L22,0 Q30,0 30,-8 L28,-60 C30,-100 50,-130 46,-178Z" fill="url(#gGlass)" stroke="#C9B9A2" stroke-width="1.2"/>
  <path d="M-42,-160 C-45,-128 -26,-100 -24,-60 L-26,-10 L26,-10 L24,-60 C26,-100 45,-128 42,-160Z" fill="url(#gSunrise)"/>
  <ellipse cx="0" cy="-160" rx="42" ry="5" fill="#FFE27A"/>
  <path d="M-38,-170 C-40,-130 -24,-104 -21,-60" stroke="#fff" stroke-width="6" opacity=".5" fill="none" stroke-linecap="round"/>
  <g transform="rotate(-14 0 -150)"><rect x="-14" y="-228" width="8" height="90" rx="4" fill="#7CB342"/><rect x="-12" y="-228" width="2.5" height="90" fill="#fff" opacity=".45"/></g>
  <g transform="translate(36 -176) rotate(25)"><path d="M-14,0 L14,0 L0,-30Z" fill="#FFD54F" stroke="#E0A800" stroke-width="2"/>
   <path d="M-14,0 L14,0 L12,5 L-12,5Z" fill="#C68A2E"/><path d="M0,-30 L-6,-46 L0,-40 L4,-50 L5,-36Z" fill="#43A047"/></g>
  {kiwi(-4,-182,17)}
  {strawberry(-40,-178,1.1,-20)}
  {strawberry(-66,-18,1.15,-15)}
  {kiwi(62,-20,20)}
  <g transform="translate(-56 -40) rotate(-8)"><path d="M-14,10 A20,20 0 0 1 14,10Z" fill="#43A047"/><path d="M-12,8 A17,17 0 0 1 12,8Z" fill="#EF4F5A"/>
   <circle cx="-4" cy="2" r="1.3" fill="#222"/><circle cx="4" cy="3" r="1.3" fill="#222"/><circle cx="0" cy="-3" r="1.3" fill="#222"/></g>
</g>'''


def napolitaine(x):
    return f'''<g transform="translate({x} 254) scale(.8)">
  <ellipse cx="0" cy="-2" rx="60" ry="8" fill="#000" opacity=".12"/>
  <path d="M-42,-118 L42,-118 L3,-4 Q0,2 -3,-4Z" fill="url(#gCone)"/>
  <path d="M-42,-118 L42,-118 L3,-4 Q0,2 -3,-4Z" fill="url(#pWaffle)"/>
  <path d="M-44,-122 L44,-122 L42,-112 L-42,-112Z" fill="#B86F2A"/>
  {scoop(0,-128,46,'gChoc')}
  {scoop(0,-176,43,'gVan')}
  {scoop(0,-222,40,'gStrawIce')}
  <g transform="rotate(18 0 -250)"><rect x="-6" y="-300" width="13" height="66" rx="3" fill="#E8B46B"/>
   <path d="M-6,-292 h13 M-6,-282 h13 M-6,-272 h13 M-6,-262 h13 M-6,-252 h13" stroke="#B9782F" stroke-width="1.5"/></g>
  <circle cx="-20" cy="-240" r="2" fill="#7A3E1C"/><circle cx="14" cy="-236" r="2" fill="#7A3E1C"/><circle cx="2" cy="-252" r="2" fill="#7A3E1C"/>
</g>'''


def creme_choco(x):
    return f'''<g transform="translate({x} 252) scale(.9)">
  <ellipse cx="0" cy="-3" rx="70" ry="8" fill="#000" opacity=".12"/>
  <path d="M-48,-118 C-52,-80 -30,-56 -8,-50 L-6,-14 L-38,-8 Q-42,0 -34,0 L34,0 Q42,0 38,-8 L6,-14 L8,-50 C30,-56 52,-80 48,-118Z" fill="url(#gGlass)" stroke="#C9B9A2" stroke-width="1.2"/>
  <path d="M-44,-114 C-47,-82 -28,-60 -6,-55 L6,-55 C28,-60 47,-82 44,-114Z" fill="#4A2210"/>
  <path d="M-45,-106 C-42,-96 -30,-92 -20,-100 C-10,-90 4,-92 10,-100 C20,-90 34,-94 45,-104 C44,-86 30,-66 8,-60 L-8,-60 C-30,-66 -44,-86 -45,-106Z" fill="#FFF8EE"/>
  <path d="M-40,-104 C-36,-88 -26,-72 -12,-64" stroke="#fff" stroke-width="5" opacity=".55" fill="none" stroke-linecap="round"/>
  {scoop(-24,-132,32,'gWhite2')}
  {scoop(24,-132,32,'gWhite2')}
  {scoop(0,-170,30,'gWhite2')}
  <path d="M-50,-140 C-40,-150 -26,-138 -14,-146 C-2,-156 10,-140 22,-148 C34,-156 46,-142 54,-136 L54,-130 C50,-128 48,-118 45,-118 C42,-118 42,-128 38,-130 C30,-132 28,-114 24,-114 C20,-114 20,-130 12,-134 C4,-136 2,-120 -2,-120 C-6,-120 -6,-134 -14,-134 C-22,-134 -24,-112 -30,-112 C-36,-112 -34,-130 -42,-130 C-46,-128 -48,-122 -51,-124Z" fill="url(#gChocSauce)"/>
  <path d="M-26,-182 C-18,-194 -6,-178 2,-190 C12,-200 22,-184 28,-180 L27,-170 C24,-168 23,-160 20,-160 C17,-160 18,-170 12,-172 C6,-172 6,-158 2,-158 C-2,-158 -2,-170 -8,-172 C-14,-172 -16,-162 -20,-162 C-24,-162 -22,-172 -27,-174Z" fill="url(#gChocSauce)"/>
  <path d="M0,-196 C-16,-196 -18,-210 -8,-212 C-12,-222 2,-228 6,-220 C16,-222 18,-208 10,-204 C14,-198 8,-195 0,-196Z" fill="#FFFDF8" stroke="#EADFCF" stroke-width="1"/>
  <path d="M6,-226 C10,-240 20,-246 26,-250" stroke="#4E7D2A" stroke-width="2.2" fill="none"/>
  <circle cx="4" cy="-224" r="11" fill="url(#gCherry)"/><ellipse cx="0" cy="-228" rx="3.5" ry="2.2" fill="#fff" opacity=".6"/>
  <g transform="rotate(-24 -26 -170)"><rect x="-30" y="-232" width="9" height="70" rx="4" fill="#5B2C12"/><rect x="-28" y="-232" width="2.5" height="70" fill="#8A4B2A"/></g>
  <path d="M-62,-14 l12,-8 l6,10 l-12,6z" fill="#5B2C12"/><path d="M50,-12 l10,-10 l8,8 l-10,8z" fill="#4A2210"/><path d="M62,-30 l8,-4 l3,8 l-8,3z" fill="#6E3A1C"/>
</g>'''


def croissant(x, y, rot, s=1):
    segs = [(-30, 6, 7, 5, -40), (-20, -4, 10, 8, -25), (-8, -9, 12, 11, -8), (6, -9, 12, 11, 10), (18, -4, 10, 8, 25), (28, 6, 7, 5, 40)]
    body = "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{d}" transform="rotate({e} {a} {b})" fill="#C47A32"/>'
                   f'<path d="M{a-c*.4},{b-d*.6} Q{a},{b+d*.4} {a+c*.4},{b-d*.6}" stroke="#F3D3A2" stroke-width="1.2" fill="none"/>' for a, b, c, d, e in segs)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'


def pain_choco(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-26" y="-12" width="52" height="24" rx="9" fill="#C47A32"/>'
            f'<path d="M-20,-6 H20 M-22,0 H22 M-20,6 H20" stroke="#F3D3A2" stroke-width="1.3"/>'
            f'<ellipse cx="-24" cy="-2" rx="3" ry="5" fill="#4A2210"/><ellipse cx="24" cy="2" rx="3" ry="5" fill="#4A2210"/></g>')


def brioche(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-20,10 L-24,-2 H24 L20,10Z" fill="#A9622A"/>'
            f'<circle cx="-12" cy="-6" r="10" fill="#C47A32"/><circle cx="12" cy="-6" r="10" fill="#C47A32"/><circle cx="0" cy="-14" r="11" fill="#D08A3E"/>'
            f'<ellipse cx="-3" cy="-18" rx="4" ry="2" fill="#F3D3A2"/></g>')


def baguette(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-48" y="-8" width="96" height="16" rx="8" fill="#C47A32"/>'
            f'<path d="M-32,4 L-24,-4 M-14,4 L-6,-4 M4,4 L12,-4 M22,4 L30,-4" stroke="#F3D3A2" stroke-width="2.4" stroke-linecap="round"/></g>')


def wheat(x, y, rot, s=1):
    grains = "".join(f'<ellipse cx="{sd*4}" cy="{-i*7}" rx="2.6" ry="5" transform="rotate({sd*30} {sd*4} {-i*7})" fill="#C9963F"/>' for i in range(1, 6) for sd in (-1, 1))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0,14 V-40" stroke="#C9963F" stroke-width="1.6"/>{grains}</g>'


def d_croissant(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'
            f'<path d="M-9,-16 C-4,-22 4,-22 9,-16 L11,12 C4,16 -4,16 -11,12Z"/>'
            f'<path d="M-9,-14 C-18,-16 -26,-10 -27,0 L-11,10 M9,-14 C18,-16 26,-10 27,0 L11,10"/>'
            f'<path d="M-26,-2 C-34,0 -40,8 -38,16 C-32,16 -24,12 -19,6 M26,-2 C34,0 40,8 38,16 C32,16 24,12 19,6"/></g>')
def d_baguette(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-52" y="-10" width="104" height="20" rx="10"/>'
            f'<path d="M-34,5 L-24,-5 M-12,5 L-2,-5 M10,5 L20,-5 M30,5 L40,-5"/></g>')
def d_cupcake(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-20,0 L-15,26 H15 L20,0Z M-8,0 L-6,26 M8,0 L6,26 M0,0 V26"/>'
            f'<path d="M-24,0 C-30,-10 -18,-18 -12,-14 C-12,-26 12,-26 12,-14 C18,-18 30,-10 24,0Z M-4,-22 C-2,-30 4,-30 4,-34"/></g>')
def d_pain(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-30,22 V-6 C-40,-10 -36,-26 -22,-24 C-12,-32 12,-32 22,-24 C36,-26 40,-10 30,-6 V22Z"/>'
            f'<path d="M-30,-6 H30"/></g>')
def d_cookie(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><circle r="22"/><circle cx="-8" cy="-6" r="2.5"/><circle cx="7" cy="-9" r="2"/>'
            f'<circle cx="9" cy="6" r="2.5"/><circle cx="-6" cy="9" r="2"/><circle cx="0" cy="0" r="1.6"/></g>')
def d_brioche(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-26,20 L-30,4 H30 L26,20Z"/>'
            f'<path d="M-30,4 C-36,-12 -16,-18 -12,-8 C-14,-26 14,-26 12,-8 C16,-18 36,-12 30,4"/><path d="M-6,-14 C-2,-18 4,-18 6,-14"/></g>')
def d_painchoco(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-30" y="-14" width="60" height="28" rx="10"/>'
            f'<path d="M-22,-5 H22 M-24,3 H24"/><path d="M-30,-6 h-4 v10 h4 M30,-4 h4 v10 h-4"/></g>')
def d_gateau(x, y, r, s=1):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-28,20 V-4 L28,-16 V20Z M-28,-4 C-18,4 -8,-6 0,2 C8,-6 18,4 28,-6"/>'
            f'<circle cx="16" cy="-24" r="5"/><path d="M16,-29 C18,-34 22,-36 24,-36"/></g>')

DOODLES = (d_croissant(40, 40, -15) + d_cupcake(140, 30, 10, .9) + d_baguette(250, 50, -28, .9) + d_cookie(360, 34, 0)
           + d_pain(450, 44, 8, .9) + d_brioche(60, 120, 6, .9) + d_painchoco(170, 112, -12) + d_gateau(290, 128, 8, .9)
           + d_croissant(400, 120, 22, .9) + d_cookie(480, 140, 0, .8) + d_baguette(110, 186, 14, .8) + d_cupcake(240, 196, -10, .85)
           + d_painchoco(350, 196, 10, .9) + d_brioche(460, 210, -8, .8))

VIENNOISERIE = (croissant(34, 34, -18) + pain_choco(120, 30, 14) + baguette(200, 44, -22, .85) + brioche(280, 34, 8)
                + wheat(330, 62, 28, .9) + brioche(40, 112, -10, .9) + wheat(84, 120, -24, .9) + croissant(160, 112, 20, .95)
                + pain_choco(246, 118, -16) + croissant(316, 132, -30, .8) + baguette(60, 170, 12, .75) + pain_choco(196, 174, 6, .85))


# ---------------------------------------------------------------- zones
def heading(cx, lines, tagline, ty, bars_y):
    out = ""
    for txt, y, size in lines:
        out += (f'<text x="{cx+3.5}" y="{y+3.5}" text-anchor="middle" class="h" font-size="{size}" fill="{BLUE}" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round">{txt}</text>'
                f'<text x="{cx}" y="{y}" text-anchor="middle" class="h" font-size="{size}" fill="#fff">{txt}</text>')
    out += f'<text x="{cx}" y="{ty}" text-anchor="middle" class="script">{tagline}</text>'
    for i, col in enumerate(["#fff", BLUE, "#fff"]):
        out += f'<rect x="{cx-38}" y="{bars_y+i*8}" width="76" height="5" rx="2.5" fill="{col}"/>'
    return out


Z = [638, 1194, 1750]
D = 188

defs = f'''
<style>
 @font-face{{font-family:"Titan One";src:url("fonts/TitanOne.ttf")}}
 @font-face{{font-family:"Pacifico";src:url("fonts/Pacifico.ttf")}}
 @font-face{{font-family:"Lobster";src:url("fonts/Lobster.ttf")}}
 @font-face{{font-family:"Poppins";font-weight:600;src:url("fonts/Poppins-600.ttf")}}
 @font-face{{font-family:"Poppins";font-weight:800;src:url("fonts/Poppins-800.ttf")}}
 .h{{font-family:"Titan One";letter-spacing:1px}}
 .script{{font-family:"Pacifico";font-size:21px;fill:#FFE3CF}}
 .pill{{font-family:"Poppins";font-weight:800;fill:#fff;letter-spacing:.6px;text-transform:uppercase}}
 .cupLogo{{font-family:"Lobster";fill:{RED}}}
 .logo{{font-family:"Lobster"}}
 .p6{{font-family:"Poppins";font-weight:600}}
 .p8{{font-family:"Poppins";font-weight:800}}
</style>
<linearGradient id="gBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A42A2C"/><stop offset="1" stop-color="#861F22"/></linearGradient>
<pattern id="pVienno" width="520" height="240" patternUnits="userSpaceOnUse" patternTransform="translate(10 -20)"><g fill="none" stroke="#C25150" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".55">{DOODLES}</g></pattern>
<pattern id="pDots" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="3.5" cy="3.5" r=".9" fill="{CHAR}" opacity=".07"/></pattern>
<pattern id="pDotsW" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="3.5" cy="3.5" r=".9" fill="#fff" opacity=".07"/></pattern>
<radialGradient id="glC"><stop offset="0" stop-color="#FFFDF8"/><stop offset="1" stop-color="#F6E6D2"/></radialGradient>
<radialGradient id="glJ"><stop offset="0" stop-color="#FFFDF8"/><stop offset="1" stop-color="#FFF1D6"/></radialGradient>
<radialGradient id="glG"><stop offset="0" stop-color="#FFFDF8"/><stop offset="1" stop-color="#FCE6EA"/></radialGradient>
<linearGradient id="gWhite" x1="0" x2="1"><stop offset="0" stop-color="#D6D0C8"/><stop offset=".35" stop-color="#fff"/><stop offset=".7" stop-color="#F3EFEA"/><stop offset="1" stop-color="#C9C2B9"/></linearGradient>
<radialGradient id="gCrema" cx=".45" cy=".4"><stop offset="0" stop-color="#D9A060"/><stop offset=".6" stop-color="#A8642E"/><stop offset="1" stop-color="#4A2210"/></radialGradient>
<linearGradient id="gCupRed" x1="0" x2="1"><stop offset="0" stop-color="#8E0B11"/><stop offset=".3" stop-color="#EC2A30"/><stop offset=".65" stop-color="{RED}"/><stop offset="1" stop-color="#7E0A0F"/></linearGradient>
<radialGradient id="gFoam" cx=".5" cy=".5"><stop offset="0" stop-color="#F6E3C6"/><stop offset=".75" stop-color="#D9A86E"/><stop offset="1" stop-color="#9C6534"/></radialGradient>
<linearGradient id="gGlass" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".5" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient>
<linearGradient id="gOJ" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC53D"/><stop offset="1" stop-color="#FF7A00"/></linearGradient>
<radialGradient id="gPulp"><stop offset="0" stop-color="#FFC970"/><stop offset="1" stop-color="#FF9A1F"/></radialGradient>
<radialGradient id="gOrange" cx=".35" cy=".35"><stop offset="0" stop-color="#FFC266"/><stop offset=".6" stop-color="#F57C00"/><stop offset="1" stop-color="#C75000"/></radialGradient>
<linearGradient id="gSunrise" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE27A"/><stop offset=".38" stop-color="#FFAA1F"/><stop offset=".7" stop-color="#FF5A2E"/><stop offset="1" stop-color="#C8102E"/></linearGradient>
<radialGradient id="gBerry" cx=".4" cy=".35"><stop offset="0" stop-color="#FF6B6B"/><stop offset="1" stop-color="#C2121C"/></radialGradient>
<radialGradient id="gChoc" cx=".4" cy=".35"><stop offset="0" stop-color="#9A5A34"/><stop offset="1" stop-color="#4A2210"/></radialGradient>
<radialGradient id="gVan" cx=".4" cy=".35"><stop offset="0" stop-color="#FFFEF6"/><stop offset="1" stop-color="#EFD9A6"/></radialGradient>
<radialGradient id="gStrawIce" cx=".4" cy=".35"><stop offset="0" stop-color="#FFC9D8"/><stop offset=".7" stop-color="#F27A9E"/><stop offset="1" stop-color="#D84B7A"/></radialGradient>
<radialGradient id="gWhite2" cx=".4" cy=".35"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EEE2D0"/></radialGradient>
<linearGradient id="gChocSauce" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A3E1C"/><stop offset="1" stop-color="#3E1B0A"/></linearGradient>
<radialGradient id="gCherry" cx=".35" cy=".35"><stop offset="0" stop-color="#FF4D5A"/><stop offset="1" stop-color="#A3000F"/></radialGradient>
<linearGradient id="gCone" x1="0" x2="1"><stop offset="0" stop-color="#C97B2E"/><stop offset=".45" stop-color="#F2B766"/><stop offset="1" stop-color="#B86A22"/></linearGradient>
<pattern id="pWaffle" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0,0 V12 M0,0 H12" stroke="#9A5718" stroke-width="1.6" opacity=".55"/></pattern>
<linearGradient id="gRedPanel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E8DB3"/><stop offset="1" stop-color="#136F8F"/></linearGradient>
<linearGradient id="gCharPanel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E8DB3"/><stop offset="1" stop-color="#136F8F"/></linearGradient>
<clipPath id="clipEsp"><path d="M-50,-108 L50,-108 C50,-55 35,-22 0,-22 C-35,-22 -50,-55 -50,-108Z"/></clipPath>
<clipPath id="clipRimL"><rect x="-90" y="-260" width="200" height="250"/></clipPath>
'''

body = []
# fond
body.append(f'<rect width="{W}" height="{H}" fill="url(#gBg)"/><rect width="{W}" height="{H}" fill="url(#pVienno)"/>')
# halos produits
for cx, g in zip(Z, ["glC", "glJ", "glG"]):
    body.append(glow(cx - D, g) + glow(cx + D, g))
# séparateurs de zones
for sx in [916, 1472]:
    body.append(f'<line x1="{sx}" y1="38" x2="{sx}" y2="250" stroke="#fff" stroke-width="1.6" stroke-dasharray="1 7" stroke-linecap="round" opacity=".55"/>'
                f'<rect x="{sx-6}" y="138" width="12" height="12" fill="{BLUE}" stroke="#fff" stroke-width="2" transform="rotate(45 {sx} 144)"/>')
# petits éléments flottants
body.append(bean(470, 52, 25, .8) + bean(810, 46, -40, .7) + bean(1060, 252, 10, .7))
body.append(leaf(1300, 50, -30, .9) + f'<circle cx="1100" cy="58" r="5" fill="{ORANGE}" opacity=".6"/><circle cx="1290" cy="236" r="4" fill="#FF5A2E" opacity=".55"/>')
body.append('<circle cx="1610" cy="54" r="4" fill="#F27A9E" opacity=".7"/><circle cx="1880" cy="44" r="3.5" fill="#7A3E1C" opacity=".7"/>'
            '<circle cx="1640" cy="240" r="3" fill="#7A3E1C" opacity=".6"/>')
# titres de zones
body.append(heading(Z[0], [("CAFÉ", 156, 80)], "L’éveil des sens", 195, 214))
body.append(heading(Z[1], [("JUS", 120, 58), ("NATUREL", 168, 45)], "Fraîcheur &amp; vitamines", 203, 220))
body.append(heading(Z[2], [("GLACE", 152, 60)], "Fondez de plaisir", 191, 210))
# produits + étiquettes
body.append(espresso(Z[0] - D) + cappuccino(Z[0] + D))
body.append(jus_orange(Z[1] - D) + cocktail(Z[1] + D))
body.append(napolitaine(Z[2] - D) + creme_choco(Z[2] + D))
body.append(pill(Z[0] - D, "Espresso") + pill(Z[0] + D, "Cappuccino"))
body.append(pill(Z[1] - D, "Jus d’orange") + pill(Z[1] + D, "Cocktail de fruits"))
body.append(pill(Z[2] - D, "Glace napolitaine") + pill(Z[2] + D, "Crème blanche au chocolat", 184, 10.2))
# ruban rétro bas + filet haut
body.append(f'<rect y="286" width="{W}" height="3" fill="#fff"/><rect y="289" width="{W}" height="11" fill="{BLUE}"/>'
            f'<rect width="{W}" height="5" fill="{BLUE}"/><rect y="5" width="{W}" height="2" fill="#fff"/>')

# panneau logo (gauche)
body.append(f'''
<path d="M0,0 H346 L306,300 H0Z" fill="url(#gCharPanel)"/><path d="M0,0 H346 L306,300 H0Z" fill="url(#pDotsW)"/>
<path d="M346,0 H356 L316,300 H306Z" fill="#fff"/><path d="M362,0 H370 L330,300 H322Z" fill="{BLUE_D}"/>
<text x="150" y="150" text-anchor="middle" class="logo" font-size="150" fill="#fff" opacity=".12" transform="translate(4 4)">BB</text>
<text x="150" y="150" text-anchor="middle" class="logo" font-size="150" fill="{RED}" stroke="#fff" stroke-width="5" paint-order="stroke" stroke-linejoin="round">BB</text>
<text x="152" y="194" text-anchor="middle" class="p8" font-size="38" fill="#fff" letter-spacing="9">AFRIQUE</text>
<rect x="40" y="210" width="224" height="2" fill="#fff" opacity=".7"/>
<text x="152" y="234" text-anchor="middle" class="p6" font-size="12.5" fill="#fff" letter-spacing="2.2">BOULANGERIE · GLACIER</text>
<text x="152" y="254" text-anchor="middle" class="p6" font-size="12.5" fill="#fff" letter-spacing="2.2">VIENNOISERIE · CAFÉ EXPRESS</text>
''')

# panneau contact (droite)
cx = 2238
body.append(f'''
<path d="M2100,0 H{W} V300 H2060Z" fill="url(#gRedPanel)"/><path d="M2100,0 H{W} V300 H2060Z" fill="url(#pDotsW)"/>
<path d="M2090,0 H2100 L2060,300 H2050Z" fill="#fff"/><path d="M2074,0 H2082 L2042,300 H2034Z" fill="{BLUE_D}"/>
<text x="{cx}" y="58" text-anchor="middle" font-family="Pacifico" font-size="22" fill="#fff">Sur place ou à emporter</text>
<g transform="translate({cx} 92)">
 <rect x="-74" y="-14" width="148" height="24" rx="12" fill="{RED}"/>
 <path d="M-46,-7 c-2,0 -3,1 -3,3 c0,7 6,13 13,13 c2,0 3,-1 3,-3 v-3 l-4,-2 l-2,2 c-2,-1 -4,-3 -5,-5 l2,-2 l-2,-4z" fill="#fff" transform="translate(-19 0) scale(.9)"/>
 <text x="13" y="3.5" text-anchor="middle" class="p8" font-size="11.5" fill="#fff" letter-spacing="1.8">APPELEZ-NOUS</text>
</g>
<text x="{cx}" y="140" text-anchor="middle" class="p8" font-size="31" fill="#fff" letter-spacing=".5">07 09 93 96 04</text>
<text x="{cx}" y="178" text-anchor="middle" class="p8" font-size="31" fill="#fff" letter-spacing=".5">05 06 33 38 10</text>
<rect x="{cx-118}" y="202" width="236" height="44" rx="22" fill="#fff"/>
<circle cx="{cx-92}" cy="224" r="15" fill="{BLUE}"/>
<path d="M{cx-100},224 l5,6 l11,-12" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<text x="{cx-70}" y="220" class="p6" font-size="11" fill="{CHAR}" letter-spacing="1">PAIEMENT MOBILE</text>
<text x="{cx-70}" y="238" class="p8" font-size="15" fill="{CHAR}">Wave accepté</text>
''')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">'
       f'<defs>{defs}</defs>{"".join(body)}</svg>')
(HERE / "banniere.svg").write_text(svg, encoding="utf-8")
(HERE / "banniere.html").write_text(
    '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>BB Afrique – Bannière Café · Jus · Glace</title>'
    '<style>@page{size:2385mm 300mm;margin:0}html,body{margin:0;padding:0;background:#fff}svg{display:block;width:100vw;height:auto}</style>'
    f'</head><body>{svg}</body></html>', encoding="utf-8")
print("ok")
