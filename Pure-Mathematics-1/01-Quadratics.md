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
| Building a quadratic from given facts (the same skills turned around; common in exams) | Step 10 |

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

**Beyond the textbook's own checklist**, a few more rows worth having open:

| Task | Formula / rule |
|---|---|
| Completed square, general form | $ax^2+bx+c = a\left(x+\dfrac{b}{2a}\right)^2 + \left(c-\dfrac{b^2}{4a}\right)$ — this is how you *reach* the $(h,k)$ vertex above |
| Inequality, $a>0$ (u-shape), **assuming $\Delta>0$ so real roots exist** | $f(x)>0$ or $\geq 0$ → **outside** the roots; $f(x)<0$ or $\leq 0$ → **between** the roots (see Step 6 for what to do when $\Delta\leq0$ instead) |
| Quadratic is positive for **every** real $x$ | $a>0$ **and** $\Delta<0$ (or: complete the square and check that the least value is above $0$) |
| Number of solutions of $f(x)=k$ (the horizontal line $y=k$) | rearrange to $f(x)-k=0$ and read its discriminant, or compare $k$ with the height of the vertex |
| Build a quadratic from given facts | vertex $(h,k)$ → $a(x-h)^2+k$; roots $p,q$ → $a(x-p)(x-q)$; then one more point gives $a$ (Step 10) |

Keep this box open while you work through examples below — every method on this page reduces to one of these rows.

---

## Why this matters

Quadratics rarely appear only as "solve this equation" questions. They are the **engine** inside most other Pure 1 topics:

- a line-meets-circle question in coordinate geometry becomes a quadratic;
- a trig equation like $2\sin^2x+\sin x-1=0$ *is* a quadratic in disguise;
- finding a stationary point in differentiation often ends with solving a quadratic.

So make completing the square and the discriminant automatic. This pays off across the whole syllabus, not only in the 5–8 marks labelled "quadratics" on Paper 1.

**Connections to other topics:**
- **Coordinate geometry** — deciding if a line intersects, is tangent to, or misses a circle/curve uses exactly the discriminant workflow below.
- **Trigonometry** — equations quadratic in $\sin x$, $\cos x$, or $\tan x$ are solved with the "hidden quadratic" method (Step 8).
- **Differentiation** — turning points of cubics and the second-derivative test frequently require you to solve a quadratic you get from $f'(x)=0$.

**Key words in this topic:**

| Word | What it means |
|---|---|
| **Quadratic** | An expression where the highest power of $x$ is $x^2$, such as $2x^2-3x+1$. |
| **Coefficient** | The number in front of a term. In $2x^2-3x+1$, the coefficient of $x$ is $-3$. |
| **Root** | A value of $x$ that makes the quadratic equal to $0$. On the graph, it is where the curve crosses the $x$-axis. |
| **Completing the square** | Rewriting $ax^2+bx+c$ as $a(x+p)^2+q$, so that $x$ appears only once. |
| **Vertex (turning point)** | The lowest point of a u-shaped curve, or the highest point of an n-shaped curve. |
| **Discriminant, $\Delta$** | The number $b^2-4ac$. Its sign tells you how many roots there are. |
| **Tangent** | A line that touches a curve at exactly one point without crossing it there. |
| **Critical values** | The roots you find first when solving an inequality. They split the number line into regions. |
| **Surd** | An exact answer that keeps a square root, such as $2+\sqrt3$. |

---

## Concept breakdown — smallest step first

**The big picture before the steps.** Every quadratic can be written in three different forms. They are the same expression, but each one shows you a different fact at a glance, and most of this topic is about moving between them:

| Form | Example | What it shows instantly |
|---|---|---|
| Expanded, $ax^2+bx+c$ | $x^2-2x-3$ | where the curve crosses the $y$-axis: $(0,\ c)=(0,\ -3)$ |
| Factorised, $a(x-p)(x-q)$ | $(x+1)(x-3)$ | the roots, where the curve crosses the $x$-axis: $x=-1$ and $x=3$ |
| Completed square, $a(x-h)^2+k$ | $(x-1)^2-4$ | the vertex (turning point) $(h,\ k)=(1,\ -4)$ and the least or greatest value |

Steps 1–3 are three ways of finding the roots. Step 2 also gives the vertex. Step 4 tells you how many roots exist before you look for them. Steps 5–9 use those facts to sketch graphs and to solve inequalities, simultaneous equations, disguised quadratics and line-meets-curve questions. Step 10 turns the skills around: it builds a quadratic from facts you are given.

Every step below comes with a graph that shows what its algebra does. Read the picture first, then the working: most of the rules in this topic are just descriptions of that picture.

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

**Never divide both sides by $x$.** The equation $x(x-5)=0$ has two roots, $x=0$ and $x=5$. Dividing by $x$ first leaves $x-5=0$ and silently loses the root $x=0$. Move everything to one side and factorise instead.

### Step 2 — Completing the square (the single most useful skill in this topic)

**In plain words:** you rewrite the expression so that $x$ appears only once, inside a squared bracket. A square can never be negative, so the smallest the bracket can ever be is $0$. That is exactly how the least (or greatest) value of the quadratic shows itself.

**Goal:** rewrite $ax^2+bx+c$ as $a(x+p)^2+q$.

Work it out for $a=1$ first, since that's the version you'll do fastest under exam pressure:
$$x^2+bx+c = \left(x+\frac{b}{2}\right)^2 - \frac{b^2}{4} + c$$

**The rule in words:**
1. Halve the number in front of $x$.
2. Put it in a bracket with $x$, and square the bracket.
3. Subtract the square of the number you added (you were not supposed to add anything).
4. Tidy up with $c$.

When $a\neq 1$, factor $a$ out of the $x^2$ and $x$ terms first:
$$ax^2+bx+c = a\left(x^2+\frac{b}{a}x\right)+c = a\left(x+\frac{b}{2a}\right)^2 - \frac{b^2}{4a}+c$$

This immediately tells you the **vertex** of $y=ax^2+bx+c$: it's $\left(-\dfrac{b}{2a},\ c-\dfrac{b^2}{4a}\right)$ — a minimum if $a>0$, a maximum if $a<0$. No calculus needed.

**Mini example ($a\neq1$):** $2x^2-12x+7=2(x^2-6x)+7=2\left[(x-3)^2-9\right]+7=2(x-3)^2-11$. The bracket is $0$ when $x=3$, so the minimum point is $(3,\ -11)$. Notice that the $-9$ inside the square bracket gets multiplied by the $2$ outside it; forgetting to do this is the most common slip.

**Mini example (greatest value, $a<0$):** $5+4x-x^2=-(x^2-4x)+5=-\left[(x-2)^2-4\right]+5=9-(x-2)^2$. The squared bracket is never negative and here it is *subtracted*, so the value can never be more than $9$. The greatest value is $9$, at $x=2$.

**Solving from the square.** The completed form also solves the equation. Setting $2(x-3)^2-11=0$ gives $(x-3)^2=\dfrac{11}{2}$, so $x=3\pm\sqrt{\dfrac{11}{2}}$. Keep the $\pm$: both signs square to the same number. These are the two roots marked in the graph.

<figure class="graph" id="fig-quad-complete-square">
<svg viewBox="0 0 580 392" width="100%" role="img" aria-label="Graph of y = 2x squared minus 12x plus 7, a u-shaped parabola with its vertex at (3, minus 11) on the axis of symmetry x = 3, drawn beside the dashed parent curve y = 2x squared whose vertex is at the origin.">
<g class="panel" data-frame="-1 7 -14 16 54 58 470 318">
<path class="axis" d="M54 227.6H524"/>
<path class="axis" d="M112.8 376V58"/>
<path class="axis-head" d="M531 227.6L521 223.1L521 232.1Z"/>
<path class="axis-head" d="M112.8 51L108.2 61L117.2 61Z"/>
<text class="label label-sm" x="528" y="247.6" text-anchor="end">x</text>
<text class="label label-sm" x="122.8" y="62">y</text>
<path class="tick" d="M171.5 224.1V231.1"/>
<text class="tick-num" x="171.5" y="245.6" text-anchor="middle">1</text>
<path class="tick" d="M230.2 224.1V231.1"/>
<text class="tick-num" x="230.2" y="245.6" text-anchor="middle">2</text>
<path class="tick" d="M347.8 224.1V231.1"/>
<text class="tick-num" x="347.8" y="245.6" text-anchor="middle">4</text>
<path class="tick" d="M406.5 224.1V231.1"/>
<text class="tick-num" x="406.5" y="245.6" text-anchor="middle">5</text>
<path class="tick" d="M465.2 224.1V231.1"/>
<text class="tick-num" x="465.2" y="245.6" text-anchor="middle">6</text>
<path class="tick" d="M109.2 121.6H116.2"/>
<text class="tick-num" x="101.8" y="125.6" text-anchor="end">10</text>
<text class="tick-num" x="104.8" y="244.6" text-anchor="end">0</text>
<path class="guide" d="M289 376L289 58"/>
<path class="guide" d="M54 344.2L289 344.2"/>
<path class="curve-3" data-fn="poly:2,0,0" d="M54 206.4Q166.5 287.6 278.9 58"/>
<path class="curve" data-fn="poly:2,-12,7" d="M73.1 58Q289 630.4 504.9 58"/>
<circle class="point-open" data-id="parent-vertex" cx="112.8" cy="227.6" r="4.6"/>
<circle class="point" data-id="y-intercept" cx="112.8" cy="153.4" r="4.6"/>
<circle class="point" data-id="root-left" cx="151.2" cy="227.6" r="4.6"/>
<circle class="point" data-id="root-right" cx="426.8" cy="227.6" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="289" cy="344.2" r="4.6"/>
<text class="label" x="121.8" y="144.4" text-anchor="start">(0, 7)</text>
<text class="label label-work" x="289" y="370.2" text-anchor="middle">vertex (3, −11)</text>
<text class="label label-sm label-work" x="58" y="337.2" text-anchor="start">least value −11</text>
<text class="label label-sm" x="298" y="57" text-anchor="start">axis of symmetry x = 3</text>
<text class="label label-sm" x="289" y="269.6" text-anchor="middle">roots 3 ± √(11/2)</text>
</g>
<path class="curve" d="M54 22H82"/>
<text class="label label-sm" x="90" y="27" text-anchor="start">y = 2x² − 12x + 7 = 2(x − 3)² − 11</text>
<path class="curve-3" d="M384 22H412"/>
<text class="label label-sm" x="420" y="27" text-anchor="start">y = 2x²</text>
</svg>
<figcaption><strong>Completing the square moves the vertex.</strong> The dashed curve y = 2x² has its turning point at the origin; the completed square 2(x − 3)² − 11 slides it right 3 and down 11, so the least value is −11 and it occurs at x = 3.</figcaption>
</figure>

### Step 3 — The quadratic formula

Completing the square on the *general* equation $ax^2+bx+c=0$ and solving for $x$ gives:
$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$
This is completing the square done once, for every quadratic. So when you only want to *solve* an equation, you do not need to complete the square again. (You still need it when you want the vertex form.)

**In plain words:** the formula always works, even when factorising fails. Read it as "negative $b$, plus or minus the square root of the discriminant, all over $2a$".

**Mini example:** $x^2-4x+1=0$ has $a=1,\ b=-4,\ c=1$, so $x=\dfrac{4\pm\sqrt{16-4}}{2}=\dfrac{4\pm\sqrt{12}}{2}=2\pm\sqrt3$.

**Exact first, rounded last.** Leave the roots as surds, such as $2\pm\sqrt3$, until the final line. Round only if the question asks for decimals (here $0.268$ and $3.73$ to 3 significant figures). If you round early and then substitute back, your checks stop working.

**What the formula looks like on a graph.** The graph below uses $x^2-6x+7=0$, with $a=1,\ b=-6,\ c=7$, so $\Delta=36-28=8$ and $x=\dfrac{6\pm\sqrt8}{2}=3\pm\sqrt2$. The first part of the formula, $-\dfrac{b}{2a}=3$, is the axis of symmetry. The second part, $\dfrac{\sqrt\Delta}{2a}=\sqrt2$, is how far each root sits from that axis.

<figure class="graph" id="fig-quad-formula">
<svg viewBox="0 0 580 392" width="100%" role="img" aria-label="Graph of y = x squared minus 6x plus 7 with its axis of symmetry x = 3. The two roots, 3 minus root 2 and 3 plus root 2, lie the same distance either side of the axis.">
<g class="panel" data-frame="-1 7 -4 7.5 54 58 470 300">
<path class="axis" d="M54 253.7H524"/>
<path class="axis" d="M112.8 358V58"/>
<path class="axis-head" d="M531 253.7L521 249.2L521 258.2Z"/>
<path class="axis-head" d="M112.8 51L108.2 61L117.2 61Z"/>
<text class="label label-sm" x="528" y="273.7" text-anchor="end">x</text>
<text class="label label-sm" x="122.8" y="62">y</text>
<path class="tick" d="M54 250.2V257.2"/>
<text class="tick-num" x="54" y="271.7" text-anchor="middle">−1</text>
<path class="tick" d="M171.5 250.2V257.2"/>
<text class="tick-num" x="171.5" y="271.7" text-anchor="middle">1</text>
<path class="tick" d="M230.2 250.2V257.2"/>
<text class="tick-num" x="230.2" y="271.7" text-anchor="middle">2</text>
<path class="tick" d="M347.8 250.2V257.2"/>
<text class="tick-num" x="347.8" y="271.7" text-anchor="middle">4</text>
<path class="tick" d="M406.5 250.2V257.2"/>
<text class="tick-num" x="406.5" y="271.7" text-anchor="middle">5</text>
<path class="tick" d="M465.2 250.2V257.2"/>
<text class="tick-num" x="465.2" y="271.7" text-anchor="middle">6</text>
<text class="tick-num" x="104.8" y="270.7" text-anchor="end">0</text>
<path class="guide" d="M289 358L289 58"/>
<path class="curve" data-fn="poly:1,-6,7" d="M107.9 58Q289 553.7 470.1 58"/>
<path class="dim" d="M289 231.5L372.1 231.5"/>
<path class="dim" d="M205.9 231.5L289 231.5"/>
<path class="dim" d="M372.1 238L372.1 225"/>
<path class="dim" d="M205.9 238L205.9 225"/>
<path class="dim" d="M289 238L289 225"/>
<circle class="point" data-id="root-left" cx="205.9" cy="253.7" r="4.6"/>
<circle class="point" data-id="root-right" cx="372.1" cy="253.7" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="289" cy="305.8" r="4.6"/>
<text class="label label-sm label-work" x="330.5" y="222.5" text-anchor="middle">√Δ ÷ 2a = √2</text>
<text class="label label-sm label-work" x="247.5" y="222.5" text-anchor="middle">√Δ ÷ 2a = √2</text>
<text class="label label-sm" x="298" y="60" text-anchor="start">axis x = −b ÷ 2a = 3</text>
<text class="label" x="289" y="331.8" text-anchor="middle">vertex (3, −2)</text>
<text class="label label-sm" x="205.9" y="289.7" text-anchor="middle">3 − √2</text>
<text class="label label-sm" x="372.1" y="289.7" text-anchor="middle">3 + √2</text>
</g>
<path class="curve" d="M54 22H82"/>
<text class="label label-sm" x="90" y="27" text-anchor="start">y = x² − 6x + 7   (a = 1, b = −6, c = 7, Δ = 8)</text>
</svg>
<figcaption><strong>What the quadratic formula says, as a picture.</strong> The formula x = −b ÷ 2a ± √Δ ÷ 2a starts at the axis of symmetry and steps out the same distance in both directions. When Δ = 0 the step has length 0 and the two roots meet at the vertex.</figcaption>
</figure>

