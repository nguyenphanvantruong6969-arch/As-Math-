"""Hand-worked expectations for the figures in Mechanics-Paper-4/01-Velocity-and-Acceleration.md.

Positions, velocities and areas worked on paper from the stated motion. Function strings: line:m,c / poly: highest power first.
Used by scripts/check_figures.py.
"""
P = lambda *c: "poly:" + ",".join(f"{v:g}" for v in c)
LN = lambda m, c: f"line:{m:g},{c:g}"

# s = 4t + t^2: s(1) = 5, s(2) = 12, s(3) = 21, v = 4 + 2t = 10 at t = 3; tangent s = 10t - 9
_su = P(1, 4, 0)
# s = t^2: chord (2,4)-(4,16) has gradient 6, s = 6t - 8; tangent at t = 2 has gradient 4, s = 4t - 4
_sq = P(1, 0, 0)
# thrown up h = 20t - 5t^2 (top at t = 2, 20 m; lands t = 4); dropped h = 20 - 5t^2 (lands t = 2); meet 20t = 20, t = 1, h = 15
_up, _dn = P(-5, 20, 0), P(-5, 0, 20)

EXPECT = {
    "fig-m1-number-line": [{"curves": [], "points": {"O": (0, 0, []), "A": (8, 0, []), "B": (3, 0, [])}}],
    "fig-m1-suvat": [{"curves": [_su, LN(10, -9)],
        "points": {"t1": (1, 5, [_su]), "t2": (2, 12, [_su]), "t3": (3, 21, [_su, LN(10, -9)])}}],
    "fig-m1-st-stages": [{"curves": [LN(2, 0), LN(0, 8), LN(-2, 20)],
        "points": {"out": (4, 8, [LN(2, 0), LN(0, 8)]), "rest": (6, 8, [LN(0, 8), LN(-2, 20)]), "home": (10, 0, [LN(-2, 20)])}}],
    "fig-m1-tangent": [{"curves": [_sq, LN(6, -8), LN(4, -4)],
        "points": {"P": (2, 4, [_sq, LN(6, -8), LN(4, -4)]), "Q": (4, 16, [_sq, LN(6, -8)])}}],
    # 2t up to (4, 8); cruise 8 until t = 10; 48 - 4t down to (12, 0): areas 16, 48, 8
    "fig-m1-vt-trapezium": [{"curves": [LN(2, 0), LN(0, 8), LN(-4, 48)],
        "points": {"p4": (4, 8, [LN(2, 0), LN(0, 8)]), "p10": (10, 8, [LN(0, 8), LN(-4, 48)]), "p12": (12, 0, [LN(-4, 48)])},
        "shades": [(0, 4), (4, 10), (10, 12)]}],
    # v = 6 - 2t: zero at t = 3, v(8) = -10; areas 9 and -25
    "fig-m1-vt-signed": [{"curves": [LN(-2, 6)],
        "points": {"start": (0, 6, [LN(-2, 6)]), "turn": (3, 0, [LN(-2, 6)]), "end": (8, -10, [LN(-2, 6)])},
        "shades": [(0, 3), (3, 8)]}],
    # 4 m/s for 3 s reaches the wall at 12 m; back at 2 m/s: s = 12 - 2(t - 3) = 18 - 2t, home at t = 9
    "fig-m1-discontinuity": [
        {"curves": [LN(0, 4), LN(0, -2)], "points": {"before": (3, 4, [LN(0, 4)]), "after": (3, -2, [LN(0, -2)])}},
        {"curves": [LN(4, 0), LN(-2, 18)], "points": {"corner": (3, 12, [LN(4, 0), LN(-2, 18)]), "home": (9, 0, [LN(-2, 18)])}},
    ],
    # 0 -> 10 m/s at 2 m/s^2 takes 5 s (25 m); brake 10 -> 0 at 5 m/s^2 takes 2 s (10 m); cruise 100 - 35 = 65 m = 10T, T = 6.5
    "fig-m1-stages-unknown": [{"curves": [LN(2, 0), LN(0, 10), LN(-5, 67.5)],
        "points": {"a": (5, 10, [LN(2, 0), LN(0, 10)]), "b": (11.5, 10, [LN(0, 10), LN(-5, 67.5)]), "c": (13.5, 0, [LN(-5, 67.5)])},
        "shades": [(0, 5), (5, 11.5), (11.5, 13.5)]}],
    "fig-m1-vertical": [{"curves": [_up, _dn],
        "points": {"meet": (1, 15, [_up, _dn]), "top": (2, 20, [_up]), "land": (4, 0, [_up]), "drop": (2, 0, [_dn])}}],
}
