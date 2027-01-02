"""feel.py: the same storyteller voice, played with different feelings. WORLD splits a voice into pitch, mouth shape and breath,
so the person stays the same while the way it is said changes. A whisper is the same mouth shape with breath only, no tone at all."""
import numpy as np, pyworld as pw
from scipy.ndimage import gaussian_filter1d
# speed, pitch in half tones, melody size, breath 0..1, volume, tremble in half tones, half tones up or down by the end, brighter dB at the top
FEEL = {
    'calm':    dict(speed=.95),
    'spooky':  dict(speed=.86, pitch=-1.6, melody=.75, breath=.3, vol=.8, end=-1),
    'scared':  dict(speed=1.03, pitch=2, melody=1.3, breath=.22, vol=.95, tremble=.45),
    'shout':   dict(speed=1.08, pitch=3.6, melody=1.55, vol=1.35, bright=5),
    'happy':   dict(speed=1.02, pitch=1.6, melody=1.5, vol=1.05, bright=1.5),
    'relief':  dict(speed=.88, pitch=-.4, melody=1.1, breath=.28, vol=.85, end=-1.5),
    'shock':   dict(speed=.9, pitch=1.6, melody=1.45, breath=.12, vol=1.08, end=1),
    'sad':     dict(speed=.84, pitch=-1, melody=.8, breath=.25, vol=.8, end=-1.2),
    'whisper': dict(speed=.84, vol=.5, whisper=True)}
def play(a, sr, feel):
    F = FEEL[feel]
    if feel == 'calm': return a
    a = np.ascontiguousarray(a, dtype=np.float64); f0, t = pw.harvest(a, sr, f0_floor=65, f0_ceil=420); f0 = pw.stonemask(a, f0, t, sr)
    sp = pw.cheaptrick(a, f0, t, sr); ap = pw.d4c(a, f0, t, sr); hz = np.linspace(0, sr / 2, sp.shape[1]); n = len(f0)
    if F.get('whisper'):
        # breath noise through the same mouth: weak below 500 Hz, more air on top, and the mouth shape a little higher, as in a real whisper
        sp = np.stack([np.interp(hz / 1.06, hz, r) for r in gaussian_filter1d(sp, 1.2, axis=0)])
        db = -20 * np.clip((650 - hz) / 500, 0, 1) + 9 * np.clip((hz - 1200) / 3500, 0, 1); f0 = np.zeros(n); ap = np.ones_like(ap)
        e = sp.sum(1); sp = sp * ((e + e.max() * 2e-4) / e.max())[:, None] ** -.28   # a whisper is more even than speech
    else:
        v = f0 > 0; l = np.log2(np.maximum(f0, 1)); m = np.median(l[v]) if v.any() else 7; x = np.linspace(0, 1, n)
        l = m + (l - m) * F.get('melody', 1) + (F.get('pitch', 0) + F.get('end', 0) * np.clip((x - .55) / .45, 0, 1) + F.get('tremble', 0) * np.sin(2 * np.pi * 6.3 * t + np.sin(t * 5))) / 12
        f0 = np.where(v, np.clip(2 ** l, 60, 460), 0); b = F.get('breath', 0); db = F.get('bright', 0) * np.clip((hz - 1500) / 2500, 0, 1)
        ap = np.clip(ap + (1 - ap) * b * np.clip(hz / 4000, .05, 1), 0, 1)
    return pw.synthesize(np.ascontiguousarray(f0), np.ascontiguousarray(sp * 10 ** (db / 10)), np.ascontiguousarray(ap), sr)
