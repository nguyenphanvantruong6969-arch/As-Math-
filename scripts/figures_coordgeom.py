#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/03-Coordinate-Geometry.md (authoring helper, not run by the build).

    python3 scripts/figures_coordgeom.py OUT_DIR [--apply Pure-Mathematics-1/03-Coordinate-Geometry.md]

Same workflow as figures_quadratics.py. Every frame has equal x and y scales so circles stay round;
scripts/check_figures.py tests the finished note against scripts/expect_coordgeom.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, circle, figure, guide, label, line_curve, panel, point, splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def f_segment():
    """A(-1, 1) to B(3, 4): legs 4 and 3, length 5, midpoint (1, 2.5), gradient 3/4."""
    fr = Frame((-3, 6), (-1, 6), (50, 30, 405, 315))
    body = "\n".join([
        axes(fr, xticks=[-1, 1, 3], yticks=[1, 4]),
        guide(fr, -1, 1, 3, 1), guide(fr, 3, 1, 3, 4),
        line_curve(fr, 0.75, 1.75, -1, 3, "curve"),
        point(fr, -1, 1, "point", "A"), point(fr, 3, 4, "point", "B"),
        point(fr, 1, 2.5, "point-key", "M"), point(fr, 3, 1, "point-open", "C"),
        label(fr, -1, 1, "A(−1, 1)", SM, "end", -8, 4), label(fr, 3, 4, "B(3, 4)", SM, "start", 8, -4),
        label(fr, 1, 2.5, "M(1, 2.5)", WK, "start", 10, 18),
        label(fr, 1, 1, "Δx = 4", SM, "middle", 0, 18), label(fr, 3, 2.5, "Δy = 3", SM, "start", 10, 4),
        label(fr, 0.6, 3.6, "AB = 5", WK, "end", 0, 0),
    ])
    return figure(
        "fig-cg-segment", (500, 380),
        "Points A(minus 1, 1) and B(3, 4) joined by a line segment, with a right-angled triangle whose legs are a horizontal "
        "change of 4 and a vertical change of 3. The midpoint M(1, 2.5) is marked halfway along the hypotenuse.",
        [panel(fr, body)],
        "<strong>One right-angled triangle gives all three quantities.</strong> Δx = 3 − (−1) = 4 and Δy = 4 − 1 = 3, so "
        "AB = √(4² + 3²) = 5, the gradient is Δy/Δx = 3/4, and the midpoint averages each coordinate: "
        "((−1 + 3)/2, (1 + 4)/2) = (1, 2.5).")


def f_parallel_perp():
    """y = 2x - 3 and y = 2x + 2 (parallel), y = -x/2 + 2 (perpendicular through (2, 1))."""
    fr = Frame((-4, 8), (-4, 8), (50, 30, 360, 360))
    body = "\n".join([
        axes(fr, xticks=[-2, 2, 4, 6], yticks=[-2, 2, 4, 6]),
        line_curve(fr, 2, -3, cls="curve"), line_curve(fr, 2, 2, cls="curve-2"), line_curve(fr, -0.5, 2, cls="curve-3"),
        point(fr, 2, 1, "point-key", "P"), point(fr, 1, 4, "point", "Q"),
        label(fr, 4.5, 6, "y = 2x − 3,  m = 2", SM, "start", 8, 0),
        label(fr, 1.9, 7.2, "y = 2x + 2,  m = 2", SM, "end", 0, 0),
        label(fr, 4, 2.5, "y = −½x + 2,  m = −½", WK, "start", 0, 0),
        label(fr, 2, 1, "P(2, 1)", SM, "start", 12, -12), label(fr, 1, 4, "Q(1, 4)", SM, "end", -12, 4),
    ])
    return figure(
        "fig-cg-parallel-perp", (460, 420),
        "Three lines. The black line y equals 2x minus 3 and the blue line y equals 2x plus 2 are parallel with gradient 2. The "
        "dashed line y equals minus one half x plus 2 has gradient minus one half and crosses the black line at P(2, 1) at "
        "right angles.",
        [panel(fr, body)],
        "<strong>Parallel: equal gradients. Perpendicular: gradients multiply to −1.</strong> 2 × (−½) = −1. The line through "
        "P(2, 1) perpendicular to y = 2x − 3 is y − 1 = −½(x − 2); the line through Q(1, 4) parallel to it is y − 4 = 2(x − 1).")


