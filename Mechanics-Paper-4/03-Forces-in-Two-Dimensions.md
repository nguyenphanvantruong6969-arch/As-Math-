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

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- A force can be split into components using the idea that force is a vector and can be written as the sum of other vectors.
- The components are usually found in two perpendicular directions with the force as the hypotenuse of a right-angled triangle and the other two sides as components.
- Directions chosen are usually horizontally and vertically, parallel and perpendicular to a slope, or parallel and perpendicular to the direction of motion.
- Resolving perpendicular to an unknown force means the unknown will not appear in the equation.
- When the direction of acceleration is unknown it is normally best to find components of a resultant force and use them to find the direction and magnitude of the resultant.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Force as a sum of vectors | Replace any force $F$ at angle $\theta$ by $F\cos\theta$ (adjacent) and $F\sin\theta$ (opposite) | Step 1 |
| Perpendicular components | Draw the right-angled triangle; the angle you are given decides which side gets $\cos$ | Step 1, Sample Q1 |
| Choice of directions | Level ground → horizontal/vertical; slope → parallel/perpendicular to the slope; bearings → east/north | Steps 1, 4–5, Sample Q4, Q7 |
| Resolve perpendicular to the unknown | One equation, one unknown — eliminates the force you do not want | Sample Q2 |
| Unknown direction of acceleration | Sum $x$- and $y$-components → $R=\sqrt{X^2+Y^2}$, direction $\arctan(Y/X)$ → $a=R/m$ | Step 2, Sample Q4, Q15 |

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

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (16 questions in total).

### Type A — Equilibrium of concurrent forces

**Seen in:** Q1, Q2, Q5, Q16

**Spot it:** A particle or knot at rest (or constant velocity) under three or more forces at angles.

**Workflow**

1. Diagram with every angle marked
2. Pick two perpendicular directions — one perpendicular to an unwanted unknown
3. Sum of components = 0 in each direction
4. Solve the simultaneous equations
5. Angles: $\tan\theta$ from the ratio of components

**Trap:** Using $\sin$ where $\cos$ belongs: the side adjacent to the given angle takes $\cos$.

### Type B — Resultant of several forces

**Seen in:** Q4, Q7, Q15

**Spot it:** Forces given with bearings or angles; the question asks for the resultant or the acceleration and its direction.

**Workflow**

1. Resolve each force: east/north or $x$/$y$
2. Sum the components: $X$, $Y$
3. $R=\sqrt{X^2+Y^2}$
4. Direction: $\arctan(Y/X)$, placed in the right quadrant
5. $a=R/m$ if asked

**Trap:** Reporting the angle from the wrong reference line (a bearing is from north, clockwise).

### Type C — Horizontal surface, pull at an angle

**Seen in:** Q3, Q10

**Spot it:** Dragging or pulling along level ground with a rope or strap at an angle.

**Workflow**

1. Vertical: $R+P\sin\theta=mg$
2. Horizontal: $P\cos\theta-\text{resistance}=ma$
3. SUVAT if a speed or distance follows

**Trap:** Writing $R=mg$: the pull's vertical component lifts the body.

### Type D — Smooth slope

**Seen in:** Q6, Q8, Q9, Q11, Q12, Q13, Q14

**Spot it:** A body on an inclined plane with no friction.

**Workflow**

1. Resolve parallel and perpendicular to the slope
2. Weight components: $mg\sin\theta$ down the slope, $mg\cos\theta$ into it
3. Parallel: $F_{\text{net}}=ma$
4. Several stretches ⇒ one $a$ per stretch; carry $v$ across
5. SUVAT for time, speed or distance

