# 1.7 Differentiation

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.7 Differentiation

## Syllabus objectives

By the end of this topic you should be able to:

- understand the gradient of a curve at a point as the **limit of the gradients** of a suitable sequence of chords, and use the notations $f'(x)$, $f''(x)$, $\dfrac{dy}{dx}$, and $\dfrac{d^2y}{dx^2}$ for first and second derivatives (only an **informal** understanding of the idea of a limit is expected; formal use of the general method of differentiation from first principles is **not** required);
- use the derivative of $x^n$ (for any rational $n$), together with constant multiples, sums and differences of functions, and of composite functions using the **chain rule**;
- apply differentiation to gradients, tangents and normals, increasing and decreasing functions, and rates of change (including connected rates of change);
- locate stationary points and determine their nature, and use information about stationary points in sketching graphs (including use of the second derivative — knowledge of points of inflexion is **not** included).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.7.)*

### Syllabus checklist → where it's covered in this file

| Textbook checklist section | Covered in |
|---|---|
| Gradient of a curve | Steps 1–2 |
| The four rules of differentiation | Steps 3–5 |
| Tangents and normals | Step 6 |
| Second derivatives | Step 8 |
| (increasing/decreasing, rates of change — syllabus-named, not in the checklist box) | Steps 7, 9 |
| *Textbook Chapter 8 (a separate chapter from Chapter 7, though Cambridge's syllabus treats all of it as part of 1.7):* | |
| 8.1 Increasing and decreasing functions | Step 7 |
| 8.2 Stationary points | Step 8 |
| 8.3 Practical maximum and minimum problems | Step 11 |
| 8.4 Rates of change | Step 9 |
| 8.5 Practical applications of connected rates of change | Step 12 |

---

## Quick-reference box

*(Rows 1–7 are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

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

**Connection back to [Functions](02-Functions.md) Step 2:** a function that is strictly increasing (or strictly decreasing) across its *entire* domain is automatically **one-one** — it can never repeat an output, since it never turns around. This gives an instant one-one test wherever $\dfrac{dy}{dx}$ doesn't change sign, without needing Functions' horizontal-line-test reasoning from scratch.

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
- **For "show the function is always increasing/decreasing" (strictly),** show the discriminant of $\dfrac{dy}{dx}$ (if it's a quadratic) is **negative**, combined with the correct sign of the leading coefficient. For the weaker "never negative/never positive" claim (allowing $\dfrac{dy}{dx}=0$ at isolated points, as in R3), a discriminant of **zero** — a repeated root, i.e. a perfect square — proves it just as well. Either way, this is a direct [Quadratics](01-Quadratics.md) argument, not a new technique.
- **In rates-of-change questions, write down all three rates/derivatives you have or need before doing any algebra** ($\dfrac{dA}{dt}$, $\dfrac{dA}{dr}$, $\dfrac{dr}{dt}$, say) — this makes it obvious which one the chain rule is solving for.
- **Second derivative $=0$ is not an error — it's information.** It tells you the test is inconclusive, not that you've made a mistake; switch immediately to the sign-check method rather than getting stuck.
- **No product or quotient rule at this level.** If a practical problem gives you a quantity as a product of two expressions in $x$ (like $x(20-2x)^2$), expand it into a single polynomial before differentiating — don't try to apply a product rule you haven't been taught yet.
- **In optimisation problems, always write the constraint down explicitly** before substituting — it's the step that turns a two-variable formula into a one-variable one, and skipping it in your head is where algebra errors creep in.
- **A valid-looking root can still be the wrong answer in context.** Always reject values that don't make physical sense (negative lengths, a cut-out square bigger than the sheet it's cut from) even if they satisfy $\dfrac{dQ}{dx}=0$ perfectly.
- **Check whether the question actually requires the max/min verification.** Some exam papers explicitly say *"there is no need to verify..."* — when they do, skip Step 11's step 5 and save the time; when they don't say this, always verify.
- **When a diagram divides land or material into several identical compartments** (e.g. a grid of sheep pens), the fencing needed is **not** the shape's perimeter — count **every internal dividing fence-line separately** too: total fencing $=$ (number of horizontal fence-lines)$\times$(their length) $+$ (number of vertical fence-lines)$\times$(their length), which is more than just the outer boundary.
- **A connected-rates-of-change question can also require you to build the formula first**, exactly like Step 11's method (define a variable, then express the changing quantity in terms of it from the diagram), **before** applying the chain rule for rates (Step 9/12). The two skills combine rather than replace each other.
- **When an optimisation question asks you to interpret the stationary result geometrically** (e.g. "show there are no straight sections in the track"), substitute the stationary value back into the **original** variable the question is actually asking about, not just the one you differentiated with respect to.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ directly** without first rewriting as $x^{1/2}$ or $x^{-2}$.
- **Forgetting the "inner derivative" in the chain rule** — differentiating only the outer function and forgetting to multiply by $\dfrac{du}{dx}$ (e.g. giving $\dfrac{d}{dx}(2x+3)^4=4(2x+3)^3$ instead of $8(2x+3)^3$).
- **Using the curve's gradient as the normal's gradient**, or vice versa — always apply the negative-reciprocal step for the normal.
- **Misreading the second-derivative sign convention** — mixing up which sign means maximum and which means minimum.
- **Stopping at "$\dfrac{d^2y}{dx^2}=0$, so no conclusion" as a final answer** instead of following up with the sign-check alternative.
- **Muddling which rate is given and which is required** in connected-rates-of-change questions, leading to inverting the chain-rule multiplication.
- **Trying to differentiate a product like $x(20-2x)^2$ directly** using an ad-hoc rule instead of expanding it into a polynomial first — this level's toolkit doesn't include the product rule.
- **Accepting a mathematically valid root that's physically impossible** in a practical optimisation problem (e.g. a negative length, or a cut that removes more material than exists) without checking it against the problem's context.
- **Missing an internal fence-line or a shared edge** when constructing the perimeter/area equation for a multi-compartment or composite diagram (sheep pens, L-shapes), giving a constraint equation that looks plausible but doesn't match the real geometry.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Negative powers: subtract 1 from the power.** The derivative of $x^{-2}$ is $-2x^{-3}$, not $-2x^{-1}$. Revision guides based on the examiner reports list this sign-and-power slip among the most frequent errors.
- **"Show there are no stationary points" needs an explanation.** Most candidates differentiated correctly but did not explain enough. Set $\dfrac{dy}{dx}=0$ and show that it has no real solution (for example, a negative discriminant, or a square equal to a negative number), then say so in words.
- **Rates of change: a decreasing quantity has a negative rate.** In one question most candidates applied the chain rule but ignored that the $x$-coordinate was decreasing. If a quantity is decreasing, its rate $\dfrac{dx}{dt}$ is negative.
- **Recognise a composite function.** Candidates who did not notice that an expression was composite missed the factor from the inner derivative (for example the $2$ in $\frac{d}{dx}(2x+1)^5$).

**Sources:** [Examiner report, June 2019](https://mes.govmu.org/mes/2020/pdf/9709_s19_er.pdf) · [Examiner report, Nov 2016](https://bestexamhelp.com/exam/cambridge-international-a-level/mathematics-9709/2016/9709_w16_er.pdf) · [ExamPilot: 9709 Differentiation](https://exampilot.io/cambridge/9709/pure-1/differentiation)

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

An end-of-chapter review set for textbook Chapter 7, taken from the textbook. Three questions carry exact Cambridge past-paper citations. Tangents and normals dominate this set; R11 and R14(c) reuse the "known root" trick from Example 8, while the rest are single tangent/normal-plus-intercept questions.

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

*(The review set's question 12 is not included.)*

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

## Verified real exam-style questions — Chapter 8 (practical maximum/minimum & connected rates of change)

The end-of-chapter review set for textbook Chapter 8: twelve questions, eight carrying exact Cambridge past-paper citations. This set leans heavily on **connected rates of change** and **optimisation from a busy diagram**, and exposed the exam-craft points now folded into the Tips and Common mistakes sections above (reading whether verification is required, counting every internal fence-line in a multi-compartment diagram, building a formula from a diagram before differentiating for a rate, and interpreting a stationary result back in the original variable).

**S1.** The volume of a spherical balloon is increasing at a constant rate of $40\text{ cm}^3$ per second. Find the rate of increase of the radius of the balloon when the radius is $15$ cm. *(Volume of a sphere, radius $r$: $V=\dfrac43\pi r^3$.)*

**S2. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q3, November 2012.*** An oil pipeline under the sea is leaking oil, and a circular patch of oil has formed on the surface of the sea. At midday the radius of the patch of oil is $50$ m and is increasing at a rate of $3$ metres per hour. Find the rate at which the area of the oil patch is increasing at midday.

**S3.** A curve has equation $y=27x-\dfrac{4}{(x+2)^2}$. Show that the curve has a stationary point at $x=-\dfrac83$, and determine its nature.

**S4. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q4, June 2012.*** A watermelon is assumed to be spherical in shape while it is growing. Its mass, $M$ kg, and radius, $r$ cm, are related by the formula $M=kr^3$, where $k$ is a constant. It is also assumed that the radius is increasing at a constant rate of $0.1$ centimetres per day. On a particular day the radius is $10$ cm and the mass is $3.2$ kg. Find the value of $k$, and the rate at which the mass is increasing on this day.

**S5. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q2, June 2015.*** The diagram shows the curve $y=2x^2$ and the points $X(-2,0)$ and $P(p,0)$. The point $Q$ lies on the curve, and $PQ$ is parallel to the $y$-axis.
(a) Express the area, $A$, of triangle $XPQ$ in terms of $p$.
(b) The point $P$ moves along the $x$-axis at a constant rate of $0.02$ units per second, and $Q$ moves along the curve so that $PQ$ remains parallel to the $y$-axis. Find the rate at which $A$ is increasing when $p=2$.

**S6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2016.*** A farmer divides a rectangular piece of land into $8$ equal-sized rectangular sheep pens, each fully enclosed by metal fencing, with each pen measuring $x$ m by $y$ m. The farmer uses $480$ m of fencing.
(a) Show that the total area of land used for the pens, $A\text{ m}^2$, is given by $A=384x-9.6x^2$.
(b) Given that $x$ and $y$ can vary, find the dimensions of each sheep pen for which the value of $A$ is a maximum. *(There is no need to verify that this value of $A$ is a maximum.)*

**S7.** The variables $x$, $y$ and $z$ can take only positive values and are such that $z=3x+2y$ and $xy=600$.
(a) Show that $z=3x+\dfrac{1200}x$.
*(Only the part shown here is included.)*

**S8. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, November 2011.*** The diagram shows the dimensions, in metres, of an L-shaped garden. The perimeter of the garden is $48$ m.
(a) Find an expression for $y$ in terms of $x$.
(b) Given that the area of the garden is $A\text{ m}^2$, show that $A=48x-8x^2$.
(c) Given that $x$ can vary, find the maximum area of the garden, showing that this is a maximum value rather than a minimum value.

**S9. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, November 2015.*** A curve has equation $y=\dfrac8x+2x$.
(a) Find $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$.
(b) Find the coordinates of the stationary points and state, with a reason, the nature of each stationary point.

**S10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2010.*** The diagram shows a metal plate consisting of a rectangle with sides $x$ cm and $y$ cm and a quarter-circle of radius $x$ cm. The perimeter of the plate is $60$ cm.
(a) Express $y$ in terms of $x$.
(b) Show that the area of the plate, $A\text{ cm}^2$, is given by $A=30x-x^2$.
(c) Given that $x$ can vary, find the value of $x$ at which $A$ is stationary.
(d) Find this stationary value of $A$, and determine whether it is a maximum or a minimum value.

**S11.** A curve has equation $y=x^3+x^2-5x+7$.
(a) Find the set of values of $x$ for which the gradient of the curve is less than $3$.
(b) Find the coordinates of the two stationary points on the curve and determine the nature of each stationary point.

**S12. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2013.*** The inside lane of a school running track consists of two straight sections, each of length $x$ metres, and two semicircular sections, each of radius $r$ metres, with the straight sections perpendicular to the diameters of the semicircular sections. The perimeter of the inside lane is $400$ metres.
(a) Show that the area, $A\text{ m}^2$, of the region enclosed by the inside lane is given by $A=400r-\pi r^2$.
(b) Given that $x$ and $r$ can vary, show that, when $A$ has a stationary value, there are no straight sections in the track. Determine whether this stationary value is a maximum or a minimum.

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution S1.** $V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$. $\dfrac{dV}{dt}=40=4\pi r^2\dfrac{dr}{dt}$. At $r=15$: $4\pi(225)=900\pi$, so $\dfrac{dr}{dt}=\dfrac{40}{900\pi}=\dfrac2{45\pi}\approx0.0141$ cm/s.

**Solution S2.** $A=\pi r^2\implies\dfrac{dA}{dr}=2\pi r$. $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}=2\pi r\times3=6\pi r$. At $r=50$: $6\pi(50)=300\pi\approx942$ m²/hour.

**Solution S3.** $y=27x-4(x+2)^{-2}\implies\dfrac{dy}{dx}=27+8(x+2)^{-3}$. Setting $=0$: $(x+2)^3=-\dfrac8{27}\implies x+2=-\dfrac23\implies x=-\dfrac83$ ✓. $\dfrac{d^2y}{dx^2}=-24(x+2)^{-4}$. At $x=-\dfrac83$: $x+2=-\dfrac23$, so $(x+2)^4=\dfrac{16}{81}$, giving $\dfrac{d^2y}{dx^2}=-\dfrac{24\times81}{16}=-121.5<0\implies$ **maximum**.

**Solution S4.** $3.2=k(10)^3=1000k\implies k=0.0032$. $\dfrac{dM}{dr}=3kr^2=0.0096r^2$. At $r=10$: $0.0096(100)=0.96$. $\dfrac{dM}{dt}=\dfrac{dM}{dr}\times\dfrac{dr}{dt}=0.96\times0.1=0.096$ kg/day.

**Solution S5.** (a) $Q=(p,2p^2)$ — same $x$-coordinate as $P$, since $PQ$ is parallel to the $y$-axis and $Q$ is on the curve. Base $XP=p-(-2)=p+2$; height $=2p^2$. $A=\frac12(p+2)(2p^2)=p^2(p+2)=p^3+2p^2$.
(b) $\dfrac{dA}{dp}=3p^2+4p$. At $p=2$: $12+8=20$. $\dfrac{dA}{dt}=\dfrac{dA}{dp}\times\dfrac{dp}{dt}=20\times0.02=0.4$ units²/s.

**Solution S6.** (a) The land is $4$ pens wide by $2$ pens tall, so the fencing consists of $3$ horizontal lines each of length $4x$ and $5$ vertical lines each of length $2y$: $12x+10y=480\implies y=48-1.2x$. $A=8xy=8x(48-1.2x)=384x-9.6x^2$ ✓.
(b) $\dfrac{dA}{dx}=384-19.2x=0\implies x=20$. $y=48-1.2(20)=24$. Each pen is **$20$ m by $24$ m**.

**Solution S7.** $y=\dfrac{600}x$ (from $xy=600$). $z=3x+2y=3x+2\left(\dfrac{600}x\right)=3x+\dfrac{1200}x$ ✓.

**Solution S8.** (a) The garden decomposes into a base rectangle ($4x$ wide, $y$ tall) with a narrower tower ($x$ wide, $2y$ tall) sitting flush on its right end, leaving an exposed step of width $3x$ along the top of the base. Working round the boundary gives six sides — $4x$ (bottom), $3y$ (the full right edge: base $y$ + tower $2y$, drawn as one straight line), $x$ (top of tower), $2y$ (down the step), $3x$ (top of base), $y$ (left edge) — so the perimeter is $8x+6y=48\implies y=8-\dfrac43x$.
(b) The area is base $+$ tower: $A=4xy+x(2y)=6xy=6x\left(8-\dfrac43x\right)=48x-8x^2$ ✓.
(c) $\dfrac{dA}{dx}=48-16x=0\implies x=3$. $\dfrac{d^2A}{dx^2}=-16<0\implies$ **maximum**. $A=48(3)-8(9)=144-72=\mathbf{72\text{ m}^2}$.

**Solution S9.** (a) $y=8x^{-1}+2x\implies\dfrac{dy}{dx}=-8x^{-2}+2=2-\dfrac8{x^2}$; $\dfrac{d^2y}{dx^2}=16x^{-3}=\dfrac{16}{x^3}$.
(b) Set $\dfrac{dy}{dx}=0$: $x^2=4\implies x=\pm2$. At $x=2$: $y=4+4=8$; $\dfrac{d^2y}{dx^2}=\dfrac{16}8=2>0\implies$ **minimum** at $(2,8)$. At $x=-2$: $y=-4-4=-8$; $\dfrac{d^2y}{dx^2}=\dfrac{16}{-8}=-2<0\implies$ **maximum** at $(-2,-8)$.

**Solution S10.** (a) Perimeter $=x+y+\dfrac{\pi x}2+(x+y)=60$ (left side $x$, top $y$, the quarter-circle arc $\dfrac{\pi x}2$, then the bottom $x+y$ back to the start) $\implies2x+2y+\dfrac{\pi x}2=60\implies y=30-x-\dfrac{\pi x}4$.
(b) $A=xy+\dfrac14\pi x^2=x\left(30-x-\dfrac{\pi x}4\right)+\dfrac{\pi x^2}4=30x-x^2-\dfrac{\pi x^2}4+\dfrac{\pi x^2}4=30x-x^2$ ✓ (the $\pi$ terms cancel).
(c) $\dfrac{dA}{dx}=30-2x=0\implies x=15$.
(d) $A=30(15)-15^2=450-225=225\text{ cm}^2$. $\dfrac{d^2A}{dx^2}=-2<0\implies$ **maximum**.

**Solution S11.** (a) $\dfrac{dy}{dx}=3x^2+2x-5$. Gradient $<3$: $3x^2+2x-8<0\implies(3x-4)(x+2)<0$. The parabola opens upward, so this holds strictly **between** the roots: $-2<x<\dfrac43$.
(b) $\dfrac{dy}{dx}=0\implies3x^2+2x-5=0\implies(3x+5)(x-1)=0\implies x=1$ or $x=-\dfrac53$. At $x=1$: $y=1+1-5+7=4$; $\dfrac{d^2y}{dx^2}=6x+2=8>0\implies$ **minimum** at $(1,4)$. At $x=-\dfrac53$: $y=-\dfrac{125}{27}+\dfrac{25}9+\dfrac{25}3+7=\dfrac{364}{27}$; $\dfrac{d^2y}{dx^2}=6\left(-\dfrac53\right)+2=-8<0\implies$ **maximum** at $\left(-\dfrac53,\dfrac{364}{27}\right)$.

**Solution S12.** (a) Perimeter: $2x+2\pi r=400\implies x=200-\pi r$. Area $=2rx+\pi r^2=2r(200-\pi r)+\pi r^2=400r-2\pi r^2+\pi r^2=400r-\pi r^2$ ✓.
(b) $\dfrac{dA}{dr}=400-2\pi r=0\implies r=\dfrac{200}\pi$. Then $x=200-\pi\left(\dfrac{200}\pi\right)=200-200=0$ — **no straight sections**, as required. $\dfrac{d^2A}{dr^2}=-2\pi<0\implies$ this stationary value is a **maximum** (worth $\dfrac{40000}\pi\approx12732\text{ m}^2$).

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, Q8, Q10, Q13, R9/R11, and S3, S6, S8, S10, S12 cold (the chain rule, stationary-point classification, connected rates of change, the second-derivative-inconclusive alternative, finding where two tangents meet, the "known root" trick for a normal meeting its curve again, and — from Chapter 8 — deriving a constraint/area formula from a busy diagram, optimisation with an explicit verification step, and interpreting a stationary result back in the original variable) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for the chain rule and connected rates.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory and the original practice set are built on the syllabus's own stated examples (the $y=x^3$ chord-gradient illustration and the $y=\sqrt{2x^3+5}$ chain-rule example are Cambridge's own public teaching guidance) and the official Cambridge syllabus. In the verified sets, R13, R14 and R15 (Chapter 7 set) carry exact Cambridge citations (Paper 11: June 2010 Q7, November 2010 Q10, November 2012 Q11), and S2, S4, S5, S6, S8, S9, S10 and S12 (Chapter 8 set) carry eight more (Paper 11: November 2012 Q3, June 2012 Q4, June 2015 Q2, June 2016 Q5, November 2011 Q7, November 2015 Q5, November 2010 Q8, November 2013 Q8). The remaining R- and S-questions come from the same end-of-chapter review sets, which did not print a citation for them.
