#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/01-Velocity-and-Acceleration.md (authoring helper, not run by the build).

    python3 scripts/figures_kinematics.py OUT_DIR [--apply Mechanics-Paper-4/01-Velocity-and-Acceleration.md]

Same workflow as figures_quadratics.py. Straight stages are drawn as line segments over their own time
interval and shaded areas are exact polygons; scripts/check_figures.py tests the finished note against the
hand-worked numbers in scripts/expect_kinematics.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, arrow, axes, curve, figure, guide, label, line_curve, panel, point, region, splice,
                        text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def seg(fr, m, c, a, b, cls="curve"):
    return line_curve(fr, m, c, a, b, cls)


def f_number_line():
    """O to A (+8 m) then back to B (+3 m): distance 13 m, displacement +3 m."""
    fr = Frame((-1, 10), (-1.5, 3.5), (40, 40, 440, 160))
    body = "\n".join([
        guide(fr, -1, 0, 10, 0, "axis"),
        arrow(fr, 0, 1.6, 8, 1.6, "guide-arrow"), arrow(fr, 8, 0.8, 3, 0.8, "guide-arrow"),
        point(fr, 0, 0, "point-key", "O"), point(fr, 8, 0, "point", "A"), point(fr, 3, 0, "point-open", "B"),
        label(fr, 0, 0, "O (0)", SM, "middle", 0, 20), label(fr, 8, 0, "A (+8)", SM, "middle", 0, 20),
        label(fr, 3, 0, "B (+3)", SM, "middle", 0, 20),
        label(fr, 4, 1.6, "8 m forwards", WK, "middle", 0, -8), label(fr, 5.5, 0.8, "5 m back", WK, "middle", 0, 18),
        text_px(260, 40 + 160 + 34, "distance = 8 + 5 = 13 m   (a scalar, never negative)", "label label-sm label-work", "middle"),
        text_px(260, 40 + 160 + 54, "displacement = +3 m   (final position − start, a vector)", "label label-sm", "middle"),
    ])
    return figure(
        "fig-m1-number-line", (520, 290),
        "A number line with a particle starting at O (0), moving forwards 8 m to A, then back 5 m to B at +3. The total distance "
        "is 13 m but the displacement from O is +3 m.",
        [panel(fr, body)],
        "<strong>Distance counts every metre; displacement only compares start and finish.</strong> Out 8 m, back 5 m: "
        "distance 13 m, displacement +3 m, and the average speed over a time t is 13/t while the average velocity is +3/t.")


def f_suvat():
    """s = 4t + t^2 (u = 4, a = 2): s(3) = 21, v(3) = 10 is the gradient there."""
    fr = Frame((-0.5, 5), (-4, 40), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3, 4], yticks=[5, 12, 21], xlabel="t (s)", ylabel="s (m)"),
        curve(fr, [1, 4, 0], 0, 4.5), line_curve(fr, 10, -9, 1.9, 4.2, "curve-2"),
        point(fr, 1, 5, "point", "t1"), point(fr, 2, 12, "point", "t2"), point(fr, 3, 21, "point-key", "t3"),
        label(fr, 3, 21, "s = 21 m", SM, "end", -8, -8), label(fr, 3.2, 17, "gradient = v = 10 m/s at t = 3", WK, "start", 6, 40),
        label(fr, 0.1, 6, "starts with gradient u = 4", SM, "start", 0, 0),
    ])
    return figure(
        "fig-m1-suvat", (560, 430),
        "A displacement–time graph for a particle with initial speed 4 m/s and constant acceleration 2 m/s squared: s equals 4t plus t "
        "squared. The curve passes through (1, 5), (2, 12) and (3, 21), and the tangent at t equals 3 has gradient 10.",
        [panel(fr, body)],
        "<strong>Constant acceleration makes the s–t graph a parabola.</strong> s = ut + ½at² = 4t + t² gives 5, 12, 21 m at "
        "t = 1, 2, 3. The gradient grows steadily: v = u + at = 4 + 2t, so v(3) = 10 m/s.")


