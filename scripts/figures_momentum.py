#!/usr/bin/env python3
"""Figures for Mechanics-Paper-4/07-Momentum.md (authoring helper, not run by the build).

    python3 scripts/figures_momentum.py OUT_DIR [--apply Mechanics-Paper-4/07-Momentum.md]

Same workflow as figures_forces2d.py: collision diagrams use velocity arrows at 0.5 unit per m/s (boxes mark the
bodies), graphs are drawn from their equations; scripts/check_figures.py reads every arrow end back and compares it
with the hand-worked vectors in scripts/expect_momentum.py.
"""
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, box, figure, force_arrow, guide, label, line_curve, panel, point, rational_curve, region,
                        splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"


def _frame(left, top=70, w=330, h=130):
    return Frame((-8, 8), (-1.5, 3.5), (left, top, w, h))


def f_signed():
    """A 3 kg moving at +4 and B 2 kg at -5: momenta +12 and -10, total +2."""
    fr = Frame((-6, 6), (-1.5, 3), (60, 56, 480, 180))
    body = "\n".join([
        box(fr, -4, -0.5, -2, 0.5), box(fr, 2, -0.5, 4, 0.5),
        force_arrow(fr, -2, 1.2, 0, 1.2), force_arrow(fr, 2, 1.2, -0.5, 1.2),
        force_arrow(fr, -5.5, -1.2, -3.5, -1.2),
        label(fr, -3, 0, "A  3 kg", SM, "middle", 0, 4), label(fr, 3, 0, "B  2 kg", SM, "middle", 0, 4),
        label(fr, -1, 1.2, "+4 m/s", SM, "middle", 0, -8), label(fr, 0.8, 1.2, "−5 m/s", SM, "middle", 0, -8),
        label(fr, -4.5, -1.2, "positive →", WK, "start", 8, 18)])
    return figure(
        "fig-m7-signed", (600, 320),
        "Two bodies on a line with positive direction to the right: A of 3 kg moving right at 4 m/s and B of 2 kg moving left at 5 m/s, "
        "shown with arrows at a scale of one half unit per metre per second.",
        [panel(fr, body)],
        "<strong>Momentum has a sign: p = mv.</strong> With right positive, A: 3 × (+4) = +12 and B: 2 × (−5) = −10. The total "
        "momentum is +12 − 10 = +2 kg m s⁻¹, to the right, even though B is moving. Choose the positive direction first, then put "
        "every velocity in with its own sign.")


def f_coalesce():
    """4 kg at 6 m/s hits 2 kg at rest and they join: 24 = 6v, v = 4."""
    f1, f2 = _frame(30), _frame(390)
    p1 = "\n".join([
        box(f1, -6, -0.5, -4, 0.5), box(f1, 0, -0.5, 1.4, 0.5), force_arrow(f1, -4, 1.2, -1, 1.2),
        label(f1, -5, 0, "4 kg", SM, "middle", 0, 4), label(f1, 0.7, 0, "2 kg", SM, "middle", 0, 4),
        label(f1, -2.5, 1.2, "6 m/s", SM, "middle", 0, -8), label(f1, 0.7, 1.2, "at rest", SM, "middle", 0, -8),
        text_px(195, 70 + 130 + 24, "momentum: 4 × 6 + 2 × 0 = 24", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -2, -0.5, 1, 0.5), force_arrow(f2, 1, 1.2, 3, 1.2),
        label(f2, -0.5, 0, "6 kg", SM, "middle", 0, 4), label(f2, 2, 1.2, "4 m/s", SM, "middle", 0, -8),
        text_px(555, 70 + 130 + 24, "24 = 6v, so v = 4 m/s", "label label-sm label-work", "middle")])
    return figure(
        "fig-m7-coalesce", (740, 250),
        "Before: a 4 kg particle moving right at 6 m/s towards a 2 kg particle at rest. After: they stick together as a 6 kg body moving "
        "right at 4 m/s. Arrows are drawn at half a unit per metre per second.",
        [panel(f1, p1, "before"), panel(f2, p2, "after (coalesced)")],
        "<strong>Coalescence: one velocity afterwards.</strong> m₁u₁ + m₂u₂ = (m₁ + m₂)v gives 24 = 6v, v = 4 m s⁻¹. The combined body is "
        "slower than the first particle (it has had to share its momentum with more mass) but faster than the one that was at rest.",
        wide=True)


