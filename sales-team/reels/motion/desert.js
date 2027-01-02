// DESERT: a whole day races past behind the sand hoodie, the hoodie never moves (110 BPM)
const { W, H, c, cl, lerp, pr, E, spring, bg, item, text, up, endCard, run, rgb, slices, zoomBlur, flash, shake, fit, look } = require('./lib.js');
const B = 60 / 110, K = 'hoodie_sand_back';
//            sky top,   sky low,   sun,      far,       mid,       near
const DAY = { dawn: ['#e88f6a', '#f7d3a4', '#fff1d0', '#cf8f6b', '#a8623f', '#6d3a26'], noon: ['#3f93c9', '#cfe6ea', '#ffffff', '#e2bd87', '#cf9d5f', '#a87440'], dusk: ['#5a2350', '#ef6a3c', '#ffd27a', '#8d3b43', '#5e2536', '#351524'], night: ['#0b1130', '#2f3d78', '#eef1ff', '#2b3462', '#1a2148', '#0d1129'] };
function dune(y, amp, len, ph, col) { c.beginPath(); c.moveTo(-100, H + 100); for (let x = -100; x <= W + 100; x += 20) { const q = (x + ph) / len, s = Math.sin(q) * .6 + Math.sin(q * .47 + 1.3) * .9; c.lineTo(x, y - amp * s); } c.lineTo(W + 100, H + 100); c.closePath(); const g = c.createLinearGradient(0, y - amp, 0, H); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,.35)'); c.fillStyle = col; c.fill(); c.globalAlpha = .35; c.fillStyle = g; c.fill(); c.globalAlpha = 1; }
function sky(d, sx, sy, r = 150) { const [a, z, s] = DAY[d], g = c.createLinearGradient(0, 0, 0, 1350); g.addColorStop(0, a); g.addColorStop(1, z); c.fillStyle = g; c.fillRect(-90, -90, W + 180, H + 180);
  if (d == 'night') for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(255,255,255,${.3 + .7 * ((i * 37 % 10) / 10)})`; const q = 2 + (i * 13 % 4); c.fillRect((i * 397) % W, (i * 613) % 1100, q, q); }
  const h = c.createRadialGradient(sx, sy, r * .8, sx, sy, r * 4); h.addColorStop(0, 'rgba(255,240,205,.55)'); h.addColorStop(1, 'rgba(255,240,205,0)'); c.fillStyle = h; c.fillRect(-90, -90, W + 180, H + 180); c.fillStyle = s; c.beginPath(); c.arc(sx, sy, r, 0, 7); c.fill(); }
const dunes = (d, p, which) => { const D = DAY[d]; which(0) && dune(1240, 70, 260, p * .3, D[3]); which(1) && dune(1400, 90, 330, p * .65 + 400, D[4]); which(2) && dune(1640, 95, 420, p * 1.3 + 900, D[5]); };
function dust(t, n, sp) { c.fillStyle = 'rgba(245,220,175,.75)'; for (let i = 0; i < n; i++) { const x = ((i * 733 - t * sp * (1 + i % 5 * .3)) % 1300 + 2600) % 1300 - 100, y = (i * 389) % 1500 + 300 + 30 * Math.sin(t * 5 + i); c.fillRect(x, y, 10 + i % 4 * 6, 3 + i % 3); } }
function scene(t) {
  const b = t / B, k = Math.floor(b), f = b - k, sec = f * B, hit = Math.exp(-sec * 11); c.save();
  if (b < 4) { const u = E.soft(pr(b, -.4, 4)), p = t * 220; sky('dawn', 540, lerp(1330, 640, u), 210); fit('DESERT', 45, lerp(700, 330, E.out(pr(b, -.6, 1.4))), 990, 1.75, '#fff'); dunes('dawn', p, i => i < 2); if (b > 1) item(K, 540, 2150 - 560 * E.io(pr(b, 1, 2.8)), 960, 0, {}); dunes('dawn', p, i => i == 2); dust(t, 40, 700); }
  else if (b < 8) { shake(sec, k == 4 ? 44 : 14); const d = ['noon', 'dusk', 'night', 'dawn'][k - 4], a = [-.25, .55, 0, -.6][k - 4] + f * .35, p = t * 700; sky(d, 540 + 620 * a, 420 + 420 * a * a, 130); fit(['DAY.', 'DUSK.', 'NIGHT.', 'DAWN.'][k - 4], 50, 190, 980, 1.15, '#fff'); dunes(d, p, i => i < 2); const g = k == 4 ? spring(sec, 10, 8) : 1; item(K, 540, 1130 + 700 * (1 - g), 990 * (1 + .05 * hit), -2, { lift: .2 }); dunes(d, p, i => i == 2); }
  else if (b < 10) { const v = E.io(pr(b, 8, 2)), p = 9000 * v + t * 300; sky('noon', lerp(1200, -100, v), 360, 130); dunes('noon', p, i => i < 2); item(K, lerp(1700, -620, E.soft(pr(b, 8.1, .8)) * .52 + E.in(pr(b, 9, .95)) * .48), 1010, 900, lerp(14, -14, v), { lift: .6 }); dunes('noon', p, i => i == 2); dust(t, 120, 2600); }
  else if (b < 12) { bg('#33291f'); const u = E.out(pr(b, 10, .8)); look(K, .507, .47, lerp(3400, 2150, u) + 130 * (b - 10), 540, 960, lerp(-16, -3, u)); dust(t, 50, 1500); }
  else if (b < 16) { shake(sec, b < 14 ? 26 : 6); bg('#cbbd9f'); fit('SAND', 50, 190, 980, 1.35, '#efe6d2'); if (b >= 13) { const s = lerp(1.7, 1, E.out(pr(b, 13, .45))); c.save(); c.translate(540, 1570); c.scale(s, s); fit('ON SAND', -490, -100, 980, .95, '#6b5636'); c.restore(); } item(K, 540, 1010, 960 * (1 + .05 * hit), 2.5 * Math.sin(t * 2.4), { lift: .35 }); }
  else endCard((b - 16) * B + .22, '#33291f', '#efe6d2', 'Classic Hoodie, sand', 'logo_white');
  c.restore();
  if (k == 4) { zoomBlur(.34 * hit); rgb(36 * hit); flash(Math.exp(-sec * 22), '#fff1d0'); } if (k > 4 && k < 8) { zoomBlur(.13 * hit); rgb(14 * hit); } if (k == 10) zoomBlur(.25 * hit); if (k == 11 && f > .72) slices(t, 170); if (k == 12 || k == 13) zoomBlur(.18 * hit); if (k == 16) { zoomBlur(.28 * hit); rgb(26 * hit); }
}
run(11.6, scene, [K, 'logo_white']);