def f_bisector():
    """A(1, -1), B(5, 3): midpoint (3, 1), gradient 1, perpendicular bisector y = -x + 4."""
    fr = Frame((-1, 7), (-2, 6), (60, 30, 320, 320))
    body = "\n".join([
        axes(fr, xticks=[1, 3, 5], yticks=[-1, 1, 3]),
        line_curve(fr, 1, -2, 1, 5, "curve"), line_curve(fr, -1, 4, cls="curve-2"),
        guide(fr, 1, 3, 1, -1), guide(fr, 1, 3, 5, 3), guide(fr, 4, 0, 1, -1), guide(fr, 4, 0, 5, 3),
        point(fr, 1, -1, "point", "A"), point(fr, 5, 3, "point", "B"), point(fr, 3, 1, "point-key", "M"),
        point(fr, 1, 3, "point", "P"), point(fr, 4, 0, "point", "Q"),
        label(fr, 1, -1, "A(1, −1)", SM, "start", 8, 16), label(fr, 5, 3, "B(5, 3)", SM, "start", 8, 4),
        label(fr, 3, 1, "M(3, 1)", WK, "start", 8, -8),
        label(fr, 1, 3, "P", SM, "end", -8, -8), label(fr, 4, 0, "Q", SM, "start", 8, 18),
    ])
    return figure(
        "fig-cg-bisector", (440, 400),
        "Segment AB from A(1, minus 1) to B(5, 3) in black and its perpendicular bisector y equals minus x plus 4 in blue, "
        "passing through the midpoint M(3, 1). Two points on the bisector, P(1, 3) and Q(4, 0), are joined by dashed lines "
        "to A and B and are equally far from each end.",
        [panel(fr, body)],
        "<strong>Perpendicular bisector = every point equally far from A and B.</strong> AB has gradient 1 and midpoint (3, 1), so "
        "the bisector has gradient −1: y − 1 = −(x − 3), i.e. y = −x + 4. Any point on it has equal distances to A and B: PA = PB = 4 for P(1, 3), QA = QB = √10 for Q(4, 0).")


def f_circle():
    """(x - 3)^2 + (y + 1)^2 = 25, i.e. x^2 + y^2 - 6x + 2y - 15 = 0."""
    fr = Frame((-4, 10), (-8, 6), (60, 30, 350, 350))
    body = "\n".join([
        axes(fr, xticks=[-2, 3, 8], yticks=[-5, 3]),
        circle(fr, 3, -1, 25), guide(fr, 3, -1, 7, 2, "dim"),
        point(fr, 3, -1, "point-key", "centre"), point(fr, 7, 2, "point", "P"),
        point(fr, 0, 3, "point", "yint-up"), point(fr, 0, -5, "point", "yint-down"),
        label(fr, 3, -1, "centre (3, −1)", WK, "end", -8, 18), label(fr, 7, 2, "(7, 2)", SM, "start", 8, -4),
        label(fr, 5.2, 0.4, "r = 5", WK, "start", 6, 0),
        label(fr, 0, 3, "(0, 3)", SM, "end", -8, -6), label(fr, 0, -5, "(0, −5)", SM, "end", -8, 16),
    ])
    return figure(
        "fig-cg-circle", (470, 440),
        "A circle with centre (3, minus 1) and radius 5. A dashed radius runs from the centre to the point (7, 2). The circle "
        "crosses the y-axis at (0, 3) and (0, minus 5).",
        [panel(fr, body)],
        "<strong>Centre and radius are read straight from the equation.</strong> (x − 3)² + (y + 1)² = 25 has centre (3, −1) "
        "and radius 5. Expanded it is x² + y² − 6x + 2y − 15 = 0. Setting x = 0 gives (y + 1)² = 16, so the y-intercepts are "
        "y = 3 and y = −5.")