def f_separate():
    """2 kg at 6 m/s hits 6 kg at rest: after, A at -3 (rebounds) and B at 3: 12 = -6 + 18."""
    f1, f2 = _frame(30), _frame(390)
    p1 = "\n".join([
        box(f1, -6, -0.5, -4, 0.5), box(f1, 0, -0.5, 2, 0.5), force_arrow(f1, -4, 1.2, -1, 1.2),
        label(f1, -5, 0, "A 2 kg", SM, "middle", 0, 4), label(f1, 1, 0, "B 6 kg", SM, "middle", 0, 4),
        label(f1, -2.5, 1.2, "6 m/s", SM, "middle", 0, -8),
        text_px(195, 70 + 130 + 24, "momentum: 2 × 6 + 6 × 0 = 12", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        box(f2, -4, -0.5, -2, 0.5), box(f2, 0, -0.5, 2, 0.5), force_arrow(f2, -4, 1.2, -5.5, 1.2), force_arrow(f2, 2, 1.2, 3.5, 1.2),
        label(f2, -3, 0, "A", SM, "middle", 0, 4), label(f2, 1, 0, "B", SM, "middle", 0, 4),
        label(f2, -4.75, 1.2, "−3", SM, "middle", 0, -8), label(f2, 2.75, 1.2, "+3", SM, "middle", 0, -8),
        text_px(555, 70 + 130 + 24, "2(−3) + 6(3) = −6 + 18 = 12 ✓", "label label-sm label-work", "middle")])
    return figure(
        "fig-m7-separate", (740, 250),
        "Before: A of 2 kg moving right at 6 m/s towards B of 6 kg at rest. After the collision they separate: A rebounds left at 3 m/s and "
        "B moves right at 3 m/s. Arrows are at half a unit per metre per second.",
        [panel(f1, p1, "before"), panel(f2, p2, "after (separate)")],
        "<strong>A light body hitting a heavy one can bounce back.</strong> Total momentum is conserved: 12 = 2v_A + 6v_B. With "
        "v_B = 3 (the extra condition given), v_A = (12 − 18)/2 = −3: the minus sign means A reverses direction.", wide=True)


def f_ke():
    """Kinetic energy before and after: coalescence 72 -> 48 (loses 24), separation 36 -> 36 (no loss)."""
    fr = Frame((0, 8.5), (-6, 85), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(1, 0), (1, 72), (2, 72), (2, 0)]), region(fr, [(2.2, 0), (2.2, 48), (3.2, 48), (3.2, 0)], "shade-2"),
        region(fr, [(5, 0), (5, 36), (6, 36), (6, 0)]), region(fr, [(6.2, 0), (6.2, 36), (7.2, 36), (7.2, 0)], "shade-2"),
        axes(fr, xticks=[], yticks=[36, 48, 72], xlabel="", ylabel="KE (J)"),
        point(fr, 1.5, 72, "point", "b1"), point(fr, 2.7, 48, "point", "a1"), point(fr, 5.5, 36, "point", "b2"), point(fr, 6.7, 36, "point", "a2"),
        label(fr, 1.5, 0, "before", SM, "middle", 0, 18), label(fr, 2.7, 0, "after", SM, "middle", 0, 18),
        label(fr, 5.5, 0, "before", SM, "middle", 0, 18), label(fr, 6.7, 0, "after", SM, "middle", 0, 18),
        label(fr, 2.1, 0, "coalescence: loses 24 J", WK, "middle", 0, 38), label(fr, 6.1, 0, "elastic rebound: no loss", WK, "middle", 0, 38)])
    return figure(
        "fig-m7-ke", (560, 420),
        "A bar chart of kinetic energy. For the coalescence of 4 kg at 6 m/s with 2 kg at rest the energy falls from 72 J to 48 J. For the "
        "separation of 2 kg at 6 m/s from 6 kg at rest, ending at minus 3 and plus 3 m/s, it stays at 36 J.",
        [panel(fr, body)],
        "<strong>Momentum is always conserved; kinetic energy usually is not.</strong> Coalescing: ½·4·6² = 72 J before, ½·6·4² = 48 J after, "
        "a loss of 24 J (as heat and sound). Separating with v_A = −3, v_B = +3: ½·2·6² = 36 J before, ½·2·3² + ½·6·3² = 9 + 27 = 36 J "
        "after: no loss, an elastic collision.")


