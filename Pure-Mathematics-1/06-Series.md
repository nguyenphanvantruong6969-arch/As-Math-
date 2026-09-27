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

**Note the letter $r$ means two unrelated things in this table** — in the binomial rows it's the term-index you're choosing ($\dbinom nr$), while in the GP rows it's the common ratio. Same symbol, no other connection — don't let a quick scan blur the two.

---

## Why this matters

"Series" bundles two genuinely different skills under one syllabus heading: expanding $(a+b)^n$ (a counting/algebra skill), and working with number patterns that grow by constant addition (arithmetic) or constant multiplication (geometric). They don't depend on each other, but exam papers often test them together in the same question, and both reuse skills you already have — binomial coefficients are pure combinatorics-flavoured algebra, while AP/GP conditions ($2b=a+c$, $b^2=ac$) turn into ordinary simultaneous equations, sometimes quadratics, solved exactly like [Quadratics](01-Quadratics.md).

**Connections to other topics:**
- **Quadratics** — the AP/GP conditions frequently produce a quadratic to solve (see Example 9), and binomial coefficient equations sometimes do too.
- **Differentiation & Integration (later)** — those topics don't revisit the binomial expansion directly, but the same "expand a bracket into separate power-of-$x$ terms" instinct you build here is exactly what you'll need before differentiating or integrating any product, such as $x(20-2x)^2$.

---

## Concept breakdown — smallest step first

### Step 1 — Binomial coefficients: what $\dbinom nr$ means and how to find it

$\dbinom nr$ (also written ${}^nC_r$, said "$n$ choose $r$") counts the number of ways to choose $r$ items from $n$, ignoring order. Formula:
$$\binom nr=\frac{n!}{r!(n-r)!}$$
where $n!=n\times(n-1)\times(n-2)\times\cdots\times2\times1$ (and $0!=1$ by definition).

**Two equivalent ways to compute it:**
- **Pascal's triangle** — each row starts and ends in $1$; every other entry is the sum of the two entries above it. Row $n$ (starting the count at row $0$) gives $\dbinom n0,\dbinom n1,\dots,\dbinom nn$ in order. Fast for small $n$, drawn from scratch.
- **The formula directly**, or its shortcut form $\dbinom nr=\dfrac{n\times(n-1)\times\cdots\times(n-r+1)}{r!}$ ($r$ factors on top, counting down from $n$) — faster for larger $n$ or when only one or two coefficients are needed, not the whole row.

### Step 2 — The binomial expansion of $(1+x)^n$

$$(1+x)^n=\binom n0+\binom n1x+\binom n2x^2+\cdots+\binom nnx^n$$
The $(r+1)$th term (careful: term number is $r+1$, not $r$, since the first term corresponds to $r=0$) is $\dbinom nrx^r$.

### Step 3 — The general expansion of $(a+b)^n$

$$(a+b)^n=\binom n0a^n+\binom n1a^{n-1}b+\binom n2a^{n-2}b^2+\cdots+\binom nnb^n$$
The $(r+1)$th term is $\dbinom nra^{n-r}b^r$ — notice the powers of $a$ **count down** from $n$ while the powers of $b$ **count up** from $0$, always summing to $n$. This is the version you actually need for most exam questions, since $(1+x)^n$ is really just the special case $a=1,b=x$.

**To find one specific term** (e.g. "the term in $x^3$"), don't expand everything — substitute the required value of $r$ directly into $\dbinom nra^{n-r}b^r$.

**Finding a coefficient in a *product* of two expansions:** if asked for the coefficient of $x^k$ in $(1+ax)^m(1+bx)^n$ (or similar), expand each factor only as far as $x^k$, then multiply the two partial expansions and collect every pair of terms whose powers of $x$ **add up to** $k$ — the higher-degree terms from each factor never contribute to $x^k$ or below, so there's no need to find them. See Example 10.

### Step 4 — Arithmetic progressions (AP): constant *difference*

A sequence where each term is the previous term **plus a constant** $d$ (the common difference): $a,\ a+d,\ a+2d,\ a+3d,\dots$
$$k\text{th term}=a+(k-1)d \qquad\qquad S_n=\frac n2(a+l)=\frac n2[2a+(n-1)d]$$
where $l=a+(n-1)d$ is the last (i.e. $n$th) term. The sum formula is really just "average of first and last term, times how many terms there are."

### Step 5 — Recognising an AP; the three-term test

Three numbers $a,b,c$ (in that order) are in AP exactly when $2b=a+c$ — the middle term is the **average** of its neighbours. This lets you set up an equation directly from three given expressions without ever writing "$d=\dots$" first.

### Step 6 — Geometric progressions (GP): constant *ratio*

A sequence where each term is the previous term **times a constant** $r$ (the common ratio): $a,\ ar,\ ar^2,\ ar^3,\dots$
$$k\text{th term}=ar^{k-1} \qquad\qquad S_n=\frac{a(1-r^n)}{1-r}=\frac{a(r^n-1)}{r-1}$$
(Use whichever form of $S_n$ avoids a negative denominator for the given $r$ — both are algebraically identical.)

