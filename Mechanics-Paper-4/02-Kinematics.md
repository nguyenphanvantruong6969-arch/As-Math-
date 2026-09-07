# 4.2 Kinematics of motion in a straight line

**Paper:** Mechanics (9709/4) · **Syllabus reference:** 4.2 Kinematics of motion in a straight line

## Syllabus objectives

By the end of this topic you should be able to:

- understand the concepts of **distance and speed** as scalar quantities, and of **displacement, velocity and acceleration** as vector quantities *(restricted to motion in one dimension only; the term 'deceleration' may sometimes be used in the context of decreasing speed)*;
- **sketch and interpret displacement–time graphs and velocity–time graphs**, and in particular appreciate that
  - the **area under a velocity–time graph** represents displacement,
  - the **gradient of a displacement–time graph** represents velocity,
  - the **gradient of a velocity–time graph** represents acceleration;
- use **differentiation and integration with respect to time** to solve simple problems concerning displacement, velocity and acceleration *(calculus required is restricted to techniques from the content for Paper 1: Pure Mathematics 1)*;
- use appropriate **formulae for motion with constant acceleration** in a straight line *(questions may involve setting up more than one equation, using information about the motion of different particles)*.

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 4.2.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Distance/speed as scalars; displacement/velocity/acceleration as vectors (1D); the term 'deceleration' | Step 1 |
| Displacement–time graphs; gradient represents velocity | Step 2 |
| Velocity–time graphs; gradient represents acceleration, area represents displacement | Step 3 |
| Differentiation and integration with respect to time | Step 4 |
| Formulae for motion with constant acceleration | Step 5 |
| Setting up more than one equation; motion of different particles | Step 6 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Displacement–time graph | gradient $=$ velocity |
| Velocity–time graph | gradient $=$ acceleration; **area** $=$ displacement (signed) |
| Going $s\to v\to a$ | differentiate: $v=\dfrac{ds}{dt}$, $a=\dfrac{dv}{dt}=\dfrac{d^2s}{dt^2}$ |
| Going $a\to v\to s$ | integrate: $v=\displaystyle\int a\,dt$, $s=\displaystyle\int v\,dt$ — use a known initial value each time to fix the constant |
| Constant acceleration (SUVAT) | $v=u+at$ · $s=ut+\tfrac12at^2$ · $s=\dfrac{(u+v)}2t$ · $v^2=u^2+2as$ · $s=vt-\tfrac12at^2$ |
| Distance vs displacement, on a $v$–$t$ graph | split the area at every point where the graph crosses the time-axis; sum the **signed** areas for displacement, sum the **absolute values** for total distance |

---

## Why this matters

This topic is the first place in Mechanics where the calculus from Pure Mathematics 1 gets used directly: the syllabus explicitly restricts you to "techniques from the content for Paper 1," so every derivative and integral here is exactly the polynomial power-rule work from [Differentiation](../Pure-Mathematics-1/07-Differentiation.md) and [Integration](../Pure-Mathematics-1/08-Integration.md), just applied to $t$ instead of $x$ — including reusing the sign-splitting idea from Integration Step 7 (there, area below the $x$-axis; here, a velocity–time graph dipping below the time-axis, meaning the particle is momentarily moving backwards).

**Connections to other topics:**
- **Differentiation / Integration (Pure Math 1)** — $v=\dfrac{ds}{dt}$ and $a=\dfrac{dv}{dt}$ are direct applications of the power rule; reversing them to find $v$ from $a$, or $s$ from $v$, is direct integration, constant of integration fixed by an initial condition exactly as in Integration Step 4.
- **Newton's laws of motion (4.4)** — that topic supplies the *acceleration* (via $a=F/m$) that then gets substituted straight into the SUVAT equations built here.
- **Energy, work and power (4.5)** — the $v^2=u^2+2as$ equation is the direct ancestor of the work–energy relationship, since $\tfrac12mv^2-\tfrac12mu^2$ (the change in kinetic energy) comes from multiplying that equation through by $\tfrac12m$.
- **Momentum (4.3)** — momentum is defined using velocity, the same signed (vector) quantity introduced in Step 1 here.

---

## Concept breakdown — smallest step first

### Step 1 — Scalars vs vectors, and 'deceleration'

