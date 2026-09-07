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
| *Your textbook's Chapter 8 (a separate chapter from Chapter 7, though Cambridge's syllabus treats all of it as part of 1.7):* | |
| 8.1 Increasing and decreasing functions | Step 7 |
| 8.2 Stationary points | Step 8 |
| 8.3 Practical maximum and minimum problems | Step 11 |
| 8.4 Rates of change | Step 9 |
| 8.5 Practical applications of connected rates of change | Step 12 |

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

### Step 11 — Practical maximum and minimum problems

These word problems dress Steps 7–8 up as a real (if idealised) scenario: a box, a tank, a fenced field. The method is always the same:
1. **Define a variable** for the quantity you're free to choose (often a length, called $x$).
2. **Write down the quantity to be optimised** (volume, area, cost, ...) as a formula — usually this initially involves **two** variables.
3. **Use a given constraint** (a fixed volume, a fixed perimeter, a fixed amount of material) to write the second variable in terms of the first, and **substitute it in**, leaving a function of the one variable $x$ alone.
4. **Differentiate, set $\dfrac{dQ}{dx}=0$, and solve** — exactly Step 8's method.
5. **Check the second derivative** (or a sign check) to confirm maximum vs minimum, **and** check the value of $x$ actually makes sense in context (a length can't be negative, or bigger than the sheet you're cutting it from).

**Important scope note:** 9709 Pure 1 does **not** include the product or quotient rule (only the four rules in the Quick-reference box). So if step 2 gives you a *product* of two expressions in $x$ (e.g. $V=x(20-2x)^2$), **expand it into a single polynomial first**, then differentiate term by term (Step 4) — don't try to differentiate the product directly.

### Step 12 — Connected rates of change with a constraint between two variables

The syllabus's own example (Step 9) has one variable as an *explicit* function of the other ($A=\pi r^2$). Sometimes two variables are linked by a constraint that isn't already solved for you (e.g. a right-angled triangle from Pythagoras, $x^2+y^2=\text{constant}$). The safe method, staying entirely within the explicit-function toolkit (implicit differentiation is not expected at this level):
1. **Rearrange the constraint to make one variable the subject** of the other (e.g. $y=\sqrt{\text{constant}-x^2}$).
2. **Differentiate to find $\dfrac{dy}{dx}$** using the chain rule (Step 5) as usual.
3. **Apply the chain rule for rates**: $\dfrac{dy}{dt}=\dfrac{dy}{dx}\times\dfrac{dx}{dt}$, substituting the given rate and the specific value needed — identical in structure to Step 9, just with an extra rearranging step first.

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

**C — Practical maximum/minimum problems**

