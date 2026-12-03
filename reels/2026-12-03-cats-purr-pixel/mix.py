"""Score + foley + voice for 'Why cats purr' (pixel RPG). Run with $LIB/.venv/bin/python mix.py
Writes out/mix.wav (48 kHz stereo, not yet loudness-normalised; build.sh masters it)."""
import json, os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly

LIB = os.environ.get('LIB', '/root/lemo-opuscar')
sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
from sfx import SR, t_, env_exp, bp, lp, hp, noise, norm, add, limit  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ev = json.load(open(os.path.join(HERE, 'events.json')))
DUR = ev['dur']; EV = ev['ev']
N = int(DUR * SR)
rng = np.random.default_rng(11)

VO = {'l1': 1.0, 'l2': 6.2, 'l3': 12.1, 'l4': 18.6, 'l5': 24.0}
SIL = (23.3, 23.8)
BEAT = 0.5                     # 120 BPM
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- chip voices ----------
def pulse(f, d, duty=.25, v=1.0):
    ph = (t_(d) * f) % 1.0
    return np.where(ph < duty, 1.0, -1.0) * v
def tri4(f, d, v=1.0):         # 4-bit triangle
    ph = (t_(d) * f) % 1.0
    x = 4 * np.abs(ph - .5) - 1
    return np.round(x * 7.5) / 7.5 * v
def adsr(d, a=.005, dec=.08, s=.6, r=.06):
    n = len(t_(d)); e = np.full(n, s)
    na, nd, nr = int(a * SR), int(dec * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na); e[na:na + nd] = np.linspace(1, s, len(e[na:na + nd]))
    e[max(0, n - nr):] *= np.linspace(1, 0, len(e[max(0, n - nr):]))
    return np.round(e * 15) / 15          # 4-bit volume steps
