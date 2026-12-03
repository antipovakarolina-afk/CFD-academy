"""Kokoro (af_heart) → voice/<id>.wav (24 kHz, trimmed) + voice/dur.json; then faster-whisper check."""
import json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent
KOK = HERE.parents[1] / "assets/voices/kokoro"
from kokoro_onnx import Kokoro
tts = Kokoro(str(KOK / "kokoro-v1.0.onnx"), str(KOK / "voices-v1.0.bin"))
out = HERE / "voice"; out.mkdir(exist_ok=True)
lines = json.loads((HERE / "lines.json").read_text()); dur = {}
for ln in lines:
    a, sr = tts.create(ln["text"], voice="af_heart", speed=1.05, lang="en-us")
    env = np.abs(a); idx = np.where(env > env.max() * 0.02)[0]
    a = a[max(0, idx[0] - 600): idx[-1] + 2400]
    sf.write(out / f"{ln['id']}.wav", a, sr); dur[ln["id"]] = round(len(a) / sr, 3)
(out / "dur.json").write_text(json.dumps(dur, indent=1)); print(dur)
from faster_whisper import WhisperModel
m = WhisperModel("base.en", compute_type="int8"); bad = 0; words = {}
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("twenty five", "25").replace("-", " ")).split()
for ln in lines:
    segs, _ = m.transcribe(str(out / f"{ln['id']}.wav"), word_timestamps=True)
    segs = list(segs); heard = " ".join(s.text for s in segs)
    words[ln["id"]] = [[w.start, w.end, w.word] for s in segs for w in s.words]
    ok = norm(heard) == norm(ln["text"]); bad += not ok
    print("OK " if ok else "BAD", ln["id"], "|", heard.strip())
(out / "words.json").write_text(json.dumps(words))
sys.exit(1 if bad else 0)
