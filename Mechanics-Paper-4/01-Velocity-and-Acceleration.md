# Chapter 1 — Velocity and acceleration

**Paper:** Mechanics (9709/4) · **Coursebook chapter 1** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.2 Kinematics of motion in a straight line — the constant-acceleration and graphical half of that section. *(The calculus half — differentiation/integration with respect to time for non-constant acceleration — is deferred to [Chapter 6, General motion in a straight line](06-General-Motion-in-a-Straight-Line.md).)*

## Chapter sections

- **1.1** Displacement and velocity
- **1.2** Acceleration
- **1.3** Equations of constant acceleration
- **1.4** Displacement–time graphs and multi-stage problems
- **1.5** Velocity–time graphs and multi-stage problems
- **1.6** Graphs with discontinuities

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.2) | Covered in |
|---|---|
| Distance/speed as scalars; displacement/velocity/acceleration as vectors (1D); the term 'deceleration' | §1.1–1.2 |
| Formulae for motion with constant acceleration | §1.3 |
| Sketch/interpret displacement–time and velocity–time graphs; gradient/area meanings | §1.4–1.6 |
| *(Differentiation/integration with respect to time)* | *(not here — see [Chapter 6](06-General-Motion-in-a-Straight-Line.md))* |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Scalars vs vectors | distance, speed $\geq0$ (scalars); displacement, velocity, acceleration — signed in 1D (vectors) |
| 'Deceleration' | means *speed* is decreasing — the *signed* acceleration can still come out positive, depending on the direction of motion |
| Displacement–time graph | gradient $=$ velocity |
| Velocity–time graph | gradient $=$ acceleration; **area** $=$ displacement (signed) |
| Constant acceleration (SUVAT) | $v=u+at$ · $s=ut+\tfrac12at^2$ · $s=\dfrac{(u+v)}2t$ · $v^2=u^2+2as$ · $s=vt-\tfrac12at^2$ |
| Multi-stage problem | treat each phase separately (its own $u,v,a,t$ or $s$), then combine the phase results for the whole journey |
| Distance vs displacement, on a $v$–$t$ graph | split the area at every axis-crossing; sum **signed** areas for displacement, sum **absolute values** for total distance |
| Discontinuity (e.g. an instantaneous collision) | $v$–$t$ graph jumps vertically; $s$–$t$ graph shows a sharp **corner** (gradient jumps), never an actual jump in position |

---

## Why this matters

This chapter sets up every tool the rest of Mechanics relies on for describing motion. It deliberately stays within **constant** (or piecewise-constant, "multi-stage") acceleration — the moment acceleration genuinely *varies* with time, you need calculus instead, which is exactly [Chapter 6](06-General-Motion-in-a-Straight-Line.md).

**Connections to other chapters:**
- **Chapter 6 (General motion in a straight line)** — reuses every idea here (displacement, velocity, acceleration, the graphs) but drops the "constant acceleration" restriction, replacing SUVAT with differentiation and integration.
- **Chapter 2 (Force and motion in one dimension)** — once you find an acceleration from Newton's second law, it feeds straight into the SUVAT equations built here to find a speed, a distance, or a time.
- **Chapter 9 (Work–energy principle and power)** — $v^2=u^2+2as$, multiplied through by $\tfrac12m$, is the direct ancestor of the work–energy relationship.

---

## Concept breakdown

### 1.1 — Displacement and velocity

**Distance** (total length travelled, always $\geq0$) and **speed** (rate of covering distance) are **scalars**. **Displacement** (position relative to a fixed origin) and **velocity** (rate of change of displacement) are **vectors** — but restricted to one dimension, a vector is simply a **signed number**: fix a positive direction once, and motion the other way is negative.

Distance and displacement are *not* the same thing whenever a particle changes direction, or its path isn't a straight line to where it ends up — distance only ever accumulates, while displacement can decrease, hit zero, or go negative (see Example 1).

### 1.2 — Acceleration

**Acceleration** is the rate of change of velocity. Like velocity, it's signed in one dimension. **'Deceleration'** just means *speed is decreasing* — it does **not** automatically mean the signed acceleration is negative: if a particle moves in the negative direction and slows down, its velocity becomes *less negative*, meaning its acceleration is actually **positive** (Example 2). Always compute the signed acceleration first, and only translate to "speeding up"/"slowing down" language afterwards, if asked.

### 1.3 — Equations of constant acceleration (SUVAT)

When acceleration $a$ is **constant**, five quantities — $s$ (displacement), $u$ (initial velocity), $v$ (final velocity), $a$, $t$ (time) — are linked by:
$$v=u+at \qquad s=ut+\tfrac12at^2 \qquad s=\frac{(u+v)}2t \qquad v^2=u^2+2as \qquad s=vt-\tfrac12at^2$$
Each equation omits exactly one of the five variables — given any three, pick the equation that skips whichever variable you neither know nor need, to avoid solving for something you don't have to report.

### 1.4 — Displacement–time graphs and multi-stage problems

A graph of displacement $s$ against time $t$ has **gradient $=$ velocity** at every point: a straight line means constant velocity, a horizontal stretch means the particle is at rest, and a negative gradient means motion in the negative direction.

**Multi-stage problems** describe a journey in **separate phases** — e.g. walking, then resting, then jogging; or several stages of a vehicle's trip, each with its own (constant) speed or acceleration. The method is always the same: analyse **each phase on its own** (its own duration, own displacement, own velocity), then combine the phase results — by adding displacements, by adding/comparing times, or by computing an overall average speed — to answer the actual question (Examples 5–6).

### 1.5 — Velocity–time graphs and multi-stage problems

A graph of velocity $v$ against time $t$ carries two pieces of information: **gradient $=$ acceleration**, and the (signed) **area between the graph and the time-axis $=$ displacement**. Area above the axis is positive displacement; area below is negative (the particle is momentarily moving backwards). For **total distance**, split the area at every axis-crossing and add the **absolute value** of each piece instead.

For a **multi-stage** velocity–time graph (e.g. accelerate, then travel at constant speed, then decelerate — a classic trapezium), split it into its geometric pieces (triangles, rectangles, trapezia) and add their areas (Example 7); if any phase's velocity crosses zero, apply the sign-splitting rule from the previous paragraph within that phase too (Example 8).

### 1.6 — Graphs with discontinuities

Some motions include an **instantaneous** change of velocity — most commonly a collision or impact (e.g. a ball bouncing off a wall). This produces a genuine **discontinuity**: on a **velocity–time** graph, the value of $v$ jumps vertically at that instant (the function has no single well-defined value exactly at that moment — conventionally drawn with an open circle at the "before" value and a closed (or separate open) circle at the "after" value).

