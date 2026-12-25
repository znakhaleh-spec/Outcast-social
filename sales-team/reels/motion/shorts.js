// TIGHT -> BAGGY: walls squeeze the word until it bursts, then whips, a stretch and a speed-ramped wall of shorts (126 BPM)
const { W, H, c, cl, lerp, pr, E, spring, ring, X, Y, bg, item, text, up, starPath, endCard, run, rgb, slices, zoomBlur, flash, shake, fit, look } = require('./lib.js');
const B = 60 / 126, BK = 'shorts_black', BO = 'shorts_cream', GR = 'shorts_grey', GREEN = '#5f6b52', INK = '#0e0e0e';
const PAN = [['#d3202f', BK, ['BLACK'], '#fff', 0, 0], [GREEN, BO, ['BONE'], '#efeee9', 1, 0], ['#e2b13c', GR, ['HEATHER', 'GREY'], INK, 1, 1]];
function panel([col, n, words, fg], t) { c.save(); c.beginPath(); c.rect(0, 0, W, H); c.clip(); bg(col); const one = words.length == 1; for (let i = 0; i < 6; i++) { const w = words[i % words.length], on = one ? i == 1 : i < 2; fit(w, 50, 170 + i * 270, 980, 1.02, fg, 'Blk', on ? 0 : 3); }
  item(n, 540, 1120, 900, -6 + 5 * Math.sin(t * 4), { lift: .5 }); c.restore(); }
