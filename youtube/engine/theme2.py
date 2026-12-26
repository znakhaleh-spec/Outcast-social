"""theme.py <out.wav>: second original dreamcore theme: faster, warmer, bouncy, full from the first bar (about 63 s, stereo). Own chords and tune, every sound made by this script."""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; rng = np.random.default_rng(94); bpm = 94.; B = 60 / bpm; BARS = 24; D = BARS * 4 * B + 2; N = int(D * SR)
tt = lambda d: np.arange(int(d * SR)) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
flt = lambda x, k, f, o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
bus = {k: np.zeros((N, 2)) for k in ('pad', 'keys', 'lead', 'bass', 'drum')}
def add(b, x, t, g, pan=0):
    i = int(t * SR); n = min(len(x), N - i)
    if n > 0: bus[b][i:i + n] += x[:n, None] * g * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)])
def pad(m, d, det):
    t = tt(d); p = hz(m) * det * t + .0012 * hz(m) * np.sin(2 * np.pi * .7 * t); x = sum(np.sin(2 * np.pi * k * p) / k ** 1.6 for k in range(1, 9))
    return x * np.minimum(1, t / .5) * np.clip((d - t) / .7, 0, 1)
def ep(m, d):
    t = tt(d); f = hz(m); return np.sin(2 * np.pi * f * t + 1.3 * np.exp(-t * 6) * np.sin(4 * np.pi * f * t)) * np.exp(-t * 1.7) * np.minimum(1, t / .006) * np.clip((d - t) / .1, 0, 1)
def bell(m, d):
    t = tt(d); f = hz(m); v = .012 * np.sin(2 * np.pi * 5 * t) * np.minimum(1, t / .35) * f / 5; return (np.sin(2 * np.pi * f * t + v) + .3 * np.sin(4 * np.pi * f * t + 2 * v) * np.exp(-t * 3) + .12 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 9)) * np.minimum(1, t / .012) * np.exp(-t * 1.3) * np.clip((d - t) / .15, 0, 1)
def bass(m, d): t = tt(d); f = hz(m); return np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t))) * np.minimum(1, t / .012) * np.exp(-t * .9) * np.clip((d - t) / .06, 0, 1)
kick = (lambda t: np.sin(2 * np.pi * (46 * t + 9 * (1 - np.exp(-t * 26)) / 2.6)) * np.exp(-t * 11))(tt(.35))
snare = flt(rng.standard_normal(int(.22 * SR)), 'band', [500, 4200]) * np.exp(-tt(.22) * 21) + .5 * np.sin(2 * np.pi * 185 * tt(.22)) * np.exp(-tt(.22) * 28)
hat = flt(rng.standard_normal(int(.06 * SR)), 'high', 6500) * np.exp(-tt(.06) * 75)
# own chords (E major) and own tune: bouncy off-beat synth, call and answer
CH = [(40, (59, 63, 66, 68)), (44, (59, 63, 66, 71)), (37, (59, 63, 64, 68)), (45, (59, 61, 64, 68)), (42, (57, 61, 64, 68)), (47, (57, 59, 63, 66)), (40, (59, 63, 66, 71)), (45, (57, 61, 64, 71))]
A = [[(0, 71, .5), (.75, 75, .5), (1.5, 78, 1), (3, 76, .75)], [(.5, 75, .5), (1, 71, 1.25), (3, 73, .5), (3.5, 75, .5)], [(0, 76, 1), (1.5, 80, .5), (2.25, 78, 1.5)], [(.5, 76, .5), (1.25, 73, 1), (2.5, 71, 1.25)], [(0, 73, .5), (.75, 76, .5), (1.5, 80, 1), (3, 78, .75)], [(.5, 75, .5), (1.25, 78, .5), (2, 83, 1.5)], [(0, 80, .75), (1, 78, .5), (1.75, 75, 1.5)], [(.5, 73, .5), (1, 76, .5), (1.75, 71, 2)]]
def syn(m, d):  # wobbly old synth, soft square
    t = tt(d); f = hz(m); p = 2 * np.pi * (f * t + .004 * f * np.sin(2 * np.pi * 5.2 * t) / 5.2 * np.minimum(1, t / .2)); x = sum(np.sin(k * p) / k ** 1.5 * np.exp(-t * k * .8) for k in (1, 3, 5, 7)); return x * np.minimum(1, t / .015) * np.exp(-t * .8) * np.clip((d - t) / .12, 0, 1)
