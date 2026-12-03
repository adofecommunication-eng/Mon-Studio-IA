import numpy as np, wave
SR = 48000; DUR = 47.8; OFF = 0.3; N = int(SR * DUR)
rng = np.random.default_rng(7)

def load(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32768
    return a
def save(p, a):
    a = a / (np.abs(a).max() + 1e-9) * 0.89
    w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()

SFX = load('sfx1.wav')
def clip(a, b, fade_out=0.05, peak=0.7):
    c = SFX[int(a * SR):int(b * SR)].copy()
    n = int(fade_out * SR); c[-n:] *= np.linspace(1, 0, n)[:, None]
    c[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR))[:, None]
    return c / (np.abs(c).max() + 1e-9) * peak
# clips from the client's SFX file: (audio, offset of the "hit" inside the clip)
TICKS   = (clip(0.03, 0.70, .08), 0.0)
TICK1   = (clip(0.595, 0.665, .02, .6), 0.025)
DING    = (clip(1.50, 3.40, .7), 0.165)
IMPACT  = (clip(4.70, 6.68, .6, .9), 0.515)
CLICKS  = [(clip(6.90, 7.06, .03), .04), (clip(7.22, 7.33, .03), .03), (clip(7.76, 7.93, .03), .05)]
RISER   = (clip(8.10, 9.72, .1), 1.49)
SWEEP   = (clip(10.43, 11.50, .3), 0.26)
SPARKLE = (clip(11.98, 12.52, .1), 0.02)

sfx = np.zeros((N, 2))
def put(c, t_hit, g=1.0):
    a, off = c
    i = int((t_hit - off) * SR); s = 0
    if i < 0: s = -i; i = 0
    j = min(N, i + len(a) - s)
    if j > i: sfx[i:j] += a[s:s + j - i] * g

# ---- keep the original synthesized whooshes ----
def lp(x, cutoff):
    c = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    al = 1 - np.exp(-2 * np.pi * c / SR); y = np.zeros_like(x); s = 0.0
    for k in range(len(x)): s += al[k] * (x[k] - s); y[k] = s
    return y
def whoosh(d=0.55, f0=300, f1=4000):
    return (np.zeros((10, 2)), 0.0)
def _old_whoosh(d=0.55, f0=300, f1=4000):
    n = int(d * SR); x = rng.standard_normal(n); f = np.geomspace(f0, f1, n)
    x = lp(x, f * 1.5) - lp(x, f * .5)
    t = np.linspace(0, 1, n); e = np.sin(np.pi * t ** 0.7) ** 2
    x = x * e / (np.abs(x).max() + 1e-9)
    pan = rng.uniform(-.4, .4)
    return (np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.2, 0.0)

V = lambda t: t + OFF
W5 = None
for t in (1.55, 4.95, 10.85, 13.0, 14.5, 17.0, 26.25, 29.0, 35.25):
    w = whoosh()
    if t == 4.95: W5 = w
    put(w, V(t) - .15, .55)

# --- client request: in these VIDEO time ranges, client SFX -> the 5 s whoosh (amount sounds kept) ---
RANGES = [(2, 5), (6, 10), (10, 16), (18, 19), (20, 23), (26, 30), (38, 40), (41, 48)]
REPLACED = []; LOG = []; IMPACTS = []
_put = put
def cput(c, t_hit, g=1.0, name='', amount=False):
    if not amount and any(a <= t_hit <= b for a, b in RANGES):
        REPLACED.append(t_hit)
        if name == 'impact': IMPACTS.append(t_hit)
        LOG.append(f'{t_hit:6.2f}s  {name:<22} -> whoosh')
    else:
        _put(c, t_hit, g); LOG.append(f'{t_hit:6.2f}s  {name:<22} garde')
for t in (18.12, 20.17, 22.37, 24.42, 21.85):
    put(whoosh(.4, 600, 6000), V(t) - .1, .35)
put(whoosh(.35, 1500, 300), V(21.98), .35)

# ---- replaced effects (client's SFX) ----
ci = 0
def clk(t, g=.6):
    global ci; cput(CLICKS[ci % 3], t, g, 'clic'); ci += 1
