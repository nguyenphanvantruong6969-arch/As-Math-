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

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- Newton's third law states that for every action there is an equal and opposite reaction. This means that in every interaction there is a pair of forces that have the same magnitude, but which act in opposing directions.
- When a string passes over a *smooth* pulley, the magnitude of the tension is unchanged but the direction can change.
- Newton's second law can be applied to a system of connected objects, either to the entire system or to individual components of the system, provided they move with the *same acceleration* and in the *same direction*.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Newton's third law pairs | Tow-bar / string / contact forces appear on **both** bodies, equal and opposite; they cancel in the whole-system equation | Sample Q2, Q3 |
| Smooth pulley | Same tension $T$ on both sides; each particle gets its own $F=ma$ along its own direction of motion | Sample Q1, Q4–Q6 |
| System vs components | Whole system: internal forces cancel → $a$ quickly. Single particle: brings in $T$ (or $R$) | Sample Q1, Q8 |
| *(Implied)* After the string breaks / particle lands | The string goes slack: each particle is now on its own — new diagram, new $a$, carry the speed across | Sample Q4, Q6, Q9–Q12 |
| *(Implied)* Geometry of the string | Use the string length to find how far a particle can fall before it lands or reaches the pulley | Sample Q8, Q9, Q10 |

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

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (13 questions in total).

### Type A — Pulley system: find $a$ and $T$

**Seen in:** Q1, Q8, Q12

**Spot it:** Particles joined by a string over a smooth pulley, all moving together.

**Workflow**

1. Separate diagram for each particle
2. Whole system: driving forces − resisting forces = (total mass)$a$
3. One particle alone ⇒ tension
4. SUVAT for the distance, speed or time asked

**Trap:** Including the tension in the whole-system equation.

### Type B — Towing and stacked bodies

**Seen in:** Q2, Q3

**Spot it:** Car and trailer, crate on a platform, lift with a passenger.

**Workflow**

1. Whole system ⇒ $a$
2. The simpler body alone ⇒ tow-bar force or reaction
3. A negative value means the opposite type (thrust, not tension)

**Trap:** Forgetting the trailer's own resistance when isolating it.

### Type C — String breaks or particle lands

**Seen in:** Q4, Q5, Q6, Q9, Q10, Q11, Q13

**Spot it:** The string snaps, is cut, or the hanging particle reaches the ground.

**Workflow**

1. Geometry: string length ⇒ how far each particle can move
2. Phase 1 (connected): system $a$ ⇒ speed at the change
3. Phase 2: string slack ⇒ each particle moves alone
4. New $a$ for each particle (free fall, friction, $g\sin\theta$)
5. SUVAT for the extra distance, time or final speed

**Trap:** Keeping the tension in phase 2 after the string has gone slack.

### Type D — Pulley equilibrium and modelling

**Seen in:** Q7

**Spot it:** A pulley or knot that must stay still while the rope moves.

**Workflow**

1. Tension is the same throughout (smooth, light rope)
2. Moving masses ⇒ $a$ and $T$
3. Resolve at the still pulley: vertical components balance its weight
4. List the modelling assumptions

**Trap:** Using the angle to the horizontal where the vertical is needed.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (13 questions; Q13 is printed identically to Q11 in the source). The first screenshot in the chapter 5 folder actually showed friction Q16–Q17, which are filed under [Chapter 4](04-Friction.md). Each question has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[Separate force diagram for each particle] --> B[Choose + direction for each along its own motion]
    B --> C[Whole system: driving weight - resisting forces = total mass x a]
    C --> D[One particle: F = ma gives T or R]
    D --> E{Does something change? string breaks, particle lands}
    E -- yes --> F[Speed at that instant from SUVAT]
    F --> G[New diagrams: slack string, new a for each particle]
    G --> H[SUVAT again: extra distance, time, final speed]
    E -- no --> I[Answer]
    H --> I
