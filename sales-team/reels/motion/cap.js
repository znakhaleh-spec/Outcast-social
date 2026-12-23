const { W, H, c, IMG, cl, lerp, pr, E, spring, ring, X, Y, bg, item, text, up, starPath, starCut, endCard, run } = require('./lib.js');
const RED = '#d3202f', INK = '#0e0e0e', CR = 'cap_black_red';
function top(t) {                                                        // the cap lands on the words and tops them off
  bg('#e8e6e3'); const L = 1.0, hit = t - L, mv = E.io(pr(t, 1.7, .55)), sq = hit > 0 ? 1 - .42 * Math.exp(-7 * hit) * Math.cos(17 * hit) : 1;
  const y1 = lerp(1080, Y(255), mv), y2 = lerp(1340, Y(489), mv), pop = i => ({ s: E.back(pr(t, -.4 + i * .05, .3)), sy: sq });
  c.save(); if (hit > 0) c.translate(0, 16 * Math.exp(-9 * hit) * Math.sin(hit * 60));
  text('Top', X(46), y1 + (hit > 0 ? 0 : 0), 281, RED, { ls: -.03, each: i => ({ ...pop(i), r: hit > 0 ? [-7, 2, 7][i] * Math.exp(-5 * hit) * Math.cos(12 * hit) : 0 }) });
  text('it off.', X(46), y2, 281, RED, { ls: -.03, each: i => i < 2 ? { s: E.back(pr(t, -.1 + i * .05, .3)), sy: lerp(sq, 1, .5) } : { s: E.back(pr(t, .5 + i * .045, .3)), sy: lerp(sq, 1, .5) } });
  const seat = y1 - 281 * .73 * sq - 175, fall = pr(t, .55, .45), y = hit < 0 ? lerp(-500, 1080 - 205 - 175, fall * fall) : lerp(seat, Y(940), mv), w = lerp(560, X(880), mv), x = lerp(345, X(500), mv);
  if (t > .55) item(CR, x, y - 190 * Math.sin(mv * Math.PI), w, hit < 0 ? 16 * (1 - fall) : -5 * ring(hit, 14, 5) + 14 * Math.sin(mv * Math.PI), { lift: hit < 0 ? .8 * (1 - fall) : .5 * Math.sin(mv * Math.PI), sy: hit > 0 ? 1 - .1 * Math.exp(-10 * hit) : 1 });
  if (t < 3.4) text('Classic Cap, black and red', X(58), Y(1400), 46, INK, { f: 'Sb', ls: -.01, mask: 1, each: up(t, 2.1, 46, .012) }); c.restore();
}
// one camera: poster -> print -> brim -> down into the yellow poster. cx, cy is the point on the poster the camera looks at.
function cam(t, draw) {
  const a = E.io(pr(t, 2.75, .6)), b = E.io(pr(t, 4.6, .45)), d = E.io(pr(t, 5.85, .5));
  const z = lerp(1, 2.05, a) + .05 * pr(t, 3.3, 1.3) , px = X(500), py = Y(932), cx = lerp(540, px, a), cy = lerp(960, py + 25, a) + b * 262 + d * 900;
  c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy); draw(); c.restore(); return d;
}
function macro(t) {
  const A = 3.25; // line art draws around the print, words land on empty crown
  if (t > A && t < 5.1) { const o = 1 - pr(t, 4.6, .2), dy = -760 * E.io(pr(t, 4.6, .45)), u = E.io(pr(t, A, .7)); c.save(); c.globalAlpha = o; c.translate(0, dy);
    text('Star and globe.', 540, 440, 122, '#fff', { f: 'Xb', ls: -.03, center: 1, mask: 1, each: up(t, A + .05, 122, .022) });
    text('Right up front.', 540, 1530, 66, '#fff', { f: 'Sb', ls: -.015, center: 1, mask: 1, each: up(t, A + .45, 62, .015) });
    c.strokeStyle = '#fff'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.ellipse(540, 935, 495, 372, -.1, -2.2, -2.2 + 6.28 * u); c.stroke();
    if (u > 0) { const th = -2.2 + 6.28 * u + pr(t, A + .7, 2) * 2.2, ex = 495 * Math.cos(th), ey = 372 * Math.sin(th), r = -.1; c.fillStyle = '#fff'; starPath(540 + ex * Math.cos(r) - ey * Math.sin(r), 935 + ex * Math.sin(r) + ey * Math.cos(r), 52, t * 3); c.fill(); } c.restore(); }
  if (t > 4.8 && t < 6.5) { const dy = -2300 * E.io(pr(t, 5.85, .5)); c.save(); c.translate(0, dy); const s = spring(t - 4.95, 12, 7);
    text('Flat brim.', 540, 1138, 205, '#fff', { f: 'Blk', ls: -.03, center: 1, each: i => { const q = pr(t, 4.85 + i * .03, .35); return { a: cl(q * 4), sy: lerp(.05, 1, E.back(q)) }; } }); c.restore(); }
}
const CAPS = [['cap_black', 325, 575], ['cap_white', 675, 575], ['cap_blue', 175, 885], [CR, 500, 885], ['cap_grey', 825, 885], ['cap_red', 325, 1195], ['cap_black_grey', 675, 1195]], NUM = ['One cap.', 'Two caps.', 'Three caps.', 'Four caps.', 'Five caps.', 'Six caps.', 'Seven caps.'];
const at = i => .25 + i * .25;
function seven(t) {                                                      // the headline counts the caps as they land
  bg('#e2b13c'); let n = 0; while (n < 6 && t >= at(n + 1)) n++; const G = 3.25, gather = E.in(pr(t, G, .45));
  const u = E.out(pr(t, at(n), .2)); if (t > at(0)) { if (n) text(NUM[n - 1], X(50), Y(175) - 175 * u, 162, INK, { f: 'Xb', ls: -.03, a: 1 - cl(u * 1.6) }); text(NUM[n], X(50), Y(175) + 150 * (1 - u), 162, INK, { f: 'Xb', ls: -.03, a: cl(u * 1.5) }); }
  text('One you.', X(50), Y(303), 162, INK, { f: 'Xb', ls: -.03, mask: 1, each: up(t, 2.25, 162, .035) });
  CAPS.forEach(([k, x, y], i) => { const q = t - at(i); if (q < 0) return; const f = E.out(pr(q, 0, .3)), wv = t > 2.25 ? Math.sin(cl((t - 2.25 - i * .07) / .5) * Math.PI) : 0, me = i == 3;
    const sx = lerp(X(x), 540, gather), sy = lerp(Y(y), 1010, gather); item(k, sx, sy - 42 * wv, X(300) * lerp(1.9, 1, f) * (me ? 1 + .9 * gather : 1 - .5 * gather), (i % 2 ? 14 : -14) * (1 - f) + 6 * wv * (i % 2 ? 1 : -1), { a: cl(f * 3), lift: .8 * (1 - f) + .3 * wv }); });
  if (gather > 0) item(CR, 540, lerp(Y(885), 1010, gather), X(300) * (1 + .9 * gather), 0, {});
  text('Classic Cap', X(58), Y(1400), 46, INK, { f: 'Sb', ls: -.01, mask: 1, each: up(t, .5, 46, .014) });
}
const Z = 9.5;
function scene(t) {
  if (t < 6.4) { const d = cam(t, () => top(t)); macro(t); if (d > 0) { c.save(); c.translate(0, H * (1 - d)); c.beginPath(); c.rect(0, 0, W, H + 40); c.clip(); seven(t - 6.0); c.restore(); } }
  else if (t < Z + .55) seven(t - 6.0); else endCard(t - Z - .28, RED, '#fff', 'Classic Cap', 'logo_white');
  if (t < Z + .55) starCut(t, Z, 540, 1010, '#fff', () => endCard(Math.max(0, t - Z - .28), RED, '#fff', 'Classic Cap', 'logo_white'));
}
run(12.5, scene, ['cap_black', 'cap_white', 'cap_blue', CR, 'cap_grey', 'cap_red', 'cap_black_grey', 'logo_white']);
