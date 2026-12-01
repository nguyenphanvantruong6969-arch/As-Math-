#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/05-Trigonometry.md (authoring helper, not run by the build).

    python3 scripts/figures_trig.py OUT_DIR [--apply Pure-Mathematics-1/05-Trigonometry.md]

Same workflow as figures_quadratics.py. Graphs are drawn from y = a f(bx + c) + d in degrees (the
radian-only inverse-trig figure says so); scripts/check_figures.py tests the finished note against
the hand-worked numbers in scripts/expect_trig.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arc, axes, circle, figure, func_curve, guide, label, legend, panel, point, region, cross,
                        splice, text_px, tick_labels, trig_curve)

SM, WK = "label label-sm", "label label-sm label-work"
PI, S3, S2 = math.pi, math.sqrt(3), math.sqrt(2)
DEG = [90, 180, 270, 360]


def f_unit_circle():
    """P = (cos 150, sin 150) = (-sqrt3/2, 1/2) on the unit circle; reference angle 30 degrees, quadrant 2."""
    fr = Frame((-1.6, 1.6), (-1.6, 1.6), (60, 30, 320, 320))
    px, py = -S3 / 2, 0.5
    body = "\n".join([
        axes(fr, xticks=[-1, 1], yticks=[-1, 1]),
        circle(fr, 0, 0, 1), arc(fr, 0, 0, 0.09, 0, 5 * PI / 6, "curve-2"),
        guide(fr, 0, 0, px, py, "dim"), guide(fr, px, py, px, 0), guide(fr, 0.0, 0, px, 0, "dim"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 1, 0, "point", "A"), point(fr, px, py, "point", "P"),
        point(fr, px, 0, "point-open", "F"),
        label(fr, px, py, "P(cos 150°, sin 150°)", SM, "end", -8, -8),
        label(fr, px, py / 2, "sin 150° = ½  (+)", WK, "end", -14, 4),
        label(fr, px / 2, 0, "cos 150° = −√3/2  (−)", WK, "middle", 0, 34),
        label(fr, 0.45, 0.28, "150°", SM, "start", 0, 0),
        label(fr, 1, 0, "A(1, 0)", SM, "start", 6, 16),
    ])
    return figure(
        "fig-tr-unit-circle", (460, 400),
        "The unit circle with the point P at an angle of 150 degrees, measured anticlockwise from the x-axis. P has x-coordinate "
        "minus root 3 over 2 and y-coordinate one half; a dashed vertical drops from P to the x-axis.",
        [panel(fr, body)],
        "<strong>On the unit circle, P(cos θ, sin θ).</strong> For 150° the reference angle is 180° − 150° = 30°, so |sin| = ½ "
        "and |cos| = √3/2; P is in the second quadrant, where sin is positive and cos is negative. Then sin 150° = ½, "
        "cos 150° = −√3/2 and tan 150° = sin/cos = −1/√3.")


