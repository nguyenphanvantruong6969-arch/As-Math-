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

- Distance and speed are scalars; displacement, velocity and acceleration are vectors — in one dimension, a vector is simply a signed number.
- "Deceleration" means the *speed* is decreasing; the signed acceleration can still come out positive if the particle is moving in the negative direction.
- A displacement–time graph shows the position of a particle at different times. The gradient is equal to the velocity.
- A velocity–time graph shows how quickly a particle is moving at a given time. The gradient is equal to the acceleration. The area under the graph is equal to the displacement.
- The equations of constant acceleration are:
$$v=u+at \qquad s=\tfrac12(u+v)t \qquad s=ut+\tfrac12at^2 \qquad s=vt-\tfrac12at^2 \qquad v^2=u^2+2as$$
- In a multi-stage problem, each phase of the journey is analysed separately, using its own values of $u$, $v$, $a$, $s$, and $t$ — then the phase results are combined to answer the question.
- Total distance travelled is not the same as displacement whenever the direction of motion changes: split the motion at every point where the velocity is zero (or changes sign), and add the size of each part.
- A discontinuity — an instantaneous change of velocity, such as a collision — shows as a vertical jump on a velocity–time graph, but only as a sharp corner (a jump in gradient) on a displacement–time graph. Displacement itself can never jump.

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

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q2, Q5, Q7, and Q8 cold (the deceleration sign nuance, the multi-stage graph method, the sign-splitting trap, and handling a discontinuity — the question types most likely to trip you up on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the Cambridge 9709 syllabus's own stated objectives, the coursebook's stated chapter/section structure (as provided), and general 9709 Mechanics knowledge — not from direct PapaCambridge/zNotes/coursebook browsing. The worked examples and practice set are original, written in the same style as real 9709/4 and coursebook-style questions, but I don't have exact verified paper/session codes for this topic to cite. If you send a real end-of-chapter set, I'll fold it in with full citations the same way the Pure Mathematics 1 files were extended.

---

**This is chapter 1 of 9 in Mechanics (Paper 4).** Next up: **Chapter 2 — Force and motion in one dimension**.
