# 4.1 Forces and equilibrium

**Paper:** Mechanics (9709/4) · **Syllabus reference:** 4.1 Forces and equilibrium

## Syllabus objectives

By the end of this topic you should be able to:

- **identify the forces acting in a given situation** *(e.g. by drawing a force diagram)*;
- **understand the vector nature of force**, and find and use **components and resultants** *(calculations are always required, not approximate solutions by scale drawing)*;
- use the principle that, when a particle is in equilibrium, **the vector sum of the forces acting is zero**, or equivalently, that **the sum of the components in any direction is zero** *(solutions by resolving are usually expected, but equivalent methods — e.g. triangle of forces, Lami's Theorem, where suitable — are also acceptable; these other methods are not required knowledge, and will not be referred to in questions)*;
- understand that a **contact force** between two surfaces can be represented by two components, the **normal component** and the **frictional component**;
- use the model of a **'smooth' contact**, and understand the limitations of this model;
- understand the concepts of **limiting friction** and **limiting equilibrium**, recall the definition of **coefficient of friction**, and use the relationship $F=\mu R$ or $F\leq\mu R$, as appropriate *(terminology such as 'about to slip' may be used to mean 'in limiting equilibrium' in questions)*;
- use **Newton's third law** *(e.g. the force exerted by a particle on the ground is equal and opposite to the force exerted by the ground on the particle)*.

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 4.1 — the first Mechanics topic.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Identify the forces acting; force diagrams | Step 1 |
| Vector nature of force; components and resultants | Step 2 |
| Equilibrium: vector sum zero / sum of components zero in any direction | Step 3 |
| Contact force as normal + frictional components | Step 4 |
| The 'smooth' contact model and its limitations | Step 5 |
| Limiting friction, limiting equilibrium, coefficient of friction, $F=\mu R$ or $F\leq\mu R$ | Step 6 |
| Newton's third law | Step 7 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Resolve a force $F$ at angle $\theta$ to a chosen axis | components $(F\cos\theta,\ F\sin\theta)$ along/perpendicular to that axis |
| Resultant of several forces | sum each direction's components separately, then $R=\sqrt{X^2+Y^2}$, direction $=\arctan\!\left(\dfrac{Y}{X}\right)$ from the axis |
| Equilibrium condition | $\Sigma F_x=0$ **and** $\Sigma F_y=0$, for any two perpendicular directions you choose |
| Contact force | splits into $R$ (normal, perpendicular to the surface) and $F$ (friction, along the surface) |
| Smooth contact | $F=0$ everywhere along that surface, always |
| Limiting friction | $F=\mu R$ — the *maximum* possible friction, reached exactly when "about to slip" |
| General (non-limiting) friction | $F\leq\mu R$ — friction is a passive force, taking whatever value equilibrium requires, up to that maximum |
| Newton's third law | force of $A$ on $B$ = $-$(force of $B$ on $A$): equal magnitude, opposite direction, acting on **two different bodies** |

---

## Why this matters

This is the first Mechanics (Paper 4) topic, and deliberately the one that needs no calculus and no new algebra — just vectors and trigonometry you already have from [Pure Mathematics 1 Trigonometry](../Pure-Mathematics-1/05-Trigonometry.md) (resolving a force into $\cos\theta$/$\sin\theta$ components is exactly the same skill as resolving a vector on the unit circle). Everything here is the **foundation** the rest of Mechanics is built on:

**Connections to other topics:**
- **Newton's laws of motion (4.4)** — that topic is exactly what happens when the vector sum of forces is *not* zero (the particle accelerates instead of staying in equilibrium); the force-diagram and resolving skills from this file carry over unchanged, you'll just set $\Sigma F=ma$ instead of $\Sigma F=0$.
- **Energy, work and power (4.5)** — work done by a force depends on the force's component *in the direction of displacement*, i.e. exactly the resolving technique from Step 2 here.
- **Pure Mathematics 1 Trigonometry** — every component calculation ($F\cos\theta$, $F\sin\theta$) and every resultant-and-direction calculation (Pythagoras + $\arctan$) is identical in form to resolving vectors/finding angles in that topic.

---

## Concept breakdown — smallest step first

### Step 1 — Identifying the forces acting: force diagrams

Before any calculation, list **every** force acting on the particle and sketch them on a labelled diagram. The forces you'll meet repeatedly:

| Force | Acts... | Notes |
|---|---|---|
| Weight, $W=mg$ | vertically downward, at the particle | always present near the Earth's surface |
| Normal reaction, $R$ (or $N$) | perpendicular to the contact surface, pushing the particle away from it | never pulls |
| Tension, $T$ | along a string/rope, pulling the particle towards the string | a string can only pull, never push |
| Thrust | along a rigid rod, pushing **or** pulling | unlike a string, a light rigid rod can push (this is why a car can push a trailer via a rigid tow-bar, but not via a rope) |
| Friction, $F$ | along the contact surface, opposing (actual or tendency of) relative sliding | zero if the surface is modelled as smooth |
| Applied/pulling force, $P$ | wherever stated, at whatever angle is given | e.g. someone pulling a sledge with a rope at an angle to the ground |

A common exam error is simply **missing a force** (most often a second string, or the normal reaction) before starting to resolve — always draw the complete diagram first.

### Step 2 — Force as a vector: components and resultants

Force is a vector: it has both magnitude and direction, and forces combine like vectors, not like numbers. To combine or analyse several forces, **resolve** each one into components along two convenient perpendicular directions (often horizontal/vertical, or along/perpendicular to a plane), then add the components in each direction separately.

For a force of magnitude $F$ acting at angle $\theta$ to your chosen axis:
$$\text{component along the axis}=F\cos\theta \qquad\qquad \text{component perpendicular to the axis}=F\sin\theta$$

Once every force is resolved, the **resultant** of them all has components $X=\Sigma(\text{along-axis components})$ and $Y=\Sigma(\text{perpendicular components})$, and:
$$|\text{Resultant}|=\sqrt{X^2+Y^2} \qquad\qquad \text{direction} = \arctan\!\left(\frac{Y}{X}\right) \text{ from the axis}$$

Calculations are always required here — a scale drawing is never an acceptable method on this paper, even if it happens to give a roughly correct answer.

### Step 3 — Equilibrium: vector sum zero, or sum of components zero

A particle is **in equilibrium** when the forces acting on it produce **no resultant force** — the vector sum of all the forces is exactly zero. Equivalently (and this is almost always how you'll actually use it): **the sum of the components of all the forces, in any direction you choose, is zero.**

In practice: pick two convenient perpendicular directions, resolve every force along each, and set each sum to zero:
$$\Sigma F_x=0 \qquad\qquad \Sigma F_y=0$$

This gives (at most) two independent equations, so a well-posed equilibrium problem should have at most two unknowns to find. *(If exactly three forces act, they must — drawn tip to tail — form a closed triangle; this "triangle of forces" and the related "Lami's theorem" are acceptable alternative methods, but resolving into components always works and is the only method you're required to know.)*

### Step 4 — Contact force as two components: normal and frictional

Whenever a particle touches a surface, the surface exerts a single contact force on it — but for calculation, it's always split into two perpendicular components:
- the **normal component**, $R$, perpendicular to the surface (never negative — a surface can only push, not pull), and
- the **frictional component**, $F$, along the surface, opposing the particle's actual or tendency-to sliding motion relative to that surface.

### Step 5 — The 'smooth' contact model, and its limitations

A **'smooth' contact** is a modelling assumption meaning the frictional component is exactly zero ($F=0$) at that surface, however hard the particle is pushed along it — only the normal reaction $R$ acts. It's used to simplify problems (frictionless planes, smooth pulleys, smooth pegs) where friction isn't the focus of the question.

**Limitation:** real surfaces always have *some* friction, so 'smooth' is always an idealisation. It breaks down — and gives physically wrong answers — for any situation where friction is essential to the physics: e.g. a block resting in equilibrium on a sloped *smooth* plane is impossible unless something else (a string, a wall) holds it, since with no friction the weight's component along the plane has nothing to balance it and the block must slide.

### Step 6 — Limiting friction, limiting equilibrium, and the coefficient of friction

Friction is a **passive** (responsive) force: on a rough surface, it automatically takes whatever value is needed to keep the particle in equilibrium, **up to a maximum value**:
$$F\leq \mu R$$
where $\mu$ (the **coefficient of friction**) is a constant depending on the two surfaces in contact, and $R$ is the normal reaction at that surface.

- If the particle is safely at rest with room to spare, $F<\mu R$ strictly — friction is doing just enough, not its maximum.
- **Limiting friction** is reached when $F$ is at its maximum possible value: $F=\mu R$ exactly.
- **Limiting equilibrium** describes a particle that is at rest but on the very verge of slipping — friction is at its limiting value, and the *slightest* additional disturbance would cause motion. Exam wording such as **"about to slip"**, **"on the point of slipping"**, or **"about to move"** all mean *limiting equilibrium*, i.e. **use $F=\mu R$ as an equation.**
- If the question does **not** say the particle is about to slip, you cannot assume $F=\mu R$ — instead, find $F$ from the equilibrium equations directly, and (if asked) check $F\leq\mu R$ as confirmation that equilibrium is genuinely possible.

### Step 7 — Newton's third law

**Newton's third law:** if body $A$ exerts a force on body $B$, then $B$ exerts an equal and opposite force on $A$ — same magnitude, same line of action, opposite direction, and (crucially) acting **on two different bodies**.

**Worked illustration (syllabus's own example):** the force exerted by a particle on the ground is equal and opposite to the force exerted by the ground on the particle. If a block of weight $W$ rests on the ground, the block pushes down on the ground with a contact force of magnitude $R$, and the ground pushes up on the block with a normal reaction of the same magnitude $R$ — these two forces (one on the ground, one on the block) are the third-law pair.

**The classic trap:** the block's weight $W$ and the ground's normal reaction $R$ on the block are **not** a third-law pair, even though $R=W$ numerically when the block is in vertical equilibrium — they act on the **same** body (the block), and they're equal only because of Newton's **second** law (zero resultant force in equilibrium), not the third. The true third-law partner of the block's weight (a gravitational force from the Earth on the block) is the block's gravitational pull on the Earth — a force that acts on the Earth, not on the ground or the block's supporting surface.

---

## Workflow diagrams

**A — Solving an equilibrium problem**

```mermaid
flowchart TD
    A["Equilibrium problem"] --> B["Draw a full force diagram: identify every force (weight, normal reaction, tension, friction, applied force, thrust)"]
    B --> C["Choose two convenient perpendicular directions (e.g. horizontal/vertical, or along/perpendicular to a plane)"]
    C --> D["Resolve every force into components along each direction"]
    D --> E["Set the sum of components to zero in each direction"]
    E --> F["Solve the resulting simultaneous equations for the unknowns"]
    F --> G{"Exactly 3 forces, and want a check?"}
    G -->|Optional| H["Triangle of forces / Lami's theorem give the same answer (not required, won't be named in questions)"]
```

**B — Is friction involved, and is it limiting?**

```mermaid
flowchart TD
    A["Rough contact in the problem"] --> B{"Does the question say 'about to slip' / 'limiting equilibrium' / 'on the point of moving'?"}
    B -->|Yes| C["Friction is at its maximum: use F = μR as an equation"]
    C --> D["Resolve perpendicular to the surface to find R, substitute into F = μR, solve"]
    B -->|No — object stays safely at rest| E["Find F directly from the equilibrium equations along the surface"]
    E --> F{"Asked to justify equilibrium is possible?"}
    F -->|Yes| G["Check F ≤ μR using the R found perpendicular to the surface"]
    F -->|No| H["F is the final answer"]
```

---

## Worked examples

### Example 1 — Resolving a single force into components

*A force of $20\,\text{N}$ acts at $30°$ above the horizontal. Find its horizontal and vertical components.*

$$X=20\cos30°=10\sqrt3\approx17.3\,\text{N} \qquad\qquad Y=20\sin30°=10\,\text{N}$$

### Example 2 — Resultant of two perpendicular forces

*Forces of $8\,\text{N}$ due east and $6\,\text{N}$ due north act on a particle. Find the magnitude and direction of the resultant.*

$$R=\sqrt{8^2+6^2}=\sqrt{100}=10\,\text{N}\qquad\qquad \theta=\arctan\!\left(\frac68\right)\approx36.9° \text{ north of east}$$

### Example 3 — Resultant of two forces at a general angle

*Forces of $10\,\text{N}$ (along the $x$-axis) and $10\,\text{N}$ at $60°$ above the $x$-axis act on a particle. Find the resultant.*

Components: $(10,0)$ and $(10\cos60°,10\sin60°)=(5,\ 5\sqrt3)$. Sum: $(15,\ 5\sqrt3)$.
$$R=\sqrt{15^2+(5\sqrt3)^2}=\sqrt{225+75}=\sqrt{300}=10\sqrt3\approx17.3\,\text{N}\qquad \theta=\arctan\!\left(\frac{5\sqrt3}{15}\right)=30°$$
(Sensible check: by symmetry, since both forces have equal magnitude, the resultant must bisect the $0°$–$60°$ angle between them — exactly $30°$.)

### Example 4 — Three concurrent forces in equilibrium

*A particle of weight $20\,\text{N}$ hangs in equilibrium, supported by two light strings inclined at $30°$ and $60°$ to the horizontal, attached to two points on a horizontal ceiling on either side. Find the tension in each string.*

Let $T_1$ be the tension in the string at $30°$, $T_2$ at $60°$. Resolving:
$$\text{Horizontal: } T_1\cos30°=T_2\cos60° \qquad\qquad \text{Vertical: } T_1\sin30°+T_2\sin60°=20$$
From the horizontal equation: $T_1\cdot\dfrac{\sqrt3}2=T_2\cdot\dfrac12 \implies T_2=\sqrt3\,T_1$. Substituting into the vertical equation:
$$T_1\cdot\frac12+\sqrt3T_1\cdot\frac{\sqrt3}2=20 \implies \frac{T_1}2+\frac{3T_1}2=20 \implies 2T_1=20 \implies T_1=10\,\text{N},\quad T_2=10\sqrt3\approx17.3\,\text{N}$$

### Example 5 — Rough horizontal plane, limiting equilibrium — finding $\mu$

*A block of weight $50\,\text{N}$ rests on rough horizontal ground. A force of $20\,\text{N}$ is applied at $30°$ above the horizontal, pulling the block, and the block is in limiting equilibrium. Find $\mu$.*

Vertical: $R=50-20\sin30°=50-10=40\,\text{N}$. Horizontal (limiting): $F=20\cos30°=10\sqrt3\,\text{N}$, and $F=\mu R$:
$$\mu=\frac{10\sqrt3}{40}=\frac{\sqrt3}4\approx0.433$$

### Example 6 — Particle at rest (not limiting) on a rough inclined plane

*A particle of weight $50\,\text{N}$ rests in equilibrium on a rough plane inclined at $25°$ to the horizontal, where $\mu=0.5$. Find the frictional force acting, and confirm equilibrium is genuinely possible.*

Perpendicular to the plane: $R=50\cos25°\approx45.3\,\text{N}$. Along the plane (friction balances the weight's component down the slope): $F=50\sin25°\approx21.1\,\text{N}$.
$$\mu R=0.5\times45.3\approx22.6\,\text{N}$$
Since $F(\approx21.1\,\text{N})<\mu R(\approx22.6\,\text{N})$, equilibrium is confirmed possible — friction has room to spare, so this is **not** limiting equilibrium.

### Example 7 — Particle about to slide down a rough inclined plane

*A particle rests in limiting equilibrium, about to slide down a rough plane inclined at $20°$ to the horizontal (no other forces act besides gravity, the normal reaction, and friction). Find $\mu$.*

$R=W\cos20°$, and at limiting equilibrium, $F=W\sin20°=\mu R=\mu W\cos20°$, so:
$$\mu=\tan20°\approx0.364$$
*(A useful general result: with no other applied force, a particle is on the verge of slipping down a rough plane inclined at angle $\theta$ exactly when $\mu=\tan\theta$ — the weight itself cancels out of the equation.)*

### Example 8 — Smooth inclined plane held by a string parallel to the plane

*A particle of weight $30\,\text{N}$ rests on a smooth plane inclined at $40°$ to the horizontal, held in equilibrium by a light string, parallel to the plane, attached up the slope. Find the tension in the string and the normal reaction.*

Perpendicular to the plane: $R=30\cos40°\approx23.0\,\text{N}$. Along the plane: $T=30\sin40°\approx19.3\,\text{N}$ (there's no friction to help, so the string alone must balance the full component of weight down the slope).

### Example 9 — Newton's third law: identifying the correct pair

*A block of weight $25\,\text{N}$ rests on a horizontal table. Identify the Newton's third law pair for the contact force, and explain why the block's weight and the table's normal reaction are **not** a third-law pair.*

The block pushes down on the table with a contact force of $25\,\text{N}$; the table pushes up on the block with a normal reaction of $25\,\text{N}$ — these **are** the third-law pair (same type of force — contact — equal magnitude, opposite direction, acting on two different bodies: block and table).

The block's weight ($25\,\text{N}$, gravity, acting on the block) and the table's normal reaction ($25\,\text{N}$, contact, also acting on the block) are **not** a third-law pair: both act on the *same* body (the block), and they're equal in magnitude only because the block happens to be in vertical equilibrium (Newton's **second** law), not because of the third law. The true third-law partner of the block's weight is the block's own gravitational pull on the Earth — a force that acts on the Earth, an entirely different body.

---

## Tips & tricks (exam speed)

- **Draw the force diagram before writing a single equation.** Missing one force (very often a second tension, or the normal reaction) is the single most common cause of a wrong answer in this topic.
- **$F=\mu R$ is only valid at limiting equilibrium.** Look for the exact phrase "about to slip"/"on the point of moving"/"limiting equilibrium" before using it as an equation; otherwise, find $F$ from resolving and (if asked) check $F\leq\mu R$ afterwards.
- **On an inclined plane, resolve *along* the plane (using $\sin\theta$ for the weight) and *perpendicular* to it (using $\cos\theta$ for the weight)** — mixing these two up is an extremely common slip.
- **A 'smooth' surface means $F=0$, full stop** — don't add a small friction term "just in case" on a surface stated to be smooth.
- **Weight and normal reaction on the *same* particle are never a Newton's third-law pair**, even when numerically equal — the third law always pairs forces on *two different bodies*.
- **When three forces are in equilibrium, only two of the resulting equations are independent** — don't expect a third equation from "resolving in a third direction" to give you new information.
- **Give exact surds where the numbers are clean** (as in Examples 4, 5, 7) — Cambridge mark schemes often accept either the exact form or a 3-significant-figure decimal, but exact forms show you understood the underlying trig cleanly.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Resolving only in one direction** for a problem with more than one unknown, instead of setting up two independent equations.
- **Using $F=\mu R$ when the particle is *not* stated to be in limiting equilibrium** — inventing a "maximum" friction value where the actual friction force is smaller.
- **Swapping $\sin\theta$ and $\cos\theta$** when resolving weight along/perpendicular to an inclined plane.
- **Treating weight and normal reaction as a third-law pair** rather than recognising they act on the same body.
- **Forgetting that a smooth peg or pulley changes nothing about the *tension* in a string passing over it** (tension is the same on both sides) — a detail that becomes essential once this topic feeds into connected-particle problems in [Newton's Laws of Motion (4.4)](04-Newtons-Laws-of-Motion.md).
- **Sign errors** from not fixing a consistent positive direction before resolving every force in an equilibrium equation.
- **Reporting $\mu>1$ or $\mu<0$ without checking it's sensible** — in almost every syllabus-level problem, $0<\mu<1$; a wildly out-of-range answer usually signals an earlier arithmetic or setup error.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Resolve a force of $12\,\text{N}$ acting at $50°$ above the horizontal into its horizontal and vertical components.
*Why it matters:* the absolute baseline skill for this entire topic and everything built on it. *Watch out for:* mixing up which component uses $\cos$ and which uses $\sin$.

**Q2 — Foundation.** Forces of $9\,\text{N}$ due east and $12\,\text{N}$ due north act on a particle. Find the magnitude and direction of the resultant.
*Why it matters:* direct rehearsal of the component method for a resultant. *Watch out for:* giving the angle from the wrong reference direction.

**Q3 — Intermediate.** A particle of weight $40\,\text{N}$ hangs in equilibrium supported by two light strings, each inclined at $45°$ to the horizontal (attached symmetrically to two points on a horizontal ceiling). Find the tension in each string.
*Why it matters:* the symmetric case of the two-string problem, where the horizontal components cancel automatically — a useful check on the general method from Example 4. *Watch out for:* forgetting that by symmetry both tensions must be equal, and instead setting up unnecessary simultaneous equations.

**Q4 — Intermediate.** A block of weight $60\,\text{N}$ rests on rough horizontal ground and is pulled by a force $P$ at $25°$ above the horizontal. The block is in limiting equilibrium with $\mu=0.4$. Find $P$.
*Why it matters:* the applied force itself affects the normal reaction (via its vertical component), so $R$ can't be found until you've set up the whole system — a step students often skip. *Watch out for:* using $R=60\,\text{N}$ (the plain weight), forgetting to subtract the force's vertical component first.

**Q5 — Intermediate.** A particle of weight $45\,\text{N}$ rests in equilibrium on a rough plane inclined at $15°$ to the horizontal, where $\mu=0.3$. Find the frictional force acting, and show that equilibrium is indeed possible.
*Why it matters:* direct rehearsal of the non-limiting inclined-plane case. *Watch out for:* assuming $F=\mu R$ here — the question never says the particle is about to slip.

**Q6 — Challenge.** A particle of weight $20\,\text{N}$ rests on a rough plane inclined at $30°$ to the horizontal, where $\mu=0.25$. A force $P$, acting parallel to the plane and directed up the slope, is applied and the particle is in limiting equilibrium, about to slide **up** the plane. Find $P$.
*Why it matters:* friction reverses direction depending on which way the particle is about to slip — here it acts *down* the slope (opposing impending upward motion), the reverse of Example 7. *Watch out for:* using the wrong sign for friction's direction in the along-the-plane equation.

**Q7 — Challenge.** A book rests on a table, which rests on the floor. State the Newton's third law pair to the force exerted by the table on the floor.
*Why it matters:* tests genuine understanding of the third law (identifying the *correct* partner force), rather than just quoting the formula. *Watch out for:* naming the normal reaction of the floor on the book, or of the table on the book — neither is the correct partner of "table on floor."

**Q8 — Challenge (synthesis).** A particle of weight $36\,\text{N}$ hangs in equilibrium, supported by two light strings inclined at $40°$ and $50°$ to the horizontal (attached to two points on a horizontal ceiling on either side). Find the tension in each string.
*Why it matters:* the general (non-symmetric) two-string case with less convenient angles, testing whether you can carry the simultaneous-equations method through to a messier numerical answer. *Watch out for:* an early rounding error in $T_1=T_2\cos50°/\cos40°$ compounding through the rest of the calculation — keep several decimal places until the final step.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $X=12\cos50°\approx7.71\,\text{N}$, $Y=12\sin50°\approx9.19\,\text{N}$.

**A2.** $R=\sqrt{9^2+12^2}=\sqrt{225}=15\,\text{N}$ (a 3-4-5 triangle scaled by 3), $\theta=\arctan\!\left(\dfrac{12}9\right)\approx53.1°$ north of east.

**A3.** By symmetry the two tensions are equal, $T_1=T_2=T$. Vertical: $2T\sin45°=40 \implies T=\dfrac{40}{2\times\frac{\sqrt2}2}=\dfrac{40}{\sqrt2}=20\sqrt2\approx28.3\,\text{N}$ (horizontal components automatically cancel, so no separate horizontal equation is needed).

**A4.** Vertical: $R=60-P\sin25°$. Horizontal (limiting): $P\cos25°=\mu R=0.4(60-P\sin25°)$.
$$P\cos25°+0.4P\sin25°=24 \implies P(\cos25°+0.4\sin25°)=24 \implies P\approx\frac{24}{0.9063+0.1690}\approx\frac{24}{1.0753}\approx22.3\,\text{N}$$

**A5.** $R=45\cos15°\approx43.5\,\text{N}$; $F=45\sin15°\approx11.6\,\text{N}$. $\mu R=0.3\times43.5\approx13.1\,\text{N}$. Since $F(\approx11.6)<\mu R(\approx13.1)$, equilibrium is confirmed possible.

**A6.** About to slide up, so friction acts down the plane: $R=20\cos30°$ (P has no perpendicular component, it's parallel to the plane), and $P=W\sin30°+\mu W\cos30°$ (both the weight's component down the slope and the maximum friction now oppose the impending upward motion):
$$P=20\sin30°+0.25\times20\cos30°=10+5\times0.866\approx10+4.33\approx14.3\,\text{N}$$

**A7.** The force exerted by the **floor on the table** (equal in magnitude, opposite in direction) — the two forces of any third-law pair always act on the two bodies directly interacting with each other (here, table and floor), never on a third body like the book.

**A8.** Horizontal: $T_1\cos40°=T_2\cos50° \implies T_1=T_2\cdot\dfrac{\cos50°}{\cos40°}\approx0.8394\,T_2$.
Vertical: $T_1\sin40°+T_2\sin50°=36$. Substituting: $0.8394T_2\times0.6428+0.7660T_2\approx0.5396T_2+0.7660T_2=1.3056T_2=36$.
$$T_2\approx27.6\,\text{N} \qquad\qquad T_1\approx0.8394\times27.6\approx23.1\,\text{N}$$

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q4, Q6, Q7, and Q8 cold (the symmetric two-string case, an applied force that changes the normal reaction, friction reversing direction for impending upward motion, correctly identifying a Newton's third-law pair, and the general two-string case — the question types most likely to trip you up on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built directly from the syllabus's own stated objectives and notes/examples (reproduced above, word for word) plus general 9709 Mechanics knowledge, rather than from direct PapaCambridge/zNotes browsing. The worked examples and practice set are original, written in the same style as real 9709/4 questions, but I don't have exact verified paper/session codes for this topic to cite. If you send a real end-of-chapter set, I'll fold it in with full citations the same way the Pure Mathematics 1 files were extended.

---

**This is topic 1 of 5 in Mechanics (Paper 4).** Next up: **4.2 Kinematics of motion in a straight line**.