def f_exact_triangles():
    """The two exact-value triangles: 30-60-90 (1, sqrt3, 2) and 45-45-90 (1, 1, sqrt2)."""
    f1 = Frame((-0.3, 2.3), (-0.3, 1.5), (40, 40, 260, 180))
    f2 = Frame((-0.3, 1.7), (-0.3, 1.5), (360, 40, 200, 180))
    p1 = "\n".join([
        guide(f1, 0, 0, S3, 0, "dim"), guide(f1, S3, 0, S3, 1, "dim"), guide(f1, 0, 0, S3, 1, "dim"),
        point(f1, 0, 0, "point-key", "O"), point(f1, S3, 0, "point", "A"), point(f1, S3, 1, "point", "B"),
        label(f1, S3 / 2, 0, "√3", SM, "middle", 0, 18), label(f1, S3, 0.5, "1", SM, "start", 8, 4),
        label(f1, S3 / 2, 0.5, "2", SM, "end", -4, -8), label(f1, 0, 0, "30°", WK, "start", 24, -6),
        label(f1, S3, 1, "60°", WK, "end", -6, 18),
        text_px(170, 40 + 180 + 28, "sin 30° = ½, cos 30° = √3/2, tan 30° = 1/√3", "label label-sm label-work", "middle"),
        text_px(170, 40 + 180 + 48, "sin 60° = √3/2, cos 60° = ½, tan 60° = √3", "label label-sm", "middle"),
    ])
    p2 = "\n".join([
        guide(f2, 0, 0, 1, 0, "dim"), guide(f2, 1, 0, 1, 1, "dim"), guide(f2, 0, 0, 1, 1, "dim"),
        point(f2, 0, 0, "point-key", "O"), point(f2, 1, 0, "point", "A"), point(f2, 1, 1, "point", "B"),
        label(f2, 0.5, 0, "1", SM, "middle", 0, 18), label(f2, 1, 0.5, "1", SM, "start", 8, 4),
        label(f2, 0.5, 0.5, "√2", SM, "end", -4, -8), label(f2, 0, 0, "45°", WK, "start", 22, -6),
        text_px(460, 40 + 180 + 28, "sin 45° = cos 45° = 1/√2", "label label-sm label-work", "middle"),
        text_px(460, 40 + 180 + 48, "tan 45° = 1", "label label-sm", "middle"),
    ])
    return figure(
        "fig-tr-exact-triangles", (620, 300),
        "Two right-angled triangles. The first has a 30 degree angle with opposite side 1, adjacent side root 3 and hypotenuse 2. "
        "The second is isosceles with legs 1 and hypotenuse root 2 and two 45 degree angles.",
        [panel(f1, p1, "half an equilateral triangle"), panel(f2, p2, "half a square")],
        "<strong>Where the exact values come from.</strong> Cut an equilateral triangle of side 2 in half to get 1, √3, 2 with "
        "angles 30° and 60°. Cut a square of side 1 along its diagonal to get 1, 1, √2 with two 45° angles. Read each "
        "ratio as opposite/hypotenuse, adjacent/hypotenuse or opposite/adjacent.", wide=True)


def f_sin_cos():
    """y = sin x and y = cos x on 0..360 degrees; they meet at 45 and 225 where both are +-1/sqrt2."""
    fr = Frame((-30, 390), (-1.5, 1.5), (60, 40, 560, 220))
    r = S2 / 2
    body = "\n".join([
        axes(fr, xticks=DEG, yticks=[-1, 1], xlabel="x°"),
        guide(fr, 0, 1, 360, 1), guide(fr, 0, -1, 360, -1),
        trig_curve(fr, "sin", 1, 1, 0, 0, 0, 360), trig_curve(fr, "cos", 1, 1, 0, 0, 0, 360, "curve-2"),
        point(fr, 90, 1, "point-key", "sin-max"), point(fr, 270, -1, "point-key", "sin-min"),
        point(fr, 0, 1, "point", "cos-max"), point(fr, 180, -1, "point", "cos-min"),
        point(fr, 45, r, "point", "meet-45"), point(fr, 225, -r, "point", "meet-225"),
        label(fr, 90, 1, "max of sin", SM, "start", 8, -8), label(fr, 270, -1, "min of sin", SM, "start", 8, 18),
        legend(80, 30, [("curve", "y = sin x", 70), ("curve-2", "y = cos x", 70)]),
    ])
    return figure(
        "fig-tr-sin-cos", (700, 320),
        "The graphs of y equals sin x in black and y equals cos x in blue for x from 0 to 360 degrees. Both oscillate between "
        "minus 1 and 1 with period 360 degrees. They cross at 45 degrees and 225 degrees.",
        [panel(fr, body)],
        "<strong>Same wave, shifted 90°.</strong> sin x starts at 0, peaks at 90° and troughs at 270°; cos x starts at its "
        "maximum 1 and troughs at 180°. Both stay between −1 and 1, and both repeat every 360°. They are equal where "
        "tan x = 1, i.e. x = 45° and 225°.", wide=True)


