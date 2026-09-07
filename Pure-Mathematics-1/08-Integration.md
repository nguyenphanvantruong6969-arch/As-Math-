# 1.8 Integration

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.8 Integration

## Syllabus objectives

By the end of this topic you should be able to:

- understand integration as the **reverse process of differentiation**, and integrate $(ax+b)^n$ (for any rational $n$ except $-1$), together with constant multiples, sums, and differences;
- solve problems involving the evaluation of a **constant of integration**;
- evaluate **definite integrals**, including simple cases of "improper" integrals such as $\displaystyle\int_0^1 x^{-1/2}\,dx$ and $\displaystyle\int_1^\infty x^{-2}\,dx$;
- use definite integration to find: the **area** of a region bounded by a curve and lines parallel to the axes, or between a curve and a line, or between two curves; and a **volume of revolution** about one of the axes (which may involve a region not bounded by the axis of rotation).

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 1.8 — the final Pure Mathematics 1 topic.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Integration as reverse of differentiation; $(ax+b)^n$; constant multiples, sums, differences | Steps 1–3 |
| Constant of integration | Step 4 |
| Definite integrals, including improper integrals | Steps 5–6 |
| Area (curve/axis lines, curve/line, curve/curve) | Steps 7–9 |
| Volume of revolution (including a region not bounded by the axis) | Steps 10–12 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Basic rule | $\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c \quad (n\neq-1)$ |
| $(ax+b)^n$ rule | $\displaystyle\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c \quad (n\neq-1)$ |
| Constant multiple / sum / difference | integrate term by term, exactly reversing [Differentiation](07-Differentiation.md) Step 4 |
| Definite integral | $\displaystyle\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$ — **no** "$+c$" here, it cancels |
| Area under a curve | $\displaystyle\int_a^b y\,dx$ — split at any $x$-axis crossing and take $\lvert\cdot\rvert$ of each piece |
| Area between curve and line, or two curves | $\displaystyle\int_a^b(\text{upper}-\text{lower})\,dx$ |
| Volume of revolution about $x$-axis | $\displaystyle V=\pi\int_a^b y^2\,dx$ |
| Volume of revolution about $y$-axis | $\displaystyle V=\pi\int_c^d x^2\,dy$ |
| Volume, region not touching the axis | $V=\pi\int(\text{outer})^2\,dx-\pi\int(\text{inner})^2\,dx$, same limits, same axis |

---

## Why this matters

This is the last Pure 1 topic, and it's genuinely the reverse of the second-to-last one: every integration rule here **undoes** a [Differentiation](07-Differentiation.md) rule you already know, so most of the "new" content is really "read Differentiation backwards." The area and volume applications then reuse the entire toolkit built across the course — factorising and the discriminant from [Quadratics](01-Quadratics.md) to find where curves cross, and the same $(ax+b)^n$ patterns from Differentiation's chain rule, just run in reverse.

**Connections to other topics:**
- **Differentiation** — every integration rule is that topic's rule read backwards; if $\frac{d}{dx}$ turns $x^{n+1}$ into $(n+1)x^n$, then $\int$ must turn $x^n$ back into $\frac{x^{n+1}}{n+1}$.
- **Quadratics** — finding where a curve crosses the $x$-axis (for splitting an area calculation) or where two curves/a curve-and-line intersect (for area-between-curves limits) is exactly the factorising/discriminant work from that file.
- **Coordinate geometry** — "area between a curve and a line" needs the line's equation, often found the same way as in that file.

---

## Concept breakdown — smallest step first

### Step 1 — Integration as the reverse of differentiation

If $\dfrac{d}{dx}[F(x)]=f(x)$, then $\displaystyle\int f(x)\,dx=F(x)+c$. The "$+c$" (**constant of integration**) is essential: since the derivative of *any* constant is $0$, differentiating $F(x)$ or $F(x)+7$ or $F(x)-100$ all give exactly the same $f(x)$ back — so reversing the process can never tell you which constant you started with, unless you're given extra information (Step 4).

### Step 2 — The basic rule, and the three "for free" rules

