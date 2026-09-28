# As-Math- — Cambridge 9709 Study Notes

Personal self-study notes for **Cambridge International AS & A Level Mathematics (9709)**. Written as Markdown theory files first, then built into a single-page HTML study reference.

Every topic file follows the same template: syllabus objectives → why it matters/how it connects to other topics → concept breakdown from the simplest step up → Mermaid workflow diagrams for "how do I solve this problem type" → worked examples → tips & tricks → common examiner-reported mistakes → a graded practice set with answer key → a quick-reference cheat sheet. Practice questions are original, written in the style of real past papers (never copied verbatim, since Cambridge Assessment holds copyright), each tagged with the real paper it's modeled on and a pointer to where to find that paper for authentic extra practice (CAIE School Support Hub, PapaCambridge, Physics & Maths Tutor, Save My Exams).

## Study order

### Pure Mathematics 1 (Paper 1)

Pure Mathematics 1 notes (Quadratics through Integration) are being developed on a separate branch/PR and are not yet part of this branch.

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

[`html/mechanics-paper-4.html`](html/mechanics-paper-4.html) — all nine chapters on one page with sidebar navigation, rendered maths (MathJax) and diagrams (Mermaid), in light and dark themes. Each chapter has a "Which type is this question?" finder, a chart of how many sample questions fall into each type, and a step diagram for every workflow. Steps are colour-coded and labelled as Set up, Work or Check, and decision points are marked with a diamond. The intro charts the most common question types across the whole course. Rebuild it after editing any chapter file:

```bash
pip install -r scripts/requirements.txt
python3 scripts/convert_mechanics_html.py
python3 scripts/assemble_mechanics_html.py
```

## How to use this repo

- Each file is fully self-contained — read it top to bottom for that topic, or jump straight to the **quick-reference** box or the **practice set** if you just need to drill.
- Mermaid diagrams (` ```mermaid ` blocks) render natively on GitHub and in most Markdown viewers; they'll convert directly to interactive diagrams once this is built into HTML.
- Math is written in LaTeX (`$...$` inline, `$$...$$` for display), which GitHub renders natively and which will feed straight into KaTeX/MathJax for the HTML version.
- Answer keys are placed in a clearly separated section after each practice set — cover it if you want to attempt questions cold first.
- Take $g = 10\,\text{m}\,\text{s}^{-2}$ throughout the Mechanics files, per the syllabus's stated convention for this paper.

## Primary sources

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted past paper questions.
- [Save My Exams](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — revision notes cross-checked against zNotes.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.
