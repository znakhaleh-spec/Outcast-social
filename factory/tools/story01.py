"""Retention reel 01, 'Nobody knows his name' (script: factory/scripts/2026-12-21-retention-01.md).
Code only: the user's mask clips + real product cutouts, voice by local Kokoro, beat by reel.beat, cut by edit.py.
Usage: python3 factory/tools/story01.py WORKDIR OUT.mp4   (WORKDIR holds black_q.png and endcard.png from the mask edit)"""
import sys, os, json, subprocess, wave
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formats as F
from skit_edits import SK, c1, c2, c3, c4, c5, seg, T

def card(n, blur=0, w=820, cy=960, bg="tile", name=None):
    f = F.floor(bg) * .7; F.garment(f, n, F.W / 2, cy, w, 0, shadow=.5)
    if blur:
        b = cv2.GaussianBlur(f, (0, 0), blur); m = np.zeros((F.H, F.W), np.float32)
        cv2.ellipse(m, (F.W // 2, int(cy - .12 * w)), (int(.36 * w), int(.24 * w)), 0, 0, 360, 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]; f = f * (1 - m) + b * m
    p = os.path.abspath(name); cv2.imwrite(p, f.clip(0, 255).astype(np.uint8)); return p

def trio(name):
    f = F.floor("tile") * .7
    for x, n in ((230, "hoodie_pink_back"), (850, "hoodie_sand_back"), (540, "hoodie_black_back")):
        F.garment(f, n, x, 980, 560, 0, shadow=.5)
    b = cv2.GaussianBlur(f, (0, 0), 30); m = np.zeros((F.H, F.W), np.float32)
    for x in (230, 850, 540): cv2.ellipse(m, (x, 900), (200, 140), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 25)[..., None]; f = f * (1 - m) + b * m
    p = os.path.abspath(name); cv2.imwrite(p, f.clip(0, 255).astype(np.uint8)); return p

VO = [(0.3, "Nobody in this city knows his name."), (3.3, "But that's not why people stop and stare."),
      (7.3, "Tonight, he changed one thing."), (12.2, "The hoodie."), (14.6, "But he never turns around."),
      (17.3, "Then the same back showed up in three colours."), (23.3, "Same print. On every single one."),
      (30.3, "It says what he never had to."), (35.8, "Stay different.")]

if __name__ == "__main__":
    work, out = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(os.path.dirname(out), exist_ok=True); os.chdir(work)
    HB, HP, HS, SB = "hoodie_black_back", "hoodie_pink_back", "hoodie_sand_back", "stay-different-back"
    k = {n: card(n, 30, name=f"s1_{n}.png") for n in (HB, HP, HS)}
    macro = [card(HB, s, w=1700, cy=1250, name=f"s1_macro{s}.png") for s in (40, 24, 13, 6)]
    sharp, tee = card(HB, 0, w=900, name="s1_sharp.png"), card(SB, 0, w=900, bg="wood", name="s1_tee.png")
    segs = [
     seg(c2, .2, 1.6, T("NOBODY KNOWS\nHIS NAME.", size=90), rgb=[14, .15], punch=.14, flash=.06),
     seg(c2, 3.0, 1.4, push=.08),
     seg(c4, .2, 1.2, T("BUT THAT'S NOT WHY\nPEOPLE STARE.", size=74), flash=.06, punch=.1),
     seg(c4, 2.0, 1.3, speed=.7), seg(c4, 3.4, 1.5, push=.08),
     seg(c2, 1.5, 1.3, T("TONIGHT HE CHANGED\nONE THING.", size=80), push=.06, rgb=[10, .1]),
     seg(c1, 0, .6, speed=1.6, blur=.12, punch=.1), seg(c1, .6, .5, shake=[22, 7]),
     seg(c2, 5.0, 1.0, rgb=[12, .12], punch=.1), seg(c2, 6.3, 1.6, speed=.6),
     seg(c3, .1, 1.6, T("THE HOODIE.", size=120), impact=.1, flash=.14, shake=[30, 6], punch=.2),
     seg(c3, 1.6, 1.0, rgb=[10, .1]),
     seg("black_q.png", None, .8, T("BUT HE NEVER\nTURNS AROUND.", size=90, y=.46)),
     seg(c5, .3, 1.6, speed=.8, push=.08),
     seg(k[HB], None, 1.5, T("SAME BACK.", size=96), punch=.12, flash=.06, push=.05),
     seg(k[HP], None, 1.5, T("PINK.", size=110), punch=.12, push=.05),
     seg(k[HS], None, 1.5, T("SAND.", size=110), punch=.12, push=.05),
     seg(trio("s1_trio.png"), None, 1.5, T("THREE\nCOLOURS.", size=100), punch=.12, push=.05),
     seg(macro[0], None, 1.2, T("SAME PRINT ON\nEVERY ONE.", size=84, y=.18), push=.06),
     seg(macro[1], None, 1.0, punch=.06, push=.06), seg(macro[2], None, 1.0, punch=.06, push=.06),
     seg(macro[3], None, .8, punch=.08, rgb=[10, .2]),
     seg(c5, 3.0, 1.5, speed=.8, push=.06), seg(c5, 4.8, .5, impact=.06, punch=.14),
     seg("black_q.png", None, 1.0, T("READY?", size=120, y=.46)),
     seg(sharp, None, 2.5, T("IT SAYS WHAT HE\nNEVER HAD TO.", size=80), impact=.08, flash=.12, punch=.2, push=.05),
     seg(tee, None, 3.0, T("STAY\nDIFFERENT.", size=110), flash=.1, punch=.16, push=.05),
     {"src": "black_q.png", "dur": .25}, {"src": "endcard.png", "dur": 2.25, "push": .04, "fx": {"flash": .1}}]
    total = round(sum(s["dur"] for s in segs), 2); print("total", total)
    # music + sound effects
    snd, sr = F.reel.beat(total, 50, False)
    def wav(p, x, rate):
        with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    wav("s1_beat.wav", snd * .8, sr)
    t, cues = 0, []
    for s in segs:
        fx = s.get("fx", {})
        if "impact" in fx: cues += [{"sfx": "boom", "t": t, "gain": .8}, {"sfx": "subdrop", "t": t, "gain": .45}]
        elif "rgb" in fx: cues.append({"sfx": "glitch", "t": t, "gain": .35})
        elif "blur" in fx or "speed" in s: cues.append({"sfx": "whoosh", "t": max(0, t - .15), "gain": .4})
        else: cues.append({"sfx": "hit", "t": t, "gain": .3})
        t += s["dur"]
    cues += [{"sfx": "riser", "t": 26.0, "gain": .5}, {"sfx": "riser", "t": 8.5, "gain": .3}]
    json.dump({"duration": total, "cues": cues}, open("s1_cues.json", "w"))
    subprocess.run(["python3", SK + "sfx.py", "mix", "s1_cues.json", "s1_fx.wav", "--music", "s1_beat.wav", "--duck", ".6"], check=True)
    v, vsr = F.voice_track({"vo": [list(x) for x in VO], "voice": "am_michael"}, total, sr)
    wav("s1_vo.wav", v, vsr)
    ff = F.reel.imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", "s1_fx.wav", "-i", "s1_vo.wav", "-filter_complex",
                    "[0:a]volume=0.55[a];[1:a]volume=1.7[b];[a][b]amix=inputs=2:duration=first:normalize=0", "-ar", "44100", "s1_mix.wav"], check=True)
    edl = {"size": [1080, 1920], "fps": 30, "audio": "s1_mix.wav",
           "grade": {"contrast": 1.14, "saturation": .82, "brightness": -.03, "vignette": True, "grain": 7, "teal": .05}, "segments": segs}
    json.dump(edl, open("s1_edl.json", "w"), indent=1)
    subprocess.run(["python3", SK + "edit.py", "s1_edl.json", out], check=True)
