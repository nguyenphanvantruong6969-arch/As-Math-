#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md (authoring helper, not run by the build).

    python3 scripts/figures_force.py OUT_DIR [--apply Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md]

Same workflow as figures_quadratics.py. Force diagrams use one stated scale per figure (arrow length proportional to
the force); scripts/check_figures.py reads each arrow's two ends back from the finished note and compares them with
the hand-worked vectors in scripts/expect_force.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, box, figure, force_arrow, guide, label, line_curve, curve, panel, point, region,
                        splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def f_resultant():
    """A 50 kg block: drive 400 N, resistance 150 N, weight 500 N, reaction 500 N; scale 1 unit = 100 N."""
    f1 = Frame((-4, 7), (-7, 7), (40, 50, 264, 336))
    f2 = Frame((-1, 7), (-3, 3), (400, 120, 288, 216))
    p1 = "\n".join([
        box(f1, -1, -0.6, 1, 0.6),
        force_arrow(f1, 1, 0, 5, 0), force_arrow(f1, -1, 0, -2.5, 0), force_arrow(f1, 0, -0.6, 0, -5.6), force_arrow(f1, 0, 0.6, 0, 5.6),
        label(f1, 5, 0, "drive 400 N", SM, "end", 0, -8), label(f1, -1.75, 0, "150 N", SM, "middle", 0, -8),
        label(f1, 0, -5.6, "weight 500 N", SM, "start", 8, 4), label(f1, 0, 5.6, "reaction 500 N", SM, "start", 8, 4),
        text_px(172, 50 + 336 + 22, "vertical forces cancel", "label label-sm", "middle")])
    p2 = "\n".join([
        force_arrow(f2, 0, 1.5, 4, 1.5), force_arrow(f2, 0, 0.3, -1.5, 0.3), force_arrow(f2, 0, -1.2, 2.5, -1.2),
        label(f2, 4, 1.5, "400 N", SM, "start", 6, 4), label(f2, -1.5, 0.3, "150 N", SM, "end", -6, 4),
        label(f2, 2.5, -1.2, "resultant 250 N", WK, "start", 6, 4),
        text_px(544, 120 + 216 + 24, "250 = 50a, so a = 5 m s⁻²", "label label-sm label-work", "middle")])
    return figure(
        "fig-m2-resultant", (740, 410),
        "Left: a free-body diagram of a 50 kg block with a 400 N driving force to the right, a 150 N resistance to the left, "
        "500 N weight downwards and a 500 N reaction upwards, drawn to a scale where 100 N is one unit of length. Right: the "
        "horizontal forces on their own: 400 N right and 150 N left leave a resultant of 250 N to the right.",
        [panel(f1, p1, "forces on the block"), panel(f2, p2, "horizontal forces only")],
        "<strong>Resultant = sum of the forces along one line, with signs.</strong> Take right as positive: 400 − 150 = +250 N. "
        "Newton's second law: 250 = 50a, so a = 5 m s⁻². The vertical forces balance (500 up, 500 down), so there is no "
        "vertical acceleration.", wide=True)


