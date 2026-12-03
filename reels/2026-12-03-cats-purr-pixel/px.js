// Indexed framebuffer 180×320, ENDESGA-32 palette (free palette), LUTs, Bayer dither, mosaic, presentation.
import { GLYPH, textWidth } from './font.js';
export const W = 180, H = 320;
export const PAL = ['be4a2f','d77643','ead4aa','e4a672','b86f50','733e39','3e2731','a22633','e43b44','f77622','feae34','fee761',
  '63c74d','3e8948','265c42','193c3e','124e89','0099db','2ce8f5','ffffff','c0cbdc','8b9bb4','5a6988','3a4466','262b44','181425',
  'ff0044','68386c','b55088','f6757a','e8b796','c28569'].map(h => [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4), 16)]);
export const C = { rust: 0, brown1: 1, cream: 2, tan: 3, brown: 4, dkbrown: 5, darker: 6, dkred: 7, red: 8, orange: 9, yellow: 10, lemon: 11,
  green: 12, green2: 13, dkgreen: 14, dkgreen2: 15, blue: 16, sky: 17, cyan: 18, white: 19, silver: 20, grey: 21, dkgrey: 22, navy: 23,
  dknavy: 24, ink: 25, hot: 26, plum: 27, pink: 28, salmon: 29, skin: 30, skin2: 31 };
export const fb = new Uint8Array(W * H);
const lum = (c) => 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2];
// darker-by-one-step table by luminance with gamma (never by rank); protected indices are kept
export const PROTECT = new Set([C.lemon]);
function nearest(rgb, exclude) {
  let best = 0, bd = 1e9;
  PAL.forEach((p, i) => { if (exclude && exclude(i)) return; const d = (p[0] - rgb[0]) ** 2 * 0.3 + (p[1] - rgb[1]) ** 2 * 0.59 + (p[2] - rgb[2]) ** 2 * 0.11; if (d < bd) { bd = d; best = i; } });
  return best;
}
export const DARK = PAL.map((p, i) => PROTECT.has(i) ? i : nearest(p.map(v => v * 0.62 + 4), j => lum(PAL[j]) >= lum(p) - 6 && j !== C.ink));
export const STORM = PAL.map((p, i) => PROTECT.has(i) ? i : nearest([p[0] * 0.55, p[1] * 0.62, p[2] * 0.9 + 20]));
export const ID = PAL.map((_, i) => i);
export function compose(a, b) { return a.map(i => b[i]); }
export const BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]];
export const bayer = (x, y) => (BAYER[y & 3][x & 3] + 0.5) / 16;
export function clear(c) { fb.fill(c); }
export function px(x, y, c) { x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < W && y < H) fb[y * W + x] = c; }
export function rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, c); }
export function drect(x, y, w, h, c1, c2, f) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, bayer(x + i, y + j) < f ? c2 : c1); }
export function vgrad(x, y, w, h, cols) { // dithered vertical gradient through a ramp of indices
  for (let j = 0; j < h; j++) { const v = j / Math.max(1, h - 1) * (cols.length - 1), k = Math.floor(v), f = v - k;
    for (let i = 0; i < w; i++) px(x + i, y + j, bayer(x + i, y + j) < f ? cols[Math.min(k + 1, cols.length - 1)] : cols[k]); } }
export function line(x0, y0, x1, y1, c) { x0 |= 0; y0 |= 0; x1 |= 0; y1 |= 0; const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = dx + dy;
  for (;;) { px(x0, y0, c); if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx; } if (e2 <= dx) { e += dx; y0 += sy; } } }
