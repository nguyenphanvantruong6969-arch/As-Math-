#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/08-Integration.md (authoring helper, not run by the build).

    python3 scripts/figures_integ.py OUT_DIR [--apply Pure-Mathematics-1/08-Integration.md]

Same workflow as figures_quadratics.py. Regions are shaded between curves drawn from their equations;
scripts/check_figures.py tests the finished note against the hand-worked numbers in scripts/expect_integ.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, cross, curve, figure, func_curve, guide, label, line_curve, panel, point, region,
                        shade_between, splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"
S2 = math.sqrt(2)


def f_reverse():
    """dy/dx = 3x^2 - 1: y = x^3 - x + C. One condition, (2, 5), fixes C = -1."""
    fr = Frame((-2, 3), (-8, 10), (60, 40, 440, 320))
    body = [axes(fr, xticks=[1, 2], yticks=[5]),
            curve(fr, [1, 0, -1, 2], -1.9, 2.3, "curve-3"), curve(fr, [1, 0, -1, -1], -1.6, 2.7), curve(fr, [1, 0, -1, -4], -1.3, 2.9, "curve-3")]
    for c in (2, -1, -4):
        y = 1 - 1 + c
        body += [guide(fr, 0.6, y - 0.8, 1.4, y + 0.8, "dim"), point(fr, 1, y, "point", f"x1-c{c}")]
    body += [point(fr, 2, 5, "point-key", "given"), label(fr, 2, 5, "(2, 5)", SM, "start", 8, 4),
             label(fr, -1.9, 2, "C = 2", SM, "start", 4, -6), label(fr, -1.6, -1, "C = −1", WK, "start", 4, -6),
             label(fr, -1.3, -4, "C = −4", SM, "start", 4, -6),
             text_px(330, 28, "all tangents at x = 1 have gradient 2", "label label-sm", "middle")]
    return figure(
        "fig-in-reverse", (560, 410),
        "Three curves y equals x cubed minus x plus C for C equal to 2, minus 1 and minus 4, stacked vertically. At x equals 1 each "
        "has a short tangent mark of gradient 2, so they share the same gradient function. The middle one, C equal to minus 1, "
        "passes through the given point (2, 5).",
        [panel(fr, "\n".join(body))],
        "<strong>Integration returns a whole family.</strong> dy/dx = 3x² − 1 integrates to y = x³ − x + C: the curves differ by "
        "a vertical shift and have equal gradients at the same x. A condition such as (2, 5) fixes C: 5 = 8 − 2 + C, so C = −1.")


def f_improper():
    """Integral of x^-2 from 1 to infinity is 1; the integral of 1/x does not settle."""
    fr = Frame((-0.3, 7), (-0.3, 2.2), (60, 40, 440, 300))
    pts = [(1, 0)] + [(1 + 5 * i / 60, (1 + 5 * i / 60) ** -2) for i in range(61)] + [(6, 0)]
    body = [region(fr, pts), axes(fr, xticks=[1, 2, 4, 6], yticks=[1]),
            func_curve(fr, "pow:1,-2", lambda x: x ** -2, 0.5, 7, "curve"),
            func_curve(fr, "pow:1,-1", lambda x: 1 / x, 0.5, 7, "curve-3"),
            point(fr, 1, 1, "point-key", "one"), point(fr, 2, 0.25, "point", "sq"), point(fr, 2, 0.5, "point", "rec"),
            label(fr, 1.15, 1.75, "y = 1/x²", WK, "start", 0, 0), label(fr, 1.15, 1.5, "y = 1/x (dashed)", SM, "start", 0, 0),
            label(fr, 3.5, 1.2, "area under 1/x² from 1 to ∞ is 1", WK, "start", 0, 0),
            label(fr, 3.5, 0.95, "area under 1/x grows without limit", SM, "start", 0, 0)]
    return figure(
        "fig-in-improper", (560, 400),
        "The graphs of y equals 1 over x squared (solid) and y equals 1 over x (dashed) for x from 0.5 to 7, both through (1, 1). The "
        "region under 1 over x squared between x equals 1 and x equals 6 is shaded and keeps thinning out; the dashed curve stays "
        "higher.",
        [panel(fr, "\n".join(body))],
        "<strong>Improper integral: let the upper limit grow.</strong> ∫₁ᵗ x⁻² dx = 1 − 1/t → 1 as t → ∞, so ∫₁^∞ x⁻² dx = 1 "
        "(the tail beyond x = 6 adds only 1/6 more). But ∫₁ᵗ (1/x) dx = ln t → ∞: the area under 1/x is unbounded, so "
        "that improper integral does not exist.")


