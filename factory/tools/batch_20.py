"""Writes the 20-reel batch of 20 Dec 2026: specs for reel-kit/voice_reel.py plus the posting plan.
Six formats: 1 flat lay, 2 quick cuts, 3 dark close-ups, 4 numbered combos (the 4 test formats),
5 voiced question, 6 voiced front/back reveal. Garment names come from reel-kit/garments.json only."""
import json, os
HB, HF, HP, HS = "hoodie_black_back", "hoodie_black_front", "hoodie_pink_back", "hoodie_sand_back"
PF, PB, SB, SF, TE = "pants_front", "pants_back", "stay-different-back", "stay-different-front", "tee_em_black_back"
NAME = {HB: "black hoodie", HP: "pink hoodie", HS: "sand hoodie", TE: "em tee", PF: "white sweats", SB: "stay different tee"}

def flat(top, bottom, bg, l1, l2, bass, r=5):
    ps = [{"n": top, "x": 500, "y": 640, "w": 960, "r": r}, {"n": bottom, "x": 640, "y": 1500, "w": 520, "r": -9}]
    return {"bass": bass, "shots": [
        {"d": 4, "bg": bg, "ps": ps, "a": [520, 760, 1.35], "b": [540, 980, 1.02], "txt": l1, "ty": 1010},
        {"d": 3, "bg": bg, "ps": ps, "a": [470, 560, 1.9], "b": [540, 600, 1.65], "txt": l2, "ty": 1250},
        {"d": 3, "bg": bg, "ps": ps, "a": [540, 960, 1.12], "b": [540, 960, 1], "logo": True}]}

def cuts(bg, hook, items, bass):
    col = [{"n": HB, "x": 420, "y": 560, "w": 820, "r": 8}, {"n": PB, "x": 800, "y": 1330, "w": 470, "r": -14}, {"n": SB, "x": 330, "y": 1400, "w": 680, "r": -8}]
    sh = [{"d": 3, "bg": bg, "ps": col, "a": [540, 960, 1.25], "b": [540, 960, 1.03], "txt": hook}]
    for n, label, w in items:
        sh.append({"d": 1.5, "bg": bg, "ps": [{"n": n, "x": 540, "y": 900, "w": w, "r": 6}], "a": [540, 960, 1.2], "b": [540, 960, 1.05], "txt": label})
    sh.append({"d": 2.5, "bg": bg, "ps": col, "a": [540, 960, 1.12], "b": [540, 960, 1], "logo": True})
    return {"bass": bass, "shots": sh}

def dark(main, second, bass):
    ps = [{"n": main, "x": 500, "y": 640, "w": 960, "r": 5}, {"n": PF, "x": 640, "y": 1500, "w": 520, "r": -9}]
    return {"bass": bass, "calm": True, "shots": [
        {"d": 2, "bg": "tile", "ps": ps, "a": [380, 520, 2], "b": [600, 560, 2], "dark": 0.45},
        {"d": 2, "bg": "tile", "ps": ps, "a": [600, 1250, 1.8], "b": [560, 1450, 1.8], "dark": 0.45},
        {"d": 2, "bg": "tile", "ps": [{"n": second, "x": 540, "y": 900, "w": 1150, "r": -8}], "a": [540, 1000, 1.5], "b": [540, 820, 1.5], "dark": 0.45},
        {"d": 3, "bg": "tile", "ps": ps, "a": [540, 960, 1.12], "b": [540, 960, 1], "dark": 0.4, "logo": True}]}

def combos(title, tops, bass, bg="paper"):
    sh = []
    for i, t in enumerate(tops):
        sh.append({"d": 2.5, "bg": bg, "ps": [{"n": t, "x": 540, "y": 760, "w": 800}, {"n": PF, "x": 540, "y": 1390, "w": 370, "at": 0.5}],
                   "b": [540, 960, 1.04], "txt": f"{title}\n{i+1}. {NAME[t].split()[0]}", "ty": 270})
    grid = [{"n": HB, "x": 540, "y": 560, "w": 640}, {"n": HP, "x": 300, "y": 1290, "w": 520}, {"n": HS, "x": 780, "y": 1290, "w": 520}]
    sh.append({"d": 2.5, "bg": bg, "ps": grid, "a": [540, 960, 1.12], "b": [540, 960, 1], "logo": True})
    return {"bass": bass, "shots": sh}

def grid4(title, four, bass):
    pos = [(285, 640), (795, 640), (285, 1240), (795, 1240)]
    ps = [{"n": n, "x": x, "y": y, "w": 430, "at": i * 0.5} for i, (n, (x, y)) in enumerate(zip(four, pos))]
    return {"bass": bass, "shots": [
        {"d": 5.5, "bg": "paper", "ps": ps, "b": [540, 960, 1.05], "txt": title, "ty": 270, "numbers": True},
        {"d": 2.5, "bg": "paper", "ps": [dict(p, at=0) for p in ps], "a": [540, 960, 1.12], "b": [540, 960, 1], "logo": True}]}

