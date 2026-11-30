#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/04-Circular-Measure.md (authoring helper, not run by the build).

    python3 scripts/figures_circular.py OUT_DIR [--apply Pure-Mathematics-1/04-Circular-Measure.md]

Same workflow as figures_quadratics.py. Frames have equal x and y scales so arcs stay circular;
scripts/check_figures.py tests the finished note against scripts/expect_circular.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arc, arc_pts, axes, curve, figure, guide, label, line_curve, panel, point, region,
                        splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"
PI, S3 = math.pi, math.sqrt(3)


def f_radian():
    """One radian: the arc AB is as long as the radius (r = 5, theta = 1 rad ~ 57.3 degrees)."""
    fr = Frame((-1, 7), (-1, 5), (50, 30, 400, 300))
    b = (5 * math.cos(1), 5 * math.sin(1))
    body = "\n".join([
        axes(fr, xticks=[5], yticks=[]),
        region(fr, [(0, 0)] + arc_pts(0, 0, 5, 0, 1)),
        guide(fr, 0, 0, 5, 0, "dim"), guide(fr, 0, 0, b[0], b[1], "dim"),
        arc(fr, 0, 0, 25, 0, 1), arc(fr, 0, 0, 1.44, 0, 1, "curve-2"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 5, 0, "point", "A"), point(fr, b[0], b[1], "point", "B"),
        label(fr, 0, 0, "O", SM, "end", -8, 16), label(fr, 5, 0, "A", SM, "start", 8, 16),
        label(fr, b[0], b[1], "B", SM, "start", 8, -4),
        label(fr, 2.5, 0, "r = 5", SM, "middle", 0, 18),
        label(fr, 4.3, 3.0, "arc AB = r = 5", WK, "start", 6, 0),
        label(fr, 1.3, 0.45, "θ = 1 rad", WK, "start", 0, 0),
    ])
    return figure(
        "fig-cm-radian", (500, 380),
        "A circle sector with centre O, radius 5 and an angle of 1 radian between the radii OA and OB. The arc from A to B is "
        "also 5 long, the same as the radius.",
        [panel(fr, body)],
        "<strong>1 radian is the angle whose arc is as long as the radius.</strong> A whole turn has arc 2πr, so it is 2π "
        "radians: 2π rad = 360°, π rad = 180°, and 1 rad = 180°/π ≈ 57.3°. Arc length and sector area are then simply "
        "s = rθ and A = ½r²θ (θ in radians).")


def f_sector():
    """Sector r = 6, theta = pi/3: arc 2 pi, area 6 pi, perimeter 12 + 2 pi."""
    fr = Frame((-1, 8), (-1, 8), (60, 30, 360, 360))
    b = (6 * math.cos(PI / 3), 6 * math.sin(PI / 3))
    body = "\n".join([
        axes(fr, xticks=[6], yticks=[]),
        region(fr, [(0, 0)] + arc_pts(0, 0, 6, 0, PI / 3)),
        guide(fr, 0, 0, 6, 0, "dim"), guide(fr, 0, 0, b[0], b[1], "dim"), arc(fr, 0, 0, 36, 0, PI / 3),
        point(fr, 0, 0, "point-key", "O"), point(fr, 6, 0, "point", "A"), point(fr, b[0], b[1], "point", "B"),
        label(fr, 3, 0, "r = 6", SM, "middle", 0, 18), label(fr, 1.5, 2.6, "r = 6", SM, "end", -4, 0),
        label(fr, 5.6, 3.6, "arc = 6 × π/3 = 2π", WK, "start", 4, 0),
        label(fr, 2.4, 1.2, "θ = π/3", WK, "middle", 0, 0),
        label(fr, 3.0, 5.4, "area = ½ × 36 × π/3 = 6π", SM, "start", 14, -4),
    ])
    return figure(
        "fig-cm-sector", (480, 440),
        "A shaded sector with centre O, radius 6 and angle pi over 3 radians, between the radii OA along the x-axis and OB.",
        [panel(fr, body)],
        "<strong>Sector formulas.</strong> With θ = π/3 and r = 6: arc length s = rθ = 2π, area A = ½r²θ = 6π, and the "
        "perimeter is 2r + s = 12 + 2π ≈ 18.28. The perimeter always includes the two straight radii.")