def f_tan():
    """y = tan x on -90..270 with asymptotes at -90, 90, 270 and period 180."""
    fr = Frame((-100, 280), (-4, 4), (60, 40, 560, 240))
    body = "\n".join([
        axes(fr, xticks=[90, 180], yticks=[-1, 1], xlabel="x°"),
        guide(fr, -90, -4, -90, 4), guide(fr, 90, -4, 90, 4), guide(fr, 270, -4, 270, 4),
        trig_curve(fr, "tan", 1, 1, 0, 0, -100, 280),
        point(fr, 45, 1, "point-key", "p45"), point(fr, -45, -1, "point", "n45"), point(fr, 135, -1, "point", "p135"),
        point(fr, 225, 1, "point", "p225"),
        label(fr, 45, 1, "(45°, 1)", SM, "start", 8, -8), label(fr, 135, -1, "(135°, −1)", SM, "start", 8, 18),
        label(fr, 90, 4, "asymptote x = 90°", SM, "start", 6, 14), label(fr, 270, 4, "x = 270°", SM, "start", 6, 14),
    ])
    return figure(
        "fig-tr-tan", (700, 340),
        "The graph of y equals tan x for x from minus 100 to 280 degrees. It has vertical asymptotes at minus 90, 90 and 270 degrees, "
        "passes through the origin and through (45, 1) and (225, 1), and repeats every 180 degrees.",
        [panel(fr, body)],
        "<strong>tan x = sin x / cos x blows up where cos x = 0.</strong> Hence asymptotes at 90° + 180°n. The curve rises "
        "through every period, passes through (0, 0), (45°, 1) and (135°, −1), has period 180° and takes every real value "
        "(no maximum or minimum).", wide=True)


def f_transformed():
    """y = sin x (dashed) under four single transformations."""
    specs = [
        (25, "y = 2 sin x", (2, 1, 0, 0), [(90, 2), (270, -2)], "stretch y × 2: amplitude 2"),
        (210, "y = sin 2x", (1, 2, 0, 0), [(45, 1), (135, -1)], "stretch x × ½: period 180°"),
        (395, "y = sin(x − 60°)", (1, 1, -60, 0), [(150, 1), (330, -1)], "translate right 60°"),
        (580, "y = sin x + 1", (1, 1, 0, 1), [(90, 2), (270, 0)], "translate up 1: midline y = 1"),
    ]
    panels = []
    for left, title, (a, b, c, d), (hi, lo), words in specs:
        fr = Frame((-20, 380), (-2.4, 2.4), (left, 52, 150, 150))
        body = "\n".join([
            axes(fr, xticks=[], yticks=[]),
            trig_curve(fr, "sin", 1, 1, 0, 0, 0, 360, "curve-3"), trig_curve(fr, "sin", a, b, c, d, 0, 360),
            point(fr, hi[0], hi[1], "point-key", "hi"), point(fr, lo[0], lo[1], "point-key", "lo"),
            text_px(left + 75, 52 + 150 + 26, words, "label label-sm label-work", "middle"),
            text_px(left + 75, 52 + 150 + 46, f"({hi[0]}°, {hi[1]}) and ({lo[0]}°, {lo[1]})".replace("-", "−"), "label label-sm", "middle"),
        ])
        panels.append(panel(fr, body, title))
    return figure(
        "fig-tr-transformed", (740, 290),
        "Four copies of the graph of sin x for 0 to 360 degrees with the original dashed. 2 sin x has maximum 2 at 90 degrees; sin 2x "
        "has maximum 1 at 45 degrees and period 180; sin of x minus 60 has its maximum at 150 degrees; sin x plus 1 has maximum 2 "
        "at 90 degrees and minimum 0 at 270 degrees.",
        panels,
        "<strong>Follow the first maximum and minimum.</strong> Dashed = y = sin x with maximum (90°, 1) and minimum (270°, −1). "
        "In y = a sin(bx + c) + d: |a| is the amplitude, 360°/b the period, d the midline height, and the maximum moves "
        "to the x with bx + c = 90°.", wide=True)


