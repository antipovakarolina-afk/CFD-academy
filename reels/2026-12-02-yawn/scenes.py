"""Рисованный стиль, для монетизации (>60 c). Почему зевота заразна.

Факты:
- Зевают почти все позвоночные; дети зевают ещё в утробе (с ~11–15 недель).
- Миф про кислород: Provine (1987) — дыхание воздухом с большим O2 или CO2 не меняло частоту зевков.
- Ведущая гипотеза — охлаждение мозга (Gallup & Gallup, 2007): глубокий вдох прохладного воздуха и растяжение челюсти
  усиливают кровоток и охлаждают мозг. Охлаждающий компресс на лоб и дыхание носом снижали заразную зевоту.
- Средний человеческий зевок ~6 секунд; у видов с большим мозгом зевки длиннее (Gallup et al., 2016).
- Заразная зевота: примерно 40–60% взрослых зевают, увидев зевок; даже чтение/мысли о зевоте (Provine).
- Сильнее между близкими: семья > друзья > знакомые > незнакомцы (Norscia & Palagi, 2011).
- Собаки «ловят» зевоту от людей (Joly-Mascheroni et al., 2008); шимпанзе тоже.
- Дети до ~4 лет почти не заражаются зевотой (Helt et al., 2010).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL


def yawner(x, y, s=1.0, color="#ffd9a8", hair="#6b4a2b"):
    """круглое лицо, глаза закрыты, рот — большая «О»"""
    return g(x, y, s, f'<circle class="ln" cx="0" cy="0" r="110" style="fill:{color}"/>'
                      f'<path class="ln" style="fill:{hair}" d="M-105 -30 q10 -95 105 -85 q95 -10 105 85 q-50 -45 -105 -45 q-55 0 -105 45z"/>'
                      '<path class="ln" style="stroke-width:6" d="M-55 -15 q15 12 30 0 M25 -15 q15 12 30 0"/>'
                      '<ellipse class="ln" cx="0" cy="45" rx="34" ry="46" style="fill:#7a2e3a"/>'
                      '<ellipse cx="0" cy="72" rx="18" ry="10" style="fill:#ff8fa3"/>'
                      '<circle cx="-70" cy="30" r="14" style="fill:#ff9fb3;opacity:.6"/><circle cx="70" cy="30" r="14" style="fill:#ff9fb3;opacity:.6"/>')


def face(x, y, s=1.0, color="#ffd9a8", hair="#6b4a2b"):
    return g(x, y, s, f'<circle class="ln" cx="0" cy="0" r="110" style="fill:{color}"/>'
                      f'<path class="ln" style="fill:{hair}" d="M-105 -30 q10 -95 105 -85 q95 -10 105 85 q-50 -45 -105 -45 q-55 0 -105 45z"/>'
                      '<circle cx="-40" cy="-10" r="10" style="fill:#111"/><circle cx="40" cy="-10" r="10" style="fill:#111"/>'
                      '<path class="ln" style="stroke-width:6" d="M-25 40 q25 18 50 0"/>')


def dog(x, y, s=1.0, color="#d9a066"):
    return g(x, y, s, f'<ellipse class="ln" cx="0" cy="80" rx="110" ry="90" style="fill:{color}"/>'
                      f'<circle class="ln" cx="0" cy="-60" r="85" style="fill:{color}"/>'
                      '<path class="ln" style="fill:#8a5a2b" d="M-75 -110 q-60 20 -40 120 q30 -20 45 -60z M75 -110 q60 20 40 120 q-30 -20 -45 -60z"/>'
                      '<path class="ln" style="stroke-width:6" d="M-45 -75 q12 10 24 0 M21 -75 q12 10 24 0"/>'
                      '<ellipse class="ln" cx="0" cy="-20" rx="26" ry="32" style="fill:#7a2e3a"/>'
                      '<ellipse cx="0" cy="-58" rx="14" ry="10" style="fill:#111"/>')


def thermo(x, y, s=1.0, level=0.4, color="#4fa3f7"):
    h = 200 * level
    return g(x, y, s, '<rect class="ln" x="-28" y="-150" width="56" height="240" rx="28" style="fill:#fff"/>'
                      f'<rect x="-14" y="{80 - h:.0f}" width="28" height="{h:.0f}" rx="12" style="fill:{color}"/>'
                      f'<circle class="ln" cx="0" cy="110" r="45" style="fill:{color}"/>')


def ice(x, y, s=1.0):
    return g(x, y, s, '<rect class="ln" x="-60" y="-60" width="120" height="120" rx="18" style="fill:#dff1ff;stroke:#4fa3f7"/>'
                      '<path class="ln" style="stroke:#fff;stroke-width:10" d="M-35 -30 q10 -15 25 -15"/>')


SKINS = [("#ffd9a8", "#6b4a2b"), ("#c68a5e", "#2b1a10"), ("#f7c9a0", "#e0a030"), ("#8d5a3b", "#111111"), ("#ffe0c4", "#b0452d")]

SCENES = [
    dict(bg=P["lilac"], text="What did I google today? Why is yawning contagious? Quick challenge: try not to yawn while watching this.",
         svg=intro_search("why is yawning contagious?", "#ddd0ff")),
    dict(bg=P["yellow"], text="Almost every animal with a backbone yawns. Even babies yawn before they're born.",
         svg=mv(yawner(260, 380, 0.9), "pulse", a=0.08, p=1.4) + mv(cat(760, 420, 0.8), "bob", a=8, p=1.6) + mv(dog(500, 760, 0.8), "bob", a=8, p=1.8)
             + mv(hand("everyone yawns", 500, 140, 110, "hand purple", -3), "stamp", d=0.6)),
    dict(bg=P["blue"], text="For years, people thought we yawn to get more oxygen. But when scientists gave people extra oxygen, they yawned just as much.",
         svg=mv(yawner(500, 450, 1.5), "pulse", a=0.06, p=1.4) + mv(hand("O₂", 220, 250, 140, "hand blue", -6), "bob", a=12, p=1.2)
             + mv(hand("O₂", 800, 260, 120, "hand blue", 6), "bob", a=12, p=1.4) + mv(hand("myth!", 500, 900, 140, "hand red", -5), "stamp", d=3.6)),
    dict(bg=P["mint"], text="The best theory today? Yawning cools your brain. The big stretch and the gulp of cooler air bring fresh blood to your head, like a little air conditioner.",
         svg=mv(brain_face(420, 500, 1.1, "calm"), "bob", a=8, p=1.6) + mv(thermo(800, 470, 1.2, 0.35), "appear", d=1.6)
             + mv(snow(14, 5, "#9cc9f5", (150, 150, 700, 330)), "fall", a=40, p=2.0) + mv(hand("brain A/C", 500, 900, 120, "hand blue", -3), "stamp", d=3.4)),
    dict(bg=P["peach"], text="An average human yawn lasts about six seconds. And animals with bigger brains tend to have longer yawns.",
         svg=mv(hand("~6 sec", 500, 220, 150, "hand red", -4), "stamp", d=0.4)
             + mv(cat(260, 650, 0.6), "bob", a=6, p=1.4) + mv(hand("short", 260, 900, 80, "hand orange", -3), "appear", d=2.0)
             + mv(yawner(740, 620, 1.0), "pulse", a=0.06, p=1.4) + mv(hand("long!", 740, 900, 90, "hand purple", 3), "appear", d=3.2)),
    dict(bg=P["pink"], text="Now the fun part. About half of all adults yawn just from seeing someone else yawn. Even reading about it can do the trick.",
         svg="".join(mv(yawner(170 + k * 165, 480 + (k % 2) * 120, 0.62, *SKINS[k]), "appear", d=round(0.5 + k * 0.6, 1)) for k in range(5))
             + mv(hand("40-60%", 500, 220, 140, "hand red", -4), "stamp", d=3.4) + mv(open_book(500, 880, 0.45), "wiggle", a=5, p=1.0, d=4.2)),
    dict(bg=P["yellow"], text="Scientists think it's about empathy. Your brain quietly copies the people around you, a bit like a mirror.",
         svg=mv(face(300, 480, 1.0), "bob", a=8, p=1.4) + mv(yawner(700, 480, 1.0, *SKINS[2]), "bob", a=8, p=1.4)
             + '<path class="ln" style="stroke:#b79bff;stroke-dasharray:16 14" d="M440 470 h120"/>'
             + mv(hand("copy!", 500, 360, 90, "hand purple", -4), "appear", d=1.6)
             + mv(heart(500, 760, 0.8), "pulse", a=0.15, p=0.7) + mv(hand("empathy", 500, 930, 110, "hand red", -3), "stamp", d=2.6)),
    dict(bg=P["lilac"], text="That's why yawns spread fastest between family, then friends, and slowest between strangers.",
         svg=mv(heart(500, 250, 1.0), "pulse", a=0.15, p=0.6)
             + mv(hand("family", 500, 420, 110, "hand red", -2), "appear", d=0.8) + mv(hand("friends", 500, 580, 95, "hand purple", 2), "appear", d=1.8)
             + mv(hand("strangers", 500, 730, 80, "hand blue", -2), "appear", d=2.8)
             + '<path class="ln" style="stroke:#999" d="M820 380 V780 M790 750 l30 40 l30 -40"/>'),
    dict(bg=P["mint"], text="Your dog can even catch your yawn. But little kids under about four usually don't. Their empathy is still growing.",
         svg=mv(yawner(280, 420, 0.9), "pulse", a=0.06, p=1.4) + mv(dog(720, 450, 0.85), "pulse", a=0.06, p=1.4, d=1.2)
             + '<path class="ln" style="stroke:#b79bff;stroke-dasharray:16 14" d="M410 430 h160"/>'
             + mv(hand("dogs: yes", 500, 700, 100, "hand green", -3), "stamp", d=1.6)
             + mv(face(500, 860, 0.45, "#ffe0c4", "#e0a030"), "bob", a=8, p=1.0) + mv(hand("kids under 4: nope", 500, 990, 70, "hand orange", 2), "appear", d=3.4)),
    dict(bg=P["blue"], text="Want to stop a yawn? Breathe through your nose, or put something cold on your forehead. You're cooling your brain the easy way.",
         svg=mv(face(500, 470, 1.4), "bob", a=8, p=1.6) + mv(ice(500, 260, 0.9), "bob", a=10, p=1.2)
             + mv(hand("nose breathing", 500, 800, 100, "hand blue", -3), "appear", d=1.2) + mv(hand("cold forehead", 500, 930, 100, "hand purple", 2), "appear", d=3.4)),
    dict(bg=P["peach"], text="I yawned about five times just writing this. If you did too, don't worry. Your brain is just being social.",
         svg=mv(yawner(500, 470, 1.6), "pulse", a=0.08, p=1.2) + mv(zzz(800, 220, 1.0), "rise", a=30, p=2)
             + mv(hand("x5", 230, 260, 130, "hand red", -8), "stamp", d=1.4) + mv(hand("social brain", 500, 900, 120, "hand purple", -3), "stamp", d=2.8)),
]
