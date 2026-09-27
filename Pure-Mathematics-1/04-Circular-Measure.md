# 1.4 Circular Measure

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.4 Circular measure

## Syllabus objectives

By the end of this topic you should be able to:

- understand the definition of a **radian**, and use the relationship between radians and degrees;
- use the formulae $s=r\theta$ and $A=\dfrac12r^2\theta$ in solving problems concerning the arc length and sector area of a circle, including calculations of lengths and angles in triangles and areas of triangles.

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.4.)*

### Syllabus checklist → where it's covered in this file

| Textbook chapter section | Covered in |
|---|---|
| 4.1 Radians | Steps 1–2 |
| 4.2 Length of an arc | Step 3 |
| 4.3 Area of a sector | Step 4 |
| (extension, tested via "lengths/areas of triangles" in the syllabus notes) | Steps 5–8 |

---

## Quick-reference box

*(Rows 1–6 are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| Task | Formula / rule |
|---|---|
| Definition of 1 radian | the angle subtended at the centre of a circle, radius $r$, by an arc of length $r$ |
| Radians ↔ degrees | $\pi \text{ radians} = 180°$ |
| Degrees → radians | multiply by $\dfrac{\pi}{180}$ |
| Radians → degrees | multiply by $\dfrac{180}{\pi}$ |
| Arc length ($\theta$ in **radians**) | $s=r\theta$ |
| Sector area ($\theta$ in **radians**) | $A=\dfrac12r^2\theta$ |
| Perimeter of a sector | $2r+r\theta$ (the two straight radii **plus** the arc) |
| Area of triangle $OAB$ (two sides $r$, included angle $\theta$) | $\dfrac12r^2\sin\theta$ |
| Chord $AB$ | $2r\sin\left(\dfrac{\theta}{2}\right)$, or via the cosine rule: $AB^2=2r^2(1-\cos\theta)$ |
| Area of a segment | $\dfrac12r^2\theta-\dfrac12r^2\sin\theta=\dfrac12r^2(\theta-\sin\theta)$ |
| Perimeter of a segment | $r\theta+2r\sin\left(\dfrac\theta2\right)$ |

**The one rule that decides almost every mark in this topic: $\theta$ must be in radians for $s=r\theta$ and $A=\frac12r^2\theta$ — never degrees.**

---

## Why this matters

This is a short topic — really just two formulas — but it's the one place in Pure 1 where circle geometry, radian measure, and basic triangle trigonometry (area $=\frac12ab\sin C$, the cosine rule) all meet in the same question. Real exam questions almost never test $s=r\theta$ or $A=\frac12r^2\theta$ in isolation — they build a composite shape (a segment, a kite made of two sectors, a triangle with a bite taken out) and expect you to break it into pieces you already know how to handle.

**Connections to other topics:**
- **Trigonometry (next topic)** — Trigonometry itself does **not** re-derive the cosine rule or the $\frac12ab\sin C$ area formula; both are assumed prior knowledge (from IGCSE). Circular measure is where you'll actually *use* them, for chords and segments — make sure they're solid now.
- **Quadratics** — occasionally a segment or composite-area question ends in an equation you solve exactly like a quadratic (e.g. solving for $r$ or $\theta$).

---

## Concept breakdown — smallest step first

### Step 1 — What a radian actually is

Take a circle of radius $r$. Mark out an arc along the circumference whose length is **exactly $r$** (the same as the radius). The angle at the centre subtended by that arc is, by definition, **1 radian**.

Since the full circumference is $2\pi r$ (a distance of "$r$, laid end to end, $2\pi$ times"), going all the way around subtends an angle of $2\pi$ radians — and a full turn is also $360°$. So:
$$2\pi \text{ radians} = 360° \implies \pi \text{ radians} = 180°$$

### Step 2 — Converting between radians and degrees

- **Degrees → radians:** multiply by $\dfrac{\pi}{180}$.
- **Radians → degrees:** multiply by $\dfrac{180}{\pi}$.

**Memorise these benchmark angles cold** — they appear constantly, in this topic and in Trigonometry:

| Degrees | $30°$ | $45°$ | $60°$ | $90°$ | $180°$ | $270°$ | $360°$ |
|---|---|---|---|---|---|---|---|
| Radians | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ | $\pi$ | $\dfrac{3\pi}{2}$ | $2\pi$ |

Radian values that *aren't* one of these "nice" multiples of $\pi$ are simply given and used as decimals (e.g. $\theta=1.2$).

### Step 3 — Arc length

$$s=r\theta \qquad (\theta \text{ in radians})$$
This is almost the definition from Step 1 stretched to any angle: an arc subtending angle $\theta$ (in radians) has length $\theta$ "lots of $r$."

### Step 4 — Sector area

$$A=\frac12r^2\theta \qquad (\theta \text{ in radians})$$
Sanity check against the whole circle: a full turn is $\theta=2\pi$, giving $A=\frac12r^2(2\pi)=\pi r^2$ — exactly the familiar circle-area formula, confirming the sector formula is consistent.

### Step 5 — Perimeter of a sector

A sector's boundary is **two straight radii plus the curved arc**:
$$\text{Perimeter} = r+r+s = 2r+r\theta$$
Forgetting the two straight radii (and giving just the arc length) is the most common lost mark on "find the perimeter" questions.

### Step 6 — Chord length and the area of the triangle inside a sector

Sector $OAB$ contains the **triangle** $OAB$: two sides are radii ($OA=OB=r$), with included angle $\theta$ at the centre.

**Area of triangle $OAB$** — this is the $\frac12ab\sin C$ formula (assumed prior knowledge from IGCSE — Trigonometry doesn't cover it again) with $a=b=r$:
$$\text{Area of } \triangle OAB = \frac12 r^2\sin\theta$$

**Length of chord $AB$** — by the cosine rule (also assumed prior knowledge, not covered again in Trigonometry) on $\triangle OAB$:
$$AB^2 = r^2+r^2-2r^2\cos\theta = 2r^2(1-\cos\theta) \implies AB=r\sqrt{2(1-\cos\theta)}$$
Equivalently, splitting the isosceles triangle down the middle into two right-angled triangles gives the tidier form $AB=2r\sin\left(\dfrac\theta2\right)$ (both give the same value — the second is usually faster to compute).

### Step 7 — Area and perimeter of a segment

A **segment** is the region *between a chord and the arc it cuts off* — i.e. the sector with the triangle removed:
$$\text{Area of segment} = \text{Area of sector} - \text{Area of triangle} = \frac12r^2\theta-\frac12r^2\sin\theta = \frac12r^2(\theta-\sin\theta)$$

The segment's boundary is the **arc plus the chord** (not the two radii — those are inside the sector, not the segment):
$$\text{Perimeter of segment} = r\theta + 2r\sin\left(\frac\theta2\right)$$

### Step 8 — Composite shapes

Real questions dress this up as an irregular figure: two sectors sharing a centre, a sector with a triangle attached outside it, a segment cut from a bigger shape. The strategy is always the same:
1. **Identify the separate pieces** (sectors, triangles, segments) that make up the shape.
2. Find each piece's area (or perimeter contribution) **separately**, using Steps 3–7.
3. **Add or subtract** the pieces to match what the question asks for — read carefully whether it wants the shape made by *combining* pieces or the region *left over* after removing one from another.

**A recurring real-exam construction worth recognising on sight:** a sector $OAB$ (radius $r$, angle $\theta$ at $O$) combined with a right-angled triangle built on one of its radii. If a perpendicular is dropped from $B$ onto the line through $O$ and $A$ (or a line through $O$ perpendicular to $OA$), meeting it at some point $C$, then $OB=r$ becomes the **hypotenuse** of right-angled triangle $OCB$, and whatever angle sits between $OB$ and that line — call it $\varphi$ — instantly gives both legs: $OC=r\cos\varphi$ and $CB=r\sin\varphi$. No extra construction needed once you spot it — see Verified questions R4–R5 below, where this exact pattern appears twice with two different figures.

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Circular measure problem] --> B{Angle given in degrees?}
    B -->|Yes| C["Convert to radians first: × π/180"]
    B -->|No, already radians| D{What's being asked?}
    C --> D
    D -->|"Arc length"| E["s = rθ"]
    D -->|"Sector area"| F["A = ½r²θ"]
    D -->|"Perimeter of a sector"| G["2r + rθ"]
    D -->|"Chord length or triangle area"| H["Chord: 2r sin(θ/2). Triangle OAB area: ½r²sinθ"]
    D -->|"Segment area or perimeter"| I["See Diagram B"]
    D -->|"Composite/compound shape"| J["Break into separate sectors/triangles/segments, solve each, then add or subtract"]
```

**B — Segment area and perimeter**

```mermaid
flowchart TD
    A["Segment = region between a chord and its arc"] --> B["Area of sector: ½r²θ"]
    A --> C["Area of triangle OAB: ½r²sinθ"]
    B --> D["Segment area = ½r²θ − ½r²sinθ = ½r²(θ − sinθ)"]
    C --> D
    A --> E["Arc length: rθ"]
    A --> F["Chord length: 2r sin(θ/2)"]
    E --> G["Segment perimeter = rθ + 2r sin(θ/2)"]
    F --> G
```

---

## Worked examples

### Example 1 — Converting between degrees and radians

*Convert $75°$ to radians (exact form, in terms of $\pi$), and convert $2.5$ radians to degrees (to 1 decimal place).*

$75°$: multiply by $\dfrac{\pi}{180}$: $75\times\dfrac{\pi}{180}=\dfrac{5\pi}{12}$.

$2.5$ radians: multiply by $\dfrac{180}{\pi}$: $2.5\times\dfrac{180}{\pi}\approx143.2°$.

### Example 2 — Arc length and sector area

*A sector has radius $8$ cm and angle $1.2$ radians. Find the arc length and the sector area.*

Arc length: $s=r\theta=8\times1.2=9.6$ cm.

Sector area: $A=\dfrac12r^2\theta=\dfrac12\times64\times1.2=38.4$ cm².

### Example 3 — Working backwards from arc length to angle, then to area

*An arc of length $15$ cm is cut off from a circle of radius $10$ cm. Find the angle subtended at the centre (in radians), and the area of the corresponding sector.*

$s=r\theta \implies 15=10\theta \implies \theta=1.5$ radians.

$A=\dfrac12r^2\theta=\dfrac12\times100\times1.5=75$ cm².

### Example 4 — Perimeter of a sector

*A sector has radius $6$ cm and angle $\dfrac{2\pi}{3}$ radians. Find its perimeter.*

Arc length: $s=6\times\dfrac{2\pi}{3}=4\pi$ cm.

Perimeter $=2r+s=12+4\pi\approx24.6$ cm.

### Example 5 — Chord length and the triangle's area

*A sector $OAB$ has radius $7$ cm and angle $1.4$ radians. Find the length of chord $AB$ and the area of triangle $OAB$.*

Chord: $AB=2r\sin\left(\dfrac\theta2\right)=2\times7\times\sin(0.7)\approx14\times0.6442\approx9.02$ cm.

Triangle area: $\dfrac12r^2\sin\theta=\dfrac12\times49\times\sin(1.4)\approx24.5\times0.9854\approx24.1$ cm².

### Example 6 — Area of a segment

*Using the same sector as Example 5 (radius $7$ cm, angle $1.4$ radians), find the area of the segment cut off by the chord $AB$.*

Sector area: $\dfrac12\times49\times1.4=34.3$ cm².

Segment area $=$ sector area $-$ triangle area $=34.3-24.1=10.2$ cm² (using the triangle area from Example 5).

### Example 7 — Perimeter of a segment

*Find the perimeter of the segment from Example 6.*

Arc length: $s=r\theta=7\times1.4=9.8$ cm.

Perimeter of segment $=$ arc $+$ chord $=9.8+9.02=18.82$ cm (using the chord length from Example 5) — **not** $2r+r\theta$, since the segment's boundary doesn't include the two radii.

### Example 8 — Composite shape

*The diagram (not shown) is made from a sector $OAB$ of radius $10$ cm and angle $0.8$ radians, with an isosceles triangle $OBC$ attached along $OB$, where $OC=OB=10$ cm and angle $BOC=0.5$ radians. Find the total area of the shape $OABC$.*

Break into two pieces sharing the vertex $O$:

Sector $OAB$ area: $\dfrac12\times10^2\times0.8=40$ cm².

Triangle $OBC$ area (two sides $10$, included angle $0.5$): $\dfrac12\times10^2\times\sin(0.5)\approx50\times0.4794\approx23.97$ cm².

Total area $\approx40+23.97=63.97$ cm² $\approx64.0$ cm².

---

## Tips & tricks (exam speed)

- **Recognise the shortcut angle values** ($\frac\pi6,\frac\pi4,\frac\pi3,\frac\pi2,\pi$, etc.) instantly, and know their exact sine/cosine values, so exact-form answers don't require a calculator at all.
- **For composite shapes, sketch and label every piece before calculating anything.** Identifying whether the question wants pieces added or one subtracted from another is where marks are actually lost, not the arithmetic itself.
- **"Greatest/least area" questions (see R6) are a direct rerun of Quadratics' completed-square vertex-finding** — write the area as $a-(r-b)^2$ and read off the maximum directly, no calculus needed.
- **Spot the sector-plus-right-triangle construction (Step 8) on sight.** Recognising the hypotenuse-radius pattern immediately, rather than re-deriving it from scratch each time, is what separates a fast solution from a slow one on R4/R5-style questions.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using degrees in $s=r\theta$ or $A=\frac12r^2\theta$** without converting to radians first — the single most reported error in this topic.
- **Calculator left in degree mode** while computing $\sin\theta$ or $\cos\theta$ for a chord or segment, where $\theta$ is in radians.
- **Forgetting the two radii when asked for a sector's perimeter** (giving just the arc length as the "perimeter").
- **Including the two radii in a segment's perimeter** by mistake (they belong to the sector, not the segment — the segment's straight edge is the chord).
- **Sign/order errors in the segment-area formula**, e.g. computing $\sin\theta-\theta$ or triangle-minus-sector instead of $\theta-\sin\theta$ / sector-minus-triangle.
- **Insufficient working shown** — writing only a final calculator value loses method marks even when the answer is correct.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Radians inside every formula.** Candidates wrote the curved part of a perimeter as $90x$ (degrees) instead of $\frac{\pi}{2}x$. Examiners report the same mistake in areas of quarter-circles.
- **Use the right fraction of $2\pi$.** Common errors include using $2\pi$ where a semicircle needs $\pi$, or $180$ instead of $\pi$. Ask what fraction of a full turn the arc is before you write it.
- **"Perimeter" is not "arc length".** Many candidates read perimeter as just the arc. The perimeter is the whole boundary of the shaded region.
- **Identify each arc's centre before assuming a sector.** A large number of candidates assumed the shaded region was a sector of a circle when it was not, or calculated the unshaded region instead. Mark the centre and radius of every arc on the diagram first.

**Sources:** [Examiner report, June 2023](https://www.cambridgeinternational.org/Images/567737-june-2023-examiner-report.pdf) · [Examiner report, June 2019](https://mes.govmu.org/mes/2020/pdf/9709_s19_er.pdf)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Convert (a) $50°$ to radians (exact form), and (b) $\dfrac{5\pi}{9}$ radians to degrees.
*Why it matters:* every later question in this topic depends on comfortable, error-free conversion. *Watch out for:* leaving an answer in degrees when radians were needed, or vice versa.

**Q2 — Foundation.** A sector has radius $12$ cm and angle $0.9$ radians. Find its arc length and area.
*Why it matters:* direct substitution into both core formulas — the fastest possible marks in this topic. *Watch out for:* forgetting to square $r$ in the **area** formula — an easy slip right after using the un-squared $r$ in the arc-length formula moments before.

**Q3 — Intermediate.** An arc of length $22$ cm is cut off from a circle of radius $11$ cm. Find the angle subtended (in radians) and the corresponding sector's perimeter.
*Why it matters:* rearranging $s=r\theta$ for $\theta$ is tested as often as using it directly. *Watch out for:* forgetting to add the two radii when finding the perimeter.

**Q4 — Intermediate.** A sector $OAB$ has radius $9$ cm and angle $1.1$ radians. Find the length of chord $AB$ and the area of triangle $OAB$.
*Why it matters:* imports the $\frac12ab\sin C$ triangle-area formula and the chord-length identity ahead of the formal Trigonometry topic. *Watch out for:* using $\theta$ instead of $\frac\theta2$ inside the sine for the chord-length formula.

**Q5 — Intermediate.** Using the sector in Q4, find the area of the segment cut off by chord $AB$.
*Why it matters:* "sector minus triangle" is the single most tested composite-idea in this topic. *Watch out for:* subtracting in the wrong order (triangle minus sector).

**Q6 — Intermediate.** Find the perimeter of the segment in Q5.
*Why it matters:* tests whether you correctly identify a segment's boundary as arc + chord, not $2r+r\theta$. *Watch out for:* accidentally reusing the sector's perimeter formula.

**Q7 — Challenge.** A sector has radius $r$ cm and angle $\theta$ radians. Its perimeter is $20$ cm and its area is $25$ cm². Find the possible value(s) of $r$ and $\theta$.
*Why it matters:* forming and solving simultaneous equations from the two core formulas is a favourite "harder" question style. *Watch out for:* ending up with a quadratic in $r$ — this is exactly the [Quadratics](01-Quadratics.md) toolkit again.

**Q8 — Challenge.** A shape consists of a sector $OAB$ of radius $6$ cm and angle $1.0$ radian, with an isosceles triangle $OBC$ attached along $OB$, where $OC=OB=6$ cm and angle $BOC=0.6$ radians. Find the total area of shape $OABC$.
*Why it matters:* the classic composite-shape synthesis question, combining a sector area and a triangle area. *Watch out for:* using the wrong angle (the sector's, not the triangle's) in the triangle-area formula.

**Q9 — Challenge.** A circle has radius $5$ cm. A chord is drawn so that it cuts off a segment whose area is $6$ cm². Find, correct to 2 decimal places, the angle $\theta$ (in radians) subtended at the centre. *(You will need to solve $\theta-\sin\theta=k$ numerically/graphically — state that this can't be solved algebraically, then estimate or use trial and improvement to the given accuracy.)*
*Why it matters:* a real recurring 9709 question type — recognising when an equation from this topic has no clean algebraic solution and must be solved by trial/graphically. *Watch out for:* trying to rearrange $\theta-\sin\theta=k$ algebraically for $\theta$ — it cannot be done; this is a deliberate test of whether you recognise that.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** (a) $50\times\dfrac{\pi}{180}=\dfrac{5\pi}{18}$. (b) $\dfrac{5\pi}{9}\times\dfrac{180}{\pi}=100°$.

**A2.** Arc length $=12\times0.9=10.8$ cm. Area $=\dfrac12\times144\times0.9=64.8$ cm².

**A3.** $22=11\theta \implies \theta=2$ radians. Perimeter $=2r+s=22+22=44$ cm.

**A4.** Chord $=2\times9\times\sin(0.55)\approx18\times0.5227\approx9.41$ cm. Triangle area $=\dfrac12\times81\times\sin(1.1)\approx40.5\times0.8912\approx36.1$ cm².

**A5.** Sector area $=\dfrac12\times81\times1.1=44.55$ cm². Segment area $=44.55-36.1\approx8.45$ cm² (using the triangle area from A4).

**A6.** Arc length $=9\times1.1=9.9$ cm. Perimeter $=9.9+9.41\approx19.31$ cm (using the chord length from A4).

**A7.** $2r+r\theta=20$ and $\dfrac12r^2\theta=25 \implies r^2\theta=50 \implies r\theta=\dfrac{50}{r}$. Substitute into the perimeter equation: $2r+\dfrac{50}{r}=20$. Multiply by $r$: $2r^2-20r+50=0 \implies r^2-10r+25=0 \implies (r-5)^2=0 \implies r=5$ (a repeated root — exactly the [Quadratics](01-Quadratics.md) discriminant-zero case). Then $\theta=\dfrac{50}{r^2}=\dfrac{50}{25}=2$ radians.

**A8.** Sector area $=\dfrac12\times36\times1.0=18$ cm². Triangle area $=\dfrac12\times36\times\sin(0.6)\approx18\times0.5646\approx10.16$ cm². Total $\approx18+10.16=28.16$ cm².

**A9.** $\dfrac12(5)^2(\theta-\sin\theta)=6 \implies \theta-\sin\theta=0.48$. This equation cannot be rearranged algebraically for $\theta$ (it mixes a polynomial term with a trig term), so solve numerically. Trying values (calculator in radian mode): $\theta=1.47 \implies 1.47-\sin(1.47)\approx1.47-0.9949=0.4751$ (target is $0.48$, so this is too small); $\theta=1.48 \implies 1.48-\sin(1.48)\approx1.48-0.9959=0.4841$ (too big). The root lies between $1.47$ and $1.48$, much closer to $1.48$ (interpolating: $\theta\approx1.47+0.01\times\frac{0.48-0.4751}{0.4841-0.4751}\approx1.475$). So $\theta\approx1.48$ radians (2 d.p.).

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Four questions carry exact Cambridge past-paper citations. These are noticeably harder than the practice set above (composite figures with tangent arcs, dropped perpendiculars, and the sector-plus-right-triangle pattern flagged in Step 8) — work through them once the practice set above feels solid.

**R1.** The diagram shows an equilateral triangle $PQR$ with side length $5$ cm. $M$ is the midpoint of $QR$. An arc of a circle, centre $P$, touches $QR$ at $M$ and meets $PQ$ at $X$ and $PR$ at $Y$. Find, in terms of $\pi$ and $\sqrt3$: (a) the total perimeter of the shaded region; (b) the total area of the shaded region.

**R2.** $OAB$ is a sector of a circle with centre $O$ and radius $8$ cm. Angle $BOA$ is $\alpha$ radians. $OAC$ is a semicircle with diameter $OA$. The area of the semicircle $OAC$ is twice the area of the sector $OAB$. Find $\alpha$ in terms of $\pi$.

**R3. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q6, June 2014.*** In triangle $ABC$, $AB$ is perpendicular to $BC$. $AB=4$ cm and angle $CAB$ is $\alpha$ radians. The arc $DE$, centre $A$ and radius $2$ cm, meets $AC$ at $D$ and $AB$ at $E$. Find, in terms of $\alpha$: (a) the area of the shaded region; (b) the perimeter of the shaded region.

**R4. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, November 2011.*** The diagram represents a metal plate $OABC$, consisting of a sector $OAB$ of a circle with centre $O$ and radius $r$, together with a triangle $OCB$ which is right-angled at $C$. Angle $AOB=\theta$ radians and $OC$ is perpendicular to $OA$. (a) Find, in terms of $r$ and $\theta$, an expression for the perimeter of the plate. (b) For the case where $r=10$ and $\theta=\frac15\pi$, find the area of the plate.

**R5. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q6, November 2012.*** The diagram shows a sector $OAB$ of a circle with centre $O$ and radius $r$. Angle $AOB$ is $\theta$ radians. The point $C$ on $OA$ is such that $BC$ is perpendicular to $OA$. The point $D$ is on $BC$ and the circular arc $AD$ has centre $C$. (a) Find $AC$ in terms of $r$ and $\theta$. (b) Find the perimeter of the shaded region $ABD$ when $\theta=\frac13\pi$ and $r=4$, giving your answer as an exact value.

**R6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2015.*** A piece of wire of length $24$ cm is bent to form the perimeter of a sector of a circle of radius $r$ cm. (a) Show that the area of the sector, $A$ cm², is given by $A=12r-r^2$. (b) Express $A$ in the form $a-(r-b)^2$, where $a$ and $b$ are constants. (c) Given that $r$ can vary, state the greatest value of $A$ and find the corresponding angle of the sector.

**R7.** The diagram shows a circle with centre $A$ and radius $r$. Diameters $CAD$ and $BAE$ are perpendicular to each other. A larger circle has centre $B$ and passes through $C$ and $D$. (a) Show that the radius of the larger circle is $r\sqrt2$. *(Only the part shown here is included.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** Since $PQR$ is equilateral and $M$ is the midpoint of $QR$, $PM$ is also the altitude from $P$ — and since the arc (centre $P$) is *tangent* to $QR$ at $M$, the radius equals this perpendicular distance: $r=PM=\dfrac{\sqrt3}{2}(5)=\dfrac{5\sqrt3}{2}$. The angle at $P$ between $PQ$ and $PR$ is $60°=\dfrac\pi3$ (equilateral triangle), and this is also the angle of the arc $XY$ (with $M$ its midpoint by symmetry).

*(a)* $XQ=YR=5-r=5-\dfrac{5\sqrt3}2$; $QM=MR=\dfrac52$; arc $XM=$ arc $YM=$ half the total arc $=\dfrac12\cdot r\cdot\dfrac\pi3=\dfrac{5\sqrt3\pi}{12}$. Total perimeter (both corner pieces, meeting only at the single point $M$):
$$2\left(5-\frac{5\sqrt3}2\right)+2\left(\frac52\right)+2\left(\frac{5\sqrt3\pi}{12}\right)=(10-5\sqrt3)+5+\frac{5\sqrt3\pi}{6}=15-5\sqrt3+\frac{5\sqrt3}{6}\pi$$
*(b)* Area of equilateral triangle: $\dfrac{\sqrt3}{4}(5)^2=\dfrac{25\sqrt3}{4}$. Area of sector $PXY$: $\dfrac12r^2\theta=\dfrac12\left(\dfrac{75}{4}\right)\dfrac\pi3=\dfrac{25\pi}{8}$. Shaded area $=\dfrac{25\sqrt3}{4}-\dfrac{25\pi}{8}=\dfrac{25}{8}(2\sqrt3-\pi)$.

**Solution R2.** Semicircle $OAC$ has diameter $OA=8$, so radius $4$: area $=\dfrac12\pi(4)^2=8\pi$. Sector area $=\dfrac12(8)^2\alpha=32\alpha$. Given $8\pi=2(32\alpha)=64\alpha \implies \alpha=\dfrac{8\pi}{64}=\dfrac{\pi}{8}$.

**Solution R3.** Right angle at $B$: $\tan\alpha=\dfrac{BC}{AB} \implies BC=4\tan\alpha$; $\cos\alpha=\dfrac{AB}{AC} \implies AC=4\sec\alpha$.
(a) Triangle area $=\dfrac12(4)(4\tan\alpha)=8\tan\alpha$. Sector $ADE$ area $=\dfrac12(2)^2\alpha=2\alpha$. Shaded area $=8\tan\alpha-2\alpha$.
(b) Perimeter $=EB+BC+CD+\text{arc }DE = (4-2)+4\tan\alpha+(4\sec\alpha-2)+2\alpha = 4\tan\alpha+4\sec\alpha+2\alpha$.

**Solution R4.** Since $OC\perp OA$, angle $AOC=\dfrac\pi2$, so angle $BOC=\dfrac\pi2-\theta$. In right-angled triangle $OCB$ (right angle at $C$, hypotenuse $OB=r$ — this is exactly the Step 8 pattern): $OC=r\cos\left(\dfrac\pi2-\theta\right)=r\sin\theta$, $CB=r\sin\left(\dfrac\pi2-\theta\right)=r\cos\theta$.
(a) Perimeter $=OA+\text{arc }AB+BC+CO = r+r\theta+r\cos\theta+r\sin\theta = r(1+\theta+\sin\theta+\cos\theta)$.
(b) $r=10,\ \theta=\dfrac\pi5$: sector area $=\dfrac12(100)\dfrac\pi5=10\pi$. Triangle area $=\dfrac12(r\sin\theta)(r\cos\theta)=\dfrac12r^2\sin\theta\cos\theta=25\sin\left(\dfrac{2\pi}{5}\right)$ (using $\sin\theta\cos\theta=\frac12\sin2\theta$). Total area $=10\pi+25\sin\left(\dfrac{2\pi}5\right)\approx31.42+23.78\approx55.2$ cm².

**Solution R5.** $BC\perp OA$ at $C$ — another instance of the Step 8 pattern, hypotenuse $OB=r$, angle at $O$ is $\theta$: $OC=r\cos\theta$.
(a) $AC=OA-OC=r-r\cos\theta=r(1-\cos\theta)$.
(b) $\theta=\dfrac\pi3,\ r=4$: $AC=4\left(1-\dfrac12\right)=2$ (this is also the radius of arc $AD$, centred $C$). $BC=r\sin\theta=4\cdot\dfrac{\sqrt3}2=2\sqrt3$. Since $BC\perp OA$ and $C$ lies between $O$ and $A$, angle $DCA=\dfrac\pi2$ (angles on a straight line with the given right angle). Perimeter of shaded region $ABD$ $=$ arc $AB$ $+$ $BD$ $+$ arc $DA$:
$$\text{arc }AB=r\theta=4\cdot\frac\pi3=\frac{4\pi}3, \qquad BD=BC-CD=2\sqrt3-2, \qquad \text{arc }DA=CA\cdot\frac\pi2=2\cdot\frac\pi2=\pi$$
$$\text{Total}=\frac{4\pi}3+(2\sqrt3-2)+\pi=\frac{7\pi}3+2\sqrt3-2$$

**Solution R6.** (a) The wire forms the sector's perimeter: $2r+r\theta=24 \implies \theta=\dfrac{24-2r}{r}$. Area $=\dfrac12r^2\theta=\dfrac12r^2\cdot\dfrac{24-2r}{r}=\dfrac12r(24-2r)=12r-r^2$ ✓.
(b) $12r-r^2=-(r^2-12r)=-[(r-6)^2-36]=36-(r-6)^2$: $a=36,\ b=6$.
(c) Greatest $A$ occurs when $(r-6)^2=0$, i.e. $r=6$, giving $A=36$ cm². Then $\theta=\dfrac{24-2(6)}{6}=\dfrac{12}{6}=2$ radians.

**Solution R7.** $C,D$ and $B,E$ are each endpoints of diameters through $A$, so $AB=AC=AD=r$ (all radii of the small circle), and since the two diameters are perpendicular, angle $BAC=\dfrac\pi2$. By Pythagoras in triangle $ABC$: $BC=\sqrt{AB^2+AC^2}=\sqrt{r^2+r^2}=r\sqrt2$. Since the larger circle is centred at $B$ and passes through $C$, its radius is $BC=r\sqrt2$ ✓. *(The same argument applies to $BD$, confirming the circle also passes through $D$ with the same radius.)*

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q4, Q5, Q7, Q9, and R4/R5 cold (chord/triangle-area, segment area, the simultaneous-equations sector problem, recognising a non-algebraic equation, and the sector-plus-right-triangle construction — the question types most likely to reappear embedded inside Trigonometry) before moving on.

## Further reading / real past-paper practice

- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for segment/composite-shape questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus, and the common mistakes listed above (degrees versus radians, calculator mode, sector versus segment perimeter) are confirmed by several independent sources. The original practice set (Q1–Q9) is written in the style of real 9709 questions. In the verified set, R3, R4, R5 and R6 carry exact Cambridge citations (Paper 11: June 2014 Q6, November 2011 Q5, November 2012 Q6, June 2015 Q5); R1, R2 and R7 come from the same end-of-chapter review set, which did not print a citation for them.