**Distance** (total length travelled, always $\geq0$) and **speed** (rate of covering distance) are **scalars** — magnitude only, no direction. **Displacement** (position relative to a fixed origin), **velocity** (rate of change of displacement) and **acceleration** (rate of change of velocity) are **vectors** — but since this topic is restricted to *one dimension*, a vector here is simply represented by a signed number: pick a positive direction once, and every displacement/velocity/acceleration in the other direction is negative.

**'Deceleration'** just means *speed is decreasing* — it does **not** automatically mean the (signed) acceleration is negative. If a particle is moving in the negative direction and its speed is decreasing, its velocity is becoming *less negative* (moving towards zero), which means its acceleration is actually **positive** (see Example 1). Always work with signed velocity and acceleration, and only translate to "speeding up"/"slowing down" language at the very end, if asked.

### Step 2 — Displacement–time graphs

A graph of displacement $s$ against time $t$ has **gradient $=$ velocity** at every point (steeper $=$ faster). Reading one:
- a straight line $\implies$ constant velocity (a horizontal line $\implies$ velocity $=0$, at rest);
- gradient changing $\implies$ velocity changing, i.e. the particle is accelerating;
- a negative gradient $\implies$ moving in the negative direction (back towards, or past, the origin).

### Step 3 — Velocity–time graphs

A graph of velocity $v$ against time $t$ carries **two** pieces of information at once:
- **gradient $=$ acceleration** at every point (steeper $=$ greater acceleration magnitude);
- **area between the graph and the time-axis $=$ displacement** over that time interval.

The area rule needs care: area **above** the axis (positive $v$) contributes **positive** displacement; area **below** the axis (negative $v$, particle momentarily moving backwards) contributes **negative** displacement. For **displacement**, add these signed areas directly. For **total distance travelled**, you must first split the area at every point where the graph crosses the axis, then add the **absolute value** of each piece — exactly the same sign-splitting logic as finding area under a curve in [Integration Step 7](../Pure-Mathematics-1/08-Integration.md), just with a physical meaning attached to the sign.

### Step 4 — Differentiation and integration with respect to time

Given displacement as a function of time, $s(t)$:
$$v=\frac{ds}{dt} \qquad\qquad a=\frac{dv}{dt}=\frac{d^2s}{dt^2}$$
— differentiate once for velocity, twice for acceleration, using exactly the power rule from [Differentiation](../Pure-Mathematics-1/07-Differentiation.md).

Going the other way, given acceleration (or velocity) as a function of time:
$$v=\int a\,dt \qquad\qquad s=\int v\,dt$$
— each integration introduces a constant of integration, which you pin down using a stated initial condition (e.g. "starts from rest," "starts at $O$," or a given value of $v$ or $s$ at $t=0$) — exactly the method from [Integration Step 4](../Pure-Mathematics-1/08-Integration.md).

This calculus route is the **only** correct method whenever acceleration is *not* constant (i.e. whenever $a$ is given as a function of $t$, or $s$/$v$ is given by a non-linear expression in $t$) — the constant-acceleration formulae in Step 5 **do not apply** in that case.

### Step 5 — Formulae for motion with constant acceleration (SUVAT)

When (and only when) acceleration $a$ is **constant**, five variables — $s$ (displacement), $u$ (initial velocity), $v$ (final velocity), $a$ (acceleration), $t$ (time) — are linked by:
$$v=u+at \qquad s=ut+\tfrac12at^2 \qquad s=\frac{(u+v)}2t \qquad v^2=u^2+2as \qquad s=vt-\tfrac12at^2$$

Each equation uses only **four** of the five variables (the missing one is shown for each, in order: $s$; $v$; $a$; $t$; $u$) — so given any three of the five, pick the equation that omits whichever variable you *don't* know **and don't need to find**, to avoid unnecessary extra work.

*(Where these come from: $s=\frac{(u+v)}2t$ is just the trapezium area under a velocity–time graph that rises linearly from $u$ to $v$; substituting $v=u+at$ into it gives $s=ut+\tfrac12at^2$; eliminating $t$ between $v=u+at$ and $s=\frac{(u+v)}2t$ gives $v^2=u^2+2as$; eliminating $u$ instead gives $s=vt-\tfrac12at^2$.)*

### Step 6 — Setting up more than one equation: motion of different particles

Some problems describe **two particles** moving simultaneously (e.g. one catching up with the other, or two moving towards each other), possibly with different start times, positions, or types of motion (one at constant velocity, one accelerating). The method: write a **separate** expression for the displacement (from a common fixed origin) of *each* particle as a function of $t$, then use the stated relationship between them (e.g. "the particles meet" means their displacements from the origin are equal; "particle $A$ is $50\,\text{m}$ ahead" builds that offset directly into its expression) to solve — usually a linear or quadratic equation in $t$.

