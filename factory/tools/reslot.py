"""Content plan of 21 Dec (factory/plan/content-plan.md): Instagram 2 a day (12:00, 21:00) + a weekly wildcard at 16:00,
TikTok max 3 a day. Re-slots every item not yet in Buffer, in ORDER below. Items already in Buffer keep their times.
b03-b20 (old graphic reels, ~120 views on IG) are parked: not reposted to TikTok, b13-b20 not posted."""
import json, os, datetime as dt
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = f"{root}/factory/schedule.json"; S = json.load(open(P)); byid = {x["id"]: x for x in S}
NEW = [  # id, format, file, caption, real footage?
 ("t01", "timely: Dear Santa letter", "factory/out/2026-12-21-week/t01.mp4",
  "Dear Santa, this year I don't want what everyone else has.\n\nSale ends Jan 5, link in bio.\n\n#christmas #streetwear #hoodie #outcast", False),
 ("w01", "WILDCARD: character select", "factory/out/2026-12-21-week/w01.mp4",
  "Select your fit. Who are you picking: Shadow, Rose or Dune?\n\n#streetwear #hoodie #gamer #outcast", False)]
for i, f, file, cap, real in NEW:
    if i not in byid:
        x = {"id": i, "format": f, "file": file, "caption": cap, "dueAt": "", "dueAt_tiktok": "", "status": "pending", "posts": {}, "aiGenerated": not real}
        S.append(x); byid[i] = x
FIXED_IG = {"t01": "2026-12-24T21:00:00+04:00", "w01": "2026-12-25T16:00:00+04:00"}
ORDER_IG = ["v11", "s02", "v05", "v12", "s03", "v06", "s04", "v07", "v08", "v09"]
ORDER_TT = ["t01", "s01", "v10", "w01", "v04", "v11", "s02", "v05", "v12", "s03", "v06", "s04", "v07", "v08", "v09"]
def gen(day, hours):
    d = dt.date(2026, 12, day)
    while True:
        for h in hours: yield f"{d.isoformat()}T{h:02d}:00:00+04:00"
        d += dt.timedelta(days=1)
taken = set(FIXED_IG.values()); ig = gen(24, [12, 21])
for i, t in FIXED_IG.items():
    if "instagram" not in byid[i]["posts"]: byid[i]["dueAt"] = t
for i in ORDER_IG:
    if "instagram" in byid[i]["posts"]: continue
    t = next(ig)
    while t in taken: t = next(ig)
    byid[i]["dueAt"] = t; taken.add(t)
tt = gen(25, [12, 16, 21])
for i in ORDER_TT:
    if "tiktok" not in byid[i]["posts"]: byid[i]["dueAt_tiktok"] = next(tt)
for x in S:
    if x["id"][0] == "b" and x["id"] not in ("b01", "b02") and x["status"] != "parked":
        x["status"] = "parked"; x["note"] = "parked 21 Dec: old graphic format, ~120 views on IG. Not reposted (content plan)."
json.dump(S, open(P, "w"), indent=1, ensure_ascii=False)
for x in S:
    if x["status"] != "parked": print(x["id"], x["status"], x["dueAt"][5:16], x["dueAt_tiktok"][5:16])
