import numpy as np, wave

SR = 44100
DUR = 70.5
N = int(SR * DUR)
rng = np.random.default_rng(3)

def write(path, x):
    x = np.clip(x, -1, 1)
    d = (x * 32767).astype(np.int16)
    if d.ndim == 1: d = np.stack([d, d], 1)
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()

def env(n, a, r):
    e = np.ones(n)
    na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e *= np.exp(-np.arange(n) / (r * SR))
    return e

def lp(x, cutoff):
    # one-pole lowpass
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    b = 1 - a
    for i in range(len(x)):
        acc = b * x[i] + a * acc; y[i] = acc
    return y

def lp_fast(x, cutoff):
    # FFT-domain lowpass (fast for long signals)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

def hp_fast(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (cutoff / np.maximum(f, 1)) ** 4)
    return np.fft.irfft(X, len(x))

# ---------------- SFX ----------------
def whoosh(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    # sweep band by mixing lowpassed versions
    sweep = np.sin(np.pi * t / d) ** 2
    lo = lp_fast(noise, 900); hi = hp_fast(noise, 2500)
    x = (lo * (1 - t / d) + hi * (t / d) * 0.6) * sweep
    return x / np.max(np.abs(x)) * 0.55

def pop(f0=900, d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    f = f0 * np.exp(-t * 18) + f0 * 0.5
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.002, 0.035) * 0.6

def thump(d=0.35):
    n = int(d * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 12) + 45
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.002, 0.11) * 0.9

def impact():
    th = thump(0.6)
    n = len(th); noise = lp_fast(rng.standard_normal(n), 3000) * env(n, 0.001, 0.06) * 0.5
    return th + noise

def ding(f=1320, d=1.2):
    n = int(d * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 1), (2.01, .35), (3.03, .15), (4.2, .07)])
    return x * env(n, 0.003, 0.35) * 0.32

def tick():
    n = int(0.03 * SR)
    return hp_fast(rng.standard_normal(n), 3000) * env(n, 0.0005, 0.006) * 0.35

def boing():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 300 + 180 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 6)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.12) * 0.4

sfx = np.zeros(N)
def at(tm, s, g=1.0):
    i = int(tm * SR); j = min(N, i + len(s))
    sfx[i:j] += s[: j - i] * g

S2, S3, S4, S5, S6 = 7.0, 14.6, 28.4, 45.3, 57.7
# S1
at(0.02, whoosh(0.4)); at(0.45, thump()); at(0.25, pop(700)); at(1.3, pop(1100)); at(1.32, ding(1760, .6), .5)
at(3.85, whoosh(0.35)); at(4.12, impact(), .8); at(4.25, pop(800)); at(5.0, impact(), .9)
# S2
at(S2 - 0.15, whoosh(0.35)); at(S2 + 0.4, pop(650)); at(S2 + 4.6, pop(900)); at(S2 + 5.3, ding(1568))
for i in range(5): at(S2 + 0.5 + i * 0.45, pop(400 + i * 60, 0.08), 0.4)
# S3
at(S3 - 0.15, whoosh(0.35)); at(S3 + 0.05, pop(800))
for k in range(18): at(S3 + 0.85 + k * 0.1, tick(), 0.6)
at(S3 + 2.6, ding(1760, .5), .5)
at(S3 + 3.45, whoosh(0.35)); at(S3 + 3.8, pop(600)); at(S3 + 4.1, thump(), .5); at(S3 + 5.0, pop(1000))
at(S3 + 6.5, pop(700)); at(S3 + 6.95, ding(1320)); at(S3 + 8.4, pop(900)); at(S3 + 8.7, whoosh(0.6), .7); at(S3 + 11.2, pop(1000))
# S4
at(S4 - 0.15, whoosh(0.35))
for i in range(4): at(S4 + 0.4 + i * 0.6, boing(), .8)
at(S4 + 7.25, whoosh(0.3)); at(S4 + 7.6, pop(800))
for k in range(56): at(S4 + 8.4 + k * 0.05, tick(), 0.5)
at(S4 + 11.2, ding(1760, .8), .6); at(S4 + 11.8, impact(), .7); at(S4 + 11.85, ding(1320, 1.5))
at(S4 + 13.65, whoosh(0.35)); [at(S4 + 13.85 + i * 0.12, pop(500 + i * 120, .09), .5) for i in range(5)]; at(S4 + 14.8, ding(1568))
# S5
at(S5 - 0.15, whoosh(0.35)); at(S5 + 0.3, thump(), .6); at(S5 + 2.6, pop(900)); at(S5 + 3.0, ding(1568)); at(S5 + 3.3, thump(), .7)
at(S5 + 3.6, pop(700)); at(S5 + 6.4, whoosh(0.3)); at(S5 + 9.5, impact(), .8)
# S6
at(S6 + 0.0, pop(700)); at(S6 + 2.3, pop(900)); at(S6 + 3.85, whoosh(0.35)); at(S6 + 5.4, pop(800)); at(S6 + 6.8, impact(), .8)
at(S6 + 9.45, whoosh(0.4)); at(S6 + 9.65, pop(700)); at(S6 + 10.1, pop(1000)); at(S6 + 10.3, ding(1760, 1.4), .7)
write("sfx.wav", sfx * 0.9)

