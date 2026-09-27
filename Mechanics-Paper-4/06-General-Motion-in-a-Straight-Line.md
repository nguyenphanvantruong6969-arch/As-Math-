# Chapter 6 — General motion in a straight line

**Paper:** Mechanics (9709/4) · **Coursebook chapter 6** (of 9) · **Cambridge 9709 syllabus reference:** the calculus part of 4.2 Kinematics of motion in a straight line — differentiation and integration with respect to time for motion where acceleration is **not** constant. *(Constant-acceleration motion, SUVAT, and the graphical work are [Chapter 1](01-Velocity-and-Acceleration.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.2) | Covered in |
|---|---|
| Use differentiation and integration with respect to time to solve problems concerning displacement, velocity, and acceleration *(restricted to techniques from Pure Mathematics 1)* | Steps 1–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| $s(t)\to v(t)\to a(t)$ | differentiate: $v=\dfrac{ds}{dt}$, $a=\dfrac{dv}{dt}=\dfrac{d^2s}{dt^2}$ |
| $a(t)\to v(t)\to s(t)$ | integrate: $v=\displaystyle\int a\,dt$, $s=\displaystyle\int v\,dt$ — fix each constant with a known initial value |
| Maximum/minimum velocity | solve $\dfrac{dv}{dt}=0$ (i.e. $a=0$); confirm with the second derivative or by comparing endpoints |
| Displacement over $[t_1,t_2]$ | $\displaystyle\int_{t_1}^{t_2}v\,dt$ |
| Total distance, if $v$ changes sign in the interval | split at every $t$ where $v=0$; sum $\left|\displaystyle\int v\,dt\right|$ over each piece (or, equivalently, sum $|\Delta s|$ between consecutive rest instants) |
| Allowed techniques | restricted to Pure Mathematics 1: the power rule (including fractional/negative powers) and the $(at+b)^n$ rule, for both differentiation and integration |

---

## Why this matters

[Chapter 1](01-Velocity-and-Acceleration.md) covered constant (or piecewise-constant) acceleration only. The moment acceleration genuinely **varies continuously** with time — given as a formula in $t$ rather than a constant — SUVAT no longer applies, and calculus takes over completely.

**Connections to other chapters:**
- **Chapter 1 (Velocity and acceleration)** — every idea (displacement, velocity, acceleration, the sign-splitting rule for distance) carries over unchanged; only the *method* for going between them changes, from SUVAT/graph-reading to differentiation/integration.
- **Pure Mathematics 1, Differentiation and Integration** — every derivative and integral here is exactly the power-rule and $(ax+b)^n$-rule work from those files, just applied to $t$ instead of $x$.

---

## Concept breakdown — smallest step first

### Step 1 — Why calculus is needed here

SUVAT (Chapter 1) assumes $a$ is constant. If a question instead gives $s$, $v$, or $a$ as a genuine function of $t$ (anything beyond a linear function of $t$ for $s$, say), the relationships between them must be found by **differentiating** or **integrating** with respect to time — the SUVAT formulae would give wrong answers if forced onto a non-constant-acceleration situation.

### Step 2 — Differentiating: $s(t)\to v(t)\to a(t)$

$$v=\frac{ds}{dt} \qquad\qquad a=\frac{dv}{dt}=\frac{d^2s}{dt^2}$$
Differentiate once for velocity, twice for acceleration — using exactly the power rule from Pure Mathematics 1 Differentiation (Example 1).

### Step 3 — Integrating: $a(t)\to v(t)\to s(t)$

$$v=\int a\,dt \qquad\qquad s=\int v\,dt$$
Each integration introduces a constant, pinned down by a stated initial condition (e.g. "starts from rest," "starts at $O$," or a given value of $v$ or $s$ at $t=0$) — exactly the method from Pure Mathematics 1 Integration (Example 2). Where $a$ or $v$ is given in $(at+b)^n$ form, the **reverse chain rule** is needed for the integration (Example 6).

### Step 4 — Maximum/minimum velocity

Since acceleration is $\dfrac{dv}{dt}$, the velocity is at a **turning point** (a candidate maximum or minimum) exactly when $a=0$. Solve $a=0$ for $t$, then confirm whether it's a maximum or minimum using the second derivative of $v$ (i.e. $\dfrac{da}{dt}$) or by comparing with the values of $v$ at the interval's endpoints (Example 3).

### Step 5 — Displacement and distance via definite integrals

Displacement over an interval $[t_1,t_2]$ is $\displaystyle\int_{t_1}^{t_2}v\,dt$ — the calculus equivalent of "area under the velocity–time graph" from Chapter 1. If $v$ **changes sign** within the interval, the same sign-splitting rule applies: split the integral at every $t$ where $v=0$, and sum the **absolute value** of each piece to get total distance, rather than the (possibly much smaller, or even zero) net displacement (Examples 5 and 8).

---

## Workflow diagrams

**A — Differentiate, or integrate?**

```mermaid
flowchart TD
    A["General-motion problem"] --> B{"What's given?"}
    B -->|"s(t)"| C["Differentiate once for v(t), again for a(t)"]
    B -->|"a(t) or v(t)"| D["Integrate; fix the constant using a stated initial condition"]
    C --> E{"Asked for a maximum/minimum velocity?"}
    D --> E
    E -->|Yes| F["Solve dv/dt = 0 (i.e. a = 0); confirm max/min"]
    E -->|No| G{"Asked for displacement or total distance over an interval?"}
    G -->|"Displacement"| H["∫ v dt over the interval — net (signed) value"]
    G -->|"Total distance"| I["Split at every t where v = 0 within the interval; sum |each piece|"]
```

---

## Worked examples

### Example 1 — Differentiation: velocity, acceleration, and rest points

*A particle moves so that $s=t^3-9t^2+24t$ ($t\geq0$). Find (a) $v$ and $a$, (b) the times when the particle is at rest, (c) the acceleration at those times.*

(a) $v=3t^2-18t+24$, $\quad a=6t-18$.
(b) $v=0$: $3(t^2-6t+8)=3(t-2)(t-4)=0 \implies t=2,4$.
(c) $a(2)=12-18=-6\,\text{m}\,\text{s}^{-2}$; $a(4)=24-18=6\,\text{m}\,\text{s}^{-2}$.

### Example 2 — Integration: velocity and displacement from acceleration

*A particle has initial velocity $2\,\text{m}\,\text{s}^{-1}$ at $O$, and acceleration $a=(6t-4)\,\text{m}\,\text{s}^{-2}$. Find $v(t)$ and $s(t)$.*

$v=\displaystyle\int(6t-4)\,dt=3t^2-4t+c_1$; at $t=0$, $v=2\implies c_1=2$: $v=3t^2-4t+2$.
$s=\displaystyle\int(3t^2-4t+2)\,dt=t^3-2t^2+2t+c_2$; at $t=0$, $s=0\implies c_2=0$: $s=t^3-2t^2+2t$.

### Example 3 — Maximum velocity

*A particle's velocity is $v=12t-3t^2\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq4$. Find the maximum velocity and when it occurs.*

$\dfrac{dv}{dt}=12-6t=0\implies t=2$. Second derivative $-6<0$, so this is a maximum. $v(2)=24-12=12\,\text{m}\,\text{s}^{-1}$ *(consistent with $v(0)=v(4)=0$ at the endpoints)*.

### Example 4 — Displacement via a definite integral (no sign change)

*A particle's velocity is $v=(4t+2)\,\text{m}\,\text{s}^{-1}$. Find its displacement between $t=1$ and $t=3$.*

$$\int_1^3(4t+2)\,dt=\left[2t^2+2t\right]_1^3=(18+6)-(2+2)=24-4=20\,\text{m}$$

### Example 5 — Displacement and distance, sign-splitting via integration

*A particle's velocity is $v=(8-2t)\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq6$. Find (a) its displacement, (b) the total distance travelled.*

$v=0$ at $t=4$. $\displaystyle\int_0^4(8-2t)\,dt=\left[8t-t^2\right]_0^4=32-16=16$. $\displaystyle\int_4^6(8-2t)\,dt=\left[8t-t^2\right]_4^6=(48-36)-(32-16)=12-16=-4$.

(a) displacement $=16+(-4)=12\,\text{m}$. (b) total distance $=16+4=20\,\text{m}$.

### Example 6 — Integration with the reverse chain rule

*A particle starts from rest and has acceleration $a=6(2t+1)^2\,\text{m}\,\text{s}^{-2}$. Find $v(t)$.*

$$v=\int6(2t+1)^2\,dt=6\times\frac{(2t+1)^3}{2\times3}+c=(2t+1)^3+c$$
At $t=0$, $v=0$: $0=1+c\implies c=-1$, so $v=(2t+1)^3-1$.

### Example 7 — A fractional power

*A particle moves so that $s=4t^{3/2}$ ($t\geq0$). Find $v(t)$ and $a(t)$.*

$$v=\frac{ds}{dt}=4\times\frac32t^{1/2}=6t^{1/2}=6\sqrt t \qquad\qquad a=\frac{dv}{dt}=6\times\frac12t^{-1/2}=3t^{-1/2}=\frac3{\sqrt t}$$

### Example 8 — Capstone: total distance for a cubic displacement

*A particle moves so that $s=t^3-6t^2+9t$ for $0\leq t\leq5$. Find the total distance travelled in this interval (not just the displacement).*

$v=3t^2-12t+9=3(t-1)(t-3)$, so $v=0$ at $t=1,3$ — the particle reverses direction twice. Evaluating $s$ at each key instant:
$$s(0)=0 \qquad s(1)=1-6+9=4 \qquad s(3)=27-54+27=0 \qquad s(5)=125-150+45=20$$
Distances between consecutive instants: $|4-0|=4$, $|0-4|=4$, $|20-0|=20$. **Total distance** $=4+4+20=28\,\text{m}$ (compare with the much smaller net **displacement**, $s(5)-s(0)=20\,\text{m}$, which happens to look similar here only because the last leg dominates).

---

## Tips & tricks (exam speed)

- **Check whether acceleration is actually constant before reaching for SUVAT** — if $s$, $v$, or $a$ is given as a genuine (non-linear) function of $t$, this chapter's calculus is the only correct method.
- **Never forget the constant of integration**, and pin it down immediately using the stated initial condition.
- **"Maximum/minimum velocity" means solve $a=0$**, not $v=0$ — a very common mix-up (Example 3).
- **For total distance, find every $t$ where $v=0$ inside the interval first**, then evaluate $s$ (or the definite integral) between each consecutive pair, and sum the absolute differences.
- **The $(at+b)^n$ reverse-chain-rule pattern applies here exactly as in Pure Mathematics 1 Integration** — remember the extra factor of $a$ in the denominator.
- **Fractional and negative powers of $t$ are fair game** (Example 7) — the ordinary power rule still applies without modification.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using SUVAT when acceleration is not actually constant.**
- **Forgetting the constant of integration**, or fixing it using the wrong condition.
- **Solving $v=0$ instead of $a=0$** when asked for a maximum or minimum velocity.
- **Reporting net displacement when total distance was asked for** (or vice versa) in a problem where velocity changes sign — always check for a sign change first.
- **Dividing by $a\times(n+1)$ incorrectly** (or forgetting the extra factor of $a$ entirely) when reversing the chain rule for an $(at+b)^n$ expression.
- **Sign errors evaluating a definite integral at its limits**, especially when a limit is $0$ or gives a negative intermediate value.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- $v=\dfrac{\mathrm ds}{\mathrm dt}$
- $a=\dfrac{\mathrm dv}{\mathrm dt}=\dfrac{\mathrm d^2s}{\mathrm dt^2}$
- $s=\displaystyle\int v\,\mathrm dt$
- $v=\displaystyle\int a\,\mathrm dt$
- *(Diagram)* displacement $s$ → velocity $v$ → acceleration $a$: **differentiate with respect to $t$** going right; **integrate with respect to $t$** going left.
- You may be able to check numerical differentiation and numerical integrals on your calculator. If you have an equation solver on your calculator, you may also find this helpful. However, you will need to show full working in the examination.

```mermaid
flowchart LR
    S[displacement s] -- differentiate w.r.t. t --> V[velocity v]
    V -- differentiate w.r.t. t --> A[acceleration a]
    A -- integrate w.r.t. t, + c --> V
    V -- integrate w.r.t. t, + c --> S
```

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| $v=\dot s$, $a=\dot v$ | Differentiate powers of $t$ (including fractional and negative powers) | Sample Q2, Q4, Q8 |
| $s=\int v\,dt$, $v=\int a\,dt$ | Integrate and **find the constant** from an initial/boundary condition; use definite integrals for distance between two times | Sample Q1, Q5, Q6 |
| Direction chain | Max/min velocity ⇒ $a=0$; at rest ⇒ $v=0$; "comes to rest" found by solving $v=0$ | Sample Q6, Q9 |
| Calculator checks | Verify a root or a definite integral numerically — but write every step | Sample Q9(c), Q12(e) |
| *(Implied)* Piecewise motion | At a join, velocity (and displacement) carry over; acceleration may jump | Sample Q2, Q3, Q4, Q7, Q8, Q11 |
| *(Implied)* Distance vs displacement | Split the integral where $v=0$ and add absolute values | Sample Q3 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle moves so that $s=t^3-6t^2+9t$ ($t\geq0$). Find (a) $v$ and $a$, (b) the times when the particle is at rest, (c) the acceleration at those times.
*Why it matters:* direct rehearsal of the differentiation route, mirroring Example 1. *Watch out for:* forgetting to factorise the resulting quadratic before solving $v=0$.

**Q2 — Foundation.** A particle has initial velocity $3\,\text{m}\,\text{s}^{-1}$ at $O$, and acceleration $a=(4t-2)\,\text{m}\,\text{s}^{-2}$. Find $v(t)$ and $s(t)$.
*Why it matters:* direct rehearsal of the integration route with a non-zero initial velocity, mirroring Example 2. *Watch out for:* applying the initial velocity condition to $s$ instead of $v$.

**Q3 — Intermediate.** A particle's velocity is $v=18t-3t^2\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq6$. Find the maximum velocity and when it occurs.
*Why it matters:* rehearsal of the maximum-velocity method, mirroring Example 3. *Watch out for:* forgetting to confirm it's a maximum (not a minimum) before reporting the answer.

**Q4 — Intermediate.** A particle's velocity is $v=(6t+1)\,\text{m}\,\text{s}^{-1}$. Find its displacement between $t=2$ and $t=5$.
*Why it matters:* direct rehearsal of a definite integral with no sign change, mirroring Example 4. *Watch out for:* substituting the limits in the wrong order.

**Q5 — Intermediate.** A particle's velocity is $v=(10-2t)\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq8$. Find (a) its displacement, (b) the total distance travelled.
*Why it matters:* a second rehearsal of sign-splitting via integration, mirroring Example 5. *Watch out for:* forgetting to split at $t=5$, where $v=0$.

**Q6 — Challenge.** A particle starts from rest and has acceleration $a=12(3t+1)^2\,\text{m}\,\text{s}^{-2}$. Find $v(t)$.
*Why it matters:* rehearsal of the reverse-chain-rule integration, mirroring Example 6. *Watch out for:* forgetting the extra factor of $3$ (the coefficient of $t$) in the denominator.

**Q7 — Challenge.** A particle moves so that $s=6t^{2/3}$ ($t>0$). Find $v(t)$ and $a(t)$.
*Why it matters:* rehearsal of differentiating a fractional power, mirroring Example 7. *Watch out for:* an arithmetic slip multiplying the fractional powers together.

**Q8 — Challenge (synthesis).** A particle moves so that $s=t^3-12t^2+36t$ for $0\leq t\leq8$. Find the total distance travelled in this interval.
*Why it matters:* the hardest question type in this chapter — a full capstone combining differentiation (to find rest points) with careful sign analysis, mirroring Example 8. *Watch out for:* reporting the net displacement instead of the total distance.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** (a) $v=3t^2-12t+9$, $a=6t-12$. (b) $v=0$: $3(t-1)(t-3)=0\implies t=1,3$. (c) $a(1)=-6\,\text{m}\,\text{s}^{-2}$; $a(3)=6\,\text{m}\,\text{s}^{-2}$.

**A2.** $v=\displaystyle\int(4t-2)\,dt=2t^2-2t+c_1$; at $t=0$, $v=3\implies c_1=3$: $v=2t^2-2t+3$.
$s=\displaystyle\int(2t^2-2t+3)\,dt=\dfrac{2t^3}3-t^2+3t+c_2$; at $t=0$, $s=0\implies c_2=0$: $s=\dfrac{2t^3}3-t^2+3t$.

**A3.** $\dfrac{dv}{dt}=18-6t=0\implies t=3$. Second derivative $-6<0$: a maximum. $v(3)=54-27=27\,\text{m}\,\text{s}^{-1}$.

**A4.** $\displaystyle\int_2^5(6t+1)\,dt=\left[3t^2+t\right]_2^5=(75+5)-(12+2)=80-14=66\,\text{m}$.

**A5.** $v=0$ at $t=5$. $\displaystyle\int_0^5(10-2t)\,dt=\left[10t-t^2\right]_0^5=50-25=25$. $\displaystyle\int_5^8(10-2t)\,dt=\left[10t-t^2\right]_5^8=(80-64)-(50-25)=16-25=-9$.
(a) displacement $=25-9=16\,\text{m}$. (b) total distance $=25+9=34\,\text{m}$.

**A6.** $v=\displaystyle\int12(3t+1)^2\,dt=12\times\dfrac{(3t+1)^3}{3\times3}+c=\dfrac{4(3t+1)^3}3+c$; at $t=0$, $v=0\implies 0=\dfrac43+c\implies c=-\dfrac43$: $v=\dfrac{4(3t+1)^3}3-\dfrac43=\dfrac43\left[(3t+1)^3-1\right]$.

**A7.** $v=\dfrac{ds}{dt}=6\times\dfrac23t^{-1/3}=4t^{-1/3}$. $a=\dfrac{dv}{dt}=4\times\left(-\dfrac13\right)t^{-4/3}=-\dfrac43t^{-4/3}$.

**A8.** $v=3t^2-24t+36=3(t^2-8t+12)=3(t-2)(t-6)$, so $v=0$ at $t=2,6$.
$s(0)=0$; $s(2)=8-48+72=32$; $s(6)=216-432+216=0$; $s(8)=512-768+288=32$.
Distances: $|32-0|=32$, $|0-32|=32$, $|32-0|=32$. **Total distance** $=32+32+32=96\,\text{m}$ (net displacement is only $s(8)-s(0)=32\,\text{m}$).

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Acceleration given as $a(t)$

**Seen in:** Q1, Q5, Q6, Q9, Q10

**Spot it:** Acceleration depends on time; SUVAT is not allowed.

**Workflow**

1. $v=\int a\,dt+c$; find $c$ from the initial speed
2. Max/min speed ⇒ $a=0$; at rest ⇒ $v=0$
3. $s=\int v\,dt+c$ (or a definite integral)
4. Solve for the time or distance asked

**Trap:** Forgetting the constant of integration.

### Type B — Velocity given as $v(t)$

**Seen in:** Q2, Q3, Q11, Q12

**Spot it:** $v$ is a function of $t$, often after a constant-acceleration stage.

**Workflow**

1. Differentiate for $a$
2. Integrate between the stage's limits for distance
3. Split at $v=0$ if direction changes
4. Add the stages' distances

**Trap:** Integrating from $t=0$ when the formula only applies from $t=16$.

### Type C — Displacement given as $s(t)$

**Seen in:** Q4

**Spot it:** Position is the given function.

**Workflow**

1. $v=\dfrac{ds}{dt}$, $a=\dfrac{dv}{dt}$ on each piece
2. Compare the values at the join
3. Max velocity: check where $v$ increases and decreases

**Trap:** Looking for $a=0$ when the maximum is at a join.

### Type D — Piecewise models: match at the join

**Seen in:** Q7, Q8

**Spot it:** Two formulae for different time intervals, with unknown constants.

**Workflow**

1. Continuity at the join (equal $a$ or $v$) gives one equation
2. Integrate each piece, carrying $v$ (and $s$) across
3. Use the given final value for the other constant
4. Criticise: look for jumps or corners at the join

**Trap:** Restarting $v$ at zero for the second piece.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (12 questions). Each has a **Workflow** and a hidden **Worked solution**.

```mermaid
flowchart TD
    A[What is given as a function of t?] --> B{s, v or a?}
    B -- s --> C[Differentiate: v = ds/dt, a = dv/dt]
    B -- a --> D[Integrate: v = integral a dt + c; use the initial speed for c]
    B -- v --> E[Differentiate for a; integrate for s]
    D --> F{Question asks for...}
    C --> F
    E --> F
    F -- max/min v --> G[Set a = 0]
    F -- comes to rest --> H[Set v = 0, solve]
    F -- distance --> I[Definite integral of v; split where v = 0]
    F -- several stages --> J[Match v and s at each join]
```

### Sample Q1 — Sledge on ice

A woman on a sledge moves in a straight line across horizontal ice. Her initial velocity is $2\,\text{m}\,\text{s}^{-1}$. Throughout the journey her acceleration is given by $a=-0.01t\,\text{m}\,\text{s}^{-2}$, where $t$ is the time from the start, in seconds. Find the distance that she travels before coming to rest. **[4]**

**Workflow**
1. $v=\int a\,dt$, constant from $v(0)=2$.
2. $v=0$ → stopping time.
3. $s=\int_0^T v\,dt$.

<details>
<summary>Worked solution</summary>

$v=2-0.005t^2$; $v=0 \Rightarrow t=20$. $s=\int_0^{20}(2-0.005t^2)\,dt=\left[2t-\tfrac{0.005}3t^3\right]_0^{20}=40-13.33=26.7\,\text{m}$.

</details>

### Sample Q2 — Constant then variable acceleration

A particle moves on a straight line, starting from rest at the point $O$. It travels from $O$ to $A$ with constant acceleration $0.2\,\text{m}\,\text{s}^{-2}$, taking $16\,\text{s}$ to reach $A$. The acceleration of the particle then changes so that the velocity, in $\text{m}\,\text{s}^{-1}$, is given by $v=t^{0.5}-0.8$ for $t>16$, where $t$ is the time, in seconds, from the start of the motion.

**a.** Find the acceleration of the particle immediately after passing through $A$. **[1]**

**b.** Find the distance travelled from $t=0$ to $t=36$. **[3]**

**Workflow**
1. (a) $a=\dfrac{dv}{dt}=0.5t^{-0.5}$ at $t=16$.
2. (b) Stage 1 by SUVAT; stage 2 by $\int_{16}^{36}v\,dt$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{0.5}{4}=0.125\,\text{m}\,\text{s}^{-2}$.

**b.** $OA=\tfrac12(0.2)(16^2)=25.6\,\text{m}$. $\int_{16}^{36}(t^{0.5}-0.8)\,dt=\left[\tfrac23t^{1.5}-0.8t\right]_{16}^{36}=115.2-29.87=85.33$. Total $\approx110.9\,\text{m}$.

</details>

### Sample Q3 — Collision reverses the motion

A particle, $P$, starts from rest at a point $O$ and travels in a horizontal straight line. For $0<t<20$, where $t$ is the time in s, the velocity of $P$ in $\text{m}\,\text{s}^{-1}$ is given by $v=1.2t-0.03t^2$. When $t=20$, $P$ collides with another particle. After the collision the direction of travel of $P$ is reversed. For $20<t<30$, the velocity of $P$ in $\text{m}\,\text{s}^{-1}$ is given by $v=0.3t-9$. The particle comes to rest and stops when $t=30$.

**a.** Find the speed of $P$ immediately before the collision and immediately after the collision. **[2]**

**b.** Find the total distance travelled by the particle. **[2]**

**Workflow**
1. Substitute $t=20$ into each formula (speed = magnitude).
2. Integrate each stage; the second stage has $v<0$, so take its absolute value.

<details>
<summary>Worked solution</summary>

**a.** Before: $24-12=12\,\text{m}\,\text{s}^{-1}$. After: $|6-9|=3\,\text{m}\,\text{s}^{-1}$.

**b.** $\int_0^{20}(1.2t-0.03t^2)\,dt=240-80=160$; $\left|\int_{20}^{30}(0.3t-9)\,dt\right|=15$. Total $175\,\text{m}$.

</details>

### Sample Q4 — Sledge: displacement given

A sledge moves down a slope in a straight line. At time $t\,\text{s}$ the displacement of the sledge from the start is $s\,\text{m}$, where $s=0.4t^2$ for $0\le t<10$ and $s=\left(7t-\dfrac{100}t-20\right)$ for $10\le t\le50$.

**a.** Find the maximum velocity of the sledge. **[3]**

**b.** Show that the acceleration instantaneously reduces by $1\,\text{m}\,\text{s}^{-2}$ at $t=10$. **[2]**

**Workflow**
1. Differentiate each piece; check where $v$ increases/decreases.
2. Differentiate again; compare the two accelerations at $t=10$.

<details>
<summary>Worked solution</summary>

**a.** $v=0.8t$ (increasing, $8$ at $t=10$); then $v=7+\dfrac{100}{t^2}$ (decreasing, $8$ at $t=10$). Maximum $8\,\text{m}\,\text{s}^{-1}$ at $t=10$.

**b.** $a=0.8$ before; $a=-\dfrac{200}{t^3}=-0.2$ just after. Change $=0.8-(-0.2)=1\,\text{m}\,\text{s}^{-2}$. ✓

</details>

### Sample Q5 — Particle in a tube

A particle travels in a tube, starting from rest. The particle does not come to rest again in the subsequent motion. At time $t\,\text{s}$, the particle has acceleration $a\,\text{m}\,\text{s}^{-2}$, given by $a=9000t$ until it reaches a velocity of $28\,125\,\text{m}\,\text{s}^{-1}$, along the direction of the tube. How far does the particle travel while it is accelerating? **[6]**

**Workflow**
1. $v=4500t^2$ (from rest). 2. Solve $v=28\,125$ for $t$. 3. $s=1500t^3$.

<details>
<summary>Worked solution</summary>

$4500t^2=28\,125 \Rightarrow t=2.5$; $s=1500(2.5)^3=23\,437.5\,\text{m}$.

</details>

### Sample Q6 — Maximum speed and stopping time *(Problem solving)*

A particle moves in a straight line, starting at time $t=0$ and continuing until it comes to rest. While it is moving the particle has acceleration $a\,\text{m}\,\text{s}^{-2}$, in the positive direction along the line. This acceleration is given by $a=0.1-0.01t$, where $t$ is the time from the start, in seconds. The particle starts with speed $4\,\text{m}\,\text{s}^{-1}$ and finishes with speed $0\,\text{m}\,\text{s}^{-1}$.

**a.** Find the maximum speed of the particle. **[4]**

**b.** Find the time when the particle comes to rest. **[2]**

**Workflow**
1. $v=4+0.1t-0.005t^2$.
2. Max: $a=0$. Rest: $v=0$ (positive root).

<details>
<summary>Worked solution</summary>

**a.** $a=0 \Rightarrow t=10$; $v=4+1-0.5=4.5\,\text{m}\,\text{s}^{-1}$.

**b.** $t^2-20t-800=0 \Rightarrow t=40\,\text{s}$.

</details>

### Sample Q7 — Piecewise acceleration model *(Proof, Modelling)*

A car is moving in a straight line. The acceleration, $a\,\text{m}\,\text{s}^{-2}$, at time $t\,\text{s}$ after the car starts to move is modelled as $a=A(1+4t)$ for $0\le t<1$ and $a=B\left(30-\dfrac{10}{t^2}\right)$ for $1\le t\le5$, where $A$ and $B$ are constants.

**a.** Show that $A=4B$. **[2]**

**b.** At $t=5$ the velocity of the car is $31\,\text{m}\,\text{s}^{-1}$ *(the screenshot reads "31.8" — see the note in the solution)*. Show that $A=1$. **[2]**

**c.** Work out the distance travelled in the time interval $0\le t\le5$. **[2]**

**d.** By considering the acceleration–time graph at $t=1$, criticise the model. **[1]**

**Workflow**
1. (a) The model is continuous at $t=1$: equate the two accelerations.
2. (b) Integrate each piece (from rest), matching $v$ at $t=1$.
3. (c) Integrate $v$ over each piece.
4. (d) Look at the **gradient** of the $a$–$t$ graph either side of $t=1$.

<details>
<summary>Worked solution</summary>

**a.** $5A=20B \Rightarrow A=4B$. ✓

**b.** $v=A(t+2t^2)$, so $v(1)=3A$; then $v=3A+B\left[30t+\tfrac{10}t\right]_1^t$, so $v(5)=3A+112B=3A+28A=31A$. $31A=31 \Rightarrow A=1$. ✓ *(If the printed value really is $31.8$, $A=1.03$ — the "show that" only works with $31$.)*

**c.** $B=\tfrac14$. $\int_0^1(t+2t^2)\,dt=\tfrac76$; for $1\le t\le5$: $v=7.5t+\tfrac{2.5}t-7$, $\int_1^5v\,dt=90+2.5\ln5-28=66.02$. Total $\approx67.2\,\text{m}$.

**d.** The acceleration is continuous at $t=1$ but its gradient jumps (from $4$ to $5$), giving a sharp corner — a sudden change in the rate at which acceleration changes, which a real car would not show.

</details>

### Sample Q8 — Through point $A$ (9709/42/M/J/14 Q4)

A particle $P$ moves on a straight line, starting from rest at a point $O$ of the line. The time after $P$ starts to move is $t\,\text{s}$, and the particle moves along the line with constant acceleration $\tfrac14\,\text{m}\,\text{s}^{-2}$ until it passes through a point $A$ at time $t=8$. After passing through $A$ the velocity of $P$ is $\tfrac12t^{2/3}\,\text{m}\,\text{s}^{-1}$.

**a.** Find the acceleration of $P$ immediately after it passes through $A$. Hence show that the acceleration of $P$ decreases by $\tfrac1{12}\,\text{m}\,\text{s}^{-2}$ as it passes through $A$. **[2]**

**b.** Find the distance moved by $P$ from $t=0$ to $t=27$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q4 June 2014*

**Workflow**
1. $a=\tfrac13t^{-1/3}$ at $t=8$; compare with $\tfrac14$.
2. SUVAT for $0\le t\le8$; $\int_8^{27}\tfrac12t^{2/3}\,dt$.

<details>
<summary>Worked solution</summary>

**a.** $a=\tfrac13\cdot\tfrac12=\tfrac16$; decrease $=\tfrac14-\tfrac16=\tfrac1{12}$. ✓

**b.** $OA=\tfrac12\cdot\tfrac14\cdot64=8$; $\int_8^{27}\tfrac12t^{2/3}\,dt=\left[0.3t^{5/3}\right]_8^{27}=0.3(243-32)=63.3$. Total $71.3\,\text{m}$.

</details>

### Sample Q9 — Hockey ball *(Problem solving)*

A hockey ball is hit so that it moves in a horizontal straight line with acceleration $a\,\text{m}\,\text{s}^{-2}$, along the direction of travel; $a=-0.6t$, where $t$ is the time from when the ball was hit, in seconds. The initial speed of the ball is $14\,\text{m}\,\text{s}^{-1}$.

**a.** Find the speed of the ball when it has travelled $57.5\,\text{m}$. **[4]**

**b.** Find the distance that the ball has travelled when the ball is first momentarily stationary. **[4]**

**c.** Find the value of $t$ when the ball has travelled $40\,\text{m}$. **[2]**

**Workflow**
1. $v=14-0.3t^2$, $s=14t-0.1t^3$.
2. (a) Cubic $t^3-140t+575=0$ — try small integers (factor theorem).
3. (b) $v=0$ → $t$ → $s$. (c) Cubic $t^3-140t+400=0$ — solve numerically, root before the stationary time.

<details>
<summary>Worked solution</summary>

**a.** $t=5$ is a root; $v=14-7.5=6.5\,\text{m}\,\text{s}^{-1}$.

**b.** $t=\sqrt{140/3}\approx6.83$; $s\approx95.64-31.88=63.8\,\text{m}$.

**c.** $t\approx3.06\,\text{s}$.

</details>

### Sample Q10 — $A$ variable, $B$ piecewise-constant (9709/41/M/J/15 Q6)

Two particles $A$ and $B$ start to move at the same instant from a point $O$. The particles move in the same direction along the same straight line. The acceleration of $A$ at time $t\,\text{s}$ after starting to move is $a\,\text{m}\,\text{s}^{-2}$, where $a=0.05-0.0002t$.

**a.** Find $A$'s velocity when $t=200$ and when $t=500$. **[4]**

**b.** $B$ moves with constant acceleration for the first $200\,\text{s}$ and has the same velocity as $A$ when $t=200$. $B$ moves with constant retardation from $t=200$ to $t=500$ and has the same velocity as $A$ when $t=500$. Find the distance between $A$ and $B$ when $t=500$. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q6 June 2015*

**Workflow**
1. $v_A=0.05t-0.0001t^2$; $s_A=0.025t^2-\tfrac{0.0001}3t^3$.
2. $B$: triangle-shaped $v$–$t$ graph with peak $6$ at $t=200$ — area.

<details>
<summary>Worked solution</summary>

**a.** $v(200)=10-4=6\,\text{m}\,\text{s}^{-1}$; $v(500)=25-25=0$.

**b.** $s_B=\tfrac12(500)(6)=1500\,\text{m}$; $s_A(500)=6250-4166.7=2083.3\,\text{m}$. Distance apart $\approx583\,\text{m}$.

</details>

### Sample Q11 — Vehicle: two velocity models (9709/42/M/J/10 Q7)

A vehicle is moving in a straight line. The velocity $v\,\text{m}\,\text{s}^{-1}$ at time $t\,\text{s}$ after the vehicle starts is given by $v=A(t-0.05t^2)$ for $0\le t\le15$ and $v=\dfrac B{t^2}$ for $t\ge15$, where $A$ and $B$ are constants. The distance travelled by the vehicle between $t=0$ and $t=15$ is $225\,\text{m}$.

**a.** Find the value of $A$ and show that $B=3375$. **[5]**

**b.** Find an expression in terms of $t$ for the total distance travelled by the vehicle when $t\ge15$. **[3]**

**c.** Find the speed of the vehicle when it has travelled a total distance of $315\,\text{m}$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q7 June 2010*

**Workflow**
1. $\int_0^{15}v\,dt=225$ → $A$. Continuity at $t=15$ → $B$.
2. $s=225+\int_{15}^tBt^{-2}\,dt$.
3. Solve $s=315$ for $t$, then $v=B/t^2$.

<details>
<summary>Worked solution</summary>

**a.** $A\left[\tfrac{t^2}2-\tfrac{0.05t^3}3\right]_0^{15}=56.25A=225 \Rightarrow A=4$. $v(15)=4(15-11.25)=15=\dfrac B{225} \Rightarrow B=3375$. ✓

**b.** $s=225+3375\left(\tfrac1{15}-\tfrac1t\right)=450-\dfrac{3375}t$.

**c.** $450-\dfrac{3375}t=315 \Rightarrow t=25$; $v=\dfrac{3375}{625}=5.4\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q12 — Two walkers from $A$ to $C$ *(Problem solving, Proof)*

Two walkers, $P$ and $Q$, travel along a straight track $ABC$. Both walkers start from point $A$ at time $t=0\,\text{s}$ and pass through point $B$ at time $t=10\,\text{s}$. They both finish at point $C$. $P$ starts from point $A$ with speed $2\,\text{m}\,\text{s}^{-1}$ and accelerates with constant acceleration $0.1\,\text{m}\,\text{s}^{-2}$ until reaching point $B$.

**a.** Show that the distance from $A$ to $B$ is $25\,\text{m}$. **[3]**

**b.** $Q$ starts from point $A$ and moves with speed $v_1\,\text{m}\,\text{s}^{-1}$, given by $v_1=0.003t^2+0.06t+k$. When $Q$ passes through point $B$ both walkers have the same speed. Find the speed of $P$ on reaching point $B$. **[2]**

**c.** Find the value of the constant $k$. **[3]**

**d.** $P$ moves from point $B$ to point $C$ with speed $v_2\,\text{m}\,\text{s}^{-1}$, given by $v_2=4-0.1t$, and comes to rest as $C$ is reached. Show that the distance from $A$ to $C$ is $70\,\text{m}$. **[4]**

**e.** $Q$ moves from point $B$ to point $C$ with speed $v_3\,\text{m}\,\text{s}^{-1}$, given by $v_3=0.4t-0.01t^2$. Show that $Q$ reaches point $C$ first. **[3]**

**Workflow**
1. (a)(b) SUVAT for $P$.
2. (c) $v_1(10)=3$.
3. (d) $v_2=0$ at $t=40$; $\int_{10}^{40}v_2\,dt$.
4. (e) Find when $\int_{10}^Tv_3\,dt=45$ and compare $T$ with $40$.

<details>
<summary>Worked solution</summary>

**a.** $s=2(10)+\tfrac12(0.1)(100)=25\,\text{m}$. ✓

**b.** $v=2+0.1(10)=3\,\text{m}\,\text{s}^{-1}$.

**c.** $0.3+0.6+k=3 \Rightarrow k=2.1$. (Check: $\int_0^{10}v_1\,dt=1+3+21=25$ ✓.)

**d.** $\int_{10}^{40}(4-0.1t)\,dt=\left[4t-0.05t^2\right]_{10}^{40}=80-35=45$; $AC=25+45=70\,\text{m}$. ✓

**e.** $\int_{10}^T(0.4t-0.01t^2)\,dt=45 \Rightarrow 0.2T^2-\tfrac{T^3}{300}=61.67 \Rightarrow T\approx22.1\,\text{s}<40\,\text{s}$, so $Q$ reaches $C$ first. ✓

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q6, and Q8 cold (the maximum-velocity method, sign-splitting via integration, the reverse-chain-rule pattern, and the full capstone total-distance calculation — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 6 of 9 in Mechanics (Paper 4).** Next up: **Chapter 7 — Momentum**.