def f_third_law():
    """Book on a table: weight and reaction act on the book; their third-law partners act on the table and the Earth."""
    f1 = Frame((-3, 3), (-4, 4), (40, 50, 270, 270))
    f2 = Frame((-3, 3), (-4, 4), (400, 50, 270, 270))
    p1 = "\n".join([
        box(f1, -1, -0.5, 1, 0.5),
        force_arrow(f1, 0, -0.5, 0, -3.5), force_arrow(f1, 0, 0.5, 0, 3.5),
        label(f1, 0, -3.5, "weight (Earth pulls book down)", SM, "middle", 0, 16),
        label(f1, 0, 3.5, "reaction (table pushes book up)", SM, "middle", 0, -8)])
    p2 = "\n".join([
        box(f2, -2.2, -0.5, -0.4, 0.5), box(f2, 0.4, -0.5, 2.2, 0.5),
        force_arrow(f2, -1.3, 0.5, -1.3, 3.5), force_arrow(f2, 1.3, -0.5, 1.3, -3.5),
        label(f2, -1.3, 0, "table", SM, "middle", 0, 4), label(f2, 1.3, 0, "Earth", SM, "middle", 0, 4),
        label(f2, -1.3, 3.5, "book pushes table", SM, "middle", 0, -8), label(f2, 1.3, -3.5, "book pulls Earth", SM, "middle", 0, 16)])
    return figure(
        "fig-m2-third-law", (740, 380),
        "Left: the two forces on a book resting on a table, its weight downwards and the table's reaction upwards, each 30 units "
        "long. Right: their partners under Newton's third law, which act on different bodies: the book pushes down on the table "
        "and the book pulls up on the Earth, again equal in size.",
        [panel(f1, p1, "forces ON the book"), panel(f2, p2, "their third-law partners")],
        "<strong>A third-law pair acts on two different bodies.</strong> Weight and reaction are both on the book and merely "
        "happen to balance (Newton's first law). The partner of the reaction is the book's push on the table; the partner "
        "of the weight is the book's pull on the Earth. Same size, opposite direction, same type of force.", wide=True)


def f_lift():
    """Lift of mass 650 kg, g = 10, scale 1 unit = 1000 N: T = 7670, 5330 or 6500 N."""
    specs = [(25, "accelerating up, a = +1.8", 7.67, "T = 650 × 11.8 = 7670 N"),
             (260, "moving up, slowing: a = −1.8", 5.33, "T = 650 × 8.2 = 5330 N"),
             (495, "constant speed: a = 0", 6.5, "T = 650 × 10 = 6500 N")]
    panels = []
    for left, title, t, words in specs:
        fr = Frame((-2.5, 2.5), (-9, 10), (left, 70, 220, 300))
        body = "\n".join([
            box(fr, -1, -1, 1, 1), force_arrow(fr, 0, 1, 0, 1 + t), force_arrow(fr, 0, -1, 0, -7.5),
            label(fr, 0, 1 + t, "T", WK, "start", 8, 4), label(fr, 0, -7.5, "W = 6500 N", SM, "start", 8, 4),
            text_px(left + 110, 70 + 300 + 22, words, "label label-sm label-work", "middle")])
        panels.append(panel(fr, body, title))
    return figure(
        "fig-m2-lift", (740, 430),
        "Three free-body diagrams of a 650 kg lift, with the cable tension T upwards and the weight 6500 N downwards, drawn to a "
        "scale of 1000 N per unit. When accelerating upwards the tension arrow is longer than the weight arrow (7670 N); when "
        "moving upwards but slowing it is shorter (5330 N); at constant speed they are equal (6500 N).",
        panels,
        "<strong>The cable tension changes; the weight does not.</strong> Up is positive: T − 6500 = 650a. a = +1.8 gives "
        "T = 7670 N; a = −1.8 gives T = 5330 N; a = 0 gives T = 6500 N. The resultant is the <em>difference</em> between the "
        "two arrows, and it points the way the acceleration points.", wide=True)


