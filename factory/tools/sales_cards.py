"""Story / WhatsApp status cards (1080x1920 PNG) for the sales push. Real product cutouts only, text in the safe band.
python3 factory/tools/sales_cards.py factory/sales/cards"""
import sys, os, cv2, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import formats as F
out = sys.argv[1]; os.makedirs(out, exist_ok=True); W = F.W
def bg(kind="tile", dark=.55): return F.floor(kind) * dark
def foot(f, txt="link in bio  ·  OUTCAST on Etsy"): F.box(f, 90, 1440, W - 90, 1530, "black", .75, r=24); F.say(f, txt, W / 2, 1485, 44, stroke=0)
cards = {}
f = bg(); F.say(f, "THE FULL FIT", W / 2, 330, 110); F.say(f, "hoodie  ·  sweats  ·  cap", W / 2, 440, 50, stroke=0)
F.garment(f, "pants_front", W / 2, 1110, 330); F.garment(f, "hoodie_black_front", W / 2, 810, 500); F.garment(f, "cap_black", W / 2, 575, 250, shadow=.3)
foot(f); cards["01_full_fit"] = f
f = bg("wood"); F.say(f, "PICK ONE", W / 2, 330, 120); F.say(f, "(answer in the poll)", W / 2, 440, 46, stroke=0)
for k, n in enumerate(["hoodie_black_back", "hoodie_pink_back", "hoodie_sand_back"]): F.garment(f, n, 200 + k * 340, 900, 380)
for k, t in enumerate(["BLACK", "PINK", "SAND"]): F.say(f, t, 200 + k * 340, 1160, 52)
foot(f); cards["02_pick_hoodie"] = f
f = bg(); F.say(f, "7 COLOURS.", W / 2, 320, 110); F.say(f, "ONE CAP.", W / 2, 430, 110)
caps = ["cap_black", "cap_red", "cap_blue", "cap_grey", "cap_white", "cap_black_red", "cap_black_grey"]
for k, n in enumerate(caps): r, c = divmod(k, 3); x = 220 + c * 320 if r < 2 else 380 + (k - 6) * 320 + 160; F.garment(f, n, x, 690 + r * 260, 290, shadow=.3)
foot(f); cards["03_caps"] = f
f = bg("wood"); F.say(f, "BAGGY SHORTS", W / 2, 330, 104); F.say(f, "black  ·  cream  ·  grey", W / 2, 440, 50, stroke=0)
for k, n in enumerate(["shorts_black", "shorts_cream", "shorts_grey"]): F.garment(f, n, 200 + k * 340, 900, 320)
foot(f); cards["04_shorts"] = f
f = F.solid("black"); F.say(f, "HOW TO ORDER", W / 2, 330, 100, "yellow", stroke=0)
for k, t in enumerate(["1.  tap the link", "2.  pick colour + size", "3.  checkout on Etsy", "questions?  DM me"]): F.say(f, t, W / 2, 620 + k * 170, 64, stroke=0)
F.garment(f, "stay-different-back", W / 2, 1330, 360, shadow=.2); cards["05_how_to_order"] = f
f = bg(); F.say(f, "SALE ON NOW", W / 2, 330, 116); F.say(f, "ends 5 January", W / 2, 445, 56, stroke=0)
F.garment(f, "stay-different-back", 330, 860, 460, rot=-6); F.garment(f, "hoodie_sand_back", 760, 900, 480, rot=5)
foot(f); cards["06_sale_jan5"] = f
for n, f in cards.items(): cv2.imwrite(f"{out}/{n}.png", np.clip(f, 0, 255).astype(np.uint8))
print("ok", len(cards))
