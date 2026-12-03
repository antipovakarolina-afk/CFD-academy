import { W, H, C, fb, clear, px, rect, drect, vgrad, line, disc, ring, text, title, mosaic, dissolve, shift, present, ID, DARK, STORM, bayer } from './px.js';
import { textWidth, wrap, LH } from './font.js';
import { cat, catWalk, bone, fish, bowl, heart, sparkle, cloud, bandage, plant, portrait, cursor } from './sprites.js';
import { DUR, VO, VDUR, CUT, T } from './timeline.js';

const SUB = { l1: "HOW DO CATS PURR? LET'S CHECK THE STATS.", l2: 'TINY THROAT MUSCLES TWITCH ABOUT 25 TIMES A SECOND, AS THE CAT BREATHES IN AND OUT.',
  l3: "CATS PURR WHEN THEY'RE HAPPY, BUT ALSO WHEN THEY'RE SCARED OR HURT. IT HELPS THEM CALM DOWN.", l4: 'SOME SCIENTISTS THINK THE VIBRATION MIGHT EVEN HELP BONES HEAL.',
  l5: "AND THE SNEAKY PURR HIDES A LITTLE CRY, LIKE A BABY'S. IT WORKS EVERY TIME." };
const cv = document.getElementById('c'); cv.width = innerWidth; cv.height = innerHeight; const ctx = cv.getContext('2d');
const seg = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const eo = (x) => 1 - (1 - x) ** 3;
const step = (t, fps) => Math.floor(t * fps) / fps;            // sprite stepping

// ---------- UI ----------
function win(x, y, w, h, slide = 1) {           // layered rounded border (ink / white / silver), dithered dark-blue fill
  if (slide <= 0) return; const sh = Math.round((1 - eo(slide)) * (h + 8)); y += sh; if (y >= H) return;
  rect(x + 1, y, w - 2, h, C.ink); rect(x, y + 1, w, h - 2, C.ink);
  rect(x + 2, y + 1, w - 4, h - 2, C.white); rect(x + 1, y + 2, w - 2, h - 4, C.white);
  rect(x + 2, y + 2, w - 4, h - 4, C.silver);
  vgrad(x + 3, y + 3, w - 6, h - 6, [C.blue, C.navy, C.dknavy]);
  return sh;
}
function topMsg(t, msgs) {      // thin top window; the newest message wins
  const cur = msgs.filter(m => t >= m[0]).pop(); if (!cur) return;
  win(4, 4, 172, 19, seg(t, msgs[0][0], msgs[0][0] + 0.3)); const s = cur[1], n = Math.floor((t - cur[0]) * 40);
  text(s.slice(0, n), 90 - Math.round(textWidth(s) / 2), 10, C.white);
}
function dialog(t) {            // the subtitle box with the narrator portrait
  let id = null; for (const k of Object.keys(VO)) { const a = VO[k], b = a + Math.max(1.8, VDUR[k] + 0.6); if (t >= a - 0.25 && t < b) id = k; }
  if (!id) return; const a = VO[id], b = a + Math.max(1.8, VDUR[id] + 0.6);
  const sl = Math.min(seg(t, a - 0.25, a), id === 'l5' ? 1 - seg(t, b - 0.05, b + 0.25) : 1);
  const sh = win(2, 238, 176, 80, sl); if (sh === undefined || sh > 70) return;
  const y0 = 238 + sh, talking = t < a + VDUR[id] && Math.floor(t * 8) % 2 === 0; portrait(8, y0 + 8, talking);
  const lines = wrap(SUB[id], 126); const total = Math.floor(Math.max(0, t - a) * 40); let n = total;
  lines.forEach((ln, i) => { if (n <= 0) return; text(ln.slice(0, n), 46, y0 + 8 + i * LH, C.white); n -= ln.length + 1; });
  if (total > SUB[id].length && Math.floor(t * 3) % 2 === 0) text('v', 166, y0 + 66, C.white);
}