Crucially, **displacement itself can never jump** — position changes continuously, even through a collision. So on a **displacement–time** graph, the same instant shows up not as a jump, but as a **sharp corner**: the gradient (velocity) changes abruptly from one value to another, while $s(t)$ itself stays perfectly continuous (Examples 9–10).

To find displacement or distance across a discontinuity, treat it exactly like a multi-stage problem: split the motion into separate phases at the instant of the jump, find each phase's contribution as normal, and add them — **the jump itself has zero duration, so it contributes zero extra area.**

---

## Workflow diagrams

**A — What method do I need for a Chapter 1 problem?**

```mermaid
flowchart TD
    A["Velocity/acceleration problem"] --> B{"Given a graph, or given numerical values?"}
    B -->|"Displacement-time graph"| C["Gradient = velocity in each phase — read off directly (§1.4)"]
    B -->|"Velocity-time graph"| D["Gradient = acceleration; area = displacement — see Diagram B (§1.5)"]
    B -->|"Values u, v, a, s, t with constant acceleration"| E["Use the SUVAT equation that skips the variable you neither know nor need (§1.3)"]
    B -->|"Multi-stage / multi-phase journey"| F["Analyse each phase separately, then combine the phase results (§1.4/1.5)"]
    D --> G{"Does the graph jump instantaneously?"}
    G -->|Yes| H["See Diagram C — a discontinuity (§1.6)"]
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

**C — Handling a discontinuity**

```mermaid
flowchart TD
    A["Velocity changes instantaneously (e.g. a collision)"] --> B["Split the motion into separate phases at the instant of the jump"]
    B --> C["Analyse each phase exactly as usual — it's a normal, continuous piece either side of the jump"]
    C --> D["The jump itself has zero duration: it contributes zero extra area/displacement"]
    D --> E["On a displacement-time graph, the same instant is a sharp CORNER (jump in gradient), never a jump in position"]
