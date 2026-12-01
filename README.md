# As-Math- — Cambridge 9709 Study Notes

Personal self-study notes for **Cambridge International AS & A Level Mathematics (9709)** — Pure Mathematics 1 and Mechanics (Paper 4). Written as Markdown theory files first, then built into two single-page HTML study references (see below).

## HTML study references

Both pages share one design: a warm cream page, serif body text, ink-ruled callout boxes (key idea, watch out, tip, formula), a chapter sidebar and MathJax maths. The pages stay cream with dark ink even when the device is in dark mode. Every "how do I solve this" workflow is drawn as an HTML step flow — numbered steps, decision points with their answers as branches — so no Mermaid library is needed.

| Page | Rebuild after editing |
|---|---|
| [`html/pure-math-1.html`](html/pure-math-1.html) — exam technique + all 8 Pure Mathematics 1 topics | `python3 scripts/convert_to_html.py && python3 scripts/assemble_html.py` |
| [`html/mechanics-paper-4.html`](html/mechanics-paper-4.html) — all 9 Mechanics chapters | `python3 scripts/convert_mechanics_html.py && python3 scripts/assemble_mechanics_html.py` |

Install the build dependencies once with `pip install -r scripts/requirements.txt`. The shared look lives in `scripts/study_theme.css`; the Set up / Work / Check step colours and the bar colour were checked with a colour-blind-safety validator against the cream page.

Pure Mathematics 1 topic files follow this template: syllabus objectives → a quick-reference cheat sheet → why it matters/how it connects to other topics → concept breakdown from the simplest step up → workflow diagrams for "how do I solve this problem type" → worked examples → tips & tricks → common examiner-reported mistakes → a sourced "From the examiner reports" section → a graded practice set with answer key → (where verified) additional citation-backed exam-style questions. Practice questions are original, written in the style of real past papers (never copied verbatim, since Cambridge Assessment holds copyright), each tagged with the real paper it's modeled on and a pointer to where to find that paper for authentic extra practice (CAIE School Support Hub, PapaCambridge, Physics & Maths Tutor, Save My Exams).

### Graphs in the notes

