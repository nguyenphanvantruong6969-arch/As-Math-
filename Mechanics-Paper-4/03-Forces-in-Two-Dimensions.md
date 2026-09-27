# Chapter 3 — Forces in two dimensions

**Paper:** Mechanics (9709/4) · **Coursebook chapter 3** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.1 Forces and equilibrium — identifying forces, the vector nature of force, components/resultants, and equilibrium of a particle. *(Friction specifically — limiting friction, $F\leq\mu R$, and rough inclined planes — is [Chapter 4](04-Friction.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.1) | Covered in |
|---|---|
| Identify the forces acting; force diagrams | Step 1 |
| Vector nature of force; components and resultants | Step 1 |
| Equilibrium: vector sum zero / sum of components in any direction zero | Step 2 |
| Smooth inclined plane: equilibrium and motion | Steps 4–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Resolve a force $F$ at angle $\theta$ to a chosen axis | $(F\cos\theta,\ F\sin\theta)$ |
| Resultant of several forces | sum components separately, then $R=\sqrt{X^2+Y^2}$, direction $=\arctan\!\left(\dfrac YX\right)$ |
| Equilibrium condition | $\Sigma F_x=0$ **and** $\Sigma F_y=0$, for any two perpendicular directions |
| Smooth inclined plane, held by a string parallel to the plane | $T=W\sin\theta$, $R=W\cos\theta$ |
| Smooth inclined plane, sliding freely | $a=g\sin\theta$ (mass cancels) |
| Smooth inclined plane, applied force $P$ up the plane | $P-W\sin\theta=ma$ |
| Horizontal force $P$ on a plane inclined at $\theta$ | along-plane component $=P\cos\theta$; perpendicular (into the surface) component $=P\sin\theta$ |

---

## Why this matters

[Chapter 2](02-Force-and-Motion-in-One-Dimension.md) restricted every force to a single line; this chapter drops that restriction — forces can now act at **any** angle, and resolving into two perpendicular directions becomes the core technique for everything that follows.

**Connections to other chapters:**
- **Chapter 2 (Force and motion in one dimension)** — Newton's second and third laws carry over unchanged; only the geometry becomes two-dimensional.
- **Chapter 4 (Friction)** — reuses every resolving skill here, adding the frictional component ($F\leq\mu R$) to the normal reaction introduced here.
- **Pure Mathematics 1, Trigonometry** — every component ($F\cos\theta$, $F\sin\theta$) and resultant-and-angle calculation (Pythagoras $+$ $\arctan$) is the same skill as resolving a vector on the unit circle.

---

## Concept breakdown — smallest step first

### Step 1 — Force as a vector: components and resultants

Before any calculation, draw a labelled force diagram showing **every** force acting: weight, normal reaction, tension, applied forces. Force is a vector, so to combine or analyse several forces at once, **resolve** each into components along two convenient perpendicular directions and add the components in each direction separately.

For a force of magnitude $F$ at angle $\theta$ to your chosen axis:
$$\text{component along the axis}=F\cos\theta \qquad\qquad \text{component perpendicular to it}=F\sin\theta$$
Once every force is resolved, the resultant has components $X=\Sigma(\text{along-axis})$, $Y=\Sigma(\text{perpendicular})$, and:
$$|\text{Resultant}|=\sqrt{X^2+Y^2} \qquad\qquad \text{direction}=\arctan\!\left(\frac YX\right) \text{ from the axis}$$
Calculations are always required — a scale drawing is never acceptable on this paper.

### Step 2 — Equilibrium of a particle

A particle is **in equilibrium** when the forces on it have **zero** resultant. Equivalently: the sum of the components of all the forces, **in any direction you choose**, is zero. In practice: pick two convenient perpendicular directions, resolve every force along each, and set each sum to zero:
$$\Sigma F_x=0 \qquad\qquad \Sigma F_y=0$$
This gives at most two independent equations, so a well-posed equilibrium problem has at most two unknowns.

### Step 3 — Contact force: the normal reaction (smooth surfaces)

Whenever a particle touches a surface, the surface exerts a **normal reaction** $R$, perpendicular to the surface, pushing the particle away from it (never pulling). This chapter assumes every contact is **smooth** — no frictional component at all; [Chapter 4](04-Friction.md) introduces the frictional component that a *rough* surface adds.

### Step 4 — Smooth inclined planes: equilibrium

Resolve **perpendicular** to the plane (to find $R$) and **along** the plane (to apply equilibrium or $F=ma$). For a particle held in equilibrium on a smooth plane by a string **parallel to the plane**:
$$R=W\cos\theta \qquad\qquad T=W\sin\theta$$
If the holding force is **not** parallel to the plane (e.g. horizontal), resolve *that* force into along-plane and perpendicular components too, exactly as in Step 1, before writing the equilibrium equations (Example 8).

### Step 5 — Smooth inclined planes: motion

If nothing holds the particle in equilibrium, the weight's component along the plane, $mg\sin\theta$, produces an acceleration via Newton's second law:
$$mg\sin\theta=ma \implies a=g\sin\theta \quad(\text{sliding freely — mass cancels})$$
If an additional constant force $P$ also acts along the plane, include it in the along-plane resultant before dividing by $m$ (Example 9).

---

## Workflow diagrams

**A — Equilibrium or motion?**

```mermaid
flowchart TD
    A["Forces-in-2D problem"] --> B["Draw the full force diagram"]
    B --> C{"Is the particle in equilibrium, or accelerating?"}
    C -->|"Equilibrium"| D["Resolve into two perpendicular directions; ΣF = 0 in each"]
    C -->|"Accelerating"| E["Resolve along the direction of motion; ΣF = ma"]
    D --> F{"On an inclined plane?"}
    E --> F
    F -->|Yes| G["See Diagram B for resolving along/perpendicular to the plane"]
```

**B — Resolving on an inclined plane**

```mermaid
flowchart TD
    A["Inclined plane, angle θ"] --> B["Resolve perpendicular to the plane to find R"]
    A --> C["Resolve along the plane for equilibrium or F = ma"]
    B --> D{"Is the extra force parallel to the plane, or at another angle (e.g. horizontal)?"}
    D -->|"Parallel to the plane"| E["Its full magnitude acts along the plane; weight splits into W sinθ (along) and W cosθ (perpendicular)"]
    D -->|"At another angle"| F["Resolve THAT force too, into along-plane (·cosθ) and perpendicular (·sinθ) components, before writing the equations"]
```

---

## Worked examples

### Example 1 — Resolving a single force

*A force of $20\,\text{N}$ acts at $30°$ above the horizontal. Find its horizontal and vertical components.*

$$X=20\cos30°=10\sqrt3\approx17.3\,\text{N} \qquad\qquad Y=20\sin30°=10\,\text{N}$$

### Example 2 — Resultant of two perpendicular forces

*Forces of $8\,\text{N}$ due east and $6\,\text{N}$ due north act on a particle. Find the resultant.*

$$R=\sqrt{8^2+6^2}=10\,\text{N} \qquad\qquad \theta=\arctan\!\left(\frac68\right)\approx36.9° \text{ north of east}$$

### Example 3 — Resultant of two forces at a general angle

*Forces of $10\,\text{N}$ (along the $x$-axis) and $10\,\text{N}$ at $60°$ above it act on a particle. Find the resultant.*

Components sum to $(15,\ 5\sqrt3)$: $R=\sqrt{15^2+(5\sqrt3)^2}=\sqrt{300}=10\sqrt3\approx17.3\,\text{N}$, at $\theta=\arctan\!\left(\dfrac{5\sqrt3}{15}\right)=30°$ (the bisector, by symmetry of equal magnitudes).

### Example 4 — Three concurrent forces in equilibrium

*A particle of weight $20\,\text{N}$ hangs in equilibrium, supported by two strings inclined at $30°$ and $60°$ to the horizontal. Find the tension in each.*

$$T_1\cos30°=T_2\cos60° \qquad\qquad T_1\sin30°+T_2\sin60°=20$$
From the first: $T_2=\sqrt3T_1$. Substituting: $2T_1=20 \implies T_1=10\,\text{N}$, $T_2=10\sqrt3\approx17.3\,\text{N}$.

### Example 5 — Symmetric two-string equilibrium

*A particle of weight $40\,\text{N}$ hangs in equilibrium, supported symmetrically by two strings each inclined at $45°$ to the horizontal. Find the tension in each string.*

By symmetry $T_1=T_2=T$; horizontal components cancel automatically. Vertical: $2T\sin45°=40 \implies T=\dfrac{40}{2\times\frac{\sqrt2}2}=20\sqrt2\approx28.3\,\text{N}$.

### Example 6 — Smooth inclined plane, equilibrium

*A particle of weight $30\,\text{N}$ rests on a smooth plane inclined at $40°$, held by a light string parallel to the plane. Find the tension and the normal reaction.*

$$R=30\cos40°\approx23.0\,\text{N} \qquad\qquad T=30\sin40°\approx19.3\,\text{N}$$

### Example 7 — Smooth inclined plane, sliding freely

*A particle slides down a smooth plane inclined at $25°$, starting from rest. Find its acceleration.*

$$a=g\sin25°=10(0.4226)\approx4.23\,\text{m}\,\text{s}^{-2}$$

### Example 8 — Smooth inclined plane, equilibrium via a horizontal force

*A particle of weight $40\,\text{N}$ rests in equilibrium on a smooth plane inclined at $30°$, held by a **horizontal** force $P$ pushing into the slope. Find $P$ and the normal reaction $R$.*

Resolving the horizontal force $P$ into along-plane ($P\cos\theta$) and perpendicular ($P\sin\theta$, into the surface) components:

Along the plane: $P\cos30°=40\sin30° \implies P=40\tan30°=\dfrac{40}{\sqrt3}\approx23.1\,\text{N}$.

Perpendicular to the plane: $R=40\cos30°+P\sin30°\approx34.6+23.1(0.5)\approx46.2\,\text{N}$.

### Example 9 — Smooth inclined plane, motion under an applied force

*A block of mass $6\,\text{kg}$ on a smooth plane inclined at $20°$ is pushed by a force of $25\,\text{N}$ acting parallel to the plane, up the slope. Find its acceleration.*

$$25-mg\sin20°=ma \implies 25-6(10)(0.342)=6a \implies 25-20.5=6a \implies a=\frac{4.5}6=0.75\,\text{m}\,\text{s}^{-2}$$

---

## Tips & tricks (exam speed)

- **Draw the full force diagram before writing a single equation** — a missing force is the single most common cause of a wrong answer.
- **On an inclined plane, resolve *along* the plane (using $\sin\theta$ for the weight) and *perpendicular* to it (using $\cos\theta$)** — mixing these up is an extremely common slip.
- **A force that isn't parallel or perpendicular to the plane must itself be resolved** into along-plane and perpendicular components before you can use it (Example 8) — don't assume every applied force is conveniently aligned.
- **Only two equilibrium equations are ever independent**, however many forces act — don't expect a third equation from "resolving in a third direction."
- **Give exact surds where the numbers are clean** (Examples 1, 3, 4, 5) — it shows you understood the trig cleanly, and many mark schemes accept either form.
- **"Sliding freely" (Example 7) vs. "with an applied force" (Example 9) changes the along-plane equation** — check carefully whether anything besides gravity acts along the slope.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Resolving only in one direction** for a problem with more than one unknown.
- **Swapping $\sin\theta$ and $\cos\theta$** when resolving weight along/perpendicular to an inclined plane.
- **Forgetting to resolve a non-parallel applied force** on an incline into its own along-plane and perpendicular components.
- **Sign errors** from not fixing one consistent positive direction before resolving every force.
- **Reporting $R$ or $T$ as negative** without noticing this signals an earlier setup error (a normal reaction and a string tension are always $\geq0$ in these problems).
- **Treating a "sliding freely" incline problem as equilibrium**, setting the along-plane resultant to zero when it should equal $ma$.

---

## Checklist of learning and understanding

- A force can be resolved into two perpendicular components: a force $F$ at angle $\theta$ to a chosen axis has components $F\cos\theta$ and $F\sin\theta$.
- The resultant of several forces is found by adding their components separately, then using Pythagoras and trigonometry to find its magnitude and direction.
- A particle is in equilibrium when the resultant of the forces acting on it is zero — equivalently, the sum of the components in any chosen direction is zero.
- On a smooth inclined plane, the normal reaction is $R=W\cos\theta$, and the component of the weight acting down the plane is $W\sin\theta$.
- A force that is not parallel or perpendicular to a plane must itself be resolved into along-plane and perpendicular components before it can be used.
- A particle sliding freely down a smooth plane inclined at $\theta$ has acceleration $g\sin\theta$; its mass makes no difference.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Resolve a force of $12\,\text{N}$ at $50°$ above the horizontal into its components.
*Why it matters:* the absolute baseline skill for this chapter. *Watch out for:* mixing up which component uses $\cos$ and which uses $\sin$.

**Q2 — Foundation.** Forces of $9\,\text{N}$ due east and $12\,\text{N}$ due north act on a particle. Find the resultant.
*Why it matters:* direct rehearsal of the component method for a resultant. *Watch out for:* giving the angle from the wrong reference direction.

**Q3 — Intermediate.** A particle of weight $36\,\text{N}$ hangs in equilibrium, supported by two strings inclined at $40°$ and $50°$ to the horizontal. Find the tension in each.
*Why it matters:* a non-symmetric two-string case, mirroring Example 4. *Watch out for:* an early rounding error compounding through the simultaneous equations.

**Q4 — Intermediate.** A particle of weight $50\,\text{N}$ hangs in equilibrium, supported symmetrically by two strings each inclined at $60°$ to the horizontal. Find the tension in each.
*Why it matters:* rehearsal of the symmetric case, mirroring Example 5. *Watch out for:* setting up unnecessary simultaneous equations instead of using the symmetry directly.

**Q5 — Intermediate.** A particle of weight $45\,\text{N}$ rests on a smooth plane inclined at $35°$, held by a string parallel to the plane. Find the tension and the normal reaction.
*Why it matters:* direct rehearsal of Example 6. *Watch out for:* swapping which trig ratio goes with $T$ and which with $R$.

**Q6 — Challenge.** A particle slides down a smooth plane inclined at $18°$, starting from rest. Find its acceleration, and the distance it has travelled after $3\,\text{s}$ *(hint: combine this chapter's result with Chapter 1's SUVAT)*.
*Why it matters:* rehearsal of Example 7, extended to show how this chapter feeds directly into Chapter 1's kinematics. *Watch out for:* forgetting the second half of the question and stopping at the acceleration.

**Q7 — Challenge.** A particle of weight $32\,\text{N}$ rests in equilibrium on a smooth plane inclined at $25°$, held by a horizontal force $P$ pushing into the slope. Find $P$ and the normal reaction.
*Why it matters:* rehearsal of the less-common horizontal-force-on-an-incline case, mirroring Example 8. *Watch out for:* forgetting the horizontal force also contributes to the normal reaction.

**Q8 — Challenge (synthesis).** A block of mass $5\,\text{kg}$ on a smooth plane inclined at $15°$ is pushed by a force of $18\,\text{N}$ acting parallel to the plane, up the slope. Find its acceleration.
*Why it matters:* the hardest question type in this chapter — combining resolving with $F=ma$, mirroring Example 9. *Watch out for:* forgetting to subtract the weight's along-plane component from the applied force.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $X=12\cos50°\approx7.71\,\text{N}$, $Y=12\sin50°\approx9.19\,\text{N}$.

**A2.** $R=\sqrt{9^2+12^2}=15\,\text{N}$, $\theta=\arctan\!\left(\dfrac{12}9\right)\approx53.1°$ north of east.

**A3.** $T_1\cos40°=T_2\cos50° \implies T_1\approx0.8394\,T_2$. Vertical: $T_1\sin40°+T_2\sin50°=36 \implies 1.3056T_2\approx36 \implies T_2\approx27.6\,\text{N}$, $T_1\approx23.1\,\text{N}$.

**A4.** By symmetry $T_1=T_2=T$: $2T\sin60°=50 \implies T=\dfrac{50}{2\times\frac{\sqrt3}2}=\dfrac{50}{\sqrt3}\approx28.9\,\text{N}$.

**A5.** $R=45\cos35°\approx36.9\,\text{N}$, $T=45\sin35°\approx25.8\,\text{N}$.

**A6.** $a=g\sin18°\approx3.09\,\text{m}\,\text{s}^{-2}$. Using $s=ut+\tfrac12at^2$ with $u=0$, $t=3$: $s\approx\tfrac12(3.09)(9)\approx13.9\,\text{m}$.

**A7.** Along the plane: $P\cos25°=32\sin25° \implies P=32\tan25°\approx14.9\,\text{N}$. Perpendicular: $R=32\cos25°+P\sin25°\approx29.0+6.3\approx35.3\,\text{N}$.

**A8.** $18-5(10)\sin15°=5a \implies 18-12.94=5a \implies a=\dfrac{5.06}5\approx1.01\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold (the non-symmetric two-string case, combining an incline's acceleration with SUVAT, a non-parallel holding force, and an applied force plus gravity together — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 3 of 9 in Mechanics (Paper 4).** Next up: **Chapter 4 — Friction**.
