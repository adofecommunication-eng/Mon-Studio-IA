import numpy as np, wave, subprocess
SR = 48000; DUR = 15.0; N = int(SR * DUR)
def load(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32768
def save(p, a, norm=True):
    if norm: a = a / (np.abs(a).max() + 1e-9) * 0.89
    w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def fade(a, ms=12):
    n = int(ms / 1000 * SR); a = a.copy(); a[:n] *= np.linspace(0, 1, n)[:, None]; a[-n:] *= np.linspace(1, 0, n)[:, None]; return a
def place(dst, src, t):
    i = int(t * SR); j = min(len(dst), i + len(src)); dst[i:j] += src[:j - i]

# same segments as render15.js : (start in short video, start in source, end in source)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'audio_vo.mp3', '-ar', '48000', '-ac', '2', 'vo48.wav'], check=True)
VO = load('vo48.wav')
vo = np.zeros((N, 2))
for tn, a, b in ((0.20, 5.24, 10.88), (5.84, 14.79, 17.40), (8.45, 29.48, 34.92)):
    place(vo, fade(VO[int(a * SR):int(b * SR)]), tn)
save('vo15.wav', vo, norm=False)

# sound effects : the v4 effects stem, cut on the same segments as the picture (Told = tn + k)
SFX = load('sfx_v4.wav')
sfx = np.zeros((N, 2))
for tn0, tn1, k in ((0, 5.84, 5.34), (5.84, 8.45, 9.25), (8.45, 13.9, 21.33)):
    seg = SFX[int((tn0 + k) * SR):int((tn1 + k) * SR)]
    place(sfx, fade(seg, 15), tn0)
# client whooshes on the new cuts + end card
def wload(i, a=0, b=None):
    w = load(f'wh/w{i}.wav')[int(a * SR):(None if b is None else int(b * SR))].copy()
    n = int(.08 * SR); w[-n:] *= np.linspace(1, 0, n)[:, None]
    m = w.mean(1); h = int(.025 * SR)
    env = np.array([np.sqrt((m[q:q + h] ** 2).mean()) for q in range(0, len(m) - h, h)])
    return w / (env.max() + 1e-9) * 0.25, env.argmax() * .025 + .0125
SCALE = np.abs(SFX).max()  # stem was peak-normalised: bring new whooshes to the same scale as in v4
def wh(i, t, g, a=0, b=None):
    w, pk = wload(i, a, b); place(sfx, w * g / 0.89 * 0 + w * g, t - pk)
wh(1, 5.88, .5)              # cut -> toggle scene
wh(4, 8.40, .85, 0, 2.4)     # cut -> contact scene (orange)
wh(3, 13.93, 1.0, 0, 2.2)    # cut -> particles forming the logo
wh(1, 14.62, .5)             # phone number pill
save('sfx15.wav', sfx)

# music : client track from its full-energy downbeat (44.91 s), fade out at the end
M = load('music_src.wav')
m = M[int(44.91 * SR):int(44.91 * SR) + N].copy()
t = np.arange(N) / SR
m *= (np.clip(t / .15, 0, 1) * np.clip((DUR - t) / .6, 0, 1))[:, None]
save('music15.wav', m)
print('ok')
