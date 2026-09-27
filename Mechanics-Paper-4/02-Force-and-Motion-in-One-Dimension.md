# Chapter 2 — Force and motion in one dimension

**Paper:** Mechanics (9709/4) · **Coursebook chapter 2** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.4 Newton's laws of motion — the introduction to the three laws, mass/weight, and straight-line ($1$D) applications of $F=ma$. *(Resolving forces in two dimensions and equilibrium is [Chapter 3](03-Forces-in-Two-Dimensions.md); friction specifically is [Chapter 4](04-Friction.md); connected particles are [Chapter 5](05-Connected-Particles.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.4) | Covered in |
|---|---|
| Newton's laws of motion, applied to linear motion of a particle of constant mass under constant forces | Steps 1, 3–5 |
| The relationship between mass and weight, $W=mg$ | Step 2 |
| Motion of a particle moving vertically with constant acceleration | Step 4 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Newton's first law | no resultant force $\implies$ constant velocity (including staying at rest) |
| Newton's second law | resultant force $F=ma$, in the direction of the acceleration |
| Newton's third law | force of $A$ on $B$ $=-$(force of $B$ on $A$): equal magnitude, opposite direction, on **two different bodies** |
| Mass and weight | $W=mg$ (take $g=10\,\text{m}\,\text{s}^{-2}$ unless told otherwise) |
| Equation of motion, 1D | fix one positive direction; sum every force along the line with the correct sign; $F_{\text{net}}=ma$ |
| Vertical motion (e.g. a lift, tension $T$, "up" positive) | $T-mg=ma$ |

---

## Why this matters