def f_signed():
    """y = x^2 - 4x on [0, 5]: the integral over [0, 5] is -25/3 but the area is 32/3 + 7/3 = 13."""
    fr = Frame((-1, 6), (-6, 8), (60, 40, 440, 320))
    n = 60
    pos = [(4 + i / n, (4 + i / n) ** 2 - 4 * (4 + i / n)) for i in range(n + 1)]
    body = [shade_between(fr, [0], [1, -4, 0], 0, 4, "shade-2"), region(fr, pos + [(5, 0)]),
            axes(fr, xticks=[2, 4, 5], yticks=[-4]), curve(fr, [1, -4, 0], -0.7, 5.3),
            point(fr, 4, 0, "point-key", "root"), point(fr, 2, -4, "point", "min"), point(fr, 5, 5, "point", "end"),
            label(fr, 2, -4, "min (2, −4)", SM, "middle", 0, 18), label(fr, 2, -2, "below: ∫ is negative", WK, "middle", 0, -26),
            label(fr, 4.5, 2.5, "above", SM, "start", 12, 0), label(fr, 5, 5, "(5, 5)", SM, "end", -8, -6)]
    return figure(
        "fig-in-signed", (560, 410),
        "The graph of y equals x squared minus 4x between x equals 0 and x equals 5. It dips below the x-axis from 0 to 4, "
        "shaded orange, and rises above it from 4 to 5, shaded blue. A single integral from 0 to 5 would let the two regions cancel.",
        [panel(fr, "\n".join(body))],
        "<strong>Split at the x-intercepts.</strong> ∫₀⁴ (x² − 4x) dx = −32/3 (below the axis) and ∫₄⁵ (x² − 4x) dx = 7/3 (above). "
        "The integral over [0, 5] is −25/3, but the <em>area</em> is 32/3 + 7/3 = 13.")


def f_line_curve():
    """y = x^2 and y = x + 2 meet at (-1, 1) and (2, 4): area = 9/2."""
    fr = Frame((-2, 3), (-1, 6), (60, 40, 440, 330))
    body = [shade_between(fr, [1, 2], [1, 0, 0], -1, 2), axes(fr, xticks=[-1, 1, 2], yticks=[1, 4]),
            curve(fr, [1, 0, 0], -2, 2.4), line_curve(fr, 1, 2, -2, 3, "curve-2"),
            point(fr, -1, 1, "point-key", "A"), point(fr, 2, 4, "point-key", "B"),
            label(fr, -1, 1, "A(−1, 1)", SM, "end", -8, 4), label(fr, 2, 4, "B(2, 4)", SM, "start", 8, 18),
            label(fr, 0.5, 2.6, "upper − lower", WK, "middle", 0, 0), label(fr, 2.5, 3.3, "y = x + 2", SM, "start", 10, 30),
            label(fr, -1.9, 4.2, "y = x²", SM, "start", 0, 0)]
    return figure(
        "fig-in-line-curve", (560, 420),
        "The parabola y equals x squared and the line y equals x plus 2 meet at A(minus 1, 1) and B(2, 4). The region between them, "
        "with the line above the curve, is shaded.",
        [panel(fr, "\n".join(body))],
        "<strong>Area between two graphs = ∫ (upper − lower) dx between their intersections.</strong> x² = x + 2 gives x = −1 or 2. "
        "Area = ∫₋₁² (x + 2 − x²) dx = [x²/2 + 2x − x³/3]₋₁² = 10/3 − (−7/6) = 9/2.")