### Step 7 — Recognising a GP; the three-term test

Three numbers $a,b,c$ are in GP exactly when $b^2=ac$ — the middle term is the **geometric mean** of its neighbours. Just like Step 5, this gives you a direct equation from three given terms.

### Step 8 — Sum to infinity of a convergent GP

As $n\to\infty$, $r^n\to0$ **only if** $-1<r<1$ (outside this range $r^n$ blows up in size, stays fixed at $1$ when $r=1$, or oscillates without settling when $r\leq-1$ — none of which is $0$) — this is the **convergence condition**. When it holds:
$$S_\infty=\frac{a}{1-r}$$
**Always check $-1<r<1$ before using this formula** — if $|r|\geq1$, the series has no sum to infinity at all, and stating one is a conceptual error, not just an arithmetic slip.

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
- **For three given terms, jump straight to $2b=a+c$ or $b^2=ac$** — there's no need to introduce $d$ or $r$ explicitly if you're only given three specific expressions and asked to find an unknown.
- **Always sanity-check $S_\infty$ with the convergence condition first.** If a question gives $r=1.5$ or $r=-2$ and still asks for a "sum to infinity," something in your working (or reading of the question) has gone wrong — re-check before computing.
- **When finding one binomial term, substitute $r$ directly** — don't write out the whole expansion and then pick out the term you need; it wastes time and invites arithmetic slips.
- **"Possible values" in an AP/GP or binomial-coefficient question is a strong hint you're heading for a quadratic** (from squaring in the GP condition, or from $a^2$-type coefficient equations) — but don't assume the quadratic's two roots both survive: Example 9 rejects one as trivial, and Q8 rejects both, so always check each root against the question's conditions before reporting it.
- **Double-check which sum formula variant avoids a negative or awkward denominator.** $S_n=\dfrac{a(1-r^n)}{1-r}$ and $\dfrac{a(r^n-1)}{r-1}$ are identical — pick whichever keeps your numbers positive.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Confusing the term number with $r$.** The $(r+1)$th term uses $\dbinom nr$, not $\dbinom n{(r+1)}$ — an easy off-by-one slip when asked for, say, "the 4th term" (that's $r=3$).
- **Using $S_\infty=\dfrac{a}{1-r}$ without checking $-1<r<1$** — the formula gives a numerical answer even when it's mathematically meaningless for a divergent series.
- **Sign errors in the AP/GP three-term conditions**, especially $2b=a+c$ written or rearranged incorrectly.
- **Only reporting one root when a quadratic from an AP/GP or binomial condition has two genuinely valid values** (as in Examples 3 and 7) — and the reverse mistake, keeping a root that should be rejected as trivial or invalid (Example 9 rejects $d=0$; Q8 rejects both roots outright).
- **Factorial/coefficient arithmetic slips** — miscomputing $n!$ or $\dbinom nr$ by hand under time pressure; a quick Pascal's-triangle cross-check catches most of these for small $n$.
- **Mixing up $a^{n-r}b^r$ the wrong way round** in $(a+b)^n$ — the power of $a$ decreases as $r$ increases, not the reverse.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Watch the signs in the second and third terms.** Candidates who knew the binomial expansion were generally accurate, but sign errors in the second and third terms were common, especially with $(a-bx)^n$. Put $(-bx)$ in brackets when you raise it to a power.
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

**A8.** GP condition on $3,\ 3+d,\ 3+2d$: $(3+d)^2=3(3+2d) \implies 9+6d+d^2=9+6d \implies d^2=0 \implies d=0$. **There is no non-zero solution** — the only value satisfying the GP condition is the trivial $d=0$ (all three terms equal $3$). *(This is a deliberately different outcome from Example 9 — a good reminder that "find the possible values" sometimes has no non-trivial answer, and recognising that is itself the point of the question.)*

**A9.** Coefficient of $x$: $\dbinom n1=n$. Coefficient of $x^2$: $\dbinom n2=\dfrac{n(n-1)}2$. Ratio $1:3$ means $\dbinom n2=3\dbinom n1$: $\dfrac{n(n-1)}2=3n \implies n(n-1)=6n \implies n-1=6$ (dividing both sides by $n$, valid since $n\neq0$) $\implies n=7$.

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Two questions carry exact Cambridge past-paper citations. R10(b) and R19 are the standout additions here.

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

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q7, Q8, Q9, and R10(b)/R19 cold (solving for an unknown binomial coefficient, working backwards from $S_\infty$, the mixed-progression technique including recognising a "no non-zero solution" outcome, a binomial-coefficient ratio question, the product-of-two-expansions technique, and an AP/GP question dressed in trig identities) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for binomial and AP/GP questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory and the original practice set are built on the syllabus's own stated notation and formulae and the official Cambridge syllabus. In the verified set, R19 and R20 carry exact Cambridge citations (Paper 11: June 2012 Q7, November 2015 Q8); R4–R6 and R10–R16 come from the same end-of-chapter review set, which did not print a citation for them.
