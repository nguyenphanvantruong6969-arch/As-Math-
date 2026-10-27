"""Hand-worked expectations for the figures in Pure-Mathematics-1/02-Functions.md.

Every number below was worked on paper from the equation, not read off the drawing script.
Used by scripts/check_figures.py. Function strings: poly:/line: highest power first,
rat:a,b,c,d for (ax + b)/(cx + d), inv:... for the reflection in y = x of that polynomial
(a point (x, y) is on it when p(y) = x).
"""
from math import sqrt  # noqa: F401

P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)   # polynomial, highest power first
INV = lambda *c: "inv:" + ",".join(f"{v:g}" for v in c)
RAT = lambda a, b, c, d: f"rat:{a:g},{b:g},{c:g},{d:g}"

# (x - 3)^2 - 1 = x^2 - 6x + 8 on 1 <= x < 6: f(1) = 3, f(3) = -1, f(6) = 8
_dr = P(1, -6, 8)
# x^2 - 2 for x >= 0; inverse y = sqrt(x + 2) is the set p(y) = x
_ir = P(1, 0, -2)
# (x - 2)^2 - 3 = x^2 - 4x + 1: f(2) = -3, f(4) = 1, f(5) = 6
_rs = P(1, -4, 1)
# x^3 - 3x has turning points (-1, 2), (1, -2); f(x)+2, f(x-2), f(2x), -f(x) worked by substitution
_cu = P(1, 0, -3, 0)
# x^2 - 2x = (x - 1)^2 - 1; f(x - 3) + 2 = (x - 3)^2 - 2(x - 3) + 2 = x^2 - 8x + 17
_td_f, _td_g = P(1, -2, 0), P(1, -8, 17)
# (2x + 1)/(x - 3): swap x and y, x(y - 3) = 2y + 1, y(x - 2) = 3x + 1
_rf, _rg = RAT(2, 1, 1, -3), RAT(3, 1, 1, -2)

EXPECT = {
    "fig-func-domain-range": [{
        "curves": [_dr],
        "points": {"start": (1, 3, [_dr]), "end": (6, 8, [_dr]), "vertex": (3, -1, [_dr])},
    }],
    "fig-func-one-one": [
        {"curves": [P(1, 0, -4)],
         "points": {"hit-left": (-3, 5, [P(1, 0, -4)]), "hit-right": (3, 5, [P(1, 0, -4)])}},
        {"curves": [P(1, 0, 0, 0)], "points": {"hit": (2, 8, [P(1, 0, 0, 0)])}},
    ],
    # fg = 2x^2 + 1 and gf = (2x + 1)^2 = 4x^2 + 4x + 1; equal when 2x^2 + 4x = 0, x = 0 or -2
    "fig-func-composite-order": [{
        "curves": [P(2, 0, 1), P(4, 4, 1)],
        "points": {
            "both-0": (0, 1, [P(2, 0, 1), P(4, 4, 1)]),
            "both-2": (-2, 9, [P(2, 0, 1), P(4, 4, 1)]),
            "fg-1": (1, 3, [P(2, 0, 1)]),
            "gf-1": (1, 9, [P(4, 4, 1)]),
        },
    }],
    "fig-func-inverse-reflection": [{
        "curves": [_ir, INV(1, 0, -2)],
        "points": {
            "f-a": (0, -2, [_ir]), "f-b": (1, -1, [_ir]), "f-d": (3, 7, [_ir]),
            "g-a": (-2, 0, [INV(1, 0, -2)]), "g-b": (-1, 1, [INV(1, 0, -2)]), "g-d": (7, 3, [INV(1, 0, -2)]),
            "meet": (2, 2, [_ir, INV(1, 0, -2)]),
        },
    }],
    "fig-func-inverse-restrict": [
        {"curves": [_rs, _rs],
         "points": {"vertex": (2, -3, [_rs]), "p1": (4, 1, [_rs]), "p2": (5, 6, [_rs])}},
        {"curves": [INV(1, -4, 1)],
         "points": {"vertex": (-3, 2, [INV(1, -4, 1)]), "p1": (1, 4, [INV(1, -4, 1)]), "p2": (6, 5, [INV(1, -4, 1)])}},
    ],
    "fig-func-transform-four": [
        {"curves": [_cu, P(1, 0, -3, 2)],
         "points": {"turn-a": (-1, 4, [P(1, 0, -3, 2)]), "turn-b": (1, 0, [P(1, 0, -3, 2)])}},
        {"curves": [_cu, P(1, -6, 9, -2)],
         "points": {"turn-a": (1, 2, [P(1, -6, 9, -2)]), "turn-b": (3, -2, [P(1, -6, 9, -2)])}},
        {"curves": [_cu, P(8, 0, -6, 0)],
         "points": {"turn-a": (-0.5, 2, [P(8, 0, -6, 0)]), "turn-b": (0.5, -2, [P(8, 0, -6, 0)])}},
        {"curves": [_cu, P(-1, 0, 3, 0)],
         "points": {"turn-a": (-1, -2, [P(-1, 0, 3, 0)]), "turn-b": (1, 2, [P(-1, 0, 3, 0)])}},
    ],
    # A: 2x^2 + 3 (vertex (0, 3)), B: 2(x^2 + 3) = 2x^2 + 6 (vertex (0, 6));
    # A: f(2(x - 1)) = 4(x - 1)^2 (vertex (1, 0)), B: f(2x - 1) = (2x - 1)^2 (vertex (1/2, 0))
    "fig-func-combined-order": [
        {"curves": [P(1, 0, 0), P(2, 0, 3), P(2, 0, 6)],
         "points": {"vertex-a": (0, 3, [P(2, 0, 3)]), "vertex-b": (0, 6, [P(2, 0, 6)])}},
        {"curves": [P(1, 0, 0), P(4, -8, 4), P(4, -4, 1)],
         "points": {"vertex-a": (1, 0, [P(4, -8, 4)]), "vertex-b": (0.5, 0, [P(4, -4, 1)])}},
    ],
    "fig-func-transform-domain": [{
        "curves": [_td_f, _td_g],
        "points": {
            "f-start": (-1, 3, [_td_f]), "f-end": (4, 8, [_td_f]), "f-vertex": (1, -1, [_td_f]),
            "g-start": (2, 5, [_td_g]), "g-end": (7, 10, [_td_g]), "g-vertex": (4, 1, [_td_g]),
        },
    }],
    "fig-func-rational-inverse": [{
        "curves": [_rf, _rg],
        "points": {
            "f-1": (4, 9, [_rf]), "f-2": (2, -5, [_rf]), "f-3": (5, 5.5, [_rf]),
            "g-1": (9, 4, [_rg]), "g-2": (-5, 2, [_rg]), "g-3": (5.5, 5, [_rg]),
        },
    }],
}
