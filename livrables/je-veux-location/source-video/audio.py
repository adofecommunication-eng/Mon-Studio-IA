import numpy as np, wave, sys
SR = 48000
DUR = 38.7
OFF = 0.3
rng = np.random.default_rng(7)
N = int(SR * DUR)
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))

def put(buf, t, sig, gain=1.0, pan=0.0):
    i = int(t * SR)
    if sig.ndim == 1:
        l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
        sig = np.stack([sig * l * 1.41, sig * r * 1.41], 1)
    j = min(N, i + len(sig))
    if i < N: buf[i:j] += sig[:j - i] * gain

def env(n, a, d):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e[na:] = np.exp(-np.arange(n - na) / (d * SR)); return e

def lp(x, cutoff):  # one-pole lowpass, cutoff array or scalar
    c = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s += a[i] * (x[i] - s); y[i] = s
    return y

def bp_noise(n, f0, f1, q=0.25):
    x = rng.standard_normal(n)
    f = np.geomspace(f0, f1, n)
    return lp(x, f * (1 + q)) - lp(x, f * (1 - q))

# ---- SFX ----
def whoosh(d=0.55, f0=300, f1=4000):
    n = int(d * SR); x = bp_noise(n, f0, f1, .5)
    t = np.linspace(0, 1, n); e = np.sin(np.pi * t ** 0.7) ** 2
    return x * e / (np.abs(x).max() + 1e-9)

def pop(f=900, d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    fr = f * (1 + 1.2 * np.exp(-t * 60))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, .002, .035)
    return s

def click():
    n = int(.04 * SR); x = rng.standard_normal(n) * env(n, .0005, .004)
    return lp(x, 6000) * 1.5 + pop(2400, .04) * .5

def tick(f=3000):
    n = int(.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * env(n, .0005, .006)

def impact(d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    f = 38 + 90 * np.exp(-t * 14)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .45)
    nz = lp(rng.standard_normal(n), 1800) * env(n, .001, .08)
    return sub * 1.0 + nz * .5

def ding(f=1318.5):
    n = int(1.0 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) * a for k, a in ((1, 1), (2.01, .35), (3.02, .12)))
    return s * env(n, .002, .25)

def riser(d=0.9):
    n = int(d * SR); x = bp_noise(n, 400, 7000, .4)
    t = np.linspace(0, 1, n); return x / (np.abs(x).max() + 1e-9) * t ** 2.2

V = lambda t: t + OFF
for t in (1.55, 4.95, 10.85, 13.0, 14.5, 17.0, 26.25, 29.0, 35.25):
    put(sfx, V(t) - .15, whoosh(), .55, rng.uniform(-.4, .4))
for t in (18.12, 20.17, 22.37, 24.42, 21.85):
    put(sfx, V(t) - .1, whoosh(.4, 600, 6000), .35, .3)
put(sfx, V(21.98), whoosh(.35, 1500, 300), .35)
for i, t in enumerate((1.72, 2.46, 3.2, 4.02)):
    put(sfx, V(t), pop(700 + i * 120), .45, (-.5, .5, -.4, .4)[i])
for t, f in ((7.62, 800), (8.32, 950), (9.22, 1100), (11.25, 800), (12.45, 1000), (16.75, 900), (17.5, 700), (26.45, 600), (29.55, 900), (30.0, 1200)):
    put(sfx, V(t), pop(f), .4)
for t in (15.32, 16.6):
    put(sfx, V(t), click(), .7)
for t in (0.0, 5.36, 9.88, 17.45, 29.5, 35.5):
    put(sfx, V(t), impact(), .8)
for a, b in ((18.3, 18.95), (20.35, 20.95), (22.75, 23.35), (24.6, 25.2)):
    tt = a
    while tt < b:
        put(sfx, V(tt), tick(2600 + rng.uniform(-200, 200)), .25, rng.uniform(-.3, .3)); tt += 0.035
    put(sfx, V(b), ding(), .22)
for t in (30.38, 31.44, 32.1, 32.8, 33.56, 34.24):
    put(sfx, V(t), pop(1400, .08), .3)
put(sfx, V(34.6), ding(1760), .2)
put(sfx, V(28.1), riser(), .35)
put(sfx, V(4.4), riser(.6), .2)
put(sfx, V(16.8), riser(.6), .2)

# ---- MUSIC (original synthesized bed, 112 bpm) ----
BPM = 112; beat = 60 / BPM; bar = 4 * beat
def note(m): return 440 * 2 ** ((m - 69) / 12)
chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 60], [55, 59, 62, 67]]  # Am7 Fmaj7 C G
bass = [45, 41, 48, 43]
end_music = V(35.5)
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .12)
def hat():
    n = int(.06 * SR); x = rng.standard_normal(n); return (x - lp(x, 7000)) * env(n, .0005, .015)
def pad(freqs, d):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.12):
            ph = 2 * np.pi * f * (1 + det / 100) * t
            s += (2 * ((ph / (2 * np.pi)) % 1) - 1)
    s = lp(s, 1400) / len(freqs) / 2
    e = np.minimum(1, np.minimum(t / .25, (d - t) / .4).clip(0)); return s * e
def pluck(f, d=.25):
    n = int(d * SR); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * f * t)) * .5 + np.sin(2 * np.pi * f * 2 * t) * .3
    return lp(s, 2500) * env(n, .002, .07)

nbars = int(end_music / bar) + 1
for b in range(nbars):
    t0 = b * bar; c = b % 4
    put(music, t0, pad([note(m) for m in chords[c]], bar + .3), .5)
    # sub bass
    n = int(bar * SR); tt = np.arange(n) / SR
    put(music, t0, np.sin(2 * np.pi * note(bass[c] - 12) * tt) * np.minimum(1, (bar - tt) / .05).clip(0) * .9, .55)
    for k in range(4):
        tb = t0 + k * beat
        if tb > end_music: break
        if b >= 1: put(music, tb, kick(), .85)
        if b >= 1: put(music, tb + beat / 2, hat(), .35, .3)
        if b >= 2: put(music, tb + beat * .75, hat(), .18, -.3)
    # arpeggio
    if b >= 2:
        arp = chords[c] + [chords[c][1] + 12]
        for k in range(8):
            tb = t0 + k * beat / 2
            if tb > end_music: break
            put(music, tb, pluck(note(arp[k % 5] + 12)), .18, (-.5 if k % 2 else .5))
# music outro: final chord ring
put(music, end_music, pad([note(m) for m in chords[0]], 3.0), .6)
# fade music in, and ending
tt = np.arange(N) / SR
fade = np.clip(tt / 0.6, 0, 1) * np.clip((DUR - tt) / 1.2, 0, 1)
music *= fade[:, None]
for name, buf in (('music.wav', music), ('sfx.wav', sfx)):
    buf = buf / (np.abs(buf).max() + 1e-9) * 0.9
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((buf * 32767).astype(np.int16).tobytes()); w.close()
print('ok')
