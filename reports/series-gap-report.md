# P1.6 Series: gap report (site: series-and-binomial-expansion)

## Coverage of the site's 12 sub-topics
| # | Sub-topic | Before | Now |
|---|---|---|---|
| 1 | Arithmetic sequences and indexed terms | covered | covered + figure |
| 2 | Arithmetic series and paired terms | covered | covered + figure |
| 3 | Inverse arithmetic term and sum conditions | partly | added two-equation method + example |
| 4 | First negative terms and sum inequalities | missing | added method, example, figure |
| 5 | Geometric sequences and missing terms | covered | covered + figure |
| 6 | Three-term conditions and unknown parameters | covered | covered |
| 7 | Finite geometric series | covered | covered |
| 8 | Convergence and sums to infinity | covered | covered + 2 figures |
| 9 | Parameter restrictions for convergence | missing | added x-in-ratio method, example, figure |
| 10 | Linked arithmetic and geometric progressions | missing | added method, example, figure |
| 11 | Factorials and binomial coefficients | covered | covered + 2 figures |
| 12 | Finite binomial expansions and signs | covered | covered + sign example |

## Figures added (7, all original)
fig-se-pascal, binomial-row, ap, gp-sums, gp-ratio, convergence-param, linked.
Checks: 182/182 (terms and sums at hand-worked positions, curves on their equations, convergence band over -1/2..1/2).

## Question patterns mapped to workflows
- Find a, d from two conditions; first term/sum beyond a threshold: ap figure.
- Sum to infinity and the range of x: gp-ratio and convergence-param figures. Linked AP/GP: linked figure.

## Discrepancies with the site
None found. New numbers checked by hand: S_n = 22n - 2n^2 (S_5 = S_6 = 60, S_11 = 0); d = 3a for u1, u2, u6 in GP.

## Changed files
Pure-Mathematics-1/06-Series.md, html/pure-math-1.html, scripts/check_figures.py (exp kind),
scripts/figures_series.py, scripts/expect_series.py, reports/series-figures.png.
