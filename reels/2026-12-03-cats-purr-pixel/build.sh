#!/bin/sh
# One command: voice → events → picture → mix → master → subtitles, poster.
# Usage: sh build.sh   (LIB = the Lemo-Opuscar library; ffmpeg 6+ is enough for this mux)
set -e
LIB=${LIB:-/root/lemo-opuscar}
HERE=$(cd "$(dirname "$0")" && pwd)
NAME=why-cats-purr-pixel
cd "$HERE"
[ -f voice/dur.json ] || python3 tts.py
cd "$LIB"
node core/render/events.mjs "$HERE" --size 1080x1920
node core/render/video.mjs "$HERE" --fps 24 --size 1080x1920 --workers 4 --out "$HERE/out/video.mp4"
cd "$HERE"
LIB=$LIB "$LIB/.venv/bin/python" mix.py
# two-pass loudnorm to -14 LUFS / TP -1.2 (our own mux: the library's mux.sh needs ffmpeg 7)
M=$(ffmpeg -hide_banner -nostats -i out/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | sed -n "s/.*\"$1\" : \"\([^\"]*\)\".*/\1/p"; }
AF="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000"
ffmpeg -y -hide_banner -loglevel error -i out/video.mp4 -i out/mix.wav -map 0:v -map 1:a -c:v copy -af "$AF" -c:a aac -b:a 192k -shortest -movflags +faststart "$NAME.mp4"
# subtitles (burned in as the dialog box; the .srt is for upload)
"$LIB/.venv/bin/python" - <<'PY'
import json
L = {l['id']: l for l in json.load(open('lines.json'))}
D = json.load(open('voice/dur.json'))
VO = {'l1': 1.0, 'l2': 6.2, 'l3': 12.1, 'l4': 18.6, 'l5': 24.0}
json.dump([{'t0': a, 't1': a + max(1.8, D[k] + .6), 'text': L[k]['text']} for k, a in VO.items()], open('out/cues.json', 'w'))
PY
"$LIB/.venv/bin/python" "$LIB/core/render/srt.py" out/cues.json subtitles_en.srt
ffmpeg -y -hide_banner -loglevel error -ss 25.0 -i "$NAME.mp4" -frames:v 1 -q:v 2 poster.jpg
ffmpeg -hide_banner -nostats -i "$NAME.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
echo "done: $HERE/$NAME.mp4"
