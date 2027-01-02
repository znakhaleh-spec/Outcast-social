// PINK IS ...: every soft word gets scratched out until the right one (136 BPM)
const { W, H, c, cl, lerp, pr, E, spring, bg, item, text, up, run, rgb, slices, zoomBlur, flash, shake, halftone, fit, look, endWall } = require('./lib.js');
const B = 60 / 136, K = 'hoodie_pink_back', INK = '#0e0e0e', HOT = '#e23a78', WINE = '#8f2f4c'; let dots;
const WORDS = [['CUTE?', '#f3d9e2', INK], ['SWEET?', '#f7ece4', INK], ['SOFT?', '#d8e4ea', INK], ['SHY?', '#f3d9e2', INK], ['SAFE?', '#e9e6d6', INK], ['QUIET?', '#d8e4ea', INK]];
const scribble = u => { if (u <= 0) return; c.save(); c.strokeStyle = '#d3202f'; c.lineWidth = 46; c.lineCap = c.lineJoin = 'round'; c.beginPath(); const P = [[70, 830], [1010, 700], [110, 960], [1000, 850], [180, 1050]], n = (P.length - 1) * u; c.moveTo(...P[0]); for (let i = 0; i < n; i++) { const q = cl(n - i); c.lineTo(lerp(P[i][0], P[i + 1][0], q), lerp(P[i][1], P[i + 1][1], q)); } c.stroke(); c.restore(); };
function scene(t) {
  const b = t / B, k = Math.floor(b), f = b - k, sec = f * B, hit = Math.exp(-sec * 12); c.save();
  if (b < 6) { const [w, col] = WORDS[k]; bg(col); fit('PINK IS', 50, 260, 980, 1.0, HOT); const s = lerp(k ? 1.5 : 1.25, 1, E.out(pr(f, 0, .28))); c.save(); c.translate(540, 880); c.scale(s, s); fit(w, -490, -190, 980, 1.7, INK); c.restore(); scribble(E.io(pr(f, .45, .35)));
    const peek = E.back(pr(f, .05, .35)); item(K, 540 + [-160, 180, 0, 200, -180, 0][k], 2130 - (130 + 45 * k) * peek, 900, [-12, 10, 0, 14, -9, 4][k], { lift: .3 }); }
  else if (b < 8) { bg('#f3d9e2'); fit('PINK IS', 50, 260, 980, 1.0, HOT); if (b < 7.6 && (b * 3) % 1 < .6) { c.fillStyle = INK; c.fillRect(60, 700, 26, 370); } const j = pr(b, 6.8, 1.2) ** 2 * 10; c.translate(j * Math.sin(t * 90), 0); }
  else if (b < 9) { shake(sec, 52); bg(HOT); fit('LOUD', 40, 170, 1000, 2.1, '#fff'); for (let i = 0; i < 4; i++) { const u = pr(f, i * .16, .7); if (u > 0) { c.strokeStyle = `rgba(255,255,255,${.8 * (1 - u)})`; c.lineWidth = 34 * (1 - u) + 2; c.beginPath(); c.arc(540, 1120, 200 + 950 * E.soft(u), 0, 7); c.stroke(); } } item(K, 540, 1190, 1020 * (1 + .55 * hit), -6 + 3 * Math.sin(t * 9), { lift: .5 }); }
  else if (b < 10) { bg(WINE); look(K, .507, .47, 2350 - 250 * E.out(f), 540, 960, lerp(14, 4, E.out(f))); }
  else if (b < 11) { bg('#f2c14a'); dots ||= halftone(K, 1500, 14, '#c4215d'); const s = lerp(1.25, .84, E.out(f)); c.save(); c.translate(540, 1010); c.rotate(.12); c.scale(s, s); c.drawImage(dots, -750, -dots.height * .45); c.restore(); }
  else if (b < 12) { bg('#2b46d6'); [[-1, 330], [1, 960], [-1, 1590]].forEach(([d, y], i) => { const u = E.out(pr(f, i * .14, .4)); item(K, 540 + d * 1250 * (1 - u), y, 760, d * 8 + d * 40 * (1 - u), { lift: .5 }); }); }
  else if (b < 16) { bg(HOT); for (let i = 0; i < 7; i++) { const o = ((i % 2 ? 1 : -1) * (b - 12) * 330 + 3000) % 1000 - 1000; for (let j = 0; j < 3; j++) fit('LOUD', o + j * 1000, 30 + i * 275, 940, 1.0, '#fff', 'Blk', i % 3 == 1 ? 0 : 4); } item(K, 540, 1020, 1000 * (1 + .09 * hit), [-8, 7, -4, 9][k - 12] * E.out(cl(f * 3)) + (k > 12 ? [-8, 7, -4][k - 13] * (1 - E.out(cl(f * 3))) : 0), { lift: .6 }); }
  else if (b < 19) { shake(sec, k == 16 ? 30 : 8); bg(WINE); text('Not a', 56, 330, 190, '#fff', { f: 'Xb', ls: -.03 }); text('soft colour.', 56, 510, 175, '#f3bfd1', { f: 'Xb', ls: -.03, mask: 1, each: up((b - 16.5) * B, 0, 175, .02) }); item(K, 600, 1210, 1080 * (1 + .04 * hit), -7 + 1.5 * Math.sin(t * 3), { lift: .3 }); }
  else endWall((b - 19) * B, HOT, '#fff', '#fff', 'Classic Hoodie, light pink', 'logo_black');
  c.restore();
  if (k == 8) { zoomBlur(.36 * hit); rgb(46 * hit); flash(1.1 * Math.exp(-sec * 24)); } if (k == 9) { rgb(30 * hit, 12 * hit); zoomBlur(.2 * hit); } if (k == 10 && f > .72) slices(t, 180); if (k >= 12 && k < 16) zoomBlur(.1 * hit); if (k == 15 && f > .65) { slices(t, 200); rgb(30); } if (k == 16 || k == 19) { zoomBlur(.24 * hit); rgb(30 * hit); }
}
run(11, scene, [K, 'logo_black']);