def f_st_stages():
    """s-t graph: out at 2 m/s for 4 s, rest for 2 s, back at 2 m/s for 4 s."""
    fr = Frame((-1, 11), (-2, 10), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[2, 4, 6, 8, 10], yticks=[4, 8], xlabel="t (s)", ylabel="s (m)"),
        seg(fr, 2, 0, 0, 4), seg(fr, 0, 8, 4, 6), seg(fr, -2, 20, 6, 10),
        point(fr, 4, 8, "point", "out"), point(fr, 6, 8, "point", "rest"), point(fr, 10, 0, "point", "home"),
        label(fr, 2, 4, "v = +2", WK, "start", 8, 18), label(fr, 5, 8, "v = 0", WK, "middle", 0, -10),
        label(fr, 8, 4, "v = −2", WK, "start", 8, 0), label(fr, 4, 8, "(4, 8)", SM, "end", -8, -6),
    ])
    return figure(
        "fig-m1-st-stages", (560, 400),
        "A displacement–time graph in three straight stages: rising from (0, 0) to (4, 8), flat until t equals 6, then falling back "
        "to (10, 0). The gradients are plus 2, 0 and minus 2 metres per second.",
        [panel(fr, body)],
        "<strong>On an s–t graph the gradient is the velocity.</strong> Stage 1: 8 m in 4 s, v = +2. Stage 2: flat, at rest. "
        "Stage 3: −8 m in 4 s, v = −2. The particle ends where it started, so the displacement is 0 while the distance is 16 m.")


def f_tangent():
    """s = t^2: average velocity from t = 2 to 4 is 6, instantaneous velocity at t = 2 is 4."""
    fr = Frame((-0.5, 5), (-2, 18), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3, 4], yticks=[4, 16], xlabel="t (s)", ylabel="s (m)"),
        curve(fr, [1, 0, 0], 0, 4.2), line_curve(fr, 6, -8, 1.5, 4.5, "curve-3"), line_curve(fr, 4, -4, 0.7, 3.4, "curve-2"),
        point(fr, 2, 4, "point-key", "P"), point(fr, 4, 16, "point", "Q"),
        label(fr, 2, 4, "P(2, 4)", SM, "start", 8, 18), label(fr, 4, 16, "Q(4, 16)", SM, "end", -8, 4),
        label(fr, 3.0, 8.8, "chord PQ: average v = 12/2 = 6", WK, "start", 8, 30),
        label(fr, 0.7, 5.5, "tangent at P: v = 4", SM, "start", 4, 0),
    ])
    return figure(
        "fig-m1-tangent", (560, 430),
        "The curve s equals t squared. The dashed chord from P(2, 4) to Q(4, 16) has gradient 6, the average velocity over those "
        "two seconds. The solid tangent at P has gradient 4, the instantaneous velocity at t equals 2.",
        [panel(fr, body)],
        "<strong>Average velocity = gradient of the chord; instantaneous velocity = gradient of the tangent.</strong> "
        "Between t = 2 and 4: (16 − 4)/(4 − 2) = 6 m/s. At t = 2 itself: ds/dt = 2t = 4 m/s. Move Q towards P and the "
        "chord gradient tends to the tangent gradient.")


def f_vt_trapezium():
    """v-t: accelerate 0 to 8 m/s in 4 s, cruise 6 s, brake in 2 s: distance 16 + 48 + 8 = 72 m."""
    fr = Frame((-1, 13), (-2, 11), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (4, 8), (4, 0)]), region(fr, [(4, 0), (4, 8), (10, 8), (10, 0)], "shade-2"),
        region(fr, [(10, 0), (10, 8), (12, 0)]),
        axes(fr, xticks=[4, 10, 12], yticks=[8], xlabel="t (s)", ylabel="v (m/s)"),
        seg(fr, 2, 0, 0, 4), seg(fr, 0, 8, 4, 10), seg(fr, -4, 48, 10, 12),
        point(fr, 4, 8, "point", "p4"), point(fr, 10, 8, "point", "p10"), point(fr, 12, 0, "point", "p12"),
        label(fr, 2.6, 2.4, "½ × 4 × 8 = 16", SM, "middle", 0, 0), label(fr, 7, 4, "6 × 8 = 48", WK, "middle", 0, 0),
        label(fr, 10.9, 2.0, "8", SM, "start", 0, 0), label(fr, 1.5, 7.2, "a = +2", SM, "start", 0, 0),
        label(fr, 11.3, 5.6, "a = −4", SM, "start", 0, 0),
    ])
    return figure(
        "fig-m1-vt-trapezium", (560, 400),
        "A velocity–time graph shaped like a trapezium: velocity rises from 0 to 8 m/s over 4 s, stays at 8 m/s until t equals 10, then "
        "falls to 0 at t equals 12. The three shaded pieces have areas 16, 48 and 8.",
        [panel(fr, body)],
        "<strong>Gradient = acceleration, area = displacement.</strong> Stage gradients: +2, 0 and (0 − 8)/(12 − 10) = −4 m/s². "
        "Areas: ½·4·8 = 16, 6·8 = 48, ½·2·8 = 8, so the total distance is 72 m.")


