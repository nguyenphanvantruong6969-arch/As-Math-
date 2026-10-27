#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/01-Quadratics.md (authoring helper, not run by the build).

    python3 scripts/figures_quadratics.py OUT_DIR [--apply Pure-Mathematics-1/01-Quadratics.md]

writes one `<figure class="graph">` snippet per figure (OUT_DIR/<name>.html) plus
OUT_DIR/preview.html, which loads scripts/study_theme.css so the figures can be
screenshotted on their own. Each snippet is pasted into the Markdown note; run
scripts/check_figures.py on the note afterwards to test the pictures against
their equations. With --apply, each figure already in the note is replaced in place by its
freshly drawn version (use this after changing a figure; paste a new figure in by hand once).

Every curve is computed from the equation printed in its caption. Windows,
points and shading are chosen so the key points (roots, vertex, intercepts,
intersections) land on grid positions that check_figures.py recomputes.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arrow, axes, cross, curve, figure, guide, label, legend,
                        line_curve, panel, point, segment, shade_between, splice, tag, text_px)

R2 = math.sqrt(2)
R3 = math.sqrt(3)


def f_completed_square():
    """2x^2 - 12x + 7 = 2(x - 3)^2 - 11, beside its parent y = 2x^2."""
    fr = Frame((-1, 7), (-14, 16), (54, 58, 470, 318))
    c = [2, -12, 7]
    body = "\n".join([
        axes(fr, xticks=[1, 2, 4, 5, 6], yticks=[10]),
        guide(fr, 3, -14, 3, 16),
        guide(fr, -1, -11, 3, -11),
        curve(fr, [2, 0, 0], -1, 7, "curve-3"),
        curve(fr, c, cls="curve"),
        point(fr, 0, 0, "point-open", "parent-vertex"),
        point(fr, 0, 7, "point", "y-intercept"),
        point(fr, 3 - math.sqrt(5.5), 0, "point", "root-left"),
        point(fr, 3 + math.sqrt(5.5), 0, "point", "root-right"),
        point(fr, 3, -11, "point-key", "vertex"),
        label(fr, 0, 7, "(0, 7)", dx=9, dy=-9),
        label(fr, 3, -11, "vertex (3, −11)", "label label-work", "middle", dy=26),
        label(fr, -1, -11, "least value −11", "label label-sm label-work", "start", dx=4, dy=-7),
        label(fr, 3, 16, "axis of symmetry x = 3", "label label-sm", "start", dx=9, dy=-1),
        label(fr, 3, 0, "roots 3 ± √(11/2)", "label label-sm", "middle", dy=42),
    ])
    leg = legend(54, 22, [("curve", "y = 2x² − 12x + 7 = 2(x − 3)² − 11", 270),
                          ("curve-3", "y = 2x²", 60)])
    return figure(
        "fig-quad-complete-square", (580, 392),
        "Graph of y = 2x squared minus 12x plus 7, a u-shaped parabola with its vertex at (3, minus 11) on the axis of "
        "symmetry x = 3, drawn beside the dashed parent curve y = 2x squared whose vertex is at the origin.",
        [panel(fr, body), leg],
        "<strong>Completing the square moves the vertex.</strong> The dashed curve y = 2x² has its turning point at "
        "the origin; the completed square 2(x − 3)² − 11 slides it right 3 and down 11, so the least value "
        "is −11 and it occurs at x = 3.")