```

---

## Worked examples

### Example 1 — Distance vs. displacement (§1.1)

*A particle moves from a point $A$, $5\,\text{m}$ east of a fixed origin $O$, to a point $B$, $3\,\text{m}$ west of $O$, and then on to a point $C$, $8\,\text{m}$ east of $O$. Find (a) the total distance travelled, (b) the final displacement from $O$.*

Taking east as positive: $A$ is at $+5$, $B$ at $-3$, $C$ at $+8$.

(a) $A\to B$: distance $=|(-3)-5|=8\,\text{m}$. $B\to C$: distance $=|8-(-3)|=11\,\text{m}$. Total distance $=8+11=19\,\text{m}$.

(b) Final displacement from $O$ $=+8\,\text{m}$ (i.e. $8\,\text{m}$ east of $O$) — very different from the $19\,\text{m}$ actually walked.

### Example 2 — The 'deceleration' sign nuance (§1.2)

*A particle moves in the negative direction at $15\,\text{m}\,\text{s}^{-1}$ and decelerates so that, after $3\,\text{s}$, its speed is $9\,\text{m}\,\text{s}^{-1}$, still moving in the negative direction. Find its acceleration.*

$u=-15$, $v=-9$ (still negative, but smaller in magnitude): $a=\dfrac{v-u}t=\dfrac{-9-(-15)}3=\dfrac63=2\,\text{m}\,\text{s}^{-2}$ — **positive**, even though the particle is decelerating in everyday language.

### Example 3 — Basic SUVAT (§1.3)

*A particle starts at $4\,\text{m}\,\text{s}^{-1}$ and accelerates at $3\,\text{m}\,\text{s}^{-2}$ for $5\,\text{s}$. Find its final velocity and the distance travelled.*

$$v=u+at=4+3(5)=19\,\text{m}\,\text{s}^{-1} \qquad\qquad s=ut+\tfrac12at^2=4(5)+\tfrac12(3)(25)=20+37.5=57.5\,\text{m}$$

### Example 4 — SUVAT: braking time and distance (§1.3)

*A cyclist travelling at $12\,\text{m}\,\text{s}^{-1}$ brakes with a constant deceleration of $2.5\,\text{m}\,\text{s}^{-2}$. Find (a) the time to stop, (b) the distance travelled while braking.*

(a) $0=12-2.5t \implies t=4.8\,\text{s}$. (b) $s=\dfrac{(12+0)}2\times4.8=6\times4.8=28.8\,\text{m}$.

### Example 5 — Multi-stage displacement–time graph (§1.4)

*A particle's displacement from $O$ rises from $0$ to $20\,\text{m}$ over the first $4\,\text{s}$, stays at $20\,\text{m}$ for the next $3\,\text{s}$, then falls to $-10\,\text{m}$ over the next $6\,\text{s}$. Find the velocity in each phase, and the total distance travelled.*

Phase 1: $v=\dfrac{20}4=5\,\text{m}\,\text{s}^{-1}$. Phase 2: $v=0$ (at rest). Phase 3: $v=\dfrac{-10-20}6=-5\,\text{m}\,\text{s}^{-1}$.

Total distance $=\underbrace{20}_{\text{phase 1}}+\underbrace{0}_{\text{phase 2}}+\underbrace{30}_{\text{phase 3, }|-10-20|}=50\,\text{m}$ (final displacement is only $-10\,\text{m}$).

### Example 6 — Multi-stage word problem (§1.4)

*A walker covers $1.2\,\text{km}$ in the first $15$ minutes at a constant speed, then jogs at a constant speed for the next $10$ minutes, finishing $3.2\,\text{km}$ from the start. Find her jogging speed, in $\text{km}\,\text{h}^{-1}$.*

Stage 2 distance $=3.2-1.2=2.0\,\text{km}$ in $10$ minutes $=\dfrac16\,\text{h}$: speed $=\dfrac{2.0}{1/6}=12\,\text{km}\,\text{h}^{-1}$.

### Example 7 — Multi-stage velocity–time graph, area for displacement (§1.5)

*A car accelerates uniformly from rest to $15\,\text{m}\,\text{s}^{-1}$ in $5\,\text{s}$, holds $15\,\text{m}\,\text{s}^{-1}$ for $8\,\text{s}$, then decelerates uniformly to rest in $3\,\text{s}$. Find the total distance travelled.*

$$\underbrace{\tfrac12(5)(15)}_{37.5}+\underbrace{8(15)}_{120}+\underbrace{\tfrac12(3)(15)}_{22.5}=37.5+120+22.5=180\,\text{m}$$

### Example 8 — Sign-splitting: displacement vs. distance (§1.5)

*A particle's velocity is $v=9-3t\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq5$. Find (a) its displacement after $5\,\text{s}$, (b) the total distance travelled after $5\,\text{s}$.*

$v=0$ at $t=3$. On $[0,3]$: area $=\tfrac12(3)(9)=13.5$ (positive). On $[3,5]$: $v(5)=9-15=-6$; area $=\tfrac12(2)(6)=6$ (negative, so $-6$).

(a) displacement $=13.5-6=7.5\,\text{m}$. (b) total distance $=13.5+6=19.5\,\text{m}$.

### Example 9 — A discontinuity: instantaneous collision (§1.6)

*A ball moves at a constant $6\,\text{m}\,\text{s}^{-1}$ for $4\,\text{s}$, then instantaneously rebounds off a wall, moving at a constant $-4\,\text{m}\,\text{s}^{-1}$ for a further $3\,\text{s}$. Find (a) its displacement at $t=7\,\text{s}$, (b) the total distance travelled by $t=7\,\text{s}$.*

Phase 1 ($0$–$4\,\text{s}$): displacement $=6(4)=24\,\text{m}$. At $t=4\,\text{s}$, velocity jumps discontinuously from $+6$ to $-4\,\text{m}\,\text{s}^{-1}$. Phase 2 ($4$–$7\,\text{s}$): displacement $=-4(3)=-12\,\text{m}$.

(a) displacement at $t=7$: $24+(-12)=12\,\text{m}$. (b) total distance: $24+12=36\,\text{m}$ (the phases have opposite-sign velocity, so their magnitudes add for distance, exactly as in a sign-splitting problem — the jump instant itself contributes nothing).

### Example 10 — Same event, two different graphs (§1.6)

*Explain how the instant of collision in Example 9 ($t=4\,\text{s}$) appears differently on a velocity–time graph compared to a displacement–time graph.*

On the **velocity–time** graph: a genuine discontinuity — a vertical jump from $v=6$ down to $v=-4$ at $t=4$; $v(t)$ has no single value exactly at that instant.

On the **displacement–time** graph: $s(4)=24\,\text{m}$ is reached smoothly from the left (gradient $6$) and departed from smoothly in value (though not in gradient) to the right (gradient $-4$) — a sharp **corner**, not a jump. Displacement is continuous throughout; only its *rate of change* (velocity) is discontinuous.

---

## Tips & tricks (exam speed)

- **Fix a positive direction before writing a single number down**, and keep it consistent for the whole question.
- **"Deceleration" describes speed, not the sign of $a$** — always compute the signed acceleration first (Example 2).
- **In a multi-stage problem, never mix quantities from different phases into one SUVAT equation** — each phase gets its own mini-calculation.
- **On a $v$–$t$ graph, always check for an axis-crossing before computing an area** — if there is one, and you need total *distance* (not displacement), split and take absolute values.
- **A discontinuity has zero width** — when adding up areas/displacements across a jump, you never need to (and can't) assign it any duration of its own.
- **Displacement can never jump; only velocity (the gradient of displacement) can, at a discontinuity** — don't draw a vertical jump on a displacement–time graph.
- **Give exact values where the numbers are clean**, but don't hesitate to round sensibly (3 s.f.) elsewhere — check what the question's mark scheme convention expects.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Reporting distance when displacement was asked for, or vice versa** — especially in "there and back" or multi-stage motion (Example 1).
- **Dropping or misreading a sign** for a particle moving in the negative direction, especially in "deceleration" questions.
- **Combining two different phases' $u$, $v$, or $t$ into a single SUVAT equation** in a multi-stage problem.
- **Computing area under a $v$–$t$ graph without checking for a sign change**, silently cancelling motion into a too-small (or zero) displacement.
- **Drawing an actual jump on a displacement–time graph** to represent an instantaneous velocity change, instead of a sharp corner.
- **Forgetting that a discontinuity contributes zero duration/area** and trying to assign it a "width" in a calculation.
- **Rounding intermediate SUVAT results too early**, especially before squaring in $v^2=u^2+2as$.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- The equations of constant acceleration are:
$$v=u+at \qquad s=\tfrac12(u+v)t \qquad s=ut+\tfrac12at^2 \qquad s=vt-\tfrac12at^2 \qquad v^2=u^2+2as$$
- A displacement–time graph shows the position of an object at different times. The gradient is equal to the velocity.
- A velocity–time graph shows how quickly an object is moving at a given time. The gradient is equal to the acceleration. The area under the graph is equal to the displacement.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Five SUVAT equations | List the five quantities $s,u,v,a,t$; tick the three you know, pick the equation that omits the one you neither know nor want | §1.3, Examples 3–4 |
| $s$–$t$ graph: gradient $=$ velocity | Read velocity from a straight segment's gradient; sketch curves (parabolas) for constant-acceleration phases, horizontal tangent where $v=0$ | §1.4, Example 5 |
| $v$–$t$ graph: gradient $=$ acceleration, area $=$ displacement | Split the graph into triangles/rectangles/trapezia; sum signed areas for displacement, absolute areas for distance | §1.5–1.6, Examples 7–8 |
| *(Implied by all three)* Multi-stage motion | Give every phase its own $u,v,a,t,s$; link phases through the shared velocity at the boundary | §1.4–1.5, Example 6 |
| *(Implied)* Two bodies / catch-up | Write each body's displacement from one common origin as a function of the same $t$; set them equal (catch-up) or subtract (gap) | Sample Q3, Q9–Q11, Q14 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle moves from a point $A$, $6\,\text{m}$ north of a fixed origin $O$, to a point $B$, $2\,\text{m}$ south of $O$, then to a point $C$, $9\,\text{m}$ north of $O$. Find (a) the total distance travelled, (b) the final displacement from $O$.
*Why it matters:* the absolute baseline distinction between distance and displacement (§1.1). *Watch out for:* reporting the final displacement as the total distance.

**Q2 — Foundation.** A particle moves in the positive direction at $18\,\text{m}\,\text{s}^{-1}$ and decelerates so that after $4\,\text{s}$ its speed is $10\,\text{m}\,\text{s}^{-1}$, still moving in the positive direction. Find its acceleration.
*Why it matters:* the simpler (same-sign) companion to Example 2 (§1.2). *Watch out for:* reporting a positive value when the signed acceleration here should be negative.

**Q3 — Intermediate.** A car travelling at $8\,\text{m}\,\text{s}^{-1}$ accelerates at $1.5\,\text{m}\,\text{s}^{-2}$ for $6\,\text{s}$. Find its final velocity and the distance travelled (§1.3).
*Why it matters:* direct rehearsal of basic SUVAT, mirroring Example 3. *Watch out for:* squaring $t$ instead of using it directly in $s=ut+\tfrac12at^2$.

**Q4 — Intermediate.** A train travelling at $20\,\text{m}\,\text{s}^{-1}$ decelerates uniformly at $0.8\,\text{m}\,\text{s}^{-2}$. Find (a) the time taken to stop, (b) the distance travelled while decelerating (§1.3).
*Why it matters:* a second rehearsal of the braking-time-and-distance method, mirroring Example 4. *Watch out for:* an arithmetic slip when squaring $20$ if you cross-check with $v^2=u^2+2as$.

**Q5 — Intermediate.** A particle's displacement from $O$ rises from $0$ to $18\,\text{m}$ over the first $3\,\text{s}$, stays at $18\,\text{m}$ for $2\,\text{s}$, then falls to $6\,\text{m}$ over the next $4\,\text{s}$. Find the velocity in each phase, and the total distance travelled.
*Why it matters:* rehearsal of the multi-stage displacement–time graph method, mirroring Example 5. *Watch out for:* using the wrong two displacement values for the third phase's gradient.

**Q6 — Challenge.** A car accelerates uniformly from rest to $20\,\text{m}\,\text{s}^{-1}$ in $8\,\text{s}$, holds $20\,\text{m}\,\text{s}^{-1}$ for $10\,\text{s}$, then decelerates uniformly to rest in $4\,\text{s}$. Find the total distance travelled.
*Why it matters:* rehearsal of the multi-stage trapezium method, mirroring Example 7. *Watch out for:* forgetting one of the three geometric pieces when adding areas.

**Q7 — Challenge.** A particle's velocity is $v=12-4t\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq5$. Find (a) its displacement after $5\,\text{s}$, (b) the total distance travelled after $5\,\text{s}$.
*Why it matters:* a second rehearsal of the sign-splitting technique, mirroring Example 8. *Watch out for:* forgetting to split at $t=3$, where $v=0$.

**Q8 — Challenge (synthesis).** A particle moves at a constant $5\,\text{m}\,\text{s}^{-1}$ for $6\,\text{s}$, then instantaneously reverses to a constant $-7\,\text{m}\,\text{s}^{-1}$ for a further $2\,\text{s}$. Find (a) its displacement at the end of the $8\,\text{s}$, (b) the total distance travelled, (c) describe how this event would look different on a displacement–time graph compared to a velocity–time graph.
*Why it matters:* the hardest question type in this chapter — a discontinuity problem combined with the conceptual graph-comparison point, mirroring Examples 9–10. *Watch out for:* trying to draw an actual position jump on the displacement–time sketch.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** Taking north as positive: $A=+6$, $B=-2$, $C=+9$. (a) $A\to B$: $|(-2)-6|=8\,\text{m}$; $B\to C$: $|9-(-2)|=11\,\text{m}$; total $=19\,\text{m}$. (b) final displacement $=+9\,\text{m}$ (9 m north of $O$).

**A2.** $u=18$, $v=10$, $t=4$: $a=\dfrac{10-18}4=\dfrac{-8}4=-2\,\text{m}\,\text{s}^{-2}$.

**A3.** $v=8+1.5(6)=17\,\text{m}\,\text{s}^{-1}$. $s=8(6)+\tfrac12(1.5)(36)=48+27=75\,\text{m}$.

**A4.** (a) $0=20-0.8t \implies t=25\,\text{s}$. (b) $s=\dfrac{(20+0)}2\times25=10\times25=250\,\text{m}$ *(check: $v^2=u^2+2as \implies 0=400-1.6s \implies s=250$ ✓)*.

**A5.** Phase 1: $v=\dfrac{18}3=6\,\text{m}\,\text{s}^{-1}$. Phase 2: $v=0$. Phase 3: $v=\dfrac{6-18}4=-3\,\text{m}\,\text{s}^{-1}$.
Total distance $=18+0+|6-18|=18+0+12=30\,\text{m}$.

**A6.** $\tfrac12(8)(20)+10(20)+\tfrac12(4)(20)=80+200+40=320\,\text{m}$.

**A7.** $v=0$ at $t=3$. On $[0,3]$: area $=\tfrac12(3)(12)=18$ (positive). On $[3,5]$: $v(5)=12-20=-8$; area $=\tfrac12(2)(8)=8$ (negative, so $-8$).
(a) displacement $=18-8=10\,\text{m}$. (b) total distance $=18+8=26\,\text{m}$.

**A8.** Phase 1: $5(6)=30\,\text{m}$. Phase 2: $-7(2)=-14\,\text{m}$.
(a) displacement $=30-14=16\,\text{m}$. (b) total distance $=30+14=44\,\text{m}$.
(c) On the $v$–$t$ graph, $t=6\,\text{s}$ shows a vertical jump from $v=5$ to $v=-7$. On the $s$–$t$ graph, $s(6)=30\,\text{m}$ is reached and left smoothly (as a position) but with a sharp corner — gradient $5$ before, gradient $-7$ after — never an actual jump in displacement.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (17 questions in total).

### Type A — One stage of constant acceleration

**Seen in:** Q4

**Spot it:** One journey, one constant acceleration, three of $s,u,v,a,t$ given.

**Workflow**

1. List $s,u,v,a,t$; tick the three you know
2. Cross out the one you neither know nor want
3. Pick the SUVAT equation without it
4. Substitute with signs; solve
5. State the magnitude with units (deceleration as positive)

**Trap:** Using $a=+6.25$ when the particle is slowing: fix the positive direction first.

### Type B — Multi-stage journey

**Seen in:** Q1, Q2, Q8

**Spot it:** The motion changes part-way (accelerate, cruise, brake) or a second process follows (sound returning).

**Workflow**

1. Split into phases; draw a one-line timeline
2. Give each phase its own $s,u,v,a,t$
3. Link phases through the shared speed (or total time/distance)
4. Solve the phase with enough information first, often the last one
5. Combine the phase times or distances

**Trap:** Mixing a $u$ from one phase with a $t$ from another in the same equation.

### Type C — Two bodies: catch-up, meet or overtake

**Seen in:** Q3, Q7, Q9, Q10, Q11, Q13, Q14

**Spot it:** Two moving objects, and the question asks when or where they are level, or the gap between them.

**Workflow**

1. Choose ONE origin and ONE clock for both bodies
2. Write each position as a function of $t$ (piecewise if needed)
3. Level ⇒ equate positions; gap ⇒ subtract
4. Solve; keep only roots where both are still moving
5. Answer the actual question: time, distance or gap

**Trap:** Measuring the two positions from different origins, or starting one clock late.

### Type D — Velocity–time graph: gradient and area

**Seen in:** Q5, Q6, Q12, Q15, Q16, Q17

**Spot it:** A $v$–$t$ sketch is given or asked for, or the data describe straight-line segments.

**Workflow**

1. Sketch or label the graph: every turning time and speed
2. Gradient of each segment ⇒ acceleration
3. Split the area into triangles, rectangles, trapezia
4. Signed area ⇒ displacement; absolute area ⇒ distance
5. Set the area equal to the given distance to find an unknown

**Trap:** Adding areas across an axis crossing when displacement was asked for.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (17 questions). Each has a **Workflow** (the decision steps an examiner rewards) and a hidden **Worked solution** — attempt the question from the workflow alone first.

```mermaid
flowchart TD
    A[Read the question] --> B{Is acceleration constant in each phase?}
    B -- yes --> C[Split into phases; list s u v a t for each]
    B -- no --> Z[Calculus — Chapter 6]
    C --> D{Graph given or asked?}
    D -- v–t graph --> E[Gradient = a, area = s]
    D -- no graph --> F[Pick the SUVAT equation missing the unwanted quantity]
    E --> G{Two moving bodies?}
    F --> G
    G -- yes --> H[Positions from ONE origin, same t; equate or subtract]
    G -- no --> I[Combine phase results; check units and sign]
    H --> I
