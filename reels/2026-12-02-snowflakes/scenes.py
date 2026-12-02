"""Рисованный стиль, для монетизации (>60 c). Почему у каждой снежинки 6 лучей.

Факты:
- Молекула воды H2O изогнута; при замерзании молекулы соединяются водородными связями в шестиугольную решётку (лёд Ih) → 6-кратная симметрия.
- Снежинка рождается в облаке на крошечной пылинке/пыльце как маленькая шестигранная призма.
- Углы шестиугольника выступают дальше и ловят больше пара → из шести углов растут шесть лучей.
- Все шесть лучей растут в одних и тех же условиях (температура, влажность) → растут почти одинаково.
- Форма зависит от температуры (диаграмма Накаи): около −2 °C пластинки, около −5 °C иглы/столбики, около −15 °C звёзды-дендриты.
- Каждая снежинка падает своим путём через разные условия → уникальная форма.
- Уилсон Бентли (Вермонт) первым сфотографировал снежинку 15 января 1885 года, за жизнь — более 5000 снимков.
- В 1988 г. Нэнси Найт нашла два одинаковых простых кристалла-призмы → «никогда» не совсем строго; сложные звёзды практически уникальны.
- Оценка: около 10^24 (септиллион) снежинок выпадает в год (часто цитируемая оценка).
"""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.1
MOTION_FPS = 12
P = PASTEL
ICE = "#4fa3f7"


def hexagon(x, y, r, fill="#e6f4ff", stroke=ICE, w=7):
    pts = " ".join(f"{x + r * cos(pi / 3 * k + pi / 6):.0f},{y + r * sin(pi / 3 * k + pi / 6):.0f}" for k in range(6))
    return f'<polygon class="ln" points="{pts}" style="fill:{fill};stroke:{stroke};stroke-width:{w}"/>'


def flake(x, y, s=1.0, kind="star", color=ICE):
    st = f"stroke:{color}"
    if kind == "plate":
        return g(x, y, s, hexagon(0, 0, 90, "#e6f4ff", color) + hexagon(0, 0, 50, "none", color, 5)
                 + "".join(f'<path class="ln" style="{st};stroke-width:5" d="M0 0 L{78 * cos(pi / 3 * k + pi / 6):.0f} {78 * sin(pi / 3 * k + pi / 6):.0f}"/>' for k in range(6)))
    if kind == "needle":
        return g(x, y, s, f'<rect class="ln" x="-14" y="-110" width="28" height="220" rx="6" style="fill:#e6f4ff;{st}"/>'
                          f'<path class="ln" style="{st};stroke-width:4" d="M0 -95 V95"/>')
    if kind == "prism":
        return g(x, y, s, hexagon(0, 0, 40, "#e6f4ff", color) + hexagon(0, -30, 40, "#f4faff", color))
    arms = ""
    for k in range(6):
        a = pi / 3 * k - pi / 2
        c, sn = cos(a), sin(a)
        arms += f'<path class="ln" style="{st};stroke-width:9" d="M0 0 L{110 * c:.0f} {110 * sn:.0f}"/>'
        for d, ln in ((50, 32), (80, 22)):
            bx, by = d * c, d * sn
            for side in (-1, 1):
                b = a + side * pi / 4
                arms += f'<path class="ln" style="{st};stroke-width:7" d="M{bx:.0f} {by:.0f} L{bx + ln * cos(b):.0f} {by + ln * sin(b):.0f}"/>'
    return g(x, y, s, arms + hexagon(0, 0, 18, "#ffffff", color, 5))


def h2o(x, y, s=1.0):
    return g(x, y, s, '<path class="ln" style="stroke-width:9" d="M0 0 L-70 55 M0 0 L70 55"/>'
                      '<circle class="ln" cx="0" cy="0" r="52" style="fill:#ff6b6b"/>'
                      '<circle class="ln" cx="-70" cy="55" r="30" style="fill:#fff"/><circle class="ln" cx="70" cy="55" r="30" style="fill:#fff"/>'
                      '<circle cx="-16" cy="-8" r="6" style="fill:#111"/><circle cx="16" cy="-8" r="6" style="fill:#111"/>'
                      '<path class="ln" style="stroke-width:5" d="M-14 14 q14 12 28 0"/>')


