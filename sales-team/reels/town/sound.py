"""Original "in this town" story: voice (public domain Piper voice), breaths, effects and an optional dreamy backing track.
usage: sound.py <work dir>  -> timeline.json, voice.wav (no music), music.wav (with music)"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from scipy.io import wavfile
from piper import PiperVoice, SynthesisConfig
W = sys.argv[1]; SR = 48000; B = 60 / 88; rng = np.random.default_rng(4)
S = [  # key, words, pause after; or H = breaths (n)
 ('a1', "In this town, everybody goes to sleep at nine o'clock.", .22), ('a2', "Except me.", .5),
 ('b1', "The baker sleeps.", .12), ('b2', "The mayor sleeps.", .12), ('b3', "Even the street lights go to sleep.", .35),
 ('c1', "But every night, I go up the hill, and I jump.", .1), ('H1', 3, .15),
 ('d1', "My friend Omar said, why are you jumping?", .18), ('d2', "I said, because one day, I am going to touch the moon.", .4), ('d3', "He laughed.", .15), ('d4', "And then he went to sleep.", .35),
 ('e1', "Night one.", .05), ('H2', 1, 0), ('e2', "I touched a leaf.", .25), ('f1', "Night one hundred.", .05), ('H3', 1, 0), ('f2', "I touched the clock tower.", .25),
 ('g1', "Night three hundred.", .05), ('H4', 2, 0), ('g2', "I touched a cloud.", .15), ('g3', "It was wet.", .5),
 ('h1', "Then one night, the moon got stuck.", .45), ('i1', "The morning did not come.", .15), ('i2', "The baker panicked.", .1), ('i3', "The mayor panicked.", .1), ('i4', "Everybody was awake, in the dark.", .3),
 ('j1', "And the mayor said, who can reach the moon?", .6), ('k1', "It got very quiet.", .4), ('k2', "And everybody looked at me.", .45), ('H5', 5, .1),
 ('l1', "I gave it a little push.", 1.5), ('m1', "Omar said, how did you do that?", .2), ('m2', "I said, I was practicing, while you were sleeping.", .5),
 ('n1', "Now, in this town, nobody goes to sleep at nine o'clock.", .15), ('n2', "Everybody goes up the hill to jump.", .1), ('H6', 5, .2), ('o1', "Except me.", .5), ('o2', "I'm tired.", 1.6)]
def flt(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
v = PiperVoice.load(W + '/v/bryce.onnx'); P = 1.13          # a little higher, so the storyteller sounds younger
def say(s):
    a = np.concatenate([c.audio_float_array for c in v.synthesize(s, SynthesisConfig(length_scale=.86, noise_scale=.6, noise_w_scale=.7))])
    n = v.config.sample_rate; a = resample_poly(a, SR, int(n * P)); e = np.abs(a) > .012; i = np.flatnonzero(e); a = a[max(0, i[0] - 900):i[-1] + 3000]
    return flt(a, 'high', 90) / np.abs(a).max() * .8
def huss(g=1, s=0):                                           # a breath: h, uh, sss
    n = int(.34 * SR); t = np.arange(n) / SR; z = rng.standard_normal(n); f = 2 ** (s / 12)
    uh = sum(flt(z, 'band', [q * f * .85, q * f * 1.18]) * a for q, a in ((700, 1.5), (1250, 1), (2600, .5)))
    e = np.minimum(1, t / .012) * np.exp(-np.maximum(0, t - .07) / .035); ss = flt(z, 'band', [4800, 10500]) * np.clip((t - .1) / .03, 0, 1) * np.exp(-np.maximum(0, t - .15) / .055)
    ph = 2 * np.pi * np.cumsum(150 * f * (1 - .25 * t / .34)) / SR; vo = flt(np.sign(np.sin(ph)) * .5, 'band', [450, 1500]) * e * .35
    x = uh * e * .9 + ss * .55 + vo; return x / np.abs(x).max() * .62 * g
def soft(f, d, a=.01): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * t) * np.minimum(1, t / a) * np.exp(-t / (d * .3))
def thud(): t = np.arange(int(.22 * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(50 + 70 * np.exp(-t / .02)) / SR) * np.exp(-t / .05) * .5
T = .15; ev = []; hops = []; clips = []
for k, w, gap in S:
    if k[0] == 'H':
        T = np.ceil(T / B) * B; t0 = T
        for i in range(w): hops.append(dict(t=round(T, 4), k=k, i=i, n=w)); T += B
        ev.append(dict(k=k, t0=round(t0, 4), t1=round(T, 4), n=w)); T += gap
    else:
        a = say(w); ev.append(dict(k=k, s=w, t0=round(T, 4), t1=round(T + len(a) / SR, 4))); clips.append((T, a)); T += len(a) / SR + gap
D = T; json.dump(dict(dur=D, beat=B, ev=ev, hops=hops), open(W + '/timeline.json', 'w'), indent=0); at = {e['k']: e for e in ev}
N = int((D + .5) * SR); voc = np.zeros(N); fx = np.zeros(N); mus = np.zeros((N, 2))
def add(b, x, t, g=1): i = int(t * SR); n = max(0, min(len(x), len(b) - i)); b[i:i + n] += x[:n] * g
for t, a in clips: add(voc, a, t)
for h in hops:
    big = h['k'] == 'H5' and h['i'] == 4; add(voc, huss(1.0 if not big else 1.25, h['i'] * (.7 if h['k'] == 'H5' else .2)), h['t'], .95); add(fx, thud(), h['t'], .55)
    if h['k'] == 'H6':
        for j in range(4): add(fx, huss(.35, rng.uniform(-4, 5)), h['t'] + rng.uniform(0, .09))
def ding(t, ms, g=.16, st=.09):
    for i, m in enumerate(ms): add(fx, soft(440 * 2 ** ((m - 69) / 12), 1.6, .004), t + i * st, g)
ding(at['e2']['t0'] + .2, [79, 84]); ding(at['f2']['t0'] + .2, [79, 84, 88]); ding(at['g2']['t0'] + .2, [79, 84, 88, 91]); ding(at['l1']['t1'] + .15, [72, 76, 79, 84, 88, 91, 96], .2, .12)
for i in range(9): add(fx, soft(131, 2.2, .003) * .7 + .6 * soft(262, 2.2, .003), .1 + i * .3, .1)                                  # nine o'clock
add(fx, soft(70, .8, .004), at['h1']['t1'] - .45, .8)
# ---- optional music: a slow dreamy loop written for this story (88 BPM, D major) ----
def tone(m, d, k):
    t = np.arange(int(d * SR)) / SR; f = 440 * 2 ** ((m - 69) / 12) * (1 + .0035 * np.sin(2 * np.pi * .9 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    if k == 'pad': return (np.sin(p) + .5 * np.sin(2.005 * p) + .22 * np.sin(3.01 * p)) * np.minimum(1, t / .35) * np.minimum(1, (d - t) / .4)
    if k == 'key': return (np.sin(p + 1.1 * np.exp(-t / .2) * np.sin(2 * p)) + .25 * np.sin(4 * p) * np.exp(-t / .12)) * np.minimum(1, t / .006) * np.exp(-t / .75)
    return np.tanh(1.5 * np.sin(p)) * np.minimum(1, t / .02) * np.exp(-t / .9)
CH = [(38, (62, 66, 69, 73)), (35, (59, 62, 66, 69)), (43, (62, 67, 71, 74)), (45, (61, 64, 67, 71))]; MEL = [[81, 0, 78, 0, 76, 74, 0, 0], [78, 0, 76, 0, 74, 0, 69, 0], [74, 0, 76, 78, 0, 79, 0, 78], [76, 0, 73, 0, 76, 0, 0, 0]]
bar = 4 * B; hush = (at['j1']['t1'], at['H5']['t0'])          # music drops out when it gets very quiet
for b in range(int(D / bar) + 1):
    t = b * bar; r, c = CH[b % 4]
    for i, m in enumerate(c): x = tone(m, bar + .3, 'pad') * .05; p = .3 + .13 * i; add(mus[:, 0], x, t, 1 - p); add(mus[:, 1], x, t, p)
    for q in (0, 1.5, 2.5): x = tone(r, B * 1.2, 'b') * .2; add(mus[:, 0], x, t + q * B); add(mus[:, 1], x, t + q * B)
    for i, m in enumerate(MEL[b % 4]):
        if m and b >= 1: x = tone(m, 1.8, 'key') * .1; add(mus[:, 0], x, t + i * B / 2, .8); add(mus[:, 1], x, t + i * B / 2 + .011, 1)
    if b >= 2:
        for q in range(4):
            x = thud() * .5 if q % 2 == 0 else flt(rng.standard_normal(int(.13 * SR)), 'band', [900, 5000]) * np.exp(-np.arange(int(.13 * SR)) / SR / .03) * .1
            for ch in (0, 1): add(mus[:, ch], x, t + q * B)
        for q in range(8): x = flt(rng.standard_normal(int(.04 * SR)), 'high', 7000) * np.exp(-np.arange(int(.04 * SR)) / SR / .01) * .035; add(mus[:, q % 2], x, t + q * B / 2 + (.03 if q % 2 else 0))
tt = np.arange(N) / SR; g = np.clip(np.maximum((hush[0] - tt) / .25, (tt - hush[1]) / .02), 0, 1) * np.clip((D - .1 - tt) / 1.3, 0, 1)
mus = np.stack([flt(mus[:, i], 'low', 5200) for i in (0, 1)], 1) * g[:, None]
ir = rng.standard_normal((int(1.6 * SR), 2)) * np.exp(-np.arange(int(1.6 * SR)) / SR / .38)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
wet = lambda x: np.stack([fftconvolve(x, ir[:, i])[:N] for i in (0, 1)], 1)
env = np.convolve(np.abs(voc), np.ones(4800) / 4800, 'same'); duck = 1 - .45 * np.clip(env / .06, 0, 1)
base = np.stack([voc, voc], 1) + wet(voc) * .07 + np.stack([fx, fx], 1) + wet(fx) * .3
mm = (mus + np.stack([fftconvolve(mus[:, i], ir[:, i])[:N] for i in (0, 1)], 1) * .3)
for n, x in (('voice', base), ('music', base + mm * duck[:, None] * 1.0)):
    x = np.tanh(x * 1.15); wavfile.write(f'{W}/{n}.wav', SR, (np.clip(x[:int(D * SR)], -1, 1) * 32000).astype(np.int16))
print('dur', round(D, 2), *[f"{e['k']}:{e['t0']:.2f}-{e['t1']:.2f}" for e in ev])
