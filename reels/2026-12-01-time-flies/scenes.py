"""Рисованный стиль, для монетизации (>60 c). Почему время летит быстрее с возрастом.

Факты:
- «Пропорциональная» теория (философ Paul Janet, 1877): год для 5-летнего = 1/5 жизни, для 50-летнего = 1/50.
- Новизна и память: новые впечатления запоминаются подробно; рутина «сжимается» в памяти, и, оглядываясь назад,
  период кажется коротким (Claudia Hammond, «holiday paradox»: отпуск кажется длинным в воспоминаниях).
- Adrian Bejan (Duke University), European Review, 2019: с возрастом мозг обрабатывает образы медленнее →
  меньше «кадров» в единицу времени → время кажется быстрее. Это гипотеза — подаём как «одна теория».
- Советы: новизна (новые места, навыки, маршруты), внимание к моментам, записывать новое каждый день.
"""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.0
MOTION_FPS = 12
P = PASTEL


def pie(x, y, r, frac, color):
    a = 2 * pi * frac
    big = 1 if frac > 0.5 else 0
    ex, ey = x + r * sin(a), y - r * cos(a)
    return (f'<circle class="ln" cx="{x}" cy="{y}" r="{r}" style="fill:#fff"/>'
            f'<path class="ln" style="fill:{color}" d="M{x} {y} L{x} {y - r} A{r} {r} 0 {big} 1 {ex:.1f} {ey:.1f} Z"/>')


def fast_clock(x, y, s=1.0, period=0.6):
    face = g(x, y, s, '<circle class="ln" cx="0" cy="0" r="90" style="fill:#fff"/>'
                      + "".join(f'<circle cx="{75 * sin(i * pi / 6):.0f}" cy="{-75 * cos(i * pi / 6):.0f}" r="5" style="fill:#111"/>' for i in range(12)))
    big = g(x, y, s, '<path d="M0 -62 V62" style="stroke:none;fill:none"/><path class="ln" d="M0 0 V-62" style="stroke-width:9"/>')
    small = g(x, y, s, '<path d="M0 -42 V42" style="stroke:none;fill:none"/><path class="ln" d="M0 0 V-42" style="stroke-width:11;stroke:#e63946"/>')
    return face + mv(big, "spin", p=period) + mv(small, "spin", p=period * 12)


def snapshot(x, y, s=1.0, sky="#cfe8ff", sun_c="#ffd23f"):
    return g(x, y, s, f'<rect class="ln" x="-90" y="-75" width="180" height="150" rx="10" style="fill:#fff"/>'
                      f'<rect x="-75" y="-62" width="150" height="100" style="fill:{sky}"/>'
                      f'<path class="ln" style="fill:#7cc77a;stroke-width:5" d="M-75 38 L-30 -10 L0 15 L35 -25 L75 38 Z"/>'
                      f'<circle cx="45" cy="-38" r="12" style="fill:{sun_c}"/>')