for b in range(BARS):
    r, ch = CH[b % 8]; T = b * 4 * B; full = b < 23 and b not in (15,)
    for i, m in enumerate(ch): add('pad', pad(m, 4 * B + .6, 1.003), T, .09, -.6); add('pad', pad(m, 4 * B + .6, .997), T, .09, .6)
    for q in range(4):  # chords bounce on the off-beat
        for m in ch: add('keys', ep(m + 12, .5 * B), T + (q + .54) * B, .1, .3)
        add('keys', ep(ch[(0, 2, 1, 3)[q]] + 12, .9 * B), T + q * B, .1, -.35)
    if b >= 0:
        for at, d in ((0, .8), (1, .4), (1.54, .5), (2.5, .5), (3, .8)): add('bass', bass(r, d * B), T + at * B, .5)
    if full:
        for at in (0, 2.56) if b % 2 else (0, 1.56, 2.5): add('drum', kick, T + at * B, .75)
        for at in (1, 3): add('drum', snare, T + (at + .02) * B, .34)
        for q in range(8): add('drum', hat, T + (q / 2 + (.07 if q % 2 else 0)) * B, .1 if q % 2 else .06, .3)
    if b not in (12, 13):
        for at, m, d in A[b % 8]: (add('lead', syn(m, d * B * 1.2), T + at * B, .2, -.1), add('lead', bell(m + 12, d * B), T + at * B, .05, .2))
def echo(x, t, g, n=4):
    y = x.copy(); s = int(t * SR)
    for k in range(1, n): y[s * k:] += x[:-s * k][:, ::-1 if k % 2 else 1] * g ** k
    return y
bus['lead'] = echo(bus['lead'], .75 * B, .42); bus['keys'] = echo(bus['keys'], .75 * B, .3)
ir = rng.standard_normal((int(2.6 * SR), 2)) * np.exp(-tt(2.6) / .62)[:, None]; ir = sosfilt(butter(1, 3800, 'low', fs=SR, output='sos'), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
wet = bus['pad'] * .5 + bus['keys'] * .5 + bus['lead'] * .6 + bus['drum'] * .06
bus['pad'] = sosfilt(butter(1, 260, 'high', fs=SR, output='sos'), bus['pad'], axis=0)
MIX = dict(pad=.8, keys=1.35, lead=1.35, bass=.5, drum=1.25); bus = {k: v * MIX[k] for k, v in bus.items()}
x = sum(bus.values()) + .5 * np.stack([fftconvolve(wet[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
t = np.arange(N) / SR; warp = t + .0011 * np.sin(2 * np.pi * .55 * t) + .00012 * np.sin(2 * np.pi * 6.3 * t); x = np.stack([np.interp(warp, t, x[:, c]) for c in (0, 1)], 1)  # old-tape wobble
x = sosfilt(butter(2, [45, 11000], 'band', fs=SR, output='sos'), x, axis=0); hiss = sosfilt(butter(1, [900, 6000], 'band', fs=SR, output='sos'), rng.standard_normal((N, 2)), axis=0) * .0018
x = x + 1.3 * sosfilt(butter(1, 1800, 'high', fs=SR, output='sos'), x, axis=0)  # air
x = np.tanh(x / np.abs(x).max() * 1.5) * .85 + hiss; x *= (np.minimum(1, t / .4) * np.clip((D - t) / 2.2, 0, 1))[:, None]
wavfile.write(sys.argv[1], SR, (np.clip(x, -1, 1) * 32000).astype(np.int16)); print(round(D, 1), 's')