// ---------- sets ----------
function livingRoom(dark = false) {
  vgrad(0, 0, W, 196, [C.dknavy, C.navy, C.plum]);
  for (let x = 0; x < W; x += 12) for (let y = 30; y < 190; y++) if ((y + x) % 24 === 0) px(x + 6, y, C.navy);   // wallpaper diamonds
  rect(18, 56, 54, 48, C.ink); rect(20, 58, 50, 44, C.dknavy); vgrad(21, 59, 48, 42, [C.dknavy, C.blue]);        // window
  disc(54, 72, 7, C.lemon); disc(57, 70, 6, C.blue); for (const [sx, sy] of [[28, 66], [36, 88], [62, 92], [30, 80]]) px(sx, sy, C.white);
  rect(44, 58, 2, 44, C.ink); rect(20, 79, 50, 2, C.ink);
  rect(112, 64, 46, 34, C.ink); rect(114, 66, 42, 30, C.brown1); rect(117, 69, 36, 24, C.cream); disc(135, 82, 6, C.salmon); heart(132, 79, C.hot); // picture
  vgrad(0, 196, W, 42, [C.brown, C.dkbrown]); for (let y = 200; y < 238; y += 7) rect(0, y, W, 1, C.darker);
  for (let i = 0; i < 6; i++) rect(((i * 37) % W), 203 + (i % 5) * 7, 1, 6, C.darker);
  disc(90, 214, 58, C.pink, 12); disc(90, 214, 50, C.plum, 9); disc(90, 214, 42, C.pink, 7);   // rug
  plant(150, 168);
}
function purrWaves(cx, cy, r0, t, c = C.lemon) {
  for (let k = 0; k < 3; k++) { const ph = ((t * 2.2 + k / 3) % 1); const r = r0 + Math.round(ph * 14); ring(cx, cy, r, c, 1 - ph); }
}
function catFront(cx, by, k, mood, t, vib = 0) {
  const s = cat(k, mood); const v = vib ? (Math.floor(t * 24) % 2) : 0; s.blit(cx - s.w / 2 + v, by - s.h);
}
function hpWin(t, hp) {
  win(98, 27, 78, 27, seg(t, 0.6, 0.9)); text('YOU', 105, 33, C.white); text('HP', 128, 33, C.lemon);
  text(String(hp).padStart(2, ' ') + '/99', 141, 33, C.white);
  rect(105, 44, 64, 4, C.ink); rect(106, 45, Math.round(62 * hp / 99), 2, hp < 25 ? C.red : C.green);
}

