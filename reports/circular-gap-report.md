# P1.4 Circular Measure: gap report (site: circular-measure)

## Coverage of the site's 7 sub-topics
| # | Sub-topic | Before | Now |
|---|---|---|---|
| 1 | Radians and angular measure | covered | covered + figure |
| 2 | Arc length, sector area and angle choice | covered | covered + figure |
| 3 | Chords, triangles and circular segments | covered | covered + 2 figures (chord halving, segment) |
| 4 | Annular sectors: boundaries and shaded areas | partly | added method, example, figure |
| 5 | A triangle with an internal arc | partly | added method, example, figure |
| 6 | A region bounded by two arcs | missing | added method, example, figure |
| 7 | Inverse circular measure and reconstruction | partly | added elimination method, example, figure |

## Figures added (8, all original, drawn from their equations)
fig-cm-radian, sector, segment, chord-triangle, annular, triangle-arc, two-arcs, reconstruct.
Checks: 150/150 (arcs on their circles, marked points at hand-worked positions, shaded regions over the expected x-intervals).

## Question patterns mapped to workflows
- Sector arc/area/perimeter: sector figure. Segment area and perimeter: segment and chord-triangle figures.
- Shaded region = piece - piece: annular and triangle-arc figures. Find r and theta from two facts: reconstruct figure.

## Discrepancies with the site
None found. New numbers checked by hand: annular 28pi/3 and 14pi/3 + 8; triangle-arc 16 sqrt 3 - 25 pi/6; lens 25(2a - sin 2a), a = arccos 3/5.

## Changed files
Pure-Mathematics-1/04-Circular-Measure.md, html/pure-math-1.html, scripts/svg_graphs.py (arc, arc_pts, region),
scripts/figures_circular.py, scripts/expect_circular.py, reports/circular-figures.png.