```

### Sample Q1 — Box on a rough slope and hanging ball

A $10\,\text{m}$ long slope makes an angle $30^\circ$ with the horizontal. A box of mass $8\,\text{kg}$ is pulled up the slope by a rope that is parallel to the slope. The coefficient of friction between the box and the slope is $\tfrac1{\sqrt{12}}$. At the top of the slope, the rope passes over a smooth pulley. A ball of mass $12\,\text{kg}$ hangs from the other end of the rope. The ball is initially $2\,\text{m}$ above the ground. The system is released from rest.

**a.** Find how long it will take for the box to travel $1.5\,\text{m}$ up the slope. **[3]**

**b.** Find the tension in the rope. **[2]**

**Workflow**
1. Box: $R=80\cos30^\circ$, $F=\mu R$; weight component $80\sin30^\circ$.
2. System: $120-40-F=20a$.
3. $s=\tfrac12at^2$; then the ball alone: $120-T=12a$.

<details>
<summary>Worked solution</summary>

**a.** $F=\dfrac1{\sqrt{12}}\cdot40\sqrt3=20\,\text{N}$; $a=\dfrac{120-40-20}{20}=3$; $1.5=\tfrac12(3)t^2 \Rightarrow t=1\,\text{s}$.

**b.** $T=120-12(3)=84\,\text{N}$.

</details>

### Sample Q2 — Car towing a trailer

A car is travelling along a straight horizontal road. The car has mass $1800\,\text{kg}$ and is towing a trailer of mass $600\,\text{kg}$. Resistance forces are $30\,\text{N}$ on the car and $10\,\text{N}$ on the trailer. Find the size and type of force in the tow-bar:

**a.** when the driving force from the engine is $400\,\text{N}$ **[3]**

**b.** when the driving force from the engine is $20\,\text{N}$. **[2]**

**Workflow**
1. System: $D-40=2400a$.
2. Trailer alone: $T-10=600a$ (take $T$ as tension; a negative answer would mean thrust).

<details>
<summary>Worked solution</summary>

**a.** $a=0.15$; $T=10+90=100\,\text{N}$ — tension.

**b.** $a=-\tfrac1{120}$; $T=10-5=5\,\text{N}$ — still a tension (positive), although the system is decelerating.

</details>

### Sample Q3 — Crate on a platform being lowered

A crate of mass $15\,\text{kg}$ rests on a platform. The platform has mass $5\,\text{kg}$. It is lowered using a rope. The tension in the rope is $10\,\text{N}$.

**a.** Find the acceleration of the crate. **[2]**

**b.** Find the contact force between the platform and the crate. **[3]**

**Workflow**
1. System (down positive): $200-10=20a$.
2. Crate alone: $150-R=15a$.

<details>
<summary>Worked solution</summary>

**a.** $a=9.5\,\text{m}\,\text{s}^{-2}$ downwards.

**b.** $R=150-142.5=7.5\,\text{N}$.

</details>

### Sample Q4 — Particles over a pulley, then the string breaks

Particles $P$ and $Q$, of masses $0.6\,\text{kg}$ and $0.4\,\text{kg}$, respectively, are joined by a light inextensible string that passes over a small, smooth, fixed pulley. The particles are held at rest with the string taut and its straight parts vertical. Initially, both particles are $1.45\,\text{m}$ above the ground and $0.25\,\text{m}$ below the pulley. The system is released from rest.

**a.** Find the speed of $P$ when $Q$ reaches the pulley. **[4]**

**b.** The string then breaks and $P$ falls to the ground. Find the time from when the system is released to when $P$ hits the ground. **[4]**

**Workflow**
1. System: $6-4=1.0a$. $Q$ rises $0.25\,\text{m}$: $v^2=2as$, $t_1=v/a$.
2. $P$ is now $1.2\,\text{m}$ up, moving **down** at $v$; free fall: $s=ut+\tfrac12gt^2$.

<details>
<summary>Worked solution</summary>

**a.** $a=2$; $v^2=2(2)(0.25)=1 \Rightarrow v=1\,\text{m}\,\text{s}^{-1}$ ($t_1=0.5\,\text{s}$).

**b.** $1.2=t+5t^2 \Rightarrow 5t^2+t-1.2=0 \Rightarrow t=0.4\,\text{s}$. Total $=0.9\,\text{s}$.

</details>

### Sample Q5 — Smooth slope and hanging particle *(Problem solving)*

Particles $A$ and $B$, each of mass $0.5\,\text{kg}$, are attached to the ends of a light inextensible string. Particle $A$ is held on a smooth slope inclined at $30^\circ$ to the horizontal. The string passes over a small smooth pulley at the top of the slope and particle $B$ hangs vertically below the pulley. Particle $A$ is released and moves up the slope.

Particle $B$ hits the ground after $1.2\,\text{s}$. It then stays on the ground and particle $A$ travels further up the slope. Particle $A$ does not reach the pulley in the subsequent motion.

**a.** Find the acceleration of particle $A$ up the slope. **[3]**

**b.** *(Wording partly cut off in the source screenshot — it asks for a distance travelled by $A$; the natural reading is the total distance $A$ moves up the slope.)*

**Workflow**
1. System: $0.5g-0.5g\sin30^\circ=1.0a$.
2. After $1.2\,\text{s}$: speed and distance.
3. String slack: $A$ decelerates at $g\sin30^\circ$; extra distance $v^2/2a$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{5-2.5}{1}=2.5\,\text{m}\,\text{s}^{-2}$.

**b.** At $1.2\,\text{s}$: $v=3$, $s=1.8\,\text{m}$. Then $\dfrac{9}{2(5)}=0.9\,\text{m}$ more. Total $2.7\,\text{m}$ up the slope.

</details>

### Sample Q6 — Rough table, heavy hanging particle *(Problem solving)*

Particles $A$ and $B$, of masses $0.5\,\text{kg}$ and $2.5\,\text{kg}$, respectively, are attached to the ends of a light inextensible string. Particle $A$ is held on a rough horizontal surface with coefficient of friction $0.2$. The string passes over a small smooth pulley at the edge of the surface, at a distance $5\,\text{m}$ from particle $A$. Particle $B$ hangs vertically below the pulley. Particle $A$ is released and particle $B$ descends $1\,\text{m}$ to reach the ground. When particle $B$ reaches the ground, it stays there. Find the time taken from the start until particle $A$ comes to instantaneous rest. **[8]**

**Workflow**
1. System: $25-0.2(5)=3a$. After $1\,\text{m}$: $v$, $t_1$.
2. $A$ alone: deceleration $\mu g$; $t_2=v/(\mu g)$; check it doesn't pass the pulley.

<details>
<summary>Worked solution</summary>

$a=8$; $v^2=16 \Rightarrow v=4$, $t_1=0.5\,\text{s}$. Then deceleration $2$: $t_2=2\,\text{s}$, distance $4\,\text{m}$ — so $A$ comes to rest exactly at the pulley ($1+4=5\,\text{m}$). Total time $2.5\,\text{s}$.

</details>

### Sample Q7 — Three pulleys *(Modelling, Problem solving)*

A crate of mass $20\,\text{kg}$ is pulled vertically upwards using a rope that passes over a first pulley, under a second pulley and over a third pulley. At the other end of the rope there is a ball of mass $30\,\text{kg}$. Each pulley has mass $m\,\text{kg}$. The first and third pulleys are fixed at the same horizontal level and are $4\,\text{m}$ apart. The second pulley is an equal distance from the first and third pulleys and hangs at a distance $2\,\text{m}$ below them. It is not fixed, but it does not move.

**a.** What modelling assumptions need to be made? Which of these assumptions is unlikely to affect the equilibrium of the second pulley? **[3]**

**b.** Find the value of $m$. **[5]**

**Workflow**
1. Second pulley still ⇒ crate and ball have equal and opposite accelerations; same tension throughout (smooth pulleys).
2. Ball/crate system: $30g-20g=50a$; $T$ from the crate.
3. Second pulley: two rope segments at $45^\circ$ to the vertical (2 m across, 2 m down): $2T\cos45^\circ=mg$.

<details>
<summary>Worked solution</summary>

**a.** Rope light and inextensible; pulleys smooth and small; no air resistance; crate and ball are particles. Treating the crate and ball as particles (their size) does not affect the second pulley's equilibrium.

**b.** $a=2$; $T=20(10+2)=240\,\text{N}$. $2(240)\tfrac{\sqrt2}2=10m \Rightarrow m=24\sqrt2\approx33.9\,\text{kg}$.

</details>

### Sample Q8 — Particle on a table between two pulleys (9709/42/M/J/14 Q7)

A light inextensible string of length $5.28\,\text{m}$ has particles $A$ and $B$, of masses $0.25\,\text{kg}$ and $0.75\,\text{kg}$ respectively, attached to its ends. Another particle, $P$, of mass $0.5\,\text{kg}$, is attached to the mid-point of the string. Two small smooth pulleys $P_1$ and $P_2$ are fixed at opposite ends of a rough horizontal table of length $4\,\text{m}$ and height $1\,\text{m}$. The string passes over $P_1$ and $P_2$ with particle $A$ held at rest vertically below $P_1$, the string taut and $B$ hanging freely below $P_2$. Particle $P$ is in contact with the table halfway between $P_1$ and $P_2$ (see diagram). The coefficient of friction between $P$ and the table is $0.4$. Particle $A$ is released and the system starts to move with constant acceleration of magnitude $a\,\text{m}\,\text{s}^{-2}$. The tension in the part $AP$ of the string is $T_A\,\text{N}$ and the tension in the part $PB$ of the string is $T_B\,\text{N}$.

**a.** Find $T_A$ and $T_B$ in terms of $a$. **[3]**

**b.** Show, by considering the motion of $P$, that $a=2$. **[3]**

**c.** Find the speed of the particles immediately before $B$ reaches the floor. **[2]**

**d.** Find the deceleration of $P$ immediately after $B$ reaches the floor. **[2]**

*Cambridge International AS & A Level Mathematics 9709/42 Paper 4 Q7 June 2014*

**Workflow**
1. $A$ (up): $T_A-2.5=0.25a$. $B$ (down): $7.5-T_B=0.75a$.
2. $P$: $T_B-T_A-0.4(5)=0.5a$.
3. Geometry: each half of the string is $2.64\,\text{m}$; $2\,\text{m}$ lies on the table, so $B$ hangs $0.64\,\text{m}$ below the table top ⇒ $0.36\,\text{m}$ above the floor.
4. After $B$ lands: $PB$ slack; $P$ and $A$ decelerate together.

<details>
<summary>Worked solution</summary>

**a.** $T_A=2.5+0.25a$; $T_B=7.5-0.75a$.

**b.** $(7.5-0.75a)-(2.5+0.25a)-2=0.5a \Rightarrow 3=1.5a \Rightarrow a=2$. ✓

**c.** $v^2=2(2)(0.36)=1.44 \Rightarrow v=1.2\,\text{m}\,\text{s}^{-1}$.

**d.** $P+A$: $-(2+2.5)=0.75a \Rightarrow a=-6$: deceleration $6\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q9 — Does $A$ reach the pulley? *(Proof)*

Particles $A$ and $B$, of masses $0.5\,\text{kg}$ and $2.5\,\text{kg}$, respectively, are attached to the ends of a light inextensible string. Particle $A$ is held on a rough slope. The slope is inclined at $30^\circ$ to the horizontal and the coefficient of friction between the slope and particle $A$ is $0.3$. The string passes over a small smooth pulley at the top of the slope and particle $B$ hangs vertically below the pulley. The length of the slope is $4\,\text{m}$ and the length of the string is $3\,\text{m}$. Particle $B$ is $1\,\text{m}$ above the ground. Particle $A$ is released and moves up the slope. When particle $B$ reaches the ground the string is cut. Show that particle $A$ does not reach the pulley. **[11]**

**Workflow**
1. Geometry: the pulley is $4\sin30^\circ=2\,\text{m}$ above the ground; $B$ is $1\,\text{m}$ up ⇒ $1\,\text{m}$ of string hangs ⇒ $A$ starts $2\,\text{m}$ from the pulley.
2. System: $25-2.5-0.3(5\cos30^\circ)=3a$; $v^2$ after $1\,\text{m}$.
3. After the cut: $A$ decelerates at $g(\sin30^\circ+0.3\cos30^\circ)$; extra distance; compare the total with $2\,\text{m}$.

<details>
<summary>Worked solution</summary>

$F=1.299$; $a=\dfrac{25-2.5-1.299}3=7.067$; $v^2=14.13$.
Deceleration $=7.598$; extra distance $=\dfrac{14.13}{15.20}=0.930\,\text{m}$. Total $1.93\,\text{m}<2\,\text{m}$ ⇒ $A$ stops about $7\,\text{cm}$ short of the pulley. ✓

</details>

### Sample Q10 — Rough table: speed of $A$ at the pulley (9709/42/M/J/10 Q6)

Particles $A$ and $B$, of masses $0.2\,\text{kg}$ and $0.45\,\text{kg}$ respectively, are connected by a light inextensible string of length $2.8\,\text{m}$. The string passes over a small smooth pulley at the edge of a rough horizontal surface, which is $2\,\text{m}$ above the floor. Particle $A$ is held in contact with the surface at a distance of $2.1\,\text{m}$ from the pulley and particle $B$ hangs freely (see diagram). The coefficient of friction between $A$ and the surface is $0.3$. Particle $A$ is released and the system begins to move.

**a.** Find the acceleration of the particles and show that the speed of $B$ immediately before it hits the floor is $3.95\,\text{m}\,\text{s}^{-1}$, correct to 3 significant figures. **[7]**

**b.** Given that $B$ remains on the floor, find the speed with which $A$ reaches the pulley. **[4]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q6 June 2010*

**Workflow**
1. Geometry: hanging part $=2.8-2.1=0.7\,\text{m}$ ⇒ $B$ is $1.3\,\text{m}$ above the floor.
2. System: $4.5-0.3(2)=0.65a$; $v^2=2a(1.3)$.
3. $A$ alone for the last $0.8\,\text{m}$: deceleration $0.3g$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{3.9}{0.65}=6\,\text{m}\,\text{s}^{-2}$; $v^2=2(6)(1.3)=15.6 \Rightarrow v=3.95\,\text{m}\,\text{s}^{-1}$. ✓

**b.** $v^2=15.6-2(3)(0.8)=10.8 \Rightarrow v\approx3.29\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q11 — String breaks after 0.25 s (9709/41/M/J/15 Q7)

Particles $A$ and $B$, of masses $0.3\,\text{kg}$ and $0.7\,\text{kg}$ respectively, are attached to the ends of a light inextensible string. Particle $A$ is held at rest on a rough horizontal table with the string passing over a smooth pulley fixed at the edge of the table. The coefficient of friction between $A$ and the table is $0.2$. Particle $B$ hangs vertically below the pulley at a height of $0.5\,\text{m}$ above the floor (see diagram). The system is released from rest and $0.25\,\text{s}$ later the string breaks. $A$ does not reach the pulley in the subsequent motion. Find

**a.** the speed of $B$ immediately before it hits the floor, **[9]**

**b.** the total distance travelled by $A$. **[3]**

*Cambridge International AS & A Level Mathematics 9709/41 Paper 4 Q7 June 2015*

**Workflow**
1. System: $7-0.2(3)=1.0a$; after $0.25\,\text{s}$: $v$ and distance.
2. $B$ then falls freely from $0.5-s$ with initial speed $v$.
3. $A$ decelerates at $\mu g$ until rest.

<details>
<summary>Worked solution</summary>

**a.** $a=6.4$; at $0.25\,\text{s}$: $v=1.6$, $s=0.2\,\text{m}$. $B$ falls $0.3\,\text{m}$: $v^2=2.56+2(10)(0.3)=8.56 \Rightarrow v\approx2.93\,\text{m}\,\text{s}^{-1}$.

**b.** $A$: extra $\dfrac{1.6^2}{2(2)}=0.64\,\text{m}$. Total $0.84\,\text{m}$.

</details>

### Sample Q12 — Slope, two pulleys and a box on the ground *(Problem solving)*

A slope is inclined at $30^\circ$ to the horizontal. A small box $A$, of mass $2\,\text{kg}$, is held on the slope. Box $A$ is attached to one end of a light inextensible string. The string passes over a small smooth pulley, $P_1$, fixed at the top of the slope and then passes under a small smooth pulley, $P_2$, fixed near ground level. The other end of the string is attached to a small box $B$, of mass $2\,\text{kg}$, at rest on the ground. The ground is horizontal and the portion of the string between pulley $P_2$ and box $B$ is horizontal (see diagram). The coefficient of friction between box $A$ and the slope is $0.2$ and the coefficient of friction between box $B$ and the ground is $\mu$.

The distance from the bottom of the slope to $A$ is $1\,\text{m}$ and the distance from pulley $P_2$ to $B$ is $0.6\,\text{m}$. Box $A$ is released and the system begins to move. It takes $1\,\text{s}$ for box $B$ to reach pulley $P_2$.

**a.** Find the speed of box $B$ just before it hits the pulley. **[2]**

**b.** Show that the tension in the string is $4.14\,\text{N}$, to 3 significant figures. **[3]**

**c.** Find the value of $\mu$. **[3]**

**d.** When box $B$ hits the pulley, the string breaks. Find the speed of box $A$ just before it reaches the bottom of the slope. **[6]**

**Workflow**
1. $s=0.6$, $t=1$, $u=0$ ⇒ $a$, then $v$.
2. $A$ (down the slope): $20\sin30^\circ-0.2(20\cos30^\circ)-T=2a$.
3. $B$: $T-\mu(20)=2a$.
4. After the break: $A$ alone, $a=g(\sin30^\circ-0.2\cos30^\circ)$ over the remaining $0.4\,\text{m}$.

<details>
<summary>Worked solution</summary>

**a.** $0.6=\tfrac12a \Rightarrow a=1.2$; $v=1.2\,\text{m}\,\text{s}^{-1}$.

**b.** $T=10-3.464-2.4=4.136\approx4.14\,\text{N}$. ✓

**c.** $4.136-20\mu=2.4 \Rightarrow \mu\approx0.0868$.

**d.** $a=10(0.5-0.1732)=3.268$; $v^2=1.44+2(3.268)(0.4)=4.054 \Rightarrow v\approx2.01\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q13 — (repeat of Q11 in the source)

The source screenshot for Question 13 prints exactly the same question as Q11 (9709/41/M/J/15 Q7: $A$ $0.3\,\text{kg}$ on a table with $\mu=0.2$, $B$ $0.7\,\text{kg}$ hanging $0.5\,\text{m}$ above the floor, string breaks after $0.25\,\text{s}$). Use it as a **timed re-attempt**: cover Q11's solution and aim to finish both parts in under 9 minutes.

**Workflow** — as Q11.

<details>
<summary>Answers</summary>

**a.** $\approx2.93\,\text{m}\,\text{s}^{-1}$. **b.** $0.84\,\text{m}$.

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

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 5 of 9 in Mechanics (Paper 4).** Next up: **Chapter 6 — General motion in a straight line**.
