"""Hand-worked expectations for the figures in Mechanics-Paper-4/07-Momentum.md.

Signed momenta: 3 x 4 = +12, 2 x (-5) = -10, total +2. Coalescence 4 x 6 = 6v, v = 4 (KE 72 -> 48). Separation 2 x 6 = 2(-3) + 6(3) (KE 36 -> 36).
Wall: 0.5 x 8 = +4 before, 0.5 x (-6) = -3 after, change -7. Meeting: closing speed 5 over 20 m, t = 4, x = 12.
6 kg at 4 m/s on mu = 0.2: F = 12, a = -2, t = 2, s = 4. 6m = (m + 3)v: v = 2 gives m = 1.5; v(3) = 3, v(9) = 4.5.
Velocity arrows are at 0.5 unit per m/s and each arrow is (x0, y0, x1, y1). Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
RAT = lambda a, b, c, d: f"rat:{a:g},{b:g},{c:g},{d:g}"

EXPECT = {
    "fig-m7-signed": [{"curves": [], "points": {}, "arrows": [(-2, 1.2, 0, 1.2), (2, 1.2, -0.5, 1.2), (-5.5, -1.2, -3.5, -1.2)]}],
    "fig-m7-coalesce": [
        {"curves": [], "points": {}, "arrows": [(-4, 1.2, -1, 1.2)]},
        {"curves": [], "points": {}, "arrows": [(1, 1.2, 3, 1.2)]},
    ],
    "fig-m7-separate": [
        {"curves": [], "points": {}, "arrows": [(-4, 1.2, -1, 1.2)]},
        {"curves": [], "points": {}, "arrows": [(-4, 1.2, -5.5, 1.2), (2, 1.2, 3.5, 1.2)]},
    ],
    "fig-m7-ke": [{"curves": [], "points": {"b1": (1.5, 72, []), "a1": (2.7, 48, []), "b2": (5.5, 36, []), "a2": (6.7, 36, [])},
        "shades": [(1, 2), (2.2, 3.2), (5, 6), (6.2, 7.2)]}],
    "fig-m7-wall": [
        {"curves": [], "points": {}, "arrows": [(-5.5, 1.2, -1.5, 1.2)]},
        {"curves": [], "points": {}, "arrows": [(-1.5, 1.2, -4.5, 1.2)]},
    ],
    "fig-m7-meeting": [{"curves": [LN(3, 0), LN(-2, 20), LN(0, 12)],
        "points": {"A0": (0, 0, [LN(3, 0)]), "B0": (0, 20, [LN(-2, 20)]), "meet": (4, 12, [LN(3, 0), LN(-2, 20), LN(0, 12)])}}],
    "fig-m7-stop": [{"curves": [LN(-2, 4)],
        "points": {"start": (0, 4, [LN(-2, 4)]), "mid": (1, 2, [LN(-2, 4)]), "stop": (2, 0, [LN(-2, 4)])}, "shades": [(0, 2)]}],
    "fig-m7-inverse": [{"curves": [RAT(6, 0, 1, 3)],
        "points": {"given": (1.5, 2, [RAT(6, 0, 1, 3)]), "equal": (3, 3, [RAT(6, 0, 1, 3)]), "heavy": (9, 4.5, [RAT(6, 0, 1, 3)])}}],
}
