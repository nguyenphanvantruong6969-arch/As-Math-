# 1.6 Series

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.6 Series

## Syllabus objectives

By the end of this topic you should be able to:

- use the expansion of $(a+b)^n$, where $n$ is a positive integer, including the notations $\dbinom{n}{r}$ and $n!$ (knowledge of the greatest term and properties of the coefficients is **not** required);
- recognise **arithmetic** and **geometric** progressions;
- use the formulae for the $n$th term and for the sum of the first $n$ terms to solve problems involving arithmetic or geometric progressions, including knowing that $a,b,c$ are **in arithmetic progression** if $2b=a+c$, and **in geometric progression** if $b^2=ac$ (questions may involve more than one progression);
- use the condition for the **convergence** of a geometric progression, and the formula for the **sum to infinity** of a convergent geometric progression.

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.6.)*

### Syllabus checklist → where it's covered in this file

| Textbook checklist section | Covered in |
|---|---|
| Binomial expansions | Steps 1–3 |
| Arithmetic series | Steps 4–5 |
| Geometric series | Steps 6–8 |

---

## Quick-reference box

*(Reproduced directly from the textbook's own "Checklist of learning and understanding.")*

| Task | Formula |
|---|---|
| Binomial coefficient | $\dbinom nr={}^nC_r=\dfrac{n!}{r!(n-r)!}=\dfrac{n\times(n-1)\times\cdots\times(n-r+1)}{r\times(r-1)\times\cdots\times1}$ |
| $(1+x)^n$ | $\dbinom n0+\dbinom n1x+\dbinom n2x^2+\cdots+\dbinom nnx^n$; the $(r+1)$th term is $\dbinom nrx^r$ |
| $(a+b)^n$ | $\dbinom n0a^n+\dbinom n1a^{n-1}b+\dbinom n2a^{n-2}b^2+\cdots+\dbinom nnb^n$; the $(r+1)$th term is $\dbinom nra^{n-r}b^r$ |
| Alternative form of $(1+x)^n$ | $1+nx+\dfrac{n(n-1)}{2!}x^2+\dfrac{n(n-1)(n-2)}{3!}x^3+\cdots+x^n$ |
| AP, $k$th term | $a+(k-1)d$ |
| AP, last term | $l=a+(n-1)d$ |
| AP, sum of $n$ terms | $S_n=\dfrac n2(a+l)=\dfrac n2[2a+(n-1)d]$ |
| $a,b,c$ in AP | $2b=a+c$ |
| GP, $k$th term | $ar^{k-1}$ |
| GP, last term | $ar^{n-1}$ |
| GP, sum of $n$ terms | $S_n=\dfrac{a(1-r^n)}{1-r}=\dfrac{a(r^n-1)}{r-1}$ |
| $a,b,c$ in GP | $b^2=ac$ |
| GP convergence condition | $-1<r<1$ |
| GP sum to infinity | $S_\infty=\dfrac{a}{1-r}$ (only when $-1<r<1$) |

**Note: the letter $r$ means two different things in this table.** In the binomial rows, it is the number you choose in $\dbinom nr$. In the GP rows, it is the common ratio. It is the same letter, but the two have nothing to do with each other.

---

## Why this matters

"Series" puts two different skills under one syllabus heading:

- expanding $(a+b)^n$ (an algebra and counting skill);
- working with number patterns that grow by adding a constant (arithmetic) or multiplying by a constant (geometric).

The two skills do not depend on each other, but exam papers often test them together in one question. Both reuse skills you already have. Binomial coefficients are algebra based on counting. AP and GP conditions ($2b=a+c$, $b^2=ac$) become ordinary simultaneous equations, sometimes quadratics, solved exactly as in [Quadratics](01-Quadratics.md).

**Connections to other topics:**
- **Quadratics** — the AP/GP conditions frequently produce a quadratic to solve (see Example 9), and binomial coefficient equations sometimes do too.
- **Differentiation & Integration (later)** — these topics do not use the binomial expansion directly. But you will need the same habit of expanding a bracket into separate powers of $x$. You must do this before differentiating or integrating a product such as $x(20-2x)^2$.

**Key words in this topic:**

| Word | What it means |
|---|---|
| **Binomial expansion** | Multiplying out a bracket to a power, such as $(1+x)^5$, term by term. |
| **$n!$ ("$n$ factorial")** | $n\times(n-1)\times\dots\times2\times1$. For example, $4!=24$. |
| **$\dbinom nr$** | The binomial coefficient: the number in front of a term in the expansion. |
| **Sequence** | A list of numbers in order, such as $3, 7, 11, \dots$ |
| **Arithmetic progression (AP)** | A sequence where you **add** the same number each time. That number is the common difference, $d$. |
| **Geometric progression (GP)** | A sequence where you **multiply** by the same number each time. That number is the common ratio, $r$. |
| **$S_n$** | The sum of the first $n$ terms. |
| **Sum to infinity, $S_\infty$** | What the sum of a GP gets closer to as you add more and more terms. It exists only if $-1<r<1$. |
| **Converge** | Get closer and closer to a fixed value. |

---

## Concept breakdown — smallest step first

### Step 1 — Binomial coefficients: what $\dbinom nr$ means and how to find it

$\dbinom nr$ (also written ${}^nC_r$, said "$n$ choose $r$") counts the number of ways to choose $r$ items from $n$, ignoring order. Formula:
$$\binom nr=\frac{n!}{r!(n-r)!}$$
where $n!=n\times(n-1)\times(n-2)\times\cdots\times2\times1$ (and $0!=1$ by definition).

**Two equivalent ways to compute it:**
- **Pascal's triangle** — each row starts and ends in $1$; every other entry is the sum of the two entries above it. Row $n$ (starting the count at row $0$) gives $\dbinom n0,\dbinom n1,\dots,\dbinom nn$ in order. Fast for small $n$, drawn from scratch.
- **The formula directly**, or its shortcut form $\dbinom nr=\dfrac{n\times(n-1)\times\cdots\times(n-r+1)}{r!}$. On top there are $r$ numbers, counting down from $n$. This is faster for larger $n$, or when you need only one or two coefficients, not the whole row.

<figure class="graph" id="fig-se-pascal">
<svg viewBox="0 0 520 330" width="100%" role="img" aria-label="Pascal's triangle from row n equals 0 to row n equals 6: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1; 1 6 15 20 15 6 1. Arrows show that the middle entry 20 of row 6 is the sum of the two 10s above it.">
<g class="panel" data-frame="0 520 0 330 0 0 520 330">
<text class="label" x="260" y="45" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="45" text-anchor="start">n = 0</text>
<text class="label" x="232" y="91" text-anchor="middle">1</text>
<text class="label" x="288" y="91" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="91" text-anchor="start">n = 1</text>
<text class="label" x="204" y="137" text-anchor="middle">1</text>
<text class="label" x="260" y="137" text-anchor="middle">2</text>
<text class="label" x="316" y="137" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="137" text-anchor="start">n = 2</text>
<text class="label" x="176" y="183" text-anchor="middle">1</text>
<text class="label" x="232" y="183" text-anchor="middle">3</text>
<text class="label" x="288" y="183" text-anchor="middle">3</text>
<text class="label" x="344" y="183" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="183" text-anchor="start">n = 3</text>
<text class="label" x="148" y="229" text-anchor="middle">1</text>
<text class="label" x="204" y="229" text-anchor="middle">4</text>
<text class="label" x="260" y="229" text-anchor="middle">6</text>
<text class="label" x="316" y="229" text-anchor="middle">4</text>
<text class="label" x="372" y="229" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="229" text-anchor="start">n = 4</text>
<text class="label" x="120" y="275" text-anchor="middle">1</text>
<text class="label" x="176" y="275" text-anchor="middle">5</text>
<text class="label label-work" x="232" y="275" text-anchor="middle">10</text>
<text class="label label-work" x="288" y="275" text-anchor="middle">10</text>
<text class="label" x="344" y="275" text-anchor="middle">5</text>
<text class="label" x="400" y="275" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="275" text-anchor="start">n = 5</text>
<text class="label" x="92" y="321" text-anchor="middle">1</text>
<text class="label" x="148" y="321" text-anchor="middle">6</text>
<text class="label" x="204" y="321" text-anchor="middle">15</text>
<text class="label label-work" x="260" y="321" text-anchor="middle">20</text>
<text class="label" x="316" y="321" text-anchor="middle">15</text>
<text class="label" x="372" y="321" text-anchor="middle">6</text>
<text class="label" x="428" y="321" text-anchor="middle">1</text>
<text class="label label-sm" x="24" y="321" text-anchor="start">n = 6</text>
<path class="guide-arrow" d="M232.0 279.0L266.0 301.0"/>
<path class="guide-arrow" d="M288.0 279.0L254.0 301.0"/>
<text class="label label-sm label-work" x="430" y="321" text-anchor="middle">10 + 10 = 20</text>
</g>
</svg>
<figcaption><strong>Each entry is the sum of the two above it.</strong> Row n lists the binomial coefficients C(n, 0), …, C(n, n), which are the coefficients in (1 + x)ⁿ. Row 6 is 1, 6, 15, 20, 15, 6, 1, so (1 + x)⁶ = 1 + 6x + 15x² + 20x³ + 15x⁴ + 6x⁵ + x⁶. The rows read the same backwards: C(n, r) = C(n, n − r).</figcaption>
</figure>

### Step 2 — The binomial expansion of $(1+x)^n$

$$(1+x)^n=\binom n0+\binom n1x+\binom n2x^2+\cdots+\binom nnx^n$$
The $(r+1)$th term (careful: term number is $r+1$, not $r$, since the first term corresponds to $r=0$) is $\dbinom nrx^r$.

<figure class="graph" id="fig-se-binomial-row">
<svg viewBox="0 0 560 340" width="100%" role="img" aria-label="A plot of the binomial coefficients C(6, r) for r from 0 to 6: 1, 6, 15, 20, 15, 6, 1. The values rise to a peak of 20 at r equals 3 and are symmetric about the dashed vertical line r equals 3.">
<g class="panel" data-frame="-1 7 -3 24 60 40 440 260">
<path class="axis" d="M60 271.1H500"/>
<path class="axis" d="M115 300V40"/>
<path class="axis-head" d="M507 271.1L497 266.6L497 275.6Z"/>
<path class="axis-head" d="M115 33L110.5 43L119.5 43Z"/>
<text class="label label-sm" x="504" y="291.1" text-anchor="end">r</text>
<text class="label label-sm" x="125" y="44">C(6, r)</text>
<path class="tick" d="M170 267.6V274.6"/>
<text class="tick-num" x="170" y="289.1" text-anchor="middle">1</text>
<path class="tick" d="M225 267.6V274.6"/>
<text class="tick-num" x="225" y="289.1" text-anchor="middle">2</text>
<path class="tick" d="M280 267.6V274.6"/>
<text class="tick-num" x="280" y="289.1" text-anchor="middle">3</text>
<path class="tick" d="M335 267.6V274.6"/>
<text class="tick-num" x="335" y="289.1" text-anchor="middle">4</text>
<path class="tick" d="M390 267.6V274.6"/>
<text class="tick-num" x="390" y="289.1" text-anchor="middle">5</text>
<path class="tick" d="M445 267.6V274.6"/>
<text class="tick-num" x="445" y="289.1" text-anchor="middle">6</text>
<path class="tick" d="M111.5 174.8H118.5"/>
<text class="tick-num" x="104" y="178.8" text-anchor="end">10</text>
<path class="tick" d="M111.5 78.5H118.5"/>
<text class="tick-num" x="104" y="82.5" text-anchor="end">20</text>
<text class="tick-num" x="107" y="288.1" text-anchor="end">0</text>
<path class="guide" d="M280 271.1L280 59.3"/>
<path class="dim" d="M115 271.1L115 261.5"/>
<circle class="point" data-id="r0" cx="115" cy="261.5" r="4.6"/>
<text class="label label-sm" x="115" y="251.5" text-anchor="middle">1</text>
<path class="dim" d="M170 271.1L170 213.3"/>
<circle class="point" data-id="r1" cx="170" cy="213.3" r="4.6"/>
<text class="label label-sm" x="170" y="203.3" text-anchor="middle">6</text>
<path class="dim" d="M225 271.1L225 126.7"/>
<circle class="point" data-id="r2" cx="225" cy="126.7" r="4.6"/>
<text class="label label-sm" x="225" y="116.7" text-anchor="middle">15</text>
<path class="dim" d="M280 271.1L280 78.5"/>
<circle class="point-key" data-id="r3" cx="280" cy="78.5" r="4.6"/>
<text class="label label-sm" x="280" y="68.5" text-anchor="middle">20</text>
<path class="dim" d="M335 271.1L335 126.7"/>
<circle class="point" data-id="r4" cx="335" cy="126.7" r="4.6"/>
<text class="label label-sm" x="335" y="116.7" text-anchor="middle">15</text>
<path class="dim" d="M390 271.1L390 213.3"/>
<circle class="point" data-id="r5" cx="390" cy="213.3" r="4.6"/>
<text class="label label-sm" x="390" y="203.3" text-anchor="middle">6</text>
<path class="dim" d="M445 271.1L445 261.5"/>
<circle class="point" data-id="r6" cx="445" cy="261.5" r="4.6"/>
<text class="label label-sm" x="445" y="251.5" text-anchor="middle">1</text>
</g>
</svg>
<figcaption><strong>The coefficients are symmetric and peak in the middle.</strong> C(6, r) = 6!/(r!(6 − r)!), so C(6, 2) = 15 and C(6, 4) = 15. For (1 − 2x)⁶ each term also carries (−2)ʳ: the x² coefficient is 15 × 4 = 60 and the x³ coefficient is 20 × (−8) = −160, so the signs alternate.</figcaption>
</figure>

### Step 3 — The general expansion of $(a+b)^n$

$$(a+b)^n=\binom n0a^n+\binom n1a^{n-1}b+\binom n2a^{n-2}b^2+\cdots+\binom nnb^n$$
The $(r+1)$th term is $\dbinom nra^{n-r}b^r$ — notice the powers of $a$ **count down** from $n$ while the powers of $b$ **count up** from $0$, always summing to $n$. This is the version you actually need for most exam questions, since $(1+x)^n$ is really just the special case $a=1,b=x$.

**To find one specific term** (for example, "the term in $x^3$"), don't expand everything — substitute the required value of $r$ directly into $\dbinom nra^{n-r}b^r$.

**Finding a coefficient in a *product* of two expansions:** suppose you need the coefficient of $x^k$ in $(1+ax)^m(1+bx)^n$ (or similar). Expand each factor only as far as $x^k$. Then multiply the two partial expansions and collect every pair of terms whose powers of $x$ **add up to** $k$. Higher powers from either factor cannot contribute to $x^k$, so you do not need them. See Example 10.

### Step 4 — Arithmetic progressions (AP): constant *difference*

A sequence where each term is the previous term **plus a constant** $d$ (the common difference): $a,\ a+d,\ a+2d,\ a+3d,\dots$
$$k\text{th term}=a+(k-1)d \qquad\qquad S_n=\frac n2(a+l)=\frac n2[2a+(n-1)d]$$
where $l=a+(n-1)d$ is the last (that is, $n$th) term. The sum formula is really just "average of first and last term, times how many terms there are."

<figure class="graph graph--wide" id="fig-se-ap">
<svg viewBox="0 0 740 360" width="100%" role="img" aria-label="Left: the terms of the arithmetic progression with first term 20 and common difference minus 4 plotted against n, falling along a straight line through (6, 0); the first negative term is the seventh. Right: the sums of the first n terms, which rise to 60 at n equals 5 and 6, then fall to 0 at n equals 11.">
<g class="panel" data-frame="-0.5 9.5 -10 26 40 56 300 240">
<text class="panel-title" x="190" y="44" text-anchor="middle">terms uₙ</text>
<path class="axis" d="M40 229.3H340"/>
<path class="axis" d="M55 296V56"/>
<path class="axis-head" d="M347 229.3L337 224.8L337 233.8Z"/>
<path class="axis-head" d="M55 49L50.5 59L59.5 59Z"/>
<text class="label label-sm" x="344" y="249.3" text-anchor="end">n</text>
<text class="label label-sm" x="65" y="60">uₙ</text>
<path class="tick" d="M85 225.8V232.8"/>
<text class="tick-num" x="85" y="247.3" text-anchor="middle">1</text>
<path class="tick" d="M145 225.8V232.8"/>
<text class="tick-num" x="145" y="247.3" text-anchor="middle">3</text>
<path class="tick" d="M205 225.8V232.8"/>
<text class="tick-num" x="205" y="247.3" text-anchor="middle">5</text>
<path class="tick" d="M265 225.8V232.8"/>
<text class="tick-num" x="265" y="247.3" text-anchor="middle">7</text>
<path class="tick" d="M51.5 256H58.5"/>
<text class="tick-num" x="44" y="260" text-anchor="end">−4</text>
<path class="tick" d="M51.5 96H58.5"/>
<text class="tick-num" x="44" y="100" text-anchor="end">20</text>
<text class="tick-num" x="47" y="246.3" text-anchor="end">0</text>
<path class="curve-3" data-fn="line:-4,24" d="M70 82.7L71.1 83.6L72.1 84.6L73.2 85.5L74.2 86.4L75.3 87.4L76.4 88.3L77.4 89.3L78.5 90.2L79.6 91.2L80.6 92.1L81.7 93.1L82.8 94L83.8 94.9L84.9 95.9L85.9 96.8L87 97.8L88.1 98.7L89.1 99.7L90.2 100.6L91.2 101.6L92.3 102.5L93.4 103.4L94.4 104.4L95.5 105.3L96.6 106.3L97.6 107.2L98.7 108.2L99.8 109.1L100.8 110.1L101.9 111L102.9 111.9L104 112.9L105.1 113.8L106.1 114.8L107.2 115.7L108.2 116.7L109.3 117.6L110.4 118.6L111.4 119.5L112.5 120.4L113.6 121.4L114.6 122.3L115.7 123.3L116.8 124.2L117.8 125.2L118.9 126.1L119.9 127.1L121 128L122.1 128.9L123.1 129.9L124.2 130.8L125.2 131.8L126.3 132.7L127.4 133.7L128.4 134.6L129.5 135.6L130.6 136.5L131.6 137.4L132.7 138.4L133.8 139.3L134.8 140.3L135.9 141.2L136.9 142.2L138 143.1L139.1 144.1L140.1 145L141.2 145.9L142.2 146.9L143.3 147.8L144.4 148.8L145.4 149.7L146.5 150.7L147.6 151.6L148.6 152.6L149.7 153.5L150.8 154.4L151.8 155.4L152.9 156.3L153.9 157.3L155 158.2L156.1 159.2L157.1 160.1L158.2 161.1L159.2 162L160.3 162.9L161.4 163.9L162.4 164.8L163.5 165.8L164.6 166.7L165.6 167.7L166.7 168.6L167.8 169.6L168.8 170.5L169.9 171.4L170.9 172.4L172 173.3L173.1 174.3L174.1 175.2L175.2 176.2L176.2 177.1L177.3 178.1L178.4 179L179.4 179.9L180.5 180.9L181.6 181.8L182.6 182.8L183.7 183.7L184.8 184.7L185.8 185.6L186.9 186.6L187.9 187.5L189 188.4L190.1 189.4L191.1 190.3L192.2 191.3L193.2 192.2L194.3 193.2L195.4 194.1L196.4 195.1L197.5 196L198.6 196.9L199.6 197.9L200.7 198.8L201.8 199.8L202.8 200.7L203.9 201.7L204.9 202.6L206 203.6L207.1 204.5L208.1 205.4L209.2 206.4L210.2 207.3L211.3 208.3L212.4 209.2L213.4 210.2L214.5 211.1L215.6 212.1L216.6 213L217.7 213.9L218.8 214.9L219.8 215.8L220.9 216.8L221.9 217.7L223 218.7L224.1 219.6L225.1 220.6L226.2 221.5L227.2 222.4L228.3 223.4L229.4 224.3L230.4 225.3L231.5 226.2L232.6 227.2L233.6 228.1L234.7 229.1L235.8 230L236.8 230.9L237.9 231.9L238.9 232.8L240 233.8L241.1 234.7L242.1 235.7L243.2 236.6L244.3 237.6L245.3 238.5L246.4 239.4L247.4 240.4L248.5 241.3L249.6 242.3L250.6 243.2L251.7 244.2L252.8 245.1L253.8 246.1L254.9 247L255.9 247.9L257 248.9L258.1 249.8L259.1 250.8L260.2 251.7L261.2 252.7L262.3 253.6L263.4 254.6L264.4 255.5L265.5 256.4L266.6 257.4L267.6 258.3L268.7 259.3L269.8 260.2L270.8 261.2L271.9 262.1L272.9 263.1L274 264L275.1 264.9L276.1 265.9L277.2 266.8L278.2 267.8L279.3 268.7L280.4 269.7L281.4 270.6L282.5 271.6L283.6 272.5L284.6 273.4L285.7 274.4L286.8 275.3L287.8 276.3L288.9 277.2L289.9 278.2L291 279.1L292.1 280.1L293.1 281L294.2 281.9L295.2 282.9L296.3 283.8L297.4 284.8L298.4 285.7L299.5 286.7L300.6 287.6L301.6 288.6L302.7 289.5L303.8 290.4L304.8 291.4L305.9 292.3L306.9 293.3L308 294.2L309.1 295.2L310 296"/>
<circle class="point" data-id="n1" cx="85" cy="96" r="4.6"/>
<circle class="point" data-id="n2" cx="115" cy="122.7" r="4.6"/>
<circle class="point" data-id="n3" cx="145" cy="149.3" r="4.6"/>
<circle class="point" data-id="n4" cx="175" cy="176" r="4.6"/>
<circle class="point" data-id="n5" cx="205" cy="202.7" r="4.6"/>
<circle class="point" data-id="n6" cx="235" cy="229.3" r="4.6"/>
<circle class="point-key" data-id="n7" cx="265" cy="256" r="4.6"/>
<circle class="point" data-id="n8" cx="295" cy="282.7" r="4.6"/>
<text class="label label-sm" x="275" y="282" text-anchor="start">first negative: n = 7</text>
<text class="label label-sm" x="227" y="221.3" text-anchor="end">u₆ = 0</text>
<text class="label label-sm label-work" x="190" y="330" text-anchor="middle">uₙ = 24 − 4n</text>
<text class="label label-sm" x="190" y="350" text-anchor="middle">uₙ &lt; 0 when n &gt; 6</text>
</g>
<g class="panel" data-frame="-0.5 12.5 -10 70 400 56 300 240">
<text class="panel-title" x="550" y="44" text-anchor="middle">sums Sₙ</text>
<path class="axis" d="M400 266H700"/>
<path class="axis" d="M411.5 296V56"/>
<path class="axis-head" d="M707 266L697 261.5L697 270.5Z"/>
<path class="axis-head" d="M411.5 49L407 59L416 59Z"/>
<text class="label label-sm" x="704" y="286" text-anchor="end">n</text>
<text class="label label-sm" x="421.5" y="60">Sₙ</text>
<path class="tick" d="M457.7 262.5V269.5"/>
<text class="tick-num" x="457.7" y="284" text-anchor="middle">2</text>
<path class="tick" d="M526.9 262.5V269.5"/>
<text class="tick-num" x="526.9" y="284" text-anchor="middle">5</text>
<path class="tick" d="M596.2 262.5V269.5"/>
<text class="tick-num" x="596.2" y="284" text-anchor="middle">8</text>
<path class="tick" d="M408 176H415"/>
<text class="tick-num" x="400.5" y="180" text-anchor="end">30</text>
<path class="tick" d="M408 86H415"/>
<text class="tick-num" x="400.5" y="90" text-anchor="end">60</text>
<text class="tick-num" x="403.5" y="283" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:-2,22,0" d="M411.5 266Q538.5 -97 665.4 266"/>
<circle class="point" data-id="n1" cx="434.6" cy="206" r="4.6"/>
<circle class="point" data-id="n2" cx="457.7" cy="158" r="4.6"/>
<circle class="point" data-id="n3" cx="480.8" cy="122" r="4.6"/>
<circle class="point" data-id="n4" cx="503.8" cy="98" r="4.6"/>
<circle class="point-key" data-id="n5" cx="526.9" cy="86" r="4.6"/>
<circle class="point-key" data-id="n6" cx="550" cy="86" r="4.6"/>
<circle class="point" data-id="n7" cx="573.1" cy="98" r="4.6"/>
<circle class="point" data-id="n8" cx="596.2" cy="122" r="4.6"/>
<circle class="point" data-id="n9" cx="619.2" cy="158" r="4.6"/>
<circle class="point" data-id="n10" cx="642.3" cy="206" r="4.6"/>
<circle class="point" data-id="n11" cx="665.4" cy="266" r="4.6"/>
<text class="label label-sm" x="538.5" y="72" text-anchor="middle">greatest S = 60 (n = 5, 6)</text>
<text class="label label-sm" x="665.4" y="256" text-anchor="middle">S₁₁ = 0</text>
<text class="label label-sm label-work" x="550" y="330" text-anchor="middle">Sₙ = 22n − 2n² = 2n(11 − n)</text>
<text class="label label-sm" x="550" y="350" text-anchor="middle">Sₙ &gt; 0 when n &lt; 11</text>
</g>
</svg>
<figcaption><strong>An AP is a straight line of dots; its sum is a parabola of dots.</strong> uₙ = 20 + (n − 1)(−4) = 24 − 4n is negative when n &gt; 6, so u₇ = −4 is the first negative term. Sₙ = n/2[40 + (n − 1)(−4)] = 22n − 2n² = 2n(11 − n) peaks at 60 and is positive only for n &lt; 11 (S₁₁ = 0).</figcaption>
</figure>

### Step 5 — Recognising an AP; the three-term test

Three numbers $a,b,c$ (in that order) are in AP exactly when $2b=a+c$ — the middle term is the **average** of its neighbours. This lets you set up an equation directly from three given expressions without ever writing "$d=\dots$" first.

### Step 6 — Geometric progressions (GP): constant *ratio*

A sequence where each term is the previous term **times a constant** $r$ (the common ratio): $a,\ ar,\ ar^2,\ ar^3,\dots$
$$k\text{th term}=ar^{k-1} \qquad\qquad S_n=\frac{a(1-r^n)}{1-r}=\frac{a(r^n-1)}{r-1}$$
(Use whichever form of $S_n$ avoids a negative denominator for the given $r$ — both are algebraically identical.)

### Step 7 — Recognising a GP; the three-term test

Three numbers $a,b,c$ are in GP exactly when $b^2=ac$ — the middle term is the **geometric mean** of its neighbours. Just like Step 5, this gives you a direct equation from three given terms.

<figure class="graph graph--wide" id="fig-se-gp-ratio">
<svg viewBox="0 0 740 290" width="100%" role="img" aria-label="The first six terms of the geometric sequence with first term 8 for four common ratios. With ratio one half the terms shrink towards 0; with ratio minus one half they alternate in sign while shrinking; with ratio 3/2 they grow without bound; with ratio minus 3/2 they alternate in sign while growing.">
<g class="panel" data-frame="-0.5 7 -1 13 25 52 150 170">
<text class="panel-title" x="100" y="40" text-anchor="middle">r = ½</text>
<path class="axis" d="M25 209.9H175"/>
<path class="axis" d="M35 222V52"/>
<path class="axis-head" d="M182 209.9L172 205.4L172 214.4Z"/>
<path class="axis-head" d="M35 45L30.5 55L39.5 55Z"/>
<text class="label label-sm" x="179" y="229.9" text-anchor="end">x</text>
<text class="label label-sm" x="45" y="56">y</text>
<text class="tick-num" x="27" y="226.9" text-anchor="end">0</text>
<circle class="point-key" data-id="t1" cx="55" cy="112.7" r="4.6"/>
<circle class="point" data-id="t2" cx="75" cy="161.3" r="4.6"/>
<circle class="point" data-id="t3" cx="95" cy="185.6" r="4.6"/>
<circle class="point" data-id="t4" cx="115" cy="197.7" r="4.6"/>
<circle class="point" data-id="t5" cx="135" cy="203.8" r="4.6"/>
<circle class="point" data-id="t6" cx="155" cy="206.8" r="4.6"/>
<text class="label label-sm label-work" x="100" y="248" text-anchor="middle">converges to 0</text>
<text class="label label-sm" x="100" y="268" text-anchor="middle">|r| &lt; 1</text>
</g>
<g class="panel" data-frame="-0.5 7 -7 11 210 52 150 170">
<text class="panel-title" x="285" y="40" text-anchor="middle">r = −½</text>
<path class="axis" d="M210 155.9H360"/>
<path class="axis" d="M220 222V52"/>
<path class="axis-head" d="M367 155.9L357 151.4L357 160.4Z"/>
<path class="axis-head" d="M220 45L215.5 55L224.5 55Z"/>
<text class="label label-sm" x="364" y="175.9" text-anchor="end">x</text>
<text class="label label-sm" x="230" y="56">y</text>
<text class="tick-num" x="212" y="172.9" text-anchor="end">0</text>
<circle class="point-key" data-id="t1" cx="240" cy="80.3" r="4.6"/>
<circle class="point" data-id="t2" cx="260" cy="193.7" r="4.6"/>
<circle class="point" data-id="t3" cx="280" cy="137" r="4.6"/>
<circle class="point" data-id="t4" cx="300" cy="165.3" r="4.6"/>
<circle class="point" data-id="t5" cx="320" cy="151.2" r="4.6"/>
<circle class="point" data-id="t6" cx="340" cy="158.2" r="4.6"/>
<text class="label label-sm label-work" x="285" y="248" text-anchor="middle">converges to 0, alternating</text>
<text class="label label-sm" x="285" y="268" text-anchor="middle">|r| &lt; 1</text>
</g>
<g class="panel" data-frame="-0.5 7 -5 66 395 52 150 170">
<text class="panel-title" x="470" y="40" text-anchor="middle">r = 3/2</text>
<path class="axis" d="M395 210H545"/>
<path class="axis" d="M405 222V52"/>
<path class="axis-head" d="M552 210L542 205.5L542 214.5Z"/>
<path class="axis-head" d="M405 45L400.5 55L409.5 55Z"/>
<text class="label label-sm" x="549" y="230" text-anchor="end">x</text>
<text class="label label-sm" x="415" y="56">y</text>
<text class="tick-num" x="397" y="227" text-anchor="end">0</text>
<circle class="point-key" data-id="t1" cx="425" cy="190.9" r="4.6"/>
<circle class="point" data-id="t2" cx="445" cy="181.3" r="4.6"/>
<circle class="point" data-id="t3" cx="465" cy="166.9" r="4.6"/>
<circle class="point" data-id="t4" cx="485" cy="145.4" r="4.6"/>
<circle class="point" data-id="t5" cx="505" cy="113.1" r="4.6"/>
<circle class="point" data-id="t6" cx="525" cy="64.6" r="4.6"/>
<text class="label label-sm label-work" x="470" y="248" text-anchor="middle">diverges</text>
<text class="label label-sm" x="470" y="268" text-anchor="middle">|r| ≥ 1</text>
</g>
<g class="panel" data-frame="-0.5 7 -66 66 580 52 150 170">
<text class="panel-title" x="655" y="40" text-anchor="middle">r = −3/2</text>
<path class="axis" d="M580 137H730"/>
<path class="axis" d="M590 222V52"/>
<path class="axis-head" d="M737 137L727 132.5L727 141.5Z"/>
<path class="axis-head" d="M590 45L585.5 55L594.5 55Z"/>
<text class="label label-sm" x="734" y="157" text-anchor="end">x</text>
<text class="label label-sm" x="600" y="56">y</text>
<text class="tick-num" x="582" y="154" text-anchor="end">0</text>
<circle class="point-key" data-id="t1" cx="610" cy="126.7" r="4.6"/>
<circle class="point" data-id="t2" cx="630" cy="152.5" r="4.6"/>
<circle class="point" data-id="t3" cx="650" cy="113.8" r="4.6"/>
<circle class="point" data-id="t4" cx="670" cy="171.8" r="4.6"/>
<circle class="point" data-id="t5" cx="690" cy="84.8" r="4.6"/>
<circle class="point" data-id="t6" cx="710" cy="215.2" r="4.6"/>
<text class="label label-sm label-work" x="655" y="248" text-anchor="middle">diverges, alternating</text>
<text class="label label-sm" x="655" y="268" text-anchor="middle">|r| ≥ 1</text>
</g>
</svg>
<figcaption><strong>A sum to infinity exists only when −1 &lt; r &lt; 1.</strong> Then rⁿ → 0 and S∞ = a/(1 − r). If r = 1 the terms stay at 8, and if r ≤ −1 or r &gt; 1 they do not settle: the series has no sum to infinity, whatever the formula would give.</figcaption>
</figure>

### Step 8 — Sum to infinity of a convergent GP

As $n\to\infty$, $r^n\to0$ **only if** $-1<r<1$. This is the **convergence condition**. Outside this range, $r^n$ does not go to $0$:
- if $|r|>1$, it grows without limit;
- if $r=1$, it stays at $1$;
- if $r\leq-1$, it jumps back and forth without settling.

When the condition holds:
$$S_\infty=\frac{a}{1-r}$$
**Always check $-1<r<1$ before you use this formula.** If $|r|\geq1$, the series has no sum to infinity at all. Giving one anyway is an error in understanding, not just an arithmetic slip.

**Finding $a$ and $d$ from two facts (inverse arithmetic conditions).** Each fact about a term or a sum is one equation in $a$ and $d$; subtract to eliminate $a$. Example: $u_3=11$ and $u_8=26$. Then $a+2d=11$ and $a+7d=26$, so $5d=15$, $d=3$, $a=5$, and $S_{10}=\dfrac{10}2(10+27)=185$. For a sum condition use $S_n=\dfrac n2[2a+(n-1)d]$ in the same way.

**The first negative term, and when a sum is positive.** For $a=20$, $d=-4$: $u_n=24-4n<0$ gives $n>6$, so the first negative term is $u_7=-4$. For the sum, $S_n=\dfrac n2[40-4(n-1)]=22n-2n^2=2n(11-n)$. Solve the inequality $S_n>0$: $0<n<11$, so the sums are positive up to $n=10$ and $S_{11}=0$. The largest sum is at the terms just before the first negative one: $S_5=S_6=60$. Remember $n$ must be a positive integer, so answer an inequality like $n>6$ as "$n\geq7$".

**Parameter restrictions for convergence.** When the common ratio contains $x$, the condition $-1<r<1$ becomes a condition on $x$. Example: $1+2x+(2x)^2+\cdots$ has $r=2x$, so it converges only when $-1<2x<1$, that is, $-\tfrac12<x<\tfrac12$, and then $S_\infty=\dfrac1{1-2x}$. For $r=\dfrac{x-1}{3}$: $-1<\dfrac{x-1}3<1$ gives $-2<x<4$.

**Linked arithmetic and geometric progressions.** When terms of an AP are also consecutive terms of a GP, write both facts in $a$ and $d$. Example: the 1st, 2nd and 6th terms of an AP are in GP. Then $(a+d)^2=a(a+5d)$, so $d^2=3ad$ and, since $d\neq0$, $d=3a$. With $a=2$ the AP is $2,8,14,20,26,32,\dots$ and the three terms $2,8,32$ have common ratio $4$. Always reject the root that makes the progression constant ($d=0$) when the question says the terms are distinct.

<figure class="graph" id="fig-se-gp-sums">
<svg viewBox="0 0 620 350" width="100%" role="img" aria-label="For the geometric series 48, 24, 12 and so on with common ratio one half, the terms (blue dots) fall towards 0 while the partial sums (orange dots) rise towards the dashed line at 96: 48, 72, 84, 90, 93.">
<g class="panel" data-frame="-0.5 9 -10 108 60 40 480 270">
<path class="axis" d="M60 287.1H540"/>
<path class="axis" d="M85.3 310V40"/>
<path class="axis-head" d="M547 287.1L537 282.6L537 291.6Z"/>
<path class="axis-head" d="M85.3 33L80.8 43L89.8 43Z"/>
<text class="label label-sm" x="544" y="307.1" text-anchor="end">n</text>
<text class="label label-sm" x="95.3" y="44">y</text>
<path class="tick" d="M135.8 283.6V290.6"/>
<text class="tick-num" x="135.8" y="305.1" text-anchor="middle">1</text>
<path class="tick" d="M186.3 283.6V290.6"/>
<text class="tick-num" x="186.3" y="305.1" text-anchor="middle">2</text>
<path class="tick" d="M236.8 283.6V290.6"/>
<text class="tick-num" x="236.8" y="305.1" text-anchor="middle">3</text>
<path class="tick" d="M287.4 283.6V290.6"/>
<text class="tick-num" x="287.4" y="305.1" text-anchor="middle">4</text>
<path class="tick" d="M337.9 283.6V290.6"/>
<text class="tick-num" x="337.9" y="305.1" text-anchor="middle">5</text>
<path class="tick" d="M388.4 283.6V290.6"/>
<text class="tick-num" x="388.4" y="305.1" text-anchor="middle">6</text>
<path class="tick" d="M438.9 283.6V290.6"/>
<text class="tick-num" x="438.9" y="305.1" text-anchor="middle">7</text>
<path class="tick" d="M489.5 283.6V290.6"/>
<text class="tick-num" x="489.5" y="305.1" text-anchor="middle">8</text>
<path class="tick" d="M81.8 177.3H88.8"/>
<text class="tick-num" x="74.3" y="181.3" text-anchor="end">48</text>
<path class="tick" d="M81.8 67.5H88.8"/>
<text class="tick-num" x="74.3" y="71.5" text-anchor="end">96</text>
<text class="tick-num" x="77.3" y="304.1" text-anchor="end">0</text>
<path class="guide" d="M85.3 67.5L540 67.5"/>
<path class="curve-2" data-fn="exp:96,0.5,0" d="M110.5 131.8L111.1 133L111.6 134.2L112.2 135.3L112.8 136.5L113.3 137.7L113.9 138.8L114.5 139.9L115 141.1L115.6 142.2L116.1 143.3L116.7 144.4L117.3 145.5L117.8 146.6L118.4 147.7L118.9 148.7L119.5 149.8L120.1 150.9L120.6 151.9L121.2 152.9L121.8 154L122.3 155L122.9 156L123.4 157L124 158L124.6 159L125.1 160L125.7 161L126.2 161.9L126.8 162.9L127.4 163.8L127.9 164.8L128.5 165.7L129.1 166.7L129.6 167.6L130.2 168.5L130.7 169.4L131.3 170.3L131.9 171.2L132.4 172.1L133 173L133.5 173.9L134.1 174.7L134.7 175.6L135.2 176.4L135.8 177.3L136.4 178.1L136.9 179L137.5 179.8L138 180.6L138.6 181.4L139.2 182.2L139.7 183.1L140.3 183.9L140.8 184.6L141.4 185.4L142 186.2L142.5 187L143.1 187.8L143.6 188.5L144.2 189.3L144.8 190L145.3 190.8L145.9 191.5L146.5 192.2L147 193L147.6 193.7L148.1 194.4L148.7 195.1L149.3 195.8L149.8 196.5L150.4 197.2L150.9 197.9L151.5 198.6L152.1 199.3L152.6 199.9L153.2 200.6L153.8 201.3L154.3 201.9L154.9 202.6L155.4 203.2L156 203.9L156.6 204.5L157.1 205.2L157.7 205.8L158.2 206.4L158.8 207L159.4 207.6L159.9 208.3L160.5 208.9L161.1 209.5L161.6 210.1L162.2 210.6L162.7 211.2L163.3 211.8L163.9 212.4L164.4 213L165 213.5L165.5 214.1L166.1 214.7L166.7 215.2L167.2 215.8L167.8 216.3L168.4 216.9L168.9 217.4L169.5 217.9L170 218.5L170.6 219L171.2 219.5L171.7 220L172.3 220.5L172.8 221.1L173.4 221.6L174 222.1L174.5 222.6L175.1 223.1L175.6 223.5L176.2 224L176.8 224.5L177.3 225L177.9 225.5L178.5 226L179 226.4L179.6 226.9L180.1 227.3L180.7 227.8L181.3 228.3L181.8 228.7L182.4 229.2L182.9 229.6L183.5 230L184.1 230.5L184.6 230.9L185.2 231.4L185.8 231.8L186.3 232.2L186.9 232.6L187.4 233L188 233.5L188.6 233.9L189.1 234.3L189.7 234.7L190.2 235.1L190.8 235.5L191.4 235.9L191.9 236.3L192.5 236.7L193.1 237.1L193.6 237.4L194.2 237.8L194.7 238.2L195.3 238.6L195.9 238.9L196.4 239.3L197 239.7L197.5 240L198.1 240.4L198.7 240.8L199.2 241.1L199.8 241.5L200.4 241.8L200.9 242.2L201.5 242.5L202 242.9L202.6 243.2L203.2 243.5L203.7 243.9L204.3 244.2L204.8 244.5L205.4 244.9L206 245.2L206.5 245.5L207.1 245.8L207.6 246.1L208.2 246.5L208.8 246.8L209.3 247.1L209.9 247.4L210.5 247.7L211 248L211.6 248.3L212.1 248.6L212.7 248.9L213.3 249.2L213.8 249.5L214.4 249.8L214.9 250L215.5 250.3L216.1 250.6L216.6 250.9L217.2 251.2L217.8 251.4L218.3 251.7L218.9 252L219.4 252.3L220 252.5L220.6 252.8L221.1 253.1L221.7 253.3L222.2 253.6L222.8 253.8L223.4 254.1L223.9 254.3L224.5 254.6L225.1 254.8L225.6 255.1L226.2 255.3L226.7 255.6L227.3 255.8L227.9 256.1L228.4 256.3L229 256.5L229.5 256.8L230.1 257L230.7 257.2L231.2 257.5L231.8 257.7L232.4 257.9L232.9 258.1L233.5 258.4L234 258.6L234.6 258.8L235.2 259L235.7 259.2L236.3 259.4L236.8 259.7L237.4 259.9L238 260.1L238.5 260.3L239.1 260.5L239.6 260.7L240.2 260.9L240.8 261.1L241.3 261.3L241.9 261.5L242.5 261.7L243 261.9L243.6 262.1L244.1 262.3L244.7 262.5L245.3 262.7L245.8 262.8L246.4 263L246.9 263.2L247.5 263.4L248.1 263.6L248.6 263.8L249.2 263.9L249.8 264.1L250.3 264.3L250.9 264.5L251.4 264.6L252 264.8L252.6 265L253.1 265.2L253.7 265.3L254.2 265.5L254.8 265.7L255.4 265.8L255.9 266L256.5 266.1L257.1 266.3L257.6 266.5L258.2 266.6L258.7 266.8L259.3 266.9L259.9 267.1L260.4 267.2L261 267.4L261.5 267.6L262.1 267.7L262.7 267.9L263.2 268L263.8 268.1L264.4 268.3L264.9 268.4L265.5 268.6L266 268.7L266.6 268.9L267.2 269L267.7 269.1L268.3 269.3L268.8 269.4L269.4 269.6L270 269.7L270.5 269.8L271.1 270L271.6 270.1L272.2 270.2L272.8 270.3L273.3 270.5L273.9 270.6L274.5 270.7L275 270.9L275.6 271L276.1 271.1L276.7 271.2L277.3 271.3L277.8 271.5L278.4 271.6L278.9 271.7L279.5 271.8L280.1 271.9L280.6 272.1L281.2 272.2L281.8 272.3L282.3 272.4L282.9 272.5L283.4 272.6L284 272.7L284.6 272.9L285.1 273L285.7 273.1L286.2 273.2L286.8 273.3L287.4 273.4L287.9 273.5L288.5 273.6L289.1 273.7L289.6 273.8L290.2 273.9L290.7 274L291.3 274.1L291.9 274.2L292.4 274.3L293 274.4L293.5 274.5L294.1 274.6L294.7 274.7L295.2 274.8L295.8 274.9L296.4 275L296.9 275.1L297.5 275.2L298 275.3L298.6 275.3L299.2 275.4L299.7 275.5L300.3 275.6L300.8 275.7L301.4 275.8L302 275.9L302.5 276L303.1 276.1L303.6 276.1L304.2 276.2L304.8 276.3L305.3 276.4L305.9 276.5L306.5 276.6L307 276.6L307.6 276.7L308.1 276.8L308.7 276.9L309.3 277L309.8 277L310.4 277.1L310.9 277.2L311.5 277.3L312.1 277.3L312.6 277.4L313.2 277.5L313.8 277.6L314.3 277.6L314.9 277.7L315.4 277.8L316 277.8L316.6 277.9L317.1 278L317.7 278.1L318.2 278.1L318.8 278.2L319.4 278.3L319.9 278.3L320.5 278.4L321.1 278.5L321.6 278.5L322.2 278.6L322.7 278.7L323.3 278.7L323.9 278.8L324.4 278.9L325 278.9L325.5 279L326.1 279L326.7 279.1L327.2 279.2L327.8 279.2L328.4 279.3L328.9 279.4L329.5 279.4L330 279.5L330.6 279.5L331.2 279.6L331.7 279.6L332.3 279.7L332.8 279.8L333.4 279.8L334 279.9L334.5 279.9L335.1 280L335.6 280L336.2 280.1L336.8 280.1L337.3 280.2L337.9 280.3L338.5 280.3L339 280.4L339.6 280.4L340.1 280.5L340.7 280.5L341.3 280.6L341.8 280.6L342.4 280.7L342.9 280.7L343.5 280.8L344.1 280.8L344.6 280.9L345.2 280.9L345.8 281L346.3 281L346.9 281.1L347.4 281.1L348 281.1L348.6 281.2L349.1 281.2L349.7 281.3L350.2 281.3L350.8 281.4L351.4 281.4L351.9 281.5L352.5 281.5L353.1 281.5L353.6 281.6L354.2 281.6L354.7 281.7L355.3 281.7L355.9 281.8L356.4 281.8L357 281.8L357.5 281.9L358.1 281.9L358.7 282L359.2 282L359.8 282L360.4 282.1L360.9 282.1L361.5 282.2L362 282.2L362.6 282.2L363.2 282.3L363.7 282.3L364.3 282.3L364.8 282.4L365.4 282.4L366 282.4L366.5 282.5L367.1 282.5L367.6 282.6L368.2 282.6L368.8 282.6L369.3 282.7L369.9 282.7L370.5 282.7L371 282.8L371.6 282.8L372.1 282.8L372.7 282.9L373.3 282.9L373.8 282.9L374.4 283L374.9 283L375.5 283L376.1 283.1L376.6 283.1L377.2 283.1L377.8 283.1L378.3 283.2L378.9 283.2L379.4 283.2L380 283.3L380.6 283.3L381.1 283.3L381.7 283.4L382.2 283.4L382.8 283.4L383.4 283.4L383.9 283.5L384.5 283.5L385.1 283.5L385.6 283.6L386.2 283.6L386.7 283.6L387.3 283.6L387.9 283.7L388.4 283.7L389 283.7L389.5 283.7L390.1 283.8L390.7 283.8L391.2 283.8L391.8 283.8L392.4 283.9L392.9 283.9L393.5 283.9L394 283.9L394.6 284L395.2 284L395.7 284L396.3 284L396.8 284.1L397.4 284.1L398 284.1L398.5 284.1L399.1 284.2L399.6 284.2L400.2 284.2L400.8 284.2L401.3 284.2L401.9 284.3L402.5 284.3L403 284.3L403.6 284.3L404.1 284.4L404.7 284.4L405.3 284.4L405.8 284.4L406.4 284.4L406.9 284.5L407.5 284.5L408.1 284.5L408.6 284.5L409.2 284.5L409.8 284.6L410.3 284.6L410.9 284.6L411.4 284.6L412 284.6L412.6 284.7L413.1 284.7L413.7 284.7L414.2 284.7L414.8 284.7L415.4 284.7L415.9 284.8L416.5 284.8L417.1 284.8L417.6 284.8L418.2 284.8L418.7 284.9L419.3 284.9L419.9 284.9L420.4 284.9L421 284.9L421.5 284.9L422.1 285L422.7 285L423.2 285L423.8 285L424.4 285L424.9 285L425.5 285.1L426 285.1L426.6 285.1L427.2 285.1L427.7 285.1L428.3 285.1L428.8 285.1L429.4 285.2L430 285.2L430.5 285.2L431.1 285.2L431.6 285.2L432.2 285.2L432.8 285.3L433.3 285.3L433.9 285.3L434.5 285.3L435 285.3L435.6 285.3L436.1 285.3L436.7 285.3L437.3 285.4L437.8 285.4L438.4 285.4L438.9 285.4L439.5 285.4L440.1 285.4L440.6 285.4L441.2 285.5L441.8 285.5L442.3 285.5L442.9 285.5L443.4 285.5L444 285.5L444.6 285.5L445.1 285.5L445.7 285.6L446.2 285.6L446.8 285.6L447.4 285.6L447.9 285.6L448.5 285.6L449.1 285.6L449.6 285.6L450.2 285.6L450.7 285.7L451.3 285.7L451.9 285.7L452.4 285.7L453 285.7L453.5 285.7L454.1 285.7L454.7 285.7L455.2 285.7L455.8 285.8L456.4 285.8L456.9 285.8L457.5 285.8L458 285.8L458.6 285.8L459.2 285.8L459.7 285.8L460.3 285.8L460.8 285.8L461.4 285.9L462 285.9L462.5 285.9L463.1 285.9L463.6 285.9L464.2 285.9L464.8 285.9L465.3 285.9L465.9 285.9L466.5 285.9L467 286L467.6 286L468.1 286L468.7 286L469.3 286L469.8 286L470.4 286L470.9 286L471.5 286L472.1 286L472.6 286L473.2 286L473.8 286.1L474.3 286.1L474.9 286.1L475.4 286.1L476 286.1L476.6 286.1L477.1 286.1L477.7 286.1L478.2 286.1L478.8 286.1L479.4 286.1L479.9 286.1L480.5 286.1L481.1 286.2L481.6 286.2L482.2 286.2L482.7 286.2L483.3 286.2L483.9 286.2L484.4 286.2L485 286.2L485.5 286.2L486.1 286.2L486.7 286.2L487.2 286.2L487.8 286.2L488.4 286.2L488.9 286.3L489.5 286.3L490 286.3L490.6 286.3L491.2 286.3L491.7 286.3L492.3 286.3L492.8 286.3L493.4 286.3L494 286.3L494.5 286.3L495.1 286.3L495.6 286.3L496.2 286.3L496.8 286.3L497.3 286.3L497.9 286.4L498.5 286.4L499 286.4L499.6 286.4L500.1 286.4L500.7 286.4L501.3 286.4L501.8 286.4L502.4 286.4L502.9 286.4L503.5 286.4L504.1 286.4L504.6 286.4L505.2 286.4L505.8 286.4L506.3 286.4L506.9 286.4L507.4 286.4L508 286.5L508.6 286.5L509.1 286.5L509.7 286.5L510.2 286.5L510.8 286.5L511.4 286.5L511.9 286.5L512.5 286.5L513.1 286.5L513.6 286.5L514.2 286.5L514.7 286.5"/>
<path class="curve" data-fn="exp:-96,0.5,96" d="M110.5 222.8L111.1 221.6L111.6 220.4L112.2 219.2L112.8 218.1L113.3 216.9L113.9 215.8L114.5 214.6L115 213.5L115.6 212.4L116.1 211.3L116.7 210.2L117.3 209.1L117.8 208L118.4 206.9L118.9 205.8L119.5 204.8L120.1 203.7L120.6 202.7L121.2 201.6L121.8 200.6L122.3 199.6L122.9 198.6L123.4 197.6L124 196.6L124.6 195.6L125.1 194.6L125.7 193.6L126.2 192.7L126.8 191.7L127.4 190.7L127.9 189.8L128.5 188.9L129.1 187.9L129.6 187L130.2 186.1L130.7 185.2L131.3 184.3L131.9 183.4L132.4 182.5L133 181.6L133.5 180.7L134.1 179.9L134.7 179L135.2 178.1L135.8 177.3L136.4 176.4L136.9 175.6L137.5 174.8L138 174L138.6 173.1L139.2 172.3L139.7 171.5L140.3 170.7L140.8 169.9L141.4 169.1L142 168.4L142.5 167.6L143.1 166.8L143.6 166.1L144.2 165.3L144.8 164.6L145.3 163.8L145.9 163.1L146.5 162.3L147 161.6L147.6 160.9L148.1 160.2L148.7 159.5L149.3 158.8L149.8 158.1L150.4 157.4L150.9 156.7L151.5 156L152.1 155.3L152.6 154.6L153.2 154L153.8 153.3L154.3 152.6L154.9 152L155.4 151.3L156 150.7L156.6 150.1L157.1 149.4L157.7 148.8L158.2 148.2L158.8 147.5L159.4 146.9L159.9 146.3L160.5 145.7L161.1 145.1L161.6 144.5L162.2 143.9L162.7 143.3L163.3 142.8L163.9 142.2L164.4 141.6L165 141L165.5 140.5L166.1 139.9L166.7 139.4L167.2 138.8L167.8 138.3L168.4 137.7L168.9 137.2L169.5 136.6L170 136.1L170.6 135.6L171.2 135.1L171.7 134.5L172.3 134L172.8 133.5L173.4 133L174 132.5L174.5 132L175.1 131.5L175.6 131L176.2 130.5L176.8 130.1L177.3 129.6L177.9 129.1L178.5 128.6L179 128.2L179.6 127.7L180.1 127.2L180.7 126.8L181.3 126.3L181.8 125.9L182.4 125.4L182.9 125L183.5 124.5L184.1 124.1L184.6 123.7L185.2 123.2L185.8 122.8L186.3 122.4L186.9 122L187.4 121.5L188 121.1L188.6 120.7L189.1 120.3L189.7 119.9L190.2 119.5L190.8 119.1L191.4 118.7L191.9 118.3L192.5 117.9L193.1 117.5L193.6 117.1L194.2 116.8L194.7 116.4L195.3 116L195.9 115.6L196.4 115.3L197 114.9L197.5 114.5L198.1 114.2L198.7 113.8L199.2 113.5L199.8 113.1L200.4 112.8L200.9 112.4L201.5 112.1L202 111.7L202.6 111.4L203.2 111L203.7 110.7L204.3 110.4L204.8 110L205.4 109.7L206 109.4L206.5 109.1L207.1 108.8L207.6 108.4L208.2 108.1L208.8 107.8L209.3 107.5L209.9 107.2L210.5 106.9L211 106.6L211.6 106.3L212.1 106L212.7 105.7L213.3 105.4L213.8 105.1L214.4 104.8L214.9 104.5L215.5 104.3L216.1 104L216.6 103.7L217.2 103.4L217.8 103.1L218.3 102.9L218.9 102.6L219.4 102.3L220 102.1L220.6 101.8L221.1 101.5L221.7 101.3L222.2 101L222.8 100.7L223.4 100.5L223.9 100.2L224.5 100L225.1 99.7L225.6 99.5L226.2 99.2L226.7 99L227.3 98.8L227.9 98.5L228.4 98.3L229 98L229.5 97.8L230.1 97.6L230.7 97.3L231.2 97.1L231.8 96.9L232.4 96.7L232.9 96.4L233.5 96.2L234 96L234.6 95.8L235.2 95.6L235.7 95.3L236.3 95.1L236.8 94.9L237.4 94.7L238 94.5L238.5 94.3L239.1 94.1L239.6 93.9L240.2 93.7L240.8 93.5L241.3 93.3L241.9 93.1L242.5 92.9L243 92.7L243.6 92.5L244.1 92.3L244.7 92.1L245.3 91.9L245.8 91.7L246.4 91.5L246.9 91.4L247.5 91.2L248.1 91L248.6 90.8L249.2 90.6L249.8 90.5L250.3 90.3L250.9 90.1L251.4 89.9L252 89.8L252.6 89.6L253.1 89.4L253.7 89.3L254.2 89.1L254.8 88.9L255.4 88.8L255.9 88.6L256.5 88.4L257.1 88.3L257.6 88.1L258.2 87.9L258.7 87.8L259.3 87.6L259.9 87.5L260.4 87.3L261 87.2L261.5 87L262.1 86.9L262.7 86.7L263.2 86.6L263.8 86.4L264.4 86.3L264.9 86.1L265.5 86L266 85.9L266.6 85.7L267.2 85.6L267.7 85.4L268.3 85.3L268.8 85.2L269.4 85L270 84.9L270.5 84.8L271.1 84.6L271.6 84.5L272.2 84.4L272.8 84.2L273.3 84.1L273.9 84L274.5 83.8L275 83.7L275.6 83.6L276.1 83.5L276.7 83.3L277.3 83.2L277.8 83.1L278.4 83L278.9 82.9L279.5 82.7L280.1 82.6L280.6 82.5L281.2 82.4L281.8 82.3L282.3 82.2L282.9 82.1L283.4 81.9L284 81.8L284.6 81.7L285.1 81.6L285.7 81.5L286.2 81.4L286.8 81.3L287.4 81.2L287.9 81.1L288.5 81L289.1 80.9L289.6 80.8L290.2 80.7L290.7 80.6L291.3 80.5L291.9 80.4L292.4 80.3L293 80.2L293.5 80.1L294.1 80L294.7 79.9L295.2 79.8L295.8 79.7L296.4 79.6L296.9 79.5L297.5 79.4L298 79.3L298.6 79.2L299.2 79.1L299.7 79L300.3 79L300.8 78.9L301.4 78.8L302 78.7L302.5 78.6L303.1 78.5L303.6 78.4L304.2 78.4L304.8 78.3L305.3 78.2L305.9 78.1L306.5 78L307 77.9L307.6 77.9L308.1 77.8L308.7 77.7L309.3 77.6L309.8 77.5L310.4 77.5L310.9 77.4L311.5 77.3L312.1 77.2L312.6 77.2L313.2 77.1L313.8 77L314.3 76.9L314.9 76.9L315.4 76.8L316 76.7L316.6 76.7L317.1 76.6L317.7 76.5L318.2 76.4L318.8 76.4L319.4 76.3L319.9 76.2L320.5 76.2L321.1 76.1L321.6 76L322.2 76L322.7 75.9L323.3 75.8L323.9 75.8L324.4 75.7L325 75.7L325.5 75.6L326.1 75.5L326.7 75.5L327.2 75.4L327.8 75.3L328.4 75.3L328.9 75.2L329.5 75.2L330 75.1L330.6 75L331.2 75L331.7 74.9L332.3 74.9L332.8 74.8L333.4 74.8L334 74.7L334.5 74.6L335.1 74.6L335.6 74.5L336.2 74.5L336.8 74.4L337.3 74.4L337.9 74.3L338.5 74.3L339 74.2L339.6 74.2L340.1 74.1L340.7 74.1L341.3 74L341.8 74L342.4 73.9L342.9 73.9L343.5 73.8L344.1 73.8L344.6 73.7L345.2 73.7L345.8 73.6L346.3 73.6L346.9 73.5L347.4 73.5L348 73.4L348.6 73.4L349.1 73.3L349.7 73.3L350.2 73.3L350.8 73.2L351.4 73.2L351.9 73.1L352.5 73.1L353.1 73L353.6 73L354.2 72.9L354.7 72.9L355.3 72.9L355.9 72.8L356.4 72.8L357 72.7L357.5 72.7L358.1 72.7L358.7 72.6L359.2 72.6L359.8 72.5L360.4 72.5L360.9 72.5L361.5 72.4L362 72.4L362.6 72.3L363.2 72.3L363.7 72.3L364.3 72.2L364.8 72.2L365.4 72.2L366 72.1L366.5 72.1L367.1 72.1L367.6 72L368.2 72L368.8 72L369.3 71.9L369.9 71.9L370.5 71.8L371 71.8L371.6 71.8L372.1 71.7L372.7 71.7L373.3 71.7L373.8 71.7L374.4 71.6L374.9 71.6L375.5 71.6L376.1 71.5L376.6 71.5L377.2 71.5L377.8 71.4L378.3 71.4L378.9 71.4L379.4 71.3L380 71.3L380.6 71.3L381.1 71.3L381.7 71.2L382.2 71.2L382.8 71.2L383.4 71.1L383.9 71.1L384.5 71.1L385.1 71.1L385.6 71L386.2 71L386.7 71L387.3 70.9L387.9 70.9L388.4 70.9L389 70.9L389.5 70.8L390.1 70.8L390.7 70.8L391.2 70.8L391.8 70.7L392.4 70.7L392.9 70.7L393.5 70.7L394 70.6L394.6 70.6L395.2 70.6L395.7 70.6L396.3 70.5L396.8 70.5L397.4 70.5L398 70.5L398.5 70.4L399.1 70.4L399.6 70.4L400.2 70.4L400.8 70.4L401.3 70.3L401.9 70.3L402.5 70.3L403 70.3L403.6 70.2L404.1 70.2L404.7 70.2L405.3 70.2L405.8 70.2L406.4 70.1L406.9 70.1L407.5 70.1L408.1 70.1L408.6 70.1L409.2 70L409.8 70L410.3 70L410.9 70L411.4 70L412 69.9L412.6 69.9L413.1 69.9L413.7 69.9L414.2 69.9L414.8 69.8L415.4 69.8L415.9 69.8L416.5 69.8L417.1 69.8L417.6 69.8L418.2 69.7L418.7 69.7L419.3 69.7L419.9 69.7L420.4 69.7L421 69.7L421.5 69.6L422.1 69.6L422.7 69.6L423.2 69.6L423.8 69.6L424.4 69.6L424.9 69.5L425.5 69.5L426 69.5L426.6 69.5L427.2 69.5L427.7 69.5L428.3 69.4L428.8 69.4L429.4 69.4L430 69.4L430.5 69.4L431.1 69.4L431.6 69.4L432.2 69.3L432.8 69.3L433.3 69.3L433.9 69.3L434.5 69.3L435 69.3L435.6 69.3L436.1 69.2L436.7 69.2L437.3 69.2L437.8 69.2L438.4 69.2L438.9 69.2L439.5 69.2L440.1 69.1L440.6 69.1L441.2 69.1L441.8 69.1L442.3 69.1L442.9 69.1L443.4 69.1L444 69.1L444.6 69L445.1 69L445.7 69L446.2 69L446.8 69L447.4 69L447.9 69L448.5 69L449.1 69L449.6 68.9L450.2 68.9L450.7 68.9L451.3 68.9L451.9 68.9L452.4 68.9L453 68.9L453.5 68.9L454.1 68.9L454.7 68.8L455.2 68.8L455.8 68.8L456.4 68.8L456.9 68.8L457.5 68.8L458 68.8L458.6 68.8L459.2 68.8L459.7 68.7L460.3 68.7L460.8 68.7L461.4 68.7L462 68.7L462.5 68.7L463.1 68.7L463.6 68.7L464.2 68.7L464.8 68.7L465.3 68.7L465.9 68.6L466.5 68.6L467 68.6L467.6 68.6L468.1 68.6L468.7 68.6L469.3 68.6L469.8 68.6L470.4 68.6L470.9 68.6L471.5 68.6L472.1 68.5L472.6 68.5L473.2 68.5L473.8 68.5L474.3 68.5L474.9 68.5L475.4 68.5L476 68.5L476.6 68.5L477.1 68.5L477.7 68.5L478.2 68.5L478.8 68.5L479.4 68.4L479.9 68.4L480.5 68.4L481.1 68.4L481.6 68.4L482.2 68.4L482.7 68.4L483.3 68.4L483.9 68.4L484.4 68.4L485 68.4L485.5 68.4L486.1 68.4L486.7 68.3L487.2 68.3L487.8 68.3L488.4 68.3L488.9 68.3L489.5 68.3L490 68.3L490.6 68.3L491.2 68.3L491.7 68.3L492.3 68.3L492.8 68.3L493.4 68.3L494 68.3L494.5 68.3L495.1 68.3L495.6 68.2L496.2 68.2L496.8 68.2L497.3 68.2L497.9 68.2L498.5 68.2L499 68.2L499.6 68.2L500.1 68.2L500.7 68.2L501.3 68.2L501.8 68.2L502.4 68.2L502.9 68.2L503.5 68.2L504.1 68.2L504.6 68.2L505.2 68.1L505.8 68.1L506.3 68.1L506.9 68.1L507.4 68.1L508 68.1L508.6 68.1L509.1 68.1L509.7 68.1L510.2 68.1L510.8 68.1L511.4 68.1L511.9 68.1L512.5 68.1L513.1 68.1L513.6 68.1L514.2 68.1L514.7 68.1"/>
<circle class="point" data-id="u1" cx="135.8" cy="177.3" r="4.6"/>
<circle class="point-key" data-id="s1" cx="135.8" cy="177.3" r="4.6"/>
<circle class="point" data-id="u2" cx="186.3" cy="232.2" r="4.6"/>
<circle class="point-key" data-id="s2" cx="186.3" cy="122.4" r="4.6"/>
<circle class="point" data-id="u3" cx="236.8" cy="259.7" r="4.6"/>
<circle class="point-key" data-id="s3" cx="236.8" cy="94.9" r="4.6"/>
<circle class="point" data-id="u4" cx="287.4" cy="273.4" r="4.6"/>
<circle class="point-key" data-id="s4" cx="287.4" cy="81.2" r="4.6"/>
<circle class="point" data-id="u5" cx="337.9" cy="280.3" r="4.6"/>
<circle class="point-key" data-id="s5" cx="337.9" cy="74.3" r="4.6"/>
<text class="label label-sm label-work" x="519.8" y="59.5" text-anchor="end">S∞ = 96</text>
<text class="label label-sm" x="143.8" y="167.3" text-anchor="start">u₁ = S₁ = 48</text>
<text class="label label-sm" x="248.8" y="251.7" text-anchor="start">terms uₙ → 0</text>
<text class="label label-sm" x="295.4" y="103.2" text-anchor="start">sums Sₙ → 96</text>
</g>
</svg>
<figcaption><strong>A convergent GP: terms shrink to 0, sums level off at a/(1 − r).</strong> a = 48, r = ½, so S∞ = 48/(1 − ½) = 96. Partial sums Sₙ = 96(1 − ½ⁿ) = 48, 72, 84, 90, 93, … never overshoot 96.</figcaption>
</figure>

<figure class="graph" id="fig-se-convergence-param">
<svg viewBox="0 0 560 380" width="100%" role="img" aria-label="The graph of y equals 1 over 1 minus 2x with a shaded vertical band for x between minus one half and one half, where the geometric series 1 plus 2x plus (2x) squared and so on converges to this value. The curve has a vertical asymptote at x equals one half.">
<g class="panel" data-frame="-1.2 1.2 -1 6 60 40 440 300">
<polygon class="shade" points="188.3,340.0 371.7,340.0 371.7,40.0 188.3,40.0"/>
<path class="axis" d="M60 297.1H500"/>
<path class="axis" d="M280 340V40"/>
<path class="axis-head" d="M507 297.1L497 292.6L497 301.6Z"/>
<path class="axis-head" d="M280 33L275.5 43L284.5 43Z"/>
<text class="label label-sm" x="504" y="317.1" text-anchor="end">x</text>
<text class="label label-sm" x="290" y="44">y</text>
<path class="tick" d="M96.7 293.6V300.6"/>
<text class="tick-num" x="96.7" y="315.1" text-anchor="middle">−1</text>
<path class="tick" d="M463.3 293.6V300.6"/>
<text class="tick-num" x="463.3" y="315.1" text-anchor="middle">1</text>
<path class="tick" d="M276.5 254.3H283.5"/>
<text class="tick-num" x="269" y="258.3" text-anchor="end">1</text>
<path class="tick" d="M276.5 211.4H283.5"/>
<text class="tick-num" x="269" y="215.4" text-anchor="end">2</text>
<path class="tick" d="M276.5 125.7H283.5"/>
<text class="tick-num" x="269" y="129.7" text-anchor="end">4</text>
<text class="tick-num" x="272" y="314.1" text-anchor="end">0</text>
<path class="guide" d="M371.7 340L371.7 40"/>
<path class="guide" d="M188.3 340L188.3 40"/>
<path class="curve" data-fn="rat:0,1,-2,1" d="M60 284.5L60.5 284.5L61 284.5L61.5 284.5L62 284.5L62.4 284.4L62.9 284.4L63.4 284.4L63.9 284.4L64.4 284.4L64.9 284.3L65.4 284.3L65.9 284.3L66.4 284.3L66.8 284.3L67.3 284.2L67.8 284.2L68.3 284.2L68.8 284.2L69.3 284.2L69.8 284.1L70.3 284.1L70.8 284.1L71.2 284.1L71.7 284L72.2 284L72.7 284L73.2 284L73.7 284L74.2 283.9L74.7 283.9L75.2 283.9L75.6 283.9L76.1 283.8L76.6 283.8L77.1 283.8L77.6 283.8L78.1 283.8L78.6 283.7L79.1 283.7L79.6 283.7L80 283.7L80.5 283.6L81 283.6L81.5 283.6L82 283.6L82.5 283.6L83 283.5L83.5 283.5L84 283.5L84.4 283.5L84.9 283.4L85.4 283.4L85.9 283.4L86.4 283.4L86.9 283.3L87.4 283.3L87.9 283.3L88.4 283.3L88.8 283.3L89.3 283.2L89.8 283.2L90.3 283.2L90.8 283.2L91.3 283.1L91.8 283.1L92.3 283.1L92.8 283.1L93.2 283L93.7 283L94.2 283L94.7 283L95.2 282.9L95.7 282.9L96.2 282.9L96.7 282.9L97.2 282.8L97.6 282.8L98.1 282.8L98.6 282.8L99.1 282.7L99.6 282.7L100.1 282.7L100.6 282.7L101.1 282.6L101.6 282.6L102 282.6L102.5 282.5L103 282.5L103.5 282.5L104 282.5L104.5 282.4L105 282.4L105.5 282.4L106 282.4L106.4 282.3L106.9 282.3L107.4 282.3L107.9 282.2L108.4 282.2L108.9 282.2L109.4 282.2L109.9 282.1L110.4 282.1L110.8 282.1L111.3 282.1L111.8 282L112.3 282L112.8 282L113.3 281.9L113.8 281.9L114.3 281.9L114.8 281.9L115.2 281.8L115.7 281.8L116.2 281.8L116.7 281.7L117.2 281.7L117.7 281.7L118.2 281.6L118.7 281.6L119.2 281.6L119.6 281.6L120.1 281.5L120.6 281.5L121.1 281.5L121.6 281.4L122.1 281.4L122.6 281.4L123.1 281.3L123.6 281.3L124 281.3L124.5 281.2L125 281.2L125.5 281.2L126 281.2L126.5 281.1L127 281.1L127.5 281.1L128 281L128.4 281L128.9 281L129.4 280.9L129.9 280.9L130.4 280.9L130.9 280.8L131.4 280.8L131.9 280.8L132.4 280.7L132.8 280.7L133.3 280.7L133.8 280.6L134.3 280.6L134.8 280.6L135.3 280.5L135.8 280.5L136.3 280.5L136.8 280.4L137.2 280.4L137.7 280.3L138.2 280.3L138.7 280.3L139.2 280.2L139.7 280.2L140.2 280.2L140.7 280.1L141.2 280.1L141.6 280.1L142.1 280L142.6 280L143.1 280L143.6 279.9L144.1 279.9L144.6 279.8L145.1 279.8L145.6 279.8L146 279.7L146.5 279.7L147 279.7L147.5 279.6L148 279.6L148.5 279.5L149 279.5L149.5 279.5L150 279.4L150.4 279.4L150.9 279.3L151.4 279.3L151.9 279.3L152.4 279.2L152.9 279.2L153.4 279.1L153.9 279.1L154.4 279.1L154.8 279L155.3 279L155.8 278.9L156.3 278.9L156.8 278.9L157.3 278.8L157.8 278.8L158.3 278.7L158.8 278.7L159.2 278.6L159.7 278.6L160.2 278.6L160.7 278.5L161.2 278.5L161.7 278.4L162.2 278.4L162.7 278.3L163.2 278.3L163.6 278.3L164.1 278.2L164.6 278.2L165.1 278.1L165.6 278.1L166.1 278L166.6 278L167.1 277.9L167.6 277.9L168 277.8L168.5 277.8L169 277.8L169.5 277.7L170 277.7L170.5 277.6L171 277.6L171.5 277.5L172 277.5L172.4 277.4L172.9 277.4L173.4 277.3L173.9 277.3L174.4 277.2L174.9 277.2L175.4 277.1L175.9 277.1L176.4 277L176.8 277L177.3 276.9L177.8 276.9L178.3 276.8L178.8 276.8L179.3 276.7L179.8 276.7L180.3 276.6L180.8 276.6L181.2 276.5L181.7 276.5L182.2 276.4L182.7 276.4L183.2 276.3L183.7 276.2L184.2 276.2L184.7 276.1L185.2 276.1L185.6 276L186.1 276L186.6 275.9L187.1 275.9L187.6 275.8L188.1 275.7L188.6 275.7L189.1 275.6L189.6 275.6L190 275.5L190.5 275.5L191 275.4L191.5 275.3L192 275.3L192.5 275.2L193 275.2L193.5 275.1L194 275L194.4 275L194.9 274.9L195.4 274.9L195.9 274.8L196.4 274.7L196.9 274.7L197.4 274.6L197.9 274.5L198.4 274.5L198.8 274.4L199.3 274.3L199.8 274.3L200.3 274.2L200.8 274.2L201.3 274.1L201.8 274L202.3 274L202.8 273.9L203.2 273.8L203.7 273.7L204.2 273.7L204.7 273.6L205.2 273.5L205.7 273.5L206.2 273.4L206.7 273.3L207.2 273.3L207.6 273.2L208.1 273.1L208.6 273L209.1 273L209.6 272.9L210.1 272.8L210.6 272.8L211.1 272.7L211.6 272.6L212 272.5L212.5 272.5L213 272.4L213.5 272.3L214 272.2L214.5 272.1L215 272.1L215.5 272L216 271.9L216.4 271.8L216.9 271.8L217.4 271.7L217.9 271.6L218.4 271.5L218.9 271.4L219.4 271.3L219.9 271.3L220.4 271.2L220.8 271.1L221.3 271L221.8 270.9L222.3 270.8L222.8 270.8L223.3 270.7L223.8 270.6L224.3 270.5L224.8 270.4L225.2 270.3L225.7 270.2L226.2 270.1L226.7 270L227.2 269.9L227.7 269.9L228.2 269.8L228.7 269.7L229.2 269.6L229.6 269.5L230.1 269.4L230.6 269.3L231.1 269.2L231.6 269.1L232.1 269L232.6 268.9L233.1 268.8L233.6 268.7L234 268.6L234.5 268.5L235 268.4L235.5 268.3L236 268.2L236.5 268.1L237 268L237.5 267.9L238 267.8L238.4 267.7L238.9 267.5L239.4 267.4L239.9 267.3L240.4 267.2L240.9 267.1L241.4 267L241.9 266.9L242.4 266.8L242.8 266.6L243.3 266.5L243.8 266.4L244.3 266.3L244.8 266.2L245.3 266.1L245.8 265.9L246.3 265.8L246.8 265.7L247.2 265.6L247.7 265.4L248.2 265.3L248.7 265.2L249.2 265.1L249.7 264.9L250.2 264.8L250.7 264.7L251.2 264.5L251.6 264.4L252.1 264.3L252.6 264.1L253.1 264L253.6 263.9L254.1 263.7L254.6 263.6L255.1 263.5L255.6 263.3L256 263.2L256.5 263L257 262.9L257.5 262.7L258 262.6L258.5 262.4L259 262.3L259.5 262.1L260 262L260.4 261.8L260.9 261.7L261.4 261.5L261.9 261.3L262.4 261.2L262.9 261L263.4 260.9L263.9 260.7L264.4 260.5L264.8 260.4L265.3 260.2L265.8 260L266.3 259.9L266.8 259.7L267.3 259.5L267.8 259.3L268.3 259.1L268.8 259L269.2 258.8L269.7 258.6L270.2 258.4L270.7 258.2L271.2 258L271.7 257.8L272.2 257.7L272.7 257.5L273.2 257.3L273.6 257.1L274.1 256.9L274.6 256.7L275.1 256.5L275.6 256.2L276.1 256L276.6 255.8L277.1 255.6L277.6 255.4L278 255.2L278.5 255L279 254.7L279.5 254.5L280 254.3L280.5 254.1L281 253.8L281.5 253.6L282 253.4L282.4 253.1L282.9 252.9L283.4 252.6L283.9 252.4L284.4 252.1L284.9 251.9L285.4 251.6L285.9 251.4L286.4 251.1L286.8 250.8L287.3 250.6L287.8 250.3L288.3 250L288.8 249.7L289.3 249.5L289.8 249.2L290.3 248.9L290.8 248.6L291.2 248.3L291.7 248L292.2 247.7L292.7 247.4L293.2 247.1L293.7 246.8L294.2 246.4L294.7 246.1L295.2 245.8L295.6 245.5L296.1 245.1L296.6 244.8L297.1 244.4L297.6 244.1L298.1 243.7L298.6 243.4L299.1 243L299.6 242.7L300 242.3L300.5 241.9L301 241.5L301.5 241.1L302 240.8L302.5 240.4L303 239.9L303.5 239.5L304 239.1L304.4 238.7L304.9 238.3L305.4 237.8L305.9 237.4L306.4 237L306.9 236.5L307.4 236L307.9 235.6L308.4 235.1L308.8 234.6L309.3 234.1L309.8 233.6L310.3 233.1L310.8 232.6L311.3 232.1L311.8 231.5L312.3 231L312.8 230.5L313.2 229.9L313.7 229.3L314.2 228.8L314.7 228.2L315.2 227.6L315.7 227L316.2 226.3L316.7 225.7L317.2 225.1L317.6 224.4L318.1 223.8L318.6 223.1L319.1 222.4L319.6 221.7L320.1 221L320.6 220.2L321.1 219.5L321.6 218.7L322 218L322.5 217.2L323 216.4L323.5 215.6L324 214.7L324.5 213.9L325 213L325.5 212.1L326 211.2L326.4 210.3L326.9 209.3L327.4 208.4L327.9 207.4L328.4 206.3L328.9 205.3L329.4 204.2L329.9 203.2L330.4 202L330.8 200.9L331.3 199.7L331.8 198.5L332.3 197.3L332.8 196.1L333.3 194.8L333.8 193.5L334.3 192.1L334.8 190.7L335.2 189.3L335.7 187.8L336.2 186.3L336.7 184.8L337.2 183.2L337.7 181.5L338.2 179.8L338.7 178.1L339.2 176.3L339.6 174.5L340.1 172.6L340.6 170.6L341.1 168.6L341.6 166.5L342.1 164.3L342.6 162.1L343.1 159.8L343.6 157.4L344 154.9L344.5 152.4L345 149.7L345.5 146.9L346 144.1L346.5 141.1L347 138L347.5 134.8L348 131.5L348.4 128L348.9 124.3L349.4 120.5L349.9 116.6L350.4 112.4L350.9 108.1L351.4 103.5L351.9 98.7L352.4 93.7L352.8 88.4L353.3 82.9L353.8 77L354.3 70.8L354.8 64.2L355.3 57.3L355.8 49.9L356.3 42M463.3 340L463.8 339.8L464.3 339.5L464.8 339.3L465.3 339.1L465.8 338.9L466.3 338.7L466.8 338.5L467.2 338.2L467.7 338L468.2 337.8L468.7 337.6L469.2 337.4L469.7 337.2L470.2 337L470.7 336.8L471.2 336.6L471.6 336.4L472.1 336.2L472.6 336.1L473.1 335.9L473.6 335.7L474.1 335.5L474.6 335.3L475.1 335.1L475.6 335L476 334.8L476.5 334.6L477 334.4L477.5 334.3L478 334.1L478.5 333.9L479 333.8L479.5 333.6L480 333.4L480.4 333.3L480.9 333.1L481.4 332.9L481.9 332.8L482.4 332.6L482.9 332.5L483.4 332.3L483.9 332.2L484.4 332L484.8 331.9L485.3 331.7L485.8 331.6L486.3 331.4L486.8 331.3L487.3 331.1L487.8 331L488.3 330.8L488.8 330.7L489.2 330.6L489.7 330.4L490.2 330.3L490.7 330.1L491.2 330L491.7 329.9L492.2 329.7L492.7 329.6L493.2 329.5L493.6 329.4L494.1 329.2L494.6 329.1L495.1 329L495.6 328.8L496.1 328.7L496.6 328.6L497.1 328.5L497.6 328.3L498 328.2L498.5 328.1L499 328L499.5 327.9L500 327.8"/>
<circle class="point" data-id="left" cx="188.3" cy="275.7" r="4.6"/>
<circle class="point-key" data-id="zero" cx="280" cy="254.3" r="4.6"/>
<circle class="point" data-id="quarter" cx="325.8" cy="211.4" r="4.6"/>
<circle class="point-open" data-id="end-l" cx="188.3" cy="297.1" r="4.6"/>
<circle class="point-open" data-id="end-r" cx="371.7" cy="297.1" r="4.6"/>
<text class="label label-sm" x="180.3" y="279.7" text-anchor="end">(−½, ½)</text>
<text class="label label-sm" x="333.8" y="215.4" text-anchor="start">(¼, 2)</text>
<text class="label label-sm label-work" x="280" y="65.7" text-anchor="middle">converges: |2x| &lt; 1</text>
<text class="label label-sm" x="377.7" y="315.1" text-anchor="start">x = ½</text>
<text class="label label-sm" x="182.3" y="315.1" text-anchor="end">x = −½</text>
</g>
</svg>
<figcaption><strong>When the ratio contains x, convergence restricts x.</strong> 1 + 2x + (2x)² + … has a = 1 and r = 2x, so it converges only for −1 &lt; 2x &lt; 1, i.e. −½ &lt; x &lt; ½, and then S∞ = 1/(1 − 2x). At x = ¼ the sum is 2; as x → ½ the sum grows without bound; at x = ½ itself the series diverges.</figcaption>
</figure>

<figure class="graph" id="fig-se-linked">
<svg viewBox="0 0 560 350" width="100%" role="img" aria-label="The terms of the arithmetic progression 2, 8, 14, 20, 26, 32, 38 plotted against n along a straight line. The first, second and sixth terms (2, 8 and 32) are highlighted: they also form a geometric progression with ratio 4.">
<g class="panel" data-frame="-0.5 7.5 -5 40 60 40 440 260">
<path class="axis" d="M60 271.1H500"/>
<path class="axis" d="M87.5 300V40"/>
<path class="axis-head" d="M507 271.1L497 266.6L497 275.6Z"/>
<path class="axis-head" d="M87.5 33L83 43L92 43Z"/>
<text class="label label-sm" x="504" y="291.1" text-anchor="end">n</text>
<text class="label label-sm" x="97.5" y="44">uₙ</text>
<path class="tick" d="M142.5 267.6V274.6"/>
<text class="tick-num" x="142.5" y="289.1" text-anchor="middle">1</text>
<path class="tick" d="M197.5 267.6V274.6"/>
<text class="tick-num" x="197.5" y="289.1" text-anchor="middle">2</text>
<path class="tick" d="M252.5 267.6V274.6"/>
<text class="tick-num" x="252.5" y="289.1" text-anchor="middle">3</text>
<path class="tick" d="M307.5 267.6V274.6"/>
<text class="tick-num" x="307.5" y="289.1" text-anchor="middle">4</text>
<path class="tick" d="M362.5 267.6V274.6"/>
<text class="tick-num" x="362.5" y="289.1" text-anchor="middle">5</text>
<path class="tick" d="M417.5 267.6V274.6"/>
<text class="tick-num" x="417.5" y="289.1" text-anchor="middle">6</text>
<path class="tick" d="M472.5 267.6V274.6"/>
<text class="tick-num" x="472.5" y="289.1" text-anchor="middle">7</text>
<path class="tick" d="M84 224.9H91"/>
<text class="tick-num" x="76.5" y="228.9" text-anchor="end">8</text>
<path class="tick" d="M84 86.2H91"/>
<text class="tick-num" x="76.5" y="90.2" text-anchor="end">32</text>
<text class="tick-num" x="79.5" y="288.1" text-anchor="end">0</text>
<path class="curve-3" data-fn="line:6,-4" d="M104 283.8L105.5 282.9L107.1 281.9L108.6 280.9L110.1 280L111.7 279L113.2 278L114.7 277L116.3 276.1L117.8 275.1L119.4 274.1L120.9 273.2L122.4 272.2L124 271.2L125.5 270.3L127 269.3L128.6 268.3L130.1 267.4L131.6 266.4L133.2 265.4L134.7 264.5L136.2 263.5L137.8 262.5L139.3 261.6L140.8 260.6L142.4 259.6L143.9 258.7L145.5 257.7L147 256.7L148.5 255.8L150.1 254.8L151.6 253.8L153.1 252.9L154.7 251.9L156.2 250.9L157.7 249.9L159.3 249L160.8 248L162.3 247L163.9 246.1L165.4 245.1L167 244.1L168.5 243.2L170 242.2L171.6 241.2L173.1 240.3L174.6 239.3L176.2 238.3L177.7 237.4L179.2 236.4L180.8 235.4L182.3 234.5L183.8 233.5L185.4 232.5L186.9 231.6L188.4 230.6L190 229.6L191.5 228.7L193.1 227.7L194.6 226.7L196.1 225.8L197.7 224.8L199.2 223.8L200.7 222.9L202.3 221.9L203.8 220.9L205.3 219.9L206.9 219L208.4 218L209.9 217L211.5 216.1L213 215.1L214.6 214.1L216.1 213.2L217.6 212.2L219.2 211.2L220.7 210.3L222.2 209.3L223.8 208.3L225.3 207.4L226.8 206.4L228.4 205.4L229.9 204.5L231.4 203.5L233 202.5L234.5 201.6L236 200.6L237.6 199.6L239.1 198.7L240.7 197.7L242.2 196.7L243.7 195.8L245.3 194.8L246.8 193.8L248.3 192.9L249.9 191.9L251.4 190.9L252.9 189.9L254.5 189L256 188L257.5 187L259.1 186.1L260.6 185.1L262.1 184.1L263.7 183.2L265.2 182.2L266.8 181.2L268.3 180.3L269.8 179.3L271.4 178.3L272.9 177.4L274.4 176.4L276 175.4L277.5 174.5L279 173.5L280.6 172.5L282.1 171.6L283.6 170.6L285.2 169.6L286.7 168.7L288.2 167.7L289.8 166.7L291.3 165.8L292.9 164.8L294.4 163.8L295.9 162.8L297.5 161.9L299 160.9L300.5 159.9L302.1 159L303.6 158L305.1 157L306.7 156.1L308.2 155.1L309.7 154.1L311.3 153.2L312.8 152.2L314.4 151.2L315.9 150.3L317.4 149.3L319 148.3L320.5 147.4L322 146.4L323.6 145.4L325.1 144.5L326.6 143.5L328.2 142.5L329.7 141.6L331.2 140.6L332.8 139.6L334.3 138.7L335.8 137.7L337.4 136.7L338.9 135.8L340.5 134.8L342 133.8L343.5 132.8L345.1 131.9L346.6 130.9L348.1 129.9L349.7 129L351.2 128L352.7 127L354.3 126.1L355.8 125.1L357.3 124.1L358.9 123.2L360.4 122.2L361.9 121.2L363.5 120.3L365 119.3L366.6 118.3L368.1 117.4L369.6 116.4L371.2 115.4L372.7 114.5L374.2 113.5L375.8 112.5L377.3 111.6L378.8 110.6L380.4 109.6L381.9 108.7L383.4 107.7L385 106.7L386.5 105.8L388.1 104.8L389.6 103.8L391.1 102.8L392.7 101.9L394.2 100.9L395.7 99.9L397.3 99L398.8 98L400.3 97L401.9 96.1L403.4 95.1L404.9 94.1L406.5 93.2L408 92.2L409.5 91.2L411.1 90.3L412.6 89.3L414.2 88.3L415.7 87.4L417.2 86.4L418.8 85.4L420.3 84.5L421.8 83.5L423.4 82.5L424.9 81.6L426.4 80.6L428 79.6L429.5 78.7L431 77.7L432.6 76.7L434.1 75.8L435.6 74.8L437.2 73.8L438.7 72.8L440.3 71.9L441.8 70.9L443.3 69.9L444.9 69L446.4 68L447.9 67L449.5 66.1L451 65.1L452.5 64.1L454.1 63.2L455.6 62.2L457.1 61.2L458.7 60.3L460.2 59.3L461.8 58.3L463.3 57.4L464.8 56.4L466.4 55.4L467.9 54.5L469.4 53.5L471 52.5L472.5 51.6"/>
<circle class="point-key" data-id="n1" cx="142.5" cy="259.6" r="4.6"/>
<circle class="point-key" data-id="n2" cx="197.5" cy="224.9" r="4.6"/>
<circle class="point" data-id="n3" cx="252.5" cy="190.2" r="4.6"/>
<circle class="point" data-id="n4" cx="307.5" cy="155.6" r="4.6"/>
<circle class="point" data-id="n5" cx="362.5" cy="120.9" r="4.6"/>
<circle class="point-key" data-id="n6" cx="417.5" cy="86.2" r="4.6"/>
<circle class="point" data-id="n7" cx="472.5" cy="51.6" r="4.6"/>
<text class="label label-sm" x="150.5" y="275.6" text-anchor="start">2</text>
<text class="label label-sm" x="205.5" y="240.9" text-anchor="start">8</text>
<text class="label label-sm" x="409.5" y="78.2" text-anchor="end">32</text>
<text class="label label-sm label-work" x="98.5" y="57.3" text-anchor="start">u₁, u₂, u₆ = 2, 8, 32 is a GP: ×4, ×4</text>
</g>
</svg>
<figcaption><strong>Linked AP and GP: turn each statement into an equation in a and d.</strong> If u₁, u₂, u₆ of an AP are in GP, then (a + d)² = a(a + 5d), so d² = 3ad and d = 3a (d ≠ 0). With a = 2: d = 6 and the terms 2, 8, 32 have ratio 4.</figcaption>
</figure>

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Series problem] --> B{What's being asked?}
    B -->|"Expand or find a term of (a+b)^n"| C["See Diagram B"]
    B -->|"Given a sequence with constant DIFFERENCE"| D["Arithmetic progression — Steps 4-5"]
    B -->|"Given a sequence with constant RATIO"| E["Geometric progression — Steps 6-7"]
    B -->|"Sum to infinity requested"| F["Check -1 < r < 1 first, then S∞ = a/(1-r)"]
    B -->|"Three terms given, asked if AP or GP, or to find an unknown"| G["Set up 2b=a+c (AP) or b²=ac (GP) directly — often becomes a quadratic"]
```

**B — Binomial expansion / finding one term**

```mermaid
flowchart TD
    A["(a+b)^n, need the whole expansion or one term"] --> B{Whole expansion, or just one term?}
    B -->|Whole expansion| C["Write out (r+1)th term = C(n,r) a^(n-r) b^r for r = 0,1,...,n"]
    B -->|"One specific term (e.g. term in x^3)"| D["Identify r from the power needed, substitute directly into C(n,r) a^(n-r) b^r — don't expand everything"]
```

---

## Worked examples

### Example 1 — Expanding $(1+x)^n$

*Expand $(1+x)^5$.*

Row 5 of Pascal's triangle: $1,5,10,10,5,1$.
$$(1+x)^5=1+5x+10x^2+10x^3+5x^4+x^5$$

### Example 2 — Finding one term of $(a+b)^n$

*Find the coefficient of $x^3$ in the expansion of $(2+3x)^6$.*

Using the $(r+1)$th term $=\dbinom 6ra^{6-r}b^r$ with $a=2,\ b=3x$: the term in $x^3$ needs $r=3$.
$$\binom 63(2)^{6-3}(3x)^3=20\times8\times27x^3=4320x^3$$
So the coefficient is $4320$.

### Example 3 — Solving for an unknown coefficient

*In the expansion of $(1+ax)^7$, the coefficient of $x^2$ is $84$. Find the possible values of $a$.*

The term in $x^2$ is $\dbinom72(ax)^2=21a^2x^2$. So $21a^2=84 \implies a^2=4 \implies a=\pm2$.

### Example 4 — AP: $n$th term and sum

*The first term of an AP is $5$ and the common difference is $3$. Find the $20$th term and the sum of the first $20$ terms.*

$20\text{th term}=5+19(3)=5+57=62$.

$S_{20}=\dfrac{20}2(5+62)=10(67)=670$.

### Example 5 — Recognising an AP from three terms

*The numbers $5,\ x,\ 17$ are in arithmetic progression. Find $x$.*

$2x=5+17=22 \implies x=11$.

### Example 6 — GP: $n$th term and sum

*The first term of a GP is $3$ and the common ratio is $2$. Find the $6$th term and the sum of the first $6$ terms.*

$6\text{th term}=3(2)^5=3(32)=96$.

$S_6=\dfrac{3(2^6-1)}{2-1}=3(63)=189$.

### Example 7 — Recognising a GP from three terms

*The numbers $4,\ x,\ 9$ are in geometric progression. Find the possible values of $x$.*

$x^2=4(9)=36 \implies x=\pm6$.

### Example 8 — Sum to infinity

*A geometric progression has first term $8$ and common ratio $\dfrac12$. Find the sum to infinity.*

Check convergence: $-1<\dfrac12<1$ ✓. $$S_\infty=\frac{8}{1-\frac12}=\frac{8}{\frac12}=16$$

### Example 9 — Mixed AP and GP (a classic combined-progression question)

*An arithmetic progression has first term $5$ and common difference $d$. The $1$st, $4$th, and $8$th terms of this AP are also the first three terms of a geometric progression. Find the possible non-zero value(s) of $d$.*

AP terms: $1\text{st}=5$, $4\text{th}=5+3d$, $8\text{th}=5+7d$.

These three form a GP, so by Step 7's test: $(5+3d)^2=5(5+7d)$.
$$25+30d+9d^2=25+35d \implies 9d^2-5d=0 \implies d(9d-5)=0 \implies d=0 \text{ or } d=\frac59$$
Rejecting the trivial $d=0$ (which would make all AP terms equal $5$, technically also a degenerate GP but not the intended answer): $$d=\frac59$$

*(Check: terms become $5,\ \frac{20}3,\ \frac{80}9$ — ratio $\frac{20/3}{5}=\frac43$, and $\frac{80/9}{20/3}=\frac{80}9\times\frac3{20}=\frac{240}{180}=\frac43$ ✓ — confirmed a genuine GP.)*

### Example 10 — Coefficient in a product of two expansions

*Find the coefficient of $x^2$ in the expansion of $(1+2x)^5(3-x)^5$.*

Expand each factor only as far as $x^2$ (Step 1/2):
$$(1+2x)^5=1+10x+40x^2+\cdots \qquad\qquad (3-x)^5=243-405x+270x^2+\cdots$$

The coefficient of $x^2$ in the product comes from every pairing of powers that adds to $2$: $(x^0\times x^2)+(x^1\times x^1)+(x^2\times x^0)$:
$$(1)(270)+(10)(-405)+(40)(243)=270-4050+9720=5940$$

---

## Tips & tricks (exam speed)

- **Spot AP vs GP by asking one question: is it adding or multiplying?** A constant difference between consecutive terms means AP; a constant ratio means GP. Don't overthink it.
- **For three given terms, go straight to $2b=a+c$ or $b^2=ac$.** If you are only given three expressions and asked for an unknown, you do not need to bring in $d$ or $r$.
- **Always check $S_\infty$ against the convergence condition first.** If a question gives $r=1.5$ or $r=-2$ and still asks for a "sum to infinity", something has gone wrong. Check your working (or how you read the question) before you calculate.
- **To find one binomial term, put $r$ in directly.** Do not write out the whole expansion and then pick out the term. That wastes time and leads to arithmetic slips.
- **"Possible values" in an AP, GP or binomial-coefficient question is a strong hint that a quadratic is coming.** It may come from squaring in the GP condition, or from a coefficient equation involving $a^2$. But do not assume both roots are valid. Example 9 rejects one as trivial, and Q8 rejects both. Always check each root against the question's conditions before you report it.
- **Double-check which sum formula variant avoids a negative or awkward denominator.** $S_n=\dfrac{a(1-r^n)}{1-r}$ and $\dfrac{a(r^n-1)}{r-1}$ are identical — pick whichever keeps your numbers positive.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Confusing the term number with $r$.** The $(r+1)$th term uses $\dbinom nr$, not $\dbinom n{(r+1)}$ — an easy off-by-one slip when asked for, say, "the 4th term" (that's $r=3$).
- **Using $S_\infty=\dfrac{a}{1-r}$ without checking $-1<r<1$** — the formula gives a numerical answer even when it's mathematically meaningless for a divergent series.
- **Sign errors in the AP/GP three-term conditions**, especially $2b=a+c$ written or rearranged incorrectly.
- **Reporting only one root when both are valid.** A quadratic from an AP, GP or binomial condition can have two valid values (as in Examples 3 and 7). The reverse mistake is keeping a root that should be rejected as trivial or invalid (Example 9 rejects $d=0$; Q8 rejects both roots).
- **Factorial/coefficient arithmetic slips** — miscomputing $n!$ or $\dbinom nr$ by hand under time pressure; a quick Pascal's-triangle cross-check catches most of these for small $n$.
- **Mixing up $a^{n-r}b^r$ the wrong way round** in $(a+b)^n$ — the power of $a$ decreases as $r$ increases, not the reverse.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Watch the signs in the second and third terms.** Students who knew the binomial expansion were usually accurate. But sign errors in the second and third terms were common, especially with $(a-bx)^n$. Put $(-bx)$ in brackets when you raise it to a power.
- **Include the constant term.** When asked for the first terms of an expansion, several candidates left out the constant term and lost a mark.
- **Powers of powers multiply.** $(x^2)^5=x^{10}$, not $x^7$: this exact error cost candidates the correct term in $x^5$.
- **Use the binomial formula, not repeated multiplication.** Weaker responses multiplied out five brackets by hand, which generated multiple errors.
- **Don't round too early.** Keep fractions exact (for example $r=\tfrac{2}{3}$) until the final step; early rounding is a reported cause of inaccurate answers.

**Sources:** [Examiner report, Nov 2022](https://pastpapers.co/caie/A-Level/Mathematics-9709/2022-Oct-Nov/9709_w22_er.pdf) · [Examiner report, June 2021](https://examsolutions.s3.eu-west-2.amazonaws.com/exam+papers/maths/IAL/9709_s21_er.pdf) · [ExamPilot: 9709 Series](https://exampilot.io/cambridge/9709/pure-1/series)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Expand $(1+x)^6$ in ascending powers of $x$.
*Why it matters:* Pascal's triangle fluency underlies every other question in this section. *Watch out for:* miscopying a row of Pascal's triangle under time pressure.

**Q2 — Foundation.** Find the term in $x^4$ in the expansion of $(3+x)^7$.
*Why it matters:* direct rehearsal of the general-term substitution method. *Watch out for:* using $a^r b^{n-r}$ instead of $a^{n-r}b^r$.

**Q3 — Intermediate.** In the expansion of $(2-ax)^5$, the coefficient of $x^2$ is $640$. Find the possible values of $a$.
*Why it matters:* combines the general-term formula with solving an equation for an unknown parameter. *Watch out for:* sign errors from the $-ax$ (an odd power of $r$ will flip the sign).

**Q4 — Intermediate.** The 5th term of an AP is $23$ and the 12th term is $58$. Find the first term and common difference, and hence the sum of the first $15$ terms.
*Why it matters:* recovering $a$ and $d$ from two given terms (rather than being given them directly) is a very common opening to AP questions. *Watch out for:* setting up the two equations with the wrong term-number offsets.

**Q5 — Intermediate.** The numbers $2x-1,\ x+4,\ 3x-2$ are consecutive terms of an arithmetic progression. Find $x$.
*Why it matters:* applies the $2b=a+c$ test to algebraic expressions rather than plain numbers. *Watch out for:* expanding $2(x+4)$ incorrectly on the left of the condition.

**Q6 — Intermediate.** The 3rd term of a GP is $18$ and the 6th term is $486$. Find the common ratio and the first term.
*Why it matters:* dividing one GP term by another to eliminate $a$ and isolate $r^{(\text{difference in position})}$ is a key GP technique. *Watch out for:* forgetting that dividing term 6 by term 3 gives $r^3$, not $r^6$ or $r$.

**Q7 — Challenge.** A geometric progression has first term $12$ and sum to infinity $16$. Find the common ratio and the 4th term.
*Why it matters:* working backwards from $S_\infty$ to find $r$ is a common "reverse" question style. *Watch out for:* forgetting to verify your found value of $r$ actually satisfies $-1<r<1$.

**Q8 — Challenge.** The first three terms of an arithmetic progression are $3,\ 3+d,\ 3+2d$. These same three numbers, in the same order, are also the first three terms of a geometric progression. Find the possible non-zero value(s) of $d$.
*Why it matters:* a compact version of Example 9's mixed-progression technique. *Watch out for:* not rejecting the trivial (all-terms-equal) solution when the question asks for a non-zero answer.

**Q9 — Challenge (synthesis).** The coefficients of $x$ and $x^2$ in the expansion of $(1+x)^n$ are in the ratio $1:3$. Find the value of $n$.
*Why it matters:* forming a ratio (rather than a single equation) from two binomial coefficients is a step up in abstraction, and simplifies to a clean linear equation in $n$. *Watch out for:* setting the ratio up upside down.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** Row 6 of Pascal's triangle: $1,6,15,20,15,6,1$. $$(1+x)^6=1+6x+15x^2+20x^3+15x^4+6x^5+x^6$$

**A2.** $(r+1)$th term with $r=4$: $\dbinom74(3)^{7-4}x^4=35\times27\times x^4=945x^4$.

**A3.** Term in $x^2$ ($r=2$): $\dbinom52(2)^3(-ax)^2=10\times8\times a^2x^2=80a^2x^2$. So $80a^2=640 \implies a^2=8 \implies a=\pm2\sqrt2$.

**A4.** $5\text{th}=a+4d=23$; $12\text{th}=a+11d=58$. Subtracting: $7d=35 \implies d=5$; then $a=23-4(5)=3$. $S_{15}=\dfrac{15}2[2(3)+14(5)]=\dfrac{15}2(6+70)=\dfrac{15}2(76)=570$.

**A5.** $2(x+4)=(2x-1)+(3x-2) \implies 2x+8=5x-3 \implies 11=3x \implies x=\dfrac{11}3$.

**A6.** $\dfrac{ar^5}{ar^2}=\dfrac{486}{18} \implies r^3=27 \implies r=3$. Then $ar^2=18 \implies a(9)=18 \implies a=2$.

**A7.** $S_\infty=\dfrac{a}{1-r}=16$ with $a=12$: $\dfrac{12}{1-r}=16 \implies 1-r=\dfrac{12}{16}=\dfrac34 \implies r=\dfrac14$. *(Check: $-1<\frac14<1$ ✓.)* 4th term $=ar^3=12\left(\dfrac14\right)^3=12\times\dfrac1{64}=\dfrac{12}{64}=\dfrac3{16}$.

**A8.** GP condition on $3,\ 3+d,\ 3+2d$: $(3+d)^2=3(3+2d) \implies 9+6d+d^2=9+6d \implies d^2=0 \implies d=0$. **There is no non-zero solution.** The only value that works is $d=0$, which makes all three terms equal to $3$. *(This answer is different from Example 9 on purpose. Sometimes "find the possible values" has no useful answer, and noticing that is the point of the question.)*

**A9.** Coefficient of $x$: $\dbinom n1=n$. Coefficient of $x^2$: $\dbinom n2=\dfrac{n(n-1)}2$. Ratio $1:3$ means $\dbinom n2=3\dbinom n1$: $\dfrac{n(n-1)}2=3n \implies n(n-1)=6n \implies n-1=6$ (dividing both sides by $n$, valid since $n\neq0$) $\implies n=7$.

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Two questions carry exact Cambridge past-paper citations. R10(b) and R19 are the standout additions here.

*How to read this section:* the questions are numbered R1, R2, and so on ("R" stands for review). A label such as *Paper 11 Q5, November 2011* tells you the real Cambridge exam the question first appeared in. Try each question first, then check the full solution below.

**R4.** Find the term independent of $x$ in the expansion of $\left(3x-\dfrac2{5x}\right)^6$.

**R5.** In the expansion of $(2+ax)^7$, where $a$ is a constant, the coefficient of $x$ is $-2240$. Find the coefficient of $x^2$.

**R6.** Find the coefficient of $x^5$ in the expansion of $\left(x^3+\dfrac2{x^2}\right)^5$.

**R10.** (a) Find the first three terms, in ascending powers of $x$, in the expansion of: (i) $(1+2x)^5$; (ii) $(3-x)^5$. (b) Find the coefficient of $x^2$ in the expansion of $[(1+2x)(3-x)]^5$.

**R11.** The first term of an arithmetic progression is $1.75$ and the second term is $1.5$. The sum of the first $n$ terms is $-n$. Find the value of $n$.

**R12.** The second term of a geometric progression is $-1458$ and the fifth term is $432$. Find the common ratio. *(Only the part shown here is included.)*

**R13.** An arithmetic progression has first term $a$ and common difference $d$. The sum of the first $100$ terms is $25$ times the sum of the first $20$ terms. (a) Find $d$ in terms of $a$. (b) Write down an expression, in terms of $a$, for the $50$th term.

**R14.** The tenth term of an arithmetic progression is $17$ and the sum of the first five terms is $190$. (a) Find the first term of the progression and the common difference. (b) Given that the $n$th term of the progression is $-19$, find the value of $n$.

**R15.** (a) The fifth term of an arithmetic progression is $18$ and the sum of the first eight terms is $186$. Find the first term and the common difference. (b) The first term of a geometric progression is $32$ and the fourth term is $\dfrac12$. Find the sum to infinity of the progression.

**R16.** (a) The seventh term of an arithmetic progression is $19$ and the sum of the first twelve terms is $224$. Find the fourth term. (b) A geometric progression has first term $3$ and common ratio $r$. A second geometric progression has first term $2$ and common ratio $\dfrac15r$. The two progressions have the same sum to infinity, $S$. Find the value of $r$ and the value of $S$.

**R19. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, June 2012.*** (a) The first two terms of an arithmetic progression are $1$ and $\cos^2x$ respectively. Show that the sum of the first ten terms can be expressed in the form $a-b\sin^2x$, where $a$ and $b$ are constants to be found. (b) The first two terms of a geometric progression are $1$ and $\dfrac13\tan^2\theta$ respectively, where $0<\theta<\dfrac12\pi$. (i) Find the set of values of $\theta$ for which the progression is convergent. (ii) Find the exact value of the sum to infinity when $\theta=\dfrac16\pi$.

**R20. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2015.*** The first term of a progression is $4x$ and the second term is $x^2$. (a) For the case where the progression is arithmetic with a common difference of $12$, find the possible values of $x$ and the corresponding values of the third term. (b) For the case where the progression is geometric with a sum to infinity of $8$, find the third term.

*(The review set's questions 1–3, 7–9 and 17–18 are not included, which is why the numbering has gaps.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R4.** General term: $\dbinom6r(3x)^{6-r}\left(-\dfrac{2}{5x}\right)^r=\dbinom6r3^{6-r}\left(-\dfrac25\right)^rx^{6-2r}$. Independent of $x$ needs $6-2r=0\implies r=3$: $\dbinom63(3)^3\left(-\dfrac25\right)^3=20\times27\times\left(-\dfrac8{125}\right)=-\dfrac{4320}{125}=-\dfrac{864}{25}$.

**Solution R5.** Term in $x$ ($r=1$): $\dbinom71(2)^6(ax)=7\times64\times a\,x=448a\,x$. So $448a=-2240\implies a=-5$. Term in $x^2$ ($r=2$): $\dbinom72(2)^5a^2x^2=21\times32\times25\,x^2=16800x^2$. Coefficient $=16800$.

**Solution R6.** General term: $\dbinom5r(x^3)^{5-r}\left(\dfrac2{x^2}\right)^r=\dbinom5r2^rx^{15-3r-2r}=\dbinom5r2^rx^{15-5r}$. Need $15-5r=5\implies r=2$: $\dbinom52(2)^2=10\times4=40$.

**Solution R10.** (a)(i) $(1+2x)^5=1+\dbinom51(2x)+\dbinom52(2x)^2+\cdots=1+10x+40x^2+\cdots$
(ii) $(3-x)^5=3^5+\dbinom51(3)^4(-x)+\dbinom52(3)^3(-x)^2+\cdots=243-405x+270x^2+\cdots$
(b) As in Example 10: coefficient of $x^2$ $=(1)(270)+(10)(-405)+(40)(243)=270-4050+9720=5940$.

**Solution R11.** $d=1.5-1.75=-0.25$. $S_n=\dfrac n2[2(1.75)+(n-1)(-0.25)]=-n$. Dividing by $n$ (nonzero): $\dfrac12[3.5-0.25(n-1)]=-1\implies3.5-0.25(n-1)=-2\implies0.25(n-1)=5.5\implies n-1=22\implies n=23$. *(Check: $S_{23}=\frac{23}2[3.5+22(-0.25)]=\frac{23}2(-2)=-23=-n$ ✓.)*

**Solution R12.** $\dfrac{ar^4}{ar}=r^3=\dfrac{432}{-1458}=-\dfrac8{27}\implies r=-\dfrac23$.

**Solution R13.** (a) $S_{100}=50(2a+99d)$; $S_{20}=10(2a+19d)$. $50(2a+99d)=25\times10(2a+19d)=250(2a+19d)\implies2(2a+99d)=10(2a+19d)$ (dividing by $25$) $\implies4a+198d=20a+190d\implies8d=16a\implies d=2a$.
(b) $50\text{th term}=a+49d=a+49(2a)=99a$.

**Solution R14.** (a) $a+9d=17$; $S_5=\dfrac52(2a+4d)=5(a+2d)=190\implies a+2d=38$. Subtracting: $7d=-21\implies d=-3$; $a=38-2(-3)=44$.
(b) $44+(n-1)(-3)=-19\implies-3(n-1)=-63\implies n-1=21\implies n=22$.

**Solution R15.** (a) $a+4d=18$; $S_8=4(2a+7d)=186\implies2a+7d=46.5$. Substituting $a=18-4d$: $36-8d+7d=46.5\implies-d=10.5\implies d=-10.5$; $a=18-4(-10.5)=60$.
(b) $ar^3=32r^3=\dfrac12\implies r^3=\dfrac1{64}\implies r=\dfrac14$. $S_\infty=\dfrac{32}{1-\frac14}=\dfrac{32}{3/4}=\dfrac{128}3$.

**Solution R16.** (a) $a+6d=19$; $S_{12}=6(2a+11d)=224\implies2a+11d=\dfrac{112}3$. Substituting $a=19-6d$: $38-12d+11d=\dfrac{112}3\implies38-d=\dfrac{112}3\implies d=38-\dfrac{112}3=\dfrac23$; $a=19-6\left(\dfrac23\right)=15$. $4\text{th term}=a+3d=15+2=17$.
(b) $\dfrac{3}{1-r}=\dfrac{2}{1-\frac r5}$. Cross-multiplying: $3\left(1-\dfrac r5\right)=2(1-r)\implies15-3r=10-10r$ (multiplying by $5$) $\implies7r=-5\implies r=-\dfrac57$. $S=\dfrac3{1-(-5/7)}=\dfrac3{12/7}=\dfrac74$. *(Check with the second progression: $\dfrac2{1-(-1/7)}=\dfrac2{8/7}=\dfrac74$ ✓.)*

**Solution R19.** (a) $a=1$, $d=\cos^2x-1=-\sin^2x$ (using $\sin^2x+\cos^2x\equiv1$ — direct reuse of [Trigonometry](05-Trigonometry.md) Step 7). $S_{10}=\dfrac{10}2[2(1)+9(-\sin^2x)]=5(2-9\sin^2x)=10-45\sin^2x$: $a=10,\ b=45$.
(b)(i) $r=\dfrac13\tan^2\theta\geq0$ always, so convergence ($-1<r<1$) reduces to $r<1$: $\dfrac13\tan^2\theta<1\implies\tan^2\theta<3\implies\tan\theta<\sqrt3$ (since $\tan\theta>0$ on this interval) $\implies\theta<\dfrac\pi3$. So $0<\theta<\dfrac\pi3$.
(ii) At $\theta=\dfrac\pi6$: $\tan\dfrac\pi6=\dfrac1{\sqrt3}$, so $\tan^2\theta=\dfrac13$, giving $r=\dfrac13\times\dfrac13=\dfrac19$. $S_\infty=\dfrac1{1-\frac19}=\dfrac1{8/9}=\dfrac98$.

**Solution R20.** (a) $d=x^2-4x=12\implies x^2-4x-12=0\implies(x-6)(x+2)=0\implies x=6$ or $x=-2$. Third term $=x^2+12$: for $x=6$, third term $=36+12=48$; for $x=-2$, third term $=4+12=16$.
(b) $r=\dfrac{x^2}{4x}=\dfrac x4$. $S_\infty=\dfrac{4x}{1-x/4}=8\implies4x=8-2x\implies6x=8\implies x=\dfrac43$. Then $r=\dfrac13$ (valid, $|r|<1$), and third term $=x^2\cdot r=\left(\dfrac43\right)^2\times\dfrac13=\dfrac{16}9\times\dfrac13=\dfrac{16}{27}$.

</details>

---

## Spaced recall

Revisit this topic after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q3, Q7, Q8, Q9, R10(b), R19**.

They cover:

- finding an unknown binomial coefficient
- working backwards from $S_\infty$
- mixed AP/GP problems, including when no non-zero solution exists
- a ratio of binomial coefficients
- multiplying two expansions
- an AP/GP question disguised with trig identities

These question types are likely to reappear inside later topics, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Series and binomial expansion (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/series-and-binomial-expansion) — diagram-led summary of the same twelve sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for binomial and AP/GP questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory and the original practice set are based on the syllabus's own notation and formulas, and the official Cambridge syllabus. In the verified set, R19 and R20 have exact Cambridge codes (Paper 11: June 2012 Q7, November 2015 Q8). R4–R6 and R10–R16 come from the same end-of-chapter review set, which gave no codes for them.