def voiced(lines, bass, bg="tile"):
    """lines: list of (garment layout, camera a, camera b, spoken line). The last one is the logo shot."""
    sh = []
    for i, (ps, a, b, vo) in enumerate(lines):
        s = {"d": 2.5, "bg": bg, "ps": ps, "a": a, "b": b, "vo": vo, "ty": 1680}
        if i == len(lines) - 1:
            s.update(logo=True, bg="tile")
        sh.append(s)
    return {"bass": bass, "shots": sh}

one = lambda n, w=820, r=0: [{"n": n, "x": 540, "y": 800, "w": w, "r": r}]
fit = lambda n: [{"n": n, "x": 540, "y": 700, "w": 780}, {"n": PF, "x": 540, "y": 1330, "w": 360, "at": 0.3}]
trio = [{"n": HB, "x": 300, "y": 620, "w": 520, "r": -4}, {"n": HP, "x": 790, "y": 620, "w": 520, "r": 4}, {"n": HS, "x": 540, "y": 1240, "w": 560}]

R = {}   # id: (format, spec, caption, voice)
R["b01"] = ("1 flat lay", flat(HB, PF, "wood", "made for the ones\nwho skip the trend", "you know who\nyou are", 47),
            "Made for the ones who skip the trend. Link in bio.\n\n#streetwear #smallbrand #outcast", None)
R["b02"] = ("5 voiced question", voiced([(trio, [540, 900, 1.0], [540, 900, 1.08], "Be honest. Which one would you steal?"),
            (fit(HB), [540, 900, 1.15], [540, 960, 1.02], "The black one?"), (fit(HP), [540, 900, 1.15], [540, 960, 1.02], "The pink one?"),
            (trio, [540, 960, 1.05], [540, 960, 1.0], "Tell me in the comments.")], 53, "paper"),
            "Be honest. Which one would you steal?\n\n#streetwear #hoodie #outcast", "af_heart")
R["b03"] = ("4 numbered combos", combos("same sweats", [HS, HB, HP], 57),
            "Same sweats, different mood. Drop your number.\n\n#outfitideas #streetwear #outcast", None)
R["b04"] = ("6 voiced reveal", voiced([(one(HF, 900), [540, 800, 1.3], [540, 820, 1.05], "Looks simple from the front."),
            (one(HB, 900), [540, 700, 1.6], [540, 800, 1.1], "Then you see the back."),
            (one(HB, 900), [500, 560, 2.0], [540, 640, 1.6], "That print does the talking."),
            ([{"n": HF, "x": 330, "y": 900, "w": 560, "r": -5}, {"n": HB, "x": 760, "y": 900, "w": 560, "r": 5}], [540, 940, 1.08], [540, 960, 1.0], "Outcast.")], 45),
            "Simple from the front. Then you see the back.\n\n#streetwear #blackhoodie #outcast", "am_michael")
R["b05"] = ("2 quick cuts", cuts("wood", "small brand\nstarter pack", [(HB, "the hoodie", 980), (TE, "the tee", 960), (PF, "the sweats", 760)], 52),
            "Small brand starter pack. Which piece first?\n\n#streetwear #smallbrand #outcast", None)
R["b06"] = ("3 dark close-ups", dark(HB, TE, 42), "After dark.\n\n#streetwear #allblack #outcast", None)
R["b07"] = ("1 flat lay", flat(HP, PF, "tile", "pink hoodie season\nnever ends", "and that's fine", 50, -4),
            "Pink hoodie season never ends.\n\n#streetwear #pinkhoodie #outcast", None)
R["b08"] = ("5 voiced question", voiced([(one(HB, 900), [540, 800, 1.2], [540, 820, 1.02], "Hoodie or tee tonight?"),
            (one(TE, 940, -6), [540, 820, 1.2], [540, 860, 1.02], "Or the tee?"),
            ([{"n": HB, "x": 320, "y": 820, "w": 560, "r": -4}, {"n": TE, "x": 770, "y": 820, "w": 560, "r": 4}], [540, 900, 1.05], [540, 900, 1.0], "Tell me below.")], 48),
            "Hoodie or tee tonight? Tell me below.\n\n#streetwear #fitcheck #outcast", "am_michael")
R["b09"] = ("4 numbered combos", grid4("build your fit.\npick a number", [HS, TE, HB, SB], 60),
            "Build your fit. Drop a number.\n\n#outfitideas #streetwear #outcast", None)
