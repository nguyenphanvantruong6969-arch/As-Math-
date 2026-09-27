# As-Math- — Cambridge 9709 Study Notes

Personal self-study notes for **Cambridge International AS & A Level Mathematics (9709)** — Pure Mathematics 1 and Mechanics (Paper 4). Written as Markdown theory files first, with a single-page HTML study reference generated from them for visual study (see below).

## HTML study reference

An exam-technique page plus all eight Pure Mathematics 1 topics, converted from the Markdown files below into one navigable page — sidebar chapter navigation, LaTeX rendered with MathJax, native Mermaid diagrams, and collapsible answer keys.

Regenerate it after editing any `Pure-Mathematics-1/*.md` file:
```
pip install -r scripts/requirements.txt
python3 scripts/convert_to_html.py
python3 scripts/assemble_html.py
```
This writes `html/pure-math-1.html`. It's meant to be published as a Claude Artifact, which renders Mermaid diagrams natively; opened directly in a plain browser instead, the math (MathJax, loaded from a CDN) and fonts still render, but the workflow-diagram blocks show as raw text since no Mermaid library is loaded.

Every topic file follows the same template: syllabus objectives → a quick-reference cheat sheet → why it matters/how it connects to other topics → concept breakdown from the simplest step up → Mermaid workflow diagrams for "how do I solve this problem type" → worked examples → tips & tricks → common examiner-reported mistakes → a sourced "From the examiner reports" section → a graded practice set with answer key → (where a real end-of-chapter set has been verified) additional citation-backed exam-style questions. Practice questions are original, written in the style of real past papers (never copied verbatim, since Cambridge Assessment holds copyright), each tagged with the real paper it's modeled on and a pointer to where to find that paper for authentic extra practice (CAIE School Support Hub, PapaCambridge, Physics & Maths Tutor, Save My Exams).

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

| # | Topic | File | Status |
|---|-------|------|--------|
| 4.1 | Kinematics of motion in a straight line | `Mechanics-Paper-4/01-Kinematics.md` | ⏳ |
| 4.2 | Forces and equilibrium | `Mechanics-Paper-4/02-Forces-and-Equilibrium.md` | ⏳ |
| 4.3 | Newton's laws of motion | `Mechanics-Paper-4/03-Newtons-Laws-of-Motion.md` | ⏳ |
| 4.4 | Momentum | `Mechanics-Paper-4/04-Momentum.md` | ⏳ |
| 4.5 | Energy, work and power | `Mechanics-Paper-4/05-Energy-Work-and-Power.md` | ⏳ |

Files are built one at a time, in this order, with a review checkpoint after each.

## How to use this repo

- Each file is fully self-contained — read it top to bottom for that topic, or jump straight to the **quick-reference** box or the **practice set** if you just need to drill.
- Mermaid diagrams (` ```mermaid ` blocks) render natively on GitHub and in most Markdown viewers; they'll convert directly to interactive diagrams once this is built into HTML.
- Math is written in LaTeX (`$...$` inline, `$$...$$` for display), which GitHub renders natively and which will feed straight into KaTeX/MathJax for the HTML version.
- Answer keys are placed in a clearly separated section after each practice set — cover it if you want to attempt questions cold first.

## Primary sources

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted past paper questions.
- [Save My Exams](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — revision notes cross-checked against zNotes.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.
