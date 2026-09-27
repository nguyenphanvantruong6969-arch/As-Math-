# 1.1 Quadratics

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.1 Quadratics

## Syllabus objectives

By the end of this topic you should be able to:

- carry out the process of **completing the square** for a quadratic polynomial $ax^2+bx+c$, and use this form to sketch the curve or find its greatest/least value;
- find the **discriminant** of a quadratic polynomial and use it to determine the number and nature of the roots (and, more generally, whether two graphs meet);
- solve **quadratic equations**, and **quadratic inequalities**, in one unknown;
- solve by substitution a pair of **simultaneous equations** where one equation is linear and the other quadratic;
- recognise and solve, by substitution, equations that are **quadratic in some function of $x$** (a "disguised" quadratic).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.1.)*

### Syllabus checklist → where it's covered in this file

| Cambridge subtopic | Covered in |
|---|---|
| Solving a quadratic by factorisation | Step 1 |
| Completing the square | Step 2 |
| The quadratic formula | Step 3 |
| Maximum and minimum values of a quadratic function | Step 2 (vertex from the completed square) |
| The discriminant / number of roots of a quadratic equation | Step 4 |
| Sketching the graph | Step 5 |
| Solving quadratic inequalities | Step 6 |
| Simultaneous equations (one linear, one quadratic) | Step 7 |
| Solving more complex ("hidden") quadratic equations | Step 8 |
| Intersection of a line and a quadratic curve | Step 9 |

Every item on Cambridge's own grid is covered below.

---

## Quick-reference box