SCENES = [
    dict(bg=P["lilac"], text="What did I google today? Why did summers feel endless when I was a kid, but now a whole year just flies by?",
         svg=intro_search("why does time go faster as you get older?", "#ddd0ff")),
    dict(bg=P["yellow"], text="You're not imagining it. Almost everyone feels this, and scientists have a few explanations.",
         svg=mv(fast_clock(500, 470, 2.2, 0.5), "shake", a=4, p=0.2) + mv(qmarks(820, 220), "wiggle", a=8, p=0.8)
             + mv(hand("whoosh!", 230, 220, 110, "hand purple", -10), "flyin", d=0.6) + mv(hand("time flies", 500, 900, 120, "hand red", -3), "stamp", d=2.2)),
    dict(bg=P["blue"], text="First, the math. When you're five, one year is a fifth of your whole life. When you're fifty, it's just one fiftieth.",
         svg=mv(person(250, 330, 0.5, "smile", "up"), "bounce", a=18, p=0.6) + mv(g(0, 0, 1, pie(250, 700, 150, 0.2, "#ff9fb3")), "grow", d=1.6)
             + mv(hand("age 5 = 1/5", 250, 940, 85, "hand red", -3), "appear", d=2.2)
             + mv(person(750, 330, 0.6, "smile", "down"), "bob", a=8, p=1.2) + mv(g(0, 0, 1, pie(750, 700, 150, 0.02, "#4fa3f7")), "grow", d=3.6)
             + mv(hand("age 50 = 1/50", 750, 940, 85, "hand blue", 3), "appear", d=4.2)),
    dict(bg=P["peach"], text="So every new year feels smaller compared to everything you've already lived.",
         svg="".join(mv(cal_page(220 + k * 200, 500, 1.0 - k * 0.2, "YEAR", str(k + 1), ["#e63946", "#f08a00", "#4fa3f7", "#8a63d2"][k]), "appear", d=round(0.3 + k * 0.5, 1)) for k in range(4))
             + mv(hand("smaller... and smaller", 500, 880, 100, "hand purple", -2), "appear", d=2.5)),
    dict(bg=P["mint"], text="Second, your brain loves new things. When you're a kid, everything is a first. First snow. First day of school. First trip to the sea.",
         svg=snow(20, 4, "#9cc9f5", (40, 40, 960, 420)) + mv(hand("first snow", 270, 300, 90, "hand blue", -6), "appear", d=1.8)
             + mv(open_book(740, 330, 0.7), "bob", a=10, p=1.4) + mv(hand("first school day", 740, 520, 70, "hand purple", 4), "appear", d=3.0)
             + sea(840) + mv(ship(500, 760, 0.6), "bob", a=10, p=1.2) + mv(sun(860, 640, 50), "spin", p=8)
             + mv(hand("first sea!", 250, 680, 90, "hand orange", -4), "appear", d=4.6)),
    dict(bg=P["pink"], text="New experiences create rich, detailed memories. And when you look back, a time full of memories feels long.",
         svg=mv(brain_face(500, 560, 1.1, "smile"), "bob", a=12, p=1.4)
             + "".join(mv(snapshot(500 + 360 * cos(k * pi / 3), 540 + 330 * sin(k * pi / 3), 0.7, ["#cfe8ff", "#ffe0b0", "#e0d4ff", "#d4f5d0", "#ffd4e0", "#fff2a8"][k]), "flyin", d=round(0.4 + k * 0.45, 2)) for k in range(6))
             + mv(hand("so many memories!", 500, 120, 100, "hand red", -3), "appear", d=3.4)),
    dict(bg=P["blue"], text="But adult life is often routine. Same commute, same desk, same dinner. Your brain stops taking notes, and the weeks blur together.",
         svg="".join(mv(car(200 + k * 300, 260, 0.55, "#9aa3ad"), "move", x=60) for k in range(3))
             + "".join(mv(screen_cube(200 + k * 300, 520, 0.55), "bob", a=4, p=2.0) for k in range(3))
             + "".join(mv(mug(200 + k * 300, 760, 0.9, "#9aa3ad", "think", False), "bob", a=4, p=2.2) for k in range(3))
             + mv(zzz(860, 120, 0.9), "rise", a=30, p=2) + mv(hand("same, same, same", 500, 960, 100, "hand", -2), "shake", a=4, p=0.4, d=2.5)),
    dict(bg=P["yellow"], text="One engineer even thinks our brains process images more slowly as we age. So we catch fewer snapshots of each day, and it feels shorter.",
         svg=mv(tired_eye(500, 300, 1.4, 0.7), "pulse", a=0.06, p=1.6)
             + "".join(mv(snapshot(160 + k * 170, 640, 0.75), "appear", d=round(0.6 + k * 0.25, 2)) for k in range(5))
             + "".join(mv(snapshot(250 + k * 250, 860, 0.75, "#e6e6e6", "#cfcfcf"), "appear", d=round(2.8 + k * 0.5, 2)) for k in range(3))
             + mv(hand("young", 70, 560, 60, "hand green", -8), "appear", d=0.6) + mv(hand("older", 90, 990, 60, "hand orange", -8), "appear", d=2.8)
             + mv(hand("just a theory!", 640, 130, 70, "hand purple", 6), "stamp", d=4.5)),
    dict(bg=P["mint"], text="So how do you slow time down? Do new things. Take a different route. Learn a new skill. Visit a new place. Even try a new recipe.",
         svg=mv(sneaker(230, 280, 0.8), "bounce", a=16, p=0.6) + mv(hand("new route", 230, 430, 80, "hand blue", -4), "appear", d=1.6)
             + mv(open_book(760, 290, 0.6), "wiggle", a=5, p=1.0) + mv(hand("new skill", 760, 440, 80, "hand purple", 4), "appear", d=2.6)
             + mv(ship(250, 700, 0.55), "bob", a=12, p=1.2) + mv(hand("new place", 250, 870, 80, "hand orange", -4), "appear", d=3.6)
             + mv(pan(760, 690, 0.4), "shake", a=4, p=0.3) + mv(hand("new recipe", 760, 870, 80, "hand red", 4), "appear", d=4.8)),
    dict(bg=P["peach"], text="Notice the small moments, and write down one new thing every single day. More new memories means a longer, richer year.",
         svg=mv(open_book(500, 450, 1.1), "bob", a=8, p=1.6) + "".join(mv(check(380 + k * 120, 430, 0.8), "stamp", d=round(1.0 + k * 0.6, 1)) for k in range(3))
             + mv(star(840, 200, 1.6), "spin", p=3) + mv(star(170, 240, 1.2, "#ff9fb3"), "spin", p=-4) + mv(hand("1 new thing a day", 500, 830, 100, "hand purple", -3), "appear", d=3.0)),
    dict(bg=P["lilac"], text="Maybe that's why I google something new every day. It's my little way of making time slow down.",
         svg=mv(phone(500, 480, 1.3) + '<rect x="447" y="390" width="106" height="170" rx="10" style="fill:#fff"/>' + google_word(500, 490, 40), "bob", a=12, p=1.4) + mv(google_word(500, 240, 120), "pulse", a=0.06, p=1.0)
             + mv(fast_clock(820, 760, 0.8, 6.0), "bob", a=6, p=1.8) + mv(heart(200, 760, 0.7), "pulse", a=0.15, p=0.8)
             + mv(hand("slow down, time", 500, 960, 100, "hand red", -3), "appear", d=2.0)),
]
