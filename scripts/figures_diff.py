#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/07-Differentiation.md (authoring helper, not run by the build).

    python3 scripts/figures_diff.py OUT_DIR [--apply Pure-Mathematics-1/07-Differentiation.md]

Same workflow as figures_quadratics.py. Every curve is a polynomial and every tangent, normal and secant a
straight line drawn from its equation; scripts/check_figures.py tests the finished note against the
hand-worked numbers in scripts/expect_diff.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arc, arc_pts, axes, curve, figure, guide, label, line_curve, panel, point, region, splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"
PI = math.pi


def f_secant():
    """y = x^2 at P(1, 1): secants to x = 3, 2, 1.5 have gradients 4, 3, 2.5; the tangent has gradient 2."""
    fr = Frame((-0.5, 4), (-1, 10), (60, 40, 450, 330))
    body = [axes(fr, xticks=[1, 2, 3], yticks=[1, 4, 9]), curve(fr, [1, 0, 0], 0, 3.1)]
    for m, c, xb in ((4, -3, 3.3), (3, -2, 2.8), (2.5, -1.5, 2.3)):
        body.append(line_curve(fr, m, c, 0.5, xb, "curve-3"))
    body += [line_curve(fr, 2, -1, 0.2, 2.4, "curve-2"),
             point(fr, 1, 1, "point-key", "P"), point(fr, 3, 9, "point", "Q1"), point(fr, 2, 4, "point", "Q2"),
             point(fr, 1.5, 2.25, "point", "Q3"),
             label(fr, 3, 9, "gradient 4", SM, "start", 8, 4), label(fr, 2, 4, "gradient 3", SM, "start", 8, 14),
             label(fr, 1.5, 2.25, "gradient 2.5", SM, "start", 10, 22), label(fr, 2.4, 3.8, "tangent: gradient 2", WK, "start", 8, 30),
             label(fr, 1, 1, "P(1, 1)", SM, "end", -8, 18)]
    return figure(
        "fig-di-secant", (570, 420),
        "The curve y equals x squared with the point P(1, 1) and three dashed chords from P to points further along the curve, with "
        "gradients 4, 3 and 2.5. As the second point moves towards P the chord gradient falls towards 2, the gradient of the "
        "solid tangent at P.",
        [panel(fr, "\n".join(body))],
        "<strong>The tangent gradient is the limit of chord gradients.</strong> From P(1, 1) to (1 + h, (1 + h)²) the gradient is "
        "((1 + h)² − 1)/h = 2 + h: 4, 3, 2.5 for h = 2, 1, 0.5. As h → 0 it tends to 2 = 2x at x = 1.")


def f_chain():
    """y = (2x - 1)^3: gradient 6 (2x - 1)^2 is 6 at x = 1 and 0 at x = 1/2 (a stationary point of inflexion)."""
    fr = Frame((-0.2, 1.3), (-2, 2.5), (60, 40, 440, 320))
    c = [8, -12, 6, -1]
    body = "\n".join([
        axes(fr, xticks=[1], yticks=[1]), guide(fr, 0.5, 0, 0.5, -2),
        curve(fr, c), line_curve(fr, 6, -5, 0.6, 1.2, "curve-2"),
        point(fr, 1, 1, "point", "P"), point(fr, 0.5, 0, "point-key", "flat"),
        label(fr, 1, 1, "(1, 1)", SM, "start", 8, 18), label(fr, 0.55, 2.0, "gradient 6 at x = 1", WK, "start", 0, 0),
        label(fr, 0.5, 0, "(½, 0): gradient 0", SM, "end", -10, 18),
    ])
    return figure(
        "fig-di-chain", (560, 410),
        "The graph of y equals (2x minus 1) cubed. It passes through (1, 1) where the solid tangent has gradient 6, and flattens "
        "momentarily at (one half, 0), where the gradient is 0 but the curve keeps rising on both sides.",
        [panel(fr, body)],
        "<strong>Chain rule: dy/dx = 3(2x − 1)² × 2 = 6(2x − 1)².</strong> At x = 1 this is 6, matching the tangent y = 6x − 5. "
        "At x = ½ it is 0, yet the curve is increasing either side: a stationary point is not always a maximum or minimum.")


