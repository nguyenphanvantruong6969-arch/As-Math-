#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/08-Work-and-Energy.md (authoring helper, not run by the build).

    python3 scripts/figures_energy.py OUT_DIR [--apply Mechanics-Paper-4/08-Work-and-Energy.md]

Same workflow as figures_forces2d.py: force arrows to a stated scale, energy bars as exact rectangles, graphs drawn
from their equations (g = 10). Hand-worked values are in scripts/expect_energy.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, curve, figure, force_arrow, guide, label, line_curve, panel, point, region, splice,
                        text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def rect(fr, x0, x1, y0, y1, cls="shade"):
    return region(fr, [(x0, y0), (x0, y1), (x1, y1), (x1, y0)], cls)


def f_work_angle():
    """50 N at cos 0.8 over 6 m: only the 40 N along the motion does work: 240 J (10 N per unit)."""
    fr = Frame((-1, 9), (-2.5, 5), (50, 40, 400, 300))
    body = "\n".join([
        guide(fr, 0, -1.2, 6, -1.2, "dim"), guide(fr, 0, -1.0, 0, -1.4, "dim"), guide(fr, 6, -1.0, 6, -1.4, "dim"),
        force_arrow(fr, 0, 0, 4, 3), force_arrow(fr, 0, 0, 4, 0), guide(fr, 4, 0, 4, 3),
        point(fr, 0, 0, "point-key", "start"),
        label(fr, 3, -1.2, "d = 6 m (the displacement)", WK, "middle", 0, 18), label(fr, 2, 1.7, "F = 50 N", SM, "end", -6, -6),
        label(fr, 2, 0, "F cos θ = 40 N does the work", SM, "middle", 0, 18), label(fr, 4, 1.5, "F sin θ = 30 N: no work", SM, "start", 8, 4),
        text_px(250, 40 + 300 + 24, "W = 40 × 6 = 240 J", "label label-sm label-work", "middle")])
    return figure(
        "fig-m8-work-angle", (520, 410),
        "A 50 N force at an angle above the horizontal pulling a body 6 m along the horizontal, drawn at 10 N per unit: its horizontal "
        "part of 40 N along the displacement, and its vertical part of 30 N at right angles to it.",
        [panel(fr, body)],
        "<strong>Only the part of the force along the motion does work.</strong> W = Fd cos θ = 50 × 6 × 0.8 = 240 J. The perpendicular "
        "part (30 N) does no work, so it does not change the kinetic energy; it only lightens the load on the surface.")


def f_force_distance():
    """Force 20 N for 4 m, then falling linearly to 0 at 8 m: work = area = 80 + 40 = 120 J."""
    fr = Frame((-1, 10), (-4, 28), (60, 40, 440, 300))
    body = "\n".join([
        rect(fr, 0, 4, 0, 20), region(fr, [(4, 0), (4, 20), (8, 0)], "shade-2"),
        axes(fr, xticks=[4, 8], yticks=[20], xlabel="x (m)", ylabel="F (N)"),
        line_curve(fr, 0, 20, 0, 4), line_curve(fr, -5, 40, 4, 8),
        point(fr, 4, 20, "point-key", "corner"), point(fr, 8, 0, "point", "end"),
        label(fr, 2, 10, "20 × 4 = 80 J", WK, "middle", 0, 0), label(fr, 5.6, 5, "½ × 4 × 20 = 40 J", SM, "start", 0, 0)])
    return figure(
        "fig-m8-force-distance", (560, 400),
        "A force–distance graph: a constant 20 N for the first 4 m and then a straight line down to 0 at 8 m. The shaded area under it, "
        "a rectangle of 80 plus a triangle of 40, is the total work, 120 J.",
        [panel(fr, body)],
        "<strong>Work = area under the force–distance graph.</strong> A constant force gives a rectangle (Fd). A force that varies with "
        "distance gives whatever area lies under the graph: 80 + 40 = 120 J. This is also ∫F dx.")


