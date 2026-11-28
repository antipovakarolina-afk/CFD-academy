"""Рисованный рецепт для TikTok (>60 c): яичная тортилья-«конверт» на завтрак. Без вопроса зрителям.
2 яйца ≈ 12 г белка (по ~6 г в яйце)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 0.96
MOTION_FPS = 12
P = PASTEL
WARM = "#fff1dc"

ING = [("eggs", lambda x, y: egg(x, y, 1.1)), ("tortilla", lambda x, y: tortilla(x, y, 0.5)), ("cheese", lambda x, y: cheese_pile(x, y, 1.1)),
       ("ham", lambda x, y: ham(x, y, 1.1)), ("tomato", lambda x, y: tomato_slice(x, y, 1.4)), ("herbs", lambda x, y: herbs(x, y, 1.2))]

SCENES = [
    dict(bg=WARM, text="This is my favorite five minute breakfast. Just eggs and a tortilla. And it's so good.",
         svg=mv(pan(470, 520, 1.0, folded(470, 540, 0.9)), "bounce", a=20, p=0.8) + steam(400, 300)
             + mv(clock12(830, 220, 0.8), "wiggle", a=8, p=0.5) + mv(hand("5 min breakfast", 500, 930, 120, "hand orange", -3), "stamp", d=0.8)),
    dict(bg=P["yellow"], text="You'll need two eggs, a tortilla wrap, some cheese, ham, tomato, and fresh herbs.",
         svg="".join(mv(fn(230 + (k % 2) * 540, 230 + (k // 2) * 270), "appear", d=round(0.4 + k * 0.6, 1))
                     + mv(hand(name, 230 + (k % 2) * 540, 385 + (k // 2) * 270, 80, "hand", 0), "appear", d=round(0.6 + k * 0.6, 1))
                     for k, (name, fn) in enumerate(ING))),
    dict(bg=P["peach"], text="Step one. Crack the eggs into a bowl and beat them well.",
         svg=hand("1", 140, 180, 160, "hand orange") + mv(egg(700, 260, 0.9, cracked=True), "flyin", x=200, y=-300, a=40, d=0.2)
             + bowl(500, 640, 1.2) + mv(whisk(500, 560, 1.0, 15), "wiggle", a=25, p=0.25) + mv(hand("whisk!", 500, 950, 110, "hand red", -3), "appear", d=1.2)),
    dict(bg=P["blue"], text="Step two. Pour them into a hot, oiled frying pan.",
         svg=hand("2", 140, 180, 160, "hand orange") + pan(460, 560, 1.0) + mv(egg_layer(460, 560, 225), "grow", d=0.6)
             + mv(bowl(760, 230, 0.55), "wiggle", a=-12, p=0.6) + mv(hand("sizzle", 780, 900, 100, "hand red", 6), "shake", a=4, p=0.3, d=1.0)),
    dict(bg=P["mint"], text="Step three. While the eggs are still a little runny, place the tortilla right on top.",
         svg=hand("3", 140, 180, 160, "hand orange") + pan(460, 560, 1.0, egg_layer(460, 560, 225)) + mv(tortilla(460, 560, 1.0), "flyin", x=300, y=-600, a=-30, d=0.6)
             + mv(hand("press gently", 500, 930, 100, "hand green", -3), "appear", d=1.6)),
    dict(bg=P["lilac"], text="After a couple of minutes, flip it over, so the egg side faces up.",
         svg=hand("4", 140, 180, 160, "hand orange") + pan(460, 600, 1.0) + mv(mv(egg_layer(460, 600, 210), "flyin", x=0, y=-400, a=360, d=0.4), "bounce", a=12, p=0.6, d=1.2)
             + mv(hand("FLIP!", 500, 200, 150, "hand purple", -6), "stamp", d=0.3) + mv(clock12(830, 260, 0.6), "spin", p=2)),
    dict(bg=P["yellow"], text="Step five. Add cheese, ham, tomatoes and herbs. Whatever you like, on one half.",
         svg=hand("5", 140, 180, 160, "hand orange") + pan(460, 600, 1.0, egg_layer(460, 600, 210))
             + mv(cheese_pile(380, 600, 1.0), "flyin", x=0, y=-500, a=0, d=0.5) + mv(ham(400, 560, 0.9, 10), "flyin", x=-200, y=-500, a=-40, d=1.2)
             + "".join(mv(tomato_slice(340 + k * 80, 650 - k * 30, 0.7), "flyin", x=200, y=-600, a=90, d=round(1.8 + k * 0.3, 1)) for k in range(3))
             + mv(herbs(390, 600, 1.0), "flyin", x=0, y=-500, a=0, d=2.9)),
    dict(bg=P["peach"], text="Fold it in half, and cook a little longer, so the cheese melts inside.",
         svg=hand("6", 140, 180, 160, "hand orange") + pan(460, 600, 1.0) + mv(folded(460, 620, 1.0), "flyin", x=0, y=-120, a=-180, d=0.4)
             + steam(400, 380) + mv(hand("melt...", 760, 900, 110, "hand orange", 5), "pulse", a=0.08, p=0.6)),
    dict(bg=P["pink"], text="Pro tip. Keep the heat on medium, so the egg cooks through, and the tortilla gets golden and crispy, not burnt.",
         svg=mv(hand("pro tip", 500, 180, 140, "hand red", -5), "stamp", d=0.3) + pan(460, 560, 0.9, folded(460, 580, 0.85))
             + "".join(mv(f'<path class="ln" style="fill:#ff9f1c" d="M{340 + k * 90} 900 q-30 -50 0 -110 q10 40 30 50 q10 -40 30 -60 q30 70 0 120z"/>', "pulse", a=0.15, p=0.3 + k * 0.05) for k in range(3))
             + mv(hand("medium heat", 500, 1010, 100, "hand orange", 3), "appear", d=1.5)),
    dict(bg=WARM, text="Then slice it, and look at that melted cheese. Crispy outside, soft and cheesy inside.",
         svg=plate(500, 700, 1.1) + mv(folded(400, 640, 0.75, cut=True), "flyin", x=-300, y=0, a=-10, d=0.3) + mv(folded(620, 610, 0.75, cut=True), "flyin", x=300, y=0, a=10, d=0.6)
             + mv(hand("cheesy!", 500, 250, 150, "hand red", -5), "stamp", d=1.4) + star(170, 300, 1.0) + mv(star(840, 360, 0.8, "#ff8fb1"), "spin", p=2)),
    dict(bg=P["mint"], text="It's quick, filling, and packed with protein. Two eggs give you about twelve grams. Swap the filling for spinach, mushrooms, or avocado.",
         svg=mv(hand("~12 g protein", 500, 230, 120, "hand green", -3), "stamp", d=0.6) + mv(egg(250, 470, 0.8), "bounce", a=20, p=0.6) + mv(egg(400, 470, 0.8), "bounce", a=20, p=0.6, d=0.3)
             + mv(hand("swap it:", 650, 470, 90, "hand", 0), "appear", d=2.4)
             + mv(hand("spinach", 260, 760, 85, "hand green", -4), "appear", d=3.4) + mv(hand("mushrooms", 520, 840, 85, "hand orange", 3), "appear", d=3.9)
             + mv(hand("avocado", 790, 760, 85, "hand green", -3), "appear", d=4.4)),
    dict(bg=WARM, text="Fast, filling, and so good. Try it tomorrow morning!",
         svg=plate(500, 720, 1.1) + mv(folded(500, 650, 0.9, cut=True), "bounce", a=18, p=0.7) + steam(430, 450)
             + mv(heart(200, 300, 0.55), "bob", a=14, p=0.6) + mv(heart(820, 280, 0.5, "#ff8fb1"), "bob", a=14, p=0.7)
             + mv(hand("try it tomorrow!", 500, 220, 120, "hand orange", -4), "stamp", d=1.0)),
]