def f_vt_forces():
    """A 800 kg car with 600 N resistance: speed up 2 m/s^2, cruise, brake 2.5 m/s^2."""
    fr = Frame((-1, 21), (-2, 12), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[5, 15, 19], yticks=[10], xlabel="t (s)", ylabel="v (m/s)"),
        line_curve(fr, 2, 0, 0, 5, "curve"), line_curve(fr, 0, 10, 5, 15, "curve"), line_curve(fr, -2.5, 47.5, 15, 19, "curve"),
        point(fr, 5, 10, "point", "p5"), point(fr, 15, 10, "point", "p15"), point(fr, 19, 0, "point", "p19"),
        label(fr, 5.8, 4.5, "a = 2: resultant 1600 N", SM, "start", 0, 0), label(fr, 5.8, 3.4, "drive = 1600 + 600 = 2200 N", WK, "start", 0, 0),
        label(fr, 10, 10, "a = 0: drive = resistance = 600 N", WK, "middle", 0, -10),
        label(fr, 17, 7, "a = −2.5", SM, "start", 6, 0), label(fr, 17, 6, "resultant −2000 N", SM, "start", 6, 0)])
    return figure(
        "fig-m2-vt-forces", (560, 400),
        "A velocity–time graph for an 800 kg car with a constant 600 N resistance: speeding up at 2 m/s squared for 5 s, "
        "cruising at 10 m/s until t equals 15, then braking at 2.5 m/s squared to rest at t equals 19.",
        [panel(fr, body)],
        "<strong>The gradient of the v–t graph gives the resultant force.</strong> Stage 1: a = 2, resultant 800 × 2 = 1600 N, so "
        "drive = 1600 + 600 = 2200 N. Stage 2: a = 0, resultant 0, drive = 600 N. Stage 3: a = −2.5, resultant −2000 N, so "
        "the braking system supplies 1400 N against the 600 N resistance.")


def f_stopping():
    """A 1000 kg car stops from 20 m/s in 40 m: area 40, a = -5, F = 5000 N, t = 4 s."""
    fr = Frame((-1, 6), (-3, 24), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (0, 20), (4, 0)]), axes(fr, xticks=[2, 4], yticks=[10, 20], xlabel="t (s)", ylabel="v (m/s)"),
        line_curve(fr, -5, 20, 0, 4),
        point(fr, 0, 20, "point", "u"), point(fr, 2, 10, "point", "mid"), point(fr, 4, 0, "point-key", "stop"),
        label(fr, 0.15, 4.5, "area = ½ × 4 × 20 = 40 m", WK, "start", 0, 0), label(fr, 2, 10, "(2, 10)", SM, "start", 8, -6),
        label(fr, 4, 0, "stops at t = 4 s", SM, "start", 8, -12), label(fr, 2.5, 18, "gradient a = −5 m s⁻²", SM, "start", 0, 0)])
    return figure(
        "fig-m2-stopping", (560, 400),
        "A velocity–time graph for a 1000 kg car braking from 20 m/s to rest in a straight line, drawn as a falling line from (0, 20) "
        "to (4, 0). The triangle under it has area 40 m, the stopping distance, and the gradient is minus 5 m/s squared.",
        [panel(fr, body)],
        "<strong>Inverse dynamics: use the stopping condition to find a, then F = ma.</strong> v² = u² + 2as gives 0 = 400 + 2a(40), "
        "so a = −5 and F = 1000 × 5 = 5000 N. The stopping time is t = (0 − 20)/(−5) = 4 s, and the area under the graph "
        "(½ × 4 × 20 = 40) confirms the distance.")


def f_cut():
    """A crate rising at 5 m/s at 10 m when the cable is cut: h = 10 + 5t - 5t^2, top 11.25 m at t = 0.5, ground at t = 2."""
    fr = Frame((-0.5, 2.5), (-2, 14), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[0.5, 1, 1.5, 2], yticks=[10], xlabel="t (s)", ylabel="h (m)"), guide(fr, 0.5, 0, 0.5, 11.25),
        curve(fr, [-5, 5, 10], 0, 2),
        point(fr, 0, 10, "point", "cut"), point(fr, 0.5, 11.25, "point-key", "top"), point(fr, 2, 0, "point", "ground"),
        label(fr, 0, 10, "cable cut, v = 5 up", SM, "start", 8, 18), label(fr, 0.5, 11.25, "highest (0.5, 11.25)", SM, "start", 8, -6),
        label(fr, 2, 0, "lands t = 2, v = −15", SM, "start", 8, -12), label(fr, 0.1, 5.5, "after the cut: only weight, a = −10", WK, "start", 0, 0)])
    return figure(
        "fig-m2-cut", (560, 400),
        "Height against time for a crate that is rising at 5 m/s at a height of 10 m when its cable is cut. It carries on upwards "
        "to 11.25 m at t equals 0.5 and then falls, reaching the ground at t equals 2.",
        [panel(fr, body)],
        "<strong>After the cable is cut the tension is 0: only the weight acts.</strong> a = −10 immediately, even though the crate "
        "is still moving up. h = 10 + 5t − 5t²; v = 5 − 10t = 0 at t = 0.5 (h = 11.25); h = 0 when t² − t − 2 = 0, t = 2, with "
        "v = 5 − 20 = −15 m/s.")


