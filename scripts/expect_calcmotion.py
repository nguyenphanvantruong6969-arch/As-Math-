"""Hand-worked expectations for the figures in Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md.

s = t^3 - 6t^2 + 9t: v = 3t^2 - 12t + 9 = 3(t - 1)(t - 3), a = 6t - 12; s(1) = 4, s(3) = 0, s(4) = 4, s(2) = 2; v(0) = v(4) = 9, v(2) = -3.
Areas of v: +4 on (0,1), -4 on (1,3), +4 on (3,4): displacement 4, distance 12. v = 12t - 3t^2: a = 12 - 6t = 0 at t = 2, v = 12; s = 6t^2 - t^3 gives 32.
v = 6t^(1/2): s = 4t^(3/2): (1,6), (4,12), (9,18) and (1,4), (4,32), (9,108). A: t^2, B: 12t - t^2 meet at t = 6 (36 m), equal velocity 6 at t = 3.
Used by scripts/check_figures.py.
"""
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"
PW = lambda a, n: f"pow:{a:g},{n:g}"

_s, _v, _a = P(1, -6, 9, 0), P(3, -12, 9), LN(6, -12)
_vm, _am = P(-3, 12, 0), LN(-6, 12)

EXPECT = {
    "fig-m6-derivatives": [
        {"curves": [_s], "points": {"peak": (1, 4, [_s]), "trough": (3, 0, [_s]), "infl": (2, 2, [_s]), "end": (4, 4, [_s])}},
        {"curves": [_v], "points": {"rest1": (1, 0, [_v]), "rest3": (3, 0, [_v]), "vmin": (2, -3, [_v]), "v0": (0, 9, [_v])}},
        {"curves": [_a], "points": {"a0": (0, -12, [_a]), "a-zero": (2, 0, [_a]), "a4": (4, 12, [_a])}},
    ],
    # v = 3t^2 - 12t + C (C = 3, 9, 15) and s = t^3 - 6t^2 + 9t + D (D = -2, 0, 2); v(0) = 9 and s(0) = 0 fix C = 9, D = 0
    "fig-m6-constants": [
        {"curves": [P(3, -12, 3), P(3, -12, 9), P(3, -12, 15)], "points": {"given": (0, 9, [P(3, -12, 9)])}},
        {"curves": [P(1, -6, 9, -2), P(1, -6, 9, 0), P(1, -6, 9, 2)], "points": {"origin": (0, 0, [P(1, -6, 9, 0)])}},
    ],
    "fig-m6-rest-turn": [{"curves": [_v],
        "points": {"rest1": (1, 0, [_v]), "rest3": (3, 0, [_v]), "v0": (0, 9, [_v]), "v4": (4, 9, [_v]), "vmin": (2, -3, [_v])},
        "shades": [(0, 1), (1, 3), (3, 4)]}],
    "fig-m6-max-v": [
        {"curves": [_vm], "points": {"vmax": (2, 12, [_vm]), "vend": (4, 0, [_vm])}},
        {"curves": [_am], "points": {"a0": (0, 12, [_am]), "azero": (2, 0, [_am]), "a4": (4, -12, [_am])}},
    ],
    "fig-m6-area": [{"curves": [_vm, LN(0, 8)], "points": {"vmax": (2, 12, [_vm]), "vend": (4, 0, [_vm])}, "shades": [(0, 4)]}],
    "fig-m6-fractional": [
        {"curves": [PW(6, 0.5)], "points": {"v1": (1, 6, [PW(6, 0.5)]), "v4": (4, 12, [PW(6, 0.5)]), "v9": (9, 18, [PW(6, 0.5)])}},
        {"curves": [PW(4, 1.5)], "points": {"s1": (1, 4, [PW(4, 1.5)]), "s4": (4, 32, [PW(4, 1.5)]), "s9": (9, 108, [PW(4, 1.5)])}},
    ],
    # A: t^2 (v = 2t), B: 12t - t^2 (v = 12 - 2t); tangents at t = 3: A y = 6t - 9, B y = 6t + 9
    "fig-m6-meet": [{"curves": [P(1, 0, 0), P(-1, 12, 0), LN(6, -9), LN(6, 9)],
        "points": {"A3": (3, 9, [P(1, 0, 0), LN(6, -9)]), "B3": (3, 27, [P(-1, 12, 0), LN(6, 9)]),
                   "meet": (6, 36, [P(1, 0, 0), P(-1, 12, 0)])}}],
}
