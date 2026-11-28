"""Яичная тортилья из клипов Kling: быстрые склейки, без голоса. (Пока нет клипов «вылить яйца» и «сложить пополам».)"""
C = "originals/tortilla/"
TITLE = [("viral 5 minute", 66, 200, 0.15, 9), ("EGG TORTILLA WRAP", 92, 290, 0.3, 9)]
CUTS = [
    dict(src=C + "clip1.mp4", a=1.0, b=3.8, speed=1.0, title=TITLE),                      # крючок: тянущийся сыр
    dict(src=C + "clip2.mp4", a=0.0, b=6.5, speed=1.15, sizzle=True, cap="eggs + tortilla on top"),
    dict(src=C + "clip3.mp4", a=0.0, b=7.0, speed=1.15, sizzle=True, cap="flip it"),
    dict(src=C + "clip4.mp4", a=0.0, b=10.0, speed=1.25, sizzle=True, cap="cheese, ham, tomato, herbs"),
    dict(src=C + "clip1.mp4", a=0.0, b=5.0, speed=0.85, cap="so good & so fast"),
]