def f_diameter():
    """Diameter A(-2, 1), B(6, 5): centre (2, 3), (x - 2)^2 + (y - 3)^2 = 20; D(0, 7) subtends a right angle."""
    fr = Frame((-4, 8), (-3, 9), (60, 30, 360, 360))
    body = "\n".join([
        axes(fr, xticks=[-2, 2, 6], yticks=[1, 5, 7]),
        circle(fr, 2, 3, 20), guide(fr, -2, 1, 6, 5), guide(fr, -2, 1, 0, 7), guide(fr, 0, 7, 6, 5),
        point(fr, -2, 1, "point", "A"), point(fr, 6, 5, "point", "B"), point(fr, 2, 3, "point-key", "C"),
        point(fr, 0, 7, "point", "D"),
        label(fr, -2, 1, "A(−2, 1)", SM, "end", -8, 16), label(fr, 6, 5, "B(6, 5)", SM, "start", 8, 4),
        label(fr, 2, 3, "C(2, 3)", WK, "start", 8, 16), label(fr, 0, 7, "D(0, 7)", SM, "end", -8, -6),
        label(fr, 0.3, 6.2, "90°", WK, "start", 12, 24),
    ])
    return figure(
        "fig-cg-diameter", (480, 440),
        "A circle with diameter AB from A(minus 2, 1) to B(6, 5). The centre C(2, 3) is the midpoint of AB. The point D(0, 7) "
        "on the circle is joined to A and B, and the angle at D is a right angle.",
        [panel(fr, body)],
        "<strong>Diameter endpoints give the centre (midpoint) and radius (half the length).</strong> C = (2, 3), "
        "r² = 4² + 2² = 20, so (x − 2)² + (y − 3)² = 20. Any point D on the circle makes ∠ADB = 90°: here DA = (−2, −6) "
        "and DB = (6, −2) have dot product −12 + 12 = 0.")


def f_tangent_point():
    """Circle (x - 1)^2 + (y - 2)^2 = 25; tangent at T(4, 6) has gradient -3/4 (radius gradient 4/3)."""
    fr = Frame((-6, 10), (-4, 12), (50, 30, 352, 352))
    body = "\n".join([
        axes(fr, xticks=[-4, 4, 8], yticks=[-2, 6, 10]),
        circle(fr, 1, 2, 25), line_curve(fr, -0.75, 9, cls="curve-2"), guide(fr, 1, 2, 4, 6, "dim"),
        point(fr, 1, 2, "point-key", "centre"), point(fr, 4, 6, "point", "T"),
        label(fr, 1, 2, "C(1, 2)", WK, "end", -8, 18), label(fr, 4, 6, "T(4, 6)", SM, "start", 8, 18),
        label(fr, 2.3, 3.8, "gradient 4/3", WK, "end", -8, 0),
        label(fr, 6, 4.5, "tangent: gradient −3/4", SM, "start", 6, 4),
    ])
    return figure(
        "fig-cg-tangent-point", (450, 430),
        "A circle with centre C(1, 2) and radius 5. A dashed radius goes to T(4, 6) with gradient 4 over 3, and the blue "
        "tangent line at T has gradient minus 3 over 4, perpendicular to the radius.",
        [panel(fr, body)],
        "<strong>Tangent ⊥ radius.</strong> The radius CT has gradient (6 − 2)/(4 − 1) = 4/3, so the tangent has gradient "
        "−3/4: y − 6 = −¾(x − 4), i.e. 3x + 4y = 36. Check: 4/3 × (−3/4) = −1.")


def f_line_circle():
    """x^2 + y^2 = 20 against y = 2x + k: substituting gives 5x^2 + 4kx + k^2 - 20 = 0, discriminant 400 - 4k^2."""
    specs = [(40, 8, "two points", "Δ = 144 > 0"), (270, 10, "tangent at (−4, 2)", "Δ = 0"),
             (500, 12, "no contact", "Δ = −176 < 0")]
    panels = []
    for left, k, res, dl in specs:
        fr = Frame((-7, 7), (-7, 7), (left, 56, 200, 200))
        parts = [axes(fr), circle(fr, 0, 0, 20), line_curve(fr, 2, k, cls="curve-2")]
        if k == 8:
            parts += [point(fr, -2, 4, "point", "hit-1"), point(fr, -4.4, -0.8, "point", "hit-2")]
        elif k == 10:
            parts += [point(fr, -4, 2, "point-key", "contact")]
        parts += [text_px(left + 100, 56 + 200 + 28, dl, "label label-sm label-work", "middle"),
                  text_px(left + 100, 56 + 200 + 48, res, "label label-sm", "middle")]
        panels.append(panel(fr, "\n".join(parts), f"y = 2x + {k}"))
    return figure(
        "fig-cg-line-circle", (740, 330),
        "The circle x squared plus y squared equals 20 with three parallel lines y equals 2x plus k. For k equal to 8 the line "
        "cuts the circle at two points; for k equal to 10 it touches at (minus 4, 2); for k equal to 12 it misses.",
        panels,
        "<strong>Substitute, then read the discriminant.</strong> x² + (2x + k)² = 20 gives 5x² + 4kx + k² − 20 = 0 with "
        "Δ = 16k² − 20(k² − 20) = 400 − 4k². So two points for −10 &lt; k &lt; 10, tangent for k = ±10, none for |k| &gt; 10. "
        "At tangency the repeated root is x = −B/2A = −4k/10 = −4, giving the point of contact (−4, 2).", wide=True)


