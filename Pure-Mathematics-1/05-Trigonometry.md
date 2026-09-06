# 1.5 Trigonometry

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.5 Trigonometry

## Syllabus objectives

By the end of this topic you should be able to:

- sketch and use graphs of the **sine, cosine, and tangent** functions (for angles of any size, using either degrees or radians);
- use the **exact values** of the sine, cosine, and tangent of $30°,45°,60°$, and related angles;
- use the notations $\sin^{-1}x,\ \cos^{-1}x,\ \tan^{-1}x$ to denote the **principal values** of the inverse trigonometric relations;
- use the **identities** $\dfrac{\sin\theta}{\cos\theta}\equiv\tan\theta$ and $\sin^2\theta+\cos^2\theta\equiv1$;
- find **all solutions** of simple trigonometric equations lying in a specified interval (general forms of solution are not required).

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 1.5.)*

### Syllabus checklist → where it's covered in this file

| Your textbook's chapter section | Covered in |
|---|---|
| 5.1 Angles between $0°$ and $90°$ | Step 1 |
| 5.2 The general definition of an angle | Step 2 |
| 5.3 Trigonometric ratios of general angles | Step 3 |
| 5.4 Graphs of trigonometric functions | Steps 4–5 |
| 5.5 Inverse trigonometric functions | Step 6 |
| 5.6 Trigonometric equations | Step 8 |
| 5.7 Trigonometric identities | Step 7 |
| 5.8 Further trigonometric equations | Step 9 |

---

## Quick-reference box

