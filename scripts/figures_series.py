#!/usr/bin/env python3
"""Figures for Pure-Mathematics-1/06-Series.md (authoring helper, not run by the build).

    python3 scripts/figures_series.py OUT_DIR [--apply Pure-Mathematics-1/06-Series.md]

Same workflow as figures_quadratics.py. Terms of a sequence are dots at (n, u_n); curves through them
(`exp:a,r,c` means a*r^x + c) show the trend. scripts/check_figures.py tests the finished note against
scripts/expect_series.py.
"""
import math
import re
import sys
from pathlib import Path

from svg_graphs import (Frame, axes, curve, figure, func_curve, guide, label, line_curve, panel, point,
                        rational_curve, region, splice, text_px)

SM, WK = "label label-sm", "label label-sm label-work"
C6 = [math.comb(6, r) for r in range(7)]


def f_pascal():
    """Pascal's triangle, rows 0 to 6: each entry is the sum of the two above (10 + 10 = 20)."""
    fr = Frame((0, 520), (0, 330), (0, 0, 520, 330))
    parts = []
    pos = {}
    for i in range(7):
        for j in range(i + 1):
            x, y = 260 + (j - i / 2) * 56, 40 + i * 46
            pos[(i, j)] = (x, y)
            cls = "label label-work" if (i, j) in ((5, 2), (5, 3), (6, 3)) else "label"
            parts.append(text_px(x, y + 5, str(math.comb(i, j)), cls, "middle"))
        parts.append(text_px(24, 40 + i * 46 + 5, f"n = {i}", "label label-sm", "start"))
    for a in ((5, 2), (5, 3)):
        parts.append(f'<path class="guide-arrow" d="M{pos[a][0]:.1f} {pos[a][1] + 9:.1f}L{pos[(6, 3)][0] + (6 if a == (5, 2) else -6):.1f} {pos[(6, 3)][1] - 15:.1f}"/>')
    parts.append(text_px(430, 40 + 6 * 46 + 5, "10 + 10 = 20", "label label-sm label-work", "middle"))
    return figure(
        "fig-se-pascal", (520, 330),
        "Pascal's triangle from row n equals 0 to row n equals 6: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1; 1 6 15 20 15 6 1. "
        "Arrows show that the middle entry 20 of row 6 is the sum of the two 10s above it.",
        [panel(fr, "\n".join(parts))],
        "<strong>Each entry is the sum of the two above it.</strong> Row n lists the binomial coefficients C(n, 0), …, C(n, n), "
        "which are the coefficients in (1 + x)ⁿ. Row 6 is 1, 6, 15, 20, 15, 6, 1, so (1 + x)⁶ = 1 + 6x + 15x² + 20x³ + "
        "15x⁴ + 6x⁵ + x⁶. The rows read the same backwards: C(n, r) = C(n, n − r).")


def f_binomial_row():
    """C(6, r) against r: symmetric, largest in the middle."""
    fr = Frame((-1, 7), (-3, 24), (60, 40, 440, 260))
    body = [axes(fr, xticks=list(range(1, 7)), yticks=[10, 20], xlabel="r", ylabel="C(6, r)"), guide(fr, 3, 0, 3, 22)]
    for r, v in enumerate(C6):
        body += [guide(fr, r, 0, r, v, "dim"), point(fr, r, v, "point-key" if r == 3 else "point", f"r{r}"),
                 label(fr, r, v, str(v), SM, "middle", 0, -10)]
    return figure(
        "fig-se-binomial-row", (560, 340),
        "A plot of the binomial coefficients C(6, r) for r from 0 to 6: 1, 6, 15, 20, 15, 6, 1. The values rise to a peak of 20 at "
        "r equals 3 and are symmetric about the dashed vertical line r equals 3.",
        [panel(fr, "\n".join(body))],
        "<strong>The coefficients are symmetric and peak in the middle.</strong> C(6, r) = 6!/(r!(6 − r)!), so C(6, 2) = "
        "15 and C(6, 4) = 15. For (1 − 2x)⁶ each term also carries (−2)ʳ: the x² coefficient is 15 × 4 = 60 and the x³ "
        "coefficient is 20 × (−8) = −160, so the signs alternate.")


