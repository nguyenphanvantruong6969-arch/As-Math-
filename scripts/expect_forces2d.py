"""Hand-worked expectations for the figures in Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md.

Every force is an arrow (x0, y0, x1, y1) whose length is the force on the stated scale; the numbers use 3-4-5 and
30-60-90 triangles so each value was worked on paper:
50 N at tan = 3/4 -> 40 and 30; 30 N perp 40 N -> 50 N; 3 N and 5 N at 60 deg -> R^2 = 9 + 25 + 15 = 49;
60 N weight on strings at 30 and 60 deg -> T1 = 30, T2 = 30 sqrt 3; 50 N pull at tan = 3/4 -> R = 100 - 30 = 70 (push 130);
slope sin 0.6, cos 0.8, W = 100: T = 60, R = 80; horizontal push P = W tan = 75, R = 125. Used by scripts/check_figures.py.
"""
from math import atan2, sqrt

S3 = sqrt(3)
LN = lambda m, c: f"line:{m:g},{c:g}"
CI = lambda h, k, r2: f"circ:{h:g},{k:g},{r2:g}"
SL = LN(0.75, 0)

EXPECT = {
    "fig-m3-resolve": [{"curves": [CI(0, 0, 0.64)], "points": {"O": (0, 0, [])},
        "arrows": [(0, 0, 4, 3), (0, 0, 4, 0), (4, 0, 4, 3)]}],
    "fig-m3-resultant": [
        {"curves": [], "points": {}, "arrows": [(0, 0, 3, 0), (0, 0, 0, 4), (0, 0, 3, 4)]},
        {"curves": [], "points": {}, "arrows": [(0, 0, 3, 0), (0, 0, 2.5, 5 * S3 / 2), (0, 0, 5.5, 5 * S3 / 2)]},
    ],
    # scale 10 N per unit: W 6 down; T1 3 units at 150 deg; T2 3 sqrt3 units at 60 deg; triangle W + T2 + T1 = 0
    "fig-m3-suspended": [
        {"curves": [], "points": {"knot": (0, 0, [])},
         "arrows": [(0, 0, 0, -6), (0, 0, -1.5 * S3, 1.5), (0, 0, 1.5 * S3, 4.5)]},
        {"curves": [], "points": {}, "arrows": [(0, 0, 0, -6), (0, -6, 1.5 * S3, -1.5), (1.5 * S3, -1.5, 0, 0)]},
    ],
    "fig-m3-angled-pull": [
        {"curves": [], "points": {}, "arrows": [(1, 0, 5, 3), (0, 0.5, 0, 7.5), (0, -0.5, 0, -10.5)]},
        {"curves": [], "points": {}, "arrows": [(-5, 3.5, -1, 0.5), (0, 0.5, 0, 13.5), (0, -0.5, 0, -10.5)]},
    ],
    # slope y = 0.75 x; block at (5, 3.75); 20 N per unit: W 5 down, R 4 along (-0.6, 0.8), T 3 along (0.8, 0.6)
    "fig-m3-incline-eq": [{"curves": [SL], "points": {"block": (5, 3.75, [SL])},
        "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 2.6, 6.95), (5, 3.75, 7.4, 5.55)]}],
    # components: 3 units (60 N) down the slope (-0.8, -0.6) and 4 units (80 N) into the slope (0.6, -0.8)
    "fig-m3-incline-motion": [{"curves": [SL], "points": {"block": (5, 3.75, [SL])},
        "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 2.6, 1.95), (5, 3.75, 7.4, 0.55), (5, 3.75, 2.6, 6.95)]}],
    # P = 100 x 3/4 = 75 N (3.75 units), R = 125 N (6.25 units along (-0.6, 0.8))
    "fig-m3-horizontal-push": [
        {"curves": [SL], "points": {"block": (5, 3.75, [SL])},
         "arrows": [(5, 3.75, 5, -1.25), (5, 3.75, 8.75, 3.75), (5, 3.75, 1.25, 8.75)]},
        {"curves": [], "points": {}, "arrows": [(0, 0, 0, -5), (0, -5, 3.75, -5), (3.75, -5, 0, 0)]},
    ],
}