**Sum and product of the roots (a useful by-product).** Adding the two roots from the formula makes the $\pm\sqrt{\ }$ parts cancel, and multiplying them gives a similarly clean result. For $ax^2+bx+c=0$ with roots $x_1$ and $x_2$:
$$x_1+x_2=-\frac{b}{a} \qquad x_1x_2=\frac{c}{a}$$
For example, the roots of $x^2+12x+5=0$ add up to $-12$ and multiply to $5$, without your ever finding them. Example 8 uses this to find a midpoint quickly.

### Step 4 — The discriminant, $\Delta = b^2-4ac$

**In plain words:** the discriminant is the part under the square root in the formula.
- If it is positive, there are two answers.
- If it is zero, there is one answer.
- If it is negative, there are no answers, because a negative number has no real square root.

This is just the part under the square root in the formula. Its **sign** tells you everything about the roots. Its exact value does not matter. This is because you cannot take the square root of a negative number (in real numbers), and $\pm 0$ gives only one value:

| $\Delta$ | Roots | Graph of $y=ax^2+bx+c$ |
|---|---|---|
| $>0$ | 2 distinct real roots | crosses the $x$-axis twice |
| $=0$ | 1 repeated real root | touches the $x$-axis once (vertex sits on it) |
| $<0$ | no real roots | never touches the $x$-axis |

> **Vocabulary Cambridge clearly expects you to know:** when $\Delta=0$, the two solutions from the formula collapse onto the same value because $\pm\sqrt{0}=0$. This single value is called a **repeated root** (also "equal root"). Examiners may ask you to *state* that the equation has a repeated root, not just compute it — don't skip naming it.

**Mini example:** for $x^2+4x+4=0$, $\Delta=4^2-4(1)(4)=0$, so there is one repeated root. Indeed $x^2+4x+4=(x+2)^2$, and the root is $x=-2$.

<figure class="graph graph--wide" id="fig-quad-discriminant">
<svg viewBox="0 0 740 366" width="100%" role="img" aria-label="Three parabolas y = x squared minus 4x plus c. With c = 1 the discriminant is positive and the curve crosses the x-axis twice; with c = 4 it is zero and the vertex touches the axis; with c = 7 it is negative and the curve stays above the axis.">
<g class="panel" data-frame="-0.5 4.5 -4 10 40 56 200 215">
<text class="panel-title" x="140" y="44" text-anchor="middle">Δ &gt; 0: two roots</text>
<path class="guide" d="M140 271L140 56"/>
<path class="axis" d="M40 209.6H240"/>
<path class="axis" d="M60 271V56"/>
<path class="axis-head" d="M247 209.6L237 205.1L237 214.1Z"/>
<path class="axis-head" d="M60 49L55.5 59L64.5 59Z"/>
<text class="label label-sm" x="244" y="229.6" text-anchor="end">x</text>
<text class="label label-sm" x="70" y="60">y</text>
<path class="tick" d="M100 206.1V213.1"/>
<text class="tick-num" x="100" y="227.6" text-anchor="middle">1</text>
<path class="tick" d="M140 206.1V213.1"/>
<text class="tick-num" x="140" y="227.6" text-anchor="middle">2</text>
<path class="tick" d="M180 206.1V213.1"/>
<text class="tick-num" x="180" y="227.6" text-anchor="middle">3</text>
<path class="tick" d="M220 206.1V213.1"/>
<text class="tick-num" x="220" y="227.6" text-anchor="middle">4</text>
<text class="tick-num" x="52" y="226.6" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-4,1" d="M40 159.7Q140 351.6 240 159.7"/>
<circle class="point" data-id="root-left" cx="70.7" cy="209.6" r="4.6"/>
<circle class="point" data-id="root-right" cx="209.3" cy="209.6" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="140" cy="255.6" r="4.6"/>
<text class="label" x="140" y="305" text-anchor="middle">y = x² − 4x + 1</text>
<text class="label label-sm label-work" x="140" y="325" text-anchor="middle">Δ = 16 − 4 = 12</text>
<text class="label label-sm" x="140" y="345" text-anchor="middle">crosses at x = 2 ± √3</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -4 10 270 56 200 215">
<text class="panel-title" x="370" y="44" text-anchor="middle">Δ = 0: one repeated root</text>
<path class="guide" d="M370 271L370 56"/>
<path class="axis" d="M270 209.6H470"/>
<path class="axis" d="M290 271V56"/>
<path class="axis-head" d="M477 209.6L467 205.1L467 214.1Z"/>
<path class="axis-head" d="M290 49L285.5 59L294.5 59Z"/>
<text class="label label-sm" x="474" y="229.6" text-anchor="end">x</text>
<text class="label label-sm" x="300" y="60">y</text>
<path class="tick" d="M330 206.1V213.1"/>
<text class="tick-num" x="330" y="227.6" text-anchor="middle">1</text>
<path class="tick" d="M370 206.1V213.1"/>
<text class="tick-num" x="370" y="227.6" text-anchor="middle">2</text>
<path class="tick" d="M410 206.1V213.1"/>
<text class="tick-num" x="410" y="227.6" text-anchor="middle">3</text>
<path class="tick" d="M450 206.1V213.1"/>
<text class="tick-num" x="450" y="227.6" text-anchor="middle">4</text>
<text class="tick-num" x="282" y="226.6" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-4,4" d="M270 113.6Q370 305.6 470 113.6"/>
<circle class="point-key" data-id="vertex" cx="370" cy="209.6" r="4.6"/>
<text class="label" x="370" y="305" text-anchor="middle">y = x² − 4x + 4</text>
<text class="label label-sm label-work" x="370" y="325" text-anchor="middle">Δ = 16 − 16 = 0</text>
<text class="label label-sm" x="370" y="345" text-anchor="middle">touches at x = 2</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -4 10 500 56 200 215">
<text class="panel-title" x="600" y="44" text-anchor="middle">Δ &lt; 0: no real roots</text>
<path class="guide" d="M600 271L600 56"/>
<path class="axis" d="M500 209.6H700"/>
<path class="axis" d="M520 271V56"/>
<path class="axis-head" d="M707 209.6L697 205.1L697 214.1Z"/>
<path class="axis-head" d="M520 49L515.5 59L524.5 59Z"/>
<text class="label label-sm" x="704" y="229.6" text-anchor="end">x</text>
<text class="label label-sm" x="530" y="60">y</text>
<path class="tick" d="M560 206.1V213.1"/>
<text class="tick-num" x="560" y="227.6" text-anchor="middle">1</text>
<path class="tick" d="M600 206.1V213.1"/>
<text class="tick-num" x="600" y="227.6" text-anchor="middle">2</text>
<path class="tick" d="M640 206.1V213.1"/>
<text class="tick-num" x="640" y="227.6" text-anchor="middle">3</text>
<path class="tick" d="M680 206.1V213.1"/>
<text class="tick-num" x="680" y="227.6" text-anchor="middle">4</text>
<text class="tick-num" x="512" y="226.6" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-4,7" d="M500 67.5Q600 259.5 700 67.5"/>
<path class="dim" d="M600 163.5L600 209.6"/>
<circle class="point-key" data-id="vertex" cx="600" cy="163.5" r="4.6"/>
<text class="label" x="600" y="305" text-anchor="middle">y = x² − 4x + 7</text>
<text class="label label-sm label-work" x="600" y="325" text-anchor="middle">Δ = 16 − 28 = −12</text>
<text class="label label-sm" x="600" y="345" text-anchor="middle">never reaches the axis</text>
</g>
</svg>
<figcaption><strong>The sign of Δ decides how the curve meets the x-axis.</strong> Same shape and same axis of symmetry x = 2 each time; only c changes, which lifts the curve and moves the vertex from below the axis (Δ > 0), onto it (Δ = 0), to above it (Δ &lt; 0).</figcaption>
</figure>

**Turn the exam wording into a sign.** Do this before any algebra:

| The question says | Condition |
|---|---|
| two distinct real roots; meets in two points | $\Delta>0$ |
| a repeated (equal) root; is a tangent; touches | $\Delta=0$ |
| real roots; at least one real root; meets at least once | $\Delta\geq0$ |
| no real roots; does not meet | $\Delta<0$ |

**When the unknown sits inside the coefficients.** Put each of $a$, $b$ and $c$ in brackets before you square or multiply, because a single missing bracket changes the whole discriminant. The condition on $\Delta$ is then an inequality in the unknown, and it is often itself a quadratic inequality: solve it with Step 6. If the unknown is the coefficient of $x^2$ and the question calls the equation a quadratic, that coefficient cannot be $0$, so say so.

**Mini example:** for which values of $k$ does the quadratic equation $kx^2-4x+(k+3)=0$ have at least one real root? Here $a=k,\ b=-4,\ c=k+3$, so $\Delta=16-4k(k+3)=16-12k-4k^2$. We need $\Delta\geq0$, which divides by $-4$ (flipping the sign) to $k^2+3k-4\leq0$, so $(k+4)(k-1)\leq0$ and $-4\leq k\leq1$. The equation is quadratic, so $k\neq0$ as well: $-4\leq k<0$ or $0<k\leq1$. Both ends are included because a repeated root still counts as a real root: at $k=1$ the equation is $x^2-4x+4=0$.

The discriminant works for more than one equation. Take the question "does the line $y=mx+c$ meet the curve $y=f(x)$?" Substitute the line into the curve to get a quadratic. Then read its discriminant. You are really asking: "does this quadratic have real solutions?"

### Step 5 — Sketching the graph

**In plain words:** a sketch needs the shape, where the curve crosses each axis, and where it turns. It does not need to be drawn to scale.

You need, at most, four pieces of information, most of which you already have from Steps 2–4:
1. **Shape** — u-shaped ($a>0$) or n-shaped ($a<0$).
2. **$y$-intercept** — set $x=0$, giving $y=c$.
3. **$x$-intercept(s)** (if $\Delta \geq 0$) — from factorising or the formula.
4. **Vertex** — from the completed square, Step 2.

**Mini example:** $y=x^2-2x-3$ is u-shaped ($a=1>0$). It crosses the $y$-axis at $(0,-3)$ and the $x$-axis at $x=-1$ and $x=3$ (from $(x+1)(x-3)=0$), and its vertex is $(1,-4)$ (from $(x-1)^2-4$). Plot those four points and join them with a smooth, symmetric U.

<figure class="graph" id="fig-quad-sketch">
<svg viewBox="0 0 580 362" width="100%" role="img" aria-label="Graph of y = x squared minus 2x minus 3 labelled with its roots (minus 1, 0) and (3, 0), its y-intercept (0, minus 3), its vertex (1, minus 4) and its dashed axis of symmetry x = 1.">
<g class="panel" data-frame="-2.5 4.5 -6.2 6 54 30 470 312">
<path class="axis" d="M54 183.4H524"/>
<path class="axis" d="M221.9 342V30"/>
<path class="axis-head" d="M531 183.4L521 178.9L521 187.9Z"/>
<path class="axis-head" d="M221.9 23L217.4 33L226.4 33Z"/>
<text class="label label-sm" x="528" y="203.4" text-anchor="end">x</text>
<text class="label label-sm" x="231.9" y="34">y</text>
<text class="tick-num" x="213.9" y="200.4" text-anchor="end">0</text>
<path class="guide" d="M289 342L289 30"/>
<path class="curve" data-fn="poly:1,-2,-3" d="M76.7 30Q289 541.5 501.3 30"/>
<circle class="point" data-id="root-left" cx="154.7" cy="183.4" r="4.6"/>
<circle class="point" data-id="root-right" cx="423.3" cy="183.4" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="289" cy="285.7" r="4.6"/>
<circle class="point-key" data-id="y-intercept" cx="221.9" cy="260.2" r="4.6"/>
<circle class="point-open" data-id="mirror" cx="356.1" cy="260.2" r="4.6"/>
<text class="label" x="150.7" y="207.4" text-anchor="end">(−1, 0)</text>
<text class="label" x="427.3" y="207.4" text-anchor="start">(3, 0)</text>
<text class="label label-sm label-check" x="289" y="207.4" text-anchor="middle">roots: set y = 0</text>
<text class="label" x="210.9" y="265.2" text-anchor="end">y-intercept (0, −3)</text>
<text class="label label-sm label-check" x="210.9" y="282.2" text-anchor="end">set x = 0</text>
<text class="label label-sm label-mute" x="367.1" y="265.2" text-anchor="start">mirror image (2, −3)</text>
<text class="label label-work" x="289" y="311.7" text-anchor="middle">vertex (1, −4)</text>
<text class="label label-sm label-check" x="289" y="329.7" text-anchor="middle">complete the square</text>
<text class="label label-sm" x="298" y="28" text-anchor="start">axis x = 1</text>
</g>
</svg>
<figcaption><strong>Everything a sketch of y = x² − 2x − 3 needs.</strong> u-shaped because a = 1 is positive; y-intercept from x = 0; roots from y = 0; vertex from the completed square (x − 1)² − 4. The y-intercept's mirror image across the axis is a free extra point.</figcaption>
</figure>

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