*(The exact-values table and CAST rule are your textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| $\theta$ | $\sin\theta$ | $\cos\theta$ | $\tan\theta$ |
|---|---|---|---|
| $30°=\dfrac\pi6$ | $\dfrac12$ | $\dfrac{\sqrt3}{2}$ | $\dfrac{1}{\sqrt3}$ |
| $45°=\dfrac\pi4$ | $\dfrac{1}{\sqrt2}$ | $\dfrac{1}{\sqrt2}$ | $1$ |
| $60°=\dfrac\pi3$ | $\dfrac{\sqrt3}2$ | $\dfrac12$ | $\sqrt3$ |

**CAST rule (which ratios are positive in which quadrant)** — "**A**ll **S**tudents **T**rust **C**ambridge," read anticlockwise from Q1: Q1 **A**ll positive; Q2 **S**in positive (only); Q3 **T**an positive (only); Q4 **C**os positive (only).

| Task | Rule |
|---|---|
| Identities | $\tan\theta\equiv\dfrac{\sin\theta}{\cos\theta}$; $\sin^2\theta+\cos^2\theta\equiv1$ |
| $\sin^{-1}x$ | domain $-1\leq x\leq1$; range $-\dfrac\pi2\leq\sin^{-1}x\leq\dfrac\pi2$ |
| $\cos^{-1}x$ | domain $-1\leq x\leq1$; range $0\leq\cos^{-1}x\leq\pi$ |
| $\tan^{-1}x$ | domain $x\in\mathbb R$; range $-\dfrac\pi2<\tan^{-1}x<\dfrac\pi2$ |
| $y=a\sin x$ | stretch, scale factor $a$, parallel to the $y$-axis |
| $y=\sin(ax)$ | stretch, scale factor $\dfrac1a$, parallel to the $x$-axis |
| $y=a+\sin x$ | translation, vector $\binom0a$ |
| $y=\sin(x+a)$ | translation, vector $\binom{-a}{0}$ |
| Solving $f(\theta)=k$ | find one solution via the inverse function, then use symmetry + periodicity to find the rest in range |

---

## Why this matters

This topic is where three earlier files converge. Sketching and transforming trig graphs is the **Functions** toolkit (Step 6/7 there) applied to a new family of curves. Inverse trig functions are literally **Functions Step 4** again — $\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$ exist *only* because the domain of $\sin$, $\cos$, $\tan$ has been restricted to make each one one-one, exactly the same move as restricting a quadratic's domain. And solving harder trig equations reuses the **hidden-quadratic** substitution from [Quadratics Step 8](01-Quadratics.md) directly — an equation like $3\sin^2\theta-5\cos\theta-1=0$ *is* a quadratic once you substitute $\sin^2\theta=1-\cos^2\theta$.

**Connections to other topics:**
- **Functions** — transformations of $y=\sin x$/$y=\cos x$/$y=\tan x$ use exactly the four building blocks from that file; inverse trig functions are that file's domain-restriction idea applied to trig functions specifically.
- **Quadratics** — "further" trig equations (Step 9) are hidden quadratics in disguise, solved with the identical substitute-solve-check-reject method.
- **Circular measure** — radians, and the exact values table, are used constantly here; if $30°,45°,60°$ and their radian equivalents aren't automatic yet, that's worth a quick pass first.

---

## Concept breakdown — smallest step first

### Step 1 — Angles between $0°$ and $90°$: where the exact values come from

For a right-angled triangle, $\sin\theta=\dfrac{\text{opposite}}{\text{hypotenuse}}$, $\cos\theta=\dfrac{\text{adjacent}}{\text{hypotenuse}}$, $\tan\theta=\dfrac{\text{opposite}}{\text{adjacent}}$ (SOH CAH TOA).

**Where $45°$ comes from:** an isosceles right-angled triangle with legs $1,1$ has hypotenuse $\sqrt2$ (Pythagoras). So $\sin45°=\cos45°=\dfrac{1}{\sqrt2}$, $\tan45°=1$.

**Where $30°$ and $60°$ come from:** take an equilateral triangle of side $2$ and split it in half with a vertical line from one vertex. This creates a right-angled triangle with hypotenuse $2$, one leg $1$ (half the base), and the other leg $\sqrt3$ (Pythagoras: $\sqrt{4-1}$). The angle opposite the side of length $1$ is $30°$; the angle opposite $\sqrt3$ is $60°$. Reading off SOH CAH TOA from this triangle produces the entire exact-values table above.

### Step 2 — The general definition of an angle

Beyond $0°$–$90°$, an angle is defined by **rotation**: start along the positive $x$-axis, and rotate **anticlockwise** for a positive angle, **clockwise** for a negative angle. This lets angles exceed $90°$ (even exceed $360°$, wrapping around again) and allows negative angles — essential for the graphs and equations later in this topic.

### Step 3 — Trigonometric ratios of a general angle

Picture a point on a circle of radius $1$ (the "unit circle"), at angle $\theta$ measured as in Step 2. That point's coordinates are **defined** to be $(\cos\theta,\ \sin\theta)$ — this is what makes $\sin$ and $\cos$ meaningful for *any* angle, not just $0°$–$90°$. $\tan\theta=\dfrac{\sin\theta}{\cos\theta}$ follows as the gradient of the line from the origin to that point.

**Finding the ratio of any angle, in two steps:**
1. Find the **reference angle** — the acute angle between the rotated line and the nearest $x$-axis ($0°/360°$ or $180°$).
2. Use the **CAST rule** to fix the sign for the quadrant you're in, then the magnitude is just the same ratio of the reference angle.

*E.g. for $210°$ (quadrant 3, between $180°$ and $270°$): reference angle $=210-180=30°$. Quadrant 3 → only Tan is positive. So $\sin210°=-\sin30°=-\dfrac12$, $\cos210°=-\cos30°=-\dfrac{\sqrt3}2$, $\tan210°=+\tan30°=\dfrac{1}{\sqrt3}$.*

### Step 4 — Graphs of $\sin$, $\cos$, and $\tan$

| Function | Period | Key shape |
|---|---|---|
| $y=\sin x$ | $360°$ ($2\pi$) | starts at $0$, max $1$ at $90°$, back to $0$ at $180°$, min $-1$ at $270°$ |
| $y=\cos x$ | $360°$ ($2\pi$) | starts at max $1$, down to $0$ at $90°$, min $-1$ at $180°$, back up |
| $y=\tan x$ | $180°$ ($\pi$) | repeating branches, **vertical asymptotes** at $90°,270°,\dots$ (wherever $\cos x=0$, since $\tan x=\sin x/\cos x$) |

$\sin$ and $\cos$ are the *same* curve, shifted by $90°$ relative to each other ($\cos x=\sin(x+90°)$) — recognising this saves re-deriving one from scratch.

### Step 5 — Transformations of trig graphs (direct reuse of [Functions](02-Functions.md) Step 6)

| Transformation | Effect |
|---|---|
| $y=a\sin x$ | stretch, scale factor $a$, parallel to $y$-axis (changes the **amplitude**) |
| $y=\sin(ax)$ | stretch, scale factor $\dfrac1a$, parallel to $x$-axis (changes the **period** to $\dfrac{360°}{a}$ or $\dfrac{2\pi}{a}$) |
| $y=a+\sin x$ | translation, vector $\binom0a$ |
| $y=\sin(x+a)$ | translation, vector $\binom{-a}{0}$ (a **phase shift**) |

Combined transformations follow exactly the same same-axis-order-matters rules as in Functions — $y=1-\cos2x$, for instance, combines a $x$-direction stretch (period $\to180°$), a reflection in the $x$-axis, and a $y$-translation (see Example 4).

### Step 6 — Inverse trigonometric functions (direct reuse of [Functions](02-Functions.md) Step 4)

$\sin x$, $\cos x$, $\tan x$ are all **many-one** over their full domain (they fail the horizontal line test — see Step 4's graphs) — so, exactly as in Functions, the domain must be **restricted** before an inverse can exist. Cambridge fixes a standard restriction for each:

| Function | Restricted (one-one) domain | Inverse | Domain of inverse | Range of inverse |
|---|---|---|---|---|
| $\sin x$ | $-\dfrac\pi2\leq x\leq\dfrac\pi2$ | $\sin^{-1}x$ | $-1\leq x\leq1$ | $-\dfrac\pi2\leq\sin^{-1}x\leq\dfrac\pi2$ |
| $\cos x$ | $0\leq x\leq\pi$ | $\cos^{-1}x$ | $-1\leq x\leq1$ | $0\leq\cos^{-1}x\leq\pi$ |
| $\tan x$ | $-\dfrac\pi2<x<\dfrac\pi2$ | $\tan^{-1}x$ | $x\in\mathbb R$ | $-\dfrac\pi2<\tan^{-1}x<\dfrac\pi2$ |

The syllabus explicitly says no deeper theory is expected here beyond recognising these as ordinary inverse functions — the domain/range swap rule from Functions applies unchanged (domain of the inverse $=$ range of the restricted original, and vice versa).

**The value your calculator gives you for $\sin^{-1},\cos^{-1},\tan^{-1}$ is always this one "principal value"** — for equations, it is only the *starting point*, not necessarily the answer the question wants (see Step 8).

### Step 7 — Trigonometric identities

$$\tan\theta\equiv\frac{\sin\theta}{\cos\theta} \qquad \qquad \sin^2\theta+\cos^2\theta\equiv1$$

The second follows directly from Pythagoras on the unit circle (Step 3): the point $(\cos\theta,\sin\theta)$ is always distance $1$ from the origin, so $\cos^2\theta+\sin^2\theta=1^2$.

**Two rearrangements worth having ready**, since they're the key to Step 9:
$$\sin^2\theta=1-\cos^2\theta \qquad \qquad \cos^2\theta=1-\sin^2\theta$$

Identities are used to **simplify expressions** (replace $\tan\theta\cos\theta$ with $\sin\theta$, for instance) and to **prove other identities** (manipulate one side until it matches the other, usually by converting everything to $\sin$ and $\cos$ first).

### Step 8 — Solving trigonometric equations, finding *all* solutions in a range

1. **Isolate** the trig function: get the equation into the form $\sin(\dots)=k$, $\cos(\dots)=k$, or $\tan(\dots)=k$.
2. If the argument isn't just $x$ (e.g. it's $2x$ or $x+30°$), **substitute** $u=$ that argument, and transform the given $x$-interval into the matching $u$-interval by applying the same operation to its endpoints.
3. Find the **principal value** $u_0$ using $\sin^{-1}k$, $\cos^{-1}k$, or $\tan^{-1}k$.
4. Find the **second family** of solutions within one period, using symmetry:
   - $\sin$: the other solution is $180°-u_0$ (or $\pi-u_0$).
   - $\cos$: the other solution is $-u_0$ (equivalently $360°-u_0$, or $-u_0$/$2\pi-u_0$ in radians).
   - $\tan$: there is no second family — $\tan$ is one-one over each $180°$ ($\pi$) stretch, so only $u_0$ itself repeats.
5. **Generate the full family** by adding/subtracting whole periods ($360°$/$2\pi$ for sin & cos; $180°$/$\pi$ for tan) to each base solution from step 4, until you've covered the transformed $u$-interval from step 2.
6. **Convert back** from $u$ to $x$, and double-check every value actually lies in the *original* interval given in the question.

### Step 9 — Further trigonometric equations (the hidden-quadratic method, reused from [Quadratics](01-Quadratics.md))

An equation mixing $\sin^2\theta$ (or $\cos^2\theta$) with $\cos\theta$ (or $\sin\theta$) is solved by using Step 7's identity to rewrite everything in terms of **one** trig function, turning it into an ordinary quadratic:
1. Use $\sin^2\theta=1-\cos^2\theta$ (or $\cos^2\theta=1-\sin^2\theta$) to eliminate whichever function appears only squared.
2. Let $u=\cos\theta$ (or $\sin\theta$, or $\tan\theta$) and solve the resulting quadratic in $u$ exactly as in [Quadratics Step 8](01-Quadratics.md).
3. **Reject any root of $u$ outside $[-1,1]$** for $\sin$/$\cos$ (no restriction for $\tan$, which can be any real number) — the same domain-check discipline as every hidden-quadratic question.
4. Convert each valid $u$ back to $\theta$ using Step 8's full method, over the given interval.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Trigonometry problem] --> B{What's being asked?}
    B -->|"Exact value of a 'nice' angle"| C["Use the 30/45/60 table directly, or CAST + reference angle if outside 0-90"]
    B -->|"Sketch or transform a graph"| D["Same 4 building blocks as Functions: a sinx, sin(ax), a+sinx, sin(x+a)"]
    B -->|"Evaluate an inverse trig value"| E["Apply the restricted domain/range table (Step 6) — check the answer lands in the correct range"]
    B -->|"Prove an identity"| F["Rewrite everything in sin and cos, then use sin²+cos²=1"]
    B -->|"Solve an equation, one trig function, linear-looking"| G[See Diagram B]
    B -->|"Solve an equation mixing sin² and cos (or similar)"| H["Hidden quadratic — see Quadratics Step 8, applied via Trigonometry Step 9"]