def f_wall():
    """0.5 kg ball hits a wall at 8 m/s and rebounds at 6 m/s: momentum change 0.5 x 14 = 7 N s."""
    f1, f2 = Frame((-8, 3), (-1.5, 3.5), (30, 70, 330, 130)), Frame((-8, 3), (-1.5, 3.5), (390, 70, 330, 130))
    p1 = "\n".join([
        guide(f1, 0, -1.2, 0, 1.8, "dim"), box(f1, -6, -0.5, -5, 0.5), force_arrow(f1, -5.5, 1.2, -1.5, 1.2),
        label(f1, -5.5, 0, "0.5 kg", SM, "middle", 0, 4), label(f1, -3.5, 1.2, "8 m/s", SM, "middle", 0, -8), label(f1, 0, -1.2, "wall", SM, "middle", 0, 16),
        text_px(195, 70 + 130 + 24, "momentum +4 (towards the wall)", "label label-sm label-work", "middle")])
    p2 = "\n".join([
        guide(f2, 0, -1.2, 0, 1.8, "dim"), box(f2, -2, -0.5, -1, 0.5), force_arrow(f2, -1.5, 1.2, -4.5, 1.2),
        label(f2, -1.5, 0, "0.5 kg", SM, "middle", 0, 4), label(f2, -3, 1.2, "6 m/s", SM, "middle", 0, -8), label(f2, 0, -1.2, "wall", SM, "middle", 0, 16),
        text_px(555, 70 + 130 + 24, "momentum −3;  change = −3 − 4 = −7", "label label-sm label-work", "middle")])
    return figure(
        "fig-m7-wall", (740, 250),
        "A 0.5 kg ball approaching a wall on its right at 8 m/s, then after the impact moving away to the left at 6 m/s. The arrows are at "
        "half a unit per metre per second.",
        [panel(f1, p1, "before"), panel(f2, p2, "after")],
        "<strong>A wall reverses the velocity and reverses the momentum.</strong> With the wall to the right as positive: before +0.5 × 8 = +4, "
        "after 0.5 × (−6) = −3. The change is −7 kg m s⁻¹; the wall exerts an impulse of 7 N s away from itself. The ball "
        "keeps 6/8 = ¾ of its speed.", wide=True)


def f_meeting():
    """A from 0 at 3 m/s and B from 20 m at -2 m/s meet at t = 4 (x = 12); masses 2 kg and 3 kg stick and stop."""
    fr = Frame((-0.5, 7), (-2, 24), (60, 40, 440, 330))
    body = "\n".join([
        axes(fr, xticks=[2, 4, 6], yticks=[12, 20], xlabel="t (s)", ylabel="position (m)"), guide(fr, 4, 0, 4, 12), guide(fr, 0, 12, 4, 12),
        line_curve(fr, 3, 0, 0, 4, "curve"), line_curve(fr, -2, 20, 0, 4, "curve-2"), line_curve(fr, 0, 12, 4, 6.5, "curve-3"),
        point(fr, 0, 0, "point", "A0"), point(fr, 0, 20, "point", "B0"), point(fr, 4, 12, "point-key", "meet"),
        label(fr, 2, 6, "A: +3 m/s", SM, "start", 8, 18), label(fr, 2, 16, "B: −2 m/s", SM, "start", 8, -2),
        label(fr, 4, 12, "meet at t = 4, x = 12", WK, "start", 10, -8), label(fr, 5.2, 12, "stuck: p = 6 − 6 = 0", SM, "start", 0, 18)])
    return figure(
        "fig-m7-meeting", (560, 430),
        "Position against time for two particles approaching each other: A from 0 at 3 m/s and B from 20 m at 2 m/s towards it. The lines "
        "cross at t equals 4 at x equals 12. After the collision, as a joined body of momentum zero, the dashed line is flat.",
        [panel(fr, body)],
        "<strong>Common clock: closing speed gives the meeting time.</strong> They approach at 3 + 2 = 5 m/s over 20 m, so they meet "
        "after 4 s at x = 3 × 4 = 12. If A is 2 kg and B is 3 kg, the total momentum 2(3) + 3(−2) = 0, so after coalescing the "
        "pair is at rest at x = 12.")


