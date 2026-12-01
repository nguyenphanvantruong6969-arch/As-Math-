# Breakdown loop progress

One row per round of `prompts/breakdown-loop.md`, top to bottom. Status: todo / done / blocked (with reason).
"Hits" = paragraphs flagged by `scripts/scan_dense.py` at the start of the round (before for M4, the pilot).

| # | Note | Page | Expect file | Hits | Status | Broken down | Kept | Checks |
|---|---|---|---|---|---|---|---|---|
| M4 | Mechanics-Paper-4/04-Friction.md | mech | expect_friction.py | 9 | done (pilot) | 5 | 4 | 117/117 |
| M1 | Mechanics-Paper-4/01-Velocity-and-Acceleration.md | mech | expect_kinematics.py | 23 | done | 8 | 15 | 176/176 |
| M2 | Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md | mech | expect_force.py | 13 | done | 6 | 7 | 123/123 |
| M3 | Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md | mech | expect_forces2d.py | 14 | done | 4 | 10 | 85/85 |
| M5 | Mechanics-Paper-4/05-Connected-Particles.md | mech | expect_connected.py | 17 | done | 7 | 10 | 88/88 |
| M6 | Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md | mech | expect_calcmotion.py | 10 | done | 4 | 6 | 173/173 |
| M7 | Mechanics-Paper-4/07-Momentum.md | mech | expect_momentum.py | 17 | done | 7 | 10 | 106/106 |
| M8 | Mechanics-Paper-4/08-Work-and-Energy.md | mech | expect_energy.py | 11 | done | 7 | 4 | 92/92 |
| M9 | Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md | mech | expect_power.py | 13 | done | 3 | 10 | 94/94 |
| P1.0 | Pure-Mathematics-1/00-Exam-Technique.md | pure | (none) | 1 | done | 0 | 1 | n/a |
| P1.1 | Pure-Mathematics-1/01-Quadratics.md | pure | expect_quadratics.py | 14 | done | 10 | 4 | 254/254 |
| P1.2 | Pure-Mathematics-1/02-Functions.md | pure | expect_functions.py | 18 | done | 14 | 4 | 229/229 |
| P1.3 | Pure-Mathematics-1/03-Coordinate-Geometry.md | pure | expect_coordgeom.py | 14 | done | 9 | 5 | 183/183 |
| P1.4 | Pure-Mathematics-1/04-Circular-Measure.md | pure | expect_circular.py | 16 | done | 9 | 7 | 207/207 |
| P1.5 | Pure-Mathematics-1/05-Trigonometry.md | pure | expect_trig.py | 16 | done | 12 | 4 | 234/234 |
| P1.6 | Pure-Mathematics-1/06-Series.md | pure | expect_series.py | 10 | done | 6 | 4 | 182/182 |
| P1.7 | Pure-Mathematics-1/07-Differentiation.md | pure | expect_diff.py | 20 | done | 8 | 12 | 190/190 |
| P1.8 | Pure-Mathematics-1/08-Integration.md | pure | expect_integ.py | 13 | done | 7 | 6 | 170/170 |