def f_reconstruct():
    """y = 3 cos 3x + 2: maxima 5 at 0, 120, 240; minima -1 at 60, 180; midline 2."""
    fr = Frame((-20, 380), (-2.5, 6.5), (60, 40, 560, 250))
    body = "\n".join([
        axes(fr, xticks=[60, 120, 180, 240, 300, 360], yticks=[-1, 2, 5], xlabel="x°"),
        guide(fr, 0, 2, 360, 2), guide(fr, 0, 5, 360, 5), guide(fr, 0, -1, 360, -1),
        trig_curve(fr, "cos", 3, 3, 0, 2, 0, 360),
        point(fr, 0, 5, "point-key", "m0"), point(fr, 120, 5, "point-key", "m120"), point(fr, 240, 5, "point-key", "m240"),
        point(fr, 60, -1, "point", "n60"), point(fr, 180, -1, "point", "n180"),
        point(fr, 30, 2, "point-open", "z30"), point(fr, 90, 2, "point-open", "z90"),
        label(fr, 125, 5, "maximum 5", SM, "start", 8, -8), label(fr, 185, -1, "minimum −1", SM, "start", 8, 18),
        label(fr, 0, 5, "period 120°", SM, "start", 8, -8),
    ])
    return figure(
        "fig-tr-reconstruct", (700, 360),
        "A cosine-shaped graph from x equals 0 to 360 degrees with maximum value 5 at 0, 120 and 240 degrees, minimum value minus 1 at "
        "60, 180 and 300 degrees, and midline y equals 2. It repeats every 120 degrees.",
        [panel(fr, body)],
        "<strong>Read a, b, c off the graph.</strong> Maximum 5, minimum −1: amplitude a = (5 − (−1))/2 = 3 and midline "
        "c = (5 + (−1))/2 = 2. Period 120° gives b = 360°/120° = 3. The graph starts at its maximum, so it is a cosine: "
        "y = 3 cos 3x + 2. Check a point: x = 30° gives 3 cos 90° + 2 = 2 ✓.", wide=True)


def f_equation():
    """sin 2x = 1/2 on 0 <= x <= 360: x = 15, 75, 195, 255."""
    fr = Frame((-20, 380), (-1.6, 1.6), (60, 40, 560, 230))
    pts = [15, 75, 195, 255]
    body = "\n".join([
        axes(fr, xticks=DEG, yticks=[-1, 1], xlabel="x°"),
        guide(fr, 0, 0.5, 360, 0.5),
        trig_curve(fr, "sin", 1, 2, 0, 0, 0, 360),
    ] + [point(fr, x, 0.5, "point-key", f"x{x}") for x in pts] + [
        label(fr, x, 0.5, f"{x}°", SM, "middle", 0, -10) for x in pts
    ] + [label(fr, 360, 0.5, "y = ½", WK, "end", 0, -22)])
    return figure(
        "fig-tr-equation", (700, 340),
        "The graph of y equals sin 2x for x from 0 to 360 degrees, which completes two full cycles, cut by the horizontal line "
        "y equals one half at four points: x equals 15, 75, 195 and 255 degrees.",
        [panel(fr, body)],
        "<strong>Count the solutions from the picture.</strong> sin 2x has period 180°, so on 0° ≤ x ≤ 360° it completes two "
        "cycles and the line y = ½ cuts it four times. Algebraically 2x = 30°, 150°, 390°, 510° (u = 2x runs over 0° to 720°) "
        "so x = 15°, 75°, 195°, 255°.", wide=True)