def f_cross():
    """y = x^3 and y = x cross three times; the upper graph swaps at x = 0: area = 2 x 1/4 = 1/2."""
    fr = Frame((-1.6, 1.6), (-1.6, 1.6), (60, 40, 360, 360))
    body = [shade_between(fr, [1, 0, 0, 0], [1, 0], -1, 0), shade_between(fr, [1, 0], [1, 0, 0, 0], 0, 1, "shade-2"),
            axes(fr, xticks=[-1, 1], yticks=[-1, 1]),
            curve(fr, [1, 0, 0, 0], -1.2, 1.2), line_curve(fr, 1, 0, -1.6, 1.6, "curve-2"),
            point(fr, -1, -1, "point", "P1"), point(fr, 0, 0, "point-key", "P2"), point(fr, 1, 1, "point", "P3"),
            label(fr, -0.55, -0.1, "x³ on top", SM, "middle", 0, 0), label(fr, 0.55, 0.15, "x on top", WK, "middle", 0, -18),
            label(fr, 1.2, 1.15, "y = x", SM, "start", 4, 0), label(fr, 1.0, -1.2, "y = x³", SM, "start", 4, 0)]
    return figure(
        "fig-in-cross", (480, 440),
        "The graphs of y equals x cubed and y equals x cross at (minus 1, minus 1), the origin and (1, 1). For x between minus 1 and 0 "
        "the cubic is above the line; for x between 0 and 1 the line is above the cubic. The two enclosed regions are shaded in two colours.",
        [panel(fr, "\n".join(body))],
        "<strong>When the graphs cross, the upper one swaps.</strong> Split at every intersection and subtract the right way round "
        "each time: ∫₋₁⁰ (x³ − x) dx + ∫₀¹ (x − x³) dx = 1/4 + 1/4 = 1/2. Using one integral of (x − x³) over [−1, 1] "
        "would give 0 and cancel.")


def f_unknown():
    """Area under y = 2x + 1 from 0 to k is k^2 + k; set it equal to 12: k = 3 (reject -4)."""
    fr = Frame((-5, 5), (-3, 22), (60, 40, 440, 320))
    body = [axes(fr, xticks=[-4, 3], yticks=[12], xlabel="k", ylabel="area"), guide(fr, -5, 12, 5, 12),
            guide(fr, 3, 0, 3, 12), curve(fr, [1, 1, 0], -4.5, 4.2),
            point(fr, 3, 12, "point-key", "k3"), cross(fr, -4, 12, "reject"),
            label(fr, 3, 12, "k = 3", WK, "start", 8, 18), label(fr, -4, 12, "k = −4 rejected (k > 0)", SM, "start", 8, -10),
            label(fr, 5, 12, "area = 12", SM, "end", 0, -8)]
    return figure(
        "fig-in-unknown", (560, 410),
        "The graph of the area under y equals 2x plus 1 from 0 to k, which is k squared plus k, plotted against k. The horizontal "
        "line at 12 meets it at k equals 3 (accepted) and at k equals minus 4 (crossed out, since a bound must be positive here).",
        [panel(fr, "\n".join(body))],
        "<strong>Inverse area problems: integrate first, then solve for the bound.</strong> ∫₀ᵏ (2x + 1) dx = k² + k. "
        "k² + k = 12 gives (k − 3)(k + 4) = 0; the context needs k &gt; 0, so k = 3.")


def f_disk():
    """y = x + 1 for 0 <= x <= 2 spun about the x-axis: a cone frustum of volume 26 pi/3."""
    fr = Frame((-0.5, 5.5), (-3.5, 3.5), (50, 30, 360, 420))
    body = [region(fr, [(0, 0), (2, 0), (2, 3), (0, 1)]), axes(fr, xticks=[1, 2], yticks=[]),
            line_curve(fr, 1, 1, 0, 2, "curve"), line_curve(fr, -1, -1, 0, 2, "curve-3"),
            guide(fr, 0, -1, 0, 1, "dim"), guide(fr, 2, -3, 2, 3, "dim"), guide(fr, 1, -2, 1, 2),
            point(fr, 0, 1, "point", "left"), point(fr, 2, 3, "point", "right"), point(fr, 1, 2, "point-key", "slice"),
            label(fr, 1, 2, "radius y = x + 1", WK, "start", 8, -8), label(fr, 2, 3, "(2, 3)", SM, "start", 8, 4),
            label(fr, 0, 1, "(0, 1)", SM, "end", -8, -4), label(fr, 3, 0, "disc: area π(x + 1)²", SM, "start", 0, -14)]
    return figure(
        "fig-in-disk", (460, 480),
        "The shaded region under y equals x plus 1 from x equals 0 to 2, with its mirror image below the x-axis drawn dashed. Spinning "
        "the region about the x-axis sweeps out a solid; a thin vertical slice at x equals 1 becomes a disc of radius 2.",
        [panel(fr, "\n".join(body))],
        "<strong>Disc method.</strong> A slice at x is a circle of radius y, so its area is πy². V = π∫₀² (x + 1)² dx = "
        "π[(x + 1)³/3]₀² = π(27 − 1)/3 = 26π/3. No sign-splitting is needed because y² ≥ 0.")