def f_formula():
    """x^2 - 6x + 7: both roots sit sqrt(disc)/2a either side of the axis x = -b/2a."""
    fr = Frame((-1, 7), (-4, 7.5), (54, 58, 470, 300))
    c = [1, -6, 7]
    rl, rr = 3 - R2, 3 + R2
    dy = 0.85
    body = "\n".join([
        axes(fr, xticks=[-1, 1, 2, 4, 5, 6], yticks=[]),
        guide(fr, 3, -4, 3, 7.5),
        curve(fr, c),
        # dimension lines: from the axis out to each root, one level above the x-axis
        guide(fr, 3, dy, rr, dy, "dim"), guide(fr, rl, dy, 3, dy, "dim"),
        guide(fr, rr, dy - 0.25, rr, dy + 0.25, "dim"), guide(fr, rl, dy - 0.25, rl, dy + 0.25, "dim"),
        guide(fr, 3, dy - 0.25, 3, dy + 0.25, "dim"),
        point(fr, rl, 0, "point", "root-left"),
        point(fr, rr, 0, "point", "root-right"),
        point(fr, 3, -2, "point-key", "vertex"),
        label(fr, (3 + rr) / 2, dy, "√Δ ÷ 2a = √2", "label label-sm label-work", "middle", dy=-9),
        label(fr, (rl + 3) / 2, dy, "√Δ ÷ 2a = √2", "label label-sm label-work", "middle", dy=-9),
        label(fr, 3, 7.5, "axis x = −b ÷ 2a = 3", "label label-sm", "start", dx=9, dy=2),
        label(fr, 3, -2, "vertex (3, −2)", "label", "middle", dy=26),
        label(fr, rl, 0, "3 − √2", "label label-sm", "middle", dy=36),
        label(fr, rr, 0, "3 + √2", "label label-sm", "middle", dy=36),
    ])
    leg = legend(54, 22, [("curve", "y = x² − 6x + 7   (a = 1, b = −6, c = 7, Δ = 8)", 330)])
    return figure(
        "fig-quad-formula", (580, 392),
        "Graph of y = x squared minus 6x plus 7 with its axis of symmetry x = 3. The two roots, 3 minus root 2 and 3 plus "
        "root 2, lie the same distance either side of the axis.",
        [panel(fr, body), leg],
        "<strong>What the quadratic formula says, as a picture.</strong> The formula x = −b ÷ 2a ± √Δ ÷ 2a "
        "starts at the axis of symmetry and steps out the same distance in both directions. When Δ = 0 the step has "
        "length 0 and the two roots meet at the vertex.")


def f_discriminant():
    """y = x^2 - 4x + c for c = 1, 4, 7: the three discriminant cases against the x-axis."""
    wins = [(40, 1, "Δ > 0: two roots"), (270, 4, "Δ = 0: one repeated root"), (500, 7, "Δ < 0: no real roots")]
    panels = []
    notes = {1: ("y = x² − 4x + 1", "Δ = 16 − 4 = 12", "crosses at x = 2 ± √3"),
             4: ("y = x² − 4x + 4", "Δ = 16 − 16 = 0", "touches at x = 2"),
             7: ("y = x² − 4x + 7", "Δ = 16 − 28 = −12", "never reaches the axis")}
    for left, cc, title in wins:
        fr = Frame((-0.5, 4.5), (-4, 10), (left, 56, 200, 215))
        parts = [guide(fr, 2, -4, 2, 10), axes(fr, xticks=[1, 2, 3, 4], yticks=[]), curve(fr, [1, -4, cc])]
        if cc == 1:
            parts += [point(fr, 2 - R3, 0, "point", "root-left"), point(fr, 2 + R3, 0, "point", "root-right"),
                      point(fr, 2, -3, "point-key", "vertex")]
        elif cc == 4:
            parts += [point(fr, 2, 0, "point-key", "vertex")]
        else:
            parts += [guide(fr, 2, 3, 2, 0, "dim"), point(fr, 2, 3, "point-key", "vertex")]
        eq, dl, res = notes[cc]
        parts += [text_px(left + 100, 56 + 215 + 34, eq, "label", "middle"),
                  text_px(left + 100, 56 + 215 + 54, dl, "label label-sm label-work", "middle"),
                  text_px(left + 100, 56 + 215 + 74, res, "label label-sm", "middle")]
        panels.append(panel(fr, "\n".join(parts), title))
    return figure(
        "fig-quad-discriminant", (740, 366),
        "Three parabolas y = x squared minus 4x plus c. With c = 1 the discriminant is positive and the curve crosses the "
        "x-axis twice; with c = 4 it is zero and the vertex touches the axis; with c = 7 it is negative and the curve stays "
        "above the axis.",
        panels,
        "<strong>The sign of Δ decides how the curve meets the x-axis.</strong> Same shape and same axis of symmetry "
        "x = 2 each time; only c changes, which lifts the curve and moves the vertex from below the axis (Δ > 0), "
        "onto it (Δ = 0), to above it (Δ < 0).", wide=True)


