"""Retention story reels s02-s04 (scripts in factory/scripts/2026-12-21-retention-0N.md). Code only:
real product cutouts drawn with formats.py, cut with outcast-cinematic-editing edit.py, local Kokoro voice, reel.beat music.
Structure (user's brief): hook, open loop, escalation, micro-payoff, new loop, escalation, big payoff, OUTCAST.
Usage: python3 factory/tools/stories.py s02|s03|s04 WORKDIR OUT.mp4   (WORKDIR holds black_q.png and endcard.png)"""
import sys, os, json, subprocess, wave
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formats as F
from skit_edits import SK
HB, HF, HP, HS = "hoodie_black_back", "hoodie_black_front", "hoodie_pink_back", "hoodie_sand_back"
PF, PB, SB, SF, TE = "pants_front", "pants_back", "stay-different-back", "stay-different-front", "tee_em_black_back"
N = [0]
def png(f):
    N[0] += 1; p = os.path.abspath(f"st_{N[0]:03d}.png"); cv2.imwrite(p, f.clip(0, 255).astype(np.uint8)); return p
def blurzone(f, zones, s):
    b = cv2.GaussianBlur(f, (0, 0), s); m = np.zeros((F.H, F.W), np.float32)
    for cx, cy, rx, ry in zones: cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]; return f * (1 - m) + b * m
def one(n, w=820, cy=960, bg="tile", blur=0, dark=.7, cx=None):
    f = F.floor(bg) * dark; F.garment(f, n, cx or F.W / 2, cy, w, 0, shadow=.5)
    if blur: f = blurzone(f, [(F.W / 2, cy - .12 * w, .36 * w, .24 * w)], blur)
    return png(f)
def macro(n, w, cx, cy, blur=0, bg="tile"):
    f = F.floor(bg) * .7; F.garment(f, n, cx, cy, w, 0, shadow=0)
    if blur: f = cv2.GaussianBlur(f, (0, 0), blur)
    return png(f)
def trio(numbers=False, blur=0, bg="tile"):
    f = F.floor(bg) * .7; xs = ((230, HB), (540, HP), (850, HS))
    for x, n in xs: F.garment(f, n, x, 980, 520, 0, shadow=.5)
    if blur: f = blurzone(f, [(x, 910, 190, 130) for x, _ in xs], blur)
    if numbers:
        for k, (x, _) in enumerate(xs): F.box(f, x - 55, 1280, x + 55, 1390, "white", r=55); F.say(f, str(k + 1), x, 1335, 80, "black", stroke=0)
    return png(f)
def outfit(top, bottom, blur=0, bg="wood", silhouette=False):
    f = F.floor(bg) * .7; F.garment(f, bottom, F.W / 2, 1330, 520, 0, shadow=.5); F.garment(f, top, F.W / 2, 760, 660, 0, shadow=.5)
    if silhouette: f = F.floor(bg) * .7 * (1 - .9 * (np.abs(f - F.floor(bg) * .7).sum(2, keepdims=True) > 6))
    if blur: f = cv2.GaussianBlur(f, (0, 0), blur)
    return png(f)
def biglogo():
    key = F._plain(HF, (150, 150, 150)); f = F.floor("tile") * .7; F.garment(f, key, F.W / 2, 960, 820, 0, shadow=.5)
    F.box(f, 300, 700, 780, 960, "white", r=30); F.say(f, "BIG LOGO", F.W / 2, 830, 96, "black", stroke=0)
    return png(f)
def S(src, dur, text=None, size=90, y=.66, vo=None, **fx):
    d = {"src": src, "dur": dur, "vo": vo}
    if "push" in fx: d["push"] = fx.pop("push")
    if fx: d["fx"] = fx
    if text: d["text"] = {"s": text, "at": .05, "dur": dur - .05, "size": size, "y": y}
    return d

