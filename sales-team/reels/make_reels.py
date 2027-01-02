"""Three one-product OUTCAST reels, drawn by code from real product cutouts (no AI video).
python3 make_reels.py ID out.mp4        render      (IDs: cap, newyear, shorts)
python3 make_reels.py ID out.png 3.2    one still
FACTORY = checkout of claude/robot-factory, CUTS = folder of cleaned cutouts."""
import os, sys, glob, math
S = "/tmp/claude-0/s/370041570061/scratchpad"
FACTORY = os.environ.get("FACTORY", S + "/factory"); CUTS = os.environ.get("CUTS", S + "/pinwork")
sys.path.insert(0, FACTORY + "/factory/tools")
import cv2, numpy as np, formats as F
from formats import W, H, C, say, box, garment, solid, ease, pop, clamp, put, text_img

def load(n, maxw=1500):
    c = cv2.imread(f"{CUTS}/{n}.png", cv2.IMREAD_UNCHANGED); s = maxw / c.shape[1]
    if s < 1: c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    w = c.shape[1]; g = cv2.copyMakeBorder(c, 70, 70, 70, 70, cv2.BORDER_CONSTANT, value=(0,)*4).astype(np.float32)
    a = cv2.GaussianBlur(cv2.erode(g[..., 3], np.ones((3, 3))), (0, 0), 1) / 255
    F.GS[n] = (g[..., :3] * a[..., None], a, cv2.GaussianBlur(a, (0, 0), 16) * .6, w)
CAPS = ["cap_black_red", "cap_white", "cap_blue", "cap_red", "cap_grey", "cap_black_grey", "cap_black"]
RED, SUN, ICE = (72, 52, 232), (70, 190, 255), (214, 196, 178)

def endcard(f, u, bg, fg, line):
    k = ease(u / .3); f = f * (1 - k) + solid(bg) * k
    s = pop(u / .35)
    say(f, "Search on Etsy", W/2, 700, 62, fg, k, font="bold", stroke=0)
    img = text_img("OutcastClothings", 96, fg, "black", 0); put(f, img, W/2, 830, k, s)
    lw = img.shape[1] * ease((u - .3) / .4); box(f, W/2 - lw/2, 905, W/2 + lw/2, 917, fg, k)
    say(f, line, W/2, 1040, 62, fg, k, font="bold", stroke=0)
    return f

def head(f, t, hair=True):
    """A plain cartoon head; the hair is a tangle that never sits still."""
    ink = (16, 16, 16); im = f.clip(0, 255).astype(np.uint8).copy()
    if hair:
        r = np.random.default_rng(int(t * 10))
        for i in range(46):
            th = math.pi * (1.03 + .94 * i / 45); x0, y0 = 540 + 215 * math.cos(th), 1120 + 235 * math.sin(th)
            L = 120 + 95 * abs(math.sin(i * 2.3)); q = [(x0, y0)]
            for j in range(1, 6):
                w = 26 * math.sin(j * 1.9 + i * 1.7) + r.uniform(-9, 9)
                q.append((x0 + math.cos(th) * L * j / 5 - math.sin(th) * w, y0 + math.sin(th) * L * j / 5 + math.cos(th) * w))
            cv2.polylines(im, [np.int32(q)], False, ink, 13, cv2.LINE_AA)
    cv2.ellipse(im, (540, 1160), (225, 285), 0, 0, 360, (172, 200, 226), -1, cv2.LINE_AA); cv2.ellipse(im, (540, 1160), (225, 285), 0, 0, 360, ink, 10, cv2.LINE_AA)
    blink = 3 if (t % 1.7) > 1.58 else 17
    for x in (460, 620): cv2.ellipse(im, (x, 1200), (15, blink), 0, 0, 360, ink, -1, cv2.LINE_AA)
    if hair: cv2.ellipse(im, (540, 1345), (50, 22), 0, 200, 340, ink, 10, cv2.LINE_AA)
    else: cv2.ellipse(im, (540, 1300), (60, 34), 0, 15, 165, ink, 10, cv2.LINE_AA)
    return im.astype(np.float32)

def cap(t):
    D = 2.0
    if t < 3.5:
        f = solid("cream"); on = t > D; k = clamp((t - D + .25) / .25)
        f = head(f, t, hair=not on)
        if k > 0:
            hit = max(0, 1 - (t - D) / .3) if on else 0
            garment(f, "cap_black_red", W/2, 1010 - 1500 * (1 - k ** 2) + 18 * hit, 590, 0, shadow=.25)
            if hit: f = np.roll(f, int(16 * hit * math.sin(t * 70)), 0)
        if not on: say(f, "hair not\nlistening today?", W/2, 420, 104, "black", stroke=0)
        else: say(f, "fixed.", W/2, 400, 190, "black", stroke=0, scale=pop((t - D) / .3))
        return f
    if t < 6:
        u = (t - 3.5) / 2.5; f = solid(SUN)
        garment(f, "cap_black_red", W/2, 920, 860 + 70 * u, -3 + 3 * u, shadow=.35)
        say(f, "The Classic Cap", W/2, 370, 104, "black", stroke=0, scale=pop((t - 3.5) / .3))
        say(f, "flat brim.\nstar and globe up front.", W/2, 1465, 62, "black", stroke=0, font="bold", op=clamp((t - 4.2) * 4)); return f
    i = min(int((t - 6) / .4), 6); u = (t - 6) - i * .4; bgs = [(235, 235, 235), (60, 60, 60), (40, 200, 250), (196, 172, 244), "cream", (90, 170, 235), "cream"]
    f = solid(bgs[i]); dark = i in (1,); n = ["cap_black", "cap_white", "cap_blue", "cap_red", "cap_grey", "cap_black_grey", "cap_black_red"][i]
    garment(f, n, W/2, 960, 900 * (1 + .08 * max(0, 1 - u / .12)), 0, shadow=.35)
    say(f, "7 colours", W/2, 390, 130, "white" if dark else "black", stroke=0); return f