def f_sketch():
    """y = x^2 - 2x - 3 with every feature a sketch needs."""
    fr = Frame((-2.5, 4.5), (-6.2, 6), (54, 30, 470, 312))
    c = [1, -2, -3]
    body = "\n".join([
        axes(fr, xticks=[], yticks=[]),
        guide(fr, 1, -6.2, 1, 6),
        curve(fr, c),
        point(fr, -1, 0, "point", "root-left"),
        point(fr, 3, 0, "point", "root-right"),
        point(fr, 1, -4, "point-key", "vertex"),
        point(fr, 0, -3, "point-key", "y-intercept"),
        point(fr, 2, -3, "point-open", "mirror"),
        label(fr, -1, 0, "(−1, 0)", "label", "end", dx=-4, dy=24),
        label(fr, 3, 0, "(3, 0)", "label", "start", dx=4, dy=24),
        label(fr, 1, 0, "roots: set y = 0", "label label-sm label-check", "middle", dy=24),
        label(fr, 0, -3, "y-intercept (0, −3)", "label", "end", dx=-11, dy=5),
        label(fr, 0, -3, "set x = 0", "label label-sm label-check", "end", dx=-11, dy=22),
        label(fr, 2, -3, "mirror image (2, −3)", "label label-sm label-mute", "start", dx=11, dy=5),
        label(fr, 1, -4, "vertex (1, −4)", "label label-work", "middle", dy=26),
        label(fr, 1, -4, "complete the square", "label label-sm label-check", "middle", dy=44),
        label(fr, 1, 6, "axis x = 1", "label label-sm", "start", dx=9, dy=-2),
    ])
    return figure(
        "fig-quad-sketch", (580, 362),
        "Graph of y = x squared minus 2x minus 3 labelled with its roots (minus 1, 0) and (3, 0), its y-intercept (0, minus 3), "
        "its vertex (1, minus 4) and its dashed axis of symmetry x = 1.",
        [panel(fr, body)],
        "<strong>Everything a sketch of y = x² − 2x − 3 needs.</strong> u-shaped because a = 1 is positive; "
        "y-intercept from x = 0; roots from y = 0; vertex from the completed square (x − 1)² − 4. "
        "The y-intercept's mirror image across the axis is a free extra point.")


def f_inequality_shapes():
    """The same two roots with a > 0 and a < 0: outside/between swap."""
    panels = []
    specs = [(50, [1, -1, -12], "a > 0: u-shaped", "x² − x − 12 > 0", "x < −3  or  x > 4", True),
             (400, [-1, 1, 12], "a < 0: n-shaped", "−x² + x + 12 > 0", "−3 < x < 4", False)]
    for left, c, title, ineq, ans, outside in specs:
        fr = Frame((-5, 6), (-14, 14), (left, 56, 280, 215))
        parts = [axes(fr, xticks=[-3, 4], yticks=[])]
        if outside:
            parts += [shade_between(fr, c, [0], -5, -3), shade_between(fr, c, [0], 4, 6),
                      segment(fr, -5, 0, -3, 0), segment(fr, 4, 0, 6, 0)]
        else:
            parts += [shade_between(fr, c, [0], -3, 4), segment(fr, -3, 0, 4, 0)]
        parts += [curve(fr, c), point(fr, -3, 0, "point-open", "root-left"), point(fr, 4, 0, "point-open", "root-right"),
                  text_px(left + 140, 56 + 215 + 36, ineq, "label", "middle"),
                  text_px(left + 140, 56 + 215 + 58, ans, "label label-set", "middle")]
        panels.append(panel(fr, "\n".join(parts), title))
    return figure(
        "fig-quad-inequality-shape", (730, 352),
        "Two parabolas with the same roots, minus 3 and 4. The u-shaped x squared minus x minus 12 is above the x-axis outside "
        "the roots; the n-shaped minus x squared plus x plus 12 is above the x-axis between the roots.",
        panels,
        "<strong>Sketch, don't memorise.</strong> Same roots, opposite shapes. For “> 0” you want the "
        "shaded part of the curve above the axis: outside the roots when a > 0, between them when a < 0. "
        "The coloured stretch of the x-axis is the answer.", wide=True)


