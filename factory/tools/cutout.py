"""Cut product photos off a plain white/cream background into RGBA cutouts for reels.
Usage: python3 cutout.py cap   <in> <out.png>
       python3 cutout.py shorts <grey_in> <outdir>   (makes shorts_grey/cream/black from the grey flat)"""
import sys, cv2, numpy as np
def bgmask(img, tol):
    h, w = img.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); im = img.copy()
    for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0)]:
        cv2.floodFill(im, m, p, (0, 0, 0), (tol,) * 3, (tol,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8) | 8)
    return 255 - m[1:-1, 1:-1]
def biggest(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); m = np.uint8(lab == k) * 255
    cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); out = np.zeros_like(m); cv2.drawContours(out, cnt, -1, 255, -1); return out
def crop(rgba):
    ys, xs = np.where(rgba[..., 3] > 0); return rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
mode = sys.argv[1]; img = cv2.imread(sys.argv[2], cv2.IMREAD_COLOR)
if mode == "cap":
    m = biggest(bgmask(img, 5 if "white" in sys.argv[3] else 22)); m = cv2.erode(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))), np.ones((7, 7)))
    if "white" not in sys.argv[3]:                                              # drop the photo's pale floor shadow round the edge
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); pale = (hsv[..., 2] > 175) & (hsv[..., 1] < 40) & (m > 0)
        band = (m > 0) & (cv2.erode(m, np.ones((41, 41))) == 0)
        n, lab, st, _ = cv2.connectedComponentsWithStats(np.uint8(pale) * 255)
        hit = np.unique(lab[pale & band]); m[np.isin(lab, hit[hit > 0])] = 0
        m = cv2.erode(biggest(m), np.ones((3, 3)))
    cv2.imwrite(sys.argv[3], crop(np.dstack([img, m])))
else:
    g = img.astype(np.float32); grey = (np.abs(g - 200).max(2) < 22)          # the grey fabric fill
    m = biggest(cv2.morphologyEx(np.uint8(grey | (g.mean(2) < 90)) * 255, cv2.MORPH_CLOSE, np.ones((9, 9))))
    m = cv2.bitwise_or(m, m[:, ::-1]) if False else m
    cx = int(np.where(m.any(0))[0].mean()); w = m.shape[1]
    mir = np.zeros_like(m); src = m[:, :2 * cx] if 2 * cx <= w else m
    mir[:, :src.shape[1]] = src[:, ::-1]; m = biggest(cv2.bitwise_or(m, mir))      # shorts are symmetric: mirror fills the button bites
    import scipy.ndimage as nd                                                      # smooth the side edges so button bites disappear
    rows = np.where(m.any(1))[0]; xl = np.full(m.shape[0], -1); xr = np.full(m.shape[0], -1)
    for y in rows: xs = np.where(m[y])[0]; xl[y], xr[y] = xs.min(), xs.max()
    sl = nd.median_filter(xl[rows], 351, mode='nearest'); sr = nd.median_filter(xr[rows], 351, mode='nearest')
    for y, a, b in zip(rows, sl, sr): m[y, min(a, xl[y]):xl[y] + 1] = 255; m[y, xr[y]:max(b, xr[y]) + 1] = 255
    dark = g.mean(2) < 110; H, W = m.shape
    edge = np.zeros_like(m, bool); edge[:, :int(W * .12)] = True; edge[:, int(W * .88):] = True
    btn = cv2.dilate(np.uint8((g.mean(2) > 236) & (m > 0) & edge) * 255, np.ones((25, 25)))       # carousel buttons left on the photo
    n, lab, st, _ = cv2.connectedComponentsWithStats(btn); btn = np.isin(lab, [k for k in range(1, n) if st[k, 4] > 2000])
    dark &= ~btn; g[btn] = 200
    rim = (m > 0) & (cv2.erode(m, np.ones((9, 9))) == 0); dark |= rim & btn
    logo = np.zeros_like(dark); logo[int(H * .72):, int(W * .6):] = True; logo &= dark
    out = sys.argv[3]
    for name, fill, line, lg in [("grey", (200, 200, 200), (20, 20, 20), (15, 15, 15)), ("cream", (226, 230, 232), (20, 20, 20), (15, 15, 15)), ("black", (22, 22, 22), (8, 8, 8), (235, 235, 235))]:
        o = np.zeros_like(img); o[:] = fill
        shade = (g.mean(2) / 200.0).clip(.85, 1.08)[..., None]; o = (o * np.where(dark[..., None], 1, shade)).clip(0, 255).astype(np.uint8)
        o[dark & ~logo] = line; o[logo] = lg
        cv2.imwrite(f"{out}/shorts_{name}.png", crop(np.dstack([o, m])))
