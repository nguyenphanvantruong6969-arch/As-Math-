# 1.3 Coordinate Geometry

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.3 Coordinate geometry

## Syllabus objectives

By the end of this topic you should be able to:

- find the equation of a **straight line** given sufficient information (e.g. two points, or one point and the gradient);
- interpret and use any of the forms $y=mx+c$, $y-y_1=m(x-x_1)$, $ax+by+c=0$, including distances, gradients, midpoints, points of intersection, and the relationship between the gradients of **parallel** and **perpendicular** lines;
- understand that $(x-a)^2+(y-b)^2=r^2$ represents the **circle** with centre $(a,b)$ and radius $r$, including the expanded form $x^2+y^2+2gx+2fy+c=0$;
- use algebraic methods to solve problems involving lines and circles, including elementary geometrical properties of circles (tangent perpendicular to radius, angle in a semicircle, symmetry) — **implicit differentiation is not included**;
- understand the relationship between a graph and its associated algebraic equation, and use the relationship between points of intersection of graphs and solutions of equations (e.g. finding the set of values of $k$ for which a line intersects, touches, or does not meet a curve).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.3.)*

### Syllabus checklist → where it's covered in this file

| Textbook chapter section | Covered in |
|---|---|
| 3.1 Length of a line segment and midpoint | Steps 1–2 |
| 3.2 Parallel and perpendicular lines | Steps 3–4 |
| 3.3 Equations of straight lines | Step 5 |
| 3.4 The equation of a circle | Step 6 |
| 3.5 Problems involving intersections of lines and circles | Steps 7–9 |

---

## Quick-reference box

*(Rows 1–8 are the textbook's own "Checklist of learning and understanding," reproduced exactly — this is the fastest possible pre-exam scan.)*

| Task | Formula / rule |
|---|---|
| Midpoint $M$ of $P(x_1,y_1)$, $Q(x_2,y_2)$ | $\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)$ |
| Gradient of $PQ$ | $\dfrac{y_2-y_1}{x_2-x_1}$ |
| Length of $PQ$ | $\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$ |
| Parallel lines | $m_1=m_2$ |
| Perpendicular lines | $m_1\times m_2=-1$ |
| Equation of a straight line | $y-y_1=m(x-x_1)$, where $m$ is the gradient and $(x_1,y_1)$ is a point on the line |
| Circle, centre-radius form | $(x-a)^2+(y-b)^2=r^2$, centre $(a,b)$, radius $r$ |
| Circle, expanded form | $x^2+y^2+2gx+2fy+c=0$, centre $(-g,-f)$, radius $\sqrt{g^2+f^2-c}$ |
| Tangent to a circle at a known point | perpendicular to the radius at that point |
| Angle in a semicircle | any angle subtended by a diameter, from a point on the circle, is $90°$ |
| Line meets a curve | substitute, form one equation, solve — same discriminant logic as [Quadratics](01-Quadratics.md) |

---

## Why this matters

Coordinate geometry is where algebra and pictures become the same thing: every line and circle *is* an equation, and every equation *is* a picture. This topic also directly **reuses your entire Quadratics toolkit** — solving a line-meets-circle problem is nothing more than substituting to form a quadratic and reading its discriminant, exactly as in [`01-Quadratics.md`](01-Quadratics.md) Step 4/Step 9, and finding a chord's midpoint reuses the sum-of-roots shortcut from that file's Example 8. If Quadratics felt solid, most of this topic is that same machinery pointed at a new picture.

**Connections to other topics:**
- **Quadratics** — line-circle and line-curve intersection is a direct application of the discriminant ($\Delta>0$ two points, $\Delta=0$ tangent, $\Delta<0$ no intersection) and the sum-of-roots midpoint trick.
- **Circular measure & trigonometry** — the circle equation and its centre/radius return there in a different guise (parametrising a circle with $\cos\theta,\sin\theta$).
- **Vectors (A2)** — gradients, midpoints, and perpendicularity here are the 2D warm-up for vector geometry later.

---

## Concept breakdown — smallest step first

### Step 1 — Length of a line segment (distance formula)

For $P(x_1,y_1)$ and $Q(x_2,y_2)$, the segment $PQ$ is the hypotenuse of a right-angled triangle with legs $(x_2-x_1)$ and $(y_2-y_1)$ — so by Pythagoras:
$$PQ=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$

### Step 2 — Midpoint of a line segment

The midpoint is simply the **average** of the two $x$-coordinates and the average of the two $y$-coordinates:
$$M=\left(\frac{x_1+x_2}{2},\ \frac{y_1+y_2}{2}\right)$$

### Step 3 — Gradient of a line segment

$$m=\frac{y_2-y_1}{x_2-x_1}$$
Be consistent with the order of subtraction — $y_2-y_1$ over $x_2-x_1$, not $y_1-y_2$ over $x_2-x_1$ (mixing the order is a very easy sign slip to make).

### Step 4 — Parallel and perpendicular lines

- **Parallel:** $m_1=m_2$ — same steepness, never meet **unless the two equations describe the same line (coincident lines)**, in which case they meet everywhere.
- **Perpendicular:** $m_1\times m_2=-1$ — equivalently, $m_2=-\dfrac{1}{m_1}$: to get a perpendicular gradient, **flip the fraction and change the sign**.

### Step 5 — Equations of a straight line

Three interchangeable forms:

| Form | When it's most convenient |
|---|---|
| $y=mx+c$ | reading off the gradient $m$ and $y$-intercept $c$ directly |
| $y-y_1=m(x-x_1)$ | you have a gradient $m$ and **any** point $(x_1,y_1)$ on the line — this is how you *build* an equation |
| $ax+by+c=0$ | the "tidy," exam-answer form with integer coefficients — convert to this last |