def f_segment():
    """Segment of a circle r = 8, theta = pi/2: sector - triangle = 16 pi - 32; chord 8 sqrt 2."""
    fr = Frame((-2, 10), (-2, 10), (50, 30, 360, 360))
    body = "\n".join([
        axes(fr, xticks=[8], yticks=[8]),
        region(fr, arc_pts(0, 0, 8, 0, PI / 2)),
        guide(fr, 0, 0, 8, 0, "dim"), guide(fr, 0, 0, 0, 8, "dim"),
        arc(fr, 0, 0, 64, 0, PI / 2), line_curve(fr, -1, 8, 0, 8, "curve-2"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 8, 0, "point", "A"), point(fr, 0, 8, "point", "B"),
        label(fr, 4, 0, "r = 8", SM, "middle", 0, 18),
        label(fr, 4, 4, "chord = 8√2", WK, "end", -8, 18),
        label(fr, 1.2, 1.2, "triangle 32", SM, "start", 0, 0),
        label(fr, 5.3, 5.8, "segment", WK, "start", 8, -10),
    ])
    return figure(
        "fig-cm-segment", (460, 420),
        "A circle of radius 8 with centre O and a right angle at O between OA and OB. The chord AB cuts off a shaded "
        "segment between the chord and the arc; the right-angled triangle OAB is the unshaded part of the sector.",
        [panel(fr, body)],
        "<strong>Segment = sector − triangle.</strong> r = 8, θ = π/2: sector ½r²θ = 16π, triangle ½r² sin θ = 32, so the "
        "segment is 16π − 32 ≈ 18.27. Its perimeter is the arc 4π plus the chord 2r sin(θ/2) = 8√2.")


def f_chord_triangle():
    """r = 6, theta = 2 pi/3 at O: chord 6 sqrt 3, distance OM = 3, triangle area 9 sqrt 3."""
    fr = Frame((-7, 7), (-1, 7), (50, 30, 420, 240))
    a, b = (-3 * S3, 3.0), (3 * S3, 3.0)
    body = "\n".join([
        axes(fr, xticks=[], yticks=[3]),
        region(fr, arc_pts(0, 0, 6, PI / 6, 5 * PI / 6)),
        guide(fr, 0, 0, a[0], a[1], "dim"), guide(fr, 0, 0, b[0], b[1], "dim"), guide(fr, 0, 0, 0, 3),
        arc(fr, 0, 0, 36, PI / 6, 5 * PI / 6), line_curve(fr, 0, 3, a[0], b[0], "curve-2"),
        point(fr, 0, 0, "point-key", "O"), point(fr, a[0], a[1], "point", "A"), point(fr, b[0], b[1], "point", "B"),
        point(fr, 0, 3, "point", "M"),
        label(fr, a[0], a[1], "A", SM, "end", -8, 16), label(fr, b[0], b[1], "B", SM, "start", 8, 16),
        label(fr, 0, 0, "O", SM, "start", 8, 16), label(fr, 0, 3, "M", SM, "start", 8, -6),
        label(fr, -2.6, 1.4, "r = 6", SM, "end", 0, 0), label(fr, 0, 1.5, "OM = 3", SM, "start", 6, 4),
        label(fr, 0, 4.6, "segment", WK, "middle", 0, 0), label(fr, b[0], 3, "chord = 6√3", WK, "end", -10, -8),
    ])
    return figure(
        "fig-cm-chord-triangle", (520, 310),
        "A circle sector with centre O, radius 6 and angle 2 pi over 3, with the chord AB drawn horizontally at height 3 above "
        "O. The foot of the perpendicular from O is the midpoint M of the chord, and the cap above the chord is shaded.",
        [panel(fr, body)],
        "<strong>Halve the isosceles triangle.</strong> The perpendicular OM bisects the angle and the chord: AM = r sin(θ/2) = "
        "3√3, OM = r cos(θ/2) = 3. So the chord is 2r sin(θ/2) = 6√3 and the triangle's area is ½r² sin θ = 9√3. Segment "
        "area = ½r²(θ − sin θ) = 18(2π/3 − √3/2).")


