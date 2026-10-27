# Quadratics (9709 Pure Mathematics 1, topic 1.1): graphs and gap report

Pilot run for adding original SVG graphs to the 9709 notes. Source note: [`Pure-Mathematics-1/01-Quadratics.md`](../Pure-Mathematics-1/01-Quadratics.md). Reference site used for structure only: <https://revision.examplicity.org/mathematics/9709/quadratics> (fetched once, raw HTML kept outside the repo).

**Copyright rule followed.** From the site I used only its sub-topic structure, what each diagram is meant to show, the question patterns it names and its facts and formulas (to cross-check ours). No wording, SVG markup, paths or coordinates were copied. Every graph below is drawn from its own equation, with different numbers from the site's running example, and every new sentence is original.

## 1. Result in one paragraph

The note now has **11 original graphs** (one per sub-topic, plus one beside each of the four workflows), new concept text for every gap, a new **Step 10** and **Workflow D** (building a quadratic from given facts) that did not exist, two new practice questions (Q16, Q17) with answers, one new worked example (Example 9) and a link to the site guide under Further reading. Checks: 254 of 254 figure checks pass, 75 of 75 fact checks pass, the build draws 22 workflows (21 before, plus D) with 0 failures, and every figure was inspected in a screenshot of the built page.

## 2. Sub-topic coverage table

The site splits Quadratics into 12 sub-topics. "Before" is how well our note covered it before this run.

| # | Site sub-topic (anchor) | Before | Where in our note | What was added |
|---|---|---|---|---|
| 1 | Quadratic equations and factorisation (`#quadratic-equations-and-factorisation`) | Fully | Step 1, Example 4 | Rule "never divide both sides by x" (it loses the root x = 0). Graph: Workflow A method map (roots) |
| 2 | Completing the square (`#completing-the-square`) | Fully | Step 2, Examples 1–2 | Greatest-value example (a < 0); "solving from the square" with the ± kept. Graph: vertex moves from the parent curve |
| 3 | The quadratic formula (`#the-quadratic-formula`) | Fully | Step 3 | "Exact first, rounded last"; the formula read as "axis ± distance". Graph: roots symmetric about the axis |
| 4 | Linear and quadratic simultaneous equations (`#linear-and-quadratic-simultaneous-equations`) | Fully | Step 7, Example 5, Q7 | Reading the same picture as an inequality (line above curve). Graph: line and parabola with shaded gap |
| 5 | Equations quadratic in fractional powers (`#equations-quadratic-in-fractional-powers`) | **Partly**: only √x | Step 8, Examples 6–7 | Table rows for cube roots and x^(2/3); note that a real cube root can be negative; **Example 9**. Graph: domain filter |
| 6 | Reciprocal and even-power substitutions (`#reciprocal-and-even-power-substitutions`) | **Partly**: x⁴ and x² yes, clearing a reciprocal only in R3's key | Step 8, R3 | Rows for 3x² − 5 = 2/x² and x⁸ − 17x⁴ + 16 = 0; the restriction x ≠ 0 survives the substitution (u > 0). Graph: shared with 5 |
| 7 | Quadratic graphs and extrema (`#quadratic-graphs-and-extrema`) | Fully | Steps 0, 2, 5; quick reference | "True for every real x" paragraph (Step 6) and quick-reference row. Graph: sketch with every feature labelled |
| 8 | Quadratic inequalities and sign intervals (`#quadratic-inequalities-and-sign-intervals`) | Fully for sign charts; **line above curve not covered** | Step 6, Workflow C, Example 4, Q6, Q13 | Line-above-curve inequality (Step 7). Graphs: a > 0 versus a < 0; strict versus non-strict boundaries |
| 9 | Discriminants and real-root counts (`#discriminants-and-real-root-counts`) | Fully for the three cases; "at least one" and q(x) = k only in passing | Step 4, Step 9, examiner-reports bullets | Wording-to-sign table; the horizontal line y = k case; contact point from x = −B/2A. Graph: three cases |
| 10 | Parameters inside the quadratic coefficients (`#parameters-inside-the-quadratic-coefficients`) | **Partly**: R4, R5 and one examiner bullet, no teaching step | Step 4 (R4, R5) | Step 4 sub-section with brackets rule, k ≠ 0 rule and a worked mini example. No separate graph (the Step 4 and Workflow B graphs show what Δ means) |
| 11 | Line and parabola contact conditions (`#line-and-parabola-contact-conditions`) | Fully | Step 9, Workflow B, R6, R7, R10, R11 | Explicit contact-point recipe. Graph beside Workflow B: secant, tangent, miss |
| 12 | Quadratics reconstructed from conditions (`#quadratics-reconstructed-from-conditions`) | **Not at all** | — | **New Step 10, new Workflow D**, Q16, Q17. Graph: one vertex, three steepnesses, one fits the point |

