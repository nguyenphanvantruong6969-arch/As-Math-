"""Hand-worked expectations for the figures in Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md (g = 10).

P(t): 2.5t up to 10 kW at t = 4 then 10 kW: work 20 + 60 = 80 kJ, mean 8 kW. P = Fv: 2 kN gives P = 2v; 24 kW gives F = 24/v kN, steady speed
where F = R = 2 kN is v = 12. m = 1000 kg: a = (24/v - 2): 4, 2, 1, 0 at v = 4, 6, 8, 12. Net force 500 N, m = 1000: KE(kJ) = 0.5 s, v^2 = s.
Hill (500 kg, sin 0.28 cos 0.96): weight 5000, normal 4800, F = 5000 x 0.28 + 200 = 1600 N, P = 1600 x 20 = 32 kW.
Crane: mgv = 200 x 10 x 0.5 = 1000 W useful, input 1250 W, waste 250 W. Used by scripts/check_figures.py.
"""
LN = lambda m, c: f"line:{m:g},{c:g}"
RAT = lambda a, b, c, d: f"rat:{a:g},{b:g},{c:g},{d:g}"

_F = RAT(0, 24, 1, 0)
_A = RAT(-2, 24, 1, 0)

EXPECT = {
    "fig-m9-power-time": [{"curves": [LN(2.5, 0), LN(0, 10)],
        "points": {"full": (4, 10, [LN(2.5, 0), LN(0, 10)]), "end": (10, 10, [LN(0, 10)])}, "shades": [(0, 4), (4, 10)]}],
    "fig-m9-pv": [
        {"curves": [LN(2, 0)], "points": {"c6": (6, 12, [LN(2, 0)]), "c12": (12, 24, [LN(2, 0)])}},
        {"curves": [_F, LN(0, 2)],
         "points": {"d4": (4, 6, [_F]), "vmax": (12, 2, [_F, LN(0, 2)]), "d24": (24, 1, [_F])}},
    ],
    "fig-m9-accel-speed": [{"curves": [_A],
        "points": {"a4": (4, 4, [_A]), "a6": (6, 2, [_A]), "a8": (8, 1, [_A]), "vmax": (12, 0, [_A])}}],
    "fig-m9-ke-distance": [{"curves": [LN(0.5, 0)], "points": {"s36": (36, 18, [LN(0.5, 0)]), "s100": (100, 50, [LN(0.5, 0)])}}],
    "fig-m9-hill": [{"curves": [], "points": {"car": (0, 0, [])},
        "arrows": [(0, 0, 0, -5), (0, 0, -1.344, 4.608), (0, 0, 1.536, 0.448), (0, 0, -0.192, -0.056)]}],
    "fig-m9-efficiency": [{"curves": [],
        "points": {"input": (1.6, 1250, []), "useful": (4.2, 1000, []), "waste": (5.6, 250, [])},
        "shades": [(1, 2.2), (3.6, 4.8), (5.0, 6.2)]}],
}
