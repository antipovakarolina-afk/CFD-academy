"""Рисованный стиль, для монетизации (>60 c). Глаза северных оленей зимой синеют.

Факты:
- Stokkan et al., Proc. R. Soc. B, 2013: отражающий слой глаза (tapetum lucidum) у оленей летом золотой, зимой глубоко-синий.
- Зимой в Арктике месяцами сумерки; зрачки почти всё время расширены → давление в глазу растёт, волокна коллагена в тапетуме
  сжимаются и отражают синий свет. Меньше света выходит обратно, больше рассеивается внутри → глаз чувствительнее в темноте.
- Тапетум — то, из-за чего у кошек и собак «светятся» глаза в темноте.
- Hogg et al., J. Exp. Biol., 2011: олени видят ультрафиолет. На снегу (отражает УФ) тёмными становятся лишайник (их еда)
  и шерсть волков (поглощает УФ).
- Ince et al., BMJ, 2012 (рождественский выпуск): в носу оленя очень плотная сеть сосудов → нос тёплый и красноватый
  («настоящий Рудольф»).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL
GOLD, BLUE = "#e0a020", "#3b6fd8"


def eye_big(x, y, s=1.0, color=GOLD, pupil=30):
    return g(x, y, s, '<path class="ln" style="fill:#fff" d="M-200 0 q200 -170 400 0 q-200 170 -400 0z"/>'
                      f'<circle class="ln" cx="0" cy="0" r="95" style="fill:{color}"/><circle cx="0" cy="0" r="{pupil}" style="fill:#111"/>'
                      '<circle cx="-30" cy="-30" r="16" style="fill:#fff"/>')


def wolf(x, y, s=1.0, color="#cfd3da"):
    return g(x, y, s, f'<path class="ln" style="fill:{color}" d="M-90 60 q-20 -90 20 -140 l-10 -60 l50 40 q30 -10 60 0 l50 -40 l-10 60 q40 50 20 140 q-90 50 -180 0z"/>'
                      '<circle cx="-35" cy="-30" r="9" style="fill:#111"/><circle cx="35" cy="-30" r="9" style="fill:#111"/>'
                      '<ellipse cx="0" cy="25" rx="18" ry="12" style="fill:#111"/>')


def lichen(x, y, s=1.0, color="#9aa86b"):
    return g(x, y, s, "".join(f'<circle class="ln" cx="{dx}" cy="{dy}" r="{r}" style="fill:{color};stroke-width:5"/>' for dx, dy, r in
                              ((0, 0, 30), (-35, 10, 22), (35, 12, 24), (-15, -28, 18), (20, -25, 20))))


SCENES = [
    dict(bg=P["blue"], text="What did I google today? Reindeer eyes change color in winter. Yes, really. From gold to blue.",
         svg=intro_search("do reindeer eyes change color?", "#cfe8ff")),
    dict(bg=P["yellow"], text="In summer, the Arctic sun almost never sets. And a reindeer's eyes shine gold, just like a cat's eyes at night.",
         svg=mv(sun(800, 220, 90), "spin", p=10) + mv(reindeer(400, 560, 1.3, GOLD), "bob", a=10, p=1.6)
             + mv(hand("summer", 500, 920, 120, "hand orange", -3), "stamp", d=1.2)),
    dict(bg=P["night"], text="But in winter, it's dark for months. So their eyes slowly turn a deep, beautiful blue.",
         svg=snow(30, 3) + mv(moon(800, 200, 70), "bob", a=8, p=2) + mv(reindeer(450, 560, 1.3, BLUE), "bob", a=10, p=1.6)
             + mv(hand("winter", 500, 920, 120, "hand blue", -3), "stamp", d=1.2)),
    dict(bg=P["lilac"], text="Here's how. At the back of the eye there's a mirror layer. It bounces light back, so the eye can use it twice.",
         svg=mv(eye_big(500, 480, 1.6), "pulse", a=0.04, p=1.6)
             + mv(f'<path class="ln" style="stroke:#ffd23f;stroke-width:10" d="M60 200 L380 420"/>', "appear", d=1.0)
             + mv(f'<path class="ln" style="stroke:#ffd23f;stroke-width:10;stroke-dasharray:18 14" d="M420 420 L760 200"/>', "appear", d=2.2)
             + mv(hand("mirror layer", 500, 860, 110, "hand purple", -3), "stamp", d=2.8)),
    dict(bg=P["blue"], text="In the long winter dark, their pupils stay wide open. Pressure builds inside the eye and squeezes that mirror. And a squeezed mirror reflects blue.",
         svg=mv(eye_big(500, 420, 1.4, BLUE, 70), "pulse", a=0.05, p=1.2)
             + mv(hand("wide open", 500, 150, 100, "hand", -4), "appear", d=0.8)
             + mv(hand("→ ←", 500, 720, 140, "hand red", 0), "shake", a=8, p=0.3, d=2.0) + mv(hand("squeeze = blue", 500, 900, 110, "hand blue", -3), "stamp", d=3.6)),
    dict(bg=P["night"], text="Less light escapes, and more of it bounces around inside. So blue eyes are much better at seeing in the dark.",
         svg=snow(20, 9) + mv(eye_big(500, 450, 1.3, BLUE), "bob", a=8, p=1.6)
             + "".join(mv(sparkle(500 + dx, 450 + dy, 1.0), "spin", p=3, d=round(1.0 + k * 0.4, 1)) for k, (dx, dy) in enumerate([(-300, -200), (300, -180), (-280, 220), (290, 230)]))
             + mv(hand("night vision", 500, 880, 120, "hand blue", -3), "stamp", d=2.6)),
    dict(bg=P["mint"], text="Reindeer can also see ultraviolet light. Snow reflects it, so anything that soaks it up looks dark and stands out.",
         svg=mv(reindeer(500, 460, 1.0, BLUE), "bob", a=8, p=1.6)
             + "".join(mv(hand("UV", 150 + k * 175, 140 + (k % 2) * 40, 80, "hand purple", (-1) ** k * 6), "bob", a=10, p=1.0 + k * 0.2) for k in range(5))
             + mv(hand("they see UV!", 500, 900, 120, "hand purple", -3), "stamp", d=2.0)),
    dict(bg=P["blue"], text="Like lichen, their favorite snack. Or a hungry wolf. On the bright snow, both pop out like dark shadows.",
         svg='<rect x="0" y="700" width="1000" height="300" style="fill:#ffffff"/>'
             + mv(lichen(260, 760, 1.3, "#3d4a2a"), "pulse", a=0.1, p=1.0, d=0.8) + mv(hand("snack!", 260, 600, 90, "hand green", -6), "appear", d=1.2)
             + mv(wolf(740, 700, 1.0, "#4a4a52"), "shake", a=6, p=0.4, d=2.4) + mv(hand("danger!", 740, 470, 90, "hand red", 6), "stamp", d=2.8)),
    dict(bg=P["pink"], text="And Rudolph's red nose? Reindeer noses are packed with tiny blood vessels. They keep the nose warm, and yes, a little bit red.",
         svg=mv(reindeer(500, 600, 1.4, BLUE, "#e63946"), "bob", a=10, p=1.4)
             + mv(g(0, 0, 1, '<circle cx="500" cy="663" r="60" style="fill:#ff6b6b;opacity:.35"/>'), "pulse", a=0.3, p=0.8)
             + mv(hand("real Rudolph!", 500, 110, 100, "hand red", -4), "stamp", d=1.6) + mv(hand("warm nose", 500, 960, 100, "hand orange", 2), "appear", d=3.2)),
    dict(bg=P["night"], text="So if you ever see Santa's sleigh this December, look closely. Those reindeer eyes should be glowing blue.",
         svg=snow(30, 12) + mv(moon(500, 260, 120), "bob", a=8, p=2)
             + "".join(mv(reindeer(250 + k * 250, 700, 0.6, BLUE, "#e63946" if k == 0 else "#2b1a10"), "move", x=-80, y=-40, d=round(k * 0.3, 1)) for k in range(3))
             + mv(hand("blue eyes!", 500, 960, 110, "hand blue", -3), "stamp", d=2.4)),
    dict(bg=P["blue"], text="I googled this for five minutes and now I can't stop thinking about blue eyed reindeer.",
         svg=mv(reindeer(500, 520, 1.6, BLUE, "#e63946"), "bounce", a=20, p=0.8) + mv(google_word(500, 150, 110), "pulse", a=0.06, p=1.0)
             + mv(heart(200, 800, 0.7), "pulse", a=0.15, p=0.8) + mv(heart(800, 800, 0.6, "#b79bff"), "pulse", a=0.15, p=0.9)),
]
