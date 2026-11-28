"""3D-версия рисованного стиля: пастельный фон, объёмные «игрушечные» объекты (three.js),
надписи от руки и субтитры поверх. Объекты выпрыгивают, покачиваются и медленно вращаются.

Сценарий — scenes.py: SCENES = [dict(bg, text, objs=[O(...)...], labels=[L(...)...], bubble="текст"|None)].
Координаты как в 2D: поле 1000×1000 (x 0..1000, y 0..1000 — центральная часть кадра).

    python3 tools/reel3d.py reels/<папка>/scenes.py
"""
import base64
import html
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
FPS = 24
PAUSE = 0.3
WORDS = 5
PX = 304.0                       # пикселей на 1 единицу 3D-мира в плоскости z=0
KOKORO = ROOT / "assets/voices/kokoro"
FONT_HAND = base64.b64encode((ROOT / "assets/fonts/Caveat-Bold.woff2").read_bytes()).decode()
FONT_CAP = base64.b64encode((ROOT / "assets/fonts/PTSerif-Regular.woff2").read_bytes()).decode()
GOOGLE = ["#4285F4", "#EA4335", "#FBBC05", "#4285F4", "#34A853", "#EA4335"]


def world(bx, by):
    return (40 + bx - W / 2) / PX, (H / 2 - (480 + by)) / PX


def O(model, bx, by, s=1.0, args=(), r=(0, 0, 0), spin=1.0, z=0.0):
    x, y = world(bx, by)
    return dict(m=model, a=list(args), p=[x, y, z], s=s, r=list(r), spin=spin)


def L(text, bx, by, size=110, color="#111", rot=0, google=False, d=None, font=None):
    return dict(t=text, x=40 + bx, y=480 + by, size=size, color=color, rot=rot, google=google, d=d, font=font)


def W(model, x, y, z, s=1.0, args=(), r=(0, 0, 0), anim=None, pop=False):
    """объект в мировых координатах (для съёмки сверху); anim=dict(kind, t0, dur, ...) — grow/drop/flip/fold/slide"""
    return dict(m=model, a=list(args), p=[x, y, z], s=s, r=list(r), spin=0, anim=anim, pop=pop)


PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Hand;src:url(data:font/woff2;base64,%(hand)s)}
@font-face{font-family:Cap;src:url(data:font/woff2;base64,%(cap)s)}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:%(bg)s}
canvas{position:absolute;inset:0;width:1080px;height:1920px}
#cap{position:absolute;top:300px;left:90px;right:90px;text-align:center;font:44px/1.25 Cap,serif;color:%(capc)s}
.lab{position:absolute;font-family:Hand;font-weight:700;white-space:nowrap;transform-origin:center;-webkit-text-stroke:5px #2a1f5c;paint-order:stroke fill}
.bub{position:absolute;left:140px;top:690px;width:800px;height:220px;background:#fff;border:7px solid #111;border-radius:12px;
 display:flex;align-items:center;justify-content:center;font:700 80px Hand;color:#7b3fe4}
.bub:after{content:'';position:absolute;left:330px;bottom:-62px;border:30px solid transparent;border-top:34px solid #111}
</style></head><body><canvas id="c" width="1080" height="1920"></canvas><div id="cap"></div><div id="labs"></div></body></html>"""

JS = """
THREE.ColorManagement.legacyMode = false;
let R, S, C, objs = [], snows = [], labsAnim = [], bubAnim = null, floats = [], wings = [];
function easeBack(k) { const c = 1.7; k = Math.min(1, Math.max(0, k)); return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); }
function setup(def) {
  R = new THREE.WebGLRenderer({canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true});
  R.setPixelRatio(1); R.setSize(1080, 1920, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  R.outputEncoding = THREE.sRGBEncoding;
  S = new THREE.Scene(); S.background = new THREE.Color(def.bg);
  if (def.fog) S.fog = new THREE.Fog(def.bg, def.fog[0], def.fog[1]);
  C = new THREE.PerspectiveCamera(32, 1080 / 1920, 0.1, 100); C.position.set(0, 0.5, 11); C.lookAt(0, 0, 0);
  if (def.cam) { C.fov = def.cam.fov || 32; C.updateProjectionMatrix(); C.up.set(...(def.cam.up || [0, 1, 0])); C.position.set(...def.cam.pos); C.lookAt(...def.cam.at); }
  window.CAMDEF = def.cam || null;
  S.add(new THREE.HemisphereLight(0xffffff, 0x9aa4c0, def.dark ? 0.7 : 1.0));
  const d = new THREE.DirectionalLight(0xffffff, def.dark ? 0.8 : 1.1); d.position.set(-2, 4, 10); d.castShadow = true;
  d.shadow.mapSize.set(1024, 1024); d.shadow.radius = 6; const sc = d.shadow.camera; sc.left = -5; sc.right = 5; sc.top = 6; sc.bottom = -6; sc.far = 30;
  S.add(d);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({opacity: def.dark ? 0.18 : 0.13}));
  back.position.z = -0.9; back.receiveShadow = true; if (!def.fog) S.add(back);
  if (def.moonlight) { const ml = new THREE.PointLight(def.moonlight, 1.2, 30); ml.position.set(2, 4, 4); S.add(ml); }
  const n = def.objs.length;
  def.objs.forEach((o, i) => {
    const g = Models[o.m](...o.a); g.position.set(...o.p); g.rotation.set(...o.r);
    const st = g.userData.noPop ? 0 : 0.15 + (n > 1 ? i / (n - 1) * 0.9 : 0);
    S.add(g); objs.push({g, o, st, i});
    g.traverse(m => { if (m.userData && m.userData.snow) snows.push({m, y0: m.position.y}); if (m.userData && m.userData.float) floats.push(m); if (m.userData && m.userData.wing) wings.push(m); });
  });
  const labs = document.getElementById('labs');
  def.labels.forEach((l, i) => {
    const e = document.createElement('div'); e.className = 'lab';
    e.style.left = l.x + 'px'; e.style.top = l.y + 'px'; e.style.fontSize = l.size + 'px'; e.style.color = l.color;
    if (l.font) { e.style.fontFamily = l.font; e.style.fontWeight = '400'; e.style.webkitTextStroke = '0'; e.style.letterSpacing = '.12em'; e.style.textShadow = '0 2px 18px rgba(0,0,0,.45)'; }
    e.innerHTML = l.html; labs.appendChild(e);
    labsAnim.push({e, st: (l.d === null || l.d === undefined) ? 0.35 + i * 0.25 : l.d, rot: l.rot});
  });
  if (def.bubble) { const b = document.createElement('div'); b.className = 'bub'; b.style.top = '290px'; b.textContent = def.bubble; labs.appendChild(b);
    bubAnim = b; }
}
function ease(k) { k = Math.min(1, Math.max(0, k)); return 1 - Math.pow(1 - k, 3); }
function anim3(g, o, t) {
  const a = o.anim, k = ease((t - a.t0) / a.dur), kl = Math.min(1, Math.max(0, (t - a.t0) / a.dur));
  g.scale.setScalar(o.s); g.position.set(...o.p); g.rotation.set(...o.r);
  if (a.kind === 'grow') { const s = o.s * (0.08 + 0.92 * k); g.scale.set(s, o.s, s); }
  if (a.kind === 'drop') { g.position.y = o.p[1] + (a.h || 3) * Math.pow(1 - k, 2); g.rotation.z = o.r[2] + (a.spin || 0.4) * (1 - k); }
  if (a.kind === 'flip') { g.rotation.x = o.r[0] + Math.PI * k; g.position.y = o.p[1] + (a.h || 1.2) * Math.sin(Math.PI * kl); }
  if (a.kind === 'fold') { const pv = g.getObjectByName('pivot'); if (pv) pv.rotation.x = -Math.PI * 0.985 * k; }
  if (a.kind === 'stretch') { g.scale.set(o.s * (0.05 + (a.sx || 1.2) * k), o.s, o.s); }
  if (a.kind === 'slide') { g.position.x = o.p[0] + (a.dx || 0) * k; g.position.z = o.p[2] + (a.dz || 0) * k; }
}
function frame(t, cap) {
  objs.forEach(({g, o, st, i}) => {
    if (o.anim) { anim3(g, o, t); return; }
    if (o.pop === false) { g.scale.setScalar(o.s); return; }
    const k = easeBack((t - st) / 0.55);
    g.scale.setScalar(o.s * Math.max(k, 0.0001));
    if (!g.userData.noPop) { g.rotation.y = o.r[1] + 0.28 * o.spin * Math.sin(t * 0.8 + i * 1.3);
    g.position.y = o.p[1] + 0.05 * Math.sin(t * 1.6 + i); }
    g.traverse(m => { if (m.userData && m.userData.flame) { if (m.userData.sy === undefined) m.userData.sy = m.scale.y; m.scale.y = m.userData.sy * (1 + 0.12 * Math.sin(t * 17 + i * 3) + 0.06 * Math.sin(t * 31)); } });
  });
  snows.forEach(({m, y0}) => { let y = y0 - t * m.userData.snow; y = ((y + 2.5) % 5 + 5) % 5 - 2.5; m.position.y = y; });
  floats.forEach(m => { const f = m.userData.float; m.position.x = f.x + f.a * Math.sin(t * 0.9 + f.p); m.position.y = f.y + f.a * Math.sin(t * 1.3 + f.p * 2);
    if (f.s === undefined) f.s = m.scale.x; m.scale.setScalar(f.s * (0.75 + 0.35 * Math.sin(t * 3 + f.p * 5))); });
  wings.forEach(w => { w.rotation.x = 0.5 * Math.sin(t * 14); });
  objs.forEach(({g}) => { if (g.userData.spinY) g.rotation.y = t * g.userData.spinY; });
  if (window.CAMDEF) { const c = window.CAMDEF, z = 1 - (c.push || 0.06) * Math.min(1, t / 2.5);
    C.position.set(c.pos[0] * z + 0.03 * Math.sin(t * 0.8), c.pos[1] * z, c.pos[2] * z); C.lookAt(...c.at); }
  else { C.position.x = 0.12 * Math.sin(t * 0.35); C.lookAt(0, 0, 0); }
  // надписи: появление с пружинкой, считаем вручную (детерминированно)
  labsAnim.forEach(({e, st, rot}) => {
    const k = Math.min(1, Math.max(0, (t - st) / 0.45));
    const sc = k < 0.7 ? 0.3 + (1.12 - 0.3) * (k / 0.7) : 1.12 - 0.12 * ((k - 0.7) / 0.3);
    e.style.opacity = Math.min(1, k / 0.7);
    e.style.transform = `translate(-50%, -75%) rotate(${rot}deg) scale(${sc})`;
  });
  if (bubAnim) { const k = Math.min(1, Math.max(0, (t - 0.15) / 0.4)); bubAnim.style.opacity = k; bubAnim.style.transform = `scale(${0.6 + 0.4 * k})`; }
  document.getElementById('cap').innerHTML = cap;
  R.render(S, C);
}
"""


def chunks(text):
    w = text.split()
    return [" ".join(w[i:i + WORDS]) for i in range(0, len(w), WORDS)]


def lab_html(l):
    if l.get("google"):
        return "".join(f'<span style="color:{GOOGLE[i % 6]}">{c}</span>' for i, c in enumerate(l["t"]))
    return html.escape(l["t"])


def main(spec_path):
    spec_path = Path(spec_path).resolve()
    name = spec_path.parent.name
    s = importlib.util.spec_from_file_location("scenes", spec_path)
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    voice, speed = getattr(mod, "VOICE", "af_heart"), getattr(mod, "SPEED", 1.08)
    work = ROOT / "output" / f".work-{name}"
    work.mkdir(parents=True, exist_ok=True)
    for old in work.glob("f*.jpg"):
        old.unlink()

    from kokoro_onnx import Kokoro
    from playwright.sync_api import sync_playwright
    tts = Kokoro(str(KOKORO / "kokoro-v1.0.onnx"), str(KOKORO / "voices-v1.0.bin"))
    three = (ROOT / "assets/js/three.min.js").read_text()
    models = (ROOT / "tools/scene3d.js").read_text()

    audio, scenes, t0, nframe = [], [], 0.0, 0
    lst = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium",
                               args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        page = None
        for i, sc in enumerate(mod.SCENES):
            if page:
                page.close()
            page = br.new_page(viewport={"width": W, "height": H})   # новая вкладка — чистая сцена
            if getattr(mod, "NO_VOICE", False):
                sr = 24000
                a = np.zeros(int(sr * sc.get("dur", 4.0)), np.float32)
            else:
                a, sr = tts.create(sc["text"], voice=voice, speed=speed, lang="en-us")
            a = np.concatenate([a, np.zeros(int(sr * getattr(mod, "PAUSE", PAUSE)), np.float32)])
            audio.append(a)
            dur = len(a) / sr
            scenes.append({"start": round(t0, 3), "dur": round(dur, 3)})
            t0 += dur
            parts = [""] if getattr(mod, "NO_VOICE", False) else chunks(sc["text"])
            tot = max(1, sum(len(c) for c in parts))
            bounds = np.cumsum([dur * max(1, len(c)) / max(1, sum(max(1, len(x)) for x in parts)) for c in parts])
            bg = sc.get("bg", "#fff")
            h = bg.lstrip("#")
            dark = 0.299 * int(h[0:2], 16) + 0.587 * int(h[2:4], 16) + 0.114 * int(h[4:6], 16) < 110
            labels = [dict(l, html=lab_html(l), color=("#f4f4f4" if dark and l["color"] == "#111" else l["color"])) for l in sc.get("labels", [])]
            page.set_content(PAGE % dict(hand=FONT_HAND, cap=FONT_CAP, bg=bg, capc="#f4f4f4" if dark else "#111"))
            page.add_script_tag(content=three)
            page.add_script_tag(content=models)
            page.add_script_tag(content=JS)
            page.evaluate("Promise.all([document.fonts.load('bold 100px Hand'), document.fonts.load('44px Cap')])")
            page.evaluate("def => setup(def)", dict(bg=bg, dark=dark, objs=sc["objs"], labels=labels, bubble=sc.get("bubble"), fog=sc.get("fog"), moonlight=sc.get("moonlight"), cam=sc.get("cam")))
            nf = int(round(dur * FPS))
            for k in range(nf):
                t = k / FPS
                c = int(min(np.searchsorted(bounds, t, side="right"), len(parts) - 1))
                page.evaluate("([t, c]) => frame(t, c)", [t, html.escape(parts[c])])
                f = work / f"f{nframe:05}.jpg"
                page.screenshot(path=str(f), type="jpeg", quality=92)
                lst.append(f)
                nframe += 1
            print(f"сцена {i + 1}/{len(mod.SCENES)}: {dur:.1f} c, {nf} кадров", flush=True)
        br.close()

    (work / "scenes.json").write_text(json.dumps(scenes))
    sf.write(work / "voice.wav", np.concatenate(audio), sr)
    out = ROOT / "output" / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(work / "f%05d.jpg"), "-i", str(work / "voice.wav"),
                    "-vf", "format=yuv420p", "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print("Готово:", out)


if __name__ == "__main__":
    main(sys.argv[1])