## 3. Diagram inventory

### Theirs (described in my own words; nothing reproduced)

| Sub-topic | What the diagram shows |
|---|---|
| 1–2 factorisation, completing the square | One upward parabola with its two x-crossings and its lowest point marked; the second version adds the y-axis crossing and the vertical symmetry line |
| 3 formula | The same parabola cut by a horizontal line, with the two meeting points marked |
| 4 simultaneous | The parabola and a sloping line crossing at two marked points |
| 5–6 substitutions | No coordinate graph: a strip of three small panels pairing each substitution with the sign its temporary variable may take |
| 7 extrema | The parabola and its upside-down copy, with the highest point of the copy marked |
| 8 inequalities | A plus-minus-plus sign pattern along a parabola; number lines with the solution stretches; the line-above-curve region |
| 9 discriminant | Three small panels, each a horizontal line at a different height against one parabola (two crossings, a touch, a miss) |
| 10 parameters | A number line with two endpoints and the allowed stretches, zero excluded |
| 11 contact | The parabola with three parallel lines: cutting, touching, missing |
| 12 reconstruct | A parabola with its vertex and one given point marked; a raised copy meeting a line at one point with the vertical gap bracketed |

### Ours (added; all inline SVG in the note; the screenshot of each is in [`quadratics-screenshots/`](quadratics-screenshots/))

| Figure id | Placed | Equation(s) | What it shows |
|---|---|---|---|
| `fig-quad-complete-square` | Step 2 | y = 2x² − 12x + 7 = 2(x − 3)² − 11, parent y = 2x² | The completed square as a shift of the parent curve: vertex (3, −11), axis x = 3, least value, y-intercept, roots |
| `fig-quad-formula` | Step 3 | y = x² − 6x + 7 | Roots at 3 ± √2: the axis −b/2a plus and minus √Δ/2a, drawn as two equal dimension lines |
| `fig-quad-discriminant` | Step 4 | y = x² − 4x + c, c = 1, 4, 7 | Δ > 0, = 0, < 0 as crossing, touching, floating above the x-axis (3 panels) |
| `fig-quad-sketch` | Step 5 | y = x² − 2x − 3 | Every sketch ingredient labelled with the step that produces it, plus the mirror point |
| `fig-quad-inequality-shape` | Step 6 | y = x² − x − 12 and its reflection | Same roots, opposite shapes: "> 0" is outside the roots when a > 0 and between them when a < 0 (2 panels, answer stretch on the axis) |
| `fig-quad-simultaneous` | Step 7 | y = x² − 1, y = x + 1 | Intersections (−1, 0) and (2, 3); shaded gap where the line is above the curve |
| `fig-quad-hidden` | Step 8 | 6u² + u − 1 and x⁴ − 5x² + 4 | Left: the u-quadratic with the impossible zone u < 0 shaded and its root u = −1/2 crossed out. Right: the quartic's four crossings (2 panels) |
| `fig-quad-method-map` | beside Workflow A | y = x² − 6x + 5, line y = −2 | One curve, four numbered questions (roots, vertex, line meets curve, region below the axis), each keyed to its method in the caption |
| `fig-quad-line-vs-curve` | beside Workflow B | y = x² with y = 2x + k, k = 1, −1, −3 | Secant, tangent, miss, each with its quadratic and Δ (3 panels) |
| `fig-quad-strict` | beside Workflow C | y = x² − 5x + 6 | "> 0" with open circles versus "≤ 0" with filled circles (2 panels) |
| `fig-quad-reconstruct` | beside Workflow D | y = a(x − 2)² − 5, a = 1, 2, 3 | The vertex fixes the position, one more point fixes the steepness |

The count is 11 rather than the planned 4–8 because the brief also asks for one graph per sub-topic and one beside each workflow. Several figures serve two jobs (see column "Placed").

## 4. Exam question patterns mapped to workflows

The site tags each page with "Practise with …" past-paper references and a handful of named patterns. I did not copy or reproduce any question; the patterns are listed as ideas only. I could not check the paper labels themselves against Cambridge's site, so they are recorded as the site's claims.