def cloud(x, y, s=1.0, fill="#ffffff"):
    return g(x, y, s, f'<path class="ln" style="fill:{fill}" d="M-150 50 q-60 0 -60 -50 q0 -55 65 -50 q15 -70 90 -60 q50 -55 115 -5 '
                      f'q75 -15 85 55 q55 10 45 60 q-5 50 -60 50 z"/>')


def camera(x, y, s=1.0):
    return g(x, y, s, '<path class="ln" style="fill:#8b5a2b" d="M-110 -70 h220 v150 h-220 z"/>'
                      '<path class="ln" style="fill:#5c3a1a" d="M-60 -70 l20 -40 h80 l20 40 z"/>'
                      '<circle class="ln" cx="0" cy="5" r="50" style="fill:#2b2b30"/><circle cx="-15" cy="-10" r="12" style="fill:#fff"/>'
                      '<path class="ln" d="M-80 80 L-110 230 M80 80 L110 230 M0 80 V230"/>')


SCENES = [
    dict(bg=P["blue"], text="What did I google today? No two snowflakes are the same. But every single one has six sides. Why six?",
         svg=intro_search("why do snowflakes have 6 sides?", "#cfe8ff")),
    dict(bg=P["lilac"], text="It all starts with a tiny water molecule. One oxygen and two hydrogens, shaped a bit like a Mickey Mouse head.",
         svg=mv(h2o(500, 480, 2.2), "bob", a=14, p=1.4) + mv(hand("H₂O", 500, 220, 130, "hand blue", -4), "stamp", d=0.8)
             + mv(hand("O", 500, 900, 80, "hand red", 0), "appear", d=1.8) + mv(hand("H", 300, 760, 80, "hand", 0), "appear", d=2.4)
             + mv(hand("H", 700, 760, 80, "hand", 0), "appear", d=2.8)),
    dict(bg=P["blue"], text="When water freezes, those molecules hold hands at a perfect angle. And the only shape they can build together is a hexagon.",
         svg="".join(mv(h2o(500 + 230 * cos(pi / 3 * k + pi / 6), 520 + 230 * sin(pi / 3 * k + pi / 6), 0.7), "flyin", d=round(0.3 + k * 0.3, 1)) for k in range(6))
             + mv(g(0, 0, 1, hexagon(500, 520, 230, "none", ICE, 9)), "appear", d=2.4)
             + mv(hand("a hexagon!", 500, 940, 120, "hand purple", -3), "stamp", d=3.2)),
    dict(bg=P["mint"], text="High up in a freezing cloud, a snowflake is born around a speck of dust. At first, it's just a tiny six sided crystal.",
         svg=mv(cloud(500, 300, 1.6), "bob", a=8, p=2.0) + mv(g(0, 0, 1, '<circle class="ln" cx="500" cy="620" r="10" style="fill:#8b5a2b"/>'), "pulse", a=0.3, p=0.8)
             + mv(flake(500, 640, 1.4, "prism"), "grow", d=1.5) + mv(hand("dust", 300, 620, 80, "hand orange", -6), "appear", d=0.8)
             + mv(hand("baby snowflake", 500, 900, 100, "hand blue", -2), "appear", d=2.8)),
    dict(bg=P["blue"], text="Then the six corners start to grow. They stick out the most, so they catch the most water vapor. And six corners become six arms.",
         svg=mv(flake(500, 520, 3.2, "star"), "grow", d=0.4) + mv(flake(500, 520, 3.2, "star"), "spin", p=14)
             + "".join(mv(hand(str(k + 1), 500 + 420 * cos(pi / 3 * k - pi / 2), 540 + 400 * sin(pi / 3 * k - pi / 2), 80, "hand red", 0), "appear", d=round(1.4 + k * 0.4, 1)) for k in range(6))),
    dict(bg=P["peach"], text="And why do all six arms look the same? Because they grow at the same moment, in the same air, at the same temperature.",
         svg=mv(flake(500, 470, 2.4, "star"), "spin", p=10) + mv(clock12(200, 860, 0.8), "bob", a=6, p=1.4)
             + mv(hand("same time", 200, 990, 60, "hand purple", -3), "appear", d=1.6)
             + mv(hand("same air", 500, 900, 80, "hand blue", 0), "appear", d=2.4) + mv(hand("same cold", 800, 860, 80, "hand red", 3), "appear", d=3.2)),
    dict(bg=P["yellow"], text="The temperature even decides the style. Around minus two, you get flat plates. Around minus five, tiny needles. And around minus fifteen, those classic stars.",
         svg=mv(flake(200, 420, 1.2, "plate"), "appear", d=1.2) + mv(hand("-2°C", 200, 640, 90, "hand blue", -4), "appear", d=1.4)
             + mv(flake(500, 420, 1.2, "needle"), "appear", d=3.0) + mv(hand("-5°C", 500, 640, 90, "hand purple", 0), "appear", d=3.2)
             + mv(flake(800, 420, 1.2, "star"), "appear", d=4.8) + mv(hand("-15°C", 800, 640, 90, "hand red", 4), "appear", d=5.0)
             + mv(hand("snowflake styles", 500, 880, 100, "hand orange", -2), "stamp", d=0.4)),
    dict(bg=P["mint"], text="Every snowflake takes its own path down, through different air and different cold. So each one ends up with its own unique shape.",
         svg=cloud(500, 160, 1.2) + "".join(
             mv(flake(240 + k * 260, 380 + (k % 2) * 160, 0.8, "star", ["#4fa3f7", "#8a63d2", "#2bb3a3"][k]), "fall", a=300, p=3.0 + k * 0.6) for k in range(3))
             + "".join(f'<path class="ln" style="stroke:#9cc9f5;stroke-dasharray:14 16" d="M{240 + k * 260} 250 q{(-1) ** k * 90} 250 0 500 q{(-1) ** k * -90} 150 0 220"/>' for k in range(3))
             + mv(hand("unique!", 500, 960, 120, "hand red", -3), "stamp", d=3.0)),
    dict(bg=P["lilac"], text="In 1885, a farmer named Wilson Bentley took the first photo of a single snowflake. He photographed more than five thousand, and never found two alike.",
         svg=mv(camera(330, 470, 1.3), "bob", a=6, p=1.8) + mv(hand("1885", 330, 200, 130, "hand red", -4), "stamp", d=0.6)
             + "".join(mv(flake(720 + (k % 2) * 160, 330 + (k // 2) * 200, 0.55, "star", ICE), "flyin", d=round(1.6 + k * 0.4, 1)) for k in range(6))
             + mv(hand("5,000+ photos", 500, 950, 100, "hand purple", -2), "appear", d=4.0)),
    dict(bg=P["blue"], text="Fun fact: in 1988, a scientist did find two identical ones. But they were tiny simple crystals, not fancy stars.",
         svg=mv(flake(330, 480, 2.0, "prism"), "bob", a=10, p=1.2) + hand("=", 500, 520, 200, "hand purple") + mv(flake(670, 480, 2.0, "prism"), "bob", a=10, p=1.2)
             + mv(hand("1988", 500, 200, 120, "hand red", -4), "stamp", d=0.6) + mv(hand("twins!", 500, 880, 120, "hand blue", -3), "stamp", d=2.4)),
    dict(bg=P["night"], text="About a septillion snowflakes fall every year. That's a one with twenty four zeros. And every star has six arms.",
         svg=snow(40, 7) + mv(hand("1,000,000,000,000,000,000,000,000", 500, 450, 52, "hand", -2), "appear", d=1.0)
             + "".join(mv(flake(200 + k * 300, 760, 0.7, "star", "#cfe8ff"), "spin", p=6 + k) for k in range(3))
             + mv(hand("every year", 500, 260, 110, "hand blue", -4), "stamp", d=2.8)),
    dict(bg=P["blue"], text="Next time it snows, catch one on your sleeve and count the arms. I'll be out there counting too.",
         svg=mv(flake(500, 460, 3.0, "star"), "spin", p=12) + mv(sparkle(200, 220, 1.2), "spin", p=3) + mv(sparkle(820, 260, 1.0), "spin", p=-3)
             + snow(16, 11, "#9cc9f5") + mv(hand("count to six!", 500, 880, 120, "hand purple", -3), "stamp", d=2.0)),
]