R["b10"] = ("6 voiced reveal", voiced([(one(SF, 900), [540, 800, 1.3], [540, 820, 1.05], "Plain white tee?"),
            (one(SB, 900), [540, 700, 1.6], [540, 800, 1.1], "Not quite."),
            ([{"n": SF, "x": 330, "y": 900, "w": 560, "r": -5}, {"n": SB, "x": 760, "y": 900, "w": 560, "r": 5}], [540, 940, 1.08], [540, 960, 1.0], "Stay different.")], 44),
            "Plain white tee? Not quite. Link in bio.\n\n#streetwear #graphictee #outcast", "af_heart")
R["b11"] = ("2 quick cuts", cuts("tile", "late night\ndrive fit", [(HB, "black hoodie", 980), (TE, "em tee", 960), (PF, "white sweats", 760)], 49),
            "Late night drive fit. Which piece are you grabbing?\n\n#streetwear #nightfit #outcast", None)
R["b12"] = ("3 dark close-ups", dark(HS, SB, 41), "Look closer.\n\n#streetwear #hoodie #outcast", None)
R["b13"] = ("5 voiced question", voiced([(fit(HP), [540, 860, 1.15], [540, 900, 1.02], "Would you wear pink to school?"),
            (one(HP, 900), [520, 640, 1.8], [540, 720, 1.4], "Be honest."),
            (fit(HP), [540, 960, 1.05], [540, 960, 1.0], "Yes or no?")], 55, "wood"),
            "Would you wear pink to school? Be honest.\n\n#streetwear #pinkhoodie #outcast", "af_heart")
R["b14"] = ("1 flat lay", flat(HS, PF, "paper", "sand on white", "quiet fit,\nloud back", 46),
            "Sand on white. Quiet fit, loud back.\n\n#streetwear #neutrals #outcast", None)
R["b15"] = ("4 numbered combos", combos("pick one", [HP, HS, HB], 58, "paper"),
            "Pick one. You can only keep one.\n\n#outfitideas #streetwear #outcast", None)
R["b16"] = ("6 voiced reveal", voiced([(one(HF, 900), [540, 800, 1.3], [540, 820, 1.05], "Front."),
            (one(HB, 900), [540, 700, 1.6], [540, 800, 1.1], "Back."),
            ([{"n": HF, "x": 330, "y": 900, "w": 560, "r": -5}, {"n": HB, "x": 760, "y": 900, "w": 560, "r": 5}], [540, 940, 1.08], [540, 960, 1.0], "Which side are you showing off?")], 51, "wood"),
            "Front or back, which side are you showing off?\n\n#streetwear #hoodie #outcast", "am_michael")
R["b17"] = ("2 quick cuts", cuts("wood", "no logo on\nthe chest", [(HF, "plain front", 980), (HB, "loud back", 980), (SB, "same idea", 960)], 54),
            "No logo on the chest. It's all on the back.\n\n#streetwear #backprint #outcast", None)
R["b18"] = ("5 voiced question", voiced([(fit(HB), [540, 860, 1.15], [540, 900, 1.02], "Rate this fit out of ten."),
            (one(HB, 900), [500, 600, 1.9], [540, 700, 1.5], "Be harsh."),
            (fit(HB), [540, 960, 1.05], [540, 960, 1.0], "Numbers in the comments.")], 47),
            "Rate this fit out of ten. Be harsh.\n\n#streetwear #fitcheck #outcast", "am_michael")
R["b19"] = ("3 dark close-ups", dark(HP, HB, 43), "Pink, but make it dark.\n\n#streetwear #pinkhoodie #outcast", None)
R["b20"] = ("1 flat lay", flat(TE, PF, "wood", "the tee you wear\nwhen you don't try", "and still win", 50, -6),
            "The tee you wear when you don't try.\n\n#streetwear #graphictee #outcast", None)

SLOTS = ["2026-12-20T23:00:00+04:00", "2026-12-21T16:00:00+04:00"] + [
    f"2026-12-{d}T{h}:00+04:00" for d in (22, 23, 24, 25, 26) for h in ("12:00", "14:00", "16:00", "21:00")]
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(os.path.dirname(here))
json.dump({k: v[1] for k, v in R.items()}, open(f"{root}/factory/specs/2026-12-20-batch.json", "w"), indent=1)
plan = [{"id": k, "format": v[0], "voice": v[3], "file": f"factory/out/2026-12-20-batch/{k}.mp4", "caption": v[2], "dueAt": SLOTS[i],
         "status": "pending", "posts": {}} for i, (k, v) in enumerate(R.items())]
json.dump(plan, open(f"{root}/factory/schedule.json", "w"), indent=1)
print(len(plan), "reels;", plan[0]["dueAt"], "to", plan[-1]["dueAt"])