def f_annular():
    """Annular sector: outer R = 9, inner r = 5, theta = pi/3: area 28 pi/3, perimeter 14 pi/3 + 8."""
    fr = Frame((-1, 11), (-1, 10), (50, 30, 360, 330))
    th = PI / 3
    o = (9 * math.cos(th), 9 * math.sin(th))
    i = (5 * math.cos(th), 5 * math.sin(th))
    body = "\n".join([
        axes(fr, xticks=[5, 9], yticks=[]),
        region(fr, arc_pts(0, 0, 9, 0, th) + arc_pts(0, 0, 5, th, 0)),
        guide(fr, 0, 0, 5, 0, "dim"), guide(fr, 0, 0, i[0], i[1], "dim"),
        guide(fr, 5, 0, 9, 0, "dim"), guide(fr, i[0], i[1], o[0], o[1], "dim"),
        arc(fr, 0, 0, 81, 0, th), arc(fr, 0, 0, 25, 0, th, "curve-2"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 9, 0, "point", "A"), point(fr, o[0], o[1], "point", "B"),
        point(fr, 5, 0, "point", "C"), point(fr, i[0], i[1], "point", "D"),
        label(fr, 7, 0, "4", SM, "middle", 0, 18), label(fr, 9, 0, "A", SM, "start", 8, 16),
        label(fr, 5, 0, "C", SM, "middle", 0, 18), label(fr, o[0], o[1], "B", SM, "start", 6, -4),
        label(fr, i[0], i[1], "D", SM, "end", -8, 4), label(fr, 0, 0, "O", SM, "end", -8, 16),
        label(fr, 6.2, 2.4, "ring piece", WK, "middle", 0, 0),
        label(fr, 1.6, 0.5, "θ = π/3", SM, "start", 0, 0),
    ])
    return figure(
        "fig-cm-annular", (460, 400),
        "A shaded piece of a ring between two arcs with the same centre O. The outer arc AB has radius 9, the inner arc CD has "
        "radius 5, and the angle at O is pi over 3. The two straight edges AC and BD are each 4 long.",
        [panel(fr, body)],
        "<strong>Annular sector = big sector − small sector.</strong> Area = ½θ(R² − r²) = ½ × π/3 × 56 = 28π/3 ≈ 29.3. "
        "Perimeter = both arcs + both straight edges = θ(R + r) + 2(R − r) = 14π/3 + 8 ≈ 22.7. The straight edges are "
        "R − r = 4, not R.")


def f_triangle_arc():
    """Equilateral ABC (side 8) with arc DE centred at A, radius 5: shaded = triangle - sector."""
    fr = Frame((-1, 10), (-1, 9), (50, 30, 363, 330))
    th = PI / 3
    c = (4.0, 4 * S3)
    d, e = (5.0, 0.0), (5 * math.cos(th), 5 * math.sin(th))
    body = "\n".join([
        axes(fr, xticks=[5, 8], yticks=[]),
        region(fr, [(8, 0), c] + arc_pts(0, 0, 5, th, 0)),
        guide(fr, 0, 0, 8, 0, "dim"), guide(fr, 0, 0, c[0], c[1], "dim"), guide(fr, 8, 0, c[0], c[1], "dim"),
        arc(fr, 0, 0, 25, 0, th, "curve-2"),
        point(fr, 0, 0, "point-key", "A"), point(fr, 8, 0, "point", "B"), point(fr, c[0], c[1], "point", "C"),
        point(fr, d[0], d[1], "point", "D"), point(fr, e[0], e[1], "point", "E"),
        label(fr, 0, 0, "A", SM, "end", -8, 16), label(fr, 8, 0, "B", SM, "start", 8, 16),
        label(fr, c[0], c[1], "C", SM, "start", 8, -6), label(fr, 5, 0, "D", SM, "middle", 0, 18),
        label(fr, e[0], e[1], "E", SM, "end", -8, 4),
        label(fr, 1.2, 0.5, "60°", SM, "start", 0, 0), label(fr, 6.0, 2.2, "shaded", WK, "start", 0, 0),
        label(fr, 6.5, 4.6, "side 8", SM, "start", 0, 0),
    ])
    return figure(
        "fig-cm-triangle-arc", (480, 400),
        "An equilateral triangle ABC of side 8 with an arc DE of radius 5 drawn about the corner A, meeting AB at D and AC at E. "
        "The region between the arc and the opposite side BC is shaded.",
        [panel(fr, body)],
        "<strong>Triangle with an internal arc.</strong> Shaded area = triangle − sector = ½ × 8² × sin 60° − ½ × 5² × π/3 = "
        "16√3 − 25π/6 ≈ 14.6. Its perimeter is BD + CE + BC + arc DE = 3 + 3 + 8 + 5π/3 = 14 + 5π/3 ≈ 19.2: only the "
        "<em>leftover</em> parts of the sides (8 − 5), plus the arc.")