// ---------- shots ----------
function shot1(t) {
  livingRoom(); const purring = t > T.purr1;
  const mood = purring ? 'closed' : (Math.floor(t * 12) % 30 === 0 ? 'blink' : 'open');
  if (purring) purrWaves(90, 160, 30, t);
  catFront(90, 216, 1.7, mood, t, purring);
  const hp = Math.round(12 + 28 * eo(seg(t, T.hp0, T.hp1)));
  hpWin(t, hp);
  if (t > T.hp0 && t < T.hp1 + 0.4) text('+' + (hp - 12), 150, 58 - Math.round(seg(t, T.hp0, T.hp1) * 6), C.green);
  topMsg(t, [[T.wild, 'A WILD CAT!'], [T.purr1, 'CAT IS PURRING...']]);
}
function shot2(t) {
  vgrad(0, 0, W, 238, [C.dknavy, C.navy, C.dknavy]);
  for (let y = 0; y < 238; y += 2) for (let x = (y / 2) % 4; x < W; x += 4) if (bayer(x, y) < 0.12) px(x, y, C.blue);
  const m = seg(t, T.menu, T.menu + 0.3);
  win(4, 6, 60, 56, m);
  ['MEOW', 'PURR', 'NAP', 'HISS'].forEach((s, i) => text(s, 20, 14 + i * 11, i === 1 && t > T.sel ? C.lemon : C.white));
  const ci = t < T.cur1 ? 0 : 1; const bob = (t > T.sel ? 0 : Math.floor(t * 4) % 2); if (m >= 1) cursor(8 + bob, 14 + ci * 11);
  const d = seg(t, T.sel, T.sel + 0.3);
  if (t > T.sel) { win(68, 6, 108, 84, d); text('PURR', 76, 13, C.lemon); text('LV 99', 140, 13, C.white);
    const rows = [['SPEED', '25/SEC'], ['WORKS', 'IN + OUT'], ['SOURCE', 'THROAT']];
    rows.forEach(([a, b], i) => { if (t > T.row[i]) { text(a, 76, 31 + i * 16, C.silver); text(b, 120, 31 + i * 16, C.white); } }); }
  // cat medium, vibrating, with throat glow
  purrWaves(90, 178, 26, t, C.lemon); catFront(90, 232, 1.9, 'closed', t, true);
  if (t > T.row[2]) { const f = (Math.floor(t * 12) % 2) ? 1 : 0.5; ring(90, 206, 4, C.lemon, f); ring(90, 206, 6, C.lemon, f * 0.6); }
  if (t > T.row[0]) { const n = Math.min(25, Math.floor((t - T.row[0]) * 25)); text(String(n) + 'X', 8, 120, C.lemon); text('/SEC', 8, 130, C.white); }
  if (t > T.row[1]) { const inn = Math.floor(t * 2) % 2 === 0; text(inn ? 'IN' : 'OUT', 150, 124, inn ? C.cyan : C.salmon); }
}
function camX(t) {
  const p1 = eo(seg(t, T.pan1[0], T.pan1[1])) * 180, p2 = eo(seg(t, T.pan2[0], T.pan2[1])) * 180; return Math.round(p1 + p2);
}
function shot3(t) {
  const cx = camX(t), room = cx < 90 ? 0 : cx < 270 ? 1 : 2;
  // wall and floor (layer 1×)
  for (let r = 0; r < 3; r++) { const ox = r * 180 - cx; if (ox > W || ox < -180) continue;
    const walls = [[C.sky, C.cyan], [C.dknavy, C.navy], [C.silver, C.white]][r];
    for (let y = 0; y < 196; y++) for (let x = 0; x < 180; x++) { const X = ox + x; if (X < 0 || X >= W) continue; px(X, y, bayer(X, y) < y / 196 ? walls[1] : walls[0]); }
    rect(ox, 196, 180, 42, [C.tan, C.dkbrown, C.grey][r]); for (let y = 202; y < 238; y += 8) rect(ox, y, 180, 1, [C.brown, C.darker, C.dkgrey][r]);
    // windows / props per room
    rect(ox + 30, 60, 60, 50, C.ink); rect(ox + 32, 62, 56, 46, r === 0 ? C.sky : r === 1 ? C.dknavy : C.cream);
    if (r === 0) { disc(ox + 70, 78, 9, C.lemon); for (let i = 0; i < 8; i++) { const a = i * 0.785 + t; px(ox + 70 + Math.round(13 * Math.cos(a)), 78 + Math.round(13 * Math.sin(a)), C.lemon); } }
    if (r === 1) { cloud(ox + 38, 66); for (let i = 0; i < 14; i++) { const rx = ox + 36 + (i * 7) % 50, ry = 84 + ((i * 11 + Math.floor(t * 24) * 3) % 22); line(rx, ry, rx - 1, ry + 3, C.sky); }
      if (Math.floor(t * 24) % 37 < 2) { line(ox + 60, 80, ox + 55, 92, C.lemon); line(ox + 55, 92, ox + 62, 104, C.lemon); } }
    if (r === 2) { rect(ox + 52, 70, 16, 30, C.red); rect(ox + 44, 78, 32, 14, C.red); rect(ox + 54, 72, 12, 26, C.white); rect(ox + 46, 80, 28, 10, C.white); rect(ox + 56, 74, 8, 22, C.red); rect(ox + 48, 82, 24, 6, C.red); }
    rect(ox + 30, 108, 60, 3, C.ink); }
  // the cat: walks during pans (8 fps), sits and purrs on holds
  const moving = (t > T.pan1[0] && t < T.pan1[1]) || (t > T.pan2[0] && t < T.pan2[1]);
  const mood = room === 0 ? 'closed' : room === 1 ? 'wide' : (t > T.calm ? 'closed' : 'open');
  if (moving) { const s = catWalk(1.4, Math.floor(t * 8) % 4); s.blit(90 - s.w / 2, 232 - s.h); }
  else { purrWaves(90, 170, 26, t, room === 1 ? C.cyan : C.lemon); catFront(90, 232, 1.6, mood, t, true); if (room === 2) bandage(100, 190); }
  // foreground plants (layer 1.6×)
  for (let i = 0; i < 4; i++) { const fx = Math.round(i * 150 - cx * 1.6) % 600; if (fx > -30 && fx < W) plant(fx, 206); }
  // status window
  const st = room === 0 ? ['HAPPY', C.hot] : room === 1 ? ['SCARED', C.sky] : t > T.calm ? ['CALM', C.green] : ['HURT', C.red];
  win(4, 4, 172, 19, seg(t, CUT.s3, CUT.s3 + 0.3)); text('STATUS:', 12, 10, C.white); text(st[0], 60, 10, st[1]);
  if (room === 0 || st[0] === 'CALM') heart(150, 9, C.hot);
  return room === 1 ? STORM : ID;
}
function shot4(t) {
  vgrad(0, 0, W, 238, [C.darker, C.plum, C.darker]);
  win(4, 6, 172, 52, seg(t, T.inv, T.inv + 0.3));
  ['FISH', 'YARN', 'BONE'].forEach((s, i) => { text(s, 22, 13 + i * 13, i === 2 && t > T.cur2[1] ? C.lemon : C.white); text('X' + [3, 1, 1][i], 150, 13 + i * 13, C.silver); });
  const ci = t < T.cur2[0] ? 0 : t < T.cur2[1] ? 1 : 2; if (t > T.inv + 0.3) cursor(9 + (Math.floor(t * 4) % 2), 13 + ci * 13);
  if (t > T.desc) { win(4, 62, 172, 34, seg(t, T.desc, T.desc + 0.3)); text('PURR: 25-50 HZ', 12, 69, C.white); text('HELPS BONES HEAL?', 12, 81, t > T.heal ? C.lemon : C.silver); }
  const b = bone(2); const by = 158 + (Math.floor(t * 24) % 2);
  if (t > T.desc) { for (let k = 0; k < 4; k++) { const ph = (t * 1.5 + k / 4) % 1; ring(90, 172, 20 + Math.round(ph * 40), C.lemon, 1 - ph); } }
  b.blit(90 - b.w / 2, by);
  if (t > T.heal) { for (let i = 0; i < 5; i++) { const ph = (t * 0.9 + i / 5) % 1; text('+', 40 + i * 25, 210 - Math.round(ph * 40), C.green, null); }
    for (let i = 0; i < 4; i++) if (Math.floor(t * 12 + i * 3) % 4 === 0) sparkle(50 + i * 28, 140 + (i % 2) * 50, C.lemon); }
}
function shot5(t) {
  livingRoom();
  const sneaky = t > T.sneaky && t < T.gave, happy = t > T.gave;
  if (sneaky) purrWaves(90, 160, 30, t, C.pink);
  let dy = 0; if (t > T.gave) dy = 0;
  catFront(90, 216, 1.7, sneaky ? 'sneaky' : happy ? 'closed' : 'open', t, sneaky);
  hpWin(t, 40);
  if (t > T.gave && t < T.title + 0.1) { const r = eo(seg(t, T.gave, T.gave + 0.5)); const bw = bowl(1.2), fw = fish(1.1); const y = Math.round(150 - r * 34);
    bw.blit(90 - bw.w / 2, y + 12); fw.blit(90 - fw.w / 2, y); for (let i = 0; i < 6; i++) if (Math.floor(t * 12 + i * 2) % 3 === 0) sparkle(60 + (i * 13) % 60, y - 6 + (i * 7) % 26, C.lemon); }
  if (t > T.lvl) { win(98, 60, 78, 30, seg(t, T.lvl, T.lvl + 0.3)); text('LEVEL UP!', 106, 66, C.lemon); text('CUTE 99>100', 104, 78, C.white); }
  topMsg(t, [[T.sneaky, 'CAT USED SNEAKY PURR!'], [T.effective, 'SUPER EFFECTIVE!']]);
  // screen shake 3-2-1 px over 8 frames
  const f = Math.floor((t - T.effective) * 24); if (f >= 0 && f < 8) shift([3, -3, 2, -2, 2, -1, 1, 0][f], 0);
}
function titleCard(t) {
  const f = seg(t, T.title, T.title + 0.5); if (f <= 0) return;
  for (let y = 96; y < 168; y++) for (let x = 0; x < W; x++) if (bayer(x, y) < f * 0.85) px(x, y, C.ink);
  const ramp = [C.lemon, C.yellow, C.orange, C.rust];
  const a = 'WHAT DID I', b = 'GOOGLE TODAY?';
  title(a, 90 - textWidth(a), 106, ramp, 2, f); title(b, 90 - textWidth(b), 130, ramp, 2, f);
}