This chapter introduces the tool that makes the rest of Mechanics possible: Newton's second law, $F=ma$. Everything here stays in one dimension — forces acting along a single line — so it's the natural bridge between [Chapter 1's](01-Velocity-and-Acceleration.md) purely descriptive kinematics and the fuller force analysis of later chapters.

**Connections to other chapters:**
- **Chapter 1 (Velocity and acceleration)** — once an acceleration is found here from $F=ma$, it feeds straight into the SUVAT equations from that chapter to find a speed, distance, or time.
- **Chapter 3 (Forces in two dimensions)** — extends this chapter's single-line resolving to forces at angles, and formalises the equilibrium case ($F=0$).
- **Chapter 4 (Friction)** and **Chapter 5 (Connected particles)** — both reuse $F=ma$ exactly as introduced here, adding the friction relationship and multi-particle systems respectively.
- **Chapter 9 (The work–energy principle and power)** — the work–energy theorem is $F=ma$ multiplied through by displacement.

---

## Concept breakdown — smallest step first

### Step 1 — Newton's three laws of motion

**First law:** a particle continues at rest, or moves with constant velocity, unless acted on by a resultant force.

**Second law:** for a particle of constant mass $m$ acted on by forces with resultant $F$, $F=ma$ — the acceleration is in the same direction as the resultant force. This is the law you'll use in almost every calculation from here on.

**Third law:** if body $A$ exerts a force on body $B$, then $B$ exerts an equal and opposite force on $A$ — same magnitude, opposite direction, acting on **two different bodies**. *(Worked illustration, the syllabus's own example: the force exerted by a particle on the ground is equal and opposite to the force exerted by the ground on the particle — see Example 1 for the classic trap this sets up.)*

### Step 2 — Mass and weight

**Mass** ($m$, in kilograms) is the amount of matter in a particle, and doesn't change due to gravity. **Weight** ($W$, in newtons) is the force of gravity on that mass:
$$W=mg$$
Take $g\approx10\,\text{m}\,\text{s}^{-2}$ throughout this paper unless told otherwise — questions here are mainly numerical, so this substitution is expected.

### Step 3 — The equation of motion in one dimension

For a particle moving along a single straight line under several constant forces, fix **one** positive direction, write every force with the correct sign, and apply:
$$F_{\text{net}}=ma$$
This is exactly Newton's second law, just made concrete: add up the forces acting *with* your chosen positive direction, subtract those acting *against* it, and the result equals $ma$.

### Step 4 — Vertical motion under constant forces

For a particle moving straight up or down (e.g. hanging from a lift cable, or moving under gravity plus some other constant force), the method from Step 3 applies directly along the vertical: fix "up" (or "down") as positive, resolve every force along that one direction, and solve for whichever quantity is unknown.

### Step 5 — General straight-line motion under several forces

Nothing changes here besides having more terms in $F_{\text{net}}$: a driving force, an applied pull, and a resistance can all act along the *same* line at once (e.g. a train's engine driving it forward, air resistance opposing the motion). Resistances given as a stated numerical value are simply subtracted from the driving force in Step 3's equation — no extra formula is needed *(a resistance found instead from a coefficient of friction, $F=\mu R$, is the subject of [Chapter 4](04-Friction.md))*.

---

## Workflow diagrams

**A — Setting up the equation of motion**

```mermaid
flowchart TD
    A["Force and motion problem, one dimension"] --> B["Draw every force acting along the line of motion"]
    B --> C["Fix ONE positive direction, and use it for every force"]
    C --> D["Resultant force = sum of forces, each with its correct sign"]
    D --> E["Apply F = ma; solve for whichever quantity is unknown"]
```

**B — Vertical motion: which sign for which force?**

```mermaid
flowchart TD
    A["Vertical motion problem — take 'up' as positive"] --> B["Tension / driving force acting upward: positive"]
    A --> C["Weight, mg: always negative (acts downward)"]
    A --> D{"Which way is the particle moving?"}
    D -->|Upward| E["Resistance acts DOWN: negative"]
    D -->|Downward| F["Resistance acts UP: positive"]
```

---

## Worked examples

### Example 1 — Newton's third law: the classic trap

*A block of weight $30\,\text{N}$ rests on a horizontal table. Identify the Newton's third law pair for the contact force, and explain why the block's weight and the table's normal reaction on it are **not** a third-law pair.*

The block pushes down on the table with $30\,\text{N}$; the table pushes up on the block with $30\,\text{N}$ — these **are** the third-law pair (same type of force — contact — equal magnitude, opposite direction, on two different bodies: block and table). The block's weight (gravity, on the block) and the table's normal reaction (contact, also on the block) act on the **same** body, and are equal only because the block is in vertical equilibrium (Newton's **second** law) — not because of the third law.

### Example 2 — Mass and weight

*Find the weight of a particle of mass $9\,\text{kg}$.* $\quad W=9\times10=90\,\text{N}$.

### Example 3 — Basic equation of motion

*A particle of mass $5\,\text{kg}$ is acted on by a resultant horizontal force of $12\,\text{N}$. Find its acceleration.*

$$a=\frac Fm=\frac{12}5=2.4\,\text{m}\,\text{s}^{-2}$$

### Example 4 — Vertical motion: a lift, accelerating and decelerating

*A lift of mass $650\,\text{kg}$ hangs from a cable. Find the tension when the lift (a) accelerates upward at $1.8\,\text{m}\,\text{s}^{-2}$, (b) decelerates at $1.8\,\text{m}\,\text{s}^{-2}$ while still moving upward.*

Taking "up" as positive:

(a) $T-mg=ma \implies T=m(g+a)=650(10+1.8)=650(11.8)=7670\,\text{N}$.

(b) Decelerating while moving up means the acceleration is downward, $a=-1.8\,\text{m}\,\text{s}^{-2}$: $T=650(10-1.8)=650(8.2)=5330\,\text{N}$.

### Example 5 — Vertical motion: falling against resistance

*A particle of mass $2.5\,\text{kg}$ falls vertically from rest against a constant resistance of $5\,\text{N}$. Find its acceleration.*

$$mg-\text{resistance}=ma \implies 2.5(10)-5=2.5a \implies 20=2.5a \implies a=8\,\text{m}\,\text{s}^{-2}$$

### Example 6 — Horizontal motion: driving force and resistance together

*A train of mass $4\times10^5\,\text{kg}$ travels along a straight horizontal track. Its engine provides a driving force of $150\,000\,\text{N}$, while resistance to motion totals $30\,000\,\text{N}$. Find its acceleration.*

$$a=\frac{150\,000-30\,000}{4\times10^5}=\frac{120\,000}{400\,000}=0.3\,\text{m}\,\text{s}^{-2}$$

### Example 7 — Horizontal motion: several forces along one line

*A particle of mass $3\,\text{kg}$ on a smooth horizontal line is acted on by a $20\,\text{N}$ force in the positive direction, an $8\,\text{N}$ force in the negative direction, and a resistance of $2\,\text{N}$ (opposing the resulting motion, which is in the positive direction). Find its acceleration.*

$$a=\frac{20-8-2}3=\frac{10}3\approx3.33\,\text{m}\,\text{s}^{-2}$$

---

## Tips & tricks (exam speed)

- **Fix one positive direction and apply it to every force in the same equation** — this is the single most important habit in this chapter.
- **Weight and normal reaction on the *same* particle are never a Newton's third-law pair**, even when numerically equal — the third law always pairs forces on *two different bodies* (Example 1).
- **A resistance force *given as a number* is just subtracted from the driving force** — you don't need $F=\mu R$ unless the question is specifically about friction (that's [Chapter 4](04-Friction.md)).
- **"Decelerating while moving up" means a downward acceleration**, not necessarily a downward *velocity* — don't confuse the two.
- **Weight is a force in newtons ($W=mg$); mass is in kilograms** — never mix the two directly in an equation.
- **$g=10\,\text{m}\,\text{s}^{-2}$ is the expected value** on this paper unless stated otherwise.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Treating weight and normal reaction as a third-law pair** rather than recognising they act on the same body.
- **Forgetting to add (not subtract) both $mg$ and $ma$** when a lift accelerates upward, or mixing up the sign when it decelerates.
- **Adding a resistance force instead of subtracting it** (or vice versa) when it isn't clear which direction it acts — always check it opposes the *actual* direction of motion.
- **Confusing mass (kg) with weight (N)** in a single equation.
- **Losing track of the sign of a force** when more than two forces act along the same line (Example 7).
- **Forgetting units** — reporting an acceleration without $\text{m}\,\text{s}^{-2}$, or a force without N.

---

## Checklist of learning and understanding

- Newton's first law: a particle continues at rest, or moves with constant velocity, unless a resultant force acts on it.
- Newton's second law: the resultant force acting on a particle is equal to its mass times its acceleration, $F=ma$, and acts in the direction of the acceleration.
- Newton's third law: if a body $A$ exerts a force on a body $B$, then $B$ exerts an equal and opposite force on $A$ — the two forces always act on two *different* bodies.
- Mass and weight are related by $W=mg$; take $g=10\,\text{m}\,\text{s}^{-2}$ unless the question says otherwise.
- To solve a one-dimensional equation of motion, fix one positive direction, write every force with its correct sign, and add them before applying $F=ma$.
- A resistance force given directly as a number is simply subtracted from the driving force — no formula involving a coefficient of friction is needed unless the question is specifically about a rough surface.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A book rests on a table, which rests on the floor. State the Newton's third law pair to the force exerted by the table on the floor.
*Why it matters:* tests genuine understanding of the third law, not just the formula. *Watch out for:* naming a force that acts on the book instead of the floor/table pair.

**Q2 — Foundation.** Find the weight of a particle of mass $14\,\text{kg}$.
*Why it matters:* direct rehearsal of $W=mg$. *Watch out for:* reporting the answer in kilograms instead of newtons.

**Q3 — Intermediate.** A particle of mass $8\,\text{kg}$ is acted on by a resultant horizontal force of $20\,\text{N}$. Find its acceleration.
*Why it matters:* the baseline application of $F=ma$. *Watch out for:* dividing the wrong way round.

**Q4 — Intermediate.** A lift of mass $900\,\text{kg}$ accelerates upward at $1.2\,\text{m}\,\text{s}^{-2}$. Find the tension in the cable.
*Why it matters:* direct rehearsal of vertical motion, mirroring Example 4(a). *Watch out for:* subtracting instead of adding $ma$ for an upward acceleration.

**Q5 — Intermediate.** A particle of mass $4\,\text{kg}$ falls vertically from rest against a constant resistance of $8\,\text{N}$. Find its acceleration.
*Why it matters:* rehearsal of a resultant vertical force with two opposing terms, mirroring Example 5. *Watch out for:* forgetting to subtract the resistance before dividing by mass.

**Q6 — Challenge.** A car of mass $1100\,\text{kg}$ travels along a straight horizontal road. Its engine provides a driving force of $2800\,\text{N}$, while resistance to motion totals $600\,\text{N}$. Find its acceleration.
*Why it matters:* rehearsal of Example 6's method with different numbers. *Watch out for:* using the driving force alone, forgetting to subtract resistance.

**Q7 — Challenge (synthesis).** A particle of mass $2\,\text{kg}$ on a smooth horizontal line is acted on by a $15\,\text{N}$ force in the positive direction, a $6\,\text{N}$ force also in the positive direction, and a resistance of $3\,\text{N}$ opposing the resulting motion. Find its acceleration.
*Why it matters:* the hardest question type in this chapter — three forces along one line, two acting the same way. *Watch out for:* subtracting the second $6\,\text{N}$ force by mistake, since it's easy to assume opposing forces always act in different directions.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** The force exerted by the **floor on the table** (equal magnitude, opposite direction) — a third-law pair always acts on the two bodies directly interacting, here the table and the floor, not the book.

**A2.** $W=14\times10=140\,\text{N}$.

**A3.** $a=\dfrac{20}8=2.5\,\text{m}\,\text{s}^{-2}$.

**A4.** $T=m(g+a)=900(10+1.2)=900(11.2)=10\,080\,\text{N}$.

**A5.** $a=\dfrac{mg-\text{resistance}}m=\dfrac{4(10)-8}4=\dfrac{32}4=8\,\text{m}\,\text{s}^{-2}$.

**A6.** $a=\dfrac{2800-600}{1100}=\dfrac{2200}{1100}=2\,\text{m}\,\text{s}^{-2}$.

**A7.** $a=\dfrac{15+6-3}2=\dfrac{18}2=9\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q1, Q4, and Q7 cold (correctly identifying a Newton's third-law pair, the vertical-motion sign convention, and multiple same-direction forces — the question types most likely to catch out a sign or conceptual error on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with Chapter 1, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 2 of 9 in Mechanics (Paper 4).** Next up: **Chapter 3 — Forces in two dimensions**.