---

## Workflow diagrams

**A — What method do I need for a kinematics problem?**

```mermaid
flowchart TD
    A["Kinematics problem"] --> B{"Is acceleration constant, and are at least 3 of u, v, a, s, t known?"}
    B -->|Yes| C["Use the SUVAT equation that omits the variable you neither know nor need (Step 5)"]
    B -->|"No — a varies with t, or s/v is a non-linear function of t"| D["Use calculus: differentiate s→v→a, or integrate a→v→s using an initial condition (Step 4)"]
    B -->|"Given only a graph, no formula"| E["Read gradient for velocity/acceleration, or area for displacement — see Diagram B"]
    C --> F{"More than one particle involved?"}
    D --> F
    F -->|Yes| G["Write a displacement expression for each particle, then solve using the stated relationship (e.g. equal displacements = meeting point) — Step 6"]
```

**B — Reading a velocity–time graph**

```mermaid
flowchart TD
    A["Velocity-time graph"] --> B{"What's asked?"}
    B -->|"Acceleration at an instant"| C["Gradient of the graph at that point/interval"]
    B -->|"Displacement over an interval"| D["Signed area under the graph — area below the axis counts as negative"]
    B -->|"Total distance travelled"| E{"Does the graph cross the time-axis in that interval?"}
    E -->|Yes| F["Split at each crossing point, take |area| of each piece, then add"]
    E -->|No| G["Same value as the signed area — no splitting needed"]
```

---

## Worked examples

### Example 1 — The 'deceleration' sign nuance

*A particle is moving in the negative direction at $20\,\text{m}\,\text{s}^{-1}$. It decelerates (its speed decreases) so that, $2$ seconds later, its speed is $12\,\text{m}\,\text{s}^{-1}$, still moving in the negative direction. Find its acceleration, and explain the sign of your answer.*

$u=-20\,\text{m}\,\text{s}^{-1}$ (negative direction), $v=-12\,\text{m}\,\text{s}^{-1}$ (still negative, but smaller in magnitude — the speed has dropped from $20$ to $12$).
$$a=\frac{v-u}{t}=\frac{-12-(-20)}2=\frac82=4\,\text{m}\,\text{s}^{-2}$$
The acceleration is **positive**, even though the particle is *decelerating* in everyday language — because velocity is becoming *less negative* (moving towards zero), its rate of change is positive. This is exactly the syllabus's warning: "deceleration" describes decreasing speed, not necessarily a negative signed acceleration.

### Example 2 — Interpreting a displacement–time graph

*A particle's displacement from a fixed point $O$ rises steadily from $0$ to $40\,\text{m}$ over the first $8\,\text{s}$, stays constant at $40\,\text{m}$ from $t=8\,\text{s}$ to $t=12\,\text{s}$, then falls steadily back to $0$ by $t=16\,\text{s}$. Describe the velocity in each phase.*

Phase 1 ($0\leq t\leq8$): velocity $=\dfrac{40-0}8=5\,\text{m}\,\text{s}^{-1}$ (constant, moving away from $O$).
Phase 2 ($8\leq t\leq12$): gradient $=0$, so velocity $=0$ (at rest, $40\,\text{m}$ from $O$).
Phase 3 ($12\leq t\leq16$): velocity $=\dfrac{0-40}4=-10\,\text{m}\,\text{s}^{-1}$ (moving back towards $O$ at $10\,\text{m}\,\text{s}^{-1}$).

### Example 3 — Velocity–time graph, area for displacement (no sign change)

*A particle accelerates uniformly from rest to $12\,\text{m}\,\text{s}^{-1}$ over $4\,\text{s}$, travels at a constant $12\,\text{m}\,\text{s}^{-1}$ for $6\,\text{s}$, then decelerates uniformly to rest over $3\,\text{s}$. Find the total displacement.*

Split the trapezium into two triangles and a rectangle:
$$\underbrace{\tfrac12\times4\times12}_{24}+\underbrace{6\times12}_{72}+\underbrace{\tfrac12\times3\times12}_{18}=24+72+18=114\,\text{m}$$

### Example 4 — Velocity–time graph, sign-splitting for distance vs displacement

