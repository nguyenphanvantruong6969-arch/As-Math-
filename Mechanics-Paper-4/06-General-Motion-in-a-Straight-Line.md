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

- When acceleration is not constant, velocity and acceleration are found from displacement by differentiation: $v=\dfrac{ds}{dt}$, $a=\dfrac{dv}{dt}$.
- Velocity and displacement are found from acceleration (or velocity) by integration, using a given initial condition to fix the constant of integration.
- The velocity is at a maximum or minimum exactly when $a=0$.
- Displacement over an interval is the definite integral of velocity with respect to time; this is the calculus equivalent of "area under the velocity–time graph."
- The total distance travelled is found by splitting the motion at every instant where the velocity is zero, then adding the size (absolute value) of each part — the same sign-splitting idea as Chapter 1, now done by calculus.
- All techniques used here are restricted to Pure Mathematics 1: the power rule (including fractional and negative powers) and the $(at+b)^n$ rule.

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

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q6, and Q8 cold (the maximum-velocity method, sign-splitting via integration, the reverse-chain-rule pattern, and the full capstone total-distance calculation — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 6 of 9 in Mechanics (Paper 4).** Next up: **Chapter 7 — Momentum**.
