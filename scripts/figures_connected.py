#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/05-Connected-Particles.md (authoring helper, not run by the build).

    python3 scripts/figures_connected.py OUT_DIR [--apply Mechanics-Paper-4/05-Connected-Particles.md]

Same workflow as figures_forces2d.py: one free-body diagram per particle, arrows to a stated scale read back by
scripts/check_figures.py, graphs drawn from their equations (g = 10). Hand-worked values: scripts/expect_connected.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arc, axes, box, figure, force_arrow, guide, label, line_curve, panel, point, region, splice,
                        text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def f_atwood():
    """3 kg and 5 kg hanging over a smooth pulley: a = 2.5, T = 37.5 N (10 N per unit)."""
    fr = Frame((-6, 6), (-7, 7), (50, 40, 360, 420))
    body = "\n".join([
        arc(fr, 0, 5, 4, 0, math.pi), guide(fr, -2, 5, -2, 1.6, "dim"), guide(fr, 2, 5, 2, 1.6, "dim"),
        box(fr, -2.6, 0.4, -1.4, 1.6), box(fr, 1.4, 0.4, 2.6, 1.6),
        force_arrow(fr, -2, 1.6, -2, 5.35), force_arrow(fr, -2, 0.4, -2, -2.6),
        force_arrow(fr, 2, 1.6, 2, 5.35), force_arrow(fr, 2, 0.4, 2, -4.6),
        label(fr, -2, 5.35, "T = 37.5", SM, "end", -10, 4), label(fr, 2, 5.35, "T = 37.5", SM, "start", 10, 4),
        label(fr, -2, -2.6, "30 N", SM, "end", -8, 4), label(fr, 2, -4.6, "50 N", SM, "start", 8, 4),
        label(fr, -2, 1, "3 kg", SM, "middle", 0, 4), label(fr, 2, 1, "5 kg", SM, "middle", 0, 4),
        label(fr, 2.4, 6.4, "smooth pulley", SM, "start", 0, 0)])
    return figure(
        "fig-m5-atwood", (460, 500),
        "Two particles of mass 3 kg and 5 kg hanging on either side of a smooth pulley, with free-body arrows to a scale of 10 N per unit: "
        "tension 37.5 N upwards on each, and weights 30 N and 50 N downwards.",
        [panel(fr, body)],
        "<strong>Same T, same a, opposite directions.</strong> Heavy side down: 50 − T = 5a. Light side up: T − 30 = 3a. Adding: "
        "20 = 8a, so a = 2.5 m s⁻². Then T = 30 + 3 × 2.5 = 37.5 N. The tension is between the two weights, never "
        "larger than the heavier one.")


def f_table_hanging():
    """4 kg on a smooth table joined to 6 kg hanging: a = 6, T = 24 N (10 N per unit)."""
    f1 = Frame((-3, 4), (-5, 5), (40, 56, 196, 280))
    f2 = Frame((-3, 3), (-7, 4), (330, 56, 168, 308))
    p1 = "\n".join([
        box(f1, -0.6, -0.5, 0.6, 0.5), force_arrow(f1, 0.6, 0, 3, 0), force_arrow(f1, 0, 0.5, 0, 4.5), force_arrow(f1, 0, -0.5, 0, -4.5),
        label(f1, 3, 0, "T = 24", SM, "end", 0, -8), label(f1, 0, 4.5, "R = 40", SM, "start", 8, 4), label(f1, 0, -4.5, "W = 40", SM, "start", 8, 4),
        text_px(138, 56 + 280 + 22, "A: T = 4a", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -0.6, -0.5, 0.6, 0.5), force_arrow(f2, 0, 0.5, 0, 2.9), force_arrow(f2, 0, -0.5, 0, -6.5),
        label(f2, 0, 2.9, "T = 24", SM, "start", 8, 4), label(f2, 0, -6.5, "W = 60", SM, "start", 8, 4),
        text_px(414, 56 + 308 + 22, "B: 60 − T = 6a", "label label-sm label-work", "middle")])
    return figure(
        "fig-m5-table-hanging", (540, 410),
        "Separate free-body diagrams for a 4 kg particle on a smooth table and a 6 kg particle hanging from it by a string over a pulley. "
        "The table particle has the 24 N tension horizontally and its weight and reaction (40 N each) cancel; the hanging particle has "
        "tension 24 N up and weight 60 N down.",
        [panel(f1, p1, "on the table"), panel(f2, p2, "hanging")],
        "<strong>One equation per particle, along its own line of motion.</strong> A: T = 4a. B: 60 − T = 6a. Adding eliminates T: "
        "60 = 10a, so a = 6 m s⁻² and T = 24 N. The vertical forces on A (R = W) have no effect on its horizontal motion.", wide=True)