*A particle's velocity (in $\text{m}\,\text{s}^{-1}$) is given by $v=6-2t$ for $0\leq t\leq5$ ($t$ in seconds). Find (a) its displacement after $5\,\text{s}$, (b) the total distance it has travelled after $5\,\text{s}$.*

$v=0$ when $t=3$, so the graph crosses the axis inside $[0,5]$ — split there.
On $[0,3]$: triangle, base $3$, height $6$: area $=\tfrac12\times3\times6=9$ (velocity positive throughout, so $+9\,\text{m}$).
On $[3,5]$: $v(5)=6-10=-4$; triangle, base $2$, height $4$: area $=\tfrac12\times2\times4=4$ (velocity negative throughout, so $-4\,\text{m}$).
$$\text{(a) displacement}=9+(-4)=5\,\text{m} \qquad\qquad \text{(b) total distance}=9+4=13\,\text{m}$$

### Example 5 — Differentiation: finding velocity and acceleration from displacement

*A particle moves so that its displacement from $O$ at time $t$ ($t\geq0$) is $s=t^3-6t^2+9t$ metres. Find (a) $v$ and $a$ as functions of $t$, (b) the times when the particle is instantaneously at rest, (c) the acceleration at those times.*

(a) $v=\dfrac{ds}{dt}=3t^2-12t+9$, $\quad a=\dfrac{dv}{dt}=6t-12$.

(b) $v=0$: $3t^2-12t+9=3(t-1)(t-3)=0 \implies t=1$ or $t=3$.

(c) $a(1)=6(1)-12=-6\,\text{m}\,\text{s}^{-2}$; $a(3)=6(3)-12=6\,\text{m}\,\text{s}^{-2}$.

### Example 6 — Integration: finding velocity and displacement from acceleration

*A particle starts from rest at $O$ and moves with acceleration $a=(6t-4)\,\text{m}\,\text{s}^{-2}$ at time $t$ seconds. Find expressions for its velocity and displacement at time $t$.*

$$v=\int(6t-4)\,dt=3t^2-4t+c_1$$
At $t=0$, "starts from rest" means $v=0$: $0=0-0+c_1\implies c_1=0$, so $v=3t^2-4t$.
$$s=\int(3t^2-4t)\,dt=t^3-2t^2+c_2$$
At $t=0$, "starts at $O$" means $s=0$: $c_2=0$, so $s=t^3-2t^2$.

### Example 7 — Basic SUVAT

*A car accelerates uniformly from $5\,\text{m}\,\text{s}^{-1}$ at $2\,\text{m}\,\text{s}^{-2}$ for $4\,\text{s}$. Find its final velocity and the distance travelled.*

$$v=u+at=5+2\times4=13\,\text{m}\,\text{s}^{-1} \qquad\qquad s=ut+\tfrac12at^2=5\times4+\tfrac12\times2\times16=20+16=36\,\text{m}$$

### Example 8 — SUVAT: braking distance and time

*A car travelling at $24\,\text{m}\,\text{s}^{-1}$ brakes with a constant deceleration of $3\,\text{m}\,\text{s}^{-2}$. Find (a) the time taken to come to rest, (b) the distance travelled while braking.*

(a) $v=u+at$: $0=24-3t \implies t=8\,\text{s}$.
(b) $s=\dfrac{(u+v)}2t=\dfrac{24+0}2\times8=12\times8=96\,\text{m}$ *(check with $v^2=u^2+2as$: $0=24^2-2\times3\times s \implies s=\frac{576}6=96\,\text{m}$ ✓)*.

### Example 9 — Two particles: a catch-up problem

*A lorry passes a fixed point $O$ at $t=0$ travelling at a constant $15\,\text{m}\,\text{s}^{-1}$. At the same instant, a car starts from rest at $O$ and accelerates uniformly at $3\,\text{m}\,\text{s}^{-2}$. Find (a) the time at which the car catches up with the lorry, (b) the distance from $O$ at which this happens.*

Displacement of the lorry: $s_{\text{lorry}}=15t$. Displacement of the car: $s_{\text{car}}=0+0\times t+\tfrac12(3)t^2=1.5t^2$.

They meet when $s_{\text{car}}=s_{\text{lorry}}$:
$$1.5t^2=15t \implies 1.5t^2-15t=0 \implies t(1.5t-15)=0 \implies t=0 \text{ or } t=10$$
Rejecting $t=0$ (the starting instant), $t=10\,\text{s}$. Distance: $s=15\times10=150\,\text{m}$ *(check: $1.5\times10^2=150$ ✓)*.