def f_two_arcs():
    """Two circles r = 5 with centres (0,0), (6,0) meet at (3, +-4): the lens has area 25(2a - sin 2a), a = arccos 3/5."""
    fr = Frame((-6, 12), (-6, 6), (40, 30, 450, 300))
    al = math.atan2(4, 3)
    body = "\n".join([
        axes(fr, xticks=[1, 5, 6], yticks=[]),
        region(fr, arc_pts(0, 0, 5, -al, al) + arc_pts(6, 0, 5, PI - al, PI + al)),
        curve_full(fr, 0, 0), curve_full(fr, 6, 0),
        arc(fr, 0, 0, 25, -al, al), arc(fr, 6, 0, 25, PI - al, PI + al, "curve-2"),
        guide(fr, 0, 0, 3, 4, "dim"), guide(fr, 0, 0, 3, -4, "dim"), guide(fr, 6, 0, 3, 4, "dim"), guide(fr, 6, 0, 3, -4, "dim"),
        point(fr, 0, 0, "point-key", "O1"), point(fr, 6, 0, "point-key", "O2"),
        point(fr, 3, 4, "point", "P"), point(fr, 3, -4, "point", "Q"),
        label(fr, 0, 0, "O₁", SM, "end", -8, 16), label(fr, 6, 0, "O₂", SM, "start", 8, 16),
        label(fr, 3, 4, "P(3, 4)", SM, "start", 10, -6), label(fr, 3, -4, "Q(3, −4)", SM, "start", 10, 16),
        label(fr, 3, 0, "lens", WK, "middle", 0, -6),
    ])
    return figure(
        "fig-cm-two-arcs", (540, 390),
        "Two circles of radius 5, one centred at O1 (0, 0) and one at O2 (6, 0), overlap in a shaded lens-shaped region. They "
        "meet at P(3, 4) and Q(3, minus 4); dashed radii join each centre to P and Q.",
        [panel(fr, body)],
        "<strong>Region bounded by two arcs = two equal segments.</strong> Each radius to P makes angle α with the line of centres, "
        "cos α = 3/5, so α = 0.927 and the angle at each centre is 2α = 1.855 rad. Lens area = 2 × ½r²(2α − sin 2α) = "
        "25(1.855 − 0.96) ≈ 22.4, and its perimeter is two arcs, 2 × 5 × 1.855 ≈ 18.5.", wide=False)


def curve_full(fr, h, k):
    from svg_graphs import circle
    return circle(fr, h, k, 25, "curve-3")


def f_reconstruct():
    """Sector of perimeter 20: A(r) = 10r - r^2; area 24 is reached at r = 4 and r = 6, the maximum 25 at r = 5."""
    fr = Frame((-1, 11), (-5, 30), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[2, 4, 5, 6, 8, 10], yticks=[24], xlabel="r", ylabel="A"),
        guide(fr, 0, 24, 10, 24), guide(fr, 4, 0, 4, 24), guide(fr, 6, 0, 6, 24), guide(fr, 5, 0, 5, 25),
        curve(fr, [-1, 10, 0], 0, 10),
        point(fr, 4, 24, "point", "r4"), point(fr, 6, 24, "point", "r6"), point(fr, 5, 25, "point-key", "peak"),
        label(fr, 5, 25, "max (5, 25): θ = 2", WK, "middle", 0, -16),
        label(fr, 4, 0, "r = 4, θ = 3", SM, "end", -6, -8), label(fr, 6, 0, "r = 6, θ = 4/3", SM, "start", 6, -8),
    ])
    return figure(
        "fig-cm-reconstruct", (560, 390),
        "Graph of the sector area A equals 10r minus r squared against the radius r for a sector of perimeter 20. The curve "
        "is a downward parabola with maximum 25 at r equals 5. The line A equals 24 meets it at r equals 4 and r equals 6.",
        [panel(fr, body)],
        "<strong>Rebuilding r and θ from two facts.</strong> Perimeter 20: 2r + rθ = 20, so rθ = 20 − 2r and "
        "A = ½r(rθ) = 10r − r². Area 25 gives (r − 5)² = 0, so r = 5 and θ = 2 rad (a repeated root: this is the largest "
        "area a perimeter of 20 can enclose). Area 24 gives r = 4 (θ = 3) or r = 6 (θ = 4/3): two sectors fit.")


