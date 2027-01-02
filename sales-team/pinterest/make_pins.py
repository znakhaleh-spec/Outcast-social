#!/usr/bin/env python3
"""OUTCAST Pinterest pins: 12 x 1000x1500 JPG. Code only, real product images only.

  python3 make_pins.py <kit> <work> [out]

kit    folder holding garments.png, garments.json, cutouts/, logo-card.jpg (the reel-kit)
work   temp folder for cleaned cutouts and HTML
out    where the pins go (default: this folder)
Needs Pillow, numpy, Node with Playwright + Chromium, and the Inter font.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

KIT, WORK = map(os.path.abspath, sys.argv[1:3])
OUT = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(WORK, exist_ok=True)

# ---------- cutout cleaning ----------
def box(a, r):
    for ax in (0, 1):
        p = np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)]).cumsum(ax); n = p.shape[ax]
        a = (p.take(range(2 * r + 1, n), ax) - p.take(range(n - 2 * r - 1), ax)) / (2 * r + 1)
    return a

# The supplied cutouts have ragged, bitten outlines. These follow the same garment edge as clean lines.
HOODIE = [(312,3),(585,3),(610,38),(630,76),(652,100),(692,138),(722,185),(748,250),(772,320),(828,505),(882,695),(895,730),(894,815),(806,840),(790,802),(765,766),(740,733),(721,655),
  (714,735),(703,800),(688,830),(560,826),(330,826),(201,830),(195,795),(188,740),(182,665),(163,733),(136,768),(112,806),(98,840),(6,815),(6,725),(18,690),(78,500),(133,320),(155,260),(180,203),(205,157),(238,118),(272,92),(294,48)]
TEE = [(352,5),(395,27),(450,35),(500,28),(548,5),(580,9),(620,32),(700,64),(800,142),(893,223),(850,288),(798,372),(755,374),(708,370),(703,410),(706,600),(712,850),(560,853),(330,853),(180,850),(184,600),(191,410),
  (188,371),(107,374),(60,300),(8,230),(105,139),(200,64),(280,31),(320,6)]

def smooth(im, sigma=8, up=2, inset=5, cut=.52, poly=None, skip=()):
    """Round off a wavy cutout edge and drop its pale halo. The print and fabric are untouched."""
    pad = 30
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad)); big.paste(im, (pad, pad)); im = big
    a = im.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    core = a
    if poly:
        k = Image.new("L", im.size); ImageDraw.Draw(k).polygon([(x + pad, y + pad) for x, y in poly], fill=255)
        a, core = k, Image.fromarray(np.minimum(np.asarray(k), np.asarray(core)))
    dd = ImageDraw.Draw(core)
    for x, y, r in skip: dd.ellipse((x + pad - r, y + pad - r, x + pad + r, y + pad + r), fill=0)
    core = core.filter(ImageFilter.MinFilter(2 * inset + 1))
    # bleed clean inner colour outwards under the new edge
    rgb = np.asarray(im.convert("RGB")).astype(float); m = np.asarray(core).astype(float) / 255
    out = rgb * m[..., None]; have = m.copy()
    for r in (2, 4, 8, 16, 32, 64):
        num = np.stack([box(rgb[..., c] * m, r) for c in range(3)], -1)
        den = box(m, r)
        new = (have == 0) & (den > .01)
        out[new] = num[new] / den[new][:, None]; have[new] = 1
    size = (im.width * up, im.height * up)
    col = Image.fromarray(out.clip(0, 255).astype("uint8")).resize(size, Image.LANCZOS)
    al = a.resize(size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(sigma * up))
    al = al.point(lambda v: int(max(0, min(255, (v / 255 - cut) * 255 * 9 + 128))))
    col.putalpha(al.filter(ImageFilter.GaussianBlur(.8)))
    return col.crop(al.getbbox())

def fix_shorts(im, dark):
    """The flat drawing's cutout has bites in the side seams: refill them and redraw the outline."""
    a = np.asarray(im.getchannel("A")) > 128
    px = np.asarray(im.convert("RGB")).copy(); h, w = a.shape
    body = tuple(int(v) for v in np.median(px[int(h * .4):int(h * .5), int(w * .2):int(w * .4)].reshape(-1, 3), 0))
    base = Image.new("RGB", im.size, body); base.paste(im.convert("RGB"), (0, 0), im.getchannel("A"))
    mask = im.getchannel("A").point(lambda v: 255 if v > 128 else 0); d = ImageDraw.Draw(mask)
    ys = [int(h * t) for t in (.30, .44)]; bot = int(h * .985)
    def edge(y, right):
        x = np.where(a[y])[0]; return int(x.max() if right else x.min())
    d2 = ImageDraw.Draw(base); line = (0, 0, 0) if dark else (18, 18, 18)
    for right in (False, True):
        ref = np.array([[y, edge(y, right)] for y in range(int(h * .28), int(h * .44), 5)])
        s, c = np.polyfit(ref[:, 0], ref[:, 1], 1)
        lim = w - 1 if right else 0
        f = lambda y: min(lim, s * y + c) if right else max(lim, s * y + c)
        top, inx = int(h * .30), int(w * (.93 if right else .07))
        xb = f(h - 1)
        poly = [(inx, top), (f(top), top), (xb, h - 1), (inx, h - 1)]
        off = [(f(top), top), (xb, h - 1), (lim, h - 1), (lim, top)]
        d.polygon(poly, fill=255); d.polygon([off[0], off[1], off[2], off[3]], fill=0)
        sg = -1 if right else 1
        strip = [(f(top) + sg * 62, top), (f(top), top), (xb, h - 1), (xb + sg * 62, h - 1)]
        d2.polygon(strip, fill=body)
        d2.line([(f(top) + sg * 3, top), (xb + sg * 3, h - 1)], fill=line, width=7)
    for x0, x1 in ((0, .485), (.515, 1)): d2.line([(w * x0 + 3, h - 4), (w * x1, h - 4)], fill=line, width=7)
    if not dark:  # white sliver left between the legs
        q = np.asarray(base).copy(); z = q.min(-1) > 246; z[:int(h * .55)] = False; z[:, :int(w * .45)] = False; z[:, int(w * .55):] = False
        z = np.asarray(Image.fromarray((z * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 0
        k = np.asarray(mask).copy(); k[z] = 0; mask = Image.fromarray(k)
    if dark:  # white specks left on the hem of the black pair, outside the leg logo
        p = np.asarray(base).copy(); lum = p.mean(-1); keep = np.zeros((h, w), bool)
        keep[int(h * .76):int(h * .87), int(w * .68):int(w * .92)] = True
        p[(lum > 45) & ~keep] = body; base = Image.fromarray(p)
    base = base.convert("RGBA"); base.putalpha(mask.filter(ImageFilter.GaussianBlur(1)))
    return base

def assets():
    sheet = Image.open(f"{KIT}/garments.png").convert("RGBA")
    for n, (x, y, w, h) in json.load(open(f"{KIT}/garments.json")).items():
        g = sheet.crop((x, y, x + w, y + h))
        if n == "hoodie_black_front": continue  # its chest print is unreadable in the source, so it is not used
        if n.startswith("hoodie"): g = smooth(g, 5, poly=HOODIE, skip=[(174, 725, 34), (727, 728, 32)])
        elif n.startswith("tee"): g = smooth(g, 4, poly=TEE, skip=[(190, 366, 24), (706, 368, 24)])
        else: g = smooth(g, 8 if n.startswith("stay") else 5)
        g.save(f"{WORK}/{n}.png")
    for f in os.listdir(f"{KIT}/cutouts"):
        im = Image.open(f"{KIT}/cutouts/{f}").convert("RGBA")
        if f.startswith("shorts"): im = fix_shorts(im, "black" in f)
        else:
            if "white" in f:  # same photo template as the grey cap: line the two up and borrow its clean outline
                ref = Image.open(f"{KIT}/cutouts/cap_grey.png").convert("RGBA"); q = np.asarray(im.convert("L")).astype(float)
                t = np.asarray(ref.convert("L")).astype(float)[330:690, 280:740]; t = t < 60
                _, ox, oy = max((((q[330 + y:690 + y, 280 + x:740 + x] < 60) == t).mean(), x, y) for x in range(26) for y in range(19))
                im = im.crop((ox, oy, ox + ref.width, oy + ref.height)); im.putalpha(ref.getchannel("A")); print("white cap offset", ox, oy)
            im = smooth(im, 3, inset=3)
        im.save(f"{WORK}/{f}")
    lg = Image.open(f"{KIT}/logo-card.jpg").convert("L").crop((184, 232, 890, 494))
    lg = lg.resize((lg.width * 3, lg.height * 3), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.2))
    lg = lg.point(lambda v: int(max(0, min(255, (v - 118) * 6 + 128))))
    for n, c in (("logo_white", (255, 255, 255)), ("logo_black", (14, 14, 14))):
        o = Image.new("RGBA", lg.size, c + (0,)); o.putalpha(lg); o.save(f"{WORK}/{n}.png")

# ---------- layout helpers ----------
def im(n, x, y, w, r=0, sh=1):
    """x, y = centre in pin pixels, w = width, r = degrees"""
    s = f"filter:drop-shadow(0 {int(22*sh)}px {int(26*sh)}px rgba(0,0,0,.34)) drop-shadow(0 4px 5px rgba(0,0,0,.22));" if sh else ""
    return f'<img src="{n}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:translate(-50%,-50%) rotate({r}deg);{s}">'
def tx(t, x, y, size, col, w=900, ls=-.03, lh=.9, right=False, extra=""):
    p = f"right:{x}px;text-align:right" if right else f"left:{x}px"
    return f'<div style="{p};top:{y}px;font-size:{size}px;color:{col};font-weight:{w};letter-spacing:{ls}em;line-height:{lh};{extra}">{t}</div>'
def sm(t, x, y, col, size=36, right=False): return tx(t, x, y, size, col, 600, -.01, 1.2, right)
def logo(c, x, y, w): return f'<img src="logo_{c}.png" style="left:{x}px;top:{y}px;width:{w}px">'

K, W = "#0e0e0e", "#ffffff"
PINS = [
 # 1 black hoodie
 ("#b9bcbd", tx("STAY<br>DIFFERENT.", 52, 56, 157, K, ls=-.015) + im("hoodie_black_back", 500, 862, 960) + sm("Classic Hoodie, black", 58, 1406, K, 42)),
 # 2 pink hoodie, tonal, oversized crop
 ("#8f2f4c", im("hoodie_pink_back", 575, 505, 1080, -7) + tx("Soft pink.<br>Loud back.", 56, 1106, 134, W, 800, lh=1.06) + sm("Classic Hoodie", 62, 1412, W, 42)),
 # 3 sand hoodie with giant word
 ("#33291f", tx("SAND", 44, 36, 328, "#d8ccb0") + im("hoodie_sand_back", 500, 830, 900, 3) + logo("white", 56, 1352, 260) + sm("Classic Hoodie", 56, 1390, W, 42, True)),
 # 4 three hoodies cascading
 ("#e4e5e6", im("hoodie_sand_back", 640, 385, 680, 5) + im("hoodie_pink_back", 370, 740, 680, -5) + im("hoodie_black_back", 630, 1095, 680, 4)
    + tx("Pick<br>your<br>side.", 48, 56, 100, K, 850) + logo("black", 44, 1376, 240)),
 # 5 white tee, back statement
 ("#c8351f", tx("The statement<br>is on the back.", 54, 64, 122, W, 800) + im("stay-different-back", 500, 870, 930, -3) + sm("Stay Different Tee", 58, 1406, W, 42)),
 # 6 black graphic tee
 ("#9fb0b8", im("tee_em_black_back", 500, 570, 910) + tx("NEVER<br>FIT IN.", 52, 1072, 178, K, ls=-.015) + sm("Minimal Original Tee", 58, 1406, K, 42)),
 # 7 front / back split
 (W, '<div style="left:0;top:0;width:1000px;height:750px;background:#1d1d1f"></div><div style="left:0;top:750px;width:1000px;height:750px;background:#a9a69f"></div>'
    + im("stay-different-front", 640, 395, 670) + im("stay-different-back", 360, 1125, 670)
    + tx("Quiet<br>front.", 48, 60, 100, W, 800) + tx("Loud<br>back.", 48, 1260, 104, K, 800, right=True)),
 # 8 shorts, three colours stacked
 ("#5a6650", im("shorts_grey", 700, 330, 500, 5) + im("shorts_cream", 312, 725, 500, -5) + im("shorts_black", 690, 1150, 500, 5)
    + tx("Baggy<br>on<br>purpose.", 48, 60, 92, W, 850) + sm("Baggy Shorts", 52, 1406, W, 42)),
 # 9 cap hero
 ("#e8e6e3", tx("Top<br>it off.", 44, 44, 260, "#d3202f") + im("cap_black_red", 500, 930, 880) + sm("Classic Cap, black and red", 58, 1406, K, 42)),
 # 10 seven caps
 ("#e2b13c", tx("Seven caps.<br>One you.", 50, 58, 144, K, 850)
    + "".join(im(n, x, y, 300, sh=.6) for n, x, y in (("cap_black", 325, 555), ("cap_white", 675, 555), ("cap_blue", 175, 865),
      ("cap_black_red", 500, 865), ("cap_grey", 825, 865), ("cap_red", 325, 1175), ("cap_black_grey", 675, 1175))) + sm("Classic Cap", 56, 1406, K, 42)),
 # 11 full fit, worn order
 ("#7d8288", tx("FULL FIT.", 48, 44, 192, W, ls=-.015) + im("pants_back", 640, 1096, 350) + im("hoodie_black_back", 640, 580, 690) + im("cap_black", 205, 1010, 320, -7)
    + sm("Cap<br>Hoodie<br>Sweatpants", 56, 1290, W, 44)),
 # 12 flat lay
 ("#b5673a", im("hoodie_sand_back", 440, 465, 820, -8) + im("shorts_black", 670, 1015, 500, 7) + im("cap_black_grey", 235, 1045, 340, -10)
    + tx("Weekend,<br>sorted.", 50, 1290, 104, W, 850)),
]
CSS = """*{margin:0;box-sizing:border-box}body{width:1000px;height:1500px;overflow:hidden;position:relative;font-family:'Inter Display','Inter'}
body>*{position:absolute;white-space:nowrap}.l{inset:0;background:radial-gradient(120% 80% at 25% 10%,rgba(255,255,255,.16),transparent 60%),linear-gradient(170deg,transparent 55%,rgba(0,0,0,.14))}"""
JS = """const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1500}});
for(let i=1;i<=+process.argv[2];i++){const n=String(i).padStart(2,'0');await p.goto('file://'+process.argv[1+0].replace(/[^/]*$/,'')+'pin-'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[1].replace(/[^/]*$/,'')+'pin-'+n+'.png'})}await b.close()})()"""

if __name__ == "__main__":
    assets()
    for i, (bg, body) in enumerate(PINS, 1):
        open(f"{WORK}/pin-{i:02d}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}"><div class="l"></div>{body}</body>')
    open(f"{WORK}/shot.js", "w").write(JS)
    env = dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"], text=True).strip())
    subprocess.run(["node", f"{WORK}/shot.js", str(len(PINS))], check=True, env=env)
    cs = Image.new("RGB", (4 * 420 + 20, 3 * 620 + 20), (245, 245, 245))
    for i in range(len(PINS)):
        p = Image.open(f"{WORK}/pin-{i+1:02d}.png").convert("RGB"); p.save(f"{OUT}/pin-{i+1:02d}.jpg", quality=92, subsampling=0, optimize=True)
        cs.paste(p.resize((400, 600), Image.LANCZOS), (20 + i % 4 * 420, 20 + i // 4 * 620))
    cs.save(f"{OUT}/contact-sheet.jpg", quality=90)
    print("ok", len(PINS))