def f_tangent_normal():
    """y = x^2 - 4x + 5 at P(3, 2): tangent y = 2x - 4, normal y = -x/2 + 7/2."""
    fr = Frame((-1, 8), (-2, 7), (60, 30, 360, 360))
    body = "\n".join([
        axes(fr, xticks=[3], yticks=[2, 5]),
        curve(fr, [1, -4, 5], -1, 4.2), line_curve(fr, 2, -4, 1.2, 4.2, "curve-2"), line_curve(fr, -0.5, 3.5, 0, 7.6, "curve-3"),
        guide(fr, 3, 0, 3, 2),
        point(fr, 3, 2, "point-key", "P"), point(fr, 2, 0, "point", "T"), point(fr, 7, 0, "point", "N"),
        label(fr, 3, 2, "P(3, 2)", SM, "start", 8, -8), label(fr, 4.2, 4.4, "tangent: m = 2", WK, "start", 4, 0),
        label(fr, 5.6, 1.0, "normal: m = −½", SM, "start", 4, 0),
        label(fr, 2, 0, "T(2, 0)", SM, "end", -6, 18), label(fr, 7, 0, "N(7, 0)", SM, "middle", 0, 34),
    ])
    return figure(
        "fig-di-tangent-normal", (480, 440),
        "The curve y equals x squared minus 4x plus 5 with the point P(3, 2). The solid tangent has gradient 2 and meets the "
        "x-axis at (2, 0); the dashed normal has gradient minus one half and meets the x-axis at (7, 0). Both axes use the same scale, so "
        "the tangent and normal visibly cross at right angles.",
        [panel(fr, body)],
        "<strong>Tangent: gradient f′(x). Normal: gradient −1/f′(x).</strong> dy/dx = 2x − 4 = 2 at x = 3. Tangent: y − 2 = 2(x − 3), "
        "so y = 2x − 4, cutting the x-axis at (2, 0). Normal: y − 2 = −½(x − 3), cutting the x-axis at (7, 0).")


def f_stationary():
    """y = x^3 - 3x^2 and its gradient function 3x^2 - 6x."""
    f1 = Frame((-1.5, 3.5), (-5, 3), (40, 56, 300, 260))
    f2 = Frame((-1.5, 3.5), (-4, 6), (400, 56, 300, 260))
    pts = [(2 * i / 60, 3 * (2 * i / 60) ** 2 - 6 * (2 * i / 60)) for i in range(61)]
    p1 = "\n".join([
        axes(f1, xticks=[1, 2, 3], yticks=[-4]), curve(f1, [1, -3, 0, 0], -1.4, 3.3),
        point(f1, 0, 0, "point-key", "max"), point(f1, 2, -4, "point-key", "min"), point(f1, 1, -2, "point-open", "infl"),
        label(f1, 0, 0, "max (0, 0)", SM, "start", 10, -8), label(f1, 2, -4, "min (2, −4)", SM, "start", 8, 18),
        label(f1, 1, -2, "f″ = 0", SM, "start", 8, -8),
        text_px(190, 56 + 260 + 30, "f(x) = x³ − 3x²", "label label-sm label-work", "middle"),
        text_px(190, 56 + 260 + 50, "rises, falls, rises", "label label-sm", "middle")])
    p2 = "\n".join([
        region(f2, pts), axes(f2, xticks=[1, 2, 3], yticks=[-3]), curve(f2, [3, -6, 0], -1.5, 3.5),
        point(f2, 0, 0, "point-key", "root-0"), point(f2, 2, 0, "point-key", "root-2"), point(f2, 1, -3, "point", "low"),
        label(f2, 1, -2, "f′ < 0", WK, "middle", 0, -6), label(f2, -0.7, 2.5, "f′ > 0", SM, "middle", 0, 0),
        label(f2, 2.9, 2.5, "f′ > 0", SM, "middle", 0, 0),
        text_px(550, 56 + 260 + 30, "f′(x) = 3x² − 6x = 3x(x − 2)", "label label-sm label-work", "middle"),
        text_px(550, 56 + 260 + 50, "f is decreasing where f′ < 0", "label label-sm", "middle")])
    return figure(
        "fig-di-stationary", (740, 400),
        "Left: the graph of y equals x cubed minus 3x squared, with a local maximum at (0, 0) and a local minimum at (2, minus 4), and "
        "an open point at (1, minus 2) where the curve changes from bending down to bending up. Right: the gradient function "
        "3x squared minus 6x, crossing the x-axis at 0 and 2, negative between them where the shaded region lies.",
        [panel(f1, p1, "the curve"), panel(f2, p2, "its gradient")],
        "<strong>Zeros of f′ are the stationary points; the sign of f′ classifies them.</strong> f′ = 3x(x − 2) is 0 at "
        "x = 0 and 2, positive for x &lt; 0, negative for 0 &lt; x &lt; 2, positive for x &gt; 2: so a maximum at (0, 0) and a "
        "minimum at (2, −4). f″ = 6x − 6 is 0 at x = 1, where the bending changes (a point of inflexion, not stationary).",
        wide=True)