---

## Tips & tricks (exam speed)

- **Fix a positive direction before writing a single number down**, and stick to it for the whole question — every displacement, velocity and acceleration must be signed consistently.
- **"Deceleration" is about speed, not the sign of $a$.** If the particle moves in the negative direction, decreasing speed can mean a *positive* signed acceleration (Example 1) — always compute the signed value and interpret afterwards.
- **On a velocity–time graph, always ask whether the graph crosses the time-axis** before computing an area — if it does, and you need *total distance* (not displacement), you must split and take absolute values (Example 4).
- **SUVAT only applies when acceleration is constant.** If $a$ is given as a function of $t$, or $s$ is a non-linear expression in $t$ without acceleration being stated constant, you must use calculus (Step 4), not the five equations of Step 5.
- **Pick the SUVAT equation that skips the variable you don't know and don't need** — this avoids solving for an intermediate value you don't actually need to report.
- **Never forget the constant of integration**, and pin it down immediately using whatever initial condition the question gives ("starts from rest" means $v=0$ at $t=0$; "starts at $O$" means $s=0$ at $t=0$).
- **For two-particle problems, write both displacement expressions from the *same* fixed origin** before setting them equal — measuring from different points is the most common source of error here.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Dropping or misreading signs** when a particle moves in the negative direction, especially in "deceleration" questions like Example 1.
- **Computing area under a velocity–time graph without checking for a sign change**, silently cancelling a "there and back" motion into a too-small (or zero) displacement, or reporting displacement when total distance was asked for.
- **Applying a SUVAT equation when acceleration is not actually constant** — always check the question states (or the graph shows) constant acceleration before reaching for Step 5.
- **Forgetting the constant of integration**, or finding it from the wrong condition (e.g. using $v=0$ when the question actually says $s=0$ at $t=0$).
- **Mixing up which SUVAT variable is missing from which equation**, leading to setting up an equation with an unknown that can't actually be solved from the given information.
- **In multi-particle problems, forgetting a head start in position or time** — e.g. treating both particles as starting at $t=0$ from the same point when the question describes an offset.
- **Rounding intermediate SUVAT results too early**, especially before squaring in $v^2=u^2+2as$, causing an accumulated error in the final answer.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle moves in the positive direction at $15\,\text{m}\,\text{s}^{-1}$ and decelerates so that, after $3$ seconds, its speed is $6\,\text{m}\,\text{s}^{-1}$, still moving in the positive direction. Find its acceleration.
*Why it matters:* the simpler (same-sign, less confusing) companion to Example 1's deceleration nuance. *Watch out for:* giving a positive magnitude when the signed acceleration should actually be negative here (check the direction is unchanged and positive throughout).

**Q2 — Foundation.** A particle's displacement from $O$ rises steadily from $0$ to $30\,\text{m}$ over the first $5\,\text{s}$, then falls steadily back to $0$ over the next $10\,\text{s}$. Find the velocity in each phase.
*Why it matters:* direct rehearsal of reading gradients off a displacement–time graph. *Watch out for:* reporting a positive velocity for the phase where the particle moves back towards $O$.

**Q3 — Intermediate.** A particle's velocity (in $\text{m}\,\text{s}^{-1}$) is given by $v=8-4t$ for $0\leq t\leq4$. Find (a) its displacement after $4\,\text{s}$, (b) the total distance travelled after $4\,\text{s}$.
*Why it matters:* a second rehearsal of the sign-splitting technique from Example 4, with different numbers. *Watch out for:* forgetting to split at $t=2$ (where $v=0$).

**Q4 — Intermediate.** A particle moves so that its displacement from $O$ at time $t$ ($t\geq0$) is $s=t^3-9t^2+24t$. Find (a) $v$ and $a$ as functions of $t$, (b) the times when the particle is instantaneously at rest.
*Why it matters:* rehearsal of the calculus route with a cubic displacement function, mirroring Example 5. *Watch out for:* forgetting to factorise the resulting quadratic in $v(t)=0$ rather than guessing roots.

**Q5 — Intermediate.** A particle starts from rest at $O$ and moves with acceleration $a=(4-2t)\,\text{m}\,\text{s}^{-2}$. Find expressions for its velocity and displacement at time $t$.
*Why it matters:* rehearsal of the integration route with initial conditions, mirroring Example 6. *Watch out for:* applying the "starts from rest" condition to displacement instead of velocity.

