"""Hand-worked expectations for the figures in Pure-Mathematics-1/03-Coordinate-Geometry.md.

Every number was worked on paper (distance formula, substitution, discriminant), not read off the drawing script.
Function strings: line:m,c ; circ:h,k,r2 (centre and squared radius). Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
CI = lambda h, k, r2: f"circ:{h:g},{k:g},{r2:g}"

# A(-1,1), B(3,4): gradient 3/4, y - 1 = 3/4 (x + 1) so c = 7/4; midpoint (1, 5/2); AB = sqrt(16 + 9) = 5
_ab = LN(0.75, 1.75)
# y = 2x - 3 through (2, 1); perpendicular y - 1 = -1/2 (x - 2); parallel through (1, 4): y = 2x + 2
_l1, _l2, _l3 = LN(2, -3), LN(2, 2), LN(-0.5, 2)
# A(1,-1), B(5,3): gradient 1, y = x - 2; midpoint (3, 1); bisector y - 1 = -(x - 3)
_ab2, _bis = LN(1, -2), LN(-1, 4)
# (x-3)^2 + (y+1)^2 = 25; x = 0: (y+1)^2 = 16, y = 3 or -5; (7,2): 16 + 9 = 25
_c1 = CI(3, -1, 25)
# diameter (-2,1)-(6,5): centre (2,3), r^2 = 16 + 4 = 20; (0,7): 4 + 16 = 20
_c2 = CI(2, 3, 20)
# (x-1)^2 + (y-2)^2 = 25 at (4,6); tangent gradient -3/4: y = -3/4 x + 9
_c3, _t3 = CI(1, 2, 25), LN(-0.75, 9)
# x^2 + y^2 = 20, y = 2x + k: 5x^2 + 4kx + k^2 - 20 = 0; k = 8: x = -2, -4.4; k = 10: x = -4
_c4 = CI(0, 0, 20)
# x^2 + y^2 = 25, y = x + 1: x^2 + x - 12 = 0, x = 3, -4; midpoint (-1/2, 1/2) on y = -x
_c5, _k5, _p5 = CI(0, 0, 25), LN(1, 1), LN(-1, 0)
# (x-2)^2 + (y-3)^2 = 20, E(6,6): tangents y = -x/2 + 9 (touch (4,7)), y = -5.5x + 39 (touch (6.4,3.8))
_c6, _e1, _e2 = CI(2, 3, 20), LN(-0.5, 9), LN(-5.5, 39)

EXPECT = {
    "fig-cg-segment": [{"curves": [_ab], "points": {"A": (-1, 1, [_ab]), "B": (3, 4, [_ab]), "M": (1, 2.5, [_ab]), "C": (3, 1, [])}}],
    "fig-cg-parallel-perp": [{"curves": [_l1, _l2, _l3],
                              "points": {"P": (2, 1, [_l1, _l3]), "Q": (1, 4, [_l2])}}],
    "fig-cg-bisector": [{"curves": [_ab2, _bis],
                         "points": {"A": (1, -1, [_ab2]), "B": (5, 3, [_ab2]), "M": (3, 1, [_ab2, _bis]),
                                    "P": (1, 3, [_bis]), "Q": (4, 0, [_bis])}}],
    "fig-cg-circle": [{"curves": [_c1],
                       "points": {"centre": (3, -1, []), "P": (7, 2, [_c1]), "yint-up": (0, 3, [_c1]), "yint-down": (0, -5, [_c1])}}],
    "fig-cg-diameter": [{"curves": [_c2],
                         "points": {"A": (-2, 1, [_c2]), "B": (6, 5, [_c2]), "C": (2, 3, []), "D": (0, 7, [_c2])}}],
    "fig-cg-tangent-point": [{"curves": [_c3, _t3], "points": {"centre": (1, 2, []), "T": (4, 6, [_c3, _t3])}}],
    "fig-cg-line-circle": [
        {"curves": [_c4, LN(2, 8)], "points": {"hit-1": (-2, 4, [_c4, LN(2, 8)]), "hit-2": (-4.4, -0.8, [_c4, LN(2, 8)])}},
        {"curves": [_c4, LN(2, 10)], "points": {"contact": (-4, 2, [_c4, LN(2, 10)])}},
        {"curves": [_c4, LN(2, 12)], "points": {}},
    ],
    "fig-cg-chord": [{"curves": [_c5, _k5, _p5],
                      "points": {"P1": (3, 4, [_c5, _k5]), "P2": (-4, -3, [_c5, _k5]),
                                 "M": (-0.5, 0.5, [_k5, _p5]), "O": (0, 0, [_p5])}}],
    "fig-cg-external-tangents": [{"curves": [_c6, _e1, _e2],
                                  "points": {"C": (2, 3, []), "E": (6, 6, [_e1, _e2]),
                                             "T1": (4, 7, [_c6, _e1]), "T2": (6.4, 3.8, [_c6, _e2])}}],
}
