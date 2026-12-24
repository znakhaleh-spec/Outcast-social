"""voice.py <story.json> <work dir> -> timeline.json (shots, captions, mouth) and mix.wav (voice, original music, effects)."""
import sys, json, re, zlib, numpy as np
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from scipy.io import wavfile
from kokoro_onnx import Kokoro
st = json.load(open(sys.argv[1])); W = sys.argv[2]; SR = 48000
rng = np.random.default_rng(zlib.crc32(st['title'].encode()))
def flt(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
kk = Kokoro(W + '/kokoro.onnx', W + '/voices.bin')
def say(s, voice, speed):
    a, n = kk.create(s, voice=voice, speed=speed, lang='en-us'); a = resample_poly(a.astype(float), SR, n)
    i = np.flatnonzero(np.abs(a) > .012); a = a[max(0, i[0] - 700):i[-1] + 2600]; a[-1500:] *= np.linspace(1, 0, 1500)
    return flt(a, 'high', 80) * .1 / np.sqrt((a[np.abs(a) > .02] ** 2).mean())
T = .06; clips = []; shots = []; caps = []; sfx = []
for li, L in enumerate(st['lines']):
    a = say(L['say'], L.get('voice', st.get('voice', 'am_puck')), L.get('speed', st.get('speed', .95))); d = len(a) / SR; clips.append((T, a))
    # captions: 1 to 3 words, timed by length of each word, commas and stops
    ws = L['say'].split(); wt = [len(re.sub(r'\W', '', w)) + 1.6 + (3.2 if w[-1] in ',;:' else 4.5 if w[-1] in '.!?' and i < len(ws) - 1 else 0) for i, w in enumerate(ws)]
    ed = T + np.concatenate([[0], np.cumsum(wt)]) / sum(wt) * d; i = 0; key = [k.lower() for k in L.get('key', [])]
    while i < len(ws):
        j = i + 1
        while j < len(ws) and j - i < 3 and ws[j - 1][-1] not in '.,!?;:' and len(' '.join(ws[i:j + 1])) <= 17: j += 1
        caps.append(dict(t0=round(ed[i], 3), t1=round(ed[j], 3), w=[[re.sub(r'[.,;:"]', '', w).upper(), int(re.sub(r"[^\w']", '', w).lower() in key)] for w in ws[i:j]])); i = j
    if caps: caps[-1]['t1'] += .12
    gap = L.get('pause', .14); sh = L['shots']; tot = d + gap; wsum = sum(s.get('len', 1) for s in sh); u = T
    for s in sh:
        x = tot * s.get('len', 1) / wsum; shots.append(dict(s, t0=round(u, 3), t1=round(u + x, 3), line=li))
        for e in ([s['sfx']] if isinstance(s.get('sfx'), str) else s.get('sfx', [])): sfx.append((e, u + s.get('sfxAt', 0) * x))
        u += x
    T += tot
D = T + st.get('tail', .7); shots[-1]['t1'] = round(D, 3); N = int(D * SR)
voc = np.zeros(N); fx = np.zeros(N); mus = np.zeros(N)
def add(b, x, t, g=1.):
    i = int(t * SR); n = max(0, min(len(x), len(b) - i)); b[i:i + n] += x[:n] * g
for t, a in clips: add(voc, a, t)
fr = int(SR / 30); lv = np.array([np.sqrt((voc[i * fr:(i + 1) * fr] ** 2).mean() + 1e-12) for i in range(int(D * 30))]); lv = np.clip(lv / .16, 0, 1).round(2).tolist()
json.dump(dict(dur=D, title=st['title'], cast=st.get('cast', {}), shots=shots, caps=caps, level=lv, sfx=[[e, round(t, 2)] for e, t in sfx]), open(W + '/timeline.json', 'w'))
tt = lambda d: np.arange(int(d * SR)) / SR
def gl(f0, f1, d, dec, a=.004): t = tt(d); f = f1 + (f0 - f1) * np.exp(-t / (d * .3)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / a) * np.exp(-t / dec)
def nz(d, k, f, dec, a=.004): t = tt(d); return flt(rng.standard_normal(len(t)), k, f) * np.minimum(1, t / a) * np.exp(-t / dec)
def bell(m, d=1.): t = tt(d); f = 440 * 2 ** ((m - 69) / 12); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(6 * np.pi * f * t) * np.exp(-t / .08)) * np.minimum(1, t / .003) * np.exp(-t / (d * .28))
def seq(ms, st=.08, d=.9): x = np.zeros(int((len(ms) * st + d) * SR)); [add(x, bell(m, d), i * st) for i, m in enumerate(ms)]; return x
def swell(d, f): t = tt(d); x = flt(rng.standard_normal(len(t)), 'band', f); return x * np.sin(np.pi * t / d) ** 2
def crowd():
    t = tt(1.7); x = np.zeros(len(t))
    for _ in range(16):
        f = rng.uniform(170, 420); p = 2 * np.pi * np.cumsum(f * (1 + .12 * np.sin(2 * np.pi * rng.uniform(.4, 1.2) * t + rng.uniform(0, 6)))) / SR; x += flt(np.sign(np.sin(p)), 'band', [600, 1900]) * .1
    return (x + swell(1.7, [900, 5000]) * .5) * np.minimum(1, t / .1) * np.clip((1.7 - t) / .7, 0, 1) * .7
