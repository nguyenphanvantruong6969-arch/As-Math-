# 1.7 Differentiation

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.7 Differentiation

## Syllabus objectives

By the end of this topic you should be able to:

- understand the gradient of a curve at a point as the **limit of the gradients** of a suitable sequence of chords, and use the notations $f'(x)$, $f''(x)$, $\dfrac{dy}{dx}$, and $\dfrac{d^2y}{dx^2}$ for first and second derivatives (only an **informal** understanding of the idea of a limit is expected; formal use of the general method of differentiation from first principles is **not** required);
- use the derivative of $x^n$ (for any rational $n$), together with constant multiples, sums and differences of functions, and of composite functions using the **chain rule**;
- apply differentiation to gradients, tangents and normals, increasing and decreasing functions, and rates of change (including connected rates of change);
- locate stationary points and determine their nature, and use information about stationary points in sketching graphs (including use of the second derivative — knowledge of points of inflexion is **not** included).

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 1.7.)*

### Syllabus checklist → where it's covered in this file

| Your textbook's checklist section | Covered in |
|---|---|
| Gradient of a curve | Steps 1–2 |
| The four rules of differentiation | Steps 3–5 |
| Tangents and normals | Step 6 |
| Second derivatives | Step 8 |
| (increasing/decreasing, rates of change — syllabus-named, not in the checklist box) | Steps 7, 9–10 |

---

## Quick-reference box

*(Rows 1–7 are your textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| Task | Rule |
|---|---|
| Meaning of $\dfrac{dy}{dx}$ | the gradient of the curve $y=f(x)$ at a point |
| Power rule | $\dfrac{d}{dx}(x^n)=nx^{n-1}$ |
| Scalar multiple rule | $\dfrac{d}{dx}[kf(x)]=k\dfrac{d}{dx}[f(x)]$ |
| Addition/subtraction rule | $\dfrac{d}{dx}[f(x)\pm g(x)]=\dfrac{d}{dx}[f(x)]\pm\dfrac{d}{dx}[g(x)]$ |
| Chain rule | $\dfrac{dy}{dx}=\dfrac{dy}{du}\times\dfrac{du}{dx}$ |
| Tangent at $(x_1,y_1)$, gradient $m$ | $y-y_1=m(x-x_1)$ |
| Normal at $(x_1,y_1)$, gradient $m$ | $y-y_1=-\dfrac1m(x-x_1)$ |
| Second derivative | $\dfrac{d}{dx}\left(\dfrac{dy}{dx}\right)=\dfrac{d^2y}{dx^2}$ |
| Increasing / decreasing | $\dfrac{dy}{dx}>0$ increasing; $\dfrac{dy}{dx}<0$ decreasing |
| Stationary point | $\dfrac{dy}{dx}=0$; classify with $\dfrac{d^2y}{dx^2}$: $>0$ minimum, $<0$ maximum, $=0$ inconclusive (use a sign check instead) |
| Connected rates of change | $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}$ (chain rule, applied to rates) |

---

## Why this matters

Differentiation is the payoff for almost everything so far. The chain rule is literally **composite functions** ([Functions](02-Functions.md)) run through a derivative. Finding a tangent or normal reuses **the exact same gradient/perpendicular-gradient machinery** as [Coordinate Geometry](03-Coordinate-Geometry.md) — you're just getting the gradient from calculus instead of from two given points. And "find where a function is increasing" turns $\dfrac{dy}{dx}$ into a quadratic inequality, solved with the identical sketch-based method from [Quadratics](01-Quadratics.md).

**Connections to other topics:**
- **Functions** — the chain rule is composition ($y=f(g(x))$) differentiated; recognising the "inner" and "outer" function is exactly Functions Step 3's skill.
- **Coordinate geometry** — tangent/normal equations use $y-y_1=m(x-x_1)$ directly, and the normal's gradient uses the perpendicular condition $m_1m_2=-1$ verbatim.
- **Quadratics** — $\dfrac{dy}{dx}=0$ for a cubic gives a quadratic to solve; "increasing/decreasing" regions come from a quadratic inequality; the discriminant even tells you whether a cubic has any stationary points at all.

