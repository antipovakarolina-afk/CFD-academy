"""Реалистичное 3D «как съёмка сверху» (стиль viral recipe): без голоса, быстрые склейки, элегантная надпись,
шипение сковороды + лёгкая музыка. Яичная тортилья."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from reel3d import W, L  # noqa

NO_VOICE = True
PAUSE = 0.0
SIZZLE = True
BPM = 100
TOP = dict(pos=[0, 14.5, 0.001], at=[0, 0, 0], up=[0, 0, -1], fov=32, push=0.07)
HERO = dict(pos=[0, 6.5, 7.5], at=[0, 0.3, 0], fov=34, push=0.08)
SERIF = "Georgia, 'Times New Roman', serif"
BG = "#2d2f33"


def kitchen():
    return [W("stove", 0, 0, 0), W("fryPan", 0, 0, 0)]


SCENES = [
    dict(bg="#3a3330", dur=2.4, text="", cam=HERO,
         objs=[W("board", 0, 0, 0), W("wrapHalf", -0.2, 0.0, -0.3, 1.0, [1], r=(0, 0.25, 0)), W("wrapHalf", 0.4, 0.0, 0.4, 1.0, [-1], r=(0, 0.25, 0)), W("steamPuffs", 0, 0, 0)],
         labels=[L("viral 5 minute", 500, -230, 50, "#ffffff", 0, d=0.2, font=SERIF), L("EGG TORTILLA WRAP", 500, -150, 74, "#ffffff", 0, d=0.35, font=SERIF)]),
    dict(bg=BG, dur=2.0, text="", cam=TOP, objs=kitchen() + [W("eggLayer", 0, 0, 0, 1.0, anim=dict(kind="grow", t0=0.0, dur=1.4))], labels=[]),
    dict(bg=BG, dur=1.8, text="", cam=TOP, objs=kitchen() + [W("eggLayer", 0, 0, 0), W("wrap", 0, 0.02, 0, 1.0, ["tortilla"], anim=dict(kind="drop", t0=0.1, dur=0.6, h=4, spin=0.6))], labels=[]),
    dict(bg=BG, dur=1.8, text="", cam=TOP, objs=kitchen() + [W("wrap", 0, 0, 0, 1.0, ["tortilla"], anim=dict(kind="flip", t0=0.4, dur=0.7, h=2.5))], labels=[]),
    dict(bg=BG, dur=1.6, text="", cam=TOP, objs=kitchen() + [W("eggSideUp", 0, 0, 0), W("cheese", 0, 0, 0, 1.0, anim=dict(kind="drop", t0=0.1, dur=0.5, h=3, spin=0))], labels=[]),
    dict(bg=BG, dur=1.8, text="", cam=TOP, objs=kitchen() + [W("eggSideUp", 0, 0, 0), W("cheese", 0, 0, 0), W("hamSlices", 0, 0, 0, 1.0, anim=dict(kind="drop", t0=0.1, dur=0.45, h=3, spin=0.2)),
                                                            W("tomatoes", 0, 0, 0, 1.0, anim=dict(kind="drop", t0=0.7, dur=0.45, h=3, spin=0.2))], labels=[]),
    dict(bg=BG, dur=1.3, text="", cam=TOP, objs=kitchen() + [W("eggSideUp", 0, 0, 0), W("cheese", 0, 0, 0), W("hamSlices", 0, 0, 0), W("tomatoes", 0, 0, 0),
                                                            W("herbBits", 0, 0, 0, 1.0, anim=dict(kind="drop", t0=0.1, dur=0.4, h=2, spin=0))], labels=[]),
    dict(bg=BG, dur=1.8, text="", cam=TOP, objs=kitchen() + [W("foldWrap", 0, 0, 0, 1.0, anim=dict(kind="fold", t0=0.3, dur=0.9))], labels=[]),
    dict(bg=BG, dur=1.6, text="", cam=TOP, objs=kitchen() + [W("folded", 0, 0, 0), W("steamPuffs", 0, 0, 0)], labels=[]),
    dict(bg="#3a3330", dur=2.6, text="", cam=HERO,
         objs=[W("board", 0, 0, 0), W("wrapHalf", 0.0, 0.0, -0.2, 1.0, [1], anim=dict(kind="slide", t0=0.2, dur=1.0, dx=-0.5, dz=-0.4)),
               W("wrapHalf", 0.0, 0.0, 0.2, 1.0, [-1], anim=dict(kind="slide", t0=0.2, dur=1.0, dx=0.5, dz=0.5)), W("steamPuffs", 0, 0, 0)],
         labels=[L("so cheesy", 500, 980, 64, "#ffffff", 0, d=1.0, font=SERIF)]),
]