function scene(t) {
  const b = t / B, k = Math.floor(b), f = b - k, sec = f * B, hit = Math.exp(-sec * 12); c.save();
  if (b < 4) { bg(GREEN); const G = [860, 600, 390, 230], g = k ? lerp(G[k - 1], G[k], cl(spring(sec, 16, 13), 0, 1.15)) : lerp(1080, 860, E.out(pr(t, -.05, .35))), p = pr(b, 2.6, 1.4) ** 2, tr = Math.sin(t * 95) * 12 * p; c.translate(tr, 0);
    fit('TIGHT', 540 - g / 2 + 14, 960 - 330, g - 28, 3.05, '#fff'); for (const s of [-1, 1]) { c.fillStyle = '#141414'; c.fillRect(s < 0 ? -60 : 540 + g / 2, -10, 600 - g / 2, H + 20); c.fillStyle = 'rgba(0,0,0,.22)'; c.fillRect(s < 0 ? 540 - g / 2 : 540 + g / 2 - 22, -10, 22, H + 20); } }
  else if (b < 8) { shake((b - 4) * B, 50); bg(GREEN); const S = [1.25, 1.75, 2.35, 3.1], s = lerp(k > 4 ? S[k - 5] : .75, S[k - 4], spring(sec, 15, 9)); fit('BAGGY', 45, 190, 990, s, '#fff');
    const wall = E.out(pr(b, 4, .5)); if (wall < 1) { c.fillStyle = '#141414'; c.fillRect(-60 - 640 * wall, -60, 485, H + 120); c.fillRect(655 + 640 * wall, -60, 485, H + 120); }
    const d = spring((b - 4) * B, 9, 7); item(BK, 540, 1260 - 900 * (1 - d) , 930 * (1 + .9 * (1 - cl(d))) * (1 + .06 * hit * (k > 4)), [4, -5, 6, -3][k - 4] * E.out(cl(f * 3)) + (k > 4 ? [4, -5, 6][k - 5] * (1 - E.out(cl(f * 3))) : 0), { lift: .3 + .6 * cl(1 - d) }); }
  else if (b < 11) { let x = 0, y = 0; const u1 = E.io(pr(b, 9 - .16, .36)), u2 = E.io(pr(b, 10 - .16, .36)), en = 1 - E.out(pr(b, 8, .45)); x = u1; y = u2; const z = 1 + .05 * hit; c.translate(540 + W * en, 960); c.scale(z, z); c.translate(-540, -960);
    for (const p of PAN) { const dx = p[4] - x, dy = p[5] - y; if (Math.abs(dx) < 1 && Math.abs(dy) < 1) { c.save(); c.translate(dx * W, dy * H); panel(p, t); c.restore(); } } }
  else if (b < 12) { bg('#cfcfcf'); look(GR, .79, .8165, lerp(5600, 4500, E.out(f)), 540, 960, lerp(-16, -4, E.out(f))); }
  else if (b < 14) { bg('#efeee9'); const q = pr(b, 12, 2), run1 = q < .3 ? q * 3.2 : q < .72 ? .96 + (q - .3) * .5 : 1.17 + (q - .72) * 4.5; c.save(); c.translate(540, 960); c.rotate(-.2); c.scale(1.1, 1.1);
    for (let r = -4; r <= 4; r++) for (let i = -5; i <= 5; i++) { const o = ((i * 400 + (r % 2 ? 200 : 0) + (r % 2 ? 1 : -1) * run1 * 900) % 4400 + 6600) % 4400 - 2200; if (Math.abs(o) < 1050) item([BK, GR, BO][((i + r * 2) % 3 + 3) % 3], o, r * 345, 355, 0, {}); } c.restore();
    if (b > 12.75) { const s = lerp(2.4, 1, E.out(pr(b, 12.75, .35))); c.translate(540, 960); c.rotate(-.07); c.scale(s, s); c.fillStyle = '#d3202f'; c.fillRect(-500, -120, 1000, 240); text('On purpose.', 0, 57, 164, '#fff', { ls: -.03, center: 1 }); } }
  else if (b < 18.4) { bg(GREEN); shake(sec, b < 16 ? 14 : 0); const L = [[GR, 685, 330, 7, 14, 1300], [BO, 330, 727, -5, 14.5, -1300], [BK, 670, 1150, 5, 15, 1300]];
    L.forEach(([n, x, y, r, a, dx], i) => { const g = spring((b - a) * B, 10, 8), w = Math.sin(pr(b, 16 + i * .5, .5) * Math.PI); item(n, X(x) + dx * (1 - g), Y(y) - 8 * (t - 14 * B), X(480) * (1 + .1 * w), r + (dx > 0 ? 40 : -40) * (1 - g) + 5 * w, { lift: cl(1 - g) * .8 + .4 * w }); });
    ['Baggy', 'on', 'purpose.'].forEach((w, i) => { const a = pr(b, 14 + i * .5, .3); if (a > 0) { const s = lerp(1.7, 1, E.out(a)); c.save(); c.translate(X(48), Y(133 + i * 84)); c.scale(s, s); text(w, 0, 0, 100, '#fff', { f: 'Xb', ls: -.03 }); c.restore(); } }); text('Baggy Shorts', X(52), Y(1395), 46, '#fff', { f: 'Sb', ls: -.01, mask: 1, each: up(b * B, 15.2 * B, 46, .014) }); }
  else endCard((b - 18.4) * B + .22, '#efeee9', INK, 'Baggy Shorts', 'logo_black');
  c.restore();
  if (b < 4 && k) rgb(16 * hit); if (b >= 4 && b < 5) { zoomBlur(.36 * hit); rgb(44 * hit); flash(1.1 * Math.exp(-sec * 24)); } if (b >= 5 && b < 8) zoomBlur(.07 * hit); if (k == 7 && f > .62) { slices(t, 190); rgb(30); }
  if (k == 11) { rgb(38 * hit, 14 * hit); zoomBlur(.25 * hit); if (f > .7) slices(t, 160); } if (b >= 13.6 && b < 14) zoomBlur(.35 * pr(b, 13.6, .4)); if (b >= 18.4 && b < 19) { zoomBlur(.4 * (1 - pr(b, 18.4, .4))); rgb(40 * (1 - pr(b, 18.4, .5))); }
}
run(11.4, scene, [BK, BO, GR, 'logo_black']);
