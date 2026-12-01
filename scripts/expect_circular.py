"""Hand-worked expectations for the figures in Pure-Mathematics-1/04-Circular-Measure.md.

Coordinates come from r(cos a, sin a) for the stated angles (30/60/90 degree values worked on paper);
function strings: circ:h,k,r2 (centre, squared radius) and poly:. Used by scripts/check_figures.py.
"""
from math import cos, sin, sqrt, tan

CI = lambda h, k, r2: f"circ:{h:g},{k:g},{r2:g}"
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"
S3 = sqrt(3)

EXPECT = {
    # 1 rad: B = 5(cos 1, sin 1)
    "fig-cm-radian": [{"curves": [CI(0, 0, 25), CI(0, 0, 1.44)],
        "points": {"O": (0, 0, []), "A": (5, 0, [CI(0, 0, 25)]), "B": (5 * cos(1), 5 * sin(1), [CI(0, 0, 25)])},
        "shades": [(0, 5)]}],
    # r = 6, 60 degrees: B = (3, 3 sqrt 3); sector spans x from 0 to 6
    "fig-cm-sector": [{"curves": [CI(0, 0, 36)],
        "points": {"O": (0, 0, []), "A": (6, 0, [CI(0, 0, 36)]), "B": (3, 3 * S3, [CI(0, 0, 36)])},
        "shades": [(0, 6)]}],
    # r = 8, 90 degrees: A(8,0), B(0,8), chord y = 8 - x
    "fig-cm-segment": [{"curves": [CI(0, 0, 64), LN(-1, 8)],
        "points": {"O": (0, 0, []), "A": (8, 0, [CI(0, 0, 64), LN(-1, 8)]), "B": (0, 8, [CI(0, 0, 64), LN(-1, 8)])},
        "shades": [(0, 8)]}],
    # r = 6, 120 degrees: half-angle 60, OM = 6 cos 60 = 3, AM = 6 sin 60 = 3 sqrt 3
    "fig-cm-chord-triangle": [{"curves": [CI(0, 0, 36), LN(0, 3)],
        "points": {"O": (0, 0, []), "A": (-3 * S3, 3, [CI(0, 0, 36), LN(0, 3)]), "B": (3 * S3, 3, [CI(0, 0, 36), LN(0, 3)]),
                   "M": (0, 3, [LN(0, 3)])},
        "shades": [(-3 * S3, 3 * S3)]}],
    # R = 9, r = 5, 60 degrees: B = (4.5, 4.5 sqrt 3), D = (2.5, 2.5 sqrt 3)
    "fig-cm-annular": [{"curves": [CI(0, 0, 81), CI(0, 0, 25)],
        "points": {"O": (0, 0, []), "A": (9, 0, [CI(0, 0, 81)]), "B": (4.5, 4.5 * S3, [CI(0, 0, 81)]),
                   "C": (5, 0, [CI(0, 0, 25)]), "D": (2.5, 2.5 * S3, [CI(0, 0, 25)])},
        "shades": [(2.5, 9)]}],
    # equilateral side 8 from A(0,0): C = (4, 4 sqrt 3); arc radius 5 meets AB at (5,0), AC at (2.5, 2.5 sqrt 3)
    "fig-cm-triangle-arc": [{"curves": [CI(0, 0, 25)],
        "points": {"A": (0, 0, []), "B": (8, 0, []), "C": (4, 4 * S3, []),
                   "D": (5, 0, [CI(0, 0, 25)]), "E": (2.5, 2.5 * S3, [CI(0, 0, 25)])},
        "shades": [(2.5, 8)]}],
    # centres (0,0),(6,0), radius 5 meet where x = 3, y = +-4 (3-4-5); lens spans x from 1 to 5
    "fig-cm-two-arcs": [{"curves": [CI(0, 0, 25), CI(6, 0, 25), CI(0, 0, 25), CI(6, 0, 25)],
        "points": {"O1": (0, 0, []), "O2": (6, 0, []), "P": (3, 4, [CI(0, 0, 25), CI(6, 0, 25)]),
                   "Q": (3, -4, [CI(0, 0, 25), CI(6, 0, 25)])},
        "shades": [(1, 5)]}],
    # 2r + r theta = 20 => A = 1/2 r (20 - 2r) = 10 r - r^2; A = 24: r^2 - 10 r + 24 = 0, r = 4, 6; vertex (5, 25)
    "fig-cm-reconstruct": [{"curves": [P(-1, 10, 0)],
        "points": {"r4": (4, 24, [P(-1, 10, 0)]), "r6": (6, 24, [P(-1, 10, 0)]), "peak": (5, 25, [P(-1, 10, 0)])}}],
    # review R1 with P at the origin: Q(-2.5, -h), R(2.5, -h), h = PM = 5 sqrt3/2, arc r^2 = 75/4; X, Y at 240, 300 degrees
    "fig-cm-rev-r1": [{"curves": [CI(0, 0, 18.75)],
        "points": {"P": (0, 0, []), "Q": (-2.5, -2.5 * S3, []), "R": (2.5, -2.5 * S3, []),
                   "M": (0, -2.5 * S3, [CI(0, 0, 18.75)]),
                   "X": (-1.25 * S3, -3.75, [CI(0, 0, 18.75)]), "Y": (1.25 * S3, -3.75, [CI(0, 0, 18.75)])},
        "shades": [(-2.5, 0), (0, 2.5)]}],
    # review R3 drawn at alpha = 0.8: B(4,0), C(4, 4 tan 0.8); arc radius 2: E(2,0), D = 2(cos 0.8, sin 0.8)
    "fig-cm-rev-r3": [{"curves": [CI(0, 0, 4)],
        "points": {"A": (0, 0, []), "B": (4, 0, []), "C": (4, 4 * tan(0.8), []), "E": (2, 0, [CI(0, 0, 4)]),
                   "D": (2 * cos(0.8), 2 * sin(0.8), [CI(0, 0, 4)])},
        "shades": [(2 * cos(0.8), 4)]}],
    # review R5 with theta = pi/3, r = 4: B(2, 2 sqrt3), C(2,0), AC = 2 so D = (2, 2)
    "fig-cm-rev-r5": [{"curves": [CI(0, 0, 16), CI(2, 0, 4)],
        "points": {"O": (0, 0, []), "A": (4, 0, [CI(0, 0, 16), CI(2, 0, 4)]), "B": (2, 2 * S3, [CI(0, 0, 16)]),
                   "C": (2, 0, []), "D": (2, 2, [CI(2, 0, 4)])},
        "shades": [(2, 4)]}],
}