```

### Sample Q1 — Ball and boy (two-phase motion)

A man and his young son play a game. The man rolls a ball along the ground. His son runs after the ball to fetch it.

**a.** The ball starts rolling at $10\,\text{m}\,\text{s}^{-1}$ but decelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$. Find the distance covered when it comes to rest.

**b.** Once the ball has stopped, the boy runs to fetch it. He starts from rest beside his father and accelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ for $3\,\text{s}$ before maintaining a constant speed. Find the time taken to reach the ball.

**Workflow**
1. (a) Known $u,v,a$; want $s$, no $t$ → $v^2=u^2+2as$.
2. (b) Phase 1 (accelerating): find the speed and distance after $3\,\text{s}$.
3. Phase 2 (constant speed): remaining distance ÷ speed.
4. Add the two phase times.

<details>
<summary>Worked solution</summary>

**a.** $0=10^2+2(-2)s \Rightarrow s=25\,\text{m}$.

**b.** Phase 1: $v=0+2(3)=6\,\text{m}\,\text{s}^{-1}$, $s_1=\tfrac12(2)(3^2)=9\,\text{m}$.
Phase 2: $25-9=16\,\text{m}$ at $6\,\text{m}\,\text{s}^{-1}$ takes $\tfrac{16}{6}=\tfrac83\,\text{s}$.
Total time $=3+\tfrac83=\tfrac{17}3\approx5.67\,\text{s}$.

</details>

### Sample Q2 — Car, speed limit and traffic lights

A car is travelling at $15\,\text{m}\,\text{s}^{-1}$ when the speed limit increases and the car accelerates at a constant rate of $3\,\text{m}\,\text{s}^{-2}$ until reaching a top speed of $30\,\text{m}\,\text{s}^{-1}$.

**a.** Find the distance covered until reaching top speed.

**b.** Once the car is at top speed, there is a set of traffic lights $600\,\text{m}$ away. The car maintains $30\,\text{m}\,\text{s}^{-1}$ until it starts to decelerate at a constant rate of $5\,\text{m}\,\text{s}^{-2}$ to come to rest at the lights. Find the time taken from reaching top speed until it comes to rest at the traffic lights.

**Workflow**
1. (a) $u,v,a$ known, want $s$ → $v^2=u^2+2as$.
2. (b) Work **backwards** from the lights: braking phase distance and time first.
3. The constant-speed phase covers what is left of $600\,\text{m}$.
4. Total time = constant-speed time + braking time.

<details>
<summary>Worked solution</summary>

**a.** $30^2=15^2+2(3)s \Rightarrow 675=6s \Rightarrow s=112.5\,\text{m}$.

**b.** Braking: $0=30^2-2(5)s \Rightarrow s=90\,\text{m}$; $0=30-5t \Rightarrow t=6\,\text{s}$.
Constant speed: $600-90=510\,\text{m}$ at $30\,\text{m}\,\text{s}^{-1}$ → $17\,\text{s}$.
Total $=17+6=23\,\text{s}$.

</details>

### Sample Q3 — Catching the lead runner

In a race, the lead runner is $60\,\text{m}$ ahead of the chaser with $200\,\text{m}$ to go and is running at $4\,\text{m}\,\text{s}^{-1}$. The chaser is running at $5\,\text{m}\,\text{s}^{-1}$.

**a.** Find the minimum constant acceleration required by the chaser to catch the lead runner.

**b.** If the lead runner is actually accelerating at a constant rate of $0.05\,\text{m}\,\text{s}^{-2}$, find the minimum constant acceleration required by the chaser to catch the lead runner.

**Workflow**
1. "Minimum acceleration to catch" means the chaser draws level **exactly at the finish line**.
2. Find the time the lead runner takes to cover $200\,\text{m}$.
3. The chaser must cover $260\,\text{m}$ in that same time: $s=ut+\tfrac12at^2$, solve for $a$.
4. (b) Repeat step 2 with the lead runner's acceleration (a quadratic in $t$ — keep the positive root).

<details>
<summary>Worked solution</summary>

**a.** Lead: $200=4t \Rightarrow t=50\,\text{s}$. Chaser: $260=5(50)+\tfrac12a(50^2) \Rightarrow 10=1250a \Rightarrow a=0.008\,\text{m}\,\text{s}^{-2}$.

**b.** Lead: $200=4t+0.025t^2 \Rightarrow t^2+160t-8000=0 \Rightarrow t=\dfrac{-160+\sqrt{57600}}2=40\,\text{s}$.
Chaser: $260=5(40)+\tfrac12a(1600) \Rightarrow 60=800a \Rightarrow a=0.075\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q4 — Jet landing

A jet aeroplane coming in to land at $100\,\text{m}\,\text{s}^{-1}$ needs $800\,\text{m}$ of runway.

**a.** Find the deceleration, assumed constant, the aeroplane can produce.

*(Any further part of this question was cut off in the source screenshot.)*

**Workflow**
1. $u=100$, $v=0$, $s=800$; want $a$, no $t$ → $v^2=u^2+2as$.
2. Report deceleration as a positive magnitude.

<details>
<summary>Worked solution</summary>

$0=100^2+2a(800) \Rightarrow a=-6.25$, so the deceleration is $6.25\,\text{m}\,\text{s}^{-2}$. (Time on the runway, if needed: $0=100-6.25t \Rightarrow t=16\,\text{s}$.)

</details>

### Sample Q5 — Sled: sketch the displacement–time graph

The sketch shows a velocity–time graph for a sled going down a slope: $v$ rises linearly from $0$ at $t=0$ to $18\,\text{m}\,\text{s}^{-1}$ at $t=6\,\text{s}$, then falls linearly to $0$ at $t=15\,\text{s}$. Sketch the displacement–time graph, marking the displacements at each change in the motion.

**Workflow**
1. Area of each phase → displacement at $t=6$ and $t=15$.
2. Constant positive acceleration → $s$–$t$ curve concave up (getting steeper).
3. Constant deceleration → concave down, flattening to a **horizontal tangent** where $v=0$.
4. The two pieces join smoothly at $t=6$ (velocity is continuous there).

<details>
<summary>Worked solution</summary>

$s(6)=\tfrac12(6)(18)=54\,\text{m}$; $s(15)=54+\tfrac12(9)(18)=54+81=135\,\text{m}$.
Sketch: from the origin, a curve bending upwards to $(6,54)$; then a curve bending downwards to $(15,135)$, arriving with zero gradient.

</details>

### Sample Q6 — Rowers: find $v$ from the area

The sketch shows a velocity–time graph for rowers in a race: $v$ rises linearly from $v$ at $t=0$ to $2v$ at $t=10\,\text{s}$, then falls linearly back to $v$ at $t=50\,\text{s}$. Given that the race is $350\,\text{m}$ long and finishes at time $50\,\text{s}$, find the value of $v$.

**Workflow**
1. Split into two trapezia (0–10 s and 10–50 s).
2. Express total area in terms of $v$ and set equal to $350$.

<details>
<summary>Worked solution</summary>

$\tfrac12(v+2v)(10)+\tfrac12(2v+v)(40)=15v+60v=75v=350 \Rightarrow v=\tfrac{14}{3}\approx4.67\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q7 — Footballer, ball and wall *(Modelling)*

A footballer kicks a ball directly towards a wall $10\,\text{m}$ away and walks after the ball in the same direction at a constant $2\,\text{m}\,\text{s}^{-1}$. The ball starts at $4\,\text{m}\,\text{s}^{-1}$ but decelerates at a constant rate of $0.5\,\text{m}\,\text{s}^{-2}$. When it hits the wall it rebounds to travel away from the wall at the same speed with which it hit the wall.

**a.** Find the time after the initial kick when the ball returns to the footballer.

**b.** What assumptions have been made in your answer?

**Workflow**
1. Phase 1 (ball to wall): solve $10=4t-\tfrac12(0.5)t^2$ (smaller root) and find the impact speed with $v^2=u^2+2as$.
2. Phase 2 (rebound): the ball's position from the kick point is $10-(\text{distance back})$; the footballer's is $2t$.
3. Set the two positions equal using the **same clock**; solve the quadratic.
4. Sanity check: ball still moving, footballer hasn't reached the wall.

<details>
<summary>Worked solution</summary>

**a.** To the wall: $t^2-16t+40=0 \Rightarrow t_1=8-2\sqrt6\approx3.10\,\text{s}$; impact speed $v^2=16-2(0.5)(10)=6 \Rightarrow v=\sqrt6$.
Let $\tau$ = time after the rebound. Ball: $10-\sqrt6\,\tau+0.25\tau^2$; footballer: $2(t_1+\tau)=16-4\sqrt6+2\tau$.
Equate: $0.25\tau^2-(2+\sqrt6)\tau+(4\sqrt6-6)=0$; multiplying by 4, $\tau^2-4(2+\sqrt6)\tau+4(4\sqrt6-6)=0$, whose discriminant simplifies to $256$, so $\tau=2\sqrt6-4\approx0.899\,\text{s}$.
Total time $=t_1+\tau=(8-2\sqrt6)+(2\sqrt6-4)=4\,\text{s}$ (footballer is then $8\,\text{m}$ from the kick point).

**b.** Ball and footballer are particles; motion is in one straight line; the deceleration is constant (and the same after the bounce); the rebound is instantaneous with no speed lost; the footballer walks at exactly constant speed.

</details>

### Sample Q8 — Model car and firework *(Problem solving)*

An entrant enters a model car into a race. The car accelerates from rest at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ down a slope. When it crosses the finishing line a firework is set off at the end of the course. The sound travels at $340\,\text{m}\,\text{s}^{-1}$. The time between the entrant starting and the firework being heard at the start of the course is $12\,\text{s}$.

**a.** Find the length of the course.

*(Any further part of this question was cut off in the source screenshot.)*

**Workflow**
1. Let the course be $L$. Car time: $L=\tfrac12(2)t_1^2 \Rightarrow t_1=\sqrt L$.
2. Sound time: $t_2=L/340$.
3. $t_1+t_2=12$ → substitute $x=\sqrt L$ to get a quadratic.

<details>
<summary>Worked solution</summary>

$x+\dfrac{x^2}{340}=12 \Rightarrow x^2+340x-4080=0 \Rightarrow x=\dfrac{-340+\sqrt{131920}}2\approx11.60$.
$L=x^2\approx135\,\text{m}$ (134.7 m).

</details>

### Sample Q9 — Lion and zebra

A lion is watching a zebra from $35\,\text{m}$ behind it. Both are stationary. The lion then starts chasing by accelerating at a constant rate of $3\,\text{m}\,\text{s}^{-2}$ for $5\,\text{s}$. Once at top speed the lion decelerates at $0.5\,\text{m}\,\text{s}^{-2}$. The zebra starts moving $1\,\text{s}$ after the lion started, accelerating at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ for $7\,\text{s}$ before maintaining a constant speed.

**a.** Show that the lion has not caught the zebra after $8\,\text{s}$.

**b.** Show that the gap between them at time $t\,\text{s}$, for $t>8$, after the start of the lion's motion is given by $\tfrac14t^2-5t+\tfrac{51}2$ and, hence, determine when the lion catches the zebra, or when the lion gets closest and how close it gets.

**Workflow**
1. Origin at the lion's start; clock starts when the lion moves. Write piecewise positions for each animal.
2. Lion: $0\le t\le5$: $1.5t^2$; $t\ge5$: $37.5+15(t-5)-0.25(t-5)^2$.
3. Zebra: $35$ for $t\le1$; $35+(t-1)^2$ for $1\le t\le8$; $84+14(t-8)$ for $t\ge8$.
4. Gap $=$ zebra $-$ lion; check it stays positive; minimise the quadratic by completing the square (vertex).

<details>
<summary>Worked solution</summary>

**a.** At $t=8$: lion $=37.5+45-2.25=80.25\,\text{m}$; zebra $=35+49=84\,\text{m}$. Gap $=3.75\,\text{m}>0$. (On $5\le t\le8$ the gap is $1.25t^2-19.5t+79.75$, least value $3.7\,\text{m}$ at $t=7.8$, so the lion has not caught it at any earlier time either.)

**b.** Using the printed model: $\tfrac14t^2-5t+\tfrac{51}2=\tfrac14(t-10)^2+\tfrac12>0$, so the lion never catches the zebra; it is closest at $t=10\,\text{s}$, when the gap is $0.5\,\text{m}$.

**Check against the stated data:** with the numbers as printed, zebra $-$ lion for $t>8$ works out as $\tfrac14t^2-\tfrac72t+\tfrac{63}4$, whose vertex ($t=7$) is before $t=8$ — so from the given data the gap is least ($\approx3.7\,\text{m}$ at $t=7.8\,\text{s}$) *before* $t=8$ and then grows. The printed expression appears to rest on slightly different data; either way the lion does **not** catch the zebra. Use this as practice in verifying a "show that" rather than trusting it.

</details>

### Sample Q10 — Overtaking a tractor *(Problem solving)*

A car is behind a tractor on a single-lane straight road with one lane in each direction. Both are moving at $15\,\text{m}\,\text{s}^{-1}$. The speed limit is $25\,\text{m}\,\text{s}^{-1}$, so the car wants to overtake. The safe distance between the car and the tractor is $20\,\text{m}$.

**a.** To overtake, the car goes onto the other side of the road and accelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ until reaching the speed limit, when it continues at constant speed. Show that the distance the car is ahead of the tractor at time $t\,\text{s}$ after it starts to accelerate is given by $t^2-20$ for $0<t\le5$, and deduce that the car is not a safe distance ahead of the tractor before reaching the speed limit.

**b.** The car pulls in ahead of the tractor once it is a safe distance ahead. Find the total time taken from the start of the overtaking manoeuvre until the car has safely overtaken the tractor.

**c.** To overtake safely on the single-lane road, when the car returns to the correct side of the road in front of the tractor there must be a gap between the car and oncoming traffic of at least $20\,\text{m}$. Assuming a car travelling in the opposite direction is moving at the speed limit, find the minimum distance it must be from the initial position of the overtaking car at the point at which it starts to overtake.

**Workflow**
1. Origin at the car's start; tractor starts $20\,\text{m}$ ahead. Car: $15t+t^2$; tractor: $20+15t$.
2. Time to reach $25\,\text{m}\,\text{s}^{-1}$: $t=5$; evaluate the lead there.
3. After $t=5$ the relative speed is $10\,\text{m}\,\text{s}^{-1}$ → time to build the lead to $20\,\text{m}$.
4. (c) Distance the car travels + distance the oncoming car travels in the same time + $20\,\text{m}$ gap.

<details>
<summary>Worked solution</summary>

**a.** Lead $=(15t+t^2)-(20+15t)=t^2-20$. Speed limit reached when $15+2t=25 \Rightarrow t=5$; lead then $=5\,\text{m}<20\,\text{m}$, so not yet safe.

**b.** For $t>5$: lead $=5+10(t-5)=20 \Rightarrow t=6.5\,\text{s}$.

**c.** Overtaking car travels $15(5)+25+25(1.5)=100+37.5=137.5\,\text{m}$. Oncoming car travels $25(6.5)=162.5\,\text{m}$.
Minimum initial separation $=137.5+162.5+20=320\,\text{m}$.

</details>

### Sample Q11 — Hockey balls meeting

Two hockey players are practising their shots. They are $90\,\text{m}$ apart and hit their balls on the ground directly towards each other. The first player hits his ball at $6\,\text{m}\,\text{s}^{-1}$ and the other hits hers at $4\,\text{m}\,\text{s}^{-1}$. Both balls decelerate at $0.1\,\text{m}\,\text{s}^{-2}$. Find the distance from the first player when the balls collide.

**Workflow**
1. Measure both positions from the first player.
2. Ball 1: $6t-0.05t^2$. Ball 2: $90-(4t-0.05t^2)$.
3. Equate; take the root at which both balls are still moving.

<details>
<summary>Worked solution</summary>

$6t-0.05t^2+4t-0.05t^2=90 \Rightarrow t^2-100t+900=0 \Rightarrow t=10$ (or $90$, rejected — ball 2 stops at $t=40$).
Distance $=6(10)-0.05(100)=55\,\text{m}$.

</details>

### Sample Q12 — Skier: total distance from a $v$–$t$ sketch

The sketch shows a velocity–time graph for a skier going down a slope: $v$ rises linearly from $0$ to $2v$ over $0\le t'\le t$; falls linearly from $2v$ to $v$ over $t\le t'\le5t$; then falls linearly to $0$ at $7t$. Given that the skier covers $80\,\text{m}$ during the first stage of acceleration, find the total distance covered.

**Workflow**
1. First triangle gives $vt=80$.
2. Express every other area as a multiple of $vt$.

<details>
<summary>Worked solution</summary>

Stage 1: $\tfrac12(t)(2v)=vt=80$. Stage 2: $\tfrac12(2v+v)(4t)=6vt$. Stage 3: $\tfrac12(2t)(v)=vt$.
Total $=8vt=640\,\text{m}$.

</details>

### Sample Q13 — Fly between two trains *(Proof)*

Two trains are travelling towards each other, one heading north at a constant speed of $u\,\text{m}\,\text{s}^{-1}$ and the other heading south at a constant speed of $v\,\text{m}\,\text{s}^{-1}$. When the trains are a distance $d\,\text{m}$ apart, a fly leaves the northbound train at a constant speed of $w\,\text{m}\,\text{s}^{-1}$. As soon as it reaches the other train, it instantly turns back travelling at $w\,\text{m}\,\text{s}^{-1}$ in the other direction. Show that the fly meets the southbound train having travelled a distance of $\dfrac{wd}{w+v}$ and returns to the northbound train when the train has travelled a distance of $\dfrac{2uwd}{(w+v)(w+u)}$.

**Workflow**
1. Closing speed of fly and southbound train $=w+v$ → time $d/(w+v)$.
2. Gap between the trains at that moment $=d-(u+v)\cdot\dfrac d{w+v}$.
3. Closing speed of fly and northbound train $=w+u$ → return time.
4. Northbound train distance $=u\times$ (total time); simplify.

<details>
<summary>Worked solution</summary>

Outward: $t_1=\dfrac d{w+v}$, fly distance $=\dfrac{wd}{w+v}$. ✓
Gap then: $d-\dfrac{(u+v)d}{w+v}=\dfrac{(w-u)d}{w+v}$, so $t_2=\dfrac{(w-u)d}{(w+v)(w+u)}$.
Northbound train: $u(t_1+t_2)=\dfrac{ud\,[(w+u)+(w-u)]}{(w+v)(w+u)}=\dfrac{2uwd}{(w+v)(w+u)}$. ✓

</details>

### Sample Q14 — Overtaking with equal deceleration *(Proof)*

Two cars are on the same straight road, the first one $s\,\text{m}$ ahead of the second and travelling in the same direction. The first car is moving at initial speed $v\,\text{m}\,\text{s}^{-1}$ away from the second car. The second car is moving at initial speed $u\,\text{m}\,\text{s}^{-1}$, where $u>v$. Both cars decelerate at a constant rate of $a\,\text{m}\,\text{s}^{-2}$.

**a.** Show that the second car overtakes at time $t=\dfrac s{u-v}$ irrespective of the deceleration, provided the cars do not come to rest before the second one passes.

**b.** Show also that the distance from the starting point of the second car to the point where it overtakes depends on $a$ and find a formula for that distance.

**Workflow**
1. Origin at the second car. Positions: $ut-\tfrac12at^2$ and $s+vt-\tfrac12at^2$.
2. Equate — the $\tfrac12at^2$ terms cancel.
3. Substitute $t$ back into the second car's position.

<details>
<summary>Worked solution</summary>

**a.** $ut-\tfrac12at^2=s+vt-\tfrac12at^2 \Rightarrow (u-v)t=s \Rightarrow t=\dfrac s{u-v}$ — independent of $a$.

**b.** Distance $=\dfrac{us}{u-v}-\dfrac{as^2}{2(u-v)^2}$, which contains $a$.

</details>

### Sample Q15 — Woman walking (9709/43/O/N/11 Q1)

A woman walks in a straight line. The woman's velocity $t$ seconds after passing through a fixed point $A$ on the line is $v\,\text{m}\,\text{s}^{-1}$. The graph of $v$ against $t$ consists of 4 straight line segments: from $(0,1.5)$ to $(30,2.1)$, to $(40,0)$, to $(52,-2.2)$, to $(60,0)$. The woman is at the point $B$ when $t=60$. Find

**a.** the woman's acceleration for $0<t<30$ and for $30<t<40$, **[3]**

**b.** the distance $AB$, **[2]**

**c.** the total distance walked by the woman. **[1]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q1 November 2011*

**Workflow**
1. Gradients of the first two segments.
2. Area above the axis (0–40) and area below (40–60), separately.
3. $AB$ = above − below; total distance = above + below.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{2.1-1.5}{30}=0.02\,\text{m}\,\text{s}^{-2}$; $a=\dfrac{0-2.1}{10}=-0.21\,\text{m}\,\text{s}^{-2}$.

**b.** Above: $\tfrac12(1.5+2.1)(30)+\tfrac12(10)(2.1)=54+10.5=64.5\,\text{m}$. Below: $\tfrac12(20)(2.2)=22\,\text{m}$. $AB=64.5-22=42.5\,\text{m}$.

**c.** $64.5+22=86.5\,\text{m}$.

</details>

### Sample Q16 — Car from $A$ to $B$ (9709/43/O/N/13 Q5)

A car travels in a straight line from $A$ to $B$, a distance of $12\,\text{km}$, taking $552$ seconds. The car starts from rest at $A$ and accelerates for $T_1\,\text{s}$ at $0.3\,\text{m}\,\text{s}^{-2}$, reaching a speed of $V\,\text{m}\,\text{s}^{-1}$. The car then continues to move at $V\,\text{m}\,\text{s}^{-1}$ for $T_2\,\text{s}$. It then decelerates for $T_3\,\text{s}$ at $1\,\text{m}\,\text{s}^{-2}$, coming to rest at $B$.

**a.** Sketch the velocity–time graph for the motion and express $T_1$ and $T_3$ in terms of $V$. **[3]**

**b.** Express the total distance travelled in terms of $V$ and show that $13V^2-3312V+72000=0$. Hence find the value of $V$. **[5]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q5 November 2013*

**Workflow**
1. Trapezium-shaped $v$–$t$ graph; $T=\Delta v/a$ for each sloping side.
2. $T_2=552-T_1-T_3$.
3. Area $=12000$ (convert km to m!) → quadratic.
4. Reject the root that makes $T_2<0$.

<details>
<summary>Worked solution</summary>

**a.** $T_1=\dfrac V{0.3}=\dfrac{10V}3$, $T_3=V$.

**b.** $T_2=552-\dfrac{13V}3$. Distance $=\tfrac12V\cdot\dfrac{10V}3+V\left(552-\dfrac{13V}3\right)+\tfrac12V^2=552V-\dfrac{13V^2}6=12000$
$\Rightarrow 13V^2-3312V+72000=0 \Rightarrow V=\dfrac{3312\pm2688}{26}=24$ or $230.8$.
$V=230.8$ gives $T_2<0$, so $V=24$.

</details>

### Sample Q17 — Particle between $A$ and $B$ (9709/42/O/N/10 Q6)

The diagram shows the velocity–time graph for a particle $P$ which travels on a straight line $AB$, where $v\,\text{m}\,\text{s}^{-1}$ is the velocity of $P$ at time $t\,\text{s}$. The graph consists of five straight line segments. The particle starts from rest when $t=0$ at a point $X$ on the line between $A$ and $B$ and moves towards $A$. The particle comes to rest at $A$ when $t=2.5$.

**a.** Given that the distance $XA$ is $4\,\text{m}$, find the greatest speed reached by $P$ during this stage of the motion. **[2]**

**b.** In the second stage, $P$ starts from rest at $A$ when $t=2.5$ and moves towards $B$. The distance $AB$ is $48\,\text{m}$. The particle takes $12\,\text{s}$ to travel from $A$ to $B$ and comes to rest at $B$. For the first $2\,\text{s}$ of this stage $P$ accelerates at $3\,\text{m}\,\text{s}^{-2}$, reaching a velocity of $V\,\text{m}\,\text{s}^{-1}$. Find the value of $V$. **[2]**

**c.** Find the value of $t$ at which $P$ starts to decelerate during this stage. **[3]**

**d.** Find the deceleration of $P$ immediately before it reaches $B$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q6 November 2010*

**Workflow**
1. Stage 1 is a triangle below the axis: area $=4$ with base $2.5$.
2. Stage 2: $V=u+at$.
3. Let the constant-speed time be $T$; trapezium area $=48$ with total base $12$.
4. Deceleration time $=12-2-T$; deceleration $=V/\text{that time}$.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(2.5)v_{\max}=4 \Rightarrow v_{\max}=3.2\,\text{m}\,\text{s}^{-1}$.

**b.** $V=0+3(2)=6$.

**c.** $\tfrac12(2)(6)+6T+\tfrac12(10-T)(6)=36+3T=48 \Rightarrow T=4$. Deceleration starts at $t=2.5+2+4=8.5$.

**d.** Decelerates from $6$ to $0$ in $14.5-8.5=6\,\text{s}$: deceleration $=1\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q2, Q5, Q7, and Q8 cold (the deceleration sign nuance, the multi-stage graph method, the sign-splitting trap, and handling a discontinuity — the question types most likely to trip you up on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 1 of 9 in Mechanics (Paper 4).** Next up: **Chapter 2 — Force and motion in one dimension**.
