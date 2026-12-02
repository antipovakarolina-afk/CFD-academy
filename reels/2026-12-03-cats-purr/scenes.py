"""Рисованный стиль, для монетизации (>60 c). Почему кошки мурчат.

Факты:
- Мышцы гортани быстро дёргают голосовые складки ~20–30 раз в секунду, на вдохе и на выдохе → мурчание без пауз.
- Частота мурчания ~25–150 Гц.
- Котята начинают мурчать в первые дни жизни; рождаются слепыми и глухими, а мать мурчит — котята чувствуют вибрацию.
- Кошки мурчат не только от удовольствия: при стрессе, боли, родах — вероятно, чтобы успокоиться.
- von Muggenthaler, 2001: частоты мурчания (особенно 25–50 Гц) совпадают с частотами, которые в медицине связывают
  с заживлением костей → гипотеза «самолечения» (подаём как «some scientists think»).
- McComb et al., Current Biology, 2009: «просящее мурчание» — кошки подмешивают высокий звук, похожий на плач младенца,
  и люди воспринимают его как более срочный.
- Гепарды и пумы мурчат; львы и тигры рычат, но мурчать как домашние кошки не могут.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.02
MOTION_FPS = 12
P = PASTEL


def purr_waves(x, y, s=1.0, color="#b79bff"):
    return "".join(mv(f'<path class="ln" style="stroke:{color};stroke-width:7" d="M{x + d * s} {y - 60 * s} q{30 * s} {60 * s} 0 {120 * s} '
                      f'M{x - d * s} {y - 60 * s} q{-30 * s} {60 * s} 0 {120 * s}"/>', "pulse", a=0.15, p=0.4, d=round(k * 0.15, 2))
                   for k, d in enumerate((130, 170, 210)))


def kitten(x, y, s=1.0, color="#f3c58e"):
    return cat(x, y, s, color) + g(x, y, s, '<path class="ln" style="stroke-width:5" d="M-36 -95 q12 10 24 0 M12 -95 q12 10 24 0"/>')


def big_cat(x, y, s=1.0, color="#e8a33d", mane=True):
    m = f'<circle class="ln" cx="0" cy="-90" r="110" style="fill:#b5651d"/>' if mane else ""
    return g(x, y, s, m) + cat(x, y, s, color)


SCENES = [
    dict(bg=P["peach"], text="What did I google today? How do cats purr, and why? The answer surprised even scientists.",
         svg=intro_search("why do cats purr?", "#ffd9bf")),
    dict(bg=P["yellow"], text="Purring comes from your cat's throat. Tiny muscles twitch the vocal cords about twenty to thirty times every second.",
         svg=mv(cat(500, 520, 1.4), "pulse", a=0.02, p=0.1) + purr_waves(500, 470, 1.4)
             + mv(hand("prrrrr", 500, 160, 130, "hand purple", -4), "shake", a=4, p=0.15, d=0.8) + mv(hand("25x per second", 500, 920, 100, "hand red", -3), "stamp", d=2.4)),
    dict(bg=P["mint"], text="And they purr both breathing in and breathing out. That's why it sounds like one long, non stop rumble.",
         svg=mv(cat(500, 520, 1.3, "#9aa3ad"), "pulse", a=0.04, p=1.6) + purr_waves(500, 470, 1.3, "#5fae5a")
             + mv(hand("in", 230, 300, 100, "hand blue", -6), "appear", d=1.0) + mv(hand("out", 780, 300, 100, "hand orange", 6), "appear", d=2.0)
             + mv(hand("non-stop", 500, 920, 110, "hand green", -3), "stamp", d=3.0)),
    dict(bg=P["pink"], text="Kittens are born blind and deaf. But they can feel their mom purring. It's like a vibrating map that says: food is here.",
         svg=mv(cat(500, 440, 1.2, "#f3a95e"), "pulse", a=0.02, p=0.1) + purr_waves(500, 400, 1.2, "#ff8fc7")
             + "".join(mv(kitten(330 + k * 170, 830, 0.4), "bob", a=6, p=1.0 + k * 0.2, d=round(1.0 + k * 0.4, 1)) for k in range(3))
             + mv(hand("follow the purr", 500, 140, 100, "hand red", -4), "appear", d=2.6)),
    dict(bg=P["blue"], text="Cats purr when they're happy, sure. But they also purr when they're scared, hurt, or even giving birth.",
         svg=mv(cat(280, 480, 0.8, "#f3a95e"), "bob", a=6, p=1.4) + mv(heart(280, 260, 0.5), "pulse", a=0.15, p=0.8)
             + mv(cat(720, 480, 0.8, "#9aa3ad"), "shake", a=4, p=0.3, d=1.4) + mv(hand("scared", 720, 260, 80, "hand blue", 4), "appear", d=1.8)
             + mv(hand("not just happy", 500, 880, 110, "hand purple", -3), "stamp", d=3.2)),
    dict(bg=P["lilac"], text="So purring might be a way to calm themselves down. A built in comfort blanket.",
         svg=mv(cat(500, 520, 1.3, "#f3a95e"), "bob", a=6, p=2.0) + mv(zzz(780, 260, 0.9), "rise", a=30, p=2)
             + mv(hand("self-soothing", 500, 900, 110, "hand purple", -3), "stamp", d=1.6)),
    dict(bg=P["yellow"], text="Some scientists even think the vibrations could help their bones heal. The frequency of a purr matches the one used in some bone therapies.",
         svg=mv(bone(500, 420, 1.4, -10), "pulse", a=0.05, p=0.3) + purr_waves(500, 420, 1.3, "#f08a00")
             + mv(hand("25-50 Hz", 500, 700, 120, "hand orange", -3), "stamp", d=1.6) + mv(hand("healing purr?", 500, 900, 100, "hand purple", -3), "appear", d=3.2)),
    dict(bg=P["peach"], text="And then there's the sneaky purr. When cats want food, they hide a little cry inside the purr. It sounds a bit like a crying baby, so we can't ignore it.",
         svg=mv(cat(330, 520, 1.0, "#f3a95e"), "wiggle", a=4, p=0.6) + mv(g(0, 0, 1, '<ellipse class="ln" cx="720" cy="620" rx="130" ry="40" style="fill:#fff"/>'), "bob", a=4, p=1.4)
             + mv(hand("feed me", 720, 420, 100, "hand red", 6), "stamp", d=1.6) + mv(hand("sneaky purr", 500, 900, 110, "hand purple", -3), "appear", d=3.4)),
    dict(bg=P["mint"], text="Fun fact: cheetahs can purr. But lions and tigers can't purr like your cat. They roar instead.",
         svg=mv(cat(280, 480, 0.8, "#e8c45a"), "pulse", a=0.02, p=0.1) + mv(hand("purr ✓", 280, 760, 90, "hand green", -4), "appear", d=0.8)
             + mv(big_cat(720, 480, 0.8), "shake", a=6, p=0.3, d=1.8) + mv(hand("ROAR!", 720, 760, 110, "hand red", 4), "stamp", d=2.4)),
    dict(bg=P["pink"], text="So when your cat purrs on your lap, it might be happy, calming down, or just very politely asking for dinner.",
         svg=mv(cat(500, 470, 1.3, "#f3a95e"), "pulse", a=0.02, p=0.1) + purr_waves(500, 420, 1.3)
             + mv(hand("happy?", 200, 220, 80, "hand red", -8), "appear", d=1.0) + mv(hand("calm?", 800, 220, 80, "hand blue", 8), "appear", d=2.0)
             + mv(hand("hungry!", 500, 900, 120, "hand orange", -3), "stamp", d=3.4)),
]
