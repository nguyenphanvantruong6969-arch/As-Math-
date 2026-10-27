"""Hand-worked expectations for the figures in Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md.

Forces use F = ma with g = 10: 50 kg block, 650 kg lift, 800 kg and 1000 kg cars. Each arrow is listed as
(x0, y0, x1, y1) in the figure's data coordinates, its length equal to the force on the stated scale
(100 N per unit for the block, 10 N per unit for the book, 1000 N per unit for the lift). Used by scripts/check_figures.py.
"""
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"

EXPECT = {
    # 400 N right, 150 N left, weight 500 N down, reaction 500 N up (scale 100 N per unit); resultant 400 - 150 = 250 N
    "fig-m2-resultant": [
        {"curves": [], "points": {}, "arrows": [(1, 0, 5, 0), (-1, 0, -2.5, 0), (0, -0.6, 0, -5.6), (0, 0.6, 0, 5.6)]},
        {"curves": [], "points": {}, "arrows": [(0, 1.5, 4, 1.5), (0, 0.3, -1.5, 0.3), (0, -1.2, 2.5, -1.2)]},
    ],
    # book: weight and reaction (equal); partners: book on table (down, on the table), book on Earth (up, on the Earth)
    "fig-m2-third-law": [
        {"curves": [], "points": {}, "arrows": [(0, -0.5, 0, -3.5), (0, 0.5, 0, 3.5)]},
        {"curves": [], "points": {}, "arrows": [(-1.3, 0.5, -1.3, 3.5), (1.3, -0.5, 1.3, -3.5)]},
    ],
    # 650 kg, up positive: T - 6500 = 650a: a = 1.8 -> 7670, a = -1.8 -> 5330, a = 0 -> 6500 (1000 N per unit)
    "fig-m2-lift": [
        {"curves": [], "points": {}, "arrows": [(0, 1, 0, 8.67), (0, -1, 0, -7.5)]},
        {"curves": [], "points": {}, "arrows": [(0, 1, 0, 6.33), (0, -1, 0, -7.5)]},
        {"curves": [], "points": {}, "arrows": [(0, 1, 0, 7.5), (0, -1, 0, -7.5)]},
    ],
    # 800 kg, resistance 600 N: 0 -> 10 in 5 s (a = 2); cruise to t = 15; 10 -> 0 in 4 s (a = -2.5)
    "fig-m2-vt-forces": [{"curves": [LN(2, 0), LN(0, 10), LN(-2.5, 47.5)],
        "points": {"p5": (5, 10, [LN(2, 0), LN(0, 10)]), "p15": (15, 10, [LN(0, 10), LN(-2.5, 47.5)]), "p19": (19, 0, [LN(-2.5, 47.5)])}}],
    # v^2 = u^2 + 2as: 0 = 400 + 80a, a = -5; t = 20/5 = 4 s; area = 40 m
    "fig-m2-stopping": [{"curves": [LN(-5, 20)],
        "points": {"u": (0, 20, [LN(-5, 20)]), "mid": (2, 10, [LN(-5, 20)]), "stop": (4, 0, [LN(-5, 20)])}, "shades": [(0, 4)]}],
    # h = 10 + 5t - 5t^2: top at t = 0.5 (11.25 m); h = 0 when t^2 - t - 2 = 0, t = 2
    "fig-m2-cut": [{"curves": [P(-5, 5, 10)],
        "points": {"cut": (0, 10, [P(-5, 5, 10)]), "top": (0.5, 11.25, [P(-5, 5, 10)]), "ground": (2, 0, [P(-5, 5, 10)])}}],
    # 60 - R = 1.5m, 90 - R = 3m: m = 20, R = 30; F = 20a + 30
    "fig-m2-recover": [{"curves": [LN(20, 30)],
        "points": {"intercept": (0, 30, [LN(20, 30)]), "run1": (1.5, 60, [LN(20, 30)]), "run2": (3, 90, [LN(20, 30)])}}],
    "fig-m2-weight-mass": [{"curves": [LN(10, 0), LN(1.6, 0)],
        "points": {"e5": (5, 50, [LN(10, 0)]), "e10": (10, 100, [LN(10, 0)]), "m5": (5, 8, [LN(1.6, 0)]), "m10": (10, 16, [LN(1.6, 0)])}}],
}