def f_slide():
    """Smooth curved slide y = 0.2(x - 5)^2: released from rest at height 5, speed 10 at the bottom."""
    fr = Frame((-1, 7), (-1, 6), (60, 40, 400, 300))
    body = "\n".join([
        axes(fr, xticks=[], yticks=[5]), curve(fr, [0.2, -2, 5], 0, 5),
        guide(fr, 0, 5, 5, 5), guide(fr, 1, 3.2, 1, 0), guide(fr, 5, 0, 5, -0.5),
        point(fr, 0, 5, "point-key", "release"), point(fr, 1, 3.2, "point", "mid"), point(fr, 5, 0, "point-key", "bottom"),
        label(fr, 0, 5, "released from rest, h = 5 m", SM, "start", 10, -10), label(fr, 1, 3.2, "h = 3.2 m", SM, "start", 10, 4),
        label(fr, 5, 0, "bottom: v = 10 m/s", WK, "start", 8, -12)])
    return figure(
        "fig-m8-slide", (500, 400),
        "A smooth curved slide, a parabola falling from a release point at height 5 m to its lowest point at ground level. A point partway "
        "down is marked at height 3.2 m.",
        [panel(fr, body)],
        "<strong>On a smooth curve only the height matters.</strong> The normal reaction is always perpendicular to the motion, so it "
        "does no work: KE gained = PE lost = mg × (5 − h). At the bottom, ½mv² = mg(5), so v² = 2 × 10 × 5 = 100, v = 10 m/s "
        "whatever the shape of the slide.")


def f_energy_bars():
    """2 kg released from rest at 5 m on the slide: GPE 100, 40, 0 and KE 0, 60, 100 at heights 5, 2 and 0."""
    fr = Frame((0, 9), (-12, 125), (60, 40, 440, 300))
    body = "\n".join([
        rect(fr, 1, 2, 0, 100), rect(fr, 3.5, 4.5, 0, 40), rect(fr, 4.6, 5.6, 0, 60, "shade-2"), rect(fr, 7, 8, 0, 100, "shade-2"),
        axes(fr, xticks=[], yticks=[40, 60, 100], xlabel="", ylabel="energy (J)"), guide(fr, 0, 100, 9, 100),
        point(fr, 1.5, 100, "point", "top"), point(fr, 4, 40, "point", "mid-gpe"), point(fr, 5.1, 60, "point", "mid-ke"), point(fr, 7.5, 100, "point", "bottom"),
        label(fr, 1.5, 0, "h = 5: all GPE", SM, "middle", 0, 18), label(fr, 4.8, 0, "h = 2: GPE 40 + KE 60", SM, "middle", 0, 18),
        label(fr, 7.5, 0, "h = 0: all KE", SM, "middle", 0, 18), label(fr, 9, 100, "total 100 J", WK, "end", 0, -8)])
    return figure(
        "fig-m8-energy-bars", (560, 420),
        "A bar chart for a 2 kg ball released from rest at a height of 5 m on a smooth slide. At 5 m the potential energy is 100 J (blue); at 2 m "
        "it is 40 J (blue) and the kinetic energy 60 J (orange); at the bottom it is all kinetic, 100 J (orange). The total stays at 100 J.",
        [panel(fr, body)],
        "<strong>KE + GPE is constant when only gravity and smooth contact act.</strong> mg × 5 = 100 J. At h = 2: GPE = 2 × 10 × 2 = 40 J, "
        "so KE = 60 J and v = √60. At h = 0: KE = 100 J, v = 10 m/s. Energy changes form but the total does not change.")


def f_friction_turn():
    """4 kg projected up a rough slope at 10 m/s (mu = 0.5, sin 0.6): 200 J = 120 PE + 80 heat at the top; back at the start it has 40 J."""
    fr = Frame((0, 9), (-20, 225), (60, 40, 440, 300))
    body = "\n".join([
        rect(fr, 1, 2, 0, 200), rect(fr, 3.5, 4.5, 0, 80, "shade-2"), rect(fr, 3.5, 4.5, 80, 200), rect(fr, 6, 7, 0, 40),
        rect(fr, 6, 7, 40, 200, "shade-2"),
        axes(fr, xticks=[], yticks=[40, 80, 120, 200], xlabel="", ylabel="energy (J)"), guide(fr, 0, 200, 9, 200),
        point(fr, 1.5, 200, "point", "start"), point(fr, 4, 200, "point", "top"), point(fr, 6.5, 200, "point", "back"),
        label(fr, 1.5, 100, "KE 200", SM, "middle", 0, 0), label(fr, 4, 40, "heat 80", SM, "middle", 0, 0), label(fr, 4, 140, "GPE 120", SM, "middle", 0, 0),
        label(fr, 6.5, 20, "KE 40", SM, "middle", 0, -6), label(fr, 6.5, 120, "heat 160", SM, "middle", 0, 0),
        label(fr, 1.5, 0, "projected up", SM, "middle", 0, 18), label(fr, 4, 0, "highest point", SM, "middle", 0, 18), label(fr, 6.5, 0, "back at start", SM, "middle", 0, 18)])
    return figure(
        "fig-m8-friction-turn", (560, 420),
        "A bar chart of energy for a 4 kg block projected up a rough slope at 10 m/s. At the start it is all kinetic energy, 200 J. At the "
        "highest point, 5 m up the slope, it has 120 J of potential energy and 80 J has become heat. Back at the start it has only 40 J of "
        "kinetic energy, the other 160 J having become heat.",
        [panel(fr, body)],
        "<strong>Friction always takes energy, going up and coming down.</strong> Up 5 m: friction μR = 0.5 × 32 = 16 N does 16 × 5 = 80 J of work against "
        "the motion; PE gained = 4 × 10 × 3 = 120 J; 200 = 120 + 80 ✓. The same 80 J is lost on the way back, so "
        "the KE on return is 120 − 80 = 40 J, v = √20 m/s. The block slides back only because tan θ = 0.75 &gt; μ = 0.5.")


