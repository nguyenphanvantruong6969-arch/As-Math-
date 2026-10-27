#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md (authoring helper, not run by the build).

    python3 scripts/figures_power.py OUT_DIR [--apply Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md]

Same workflow as figures_forces2d.py (g = 10): graphs drawn from their equations, bars as exact rectangles, force arrows
read back by scripts/check_figures.py. The hill uses the 7-24-25 triangle (sin 0.28, cos 0.96) so every arrow is exact.
Hand-worked values: scripts/expect_power.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, box, figure, force_arrow, guide, label, line_curve, panel, point, rational_curve, region,
                        splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def rect(fr, x0, x1, y0, y1, cls="shade"):
    return region(fr, [(x0, y0), (x0, y1), (x1, y1), (x1, y0)], cls)


def f_power_time():
    """P rises 0 to 10 kW over 4 s, then stays at 10 kW to t = 10: work 20 + 60 = 80 kJ, average power 8 kW."""
    fr = Frame((-1, 12), (-2, 13), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (4, 10), (4, 0)]), rect(fr, 4, 10, 0, 10, "shade-2"),
        axes(fr, xticks=[4, 10], yticks=[8, 10], xlabel="t (s)", ylabel="P (kW)"), guide(fr, 0, 8, 10, 8),
        line_curve(fr, 2.5, 0, 0, 4), line_curve(fr, 0, 10, 4, 10),
        point(fr, 4, 10, "point-key", "full"), point(fr, 10, 10, "point", "end"),
        label(fr, 2.7, 3.2, "½ × 4 × 10 = 20 kJ", SM, "middle", 0, 0), label(fr, 7, 5, "6 × 10 = 60 kJ", WK, "middle", 0, 0),
        label(fr, 10.4, 8, "mean 8 kW", SM, "end", 0, -8)])
    return figure(
        "fig-m9-power-time", (560, 400),
        "A power–time graph: the power rises steadily from 0 to 10 kW in 4 s, then stays at 10 kW until t equals 10 s. The area under it, a "
        "triangle of 20 kJ and a rectangle of 60 kJ, is the work done, 80 kJ. A dashed line at 8 kW marks the average power.",
        [panel(fr, body)],
        "<strong>Work done = area under the power–time graph.</strong> 20 + 60 = 80 kJ in 10 s, so the average power is 80/10 = 8 kW. "
        "Average power is total work divided by total time; instantaneous power is P = Fv at that moment.")


