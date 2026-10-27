#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/04-Friction.md (authoring helper, not run by the build).

    python3 scripts/figures_friction.py OUT_DIR [--apply Mechanics-Paper-4/04-Friction.md]

Same workflow as figures_forces2d.py: arrows to a stated scale read back by scripts/check_figures.py, graphs drawn
from their equations, numbers chosen so everything is exact (R = 100 N, mu = 0.4 or 0.5, slope sin 0.6 cos 0.8).
Hand-worked values are in scripts/expect_friction.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, box, figure, force_arrow, guide, label, line_curve, panel, point, region, segment,
                        splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def _slope(fr):
    return "\n".join([axes(fr, xticks=[], yticks=[]), line_curve(fr, 0.75, 0, 0, 10, "curve"), guide(fr, 10, 7.5, 10, 0), guide(fr, 0, 0, 10, 0)])


def f_contact():
    """R = 40 N and F = 30 N combine into a contact force of 50 N (10 N per unit)."""
    fr = Frame((-5, 3), (-1, 6), (50, 40, 360, 315))
    body = "\n".join([
        box(fr, -1, -0.4, 1, 0.4), force_arrow(fr, 0, 0.4, 0, 4.4), force_arrow(fr, -1, 0, -4, 0), force_arrow(fr, 0, 0.4, -3, 4.4),
        guide(fr, -3, 4.4, -3, 0.4), guide(fr, -3, 4.4, 0, 4.4),
        label(fr, 0, 4.4, "R = 40 N", SM, "start", 8, 4), label(fr, -2.5, 0, "F = 30 N", SM, "middle", 0, 18),
        label(fr, -1.5, 2.4, "C = 50 N", WK, "end", -4, -4),
        text_px(230, 40 + 315 + 22, "tan α = F/R = 3/4", "label label-sm", "middle")])
    return figure(
        "fig-m4-contact", (460, 400),
        "A block on a rough surface with the normal reaction R of 40 N upwards and the friction F of 30 N to the left, drawn to a scale "
        "of 10 N per unit, and their resultant, the contact force of 50 N, along the diagonal of the rectangle they make.",
        [panel(fr, body)],
        "<strong>Contact force = normal reaction + friction.</strong> R acts at right angles to the surface and F along it, so the "
        "total contact force is C = √(R² + F²) = 50 N, tilted from the normal by α with tan α = F/R = 3/4. Friction is the part "
        "along the surface; it cannot exceed μR.")


def f_f_vs_p():
    """10 kg block on rough ground, mu = 0.4, R = 100 N: F = P up to 40 N, then F = 40 N whatever P is."""
    fr = Frame((-5, 95), (-6, 60), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[20, 40, 60, 80], yticks=[20, 40], xlabel="P (N)", ylabel="F (N)"),
        guide(fr, 40, 0, 40, 40), guide(fr, 0, 40, 90, 40, "dim"),
        line_curve(fr, 1, 0, 0, 40, "curve"), line_curve(fr, 0, 40, 40, 90, "curve-2"),
        point(fr, 20, 20, "point", "static"), point(fr, 40, 40, "point-key", "limit"), point(fr, 60, 40, "point", "moving"),
        label(fr, 20, 20, "F = P (equilibrium)", SM, "start", 8, 18), label(fr, 40, 40, "limiting: F = μR = 40", WK, "end", -8, -10),
        label(fr, 60, 40, "kinetic: F = 40, a = (60 − 40)/10 = 2", SM, "start", 6, 22)])
    return figure(
        "fig-m4-f-vs-p", (560, 400),
        "Friction force F plotted against a horizontal pull P on a 10 kg block with coefficient of friction 0.4. F rises along F equals P "
        "up to 40 N, the limiting value, and then stays at 40 N while the block moves.",
        [panel(fr, body)],
        "<strong>Friction matches the pull until it reaches its limit.</strong> R = 100 N, so the limit is μR = 0.4 × 100 = 40 N. For "
        "P ≤ 40 the block is in equilibrium and F = P (not μR!). Once P &gt; 40 it slides, F = μR = 40 N exactly, and "
        "a = (P − 40)/10: at P = 60 N, a = 2 m s⁻².")