def f_chord():
    """x^2 + y^2 = 25 and y = x + 1 meet at (3, 4) and (-4, -3); midpoint (-1/2, 1/2) lies on y = -x."""
    fr = Frame((-7, 7), (-7, 7), (60, 30, 350, 350))
    body = "\n".join([
        axes(fr, xticks=[-4, 4], yticks=[-4, 4]),
        circle(fr, 0, 0, 25), line_curve(fr, 1, 1, cls="curve-2"), line_curve(fr, -1, 0, cls="curve-3"),
        point(fr, 3, 4, "point", "P1"), point(fr, -4, -3, "point", "P2"),
        point(fr, -0.5, 0.5, "point-key", "M"), point(fr, 0, 0, "point", "O"),
        label(fr, 3, 4, "(3, 4)", SM, "start", 8, -4), label(fr, -4, -3, "(−4, −3)", SM, "end", -8, 16),
        label(fr, -0.5, 0.5, "M(−½, ½)", WK, "end", -10, -10), label(fr, 0, 0, "O", SM, "start", 6, 18),
    ])
    return figure(
        "fig-cg-chord", (480, 440),
        "The circle x squared plus y squared equals 25 cut by the line y equals x plus 1 at (3, 4) and (minus 4, minus 3). "
        "The dashed line y equals minus x runs from the centre O at right angles to the chord and meets it at its midpoint "
        "M(minus one half, one half).",
        [panel(fr, body)],
        "<strong>The perpendicular from the centre bisects the chord.</strong> Substituting y = x + 1 gives x² + x − 12 = 0, so "
        "x = 3 or −4. The midpoint is (−½, ½), which lies on y = −x. Chord length = √(7² + 7²) = 7√2, "
        "or via the centre: 2√(25 − (1/√2)²) = 2√(49/2) = 7√2.")


def f_external_tangents():
    """(x - 2)^2 + (y - 3)^2 = 20 and E(6, 6): tangent length sqrt(25 - 20) = sqrt 5, contact points (4, 7) and (6.4, 3.8)."""
    fr = Frame((-4, 10), (-4, 10), (60, 30, 350, 350))
    body = "\n".join([
        axes(fr, xticks=[-2, 2, 6], yticks=[-2, 6]),
        circle(fr, 2, 3, 20),
        line_curve(fr, -0.5, 9, cls="curve-2"), line_curve(fr, -5.5, 39, cls="curve-3"),
        guide(fr, 2, 3, 4, 7, "dim"), guide(fr, 2, 3, 6.4, 3.8, "dim"),
        point(fr, 2, 3, "point-key", "C"), point(fr, 6, 6, "point", "E"),
        point(fr, 4, 7, "point", "T1"), point(fr, 6.4, 3.8, "point", "T2"),
        label(fr, 2, 3, "C(2, 3)", WK, "end", -8, 18), label(fr, 6, 6, "E(6, 6)", SM, "start", 8, -6),
        label(fr, 4, 7, "(4, 7)", SM, "end", -8, -6), label(fr, 6.4, 3.8, "(6.4, 3.8)", SM, "start", 8, 18),
    ])
    return figure(
        "fig-cg-external-tangents", (480, 440),
        "A circle with centre C(2, 3) and radius root 20, and an outside point E(6, 6). Two tangents from E touch the circle at "
        "(4, 7) and (6.4, 3.8). The first tangent has gradient minus one half and the second gradient minus 5.5. Dashed radii "
        "to the contact points meet the tangents at right angles.",
        [panel(fr, body)],
        "<strong>Two tangents from one outside point.</strong> CE² = 4² + 3² = 25 &gt; 20 = r², so E is outside and each tangent "
        "has length √(25 − 20) = √5. The tangents are y = −½x + 9 and y = −5.5x + 39 (both from discriminant = 0 on the line "
        "through E); a point inside would have CP² &lt; 20 and no tangent at all.")


FIGURES = {"segment": f_segment, "parallel_perp": f_parallel_perp, "bisector": f_bisector, "circle": f_circle,
           "diameter": f_diameter, "tangent_point": f_tangent_point, "line_circle": f_line_circle,
           "chord": f_chord, "external_tangents": f_external_tangents}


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