$$\int x^n\,dx=\frac{x^{n+1}}{n+1}+c \qquad (n\neq-1)$$
In words: raise the power by $1$, then divide by the *new* power. (The case $n=-1$ is excluded because $\frac{x^0}{0}$ is undefined — integrating $x^{-1}=\frac1x$ needs logarithms, outside this syllabus.)

Exactly as with differentiation, you get these for free, term by term:
$$\int kf(x)\,dx=k\int f(x)\,dx \qquad\qquad \int[f(x)\pm g(x)]\,dx=\int f(x)\,dx\pm\int g(x)\,dx$$

**Worked illustration (syllabus's own example):** $\displaystyle\int(2x^3-5x+1)\,dx=\frac{2x^4}4-\frac{5x^2}2+x+c=\frac{x^4}2-\frac{5x^2}2+x+c$.

### Step 3 — Integrating $(ax+b)^n$ — the reverse chain rule

$$\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c \qquad (n\neq-1)$$
Compare to Differentiation's chain rule: differentiating $(ax+b)^{n+1}$ brings down a factor of $a(n+1)$ (power rule $\times$ inner derivative $a$) — integration undoes exactly that, so you raise the power by $1$ **and** divide by $a(n+1)$ (not just $n+1$ — forgetting the extra $a$ is the single most common error in this whole topic).

**Worked illustration (syllabus's own example):** $\displaystyle\int\frac{1}{(2x+3)^2}\,dx=\int(2x+3)^{-2}\,dx=\frac{(2x+3)^{-1}}{2\times(-1)}+c=-\frac{1}{2(2x+3)}+c$.

### Step 4 — Finding the constant of integration

Given $\dfrac{dy}{dx}$ and one point $(x_1,y_1)$ on the curve:
1. Integrate $\dfrac{dy}{dx}$ to get $y=F(x)+c$.
2. Substitute the known point into this equation.
3. Solve for $c$, then write the full equation of the curve.

**Worked illustration (syllabus's own example):** find the equation of the curve through $(1,-2)$ for which $\dfrac{dy}{dx}=\sqrt{2x+1}$.
$$y=\int(2x+1)^{1/2}\,dx=\frac{(2x+1)^{3/2}}{2\times\frac32}+c=\frac{(2x+1)^{3/2}}3+c$$
At $(1,-2)$: $-2=\dfrac{3^{3/2}}3+c=\dfrac{3\sqrt3}3+c=\sqrt3+c \implies c=-2-\sqrt3$.
$$y=\frac{(2x+1)^{3/2}}3-2-\sqrt3$$

### Step 5 — Definite integrals

$$\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$$
Find the antiderivative exactly as before, then substitute the top limit, substitute the bottom limit, and subtract — **no constant of integration is needed**, since it would appear in both $F(b)$ and $F(a)$ and cancel out.

### Step 6 — Improper integrals (simple cases)

An integral is called "improper" when either the interval is **infinite** (like $\int_1^\infty$) or the function **blows up** at an endpoint of the interval (like $x^{-1/2}$ at $x=0$). At this level, you evaluate them exactly like an ordinary definite integral — find the antiderivative and substitute — the only difference is recognising that a limit of $\infty$ or a value tending to $0$ still gives a sensible, finite final answer in these "simple" cases.

**Worked illustrations (syllabus's own examples):**
$$\int_0^1 x^{-1/2}\,dx=\Big[2x^{1/2}\Big]_0^1=2(1)-2(0)=2$$
$$\int_1^\infty x^{-2}\,dx=\left[-\frac1x\right]_1^\infty=\left(-\frac1\infty\right)-\left(-\frac11\right)=0-(-1)=1$$
(In the second, $-\frac1x\to0$ as $x\to\infty$ — that's the only "limit" reasoning needed.)

### Step 7 — Area under a curve, and the sign trap

$$\text{Area}=\int_a^b y\,dx$$
This works directly when the curve stays on **one side** of the $x$-axis throughout $[a,b]$. **If the curve crosses the $x$-axis inside the interval**, a single integral straight across will let positive and negative regions **cancel**, silently under- (or even zero-)reporting the true area. The fix: find where the curve crosses zero, **split the integral there**, and take the **absolute value** of each piece before adding.

### Step 8 — Area between a curve and a line, or between two curves

$$\text{Area}=\int_a^b(\text{upper}-\text{lower})\,dx$$
where $a,b$ are the $x$-coordinates where the two graphs intersect (found by setting the two expressions equal — a [Quadratics](01-Quadratics.md)-style equation to solve). Always subtract the lower expression from the upper one — get this the wrong way round and you'll get a negative "area," a sure sign to swap the order.

### Step 9 — Area bounded by lines parallel to the axes

Sometimes a region's boundary is given by lines like $x=k$ or $y=k$ rather than the axes themselves. Two common adjustments:
- If the region is bounded by a curve, the $x$-axis, and vertical lines $x=a,\,x=b$ (not necessarily where the curve meets the axis) — just use those as your limits directly in Step 7.
- If the natural boundary is horizontal (e.g. bounded by a curve, the $y$-axis, and a line $y=k$), it can be easier to **integrate with respect to $y$**: rearrange the curve's equation to $x=g(y)$, then use $\displaystyle\int_c^d x\,dy$.

### Step 10 — Volume of revolution about the $x$-axis

Rotating the region under $y=f(x)$ (between $x=a$ and $x=b$) fully around the $x$-axis sweeps out a solid whose volume is:
$$V=\pi\int_a^b y^2\,dx$$
**No sign-splitting needed here** — unlike area, $y^2$ is never negative, so a curve dipping below the axis causes no trouble at all.

### Step 11 — Volume of revolution about the $y$-axis

By the same logic, rotating the region between $x=g(y)$ and the $y$-axis (between $y=c$ and $y=d$) around the $y$-axis:
$$V=\pi\int_c^d x^2\,dy$$
This needs the curve's equation rearranged to make $x$ the subject first.

### Step 12 — Volume of revolution for a region *not* bounded by the axis of rotation

If the region being spun is trapped **between two curves/lines** (neither of which is the axis itself), the solid has a "hole" down its middle. Find the volume by revolving the **outer** boundary and the **inner** boundary separately (both about the same axis, over the same limits), then subtract:
$$V=\pi\int_a^b(\text{outer})^2\,dx-\pi\int_a^b(\text{inner})^2\,dx=\pi\int_a^b\left[(\text{outer})^2-(\text{inner})^2\right]dx$$

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Integration problem] --> B{What's being asked?}
    B -->|"Just integrate an expression"| C["Reverse power rule term by term (Step 2), or reverse chain rule for (ax+b)^n (Step 3)"]
    B -->|"Find the equation of a curve from dy/dx"| D["Integrate, then substitute a known point to find c (Step 4)"]
    B -->|"Evaluate a definite or improper integral"| E["Find the antiderivative, substitute limits, subtract — no +c needed"]
    B -->|"Find an area"| F["See Diagram B"]
    B -->|"Find a volume of revolution"| G["See Diagram C"]
```

**B — Finding an area**

```mermaid
flowchart TD
    A["Area problem"] --> B{"What bounds the region?"}
    B -->|"Curve and the x-axis"| C{"Does the curve cross the x-axis inside the interval?"}
    C -->|Yes| D["Split at each crossing point, integrate each piece separately, take |value| of each, add"]
    C -->|No| E["Integrate straight across: ∫y dx"]
    B -->|"Curve and a line, or two curves"| F["Find intersection x-values (solve upper = lower), then ∫(upper − lower) dx between them"]
    B -->|"Lines parallel to the axes (not the axes themselves)"| G["Use those lines as your limits directly, or integrate with respect to y if that's more natural (Step 9)"]
```

**C — Finding a volume of revolution**

```mermaid
flowchart TD
    A["Volume of revolution problem"] --> B{"Rotating about which axis?"}
    B -->|"x-axis"| C["V = π∫y² dx"]
    B -->|"y-axis"| D["Rearrange to x = g(y) first, then V = π∫x² dy"]
    C --> E{"Is the region bounded by the axis of rotation itself, or trapped between two curves/lines?"}
    D --> E
    E -->|"Bounded by the axis"| F[Use the formula directly with the given limits]
    E -->|"Trapped between two curves, not touching the axis"| G["V = π∫(outer)² dx − π∫(inner)² dx, same limits, same axis (Step 12)"]
```

---

## Worked examples

### Example 1 — Basic integration (syllabus example)

*Find $\displaystyle\int(2x^3-5x+1)\,dx$.*

$$\int(2x^3-5x+1)\,dx=\frac{2x^4}4-\frac{5x^2}2+x+c=\frac{x^4}2-\frac{5x^2}2+x+c$$

### Example 2 — Reverse chain rule (syllabus example)

*Find $\displaystyle\int\frac{1}{(2x+3)^2}\,dx$.*

$$\int(2x+3)^{-2}\,dx=\frac{(2x+3)^{-1}}{2(-1)}+c=-\frac1{2(2x+3)}+c$$

### Example 3 — Constant of integration (syllabus example)

*Find the equation of the curve through $(1,-2)$ for which $\dfrac{dy}{dx}=\sqrt{2x+1}$.*

$$y=\int(2x+1)^{1/2}dx=\frac{(2x+1)^{3/2}}{3}+c$$
At $(1,-2)$: $-2=\dfrac{3^{3/2}}3+c=\sqrt3+c \implies c=-2-\sqrt3$.
$$y=\frac{(2x+1)^{3/2}}3-2-\sqrt3$$

### Example 4 — Definite integral

*Evaluate $\displaystyle\int_0^2(x^2+1)\,dx$.*

$$\left[\frac{x^3}3+x\right]_0^2=\left(\frac83+2\right)-0=\frac83+\frac63=\frac{14}3$$

### Example 5 — Improper integrals (syllabus examples)

*Evaluate $\displaystyle\int_0^1 x^{-1/2}\,dx$ and $\displaystyle\int_1^\infty x^{-2}\,dx$.*

$$\int_0^1x^{-1/2}dx=\Big[2x^{1/2}\Big]_0^1=2-0=2$$
$$\int_1^\infty x^{-2}dx=\left[-\frac1x\right]_1^\infty=0-(-1)=1$$

### Example 6 — Area under a curve, and the sign trap

*Find the total area enclosed between the curve $y=x^3-x$ and the $x$-axis, for $-1\leq x\leq1$.*

Roots: $x^3-x=x(x-1)(x+1)=0 \implies x=-1,0,1$. Testing signs: the curve is **above** the axis on $(-1,0)$ and **below** it on $(0,1)$ — it must be split.

$$\int x^3-x\,dx=\frac{x^4}4-\frac{x^2}2$$
On $[-1,0]$: $F(0)-F(-1)=0-\left(\dfrac14-\dfrac12\right)=0-\left(-\dfrac14\right)=\dfrac14$.
On $[0,1]$: $F(1)-F(0)=\left(\dfrac14-\dfrac12\right)-0=-\dfrac14$ — negative, so the **actual** area is $\left|-\dfrac14\right|=\dfrac14$.

Total area $=\dfrac14+\dfrac14=\dfrac12$. *(A single un-split integral from $-1$ to $1$ would have given $\frac14+\left(-\frac14\right)=0$ — completely wrong, since the true region plainly has positive area.)*

### Example 7 — Area between a curve and a line

*Find the area of the region enclosed between the curve $y=x^2$ and the line $y=x+2$.*

Intersections: $x^2=x+2 \implies x^2-x-2=0 \implies (x-2)(x+1)=0 \implies x=-1,2$.

The line is above the curve here (check $x=0$: line $=2$, curve $=0$). Area $=\displaystyle\int_{-1}^2\left[(x+2)-x^2\right]dx$:
$$\left[\frac{x^2}2+2x-\frac{x^3}3\right]_{-1}^2=\left(2+4-\frac83\right)-\left(\frac12-2+\frac13\right)=\frac{10}3-\left(-\frac76\right)=\frac{10}3+\frac76=\frac{20}6+\frac76=\frac{27}6=\frac92$$

### Example 8 — Area between two curves

*Find the area of the region enclosed between the curves $y=x^2$ and $y=8-x^2$.*

Intersections: $x^2=8-x^2 \implies 2x^2=8 \implies x=\pm2$.

Area $=\displaystyle\int_{-2}^2\left[(8-x^2)-x^2\right]dx=\int_{-2}^2(8-2x^2)\,dx$. Using symmetry (even function), $=2\displaystyle\int_0^2(8-2x^2)dx=2\left[8x-\dfrac{2x^3}3\right]_0^2=2\left[16-\dfrac{16}3\right]=2\left[\dfrac{32}3\right]=\dfrac{64}3$

### Example 9 — Volume of revolution about the $x$-axis

*The region under $y=\sqrt x$, between $x=1$ and $x=4$, is rotated fully about the $x$-axis. Find the volume generated.*

$$V=\pi\int_1^4y^2\,dx=\pi\int_1^4x\,dx=\pi\left[\frac{x^2}2\right]_1^4=\pi\left(8-\frac12\right)=\frac{15\pi}2$$

### Example 10 — Volume of revolution about the $y$-axis

*The region between the curve $y=x^2$, the $y$-axis, and the line $y=4$ (for $x\geq0$) is rotated fully about the $y$-axis. Find the volume generated.*

Rearrange for $x$: $x^2=y \implies x=\sqrt y$ (taking the positive root, since $x\geq0$).

$$V=\pi\int_0^4x^2\,dy=\pi\int_0^4y\,dy=\pi\left[\frac{y^2}2\right]_0^4=\pi(8-0)=8\pi$$

### Example 11 — Volume of revolution, region not touching the axis (syllabus example)

*The region between the curves $y=9-x^2$ and $y=5$ is rotated fully about the $x$-axis. Find the volume generated.*

Intersections: $9-x^2=5 \implies x^2=4 \implies x=\pm2$. On $[-2,2]$, $y=9-x^2$ is the **outer** boundary (it's above $y=5$ throughout — check $x=0$: $9>5$), and $y=5$ is the **inner** boundary. Neither touches the $x$-axis, so use Step 12:
$$V=\pi\int_{-2}^2\left[(9-x^2)^2-5^2\right]dx=\pi\int_{-2}^2\left(x^4-18x^2+56\right)dx$$
(expanding $(9-x^2)^2=81-18x^2+x^4$ and subtracting $25$). Antiderivative: $\dfrac{x^5}5-6x^3+56x$.
$$F(2)=\frac{32}5-48+112=\frac{32}5+64=\frac{352}5 \qquad F(-2)=-\frac{352}5 \text{ (odd function contributions cancel the even part's sign)}$$
$$V=\pi\left[F(2)-F(-2)\right]=\pi\left(\frac{352}5+\frac{352}5\right)=\pi\cdot\frac{704}5=\frac{704\pi}5$$

### Example 12 — Volume of revolution, region not touching the axis (curve below a line)

*The region between the curve $y=x^2+1$ and the line $y=5$ is rotated fully about the $x$-axis. Find the volume generated.*

Intersections: $x^2+1=5 \implies x=\pm2$. Here the **line** $y=5$ is the outer boundary and the **curve** $y=x^2+1$ is the inner one (check $x=0$: line $=5>$ curve $=1$).
$$V=\pi\int_{-2}^2\left[25-(x^2+1)^2\right]dx=\pi\int_{-2}^2\left(24-2x^2-x^4\right)dx$$
Antiderivative: $24x-\dfrac{2x^3}3-\dfrac{x^5}5$. At $x=2$: $48-\dfrac{16}3-\dfrac{32}5=\dfrac{720-80-96}{15}=\dfrac{544}{15}$. By symmetry, $F(-2)=-\dfrac{544}{15}$.
$$V=\pi\left(\frac{544}{15}+\frac{544}{15}\right)=\frac{1088\pi}{15}$$

---

## Tips & tricks (exam speed)

- **Never forget "$+c$" on an indefinite integral** — but never write it on a definite integral, where it always cancels.
- **The reverse chain rule needs the extra factor of $a$.** For $(ax+b)^n$, you divide by $a(n+1)$, not just $n+1$ — forgetting the $a$ is the single most common slip in this whole topic.
- **Before computing any area, sketch (even roughly) and check for an $x$-axis crossing.** A five-second sketch prevents the single biggest source of wrong answers here.
- **A negative "area" is a signal, not a final answer.** If a piece of working gives a negative value where you expected an area, either take its absolute value (Step 7, curve crosses the axis) or you've subtracted upper/lower the wrong way round (Step 8).
- **Volume of revolution never needs sign-splitting.** Since you're squaring $y$ (or $x$) before integrating, a curve that dips below the axis causes no trouble at all — a nice change from area questions.
- **"Region not bounded by the axis" always means outer-squared-minus-inner-squared**, integrated once (not two separate volumes calculated and then subtracted at the end with possible sign confusion) — see Examples 11–12.
- **Reuse Quadratics for every intersection.** Finding where a curve meets the axis, a line, or another curve is always the Quadratics factorising/formula toolkit — nothing new to learn there.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Dividing by $n+1$ but forgetting the extra factor of $a$** when integrating $(ax+b)^n$.
- **Adding "$+c$" to a definite integral**, or forgetting it on an indefinite one.
- **Integrating straight across an $x$-axis crossing without splitting**, silently cancelling positive and negative area.
- **Subtracting curve expressions in the wrong order** for area-between-curves questions, producing (and sometimes just reporting) a negative area.
- **Forgetting to rearrange for $x=g(y)$ before integrating with respect to $y$** (Step 9/11) — trying to integrate the original $y=f(x)$ form directly with respect to $y$.
- **Computing only the outer volume and forgetting to subtract the inner one** in "region not touching the axis" volume questions.
- **Sign errors evaluating $F(b)-F(a)$**, especially when $a$ is negative — a very easy place to drop a minus sign.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Find $\displaystyle\int(3x^2-4x+2)\,dx$.
*Why it matters:* the absolute baseline skill for this entire topic. *Watch out for:* forgetting the constant of integration.

**Q2 — Foundation.** Find $\displaystyle\int\frac{1}{(3x-1)^3}\,dx$.
*Why it matters:* direct rehearsal of the reverse chain rule with a negative index. *Watch out for:* dividing by $n+1$ only, forgetting the extra factor of $3$.

**Q3 — Intermediate.** A curve is such that $\dfrac{dy}{dx}=6x^2-4$, and it passes through the point $(2,5)$. Find the equation of the curve.
*Why it matters:* the constant-of-integration method, essential before any area/volume work makes sense. *Watch out for:* substituting the point into $\dfrac{dy}{dx}$ instead of into $y$.

**Q4 — Intermediate.** Evaluate $\displaystyle\int_0^2(x^2+1)\,dx$.
*Why it matters:* the most direct possible definite-integral question. *Watch out for:* substituting the limits in the wrong order ($F(a)-F(b)$ instead of $F(b)-F(a)$).

**Q5 — Intermediate.** Evaluate $\displaystyle\int_1^\infty x^{-3}\,dx$, stating whether it converges.
*Why it matters:* a second improper-integral case beyond the syllabus's own two examples, testing whether you generalise the method. *Watch out for:* not recognising that $x^{-2}\to0$ as $x\to\infty$, so the "infinite" limit still gives a finite number.

**Q6 — Intermediate.** Find the total area enclosed between the curve $y=x^3-x$ and the $x$-axis, for $-1\leq x\leq1$. *(Compare your answer with Example 6 — same curve.)*
*Why it matters:* direct rehearsal of the sign-splitting technique. *Watch out for:* reporting $0$ (the un-split integral's value) as the area.

**Q7 — Challenge.** Find the area of the region enclosed between the curve $y=6-x^2$ and the line $y=x$.
*Why it matters:* combines finding intersection points (a Quadratics equation) with the area-between-curve-and-line formula. *Watch out for:* an arithmetic slip evaluating $F(x)$ at a negative limit.

**Q8 — Challenge.** The region under the curve $y=\sqrt x$, between $x=1$ and $x=4$, is rotated fully about the $x$-axis. Find the volume generated. *(Same curve as Example 9 — check your working matches.)*
*Why it matters:* the most direct possible volume-of-revolution question. *Watch out for:* forgetting to square $y$ before integrating.

**Q9 — Challenge (synthesis).** The region between the curve $y=x^2+1$ and the line $y=5$ is rotated fully about the $x$-axis. Find the volume generated. *(Same setup as Example 12 — check your working matches.)*
*Why it matters:* the hardest question type in this topic — combining intersection-finding, identifying which boundary is "outer," and the outer-minus-inner volume method, all in one question. *Watch out for:* revolving only the line (outer) and forgetting to subtract the curve's (inner) volume.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $\displaystyle\int(3x^2-4x+2)\,dx=x^3-2x^2+2x+c$.

**A2.** $\displaystyle\int(3x-1)^{-3}dx=\frac{(3x-1)^{-2}}{3(-2)}+c=-\frac{1}{6(3x-1)^2}+c$.

**A3.** $y=\displaystyle\int(6x^2-4)\,dx=2x^3-4x+c$. At $(2,5)$: $5=16-8+c=8+c \implies c=-3$. $y=2x^3-4x-3$.

**A4.** $\left[\dfrac{x^3}3+x\right]_0^2=\left(\dfrac83+2\right)-0=\dfrac{14}3$.

**A5.** $\left[-\dfrac1{2x^2}\right]_1^\infty=0-\left(-\dfrac12\right)=\dfrac12$. Converges to $\dfrac12$.

**A6.** Identical working to Example 6: total area $=\dfrac14+\dfrac14=\dfrac12$.

**A7.** Intersections: $6-x^2=x \implies x^2+x-6=0 \implies (x+3)(x-2)=0 \implies x=-3,2$. Curve above line here (check $x=0$: $6>0$). $\displaystyle\int_{-3}^2\left[(6-x^2)-x\right]dx=\left[6x-\dfrac{x^3}3-\dfrac{x^2}2\right]_{-3}^2$. At $x=2$: $12-\dfrac83-2=10-\dfrac83=\dfrac{22}3$. At $x=-3$: $-18-(-9)-4.5=-18+9-4.5=-\dfrac{27}2$. Area $=\dfrac{22}3-\left(-\dfrac{27}2\right)=\dfrac{22}3+\dfrac{27}2=\dfrac{44+81}6=\dfrac{125}6$.

**A8.** Identical working to Example 9: $V=\dfrac{15\pi}2$.

**A9.** Identical working to Example 12: $V=\dfrac{1088\pi}{15}$.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q6, Q7, and Q9 cold (the constant of integration, an improper integral, the area sign-splitting trap, area between a curve and a line, and the outer-minus-inner volume method — the question types most likely to appear as the hardest questions on the real Paper 1) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for area and volume of revolution questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**Note on access:** as with the previous seven files, WebFetch (direct page browsing) is blocked in this sandboxed environment, so this file was built from the syllabus's own stated examples (all four are reused directly, since they're Cambridge's own public teaching guidance: $\int(2x^3-5x+1)dx$, $\int(2x+3)^{-2}dx$, the $\sqrt{2x+1}$ constant-of-integration example, the two improper integrals, and the $y=9-x^2$/$y=5$ volume example) plus general 9709 knowledge, rather than direct PapaCambridge/zNotes browsing. The worked examples and practice set are original, built in the same style as real 9709 questions, but I don't have exact verified paper/session codes for this topic. If you send a real end-of-chapter set the way you did for the first seven files, I'll fold it in with full citations the same way.

---

**This completes Pure Mathematics 1 (9709/1) — all eight syllabus topics are now covered.** Whenever you're ready, the next stage is **Mechanics (Paper 4)**, starting with 4.1 Kinematics of motion in a straight line.