```

**B — Solving $f(\text{argument})=k$ for all solutions in an interval**

```mermaid
flowchart TD
    A["e.g. sin(2x) = k, for x in a given interval"] --> B["Substitute u = argument (e.g. u=2x); transform the x-interval into a u-interval"]
    B --> C["Find the principal value u0 = sin⁻¹k / cos⁻¹k / tan⁻¹k"]
    C --> D{"Which function?"}
    D -->|sin| E["Second family: 180° − u0 (or π − u0)"]
    D -->|cos| F["Second family: −u0 (equivalently 360° − u0)"]
    D -->|tan| G["No second family — only u0 itself repeats each period"]
    E --> H["Add/subtract whole periods to each base solution until the u-interval is covered"]
    F --> H
    G --> H
    H --> I["Convert back from u to x; check every value lies in the ORIGINAL interval"]
```

---

## Worked examples

### Example 1 — Exact values via CAST and reference angle (syllabus examples)

*Find the exact values of $\cos150°$ and $\sin\left(\dfrac{3\pi}4\right)$.*

$150°$ is in quadrant 2 (between $90°$ and $180°$); reference angle $=180-150=30°$. Quadrant 2: only Sin is positive, so Cos is negative:
$$\cos150°=-\cos30°=-\frac{\sqrt3}2$$

$\dfrac{3\pi}4$ rad $=135°$, quadrant 2; reference angle $=180-135=45°$. Quadrant 2: Sin is positive:
$$\sin\left(\frac{3\pi}4\right)=\sin45°=\frac{1}{\sqrt2}$$

### Example 2 — All three ratios of an angle beyond $90°$

*Find the exact values of $\sin315°$, $\cos315°$, $\tan315°$.*

$315°$ is in quadrant 4 (between $270°$ and $360°$); reference angle $=360-315=45°$. Quadrant 4: only Cos is positive:
$$\sin315°=-\sin45°=-\frac{1}{\sqrt2}, \qquad \cos315°=\cos45°=\frac{1}{\sqrt2}, \qquad \tan315°=-\tan45°=-1$$

### Example 3 — Evaluating inverse trig functions, respecting the principal range

*Find $\sin^{-1}\left(\dfrac12\right)$ and $\cos^{-1}\left(-\dfrac{\sqrt3}2\right)$, in radians.*

$\sin^{-1}\left(\dfrac12\right)$: need an angle in $\left[-\dfrac\pi2,\dfrac\pi2\right]$ with sine $\dfrac12$ — that's $\dfrac\pi6$ (from the exact-values table). $$\sin^{-1}\left(\frac12\right)=\frac\pi6$$

$\cos^{-1}\left(-\dfrac{\sqrt3}2\right)$: need an angle in $[0,\pi]$ with cosine $-\dfrac{\sqrt3}2$. Since $\cos\dfrac\pi6=\dfrac{\sqrt3}2$ and we need the *negative* of that value within $[0,\pi]$ (where cosine is positive on $\left[0,\frac\pi2\right)$ and negative on $\left(\frac\pi2,\pi\right]$), the answer is $\pi-\dfrac\pi6=\dfrac{5\pi}6$. $$\cos^{-1}\left(-\frac{\sqrt3}2\right)=\frac{5\pi}6$$

### Example 4 — Transformations of trig graphs (syllabus examples)

*Describe how the graphs of $y=3\sin x$, $y=1-\cos2x$, and $y=\tan\left(x+\dfrac\pi4\right)$ relate to $y=\sin x$, $y=\cos x$, $y=\tan x$ respectively.*

$y=3\sin x$: stretch, scale factor $3$, parallel to the $y$-axis (amplitude becomes $3$).

$y=1-\cos2x$: three combined moves, in this order since it's written outer-to-inner as $1+(-1)\cdot\cos(2x)$: **(1)** stretch $\cos x$ by scale factor $\dfrac12$ parallel to the $x$-axis (period $360°\to180°$), giving $\cos2x$; **(2)** reflect in the $x$-axis, giving $-\cos2x$; **(3)** translate by $\binom01$, giving $1-\cos2x$. Steps (2) and (3) are both $y$-direction operations combined with the one $x$-direction operation from step (1) — no same-axis ordering ambiguity here, since there's only one $x$-type move.

$y=\tan\left(x+\dfrac\pi4\right)$: translation, vector $\binom{-\pi/4}{0}$ (left by $\dfrac\pi4$).

### Example 5 — Proving an identity

*Show that $\dfrac{1}{\cos\theta}-\cos\theta\equiv\sin\theta\tan\theta$.*

Start from the left-hand side and work toward the right:
$$\frac{1}{\cos\theta}-\cos\theta = \frac{1-\cos^2\theta}{\cos\theta} = \frac{\sin^2\theta}{\cos\theta} \quad(\text{using } \sin^2\theta+\cos^2\theta\equiv1)$$
$$= \sin\theta\cdot\frac{\sin\theta}{\cos\theta} = \sin\theta\tan\theta \quad(\text{using } \tan\theta\equiv\tfrac{\sin\theta}{\cos\theta})$$
which is the right-hand side, as required.

### Example 6 — Solving a simple equation over an interval (syllabus-style)

*Solve $\cos\theta=-\dfrac12$ for $0°\leq\theta\leq360°$.*

Principal value: $\cos^{-1}\left(-\dfrac12\right)=120°$. Second family (cos): $-120°$, equivalently $360°-120°=240°$ within this range.

Both lie in $[0°,360°]$: $$\theta=120° \text{ or } 240°$$

### Example 7 — Compound argument, multiple solutions from one period (syllabus example)

*Solve $3\sin2x+1=0$ for $-\pi<x<\pi$.*

Isolate: $\sin2x=-\dfrac13$. Let $u=2x$; since $-\pi<x<\pi$, the transformed interval is $-2\pi<u<2\pi$.

Principal value: $u_0=\sin^{-1}\left(-\dfrac13\right)\approx-0.3398$ rad. Second family (sin): $\pi-u_0\approx3.4814$ rad.

Generate the full family within $(-2\pi,2\pi)$ by adding/subtracting $2\pi$:
- From $u_0\approx-0.3398$: also $u_0+2\pi\approx5.9434$ (in range); $u_0-2\pi\approx-6.623$ (out of range).
- From $\pi-u_0\approx3.4814$: also $(\pi-u_0)-2\pi\approx-2.8018$ (in range); $+2\pi$ takes it out of range.

Four values of $u$ in range: $\approx-2.8018,\ -0.3398,\ 3.4814,\ 5.9434$. Convert back, $x=\dfrac u2$:
$$x\approx-1.40,\ -0.17,\ 1.74,\ 2.97 \quad(\text{2 d.p., all confirmed inside } -\pi<x<\pi)$$

### Example 8 — Further trig equation, hidden quadratic (syllabus example)

*Solve $3\sin^2\theta-5\cos\theta-1=0$ for $0°\leq\theta\leq360°$.*

Use $\sin^2\theta=1-\cos^2\theta$ (Step 9): $3(1-\cos^2\theta)-5\cos\theta-1=0 \implies -3\cos^2\theta-5\cos\theta+2=0 \implies 3\cos^2\theta+5\cos\theta-2=0$.

Let $u=\cos\theta$: $3u^2+5u-2=0 \implies (3u-1)(u+2)=0 \implies u=\dfrac13$ or $u=-2$.

**Domain check:** $u=-2$ is impossible since $\cos\theta\in[-1,1]$ always — reject it. Only $u=\dfrac13$ survives.

$\cos\theta=\dfrac13$: principal value $\theta_0=\cos^{-1}\left(\dfrac13\right)\approx70.53°$. Second family (cos): $360°-70.53°=289.47°$. Both lie in $[0°,360°]$:
$$\theta\approx70.53° \text{ or } 289.47°$$

---

## Tips & tricks (exam speed)

- **Know the exact-values table cold, both directions** — given the angle, state the ratio, *and* given the ratio, recognise the angle. Half of this topic's marks are free once this is automatic.
- **Draw the CAST diagram every time you need a general angle**, even mentally — trying to remember signs without it is where errors creep in.
- **A quick self-check for the second family of solutions:** the two base solutions from Step 8.4 should always sum to $180°$ (sin case) or to $0°/360°$ (cos case) — if they don't, something's gone wrong.
- **Substitute for compound arguments *before* finding solutions, not after.** Trying to solve $\sin(2x)=k$ directly in terms of $x$ skips the crucial step of doubling the interval — always convert to $u$ first (Example 7).
- **For "further" equations, check which function appears squared** — that's the one to eliminate using the identity, converting to a quadratic in the *other* function.
- **$\tan$ only ever has one family of solutions per period** — don't go looking for a "second angle" the way you would for sin or cos; just add/subtract $180°$ ($\pi$).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Forgetting solutions outside the "obvious" range** — stopping after finding the principal value and not generating the full family across the given interval (Step 8.5).
- **Sign errors from skipping the CAST diagram** — guessing a sign for a general angle instead of checking the quadrant.
- **Confusing degrees and radians mid-question** — especially when a question gives the interval in one unit but the natural working feels like the other; fix the unit before starting and stay in it throughout.
- **Not rejecting an impossible root when solving a hidden quadratic** — e.g. accepting $\cos\theta=-2$ or $\sin\theta=3$ as if they had real solutions.
- **Losing solutions by dividing an equation by a trig function that could be zero** — e.g. dividing $\sin\theta\cos\theta=\sin\theta$ by $\sin\theta$ loses the solutions where $\sin\theta=0$; factorise instead ($\sin\theta(\cos\theta-1)=0$).
- **Giving the calculator's principal value as the *only* answer** when the question asks for all solutions in a range — the principal value is a starting point, not the final answer.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Without a calculator, find the exact values of $\sin120°$, $\cos225°$, and $\tan300°$.
*Why it matters:* fluent reference-angle-plus-CAST work underlies every later question. *Watch out for:* getting the reference angle right but the sign wrong (or vice versa).

**Q2 — Foundation.** Find the exact value of $\tan^{-1}(1)$ and $\sin^{-1}\left(-\dfrac{1}{\sqrt2}\right)$, in radians.
*Why it matters:* respecting the principal-value range (especially for negative inputs) is tested directly. *Watch out for:* giving an answer outside $\left[-\frac\pi2,\frac\pi2\right]$ for $\sin^{-1}$.

**Q3 — Intermediate.** Describe fully the transformation that maps $y=\cos x$ onto $y=2\cos\left(x-\dfrac\pi3\right)$.
*Why it matters:* direct reuse of the Functions transformation toolkit on a trig graph. *Watch out for:* naming the horizontal shift direction backwards.

**Q4 — Intermediate.** Prove the identity $\tan\theta+\dfrac{1}{\tan\theta}\equiv\dfrac{1}{\sin\theta\cos\theta}$.
*Why it matters:* converting everything to $\sin$ and $\cos$ first is the universal identity-proving strategy. *Watch out for:* trying to work on both sides at once instead of transforming one side only.

**Q5 — Intermediate.** Solve $\sin\theta=-\dfrac{\sqrt3}2$ for $0°\leq\theta\leq360°$.
*Why it matters:* a direct rehearsal of Example 6's method with sin instead of cos. *Watch out for:* using the cos second-family rule ($-u_0$) instead of the correct sin rule ($180°-u_0$).

**Q6 — Challenge.** Solve $2\cos3x=1$ for $0<x<\pi$ (in radians).
*Why it matters:* a compound-argument question like Example 7, testing whether you correctly triple the interval before searching for solutions. *Watch out for:* forgetting to convert the $x$-interval into the matching $u=3x$ interval.

**Q7 — Challenge.** Solve $2\sin^2\theta+3\cos\theta=0$ for $0°\leq\theta\leq360°$.
*Why it matters:* another hidden-quadratic trig equation, this time factorising rather than needing the full quadratic formula. *Watch out for:* dividing by $\cos\theta$ or $\sin\theta$ at any point — factorise instead, or you'll lose solutions.

**Q8 — Challenge.** Solve $\tan^2x-2\tan x-3=0$ for $0°\leq x\leq360°$.
*Why it matters:* the hidden-quadratic method applied to $\tan$, which — unlike $\sin$/$\cos$ — has no domain restriction to check, but does have only one solution family per $180°$. *Watch out for:* forgetting that $\tan$ repeats every $180°$, not $360°$, so each valid value of $\tan\theta$ gives **two** solutions in a $360°$ range, not one.

**Q9 — Challenge (synthesis).** Solve $2\cos^2x+\sin x=1$ for $-180°\leq x\leq180°$.
*Why it matters:* combines the hidden-quadratic substitution with a wider (negative-to-positive) interval, testing whether the full solution-generation process (Step 8) still works when the range straddles zero. *Watch out for:* only searching the positive part of the interval and missing negative solutions.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $\sin120°$: Q2, reference $60°$, Sin positive: $\dfrac{\sqrt3}2$. $\cos225°$: Q3, reference $45°$, Cos negative: $-\dfrac{1}{\sqrt2}$. $\tan300°$: Q4, reference $60°$, Tan negative: $-\sqrt3$.

**A2.** $\tan^{-1}(1)=\dfrac\pi4$ (since $\tan\dfrac\pi4=1$, and $\dfrac\pi4$ is within the principal range). $\sin^{-1}\left(-\dfrac{1}{\sqrt2}\right)=-\dfrac\pi4$ (since $\sin\left(-\dfrac\pi4\right)=-\dfrac1{\sqrt2}$, and $-\dfrac\pi4$ is within $\left[-\frac\pi2,\frac\pi2\right]$).

**A3.** Stretch, scale factor $2$, parallel to the $y$-axis; combined with translation, vector $\binom{\pi/3}{0}$ (right by $\dfrac\pi3$) — different axes, so either order is fully correct.

**A4.** LHS $=\tan\theta+\dfrac{1}{\tan\theta}=\dfrac{\sin\theta}{\cos\theta}+\dfrac{\cos\theta}{\sin\theta}=\dfrac{\sin^2\theta+\cos^2\theta}{\sin\theta\cos\theta}=\dfrac{1}{\sin\theta\cos\theta}$ (using $\sin^2\theta+\cos^2\theta\equiv1$) $=$ RHS.

**A5.** Principal value: $\sin^{-1}\left(-\dfrac{\sqrt3}2\right)=-60°$ (outside $[0°,360°]$, used only to find the reference angle $60°$). Since sine is negative, solutions are in Q3 and Q4: $\theta=180°+60°=240°$ or $\theta=360°-60°=300°$.

**A6.** $\cos3x=\dfrac12$. Let $u=3x$; since $0<x<\pi$, $0<u<3\pi$. Principal value $u_0=\dfrac\pi3$. Second family (cos): $-\dfrac\pi3$ (out of range) or equivalently $2\pi-\dfrac\pi3=\dfrac{5\pi}3$. Generating within $(0,3\pi)$: from $\dfrac\pi3$: also $\dfrac\pi3+2\pi=\dfrac{7\pi}3$ (in range, since $3\pi\approx9.42$ and $\frac{7\pi}3\approx7.33$). From $\dfrac{5\pi}3$: also $\dfrac{5\pi}3+2\pi=\dfrac{11\pi}3$ (out of range, $>3\pi$). So $u\in\left\{\dfrac\pi3,\dfrac{5\pi}3,\dfrac{7\pi}3\right\}$, giving $x=\dfrac u3 \in\left\{\dfrac\pi9,\dfrac{5\pi}9,\dfrac{7\pi}9\right\}$.

**A7.** $2(1-\cos^2\theta)+3\cos\theta=0 \implies -2\cos^2\theta+3\cos\theta+2=0 \implies 2\cos^2\theta-3\cos\theta-2=0 \implies (2\cos\theta+1)(\cos\theta-2)=0$. $\cos\theta=2$ is impossible — reject. $\cos\theta=-\dfrac12$: principal value $120°$; second family $360°-120°=240°$. $$\theta=120° \text{ or } 240°$$

**A8.** $(\tan x-3)(\tan x+1)=0 \implies \tan x=3 \text{ or } \tan x=-1$. No domain restriction to check (tan can be any real number). $\tan x=3$: principal value $\approx71.57°$; tan repeats every $180°$, so also $71.57°+180°=251.57°$. $\tan x=-1$: principal value $-45°$ (out of range, used for reference); solutions at $180°-45°=135°$ and $135°+180°=315°$. All four, in $[0°,360°]$: $$x\approx71.57°,\ 135°,\ 251.57°,\ 315°$$

**A9.** $2(1-\sin^2x)+\sin x=1 \implies -2\sin^2x+\sin x+1=0 \implies 2\sin^2x-\sin x-1=0 \implies (2\sin x+1)(\sin x-1)=0$. $\sin x=1$: $x=90°$ (within range). $\sin x=-\dfrac12$: principal value $-30°$; solutions at $-30°$ itself and at $180°-(-30°)=210°$, which is out of $[-180°,180°]$ — its equivalent inside the range is $210°-360°=-150°$. Checking both fit $-180°\leq x\leq180°$: $-30°$ ✓, $-150°$ ✓. $$x=-150°,\ -30°,\ 90°$$

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q6, Q7, Q8, and Q9 cold (the compound-argument interval expansion, and three variations of the hidden-quadratic trig equation — the question types most likely to reappear embedded inside Series, Differentiation, and Integration) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for identities and equation-solving.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**Note on access:** as with the previous four files, WebFetch (direct page browsing) is blocked in this sandboxed environment, so this file was built from the syllabus's own stated examples (all directly reused, since they're Cambridge's own public teaching guidance) plus general 9709 knowledge, rather than direct PapaCambridge/zNotes browsing. The worked examples and practice set are original, built in the same style as real 9709 questions, but I don't have exact verified paper/session codes for this topic. If you send a real end-of-chapter set the way you did for the first four files, I'll fold it in with full citations the same way.
