"""Hand-worked expectations for the figures in Mechanics-Paper-4/08-Work-and-Energy.md (g = 10).

W = Fd cos(theta): 50 x 6 x 0.8 = 240 J. Force-distance area 20 x 4 + 1/2 x 4 x 20 = 120 J. Slide y = 0.2(x - 5)^2 = 0.2x^2 - 2x + 5:
mgh at the top 2 x 10 x 5 = 100 J, v = 10 at the bottom; heights 3.2 (x = 1). Rough slope sin 0.6 cos 0.8: 4 kg projected at 10: 200 J = 120 + 80,
back with 40 J. Pull 60 N for 5 m: +300, gravity -40 x 3 = -120, friction -16 x 5 = -80, normal 0: net +100.
A 1 kg + B 3 kg connected: 30h = 2v^2, v^2 = 15h. Arrows (x0, y0, x1, y1); shades are the bar x-intervals in drawing order.
Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
SL = LN(0.75, 0)

EXPECT = {
    "fig-m8-work-angle": [{"curves": [], "points": {"start": (0, 0, [])}, "arrows": [(0, 0, 4, 3), (0, 0, 4, 0)]}],
    "fig-m8-force-distance": [{"curves": [LN(0, 20), LN(-5, 40)],
        "points": {"corner": (4, 20, [LN(0, 20), LN(-5, 40)]), "end": (8, 0, [LN(-5, 40)])}, "shades": [(0, 4), (4, 8)]}],
    "fig-m8-slide": [{"curves": [P(0.2, -2, 5)],
        "points": {"release": (0, 5, [P(0.2, -2, 5)]), "mid": (1, 3.2, [P(0.2, -2, 5)]), "bottom": (5, 0, [P(0.2, -2, 5)])}}],
    "fig-m8-energy-bars": [{"curves": [],
        "points": {"top": (1.5, 100, []), "mid-gpe": (4, 40, []), "mid-ke": (5.1, 60, []), "bottom": (7.5, 100, [])},
        "shades": [(1, 2), (3.5, 4.5), (4.6, 5.6), (7, 8)]}],
    "fig-m8-friction-turn": [{"curves": [],
        "points": {"start": (1.5, 200, []), "top": (4, 200, []), "back": (6.5, 200, [])},
        "shades": [(1, 2), (3.5, 4.5), (3.5, 4.5), (6, 7), (6, 7)]}],
    "fig-m8-incline-work": [{"curves": [SL], "points": {"block": (5, 3.75, [SL])},
        "arrows": [(5, 3.75, 9.8, 7.35), (5, 3.75, 3.72, 2.79), (5, 3.75, 5, -0.25), (5, 3.75, 3.08, 6.31)]}],
    "fig-m8-connected": [{"curves": [LN(15, 0)],
        "points": {"given": (0.6, 9, [LN(15, 0)]), "h12": (1.2, 18, [LN(15, 0)]), "h24": (2.4, 36, [LN(15, 0)])}}],
}