def newyear(t):
    if t < 1.5:
        f = solid("black"); say(f, "new year,\nnew me?", W/2, 860, 176 , stroke=0, scale=1 + .05 * t); return f
    if t < 2.5:
        u = t - 1.5; f = solid("white"); say(f, "no.", W/2, 880, 420, "black", stroke=0, scale=1 + .5 * max(0, 1 - u / .15)); return f
    if t < 4.5:                                      # the print is the answer
        u = (t - 2.5) / 2; f = solid(RED); w = 2050 - 1230 * ease((u - .35) / .65) if u > .35 else 2050
        k = (w - 820) / 1230; garment(f, "stay-different-back", W/2, 960 + 640 * k, w, 0, shadow=.35); return f
    u = t - 4.5; f = solid(RED); ph = math.pi * clamp((u - .7) / .8); sx = math.cos(ph)
    e = .5 - .5 * math.cos(ph)
    garment(f, "stay-different-front" if sx < 0 else "stay-different-back", W/2, 960, 820 + 20 * e, 0, sx=sx if abs(sx) > .03 else .03, shadow=.35)
    say(f, "same me.\nbetter tee.", W/2, 370, 112, stroke=0, scale=pop(u / .3))
    say(f, "The Stay Different Tee", W/2, 1470, 66, stroke=0, font="bold", op=clamp((u - .4) * 4)); return f

RNG = np.random.default_rng(4); FL = np.stack([RNG.uniform(0, W, 170), RNG.uniform(0, H, 170), RNG.uniform(5, 17, 170), RNG.uniform(260, 620, 170)], 1)
def shorts(t):
    if t < 2:
        f = solid(ICE); im = f.astype(np.uint8).copy()
        for x, y, r, v in FL: cv2.circle(im, (int((x + 40 * math.sin(t * 2 + y)) % W), int((y + v * t) % (H + 40)) - 20), int(r), (255, 255, 255), -1, cv2.LINE_AA)
        f = im.astype(np.float32); say(f, "january\nin most places", W/2, 860, 118, "black", stroke=0); return f
    if t < 5:
        u = t - 2; im = solid(SUN).astype(np.uint8).copy(); R = 330 * min(1, pop(u / .4))
        for k in range(16):
            a = k * math.pi / 8 + t * .25; p = [(W/2 + math.cos(a + d) * r, 1000 + math.sin(a + d) * r) for d, r in ((-.09, 400), (.09, 400), (.09, 1500), (-.09, 1500))]
            cv2.fillPoly(im, [np.int32(p)], (110, 212, 255), cv2.LINE_AA)
        f = im.astype(np.float32); y = 980 - 1300 * (1 - ease((u - .5) / .35))
        if u > .5: garment(f, "shorts_black", W/2, y, 800, -2 + 2 * math.sin(t * 3), shadow=.3)
        say(f, "january\nin Dubai", W/2, 395, 128, "black", stroke=0, scale=1 + .1 * max(0, 1 - u / .15))
        say(f, "The Baggy Shorts", W/2, 1470, 78, "black", stroke=0, op=clamp((u - .9) * 4)); return f
    u = t - 5; i = min(int(u / .5), 2); v = u - i * .5
    f = solid([SUN, (196, 172, 244), (120, 90, 40)][i]); fg = "white" if i == 2 else "black"
    garment(f, ["shorts_black", "shorts_cream", "shorts_grey"][i], W/2, 980, 840 * (1 + .08 * max(0, 1 - v / .12)), 0, shadow=.35)
    say(f, ["black.", "bone.", "grey."][i], W/2, 390, 170, fg, stroke=0); return f

REELS = {"cap": (cap, 11, 58, "black", "white", "The Classic Cap", CAPS), "newyear": (newyear, 9, 52, "black", "white", "The Stay Different Tee", ["stay-different-back", "stay-different-front"]),
         "shorts": (shorts, 8.5, 63, "black", "white", "The Baggy Shorts", ["shorts_black", "shorts_cream", "shorts_grey"])}
if __name__ == "__main__":
    fn, d, bass, bg, fg, line, need = REELS[sys.argv[1]]; out = sys.argv[2]
    for n in need: load(n)
    def frame(P, T, end=2.0):
        f = fn(min(T, d - end - 1e-3))
        if T >= d - end: f = endcard(f, T - (d - end), bg, fg, line)
        return (f + F._grain[int(T * F.FPS) % 6] * .5).clip(0, 255).astype(np.uint8)
    F.frame = frame
    if len(sys.argv) > 3:
        ts = [float(x) for x in sys.argv[3].split(",")]; cv2.imwrite(out, np.hstack([cv2.resize(frame(None, x), (432, 768), interpolation=cv2.INTER_AREA) for x in ts]))
    else: F.render({"d": d, "bass": bass}, out)
