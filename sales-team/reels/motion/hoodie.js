const { W, H, c, cl, lerp, pr, E, spring, ring, X, Y, bg, item, text, up, starCut, endCard, run, createCanvas } = require('./lib.js');
const INK = '#0e0e0e';
function stay(t) {                                                       // STAY DIFFERENT.
  bg('#b9bcbd'); const z = 1 + .012 * t, land = t - .62, nud = ring(land, 24, 8);
  c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2);
  const k = E.out(pr(t, .1, .55)), s = lerp(2.7, 1, k); c.save(); c.translate(lerp(-60, X(52), k), lerp(1130, Y(183), k) - 10 * nud); c.scale(s, s); text('STAY', 0, 0, 172, INK); c.restore();
  const flip = spring(t - 1.5, 13, 6);
  text('DIFFERENT.', X(52), Y(325) - 10 * nud, 172, INK, { mask: t < 1.2, each: i => { const u = up(t, .4, 172, .028)(i); return i == 4 ? { ...u, r: -16 * flip, dy: u.dy - 12 * flip, col: t > 1.5 ? '#d3202f' : INK } : u; } });
  const f = spring(t - .14, 8, 6.5); item('hoodie_black_back', X(500), Y(872) + 1500 * (1 - f), X(955) * (1 + .02 * ring(t - 1.5, 20, 6)), -13 * (1 - f) + .9 * Math.sin(t * 2.2), { lift: cl(1 - f) * .9 });
  text('Classic Hoodie, black', X(58), Y(1395), 46, INK, { f: 'Sb', ls: -.01, mask: 1, each: up(t, 1.0, 46, .014) }); c.restore();
}
function pink(t) {                                                       // Soft pink. / Loud back.
  bg('#8f2f4c'); const T = 1.72, hit = t - T, sh = hit > 0 ? Math.exp(-hit * 9) : 0;
  c.save(); c.translate(26 * sh * Math.sin(hit * 75), 20 * sh * Math.cos(hit * 62));
  const f = E.out(pr(t, 0, 1.5)), px = X(575) + 700 * (1 - f), py = Y(455) - 60 * (1 - f);
  for (let k = 0; k < 7; k++) { const u = pr(t, T + k * .25 - (k ? 0 : 0), 1.1); if (u > 0 && u < 1) { c.strokeStyle = `rgba(240,196,212,${.75 * (1 - u)})`; c.lineWidth = 26 * (1 - u) + 3; c.beginPath(); c.ellipse(px + 5, py - 85, 180 + 950 * E.soft(u), 150 + 790 * E.soft(u), -.12, 0, 7); c.stroke(); } }
  const pulse = [0, .5, 1].reduce((a, d) => a + (hit > d ? Math.exp(-(hit - d) * 9) : 0), 0);
  item('hoodie_pink_back', px, py, X(1080) * (1 + .05 * pulse), -7 - 9 * (1 - f) + 1.2 * Math.sin(t * 1.7), { lift: .25 + .5 * (1 - f) });
  text('Soft pink.', X(56), Y(1180), 147, '#fff', { f: 'Xb', ls: -.03, each: i => { const u = E.soft(pr(t, .15 + i * .055, .7)); return { a: u, dy: 34 * (1 - u) }; } });
  if (hit > -.09) { const u = E.out(pr(t, T - .09, .32)), s = lerp(2.6, 1, u); c.save(); c.translate(X(56), Y(1315)); c.scale(s, s); text('Loud back.', 0, 0, 147, '#fff', { f: 'Xb', ls: -.03, a: cl(u * 3), each: i => ({ dy: -26 * pulse * Math.abs(Math.sin(i * 1.3 + 1)) * (hit > .1 ? 1 : 0) }) }); c.restore(); }
  text('Classic Hoodie', X(62), Y(1395), 46, '#fff', { f: 'Sb', ls: -.01, mask: 1, each: up(t, .8, 46, .014) }); c.restore();
}
// SAND: the word is blown together out of grains, then blown away
const SZ = 352, SX = X(50), SY = Y(303); let P = null;
function grains() {
  const k = createCanvas(W, 700), g = k.getContext('2d'); g.font = `${SZ}px Blk`; g.fillStyle = '#fff'; const ls = -.03 * SZ, s = 'SAND';
  for (let i = 0; i < 4; i++) g.fillText(s[i], SX + g.measureText(s.slice(0, i + 1)).width - g.measureText(s[i]).width + ls * i, 420);
  const d = g.getImageData(0, 0, W, 700).data; P = []; let r = 9; const R = () => (r = (r * 16807) % 2147483647) / 2147483647;
  for (let y = 0; y < 700; y += 5) for (let x = 0; x < W; x += 5) if (d[(y * W + x) * 4 + 3] > 128) P.push([x + R() * 4, y - 420 + SY + R() * 4, R(), R(), R()]);
}
function sand(t) {
  bg('#33291f'); if (!P) grains(); const col = '#d9cdb3', solid = cl((t - 1.0) / .2), blow = t - 2.35;
  const f = spring(t - .55, 8, 6); item('hoodie_sand_back', X(482), Y(850) + 1500 * (1 - f), X(905), 2.5 + 12 * (1 - f) + 1.1 * Math.sin(t * 2), { lift: cl(1 - f) * .9 });
  if (solid < 1 || blow > 0) { c.fillStyle = col; for (const [x, y, a, b, e] of P) { let px, py, al = 1;
      if (blow > 0) { const u = Math.max(0, blow - x / W * .22 - a * .1); px = x - 2600 * u * u * (1 + b); py = y - 260 * u * e * 3 * Math.sin(b * 9); if (px < -9) continue; }
      else { const q = pr(t, x / W * .28 + a * .22, .62), u = 1 - E.io(q); px = x + 1250 * u * (.6 + b); py = y + u * (420 * (e - .35) + 90 * Math.sin(x * .02 + t * 7)); al = 1 - u * .25; }
      c.globalAlpha = al; const z = 6.2 - 1.8 * a; c.fillRect(px, py, z, z); } c.globalAlpha = 1; }
  if (solid > 0 && blow <= 0) text('SAND', SX, SY, SZ, col, { ls: -.03, a: solid });
  const lw = 275, { IMG } = require('./lib.js'), lh = lw * IMG.logo_white.height / IMG.logo_white.width; c.save(); c.globalAlpha = E.soft(pr(t, 1, .4)); c.drawImage(IMG.logo_white, X(52), Y(1365) - lh / 2, lw, lh); c.restore();
  text('Classic Hoodie', X(667), Y(1385), 46, '#fff', { f: 'Sb', ls: -.01, mask: 1, each: up(t, 1.0, 46, .014) });
}
function pick(t) {                                                       // Pick your side.
  bg('#e4e5e6'); const B = [.05, .55, 1.05], g = (k) => { const a = 1.52 + k * .5, u = pr(t, a, .4); return u > 0 && u < 1 ? Math.sin(u * Math.PI) : 0; };
  ['Pick', 'your', 'side.'].forEach((w, i) => text(w, X(48), Y(136 + i * 90), 108, INK, { f: 'Blk', ls: -.03, mask: 1, each: up(t, B[i], 108, .03) }));
  const L = [['hoodie_sand_back', 640, 385, 5, 1300, -200], ['hoodie_pink_back', 370, 740, -5, -1300, 100], ['hoodie_black_back', 630, 1095, 4, 200, 1400]];
  L.forEach(([n, x, y, r, dx, dy], i) => { const f = spring(t - B[i], 8.5, 7), p = g(i); item(n, X(x) + dx * (1 - f), Y(y) + dy * (1 - f), X(680) * (1 + .075 * p), r + (dx > 0 ? 22 : -22) * (1 - f) + 2.5 * p + .7 * Math.sin(t * 2 + i * 2), { lift: cl(1 - f) * .8 + .35 * p }); });
}
const T = [2.5, 5.5, 8.5, 11.5];
const S = [stay, pink, sand, pick, t => endCard(t, '#0e0e0e', '#fff', 'Classic Hoodie', 'logo_white')], start = [0, T[0] + .28, T[1] + .28, T[2] + .28, T[3] + .28];
const from = [[545, 960, '#fff'], [600, 540, '#fff'], [540, 950, '#fff'], [690, 1240, '#fff']];
function scene(t) { let i = 0; while (i < 4 && t >= T[i] + .55) i++; S[i](t - start[i]); if (i < 4) starCut(t, T[i], ...from[i], () => S[i + 1](Math.max(0, t - start[i + 1]))); }
run(14.5, scene, ['hoodie_black_back', 'hoodie_pink_back', 'hoodie_sand_back', 'logo_white']);
