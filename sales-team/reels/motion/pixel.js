// LEVEL UP: the cap runs through an 8-bit level and comes out real (140 BPM)
const { W, H, c, IMG, cl, lerp, pr, E, bg, item, text, up, starPath, endCard, run, createCanvas, rgb, slices, zoomBlur, flash, shake } = require('./lib.js');
const B = 60 / 140, U = 24, INK = '#0e0e0e', CAPS = ['cap_black', 'cap_white', 'cap_blue', 'cap_grey', 'cap_black_red', 'cap_black_grey', 'cap_red'], cache = {};
const P = (x, y, w, h, k) => { c.fillStyle = k; c.fillRect(Math.round(x) * U, Math.round(y) * U, w * U, h * U); }, sn = v => Math.round(v / U) * U;
function px(n, cells) { const k = n + cells; if (!cache[k]) { const h = Math.max(1, Math.round(cells * IMG[n].height / IMG[n].width)), a = createCanvas(cells, h), big = createCanvas(cells * 4, h * 4), G = big.getContext('2d'); G.drawImage(IMG[n], 0, 0, cells * 4, h * 4); a.getContext('2d').drawImage(big, 0, 0, cells, h); cache[k] = a; } return cache[k]; }
const cap = (n, x, y, w, cells, sq = 1) => { const a = px(n, cells), h = w * a.height / a.width; c.save(); c.imageSmoothingEnabled = false; c.drawImage(a, x - w / 2 * (2 - sq), y - h * sq, w * (2 - sq), h * sq); c.restore(); };
const say = (s, x, y, z, col, sh = '#0b2a55') => { text(s, x + z * .06, y + z * .06, z, sh, { f: 'Mono', center: 1, ls: 0 }); text(s, x, y, z, col, { f: 'Mono', center: 1, ls: 0 }); };
const coin = (x, y, t) => { const w = [3, 2, 1, 2][Math.floor(t * 10) % 4]; P(x - w / 2 + 1.5, y, w, 4, '#ffd83a'); if (w > 1) P(x + 1, y + 1, 1, 2, '#c98a00'); };
const HIT = i => 3 + i, G = 66, SP = 11;   // beat of each jump's hit; ground row; world cells per beat
function world(b, t) { const s = b * SP; c.fillStyle = '#5cc8ff'; c.fillRect(-60, -60, 1200, 2040); c.fillStyle = '#8fdcff'; c.fillRect(-60, 900, 1200, 1100);
  for (let i = 0; i < 7; i++) { const x = ((i * 17 - s * .25) % 68 + 68) % 68 - 14, y = 20 + (i * 5) % 14; P(x, y, 11, 2, '#fff'); P(x + 2, y - 1, 6, 1, '#fff'); P(x + 1, y + 2, 8, 1, '#d8f1ff'); }
  for (let i = 0; i < 5; i++) { const x = ((i * 23 - s * .5) % 92 + 92) % 92 - 24; for (let q = 0; q < 9; q++) P(x + q, G - q - 1, 22 - q * 2, 1, '#3fae5a'); }
  P(-2, G, 50, 16, '#8a5428'); P(-2, G, 50, 2, '#58cf46'); P(-2, G + 2, 50, 1, '#3a9a30'); for (let i = 0; i < 24; i++) { const x = ((i * 7 - s) % 56 + 56) % 56 - 5; P(x, G + 5 + i * 3 % 9, 3, 1, '#6d3f1c'); } return s; }
function level(b, t) { const s = world(b, t), X0 = 15; let cur = -1; for (let i = 0; i < 6; i++) if (b >= HIT(i)) cur = i;
  for (let i = 0; i < 6; i++) { const x = X0 + HIT(i) * SP - s - 3, on = b >= HIT(i), a = b - HIT(i), bump = on ? 2 * Math.sin(cl(a / .3) * Math.PI) : 0; if (x < -8 || x > 48) continue; const y = 37 - bump; P(x, y, 7, 7, on ? '#a9713a' : '#ffb52b'); P(x, y, 7, 1, on ? '#c98f55' : '#ffe08a'); P(x, y + 6, 7, 1, on ? '#7a4d22' : '#c77a10'); if (!on) { P(x + 3, y + 1, 1, 5, '#fff'); P(x + 1, y + 3, 5, 1, '#fff'); P(x + 2.5, y + 2.5, 2, 2, '#fff'); } if (on && a < .7) coin(x + 2, 31 - 9 * E.soft(cl(a / .6)), t); }
  const f = b - Math.floor(b), j = b > 2.45 ? Math.max(0, Math.sin(cl((((b + .5) % 1) - .06) / .88) * Math.PI)) : 0, y = G * U - sn(j * 330), run_ = j < .02 ? 1 - .07 * Math.abs(Math.sin(t * 16)) : 1; cap(CAPS[cur + 1], X0 * U + 12, y, 400, 26, run_);
  for (let q = 0; q < 4; q++) { const w = (b * 3 + q / 4) % 1; if (j < .02) P(X0 - 8 - w * 7, G - 1 - w * 3 - q % 2, 1, 1, '#fff'); }
  say('CAPS', 190, 330, 62, '#fff'); say(`${cur + 2}/7`, 190, 400, 62, '#ffe94a'); say('WORLD', 880, 330, 62, '#fff'); say('OUTCAST', 880, 400, 62, '#ffe94a');
  if (b < 2.7) { const v = Math.floor(b * 4) % 4 != 3; P(4, 20, 37, 22, '#fff'); P(5, 21, 35, 20, '#141a3c'); say('LEVEL 1', 540, 640, 130, '#fff'); if (v) { say("DON'T", 540, 800, 150, '#ffe94a'); say('BLEND IN', 540, 950, 150, '#ffe94a'); } } }
