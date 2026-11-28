"""Склейка рецепта из готовых клипов (Kling / Veo и т.п.): вертикаль 9:16, размытый фон, надписи с засечками,
лёгкая калимба + шипение сковороды + «вжух» на склейках. Голоса нет.

    /root/.local/share/uv/tools/earshot/bin/python tools/recipe_cut.py reels/<папка>/cuts.py
cuts.py: CUTS = [dict(src="originals/...mp4", a=0, b=5, speed=1.5, sizzle=True, title=[...], cap="текст"), ...]
Результат: output/<папка>.mp4
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sound import SR, add, render  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def text(t, size, y, t0, t1, alpha=1.0):
    fade = f"if(lt(t,{t0}),0,if(lt(t,{t0 + 0.3}),(t-{t0})/0.3,if(lt(t,{t1 - 0.2}),1,max(0,({t1}-t)/0.2))))*{alpha}"
    return (f"drawtext=fontfile={SERIF}:text='{esc(t)}':fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y}"
            f":shadowcolor=black@0.55:shadowx=0:shadowy=3:alpha='{fade}'")


def segment(c, out, aspect):
    dur = (c["b"] - c["a"]) / c.get("speed", 1.0)
    vh = int(round(W / c.get("aspect", aspect) / 2) * 2)
    y0 = (H - vh) // 2 + c.get("dy", 0)
    ox = c.get("x", 0.5)
    f = (f"[0:v]trim={c['a']}:{c['b']},setpts=(PTS-STARTPTS)/{c.get('speed', 1.0)},fps={FPS},split[a][b];"
         f"[a]scale=-2:{H},crop={W}:{H},boxblur=40:2,eq=brightness=-0.12:saturation=1.1[bg];"
         f"[b]crop='min(iw,ih*{c.get('aspect', aspect)})':ih:'(iw-min(iw,ih*{c.get('aspect', aspect)}))*{ox}':0,scale={W}:{vh},setsar=1[fg];"
         f"[bg][fg]overlay=0:{y0}")
    draws = []
    for (t, size, y, t0, t1) in c.get("title", []):
        draws.append(text(t, size, y, t0, min(t1, dur)))
    if c.get("cap"):
        draws.append(text(c["cap"], 64, y0 + vh + 70, 0.15, dur))
    if draws:
        f += "," + ",".join(draws)
    f += ",format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(ROOT / c["src"]), "-filter_complex", f, "-map", "[v]",
                    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-t", f"{dur:.3f}", str(out)], check=True)
    return dur


def sizzle(dur, seed):
    """шипение сковороды: высокий шум с «мерцанием» + редкие щелчки масла"""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    x = r.standard_normal(n)
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    X *= np.clip((fr - 1500) / 2500, 0, 1) * np.exp(-np.maximum(fr - 9000, 0) / 5000)
    x = np.fft.irfft(X, n)
    env = np.convolve(r.random(n // 480 + 2), np.ones(6) / 6, "same")
    x *= 0.6 + 0.8 * np.interp(np.arange(n), np.arange(len(env)) * 480, env)
    pops = np.zeros(n)
    for i in r.integers(0, n - 2000, int(dur * 28)):
        k = np.arange(int(SR * (0.002 + r.random() * 0.006)))
        pops[i:i + len(k)] += r.standard_normal(len(k)) * np.exp(-k / (SR * 0.0015)) * (0.6 + r.random() * 2.4)
    x = x / (np.abs(x).max() + 1e-9) * 0.35 + pops / (np.abs(pops).max() + 1e-9) * 0.5
    fade = int(0.08 * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return np.stack([x, np.roll(x, 37)], 1).astype(np.float32)


def soundtrack(cuts, starts, total, bpm):
    n = int((total + 1) * SR)
    music, fx = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    chords = [("F4", "A4", "C5", "F5"), ("D4", "F4", "A4", "D5"), ("A#3", "D4", "F4", "A#4"), ("C4", "E4", "G4", "C5")]
    beat, cache, k, t = 60 / bpm, {}, 0, 0.0
    while t < total:
        ch = chords[(k // 4) % 4]
        for j, note in enumerate(ch if k % 2 else ch[:2]):
            key = (note, (k + j) % 3)
            if key not in cache:
                cache[key] = render("pluck/kalimba_soft", seed=key[1], pitch=note)[0]
            add(music, cache[key], t + j * beat / (4 if k % 2 else 2), -22, pan=(-0.3, 0.3)[(k + j) % 2])
        k, t = k + 1, t + beat
    whoosh = [render("fit/whoosh.short/bamboo_swish", seed=s) for s in range(3)]
    for i, (c, s0) in enumerate(zip(cuts, starts)):
        d = (c["b"] - c["a"]) / c.get("speed", 1.0)
        if c.get("sizzle"):
            add(fx, sizzle(d, i), s0, -17)
        if i > 0:
            y, m = whoosh[i % 3]
            add(fx, y, s0 - m["peak_s"], -15, pan=(-0.4, 0.4)[i % 2])
    ding = render("notify/m0", seed=0, pitch="C6")
    add(fx, ding[0], starts[-1] + 0.4 - ding[1]["onset_s"], -18)
    mix = music + fx
    f = int(0.6 * SR)
    end = int(total * SR)
    mix[end - f:end] *= np.linspace(1, 0, f)[:, None]
    return mix[:end]


def main(spec):
    spec = Path(spec).resolve()
    name = spec.parent.name
    s = importlib.util.spec_from_file_location("cuts", spec)
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    work = ROOT / "output" / f".work-{name}"
    work.mkdir(parents=True, exist_ok=True)
    parts, starts, t = [], [], 0.0
    for i, c in enumerate(mod.CUTS):
        out = work / f"seg{i:02}.mp4"
        starts.append(t)
        t += segment(c, out, getattr(mod, "ASPECT", 1.15))
        parts.append(out)
        print(f"кусок {i + 1}/{len(mod.CUTS)} готов")
    lst = work / "parts.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    sf.write(work / "sound.wav", soundtrack(mod.CUTS, starts, t, getattr(mod, "BPM", 104)), SR)
    out = ROOT / "output" / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(work / "sound.wav"),
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-2:LRA=9", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print(f"Готово: {out} ({t:.1f} c)")


if __name__ == "__main__":
    main(sys.argv[1])
