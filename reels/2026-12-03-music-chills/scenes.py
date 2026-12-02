"""Рисованный стиль, для монетизации (>60 c). Почему от музыки бегут мурашки.

Факты:
- Мурашки от музыки называют «frisson» (по-французски «дрожь»).
- Salimpoor et al., Nature Neuroscience, 2011 (McGill): при «мурашечных» моментах мозг выделяет дофамин; в ожидании
  кульминации активно хвостатое ядро, в сам момент — прилежащее ядро. Та же система награды, что и для еды.
- Мурашки испытывают многие, но не все (оценки разнятся, примерно половина–две трети людей).
- Частые триггеры: неожиданная смена тональности, вступление голоса или солиста, резкий переход от тихого к громкому.
- Сами мурашки — эволюционный остаток: мышцы у волосков поднимали шерсть, чтобы согреться или казаться больше.
- Colver & El-Alayli, Psychology of Music, 2016: чаще испытывают люди с высокой «открытостью опыту».
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL


def notes_float(n=5, y=300, seed=0):
    cols = ["#7b3fe4", "#e63946", "#4fa3f7", "#f08a00", "#5fae5a"]
    return "".join(mv(note(150 + k * 180, y + (k % 2) * 80, 0.8, cols[(k + seed) % 5]), "bob", a=16, p=1.0 + k * 0.15) for k in range(n))


def cat_hair(x, y, s=1.0, puffed=False):
    """кот с шерстью дыбом"""
    spikes = "".join(f'<path class="ln" style="stroke-width:5" d="M{-80 + k * 20} -20 l{(-1) ** k * 6} -30"/>' for k in range(9)) if puffed else ""
    return cat(x, y, s) + g(x, y, s, spikes)


SCENES = [
    dict(bg=P["lilac"], text="What did I google today? Why does music give you chills? You know that moment, when the song hits and your skin tingles.",
         svg=intro_search("why does music give me chills?", "#ddd0ff")),
    dict(bg=P["yellow"], text="It even has a name. Frisson. It's French for a shiver.",
         svg=notes_float() + mv(hand("frisson", 500, 560, 170, "hand purple", -4), "stamp", d=0.6)
             + mv(hand("= a shiver", 500, 780, 100, "hand red", -2), "appear", d=1.6)),
    dict(bg=P["pink"], text="Scientists scanned people's brains while they listened to their favorite songs. At the chills moment, the brain released dopamine.",
         svg=mv(headphones(500, 420, 1.4), "pulse", a=0.05, p=0.5) + mv(brain_face(500, 470, 0.9, "smile"), "bob", a=8, p=1.0)
             + notes_float(4, 160, 2) + mv(hand("dopamine!", 500, 860, 130, "hand red", -3), "stamp", d=2.6)),
    dict(bg=P["peach"], text="That's the same feel good chemical you get from tasty food. So to your brain, a great song is kind of like dessert.",
         svg=mv(ice_cream(300, 480, 1.0), "wiggle", a=6, p=1.2) + hand("=", 500, 500, 160, "hand purple") + mv(note(720, 480, 1.8, "#7b3fe4"), "bob", a=12, p=0.8)
             + mv(hand("dessert for your ears", 500, 880, 90, "hand orange", -3), "appear", d=2.4)),
    dict(bg=P["blue"], text="And here's the cool part. Dopamine starts flowing even before the big moment. Your brain gets excited because it can feel the drop coming.",
         svg=mv(chart_up(500, 520, 1.1, "#7b3fe4"), "appear", d=0.4) + mv(hand("waiting...", 260, 260, 90, "hand blue", -6), "appear", d=1.2)
             + mv(hand("DROP!", 780, 230, 120, "hand red", 8), "stamp", d=3.2) + mv(hand("anticipation", 500, 900, 100, "hand purple", -3), "appear", d=4.0)),
    dict(bg=P["mint"], text="Chills usually come from surprises. A sudden key change, a voice that comes in out of nowhere, or a jump from quiet to loud.",
         svg=mv(mic(260, 450, 1.0), "bob", a=8, p=1.0) + mv(wave(700, 450, 0.8, "#7b3fe4"), "pulse", a=0.2, p=0.6)
             + mv(hand("key change", 260, 720, 80, "hand purple", -4), "appear", d=0.8) + mv(hand("new voice", 700, 720, 80, "hand blue", 4), "appear", d=1.8)
             + mv(hand("quiet → LOUD", 500, 900, 110, "hand red", -3), "stamp", d=3.2)),
    dict(bg=P["yellow"], text="The goosebumps themselves are a leftover from our furry ancestors. Tiny muscles puff up your hair, like a cat in the cold.",
         svg=mv(arm(470, 330, 1.0, True), "shake", a=3, p=0.2) + mv(cat_hair(500, 700, 0.8, True), "shake", a=4, p=0.3)
             + mv(hand("goosebumps", 500, 150, 110, "hand orange", -4), "stamp", d=1.0)),
    dict(bg=P["lilac"], text="Not everyone gets music chills. Studies suggest people who are curious and love new experiences get them more often.",
         svg="".join(mv(rface(200 + k * 300, 450, 0.75, ["chill", "smile", "wow"][k], *[("#ffd9a8", "#6b4a2b"), ("#c68a5e", "#2b1a10"), ("#f7c9a0", "#e0a030")][k]), "bob", a=8, p=1.2 + k * 0.2) for k in range(3))
             + mv(sparkle(800, 260, 1.2), "spin", p=3, d=1.0) + mv(hand("curious minds", 500, 830, 110, "hand purple", -3), "stamp", d=2.4)),
    dict(bg=P["pink"], text="So if a song gives you shivers, it's not just in your head. Well, it is in your head. It's your brain giving you a reward.",
         svg=mv(brain_face(500, 450, 1.2, "smile"), "pulse", a=0.06, p=0.8) + notes_float(5, 180, 1)
             + mv(hand("brain reward", 500, 860, 120, "hand red", -3), "stamp", d=2.6)),
    dict(bg=P["blue"], text="I googled this because one song gave me chills three times in a row. Now I know why.",
         svg=mv(headphones(500, 430, 1.2), "pulse", a=0.06, p=0.5) + mv(rface(500, 480, 0.8, "chill"), "bob", a=8, p=1.0)
             + mv(google_word(500, 150, 110), "pulse", a=0.06, p=1.0) + mv(hand("x3", 800, 280, 130, "hand red", 8), "stamp", d=1.8)),
]
