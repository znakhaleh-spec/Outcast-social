"""Three 'outfit over looks' skit edits (format A from the 20 Dec research) cut from the user's own mask clips.
Writes an EDL + sound cues per edit, mixes the sound, renders with the outcast-cinematic-editing edit.py.
Usage: python3 skit_edits.py WORKDIR OUTDIR   (WORKDIR holds black_q.png, endcard.png, beat.wav from the mask edit)"""
import json, os, subprocess, sys
SK = "/root/.claude/plugins/synced/c51f7d1d-25fc-4acc-a16a-0f2e960bd14d_2cb7cdf6-b3a3-4466-952a-321847aeeb30/outcast-cinematic-editing/skills/outcast-cinematic-editing/scripts/"
U = "/root/.claude/uploads/49213d7e-af26-5f31-b757-6748f6934901/"
c1, c2, c3, c4, c5 = (U + n for n in ["a24d27bd-WhatsApp_Video_2026-12-20_at_21.25.30.mp4", "5cb408e6-WhatsApp_Video_2026-12-20_at_21.25.34.mp4",
                                     "e9314f4e-WhatsApp_Video_2026-12-20_at_21.25.36.mp4", "2956000a-WhatsApp_Video_2026-12-20_at_21.25.41.mp4",
                                     "0f6eb021-WhatsApp_Video_2026-12-20_at_21.25.48.mp4"])
def T(s, at=.05, dur=None, size=96, y=.66): return {"s": s, "at": at, "dur": dur, "size": size, "y": y}
def seg(src, ss, dur, text=None, **fx):
    d = {"src": src, "ss": ss, "dur": dur}
    for k in ("speed", "push"):
        if k in fx: d[k] = fx.pop(k)
    if fx: d["fx"] = fx
    if text: text["dur"] = text["dur"] or dur - text["at"]; d["text"] = text
    return d
END = lambda: [{"src": "black_q.png", "dur": .25}, {"src": "endcard.png", "dur": 2.25, "push": .04, "fx": {"flash": .1}}]
EDITS = {
 "v10": [seg("black_q.png", None, .6, T("IT'S NOT ABOUT\nYOUR FACE.", size=110, y=.46)),
         seg(c2, .2, 1.0, T("NOBODY CAN\nSEE IT ANYWAY.", size=78), flash=.08, punch=.12),
         seg(c2, 4.6, .5, punch=.16, rgb=[14, .12]),
         seg(c1, 0, .5, speed=1.6, blur=.12, punch=.1), seg(c1, .6, .5, shake=[22, 7]),
         seg(c2, 6.3, 1.0, speed=.6),
         seg(c3, .1, 1.5, T("IT'S ABOUT THE FIT.", size=104), impact=.1, flash=.14, shake=[30, 6], punch=.2),
         seg(c4, .2, .5, flash=.06, punch=.14), seg(c4, 2.0, .5, punch=.14, rgb=[12, .12]),
         seg(c5, 1.0, 2.0, speed=.8, push=.1, blur=.12, flash=.1)] + END(),
 "v11": [seg(c4, 3.4, 1.2, T("NO FACE.", size=130, y=.5), speed=.7, push=.08, flash=.06),
         seg(c4, .2, .5, punch=.14, rgb=[12, .12]),
         seg(c3, 1.6, 1.0, T("STILL THE BEST\nDRESSED ONE HERE.", size=76), impact=.08, punch=.18, shake=[26, 6]),
         seg(c2, 3.0, .5, punch=.12), seg(c1, 0, .5, speed=1.6, blur=.1),
         seg(c2, 6.3, .9, speed=.6, rgb=[10, .1]),
         seg(c3, .1, 1.0, flash=.12, punch=.2, shake=[30, 6]),
         seg(c5, 3.0, 1.5, T("THE FIT DOES\nTHE TALKING.", size=84), push=.08),
         seg(c5, 4.8, .5, impact=.06, punch=.14)] + END(),
 "v12": [seg(c5, 1.0, 1.4, T("WHEN THE FIT\nIS THIS GOOD...", size=100, y=.46), speed=.8, push=.1, flash=.08),
         seg(c2, .2, .8, T("NOBODY ASKS WHO'S\nUNDER THE MASK.", size=74), punch=.12),
         seg(c2, 4.6, .5, rgb=[14, .12], punch=.16),
         seg(c1, .6, .5, shake=[22, 7]), seg(c2, 6.3, 1.0, speed=.6),
         seg(c3, .1, 1.2, impact=.1, flash=.14, shake=[30, 6], punch=.2),
         seg(c4, 2.0, .5, punch=.14, rgb=[12, .12]), seg(c4, 3.4, 1.0, speed=.7, push=.08),
         seg(c5, 4.8, .5, T("THEY ASK WHERE\nIT'S FROM.", size=80, at=0), impact=.06, punch=.14)] + END(),
}
def cues(segs):
    t, out = 0, []
    for i, s in enumerate(segs):
        fx = s.get("fx", {})
        if "impact" in fx: out += [{"sfx": "boom", "t": t, "gain": .9}, {"sfx": "subdrop", "t": t, "gain": .5}]
        elif "rgb" in fx: out.append({"sfx": "glitch", "t": t, "gain": .45})
        elif "blur" in fx or "speed" in s: out.append({"sfx": "whoosh", "t": max(0, t - .15), "gain": .5})
        else: out.append({"sfx": "hit", "t": t, "gain": .4})
        t += s["dur"]
    return round(t, 2), out
if __name__ == "__main__":
    work, outdir = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(outdir, exist_ok=True); os.chdir(work)
    for k, segs in EDITS.items():
        dur, cs = cues(segs)
        json.dump({"duration": dur, "cues": cs}, open(f"{k}_cues.json", "w"))
        subprocess.run(["python3", SK + "sfx.py", "mix", f"{k}_cues.json", f"{k}_mix.wav", "--music", "beat.wav"], check=True)
        edl = {"size": [1080, 1920], "fps": 30, "audio": f"{k}_mix.wav",
               "grade": {"contrast": 1.14, "saturation": .8, "brightness": -.04, "vignette": True, "grain": 7, "teal": .05}, "segments": segs}
        json.dump(edl, open(f"{k}_edl.json", "w"), indent=1)
        subprocess.run(["python3", SK + "edit.py", f"{k}_edl.json", f"{outdir}/{k}.mp4"], check=True)
        print(k, dur, "s")
