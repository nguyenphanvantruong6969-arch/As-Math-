#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md (authoring helper, not run by the build).

    python3 scripts/figures_calcmotion.py OUT_DIR [--apply Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md]

Same workflow as figures_quadratics.py. The main example is s = t^3 - 6t^2 + 9t, v = 3t^2 - 12t + 9, a = 6t - 12;
shaded areas are polygons through the exact curve. Hand-worked values: scripts/expect_calcmotion.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, curve, figure, func_curve, guide, label, line_curve, panel, point, region, splice,
                        text_px)

SM, WK = "label label-sm", "label label-sm label-work"
S = [1, -6, 9, 0]
V = [3, -12, 9]
A = [6, -12]


def f_derivatives():
    """s = t^3 - 6t^2 + 9t, v = 3t^2 - 12t + 9, a = 6t - 12 on 0 <= t <= 4."""
    f1 = Frame((-0.5, 4.5), (-2, 6), (30, 56, 210, 220))
    f2 = Frame((-0.5, 4.5), (-5, 10), (265, 56, 210, 220))
    f3 = Frame((-0.5, 4.5), (-14, 14), (500, 56, 210, 220))
    p1 = "\n".join([axes(f1, xticks=[1, 2, 3, 4], yticks=[4], xlabel="t"), curve(f1, S, 0, 4.3),
        point(f1, 1, 4, "point-key", "peak"), point(f1, 3, 0, "point-key", "trough"), point(f1, 2, 2, "point-open", "infl"), point(f1, 4, 4, "point", "end"),
        label(f1, 1, 4, "s = 4", SM, "start", 8, -8), label(f1, 3, 0, "s = 0", SM, "start", 8, 18),
        text_px(135, 56 + 220 + 24, "s = t³ − 6t² + 9t", "label label-sm label-work", "middle")])
    p2 = "\n".join([axes(f2, xticks=[1, 2, 3, 4], yticks=[-3, 9], xlabel="t"), curve(f2, V, 0, 4.3),
        point(f2, 1, 0, "point-key", "rest1"), point(f2, 3, 0, "point-key", "rest3"), point(f2, 2, -3, "point", "vmin"), point(f2, 0, 9, "point", "v0"),
        label(f2, 2, -3, "min v = −3", SM, "middle", 0, 18),
        text_px(370, 56 + 220 + 24, "v = 3t² − 12t + 9 (gradient of s)", "label label-sm label-work", "middle")])
    p3 = "\n".join([axes(f3, xticks=[1, 2, 3, 4], yticks=[-12, 12], xlabel="t"), line_curve(f3, 6, -12, 0, 4.3),
        point(f3, 0, -12, "point", "a0"), point(f3, 2, 0, "point-key", "a-zero"), point(f3, 4, 12, "point", "a4"),
        label(f3, 2, 0, "a = 0 at t = 2", SM, "start", 8, -10),
        text_px(605, 56 + 220 + 24, "a = 6t − 12 (gradient of v)", "label label-sm label-work", "middle")])
    return figure(
        "fig-m6-derivatives", (740, 340),
        "Three graphs on the same time axis for 0 to 4 seconds: the displacement s equals t cubed minus 6t squared plus 9t, which rises to 4 at "
        "t equals 1, falls to 0 at t equals 3 and rises to 4 at t equals 4; its velocity 3t squared minus 12t plus 9, which is zero at t equals 1 "
        "and 3 with a minimum of minus 3 at t equals 2; and its acceleration 6t minus 12, a rising line that crosses zero at t equals 2.",
        [panel(f1, p1, "displacement"), panel(f2, p2, "velocity"), panel(f3, p3, "acceleration")],
        "<strong>Each graph is the gradient of the one before.</strong> v = ds/dt is zero where s has its turning points (t = 1, 3); "
        "a = dv/dt is zero where v is at its minimum (t = 2), which is also where s changes from bending down to bending up. "
        "Going right to left, integrate.", wide=True)


