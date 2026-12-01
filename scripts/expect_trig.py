"""Hand-worked expectations for the figures in Pure-Mathematics-1/05-Trigonometry.md.

Exact values (sin 30 = 1/2, cos 30 = sqrt3/2, sin 45 = 1/sqrt2) and the periods, midlines and amplitudes
worked on paper. Function strings: sin:a,b,c,d means a*sin(b x + c) + d in degrees (rsin: radians);
asin:1 is y = arcsin x; circ:h,k,r2 is a circle. Used by scripts/check_figures.py.
"""
from math import pi, sqrt

S3, S2 = sqrt(3), sqrt(2)
SIN = lambda a, b, c, d: f"sin:{a:g},{b:g},{c:g},{d:g}"
COS = lambda a, b, c, d: f"cos:{a:g},{b:g},{c:g},{d:g}"
TAN = "tan:1,1,0,0"
CI = lambda h, k, r2: f"circ:{h:g},{k:g},{r2:g}"
S0 = SIN(1, 1, 0, 0)
C0 = COS(1, 1, 0, 0)
U = CI(0, 0, 1)
RS, AS = "rsin:1,1,0,0", "asin:1"

_h = pi / 2
_m = SIN(3, 30, 0, 4)

EXPECT = {
    # 150 degrees: reference angle 30, quadrant 2: (-sqrt3/2, 1/2)
    "fig-tr-unit-circle": [{"curves": [U, CI(0, 0, 0.09)],
        "points": {"O": (0, 0, []), "A": (1, 0, [U]), "P": (-S3 / 2, 0.5, [U]), "F": (-S3 / 2, 0, [])}}],
    "fig-tr-exact-triangles": [
        {"curves": [], "points": {"O": (0, 0, []), "A": (S3, 0, []), "B": (S3, 1, [])}},
        {"curves": [], "points": {"O": (0, 0, []), "A": (1, 0, []), "B": (1, 1, [])}},
    ],
    "fig-tr-sin-cos": [{"curves": [S0, C0],
        "points": {"sin-max": (90, 1, [S0]), "sin-min": (270, -1, [S0]), "cos-max": (0, 1, [C0]), "cos-min": (180, -1, [C0]),
                   "meet-45": (45, S2 / 2, [S0, C0]), "meet-225": (225, -S2 / 2, [S0, C0])}}],
    "fig-tr-tan": [{"curves": [TAN],
        "points": {"p45": (45, 1, [TAN]), "n45": (-45, -1, [TAN]), "p135": (135, -1, [TAN]), "p225": (225, 1, [TAN])}}],
    "fig-tr-transformed": [
        {"curves": [S0, SIN(2, 1, 0, 0)], "points": {"hi": (90, 2, [SIN(2, 1, 0, 0)]), "lo": (270, -2, [SIN(2, 1, 0, 0)])}},
        {"curves": [S0, SIN(1, 2, 0, 0)], "points": {"hi": (45, 1, [SIN(1, 2, 0, 0)]), "lo": (135, -1, [SIN(1, 2, 0, 0)])}},
        {"curves": [S0, SIN(1, 1, -60, 0)], "points": {"hi": (150, 1, [SIN(1, 1, -60, 0)]), "lo": (330, -1, [SIN(1, 1, -60, 0)])}},
        {"curves": [S0, SIN(1, 1, 0, 1)], "points": {"hi": (90, 2, [SIN(1, 1, 0, 1)]), "lo": (270, 0, [SIN(1, 1, 0, 1)])}},
    ],
    # maxima of 3cos3x + 2 where 3x = 0, 360, 720; minima where 3x = 180, 540; midline crossings where 3x = 90, 270
    "fig-tr-reconstruct": [{"curves": [COS(3, 3, 0, 2)],
        "points": {"m0": (0, 5, [COS(3, 3, 0, 2)]), "m120": (120, 5, [COS(3, 3, 0, 2)]), "m240": (240, 5, [COS(3, 3, 0, 2)]),
                   "n60": (60, -1, [COS(3, 3, 0, 2)]), "n180": (180, -1, [COS(3, 3, 0, 2)]),
                   "z30": (30, 2, [COS(3, 3, 0, 2)]), "z90": (90, 2, [COS(3, 3, 0, 2)])}}],
    # sin 2x = 1/2: 2x = 30, 150, 390, 510
    "fig-tr-equation": [{"curves": [SIN(1, 2, 0, 0)],
        "points": {f"x{x}": (x, 0.5, [SIN(1, 2, 0, 0)]) for x in (15, 75, 195, 255)}}],
    # 2 sin^2 x + 3 sin x - 2 = (2 sin x - 1)(sin x + 2): sin x = 1/2 (30, 150) or -2 (impossible)
    "fig-tr-quadratic": [{"curves": [S0],
        "points": {"x30": (30, 0.5, [S0]), "x150": (150, 0.5, [S0]), "reject": (180, -2, [])}}],
    "fig-tr-inverse": [{"curves": [RS, AS],
        "points": {"s1": (pi / 6, 0.5, [RS]), "a1": (0.5, pi / 6, [AS]), "s2": (_h, 1, [RS]), "a2": (1, _h, [AS])}}],
    # h = 4 + 3 sin 30t: peaks at 30t = 90, 450; troughs at 270, 630; h = 5.5 when sin 30t = 1/2: 30t = 30, 150, 390, 510
    "fig-tr-model": [{"curves": [_m],
        "points": {"peak1": (3, 7, [_m]), "peak2": (15, 7, [_m]), "trough1": (9, 1, [_m]), "trough2": (21, 1, [_m]),
                   "c1": (1, 5.5, [_m]), "c2": (5, 5.5, [_m]), "c3": (13, 5.5, [_m]), "c4": (17, 5.5, [_m])},
        "shades": [(1, 5), (13, 17)]}],
    # review R1: y = 1 + 2 sin x: (0, 1), max 3 at 90, min -1 at 270
    "fig-tr-rev-r1": [{"curves": [SIN(2, 1, 0, 1)],
        "points": {"start": (0, 1, [SIN(2, 1, 0, 1)]), "max": (90, 3, [SIN(2, 1, 0, 1)]), "min": (270, -1, [SIN(2, 1, 0, 1)])}}],
}