**Trap:** Resolving the weight horizontally and vertically on a slope problem.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (16 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[Force diagram with every angle marked] --> B{Setting?}
    B -- level surface --> C[Resolve horizontally and vertically]
    B -- slope --> D[Resolve parallel and perpendicular to the slope]
    B -- bearings / plane --> E[Resolve east and north]
    C --> F{Equilibrium or motion?}
    D --> F
    E --> F
    F -- equilibrium --> G[Each component sum = 0; resolve perpendicular to an unwanted unknown]
    F -- motion, direction known --> H[Along motion: F_net = ma; perpendicular: sum = 0]
    F -- motion, direction unknown --> I[Resultant R = sqrt X^2+Y^2, angle = arctan Y/X, a = R/m]
```

### Sample Q1 — Three forces in equilibrium

Three forces act on a particle in equilibrium in the horizontal plane, as shown in the diagram: $11\,\text{N}$ acting to the left, $F$ acting vertically downwards (on the diagram) and $15\,\text{N}$ acting up and to the right at angle $\theta$ above the line of the $11\,\text{N}$ force. Find the size of the unknown force $F$ and the angle $\theta$.

**Workflow**
1. Resolve along the $11\,\text{N}$ line: $15\cos\theta=11$.
2. Resolve along the $F$ line: $F=15\sin\theta$ (or Pythagoras).

<details>
<summary>Worked solution</summary>

$\cos\theta=\tfrac{11}{15} \Rightarrow \theta\approx42.8^\circ$. $F=\sqrt{15^2-11^2}=\sqrt{104}\approx10.2\,\text{N}$.

</details>

### Sample Q2 — Resolve perpendicular to the unknown

Three forces act on a particle in equilibrium in the horizontal plane, as shown in the diagram: $44\,\text{N}$, $F$, and $30\,\text{N}$. The angle between the $44\,\text{N}$ force and $F$ is $150^\circ$, and the angle between $F$ and the $30\,\text{N}$ force is $\theta$. By resolving in a direction perpendicular to $F$, show that $\theta=47.2^\circ$ and find $F$.

**Workflow**
1. Perpendicular to $F$: the $44\,\text{N}$ component is $44\sin150^\circ$; the $30\,\text{N}$ component is $30\sin\theta$ (opposite senses) — $F$ does not appear.
2. Along $F$: $F+44\cos150^\circ+30\cos\theta=0$.

<details>
<summary>Worked solution</summary>

$44\sin150^\circ=30\sin\theta \Rightarrow \sin\theta=\tfrac{22}{30} \Rightarrow \theta=47.2^\circ$. ✓
$F=44\cos30^\circ-30\cos47.2^\circ=38.1-20.4\approx17.7\,\text{N}$.

</details>

### Sample Q3 — Dragging a suitcase

A girl is dragging a suitcase of mass $18\,\text{kg}$ on horizontal ground, using a strap. The strap is at $40^\circ$ to the horizontal. She pulls with a force of $15\,\text{N}$. There is air resistance of $5\,\text{N}$.

**a.** Find the magnitude of the normal contact force from the ground on the suitcase.

**b.** Find the acceleration of the suitcase.

**Workflow**
1. Vertical (no vertical motion): $R+15\sin40^\circ=mg$.
2. Horizontal: $15\cos40^\circ-5=18a$.

<details>
<summary>Worked solution</summary>

**a.** $R=180-15\sin40^\circ\approx170\,\text{N}$ (170.4 N).

**b.** $a=\dfrac{15\cos40^\circ-5}{18}\approx0.361\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q4 — Two ropes on bearings

Two people drag a car of mass $1200\,\text{kg}$ forward with ropes. One pulls with force $400\,\text{N}$ on a bearing of $005^\circ$. One pulls with force $360\,\text{N}$ on a bearing of $352^\circ$. Find the magnitude of the acceleration and its direction to the nearest $0.1^\circ$.

**Workflow**
1. East component $=F\sin(\text{bearing})$, north component $=F\cos(\text{bearing})$.
2. Sum; $R=\sqrt{E^2+N^2}$; $a=R/m$.
3. Bearing from $\arctan(E/N)$, placed in the correct quadrant.

<details>
<summary>Worked solution</summary>

$E=400\sin5^\circ+360\sin352^\circ=34.86-50.10=-15.24$; $N=400\cos5^\circ+360\cos352^\circ=398.48+356.50=754.97$.
$R\approx755.1\,\text{N}$, $a=\dfrac{755.1}{1200}\approx0.629\,\text{m}\,\text{s}^{-2}$, on a bearing of $360^\circ-1.2^\circ=358.8^\circ$.

</details>

### Sample Q5 — Boat held by a rope

A boat is in equilibrium held by a rope to the shore. The rope exerts a force $T$ at an angle $\theta$ from north (towards the east). The wind blows the boat with force $40\,\text{N}$ in a northwest direction. The current pushes it south with a force of $50\,\text{N}$. Show that $T\sin\theta=20\sqrt2$ and find an expression for $T\cos\theta$. Hence, show that $\tan\theta=\dfrac{8+10\sqrt2}{17}$ and find $\theta$ and $T$.

**Workflow**
1. East–west: $T\sin\theta=40\sin45^\circ$.
2. North–south: $T\cos\theta+40\cos45^\circ=50$.
3. Divide; rationalise the denominator.

<details>
<summary>Worked solution</summary>

$T\sin\theta=20\sqrt2$; $T\cos\theta=50-20\sqrt2$.
$\tan\theta=\dfrac{20\sqrt2}{50-20\sqrt2}=\dfrac{2\sqrt2}{5-2\sqrt2}\cdot\dfrac{5+2\sqrt2}{5+2\sqrt2}=\dfrac{10\sqrt2+8}{17}$. ✓
$\theta\approx52.5^\circ$, $T=\dfrac{20\sqrt2}{\sin\theta}\approx35.7\,\text{N}$.

</details>

### Sample Q6 — Car on a $5^\circ$ slope

A car of mass $300\,\text{kg}$ is on a slope, which is at an angle of $5^\circ$ to the horizontal. When it is pulled down the slope by a rope parallel to the slope with a force of $T$, it accelerates at $2\,\text{m}\,\text{s}^{-2}$. Find the acceleration of the car when it is pulled up the slope by a rope parallel to the slope with a force of $T$.

**Workflow**
1. Down the slope: $T+mg\sin5^\circ=m(2)$ → $T$.
2. Up the slope: $T-mg\sin5^\circ=ma$.

<details>
<summary>Worked solution</summary>

$T=600-3000\sin5^\circ\approx338.5\,\text{N}$; $a=\dfrac{338.5-261.5}{300}=2-20\sin5^\circ\approx0.257\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q7 — Strength competition *(Problem solving)*

Three boys are having a strength competition. They hold ropes attached to the same object of mass $10\,\text{kg}$. One pulls due north with force $32\,\text{N}$ and another pulls on a bearing of $200^\circ$ with force $45\,\text{N}$. The third wants to make the object accelerate due east and pulls with a force of $24\,\text{N}$.

**a.** Find the bearing at which the third boy should pull.

**b.** Find the resultant acceleration.

**Workflow**
1. "Accelerate due east" ⇒ the **north** components sum to zero → bearing of the third rope.
2. East components sum to the resultant → $a=R/m$.

<details>
<summary>Worked solution</summary>

**a.** North: $32+45\cos200^\circ+24\cos\varphi=0 \Rightarrow \cos\varphi=\dfrac{10.29}{24} \Rightarrow \varphi\approx064.6^\circ$.

**b.** East: $24\sin64.6^\circ+45\sin200^\circ=21.68-15.39=6.29\,\text{N}$ → $a\approx0.629\,\text{m}\,\text{s}^{-2}$ due east.

</details>

### Sample Q8 — Heaviest block she can drag

A girl can drag a stone block of mass $18\,\text{kg}$ up a slope at an angle of $13^\circ$ to the horizontal with an acceleration of $0.7\,\text{m}\,\text{s}^{-2}$. Assuming this is the maximum force she can exert to drag the block, find the mass of the heaviest stone block she would be able to drag up the slope.

**Workflow**
1. Her force (parallel to the slope, smooth slope): $P-18g\sin13^\circ=18(0.7)$.
2. Heaviest block: acceleration just zero, $P=Mg\sin13^\circ$.

<details>
<summary>Worked solution</summary>

$P=12.6+180\sin13^\circ\approx53.1\,\text{N}$; $M=\dfrac{53.1}{10\sin13^\circ}\approx23.6\,\text{kg}$.

</details>

### Sample Q9 — Box down a smooth slope

A box of mass $8\,\text{kg}$ is held at rest at the top of a slope $6\,\text{m}$ long at an angle of $12^\circ$ to the horizontal. Assume air resistance and friction are negligible.

**a.** The box is released. Find the time taken for the box to reach the bottom of the slope.

**b.** Instead, a boy pushes the box downwards with a force of $20\,\text{N}$ parallel to the slope. Find how much sooner the box reaches the bottom of the slope than under gravity alone.

**Workflow**
1. $a=g\sin12^\circ$ (mass cancels); $s=\tfrac12at^2$.
2. With the push: $a=g\sin12^\circ+\tfrac{20}8$; new time; subtract.

<details>
<summary>Worked solution</summary>

**a.** $a=2.079$; $t=\sqrt{\dfrac{12}{2.079}}\approx2.40\,\text{s}$.

**b.** $a=4.579$; $t=\sqrt{\dfrac{12}{4.579}}\approx1.62\,\text{s}$. Sooner by $\approx0.784\,\text{s}$.

</details>

### Sample Q10 — Sledge on a frozen lake *(Modelling)*

A girl is sitting on a sledge, which her friend drags across the horizontal surface of a frozen lake. The sledge is initially at rest and then the friend pulls on a rope at an angle of $35^\circ$ above the horizontal with a force of $8\,\text{N}$ for $2\,\text{m}$ before releasing the rope. The total mass of the girl and the sledge is $50\,\text{kg}$. There is air resistance of $2.4\,\text{N}$.

**a.** Find the speed of the sledge when the friend releases the rope.

**b.** What assumptions have been made to answer the question?

**c.** After the rope is released, air resistance causes the sledge to slow down until coming to rest. Find the total distance before the sledge comes to rest.

**Workflow**
1. Horizontal: $8\cos35^\circ-2.4=50a$; $v^2=2as$.
2. After release: deceleration $2.4/50$; stopping distance; add the $2\,\text{m}$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{6.553-2.4}{50}=0.0831$; $v^2=2(0.0831)(2)=0.332 \Rightarrow v\approx0.576\,\text{m}\,\text{s}^{-1}$.

**b.** Ice is frictionless; air resistance and pull are constant; the rope stays at $35^\circ$; the girl and sledge move together as a particle in a straight line.

**c.** Deceleration $0.048$; $s=\dfrac{0.332}{2(0.048)}\approx3.46\,\text{m}$. Total $\approx5.46\,\text{m}$.

</details>

### Sample Q11 — Stone dragged up a slope

In a test of strength competition, a competitor must get a $10\,\text{kg}$ stone as far as they can up a slope. The slope is at $10^\circ$ to the horizontal. The competitor can drag the stone for $5\,\text{m}$ from rest up the slope and then must release it. Frictional forces are to be considered negligible.

**a.** A competitor drags the stone with a rope at an angle of $16^\circ$ above the slope and a force of $65\,\text{N}$. Find the speed at which the stone is released.

**b.** Find how far the stone travels after being released before coming to rest.

**Workflow**
1. Parallel to slope: $65\cos16^\circ-mg\sin10^\circ=ma$; $v^2=2as$.
2. After release: deceleration $g\sin10^\circ$; $s=v^2/2a$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{62.48-17.36}{10}=4.51$; $v^2=2(4.51)(5)=45.1 \Rightarrow v\approx6.72\,\text{m}\,\text{s}^{-1}$.

**b.** $s=\dfrac{45.1}{2(1.736)}\approx13.0\,\text{m}$.

</details>

### Sample Q12 — Bobsleigh

The four athletes in a bobsleigh team start the race by running along the ice. They push for $40\,\text{m}$ on a horizontal track, providing an average horizontal force of $180\,\text{N}$ each. The total mass of the bobsleigh and the four athletes is $600\,\text{kg}$.

**a.** Find the speed at the end of the horizontal stretch of track.

The athletes then get into the bobsleigh. The track continues with a downhill stretch of length $1300\,\text{m}$ on a slope at an angle of $5^\circ$ to the horizontal. There is air resistance of $175\,\text{N}$.

**b.** Find the total time to complete the entire track.

**Workflow**
1. Horizontal phase: $a=\tfrac{720}{600}$; $v^2=2as$; $t=v/a$.
2. Downhill: $600g\sin5^\circ-175=600a$; $s=ut+\tfrac12at^2$ → quadratic in $t$.
3. Add the two times.

<details>
<summary>Worked solution</summary>

**a.** $a=1.2$; $v^2=96 \Rightarrow v\approx9.80\,\text{m}\,\text{s}^{-1}$ (time $8.16\,\text{s}$).

**b.** $a=\dfrac{522.9-175}{600}\approx0.580$; $1300=9.80t+0.290t^2 \Rightarrow t\approx52.2\,\text{s}$. Total $\approx60.3\,\text{s}$.

</details>

### Sample Q13 — Resistance from two light gates *(Proof)*

A ball of mass $m\,\text{kg}$ slides down a slope, which is at an angle of $\theta^\circ$ to the horizontal. It passes two light gates $x\,\text{m}$ apart. At the first gate, the speed of the ball is measured as $u\,\text{m}\,\text{s}^{-1}$, and at the second its speed is measured as $v\,\text{m}\,\text{s}^{-1}$. Assuming the resistance is constant, show the resistance force has a total size of $\dfrac m{2x}(2xg\sin\theta+u^2-v^2)$.

**Workflow**
1. $v^2=u^2+2ax$ → $a$.
2. $mg\sin\theta-F=ma$ → rearrange for $F$.

<details>
<summary>Worked solution</summary>

$a=\dfrac{v^2-u^2}{2x}$; $F=mg\sin\theta-\dfrac{m(v^2-u^2)}{2x}=\dfrac m{2x}(2xg\sin\theta+u^2-v^2)$. ✓

</details>

### Sample Q14 — Booster on a slope *(Proof)*

A car of mass $m\,\text{kg}$ is rolling down a slope of length $x\,\text{m}$, which is at an angle of $30^\circ$ to the horizontal. It has a booster that provides a force of $mg\,\text{N}$ over a distance of $1\,\text{m}$, which the driver sets off at a distance $s\,\text{m}$ after the car starts moving. Assuming the booster is used before the end of the slope, show that the speed at the bottom of the slope is given by $v^2=g(x+2)$ and deduce that the final speed is independent of when the booster is applied. (Note that if the booster were applied for a fixed time rather than a fixed distance this would not be true.)

**Workflow**
1. Three phases: $s$ at $a=\tfrac g2$; $1\,\text{m}$ at $a=\tfrac{3g}2$; $x-s-1$ at $a=\tfrac g2$.
2. Apply $v^2=u^2+2as$ to each phase in turn — each adds $2a\times\text{distance}$ to $v^2$.
3. Add: the $s$ terms cancel.

<details>
<summary>Worked solution</summary>

$v^2=2\cdot\tfrac g2\,s+2\cdot\tfrac{3g}2\cdot1+2\cdot\tfrac g2(x-s-1)=gs+3g+gx-gs-g=g(x+2)$. ✓
No $s$ appears, so the final speed does not depend on when the booster fires. (Over a fixed *time*, the distance covered — hence the gain in $v^2$ — would depend on the speed at that moment.)

</details>

### Sample Q15 — Resultant of three forces (9709/43/O/N/11 Q2)

Coplanar forces of magnitudes $58\,\text{N}$, $31\,\text{N}$ and $26\,\text{N}$ act at a point in the directions shown in the diagram: $58\,\text{N}$ vertically up, $31\,\text{N}$ horizontally to the right, and $26\,\text{N}$ at angle $\alpha$ below the $31\,\text{N}$ direction. Given that $\tan\alpha=\dfrac5{12}$, find the magnitude and direction of the resultant of the three forces. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q2 November 2011*

**Workflow**
1. $\tan\alpha=\tfrac5{12}$ ⇒ $\sin\alpha=\tfrac5{13}$, $\cos\alpha=\tfrac{12}{13}$ (5–12–13 triangle).
2. Sum components; magnitude and angle.

<details>
<summary>Worked solution</summary>

$X=31+26\cdot\tfrac{12}{13}=55$; $Y=58-26\cdot\tfrac5{13}=48$.
$R=\sqrt{55^2+48^2}=73\,\text{N}$, at $\arctan\tfrac{48}{55}\approx41.1^\circ$ above the direction of the $31\,\text{N}$ force.

</details>

### Sample Q16 — Particle on two strings (9709/43/O/N/13 Q3)

A particle $P$ of mass $1.05\,\text{kg}$ is attached to one end of each of two light inextensible strings, of lengths $2.6\,\text{m}$ and $1.25\,\text{m}$. The other ends of the strings are attached to fixed points $A$ and $B$, which are at the same horizontal level. $P$ hangs in equilibrium at a point $1\,\text{m}$ below the level of $A$ and $B$ (see diagram). Find the tensions in the strings. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q3 November 2013*

**Workflow**
1. Angles from the geometry: $AP$ has $\sin=\tfrac1{2.6}=\tfrac5{13}$; $BP$ has $\sin=\tfrac1{1.25}=\tfrac45$.
2. Horizontal: $T_A\cos\alpha=T_B\cos\beta$. Vertical: $T_A\sin\alpha+T_B\sin\beta=10.5$.
3. Solve simultaneously.

<details>
<summary>Worked solution</summary>

$\tfrac{12}{13}T_A=\tfrac35T_B \Rightarrow T_B=\tfrac{20}{13}T_A$.
$\tfrac5{13}T_A+\tfrac45\cdot\tfrac{20}{13}T_A=\tfrac{21}{13}T_A=10.5 \Rightarrow T_A=6.5\,\text{N}$, $T_B=10\,\text{N}$.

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

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 3 of 9 in Mechanics (Paper 4).** Next up: **Chapter 4 — Friction**.