FX = dict(pop=lambda: gl(300, 1000, .12, .04), whoosh=lambda: swell(.38, [500, 3500]) * .9, boing=lambda: np.sin(2 * np.pi * np.cumsum(190 + 90 * np.sin(2 * np.pi * 9 * tt(.6)) * np.exp(-tt(.6) / .2)) / SR) * np.exp(-tt(.6) / .18), grow=lambda: gl(110, 520, .8, .5, .05) * .8,
    shrink=lambda: gl(620, 110, .7, .4) * .8, thud=lambda: gl(140, 42, .4, .1) * 1.3 + nz(.4, 'low', 500, .04), ding=lambda: seq([84, 91], .07), magic=lambda: seq([79, 83, 86, 91, 95, 98], .055), sad=lambda: np.concatenate([flt(np.sign(gl(f, f * .97, .26, .5)), 'low', 900) * .5 for f in (311, 294, 277, 262)]),
    crowd=crowd, rumble=lambda: flt(rng.standard_normal(int(1.5 * SR)), 'low', 110, 4) * 4 * np.sin(np.pi * tt(1.5) / 1.5), splash=lambda: nz(.6, 'band', [500, 6000], .16), alarm=lambda: np.concatenate([flt(np.sign(np.sin(2 * np.pi * f * tt(.17))), 'low', 2200) * .28 for f in (880, 660) * 3]), phone=lambda: np.concatenate([bell(88, .11), bell(92, .11)] * 4),
    zap=lambda: flt(np.sign(gl(1700, 160, .32, .12)), 'low', 4500) * .4, cash=lambda: seq([96, 103], .06, .7) + 0, step=lambda: np.concatenate([nz(.16, 'low', 900, .03) for _ in range(5)]), gasp=lambda: swell(.45, [900, 3800]) * .8, door=lambda: np.concatenate([gl(170, 90, .15, .04), gl(150, 70, .3, .06)]))
bad = sorted({e for e, _ in sfx if e not in FX})
if bad: sys.exit(f'unknown sfx {bad}; use one of {sorted(FX)}')
for e, t in sfx: x = FX[e](); add(fx, x / np.abs(x).max(), t, .2)
for s in shots[1:]: add(fx, FX['whoosh'](), s['t0'] - .13, .05)
# a cheerful plucked tune written by this script, different for every title; mood "tense" from st.musicTense [line, line]
bpm = float(rng.integers(108, 126)); B = 60 / bpm; root = int(rng.integers(0, 6)) + 57
PR = [[0, 7, 9, 5], [0, 5, 7, 5], [0, 9, 5, 7], [0, 4, 5, 7]][rng.integers(4)]; SC = [0, 2, 4, 7, 9, 12, 14, 16]
def pluck(m, d=.6, br=.5):
    f = 440 * 2 ** ((m - 69) / 12); t = tt(d); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3.2 + 2.6 * k)) / k ** (1.7 - br) for k in range(1, 7)) * np.minimum(1, t / .003)
mel = [[SC[i] if rng.random() < .62 else None for i in np.clip(np.cumsum(rng.integers(-2, 3, 8)) + 3, 0, 7)] for _ in range(2)]; mel = [mel[0], mel[1], mel[0], mel[1][::-1]]
tl = st.get('musicTense'); tz = (0, 0)
if tl: b0 = [s for s in shots if tl[0] <= s['line'] <= tl[1]]; tz = (b0[0]['t0'], b0[-1]['t1'])
for b in range(int(D / (4 * B)) + 1):
    for q in range(8):
        t = (b * 4 + q / 2) * B; tense = tz[0] <= t < tz[1]; r = root + PR[b % 4]; third = 3 if tense or PR[b % 4] in (9, 4) else 4
        if tense: r = root - 3 + (1 if b % 2 else 0)
        if q % 2 == 0: add(mus, pluck(r - 24 if q % 4 == 0 else r - 17, .7, .2), t, .5)
        if q % 2 == 1 and not tense: [add(mus, pluck(r + i, .3), t + j * .012, .16) for j, i in enumerate((0, third, 7))]
        if tense and q % 2 == 1: add(mus, pluck(r + (0, 3, 6, 3)[q // 2], .5, .1), t, .25)
        m = mel[b % 4][q]
        if m is not None and not tense and b >= 1: add(mus, pluck(root + 12 + m, .7, .4), t, .24)
        if b >= 1 and not tense: add(mus, nz(.05, 'high', 6000, .012), t, .05 if q % 2 else .025); q % 4 == 2 and add(mus, nz(.12, 'band', [900, 4000], .03), t, .12)
ir = rng.standard_normal(int(.7 * SR)) * np.exp(-tt(.7) / .13); ir /= np.sqrt((ir ** 2).sum()); mus = mus + .25 * fftconvolve(mus, ir)[:N]; mus /= np.sqrt((mus ** 2).mean()) + 1e-9
env = np.convolve(np.abs(voc), np.ones(7200) / 7200, 'same'); duck = 1 - .5 * np.clip(env / .04, 0, 1); t = np.arange(N) / SR; fade = np.clip((D - t) / .6, 0, 1)
x = np.tanh((voc * 1.75 + fx + .3 * fftconvolve(fx, ir)[:N] * .5 + mus * .045 * duck) * fade * 1.1)
wavfile.write(W + '/mix.wav', SR, (np.clip(x, -1, 1) * 30000).astype(np.int16)); print('seconds', round(D, 1), 'shots', len(shots), 'words', sum(len(L['say'].split()) for L in st['lines']))