def f_constants():
    """Integrating a = 6t - 12 once and twice: v = 3t^2 - 12t + C, s = t^3 - 6t^2 + 9t + D; the conditions fix C = 9 and D = 0."""
    f1 = Frame((-0.5, 4.5), (-8, 22), (40, 56, 300, 260))
    f2 = Frame((-0.5, 4.5), (-6, 10), (400, 56, 300, 260))
    p1 = "\n".join([axes(f1, xticks=[1, 2, 3, 4], yticks=[9], xlabel="t"), curve(f1, [3, -12, 3], 0, 4.3, "curve-3"),
        curve(f1, [3, -12, 9], 0, 4.3), curve(f1, [3, -12, 15], 0, 3.2, "curve-3"),
        point(f1, 0, 9, "point-key", "given"), label(f1, 0, 9, "v(0) = 9 fixes C = 9", WK, "start", 10, -10),
        text_px(190, 56 + 260 + 24, "dashed: C = 3 and C = 15; all share a = 6t − 12", "label label-sm", "middle")])
    p2 = "\n".join([axes(f2, xticks=[1, 2, 3, 4], yticks=[-2, 2], xlabel="t"), curve(f2, [1, -6, 9, -2], 0, 4.2, "curve-3"),
        curve(f2, [1, -6, 9, 0], 0, 4.2), curve(f2, [1, -6, 9, 2], 0, 4.2, "curve-3"),
        point(f2, 0, 0, "point-key", "origin"), label(f2, 0, 0, "s(0) = 0 fixes D = 0", WK, "start", 10, 40),
        text_px(550, 56 + 260 + 24, "dashed: D = −2 and D = 2; all share v = 3t² − 12t + 9", "label label-sm", "middle")])
    return figure(
        "fig-m6-constants", (740, 380),
        "Left: three velocity curves 3t squared minus 12t plus C for C equal to 3, 9 and 15, vertical shifts of each other; the condition that "
        "v is 9 at t equals 0 picks C equal to 9. Right: three displacement curves with constants minus 2, 0 and 2; the condition s equals 0 at "
        "t equals 0 picks the middle one.",
        [panel(f1, p1, "integrate a to get v"), panel(f2, p2, "integrate v to get s")],
        "<strong>Every integration brings a constant; the starting conditions fix it.</strong> a = 6t − 12 gives v = 3t² − 12t + C. "
        "“Initial velocity 9” gives C = 9. Integrating again, s = t³ − 6t² + 9t + D, and “starts at O” gives D = 0. Different "
        "conditions give a different curve with the same shape.", wide=True)


def f_rest_turn():
    """v = 3t^2 - 12t + 9 on 0..4: areas +4, -4, +4: displacement 4, distance 12."""
    fr = Frame((-0.5, 4.5), (-5, 10), (60, 40, 440, 300))
    def pts(a, b, n=50):
        return [(a + (b - a) * i / n, 3 * (a + (b - a) * i / n) ** 2 - 12 * (a + (b - a) * i / n) + 9) for i in range(n + 1)]
    body = "\n".join([
        region(fr, pts(0, 1)), region(fr, pts(1, 3), "shade-2"), region(fr, pts(3, 4)),
        axes(fr, xticks=[1, 2, 3, 4], yticks=[-3, 9], xlabel="t (s)", ylabel="v (m/s)"), curve(fr, V, 0, 4.3),
        point(fr, 1, 0, "point-key", "rest1"), point(fr, 3, 0, "point-key", "rest3"), point(fr, 0, 9, "point", "v0"),
        point(fr, 4, 9, "point", "v4"), point(fr, 2, -3, "point", "vmin"),
        label(fr, 0.3, 2, "+4", WK, "middle", 0, 0), label(fr, 2, -1.8, "−4", WK, "middle", 0, 0), label(fr, 3.7, 2, "+4", WK, "middle", 0, 0)])
    return figure(
        "fig-m6-rest-turn", (560, 400),
        "The velocity graph v equals 3t squared minus 12t plus 9 for 0 to 4 seconds, crossing zero at t equals 1 and t equals 3. The three "
        "enclosed areas are plus 4 (0 to 1), minus 4 (1 to 3) and plus 4 (3 to 4).",
        [panel(fr, body)],
        "<strong>Find every rest point, integrate each piece, then add the sizes.</strong> v = 3(t − 1)(t − 3) is zero at t = 1 and 3. "
        "∫₀¹ v dt = 4, ∫₁³ v dt = −4, ∫₃⁴ v dt = 4. Displacement = 4 − 4 + 4 = 4 m; total distance = 4 + 4 + 4 = 12 m. "
        "A single integral from 0 to 4 would give only the displacement.")


