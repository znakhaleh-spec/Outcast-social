"""python3 reel.py reels.json ID out.mp4        render one reel (1080x1920, 30 fps, original beat)
python3 reel.py reels.json ID out.png 1.8    one still
Needs: numpy pillow opencv-python-headless imageio-ffmpeg. x/y are canvas pixels from the top left, w is garment width."""
import glob
import sys, json, math, os, subprocess, tempfile, wave
import numpy as np, cv2, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, S = 1080, 1920, 30, 2            # S: the floor and garments are drawn at 2x so close-ups stay sharp
PX, PY = 270, 480                           # spare floor around the canvas for camera moves
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = ["/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]
font = ImageFont.truetype(next(f for f in FONTS if os.path.exists(f)), 60)

def garments():
    sheet = cv2.imread(HERE + "/garments.png", cv2.IMREAD_UNCHANGED)
    out = {}
    for n, (x, y, w, h) in json.load(open(HERE + "/garments.json")).items():
        g = cv2.copyMakeBorder(sheet[y:y+h, x:x+w], 70, 70, 70, 70, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)).astype(np.float32)
        a = cv2.GaussianBlur(cv2.erode(g[..., 3], np.ones((7, 7))), (0, 0), 1.6) / 255   # trims the cutout halo
        out[n] = (g[..., :3] * a[..., None], a, cv2.GaussianBlur(a, (0, 0), 16) * .6, w)
    for f in sorted(glob.glob(HERE + "/cutouts/*.png")):      # extra real product cutouts (shorts, caps), made by factory/tools/cutout.py
        c = cv2.imread(f, cv2.IMREAD_UNCHANGED); s = 1000 / max(c.shape[:2]); c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        w = c.shape[1]; g = cv2.copyMakeBorder(c, 70, 70, 70, 70, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)).astype(np.float32)
        a = cv2.GaussianBlur(cv2.erode(g[..., 3], np.ones((3, 3))), (0, 0), 1.2) / 255
        out[os.path.basename(f)[:-4]] = (g[..., :3] * a[..., None], a, cv2.GaussianBlur(a, (0, 0), 16) * .6, w)
    return out

