# 1.2 Functions

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.2 Functions

## Syllabus objectives

By the end of this topic you should be able to:

- understand the terms **function, domain, range, one-one function, inverse function**, and **composition of functions**;
- identify the **range** of a given function in simple cases, and find the **composition** of two given functions;
- determine whether or not a given function is **one-one**, and find the **inverse** of a one-one function in simple cases;
- illustrate in graphical terms the relation between a **one-one function and its inverse**;
- understand and use the **transformations** of the graph of $y=f(x)$ given by $y=f(x)+a$, $y=f(x+a)$, $y=af(x)$, $y=f(ax)$, and simple combinations of these.

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.2.)*

### Syllabus checklist → where it's covered in this file

| Textbook checklist item | Covered in |
|---|---|
| Definition of a function | Step 1 |
| Composite function | Step 3 |
| Inverse function | Step 4 |
| The graph of a function and its inverse | Step 5 |
| Transformation of function | Step 6 |
| Reflections | Step 6c |
| Stretches | Step 6b |
| Combined transformation | Step 7 |
| Self-inverse functions | Step 5 |

---

## Quick-reference box

*(Rows 1–7 are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| Task | Rule |
|---|---|
| Functions | A function is a rule that maps each $x$ value to just one $y$ value for a defined set of input values; a function can be either **one-one** or **many-one**. The set of input values is the **domain**; the set of output values is the **range** (or image set). |
| Composite functions | $fg(x)$ means the function $g$ acts on $x$ first, then $f$ acts on the result; $fg$ only exists if the **range of $g$** is contained within the **domain of $f$**; in general $fg(x)\neq gf(x)$. |
| Inverse functions — definition & method | The inverse of $f(x)$ is the function that undoes what $f(x)$ has done: $ff^{-1}(x)=f^{-1}f(x)=x$, or if $y=f(x)$ then $x=f^{-1}(y)$. Steps to find it: **1.** write the function as $y=\ldots$; **2.** interchange the $x$ and $y$ variables; **3.** rearrange to make $y$ the subject. |
| Inverse functions — domain, range, existence, graph | The domain of $f^{-1}(x)$ is the range of $f(x)$; the range of $f^{-1}(x)$ is the domain of $f(x)$. An inverse function $f^{-1}(x)$ can exist **if, and only if,** $f(x)$ is one-one. The graphs of $f$ and $f^{-1}$ are reflections of each other in the line $y=x$. |
| Self-inverse functions | If $f(x)=f^{-1}(x)$, then $f$ is called a **self-inverse** function. If $f$ is self-inverse then $ff(x)=x$, and the graph of a self-inverse function has $y=x$ as a line of symmetry. |
| Transformations of functions | $y=f(x)+a$: translation $\binom0a$. $\ y=f(x+a)$: translation $\binom{-a}0$. $\ y=-f(x)$: reflection in the $x$-axis. $\ y=f(-x)$: reflection in the $y$-axis. $\ y=af(x)$: stretch, factor $a$, parallel to the $y$-axis. $\ y=f(ax)$: stretch, factor $\frac1a$, parallel to the $x$-axis. |
| Combining transformations | Two vertical (or two horizontal) transformations combined: the order **may** affect the outcome. One horizontal + one vertical combined: the order does **not** affect the outcome. Vertical transformations follow the "normal" order of operations, as used in arithmetic; horizontal transformations follow the **opposite** order to the "normal" order of operations. |

**Beyond the textbook's own checklist**, two graphical tests worth having open:

| Task | Rule |
|---|---|
| Is it a function? | Every input gives **exactly one** output (vertical line test) |
| Is it one-one? | Every output comes from **only one** input (horizontal line test); many-one fails this |

---

## Why this matters

Functions is the *language* the rest of Pure Mathematics is written in — every topic from here on talks about "a function $f$" with a domain and range, and exam questions routinely bolt a functions question onto trigonometry, exponentials, or calculus. The two skills examiners lean on hardest are (1) never treating domain and range as interchangeable, and (2) tracking exactly what happens to $x$ versus what happens to $y$ under a transformation — get those automatic now and every later topic gets easier.

**Connections to other topics:**
- **Trigonometry** — the syllabus explicitly allows transformation questions on trig graphs ($y=\sin x \to y=3\sin(x-30°)$, etc.); Step 6 below is directly reused there.
- **Coordinate geometry / graphs generally** — sketching *any* transformed curve (not just named functions) uses exactly the four building blocks in Step 6.
- **Differentiation** — later, "is this function one-one" can be answered instantly from the sign of $f'(x)$ (strictly increasing/decreasing ⟹ one-one); until then, use the tests in Step 2.

---

## Concept breakdown — smallest step first

**The big picture before the steps.** Think of a function as a machine: an input goes in, the machine applies its rule, and exactly one output comes out. Every idea in this chapter is a question about that machine:

| Question about the machine | Name in the syllabus | Step |
|---|---|---|
| What may go in, and what can come out? | domain and range | 1 |
| Could two different inputs give the same output? | one-one or many-one | 2 |
| What if the output of one machine is fed into another? | composite function | 3 |
| Can the machine be run backwards? | inverse function | 4–5 |
| How does changing the rule move the graph? | transformations | 6–7 |

### Step 1 — What a function actually is, and the vocabulary around it

**In plain words:** a function takes each allowed input to exactly one output. The domain is everything you are allowed to put in; the range is everything that actually comes out.

A **function** $f$ takes every element of a set (the **domain**) and maps it to **exactly one** element of another set. If some input could give two different outputs, it is **not a function** — e.g. $x\mapsto \pm\sqrt{x}$ for $x\geq 0$ is not a function, because $x=4$ would map to both $2$ and $-2$.

- **Domain** — the set of allowed inputs (values $x$ is allowed to take).
- **Range** — the set of actual outputs the function produces (not just "whatever looks plausible" — you must work it out from the domain).
- **Notation** — $f:x\mapsto x^2+1$ or $f(x)=x^2+1$ both mean the same thing.

**Finding the range, in words:** picture the domain as a strip on the $x$-axis; the range is whatever slice of the $y$-axis the graph covers as $x$ sweeps across that strip. Always check the domain's *endpoints* and any *turning point* that falls inside it — those three things between them fix the range.

**Mini example:** find the range of $f(x)=x^2+1$ for $-1\leq x\leq2$. The endpoints give $f(-1)=2$ and $f(2)=5$, but the turning point $x=0$ lies inside the domain and gives $f(0)=1$. So the range is $1\leq f(x)\leq5$. Using only the endpoints would wrongly give $2\leq f(x)\leq5$.

### Step 2 — One-one vs. many-one functions

**In plain words:** a function is one-one when no two inputs share an output, so from any output you can tell exactly which input it came from.

**Mini example:** $f(x)=x^2$ for $x\in\mathbb{R}$ is many-one, because $f(3)=f(-3)=9$. The same rule on the smaller domain $x\geq0$ is one-one, because the negative inputs that caused the clash are no longer allowed.

- **One-one (injective):** every output value comes from only **one** input value.
- **Many-one:** at least one output value comes from **more than one** input (e.g. $f(x)=x^2$ on $\mathbb{R}$, since $f(2)=f(-2)=4$).

**The horizontal line test:** sketch the graph; if **any** horizontal line crosses it more than once, the function is many-one. If every horizontal line crosses at most once, it's one-one.

**Why you should care immediately:** only a one-one function has a genuine inverse *function*. A many-one function's "inverse" would have to send one input to two different outputs — which breaks the definition of a function. This is why questions constantly restrict the domain (e.g. "for $x\geq 0$") — it's specifically done to force a many-one function to become one-one on that smaller domain.

### Step 3 — Composite functions

**In plain words:** $fg(x)$ is a chain of two machines. $g$ works on $x$ first, then $f$ works on $g$'s answer, so you read it from right to left.

**Mini example:** let $f(x)=2x$ and $g(x)=x+3$. Then $fg(2)=f(5)=10$, but $gf(2)=g(4)=7$. In general $fg(x)=2(x+3)=2x+6$ while $gf(x)=2x+3$: same two functions, different order, different answer.

$fg(x)$ means $f(g(x))$: **apply the right-hand function first**, then feed its output into the left-hand function. ($gf(x)=g(f(x))$ is generally a *different* function — order matters.)

**The existence condition (this is the syllabus's own wording, and it's tested directly):** a composite $fg$ can only be formed when the **range of $g$** (the function applied first) is a subset of the **domain of $f$** (the function applied second). If it isn't, the composite is only defined on the smaller piece of the domain where this does hold — you may need to state a restricted domain for the composite itself.

### Step 4 — Inverse functions

**In plain words:** the inverse runs the machine backwards. It sends each output back to the input it came from.

The inverse $f^{-1}$ "undoes" $f$: if $f(a)=b$ then $f^{-1}(b)=a$. It exists **only when $f$ is one-one** on the domain given.

**Method to find $f^{-1}$:**
1. Write $y=f(x)$.
2. Swap $x$ and $y$ everywhere: $x=f(y)$.
3. Rearrange to make $y$ the subject — this is $f^{-1}(x)$.
4. If a $\pm$ appears (typically from square-rooting), use the **original domain restriction on $f$** to decide which sign is actually valid, and reject the other.
5. State the domain of $f^{-1}$: it equals the **range of $f$** (not just "wherever the algebra looks defined" — see the worked example below for why this distinction costs marks).

**Mini example:** $f(x)=3x-5$ for $x\in\mathbb{R}$. Write $y=3x-5$, swap to get $x=3y-5$, and rearrange: $y=\dfrac{x+5}{3}$. So $f^{-1}(x)=\dfrac{x+5}{3}$, with domain $\mathbb{R}$ (the range of $f$). Check: $f(2)=1$ and $f^{-1}(1)=\dfrac{6}{3}=2$ ✓.

### Step 5 — The graph of a function and its inverse

**In plain words:** running the machine backwards swaps inputs and outputs, so every point $(a,b)$ becomes $(b,a)$. Swapping the coordinates of every point is exactly a reflection in the line $y=x$.

The graph of $y=f^{-1}(x)$ is the graph of $y=f(x)$ **reflected in the line $y=x$**. If $(a,b)$ lies on $y=f(x)$, then $(b,a)$ lies on $y=f^{-1}(x)$ — swapping coordinates *is* the reflection. Sketches should always show the mirror line $y=x$ explicitly (Cambridge notes this directly).

**Self-inverse functions — the special case where $f$ reflects onto itself.** If $f(x)=f^{-1}(x)$ for every $x$ in the domain, $f$ is called **self-inverse**. Two consequences follow directly from the definition: applying $f$ twice gets back to the start, $ff(x)=x$ (since $f^{-1}$ undoes $f$, and here $f^{-1}$ *is* $f$); and the graph of a self-inverse function is its **own** reflection in $y=x$, so $y=x$ is a line of symmetry of the graph. **Quick check:** $f(x)=\dfrac1x$ (for $x\neq0$) is self-inverse — from $y=\dfrac1x$, swapping $x$ and $y$ gives $x=\dfrac1y$, which rearranges straight back to $y=\dfrac1x$, i.e. $f^{-1}(x)=\dfrac1x=f(x)$.

### Step 6 — The four transformations of $y=f(x)$

**In plain words:** a change made **outside** the bracket acts on $y$ and does what it says. A change made **inside** the bracket acts on $x$ and does the opposite of what it seems to say.

**Mini example:** $y=(x-3)^2+2$ is $y=x^2$ moved **right** 3 (the $-3$ is inside) and **up** 2 (the $+2$ is outside). The vertex moves from $(0,0)$ to $(3,2)$.

**(a) Translations**

| Transformation | Effect | Vector |
|---|---|---|
| $y=f(x)+a$ | shift **up** $a$ (if $a>0$) | $\binom{0}{a}$ |
| $y=f(x+a)$ | shift **left** $a$ (if $a>0$) | $\binom{-a}{0}$ |

The $x$-direction one is the classic trap: $f(x+a)$ moves the graph **left**, not right, when $a$ is positive — replacing $x$ with $x+a$ makes the function reach its old value $a$ units *earlier*.

**(b) Stretches**

| Transformation | Effect |
|---|---|
| $y=af(x)$ | stretch scale factor $a$, parallel to the **$y$-axis** (every $y$-value multiplied by $a$) |
| $y=f(ax)$ | stretch scale factor $\frac1a$, parallel to the **$x$-axis** (every $x$-value divided by $a$ — the graph compresses if $a>1$) |

Same trap as translations: $x$-direction stretches behave "backwards" — $f(2x)$ *compresses* the graph (scale factor $\frac12$), it doesn't stretch it.

**(c) Reflections — a special case of stretching**

A reflection is just a stretch with scale factor $-1$:
- $y=-f(x)$ reflects the graph in the **$x$-axis**.
- $y=f(-x)$ reflects the graph in the **$y$-axis**.

Cambridge expects you to use the words **translation, reflection, stretch** precisely — "flip" or "shift" in your working is fine for your own understanding, but final answers should use the exact vocabulary, always naming the axis/direction and the vector or scale factor.

### Step 7 — Combined transformations (where order matters)

**In plain words:** if the two changes act on different axes, the order does not matter. If they act on the same axis, the order changes the numbers, so factor the bracket first and say which order you are using.

- If the two transformations act on **different axes** (one is an $x$-direction change, the other a $y$-direction change), they're independent — describe each fully, and either order is correct.
- If **both** transformations act on the **same axis** (e.g. $f(3x-6)$, two $x$-direction operations), the order you apply them in changes the numbers you must quote. Factor the bracket first — write $bx+c$ as $b\left(x+\frac{c}{b}\right)$ — then either: *(i)* stretch (using $b$) then translate (using $\frac{c}{b}$), or *(ii)* translate (using $c$) then stretch (using $b$). Both are valid *as long as you state which order you used and quote the matching number* — mixing the numbers from one order with the description from the other is the single most common error here.
- **Reflections count as same-axis operations too.** A reflection in the $y$-axis ($f(-x)$) is an $x$-direction operation, so it's "same axis" as any other $x$-direction change (a translation-in-$x$, or a stretch-in-$x$) — the order-matters warning above applies just as much to a reflection-plus-translation pair as it does to a stretch-plus-translation pair (see Example 9).
- **A memory aid, not a replacement for factoring:** for **vertical** ($y$-direction) combinations, the graphical order matches "normal" arithmetic — in $y=af(x)+d$, you'd multiply by $a$ before adding $d$, and that's genuinely also the order the transformations happen in (no factoring needed, since $x$ isn't touched). For **horizontal** ($x$-direction) combinations, the graphical order runs **opposite** to how you'd evaluate the arithmetic expression inside the bracket — which is exactly *why* reading a translation number straight off an unfactored $bx+c$ goes wrong, and why Step 7's "factor the bracket first" method exists: it's the reliable way to get the actual numbers right, whichever of the two valid orders (see Example 8) you then choose to state.

### Extension — piecewise-defined functions (not its own syllabus line, but genuinely examined)

A function can be defined by a *different rule on different pieces of the domain*, e.g. $f(x)=3x-2$ for $-1\leq x\leq 1$ and $f(x)=\frac{4}{5-x}$ for $1<x\leq4$. Two adjustments to the methods above:
- **Range:** find the range of *each piece separately* (using Step 1's method on that piece's own restricted domain), then take the union.
- **Inverse:** invert *each piece separately*, exactly as in Step 4 — and the domain of each piece of $f^{-1}$ is the **range of that same piece of $f$** (not the whole function's range).

See Example 10 below for this worked in full.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Functions problem in front of you] --> B{What is being asked?}
    B -->|"Find the range"| C[Track how the output moves as x sweeps across the given domain — check both endpoints and any turning point inside it]
    B -->|"Is it one-one or many-one?"| D["Horizontal line test: does any horizontal line cross the graph more than once?"]
    B -->|"Find a composite fg or gf"| E["Apply the RIGHT-hand function first, feed its output into the LEFT-hand function; check range of the first ⊆ domain of the second"]
    B -->|"Find an inverse"| F["Swap x and y, rearrange for y, then set domain of f⁻¹ = range of f"]
    B -->|"Describe or apply a transformation"| G["Identify which building blocks appear: f(x)+a, f(x+a), af(x), f(ax) — describe each one separately"]
```

**B — Finding an inverse function**

```mermaid
flowchart TD
    A["Start: y = f(x), with its domain given"] --> B[Confirm f is one-one on this domain]
    B --> C["Swap x and y: x = f(y)"]
    C --> D[Rearrange to make y the subject]
    D --> E{"Did a ± appear, e.g. from a square root?"}
    E -->|Yes| F["Use the ORIGINAL domain restriction on f to pick the correct sign — reject the other"]
    E -->|No| G[Continue directly]
    F --> H["State f⁻¹(x); domain of f⁻¹ = range of f (swap domain and range from the original)"]
    G --> H
```

**C — Combined transformations, safely**

```mermaid
flowchart TD
    A["Given transformation, e.g. y = a·f(x+c) or y = f(bx)+d"] --> B{"Do the two parts act on the SAME axis (both x, or both y)?"}
    B -->|"No — one x-direction, one y-direction"| C[Describe each fully and independently — order doesn't matter]
    B -->|"Yes — both x-direction (or both y-direction)"| D["Factor the bracket: write bx+c as b(x + c/b)"]
    D --> E["Pick ONE order — stretch then translate, or translate then stretch — and quote the number that matches that order"]
    C --> F[Name the type precisely: translation / reflection / stretch, plus vector, axis, or scale factor]
    E --> F
```

---

## Worked examples

### Example 1 — Range of a restricted function (syllabus example)

*Find the range of $f:x\mapsto \dfrac1x$ for $x\geq 1$.*

As $x$ increases from $1$ towards $\infty$, $\frac1x$ decreases from $1$ towards $0$ (never reaching it). So the range is $0 < f(x) \leq 1$.

### Example 2 — Range of a function on all of $\mathbb{R}$ (syllabus example)

*Find the range of $g:x\mapsto x^2+1$ for $x\in\mathbb{R}$.*

$x^2\geq 0$ for all real $x$, with minimum $0$ at $x=0$, so $g(x)\geq 1$.

### Example 3 — Composite functions, and why the existence check matters

*$f:x\mapsto\sqrt{x}$ for $x\geq 0$, and $g:x\mapsto x-3$ for $x\in\mathbb{R}$. Find $fg(x)$ and $gf(x)$, stating any domain restriction needed.*

**$fg(x)=f(g(x))$** — $g$ acts first. Check: range of $g$ is $\mathbb{R}$; domain of $f$ is $[0,\infty)$. Since $\mathbb{R}\not\subseteq[0,\infty)$, $fg$ is **not** defined for every real $x$ — it only works where $g(x)\geq 0$, i.e. $x\geq 3$.
$$fg(x)=f(x-3)=\sqrt{x-3}, \qquad x\geq 3$$

**$gf(x)=g(f(x))$** — $f$ acts first. Check: range of $f$ is $[0,\infty)$; domain of $g$ is $\mathbb{R}$. Since $[0,\infty)\subseteq\mathbb{R}$ always, $gf$ is defined over $f$'s **whole natural domain**:
$$gf(x)=g(\sqrt{x})=\sqrt{x}-3, \qquad x\geq 0$$

**Takeaway:** the two composites of the same pair of functions can have completely different valid domains — always check both directions separately, never assume symmetry.

### Example 4 — One-one check and finding an inverse, with a domain-restriction trap (syllabus example)

*$h:x\mapsto (2x+3)^2-4$ for $x<-\frac32$. Show $h$ is one-one, find $h^{-1}(x)$, and state its domain.*

**One-one check:** completing the square, $h(x)=(2x+3)^2-4$ has its vertex (minimum) exactly at $x=-\frac32$. The domain $x<-\frac32$ lies entirely to the *left* of the vertex, where $h$ is strictly **decreasing** — a strictly monotonic function can never repeat an output, so $h$ is one-one on this domain.

**Finding the inverse:** let $y=(2x+3)^2-4$.
$$y+4=(2x+3)^2 \implies 2x+3=\pm\sqrt{y+4}$$
Since $x<-\frac32$, we know $2x+3<0$, so we must take the **negative** root:
$$2x+3=-\sqrt{y+4} \implies x=\frac{-3-\sqrt{y+4}}{2}$$
$$h^{-1}(x)=\frac{-3-\sqrt{x+4}}{2}$$

**Domain of $h^{-1}$ — the trap:** it's tempting to say "$x>-4$ so the square root is real" and stop there, but the true requirement is $\text{domain of }h^{-1}=\text{range of }h$. Since $h$ is decreasing on $x<-\frac32$, as $x\to-\frac32^-$, $h(x)\to -4$ (not reached), and as $x\to-\infty$, $h(x)\to\infty$. So the range of $h$ is $(-4,\infty)$, giving:
$$\text{domain of } h^{-1}: \quad x>-4$$
Here it happens to *nearly* match the "square root is real" condition ($x\geq-4$) — but not quite: the true domain is the **strict** inequality $x>-4$, since $h$ approaches $-4$ but never reaches it, so $x=-4$ is excluded even though $\sqrt{x+4}$ is perfectly well-defined there. The gap between "looks defined" and "is actually in the range" can be this subtle, and it is sometimes far larger (Practice Q4 shows a case where it is) — always derive the domain from the actual range, not just from where the formula looks defined.

### Example 5 — The graph of $f$ and $f^{-1}$

*Using $h$ and $h^{-1}$ from Example 4: state one point on $h^{-1}$'s graph, given that $h(-2)=-3$.*

Since $(a,b)$ on $y=h(x)$ implies $(b,a)$ on $y=h^{-1}(x)$: from $h(-2)=-3$, the point $(-2,-3)$ lies on $y=h(x)$, so the point $(-3,-2)$ lies on $y=h^{-1}(x)$. Both graphs are reflections of each other in the line $y=x$, which should always be drawn on the sketch.

### Example 6 — Single transformations on a trigonometric graph

*Describe, in each case, the single transformation that maps the graph of $y=\cos x$ onto the graph of: (a) $y=\cos x + 2$; (b) $y=\cos(x-90°)$; (c) $y=3\cos x$; (d) $y=\cos(2x)$.*

(a) Translation, vector $\binom{0}{2}$ (up 2 units).
(b) Translation, vector $\binom{90}{0}$ (right 90°) — note $x-90°$ shifts **right**, the opposite trap to the usual $f(x+a)$ case.
(c) Stretch, scale factor 3, parallel to the $y$-axis.
(d) Stretch, scale factor $\frac12$, parallel to the $x$-axis.

*(This kind of trig-graph transformation question is exactly what the syllabus notes flag: "Questions may involve algebraic or trigonometric functions.")*

### Example 7 — Combined transformation, different axes (real past-paper style)

*The graph of $y=f(x)$ is transformed to the graph of $y=3f(x+2)$. Describe fully the two single transformations that have been combined.*

- $x+2$ inside the function: translation, vector $\binom{-2}{0}$ (left 2 units).
- The factor of $3$ outside: stretch, scale factor 3, parallel to the $y$-axis.

Since one acts on $x$ and the other on $y$, they're independent: "translate left 2, then stretch $y$ by 3" and "stretch $y$ by 3, then translate left 2" are **both** fully correct descriptions with no change of numbers.

### Example 8 — Combined transformation, same axis (why the order genuinely changes the numbers)

*Give two different, fully correct pairs of transformations that each map $y=f(x)$ to $y=f(3x-6)$.*

Factor: $3x-6=3(x-2)$.

**Order A — stretch first, then translate:** start from $f(3x)$ (stretch scale factor $\frac13$, parallel to $x$-axis). Then replace $x$ with $x-2$: $f(3(x-2))=f(3x-6)$ — a translation, vector $\binom{2}{0}$.

**Order B — translate first, then stretch:** start from $f(x-6)$ (translation, vector $\binom{6}{0}$). Then replace $x$ with $3x$: $f(3x-6)$ — a stretch, scale factor $\frac13$, parallel to $x$-axis.

Both pairs land on exactly the same final graph — but notice the translation is by $2$ in Order A and by $6$ in Order B. **Always state which order you're using**, and make sure the number you quote matches that order.

### Example 9 — Combined transformation with a reflection (same-axis order matters here too)

*Describe fully a sequence of two transformations that maps the graph of $y=f(x)$ onto the graph of $y=f(3-x)$.*

Rewrite the bracket to expose the structure: $3-x = -(x-3)$, so we need $f(-(x-3))$.

**Order A:** start from $f(-x)$ — a **reflection in the $y$-axis**. Then replace $x$ with $x-3$: $f(-(x-3))=f(3-x)$ — a **translation, vector $\binom{3}{0}$** (right 3).

**Order B (equally valid, different number):** start from $f(x+3)$ — a **translation, vector $\binom{-3}{0}$** (left 3). Then replace $x$ with $-x$: $f(-x+3)=f(3-x)$ — a **reflection in the $y$-axis**.

Check Order B directly: $f(-x+3)=f(3-x)$ ✓. Both orders are fully correct, but the translation is "right 3" in Order A and "left 3" in Order B — exactly the same same-axis warning as Example 8, just with a reflection standing in for one of the stretches.

### Example 10 — Range and inverse of a piecewise-defined function

*$f$ is defined for $-1\leq x\leq 4$ by $f(x)=3x-2$ for $-1\leq x\leq 1$, and $f(x)=\dfrac{4}{5-x}$ for $1<x\leq 4$. Find the range of $f$, and find $f^{-1}$.*

**Range, piece by piece:**
- First piece, $3x-2$ on $[-1,1]$: linear and increasing, so it sweeps from $f(-1)=-5$ to $f(1)=1$. Range: $[-5,1]$.
- Second piece, $\frac{4}{5-x}$ on $(1,4]$: as $x$ increases, $5-x$ decreases (from $4$ towards $1$), so $\frac{4}{5-x}$ *increases* (from just above $1$ up to $\frac44=4$). Range: $(1,4]$.

Union: the overall range of $f$ is $-5\leq f(x)\leq 4$.

**Inverse, piece by piece:**
- First piece: $y=3x-2 \implies x=\dfrac{y+2}{3}$. This piece of $f^{-1}$ takes the domain equal to the range of this piece of $f$, i.e. $-5\leq x\leq 1$: $\quad f^{-1}(x)=\dfrac{x+2}{3}$ for $-5\leq x\leq 1$.
- Second piece: $y=\dfrac{4}{5-x} \implies y(5-x)=4 \implies x=5-\dfrac4y$. Domain of this piece of $f^{-1}$ is the range of this piece of $f$, i.e. $1<x\leq4$: $\quad f^{-1}(x)=5-\dfrac4x$ for $1<x\leq4$.

$$f^{-1}(x)=\begin{cases}\dfrac{x+2}{3} & -5\leq x\leq 1\\[4pt] 5-\dfrac4x & 1<x\leq4\end{cases}$$

*(This is a real, verified Cambridge 9709 Paper 11 Q10, June 2014 — see the Verified real exam-style questions section below.)*

---

## Tips & tricks (exam speed)

- **Domain first, always.** Before finding a range, an inverse, or checking one-one-ness, write the domain down explicitly — most marks lost in this topic come from silently forgetting a domain restriction exists.
- **"Range of f⁻¹" is a free answer.** The range of $f^{-1}$ is always just the domain of $f$ — if you're ever asked for it, you don't need to touch $f^{-1}$'s formula at all.
- **Self-check an inverse instantly:** pick any value in the domain, e.g. $x=a$, compute $f(a)=b$, then check $f^{-1}(b)=a$. Thirty seconds of arithmetic catches almost every algebra slip.
- **For "which function acts first" confusion:** read $fg(x)$ as "$f$ of $g$ of $x$" out loud — the function you say *last* is the one whose *variable* you're substituting into, which is the one that acts first.
- **For transformations, track two or three key points**, not the whole curve — pick the intercepts or the turning point of the original graph, apply the transformation to just those coordinates, then sketch through them. Far faster and far more accurate than trying to picture the whole curve moving at once.
- **When both transformations are $x$-direction (or both $y$-direction), factor before you speak.** Never state a translation number for a combined $x$-transformation without first writing $bx+c=b(x+\frac{c}{b})$ — trying to read it off directly is exactly how the order-dependent number gets muddled.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Confusing domain with range.** E.g. stating "the domain of $g(x)=x^2$ is $[0,\infty)$" — that's the *range*; the domain (unless restricted) is all of $\mathbb{R}$.
- **Getting composite order backwards.** Computing $gf(x)$ when the question asked for $fg(x)$ (or vice versa) — always re-read which letter is on which side immediately before substituting.
- **Forgetting to state the domain of $f^{-1}$.** Even when the formula for $f^{-1}(x)$ is completely correct, omitting its domain routinely loses a mark — it is not optional working, it's part of the answer.
- **Assuming every function has an inverse.** A many-one function (e.g. $x^2$ on all of $\mathbb{R}$) has no inverse *function* unless the domain is first restricted to make it one-one.
- **Picking the wrong sign after square-rooting.** When $x=\pm\sqrt{\dots}$ appears while inverting, forgetting to go back to the *original* domain restriction to choose the correct sign (as in Example 4).
- **Getting $x$-direction transformations backwards.** Believing $f(x+a)$ shifts right, or $f(ax)$ stretches (rather than compresses) for $a>1$ — the golden rule is that $x$-direction operations behave like they're "undoing" what's written, the opposite of $y$-direction operations.
- **Incorrect transformation vocabulary.** Writing "flip" instead of "reflection," or "shift" instead of "translation," or omitting the axis/vector/scale factor — Cambridge mark schemes require the precise term plus a full description (not just the type).

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Say why an inverse does not exist in the right words.** When a function has no inverse, the reason examiners want is that it is **not one-one**. Many candidates wrongly answered that it was "undefined" or that it would involve the square root of a negative number.
- **Use the earlier part.** Finding an inverse usually needs the completed-square form found in an earlier part of the same question. Only about two-thirds of candidates in one session made that connection; the rest restarted from scratch.
- **Composite order is the most common procedural error.** Examiners single out $fg$ versus $gf$. Write $fg(x)=f\big(g(x)\big)$ on the page before substituting.
- **Simple algebra slips cost the inverse marks.** Examiners note that marks were mostly lost to rearranging errors, not to misunderstanding. Check your inverse with one number: if $f(2)=7$, then $f^{-1}(7)$ must be $2$.

**Sources:** [Examiner report, Nov 2022](https://pastpapers.co/caie/A-Level/Mathematics-9709/2022-Oct-Nov/9709_w22_er.pdf) · [Examiner report, June 2019](https://mes.govmu.org/mes/2020/pdf/9709_s19_er.pdf) · [Tutopiya: 9709 common mistakes from examiner reports](https://www.tutopiya.com/blog/a-level/common-mistakes/cambridge-a-level-mathematics-9709-common-mistakes/) · [ExamPilot: 9709 Functions](https://exampilot.io/cambridge/9709/pure-1/functions)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** For each mapping, on the domain given, state whether it is (i) a valid function, and if so (ii) one-one or many-one: (a) $x\mapsto x^2$ for $x\in\mathbb{R}$; (b) $x\mapsto\sqrt{x}$ for $x\geq 0$; (c) $x\mapsto \pm\sqrt{x}$ for $x\geq 0$; (d) $x\mapsto \dfrac1x$ for $x\neq 0$.
*Why it matters:* this vocabulary underlies every later part of the topic. *Watch out for:* part (d) — it's one-one overall even though it has two separate branches, since no horizontal line ever crosses both branches.

**Q2 — Foundation.** Find the range of $g:x\mapsto \dfrac{1}{x+2}$ for $x\geq 0$.
*Why it matters:* direct repeat of the syllabus's own range-finding skill with different numbers. *Watch out for:* stating the range with the wrong inequality direction at the excluded endpoint (as $x\to\infty$, the value gets close to $0$ but never reaches it).

**Q3 — Intermediate.** $f:x\mapsto\sqrt{x-1}$ for $x\geq 1$, and $g:x\mapsto x+2$ for $x\in\mathbb{R}$. Find $fg(x)$ and $gf(x)$, stating any domain restriction each one needs.
*Why it matters:* tests the composite existence-condition check in both directions, like Example 3. *Watch out for:* assuming both composites need the same restriction — they generally don't.

**Q4 — Style: a recurring 9709 question type.** $f(x)=x^2-4x+7$ for $x<1$. Show that $f$ is one-one, find $f^{-1}(x)$, and state the domain of $f^{-1}$.
*Why it matters:* the classic "restricted quadratic, invert it" question — completing the square, checking monotonicity, then the domain-of-inverse trap all in one. *Watch out for:* stating the domain of $f^{-1}$ as merely "where the square root is real" rather than the true, possibly tighter, range of $f$.

**Q5 — Intermediate.** Using your answer to Q4: given that $f(0)=7$, write down a point that must lie on the graph of $y=f^{-1}(x)$, and state the line about which the graphs of $f$ and $f^{-1}$ are reflections.
*Why it matters:* the "swap the coordinates" relationship is often tested as a quick standalone mark rather than a full sketch. *Watch out for:* swapping the coordinates the wrong way round.

**Q6 — Intermediate.** Describe fully the single transformation that maps $y=\sin x$ onto each of: (a) $y=\sin x - 1$; (b) $y=\sin(x+45°)$; (c) $y=\frac12\sin x$; (d) $y=\sin(3x)$.
*Why it matters:* transformation questions on trig graphs are explicitly permitted by the syllabus and appear regularly. *Watch out for:* part (d) — stretch scale factor $\frac13$ parallel to the $x$-axis, not scale factor $3$.

**Q7 — Challenge.** The graph of $y=f(x)$ is transformed to the graph of $y=2f(x-3)$. Describe fully the two single transformations that have been combined.
*Why it matters:* real past-paper phrasing for a two-axis combined transformation. *Watch out for:* naming the translation direction backwards (it's right 3, not left 3, since it's $x-3$).

**Q8 — Challenge.** Give two different, fully correct pairs of single transformations that each map $y=f(x)$ to $y=f(2x+8)$, stating clearly the order used in each pair.
*Why it matters:* forces you to factor first ($2x+8=2(x+4)$) and confront the same-axis order-dependence directly, as in Example 8. *Watch out for:* quoting the translation number from one order while describing the transformations in the other order.

**Q9 — Challenge (synthesis).** Using $f$ and $g$ from Q3, and given $gf(x)=\sqrt{x-1}+2$ for $x\geq 1$: find $(gf)^{-1}(x)$ and state its domain.
*Why it matters:* combines composite functions and inverse functions in a single multi-step question, exactly the kind of synthesis Paper 1 favours in its later questions. *Watch out for:* forgetting that the domain of $(gf)^{-1}$ is the *range* of $gf$, not the domain of $gf$.

### Second round

Q10–Q15 go round the same skills again, also in increasing difficulty. Use them after you have marked Q1–Q9.

**Q10 — Foundation.** $f(x)=2x+1$ and $g(x)=x^2$, both for $x\in\mathbb{R}$. Find $fg(3)$, $gf(3)$ and $fg(x)$.
*Why it matters:* evaluating a composite at a number is the quickest way to feel which function acts first. *Watch out for:* $fg(3)$ means apply $g$ to 3 first.

**Q11 — Foundation.** $f(x)=\dfrac{4x-1}{3}$ for $x\in\mathbb{R}$. Find $f^{-1}(x)$, and check your answer using $f(2)$.
*Why it matters:* the swap-and-rearrange method in its simplest form, plus the habit of checking. *Watch out for:* multiply both sides by 3 before trying to isolate $y$.

**Q12 — Intermediate.** Find the range of $f(x)=x^2-6x+5$ for $1\leq x\leq4$.
*Why it matters:* the turning point lies inside the domain, which is exactly the case where students lose the mark. *Watch out for:* the endpoints alone give $-3\leq f(x)\leq 0$, which is wrong.

**Q13 — Intermediate.** Show that $f(x)=\dfrac{x+2}{x-1}$, for $x\neq1$, is self-inverse.
*Why it matters:* self-inverse functions appear in the textbook checklist and test the inverse method end to end. *Watch out for:* after swapping $x$ and $y$, collect every $y$ term on one side before factorising.

**Q14 — Intermediate.** The graph of $y=x^2$ is translated by the vector $\binom{-1}{3}$ and then stretched parallel to the $y$-axis with scale factor 2. Find the equation of the resulting graph in the form $y=ax^2+bx+c$.
*Why it matters:* building an equation from a described transformation is the reverse of describing one. *Watch out for:* the stretch multiplies the **whole** translated expression, including the $+3$.

**Q15 — Challenge.** $f(x)=2x-3$ for $x\in\mathbb{R}$, and $g(x)=\dfrac{1}{x+1}$ for $x>-1$. (a) Find $gf(x)$, and state the set of values of $x$ for which $gf$ is defined. (b) Find $(gf)^{-1}(x)$ and state its domain.
*Why it matters:* the existence condition, a composite and an inverse all in one question, as in the later questions of Paper 1. *Watch out for:* $gf$ exists only where the output of $f$ lies in the domain of $g$.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** (a) Valid function, **many-one** (e.g. $f(2)=f(-2)=4$). (b) Valid function, **one-one**. (c) **Not a valid function** — $x=4$ would give both $2$ and $-2$. (d) Valid function, **one-one** (if $\frac1a=\frac1b$ then $a=b$, for any nonzero $a,b$).

**A2.** As $x$ increases from $0$, $\frac{1}{x+2}$ decreases from $\frac12$ towards $0$ (never reaching it). Range: $0<g(x)\leq\frac12$.

**A3.** $fg(x)=f(g(x))=f(x+2)=\sqrt{x+2-1}=\sqrt{x+1}$; needs $x+2\geq 1 \implies x\geq -1$. $gf(x)=g(f(x))=g(\sqrt{x-1})=\sqrt{x-1}+2$; range of $f$ is $[0,\infty)\subseteq\mathbb{R}=$ domain of $g$, so no extra restriction beyond $f$'s own domain: valid for $x\geq 1$.

**A4.** $f(x)=(x-2)^2+3$, vertex at $x=2$; domain $x<1$ lies entirely left of the vertex, where $f$ is strictly decreasing, so $f$ is one-one. Let $y=(x-2)^2+3 \implies x-2=\pm\sqrt{y-3}$; since $x<1<2$, $x-2<0$, so take the negative root: $x=2-\sqrt{y-3}$, giving $f^{-1}(x)=2-\sqrt{x-3}$. Range of $f$: as $x\to1^-$, $f\to(1-2)^2+3=4$ (not reached); as $x\to-\infty$, $f\to\infty$; since decreasing, range is $f(x)>4$. So domain of $f^{-1}$ is $x>4$ (tighter than the "square root real" condition $x\geq 3$ — exactly the trap flagged above).

**A5.** $f(0)=7$ means $(0,7)$ is on $y=f(x)$, so $(7,0)$ is on $y=f^{-1}(x)$. The graphs are reflections of each other in the line $y=x$.

**A6.** (a) Translation, vector $\binom{0}{-1}$ (down 1). (b) Translation, vector $\binom{-45}{0}$ (left 45°). (c) Stretch, scale factor $\frac12$, parallel to the $y$-axis. (d) Stretch, scale factor $\frac13$, parallel to the $x$-axis.

**A7.** $x-3$: translation, vector $\binom{3}{0}$ (right 3). The factor of 2: stretch, scale factor 2, parallel to the $y$-axis. Different axes, so either order is fully correct with these same numbers.

**A8.** Factor: $2x+8=2(x+4)$. **Order A (stretch then translate):** start from $f(2x)$ (stretch, scale factor $\frac12$, parallel to $x$-axis), then replace $x$ with $x+4$: $f(2(x+4))=f(2x+8)$ — translation, vector $\binom{-4}{0}$. **Order B (translate then stretch):** start from $f(x+8)$ (translation, vector $\binom{-8}{0}$), then replace $x$ with $2x$: $f(2x+8)$ — stretch, scale factor $\frac12$, parallel to $x$-axis. Note the translation is by $4$ in Order A but by $8$ in Order B.

**A9.** Let $y=\sqrt{x-1}+2 \implies y-2=\sqrt{x-1}$. Since $gf(x)\geq 2$ for all $x\geq 1$ (as $\sqrt{x-1}\geq0$), $y-2\geq 0$ always holds in the range, so squaring directly is valid: $(y-2)^2=x-1 \implies x=(y-2)^2+1$. So $(gf)^{-1}(x)=(x-2)^2+1$. Domain of $(gf)^{-1}$ = range of $gf$ = $x\geq 2$.

**A10.** $fg(3)=f(9)=19$. $gf(3)=g(7)=49$. $fg(x)=f(x^2)=2x^2+1$.

**A11.** $y=\dfrac{4x-1}{3}$. Swap: $x=\dfrac{4y-1}{3} \implies 3x=4y-1 \implies y=\dfrac{3x+1}{4}$. So $f^{-1}(x)=\dfrac{3x+1}{4}$. Check: $f(2)=\dfrac73$ and $f^{-1}\left(\dfrac73\right)=\dfrac{7+1}{4}=2$ ✓.

**A12.** $f(x)=(x-3)^2-4$, so the minimum is at $x=3$, which lies inside $1\leq x\leq4$: $f(3)=-4$. The endpoints give $f(1)=0$ and $f(4)=-3$; the larger of these is $0$. Range: $-4\leq f(x)\leq0$.

**A13.** Let $y=\dfrac{x+2}{x-1}$. Swap: $x=\dfrac{y+2}{y-1} \implies xy-x=y+2 \implies xy-y=x+2 \implies y(x-1)=x+2 \implies y=\dfrac{x+2}{x-1}$. So $f^{-1}(x)=\dfrac{x+2}{x-1}=f(x)$, and $f$ is self-inverse.

**A14.** Translating by $\binom{-1}{3}$ gives $y=(x+1)^2+3$. Stretching parallel to the $y$-axis with factor 2 multiplies every $y$-value by 2: $y=2(x+1)^2+6=2x^2+4x+8$.

**A15.** (a) $gf(x)=g(2x-3)=\dfrac{1}{(2x-3)+1}=\dfrac{1}{2x-2}$. It is defined when $f(x)$ is in the domain of $g$: $2x-3>-1 \implies x>1$.
(b) For $x>1$, $2x-2$ takes every positive value, so the range of $gf$ is $gf(x)>0$. Let $y=\dfrac1{2x-2}$. Swap: $x=\dfrac{1}{2y-2} \implies 2y-2=\dfrac1x \implies y=1+\dfrac{1}{2x}$. So $(gf)^{-1}(x)=1+\dfrac1{2x}$, with domain $x>0$ (the range of $gf$).

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Three questions carry exact Cambridge past-paper citations. Full worked solutions follow the questions.

**R1.** $f:x\mapsto 3x-1$ and $g:x\mapsto 5x-x^2$ for $x\in\mathbb{R}$. Express $gf(x)$ in the form $a-b(x-c)^2$.

**R2.** The diagram shows $y=f(x)$, a decreasing curve through roughly $(0,2)$ and $(3,0)$. (a) Sketch $y=-f\left(\frac12x\right)$. (b) Describe fully a sequence of two transformations that maps $y=f(x)$ onto $y=f(3-x)$.

**R3.** A curve has equation $y=x^2+6x+8$. (a) Sketch the curve, showing the coordinates of any axis-crossing points. (b) The curve is translated by the vector $\binom20$, then stretched vertically with stretch factor $3$. Find the equation of the resulting curve, in the form $y=ax^2+bx$.

**R4.** $f:x\mapsto x^2-2$ is defined for the domain $x\geq0$. (a) Find $f^{-1}(x)$ and state the domain of $f^{-1}$. (b) On the same diagram, sketch the graphs of $f$ and $f^{-1}$.

**R5. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9, November 2015.*** (a) Express $-x^2+6x-5$ in the form $a(x+b)^2+c$. (b) $f:x\mapsto -x^2+6x-5$ is defined for $x\geq m$, where $m$ is a constant. State the smallest possible value of $m$ for which $f$ is one-one. (c) For the case $m=5$, find an expression for $f^{-1}(x)$ and state the domain of $f^{-1}$.

**R6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, June 2012.*** $f:x\mapsto x^2-4x+k$ is defined for the domain $x\geq p$, where $k$ and $p$ are constants. (a) Express $f(x)$ in the form $(x+a)^2+b+k$. (b) State the range of $f$ (of the unrestricted quadratic) in terms of $k$. (c) State the smallest value of $p$ for which $f$ is one-one. (d) For that value of $p$, find an expression for $f^{-1}(x)$ and state the domain of $f^{-1}$, in terms of $k$.

**R7. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, June 2014.*** $f$ is defined for $-1\leq x\leq4$ by $f(x)=3x-2$ for $-1\leq x\leq1$, and $f(x)=\dfrac{4}{5-x}$ for $1<x\leq4$. (a) State the range of $f$. (b) Sketch the graph of $y=f^{-1}(x)$. (c) Obtain expressions to define $f^{-1}$, giving also the set of values for which each expression is valid. *(Same function as Example 10 above, which carries the full worked solution — this citation confirms it's a real past-paper question rather than an invented one.)*

**R8.** $f(x)=4x^2-24x+11$ for $x\in\mathbb{R}$. (a) Express $f(x)$ in the form $a(x-b)^2+c$ and hence state the coordinates of the vertex of $y=f(x)$. *(Only part (a) of this question is included here.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** $gf(x)=g(f(x))=g(3x-1)=5(3x-1)-(3x-1)^2=15x-5-(9x^2-6x+1)=-9x^2+21x-6$.
Complete the square: $-9x^2+21x-6=-9\left(x^2-\frac73x\right)-6=-9\left[\left(x-\frac76\right)^2-\frac{49}{36}\right]-6=\frac{25}{4}-9\left(x-\frac76\right)^2$.
So $a=\dfrac{25}{4},\ b=9,\ c=\dfrac76$.

**Solution R2.** (a) $y=-f\left(\frac12x\right)$ combines a **stretch, scale factor 2, parallel to the $x$-axis** (from $f\left(\frac12x\right)$) with a **reflection in the $x$-axis** (from the outer $-$). These act on different axes, so they're independent. Tracking the two marked points: $(0,2)\to(0,2)$ [stretch doesn't move $x=0$] $\to(0,-2)$ [reflect]; $(3,0)\to(6,0)\to(6,0)$ [reflecting $y=0$ changes nothing]. The transformed curve passes through $(0,-2)$ and $(6,0)$, same shape, twice as wide, flipped upside down.
(b) As derived in Example 9: **reflection in the $y$-axis, then translation by vector $\binom30$** (or equivalently, translation by vector $\binom{-3}{0}$ then reflection in the $y$-axis).

**Solution R3.** (a) $x^2+6x+8=(x+2)(x+4)$, so crosses the $x$-axis at $(-4,0)$ and $(-2,0)$; crosses the $y$-axis at $(0,8)$.
(b) Translate by $\binom20$ (replace $x$ with $x-2$): $(x-2)^2+6(x-2)+8=x^2-4x+4+6x-12+8=x^2+2x$. Then stretch vertically, scale factor 3 (multiply by 3): $y=3x^2+6x$.

**Solution R4.** (a) $y=x^2-2$, $x\geq0 \implies x=\sqrt{y+2}$ (positive root, matching $x\geq0$). So $f^{-1}(x)=\sqrt{x+2}$. Range of $f$: since $x\geq0$, $x^2\geq0$, so $f(x)\geq-2$ — domain of $f^{-1}$ is $x\geq-2$.
(b) Both graphs meet the line $y=x$; $f^{-1}$ is the reflection of $f$ in $y=x$, starting at $(-2,0)$ (reflecting $f$'s starting point $(0,-2)$).

**Solution R5.** (a) $-x^2+6x-5=-(x^2-6x)-5=-[(x-3)^2-9]-5=4-(x-3)^2$, so $a=-1,\ b=-3,\ c=4$.
(b) Vertex at $x=3$ is a **maximum** (since $a=-1<0$), so for $x\geq m$ to be one-one the domain must start at or after the vertex: smallest $m=3$.
(c) With $m=5$: $f(x)=4-(x-3)^2$, domain $x\geq5$. At $x=5$, $f=4-4=0$; decreasing for $x\geq3$ so for $x\geq5$, range is $f(x)\leq0$. Inverse: $y=4-(x-3)^2 \implies (x-3)^2=4-y \implies x-3=\pm\sqrt{4-y}$; since $x\geq5>3$, take the positive root: $x=3+\sqrt{4-y}$. So $f^{-1}(x)=3+\sqrt{4-x}$, domain $x\leq0$. *(Check: $f^{-1}(0)=3+\sqrt4=5$ ✓, matching $f(5)=0$.)*

**Solution R6.** (a) $x^2-4x+k=(x-2)^2-4+k$, so $a=-2,\ b=-4$ (matching the form $(x+a)^2+b+k$).
(b) Minimum of the unrestricted quadratic is at $x=2$, value $k-4$: range is $f(x)\geq k-4$.
(c) Vertex (minimum) at $x=2$; for $x\geq p$ to be one-one (increasing), smallest $p=2$.
(d) With $p=2$: $f(x)=(x-2)^2+k-4$, domain $x\geq2$, range $f(x)\geq k-4$ (matches part (b), since $p=2$ is exactly the vertex). Inverse: $y=(x-2)^2+k-4 \implies (x-2)^2=y-k+4 \implies x-2=\pm\sqrt{y-k+4}$; since $x\geq2$, take the positive root: $x=2+\sqrt{y-k+4}$. So $f^{-1}(x)=2+\sqrt{x-k+4}$, domain $x\geq k-4$. *(Check: $f^{-1}(k-4)=2+\sqrt0=2$ ✓.)*

**Solution R7.** (a) First piece ($3x-2$ on $[-1,1]$, increasing): range $[-5,1]$. Second piece ($\frac{4}{5-x}$ on $(1,4]$, increasing): range $(1,4]$. Union: range of $f$ is $-5\leq f(x)\leq4$.
(b) Reflect the given graph of $f$ in the line $y=x$.
(c) $f^{-1}(x)=\dfrac{x+2}{3}$ for $-5\leq x\leq1$, and $f^{-1}(x)=5-\dfrac4x$ for $1<x\leq4$ — full derivation in Example 10 above.

**Solution R8.** (a) $4x^2-24x+11=4(x^2-6x)+11=4[(x-3)^2-9]+11=4(x-3)^2-25$. Vertex: $(3,-25)$.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q4, Q8, Q12, Q15 and R5/R6 cold (the composite existence-check, the restricted-quadratic inverse, the same-axis combined transformation, and the full "complete the square → smallest $m$ for one-one → inverse in terms of a parameter" real-paper pattern — the question types most likely to reappear embedded inside later topics) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes to compare against Q4 and Q7's style.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations if any step above needs a second angle.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document, including the official 2020 specimen Paper 1.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus. Practice questions Q1–Q15 are original questions written in the style of recurring 9709 question types; they do not reproduce a specific paper. In the verified set, R5, R6 and R7 carry exact Cambridge citations (Paper 11, November 2015, June 2012 and June 2014); R1–R4 and R8 come from the same end-of-chapter review set, which did not print a citation for them.