def f_recover():
    """5 kg on a rough table, 3 kg hanging: friction needed F = 30 - 8a; a = 2 means F = 14, mu = 14/50 = 0.28."""
    fr = Frame((-0.5, 4.5), (-4, 34), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[2, 3.75], yticks=[14, 30], xlabel="a (m s⁻²)", ylabel="F (N)"),
        guide(fr, 2, 0, 2, 14), guide(fr, 0, 14, 2, 14), line_curve(fr, -8, 30, 0, 3.75),
        point(fr, 0, 30, "point-key", "rest"), point(fr, 2, 14, "point-key", "given"), point(fr, 3.75, 0, "point", "smooth"),
        label(fr, 0, 30, "a = 0: F = 30 (limiting at μ = 0.6)", SM, "start", 10, -6),
        label(fr, 2, 14, "a = 2: F = 14, μ = 14/50 = 0.28", WK, "start", 10, -8),
        label(fr, 3.75, 0, "smooth: a = 3.75", SM, "end", -6, -10)])
    return figure(
        "fig-m5-recover", (560, 400),
        "A graph of the friction force F on a 5 kg particle on a table joined by a pulley to a 3 kg hanging particle, against the "
        "acceleration a: the straight line F equals 30 minus 8a, passing through (0, 30), (2, 14) and (3.75, 0).",
        [panel(fr, body)],
        "<strong>Treat the pair as one system to recover friction.</strong> Along the string: 30 − F = (5 + 3)a, so F = 30 − 8a. "
        "With a = 2: F = 14 N. R = 5g = 50 N, so μ = 14/50 = 0.28. Check with one particle: B: 30 − T = 6, T = 24; "
        "A: 24 − 14 = 5 × 2 ✓.")


def f_tow():
    """Car 1200 kg (drive 2000 N, resistance 300 N) tows trailer 400 kg (resistance 100 N) by a rope: a = 1, T = 500 N (200 N per unit)."""
    f1 = Frame((-5, 13), (-2, 2), (20, 70, 432, 96))
    f2 = Frame((-3, 6), (-2, 2), (480, 70, 216, 96))
    p1 = "\n".join([
        box(f1, -1, -0.5, 1, 0.5), force_arrow(f1, 1, 0, 11, 0), force_arrow(f1, -1, 0.35, -2.5, 0.35), force_arrow(f1, -1, -0.35, -3.5, -0.35),
        label(f1, 11, 0, "drive 2000", SM, "end", 0, -8), label(f1, -2.5, 0.35, "300", SM, "end", -4, 4), label(f1, -3.5, -0.35, "T = 500", SM, "end", -4, 4),
        text_px(236, 70 + 96 + 24, "car: 2000 − 300 − T = 1200a", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -1, -0.5, 1, 0.5), force_arrow(f2, 1, 0, 3.5, 0), force_arrow(f2, -1, 0, -1.5, 0),
        label(f2, 3.5, 0, "T = 500", SM, "end", 0, -8), label(f2, -1.5, 0, "100", SM, "end", -4, 4),
        text_px(588, 70 + 96 + 24, "trailer: T − 100 = 400a", "label label-sm label-work", "middle")])
    return figure(
        "fig-m5-tow", (740, 270),
        "Free-body diagrams, to a scale of 200 N per unit, of a car towing a trailer by a light rope. The car has a 2000 N driving force "
        "forward, a 300 N resistance and the 500 N rope tension backward. The trailer has the 500 N tension forward and a 100 N resistance backward.",
        [panel(f1, p1, "the car"), panel(f2, p2, "the trailer")],
        "<strong>Whole system first, then one part.</strong> Total mass 1600 kg, total resistance 400 N: 2000 − 400 = 1600a, a = 1 m s⁻². "
        "The tension then comes from the trailer alone: T − 100 = 400(1), T = 500 N. Check with the car: 2000 − 300 − 500 = 1200 ✓.",
        wide=True)


def f_thrust():
    """A (2 kg) pushed by 20 N on a smooth surface through a light rod to B (3 kg): a = 4, the rod pushes B with 12 N (5 N per unit)."""
    fr = Frame((-8, 5), (-2, 3), (40, 56, 520, 200))
    body = "\n".join([
        box(fr, -3, -0.5, -1, 0.5), box(fr, 1, -0.5, 3, 0.5), guide(fr, -1, 0, 1, 0, "dim"),
        force_arrow(fr, -7, 0, -3, 0), force_arrow(fr, -1, 1, -3.4, 1), force_arrow(fr, 1, 1, 3.4, 1),
        label(fr, -2, 0, "A 2 kg", SM, "middle", 0, 4), label(fr, 2, 0, "B 3 kg", SM, "middle", 0, 4),
        label(fr, -5, 0, "push 20 N", WK, "middle", 0, -8), label(fr, -2.2, 1, "12 N back on A", SM, "middle", 0, -8),
        label(fr, 2.2, 1, "12 N forward on B", SM, "middle", 0, -8),
        text_px(300, 56 + 200 + 24, "whole: 20 = 5a, a = 4;  B: thrust = 3 × 4 = 12 N", "label label-sm label-work", "middle")])
    return figure(
        "fig-m5-thrust", (600, 320),
        "Two particles, A of 2 kg and B of 3 kg, joined by a light rigid rod on a smooth horizontal surface. A 20 N push on A drives the "
        "pair; the rod pushes back on A with 12 N and forward on B with 12 N, drawn to a scale of 5 N per unit.",
        [panel(fr, body)],
        "<strong>A rod can push: a negative tension is a thrust.</strong> Whole system: 20 = (2 + 3)a, a = 4 m s⁻². B alone: the rod "
        "force is 3 × 4 = 12 N forward, a push (thrust) on B. A alone: 20 − 12 = 2 × 4 ✓. A string could not do this: it goes "
        "slack instead of pushing.")


