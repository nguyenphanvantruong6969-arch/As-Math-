#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/02-Functions.md (authoring helper, not run by the build).

    python3 scripts/figures_functions.py OUT_DIR [--apply Pure-Mathematics-1/02-Functions.md]

Same workflow as figures_quadratics.py: one `<figure class="graph">` snippet per figure
(OUT_DIR/<name>.html) plus OUT_DIR/preview.html for screenshots. Each snippet is pasted into
the note once; --apply then refreshes figures already there. Every curve is computed from the
equation in its caption, and scripts/check_figures.py tests the finished note against the
hand-worked numbers in scripts/expect_functions.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arrow, axes, curve, figure, guide, inverse_curve, label, line_curve, panel,
                        point, rational_curve, splice, text_px)


def f_domain_range():
    """f(x) = x^2 - 6x + 8 = (x - 3)^2 - 1 on 1 <= x < 6: domain on the x-axis, range on the y-axis."""
    fr = Frame((-2, 8), (-3, 10), (60, 40, 440, 300))
    c = [1, -6, 8]
    body = "\n".join([
        axes(fr, xticks=[1, 3, 6], yticks=[-1, 3, 8]),
        guide(fr, 1, 0, 1, 3), guide(fr, 1, 3, 0, 3), guide(fr, 3, 0, 3, -1), guide(fr, 3, -1, 0, -1),
        guide(fr, 6, 0, 6, 8), guide(fr, 6, 8, 0, 8),
        curve(fr, c, 1, 6),
        point(fr, 1, 3, "point", "start"), point(fr, 6, 8, "point-open", "end"), point(fr, 3, -1, "point-key", "vertex"),
        guide(fr, 1, -2.2, 6, -2.2, "dim"), guide(fr, 1, -2.0, 1, -2.4, "dim"), guide(fr, 6, -2.0, 6, -2.4, "dim"),
        label(fr, 6.3, -2.2, "domain 1 ≤ x < 6", "label label-sm label-work", "start", 0, 4),
        guide(fr, -1.3, -1, -1.3, 8, "dim"), guide(fr, -1.45, -1, -1.15, -1, "dim"), guide(fr, -1.45, 8, -1.15, 8, "dim"),
        label(fr, -1.15, 5.5, "range", "label label-sm label-work", "start", 8, 0),
        label(fr, -1.15, 4.7, "−1 ≤ f(x) < 8", "label label-sm label-work", "start", 8, 0),
        label(fr, 6.3, 8, "(6, 8) excluded", "label label-sm", "start", 4, 4),
        label(fr, 3.2, -1, "minimum (3, −1)", "label label-sm", "start", 6, 18),
        label(fr, 1.1, 3, "(1, 3)", "label label-sm", "start", 6, -8),
    ])
    return figure(
        "fig-func-domain-range", (560, 380),
        "Graph of f of x equals x squared minus 6x plus 8, drawn only for x from 1 up to but not including 6. The curve starts "
        "at the filled point (1, 3), falls to a minimum at (3, minus 1), then rises to an open end at (6, 8). The domain is "
        "marked on the x-axis and the range, minus 1 up to but not including 8, on the y-axis.",
        [panel(fr, body)],
        "<strong>Range = where the output goes while x sweeps the domain.</strong> f(x) = (x − 3)² − 1 on 1 ≤ x &lt; 6. "
        "Check both ends <em>and</em> the turning point inside the domain: f(1) = 3, minimum f(3) = −1, and f(6) = 8 is "
        "approached but not reached (open end). So the range is −1 ≤ f(x) &lt; 8, not 3 ≤ f(x) &lt; 8.")


