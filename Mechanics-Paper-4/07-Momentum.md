# Chapter 7 — Momentum

**Paper:** Mechanics (9709/4) · **Coursebook chapter 7** (of 9) · **Cambridge 9709 syllabus reference:** 4.3 Momentum, in full.

## Syllabus objectives

By the end of this chapter you should be able to:

- use the definition of **linear momentum** and show understanding of its **vector nature** *(for motion in one dimension only)*;
- use **conservation of linear momentum** to solve problems that may be modelled as the **direct impact of two bodies** *(including direct impact of two bodies where the bodies coalesce on impact; knowledge of impulse and the coefficient of restitution is not required)*.

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 4.3 — the shortest of the five Mechanics syllabus sub-sections, with just these two objectives, though it gets a full chapter to itself in the coursebook.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Definition of linear momentum; its vector nature (1D) | Step 1 |
| Conservation of linear momentum; direct impact of two bodies, including bodies that coalesce | Steps 2–3 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Linear momentum | $p=mv$ — a **vector**; in one dimension, its sign shows direction |
| Conservation of momentum (isolated system) | total momentum before impact $=$ total momentum after impact |
| Two bodies collide and **separate** | $m_1u_1+m_2u_2=m_1v_1+m_2v_2$ — the question must supply enough extra information (e.g. one final velocity) to pin down both unknowns |
| Two bodies collide and **coalesce** (stick together) | $m_1u_1+m_2u_2=(m_1+m_2)v$ — a single common velocity $v$ after impact |
| Reading the sign of an answer | positive $=$ moving in the chosen positive direction; **negative $=$ that body has reversed direction** |

---

## Why this matters