def f_ap():
    """AP 20, 16, 12, ... (a = 20, d = -4): first negative term n = 7; S_n = 22n - 2n^2 positive for n < 11."""
    f1 = Frame((-0.5, 9.5), (-10, 26), (40, 56, 300, 240))
    f2 = Frame((-0.5, 12.5), (-10, 70), (400, 56, 300, 240))
    p1 = [axes(f1, xticks=[1, 3, 5, 7], yticks=[-4, 20], xlabel="n", ylabel="uₙ"), line_curve(f1, -4, 24, 0.5, 9, "curve-3")]
    p1 += [point(f1, n, 24 - 4 * n, "point-key" if n == 7 else "point", f"n{n}") for n in range(1, 9)]
    p1 += [label(f1, 7, -4, "first negative: n = 7", SM, "start", 10, 26), label(f1, 6, 0, "u₆ = 0", SM, "end", -8, -8),
           text_px(190, 56 + 240 + 34, "uₙ = 24 − 4n", "label label-sm label-work", "middle"),
           text_px(190, 56 + 240 + 54, "uₙ < 0 when n > 6", "label label-sm", "middle")]
    p2 = [axes(f2, xticks=[2, 5, 8], yticks=[30, 60], xlabel="n", ylabel="Sₙ"), curve(f2, [-2, 22, 0], 0, 11, "curve-3")]
    p2 += [point(f2, n, n * (22 - 2 * n), "point-key" if n in (5, 6) else "point", f"n{n}") for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]
    p2 += [label(f2, 5.5, 60, "greatest S = 60 (n = 5, 6)", SM, "middle", 0, -14),
           label(f2, 11, 0, "S₁₁ = 0", SM, "middle", 0, -10),
           text_px(550, 56 + 240 + 34, "Sₙ = 22n − 2n² = 2n(11 − n)", "label label-sm label-work", "middle"),
           text_px(550, 56 + 240 + 54, "Sₙ > 0 when n < 11", "label label-sm", "middle")]
    return figure(
        "fig-se-ap", (740, 360),
        "Left: the terms of the arithmetic progression with first term 20 and common difference minus 4 plotted against n, falling "
        "along a straight line through (6, 0); the first negative term is the seventh. Right: the sums of the first n terms, which "
        "rise to 60 at n equals 5 and 6, then fall to 0 at n equals 11.",
        [panel(f1, "\n".join(p1), "terms uₙ"), panel(f2, "\n".join(p2), "sums Sₙ")],
        "<strong>An AP is a straight line of dots; its sum is a parabola of dots.</strong> uₙ = 20 + (n − 1)(−4) = 24 − 4n "
        "is negative when n &gt; 6, so u₇ = −4 is the first negative term. Sₙ = n/2[40 + (n − 1)(−4)] = 22n − 2n² "
        "= 2n(11 − n) peaks at 60 and is positive only for n &lt; 11 (S₁₁ = 0).", wide=True)


def f_gp_sums():
    """GP 48, 24, 12, ... (r = 1/2): terms u_n = 96 (1/2)^n, partial sums S_n = 96 - 96 (1/2)^n -> 96."""
    fr = Frame((-0.5, 9), (-10, 108), (60, 40, 480, 270))
    body = [axes(fr, xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[48, 96], xlabel="n"),
            guide(fr, 0, 96, 9, 96),
            func_curve(fr, "exp:96,0.5,0", lambda x: 96 * 0.5 ** x, 0.5, 8.5, "curve-2"),
            func_curve(fr, "exp:-96,0.5,96", lambda x: 96 - 96 * 0.5 ** x, 0.5, 8.5, "curve")]
    for n in range(1, 6):
        body.append(point(fr, n, 96 * 0.5 ** n, "point", f"u{n}"))
        body.append(point(fr, n, 96 - 96 * 0.5 ** n, "point-key", f"s{n}"))
    body += [label(fr, 8.6, 96, "S∞ = 96", WK, "end", 0, -8),
             label(fr, 1, 48, "u₁ = S₁ = 48", SM, "start", 8, -10),
             label(fr, 3, 12, "terms uₙ → 0", SM, "start", 12, -8),
             label(fr, 4, 90, "sums Sₙ → 96", SM, "start", 8, 22)]
    return figure(
        "fig-se-gp-sums", (620, 350),
        "For the geometric series 48, 24, 12 and so on with common ratio one half, the terms (blue dots) fall towards 0 while the "
        "partial sums (orange dots) rise towards the dashed line at 96: 48, 72, 84, 90, 93.",
        [panel(fr, "\n".join(body))],
        "<strong>A convergent GP: terms shrink to 0, sums level off at a/(1 − r).</strong> a = 48, r = ½, so "
        "S∞ = 48/(1 − ½) = 96. Partial sums Sₙ = 96(1 − ½ⁿ) = 48, 72, 84, 90, 93, … never overshoot 96.")


def f_gp_ratio():
    """8, 8r, 8r^2, ... for r = 1/2, -1/2, 3/2, -3/2: only |r| < 1 settles down."""
    specs = [(25, "r = ½", 0.5, (-1, 13), "converges to 0"), (210, "r = −½", -0.5, (-7, 11), "converges to 0, alternating"),
             (395, "r = 3/2", 1.5, (-5, 66), "diverges"), (580, "r = −3/2", -1.5, (-66, 66), "diverges, alternating")]
    panels = []
    for left, title, r, yr, words in specs:
        fr = Frame((-0.5, 7), yr, (left, 52, 150, 170))
        body = [axes(fr, xticks=[], yticks=[])]
        body += [point(fr, n, 8 * r ** (n - 1), "point-key" if n == 1 else "point", f"t{n}") for n in range(1, 7)]
        body += [text_px(left + 75, 52 + 170 + 26, words, "label label-sm label-work", "middle"),
                 text_px(left + 75, 52 + 170 + 46, "|r| " + ("<" if abs(r) < 1 else "≥") + " 1", "label label-sm", "middle")]
        panels.append(panel(fr, "\n".join(body), title))
    return figure(
        "fig-se-gp-ratio", (740, 290),
        "The first six terms of the geometric sequence with first term 8 for four common ratios. With ratio one half the terms "
        "shrink towards 0; with ratio minus one half they alternate in sign while shrinking; with ratio 3/2 they grow without "
        "bound; with ratio minus 3/2 they alternate in sign while growing.",
        panels,
        "<strong>A sum to infinity exists only when −1 &lt; r &lt; 1.</strong> Then rⁿ → 0 and S∞ = a/(1 − r). If r = 1 the "
        "terms stay at 8, and if r ≤ −1 or r &gt; 1 they do not settle: the series has no sum to infinity, whatever the "
        "formula would give.", wide=True)


