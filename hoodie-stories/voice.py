"""voice.py <lines.json> <work dir> <out dir>: acted voices, one wav per line, and a check that the words are right.
lines.json: [{"who": "hoodie", "say": "Bro.", "act": "Sarcastic, half laughing."}, ...]"""
import sys, json, re, os, difflib, numpy as np, torch, soundfile as sf
from scipy.signal import resample_poly
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
WHO = {'guy': 'Aiden', 'hoodie': 'Ryan'}   # the user picked this voice tool on 28 Dec 2026
L = json.load(open(sys.argv[1])); W, O = sys.argv[2:4]; os.makedirs(O, exist_ok=True); torch.set_num_threads(os.cpu_count())
m = Qwen3TTSModel.from_pretrained(W + '/voice', device_map='cpu', dtype=torch.bfloat16); ear = WhisperModel('base.en', device='cpu', compute_type='int8')
n = lambda s: re.sub(r"[^a-z' ]", ' ', s.lower()).split(); bad = 0
for i, l in enumerate(L):
    best = (-1, None, '')
    for k in range(3):   # up to three takes, the clearest one is kept
        torch.manual_seed(l.get('seed', 7) + k); w, sr = m.generate_custom_voice(text=l['say'], language='English', speaker=WHO[l['who']], instruct=l['act'])
        a = np.asarray(w[0], float); q = np.flatnonzero(abs(a) > .01); a = a[max(0, q[0] - 800):q[-1] + 2400]; a *= .09 / np.sqrt((a[abs(a) > .02] ** 2).mean())
        h = ' '.join(x.text for x in ear.transcribe(resample_poly(a, 2, 3).astype('float32'))[0]); r = difflib.SequenceMatcher(None, n(l['say']), n(h)).ratio()
        if r > best[0]: best = (r, a, h)
        if r >= .85: break
    sf.write(f'{O}/{i:02d}.wav', np.clip(best[1], -.98, .98), sr); bad += best[0] < .85
    print(f"{i:02d} {l['who']} {len(best[1]) / sr:.1f}s heard {best[0]:.0%} {best[2].strip()}", flush=True)
print('CHECK THESE' if bad else 'ALL OK', bad)
