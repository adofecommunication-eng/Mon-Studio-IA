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
    n = int(d * SR); x = rng.standard_normal(n); f = np.geomspace(f0, f1, n)
    x = lp(x, f * 1.5) - lp(x, f * .5)
    t = np.linspace(0, 1, n); e = np.sin(np.pi * t ** 0.7) ** 2
    x = x * e / (np.abs(x).max() + 1e-9)
    pan = rng.uniform(-.4, .4)
    return (np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.2, 0.0)

V = lambda t: t + OFF
for t in (1.55, 4.95, 10.85, 13.0, 14.5, 17.0, 26.25, 29.0, 35.25):
    put(whoosh(), V(t) - .15, .55)
for t in (18.12, 20.17, 22.37, 24.42, 21.85):
    put(whoosh(.4, 600, 6000), V(t) - .1, .35)
put(whoosh(.35, 1500, 300), V(21.98), .35)

# ---- replaced effects (client's SFX) ----
ci = 0
def clk(t, g=.6):
    global ci; put(CLICKS[ci % 3], t, g); ci += 1
for t in (1.72, 2.46, 3.2, 4.02, 7.62, 8.32, 9.22, 11.25, 12.45, 16.75): clk(V(t) + .06)
for t in (17.5, 26.45, 29.55): put(SWEEP, V(t) + .1, .55)
put(SWEEP, V(30.0) + .1, .3)
for t in (15.32, 16.6): put(CLICKS[0], V(t) + .05, .9)
put(IMPACT, 0.55, .8)
for t in (5.36, 9.88, 17.45, 29.5): put(IMPACT, V(t), .75)
for t in (5.36, 17.45, 29.5): put(RISER, V(t) - .02, .35)
for a, b in ((18.3, 18.95), (20.35, 20.95), (22.75, 23.35), (24.6, 25.2)):
    c = TICKS[0][:int((b - a) * SR)].copy(); n = int(.05 * SR); c[-n:] *= np.linspace(1, 0, n)[:, None]
    put((c, 0), V(a), .5); put(DING, V(b), .45)
for t in (30.38, 31.44, 32.1, 32.8, 33.56, 34.24): clk(V(t) + .05, .5)
put(SPARKLE, V(34.6), .5)

# ---- FINALE (Nolan) ----
RV = V(39.6); PM = V(42.4); FL = V(43.8)
beat = 60 / 107.666
# accelerating clock ticks (quarter -> eighth -> sixteenth), Dunkirk style
tt = V(35.4); k = 0
while tt < RV - .12:
    rem = RV - tt
    step = beat if rem > 2.3 else (beat / 2 if rem > 1.0 else beat / 4)
    put(TICK1, tt, .55 + .35 * (1 - rem / 4.2)); tt += step
# camera passes through the panels -> whooshes
def f(u): return .5 * u + .5 * u ** 4.2
for z in (-1200, -2700, -4100):
    target = (700 - z) / 5730; lo, hi = 0, 1
    for _ in range(40):
        m = (lo + hi) / 2
        if f(m) < target: lo = m
        else: hi = m
    put(whoosh(.6, 200, 3000), V(35.3 + lo * 4.3) - .3, .7)
put(RISER, RV - .05, .8)                 # big riser into the reveal
put(IMPACT, RV, 1.0); put(DING, RV + .02, .5)  # reveal hit
put(SWEEP, V(40.15) + .1, .45)           # headlights on
put(SPARKLE, V(40.7), .35)               # light sweep
put(SWEEP, PM + .2, .6); put(SPARKLE, PM, .55); put(SPARKLE, PM + .45, .45)  # disintegration
put(whoosh(1.1, 150, 5000), PM + .1, .6)
put(RISER, FL - .02, .6)
put(IMPACT, FL, .85); put(DING, FL + .02, .7)   # logo forms
put(SPARKLE, V(44.4), .5)                # shine on logo
put(SWEEP, V(45.1) + .1, .4)             # number
save('sfx_new.wav', sfx)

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
save('music_new.wav', m)
print('ok', moff)