def f_quadratic():
    """2 sin^2 x + 3 sin x - 2 = (2 sin x - 1)(sin x + 2) = 0: sin x = 1/2 only."""
    fr = Frame((-20, 380), (-2.4, 1.6), (60, 40, 560, 240))
    body = "\n".join([
        axes(fr, xticks=DEG, yticks=[-1, 1], xlabel="x°"),
        guide(fr, 0, 0.5, 360, 0.5), guide(fr, 0, -2, 360, -2, "dim"),
        trig_curve(fr, "sin", 1, 1, 0, 0, 0, 360),
        point(fr, 30, 0.5, "point-key", "x30"), point(fr, 150, 0.5, "point-key", "x150"),
        cross(fr, 180, -2, "reject"),
        label(fr, 30, 0.5, "30°", SM, "end", -8, -8), label(fr, 150, 0.5, "150°", SM, "start", 8, -8),
        label(fr, 360, 0.5, "sin x = ½", WK, "end", 0, -22),
        label(fr, 360, -2, "sin x = −2: no real solution", SM, "end", 0, -10),
    ])
    return figure(
        "fig-tr-quadratic", (700, 360),
        "The graph of y equals sin x with two horizontal lines. The line y equals one half cuts the curve at 30 and 150 degrees. The "
        "line y equals minus 2 lies below the lowest point of the curve, so it never meets it; the crossed point marks it as rejected.",
        [panel(fr, body)],
        "<strong>Solve the quadratic, then ask the graph.</strong> 2 sin²x + 3 sin x − 2 = (2 sin x − 1)(sin x + 2) = 0, so "
        "sin x = ½ or sin x = −2. Since −1 ≤ sin x ≤ 1, the second is impossible: the line y = −2 never meets the curve. "
        "Only x = 30° and 150° remain in 0° ≤ x ≤ 360°.", wide=True)


def f_inverse():
    """y = sin x on [-pi/2, pi/2] and y = arcsin x on [-1, 1]: mirror images in y = x (radians)."""
    fr = Frame((-2, 2), (-2, 2), (60, 30, 320, 320))
    h = PI / 2
    body = "\n".join([
        axes(fr, xticks=[], yticks=[]),
        tick_labels(fr, [(h, "π/2"), (-h, "−π/2"), (1, "1"), (-1, "−1")], [(h, "π/2"), (-h, "−π/2"), (1, "1")]),
        guide(fr, -2, -2, 2, 2),
        trig_curve(fr, "sin", 1, 1, 0, 0, -h, h, "curve", deg=False),
        func_curve(fr, "asin:1", math.asin, -1, 1, "curve-2"),
        point(fr, PI / 6, 0.5, "point", "s1"), point(fr, 0.5, PI / 6, "point", "a1"),
        point(fr, h, 1, "point-key", "s2"), point(fr, 1, h, "point-key", "a2"),
        label(fr, 0.5, PI / 6, "(½, π/6)", SM, "start", 8, 18), label(fr, PI / 6, 0.5, "(π/6, ½)", SM, "start", 8, 16),
        label(fr, 1.0, 0.45, "y = sin x", WK, "start", 0, 0), label(fr, 0.1, 1.6, "y = sin⁻¹x", SM, "start", 0, 0),
    ])
    return figure(
        "fig-tr-inverse", (460, 400),
        "The graph of y equals sin x restricted to x between minus pi over 2 and pi over 2, with its inverse y equals the inverse sine "
        "of x for x between minus 1 and 1. The two curves are mirror images in the dashed line y equals x; the point "
        "(pi over 6, one half) becomes (one half, pi over 6).",
        [panel(fr, body)],
        "<strong>sin⁻¹ is sin on its principal range, reflected in y = x.</strong> sin is one-one on −π/2 ≤ x ≤ π/2, with range "
        "−1 ≤ y ≤ 1. So sin⁻¹ has domain −1 ≤ x ≤ 1 and range −π/2 ≤ y ≤ π/2 (−90° to 90°). Example: sin⁻¹(½) = π/6, "
        "never 5π/6.")


