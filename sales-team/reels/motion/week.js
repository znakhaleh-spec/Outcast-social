// SEVEN DAYS, SEVEN CAPS: a tear-off calendar (124 BPM)
const { W, H, c, cl, lerp, pr, E, spring, bg, item, text, up, endCard, run, rgb, slices, zoomBlur, flash, shake, fit, look } = require('./lib.js');
const B = 60 / 124, INK = '#0e0e0e', D = [['MON', 'cap_black', '#e2b13c'], ['TUE', 'cap_grey', '#d3202f'], ['WED', 'cap_blue', '#f0a23a'], ['THU', 'cap_white', '#2b46d6'], ['FRI', 'cap_black_red', '#b9bcbd'], ['SAT', 'cap_red', '#efe3c8'], ['SUN', 'cap_black_grey', '#5f8f7a']];
function page(i, fold = 0, sh = 0) { const [d, n, col] = D[i]; c.save(); c.translate(540, 330); if (fold) { c.rotate(-.25 * fold); c.translate(-260 * fold, -1500 * fold * fold - 60 * fold); c.rotate(-.2 * fold); }
  c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 50; c.shadowOffsetY = 26; c.fillStyle = '#fbfaf6'; c.fillRect(-450, 0, 900, 1270); c.shadowColor = 'transparent'; c.fillStyle = col == '#efe3c8' || col == '#b9bcbd' ? INK : col; c.fillRect(-450, 0, 900, 90); fit(d, -400, 150, 800, 1.35, INK); item(n, 0, 860, 760 * (1 + sh), 0, { lift: .15 }); c.restore(); }
function pad(i) { bg(D[i][2]); for (let q = 3; q; q--) { c.fillStyle = q % 2 ? '#e4e2da' : '#d3d1c8'; c.fillRect(90 + q * 3, 330 + q * 9, 900 - q * 6, 1270); } }
const rings = () => { for (const x of [250, 540, 830]) { c.fillStyle = '#1b1b1b'; c.beginPath(); c.roundRect(x - 16, 270, 32, 130, 16); c.fill(); } };
function scene(t) {
  const b = t / B, k = Math.floor(b), f = b - k, sec = f * B, hit = Math.exp(-sec * 12); c.save();
  if (b < 7) { shake(sec, k ? 12 : 26); const go = k < 6 ? E.in(pr(f, .78, .22)) : 0; pad(k); if (k < 6) page(k + 1); page(k, go, .13 * hit); rings(); if (f < .28 && k) page(k - 1, .75 + f * 1.6); }
  else if (b < 8) { const i = 6 - Math.min(6, Math.floor(f * 8)); pad(i); page(i, 0); rings(); }
  else if (b < 12) { const j = Math.min(6, Math.floor((b - 8) * 2)), g = (b - 8) * 2 - j, [d, n, col] = D[j], e = E.out(cl(g * 1.6)), dir = j % 2 ? 1 : -1; bg(col); for (let q = 0; q < 5; q++) fit(d, 40, 90 + q * 370, 1000, 1.4, n == 'cap_white' || n == 'cap_grey' ? '#fff' : INK, 'Blk', q == 2 ? 0 : 5);
    const H2 = Math.exp(-(g / 2) * B * 14); item(n, 540 + dir * 900 * (1 - e) * (j % 3 ? 1 : 0), 1000 + 900 * (1 - e) * (j % 3 ? 0 : 1), 1010 * (1 + .35 * H2), dir * (4 + 22 * (1 - e)), { lift: .6 }); }
  else if (b < 15) { bg('#e8e6e3'); shake(sec, k == 12 ? 22 : 6); text('Seven days.', 50, 330, 160, INK, { f: 'Xb', ls: -.03 }); text('Seven caps.', 50, 480, 160, '#d3202f', { f: 'Xb', ls: -.03, mask: 1, each: up((b - 12.6) * B, 0, 160, .025) });
    D.forEach(([d, n], i) => { const r = i < 2 ? 0 : i < 5 ? 1 : 2, x = r == 1 ? 190 + (i - 2) * 350 : 365 + (i - (r ? 5 : 0)) * 350, y = 720 + r * 340, q = E.back(pr(b, 12 + i * .14, .35)), w = Math.sin(pr(b, 13.6 + i * .12, .5) * Math.PI); if (q > 0) { item(n, x, y - 30 * w, 315 * q, 6 * w, { lift: .3 * w }); text(d, x, y + 190, 40, INK, { f: 'Xb', center: 1, ls: 0, a: cl(q) }); } }); }
  else endCard((b - 15) * B + .22, '#d3202f', '#fff', 'Classic Cap', 'logo_white');
  c.restore();
  if (k == 7) { rgb(24); slices(t, 90); } if (k == 0) zoomBlur(.07 * hit); if (k == 8) { zoomBlur(.3 * hit); rgb(36 * hit); flash(.9 * Math.exp(-sec * 24)); } if (k > 8 && k < 12) zoomBlur(.14 * hit); if (k == 11 && f > .7) { slices(t, 190); rgb(28); } if (k == 12 || k == 15) { zoomBlur(.22 * hit); rgb(26 * hit); }
}
run(10.4, scene, [...D.map(d => d[1]), 'logo_white']);
