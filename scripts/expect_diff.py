"""Hand-worked expectations for the figures in Pure-Mathematics-1/07-Differentiation.md.

Gradients and stationary points worked by differentiating on paper; tangent and normal equations from
y - y1 = m(x - x1). Function strings: poly:/line: highest power first. Used by scripts/check_figures.py.
"""
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"

# y = x^2 at (1,1): chords to (3,9), (2,4), (1.5,2.25) have gradients 4, 3, 2.5; tangent gradient 2x = 2
_sq = P(1, 0, 0)
_s4, _s3, _s25, _t = LN(4, -3), LN(3, -2), LN(2.5, -1.5), LN(2, -1)
# y = (2x-1)^3 = 8x^3 - 12x^2 + 6x - 1; dy/dx = 6(2x-1)^2: 6 at x = 1 (tangent y = 6x - 5), 0 at x = 1/2
_cu = P(8, -12, 6, -1)
# y = x^2 - 4x + 5, dy/dx = 2x - 4 = 2 at x = 3 (y = 2); tangent y = 2x - 4, normal y - 2 = -(x - 3)/2
_tn = P(1, -4, 5)
# y = x^3 - 3x^2, dy/dx = 3x^2 - 6x = 3x(x - 2), d2y/dx2 = 6x - 6
_f, _g = P(1, -3, 0, 0), P(3, -6, 0)
# y = x(x-3)^2 = x^3 - 6x^2 + 9x; dy/dx = 3(x-1)(x-3)
_sk = P(1, -6, 9, 0)
# rectangle under y = 12 - x^2: A = 2x(12 - x^2) = 24x - 2x^3; A' = 24 - 6x^2 = 0 at x = 2
_pa, _ar = P(-1, 0, 12), P(-2, 0, 24, 0)
# zoom on y = x^2 at (3, 9): tangent y = 6x - 9, at x = 3.2 gives 10.2
_rt = LN(6, -9)
# ax^2 + bx + c: c = 3, b = -4a, 4a + 2b + 3 = -1 => a = 1
_rc = P(1, -4, 3)

EXPECT = {
    "fig-di-secant": [{"curves": [_sq, _s4, _s3, _s25, _t],
        "points": {"P": (1, 1, [_sq, _s4, _s3, _s25, _t]), "Q1": (3, 9, [_sq, _s4]), "Q2": (2, 4, [_sq, _s3]),
                   "Q3": (1.5, 2.25, [_sq, _s25])}}],
    "fig-di-chain": [{"curves": [_cu, LN(6, -5)], "points": {"P": (1, 1, [_cu, LN(6, -5)]), "flat": (0.5, 0, [_cu])}}],
    "fig-di-tangent-normal": [{"curves": [_tn, LN(2, -4), LN(-0.5, 3.5)],
        "points": {"P": (3, 2, [_tn, LN(2, -4), LN(-0.5, 3.5)]), "T": (2, 0, [LN(2, -4)]), "N": (7, 0, [LN(-0.5, 3.5)])}}],
    "fig-di-stationary": [
        {"curves": [_f], "points": {"max": (0, 0, [_f]), "min": (2, -4, [_f]), "infl": (1, -2, [_f])}},
        {"curves": [_g], "points": {"root-0": (0, 0, [_g]), "root-2": (2, 0, [_g]), "low": (1, -3, [_g])}, "shades": [(0, 2)]},
    ],
    "fig-di-sketch": [{"curves": [_sk],
        "points": {"origin": (0, 0, [_sk]), "max": (1, 4, [_sk]), "min": (3, 0, [_sk]), "check": (4, 4, [_sk])}}],
    "fig-di-optimise": [
        {"curves": [_pa], "points": {"c2": (2, 8, [_pa]), "c1": (1, 11, [_pa])}},
        {"curves": [_ar], "points": {"peak": (2, 32, [_ar]), "x1": (1, 22, [_ar]), "x3": (3, 18, [_ar])}},
    ],
    "fig-di-rates": [{"curves": [_sq, _rt], "points": {"P": (3, 9, [_sq, _rt]), "Q": (3.2, 10.2, [_rt])}}],
    "fig-di-reconstruct": [{"curves": [_rc, LN(-4, 3)],
        "points": {"given": (0, 3, [_rc, LN(-4, 3)]), "vertex": (2, -1, [_rc]), "root-1": (1, 0, [_rc]), "root-3": (3, 0, [_rc])}}],
    # review S8 drawn with x = 1, y = 1.4: the garden spans 0 <= x <= 4
    "fig-di-rev-s8": [{"curves": [], "points": {}, "shades": [(0, 4)]}],
    # review S10 drawn with x = 2, y = 3.5: quarter-circle centre (3.5, 0), radius 2; plate spans 0 to 5.5
    "fig-di-rev-s10": [{"curves": ["circ:3.5,0,4"], "points": {}, "shades": [(0, 5.5)]}],
}
