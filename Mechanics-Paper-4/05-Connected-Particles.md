# Chapter 5 — Connected particles

**Paper:** Mechanics (9709/4) · **Coursebook chapter 5** (of 9) · **Cambridge 9709 syllabus reference:** the connected-particles part of 4.4 Newton's laws of motion — particles joined by a light inextensible string over a smooth pulley, or a car towing a trailer by a light rope or rigid tow-bar.

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.4) | Covered in |
|---|---|
| Motion of connected particles: a string over a smooth pulley, or a car towing a trailer via rope/rigid tow-bar | Steps 1–4 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Light string over a smooth pulley | same acceleration **magnitude** $a$ for both particles; same tension $T$ throughout |
| Two hanging masses (heavier one, $m_1$, descends) | $m_1g-T=m_1a$ and $T-m_2g=m_2a$ — add to eliminate $T$ |
| One particle on a surface, one hanging | hanging: $mg-T=ma$; on the surface: $T\,(-\text{friction if rough})=ma$ |
| Towing via a light **rope** | connecting force is a tension only, $T\geq0$ |
| Towing via a light **rigid tow-bar** | connecting force can be a tension (pulling) or a **thrust** (pushing) — read the sign of the solved value |
| Pulley at the top of an incline | resolve the on-incline particle along the slope exactly as in [Chapter 3](03-Forces-in-Two-Dimensions.md)/[Chapter 4](04-Friction.md), then combine with the hanging particle's equation |

---

## Why this matters

This chapter is a synthesis chapter: it takes the single-particle $F=ma$ method from [Chapter 2](02-Force-and-Motion-in-One-Dimension.md), the resolving skills from [Chapter 3](03-Forces-in-Two-Dimensions.md), and the friction relationship from [Chapter 4](04-Friction.md), and applies all of them **simultaneously** to two particles at once, linked by a string or bar.

**Connections to other chapters:**
- **Chapters 2–4** — every individual-particle equation here (vertical motion, inclined-plane resolving, friction) is exactly what you've already built; the only new idea is writing **two** such equations and solving them together.
- **Chapter 7 (Momentum)** — the tension/thrust connecting two particles here is a genuine Newton's third-law pair, sustained continuously, unlike the instantaneous impact forces in that chapter.

---

## Concept breakdown — smallest step first

### Step 1 — The two governing principles

For particles joined by a **light, inextensible string** over a **smooth** pulley:
- **inextensible** $\implies$ both particles have the **same magnitude of acceleration**, $a$;
- **light string, smooth pulley** $\implies$ the **tension is the same throughout** the string.

Method: work out which way the system will actually move (Step "which way does it move?" below), assign that direction as positive **for each particle individually**, write a separate $F=ma$ equation for each (sharing the same symbols $a$ and $T$), then solve simultaneously.

**Which way does the system move?** Compare the "driving" influence on each side — e.g. the two weights, for two hanging masses; or a weight's component along an incline vs. an opposing force — *before* assigning signs. Getting this direction right is what lets friction (if any) be assigned the correct opposing direction from the start.

### Step 2 — Two hanging masses (an Atwood machine)

The classic case: two particles hang, one on each end of a string over a pulley. The **heavier** one descends, the lighter one rises, both at the same acceleration magnitude $a$ (Example 1).

### Step 3 — One particle on a surface, one hanging

A particle on a table (smooth or rough) is connected, via a pulley at the table's edge, to a particle hanging over the side. The hanging particle's weight is the only "driving" influence; on the table, only the tension (and, if rough, friction opposing the resulting motion) acts horizontally (Examples 2–3). Exactly the same idea extends to a particle on an **inclined** plane instead of a horizontal table — resolve along the incline exactly as in Chapters 3–4 (Examples 7–8).

### Step 4 — Towing: rope vs. rigid tow-bar

For a car towing a trailer along a horizontal line, treat car and trailer as two connected particles, exactly as above but horizontally: driving force and resistance act on the car, resistance (and sometimes its own driving force) acts on the trailer, and the connector transmits a single internal force between them.