// ---------- frame ----------
function scene(t) {
  if (t < CUT.s2) { shot1(t); return ID; }
  if (t < CUT.s3) { shot2(t); return ID; }
  if (t < CUT.s4) return shot3(t);
  if (t < CUT.s5) { shot4(t); return ID; }
  shot5(t); return ID;
}
window.render = (t) => {
  t = Math.min(DUR - 1e-3, Math.max(0, t));
  clear(C.ink); let lut = scene(t);
  // transitions: mosaic cross at each cut (palette switch happens at the peak = the cut)
  for (const c of [CUT.s2, CUT.s3, CUT.s4, CUT.s5]) { const d = t - c; if (Math.abs(d) < 0.25) mosaic(Math.round(10 * (1 - Math.abs(d) / 0.25)) + 1); }
  if (t < 0.7) { const k = seg(t, 0, 0.7); mosaic(Math.round((1 - k) * 12) + 1); dissolve(C.white, 1 - k); }   // swirl in from white
  if (t > T.silence[0] && t < T.silence[1]) lut = DARK;                                                       // the held breath
  dialog(t); titleCard(t);
  present(ctx, lut);
};
// events for the mixer
const EV = [{ t: 0, type: 'swirl' }, { t: T.wild, type: 'msg' }, { t: T.purr1, type: 'msg' }, { t: T.purr1, type: 'purr', dur: CUT.s2 - T.purr1 }, { t: T.hp0, type: 'hp', dur: T.hp1 - T.hp0 },
  ...[CUT.s2, CUT.s3, CUT.s4, CUT.s5].map(c => ({ t: c - 0.25, type: 'mosaic' })),
  { t: T.menu, type: 'slide' }, { t: T.cur1, type: 'cursor' }, { t: T.sel, type: 'select' }, ...T.row.map(r => ({ t: r, type: 'blip' })), { t: T.sel, type: 'purr', dur: CUT.s3 - T.sel, soft: 1 },
  { t: CUT.s3, type: 'birds', dur: T.pan1[1] - CUT.s3 + 0.2 }, { t: T.pan1[0], type: 'steps', dur: T.pan1[1] - T.pan1[0] }, { t: T.pan1[1], type: 'bitdrop' }, { t: T.pan1[1], type: 'rain', dur: T.pan2[0] - T.pan1[1] + 0.3 },
  { t: T.pan2[0], type: 'steps', dur: T.pan2[1] - T.pan2[0] }, { t: T.pan2[1], type: 'bitup' }, { t: T.calm, type: 'purr', dur: CUT.s4 - T.calm, soft: 1 },
  { t: T.inv, type: 'slide' }, { t: T.cur2[0], type: 'cursor' }, { t: T.cur2[1], type: 'select' }, { t: T.desc, type: 'slide' }, { t: T.desc, type: 'rings', dur: CUT.s5 - T.desc }, { t: T.heal, type: 'shimmer' },
  { t: T.silence[0], type: 'silence', dur: T.silence[1] - T.silence[0] }, { t: T.sneaky, type: 'msg' }, { t: T.sneaky, type: 'sneaky', dur: T.gave - T.sneaky },
  { t: T.effective, type: 'msg' }, { t: T.effective, type: 'thump' }, { t: T.gave, type: 'fanfare' }, { t: T.lvl, type: 'levelup' }, { t: T.title, type: 'title' }];
window.EV = EV; window.DUR = DUR;
window.CUES = Object.entries(VO).map(([k, a]) => ({ t0: a, t1: a + Math.max(1.8, VDUR[k] + 0.6), text: SUB[k] }));
window.TEXTS = (t) => {
  const S = 6, out = []; const add = (id, s, x, y) => out.push({ id, text: s, x0: x * S, y0: y * S, x1: (x + textWidth(s)) * S, y1: (y + 8) * S });
  const tm = (msgs) => { const cur = msgs.filter(m => t >= m[0]).pop(); if (cur) add('top', cur[1], 90 - textWidth(cur[1]) / 2, 10); };
  if (t < CUT.s2) tm([[T.wild, 'A WILD CAT!'], [T.purr1, 'CAT IS PURRING...']]);
  else if (t >= CUT.s5) { tm([[T.sneaky, 'CAT USED SNEAKY PURR!'], [T.effective, 'SUPER EFFECTIVE!']]); if (t > T.title + 0.5) add('title', 'WHAT DID I GOOGLE TODAY?', 20, 106); }
  return out;
};
document.fonts.ready.then(() => { window.READY = true; });