def f_stop():
    """The joined 6 kg body at 4 m/s slides on rough ground (mu = 0.2): F = 12 N, a = -2, stops after 2 s and 4 m."""
    fr = Frame((-0.5, 3), (-1, 6), (60, 40, 440, 300))
    body = "\n".join([
        region(fr, [(0, 0), (0, 4), (2, 0)]), axes(fr, xticks=[1, 2], yticks=[2, 4], xlabel="t (s)", ylabel="v (m/s)"), line_curve(fr, -2, 4, 0, 2),
        point(fr, 0, 4, "point", "start"), point(fr, 1, 2, "point", "mid"), point(fr, 2, 0, "point-key", "stop"),
        label(fr, 0.2, 4, "4 m/s straight after impact", SM, "start", 8, -8), label(fr, 0.55, 1.1, "area = ½ × 2 × 4 = 4 m", WK, "start", 0, 0),
        label(fr, 1.1, 3.2, "a = −μg = −2", SM, "start", 6, 0)])
    return figure(
        "fig-m7-stop", (560, 400),
        "A velocity–time graph for a 6 kg joined body that leaves the collision at 4 m/s and decelerates at 2 m/s squared on rough ground to "
        "rest at t equals 2. The triangle under it, with area 4, is the distance slid.",
        [panel(fr, body)],
        "<strong>After the impact, use F = ma and SUVAT with the post-collision velocity.</strong> Friction F = μR = 0.2 × 60 = 12 N, so "
        "6a = −12, a = −2. Then t = 4/2 = 2 s and s = 4²/(2 × 2) = 4 m. The momentum principle fixed the 4 m/s; the forces take over after.")


def f_inverse():
    """m kg at 6 m/s hits 3 kg at rest and joins it: v = 6m/(m + 3); v = 2 gives m = 1.5, a loss of 18 J."""
    fr = Frame((-0.5, 13), (-0.5, 7), (60, 40, 440, 300))
    body = "\n".join([
        axes(fr, xticks=[3, 6, 9, 12], yticks=[2, 4.5, 6], xlabel="m (kg)", ylabel="v after (m/s)"), guide(fr, 0, 6, 13, 6),
        guide(fr, 1.5, 0, 1.5, 2), guide(fr, 0, 2, 1.5, 2),
        rational_curve(fr, 6, 0, 1, 3, 0, 13),
        point(fr, 1.5, 2, "point-key", "given"), point(fr, 3, 3, "point", "equal"), point(fr, 9, 4.5, "point", "heavy"),
        label(fr, 1.5, 2, "m = 1.5 gives v = 2", WK, "start", 10, 22), label(fr, 3, 3, "m = 3: v = 3", SM, "start", 10, 18),
        label(fr, 13, 6, "v = 6 (a very heavy bullet)", SM, "end", 0, -8)])
    return figure(
        "fig-m7-inverse", (560, 400),
        "A graph of the final speed v equals 6m over (m plus 3) against the mass m of a particle moving at 6 m/s that sticks to a 3 kg "
        "particle at rest. The curve rises towards 6 and passes through (1.5, 2), (3, 3) and (9, 4.5).",
        [panel(fr, body)],
        "<strong>Inverse collisions: set up v in terms of the unknown, then use the extra condition.</strong> 6m = (m + 3)v. If v = 2 "
        "then 6m = 2m + 6, m = 1.5. The extra fact (here the 18 J of energy lost: 27 − 9) confirms it. The combined speed "
        "can never reach the incoming speed 6, because the body at rest always adds some mass.")


FIGURES = {"signed": f_signed, "coalesce": f_coalesce, "separate": f_separate, "ke": f_ke, "wall": f_wall,
           "meeting": f_meeting, "stop": f_stop, "inverse": f_inverse}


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