| Pattern the site names | Our route |
|---|---|
| Solve a quadratic by factorising, a ≠ 1, or by formula; do not divide by x | Workflow A → Steps 1–3 |
| Complete the square and solve q(x) = k from it | Workflow A → Step 2 |
| Round only at the end | Step 3 (new line) |
| Line and curve, including a conic with y² | Workflow B → Step 7, Example 5 |
| Fractional-power, cube-root, reciprocal and fourth-power substitutions | Workflow A (hidden-quadratic branch) → Step 8, Examples 6, 7, 9 |
| "Positive for every x" (all-input condition) | **Workflow A, new branch** → Step 6 |
| Quadratic inequality, including line above curve | Workflow C (+ Step 7 paragraph for line above curve) |
| Number of solutions of q(x) = k; "at least one" includes the repeated root | Workflow B → Step 4 wording table, Step 9 |
| Parameter in several coefficients (Δ condition is itself quadratic) | Step 4 sub-section, then Workflow C |
| Tangent line and the contact point | Workflow B → Step 9 |
| Build a quadratic from vertex and a point, or from a tangent condition | **New Workflow D** → Step 10 (no existing workflow fitted) |

## 5. Formula discrepancies and how each was resolved

**Method.** [`scripts/verify_quadratics_facts.py`](../scripts/verify_quadratics_facts.py) recomputes independently (a) 22 formulas and worked values the site states, (b) 21 facts we added and (c) 32 worked examples and answers already in our note. All 75 pass ([output](quadratics-facts-check.txt)).

**Result: no formula or numerical fact in our note disagrees with the site, and none of the site's disagrees with ours.** Where they differ it is in emphasis or completeness only:

