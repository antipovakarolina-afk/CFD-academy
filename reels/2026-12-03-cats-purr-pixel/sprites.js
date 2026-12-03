// Sprites built from shapes in a small buffer: 3-tone shading from the upper left, then a global 1-px ink outline.
import { px, C } from './px.js';
class Buf {
  constructor(w, h) { this.w = w; this.h = h; this.d = new Int16Array(w * h).fill(-1); }
  set(x, y, c) { x = Math.round(x); y = Math.round(y); if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.d[y * this.w + x] = c; }
  get(x, y) { return (x >= 0 && y >= 0 && x < this.w && y < this.h) ? this.d[y * this.w + x] : -1; }
  ell(cx, cy, rx, ry, base, shade, hi) {
    for (let y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (let x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) {
      const nx = (x + 0.5 - cx) / rx, ny = (y + 0.5 - cy) / ry, r = nx * nx + ny * ny; if (r > 1) continue;
      const v = -(nx * 0.7 + ny * 0.7); let c = base; if (shade !== undefined && (v < -0.55 || r > 0.82 && v < 0)) c = shade; if (hi !== undefined && v > 0.55 && r < 0.6) c = hi; this.set(x, y, c); } }
  tri(ax, ay, bx, by, cx, cy, c) {
    const minx = Math.floor(Math.min(ax, bx, cx)), maxx = Math.ceil(Math.max(ax, bx, cx)), miny = Math.floor(Math.min(ay, by, cy)), maxy = Math.ceil(Math.max(ay, by, cy));
    const s = (x1, y1, x2, y2, x3, y3) => (x1 - x3) * (y2 - y3) - (x2 - x3) * (y1 - y3);
    for (let y = miny; y <= maxy; y++) for (let x = minx; x <= maxx; x++) { const X = x + .5, Y = y + .5, d1 = s(X, Y, ax, ay, bx, by), d2 = s(X, Y, bx, by, cx, cy), d3 = s(X, Y, cx, cy, ax, ay);
      if (!((d1 < 0 || d2 < 0 || d3 < 0) && (d1 > 0 || d2 > 0 || d3 > 0))) this.set(x, y, c); } }
  rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, c); }
  outline(ink = C.ink) { const add = []; for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) if (this.get(x, y) < 0 && (this.get(x - 1, y) >= 0 && this.get(x - 1, y) !== ink || this.get(x + 1, y) >= 0 && this.get(x + 1, y) !== ink || this.get(x, y - 1) >= 0 && this.get(x, y - 1) !== ink || this.get(x, y + 1) >= 0 && this.get(x, y + 1) !== ink)) add.push([x, y]); add.forEach(([x, y]) => this.set(x, y, ink)); return this; }
  blit(x, y, flip = false) { x = Math.round(x); y = Math.round(y); for (let j = 0; j < this.h; j++) for (let i = 0; i < this.w; i++) { const c = this.d[j * this.w + (flip ? this.w - 1 - i : i)]; if (c >= 0) px(x + i, y + j, c); } }
}
const O = C.orange, OD = C.rust, OH = C.yellow, CR = C.cream, CRD = C.tan;
const cache = new Map();
function memo(key, f) { if (!cache.has(key)) cache.set(key, f()); return cache.get(key); }