def f_rev_r1():
    """Review R1: equilateral PQR, side 5, with P at the origin (so the arc centre is exact); arc radius PM = 5 sqrt3 / 2
    touches QR at M. Shaded: the two corners."""
    r = 5 * S3 / 2
    fr = Frame((-3.1, 3.1), (-r - 0.8, 0.67), (40, 30, 372, 348))
    q, rr, m = (-2.5, -r), (2.5, -r), (0, -r)
    x_ = (r * math.cos(4 * PI / 3), r * math.sin(4 * PI / 3))
    y_ = (r * math.cos(5 * PI / 3), r * math.sin(5 * PI / 3))
    body = "\n".join([
        region(fr, [q, m] + arc_pts(0, 0, r, 3 * PI / 2, 4 * PI / 3)),
        region(fr, [rr, y_] + arc_pts(0, 0, r, 5 * PI / 3, 3 * PI / 2)),
        guide(fr, *q, *rr, "dim"), guide(fr, *q, 0, 0, "dim"), guide(fr, *rr, 0, 0, "dim"),
        guide(fr, 0, 0, *m),
        arc(fr, 0, 0, r * r, 4 * PI / 3, 5 * PI / 3, "curve-2"),
        point(fr, 0, 0, "point-key", "P"), point(fr, *q, "point", "Q"), point(fr, *rr, "point", "R"),
        point(fr, *m, "point", "M"), point(fr, *x_, "point", "X"), point(fr, *y_, "point", "Y"),
        label(fr, 0, 0, "P", SM, "middle", 0, -12), label(fr, *q, "Q", SM, "end", -8, 16),
        label(fr, *rr, "R", SM, "start", 8, 16), label(fr, *m, "M", SM, "middle", 0, 20),
        label(fr, *x_, "X", SM, "end", -8, 0), label(fr, *y_, "Y", SM, "start", 8, 0),
        label(fr, -1.5, -1.73, "5 cm", SM, "end", -6, 0), label(fr, 1.5, -1.73, "5 cm", SM, "start", 6, 0),
    ])
    return figure(
        "fig-cm-rev-r1", (450, 410),
        "An equilateral triangle PQR with side 5 cm, P at the top and QR along the bottom. M is the midpoint of QR. An arc "
        "centred at P touches QR at M and cuts PQ at X and PR at Y. The two corner pieces near Q and R, outside the arc, "
        "are shaded.",
        [panel(fr, body)],
        "<strong>Diagram for R1.</strong> The shaded region is the two corner pieces at Q and R, outside the arc XMY. "
        "The arc touches QR at M, so its radius is the height PM.")