| # | Difference | Which is right | Resolution |
|---|---|---|---|
| 1 | For u = x² when x ≠ 0, the site requires u > 0 (strict). We said "reject negative u". | Both are correct; the site's is sharper. With a denominator, u = 0 would also be inadmissible. | Added the strict rule and the example 3x² − 5 = 2/x² to Step 8 |
| 2 | The site warns that dividing by x loses the root x = 0. We did not mention it. | The site is right (x(x − 5) = 0 has roots 0 and 5). | Added to Step 1 |
| 3 | For "at least one real root" the site stresses that the repeated-root boundary is included (Δ ≥ 0). We had it only in examiner-report bullets. | Both agree; ours was easy to miss. | Wording-to-sign table in Step 4 |
| 4 | The site's "one distinct repeated root" versus our "one repeated real root". | Same meaning. | Left as is |
| 5 | Our quick-reference row says "one intersection means tangent". | True for a non-vertical line against a parabola (the substituted equation is always a quadratic), which is all the syllabus uses. A vertical line meets a parabola once without being a tangent. | Left as is (it is the textbook's own wording); noted here |

## 6. Accuracy checks on the graphs

Run with `python3 scripts/check_figures.py Pure-Mathematics-1/01-Quadratics.md scripts/expect_quadratics.py` ([full output, 254 lines](quadratics-figure-checks.txt)). The checker reads each figure back **from the Markdown as published**, not from the drawing script. For every curve it takes the drawn path, converts pixels back to data coordinates through the panel's `data-frame`, and tests every sampled point against the declared equation (perpendicular tolerance 0.25 px; worst result across all figures 0.07 px). Each marked point is compared with a value worked by hand in [`scripts/expect_quadratics.py`](../scripts/expect_quadratics.py) (roots from the formula or by factorising, vertices from the completed square, intersections by equating), and that hand value is itself tested against the equations. It also checks shaded and answer intervals, that nothing leaves its panel, and the Markdown rules (no blank line, no dollar sign, `viewBox`, `width="100%"`, `role="img"`, `aria-label`, no inline colours). A deliberately wrong coefficient pasted into a copy was caught, so the checker is not vacuous.

| Figure | Key points checked (hand value → drawn) | Result |
|---|---|---|
| complete-square | vertex (3, −11); y-intercept (0, 7); roots (12 ± √88)/4 = 0.6546, 5.3454; parent vertex (0, 0) | 21/21 pass, max offset 0.05 px |
| formula | roots 3 ± √2 = 1.5858, 4.4142; vertex (3, −2) | 15/15 pass |
| discriminant | c = 1: roots 2 ± √3, vertex (2, −3); c = 4: vertex (2, 0) on the axis; c = 7: vertex (2, 3) | 27/27 pass |
| sketch | roots (−1, 0), (3, 0); vertex (1, −4); y-intercept (0, −3); mirror (2, −3) | 19/19 pass |
| inequality-shape | roots −3 and 4 on both parabolas; shaded and answer intervals [−5, −3] ∪ [4, 6] and [−3, 4] | 25/25 pass |
| simultaneous | intersections (−1, 0), (2, 3) lie on both curves; shaded interval [−1, 2] | 18/18 pass |
| hidden | u-roots −1/2 and 1/3; forbidden strip u ∈ [−1, 0]; quartic roots −2, −1, 1, 2 | 26/26 pass |
| method-map | roots 1, 5; vertex (3, −4); meets y = −2 at 3 ± √2; shaded interval [1, 5] | 24/24 pass |
| line-vs-curve | k = 1: 1 ± √2 on both; k = −1: tangent (1, 1); k = −3: no points | 32/32 pass |
| strict | roots 2 and 3; intervals [0.5, 2] ∪ [3, 4.5] and [2, 3] | 25/25 pass |
| reconstruct | vertex (2, −5) on all three curves; (0, 3) and (4, 3) on a = 2 only | 21/21 pass |

## 7. Visual QA and build

* **Build:** `pip install -r scripts/requirements.txt && python3 scripts/convert_to_html.py && python3 scripts/assemble_html.py` runs clean. `flowchart.report()` says "22 drawn as HTML flows, 0 failed" for Pure Mathematics 1 (21 before; the extra one is Workflow D). The Mechanics page was rebuilt too, because both pages inline the shared CSS: its flows are unchanged (26 drawn, 0 failed) and its diff is only the new graph CSS.
* **Page check in headless Chromium at 1360 px:** all 11 figures present in `#topic-1-1`; 0 stray dollar signs; 0 MathJax errors; 0 un-drawn Mermaid blocks; no horizontal page overflow; 0 console errors.
* **Screenshots:** each figure was screenshotted from `html/pure-math-1.html` and inspected. Problems found and fixed during inspection: root labels sitting on the y-axis (formula figure moved to x² − 6x + 7), labels crossed by curves or axes (sketch, simultaneous, hidden, reconstruct), tick numbers hidden under the dashed axis (discriminant), a legend colliding with panel titles (line-vs-curve), tick numbers hidden under a label (complete-square). The final images are in [`quadratics-screenshots/`](quadratics-screenshots/).
* **Phone width (390 px):** the page does not overflow, but single graphs scroll sideways inside their box (minimum 430 px) and the three-panel graphs even more (minimum 620 px). Text stays legible rather than shrinking.

## 8. Files changed

| File | Change |
|---|---|
| `Pure-Mathematics-1/01-Quadratics.md` | 11 figures; new text for every gap; Step 10; Workflow D and new branches in Workflow A; Example 9; Q16, Q17 with A16, A17; Further reading link to the site guide; "About the graphs" note |
| `scripts/study_theme.css` | reusable graph classes (`.graph`, `.axis`, `.curve`, `.curve-2`, `.curve-3`, `.guide`, `.point`, `.point-open`, `.point-key`, `.point-ok`, `.shade`, `.shade-2`, `.solution`, `.label` family, `.tag`, `.dim`, `.cross`, `.graph-key`) |
| `scripts/svg_graphs.py` (new) | drawing toolkit: exact parabola paths, clipped polynomials, axes, shading, tags, legend, `splice()` |
| `scripts/figures_quadratics.py` (new) | the 11 figure definitions; `--apply NOTE` re-splices redrawn figures |
| `scripts/check_figures.py` (new) | generic checker: reads published figures back and tests them against an expectations file |
| `scripts/expect_quadratics.py` (new) | hand-worked expected values for the 11 figures |
| `scripts/verify_quadratics_facts.py` (new) | 75 numerical fact checks |
| `html/pure-math-1.html`, `html/mechanics-paper-4.html` | rebuilt |
| `README.md` | short "Graphs in the notes" section |
| `reports/quadratics-gap-report.md` (this file), `reports/quadratics-figure-checks.txt`, `reports/quadratics-facts-check.txt`, `reports/quadratics-screenshots/*.png` | report and evidence |

## 9. For the rollout to the other 16 topics

The pattern is fixed: copy `figures_quadratics.py` and `expect_quadratics.py` as `figures_<topic>.py` and `expect_<topic>.py`; draw with `svg_graphs.py`; paste each new figure once beside its text; run `--apply` after any later edit; run `check_figures.py` before committing. Mechanics diagrams (free-body, v–t, collisions) need arrows and non-axis layouts; `arrow()` and `text_px()` cover the basics, but expect to add helpers for force diagrams and shaded areas under v–t graphs.

## 10. Open points

* **GitHub's Markdown view strips inline SVG**, so the graphs appear on the built HTML pages but not when the `.md` is read on GitHub. The captions are inside the figure, so on GitHub the Markdown view shows no caption either.
* **Counts:** the note now has 11 graphs, above the "roughly 4–8" in the plan, to meet "one per sub-topic plus one beside each workflow".
* **Past-paper labels** on the site (for example "s26/13 Q1(a)") were not verified against Cambridge's papers and are not reproduced in the note.
* **Branch:** the brief names `claude/stoic-fermat-tlib5e`, but this session was assigned `claude/busy-bell-04l0zs` (see the delivery message for what was pushed where).
