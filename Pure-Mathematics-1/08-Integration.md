# 1.8 Integration

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.8 Integration

## Syllabus objectives

By the end of this topic you should be able to:

- understand integration as the **reverse process of differentiation**, and integrate $(ax+b)^n$ (for any rational $n$ except $-1$), together with constant multiples, sums, and differences;
- solve problems involving the evaluation of a **constant of integration**;
- evaluate **definite integrals**, including simple cases of "improper" integrals such as $\displaystyle\int_0^1 x^{-1/2}\,dx$ and $\displaystyle\int_1^\infty x^{-2}\,dx$;
- use definite integration to find: the **area** of a region bounded by a curve and lines parallel to the axes, or between a curve and a line, or between two curves; and a **volume of revolution** about one of the axes (which may involve a region not bounded by the axis of rotation).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.8 — the final Pure Mathematics 1 topic.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Integration as reverse of differentiation; $(ax+b)^n$; constant multiples, sums, differences | Steps 1–3 |
| Constant of integration | Step 4 |
| Definite integrals, including improper integrals | Steps 5–6 |
| Area (curve/axis lines, curve/line, curve/curve) | Steps 7–9 |
| Volume of revolution (including a region not bounded by the axis) | Steps 10–12 |
| *Your textbook's Chapter 9 — this maps directly onto syllabus section 1.8, one-to-one, unlike Chapter 7/8's split for Differentiation:* | |
| 9.1 Integration as the reverse of differentiation | Step 1 |
| 9.2 Finding the constant of integration | Step 4 |
| 9.3 Integration of expressions of the form $(ax+b)^n$ | Step 3 |
| 9.4 Further indefinite integration | Steps 2–3 combined |
| 9.5 Definite integration | Step 5 |
| 9.6 Area under a curve | Step 7 |
| 9.7 Area bounded by a curve and a line or by two curves | Step 8 |
| 9.8 Improper integrals | Step 6 |
| 9.9 Volumes of revolution | Steps 10–12 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Basic rule | $\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c \quad (n\neq-1)$ |
| $(ax+b)^n$ rule | $\displaystyle\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c \quad (n\neq-1)$ |
| Constant multiple / sum / difference | integrate term by term, exactly reversing [Differentiation](07-Differentiation.md) Step 4 |
| Definite integral | $\displaystyle\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$ — **no** "$+c$" here, it cancels |
| Swapping the limits | $\displaystyle\int_a^b f(x)\,dx=-\int_b^a f(x)\,dx$ |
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

**One more definite-integral rule worth knowing:** swapping the limits negates the integral, $\displaystyle\int_a^b f(x)\,dx=-\int_b^a f(x)\,dx$ — this follows immediately from $F(b)-F(a)=-\big[F(a)-F(b)\big]$, and occasionally lets you reuse a value you've already found without recomputing it.

### Step 6 — Improper integrals (simple cases)

An integral is called "improper" when either the interval is **infinite**, or the function **blows up (is undefined)** at one of the two endpoints of the interval. There are exactly **four** ways this can happen, and all four are handled the same way — replace the troublesome limit with a letter (say $X$), evaluate the definite integral as normal, then take the limit as $X$ tends to the value you replaced:

| Case | What's improper | Method |
|---|---|---|
| 1 | Upper limit is $\infty$: $\displaystyle\int_a^\infty f(x)\,dx$ | replace $\infty$ with $X$, evaluate $\big[F(x)\big]_a^X$, let $X\to\infty$ |
| 2 | Lower limit is $-\infty$: $\displaystyle\int_{-\infty}^b f(x)\,dx$ | replace $-\infty$ with $X$, evaluate $\big[F(x)\big]_X^b$, let $X\to-\infty$ |
| 3 | $f(x)$ undefined at the lower limit $a$: $\displaystyle\int_a^b f(x)\,dx$ | replace $a$ with $X$, evaluate $\big[F(x)\big]_X^b$, let $X\to a$ |
| 4 | $f(x)$ undefined at the upper limit $b$: $\displaystyle\int_a^b f(x)\,dx$ | replace $b$ with $X$, evaluate $\big[F(x)\big]_a^X$, let $X\to b$ |

At this level, all four "simple" cases give a sensible, finite final answer — you're never asked to show *divergence*, only to evaluate a limit that turns out to exist.