<figure class="graph graph--wide" id="fig-quad-inequality-shape">
<svg viewBox="0 0 730 352" width="100%" role="img" aria-label="Two parabolas with the same roots, minus 3 and 4. The u-shaped x squared minus x minus 12 is above the x-axis outside the roots; the n-shaped minus x squared plus x plus 12 is above the x-axis between the roots.">
<g class="panel" data-frame="-5 6 -14 14 50 56 280 215">
<text class="panel-title" x="190" y="44" text-anchor="middle">a &gt; 0: u-shaped</text>
<path class="axis" d="M50 163.5H330"/>
<path class="axis" d="M177.3 271V56"/>
<path class="axis-head" d="M337 163.5L327 159L327 168Z"/>
<path class="axis-head" d="M177.3 49L172.8 59L181.8 59Z"/>
<text class="label label-sm" x="334" y="183.5" text-anchor="end">x</text>
<text class="label label-sm" x="187.3" y="60">y</text>
<path class="tick" d="M100.9 160V167"/>
<text class="tick-num" x="100.9" y="181.5" text-anchor="middle">−3</text>
<path class="tick" d="M279.1 160V167"/>
<text class="tick-num" x="279.1" y="181.5" text-anchor="middle">4</text>
<text class="tick-num" x="169.3" y="180.5" text-anchor="end">0</text>
<polygon class="shade" points="50,56 50.8,56 51.6,56 52.4,56 53.2,56 54,56 54.8,56 55.6,56 56.4,56 57.2,56 58,56 58.8,56 59.5,56 60.3,58.3 61.1,60.8 61.9,63.2 62.7,65.6 63.5,68 64.3,70.4 65.1,72.7 65.9,75.1 66.7,77.4 67.5,79.7 68.3,82 69.1,84.3 69.9,86.6 70.7,88.8 71.5,91.1 72.3,93.3 73.1,95.5 73.9,97.7 74.7,99.9 75.5,102.1 76.2,104.2 77,106.4 77.8,108.5 78.6,110.6 79.4,112.7 80.2,114.8 81,116.8 81.8,118.9 82.6,120.9 83.4,122.9 84.2,124.9 85,126.9 85.8,128.9 86.6,130.8 87.4,132.8 88.2,134.7 89,136.6 89.8,138.5 90.6,140.4 91.4,142.3 92.2,144.1 93,146 93.8,147.8 94.5,149.6 95.3,151.4 96.1,153.2 96.9,154.9 97.7,156.7 98.5,158.4 99.3,160.1 100.1,161.8 100.9,163.5 100.9,163.5 100.1,163.5 99.3,163.5 98.5,163.5 97.7,163.5 96.9,163.5 96.1,163.5 95.3,163.5 94.5,163.5 93.8,163.5 93,163.5 92.2,163.5 91.4,163.5 90.6,163.5 89.8,163.5 89,163.5 88.2,163.5 87.4,163.5 86.6,163.5 85.8,163.5 85,163.5 84.2,163.5 83.4,163.5 82.6,163.5 81.8,163.5 81,163.5 80.2,163.5 79.4,163.5 78.6,163.5 77.8,163.5 77,163.5 76.2,163.5 75.5,163.5 74.7,163.5 73.9,163.5 73.1,163.5 72.3,163.5 71.5,163.5 70.7,163.5 69.9,163.5 69.1,163.5 68.3,163.5 67.5,163.5 66.7,163.5 65.9,163.5 65.1,163.5 64.3,163.5 63.5,163.5 62.7,163.5 61.9,163.5 61.1,163.5 60.3,163.5 59.5,163.5 58.8,163.5 58,163.5 57.2,163.5 56.4,163.5 55.6,163.5 54.8,163.5 54,163.5 53.2,163.5 52.4,163.5 51.6,163.5 50.8,163.5 50,163.5"/>
<polygon class="shade" points="279.1,163.5 279.9,161.8 280.7,160.1 281.5,158.4 282.3,156.7 283.1,154.9 283.9,153.2 284.7,151.4 285.5,149.6 286.2,147.8 287,146 287.8,144.1 288.6,142.3 289.4,140.4 290.2,138.5 291,136.6 291.8,134.7 292.6,132.8 293.4,130.8 294.2,128.9 295,126.9 295.8,124.9 296.6,122.9 297.4,120.9 298.2,118.9 299,116.8 299.8,114.8 300.6,112.7 301.4,110.6 302.2,108.5 303,106.4 303.8,104.2 304.5,102.1 305.3,99.9 306.1,97.7 306.9,95.5 307.7,93.3 308.5,91.1 309.3,88.8 310.1,86.6 310.9,84.3 311.7,82 312.5,79.7 313.3,77.4 314.1,75.1 314.9,72.7 315.7,70.4 316.5,68 317.3,65.6 318.1,63.2 318.9,60.8 319.7,58.3 320.5,56 321.2,56 322,56 322.8,56 323.6,56 324.4,56 325.2,56 326,56 326.8,56 327.6,56 328.4,56 329.2,56 330,56 330,163.5 329.2,163.5 328.4,163.5 327.6,163.5 326.8,163.5 326,163.5 325.2,163.5 324.4,163.5 323.6,163.5 322.8,163.5 322,163.5 321.2,163.5 320.5,163.5 319.7,163.5 318.9,163.5 318.1,163.5 317.3,163.5 316.5,163.5 315.7,163.5 314.9,163.5 314.1,163.5 313.3,163.5 312.5,163.5 311.7,163.5 310.9,163.5 310.1,163.5 309.3,163.5 308.5,163.5 307.7,163.5 306.9,163.5 306.1,163.5 305.3,163.5 304.5,163.5 303.8,163.5 303,163.5 302.2,163.5 301.4,163.5 300.6,163.5 299.8,163.5 299,163.5 298.2,163.5 297.4,163.5 296.6,163.5 295.8,163.5 295,163.5 294.2,163.5 293.4,163.5 292.6,163.5 291.8,163.5 291,163.5 290.2,163.5 289.4,163.5 288.6,163.5 287.8,163.5 287,163.5 286.2,163.5 285.5,163.5 284.7,163.5 283.9,163.5 283.1,163.5 282.3,163.5 281.5,163.5 280.7,163.5 279.9,163.5 279.1,163.5"/>
<path class="solution" d="M50 163.5L100.9 163.5"/>
<path class="solution" d="M279.1 163.5L330 163.5"/>
<path class="curve" data-fn="poly:1,-1,-12" d="M59.6 56Q190 459.1 320.4 56"/>
<circle class="point-open" data-id="root-left" cx="100.9" cy="163.5" r="4.6"/>
<circle class="point-open" data-id="root-right" cx="279.1" cy="163.5" r="4.6"/>
<text class="label" x="190" y="307" text-anchor="middle">x² − x − 12 &gt; 0</text>
<text class="label label-set" x="190" y="329" text-anchor="middle">x &lt; −3  or  x &gt; 4</text>
</g>
<g class="panel" data-frame="-5 6 -14 14 400 56 280 215">
<text class="panel-title" x="540" y="44" text-anchor="middle">a &lt; 0: n-shaped</text>
<path class="axis" d="M400 163.5H680"/>
<path class="axis" d="M527.3 271V56"/>
<path class="axis-head" d="M687 163.5L677 159L677 168Z"/>
<path class="axis-head" d="M527.3 49L522.8 59L531.8 59Z"/>
<text class="label label-sm" x="684" y="183.5" text-anchor="end">x</text>
<text class="label label-sm" x="537.3" y="60">y</text>
<path class="tick" d="M450.9 160V167"/>
<text class="tick-num" x="450.9" y="181.5" text-anchor="middle">−3</text>
<path class="tick" d="M629.1 160V167"/>
<text class="tick-num" x="629.1" y="181.5" text-anchor="middle">4</text>
<text class="tick-num" x="519.3" y="180.5" text-anchor="end">0</text>
<polygon class="shade" points="450.9,163.5 453.7,157.7 456.5,152.1 459.3,146.7 462,141.5 464.8,136.4 467.6,131.5 470.4,126.8 473.2,122.3 476,118 478.8,113.9 481.5,109.9 484.3,106.2 487.1,102.6 489.9,99.2 492.7,96 495.5,93 498.2,90.1 501,87.4 503.8,85 506.6,82.7 509.4,80.6 512.2,78.6 514.9,76.9 517.7,75.3 520.5,73.9 523.3,72.7 526.1,71.7 528.9,70.9 531.6,70.3 534.4,69.8 537.2,69.5 540,69.4 542.8,69.5 545.6,69.8 548.4,70.3 551.1,70.9 553.9,71.7 556.7,72.7 559.5,73.9 562.3,75.3 565.1,76.9 567.8,78.6 570.6,80.6 573.4,82.7 576.2,85 579,87.4 581.8,90.1 584.5,93 587.3,96 590.1,99.2 592.9,102.6 595.7,106.2 598.5,109.9 601.2,113.9 604,118 606.8,122.3 609.6,126.8 612.4,131.5 615.2,136.4 618,141.5 620.7,146.7 623.5,152.1 626.3,157.7 629.1,163.5 629.1,163.5 626.3,163.5 623.5,163.5 620.7,163.5 618,163.5 615.2,163.5 612.4,163.5 609.6,163.5 606.8,163.5 604,163.5 601.2,163.5 598.5,163.5 595.7,163.5 592.9,163.5 590.1,163.5 587.3,163.5 584.5,163.5 581.8,163.5 579,163.5 576.2,163.5 573.4,163.5 570.6,163.5 567.8,163.5 565.1,163.5 562.3,163.5 559.5,163.5 556.7,163.5 553.9,163.5 551.1,163.5 548.4,163.5 545.6,163.5 542.8,163.5 540,163.5 537.2,163.5 534.4,163.5 531.6,163.5 528.9,163.5 526.1,163.5 523.3,163.5 520.5,163.5 517.7,163.5 514.9,163.5 512.2,163.5 509.4,163.5 506.6,163.5 503.8,163.5 501,163.5 498.2,163.5 495.5,163.5 492.7,163.5 489.9,163.5 487.1,163.5 484.3,163.5 481.5,163.5 478.8,163.5 476,163.5 473.2,163.5 470.4,163.5 467.6,163.5 464.8,163.5 462,163.5 459.3,163.5 456.5,163.5 453.7,163.5 450.9,163.5"/>
<path class="solution" d="M450.9 163.5L629.1 163.5"/>
<path class="curve" data-fn="poly:-1,1,12" d="M409.6 271Q540 -132.1 670.4 271"/>
<circle class="point-open" data-id="root-left" cx="450.9" cy="163.5" r="4.6"/>
<circle class="point-open" data-id="root-right" cx="629.1" cy="163.5" r="4.6"/>
<text class="label" x="540" y="307" text-anchor="middle">−x² + x + 12 &gt; 0</text>
<text class="label label-set" x="540" y="329" text-anchor="middle">−3 &lt; x &lt; 4</text>
</g>
</svg>
<figcaption><strong>Sketch, don't memorise.</strong> Same roots, opposite shapes. For “> 0” you want the shaded part of the curve above the axis: outside the roots when a > 0, between them when a &lt; 0. The coloured stretch of the x-axis is the answer.</figcaption>
</figure>

**Mini example:** using the sketch of $y=x^2-2x-3$ from Step 5, the curve is below the axis between its roots, so $x^2-2x-3<0$ exactly when $-1<x<3$.

**If the discriminant of (expression)$=0$ is $\leq0$, there are no two roots to sketch between.** The whole parabola is on one side of the $x$-axis. (If $\Delta=0$, it touches the axis once, at the vertex.) So the inequality is either true for **every** real $x$, or true for **none**. Check with one test value, such as $x=0$. Or read the sign from $a$ and the vertex.

**True for every real $x$.** "Positive for all $x$" needs the whole curve above the axis, so it must be u-shaped ($a>0$) **and** never reach the axis ($\Delta<0$). For "$\geq0$ for all $x$" touching is allowed, so $\Delta\leq0$ is enough. Completing the square gets there faster: $x^2-6x+k=(x-3)^2+(k-9)$ is positive for every $x$ exactly when its least value, $k-9$, is positive, that is $k>9$.

### Step 7 — Simultaneous equations: one linear, one quadratic

**In plain words:** use the straight line to replace one letter, so that you are left with an ordinary quadratic in a single letter.

