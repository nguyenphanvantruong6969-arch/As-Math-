# P1.5 Trigonometry: gap report (site: trigonometry)

## Coverage of the site's 11 sub-topics
| # | Sub-topic | Before | Now |
|---|---|---|---|
| 1 | Angles, coordinates and trigonometric ratios | partly (no unit-circle coordinates) | added unit-circle coordinates paragraph + figure |
| 2 | Exact trigonometric values | covered | covered + figure (30-60-90, 45-45-90) |
| 3 | Sine and cosine graphs | covered | covered + figure |
| 4 | Tangent graphs | covered | covered + figure |
| 5 | Inverse trigonometric functions | covered | covered + figure |
| 6 | Basic trigonometric identities | covered | covered |
| 7 | Trigonometric equations on intervals | covered | covered + figure (sin 2x = 1/2) |
| 8 | Quadratic trigonometric equations | covered | covered + figure (rejected root) |
| 9 | Transformed graphs and equations | covered | covered + figure; added greatest/least values |
| 10 | Trigonometric graph reconstruction | missing | added method, example, figure |
| 11 | Trigonometric model synthesis | missing | added tide model method, example, figure |

## Figures added (10, all original, drawn from their equations)
fig-tr-unit-circle, exact-triangles, sin-cos, tan, transformed, inverse, equation, quadratic, reconstruct, model.
Checks: 219/219 (curves on a*f(bx+c)+d, marked points at hand-worked positions, shaded intervals for the model).

## Question patterns mapped to workflows
- Solve a trig equation on an interval: equation figure. Hidden quadratic: quadratic figure.
- Find the equation from a graph: reconstruct figure. Depth/temperature models: model figure.

## Discrepancies with the site
None found. New numbers checked by hand: 5 - 4cos 2x has range [1, 9]; 3cos 3x + 2 has max 5, min -1, period 120; tide h > 5.5 for 1 < t < 5 and 13 < t < 17.

## Changed files
Pure-Mathematics-1/05-Trigonometry.md, html/pure-math-1.html, scripts/svg_graphs.py (func_curve, trig_curve, tick_labels),
scripts/check_figures.py (sin/cos/tan, rsin/rcos/rtan, asin kinds), scripts/figures_trig.py, scripts/expect_trig.py, reports/trig-figures.png.
