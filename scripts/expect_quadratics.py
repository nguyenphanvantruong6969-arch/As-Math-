"""Hand-worked expectations for the figures in Pure-Mathematics-1/01-Quadratics.md.

Every number below was worked on paper from the equation, not read off the
drawing script: roots from the quadratic formula or by factorising, vertices
from the completed square, intersections by equating the two equations.
Used by scripts/check_figures.py.
"""
from math import sqrt

SQ = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)   # polynomial, highest power first
LN = lambda m, c: f"line:{m:g},{c:g}"

# 2x^2 - 12x + 7: formula gives x = (12 +- sqrt(144 - 56)) / 4; completed square 2(x-3)^2 - 11
_cs = SQ(2, -12, 7)
# x^2 - 6x + 7: x = (6 +- sqrt(36 - 28)) / 2 = 3 +- sqrt 2; vertex (3, 9-... ) = (3, -2)
_fm = SQ(1, -6, 7)
# x^2 - 6x + 5 = (x - 1)(x - 5); meets y = -2 where x^2 - 6x + 7 = 0, i.e. x = 3 +- sqrt 2
_mm = SQ(1, -6, 5)
# a(x-2)^2 - 5 through (0, 3): 3 = 4a - 5, a = 2
_rc = SQ(2, -8, 3)

EXPECT = {
    "fig-quad-complete-square": [{
        "curves": [SQ(2, 0, 0), _cs],
        "points": {
            "parent-vertex": (0, 0, [SQ(2, 0, 0)]),
            "y-intercept": (0, 7, [_cs]),
            "root-left": ((12 - sqrt(88)) / 4, 0, [_cs]),
            "root-right": ((12 + sqrt(88)) / 4, 0, [_cs]),
            "vertex": (3, -11, [_cs]),
        },
    }],
    "fig-quad-formula": [{
        "curves": [_fm],
        "points": {
            "root-left": ((6 - sqrt(8)) / 2, 0, [_fm]),
            "root-right": ((6 + sqrt(8)) / 2, 0, [_fm]),
            "vertex": (3, -2, [_fm]),
        },
    }],
    "fig-quad-discriminant": [
        {"curves": [SQ(1, -4, 1)],
         "points": {"root-left": ((4 - sqrt(12)) / 2, 0, [SQ(1, -4, 1)]), "root-right": ((4 + sqrt(12)) / 2, 0, [SQ(1, -4, 1)]),
                    "vertex": (2, -3, [SQ(1, -4, 1)])}},
        {"curves": [SQ(1, -4, 4)], "points": {"vertex": (2, 0, [SQ(1, -4, 4)])}},
        {"curves": [SQ(1, -4, 7)], "points": {"vertex": (2, 3, [SQ(1, -4, 7)])}},
    ],
    "fig-quad-sketch": [{
        "curves": [SQ(1, -2, -3)],
        "points": {
            "root-left": (-1, 0, [SQ(1, -2, -3)]), "root-right": (3, 0, [SQ(1, -2, -3)]),
            "vertex": (1, -4, [SQ(1, -2, -3)]), "y-intercept": (0, -3, [SQ(1, -2, -3)]),
            "mirror": (2, -3, [SQ(1, -2, -3)]),
        },
    }],
    "fig-quad-inequality-shape": [
        {"curves": [SQ(1, -1, -12)],
         "points": {"root-left": (-3, 0, [SQ(1, -1, -12)]), "root-right": (4, 0, [SQ(1, -1, -12)])},
         "shades": [(-5, -3), (4, 6)], "segments": [(-5, -3), (4, 6)]},
        {"curves": [SQ(-1, 1, 12)],
         "points": {"root-left": (-3, 0, [SQ(-1, 1, 12)]), "root-right": (4, 0, [SQ(-1, 1, 12)])},
         "shades": [(-3, 4)], "segments": [(-3, 4)]},
    ],
    "fig-quad-simultaneous": [{
        "curves": [SQ(1, 0, -1), LN(1, 1)],
        "points": {"A": (-1, 0, [SQ(1, 0, -1), LN(1, 1)]), "B": (2, 3, [SQ(1, 0, -1), LN(1, 1)])},
        "shades": [(-1, 2)],
    }],
    "fig-quad-hidden": [
        {"curves": [SQ(6, 1, -1)],
         "points": {"reject": (-0.5, 0, [SQ(6, 1, -1)]), "accept": (1 / 3, 0, [SQ(6, 1, -1)])},
         "shades": [(-1, 0)]},
        {"curves": [SQ(1, 0, -5, 0, 4)],
         "points": {"x-2": (-2, 0, [SQ(1, 0, -5, 0, 4)]), "x-1": (-1, 0, [SQ(1, 0, -5, 0, 4)]),
                    "x1": (1, 0, [SQ(1, 0, -5, 0, 4)]), "x2": (2, 0, [SQ(1, 0, -5, 0, 4)])}},
    ],
    "fig-quad-method-map": [{
        "curves": [LN(0, -2), _mm],
        "points": {
            "root-left": (1, 0, [_mm]), "root-right": (5, 0, [_mm]), "vertex": (3, -4, [_mm]),
            "hit-left": (3 - sqrt(2), -2, [_mm, LN(0, -2)]), "hit-right": (3 + sqrt(2), -2, [_mm, LN(0, -2)]),
        },
        "shades": [(1, 5)],
    }],
    "fig-quad-line-vs-curve": [
        {"curves": [SQ(1, 0, 0), LN(2, 1)],
         "points": {"A": (1 - sqrt(2), 3 - 2 * sqrt(2), [SQ(1, 0, 0), LN(2, 1)]),
                    "B": (1 + sqrt(2), 3 + 2 * sqrt(2), [SQ(1, 0, 0), LN(2, 1)])}},
        {"curves": [SQ(1, 0, 0), LN(2, -1)], "points": {"tangent": (1, 1, [SQ(1, 0, 0), LN(2, -1)])}},
        {"curves": [SQ(1, 0, 0), LN(2, -3)], "points": {}},
    ],
    "fig-quad-strict": [
        {"curves": [SQ(1, -5, 6)], "points": {"root-left": (2, 0, [SQ(1, -5, 6)]), "root-right": (3, 0, [SQ(1, -5, 6)])},
         "shades": [(0.5, 2), (3, 4.5)], "segments": [(0.5, 2), (3, 4.5)]},
        {"curves": [SQ(1, -5, 6)], "points": {"root-left": (2, 0, [SQ(1, -5, 6)]), "root-right": (3, 0, [SQ(1, -5, 6)])},
         "shades": [(2, 3)], "segments": [(2, 3)]},
    ],
    "fig-quad-reconstruct": [{
        "curves": [SQ(1, -4, -1), SQ(3, -12, 7), _rc],
        "points": {
            "vertex": (2, -5, [SQ(1, -4, -1), SQ(3, -12, 7), _rc]),
            "given": (0, 3, [_rc]),
            "mirror": (4, 3, [_rc]),
        },
    }],
}