def f_simultaneous():
    """y = x^2 - 1 and y = x + 1 meet at (-1, 0) and (2, 3); the line is above the curve between."""
    fr = Frame((-2.5, 3.5), (-3, 8), (54, 58, 470, 300))
    cv, ln = [1, 0, -1], [1, 1]
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3], yticks=[]),
        shade_between(fr, ln, cv, -1, 2),
        curve(fr, cv),
        line_curve(fr, 1, 1, cls="curve-2"),
        point(fr, -1, 0, "point-key", "A"),
        point(fr, 2, 3, "point-key", "B"),
        label(fr, -1, 0, "(−1, 0)", "label", "middle", dy=46),
        label(fr, 2, 3, "(2, 3)", "label", "start", dx=11, dy=20),
        label(fr, 3.4, -1.5, "shaded: line above curve,", "label label-sm label-set", "end"),
        label(fr, 3.4, -2.15, "−1 ≤ x ≤ 2", "label label-sm label-set", "end"),
    ])
    leg = legend(54, 22, [("curve", "y = x² − 1", 80), ("curve-2", "y = x + 1", 70)])
    return figure(
        "fig-quad-simultaneous", (580, 392),
        "The parabola y = x squared minus 1 and the straight line y = x plus 1 cross at the points (minus 1, 0) and (2, 3); "
        "the region between them, where the line is above the curve, is shaded.",
        [panel(fr, body), leg],
        "<strong>Simultaneous equations are intersections.</strong> Solving x² − 1 = x + 1 gives the two "
        "x-values where the line and curve meet. Read the other way, the shaded stretch −1 ≤ x ≤ 2 "
        "answers the inequality x + 1 ≥ x² − 1.")


def f_hidden():
    """6u^2 + u - 1 = 0 with u = sqrt(x) (u >= 0 only), and x^4 - 5x^2 + 4 = 0."""
    fl = Frame((-1, 1), (-2, 4), (48, 56, 300, 215))
    left = "\n".join([
        axes(fl, xticks=[], yticks=[], xlabel="u", ylabel=""),
        shade_between(fl, [4], [-2], -1, 0, "shade-2"),
        curve(fl, [6, 1, -1]),
        cross(fl, -0.5, 0, "reject"),
        point(fl, 1 / 3, 0, "point-ok", "accept"),
        label(fl, -0.5, 0, "u = −1/2", "label label-sm label-work", "middle", dx=-22, dy=26),
        label(fl, -0.5, 0, "rejected", "label label-sm label-work", "middle", dx=-22, dy=43),
        label(fl, 1 / 3, 0, "u = 1/3", "label label-sm label-check", "start", dx=-2, dy=26),
        label(fl, 1 / 3, 0, "kept", "label label-sm label-check", "start", dx=-2, dy=43),
        label(fl, -0.32, 2.7, "u < 0", "label label-sm label-work", "middle"),
        label(fl, -0.32, 2.15, "impossible", "label label-sm label-work", "middle"),
        label(fl, 0.06, 3.6, "y = 6u² + u − 1", "label label-sm", "start", dx=0),
    ])
    fr = Frame((-2.6, 2.6), (-3, 6), (398, 56, 300, 215))
    right = "\n".join([
        axes(fr, xticks=[], yticks=[]),
        curve(fr, [1, 0, -5, 0, 4]),
        point(fr, -2, 0, "point-ok", "x-2"), point(fr, -1, 0, "point-ok", "x-1"),
        point(fr, 1, 0, "point-ok", "x1"), point(fr, 2, 0, "point-ok", "x2"),
        label(fr, -2, 0, "−2", "label label-sm", "end", dx=-6, dy=20), label(fr, -1, 0, "−1", "label label-sm", "start", dx=6, dy=20),
        label(fr, 1, 0, "1", "label label-sm", "end", dx=-6, dy=20), label(fr, 2, 0, "2", "label label-sm", "start", dx=6, dy=20),
    ])
    return figure(
        "fig-quad-hidden", (740, 340),
        "Left: the parabola y = 6u squared plus u minus 1 in the variable u, with the region u less than 0 shaded as impossible "
        "because u is a square root; its root at u = minus a half is crossed out and its root at u = one third is kept. "
        "Right: the graph of y = x to the fourth minus 5x squared plus 4, crossing the x-axis at x = minus 2, minus 1, 1 and 2.",
        [panel(fl, left, "Solve 6u² + u − 1 = 0, where u = √x"),
         panel(fr, right, "Solve x⁴ − 5x² + 4 = 0, where u = x²")],
        "<strong>A substitution comes with a domain.</strong> Left: 6x + √x − 1 = 0 becomes a quadratic in "
        "u = √x; the root u = −1/2 lies in the shaded impossible zone, so only u = 1/3 survives (x = 1/9). "
        "Right: u = 4 and u = 1 are both allowed for u = x², and each gives two x-values, so the quartic crosses the "
        "axis four times.", wide=True)