const L1 = 9, L2 = 13, L3 = 17;
function scene(t) {
  const b = t / B, k = Math.floor(b), sec = (b - k) * B, hit = Math.exp(-sec * 12); c.save();
  if (b < L1) { if (b >= 3) c.translate(0, sn(14 * hit)); level(b, t); }
  else if (b < L2) { const f = b - L1, n = Math.min(4, Math.floor(f)), cells = [14, 26, 50, 110][Math.min(3, n)]; shake(sec, 14); world(L1 + f * .15, t); c.fillStyle = `rgba(14,20,60,${.25 + .15 * n})`; c.fillRect(-60, -60, 1200, 2040);
    c.save(); c.translate(540, 1050); c.rotate(t * .4); c.fillStyle = 'rgba(255,233,74,.35)'; for (let q = 0; q < 10; q++) { c.rotate(Math.PI / 5); c.beginPath(); c.moveTo(0, 0); c.lineTo(-140, -1600); c.lineTo(140, -1600); c.fill(); } c.restore();
    const w = 860 * (1 + .12 * hit); cap('cap_red', 540, 1020 + w * .447, w, cells); if (Math.floor(b * 4) % 2 || f > 1) { say('LEVEL', 540, 380, 230, '#fff'); say('UP', 540, 600, 230, '#ffe94a'); } const bar = Math.floor(cl((f + .25) / 4) * 20); c.fillStyle = INK; c.fillRect(150, 1510, 780, 92); for (let q = 0; q < bar; q++) { c.fillStyle = '#58e07a'; c.fillRect(162 + q * 38, 1522, 32, 68); } say('GETTING REAL', 540, 1480, 60, '#fff'); }
  else if (b < L3) { const f = b - L2; bg('#d3202f'); shake(sec, f < 1 ? 26 : 5); const e = E.out(pr(f * B, 0, .5)); item('cap_red', 540, 1040, lerp(1500, 960, e) * (1 + .03 * hit), lerp(-16, -5, e), { lift: .5 }); text('Now it’s', 60, 330, 170, '#fff', { f: 'Blk', ls: -.03, mask: 1, each: up(f * B, .1, 170, .02) }); text('real.', 60, 500, 170, '#ffe94a', { f: 'Blk', ls: -.03, mask: 1, each: up(f * B, .3, 170, .03) }); text('Classic Cap, red', 60, 1600, 54, '#fff', { f: 'Sb', mask: 1, each: up(f * B, .5, 54, .012) });
    for (let q = 0; q < 26; q++) { const a = q * 2.4, d = 1500 * E.out(pr(f * B, 0, .9)) * (.5 + q * 37 % 50 / 50), z = 34 * (1 - pr(f * B, .2, .8)); if (z > 1) { c.fillStyle = q % 3 ? '#fff' : '#ffe94a'; c.fillRect(540 + Math.cos(a) * d, 1000 + Math.sin(a) * d, z, z); } } }
  else endCard((b - L3) * B + .22, '#d3202f', '#fff', 'Classic Cap', 'logo_white');
  c.restore(); if (b < L1) { if (b > L1 - .35) { slices(t, 200); rgb(26); } } else if (b < L1 + 1) { rgb(18 * hit); } if (b >= L2 && b < L2 + 1) { flash(Math.exp(-sec * 10)); zoomBlur(.3 * hit); } if (k == L3) { zoomBlur(.2 * hit); rgb(24 * hit); }
}
run(L3 * B + 3.5, scene, [...CAPS, 'logo_white']);