Topic files can carry original inline SVG graphs, written as `<figure class="graph">` blocks directly in the Markdown (they show on the built HTML pages; GitHub's Markdown view strips inline SVG). They are styled by class only (`.axis`, `.curve`, `.curve-2`, `.curve-3`, `.guide`, `.point`, `.shade` and friends in `scripts/study_theme.css`), so they follow the cream theme. Never copy another site's diagrams: draw each one from its own equation.

| Tool | What it does |
|---|---|
| `scripts/svg_graphs.py` | drawing toolkit: exact parabola paths, clipped curves, axes, shading, labels |
| `scripts/figures_quadratics.py` | the figure definitions for 1.1 Quadratics (copy it as the pattern for another topic); `--apply NOTE` re-splices redrawn figures into the note |
| `scripts/check_figures.py NOTE EXPECT` | reads the published figures back from the Markdown and checks every curve, point and shaded interval against hand-worked values in `scripts/expect_*.py` |
| `scripts/verify_quadratics_facts.py` | numerical cross-check of the formulas and worked values used in the Quadratics note |

Inline maths never shows a stacked fraction: `scripts/inline_fractions.py` rewrites every `\frac`/`\dfrac`/`\tfrac` in running text as a one-line slash fraction (for example $\mu W/(\cos\theta+\mu\sin\theta)$) when the pages are built, so paragraphs keep even line spacing. Display maths (`$$...$$`) keeps its stacked fractions.

Markdown pitfalls: no blank line inside a figure (CommonMark would end the HTML block) and no dollar sign in SVG text (the converter treats it as maths).

## Study order

### Pure Mathematics 1 (Paper 1)

| # | Topic | File | Status |
|---|-------|------|--------|
| P1 | Exam technique (format, mark types, accuracy rules, examiner advice) | [`Pure-Mathematics-1/00-Exam-Technique.md`](Pure-Mathematics-1/00-Exam-Technique.md) | ✅ |
| 1.1 | Quadratics | [`Pure-Mathematics-1/01-Quadratics.md`](Pure-Mathematics-1/01-Quadratics.md) | ✅ |
| 1.2 | Functions | [`Pure-Mathematics-1/02-Functions.md`](Pure-Mathematics-1/02-Functions.md) | ✅ |
| 1.3 | Coordinate geometry | [`Pure-Mathematics-1/03-Coordinate-Geometry.md`](Pure-Mathematics-1/03-Coordinate-Geometry.md) | ✅ |
| 1.4 | Circular measure | [`Pure-Mathematics-1/04-Circular-Measure.md`](Pure-Mathematics-1/04-Circular-Measure.md) | ✅ |
| 1.5 | Trigonometry | [`Pure-Mathematics-1/05-Trigonometry.md`](Pure-Mathematics-1/05-Trigonometry.md) | ✅ |
| 1.6 | Series | [`Pure-Mathematics-1/06-Series.md`](Pure-Mathematics-1/06-Series.md) | ✅ |
| 1.7 | Differentiation | [`Pure-Mathematics-1/07-Differentiation.md`](Pure-Mathematics-1/07-Differentiation.md) | ✅ |
| 1.8 | Integration | [`Pure-Mathematics-1/08-Integration.md`](Pure-Mathematics-1/08-Integration.md) | ✅ |

### Mechanics (Paper 4)

Organised by **chapter**, following the chapter breakdown of the *Cambridge International AS & A Level Mathematics: Mechanics* coursebook (a finer-grained split of the same Cambridge 9709 syllabus Section 4 objectives than a bare 4.1–4.5 listing) — each file still states exactly which syllabus sub-objective(s) it covers.

| Ch. | Topic | File | Status |
|---|-------|------|--------|
| 1 | Velocity and acceleration | [`Mechanics-Paper-4/01-Velocity-and-Acceleration.md`](Mechanics-Paper-4/01-Velocity-and-Acceleration.md) | ✅ |
| 2 | Force and motion in one dimension | [`Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md`](Mechanics-Paper-4/02-Force-and-Motion-in-One-Dimension.md) | ✅ |
| 3 | Forces in two dimensions | [`Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md`](Mechanics-Paper-4/03-Forces-in-Two-Dimensions.md) | ✅ |
| — | *Cross-topic review exercise 1* | *(covers Ch. 1–3 — drill using each chapter's own practice set for now)* | — |
| 4 | Friction | [`Mechanics-Paper-4/04-Friction.md`](Mechanics-Paper-4/04-Friction.md) | ✅ |
| 5 | Connected particles | [`Mechanics-Paper-4/05-Connected-Particles.md`](Mechanics-Paper-4/05-Connected-Particles.md) | ✅ |
| 6 | General motion in a straight line | [`Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md`](Mechanics-Paper-4/06-General-Motion-in-a-Straight-Line.md) | ✅ |
| — | *Cross-topic review exercise 2* | *(covers Ch. 4–6 — drill using each chapter's own practice set for now)* | — |
| 7 | Momentum | [`Mechanics-Paper-4/07-Momentum.md`](Mechanics-Paper-4/07-Momentum.md) | ✅ |
| 8 | Work and energy | [`Mechanics-Paper-4/08-Work-and-Energy.md`](Mechanics-Paper-4/08-Work-and-Energy.md) | ✅ |
| 9 | The work–energy principle and power | [`Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md`](Mechanics-Paper-4/09-The-Work-Energy-Principle-and-Power.md) | ✅ |
| — | *Cross-topic review exercise 3 / practice exam-style paper* | *(covers Ch. 7–9, then the whole coursebook — drill using each chapter's own practice set for now)* | — |

**How the 9 chapters map onto the 5 Cambridge 9709 syllabus sub-sections:**

| Syllabus section | Covered by chapter(s) |
|---|---|
| 4.1 Forces and equilibrium | Ch. 3 (Forces in two dimensions) + Ch. 4 (Friction) |
| 4.2 Kinematics of motion in a straight line | Ch. 1 (Velocity and acceleration) + Ch. 6 (General motion in a straight line) |
| 4.3 Momentum | Ch. 7 (Momentum) |
| 4.4 Newton's laws of motion | Ch. 2 (Force and motion in one dimension) + Ch. 4 (Friction) + Ch. 5 (Connected particles) |
| 4.5 Energy, work and power | Ch. 8 (Work and energy) + Ch. 9 (The work–energy principle and power) |

Files are built one at a time, in chapter order, with a review checkpoint after each.

Each Mechanics chapter file also carries the coursebook's own **Checklist of learning and understanding** (transcribed verbatim, with a knowledge summary) and the full **Sample questions** bank from the chapter-end exercise — 128 questions in total, each with a step-by-step workflow and a collapsible worked solution. A **Question-type workflows** section before the bank sorts those questions into 3–5 types per chapter (37 in all), each with how to spot it, a numbered workflow and the most common trap.

### Mechanics HTML study reference

[`html/mechanics-paper-4.html`](html/mechanics-paper-4.html) — all nine chapters on one page with sidebar navigation, rendered maths (MathJax), on a cream page. Each chapter has a "Which type is this question?" finder, a chart of how many sample questions fall into each type, and a step diagram for every workflow. Steps are colour-coded and labelled as Set up, Work or Check, and decision points are marked with a diamond. The intro charts the most common question types across the whole course. Each Mermaid flowchart in the chapter files is redrawn as an HTML step flow; the build fails if one cannot be converted.

## How to use this repo

- Each file is fully self-contained — read it top to bottom for that topic, or jump straight to the **quick-reference** box or the **practice set** if you just need to drill.
- Mermaid diagrams (` ```mermaid ` blocks) render natively on GitHub and in most Markdown viewers; the build redraws each one as an HTML step flow on the study pages (`scripts/flowchart.py`), and refuses to write a page if any chart can't be drawn faithfully.
- Math is written in LaTeX (`$...$` inline, `$$...$$` for display), which GitHub renders natively and which will feed straight into KaTeX/MathJax for the HTML version.
- Answer keys are placed in a clearly separated section after each practice set — cover it if you want to attempt questions cold first.
- Take $g = 10\,\text{m}\,\text{s}^{-2}$ throughout the Mechanics files, per the syllabus's stated convention for this paper.

## Primary sources

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted past paper questions.
- [Save My Exams](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — revision notes cross-checked against zNotes.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.