def f_pv():
    """Left: a constant driving force of 2 kN gives P = 2v kW. Right: constant power 24 kW gives F = 24/v kN; with R = 2 kN the car tops out at 12 m/s."""
    f1 = Frame((-1, 15), (-3, 32), (40, 56, 300, 260))
    f2 = Frame((-1, 28), (-1, 9), (400, 56, 300, 260))
    p1 = "\n".join([
        axes(f1, xticks=[6, 12], yticks=[12, 24], xlabel="v (m/s)", ylabel="P (kW)"), line_curve(f1, 2, 0, 0, 14.5),
        guide(f1, 6, 0, 6, 12), guide(f1, 12, 0, 12, 24),
        point(f1, 6, 12, "point", "c6"), point(f1, 12, 24, "point-key", "c12"),
        label(f1, 6, 12, "(6, 12)", SM, "end", -8, -6), label(f1, 12, 24, "(12, 24)", SM, "end", -8, -6),
        text_px(190, 56 + 260 + 30, "constant force F = 2 kN: P = Fv rises with v", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        axes(f2, xticks=[4, 12, 24], yticks=[2, 6], xlabel="v (m/s)", ylabel="F (kN)"), guide(f2, 4, 0, 4, 6), guide(f2, 12, 0, 12, 2),
        rational_curve(f2, 0, 24, 1, 0, 2.5, 28), line_curve(f2, 0, 2, 0, 28, "curve-2"),
        point(f2, 4, 6, "point", "d4"), point(f2, 12, 2, "point-key", "vmax"), point(f2, 24, 1, "point", "d24"),
        label(f2, 4, 6, "(4, 6)", SM, "start", 8, 4), label(f2, 12, 2, "F = R: v = 12", WK, "start", 8, -26), label(f2, 28, 2, "R = 2 kN", SM, "end", 0, -8),
        text_px(550, 56 + 260 + 30, "constant power 24 kW: F = P/v falls as v rises", "label label-sm label-work", "middle")])
    return figure(
        "fig-m9-pv", (740, 380),
        "Left: power against speed for a constant 2 kN driving force, a straight line through the origin passing (6, 12) and (12, 24). Right: driving "
        "force against speed at a constant power of 24 kW, a falling curve F equals 24 over v through (4, 6), (12, 2) and (24, 1), with a horizontal "
        "line at the resistance R equal to 2 kN meeting it at 12 m/s.",
        [panel(f1, p1, "P = Fv, F constant"), panel(f2, p2, "F = P/v, P constant")],
        "<strong>P = Fv: fix one, the other varies.</strong> Constant F: power grows in proportion to speed. Constant P: the driving force falls "
        "as the car speeds up. With resistance R = 2 kN the car accelerates while F &gt; R, and reaches its steady maximum speed when F = R: "
        "v = P/R = 24000/2000 = 12 m/s.", wide=True)


def f_accel_speed():
    """P = 24 kW, m = 1000 kg, R = 2000 N: a = (24/v - 2) m/s^2, zero at 12 m/s."""
    fr = Frame((-1, 16), (-2, 8), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[4, 8, 12], yticks=[1, 2, 4], xlabel="v (m/s)", ylabel="a (m s⁻²)"),
        rational_curve(fr, -2, 24, 1, 0, 2.5, 15.5),
        point(fr, 4, 4, "point", "a4"), point(fr, 6, 2, "point", "a6"), point(fr, 8, 1, "point", "a8"), point(fr, 12, 0, "point-key", "vmax"),
        label(fr, 4, 4, "v = 4: a = 4", SM, "start", 8, -6), label(fr, 6, 2, "v = 6: a = 2", SM, "start", 8, -6),
        label(fr, 8, 1, "v = 8: a = 1", SM, "start", 8, -6), label(fr, 12, 0, "max speed 12: a = 0", WK, "start", -60, -26)])
    return figure(
        "fig-m9-accel-speed", (560, 400),
        "Acceleration against speed for a 1000 kg car working at a constant 24 kW against a 2000 N resistance: the curve falls from 4 m/s squared at "
        "4 m/s through 2 at 6 m/s and 1 at 8 m/s to zero at 12 m/s, the steady maximum speed.",
        [panel(fr, body)],
        "<strong>At constant power, acceleration shrinks with speed.</strong> F = P/v, so ma = P/v − R, i.e. a = (24000/v − 2000)/1000 = 24/v − 2. "
        "At v = 6: a = 4 − 2 = 2. At v = 12: a = 0 and the speed stays constant: P = Rv.")


def f_ke_distance():
    """Net force 500 N on 1000 kg: KE gained (kJ) = 0.5 s; v^2 = s: s = 36 gives 6 m/s, s = 100 gives 10 m/s."""
    fr = Frame((-5, 115), (-6, 60), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[36, 100], yticks=[18, 50], xlabel="s (m)", ylabel="KE gained (kJ)"),
        guide(fr, 36, 0, 36, 18), guide(fr, 0, 18, 36, 18), guide(fr, 100, 0, 100, 50), guide(fr, 0, 50, 100, 50), line_curve(fr, 0.5, 0, 0, 110),
        point(fr, 36, 18, "point", "s36"), point(fr, 100, 50, "point-key", "s100"),
        label(fr, 36, 18, "s = 36: v = 6 m/s", SM, "start", 10, 4), label(fr, 100, 50, "s = 100: v = 10 m/s", WK, "end", -8, -8),
        label(fr, 14, 18, "gradient = net force = 500 N", SM, "start", 0, -50)])
    return figure(
        "fig-m9-ke-distance", (560, 400),
        "A graph of the kinetic energy gained, in kilojoules, against the distance travelled for a 1000 kg car under a constant net force of 500 N: "
        "a straight line through the origin with gradient 0.5, passing (36, 18) and (100, 50).",
        [panel(fr, body)],
        "<strong>Work–energy principle: net force × distance = change in KE.</strong> 500 s joules gained, i.e. 0.5s kJ. At s = 36 m "
        "the KE is 18 kJ, so ½(1000)v² = 18000 and v = 6 m/s; at s = 100 m it is 50 kJ and v = 10 m/s. The gradient of the line is the net force.")