def f_rev_r3():
    """Review R3: right angle at B, AB = 4, angle CAB = alpha (drawn at 0.8 rad); arc DE centre A, radius 2."""
    al = 0.8
    fr = Frame((-0.6, 4.8), (-0.8, 4.6), (40, 30, 324, 324))
    c = (4, 4 * math.tan(al))
    d = (2 * math.cos(al), 2 * math.sin(al))
    body = "\n".join([
        region(fr, [(2, 0), (4, 0), c, d] + arc_pts(0, 0, 2, al, 0)),
        guide(fr, 0, 0, 4, 0, "dim"), guide(fr, 4, 0, c[0], c[1], "dim"), guide(fr, 0, 0, c[0], c[1], "dim"),
        guide(fr, 3.75, 0, 3.75, 0.25), guide(fr, 3.75, 0.25, 4, 0.25),
        arc(fr, 0, 0, 4, 0, al, "curve-2"),
        point(fr, 0, 0, "point-key", "A"), point(fr, 4, 0, "point", "B"), point(fr, c[0], c[1], "point", "C"),
        point(fr, 2, 0, "point", "E"), point(fr, d[0], d[1], "point", "D"),
        label(fr, 0, 0, "A", SM, "end", -8, 16), label(fr, 4, 0, "B", SM, "start", 8, 16),
        label(fr, c[0], c[1], "C", SM, "start", 8, 4), label(fr, 2, 0, "E", SM, "middle", 0, 20),
        label(fr, d[0], d[1], "D", SM, "end", -8, -4), label(fr, 0.55, 0.2, "α", SM, "start", 0, 0),
        label(fr, 3, 0, "4 cm", SM, "middle", 0, 20), label(fr, 1, 0.4, "2 cm", SM, "middle", 0, 0),
    ])
    return figure(
        "fig-cm-rev-r3", (420, 390),
        "A right-angled triangle ABC with the right angle at B. AB is 4 cm along the bottom and the angle at A is alpha. "
        "An arc of radius 2 cm centred at A meets AB at E and AC at D. The part of the triangle outside the arc is shaded.",
        [panel(fr, body)],
        "<strong>Diagram for R3.</strong> The shaded region is triangle ABC minus the sector ADE. Its edges are EB, BC, "
        "CD and the arc DE.")


def f_rev_r5():
    """Review R5 with theta = pi/3, r = 4: C = (2, 0) foot of the perpendicular from B; arc AD centre C, radius 2, D = (2, 2)."""
    fr = Frame((-0.6, 4.8), (-0.8, 4.2), (40, 30, 324, 300))
    b = (2, 2 * S3)
    body = "\n".join([
        region(fr, arc_pts(0, 0, 4, 0, PI / 3) + [(2, 2)] + arc_pts(2, 0, 2, PI / 2, 0)),
        guide(fr, 0, 0, 4, 0, "dim"), guide(fr, 0, 0, b[0], b[1], "dim"), guide(fr, 2, 0, b[0], b[1], "dim"),
        guide(fr, 2, 0, 2.25, 0), guide(fr, 2, 0.25, 2.25, 0.25), guide(fr, 2.25, 0, 2.25, 0.25),
        arc(fr, 0, 0, 16, 0, PI / 3), arc(fr, 2, 0, 4, 0, PI / 2, "curve-2"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 4, 0, "point", "A"), point(fr, b[0], b[1], "point", "B"),
        point(fr, 2, 0, "point", "C"), point(fr, 2, 2, "point", "D"),
        label(fr, 0, 0, "O", SM, "end", -8, 16), label(fr, 4, 0, "A", SM, "start", 8, 16),
        label(fr, b[0], b[1], "B", SM, "middle", 0, -12), label(fr, 2, 0, "C", SM, "middle", 0, 20),
        label(fr, 2, 2, "D", SM, "end", -8, 4), label(fr, 0.5, 0.2, "θ", SM, "start", 0, 0),
        label(fr, 1, 1.73, "r", SM, "end", -6, 0),
    ])
    return figure(
        "fig-cm-rev-r5", (420, 370),
        "A sector OAB with centre O, OA along the bottom and angle AOB theta. C is on OA with BC perpendicular to OA. "
        "D is on BC, and a second arc from A to D is centred at C. The region ABD between the two arcs is shaded.",
        [panel(fr, body)],
        "<strong>Diagram for R5</strong> (drawn with θ = π/3, r = 4, as in part (b)). The shaded region ABD is bounded by "
        "the arc AB (centre O), the straight piece BD and the arc DA (centre C).")


FIGURES = {"radian": f_radian, "sector": f_sector, "segment": f_segment, "chord_triangle": f_chord_triangle,
           "annular": f_annular, "triangle_arc": f_triangle_arc, "two_arcs": f_two_arcs, "reconstruct": f_reconstruct,
           "rev_r1": f_rev_r1, "rev_r3": f_rev_r3, "rev_r5": f_rev_r5}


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