def f_one_one():
    """Horizontal line test: f(x) = x^2 - 4 is many-one, g(x) = x^3 is one-one."""
    f1 = Frame((-4, 4), (-5, 12), (40, 56, 300, 230))
    f2 = Frame((-3, 3), (-12, 12), (400, 56, 300, 230))
    p1 = "\n".join([
        axes(f1, xticks=[-3, 3], yticks=[5]), guide(f1, -4, 5, 4, 5),
        curve(f1, [1, 0, -4]),
        point(f1, -3, 5, "point-key", "hit-left"), point(f1, 3, 5, "point-key", "hit-right"),
        text_px(190, 56 + 230 + 34, "the line y = 5 cuts it twice (x = ±3)", "label label-sm label-work", "middle"),
        text_px(190, 56 + 230 + 54, "same output, two inputs → many-one", "label label-sm", "middle"),
    ])
    p2 = "\n".join([
        axes(f2, xticks=[-2, 2], yticks=[8]), guide(f2, -3, 8, 3, 8),
        curve(f2, [1, 0, 0, 0]),
        point(f2, 2, 8, "point-key", "hit"),
        text_px(550, 56 + 230 + 34, "any horizontal line cuts it once", "label label-sm label-work", "middle"),
        text_px(550, 56 + 230 + 54, "each output has one input → one-one", "label label-sm", "middle"),
    ])
    return figure(
        "fig-func-one-one", (740, 350),
        "Two graphs with a horizontal test line. The parabola y equals x squared minus 4 is cut twice by y equals 5, at x equals "
        "minus 3 and 3, so it is many-one. The cubic y equals x cubed is cut once by y equals 8, at x equals 2, so it is one-one.",
        [panel(f1, p1, "f(x) = x² − 4"), panel(f2, p2, "g(x) = x³")],
        "<strong>Horizontal line test.</strong> Slide a horizontal line up and down the graph. If it can ever cut the curve "
        "twice, two inputs share an output and the function is many-one, so it has no inverse on that domain. If it never "
        "cuts more than once, the function is one-one and an inverse exists.", wide=True)


def f_composite_order():
    """f(x) = 2x + 1 and g(x) = x^2: fg(x) = 2x^2 + 1 against gf(x) = (2x + 1)^2."""
    fr = Frame((-3, 2.5), (-1, 12), (60, 40, 440, 300))
    fg, gf = [2, 0, 1], [4, 4, 1]
    body = "\n".join([
        axes(fr, xticks=[-2, -1, 1, 2], yticks=[1, 3, 9]),
        guide(fr, 1, 0, 1, 9), guide(fr, -2, 0, -2, 9), guide(fr, 1, 3, 0, 3), guide(fr, 1, 9, 0, 9),
        curve(fr, fg), curve(fr, gf, cls="curve-2"),
        point(fr, 0, 1, "point-key", "both-0"), point(fr, -2, 9, "point-key", "both-2"),
        point(fr, 1, 3, "point", "fg-1"), point(fr, 1, 9, "point", "gf-1"),
        label(fr, 1.1, 3, "fg(1) = 3", "label label-sm", "start", 4, 14),
        label(fr, 1.1, 9, "gf(1) = 9", "label label-sm", "start", 4, -6),
        label(fr, 1.25, 11.2, "gf(x) = (2x + 1)²", "label label-sm label-work", "start", 0, 0),
        label(fr, 1.55, 6.2, "fg(x) = 2x² + 1", "label label-sm", "start", 4, 0),
        label(fr, -2.0, 9, "(−2, 9)", "label label-sm", "end", -8, 4),
    ])
    return figure(
        "fig-func-composite-order", (560, 380),
        "Two parabolas for f of x equals 2x plus 1 and g of x equals x squared. The black curve is fg of x equals 2x squared "
        "plus 1 and the blue curve is gf of x equals the square of 2x plus 1. They meet only at (0, 1) and (minus 2, 9), and "
        "at x equals 1 the outputs differ: fg gives 3 and gf gives 9.",
        [panel(fr, body)],
        "<strong>The order of a composite matters.</strong> With f(x) = 2x + 1 and g(x) = x², fg(x) = f(g(x)) = 2x² + 1 but "
        "gf(x) = g(f(x)) = (2x + 1)². The graphs differ everywhere except where 2x² + 1 = 4x² + 4x + 1, i.e. x = 0 and x = −2.")