def f_vt_signed():
    """v = 6 - 2t on 0..8: displacement 9 - 25 = -16 m, distance 34 m."""
    fr = Frame((-1, 9), (-12, 8), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (0, 6), (3, 0)]), region(fr, [(3, 0), (8, -10), (8, 0)], "shade-2"),
        axes(fr, xticks=[3, 8], yticks=[-10, 6], xlabel="t (s)", ylabel="v (m/s)"),
        seg(fr, -2, 6, 0, 8),
        point(fr, 0, 6, "point", "start"), point(fr, 3, 0, "point-key", "turn"), point(fr, 8, -10, "point", "end"),
        label(fr, 1, 2, "+9", WK, "middle", 0, 0), label(fr, 6, -3, "−25", WK, "middle", 0, 0),
        label(fr, 3, 0, "v = 0 at t = 3", SM, "start", 8, -10), label(fr, 8, -10, "(8, −10)", SM, "end", -8, 4),
    ])
    return figure(
        "fig-m1-vt-signed", (560, 400),
        "A straight-line velocity–time graph from (0, 6) to (8, minus 10) crossing the time axis at t equals 3. The triangle above "
        "the axis has area 9 and the triangle below has area 25.",
        [panel(fr, body)],
        "<strong>Split at the crossing.</strong> v = 6 − 2t is zero at t = 3. Above: ½·3·6 = +9 m. Below: ½·5·10 = −25 m. "
        "Displacement = 9 − 25 = −16 m, but distance = 9 + 25 = 34 m: the particle turns round at t = 3.")


def f_discontinuity():
    """A ball moving at 4 m/s hits a wall 12 m away at t = 3 and returns at 2 m/s."""
    f1 = Frame((-1, 10), (-3, 6), (40, 56, 300, 240))
    f2 = Frame((-1, 10), (-2, 14), (400, 56, 300, 240))
    p1 = "\n".join([
        axes(f1, xticks=[3, 9], yticks=[4, -2], xlabel="t (s)", ylabel="v"), seg(f1, 0, 4, 0, 3), seg(f1, 0, -2, 3, 9),
        guide(f1, 3, 4, 3, -2), point(f1, 3, 4, "point", "before"), point(f1, 3, -2, "point-open", "after"),
        text_px(190, 56 + 240 + 30, "velocity jumps from +4 to −2", "label label-sm label-work", "middle"),
        text_px(190, 56 + 240 + 50, "no area added by the jump", "label label-sm", "middle")])
    p2 = "\n".join([
        axes(f2, xticks=[3, 9], yticks=[12], xlabel="t (s)", ylabel="s"), seg(f2, 4, 0, 0, 3), seg(f2, -2, 18, 3, 9),
        point(f2, 3, 12, "point-key", "corner"), point(f2, 9, 0, "point", "home"),
        label(f2, 3, 12, "wall (3, 12)", SM, "start", 8, -8),
        text_px(550, 56 + 240 + 30, "position never jumps: a sharp corner", "label label-sm label-work", "middle"),
        text_px(550, 56 + 240 + 50, "gradient changes from +4 to −2", "label label-sm", "middle")])
    return figure(
        "fig-m1-discontinuity", (740, 360),
        "Left: a velocity–time graph that jumps instantly from plus 4 to minus 2 metres per second at t equals 3, when a ball hits a wall. "
        "Right: the matching displacement–time graph, which rises to 12 m at t equals 3 and then falls back to 0 at t equals 9 with a sharp "
        "corner at the wall.",
        [panel(f1, p1, "v–t graph"), panel(f2, p2, "s–t graph")],
        "<strong>v can jump, s cannot.</strong> Before the wall: 4 m/s for 3 s gives s = 12 m. After: −2 m/s for 6 s returns it to "
        "12 − 12 = 0. The jump itself takes no time, so it adds no area and the s–t graph has a corner, not a gap.", wide=True)