def f_recover():
    """Pull F against acceleration a for one body: F = 20a + 30 (mass 20 kg, resistance 30 N)."""
    fr = Frame((-0.5, 4), (-10, 110), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[1.5, 3], yticks=[30, 60, 90], xlabel="a (m s⁻²)", ylabel="F (N)"),
        guide(fr, 1.5, 0, 1.5, 60), guide(fr, 3, 0, 3, 90), line_curve(fr, 20, 30, 0, 3.8),
        point(fr, 0, 30, "point-key", "intercept"), point(fr, 1.5, 60, "point", "run1"), point(fr, 3, 90, "point", "run2"),
        label(fr, 0, 30, "a = 0: F = R = 30 N", WK, "start", 10, 18), label(fr, 1.5, 60, "(1.5, 60)", SM, "end", -8, -6),
        label(fr, 3, 90, "(3, 90)", SM, "end", -8, -6), label(fr, 2.2, 55, "gradient = mass = 20 kg", SM, "start", 14, 30)])
    return figure(
        "fig-m2-recover", (560, 400),
        "A graph of applied force F against acceleration a for one body: two measurements (1.5, 60) and (3, 90) lie on a straight "
        "line with gradient 20 that cuts the F axis at 30.",
        [panel(fr, body)],
        "<strong>Two measurements give both unknowns.</strong> F − R = ma gives F = ma + R, a straight line in (a, F): "
        "60 − R = 1.5m and 90 − R = 3m. Subtract: 30 = 1.5m, so m = 20 kg and R = 30 N. The gradient is the mass; the "
        "F-intercept is the resistance.")


def f_weight_mass():
    """Weight W = mg: Earth g = 10, Moon g = 1.6; a 10 kg object weighs 100 N and 16 N."""
    fr = Frame((-1, 12), (-10, 120), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[5, 10], yticks=[16, 50, 100], xlabel="m (kg)", ylabel="W (N)"),
        guide(fr, 10, 0, 10, 100),
        line_curve(fr, 10, 0, 0, 11.5), line_curve(fr, 1.6, 0, 0, 11.5, "curve-3"),
        point(fr, 5, 50, "point", "e5"), point(fr, 10, 100, "point-key", "e10"), point(fr, 5, 8, "point", "m5"), point(fr, 10, 16, "point-key", "m10"),
        label(fr, 10, 100, "100 N on Earth", WK, "end", -8, -6), label(fr, 10, 16, "16 N on the Moon", SM, "end", -8, -8),
        label(fr, 0.5, 100, "W = mg, gradient = g", SM, "start", 0, 0)])
    return figure(
        "fig-m2-weight-mass", (560, 400),
        "Weight against mass: two straight lines through the origin, W equals 10m for the Earth and W equals 1.6m for the Moon. A "
        "10 kg object weighs 100 N on Earth and 16 N on the Moon, but its mass is the same.",
        [panel(fr, body)],
        "<strong>Mass is fixed; weight depends on g.</strong> W = mg is a line through the origin whose gradient is g. For m = 10 kg: "
        "W = 100 N on Earth (g = 10) and 16 N on the Moon (g = 1.6). The mass in F = ma never changes.")


FIGURES = {"resultant": f_resultant, "third_law": f_third_law, "lift": f_lift, "vt_forces": f_vt_forces,
           "stopping": f_stopping, "cut": f_cut, "recover": f_recover, "weight_mass": f_weight_mass}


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