def f_inverse_reflection():
    """f(x) = x^2 - 2 (x >= 0) and f^-1(x) = sqrt(x + 2), mirror images in y = x."""
    fr = Frame((-3, 8), (-3, 8), (60, 36, 330, 330))
    c = [1, 0, -2]
    body = "\n".join([
        axes(fr, xticks=[-2, 2, 4, 6], yticks=[-2, 2, 4, 6]),
        guide(fr, -3, -3, 8, 8),
        curve(fr, c, 0, 3.1), inverse_curve(fr, c, 0, 3.1),
        point(fr, 0, -2, "point", "f-a"), point(fr, 1, -1, "point", "f-b"), point(fr, 3, 7, "point", "f-d"),
        point(fr, -2, 0, "point", "g-a"), point(fr, -1, 1, "point", "g-b"), point(fr, 7, 3, "point", "g-d"),
        point(fr, 2, 2, "point-key", "meet"),
        arrow(fr, 3.0, 6.7, 6.7, 3.0),
        label(fr, 3, 7, "(3, 7)", "label label-sm", "start", 6, -4),
        label(fr, 7, 3, "(7, 3)", "label label-sm", "start", -14, -10),
        label(fr, 1.4, 4.7, "y = f(x)", "label label-sm label-work", "end", 0, 0),
        label(fr, 5.2, 1.0, "y = f⁻¹(x)", "label label-sm label-work", "start", 0, 0),
        label(fr, 6.2, 7.6, "y = x", "label label-sm", "start", 0, 0),
        label(fr, 2, 2, "(2, 2)", "label label-sm", "start", 8, 16),
    ])
    return figure(
        "fig-func-inverse-reflection", (460, 400),
        "Graph of f of x equals x squared minus 2 for x at least 0, and its inverse, the square root of x plus 2. The two "
        "curves are mirror images in the dashed line y equals x. The point (3, 7) on f maps to (7, 3) on the inverse, and "
        "the curves meet on the line at (2, 2).",
        [panel(fr, body)],
        "<strong>f⁻¹ is f reflected in y = x.</strong> f(x) = x² − 2 for x ≥ 0, so f⁻¹(x) = √(x + 2) for x ≥ −2. "
        "Every point (a, b) of f becomes (b, a): (0, −2) → (−2, 0), (1, −1) → (−1, 1), (3, 7) → (7, 3). The two graphs "
        "meet on the mirror line, where f(x) = x gives x = 2.")


def f_inverse_restrict():
    """f(x) = x^2 - 4x + 1 made one-one by x >= 2, and its inverse 2 + sqrt(x + 3)."""
    f1 = Frame((-1, 7), (-4, 12), (40, 56, 300, 250))
    f2 = Frame((-4, 11), (-2, 7), (400, 56, 300, 250))
    c = [1, -4, 1]
    p1 = "\n".join([
        axes(f1, xticks=[2, 4, 6], yticks=[-3, 6]), guide(f1, 2, -4, 2, 12),
        curve(f1, c, -1, 2, "curve-3"), curve(f1, c, 2, 5.6),
        point(f1, 2, -3, "point-key", "vertex"), point(f1, 4, 1, "point", "p1"), point(f1, 5, 6, "point", "p2"),
        label(f1, 2, 12, "dropped part", "label label-sm", "start", -92, 40),
        label(f1, 2, 12, "kept: x ≥ 2", "label label-sm label-work", "start", 14, 40),
        text_px(190, 56 + 250 + 34, "domain x ≥ 2   range f(x) ≥ −3", "label label-sm label-work", "middle"),
        text_px(190, 56 + 250 + 54, "now one-one, so an inverse exists", "label label-sm", "middle"),
    ])
    p2 = "\n".join([
        axes(f2, xticks=[-3, 6, 10], yticks=[2, 4, 5]),
        inverse_curve(f2, c, 2, 5.6),
        point(f2, -3, 2, "point-key", "vertex"), point(f2, 1, 4, "point", "p1"), point(f2, 6, 5, "point", "p2"),
        label(f2, -3, 2, "(−3, 2)", "label label-sm", "start", 4, 18),
        text_px(550, 56 + 250 + 34, "domain x ≥ −3   range f⁻¹(x) ≥ 2", "label label-sm label-work", "middle"),
        text_px(550, 56 + 250 + 54, "domain and range swap", "label label-sm", "middle"),
    ])
    return figure(
        "fig-func-inverse-restrict", (740, 370),
        "Left, the parabola y equals x squared minus 4x plus 1 with the left of its axis of symmetry x equals 2 drawn dashed "
        "and the part with x at least 2 solid, starting at the vertex (2, minus 3). Right, its inverse, y equals 2 plus the "
        "square root of x plus 3, starting at (minus 3, 2). Points (4, 1) and (5, 6) on the left become (1, 4) and (6, 5) "
        "on the right.",
        [panel(f1, p1, "f(x) = x² − 4x + 1,  x ≥ 2"), panel(f2, p2, "f⁻¹(x) = 2 + √(x + 3)")],
        "<strong>Restrict first, then invert.</strong> x² − 4x + 1 = (x − 2)² − 3 is many-one on all of ℝ, so keep one side of "
        "its axis of symmetry. With x ≥ 2 we have y = (x − 2)² − 3, so x = 2 + √(y + 3): the <em>+</em> root is chosen "
        "because the domain says x ≥ 2. The domain of f⁻¹ is the range of f, x ≥ −3.", wide=True)