# ---------------- MUSIC (procedural, original) ----------------
BPM = 104; beat = 60 / BPM; bar = beat * 4
t = np.arange(N) / SR
music = np.zeros(N)
def note(f): return 440 * 2 ** ((f - 69) / 12)
prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
bass_r = [45, 41, 36, 43]
# pad
pad = np.zeros(N)
nbars = int(DUR / bar) + 1
for b in range(nbars):
    ch = prog[b % 4]; s = int(b * bar * SR); e = min(N, int((b + 1) * bar * SR))
    if s >= N: break
    tt = np.arange(e - s) / SR
    seg_ = sum(np.sin(2 * np.pi * note(m) * tt + 0.3 * np.sin(2 * np.pi * 0.5 * tt)) + 0.4 * np.sin(2 * np.pi * note(m + 12) * tt * 1.002) for m in ch)
    a = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
    pad[s:e] += seg_ * a
pad = lp_fast(pad, 1800) * 0.05
# pluck arpeggio (8ths)
arp = np.zeros(N)
for k in range(int(DUR / (beat / 2))):
    b = int(k * (beat / 2) / bar); ch = prog[b % 4]
    m = (ch + [ch[1] + 12])[[0, 1, 2, 3, 2, 1, 3, 2][k % 8]] + 12
    s = int(k * beat / 2 * SR); n = int(0.4 * SR)
    if s + n > N: break
    tt = np.arange(n) / SR
    arp[s:s + n] += (np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(2 * np.pi * note(m) * 2 * tt)) * np.exp(-tt * 9)
arp = lp_fast(arp, 3500) * 0.07
# bass
bass = np.zeros(N)
for k in range(int(DUR / (beat / 2))):
    b = int(k * (beat / 2) / bar)
    if k % 8 in (1, 5): continue
    f = note(bass_r[b % 4]); s = int(k * beat / 2 * SR); n = int(beat / 2 * SR * 0.9)
    if s + n > N: break
    tt = np.arange(n) / SR
    bass[s:s + n] += np.sin(2 * np.pi * f * tt) * np.minimum(1, tt / 0.01) * np.exp(-tt * 3)
bass *= 0.16
# drums
drums = np.zeros(N)
kick = thump(0.3) * 0.5
hat_n = int(0.05 * SR)
for k in range(int(DUR / (beat / 2))):
    s = int(k * beat / 2 * SR)
    if s >= N: break
    if k % 2 == 0:
        j = min(N, s + len(kick)); drums[s:j] += kick[: j - s]
    h = hp_fast(rng.standard_normal(hat_n), 7000) * env(hat_n, 0.0005, 0.012) * (0.12 if k % 2 else 0.07)
    j = min(N, s + hat_n); drums[s:j] += h[: j - s]
    if k % 8 == 4:  # clap on 3
        cn = int(0.15 * SR); cl = lp_fast(hp_fast(rng.standard_normal(cn), 1200), 5000) * env(cn, 0.001, 0.04) * 0.18
        j = min(N, s + cn); drums[s:j] += cl[: j - s]
# arrangement: intro lighter, drums from bar 2
intro = np.clip((t - bar * 1) / 0.5, 0, 1)
music = pad + arp + bass * np.clip((t - 2.0) / 1, 0, 1) + drums * intro
# fades
music *= np.clip(t / 0.8, 0, 1) * np.clip((DUR - t) / 2.0, 0, 1)
music /= np.max(np.abs(music)) + 1e-9
write("music.wav", music * 0.8)
print("done")