**Method to find a line's equation:**
1. Find the gradient $m$ (given directly, or computed from two points via Step 3, or from a parallel/perpendicular condition via Step 4).
2. Pick any known point $(x_1,y_1)$ on the line and substitute into $y-y_1=m(x-x_1)$.
3. Rearrange into whichever form the question asks for.

### Step 6 — The equation of a circle

**Centre-radius form:** $(x-a)^2+(y-b)^2=r^2$ — literally "distance from $(x,y)$ to the centre $(a,b)$ equals $r$," Step 1's distance formula squared.

**Expanded form:** $x^2+y^2+2gx+2fy+c=0$. To get back to centre-radius form, complete the square **twice** — once for the $x$-terms, once for the $y$-terms (exactly the [Quadratics](01-Quadratics.md) Step 2 method, just done twice in one line):
$$x^2+2gx+y^2+2fy+c=0 \implies (x+g)^2-g^2+(y+f)^2-f^2+c=0 \implies (x+g)^2+(y+f)^2=g^2+f^2-c$$
So centre $=(-g,-f)$ (note the **negative** sign — easy to miss, and the exact mistake named in Common mistakes below) and radius $=\sqrt{g^2+f^2-c}$.

### Step 7 — Elementary circle geometry facts (your tools for Step 8–9)

- **Tangent ⊥ radius:** the tangent to a circle at any point is always perpendicular to the radius drawn to that point.
- **Angle in a semicircle $=90°$:** if $AB$ is a diameter of a circle, then for **any** other point $C$ on the circle, $\angle ACB=90°$ (and the converse: if $\angle ACB=90°$, then $AB$ must be a diameter of the circle through $A,B,C$).
- **Symmetry:** the perpendicular bisector of **any** chord of a circle always passes through the centre (the centre is equidistant from every point on the circle, so it must lie on the set of points equidistant from the chord's two endpoints — exactly the definition of that chord's perpendicular bisector).

### Step 8 — Finding a circle's equation from geometric information

