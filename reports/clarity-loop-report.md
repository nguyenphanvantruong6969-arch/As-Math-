# Clarity loop: where students could get stuck

A review of both HTML study pages (`html/pure-math-1.html`, `html/mechanics-paper-4.html`), looking for places a student could get confused. Each pass finds one kind of problem, fixes it in the Markdown notes, rebuilds the pages and checks again.

## Baseline (before any change)
- Rendering: 6,888 + 5,247 maths formulas, 0 MathJax errors, 0 raw LaTeX left in the text, 0 broken internal links.
- Vague wording ("clearly", "obviously"): 12 uses, all harmless. No change.
- Abbreviations (SUVAT, KE, GPE, AP, GP, CAST, s.f., d.p.): all defined where they first appear. No change.

## Pass 1: practice questions that repeated a worked example
5 practice questions were the same as a worked example, and their answer only said "identical working to Example N". The student got no new practice, and the answer was no help when checking work.

| Note | Question | Fix |
|---|---|---|
| 1.3 Coordinate geometry | Q8 (tangent to a circle) | new circle $x^2+y^2-6x+4y-12=0$ at $(6,2)$; full worked answer |
| 1.7 Differentiation | Q4 (tangent and normal) | new curve $y=x^2-4x+1$ at $x=3$; full worked answer |
| 1.8 Integration | Q6 (area split by sign) | new curve $y=x^3-4x$ on $[-2,2]$; full worked answer |
| 1.8 Integration | Q8 (volume of revolution) | new curve $y=2\sqrt x$ on $[1,4]$; full worked answer |
| 1.8 Integration | Q9 (outer minus inner volume) | new region between $y=x^2+2$ and $y=6$; full worked answer |

All new answers were checked with SymPy: area of triangle $169/6$; area $8$; volumes $30\pi$ and $1408\pi/15$.

## Pass 2: Mechanics sample solutions that skipped steps that earn marks
Of the 128 sample-question solutions, 21 were very short. Most were fine when read with their workflow. 6 skipped a step that earns marks, so they were expanded:
- Ch. 3 Q8: why "heaviest block" means acceleration is zero.
- Ch. 4 Q2: where the two limits $22.6$ and $104.2$ come from.
- Ch. 5 Q3: the whole-system equation, then the crate on its own.
- Ch. 6 Q5 (6 marks): the integration constants ($c=0$ from rest, and $s=0$ at the start).
- Ch. 9 Q3 and Q5 (6 marks each): each work–energy term worked out separately (KE, driving work, resistance work, GPE).

## Pass 3: questions that rely on a diagram not shown on the page
25 questions say "the diagram shows…" without a diagram. Most of them give enough detail in the text. 6 cannot be answered without the diagram, so each now has a "Diagram in words" line, taken from its own worked solution:
- 1.5 Trigonometry R1 (where the graph has its maximum, minimum and starting point).
- 1.4 Circular measure R1, R3, R5 (which region is shaded).
- 1.7 Differentiation S8 (the shape of the L-shaped garden) and S10 (where the quarter-circle sits on the plate).

## Checks after the passes
- Both pages rebuilt: 22 + 26 workflow diagrams drawn, 0 failed. Rebuilding from the original notes reproduces the committed page exactly, so the only changes are the ones above.
- Rendering: 0 MathJax errors, 0 raw LaTeX, 0 broken links.
- Figure checks on the 7 changed notes: all passed (1,105 checks).

## Pass 4: drawn figures for the 6 diagram questions
Each of the 6 questions now has an original drawn figure under it, built from the question text and its worked solution (never copied from the paper):
`fig-cm-rev-r1`, `fig-cm-rev-r3`, `fig-cm-rev-r5` (1.4), `fig-tr-rev-r1` (1.5), `fig-di-rev-s8`, `fig-di-rev-s10` (1.7).
They are added to `scripts/figures_circular.py`, `figures_trig.py` and `figures_diff.py`, with hand-worked values in the matching `expect_*.py`.
Checks: Circular Measure 207/207, Trigonometry 234/234, Differentiation 190/190. One fix was needed along the way: the R1 arc's centre is now at the origin, so the stored circle equation is exact rather than rounded.
The "Diagram in words" lines stay, because GitHub's Markdown view does not show inline SVG.

## Next pass (not done yet)
- Read the worked examples for missing reasons (this needs a careful human read, not a pattern search).