def f_sketch():
    """y = x(x - 3)^2 = x^3 - 6x^2 + 9x: maximum (1, 4), minimum (3, 0) touching the x-axis."""
    fr = Frame((-1, 5), (-3, 6), (60, 40, 440, 320))
    c = [1, -6, 9, 0]
    body = "\n".join([
        axes(fr, xticks=[1, 3, 4], yticks=[4]), guide(fr, 1, 0, 1, 4), guide(fr, 0, 4, 1, 4),
        curve(fr, c, -0.6, 4.3),
        point(fr, 0, 0, "point", "origin"), point(fr, 1, 4, "point-key", "max"), point(fr, 3, 0, "point-key", "min"),
        point(fr, 4, 4, "point", "check"),
        label(fr, 1, 4, "max (1, 4)", SM, "start", 8, -8), label(fr, 3, 0, "min (3, 0): touches", SM, "middle", 0, 26),
        label(fr, 0, 0, "(0, 0)", SM, "end", -8, 18), label(fr, 4, 4, "(4, 4)", SM, "end", -8, -6),
    ])
    return figure(
        "fig-di-sketch", (560, 410),
        "A sketch of y equals x(x minus 3) squared: it passes through the origin, rises to a maximum at (1, 4), falls to touch the "
        "x-axis at (3, 0), a minimum, and then rises again, passing through (4, 4).",
        [panel(fr, body)],
        "<strong>Sketch from derivative information.</strong> y = x(x − 3)² cuts the x-axis at 0 and touches it at 3 (repeated "
        "root). dy/dx = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 at x = 1 (y = 4, maximum) and x = 3 (y = 0, minimum). "
        "Far right the cubic rises: check x = 4 gives y = 4.")