def f_max_v():
    """v = 12t - 3t^2 on 0..4: a = 12 - 6t = 0 at t = 2, maximum v = 12; s = 6t^2 - t^3 gives 32 m."""
    f1 = Frame((-0.5, 4.5), (-2, 14), (40, 56, 300, 260))
    f2 = Frame((-0.5, 4.5), (-14, 14), (400, 56, 300, 260))
    p1 = "\n".join([axes(f1, xticks=[2, 4], yticks=[12], xlabel="t"), guide(f1, 2, 0, 2, 12), guide(f1, 0, 12, 2, 12),
        curve(f1, [-3, 12, 0], 0, 4), point(f1, 2, 12, "point-key", "vmax"), point(f1, 4, 0, "point", "vend"),
        label(f1, 2, 12, "maximum v = 12", WK, "start", 10, -8),
        text_px(190, 56 + 260 + 24, "v = 12t − 3t²", "label label-sm label-work", "middle")])
    p2 = "\n".join([axes(f2, xticks=[2, 4], yticks=[-12, 12], xlabel="t"), line_curve(f2, -6, 12, 0, 4.4),
        point(f2, 0, 12, "point", "a0"), point(f2, 2, 0, "point-key", "azero"), point(f2, 4, -12, "point", "a4"),
        label(f2, 2, 0, "a = 0 at t = 2", SM, "start", 8, -10),
        text_px(550, 56 + 260 + 24, "a = 12 − 6t: positive then negative", "label label-sm label-work", "middle")])
    return figure(
        "fig-m6-max-v", (740, 380),
        "Left: the velocity v equals 12t minus 3t squared for 0 to 4 s, rising to a maximum of 12 at t equals 2 and returning to 0 at t equals 4. "
        "Right: its acceleration 12 minus 6t, a falling line that crosses zero at t equals 2, where the velocity is greatest.",
        [panel(f1, p1, "velocity"), panel(f2, p2, "acceleration")],
        "<strong>Maximum velocity where a = 0.</strong> a = dv/dt = 12 − 6t = 0 gives t = 2; a changes from positive to negative there, so "
        "it is a maximum: v = 24 − 12 = 12 m/s. Check the end values too (v = 0 at both t = 0 and t = 4).", wide=True)


def f_area():
    """The displacement is the area under v = 12t - 3t^2: 32 m, so the mean velocity over 4 s is 8 m/s."""
    fr = Frame((-0.5, 4.5), (-2, 14), (60, 40, 440, 300))
    pts = [(4 * i / 60, 12 * (4 * i / 60) - 3 * (4 * i / 60) ** 2) for i in range(61)]
    body = "\n".join([
        region(fr, pts), axes(fr, xticks=[2, 4], yticks=[8, 12], xlabel="t (s)", ylabel="v (m/s)"), guide(fr, 0, 8, 4, 8),
        curve(fr, [-3, 12, 0], 0, 4), line_curve(fr, 0, 8, 0, 4, "curve-3"),
        point(fr, 2, 12, "point-key", "vmax"), point(fr, 4, 0, "point", "vend"),
        label(fr, 2, 5, "area = ∫₀⁴ (12t − 3t²) dt = 32", WK, "middle", 0, 0), label(fr, 4.3, 8, "mean v = 32/4 = 8", SM, "end", 0, -8)])
    return figure(
        "fig-m6-area", (560, 400),
        "The velocity graph v equals 12t minus 3t squared from t equals 0 to 4, with the area under it shaded and equal to 32 m. A dashed "
        "horizontal line at 8 m/s marks the mean velocity over the four seconds.",
        [panel(fr, body)],
        "<strong>Displacement = area = ∫ v dt.</strong> s = ∫(12t − 3t²) dt = 6t² − t³, so s(4) − s(0) = 96 − 64 = 32 m. "
        "Dividing by the time gives the average velocity 32/4 = 8 m/s, less than the maximum 12.")


def f_fractional():
    """v = 6 t^(1/2), s = 4 t^(3/2): v = 12 at t = 4 (s = 32); v = 18 at t = 9 (s = 108); a = 3 t^(-1/2)."""
    f1 = Frame((-0.5, 10), (-2, 22), (40, 56, 300, 260))
    f2 = Frame((-0.5, 10), (-10, 120), (400, 56, 300, 260))
    p1 = "\n".join([axes(f1, xticks=[1, 4, 9], yticks=[6, 12, 18], xlabel="t"),
        func_curve(f1, "pow:6,0.5", lambda t: 6 * t ** 0.5, 0.2, 9.8),
        point(f1, 1, 6, "point", "v1"), point(f1, 4, 12, "point-key", "v4"), point(f1, 9, 18, "point", "v9"),
        label(f1, 4, 12, "v = 12 when t = 4", WK, "start", 10, 20), label(f1, 9, 18, "(9, 18)", SM, "end", -8, -8),
        text_px(190, 56 + 260 + 24, "v = 6t^(1/2)", "label label-sm label-work", "middle")])
    p2 = "\n".join([axes(f2, xticks=[1, 4, 9], yticks=[32, 108], xlabel="t"),
        func_curve(f2, "pow:4,1.5", lambda t: 4 * t ** 1.5, 0.2, 9.8),
        point(f2, 1, 4, "point", "s1"), point(f2, 4, 32, "point-key", "s4"), point(f2, 9, 108, "point", "s9"),
        label(f2, 4, 32, "s = 32 when t = 4", WK, "start", 10, 20), label(f2, 9, 108, "(9, 108)", SM, "end", -8, -8),
        text_px(550, 56 + 260 + 24, "s = 4t^(3/2)", "label label-sm label-work", "middle")])
    return figure(
        "fig-m6-fractional", (740, 380),
        "Left: the velocity v equals 6 times the square root of t, rising steeply at first and then more slowly through (1, 6), (4, 12) and "
        "(9, 18). Right: the displacement s equals 4 times t to the power 3 over 2, through (1, 4), (4, 32) and (9, 108).",
        [panel(f1, p1, "velocity"), panel(f2, p2, "displacement")],
        "<strong>Fractional powers: integrate with the power rule, then solve for the time.</strong> v = 6t^(1/2) integrates to "
        "s = 6 × t^(3/2)/(3/2) = 4t^(3/2) (s = 0 at t = 0), and differentiates to a = 3t^(−1/2). Condition times: v = 12 "
        "gives √t = 2, t = 4 (s = 32); a = 1 gives √t = 3, t = 9.", wide=True)