def f_washer():
    """Region between y = x^2 and y = 2x (0 <= x <= 2) about the x-axis: V = pi int (4x^2 - x^4) = 64 pi/15."""
    fr = Frame((-0.5, 5.5), (-4.5, 4.5), (50, 30, 300, 450))
    body = [shade_between(fr, [2, 0], [1, 0, 0], 0, 2), axes(fr, xticks=[1, 2], yticks=[]),
            line_curve(fr, 2, 0, 0, 2, "curve-2"), curve(fr, [1, 0, 0], 0, 2),
            line_curve(fr, -2, 0, 0, 2, "curve-3"), curve(fr, [-1, 0, 0], 0, 2, "curve-3"),
            guide(fr, 1, 1, 1, 2, "dim"),
            point(fr, 0, 0, "point", "O"), point(fr, 2, 4, "point", "meet"), point(fr, 1, 2, "point-key", "outer"),
            point(fr, 1, 1, "point-key", "inner"),
            label(fr, 1, 2, "outer 2x", WK, "start", 8, -6), label(fr, 1, 1, "inner x²", SM, "start", 8, 18),
            label(fr, 2, 4, "(2, 4)", SM, "start", 8, 4)]
    return figure(
        "fig-in-washer", (400, 500),
        "The region between y equals x squared and y equals 2x for x from 0 to 2, shaded, with its mirror image below the axis dashed. "
        "Spun about the x-axis it makes a solid with a hollow core: at x equals 1 the slice is a ring with outer radius 2 and inner radius 1.",
        [panel(fr, "\n".join(body))],
        "<strong>Washer method: outer² − inner².</strong> The line 2x is farther from the axis than the parabola on [0, 2], so "
        "V = π∫₀² [(2x)² − (x²)²] dx = π[4x³/3 − x⁵/5]₀² = π(32/3 − 32/5) = 64π/15.")


def f_yaxis():
    """y = x^2 for 0 <= y <= 4 spun about the y-axis: V = pi int_0^4 y dy = 8 pi."""
    fr = Frame((-3, 3), (-1, 5), (60, 40, 360, 360))
    n = 60
    pts = [(2 * i / n, (2 * i / n) ** 2) for i in range(n + 1)] + [(0, 4)]
    body = [region(fr, pts), axes(fr, xticks=[-2, 2], yticks=[2, 4]),
            curve(fr, [1, 0, 0], 0, 2), curve(fr, [1, 0, 0], -2, 0, "curve-3"),
            guide(fr, -2, 4, 2, 4), guide(fr, 0, 2, S2, 2, "dim"),
            point(fr, 2, 4, "point-key", "top"), point(fr, 0, 4, "point", "axis"), point(fr, S2, 2, "point-key", "slice"),
            label(fr, 2, 4, "(2, 4)", SM, "start", 8, -6), label(fr, S2, 2, "x² = y", WK, "start", 8, 18),
            label(fr, 0.2, 1.0, "disc at height y", SM, "start", 0, 0)]
    return figure(
        "fig-in-yaxis", (480, 440),
        "The region between the y-axis and the curve y equals x squared up to y equals 4 is shaded, with the left half of the curve "
        "dashed. A thin horizontal slice at height y equals 2 has length root 2 and becomes a disc about the y-axis.",
        [panel(fr, "\n".join(body))],
        "<strong>About the y-axis, slice horizontally.</strong> From y = x²: x² = y, so V = π∫₀⁴ x² dy = π∫₀⁴ y dy = "
        "π[y²/2]₀⁴ = 8π. Express the curve as x in terms of y first, and use y-limits.")


FIGURES = {"reverse": f_reverse, "improper": f_improper, "signed": f_signed, "line_curve": f_line_curve, "cross": f_cross,
           "unknown": f_unknown, "disk": f_disk, "washer": f_washer, "yaxis": f_yaxis}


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