// front-facing sitting cat; k = scale; mood: open | closed | wide | sneaky | blink
export function cat(k, mood = 'open') {
  return memo('cat' + k + mood, () => {
    const w = Math.round(34 * k), h = Math.round(36 * k), b = new Buf(w + 2, h + 2), K = (v) => v * k + 1;
    // tail (behind body), curling up on the right
    for (let a = 0; a <= 1; a += 0.04) { const x = K(24 + 7 * Math.sin(a * 2.2)), y = K(32 - a * 18); b.ell(x, y, 2.2 * k, 2.2 * k, O, OD, OH); }
    b.ell(K(15), K(26), 11 * k, 9.5 * k, O, OD, OH);                       // body
    b.ell(K(15), K(28), 5.5 * k, 6.5 * k, CR, CRD);                        // belly
    b.ell(K(10), K(34), 3.2 * k, 2 * k, CR, CRD); b.ell(K(20), K(34), 3.2 * k, 2 * k, CR, CRD);   // paws
    const ears = mood === 'wide' ? 1.5 : 0;                                 // scared: ears flatten outwards
    b.tri(K(5 - ears), K(10), K(6 - ears * 2), K(0 + ears * 2), K(12), K(6), O); b.tri(K(25 + ears), K(10), K(24 + ears * 2), K(0 + ears * 2), K(18), K(6), O);
    b.tri(K(6.5 - ears), K(8), K(7 - ears * 2), K(3 + ears * 2), K(10.5), K(6.5), C.salmon); b.tri(K(23.5 + ears), K(8), K(23 + ears * 2), K(3 + ears * 2), K(19.5), K(6.5), C.salmon);
    b.ell(K(15), K(12), 10.5 * k, 8 * k, O, OD, OH);                        // head
    b.ell(K(15), K(15.5), 5 * k, 3.6 * k, CR, CRD);                         // muzzle
    for (const sx of [-2, 0, 2]) for (let j = 0; j < 3 * k; j++) b.set(K(15 + sx), K(5) + j, OD);   // forehead stripes
    for (const sy of [22, 26]) for (let i = 0; i < 4 * k; i++) { b.set(K(5) + i, K(sy) + i * 0.3, OD); b.set(K(25) - i, K(sy) + i * 0.3, OD); }   // body stripes
    const ex = [K(10.5), K(19.5)], ey = K(11.5), es = Math.max(2, Math.round(2.2 * k));
    for (const x of ex) {
      if (mood === 'closed' || mood === 'blink') { for (let i = -es; i <= es; i++) b.set(x + i, ey + (mood === 'closed' ? Math.abs(i) * 0.5 - 1 : 0), C.ink); }
      else if (mood === 'sneaky' && x === ex[1]) { for (let i = -es; i <= es; i++) b.set(x + i, ey, C.ink); }
      else { const r = mood === 'wide' ? es + 1 : es; for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) if (i * i + j * j <= r * r) b.set(x + i, ey + j, C.green);
        for (let j = -r + 1; j <= r - 1; j++) b.set(x, ey + j, C.ink); if (mood === 'wide') b.set(x + 1, ey, C.ink); b.set(x - 1, ey - 1, C.white); }
    }
    b.set(K(15), K(14), C.salmon); b.set(K(15) - 1, K(14), C.salmon);      // nose
    for (let i = 1; i <= 2 * k; i++) { b.set(K(15) - i, K(16) + (i > k ? 1 : 0), C.ink); b.set(K(15) + i - 1, K(16) + (i > k ? 1 : 0), C.ink); }
    if (mood === 'wide') b.ell(K(15), K(17.5), 1.2 * k, 1.4 * k, C.dkred);   // gasp
    if (mood === 'sneaky') { b.ell(K(15), K(17.5), 1.2 * k, 1.0 * k, C.dkred); }
    return b.outline();
  });
}
// side-view walking cat, frame 0..3
export function catWalk(k, f) {
  return memo('walk' + k + f, () => {
    const w = Math.round(40 * k), h = Math.round(28 * k), b = new Buf(w + 2, h + 2), K = (v) => v * k + 1;
    const ph = f * Math.PI / 2;
    for (let a = 0; a <= 1; a += 0.05) b.ell(K(6 - a * 4), K(16 - a * 13 + Math.sin(a * 3 + ph) * 1.5), 1.8 * k, 1.8 * k, O, OD, OH);   // tail
    const legs = [[11, 0], [15, Math.PI], [24, Math.PI], [28, 0]];
    for (const [lx, o] of legs) { const sw = Math.sin(ph + o) * 2.2; for (let j = 0; j < 7; j++) b.ell(K(lx + sw * j / 7), K(19 + j), 1.6 * k, 1.3 * k, j > 5 ? CR : O, OD); }
    b.ell(K(19), K(16), 12 * k, 5.5 * k, O, OD, OH);                       // body
    b.ell(K(20), K(19), 7 * k, 2.2 * k, CR, CRD);
    for (const sx of [14, 18, 22]) for (let j = 0; j < 3 * k; j++) b.set(K(sx) + j * 0.3, K(11) + j, OD);
    b.tri(K(29), K(6), K(30), K(-0.5), K(33), K(5), O); b.tri(K(33), K(6), K(35), K(0), K(37), K(6), O);
    b.ell(K(33), K(9), 6 * k, 5.5 * k, O, OD, OH);                         // head
    b.ell(K(36), K(11), 3 * k, 2.4 * k, CR, CRD);
    b.set(K(35), K(8), C.green); b.set(K(35) + 1, K(8), C.ink); b.set(K(38.5), K(10.5), C.salmon);
    return b.outline();
  });
}
export function bone(k) { return memo('bone' + k, () => { const b = new Buf(Math.round(44 * k) + 2, Math.round(16 * k) + 2), K = v => v * k + 1;
  b.rect(K(6), K(5), 32 * k, 6 * k, C.cream); for (const [x, y] of [[5, 4], [5, 11], [39, 4], [39, 11]]) b.ell(K(x), K(y), 4 * k, 4 * k, C.cream, C.tan, C.white);
  for (let i = 0; i < 28 * k; i++) b.set(K(8) + i, K(6), C.white); return b.outline(); }); }