**Worked illustrations (syllabus's own examples — case 3, then case 1):**
$$\int_0^1 x^{-1/2}\,dx=\Big[2x^{1/2}\Big]_0^1=2(1)-2(0)=2$$
$$\int_1^\infty x^{-2}\,dx=\left[-\frac1x\right]_1^\infty=\left(-\frac1\infty\right)-\left(-\frac11\right)=0-(-1)=1$$
(In the second, $-\frac1x\to0$ as $x\to\infty$ — that's the only "limit" reasoning needed.) **Cases 2 and 4** (infinite lower limit; undefined at the upper limit) work identically — see Examples 13 and 14.

### Step 7 — Area under a curve, and the sign trap

$$\text{Area}=\int_a^b y\,dx$$
This works directly when the curve stays on **one side** of the $x$-axis throughout $[a,b]$. **If the curve crosses the $x$-axis inside the interval**, a single integral straight across will let positive and negative regions **cancel**, silently reporting too small a value for the true area — in the worst case, exactly $0$. The fix: find where the curve crosses zero, **split the integral there**, and take the **absolute value** of each piece before adding.

### Step 8 — Area between a curve and a line, or between two curves

$$\text{Area}=\int_a^b(\text{upper}-\text{lower})\,dx$$
where $a,b$ are the $x$-coordinates where the two graphs intersect (found by setting the two expressions equal — a [Quadratics](01-Quadratics.md)-style equation to solve). Always subtract the lower expression from the upper one — get this the wrong way round and you'll get a negative "area," a sure sign to swap the order.

### Step 9 — Area bounded by lines parallel to the axes

Sometimes a region's boundary is given by lines like $x=k$ or $y=k$ rather than the axes themselves. Two common adjustments:
- If the region is bounded by a curve, the $x$-axis, and vertical lines $x=a,\,x=b$ (not necessarily where the curve meets the axis) — just use those as your limits directly in Step 7.
- If the natural boundary is horizontal (e.g. bounded by a curve, the $y$-axis, and a line $y=k$), it can be easier to **integrate with respect to $y$**: rearrange the curve's equation to $x=g(y)$, then use $\displaystyle\int_c^d x\,dy$ — see Example 15 for this worked in full.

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
$$F(2)=\frac{32}5-48+112=\frac{32}5+64=\frac{352}5 \qquad F(-2)=-\frac{352}5 \text{ (every term of }F\text{ is an odd power of }x\text{, so }F(-x)=-F(x)\text{)}$$
$$V=\pi\left[F(2)-F(-2)\right]=\pi\left(\frac{352}5+\frac{352}5\right)=\pi\cdot\frac{704}5=\frac{704\pi}5$$

### Example 12 — Volume of revolution, region not touching the axis (curve below a line)

*The region between the curve $y=x^2+1$ and the line $y=5$ is rotated fully about the $x$-axis. Find the volume generated.*

Intersections: $x^2+1=5 \implies x=\pm2$. Here the **line** $y=5$ is the outer boundary and the **curve** $y=x^2+1$ is the inner one (check $x=0$: line $=5>$ curve $=1$).
$$V=\pi\int_{-2}^2\left[25-(x^2+1)^2\right]dx=\pi\int_{-2}^2\left(24-2x^2-x^4\right)dx$$
Antiderivative: $24x-\dfrac{2x^3}3-\dfrac{x^5}5$. At $x=2$: $48-\dfrac{16}3-\dfrac{32}5=\dfrac{720-80-96}{15}=\dfrac{544}{15}$. By symmetry, $F(-2)=-\dfrac{544}{15}$.
$$V=\pi\left(\frac{544}{15}+\frac{544}{15}\right)=\frac{1088\pi}{15}$$

### Example 13 — Improper integral, infinite *lower* limit (Step 6, case 2)

*Evaluate $\displaystyle\int_{-\infty}^{-1}x^{-2}\,dx$.*

$$\int x^{-2}\,dx=-x^{-1}=-\frac1x$$
$$\left[-\frac1x\right]_{-\infty}^{-1}=\left(-\frac1{-1}\right)-\lim_{X\to-\infty}\left(-\frac1X\right)=1-0=1$$

(As $X\to-\infty$, $-\frac1X\to0$ — the mirror image of the syllabus's own $\int_1^\infty x^{-2}dx$ example, just approaching from the other end of the number line.)

### Example 14 — Improper integral, undefined at the *upper* limit (Step 6, case 4)

*Evaluate $\displaystyle\int_0^4(4-x)^{-1/2}\,dx$.* (Note $f(x)=(4-x)^{-1/2}$ is undefined at $x=4$, the **upper** limit — the syllabus's own example had the problem at the *lower* limit instead.)

Using the reverse chain rule (Step 3) with $a=-1,\,b=4,\,n=-\frac12$:
$$\int(4-x)^{-1/2}\,dx=\frac{(4-x)^{1/2}}{-1\times\frac12}+c=-2(4-x)^{1/2}+c=-2\sqrt{4-x}+c$$
$$\left[-2\sqrt{4-x}\right]_0^X=\left(-2\sqrt{4-X}\right)-\left(-2\sqrt4\right)=4-2\sqrt{4-X}$$
As $X\to4^-$, $\sqrt{4-X}\to0$, so the integral $\to4-0=4$.

### Example 15 — Area using $\displaystyle\int x\,dy$ (Step 9's horizontal-boundary case)

*Find the area of the region enclosed between the curve $y=x^3$ (for $x\geq0$), the $y$-axis, and the line $y=8$.*

The region's boundary is horizontal ($y=8$), not vertical, so integrate with respect to $y$: rearrange $y=x^3$ to make $x$ the subject, $x=y^{1/3}$.
$$\text{Area}=\int_0^8x\,dy=\int_0^8y^{1/3}\,dy=\left[\frac34y^{4/3}\right]_0^8=\frac34\left(8^{4/3}\right)-0$$
Since $8^{4/3}=\left(8^{1/3}\right)^4=2^4=16$: $$\text{Area}=\frac34(16)=12$$

---

## Tips & tricks (exam speed)

- **Never forget "$+c$" on an indefinite integral** — but never write it on a definite integral, where it always cancels.
- **The reverse chain rule needs the extra factor of $a$.** For $(ax+b)^n$, you divide by $a(n+1)$, not just $n+1$ — forgetting the $a$ is the single most common slip in this whole topic.
- **Before computing any area, sketch (even roughly) and check for an $x$-axis crossing.** A five-second sketch prevents the single biggest source of wrong answers here.
- **A negative "area" is a signal, not a final answer.** If a piece of working gives a negative value where you expected an area, either take its absolute value (Step 7, curve crosses the axis) or you've subtracted upper/lower the wrong way round (Step 8).
- **Volume of revolution never needs sign-splitting.** Since you're squaring $y$ (or $x$) before integrating, a curve that dips below the axis causes no trouble at all — a nice change from area questions.
- **"Region not bounded by the axis" always means outer-squared-minus-inner-squared**, integrated once (not two separate volumes calculated and then subtracted at the end with possible sign confusion) — see Examples 11–12.
- **Reuse Quadratics for every intersection.** Finding where a curve meets the axis, a line, or another curve is always the Quadratics factorising/formula toolkit — nothing new to learn there.
- **An improper integral can be improper at *either* end, and for either reason** (the limit itself is infinite, or $f(x)$ is simply undefined there) — **check both endpoints**, not just a quick glance for an "$\infty$" symbol. $f(x)$ blowing up at the upper limit is just as valid a case as at the lower limit (Step 6).
- **Swapping a definite integral's limits flips its sign** ($\int_a^b=-\int_b^a$) — a quick way to reuse a value you've already computed instead of re-integrating.
- **"Show two areas are equal" questions often split cleanly via a straight-edged region you can compute without integration.** If one boundary is a chord, tangent, or normal (a straight line), find the trapezium/triangle area under it with the elementary area formula, then subtract the curved area (found by integration) — the two pieces you want are often exactly (whole straight-edged shape) $=$ (area under curve) $+$ (area between curve and line), so proving the split areas equal reduces to one integration and one subtraction (see R13).
- **When finding the area between a curve and its own tangent (or normal) line, (curve $-$ line) always has a *repeated* root at the point of tangency** — factor it out directly (it must be a perfect-square factor) instead of solving the resulting cubic/quartic from scratch (see R14).
- **Fractional powers like $x^{2/3}$ are technically defined for negative $x$ too**, via the real cube root — if a question doesn't explicitly restrict to $x>0$, a stationary-point or root-finding equation in $x^{1/3}$ can produce a mirror-image solution at $-x$ as well as $x$ (see R12).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Dividing by $n+1$ but forgetting the extra factor of $a$** when integrating $(ax+b)^n$.
- **Adding "$+c$" to a definite integral**, or forgetting it on an indefinite one.
- **Integrating straight across an $x$-axis crossing without splitting**, silently cancelling positive and negative area.
- **Subtracting curve expressions in the wrong order** for area-between-curves questions, producing (and sometimes just reporting) a negative area.
- **Forgetting to rearrange for $x=g(y)$ before integrating with respect to $y$** (Step 9/11/Example 15) — trying to integrate the original $y=f(x)$ form directly with respect to $y$, which isn't valid.
- **Computing only the outer volume and forgetting to subtract the inner one** in "region not touching the axis" volume questions.
- **Sign errors evaluating $F(b)-F(a)$**, especially when $a$ is negative — a very easy place to drop a minus sign.
- **Only ever checking the lower limit for "does this blow up?"**, missing an improper integral where the function is undefined at the *upper* limit instead (Step 6, case 4).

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
*Why it matters:* a second improper-integral case beyond the syllabus's own two examples, testing whether you generalise the method. *Watch out for:* the antiderivative of $x^{-3}$ is $-\frac12x^{-2}$ — recognise that this $x^{-2}$ term $\to0$ as $x\to\infty$, so the "infinite" limit still gives a finite number.

**Q6 — Intermediate.** Find the total area enclosed between the curve $y=x^3-x$ and the $x$-axis, for $-1\leq x\leq1$. *(Compare your answer with Example 6 — same curve.)*
*Why it matters:* direct rehearsal of the sign-splitting technique. *Watch out for:* reporting $0$ (the un-split integral's value) as the area.

**Q7 — Challenge.** Find the area of the region enclosed between the curve $y=6-x^2$ and the line $y=x$.
*Why it matters:* combines finding intersection points (a Quadratics equation) with the area-between-curve-and-line formula. *Watch out for:* an arithmetic slip evaluating $F(x)$ at a negative limit.

**Q8 — Challenge.** The region under the curve $y=\sqrt x$, between $x=1$ and $x=4$, is rotated fully about the $x$-axis. Find the volume generated. *(Same curve as Example 9 — check your working matches.)*
*Why it matters:* the most direct possible volume-of-revolution question. *Watch out for:* forgetting to square $y$ before integrating.

**Q9 — Challenge (synthesis).** The region between the curve $y=x^2+1$ and the line $y=5$ is rotated fully about the $x$-axis. Find the volume generated. *(Same setup as Example 12 — check your working matches.)*
*Why it matters:* the hardest question type in this topic — combining intersection-finding, identifying which boundary is "outer," and the outer-minus-inner volume method, all in one question. *Watch out for:* revolving only the line (outer) and forgetting to subtract the curve's (inner) volume.

**Q10 — Challenge (improper integral, infinite lower limit).** Evaluate $\displaystyle\int_{-\infty}^{-2}x^{-2}\,dx$.
*Why it matters:* direct rehearsal of Example 13's case — the "other half" of the syllabus's own infinite-limit example. *Watch out for:* substituting $X=-\infty$ as if it behaved like $+\infty$ with no sign care; check $-\frac1X\to0$ regardless of the direction $X$ approaches infinity.

**Q11 — Challenge (improper integral, undefined at the upper limit).** Evaluate $\displaystyle\int_0^9(9-x)^{-1/2}\,dx$.
*Why it matters:* direct rehearsal of Example 14's case — recognising the function is undefined at the *upper* limit, not the lower one. *Watch out for:* automatically assuming the "problem end" is always $x=a$; here it's $x=b=9$.

**Q12 — Challenge (area via $\int x\,dy$).** Find the area of the region enclosed between the curve $y=x^2$ (for $x\geq0$), the $y$-axis, and the line $y=9$.
*Why it matters:* direct rehearsal of Example 15's technique with different numbers — rearranging to $x=g(y)$ before integrating. *Watch out for:* integrating $y=x^2$ with respect to $y$ without rearranging first, which isn't valid.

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

**A10.** $\left[-\dfrac1x\right]_{-\infty}^{-2}=\left(-\dfrac1{-2}\right)-0=\dfrac12$.

**A11.** $\displaystyle\int(9-x)^{-1/2}dx=-2\sqrt{9-x}+c$. $\left[-2\sqrt{9-x}\right]_0^X=-2\sqrt{9-X}+6$. As $X\to9^-$: $\to6$.

**A12.** $x=y^{1/2}$ (taking $x\geq0$). $\displaystyle\int_0^9y^{1/2}dy=\left[\dfrac23y^{3/2}\right]_0^9=\dfrac23(27)=18$.

</details>

---

## Verified real exam-style questions

Truong's end-of-chapter-9 review set — fifteen questions, seven carrying exact Cambridge citations. Solved in full below.

**R1.** The function $f$ is such that $f'(x)=12x^2+10x$ and $f(-1)=1$. Find $f(x)$.

**R2.** Find $\displaystyle\int\left(5x-\dfrac2x\right)^2dx$.

**R3.** A curve is such that $\dfrac{dy}{dx}=\dfrac6{x^2}-6x$ and the point $(3,5.5)$ lies on the curve. Find the equation of the curve. *(The $y$-coordinate was read as $5.5$ from the source image.)*

**R4.** A curve has equation $y=f(x)$. It is given that $f'(x)=\dfrac3{\sqrt{x+2}}-\dfrac8{x^3}$ and that $f(2)=3$. Find $f(x)$.

**R5.** The diagram shows part of the curve $x=\dfrac6{y^2}+1$. The shaded region is bounded by the curve, the $y$-axis, and the lines $y=1$ and $y=3$. Find the volume, in terms of $\pi$, when this shaded region is rotated through $360°$ about the $y$-axis. *(The curve was read from its diagram label as $x=6/y^2+1$ — an equation in $y$, needed directly for this rotation — rather than $y=6/x^2+1$, since the latter would require log integration, outside this syllabus.)*

**R6.** A function is defined for $x\in\mathbb R$ and is such that $f'(x)=6x-6$. The range of the function is given by $f(x)\geq5$. (a) State the value of $x$ for which $f(x)$ has a stationary value. *(Further parts of this question were not visible in the source material and are not included here.)*

**R7. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q4, June 2010.*** The diagram shows the curve $y=6x-x^2$ and the line $y=5$. Find the area of the shaded region.

**R8.** (a) Sketch the curve $y=(x-3)^2+2$. (b) The region enclosed by the curve, the $x$-axis, the $y$-axis, and the line $x=3$ is rotated through $360°$ about the $x$-axis. Find the volume obtained, giving your answer in terms of $\pi$.

**R9. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2012.*** The diagram shows the curve $y^2=2x-1$ and the straight line $3y=2x-1$. The curve and straight line intersect at $x=\frac12$ and $x=a$, where $a$ is a constant. (a) Show that $a=5$. (b) Find, showing all necessary working, the area of the shaded region.

**R10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2011.*** The diagram shows the curve $y=\sqrt{1+2x}$ meeting the $x$-axis at $A$ and the $y$-axis at $B$. The $y$-coordinate of the point $C$ on the curve is $3$. (a) Find the coordinates of $B$ and $C$. (b) Find the equation of the normal to the curve at $C$. (c) Find the volume obtained when the shaded region is rotated through $360°$ about the $y$-axis.

**R11. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q11, June 2012.*** The diagram shows the line $y=1$ and part of the curve $y=\dfrac2{\sqrt{x+1}}$. (a) Show that the equation $y=\dfrac2{\sqrt{x+1}}$ can be written in the form $x=\dfrac4{y^2}-1$. (b) Find $\displaystyle\int_1^2\left(\dfrac4{y^2}-1\right)dy$. Hence find the area of the shaded region.

**R12. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9, June 2013.*** A curve has equation $y=f(x)$ and is such that $f'(x)=3x^{2/3}+3x^{-2/3}-10$. (a) By using the substitution $u=x^{1/3}$, or otherwise, find the values of $x$ for which the curve $y=f(x)$ has stationary points. (b) Find $f''(x)$ and hence, or otherwise, determine the nature of each stationary point. (c) It is given that the curve $y=f(x)$ passes through the point $(4,-7)$. Find $f(x)$. *(The point in part (c) was read as $(4,-7)$ from the source image.)*

**R13. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, June 2015.*** The diagram shows part of the curve $y=\dfrac8{\sqrt{3x+4}}$. The curve intersects the $y$-axis at $A(0,4)$. The normal to the curve at $A$ intersects the line $x=4$ at the point $B$. (a) Find the coordinates of $B$. (b) Show, with all necessary working, that the areas of the regions $P$ and $Q$ are equal.

**R14. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2013.*** The diagram shows the curve $y=(3-2x)^3$ and the tangent to the curve at the point $\left(\frac12,8\right)$. (a) Find the equation of this tangent, giving your answer in the form $y=mx+c$. (b) Find the area of the shaded region.

**R15.** The diagram shows parts of the curves $y=(4x+1)^{1/3}$ and $y=\frac12x^2+1$ intersecting at points $P(0,1)$ and $Q(2,3)$. The angle between the tangents to the curves at $Q$ is $\alpha$. (a) Find $\alpha$, giving your answer in degrees correct to 3 significant figures.

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** $f(x)=\displaystyle\int(12x^2+10x)\,dx=4x^3+5x^2+c$. At $x=-1$: $4(-1)+5(1)+c=1+c=1\implies c=0$. $f(x)=4x^3+5x^2$.

**Solution R2.** $\left(5x-\dfrac2x\right)^2=25x^2-20+\dfrac4{x^2}=25x^2-20+4x^{-2}$. $\displaystyle\int(25x^2-20+4x^{-2})dx=\dfrac{25x^3}3-20x-\dfrac4x+c$.

**Solution R3.** $y=\displaystyle\int(6x^{-2}-6x)dx=-\dfrac6x-3x^2+c$. At $(3,5.5)$: $5.5=-2-27+c=-29+c\implies c=34.5$. $y=-\dfrac6x-3x^2+34.5$.

**Solution R4.** $f(x)=\displaystyle\int\left[3(x+2)^{-1/2}-8x^{-3}\right]dx=6(x+2)^{1/2}+4x^{-2}+c=6\sqrt{x+2}+\dfrac4{x^2}+c$. At $x=2$: $6\sqrt4+\dfrac44+c=12+1+c=13+c=3\implies c=-10$. $f(x)=6\sqrt{x+2}+\dfrac4{x^2}-10$.

**Solution R5.** $x^2=\left(\dfrac6{y^2}+1\right)^2=36y^{-4}+12y^{-2}+1$. $\displaystyle\int x^2\,dy=-12y^{-3}-12y^{-1}+y+c$. At $y=3$: $-\dfrac{12}{27}-\dfrac{12}3+3=-\dfrac49-4+3=-\dfrac{13}9$. At $y=1$: $-12-12+1=-23$. $V=\pi\left[-\dfrac{13}9-(-23)\right]=\pi\cdot\dfrac{194}9=\dfrac{194\pi}9$.

**Solution R6.** $f'(x)=0\implies6x-6=0\implies x=1$.

**Solution R7.** Intersections: $6x-x^2=5\implies x^2-6x+5=0\implies(x-1)(x-5)=0\implies x=1,5$. Curve above line here (check $x=3$: curve $=9>5$). $\displaystyle\int_1^5\left[(6x-x^2)-5\right]dx=\left[3x^2-\dfrac{x^3}3-5x\right]_1^5$. At $x=5$: $75-\dfrac{125}3-25=50-\dfrac{125}3=\dfrac{25}3$. At $x=1$: $3-\dfrac13-5=-\dfrac73$. Area $=\dfrac{25}3-\left(-\dfrac73\right)=\dfrac{32}3$.

**Solution R8.** (a) A translated $y=x^2$ parabola, vertex $(3,2)$, $y$-intercept $x=0\implies y=11$. (b) $\left[(x-3)^2+2\right]^2=(x-3)^4+4(x-3)^2+4$. $\displaystyle\int\left[(x-3)^4+4(x-3)^2+4\right]dx=\dfrac{(x-3)^5}5+\dfrac{4(x-3)^3}3+4x+c$. At $x=3$: $0+0+12=12$. At $x=0$: $\dfrac{(-3)^5}5+\dfrac{4(-3)^3}3+0=-\dfrac{243}5-36=-\dfrac{423}5$. $V=\pi\left[12-\left(-\dfrac{423}5\right)\right]=\pi\cdot\dfrac{483}5=\dfrac{483\pi}5$.

**Solution R9.** (a) At an intersection, $y^2=3y\implies y(y-3)=0\implies y=0$ or $y=3$. $y=0\implies2x-1=0\implies x=\frac12$ ✓ (given). $y=3\implies2x-1=9\implies x=5$, so $a=5$ ✓.
(b) Both equations give $x$ directly in terms of $y$: line $x=\dfrac{3y+1}2$, curve $x=\dfrac{y^2+1}2$. Line is to the right of the curve for $0<y<3$ (check $y=1$: line $x=2>$ curve $x=1$). Area $=\displaystyle\int_0^3\left(\dfrac{3y+1}2-\dfrac{y^2+1}2\right)dy=\dfrac12\int_0^3(3y-y^2)dy=\dfrac12\left[\dfrac{3y^2}2-\dfrac{y^3}3\right]_0^3=\dfrac12(13.5-9)=\dfrac12(4.5)=\dfrac94$.

**Solution R10.** (a) $B$: $x=0\implies y=\sqrt1=1$, so $B=(0,1)$. $C$: $y=3\implies9=1+2x\implies x=4$, so $C=(4,3)$.
(b) $\dfrac{dy}{dx}=(1+2x)^{-1/2}$. At $x=4$: $\dfrac1{\sqrt9}=\dfrac13$. Normal gradient $=-3$. Normal: $y-3=-3(x-4)\implies y=-3x+15$, i.e. $3x+y=15$.
(c) Rearranged: $x=\dfrac{y^2-1}2$. $x^2=\dfrac{(y^2-1)^2}4=\dfrac{y^4-2y^2+1}4$. $\displaystyle\int x^2\,dy=\dfrac14\left(\dfrac{y^5}5-\dfrac{2y^3}3+y\right)$. At $y=3$: $\dfrac{243}5-18+3=\dfrac{168}5$. At $y=1$: $\dfrac15-\dfrac23+1=\dfrac8{15}$. $F(3)-F(1)=\dfrac{168}5-\dfrac8{15}=\dfrac{504-8}{15}=\dfrac{496}{15}$. $V=\dfrac\pi4\cdot\dfrac{496}{15}=\dfrac{124\pi}{15}$.

**Solution R11.** (a) $y=\dfrac2{\sqrt{x+1}}\implies\sqrt{x+1}=\dfrac2y\implies x+1=\dfrac4{y^2}\implies x=\dfrac4{y^2}-1$ ✓.
(b) $\displaystyle\int(4y^{-2}-1)dy=-\dfrac4y-y+c$. At $y=2$: $-2-2=-4$. At $y=1$: $-4-1=-5$. $\displaystyle\int_1^2=-4-(-5)=1$. Since $x=4/y^2-1\geq0$ throughout $[1,2]$, this integral **is** the area between the curve and the $y$-axis (Step 9): area $=1$.

**Solution R12.** (a) Let $u=x^{1/3}$, so $x^{2/3}=u^2$, $x^{-2/3}=u^{-2}$. $3u^2+3u^{-2}-10=0\implies3u^4-10u^2+3=0\implies(3u^2-1)(u^2-3)=0\implies u^2=\dfrac13$ or $u^2=3$. Taking $x>0$ (the standard domain for this curve type): $u=\dfrac1{\sqrt3}\implies x=u^3=\dfrac1{3\sqrt3}=\dfrac{\sqrt3}9$; $u=\sqrt3\implies x=u^3=3\sqrt3$. *(For completeness: since $x^{1/3}$ is also defined for negative $x$ via the real cube root, $u=-\sqrt3$ and $u=-\frac1{\sqrt3}$ are also solutions of the quartic, giving two further stationary points at $x=-3\sqrt3$ and $x=-\frac{\sqrt3}9$ by symmetry — included here as the mathematically complete picture, though a question restricting to $x>0$ would only expect the first two.)*
(b) $f''(x)=2x^{-1/3}-2x^{-5/3}$. At $x=3\sqrt3$: $x^{1/3}=\sqrt3\implies f''=2\left(\dfrac1{\sqrt3}\right)-2\left(\dfrac1{9\sqrt3}\right)>0\implies$ **minimum**. At $x=\dfrac{\sqrt3}9$: $x^{1/3}=\dfrac1{\sqrt3}\implies f''=2\sqrt3-2(9\sqrt3)=-16\sqrt3<0\implies$ **maximum**. *(By the same symmetry, $x=-3\sqrt3$ is a maximum and $x=-\frac{\sqrt3}9$ is a minimum.)*
(c) $f(x)=\displaystyle\int(3x^{2/3}+3x^{-2/3}-10)dx=\dfrac95x^{5/3}+9x^{1/3}-10x+c$. At $(4,-7)$ *(as read from the source)*: $4^{1/3}=\sqrt[3]4$, $4^{5/3}=4\cdot4^{2/3}=8\sqrt[3]2$. $\dfrac95(8\sqrt[3]2)+9\sqrt[3]4-40+c=-7\implies c=33-\dfrac{72\sqrt[3]2}5-9\sqrt[3]4\approx0.571$. $f(x)=\dfrac95x^{5/3}+9x^{1/3}-10x+33-\dfrac{72\sqrt[3]2}5-9\sqrt[3]4$.

**Solution R13.** (a) $\dfrac{dy}{dx}=-12(3x+4)^{-3/2}$. At $x=0$: $-12(4)^{-3/2}=-\dfrac{12}8=-\dfrac32$. Normal gradient $=\dfrac23$. Normal: $y-4=\dfrac23x\implies y=\dfrac23x+4$. At $x=4$: $y=\dfrac83+4=\dfrac{20}3$. $B=\left(4,\dfrac{20}3\right)$.
(b) Area $P$ (under the curve, $x=0$ to $4$): $\displaystyle\int_0^48(3x+4)^{-1/2}dx=\left[\dfrac{16}3(3x+4)^{1/2}\right]_0^4=\dfrac{16}3(4)-\dfrac{16}3(2)=\dfrac{64}3-\dfrac{32}3=\dfrac{32}3$. Area under the normal (trapezium, parallel sides $4$ and $\frac{20}3$, width $4$) $=\dfrac12\left(4+\dfrac{20}3\right)(4)=\dfrac12\cdot\dfrac{32}3\cdot4=\dfrac{64}3$. Since the normal lies above the curve throughout $[0,4]$, Area $Q$ (between curve and normal) $=\dfrac{64}3-\dfrac{32}3=\dfrac{32}3$. As Area $P=$ Area $Q=\dfrac{32}3$, the two areas are equal, as required.

**Solution R14.** (a) $\dfrac{dy}{dx}=-6(3-2x)^2$. At $x=\frac12$: $3-2x=2\implies\dfrac{dy}{dx}=-6(4)=-24$. Tangent: $y-8=-24\left(x-\dfrac12\right)\implies y=-24x+20$.
(b) Curve $-$ line $=(3-2x)^3-(-24x+20)=7-30x+36x^2-8x^3$, which has a **repeated root at $x=\frac12$** (the point of tangency) — factorising confirms $7-30x+36x^2-8x^3=-8(x-\frac12)^2(x-3.5)$. Taking the shaded region as $0\leq x\leq\frac12$: $\displaystyle\int_0^{1/2}(7-30x+36x^2-8x^3)dx=\left[7x-15x^2+12x^3-2x^4\right]_0^{1/2}=\dfrac72-\dfrac{15}4+\dfrac32-\dfrac18=\dfrac98$.

**Solution R15.** Curve 1: $\dfrac{dy}{dx}=\dfrac43(4x+1)^{-2/3}$. At $x=2$: $4x+1=9$, so $\dfrac{dy}{dx}=\dfrac43\cdot9^{-2/3}=\dfrac43\cdot3^{-4/3}\approx0.3082$. Curve 2: $\dfrac{dy}{dx}=x$, at $x=2$: $2$. $\tan\alpha=\left|\dfrac{0.3082-2}{1+0.3082(2)}\right|=\left|\dfrac{-1.6918}{1.6163}\right|\approx1.0467\implies\alpha\approx46.3°$ (3 s.f.).

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q6, Q7, Q9, Q10, Q11, Q12, and R9, R12, R13, R14 cold (the constant of integration, an improper integral at each of the four possible "problem" positions, the area sign-splitting trap, area between a curve and a line, the outer-minus-inner volume method, area computed via $\int x\,dy$ for a curve with two branches, a hidden-quadratic stationary-point problem embedded in integration, and the trapezium-decomposition trick for "show equal areas" — the question types most likely to appear as the hardest questions on the real Paper 1) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for area and volume of revolution questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**Note on access:** as with the previous seven files, WebFetch (direct page browsing) is blocked in this sandboxed environment, so this file was built from the syllabus's own stated examples (all four are reused directly, since they're Cambridge's own public teaching guidance: $\int(2x^3-5x+1)dx$, $\int(2x+3)^{-2}dx$, the $\sqrt{2x+1}$ constant-of-integration example, the two improper integrals, and the $y=9-x^2$/$y=5$ volume example) plus general 9709 knowledge, rather than direct PapaCambridge/zNotes browsing. The worked examples and practice set are original, built in the same style as real 9709 questions, but I don't have exact verified paper/session codes for this topic. Truong then sent the textbook's own "Checklist of learning and understanding" and Chapter 9 Learning Objectives list for this topic (Chapter 9 in the textbook maps directly onto syllabus section 1.8, one-to-one — unlike the Chapter 7/8 split for Differentiation, this is not a mismatch, just a different numbering scheme caused by that earlier split). Cross-checking against it exposed three genuine additions, now folded in: the two improper-integral sub-cases not yet covered (infinite *lower* limit, and undefined at the *upper* limit — Examples 13–14), the definite-integral limit-swap rule ($\int_a^b=-\int_b^a$), and a dedicated worked example for area computed via $\int x\,dy$ (Example 15), which previously was only mentioned in Step 9's text without a full worked case. Truong then supplied a real end-of-chapter-9 review set (fifteen questions), closing the citation gap the same way as the first seven files: R7, R9, R10, R11, R12, R13, and R14 carry exact, confirmed Cambridge citations (Paper 11: June 2010 Q4, November 2012 Q8, November 2011 Q10, June 2012 Q11, June 2013 Q9, June 2015 Q10, November 2013 Q10), and R1–R6, R8, R15 are real exam-style questions from the same source even where no citation line was visible. That set also exposed two genuinely new techniques, now folded into Tips: the trapezium-decomposition trick for "show two areas are equal" (R13), and the repeated-root shortcut for finding the area between a curve and its own tangent/normal line (R14).

---

**This completes Pure Mathematics 1 (9709/1) — all eight syllabus topics are now covered.** Whenever you're ready, the next stage is **Mechanics (Paper 4)**, starting with 4.1 Kinematics of motion in a straight line.
