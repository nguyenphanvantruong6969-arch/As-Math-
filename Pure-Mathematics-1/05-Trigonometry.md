# 1.5 Trigonometry

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.5 Trigonometry

## Syllabus objectives

By the end of this topic you should be able to:

- sketch and use graphs of the **sine, cosine, and tangent** functions (for angles of any size, using either degrees or radians);
- use the **exact values** of the sine, cosine, and tangent of $30°,45°,60°$, and related angles;
- use the notations $\sin^{-1}x,\ \cos^{-1}x,\ \tan^{-1}x$ to denote the **principal values** of the inverse trigonometric relations;
- use the **identities** $\dfrac{\sin\theta}{\cos\theta}\equiv\tan\theta$ and $\sin^2\theta+\cos^2\theta\equiv1$;
- find **all solutions** of simple trigonometric equations lying in a specified interval (general forms of solution are not required).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.5.)*

### Syllabus checklist → where it's covered in this file

| Textbook chapter section | Covered in |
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

*(The exact-values table and CAST rule are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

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

Combined transformations follow exactly the same axis-order-matters rules as in Functions — $y=1-\cos2x$, for instance, combines an $x$-direction stretch (period $\to180°$), a reflection in the $x$-axis, and a $y$-translation (see Example 4).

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
   - $\cos$: the other solution is $-u_0$, equivalently $360°-u_0$ — or, in radians, $-u_0$ or $2\pi-u_0$.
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
- **A quick self-check for the second family of solutions:** the two base solutions from Step 8.4 should always sum to $180°$ (sin case) or to $0°/360°$ (cos case) — this is a formula check only (it holds by construction, even starting from a wrong principal value), so it catches an arithmetic slip in the "subtract from $180°$" step itself, but it can't catch an incorrect principal value in the first place.
- **Substitute for compound arguments *before* finding solutions, not after.** Trying to solve $\sin(2x)=k$ directly in terms of $x$ skips the crucial step of doubling the interval — always convert to $u$ first (Example 7).
- **For "further" equations, check which function appears squared** — that's the one to eliminate using the identity, converting to a quadratic in the *other* function.
- **$\tan$ only ever has one family of solutions per period** — don't go looking for a "second angle" the way you would for sin or cos; just add/subtract $180°$ ($\pi$).
- **$\cos^{-1}(y)=0$ or $\pi$, and $\sin^{-1}(y)=\pm\dfrac\pi2$, are boundary shortcuts.** If an equation says $\cos^{-1}(\text{expression})=\pi$, that means the expression itself must equal $\cos\pi=-1$ — no need to think about inverse functions further, just solve expression $=-1$ directly (see Verified R4).
- **Clear any trig fractions *before* reaching for $\sin^2+\cos^2=1$.** If $\sin\theta$ or $\cos\theta$ sits in a denominator, multiply through first to get a polynomial equation in $\sin\theta$/$\cos\theta$ — only then substitute the identity (see Verified R6, R11, R15, R16).
- **A "hence" part can *narrow* the interval, not just widen it.** Example 7 widened the search interval (compound argument $2x$ needs double the range). But a "hence solve for $\frac\theta2$" question does the opposite: reuse the wider equation's full solution set, then keep only the ones that fall inside the *narrower* transformed interval (see Verified R10).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Forgetting solutions outside the "obvious" range** — stopping after finding the principal value and not generating the full family across the given interval (Step 8.5).
- **Sign errors from skipping the CAST diagram** — guessing a sign for a general angle instead of checking the quadrant.
- **Confusing degrees and radians mid-question** — especially when a question gives the interval in one unit but the natural working feels like the other; fix the unit before starting and stay in it throughout.
- **Not rejecting an impossible root when solving a hidden quadratic** — e.g. accepting $\cos\theta=-2$ or $\sin\theta=3$ as if they had real solutions.
- **Losing solutions by dividing an equation by a trig function that could be zero** — e.g. dividing $\sin\theta\cos\theta=\sin\theta$ by $\sin\theta$ loses the solutions where $\sin\theta=0$; factorise instead ($\sin\theta(\cos\theta-1)=0$).
- **Giving the calculator's principal value as the *only* answer** when the question asks for all solutions in a range — the principal value is a starting point, not the final answer.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Set degree or radian mode before you start.** Examiner reports advise checking the mode before starting any trigonometry question, especially straight after a question that used the other unit. Read the interval to decide.
- **Radian answers go to 3 significant figures,** not 1 decimal place as for degrees.
- **Find every solution in the interval.** A common issue is finding only one solution when the question asks for all of them. Examiners note that the most direct route to third- and fourth-quadrant solutions was rarely used, and other methods often led to only one answer. Use the CAST diagram or the symmetry rules in Step 8.
- **Use only correct identities, and justify each line of a proof.** Weaker candidates used incorrect identities. In a proof, check that each line follows logically from the one before; start from one side and work to the other.

**Sources:** [Examiner report, June 2023](https://www.cambridgeinternational.org/Images/567737-june-2023-examiner-report.pdf) · [Examiner report, June 2021](https://examsolutions.s3.eu-west-2.amazonaws.com/exam+papers/maths/IAL/9709_s21_er.pdf) · [ExamPilot: 9709 Trigonometry](https://exampilot.io/cambridge/9709/pure-1/trigonometry)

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

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Eight questions carry exact Cambridge past-paper citations. These are real finals-level questions, several multi-part — treat this as the "final boss" set for the topic, to attempt once the practice set above feels comfortable.

**R1. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q1, June 2014.*** The diagram shows part of the graph of $y=a+b\sin x$. State the values of the constants $a$ and $b$.

**R2. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q2, November 2014.*** Find the value of $x$ satisfying the equation $\sin^{-1}(x-1)=\tan^{-1}(3)$.

**R3.** Given that $\theta$ is an acute angle measured in radians and that $\cos\theta=k$, find, in terms of $k$: (a) $\sin\theta$; (b) $\tan\theta$; (c) $\cos(\pi-\theta)$.

**R4.** Solve the equation $\cos^{-1}(8x^4+14x^2-16)=\pi$.

**R5.** Solve the equation $\sin2x=5\cos2x$, for $0°\leq x\leq180°$.

**R6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q3, November 2014.*** Solve the equation $\dfrac{13\sin^2\theta}{2+\cos\theta}+\cos\theta=2$ for $0°\leq\theta\leq180°$.

**R7.** Solve the equation $2\cos^2x=5\sin x-1$ for $0°\leq x\leq360°$.

**R8. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q3, November 2011.*** (a) Sketch, on a single diagram, the graphs of $y=\cos2\theta$ and $y=\dfrac12$, for $0\leq\theta\leq2\pi$. (b) Write down the number of roots of the equation $2\cos2\theta-1=0$ in the interval $0\leq\theta\leq2\pi$. (c) Deduce the number of roots of the equation $2\cos2\theta-1=0$ in the interval $10\pi\leq\theta\leq20\pi$.

**R9. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2011.*** (a) Show that the equation $2\tan^2\theta\sin^2\theta=1$ can be written in the form $2\sin^4\theta+\sin^2\theta-1=0$. (b) Hence solve the equation $2\tan^2\theta\sin^2\theta=1$ for $0°\leq\theta\leq360°$.

**R10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q4, November 2013.*** (a) Solve the equation $4\sin^2x+8\cos x-7=0$ for $0°\leq x\leq360°$. (b) Hence find the solution of the equation $4\sin^2\left(\dfrac12\theta\right)+8\cos\left(\dfrac12\theta\right)-7=0$ for $0°\leq\theta\leq360°$.

**R11.** (a) Prove the identity $\dfrac{\sin x\tan x}{1-\cos x}\equiv1+\dfrac{1}{\cos x}$. *(Only the part shown here is included.)*

**R14. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, November 2012.*** (a) Solve the equation $2\cos^2\theta=3\sin\theta$, for $0°\leq\theta\leq360°$. (b) The smallest positive solution of the equation $2\cos^2(n\theta)=3\sin(n\theta)$, where $n$ is a positive integer, is $10°$. State the value of $n$ and hence find the largest solution of this equation in the interval $0°\leq\theta\leq360°$.

**R15. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2013.*** (a) Show that $\dfrac{\sin\theta}{\sin\theta+\cos\theta}+\dfrac{\cos\theta}{\sin\theta-\cos\theta}\equiv\dfrac{1}{\sin^2\theta-\cos^2\theta}$. (b) Hence solve the equation $\dfrac{\sin\theta}{\sin\theta+\cos\theta}+\dfrac{\cos\theta}{\sin\theta-\cos\theta}=3$, for $0°\leq\theta<360°$.

**R16.** Show that the equation $\dfrac{4\cos\theta}{\tan\theta}+15=0$ can be expressed as $4\sin^2\theta-15\sin\theta-4=0$. *(Only the part shown here is included.)*

*(The review set's questions 12 and 13 are not included, which is why the numbering jumps from R11 to R14.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** Reading the graph: maximum $\approx3$, minimum $\approx-1$. Since $y=a+b\sin x$ has max $=a+b$ and min $=a-b$ (taking $b>0$): $a+b=3$ and $a-b=-1$. Adding: $2a=2\implies a=1$; then $b=2$. So $a=1,\ b=2$.

**Solution R2.** Let $\alpha=\tan^{-1}(3)$, so $\tan\alpha=3$ with $\alpha\in\left(0,\frac\pi2\right)$. In a right triangle with opposite $3$, adjacent $1$: hypotenuse $=\sqrt{10}$, so $\sin\alpha=\dfrac{3}{\sqrt{10}}$. Then $\sin^{-1}(x-1)=\alpha \implies x-1=\dfrac{3}{\sqrt{10}} \implies x=1+\dfrac{3}{\sqrt{10}}=1+\dfrac{3\sqrt{10}}{10}\approx1.949$. *(Check: $x-1\approx0.949\in[-1,1]$ ✓, valid for $\sin^{-1}$.)*

**Solution R3.** (a) $\sin\theta=\sqrt{1-k^2}$ (positive, since $\theta$ is acute). (b) $\tan\theta=\dfrac{\sin\theta}{\cos\theta}=\dfrac{\sqrt{1-k^2}}{k}$. (c) $\cos(\pi-\theta)=-\cos\theta=-k$ (quadrant 2 reference-angle result).

**Solution R4.** $\cos^{-1}(y)=\pi \implies y=\cos\pi=-1$ (using the boundary-value shortcut, Tips above). So $8x^4+14x^2-16=-1 \implies 8x^4+14x^2-15=0$. Let $u=x^2$: $8u^2+14u-15=0$; $\Delta=196+480=676=26^2$; $u=\dfrac{-14\pm26}{16}=\dfrac34$ or $-\dfrac52$. Reject $u=-\dfrac52$ (impossible, $u=x^2\geq0$). $u=\dfrac34 \implies x=\pm\dfrac{\sqrt3}{2}$.

**Solution R5.** $\cos2x\neq0$ here (if it were, $\sin2x$ would also have to be $0$, impossible simultaneously since $\sin^2+\cos^2=1$), so divide: $\tan2x=5$. Let $u=2x$; $x\in[0°,180°]\implies u\in[0°,360°]$. Principal value $\tan^{-1}5\approx78.69°$; tan repeats every $180°$: $u\approx78.69°$ or $258.69°$. $x=\dfrac u2\approx39.35°$ or $129.35°$.

**Solution R6.** Multiply by $(2+\cos\theta)$ (never zero, since $\cos\theta\geq-1$ makes $2+\cos\theta\geq1$): $13\sin^2\theta+\cos\theta(2+\cos\theta)=2(2+\cos\theta) \implies 13\sin^2\theta+2\cos\theta+\cos^2\theta=4+2\cos\theta \implies 13\sin^2\theta+\cos^2\theta=4$ (the $2\cos\theta$ cancels). Using $\sin^2\theta=1-\cos^2\theta$: $13(1-\cos^2\theta)+\cos^2\theta=4 \implies 13-12\cos^2\theta=4 \implies \cos^2\theta=\dfrac34 \implies \cos\theta=\pm\dfrac{\sqrt3}2$. In $[0°,180°]$: $\theta=30°$ or $150°$.

**Solution R7.** Using $\cos^2x=1-\sin^2x$: $2(1-\sin^2x)=5\sin x-1 \implies 2\sin^2x+5\sin x-3=0 \implies (2\sin x-1)(\sin x+3)=0$. Reject $\sin x=-3$. $\sin x=\dfrac12$: $x=30°$ or $150°$.

**Solution R8.** (a) $y=\cos2\theta$ completes two full oscillations between $-1$ and $1$ over $[0,2\pi]$ (period $\pi$); $y=\frac12$ is a horizontal line crossing it. (b) $\cos2\theta=\dfrac12$. Let $u=2\theta\in[0,4\pi]$. General solution $u=\pm\dfrac\pi3+2k\pi$, giving within $[0,4\pi]$: $\dfrac\pi3,\dfrac{5\pi}3,\dfrac{7\pi}3,\dfrac{11\pi}3$ — **4 roots**. (c) The equation has period $\pi$ in $\theta$ (since $\cos(2(\theta+\pi))=\cos(2\theta+2\pi)=\cos2\theta$), so every interval of length $2\pi$ contains exactly $4$ roots (by periodicity, same count as $[0,2\pi]$). The interval $[10\pi,20\pi]$ has length $10\pi$, i.e. $5$ times $2\pi$: **$5\times4=20$ roots**.

**Solution R9.** (a) $2\tan^2\theta\sin^2\theta=\dfrac{2\sin^2\theta}{\cos^2\theta}\cdot\sin^2\theta=\dfrac{2\sin^4\theta}{\cos^2\theta}$. Setting $=1$: $2\sin^4\theta=\cos^2\theta=1-\sin^2\theta \implies 2\sin^4\theta+\sin^2\theta-1=0$ ✓.
(b) Let $u=\sin^2\theta$: $2u^2+u-1=0 \implies (2u-1)(u+1)=0 \implies u=\dfrac12$ (rejecting $u=-1$, impossible). $\sin^2\theta=\dfrac12 \implies \sin\theta=\pm\dfrac{1}{\sqrt2}$. $\sin\theta=\dfrac1{\sqrt2}$: $\theta=45°$ or $135°$. $\sin\theta=-\dfrac1{\sqrt2}$: $\theta=225°$ or $315°$. *(All four avoid $\theta=90°,270°$ where $\tan\theta$ is undefined, so all are valid.)* $$\theta=45°,\ 135°,\ 225°,\ 315°$$

**Solution R10.** (a) Using $\sin^2x=1-\cos^2x$: $4(1-\cos^2x)+8\cos x-7=0 \implies 4\cos^2x-8\cos x+3=0 \implies (2\cos x-1)(2\cos x-3)=0$. Reject $\cos x=\dfrac32$. $\cos x=\dfrac12$: $x=60°$ or $300°$.
(b) This is part (a)'s equation with $x=\dfrac\theta2$. Since $\theta\in[0°,360°]$, $x=\dfrac\theta2\in[0°,180°]$ — a **narrower** range than part (a)'s full $[0°,360°]$. Of the two solutions found in (a), only $x=60°$ falls inside $[0°,180°]$ ($300°$ doesn't). So $\dfrac\theta2=60° \implies \theta=120°$ — the **only** solution.

**Solution R11.** $\dfrac{\sin x\tan x}{1-\cos x}=\dfrac{\sin x\cdot\frac{\sin x}{\cos x}}{1-\cos x}=\dfrac{\sin^2x}{\cos x(1-\cos x)}$. Using $\sin^2x=1-\cos^2x=(1-\cos x)(1+\cos x)$: $=\dfrac{(1-\cos x)(1+\cos x)}{\cos x(1-\cos x)}=\dfrac{1+\cos x}{\cos x}=\dfrac{1}{\cos x}+1$, matching the right-hand side.

**Solution R14.** (a) Using $\cos^2\theta=1-\sin^2\theta$: $2(1-\sin^2\theta)=3\sin\theta \implies 2\sin^2\theta+3\sin\theta-2=0 \implies (2\sin\theta-1)(\sin\theta+2)=0$. Reject $\sin\theta=-2$. $\sin\theta=\dfrac12$: $\theta=30°$ or $150°$.
(b) The general solution set for $\phi=n\theta$ is $\phi=30°+360k$ or $\phi=150°+360k$ (from part (a), extended periodically) — sorted ascending positive values: $30°,150°,390°,510°,750°,870°,\dots$. The **smallest** positive value is $\phi=30°$; since the smallest positive $\theta=10°$, and $\phi=n\theta$: $30=10n \implies n=3$. For the **largest** solution with $\theta\leq360°$, need $\phi=3\theta\leq1080°$. Listing valid $\phi\leq1080°$ from both families: $\{30,150,390,510,750,870\}$ — the largest is $\phi=870°$, giving $\theta=\dfrac{870}{3}=290°$.

**Solution R15.** (a) Combine over the common denominator $(\sin\theta+\cos\theta)(\sin\theta-\cos\theta)=\sin^2\theta-\cos^2\theta$: numerator $=\sin\theta(\sin\theta-\cos\theta)+\cos\theta(\sin\theta+\cos\theta)=\sin^2\theta-\sin\theta\cos\theta+\sin\theta\cos\theta+\cos^2\theta=\sin^2\theta+\cos^2\theta=1$ — the cross-terms cancel, leaving $\dfrac{1}{\sin^2\theta-\cos^2\theta}$ ✓.
(b) Using (a): $\dfrac{1}{\sin^2\theta-\cos^2\theta}=3 \implies \sin^2\theta-\cos^2\theta=\dfrac13$. Using $\sin^2\theta=1-\cos^2\theta$ (staying within the Pure 1 toolkit, without invoking the double-angle identity from later papers): $(1-\cos^2\theta)-\cos^2\theta=\dfrac13 \implies 1-2\cos^2\theta=\dfrac13 \implies \cos^2\theta=\dfrac13 \implies \cos\theta=\pm\dfrac{1}{\sqrt3}$. $\cos\theta=\dfrac1{\sqrt3}$: $\theta\approx54.7°$ or $305.3°$. $\cos\theta=-\dfrac1{\sqrt3}$: $\theta\approx125.3°$ or $234.7°$. *(None of these coincide with the excluded values $45°,135°,225°,315°$ where the original denominators vanish, so all four are valid.)* $$\theta\approx54.7°,\ 125.3°,\ 234.7°,\ 305.3°$$

**Solution R16.** $\dfrac{4\cos\theta}{\tan\theta}=4\cos\theta\cdot\dfrac{\cos\theta}{\sin\theta}=\dfrac{4\cos^2\theta}{\sin\theta}$. Equation: $\dfrac{4\cos^2\theta}{\sin\theta}+15=0$. Multiply by $\sin\theta$ (nonzero, since $\tan\theta$ appearing in the original already requires $\sin\theta\neq0$ implicitly through $\cos\theta\ne0$... more directly, $\sin\theta=0$ would make the original fraction undefined, so it's excluded from the domain regardless): $4\cos^2\theta+15\sin\theta=0$. Using $\cos^2\theta=1-\sin^2\theta$: $4(1-\sin^2\theta)+15\sin\theta=0 \implies -4\sin^2\theta+15\sin\theta+4=0 \implies 4\sin^2\theta-15\sin\theta-4=0$ ✓ (multiplying through by $-1$).

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q6, Q7, Q8, Q9, and R6/R10/R14 cold (the compound-argument interval expansion, three variations of the hidden-quadratic trig equation, clearing trig fractions before substituting identities, and a "hence" question that narrows rather than widens the interval — the question types most likely to reappear embedded inside Series, Differentiation, and Integration) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for identities and equation-solving.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory and the original practice set are built on the syllabus's own stated examples (Cambridge's public teaching guidance) and the official Cambridge syllabus. In the verified set, R1, R2, R6, R8, R9, R10, R14 and R15 carry exact Cambridge citations (Paper 11: June 2014 Q1, November 2014 Q2 and Q3, November 2011 Q3, June 2011 Q5, November 2013 Q4, November 2012 Q7, June 2013 Q5); R3, R4, R5, R7, R11 and R16 come from the same end-of-chapter review set, which did not print a citation for them.