_lfsr = None
def lfsr_noise(d):
    global _lfsr
    if _lfsr is None:             # 15-bit LFSR at ~ 12 kHz, held
        st, out = 1, []
        for _ in range(int(2 * 12000)):
            b = (st ^ (st >> 1)) & 1; st = (st >> 1) | (b << 14); out.append(1.0 if st & 1 else -1.0)
        _lfsr = np.repeat(np.array(out), SR // 12000)
    n = len(t_(d)); o = rng.integers(0, len(_lfsr) - n); return _lfsr[o:o + n].copy()
def crush(x, bits=6, rate=16000):
    h = SR // rate; y = np.repeat(x[::h], h)[:len(x)]
    q = 2 ** (bits - 1); return np.round(y * q) / q

def echo(st, taps=((.19, .38), (.34, .3)), fb=.4, n=4):
    """SNES-ish stereo echo: two taps, cross-fed, low-passed in the loop"""
    out = st.copy(); wet = st.copy()
    for _ in range(n):
        nxt = np.zeros_like(st)
        for ch, (dt, g) in enumerate(taps):
            k = int(dt * SR); src = lp(wet[:, 1 - ch], 3500)
            nxt[k:, ch] += src[:-k] * g
        out += nxt; wet = nxt * (fb / .38)
    return out

mus = np.zeros((N, 2)); lead = np.zeros((N, 2)); sfxb = np.zeros((N, 2))

def note(buf, at, d, m, kind='pulse', v=.2, duty=.25, pan=0., vib=0):
    if at >= DUR: return
    f = mtof(m)
    if kind == 'pulse':
        x = pulse(f, d, duty) * adsr(d)
        if vib:
            tt = t_(d); x = np.where(((tt * f + vib * np.sin(2 * np.pi * 5.5 * tt) * (tt > .15)) % 1) < duty, 1., -1.) * adsr(d)
    else:
        x = tri4(f, d) * adsr(d, s=.9, dec=.02)
    add(buf, x, at, v, pan)
def drum(at, kind, v=.25):
    if kind == 'k':
        d = .14; tt = t_(d); f = 120 * np.exp(-tt * 28) + 45
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * env_exp(d, .05) * .9
    elif kind == 's':
        d = .12; x = lfsr_noise(d) * env_exp(d, .045)
    else:
        d = .04; x = hp(lfsr_noise(d), 6000) * env_exp(d, .012) * .6
    add(mus, x, at, v)

# ---------- score (original, F major) ----------
# chord roots per bar: F  Am  Bb  C  (I iii IV V)
PROG = [(53, [65, 69, 72]), (57, [69, 72, 76]), (58, [70, 74, 77]), (60, [72, 76, 79])]
MOTIF = [  # (beat, len beats, midi) over 4 bars
    (0, 1, 72), (1, .5, 74), (1.5, .5, 72), (2, 1, 69), (3, 1, 65),
    (4, 1.5, 76), (5.5, .5, 74), (6, 2, 72),
    (8, .5, 74), (8.5, .5, 72), (9, 1, 70), (10, 1, 69), (11, 1, 67),
    (12, 1, 69), (13, 1, 72), (14, 2, 67)]

def section(t0, t1, layers, key=0, storm=None):
    bar = 4 * BEAT; b = 0
    while t0 + b * bar < t1 - .01:
        tb = t0 + b * bar; root, ch = PROG[b % 4]
        if 'bass' in layers:
            for i in range(4):
                tt = tb + i * BEAT
                if tt < t1: note(mus, tt, BEAT * .9, root - 12 + key + (7 if i == 2 else 0), 'tri', .22)
        if 'arp' in layers:
            for i in range(8):
                tt = tb + i * BEAT / 2
                if tt < t1: note(mus, tt, BEAT / 2 * .8, ch[i % 3] + key + (12 if i >= 4 else 0), 'pulse', .055, .125, pan=.35)
        if 'drums' in layers:
            for i in range(8):
                tt = tb + i * BEAT / 2
                if tt >= t1: break
                drum(tt, 'h', .10)
                if i in (0, 4) and 'kick' in layers: drum(tt, 'k', .32)
                if i in (2, 6) and 'snare' in layers: drum(tt, 's', .16)
        if 'lead' in layers:
            for (bt, ln, m) in MOTIF:
                if int(bt // 4) != b % 4: continue
                tt = tb + (bt % 4) * BEAT
                if tt < t1: note(lead, tt, ln * BEAT * .95, m + key, 'pulse', .09, .25, pan=-.2, vib=.004)
        b += 1

section(0.7, 5.6, {'bass', 'arp', 'drums', 'kick', 'snare'})             # battle
section(5.6, 11.9, {'bass', 'arp', 'drums'})                              # menu: lighter
section(11.9, 13.95, {'bass', 'arp', 'drums', 'kick', 'lead'})            # sunny room
section(13.95, 14.8, {'bass'}, key=-3)                                    # storm: drop a minor third, thin
section(14.8, 18.3, {'bass', 'arp', 'drums', 'kick', 'lead'})             # vet → calm
section(18.3, 23.3, {'arp', 'bass'}, key=5)                               # item screen, up a fourth
# sneaky: staccato bass only
for i, m in enumerate([41, 0, 44, 0, 41, 0, 46, 0, 41, 0, 44]):
    if m: note(mus, 23.8 + i * .25, .1, m, 'tri', .22)
# fanfare (original item-get jingle) + level up + title cadence
for at, d, m in [(27.0, .12, 72), (27.12, .12, 77), (27.24, .12, 81), (27.36, .6, 84)]:
    note(lead, at, d, m, 'pulse', .11, .5); note(mus, at, d, m - 12, 'pulse', .06, .25, pan=.3)
note(mus, 27.0, .9, 41, 'tri', .3)
for k, m in enumerate([77, 81, 84, 89, 93]): note(lead, 27.4 + k * .06, .09, m, 'pulse', .07, .125)
for at, d, m in [(27.75, .5, 72), (28.25, .5, 74), (28.75, .5, 76), (29.25, 1.8, 77)]:
    note(lead, at, d * .95, m, 'pulse', .1, .25, vib=.004)
for at, m in [(27.75, 53), (28.75, 60), (29.25, 41)]: note(mus, at, 1.0 if at < 29.25 else 1.9, m, 'tri', .3)

# ---------- foley ----------
def blip(f=1200, d=.035, duty=.5): return pulse(f, d, duty) * env_exp(d, d / 3)
def sweep(f0, f1, d, duty=.5):
    tt = t_(d); f = np.geomspace(f0, f1, len(tt)); ph = np.cumsum(f) / SR % 1
    return np.where(ph < duty, 1., -1.) * np.linspace(1, .2, len(tt))
def purr(d, soft=0):
    """the organic sound: brown-ish noise through a throat formant, gated at ~25 Hz, breathing in and out"""
    tt = t_(d); x = lp(np.cumsum(noise(d)) * .02, 400, 2); x = hp(x, 35)
    breath = np.sin(np.pi * ((tt / 1.3) % 1))                # 1.3 s in/out cycle
    rate = 25 + 2 * np.sign(np.sin(2 * np.pi * tt / 2.6))  # slightly faster breathing in
    gate = (.5 + .5 * np.sin(2 * np.pi * np.cumsum(rate) / SR)) ** 3
    y = norm(x * gate * (.35 + .65 * breath))
    y *= np.minimum(1, np.minimum(tt / .25, (d - tt) / .3))
    return y * (.55 if soft else 1)
def mew(d=.45):
    tt = t_(d); f = 620 + 280 * np.sin(np.pi * tt / d) + 15 * np.sin(2 * np.pi * 7 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return bp(x, 400, 3000) * np.sin(np.pi * tt / d) ** 1.5

MSG = {0.45: 11, 2.95: 17, 23.8: 21, 26.55: 16}
for e in EV:
    t, k, d = e['t'], e['type'], e.get('dur', 0)
    if k == 'swirl':
        add(sfxb, crush(sweep(200, 1800, .7, .25)), 0, .22)
    elif k == 'msg':
        for i in range(MSG.get(t, 16)):
            if i % 2 == 0: add(sfxb, blip(900 + 60 * (i % 3), .02), t + i / 40, .05)
    elif k == 'purr':
        add(sfxb, purr(d, e.get('soft', 0)), t, .55)
    elif k == 'hp':
        for i in range(int(d / .07)): add(sfxb, blip(700 + 25 * i, .03, .25), t + i * .07, .07)
    elif k == 'mosaic':
        add(sfxb, crush(sweep(1600, 300, .25, .5), 4, 8000), t, .07)
    elif k == 'slide':
        add(sfxb, crush(hp(noise(.12), 1500) * np.linspace(0, 1, len(t_(.12))) ** 2), t, .08)
    elif k == 'cursor':
        add(sfxb, blip(1500, .03), t, .12)
    elif k == 'select':
        add(sfxb, blip(1200, .04), t, .12); add(sfxb, blip(1800, .06), t + .05, .12)
    elif k == 'blip':
        add(sfxb, blip(1000, .03, .25), t, .08)
    elif k == 'birds':
        for j, at in enumerate([.1, .25, .8, .95, 1.6]):
            dd = .09; tt = t_(dd); f = 3200 + 900 * np.sin(np.pi * tt / dd) * (1 if j % 2 else -1)
            add(sfxb, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dd), t + at, .05, .5)
    elif k == 'steps':
        for i in range(int(d / .15) + 1):
            add(sfxb, crush(lp(lfsr_noise(.03), 1800) * env_exp(.03, .008)), t + i * .15, .10, -.2 + .4 * (i % 2))
    elif k == 'bitdrop':
        add(sfxb, crush(sweep(900, 220, .3, .25), 4, 8000), t, .12)
    elif k == 'bitup':
        add(sfxb, crush(sweep(220, 900, .3, .25), 5, 12000), t, .10)
    elif k == 'rain':
        add(sfxb, crush(hp(lfsr_noise(d), 2500)) * np.minimum(1, t_(d) / .1), t, .05)
    elif k == 'rings':
        for i in range(int(d / .6)): add(sfxb, tri4(220, .35) * env_exp(.35, .1), t + i * .6, .10)
    elif k == 'shimmer':
        for i, m in enumerate([84, 88, 91, 96, 100]): add(sfxb, tri4(mtof(m), .12) * env_exp(.12, .05), t + i * .05, .07)
    elif k == 'sneaky':
        add(sfxb, purr(d, 1), t, .5)
        add(sfxb, mew(), 25.25, .10, .15)
    elif k == 'thump':
        add(sfxb, crush(sweep(160, 40, .25, .5)) + lfsr_noise(.25) * env_exp(.25, .04) * .6, t, .25)
    elif k == 'levelup':
        pass                                                   # in the score
    elif k == 'title':
        add(sfxb, tri4(mtof(96), .5) * env_exp(.5, .15), t, .06, .3)

# ---------- voice ----------
voice = np.zeros(N)
for lid, at in VO.items():
    sr, x = wavfile.read(os.path.join(HERE, 'voice', f'{lid}.wav'))
    x = x.astype(np.float64); x /= (32768 if np.abs(x).max() > 2 else 1)
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr)
    s = int(at * SR); e = min(N, s + len(x)); voice[s:e] += x[:e - s]
voice = norm(voice, .9)

# ---------- mix ----------
music = echo(mus + lead)
env = np.abs(voice); win = int(.02 * SR)
env = np.convolve(env, np.ones(win) / win, 'same') > .01
duck = np.zeros(N); g = 0.; att, rel = 1 - np.exp(-1 / (.01 * SR)), 1 - np.exp(-1 / (.35 * SR))
dB = 10 ** (-7.5 / 20)
target = np.where(env, dB, 1.)
# one-pole smoother (vectorised in chunks would be nicer; a loop on 1.5 M samples is fine)
from scipy.signal import lfilter
down = lfilter([att], [1, att - 1], target, zi=[1 - att])[0]
up = lfilter([rel], [1, rel - 1], target, zi=[1 - rel])[0]
duck = np.minimum(down, up)
music *= duck[:, None]
fx = echo(sfxb, ((.18, .18), (.31, .14)), fb=.25, n=2)
music = np.stack([hp(music[:, c], 30) for c in range(2)], 1); fx = np.stack([hp(fx[:, c], 30) for c in range(2)], 1)
mix = music * .75 + fx + np.stack([voice, voice], 1) * .95
# true silence including echo tails
s0, s1 = int(SIL[0] * SR), int(SIL[1] * SR)
mix[s0:s1] = 0
ramp = int(.01 * SR); mix[s0 - ramp:s0] *= np.linspace(1, 0, ramp)[:, None]
# tail fade
f = int(.6 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.stack([limit(mix[:, c], .95) for c in range(2)], 1)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
wavfile.write(os.path.join(HERE, 'out', 'mix.wav'), SR, (mix * 32767).astype(np.int16))
print('out/mix.wav', DUR, 's  peak', np.abs(mix).max().round(3))
if os.environ.get('STATS'):
    m = env > 0; r = lambda x: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) + 1e-9)
    print('voice', round(r(voice), 1), 'music under voice', round(r(music.mean(1) * .9), 1), 'fx', round(r(fx.mean(1)), 1))