You **cannot** use elimination once one equation stops being linear, so always **substitute**:
1. Rearrange the *linear* equation to make one variable the subject.
2. Substitute that expression into the quadratic equation.
3. Expand and solve — this step always produces a quadratic in one variable, so every method above (factorise / formula / discriminant) applies here too.
4. Substitute each solution back into the **linear** equation (it's easier) to get the matching value of the other variable.
5. There are normally **two** $(x,y)$ solution pairs — don't stop after finding one.

**Mini example:** solve $y=x+1$ and $y=x^2-1$. Substituting gives $x^2-1=x+1$, so $x^2-x-2=0$, so $(x-2)(x+1)=0$. Then $x=2$ gives $y=3$, and $x=-1$ gives $y=0$. The solutions are $(2,3)$ and $(-1,0)$.

<figure class="graph" id="fig-quad-simultaneous">
<svg viewBox="0 0 580 392" width="100%" role="img" aria-label="The parabola y = x squared minus 1 and the straight line y = x plus 1 cross at the points (minus 1, 0) and (2, 3); the region between them, where the line is above the curve, is shaded.">
<g class="panel" data-frame="-2.5 3.5 -3 8 54 58 470 300">
<path class="axis" d="M54 276.2H524"/>
<path class="axis" d="M249.8 358V58"/>
<path class="axis-head" d="M531 276.2L521 271.7L521 280.7Z"/>
<path class="axis-head" d="M249.8 51L245.3 61L254.3 61Z"/>
<text class="label label-sm" x="528" y="296.2" text-anchor="end">x</text>
<text class="label label-sm" x="259.8" y="62">y</text>
<path class="tick" d="M328.2 272.7V279.7"/>
<text class="tick-num" x="328.2" y="294.2" text-anchor="middle">1</text>
<path class="tick" d="M406.5 272.7V279.7"/>
<text class="tick-num" x="406.5" y="294.2" text-anchor="middle">2</text>
<path class="tick" d="M484.8 272.7V279.7"/>
<text class="tick-num" x="484.8" y="294.2" text-anchor="middle">3</text>
<text class="tick-num" x="241.8" y="293.2" text-anchor="end">0</text>
<polygon class="shade" points="171.5,276.2 175.2,274.9 178.8,273.6 182.5,272.3 186.2,271.1 189.9,269.8 193.5,268.5 197.2,267.2 200.9,266 204.5,264.7 208.2,263.4 211.9,262.1 215.6,260.8 219.2,259.6 222.9,258.3 226.6,257 230.2,255.7 233.9,254.4 237.6,253.2 241.3,251.9 244.9,250.6 248.6,249.3 252.3,248.1 256,246.8 259.6,245.5 263.3,244.2 267,242.9 270.6,241.7 274.3,240.4 278,239.1 281.7,237.8 285.3,236.6 289,235.3 292.7,234 296.3,232.7 300,231.4 303.7,230.2 307.4,228.9 311,227.6 314.7,226.3 318.4,225 322,223.8 325.7,222.5 329.4,221.2 333.1,219.9 336.7,218.7 340.4,217.4 344.1,216.1 347.8,214.8 351.4,213.5 355.1,212.3 358.8,211 362.4,209.7 366.1,208.4 369.8,207.1 373.5,205.9 377.1,204.6 380.8,203.3 384.5,202 388.1,200.8 391.8,199.5 395.5,198.2 399.2,196.9 402.8,195.6 406.5,194.4 406.5,194.4 402.8,199.4 399.2,204.4 395.5,209.2 391.8,213.9 388.1,218.4 384.5,222.9 380.8,227.2 377.1,231.4 373.5,235.5 369.8,239.5 366.1,243.4 362.4,247.1 358.8,250.7 355.1,254.2 351.4,257.6 347.8,260.8 344.1,264 340.4,267 336.7,269.9 333.1,272.7 329.4,275.3 325.7,277.9 322,280.3 318.4,282.6 314.7,284.8 311,286.8 307.4,288.7 303.7,290.6 300,292.3 296.3,293.8 292.7,295.3 289,296.6 285.3,297.9 281.7,299 278,299.9 274.3,300.8 270.6,301.5 267,302.1 263.3,302.6 259.6,303 256,303.3 252.3,303.4 248.6,303.4 244.9,303.3 241.3,303.1 237.6,302.8 233.9,302.3 230.2,301.8 226.6,301.1 222.9,300.2 219.2,299.3 215.6,298.2 211.9,297.1 208.2,295.8 204.5,294.3 200.9,292.8 197.2,291.1 193.5,289.4 189.9,287.5 186.2,285.5 182.5,283.3 178.8,281.1 175.2,278.7 171.5,276.2"/>
<path class="curve" data-fn="poly:1,0,-1" d="M54 133Q269.4 508 484.8 58"/>
<path class="curve-2" data-fn="line:1,1" d="M54 317.1L56 316.4L57.9 315.7L59.9 315L61.8 314.4L63.8 313.7L65.8 313L67.7 312.3L69.7 311.6L71.6 311L73.6 310.3L75.5 309.6L77.5 308.9L79.5 308.2L81.4 307.5L83.4 306.9L85.3 306.2L87.3 305.5L89.3 304.8L91.2 304.1L93.2 303.5L95.1 302.8L97.1 302.1L99 301.4L101 300.7L103 300L104.9 299.4L106.9 298.7L108.8 298L110.8 297.3L112.8 296.6L114.7 296L116.7 295.3L118.6 294.6L120.6 293.9L122.5 293.2L124.5 292.5L126.5 291.9L128.4 291.2L130.4 290.5L132.3 289.8L134.3 289.1L136.2 288.5L138.2 287.8L140.2 287.1L142.1 286.4L144.1 285.7L146 285L148 284.4L150 283.7L151.9 283L153.9 282.3L155.8 281.6L157.8 281L159.8 280.3L161.7 279.6L163.7 278.9L165.6 278.2L167.6 277.5L169.5 276.9L171.5 276.2L173.5 275.5L175.4 274.8L177.4 274.1L179.3 273.5L181.3 272.8L183.2 272.1L185.2 271.4L187.2 270.7L189.1 270L191.1 269.4L193 268.7L195 268L197 267.3L198.9 266.6L200.9 266L202.8 265.3L204.8 264.6L206.8 263.9L208.7 263.2L210.7 262.5L212.6 261.9L214.6 261.2L216.5 260.5L218.5 259.8L220.5 259.1L222.4 258.5L224.4 257.8L226.3 257.1L228.3 256.4L230.2 255.7L232.2 255L234.2 254.4L236.1 253.7L238.1 253L240 252.3L242 251.6L244 251L245.9 250.3L247.9 249.6L249.8 248.9L251.8 248.2L253.8 247.5L255.7 246.9L257.7 246.2L259.6 245.5L261.6 244.8L263.5 244.1L265.5 243.5L267.5 242.8L269.4 242.1L271.4 241.4L273.3 240.7L275.3 240L277.2 239.4L279.2 238.7L281.2 238L283.1 237.3L285.1 236.6L287 236L289 235.3L291 234.6L292.9 233.9L294.9 233.2L296.8 232.5L298.8 231.9L300.8 231.2L302.7 230.5L304.7 229.8L306.6 229.1L308.6 228.5L310.5 227.8L312.5 227.1L314.5 226.4L316.4 225.7L318.4 225L320.3 224.4L322.3 223.7L324.3 223L326.2 222.3L328.2 221.6L330.1 221L332.1 220.3L334 219.6L336 218.9L338 218.2L339.9 217.5L341.9 216.9L343.8 216.2L345.8 215.5L347.8 214.8L349.7 214.1L351.7 213.5L353.6 212.8L355.6 212.1L357.5 211.4L359.5 210.7L361.5 210L363.4 209.4L365.4 208.7L367.3 208L369.3 207.3L371.2 206.6L373.2 206L375.2 205.3L377.1 204.6L379.1 203.9L381 203.2L383 202.5L385 201.9L386.9 201.2L388.9 200.5L390.8 199.8L392.8 199.1L394.8 198.5L396.7 197.8L398.7 197.1L400.6 196.4L402.6 195.7L404.5 195L406.5 194.4L408.5 193.7L410.4 193L412.4 192.3L414.3 191.6L416.3 191L418.2 190.3L420.2 189.6L422.2 188.9L424.1 188.2L426.1 187.5L428 186.9L430 186.2L432 185.5L433.9 184.8L435.9 184.1L437.8 183.5L439.8 182.8L441.8 182.1L443.7 181.4L445.7 180.7L447.6 180L449.6 179.4L451.5 178.7L453.5 178L455.5 177.3L457.4 176.6L459.4 176L461.3 175.3L463.3 174.6L465.2 173.9L467.2 173.2L469.2 172.5L471.1 171.9L473.1 171.2L475 170.5L477 169.8L479 169.1L480.9 168.5L482.9 167.8L484.8 167.1L486.8 166.4L488.7 165.7L490.7 165L492.7 164.4L494.6 163.7L496.6 163L498.5 162.3L500.5 161.6L502.5 161L504.4 160.3L506.4 159.6L508.3 158.9L510.3 158.2L512.2 157.5L514.2 156.9L516.2 156.2L518.1 155.5L520.1 154.8L522 154.1L524 153.5"/>
<circle class="point-key" data-id="A" cx="171.5" cy="276.2" r="4.6"/>
<circle class="point-key" data-id="B" cx="406.5" cy="194.4" r="4.6"/>
<text class="label" x="171.5" y="322.2" text-anchor="middle">(−1, 0)</text>
<text class="label" x="417.5" y="214.4" text-anchor="start">(2, 3)</text>
<text class="label label-sm label-set" x="516.2" y="317.1" text-anchor="end">shaded: line above curve,</text>
<text class="label label-sm label-set" x="516.2" y="334.8" text-anchor="end">−1 ≤ x ≤ 2</text>
</g>
<path class="curve" d="M54 22H82"/>
<text class="label label-sm" x="90" y="27" text-anchor="start">y = x² − 1</text>
<path class="curve-2" d="M194 22H222"/>
<text class="label label-sm" x="230" y="27" text-anchor="start">y = x + 1</text>
</svg>
<figcaption><strong>Simultaneous equations are intersections.</strong> Solving x² − 1 = x + 1 gives the two x-values where the line and curve meet. Read the other way, the shaded stretch −1 ≤ x ≤ 2 answers the inequality x + 1 ≥ x² − 1.</figcaption>
</figure>

**The same picture as an inequality.** Where the line lies above the curve, its $y$ is the larger one. In the graph, $x+1\geq x^2-1$ holds exactly between the two intersection points. Rearranging confirms it: $x^2-x-2\leq0$, so $(x-2)(x+1)\leq0$ and $-1\leq x\leq2$.

### Step 8 — "Hidden" quadratics (quadratic in a function of $x$)

**In plain words:** if the same expression appears once squared and once on its own, call it $u$. The equation then becomes an ordinary quadratic in $u$.

**Mini example:** $x^4-5x^2+4=0$. Let $u=x^2$, so $u^2-5u+4=0$, so $(u-1)(u-4)=0$ and $u=1$ or $u=4$. Converting back, $x^2=1$ or $x^2=4$, which gives four roots: $x=\pm1,\ \pm2$.

An equation is a disguised quadratic whenever it has the shape $A\cdot u^2 + B\cdot u + C = 0$ for some repeated expression $u$. These three rows are **Cambridge's own syllabus examples** for this exact objective — if you're comfortable with all three, you're covered:

| Equation looks like | Substitute | Becomes |
|---|---|---|
| $x^4-5x^2+4=0$ | $u=x^2$ | $u^2-5u+4=0$ |
| $6x+\sqrt{x}-1=0$ | $u=\sqrt{x}$ (so $x=u^2$) | $6u^2+u-1=0$ |
| $\tan^2x=1+\tan x$ | $u=\tan x$ | $u^2-u-1=0$ |

Further disguises that show up regularly beyond the syllabus's own examples:

| Equation looks like | Substitute | Becomes |
|---|---|---|
| $2^{2x}-3(2^x)+2=0$ | $u=2^x$ | $u^2-3u+2=0$ |
| $2\sin^2x+\sin x-1=0$ | $u=\sin x$ | $2u^2+u-1=0$ |
| $x^{2/3}-2x^{1/3}-8=0$ | $u=x^{1/3}$ (the real cube root) | $u^2-2u-8=0$ |
| $3x^2-5=\dfrac{2}{x^2}$, with $x\neq0$ | multiply through by $x^2$, then $u=x^2$ | $3u^2-5u-2=0$ |
| $x^8-17x^4+16=0$ | $u=x^4$ | $u^2-17u+16=0$, then $x=\pm\sqrt[4]{u}$: two real values for each allowed $u$ |

**Important final step, worth real marks:** after you solve for $u$, **check that each value of $u$ is possible** before you go back to $x$.
- If $u=\sqrt{x}$ or $u=2^x$: reject any negative $u$. Square roots and powers of a positive number are never negative.
- If $u=x^2$: reject any negative $u$.
- If $u=\sin x$: reject any $u$ outside $[-1,1]$.
- If $u=\tan x$: there is no limit, because tan can be any real number. So keep both values of $u$.
- If $u=x^{1/3}$: a real cube root *can* be negative ($\sqrt[3]{-8}=-2$), so keep both values.
- If you cleared a fraction with $x$ on the bottom, $x\neq0$ still applies. So $u=x^2$ must be strictly positive.

The graph below shows the filter at work. On the left, the quadratic in $u$ from Example 6; its root $u=-\frac12$ falls in the impossible zone. On the right, the quartic from the table's first row: each allowed value of $u$ gives two values of $x$, so four roots.

<figure class="graph graph--wide" id="fig-quad-hidden">
<svg viewBox="0 0 740 340" width="100%" role="img" aria-label="Left: the parabola y = 6u squared plus u minus 1 in the variable u, with the region u less than 0 shaded as impossible because u is a square root; its root at u = minus a half is crossed out and its root at u = one third is kept. Right: the graph of y = x to the fourth minus 5x squared plus 4, crossing the x-axis at x = minus 2, minus 1, 1 and 2.">
<g class="panel" data-frame="-1 1 -2 4 48 56 300 215">
<text class="panel-title" x="198" y="44" text-anchor="middle">Solve 6u² + u − 1 = 0, where u = √x</text>
<path class="axis" d="M48 199.3H348"/>
<path class="axis" d="M198 271V56"/>
<path class="axis-head" d="M355 199.3L345 194.8L345 203.8Z"/>
<path class="axis-head" d="M198 49L193.5 59L202.5 59Z"/>
<text class="label label-sm" x="352" y="219.3" text-anchor="end">u</text>
<text class="label label-sm" x="208" y="60"></text>
<text class="tick-num" x="190" y="216.3" text-anchor="end">0</text>
<polygon class="shade-2" points="48,56 50.3,56 52.7,56 55,56 57.4,56 59.7,56 62.1,56 64.4,56 66.8,56 69.1,56 71.4,56 73.8,56 76.1,56 78.5,56 80.8,56 83.2,56 85.5,56 87.8,56 90.2,56 92.5,56 94.9,56 97.2,56 99.6,56 101.9,56 104.2,56 106.6,56 108.9,56 111.3,56 113.6,56 116,56 118.3,56 120.7,56 123,56 125.3,56 127.7,56 130,56 132.4,56 134.7,56 137.1,56 139.4,56 141.8,56 144.1,56 146.4,56 148.8,56 151.1,56 153.5,56 155.8,56 158.2,56 160.5,56 162.8,56 165.2,56 167.5,56 169.9,56 172.2,56 174.6,56 176.9,56 179.2,56 181.6,56 183.9,56 186.3,56 188.6,56 191,56 193.3,56 195.7,56 198,56 198,271 195.7,271 193.3,271 191,271 188.6,271 186.3,271 183.9,271 181.6,271 179.2,271 176.9,271 174.6,271 172.2,271 169.9,271 167.5,271 165.2,271 162.8,271 160.5,271 158.2,271 155.8,271 153.5,271 151.1,271 148.8,271 146.4,271 144.1,271 141.8,271 139.4,271 137.1,271 134.7,271 132.4,271 130,271 127.7,271 125.3,271 123,271 120.7,271 118.3,271 116,271 113.6,271 111.3,271 108.9,271 106.6,271 104.2,271 101.9,271 99.6,271 97.2,271 94.9,271 92.5,271 90.2,271 87.8,271 85.5,271 83.2,271 80.8,271 78.5,271 76.1,271 73.8,271 71.4,271 69.1,271 66.8,271 64.4,271 62.1,271 59.7,271 57.4,271 55,271 52.7,271 50.3,271 48,271"/>
<path class="curve" data-fn="poly:6,1,-1" d="M48 56Q185.5 417.3 323 56"/>
<path class="cross" data-id="reject" data-at="123.0,199.3" d="M117.5 193.8L128.5 204.8M117.5 204.8L128.5 193.8"/>
<circle class="point-ok" data-id="accept" cx="248" cy="199.3" r="4.6"/>
<text class="label label-sm label-work" x="101" y="225.3" text-anchor="middle">u = −1/2</text>
<text class="label label-sm label-work" x="101" y="242.3" text-anchor="middle">rejected</text>
<text class="label label-sm label-check" x="246" y="225.3" text-anchor="start">u = 1/3</text>
<text class="label label-sm label-check" x="246" y="242.3" text-anchor="start">kept</text>
<text class="label label-sm label-work" x="150" y="102.6" text-anchor="middle">u &lt; 0</text>
<text class="label label-sm label-work" x="150" y="122.3" text-anchor="middle">impossible</text>
<text class="label label-sm" x="207" y="70.3" text-anchor="start">y = 6u² + u − 1</text>
</g>
<g class="panel" data-frame="-2.6 2.6 -3 6 398 56 300 215">
<text class="panel-title" x="548" y="44" text-anchor="middle">Solve x⁴ − 5x² + 4 = 0, where u = x²</text>
<path class="axis" d="M398 199.3H698"/>
<path class="axis" d="M548 271V56"/>
<path class="axis-head" d="M705 199.3L695 194.8L695 203.8Z"/>
<path class="axis-head" d="M548 49L543.5 59L552.5 59Z"/>
<text class="label label-sm" x="702" y="219.3" text-anchor="end">x</text>
<text class="label label-sm" x="558" y="60">y</text>
<text class="tick-num" x="540" y="216.3" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,-5,0,4" d="M414.3 56L415.5 69.2L416.8 82.1L418 94.4L419.2 106.1L420.5 117.3L421.8 127.9L423 138L424.2 147.6L425.5 156.7L426.8 165.3L428 173.4L429.2 181L430.5 188.2L431.8 194.9L433 201.2L434.2 207.1L435.5 212.6L436.8 217.6L438 222.3L439.2 226.6L440.5 230.5L441.8 234.1L443 237.3L444.2 240.2L445.5 242.8L446.8 245L448 247L449.2 248.7L450.5 250.1L451.8 251.2L453 252L454.2 252.6L455.5 253L456.8 253.1L458 253L459.2 252.7L460.5 252.1L461.8 251.4L463 250.5L464.2 249.4L465.5 248.1L466.8 246.7L468 245.1L469.2 243.4L470.5 241.5L471.8 239.5L473 237.4L474.2 235.2L475.5 232.8L476.8 230.4L478 227.8L479.2 225.2L480.5 222.5L481.8 219.7L483 216.9L484.2 214L485.5 211.1L486.8 208.1L488 205L489.2 202L490.5 198.9L491.8 195.7L493 192.6L494.2 189.5L495.5 186.3L496.8 183.2L498 180L499.2 176.9L500.5 173.8L501.8 170.7L503 167.6L504.2 164.6L505.5 161.6L506.8 158.6L508 155.7L509.2 152.8L510.5 150L511.8 147.2L513 144.5L514.2 141.9L515.5 139.3L516.8 136.8L518 134.3L519.2 132L520.5 129.7L521.8 127.5L523 125.4L524.2 123.3L525.5 121.4L526.8 119.5L528 117.8L529.2 116.1L530.5 114.6L531.8 113.1L533 111.7L534.2 110.5L535.5 109.3L536.8 108.3L538 107.3L539.2 106.5L540.5 105.8L541.8 105.2L543 104.7L544.2 104.3L545.5 104L546.8 103.8L548 103.8L549.2 103.8L550.5 104L551.8 104.3L553 104.7L554.2 105.2L555.5 105.8L556.8 106.5L558 107.3L559.2 108.3L560.5 109.3L561.8 110.5L563 111.7L564.2 113.1L565.5 114.6L566.8 116.1L568 117.8L569.2 119.5L570.5 121.4L571.8 123.3L573 125.4L574.2 127.5L575.5 129.7L576.8 132L578 134.3L579.2 136.8L580.5 139.3L581.8 141.9L583 144.5L584.2 147.2L585.5 150L586.8 152.8L588 155.7L589.2 158.6L590.5 161.6L591.8 164.6L593 167.6L594.2 170.7L595.5 173.8L596.8 176.9L598 180L599.2 183.2L600.5 186.3L601.8 189.5L603 192.6L604.2 195.7L605.5 198.9L606.8 202L608 205L609.2 208.1L610.5 211.1L611.8 214L613 216.9L614.2 219.7L615.5 222.5L616.8 225.2L618 227.8L619.2 230.4L620.5 232.8L621.8 235.2L623 237.4L624.2 239.5L625.5 241.5L626.8 243.4L628 245.1L629.2 246.7L630.5 248.1L631.8 249.4L633 250.5L634.2 251.4L635.5 252.1L636.8 252.7L638 253L639.2 253.1L640.5 253L641.8 252.6L643 252L644.2 251.2L645.5 250.1L646.8 248.7L648 247L649.2 245L650.5 242.8L651.8 240.2L653 237.3L654.2 234.1L655.5 230.5L656.8 226.6L658 222.3L659.2 217.6L660.5 212.6L661.8 207.1L663 201.2L664.2 194.9L665.5 188.2L666.8 181L668 173.4L669.2 165.3L670.5 156.7L671.8 147.6L673 138L674.2 127.9L675.5 117.3L676.8 106.1L678 94.4L679.2 82.1L680.5 69.2L681.7 56"/>
<circle class="point-ok" data-id="x-2" cx="432.6" cy="199.3" r="4.6"/>
<circle class="point-ok" data-id="x-1" cx="490.3" cy="199.3" r="4.6"/>
<circle class="point-ok" data-id="x1" cx="605.7" cy="199.3" r="4.6"/>
<circle class="point-ok" data-id="x2" cx="663.4" cy="199.3" r="4.6"/>
<text class="label label-sm" x="426.6" y="219.3" text-anchor="end">−2</text>
<text class="label label-sm" x="496.3" y="219.3" text-anchor="start">−1</text>
<text class="label label-sm" x="599.7" y="219.3" text-anchor="end">1</text>
<text class="label label-sm" x="669.4" y="219.3" text-anchor="start">2</text>
</g>
</svg>
<figcaption><strong>A substitution comes with a domain.</strong> Left: 6x + √x − 1 = 0 becomes a quadratic in u = √x; the root u = −1/2 lies in the shaded impossible zone, so only u = 1/3 survives (x = 1/9). Right: u = 4 and u = 1 are both allowed for u = x², and each gives two x-values, so the quartic crosses the axis four times.</figcaption>
</figure>

### Step 9 — Line meets curve (the discriminant's most common disguise)

**In plain words:** at a meeting point, both equations are true at the same time. Substituting one into the other gives a quadratic, and the number of roots of that quadratic is the number of meeting points.

Given line $y=mx+c$ and curve $y=f(x)$:
1. Substitute the line's $y$ into the curve's equation (or vice versa).
2. Rearrange into the standard form $Ax^2+Bx+C=0$.
3. Compute $\Delta = B^2-4AC$.
4. $\Delta>0$: two intersection points. $\Delta=0$: the line is a **tangent**. $\Delta<0$: the line **does not meet** the curve.

This is exactly the same logic as Step 4 — you're just building the quadratic yourself first.

**Mini example:** for which $k$ is the line $y=2x+k$ a tangent to $y=x^2$? Substituting gives $x^2=2x+k$, so $x^2-2x-k=0$. For a tangent, $\Delta=0$: $(-2)^2-4(1)(-k)=4+4k=0$, so $k=-1$. The line touches the curve where $x^2-2x+1=0$, that is at $x=1$, the point $(1,1)$.

**The contact point.** For a tangent the quadratic has a repeated root, $x=-\dfrac{B}{2A}$. Substitute it into the *line* (easier than the curve) to get $y$.

**A horizontal line is the simplest case.** The line $y=k$ has gradient $0$. The number of solutions of $f(x)=k$ is the number of times this line meets the curve. Example: $y=x^2-6x+5$ has its vertex at $(3,-4)$. Rearrange $x^2-6x+5=k$ to $x^2-6x+(5-k)=0$. So $\Delta=36-4(5-k)=16+4k$.
- Two solutions when $k>-4$.
- One solution when $k=-4$ (the line just touches the vertex).
- No solutions when $k<-4$.

The height of the vertex decides it. A horizontal line meets a u-shaped curve twice only if it is above the vertex.

See Diagram B for the three positions of a line against a curve.

### Step 10 — Building a quadratic from given facts

**In plain words:** choose the form of the quadratic that makes each given fact into the easiest equation. Then use one more fact to find the last unknown number.

This is not a separate line of Cambridge's grid. It is the grid's skills turned around, and exam questions use it often. Each given fact points to a starting form:

| Given | Start from | Then |
|---|---|---|
| the vertex, or a maximum/minimum point, $(h,k)$ | $y=a(x-h)^2+k$ | one more point on the curve gives $a$ |
| the two roots $p$ and $q$ | $y=a(x-p)(x-q)$ | one more point on the curve gives $a$ |
| a line is a tangent to the curve | equate curve and line, then set $\Delta=0$ | solves for the unknown constant; the repeated root gives the contact point |
| three points on the curve | $y=ax^2+bx+c$ | three simultaneous equations in $a$, $b$, $c$ |

**Mini example (vertex and a point):** a curve has vertex $(2,-5)$ and passes through $(0,3)$. Start from $y=a(x-2)^2-5$. Substituting $(0,3)$ gives $3=4a-5$, so $a=2$ and $y=2(x-2)^2-5=2x^2-8x+3$. Every curve with this vertex has the axis $x=2$; only the steepness differs, and the extra point fixes it. See Diagram D.

**Mini example (a tangent fixes a constant):** find $d$ so that the line $y=2x-4$ is a tangent to $y=2x^2-8x+d$. Equating gives $2x^2-10x+(d+4)=0$, and $\Delta=100-8(d+4)=0$ gives $d=\dfrac{17}{2}$. The repeated root is $x=\dfrac{10}{4}=\dfrac52$, so the contact point is $\left(\dfrac52,\ 1\right)$ from the line, and the curve agrees: $2\left(\dfrac{25}{4}\right)-20+\dfrac{17}{2}=1$.

**Always finish by checking every given fact** in your final equation: the vertex, the point, the roots, the tangent. A slip in $a$ shows up immediately.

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
    B -->|"Looks quadratic but not directly in x (x⁴, √x, ∛x, tan x, sin x, 2^x ...)"| J["Substitute u = repeating expression, solve for u, check u is achievable, convert back to x"]
    B -->|"True (or false) for every real x"| K["Need a > 0 with Δ < 0, or complete the square and check the least value"]
    B -->|"Build the quadratic from given facts"| L["Choose the form that fits the facts, then find a (Step 10 and Diagram D)"]
```

<figure class="graph" id="fig-quad-method-map">
<svg viewBox="0 0 580 355" width="100%" role="img" aria-label="Graph of y = x squared minus 6x plus 5 with four numbered features: the roots at x = 1 and x = 5, the vertex (3, minus 4), a horizontal line y = minus 2 that meets the curve twice, and the shaded region below the axis between the roots.">
<g class="panel" data-frame="-1 7 -6 8 54 30 470 310">
<path class="axis" d="M54 207.1H524"/>
<path class="axis" d="M112.8 340V30"/>
<path class="axis-head" d="M531 207.1L521 202.6L521 211.6Z"/>
<path class="axis-head" d="M112.8 23L108.2 33L117.2 33Z"/>
<text class="label label-sm" x="528" y="227.1" text-anchor="end">x</text>
<text class="label label-sm" x="122.8" y="34">y</text>
<path class="tick" d="M171.5 203.6V210.6"/>
<text class="tick-num" x="171.5" y="225.1" text-anchor="middle">1</text>
<path class="tick" d="M406.5 203.6V210.6"/>
<text class="tick-num" x="406.5" y="225.1" text-anchor="middle">5</text>
<text class="tick-num" x="104.8" y="224.1" text-anchor="end">0</text>
<polygon class="shade" points="171.5,207.1 175.2,207.1 178.8,207.1 182.5,207.1 186.2,207.1 189.9,207.1 193.5,207.1 197.2,207.1 200.9,207.1 204.5,207.1 208.2,207.1 211.9,207.1 215.6,207.1 219.2,207.1 222.9,207.1 226.6,207.1 230.2,207.1 233.9,207.1 237.6,207.1 241.3,207.1 244.9,207.1 248.6,207.1 252.3,207.1 256,207.1 259.6,207.1 263.3,207.1 267,207.1 270.6,207.1 274.3,207.1 278,207.1 281.7,207.1 285.3,207.1 289,207.1 292.7,207.1 296.3,207.1 300,207.1 303.7,207.1 307.4,207.1 311,207.1 314.7,207.1 318.4,207.1 322,207.1 325.7,207.1 329.4,207.1 333.1,207.1 336.7,207.1 340.4,207.1 344.1,207.1 347.8,207.1 351.4,207.1 355.1,207.1 358.8,207.1 362.4,207.1 366.1,207.1 369.8,207.1 373.5,207.1 377.1,207.1 380.8,207.1 384.5,207.1 388.1,207.1 391.8,207.1 395.5,207.1 399.2,207.1 402.8,207.1 406.5,207.1 406.5,207.1 402.8,212.6 399.2,217.9 395.5,223 391.8,227.9 388.1,232.7 384.5,237.2 380.8,241.7 377.1,245.9 373.5,250 369.8,253.9 366.1,257.6 362.4,261.1 358.8,264.5 355.1,267.7 351.4,270.7 347.8,273.6 344.1,276.3 340.4,278.8 336.7,281.1 333.1,283.3 329.4,285.2 325.7,287.1 322,288.7 318.4,290.2 314.7,291.5 311,292.6 307.4,293.6 303.7,294.3 300,294.9 296.3,295.4 292.7,295.6 289,295.7 285.3,295.6 281.7,295.4 278,294.9 274.3,294.3 270.6,293.6 267,292.6 263.3,291.5 259.6,290.2 256,288.7 252.3,287.1 248.6,285.2 244.9,283.3 241.3,281.1 237.6,278.8 233.9,276.3 230.2,273.6 226.6,270.7 222.9,267.7 219.2,264.5 215.6,261.1 211.9,257.6 208.2,253.9 204.5,250 200.9,245.9 197.2,241.7 193.5,237.2 189.9,232.7 186.2,227.9 182.5,223 178.8,217.9 175.2,212.6 171.5,207.1"/>
<path class="curve-2" data-fn="line:0,-2" d="M54 251.4L56 251.4L57.9 251.4L59.9 251.4L61.8 251.4L63.8 251.4L65.8 251.4L67.7 251.4L69.7 251.4L71.6 251.4L73.6 251.4L75.5 251.4L77.5 251.4L79.5 251.4L81.4 251.4L83.4 251.4L85.3 251.4L87.3 251.4L89.2 251.4L91.2 251.4L93.2 251.4L95.1 251.4L97.1 251.4L99 251.4L101 251.4L103 251.4L104.9 251.4L106.9 251.4L108.8 251.4L110.8 251.4L112.8 251.4L114.7 251.4L116.7 251.4L118.6 251.4L120.6 251.4L122.5 251.4L124.5 251.4L126.5 251.4L128.4 251.4L130.4 251.4L132.3 251.4L134.3 251.4L136.2 251.4L138.2 251.4L140.2 251.4L142.1 251.4L144.1 251.4L146 251.4L148 251.4L150 251.4L151.9 251.4L153.9 251.4L155.8 251.4L157.8 251.4L159.8 251.4L161.7 251.4L163.7 251.4L165.6 251.4L167.6 251.4L169.5 251.4L171.5 251.4L173.5 251.4L175.4 251.4L177.4 251.4L179.3 251.4L181.3 251.4L183.2 251.4L185.2 251.4L187.2 251.4L189.1 251.4L191.1 251.4L193 251.4L195 251.4L197 251.4L198.9 251.4L200.9 251.4L202.8 251.4L204.8 251.4L206.8 251.4L208.7 251.4L210.7 251.4L212.6 251.4L214.6 251.4L216.5 251.4L218.5 251.4L220.5 251.4L222.4 251.4L224.4 251.4L226.3 251.4L228.3 251.4L230.2 251.4L232.2 251.4L234.2 251.4L236.1 251.4L238.1 251.4L240 251.4L242 251.4L244 251.4L245.9 251.4L247.9 251.4L249.8 251.4L251.8 251.4L253.8 251.4L255.7 251.4L257.7 251.4L259.6 251.4L261.6 251.4L263.5 251.4L265.5 251.4L267.5 251.4L269.4 251.4L271.4 251.4L273.3 251.4L275.3 251.4L277.2 251.4L279.2 251.4L281.2 251.4L283.1 251.4L285.1 251.4L287 251.4L289 251.4L291 251.4L292.9 251.4L294.9 251.4L296.8 251.4L298.8 251.4L300.8 251.4L302.7 251.4L304.7 251.4L306.6 251.4L308.6 251.4L310.5 251.4L312.5 251.4L314.5 251.4L316.4 251.4L318.4 251.4L320.3 251.4L322.3 251.4L324.2 251.4L326.2 251.4L328.2 251.4L330.1 251.4L332.1 251.4L334 251.4L336 251.4L338 251.4L339.9 251.4L341.9 251.4L343.8 251.4L345.8 251.4L347.8 251.4L349.7 251.4L351.7 251.4L353.6 251.4L355.6 251.4L357.5 251.4L359.5 251.4L361.5 251.4L363.4 251.4L365.4 251.4L367.3 251.4L369.3 251.4L371.2 251.4L373.2 251.4L375.2 251.4L377.1 251.4L379.1 251.4L381 251.4L383 251.4L385 251.4L386.9 251.4L388.9 251.4L390.8 251.4L392.8 251.4L394.8 251.4L396.7 251.4L398.7 251.4L400.6 251.4L402.6 251.4L404.5 251.4L406.5 251.4L408.5 251.4L410.4 251.4L412.4 251.4L414.3 251.4L416.3 251.4L418.2 251.4L420.2 251.4L422.2 251.4L424.1 251.4L426.1 251.4L428 251.4L430 251.4L432 251.4L433.9 251.4L435.9 251.4L437.8 251.4L439.8 251.4L441.8 251.4L443.7 251.4L445.7 251.4L447.6 251.4L449.6 251.4L451.5 251.4L453.5 251.4L455.5 251.4L457.4 251.4L459.4 251.4L461.3 251.4L463.3 251.4L465.2 251.4L467.2 251.4L469.2 251.4L471.1 251.4L473.1 251.4L475 251.4L477 251.4L479 251.4L480.9 251.4L482.9 251.4L484.8 251.4L486.8 251.4L488.8 251.4L490.7 251.4L492.7 251.4L494.6 251.4L496.6 251.4L498.5 251.4L500.5 251.4L502.5 251.4L504.4 251.4L506.4 251.4L508.3 251.4L510.3 251.4L512.2 251.4L514.2 251.4L516.2 251.4L518.1 251.4L520.1 251.4L522 251.4L524 251.4"/>
<path class="curve" data-fn="poly:1,-6,5" d="M85.5 30Q289 561.4 492.5 30"/>
<circle class="point" data-id="root-left" cx="171.5" cy="207.1" r="4.6"/>
<circle class="point" data-id="root-right" cx="406.5" cy="207.1" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="289" cy="295.7" r="4.6"/>
<circle class="point" data-id="hit-left" cx="205.9" cy="251.4" r="4.6"/>
<circle class="point" data-id="hit-right" cx="372.1" cy="251.4" r="4.6"/>
<circle class="tag" cx="154.5" cy="194.1" r="9.5"/><text class="tag-num" x="154.5" y="198.7" text-anchor="middle">1</text>
<circle class="tag" cx="423.5" cy="194.1" r="9.5"/><text class="tag-num" x="423.5" y="198.7" text-anchor="middle">1</text>
<circle class="tag" cx="289" cy="321.7" r="9.5"/><text class="tag-num" x="289" y="326.3" text-anchor="middle">2</text>
<circle class="tag" cx="510" cy="236.4" r="9.5"/><text class="tag-num" x="510" y="241" text-anchor="middle">3</text>
<circle class="tag" cx="289" cy="229.3" r="9.5"/><text class="tag-num" x="289" y="233.9" text-anchor="middle">4</text>
<text class="label label-sm" x="303" y="321.7" text-anchor="start">(3, −4)</text>
<text class="label label-sm" x="520" y="28" text-anchor="end">y = x² − 6x + 5</text>
</g>
</svg>
<figcaption><strong>One curve, four questions.</strong> <ol class="graph-key"><li>Where does it cross the x-axis? Solve = 0: factorise or use the formula.</li><li>What is the least value, and where? Complete the square.</li><li>Does a line meet it, and how often? Substitute, then read the discriminant.</li><li>Where is it below the axis? Find the roots, sketch, read the shaded region.</li></ol></figcaption>
</figure>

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

<figure class="graph graph--wide" id="fig-quad-line-vs-curve">
<svg viewBox="0 0 740 388" width="100%" role="img" aria-label="The parabola y = x squared with the line y = 2x + k for three values of k. For k = 1 the line cuts the curve at two points; for k = minus 1 it touches at the single point (1, 1); for k = minus 3 it misses the curve.">
<path class="curve" d="M40 24H68"/>
<text class="label label-sm" x="76" y="29" text-anchor="start">y = x²</text>
<path class="curve-2" d="M160 24H188"/>
<text class="label label-sm" x="196" y="29" text-anchor="start">y = 2x + k</text>
<g class="panel" data-frame="-2 3.2 -4 9 40 78 200 215">
<text class="panel-title" x="140" y="66" text-anchor="middle">k = 1: line cuts the curve</text>
<path class="axis" d="M40 226.8H240"/>
<path class="axis" d="M116.9 293V78"/>
<path class="axis-head" d="M247 226.8L237 222.3L237 231.3Z"/>
<path class="axis-head" d="M116.9 71L112.4 81L121.4 81Z"/>
<text class="label label-sm" x="244" y="246.8" text-anchor="end">x</text>
<text class="label label-sm" x="126.9" y="82">y</text>
<text class="tick-num" x="108.9" y="243.8" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M40 160.7Q136.2 326.1 232.3 78"/>
<path class="curve-2" data-fn="line:2,1" d="M40 276.5L40.8 275.7L41.7 275L42.5 274.3L43.3 273.6L44.2 272.9L45 272.2L45.8 271.4L46.7 270.7L47.5 270L48.3 269.3L49.2 268.6L50 267.9L50.8 267.1L51.7 266.4L52.5 265.7L53.3 265L54.2 264.3L55 263.6L55.8 262.8L56.7 262.1L57.5 261.4L58.3 260.7L59.2 260L60 259.3L60.8 258.5L61.7 257.8L62.5 257.1L63.3 256.4L64.2 255.7L65 255L65.8 254.2L66.7 253.5L67.5 252.8L68.3 252.1L69.2 251.4L70 250.7L70.8 249.9L71.7 249.2L72.5 248.5L73.3 247.8L74.2 247.1L75 246.4L75.8 245.6L76.7 244.9L77.5 244.2L78.3 243.5L79.2 242.8L80 242.1L80.8 241.3L81.7 240.6L82.5 239.9L83.3 239.2L84.2 238.5L85 237.8L85.8 237L86.7 236.3L87.5 235.6L88.3 234.9L89.2 234.2L90 233.5L90.8 232.7L91.7 232L92.5 231.3L93.3 230.6L94.2 229.9L95 229.2L95.8 228.4L96.7 227.7L97.5 227L98.3 226.3L99.2 225.6L100 224.9L100.8 224.1L101.7 223.4L102.5 222.7L103.3 222L104.2 221.3L105 220.6L105.8 219.8L106.7 219.1L107.5 218.4L108.3 217.7L109.2 217L110 216.3L110.8 215.5L111.7 214.8L112.5 214.1L113.3 213.4L114.2 212.7L115 212L115.8 211.2L116.7 210.5L117.5 209.8L118.3 209.1L119.2 208.4L120 207.7L120.8 206.9L121.7 206.2L122.5 205.5L123.3 204.8L124.2 204.1L125 203.4L125.8 202.6L126.7 201.9L127.5 201.2L128.3 200.5L129.2 199.8L130 199.1L130.8 198.3L131.7 197.6L132.5 196.9L133.3 196.2L134.2 195.5L135 194.8L135.8 194L136.7 193.3L137.5 192.6L138.3 191.9L139.2 191.2L140 190.5L140.8 189.7L141.7 189L142.5 188.3L143.3 187.6L144.2 186.9L145 186.2L145.8 185.4L146.7 184.7L147.5 184L148.3 183.3L149.2 182.6L150 181.9L150.8 181.1L151.7 180.4L152.5 179.7L153.3 179L154.2 178.3L155 177.6L155.8 176.8L156.7 176.1L157.5 175.4L158.3 174.7L159.2 174L160 173.3L160.8 172.5L161.7 171.8L162.5 171.1L163.3 170.4L164.2 169.7L165 169L165.8 168.2L166.7 167.5L167.5 166.8L168.3 166.1L169.2 165.4L170 164.7L170.8 163.9L171.7 163.2L172.5 162.5L173.3 161.8L174.2 161.1L175 160.4L175.8 159.6L176.7 158.9L177.5 158.2L178.3 157.5L179.2 156.8L180 156.1L180.8 155.3L181.7 154.6L182.5 153.9L183.3 153.2L184.2 152.5L185 151.8L185.8 151L186.7 150.3L187.5 149.6L188.3 148.9L189.2 148.2L190 147.5L190.8 146.7L191.7 146L192.5 145.3L193.3 144.6L194.2 143.9L195 143.2L195.8 142.4L196.7 141.7L197.5 141L198.3 140.3L199.2 139.6L200 138.9L200.8 138.1L201.7 137.4L202.5 136.7L203.3 136L204.2 135.3L205 134.6L205.8 133.8L206.7 133.1L207.5 132.4L208.3 131.7L209.2 131L210 130.3L210.8 129.5L211.7 128.8L212.5 128.1L213.3 127.4L214.2 126.7L215 126L215.8 125.2L216.7 124.5L217.5 123.8L218.3 123.1L219.2 122.4L220 121.7L220.8 120.9L221.7 120.2L222.5 119.5L223.3 118.8L224.2 118.1L225 117.4L225.8 116.6L226.7 115.9L227.5 115.2L228.3 114.5L229.2 113.8L230 113.1L230.8 112.3L231.7 111.6L232.5 110.9L233.3 110.2L234.2 109.5L235 108.8L235.8 108L236.7 107.3L237.5 106.6L238.3 105.9L239.2 105.2L240 104.5"/>
<circle class="point-key" data-id="A" cx="101" cy="224" r="4.6"/>
<circle class="point-key" data-id="B" cx="209.8" cy="130.5" r="4.6"/>
<text class="label" x="140" y="327" text-anchor="middle">x² − 2x − 1 = 0</text>
<text class="label label-sm label-work" x="140" y="347" text-anchor="middle">Δ = 8 &gt; 0</text>
<text class="label label-sm" x="140" y="367" text-anchor="middle">two points, x = 1 ± √2</text>
</g>
<g class="panel" data-frame="-2 3.2 -4 9 270 78 200 215">
<text class="panel-title" x="370" y="66" text-anchor="middle">k = −1: line is a tangent</text>
<path class="axis" d="M270 226.8H470"/>
<path class="axis" d="M346.9 293V78"/>
<path class="axis-head" d="M477 226.8L467 222.3L467 231.3Z"/>
<path class="axis-head" d="M346.9 71L342.4 81L351.4 81Z"/>
<text class="label label-sm" x="474" y="246.8" text-anchor="end">x</text>
<text class="label label-sm" x="356.9" y="82">y</text>
<text class="tick-num" x="338.9" y="243.8" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M270 160.7Q366.2 326.1 462.3 78"/>
<path class="curve-2" data-fn="line:2,-1" d="M289.2 293L290 292.3L290.8 291.6L291.7 290.9L292.5 290.2L293.3 289.5L294.2 288.8L295 288L295.8 287.3L296.7 286.6L297.5 285.9L298.3 285.2L299.2 284.5L300 283.7L300.8 283L301.7 282.3L302.5 281.6L303.3 280.9L304.2 280.2L305 279.4L305.8 278.7L306.7 278L307.5 277.3L308.3 276.6L309.2 275.9L310 275.1L310.8 274.4L311.7 273.7L312.5 273L313.3 272.3L314.2 271.6L315 270.8L315.8 270.1L316.7 269.4L317.5 268.7L318.3 268L319.2 267.3L320 266.5L320.8 265.8L321.7 265.1L322.5 264.4L323.3 263.7L324.2 263L325 262.2L325.8 261.5L326.7 260.8L327.5 260.1L328.3 259.4L329.2 258.7L330 257.9L330.8 257.2L331.7 256.5L332.5 255.8L333.3 255.1L334.2 254.4L335 253.6L335.8 252.9L336.7 252.2L337.5 251.5L338.3 250.8L339.2 250.1L340 249.3L340.8 248.6L341.7 247.9L342.5 247.2L343.3 246.5L344.2 245.8L345 245L345.8 244.3L346.7 243.6L347.5 242.9L348.3 242.2L349.2 241.5L350 240.7L350.8 240L351.7 239.3L352.5 238.6L353.3 237.9L354.2 237.2L355 236.4L355.8 235.7L356.7 235L357.5 234.3L358.3 233.6L359.2 232.9L360 232.1L360.8 231.4L361.7 230.7L362.5 230L363.3 229.3L364.2 228.6L365 227.8L365.8 227.1L366.7 226.4L367.5 225.7L368.3 225L369.2 224.3L370 223.5L370.8 222.8L371.7 222.1L372.5 221.4L373.3 220.7L374.2 220L375 219.2L375.8 218.5L376.7 217.8L377.5 217.1L378.3 216.4L379.2 215.7L380 214.9L380.8 214.2L381.7 213.5L382.5 212.8L383.3 212.1L384.2 211.4L385 210.6L385.8 209.9L386.7 209.2L387.5 208.5L388.3 207.8L389.2 207.1L390 206.3L390.8 205.6L391.7 204.9L392.5 204.2L393.3 203.5L394.2 202.8L395 202L395.8 201.3L396.7 200.6L397.5 199.9L398.3 199.2L399.2 198.5L400 197.7L400.8 197L401.7 196.3L402.5 195.6L403.3 194.9L404.2 194.2L405 193.4L405.8 192.7L406.7 192L407.5 191.3L408.3 190.6L409.2 189.9L410 189.1L410.8 188.4L411.7 187.7L412.5 187L413.3 186.3L414.2 185.6L415 184.8L415.8 184.1L416.7 183.4L417.5 182.7L418.3 182L419.2 181.3L420 180.5L420.8 179.8L421.7 179.1L422.5 178.4L423.3 177.7L424.2 177L425 176.2L425.8 175.5L426.7 174.8L427.5 174.1L428.3 173.4L429.2 172.7L430 171.9L430.8 171.2L431.7 170.5L432.5 169.8L433.3 169.1L434.2 168.4L435 167.6L435.8 166.9L436.7 166.2L437.5 165.5L438.3 164.8L439.2 164.1L440 163.3L440.8 162.6L441.7 161.9L442.5 161.2L443.3 160.5L444.2 159.8L445 159L445.8 158.3L446.7 157.6L447.5 156.9L448.3 156.2L449.2 155.5L450 154.7L450.8 154L451.7 153.3L452.5 152.6L453.3 151.9L454.2 151.2L455 150.4L455.8 149.7L456.7 149L457.5 148.3L458.3 147.6L459.2 146.9L460 146.1L460.8 145.4L461.7 144.7L462.5 144L463.3 143.3L464.2 142.6L465 141.8L465.8 141.1L466.7 140.4L467.5 139.7L468.3 139L469.2 138.3L470 137.5"/>
<circle class="point-key" data-id="tangent" cx="385.4" cy="210.3" r="4.6"/>
<text class="label" x="370" y="327" text-anchor="middle">x² − 2x + 1 = 0</text>
<text class="label label-sm label-work" x="370" y="347" text-anchor="middle">Δ = 0</text>
<text class="label label-sm" x="370" y="367" text-anchor="middle">one point, x = 1</text>
</g>
<g class="panel" data-frame="-2 3.2 -4 9 500 78 200 215">
<text class="panel-title" x="600" y="66" text-anchor="middle">k = −3: line misses</text>
<path class="axis" d="M500 226.8H700"/>
<path class="axis" d="M576.9 293V78"/>
<path class="axis-head" d="M707 226.8L697 222.3L697 231.3Z"/>
<path class="axis-head" d="M576.9 71L572.4 81L581.4 81Z"/>
<text class="label label-sm" x="704" y="246.8" text-anchor="end">x</text>
<text class="label label-sm" x="586.9" y="82">y</text>
<text class="tick-num" x="568.9" y="243.8" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M500 160.7Q596.2 326.1 692.3 78"/>
<path class="curve-2" data-fn="line:2,-3" d="M557.7 293L558.3 292.4L559.2 291.7L560 291L560.8 290.3L561.7 289.6L562.5 288.9L563.3 288.1L564.2 287.4L565 286.7L565.8 286L566.7 285.3L567.5 284.6L568.3 283.8L569.2 283.1L570 282.4L570.8 281.7L571.7 281L572.5 280.3L573.3 279.5L574.2 278.8L575 278.1L575.8 277.4L576.7 276.7L577.5 276L578.3 275.2L579.2 274.5L580 273.8L580.8 273.1L581.7 272.4L582.5 271.7L583.3 270.9L584.2 270.2L585 269.5L585.8 268.8L586.7 268.1L587.5 267.4L588.3 266.6L589.2 265.9L590 265.2L590.8 264.5L591.7 263.8L592.5 263.1L593.3 262.3L594.2 261.6L595 260.9L595.8 260.2L596.7 259.5L597.5 258.8L598.3 258L599.2 257.3L600 256.6L600.8 255.9L601.7 255.2L602.5 254.5L603.3 253.7L604.2 253L605 252.3L605.8 251.6L606.7 250.9L607.5 250.2L608.3 249.4L609.2 248.7L610 248L610.8 247.3L611.7 246.6L612.5 245.9L613.3 245.1L614.2 244.4L615 243.7L615.8 243L616.7 242.3L617.5 241.6L618.3 240.8L619.2 240.1L620 239.4L620.8 238.7L621.7 238L622.5 237.3L623.3 236.5L624.2 235.8L625 235.1L625.8 234.4L626.7 233.7L627.5 233L628.3 232.2L629.2 231.5L630 230.8L630.8 230.1L631.7 229.4L632.5 228.7L633.3 227.9L634.2 227.2L635 226.5L635.8 225.8L636.7 225.1L637.5 224.4L638.3 223.6L639.2 222.9L640 222.2L640.8 221.5L641.7 220.8L642.5 220.1L643.3 219.3L644.2 218.6L645 217.9L645.8 217.2L646.7 216.5L647.5 215.8L648.3 215L649.2 214.3L650 213.6L650.8 212.9L651.7 212.2L652.5 211.5L653.3 210.7L654.2 210L655 209.3L655.8 208.6L656.7 207.9L657.5 207.2L658.3 206.4L659.2 205.7L660 205L660.8 204.3L661.7 203.6L662.5 202.9L663.3 202.1L664.2 201.4L665 200.7L665.8 200L666.7 199.3L667.5 198.6L668.3 197.8L669.2 197.1L670 196.4L670.8 195.7L671.7 195L672.5 194.3L673.3 193.5L674.2 192.8L675 192.1L675.8 191.4L676.7 190.7L677.5 190L678.3 189.2L679.2 188.5L680 187.8L680.8 187.1L681.7 186.4L682.5 185.7L683.3 184.9L684.2 184.2L685 183.5L685.8 182.8L686.7 182.1L687.5 181.4L688.3 180.6L689.2 179.9L690 179.2L690.8 178.5L691.7 177.8L692.5 177.1L693.3 176.3L694.2 175.6L695 174.9L695.8 174.2L696.7 173.5L697.5 172.8L698.3 172L699.2 171.3L700 170.6"/>
<text class="label" x="600" y="327" text-anchor="middle">x² − 2x + 3 = 0</text>
<text class="label label-sm label-work" x="600" y="347" text-anchor="middle">Δ = −8 &lt; 0</text>
<text class="label label-sm" x="600" y="367" text-anchor="middle">no point</text>
</g>
</svg>
<figcaption><strong>Substituting the line gives the quadratic whose roots are the meeting points.</strong> Moving the line down (k getting smaller) takes it from cutting, through the tangent position, to missing. The discriminant of x² − 2x − k = 0 is 4 + 4k, which is zero exactly at the tangent, k = −1.</figcaption>
</figure>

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

<figure class="graph graph--wide" id="fig-quad-strict">
<svg viewBox="0 0 730 372" width="100%" role="img" aria-label="The parabola y = x squared minus 5x plus 6, roots 2 and 3. Left: the parts above the x-axis, x less than 2 or x greater than 3, with open circles at the roots. Right: the small dip below the axis between 2 and 3, with filled circles at the roots.">
<g class="panel" data-frame="0.5 4.5 -1 4 50 56 280 200">
<text class="panel-title" x="190" y="44" text-anchor="middle">x² − 5x + 6 &gt; 0</text>
<path class="axis" d="M50 216H330"/>
<path class="axis" d="M50 256V56"/>
<path class="axis-head" d="M337 216L327 211.5L327 220.5Z"/>
<path class="axis-head" d="M50 49L45.5 59L54.5 59Z"/>
<text class="label label-sm" x="334" y="236" text-anchor="end">x</text>
<text class="label label-sm" x="60" y="60">y</text>
<path class="tick" d="M85 212.5V219.5"/>
<text class="tick-num" x="85" y="234" text-anchor="middle">1</text>
<path class="tick" d="M155 212.5V219.5"/>
<text class="tick-num" x="155" y="234" text-anchor="middle">2</text>
<path class="tick" d="M225 212.5V219.5"/>
<text class="tick-num" x="225" y="234" text-anchor="middle">3</text>
<path class="tick" d="M295 212.5V219.5"/>
<text class="tick-num" x="295" y="234" text-anchor="middle">4</text>
<polygon class="shade" points="50,66 51.6,69.7 53.3,73.4 54.9,77.1 56.6,80.6 58.2,84.2 59.8,87.7 61.5,91.2 63.1,94.6 64.8,98 66.4,101.3 68,104.6 69.7,107.8 71.3,111 73,114.2 74.6,117.3 76.2,120.4 77.9,123.4 79.5,126.4 81.2,129.3 82.8,132.2 84.5,135.1 86.1,137.9 87.7,140.6 89.4,143.3 91,146 92.7,148.6 94.3,151.2 95.9,153.8 97.6,156.3 99.2,158.7 100.9,161.1 102.5,163.5 104.1,165.8 105.8,168.1 107.4,170.3 109.1,172.5 110.7,174.7 112.3,176.8 114,178.8 115.6,180.8 117.3,182.8 118.9,184.7 120.5,186.6 122.2,188.5 123.8,190.3 125.5,192 127.1,193.7 128.8,195.4 130.4,197 132,198.6 133.7,200.1 135.3,201.6 137,203 138.6,204.4 140.2,205.8 141.9,207.1 143.5,208.4 145.2,209.6 146.8,210.8 148.4,211.9 150.1,213 151.7,214 153.4,215 155,216 155,216 153.4,216 151.7,216 150.1,216 148.4,216 146.8,216 145.2,216 143.5,216 141.9,216 140.2,216 138.6,216 137,216 135.3,216 133.7,216 132,216 130.4,216 128.8,216 127.1,216 125.5,216 123.8,216 122.2,216 120.5,216 118.9,216 117.3,216 115.6,216 114,216 112.3,216 110.7,216 109.1,216 107.4,216 105.8,216 104.1,216 102.5,216 100.9,216 99.2,216 97.6,216 95.9,216 94.3,216 92.7,216 91,216 89.4,216 87.7,216 86.1,216 84.5,216 82.8,216 81.2,216 79.5,216 77.9,216 76.2,216 74.6,216 73,216 71.3,216 69.7,216 68,216 66.4,216 64.8,216 63.1,216 61.5,216 59.8,216 58.2,216 56.6,216 54.9,216 53.3,216 51.6,216 50,216"/>
<polygon class="shade" points="225,216 226.6,215 228.3,214 229.9,213 231.6,211.9 233.2,210.8 234.8,209.6 236.5,208.4 238.1,207.1 239.8,205.8 241.4,204.4 243,203 244.7,201.6 246.3,200.1 248,198.6 249.6,197 251.2,195.4 252.9,193.7 254.5,192 256.2,190.3 257.8,188.5 259.5,186.6 261.1,184.7 262.7,182.8 264.4,180.8 266,178.8 267.7,176.8 269.3,174.7 270.9,172.5 272.6,170.3 274.2,168.1 275.9,165.8 277.5,163.5 279.1,161.1 280.8,158.7 282.4,156.3 284.1,153.8 285.7,151.2 287.3,148.6 289,146 290.6,143.3 292.3,140.6 293.9,137.9 295.5,135.1 297.2,132.2 298.8,129.3 300.5,126.4 302.1,123.4 303.8,120.4 305.4,117.3 307,114.2 308.7,111 310.3,107.8 312,104.6 313.6,101.3 315.2,98 316.9,94.6 318.5,91.2 320.2,87.7 321.8,84.2 323.4,80.6 325.1,77.1 326.7,73.4 328.4,69.7 330,66 330,216 328.4,216 326.7,216 325.1,216 323.4,216 321.8,216 320.2,216 318.5,216 316.9,216 315.2,216 313.6,216 312,216 310.3,216 308.7,216 307,216 305.4,216 303.8,216 302.1,216 300.5,216 298.8,216 297.2,216 295.5,216 293.9,216 292.3,216 290.6,216 289,216 287.3,216 285.7,216 284.1,216 282.4,216 280.8,216 279.1,216 277.5,216 275.9,216 274.2,216 272.6,216 270.9,216 269.3,216 267.7,216 266,216 264.4,216 262.7,216 261.1,216 259.5,216 257.8,216 256.2,216 254.5,216 252.9,216 251.2,216 249.6,216 248,216 246.3,216 244.7,216 243,216 241.4,216 239.8,216 238.1,216 236.5,216 234.8,216 233.2,216 231.6,216 229.9,216 228.3,216 226.6,216 225,216"/>
<path class="solution" d="M50 216L155 216"/>
<path class="solution" d="M225 216L330 216"/>
<path class="curve" data-fn="poly:1,-5,6" d="M50 66Q190 386 330 66"/>
<circle class="point-open" data-id="root-left" cx="155" cy="216" r="4.6"/>
<circle class="point-open" data-id="root-right" cx="225" cy="216" r="4.6"/>
<text class="label label-set" x="190" y="302" text-anchor="middle">x &lt; 2  or  x &gt; 3</text>
<text class="label label-sm" x="190" y="324" text-anchor="middle">open circles: roots excluded</text>
</g>
<g class="panel" data-frame="0.5 4.5 -1 4 400 56 280 200">
<text class="panel-title" x="540" y="44" text-anchor="middle">x² − 5x + 6 ≤ 0</text>
<path class="axis" d="M400 216H680"/>
<path class="axis" d="M400 256V56"/>
<path class="axis-head" d="M687 216L677 211.5L677 220.5Z"/>
<path class="axis-head" d="M400 49L395.5 59L404.5 59Z"/>
<text class="label label-sm" x="684" y="236" text-anchor="end">x</text>
<text class="label label-sm" x="410" y="60">y</text>
<path class="tick" d="M435 212.5V219.5"/>
<text class="tick-num" x="435" y="234" text-anchor="middle">1</text>
<path class="tick" d="M505 212.5V219.5"/>
<text class="tick-num" x="505" y="234" text-anchor="middle">2</text>
<path class="tick" d="M575 212.5V219.5"/>
<text class="tick-num" x="575" y="234" text-anchor="middle">3</text>
<path class="tick" d="M645 212.5V219.5"/>
<text class="tick-num" x="645" y="234" text-anchor="middle">4</text>
<polygon class="shade-2" points="505,216 506.1,216 507.2,216 508.3,216 509.4,216 510.5,216 511.6,216 512.7,216 513.8,216 514.8,216 515.9,216 517,216 518.1,216 519.2,216 520.3,216 521.4,216 522.5,216 523.6,216 524.7,216 525.8,216 526.9,216 528,216 529.1,216 530.2,216 531.2,216 532.3,216 533.4,216 534.5,216 535.6,216 536.7,216 537.8,216 538.9,216 540,216 541.1,216 542.2,216 543.3,216 544.4,216 545.5,216 546.6,216 547.7,216 548.8,216 549.8,216 550.9,216 552,216 553.1,216 554.2,216 555.3,216 556.4,216 557.5,216 558.6,216 559.7,216 560.8,216 561.9,216 563,216 564.1,216 565.2,216 566.2,216 567.3,216 568.4,216 569.5,216 570.6,216 571.7,216 572.8,216 573.9,216 575,216 575,216 573.9,216.6 572.8,217.2 571.7,217.8 570.6,218.3 569.5,218.9 568.4,219.4 567.3,219.9 566.2,220.4 565.2,220.8 564.1,221.3 563,221.7 561.9,222.1 560.8,222.5 559.7,222.8 558.6,223.2 557.5,223.5 556.4,223.8 555.3,224.1 554.2,224.3 553.1,224.6 552,224.8 550.9,225 549.8,225.2 548.8,225.4 547.7,225.5 546.6,225.6 545.5,225.8 544.4,225.8 543.3,225.9 542.2,226 541.1,226 540,226 538.9,226 537.8,226 536.7,225.9 535.6,225.8 534.5,225.8 533.4,225.6 532.3,225.5 531.2,225.4 530.2,225.2 529.1,225 528,224.8 526.9,224.6 525.8,224.3 524.7,224.1 523.6,223.8 522.5,223.5 521.4,223.2 520.3,222.8 519.2,222.5 518.1,222.1 517,221.7 515.9,221.3 514.8,220.8 513.8,220.4 512.7,219.9 511.6,219.4 510.5,218.9 509.4,218.3 508.3,217.8 507.2,217.2 506.1,216.6 505,216"/>
<path class="solution" d="M505 216L575 216"/>
<path class="curve" data-fn="poly:1,-5,6" d="M400 66Q540 386 680 66"/>
<circle class="point" data-id="root-left" cx="505" cy="216" r="4.6"/>
<circle class="point" data-id="root-right" cx="575" cy="216" r="4.6"/>
<text class="label label-set" x="540" y="302" text-anchor="middle">2 ≤ x ≤ 3</text>
<text class="label label-sm" x="540" y="324" text-anchor="middle">filled circles: roots included</text>
</g>
</svg>
<figcaption><strong>The sketch gives the answer, the inequality sign gives the endpoints.</strong> “> 0” asks for the curve above the axis and excludes the roots; “≤ 0” asks for the curve on or below the axis and includes them. Write the answer as a range, not as the roots alone.</figcaption>
</figure>

**D — Building a quadratic from given facts**

```mermaid
flowchart TD
    A[A quadratic has to be built from facts you are given] --> B{Which fact are you given?}
    B -->|"A vertex, or a maximum or minimum point (h, k)"| C["Write y = a(x − h)² + k, then substitute one more point to find a"]
    B -->|"The two roots p and q"| D["Write y = a(x − p)(x − q), then substitute one more point to find a"]
    B -->|"A line is a tangent to the curve"| E["Equate curve and line, set the discriminant = 0, solve for the unknown constant"]
    C --> H["Check every given fact against the finished equation"]
    D --> H
    E --> H
```

<figure class="graph" id="fig-quad-reconstruct">
<svg viewBox="0 0 580 392" width="100%" role="img" aria-label="Three parabolas y = a times (x minus 2) squared minus 5, all with vertex (2, minus 5). Only the one with a = 2 passes through the given point (0, 3), and so through its mirror image (4, 3).">
<g class="panel" data-frame="-1 5 -7 10 54 58 470 290">
<path class="axis" d="M54 228.6H524"/>
<path class="axis" d="M132.3 348V58"/>
<path class="axis-head" d="M531 228.6L521 224.1L521 233.1Z"/>
<path class="axis-head" d="M132.3 51L127.8 61L136.8 61Z"/>
<text class="label label-sm" x="528" y="248.6" text-anchor="end">x</text>
<text class="label label-sm" x="142.3" y="62">y</text>
<path class="tick" d="M210.7 225.1V232.1"/>
<text class="tick-num" x="210.7" y="246.6" text-anchor="middle">1</text>
<path class="tick" d="M367.3 225.1V232.1"/>
<text class="tick-num" x="367.3" y="246.6" text-anchor="middle">3</text>
<path class="tick" d="M445.7 225.1V232.1"/>
<text class="tick-num" x="445.7" y="246.6" text-anchor="middle">4</text>
<text class="tick-num" x="124.3" y="245.6" text-anchor="end">0</text>
<path class="guide" d="M289 348L289 58"/>
<path class="guide" d="M132.3 177.4L445.7 177.4"/>
<path class="curve-2" data-fn="poly:1,-4,-1" d="M54 160.4Q289 467.4 524 160.4"/>
<path class="curve-3" data-fn="poly:3,-12,7" d="M113.8 58Q289 569.8 464.2 58"/>
<path class="curve" data-fn="poly:2,-8,3" d="M74.5 58Q289 569.8 503.5 58"/>
<circle class="point-key" data-id="vertex" cx="289" cy="313.9" r="4.6"/>
<circle class="point-key" data-id="given" cx="132.3" cy="177.4" r="4.6"/>
<circle class="point-open" data-id="mirror" cx="445.7" cy="177.4" r="4.6"/>
<text class="label label-work" x="289" y="339.9" text-anchor="middle">vertex (2, −5)</text>
<text class="label" x="121.3" y="182.4" text-anchor="end">given point (0, 3)</text>
<text class="label label-sm" x="298" y="56" text-anchor="start">axis x = 2</text>
</g>
<path class="curve-2" d="M54 22H82"/>
<text class="label label-sm" x="90" y="27" text-anchor="start">a = 1: too wide</text>
<path class="curve" d="M214 22H242"/>
<text class="label label-sm" x="250" y="27" text-anchor="start">a = 2: fits</text>
<path class="curve-3" d="M364 22H392"/>
<text class="label label-sm" x="400" y="27" text-anchor="start">a = 3: too narrow</text>
</svg>
<figcaption><strong>The vertex fixes where the curve sits; one more point fixes how steep it is.</strong> Substituting (0, 3) into y = a(x − 2)² − 5 gives 3 = 4a − 5, so a = 2. The open circle, (4, 3), is the given point's mirror image across the axis, so the curve passes through it too.</figcaption>
</figure>

---

## Worked examples

*Exam codes:* a code such as 9709/13/M/J/21 means syllabus 9709, paper 13, the May/June exams, 2021. O/N means October/November, and F/M means February/March.

### Example 1 — Completing the square to find a range

*Find the range of values taken by $f(x)=x^2+6x-10$ for all real $x$.*

**Workflow:** Step 2 (complete the square) → read off the vertex → state the range.

$$x^2+6x-10 = (x+3)^2 - 9 - 10 = (x+3)^2-19$$

Since $(x+3)^2 \geq 0$ for all real $x$, the least value of $f(x)$ is $-19$, occurring at $x=-3$. So $f(x) \geq -19$.

*(Modelled on 9709/13/M/J/24: find the range by completing the square.)*

### Example 2 — Comparing two completed squares

*Express $f(x)=x^2-2x+5$ and $g(x)=x^2+4x+13$ in completed square form, then express $g(x)$ in the form $f(x)+p x+q$.*

$$f(x) = (x-1)^2+4 \qquad g(x)=(x+2)^2+9$$

To write $g(x)$ in terms of $f(x)$: $g(x)-f(x) = (x^2+4x+13)-(x^2-2x+5) = 6x+8$, so $g(x)=f(x)+6x+8$.

*(Modelled on 9709/13/M/J/21: compare two quadratics.)*

### Example 3 — Line meets curve (discriminant condition on a parameter)

*Find the set of values of $m$ for which the line $y=mx-3$ and the curve $y=2x^2+5$ do not meet.*

**Workflow:** Diagram B above.

Substitute: $mx-3 = 2x^2+5 \implies 2x^2-mx+8=0$.

For the line **not** to meet the curve, this quadratic must have **no real roots**, that is, $\Delta<0$:
$$\Delta = (-m)^2-4(2)(8) = m^2-64$$
$$m^2-64<0 \implies m^2<64 \implies -8<m<8$$

*(Modelled on 9709/11/O/N/20 Q1: does a line meet a curve?)*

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

### Example 9 — Hidden quadratic with a cube root (a root of $u$ that survives)

*Solve $x^{2/3}-2x^{1/3}-8=0$, using real cube roots.*

**Workflow:** Step 8, then the domain check.

Let $u=x^{1/3}$, so $x^{2/3}=u^2$ and $x=u^3$. Then $u^2-2u-8=0$, so $(u-4)(u+2)=0$ and $u=4$ or $u=-2$.

**Domain check:** a real cube root can be negative (unlike $\sqrt{x}$ in Example 6), so **both** values of $u$ are allowed.

- $u=4 \implies x=4^3=64$
- $u=-2 \implies x=(-2)^3=-8$

**Check:** at $x=-8$, $(-8)^{1/3}=-2$ and $(-8)^{2/3}=4$, so $4+4-8=0$ ✓. At $x=64$: $16-8-8=0$ ✓. Two valid solutions.

---

## Tips & tricks (exam speed)

- **Halve, square, subtract** — the three words to say in your head for completing the square: halve $b$ (or $b/a$), square it inside the bracket, subtract that square outside.
- **Discriminant shortcut for "tangent" questions:** "tangent" or "touches" *always* means $\Delta=0$. Write it as an equation, not an inequality. You will usually get exact values of the unknown, not a range.
- **Don't over-invest in factorising.** If you can't spot the factors within about 5 seconds, switch to the formula — it always works and costs you the same method marks.
- **Sketch, don't memorise, for inequalities.** The "outside/between the roots" rule only works when $a>0$; a 3-second sketch is foolproof for every case including $a<0$.
- **Use the calculator to check, not as your method.** Use its equation solver to check your roots or discriminant. But always write out the algebra, because Cambridge gives marks for the *method*, not just the answer.
- **Keep the minus sign in $-b$.** The most common formula slip is writing $x=\dfrac{b\pm\sqrt{b^2-4ac}}{2a}$, with no minus sign on $b$. Say "minus $b$" out loud as you write it.
- **Spot algebraic identities before brute-forcing simultaneous equations.** If you see $x^2+2xy+y^2$ together, that's $(x+y)^2$; if you see $x^2-2xy+y^2$, that's $(x-y)^2$. Recognising this can turn a substitute-and-expand slog into a one-line shortcut.
- **Midpoint of two intersection points? Do not solve the quadratic.** For $Ax^2+Bx+C=0$, the two roots always add up to $-\frac{B}{A}$. (This comes from the formula: the $\pm\sqrt{\Delta}$ parts cancel when you add the roots.) So the midpoint's $x$-coordinate is $-\frac{B}{2A}$ straight away. To get the $y$-coordinate, substitute *both* $x$-values into the other equation (usually a line) and add. The $y$-values also add up neatly. See Example 8.

- **Turn the wording into a sign before you start.**
  - "Two distinct" means $\Delta>0$.
  - "Repeated" or "tangent" means $\Delta=0$.
  - "At least one real root" means $\Delta\geq0$ (see the table in Step 4).

  Most lost marks on discriminant questions come from choosing the wrong sign here, not from wrong algebra.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Only checking one sign of an unknown.** In discriminant questions (like Example 3), many students only look at positive values of the unknown. They miss the matching negative values. Always solve the full inequality or equation; do not guess.
- **Discriminant direction confusion.** Using $\Delta>0$ when the question needs $\Delta<0$ (or the reverse) is one of the most reported errors. Reread the wording before you write the inequality: "does not meet" means $\Delta<0$; "meets in two points" means $\Delta>0$; "is a tangent to" means $\Delta=0$.
- **Restarting from scratch instead of reusing earlier work.** In multi-part questions, many students work out the discriminant again in a later part instead of reusing the quadratic they already have. This wastes time, and it can cost marks if a sign changes along the way.
- **Sign errors expanding brackets**, especially negative ones, for example, wrongly expanding $-(x+3)^2$ or losing a minus sign when factoring $a$ out before completing the square.
- **Inequality region errors.** Writing $x<p$ **and** $x>q$ (should be **or**) for an "outside the roots" answer, or vice versa — always sanity-check with a single test value.
- **Forgetting to reject impossible substitution values.** In hidden-quadratic questions, forgetting that $x^2\geq 0$, $2^x>0$, or $-1\leq \sin x\leq 1$ restricts which roots of $u$ are actually usable.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Show the method, not just the roots.** Writing down roots from a calculator's equation solver is not sufficient: show factorisation, the quadratic formula or completing the square. If you factorise, the brackets must expand back to the original quadratic.
- **An inequality answer is a range.** A significant number of candidates give the critical values (for example $x=2$ and $x=5$) as the final answer. The question wants the set of values, such as $2<x<5$.
- **Write $a$, $b$ and $c$ carefully when they contain $k$.** Taking $c$ as $4$ instead of $4k$ was a very common error. Sign slips are also common, such as turning $64-8(5-k)$ into $64-40-8k$. Put brackets round every coefficient before you square or multiply.
- **Check whether a value must be rejected.** Some students used the discriminant correctly but still lost a mark. They did not reject $k=0$ when it made the question meaningless (for example, when the equation stops being a quadratic).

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

Q10–Q17 go round the same skills again, also in increasing difficulty. Use them after you have marked Q1–Q9.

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

**Q16 — Intermediate.** A parabola has its vertex at $(-1,4)$ and passes through the point $(1,-4)$. Find its equation in the form $y=ax^2+bx+c$.
*Why it matters:* reverse problems (Step 10) ask you to build the equation instead of reading one. *Watch out for:* write the vertex form as $a(x+1)^2+4$, with a **plus** inside the bracket because $h=-1$.

**Q17 — Challenge.** The line $y=x+3$ is a tangent to the curve $y=x^2-3x+d$, where $d$ is a constant. Find the value of $d$ and the coordinates of the point where the line touches the curve.
*Why it matters:* a tangent condition used to *find* a constant, followed by the contact point, is a complete Step 9 and Step 10 question. *Watch out for:* take the $y$-coordinate of the contact point from the **line**, then check it against the curve.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $x^2-8x+3 = (x-4)^2-16+3 = (x-4)^2-13$. Least value $=-13$, at $x=4$.

**A2.** $\Delta = (-7)^2-4(3)(5) = 49-60=-11$. Since $\Delta<0$, the equation has **no real roots**.

**A3.** $x^2-4x+11=(x-2)^2-4+11=(x-2)^2+7$. Since $(x-2)^2\geq 0$, least value is $7$ at $x=2$, so $f(x)\geq 7$.

**A4.** $f(x)=(x+1)^2+6$; $g(x)=(x-3)^2+7$. $g(x)-f(x) = (x^2-6x+16)-(x^2+2x+7) = -8x+9$, so $g(x)=f(x)-8x+9$.

**A5.** Substitute: $kx+4=3x^2+2 \implies 3x^2-kx-2=0$. The discriminant is $\Delta = (-k)^2-4(3)(-2) = k^2+24$. Since $k^2\geq 0$ for every real $k$, $\Delta=k^2+24 \geq 24 > 0$ **always**. So the line always meets the curve, and there is **no value of $k$** for which they do not meet. *(This question also tests whether you notice when a question like this has no solution. This can happen in real exams, though not often.)*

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

**A16.** $y=a(x+1)^2+4$. At $(1,-4)$: $-4=4a+4$, so $a=-2$. Then $y=-2(x+1)^2+4=-2x^2-4x+2$. *(Check: at $x=1$, $-2-4+2=-4$ ✓.)*

**A17.** Equate: $x^2-3x+d=x+3 \implies x^2-4x+(d-3)=0$. Tangent $\implies\Delta=0$: $16-4(d-3)=0 \implies d=7$. The repeated root is $x=\dfrac42=2$, and from the line $y=2+3=5$, so the point is $(2,\ 5)$. *(Check on the curve: $4-6+7=5$ ✓.)*

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Two questions carry exact Cambridge past-paper citations. Full worked solutions follow the questions.

*How to read this section:* the questions are numbered R1, R2, and so on ("R" stands for review). A label such as *Paper 11 Q5, November 2011* tells you the real Cambridge exam the question first appeared in. Try each question first, then check the full solution below.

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

Revisit this topic after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q3, Q5, Q8, Q9, Q15, R10, R11**.

They cover:

- completing the square
- a line meeting a curve
- the two "hidden quadratic" types
- the full pattern: intersect, then distance or midpoint, then tangent

These question types are likely to reappear inside later topics, so they repay repeated practice.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for every session referenced above.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations if any step above needs a second angle.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.
- [Revision by Examplicity — Quadratics guide](https://revision.examplicity.org/mathematics/9709/quadratics) — another set of worked diagrams on the same topic; every graph and sentence in this note is our own.

**About the graphs:** every graph in this note is an original drawing, computed from the equation in its caption and checked numerically (roots, vertices, intercepts and intersections) by `scripts/check_figures.py`.

**About the sources:** the theory was checked against several revision sources and the official Cambridge syllabus. Questions marked "Modelled on" are new questions based on real past-paper questions (9709/11/O/N/20, 9709/13/M/J/21, 9709/13/M/J/24). In the verified set, R10 and R11 have exact Cambridge codes (Paper 11, November 2011 and June 2013). R2–R9 come from the same end-of-chapter review set, which gave no codes for them.