def f_optimise():
    """Rectangle under y = 12 - x^2: area A = 2x(12 - x^2) = 24x - 2x^3, greatest 32 at x = 2."""
    f1 = Frame((-4, 4), (-1, 13), (40, 56, 300, 240))
    f2 = Frame((-0.5, 4), (-6, 40), (400, 56, 300, 240))
    p1 = "\n".join([
        axes(f1, xticks=[-2, 2], yticks=[8]), curve(f1, [-1, 0, 12]),
        guide(f1, -1, 0, -1, 11), guide(f1, 1, 0, 1, 11), guide(f1, -1, 11, 1, 11),
        guide(f1, -2, 0, -2, 8, "dim"), guide(f1, 2, 0, 2, 8, "dim"), guide(f1, -2, 8, 2, 8, "dim"),
        point(f1, 2, 8, "point-key", "c2"), point(f1, 1, 11, "point", "c1"),
        label(f1, 2, 8, "(2, 8)", SM, "start", 8, -4), label(f1, 1, 11, "(1, 11)", SM, "start", 8, -6),
        text_px(190, 56 + 240 + 30, "y = 12 − x²,  width 2x, height 12 − x²", "label label-sm label-work", "middle"),
        text_px(190, 56 + 240 + 50, "x = 2: area 4 × 8 = 32 (solid)", "label label-sm", "middle")])
    p2 = "\n".join([
        axes(f2, xticks=[1, 2, 3], yticks=[18, 22, 32], xlabel="x", ylabel="A"),
        guide(f2, 2, 0, 2, 32), curve(f2, [-2, 0, 24, 0], 0, 3.4),
        point(f2, 2, 32, "point-key", "peak"), point(f2, 1, 22, "point", "x1"), point(f2, 3, 18, "point", "x3"),
        label(f2, 2, 32, "greatest A = 32", SM, "start", 10, -4),
        text_px(550, 56 + 240 + 30, "A = 2x(12 − x²) = 24x − 2x³", "label label-sm label-work", "middle"),
        text_px(550, 56 + 240 + 50, "dA/dx = 24 − 6x² = 0 → x = 2", "label label-sm", "middle")])
    return figure(
        "fig-di-optimise", (740, 400),
        "Left: a rectangle with its top corners on the parabola y equals 12 minus x squared and its base on the x-axis; the solid "
        "rectangle has x equals 2 and area 32, the dashed one x equals 1 and area 22. Right: the area A equals 24x minus 2x "
        "cubed against x, peaking at 32 when x equals 2.",
        [panel(f1, p1, "choose x"), panel(f2, p2, "area as a function of x")],
        "<strong>Constraint → one variable → differentiate.</strong> The corner (x, 12 − x²) lies on the curve, so the area is "
        "A = 2x(12 − x²) = 24x − 2x³. dA/dx = 24 − 6x² = 0 gives x = 2 (reject −2: x is a half-width). "
        "d²A/dx² = −12x = −24 &lt; 0, a maximum, A = 32. Check the end values: A = 0 at x = 0.", wide=True)


def f_rates():
    """P moves on y = x^2 with dx/dt = 2: at x = 3, dy/dt = 6 x 2 = 12, so y rises 1.2 while x rises 0.2."""
    fr = Frame((2, 4.5), (5, 16), (60, 40, 450, 330))
    body = "\n".join([
        axes(fr, xticks=[3, 4], yticks=[9, 12]), curve(fr, [1, 0, 0], 2, 4),
        line_curve(fr, 6, -9, 2.4, 3.9, "curve-2"),
        guide(fr, 3, 9, 3.2, 9, "dim"), guide(fr, 3.2, 9, 3.2, 10.2, "dim"),
        point(fr, 3, 9, "point-key", "P"), point(fr, 3.2, 10.2, "point", "Q"),
        label(fr, 3, 9, "P(3, 9)", SM, "end", -8, 4), label(fr, 3.1, 9, "δx = 0.2", SM, "start", 4, 18),
        label(fr, 3.2, 9.6, "δy ≈ 1.2", WK, "start", 8, 4),
        label(fr, 2.1, 14, "gradient 6", WK, "start", 0, 0),
    ])
    return figure(
        "fig-di-rates", (560, 410),
        "A zoomed view of y equals x squared near P(3, 9). The tangent at P has gradient 6. In a short time x rises by 0.2 "
        "and the point moves along the tangent to (3.2, 10.2), a rise of 1.2 in y: six times as large.",
        [panel(fr, body)],
        "<strong>dy/dt = (dy/dx) × (dx/dt).</strong> On y = x² the gradient at x = 3 is 6, so y changes six times as fast "
        "as x. If dx/dt = 2 then dy/dt = 6 × 2 = 12. In a tenth of a unit of time x rises 0.2 and y rises about 1.2.")


