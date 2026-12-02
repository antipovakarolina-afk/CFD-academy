"""Рисованный стиль, для монетизации (>60 c). Почему целуются под омелой.

Факты:
- Омела — полупаразит: растёт на ветках деревьев и берёт у них воду и питательные вещества, хотя сама тоже фотосинтезирует.
- Название (англ. mistletoe) от древнеанглийского mistiltan: mistel «помёт» + tan «веточка» — «помёт на веточке»:
  семена разносят птицы с помётом.
- Друиды (по Плинию Старшему) считали омелу на дубе священной; вечнозелёная зимой → символ жизни и плодородия.
- Скандинавская легенда: бога Бальдра убили стрелой из омелы; в поздних пересказах слёзы матери Фригг стали белыми ягодами,
  и она объявила омелу символом любви (это поздняя версия мифа — подаём как «one legend says»).
- Традиция целоваться под омелой популярна в Англии XVIII века, сначала среди слуг; правило: за каждый поцелуй срывали
  одну ягоду, ягоды кончились — поцелуев больше нет.
- Ягоды омелы ядовиты для людей и питомцев.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.02
MOTION_FPS = 12
P = PASTEL


def tree(x, y, s=1.0):
    return g(x, y, s, '<path class="ln" style="fill:#8a5a2b" d="M-35 300 L-25 -40 L25 -40 L35 300z"/>'
                      '<path class="ln" style="stroke:#8a5a2b;stroke-width:24" d="M-15 -30 q-80 -60 -170 -80 M15 -30 q80 -80 170 -90 M0 -30 V-200"/>'
                      '<circle class="ln" cx="-200" cy="-140" r="70" style="fill:#7cc77a"/><circle class="ln" cx="190" cy="-150" r="80" style="fill:#7cc77a"/><circle class="ln" cx="0" cy="-230" r="80" style="fill:#7cc77a"/>')


def arrow(x, y, s=1.0, r=0):
    return g(x, y, s, f'<g transform="rotate({r})"><path class="ln" style="stroke:#8a5a2b;stroke-width:10" d="M-200 0 H160"/>'
                      '<path class="ln" style="fill:#5fae5a" d="M160 -30 L220 0 L160 30z"/>'
                      '<path class="ln" style="stroke:#e63946" d="M-200 0 l-30 -30 M-200 0 l-30 30 M-170 0 l-30 -30 M-170 0 l-30 30"/></g>')


def couple(x, y, s=1.0):
    return (rface(x - 110 * s, y, 0.9 * s, "closed", "#ffd9a8", "#6b4a2b") + rface(x + 110 * s, y, 0.9 * s, "closed", "#c68a5e", "#2b1a10")
            + mv(heart(x, y - 170 * s, 0.6 * s), "rise", a=60, p=1.6))


SCENES = [
    dict(bg=P["mint"], text="What did I google today? Why do we kiss under mistletoe? The story is way weirder than you think.",
         svg=intro_search("why do we kiss under mistletoe?", "#c8f0d8")),
    dict(bg=P["blue"], text="First, mistletoe is a parasite. It grows on tree branches and quietly steals their water and food.",
         svg=mv(tree(500, 560, 1.2), "wiggle", a=2, p=2.0) + mv(mistletoe(640, 560, 0.6), "bob", a=8, p=1.4)
             + mv(hand("parasite!", 500, 180, 130, "hand red", -4), "stamp", d=1.4) + mv(drops(620, 450, 0.8, 5, "#4fa3f7"), "rise", a=40, p=1.2, d=2.4)),
    dict(bg=P["yellow"], text="And the name? It comes from Old English words that mean dung on a twig. Birds eat the berries and spread the seeds in their poop.",
         svg=mv(bird(330, 380, 1.4), "bob", a=12, p=0.8) + mv(g(0, 0, 1, '<circle class="ln" cx="360" cy="560" r="22" style="fill:#fff"/><circle class="ln" cx="400" cy="610" r="16" style="fill:#fff"/>'), "fall", a=80, p=1.2, d=1.6)
             + mv(hand("mistel = dung", 680, 300, 90, "hand orange", 4), "appear", d=1.2) + mv(hand("tan = twig", 680, 420, 90, "hand green", 4), "appear", d=2.2)
             + mv(hand("dung on a twig", 500, 880, 120, "hand red", -3), "stamp", d=3.4)),
    dict(bg=P["lilac"], text="So how did a poop plant become romantic? Thousands of years ago, the Druids saw it stay green all winter, and believed it was sacred. A symbol of life.",
         svg=snow(16, 2, "#c9b8ff", (40, 40, 960, 400)) + mv(mistletoe(500, 560, 1.4), "bob", a=10, p=1.6)
             + mv(sparkle(250, 420, 1.3), "spin", p=3, d=1.5) + mv(sparkle(760, 400, 1.1), "spin", p=-3, d=2.0)
             + mv(hand("sacred", 500, 900, 130, "hand purple", -3), "stamp", d=3.0)),
    dict(bg=P["peach"], text="One Norse legend says a god named Baldur was killed by an arrow made of mistletoe.",
         svg=mv(arrow(500, 450, 1.4, -15), "flyin", d=0.4) + mv(rface(500, 750, 0.8, "o", "#ffe0c4", "#e0a030"), "shake", a=6, p=0.3, d=1.5)
             + mv(hand("Baldur", 500, 190, 120, "hand red", -4), "stamp", d=0.8)),
    dict(bg=P["pink"], text="His mother's tears turned into the white berries. And she declared that mistletoe would be a symbol of love forever.",
         svg=mv(rface(500, 380, 1.2, "cry", "#ffe0c4", "#e0a030"), "bob", a=6, p=1.6)
             + mv(mistletoe(500, 870, 0.8), "appear", d=1.8)
             + mv(heart(220, 700, 0.6), "pulse", a=0.15, p=0.8, d=2.8) + mv(heart(780, 700, 0.6), "pulse", a=0.15, p=0.8, d=3.0)
             + mv(hand("love", 500, 640, 120, "hand red", -3), "stamp", d=3.4)),
    dict(bg=P["yellow"], text="The kissing part really took off in eighteenth century England. If you stood under the mistletoe, you couldn't refuse a kiss.",
         svg=mv(mistletoe(500, 300, 0.9), "wiggle", a=6, p=1.2) + couple(500, 620, 1.0)
             + mv(hand("1700s England", 500, 920, 100, "hand purple", -3), "appear", d=1.6)),
    dict(bg=P["mint"], text="But there was a rule. Every kiss, you picked off one berry. When the berries were gone, no more kisses.",
         svg=mv(mistletoe(500, 400, 1.6), "bob", a=6, p=1.6)
             + "".join(mv(f'<circle class="ln" cx="{250 + k * 120}" cy="760" r="24" style="fill:#fff"/>', "fall", a=60, p=1.0, d=round(1.0 + k * 0.6, 1)) for k in range(5))
             + mv(hand("1 berry = 1 kiss", 500, 900, 110, "hand red", -3), "stamp", d=3.6)),
    dict(bg=P["blue"], text="One important tip: mistletoe berries are poisonous. Keep them away from kids, cats and dogs.",
         svg=mv(mistletoe(500, 380, 1.0), "shake", a=6, p=0.4) + mv(hand("toxic!", 500, 140, 130, "hand red", -4), "stamp", d=0.6)
             + mv(cat(300, 760, 0.6), "bob", a=6, p=1.4) + mv(dog(700, 760, 0.65), "bob", a=6, p=1.6)
             + '<path class="ln" style="stroke:#e63946;stroke-width:14" d="M180 600 L820 960 M820 600 L180 960"/>'),
    dict(bg=P["pink"], text="So the most romantic plant of Christmas is a poisonous parasite, named after poop. Honestly, I love that.",
         svg=mv(mistletoe(500, 380, 1.3), "bob", a=8, p=1.4) + mv(heart(500, 760, 1.0), "pulse", a=0.15, p=0.7)
             + mv(hand("parasite", 230, 600, 70, "hand", -6), "appear", d=1.2) + mv(hand("poison", 500, 560, 70, "hand", 0), "appear", d=1.8)
             + mv(hand("poop", 770, 600, 70, "hand", 6), "appear", d=2.4) + mv(hand("still romantic", 500, 950, 100, "hand red", -3), "stamp", d=3.6)),
]