## Worked-example rounds
One line per chapter, written by the loop in `prompts/clarity-loop.md` (tracker: `reports/clarity-progress.md`).

- P1.8 Integration: 10 fixes (term-by-term rule, reverse chain rule divisor shown, why integrals are improper, sign test values, top-minus-bottom check, disc radius explained for x- and y-axis volumes, expansion shown, limit X for an undefined end). 0 errors; all 15 examples checked with SymPy.
- P1.7 Differentiation: 10 fixes (power-rule sign, chain rule stated, why the normal gradient is -1/4, why "between the roots", meaning of the second-derivative sign, rates linked by the chain rule, clearing fractions, box domain 0 < x < 10, cylinder surface area explained, sign of dx/dt). 0 errors; all 11 examples checked.
- P1.1 Quadratics: 7 fixes (completing-the-square steps shown, why the discriminant gives -8 < m < 8, a/b/c named before the formula, why 2^(2x) = u^2, clearing fractions, a check that two intersection points exist before using sum of roots). 0 errors; all 9 examples checked.
- P1.2 Functions: 5 fixes (why x^2 + 1 >= 1, the letter swap at the end of finding an inverse, why f(2x) is a stretch by 1/2, the missing rearrangement step, why the piecewise f is one-one). 0 errors; all 10 examples checked.
- P1.3 Coordinate geometry: 7 fixes (distance/midpoint/gradient formulas named, completing the square shown, why the semicircle method works, why perpendicular bisectors meet at the centre, discriminant shown, why a tangent means a zero discriminant, expansion shown). 0 errors; all 8 examples checked.
- P1.4 Circular measure: 5 fixes (where the conversion factors come from, theta must be in radians, why the chord formula works plus radian mode, keep unrounded values, segment perimeter given to 3 s.f. as 18.8 instead of 18.82). 0 errors; all 8 examples checked.
- P1.5 Trigonometry: 5 fixes (why the second cos solution is 360 - theta, why the second sin solution is pi - u, radian answers given to 3 s.f., degree answers to 1 d.p. as 70.5 and 289.5, why convert to a single ratio). 0 errors; all 8 examples checked.
- P1.6 Series: 6 fixes (cube the whole of 3x, AP formulas named, why 2x = 5 + 17, GP formulas named, why x^2 = 36 and both signs work, binomial coefficients shown). 0 errors; all 10 examples checked.
- M1 Velocity and acceleration: 5 fixes (how to pick the SUVAT equation, deceleration as negative a, velocity = gradient of the s-t graph, distance = area under the v-t graph, why split at v = 0). 0 errors; all 10 examples checked.
- M2 Force and motion in one dimension: 5 fixes (W = mg with units, F = ma named, the lift equation with a negative a written out, down as positive for falling, resultant force before dividing). 0 errors; all 7 examples checked.
- M3 Forces in two dimensions: 6 fixes (cos for adjacent and sin for opposite, component sums shown, why resolve both ways in equilibrium, resolving along and across a plane, why mass cancels on a smooth slope, directions stated). 1 error corrected: Example 9 acceleration was 0.75 from early rounding; correct 3 s.f. value is 0.746 m s^-2.
- M4 Friction: 6 fixes (why the pull reduces R, why compare F with muR, weight from mass, where mu = tan(theta) comes from, why both forces act down the slope when moving up, why compare tan(theta) with mu). 0 errors; all 9 examples checked.
- M5 Connected particles: 5 fixes (why a and T are shared, smooth table has only T, why tension cancels for the whole system, use the exact a, directions per particle). 1 error corrected: Example 8 acceleration was 0.874; correct 3 s.f. value is 0.873 m s^-2.
- M6 General motion in a straight line: 5 fixes (differentiate down / integrate up the s-v-a chain, "at rest" means v = 0, constants from the starting values, maximum velocity where a = 0, why split at the turning time, reverse chain rule divisor). 0 errors; all 8 examples checked.
- M7 Momentum: 4 fixes (p = mv as a vector with units, why momentum is conserved in a collision, same-direction velocities both positive, no sign change when a ball continues forward). 0 errors; all 7 examples checked.
- M8 Work and energy: 4 fixes (why W = Fd cos(theta), answer given as 115 J to 3 s.f., GPE and KE change formulas named, vertical drop for GPE, the energy balance with resistance stated). 0 errors; all 8 examples checked.
- M9 Work-energy principle and power: 4 fixes (power as rate of work with units, P = Fv with kW converted, work-energy principle stated, force directions on the hill). 0 errors; all 8 examples checked.

