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

Functions are the *language* of the rest of Pure Mathematics. Every later topic talks about "a function $f$" with a domain and a range. Exam questions often attach a functions part to trigonometry, exponentials or calculus. Examiners focus most on two skills:

1. never mixing up the domain and the range;
2. tracking exactly what happens to $x$ and what happens to $y$ in a transformation.

Make these automatic now, and every later topic gets easier.

**Connections to other topics:**
- **Trigonometry** — the syllabus clearly allows transformation questions on trig graphs ($y=\sin x \to y=3\sin(x-30°)$, etc.); Step 6 below is directly reused there.
- **Coordinate geometry / graphs generally** — sketching *any* transformed curve (not just named functions) uses exactly the four building blocks in Step 6.
- **Differentiation** — later, "is this function one-one" can be answered instantly from the sign of $f'(x)$ (strictly increasing/decreasing ⟹ one-one); until then, use the tests in Step 2.

**Key words in this topic:**

| Word | What it means |
|---|---|
| **Function** | A rule that gives exactly one output for each input. |
| **Domain** | The set of inputs ($x$-values) the function is allowed to take. |
| **Range** | The set of outputs ($y$-values) the function actually gives. |
| **One-one** | Each output comes from only one input. The graph passes the horizontal line test. |
| **Many-one** | At least one output comes from two or more inputs, such as $x^2$ for $x=2$ and $x=-2$. |
| **Inverse, $f^{-1}$** | The function that undoes $f$. Its graph is the reflection of $f$ in the line $y=x$. |
| **Composite, $fg$** | "Do $g$ first, then $f$." So $fg(x)=f(g(x))$. |
| **Translation** | Moving a graph without changing its shape. It is described by a vector, such as $\binom{2}{0}$. |
| **Stretch** | Making a graph taller or wider by a scale factor, parallel to one axis. |
| **Reflection** | Flipping a graph in a line, such as the $x$-axis. |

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

A **function** $f$ takes every element of a set (the **domain**) and maps it to **exactly one** element of another set. If some input could give two different outputs, it is **not a function** — for example, $x\mapsto \pm\sqrt{x}$ for $x\geq 0$ is not a function, because $x=4$ would map to both $2$ and $-2$.

- **Domain** — the set of allowed inputs (values $x$ is allowed to take).
- **Range** — the set of actual outputs the function produces (not just "whatever looks plausible" — you must work it out from the domain).
- **Notation** — $f:x\mapsto x^2+1$ or $f(x)=x^2+1$ both mean the same thing.

**Finding the range, in words:** picture the domain as a strip on the $x$-axis. The range is the part of the $y$-axis that the graph covers as $x$ moves across that strip. Always check the two *ends* of the domain and any *turning point* inside it. Together, these fix the range.

**Mini example:** find the range of $f(x)=x^2+1$ for $-1\leq x\leq2$. The endpoints give $f(-1)=2$ and $f(2)=5$, but the turning point $x=0$ lies inside the domain and gives $f(0)=1$. So the range is $1\leq f(x)\leq5$. Using only the endpoints would wrongly give $2\leq f(x)\leq5$.

<figure class="graph" id="fig-func-domain-range">
<svg viewBox="0 0 560 380" width="100%" role="img" aria-label="Graph of f of x equals x squared minus 6x plus 8, drawn only for x from 1 up to but not including 6. The curve starts at the filled point (1, 3), falls to a minimum at (3, minus 1), then rises to an open end at (6, 8). The domain is marked on the x-axis and the range, minus 1 up to but not including 8, on the y-axis.">
<g class="panel" data-frame="-2 8 -3 10 60 40 440 300">
<path class="axis" d="M60 270.8H500"/>
<path class="axis" d="M148 340V40"/>
<path class="axis-head" d="M507 270.8L497 266.3L497 275.3Z"/>
<path class="axis-head" d="M148 33L143.5 43L152.5 43Z"/>
<text class="label label-sm" x="504" y="290.8" text-anchor="end">x</text>
<text class="label label-sm" x="158" y="44">y</text>
<path class="tick" d="M192 267.3V274.3"/>
<text class="tick-num" x="192" y="288.8" text-anchor="middle">1</text>
<path class="tick" d="M280 267.3V274.3"/>
<text class="tick-num" x="280" y="288.8" text-anchor="middle">3</text>
<path class="tick" d="M412 267.3V274.3"/>
<text class="tick-num" x="412" y="288.8" text-anchor="middle">6</text>
<path class="tick" d="M144.5 293.8H151.5"/>
<text class="tick-num" x="137" y="297.8" text-anchor="end">−1</text>
<path class="tick" d="M144.5 201.5H151.5"/>
<text class="tick-num" x="137" y="205.5" text-anchor="end">3</text>
<path class="tick" d="M144.5 86.2H151.5"/>
<text class="tick-num" x="137" y="90.2" text-anchor="end">8</text>
<text class="tick-num" x="140" y="287.8" text-anchor="end">0</text>
<path class="guide" d="M192 270.8L192 201.5"/>
<path class="guide" d="M192 201.5L148 201.5"/>
<path class="guide" d="M280 270.8L280 293.8"/>
<path class="guide" d="M280 293.8L148 293.8"/>
<path class="guide" d="M412 270.8L412 86.2"/>
<path class="guide" d="M412 86.2L148 86.2"/>
<path class="curve" data-fn="poly:1,-6,8" d="M192 201.5Q302 432.3 412 86.2"/>
<circle class="point" data-id="start" cx="192" cy="201.5" r="4.6"/>
<circle class="point-open" data-id="end" cx="412" cy="86.2" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="280" cy="293.8" r="4.6"/>
<path class="dim" d="M192 321.5L412 321.5"/>
<path class="dim" d="M192 316.9L192 326.2"/>
<path class="dim" d="M412 316.9L412 326.2"/>
<text class="label label-sm label-work" x="425.2" y="325.5" text-anchor="start">domain 1 ≤ x &lt; 6</text>
<path class="dim" d="M90.8 293.8L90.8 86.2"/>
<path class="dim" d="M84.2 293.8L97.4 293.8"/>
<path class="dim" d="M84.2 86.2L97.4 86.2"/>
<text class="label label-sm label-work" x="105.4" y="143.8" text-anchor="start">range</text>
<text class="label label-sm label-work" x="105.4" y="162.3" text-anchor="start">−1 ≤ f(x) &lt; 8</text>
<text class="label label-sm" x="429.2" y="90.2" text-anchor="start">(6, 8) excluded</text>
<text class="label label-sm" x="294.8" y="311.8" text-anchor="start">minimum (3, −1)</text>
<text class="label label-sm" x="202.4" y="193.5" text-anchor="start">(1, 3)</text>
</g>
</svg>
<figcaption><strong>Range = where the output goes while x sweeps the domain.</strong> f(x) = (x − 3)² − 1 on 1 ≤ x &lt; 6. Check both ends <em>and</em> the turning point inside the domain: f(1) = 3, minimum f(3) = −1, and f(6) = 8 is approached but not reached (open end). So the range is −1 ≤ f(x) &lt; 8, not 3 ≤ f(x) &lt; 8.</figcaption>
</figure>

### Step 2 — One-one vs. many-one functions

**In plain words:** a function is one-one when no two inputs share an output, so from any output you can tell exactly which input it came from.

**Mini example:** $f(x)=x^2$ for $x\in\mathbb{R}$ is many-one, because $f(3)=f(-3)=9$. The same rule on the smaller domain $x\geq0$ is one-one, because the negative inputs that caused the clash are no longer allowed.

- **One-one (injective):** every output value comes from only **one** input value.
- **Many-one:** at least one output value comes from **more than one** input (for example, $f(x)=x^2$ on $\mathbb{R}$, since $f(2)=f(-2)=4$).

**The horizontal line test:** sketch the graph; if **any** horizontal line crosses it more than once, the function is many-one. If every horizontal line crosses at most once, it's one-one.

**Why you should care immediately:** only a one-one function has a genuine inverse *function*. A many-one function's "inverse" would have to send one input to two different outputs — which breaks the definition of a function. This is why questions constantly restrict the domain (for example, "for $x\geq 0$") — it's specifically done to force a many-one function to become one-one on that smaller domain.

<figure class="graph graph--wide" id="fig-func-one-one">
<svg viewBox="0 0 740 350" width="100%" role="img" aria-label="Two graphs with a horizontal test line. The parabola y equals x squared minus 4 is cut twice by y equals 5, at x equals minus 3 and 3, so it is many-one. The cubic y equals x cubed is cut once by y equals 8, at x equals 2, so it is one-one.">
<g class="panel" data-frame="-4 4 -5 12 40 56 300 230">
<text class="panel-title" x="190" y="44" text-anchor="middle">f(x) = x² − 4</text>
<path class="axis" d="M40 218.4H340"/>
<path class="axis" d="M190 286V56"/>
<path class="axis-head" d="M347 218.4L337 213.9L337 222.9Z"/>
<path class="axis-head" d="M190 49L185.5 59L194.5 59Z"/>
<text class="label label-sm" x="344" y="238.4" text-anchor="end">x</text>
<text class="label label-sm" x="200" y="60">y</text>
<path class="tick" d="M77.5 214.9V221.9"/>
<text class="tick-num" x="77.5" y="236.4" text-anchor="middle">−3</text>
<path class="tick" d="M302.5 214.9V221.9"/>
<text class="tick-num" x="302.5" y="236.4" text-anchor="middle">3</text>
<path class="tick" d="M186.5 150.7H193.5"/>
<text class="tick-num" x="179" y="154.7" text-anchor="end">5</text>
<text class="tick-num" x="182" y="235.4" text-anchor="end">0</text>
<path class="guide" d="M40 150.7L340 150.7"/>
<path class="curve" data-fn="poly:1,0,-4" d="M40 56Q190 488.9 340 56"/>
<circle class="point-key" data-id="hit-left" cx="77.5" cy="150.7" r="4.6"/>
<circle class="point-key" data-id="hit-right" cx="302.5" cy="150.7" r="4.6"/>
<text class="label label-sm label-work" x="190" y="320" text-anchor="middle">the line y = 5 cuts it twice (x = ±3)</text>
<text class="label label-sm" x="190" y="340" text-anchor="middle">same output, two inputs → many-one</text>
</g>
<g class="panel" data-frame="-3 3 -12 12 400 56 300 230">
<text class="panel-title" x="550" y="44" text-anchor="middle">g(x) = x³</text>
<path class="axis" d="M400 171H700"/>
<path class="axis" d="M550 286V56"/>
<path class="axis-head" d="M707 171L697 166.5L697 175.5Z"/>
<path class="axis-head" d="M550 49L545.5 59L554.5 59Z"/>
<text class="label label-sm" x="704" y="191" text-anchor="end">x</text>
<text class="label label-sm" x="560" y="60">y</text>
<path class="tick" d="M450 167.5V174.5"/>
<text class="tick-num" x="450" y="189" text-anchor="middle">−2</text>
<path class="tick" d="M650 167.5V174.5"/>
<text class="tick-num" x="650" y="189" text-anchor="middle">2</text>
<path class="tick" d="M546.5 94.3H553.5"/>
<text class="tick-num" x="539" y="98.3" text-anchor="end">8</text>
<text class="tick-num" x="542" y="188" text-anchor="end">0</text>
<path class="guide" d="M400 94.3L700 94.3"/>
<path class="curve" data-fn="poly:1,0,0,0" d="M435.5 286L436.2 283.8L437.5 280.2L438.8 276.6L440 273L441.2 269.6L442.5 266.2L443.8 263L445 259.8L446.2 256.6L447.5 253.6L448.8 250.6L450 247.7L451.2 244.8L452.5 242.1L453.8 239.4L455 236.7L456.2 234.2L457.5 231.7L458.8 229.3L460 226.9L461.2 224.6L462.5 222.4L463.8 220.2L465 218.1L466.2 216L467.5 214L468.8 212.1L470 210.3L471.2 208.4L472.5 206.7L473.8 205L475 203.3L476.2 201.8L477.5 200.2L478.8 198.7L480 197.3L481.2 195.9L482.5 194.6L483.8 193.3L485 192.1L486.2 190.9L487.5 189.7L488.8 188.6L490 187.6L491.2 186.5L492.5 185.6L493.8 184.6L495 183.8L496.2 182.9L497.5 182.1L498.8 181.3L500 180.6L501.2 179.9L502.5 179.2L503.8 178.6L505 178L506.2 177.4L507.5 176.9L508.8 176.4L510 175.9L511.2 175.5L512.5 175L513.8 174.7L515 174.3L516.2 173.9L517.5 173.6L518.8 173.3L520 173.1L521.2 172.8L522.5 172.6L523.8 172.4L525 172.2L526.2 172L527.5 171.9L528.8 171.7L530 171.6L531.2 171.5L532.5 171.4L533.8 171.3L535 171.3L536.2 171.2L537.5 171.1L538.8 171.1L540 171.1L541.2 171.1L542.5 171L543.8 171L545 171L546.2 171L547.5 171L548.8 171L550 171L551.2 171L552.5 171L553.8 171L555 171L556.2 171L557.5 171L558.8 170.9L560 170.9L561.2 170.9L562.5 170.9L563.8 170.8L565 170.7L566.2 170.7L567.5 170.6L568.8 170.5L570 170.4L571.2 170.3L572.5 170.1L573.8 170L575 169.8L576.2 169.6L577.5 169.4L578.8 169.2L580 168.9L581.2 168.7L582.5 168.4L583.8 168.1L585 167.7L586.2 167.3L587.5 167L588.8 166.5L590 166.1L591.2 165.6L592.5 165.1L593.8 164.6L595 164L596.2 163.4L597.5 162.8L598.8 162.1L600 161.4L601.2 160.7L602.5 159.9L603.8 159.1L605 158.2L606.2 157.4L607.5 156.4L608.8 155.5L610 154.4L611.2 153.4L612.5 152.3L613.8 151.1L615 149.9L616.2 148.7L617.5 147.4L618.8 146.1L620 144.7L621.2 143.3L622.5 141.8L623.8 140.2L625 138.7L626.2 137L627.5 135.3L628.8 133.6L630 131.7L631.2 129.9L632.5 128L633.8 126L635 123.9L636.2 121.8L637.5 119.6L638.8 117.4L640 115.1L641.2 112.7L642.5 110.3L643.8 107.8L645 105.3L646.2 102.6L647.5 99.9L648.8 97.2L650 94.3L651.2 91.4L652.5 88.4L653.8 85.4L655 82.2L656.2 79L657.5 75.8L658.8 72.4L660 69L661.2 65.4L662.5 61.8L663.8 58.2L664.5 56"/>
<circle class="point-key" data-id="hit" cx="650" cy="94.3" r="4.6"/>
<text class="label label-sm label-work" x="550" y="320" text-anchor="middle">any horizontal line cuts it once</text>
<text class="label label-sm" x="550" y="340" text-anchor="middle">each output has one input → one-one</text>
</g>
</svg>
<figcaption><strong>Horizontal line test.</strong> Slide a horizontal line up and down the graph. If it can ever cut the curve twice, two inputs share an output and the function is many-one, so it has no inverse on that domain. If it never cuts more than once, the function is one-one and an inverse exists.</figcaption>
</figure>

### Step 3 — Composite functions

**In plain words:** $fg(x)$ is a chain of two machines. $g$ works on $x$ first, then $f$ works on $g$'s answer, so you read it from right to left.

**Mini example:** let $f(x)=2x$ and $g(x)=x+3$. Then $fg(2)=f(5)=10$, but $gf(2)=g(4)=7$. In general $fg(x)=2(x+3)=2x+6$ while $gf(x)=2x+3$: same two functions, different order, different answer.

$fg(x)$ means $f(g(x))$: **apply the right-hand function first**, then feed its output into the left-hand function. ($gf(x)=g(f(x))$ is generally a *different* function — order matters.)

