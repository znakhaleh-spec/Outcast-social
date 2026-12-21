"""OUTCAST format library: 18 different reel formats, all drawn by code (no AI video, no video tokens).

  python3 factory/tools/formats.py SPEC.json ID OUT.mp4          render one reel
  python3 factory/tools/formats.py SPEC.json ID OUT.png 3.2      one still at 3.2 s

A spec is {"fmt": <name>, "d": seconds, "bass": Hz, ...format params}. Optional "vo": [[at_seconds, "line"], ...]
and "voice" add a free local Kokoro voiceover (needs factory/tools/setup.sh). Every reel ends with a 2 s logo card.
Formats (see FORMATS at the bottom): thisorthat, kinetic, countdown, tierlist, swipe, flip, magazine, polaroid,
chat, colorflood, zoomthrough, marquee, checklist, mosaic, typewriter, glitch, meter, equation.
Garments come from reel-kit/garments.json, the real OUTCAST product cutouts."""
import sys, os, json, math, subprocess, tempfile, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "reel-kit"))
import reel  # noqa: E402
W, H, FPS, END = 1080, 1920, 30, 2.0
INTER = "/usr/share/fonts/opentype/inter/"
FONT = {"black": INTER + "Inter-Black.otf", "bold": INTER + "Inter-Bold.otf", "med": INTER + "Inter-Medium.otf",
        "mono": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf", "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"}
for k, v in list(FONT.items()):
    if not os.path.exists(v): FONT[k] = reel.font.path
C = {"black": (16, 16, 16), "white": (250, 250, 250), "cream": (228, 238, 243), "pink": (196, 172, 244), "sand": (160, 192, 214),
     "red": (64, 60, 232), "green": (110, 205, 80), "blue": (246, 132, 10), "grey": (60, 60, 60), "yellow": (40, 210, 250)}
SAFE_TOP, SAFE_BOT = 250, 1555   # 9:16 title-safe band (motion-design-skills/shot-composition): app UI covers top ~13% and bottom ~19%
col = lambda c: np.float32(C[c] if isinstance(c, str) else c)
GS = reel.garments()
NAME = {"hoodie_black_back": "black hoodie", "hoodie_black_front": "black hoodie", "hoodie_pink_back": "pink hoodie",
        "hoodie_sand_back": "sand hoodie", "tee_em_black_back": "em tee", "pants_front": "white sweats", "pants_back": "white sweats",
        "stay-different-back": "stay different tee", "stay-different-front": "stay different tee",
        **{f"shorts_{c}": f"{c} shorts" for c in ("black", "cream", "grey")}, **{f"cap_{c}": f"{c.replace('_', '/')} cap" for c in ("black", "black_red", "black_grey", "grey", "blue", "white", "red")}}

# ---------- drawing helpers (frames are float32 BGR, H x W x 3) ----------
ease = lambda u: 0 if u <= 0 else 1 if u >= 1 else 1 - (1 - u) ** 3
pop = lambda u: 0 if u <= 0 else 1 if u >= 1 else 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2
clamp = lambda u: max(0.0, min(1.0, u))
def solid(c): return np.zeros((H, W, 3), np.float32) + col(c)
_floors = {}
def floor(kind):
    if kind not in _floors:
        f = reel.floor(kind)[reel.PY * reel.S:(reel.PY + H) * reel.S, reel.PX * reel.S:(reel.PX + W) * reel.S]
        _floors[kind] = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    return _floors[kind].copy()

def garment(f, n, cx, cy, w, rot=0, sx=1.0, op=1.0, shadow=0.5):
    """Lay a garment cutout centred at cx, cy, w pixels wide. sx squashes it sideways (for flips)."""
    if op <= 0 or abs(sx) < 0.02 or w < 4: return
    gc, a, sh, gw = GS[n]
    k = w / gw; th = math.radians(-rot); c, s = math.cos(th), math.sin(th)
    A = np.float32([[c, -s], [s, c]]) @ np.float32([[k * abs(sx), 0], [0, k]])
    gh, gwid = a.shape; sc = np.float32([gwid / 2, gh / 2])
    half = int(k * max(1, abs(sx)) * math.hypot(gh, gwid) / 2) + 40
    x0, y0, x1, y1 = max(0, int(cx) - half), max(0, int(cy) - half), min(W, int(cx) + half), min(H, int(cy) + half)
    if x0 >= x1 or y0 >= y1: return
    def warp(im, dx=0, dy=0):
        M = np.hstack([A, (np.float32([cx + dx - x0, cy + dy - y0]) - A @ sc)[:, None]])
        return cv2.warpAffine(im, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    roi = f[y0:y1, x0:x1]
    if shadow: roi *= 1 - warp(sh, 12, 20)[..., None] * shadow * op
    al = warp(a)[..., None] * op
    roi[:] = roi * (1 - al) + warp(gc) * op

_txt = {}
def text_img(txt, size, fill="white", font="black", stroke=0, sfill="black", spacing=10, align="center"):
    key = (txt, size, str(fill), font, stroke, str(sfill), align)
    if key not in _txt:
        fnt = ImageFont.truetype(FONT[font], size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        b = [int(math.floor(v)) for v in d.multiline_textbbox((0, 0), txt, font=fnt, spacing=spacing, stroke_width=stroke, align=align)]
        im = Image.new("RGBA", (b[2] - b[0] + 8, b[3] - b[1] + 8)); dr = ImageDraw.Draw(im)
        rgb = lambda c: tuple(int(v) for v in col(c)[::-1])
        dr.multiline_text((4 - b[0], 4 - b[1]), txt, font=fnt, fill=rgb(fill), spacing=spacing, align=align,
                          stroke_width=stroke, stroke_fill=rgb(sfill))
        arr = np.asarray(im).astype(np.float32); arr[..., :3] = arr[..., 2::-1]   # to BGR
        _txt[key] = arr
    return _txt[key]

def put(f, img, cx, cy, op=1.0, scale=1.0, rot=0.0, anchor="c"):
    """Paste an RGBA (BGR order) image with its centre (or left edge if anchor='l') at cx, cy."""
    if op <= 0 or scale <= 0.01: return
    if scale != 1 or rot:
        h, w = img.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
        nw, nh = int(abs(M[0, 0]) * w + abs(M[0, 1]) * h) + 2, int(abs(M[1, 0]) * w + abs(M[1, 1]) * h) + 2
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
        img = cv2.warpAffine(img, M, (nw, nh), flags=cv2.INTER_LINEAR)
    h, w = img.shape[:2]; x = int(cx - (0 if anchor == "l" else w / 2)); y = int(cy - h / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1: return
    q = img[y0 - y:y1 - y, x0 - x:x1 - x]; a = q[..., 3:] / 255 * op
    f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - a) + q[..., :3] * a

def say(f, txt, cx, cy, size=78, fill="white", op=1.0, scale=1.0, font="black", stroke=None, **k):
    if stroke is None: stroke = 6 if fill == "white" else 0
    put(f, text_img(txt, size, fill, font, stroke, **k), cx, cy, op, scale)

def box(f, x0, y0, x1, y1, c, op=1.0, r=0):
    x0, y0, x1, y1 = int(max(0, x0)), int(max(0, y0)), int(min(W, x1)), int(min(H, y1))
    if x0 >= x1 or y0 >= y1 or op <= 0: return
    if not r:
        f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - op) + col(c) * op; return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.rectangle(m, (r, 0), (x1 - x0 - r, y1 - y0), 255, -1); cv2.rectangle(m, (0, r), (x1 - x0, y1 - y0 - r), 255, -1)
    for px, py in ((r, r), (x1 - x0 - r - 1, r), (r, y1 - y0 - r - 1), (x1 - x0 - r - 1, y1 - y0 - r - 1)): cv2.circle(m, (px, py), r, 255, -1, cv2.LINE_AA)
    a = (m[..., None] / 255.0 * op).astype(np.float32); f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - a) + col(c) * a

def seg(t, d):
    """Which d-second segment t is in, and how far into it (seconds)."""
    i = int(t // d); return i, t - i * d

# ---------- the 18 formats. Each takes (t, P) and returns a frame. ----------
def thisorthat(t, P):
    a, b = P["pair"]; f = solid(P.get("ca", "cream")); box(f, W / 2, 0, W, H, P.get("cb", "pink"))
    sl = ease(t / .5)
    garment(f, a, -300 + 570 * sl, 900, 500, -4); garment(f, b, W + 300 - 570 * sl, 900, 500, 4)
    box(f, W / 2 - 4, 0, W / 2 + 4, H, "black")
    say(f, P["title"], W / 2, 300, 92, scale=pop((t - .3) / .35))
    say(f, "1", 270, 1300, 140, "black", op=clamp((t - .6) * 4)); say(f, "2", 810, 1300, 140, "black", op=clamp((t - .6) * 4))
    v = ease((t - 2.5) / 2.2); pa = P.get("split", 47)
    if v > 0:
        box(f, 80, 1500, 1000, 1590, "white", .9, 20)
        box(f, 80, 1500, 80 + 920 * pa / 100 * v, 1590, "black", 1, 20)
        say(f, f"{round(pa * v)}%", 210, 1660, 56, "black"); say(f, f"{round((100 - pa) * v)}%", 870, 1660, 56, "black")
    say(f, P.get("ask", "comment 1 or 2"), W / 2, 1790, 64, op=clamp((t - 4.5) * 3))
    return f

def kinetic(t, P):
    words = P["words"]; i, u = seg(t, .5); i = min(i, len(words) - 1)
    inv = i % 2 == 1; f = solid("white" if inv else "black")
    g = P["garments"][i // 2 % len(P["garments"])]
    garment(f, g, W / 2, 1000, 980, 0, op=.22 if i < len(words) - 1 else .9, shadow=0)
    say(f, words[i], W / 2, 960 if i < len(words) - 1 else 330, 190, "black" if inv else "white", scale=1 + .5 * (1 - ease(u / .18)), stroke=0)
    return f

def countdown(t, P):
    f = solid((10, 10, 10))
    if t < 3:
        i, u = seg(t, 1); n = 3 - i
        cv2.ellipse(f, (W // 2, 900), (330, 330), -90, 0, 360 * (1 - u), col("pink").tolist(), 18, cv2.LINE_AA)
        say(f, str(n), W / 2, 900, 420, "white", scale=1.3 - .3 * ease(u / .25), stroke=0)
        say(f, P.get("title", "new drop in"), W / 2, 360, 80)
        return f
    u = t - 3; f = floor(P.get("bg", "tile")) * .6
    rays = np.zeros((H, W), np.float32)
    for k in range(12):
        a = math.radians(k * 30 + u * 25); cv2.line(rays, (W // 2, 900), (int(W / 2 + 2000 * math.cos(a)), int(900 + 2000 * math.sin(a))), 1.0, 120)
    f += cv2.GaussianBlur(rays, (0, 0), 30)[..., None] * 60
    garment(f, P["garment"], W / 2, 900, 900 * pop(u / .4), 3)
    f += 255 * max(0, 1 - u / .25)
    say(f, P["reveal"], W / 2, 1600, 96, scale=pop((u - .4) / .3))
    return f

def tierlist(t, P):
    f = solid("white"); say(f, P["title"], W / 2, 170, 70, "black")
    tiers = [("S", (90, 90, 245)), ("A", (90, 175, 250)), ("B", (110, 225, 250)), ("C", (140, 225, 150))]
    for r, (lab, c) in enumerate(tiers):
        y = 300 + r * 380; box(f, 40, y, 240, y + 360, c); box(f, 240, y, 1040, y + 360, (235, 235, 235))
        say(f, lab, 140, y + 180, 140, "black")
    for k, (n, tier, slot) in enumerate(P["items"]):
        u = (t - .6 - k * 1.0) / .45
        if u <= 0: continue
        y = 300 + tier * 380 + 180; x = 370 + slot * 260
        e = ease(u); garment(f, n, W / 2 + (x - W / 2) * e, 1700 + (y - 1700) * e, 230 * (1.6 - .6 * e), 0, shadow=.3)
    return f

def swipe(t, P):
    f = floor(P.get("bg", "wood")) * .85; cards = P["cards"]; i, u = seg(t, 1.4); i = min(i, len(cards) - 1)
    last = i == len(cards) - 1
    for j in range(min(len(cards) - 1, i + 1), i - 1, -1):
        n, keep = cards[j]; dx = rot = 0; op = 1
        if j == i and not last:
            e = ease((u - .7) / .6); dx = (1 if keep else -1) * 1300 * e; rot = (1 if keep else -1) * 25 * e
        elif j > i: dx, op = 0, .95
        img = np.zeros((1200, 860, 3), np.float32) + 255
        g = np.zeros((1200, 860, 3), np.float32) + col("cream")
        f2 = g; garment_card(f2, n)
        card = np.dstack([f2, np.full((1200, 860), 255, np.float32)])
        put(f, card, W / 2 + dx, 900 + abs(dx) * .1, op, 1.0, -rot)
        if j == i and (u > .35 or last):
            stamp = text_img("KEEP" if keep else "NOPE", 120, "green" if keep else "red", "black", 0)
            put(f, stamp, W / 2 + dx + (-180 if keep else 180), 520 + abs(dx) * .1, clamp((u - .35) * 4) if not last else 1, 1, 15 if keep else -15)
    say(f, P["title"], W / 2, 1640, 80)
    return f

def garment_card(f2, n):
    h, w = f2.shape[:2]; global W, H
    sw, sh_ = W, H; W, H = w, h
    try:
        garment(f2, n, w / 2, h / 2 - 40, 700, 0, shadow=.4)
        say(f2, NAME[n], w / 2, h - 110, 60, "black")
    finally:
        W, H = sw, sh_

def flip(t, P):
    f = floor(P.get("bg", "wood")) * .9
    spot = np.zeros((H, W), np.float32); cv2.circle(spot, (W // 2, 900), 560, 1, -1)
    f *= (.55 + .45 * cv2.GaussianBlur(spot, (0, 0), 120))[..., None]
    front, back = P["pair"]; T = max(0, t - .5); ph = math.pi * T / 2.4           # one half turn every 2.4 s
    sx = math.cos(ph); side = int(((ph + math.pi / 2) // math.pi)) % 2
    garment(f, back if side else front, W / 2, 900, 820, 0, sx=sx, shadow=.5)
    say(f, P["labels"][side], W / 2, 1600, 110, scale=1 + .2 * max(0, 1 - abs(sx) * 3))
    say(f, P["title"], W / 2, 260, 72, op=clamp(t * 3))
    return f

def magazine(t, P):
    f = solid(P.get("bgc", "pink")); z = 1 + .06 * t / 6
    say(f, "OUTCAST", W / 2, 230, int(205 * z), "white", stroke=0, font="black")
    garment(f, P["garment"], W / 2, 1000, 1000 * z, -3, shadow=.35)
    for k, line in enumerate(P["lines"]):
        side = k % 2; y = 700 + k * 260; op = clamp((t - .6 - k * .6) * 3)
        put(f, text_img(line, 58, "black", "black", 0, align="left"), 70 if not side else 690, y, op, anchor="l")
    say(f, P.get("issue", "WINTER 26  /  ISSUE 01"), W / 2, 420, 40, "black", font="mono", stroke=0)
    for k in range(34):                                                     # barcode
        if (k * 7) % 3: box(f, 820 + k * 5, 1660, 823 + k * 5, 1780, "black")
    say(f, P["cover"], W / 2, 1530, 84, op=clamp((t - 2.5) * 3), scale=pop((t - 2.5) / .35))
    return f

def polaroid(t, P):
    f = floor("wood")
    for k, (n, cap) in enumerate(P["shots"]):
        u = (t - .2 - k * 1.1) / .5
        if u <= 0: continue
        e = ease(u); rot = [-8, 6, -3, 9][k % 4]; x, y = [(380, 620), (720, 900), (420, 1200), (680, 1420)][k % 4]
        card = np.zeros((760, 640, 4), np.float32); card[..., :3] = 245; card[..., 3] = 255
        inner = floor("tile")[500:1100, 230:850].copy() * .95
        sw, sh_ = globals()["W"], globals()["H"]; globals()["W"], globals()["H"] = 620, 600
        try: garment(inner, n, 310, 300, 460, 0, shadow=.4)
        finally: globals()["W"], globals()["H"] = sw, sh_
        card[20:620, 10:630, :3] = inner
        ct = text_img(cap, 44, "black", "med", 0); ch, cw = ct.shape[:2]
        if cw < 620:
            a = ct[..., 3:] / 255; reg = card[650:650 + ch, 320 - cw // 2:320 - cw // 2 + cw, :3]; reg[:] = reg * (1 - a) + ct[..., :3] * a
        put(f, card, x, y - 900 * (1 - e), 1, .62 + .3 * (1 - e), rot + 20 * (1 - e))
    say(f, P["title"], W / 2, 230, 80)
    return f

def chat(t, P):
    f = solid((245, 242, 240)); box(f, 0, 0, W, 200, (255, 255, 255)); say(f, P.get("who", "dm"), W / 2, 120, 50, "black", font="bold")
    y = 330
    for k, (me, msg) in enumerate(P["msgs"]):
        at = .4 + k * 1.1
        if t < at: break
        img = text_img(msg, 52, "white" if me else "black", "med", 0); h, w = img.shape[:2]
        bw, bh = w + 70, h + 50; x0 = W - 60 - bw if me else 60
        s = pop((t - at) / .3)
        box(f, x0, y, x0 + bw * s, y + bh, (250, 130, 20) if me else (225, 225, 225), 1, 36)
        put(f, img, x0 + 35, y + bh / 2, clamp((t - at) * 6), anchor="l"); y += bh + 34
    u = t - (.4 + len(P["msgs"]) * 1.1)
    if u > 0:
        box(f, 0, 1100 + 700 * (1 - ease(u / .5)), W, H, "black")
        garment(f, P["garment"], W / 2, 1500 + 700 * (1 - ease(u / .5)), 650, -3, shadow=0)
    return f

def colorflood(t, P):
    steps = P["steps"]; i, u = seg(t, 1.5); i = min(i, len(steps) - 1)
    prev = steps[i - 1][1] if i else "black"; f = solid(prev)
    r = int(2300 * ease(u / .45)); cv2.circle(f, (W // 2, 960), r, col(steps[i][1]).tolist(), -1, cv2.LINE_AA)
    n = steps[i][0]; dark_bg = steps[i][1] in ("black",)
    garment(f, n, W / 2, 960, 880 * pop((u - .15) / .35), 0, shadow=.35)
    say(f, NAME[n], W / 2, 1620, 92, "white" if dark_bg else "black", op=clamp((u - .3) * 4), stroke=0)
    say(f, P["title"], W / 2, 260, 70, "white" if dark_bg else "black", stroke=0)
    return f

def zoomthrough(t, P):
    seq = P["garments"]; i, u = seg(t, 2.0); i = min(i, len(seq) - 1)
    f = floor(P.get("bg", "tile"))
    z = 1 + (u / 2.0) ** 3 * 9 if i < len(seq) - 1 else 1 + 4 * (1 - ease(u / .7))
    if i and i < len(seq) - 1: z = 1 + 4 * (1 - ease(u / .5)) + (max(0, u - 1) ** 3) * 9
    garment(f, seq[i], W / 2, 960 + (z - 1) * 120, 820 * z, 0, shadow=.5)
    f += 255 * max(0, 1 - u / .15) * (i > 0)
    say(f, P["words"][i], W / 2, 1650, 100, op=clamp((u - .2) * 5))
    return f

def marquee(t, P):
    f = solid(P.get("bgc", "black")); band = P.get("band", "STAY DIFFERENT  •  OUTCAST  •  ")
    strip = text_img(band * 3, 120, "black", "black", 0); sw = strip.shape[1] // 3
    def draw_band(y, ang, speed, c):
        layer = np.zeros((220, W * 2, 3), np.float32) + col(c); off = int((t * speed) % sw)
        ov = np.zeros((220, W * 2, 4), np.float32); x = -off
        while x < W * 2:
            h, w = strip.shape[:2]; xa, xb = max(0, x), min(W * 2, x + w)
            if xb > xa: ov[110 - h // 2:110 - h // 2 + h, xa:xb] = strip[:, xa - x:xb - x]
            x += sw
        a = ov[..., 3:] / 255; layer = layer * (1 - a) + ov[..., :3] * a
        put(f, np.dstack([layer, np.full(layer.shape[:2], 255, np.float32)]), W / 2, y, 1, 1, ang)
    draw_band(560, 9, 260, "pink")
    garment(f, P["garment"], W / 2, 980, 900, -2, shadow=.4)
    draw_band(1450, -7, -300, "white")
    say(f, P["title"], W / 2, 1800, 70, op=clamp((t - 1) * 3))
    return f

def checklist(t, P):
    f = solid("white"); say(f, P["title"], W / 2, 170, 84, "black")
    for k, (n, label) in enumerate(P["items"]):
        y = 330 + k * 120; at = .8 + k * 1.1
        box(f, 90, y - 35, 160, y + 35, "black", 1, 10); box(f, 97, y - 28, 153, y + 28, "white", 1, 8)
        put(f, text_img(label, 62, "black", "bold", 0), 200, y, 1, anchor="l")
        if t > at:
            e = clamp((t - at) / .2); pts = [(102, y), (120, y + 22), (160, y - 30)]
            cv2.line(f, pts[0], pts[1], col("green").tolist(), 14, cv2.LINE_AA)
            if e > .5: cv2.line(f, pts[1], (int(120 + 40 * (e - .5) * 2), int(y + 22 - 52 * (e - .5) * 2)), col("green").tolist(), 14, cv2.LINE_AA)
            spots = [(330, 1150, 560, -6), (760, 1180, 560, 5), (540, 1500, 330, 0), (800, 1560, 420, -8)]
            x, yy, w, r = spots[k % 4]; garment(f, n, x, yy, w * pop((t - at) / .35), r, shadow=.35)
    return f

def mosaic(t, P):
    f = solid("black"); full = floor(P.get("bg", "tile")); garment(full, P["garment"], W / 2, 960, 980, 0, shadow=.5)
    say(full, P["title"], W / 2, 1700, 90)
    n = 3; tw, th = W // n, H // n
    for r in range(n):
        for c in range(n):
            at = .3 + ((r * 7 + c * 5) % 9) * .25; u = clamp((t - at) / .4); sx = abs(math.cos(math.pi * u))
            x0, y0 = c * tw, r * th; tile = full[y0:y0 + th, x0:x0 + tw] if u > .5 else np.zeros((th, tw, 3), np.float32) + col("pink" if (r + c) % 2 else "black")
            w2 = max(1, int(tw * sx)); sq = cv2.resize(tile, (w2, th)); xs = x0 + (tw - w2) // 2
            f[y0:y0 + th, xs:xs + w2] = sq
            if u < 1 and u > 0: box(f, x0, y0, x0 + tw, y0 + 3, "black")
    return f

def typewriter(t, P):
    lines = P["text"]; f = solid(P.get("bgc", "white")); chars = int(max(0, t - .2) * 16)
    shown = lines[:chars]; done = chars >= len(lines)
    if not done or t < P.get("reveal_at", 5):
        cur = "|" if int(t * 2.5) % 2 or not done else " "
        img = text_img(shown + cur, 74, "black", "mono", 0, align="left", spacing=18)
        put(f, img, 80, 900, 1, anchor="l")
        return f
    u = t - P.get("reveal_at", 5); f = floor(P.get("bg", "wood"))
    garment(f, P["garment"], W / 2, 900, 880 * (1.25 - .25 * ease(u / 1.5)), 2, shadow=.5)
    say(f, P["punch"], W / 2, 1620, 96, scale=pop(u / .35))
    return f

def glitch(t, P):
    seq = P["garments"]; i, u = seg(t, .75); i = min(i, len(seq) - 1)
    f = floor(P.get("bg", "tile")) * .7; garment(f, seq[i], W / 2, 940, 900, (i % 3 - 1) * 4, shadow=.5)
    say(f, P["words"][min(i, len(P["words"]) - 1)], W / 2, 1640, 110)
    hit = u < .18; rng = np.random.default_rng(int(t * 30))
    if hit:
        s = int(30 * (1 - u / .18)) + 6
        f[..., 2] = np.roll(f[..., 2], s, 1); f[..., 0] = np.roll(f[..., 0], -s, 1)
        for _ in range(6):
            y = rng.integers(0, H - 80); h = rng.integers(20, 80); f[y:y + h] = np.roll(f[y:y + h], rng.integers(-120, 120), 1)
    f[::4] *= .82
    return f

def meter(t, P):
    items = P["items"]; i, u = seg(t, 2.0); i = min(i, len(items) - 1); n, val, lab = items[i]
    f = solid("black"); garment(f, n, W / 2, 680, 720 * pop(u / .3), 0, shadow=0)
    cx, cy, R = W // 2, 1540, 380
    cv2.ellipse(f, (cx, cy), (R, R), 180, 0, 180, col("grey").tolist(), 46, cv2.LINE_AA)
    v = val * ease((u - .2) / 1.0) + (4 * math.sin(t * 30) if val >= 100 and u > 1.2 else 0)
    cv2.ellipse(f, (cx, cy), (R, R), 180, 0, 180 * min(v, 100) / 100, col("pink" if val < 100 else "red").tolist(), 46, cv2.LINE_AA)
    a = math.pi * (1 + min(v, 104) / 100); cv2.line(f, (cx, cy), (int(cx + (R - 70) * math.cos(a)), int(cy + (R - 70) * math.sin(a))), (255, 255, 255), 14, cv2.LINE_AA)
    cv2.circle(f, (cx, cy), 26, (255, 255, 255), -1, cv2.LINE_AA)
    say(f, P["title"], W / 2, 160, 74); say(f, f"{int(min(v, 100))}", W / 2, 1720, 110, stroke=0)
    say(f, lab, W / 2, 1110, 64, "white", op=clamp((u - 1.0) * 4))
    return f

def equation(t, P):
    f = solid(P.get("bgc", "cream")); a, b, title = P["a"], P["b"], P["title"]
    ea, eb, ec = pop((t - .3) / .4), pop((t - 1.6) / .4), ease((t - 3.0) / .6)
    garment(f, a, 300 - 60 * ec, 560 + 120 * ec, 480 * ea * (1 + .5 * ec), -5 * (1 - ec), shadow=.35)
    say(f, "+", 540, 560, 160, "black", op=clamp((t - 1.2) * 4) * (1 - ec))
    garment(f, b, 790 - 250 * ec, 600 + 760 * ec, 260 * eb * (1 + .3 * ec), 5 * (1 - ec), shadow=.35)
    say(f, "=", 540, 1050, 160, "black", op=clamp((t - 2.4) * 4) * (1 - ec))
    say(f, title, W / 2, 200, 84, "black", stroke=0)
    say(f, P["result"], W / 2, 1780, 92, "black", stroke=0, op=clamp((t - 3.6) * 3), scale=pop((t - 3.6) / .35))
    return f

FORMATS = dict(thisorthat=thisorthat, kinetic=kinetic, countdown=countdown, tierlist=tierlist, swipe=swipe, flip=flip,
               magazine=magazine, polaroid=polaroid, chat=chat, colorflood=colorflood, zoomthrough=zoomthrough, marquee=marquee,
               checklist=checklist, mosaic=mosaic, typewriter=typewriter, glitch=glitch, meter=meter, equation=equation)

# ---------- render ----------
_logo = reel.logo(False).astype(np.float32); _logo[..., :3] = 255
_grain = [np.random.default_rng(k).normal(0, 3.0, (H, W, 1)).astype(np.float32) for k in range(6)]
def frame(P, T):
    body = P["d"] - END; fn = FORMATS[P["fmt"]]
    if T < body: f = fn(T, P)
    else:
        u = T - body; f = fn(body - .01 + u * .15, P); k = ease(u / .35)
        f = f * (1 - .65 * k); put(f, _logo, W / 2, 960, k); say(f, "link in bio", W / 2, 1200, 60, op=k)
    f += _grain[int(T * FPS) % 6]
    return f.clip(0, 255).astype(np.uint8)

def voice_track(P, total, sr_beat):
    from kokoro_onnx import Kokoro
    m = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/kokoro"))
    tts = Kokoro(os.path.join(m, "kokoro-v1.0.onnx"), os.path.join(m, "voices-v1.0.bin"))
    track = None
    for at, line in P["vo"]:
        a, sr = tts.create(line, voice=P.get("voice", "am_michael"), speed=1.05, lang="en-us")
        if track is None: track = np.zeros(int((total + 1) * sr), np.float32)
        i = int(at * sr); track[i:i + len(a)] += a[:len(track) - i]
    return np.clip(track * .95, -1, 1), sr

def render(P, out):
    total = P["d"]; ff = reel.imageio_ffmpeg.get_ffmpeg_exe()
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        snd, sr = reel.beat(total, P.get("bass", 49), P.get("calm", False))
        def wav(p, x, rate):
            with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes((x * 32767).astype("<i2").tobytes())
        wav(d + "/b.wav", snd, sr); ins = ["-i", d + "/b.wav"]; filt = []
        if P.get("vo"):
            v, vsr = voice_track(P, total, sr); wav(d + "/v.wav", v, vsr); ins += ["-i", d + "/v.wav"]
            filt = ["-filter_complex", "[1:a]volume=0.35[b];[2:a]volume=1.6[v];[b][v]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]"]
        p = subprocess.Popen([ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ins, *filt,
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                              "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(round(total * FPS)): p.stdin.write(frame(P, i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0, "ffmpeg failed"
    print("ok", out, total, "s", os.path.getsize(out), "bytes")



# ---------- formats from the 20 Dec viral research (factory/cache/research/2026-12-20-viral-swipe.md) ----------
def _plain(n, tint):
    """A generic, unbranded garment: the cutout's shape, flat colour, soft shading. Prints and logos are blurred away."""
    tint = tuple(tint); key = f"plain_{n}_{tint}"
    if key not in GS:
        gc, a, sh, gw = GS[n]
        lum = cv2.GaussianBlur(gc.mean(2) / np.maximum(a, 1e-3), (0, 0), 25)
        lum = (lum - lum.min()) / (lum.max() - lum.min() + 1e-6)
        shade = (.72 + .38 * lum)[..., None]
        GS[key] = ((col(tint) * shade).astype(np.float32) * a[..., None], a, sh, gw)
    return key

def versus(t, P):
    """'Imagine wearing a plain hoodie over this': a plain hoodie covers ours, then is pulled off to reveal the print."""
    f = floor(P.get("bg", "tile")) * .9; g = P["garment"]; plain = _plain(P.get("plain_of", "hoodie_black_front"), P.get("plain_col", (150, 150, 150)))
    T = P.get("pull", 2.6)
    if P.get("mode") == "split" and t < T + .6:
        box(f, W / 2 - 3, 0, W / 2 + 3, H, "white")
        garment(f, plain, 285, 900, 500, -3); garment(f, g, 795, 900, 500, 3)
        say(f, P.get("left", "other brands"), 285, 1300, 64, op=clamp(t * 4)); say(f, P.get("right", "outcast"), 795, 1300, 64, op=clamp((t - .6) * 4))
        say(f, P["title"], W / 2, 370, 76, op=clamp(t * 3))
        if t > T:   # the right side takes over the screen
            e = ease((t - T) / .6); f2 = floor(P.get("bg", "tile")) * .9; garment(f2, g, 795 - 255 * e, 900, 500 + 400 * e, 3 * (1 - e))
            f = f * (1 - e) + f2 * e
        return f
    garment(f, g, W / 2, 920, 900, 0, shadow=.5)
    if t < T + .5:
        e = ease((t - T) / .45); garment(f, plain, W / 2, 900 - 1500 * e, 960, -12 * e, shadow=.4)
    if t < T: say(f, P["title"], W / 2, 370, 78, op=clamp(t * 3))
    else:
        f += 255 * max(0, 1 - (t - T) / .18)
        say(f, P["reveal"], W / 2, 1480, 96, scale=pop((t - T - .2) / .35))
    return f

FORMATS["versus"] = versus

def drophype(t, P):
    """Drop / restock hype: hard cuts every `cut` seconds, punch zoom and shake on each cut, white flash, pinned headline."""
    seq = P["garments"]
    # pacing arc (beat-sync-editing): establish 1 s, develop 0.5 s, climax 0.25 s, then hold. 120 bpm so all on the beat grid.
    plan = P.get("cuts", [1.0, 1.0, .5, .5, .5, .5, .25, .25, .25, .25, 99]); acc = 0; i, u, cut = 0, t, 1
    for k, c in enumerate(plan):
        if t < acc + c: i, u, cut = k, t - acc, c; break
        acc += c
    n = seq[i % len(seq)]
    f = solid(P.get("bgc", "black")) if i % 2 else floor(P.get("bg", "tile")) * .55
    z = 1 + .35 * max(0, 1 - u / .18); rng = np.random.default_rng(i)
    sh = 18 * max(0, 1 - u / .2); dx, dy = rng.uniform(-sh, sh), rng.uniform(-sh, sh)
    garment(f, n, W / 2 + dx, 1000 + dy, 860 * z, rng.uniform(-6, 6), shadow=.5)
    if cut <= .25 or i == 0 or cut > 5: f += 255 * max(0, 1 - u / .08) * .8   # flash only on the climax cuts (one wow moment)
    box(f, 0, 270, W, 520, "black", .55)
    say(f, P["headline"], W / 2 + dx * .3, 395, 92, scale=1 + .08 * max(0, 1 - u / .15))
    st = P.get("stamp", "OUT NOW"); k = clamp((t - P.get("stamp_at", 1.0)) / .25)
    if k > 0:
        im = text_img(st, 120, "black", "black", 0); pad = np.zeros((im.shape[0] + 50, im.shape[1] + 80, 4), np.float32)
        pad[..., :3] = col(P.get("stampc", "yellow")); pad[..., 3] = 255
        y0, x0 = 25, 40; a = im[..., 3:] / 255; pad[y0:y0 + im.shape[0], x0:x0 + im.shape[1], :3] = pad[y0:y0 + im.shape[0], x0:x0 + im.shape[1], :3] * (1 - a) + im[..., :3] * a
        put(f, pad, W / 2, 1440, 1, (2.2 - 1.2 * pop(k)) if k < 1 else 1, -6)
    return f

def onlyone(t, P):
    """'The only X you'll ever need': calm hero shot. Slow push, a close look at the print, then front and back."""
    f = floor(P.get("bg", "wood")) * .8
    if "spot" not in _floors:
        spot = np.zeros((H, W), np.float32); cv2.circle(spot, (W // 2, 920), 600, 1, -1)
        _floors["spot"] = (.45 + .55 * cv2.GaussianBlur(spot, (0, 0), 140))[..., None]
    f *= _floors["spot"]
    back, front = P["back"], P.get("front"); a, b = P.get("beats", [3.0, 5.6])
    if t < a:                      # slow push on the back
        garment(f, back, W / 2, 960, 760 + 60 * t / a, 0, shadow=.5)
    elif t < b:                    # the close look: drift across the print
        u = (t - a) / (b - a); garment(f, back, W / 2 + 110 - 220 * u, 1080 + P.get("macro_dy", 0), P.get("macro_w", 1500), 0, shadow=0)
        f += 255 * max(0, 1 - (t - a) / .12) * .5
    else:                          # slow turn to the front and back again
        ph = math.pi * (t - b) / 2.2; sx = math.cos(ph); side = int(((ph + math.pi / 2) // math.pi)) % 2
        garment(f, (front or back) if side else back, W / 2, 960, 800, 0, sx=sx, shadow=.5)
    say(f, P["title"], W / 2, 340, 76, op=clamp(t * 1.5))
    for k, (at, line) in enumerate(P.get("notes", [])):
        op = clamp((t - at) * 2) * clamp((at + 2.2 - t) * 2)
        say(f, line, W / 2, 1490, 84, op=op, font="bold")
    return f

FORMATS.update(drophype=drophype, onlyone=onlyone)


def select(t, P):
    """WILDCARD: game-style character select. Three fits as playable characters, cursor hops, one gets picked, stat bars fill."""
    f = solid((24, 14, 10)); 
    for y in range(0, H, 60): box(f, 0, y, W, y + 2, (60, 40, 30))
    for x in range(0, W, 60): box(f, x, 0, x + 2, H, (60, 40, 30))
    cards = P["cards"]; pick = P.get("pick", 1); T = P.get("pick_at", 3.6)
    hops = P.get("hops", [0, 1, 2, 1, 0, 2, pick]); cur = hops[min(int(t / (T / len(hops))), len(hops) - 1)] if t < T else pick
    if t < T + .25: say(f, P.get("title", "SELECT YOUR FIT"), W / 2, 310, 96, "yellow", font="mono", stroke=0)
    if t < T: say(f, P.get("sub", "PLAYER 1"), W / 2, 405, 48, "white", font="mono", stroke=0, op=.5 + .5 * (int(t * 3) % 2))
    if t < T + .25:
        for k, (n, name, _) in enumerate(cards):
            x = 190 + k * 350; on = k == cur
            box(f, x - 160, 560, x + 160, 1160, "yellow" if on else (70, 50, 40), r=24)
            box(f, x - 150, 570, x + 150, 1150, (40, 26, 20), r=20)
            garment(f, n, x, 840, 280 * (1.08 if on else 1), 0, shadow=.3)
            say(f, name, x, 1080, 44, "yellow" if on else "white", font="mono", stroke=0)
        if t > T - .05: f += 255 * clamp(1 - (t - T) / .25) * .9
        say(f, "< PRESS TO SELECT >", W / 2, 1320, 52, "white", font="mono", stroke=0, op=(int(t * 2.5) % 2))
    else:
        u = t - T; n, name, stats = cards[pick]
        garment(f, n, W / 2, 870, 640 * (1 + .25 * clamp(1 - u / .4)), 0, shadow=.4)
        say(f, name, W / 2, 330, 110, "yellow", font="mono", stroke=0, scale=pop(u / .35))
        say(f, "SELECTED", W / 2, 440, 60, "white", font="mono", stroke=0, op=int(u * 4) % 2)
        for k, (label, val) in enumerate(stats):
            y = 1250 + k * 110; e = ease((u - .5 - k * .35) / .6)
            put(f, text_img(label, 50, "white", "mono", 0), 110, y, anchor="l")
            box(f, 470, y - 22, 970, y + 22, (70, 50, 40)); box(f, 470, y - 22, 470 + 500 * val / 100 * e, y + 22, "yellow")
            say(f, str(int(val * e)), 1020, y, 44, "white", font="mono", stroke=0)
    return f

def letter(t, P):
    """Timely: a typed 'Dear Santa' letter on paper. When a line that names a piece lands, that piece drops in below the letter."""
    f = solid((205, 225, 238)); L = 84
    box(f, 130, 160, 133, H - 120, (120, 120, 220))
    cps = P.get("cps", 22); t0 = .3; y = 300; shown_g, g_at = None, 0
    for k, (line, g) in enumerate(P["lines"]):
        n = int(max(0, t - t0) * cps)
        if n: put(f, text_img(line[:n], 50, (40, 40, 40), "mono", 0), 155, y, anchor="l")
        box(f, 70, y + 38, W - 70, y + 40, (170, 190, 205))
        done = t0 + len(line) / cps
        if g and t >= done: shown_g, g_at = g, done
        t0 = done + .35; y += L
    if P.get("hook") and (not shown_g or t - g_at < .2):
        say(f, P["hook"], W / 2, 1450, 72, "black", stroke=0, scale=pop(t / .3))
    if shown_g:
        u = t - g_at; garment(f, shown_g, W / 2, 1480 - 40 * (1 - ease(u / .4)), 640, -4, op=clamp(u * 5), shadow=.4)
    return f

FORMATS.update(select=select, letter=letter)


if __name__ == "__main__":
    P = json.load(open(sys.argv[1]))[sys.argv[2]]; out = sys.argv[3]
    if len(sys.argv) > 4: cv2.imwrite(out, frame(P, float(sys.argv[4]))); sys.exit()
    render(P, out)