def f_hill():
    """500 kg car up a slope with sin 0.28 (7-24-25): drive 1600 N at steady speed, resistance 200 N; at 20 m/s that needs 32 kW (1000 N per unit)."""
    fr = Frame((-4, 4), (-6, 6), (50, 40, 288, 432))
    body = "\n".join([
        guide(fr, -4, -1.1667, 4, 1.1667), point(fr, 0, 0, "point-key", "car"),
        force_arrow(fr, 0, 0, 0, -5), force_arrow(fr, 0, 0, -1.344, 4.608), force_arrow(fr, 0, 0, 1.536, 0.448), force_arrow(fr, 0, 0, -0.192, -0.056),
        label(fr, 0, -5, "weight 5000 N", SM, "start", 8, 4), label(fr, -1.344, 4.608, "normal 4800 N", SM, "start", 8, 4),
        label(fr, 1.536, 0.448, "drive 1600 N", WK, "start", 6, -8), label(fr, -0.192, -0.056, "R = 200 N", SM, "end", -6, 18),
        text_px(194, 40 + 432 + 24, "1400 + 200 = 1600 N: P = 1600 × 20 = 32 kW", "label label-sm label-work", "middle")])
    return figure(
        "fig-m9-hill", (440, 520),
        "A 500 kg car on a hill whose slope has sine 0.28, drawn at 1000 N per unit: the weight 5000 N straight down, the normal reaction 4800 N at "
        "right angles to the road, a 1600 N driving force up the slope and a 200 N resistance down the slope. The slope itself is the thin dashed line.",
        [panel(fr, body)],
        "<strong>Hill at steady speed: drive = weight component + resistance.</strong> mg sin α = 5000 × 0.28 = 1400 N, plus R = 200, so F = 1600 N. "
        "At 20 m/s the power is P = Fv = 32 kW. Downhill the weight component helps: F = R − mg sin α, which can be zero or negative.")


def f_efficiency():
    """A crane lifts 200 kg at a steady 0.5 m/s: useful power mgv = 1000 W; 80% efficient means 1250 W input, 250 W wasted."""
    fr = Frame((0, 8), (-100, 1450), (60, 40, 440, 300))
    body = "\n".join([
        rect(fr, 1, 2.2, 0, 1250), rect(fr, 3.6, 4.8, 0, 1000), rect(fr, 5.0, 6.2, 0, 250, "shade-2"),
        axes(fr, xticks=[], yticks=[250, 1000, 1250], xlabel="", ylabel="power (W)"),
        point(fr, 1.6, 1250, "point", "input"), point(fr, 4.2, 1000, "point", "useful"), point(fr, 5.6, 250, "point", "waste"),
        label(fr, 1.6, 0, "input", SM, "middle", 0, 18), label(fr, 4.2, 0, "useful", SM, "middle", 0, 18), label(fr, 5.6, 0, "wasted", SM, "middle", 0, 18),
        label(fr, 1.6, 625, "1250 W", WK, "middle", 0, 0), label(fr, 4.2, 500, "mgv = 1000 W", WK, "middle", 0, 0), label(fr, 5.6, 125, "250 W", SM, "middle", 0, -8)])
    return figure(
        "fig-m9-efficiency", (560, 400),
        "A bar chart of power for a crane lifting 200 kg at 0.5 m/s: the engine puts in 1250 W, of which 1000 W is useful (lifting the load) and "
        "250 W is wasted, so the efficiency is 80 per cent.",
        [panel(fr, body)],
        "<strong>Efficiency = useful power ÷ input power.</strong> Useful power = Fv = mg × v = 200 × 10 × 0.5 = 1000 W. At 80 % efficiency the input is "
        "1000/0.8 = 1250 W, so 250 W is lost as heat and friction.")


FIGURES = {"power_time": f_power_time, "pv": f_pv, "accel_speed": f_accel_speed, "ke_distance": f_ke_distance,
           "hill": f_hill, "efficiency": f_efficiency}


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