def f_four_transformations():
    """y = x^3 - 3x (turning points (-1, 2) and (1, -2)) under four single transformations."""
    base = [1, 0, -3, 0]
    specs = [
        (25, "y = f(x) + 2", [1, 0, -3, 2], (-1, 4), (1, 0), "translate up 2"),
        (210, "y = f(x − 2)", [1, -6, 9, -2], (1, 2), (3, -2), "translate right 2"),
        (395, "y = f(2x)", [8, 0, -6, 0], (-0.5, 2), (0.5, -2), "x-stretch, factor ½"),
        (580, "y = −f(x)", [-1, 0, 3, 0], (-1, -2), (1, 2), "reflect in the x-axis"),
    ]
    panels = []
    for left, title, c, mx, mn, words in specs:
        fr = Frame((-3, 4), (-5, 6), (left, 52, 150, 170))
        body = "\n".join([
            axes(fr, xticks=[], yticks=[]),
            curve(fr, base, cls="curve-3"), curve(fr, c),
            point(fr, mx[0], mx[1], "point-key", "turn-a"), point(fr, mn[0], mn[1], "point-key", "turn-b"),
            text_px(left + 75, 52 + 170 + 26, words, "label label-sm label-work", "middle"),
            text_px(left + 75, 52 + 170 + 46, f"({mx[0]:g}, {mx[1]:g}) and ({mn[0]:g}, {mn[1]:g})".replace("-", "−"),
                    "label label-sm", "middle"),
        ])
        panels.append(panel(fr, body, title))
    return figure(
        "fig-func-transform-four", (740, 290),
        "Four copies of the cubic y equals x cubed minus 3x, whose turning points are (minus 1, 2) and (1, minus 2). Each panel "
        "shows the dashed original and the solid image: f of x plus 2 moves the turning points to (minus 1, 4) and (1, 0); "
        "f of x minus 2 moves them to (1, 2) and (3, minus 2); f of 2x moves them to (minus 0.5, 2) and (0.5, minus 2); "
        "minus f of x moves them to (minus 1, minus 2) and (1, 2).",
        panels,
        "<strong>Follow the two turning points.</strong> Dashed = y = f(x) with f(x) = x³ − 3x, turning points (−1, 2) and (1, −2). "
        "Outside the bracket (f(x) + a, af(x), −f(x)) the <em>y</em>-coordinate changes in the way you expect; inside the "
        "bracket (f(x + a), f(ax)) the <em>x</em>-coordinate changes the opposite way: f(x − 2) moves right, f(2x) squeezes.",
        wide=True)


