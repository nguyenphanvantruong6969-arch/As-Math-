# P1.8 Integration: gap report (site: integration-and-applications)

## Coverage of the site's 13 sub-topics
| # | Sub-topic | Before | Now |
|---|---|---|---|
| 1 | Integration as reverse differentiation | covered | covered + figure (family of curves) |
| 2 | Constants of integration and curve conditions | covered | covered |
| 3 | Integrating linear expressions to powers | covered | covered |
| 4 | Sums, differences and rewritten integrands | covered | covered |
| 5 | Definite integrals and upper minus lower | covered | covered |
| 6 | Geometric area and signed integrals | covered | covered + figure (split at the intercept) |
| 7 | Area between a curve and a line | covered | covered + figure |
| 8 | Area between two curves and changing order | partly | added crossing example + figure |
| 9 | Unknown bounds and inverse area | missing | added two worked examples + figure |
| 10 | Simple improper integrals | covered | covered + figure (1/x^2 against 1/x) |
| 11 | Volumes about the x-axis: disks | covered | covered + figure |
| 12 | Volumes about the x-axis: washers | covered | covered + figure |
| 13 | Volumes about the y-axis | covered | covered + figure |

## Figures added (9, all original, drawn from their equations)
fig-in-reverse, improper, signed, line-curve, cross, unknown, disk, washer, yaxis.
Checks: 170/170 (curves on their equations, marked points at hand-worked positions, shaded regions over the expected x-intervals).

## Question patterns mapped to workflows
- Area between graphs / crossing graphs: line-curve and cross figures. Inverse area (find k): unknown figure.
- Volumes: disk, washer and y-axis figures.

## Discrepancies with the site
None found. New numbers checked by hand: area between y = x^2 and y = x + 2 is 9/2; y = x^3, y = x enclose 1/2; k^2 + k = 12 gives k = 3; region between y = kx and y = x^2 has area k^3/6 (k = 6 for area 36); washer volume 64 pi/15; y-axis volume 8 pi.

## Changed files
Pure-Mathematics-1/08-Integration.md, html/pure-math-1.html, scripts/check_figures.py (pow kind),
scripts/figures_integ.py, scripts/expect_integ.py, reports/integ-figures.png.