def f_largest_pull():
    """100 N block pulled by P at cos 0.6, sin 0.8 with mu = 0.5: P = 50 N is the largest pull before slipping (10 N per unit)."""
    fr = Frame((-8, 8), (-11, 8), (50, 56, 320, 380))
    body = "\n".join([
        box(fr, -1, -0.5, 1, 0.5),
        force_arrow(fr, 1, 0, 4, 4), force_arrow(fr, 0, 0.5, 0, 6.5), force_arrow(fr, 0, -0.5, 0, -10.5), force_arrow(fr, -1, 0, -4, 0),
        guide(fr, 4, 4, 4, 0), guide(fr, 1, 0, 4, 0),
        label(fr, 4, 4, "P = 50 N", WK, "end", -4, -8), label(fr, 0, 6.5, "R = 60 N", SM, "start", 8, 4),
        label(fr, 0, -10.5, "W = 100 N", SM, "start", 8, 4), label(fr, -4, 0, "F = 30 N", SM, "start", 0, 18),
        text_px(210, 56 + 380 + 22, "P cos θ = F = μR, R = 100 − P sin θ", "label label-sm label-work", "middle")])
    return figure(
        "fig-m4-largest-pull", (440, 500),
        "A 100 N block pulled by a 50 N force at an angle, drawn at a scale of 10 N per unit: the pull has a horizontal part of 30 N and a "
        "vertical part of 40 N. The normal reaction is reduced to 60 N and the friction of 30 N to the left is exactly 0.5 times that: the "
        "block is about to slip.",
        [panel(fr, body)],
        "<strong>The pull also lifts the block, so R shrinks.</strong> Limiting: P cos θ = μR with R = W − P sin θ. "
        "With cos θ = 0.6, sin θ = 0.8, μ = 0.5, W = 100: 0.6P = 0.5(100 − 0.8P), so P = 50 N, R = 60 N, F = 30 N. "
        "A larger pull makes the block slide.")


def f_incline_dir():
    """Rough slope (sin 0.6, cos 0.8, W = 100 N, mu = 0.5), 20 N per unit: friction up the slope at rest, down the slope when moving up."""
    f1 = Frame((-1, 11), (-2, 9), (30, 56, 330, 300))
    f2 = Frame((-1, 11), (-2, 9), (390, 56, 330, 300))
    p1 = "\n".join([
        _slope(f1), force_arrow(f1, 5, 3.75, 5, -1.25), force_arrow(f1, 5, 3.75, 2.6, 6.95), force_arrow(f1, 5, 3.75, 7.4, 5.55),
        point(f1, 5, 3.75, "point-key", "block"),
        label(f1, 5, -1.25, "W = 100 N", SM, "start", 8, 4), label(f1, 2.6, 6.95, "R = 80 N", SM, "end", -6, -4),
        label(f1, 7.4, 5.55, "F = 60 N up", WK, "start", 14, -2),
        text_px(195, 56 + 300 + 22, "tends to slide down: F up the slope", "label label-sm", "middle")])
    p2 = "\n".join([
        _slope(f2), force_arrow(f2, 5, 3.75, 5, -1.25), force_arrow(f2, 5, 3.75, 2.6, 6.95), force_arrow(f2, 5, 3.75, 10.6, 7.95),
        force_arrow(f2, 5, 3.75, 3.4, 2.55), point(f2, 5, 3.75, "point-key", "block"),
        label(f2, 10.6, 7.95, "P = 140 N", WK, "end", -4, -8), label(f2, 3.4, 2.55, "F = 40 N down", SM, "end", -6, 18),
        label(f2, 5, -1.25, "W = 100 N", SM, "start", 8, 4), label(f2, 2.6, 6.95, "R = 80 N", SM, "end", -6, -4),
        text_px(555, 56 + 300 + 22, "moving up: F opposes the motion, down the slope", "label label-sm", "middle")])
    return figure(
        "fig-m4-incline-dir", (740, 410),
        "Two diagrams of a 100 N block on a rough slope, drawn to a scale of 20 N per unit. Left: the block is at rest, tending to slide "
        "down, so friction of 60 N points up the slope. Right: a 140 N pull drags it up the slope, so friction of 40 N points down the slope.",
        [panel(f1, p1, "at rest"), panel(f2, p2, "sliding up")],
        "<strong>Friction opposes the motion, or the tendency to move.</strong> At rest: F = W sin θ = 60 N up the slope, and it must "
        "not exceed μR = 40, so μ must be at least 0.75 for the block to stay put. Moving up: F = μR = 0.5 × 80 = 40 N down the "
        "slope; a = (140 − 60 − 40)/10 = 4 m s⁻².", wide=True)