- **Given the centre and radius directly:** just write $(x-a)^2+(y-b)^2=r^2$.
- **Given the endpoints of a diameter, $P$ and $Q$:** centre $=$ midpoint of $PQ$ (Step 2), radius $=$ half of $|PQ|$ (Step 1). *Alternative, using the semicircle property directly:* since any point $(x,y)$ on the circle sees the diameter at a right angle, the vectors from $(x,y)$ to $P$ and to $Q$ are perpendicular, giving the equation directly as $(x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0$ — this expands to exactly the same circle as the standard method (see Example 6), and is often faster.
- **Given three points on the circumference:** the centre is equidistant from all three, so it lies on the perpendicular bisector of *any* chord joining two of them. Find the perpendicular bisectors of two different chords (Steps 2–5) and solve them simultaneously — their intersection is the centre. Then find the radius as the distance from the centre to any one of the three points.

### Step 9 — Line meets circle (or any curve) — direct reuse of the Quadratics discriminant method

1. Substitute the line's equation into the circle's (or curve's) equation.
2. Rearrange into a single quadratic equation (usually in $x$, occasionally cleaner in $y$).
3. Compute the discriminant $\Delta$: $\Delta>0$ → two intersection points; $\Delta=0$ → the line is a **tangent**; $\Delta<0$ → the line **does not meet** the circle/curve.
4. For a **chord's midpoint**, don't solve the quadratic — use the sum-of-roots shortcut from [Quadratics Example 8](01-Quadratics.md): sum of roots $=x_1+x_2=-\dfrac{B}{A}$, so the midpoint's $x$-coordinate is **half** that, $x_{mid}=-\dfrac{B}{2A}$ (don't skip the halving step) — then substitute into the (linear) line equation to get the midpoint's $y$-coordinate directly.

**Two different tangent techniques — don't mix them up:**
- **Tangent at a known point on the circle:** use Step 7's perpendicular-to-radius fact directly — fast, no discriminant needed.
- **Tangent from a point *not* on the circle** (so you don't know where it touches): you *must* use the discriminant $=0$ method from Step 9.3, since the perpendicular-radius trick has nothing to anchor to yet.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Coordinate geometry problem] --> B{What's given, and what's asked?}
    B -->|"Two points, want distance/midpoint/gradient"| C[Apply the Step 1-3 formulas directly]
    B -->|"Want the equation of a line"| D["Find the gradient (given, or from 2 points, or from parallel/perpendicular condition), then y-y1=m(x-x1)"]
    B -->|"Want the equation of a circle"| E[See Diagram B]
    B -->|"Want to know if/where a line meets a circle or curve"| F[See Diagram C]
```

**B — Finding the equation of a circle**

```mermaid
flowchart TD
    A[Need a circle's equation] --> B{What information do you have?}
    B -->|"Centre and radius directly"| C["Write (x-a)² + (y-b)² = r²"]
    B -->|"Endpoints of a diameter"| D["Centre = midpoint of the two points; radius = half the distance between them"]
    B -->|"Three points on the circumference"| E["Find perpendicular bisectors of two chords (Steps 2-5), solve simultaneously for the centre, then radius = distance to any one point"]
    B -->|"Expanded form x² + y² + 2gx + 2fy + c = 0"| F["Complete the square twice: centre = (-g,-f), radius = √(g²+f²-c)"]
```

**C — Line meets circle or curve (identical to the Quadratics discriminant workflow)**

```mermaid
flowchart TD
    A["Line equation and circle/curve equation"] --> B[Substitute the line into the circle/curve equation]
    B --> C["Rearrange into standard quadratic form: Ax² + Bx + C = 0"]
    C --> D["Compute the discriminant: Δ = B² - 4AC"]
    D --> E{Sign of Δ}
    E -->|"Δ > 0"| F[Two intersection points]
    E -->|"Δ = 0"| G["Line is a tangent - exactly one point"]
    E -->|"Δ < 0"| H[Line does not meet the circle/curve]
    F --> I["Need the midpoint of the chord? x_mid = (sum of roots)/2 = -B/(2A) - don't solve for the individual points, and don't forget to halve the sum"]
```

---

## Worked examples

### Example 1 — Distance, midpoint, gradient

*Points $A(-1,4)$ and $B(5,-2)$. Find the distance $AB$, the midpoint of $AB$, and the gradient of $AB$.*

Distance: $\sqrt{(5-(-1))^2+(-2-4)^2}=\sqrt{36+36}=\sqrt{72}=6\sqrt2$.
Midpoint: $\left(\dfrac{-1+5}{2},\dfrac{4-2}{2}\right)=(2,1)$.
Gradient: $\dfrac{-2-4}{5-(-1)}=\dfrac{-6}{6}=-1$.

### Example 2 — Equation of a line, and its perpendicular bisector

*Find the equation of the line through $P(1,5)$ and $Q(7,1)$, and the equation of its perpendicular bisector.*

Line $PQ$: gradient $=\dfrac{1-5}{7-1}=\dfrac{-4}{6}=-\dfrac23$. Using $P$: $y-5=-\dfrac23(x-1) \implies 3y-15=-2x+2 \implies 2x+3y-17=0$.

Perpendicular bisector: midpoint of $PQ$ is $(4,3)$; perpendicular gradient $=\dfrac32$ (flip and negate $-\dfrac23$). Using the midpoint: $y-3=\dfrac32(x-4) \implies 2y-6=3x-12 \implies 3x-2y-6=0$.

*(This exact construction — perpendicular bisector of a chord — is the building block for Example 7's "circle through three points.")*

### Example 3 — Expanded circle equation → centre-radius form

*Find the centre and radius of the circle $x^2+y^2-8x+2y+8=0$.*

Complete the square twice: $(x-4)^2-16+(y+1)^2-1+8=0 \implies (x-4)^2+(y+1)^2=9$.

Centre $(4,-1)$, radius $3$. *(Read directly from the expanded form as a shortcut check: centre $=(-g,-f)=(4,-1)$ ✓, radius $=\sqrt{g^2+f^2-c}=\sqrt{16+1-8}=\sqrt9=3$ ✓.)*

### Example 4 — Circle from diameter endpoints, two methods

*Find the equation of the circle with diameter endpoints $(1,2)$ and $(7,10)$.*

**Standard method:** centre $=$ midpoint $=(4,6)$. Diameter $=\sqrt{6^2+8^2}=\sqrt{100}=10$, so radius $=5$. Equation: $(x-4)^2+(y-6)^2=25$.

**Semicircle-property method:** $(x-1)(x-7)+(y-2)(y-10)=0$. Expanding: $x^2-8x+7+y^2-12y+20=0 \implies x^2+y^2-8x-12y+27=0$. Checking this matches the standard answer: $(x-4)^2+(y-6)^2=25 \implies x^2-8x+16+y^2-12y+36=25 \implies x^2+y^2-8x-12y+27=0$ ✓ — identical.

### Example 5 — Circle through three points

*Find the centre and radius of the circle through $A(-1,0)$, $B(3,4)$, $C(3,-4)$.*

Perpendicular bisector of $BC$: since $B$ and $C$ share $x=3$, $BC$ is vertical, so its perpendicular bisector is the horizontal line through their midpoint $(3,0)$: the line $y=0$.

Perpendicular bisector of $AB$: midpoint $(1,2)$; gradient of $AB=\dfrac{4-0}{3-(-1)}=1$, so perpendicular gradient $=-1$. Line: $y-2=-(x-1) \implies y=-x+3$.

Solve simultaneously: $y=0$ and $y=-x+3 \implies x=3$. Centre $=(3,0)$.

Radius $=$ distance from $(3,0)$ to $A(-1,0)$: $\sqrt{(3-(-1))^2+0^2}=4$. *(Check against $B$: $\sqrt{0^2+4^2}=4$ ✓; against $C$: $\sqrt{0^2+(-4)^2}=4$ ✓.)*

### Example 6 — Line meets circle (surd coordinates, exact chord length)

*The line $y=2x+5$ intersects the circle $x^2+y^2=30$ at points $A$ and $B$. Find the coordinates of $A$ and $B$ in surd form, and the exact length of $AB$.*

Substitute: $x^2+(2x+5)^2=30 \implies x^2+4x^2+20x+25=30 \implies 5x^2+20x-5=0 \implies x^2+4x-1=0$.

Formula: $x=\dfrac{-4\pm\sqrt{16+4}}{2}=\dfrac{-4\pm\sqrt{20}}{2}=-2\pm\sqrt5$.

$y=2x+5$: for $x=-2+\sqrt5$, $y=2(-2+\sqrt5)+5=1+2\sqrt5$; for $x=-2-\sqrt5$, $y=1-2\sqrt5$.

$$A=(-2+\sqrt5,\ 1+2\sqrt5), \qquad B=(-2-\sqrt5,\ 1-2\sqrt5)$$

Chord length: $\Delta x=2\sqrt5$, $\Delta y=4\sqrt5$. $AB=\sqrt{(2\sqrt5)^2+(4\sqrt5)^2}=\sqrt{20+80}=\sqrt{100}=10$.

*(Style note: this mirrors the real recurring 9709 question type of "line meets circle, coordinates in surd form, exact chord length" — confirmed via multiple independent sources referencing session 9709/13/O/N/21, though without an exact question number.)*

**Faster alternative, skipping the individual points entirely:** for a quadratic $Ax^2+Bx+C=0$ with roots $x_1,x_2$, squaring the difference of the sum-of-roots and product-of-roots identities gives $(x_2-x_1)^2=(x_1+x_2)^2-4x_1x_2=\left(\frac{B}{A}\right)^2-\frac{4C}{A}=\frac{B^2-4AC}{A^2}=\frac{\Delta}{A^2}$. So $|x_2-x_1|=\dfrac{\sqrt\Delta}{|A|}$ — the discriminant hands you the horizontal spread directly. Combined with the line's gradient $m$ (since $\Delta y = m\,\Delta x$ for any two points on the line), the **whole chord length** follows without ever finding $A$ or $B$ individually:
$$AB=\sqrt{(\Delta x)^2+(\Delta y)^2}=|\Delta x|\sqrt{1+m^2}=\frac{\sqrt\Delta}{|A|}\sqrt{1+m^2}$$
Checking against the example above: $A=1$, $\Delta=20$, $m=2 \implies AB=\sqrt{20}\cdot\sqrt5=\sqrt{100}=10$ ✓ — matches, and is faster whenever you're only asked for the length, not the coordinates. *(This only works when the line-into-curve substitution gives a quadratic directly in $x$ — see the Verified real exam-style questions section below for a case involving $\sqrt{x}$ where this shortcut needs an extra step.)*

### Example 7 — Tangent to a circle at a known point

*The circle $x^2+y^2-4x-2y-20=0$ passes through the point $(6,4)$. Find the equation of the tangent to the circle at $(6,4)$, and hence find the area of the triangle formed by this tangent and the two coordinate axes.*

Centre-radius form: $(x-2)^2+(y-1)^2=25$ — centre $(2,1)$, radius $5$. Check $(6,4)$ lies on it: $(6-2)^2+(4-1)^2=16+9=25$ ✓.

Gradient of radius to $(6,4)$: $\dfrac{4-1}{6-2}=\dfrac34$. Tangent gradient (perpendicular, Step 7): $-\dfrac43$.

Tangent line: $y-4=-\dfrac43(x-6) \implies 3y-12=-4x+24 \implies 4x+3y=36$.

$x$-intercept ($y=0$): $x=9$. $y$-intercept ($x=0$): $y=12$. Area of the right-angled triangle formed with the origin: $\dfrac12\times9\times12=54$.

*(Style note: mirrors a real recurring 9709 question type — tangent at a given point, then intercepts/area — confirmed via sources referencing session 9709/11/O/N/21.)*

### Example 8 — Tangent from a point *not* on the circle

*Find the two values of $m$ for which the line through $(13,0)$ with gradient $m$ is a tangent to the circle $x^2+y^2=25$.*

Here you don't know the point of contact, so Step 7's perpendicular-radius trick has nothing to anchor to — use the discriminant method instead.

Line: $y=m(x-13)$. Substitute: $x^2+m^2(x-13)^2=25 \implies (1+m^2)x^2-26m^2x+(169m^2-25)=0$.

Tangent $\implies \Delta=0$: $(26m^2)^2-4(1+m^2)(169m^2-25)=0$.

Expand: $676m^4-4\left[169m^4+144m^2-25\right]=0 \implies 676m^4-676m^4-576m^2+100=0 \implies 576m^2=100 \implies m^2=\dfrac{25}{144}$

$$m=\pm\frac{5}{12}$$

---

## Tips & tricks (exam speed)

- **Read the centre and radius straight off the expanded form** as a self-check: $x^2+y^2+2gx+2fy+c=0$ gives centre $(-g,-f)$, radius $\sqrt{g^2+f^2-c}$ instantly — still *show* the completing-the-square working for method marks, but use the shortcut to check your answer in seconds.
- **Perpendicular gradient = flip and negate**, always, in one motion — $\frac23 \to -\frac32$, $-4 \to \frac14$, $5 \to -\frac15$.
- **Diameter vs radius — say it out loud.** If you're given the two *endpoints of a diameter*, the distance between them is the **diameter**; halve it before calling it the radius.
- **Chord midpoint? Reuse sum-of-roots.** Don't solve the intersection quadratic for its individual roots if you only need the midpoint — see [Quadratics Example 8](01-Quadratics.md) and Example 6/Diagram C above.
- **Chord length? There's a shortcut for that too.** $|x_2-x_1|=\dfrac{\sqrt\Delta}{|A|}$ from the same intersection quadratic, then $AB=|x_2-x_1|\sqrt{1+m^2}$ using the line's gradient $m$ — see the addendum after Example 6. Skips finding the coordinates entirely when only the length is asked for.
- **A line can fail to meet ANY curve, not just circles and quadratics.** The discriminant method works for a curve with a $\sqrt{x}$, a fraction, anything — clear any fractions/roots first to get a polynomial, then apply the same $\Delta>0/=0/<0$ logic (see the Verified real exam-style questions section, R1).
- **Match the tangent method to what you're given.** Point *on* the circle → perpendicular-to-radius (fast). Point *not* on the circle, or point of contact unknown → discriminant $=0$ (Example 8) — trying to use the radius-perpendicular method when you don't yet know the contact point is a dead end.
- **For "circle through 3 points," pick the two chords that make the arithmetic easiest** — e.g. a pair of points sharing an $x$- or $y$-coordinate gives an instantly horizontal or vertical perpendicular bisector (see Example 5), saving real time.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Centre sign error.** Reading the centre of $x^2+y^2+2gx+2fy+c=0$ as $(g,f)$ instead of $(-g,-f)$ — the single most common error in this whole topic.
- **Diameter/radius confusion.** Using the distance between two given points as the radius when they are actually the endpoints of a diameter (so that distance is the diameter — halve it).
- **Tangent gradient errors.** Finding a line *parallel* to the radius instead of perpendicular to it, or only inverting (or only negating) the radius's gradient rather than doing both.
- **Assuming a given point is the centre** without justification — always derive the centre from the given information; never assume it.
- **Sign errors in the midpoint/distance/gradient formulae**, especially subtracting coordinates in an inconsistent order between the $x$- and $y$-parts.
- **Insufficient working shown**, especially on "show that" parts — Cambridge mark schemes award process marks for each algebraic step (substituting, expanding, completing the square), not just for a correct final answer.
- **Confusing $\Delta\geq0$ with $\Delta>0$** for "intersects" vs "intersects at two distinct points" — read the question wording as carefully here as in Quadratics.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Watch the signs in the completed-square circle equation.** Sign errors were common, particularly when the coefficient of $x$ or $y$ was negative. From $x^2+y^2-6x+10y+18=0$ the centre is $(3,-5)$: write the completed squares out in full rather than reading the centre off in your head.
- **Find the perpendicular bisector of the right segment.** Examiners cannot give credit for the perpendicular bisector of the wrong line. Before you start, write down which two points the segment joins.
- **Shortest distance from a circle to a line: have a plan.** Most candidates had no correct strategy. The reliable one is to find the perpendicular distance from the **centre** to the line (along the line through the centre perpendicular to it), then subtract the radius.
- **No marks for unsupported calculator answers.** Intersection points and roots must come with visible algebra.

**Sources:** [Examiner report, June 2024](https://www.cambridgeinternational.org/Images/567737-june-2024-examiner-report.pdf) · [ExamPilot: 9709 Coordinate Geometry](https://exampilot.io/cambridge/9709/pure-1/coordinate-geometry)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Line 1 passes through $(0,3)$ and $(4,11)$. Line 2 has equation $x+2y=7$. Show that line 1 and line 2 are perpendicular.
*Why it matters:* the parallel/perpendicular gradient test is used inside almost every later question in this topic. *Watch out for:* rearranging line 2 into $y=mx+c$ form correctly before reading off its gradient.

**Q2 — Foundation.** Find the equation of the line through $(2,-3)$ and $(6,5)$, giving your answer in the form $ax+by+c=0$ with integer coefficients.
*Why it matters:* converting cleanly between the three line-equation forms is tested directly and constantly. *Watch out for:* leaving fractional coefficients instead of clearing them to integers.

**Q3 — Intermediate.** Find the equation of the perpendicular bisector of the line segment joining $P(1,5)$ and $Q(7,1)$. *(Compare your answer with Example 2.)*
*Why it matters:* this exact construction is the building block for finding a circle through three points. *Watch out for:* using the midpoint of $PQ$ but the gradient of a *different* line by mistake.

**Q4 — Intermediate.** Find the centre and radius of the circle $x^2+y^2-6x+10y+18=0$.
*Why it matters:* completing the square twice on a circle equation is tested almost every session. *Watch out for:* the centre-sign trap — it's $(-g,-f)$, not $(g,f)$.

**Q5 — Intermediate.** A circle has a diameter with endpoints $(-3,1)$ and $(5,7)$. Find the equation of the circle in the form $(x-a)^2+(y-b)^2=r^2$.
*Why it matters:* combines the midpoint and distance formulas from Steps 1–2 with the circle equation from Step 6. *Watch out for:* forgetting to halve the diameter to get the radius.

**Q6 — Challenge.** Find the centre and radius of the circle passing through the points $(0,0)$, $(0,6)$, and $(8,0)$. *(Hint: what does the angle at the origin tell you, via Step 7?)*
*Why it matters:* tests whether you can spot a geometric shortcut (Thales' theorem) instead of grinding through two full perpendicular bisectors. *Watch out for:* not noticing that the angle at $(0,0)$ between the other two points is $90°$, which — by the converse of the angle-in-a-semicircle rule — means the segment joining $(0,6)$ and $(8,0)$ must be a diameter.

**Q7 — Challenge (style: recurring 9709 pattern).** The line $y=x+2$ intersects the circle $x^2+y^2=32$ at points $A$ and $B$. Find the coordinates of $A$ and $B$ in surd form, and the exact length of $AB$.
*Why it matters:* direct repeat of Example 6's real exam-style pattern with different numbers. *Watch out for:* simplifying $\sqrt{32}$ inside the working, not just at the very end.

**Q8 — Challenge (style: recurring 9709 pattern).** The circle $x^2+y^2-4x-2y-20=0$ passes through the point $(6,4)$. Find the equation of the tangent to the circle at $(6,4)$, and the area of the triangle formed by this tangent and the two coordinate axes. *(Same setup as Example 7 — check your working matches.)*
*Why it matters:* tangent-at-a-known-point plus intercept/area synthesis is a very common combined question. *Watch out for:* using the gradient of the radius itself as the tangent gradient (forgetting to take the negative reciprocal).

**Q9 — Challenge.** Find the two values of $m$ for which the line through $(17,0)$ with gradient $m$ is a tangent to the circle $x^2+y^2=64$. *(Same technique as Example 8, different numbers — don't just recall Example 8's answer.)*
*Why it matters:* the "tangent from an external point" technique — discriminant $=0$, not the perpendicular-radius method — appears regularly and is easy to approach with the wrong method. *Watch out for:* trying to use Step 7's radius trick here, which doesn't work since the point of contact is unknown.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** Gradient of line 1: $\dfrac{11-3}{4-0}=2$. Line 2: $x+2y=7 \implies y=-\dfrac12x+\dfrac72$, gradient $-\dfrac12$. Product: $2\times\left(-\dfrac12\right)=-1$ ✓ perpendicular.

**A2.** Gradient $=\dfrac{5-(-3)}{6-2}=2$. Using $(2,-3)$: $y+3=2(x-2) \implies y+3=2x-4 \implies 2x-y-7=0$.

**A3.** Midpoint of $PQ=(4,3)$; gradient $PQ=-\dfrac23$, perpendicular gradient $=\dfrac32$. Line: $y-3=\dfrac32(x-4) \implies 2y-6=3x-12 \implies 3x-2y-6=0$. *(Matches Example 2.)*

**A4.** $(x-3)^2-9+(y+5)^2-25+18=0 \implies (x-3)^2+(y+5)^2=16$. Centre $(3,-5)$, radius $4$.

**A5.** Centre $=$ midpoint $=(1,4)$. Diameter $=\sqrt{8^2+6^2}=\sqrt{100}=10$, radius $=5$. Equation: $(x-1)^2+(y-4)^2=25$.

**A6.** The angle at $(0,0)$ between $(0,6)$ [straight up the $y$-axis] and $(8,0)$ [straight along the $x$-axis] is $90°$. By the converse of the angle-in-a-semicircle rule, $(0,6)$ and $(8,0)$ must be the endpoints of a diameter. Centre $=$ midpoint $=(4,3)$. Radius $=$ distance from $(4,3)$ to $(0,0)=\sqrt{16+9}=5$. *(Check against $(0,6)$: $\sqrt{16+9}=5$ ✓; against $(8,0)$: $\sqrt{16+9}=5$ ✓.)*

**A7.** Substitute: $x^2+(x+2)^2=32 \implies 2x^2+4x+4=32 \implies x^2+2x-14=0$. Formula: $x=\dfrac{-2\pm\sqrt{4+56}}{2}=-1\pm\sqrt{15}$. $y=x+2$: $y=1\pm\sqrt{15}$. $A=(-1+\sqrt{15},\,1+\sqrt{15})$, $B=(-1-\sqrt{15},\,1-\sqrt{15})$. Chord length: $\Delta x=\Delta y=2\sqrt{15}$, so $AB=\sqrt{(2\sqrt{15})^2+(2\sqrt{15})^2}=\sqrt{60+60}=\sqrt{120}=2\sqrt{30}$.

**A8.** Identical setup to Example 7: tangent $4x+3y=36$; area $=54$.

**A9.** Line: $y=m(x-17)$. Substitute: $x^2+m^2(x-17)^2=64 \implies (1+m^2)x^2-34m^2x+(289m^2-64)=0$. $\Delta=0$: $1156m^4-4(1+m^2)(289m^2-64)=0 \implies 1156m^4-4(289m^4+225m^2-64)=0 \implies -900m^2+256=0 \implies m^2=\dfrac{256}{900}=\dfrac{64}{225} \implies m=\pm\dfrac{8}{15}$.

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Three questions carry exact Cambridge past-paper citations. Full worked solutions follow the questions.

**R1.** A line has equation $2x+y=20$ and a curve has equation $y=a+\dfrac{18}{x-3}$, where $a$ is a constant. Find the set of values of $a$ for which the line does not intersect the curve.

**R2. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2012.*** The diagram shows the curve $y=7\sqrt{x}$ and the line $y=6x+k$, where $k$ is a constant. The curve and line intersect at points $A$ and $B$. (a) For $k=2$, find the $x$-coordinates of $A$ and $B$. (b) Find the value of $k$ for which $y=6x+k$ is a tangent to $y=7\sqrt{x}$.

**R3.** $A$ is the point $(a,3)$ and $B$ is the point $(4,b)$. The length of $AB$ is $4\sqrt5$ units and the gradient is $-\dfrac12$. Find the possible values of $a$ and $b$.

**R4.** The curve $y=3\sqrt{x}-2$ and the line $3x-4y+3=0$ intersect at points $P$ and $Q$. Find the length of $PQ$.

**R5.** The line $ax-2y=30$ passes through the points $A(10,10)$ and $B(b,10b)$, where $a$ and $b$ are constants. (a) Find the values of $a$ and $b$. (b) Find the coordinates of the midpoint of $AB$. (c) Find the equation of the perpendicular bisector of $AB$.

**R6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q6, June 2015.*** The line with gradient $-2$ passing through the point $P(3t,2t)$ intersects the $x$-axis at $A$ and the $y$-axis at $B$. (a) Find the area of triangle $AOB$ in terms of $t$. (b) The line through $P$ perpendicular to $AB$ intersects the $x$-axis at $C$. Show that the midpoint of $PC$ lies on the line $y=x$.

**R7.** The point $P$ is the reflection of the point $(-7,5)$ in the line $5x-3y=18$. Find the coordinates of $P$.

**R8.** The curve $y=x+2-\dfrac4x$ and the line $x-2y+6=0$ intersect at the points $A$ and $B$. (a) Find the coordinates of these two points. (b) Find the perpendicular bisector of the line $AB$.

**R9.** The line $y=mx+1$ intersects the circle $x^2+y^2-19x-51=0$ at the point $P(5,11)$. (a) Find the coordinates of the point $Q$ where the line meets the curve again. (b) Find the equation of the perpendicular bisector of the line $PQ$. (c) Find the $x$-coordinates of the points where this perpendicular bisector intersects the circle, in exact form.

**R11. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, November 2013.*** The point $A$ has coordinates $(-1,6)$ and the point $B$ has coordinates $(7,2)$. (a) Find the equation of the perpendicular bisector of $AB$, giving your answer in the form $y=mx+c$. (b) A point $C$ on the perpendicular bisector has coordinates $(p,q)$. The distance $OC$ is $2$ units, where $O$ is the origin. Write down two equations involving $p$ and $q$, and hence find the coordinates of the possible positions of $C$.

**R12.** The coordinates of $A$ are $(-3,2)$ and the coordinates of $C$ are $(5,6)$. The midpoint of $AC$ is $M$ and the perpendicular bisector of $AC$ cuts the $x$-axis at $B$. (a) Find the equation of $MB$ and the coordinates of $B$. (b) Show that $AB$ is perpendicular to $BC$.

*(The review set's tenth question is not included, which is why the numbering jumps from R9 to R11.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** Substitute $y=20-2x$ into the curve: $20-2x=a+\dfrac{18}{x-3}$. Multiply by $(x-3)$: $(20-2x)(x-3)=a(x-3)+18 \implies -2x^2+26x-60=ax-3a+18$, giving $2x^2+(a-26)x+(78-3a)=0$. *(Check $x=3$ is never a root of this, for any $a$: substituting gives $18+3a-3a=18\neq0$ — so clearing the fraction introduced no spurious solution.)* No intersection $\implies \Delta<0$: $(a-26)^2-8(78-3a)<0 \implies a^2-28a+52<0$. Roots of $a^2-28a+52=0$: $\Delta=784-208=576$, $a=\dfrac{28\pm24}{2}=26$ or $2$. Since the coefficient of $a^2$ is positive, the inequality holds **between** the roots: $2<a<26$.

**Solution R2.** (a) Substitute: $6x+2=7\sqrt{x}$. Let $u=\sqrt{x}$: $6u^2-7u+2=0$. $\Delta=49-48=1$, $u=\dfrac{7\pm1}{12}=\dfrac23$ or $\dfrac12$. Both $\geq0$, valid. $x=u^2$: $x=\dfrac49$ or $x=\dfrac14$.
(b) $6x+k=7\sqrt{x}$. Let $u=\sqrt{x}$: $6u^2-7u+k=0$. Tangent $\implies\Delta=0$: $49-24k=0 \implies k=\dfrac{49}{24}$.

**Solution R3.** From the gradient: $\dfrac{b-3}{4-a}=-\dfrac12 \implies 2(b-3)=-(4-a) \implies a=2b-2$. From the length: $(4-a)^2+(b-3)^2=80$. Substituting $4-a=6-2b=-2(b-3)$: $4(b-3)^2+(b-3)^2=80 \implies 5(b-3)^2=80 \implies (b-3)^2=16 \implies b=7$ or $b=-1$. Then $a=2b-2$: $b=7\implies a=12$; $b=-1\implies a=-4$. *(Check: gradient $=\frac{7-3}{4-12}=-\frac12$ ✓ and $\frac{-1-3}{4-(-4)}=-\frac12$ ✓ for both.)* Possible pairs: $(a,b)=(12,7)$ or $(-4,-1)$.

**Solution R4.** Line: $y=\dfrac{3x+3}{4}$. Set equal to the curve: $\dfrac{3x+3}{4}=3\sqrt{x}-2 \implies 3x+11=12\sqrt{x}$. Let $u=\sqrt{x}$: $3u^2-12u+11=0$, so $u_1+u_2=4$, $u_1u_2=\dfrac{11}{3}$ (Vieta's — note the *chord-length shortcut from Example 6 doesn't apply directly here*, since the quadratic is in $u=\sqrt{x}$, not $x$ itself). $(u_2-u_1)^2=(u_1+u_2)^2-4u_1u_2=16-\dfrac{44}{3}=\dfrac43$, so $|u_2-u_1|=\dfrac{2\sqrt3}{3}$. Since $x=u^2$: $x_2-x_1=(u_2-u_1)(u_2+u_1)=\dfrac{2\sqrt3}{3}\times4=\dfrac{8\sqrt3}{3}$. Using the *line's* gradient $\frac34$ for $\Delta y$: $y_2-y_1=\dfrac34\times\dfrac{8\sqrt3}{3}=2\sqrt3$. Length: $PQ=\sqrt{\left(\frac{8\sqrt3}{3}\right)^2+(2\sqrt3)^2}=\sqrt{\frac{192}{9}+12}=\sqrt{\frac{300}{9}}=\dfrac{10\sqrt3}{3}$.

**Solution R5.** (a) $A(10,10)$ on the line: $10a-20=30 \implies a=5$. Line: $5x-2y=30$. $B(b,10b)$ on it: $5b-20b=30 \implies -15b=30 \implies b=-2$, so $B=(-2,-20)$.
(b) Midpoint: $\left(\dfrac{10-2}{2},\dfrac{10-20}{2}\right)=(4,-5)$.
(c) Gradient $AB=\dfrac{-20-10}{-2-10}=\dfrac52$; perpendicular gradient $=-\dfrac25$. Line through $(4,-5)$: $y+5=-\dfrac25(x-4) \implies 5y+25=-2x+8 \implies 2x+5y+17=0$.

**Solution R6.** (a) Line: $y-2t=-2(x-3t) \implies y=-2x+8t$. $A=(4t,0)$, $B=(0,8t)$. Area $=\dfrac12|4t||8t|=16t^2$.
(b) Perpendicular gradient $=\dfrac12$. Line through $P$: $y-2t=\dfrac12(x-3t) \implies y=\dfrac12x+\dfrac{t}{2}$. $C$ on $x$-axis ($y=0$): $x=-t$, so $C=(-t,0)$. Midpoint of $P(3t,2t)$ and $C(-t,0)$: $\left(\dfrac{3t-t}{2},\dfrac{2t+0}{2}\right)=(t,t)$ — this satisfies $y=x$ ✓.

**Solution R7.** Perpendicular gradient to the line (gradient $\frac53$) through $(-7,5)$: $-\dfrac35$. Perpendicular line: $y-5=-\dfrac35(x+7) \implies 3x+5y=4$. Solve simultaneously with $5x-3y=18$: multiplying to eliminate $y$ gives $x=3,\ y=-1$ — the foot of the perpendicular, $F=(3,-1)$. Reflection: $P=2F-(-7,5)=(6+7,\ -2-5)=(13,-7)$.

**Solution R8.** (a) Line: $y=\dfrac{x+6}{2}$. Substitute into the curve: $\dfrac{x+6}{2}=x+2-\dfrac4x \implies$ (multiply by $2x$) $x(x+6)=2x(x+2)-8 \implies x^2-2x-8=0 \implies (x-4)(x+2)=0 \implies x=4$ or $x=-2$. Points: $(4,5)$ and $(-2,2)$.
(b) Midpoint $(1,3.5)$; gradient $AB=\dfrac{2-5}{-2-4}=\dfrac12$; perpendicular gradient $=-2$. Line: $y-3.5=-2(x-1) \implies 4x+2y-11=0$.

**Solution R9.** (a) $P(5,11)$ on the line gives $m=2$ (line $y=2x+1$). Substitute into the circle: $x^2+(2x+1)^2-19x-51=0 \implies 5x^2-15x-50=0 \implies x^2-3x-10=0 \implies (x-5)(x+2)=0$. $x=5$ is $P$; the other root $x=-2$ gives $Q=(-2,-3)$.
(b) Midpoint $(1.5,4)$; gradient $PQ=\dfrac{-3-11}{-2-5}=2$; perpendicular gradient $=-\dfrac12$. Line: $2x+4y=19$.
(c) *(This perpendicular bisector passes through the circle's centre — Step 7's symmetry fact — which is a useful self-check.)* Substituting $y=\dfrac{19-2x}{4}$ into the circle and clearing fractions gives $4x^2-76x-91=0$. $\Delta=5776+1456=7232=64\times113$, so $\sqrt\Delta=8\sqrt{113}$. $x=\dfrac{76\pm8\sqrt{113}}{8}=\dfrac{19}{2}\pm\sqrt{113}$.

**Solution R11.** (a) Midpoint $(3,4)$; gradient $AB=\dfrac{2-6}{7-(-1)}=-\dfrac12$; perpendicular gradient $=2$. Line: $y-4=2(x-3) \implies y=2x-2$.
(b) On the bisector: $q=2p-2$. Distance from $O$: $p^2+q^2=4$. Substituting: $p^2+(2p-2)^2=4 \implies 5p^2-8p=0 \implies p(5p-8)=0 \implies p=0$ or $p=\dfrac85$. $p=0\implies q=-2$; $p=\dfrac85\implies q=\dfrac65$. Possible $C$: $(0,-2)$ or $\left(\dfrac85,\dfrac65\right)$.

**Solution R12.** (a) $M=(1,4)$; gradient $AC=\dfrac12$; perpendicular gradient $=-2$. Line $MB$: $y=-2x+6$. On the $x$-axis: $x=3$, so $B=(3,0)$.
(b) Gradient $AB=\dfrac{0-2}{3-(-3)}=-\dfrac13$; gradient $BC=\dfrac{6-0}{5-3}=3$. Product $=-1$ ✓, so $AB\perp BC$. *(Bonus insight: since $B$ is on the perpendicular bisector of $AC$, $BA=BC$; combined with the right angle at $B$, this means $AC$ must be a diameter of the circle through $A$, $B$, $C$ — the converse of Step 7's angle-in-a-semicircle fact, even though the question never mentions a circle.)*

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q4, Q6, Q8, Q9, and R1/R4 cold (completing the square for a circle, spotting the semicircle-theorem shortcut, tangent-at-a-known-point, tangent-from-an-external-point, and line-meets-a-general-curve — the question types most likely to reappear embedded inside later topics, and the two tangent methods most often confused with each other) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes, including the sessions referenced above (13/O/N/21, 11/O/N/21).
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations, including a dedicated "bisection of chords" page.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus. The original practice set (Q1–Q9) is written in the style of real 9709 questions; Examples 6–8 follow recurring question types (the line-circle-chord and tangent-plus-area styles of 9709/13/O/N/21 and 9709/11/O/N/21) without reproducing a specific question. In the verified set, R2, R6 and R11 carry exact Cambridge citations (Paper 11: June 2012 Q5, June 2015 Q6, November 2013 Q7); R1, R3–R5, R7–R9 and R12 come from the same end-of-chapter review set, which did not print a citation for them.
