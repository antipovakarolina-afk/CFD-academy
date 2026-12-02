"""Рисованный стиль, для монетизации (>60 c). Почему от холодного «замерзает мозг».

Факты:
- Научное название: sphenopalatine ganglioneuralgia (боль ганглия крылонёбной ямки).
- Холод касается нёба → сосуды резко сужаются, затем быстро расширяются; Serrador et al. (2012, презентация на
  Experimental Biology): при brain freeze резко растёт кровоток в передней мозговой артерии, когда он падает — боль уходит.
- Сигнал идёт по тройничному нерву; боль «отражённая» — чувствуется во лбу, хотя причина во рту.
- Сам мозг не имеет болевых рецепторов.
- Обычно проходит за 20–30 секунд (до минуты–двух).
- Советы: прижать язык к нёбу, глоток тёплой воды, есть медленнее, держать холодное ближе к передним зубам.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.08
MOTION_FPS = 12
P = PASTEL


def head_side(x, y, s=1.0):
    """голова в профиль: лоб, нёбо, сосуды"""
    return g(x, y, s, '<path class="ln" style="fill:#ffd9a8" d="M-150 -40 q0 -200 180 -200 q170 0 170 170 q0 60 -20 90 l40 60 q5 12 -10 15 l-30 5 '
                      'q5 40 -15 60 q-40 15 -70 10 v80 h-180 v-120 q-65 -60 -65 -170z"/>'
                      '<path class="ln" style="stroke:#e63946;stroke-width:6" d="M60 70 q-60 -20 -110 0"/>'
                      '<circle cx="110" cy="-30" r="10" style="fill:#111"/>')


SCENES = [
    dict(bg=P["pink"], text="What did I google today? Why do you get brain freeze when you eat ice cream too fast? And how do you stop it in seconds?",
         svg=intro_search("why do i get brain freeze?", "#ffd0e0")),
    dict(bg=P["blue"], text="Brain freeze has a scientific name. Sphenopalatine ganglioneuralgia. Yeah, let's just keep calling it brain freeze.",
         svg=mv(ice_cream(500, 430, 1.4), "wiggle", a=6, p=1.0)
             + mv(hand("sphenopalatine", 500, 790, 80, "hand purple", -3), "appear", d=1.0) + mv(hand("ganglioneuralgia", 500, 880, 80, "hand purple", -3), "appear", d=1.6)
             + mv(hand("brain freeze!", 500, 150, 110, "hand red", -4), "stamp", d=3.4)),
    dict(bg=P["mint"], text="It starts in your mouth. Something icy touches the roof of your mouth, and the blood vessels there suddenly shrink from the cold.",
         svg=mv(head_side(480, 500, 1.4), "bob", a=6, p=1.6) + mv(ice(760, 600, 0.8), "shake", a=6, p=0.4)
             + mv(hand("roof of mouth", 500, 900, 100, "hand blue", -3), "appear", d=1.6) + mv(snow(10, 2, "#9cc9f5", (500, 520, 800, 700)), "fall", a=20, p=1.2)),
    dict(bg=P["peach"], text="Then they quickly open wide again, and blood rushes back toward your brain. That sudden rush is what hurts.",
         svg=mv(head_side(480, 500, 1.4), "shake", a=4, p=0.3)
             + "".join(mv(f'<path class="ln" style="stroke:#e63946;stroke-width:12" d="M{440 + k * 40} 640 q-10 -120 0 -230"/>', "rise", a=40, p=0.8, d=round(1.0 + k * 0.3, 1)) for k in range(3))
             + mv(hand("WHOOSH", 500, 140, 130, "hand red", -4), "stamp", d=1.6) + mv(hand("blood rush", 500, 920, 100, "hand purple", -3), "appear", d=2.8)),
    dict(bg=P["yellow"], text="And here's the weird part. Your brain itself can't feel pain. A nerve in your face sends the signal, and your brain thinks it's coming from your forehead.",
         svg=mv(brain_face(500, 420, 1.1, "calm"), "bob", a=8, p=1.6) + mv(hand("no pain sensors", 500, 160, 90, "hand purple", -3), "appear", d=0.8)
             + mv(signal(500, 700, 1.0), "pulse", a=0.1, p=0.5, d=1.8) + mv(hand("wrong address!", 500, 920, 110, "hand red", -3), "stamp", d=3.6)),
    dict(bg=P["blue"], text="That's why it feels like a sharp headache right behind your eyes, even though the cold was in your mouth.",
         svg=mv(rface(500, 450, 1.6, "ouch"), "shake", a=10, p=0.25)
             + mv(g(0, 0, 1, '<path class="ln" style="stroke:#e63946;stroke-width:10" d="M380 230 l30 40 M500 210 v50 M620 230 l-30 40"/>'), "flash", d=0.6)
             + mv(hand("OUCH!", 500, 860, 140, "hand red", -4), "stamp", d=1.6)),
    dict(bg=P["lilac"], text="The good news? It usually goes away in about twenty to thirty seconds.",
         svg=mv(clock12(500, 460, 1.6), "bob", a=6, p=1.6) + mv(hand("20-30 sec", 500, 830, 130, "hand green", -3), "stamp", d=1.0)),
    dict(bg=P["mint"], text="Want it gone faster? Press your tongue against the roof of your mouth. Your warm tongue heats the spot back up.",
         svg=mv(head_side(480, 500, 1.4), "bob", a=4, p=1.6)
             + mv(g(0, 0, 1, '<path class="ln" style="fill:#ff8fa3" d="M420 610 q60 -60 140 -20 q-60 30 -140 20z"/>'), "pulse", a=0.15, p=0.6, d=1.0)
             + mv(hand("tongue up!", 500, 160, 120, "hand red", -4), "stamp", d=1.6) + mv(hand("warm it up", 500, 920, 100, "hand orange", -3), "appear", d=2.8)),
    dict(bg=P["peach"], text="Or sip some warm water. And next time, slow down. Let the ice cream melt on the front of your tongue first.",
         svg=mv(mug(280, 450, 1.1, "#f08a00", "smile", True), "bob", a=6, p=1.4) + mv(hand("warm sip", 280, 720, 90, "hand orange", -4), "appear", d=1.0)
             + mv(ice_cream(720, 470, 0.9), "wiggle", a=4, p=1.6) + mv(snail(720, 780, 0.6), "move", x=80) + mv(hand("slow down", 720, 950, 90, "hand green", 3), "appear", d=3.0)),
    dict(bg=P["blue"], text="Fun fact: brain freeze might even help us understand headaches and migraines, because the blood flow change looks similar.",
         svg=mv(brain_face(500, 450, 1.1, "smile"), "bob", a=8, p=1.6) + mv(magnifier(720, 330, 0.9), "wiggle", a=6, p=1.0)
             + mv(hand("headache science", 500, 860, 100, "hand purple", -3), "appear", d=2.0)),
    dict(bg=P["pink"], text="I googled all of this while eating ice cream. Too fast. Obviously.",
         svg=mv(ice_cream(500, 450, 1.6), "bounce", a=20, p=0.6) + mv(rface(780, 780, 0.6, "ouch"), "shake", a=6, p=0.3)
             + mv(google_word(500, 150, 110), "pulse", a=0.06, p=1.0) + mv(hand("oops", 300, 820, 110, "hand red", -6), "stamp", d=2.0)),
]