def f_range():
    """Rough slope: friction needed to hold the block is 60 - P (P up the slope); |60 - P| <= 40 gives 20 <= P <= 100."""
    fr = Frame((-10, 130), (-60, 80), (60, 40, 480, 300))
    body = "\n".join([
        axes(fr, xticks=[20, 60, 100], yticks=[-40, 40, 60], xlabel="P (N)", ylabel="friction needed (N, up the slope)"),
        guide(fr, 0, 40, 120, 40), guide(fr, 0, -40, 120, -40),
        line_curve(fr, -1, 60, 0, 120, "curve"), segment(fr, 20, 0, 100, 0),
        point(fr, 20, 40, "point-key", "low"), point(fr, 100, -40, "point-key", "high"), point(fr, 60, 0, "point", "no-friction"),
        label(fr, 20, 40, "P = 20: about to slide down", SM, "start", 10, -8), label(fr, 100, -40, "P = 100: about to slide up", SM, "end", -8, 18),
        label(fr, 60, 0, "P = 60: no friction", SM, "start", 6, -12), label(fr, 120, 40, "+μR = 40", SM, "end", 0, -6),
        label(fr, 120, -40, "−μR = −40", SM, "end", 0, 16)])
    return figure(
        "fig-m4-range", (620, 400),
        "A graph of the friction needed to keep a 100 N block at rest on a rough slope against the up-slope pull P: a falling line from 60 N "
        "at P equals 0, crossing zero at P equals 60. The block stays at rest only while the line is between the plus and minus 40 N "
        "limits, shown thick on the axis from P equals 20 to P equals 100.",
        [panel(fr, body)],
        "<strong>Complete range of equilibrium pulls.</strong> Along the slope: P + F = W sin θ = 60, so the friction needed is "
        "F = 60 − P. It must satisfy |F| ≤ μR = 40, so 20 ≤ P ≤ 100. At P = 20 the block is about to slide down, at "
        "P = 100 about to slide up.")


def f_cone():
    """mu = 0.5: the contact force must stay inside the cone tan(alpha) <= 0.5 about the normal (10 N per unit)."""
    fr = Frame((-5, 5), (-1, 7), (50, 40, 360, 252))
    body = "\n".join([
        axes(fr, xticks=[], yticks=[]), line_curve(fr, 2, 0, 0, 3.5, "curve-2"), line_curve(fr, -2, 0, -3.5, 0, "curve-2"),
        force_arrow(fr, 0, 0, -2, 4), force_arrow(fr, 0, 0, -1, 4), force_arrow(fr, 0, 0, 0, 4),
        label(fr, -2, 4, "limiting: F/R = 0.5", WK, "end", -6, 4), label(fr, -1, 4, "F/R = 0.25", SM, "middle", 0, -14),
        label(fr, 0, 4, "F = 0", SM, "start", 10, -14), label(fr, 3, 6, "outside the cone: slips", SM, "middle", 0, 0),
        text_px(230, 40 + 252 + 24, "cone half-angle: tan λ = μ = 0.5, λ ≈ 26.6°", "label label-sm", "middle")])
    return figure(
        "fig-m4-cone", (460, 340),
        "A cone about the normal direction bounded by the lines y equals 2x and y equals minus 2x, representing a coefficient of friction "
        "of 0.5. Three contact-force arrows with R equal to 40 N: one pointing straight up (no friction), one leaning left with "
        "F equal to 10 N, and one on the cone's edge with F equal to 20 N, the limiting case.",
        [panel(fr, body)],
        "<strong>Angle of friction.</strong> The contact force can lean away from the normal by at most λ, where tan λ = F/R ≤ μ. At the "
        "limit tan λ = μ. A force pointing outside the cone would need F &gt; μR, which is impossible, so the surface slips.")