for t in (1.72, 2.46, 3.2, 4.02, 7.62, 8.32, 9.22, 11.25, 12.45, 16.75): clk(V(t) + .06)
for t in (17.5, 26.45, 29.55): cput(SWEEP, V(t) + .1, .55, 'balayage')
cput(SWEEP, V(30.0) + .1, .3, 'balayage')
for t in (15.32, 16.6): cput(CLICKS[0], V(t) + .05, .9, 'clic interrupteur')
cput(IMPACT, 0.55, .8, 'impact')
for t in (5.36, 9.88, 17.45, 29.5): cput(IMPACT, V(t), .75, 'impact')
for t in (5.36, 17.45, 29.5): cput(RISER, V(t) - .02, .35, 'montee')
for a, b in ((18.3, 18.95), (20.35, 20.95), (22.75, 23.35), (24.6, 25.2)):
    c = TICKS[0][:int((b - a) * SR)].copy(); n = int(.05 * SR); c[-n:] *= np.linspace(1, 0, n)[:, None]
    cput((c, 0), V(a), .5, 'compteur montant', True); cput(DING, V(b), .45, 'ding montant', True)
for t in (30.38, 31.44, 32.1, 32.8, 33.56, 34.24): clk(V(t) + .05, .5)
cput(SPARKLE, V(34.6), .5, 'scintillement')

# ---- FINALE (Nolan) ----
RV = V(39.6); PM = V(42.4); FL = V(43.8)
beat = 60 / 107.666
# accelerating clock ticks (quarter -> eighth -> sixteenth), Dunkirk style
tt = V(35.4); k = 0
while tt < RV - .12:
    rem = RV - tt
    step = beat if rem > 2.3 else (beat / 2 if rem > 1.0 else beat / 4)
    cput(TICK1, tt, .55 + .35 * (1 - rem / 4.2), 'tic-tac'); tt += step
# camera passes through the panels -> whooshes
def f(u): return .5 * u + .5 * u ** 4.2
for z in (-1200, -2700):
    target = (700 - z) / 5730; lo, hi = 0, 1
    for _ in range(40):
        m = (lo + hi) / 2
        if f(m) < target: lo = m
        else: hi = m
    put(whoosh(.6, 200, 3000), V(35.3 + lo * 4.3) - .3, .7)
cput(RISER, RV - .05, .8, 'montee')
cput(IMPACT, RV, 1.0, 'impact'); cput(DING, RV + .02, .5, 'ding')
cput(SWEEP, V(40.15) + .1, .45, 'balayage phares')
cput(SPARKLE, V(40.7), .35, 'scintillement')
cput(SWEEP, PM + .2, .6, 'balayage'); cput(SPARKLE, PM, .55, 'scintillement'); cput(SPARKLE, PM + .45, .45, 'scintillement')
put(whoosh(1.1, 150, 5000), PM + .1, .6)
cput(RISER, FL - .02, .6, 'montee')
cput(IMPACT, FL, .85, 'impact'); cput(DING, FL + .02, .7, 'ding')
cput(SPARKLE, V(44.4), .5, 'scintillement')
cput(SWEEP, V(45.1) + .1, .4, 'balayage')
REPLACED.sort(); merged = []
for t in REPLACED:
    if not merged or t - merged[-1] > .35: merged.append(t)
for t in IMPACTS:
    if all(abs(t - m) > .12 for m in merged): merged.append(t)
merged.sort()

pass  # replaced by client whooshes below
print('\n'.join(sorted(LOG))); print('whooshes ajoutes:', [round(x, 2) for x in merged])

def wload(i, a=0, b=None):
    w = load(f'wh/w{i}.wav')[int(a * SR):(None if b is None else int(b * SR))].copy()
    n = int(.08 * SR); w[-n:] *= np.linspace(1, 0, n)[:, None]
    m = w.mean(1); h = int(.025 * SR)
    env = np.array([np.sqrt((m[k:k + h] ** 2).mean()) for k in range(0, len(m) - h, h)])
    pk = env.argmax() * .025 + .0125
    return w / (env.max() + 1e-9) * 0.25, pk      # same loudness at the peak for every file
WH = {1: wload(1), 2: wload(2), 3: wload(3, 0, 2.2), 4: wload(4, 0, 2.4), 5: wload(5)}
CUES = []
def wh(i, t_peak, g, why):
    a, pk = WH[i]; _put((a, pk), t_peak, g); CUES.append((t_peak, i, g, why))