- A **rope** can only **pull**: the force in it is a tension, $T\geq0$.
- A **rigid tow-bar** can **push or pull**: solving gives one signed value, and its sign tells you whether it's a tension (pulling, positive in the "forward-on-the-trailer" convention) or a **thrust** (pushing, negative in that convention) — something only a rigid connector can supply (Examples 5–6).

To find the connecting force itself, first find the common acceleration from the **whole system** (total driving force minus total resistance, over total mass), then **isolate one particle** — the connecting force is internal and cancels out of the whole-system equation.

---

## Workflow diagrams

**A — Connected particles: setting up the equations**

```mermaid
flowchart TD
    A["Connected particles problem"] --> B{"Pulley system, or towing along one line?"}
    B -->|"Pulley"| C["Compare the driving influence on each side (weights, or a weight's component along an incline) to find which way the system moves"]
    C --> D["Assign that direction as positive for EACH particle; same |a|, same T"]
    D --> E["Write F = ma for each particle (include friction, opposing that direction, if the surface is rough)"]
    E --> F["Solve simultaneously for a and T"]
    B -->|"Towing"| G["Whole system: a = (total driving force − total resistance) / total mass"]
    G --> H["Isolate ONE particle (car or trailer) to find the connecting force"]
    H --> I{"Rope, or rigid tow-bar?"}
    I -->|Rope| J["Force must come out ≥ 0 (tension) — a negative result signals the rope would go slack"]
    I -->|"Rigid tow-bar"| K["Read the sign: positive (forward on the trailer) = tension; negative = thrust"]
```

---

## Worked examples

### Example 1 — Two hanging masses (Atwood machine)

*Particles of mass $6\,\text{kg}$ and $4\,\text{kg}$ are connected by a light string over a smooth fixed pulley and released from rest. Find (a) the acceleration, (b) the tension.*

The $6\,\text{kg}$ mass descends. $6g-T=6a$; $T-4g=4a$. Adding: $2g=10a \implies a=2\,\text{m}\,\text{s}^{-2}$. $T=4a+4g=8+40=48\,\text{N}$ *(check: $6g-T=60-48=12=6\times2$ ✓)*.

### Example 2 — One particle on a smooth table, one hanging

*A particle of mass $5\,\text{kg}$ lies on a smooth horizontal table, connected over a smooth pulley at the edge to a hanging particle of mass $3\,\text{kg}$. Find (a) the acceleration, (b) the tension.*

Hanging: $3g-T=3a$. Table: $T=5a$. So $3g=8a \implies a=\dfrac{30}8=3.75\,\text{m}\,\text{s}^{-2}$; $T=5(3.75)=18.75\,\text{N}$.

### Example 3 — One particle on a rough table, one hanging

*Repeat Example 2, but the table is rough with $\mu=0.2$. Find (a) the acceleration, (b) the tension.*

$R=5g=50\,\text{N}$; friction $=\mu R=0.2(50)=10\,\text{N}$, opposing the table particle's motion (toward the pulley).
$$\text{Table: } T-10=5a \qquad \text{Hanging: } 30-T=3a$$
Adding: $30-10=8a \implies a=2.5\,\text{m}\,\text{s}^{-2}$; $T=5(2.5)+10=22.5\,\text{N}$ *(check: $30-22.5=7.5=3\times2.5$ ✓)*.

### Example 4 — Towing with a light rope

*A car of mass $900\,\text{kg}$ tows a trailer of mass $300\,\text{kg}$ with a light rope. Driving force $2400\,\text{N}$; resistances $300\,\text{N}$ (car), $100\,\text{N}$ (trailer). Find (a) the acceleration, (b) the tension.*

Whole system: $a=\dfrac{2400-300-100}{1200}=\dfrac{2000}{1200}=\dfrac53\approx1.67\,\text{m}\,\text{s}^{-2}$.
Trailer alone: $T-100=300a \implies T=100+300\left(\dfrac53\right)=100+500=600\,\text{N}$.