**Q6 — Challenge.** A train travelling at $30\,\text{m}\,\text{s}^{-1}$ decelerates uniformly at $0.5\,\text{m}\,\text{s}^{-2}$. Find (a) the time taken to come to rest, (b) the distance travelled while decelerating.
*Why it matters:* a larger-number rehearsal of Example 8's braking-distance method. *Watch out for:* an arithmetic slip when squaring $30$ in $v^2=u^2+2as$.

**Q7 — Challenge (synthesis).** A cyclist passes a lamppost at $t=0$ travelling at a constant $6\,\text{m}\,\text{s}^{-1}$. At the same instant and from the same lamppost, a runner starts from rest and accelerates uniformly at $1.5\,\text{m}\,\text{s}^{-2}$. Find (a) the time at which the runner catches up with the cyclist, (b) the cyclist's displacement from the lamppost when this happens.
*Why it matters:* the hardest question type in this topic — setting up and solving two simultaneous displacement expressions, mirroring Example 9. *Watch out for:* forgetting to reject the (always present) solution $t=0$ from the resulting equation.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $u=15$, $v=6$, both positive (same direction), $t=3$: $a=\dfrac{6-15}3=\dfrac{-9}3=-3\,\text{m}\,\text{s}^{-2}$ (negative, since the particle is genuinely slowing while moving in the positive direction — consistent with everyday "deceleration").

**A2.** Phase 1 ($0\leq t\leq5$): velocity $=\dfrac{30}5=6\,\text{m}\,\text{s}^{-1}$. Phase 2 ($5\leq t\leq15$): velocity $=\dfrac{0-30}{10}=-3\,\text{m}\,\text{s}^{-1}$ (moving back towards $O$).

**A3.** $v=0$ at $t=2$. On $[0,2]$: triangle, area $=\tfrac12\times2\times8=8$ (positive). On $[2,4]$: $v(4)=8-16=-8$; triangle, area $=\tfrac12\times2\times8=8$ (negative, so $-8$).
(a) displacement $=8+(-8)=0\,\text{m}$. (b) total distance $=8+8=16\,\text{m}$.

**A4.** (a) $v=\dfrac{ds}{dt}=3t^2-18t+24$, $\quad a=\dfrac{dv}{dt}=6t-18$.
(b) $v=0$: $3t^2-18t+24=3(t^2-6t+8)=3(t-2)(t-4)=0 \implies t=2$ or $t=4$.

**A5.** $v=\displaystyle\int(4-2t)\,dt=4t-t^2+c_1$; at $t=0$, $v=0\implies c_1=0$, so $v=4t-t^2$.
$s=\displaystyle\int(4t-t^2)\,dt=2t^2-\dfrac{t^3}3+c_2$; at $t=0$, $s=0\implies c_2=0$, so $s=2t^2-\dfrac{t^3}3$.

**A6.** (a) $v=u+at$: $0=30-0.5t\implies t=60\,\text{s}$.
(b) $s=\dfrac{(u+v)}2t=\dfrac{30+0}2\times60=15\times60=900\,\text{m}$ *(check: $v^2=u^2+2as \implies 0=900-1\times s\implies s=900\,\text{m}$ ✓)*.

**A7.** Displacement of cyclist: $s_{\text{cyclist}}=6t$. Displacement of runner: $s_{\text{runner}}=\tfrac12(1.5)t^2=0.75t^2$.
Meeting: $0.75t^2=6t \implies 0.75t^2-6t=0 \implies t(0.75t-6)=0 \implies t=0$ (rejected) or $t=8\,\text{s}$.
(b) $s_{\text{cyclist}}=6\times8=48\,\text{m}$ *(check: $0.75\times8^2=48$ ✓)*.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q1, Q3, Q4, Q6, and Q7 cold (the deceleration sign nuance, the velocity–time sign-splitting trap, the calculus route for a cubic displacement, a large-number SUVAT braking calculation, and the two-particle catch-up method — the question types most likely to appear as the hardest questions on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous file, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives and notes/examples (reproduced above, word for word) plus general 9709 Mechanics knowledge. The worked examples and practice set are original, written in the same style as real 9709/4 questions, but I don't have exact verified paper/session codes for this topic to cite. If you send a real end-of-chapter set, I'll fold it in with full citations the same way the Pure Mathematics 1 files were extended.

---

**This is topic 2 of 5 in Mechanics (Paper 4).** Next up: **4.3 Momentum**.
