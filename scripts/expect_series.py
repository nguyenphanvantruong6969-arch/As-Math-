"""Hand-worked expectations for the figures in Pure-Mathematics-1/06-Series.md.

Terms and sums worked on paper: AP u_n = 24 - 4n, S_n = n/2(40 - 4(n-1)) = 22n - 2n^2; GP u_n = 48 (1/2)^(n-1),
S_n = 96 (1 - (1/2)^n); C(6, r) = 1, 6, 15, 20, 15, 6, 1. Function strings: line:/poly:/exp:a,r,c (a r^x + c)/rat:.
Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
RAT = lambda a, b, c, d: f"rat:{a:g},{b:g},{c:g},{d:g}"
_T, _S = "exp:96,0.5,0", "exp:-96,0.5,96"
_u = LN(-4, 24)
_s = P(-2, 22, 0)
C6 = [1, 6, 15, 20, 15, 6, 1]
# 8 r^(n-1) for the four ratios
GP = lambda r: {f"t{n}": (n, 8 * r ** (n - 1), []) for n in range(1, 7)}

EXPECT = {
    "fig-se-pascal": [{"curves": [], "points": {}}],
    "fig-se-binomial-row": [{"curves": [], "points": {f"r{r}": (r, C6[r], []) for r in range(7)}}],
    "fig-se-ap": [
        {"curves": [_u], "points": {f"n{n}": (n, 24 - 4 * n, [_u]) for n in range(1, 9)}},
        {"curves": [_s], "points": {f"n{n}": (n, 22 * n - 2 * n * n, [_s]) for n in range(1, 12)}},
    ],
    "fig-se-gp-sums": [{"curves": [_T, _S],
        "points": {**{f"u{n}": (n, 96 * 0.5 ** n, [_T]) for n in range(1, 6)},
                   **{f"s{n}": (n, 96 - 96 * 0.5 ** n, [_S]) for n in range(1, 6)}}}],
    "fig-se-gp-ratio": [{"curves": [], "points": GP(0.5)}, {"curves": [], "points": GP(-0.5)},
                        {"curves": [], "points": GP(1.5)}, {"curves": [], "points": GP(-1.5)}],
    # 1/(1 - 2x): x = -1/2 gives 1/2, x = 1/4 gives 2; ratio 2x has |2x| < 1 for -1/2 < x < 1/2
    "fig-se-convergence-param": [{"curves": [RAT(0, 1, -2, 1)],
        "points": {"left": (-0.5, 0.5, [RAT(0, 1, -2, 1)]), "zero": (0, 1, [RAT(0, 1, -2, 1)]),
                   "quarter": (0.25, 2, [RAT(0, 1, -2, 1)]), "end-l": (-0.5, 0, []), "end-r": (0.5, 0, [])},
        "shades": [(-0.5, 0.5)]}],
    # AP 2, 8, 14, ...: u_n = 6n - 4; u_1, u_2, u_6 = 2, 8, 32 (GP, ratio 4)
    "fig-se-linked": [{"curves": [LN(6, -4)], "points": {f"n{n}": (n, 6 * n - 4, [LN(6, -4)]) for n in range(1, 8)}}],
}