### Example 5 — Towing with a rigid tow-bar: a thrust

*The same car and trailer as Example 4 now brake (engine off), with resistances $800\,\text{N}$ (car) and $200\,\text{N}$ (trailer), masses $1000\,\text{kg}$ and $400\,\text{kg}$, connected by a **rigid** tow-bar. Find (a) the deceleration, (b) the force in the bar, stating tension or thrust.*

Whole system: $a=-\dfrac{800+200}{1400}=-\dfrac57\approx-0.714\,\text{m}\,\text{s}^{-2}$.
Trailer alone (forward positive): $-200+F=400\left(-\dfrac57\right) \implies F=200-\dfrac{2000}7=-\dfrac{600}7\approx-85.7\,\text{N}$.
$F$ is negative: the bar pushes the trailer backward — it is in **thrust**, $\approx85.7\,\text{N}$, since the trailer's own resistance alone can't decelerate it fast enough to keep pace with the car.

### Example 6 — Towing with a rigid tow-bar: a tension

*A car of mass $1200\,\text{kg}$ tows a trailer of mass $500\,\text{kg}$ with a rigid tow-bar, driving force $3000\,\text{N}$, resistances $400\,\text{N}$ (car) and $200\,\text{N}$ (trailer). Find (a) the acceleration, (b) the force in the bar, stating tension or thrust.*

Whole system: $a=\dfrac{3000-400-200}{1700}=\dfrac{2400}{1700}\approx1.41\,\text{m}\,\text{s}^{-2}$.
Trailer alone: $-200+F=500(1.41) \implies F\approx905.9\,\text{N}$ — **positive**, so the bar pulls the trailer forward: it is in **tension**.

### Example 7 — Pulley at the top of a smooth incline

*Particle $A$ (mass $4\,\text{kg}$) hangs freely, connected by a light string over a smooth pulley at the top of a smooth plane inclined at $30°$, to particle $B$ (mass $6\,\text{kg}$) on the plane. Find (a) the acceleration, (b) the tension.*

Compare $A$'s weight ($4g=40\,\text{N}$) with $B$'s along-plane weight component ($6g\sin30°=30\,\text{N}$): since $40>30$, $A$ descends and $B$ slides up the incline.
$$A:\ 40-T=4a \qquad\qquad B:\ T-30=6a$$
Adding: $10=10a \implies a=1\,\text{m}\,\text{s}^{-2}$; $T=6(1)+30=36\,\text{N}$ *(check: $40-36=4=4\times1$ ✓)*.

### Example 8 — Pulley at the top of a rough incline

*Repeat Example 7, but with particle $A$ of mass $5\,\text{kg}$, and the plane rough with $\mu=0.2$. Find (a) the acceleration, (b) the tension.*

$R_B=6g\cos30°\approx51.96\,\text{N}$; friction $\approx0.2(51.96)\approx10.39\,\text{N}$. Check direction first: $A$'s weight ($5g=50\,\text{N}$) vs. $B$'s resisting total ($6g\sin30°+\text{friction}\approx30+10.39=40.39\,\text{N}$): since $50>40.39$, $A$ still descends, $B$ still moves up (friction opposes that, acting down the slope).
$$A:\ 50-T=5a \qquad\qquad B:\ T-30-10.39=6a$$
Adding: $50-40.39=11a \implies a\approx0.874\,\text{m}\,\text{s}^{-2}$; $T=50-5(0.874)\approx45.6\,\text{N}$.

---

## Tips & tricks (exam speed)