def f_meet():
    """s_A = t^2, s_B = 12t - t^2: they meet at t = 6 (36 m) but have equal velocity (6 m/s) at t = 3."""
    fr = Frame((-0.5, 7.5), (-5, 50), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[3, 6], yticks=[9, 27, 36], xlabel="t (s)", ylabel="s (m)"), guide(fr, 3, 0, 3, 27), guide(fr, 6, 0, 6, 36),
        curve(fr, [1, 0, 0], 0, 7), curve(fr, [-1, 12, 0], 0, 7, "curve-2"),
        line_curve(fr, 6, -9, 1.8, 4.2, "curve-3"), line_curve(fr, 6, 9, 1.8, 4.2, "curve-3"),
        point(fr, 3, 9, "point", "A3"), point(fr, 3, 27, "point", "B3"), point(fr, 6, 36, "point-key", "meet"),
        label(fr, 3, 9, "A: v = 6", SM, "start", 10, 18), label(fr, 3, 27, "B: v = 6, 18 m ahead", SM, "end", -10, -14),
        label(fr, 6, 36, "meet at t = 6, s = 36", WK, "start", 10, 22), label(fr, 6.5, 44, "A: s = t²", SM, "end", 0, 0), label(fr, 1, 14, "B: s = 12t − t²", SM, "start", 0, 0)])
    return figure(
        "fig-m6-meet", (560, 430),
        "The displacement–time graphs of two particles on one clock: A with s equal to t squared in black and B with s equal to 12t minus t "
        "squared in blue. They are together at the start and again at t equals 6 where both are at 36 m. At t equals 3 the dashed tangents "
        "are parallel, both with gradient 6, so their velocities are equal, and B is 18 m ahead.",
        [panel(fr, body)],
        "<strong>Meeting and equal velocities are different conditions.</strong> Same position: t² = 12t − t² gives t = 0 or 6. Same velocity: "
        "2t = 12 − 2t gives t = 3 (v = 6 for both), the moment the gap 12t − 2t² is greatest, 18 m.")


FIGURES = {"derivatives": f_derivatives, "constants": f_constants, "max_v": f_max_v, "rest_turn": f_rest_turn,
           "area": f_area, "fractional": f_fractional, "meet": f_meet}


def main(out_dir, apply_to=None):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    css = (Path(__file__).resolve().parent / "study_theme.css").read_text(encoding="utf-8")
    page = ["<!doctype html><meta charset='utf-8'><title>preview</title>",
            "<style>", css, "body{padding:20px;max-width:860px;margin:0 auto}</style><body>"]
    blocks = {}
    for name, fn in FIGURES.items():
        block = fn()
        blocks[re.search(r'id="([^"]+)"', block).group(1)] = block
        (out / f"{name}.html").write_text(block + "\n", encoding="utf-8")
        page.append(block)
        print(f"{name}: {len(block)} chars")
    (out / "preview.html").write_text("\n".join(page), encoding="utf-8")
    if apply_to:
        splice(apply_to, blocks)
        print(f"replaced {len(blocks)} figures in {apply_to}")


if __name__ == "__main__":
    args = sys.argv[1:]
    apply_to = None
    if "--apply" in args:
        i = args.index("--apply")
        apply_to = args[i + 1]
        del args[i:i + 2]
    main(args[0] if args else "figures_out", apply_to)
