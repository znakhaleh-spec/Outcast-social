"""Rebuilds b03-b20 of the 20 Dec batch so every reel is a DIFFERENT format (user, 20 Dec: "dont make them the same
format find different ones"). b01 and b02 are already scheduled in Buffer and stay as they are.
Writes factory/specs/2026-12-20-formats.json (for factory/tools/formats.py) and updates factory/schedule.json."""
import json, os
HB, HF, HP, HS = "hoodie_black_back", "hoodie_black_front", "hoodie_pink_back", "hoodie_sand_back"
PF, PB, SB, SF, TE = "pants_front", "pants_back", "stay-different-back", "stay-different-front", "tee_em_black_back"

R = {  # id: (spec, caption)
 "b03": ({"fmt": "thisorthat", "d": 9, "bass": 57, "pair": [HB, HP], "title": "this or that?", "ca": "cream", "cb": "pink", "split": 46},
         "This or that? Comment 1 or 2.\n\n#thisorthat #streetwear #outcast"),
 "b04": ({"fmt": "flip", "d": 9, "bass": 45, "pair": [HF, HB], "labels": ["front", "back"], "title": "plain up front...",
          "vo": [[0.6, "Plain up front."], [3.0, "Then it turns around."]], "voice": "am_michael"},
         "Plain up front. Then it turns around.\n\n#backprint #streetwear #outcast"),
 "b05": ({"fmt": "tierlist", "d": 9, "bass": 52, "title": "ranking my own pieces",
          "items": [[HB, 0, 0], [SB, 0, 1], [HP, 1, 0], [TE, 1, 1], [HS, 2, 0], [PF, 3, 0]]},
         "Ranking my own pieces. Would you change the S tier?\n\n#tierlist #streetwear #outcast"),
 "b06": ({"fmt": "kinetic", "d": 8, "bass": 42, "garments": [HB, TE, HP],
          "words": ["NO", "LOGO", "ON", "THE", "FRONT", "ALL", "ON", "THE", "BACK", "OUTCAST"]},
         "No logo on the front. All on the back.\n\n#streetwear #minimal #outcast"),
 "b07": ({"fmt": "countdown", "d": 8, "bass": 50, "garment": HP, "title": "pink hoodie in", "reveal": "pink hoodie season", "bg": "tile"},
         "Pink hoodie season never ends.\n\n#pinkhoodie #streetwear #outcast"),
 "b08": ({"fmt": "chat", "d": 9, "bass": 48, "garment": HB, "who": "the group chat",
          "msgs": [[0, "where'd you get that hoodie"], [1, "outcast"], [0, "never heard of them"], [1, "exactly"]]},
         "Where'd you get that hoodie? Exactly.\n\n#streetwear #smallbrand #outcast"),
 "b09": ({"fmt": "swipe", "d": 9, "bass": 60, "title": "keep or nope?", "cards": [[PB, False], [TE, True], [HS, False], [HB, True]]},
         "Keep or nope? Swipe your own way in the comments.\n\n#fitcheck #streetwear #outcast"),
 "b10": ({"fmt": "magazine", "d": 8, "bass": 44, "garment": SB, "bgc": "sand", "cover": "stay different",
          "lines": ["the plain\nwhite tee", "that isn't", "the back\nsays it all"]},
         "Cover star: the plain white tee that isn't.\n\n#graphictee #streetwear #outcast"),
 "b11": ({"fmt": "polaroid", "d": 8, "bass": 49, "title": "late night drive fit",
          "shots": [[HB, "the hoodie"], [TE, "the tee"], [PF, "the sweats"], [SB, "the backup"]]},
         "Late night drive fit. Which piece are you grabbing?\n\n#nightfit #streetwear #outcast"),
 "b12": ({"fmt": "glitch", "d": 8, "bass": 41, "garments": [HB, TE, HS, HB, SB, HP, HB, TE],
          "words": ["not", "for", "everyone", "stay", "different", "or", "don't", "outcast"]},
         "Not for everyone.\n\n#streetwear #darkwear #outcast"),
 "b13": ({"fmt": "typewriter", "d": 9, "bass": 55, "bgc": "white", "garment": HP, "reveal_at": 4.5,
          "text": "pov: you wore\npink to school\nand everyone\nasked where\nit's from", "punch": "be honest. would you?",
          "vo": [[4.6, "Be honest. Would you?"]], "voice": "af_heart"},
         "POV: you wore pink to school. Would you?\n\n#pov #pinkhoodie #outcast"),
 "b14": ({"fmt": "colorflood", "d": 8, "bass": 46, "title": "pick your colour", "steps": [[HB, "black"], [HS, "sand"], [HP, "pink"], [SB, "cream"]]},
         "Black, sand or pink. Pick your colour.\n\n#hoodie #streetwear #outcast"),
 "b15": ({"fmt": "equation", "d": 8, "bass": 58, "a": HS, "b": PF, "title": "the quiet fit", "result": "= loud back, quiet fit"},
         "Sand hoodie plus white sweats. Quiet fit, loud back.\n\n#outfitideas #streetwear #outcast"),
 "b16": ({"fmt": "zoomthrough", "d": 8, "bass": 51, "garments": [HB, SB, HS], "words": ["look closer", "closer", "outcast"]},
         "Look closer. The detail is on the back.\n\n#streetwear #backprint #outcast"),
 "b17": ({"fmt": "checklist", "d": 9, "bass": 54, "title": "small brand starter pack",
          "items": [[HB, "a hoodie nobody has"], [SB, "a tee with a message"], [PF, "clean white sweats"], [TE, "one dark tee"]]},
         "Small brand starter pack. How many do you have?\n\n#starterpack #smallbrand #outcast"),
 "b18": ({"fmt": "meter", "d": 9, "bass": 47, "title": "drip meter",
          "items": [[TE, 72, "clean"], [HS, 88, "dangerous"], [HB, 100, "off the charts"]],
          "vo": [[0.3, "Drip meter."], [4.2, "Dangerous."], [6.2, "Off the charts."]], "voice": "am_michael"},
         "Drip meter. Rate it yourself, be harsh.\n\n#fitcheck #streetwear #outcast"),
 "b19": ({"fmt": "mosaic", "d": 8, "bass": 43, "garment": HP, "title": "pink, but dark", "bg": "tile"},
         "Pink, but make it dark.\n\n#pinkhoodie #streetwear #outcast"),
 "b20": ({"fmt": "marquee", "d": 8, "bass": 50, "garment": TE, "bgc": "black", "title": "the no-effort tee"},
         "The tee you wear when you don't try.\n\n#graphictee #streetwear #outcast"),
}
NICE = {"thisorthat": "this or that vote", "flip": "turntable flip", "tierlist": "tier list", "kinetic": "kinetic type",
        "countdown": "countdown drop", "chat": "group chat", "swipe": "keep or nope swipe", "magazine": "magazine cover",
        "polaroid": "polaroid drop", "glitch": "glitch cuts", "typewriter": "POV typewriter", "colorflood": "colour flood",
        "equation": "fit equation", "zoomthrough": "zoom through", "checklist": "starter pack checklist", "meter": "drip meter",
        "mosaic": "tile mosaic", "marquee": "marquee bands"}
assert len({v[0]["fmt"] for v in R.values()}) == 18, "every reel must be a different format"
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
json.dump({k: v[0] for k, v in R.items()}, open(f"{root}/factory/specs/2026-12-20-formats.json", "w"), indent=1)
plan = json.load(open(f"{root}/factory/schedule.json"))
for it in plan:
    if it["id"] in R and it["status"] == "pending":
        spec, cap = R[it["id"]]
        it.update(format=NICE[spec["fmt"]], voice=spec.get("voice"), caption=cap, file=f"factory/out/2026-12-20-formats/{it['id']}.mp4")
json.dump(plan, open(f"{root}/factory/schedule.json", "w"), indent=1)
print("18 formats written; schedule.json updated")