export function disc(cx, cy, r, c, ry) { ry = ry || r; for (let j = -ry; j <= ry; j++) for (let i = -r; i <= r; i++) if ((i * i) / (r * r) + (j * j) / (ry * ry) <= 1) px(cx + i, cy + j, c); }
export function ring(cx, cy, r, c, f = 1) { for (let a = 0; a < 6.283; a += 0.5 / r) { const x = Math.round(cx + r * Math.cos(a)), y = Math.round(cy + r * Math.sin(a)); if (bayer(x, y) < f) px(x, y, c); } }
// sprite from ASCII rows: map char → index ('.' transparent); flip horizontally
export function spr(rows, x, y, map, flip = false) {
  const w = rows[0].length;
  rows.forEach((r, j) => { for (let i = 0; i < w; i++) { const ch = r[flip ? w - 1 - i : i]; if (ch === '.' || ch === ' ') continue; const c = map[ch]; if (c !== undefined) px(x + i, y + j, c); } });
}
export function text(s, x, y, c, shadow = C.ink, scale = 1) {
  let cx = x;
  for (const ch of s) { const g = GLYPH[ch] || GLYPH[' ']; const gw = g[0].length;
    for (let j = 0; j < 7; j++) for (let i = 0; i < gw; i++) if (g[j][i] === '#') {
      for (let a = 0; a < scale; a++) for (let b = 0; b < scale; b++) { if (shadow !== null) px(cx + i * scale + a + 1, y + j * scale + b + 1, shadow); }
    }
    for (let j = 0; j < 7; j++) for (let i = 0; i < gw; i++) if (g[j][i] === '#') for (let a = 0; a < scale; a++) for (let b = 0; b < scale; b++) px(cx + i * scale + a, y + j * scale + b, c);
    cx += (gw + 1) * scale; }
  return cx - x;
}
// title text: 8-neighbour ink outline, row-by-row gradient
export function title(s, x, y, ramp, scale = 2, f = 1) {
  const w = textWidth(s) * scale, hh = 7 * scale, tmp = new Uint8Array((w + 4) * (hh + 4));
  let cx = 2; for (const ch of s) { const g = GLYPH[ch] || GLYPH[' ']; const gw = g[0].length;
    for (let j = 0; j < 7; j++) for (let i = 0; i < gw; i++) if (g[j][i] === '#') for (let a = 0; a < scale; a++) for (let b = 0; b < scale; b++) tmp[(2 + j * scale + b) * (w + 4) + cx + i * scale + a] = 1;
    cx += (gw + 1) * scale; }
  for (let j = 0; j < hh + 4; j++) for (let i = 0; i < w + 4; i++) {
    const X = x + i - 2, Y = y + j - 2; if (bayer(X, Y) >= f) continue;
    if (tmp[j * (w + 4) + i]) px(X, Y, ramp[Math.min(ramp.length - 1, Math.floor((j - 2) / hh * ramp.length))]);
    else { let n = 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const jj = j + b, ii = i + a; if (jj >= 0 && ii >= 0 && jj < hh + 4 && ii < w + 4 && tmp[jj * (w + 4) + ii]) n++; } if (n) px(X, Y, C.ink); }
  }
  return w;
}
export function mosaic(b) { if (b <= 1) return; for (let y = 0; y < H; y += b) for (let x = 0; x < W; x += b) { const c = fb[y * W + x]; for (let j = 0; j < b && y + j < H; j++) for (let i = 0; i < b && x + i < W; i++) fb[(y + j) * W + x + i] = c; } }
export function dissolve(c, f) { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (bayer(x, y) < f) fb[y * W + x] = c; }
export function shift(dx, dy) { if (!dx && !dy) return; const cp = fb.slice(); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const sx = x - dx, sy = y - dy; fb[y * W + x] = (sx >= 0 && sy >= 0 && sx < W && sy < H) ? cp[sy * W + sx] : C.ink; } }
let small, sctx, img;
export function present(ctx, lut) {
  if (!small) { small = document.createElement('canvas'); small.width = W; small.height = H; sctx = small.getContext('2d'); img = sctx.createImageData(W, H); }
  const d = img.data; for (let i = 0; i < W * H; i++) { const p = PAL[lut[fb[i]]]; d[i * 4] = p[0]; d[i * 4 + 1] = p[1]; d[i * 4 + 2] = p[2]; d[i * 4 + 3] = 255; }
  sctx.putImageData(img, 0, 0); ctx.imageSmoothingEnabled = false; ctx.drawImage(small, 0, 0, ctx.canvas.width, ctx.canvas.height);
}
