// Poster motion kit: every frame is a pure function of time, drawn at 1080x1920 with real shutter blur.
const ROOT = process.env.MOTION || '/tmp/claude-0/s/370041570061/scratchpad/motion';
const { createCanvas, loadImage, GlobalFonts } = require(ROOT + '/node_modules/@napi-rs/canvas');
const { spawn } = require('child_process'), fs = require('fs');
const I = '/usr/share/fonts/opentype/inter/InterDisplay-';
for (const [k, f] of [['Blk', 'Black'], ['Xb', 'ExtraBold'], ['Sb', 'SemiBold']]) GlobalFonts.registerFromPath(I + f + '.otf', k);
GlobalFonts.registerFromPath('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf', 'Mono');
const W = 1080, H = 1920, FPS = 30, cv = createCanvas(W, H), c = cv.getContext('2d'), IMG = {};
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, u) => a + (b - a) * u;
const pr = (t, a, d) => cl((t - a) / d);
const E = { out: u => u >= 1 ? 1 : 1 - 2 ** (-10 * u), in: u => u <= 0 ? 0 : 2 ** (10 * u - 10), io: u => u < .5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2,
  back: u => 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2, soft: u => 1 - (1 - u) ** 3 };
const spring = (t, f = 9, d = 6) => t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(f * t);          // 0 -> 1 with overshoot
const ring = (t, f = 22, d = 7) => t <= 0 ? 0 : Math.exp(-d * t) * Math.sin(f * t);                 // decaying wobble after a hit
const X = x => x * 1.08, Y = y => y * 1.08 + 120;                                                    // poster coordinates -> video
async function load(names) { for (const n of names) for (const s of n.startsWith('logo') ? [''] : ['', '_s', '_l']) IMG[n + s] = await loadImage(`${ROOT}/img/${n}${s}.png`); }
function bg(col) {
  c.fillStyle = col; c.fillRect(-60, -60, W + 120, H + 120);
  c.save(); c.translate(W * .25, H * .1); c.scale(1, 1.18); let g = c.createRadialGradient(0, 0, 0, 0, 0, 1250); g.addColorStop(0, 'rgba(255,255,255,.17)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  c.fillStyle = g; c.fillRect(-900, -900, 3000, 3000); c.restore();
  g = c.createLinearGradient(0, H * .5, W * .2, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.16)'); c.fillStyle = g; c.fillRect(-60, -60, W + 120, H + 120);
}
// product with a contact shadow and a far shadow; lift (0..1) raises it off the poster
function item(n, x, y, w, rot = 0, o = {}) {
  const im = IMG[n], h = w * im.height / im.width, L = o.lift || 0, pad = .2 * w;
  if ((o.a ?? 1) <= 0) return;
  c.save(); c.globalAlpha *= o.a ?? 1; c.translate(x, y);
  const draw = (img, dx, dy, k, al, p) => { c.save(); c.globalAlpha *= al; c.translate(dx, dy); c.rotate(rot * Math.PI / 180); c.scale(k * (o.sx ?? 1), k * (o.sy || 1)); c.drawImage(img, -w / 2 - p, -h / 2 - p, w + 2 * p, h + 2 * p); c.restore(); };
  draw(IMG[n + '_l'], 20 * L, w * .032 + 150 * L, 1 + .05 * L, .42 - .16 * L, pad); draw(IMG[n + '_s'], 0, w * .008 + 40 * L, 1, .34 * (1 - L), pad); draw(im, 0, 0, 1, 1, 0);
  c.restore();
}
// text laid out letter by letter; f(i, n) returns {dx, dy, r, s, a, col, sy} for that letter. mask clips to the line.
function text(str, x, y, size, col, o = {}) {
  const fam = o.f || 'Blk', ls = (o.ls ?? -.015) * size; c.save(); c.font = `${size}px ${fam}`; c.textBaseline = 'alphabetic';
  const full = c.measureText(str).width + ls * (str.length - 1), x0 = o.center ? x - full / 2 : x;
  if (o.mask) { c.beginPath(); c.rect(x0 - size * .3, y - size * .98, full + size * .8, size * 1.24); c.clip(); }
  c.globalAlpha *= o.a ?? 1;
  for (let i = 0; i < str.length; i++) {
    const px = x0 + c.measureText(str.slice(0, i + 1)).width - c.measureText(str[i]).width + ls * i, p = o.each ? o.each(i, str.length) : {}, w = c.measureText(str[i]).width;
    if ((p.a ?? 1) <= 0) continue;
    c.save(); c.globalAlpha *= p.a ?? 1; c.translate(px + w / 2 + (p.dx || 0), y + (p.dy || 0)); c.rotate((p.r || 0) * Math.PI / 180); c.scale((p.s ?? 1) * (p.sx ?? 1), (p.s ?? 1) * (p.sy ?? 1));
    c.fillStyle = p.col || col; c.fillText(str[i], -w / 2, 0); c.restore();
  }
  c.restore(); return { x0, w: full };
}
const up = (t, t0, size, st = .03, d = .5) => i => ({ dy: size * 1.15 * (1 - E.out(pr(t, t0 + i * st, d))) });   // letters rise out of a mask
function starPath(x, y, r, rot = 0, w = .1) {                                                        // the four-point star from the logo
  c.beginPath(); for (let k = 0; k < 4; k++) { const a = rot + k * Math.PI / 2 - Math.PI / 2, b = a + Math.PI / 4, R = k % 2 ? r * .8 : r, R2 = k % 2 ? r : r * .8;
    if (!k) c.moveTo(x + Math.cos(a) * R, y + Math.sin(a) * R); c.quadraticCurveTo(x + Math.cos(b) * r * w, y + Math.sin(b) * r * w, x + Math.cos(a + Math.PI / 2) * R2, y + Math.sin(a + Math.PI / 2) * R2); } c.closePath();
}
// the star glints on the product, holds, then bursts open into the next poster
function starCut(t, t0, x, y, glint, next) {
  if (t < t0) return; const a = E.back(pr(t, t0, .22)), b = pr(t, t0 + .25, .3), spin = 1.6 * (1 - E.out(pr(t, t0, .5)));
  if (b < 1) { c.save(); c.shadowColor = glint; c.shadowBlur = 50; c.fillStyle = glint; starPath(x, y, 150 * a + 30 * b, spin); c.fill(); c.restore(); }
  if (b > 0) { const r = 14000 * b ** 4 + 150; c.save(); starPath(lerp(x, W / 2, b), lerp(y, H / 2, b), r, spin + b * .5, .1 + .25 * b); c.clip(); next(); c.restore(); }
}
function endCard(t, col, fg, product, logo) {
  bg(col); const w = 780, h = w * IMG[logo].height / IMG[logo].width, u = E.io(pr(t, -.2, .7));
  c.save(); c.beginPath(); c.moveTo(0, 500); c.lineTo(190 + 860 * u, 500); c.lineTo(110 + 860 * u, 900); c.lineTo(0, 900); c.clip(); c.drawImage(IMG[logo], 540 - w / 2, 690 - h / 2, w, h); c.restore();
  const g = pr(t, .75, .5); if (g > 0 && g < 1) { c.fillStyle = fg; starPath(540 - w / 2 + w * .693, 690 - h / 2 + h * .15, 120 * Math.sin(g * Math.PI), g * 1.2); c.fill(); }
  // search bar that types the shop name
  const o = E.back(pr(t, .45, .4)), bw = 850 * cl(o, 0, 1.1), y = 1010; if (o > .05) { c.fillStyle = '#fff'; c.beginPath(); c.roundRect(540 - bw / 2, y - 66, bw, 132, 66); c.fill(); }
  if (o >= .8) { c.strokeStyle = '#0e0e0e'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.arc(188, y - 5, 21, 0, 7); c.moveTo(204, y + 11); c.lineTo(219, y + 26); c.stroke(); }
  const s = 'OutcastClothings', n = Math.floor(cl((t - .85) / .045, 0, s.length)); if (n) text(s.slice(0, n), 255, y + 25, 72, '#0e0e0e', { f: 'Xb', ls: -.02 });
  if (t > .8 && (n < s.length || t * 2 % 1 < .5)) { c.font = '72px Xb'; c.fillStyle = '#0e0e0e'; const tw = n ? c.measureText(s.slice(0, n)).width - .02 * 72 * n : 0; c.fillRect(262 + tw, y - 36, 5, 72); }
  text('Search us on Etsy', 540, 1165, 50, fg, { f: 'Sb', ls: -.01, center: 1, mask: 1, each: up(t, 1.0, 50, .012) }); text(product, 540, 1235, 50, fg, { f: 'Sb', ls: -.01, center: 1, mask: 1, each: up(t, 1.2, 50, .012), a: .75 });
}
// node x.js sheet.png 0,1,2  -> preview frames | node x.js part.mp4 seg 0 100 -> silent frames 0..99 | node x.js len -> frame count
// ---- edit effects: applied to the finished picture, on top of any scene ----
const g1 = createCanvas(W, H), G1 = g1.getContext('2d'), g2 = createCanvas(W, H), G2 = g2.getContext('2d');
const grab = () => { G1.globalCompositeOperation = 'copy'; G1.drawImage(cv, 0, 0); };
function rgb(d, dy = 0) {                                                                            // colour channels pulled apart
  if (Math.abs(d) < 1) return; grab(); c.save(); c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'lighter';
  [['#f00', -d, -dy], ['#0f0', 0, 0], ['#00f', d, dy]].forEach(([k, x, y]) => { G2.globalCompositeOperation = 'copy'; G2.drawImage(g1, 0, 0); G2.globalCompositeOperation = 'multiply'; G2.fillStyle = k; G2.fillRect(0, 0, W, H); c.drawImage(g2, x - Math.abs(d), y - Math.abs(dy), W + 2 * Math.abs(d), H + 2 * Math.abs(dy)); }); c.restore();
}
function slices(t, amt, n = 14) {                                                                    // torn horizontal bands, new tear 15 times a second
  if (amt < 1) return; grab(); let r = Math.floor(t * 15 + 3) * 7919 % 2147483647; const R = () => (r = (r * 16807) % 2147483647) / 2147483647; R();
  for (let i = 0; i < n; i++) { const y = R() * H, h = 20 + R() * 130, x = (R() - .5) * 2 * amt; c.drawImage(g1, 0, y, W, h, x, y, W, h); c.drawImage(g1, 0, y, W, h, x + (x > 0 ? -W : W), y, W, h); }
}
function zoomBlur(a, x = W / 2, y = H / 2, n = 10) { if (a < .004) return; grab(); c.save(); for (let i = 1; i <= n; i++) { const s = 1 + a * i / n; c.globalAlpha = 1 / (i + 1); c.setTransform(s, 0, 0, s, x * (1 - s), y * (1 - s)); c.drawImage(g1, 0, 0); } c.restore(); }
function flash(a, col = '#fff') { if (a > .01) { c.save(); c.globalAlpha = cl(a); c.fillStyle = col; c.fillRect(-90, -90, W + 180, H + 180); c.restore(); } }
function negative() { c.save(); c.globalCompositeOperation = 'difference'; c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); c.restore(); }
function shake(hit, amt) { const e = hit < 0 ? 0 : amt * Math.exp(-hit * 11); c.translate(e * Math.sin(hit * 83), e * Math.cos(hit * 71)); }
function halftone(n, w, step, col) {                                                                 // the real photo printed as ink dots
  const h = Math.round(w * IMG[n].height / IMG[n].width), a = createCanvas(w, h), g = a.getContext('2d'); g.drawImage(IMG[n], 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data, o = createCanvas(w, h), q = o.getContext('2d');
  q.drawImage(IMG[n], 0, 0, w, h); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#fff'; q.fillRect(0, 0, w, h); q.globalCompositeOperation = 'source-atop'; q.fillStyle = col;
  for (let j = 0, k = 0; j < h; j += step / 2, k++) for (let x = k % 2 ? step / 2 : 0; x < w; x += step) { const i = (Math.floor(j) * w + Math.floor(x)) * 4; if (d[i + 3] < 128) continue; const L = (d[i] + d[i + 1] + d[i + 2]) / 765, v = cl((.985 - L) * (L > .8 ? 3.2 : 1.25)); if (v > .04) { q.beginPath(); q.arc(x, j, step * .56 * Math.sqrt(v), 0, 7); q.fill(); } }
  return o;
}
function fit(str, x, y, w, sy, col, f = 'Blk', stroke) {                                                   // one word stretched to an exact width; y is the top of the letters
  c.save(); c.font = `300px ${f}`; const m = c.measureText(str), l = -m.actualBoundingBoxLeft * -1, k = w / (m.actualBoundingBoxRight + m.actualBoundingBoxLeft); c.translate(x, y); c.scale(k, sy); c.textBaseline = 'alphabetic';
  if (stroke) { c.strokeStyle = col; c.lineWidth = stroke / Math.min(k, sy); c.lineJoin = 'round'; c.strokeText(str, m.actualBoundingBoxLeft, 218); } else { c.fillStyle = col; c.fillText(str, m.actualBoundingBoxLeft, 218); } c.restore();
}
function look(n, u, v, w, x = W / 2, y = H / 2, rot = 0, o = {}) { const h = w * IMG[n].height / IMG[n].width, a = rot * Math.PI / 180, dx = (.5 - u) * w, dy = (.5 - v) * h; item(n, x + dx * Math.cos(a) - dy * Math.sin(a), y + dx * Math.sin(a) + dy * Math.cos(a), w, rot, o); }
// second end card: rows of the shop name sliding past, logo on a bar
function endWall(t, col, fg, bar, product, logo) {
  bg(col); for (let i = 0; i < 9; i++) { const o = (i % 2 ? 1 : -1) * t * 130 - 500; c.save(); c.globalAlpha = i == 4 ? 0 : .28; c.translate(o, 60 + i * 205); fit('OUTCASTCLOTHINGS', 0, 0, 1900, .75, fg, 'Blk', 4); c.restore(); }
  const u = E.out(pr(t, -.05, .4)); c.fillStyle = bar; c.fillRect(0, 960 - 330 * u, W, 660 * u); if (u < .3) return; c.save(); c.beginPath(); c.rect(0, 960 - 330 * u, W, 660 * u); c.clip();
  const w = 820 * lerp(1.25, 1, E.out(pr(t, .05, .5))), h = w * IMG[logo].height / IMG[logo].width; c.drawImage(IMG[logo], 540 - w / 2, 830 - h / 2, w, h); c.restore(); const ink = logo == 'logo_white' ? '#fff' : '#0e0e0e';
  text('OutcastClothings', 540, 1085, 96, ink, { f: 'Xb', ls: -.03, center: 1, mask: 1, each: up(t, .35, 96, .018) }); text('Search it on Etsy', 540, 1165, 50, ink, { f: 'Sb', ls: -.01, center: 1, mask: 1, each: up(t, .6, 50, .012) }); text(product, 540, 1235, 46, ink, { f: 'Sb', ls: -.01, center: 1, mask: 1, each: up(t, .8, 46, .012), a: .7 });
}
function glow(n, x, y, w, rot, col, blur, o = {}) { const h = w * IMG[n].height / IMG[n].width; c.save(); c.translate(x, y); c.rotate(rot * Math.PI / 180); c.shadowColor = col; c.shadowBlur = blur; c.drawImage(IMG[n], -w / 2, -h / 2, w, h); c.restore(); }
async function run(dur, scene, names) {
  const N = Math.round(dur * FPS); if (process.argv[2] === 'len') return console.log(N);
  await load(names); const out = process.argv[2], seg = process.argv[3] === 'seg', ts = !seg && process.argv[3], F0 = +process.argv[4], F1 = Math.min(N, +process.argv[5]);
  if (ts) { const L = ts.split(',').map(Number), k = +process.env.K || .3, sheet = createCanvas(W * k * L.length, H * k), s = sheet.getContext('2d'); L.forEach((t, i) => { c.setTransform(1, 0, 0, 1, 0, 0); scene(t); s.drawImage(cv, i * W * k, 0, W * k, H * k); }); fs.writeFileSync(out, sheet.toBuffer('image/png')); return; }
  const SUB = 12, p = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', '' + FPS, '-i', '-',
    '-vf', 'noise=alls=3:allf=t,scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const acc = new Uint16Array(W * H * 4), buf = Buffer.alloc(W * H * 4);
  for (let f = F0; f < F1; f++) { acc.fill(0); for (let k = 0; k < SUB; k++) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; scene((f + k / SUB * .55) / FPS); const d = cv.data(); for (let i = 0; i < acc.length; i++) acc[i] += d[i]; }
    for (let i = 0; i < acc.length; i++) buf[i] = acc[i] / SUB; if (!p.stdin.write(Buffer.from(buf))) await new Promise(r => p.stdin.once('drain', r)); }
  p.stdin.end(); await new Promise(r => p.on('close', r)); console.log('ok', out);
}
module.exports = { W, H, c, IMG, cl, lerp, pr, E, spring, ring, X, Y, bg, item, text, up, starPath, starCut, endCard, run, createCanvas, rgb, slices, zoomBlur, flash, negative, shake, halftone, fit, look, endWall, glow };