def f_reconstruct():
    """y = x^2 - 4x + 3: stationary at (2, -1), passes through (0, 3) with gradient -4."""
    fr = Frame((-1, 5), (-3, 8), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3, 4], yticks=[-1, 3]), guide(fr, -1, -1, 5, -1),
        curve(fr, [1, -4, 3]), line_curve(fr, -4, 3, -0.5, 1.3, "curve-3"),
        point(fr, 0, 3, "point", "given"), point(fr, 2, -1, "point-key", "vertex"),
        point(fr, 1, 0, "point-open", "root-1"), point(fr, 3, 0, "point-open", "root-3"),
        label(fr, 0, 3, "(0, 3)", SM, "start", 8, -6), label(fr, 2, -1, "stationary (2, −1)", SM, "start", 8, 18),
        label(fr, -0.5, 5, "gradient −4", WK, "start", 10, 0),
    ])
    return figure(
        "fig-di-reconstruct", (560, 420),
        "The parabola y equals x squared minus 4x plus 3 recovered from two conditions: it passes through (0, 3) and has a "
        "stationary point at (2, minus 1). The horizontal tangent at the minimum is dashed, and the tangent at (0, 3) has gradient minus 4.",
        [panel(fr, body)],
        "<strong>Turn each condition into an equation.</strong> y = ax² + bx + c through (0, 3): c = 3. Stationary at x = 2: "
        "2a(2) + b = 0, so b = −4a. Through (2, −1): 4a + 2b + 3 = −1, so −4a = −4, a = 1, b = −4. Check: "
        "dy/dx = 2x − 4 is 0 at x = 2 and −4 at x = 0 ✓.")


def f_rev_s8():
    """Review S8: L-shaped garden drawn with x = 1, y = 1.4 (base 4x by y, block x by 2y on its right end)."""
    fr = Frame((-1.2, 5.2), (-0.8, 4.8), (20, 20, 384, 336))
    out = [(0, 0), (4, 0), (4, 4.2), (3, 4.2), (3, 1.4), (0, 1.4)]
    edges = [guide(fr, *out[i], *out[(i + 1) % 6], "dim") for i in range(6)]
    body = "\n".join([region(fr, out)] + edges + [
        label(fr, 2, 0, "4x", SM, "middle", 0, 20), label(fr, 0, 0.7, "y", SM, "end", -8, 4),
        label(fr, 1.5, 1.4, "3x", SM, "middle", 0, -8), label(fr, 3, 2.8, "2y", SM, "end", -8, 4),
        label(fr, 3.5, 4.2, "x", SM, "middle", 0, -8), label(fr, 4, 2.1, "3y", SM, "start", 8, 4),
    ])
    return figure(
        "fig-di-rev-s8", (424, 376),
        "An L-shaped garden. The bottom edge is 4x and the left edge is y. Along the top of the low part the edge is 3x, "
        "then the edge goes up 2y, across x, and down the whole right-hand side, 3y.",
        [panel(fr, body)],
        "<strong>Diagram for S8</strong> (lengths in metres). A wide low rectangle, 4x by y, with a narrow block, x by 2y, "
        "standing on its right-hand end.")


def f_rev_s10():
    """Review S10: rectangle x by y (drawn x = 2, y = 3.5) with a quarter-circle of radius x on its right side."""
    fr = Frame((-0.8, 6.2), (-0.8, 2.8), (20, 20, 420, 216))
    body = "\n".join([
        region(fr, [(0, 0), (0, 2), (3.5, 2)] + arc_pts(3.5, 0, 2, PI / 2, 0)),
        guide(fr, 0, 0, 5.5, 0, "dim"), guide(fr, 0, 0, 0, 2, "dim"), guide(fr, 0, 2, 3.5, 2, "dim"),
        guide(fr, 3.5, 0, 3.5, 2), arc(fr, 3.5, 0, 4, 0, PI / 2),
        label(fr, 0, 1, "x", SM, "end", -8, 4), label(fr, 1.75, 2, "y", SM, "middle", 0, -8),
        label(fr, 3.5, 1, "x", SM, "start", 6, 4),
    ])
    return figure(
        "fig-di-rev-s10", (460, 256),
        "A metal plate: a rectangle with height x and width y, with a quarter-circle of radius x attached to its right-hand "
        "side. The curved edge runs from the top right corner of the rectangle down to the bottom edge.",
        [panel(fr, body)],
        "<strong>Diagram for S10</strong> (lengths in cm). The dashed line is the join between the rectangle and the "
        "quarter-circle; it is not part of the perimeter.")


FIGURES = {"secant": f_secant, "chain": f_chain, "tangent_normal": f_tangent_normal, "stationary": f_stationary,
           "sketch": f_sketch, "optimise": f_optimise, "rates": f_rates, "reconstruct": f_reconstruct,
           "rev_s8": f_rev_s8, "rev_s10": f_rev_s10}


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