export function fish(k) { return memo('fish' + k, () => { const b = new Buf(Math.round(30 * k) + 2, Math.round(16 * k) + 2), K = v => v * k + 1;
  b.tri(K(2), K(2), K(2), K(14), K(9), K(8), C.sky); b.ell(K(17), K(8), 10 * k, 6 * k, C.sky, C.blue, C.cyan); b.set(K(23), K(6), C.ink); b.set(K(23), K(7), C.ink);
  for (let j = 0; j < 6 * k; j++) b.set(K(13), K(5) + j, C.blue); return b.outline(); }); }
export function bowl(k) { return memo('bowl' + k, () => { const b = new Buf(Math.round(34 * k) + 2, Math.round(14 * k) + 2), K = v => v * k + 1;
  b.ell(K(17), K(4), 15 * k, 3 * k, C.dkred); b.ell(K(17), K(4), 13 * k, 2 * k, C.brown);
  for (let y = 0; y < 9 * k; y++) { const half = (15 - y / k * 0.6) * k; b.rect(K(17) - half, K(5) + y, half * 2, 1, y < 2 * k ? C.red : C.dkred); } return b.outline(); }); }
export function heart(x, y, c = C.hot) { const R = ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...'];
  R.forEach((r, j) => { for (let i = 0; i < 7; i++) if (r[i] === '#') px(x + i, y + j, c); }); px(x + 1, y + 1, C.white); }
export function sparkle(x, y, c = C.lemon, s = 1) { px(x, y, c); for (let i = 1; i <= 2 * s; i++) { px(x + i, y, c); px(x - i, y, c); px(x, y + i, c); px(x, y - i, c); } }
export function cloud(x, y) { const b = memo('cloud', () => { const b = new Buf(42, 20); b.ell(12, 12, 9, 6, C.grey, C.dkgrey, C.silver); b.ell(22, 8, 10, 7, C.grey, C.dkgrey, C.silver); b.ell(31, 12, 9, 6, C.grey, C.dkgrey, C.silver); b.rect(6, 13, 31, 5, C.grey); return b.outline(); }); b.blit(x, y); }
export function bandage(x, y) { const b = memo('band', () => { const b = new Buf(18, 10); b.rect(1, 2, 16, 6, C.skin); b.rect(6, 2, 6, 6, C.cream); for (const [i, j] of [[7, 4], [9, 4], [8, 5], [10, 5]]) b.set(i, j, C.skin2); return b.outline(); }); b.blit(x, y); }
export function plant(x, y) { const b = memo('plant', () => { const b = new Buf(22, 34); for (const [cx, cy, rx, ry] of [[11, 8, 4, 7], [6, 12, 3, 6], [16, 12, 3, 6], [11, 15, 3, 5]]) b.ell(cx, cy, rx, ry, C.green, C.green2, C.lemon);
  b.rect(5, 21, 12, 11, C.rust); b.rect(4, 20, 14, 3, C.brown1); return b.outline(); }); b.blit(x, y); }
// 32×32 narrator portrait: a little phone with a search glass; talk = screen lines move
export function portrait(x, y, talk) { const b = memo('port' + talk, () => { const b = new Buf(32, 32);
  b.rect(2, 2, 28, 28, C.dknavy); b.ell(16, 16, 14, 14, C.plum, C.dkgrey, C.pink);
  b.rect(10, 4, 13, 24, C.ink); b.rect(11, 6, 11, 19, C.sky); b.rect(12, 9, 9, 3, C.white); b.set(19, 10, C.grey);
  for (let i = 0; i < 3; i++) b.rect(12, 14 + i * 3, talk && i === 1 ? 5 : 8, 1, C.white);
  b.ell(23, 21, 4, 4, C.lemon); b.ell(23, 21, 2.4, 2.4, C.cyan); for (let i = 0; i < 4; i++) b.set(26 + i, 24 + i, C.brown); b.rect(15, 26, 3, 1, C.dkgrey);
  return b; }); b.blit(x, y); }
export function cursor(x, y) { const R = ['##....', '#.#...', '#..##.', '#....#', '#..##.', '#.#...', '##....'];
  R.forEach((r, j) => { for (let i = 0; i < 6; i++) if (r[i] === '#') px(x + i, y + j, C.ink); else if (j > 0 && j < 6 && i > 0 && i < 5 && r.slice(0, i).includes('#') && r.slice(i).includes('#')) px(x + i, y + j, C.white); }); }
