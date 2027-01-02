"""voice.py <story.json> <work dir> -> timeline.json (shots, captions, mouth) and mix.wav (voice, original music, effects)."""
import sys, os, json, re, zlib, subprocess, numpy as np
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from scipy.io import wavfile
from kokoro_onnx import Kokoro
from feel import FEEL, play
st = json.load(open(sys.argv[1])); W = sys.argv[2]; SR = 48000
rng = np.random.default_rng(zlib.crc32(st['title'].encode()))
def flt(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
ASP, AUP = float(os.environ.get('ASP', .9)), float(os.environ.get('AUP', 1.48))   # speaking speed, then speed up (the pitch rises with it)
kk = Kokoro(W + '/kokoro.onnx', W + '/voices.bin')
ADAM = dict(calm=(ASP, AUP, 1), spooky=(ASP * .88, AUP * .95, .88), scared=(ASP * 1.03, AUP * 1.05, 1), shout=(ASP * 1.02, AUP * 1.08, 1.18), happy=(ASP * 1.02, AUP * 1.04, 1.06), relief=(ASP * .92, AUP * .98, .92), shock=(ASP * .96, AUP * 1.05, 1.05), sad=(ASP * .88, AUP * .96, .9), whisper=(ASP * .9, 1.1, .55))
def say(s, voice, speed, feel='calm'):
    if feel not in FEEL: sys.exit(f'unknown feel {feel}; use one of {sorted(FEEL)}')
    if voice.startswith('human:'):   # made before by human.py, one file per line; only a whisper is still played here
        n, a = wavfile.read(f'{W}/human/{zlib.crc32(f"{voice}|{s}|{feel}".encode()):08x}.wav'); a = a / 32768 if a.dtype == np.int16 else a.astype(float)
        if feel == 'whisper': a = play(a, n, feel)
        q = resample_poly(a.astype(float), SR, n); fast = {'spooky': 1.08, 'relief': 1.18, 'sad': 1.08, 'whisper': 1.14}.get(feel, 1.25)
        wavfile.write(W + '/h0.wav', SR, (q / np.abs(q).max() * 30000).astype('int16')); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', W + '/h0.wav', '-af', f'atempo={fast}', W + '/h1.wav'], check=True)
        a = wavfile.read(W + '/h1.wav')[1] / 60000; i = np.flatnonzero(np.abs(a) > .012); a = a[max(0, i[0] - 700):i[-1] + 2600]; a[-1500:] *= np.linspace(1, 0, 1500)
        return flt(a, 'high', 80) * .1 * FEEL[feel].get('vol', 1) / np.sqrt((a[np.abs(a) > .02] ** 2).mean())
    viral = voice.startswith('viral:'); F = FEEL[feel]
    if voice == 'adam':   # the user's pick, 2 Jan 2027: Kokoro's own free Adam (Apache 2.0), set to what three viral town videos measured: about 5.3 words a second, pitch near 185 Hz, lines that fall at the end, level volume. Feelings are only speed, pitch and loudness; no vocoder (that was the robotic part), except for a real whisper
        sp, up, vol = ADAM[feel];  sp = .97 if re.fullmatch(r"[^a-z]*(?:([a-z]+)[^a-z]*)(?:\1[^a-z]*)*", s.lower()) else sp; lf = f'{os.path.dirname(os.path.abspath(__file__))}/laughs/{re.sub("[^a-z]", "", s.lower())}.wav'
        if os.path.exists(lf): n, a = wavfile.read(lf); a = a / 32768
        else:
            a, n = kk.create(s, voice='am_adam', speed=sp, lang='en-us'); a = np.asarray(a, float)
            if feel == 'whisper': a = play(a, n, feel)
            n = int(n * up)
        F = dict(vol=vol); a = a * .5 / np.abs(a).max(); q = resample_poly(a, SR, n); i = np.flatnonzero(np.abs(q) > .012); a = q[max(0, i[0] - 500):i[-1] + 1800]; a[-1200:] *= np.linspace(1, 0, 1200)
        return flt(a, 'high', 80) * .1 * vol / np.sqrt((a[np.abs(a) > .02] ** 2).mean())
    if viral:   # the user's pick, 1 Jan 2027 ("C, but a tiny bit slower"): am_liam spoken slowly, then sped up 1.42 times so the pitch rises too
        lf = f'{os.path.dirname(os.path.abspath(__file__))}/laughs/{re.sub("[^a-z]", "", s.lower())}.wav'
        if os.path.exists(lf): n, a = wavfile.read(lf); a = a / 32768; feel = 'calm'
        else: a, n = kk.create(s, voice='am_liam', speed=.8 * F['speed'] / .95, lang='en-us'); a = play(a, n, feel) if feel != 'calm' else a; n = int(n * 1.42)
        feel = 'calm'
    else: a, n = kk.create(s, voice=voice, speed=speed * F['speed'] / .95, lang='en-us')
    a = play(a, n, feel) if feel != 'calm' else a; a = a * .5 / np.abs(a).max(); a = resample_poly(a.astype(float), SR, n)
    i = np.flatnonzero(np.abs(a) > .012); a = a[max(0, i[0] - 700):i[-1] + 2600]; a[-1500:] *= np.linspace(1, 0, 1500)
    return flt(a, 'high', 80) * .1 * F.get('vol', 1) / np.sqrt((a[np.abs(a) > .02] ** 2).mean())
WORD = st.get('caps') == 'word'; CHANT = {x.lower() for x in st.get('chant', [])}
def cap(w):   # one small word in the middle, lower case like the big TikTok ones; the chant stays loud
    w = re.sub(r'[.,;:"]', '', w); return w.upper() if not WORD else w.upper().rstrip('!') + '!' if re.sub(r'\W', '', w).lower() in CHANT else w if w in ('I', "I'm", "I'll", "I've", "I'd") else w.lower()
T = .06; clips = []; hush = []; shots = []; caps = []; sfx = []
for li, L in enumerate(st['lines']):
    # a line is one feeling ("feel"), or "parts": [["words", "feel"], ...] when it changes on the way
    parts = L.get('parts') or [[L['say'], L.get('feel', 'calm')]]
    if ' '.join(p[0] for p in parts) != L['say']: sys.exit(f"parts do not add up to: {L['say']}")
    V = L.get('voice', st.get('voice', 'am_puck')); vir = V.startswith('viral:') or V == 'adam'
    if vir: parts = [[x, fe] for tx, fe in parts for x in re.split(r'(?<=[.!?]) ', tx)]   # sentence by sentence, with a breath after each
    A = []; ps = []
    for q, (tx, fe) in enumerate(parts):
        x = say(tx, V, L.get('speed', st.get('speed', .95)), fe); x = np.concatenate([x, np.zeros(int(({',': .2, '?': .26, '!': .16}.get(tx[-1], .2) if vir else .09) * SR))]) if q < len(parts) - 1 else x
        t0 = T + sum(map(len, A)) / SR; ps.append((len(tx.split()), t0, len(x) / SR)); A.append(x)
        if fe == 'whisper': hush.append((t0, t0 + len(x) / SR))
    a = np.concatenate(A); d = len(a) / SR; clips.append((T, a))
    # captions: 1 to 3 words, timed by length of each word, commas and stops
    ws = L['say'].split(); wt = [len(re.sub(r'\W', '', w)) + 1.6 + (3.2 if w[-1] in ',;:' else 4.5 if w[-1] in '.!?' and i < len(ws) - 1 else 0) for i, w in enumerate(ws)]
    ed = []; k0 = 0
    for n, t0, dd in ps: c = np.array(wt[k0:k0 + n]); ed += list(t0 + np.concatenate([[0], np.cumsum(c)[:-1]]) / c.sum() * dd); k0 += n
    ed.append(T + d); i = 0; key = [k.lower() for k in L.get('key', [])]
    one = st.get('caps') == 'word'   # one word at a time, like the biggest TikTok town videos
    while i < len(ws):
        j = i + 1
        while not one and j < len(ws) and j - i < 3 and ws[j - 1][-1] not in '.,!?;:' and len(' '.join(ws[i:j + 1])) <= 17: j += 1
        caps.append(dict(t0=round(ed[i], 3), t1=round(ed[j], 3), w=[[cap(w), int(re.sub(r"[^\w']", '', w).lower() in key)] for w in ws[i:j]])); i = j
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
json.dump(dict(word=int(WORD), dur=D, title=st['title'], cast=st.get('cast', {}), shots=shots, caps=caps, level=lv, sfx=[[e, round(t, 2)] for e, t in sfx]), open(W + '/timeline.json', 'w'))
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
# music: "Moon Unit" by HoliznaCC0 (CC0 1.0, public domain, no credit needed; freemusicarchive.org), chosen by the user on 2 Jan 2027, the same in every video; during st.musicTense [line, line] it turns dark and far away
import subprocess, os
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'music.mp3'), '-ac', '1', '-ar', str(SR), W + '/music.wav'], check=True)
th = wavfile.read(W + '/music.wav')[1].astype(float) / 32768
assert len(th) >= N, 'the song is shorter than the story'
mus = th[:N]; mus = mus / (np.sqrt((mus ** 2).mean()) + 1e-9); tl = st.get('musicTense')
if tl:
    b0 = [s for s in shots if tl[0] <= s['line'] <= tl[1]]; t = np.arange(N) / SR; m = np.clip((t - b0[0]['t0']) / .3, 0, 1) * np.clip((b0[-1]['t1'] - t) / .3, 0, 1); mus = mus * (1 - m) + flt(mus, 'low', 420) * 1.25 * m
ir = rng.standard_normal(int(.7 * SR)) * np.exp(-tt(.7) / .13); ir /= np.sqrt((ir ** 2).sum())  # small room for the effects
env = np.convolve(np.abs(voc), np.ones(7200) / 7200, 'same'); duck = 1 - .5 * np.clip(env / .04, 0, 1); t = np.arange(N) / SR; fade = np.clip((D - t) / .6, 0, 1)
for a, b in hush: h = np.clip((t - a + .25) / .25, 0, 1) * np.clip((b + .25 - t) / .25, 0, 1); duck = duck * (1 - .6 * h)   # the music holds its breath for a whisper
x = np.tanh((voc * 1.75 + fx + .3 * fftconvolve(fx, ir)[:N] * .5 + mus * .062 * duck) * fade * 1.1)
wavfile.write(W + '/mix.wav', SR, (np.clip(x, -1, 1) * 30000).astype(np.int16)); print('seconds', round(D, 1), 'shots', len(shots), 'words', sum(len(L['say'].split()) for L in st['lines']))