**The existence condition (this is the syllabus's own wording, and it is tested directly):** you can form the composite $fg$ only when the **range of $g$** (applied first) lies inside the **domain of $f$** (applied second). If it does not, the composite works only on the part of the domain where this is true. You may need to state a restricted domain for the composite.

**Composites of fractions — values to exclude come from two places.** Take $f(x)=\dfrac{2}{x-1}$ for $x\neq1$ and $g(x)=\dfrac1x$ for $x\neq0$. Then $fg(x)=f\!\left(\dfrac1x\right)=\dfrac{2}{\frac1x-1}=\dfrac{2x}{1-x}$. Two values must be left out of the domain of $fg$:
- $x=0$, because $g(0)$ does not exist;
- $x=1$, because $g(1)=1$, and $f$ cannot take the input $1$.

The simplified form $\dfrac{2x}{1-x}$ only *shows* $x\neq1$, so you must state $x\neq0$ yourself. Take the same care with the range. $y=\dfrac{2x}{1-x}$ rearranges to $x=\dfrac{y}{y+2}$, so $y\neq-2$. Also, $y=0$ would need $x=0$, which is excluded. So the range is every real number except $-2$ and $0$.

<figure class="graph" id="fig-func-composite-order">
<svg viewBox="0 0 560 380" width="100%" role="img" aria-label="Two parabolas for f of x equals 2x plus 1 and g of x equals x squared. The black curve is fg of x equals 2x squared plus 1 and the blue curve is gf of x equals the square of 2x plus 1. They meet only at (0, 1) and (minus 2, 9), and at x equals 1 the outputs differ: fg gives 3 and gf gives 9.">
<g class="panel" data-frame="-3 2.5 -1 12 60 40 440 300">
<path class="axis" d="M60 316.9H500"/>
<path class="axis" d="M300 340V40"/>
<path class="axis-head" d="M507 316.9L497 312.4L497 321.4Z"/>
<path class="axis-head" d="M300 33L295.5 43L304.5 43Z"/>
<text class="label label-sm" x="504" y="336.9" text-anchor="end">x</text>
<text class="label label-sm" x="310" y="44">y</text>
<path class="tick" d="M140 313.4V320.4"/>
<text class="tick-num" x="140" y="334.9" text-anchor="middle">−2</text>
<path class="tick" d="M220 313.4V320.4"/>
<text class="tick-num" x="220" y="334.9" text-anchor="middle">−1</text>
<path class="tick" d="M380 313.4V320.4"/>
<text class="tick-num" x="380" y="334.9" text-anchor="middle">1</text>
<path class="tick" d="M460 313.4V320.4"/>
<text class="tick-num" x="460" y="334.9" text-anchor="middle">2</text>
<path class="tick" d="M296.5 293.8H303.5"/>
<text class="tick-num" x="289" y="297.8" text-anchor="end">1</text>
<path class="tick" d="M296.5 247.7H303.5"/>
<text class="tick-num" x="289" y="251.7" text-anchor="end">3</text>
<path class="tick" d="M296.5 109.2H303.5"/>
<text class="tick-num" x="289" y="113.2" text-anchor="end">9</text>
<text class="tick-num" x="292" y="333.9" text-anchor="end">0</text>
<path class="guide" d="M380 316.9L380 109.2"/>
<path class="guide" d="M140 316.9L140 109.2"/>
<path class="guide" d="M380 247.7L300 247.7"/>
<path class="guide" d="M380 109.2L300 109.2"/>
<path class="curve" data-fn="poly:2,0,1" d="M112.4 40Q300 547.7 487.6 40"/>
<path class="curve-2" data-fn="poly:4,4,1" d="M121.4 40Q260 593.8 398.6 40"/>
<circle class="point-key" data-id="both-0" cx="300" cy="293.8" r="4.6"/>
<circle class="point-key" data-id="both-2" cx="140" cy="109.2" r="4.6"/>
<circle class="point" data-id="fg-1" cx="380" cy="247.7" r="4.6"/>
<circle class="point" data-id="gf-1" cx="380" cy="109.2" r="4.6"/>
<text class="label label-sm" x="392" y="261.7" text-anchor="start">fg(1) = 3</text>
<text class="label label-sm" x="392" y="103.2" text-anchor="start">gf(1) = 9</text>
<text class="label label-sm label-work" x="400" y="58.5" text-anchor="start">gf(x) = (2x + 1)²</text>
<text class="label label-sm" x="428" y="173.8" text-anchor="start">fg(x) = 2x² + 1</text>
<text class="label label-sm" x="132" y="113.2" text-anchor="end">(−2, 9)</text>
</g>
</svg>
<figcaption><strong>The order of a composite matters.</strong> With f(x) = 2x + 1 and g(x) = x², fg(x) = f(g(x)) = 2x² + 1 but gf(x) = g(f(x)) = (2x + 1)². The graphs differ everywhere except where 2x² + 1 = 4x² + 4x + 1, i.e. x = 0 and x = −2.</figcaption>
</figure>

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

<figure class="graph graph--wide" id="fig-func-inverse-restrict">
<svg viewBox="0 0 740 370" width="100%" role="img" aria-label="Left, the parabola y equals x squared minus 4x plus 1 with the left of its axis of symmetry x equals 2 drawn dashed and the part with x at least 2 solid, starting at the vertex (2, minus 3). Right, its inverse, y equals 2 plus the square root of x plus 3, starting at (minus 3, 2). Points (4, 1) and (5, 6) on the left become (1, 4) and (6, 5) on the right.">
<g class="panel" data-frame="-1 7 -4 12 40 56 300 250">
<text class="panel-title" x="190" y="44" text-anchor="middle">f(x) = x² − 4x + 1,  x ≥ 2</text>
<path class="axis" d="M40 243.5H340"/>
<path class="axis" d="M77.5 306V56"/>
<path class="axis-head" d="M347 243.5L337 239L337 248Z"/>
<path class="axis-head" d="M77.5 49L73 59L82 59Z"/>
<text class="label label-sm" x="344" y="263.5" text-anchor="end">x</text>
<text class="label label-sm" x="87.5" y="60">y</text>
<path class="tick" d="M152.5 240V247"/>
<text class="tick-num" x="152.5" y="261.5" text-anchor="middle">2</text>
<path class="tick" d="M227.5 240V247"/>
<text class="tick-num" x="227.5" y="261.5" text-anchor="middle">4</text>
<path class="tick" d="M302.5 240V247"/>
<text class="tick-num" x="302.5" y="261.5" text-anchor="middle">6</text>
<path class="tick" d="M74 290.4H81"/>
<text class="tick-num" x="66.5" y="294.4" text-anchor="end">−3</text>
<path class="tick" d="M74 149.8H81"/>
<text class="tick-num" x="66.5" y="153.8" text-anchor="end">6</text>
<text class="tick-num" x="69.5" y="260.5" text-anchor="end">0</text>
<path class="guide" d="M152.5 306L152.5 56"/>
<path class="curve-3" data-fn="poly:1,-4,1" d="M40 149.8Q96.2 290.4 152.5 290.4"/>
<path class="curve" data-fn="poly:1,-4,1" d="M152.5 290.4Q220 290.4 287.5 87.9"/>
<circle class="point-key" data-id="vertex" cx="152.5" cy="290.4" r="4.6"/>
<circle class="point" data-id="p1" cx="227.5" cy="227.9" r="4.6"/>
<circle class="point" data-id="p2" cx="265" cy="149.8" r="4.6"/>
<text class="label label-sm" x="60.5" y="96" text-anchor="start">dropped part</text>
<text class="label label-sm label-work" x="166.5" y="96" text-anchor="start">kept: x ≥ 2</text>
<text class="label label-sm label-work" x="190" y="340" text-anchor="middle">domain x ≥ 2   range f(x) ≥ −3</text>
<text class="label label-sm" x="190" y="360" text-anchor="middle">now one-one, so an inverse exists</text>
</g>
<g class="panel" data-frame="-4 11 -2 7 400 56 300 250">
<text class="panel-title" x="550" y="44" text-anchor="middle">f⁻¹(x) = 2 + √(x + 3)</text>
<path class="axis" d="M400 250.4H700"/>
<path class="axis" d="M480 306V56"/>
<path class="axis-head" d="M707 250.4L697 245.9L697 254.9Z"/>
<path class="axis-head" d="M480 49L475.5 59L484.5 59Z"/>
<text class="label label-sm" x="704" y="270.4" text-anchor="end">x</text>
<text class="label label-sm" x="490" y="60">y</text>
<path class="tick" d="M420 246.9V253.9"/>
<text class="tick-num" x="420" y="268.4" text-anchor="middle">−3</text>
<path class="tick" d="M600 246.9V253.9"/>
<text class="tick-num" x="600" y="268.4" text-anchor="middle">6</text>
<path class="tick" d="M680 246.9V253.9"/>
<text class="tick-num" x="680" y="268.4" text-anchor="middle">10</text>
<path class="tick" d="M476.5 194.9H483.5"/>
<text class="tick-num" x="469" y="198.9" text-anchor="end">2</text>
<path class="tick" d="M476.5 139.3H483.5"/>
<text class="tick-num" x="469" y="143.3" text-anchor="end">4</text>
<path class="tick" d="M476.5 111.6H483.5"/>
<text class="tick-num" x="469" y="115.6" text-anchor="end">5</text>
<text class="tick-num" x="472" y="267.4" text-anchor="end">0</text>
<path class="curve-2" data-fn="inv:1,-4,1" d="M420 194.9L420 194.6L420 194.2L420 193.9L420 193.6L420.1 193.2L420.1 192.9L420.1 192.6L420.2 192.2L420.2 191.9L420.3 191.6L420.3 191.2L420.4 190.9L420.5 190.6L420.6 190.2L420.6 189.9L420.7 189.6L420.8 189.2L420.9 188.9L421 188.6L421.2 188.2L421.3 187.9L421.4 187.6L421.5 187.2L421.7 186.9L421.8 186.6L421.9 186.2L422.1 185.9L422.3 185.6L422.4 185.2L422.6 184.9L422.8 184.6L422.9 184.2L423.1 183.9L423.3 183.6L423.5 183.2L423.7 182.9L423.9 182.6L424.2 182.2L424.4 181.9L424.6 181.6L424.8 181.2L425.1 180.9L425.3 180.6L425.6 180.2L425.8 179.9L426.1 179.6L426.4 179.2L426.6 178.9L426.9 178.6L427.2 178.2L427.5 177.9L427.8 177.6L428.1 177.2L428.4 176.9L428.7 176.6L429 176.2L429.4 175.9L429.7 175.6L430 175.2L430.4 174.9L430.7 174.6L431.1 174.2L431.4 173.9L431.8 173.6L432.2 173.2L432.5 172.9L432.9 172.6L433.3 172.2L433.7 171.9L434.1 171.6L434.5 171.2L434.9 170.9L435.3 170.6L435.8 170.2L436.2 169.9L436.6 169.6L437.1 169.2L437.5 168.9L438 168.6L438.4 168.2L438.9 167.9L439.4 167.6L439.8 167.2L440.3 166.9L440.8 166.6L441.3 166.2L441.8 165.9L442.3 165.6L442.8 165.2L443.3 164.9L443.8 164.6L444.4 164.2L444.9 163.9L445.4 163.6L446 163.2L446.5 162.9L447.1 162.6L447.7 162.2L448.2 161.9L448.8 161.6L449.4 161.2L450 160.9L450.6 160.6L451.2 160.2L451.8 159.9L452.4 159.6L453 159.2L453.6 158.9L454.2 158.6L454.8 158.2L455.5 157.9L456.1 157.6L456.8 157.2L457.4 156.9L458.1 156.6L458.8 156.2L459.4 155.9L460.1 155.6L460.8 155.2L461.5 154.9L462.2 154.6L462.9 154.2L463.6 153.9L464.3 153.6L465 153.2L465.7 152.9L466.5 152.6L467.2 152.2L467.9 151.9L468.7 151.6L469.4 151.2L470.2 150.9L470.9 150.6L471.7 150.2L472.5 149.9L473.3 149.6L474.1 149.2L474.8 148.9L475.6 148.6L476.4 148.2L477.3 147.9L478.1 147.6L478.9 147.2L479.7 146.9L480.6 146.6L481.4 146.2L482.2 145.9L483.1 145.6L483.9 145.2L484.8 144.9L485.7 144.6L486.5 144.2L487.4 143.9L488.3 143.6L489.2 143.2L490.1 142.9L491 142.6L491.9 142.2L492.8 141.9L493.7 141.6L494.7 141.2L495.6 140.9L496.5 140.6L497.5 140.2L498.4 139.9L499.4 139.6L500.3 139.2L501.3 138.9L502.3 138.6L503.2 138.2L504.2 137.9L505.2 137.6L506.2 137.2L507.2 136.9L508.2 136.6L509.2 136.2L510.2 135.9L511.2 135.6L512.3 135.2L513.3 134.9L514.4 134.6L515.4 134.2L516.4 133.9L517.5 133.6L518.6 133.2L519.6 132.9L520.7 132.6L521.8 132.2L522.9 131.9L524 131.6L525.1 131.2L526.2 130.9L527.3 130.6L528.4 130.2L529.5 129.9L530.6 129.6L531.8 129.2L532.9 128.9L534.1 128.6L535.2 128.2L536.4 127.9L537.5 127.6L538.7 127.2L539.9 126.9L541 126.6L542.2 126.2L543.4 125.9L544.6 125.6L545.8 125.2L547 124.9L548.2 124.6L549.4 124.2L550.7 123.9L551.9 123.6L553.1 123.2L554.4 122.9L555.6 122.6L556.9 122.2L558.1 121.9L559.4 121.6L560.7 121.2L561.9 120.9L563.2 120.6L564.5 120.2L565.8 119.9L567.1 119.6L568.4 119.2L569.7 118.9L571 118.6L572.4 118.2L573.7 117.9L575 117.6L576.4 117.2L577.7 116.9L579 116.6L580.4 116.2L581.8 115.9L583.1 115.6L584.5 115.2L585.9 114.9L587.3 114.6L588.7 114.2L590.1 113.9L591.5 113.6L592.9 113.2L594.3 112.9L595.7 112.6L597.1 112.2L598.6 111.9L600 111.6L601.4 111.2L602.9 110.9L604.3 110.6L605.8 110.2L607.3 109.9L608.7 109.6L610.2 109.2L611.7 108.9L613.2 108.6L614.7 108.2L616.2 107.9L617.7 107.6L619.2 107.2L620.7 106.9L622.2 106.6L623.8 106.2L625.3 105.9L626.9 105.6L628.4 105.2L630 104.9L631.5 104.6L633.1 104.2L634.6 103.9L636.2 103.6L637.8 103.2L639.4 102.9L641 102.6L642.6 102.2L644.2 101.9L645.8 101.6L647.4 101.2L649 100.9L650.7 100.6L652.3 100.2L653.9 99.9L655.6 99.6L657.2 99.2L658.9 98.9L660.5 98.6L662.2 98.2L663.9 97.9L665.6 97.6L667.2 97.2L668.9 96.9L670.6 96.6L672.3 96.2L674 95.9L675.8 95.6L677.5 95.2L679.2 94.9"/>
<circle class="point-key" data-id="vertex" cx="420" cy="194.9" r="4.6"/>
<circle class="point" data-id="p1" cx="500" cy="139.3" r="4.6"/>
<circle class="point" data-id="p2" cx="600" cy="111.6" r="4.6"/>
<text class="label label-sm" x="424" y="212.9" text-anchor="start">(−3, 2)</text>
<text class="label label-sm label-work" x="550" y="340" text-anchor="middle">domain x ≥ −3   range f⁻¹(x) ≥ 2</text>
<text class="label label-sm" x="550" y="360" text-anchor="middle">domain and range swap</text>
</g>
</svg>
<figcaption><strong>Restrict first, then invert.</strong> x² − 4x + 1 = (x − 2)² − 3 is many-one on all of ℝ, so keep one side of its axis of symmetry. With x ≥ 2 we have y = (x − 2)² − 3, so x = 2 + √(y + 3): the <em>+</em> root is chosen because the domain says x ≥ 2. The domain of f⁻¹ is the range of f, x ≥ −3.</figcaption>
</figure>

### Step 5 — The graph of a function and its inverse

**In plain words:** running the machine backwards swaps inputs and outputs, so every point $(a,b)$ becomes $(b,a)$. Swapping the coordinates of every point is exactly a reflection in the line $y=x$.

The graph of $y=f^{-1}(x)$ is the graph of $y=f(x)$ **reflected in the line $y=x$**. If $(a,b)$ lies on $y=f(x)$, then $(b,a)$ lies on $y=f^{-1}(x)$ — swapping coordinates *is* the reflection. Sketches should always show the mirror line $y=x$ clearly (Cambridge notes this directly).

**Self-inverse functions — when $f$ is its own inverse.** If $f(x)=f^{-1}(x)$ for every $x$ in the domain, $f$ is called **self-inverse**. Two facts follow:

- Applying $f$ twice brings you back to the start: $ff(x)=x$. This is because $f^{-1}$ undoes $f$, and here $f^{-1}$ *is* $f$.
- The graph is its **own** reflection in $y=x$, so $y=x$ is a line of symmetry.

**Quick check:** $f(x)=\dfrac1x$ (for $x\neq0$) is self-inverse. Start from $y=\dfrac1x$ and swap $x$ and $y$ to get $x=\dfrac1y$. This rearranges back to $y=\dfrac1x$, so $f^{-1}(x)=\dfrac1x=f(x)$.

<figure class="graph" id="fig-func-inverse-reflection">
<svg viewBox="0 0 460 400" width="100%" role="img" aria-label="Graph of f of x equals x squared minus 2 for x at least 0, and its inverse, the square root of x plus 2. The two curves are mirror images in the dashed line y equals x. The point (3, 7) on f maps to (7, 3) on the inverse, and the curves meet on the line at (2, 2).">
<g class="panel" data-frame="-3 8 -3 8 60 36 330 330">
<path class="axis" d="M60 276H390"/>
<path class="axis" d="M150 366V36"/>
<path class="axis-head" d="M397 276L387 271.5L387 280.5Z"/>
<path class="axis-head" d="M150 29L145.5 39L154.5 39Z"/>
<text class="label label-sm" x="394" y="296" text-anchor="end">x</text>
<text class="label label-sm" x="160" y="40">y</text>
<path class="tick" d="M90 272.5V279.5"/>
<text class="tick-num" x="90" y="294" text-anchor="middle">−2</text>
<path class="tick" d="M210 272.5V279.5"/>
<text class="tick-num" x="210" y="294" text-anchor="middle">2</text>
<path class="tick" d="M270 272.5V279.5"/>
<text class="tick-num" x="270" y="294" text-anchor="middle">4</text>
<path class="tick" d="M330 272.5V279.5"/>
<text class="tick-num" x="330" y="294" text-anchor="middle">6</text>
<path class="tick" d="M146.5 336H153.5"/>
<text class="tick-num" x="139" y="340" text-anchor="end">−2</text>
<path class="tick" d="M146.5 216H153.5"/>
<text class="tick-num" x="139" y="220" text-anchor="end">2</text>
<path class="tick" d="M146.5 156H153.5"/>
<text class="tick-num" x="139" y="160" text-anchor="end">4</text>
<path class="tick" d="M146.5 96H153.5"/>
<text class="tick-num" x="139" y="100" text-anchor="end">6</text>
<text class="tick-num" x="142" y="293" text-anchor="end">0</text>
<path class="guide" d="M60 366L390 36"/>
<path class="curve" data-fn="poly:1,0,-2" d="M150 336Q196.5 336 243 47.7"/>
<path class="curve-2" data-fn="inv:1,0,-2" d="M90 276L90 275.7L90 275.4L90 275.1L90.1 274.8L90.1 274.4L90.1 274.1L90.2 273.8L90.2 273.5L90.3 273.2L90.3 272.9L90.4 272.6L90.5 272.3L90.5 272L90.6 271.7L90.7 271.4L90.8 271L90.9 270.7L91 270.4L91.2 270.1L91.3 269.8L91.4 269.5L91.6 269.2L91.7 268.9L91.8 268.6L92 268.2L92.2 267.9L92.3 267.6L92.5 267.3L92.7 267L92.9 266.7L93.1 266.4L93.3 266.1L93.5 265.8L93.7 265.5L93.9 265.1L94.2 264.8L94.4 264.5L94.6 264.2L94.9 263.9L95.1 263.6L95.4 263.3L95.7 263L95.9 262.7L96.2 262.4L96.5 262.1L96.8 261.7L97.1 261.4L97.4 261.1L97.7 260.8L98 260.5L98.3 260.2L98.7 259.9L99 259.6L99.3 259.3L99.7 259L100 258.6L100.4 258.3L100.8 258L101.2 257.7L101.5 257.4L101.9 257.1L102.3 256.8L102.7 256.5L103.1 256.2L103.5 255.8L104 255.5L104.4 255.2L104.8 254.9L105.3 254.6L105.7 254.3L106.1 254L106.6 253.7L107.1 253.4L107.5 253.1L108 252.7L108.5 252.4L109 252.1L109.5 251.8L110 251.5L110.5 251.2L111 250.9L111.5 250.6L112.1 250.3L112.6 250L113.1 249.7L113.7 249.3L114.2 249L114.8 248.7L115.4 248.4L115.9 248.1L116.5 247.8L117.1 247.5L117.7 247.2L118.3 246.9L118.9 246.6L119.5 246.2L120.1 245.9L120.8 245.6L121.4 245.3L122 245L122.7 244.7L123.3 244.4L124 244.1L124.6 243.8L125.3 243.5L126 243.1L126.7 242.8L127.4 242.5L128.1 242.2L128.8 241.9L129.5 241.6L130.2 241.3L130.9 241L131.6 240.7L132.4 240.3L133.1 240L133.9 239.7L134.6 239.4L135.4 239.1L136.1 238.8L136.9 238.5L137.7 238.2L138.5 237.9L139.3 237.6L140.1 237.2L140.9 236.9L141.7 236.6L142.5 236.3L143.3 236L144.1 235.7L145 235.4L145.8 235.1L146.7 234.8L147.5 234.5L148.4 234.2L149.2 233.8L150.1 233.5L151 233.2L151.9 232.9L152.8 232.6L153.7 232.3L154.6 232L155.5 231.7L156.4 231.4L157.4 231.1L158.3 230.7L159.2 230.4L160.2 230.1L161.1 229.8L162.1 229.5L163 229.2L164 228.9L165 228.6L166 228.3L167 227.9L168 227.6L169 227.3L170 227L171 226.7L172 226.4L173 226.1L174.1 225.8L175.1 225.5L176.2 225.2L177.2 224.8L178.3 224.5L179.3 224.2L180.4 223.9L181.5 223.6L182.6 223.3L183.7 223L184.8 222.7L185.9 222.4L187 222.1L188.1 221.8L189.2 221.4L190.4 221.1L191.5 220.8L192.6 220.5L193.8 220.2L194.9 219.9L196.1 219.6L197.3 219.3L198.5 219L199.6 218.7L200.8 218.3L202 218L203.2 217.7L204.4 217.4L205.6 217.1L206.9 216.8L208.1 216.5L209.3 216.2L210.6 215.9L211.8 215.5L213.1 215.2L214.3 214.9L215.6 214.6L216.9 214.3L218.1 214L219.4 213.7L220.7 213.4L222 213.1L223.3 212.8L224.6 212.4L225.9 212.1L227.3 211.8L228.6 211.5L229.9 211.2L231.3 210.9L232.6 210.6L234 210.3L235.3 210L236.7 209.7L238.1 209.3L239.5 209L240.8 208.7L242.2 208.4L243.6 208.1L245 207.8L246.5 207.5L247.9 207.2L249.3 206.9L250.7 206.6L252.2 206.2L253.6 205.9L255.1 205.6L256.5 205.3L258 205L259.5 204.7L260.9 204.4L262.4 204.1L263.9 203.8L265.4 203.5L266.9 203.2L268.4 202.8L269.9 202.5L271.4 202.2L273 201.9L274.5 201.6L276.1 201.3L277.6 201L279.2 200.7L280.7 200.4L282.3 200.1L283.9 199.7L285.4 199.4L287 199.1L288.6 198.8L290.2 198.5L291.8 198.2L293.4 197.9L295 197.6L296.7 197.3L298.3 196.9L299.9 196.6L301.6 196.3L303.2 196L304.9 195.7L306.5 195.4L308.2 195.1L309.9 194.8L311.6 194.5L313.3 194.2L315 193.8L316.7 193.5L318.4 193.2L320.1 192.9L321.8 192.6L323.5 192.3L325.3 192L327 191.7L328.7 191.4L330.5 191.1L332.3 190.8L334 190.4L335.8 190.1L337.6 189.8L339.4 189.5L341.1 189.2L342.9 188.9L344.7 188.6L346.6 188.3L348.4 188L350.2 187.7L352 187.3L353.9 187L355.7 186.7L357.5 186.4L359.4 186.1L361.3 185.8L363.1 185.5L365 185.2L366.9 184.9L368.8 184.5L370.7 184.2L372.6 183.9L374.5 183.6L376.4 183.3L378.3 183"/>
<circle class="point" data-id="f-a" cx="150" cy="336" r="4.6"/>
<circle class="point" data-id="f-b" cx="180" cy="306" r="4.6"/>
<circle class="point" data-id="f-d" cx="240" cy="66" r="4.6"/>
<circle class="point" data-id="g-a" cx="90" cy="276" r="4.6"/>
<circle class="point" data-id="g-b" cx="120" cy="246" r="4.6"/>
<circle class="point" data-id="g-d" cx="360" cy="186" r="4.6"/>
<circle class="point-key" data-id="meet" cx="210" cy="216" r="4.6"/>
<path class="guide-arrow" d="M240 75L347.2 182.2"/>
<path class="guide-arrow-head" d="M351 186L342.7 182.6L347.6 177.7Z"/>
<text class="label label-sm" x="246" y="62" text-anchor="start">(3, 7)</text>
<text class="label label-sm" x="346" y="176" text-anchor="start">(7, 3)</text>
<text class="label label-sm label-work" x="192" y="135" text-anchor="end">y = f(x)</text>
<text class="label label-sm label-work" x="306" y="246" text-anchor="start">y = f⁻¹(x)</text>
<text class="label label-sm" x="336" y="48" text-anchor="start">y = x</text>
<text class="label label-sm" x="218" y="232" text-anchor="start">(2, 2)</text>
</g>
</svg>
<figcaption><strong>f⁻¹ is f reflected in y = x.</strong> f(x) = x² − 2 for x ≥ 0, so f⁻¹(x) = √(x + 2) for x ≥ −2. Every point (a, b) of f becomes (b, a): (0, −2) → (−2, 0), (1, −1) → (−1, 1), (3, 7) → (7, 3). The two graphs meet on the mirror line, where f(x) = x gives x = 2.</figcaption>
</figure>

**Inverses of fractions, and ranges on an interval.** Take $f(x)=\dfrac{2x+1}{x-3}$ with $x\neq3$. Write $x=\dfrac{2y+1}{y-3}$. Then $xy-3x=2y+1$, so $y(x-2)=3x+1$, and $f^{-1}(x)=\dfrac{3x+1}{x-2}$.

The domain of $f^{-1}$ is the range of $f$. Since $f(x)=2+\dfrac{7}{x-3}$, the output $2$ is never reached. So the domain of $f^{-1}$ is $x\neq2$.

On a restricted domain, the range becomes an interval. For $x\geq5$, $f$ falls from $f(5)=\dfrac{11}{2}$ towards $2$ but never reaches it. So the range is $2<f(x)\leq\dfrac{11}{2}$, and the inverse has domain $2<x\leq\dfrac{11}{2}$.

<figure class="graph" id="fig-func-rational-inverse">
<svg viewBox="0 0 440 420" width="100%" role="img" aria-label="Graph of f of x equals 2x plus 1 over x minus 3 in black, with dim asymptotes x equals 3 and y equals 2, and its inverse 3x plus 1 over x minus 2 in blue, with asymptotes x equals 2 and y equals 3. The two curves are mirror images in the dashed line y equals x; the point (4, 9) on f becomes (9, 4) on the inverse.">
<g class="panel" data-frame="-6 10 -6 10 50 36 340 340">
<path class="axis" d="M50 248.5H390"/>
<path class="axis" d="M177.5 376V36"/>
<path class="axis-head" d="M397 248.5L387 244L387 253Z"/>
<path class="axis-head" d="M177.5 29L173 39L182 39Z"/>
<text class="label label-sm" x="394" y="268.5" text-anchor="end">x</text>
<text class="label label-sm" x="187.5" y="40">y</text>
<path class="tick" d="M92.5 245V252"/>
<text class="tick-num" x="92.5" y="266.5" text-anchor="middle">−4</text>
<path class="tick" d="M135 245V252"/>
<text class="tick-num" x="135" y="266.5" text-anchor="middle">−2</text>
<path class="tick" d="M220 245V252"/>
<text class="tick-num" x="220" y="266.5" text-anchor="middle">2</text>
<path class="tick" d="M262.5 245V252"/>
<text class="tick-num" x="262.5" y="266.5" text-anchor="middle">4</text>
<path class="tick" d="M305 245V252"/>
<text class="tick-num" x="305" y="266.5" text-anchor="middle">6</text>
<path class="tick" d="M347.5 245V252"/>
<text class="tick-num" x="347.5" y="266.5" text-anchor="middle">8</text>
<path class="tick" d="M174 333.5H181"/>
<text class="tick-num" x="166.5" y="337.5" text-anchor="end">−4</text>
<path class="tick" d="M174 291H181"/>
<text class="tick-num" x="166.5" y="295" text-anchor="end">−2</text>
<path class="tick" d="M174 163.5H181"/>
<text class="tick-num" x="166.5" y="167.5" text-anchor="end">4</text>
<path class="tick" d="M174 121H181"/>
<text class="tick-num" x="166.5" y="125" text-anchor="end">6</text>
<path class="tick" d="M174 78.5H181"/>
<text class="tick-num" x="166.5" y="82.5" text-anchor="end">8</text>
<text class="tick-num" x="169.5" y="265.5" text-anchor="end">0</text>
<path class="guide" d="M50 376L390 36"/>
<path class="dim" d="M241.2 376L241.2 36"/>
<path class="dim" d="M50 206L390 206"/>
<path class="guide" d="M220 376L220 36"/>
<path class="guide" d="M50 184.8L390 184.8"/>
<path class="curve" data-fn="rat:2,1,1,-3" d="M50 222.5L50.4 222.6L50.8 222.6L51.1 222.6L51.5 222.7L51.9 222.7L52.3 222.7L52.6 222.8L53 222.8L53.4 222.8L53.8 222.9L54.2 222.9L54.5 222.9L54.9 223L55.3 223L55.7 223L56 223.1L56.4 223.1L56.8 223.1L57.2 223.2L57.6 223.2L57.9 223.2L58.3 223.3L58.7 223.3L59.1 223.4L59.4 223.4L59.8 223.4L60.2 223.5L60.6 223.5L61 223.5L61.3 223.6L61.7 223.6L62.1 223.6L62.5 223.7L62.8 223.7L63.2 223.8L63.6 223.8L64 223.8L64.4 223.9L64.7 223.9L65.1 223.9L65.5 224L65.9 224L66.2 224.1L66.6 224.1L67 224.1L67.4 224.2L67.8 224.2L68.1 224.3L68.5 224.3L68.9 224.3L69.3 224.4L69.6 224.4L70 224.5L70.4 224.5L70.8 224.5L71.2 224.6L71.5 224.6L71.9 224.7L72.3 224.7L72.7 224.8L73 224.8L73.4 224.8L73.8 224.9L74.2 224.9L74.6 225L74.9 225L75.3 225L75.7 225.1L76.1 225.1L76.4 225.2L76.8 225.2L77.2 225.3L77.6 225.3L78 225.4L78.3 225.4L78.7 225.4L79.1 225.5L79.5 225.5L79.8 225.6L80.2 225.6L80.6 225.7L81 225.7L81.4 225.8L81.7 225.8L82.1 225.9L82.5 225.9L82.9 226L83.2 226L83.6 226.1L84 226.1L84.4 226.1L84.8 226.2L85.1 226.2L85.5 226.3L85.9 226.3L86.3 226.4L86.6 226.4L87 226.5L87.4 226.5L87.8 226.6L88.2 226.6L88.5 226.7L88.9 226.7L89.3 226.8L89.7 226.9L90 226.9L90.4 227L90.8 227L91.2 227.1L91.6 227.1L91.9 227.2L92.3 227.2L92.7 227.3L93.1 227.3L93.4 227.4L93.8 227.4L94.2 227.5L94.6 227.6L95 227.6L95.3 227.7L95.7 227.7L96.1 227.8L96.5 227.8L96.8 227.9L97.2 227.9L97.6 228L98 228.1L98.4 228.1L98.7 228.2L99.1 228.2L99.5 228.3L99.9 228.4L100.2 228.4L100.6 228.5L101 228.5L101.4 228.6L101.8 228.7L102.1 228.7L102.5 228.8L102.9 228.8L103.3 228.9L103.6 229L104 229L104.4 229.1L104.8 229.2L105.2 229.2L105.5 229.3L105.9 229.4L106.3 229.4L106.7 229.5L107 229.6L107.4 229.6L107.8 229.7L108.2 229.8L108.6 229.8L108.9 229.9L109.3 230L109.7 230L110.1 230.1L110.4 230.2L110.8 230.2L111.2 230.3L111.6 230.4L112 230.4L112.3 230.5L112.7 230.6L113.1 230.7L113.5 230.7L113.8 230.8L114.2 230.9L114.6 231L115 231L115.4 231.1L115.7 231.2L116.1 231.3L116.5 231.3L116.9 231.4L117.2 231.5L117.6 231.6L118 231.6L118.4 231.7L118.8 231.8L119.1 231.9L119.5 232L119.9 232L120.3 232.1L120.6 232.2L121 232.3L121.4 232.4L121.8 232.5L122.2 232.5L122.5 232.6L122.9 232.7L123.3 232.8L123.7 232.9L124 233L124.4 233.1L124.8 233.1L125.2 233.2L125.6 233.3L125.9 233.4L126.3 233.5L126.7 233.6L127.1 233.7L127.4 233.8L127.8 233.9L128.2 234L128.6 234.1L129 234.1L129.3 234.2L129.7 234.3L130.1 234.4L130.5 234.5L130.8 234.6L131.2 234.7L131.6 234.8L132 234.9L132.4 235L132.7 235.1L133.1 235.2L133.5 235.3L133.9 235.4L134.2 235.5L134.6 235.6L135 235.8L135.4 235.9L135.8 236L136.1 236.1L136.5 236.2L136.9 236.3L137.3 236.4L137.6 236.5L138 236.6L138.4 236.7L138.8 236.8L139.2 237L139.5 237.1L139.9 237.2L140.3 237.3L140.7 237.4L141 237.5L141.4 237.7L141.8 237.8L142.2 237.9L142.6 238L142.9 238.2L143.3 238.3L143.7 238.4L144.1 238.5L144.4 238.7L144.8 238.8L145.2 238.9L145.6 239L146 239.2L146.3 239.3L146.7 239.4L147.1 239.6L147.5 239.7L147.8 239.8L148.2 240L148.6 240.1L149 240.3L149.4 240.4L149.7 240.5L150.1 240.7L150.5 240.8L150.9 241L151.2 241.1L151.6 241.3L152 241.4L152.4 241.6L152.8 241.7L153.1 241.9L153.5 242L153.9 242.2L154.3 242.3L154.6 242.5L155 242.7L155.4 242.8L155.8 243L156.2 243.1L156.5 243.3L156.9 243.5L157.3 243.6L157.7 243.8L158 244L158.4 244.2L158.8 244.3L159.2 244.5L159.6 244.7L159.9 244.9L160.3 245.1L160.7 245.2L161.1 245.4L161.4 245.6L161.8 245.8L162.2 246L162.6 246.2L163 246.4L163.3 246.6L163.7 246.8L164.1 247L164.5 247.2L164.8 247.4L165.2 247.6L165.6 247.8L166 248L166.4 248.2L166.7 248.4L167.1 248.6L167.5 248.9L167.9 249.1L168.2 249.3L168.6 249.5L169 249.8L169.4 250L169.8 250.2L170.1 250.4L170.5 250.7L170.9 250.9L171.3 251.2L171.6 251.4L172 251.7L172.4 251.9L172.8 252.2L173.2 252.4L173.5 252.7L173.9 252.9L174.3 253.2L174.7 253.5L175 253.7L175.4 254L175.8 254.3L176.2 254.6L176.6 254.9L176.9 255.1L177.3 255.4L177.7 255.7L178.1 256L178.4 256.3L178.8 256.6L179.2 256.9L179.6 257.3L180 257.6L180.3 257.9L180.7 258.2L181.1 258.5L181.5 258.9L181.8 259.2L182.2 259.5L182.6 259.9L183 260.2L183.4 260.6L183.7 261L184.1 261.3L184.5 261.7L184.9 262.1L185.2 262.4L185.6 262.8L186 263.2L186.4 263.6L186.8 264L187.1 264.4L187.5 264.8L187.9 265.2L188.3 265.7L188.6 266.1L189 266.5L189.4 267L189.8 267.4L190.2 267.9L190.5 268.3L190.9 268.8L191.3 269.3L191.7 269.8L192 270.2L192.4 270.7L192.8 271.2L193.2 271.8L193.6 272.3L193.9 272.8L194.3 273.3L194.7 273.9L195.1 274.4L195.4 275L195.8 275.6L196.2 276.2L196.6 276.8L197 277.4L197.3 278L197.7 278.6L198.1 279.2L198.5 279.9L198.8 280.5L199.2 281.2L199.6 281.9L200 282.6L200.4 283.3L200.7 284L201.1 284.8L201.5 285.5L201.9 286.3L202.2 287L202.6 287.8L203 288.6L203.4 289.5L203.8 290.3L204.1 291.2L204.5 292L204.9 292.9L205.3 293.8L205.6 294.8L206 295.7L206.4 296.7L206.8 297.7L207.2 298.7L207.5 299.7L207.9 300.8L208.3 301.9L208.7 303L209 304.1L209.4 305.3L209.8 306.5L210.2 307.7L210.6 309L210.9 310.3L211.3 311.6L211.7 312.9L212.1 314.3L212.4 315.7L212.8 317.2L213.2 318.7L213.6 320.2L214 321.8L214.3 323.4L214.7 325.1L215.1 326.8L215.5 328.6L215.8 330.4L216.2 332.3L216.6 334.2L217 336.2L217.4 338.3L217.7 340.4L218.1 342.6L218.5 344.9L218.9 347.2L219.2 349.6L219.6 352.2L220 354.8L220.4 357.4L220.8 360.2L221.1 363.1L221.5 366.1L221.9 369.3L222.3 372.5L222.6 375.9M260 37.8L260.4 41.1L260.8 44.3L261.2 47.4L261.6 50.3L261.9 53.2L262.3 55.9L262.7 58.6L263.1 61.1L263.4 63.6L263.8 66L264.2 68.3L264.6 70.5L265 72.7L265.3 74.7L265.7 76.8L266.1 78.7L266.5 80.6L266.8 82.5L267.2 84.3L267.6 86L268 87.7L268.4 89.4L268.7 91L269.1 92.5L269.5 94.1L269.9 95.5L270.2 97L270.6 98.4L271 99.8L271.4 101.1L271.8 102.4L272.1 103.6L272.5 104.9L272.9 106.1L273.3 107.3L273.6 108.4L274 109.5L274.4 110.6L274.8 111.7L275.2 112.8L275.5 113.8L275.9 114.8L276.3 115.8L276.7 116.7L277 117.7L277.4 118.6L277.8 119.5L278.2 120.4L278.6 121.3L278.9 122.1L279.3 123L279.7 123.8L280.1 124.6L280.4 125.4L280.8 126.1L281.2 126.9L281.6 127.6L282 128.3L282.3 129.1L282.7 129.8L283.1 130.4L283.5 131.1L283.8 131.8L284.2 132.4L284.6 133.1L285 133.7L285.4 134.3L285.7 134.9L286.1 135.5L286.5 136.1L286.9 136.7L287.2 137.3L287.6 137.8L288 138.4L288.4 138.9L288.8 139.5L289.1 140L289.5 140.5L289.9 141L290.3 141.5L290.6 142L291 142.5L291.4 143L291.8 143.4L292.2 143.9L292.5 144.4L292.9 144.8L293.3 145.3L293.7 145.7L294 146.1L294.4 146.6L294.8 147L295.2 147.4L295.6 147.8L295.9 148.2L296.3 148.6L296.7 149L297.1 149.4L297.4 149.8L297.8 150.1L298.2 150.5L298.6 150.9L299 151.2L299.3 151.6L299.7 151.9L300.1 152.3L300.5 152.6L300.8 153L301.2 153.3L301.6 153.6L302 153.9L302.4 154.3L302.7 154.6L303.1 154.9L303.5 155.2L303.9 155.5L304.2 155.8L304.6 156.1L305 156.4L305.4 156.7L305.8 157L306.1 157.3L306.5 157.6L306.9 157.8L307.3 158.1L307.6 158.4L308 158.7L308.4 158.9L308.8 159.2L309.2 159.5L309.5 159.7L309.9 160L310.3 160.2L310.7 160.5L311 160.7L311.4 161L311.8 161.2L312.2 161.4L312.6 161.7L312.9 161.9L313.3 162.1L313.7 162.4L314.1 162.6L314.4 162.8L314.8 163L315.2 163.3L315.6 163.5L316 163.7L316.3 163.9L316.7 164.1L317.1 164.3L317.5 164.5L317.8 164.7L318.2 164.9L318.6 165.1L319 165.3L319.4 165.5L319.7 165.7L320.1 165.9L320.5 166.1L320.9 166.3L321.2 166.5L321.6 166.7L322 166.9L322.4 167L322.8 167.2L323.1 167.4L323.5 167.6L323.9 167.8L324.3 167.9L324.6 168.1L325 168.3L325.4 168.4L325.8 168.6L326.2 168.8L326.5 168.9L326.9 169.1L327.3 169.3L327.7 169.4L328 169.6L328.4 169.7L328.8 169.9L329.2 170.1L329.6 170.2L329.9 170.4L330.3 170.5L330.7 170.7L331.1 170.8L331.4 171L331.8 171.1L332.2 171.2L332.6 171.4L333 171.5L333.3 171.7L333.7 171.8L334.1 172L334.5 172.1L334.8 172.2L335.2 172.4L335.6 172.5L336 172.6L336.4 172.8L336.7 172.9L337.1 173L337.5 173.2L337.9 173.3L338.2 173.4L338.6 173.5L339 173.7L339.4 173.8L339.8 173.9L340.1 174L340.5 174.2L340.9 174.3L341.3 174.4L341.6 174.5L342 174.6L342.4 174.8L342.8 174.9L343.2 175L343.5 175.1L343.9 175.2L344.3 175.3L344.7 175.4L345 175.5L345.4 175.7L345.8 175.8L346.2 175.9L346.6 176L346.9 176.1L347.3 176.2L347.7 176.3L348.1 176.4L348.4 176.5L348.8 176.6L349.2 176.7L349.6 176.8L350 176.9L350.3 177L350.7 177.1L351.1 177.2L351.5 177.3L351.8 177.4L352.2 177.5L352.6 177.6L353 177.7L353.4 177.8L353.7 177.9L354.1 178L354.5 178.1L354.9 178.2L355.2 178.3L355.6 178.4L356 178.5L356.4 178.5L356.8 178.6L357.1 178.7L357.5 178.8L357.9 178.9L358.3 179L358.6 179.1L359 179.2L359.4 179.2L359.8 179.3L360.2 179.4L360.5 179.5L360.9 179.6L361.3 179.7L361.7 179.8L362 179.8L362.4 179.9L362.8 180L363.2 180.1L363.6 180.2L363.9 180.2L364.3 180.3L364.7 180.4L365.1 180.5L365.4 180.5L365.8 180.6L366.2 180.7L366.6 180.8L367 180.9L367.3 180.9L367.7 181L368.1 181.1L368.5 181.2L368.8 181.2L369.2 181.3L369.6 181.4L370 181.4L370.4 181.5L370.7 181.6L371.1 181.7L371.5 181.7L371.9 181.8L372.2 181.9L372.6 181.9L373 182L373.4 182.1L373.8 182.1L374.1 182.2L374.5 182.3L374.9 182.3L375.3 182.4L375.6 182.5L376 182.5L376.4 182.6L376.8 182.7L377.2 182.7L377.5 182.8L377.9 182.9L378.3 182.9L378.7 183L379 183.1L379.4 183.1L379.8 183.2L380.2 183.2L380.6 183.3L380.9 183.4L381.3 183.4L381.7 183.5L382.1 183.6L382.4 183.6L382.8 183.7L383.2 183.7L383.6 183.8L384 183.8L384.3 183.9L384.7 184L385.1 184L385.5 184.1L385.8 184.1L386.2 184.2L386.6 184.3L387 184.3L387.4 184.4L387.7 184.4L388.1 184.5L388.5 184.5L388.9 184.6L389.2 184.6L389.6 184.7L390 184.8"/>
<path class="curve-2" data-fn="rat:3,1,1,-2" d="M50 203.3L50.4 203.4L50.8 203.4L51.1 203.5L51.5 203.5L51.9 203.6L52.3 203.6L52.6 203.6L53 203.7L53.4 203.7L53.8 203.8L54.2 203.8L54.5 203.9L54.9 203.9L55.3 203.9L55.7 204L56 204L56.4 204.1L56.8 204.1L57.2 204.2L57.6 204.2L57.9 204.3L58.3 204.3L58.7 204.3L59.1 204.4L59.4 204.4L59.8 204.5L60.2 204.5L60.6 204.6L61 204.6L61.3 204.7L61.7 204.7L62.1 204.8L62.5 204.8L62.8 204.9L63.2 204.9L63.6 205L64 205L64.4 205.1L64.7 205.1L65.1 205.2L65.5 205.2L65.9 205.3L66.2 205.3L66.6 205.4L67 205.4L67.4 205.5L67.8 205.5L68.1 205.6L68.5 205.6L68.9 205.7L69.3 205.7L69.6 205.8L70 205.8L70.4 205.9L70.8 205.9L71.2 206L71.5 206L71.9 206.1L72.3 206.1L72.7 206.2L73 206.3L73.4 206.3L73.8 206.4L74.2 206.4L74.6 206.5L74.9 206.5L75.3 206.6L75.7 206.7L76.1 206.7L76.4 206.8L76.8 206.8L77.2 206.9L77.6 206.9L78 207L78.3 207.1L78.7 207.1L79.1 207.2L79.5 207.2L79.8 207.3L80.2 207.4L80.6 207.4L81 207.5L81.4 207.5L81.7 207.6L82.1 207.7L82.5 207.7L82.9 207.8L83.2 207.9L83.6 207.9L84 208L84.4 208.1L84.8 208.1L85.1 208.2L85.5 208.3L85.9 208.3L86.3 208.4L86.6 208.5L87 208.5L87.4 208.6L87.8 208.7L88.2 208.7L88.5 208.8L88.9 208.9L89.3 208.9L89.7 209L90 209.1L90.4 209.1L90.8 209.2L91.2 209.3L91.6 209.4L91.9 209.4L92.3 209.5L92.7 209.6L93.1 209.7L93.4 209.7L93.8 209.8L94.2 209.9L94.6 210L95 210L95.3 210.1L95.7 210.2L96.1 210.3L96.5 210.3L96.8 210.4L97.2 210.5L97.6 210.6L98 210.7L98.4 210.7L98.7 210.8L99.1 210.9L99.5 211L99.9 211.1L100.2 211.1L100.6 211.2L101 211.3L101.4 211.4L101.8 211.5L102.1 211.6L102.5 211.7L102.9 211.7L103.3 211.8L103.6 211.9L104 212L104.4 212.1L104.8 212.2L105.2 212.3L105.5 212.4L105.9 212.5L106.3 212.5L106.7 212.6L107 212.7L107.4 212.8L107.8 212.9L108.2 213L108.6 213.1L108.9 213.2L109.3 213.3L109.7 213.4L110.1 213.5L110.4 213.6L110.8 213.7L111.2 213.8L111.6 213.9L112 214L112.3 214.1L112.7 214.2L113.1 214.3L113.5 214.4L113.8 214.5L114.2 214.6L114.6 214.7L115 214.8L115.4 215L115.7 215.1L116.1 215.2L116.5 215.3L116.9 215.4L117.2 215.5L117.6 215.6L118 215.7L118.4 215.9L118.8 216L119.1 216.1L119.5 216.2L119.9 216.3L120.3 216.4L120.6 216.6L121 216.7L121.4 216.8L121.8 216.9L122.2 217.1L122.5 217.2L122.9 217.3L123.3 217.4L123.7 217.6L124 217.7L124.4 217.8L124.8 218L125.2 218.1L125.6 218.2L125.9 218.4L126.3 218.5L126.7 218.6L127.1 218.8L127.4 218.9L127.8 219L128.2 219.2L128.6 219.3L129 219.5L129.3 219.6L129.7 219.8L130.1 219.9L130.5 220.1L130.8 220.2L131.2 220.4L131.6 220.5L132 220.7L132.4 220.8L132.7 221L133.1 221.1L133.5 221.3L133.9 221.4L134.2 221.6L134.6 221.8L135 221.9L135.4 222.1L135.8 222.3L136.1 222.4L136.5 222.6L136.9 222.8L137.3 223L137.6 223.1L138 223.3L138.4 223.5L138.8 223.7L139.2 223.8L139.5 224L139.9 224.2L140.3 224.4L140.7 224.6L141 224.8L141.4 225L141.8 225.2L142.2 225.4L142.6 225.6L142.9 225.8L143.3 226L143.7 226.2L144.1 226.4L144.4 226.6L144.8 226.8L145.2 227L145.6 227.2L146 227.4L146.3 227.7L146.7 227.9L147.1 228.1L147.5 228.3L147.8 228.6L148.2 228.8L148.6 229L149 229.3L149.4 229.5L149.7 229.7L150.1 230L150.5 230.2L150.9 230.5L151.2 230.7L151.6 231L152 231.2L152.4 231.5L152.8 231.8L153.1 232L153.5 232.3L153.9 232.6L154.3 232.8L154.6 233.1L155 233.4L155.4 233.7L155.8 234L156.2 234.3L156.5 234.6L156.9 234.9L157.3 235.2L157.7 235.5L158 235.8L158.4 236.1L158.8 236.4L159.2 236.7L159.6 237L159.9 237.4L160.3 237.7L160.7 238L161.1 238.4L161.4 238.7L161.8 239.1L162.2 239.4L162.6 239.8L163 240.2L163.3 240.5L163.7 240.9L164.1 241.3L164.5 241.7L164.8 242.1L165.2 242.5L165.6 242.9L166 243.3L166.4 243.7L166.7 244.1L167.1 244.5L167.5 244.9L167.9 245.4L168.2 245.8L168.6 246.3L169 246.7L169.4 247.2L169.8 247.7L170.1 248.1L170.5 248.6L170.9 249.1L171.3 249.6L171.6 250.1L172 250.6L172.4 251.2L172.8 251.7L173.2 252.2L173.5 252.8L173.9 253.3L174.3 253.9L174.7 254.5L175 255.1L175.4 255.7L175.8 256.3L176.2 256.9L176.6 257.5L176.9 258.1L177.3 258.8L177.7 259.5L178.1 260.1L178.4 260.8L178.8 261.5L179.2 262.2L179.6 262.9L180 263.7L180.3 264.4L180.7 265.2L181.1 266L181.5 266.8L181.8 267.6L182.2 268.4L182.6 269.3L183 270.1L183.4 271L183.7 271.9L184.1 272.8L184.5 273.8L184.9 274.7L185.2 275.7L185.6 276.7L186 277.7L186.4 278.8L186.8 279.8L187.1 280.9L187.5 282L187.9 283.2L188.3 284.4L188.6 285.6L189 286.8L189.4 288L189.8 289.3L190.2 290.7L190.5 292L190.9 293.4L191.3 294.8L191.7 296.3L192 297.8L192.4 299.4L192.8 301L193.2 302.6L193.6 304.3L193.9 306L194.3 307.8L194.7 309.6L195.1 311.5L195.4 313.5L195.8 315.5L196.2 317.6L196.6 319.7L197 321.9L197.3 324.2L197.7 326.6L198.1 329L198.5 331.5L198.8 334.2L199.2 336.9L199.6 339.7L200 342.6L200.4 345.7L200.7 348.8L201.1 352.1L201.5 355.5L201.9 359.1L202.2 362.8L202.6 366.6L203 370.7L203.4 374.9M241.5 38L241.9 40.5L242.3 42.9L242.7 45.3L243 47.6L243.4 49.8L243.8 51.9L244.2 54L244.6 56L244.9 58L245.3 59.9L245.7 61.7L246.1 63.5L246.4 65.2L246.8 66.9L247.2 68.5L247.6 70.1L248 71.7L248.3 73.2L248.7 74.7L249.1 76.1L249.5 77.5L249.8 78.8L250.2 80.2L250.6 81.5L251 82.7L251.4 83.9L251.7 85.1L252.1 86.3L252.5 87.5L252.9 88.6L253.2 89.7L253.6 90.7L254 91.8L254.4 92.8L254.8 93.8L255.1 94.8L255.5 95.7L255.9 96.7L256.3 97.6L256.6 98.5L257 99.4L257.4 100.2L257.8 101.1L258.2 101.9L258.5 102.7L258.9 103.5L259.3 104.3L259.7 105.1L260 105.8L260.4 106.6L260.8 107.3L261.2 108L261.6 108.7L261.9 109.4L262.3 110L262.7 110.7L263.1 111.4L263.4 112L263.8 112.6L264.2 113.2L264.6 113.8L265 114.4L265.3 115L265.7 115.6L266.1 116.2L266.5 116.7L266.8 117.3L267.2 117.8L267.6 118.3L268 118.9L268.4 119.4L268.7 119.9L269.1 120.4L269.5 120.9L269.9 121.4L270.2 121.8L270.6 122.3L271 122.8L271.4 123.2L271.8 123.7L272.1 124.1L272.5 124.6L272.9 125L273.3 125.4L273.6 125.8L274 126.2L274.4 126.6L274.8 127L275.2 127.4L275.5 127.8L275.9 128.2L276.3 128.6L276.7 129L277 129.3L277.4 129.7L277.8 130.1L278.2 130.4L278.6 130.8L278.9 131.1L279.3 131.5L279.7 131.8L280.1 132.1L280.4 132.5L280.8 132.8L281.2 133.1L281.6 133.4L282 133.7L282.3 134L282.7 134.3L283.1 134.6L283.5 134.9L283.8 135.2L284.2 135.5L284.6 135.8L285 136.1L285.4 136.4L285.7 136.7L286.1 136.9L286.5 137.2L286.9 137.5L287.2 137.7L287.6 138L288 138.3L288.4 138.5L288.8 138.8L289.1 139L289.5 139.3L289.9 139.5L290.3 139.8L290.6 140L291 140.2L291.4 140.5L291.8 140.7L292.2 140.9L292.5 141.2L292.9 141.4L293.3 141.6L293.7 141.8L294 142.1L294.4 142.3L294.8 142.5L295.2 142.7L295.6 142.9L295.9 143.1L296.3 143.3L296.7 143.5L297.1 143.7L297.4 143.9L297.8 144.1L298.2 144.3L298.6 144.5L299 144.7L299.3 144.9L299.7 145.1L300.1 145.3L300.5 145.5L300.8 145.7L301.2 145.8L301.6 146L302 146.2L302.4 146.4L302.7 146.5L303.1 146.7L303.5 146.9L303.9 147.1L304.2 147.2L304.6 147.4L305 147.6L305.4 147.7L305.8 147.9L306.1 148.1L306.5 148.2L306.9 148.4L307.3 148.5L307.6 148.7L308 148.8L308.4 149L308.8 149.1L309.2 149.3L309.5 149.4L309.9 149.6L310.3 149.7L310.7 149.9L311 150L311.4 150.2L311.8 150.3L312.2 150.5L312.6 150.6L312.9 150.7L313.3 150.9L313.7 151L314.1 151.1L314.4 151.3L314.8 151.4L315.2 151.5L315.6 151.7L316 151.8L316.3 151.9L316.7 152.1L317.1 152.2L317.5 152.3L317.8 152.4L318.2 152.6L318.6 152.7L319 152.8L319.4 152.9L319.7 153.1L320.1 153.2L320.5 153.3L320.9 153.4L321.2 153.5L321.6 153.6L322 153.8L322.4 153.9L322.8 154L323.1 154.1L323.5 154.2L323.9 154.3L324.3 154.4L324.6 154.5L325 154.7L325.4 154.8L325.8 154.9L326.2 155L326.5 155.1L326.9 155.2L327.3 155.3L327.7 155.4L328 155.5L328.4 155.6L328.8 155.7L329.2 155.8L329.6 155.9L329.9 156L330.3 156.1L330.7 156.2L331.1 156.3L331.4 156.4L331.8 156.5L332.2 156.6L332.6 156.7L333 156.8L333.3 156.9L333.7 157L334.1 157L334.5 157.1L334.8 157.2L335.2 157.3L335.6 157.4L336 157.5L336.4 157.6L336.7 157.7L337.1 157.8L337.5 157.8L337.9 157.9L338.2 158L338.6 158.1L339 158.2L339.4 158.3L339.8 158.4L340.1 158.4L340.5 158.5L340.9 158.6L341.3 158.7L341.6 158.8L342 158.8L342.4 158.9L342.8 159L343.2 159.1L343.5 159.2L343.9 159.2L344.3 159.3L344.7 159.4L345 159.5L345.4 159.5L345.8 159.6L346.2 159.7L346.6 159.8L346.9 159.8L347.3 159.9L347.7 160L348.1 160.1L348.4 160.1L348.8 160.2L349.2 160.3L349.6 160.4L350 160.4L350.3 160.5L350.7 160.6L351.1 160.6L351.5 160.7L351.8 160.8L352.2 160.8L352.6 160.9L353 161L353.4 161L353.7 161.1L354.1 161.2L354.5 161.2L354.9 161.3L355.2 161.4L355.6 161.4L356 161.5L356.4 161.6L356.8 161.6L357.1 161.7L357.5 161.8L357.9 161.8L358.3 161.9L358.6 162L359 162L359.4 162.1L359.8 162.1L360.2 162.2L360.5 162.3L360.9 162.3L361.3 162.4L361.7 162.4L362 162.5L362.4 162.6L362.8 162.6L363.2 162.7L363.6 162.7L363.9 162.8L364.3 162.8L364.7 162.9L365.1 163L365.4 163L365.8 163.1L366.2 163.1L366.6 163.2L367 163.2L367.3 163.3L367.7 163.4L368.1 163.4L368.5 163.5L368.8 163.5L369.2 163.6L369.6 163.6L370 163.7L370.4 163.7L370.7 163.8L371.1 163.8L371.5 163.9L371.9 163.9L372.2 164L372.6 164L373 164.1L373.4 164.1L373.8 164.2L374.1 164.2L374.5 164.3L374.9 164.3L375.3 164.4L375.6 164.4L376 164.5L376.4 164.5L376.8 164.6L377.2 164.6L377.5 164.7L377.9 164.7L378.3 164.8L378.7 164.8L379 164.9L379.4 164.9L379.8 165L380.2 165L380.6 165.1L380.9 165.1L381.3 165.2L381.7 165.2L382.1 165.2L382.4 165.3L382.8 165.3L383.2 165.4L383.6 165.4L384 165.5L384.3 165.5L384.7 165.6L385.1 165.6L385.5 165.6L385.8 165.7L386.2 165.7L386.6 165.8L387 165.8L387.4 165.9L387.7 165.9L388.1 165.9L388.5 166L388.9 166L389.2 166.1L389.6 166.1L390 166.2"/>
<circle class="point" data-id="f-1" cx="262.5" cy="57.2" r="4.6"/>
<circle class="point" data-id="f-2" cx="220" cy="354.8" r="4.6"/>
<circle class="point" data-id="f-3" cx="283.8" cy="131.6" r="4.6"/>
<circle class="point" data-id="g-1" cx="368.8" cy="163.5" r="4.6"/>
<circle class="point" data-id="g-2" cx="71.2" cy="206" r="4.6"/>
<circle class="point" data-id="g-3" cx="294.4" cy="142.2" r="4.6"/>
<text class="label label-sm label-work" x="245.2" y="370" text-anchor="start">x = 3</text>
<text class="label label-sm label-work" x="390" y="222" text-anchor="end">y = 2</text>
<text class="label label-sm" x="216" y="50" text-anchor="end">x = 2</text>
<text class="label label-sm" x="54" y="178.8" text-anchor="start">y = 3</text>
<text class="label label-sm" x="268.5" y="61.2" text-anchor="start">(4, 9)</text>
<text class="label label-sm" x="374.8" y="155.5" text-anchor="start">(9, 4)</text>
</g>
</svg>
<figcaption><strong>Rational inverse: the asymptotes swap too.</strong> f(x) = (2x + 1)/(x − 3), x ≠ 3, has range f(x) ≠ 2. Writing x = (2y + 1)/(y − 3) gives y = (3x + 1)/(x − 2), so f⁻¹ has domain x ≠ 2 (the old excluded <em>value of f</em>) and range f⁻¹(x) ≠ 3 (the old excluded <em>input</em>).</figcaption>
</figure>

### Step 6 — The four transformations of $y=f(x)$

**In plain words:** a change made **outside** the bracket acts on $y$ and does what it says. A change made **inside** the bracket acts on $x$ and does the opposite of what it seems to say.

**Mini example:** $y=(x-3)^2+2$ is $y=x^2$ moved **right** 3 (the $-3$ is inside) and **up** 2 (the $+2$ is outside). The vertex moves from $(0,0)$ to $(3,2)$.

**(a) Translations**

| Transformation | Effect | Vector |
|---|---|---|
| $y=f(x)+a$ | shift **up** $a$ (if $a>0$) | $\binom{0}{a}$ |
| $y=f(x+a)$ | shift **left** $a$ (if $a>0$) | $\binom{-a}{0}$ |

The $x$-direction one is the classic trap. When $a$ is positive, $f(x+a)$ moves the graph **left**, not right. This is because replacing $x$ with $x+a$ makes the function reach each old value $a$ units *earlier*.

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

Cambridge expects the exact words **translation, reflection, stretch**. Words like "flip" or "shift" are fine in rough work, but final answers need the exact terms. Always name the axis or direction, and give the vector or scale factor.

**When the graph is supplied instead of the equation.** Transform the key points, not the curve. Under $y=f(x+a)+b$ a point $(x,y)$ moves to $(x-a,\,y+b)$; under $y=pf(x)$ it moves to $(x,\,py)$; under $y=f(qx)$ it moves to $\left(\dfrac xq,\,y\right)$. Example: the graph of $y=f(x)$ runs from $A(-2,1)$ through the minimum $B(1,-3)$ to $C(4,5)$. For $y=2f(x-1)$ each point goes to $(x+1,\,2y)$, giving $A'(-1,2)$, $B'(2,-6)$, $C'(5,10)$: domain $-1\leq x\leq5$, range $-6\leq y\leq10$. For $y=f(-x)$ each point goes to $(-x,y)$: $A''(2,1)$, $B''(-1,-3)$, $C''(-4,5)$, domain $-4\leq x\leq2$. Always label the new end points and turning points with their coordinates.

<figure class="graph graph--wide" id="fig-func-transform-four">
<svg viewBox="0 0 740 290" width="100%" role="img" aria-label="Four copies of the cubic y equals x cubed minus 3x, whose turning points are (minus 1, 2) and (1, minus 2). Each panel shows the dashed original and the solid image: f of x plus 2 moves the turning points to (minus 1, 4) and (1, 0); f of x minus 2 moves them to (1, 2) and (3, minus 2); f of 2x moves them to (minus 0.5, 2) and (0.5, minus 2); minus f of x moves them to (minus 1, minus 2) and (1, 2).">
<g class="panel" data-frame="-3 4 -5 6 25 52 150 170">
<text class="panel-title" x="100" y="40" text-anchor="middle">y = f(x) + 2</text>
<path class="axis" d="M25 144.7H175"/>
<path class="axis" d="M89.3 222V52"/>
<path class="axis-head" d="M182 144.7L172 140.2L172 149.2Z"/>
<path class="axis-head" d="M89.3 45L84.8 55L93.8 55Z"/>
<text class="label label-sm" x="179" y="164.7" text-anchor="end">x</text>
<text class="label label-sm" x="99.3" y="56">y</text>
<text class="tick-num" x="81.3" y="161.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,-3,0" d="M40.4 222L40.6 220.4L41.2 214.9L41.9 209.5L42.5 204.3L43.1 199.3L43.8 194.5L44.4 189.8L45 185.3L45.6 181L46.2 176.8L46.9 172.8L47.5 168.9L48.1 165.2L48.8 161.6L49.4 158.2L50 155L50.6 151.8L51.2 148.9L51.9 146L52.5 143.3L53.1 140.8L53.8 138.3L54.4 136L55 133.8L55.6 131.8L56.2 129.9L56.9 128.1L57.5 126.4L58.1 124.8L58.8 123.4L59.4 122L60 120.8L60.6 119.7L61.2 118.7L61.9 117.8L62.5 117L63.1 116.2L63.8 115.6L64.4 115.1L65 114.7L65.6 114.3L66.2 114.1L66.9 113.9L67.5 113.8L68.1 113.8L68.8 113.9L69.4 114L70 114.3L70.6 114.6L71.2 114.9L71.9 115.3L72.5 115.8L73.1 116.4L73.8 117L74.4 117.7L75 118.4L75.6 119.2L76.2 120L76.9 120.9L77.5 121.8L78.1 122.8L78.8 123.8L79.4 124.8L80 125.9L80.6 127L81.2 128.2L81.9 129.3L82.5 130.5L83.1 131.8L83.8 133L84.4 134.3L85 135.6L85.6 136.9L86.2 138.2L86.9 139.5L87.5 140.9L88.1 142.2L88.8 143.6L89.4 144.9L90 146.3L90.6 147.6L91.2 149L91.9 150.3L92.5 151.6L93.1 152.9L93.8 154.2L94.4 155.5L95 156.8L95.6 158L96.2 159.3L96.9 160.5L97.5 161.6L98.1 162.8L98.8 163.9L99.4 164.9L100 166L100.6 167L101.2 167.9L101.9 168.8L102.5 169.7L103.1 170.5L103.8 171.3L104.4 172L105 172.6L105.6 173.2L106.2 173.8L106.9 174.2L107.5 174.6L108.1 175L108.8 175.3L109.4 175.5L110 175.6L110.6 175.6L111.3 175.6L111.9 175.5L112.5 175.3L113.1 175L113.8 174.7L114.4 174.2L115 173.7L115.6 173L116.3 172.3L116.9 171.4L117.5 170.5L118.1 169.5L118.8 168.3L119.4 167L120 165.7L120.6 164.2L121.2 162.6L121.9 160.9L122.5 159L123.1 157.1L123.8 155L124.4 152.8L125 150.5L125.6 148L126.2 145.4L126.9 142.6L127.5 139.8L128.1 136.7L128.8 133.6L129.4 130.3L130 126.8L130.6 123.2L131.2 119.5L131.9 115.5L132.5 111.5L133.1 107.2L133.8 102.9L134.4 98.3L135 93.6L135.6 88.7L136.2 83.6L136.9 78.4L137.5 73L138.1 67.4L138.8 61.7L139.4 55.7L139.8 52"/>
<path class="curve" data-fn="poly:1,0,-3,2" d="M37.3 222L37.5 219.9L38.1 213.4L38.8 207.2L39.4 201.1L40 195.2L40.6 189.5L41.2 184L41.9 178.6L42.5 173.4L43.1 168.4L43.8 163.6L44.4 158.9L45 154.4L45.6 150.1L46.2 145.9L46.9 141.9L47.5 138L48.1 134.3L48.8 130.7L49.4 127.3L50 124L50.6 120.9L51.2 118L51.9 115.1L52.5 112.4L53.1 109.8L53.8 107.4L54.4 105.1L55 102.9L55.6 100.9L56.2 99L56.9 97.2L57.5 95.5L58.1 93.9L58.8 92.5L59.4 91.1L60 89.9L60.6 88.8L61.2 87.8L61.9 86.9L62.5 86L63.1 85.3L63.8 84.7L64.4 84.2L65 83.8L65.6 83.4L66.2 83.2L66.9 83L67.5 82.9L68.1 82.9L68.8 83L69.4 83.1L70 83.4L70.6 83.6L71.2 84L71.9 84.4L72.5 84.9L73.1 85.5L73.8 86.1L74.4 86.8L75 87.5L75.6 88.3L76.2 89.1L76.9 90L77.5 90.9L78.1 91.9L78.8 92.9L79.4 93.9L80 95L80.6 96.1L81.2 97.2L81.9 98.4L82.5 99.6L83.1 100.9L83.8 102.1L84.4 103.4L85 104.7L85.6 106L86.2 107.3L86.9 108.6L87.5 110L88.1 111.3L88.8 112.7L89.4 114L90 115.4L90.6 116.7L91.2 118.1L91.9 119.4L92.5 120.7L93.1 122L93.8 123.3L94.4 124.6L95 125.9L95.6 127.1L96.2 128.4L96.9 129.6L97.5 130.7L98.1 131.9L98.8 133L99.4 134L100 135.1L100.6 136.1L101.2 137L101.9 137.9L102.5 138.8L103.1 139.6L103.8 140.4L104.4 141.1L105 141.7L105.6 142.3L106.2 142.9L106.9 143.3L107.5 143.7L108.1 144.1L108.8 144.3L109.4 144.5L110 144.7L110.6 144.7L111.3 144.7L111.9 144.6L112.5 144.4L113.1 144.1L113.8 143.8L114.4 143.3L115 142.7L115.6 142.1L116.3 141.4L116.9 140.5L117.5 139.6L118.1 138.5L118.8 137.4L119.4 136.1L120 134.8L120.6 133.3L121.2 131.7L121.9 130L122.5 128.1L123.1 126.2L123.8 124.1L124.4 121.9L125 119.5L125.6 117.1L126.2 114.5L126.9 111.7L127.5 108.8L128.1 105.8L128.8 102.7L129.4 99.4L130 95.9L130.6 92.3L131.2 88.5L131.9 84.6L132.5 80.6L133.1 76.3L133.8 71.9L134.4 67.4L135 62.7L135.6 57.8L136.2 52.7L136.3 52"/>
<circle class="point-key" data-id="turn-a" cx="67.9" cy="82.9" r="4.6"/>
<circle class="point-key" data-id="turn-b" cx="110.7" cy="144.7" r="4.6"/>
<text class="label label-sm label-work" x="100" y="248" text-anchor="middle">translate up 2</text>
<text class="label label-sm" x="100" y="268" text-anchor="middle">(−1, 4) and (1, 0)</text>
</g>
<g class="panel" data-frame="-3 4 -5 6 210 52 150 170">
<text class="panel-title" x="285" y="40" text-anchor="middle">y = f(x − 2)</text>
<path class="axis" d="M210 144.7H360"/>
<path class="axis" d="M274.3 222V52"/>
<path class="axis-head" d="M367 144.7L357 140.2L357 149.2Z"/>
<path class="axis-head" d="M274.3 45L269.8 55L278.8 55Z"/>
<text class="label label-sm" x="364" y="164.7" text-anchor="end">x</text>
<text class="label label-sm" x="284.3" y="56">y</text>
<text class="tick-num" x="266.3" y="161.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,-3,0" d="M225.4 222L225.6 220.4L226.2 214.9L226.9 209.5L227.5 204.3L228.1 199.3L228.8 194.5L229.4 189.8L230 185.3L230.6 181L231.2 176.8L231.9 172.8L232.5 168.9L233.1 165.2L233.8 161.6L234.4 158.2L235 155L235.6 151.8L236.2 148.9L236.9 146L237.5 143.3L238.1 140.8L238.8 138.3L239.4 136L240 133.8L240.6 131.8L241.2 129.9L241.9 128.1L242.5 126.4L243.1 124.8L243.8 123.4L244.4 122L245 120.8L245.6 119.7L246.2 118.7L246.9 117.8L247.5 117L248.1 116.2L248.8 115.6L249.4 115.1L250 114.7L250.6 114.3L251.2 114.1L251.9 113.9L252.5 113.8L253.1 113.8L253.8 113.9L254.4 114L255 114.3L255.6 114.6L256.2 114.9L256.9 115.3L257.5 115.8L258.1 116.4L258.8 117L259.4 117.7L260 118.4L260.6 119.2L261.2 120L261.9 120.9L262.5 121.8L263.1 122.8L263.8 123.8L264.4 124.8L265 125.9L265.6 127L266.2 128.2L266.9 129.3L267.5 130.5L268.1 131.8L268.8 133L269.4 134.3L270 135.6L270.6 136.9L271.2 138.2L271.9 139.5L272.5 140.9L273.1 142.2L273.8 143.6L274.4 144.9L275 146.3L275.6 147.6L276.2 149L276.9 150.3L277.5 151.6L278.1 152.9L278.8 154.2L279.4 155.5L280 156.8L280.6 158L281.2 159.3L281.9 160.5L282.5 161.6L283.1 162.8L283.8 163.9L284.4 164.9L285 166L285.6 167L286.2 167.9L286.9 168.8L287.5 169.7L288.1 170.5L288.8 171.3L289.4 172L290 172.6L290.6 173.2L291.2 173.8L291.9 174.2L292.5 174.6L293.1 175L293.8 175.3L294.4 175.5L295 175.6L295.6 175.6L296.2 175.6L296.9 175.5L297.5 175.3L298.1 175L298.8 174.7L299.4 174.2L300 173.7L300.6 173L301.2 172.3L301.9 171.4L302.5 170.5L303.1 169.5L303.8 168.3L304.4 167L305 165.7L305.6 164.2L306.2 162.6L306.9 160.9L307.5 159L308.1 157.1L308.8 155L309.4 152.8L310 150.5L310.6 148L311.2 145.4L311.9 142.6L312.5 139.8L313.1 136.7L313.8 133.6L314.4 130.3L315 126.8L315.6 123.2L316.2 119.5L316.9 115.5L317.5 111.5L318.1 107.2L318.8 102.9L319.4 98.3L320 93.6L320.6 88.7L321.2 83.6L321.9 78.4L322.5 73L323.1 67.4L323.8 61.7L324.4 55.7L324.8 52"/>
<path class="curve" data-fn="poly:1,-6,9,-2" d="M268.3 222L268.8 218L269.4 212.6L270 207.3L270.6 202.2L271.2 197.2L271.9 192.5L272.5 187.9L273.1 183.4L273.8 179.2L274.4 175.1L275 171.1L275.6 167.3L276.2 163.7L276.9 160.2L277.5 156.8L278.1 153.6L278.8 150.5L279.4 147.6L280 144.8L280.6 142.2L281.2 139.7L281.9 137.3L282.5 135.1L283.1 133L283.8 131L284.4 129.1L285 127.3L285.6 125.7L286.2 124.2L286.9 122.8L287.5 121.5L288.1 120.3L288.8 119.2L289.4 118.3L290 117.4L290.6 116.6L291.2 116L291.9 115.4L292.5 114.9L293.1 114.5L293.8 114.2L294.4 114L295 113.9L295.6 113.8L296.2 113.8L296.9 114L297.5 114.1L298.1 114.4L298.8 114.7L299.4 115.1L300 115.5L300.6 116.1L301.2 116.6L301.9 117.3L302.5 118L303.1 118.7L303.8 119.5L304.4 120.4L305 121.3L305.6 122.2L306.2 123.2L306.9 124.2L307.5 125.3L308.1 126.4L308.8 127.5L309.4 128.7L310 129.8L310.6 131.1L311.2 132.3L311.9 133.6L312.5 134.8L313.1 136.1L313.8 137.4L314.4 138.8L315 140.1L315.6 141.4L316.2 142.8L316.9 144.1L317.5 145.5L318.1 146.9L318.8 148.2L319.4 149.5L320 150.9L320.6 152.2L321.2 153.5L321.9 154.8L322.5 156.1L323.1 157.3L323.8 158.6L324.4 159.8L325 161L325.6 162.1L326.2 163.2L326.9 164.3L327.5 165.4L328.1 166.4L328.8 167.4L329.4 168.3L330 169.2L330.6 170L331.2 170.8L331.9 171.6L332.5 172.3L333.1 172.9L333.8 173.5L334.4 174L335 174.4L335.6 174.8L336.2 175.1L336.9 175.4L337.5 175.5L338.1 175.6L338.8 175.6L339.4 175.6L340 175.4L340.6 175.2L341.2 174.9L341.9 174.5L342.5 174L343.1 173.4L343.8 172.7L344.4 171.9L345 171L345.6 170.1L346.2 169L346.9 167.8L347.5 166.5L348.1 165.1L348.8 163.5L349.4 161.9L350 160.1L350.6 158.2L351.2 156.2L351.9 154.1L352.5 151.8L353.1 149.4L353.8 146.9L354.4 144.2L355 141.4L355.6 138.5L356.2 135.4L356.9 132.2L357.5 128.8L358.1 125.3L358.8 121.6L359.4 117.8L360 113.8"/>
<circle class="point-key" data-id="turn-a" cx="295.7" cy="113.8" r="4.6"/>
<circle class="point-key" data-id="turn-b" cx="338.6" cy="175.6" r="4.6"/>
<text class="label label-sm label-work" x="285" y="248" text-anchor="middle">translate right 2</text>
<text class="label label-sm" x="285" y="268" text-anchor="middle">(1, 2) and (3, −2)</text>
</g>
<g class="panel" data-frame="-3 4 -5 6 395 52 150 170">
<text class="panel-title" x="470" y="40" text-anchor="middle">y = f(2x)</text>
<path class="axis" d="M395 144.7H545"/>
<path class="axis" d="M459.3 222V52"/>
<path class="axis-head" d="M552 144.7L542 140.2L542 149.2Z"/>
<path class="axis-head" d="M459.3 45L454.8 55L463.8 55Z"/>
<text class="label label-sm" x="549" y="164.7" text-anchor="end">x</text>
<text class="label label-sm" x="469.3" y="56">y</text>
<text class="tick-num" x="451.3" y="161.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,-3,0" d="M410.4 222L410.6 220.4L411.2 214.9L411.9 209.5L412.5 204.3L413.1 199.3L413.8 194.5L414.4 189.8L415 185.3L415.6 181L416.2 176.8L416.9 172.8L417.5 168.9L418.1 165.2L418.8 161.6L419.4 158.2L420 155L420.6 151.8L421.2 148.9L421.9 146L422.5 143.3L423.1 140.8L423.8 138.3L424.4 136L425 133.8L425.6 131.8L426.2 129.9L426.9 128.1L427.5 126.4L428.1 124.8L428.8 123.4L429.4 122L430 120.8L430.6 119.7L431.2 118.7L431.9 117.8L432.5 117L433.1 116.2L433.8 115.6L434.4 115.1L435 114.7L435.6 114.3L436.2 114.1L436.9 113.9L437.5 113.8L438.1 113.8L438.8 113.9L439.4 114L440 114.3L440.6 114.6L441.2 114.9L441.9 115.3L442.5 115.8L443.1 116.4L443.8 117L444.4 117.7L445 118.4L445.6 119.2L446.2 120L446.9 120.9L447.5 121.8L448.1 122.8L448.8 123.8L449.4 124.8L450 125.9L450.6 127L451.2 128.2L451.9 129.3L452.5 130.5L453.1 131.8L453.8 133L454.4 134.3L455 135.6L455.6 136.9L456.2 138.2L456.9 139.5L457.5 140.9L458.1 142.2L458.8 143.6L459.4 144.9L460 146.3L460.6 147.6L461.2 149L461.9 150.3L462.5 151.6L463.1 152.9L463.8 154.2L464.4 155.5L465 156.8L465.6 158L466.2 159.3L466.9 160.5L467.5 161.6L468.1 162.8L468.8 163.9L469.4 164.9L470 166L470.6 167L471.2 167.9L471.9 168.8L472.5 169.7L473.1 170.5L473.8 171.3L474.4 172L475 172.6L475.6 173.2L476.2 173.8L476.9 174.2L477.5 174.6L478.1 175L478.8 175.3L479.4 175.5L480 175.6L480.6 175.6L481.2 175.6L481.9 175.5L482.5 175.3L483.1 175L483.8 174.7L484.4 174.2L485 173.7L485.6 173L486.2 172.3L486.9 171.4L487.5 170.5L488.1 169.5L488.8 168.3L489.4 167L490 165.7L490.6 164.2L491.2 162.6L491.9 160.9L492.5 159L493.1 157.1L493.8 155L494.4 152.8L495 150.5L495.6 148L496.2 145.4L496.9 142.6L497.5 139.8L498.1 136.7L498.8 133.6L499.4 130.3L500 126.8L500.6 123.2L501.2 119.5L501.9 115.5L502.5 111.5L503.1 107.2L503.8 102.9L504.4 98.3L505 93.6L505.6 88.7L506.2 83.6L506.9 78.4L507.5 73L508.1 67.4L508.8 61.7L509.4 55.7L509.8 52"/>
<path class="curve" data-fn="poly:8,0,-6,0" d="M434.9 222L435 219.6L435.6 208.8L436.2 198.6L436.9 189.2L437.5 180.4L438.1 172.2L438.8 164.7L439.4 157.7L440 151.4L440.6 145.6L441.2 140.4L441.9 135.7L442.5 131.5L443.1 127.8L443.8 124.6L444.4 121.9L445 119.5L445.6 117.6L446.2 116.2L446.9 115L447.5 114.3L448.1 113.9L448.8 113.8L449.4 114.1L450 114.6L450.6 115.4L451.2 116.5L451.9 117.8L452.5 119.3L453.1 121L453.8 122.9L454.4 125L455 127.2L455.6 129.5L456.2 131.9L456.9 134.5L457.5 137.1L458.1 139.7L458.8 142.4L459.4 145.1L460 147.8L460.6 150.5L461.2 153.1L461.9 155.7L462.5 158.2L463.1 160.6L463.8 162.9L464.4 165.1L465 167.1L465.6 169L466.2 170.6L466.9 172.1L467.5 173.3L468.1 174.3L468.8 175L469.4 175.5L470 175.6L470.6 175.5L471.2 175L471.9 174.1L472.5 172.9L473.1 171.3L473.8 169.3L474.4 166.9L475 164L475.6 160.6L476.2 156.8L476.9 152.5L477.5 147.6L478.1 142.2L478.8 136.3L479.4 129.8L480 122.7L480.6 115L481.2 106.6L481.9 97.6L482.5 88L483.1 77.7L483.8 66.6L484.4 54.9L484.5 52"/>
<circle class="point-key" data-id="turn-a" cx="448.6" cy="113.8" r="4.6"/>
<circle class="point-key" data-id="turn-b" cx="470" cy="175.6" r="4.6"/>
<text class="label label-sm label-work" x="470" y="248" text-anchor="middle">x-stretch, factor ½</text>
<text class="label label-sm" x="470" y="268" text-anchor="middle">(−0.5, 2) and (0.5, −2)</text>
</g>
<g class="panel" data-frame="-3 4 -5 6 580 52 150 170">
<text class="panel-title" x="655" y="40" text-anchor="middle">y = −f(x)</text>
<path class="axis" d="M580 144.7H730"/>
<path class="axis" d="M644.3 222V52"/>
<path class="axis-head" d="M737 144.7L727 140.2L727 149.2Z"/>
<path class="axis-head" d="M644.3 45L639.8 55L648.8 55Z"/>
<text class="label label-sm" x="734" y="164.7" text-anchor="end">x</text>
<text class="label label-sm" x="654.3" y="56">y</text>
<text class="tick-num" x="636.3" y="161.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,-3,0" d="M595.4 222L595.6 220.4L596.2 214.9L596.9 209.5L597.5 204.3L598.1 199.3L598.8 194.5L599.4 189.8L600 185.3L600.6 181L601.2 176.8L601.9 172.8L602.5 168.9L603.1 165.2L603.8 161.6L604.4 158.2L605 155L605.6 151.8L606.2 148.9L606.9 146L607.5 143.3L608.1 140.8L608.8 138.3L609.4 136L610 133.8L610.6 131.8L611.2 129.9L611.9 128.1L612.5 126.4L613.1 124.8L613.8 123.4L614.4 122L615 120.8L615.6 119.7L616.2 118.7L616.9 117.8L617.5 117L618.1 116.2L618.8 115.6L619.4 115.1L620 114.7L620.6 114.3L621.2 114.1L621.9 113.9L622.5 113.8L623.1 113.8L623.8 113.9L624.4 114L625 114.3L625.6 114.6L626.2 114.9L626.9 115.3L627.5 115.8L628.1 116.4L628.8 117L629.4 117.7L630 118.4L630.6 119.2L631.2 120L631.9 120.9L632.5 121.8L633.1 122.8L633.8 123.8L634.4 124.8L635 125.9L635.6 127L636.2 128.2L636.9 129.3L637.5 130.5L638.1 131.8L638.8 133L639.4 134.3L640 135.6L640.6 136.9L641.2 138.2L641.9 139.5L642.5 140.9L643.1 142.2L643.8 143.6L644.4 144.9L645 146.3L645.6 147.6L646.2 149L646.9 150.3L647.5 151.6L648.1 152.9L648.8 154.2L649.4 155.5L650 156.8L650.6 158L651.2 159.3L651.9 160.5L652.5 161.6L653.1 162.8L653.8 163.9L654.4 164.9L655 166L655.6 167L656.2 167.9L656.9 168.8L657.5 169.7L658.1 170.5L658.8 171.3L659.4 172L660 172.6L660.6 173.2L661.2 173.8L661.9 174.2L662.5 174.6L663.1 175L663.8 175.3L664.4 175.5L665 175.6L665.6 175.6L666.2 175.6L666.9 175.5L667.5 175.3L668.1 175L668.8 174.7L669.4 174.2L670 173.7L670.6 173L671.2 172.3L671.9 171.4L672.5 170.5L673.1 169.5L673.8 168.3L674.4 167L675 165.7L675.6 164.2L676.2 162.6L676.9 160.9L677.5 159L678.1 157.1L678.8 155L679.4 152.8L680 150.5L680.6 148L681.2 145.4L681.9 142.6L682.5 139.8L683.1 136.7L683.8 133.6L684.4 130.3L685 126.8L685.6 123.2L686.2 119.5L686.9 115.5L687.5 111.5L688.1 107.2L688.8 102.9L689.4 98.3L690 93.6L690.6 88.7L691.2 83.6L691.9 78.4L692.5 73L693.1 67.4L693.8 61.7L694.4 55.7L694.8 52"/>
<path class="curve" data-fn="poly:-1,0,3,0" d="M593.8 52L594.4 57.4L595 63.3L595.6 69L596.2 74.6L596.9 79.9L597.5 85.1L598.1 90.1L598.8 95L599.4 99.6L600 104.1L600.6 108.5L601.2 112.7L601.9 116.7L602.5 120.5L603.1 124.3L603.8 127.8L604.4 131.2L605 134.5L605.6 137.6L606.2 140.6L606.9 143.4L607.5 146.1L608.1 148.7L608.8 151.1L609.4 153.4L610 155.6L610.6 157.7L611.2 159.6L611.9 161.4L612.5 163.1L613.1 164.6L613.8 166.1L614.4 167.4L615 168.6L615.6 169.8L616.2 170.8L616.9 171.7L617.5 172.5L618.1 173.2L618.8 173.8L619.4 174.3L620 174.8L620.6 175.1L621.2 175.4L621.9 175.5L622.5 175.6L623.1 175.6L623.8 175.6L624.4 175.4L625 175.2L625.6 174.9L626.2 174.5L626.9 174.1L627.5 173.6L628.1 173.1L628.8 172.5L629.4 171.8L630 171.1L630.6 170.3L631.2 169.5L631.9 168.6L632.5 167.7L633.1 166.7L633.8 165.7L634.4 164.6L635 163.6L635.6 162.4L636.2 161.3L636.9 160.1L637.5 158.9L638.1 157.7L638.8 156.4L639.4 155.2L640 153.9L640.6 152.6L641.2 151.3L641.9 149.9L642.5 148.6L643.1 147.2L643.8 145.9L644.4 144.5L645 143.2L645.6 141.8L646.2 140.5L646.9 139.2L647.5 137.8L648.1 136.5L648.8 135.2L649.4 133.9L650 132.7L650.6 131.4L651.2 130.2L651.9 129L652.5 127.8L653.1 126.7L653.8 125.6L654.4 124.5L655 123.5L655.6 122.5L656.2 121.5L656.9 120.6L657.5 119.8L658.1 118.9L658.8 118.2L659.4 117.5L660 116.8L660.6 116.2L661.2 115.7L661.9 115.2L662.5 114.8L663.1 114.5L663.8 114.2L664.4 114L665 113.9L665.6 113.8L666.2 113.8L666.9 114L667.5 114.1L668.1 114.4L668.8 114.8L669.4 115.2L670 115.8L670.6 116.4L671.2 117.2L671.9 118L672.5 119L673.1 120L673.8 121.2L674.4 122.4L675 123.8L675.6 125.3L676.2 126.9L676.9 128.6L677.5 130.4L678.1 132.4L678.8 134.5L679.4 136.7L680 139L680.6 141.5L681.2 144.1L681.9 146.8L682.5 149.7L683.1 152.7L683.8 155.9L684.4 159.2L685 162.6L685.6 166.2L686.2 170L686.9 173.9L687.5 178L688.1 182.2L688.8 186.6L689.4 191.1L690 195.9L690.6 200.8L691.2 205.8L691.9 211L692.5 216.4L693.1 222"/>
<circle class="point-key" data-id="turn-a" cx="622.9" cy="175.6" r="4.6"/>
<circle class="point-key" data-id="turn-b" cx="665.7" cy="113.8" r="4.6"/>
<text class="label label-sm label-work" x="655" y="248" text-anchor="middle">reflect in the x-axis</text>
<text class="label label-sm" x="655" y="268" text-anchor="middle">(−1, −2) and (1, 2)</text>
</g>
</svg>
<figcaption><strong>Follow the two turning points.</strong> Dashed = y = f(x) with f(x) = x³ − 3x, turning points (−1, 2) and (1, −2). Outside the bracket (f(x) + a, af(x), −f(x)) the <em>y</em>-coordinate changes in the way you expect; inside the bracket (f(x + a), f(ax)) the <em>x</em>-coordinate changes the opposite way: f(x − 2) moves right, f(2x) squeezes.</figcaption>
</figure>

### Step 7 — Combined transformations (where order matters)

**In plain words:** if the two changes act on different axes, the order does not matter. If they act on the same axis, the order changes the numbers, so factor the bracket first and say which order you are using.

- If the two transformations act on **different axes** (one is an $x$-direction change, the other a $y$-direction change), they're independent — describe each fully, and either order is correct.
- If **both** transformations act on the **same axis** (for example $f(3x-6)$, two $x$-direction changes), the order changes the numbers you must give. First factor the bracket: write $bx+c$ as $b\left(x+\frac{c}{b}\right)$. Then choose one order:
  - *(i)* stretch (using $b$), then translate (using $\frac{c}{b}$); or
  - *(ii)* translate (using $c$), then stretch (using $b$).

  Both are correct *if you say which order you used and give the matching numbers*. The most common error is mixing the numbers from one order with the description of the other.
- **Reflections count as same-axis operations too.** A reflection in the $y$-axis ($f(-x)$) acts in the $x$-direction. So it is on the "same axis" as any other $x$-direction change, such as a translation or stretch in $x$. The warning that order matters applies to a reflection plus a translation, just as it does to a stretch plus a translation (see Example 9).
- **A memory aid (it does not replace factoring):**
  - For **vertical** ($y$-direction) combinations, the order of the graph changes matches normal arithmetic. In $y=af(x)+d$ you multiply by $a$, then add $d$, and the transformations happen in that same order. No factoring is needed, because $x$ is not touched.
  - For **horizontal** ($x$-direction) combinations, the order runs **opposite** to the arithmetic inside the bracket. That is *why* reading a translation straight off an unfactored $bx+c$ goes wrong.
  - This is why Step 7 says "factor the bracket first". It reliably gives the correct numbers, whichever of the two valid orders you choose (see Example 8).

**Domain and range after a transformation.** If $f$ has domain $p\leq x<q$, then $y=f(ax+b)$ needs $p\leq ax+b<q$; solve for $x$ and reverse the inequalities if $a$ is negative. For $f$ on $-1\leq x<4$ and $y=f(2x+3)$: $-1\leq2x+3<4$ gives $-2\leq x<\tfrac12$. Ranges change through the outside operations: if $f$ has range $-1\leq f(x)<8$, then $-2f(x)$ has range $-16<y\leq2$ (the inequalities reverse because of the negative factor) and $-2f(x)+1$ has range $-15<y\leq3$.

<figure class="graph graph--wide" id="fig-func-combined-order">
<svg viewBox="0 0 740 350" width="100%" role="img" aria-label="Two pairs of combined transformations of y equals x squared, shown with the dashed original. Left, in the y-direction: stretching by 2 then moving up 3 gives y equals 2x squared plus 3 with vertex (0, 3), but moving up 3 then stretching by 2 gives y equals 2x squared plus 6 with vertex (0, 6). Right, in the x-direction: stretching by one half then moving right 1 gives vertex (1, 0), but moving right 1 then stretching gives vertex (one half, 0).">
<g class="panel" data-frame="-3 3 -1 14 40 56 300 230">
<text class="panel-title" x="190" y="44" text-anchor="middle">two y-direction steps</text>
<path class="axis" d="M40 270.7H340"/>
<path class="axis" d="M190 286V56"/>
<path class="axis-head" d="M347 270.7L337 266.2L337 275.2Z"/>
<path class="axis-head" d="M190 49L185.5 59L194.5 59Z"/>
<text class="label label-sm" x="344" y="290.7" text-anchor="end">x</text>
<text class="label label-sm" x="200" y="60">y</text>
<path class="tick" d="M90 267.2V274.2"/>
<text class="tick-num" x="90" y="288.7" text-anchor="middle">−2</text>
<path class="tick" d="M290 267.2V274.2"/>
<text class="tick-num" x="290" y="288.7" text-anchor="middle">2</text>
<path class="tick" d="M186.5 224.7H193.5"/>
<text class="tick-num" x="179" y="228.7" text-anchor="end">3</text>
<path class="tick" d="M186.5 178.7H193.5"/>
<text class="tick-num" x="179" y="182.7" text-anchor="end">6</text>
<text class="tick-num" x="182" y="287.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,0" d="M40 132.7Q190 408.7 340 132.7"/>
<path class="curve" data-fn="poly:2,0,3" d="M72.7 56Q190 393.3 307.3 56"/>
<path class="curve-2" data-fn="poly:2,0,6" d="M90 56Q190 301.3 290 56"/>
<circle class="point-key" data-id="vertex-a" cx="190" cy="224.7" r="4.6"/>
<circle class="point-key" data-id="vertex-b" cx="190" cy="178.7" r="4.6"/>
<text class="label label-sm" x="198" y="240.7" text-anchor="start">A: (0, 3)</text>
<text class="label label-sm" x="198" y="194.7" text-anchor="start">B: (0, 6)</text>
<text class="label label-sm label-work" x="190" y="320" text-anchor="middle">A: ×2 first, then up 3 → y = 2x² + 3</text>
<text class="label label-sm" x="190" y="340" text-anchor="middle">B: up 3 first, then ×2 → y = 2x² + 6</text>
</g>
<g class="panel" data-frame="-1 3 -1 10 400 56 300 230">
<text class="panel-title" x="550" y="44" text-anchor="middle">two x-direction steps</text>
<path class="axis" d="M400 265.1H700"/>
<path class="axis" d="M475 286V56"/>
<path class="axis-head" d="M707 265.1L697 260.6L697 269.6Z"/>
<path class="axis-head" d="M475 49L470.5 59L479.5 59Z"/>
<text class="label label-sm" x="704" y="285.1" text-anchor="end">x</text>
<text class="label label-sm" x="485" y="60">y</text>
<path class="tick" d="M550 261.6V268.6"/>
<text class="tick-num" x="550" y="283.1" text-anchor="middle">1</text>
<path class="tick" d="M625 261.6V268.6"/>
<text class="tick-num" x="625" y="283.1" text-anchor="middle">2</text>
<path class="tick" d="M471.5 181.5H478.5"/>
<text class="tick-num" x="464" y="185.5" text-anchor="end">4</text>
<text class="tick-num" x="467" y="282.1" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,0" d="M400 244.2Q550 327.8 700 76.9"/>
<path class="curve" data-fn="poly:4,-8,4" d="M431.4 56Q550 474.2 668.6 56"/>
<path class="curve-2" data-fn="poly:4,-4,1" d="M400 76.9Q515.5 463.5 631.1 56"/>
<circle class="point-key" data-id="vertex-a" cx="550" cy="265.1" r="4.6"/>
<circle class="point-key" data-id="vertex-b" cx="512.5" cy="265.1" r="4.6"/>
<text class="label label-sm" x="558" y="235.1" text-anchor="start">A: (1, 0)</text>
<text class="label label-sm" x="504.5" y="235.1" text-anchor="end">B: (½, 0)</text>
<text class="label label-sm label-work" x="550" y="320" text-anchor="middle">A: ×½ in x, then right 1 → y = 4(x − 1)²</text>
<text class="label label-sm" x="550" y="340" text-anchor="middle">B: right 1, then ×½ in x → y = (2x − 1)²</text>
</g>
</svg>
<figcaption><strong>Same axis, so the order changes the numbers.</strong> Both curves in each panel come from the same two steps applied in opposite orders, and they end up in different places (compare the two vertices). That is why a description such as “stretch, then translate” must always quote the numbers that match the stated order.</figcaption>
</figure>

<figure class="graph" id="fig-func-transform-domain">
<svg viewBox="0 0 560 380" width="100%" role="img" aria-label="Graph of f of x equals x squared minus 2x for x from minus 1 up to but not including 4, drawn dashed, and its image y equals f of x minus 3, plus 2, drawn solid for x from 2 up to but not including 7. An arrow shows the translation by 3 right and 2 up carrying the vertex (1, minus 1) to (4, 1), the start (minus 1, 3) to (2, 5) and the open end (4, 8) to (7, 10).">
<g class="panel" data-frame="-2 9 -3 12 60 36 470 310">
<path class="axis" d="M60 284H530"/>
<path class="axis" d="M145.5 346V36"/>
<path class="axis-head" d="M537 284L527 279.5L527 288.5Z"/>
<path class="axis-head" d="M145.5 29L141 39L150 39Z"/>
<text class="label label-sm" x="534" y="304" text-anchor="end">x</text>
<text class="label label-sm" x="155.5" y="40">y</text>
<path class="tick" d="M102.7 280.5V287.5"/>
<text class="tick-num" x="102.7" y="302" text-anchor="middle">−1</text>
<path class="tick" d="M188.2 280.5V287.5"/>
<text class="tick-num" x="188.2" y="302" text-anchor="middle">1</text>
<path class="tick" d="M230.9 280.5V287.5"/>
<text class="tick-num" x="230.9" y="302" text-anchor="middle">2</text>
<path class="tick" d="M316.4 280.5V287.5"/>
<text class="tick-num" x="316.4" y="302" text-anchor="middle">4</text>
<path class="tick" d="M444.5 280.5V287.5"/>
<text class="tick-num" x="444.5" y="302" text-anchor="middle">7</text>
<path class="tick" d="M142 304.7H149"/>
<text class="tick-num" x="134.5" y="308.7" text-anchor="end">−1</text>
<path class="tick" d="M142 263.3H149"/>
<text class="tick-num" x="134.5" y="267.3" text-anchor="end">1</text>
<path class="tick" d="M142 222H149"/>
<text class="tick-num" x="134.5" y="226" text-anchor="end">3</text>
<path class="tick" d="M142 180.7H149"/>
<text class="tick-num" x="134.5" y="184.7" text-anchor="end">5</text>
<path class="tick" d="M142 118.7H149"/>
<text class="tick-num" x="134.5" y="122.7" text-anchor="end">8</text>
<path class="tick" d="M142 77.3H149"/>
<text class="tick-num" x="134.5" y="81.3" text-anchor="end">10</text>
<text class="tick-num" x="137.5" y="301" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,-2,0" d="M102.7 222Q209.5 428.7 316.4 118.7"/>
<path class="curve" data-fn="poly:1,-8,17" d="M230.9 180.7Q337.7 387.3 444.5 77.3"/>
<path class="guide-arrow" d="M192.5 301.6L304.8 268"/>
<path class="guide-arrow-head" d="M310 266.4L303 272.2L301 265.5Z"/>
<circle class="point" data-id="f-start" cx="102.7" cy="222" r="4.6"/>
<circle class="point-open" data-id="f-end" cx="316.4" cy="118.7" r="4.6"/>
<circle class="point-key" data-id="f-vertex" cx="188.2" cy="304.7" r="4.6"/>
<circle class="point" data-id="g-start" cx="230.9" cy="180.7" r="4.6"/>
<circle class="point-open" data-id="g-end" cx="444.5" cy="77.3" r="4.6"/>
<circle class="point-key" data-id="g-vertex" cx="316.4" cy="263.3" r="4.6"/>
<text class="label label-sm" x="180.2" y="320.7" text-anchor="end">(1, −1)</text>
<text class="label label-sm" x="324.4" y="281.3" text-anchor="start">(4, 1)</text>
<text class="label label-sm" x="94.7" y="226" text-anchor="end">(−1, 3)</text>
<text class="label label-sm" x="222.9" y="184.7" text-anchor="end">(2, 5)</text>
<text class="label label-sm" x="324.4" y="122.7" text-anchor="start">(4, 8)</text>
<text class="label label-sm" x="452.5" y="81.3" text-anchor="start">(7, 10)</text>
<text class="label label-sm" x="154" y="108.3" text-anchor="start">y = f(x)</text>
<text class="label label-sm label-work" x="461.6" y="149.7" text-anchor="start">y = f(x − 3) + 2</text>
</g>
</svg>
<figcaption><strong>Transform the domain and range with the graph.</strong> f has domain −1 ≤ x &lt; 4 and range −1 ≤ f(x) &lt; 8. The image y = f(x − 3) + 2 is f translated by (3, 2): add 3 to every x (domain 2 ≤ x &lt; 7) and 2 to every y (range 1 ≤ y &lt; 10). Open and closed ends stay open and closed.</figcaption>
</figure>

### Step 8 — Reconstructing a function from conditions

**In plain words:** sometimes a question gives facts about a function instead of its formula. Turn each fact into an equation for the unknown constants. Then use any given restriction to choose between the answers.

**Example (linear, with a composite):** $f(x)=ax+b$ with $a>2$, $f(2)=7$ and $ff(1)=13$. From $f(2)=7$: $b=7-2a$. Then $ff(1)=f(a+b)=a(a+b)+b=13$. Substituting $b$ gives $a^2-5a+6=0$, so $a=2$ or $a=3$. The condition $a>2$ rejects $a=2$, leaving $a=3$, $b=1$. Check: $f(1)=4$, $f(4)=13$ ✓.

**Example (quadratic, from the vertex):** a quadratic has minimum point $(2,-1)$ and passes through $(0,3)$. Write $f(x)=a(x-2)^2-1$; then $3=4a-1$, so $a=1$ and $f(x)=x^2-4x+3$.


### Extension — piecewise-defined functions (not its own syllabus line, but examined)

A function can be defined by a *different rule on different pieces of the domain*, for example, $f(x)=3x-2$ for $-1\leq x\leq 1$ and $f(x)=\frac{4}{5-x}$ for $1<x\leq4$. Two adjustments to the methods above:
- **Range:** find the range of *each piece separately* (using Step 1's method on that piece's own restricted domain), then take the union.
- **Inverse:** find the inverse of *each piece separately*, as in Step 4. The domain of each piece of $f^{-1}$ is the **range of the same piece of $f$**. It is not the range of the whole function.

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

**$fg(x)=f(g(x))$** — $g$ acts first. Check: range of $g$ is $\mathbb{R}$; domain of $f$ is $[0,\infty)$. Since $\mathbb{R}\not\subseteq[0,\infty)$, $fg$ is **not** defined for every real $x$ — it only works where $g(x)\geq 0$, that is, $x\geq 3$.
$$fg(x)=f(x-3)=\sqrt{x-3}, \qquad x\geq 3$$

**$gf(x)=g(f(x))$** — $f$ acts first. Check: range of $f$ is $[0,\infty)$; domain of $g$ is $\mathbb{R}$. Since $[0,\infty)\subseteq\mathbb{R}$ always, $gf$ is defined over $f$'s **whole natural domain**:
$$gf(x)=g(\sqrt{x})=\sqrt{x}-3, \qquad x\geq 0$$

**Takeaway:** the two composites of the same pair of functions can have completely different valid domains — always check both directions separately, never assume symmetry.

### Example 4 — One-one check and finding an inverse, with a domain-restriction trap (syllabus example)

*$h:x\mapsto (2x+3)^2-4$ for $x<-\frac32$. Show $h$ is one-one, find $h^{-1}(x)$, and state its domain.*

**One-one check:** completing the square gives $h(x)=(2x+3)^2-4$. Its vertex (minimum) is at $x=-\frac32$. The domain $x<-\frac32$ is entirely to the *left* of the vertex, where $h$ is always **decreasing**. A function that only goes down can never repeat an output. So $h$ is one-one on this domain.

**Finding the inverse:** let $y=(2x+3)^2-4$.
$$y+4=(2x+3)^2 \implies 2x+3=\pm\sqrt{y+4}$$
Since $x<-\frac32$, we know $2x+3<0$, so we must take the **negative** root:
$$2x+3=-\sqrt{y+4} \implies x=\frac{-3-\sqrt{y+4}}{2}$$
$$h^{-1}(x)=\frac{-3-\sqrt{x+4}}{2}$$

**Domain of $h^{-1}$ — the trap:** it's tempting to say "$x>-4$ so the square root is real" and stop there, but the true requirement is $\text{domain of }h^{-1}=\text{range of }h$. Since $h$ is decreasing on $x<-\frac32$, as $x\to-\frac32^-$, $h(x)\to -4$ (not reached), and as $x\to-\infty$, $h(x)\to\infty$. So the range of $h$ is $(-4,\infty)$, giving:
$$\text{domain of } h^{-1}: \quad x>-4$$
Here the true domain *nearly* matches the "square root is real" condition ($x\geq-4$), but not quite. The true domain is the **strict** inequality $x>-4$. This is because $h$ gets close to $-4$ but never reaches it. So $x=-4$ is excluded, even though $\sqrt{x+4}$ is defined there. The difference between "looks defined" and "is actually in the range" can be this small, or much larger (Practice Q4 shows a larger case). Always find the domain from the actual range, not from where the formula looks defined.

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

One change acts on $x$ and the other on $y$, so they do not affect each other. "Translate left 2, then stretch $y$ by 3" and "stretch $y$ by 3, then translate left 2" are **both** correct, with the same numbers.

### Example 8 — Combined transformation, same axis (why the order changes the numbers)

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

Check Order B directly: $f(-x+3)=f(3-x)$ ✓. Both orders are correct. But the translation is "right 3" in Order A and "left 3" in Order B. This is the same same-axis warning as in Example 8, with a reflection in place of a stretch.

### Example 10 — Range and inverse of a piecewise-defined function

*$f$ is defined for $-1\leq x\leq 4$ by $f(x)=3x-2$ for $-1\leq x\leq 1$, and $f(x)=\dfrac{4}{5-x}$ for $1<x\leq 4$. Find the range of $f$, and find $f^{-1}$.*

**Range, piece by piece:**
- First piece, $3x-2$ on $[-1,1]$: linear and increasing, so it sweeps from $f(-1)=-5$ to $f(1)=1$. Range: $[-5,1]$.
- Second piece, $\frac{4}{5-x}$ on $(1,4]$: as $x$ increases, $5-x$ decreases (from $4$ towards $1$), so $\frac{4}{5-x}$ *increases* (from just above $1$ up to $\frac44=4$). Range: $(1,4]$.

Union: the overall range of $f$ is $-5\leq f(x)\leq 4$.

**Inverse, piece by piece:**
- First piece: $y=3x-2 \implies x=\dfrac{y+2}{3}$. This piece of $f^{-1}$ takes the domain equal to the range of this piece of $f$, that is, $-5\leq x\leq 1$: $\quad f^{-1}(x)=\dfrac{x+2}{3}$ for $-5\leq x\leq 1$.
- Second piece: $y=\dfrac{4}{5-x} \implies y(5-x)=4 \implies x=5-\dfrac4y$. Domain of this piece of $f^{-1}$ is the range of this piece of $f$, that is, $1<x\leq4$: $\quad f^{-1}(x)=5-\dfrac4x$ for $1<x\leq4$.

$$f^{-1}(x)=\begin{cases}\dfrac{x+2}{3} & -5\leq x\leq 1\\[4pt] 5-\dfrac4x & 1<x\leq4\end{cases}$$

*(This is a real, verified Cambridge 9709 Paper 11 Q10, June 2014 — see the Verified real exam-style questions section below.)*

---

## Tips & tricks (exam speed)

- **Domain first, always.** Before you find a range or an inverse, or check one-one, write the domain down. Most marks lost in this topic come from forgetting that the domain is restricted.
- **"Range of f⁻¹" is a free answer.** The range of $f^{-1}$ is always the domain of $f$. If you are asked for it, you do not need the formula for $f^{-1}$ at all.
- **Self-check an inverse instantly:** pick any value in the domain, for example, $x=a$, compute $f(a)=b$, then check $f^{-1}(b)=a$. Thirty seconds of arithmetic catches almost every algebra slip.
- **Not sure which function acts first?** Read $fg(x)$ out loud as "$f$ of $g$ of $x$". The function you say *last* ($g$) is the one that acts on $x$ first.
- **For transformations, follow two or three key points**, not the whole curve. Pick the intercepts or the turning point of the original graph. Apply the transformation to just those points, then sketch through them. This is much faster and more accurate than picturing the whole curve moving.
- **When both transformations are in the $x$-direction (or both in the $y$-direction), factor first.** Before you state a translation for a combined $x$-transformation, write $bx+c=b(x+\frac{c}{b})$. Reading the number straight off the unfactored bracket is how the order-dependent number gets mixed up.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Confusing domain with range.** E.g. stating "the domain of $g(x)=x^2$ is $[0,\infty)$" — that's the *range*; the domain (unless restricted) is all of $\mathbb{R}$.
- **Getting composite order backwards.** Computing $gf(x)$ when the question asked for $fg(x)$ (or vice versa) — always re-read which letter is on which side immediately before substituting.
- **Forgetting to state the domain of $f^{-1}$.** Even when your formula for $f^{-1}(x)$ is correct, leaving out its domain often loses a mark. The domain is part of the answer, not optional.
- **Assuming every function has an inverse.** A many-one function (for example, $x^2$ on all of $\mathbb{R}$) has no inverse *function* unless the domain is first restricted to make it one-one.
- **Picking the wrong sign after square-rooting.** When $x=\pm\sqrt{\dots}$ appears while inverting, forgetting to go back to the *original* domain restriction to choose the correct sign (as in Example 4).
- **Getting $x$-direction transformations backwards.** Students think $f(x+a)$ moves the graph right, or that $f(ax)$ stretches it for $a>1$ (it actually squashes it). The golden rule: $x$-direction changes do the *opposite* of what they look like. $y$-direction changes do what they look like.
- **Wrong transformation words.** Writing "flip" instead of "reflection", or "shift" instead of "translation", loses marks. So does leaving out the axis, vector or scale factor. Cambridge mark schemes need the exact term and a full description.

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
*Why it matters:* transformation questions on trig graphs are clearly permitted by the syllabus and appear regularly. *Watch out for:* part (d) — stretch scale factor $\frac13$ parallel to the $x$-axis, not scale factor $3$.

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

**A1.** (a) Valid function, **many-one** (for example, $f(2)=f(-2)=4$). (b) Valid function, **one-one**. (c) **Not a valid function** — $x=4$ would give both $2$ and $-2$. (d) Valid function, **one-one** (if $\frac1a=\frac1b$ then $a=b$, for any nonzero $a,b$).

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

*How to read this section:* the questions are numbered R1, R2, and so on ("R" stands for review). A label such as *Paper 11 Q5, November 2011* tells you the real Cambridge exam the question first appeared in. Try each question first, then check the full solution below.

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
(b) As derived in Example 9: **reflection in the $y$-axis, then translation by vector $\binom30$** (or translation by vector $\binom{-3}{0}$ then reflection in the $y$-axis).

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

Revisit this topic after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q3, Q4, Q8, Q12, Q15, R5, R6**.

They cover:

- checking that a composite function exists
- the inverse of a restricted quadratic
- a combined transformation on the same axis
- the full pattern: complete the square, find the smallest $m$ for a one-one function, then find the inverse in terms of a parameter

These question types are likely to reappear inside later topics, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Functions and transformations (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/functions-and-transformations) — diagram-led summary of the same thirteen sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes to compare against Q4 and Q7's style.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations if any step above needs a second angle.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document, including the official 2020 specimen Paper 1.

**About the sources:** the theory was checked against several revision sources and the official Cambridge syllabus. Practice questions Q1–Q15 are new questions in the style of common 9709 question types; they do not copy a specific paper. In the verified set, R5, R6 and R7 have exact Cambridge codes (Paper 11, November 2015, June 2012 and June 2014). R1–R4 and R8 come from the same end-of-chapter review set, which gave no codes for them.
