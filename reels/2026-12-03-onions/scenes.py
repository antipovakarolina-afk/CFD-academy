"""Рисованный стиль, для монетизации (>60 c). Почему от лука плачут.

Факты:
- Целый лук не пахнет и не щиплет. При нарезке клетки рвутся, и ферменты смешиваются с серосодержащими веществами.
- Фермент аллииназа превращает их в сульфеновые кислоты; второй фермент — LFS (lachrymatory-factor synthase,
  Imai et al., Nature, 2002) — превращает их в летучий газ syn-propanethial-S-oxide.
- Газ долетает до глаз, раздражает нервные окончания роговицы → слёзные железы выделяют слёзы, чтобы смыть раздражитель.
- Советы: охладить лук (холод замедляет ферменты), острый нож (меньше раздавленных клеток), корень резать в последнюю
  очередь (там больше этих веществ), резать у вытяжки/вентилятора.
- При готовке ферменты разрушаются → варёный лук не щиплет и становится сладким.
- Существуют сорта лука «без слёз», выведенные селекцией (например, Sunions в США, продаются с 2018 г.).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL


def gas(x, y, n=6, color="#c8e6a0"):
    return "".join(mv(f'<circle class="ln" cx="{x + (k % 3 - 1) * 70}" cy="{y}" r="{26 + k % 2 * 10}" style="fill:{color};stroke:#8fbf5a;stroke-width:5;opacity:.85"/>',
                      "rise", a=260, x=(k % 3 - 1) * 30, p=1.8, d=round(k * 0.3, 1)) for k in range(n))


def fridge(x, y, s=1.0):
    return g(x, y, s, '<rect class="ln" x="-110" y="-200" width="220" height="400" rx="20" style="fill:#e8f2ff"/>'
                      '<path class="ln" d="M-110 -40 h220 M80 -150 v60 M80 10 v80"/>')


def fan(x, y, s=1.0):
    blades = "".join(f'<ellipse class="ln" cx="0" cy="-55" rx="28" ry="55" style="fill:#cfe8ff" transform="rotate({k * 120})"/>' for k in range(3))
    return g(x, y, s, blades + '<circle class="ln" cx="0" cy="0" r="18" style="fill:#fff"/>')


SCENES = [
    dict(bg=P["lilac"], text="What did I google today? Why do onions make you cry? And how do you chop them without the tears?",
         svg=intro_search("why do onions make you cry?", "#ddd0ff")),
    dict(bg=P["yellow"], text="A whole onion is totally harmless. No smell, no tears. It's just sitting there, being an onion.",
         svg=mv(onion(500, 500, 1.6), "bob", a=8, p=1.6) + mv(g(0, 0, 1, '<circle cx="460" cy="500" r="9" style="fill:#111"/><circle cx="540" cy="500" r="9" style="fill:#111"/><path class="ln" style="stroke-width:6" d="M480 540 q20 14 40 0"/>'), "bob", a=8, p=1.6)
             + mv(hand("innocent", 500, 900, 120, "hand purple", -3), "stamp", d=1.6)),
    dict(bg=P["mint"], text="But when you cut it, you break open thousands of tiny cells. And inside, a chemical reaction kicks off.",
         svg=mv(onion(380, 560, 1.4, True), "pulse", a=0.04, p=1.0) + mv(knife(720, 420, 1.2, -30), "move", x=-60, y=60, p=0.5)
             + mv(hand("chop!", 500, 160, 130, "hand red", -4), "stamp", d=0.8) + mv(sparkle(380, 560, 1.2), "spin", p=1.5, d=1.6)),
    dict(bg=P["blue"], text="Enzymes mix with sulfur compounds and turn them into a gas. A gas with a very long name. Syn propanethial S oxide.",
         svg=mv(onion(500, 720, 1.1, True), "bob", a=4, p=1.6) + gas(500, 560, 6)
             + mv(hand("syn-propanethial-S-oxide", 500, 180, 66, "hand purple", -3), "appear", d=2.4) + mv(hand("tear gas!", 500, 300, 100, "hand red", 2), "stamp", d=3.6)),
    dict(bg=P["pink"], text="That gas floats up and lands on your eyes. Your eyes feel the sting, and your tear glands start pumping out tears to wash it away.",
         svg=gas(500, 840, 5) + mv(rface(500, 420, 1.6, "cry"), "shake", a=6, p=0.3)
             + mv(hand("sting!", 220, 200, 110, "hand red", -10), "stamp", d=1.4) + mv(hand("wash it out", 780, 760, 80, "hand blue", 6), "appear", d=3.0)),
    dict(bg=P["peach"], text="So it's not sadness. It's your eyes defending themselves.",
         svg=mv(rface(500, 460, 1.4, "cry"), "bob", a=6, p=1.4) + mv(shield(820, 300, 0.8), "pulse", a=0.1, p=0.8)
             + mv(hand("eye defense", 500, 860, 120, "hand purple", -3), "stamp", d=1.6)),
    dict(bg=P["mint"], text="Tip one: chill your onion in the fridge for thirty minutes first. Cold slows down the reaction.",
         svg=mv(fridge(320, 500, 1.2), "bob", a=4, p=1.6) + mv(onion(720, 520, 0.8), "move", x=-300, y=0, d=1.0)
             + mv(hand("30 min", 720, 260, 110, "hand blue", 6), "stamp", d=2.0) + mv(hand("chill it", 500, 900, 110, "hand green", -3), "appear", d=2.6)),
    dict(bg=P["yellow"], text="Tip two: use a really sharp knife. It slices cells cleanly instead of crushing them, so less gas escapes.",
         svg=mv(knife(500, 440, 1.6, 0), "wiggle", a=4, p=0.8) + mv(sparkle(560, 260, 1.3), "spin", p=2, d=0.8)
             + mv(hand("sharp = fewer tears", 500, 880, 100, "hand orange", -3), "stamp", d=2.0)),
    dict(bg=P["blue"], text="Tip three: cut the root end last. That's where most of the tear making stuff is hiding. And chop near a fan to blow the gas away.",
         svg=mv(onion(320, 480, 1.1), "bob", a=6, p=1.6) + mv(g(0, 0, 1, '<circle class="ln" cx="320" cy="640" r="40" style="stroke:#e63946;stroke-width:8"/>'), "pulse", a=0.15, p=0.6, d=1.0)
             + mv(hand("root last", 320, 760, 90, "hand red", -4), "appear", d=1.4)
             + mv(fan(740, 460, 1.4), "spin", p=0.5) + mv(hand("fan on", 740, 760, 90, "hand blue", 4), "appear", d=3.4)),
    dict(bg=P["peach"], text="Fun fact: cooking destroys those enzymes. That's why cooked onions never sting, and taste sweet instead.",
         svg=mv(pan(500, 500, 0.65), "shake", a=4, p=0.3) + steam(430, 330, 3)
             + mv(hand("sweet!", 500, 880, 130, "hand orange", -3), "stamp", d=1.8)),
    dict(bg=P["lilac"], text="I googled this after crying over a salad. Now I chill my onions like a pro.",
         svg=mv(onion(500, 470, 1.4), "bounce", a=16, p=0.8) + mv(ice(780, 300, 0.8), "bob", a=8, p=1.2)
             + mv(google_word(500, 150, 110), "pulse", a=0.06, p=1.0) + mv(hand("no more tears", 500, 880, 110, "hand purple", -3), "stamp", d=1.8)),
]
