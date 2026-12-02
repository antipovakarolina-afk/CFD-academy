"""Рисованный стиль, для монетизации (>60 c). Почему мы икаем.

Факты:
- Икота — непроизвольное сокращение диафрагмы; через ~35 мс голосовая щель резко закрывается → звук «ик».
- Частые причины: еда второпях, газировка, переедание, волнение, резкая смена температуры.
- Straus et al., BioEssays, 2003: икота может быть «остатком» дыхательного рефлекса предков-амфибий: головастики дышат
  жабрами, закрывая голосовую щель, чтобы вода не попала в лёгкие.
- Икают и младенцы, и плоды в утробе. Исследование UCL (Whitehead et al., 2019): у новорождённых икота запускает волны
  активности в мозге — возможно, помогает учиться управлять дыханием.
- Рекорд Гиннесса: Чарльз Осборн (США) икал 68 лет, 1922–1990.
- Домашние способы (задержать дыхание, глоток холодной воды, ложка сахара) могут работать, «перезагружая» нервы
  (блуждающий и диафрагмальный) — научных доказательств мало. Икота дольше 48 часов — повод к врачу.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL


def body(x, y, s=1.0):
    """туловище с лёгкими и куполом диафрагмы"""
    return g(x, y, s, '<path class="ln" style="fill:#ffe9d9" d="M-180 -260 q180 -60 360 0 v420 q-180 60 -360 0z"/>'
                      '<path class="ln" style="fill:#ff9fb3" d="M-20 -200 q-130 -10 -130 140 q0 90 130 80z M20 -200 q130 -10 130 140 q0 90 -130 80z"/>')


def diaphragm(x, y, s=1.0):
    return g(x, y, s, '<path class="ln" style="stroke:#e63946;stroke-width:14" d="M-170 40 q170 -130 340 0"/>')


SCENES = [
    dict(bg=P["yellow"], text="What did I google today? Why do we hiccup? Turns out, it might be a leftover from when our ancestors lived in water.",
         svg=intro_search("why do we hiccup?", "#ffe9a8")),
    dict(bg=P["pink"], text="A hiccup starts with your diaphragm. That's the dome shaped muscle under your lungs that helps you breathe.",
         svg=mv(body(500, 520, 1.2), "pulse", a=0.03, p=2.0) + mv(diaphragm(500, 600, 1.2), "bob", a=8, p=2.0, d=1.2)
             + mv(hand("diaphragm", 500, 900, 110, "hand red", -3), "stamp", d=2.0) + mv(hand("lungs", 500, 160, 90, "hand purple", 0), "appear", d=0.8)),
    dict(bg=P["blue"], text="Sometimes it suddenly twitches. You gulp in air, and a split second later your vocal cords snap shut. Hic!",
         svg=mv(rface(500, 450, 1.6, "hic"), "shake", a=10, p=0.25)
             + mv(hand("HIC!", 230, 240, 130, "hand red", -12), "stamp", d=1.6) + mv(hand("HIC!", 780, 700, 130, "hand red", 10), "stamp", d=3.0)
             + mv(hand("snap!", 500, 900, 100, "hand purple", -3), "appear", d=2.2)),
    dict(bg=P["peach"], text="Common triggers? Eating too fast, fizzy drinks, eating too much, or even getting excited.",
         svg=mv(soda(220, 450, 0.9), "shake", a=6, p=0.3) + mv(plate(700, 520, 0.6), "bob", a=4, p=1.6) + mv(sneaker(700, 820, 0.6), "bounce", a=14, p=0.5)
             + mv(hand("fizzy", 220, 760, 90, "hand blue", -4), "appear", d=1.0) + mv(hand("too fast", 700, 360, 90, "hand orange", 4), "appear", d=1.6)
             + mv(hand("excited!", 500, 960, 100, "hand red", -3), "appear", d=3.0)),
    dict(bg=P["mint"], text="Now the wild part. Tadpoles breathe with gills. To keep water out of their lungs, they snap their airway shut. Sound familiar?",
         svg=mv(tadpole(320, 450, 1.6), "travel", a=0, x=300, p=3.0) + mv(wave(500, 760, 1.0), "bob", a=6, p=1.4)
             + mv(hand("tadpole", 500, 230, 110, "hand green", -4), "stamp", d=0.8) + mv(hand("snap shut!", 500, 940, 110, "hand purple", -3), "appear", d=3.2)),
    dict(bg=P["blue"], text="Some scientists think hiccups are an old reflex we inherited from our amphibian ancestors, millions of years ago.",
         svg=mv(tadpole(200, 500, 0.9), "bob", a=8, p=1.2) + hand("→", 360, 520, 120, "hand") + mv(rface(560, 470, 0.9, "hic"), "shake", a=6, p=0.3)
             + mv(hand("millions of years", 500, 860, 100, "hand orange", -3), "appear", d=1.8) + mv(qmarks(820, 300), "wiggle", a=8, p=0.8)),
    dict(bg=P["pink"], text="Babies hiccup a lot, even inside the womb. One study found hiccups might help a baby's brain learn how to breathe.",
         svg=mv(rface(500, 450, 1.3, "hic", "#ffe0c4", "#f3c5a0"), "bob", a=10, p=1.0)
             + mv(hand("hic", 250, 250, 90, "hand red", -10), "appear", d=0.8) + mv(hand("hic", 760, 290, 90, "hand red", 10), "appear", d=1.6)
             + mv(brain_face(500, 820, 0.5, "smile"), "pulse", a=0.1, p=0.8, d=2.4) + mv(hand("practice!", 500, 980, 90, "hand purple", -2), "appear", d=3.4)),
    dict(bg=P["yellow"], text="The world record? A man named Charles Osborne hiccupped for sixty eight years. Sixty eight!",
         svg=mv(cal_page(500, 420, 1.3, "YEARS", "68"), "shake", a=6, p=0.4) + mv(hand("hic hic hic", 500, 820, 110, "hand red", -4), "shake", a=6, p=0.3, d=1.6)
             + mv(hand("world record", 500, 150, 100, "hand purple", -3), "stamp", d=0.6)),
    dict(bg=P["mint"], text="Want to stop them? Hold your breath, sip ice cold water, or swallow a spoon of sugar. These may reset the nerves that control your breathing.",
         svg=mv(rface(220, 330, 0.7, "closed"), "pulse", a=0.06, p=1.0) + mv(hand("hold breath", 220, 520, 70, "hand blue", -4), "appear", d=0.8)
             + mv(glass(500, 330, 0.8, "#cfe8ff"), "bob", a=6, p=1.2) + mv(hand("cold water", 500, 520, 70, "hand blue", 2), "appear", d=2.0)
             + mv(g(780, 330, 1, '<ellipse class="ln" cx="0" cy="0" rx="70" ry="45" style="fill:#fff"/><path class="ln" d="M60 0 h140"/>'), "wiggle", a=6, p=1.0)
             + mv(hand("sugar", 780, 520, 70, "hand orange", 4), "appear", d=3.2) + mv(hand("reset!", 500, 860, 130, "hand red", -3), "stamp", d=4.4)),
    dict(bg=P["peach"], text="Most hiccups stop on their own in a few minutes. But if they last more than two days, it's time to see a doctor.",
         svg=mv(clock12(320, 450, 1.3), "bob", a=6, p=1.6) + mv(hand("minutes", 320, 700, 90, "hand green", -3), "appear", d=1.0)
             + mv(hand("48h+", 740, 440, 130, "hand red", 4), "stamp", d=2.6) + mv(hand("see a doctor", 740, 640, 80, "hand purple", 3), "appear", d=3.2)),
    dict(bg=P["blue"], text="So next time you hiccup, just remember. It's your inner tadpole saying hi.",
         svg=mv(tadpole(500, 450, 2.2), "bob", a=14, p=1.2) + mv(hand("hi!", 760, 270, 140, "hand red", 10), "stamp", d=1.2)
             + mv(hand("your inner tadpole", 500, 880, 100, "hand green", -3), "appear", d=2.0)),
]
