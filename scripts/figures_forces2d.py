#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md (authoring helper, not run by the build).

    python3 scripts/figures_forces2d.py OUT_DIR [--apply Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md]

Same workflow as figures_force.py: every force is an arrow drawn to the stated scale, and
scripts/check_figures.py reads each arrow's two ends back from the finished note and compares them with
the hand-worked vectors in scripts/expect_forces2d.py (3-4-5 and 30-60-90 triangles keep the numbers exact).
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arc, axes, box, figure, force_arrow, guide, label, line_curve, panel, point, splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"
S3 = math.sqrt(3)


def f_resolve():
    """A 50 N force at tan(theta) = 3/4 to the horizontal: components 40 N and 30 N (10 N per unit)."""
    fr = Frame((-1, 6), (-1, 5), (50, 40, 420, 360))
    body = "\n".join([
        axes(fr, xticks=[], yticks=[]), arc(fr, 0, 0, 0.64, 0, math.atan2(3, 4), "curve-2"),
        force_arrow(fr, 0, 0, 4, 3), force_arrow(fr, 0, 0, 4, 0), force_arrow(fr, 4, 0, 4, 3),
        point(fr, 0, 0, "point-key", "O"),
        label(fr, 2, 1.5, "F = 50 N", WK, "end", -8, -4), label(fr, 2, 0, "F cos θ = 40 N", SM, "middle", 0, 20),
        label(fr, 4, 1.5, "F sin θ = 30 N", SM, "start", 8, 4), label(fr, 0.8, 0.3, "θ", SM, "start", 4, 0),
        text_px(260, 40 + 360 + 26, "scale: 10 N per unit; tan θ = 3/4", "label label-sm", "middle")])
    return figure(
        "fig-m3-resolve", (520, 450),
        "A force of 50 N at an angle theta above the horizontal, drawn to a scale of 10 N per unit as an arrow from the origin to (4, 3), "
        "with its horizontal component of 40 N along the x-axis and its vertical component of 30 N up from the end of that.",
        [panel(fr, body)],
        "<strong>Resolve a force into two perpendicular parts.</strong> Along the angle: F cos θ is the part next to θ, F sin θ the part "
        "opposite it. With F = 50 and tan θ = 3/4 (cos θ = 0.8, sin θ = 0.6): components 40 N and 30 N. The two parts together "
        "are exactly the original force (40² + 30² = 50²).")