def f_stages_unknown():
    """Accelerate 2 m/s^2 for 5 s to 10 m/s, cruise T s, brake at 5 m/s^2: total distance 100 m gives T = 6.5 s."""
    fr = Frame((-1, 15), (-2, 12), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (5, 10), (5, 0)]), region(fr, [(5, 0), (5, 10), (11.5, 10), (11.5, 0)], "shade-2"),
        region(fr, [(11.5, 0), (11.5, 10), (13.5, 0)]),
        axes(fr, xticks=[5, 11.5, 13.5], yticks=[10], xlabel="t (s)", ylabel="v (m/s)"),
        seg(fr, 2, 0, 0, 5), seg(fr, 0, 10, 5, 11.5), seg(fr, -5, 67.5, 11.5, 13.5),
        point(fr, 5, 10, "point", "a"), point(fr, 11.5, 10, "point-key", "b"), point(fr, 13.5, 0, "point", "c"),
        label(fr, 3.2, 3, "25", SM, "middle", 0, 0), label(fr, 8.3, 5, "10T = 65", WK, "middle", 0, 0),
        label(fr, 12.2, 3.0, "10", SM, "start", 0, 0), label(fr, 11.5, 10, "T = 6.5 s", WK, "middle", 0, -10),
    ])
    return figure(
        "fig-m1-stages-unknown", (560, 400),
        "A velocity–time graph with three stages: rising at 2 m/s squared for 5 s to 10 m/s, constant speed for an unknown time T, then "
        "braking at 5 m/s squared for 2 s. The areas are 25, 10 times T and 10, and together they must equal 100 m, giving T equal to 6.5 s.",
        [panel(fr, body)],
        "<strong>Unknown stage: total area = total distance.</strong> Stage 1: v = 0 + 2·5 = 10, distance 25. Stage 3: braking "
        "from 10 at 5 m/s² takes 2 s, distance 10. Cruise distance = 100 − 25 − 10 = 65 = 10T, so T = 6.5 s.")


def f_vertical():
    """A thrown up at 20 m/s from the ground, B dropped from 20 m at the same instant (g = 10): they meet at t = 1, 15 m up."""
    fr = Frame((-0.5, 4.5), (-3, 24), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[1, 2, 3, 4], yticks=[15, 20], xlabel="t (s)", ylabel="height (m)"),
        guide(fr, 1, 0, 1, 15), curve(fr, [-5, 20, 0], 0, 4), curve(fr, [-5, 0, 20], 0, 2, "curve-2"),
        point(fr, 1, 15, "point-key", "meet"), point(fr, 2, 20, "point", "top"), point(fr, 4, 0, "point", "land"),
        point(fr, 2, 0, "point", "drop"),
        label(fr, 1, 15, "meet: t = 1, 15 m", WK, "start", 10, -8), label(fr, 2, 20, "A's highest point (2, 20)", SM, "start", 8, -6),
        label(fr, 4, 0, "A lands", SM, "end", -6, -10), label(fr, 2, 0, "B lands", SM, "start", 6, -10),
        label(fr, 0.1, 17.5, "B (dropped)", SM, "start", 0, 0), label(fr, 0.2, 7, "A (thrown up)", WK, "start", 0, 0),
    ])
    return figure(
        "fig-m1-vertical", (560, 430),
        "Height against time on one clock for two particles with g equal to 10. A is thrown up at 20 m/s from the ground, rising to "
        "20 m at t equals 2 and landing at t equals 4. B is dropped from 20 m at the same instant and lands at t equals 2. The curves "
        "cross at t equals 1, 15 m above the ground.",
        [panel(fr, body)],
        "<strong>One clock, two equations.</strong> A: h = 20t − 5t². B: h = 20 − 5t². Equal heights: 20t = 20, so t = 1 and "
        "h = 15. A reaches its top when v = 20 − 10t = 0, t = 2, h = 20; it lands when 20t − 5t² = 0, t = 4.")


FIGURES = {"number_line": f_number_line, "suvat": f_suvat, "st_stages": f_st_stages, "tangent": f_tangent,
           "vt_trapezium": f_vt_trapezium, "vt_signed": f_vt_signed, "discontinuity": f_discontinuity,
           "stages_unknown": f_stages_unknown, "vertical": f_vertical}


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