def s02():
    return [
     S(macro(HF, 3000, 95, 1398), 3.0, "WHY IS THE LOGO\nTHIS SMALL?", 86, .22, "Why would a brand make its logo this small?", push=.10, rgb=[10, .12]),
     S(one(HF), 1.4, "SAME ON THE\nHOODIE.", vo="Same on the hoodie.", punch=.12, flash=.08),
     S(one(SF, bg="wood"), 1.3, "THE TEE.", 110, vo="The tee.", punch=.12),
     S(one(PF, w=640), 1.3, "THE SWEATS.", 110, vo="The sweats.", punch=.12),
     S(biglogo(), 2.5, "MOST BRANDS:\nBIG. FRONT. CENTRE.", 84, vo="Most brands put it big, right in the middle.", flash=.1, punch=.16, rgb=[12, .15]),
     S(one(HF, w=900), 2.5, None, push=.06),
     S(macro(HF, 2600, 123, 1340), 2.5, "THE FRONT IS\nQUIET ON PURPOSE.", 84, .22, "The front is quiet on purpose. It's for you.", impact=.06, punch=.14, push=.05),
     S("black_q.png", 1.0, "BUT THE BACK...", 110, .46, "But the back is a different story."),
     S(one(HB, blur=40), 2.0, "IS A DIFFERENT\nSTORY.", 90, vo=None, flash=.1, punch=.12, push=.05),
     S(trio(blur=30), 2.0, "IT'S FOR EVERYONE\nBEHIND YOU.", 80, vo="It's for everyone walking behind you.", punch=.1, push=.05),
     S(macro(HB, 1500, 600, 1080, 40), 1.4, "3", 200, .46, push=.06),
     S(macro(HB, 1500, 560, 1080, 24), 1.4, "2", 200, .46, punch=.06, push=.06),
     S(macro(HB, 1500, 520, 1080, 12), 1.4, "1", 200, .46, punch=.08, rgb=[10, .2], push=.06),
     S("black_q.png", .8),
     S(one(HB, w=900), 2.2, "QUIET FRONT.", 110, vo="Quiet front. Loud back.", impact=.08, flash=.12, punch=.2, push=.05),
     S(one(HP, w=900, bg="wood"), 1.4, "LOUD BACK.", 110, punch=.14, flash=.06),
     S(one(HS, w=900), 1.4, "EVERY ONE.", 110, punch=.14, flash=.06),
    ]

def s03():
    return [
     S(trio(), 3.0, "PICK ONE.\nDON'T OVERTHINK IT.", 82, .2, "Pick one. Don't overthink it.", punch=.12, flash=.08, push=.06),
     S(trio(numbers=True), 4.0, "REMEMBER\nYOUR NUMBER.", 96, .2, "Your pick says something about you. Remember your number.", punch=.08, push=.05),
     S(one(HB, w=900), 5.0, "1. BLACK", 120, .14, vo="One. Black. You don't explain yourself. You don't need to.", impact=.06, flash=.1, punch=.16, push=.06),
     S(one(HP, w=900, bg="wood"), 5.0, "2. PINK", 120, .14, vo="Two. Pink. You wear what you like, and you don't care who's looking.", flash=.1, punch=.16, push=.06),
     S(one(HS, w=900), 3.6, "3. SAND", 120, .14, vo="Three. Sand. Calm outside. Nobody knows what you're thinking.", flash=.1, punch=.16, push=.06),
     S("black_q.png", 2.4, "BUT THERE'S\nA FOURTH ONE.", 100, .46, "But there's a fourth one.", rgb=[12, .2]),
     S(one(SB, w=900, bg="wood", blur=45), 2.4, "ALMOST NOBODY\nPICKS IT.", 90, .14, vo="Almost nobody picks it.", punch=.12, push=.06),
     S(macro(SB, 1700, 540, 1250, 30, "wood"), 1.6, None, punch=.08, push=.08, rgb=[10, .15]),
     S(macro(SB, 1700, 540, 1250, 15, "wood"), 1.5, "THE ONES WHO\nDON'T FOLLOW.", 86, .2, "They don't follow anything.", punch=.08, push=.08),
     S("black_q.png", .5),
     S(one(SB, w=920, bg="wood"), 3.0, "4. STAY\nDIFFERENT.", 110, .13, vo="Four. It says it on the back.", impact=.08, flash=.12, punch=.2, push=.05),
     S(trio(numbers=True), 2.5, "COMMENT\nYOUR NUMBER.", 100, .2, "Comment your number.", punch=.12, flash=.06),
    ]