def f_combined_order():
    """Same-axis combinations on y = x^2: the order of the two steps changes the answer."""
    f1 = Frame((-3, 3), (-1, 14), (40, 56, 300, 230))
    f2 = Frame((-1, 3), (-1, 10), (400, 56, 300, 230))
    p1 = "\n".join([
        axes(f1, xticks=[-2, 2], yticks=[3, 6]),
        curve(f1, [1, 0, 0], cls="curve-3"), curve(f1, [2, 0, 3]), curve(f1, [2, 0, 6], cls="curve-2"),
        point(f1, 0, 3, "point-key", "vertex-a"), point(f1, 0, 6, "point-key", "vertex-b"),
        label(f1, 0, 3, "A: (0, 3)", "label label-sm", "start", 8, 16),
        label(f1, 0, 6, "B: (0, 6)", "label label-sm", "start", 8, 16),
        text_px(190, 56 + 230 + 34, "A: ×2 first, then up 3 → y = 2x² + 3", "label label-sm label-work", "middle"),
        text_px(190, 56 + 230 + 54, "B: up 3 first, then ×2 → y = 2x² + 6", "label label-sm", "middle"),
    ])
    p2 = "\n".join([
        axes(f2, xticks=[1, 2], yticks=[4]),
        curve(f2, [1, 0, 0], cls="curve-3"), curve(f2, [4, -8, 4]), curve(f2, [4, -4, 1], cls="curve-2"),
        point(f2, 1, 0, "point-key", "vertex-a"), point(f2, 0.5, 0, "point-key", "vertex-b"),
        label(f2, 1, 0, "A: (1, 0)", "label label-sm", "start", 8, -30),
        label(f2, 0.5, 0, "B: (½, 0)", "label label-sm", "end", -8, -30),
        text_px(550, 56 + 230 + 34, "A: ×½ in x, then right 1 → y = 4(x − 1)²", "label label-sm label-work", "middle"),
        text_px(550, 56 + 230 + 54, "B: right 1, then ×½ in x → y = (2x − 1)²", "label label-sm", "middle"),
    ])
    return figure(
        "fig-func-combined-order", (740, 350),
        "Two pairs of combined transformations of y equals x squared, shown with the dashed original. Left, in the y-direction: "
        "stretching by 2 then moving up 3 gives y equals 2x squared plus 3 with vertex (0, 3), but moving up 3 then stretching by "
        "2 gives y equals 2x squared plus 6 with vertex (0, 6). Right, in the x-direction: stretching by one half then moving "
        "right 1 gives vertex (1, 0), but moving right 1 then stretching gives vertex (one half, 0).",
        [panel(f1, p1, "two y-direction steps"), panel(f2, p2, "two x-direction steps")],
        "<strong>Same axis, so the order changes the numbers.</strong> Both curves in each panel come from the same two steps "
        "applied in opposite orders, and they end up in different places (compare the two vertices). That is why a "
        "description such as “stretch, then translate” must always quote the numbers that match the stated order.",
        wide=True)


def f_transform_domain():
    """f(x) = x^2 - 2x on -1 <= x < 4, and y = f(x - 3) + 2 = x^2 - 8x + 17 on 2 <= x < 7."""
    fr = Frame((-2, 9), (-3, 12), (60, 36, 470, 310))
    f, g = [1, -2, 0], [1, -8, 17]
    body = "\n".join([
        axes(fr, xticks=[-1, 1, 2, 4, 7], yticks=[-1, 1, 3, 5, 8, 10]),
        curve(fr, f, -1, 4, "curve-3"), curve(fr, g, 2, 7),
        arrow(fr, 1.1, -0.85, 3.85, 0.85),
        point(fr, -1, 3, "point", "f-start"), point(fr, 4, 8, "point-open", "f-end"), point(fr, 1, -1, "point-key", "f-vertex"),
        point(fr, 2, 5, "point", "g-start"), point(fr, 7, 10, "point-open", "g-end"), point(fr, 4, 1, "point-key", "g-vertex"),
        label(fr, 1, -1, "(1, −1)", "label label-sm", "end", -8, 16),
        label(fr, 4, 1, "(4, 1)", "label label-sm", "start", 8, 18),
        label(fr, -1, 3, "(−1, 3)", "label label-sm", "end", -8, 4),
        label(fr, 2, 5, "(2, 5)", "label label-sm", "end", -8, 4),
        label(fr, 4, 8, "(4, 8)", "label label-sm", "start", 8, 4),
        label(fr, 7, 10, "(7, 10)", "label label-sm", "start", 8, 4),
        label(fr, 0.2, 8.5, "y = f(x)", "label label-sm", "start", 0, 0),
        label(fr, 7.4, 6.5, "y = f(x − 3) + 2", "label label-sm label-work", "start", 0, 0),
    ])
    return figure(
        "fig-func-transform-domain", (560, 380),
        "Graph of f of x equals x squared minus 2x for x from minus 1 up to but not including 4, drawn dashed, and its image "
        "y equals f of x minus 3, plus 2, drawn solid for x from 2 up to but not including 7. An arrow shows the translation "
        "by 3 right and 2 up carrying the vertex (1, minus 1) to (4, 1), the start (minus 1, 3) to (2, 5) and the open end "
        "(4, 8) to (7, 10).",
        [panel(fr, body)],
        "<strong>Transform the domain and range with the graph.</strong> f has domain −1 ≤ x &lt; 4 and range −1 ≤ f(x) &lt; 8. "
        "The image y = f(x − 3) + 2 is f translated by (3, 2): add 3 to every x (domain 2 ≤ x &lt; 7) and 2 to every y "
        "(range 1 ≤ y &lt; 10). Open and closed ends stay open and closed.")