- **Work out which way the system moves *before* assigning signs or friction's direction** — compare the driving influences on each side first (Examples 7–8).
- **The connecting force is internal to the whole system** — it cancels out of a whole-system equation, so you must isolate one particle to find it (Examples 4–6).
- **A rope's tension can never be negative.** If it comes out negative, the model has broken — only a rigid tow-bar can genuinely go into thrust.
- **Same $|a|$, same $T$, throughout a single light string over a single smooth pulley** — never give the two sides different values of either.
- **On a rough surface within a connected system, find $R$ first** (it may just be the weight, on a horizontal table) **before** computing friction $=\mu R$.
- **Double-check your answer's sign makes physical sense** — a "tension" or "acceleration" with an unexpected sign is often a red flag for an earlier direction-assignment error.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Assigning different accelerations (magnitude) to the two connected particles.**
- **Applying $F=ma$ to the whole system when the connecting force itself is what's being asked for** — it cancels out of that equation.
- **Getting friction's direction wrong** within a connected-particle system, especially after not checking which way the system actually moves first.
- **Treating a negative tow-bar result as an error** rather than correctly reading it as a thrust.
- **Forgetting the normal reaction on an inclined on-plane particle isn't simply its weight** — it's $mg\cos\theta$, needed before computing friction there.
- **Mixing up which particle's weight/resistance goes into which equation** in a multi-body problem.

---

## Checklist of learning and understanding

- Particles connected by a light, inextensible string passing over a smooth pulley have the same magnitude of acceleration, and the same tension throughout the string.
- To solve a connected-particles problem, work out which way the system will move, then write a separate equation of motion for each particle before solving the equations simultaneously.
- Isolating one particle (not the whole system) is what reveals the connecting force — it cancels out of a whole-system equation.
- A light rope can only pull, so its tension must come out $\geq0$; a rigid tow-bar can push or pull, so the force in it may be a tension or a **thrust**.
- The same resolving and friction methods used for a single particle on an incline apply to a connected particle on an incline too — nothing new is needed there.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Particles of mass $7\,\text{kg}$ and $5\,\text{kg}$ are connected by a light string over a smooth pulley and released from rest. Find (a) the acceleration, (b) the tension.
*Why it matters:* direct rehearsal of the two-hanging-masses method, mirroring Example 1. *Watch out for:* adding the masses instead of subtracting them in the driving term.

**Q2 — Foundation.** A particle of mass $6\,\text{kg}$ lies on a smooth table, connected over a smooth pulley at the edge to a hanging particle of mass $2\,\text{kg}$. Find (a) the acceleration, (b) the tension.
*Why it matters:* direct rehearsal of the table-plus-hanging case, mirroring Example 2. *Watch out for:* including the table particle's weight in the driving term (it plays no role — the table supports it entirely).

**Q3 — Intermediate.** Repeat Q2, but the table is rough with $\mu=0.25$.
*Why it matters:* rehearsal of adding friction into a connected-particle system, mirroring Example 3. *Watch out for:* forgetting friction acts on the table particle only, opposing its motion.

**Q4 — Intermediate.** A car of mass $1000\,\text{kg}$ tows a trailer of mass $250\,\text{kg}$ with a light rope. Driving force $2200\,\text{N}$; resistances $250\,\text{N}$ (car), $50\,\text{N}$ (trailer). Find (a) the acceleration, (b) the tension.
*Why it matters:* rehearsal of the rope-towing method, mirroring Example 4. *Watch out for:* isolating the car instead of the trailer (either works, but must be done consistently).

**Q5 — Challenge.** A car of mass $1100\,\text{kg}$ tows a trailer of mass $450\,\text{kg}$ with a rigid tow-bar. While braking, resistances are $700\,\text{N}$ (car) and $150\,\text{N}$ (trailer), no driving force. Find (a) the deceleration, (b) the force in the bar, stating tension or thrust.
*Why it matters:* rehearsal of the thrust case, mirroring Example 5. *Watch out for:* assuming the answer is automatically a tension.

**Q6 — Challenge.** A car of mass $1300\,\text{kg}$ tows a trailer of mass $550\,\text{kg}$ with a rigid tow-bar, driving force $3200\,\text{N}$, resistances $450\,\text{N}$ (car) and $250\,\text{N}$ (trailer). Find (a) the acceleration, (b) the force in the bar, stating tension or thrust.
*Why it matters:* the tension-case contrast to Q5, mirroring Example 6. *Watch out for:* forgetting to check the sign at the end rather than assuming which type it is.