**Worked-example loop finished:** all 17 chapters done, 99 fixes in total, 2 rounding errors corrected (M3 Example 9 and M5 Example 8). Both pages re-render with 0 MathJax errors, 0 raw LaTeX and 0 broken links.

## Rounding rounds
One line per chapter, written by the loop in `prompts/rounding-loop.md` (tracker: `reports/rounding-progress.md`).

- M3 Forces in two dimensions: 42 values checked (8 practice answers, 13 sample questions). 0 errors. 1 tidy: A3 intermediate 0.8394 → 0.8391 and 1.3054 (final tensions unchanged).
- M4 Friction: 40 values checked (8 practice answers, 10 sample questions). 0 errors. 1 tidy: A3 intermediate 16.92 → 16.91 (final 3.65 unchanged).
- M5 Connected particles: 24 values checked (8 practice answers, 5 sample questions). 0 errors. 2 tidies: A5 and A6 now multiply by the exact fraction instead of a rounded a; A6 bar force 993.2 → 993 N (3 s.f.).
- M2 Force and motion in one dimension: 16 values checked (10 sample questions; the practice key has only exact answers). 0 errors, 0 tidies.
- M8 Work and energy: 14 values checked (4 practice answers, 5 sample questions). 0 errors, 0 tidies.
- P1.4 Circular measure: 13 values checked. 1 error: A5 segment area 8.45 → 8.46 cm² (early rounding of the triangle area). 3 tidies: A6 19.31 → 19.3 cm, A8 28.16 → 28.2 cm² (3 s.f.), A9 now tests theta = 1.475 to justify 1.48 to 2 d.p.
- P1.5 Trigonometry: 12 values checked. 0 errors. 3 tidies to the standard accuracy: A8 71.57°/251.57° → 71.6°/251.6°; R2 1.949 → 1.95; R5 39.35°/129.35° → 39.3°/129.3°, with a note on the double-rounding trap (39.345 must not become 39.4).
- M9 Work-energy principle and power: 11 values checked (4 practice answers, 5 sample questions). 0 errors, 0 tidies.
- P1.1 Quadratics: 7 values checked (A9, the hidden tan quadratic). 0 errors, 0 tidies.
- M1 Velocity and acceleration: 6 values checked (5 sample questions, including the lion-and-zebra gap minimum 3.7 m at t = 7.8 s). 0 errors, 0 tidies.
- M6 General motion in a straight line: 6 values checked (5 sample questions). 0 errors. 1 tidy: sample Q2 total distance 110.9 → 111 m (3 s.f.).
- P1.8 Integration: 5 values checked (A8, A9, a constant of integration, R15 angle 46.3°). 0 errors, 0 tidies.
- P1.7 Differentiation: 4 values checked (R8, S1, S2, S-track maximum area). 0 errors. 1 tidy: maximum area 12732 → 12 700 m² (3 s.f.).
- M7 Momentum: 3 values checked (two sample questions). 0 errors, 0 tidies.
- P1.3 Coordinate geometry: 1 value checked (A8 area 169/6). 0 errors, 0 tidies.

**Rounding loop finished:** 15 chapters checked (Functions and Series have no decimal answers), 204 values recomputed at full precision. 1 error corrected (P1.4 A5: 8.45 → 8.46 cm²) and 12 tidies (early-rounded intermediates, answers given to too many figures, and the R5 double-rounding trap). Both pages: 0 MathJax errors, 0 raw LaTeX, 0 broken links.

## Wording rounds
One line per note, written by the loop in `prompts/wording-loop.md` (tracker: `reports/wording-progress.md`; scanner: `scripts/scan_wording.py`).

