"""Рисованный стиль, для монетизации (>60 c). Что кофе делает с телом — по минутам.

Факты:
- Кофеин всасывается быстро: эффект начинается ~через 10 минут, пик в крови ~через 45–60 минут.
- Механизм: аденозин копится в мозге за день и вызывает сонливость; кофеин похож на аденозин и занимает его рецепторы.
- Кофеин повышает адреналин: пульс и давление немного растут, улучшаются внимание и время реакции.
- Примерно у 3 из 10 человек кофе вызывает позыв в туалет (Rao et al., 1998, ~29%), иногда уже через несколько минут.
- Период полувыведения кофеина ~5 часов (2–10 ч у разных людей).
- Когда кофеин уходит, накопившийся аденозин даёт «спад».
- Gardiner et al., Sleep Medicine Reviews, 2023: чашку кофе лучше пить не позже ~8,8 ч до сна.
- FDA: до ~400 мг кофеина в день (≈4 чашки) для большинства здоровых взрослых обычно безопасно.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from doodles import *  # noqa

VOICE = "af_heart"
SPEED = 1.06
MOTION_FPS = 12
P = PASTEL
COFFEE = "#8b5a2b"


def ball(x, y, r, color, label=""):
    t = hand(label, x, y + r + 60, 60, "hand", 0) if label else ""
    return (f'<circle class="ln" cx="{x}" cy="{y}" r="{r}" style="fill:{color}"/>'
            f'<circle cx="{x - r * 0.3:.0f}" cy="{y - r * 0.2:.0f}" r="{r * 0.1:.0f}" style="fill:#111"/>'
            f'<circle cx="{x + r * 0.3:.0f}" cy="{y - r * 0.2:.0f}" r="{r * 0.1:.0f}" style="fill:#111"/>' + t)


def receptor(x, y, s=1.0, color="#ff9fb3"):
    return g(x, y, s, f'<path class="ln" style="fill:{color}" d="M-90 -40 v110 h180 v-110 h-40 v50 a50 50 0 0 1 -100 0 v-50 z"/>')


def stamp_time(text, color="hand red"):
    return mv(hand(text, 500, 150, 130, color, -4), "stamp", d=0.2)


def cup(x, y, s=1.0, level=1.0, face="smile"):
    return mug(x, y, s, COFFEE, face, level > 0.5)


SCENES = [
    dict(bg=P["peach"], text="What did I google today? What does coffee actually do to your body? Here it is, minute by minute.",
         svg=intro_search("what does coffee do to your body?", "#ffd9bf")),
    dict(bg=P["yellow"], text="Zero minutes. First sip. The caffeine heads straight into your stomach and starts soaking into your blood.",
         svg=stamp_time("0 min") + mv(cup(500, 520, 2.2), "bob", a=12, p=1.2)
             + mv(drops(500, 830, 1.2, 7, COFFEE), "fall", a=40, p=1.0) + mv(hand("sip...", 800, 380, 100, "hand purple", 8), "appear", d=1.2)),
    dict(bg=P["blue"], text="Here's the trick. All day, a chemical called adenosine builds up in your brain. It makes you feel sleepy.",
         svg=mv(brain_face(500, 470, 1.2, "calm"), "bob", a=8, p=2.0)
             + "".join(mv(ball(230 + k * 135, 800, 38, "#9cc9f5"), "appear", d=round(0.8 + k * 0.35, 2)) for k in range(5))
             + mv(hand("adenosine", 500, 940, 90, "hand blue", -2), "appear", d=1.5) + mv(zzz(780, 250, 1.0), "rise", a=30, p=2)),
    dict(bg=P["mint"], text="Caffeine looks a lot like adenosine. So it sneaks into the same spots in your brain and blocks them. Your brain stops getting the tired signal.",
         svg="".join(receptor(200 + k * 300, 640, 1.0) for k in range(3))
             + "".join(mv(ball(200 + k * 300, 620, 46, COFFEE), "fall", a=0, p=1, d=round(0.6 + k * 0.5, 1)) for k in range(3))
             + mv(ball(160, 300, 40, "#9cc9f5"), "shake", a=8, p=0.3) + mv(ball(840, 300, 40, "#9cc9f5"), "shake", a=8, p=0.35)
             + mv(hand("blocked!", 500, 300, 130, "hand red", -6), "stamp", d=2.4) + mv(hand("caffeine", 500, 900, 90, "hand", 0), "appear", d=1.2)),
    dict(bg=P["pink"], text="Ten minutes. You start to feel it. Your heart beats a little faster, and a small rush of adrenaline wakes you up.",
         svg=stamp_time("10 min") + mv(heart(500, 520, 1.6), "pulse", a=0.22, p=0.35)
             + mv(hand("ba-dum!", 230, 380, 100, "hand red", -10), "appear", d=1.0) + mv(hand("ba-dum!", 780, 700, 100, "hand red", 8), "appear", d=1.8)
             + mv(hand("adrenaline", 500, 900, 100, "hand purple", -2), "appear", d=2.6)),
    dict(bg=P["yellow"], text="And for about three in ten people, coffee also gets things moving down there. Yes, that's why you need the bathroom.",
         svg=mv(toilet(500, 600, 1.1), "shake", a=6, p=0.3) + mv(cup(220, 300, 0.9, 1, "o"), "wiggle", a=6, p=0.8)
             + mv(hand("3 in 10", 560, 230, 130, "hand orange", 6), "stamp", d=1.2) + mv(hand("oops!", 500, 930, 110, "hand red", -3), "appear", d=3.0)),
    dict(bg=P["lilac"], text="Forty five minutes to an hour. Peak caffeine. You're focused, alert, and you react faster. This is your power hour.",
         svg=stamp_time("45-60 min", "hand purple") + mv(brain_face(500, 500, 1.2, "smile"), "pulse", a=0.08, p=0.6)
             + "".join(mv(bulb(500 + dx, 500 + dy, 1.0), "pulse", a=0.15, p=0.5, d=round(0.8 + k * 0.4, 1)) for k, (dx, dy) in enumerate([(-300, -150), (300, -150), (-300, 200), (300, 200)]))
             + mv(hand("power hour!", 500, 900, 120, "hand red", -3), "stamp", d=2.6)),
    dict(bg=P["blue"], text="Five hours later, half of that caffeine is still in your body. So a coffee at four in the afternoon is still with you at bedtime.",
         svg=stamp_time("5 hours", "hand blue") + mv(cup(320, 520, 1.6, 0.4, "think"), "bob", a=6, p=1.8)
             + mv(hand("1/2 still here", 320, 800, 90, "hand red", -4), "appear", d=1.5)
             + mv(bed(760, 600, 0.8), "bob", a=4, p=2) + mv(moon(820, 330, 60), "bob", a=8, p=2) + mv(tired_eye(760, 820, 0.8, 1.0), "pulse", a=0.06, p=0.8)),
    dict(bg=P["peach"], text="And when it finally wears off, all that adenosine that was waiting comes rushing in. That's the coffee crash.",
         svg="".join(mv(ball(200 + (k % 5) * 150, 250 + (k // 5) * 120, 36, "#9cc9f5"), "fall", a=0, p=1, d=round(0.4 + k * 0.12, 2)) for k in range(10))
             + mv(brain_face(500, 700, 1.0, "scared"), "shake", a=6, p=0.3) + mv(hand("CRASH", 500, 950, 140, "hand red", -5), "stamp", d=2.2)),
    dict(bg=P["mint"], text="So, a few tips. Most healthy adults can have up to about four cups a day. And try to have your last coffee around eight hours before bed.",
         svg="".join(mv(cup(200 + k * 200, 330, 0.75), "appear", d=round(0.4 + k * 0.4, 1)) for k in range(4))
             + mv(hand("up to 4 a day", 500, 520, 100, "hand green", -3), "appear", d=2.0)
             + mv(clock12(320, 780, 0.9), "bob", a=6, p=1.6) + mv(hand("8 hours", 620, 770, 100, "hand purple", 4), "appear", d=4.2)
             + mv(bed(820, 880, 0.45), "bob", a=4, p=2)),
    dict(bg=P["yellow"], text="I googled all of this with a coffee in my hand. So, yeah. Power hour starts now.",
         svg=mv(cup(500, 480, 2.0, 1, "smile"), "bounce", a=20, p=0.7) + mv(google_word(500, 180, 120), "pulse", a=0.06, p=1.0)
             + mv(sparkle(230, 330, 1.2), "spin", p=3) + mv(sparkle(780, 330, 1.0), "spin", p=-3)
             + mv(hand("power hour!", 500, 880, 120, "hand red", -3), "stamp", d=2.0)),
]