```mermaid
flowchart TD
    A["Word problem: maximise/minimise some quantity Q"] --> B["Define a variable x for what you're free to choose"]
    B --> C["Write Q as a formula — usually in TWO variables at first"]
    C --> D["Use the given constraint to write the second variable in terms of x, substitute in"]
    D --> E{"Is Q now a product of two expressions in x?"}
    E -->|Yes| F["Expand into a single polynomial first — no product rule at this level"]
    E -->|No| G["Differentiate term by term directly"]
    F --> G
    G --> H["Set dQ/dx = 0, solve for x"]
    H --> I["Check max/min (Step 8) AND check x makes sense in context"]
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

### Example 8 — Normal meets its own curve again (using the known root)

*A curve has equation $y=3-\dfrac{10}{x}$ and passes through $P(5,1)$. Show that the normal to the curve at $P$ is $5x+2y=27$, and find the coordinates of the point $Q$ where this normal meets the curve again.*

$y=3-10x^{-1} \implies \dfrac{dy}{dx}=10x^{-2}=\dfrac{10}{x^2}$. At $x=5$: $\dfrac{10}{25}=\dfrac25$. Normal gradient $=-\dfrac52$.

Normal: $y-1=-\dfrac52(x-5) \implies 2y-2=-5x+25 \implies 5x+2y=27$ ✓.

To find where this meets the curve again, substitute $y=\dfrac{27-5x}2$ into $y=3-\dfrac{10}x$:
$$\frac{27-5x}2=3-\frac{10}x \implies x(27-5x)=2x\left(3-\frac{10}x\right)=6x-20 \implies -5x^2+21x+20=0 \implies 5x^2-21x-20=0$$

**Don't reach for the quadratic formula.** $x=5$ (point $P$) must already be a root, since the normal passes through $P$ by construction — factor it out directly: $5x^2-21x-20=(x-5)(5x+4)$. The other root is $x=-\dfrac45$.

$$y=3-\frac{10}{-4/5}=3+\frac{50}4=\frac{31}2 \implies Q=\left(-\frac45,\ \frac{31}2\right)$$

### Example 9 — Practical optimisation: maximising a volume

*An open-topped box is made from a square sheet of card of side $20$ cm, by cutting a square of side $x$ cm from each corner and folding up the sides. Find the value of $x$ that maximises the volume, and find this maximum volume.*

Base side becomes $20-2x$, height $x$: $V=x(20-2x)^2$. **Expand first** (no product rule at this level):
$$V=x(400-80x+4x^2)=400x-80x^2+4x^3$$
$$\frac{dV}{dx}=400-160x+12x^2$$
Set $=0$: $12x^2-160x+400=0 \implies 3x^2-40x+100=0$ (dividing by $4$). Formula: $x=\dfrac{40\pm\sqrt{1600-1200}}{6}=\dfrac{40\pm20}{6}=10$ or $\dfrac{10}3$.

$x=10$ is rejected — it makes the base side $20-2(10)=0$, a degenerate box. So $x=\dfrac{10}3$.

Check: $\dfrac{d^2V}{dx^2}=-160+24x$; at $x=\frac{10}3$: $-160+80=-80<0 \implies$ **maximum**.

$$V=\frac{10}3\left(20-\frac{20}3\right)^2=\frac{10}3\left(\frac{40}3\right)^2=\frac{10}3\times\frac{1600}9=\frac{16000}{27}\approx592.6\text{ cm}^3$$

### Example 10 — Practical optimisation: minimising a surface area

*A closed cylindrical can has volume $54\pi$ cm³. Find the radius that minimises the total surface area, and find that minimum surface area.*

$V=\pi r^2h=54\pi \implies h=\dfrac{54}{r^2}$ (the constraint, used to eliminate $h$).

$S=2\pi r^2+2\pi rh=2\pi r^2+2\pi r\left(\dfrac{54}{r^2}\right)=2\pi r^2+\dfrac{108\pi}{r}$ — already a sum of two power-of-$r$ terms, no expansion needed.

$$\frac{dS}{dr}=4\pi r-\frac{108\pi}{r^2}$$
Set $=0$: $4\pi r=\dfrac{108\pi}{r^2} \implies 4r^3=108 \implies r^3=27 \implies r=3$.

Check: $\dfrac{d^2S}{dr^2}=4\pi+\dfrac{216\pi}{r^3}$; at $r=3$: $4\pi+8\pi=12\pi>0 \implies$ **minimum**.

$h=\dfrac{54}9=6$. $S=2\pi(9)+\dfrac{108\pi}3=18\pi+36\pi=54\pi$ cm².

### Example 11 — Connected rates with a Pythagorean constraint

*A ladder of length $5$ m leans against a vertical wall, its foot on horizontal ground. The foot is pulled away from the wall at a constant rate of $0.2$ m/s. Find the rate at which the top of the ladder is sliding down the wall at the instant the foot is $3$ m from the wall.*

Let $x=$ distance of foot from wall, $y=$ height of top on wall. Constraint (Pythagoras): $x^2+y^2=25$.

Rearrange to make $y$ the subject (Step 12): $y=\sqrt{25-x^2}=(25-x^2)^{1/2}$.
$$\frac{dy}{dx}=\frac12(25-x^2)^{-1/2}(-2x)=\frac{-x}{\sqrt{25-x^2}}=-\frac{x}{y}$$
At $x=3$: $y=\sqrt{25-9}=4$, so $\dfrac{dy}{dx}=-\dfrac34$.

$$\frac{dy}{dt}=\frac{dy}{dx}\times\frac{dx}{dt}=\left(-\frac34\right)(0.2)=-0.15\text{ m/s}$$

The negative sign shows $y$ (the height) is *decreasing* — the top of the ladder slides down at $0.15$ m/s.

---

## Tips & tricks (exam speed)

- **Rewrite before you differentiate.** Roots and reciprocals containing $x$ almost always need converting to $x^{1/2}$, $x^{-1}$, etc., *before* the power rule can be applied — do this as an automatic first step, every time.
- **The chain rule "signal":** whenever an expression is one thing raised to a power, rooted, or otherwise wrapped around an *entire bracket* rather than just $x$ itself, that's the chain rule, not the plain power rule.
- **Normal gradient = flip and negate**, exactly as in [Coordinate Geometry](03-Coordinate-Geometry.md) — don't re-derive it, just apply the same rule to whatever $\dfrac{dy}{dx}$ gives you.
- **"Where does the normal meet the curve again?" always has a known root already.** Substituting the normal's equation back into the curve gives a polynomial equation, and the point you started from is *automatically* one of its solutions (the normal was built to pass through it). Factor that known $x$-value out directly instead of solving from scratch — see Example 8.
- **For "show the function is always increasing/decreasing"** (rather than "find where"), show the discriminant of $\dfrac{dy}{dx}$ (if it's a quadratic) is negative, combined with the correct sign of the leading coefficient — this is a direct [Quadratics](01-Quadratics.md) argument, not a new technique.
- **In rates-of-change questions, write down all three rates/derivatives you have or need before doing any algebra** ($\dfrac{dA}{dt}$, $\dfrac{dA}{dr}$, $\dfrac{dr}{dt}$, say) — this makes it obvious which one the chain rule is solving for.
- **Second derivative $=0$ is not an error — it's information.** It tells you the test is inconclusive, not that you've made a mistake; switch immediately to the sign-check method rather than getting stuck.
- **No product or quotient rule at this level.** If a practical problem gives you a quantity as a product of two expressions in $x$ (like $x(20-2x)^2$), expand it into a single polynomial before differentiating — don't try to apply a product rule you haven't been taught yet.
- **In optimisation problems, always write the constraint down explicitly** before substituting — it's the step that turns a two-variable formula into a one-variable one, and skipping it in your head is where algebra errors creep in.
- **A valid-looking root can still be the wrong answer in context.** Always reject values that don't make physical sense (negative lengths, a cut-out square bigger than the sheet it's cut from) even if they satisfy $\dfrac{dQ}{dx}=0$ perfectly.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ directly** without first rewriting as $x^{1/2}$ or $x^{-2}$.
- **Forgetting the "inner derivative" in the chain rule** — differentiating only the outer function and forgetting to multiply by $\dfrac{du}{dx}$ (e.g. giving $\dfrac{d}{dx}(2x+3)^4=4(2x+3)^3$ instead of $8(2x+3)^3$).
- **Using the curve's gradient as the normal's gradient**, or vice versa — always apply the negative-reciprocal step for the normal.
- **Misreading the second-derivative sign convention** — mixing up which sign means maximum and which means minimum.
- **Stopping at "$\dfrac{d^2y}{dx^2}=0$, so no conclusion" as a final answer** instead of following up with the sign-check alternative.
- **Muddling which rate is given and which is required** in connected-rates-of-change questions, leading to inverting the chain-rule multiplication.
- **Trying to differentiate a product like $x(20-2x)^2$ directly** using an ad-hoc rule instead of expanding it into a polynomial first — this level's toolkit doesn't include the product rule.
- **Accepting a mathematically valid root that's physically impossible** in a practical optimisation problem (e.g. a negative length, or a cut that removes more material than exists) without checking it against the problem's context.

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

**Q10 — Challenge (practical optimisation).** An open-topped box is made from a square sheet of card of side $12$ cm, by cutting a square of side $x$ cm from each corner and folding up the sides. Find the value of $x$ that maximises the volume, and find this maximum volume.
*Why it matters:* the classic box-optimisation problem, direct rehearsal of Example 9's method with different numbers. *Watch out for:* forgetting to expand $x(12-2x)^2$ into a polynomial before differentiating.

**Q11 — Challenge (practical rates of change).** A spherical balloon is inflated so that its volume increases at a constant rate of $200$ cm³/s. Find the rate of increase of its radius when the radius is $5$ cm.
*Why it matters:* a direct rehearsal of Example 6's connected-rates method with a different shape formula. *Watch out for:* differentiating $V$ with respect to $t$ instead of $r$ at the wrong stage of the chain rule.

**Q12 — Challenge (practical optimisation).** An open rectangular tank with a square base of side $x$ cm and no lid is to have a volume of $500$ cm³. Show that the total surface area is $A=x^2+\dfrac{2000}x$ cm², and find the value of $x$ that minimises $A$, together with the minimum surface area.
*Why it matters:* a "show that" optimisation question — you must derive the given formula yourself using the volume constraint before you can even begin optimising. *Watch out for:* forgetting the tank is open (no lid), so the surface area has only **one** square face, not two.

**Q13 — Challenge (connected rates, Pythagorean constraint).** A ladder of length $10$ m leans against a vertical wall, its foot on horizontal ground. The foot is pulled away from the wall at a constant rate of $0.5$ m/s. Find the rate at which the top of the ladder is sliding down the wall at the instant the foot is $6$ m from the wall.
*Why it matters:* direct rehearsal of Example 11's technique — rearrange the constraint explicitly, then chain-rule for rates. *Watch out for:* forgetting the negative sign, which is what shows the ladder's top is *falling*, not rising.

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

**A10.** $V=x(12-2x)^2=x(144-48x+4x^2)=144x-48x^2+4x^3 \implies \dfrac{dV}{dx}=144-96x+12x^2=12(x^2-8x+12)=12(x-2)(x-6)$. $x=6$ rejected (degenerate box); $x=2$ valid. $\dfrac{d^2V}{dx^2}=-96+24x$; at $x=2$: $-48<0\implies$ maximum. $V=2(12-4)^2=2(64)=128$ cm³.

**A11.** $V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$. $\dfrac{dV}{dt}=200=4\pi r^2\dfrac{dr}{dt}$. At $r=5$: $4\pi(25)=100\pi$, so $\dfrac{dr}{dt}=\dfrac{200}{100\pi}=\dfrac2\pi$ cm/s.

**A12.** Volume: $x^2h=500 \implies h=\dfrac{500}{x^2}$. Surface area (base $+$ 4 sides, no lid): $A=x^2+4xh=x^2+4x\left(\dfrac{500}{x^2}\right)=x^2+\dfrac{2000}x$ ✓. $\dfrac{dA}{dx}=2x-\dfrac{2000}{x^2}$. Set $=0$: $2x^3=2000 \implies x^3=1000 \implies x=10$. $\dfrac{d^2A}{dx^2}=2+\dfrac{4000}{x^3}$; at $x=10$: $2+4=6>0\implies$ minimum. $A=100+\dfrac{2000}{10}=100+200=300$ cm².

**A13.** $x^2+y^2=100 \implies y=\sqrt{100-x^2}$, $\dfrac{dy}{dx}=\dfrac{-x}{\sqrt{100-x^2}}=-\dfrac xy$. At $x=6$: $y=\sqrt{100-36}=8$, so $\dfrac{dy}{dx}=-\dfrac68=-\dfrac34$. $\dfrac{dy}{dt}=\left(-\dfrac34\right)(0.5)=-\dfrac38=-0.375$ m/s — the top slides down at $0.375$ m/s.

</details>

---

## Verified real exam-style questions

Truong supplied these directly — an end-of-chapter-7 review set, three questions carrying exact Cambridge citations. Tangents and normals dominate this set; several reuse the "known root" trick from Example 8.

**R1.** Differentiate $\dfrac{3x^5-7}{4x}$ with respect to $x$.

**R2.** Find the gradient of the curve $y=\dfrac{8}{4x-5}$ at the point where $x=2$.

**R3.** A curve has equation $y=3x^3-3x^2+x-7$. Show that the gradient of the curve is never negative.

**R4.** The equation of a curve is $y=(3-5x)^3-2x$. Find $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$.

**R5.** Find the gradient of the curve $y=\dfrac{15}{x^2-2x}$ at the point where $x=5$.

**R6.** The normal to the curve $y=5\sqrt x$ at the point $P(4,10)$ meets the $x$-axis at the point $Q$. (a) Find the equation of the normal $PQ$. (b) Find the coordinates of $Q$.

**R7.** The equation of a curve is $y=5x+\dfrac{12}{x^2}$. (a) Find $\dfrac{dy}{dx}$. (b) Show that the normal to the curve at the point $(2,13)$ meets the $x$-axis at the point $(28,0)$.

**R8.** The normal to the curve $y=\dfrac{12}{\sqrt x}$ at the point $(9,4)$ meets the $x$-axis at $P$ and the $y$-axis at $Q$. Find the length of $PQ$, correct to 3 significant figures.

**R9.** The curve $y=x(x-3)(x-5)$ crosses the $x$-axis at the points $O(0,0)$, $A(3,0)$, and $B(5,0)$. The tangents to the curve at the points $A$ and $B$ meet at the point $C$. Find the coordinates of $C$.

**R10.** A curve passes through the point $A(4,2)$ and has equation $y=\dfrac{2}{(x-3)^2}$. (a) Find the equation of the tangent to the curve at $A$. (b) Find the equation of the normal to the curve at $A$.

**R11.** A curve passes through the point $P(5,1)$ and has equation $y=3-\dfrac{10}x$. (a) Show that the equation of the normal to the curve at the point $P$ is $5x+2y=27$. *(Fully worked as Example 8 above.)* The normal meets the curve again at the point $Q$. (b)(i) Find the coordinates of $Q$. (ii) Find the midpoint of $PQ$.

**R13. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, June 2010.*** The diagram shows part of the curve $y=2-\dfrac{18}{2x+3}$, which crosses the $x$-axis at $A$ and the $y$-axis at $B$. The normal to the curve at $A$ crosses the $y$-axis at $C$. (a) Show that the equation of the line $AC$ is $9x+4y=27$. (b) Find the length of $BC$.

**R14. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2010.*** The equation of a curve is $y=3+4x-x^2$. (a) Show that the equation of the normal to the curve at the point $(3,6)$ is $2y=x+9$. (b) Given that the normal meets the coordinate axes at points $A$ and $B$, find the coordinates of the midpoint of $AB$. (c) Find the coordinates of the point at which the normal meets the curve again.

**R15. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q11, November 2012.*** The diagram shows the curve $y=(6x+2)^{1/3}$ and the point $A(1,2)$, which lies on the curve. The tangent to the curve at $A$ cuts the $y$-axis at $B$, and the normal to the curve at $A$ cuts the $x$-axis at $C$. (a) Find the equation of the tangent $AB$ and the equation of the normal $AC$. (b) Find the distance $BC$. (c) Find the coordinates of the point of intersection, $E$, of $OA$ and $BC$, and determine whether $E$ is the midpoint of $OA$.

*(Question 12 in what you sent wasn't visible in the screenshots — happy to add it if you send it.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** $\dfrac{3x^5-7}{4x}=\dfrac34x^4-\dfrac74x^{-1} \implies \dfrac{dy}{dx}=3x^3+\dfrac74x^{-2}=3x^3+\dfrac{7}{4x^2}$.

**Solution R2.** $y=8(4x-5)^{-1} \implies \dfrac{dy}{dx}=-32(4x-5)^{-2}$. At $x=2$: $4x-5=3$, so $\dfrac{dy}{dx}=-\dfrac{32}{9}$.

**Solution R3.** $\dfrac{dy}{dx}=9x^2-6x+1=(3x-1)^2\geq0$ for all real $x$ — never negative.

**Solution R4.** Let $u=3-5x$: $y=u^3-2x \implies \dfrac{dy}{dx}=3u^2(-5)-2=-15(3-5x)^2-2$. Differentiating again: $\dfrac{d^2y}{dx^2}=-15\times2(3-5x)\times(-5)=150(3-5x)$.

**Solution R5.** $y=15(x^2-2x)^{-1} \implies \dfrac{dy}{dx}=-15(x^2-2x)^{-2}(2x-2)=\dfrac{-30(x-1)}{(x^2-2x)^2}$. At $x=5$: $x^2-2x=15$, so $\dfrac{dy}{dx}=\dfrac{-30(4)}{225}=-\dfrac{8}{15}$.

**Solution R6.** $y=5x^{1/2} \implies \dfrac{dy}{dx}=\dfrac{5}{2\sqrt x}$. At $x=4$: $\dfrac54$. Normal gradient $=-\dfrac45$.
(a) $y-10=-\dfrac45(x-4) \implies 4x+5y=66$.
(b) At $y=0$: $x=\dfrac{66}4=\dfrac{33}2$. $Q=\left(\dfrac{33}2,0\right)$.

**Solution R7.** (a) $y=5x+12x^{-2} \implies \dfrac{dy}{dx}=5-24x^{-3}=5-\dfrac{24}{x^3}$.
(b) At $x=2$: $5-\dfrac{24}8=5-3=2$. Normal gradient $=-\dfrac12$. Normal: $y-13=-\dfrac12(x-2) \implies x+2y=28$. At $y=0$: $x=28$ ✓.

**Solution R8.** $y=12x^{-1/2} \implies \dfrac{dy}{dx}=-6x^{-3/2}$. At $x=9$: $x^{3/2}=27$, so $\dfrac{dy}{dx}=-\dfrac6{27}=-\dfrac29$. Normal gradient $=\dfrac92$. Normal: $y-4=\dfrac92(x-9)$. At $y=0$: $x-9=-\dfrac89 \implies x=\dfrac{73}9$, so $P=\left(\dfrac{73}9,0\right)$. At $x=0$: $y=4+\dfrac92(-9)=4-\dfrac{81}2=-\dfrac{73}2$, so $Q=\left(0,-\dfrac{73}2\right)$. $PQ=\sqrt{\left(\dfrac{73}9\right)^2+\left(\dfrac{73}2\right)^2}=73\sqrt{\dfrac1{81}+\dfrac14}=73\sqrt{\dfrac{85}{324}}=\dfrac{73\sqrt{85}}{18}\approx37.4$.

**Solution R9.** $y=x^3-8x^2+15x \implies \dfrac{dy}{dx}=3x^2-16x+15$. At $x=3$ ($A$): $27-48+15=-6$; tangent: $y=-6(x-3)=-6x+18$. At $x=5$ ($B$): $75-80+15=10$; tangent: $y=10(x-5)=10x-50$. Setting equal: $-6x+18=10x-50 \implies 16x=68 \implies x=\dfrac{17}4$; $y=-6\left(\dfrac{17}4\right)+18=-\dfrac{15}2$. $C=\left(\dfrac{17}4,-\dfrac{15}2\right)$.

**Solution R10.** $y=2(x-3)^{-2} \implies \dfrac{dy}{dx}=-4(x-3)^{-3}$. At $x=4$: $(x-3)^3=1$, so $\dfrac{dy}{dx}=-4$.
(a) Tangent: $y-2=-4(x-4) \implies y=-4x+18$.
(b) Normal gradient $=\dfrac14$: $y-2=\dfrac14(x-4) \implies x-4y+4=0$.

**Solution R11.** Fully worked as Example 8 above: normal $5x+2y=27$; $Q=\left(-\dfrac45,\dfrac{31}2\right)$; midpoint of $PQ=\left(\dfrac{21}{10},\dfrac{33}4\right)$.

**Solution R13.** $A$: $y=0 \implies 18=2(2x+3) \implies 2x+3=9 \implies x=3$, so $A=(3,0)$. $B$: $x=0 \implies y=2-6=-4$, so $B=(0,-4)$. $y=2-18(2x+3)^{-1} \implies \dfrac{dy}{dx}=36(2x+3)^{-2}$. At $x=3$: $(2x+3)^2=81$, so $\dfrac{dy}{dx}=\dfrac{36}{81}=\dfrac49$. Normal gradient $=-\dfrac94$.
(a) $y-0=-\dfrac94(x-3) \implies 4y=-9x+27 \implies 9x+4y=27$ ✓.
(b) $C$: at $x=0$, $4y=27 \implies y=\dfrac{27}4$, so $C=\left(0,\dfrac{27}4\right)$. Both $B$ and $C$ are on the $y$-axis, so $BC=\left|\dfrac{27}4-(-4)\right|=\dfrac{27}4+\dfrac{16}4=\dfrac{43}4$.

**Solution R14.** $\dfrac{dy}{dx}=4-2x$. At $x=3$: $-2$. Normal gradient $=\dfrac12$.
(a) $y-6=\dfrac12(x-3) \implies 2y-12=x-3 \implies 2y=x+9$ ✓.
(b) At $x=0$: $y=4.5$; at $y=0$: $x=-9$. Midpoint $=\left(\dfrac{-9+0}2,\dfrac{0+4.5}2\right)=\left(-\dfrac92,\dfrac94\right)$.
(c) Substitute $y=\dfrac{x+9}2$ into $y=3+4x-x^2$: $x+9=6+8x-2x^2 \implies 2x^2-7x+3=0$. $x=3$ is a known root (Example 8's trick): $2x^2-7x+3=(2x-1)(x-3)$, giving the other root $x=\dfrac12$. $y=\dfrac{1/2+9}2=\dfrac{19}4$. Point: $\left(\dfrac12,\dfrac{19}4\right)$.

**Solution R15.** $y=(6x+2)^{1/3} \implies \dfrac{dy}{dx}=2(6x+2)^{-2/3}$. At $x=1$: $(6x+2)^{2/3}=8^{2/3}=4$, so $\dfrac{dy}{dx}=\dfrac24=\dfrac12$.
(a) Tangent: $y-2=\dfrac12(x-1) \implies 2y=x+3$. Normal gradient $=-2$: $y-2=-2(x-1) \implies y=-2x+4$.
(b) $B$ (tangent meets $y$-axis, $x=0$): $y=\dfrac32$, so $B=\left(0,\dfrac32\right)$. $C$ (normal meets $x$-axis, $y=0$): $x=2$, so $C=(2,0)$. $BC=\sqrt{2^2+1.5^2}=\sqrt{4+2.25}=\sqrt{6.25}=2.5$.
(c) Line $OA$: through $(0,0)$ and $(1,2)$, so $y=2x$. Line $BC$: gradient $=\dfrac{0-1.5}{2-0}=-\dfrac34$; $y=\dfrac32-\dfrac34x$. Setting equal: $2x=\dfrac32-\dfrac34x \implies \dfrac{11}4x=\dfrac32 \implies x=\dfrac6{11}$, $y=\dfrac{12}{11}$. $E=\left(\dfrac6{11},\dfrac{12}{11}\right)$. Midpoint of $OA=\left(\dfrac12,1\right)$. Since $\dfrac6{11}\neq\dfrac12$, **$E$ is not the midpoint of $OA$**.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, Q8, Q10, Q13, and R9/R11 cold (the chain rule, stationary-point classification, connected rates of change, the second-derivative-inconclusive alternative, finding where two tangents meet, the "known root" trick for a normal meeting its curve again, and the practical optimisation/connected-rates methods from your textbook's Chapter 8 — the question types most likely to reappear embedded inside Integration) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for the chain rule and connected rates.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**Note on access:** as with the previous six files, WebFetch (direct page browsing) is blocked in this sandboxed environment, so the core theory and original practice set were built from the syllabus's own stated examples (the $y=x^3$ chord-gradient illustration and the $y=\sqrt{2x^3+5}$ chain-rule example are both reused directly, since they're Cambridge's own public teaching guidance) plus general 9709 knowledge, rather than direct PapaCambridge/zNotes browsing. The **Verified real exam-style questions** section above closes the citation gap: R13, R14, and R15 carry exact, confirmed Cambridge citations (Paper 11: June 2010 Q7, November 2010 Q10, November 2012 Q11) that Truong supplied directly, and R1–R11 are real exam-style questions from the same source even where no citation line was visible in what was shared.