- P1.2 Functions: 25 sentences reworded (27 edits), scanner 37 → 11. Example: "a strictly monotonic function can never repeat an output" → "a function that only goes down (or only goes up) can never repeat an output". Long sentences split; e.g./i.e./vice versa replaced with plain words; the x-direction golden rule restated with both directions spelled out.
- P1.7 Differentiation: 24 sentences reworded, scanner 33 → 11 (the rest are quoted syllabus objectives and exam questions, left word for word). Example: "a degenerate box" → "so there would be no box at all"; the curve-sketching sentence became a 3-step list.
- P1.3 Coordinate geometry: 10 sentences reworded, scanner 18 → 8 (the rest are syllabus and exam wording). Example: "only inverting (or only negating) the gradient" → "only turning it upside down, or only changing its sign: you must do both". Also fixed a wrong cross-reference (Example 6 → Example 4) and removed an irrelevant reason (BA = BC) from the R4 "bonus insight".
- P1.6 Series: 11 sentences reworded, scanner 17 → 7 (the rest are syllabus/exam wording and short "Why it matters" lines). Example: "a step up in abstraction" → "harder to see, but it simplifies to a simple linear equation in n".
- P1.5 Trigonometry: 14 sentences reworded, scanner 17 → 4. Example: the confusing self-check note ("holds by construction, even starting from a wrong principal value") → "It cannot catch a wrong principal value, because the second solution is built from the first."
- P1.8 Integration: 11 sentences reworded, scanner 16 → 7 (the rest are syllabus/exam text and the sources note). Example: the 68-word "show two areas are equal" tip → four short sentences ending "So you need only one integration and one subtraction".
- P1.4 Circular measure: 12 sentences reworded, scanner 15 → 2. Example: "a triangle with a bite taken out" → "a triangle with a sector cut out"; the 58-word sector-plus-right-triangle sentence split into five short ones.
- P1.1 Quadratics: 9 sentences reworded, scanner 12 → 3. Example: the garbled "If the discriminant of (expression) = 0 is ≤ 0" → "If the discriminant is ≤ 0"; the completing-the-square rule now explains why you subtract ("squaring adds an extra number, so subtract it again").
- M5 Connected particles: 4 sentences reworded, scanner 11 → 9. Most flags were "respectively" in quoted exam questions, kept on purpose (students must read exam wording). Practice Q1 and Q2 now say "light inextensible string", which is what makes both particles share one acceleration.
- M9 Work-energy principle and power: 5 sentences reworded, scanner 7 → 4 (the rest are the coursebook checklist, quoted word for word). Practice Q5 and worked Example 5 now say "on a level road": both solutions assume no height change, but the questions did not say so.
- M7 Momentum: 4 sentences reworded, scanner 7 → 3 (the rest are syllabus and exam wording). Example: "−0.05 N s downward (i.e. 0.05 upward)" → "momentum 0.05 N s upward (taking down as positive, this is −0.05 N s)".
- M8 Work and energy: 3 sentences reworded, scanner 5 → 2. Example: "forgetting the KE at the start is not zero here" (a confusing double negative) → "Unlike Examples 7–8, the particle starts moving, so its starting KE is not zero."
- M3 Forces in two dimensions: 3 sentences reworded, scanner 5 → 3 (the rest are exam questions). Practice Q3 now names the tensions ("T1 in the string at 40°, T2 in the string at 50°") to match its answer key, instead of "find the tension in each".
- M1 Velocity and acceleration: 2 sentences reworded, scanner 5 → 2 (the rest are exam questions). Example: the lion-and-zebra data check split into five short sentences ("Its lowest point is at t = 7, which is before t = 8. …").
- M2 Force and motion in one dimension: 3 sentences reworded, scanner 4 → 2. Practice Q1 was hard to parse ("State the Newton's third law pair to the force exerted by the table on the floor") → "The table pushes down on the floor. State the force that forms a Newton's third law pair with this force."
- P1.0 Exam technique: 1 sentence reworded, scanner 3 → 2 (the rest are false alarms). "Exact means no decimals, as above" → "Exact means no decimals: give fractions, surds or multiples of π".
- M4 Friction: 2 sentences reworded, scanner 3 → 2. Practice Q3 now says the block "is moving in the direction of the pull" (the direction decides which way friction acts), and "a 18 N force" → "an 18 N force".
- M6 General motion in a straight line: 3 sentences reworded, scanner 2 → 1. Practice Q2 now says the particle "starts at O", and Q5 asks for the displacement and distance "after 8 s" / "in the 8 s".

**Wording loop finished:** 18 notes, 217 sentences flagged, 146 reworded (including practice-question fixes the scanner did not flag), 83 kept on purpose (syllabus objectives, exam questions and coursebook checklists quoted word for word, plus false alarms). Scanner total 217 → 83. Accuracy fixes found along the way: a wrong cross-reference (P1.3), an irrelevant reason in the R4 note (P1.3), and missing assumptions in practice questions (level road in M9; inextensible string in M5; direction of motion in M4; starting point and time span in M6; named tensions in M3). Both pages: 0 MathJax errors, 0 raw LaTeX, 0 broken links.