*(Rows 1–5 plus the table are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| Task | Rule |
|---|---|
| Quadratic equations can be solved by | factorisation; completing the square; using the quadratic formula $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ |
| Simultaneous equations, one linear and one quadratic | rearrange the linear equation to make either $x$ or $y$ the subject; substitute this for $x$ or $y$ in the quadratic equation, then solve |
| Maximum/minimum points and lines of symmetry, for $f(x)=ax^2+bx+c$ written as $f(x)=a(x-h)^2+k$ | the line of symmetry is $x=h=-\dfrac{b}{2a}$; if $a>0$, minimum point at $(h,k)$; if $a<0$, maximum point at $(h,k)$ |
| Quadratic equation $ax^2+bx+c=0$ and corresponding curve $y=ax^2+bx+c$ | discriminant $=b^2-4ac$; the condition for real roots is $b^2-4ac\geq0$ |
| Intersection of a line and a general quadratic curve | if a line and the curve intersect at **one** point, the line is a tangent there; solving simultaneously gives an equation $ax^2+bx+c=0$, and $b^2-4ac$ gives information about the intersection |

| $b^2-4ac$ | Nature of roots | Line and parabola |
|---|---|---|
| $>0$ | two distinct real roots | two distinct points of intersection |
| $=0$ | two equal real roots | one point of intersection (line is a tangent) |
| $<0$ | no real roots | no points of intersection |

**Beyond the textbook's own checklist**, two more rows worth having open:

| Task | Formula / rule |
|---|---|
| Completed square, general form | $ax^2+bx+c = a\left(x+\dfrac{b}{2a}\right)^2 + \left(c-\dfrac{b^2}{4a}\right)$ — this is how you *reach* the $(h,k)$ vertex above |
| Inequality, $a>0$ (u-shape), **assuming $\Delta>0$ so real roots exist** | $f(x)>0$ or $\geq 0$ → **outside** the roots; $f(x)<0$ or $\leq 0$ → **between** the roots (see Step 6 for what to do when $\Delta\leq0$ instead) |

Keep this box open while you work through examples below — every method on this page reduces to one of these rows.

---

## Why this matters

Quadratics rarely appear only as "solve this equation" questions. They are the **engine** hidden inside most other Pure 1 topics: a line-meets-circle question in coordinate geometry becomes a quadratic; a trig equation like $2\sin^2x+\sin x-1=0$ *is* a quadratic wearing a disguise; finding a stationary point in differentiation often ends in solving a quadratic. Getting completing-the-square and the discriminant genuinely automatic pays off across the whole syllabus, not just in the 5–8 marks directly labelled "quadratics" on Paper 1.

**Connections to other topics:**
- **Coordinate geometry** — deciding if a line intersects, is tangent to, or misses a circle/curve uses exactly the discriminant workflow below.
- **Trigonometry** — equations quadratic in $\sin x$, $\cos x$, or $\tan x$ are solved with the "hidden quadratic" method (Step 8).
- **Differentiation** — turning points of cubics and the second-derivative test frequently require you to solve a quadratic you get from $f'(x)=0$.

---

## Concept breakdown — smallest step first

**The big picture before the steps.** Every quadratic can be written in three different forms. They are the same expression, but each one shows you a different fact at a glance, and most of this topic is about moving between them:

| Form | Example | What it shows instantly |
|---|---|---|
| Expanded, $ax^2+bx+c$ | $x^2-2x-3$ | where the curve crosses the $y$-axis: $(0,\ c)=(0,\ -3)$ |
| Factorised, $a(x-p)(x-q)$ | $(x+1)(x-3)$ | the roots, where the curve crosses the $x$-axis: $x=-1$ and $x=3$ |
| Completed square, $a(x-h)^2+k$ | $(x-1)^2-4$ | the vertex (turning point) $(h,\ k)=(1,\ -4)$ and the least or greatest value |

Steps 1–3 are three ways of finding the roots. Step 2 also gives the vertex. Step 4 tells you how many roots exist before you look for them. Steps 5–9 use those facts to sketch graphs and to solve inequalities, simultaneous equations, disguised quadratics and line-meets-curve questions.

### Step 0 — What a quadratic actually is

**In plain words:** a quadratic is any expression whose highest power of $x$ is $x^2$. Its graph is always a symmetric curve with exactly one turning point.

An expression $ax^2+bx+c$ ($a\neq 0$) is quadratic because the highest power of $x$ is 2. Set equal to zero, $ax^2+bx+c=0$ is a **quadratic equation** — at most two values of $x$ satisfy it. Graphed, $y=ax^2+bx+c$ is a **parabola**: u-shaped if $a>0$, n-shaped (dome) if $a<0$.

### Step 1 — Factorising (when it's "nice")

**In plain words:** factorising undoes expanding. If two brackets multiply to give zero, one of the brackets must itself be zero, so each bracket gives you one root.

Find two numbers that multiply to $ac$ and add to $b$. Example: $x^2+5x+6=0 \Rightarrow (x+2)(x+3)=0 \Rightarrow x=-2 \text{ or } x=-3$.

**Mini example ($a\neq1$):** solve $2x^2+7x+3=0$. Here $ac=6$, and the two numbers that multiply to $6$ and add to $7$ are $6$ and $1$. Split the middle term with them and group:
$$2x^2+6x+x+3=2x(x+3)+1(x+3)=(2x+1)(x+3)$$
so $x=-\dfrac12$ or $x=-3$.

*Limitation:* most exam quadratics don't factorise over the integers — don't waste 30 seconds hunting for factors that aren't there. If the numbers aren't "nice" after a quick mental check, move straight to completing the square or the formula.

### Step 2 — Completing the square (the single most useful skill in this topic)

**In plain words:** you rewrite the expression so that $x$ appears only once, inside a squared bracket. A square can never be negative, so the smallest the bracket can ever be is $0$. That is exactly how the least (or greatest) value of the quadratic shows itself.

**Goal:** rewrite $ax^2+bx+c$ as $a(x+p)^2+q$.

Work it out for $a=1$ first, since that's the version you'll do fastest under exam pressure:
$$x^2+bx+c = \left(x+\frac{b}{2}\right)^2 - \frac{b^2}{4} + c$$

**The rule in words:** halve the coefficient of $x$, put it inside the bracket with $x$, square the bracket, then subtract the square of what you added (because you weren't supposed to add anything) and tidy up with $c$.

When $a\neq 1$, factor $a$ out of the $x^2$ and $x$ terms first:
$$ax^2+bx+c = a\left(x^2+\frac{b}{a}x\right)+c = a\left(x+\frac{b}{2a}\right)^2 - \frac{b^2}{4a}+c$$

This immediately tells you the **vertex** of $y=ax^2+bx+c$: it's $\left(-\dfrac{b}{2a},\ c-\dfrac{b^2}{4a}\right)$ — a minimum if $a>0$, a maximum if $a<0$. No calculus needed.

**Mini example ($a\neq1$):** $2x^2-12x+7=2(x^2-6x)+7=2\left[(x-3)^2-9\right]+7=2(x-3)^2-11$. The bracket is $0$ when $x=3$, so the minimum point is $(3,\ -11)$. Notice that the $-9$ inside the square bracket gets multiplied by the $2$ outside it; forgetting to do this is the most common slip.

### Step 3 — The quadratic formula

Completing the square on the *general* equation $ax^2+bx+c=0$ and solving for $x$ gives:
$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$
This is completing the square done once, in general, so you never have to redo it for a specific equation you just want to *solve* (as opposed to one you need in vertex form).

**In plain words:** the formula always works, even when factorising fails. Read it as "negative $b$, plus or minus the square root of the discriminant, all over $2a$".

**Mini example:** $x^2-4x+1=0$ has $a=1,\ b=-4,\ c=1$, so $x=\dfrac{4\pm\sqrt{16-4}}{2}=\dfrac{4\pm\sqrt{12}}{2}=2\pm\sqrt3$.

**Sum and product of the roots (a useful by-product).** Adding the two roots from the formula makes the $\pm\sqrt{\ }$ parts cancel, and multiplying them gives a similarly clean result. For $ax^2+bx+c=0$ with roots $x_1$ and $x_2$:
$$x_1+x_2=-\frac{b}{a} \qquad x_1x_2=\frac{c}{a}$$
For example, the roots of $x^2+12x+5=0$ add up to $-12$ and multiply to $5$, without your ever finding them. Example 8 uses this to find a midpoint quickly.

### Step 4 — The discriminant, $\Delta = b^2-4ac$

**In plain words:** the discriminant is the part under the square root in the formula. If it is positive there are two answers, if it is zero there is one, and if it is negative there are none, because a negative number has no real square root.

This is just the bit under the square root in the formula. Its **sign**, not its exact value, tells you the whole story of the roots, because you can never take the square root of a negative number (in the reals) and $\pm 0$ collapses to one value:

| $\Delta$ | Roots | Graph of $y=ax^2+bx+c$ |
|---|---|---|
| $>0$ | 2 distinct real roots | crosses the $x$-axis twice |
| $=0$ | 1 repeated real root | touches the $x$-axis once (vertex sits on it) |
| $<0$ | no real roots | never touches the $x$-axis |

> **Vocabulary Cambridge explicitly expects you to know:** when $\Delta=0$, the two solutions from the formula collapse onto the same value because $\pm\sqrt{0}=0$. This single value is called a **repeated root** (also "equal root"). Examiners may ask you to *state* that the equation has a repeated root, not just compute it — don't skip naming it.

**Mini example:** for $x^2+4x+4=0$, $\Delta=4^2-4(1)(4)=0$, so there is one repeated root. Indeed $x^2+4x+4=(x+2)^2$, and the root is $x=-2$.

The discriminant generalises beautifully: "does line $y=mx+c$ meet curve $y=f(x)$?" is answered by substituting the line into the curve, forming a quadratic, and reading its discriminant — you are literally asking "does this quadratic have real solutions?"

### Step 5 — Sketching the graph

**In plain words:** a sketch needs the shape, where the curve crosses each axis, and where it turns. It does not need to be drawn to scale.

You need, at most, four pieces of information, most of which you already have from Steps 2–4:
1. **Shape** — u-shaped ($a>0$) or n-shaped ($a<0$).
2. **$y$-intercept** — set $x=0$, giving $y=c$.
3. **$x$-intercept(s)** (if $\Delta \geq 0$) — from factorising or the formula.
4. **Vertex** — from the completed square, Step 2.

**Mini example:** $y=x^2-2x-3$ is u-shaped ($a=1>0$). It crosses the $y$-axis at $(0,-3)$ and the $x$-axis at $x=-1$ and $x=3$ (from $(x+1)(x-3)=0$), and its vertex is $(1,-4)$ (from $(x-1)^2-4$). Plot those four points and join them with a smooth, symmetric U.

### Step 6 — Quadratic inequalities

**In plain words:** solving $f(x)>0$ means asking "for which values of $x$ is the graph above the $x$-axis?", and solving $f(x)<0$ means asking "for which values is it below?". The sketch answers both.

The safest, always-correct method: **sketch first, read the picture.**
1. Move everything to one side so you have (expression) $>,<,\geq,$ or $\leq\ 0$.
2. Solve (expression) $=0$ to get the **critical values** (the roots).
3. Sketch the parabola using the shape (sign of $a$) and the two roots.
4. Read off the $x$-values where the sketch is **above** the axis (for $>0/\geq 0$) or **below** the axis (for $<0/\leq 0$).

**Shortcut for the very common case $a>0$:** the parabola is a u-shape, so it's below the axis *between* its roots and above the axis *outside* them:
- $(x-p)(x-q) > 0$ with $p<q$ → $x<p$ **or** $x>q$ (outside)
- $(x-p)(x-q) < 0$ with $p<q$ → $p<x<q$ (between)

Use $\leq/\geq$ (include the endpoints) whenever the original inequality was non-strict.

**Mini example:** using the sketch of $y=x^2-2x-3$ from Step 5, the curve is below the axis between its roots, so $x^2-2x-3<0$ exactly when $-1<x<3$.

**If the discriminant of (expression)$=0$ is $\leq0$, there are no two real critical values to sketch between** — the whole parabola lies on one side of the $x$-axis (just touching it once, at the vertex, if $\Delta=0$). In that case the inequality is either true for **every** real $x$ or true for **none**: check with a single test value (e.g. $x=0$), or read the sign directly from $a$ and the vertex.

### Step 7 — Simultaneous equations: one linear, one quadratic

**In plain words:** use the straight line to replace one letter, so that you are left with an ordinary quadratic in a single letter.

You **cannot** use elimination once one equation stops being linear, so always **substitute**:
1. Rearrange the *linear* equation to make one variable the subject.
2. Substitute that expression into the quadratic equation.
3. Expand and solve — this step always produces a quadratic in one variable, so every method above (factorise / formula / discriminant) applies here too.
4. Substitute each solution back into the **linear** equation (it's easier) to get the matching value of the other variable.
5. There are normally **two** $(x,y)$ solution pairs — don't stop after finding one.

**Mini example:** solve $y=x+1$ and $y=x^2-1$. Substituting gives $x^2-1=x+1$, so $x^2-x-2=0$, so $(x-2)(x+1)=0$. Then $x=2$ gives $y=3$, and $x=-1$ gives $y=0$. The solutions are $(2,3)$ and $(-1,0)$.

### Step 8 — "Hidden" quadratics (quadratic in a function of $x$)

**In plain words:** if the same expression appears once squared and once on its own, call it $u$. The equation then becomes an ordinary quadratic in $u$.

**Mini example:** $x^4-5x^2+4=0$. Let $u=x^2$, so $u^2-5u+4=0$, so $(u-1)(u-4)=0$ and $u=1$ or $u=4$. Converting back, $x^2=1$ or $x^2=4$, which gives four roots: $x=\pm1,\ \pm2$.

An equation is a disguised quadratic whenever it has the shape $A\cdot u^2 + B\cdot u + C = 0$ for some repeated expression $u$. These three rows are **Cambridge's own syllabus examples** for this exact objective — if you're comfortable with all three, you're covered:

| Equation looks like | Substitute | Becomes |
|---|---|---|
| $x^4-5x^2+4=0$ | $u=x^2$ | $u^2-5u+4=0$ |
| $6x+\sqrt{x}-1=0$ | $u=\sqrt{x}$ (so $x=u^2$) | $6u^2+u-1=0$ |
| $\tan^2x=1+\tan x$ | $u=\tan x$ | $u^2-u-1=0$ |

Two more disguises that show up regularly beyond the syllabus's own examples:

| Equation looks like | Substitute | Becomes |
|---|---|---|
| $2^{2x}-3(2^x)+2=0$ | $u=2^x$ | $u^2-3u+2=0$ |
| $2\sin^2x+\sin x-1=0$ | $u=\sin x$ | $2u^2+u-1=0$ |

**Critical final step, worth real marks:** after solving for $u$, you must **check every root of $u$ is actually achievable** before converting back to $x$. If $u=\sqrt{x}$ or $u=2^x$, reject any negative solution for $u$ (square roots and positive-base powers can never be negative); if $u=x^2$, reject any negative solution for $u$; if $u=\sin x$, reject any solution outside $[-1,1]$. $u=\tan x$ has no such restriction — tan can be any real number — so both roots of $u$ are always worth converting back.

### Step 9 — Line meets curve (the discriminant's most common disguise)

**In plain words:** at a meeting point, both equations are true at the same time. Substituting one into the other gives a quadratic, and the number of roots of that quadratic is the number of meeting points.

Given line $y=mx+c$ and curve $y=f(x)$:
1. Substitute the line's $y$ into the curve's equation (or vice versa).
2. Rearrange into the standard form $Ax^2+Bx+C=0$.
3. Compute $\Delta = B^2-4AC$.
4. $\Delta>0$: two intersection points. $\Delta=0$: the line is a **tangent**. $\Delta<0$: the line **does not meet** the curve.

This is exactly the same logic as Step 4 — you're just building the quadratic yourself first.

**Mini example:** for which $k$ is the line $y=2x+k$ a tangent to $y=x^2$? Substituting gives $x^2=2x+k$, so $x^2-2x-k=0$. For a tangent, $\Delta=0$: $(-2)^2-4(1)(-k)=4+4k=0$, so $k=-1$. The line touches the curve where $x^2-2x+1=0$, that is at $x=1$, the point $(1,1)$.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Quadratic problem in front of you] --> B{What is the question asking for?}
    B -->|"Solve = 0"| C{Does it factorise quickly?}
    C -->|Yes| D[Factorise, set each bracket to 0]
    C -->|"No / not obvious in a few seconds"| E[Use the quadratic formula]
    B -->|"Minimum/maximum value, or the vertex"| F[Complete the square]
    B -->|"Nature of roots, or a condition on an unknown constant"| G["Use the discriminant, b² − 4ac"]
    B -->|"Solve an inequality (>, <, ≥, ≤)"| H[Find the roots, sketch the parabola, read off the region]
    B -->|"Does a line meet / touch / miss a curve?"| I[Substitute line into curve, form a quadratic, apply the discriminant]
    B -->|"Looks quadratic but not directly in x (x⁴, √x, tan x, sin x, 2^x ...)"| J["Substitute u = repeating expression, solve for u, check u is achievable, convert back to x"]
```

**B — Line vs. curve intersection**

```mermaid
flowchart TD
    A["Line: y = mx + c    Curve: y = ax² + bx + k"] --> B[Substitute the line's y into the curve's equation]
    B --> C["Rearrange into standard form: Ax² + Bx + C = 0"]
    C --> D["Compute the discriminant: Δ = B² − 4AC"]
    D --> E{Sign of Δ}
    E -->|"Δ > 0"| F[Two intersection points]
    E -->|"Δ = 0"| G["Line is a tangent — exactly one point"]
    E -->|"Δ < 0"| H[Line does not meet the curve]
```

**C — Quadratic inequalities, the always-correct route**

```mermaid
flowchart TD
    A["Inequality, e.g. x² − 5x + 6 > 0"] --> B["Move everything to one side: (expression) >,<,≥,≤ 0"]
    B --> C["Solve (expression) = 0 to find the critical values"]
    C --> D["Sketch the parabola: shape from the sign of a, roots marked on the x-axis"]
    D --> E{Original inequality direction}
    E -->|"> 0 or ≥ 0 (curve above the axis)"| F[Read off the x-region(s) where the sketch sits above the axis]
    E -->|"< 0 or ≤ 0 (curve below the axis)"| G[Read off the x-region where the sketch sits below the axis]
    F --> H["Write the final answer as an inequality, using ≤/≥ if the boundary is included"]
    G --> H
```

---

## Worked examples

### Example 1 — Completing the square to find a range

*Find the range of values taken by $f(x)=x^2+6x-10$ for all real $x$.*

**Workflow:** Step 2 (complete the square) → read off the vertex → state the range.

$$x^2+6x-10 = (x+3)^2 - 9 - 10 = (x+3)^2-19$$

Since $(x+3)^2 \geq 0$ for all real $x$, the least value of $f(x)$ is $-19$, occurring at $x=-3$. So $f(x) \geq -19$.

*(Style note: this mirrors the structure of 9709/13/M/J/24, which asked exactly this kind of "find the range by completing the square" question.)*

### Example 2 — Comparing two completed squares

*Express $f(x)=x^2-2x+5$ and $g(x)=x^2+4x+13$ in completed square form, then express $g(x)$ in the form $f(x)+p x+q$.*

$$f(x) = (x-1)^2+4 \qquad g(x)=(x+2)^2+9$$

To write $g(x)$ in terms of $f(x)$: $g(x)-f(x) = (x^2+4x+13)-(x^2-2x+5) = 6x+8$, so $g(x)=f(x)+6x+8$.

*(Style note: modeled on the comparison-of-two-quadratics structure used in 9709/13/M/J/21.)*

### Example 3 — Line meets curve (discriminant condition on a parameter)

*Find the set of values of $m$ for which the line $y=mx-3$ and the curve $y=2x^2+5$ do not meet.*

**Workflow:** Diagram B above.

Substitute: $mx-3 = 2x^2+5 \implies 2x^2-mx+8=0$.

For the line **not** to meet the curve, this quadratic must have **no real roots**, i.e. $\Delta<0$:
$$\Delta = (-m)^2-4(2)(8) = m^2-64$$
$$m^2-64<0 \implies m^2<64 \implies -8<m<8$$

*(Style note: this is the actual structure of 9709/11/O/N/20 Q1 — a superb template for "does a line meet a curve" questions.)*

### Example 4 — Quadratic inequality

*Find the set of values of $x$ for which $2x^2-3x-9\leq 0$.*

Solve $2x^2-3x-9=0$: using the formula, $x=\dfrac{3\pm\sqrt{9+72}}{4}=\dfrac{3\pm 9}{4}$, giving $x=3$ or $x=-1.5$.

Since $a=2>0$ (u-shape) and the inequality is $\leq 0$ ("below the axis"), the solution is **between** the roots, endpoints included:
$$-1.5 \leq x \leq 3$$

### Example 5 — Simultaneous equations, one linear one quadratic

*Solve the simultaneous equations $x+y+1=0$ and $x^2+y^2=25$.* (This is Cambridge's own syllabus example for this objective.)

**Step 7, standard route:** rearrange the linear equation for $y$: $y=-x-1$.

Substitute into the quadratic equation:
$$x^2+(-x-1)^2=25 \implies x^2+x^2+2x+1=25 \implies 2x^2+2x-24=0 \implies x^2+x-12=0$$
$$(x+4)(x-3)=0 \implies x=-4 \text{ or } x=3$$

Substitute each value back into the **linear** equation $y=-x-1$ (easier than the quadratic one):
- $x=-4 \implies y=3$
- $x=3 \implies y=-4$

So $(x,y)=(-4,3)$ or $(3,-4)$ — two solution pairs, exactly as the workflow predicts.

*(Shortcut worth knowing: if a quadratic equation ever contains $x^2+2xy+y^2$, that's $(x+y)^2$ in disguise, which can bypass the substitution entirely — see Tips & tricks below.)*

### Example 6 — Hidden quadratic with a square root (why the domain check matters)

*Solve $6x+\sqrt{x}-1=0$.*

Let $u=\sqrt{x}$, so $x=u^2$ (Step 8). Substituting:
$$6u^2+u-1=0$$
Formula: $u=\dfrac{-1\pm\sqrt{1+24}}{12}=\dfrac{-1\pm 5}{12}$, giving $u=\dfrac13$ or $u=-\dfrac12$.

**Domain check — the step that actually earns the marks:** $u=\sqrt{x}$ can never be negative, so $u=-\dfrac12$ is **rejected outright**, no further work needed on that branch. Only $u=\dfrac13$ survives.

$$u=\frac13 \implies \sqrt{x}=\frac13 \implies x=\frac19$$

**Check:** $6\left(\frac19\right)+\sqrt{\frac19}-1=\frac23+\frac13-1=0$ ✓. Exactly **one** valid solution, $x=\dfrac19$ — not two, because the rejected branch of $u$ was never real to begin with.

### Example 7 — Hidden quadratic (exponential disguise)

*Solve $2^{2x}-3(2^x)+2=0$.*

Let $u=2^x$ (Step 8). Then $u^2-3u+2=0 \implies (u-1)(u-2)=0 \implies u=1$ or $u=2$.

Check both are achievable: $2^x>0$ always, so both $u=1$ and $u=2$ are valid.

- $u=1 \implies 2^x=1 \implies x=0$
- $u=2 \implies 2^x=2 \implies x=1$

### Example 8 — Midpoint of intersection points, without solving the quadratic

*A curve has equation $y=\dfrac2x+5$ and a line has equation $2x+5y=1$. The curve and the line intersect at points $A$ and $B$. Find the coordinates of the midpoint of $AB$.*

Rearrange the line: $y=\dfrac{1-2x}{5}$. Substitute into the curve:
$$\frac{1-2x}{5}=\frac2x+5$$
Multiply through by $5x$:
$$x(1-2x)=10+25x \implies x-2x^2=10+25x \implies 2x^2+24x+10=0 \implies x^2+12x+5=0$$

**Don't solve this for the individual roots** — for $x^2+12x+5=0$, the sum of the two roots is $-\dfrac{12}{1}=-12$ (sum of roots $=-\dfrac ba$, from Step 3), so:
$$x_{\text{mid}}=\frac{x_A+x_B}{2}=\frac{-12}{2}=-6$$

For the $y$-coordinate, use the (linear) line equation for **both** points and add: $2x_A+5y_A=1$ and $2x_B+5y_B=1$, so $2(x_A+x_B)+5(y_A+y_B)=2$. Since $x_A+x_B=-12$:
$$2(-12)+5(y_A+y_B)=2 \implies 5(y_A+y_B)=26 \implies y_A+y_B=5.2 \implies y_{\text{mid}}=2.6$$

**Midpoint of $AB$ = $(-6,\ 2.6)$** — found without ever computing $A$ or $B$ individually.

---

## Tips & tricks (exam speed)

- **Halve, square, subtract** — the three words to say in your head for completing the square: halve $b$ (or $b/a$), square it inside the bracket, subtract that square outside.
- **Discriminant shortcut for "tangent" questions:** "tangent" or "touches" *always* means $\Delta=0$ — set it up as an equation, not an inequality, and you'll usually get exact values of the unknown rather than a range.
- **Don't over-invest in factorising.** If you can't spot the factors within about 5 seconds, switch to the formula — it always works and costs you the same method marks.
- **Sketch, don't memorise, for inequalities.** The "outside/between the roots" rule only works when $a>0$; a 3-second sketch is foolproof for every case including $a<0$.
- **Calculator check, not calculator method.** Use your calculator's equation solver to verify your roots/discriminant instantly, but always write out the algebraic method — Cambridge awards *method* marks, not just answer marks.
- **Keep the negative sign in $-b$.** The single most common formula slip is writing $x=\dfrac{b\pm\sqrt{b^2-4ac}}{2a}$ (missing the minus sign on $b$) — say "negative $b$" out loud as you write it.
- **Spot algebraic identities before brute-forcing simultaneous equations.** If you see $x^2+2xy+y^2$ together, that's $(x+y)^2$; if you see $x^2-2xy+y^2$, that's $(x-y)^2$. Recognising this can turn a substitute-and-expand slog into a one-line shortcut.
- **Midpoint of two intersection points? Don't solve the quadratic at all.** For $Ax^2+Bx+C=0$, the two roots always sum to $-\frac{B}{A}$ (this falls straight out of the quadratic formula — the $\pm\sqrt{\Delta}$ parts cancel when you add the two roots). So the midpoint's $x$-coordinate is $-\frac{B}{2A}$ instantly, no need to find $A$ and $B$'s individual roots. Get the matching $y$-coordinate by substituting *both* $x$-values into the (usually linear) other equation and adding — the $y$-values also sum cleanly. See Example 8.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Only checking one sign of an unknown.** In discriminant-condition questions (like Example 3), many candidates only consider positive values of the parameter and miss the symmetric negative branch — always solve the full inequality/equation, don't eyeball it.
- **Discriminant direction confusion.** Setting $\Delta>0$ when the question needs $\Delta<0$ (or vice versa) is one of the most reported errors — reread the question wording ("does not meet" = $\Delta<0$; "meets in two points" = $\Delta>0$; "is a tangent to" = $\Delta=0$) before writing the inequality.
- **Restarting from scratch instead of reusing earlier work.** In multi-part questions, many students re-derive the discriminant expression in a later part instead of reusing the quadratic they already formed — costs time, and sometimes marks if a sign gets changed in the process.
- **Sign errors expanding brackets**, especially negative ones, e.g. wrongly expanding $-(x+3)^2$ or losing a minus sign when factoring $a$ out before completing the square.
- **Inequality region errors.** Writing $x<p$ **and** $x>q$ (should be **or**) for an "outside the roots" answer, or vice versa — always sanity-check with a single test value.
- **Forgetting to reject impossible substitution values.** In hidden-quadratic questions, forgetting that $x^2\geq 0$, $2^x>0$, or $-1\leq \sin x\leq 1$ restricts which roots of $u$ are actually usable.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Show the method, not just the roots.** Writing down roots from a calculator's equation solver is not sufficient: show factorisation, the quadratic formula or completing the square. If you factorise, the brackets must expand back to the original quadratic.
- **An inequality answer is a range.** A significant number of candidates give the critical values (for example $x=2$ and $x=5$) as the final answer. The question wants the set of values, such as $2<x<5$.
- **Write $a$, $b$ and $c$ carefully when they contain $k$.** Taking $c$ as $4$ instead of $4k$ was a very common error across all levels of ability, and sign slips such as turning $64-8(5-k)$ into $64-40-8k$ are frequently reported. Put brackets round every coefficient before you square or multiply.
- **Check whether a value must be rejected.** Candidates who used the discriminant correctly still lost a mark for not rejecting $k=0$ when it made the question meaningless (for example, when the equation stops being a quadratic).

**Sources:** [Examiner report, June 2021](https://examsolutions.s3.eu-west-2.amazonaws.com/exam+papers/maths/IAL/9709_s21_er.pdf) · [Examiner report, June 2023](https://www.cambridgeinternational.org/Images/567737-june-2023-examiner-report.pdf) · [Examiner report, Nov 2016](https://bestexamhelp.com/exam/cambridge-international-a-level/mathematics-9709/2016/9709_w16_er.pdf) · [Tutopiya: 9709 common mistakes from examiner reports](https://www.tutopiya.com/blog/a-level/common-mistakes/cambridge-a-level-mathematics-9709-common-mistakes/) · [ExamPilot: 9709 Quadratics](https://exampilot.io/cambridge/9709/pure-1/quadratics)

---

## Practice set

Work top to bottom — difficulty increases. Each question includes why it matters and one mistake to watch for; full solutions are in the Answer Key section below (try not to peek early).

**Q1 — Foundation.** Express $x^2-8x+3$ in the form $(x+p)^2+q$, and state the least value of $x^2-8x+3$ and the value of $x$ at which it occurs.
*Why it matters:* this exact skill unlocks every other technique on this page. *Watch out for:* forgetting to subtract $p^2$, not just add it.

**Q2 — Foundation.** Find the discriminant of $3x^2-7x+5$ and state, without solving the equation, how many real roots $3x^2-7x+5=0$ has.
*Why it matters:* this is the fastest possible mark on Paper 1 if you know the formula cold. *Watch out for:* sign errors when $a$ or $c$ is written with an implied $+1$/$-1$.

**Q3 — Style: modeled on 9709/13/M/J/24.** Find the range of values taken by $f(x)=x^2-4x+11$ for all real $x$. *(Real paper for further practice: search "9709/13/M/J/24" on [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709).)*
*Why it matters:* "find the range" questions are pure completing-the-square, tested almost every session. *Watch out for:* stating the range with the wrong inequality direction (should be $f(x)\geq \dots$ for a minimum).

**Q4 — Style: modeled on 9709/13/M/J/21.** $f(x)=x^2+2x+7$ and $g(x)=x^2-6x+16$. Express each in completed square form, then express $g(x)$ in the form $f(x)+px+q$.
*Why it matters:* tests whether you can manipulate two completed squares together, not just produce one. *Watch out for:* sign slips when subtracting the two expanded expressions.

**Q5 — Style: modeled on 9709/11/O/N/20 Q1.** Find the set of values of $k$ for which the line $y=kx+4$ and the curve $y=3x^2+2$ do not meet. *(Real paper: search "9709/11/O/N/20" on [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709).)*
*Why it matters:* the single most common "combined" quadratics question on this paper — line-meets-curve via the discriminant. *Watch out for:* solving $\Delta>0$ instead of $\Delta<0$ for "do not meet."

**Q6 — Intermediate.** Find the set of values of $x$ for which $6-x-x^2 \geq 0$.
*Why it matters:* here $a<0$ (n-shaped) — a direct test of whether you rely on sketching rather than a memorised rule. *Watch out for:* applying the "$a>0$" outside/between shortcut blindly when $a<0$.

**Q7 — Intermediate.** Solve the simultaneous equations $y=2x-1$ and $x^2+y^2=29$.
*Why it matters:* classic linear-quadratic simultaneous equations, always solved by substitution, always check for two solution pairs. *Watch out for:* stopping after finding only one $(x,y)$ pair.

**Q8 — Challenge.** Solve $x^4-13x^2+36=0$, giving all real values of $x$.
*Why it matters:* a "hidden quadratic" that additionally tests whether you find **all four** roots of $x$, not just the two values of $u$. *Watch out for:* forgetting that each positive value of $u=x^2$ gives **two** values of $x$ ($\pm\sqrt{u}$).

**Q9 — Challenge (Cambridge's own syllabus example, extended).** Solve $\tan^2\theta=1+\tan\theta$ for $0^\circ\leq\theta\leq360^\circ$, giving each answer to 1 decimal place.
*Why it matters:* this is the syllabus's own named example type, extended into a full trig-equation-over-a-range question — exactly the combined-topic style Paper 1 favours. *Watch out for:* tan repeats every $180°$, not $360°$, so each value of $u=\tan\theta$ gives **two** solutions for $\theta$ in the range, not one.

### Second round

Q10–Q15 go round the same skills again, also in increasing difficulty. Use them after you have marked Q1–Q9.

**Q10 — Foundation.** Express $2x^2-12x+23$ in the form $a(x-b)^2+c$, and state the coordinates of the vertex of $y=2x^2-12x+23$.
*Why it matters:* completing the square with $a\neq1$ appears on almost every Paper 1. *Watch out for:* forgetting to multiply the number you subtract inside the bracket by $a$.

**Q11 — Foundation.** Solve $3x^2+5x-2=0$ by factorising.
*Why it matters:* when the numbers are nice, factorising is the fastest exact method. *Watch out for:* when $a\neq1$, split the middle term using $ac$, not $c$.

**Q12 — Intermediate.** Find the values of $k$ for which $2x^2+kx+8=0$ has a repeated root, and find the root in each case.
*Why it matters:* "repeated root" is the discriminant's $=0$ case stated in words. *Watch out for:* $k^2=64$ has two solutions, $k=8$ and $k=-8$.

**Q13 — Intermediate.** Find the set of values of $x$ for which $x(x+2)>15$.
*Why it matters:* inequalities often arrive unsimplified, and you must rearrange to "$\ldots>0$" first. *Watch out for:* never solve by "$x>15$ or $x+2>15$"; a product being greater than 15 says nothing about each factor on its own.

**Q14 — Intermediate.** The line $y=3x+1$ meets the curve $y=x^2+x-2$ at the points $A$ and $B$. Find the coordinates of the midpoint of $AB$ without finding $A$ and $B$.
*Why it matters:* practises the sum-of-roots shortcut from Step 3, which saves time in coordinate geometry too. *Watch out for:* the midpoint's $x$-coordinate is **half** the sum of the roots.

**Q15 — Challenge.** Find the set of values of $k$ for which $kx^2+4x+k>0$ for all real values of $x$.
*Why it matters:* "positive for all $x$" combines the shape of the graph with the discriminant in one condition. *Watch out for:* you need **both** $a>0$ (u-shaped) **and** $\Delta<0$ (never touches the axis); either condition alone is not enough.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $x^2-8x+3 = (x-4)^2-16+3 = (x-4)^2-13$. Least value $=-13$, at $x=4$.

**A2.** $\Delta = (-7)^2-4(3)(5) = 49-60=-11$. Since $\Delta<0$, the equation has **no real roots**.

**A3.** $x^2-4x+11=(x-2)^2-4+11=(x-2)^2+7$. Since $(x-2)^2\geq 0$, least value is $7$ at $x=2$, so $f(x)\geq 7$.

**A4.** $f(x)=(x+1)^2+6$; $g(x)=(x-3)^2+7$. $g(x)-f(x) = (x^2-6x+16)-(x^2+2x+7) = -8x+9$, so $g(x)=f(x)-8x+9$.

**A5.** Substitute: $kx+4=3x^2+2 \implies 3x^2-kx-2=0$. Discriminant $\Delta = (-k)^2-4(3)(-2) = k^2+24$. Since $k^2\geq 0$ for all real $k$, $\Delta=k^2+24 \geq 24 > 0$ **always** — the line always meets the curve, for every real value of $k$, so there is **no value of $k$** for which they do not meet. *(This question is designed to also test whether you notice when a parameter-condition question has no solution — a real, if less common, exam outcome.)*

**A6.** Rearrange: $-x^2-x+6\geq 0 \implies x^2+x-6\leq 0$ (multiplying by $-1$ flips the inequality) $\implies (x+3)(x-2)\leq 0$. Roots $x=-3,\ 2$; now $a=1>0$ so this is the standard "between the roots" case: $-3\leq x\leq 2$.

**A7.** Substitute $y=2x-1$: $x^2+(2x-1)^2=29 \implies x^2+4x^2-4x+1=29 \implies 5x^2-4x-28=0$. Formula: $x=\dfrac{4\pm\sqrt{16+560}}{10}=\dfrac{4\pm 24}{10}$, so $x=2.8$ or $x=-2$. Corresponding $y$: $x=2.8 \Rightarrow y=4.6$; $x=-2 \Rightarrow y=-5$. Solutions: $(2.8,\ 4.6)$ and $(-2,\ -5)$.

**A8.** Let $u=x^2$: $u^2-13u+36=0 \implies (u-4)(u-9)=0 \implies u=4$ or $u=9$. Both are $\geq 0$ so both are valid. $u=4 \implies x=\pm 2$; $u=9 \implies x=\pm 3$. Full solution set: $x=-3,-2,2,3$.

**A9.** Let $u=\tan\theta$: $u^2-u-1=0 \implies u=\dfrac{1\pm\sqrt5}{2}$, so $u\approx 1.618$ or $u\approx -0.618$ (3 s.f.) — no domain restriction on $u$, so both are valid. Tan repeats every $180°$:
- $\tan\theta\approx1.618 \implies \theta\approx58.3°$ or $58.3°+180°=238.3°$
- $\tan\theta\approx-0.618 \implies$ principal value $\approx-31.7°$, so in range: $-31.7°+180°=148.3°$ and $148.3°+180°=328.3°$

Full solution set: $\theta\approx 58.3°,\ 148.3°,\ 238.3°,\ 328.3°$.

**A10.** $2x^2-12x+23=2(x^2-6x)+23=2\left[(x-3)^2-9\right]+23=2(x-3)^2+5$, so $a=2,\ b=3,\ c=5$. The vertex is $(3,\ 5)$, a minimum point since $a>0$.

**A11.** $ac=3\times(-2)=-6$, and $6$ and $-1$ multiply to $-6$ and add to $5$. So $3x^2+6x-x-2=3x(x+2)-1(x+2)=(3x-1)(x+2)=0$, giving $x=\dfrac13$ or $x=-2$.

**A12.** Repeated root $\implies\Delta=0$: $k^2-4(2)(8)=k^2-64=0$, so $k=8$ or $k=-8$. For $k=8$: $2x^2+8x+8=2(x+2)^2=0$, so $x=-2$. For $k=-8$: $2x^2-8x+8=2(x-2)^2=0$, so $x=2$.

**A13.** $x^2+2x-15>0 \implies (x+5)(x-3)>0$. The critical values are $-5$ and $3$. The curve is u-shaped and the inequality is "$>0$" (above the axis), so the answer lies outside the roots: $x<-5$ or $x>3$.

**A14.** $x^2+x-2=3x+1 \implies x^2-2x-3=0$. The sum of the roots is $-\dfrac{-2}{1}=2$, so $x_{\text{mid}}=1$. The line is linear, so the midpoint lies on it: $y_{\text{mid}}=3(1)+1=4$. Midpoint $=(1,\ 4)$. *(Check: the roots are $x=-1$ and $x=3$, giving $A(-1,-2)$ and $B(3,10)$, whose midpoint is $(1,4)$ ✓.)*

**A15.** For the quadratic to be positive for every $x$, its graph must be u-shaped **and** never meet the $x$-axis. So $k>0$ and $\Delta<0$: $4^2-4(k)(k)<0 \implies 16-4k^2<0 \implies k^2>4 \implies k>2$ or $k<-2$. Combining with $k>0$: $k>2$.

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Two questions carry exact Cambridge past-paper citations. Full worked solutions follow the questions.

**R1.** A curve has equation $y=\dfrac2x+5$ and a line has equation $2x+5y=1$. The curve and the line intersect at points $A$ and $B$. Find the coordinates of the midpoint of $AB$. *(Solved in full as Example 8 above.)*

**R2.** (a) Express $9x^2-15x$ in the form $(3x-a)^2-b$. (b) Find the set of values of $x$ that satisfy the inequality $9x^2-15x<6$.

**R3.** Find the real roots of the equation $\dfrac{36}{x^4}+4=\dfrac{25}{x^2}$.

**R4.** Find the set of values of $k$ for which the line $y=kx-3$ intersects the curve $y=x^2-9x$ at two distinct points.

**R5.** Find the set of values of the constant $k$ for which the line $y=2x+k$ meets the curve $y=1+2kx-x^2$ at two distinct points.

**R6.** (a) Find the coordinates of the vertex of the parabola $y=4x^2-12x+7$. (b) Find the values of the constant $k$ for which the line $y=kx+3$ is a tangent to the curve $y=4x^2-12x+7$.

**R7.** A curve has equation $y=5-2x+x^2$ and a line has equation $y=2x+k$, where $k$ is a constant. (a) Show that the $x$-coordinates of the points of intersection of the curve and the line are given by $x^2-4x+(5-k)=0$. (b) For one value of $k$, the line intersects the curve at two distinct points $A$ and $B$, where the coordinates of $A$ are $(-2,13)$. Find the coordinates of $B$. (c) For the case where the line is a tangent to the curve at a point $C$, find the value of $k$ and the coordinates of $C$.

**R8.** A curve has equation $y=x^2-5x+7$ and a line has equation $y=2x-3$. (a) Show that the curve lies above the $x$-axis. (b) Find the coordinates of the points of intersection of the line and the curve. (c) Write down the set of values of $x$ that satisfy the inequality $x^2-5x+7<2x-3$.

**R9.** A curve has equation $y=10x-x^2$. (a) Express $10x-x^2$ in the form $a-(x+b)^2$. (b) Write down the coordinates of the vertex of the curve. (c) Find the set of values of $x$ for which $y\leq9$.

**R10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9, November 2011.*** A line has equation $y=kx+6$ and a curve has equation $y=x^2+3x+2k$, where $k$ is a constant. (a) For the case where $k=2$, the line and the curve intersect at points $A$ and $B$. Find the distance $AB$ and the coordinates of the midpoint of $AB$. (b) Find the two values of $k$ for which the line is a tangent to the curve.

**R11. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, June 2013.*** A curve has equation $y=x^2-4x+4$ and a line has the equation $y=mx$, where $m$ is a constant. (a) For the case where $m=1$, the curve and the line intersect at points $A$ and $B$. Find the coordinates of the midpoint of $AB$. (b) Find the non-zero value of $m$ for which the line is a tangent to the curve, and find the coordinates of the point where the tangent touches the curve.

*(The review set's twelfth question is not included.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** See Example 8 above: midpoint $=(-6,\ 2.6)$.

**Solution R2.** (a) $(3x-a)^2=9x^2-6ax+a^2$; matching $-6a=-15$ gives $a=2.5$, so $9x^2-15x=(3x-2.5)^2-6.25$: $a=\frac52,\ b=\frac{25}{4}$.
(b) $9x^2-15x-6<0$. Using (a): $(3x-2.5)^2-6.25<6 \implies (3x-2.5)^2<12.25 \implies -3.5<3x-2.5<3.5 \implies -1<3x<6 \implies -\frac13<x<2$.

**Solution R3.** Let $u=\dfrac{1}{x^2}$ (always $>0$): $36u^2+4=25u \implies 36u^2-25u+4=0$. Discriminant $=625-576=49$. $u=\dfrac{25\pm7}{72}=\dfrac49$ or $\dfrac14$, both positive so both valid. $u=\frac49 \implies x^2=\frac94 \implies x=\pm\frac32$. $u=\frac14 \implies x^2=4 \implies x=\pm2$. Real roots: $x=\pm\frac32,\ \pm2$.

**Solution R4.** Substitute: $kx-3=x^2-9x \implies x^2-(9+k)x+3=0$. Two distinct points $\implies \Delta>0$: $(9+k)^2-12>0 \implies |9+k|>2\sqrt3 \implies k>-9+2\sqrt3$ or $k<-9-2\sqrt3$.

**Solution R5.** Substitute: $2x+k=1+2kx-x^2 \implies x^2+(2-2k)x+(k-1)=0$. $\Delta>0$: $(2-2k)^2-4(k-1)>0 \implies 4(k-1)^2-4(k-1)>0 \implies 4(k-1)(k-2)>0 \implies (k-1)(k-2)>0 \implies k<1$ or $k>2$.

**Solution R6.** (a) $4x^2-12x+7=4(x-1.5)^2-9+7=4(x-1.5)^2-2$: vertex $\left(\frac32,-2\right)$.
(b) Substitute: $kx+3=4x^2-12x+7 \implies 4x^2-(12+k)x+4=0$. Tangent $\implies \Delta=0$: $(12+k)^2-64=0 \implies 12+k=\pm8 \implies k=-4$ or $k=-20$.

**Solution R7.** (a) $2x+k=5-2x+x^2 \implies x^2-4x+(5-k)=0$ ✓.
(b) Sum of roots $=4$ (from $-\frac{-4}{1}$). $x_A=-2 \implies x_B=4-(-2)=6$. Using $A$ on the line: $13=2(-2)+k \implies k=17$. Then $y_B=2(6)+17=29$. Check on curve: $5-2(6)+6^2=5-12+36=29$ ✓. $B=(6,29)$.
(c) Tangent: $\Delta=0$: $16-4(5-k)=0 \implies k=1$. Repeated root $x=\frac42=2$; $y=2(2)+1=5$. $C=(2,5)$.

**Solution R8.** (a) Discriminant of $x^2-5x+7$: $25-28=-3<0$, and the coefficient of $x^2$ is positive, so the curve never meets the $x$-axis and lies entirely above it.
(b) $x^2-5x+7=2x-3 \implies x^2-7x+10=0 \implies (x-2)(x-5)=0 \implies x=2$ or $x=5$. $y=2x-3$: $(2,1)$ and $(5,7)$.
(c) $x^2-7x+10<0 \implies 2<x<5$.

**Solution R9.** (a) $10x-x^2=-(x^2-10x)=-[(x-5)^2-25]=25-(x-5)^2$: $a=25,\ b=-5$.
(b) Vertex where $(x-5)=0$: $x=5$, $y=25$. Vertex $(5,25)$.
(c) $10x-x^2\leq9 \implies x^2-10x+9\geq0 \implies (x-1)(x-9)\geq0 \implies x\leq1$ or $x\geq9$.

**Solution R10.** (a) $k=2$: line $y=2x+6$, curve $y=x^2+3x+4$. Intersect: $2x+6=x^2+3x+4 \implies x^2+x-2=0 \implies (x+2)(x-1)=0 \implies x=-2$ or $x=1$. $y$: $x=-2\Rightarrow y=2$; $x=1\Rightarrow y=8$. $A(-2,2),\ B(1,8)$. Distance: $\sqrt{3^2+6^2}=\sqrt{45}=3\sqrt5$. Midpoint: $(-0.5,\ 5)$.
(b) $kx+6=x^2+3x+2k \implies x^2+(3-k)x+(2k-6)=0$. Tangent: $\Delta=0$: $(3-k)^2-4(2k-6)=0 \implies k^2-14k+33=0 \implies k=\dfrac{14\pm8}{2}=11$ or $3$.

**Solution R11.** (a) $m=1$: line $y=x$. $x=x^2-4x+4 \implies x^2-5x+4=0 \implies (x-1)(x-4)=0 \implies x=1$ or $x=4$; $y=x$ so $(1,1)$ and $(4,4)$. Midpoint: $(2.5,\ 2.5)$.
(b) $mx=x^2-4x+4 \implies x^2-(4+m)x+4=0$. Tangent: $\Delta=0$: $(4+m)^2-16=0 \implies m=0$ or $m=-8$. Non-zero: $m=-8$. Then $x=\frac{4-8}{2}=-2$, $y=-8(-2)=16$. Check: $(-2)^2-4(-2)+4=4+8+4=16$ ✓. Tangent point $(-2,16)$. *(The curve is $(x-2)^2$, touching the $x$-axis at $(2,0)$ — $m=0$ is the trivial tangent along the $x$-axis itself through that vertex, which is why the question excludes it.)*

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q8, Q9, Q15 and R10/R11 cold (completing the square, line-meets-curve, the two hidden-quadratic variants, and the full "intersect → distance/midpoint → tangent" real-paper pattern — the question types most likely to reappear embedded inside later topics) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for every session referenced above.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations if any step above needs a second angle.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus. Questions marked "Style: modeled on" are original questions built on real past-paper question stems (9709/11/O/N/20, 9709/13/M/J/21, 9709/13/M/J/24). In the verified set, R10 and R11 carry exact Cambridge citations (Paper 11, November 2011 and June 2013); R2–R9 come from the same end-of-chapter review set, which did not print a citation for them.