def f_cut():
    """4 kg on a rough table (mu = 0.25) joined to 4 kg hanging: a = 3.75 for 1.2 m (0.8 s, v = 3), then B lands and A slows at 2.5."""
    fr = Frame((-0.3, 2.4), (-0.5, 4.5), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (0.8, 3), (0.8, 0)]), region(fr, [(0.8, 0), (0.8, 3), (2, 0)], "shade-2"),
        axes(fr, xticks=[0.8, 2], yticks=[3], xlabel="t (s)", ylabel="v (m/s)"),
        line_curve(fr, 3.75, 0, 0, 0.8), line_curve(fr, -2.5, 5, 0.8, 2),
        point(fr, 0.8, 3, "point-key", "land"), point(fr, 2, 0, "point", "stop"),
        label(fr, 0.1, 3.8, "B falling: a = 3.75", SM, "start", 0, 0), label(fr, 0.25, 1.0, "1.2 m", SM, "middle", 0, 0),
        label(fr, 1.2, 3.4, "string slack: friction only, a = −2.5", WK, "start", 6, 0), label(fr, 1.35, 1.0, "1.8 m", SM, "middle", 0, 0)])
    return figure(
        "fig-m5-cut", (560, 400),
        "A velocity–time graph for particle A on a rough table. While B is falling, A accelerates at 3.75 m/s squared for 0.8 s to 3 m/s. "
        "When B lands the string goes slack and friction alone slows A at 2.5 m/s squared to rest at t equals 2.",
        [panel(fr, body)],
        "<strong>When B lands, the string goes slack and the problem changes.</strong> Stage 1: 40 − 10 = 8a, a = 3.75; after 1.2 m, "
        "v² = 2(3.75)(1.2) = 9, v = 3. Stage 2: only friction acts on A: −μR = 4a, a = −2.5, so it stops 1.2 s later, "
        "having slid a further 3²/(2 × 2.5) = 1.8 m.")


def f_pulley_incline():
    """5 kg on a smooth slope (sin 0.6) joined over a pulley to 5 kg hanging: a = 2, T = 40 N (10 N per unit)."""
    f1 = Frame((-1, 11), (-2, 9), (30, 56, 330, 300))
    f2 = Frame((-2, 2), (-6.5, 5.5), (420, 56, 110, 330))
    p1 = "\n".join([
        axes(f1, xticks=[], yticks=[]), line_curve(f1, 0.75, 0, 0, 10, "curve"), guide(f1, 10, 7.5, 10, 0), guide(f1, 0, 0, 10, 0),
        force_arrow(f1, 5, 3.75, 5, -1.25), force_arrow(f1, 5, 3.75, 2.6, 6.95), force_arrow(f1, 5, 3.75, 8.2, 6.15),
        point(f1, 5, 3.75, "point-key", "A"),
        label(f1, 5, -1.25, "W = 50 N", SM, "start", 8, 4), label(f1, 2.6, 6.95, "R = 40 N", SM, "end", -6, -4),
        label(f1, 8.2, 6.15, "T = 40 N", WK, "start", 10, -2),
        text_px(195, 56 + 300 + 22, "A: T − 30 = 5a   (a = 2, T = 40)", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -0.6, -0.5, 0.6, 0.5), force_arrow(f2, 0, 0.5, 0, 4.5), force_arrow(f2, 0, -0.5, 0, -5.5),
        label(f2, 0, 4.5, "T = 40", SM, "start", 6, 4), label(f2, 0, -5.5, "W = 50", SM, "start", 6, 4),
        text_px(475, 56 + 330 + 22, "B: 50 − T = 5a", "label label-sm label-work", "middle")])
    return figure(
        "fig-m5-pulley-incline", (580, 420),
        "Left: the particle A of 5 kg on a smooth slope, with its 50 N weight, the 40 N normal reaction and the 40 N tension up the slope. "
        "Right: the hanging particle B of 5 kg with tension 40 N up and weight 50 N down. The scale is 10 N per unit.",
        [panel(f1, p1, "A on the slope"), panel(f2, p2, "B hanging")],
        "<strong>Take each particle's own direction as positive.</strong> A (up the slope): T − 5g sin θ = 5a, so T − 30 = 5a. B (down): "
        "50 − T = 5a. Adding: 20 = 10a, so a = 2 m s⁻² and T = 30 + 5 × 2 = 40 N. R = 5g cos θ = 40 N does not appear in "
        "the equations along the slope.",
        wide=True)


FIGURES = {"atwood": f_atwood, "table_hanging": f_table_hanging, "recover": f_recover, "tow": f_tow, "thrust": f_thrust,
           "cut": f_cut, "pulley_incline": f_pulley_incline}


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