def f_kinetic():
    """10 kg block, mu = 0.4: pulled 60 N for 4 s (a = 2), then pull removed (a = -4)."""
    fr = Frame((-1, 8), (-2, 10), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (4, 8), (4, 0)]), region(fr, [(4, 0), (4, 8), (6, 0)], "shade-2"),
        axes(fr, xticks=[4, 6], yticks=[8], xlabel="t (s)", ylabel="v (m/s)"),
        line_curve(fr, 2, 0, 0, 4), line_curve(fr, -4, 24, 4, 6),
        point(fr, 4, 8, "point-key", "peak"), point(fr, 6, 0, "point", "stop"),
        label(fr, 0.2, 9.2, "pulled: 60 − 40 = 10a", SM, "start", 0, 0), label(fr, 0.2, 8.2, "a = 2", WK, "start", 0, 0),
        label(fr, 4.6, 7.2, "released: −40 = 10a", SM, "start", 0, 0), label(fr, 4.6, 6.2, "a = −4", WK, "start", 0, 0),
        label(fr, 2.5, 2.2, "16 m", SM, "middle", 0, 0), label(fr, 4.7, 1.2, "8 m", SM, "middle", 0, 0)])
    return figure(
        "fig-m4-kinetic", (560, 400),
        "A velocity–time graph for a 10 kg block with friction coefficient 0.4. A 60 N pull gives acceleration 2 m/s squared for 4 s, "
        "reaching 8 m/s. When the pull is removed, friction alone decelerates it at 4 m/s squared, so it stops after a further 2 s.",
        [panel(fr, body)],
        "<strong>Kinetic friction stays 40 N in both stages; only the other forces change.</strong> Pulled: 60 − 40 = 10a gives "
        "a = 2. Released: −40 = 10a gives a = −4 (friction alone slows it). Total distance = 16 + 8 = 24 m.")


def f_slides_back():
    """Block projected up the rough slope at 10 m/s (mu = 0.5, sin 0.6, cos 0.8): up a = -10, back down a = -2 (down positive negative)."""
    fr = Frame((-0.5, 4.5), (-8, 12), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3, 4], yticks=[-5, 10], xlabel="t (s)", ylabel="v (m/s)"),
        line_curve(fr, -10, 10, 0, 1), line_curve(fr, -2, 2, 1, 3.5),
        point(fr, 0, 10, "point", "start"), point(fr, 1, 0, "point-key", "top"), point(fr, 3.5, -5, "point", "down"),
        label(fr, 0.1, 5, "up: a = −10", WK, "start", 8, 0), label(fr, 0.1, 4, "g(sin θ + μ cos θ)", SM, "start", 8, 0),
        label(fr, 1.4, -5.2, "back down: a = −2", WK, "start", 0, 0), label(fr, 1.4, -6.2, "g(sin θ − μ cos θ)", SM, "start", 0, 0),
        label(fr, 1, 0, "stops at t = 1", SM, "start", 8, -10)])
    return figure(
        "fig-m4-slides-back", (560, 400),
        "A velocity–time graph for a block projected up a rough slope at 10 m/s, with up-slope as positive. The speed falls steeply to zero at "
        "t equals 1 (gradient minus 10), then becomes negative as it slides back down more gently (gradient minus 2).",
        [panel(fr, body)],
        "<strong>The slope is steeper going up than coming down.</strong> Up: friction and gravity both act down the slope, "
        "a = −g(sin θ + μ cos θ) = −10(0.6 + 0.4) = −10. Back down (if it can): friction now acts up the slope, "
        "a = −g(sin θ − μ cos θ) = −10(0.6 − 0.4) = −2. It slides back only if tan θ &gt; μ (0.75 &gt; 0.5 here).")


FIGURES = {"contact": f_contact, "f_vs_p": f_f_vs_p, "largest_pull": f_largest_pull, "kinetic": f_kinetic,
           "incline_dir": f_incline_dir, "slides_back": f_slides_back, "range": f_range, "cone": f_cone}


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