def floor(kind):
    w, h = (W + 2*PX), (H + 2*PY)
    rng = np.random.default_rng(3)
    def noise(cx, cy):                      # smooth noise with cells of cx by cy pixels
        return cv2.resize(rng.random((int(h/cy) + 4, int(w/cx) + 4), np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    X, Y = np.meshgrid(np.arange(w), np.arange(h))
    if kind == "tile":
        g = 150 + 50 * (.5*noise(240, 240) + .3*noise(60, 60) + .2*noise(6, 6))
        g[(np.abs(X - 330) % 760 < 4) | (np.abs(Y - 500) % 1150 < 4)] *= .55
        rgb = (1, .985, .965)
    elif kind == "wood":
        plank = X // 230; off = (plank * 733) % 1500
        tone = rng.random((w // 230 + 1, 5))[plank, (Y + off) // 1500]
        g = 1 * (.62 + .22*tone + .28*(.6*noise(9, 260) + .4*noise(2.5, 120) - .5))
        g[(X % 230 < 3) | ((Y + off) % 1500 < 3)] *= .45
        rgb = (196, 150, 110)
    else:
        g = 243 + 6 * noise(500, 500); rgb = (1, 1, .99)
    im = np.stack([g * c for c in rgb[::-1]], -1).clip(0, 255).astype(np.uint8)
    return cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)

def lay(world, gs, p, pop, soft):
    col, a, sh, gw = gs[p["n"]]
    k, th = p["w"] / gw * pop * S, math.radians(-p.get("r", 0))
    c, s = k * math.cos(th), k * math.sin(th)
    gh, gwid = a.shape
    half = int(k * math.hypot(gh, gwid) / 2) + 40
    cx, cy = (p["x"] + PX) * S, (p["y"] + PY) * S
    x0, y0 = max(0, int(cx) - half), max(0, int(cy) - half)
    x1, y1 = min(world.shape[1], int(cx) + half), min(world.shape[0], int(cy) + half)
    def warp(im, dx=0, dy=0):
        m = np.float32([[c, -s, cx + dx - x0 - c*gwid/2 + s*gh/2], [s, c, cy + dy - y0 - s*gwid/2 - c*gh/2]])
        return cv2.warpAffine(im, m, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    roi = world[y0:y1, x0:x1].astype(np.float32)
    roi *= 1 - warp(sh, 10*S, 16*S)[..., None] * soft
    roi = roi * (1 - warp(a)[..., None]) + warp(col)
    world[y0:y1, x0:x1] = roi.clip(0, 255).astype(np.uint8)

def words(txt, dark):
    im = Image.new("RGBA", (W, 400)); d = ImageDraw.Draw(im)
    box = d.multiline_textbbox((540, 200), txt, font=font, anchor="mm", align="center", spacing=12)
    assert box[2] - box[0] < 940, "text too wide: " + txt
    d.multiline_text((540, 200), txt, font=font, anchor="mm", align="center", spacing=12,
                     fill=(15, 15, 15) if dark else (255, 255, 255), stroke_width=0 if dark else 5, stroke_fill=(0, 0, 0))
    return np.array(im)

def over(frame, rgba, x, y):                # rgba patch on the frame, clipped at the edges
    h, w = rgba.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1: return
    q = rgba[y0-y:y1-y, x0-x:x1-x].astype(np.float32); a = q[..., 3:] / 255
    frame[y0:y1, x0:x1] = (frame[y0:y1, x0:x1] * (1 - a) + q[..., 2::-1] * a).astype(np.uint8)

def logo(dark):
    g = np.asarray(Image.open(HERE + "/logo-card.jpg").convert("L").crop((170, 215, 910, 505)), np.float32)
    out = np.zeros(g.shape + (4,), np.uint8); out[..., :3] = 13 if dark else 255
    out[..., 3] = ((g - 25) * 1.25).clip(0, 255)
    return out

class Reel:
    def __init__(self, spec):
        self.shots = spec["shots"]; self.total = sum(s["d"] for s in self.shots)
        self.gs = garments(); self.floors = {k: floor(k) for k in {s["bg"] for s in self.shots}}
        self.txt = [words(s["txt"], s["bg"] == "paper") if s.get("txt") else None for s in self.shots]
        self.logos = {d: logo(d) for d in (True, False)}; self.link = {d: words("link in bio", d) for d in (True, False)}
        rng = np.random.default_rng(1); self.grain = [rng.normal(0, 3.2, (H, W, 1)).astype(np.float32).repeat(3, 2) for _ in range(6)]
        X, Y = np.meshgrid(np.linspace(0, 1, W, dtype=np.float32), np.linspace(0, 1, H, dtype=np.float32)); self.fall = (X*.35 + Y*.65)[..., None]
        self.key = None
    def frame(self, T):
        k, t = 0, T
        while k < len(self.shots) - 1 and t >= self.shots[k]["d"] - 1e-6: t -= self.shots[k]["d"]; k += 1
        s = self.shots[k]; paper = s["bg"] == "paper"; pops = []
        for p in s["ps"]:
            q = (t - p["at"]) / .28 if "at" in p else 1
            pops.append(0 if q <= 0 else 1 if q >= 1 else 1 + 2.7*(q-1)**3 + 1.7*(q-1)**2)
        if self.key != (k, pops):
            self.world = self.floors[s["bg"]].copy(); self.key = (k, pops)
            for p, pop in zip(s["ps"], pops):
                if pop > 0: lay(self.world, self.gs, p, pop, .45 if paper else 1)
        e = 1 - (1 - min(1, t / s["d"])) ** 2.2
        (ax, ay, az), (bx, by, bz) = s.get("a", [540, 960, 1]), s.get("b", [540, 960, 1])
        hand = 0 if paper else 1
        x = ax + (bx-ax)*e + hand * (7*math.sin(T*2.1) + 4*math.sin(T*3.7+1)); y = ay + (by-ay)*e - hand * (8*math.sin(T*1.7+2) + 4*math.sin(T*4.3))
        z = (az + (bz-az)*e) / S; th = -hand * .007 * math.sin(T*1.3); c, n = z*math.cos(th), z*math.sin(th); wx, wy = (x+PX)*S, (y+PY)*S
        f = cv2.warpAffine(self.world, np.float32([[c, -n, W/2 - c*wx + n*wy], [n, c, H/2 - n*wx - c*wy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if not paper:
            dk = s.get("dark", 0); g = f.astype(np.float32) * ((1 - self.fall * (.12 + dk*.9)) * 2 ** (-dk*.8))
            if dk: m = g.mean(2, keepdims=True); g = ((m + (g-m)*.75) - 127) * 1.12 + 127
            f = (g + self.grain[int(T*FPS) % 6]).clip(0, 255).astype(np.uint8)
        if self.txt[k] is not None: over(f, self.txt[k], 0, int(s.get("ty", 960)) - 200)
        if s.get("numbers"):
            for i, (p, pop) in enumerate(zip(s["ps"], pops)):
                if pop > 0: over(f, words(str(i+1), paper), int(p["x"]) - 540, int(p["y"] + p["w"]*.5 + 45) - 200)
        if s.get("logo"):
            f = (f * .18 + np.float32([242, 245, 245]) * .82 if paper else f * .55).astype(np.uint8)
            over(f, self.logos[paper], 170, 815); over(f, self.link[paper], 0, 1000)
        return f

def beat(total, bass, calm):                # 120 bpm, so shot lengths in 0.5 s steps cut on the beat
    sr = 44100; n = int(total * sr); mix = np.zeros(n); rng = np.random.default_rng(7); minor = [1, 1.1892, 1.3348, 1.4983, 1.7818, 2]
    def hit(at, d, fn):
        i = int(at * sr); m = min(int(d * sr), n - i)
        if m > 0: mix[i:i+m] += fn(np.arange(m) / sr)
    sin = lambda f, t: np.sin(2 * np.pi * f * t)
    for b in range(int(total * 2)):
        t, bar = b * .5, b % 8
        if bar in (0, 3, 6): hit(t, .4, lambda u: .8 * np.sin(2*np.pi*(48*u + 9*(1-np.exp(-u*30)))) * np.exp(-u*9))
        if bar % 4 == 2: hit(t, .25, lambda u: .32*rng.uniform(-1, 1, len(u))*np.exp(-u*18) + .2*sin(190, u)*np.exp(-u*25))
        if not calm:
            for h in (0, .25): hit(t + h, .06, lambda u: .09*rng.uniform(-1, 1, len(u))*np.exp(-u*70))
        r = bass * minor[[0, 0, 2, 0, 3, 3, 1, 0][bar]]; hit(t, .48, lambda u: .3*sin(r, u)*np.minimum(1, u*60)*np.exp(-u*3))
        m = bass * 8 * minor[[0, 3, 2, 4, 5, 3, 2, 1][(b*3 + b//8) % 8]]; hit(t, .9, lambda u: (.07*sin(m, u) + .03*sin(2*m, u))*np.minimum(1, u*200)*np.exp(-u*5))
    return np.tanh(mix * 1.1) * .85 * np.minimum(1, np.arange(n, 0, -1) / sr / .4), sr

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))[sys.argv[2]]; out = sys.argv[3]; R = Reel(spec)
    if len(sys.argv) > 4: cv2.imwrite(out, R.frame(float(sys.argv[4]))); sys.exit()
    with tempfile.TemporaryDirectory() as d:
        snd, sr = beat(R.total, spec.get("bass", 49), spec.get("calm", False))
        with wave.open(d + "/a.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((snd * 32767).astype("<i2").tobytes())
        p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", d + "/a.wav",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(round(R.total * FPS)): p.stdin.write(R.frame(i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0, "ffmpeg failed"
    print("ok", out, R.total, "s", os.path.getsize(out), "bytes")
