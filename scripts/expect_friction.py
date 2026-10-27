"""Hand-worked expectations for the figures in Mechanics-Paper-4/04-Friction.md.

Contact: R = 40, F = 30 (C = 50). Horizontal plane R = 100 N, mu = 0.4: limiting F = 40, a = (60 - 40)/10 = 2, released a = -4.
Angled pull cos 0.6 sin 0.8 mu 0.5: 0.6P = 0.5(100 - 0.8P), P = 50, R = 60, F = 30. Slope sin 0.6 cos 0.8, W = 100, R = 80:
at rest F = 60 up; moving up with P = 140, mu = 0.5: F = 40 down; range |60 - P| <= 40 gives 20 <= P <= 100;
projected up at 10 m/s: a = -g(sin + mu cos) = -10, back down a = -g(sin - mu cos) = -2. Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
SL = LN(0.75, 0)

EXPECT = {
    "fig-m4-contact": [{"curves": [], "points": {},
        "arrows": [(0, 0.4, 0, 4.4), (-1, 0, -4, 0), (0, 0.4, -3, 4.4)]}],
    "fig-m4-f-vs-p": [{"curves": [LN(1, 0), LN(0, 40)],
        "points": {"static": (20, 20, [LN(1, 0)]), "limit": (40, 40, [LN(1, 0), LN(0, 40)]), "moving": (60, 40, [LN(0, 40)])}}],
    "fig-m4-largest-pull": [{"curves": [], "points": {},
        "arrows": [(1, 0, 4, 4), (0, 0.5, 0, 6.5), (0, -0.5, 0, -10.5), (-1, 0, -4, 0)]}],
    # scale 20 N per unit: W 5 down, R 4 along (-0.6, 0.8), F 3 along the slope (+-0.8, +-0.6), P 7 along (0.8, 0.6)
    "fig-m4-incline-dir": [
        {"curves": [SL], "points": {"block": (5, 3.75, [SL])},
         "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 2.6, 6.95), (5, 3.75, 7.4, 5.55)]},
        {"curves": [SL], "points": {"block": (5, 3.75, [SL])},
         "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 2.6, 6.95), (5, 3.75, 10.6, 7.95), (5, 3.75, 3.4, 2.55)]},
    ],
    "fig-m4-range": [{"curves": [LN(-1, 60)],
        "points": {"low": (20, 40, [LN(-1, 60)]), "high": (100, -40, [LN(-1, 60)]), "no-friction": (60, 0, [LN(-1, 60)])},
        "segments": [(20, 100)]}],
    # F/R = 0.5 at the cone edge: (R, F) = (4, 2) units, boundary lines y = +-2x
    "fig-m4-cone": [{"curves": [LN(2, 0), LN(-2, 0)], "points": {}, "arrows": [(0, 0, -2, 4), (0, 0, -1, 4), (0, 0, 0, 4)]}],
    "fig-m4-kinetic": [{"curves": [LN(2, 0), LN(-4, 24)],
        "points": {"peak": (4, 8, [LN(2, 0), LN(-4, 24)]), "stop": (6, 0, [LN(-4, 24)])}, "shades": [(0, 4), (4, 6)]}],
    "fig-m4-slides-back": [{"curves": [LN(-10, 10), LN(-2, 2)],
        "points": {"start": (0, 10, [LN(-10, 10)]), "top": (1, 0, [LN(-10, 10), LN(-2, 2)]), "down": (3.5, -5, [LN(-2, 2)])}}],
}