def s04():
    return [
     S(one(PF, w=540, cy=1130, bg="wood"), 3.0, "ONE PAIR OF\nWHITE SWEATS.", 90, .14, "One pair of white sweats. Four different fits.", punch=.12, flash=.08, push=.08),
     S(outfit(TE, PB, blur=0, silhouette=True), 4.0, "ONLY ONE IS\nMY FAVOURITE.", 90, .14, "Only one of them is the one I actually wear. Guess which.", push=.06, rgb=[10, .12]),
     S(outfit(HF, PF), 5.0, "FIT 1", 130, .14, "Fit one. Black hoodie. Easy. You can't get it wrong.", impact=.05, flash=.1, punch=.16, push=.05),
     S(outfit(HP, PB, bg="tile"), 5.0, "FIT 2", 130, .14, "Fit two. Pink hoodie. Loud, but it works with white.", flash=.1, punch=.16, push=.05),
     S(outfit(HS, PB), 3.5, "FIT 3", 130, .14, "Fit three. Sand. The quiet one.", flash=.1, punch=.16, push=.05),
     S("black_q.png", 2.5, "NONE OF THESE\nIS MY FAVOURITE.", 90, .46, "None of these is my favourite.", rgb=[12, .2]),
     S(outfit(SB, PB, bg="tile", silhouette=True), 2.4, "FIT 4.", 130, .14, "Fit four is the one I grab every time.", punch=.12, push=.06),
     S(outfit(SB, PB, blur=28, bg="tile"), 1.6, None, punch=.08, push=.08, rgb=[10, .15]),
     S(outfit(SB, PB, blur=12, bg="tile"), 1.4, "WHITE ON WHITE.", 96, .14, punch=.08, push=.08),
     S("black_q.png", .5),
     S(outfit(SB, PB, bg="tile"), 3.0, "THE BACK SAYS IT.", 84, .15, "White on white. And the back says it for you.", impact=.08, flash=.12, punch=.2, push=.05),
     S(outfit(HF, PF), .8, "1", 160, .14, "Which fit are you? One, two, three or four?", punch=.14),
     S(outfit(HP, PB, bg="tile"), .8, "2", 160, .14, punch=.14),
     S(outfit(HS, PB), .8, "3", 160, .14, punch=.14),
     S(outfit(SB, PB, bg="tile"), .9, "4", 160, .14, punch=.14),
    ]

def kokoro():
    from kokoro_onnx import Kokoro
    m = os.path.expanduser("~/.cache/kokoro"); return Kokoro(m + "/kokoro-v1.0.onnx", m + "/voices-v1.0.bin")
def wav(p, x, rate):
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())

if __name__ == "__main__":
    sid, work, out = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
    os.makedirs(os.path.dirname(out), exist_ok=True); os.chdir(work); N[0] = {"s02": 200, "s03": 400, "s04": 600}[sid]
    segs = globals()[sid]() + [{"src": "black_q.png", "dur": .25, "vo": None}, {"src": "endcard.png", "dur": 2.25, "push": .04, "fx": {"flash": .1}, "vo": "Stay different."}]
    total = round(sum(s["dur"] for s in segs), 2); print(sid, "total", total)
    tts = kokoro(); voice = None; t = 0; busy = 0; sr = 24000
    for s in segs:
        line = s.pop("vo")
        if line:
            a, sr = tts.create(line, voice="am_michael", speed=1.1, lang="en-us")
            if voice is None: voice = np.zeros(int((total + 2) * sr), np.float32)
            at = max(t + .12, busy + .1)
            if at > t + .6: print("WARN voice late", round(at - t, 2), line)
            i = int(at * sr); voice[i:i + len(a)] += a[:len(voice) - i]; busy = at + len(a) / sr
        t += s["dur"]
    if busy > total: print("WARN voice runs past end", busy)
    wav(f"{sid}_vo.wav", voice[:int(total * sr)], sr)
    snd, bsr = F.reel.beat(total, {"s02": 46, "s03": 53, "s04": 49}[sid], False); wav(f"{sid}_beat.wav", snd * .8, bsr)
    t, cues = 0, []
    for s in segs:
        fx = s.get("fx", {})
        if "impact" in fx: cues += [{"sfx": "boom", "t": t, "gain": .8}, {"sfx": "subdrop", "t": t, "gain": .45}]
        elif "rgb" in fx: cues.append({"sfx": "glitch", "t": t, "gain": .35})
        else: cues.append({"sfx": "hit", "t": t, "gain": .3})
        t += s["dur"]
    pay = [i for i, s in enumerate(segs) if "impact" in s.get("fx", {})][-1]
    cues.append({"sfx": "riser", "t": max(0, sum(s["dur"] for s in segs[:pay]) - 2.0), "gain": .5})
    json.dump({"duration": total, "cues": cues}, open(f"{sid}_cues.json", "w"))
    subprocess.run(["python3", SK + "sfx.py", "mix", f"{sid}_cues.json", f"{sid}_fx.wav", "--music", f"{sid}_beat.wav", "--duck", ".6"], check=True)
    ff = F.reel.imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", f"{sid}_fx.wav", "-i", f"{sid}_vo.wav", "-filter_complex",
                    "[0:a]volume=0.55[a];[1:a]volume=1.7[b];[a][b]amix=inputs=2:duration=first:normalize=0", "-ar", "44100", f"{sid}_mix.wav"], check=True)
    if "--plan" in sys.argv: print("planned only"); sys.exit()
    edl = {"size": [1080, 1920], "fps": 30, "audio": f"{sid}_mix.wav",
           "grade": {"contrast": 1.12, "saturation": .85, "brightness": -.03, "vignette": True, "grain": 7, "teal": .04}, "segments": segs}
    json.dump(edl, open(f"{sid}_edl.json", "w"), indent=1)
    subprocess.run(["python3", SK + "edit.py", f"{sid}_edl.json", out], check=True)
