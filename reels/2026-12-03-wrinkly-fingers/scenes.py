"""Рисованный стиль, для монетизации (>60 c). Почему пальцы морщинятся в воде.

Факты:
- Долго считали, что кожа просто набухает от воды. Но ещё в 1930-х врачи заметили: при повреждении срединного нерва
  пальцы в воде НЕ морщинятся → процесс управляется нервной системой.
- Нервы сужают сосуды под кожей, объём мякоти уменьшается, кожа собирается в складки. Обычно ~5 минут в тёплой воде.
- Морщинятся только пальцы рук и ног (там больше всего таких сосудов).
- Changizi et al., 2011: узор похож на «канавки», отводящие воду, как протектор шин.
- Kareklas et al., Biology Letters, 2013 (Ньюкасл): с морщинистыми пальцами мокрые шарики перекладывали быстрее;
  с сухими разницы не было. Повторные исследования дали разные результаты — подаём как «one study found».
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.02
MOTION_FPS = 12
P = PASTEL


def bath(x, y, s=1.0):
    return g(x, y, s, '<path class="ln" style="fill:#fff" d="M-300 -40 h600 q0 200 -160 220 h-280 q-160 -20 -160 -220z"/>'
                      '<path style="fill:#9cd1ff" d="M-290 -20 h580 q-10 160 -150 180 h-280 q-140 -20 -150 -180z"/>'
                      '<path class="ln" d="M-220 180 l-20 50 M220 180 l20 50"/>')


def marble(x, y, r=30, color="#4fa3f7"):
    return f'<circle class="ln" cx="{x}" cy="{y}" r="{r}" style="fill:{color}"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{r * .2:.0f}" style="fill:#fff"/>'


SCENES = [
    dict(bg=P["blue"], text="What did I google today? Why do your fingers get wrinkly in the bath? It's not what you think.",
         svg=intro_search("why do fingers wrinkle in water?", "#cfe8ff")),
    dict(bg=P["mint"], text="Most of us thought skin just soaks up water and puffs up, like a sponge. Makes sense, right?",
         svg=mv(bath(500, 600, 1.2), "bob", a=4, p=2) + mv(rface(500, 380, 0.9, "smile"), "bob", a=8, p=1.4)
             + mv(hand("just soggy?", 500, 160, 110, "hand blue", -4), "appear", d=1.6) + mv(qmarks(820, 300), "wiggle", a=8, p=0.8)),
    dict(bg=P["yellow"], text="But doctors noticed something strange. People with a damaged nerve in their hand didn't get wrinkly fingers at all.",
         svg=mv(finger(330, 520, 1.0, True), "bob", a=6, p=1.6) + mv(finger(670, 520, 1.0, False), "bob", a=6, p=1.8)
             + mv(hand("normal", 330, 870, 90, "hand green", -3), "appear", d=1.0) + mv(hand("nerve damage", 670, 870, 80, "hand red", 3), "appear", d=2.2)
             + mv(hand("no wrinkles?!", 500, 150, 110, "hand purple", -4), "stamp", d=3.4)),
    dict(bg=P["pink"], text="So wrinkles aren't an accident. Your nervous system makes them on purpose.",
         svg=mv(brain_face(500, 400, 1.0, "smile"), "bob", a=8, p=1.6) + mv(signal(500, 650, 1.0), "pulse", a=0.1, p=0.5, d=1.0)
             + mv(finger(500, 900, 0.4, True), "appear", d=1.6) + mv(hand("on purpose!", 500, 150, 120, "hand red", -4), "stamp", d=2.4)),
    dict(bg=P["blue"], text="After about five minutes in water, tiny blood vessels under your fingertips tighten. The skin on top folds in, and wrinkles appear.",
         svg=mv(clock12(250, 280, 0.8), "bob", a=6, p=1.6) + mv(hand("5 min", 250, 450, 90, "hand blue", -4), "appear", d=0.6)
             + mv(finger(650, 520, 1.1, True), "pulse", a=0.04, p=1.6, d=2.0)
             + mv(hand("vessels tighten", 500, 900, 100, "hand purple", -3), "appear", d=2.6)),
    dict(bg=P["peach"], text="And it only happens on your fingers and toes. So why would the body bother?",
         svg=mv(finger(300, 520, 0.8, True), "bob", a=6, p=1.4) + mv(g(700, 560, 1, '<path class="ln" style="fill:#ffd9a8" d="M-150 60 q-20 -120 60 -140 q60 -20 120 10 q80 20 110 90 q10 50 -40 60 h-220z"/>'
             + "".join(f'<circle class="ln" cx="{-120 + k * 50}" cy="-90" r="{24 - k * 2}" style="fill:#ffd9a8"/>' for k in range(5))), "bob", a=6, p=1.6)
             + mv(hand("only here", 500, 880, 110, "hand red", -3), "stamp", d=1.4) + mv(qmarks(820, 220), "wiggle", a=8, p=0.8)),
    dict(bg=P["lilac"], text="One idea: wrinkles work like the treads on car tires. The little channels drain water away, so you get a better grip.",
         svg=mv(tire(300, 480, 1.4), "spin", p=4) + hand("=", 500, 500, 160, "hand purple") + mv(finger(720, 500, 0.9, True), "bob", a=6, p=1.4)
             + mv(hand("rain treads", 500, 870, 110, "hand blue", -3), "stamp", d=2.4)),
    dict(bg=P["mint"], text="One study tested it. People moved wet marbles from one box to another, and wrinkly fingers did it faster.",
         svg=mv(g(0, 0, 1, '<rect class="ln" x="120" y="480" width="280" height="200" rx="16" style="fill:#fff"/><rect class="ln" x="600" y="480" width="280" height="200" rx="16" style="fill:#fff"/>'), "appear", d=0.3)
             + "".join(mv(marble(200 + k * 60, 560, 26, ["#4fa3f7", "#e63946", "#ffd23f", "#5fae5a"][k]), "move", x=480, y=0, d=round(1.0 + k * 0.6, 1)) for k in range(4))
             + mv(hand("wrinkly = faster", 500, 880, 110, "hand green", -3), "stamp", d=3.6)),
    dict(bg=P["yellow"], text="It might have helped our ancestors grab food in wet places, or keep their footing on slippery rocks.",
         svg=mv(finger(330, 560, 1.0, True), "bob", a=6, p=1.4) + mv(apple(640, 380, 1.6), "wiggle", a=6, p=0.8)
             + mv(drops(640, 260, 1.2, 6, "#4fa3f7"), "fall", a=60, p=1.0)
             + mv(hand("better grip", 500, 880, 110, "hand orange", -3), "stamp", d=2.0)),
    dict(bg=P["blue"], text="And don't worry, the wrinkles go away by themselves in a few minutes after you get out of the water.",
         svg=mv(finger(330, 520, 0.9, True), "bob", a=6, p=1.4) + hand("→", 500, 540, 140, "hand") + mv(finger(670, 520, 0.9, False), "bob", a=6, p=1.4)
             + mv(hand("bye wrinkles", 500, 880, 110, "hand purple", -3), "appear", d=1.8)),
    dict(bg=P["pink"], text="So next time your fingers look like raisins, remember. Your body just put on rain tires.",
         svg=mv(finger(500, 480, 1.2, True), "bounce", a=16, p=0.8) + mv(tire(800, 280, 0.6), "spin", p=3)
             + mv(hand("rain tires on!", 500, 900, 110, "hand red", -3), "stamp", d=1.6)),
]