---

## Concept breakdown — smallest step first

### Step 1 — The gradient of a curve, informally, as a limit

A straight line has one fixed gradient everywhere; a curve's gradient **changes** from point to point, so "the gradient of the curve at a point" needs a careful definition. The idea: pick a point on the curve, then a second point nearby, draw the **chord** joining them, and compute that chord's gradient. As the second point slides closer and closer to the first, the chord's gradient settles down (converges) to a fixed number — that number **is** the gradient of the curve at that point. You are not expected to prove this rigorously — just to understand the picture.

**Worked illustration (the syllabus's own example):** for $y=x^3$, consider the chord joining the points with $x$-coordinates $2$ and $2+h$.
$$\text{gradient of chord}=\frac{f(2+h)-f(2)}{h}=\frac{(2+h)^3-8}{h}=\frac{8+12h+6h^2+h^3-8}{h}=\frac{12h+6h^2+h^3}{h}=12+6h+h^2$$
As $h\to0$ (the second point slides onto the first), this gradient $\to12$. *(Check against the power rule, Step 3: $\frac{dy}{dx}=3x^2$, which at $x=2$ gives $3(4)=12$ ✓ — the informal limit process and the power rule agree, as they must.)*

### Step 2 — Notation

| Notation | Meaning |
|---|---|
| $\dfrac{dy}{dx}$ or $f'(x)$ | the first derivative — the gradient function |
| $\dfrac{d^2y}{dx^2}$ or $f''(x)$ | the second derivative — differentiate $\dfrac{dy}{dx}$ again |

### Step 3 — The power rule (for **any** rational $n$ — not just positive integers)

$$\frac{d}{dx}(x^n)=nx^{n-1}$$

This works for negative and fractional $n$ too, which is why the **first move** in almost any differentiation question is to rewrite roots and reciprocals as powers:
$$\sqrt x = x^{1/2} \qquad \frac{1}{x^2}=x^{-2} \qquad \frac{1}{\sqrt x}=x^{-1/2} \qquad \sqrt[3]{x^2}=x^{2/3}$$
Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ "as they are," without first rewriting them as powers, is the single most common blocker in this topic.

### Step 4 — Scalar multiple, sum, and difference rules

Differentiate **term by term**: multiply each term's coefficient by its power, then reduce the power by $1$ — constants (with no $x$) simply disappear, since their derivative is $0$.
$$\frac{d}{dx}[kf(x)]=k f'(x) \qquad\qquad \frac{d}{dx}[f(x)\pm g(x)]=f'(x)\pm g'(x)$$

### Step 5 — The chain rule (differentiating composite functions)

If $y$ is a function of $u$, and $u$ is a function of $x$ (i.e. $y=f(g(x))$ — exactly [Functions](02-Functions.md)'s composite function idea):
$$\frac{dy}{dx}=\frac{dy}{du}\times\frac{du}{dx}$$

**Method:**
1. Spot the "inner" function (call it $u$) — usually what's inside a bracket, under a root, or in a denominator.
2. Rewrite $y$ in terms of $u$, and differentiate to get $\dfrac{dy}{du}$.
3. Differentiate $u$ with respect to $x$ to get $\dfrac{du}{dx}$.
4. Multiply the two together, then substitute $u$ back in terms of $x$.

**Worked illustration (syllabus's own example):** find $\dfrac{dy}{dx}$ given $y=\sqrt{2x^3+5}$. Let $u=2x^3+5$, so $y=u^{1/2}$.
$$\frac{dy}{du}=\frac12u^{-1/2} \qquad \frac{du}{dx}=6x^2$$
$$\frac{dy}{dx}=\frac12u^{-1/2}\times6x^2=\frac{6x^2}{2\sqrt u}=\frac{3x^2}{\sqrt{2x^3+5}}$$

### Step 6 — Tangents and normals

Once you have $\dfrac{dy}{dx}$ at a specific point $(x_1,y_1)$, call that value $m$ — this is now an ordinary [Coordinate Geometry](03-Coordinate-Geometry.md) problem:
- **Tangent** (touches the curve, same gradient as the curve at that point): $y-y_1=m(x-x_1)$.
- **Normal** (perpendicular to the tangent at that point): gradient $-\dfrac1m$ (Coordinate Geometry's perpendicular rule), so $y-y_1=-\dfrac1m(x-x_1)$.

### Step 7 — Increasing and decreasing functions

A function is **increasing** on an interval where $\dfrac{dy}{dx}>0$ throughout, and **decreasing** where $\dfrac{dy}{dx}<0$ throughout. For a cubic (or higher), $\dfrac{dy}{dx}$ is itself a quadratic (or higher) — so "find where $y$ is increasing" becomes "solve a [Quadratics](01-Quadratics.md)-style inequality," using exactly the sketch-the-parabola method from that file.

### Step 8 — Stationary points and their nature

A **stationary point** is where $\dfrac{dy}{dx}=0$ — the tangent there is horizontal.

**Classifying with the second derivative:**
| $\dfrac{d^2y}{dx^2}$ at the point | Nature |
|---|---|
| $>0$ | minimum |
| $<0$ | maximum |
| $=0$ | **inconclusive** — the second derivative test doesn't decide it; use an alternative method |

**Alternative method when the second derivative is $0$ (or when it's simply easier):** check the sign of $\dfrac{dy}{dx}$ just before and just after the stationary point.
- negative $\to$ positive: **minimum**
- positive $\to$ negative: **maximum**
- same sign both sides: neither (a point where the curve flattens but doesn't turn — points of inflexion aren't required knowledge, so you won't be asked to name this, just to recognise it's not a max or min)

### Step 9 — Connected rates of change

Two quantities changing over time, linked by a formula (e.g. a circle's area and radius), are connected via the **chain rule applied to rates**:
$$\frac{dA}{dt}=\frac{dA}{dr}\times\frac{dr}{dt}$$
**Method:** write down the formula linking the two quantities, differentiate it to get $\dfrac{dA}{dr}$, substitute the given rate $\dfrac{dr}{dt}$ and the specific value of $r$ needed, then multiply.

### Step 10 — Using derivative information to sketch a graph

Combine everything above into a sketch: find the stationary points and classify them (Step 8), find where the function increases/decreases (Step 7) to know the shape between stationary points, and find intercepts (setting $x=0$ and $y=0$, as in earlier topics) to anchor the sketch to the axes.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Differentiation problem] --> B{What's being asked?}
    B -->|"Just differentiate an expression"| C["See Diagram B"]
    B -->|"Tangent or normal at a point"| D["Find dy/dx at that point = m, then y - y1 = m(x-x1) [tangent] or y - y1 = -(1/m)(x-x1) [normal]"]
    B -->|"Where is the function increasing/decreasing?"| E["Solve dy/dx > 0 or < 0 as a Quadratics-style inequality"]
    B -->|"Find and classify stationary points"| F["Solve dy/dx = 0, then check sign of d²y/dx² at each (Step 8)"]
    B -->|"Rate of change problem, two variables linked"| G["dA/dt = dA/dr × dr/dt — substitute given rate and value"]
```

**B — How to differentiate any expression**

```mermaid
flowchart TD
    A["Expression to differentiate"] --> B{"Any roots, reciprocals, or fractions with x in them?"}
    B -->|Yes| C["Rewrite as powers of x first: √x → x^(1/2), 1/x² → x^-2, etc."]
    B -->|No| D{"Is it a composite function — a bracket/root/fraction raised as a whole to some operation?"}
    C --> D
    D -->|"Yes — composite"| E["Chain rule: let u = inner function, find dy/du and du/dx, multiply"]
    D -->|"No — just powers of x added/subtracted"| F["Differentiate term by term: power rule + scalar multiple + sum/difference rules"]
```

---

## Worked examples

### Example 1 — Power rule, including negative and fractional indices

*Find $\dfrac{dy}{dx}$ given $y=3x^4-\dfrac2{x^2}+\sqrt x$.*

Rewrite first: $y=3x^4-2x^{-2}+x^{1/2}$.
$$\frac{dy}{dx}=12x^3+4x^{-3}+\frac12x^{-1/2}=12x^3+\frac{4}{x^3}+\frac{1}{2\sqrt x}$$

### Example 2 — Chain rule

*Find $\dfrac{dy}{dx}$ given $y=(2x+3)^4$.*

Let $u=2x+3$, so $y=u^4$. $\dfrac{dy}{du}=4u^3$, $\dfrac{du}{dx}=2$.
$$\frac{dy}{dx}=4u^3\times2=8(2x+3)^3$$

### Example 3 — Tangent and normal at a point

*Find the equations of the tangent and normal to the curve $y=x^2+2x-3$ at the point where $x=1$.*

At $x=1$: $y=1+2-3=0$, so the point is $(1,0)$. $\dfrac{dy}{dx}=2x+2$, at $x=1$: $m=4$.

Tangent: $y-0=4(x-1) \implies y=4x-4$.

Normal: gradient $=-\dfrac14$. $y-0=-\dfrac14(x-1) \implies 4y=-(x-1) \implies x+4y=1$.

### Example 4 — Increasing/decreasing (a Quadratics-style inequality)

*Find the set of values of $x$ for which $y=2x^3-3x^2-12x+7$ is decreasing.*

$\dfrac{dy}{dx}=6x^2-6x-12=6(x^2-x-2)=6(x-2)(x+1)$.

Decreasing $\implies \dfrac{dy}{dx}<0$: $(x-2)(x+1)<0 \implies$ between the roots (Quadratics Step 6): $$-1<x<2$$

### Example 5 — Stationary points and their nature

*Find the stationary points of $y=x^3-6x^2+9x+1$ and determine their nature.*

$\dfrac{dy}{dx}=3x^2-12x+9=3(x-1)(x-3)=0 \implies x=1$ or $x=3$.

$\dfrac{d^2y}{dx^2}=6x-12$.
- At $x=1$: $6-12=-6<0 \implies$ **maximum**. $y=1-6+9+1=5$. Point $(1,5)$.
- At $x=3$: $18-12=6>0 \implies$ **minimum**. $y=27-54+27+1=1$. Point $(3,1)$.

### Example 6 — Connected rates of change (syllabus-style)

*The volume of a sphere is increasing at a rate of $8\pi$ cm³/s. Find the rate of increase of the radius when $r=2$ cm.*

$V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$.

$\dfrac{dV}{dt}=\dfrac{dV}{dr}\times\dfrac{dr}{dt} \implies 8\pi=4\pi r^2\times\dfrac{dr}{dt}$.

At $r=2$: $8\pi=4\pi(4)\times\dfrac{dr}{dt}=16\pi\dfrac{dr}{dt} \implies \dfrac{dr}{dt}=\dfrac{8\pi}{16\pi}=\dfrac12 \text{ cm/s}$.

### Example 7 — When the second derivative test is inconclusive

*Find the stationary point of $y=x^4-4$, and determine its nature.*

$\dfrac{dy}{dx}=4x^3=0 \implies x=0$. $y=-4$, so the point is $(0,-4)$.

$\dfrac{d^2y}{dx^2}=12x^2$, which is $0$ at $x=0$ — **inconclusive**. Use the sign-check alternative (Step 8):
- Just before, $x=-1$: $\dfrac{dy}{dx}=4(-1)^3=-4<0$.
- Just after, $x=1$: $\dfrac{dy}{dx}=4(1)^3=4>0$.

Negative $\to$ positive means $(0,-4)$ is a **minimum**.

---

## Tips & tricks (exam speed)

- **Rewrite before you differentiate.** Roots and reciprocals containing $x$ almost always need converting to $x^{1/2}$, $x^{-1}$, etc., *before* the power rule can be applied — do this as an automatic first step, every time.
- **The chain rule "signal":** whenever an expression is one thing raised to a power, rooted, or otherwise wrapped around an *entire bracket* rather than just $x$ itself, that's the chain rule, not the plain power rule.
- **Normal gradient = flip and negate**, exactly as in [Coordinate Geometry](03-Coordinate-Geometry.md) — don't re-derive it, just apply the same rule to whatever $\dfrac{dy}{dx}$ gives you.
- **For "show the function is always increasing/decreasing"** (rather than "find where"), show the discriminant of $\dfrac{dy}{dx}$ (if it's a quadratic) is negative, combined with the correct sign of the leading coefficient — this is a direct [Quadratics](01-Quadratics.md) argument, not a new technique.
- **In rates-of-change questions, write down all three rates/derivatives you have or need before doing any algebra** ($\dfrac{dA}{dt}$, $\dfrac{dA}{dr}$, $\dfrac{dr}{dt}$, say) — this makes it obvious which one the chain rule is solving for.
- **Second derivative $=0$ is not an error — it's information.** It tells you the test is inconclusive, not that you've made a mistake; switch immediately to the sign-check method rather than getting stuck.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ directly** without first rewriting as $x^{1/2}$ or $x^{-2}$.
- **Forgetting the "inner derivative" in the chain rule** — differentiating only the outer function and forgetting to multiply by $\dfrac{du}{dx}$ (e.g. giving $\dfrac{d}{dx}(2x+3)^4=4(2x+3)^3$ instead of $8(2x+3)^3$).
- **Using the curve's gradient as the normal's gradient**, or vice versa — always apply the negative-reciprocal step for the normal.
- **Misreading the second-derivative sign convention** — mixing up which sign means maximum and which means minimum.
- **Stopping at "$\dfrac{d^2y}{dx^2}=0$, so no conclusion" as a final answer** instead of following up with the sign-check alternative.
- **Muddling which rate is given and which is required** in connected-rates-of-change questions, leading to inverting the chain-rule multiplication.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Find $\dfrac{dy}{dx}$ given $y=4x^3-5x^2+7$.
*Why it matters:* the absolute baseline skill everything else in this topic builds on. *Watch out for:* forgetting that the derivative of a constant ($7$) is $0$.

**Q2 — Foundation.** Find $\dfrac{dy}{dx}$ given $y=\dfrac3{x^2}+2\sqrt x$.
*Why it matters:* direct rehearsal of rewriting negative/fractional powers before differentiating. *Watch out for:* sign errors when differentiating the negative-power term.

**Q3 — Intermediate.** Find $\dfrac{dy}{dx}$ given $y=(3x-1)^5$.
*Why it matters:* the chain rule in its simplest recognisable form. *Watch out for:* forgetting to multiply by the inner derivative (here, $3$).

**Q4 — Intermediate.** Find the equations of the tangent and normal to the curve $y=x^2+2x-3$ at the point where $x=1$. *(Same curve as Example 3 — check your working matches.)*
*Why it matters:* combines finding a gradient with the Coordinate Geometry line-equation and perpendicular-gradient skills. *Watch out for:* using the tangent's gradient for the normal equation by mistake.

**Q5 — Intermediate.** Find the set of values of $x$ for which $y=x^3-3x^2-9x+5$ is increasing.
*Why it matters:* direct rehearsal of the increasing/decreasing-as-quadratic-inequality technique. *Watch out for:* solving for where $y$ is *decreasing* instead of *increasing* — read the question carefully.

**Q6 — Intermediate.** Find and classify the stationary points of $y=x^3-3x^2-9x+5$. *(Same curve as Q5 — the stationary points are exactly the boundary of the increasing/decreasing regions you just found.)*
*Why it matters:* connects directly back to Q5 — the roots of $\dfrac{dy}{dx}=0$ are precisely where "increasing" switches to "decreasing." *Watch out for:* forgetting to compute the $y$-coordinate of each stationary point, not just the $x$-coordinate.

**Q7 — Challenge.** A circle's radius is increasing at a rate of $4$ cm/s. Find the rate of increase of the area when the radius is $6$ cm.
*Why it matters:* the syllabus's own named example type (circle radius/area rates), a very common real-exam pattern. *Watch out for:* substituting $r=6$ before differentiating, rather than after.

**Q8 — Challenge.** Find the stationary point of $y=3x^4+8$ and, showing that the second derivative test is inconclusive there, use an alternative method to determine its nature.
*Why it matters:* rehearses the "second derivative $=0$" trap directly, ensuring you don't stall when it happens. *Watch out for:* stopping after finding $\frac{d^2y}{dx^2}=0$ instead of continuing to the sign-check method.

**Q9 — Challenge (synthesis).** Find the coordinates of the point on the curve $y=x^2-6x+10$ where the tangent is parallel to the line $y=4x-1$.
*Why it matters:* combines "parallel lines have equal gradients" ([Coordinate Geometry](03-Coordinate-Geometry.md) Step 4) with differentiation to locate a specific point. *Watch out for:* solving for the line's gradient instead of setting the curve's gradient equal to it.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $\dfrac{dy}{dx}=12x^2-10x$.

**A2.** $y=3x^{-2}+2x^{1/2} \implies \dfrac{dy}{dx}=-6x^{-3}+x^{-1/2}=-\dfrac6{x^3}+\dfrac1{\sqrt x}$.

**A3.** Let $u=3x-1$: $\dfrac{dy}{dx}=5u^4\times3=15(3x-1)^4$.

**A4.** Identical working to Example 3: tangent $y=4x-4$; normal $x+4y=1$.

**A5.** $\dfrac{dy}{dx}=3x^2-6x-9=3(x-3)(x+1)$. Increasing $\implies>0$: outside the roots (Quadratics Step 6, since the coefficient is positive): $x<-1$ or $x>3$.

**A6.** From A5, stationary points at $x=-1$ and $x=3$. $\dfrac{d^2y}{dx^2}=6x-6$. At $x=-1$: $-12<0 \implies$ maximum; $y=-1-3+9+5=10$, point $(-1,10)$. At $x=3$: $12>0\implies$ minimum; $y=27-27-27+5=-22$, point $(3,-22)$.

**A7.** $A=\pi r^2 \implies \dfrac{dA}{dr}=2\pi r$. $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}=2\pi r\times4=8\pi r$. At $r=6$: $8\pi(6)=48\pi$ cm²/s.

**A8.** $\dfrac{dy}{dx}=12x^3=0\implies x=0$; $y=8$, point $(0,8)$. $\dfrac{d^2y}{dx^2}=36x^2=0$ at $x=0$ — inconclusive. Sign check: at $x=-1$, $\dfrac{dy}{dx}=-12<0$; at $x=1$, $\dfrac{dy}{dx}=12>0$. Negative $\to$ positive: **minimum** at $(0,8)$.

**A9.** Line gradient $=4$. $\dfrac{dy}{dx}=2x-6=4 \implies x=5$. $y=25-30+10=5$. Point $(5,5)$.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold (the chain rule, stationary-point classification, connected rates of change, and the second-derivative-inconclusive alternative — the question types most likely to reappear embedded inside Integration) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for the chain rule and connected rates.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**Note on access:** as with the previous six files, WebFetch (direct page browsing) is blocked in this sandboxed environment, so this file was built from the syllabus's own stated examples (the $y=x^3$ chord-gradient illustration and the $y=\sqrt{2x^3+5}$ chain-rule example are both reused directly, since they're Cambridge's own public teaching guidance) plus general 9709 knowledge, rather than direct PapaCambridge/zNotes browsing. The worked examples and practice set are original, built in the same style as real 9709 questions, but I don't have exact verified paper/session codes for this topic. If you send a real end-of-chapter set the way you did for the first six files, I'll fold it in with full citations the same way.