def f_rational_inverse():
    """f(x) = (2x + 1)/(x - 3) and f^-1(x) = (3x + 1)/(x - 2): asymptotes swap with the graph."""
    fr = Frame((-6, 10), (-6, 10), (50, 36, 340, 340))
    body = "\n".join([
        axes(fr, xticks=[-4, -2, 2, 4, 6, 8], yticks=[-4, -2, 4, 6, 8]),
        guide(fr, -6, -6, 10, 10),
        guide(fr, 3, -6, 3, 10, "dim"), guide(fr, -6, 2, 10, 2, "dim"),
        guide(fr, 2, -6, 2, 10), guide(fr, -6, 3, 10, 3),
        rational_curve(fr, 2, 1, 1, -3), rational_curve(fr, 3, 1, 1, -2, cls="curve-2"),
        point(fr, 4, 9, "point", "f-1"), point(fr, 2, -5, "point", "f-2"), point(fr, 5, 5.5, "point", "f-3"),
        point(fr, 9, 4, "point", "g-1"), point(fr, -5, 2, "point", "g-2"), point(fr, 5.5, 5, "point", "g-3"),
        label(fr, 3, -6, "x = 3", "label label-sm label-work", "start", 4, -6),
        label(fr, 10, 2, "y = 2", "label label-sm label-work", "end", 0, 16),
        label(fr, 2, 10, "x = 2", "label label-sm", "end", -4, 14),
        label(fr, -6, 3, "y = 3", "label label-sm", "start", 4, -6),
        label(fr, 4, 9, "(4, 9)", "label label-sm", "start", 6, 4),
        label(fr, 9, 4, "(9, 4)", "label label-sm", "start", 6, -8),
    ])
    return figure(
        "fig-func-rational-inverse", (440, 420),
        "Graph of f of x equals 2x plus 1 over x minus 3 in black, with dim asymptotes x equals 3 and y equals 2, and its inverse "
        "3x plus 1 over x minus 2 in blue, with asymptotes x equals 2 and y equals 3. The two curves are mirror images in the "
        "dashed line y equals x; the point (4, 9) on f becomes (9, 4) on the inverse.",
        [panel(fr, body)],
        "<strong>Rational inverse: the asymptotes swap too.</strong> f(x) = (2x + 1)/(x − 3), x ≠ 3, has range f(x) ≠ 2. "
        "Writing x = (2y + 1)/(y − 3) gives y = (3x + 1)/(x − 2), so f⁻¹ has domain x ≠ 2 (the old excluded <em>value of f</em>) and "
        "range f⁻¹(x) ≠ 3 (the old excluded <em>input</em>).")


FIGURES = {
    "domain_range": f_domain_range,
    "one_one": f_one_one,
    "composite_order": f_composite_order,
    "inverse_reflection": f_inverse_reflection,
    "inverse_restrict": f_inverse_restrict,
    "four_transformations": f_four_transformations,
    "combined_order": f_combined_order,
    "transform_domain": f_transform_domain,
    "rational_inverse": f_rational_inverse,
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
