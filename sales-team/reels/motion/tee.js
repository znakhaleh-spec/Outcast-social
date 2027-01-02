// QUIET FRONT / LOUD BACK: two bars of near silence, a black breath, then a new edit on every beat (140 BPM)
const { W, H, c, cl, lerp, pr, E, spring, bg, item, text, up, endCard, run, rgb, slices, zoomBlur, flash, negative, shake, halftone, fit, look } = require('./lib.js');
const B = 60 / 140, F = 'stay-different-front', K = 'stay-different-back', INK = '#0e0e0e', RED = '#c8321e'; let dots;
function hero(t, hit, z) { bg(RED); fit('LOUD', 50, 215, 980, 1.75, '#fff'); item(K, 540, 1130, 1000 * z, -3 + 2 * Math.sin(t * 5), { lift: .35 }); }
function scene(t) {
  const b = t / B, k = Math.floor(b), f = b - k, sec = f * B, hit = Math.exp(-sec * 13); c.save();
  if (b < 2) { bg('#e9e9e8'); look(F, .655, .333, 4300 - 500 * E.soft(b / 2), 540, 1080 - 14 * t); const s = 1 + .5 * Math.exp(-t * 14); c.translate(540, 560); c.scale(s, s); text('Shh.', 0, 90, 330, INK, { ls: -.03, center: 1 }); }
  else if (b < 6) { const u = E.io(pr(b, 2, 1.1)), p = pr(b, 4.4, 1.6) ** 2; bg('#1d1d1f'); c.translate(Math.sin(t * 91) * 9 * p, Math.cos(t * 77) * 9 * p);
    look(F, lerp(.655, .5, u), lerp(.333, .5, u), lerp(3800, 990, u) + 50 * p, 540, lerp(1066, 1060, u)); const n = Math.floor((b - 2.75) * 5);
    text('Quiet front.', 540, 420, 118, '#fff', { f: 'Xb', ls: -.03, center: 1, each: i => ({ a: i <= n ? 1 : 0 }) }); }
  else if (b < 7.7) { const u = pr(b, 6, 1.7), a = Math.PI * 7 * u ** 2.2, q = Math.cos(a); bg('#1d1d1f'); flash(u ** 2, '#000'); item(q > 0 ? F : K, 540, 1060 - 100 * u, (1040 - 260 * u), 0, { sx: Math.max(.03, Math.abs(q)), lift: u }); }
  else if (b < 8) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }
  else if (b < 9) { shake(sec, 46); hero(t, hit, 1 + .55 * hit); }
  else if (b < 11) { const u = E.io(pr(b, 10 - .12, .34)), en = 1 - E.out(pr(b, 9, .4)); bg('#e9e9e8'); look(K, lerp(.392, .598, u) - .25 * en, .2525, 3900 + 160 * (b - 9), 540, 960, -4 + 8 * u); }
  else if (b < 12) { bg('#e2b13c'); dots ||= halftone(K, 1700, 15, INK); c.save(); c.translate(540, 1010); c.rotate(lerp(-.32, -.1, E.out(f))); const s = lerp(1.25, .86, E.out(f)); c.scale(s, s); c.drawImage(dots, -850, -dots.height * .42); c.restore(); }
  else if (b < 13) { bg('#2b46d6'); const pos = q => { const e = E.out(cl(q)); return [lerp(-500, 560, e), 1000 + 230 * Math.sin(e * 3.1), 740 + 230 * e, lerp(-70, 7, e)]; };
    for (let i = 7; i >= 0; i--) { const [x, y, w, r] = pos(f * 1.25 - i * .035); item(K, x - i * 26, y - i * 40, w, r - i * 3, { a: i ? .34 - i * .035 : 1, lift: i ? 1 : .4 }); } fit('LOUD', 50, 170, 980, .62, '#fff'); }
  else if (b < 14) { bg('#b9bcbd'); const s = 1.12 - .12 * E.out(f); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960); let i = 0;
    for (let y = 0; y < 5; y++) for (let x = 0; x < 4; x++, i++) { const me = x == 1 && y == 2, q = E.back(pr(f, .02 * ((i * 7) % 20), .16)); if (!me) item(K, 135 + x * 270, 190 + y * 385, 262 * q, 0, {}); }
    item(K, 540, 960, 262 + 560 * E.back(pr(f, .36, .25)), 9 * E.back(pr(f, .36, .25)), { lift: .8 * pr(f, .36, .2) }); }
  else if (b < 16) { const u = E.in(pr(b, 15, 1)); const z = 1 + .2 * hit * (k == 14) + 9 * u; c.save(); shake(sec, k == 14 ? 34 : 0); c.translate(540, 870); c.scale(z, z); c.translate(-540, -870); hero(t, 0, 1); c.restore(); flash(pr(b, 15.55, .4), '#000'); }
  else if (b < 20) { bg('#141415'); const s1 = lerp(1.9, 1, E.out(pr(b, 16, .5))), s2 = lerp(1.9, 1, E.out(pr(b, 17, .5))); shake(sec, k < 18 ? 30 : 12);
    c.save(); c.translate(540, 330); c.scale(s1, s1); fit('STAY', -480, -140, 960, 1.35, '#fff'); c.restore(); if (b >= 17) { c.save(); c.translate(540, 590); c.scale(s2, s2); fit('DIFFERENT', -480, -70, 960, .72, '#e0452f'); c.restore(); }
    const g = spring((b - 17.5) * B, 10, 8); item(K, 540, 1190 + 1300 * (1 - g), 930 * (1 + .05 * hit * (k >= 18)), 3 * Math.sin(t * 3) - 20 * (1 - g), { lift: .3 }); }
  else if (b < 23.4) { const u = E.out(pr(b, 20, .6)), v = E.out(pr(b, 20.5, .6)); bg('#a8a59c'); c.save(); c.translate(W * (u - 1), 0); c.beginPath(); c.rect(-10, 0, W + 10, 960); c.clip(); c.fillStyle = '#1d1d1f'; c.fillRect(-10, 0, W + 10, 960); item(F, 735, 610 - 8 * t, 640, 3 * (1 - u)); text('Quiet', 55, 330, 108, '#fff', { f: 'Xb', ls: -.03 }); text('front.', 55, 428, 108, '#fff', { f: 'Xb', ls: -.03 }); c.restore();
    c.save(); c.beginPath(); c.rect(0, 960, W, 960); c.clip(); const z = 1 + .06 * hit * (k > 20); item(K, 390 + W * (1 - v), 1360 - 8 * t, 700 * z, 0); text('Loud', 1010 - 290 + W * (1 - v), 1450, 124, INK, { f: 'Xb', ls: -.03 }); text('back.', 1010 - 305 + W * (1 - v), 1560, 124, INK, { f: 'Xb', ls: -.03 }); c.restore(); }
  else endCard((b - 23.4) * B + .22, RED, '#fff', 'Stay Different Tee', 'logo_white');
  c.restore();
  // finishing: glitches, colour splits and zoom blur, all tied to the beat
  if (b > 5.2 && b < 5.34 || b > 5.66 && b < 5.8) { hero(t, 0, 1.2); slices(t, 200); }
  if (b >= 8 && b < 9) { zoomBlur(.34 * hit); rgb(46 * hit); flash(1.1 * Math.exp(-sec * 26)); } if (b >= 9 && b < 11) rgb(20 * hit, 10 * hit);
  if (b >= 11 && b < 12) slices(t, 170 * (f > .72)); if (b >= 13 && b < 14) zoomBlur(.12 * hit); if (b >= 15 && b < 16) zoomBlur(.5 * E.in(f)); if (b >= 16 && b < 18) { zoomBlur(.2 * hit); rgb(24 * hit); } if (k == 19 && f > .5) { slices(t, 150); rgb(26); }
  if (b >= 23.4 && b < 24) { slices(t, 220 * (1 - pr(b, 23.4, .5))); rgb(40 * (1 - pr(b, 23.4, .55))); }
}
run(12.4, scene, [F, K, 'logo_white']);