**Q7 — Challenge (synthesis).** Particle $A$ (mass $5\,\text{kg}$) hangs freely, connected over a smooth pulley at the top of a smooth plane inclined at $35°$, to particle $B$ (mass $7\,\text{kg}$) on the plane. Find (a) the acceleration, (b) the tension.
*Why it matters:* rehearsal of the pulley-at-the-top-of-an-incline synthesis, mirroring Example 7. *Watch out for:* forgetting to check which way the system actually moves before assigning signs.

**Q8 — Challenge (synthesis).** Repeat Q7, but the plane is rough with $\mu=0.15$.
*Why it matters:* the hardest single question in this chapter — combining Chapters 3, 4, and 5 together, mirroring Example 8. *Watch out for:* using $mg$ instead of $mg\cos\theta$ when finding the normal reaction on the incline.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $7g-T=7a$, $T-5g=5a$. Adding: $2g=12a \implies a=\dfrac{20}{12}\approx1.67\,\text{m}\,\text{s}^{-2}$. $T=5a+5g\approx8.33+50=58.3\,\text{N}$.

**A2.** $2g-T=2a$, $T=6a$. So $2g=8a \implies a=2.5\,\text{m}\,\text{s}^{-2}$; $T=6(2.5)=15\,\text{N}$.

**A3.** $R=6g=60\,\text{N}$; friction $=0.25(60)=15\,\text{N}$. Table: $T-15=6a$. Hanging: $20-T=2a$. Adding: $20-15=8a \implies a=0.625\,\text{m}\,\text{s}^{-2}$; $T=6(0.625)+15=18.75\,\text{N}$.

**A4.** Whole system: $a=\dfrac{2200-250-50}{1250}=\dfrac{1900}{1250}=1.52\,\text{m}\,\text{s}^{-2}$. Trailer: $T-50=250(1.52) \implies T=50+380=430\,\text{N}$.

**A5.** Whole system: $a=-\dfrac{700+150}{1550}=-\dfrac{850}{1550}\approx-0.548\,\text{m}\,\text{s}^{-2}$. Trailer: $-150+F=450(-0.548) \implies F\approx150-246.6\approx-96.6\,\text{N}$ — **thrust**, $\approx96.6\,\text{N}$.

**A6.** Whole system: $a=\dfrac{3200-450-250}{1850}=\dfrac{2500}{1850}\approx1.35\,\text{m}\,\text{s}^{-2}$. Trailer: $-250+F=550(1.35) \implies F\approx250+743.2\approx993.2\,\text{N}$ — **tension**.

**A7.** $A$'s weight $=50\,\text{N}$; $B$'s along-plane weight $=7g\sin35°\approx40.15\,\text{N}$. Since $50>40.15$, $A$ descends.
$50-T=5a$; $T-40.15=7a$. Adding: $9.85=12a \implies a\approx0.821\,\text{m}\,\text{s}^{-2}$; $T\approx40.15+7(0.821)\approx45.9\,\text{N}$.

**A8.** $R_B=7g\cos35°\approx57.34\,\text{N}$; friction $\approx0.15(57.34)\approx8.60\,\text{N}$. Check: $A$'s $50\,\text{N}$ vs. $B$'s $40.15+8.60\approx48.75\,\text{N}$: since $50>48.75$, $A$ still descends (only just).
$50-T=5a$; $T-40.15-8.60=7a \implies T-48.75=7a$. Adding: $50-48.75=12a \implies a\approx0.104\,\text{m}\,\text{s}^{-2}$; $T\approx50-5(0.104)\approx49.5\,\text{N}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q7, and Q8 cold (friction inside a connected-particle system, correctly identifying a thrust, and the full incline-plus-pulley synthesis — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 5 of 9 in Mechanics (Paper 4).** Next up: **Chapter 6 — General motion in a straight line**.