Momentum is a short topic (just two syllabus bullets), but it's really a direct consequence of ideas you've already built: it's built on the same **signed-vector convention for velocity** as [Chapter 1](01-Velocity-and-Acceleration.md), and conservation of momentum itself follows from **Newton's third law** ([Chapter 2, Step 1](02-Force-and-Motion-in-One-Dimension.md#step-1--newtons-three-laws-of-motion)) — during a collision, the force each body exerts on the other is equal and opposite at every instant, so (informally) their effects on the total momentum of the *system* cancel out exactly, leaving the total unchanged.

**Connections to other chapters:**
- **Chapter 1 (Velocity and acceleration)** — momentum uses exactly the same signed velocity convention: fix a positive direction, and a negative value means "the other way."
- **Chapter 2 (Force and motion in one dimension)** — conservation of momentum is a consequence of Newton's third law: the two colliding bodies exert equal-and-opposite forces on each other throughout the (very short) impact.
- **Chapters 2, 4, 5 (Newton's second law and its applications)** — those chapters formalise $F=ma$ for individual bodies; momentum conservation is what you get when you apply that to *both* colliding bodies at once and let the internal forces cancel.

---

## Concept breakdown — smallest step first

### Step 1 — The definition of linear momentum, and its vector nature

The **linear momentum** of a body of mass $m$ moving with velocity $v$ is:
$$p=mv$$
Since velocity is a vector, so is momentum — in the one-dimensional problems on this syllabus, that simply means momentum carries a **sign**: fix a positive direction, and a body moving the other way has *negative* momentum, even though its mass and speed are both positive numbers.

### Step 2 — Conservation of linear momentum

**Principle:** for an isolated system (no external horizontal force acting during the collision — e.g. no friction, no outside push), the **total momentum immediately before** an impact equals the **total momentum immediately after** it:
$$\Sigma(\text{momentum before})=\Sigma(\text{momentum after})$$
This holds for the *system as a whole* — individual bodies can gain or lose momentum during the collision (that's precisely what a collision does), but the sum across all bodies involved is unchanged.

### Step 3 — Direct impact: coalescing vs. separating bodies

For **two** bodies, masses $m_1,m_2$, with velocities $u_1,u_2$ immediately before impact and $v_1,v_2$ immediately after, conservation of momentum gives:
$$m_1u_1+m_2u_2=m_1v_1+m_2v_2$$

**If the bodies coalesce** (stick together and move as one afterwards — the syllabus explicitly includes this case), there's only **one** unknown final velocity $v$, and the equation simplifies to:
$$m_1u_1+m_2u_2=(m_1+m_2)v$$
— always solvable directly, since it has exactly one unknown.

**If the bodies separate** (rebound off each other, each with its own final velocity), the single conservation equation has **two** unknowns ($v_1$ and $v_2$) — one equation can't determine both. On a syllabus that *did* require the coefficient of restitution, a second equation would come from that; **this syllabus explicitly does not require it**, so instead, every separating-collision question here will simply **give you one of the two final velocities directly** (or an equivalent piece of information, like a stated ratio), so that conservation of momentum alone lets you solve for the other.

### Step 4 — Sign convention, and interpreting a reversed direction

Always fix a positive direction **before** substituting any numbers — a body moving in the *opposite* direction to your chosen positive one enters the equation with a **negative** velocity, both before and after impact. If a calculated final velocity comes out with the **opposite sign** to that body's velocity before the collision, that body has **reversed direction** — a real and common outcome (e.g. a light ball bouncing back off a much heavier, initially stationary one).

---

## Workflow diagrams

**A — Solving a direct-impact momentum problem**

```mermaid
flowchart TD
    A["Direct impact of two bodies"] --> B["Fix a positive direction; write every given velocity with the correct sign"]
    B --> C{"Do the bodies coalesce (stick together) on impact?"}
    C -->|Yes| D["m1u1 + m2u2 = (m1+m2)v — one unknown, solve directly"]
    C -->|No — they separate| E["m1u1 + m2u2 = m1v1 + m2v2 — two unknowns"]
    E --> F["Use the extra information the question gives (one final velocity, or a stated relationship) to reduce to one unknown"]
    F --> G["Solve for the remaining unknown velocity"]
    D --> H["Interpret the sign of each final velocity: negative means that body has reversed direction"]
    G --> H
```

---

## Worked examples

### Example 1 — The definition and vector nature of momentum

*A ball of mass $0.5\,\text{kg}$ moves at $6\,\text{m}\,\text{s}^{-1}$. Find its momentum. It is then brought to rest and rebounds, moving at $4\,\text{m}\,\text{s}^{-1}$ in the opposite direction. Find its momentum in this second case.*

$$p_1=0.5\times6=3\,\text{kg}\,\text{m}\,\text{s}^{-1}$$
Taking the original direction as positive, the rebound velocity is $-4\,\text{m}\,\text{s}^{-1}$:
$$p_2=0.5\times(-4)=-2\,\text{kg}\,\text{m}\,\text{s}^{-1}$$
(the negative sign shows the momentum is now directed the opposite way).

### Example 2 — Coalescing bodies, one initially at rest

*A trolley of mass $3\,\text{kg}$ moving at $4\,\text{m}\,\text{s}^{-1}$ collides with a stationary trolley of mass $2\,\text{kg}$, and they couple together. Find their common velocity immediately after the collision.*

$$3\times4+2\times0=(3+2)v \implies 12=5v \implies v=2.4\,\text{m}\,\text{s}^{-1}$$

### Example 3 — Coalescing bodies, both moving in the same direction

*A car of mass $800\,\text{kg}$ moving at $20\,\text{m}\,\text{s}^{-1}$ collides with a car of mass $1200\,\text{kg}$ moving at $5\,\text{m}\,\text{s}^{-1}$ in the same direction just ahead of it, and the two lock together on impact. Find their common velocity immediately after the collision.*

$$800\times20+1200\times5=(800+1200)v \implies 16000+6000=2000v \implies v=\frac{22000}{2000}=11\,\text{m}\,\text{s}^{-1}$$

### Example 4 — Coalescing bodies moving towards each other

*A particle of mass $4\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides head-on with a particle of mass $6\,\text{kg}$ moving at $2\,\text{m}\,\text{s}^{-1}$ in the opposite direction, and they coalesce. Find their common velocity after impact, stating its direction.*

Taking the $4\,\text{kg}$ particle's original direction as positive, the $6\,\text{kg}$ particle's velocity is $-2\,\text{m}\,\text{s}^{-1}$:
$$4\times6+6\times(-2)=(4+6)v \implies 24-12=10v \implies v=1.2\,\text{m}\,\text{s}^{-1}$$
Positive, so the combined mass moves at $1.2\,\text{m}\,\text{s}^{-1}$ in the direction the $4\,\text{kg}$ particle was originally travelling.

### Example 5 — Separating bodies, one final velocity given

*A ball of mass $2\,\text{kg}$ moving at $5\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $3\,\text{kg}$. After the collision, the $2\,\text{kg}$ ball continues in the same direction at $1\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $3\,\text{kg}$ ball after the collision.*

$$2\times5+3\times0=2\times1+3v_2 \implies 10=2+3v_2 \implies v_2=\frac83\approx2.67\,\text{m}\,\text{s}^{-1}$$

### Example 6 — Separating bodies, with a direction reversal

*A ball of mass $1\,\text{kg}$ moving at $8\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $4\,\text{kg}$. After the collision, the $1\,\text{kg}$ ball rebounds, reversing direction, with speed $2\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $4\,\text{kg}$ ball after the collision.*

Taking the $1\,\text{kg}$ ball's original direction as positive, its velocity after rebounding is $-2\,\text{m}\,\text{s}^{-1}$:
$$1\times8+4\times0=1\times(-2)+4v_2 \implies 8=-2+4v_2 \implies 4v_2=10 \implies v_2=2.5\,\text{m}\,\text{s}^{-1}$$
Positive — the heavier ball moves off in the direction the light ball originally travelled, while the light ball bounces back, exactly as expected physically.

### Example 7 — Two bodies moving towards each other, separating, with a reversal

*Particles $A$ (mass $3\,\text{kg}$, velocity $5\,\text{m}\,\text{s}^{-1}$) and $B$ (mass $2\,\text{kg}$, velocity $4\,\text{m}\,\text{s}^{-1}$ in the opposite direction) collide directly. After the collision, $A$'s velocity is $1\,\text{m}\,\text{s}^{-1}$ in its original direction. Find $B$'s velocity after the collision, and state whether $B$ has reversed direction.*

Taking $A$'s original direction as positive, $B$'s velocity before impact is $-4\,\text{m}\,\text{s}^{-1}$:
$$3\times5+2\times(-4)=3\times1+2v_B \implies 15-8=3+2v_B \implies 7-3=2v_B \implies v_B=2\,\text{m}\,\text{s}^{-1}$$
$B$'s velocity has changed from $-4\,\text{m}\,\text{s}^{-1}$ to $+2\,\text{m}\,\text{s}^{-1}$ — the sign has flipped, so **yes, $B$ has reversed direction**, now moving the same way as $A$.

---

## Tips & tricks (exam speed)

- **Fix a positive direction and write down every velocity's sign before touching the conservation equation** — a missed negative sign for a body moving "the other way" is the single most common error in this topic.
- **"Coalesce" means one final unknown, not two** — spot this word (or "stick together," "move as one," "couple") immediately, since it changes which form of the equation you need.
- **If the bodies separate, expect the question to hand you one final velocity directly** — this syllabus never requires the coefficient of restitution, so don't go looking for a "missing" second equation; the extra information you need is always stated.
- **A negative final velocity is a real, meaningful result** — it means that body has bounced back the way it came; don't "correct" it to a positive number.
- **Momentum, not kinetic energy, is what's conserved here** — this syllabus does not require you to check or use energy conservation in collisions (many real collisions are inelastic, i.e. lose kinetic energy, even while total momentum is exactly conserved).
- **Double-check every mass is paired with its own correct velocity** — with two bodies and (often) four different numbers in a question, transposing a mass with the wrong velocity is an easy slip.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Forgetting the sign of a velocity** for a body moving opposite to the chosen positive direction, especially when it isn't the "first" body named in the question.
- **Using $m_1u_1+m_2u_2=m_1v_1+m_2v_2$ with two unknowns** when the bodies actually coalesce, instead of the simpler single-unknown equation.
- **Assuming an extra equation from the coefficient of restitution**, which is explicitly not required knowledge on this syllabus — the needed extra information will always be given directly in the question.
- **Reporting a magnitude only, dropping a negative sign**, when a body has in fact reversed direction after the collision.
- **Mixing up which mass moves at which velocity** when substituting into the conservation equation.
- **Treating momentum as automatically conserved for a single body** — conservation applies to the *system* (both bodies together), not to either body individually.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- A body of mass $m\,\text{kg}$ moving with speed $v\,\text{m}\,\text{s}^{-1}$ has momentum given by $mv$.
- Momentum is conserved in impacts. The total momentum is constant.
- $m_1u_1+m_2u_2=m_1v_1+m_2v_2$

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Momentum $=mv$ | Convert grams to kg; give momentum a **sign** by fixing a positive direction first | Sample Q6, Q8, Q11 |
| Conservation in impacts | Total momentum before $=$ total after, for every collision, coalescence or separation (e.g. a coupling breaking) | Sample Q1–Q3 |
| $m_1u_1+m_2u_2=m_1v_1+m_2v_2$ | Substitute *signed* velocities; an unknown velocity that comes out negative has reversed | Sample Q4, Q5, Q7 |
| *(Implied)* Momentum absorbed by a wall/floor | $=$ change in the ball's momentum $=m(v_{\text{after}}-v_{\text{before}})$ with signs | Sample Q10, Q11 |
| *(Implied)* "No further collisions" | Order the particles along the line: each must be no faster (in the positive direction) than the one in front of it | Sample Q9, Q12 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A ball of mass $0.8\,\text{kg}$ moves at $10\,\text{m}\,\text{s}^{-1}$. Find its momentum. It is then brought to rest and rebounds at $3\,\text{m}\,\text{s}^{-1}$ in the opposite direction. Find its new momentum.
*Why it matters:* the absolute baseline skill — computing signed momentum. *Watch out for:* dropping the negative sign on the rebound velocity.

**Q2 — Foundation.** A trolley of mass $5\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides with a stationary trolley of mass $3\,\text{kg}$, and they couple together. Find their common velocity after the collision.
*Why it matters:* direct rehearsal of the single-unknown coalescing case. *Watch out for:* dividing by the wrong mass (using $5\,\text{kg}$ instead of the combined $8\,\text{kg}$).

**Q3 — Intermediate.** A car of mass $1000\,\text{kg}$ moving at $18\,\text{m}\,\text{s}^{-1}$ collides with a car of mass $500\,\text{kg}$ moving at $3\,\text{m}\,\text{s}^{-1}$ in the same direction just ahead, and the two lock together. Find their common velocity immediately after the collision.
*Why it matters:* rehearsal of the coalescing case with both bodies moving, mirroring Example 3. *Watch out for:* adding the masses incorrectly when dividing.

**Q4 — Intermediate.** A particle of mass $5\,\text{kg}$ moving at $4\,\text{m}\,\text{s}^{-1}$ collides head-on with a particle of mass $3\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ in the opposite direction, and they coalesce. Find their common velocity after impact, stating its direction.
*Why it matters:* rehearsal of the coalescing case with bodies approaching from opposite directions, mirroring Example 4. *Watch out for:* forgetting to give the $6\,\text{m}\,\text{s}^{-1}$ particle a negative sign.

**Q5 — Intermediate.** A ball of mass $4\,\text{kg}$ moving at $9\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $2\,\text{kg}$. After the collision, the $4\,\text{kg}$ ball continues in the same direction at $5\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $2\,\text{kg}$ ball after the collision.
*Why it matters:* direct rehearsal of the separating case with a given final velocity. *Watch out for:* substituting the given final velocity for the wrong ball.

**Q6 — Challenge.** A ball of mass $2\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $8\,\text{kg}$. After the collision, the $2\,\text{kg}$ ball rebounds, reversing direction, with speed $1.5\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $8\,\text{kg}$ ball after the collision.
*Why it matters:* rehearsal of the direction-reversal case, mirroring Example 6, with a bigger mass ratio. *Watch out for:* forgetting the negative sign on the rebounding ball's final velocity before substituting.

**Q7 — Challenge (synthesis).** Particles $P$ (mass $6\,\text{kg}$, velocity $3\,\text{m}\,\text{s}^{-1}$) and $Q$ (mass $4\,\text{kg}$, velocity $5\,\text{m}\,\text{s}^{-1}$ in the opposite direction) collide directly. After the collision, $P$'s velocity is $0.5\,\text{m}\,\text{s}^{-1}$, still in its original direction. Find $Q$'s velocity after the collision, and state whether $Q$ has reversed direction.
*Why it matters:* the hardest question type in this chapter — combining an opposite-direction approach with a possible reversal, mirroring Example 7. *Watch out for:* comparing $Q$'s final velocity's sign to its *original* sign to correctly decide whether a reversal occurred.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $p_1=0.8\times10=8\,\text{kg}\,\text{m}\,\text{s}^{-1}$. Rebound velocity $=-3\,\text{m}\,\text{s}^{-1}$: $p_2=0.8\times(-3)=-2.4\,\text{kg}\,\text{m}\,\text{s}^{-1}$.

**A2.** $5\times6+3\times0=(5+3)v \implies 30=8v \implies v=3.75\,\text{m}\,\text{s}^{-1}$.

**A3.** $1000\times18+500\times3=(1000+500)v \implies 18000+1500=1500v \implies v=\dfrac{19500}{1500}=13\,\text{m}\,\text{s}^{-1}$.

**A4.** Taking the $5\,\text{kg}$ particle's direction as positive, the $3\,\text{kg}$ particle's velocity is $-6\,\text{m}\,\text{s}^{-1}$:
$$5\times4+3\times(-6)=(5+3)v \implies 20-18=8v \implies v=0.25\,\text{m}\,\text{s}^{-1}$$
Positive, so the combined mass moves at $0.25\,\text{m}\,\text{s}^{-1}$ in the direction the $5\,\text{kg}$ particle was originally travelling.

**A5.** $4\times9+2\times0=4\times5+2v_2 \implies 36=20+2v_2 \implies v_2=8\,\text{m}\,\text{s}^{-1}$.

**A6.** Rebound velocity of the $2\,\text{kg}$ ball is $-1.5\,\text{m}\,\text{s}^{-1}$:
$$2\times6+8\times0=2\times(-1.5)+8v_2 \implies 12=-3+8v_2 \implies 8v_2=15 \implies v_2=1.875\,\text{m}\,\text{s}^{-1}$$

**A7.** Taking $P$'s direction as positive, $Q$'s velocity before impact is $-5\,\text{m}\,\text{s}^{-1}$:
$$6\times3+4\times(-5)=6\times0.5+4v_Q \implies 18-20=3+4v_Q \implies -2-3=4v_Q \implies v_Q=-1.25\,\text{m}\,\text{s}^{-1}$$
$Q$'s velocity was $-5\,\text{m}\,\text{s}^{-1}$ before and $-1.25\,\text{m}\,\text{s}^{-1}$ after — the sign is **unchanged**, so $Q$ has **not** reversed direction; it has simply slowed down while continuing the same way.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 5 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Single collision, one unknown

**Seen in:** Q1, Q4, Q6, Q7

**Spot it:** Two bodies, one collision, one unknown velocity or mass.

**Workflow**

1. Sketch before/after; fix the positive direction
2. Write every velocity with its sign
3. Total momentum before = after
4. Solve; a negative answer means the direction reversed

**Trap:** Leaving a velocity positive when the body moves the other way.

### Type B — Coalescence and separation

**Seen in:** Q2, Q3

**Spot it:** Bodies join and move as one, or one body splits (coupling breaks).

**Workflow**

1. Coalescence: one common velocity after
2. Separation: one common velocity before
3. Conserve momentum
4. Kinematics afterwards if asked

**Trap:** Using only one body's mass for the combined particle.

### Type C — Collision with an extra condition

**Seen in:** Q5

**Spot it:** 'Same speed but opposite directions', or a given speed ratio.

**Workflow**

1. Write the unknown speeds in terms of one letter
2. Choose directions the bodies can physically take
3. Conserve momentum; solve
4. Reject any sign case that breaks a condition

**Trap:** Giving both bodies the same sign after a head-on collision.

### Type D — Momentum with falls, bounces and walls

**Seen in:** Q8, Q10, Q11

**Spot it:** A collision happens mid-flight, or a ball hits a floor or wall.

**Workflow**

1. SUVAT to the moment of impact
2. Momentum absorbed by a wall/floor = $m(v_{\text{after}}-v_{\text{before}})$ with signs
3. Conserve momentum between two balls
4. SUVAT again after the impact

**Trap:** Subtracting speeds instead of adding when the ball reverses.

### Type E — Several collisions; no further impacts

**Seen in:** Q9, Q12

**Spot it:** A chain of collisions and a question about ranges or 'no further collisions'.

**Workflow**

1. Take the collisions in time order
2. Momentum equation for each, using the given conditions
3. Test both sign cases where a speed is given
4. No further impacts ⇒ each body no faster than the one ahead
5. Turn those conditions into inequalities

**Trap:** Forgetting the condition that the first collision must actually lead to the second.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (12 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[Sketch before and after; fix + direction] --> B[Write every velocity with its sign; unknowns as +v]
    B --> C[Total momentum before = total momentum after]
    C --> D{Extra condition given?}
    D -- coalesce --> E[One common velocity after]
    D -- speed ratio / same speed --> F[Decide directions; test each sign case]
    D -- none --> G[Solve for the unknown]
    E --> H{Further motion?}
    F --> H
    G --> H
    H -- yes --> I[SUVAT / F = ma between impacts]
    H -- no more impacts? --> J[Check ordering: rear particle not faster than the one ahead]
```

### Sample Q1 — Simple collision

Particle $A$ moves across a smooth horizontal surface in a straight line. Particle $A$ has mass $4\,\text{kg}$ and speed $3\,\text{m}\,\text{s}^{-1}$. Particle $B$, which has mass $6\,\text{kg}$, is at rest on the surface. Particle $A$ collides with particle $B$. After the collision $A$ is at rest and $B$ moves away from $A$ with speed $u\,\text{m}\,\text{s}^{-1}$. Find the value of $u$. **[3]**

**Workflow** — conservation of momentum, one unknown.

<details>
<summary>Worked solution</summary>

$4(3)=6u \Rightarrow u=2$.

</details>

### Sample Q2 — Coalescence, head-on

Two particles, $A$ and $B$, have masses of $3\,\text{kg}$ and $2\,\text{kg}$, respectively. They are moving along a straight horizontal line towards each other. Each particle is moving with a speed of $4\,\text{m}\,\text{s}^{-1}$ when they collide. The particles coalesce to form a single particle. Find the speed of the combined particle. **[3]**

**Workflow**
1. $A$'s direction positive: $B$'s velocity is $-4$.
2. $3(4)+2(-4)=5v$.

<details>
<summary>Worked solution</summary>

$v=\dfrac{12-8}5=0.8\,\text{m}\,\text{s}^{-1}$ in $A$'s original direction.

</details>

### Sample Q3 — Train coupling breaks

A train consists of a locomotive, of $40\,000\,\text{kg}$, pulling four coaches, each of mass $50\,000\,\text{kg}$. The train is travelling at $5\,\text{m}\,\text{s}^{-1}$ along a straight horizontal line when the coupling between the second and third coaches breaks. The locomotive and the first two coaches continue at $7\,\text{m}\,\text{s}^{-1}$. The rear two coaches then decelerate at a constant rate to come to rest after travelling $100\,\text{m}$. Work out how long it takes from when the coupling breaks to when the rear two coaches come to rest. **[4]**

**Workflow**
1. Separation is the reverse of coalescence: momentum still conserved.
2. Rear coaches' speed $v$; then $s=\tfrac12(u+v)t$ with final speed $0$.

<details>
<summary>Worked solution</summary>

$240\,000(5)=140\,000(7)+100\,000v \Rightarrow v=2.2\,\text{m}\,\text{s}^{-1}$.
$100=\tfrac12(2.2)t \Rightarrow t\approx90.9\,\text{s}$.

</details>

### Sample Q4 — Moving apart after impact

Particle $A$ has mass $4\,\text{kg}$. It moves with speed $3\,\text{m}\,\text{s}^{-1}$ in a straight line on a smooth horizontal surface. Particle $B$ has mass $6\,\text{kg}$ and is at rest on the surface. Particle $A$ collides with particle $B$. After the collision, $A$ and $B$ move away from each other with speeds $v\,\text{m}\,\text{s}^{-1}$ and $4v\,\text{m}\,\text{s}^{-1}$, as shown in the diagram ($A$ moving back, $B$ moving on). Find the value of $v$. **[4]**

**Workflow** — signs: $A$ after $=-v$, $B$ after $=+4v$.

<details>
<summary>Worked solution</summary>

$12=-4v+24v=20v \Rightarrow v=0.6$.

</details>

### Sample Q5 — Same speed, opposite directions

Two balls are travelling towards one another along the $x$-axis. The first ball has mass $2\,\text{kg}$ and is travelling at $3\,\text{m}\,\text{s}^{-1}$ in the positive $x$-direction. The second ball has mass $5\,\text{kg}$ and is travelling at $1\,\text{m}\,\text{s}^{-1}$ in the negative $x$-direction. The balls collide and after the collision the balls are travelling at the same speed but in opposite directions. Work out the speed of the balls after the collision. **[4]**

**Workflow**
1. Total momentum before.
2. After: first ball $-w$, second ball $+w$ (they cannot pass through each other).

<details>
<summary>Worked solution</summary>

$6-5=1=-2w+5w=3w \Rightarrow w=\tfrac13\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q6 — Find the mass from coalescence

Two particles, $A$ and $B$, are moving in a straight line on a smooth horizontal surface. $A$ has mass $m\,\text{kg}$ and is moving with velocity $5\,\text{m}\,\text{s}^{-1}$; $B$ has mass $0.2\,\text{kg}$ and is moving with velocity $2\,\text{m}\,\text{s}^{-1}$.

**a.** Find, in terms of $m$, an expression for the total momentum of $A$ and $B$. **[1]**

**b.** Particle $A$ collides with particle $B$ and they coalesce to form a single particle, $C$. Particle $C$ has velocity $3\,\text{m}\,\text{s}^{-1}$. Find the value of $m$. **[3]**

**Workflow** — (a) sum of $mv$; (b) equate with $(m+0.2)(3)$.

<details>
<summary>Worked solution</summary>

**a.** $5m+0.4$ N s.

**b.** $5m+0.4=3m+0.6 \Rightarrow m=0.1$.

</details>

### Sample Q7 — $A$ continues, find $B$

Two particles, $A$ and $B$, have masses of $3\,\text{kg}$ and $2\,\text{kg}$, respectively. They are moving along a straight horizontal line towards each other. Each particle is moving with a speed of $4\,\text{m}\,\text{s}^{-1}$ when they collide. After the collision, particle $A$ moves in the same direction as before the collision but with speed $0.4\,\text{m}\,\text{s}^{-1}$. Find the speed of $B$ after the collision. **[4]**

**Workflow** — $A$'s direction positive; $B$ after $=v_B$ (expect positive: $B$ must now move ahead of $A$).

<details>
<summary>Worked solution</summary>

$12-8=3(0.4)+2v_B \Rightarrow v_B=1.4\,\text{m}\,\text{s}^{-1}$ (in $A$'s original direction).

</details>

### Sample Q8 — Two balls meet in mid-air *(Proof)*

Ball $X$ has mass $0.03\,\text{kg}$. It falls vertically from rest from a window that is $30\,\text{m}$ above the ground. Ball $Y$ has mass $0.01\,\text{kg}$. At the same time that ball $X$ starts to fall, ball $Y$ is projected vertically upwards from ground level directly towards ball $X$. The initial speed of ball $Y$ is $20\,\text{m}\,\text{s}^{-1}$ vertically upwards.

**a.** Find the downward momentum of each ball just before they meet. **[3]**

**b.** The balls coalesce and the combined object falls to the ground. Show that the combined object reaches the ground $2.68$ seconds after ball $X$ started to fall. **[5]**

**Workflow**
1. Meet when the distances fallen/risen add to $30$: $5t^2+(20t-5t^2)=30$.
2. Velocities then; downward momentum (upward motion gives a negative downward momentum).
3. Coalesce → common velocity; then free fall from the meeting height.

<details>
<summary>Worked solution</summary>

**a.** $20t=30 \Rightarrow t=1.5\,\text{s}$. $X$: $15\,\text{m}\,\text{s}^{-1}$ down → $0.45\,\text{N s}$ down. $Y$: $20-15=5\,\text{m}\,\text{s}^{-1}$ up → $-0.05\,\text{N s}$ downward (i.e. $0.05$ upward).

**b.** $0.04v=0.45-0.05 \Rightarrow v=10\,\text{m}\,\text{s}^{-1}$ down, at height $30-11.25=18.75\,\text{m}$.
$18.75=10t+5t^2 \Rightarrow t=\dfrac{-2+\sqrt{19}}2\approx1.18\,\text{s}$. Total $1.5+1.18=2.68\,\text{s}$. ✓

</details>

### Sample Q9 — Range of $m$ *(Proof)*

Three balls, $A$, $B$ and $C$, are in that order in a straight line on a smooth horizontal surface. $A$ has mass $0.4\,\text{kg}$ and is moving at $4\,\text{m}\,\text{s}^{-1}$ towards $B$. $B$ has mass $m\,\text{kg}$ and is stationary. $C$ has mass $0.25\,\text{kg}$ and is moving at $0.8\,\text{m}\,\text{s}^{-1}$ away from $B$. $A$ hits $B$ and then $B$ hits $C$. There are no further impacts. $A$ and $C$ now each have a speed of $1\,\text{m}\,\text{s}^{-1}$ and are both moving in directions away from $B$. Find the range of possible values of $m$. **[8]**

**Workflow**
1. Impact 1: $1.6=0.4(-1)+mu$ → $mu$.
2. Impact 2: $mu+0.25(0.8)=mw+0.25(1)$ → $mw$.
3. Conditions: $B$ catches $C$ ⇒ $u>0.8$; no further impact ⇒ $-1\le w\le1$.

<details>
<summary>Worked solution</summary>

$mu=2$, $mw=1.95$.
$u=\dfrac2m>0.8 \Rightarrow m<2.5$; $w=\dfrac{1.95}m\le1 \Rightarrow m\ge1.95$ ($w>0>-1$ automatically, so $A$ is never caught).
$1.95\le m<2.5$.

</details>

### Sample Q10 — Bouncing ball *(Modelling)*

A ball of mass $0.6\,\text{kg}$ is dropped from a height of $1.8\,\text{m}$ onto a solid floor. Each time the ball bounces on the floor it loses $10\%$ of its speed.

**a.** Work out how much momentum was absorbed by the floor in the first bounce. **[3]**

**b.** Show that the ball first fails to reach a height of $1\,\text{m}$ after the third bounce. **[4]**

**Workflow**
1. Impact speed $\sqrt{2gh}$; rebound speed $\times0.9$.
2. Momentum absorbed $=$ change in the ball's momentum (directions reverse — add magnitudes).
3. Height after bounce $n$: $\dfrac{(6\times0.9^n)^2}{2g}$.

<details>
<summary>Worked solution</summary>

**a.** Impact $6\,\text{m}\,\text{s}^{-1}$ down, rebound $5.4\,\text{m}\,\text{s}^{-1}$ up. Change $=0.6(6+5.4)=6.84\,\text{N s}$ (the floor receives $6.84\,\text{N s}$ downwards). *(The loss in the size of the momentum is $0.6(6-5.4)=0.36$ N s — make sure you know which one a question wants.)*

**b.** Heights: $\dfrac{5.4^2}{20}=1.46$, $\dfrac{4.86^2}{20}=1.18$, $\dfrac{4.374^2}{20}=0.957<1$. First below $1\,\text{m}$ after the third bounce. ✓

</details>

### Sample Q11 — Ball, ball and wall

Ball $X$ has mass $30\,\text{g}$ and is moving at $0.51\,\text{m}\,\text{s}^{-1}$. The direction in which $X$ is travelling is taken as the positive direction. Ball $Y$ has mass $60\,\text{g}$ and is stationary. Ball $X$ collides with ball $Y$ and, after the impact, ball $X$ moves at $0.01\,\text{m}\,\text{s}^{-1}$ in the positive direction. Ball $Y$ then hits a wall and rebounds with half the speed with which it hit the wall.

**a.** Work out how much momentum was absorbed by the wall. **[5]**

**b.** After rebounding from the wall, ball $Y$ goes on to hit ball $X$. Explain why ball $X$ must be travelling in the negative direction after being hit by ball $Y$. **[2]**

**c.** After this impact ball $X$ has speed $0.15\,\text{m}\,\text{s}^{-1}$. Find the final velocity of ball $Y$. **[3]**

**Workflow**
1. Grams → kg. First impact → $v_Y$.
2. Wall: $v_Y\to-\tfrac12v_Y$; absorbed $=m\,|\Delta v|$.
3. (b) Total momentum before the second impact is negative; $Y$ is on the positive side of $X$ and cannot pass through it.

<details>
<summary>Worked solution</summary>

**a.** $0.03(0.51)=0.03(0.01)+0.06v_Y \Rightarrow v_Y=0.25$. Rebound $-0.125$. Absorbed $=0.06(0.25+0.125)=0.0225\,\text{N s}$.

**b.** Total momentum $=0.03(0.01)+0.06(-0.125)=-0.0072<0$. After impact $Y$ stays on the positive side of $X$, so $v_Y\ge v_X$; if $v_X\ge0$ then $v_Y\ge0$ too and the total would be $\ge0$ — contradiction. So $X$ moves in the negative direction.

**c.** $-0.0072=0.03(-0.15)+0.06v_Y \Rightarrow v_Y=-0.045\,\text{m}\,\text{s}^{-1}$ (i.e. $0.045\,\text{m}\,\text{s}^{-1}$ in the negative direction).

</details>

### Sample Q12 — Three-ball sequence *(Proof)*

Balls $X$, $Y$ and $Z$ lie at rest on a smooth horizontal surface, with $Y$ between $X$ and $Z$. Balls $X$ and $Z$ each have mass $2\,\text{kg}$ and ball $Y$ has mass $1\,\text{kg}$. Ball $X$ is given a velocity of $1\,\text{m}\,\text{s}^{-1}$ towards ball $Y$. Balls $X$ and $Y$ collide. After this collision the speed of ball $Y$ is three times the speed of ball $X$. Ball $Y$ goes on to collide with ball $Z$. After this collision the speed of ball $Y$ is the same as the speed of ball $X$, and the speed of ball $Z$ is twice the speed of ball $Y$. Finally ball $Y$ collides with ball $X$ again. After this collision the speed of ball $Y$ is twice the speed of ball $X$, and the speed of ball $Z$ is four times the speed of ball $Y$. Show that the balls are now all travelling in the same direction and that no further collisions occur. **[10]**

**Workflow**
1. Each collision: momentum equation + the given speed ratio; **test both sign cases** and keep the one consistent with every stated condition.
2. Finish by listing the final velocities in positional order $X,Y,Z$.

<details>
<summary>Worked solution</summary>

**1st ($X$–$Y$):** $2=2v_X+3v_X \Rightarrow v_X=0.4$, $v_Y=1.2$.
**2nd ($Y$–$Z$):** $1.2=v_Y'+2v_Z$ with $|v_Y'|=0.4$, $v_Z=0.8$. $v_Y'=+0.4$ gives $v_Z=0.4\ne0.8$ ✗; $v_Y'=-0.4$ gives $v_Z=0.8$ ✓. So $Y$ rebounds at $0.4$.
**3rd ($Y$–$X$):** momentum $2(0.4)+1(-0.4)=0.4$. Speed of $Y=\tfrac{0.8}4=0.2$, speed of $X=0.1$; $2(0.1)+0.2=0.4$ ✓ with both positive.
Final: $X=0.1$, $Y=0.2$, $Z=0.8$ (all positive). Each ball is faster than the one behind it, so no further collisions occur. ✓

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q4, Q6, and Q7 cold (coalescing bodies approaching from opposite directions, a direction-reversal after separating, and correctly judging whether a reversal has occurred — the question types most likely to catch out a sign error on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 7 of 9 in Mechanics (Paper 4).** Next up: **Chapter 8 — Work and energy**.