# --- body of the video ---
wh(2, 2.00, .55, 'logo sort de l ecran')
for t, n in ((2.08, 'Business'), (2.82, 'Mariage'), (3.56, 'Ceremonie'), (4.38, 'Voyage en famille')): wh(1, t, .55, 'pastille ' + n)
wh(4, 5.55, .85, 'carre orange plein ecran')
for t, n in ((7.98, 'Espace'), (8.68, 'Confort'), (9.58, 'Puissance')): wh(1, t, .5, 'pastille ' + n)
wh(3, 10.18, .8, 'badge 4x4')
wh(2, 11.20, .5, 'flash vers la route')
wh(1, 11.61, .45, 'repere Abidjan'); wh(1, 12.81, .45, 'repere Interieur du pays')
wh(2, 13.60, .6, 'photo dans le sable')
wh(1, 14.90, .5, 'flash vers l interrupteur'); wh(1, 15.67, .45, 'interrupteur Sans chauffeur')
wh(4, 17.55, .85, 'cercle noir plein ecran')
for t, n in ((18.65, 'Avec chauffeur'), (20.70, 'Sans chauffeur'), (22.90, 'Avec chauffeur'), (24.95, 'Sans chauffeur')): wh(2, t, .5, 'carte prix ' + n)
wh(1, 22.25, .5, 'cartes sortent + bandeau HORS ABIDJAN')
wh(2, 26.60, .55, 'flash vers le logo'); wh(1, 26.95, .45, 'carte logo')
wh(4, 29.55, .85, 'cercle orange plein ecran'); wh(1, 29.95, .45, 'pastille Contactez-nous')
# --- finale ---
wh(3, 35.65, .9, 'entree dans le final (bandes cinema)')
def camF(u):
    if u < .30: return .42 * (1 - (1 - u / .30) ** 3)
    if u < .72: return .42 + .08 * (u - .30) / .42
    return .50 + .50 * ((u - .72) / .28) ** 2.6
for z in (-1200, -2700):
    target = 700 - z; lo, hi = 0, 1
    for _ in range(50):
        m_ = (lo + hi) / 2
        if -800 + 6530 * camF(m_) < target: lo = m_
        else: hi = m_
    wh(2, V(35.3 + lo * 4.3), .75 if z == -1200 else .45, f'camera traverse une image (z={z})')
wh(5, V(39.45), .9, 'acceleration finale du travelling')
wh(3, V(39.6), 1.0, 'REVELATION du Pajero')
wh(2, V(40.8), .4, 'reflet de lumiere sur la carrosserie')
wh(5, V(42.85), .85, 'desintegration en particules (tourbillon)')
wh(3, V(43.8), .95, 'les particules forment le logo')
wh(1, V(44.4), .4, 'reflet sur le logo'); wh(1, V(45.1) + .1, .5, 'apparition du numero')
print('--- whooshes ---'); [print(f'{t:6.2f}s  w{i}  {why}') for t, i, g, why in sorted(CUES)]
save('sfx_v4.wav', sfx)

# ---- MUSIC: client track, drop aligned on the reveal ----
M = load('music_src.wav')
moff = 44.91 - RV
m = M[int(moff * SR):int(moff * SR) + N].copy()
if len(m) < N: m = np.vstack([m, np.zeros((N - len(m), 2))])
t = np.arange(N) / SR
# tension: progressive low-pass during the travelling, short silence before the drop
a0, a1 = int(V(35.2) * SR), int(RV * SR)
seg = m[a0:a1]; u = np.linspace(0, 1, len(seg))
cut = 16000 * (350 / 16000) ** (u ** 0.8)
for ch in range(2): seg[:, ch] = lp(lp(seg[:, ch], cut), cut)
seg *= (1 - .35 * u)[:, None]
m[a0:a1] = seg
gap0, gap1 = int((RV - .16) * SR), int((RV - .01) * SR)
m[gap0:gap1] *= np.linspace(1, 0, gap1 - gap0)[:, None] ** 3
g = np.clip(t / 1.2, 0, 1) * np.clip((DUR - t) / 1.4, 0, 1)
m *= g[:, None]
pass
print('ok', moff)
