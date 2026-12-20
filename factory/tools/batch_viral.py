"""Adds s01 (38 s retention story) and the 12 evidence-backed reels (v01-v12, 20 Dec viral research) to factory/schedule.json.
4 formats x 3 videos. IG Dec 22-25, 3 a day; TikTok Dec 24-27, 3 a day (max 3 TikTok a day).
The older b13-b20 IG slots move to Dec 26-29 and every unsent b03-b20 TikTok slot moves after the new ones."""
import json, os
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAGS = "#streetwear #outcast"
V = {  # id: (format, caption, real footage?)
 "v01": ("plain vs ours reveal", "Imagine wearing a plain hoodie over this.\n\n#hoodie #backprint " + TAGS, False),
 "v02": ("drop hype", "Hardest hoodies we've made. Out now, link in bio.\n\n#newdrop #hoodie " + TAGS, False),
 "v03": ("the only X you'll ever need", "The only black hoodie you'll ever need.\n\n#blackhoodie #oversized " + TAGS, False),
 "s01": ("retention story (hook > loops > payoff)", "Nobody knows his name. The back says it anyway.\n\n#streetwear #masked #hoodie #outcast", True),
 "v10": ("outfit over looks skit", "It's not about your face. It's about the fit.\n\n#fitcheck #masked " + TAGS, True),
 "v04": ("plain vs ours reveal", "Why wear plain when this exists?\n\n#pinkhoodie " + TAGS, False),
 "v05": ("drop hype", "Every colour back in stock. Link in bio.\n\n#restock #hoodie " + TAGS, False),
 "v06": ("the only X you'll ever need", "The only white tee you'll ever need.\n\n#whitetee #graphictee " + TAGS, False),
 "v11": ("outfit over looks skit", "No face. Still the best dressed one here.\n\n#fitcheck #whitehoodie " + TAGS, True),
 "s02": ("retention story (hook > loops > payoff)", "Why would a brand make its logo this small? Watch till the back.\n\n#streetwear #hoodie #minimal #outcast", False),
 "v07": ("plain vs ours reveal", "What other brands make vs what we make.\n\n#graphictee #smallbrand " + TAGS, False),
 "v08": ("drop hype", "The tee everyone asked about. Live on Etsy, link in bio.\n\n#newdrop #graphictee " + TAGS, False),
 "v09": ("the only X you'll ever need", "The only sand hoodie you'll ever need.\n\n#hoodie #neutrals " + TAGS, False),
 "s03": ("retention story (hook > loops > payoff)", "Pick one. Comment your number.\n\n#streetwear #hoodie #whatsyourpick #outcast", False),
 "v12": ("outfit over looks skit", "When the fit is this good nobody asks who's under the mask.\n\n#fitcheck #masked " + TAGS, True),
 "s04": ("retention story (hook > loops > payoff)", "One pair of white sweats, four fits. Which one are you?\n\n#outfitideas #whitesweats #streetwear #outcast", False),
}
import datetime as dt
def slots(day0, n, per_day, hours):
    out = []; d = dt.date(2026, 12, day0)
    while len(out) < n:
        for h in hours[:per_day]:
            if len(out) < n: out.append(f"{d.isoformat()}T{h:02d}:00:00+04:00")
        d += dt.timedelta(days=1)
    return out
allp = json.load(open(f"{root}/factory/schedule.json")); prev = {x["id"]: x for x in allp}
plan = [x for x in allp if x["id"][0] == "b"]
ig, tt = slots(22, len(V), 3, [12, 16, 21]), slots(24, 60, 3, [12, 16, 21])
new = [{"id": k, "format": f, "file": f"factory/out/2026-12-21-story/{k}.mp4" if k[0] == "s" else f"factory/out/2026-12-20-viral/{k}.mp4", "caption": c, "dueAt": ig[i], "dueAt_tiktok": tt[i],
        "status": "pending", "posts": {}, "aiGenerated": not real, "note": "20 Dec viral research, factory/cache/research/2026-12-20-viral-swipe.md"}
       for i, (k, (f, c, real)) in enumerate(V.items())]
for x in new:   # keep what is already in Buffer
    o = prev.get(x["id"], {})
    if o.get("posts"): x.update(posts=o["posts"], status=o["status"], asset=o.get("asset"), dueAt=o["dueAt"])
old_ig = slots(28, 8, 2, [12, 21]); later_tt = tt[len(V):]; j = 0
for x in plan:
    if x["id"] in [f"b{n}" for n in range(13, 21)]: x["dueAt"] = old_ig[int(x["id"][1:]) - 13]
    if x["id"] >= "b03" and "tiktok" not in x.get("posts", {}): x["dueAt_tiktok"] = later_tt[j]; j += 1
json.dump(new + plan, open(f"{root}/factory/schedule.json", "w"), indent=1, ensure_ascii=False)
print("schedule: 12 new +", len(plan), "old")
