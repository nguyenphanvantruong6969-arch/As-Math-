"""Hand-worked expectations for the figures in Pure-Mathematics-1/08-Integration.md.

Antiderivatives and limits worked on paper: x^3 - x + C from 3x^2 - 1; integral of x^2 - 4x is x^3/3 - 2x^2;
(x + 2 - x^2) integrates to 9/2 over [-1, 2]; 2x + 1 integrates to k^2 + k; V = pi int (x+1)^2 = 26 pi/3, etc.
Function strings: poly:/line:/pow:a,n (a x^n). Used by scripts/check_figures.py.
"""
from math import sqrt

P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"
PW = lambda a, n: f"pow:{a:g},{n:g}"

_c2, _c1, _c4 = P(1, 0, -1, 2), P(1, 0, -1, -1), P(1, 0, -1, -4)
_sg = P(1, -4, 0)
_ps, _ln = P(1, 0, 0), LN(1, 2)
_cu, _id = P(1, 0, 0, 0), LN(1, 0)
_ar = P(1, 1, 0)

EXPECT = {
    "fig-in-reverse": [{"curves": [_c2, _c1, _c4],
        "points": {"x1-c2": (1, 2, [_c2]), "x1-c-1": (1, -1, [_c1]), "x1-c-4": (1, -4, [_c4]), "given": (2, 5, [_c1])}}],
    "fig-in-improper": [{"curves": [PW(1, -2), PW(1, -1)],
        "points": {"one": (1, 1, [PW(1, -2), PW(1, -1)]), "sq": (2, 0.25, [PW(1, -2)]), "rec": (2, 0.5, [PW(1, -1)])},
        "shades": [(1, 6)]}],
    "fig-in-signed": [{"curves": [_sg],
        "points": {"root": (4, 0, [_sg]), "min": (2, -4, [_sg]), "end": (5, 5, [_sg])}, "shades": [(0, 4), (4, 5)]}],
    "fig-in-line-curve": [{"curves": [_ps, _ln],
        "points": {"A": (-1, 1, [_ps, _ln]), "B": (2, 4, [_ps, _ln])}, "shades": [(-1, 2)]}],
    "fig-in-cross": [{"curves": [_cu, _id],
        "points": {"P1": (-1, -1, [_cu, _id]), "P2": (0, 0, [_cu, _id]), "P3": (1, 1, [_cu, _id])},
        "shades": [(-1, 0), (0, 1)]}],
    "fig-in-unknown": [{"curves": [_ar], "points": {"k3": (3, 12, [_ar]), "reject": (-4, 12, [_ar])}}],
    "fig-in-disk": [{"curves": [LN(1, 1), LN(-1, -1)],
        "points": {"left": (0, 1, [LN(1, 1)]), "right": (2, 3, [LN(1, 1)]), "slice": (1, 2, [LN(1, 1)])}, "shades": [(0, 2)]}],
    # parabola y = x^2 below the line y = 2x on 0 < x < 2; at x = 1: outer 2, inner 1
    "fig-in-washer": [{"curves": [LN(2, 0), P(1, 0, 0), LN(-2, 0), P(-1, 0, 0)],
        "points": {"O": (0, 0, [LN(2, 0), P(1, 0, 0)]), "meet": (2, 4, [LN(2, 0), P(1, 0, 0)]),
                   "outer": (1, 2, [LN(2, 0)]), "inner": (1, 1, [P(1, 0, 0)])}, "shades": [(0, 2)]}],
    "fig-in-yaxis": [{"curves": [_ps, _ps],
        "points": {"top": (2, 4, [_ps]), "axis": (0, 4, []), "slice": (sqrt(2), 2, [_ps])}, "shades": [(0, 2)]}],
}