def f_method_map():
    """One parabola, four questions, four methods (beside Workflow A)."""
    fr = Frame((-1, 7), (-6, 8), (54, 30, 470, 310))
    cv = [1, -6, 5]
    body = "\n".join([
        axes(fr, xticks=[1, 5], yticks=[]),
        shade_between(fr, [0], cv, 1, 5),
        line_curve(fr, 0, -2, cls="curve-2"),
        curve(fr, cv),
        point(fr, 1, 0, "point", "root-left"),
        point(fr, 5, 0, "point", "root-right"),
        point(fr, 3, -4, "point-key", "vertex"),
        point(fr, 3 - R2, -2, "point", "hit-left"),
        point(fr, 3 + R2, -2, "point", "hit-right"),
        tag(fr, 1, 0, 1, dx=-17, dy=-13), tag(fr, 5, 0, 1, dx=17, dy=-13),
        tag(fr, 3, -4, 2, dy=26),
        tag(fr, 7, -2, 3, dx=-14, dy=-15),
        tag(fr, 3, -1, 4),
        label(fr, 3, -4, "(3, −4)", "label label-sm", "start", dx=14, dy=26),
        label(fr, 7, 8, "y = x² − 6x + 5", "label label-sm", "end", dx=-4, dy=-2),
    ])
    return figure(
        "fig-quad-method-map", (580, 355),
        "Graph of y = x squared minus 6x plus 5 with four numbered features: the roots at x = 1 and x = 5, the vertex (3, minus 4), "
        "a horizontal line y = minus 2 that meets the curve twice, and the shaded region below the axis between the roots.",
        [panel(fr, body)],
        "<strong>One curve, four questions.</strong> "
        "<ol class=\"graph-key\"><li>Where does it cross the x-axis? Solve = 0: factorise or use the formula.</li>"
        "<li>What is the least value, and where? Complete the square.</li>"
        "<li>Does a line meet it, and how often? Substitute, then read the discriminant.</li>"
        "<li>Where is it below the axis? Find the roots, sketch, read the shaded region.</li></ol>")


def f_line_vs_curve():
    """y = x^2 against y = 2x + k for k = 1, -1, -3: secant, tangent, miss (beside Workflow B)."""
    specs = [(40, 1, "k = 1: line cuts the curve", "x² − 2x − 1 = 0", "Δ = 8 > 0", "two points, x = 1 ± √2"),
             (270, -1, "k = −1: line is a tangent", "x² − 2x + 1 = 0", "Δ = 0", "one point, x = 1"),
             (500, -3, "k = −3: line misses", "x² − 2x + 3 = 0", "Δ = −8 < 0", "no point")]
    panels = []
    for left, k, title, eq, dl, res in specs:
        fr = Frame((-2, 3.2), (-4, 9), (left, 78, 200, 215))
        parts = [axes(fr, xticks=[], yticks=[]), curve(fr, [1, 0, 0]), line_curve(fr, 2, k, cls="curve-2")]
        if k == 1:
            parts += [point(fr, 1 - R2, 2 * (1 - R2) + 1, "point-key", "A"), point(fr, 1 + R2, 2 * (1 + R2) + 1, "point-key", "B")]
        elif k == -1:
            parts += [point(fr, 1, 1, "point-key", "tangent")]
        parts += [text_px(left + 100, 78 + 215 + 34, eq, "label", "middle"),
                  text_px(left + 100, 78 + 215 + 54, dl, "label label-sm label-work", "middle"),
                  text_px(left + 100, 78 + 215 + 74, res, "label label-sm", "middle")]
        panels.append(panel(fr, "\n".join(parts), title))
    leg = legend(40, 24, [("curve", "y = x²", 60), ("curve-2", "y = 2x + k", 90)])
    return figure(
        "fig-quad-line-vs-curve", (740, 388),
        "The parabola y = x squared with the line y = 2x + k for three values of k. For k = 1 the line cuts the curve at two "
        "points; for k = minus 1 it touches at the single point (1, 1); for k = minus 3 it misses the curve.",
        [leg] + panels,
        "<strong>Substituting the line gives the quadratic whose roots are the meeting points.</strong> Moving the line down "
        "(k getting smaller) takes it from cutting, through the tangent position, to missing. The discriminant of "
        "x² − 2x − k = 0 is 4 + 4k, which is zero exactly at the tangent, k = −1.", wide=True)


