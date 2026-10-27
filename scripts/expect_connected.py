"""Hand-worked expectations for the figures in Mechanics-Paper-4/05-Connected-Particles.md (g = 10, light strings, smooth pulleys).

Atwood 3 kg / 5 kg: 50 - T = 5a, T - 30 = 3a, a = 2.5, T = 37.5. Table 4 kg + hanging 6 kg: T = 4a, 60 - T = 6a, a = 6, T = 24.
5 kg on a rough table + 3 kg hanging: 30 - F = 8a, a = 2 gives F = 14, mu = 14/50 = 0.28. Tow: 2000 - 400 = 1600a, a = 1, T = 500.
Rod: 20 = 5a, a = 4, thrust 3 x 4 = 12 N. Cut string: 40 - 10 = 8a, a = 3.75, v = 3 after 1.2 m; then a = -2.5.
Slope sin 0.6 (A 5 kg, B 5 kg): 50 - T = 5a, T - 30 = 5a, a = 2, T = 40, R = 40. Arrows (x0, y0, x1, y1) in data coordinates;
curves line:/circ:. Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
CI = lambda h, k, r2: f"circ:{h:g},{k:g},{r2:g}"
SL = LN(0.75, 0)

EXPECT = {
    "fig-m5-atwood": [{"curves": [CI(0, 5, 4)], "points": {},
        "arrows": [(-2, 1.6, -2, 5.35), (-2, 0.4, -2, -2.6), (2, 1.6, 2, 5.35), (2, 0.4, 2, -4.6)]}],
    "fig-m5-table-hanging": [
        {"curves": [], "points": {}, "arrows": [(0.6, 0, 3, 0), (0, 0.5, 0, 4.5), (0, -0.5, 0, -4.5)]},
        {"curves": [], "points": {}, "arrows": [(0, 0.5, 0, 2.9), (0, -0.5, 0, -6.5)]},
    ],
    "fig-m5-recover": [{"curves": [LN(-8, 30)],
        "points": {"rest": (0, 30, [LN(-8, 30)]), "given": (2, 14, [LN(-8, 30)]), "smooth": (3.75, 0, [LN(-8, 30)])}}],
    "fig-m5-tow": [
        {"curves": [], "points": {}, "arrows": [(1, 0, 11, 0), (-1, 0.35, -2.5, 0.35), (-1, -0.35, -3.5, -0.35)]},
        {"curves": [], "points": {}, "arrows": [(1, 0, 3.5, 0), (-1, 0, -1.5, 0)]},
    ],
    "fig-m5-thrust": [{"curves": [], "points": {}, "arrows": [(-7, 0, -3, 0), (-1, 1, -3.4, 1), (1, 1, 3.4, 1)]}],
    "fig-m5-cut": [{"curves": [LN(3.75, 0), LN(-2.5, 5)],
        "points": {"land": (0.8, 3, [LN(3.75, 0), LN(-2.5, 5)]), "stop": (2, 0, [LN(-2.5, 5)])}, "shades": [(0, 0.8), (0.8, 2)]}],
    "fig-m5-pulley-incline": [
        {"curves": [SL], "points": {"A": (5, 3.75, [SL])}, "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 2.6, 6.95), (5, 3.75, 8.2, 6.15)]},
        {"curves": [], "points": {}, "arrows": [(0, 0.5, 0, 4.5), (0, -0.5, 0, -5.5)]},
    ],
}