def f_model():
    """Depth h = 4 + 3 sin(30 t): maximum 7 at t = 3, min 1 at t = 9; h > 5.5 for 1 < t < 5 and 13 < t < 17."""
    fr = Frame((-2, 26), (-1, 8.5), (50, 40, 580, 210))
    cur = lambda t: 3 * math.sin(math.radians(30 * t)) + 4
    def band(a, b, n=60):
        return region(fr, [(a + (b - a) * i / n, cur(a + (b - a) * i / n)) for i in range(n + 1)])
    body = "\n".join([
        band(1, 5), band(13, 17),
        axes(fr, xticks=[3, 6, 9, 12, 15, 18, 21], yticks=[1, 4, 7], xlabel="t (hours)", ylabel="h (m)"),
        guide(fr, 0, 4, 24, 4), guide(fr, 0, 5.5, 24, 5.5),
        trig_curve(fr, "sin", 3, 30, 0, 4, 0, 24),
        point(fr, 3, 7, "point-key", "peak1"), point(fr, 15, 7, "point-key", "peak2"),
        point(fr, 9, 1, "point-key", "trough1"), point(fr, 21, 1, "point-key", "trough2"),
        point(fr, 1, 5.5, "point", "c1"), point(fr, 5, 5.5, "point", "c2"), point(fr, 13, 5.5, "point", "c3"), point(fr, 17, 5.5, "point", "c4"),
        label(fr, 3, 7, "high tide 7 m", SM, "start", 8, -6), label(fr, 9, 1, "low tide 1 m", SM, "start", 8, 18),
        label(fr, 24, 5.5, "h = 5.5", WK, "end", 0, -6),
    ])
    return figure(
        "fig-tr-model", (680, 330),
        "A tide model h equals 4 plus 3 sin(30t) over 24 hours. The depth oscillates between 1 and 7 metres every 12 hours. The "
        "regions where the depth is above 5.5 metres are shaded: from t equals 1 to 5 and from t equals 13 to 17.",
        [panel(fr, body)],
        "<strong>Model, then solve.</strong> h = 4 + 3 sin(30t°) has midline 4, amplitude 3 (so 1 ≤ h ≤ 7) and period "
        "360°/30° = 12 hours. For h &gt; 5.5: sin(30t°) &gt; ½, so 30° &lt; 30t° &lt; 150°, i.e. 1 &lt; t &lt; 5, and "
        "again 13 &lt; t &lt; 17 in the second cycle.", wide=True)


def f_rev_r1():
    """Review R1: y = 1 + 2 sin x on 0..360 degrees (max 3 at 90, min -1 at 270, through (0, 1))."""
    fr = Frame((-20, 380), (-2, 4), (50, 20, 400, 240))
    body = "\n".join([
        axes(fr, xticks=DEG, yticks=[-1, 1, 3]),
        guide(fr, 0, 3, 360, 3), guide(fr, 0, -1, 360, -1),
        trig_curve(fr, "sin", 2, 1, 0, 1, 0, 360),
        point(fr, 0, 1, "point", "start"), point(fr, 90, 3, "point", "max"), point(fr, 270, -1, "point", "min"),
    ])
    return figure(
        "fig-tr-rev-r1", (480, 300),
        "Part of the graph of y = a + b sin x for x from 0 to 360 degrees. It starts at (0, 1) going up, reaches a maximum "
        "of 3 at x = 90 and a minimum of minus 1 at x = 270, and is back at 1 at x = 360.",
        [panel(fr, body)],
        "<strong>Diagram for R1.</strong> Read the greatest and least values of y from the graph, then use "
        "max = a + b and min = a − b.")


FIGURES = {"unit_circle": f_unit_circle, "exact_triangles": f_exact_triangles, "sin_cos": f_sin_cos, "tan": f_tan,
           "transformed": f_transformed, "inverse": f_inverse, "equation": f_equation, "quadratic": f_quadratic,
           "reconstruct": f_reconstruct, "model": f_model, "rev_r1": f_rev_r1}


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