def f_strict():
    """x^2 - 5x + 6 > 0 and <= 0: open and closed boundaries (beside Workflow C)."""
    panels = []
    cv = [1, -5, 6]
    specs = [(50, "x² − 5x + 6 > 0", "x < 2  or  x > 3", "open circles: roots excluded", False),
             (400, "x² − 5x + 6 ≤ 0", "2 ≤ x ≤ 3", "filled circles: roots included", True)]
    for left, title, ans, note, closed in specs:
        fr = Frame((0.5, 4.5), (-1, 4), (left, 56, 280, 200))
        parts = [axes(fr, xticks=[1, 2, 3, 4], yticks=[], y_axis_at=0.5)]
        if closed:
            parts += [shade_between(fr, [0], cv, 2, 3, "shade-2"), segment(fr, 2, 0, 3, 0, "solution")]
        else:
            parts += [shade_between(fr, cv, [0], 0.5, 2), shade_between(fr, cv, [0], 3, 4.5),
                      segment(fr, 0.5, 0, 2, 0, "solution"), segment(fr, 3, 0, 4.5, 0, "solution")]
        parts += [curve(fr, cv)]
        root_cls = "point" if closed else "point-open"
        parts += [point(fr, 2, 0, root_cls, "root-left"), point(fr, 3, 0, root_cls, "root-right"),
                  text_px(left + 140, 56 + 200 + 46, ans, "label label-set", "middle"),
                  text_px(left + 140, 56 + 200 + 68, note, "label label-sm", "middle")]
        panels.append(panel(fr, "\n".join(parts), title))
    return figure(
        "fig-quad-strict", (730, 372),
        "The parabola y = x squared minus 5x plus 6, roots 2 and 3. Left: the parts above the x-axis, x less than 2 or x greater "
        "than 3, with open circles at the roots. Right: the small dip below the axis between 2 and 3, with filled circles at the roots.",
        panels,
        "<strong>The sketch gives the answer, the inequality sign gives the endpoints.</strong> “> 0” asks for "
        "the curve above the axis and excludes the roots; “≤ 0” asks for the curve on or below the axis and "
        "includes them. Write the answer as a range, not as the roots alone.", wide=True)


def f_reconstruct():
    """Vertex (2, -5) plus the point (0, 3): y = a(x - 2)^2 - 5 forces a = 2 (beside Workflow D)."""
    fr = Frame((-1, 5), (-7, 10), (54, 58, 470, 290))
    body = "\n".join([
        axes(fr, xticks=[1, 3, 4], yticks=[]),
        guide(fr, 2, -7, 2, 10),
        guide(fr, 0, 3, 4, 3),
        curve(fr, [1, -4, -1], cls="curve-2"),
        curve(fr, [3, -12, 7], cls="curve-3"),
        curve(fr, [2, -8, 3]),
        point(fr, 2, -5, "point-key", "vertex"),
        point(fr, 0, 3, "point-key", "given"),
        point(fr, 4, 3, "point-open", "mirror"),
        label(fr, 2, -5, "vertex (2, −5)", "label label-work", "middle", dy=26),
        label(fr, 0, 3, "given point (0, 3)", "label", "end", dx=-11, dy=5),
        label(fr, 2, 10, "axis x = 2", "label label-sm", "start", dx=9, dy=-2),
    ])
    leg = legend(54, 22, [("curve-2", "a = 1: too wide", 100), ("curve", "a = 2: fits", 90), ("curve-3", "a = 3: too narrow", 120)])
    return figure(
        "fig-quad-reconstruct", (580, 392),
        "Three parabolas y = a times (x minus 2) squared minus 5, all with vertex (2, minus 5). Only the one with a = 2 passes "
        "through the given point (0, 3), and so through its mirror image (4, 3).",
        [panel(fr, body), leg],
        "<strong>The vertex fixes where the curve sits; one more point fixes how steep it is.</strong> "
        "Substituting (0, 3) into y = a(x − 2)² − 5 gives 3 = 4a − 5, so a = 2. The open circle, (4, 3), is the "
        "given point's mirror image across the axis, so the curve passes through it too.")


FIGURES = {
    "complete-square": f_completed_square,
    "formula": f_formula,
    "discriminant": f_discriminant,
    "sketch": f_sketch,
    "inequality-shape": f_inequality_shapes,
    "simultaneous": f_simultaneous,
    "hidden": f_hidden,
    "method-map": f_method_map,
    "line-vs-curve": f_line_vs_curve,
    "strict": f_strict,
    "reconstruct": f_reconstruct,
}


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