def f_convergence_param():
    """1 + 2x + (2x)^2 + ...: ratio 2x, converges for -1/2 < x < 1/2 to 1/(1 - 2x)."""
    fr = Frame((-1.2, 1.2), (-1, 6), (60, 40, 440, 300))
    body = [region(fr, [(-0.5, -1), (0.5, -1), (0.5, 6), (-0.5, 6)]),
            axes(fr, xticks=[-1, 1], yticks=[1, 2, 4]),
            guide(fr, 0.5, -1, 0.5, 6), guide(fr, -0.5, -1, -0.5, 6),
            rational_curve(fr, 0, 1, -2, 1, -1.2, 1.2),
            point(fr, -0.5, 0.5, "point", "left"), point(fr, 0, 1, "point-key", "zero"), point(fr, 0.25, 2, "point", "quarter"),
            point(fr, -0.5, 0, "point-open", "end-l"), point(fr, 0.5, 0, "point-open", "end-r"),
            label(fr, -0.5, 0.5, "(−½, ½)", SM, "end", -8, 4), label(fr, 0.25, 2, "(¼, 2)", SM, "start", 8, 4),
            label(fr, 0, 5.4, "converges: |2x| < 1", WK, "middle", 0, 0),
            label(fr, 0.5, 0, "x = ½", SM, "start", 6, 18), label(fr, -0.5, 0, "x = −½", SM, "end", -6, 18)]
    return figure(
        "fig-se-convergence-param", (560, 380),
        "The graph of y equals 1 over 1 minus 2x with a shaded vertical band for x between minus one half and one half, "
        "where the geometric series 1 plus 2x plus (2x) squared and so on converges to this value. The curve has a vertical "
        "asymptote at x equals one half.",
        [panel(fr, "\n".join(body))],
        "<strong>When the ratio contains x, convergence restricts x.</strong> 1 + 2x + (2x)² + … has a = 1 and r = 2x, so it "
        "converges only for −1 &lt; 2x &lt; 1, i.e. −½ &lt; x &lt; ½, and then S∞ = 1/(1 − 2x). At x = ¼ the sum is 2; "
        "as x → ½ the sum grows without bound; at x = ½ itself the series diverges.")


def f_linked():
    """AP 2, 8, 14, ... (a = 2, d = 6): the 1st, 2nd and 6th terms 2, 8, 32 form a GP with ratio 4."""
    fr = Frame((-0.5, 7.5), (-5, 40), (60, 40, 440, 260))
    body = [axes(fr, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[8, 32], xlabel="n", ylabel="uₙ"),
            line_curve(fr, 6, -4, 0.3, 7, "curve-3")]
    for n in range(1, 8):
        body.append(point(fr, n, 6 * n - 4, "point-key" if n in (1, 2, 6) else "point", f"n{n}"))
    body += [label(fr, 1, 2, "2", SM, "start", 8, 16), label(fr, 2, 8, "8", SM, "start", 8, 16),
             label(fr, 6, 32, "32", SM, "end", -8, -8),
             label(fr, 0.2, 37, "u₁, u₂, u₆ = 2, 8, 32 is a GP: ×4, ×4", WK, "start", 0, 0)]
    return figure(
        "fig-se-linked", (560, 350),
        "The terms of the arithmetic progression 2, 8, 14, 20, 26, 32, 38 plotted against n along a straight line. The first, "
        "second and sixth terms (2, 8 and 32) are highlighted: they also form a geometric progression with ratio 4.",
        [panel(fr, "\n".join(body))],
        "<strong>Linked AP and GP: turn each statement into an equation in a and d.</strong> If u₁, u₂, u₆ of an AP are in GP, "
        "then (a + d)² = a(a + 5d), so d² = 3ad and d = 3a (d ≠ 0). With a = 2: d = 6 and the terms 2, 8, 32 have "
        "ratio 4.")


FIGURES = {"pascal": f_pascal, "binomial_row": f_binomial_row, "ap": f_ap, "gp_sums": f_gp_sums, "gp_ratio": f_gp_ratio,
           "convergence_param": f_convergence_param, "linked": f_linked}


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