def f_incline_work():
    """4 kg moved 5 m up a rough slope (sin 0.6) by a 60 N parallel pull, friction 16 N: works 300, -120, -80, 0 (10 N per unit)."""
    fr = Frame((-1, 13), (-2, 10), (50, 40, 392, 336))
    body = "\n".join([
        axes(fr, xticks=[], yticks=[]), line_curve(fr, 0.75, 0, 0, 12, "curve"), guide(fr, 12, 9, 12, 0), guide(fr, 0, 0, 12, 0),
        force_arrow(fr, 5, 3.75, 9.8, 7.35), force_arrow(fr, 5, 3.75, 3.72, 2.79), force_arrow(fr, 5, 3.75, 5, -0.25), force_arrow(fr, 5, 3.75, 3.08, 6.31),
        point(fr, 5, 3.75, "point-key", "block"),
        label(fr, 9.8, 7.35, "P = 60 N: +300 J", WK, "end", -4, -8), label(fr, 3.72, 2.79, "friction 16 N: −80 J", SM, "end", -6, 30),
        label(fr, 5, -0.25, "W = 40 N: −120 J", SM, "start", 8, 4), label(fr, 3.08, 6.31, "R = 32 N: 0 J", SM, "end", -6, -4),
        text_px(246, 40 + 336 + 24, "net work = 300 − 120 − 80 = 100 J = change in KE", "label label-sm label-work", "middle")])
    return figure(
        "fig-m8-incline-work", (500, 440),
        "A 4 kg block on a rough slope being pulled up it by a 60 N force parallel to the slope, with its 40 N weight, the 32 N normal "
        "reaction and 16 N friction down the slope, drawn at 10 N per unit. Each arrow is labelled with the work it does over a 5 m move up the slope.",
        [panel(fr, body)],
        "<strong>Add up the work of every force.</strong> Over 5 m up the slope (rise 3 m): pull +60 × 5 = +300 J; gravity −40 × 3 = −120 J; "
        "friction −16 × 5 = −80 J; normal reaction 0 (perpendicular). Total = +100 J, which equals the gain in kinetic energy.")


def f_connected():
    """A 1 kg on a smooth table joined to B 3 kg hanging: 2 v^2 = 30 h, so v^2 = 15 h."""
    fr = Frame((-0.2, 3), (-4, 45), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[0.6, 1.2, 2.4], yticks=[9, 18, 36], xlabel="h (m)", ylabel="v² (m² s⁻²)"),
        guide(fr, 0.6, 0, 0.6, 9), guide(fr, 0, 9, 0.6, 9), line_curve(fr, 15, 0, 0, 2.9),
        point(fr, 0.6, 9, "point-key", "given"), point(fr, 1.2, 18, "point", "h12"), point(fr, 2.4, 36, "point", "h24"),
        label(fr, 0.6, 9, "h = 0.6: v² = 9, v = 3", WK, "start", 10, 22), label(fr, 2.4, 36, "(2.4, 36)", SM, "end", -8, -8),
        label(fr, 0.2, 35, "v² = 15h", SM, "start", 0, 0)])
    return figure(
        "fig-m8-connected", (560, 400),
        "A graph of v squared against the distance h fallen by the hanging 3 kg particle, for a 1 kg particle on a smooth table joined to it "
        "by a string over a pulley, released from rest. It is the straight line v squared equals 15h, passing through (0.6, 9), (1.2, 18) and (2.4, 36).",
        [panel(fr, body)],
        "<strong>Energy of a connected system: treat both particles at once.</strong> B loses 3 × 10 × h of GPE; both particles gain KE: "
        "30h = ½(1 + 3)v² = 2v², so v² = 15h. At h = 0.6 m: v² = 9, v = 3 m/s. The tension does equal and opposite work on the two "
        "particles, so it never appears in the system equation.")


FIGURES = {"work_angle": f_work_angle, "force_distance": f_force_distance, "slide": f_slide, "energy_bars": f_energy_bars,
           "incline_work": f_incline_work, "friction_turn": f_friction_turn, "connected": f_connected}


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