def f_resultant():
    """Two perpendicular forces 30 N and 40 N give 50 N; forces 3 N and 5 N at 60 degrees give 7 N."""
    f1 = Frame((-1, 5), (-1, 5), (30, 56, 270, 270))
    f2 = Frame((-1, 7), (-1, 5), (340, 56, 360, 270))
    h = 5 * S3 / 2
    p1 = "\n".join([
        guide(f1, 3, 0, 3, 4), guide(f1, 0, 4, 3, 4),
        force_arrow(f1, 0, 0, 3, 0), force_arrow(f1, 0, 0, 0, 4), force_arrow(f1, 0, 0, 3, 4),
        label(f1, 1.5, 0, "30 N", SM, "middle", 0, 18), label(f1, 0, 2, "40 N", SM, "end", -8, 4),
        label(f1, 1.5, 2, "R = 50 N", WK, "start", 8, 18),
        text_px(165, 56 + 270 + 24, "R² = 30² + 40²,  tan α = 4/3", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        guide(f2, 3, 0, 5.5, h), guide(f2, 2.5, h, 5.5, h),
        force_arrow(f2, 0, 0, 3, 0), force_arrow(f2, 0, 0, 2.5, h), force_arrow(f2, 0, 0, 5.5, h),
        label(f2, 1.5, 0, "3 N", SM, "middle", 0, 18), label(f2, 1.25, h / 2, "5 N", SM, "end", -6, 0),
        label(f2, 2.75, h / 2, "R = 7 N", WK, "start", 6, 14), label(f2, 0.4, 0.3, "60°", SM, "start", 0, 0),
        text_px(520, 56 + 270 + 24, "R² = 3² + 5² + 2·3·5·cos 60° = 49", "label label-sm label-work", "middle")])
    return figure(
        "fig-m3-resultant", (740, 390),
        "Left: forces of 30 N along the x-axis and 40 N along the y-axis, with a completed rectangle and the 50 N resultant along "
        "its diagonal. Right: forces of 3 N and 5 N at an angle of 60 degrees, with a completed parallelogram and the 7 N "
        "resultant along its diagonal.",
        [panel(f1, p1, "at right angles"), panel(f2, p2, "at a general angle")],
        "<strong>The resultant is the diagonal of the parallelogram of the two forces.</strong> At right angles: "
        "R = √(30² + 40²) = 50 N, at angle α to the 30 N force with tan α = 40/30. In general R² = P² + Q² + 2PQ cos φ "
        "for the angle φ between the two forces: 9 + 25 + 15 = 49, so R = 7 N.", wide=True)


def f_suspended():
    """W = 60 N hung from strings at 30 and 60 degrees to the horizontal: T1 = 30 N, T2 = 30 sqrt3 N."""
    f1 = Frame((-4, 4), (-7, 6), (40, 56, 208, 338))
    f2 = Frame((-3, 5), (-7, 1), (380, 56, 208, 208))
    t1 = (-3 * math.cos(math.radians(30)), 3 * math.sin(math.radians(30)))   # 30 N at 30 deg, scale 10 N per unit
    t2 = (3 * S3 * math.cos(math.radians(60)), 3 * S3 * math.sin(math.radians(60)))
    c = 3 * S3 / 2
    p1 = "\n".join([
        force_arrow(f1, 0, 0, 0, -6), force_arrow(f1, 0, 0, t1[0], t1[1]), force_arrow(f1, 0, 0, t2[0], t2[1]),
        point(f1, 0, 0, "point-key", "knot"),
        label(f1, 0, -6, "W = 60 N", SM, "start", 8, 4), label(f1, t1[0], t1[1], "T₁ = 30 N", SM, "end", -6, -6),
        label(f1, t2[0], t2[1], "T₂ = 30√3 N", SM, "start", 6, -6),
        text_px(144, 56 + 338 + 24, "scale: 10 N per unit", "label label-sm", "middle")])
    p2 = "\n".join([
        force_arrow(f2, 0, 0, 0, -6), force_arrow(f2, 0, -6, t2[0], t2[1] - 6), force_arrow(f2, t2[0], t2[1] - 6, 0, 0),
        label(f2, 0, -3, "W", SM, "end", -8, 4), label(f2, 1.3, -4.7, "T₂", SM, "start", 6, 6), label(f2, 1.4, -0.75, "T₁", SM, "start", 4, 4),
        text_px(484, 56 + 208 + 24, "closed triangle: W + T₂ + T₁ = 0", "label label-sm label-work", "middle")])
    return figure(
        "fig-m3-suspended", (740, 440),
        "Left: three forces on the knot where a 60 N weight is hung from two strings, one at 30 degrees to the horizontal on the left "
        "(tension 30 N) and one at 60 degrees on the right (tension 30 root 3 N). Right: the same three forces placed head to tail, "
        "forming a closed right-angled triangle, which shows they are in equilibrium.",
        [panel(f1, p1, "forces on the knot"), panel(f2, p2, "triangle of forces")],
        "<strong>Equilibrium: resolve twice, or close the triangle.</strong> Horizontal: T₁ cos 30° = T₂ cos 60°. Vertical: "
        "T₁ sin 30° + T₂ sin 60° = 60. So T₂ = √3 T₁ and 2T₁ = 60: T₁ = 30 N, T₂ = 30√3 ≈ 52 N. Placed head to tail the "
        "three forces close into a 30°–60°–90° triangle with hypotenuse W.", wide=True)


def f_angled_pull():
    """A 10 kg block on smooth ground pulled (or pushed) by 50 N at 36.87 degrees: R = 70 N or 130 N (10 N per unit)."""
    f1 = Frame((-7, 7), (-11, 14), (40, 56, 210, 375))
    f2 = Frame((-7, 7), (-11, 14), (400, 56, 210, 375))
    p1 = "\n".join([
        box(f1, -1, -0.5, 1, 0.5), force_arrow(f1, 1, 0, 5, 3), force_arrow(f1, 0, 0.5, 0, 7.5), force_arrow(f1, 0, -0.5, 0, -10.5),
        guide(f1, 5, 3, 5, 0),
        label(f1, 5, 3, "P = 50 N", WK, "end", -4, -8), label(f1, 0, 7.5, "R = 70 N", SM, "start", 8, 4), label(f1, 0, -10.5, "W = 100 N", SM, "start", 8, 4),
        text_px(145, 56 + 375 + 22, "R + 30 = 100, so R = 70 N", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -1, -0.5, 1, 0.5), force_arrow(f2, -5, 3.5, -1, 0.5), force_arrow(f2, 0, 0.5, 0, 13.5), force_arrow(f2, 0, -0.5, 0, -10.5),
        label(f2, -5, 3.5, "P = 50 N", WK, "start", 0, -8), label(f2, 0, 13.5, "R = 130 N", SM, "start", 8, 4), label(f2, 0, -10.5, "W = 100 N", SM, "start", 8, 4),
        text_px(505, 56 + 375 + 22, "R = 100 + 30 = 130 N", "label label-sm label-work", "middle")])
    return figure(
        "fig-m3-angled-pull", (740, 490),
        "Two diagrams of a 10 kg block on smooth ground, to a scale of 10 N per unit. Left: pulled upwards at an angle by 50 N, so "
        "part of the pull lifts the block and the normal reaction falls to 70 N. Right: pushed downwards at an angle by 50 N, so "
        "the normal reaction rises to 130 N.",
        [panel(f1, p1, "pull at an angle above the horizontal"), panel(f2, p2, "push at an angle below the horizontal")],
        "<strong>An angled pull or push changes the normal reaction.</strong> Pull with tan θ = 3/4: vertical balance R + 50 sin θ = 100 gives "
        "R = 70 N; the block accelerates at 50 cos θ/10 = 4 m s⁻². Push: R = 100 + 30 = 130 N. The weight is the same; "
        "only the vertical part of the applied force changes R.", wide=True)


def _slope(fr):
    return "\n".join([axes(fr, xticks=[], yticks=[]), line_curve(fr, 0.75, 0, 0, 10, "curve"), guide(fr, 10, 7.5, 10, 0), guide(fr, 0, 0, 10, 0)])


def f_incline_eq():
    """A 10 kg block on a smooth slope (sin 0.6, cos 0.8) held by a string parallel to the slope; 20 N per unit."""
    fr = Frame((-1, 11), (-2, 9), (50, 40, 360, 330))
    body = "\n".join([
        _slope(fr),
        force_arrow(fr, 5, 3.75, 5, -1.25), force_arrow(fr, 5, 3.75, 2.6, 6.95), force_arrow(fr, 5, 3.75, 7.4, 5.55),
        point(fr, 5, 3.75, "point-key", "block"),
        label(fr, 5, -1.25, "W = 100 N", SM, "start", 8, 4), label(fr, 2.6, 6.95, "R = 80 N", SM, "end", -6, -4),
        label(fr, 7.4, 5.55, "T = 60 N", SM, "start", 14, -2), label(fr, 1.6, 0.3, "θ", SM, "start", 0, 0),
        text_px(230, 40 + 330 + 24, "scale 20 N per unit;  sin θ = 0.6, cos θ = 0.8", "label label-sm", "middle")])
    return figure(
        "fig-m3-incline-eq", (460, 420),
        "A block on a smooth slope rising to the right, held in place by a string up the slope. Three arrows from the block: the weight "
        "100 N straight down, the normal reaction 80 N at right angles to the slope, and the tension 60 N up the slope.",
        [panel(fr, body)],
        "<strong>Resolve along and across the slope.</strong> Across: R = W cos θ = 100 × 0.8 = 80 N. Along: T = W sin θ = 100 × 0.6 = "
        "60 N. The weight splits into W sin θ down the slope and W cos θ into it, so these two equations come straight from "
        "balancing those parts.")


def f_incline_motion():
    """The same slope, nothing holding the block: W resolves into 60 N down the slope and 80 N into it; a = g sin(theta) = 6."""
    fr = Frame((-1, 11), (-2, 9), (50, 40, 360, 330))
    body = "\n".join([
        _slope(fr),
        force_arrow(fr, 5, 3.75, 5, -1.25), force_arrow(fr, 5, 3.75, 2.6, 1.95), force_arrow(fr, 5, 3.75, 7.4, 0.55),
        force_arrow(fr, 5, 3.75, 2.6, 6.95),
        point(fr, 5, 3.75, "point-key", "block"),
        label(fr, 5, -1.25, "W = 100 N", SM, "start", 8, 4), label(fr, 2.6, 1.95, "W sin θ = 60 N", WK, "end", -6, 24),
        label(fr, 7.4, 0.55, "W cos θ = 80 N", SM, "start", 8, 4), label(fr, 2.6, 6.95, "R = 80 N", SM, "end", -6, -4),
        text_px(230, 40 + 330 + 24, "60 = 10a, so a = 6 m s⁻² down the slope", "label label-sm label-work", "middle")])
    return figure(
        "fig-m3-incline-motion", (460, 420),
        "The same smooth slope with nothing holding the block. The weight arrow of 100 N is shown with its two parts: 60 N along "
        "the slope downwards and 80 N into the slope, which is balanced by the 80 N normal reaction out of the slope.",
        [panel(fr, body)],
        "<strong>Unbalanced part of the weight: W sin θ.</strong> Across the slope the 80 N parts cancel (R = W cos θ). Along it "
        "the only force is W sin θ = 60 N, so 60 = 10a and a = g sin θ = 6 m s⁻² down the slope. The mass cancels, "
        "so every block slides at the same rate.")


def f_horizontal_push():
    """Block on the smooth slope held by a horizontal push P: P = W tan(theta) = 75 N, R = W / cos(theta) = 125 N."""
    f1 = Frame((-1, 11), (-2, 10), (40, 56, 330, 330))
    f2 = Frame((-1, 5), (-6, 1), (420, 56, 270, 315))
    p1 = "\n".join([
        _slope(f1),
        force_arrow(f1, 5, 3.75, 5, -1.25), force_arrow(f1, 5, 3.75, 8.75, 3.75), force_arrow(f1, 5, 3.75, 1.25, 8.75),
        point(f1, 5, 3.75, "point-key", "block"),
        label(f1, 5, -1.25, "W = 100 N", SM, "start", 8, 4), label(f1, 8.75, 3.75, "P = 75 N", WK, "end", 0, 18),
        label(f1, 1.25, 8.75, "R = 125 N", SM, "start", 8, 4),
        text_px(205, 56 + 330 + 22, "scale 20 N per unit; sin θ = 0.6", "label label-sm", "middle")])
    p2 = "\n".join([
        force_arrow(f2, 0, 0, 0, -5), force_arrow(f2, 0, -5, 3.75, -5), force_arrow(f2, 3.75, -5, 0, 0),
        label(f2, 0, -2.5, "W", SM, "end", -8, 4), label(f2, 1.9, -5, "P", SM, "middle", 0, 18), label(f2, 2.0, -2.4, "R", SM, "start", 6, 0),
        text_px(555, 56 + 315 + 22, "P = W tan θ,  R = W / cos θ", "label label-sm label-work", "middle")])
    return figure(
        "fig-m3-horizontal-push", (740, 440),
        "Left: a block on the smooth slope held by a horizontal push of 75 N into the slope, with its 100 N weight and the 125 N "
        "normal reaction. Right: the same three forces head to tail form a closed right-angled triangle with sides 75, 100 "
        "and hypotenuse 125.",
        [panel(f1, p1, "forces on the block"), panel(f2, p2, "triangle of forces")],
        "<strong>A horizontal push: use the triangle of forces.</strong> The three forces close into a right-angled triangle with "
        "W vertical and P horizontal: tan θ = P/W gives P = 100 × 3/4 = 75 N, and R is the hypotenuse, √(75² + 100²) = "
        "125 N (= W/cos θ). Resolving along the slope gives the same: P cos θ = W sin θ.", wide=True)


FIGURES = {"resolve": f_resolve, "resultant": f_resultant, "suspended": f_suspended, "angled_pull": f_angled_pull,
           "incline_eq": f_incline_eq, "incline_motion": f_incline_motion, "horizontal_push": f_horizontal_push}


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
