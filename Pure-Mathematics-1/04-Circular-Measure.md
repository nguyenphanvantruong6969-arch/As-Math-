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

<figure class="graph" id="fig-cm-radian">
<svg viewBox="0 0 500 380" width="100%" role="img" aria-label="A circle sector with centre O, radius 5 and an angle of 1 radian between the radii OA and OB. The arc from A to B is also 5 long, the same as the radius.">
<g class="panel" data-frame="-1 7 -1 5 50 30 400 300">
<path class="axis" d="M50 280H450"/>
<path class="axis" d="M100 330V30"/>
<path class="axis-head" d="M457 280L447 275.5L447 284.5Z"/>
<path class="axis-head" d="M100 23L95.5 33L104.5 33Z"/>
<text class="label label-sm" x="454" y="300" text-anchor="end">x</text>
<text class="label label-sm" x="110" y="34">y</text>
<path class="tick" d="M350 276.5V283.5"/>
<text class="tick-num" x="350" y="298" text-anchor="middle">5</text>
<text class="tick-num" x="92" y="297" text-anchor="end">0</text>
<polygon class="shade" points="100.0,280.0 350.0,280.0 350.0,277.9 350.0,275.8 349.9,273.8 349.9,271.7 349.8,269.6 349.7,267.5 349.6,265.4 349.4,263.3 349.3,261.3 349.1,259.2 349.0,257.1 348.8,255.0 348.5,253.0 348.3,250.9 348.0,248.8 347.8,246.8 347.5,244.7 347.2,242.6 346.9,240.6 346.5,238.5 346.2,236.5 345.8,234.4 345.4,232.4 345.0,230.3 344.6,228.3 344.2,226.3 343.7,224.2 343.2,222.2 342.7,220.2 342.2,218.1 341.7,216.1 341.2,214.1 340.6,212.1 340.0,210.1 339.4,208.1 338.8,206.1 338.2,204.1 337.6,202.1 336.9,200.2 336.2,198.2 335.5,196.2 334.8,194.3 334.1,192.3 333.4,190.4 332.6,188.4 331.9,186.5 331.1,184.6 330.3,182.6 329.4,180.7 328.6,178.8 327.8,176.9 326.9,175.0 326.0,173.1 325.1,171.3 324.2,169.4 323.3,167.5 322.3,165.7 321.4,163.8 320.4,162.0 319.4,160.1 318.4,158.3 317.4,156.5 316.3,154.7 315.3,152.9 314.2,151.1 313.1,149.3 312.0,147.6 310.9,145.8 309.8,144.0 308.7,142.3 307.5,140.6 306.3,138.8 305.2,137.1 304.0,135.4 302.7,133.7 301.5,132.0 300.3,130.4 299.0,128.7 297.8,127.1 296.5,125.4 295.2,123.8 293.9,122.2 292.5,120.5 291.2,118.9 289.9,117.4 288.5,115.8 287.1,114.2 285.7,112.7 284.3,111.1 282.9,109.6 281.5,108.1 280.1,106.6 278.6,105.1 277.1,103.6 275.7,102.1 274.2,100.7 272.7,99.2 271.2,97.8 269.6,96.4 268.1,95.0 266.6,93.6 265.0,92.2 263.4,90.8 261.8,89.5 260.2,88.1 258.6,86.8 257.0,85.5 255.4,84.2 253.8,82.9 252.1,81.6 250.5,80.3 248.8,79.1 247.1,77.9 245.4,76.6 243.7,75.4 242.0,74.3 240.3,73.1 238.6,71.9 236.8,70.8 235.1,69.6"/>
<path class="dim" d="M100 280L350 280"/>
<path class="dim" d="M100 280L235.1 69.6"/>
<path class="curve" data-fn="circ:0,0,25" d="M350 280L350 277.9L350 275.8L349.9 273.8L349.9 271.7L349.8 269.6L349.7 267.5L349.6 265.4L349.4 263.3L349.3 261.3L349.1 259.2L349 257.1L348.8 255L348.5 253L348.3 250.9L348 248.8L347.8 246.8L347.5 244.7L347.2 242.6L346.9 240.6L346.5 238.5L346.2 236.5L345.8 234.4L345.4 232.4L345 230.3L344.6 228.3L344.2 226.3L343.7 224.2L343.2 222.2L342.7 220.2L342.2 218.1L341.7 216.1L341.2 214.1L340.6 212.1L340 210.1L339.4 208.1L338.8 206.1L338.2 204.1L337.6 202.1L336.9 200.2L336.2 198.2L335.5 196.2L334.8 194.3L334.1 192.3L333.4 190.4L332.6 188.4L331.9 186.5L331.1 184.6L330.3 182.6L329.4 180.7L328.6 178.8L327.8 176.9L326.9 175L326 173.1L325.1 171.3L324.2 169.4L323.3 167.5L322.3 165.7L321.4 163.8L320.4 162L319.4 160.1L318.4 158.3L317.4 156.5L316.3 154.7L315.3 152.9L314.2 151.1L313.1 149.3L312 147.6L310.9 145.8L309.8 144L308.7 142.3L307.5 140.6L306.3 138.8L305.2 137.1L304 135.4L302.7 133.7L301.5 132L300.3 130.4L299 128.7L297.8 127.1L296.5 125.4L295.2 123.8L293.9 122.2L292.5 120.5L291.2 118.9L289.9 117.4L288.5 115.8L287.1 114.2L285.7 112.7L284.3 111.1L282.9 109.6L281.5 108.1L280.1 106.6L278.6 105.1L277.1 103.6L275.7 102.1L274.2 100.7L272.7 99.2L271.2 97.8L269.6 96.4L268.1 95L266.6 93.6L265 92.2L263.4 90.8L261.8 89.5L260.2 88.1L258.6 86.8L257 85.5L255.4 84.2L253.8 82.9L252.1 81.6L250.5 80.3L248.8 79.1L247.1 77.9L245.4 76.6L243.7 75.4L242 74.3L240.3 73.1L238.6 71.9L236.8 70.8L235.1 69.6"/>
<path class="curve-2" data-fn="circ:0,0,1.44" d="M160 280L160 279.5L160 279L160 278.5L160 278L159.9 277.5L159.9 277L159.9 276.5L159.9 276L159.8 275.5L159.8 275L159.7 274.5L159.7 274L159.6 273.5L159.6 273L159.5 272.5L159.5 272L159.4 271.5L159.3 271L159.2 270.5L159.2 270L159.1 269.6L159 269.1L158.9 268.6L158.8 268.1L158.7 267.6L158.6 267.1L158.5 266.6L158.4 266.1L158.3 265.6L158.1 265.2L158 264.7L157.9 264.2L157.7 263.7L157.6 263.2L157.5 262.7L157.3 262.3L157.2 261.8L157 261.3L156.9 260.8L156.7 260.4L156.5 259.9L156.4 259.4L156.2 259L156 258.5L155.8 258L155.6 257.6L155.5 257.1L155.3 256.6L155.1 256.2L154.9 255.7L154.7 255.3L154.5 254.8L154.2 254.4L154 253.9L153.8 253.5L153.6 253L153.4 252.6L153.1 252.1L152.9 251.7L152.7 251.2L152.4 250.8L152.2 250.4L151.9 249.9L151.7 249.5L151.4 249.1L151.2 248.6L150.9 248.2L150.6 247.8L150.4 247.4L150.1 247L149.8 246.5L149.5 246.1L149.2 245.7L148.9 245.3L148.7 244.9L148.4 244.5L148.1 244.1L147.8 243.7L147.5 243.3L147.2 242.9L146.8 242.5L146.5 242.1L146.2 241.7L145.9 241.3L145.6 241L145.2 240.6L144.9 240.2L144.6 239.8L144.2 239.5L143.9 239.1L143.6 238.7L143.2 238.4L142.9 238L142.5 237.7L142.2 237.3L141.8 237L141.4 236.6L141.1 236.3L140.7 235.9L140.3 235.6L140 235.3L139.6 234.9L139.2 234.6L138.8 234.3L138.5 233.9L138.1 233.6L137.7 233.3L137.3 233L136.9 232.7L136.5 232.4L136.1 232.1L135.7 231.8L135.3 231.5L134.9 231.2L134.5 230.9L134.1 230.6L133.7 230.3L133.3 230.1L132.8 229.8L132.4 229.5"/>
<circle class="point-key" data-id="O" cx="100" cy="280" r="4.6"/>
<circle class="point" data-id="A" cx="350" cy="280" r="4.6"/>
<circle class="point" data-id="B" cx="235.1" cy="69.6" r="4.6"/>
<text class="label label-sm" x="92" y="296" text-anchor="end">O</text>
<text class="label label-sm" x="358" y="296" text-anchor="start">A</text>
<text class="label label-sm" x="243.1" y="65.6" text-anchor="start">B</text>
<text class="label label-sm" x="225" y="298" text-anchor="middle">r = 5</text>
<text class="label label-sm label-work" x="321" y="130" text-anchor="start">arc AB = r = 5</text>
<text class="label label-sm label-work" x="165" y="257.5" text-anchor="start">θ = 1 rad</text>
</g>
</svg>
<figcaption><strong>1 radian is the angle whose arc is as long as the radius.</strong> A whole turn has arc 2πr, so it is 2π radians: 2π rad = 360°, π rad = 180°, and 1 rad = 180°/π ≈ 57.3°. Arc length and sector area are then simply s = rθ and A = ½r²θ (θ in radians).</figcaption>
</figure>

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

<figure class="graph" id="fig-cm-sector">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="A shaded sector with centre O, radius 6 and angle pi over 3 radians, between the radii OA along the x-axis and OB.">
<g class="panel" data-frame="-1 8 -1 8 60 30 360 360">
<path class="axis" d="M60 350H420"/>
<path class="axis" d="M100 390V30"/>
<path class="axis-head" d="M427 350L417 345.5L417 354.5Z"/>
<path class="axis-head" d="M100 23L95.5 33L104.5 33Z"/>
<text class="label label-sm" x="424" y="370" text-anchor="end">x</text>
<text class="label label-sm" x="110" y="34">y</text>
<path class="tick" d="M340 346.5V353.5"/>
<text class="tick-num" x="340" y="368" text-anchor="middle">6</text>
<text class="tick-num" x="92" y="367" text-anchor="end">0</text>
<polygon class="shade" points="100.0,350.0 340.0,350.0 340.0,347.9 340.0,345.8 339.9,343.7 339.9,341.6 339.8,339.5 339.7,337.4 339.6,335.3 339.4,333.3 339.3,331.2 339.1,329.1 338.9,327.0 338.7,324.9 338.5,322.8 338.2,320.8 337.9,318.7 337.7,316.6 337.4,314.5 337.0,312.5 336.7,310.4 336.4,308.3 336.0,306.3 335.6,304.2 335.2,302.2 334.8,300.1 334.3,298.1 333.8,296.0 333.4,294.0 332.9,291.9 332.4,289.9 331.8,287.9 331.3,285.9 330.7,283.8 330.1,281.8 329.5,279.8 328.9,277.8 328.3,275.8 327.6,273.8 326.9,271.9 326.2,269.9 325.5,267.9 324.8,266.0 324.1,264.0 323.3,262.0 322.5,260.1 321.7,258.2 320.9,256.2 320.1,254.3 319.3,252.4 318.4,250.5 317.5,248.6 316.6,246.7 315.7,244.8 314.8,242.9 313.8,241.0 312.9,239.2 311.9,237.3 310.9,235.5 309.9,233.6 308.9,231.8 307.8,230.0 306.8,228.2 305.7,226.4 304.6,224.6 303.5,222.8 302.4,221.0 301.3,219.3 300.1,217.5 299.0,215.8 297.8,214.1 296.6,212.3 295.4,210.6 294.2,208.9 292.9,207.2 291.7,205.6 290.4,203.9 289.1,202.2 287.8,200.6 286.5,199.0 285.2,197.3 283.9,195.7 282.5,194.1 281.1,192.5 279.7,191.0 278.4,189.4 276.9,187.9 275.5,186.3 274.1,184.8 272.6,183.3 271.2,181.8 269.7,180.3 268.2,178.8 266.7,177.4 265.2,175.9 263.7,174.5 262.1,173.1 260.6,171.6 259.0,170.3 257.5,168.9 255.9,167.5 254.3,166.1 252.7,164.8 251.0,163.5 249.4,162.2 247.8,160.9 246.1,159.6 244.4,158.3 242.8,157.1 241.1,155.8 239.4,154.6 237.7,153.4 235.9,152.2 234.2,151.0 232.5,149.9 230.7,148.7 229.0,147.6 227.2,146.5 225.4,145.4 223.6,144.3 221.8,143.2 220.0,142.2"/>
<path class="dim" d="M100 350L340 350"/>
<path class="dim" d="M100 350L220 142.2"/>
<path class="curve" data-fn="circ:0,0,36" d="M340 350L340 347.9L340 345.8L339.9 343.7L339.9 341.6L339.8 339.5L339.7 337.4L339.6 335.3L339.4 333.3L339.3 331.2L339.1 329.1L338.9 327L338.7 324.9L338.5 322.8L338.2 320.8L337.9 318.7L337.7 316.6L337.4 314.5L337 312.5L336.7 310.4L336.4 308.3L336 306.3L335.6 304.2L335.2 302.2L334.8 300.1L334.3 298.1L333.8 296L333.4 294L332.9 291.9L332.4 289.9L331.8 287.9L331.3 285.9L330.7 283.8L330.1 281.8L329.5 279.8L328.9 277.8L328.3 275.8L327.6 273.8L326.9 271.9L326.2 269.9L325.5 267.9L324.8 266L324.1 264L323.3 262L322.5 260.1L321.7 258.2L320.9 256.2L320.1 254.3L319.3 252.4L318.4 250.5L317.5 248.6L316.6 246.7L315.7 244.8L314.8 242.9L313.8 241L312.9 239.2L311.9 237.3L310.9 235.5L309.9 233.6L308.9 231.8L307.8 230L306.8 228.2L305.7 226.4L304.6 224.6L303.5 222.8L302.4 221L301.3 219.3L300.1 217.5L299 215.8L297.8 214.1L296.6 212.3L295.4 210.6L294.2 208.9L292.9 207.2L291.7 205.6L290.4 203.9L289.1 202.2L287.8 200.6L286.5 199L285.2 197.3L283.9 195.7L282.5 194.1L281.1 192.5L279.7 191L278.4 189.4L276.9 187.9L275.5 186.3L274.1 184.8L272.6 183.3L271.2 181.8L269.7 180.3L268.2 178.8L266.7 177.4L265.2 175.9L263.7 174.5L262.1 173.1L260.6 171.6L259 170.3L257.5 168.9L255.9 167.5L254.3 166.1L252.7 164.8L251 163.5L249.4 162.2L247.8 160.9L246.1 159.6L244.4 158.3L242.8 157.1L241.1 155.8L239.4 154.6L237.7 153.4L235.9 152.2L234.2 151L232.5 149.9L230.7 148.7L229 147.6L227.2 146.5L225.4 145.4L223.6 144.3L221.8 143.2L220 142.2"/>
<circle class="point-key" data-id="O" cx="100" cy="350" r="4.6"/>
<circle class="point" data-id="A" cx="340" cy="350" r="4.6"/>
<circle class="point" data-id="B" cx="220" cy="142.2" r="4.6"/>
<text class="label label-sm" x="220" y="368" text-anchor="middle">r = 6</text>
<text class="label label-sm" x="156" y="246" text-anchor="end">r = 6</text>
<text class="label label-sm label-work" x="328" y="206" text-anchor="start">arc = 6 × π/3 = 2π</text>
<text class="label label-sm label-work" x="196" y="302" text-anchor="middle">θ = π/3</text>
<text class="label label-sm" x="234" y="130" text-anchor="start">area = ½ × 36 × π/3 = 6π</text>
</g>
</svg>
<figcaption><strong>Sector formulas.</strong> With θ = π/3 and r = 6: arc length s = rθ = 2π, area A = ½r²θ = 6π, and the perimeter is 2r + s = 12 + 2π ≈ 18.28. The perimeter always includes the two straight radii.</figcaption>
</figure>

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

<figure class="graph" id="fig-cm-chord-triangle">
<svg viewBox="0 0 520 310" width="100%" role="img" aria-label="A circle sector with centre O, radius 6 and angle 2 pi over 3, with the chord AB drawn horizontally at height 3 above O. The foot of the perpendicular from O is the midpoint M of the chord, and the cap above the chord is shaded.">
<g class="panel" data-frame="-7 7 -1 7 50 30 420 240">
<path class="axis" d="M50 240H470"/>
<path class="axis" d="M260 270V30"/>
<path class="axis-head" d="M477 240L467 235.5L467 244.5Z"/>
<path class="axis-head" d="M260 23L255.5 33L264.5 33Z"/>
<text class="label label-sm" x="474" y="260" text-anchor="end">x</text>
<text class="label label-sm" x="270" y="34">y</text>
<path class="tick" d="M256.5 150H263.5"/>
<text class="tick-num" x="249" y="154" text-anchor="end">3</text>
<text class="tick-num" x="252" y="257" text-anchor="end">0</text>
<polygon class="shade" points="415.9,150.0 414.3,147.3 412.6,144.6 411.0,142.0 409.2,139.3 407.4,136.8 405.6,134.2 403.8,131.7 401.8,129.2 399.9,126.7 397.9,124.3 395.8,121.9 393.8,119.6 391.6,117.2 389.5,115.0 387.3,112.7 385.0,110.5 382.8,108.4 380.4,106.2 378.1,104.2 375.7,102.1 373.3,100.1 370.8,98.2 368.3,96.2 365.8,94.4 363.2,92.6 360.7,90.8 358.0,89.0 355.4,87.4 352.7,85.7 350.0,84.1 347.3,82.6 344.5,81.1 341.7,79.6 338.9,78.2 336.1,76.9 333.2,75.6 330.3,74.3 327.4,73.1 324.5,72.0 321.6,70.9 318.6,69.8 315.6,68.8 312.6,67.9 309.6,67.0 306.6,66.1 303.5,65.3 300.5,64.6 297.4,63.9 294.3,63.3 291.3,62.7 288.2,62.2 285.1,61.8 281.9,61.3 278.8,61.0 275.7,60.7 272.6,60.4 269.4,60.2 266.3,60.1 263.1,60.0 260.0,60.0 256.9,60.0 253.7,60.1 250.6,60.2 247.4,60.4 244.3,60.7 241.2,61.0 238.1,61.3 234.9,61.8 231.8,62.2 228.7,62.7 225.7,63.3 222.6,63.9 219.5,64.6 216.5,65.3 213.4,66.1 210.4,67.0 207.4,67.9 204.4,68.8 201.4,69.8 198.4,70.9 195.5,72.0 192.6,73.1 189.7,74.3 186.8,75.6 183.9,76.9 181.1,78.2 178.3,79.6 175.5,81.1 172.7,82.6 170.0,84.1 167.3,85.7 164.6,87.4 162.0,89.0 159.3,90.8 156.8,92.6 154.2,94.4 151.7,96.2 149.2,98.2 146.7,100.1 144.3,102.1 141.9,104.2 139.6,106.2 137.2,108.4 135.0,110.5 132.7,112.7 130.5,115.0 128.4,117.2 126.2,119.6 124.2,121.9 122.1,124.3 120.1,126.7 118.2,129.2 116.2,131.7 114.4,134.2 112.6,136.8 110.8,139.3 109.0,142.0 107.4,144.6 105.7,147.3 104.1,150.0"/>
<path class="dim" d="M260 240L104.1 150"/>
<path class="dim" d="M260 240L415.9 150"/>
<path class="guide" d="M260 240L260 150"/>
<path class="curve" data-fn="circ:0,0,36" d="M415.9 150L414.3 147.3L412.6 144.6L411 142L409.2 139.3L407.4 136.8L405.6 134.2L403.8 131.7L401.8 129.2L399.9 126.7L397.9 124.3L395.8 121.9L393.8 119.6L391.6 117.2L389.5 115L387.3 112.7L385 110.5L382.8 108.4L380.4 106.2L378.1 104.2L375.7 102.1L373.3 100.1L370.8 98.2L368.3 96.2L365.8 94.4L363.2 92.6L360.7 90.8L358 89L355.4 87.4L352.7 85.7L350 84.1L347.3 82.6L344.5 81.1L341.7 79.6L338.9 78.2L336.1 76.9L333.2 75.6L330.3 74.3L327.4 73.1L324.5 72L321.6 70.9L318.6 69.8L315.6 68.8L312.6 67.9L309.6 67L306.6 66.1L303.5 65.3L300.5 64.6L297.4 63.9L294.3 63.3L291.3 62.7L288.2 62.2L285.1 61.8L281.9 61.3L278.8 61L275.7 60.7L272.6 60.4L269.4 60.2L266.3 60.1L263.1 60L260 60L256.9 60L253.7 60.1L250.6 60.2L247.4 60.4L244.3 60.7L241.2 61L238.1 61.3L234.9 61.8L231.8 62.2L228.7 62.7L225.7 63.3L222.6 63.9L219.5 64.6L216.5 65.3L213.4 66.1L210.4 67L207.4 67.9L204.4 68.8L201.4 69.8L198.4 70.9L195.5 72L192.6 73.1L189.7 74.3L186.8 75.6L183.9 76.9L181.1 78.2L178.3 79.6L175.5 81.1L172.7 82.6L170 84.1L167.3 85.7L164.6 87.4L162 89L159.3 90.8L156.8 92.6L154.2 94.4L151.7 96.2L149.2 98.2L146.7 100.1L144.3 102.1L141.9 104.2L139.6 106.2L137.2 108.4L135 110.5L132.7 112.7L130.5 115L128.4 117.2L126.2 119.6L124.2 121.9L122.1 124.3L120.1 126.7L118.2 129.2L116.2 131.7L114.4 134.2L112.6 136.8L110.8 139.3L109 142L107.4 144.6L105.7 147.3L104.1 150"/>
<path class="curve-2" data-fn="line:0,3" d="M104.1 150L105.4 150L106.7 150L108 150L109.3 150L110.6 150L111.9 150L113.2 150L114.5 150L115.8 150L117.1 150L118.4 150L119.7 150L121 150L122.3 150L123.6 150L124.9 150L126.2 150L127.5 150L128.8 150L130.1 150L131.4 150L132.7 150L134 150L135.3 150L136.6 150L137.9 150L139.2 150L140.5 150L141.8 150L143.1 150L144.4 150L145.7 150L147 150L148.3 150L149.6 150L150.9 150L152.2 150L153.5 150L154.8 150L156.1 150L157.4 150L158.7 150L160 150L161.3 150L162.6 150L163.9 150L165.2 150L166.5 150L167.8 150L169.1 150L170.4 150L171.7 150L173 150L174.3 150L175.6 150L176.9 150L178.2 150L179.5 150L180.8 150L182.1 150L183.4 150L184.7 150L186 150L187.3 150L188.6 150L189.9 150L191.2 150L192.5 150L193.7 150L195 150L196.3 150L197.6 150L198.9 150L200.2 150L201.5 150L202.8 150L204.1 150L205.4 150L206.7 150L208 150L209.3 150L210.6 150L211.9 150L213.2 150L214.5 150L215.8 150L217.1 150L218.4 150L219.7 150L221 150L222.3 150L223.6 150L224.9 150L226.2 150L227.5 150L228.8 150L230.1 150L231.4 150L232.7 150L234 150L235.3 150L236.6 150L237.9 150L239.2 150L240.5 150L241.8 150L243.1 150L244.4 150L245.7 150L247 150L248.3 150L249.6 150L250.9 150L252.2 150L253.5 150L254.8 150L256.1 150L257.4 150L258.7 150L260 150L261.3 150L262.6 150L263.9 150L265.2 150L266.5 150L267.8 150L269.1 150L270.4 150L271.7 150L273 150L274.3 150L275.6 150L276.9 150L278.2 150L279.5 150L280.8 150L282.1 150L283.4 150L284.7 150L286 150L287.3 150L288.6 150L289.9 150L291.2 150L292.5 150L293.8 150L295.1 150L296.4 150L297.7 150L299 150L300.3 150L301.6 150L302.9 150L304.2 150L305.5 150L306.8 150L308.1 150L309.4 150L310.7 150L312 150L313.3 150L314.6 150L315.9 150L317.2 150L318.5 150L319.8 150L321.1 150L322.4 150L323.7 150L325 150L326.3 150L327.5 150L328.8 150L330.1 150L331.4 150L332.7 150L334 150L335.3 150L336.6 150L337.9 150L339.2 150L340.5 150L341.8 150L343.1 150L344.4 150L345.7 150L347 150L348.3 150L349.6 150L350.9 150L352.2 150L353.5 150L354.8 150L356.1 150L357.4 150L358.7 150L360 150L361.3 150L362.6 150L363.9 150L365.2 150L366.5 150L367.8 150L369.1 150L370.4 150L371.7 150L373 150L374.3 150L375.6 150L376.9 150L378.2 150L379.5 150L380.8 150L382.1 150L383.4 150L384.7 150L386 150L387.3 150L388.6 150L389.9 150L391.2 150L392.5 150L393.8 150L395.1 150L396.4 150L397.7 150L399 150L400.3 150L401.6 150L402.9 150L404.2 150L405.5 150L406.8 150L408.1 150L409.4 150L410.7 150L412 150L413.3 150L414.6 150L415.9 150"/>
<circle class="point-key" data-id="O" cx="260" cy="240" r="4.6"/>
<circle class="point" data-id="A" cx="104.1" cy="150" r="4.6"/>
<circle class="point" data-id="B" cx="415.9" cy="150" r="4.6"/>
<circle class="point" data-id="M" cx="260" cy="150" r="4.6"/>
<text class="label label-sm" x="96.1" y="166" text-anchor="end">A</text>
<text class="label label-sm" x="423.9" y="166" text-anchor="start">B</text>
<text class="label label-sm" x="268" y="256" text-anchor="start">O</text>
<text class="label label-sm" x="268" y="144" text-anchor="start">M</text>
<text class="label label-sm" x="182" y="198" text-anchor="end">r = 6</text>
<text class="label label-sm" x="266" y="199" text-anchor="start">OM = 3</text>
<text class="label label-sm label-work" x="260" y="102" text-anchor="middle">segment</text>
<text class="label label-sm label-work" x="405.9" y="142" text-anchor="end">chord = 6√3</text>
</g>
</svg>
<figcaption><strong>Halve the isosceles triangle.</strong> The perpendicular OM bisects the angle and the chord: AM = r sin(θ/2) = 3√3, OM = r cos(θ/2) = 3. So the chord is 2r sin(θ/2) = 6√3 and the triangle's area is ½r² sin θ = 9√3. Segment area = ½r²(θ − sin θ) = 18(2π/3 − √3/2).</figcaption>
</figure>

### Step 7 — Area and perimeter of a segment

A **segment** is the region *between a chord and the arc it cuts off* — i.e. the sector with the triangle removed:
$$\text{Area of segment} = \text{Area of sector} - \text{Area of triangle} = \frac12r^2\theta-\frac12r^2\sin\theta = \frac12r^2(\theta-\sin\theta)$$

The segment's boundary is the **arc plus the chord** (not the two radii — those are inside the sector, not the segment):
$$\text{Perimeter of segment} = r\theta + 2r\sin\left(\frac\theta2\right)$$

<figure class="graph" id="fig-cm-segment">
<svg viewBox="0 0 460 420" width="100%" role="img" aria-label="A circle of radius 8 with centre O and a right angle at O between OA and OB. The chord AB cuts off a shaded segment between the chord and the arc; the right-angled triangle OAB is the unshaded part of the sector.">
<g class="panel" data-frame="-2 10 -2 10 50 30 360 360">
<path class="axis" d="M50 330H410"/>
<path class="axis" d="M110 390V30"/>
<path class="axis-head" d="M417 330L407 325.5L407 334.5Z"/>
<path class="axis-head" d="M110 23L105.5 33L114.5 33Z"/>
<text class="label label-sm" x="414" y="350" text-anchor="end">x</text>
<text class="label label-sm" x="120" y="34">y</text>
<path class="tick" d="M350 326.5V333.5"/>
<text class="tick-num" x="350" y="348" text-anchor="middle">8</text>
<path class="tick" d="M106.5 90H113.5"/>
<text class="tick-num" x="99" y="94" text-anchor="end">8</text>
<text class="tick-num" x="102" y="347" text-anchor="end">0</text>
<polygon class="shade" points="350.0,330.0 350.0,326.9 349.9,323.7 349.8,320.6 349.7,317.4 349.5,314.3 349.3,311.2 349.0,308.0 348.7,304.9 348.3,301.8 347.9,298.7 347.5,295.6 347.0,292.5 346.5,289.4 346.0,286.3 345.4,283.2 344.8,280.1 344.1,277.0 343.4,274.0 342.6,270.9 341.8,267.9 341.0,264.9 340.1,261.8 339.2,258.8 338.3,255.8 337.3,252.9 336.2,249.9 335.2,246.9 334.1,244.0 332.9,241.1 331.7,238.2 330.5,235.3 329.3,232.4 328.0,229.5 326.6,226.7 325.2,223.9 323.8,221.0 322.4,218.3 320.9,215.5 319.4,212.7 317.8,210.0 316.3,207.3 314.6,204.6 313.0,201.9 311.3,199.3 309.6,196.7 307.8,194.1 306.0,191.5 304.2,188.9 302.3,186.4 300.4,183.9 298.5,181.4 296.5,179.0 294.5,176.5 292.5,174.1 290.4,171.8 288.4,169.4 286.2,167.1 284.1,164.8 281.9,162.5 279.7,160.3 277.5,158.1 275.2,155.9 272.9,153.8 270.6,151.6 268.2,149.6 265.9,147.5 263.5,145.5 261.0,143.5 258.6,141.5 256.1,139.6 253.6,137.7 251.1,135.8 248.5,134.0 245.9,132.2 243.3,130.4 240.7,128.7 238.1,127.0 235.4,125.4 232.7,123.7 230.0,122.2 227.3,120.6 224.5,119.1 221.7,117.6 219.0,116.2 216.1,114.8 213.3,113.4 210.5,112.0 207.6,110.7 204.7,109.5 201.8,108.3 198.9,107.1 196.0,105.9 193.1,104.8 190.1,103.8 187.1,102.7 184.2,101.7 181.2,100.8 178.2,99.9 175.1,99.0 172.1,98.2 169.1,97.4 166.0,96.6 163.0,95.9 159.9,95.2 156.8,94.6 153.7,94.0 150.6,93.5 147.5,93.0 144.4,92.5 141.3,92.1 138.2,91.7 135.1,91.3 132.0,91.0 128.8,90.7 125.7,90.5 122.6,90.3 119.4,90.2 116.3,90.1 113.1,90.0 110.0,90.0"/>
<path class="dim" d="M110 330L350 330"/>
<path class="dim" d="M110 330L110 90"/>
<path class="curve" data-fn="circ:0,0,64" d="M350 330L350 326.9L349.9 323.7L349.8 320.6L349.7 317.4L349.5 314.3L349.3 311.2L349 308L348.7 304.9L348.3 301.8L347.9 298.7L347.5 295.6L347 292.5L346.5 289.4L346 286.3L345.4 283.2L344.8 280.1L344.1 277L343.4 274L342.6 270.9L341.8 267.9L341 264.9L340.1 261.8L339.2 258.8L338.3 255.8L337.3 252.9L336.2 249.9L335.2 246.9L334.1 244L332.9 241.1L331.7 238.2L330.5 235.3L329.3 232.4L328 229.5L326.6 226.7L325.2 223.9L323.8 221L322.4 218.3L320.9 215.5L319.4 212.7L317.8 210L316.3 207.3L314.6 204.6L313 201.9L311.3 199.3L309.6 196.7L307.8 194.1L306 191.5L304.2 188.9L302.3 186.4L300.4 183.9L298.5 181.4L296.5 179L294.5 176.5L292.5 174.1L290.4 171.8L288.4 169.4L286.2 167.1L284.1 164.8L281.9 162.5L279.7 160.3L277.5 158.1L275.2 155.9L272.9 153.8L270.6 151.6L268.2 149.6L265.9 147.5L263.5 145.5L261 143.5L258.6 141.5L256.1 139.6L253.6 137.7L251.1 135.8L248.5 134L245.9 132.2L243.3 130.4L240.7 128.7L238.1 127L235.4 125.4L232.7 123.7L230 122.2L227.3 120.6L224.5 119.1L221.7 117.6L219 116.2L216.1 114.8L213.3 113.4L210.5 112L207.6 110.7L204.7 109.5L201.8 108.3L198.9 107.1L196 105.9L193.1 104.8L190.1 103.8L187.1 102.7L184.2 101.7L181.2 100.8L178.2 99.9L175.1 99L172.1 98.2L169.1 97.4L166 96.6L163 95.9L159.9 95.2L156.8 94.6L153.7 94L150.6 93.5L147.5 93L144.4 92.5L141.3 92.1L138.2 91.7L135.1 91.3L132 91L128.8 90.7L125.7 90.5L122.6 90.3L119.4 90.2L116.3 90.1L113.1 90L110 90"/>
<path class="curve-2" data-fn="line:-1,8" d="M110 90L111 91L112 92L113 93L114 94L115 95L116 96L117 97L118 98L119 99L120 100L121 101L122 102L123 103L124 104L125 105L126 106L127 107L128 108L129 109L130 110L131 111L132 112L133 113L134 114L135 115L136 116L137 117L138 118L139 119L140 120L141 121L142 122L143 123L144 124L145 125L146 126L147 127L148 128L149 129L150 130L151 131L152 132L153 133L154 134L155 135L156 136L157 137L158 138L159 139L160 140L161 141L162 142L163 143L164 144L165 145L166 146L167 147L168 148L169 149L170 150L171 151L172 152L173 153L174 154L175 155L176 156L177 157L178 158L179 159L180 160L181 161L182 162L183 163L184 164L185 165L186 166L187 167L188 168L189 169L190 170L191 171L192 172L193 173L194 174L195 175L196 176L197 177L198 178L199 179L200 180L201 181L202 182L203 183L204 184L205 185L206 186L207 187L208 188L209 189L210 190L211 191L212 192L213 193L214 194L215 195L216 196L217 197L218 198L219 199L220 200L221 201L222 202L223 203L224 204L225 205L226 206L227 207L228 208L229 209L230 210L231 211L232 212L233 213L234 214L235 215L236 216L237 217L238 218L239 219L240 220L241 221L242 222L243 223L244 224L245 225L246 226L247 227L248 228L249 229L250 230L251 231L252 232L253 233L254 234L255 235L256 236L257 237L258 238L259 239L260 240L261 241L262 242L263 243L264 244L265 245L266 246L267 247L268 248L269 249L270 250L271 251L272 252L273 253L274 254L275 255L276 256L277 257L278 258L279 259L280 260L281 261L282 262L283 263L284 264L285 265L286 266L287 267L288 268L289 269L290 270L291 271L292 272L293 273L294 274L295 275L296 276L297 277L298 278L299 279L300 280L301 281L302 282L303 283L304 284L305 285L306 286L307 287L308 288L309 289L310 290L311 291L312 292L313 293L314 294L315 295L316 296L317 297L318 298L319 299L320 300L321 301L322 302L323 303L324 304L325 305L326 306L327 307L328 308L329 309L330 310L331 311L332 312L333 313L334 314L335 315L336 316L337 317L338 318L339 319L340 320L341 321L342 322L343 323L344 324L345 325L346 326L347 327L348 328L349 329L350 330"/>
<circle class="point-key" data-id="O" cx="110" cy="330" r="4.6"/>
<circle class="point" data-id="A" cx="350" cy="330" r="4.6"/>
<circle class="point" data-id="B" cx="110" cy="90" r="4.6"/>
<text class="label label-sm" x="230" y="348" text-anchor="middle">r = 8</text>
<text class="label label-sm label-work" x="222" y="228" text-anchor="end">chord = 8√2</text>
<text class="label label-sm" x="146" y="294" text-anchor="start">triangle 32</text>
<text class="label label-sm label-work" x="277" y="146" text-anchor="start">segment</text>
</g>
</svg>
<figcaption><strong>Segment = sector − triangle.</strong> r = 8, θ = π/2: sector ½r²θ = 16π, triangle ½r² sin θ = 32, so the segment is 16π − 32 ≈ 18.27. Its perimeter is the arc 4π plus the chord 2r sin(θ/2) = 8√2.</figcaption>
</figure>

### Step 8 — Composite shapes

Real questions dress this up as an irregular figure: two sectors sharing a centre, a sector with a triangle attached outside it, a segment cut from a bigger shape. The strategy is always the same:
1. **Identify the separate pieces** (sectors, triangles, segments) that make up the shape.
2. Find each piece's area (or perimeter contribution) **separately**, using Steps 3–7.
3. **Add or subtract** the pieces to match what the question asks for — read carefully whether it wants the shape made by *combining* pieces or the region *left over* after removing one from another.

**A recurring real-exam construction worth recognising on sight:** a sector $OAB$ (radius $r$, angle $\theta$ at $O$) combined with a right-angled triangle built on one of its radii. If a perpendicular is dropped from $B$ onto the line through $O$ and $A$ (or a line through $O$ perpendicular to $OA$), meeting it at some point $C$, then $OB=r$ becomes the **hypotenuse** of right-angled triangle $OCB$, and whatever angle sits between $OB$ and that line — call it $\varphi$ — instantly gives both legs: $OC=r\cos\varphi$ and $CB=r\sin\varphi$. No extra construction needed once you spot it — see Verified questions R4–R5 below, where this exact pattern appears twice with two different figures.

**Annular sectors (a piece of a ring).** Two arcs share a centre, radii $R>r$, angle $\theta$. Area = big sector − small sector $=\tfrac12\theta(R^2-r^2)$. The perimeter has **four** parts: both arcs $\theta R+\theta r$, and the two straight edges, each of length $R-r$ (not $R$). Example: $R=9$, $r=5$, $\theta=\dfrac\pi3$: area $=\tfrac12\times\dfrac\pi3\times56=\dfrac{28\pi}3\approx29.3$; perimeter $=\dfrac{14\pi}3+2\times4=\dfrac{14\pi}3+8\approx22.7$.

**A triangle with an internal arc.** When an arc is drawn about a vertex of a triangle, the shaded region is *triangle − sector*, and its boundary uses only what is left of the sides. Example: equilateral triangle $ABC$ of side $8$, arc $DE$ of radius $5$ centred at $A$ (so $D$ on $AB$, $E$ on $AC$, angle $\dfrac\pi3$). Area $=\tfrac12\times8^2\sin\dfrac\pi3-\tfrac12\times5^2\times\dfrac\pi3=16\sqrt3-\dfrac{25\pi}6\approx14.6$. Perimeter of the shaded region $=BD+CE+BC+\text{arc }DE=3+3+8+\dfrac{5\pi}3\approx19.2$.

**A region bounded by two arcs.** Join the two intersection points: the region is two *equal* segments back to back (if the radii are equal), so find the angle at each centre first. Example: two circles of radius $5$ with centres $6$ apart meet at $P(3,4)$ and $Q(3,-4)$ (a 3–4–5 triangle). Half the angle at each centre is $\alpha$ with $\cos\alpha=\dfrac35$, so $\alpha=0.927$ and the angle at each centre is $2\alpha=1.855$. Area $=2\times\tfrac12r^2(2\alpha-\sin2\alpha)=25(1.855-0.96)\approx22.4$ (using $\sin2\alpha=\dfrac{24}{25}$); perimeter $=2\times r\times2\alpha\approx18.5$. For unequal radii, the two segments use different radii and different angles.

**Reconstructing $r$ and $\theta$ from given measurements.** Write each given fact as an equation in $r$ and $\theta$, eliminate $\theta$ using $r\theta$ (the arc), and solve a quadratic in $r$. Example: a sector has perimeter $20$ cm and area $25$ cm². Then $2r+r\theta=20$ gives $r\theta=20-2r$, so $A=\tfrac12r(r\theta)=10r-r^2=25$, i.e. $(r-5)^2=0$: $r=5$, $\theta=2$ rad. (For area $24$ there are two sectors, $r=4,\ \theta=3$ and $r=6,\ \theta=\tfrac43$.) Always check that $\theta$ is positive and, for a sector inside a circle, below $2\pi$.

<figure class="graph" id="fig-cm-annular">
<svg viewBox="0 0 460 400" width="100%" role="img" aria-label="A shaded piece of a ring between two arcs with the same centre O. The outer arc AB has radius 9, the inner arc CD has radius 5, and the angle at O is pi over 3. The two straight edges AC and BD are each 4 long.">
<g class="panel" data-frame="-1 11 -1 10 50 30 360 330">
<path class="axis" d="M50 330H410"/>
<path class="axis" d="M80 360V30"/>
<path class="axis-head" d="M417 330L407 325.5L407 334.5Z"/>
<path class="axis-head" d="M80 23L75.5 33L84.5 33Z"/>
<text class="label label-sm" x="414" y="350" text-anchor="end">x</text>
<text class="label label-sm" x="90" y="34">y</text>
<path class="tick" d="M230 326.5V333.5"/>
<text class="tick-num" x="230" y="348" text-anchor="middle">5</text>
<path class="tick" d="M350 326.5V333.5"/>
<text class="tick-num" x="350" y="348" text-anchor="middle">9</text>
<text class="tick-num" x="72" y="347" text-anchor="end">0</text>
<polygon class="shade" points="350.0,330.0 350.0,327.6 350.0,325.3 349.9,322.9 349.8,320.6 349.7,318.2 349.6,315.9 349.5,313.5 349.3,311.2 349.2,308.8 349.0,306.5 348.8,304.1 348.5,301.8 348.3,299.4 348.0,297.1 347.7,294.8 347.4,292.4 347.0,290.1 346.7,287.8 346.3,285.4 345.9,283.1 345.5,280.8 345.0,278.5 344.6,276.2 344.1,273.9 343.6,271.6 343.1,269.3 342.5,267.0 342.0,264.7 341.4,262.4 340.8,260.1 340.2,257.8 339.5,255.6 338.9,253.3 338.2,251.1 337.5,248.8 336.8,246.6 336.0,244.3 335.3,242.1 334.5,239.9 333.7,237.7 332.9,235.4 332.1,233.2 331.2,231.0 330.3,228.9 329.4,226.7 328.5,224.5 327.6,222.3 326.7,220.2 325.7,218.0 324.7,215.9 323.7,213.8 322.7,211.6 321.6,209.5 320.6,207.4 319.5,205.3 318.4,203.2 317.3,201.2 316.1,199.1 315.0,197.0 313.8,195.0 312.6,193.0 311.4,190.9 310.2,188.9 309.0,186.9 307.7,184.9 306.4,182.9 305.1,181.0 303.8,179.0 302.5,177.1 301.2,175.1 299.8,173.2 298.4,171.3 297.0,169.4 295.6,167.5 294.2,165.6 292.8,163.8 291.3,161.9 289.8,160.1 288.3,158.3 286.8,156.4 285.3,154.6 283.8,152.9 282.2,151.1 280.6,149.3 279.1,147.6 277.5,145.9 275.9,144.1 274.2,142.4 272.6,140.8 270.9,139.1 269.2,137.4 267.6,135.8 265.9,134.1 264.1,132.5 262.4,130.9 260.7,129.4 258.9,127.8 257.1,126.2 255.4,124.7 253.6,123.2 251.7,121.7 249.9,120.2 248.1,118.7 246.2,117.2 244.4,115.8 242.5,114.4 240.6,113.0 238.7,111.6 236.8,110.2 234.9,108.8 232.9,107.5 231.0,106.2 229.0,104.9 227.1,103.6 225.1,102.3 223.1,101.0 221.1,99.8 219.1,98.6 217.0,97.4 215.0,96.2 155.0,200.1 156.1,200.8 157.3,201.4 158.4,202.1 159.5,202.8 160.6,203.5 161.7,204.2 162.8,204.9 163.9,205.6 165.0,206.4 166.0,207.1 167.1,207.9 168.2,208.6 169.2,209.4 170.3,210.2 171.3,211.0 172.3,211.8 173.4,212.6 174.4,213.4 175.4,214.3 176.4,215.1 177.4,215.9 178.4,216.8 179.4,217.7 180.4,218.5 181.3,219.4 182.3,220.3 183.3,221.2 184.2,222.1 185.1,223.0 186.1,223.9 187.0,224.9 187.9,225.8 188.8,226.7 189.7,227.7 190.6,228.7 191.5,229.6 192.3,230.6 193.2,231.6 194.1,232.6 194.9,233.6 195.7,234.6 196.6,235.6 197.4,236.6 198.2,237.7 199.0,238.7 199.8,239.7 200.6,240.8 201.4,241.8 202.1,242.9 202.9,244.0 203.6,245.0 204.4,246.1 205.1,247.2 205.8,248.3 206.5,249.4 207.2,250.5 207.9,251.6 208.6,252.7 209.2,253.9 209.9,255.0 210.6,256.1 211.2,257.3 211.8,258.4 212.4,259.6 213.1,260.7 213.7,261.9 214.2,263.1 214.8,264.2 215.4,265.4 215.9,266.6 216.5,267.8 217.0,269.0 217.6,270.2 218.1,271.4 218.6,272.6 219.1,273.8 219.6,275.0 220.0,276.2 220.5,277.5 221.0,278.7 221.4,279.9 221.8,281.2 222.2,282.4 222.7,283.6 223.1,284.9 223.4,286.1 223.8,287.4 224.2,288.7 224.5,289.9 224.9,291.2 225.2,292.4 225.5,293.7 225.9,295.0 226.2,296.3 226.4,297.5 226.7,298.8 227.0,300.1 227.2,301.4 227.5,302.7 227.7,304.0 227.9,305.2 228.2,306.5 228.4,307.8 228.5,309.1 228.7,310.4 228.9,311.7 229.0,313.0 229.2,314.3 229.3,315.6 229.4,316.9 229.5,318.2 229.6,319.5 229.7,320.8 229.8,322.1 229.9,323.5 229.9,324.8 229.9,326.1 230.0,327.4 230.0,328.7 230.0,330.0"/>
<path class="dim" d="M80 330L230 330"/>
<path class="dim" d="M80 330L155 200.1"/>
<path class="dim" d="M230 330L350 330"/>
<path class="dim" d="M155 200.1L215 96.2"/>
<path class="curve" data-fn="circ:0,0,81" d="M350 330L350 327.6L350 325.3L349.9 322.9L349.8 320.6L349.7 318.2L349.6 315.9L349.5 313.5L349.3 311.2L349.2 308.8L349 306.5L348.8 304.1L348.5 301.8L348.3 299.4L348 297.1L347.7 294.8L347.4 292.4L347 290.1L346.7 287.8L346.3 285.4L345.9 283.1L345.5 280.8L345 278.5L344.6 276.2L344.1 273.9L343.6 271.6L343.1 269.3L342.5 267L342 264.7L341.4 262.4L340.8 260.1L340.2 257.8L339.5 255.6L338.9 253.3L338.2 251.1L337.5 248.8L336.8 246.6L336 244.3L335.3 242.1L334.5 239.9L333.7 237.7L332.9 235.4L332.1 233.2L331.2 231L330.3 228.9L329.4 226.7L328.5 224.5L327.6 222.3L326.7 220.2L325.7 218L324.7 215.9L323.7 213.8L322.7 211.6L321.6 209.5L320.6 207.4L319.5 205.3L318.4 203.2L317.3 201.2L316.1 199.1L315 197L313.8 195L312.6 193L311.4 190.9L310.2 188.9L309 186.9L307.7 184.9L306.4 182.9L305.1 181L303.8 179L302.5 177.1L301.2 175.1L299.8 173.2L298.4 171.3L297 169.4L295.6 167.5L294.2 165.6L292.8 163.8L291.3 161.9L289.8 160.1L288.3 158.3L286.8 156.4L285.3 154.6L283.8 152.9L282.2 151.1L280.6 149.3L279.1 147.6L277.5 145.9L275.9 144.1L274.2 142.4L272.6 140.8L270.9 139.1L269.2 137.4L267.6 135.8L265.9 134.1L264.1 132.5L262.4 130.9L260.7 129.4L258.9 127.8L257.1 126.2L255.4 124.7L253.6 123.2L251.7 121.7L249.9 120.2L248.1 118.7L246.2 117.2L244.4 115.8L242.5 114.4L240.6 113L238.7 111.6L236.8 110.2L234.9 108.8L232.9 107.5L231 106.2L229 104.9L227.1 103.6L225.1 102.3L223.1 101L221.1 99.8L219.1 98.6L217 97.4L215 96.2"/>
<path class="curve-2" data-fn="circ:0,0,25" d="M230 330L230 328.7L230 327.4L229.9 326.1L229.9 324.8L229.9 323.5L229.8 322.1L229.7 320.8L229.6 319.5L229.5 318.2L229.4 316.9L229.3 315.6L229.2 314.3L229 313L228.9 311.7L228.7 310.4L228.5 309.1L228.4 307.8L228.2 306.5L227.9 305.2L227.7 304L227.5 302.7L227.2 301.4L227 300.1L226.7 298.8L226.4 297.5L226.2 296.3L225.9 295L225.5 293.7L225.2 292.4L224.9 291.2L224.5 289.9L224.2 288.7L223.8 287.4L223.4 286.1L223.1 284.9L222.7 283.6L222.2 282.4L221.8 281.2L221.4 279.9L221 278.7L220.5 277.5L220 276.2L219.6 275L219.1 273.8L218.6 272.6L218.1 271.4L217.6 270.2L217 269L216.5 267.8L215.9 266.6L215.4 265.4L214.8 264.2L214.2 263.1L213.7 261.9L213.1 260.7L212.4 259.6L211.8 258.4L211.2 257.3L210.6 256.1L209.9 255L209.2 253.9L208.6 252.7L207.9 251.6L207.2 250.5L206.5 249.4L205.8 248.3L205.1 247.2L204.4 246.1L203.6 245L202.9 244L202.1 242.9L201.4 241.8L200.6 240.8L199.8 239.7L199 238.7L198.2 237.7L197.4 236.6L196.6 235.6L195.7 234.6L194.9 233.6L194.1 232.6L193.2 231.6L192.3 230.6L191.5 229.6L190.6 228.7L189.7 227.7L188.8 226.7L187.9 225.8L187 224.9L186.1 223.9L185.1 223L184.2 222.1L183.3 221.2L182.3 220.3L181.3 219.4L180.4 218.5L179.4 217.7L178.4 216.8L177.4 215.9L176.4 215.1L175.4 214.3L174.4 213.4L173.4 212.6L172.3 211.8L171.3 211L170.3 210.2L169.2 209.4L168.2 208.6L167.1 207.9L166 207.1L165 206.4L163.9 205.6L162.8 204.9L161.7 204.2L160.6 203.5L159.5 202.8L158.4 202.1L157.3 201.4L156.1 200.8L155 200.1"/>
<circle class="point-key" data-id="O" cx="80" cy="330" r="4.6"/>
<circle class="point" data-id="A" cx="350" cy="330" r="4.6"/>
<circle class="point" data-id="B" cx="215" cy="96.2" r="4.6"/>
<circle class="point" data-id="C" cx="230" cy="330" r="4.6"/>
<circle class="point" data-id="D" cx="155" cy="200.1" r="4.6"/>
<text class="label label-sm" x="290" y="348" text-anchor="middle">4</text>
<text class="label label-sm" x="358" y="346" text-anchor="start">A</text>
<text class="label label-sm" x="230" y="348" text-anchor="middle">C</text>
<text class="label label-sm" x="221" y="92.2" text-anchor="start">B</text>
<text class="label label-sm" x="147" y="204.1" text-anchor="end">D</text>
<text class="label label-sm" x="72" y="346" text-anchor="end">O</text>
<text class="label label-sm label-work" x="266" y="258" text-anchor="middle">ring piece</text>
<text class="label label-sm" x="128" y="315" text-anchor="start">θ = π/3</text>
</g>
</svg>
<figcaption><strong>Annular sector = big sector − small sector.</strong> Area = ½θ(R² − r²) = ½ × π/3 × 56 = 28π/3 ≈ 29.3. Perimeter = both arcs + both straight edges = θ(R + r) + 2(R − r) = 14π/3 + 8 ≈ 22.7. The straight edges are R − r = 4, not R.</figcaption>
</figure>

<figure class="graph" id="fig-cm-triangle-arc">
<svg viewBox="0 0 480 400" width="100%" role="img" aria-label="An equilateral triangle ABC of side 8 with an arc DE of radius 5 drawn about the corner A, meeting AB at D and AC at E. The region between the arc and the opposite side BC is shaded.">
<g class="panel" data-frame="-1 10 -1 9 50 30 363 330">
<path class="axis" d="M50 327H413"/>
<path class="axis" d="M83 360V30"/>
<path class="axis-head" d="M420 327L410 322.5L410 331.5Z"/>
<path class="axis-head" d="M83 23L78.5 33L87.5 33Z"/>
<text class="label label-sm" x="417" y="347" text-anchor="end">x</text>
<text class="label label-sm" x="93" y="34">y</text>
<path class="tick" d="M248 323.5V330.5"/>
<text class="tick-num" x="248" y="345" text-anchor="middle">5</text>
<path class="tick" d="M347 323.5V330.5"/>
<text class="tick-num" x="347" y="345" text-anchor="middle">8</text>
<text class="tick-num" x="75" y="344" text-anchor="end">0</text>
<polygon class="shade" points="347.0,327.0 215.0,98.4 165.5,184.1 166.7,184.8 168.0,185.6 169.2,186.3 170.4,187.1 171.7,187.8 172.9,188.6 174.1,189.4 175.3,190.2 176.5,191.0 177.6,191.8 178.8,192.7 180.0,193.5 181.1,194.4 182.3,195.2 183.4,196.1 184.6,197.0 185.7,197.9 186.8,198.8 188.0,199.7 189.1,200.6 190.2,201.5 191.2,202.5 192.3,203.4 193.4,204.4 194.5,205.3 195.5,206.3 196.6,207.3 197.6,208.3 198.7,209.3 199.7,210.3 200.7,211.3 201.7,212.4 202.7,213.4 203.7,214.5 204.7,215.5 205.6,216.6 206.6,217.7 207.5,218.8 208.5,219.8 209.4,220.9 210.3,222.0 211.2,223.2 212.1,224.3 213.0,225.4 213.9,226.6 214.8,227.7 215.6,228.9 216.5,230.0 217.3,231.2 218.2,232.4 219.0,233.5 219.8,234.7 220.6,235.9 221.4,237.1 222.2,238.3 222.9,239.6 223.7,240.8 224.4,242.0 225.2,243.3 225.9,244.5 226.6,245.8 227.3,247.0 228.0,248.3 228.7,249.5 229.4,250.8 230.0,252.1 230.7,253.4 231.3,254.7 231.9,256.0 232.5,257.3 233.1,258.6 233.7,259.9 234.3,261.2 234.9,262.5 235.4,263.9 236.0,265.2 236.5,266.5 237.0,267.9 237.6,269.2 238.0,270.6 238.5,271.9 239.0,273.3 239.5,274.6 239.9,276.0 240.4,277.4 240.8,278.8 241.2,280.1 241.6,281.5 242.0,282.9 242.4,284.3 242.7,285.7 243.1,287.1 243.4,288.5 243.8,289.9 244.1,291.3 244.4,292.7 244.7,294.1 245.0,295.5 245.2,296.9 245.5,298.3 245.7,299.8 246.0,301.2 246.2,302.6 246.4,304.0 246.6,305.5 246.8,306.9 246.9,308.3 247.1,309.8 247.2,311.2 247.4,312.6 247.5,314.1 247.6,315.5 247.7,316.9 247.8,318.4 247.8,319.8 247.9,321.2 247.9,322.7 248.0,324.1 248.0,325.6 248.0,327.0"/>
<path class="dim" d="M83 327L347 327"/>
<path class="dim" d="M83 327L215 98.4"/>
<path class="dim" d="M347 327L215 98.4"/>
<path class="curve-2" data-fn="circ:0,0,25" d="M248 327L248 325.6L248 324.1L247.9 322.7L247.9 321.2L247.8 319.8L247.8 318.4L247.7 316.9L247.6 315.5L247.5 314.1L247.4 312.6L247.2 311.2L247.1 309.8L246.9 308.3L246.8 306.9L246.6 305.5L246.4 304L246.2 302.6L246 301.2L245.7 299.8L245.5 298.3L245.2 296.9L245 295.5L244.7 294.1L244.4 292.7L244.1 291.3L243.8 289.9L243.4 288.5L243.1 287.1L242.7 285.7L242.4 284.3L242 282.9L241.6 281.5L241.2 280.1L240.8 278.8L240.4 277.4L239.9 276L239.5 274.6L239 273.3L238.5 271.9L238 270.6L237.6 269.2L237 267.9L236.5 266.5L236 265.2L235.4 263.9L234.9 262.5L234.3 261.2L233.7 259.9L233.1 258.6L232.5 257.3L231.9 256L231.3 254.7L230.7 253.4L230 252.1L229.4 250.8L228.7 249.5L228 248.3L227.3 247L226.6 245.8L225.9 244.5L225.2 243.3L224.4 242L223.7 240.8L222.9 239.6L222.2 238.3L221.4 237.1L220.6 235.9L219.8 234.7L219 233.5L218.2 232.4L217.3 231.2L216.5 230L215.6 228.9L214.8 227.7L213.9 226.6L213 225.4L212.1 224.3L211.2 223.2L210.3 222L209.4 220.9L208.5 219.8L207.5 218.8L206.6 217.7L205.6 216.6L204.7 215.5L203.7 214.5L202.7 213.4L201.7 212.4L200.7 211.3L199.7 210.3L198.7 209.3L197.6 208.3L196.6 207.3L195.5 206.3L194.5 205.3L193.4 204.4L192.3 203.4L191.2 202.5L190.2 201.5L189.1 200.6L188 199.7L186.8 198.8L185.7 197.9L184.6 197L183.4 196.1L182.3 195.2L181.1 194.4L180 193.5L178.8 192.7L177.6 191.8L176.5 191L175.3 190.2L174.1 189.4L172.9 188.6L171.7 187.8L170.4 187.1L169.2 186.3L168 185.6L166.7 184.8L165.5 184.1"/>
<circle class="point-key" data-id="A" cx="83" cy="327" r="4.6"/>
<circle class="point" data-id="B" cx="347" cy="327" r="4.6"/>
<circle class="point" data-id="C" cx="215" cy="98.4" r="4.6"/>
<circle class="point" data-id="D" cx="248" cy="327" r="4.6"/>
<circle class="point" data-id="E" cx="165.5" cy="184.1" r="4.6"/>
<text class="label label-sm" x="75" y="343" text-anchor="end">A</text>
<text class="label label-sm" x="355" y="343" text-anchor="start">B</text>
<text class="label label-sm" x="223" y="92.4" text-anchor="start">C</text>
<text class="label label-sm" x="248" y="345" text-anchor="middle">D</text>
<text class="label label-sm" x="157.5" y="188.1" text-anchor="end">E</text>
<text class="label label-sm" x="122.6" y="310.5" text-anchor="start">60°</text>
<text class="label label-sm label-work" x="281" y="254.4" text-anchor="start">shaded</text>
<text class="label label-sm" x="297.5" y="175.2" text-anchor="start">side 8</text>
</g>
</svg>
<figcaption><strong>Triangle with an internal arc.</strong> Shaded area = triangle − sector = ½ × 8² × sin 60° − ½ × 5² × π/3 = 16√3 − 25π/6 ≈ 14.6. Its perimeter is BD + CE + BC + arc DE = 3 + 3 + 8 + 5π/3 = 14 + 5π/3 ≈ 19.2: only the <em>leftover</em> parts of the sides (8 − 5), plus the arc.</figcaption>
</figure>

<figure class="graph" id="fig-cm-two-arcs">
<svg viewBox="0 0 540 390" width="100%" role="img" aria-label="Two circles of radius 5, one centred at O1 (0, 0) and one at O2 (6, 0), overlap in a shaded lens-shaped region. They meet at P(3, 4) and Q(3, minus 4); dashed radii join each centre to P and Q.">
<g class="panel" data-frame="-6 12 -6 6 40 30 450 300">
<path class="axis" d="M40 180H490"/>
<path class="axis" d="M190 330V30"/>
<path class="axis-head" d="M497 180L487 175.5L487 184.5Z"/>
<path class="axis-head" d="M190 23L185.5 33L194.5 33Z"/>
<text class="label label-sm" x="494" y="200" text-anchor="end">x</text>
<text class="label label-sm" x="200" y="34">y</text>
<path class="tick" d="M215 176.5V183.5"/>
<text class="tick-num" x="215" y="198" text-anchor="middle">1</text>
<path class="tick" d="M315 176.5V183.5"/>
<text class="tick-num" x="315" y="198" text-anchor="middle">5</text>
<path class="tick" d="M340 176.5V183.5"/>
<text class="tick-num" x="340" y="198" text-anchor="middle">6</text>
<text class="tick-num" x="182" y="197" text-anchor="end">0</text>
<polygon class="shade" points="265.0,280.0 266.5,278.8 268.1,277.6 269.6,276.4 271.0,275.2 272.5,273.9 273.9,272.6 275.4,271.3 276.8,270.0 278.1,268.6 279.5,267.3 280.8,265.9 282.2,264.5 283.4,263.0 284.7,261.6 286.0,260.1 287.2,258.6 288.4,257.1 289.6,255.6 290.7,254.0 291.9,252.4 293.0,250.9 294.1,249.3 295.1,247.6 296.1,246.0 297.2,244.4 298.1,242.7 299.1,241.0 300.0,239.3 300.9,237.6 301.8,235.9 302.7,234.2 303.5,232.4 304.3,230.7 305.0,228.9 305.8,227.1 306.5,225.3 307.2,223.5 307.8,221.7 308.5,219.9 309.1,218.0 309.6,216.2 310.2,214.3 310.7,212.5 311.2,210.6 311.7,208.7 312.1,206.8 312.5,204.9 312.9,203.0 313.2,201.1 313.5,199.2 313.8,197.3 314.0,195.4 314.3,193.5 314.5,191.6 314.6,189.6 314.8,187.7 314.9,185.8 314.9,183.9 315.0,181.9 315.0,180.0 315.0,178.1 314.9,176.1 314.9,174.2 314.8,172.3 314.6,170.4 314.5,168.4 314.3,166.5 314.0,164.6 313.8,162.7 313.5,160.8 313.2,158.9 312.9,157.0 312.5,155.1 312.1,153.2 311.7,151.3 311.2,149.4 310.7,147.5 310.2,145.7 309.6,143.8 309.1,142.0 308.5,140.1 307.8,138.3 307.2,136.5 306.5,134.7 305.8,132.9 305.0,131.1 304.3,129.3 303.5,127.6 302.7,125.8 301.8,124.1 300.9,122.4 300.0,120.7 299.1,119.0 298.1,117.3 297.2,115.6 296.1,114.0 295.1,112.4 294.1,110.7 293.0,109.1 291.9,107.6 290.7,106.0 289.6,104.4 288.4,102.9 287.2,101.4 286.0,99.9 284.7,98.4 283.4,97.0 282.2,95.5 280.8,94.1 279.5,92.7 278.1,91.4 276.8,90.0 275.4,88.7 273.9,87.4 272.5,86.1 271.0,84.8 269.6,83.6 268.1,82.4 266.5,81.2 265.0,80.0 265.0,80.0 263.5,81.2 261.9,82.4 260.4,83.6 259.0,84.8 257.5,86.1 256.1,87.4 254.6,88.7 253.2,90.0 251.9,91.4 250.5,92.7 249.2,94.1 247.8,95.5 246.6,97.0 245.3,98.4 244.0,99.9 242.8,101.4 241.6,102.9 240.4,104.4 239.3,106.0 238.1,107.6 237.0,109.1 235.9,110.7 234.9,112.4 233.9,114.0 232.8,115.6 231.9,117.3 230.9,119.0 230.0,120.7 229.1,122.4 228.2,124.1 227.3,125.8 226.5,127.6 225.7,129.3 225.0,131.1 224.2,132.9 223.5,134.7 222.8,136.5 222.2,138.3 221.5,140.1 220.9,142.0 220.4,143.8 219.8,145.7 219.3,147.5 218.8,149.4 218.3,151.3 217.9,153.2 217.5,155.1 217.1,157.0 216.8,158.9 216.5,160.8 216.2,162.7 216.0,164.6 215.7,166.5 215.5,168.4 215.4,170.4 215.2,172.3 215.1,174.2 215.1,176.1 215.0,178.1 215.0,180.0 215.0,181.9 215.1,183.9 215.1,185.8 215.2,187.7 215.4,189.6 215.5,191.6 215.7,193.5 216.0,195.4 216.2,197.3 216.5,199.2 216.8,201.1 217.1,203.0 217.5,204.9 217.9,206.8 218.3,208.7 218.8,210.6 219.3,212.5 219.8,214.3 220.4,216.2 220.9,218.0 221.5,219.9 222.2,221.7 222.8,223.5 223.5,225.3 224.2,227.1 225.0,228.9 225.7,230.7 226.5,232.4 227.3,234.2 228.2,235.9 229.1,237.6 230.0,239.3 230.9,241.0 231.9,242.7 232.8,244.4 233.9,246.0 234.9,247.6 235.9,249.3 237.0,250.9 238.1,252.4 239.3,254.0 240.4,255.6 241.6,257.1 242.8,258.6 244.0,260.1 245.3,261.6 246.6,263.0 247.8,264.5 249.2,265.9 250.5,267.3 251.9,268.6 253.2,270.0 254.6,271.3 256.1,272.6 257.5,273.9 259.0,275.2 260.4,276.4 261.9,277.6 263.5,278.8 265.0,280.0"/>
<path class="curve-3" data-fn="circ:0,0,25" d="M315 180L315 177.8L314.9 175.6L314.8 173.5L314.7 171.3L314.5 169.1L314.3 166.9L314.1 164.8L313.8 162.6L313.5 160.4L313.1 158.3L312.7 156.1L312.3 154L311.8 151.9L311.3 149.8L310.7 147.6L310.2 145.5L309.5 143.5L308.9 141.4L308.2 139.3L307.5 137.2L306.7 135.2L305.9 133.2L305.1 131.2L304.2 129.2L303.3 127.2L302.3 125.2L301.4 123.3L300.4 121.3L299.3 119.4L298.3 117.5L297.1 115.6L296 113.8L294.8 111.9L293.6 110.1L292.4 108.3L291.1 106.5L289.8 104.8L288.5 103L287.1 101.3L285.8 99.7L284.3 98L282.9 96.4L281.4 94.8L279.9 93.2L278.4 91.6L276.8 90.1L275.2 88.6L273.6 87.1L272 85.7L270.3 84.2L268.7 82.9L267 81.5L265.2 80.2L263.5 78.9L261.7 77.6L259.9 76.4L258.1 75.2L256.2 74L254.4 72.9L252.5 71.7L250.6 70.7L248.7 69.6L246.7 68.6L244.8 67.7L242.8 66.7L240.8 65.8L238.8 64.9L236.8 64.1L234.8 63.3L232.8 62.5L230.7 61.8L228.6 61.1L226.5 60.5L224.5 59.8L222.4 59.3L220.2 58.7L218.1 58.2L216 57.7L213.9 57.3L211.7 56.9L209.6 56.5L207.4 56.2L205.2 55.9L203.1 55.7L200.9 55.5L198.7 55.3L196.5 55.2L194.4 55.1L192.2 55L190 55L187.8 55L185.6 55.1L183.5 55.2L181.3 55.3L179.1 55.5L176.9 55.7L174.8 55.9L172.6 56.2L170.4 56.5L168.3 56.9L166.1 57.3L164 57.7L161.9 58.2L159.8 58.7L157.6 59.3L155.5 59.8L153.5 60.5L151.4 61.1L149.3 61.8L147.2 62.5L145.2 63.3L143.2 64.1L141.2 64.9L139.2 65.8L137.2 66.7L135.2 67.7L133.3 68.6L131.3 69.6L129.4 70.7L127.5 71.7L125.6 72.9L123.8 74L121.9 75.2L120.1 76.4L118.3 77.6L116.5 78.9L114.8 80.2L113 81.5L111.3 82.9L109.7 84.2L108 85.7L106.4 87.1L104.8 88.6L103.2 90.1L101.6 91.6L100.1 93.2L98.6 94.8L97.1 96.4L95.7 98L94.2 99.7L92.9 101.3L91.5 103L90.2 104.8L88.9 106.5L87.6 108.3L86.4 110.1L85.2 111.9L84 113.8L82.9 115.6L81.7 117.5L80.7 119.4L79.6 121.3L78.6 123.3L77.7 125.2L76.7 127.2L75.8 129.2L74.9 131.2L74.1 133.2L73.3 135.2L72.5 137.2L71.8 139.3L71.1 141.4L70.5 143.5L69.8 145.5L69.3 147.6L68.7 149.8L68.2 151.9L67.7 154L67.3 156.1L66.9 158.3L66.5 160.4L66.2 162.6L65.9 164.8L65.7 166.9L65.5 169.1L65.3 171.3L65.2 173.5L65.1 175.6L65 177.8L65 180L65 182.2L65.1 184.4L65.2 186.5L65.3 188.7L65.5 190.9L65.7 193.1L65.9 195.2L66.2 197.4L66.5 199.6L66.9 201.7L67.3 203.9L67.7 206L68.2 208.1L68.7 210.2L69.3 212.4L69.8 214.5L70.5 216.5L71.1 218.6L71.8 220.7L72.5 222.8L73.3 224.8L74.1 226.8L74.9 228.8L75.8 230.8L76.7 232.8L77.7 234.8L78.6 236.7L79.6 238.7L80.7 240.6L81.7 242.5L82.9 244.4L84 246.2L85.2 248.1L86.4 249.9L87.6 251.7L88.9 253.5L90.2 255.2L91.5 257L92.9 258.7L94.2 260.3L95.7 262L97.1 263.6L98.6 265.2L100.1 266.8L101.6 268.4L103.2 269.9L104.8 271.4L106.4 272.9L108 274.3L109.7 275.8L111.3 277.1L113 278.5L114.8 279.8L116.5 281.1L118.3 282.4L120.1 283.6L121.9 284.8L123.8 286L125.6 287.1L127.5 288.3L129.4 289.3L131.3 290.4L133.3 291.4L135.2 292.3L137.2 293.3L139.2 294.2L141.2 295.1L143.2 295.9L145.2 296.7L147.2 297.5L149.3 298.2L151.4 298.9L153.5 299.5L155.5 300.2L157.6 300.7L159.8 301.3L161.9 301.8L164 302.3L166.1 302.7L168.3 303.1L170.4 303.5L172.6 303.8L174.8 304.1L176.9 304.3L179.1 304.5L181.3 304.7L183.5 304.8L185.6 304.9L187.8 305L190 305L192.2 305L194.4 304.9L196.5 304.8L198.7 304.7L200.9 304.5L203.1 304.3L205.2 304.1L207.4 303.8L209.6 303.5L211.7 303.1L213.9 302.7L216 302.3L218.1 301.8L220.2 301.3L222.4 300.7L224.5 300.2L226.5 299.5L228.6 298.9L230.7 298.2L232.8 297.5L234.8 296.7L236.8 295.9L238.8 295.1L240.8 294.2L242.8 293.3L244.8 292.3L246.7 291.4L248.7 290.4L250.6 289.3L252.5 288.3L254.4 287.1L256.2 286L258.1 284.8L259.9 283.6L261.7 282.4L263.5 281.1L265.2 279.8L267 278.5L268.7 277.1L270.3 275.8L272 274.3L273.6 272.9L275.2 271.4L276.8 269.9L278.4 268.4L279.9 266.8L281.4 265.2L282.9 263.6L284.3 262L285.8 260.3L287.1 258.7L288.5 257L289.8 255.2L291.1 253.5L292.4 251.7L293.6 249.9L294.8 248.1L296 246.2L297.1 244.4L298.3 242.5L299.3 240.6L300.4 238.7L301.4 236.7L302.3 234.8L303.3 232.8L304.2 230.8L305.1 228.8L305.9 226.8L306.7 224.8L307.5 222.8L308.2 220.7L308.9 218.6L309.5 216.5L310.2 214.5L310.7 212.4L311.3 210.2L311.8 208.1L312.3 206L312.7 203.9L313.1 201.7L313.5 199.6L313.8 197.4L314.1 195.2L314.3 193.1L314.5 190.9L314.7 188.7L314.8 186.5L314.9 184.4L315 182.2L315 180"/>
<path class="curve-3" data-fn="circ:6,0,25" d="M465 180L465 177.8L464.9 175.6L464.8 173.5L464.7 171.3L464.5 169.1L464.3 166.9L464.1 164.8L463.8 162.6L463.5 160.4L463.1 158.3L462.7 156.1L462.3 154L461.8 151.9L461.3 149.8L460.7 147.6L460.2 145.5L459.5 143.5L458.9 141.4L458.2 139.3L457.5 137.2L456.7 135.2L455.9 133.2L455.1 131.2L454.2 129.2L453.3 127.2L452.3 125.2L451.4 123.3L450.4 121.3L449.3 119.4L448.3 117.5L447.1 115.6L446 113.8L444.8 111.9L443.6 110.1L442.4 108.3L441.1 106.5L439.8 104.8L438.5 103L437.1 101.3L435.8 99.7L434.3 98L432.9 96.4L431.4 94.8L429.9 93.2L428.4 91.6L426.8 90.1L425.2 88.6L423.6 87.1L422 85.7L420.3 84.2L418.7 82.9L417 81.5L415.2 80.2L413.5 78.9L411.7 77.6L409.9 76.4L408.1 75.2L406.2 74L404.4 72.9L402.5 71.7L400.6 70.7L398.7 69.6L396.7 68.6L394.8 67.7L392.8 66.7L390.8 65.8L388.8 64.9L386.8 64.1L384.8 63.3L382.8 62.5L380.7 61.8L378.6 61.1L376.5 60.5L374.5 59.8L372.4 59.3L370.2 58.7L368.1 58.2L366 57.7L363.9 57.3L361.7 56.9L359.6 56.5L357.4 56.2L355.2 55.9L353.1 55.7L350.9 55.5L348.7 55.3L346.5 55.2L344.4 55.1L342.2 55L340 55L337.8 55L335.6 55.1L333.5 55.2L331.3 55.3L329.1 55.5L326.9 55.7L324.8 55.9L322.6 56.2L320.4 56.5L318.3 56.9L316.1 57.3L314 57.7L311.9 58.2L309.8 58.7L307.6 59.3L305.5 59.8L303.5 60.5L301.4 61.1L299.3 61.8L297.2 62.5L295.2 63.3L293.2 64.1L291.2 64.9L289.2 65.8L287.2 66.7L285.2 67.7L283.3 68.6L281.3 69.6L279.4 70.7L277.5 71.7L275.6 72.9L273.8 74L271.9 75.2L270.1 76.4L268.3 77.6L266.5 78.9L264.8 80.2L263 81.5L261.3 82.9L259.7 84.2L258 85.7L256.4 87.1L254.8 88.6L253.2 90.1L251.6 91.6L250.1 93.2L248.6 94.8L247.1 96.4L245.7 98L244.2 99.7L242.9 101.3L241.5 103L240.2 104.8L238.9 106.5L237.6 108.3L236.4 110.1L235.2 111.9L234 113.8L232.9 115.6L231.7 117.5L230.7 119.4L229.6 121.3L228.6 123.3L227.7 125.2L226.7 127.2L225.8 129.2L224.9 131.2L224.1 133.2L223.3 135.2L222.5 137.2L221.8 139.3L221.1 141.4L220.5 143.5L219.8 145.5L219.3 147.6L218.7 149.8L218.2 151.9L217.7 154L217.3 156.1L216.9 158.3L216.5 160.4L216.2 162.6L215.9 164.8L215.7 166.9L215.5 169.1L215.3 171.3L215.2 173.5L215.1 175.6L215 177.8L215 180L215 182.2L215.1 184.4L215.2 186.5L215.3 188.7L215.5 190.9L215.7 193.1L215.9 195.2L216.2 197.4L216.5 199.6L216.9 201.7L217.3 203.9L217.7 206L218.2 208.1L218.7 210.2L219.3 212.4L219.8 214.5L220.5 216.5L221.1 218.6L221.8 220.7L222.5 222.8L223.3 224.8L224.1 226.8L224.9 228.8L225.8 230.8L226.7 232.8L227.7 234.8L228.6 236.7L229.6 238.7L230.7 240.6L231.7 242.5L232.9 244.4L234 246.2L235.2 248.1L236.4 249.9L237.6 251.7L238.9 253.5L240.2 255.2L241.5 257L242.9 258.7L244.2 260.3L245.7 262L247.1 263.6L248.6 265.2L250.1 266.8L251.6 268.4L253.2 269.9L254.8 271.4L256.4 272.9L258 274.3L259.7 275.8L261.3 277.1L263 278.5L264.8 279.8L266.5 281.1L268.3 282.4L270.1 283.6L271.9 284.8L273.8 286L275.6 287.1L277.5 288.3L279.4 289.3L281.3 290.4L283.3 291.4L285.2 292.3L287.2 293.3L289.2 294.2L291.2 295.1L293.2 295.9L295.2 296.7L297.2 297.5L299.3 298.2L301.4 298.9L303.5 299.5L305.5 300.2L307.6 300.7L309.8 301.3L311.9 301.8L314 302.3L316.1 302.7L318.3 303.1L320.4 303.5L322.6 303.8L324.8 304.1L326.9 304.3L329.1 304.5L331.3 304.7L333.5 304.8L335.6 304.9L337.8 305L340 305L342.2 305L344.4 304.9L346.5 304.8L348.7 304.7L350.9 304.5L353.1 304.3L355.2 304.1L357.4 303.8L359.6 303.5L361.7 303.1L363.9 302.7L366 302.3L368.1 301.8L370.2 301.3L372.4 300.7L374.5 300.2L376.5 299.5L378.6 298.9L380.7 298.2L382.8 297.5L384.8 296.7L386.8 295.9L388.8 295.1L390.8 294.2L392.8 293.3L394.8 292.3L396.7 291.4L398.7 290.4L400.6 289.3L402.5 288.3L404.4 287.1L406.2 286L408.1 284.8L409.9 283.6L411.7 282.4L413.5 281.1L415.2 279.8L417 278.5L418.7 277.1L420.3 275.8L422 274.3L423.6 272.9L425.2 271.4L426.8 269.9L428.4 268.4L429.9 266.8L431.4 265.2L432.9 263.6L434.3 262L435.8 260.3L437.1 258.7L438.5 257L439.8 255.2L441.1 253.5L442.4 251.7L443.6 249.9L444.8 248.1L446 246.2L447.1 244.4L448.3 242.5L449.3 240.6L450.4 238.7L451.4 236.7L452.3 234.8L453.3 232.8L454.2 230.8L455.1 228.8L455.9 226.8L456.7 224.8L457.5 222.8L458.2 220.7L458.9 218.6L459.5 216.5L460.2 214.5L460.7 212.4L461.3 210.2L461.8 208.1L462.3 206L462.7 203.9L463.1 201.7L463.5 199.6L463.8 197.4L464.1 195.2L464.3 193.1L464.5 190.9L464.7 188.7L464.8 186.5L464.9 184.4L465 182.2L465 180"/>
<path class="curve" data-fn="circ:0,0,25" d="M265 280L266.5 278.8L268.1 277.6L269.6 276.4L271 275.2L272.5 273.9L273.9 272.6L275.4 271.3L276.8 270L278.1 268.6L279.5 267.3L280.8 265.9L282.2 264.5L283.4 263L284.7 261.6L286 260.1L287.2 258.6L288.4 257.1L289.6 255.6L290.7 254L291.9 252.4L293 250.9L294.1 249.3L295.1 247.6L296.1 246L297.2 244.4L298.1 242.7L299.1 241L300 239.3L300.9 237.6L301.8 235.9L302.7 234.2L303.5 232.4L304.3 230.7L305 228.9L305.8 227.1L306.5 225.3L307.2 223.5L307.8 221.7L308.5 219.9L309.1 218L309.6 216.2L310.2 214.3L310.7 212.5L311.2 210.6L311.7 208.7L312.1 206.8L312.5 204.9L312.9 203L313.2 201.1L313.5 199.2L313.8 197.3L314 195.4L314.3 193.5L314.5 191.6L314.6 189.6L314.8 187.7L314.9 185.8L314.9 183.9L315 181.9L315 180L315 178.1L314.9 176.1L314.9 174.2L314.8 172.3L314.6 170.4L314.5 168.4L314.3 166.5L314 164.6L313.8 162.7L313.5 160.8L313.2 158.9L312.9 157L312.5 155.1L312.1 153.2L311.7 151.3L311.2 149.4L310.7 147.5L310.2 145.7L309.6 143.8L309.1 142L308.5 140.1L307.8 138.3L307.2 136.5L306.5 134.7L305.8 132.9L305 131.1L304.3 129.3L303.5 127.6L302.7 125.8L301.8 124.1L300.9 122.4L300 120.7L299.1 119L298.1 117.3L297.2 115.6L296.1 114L295.1 112.4L294.1 110.7L293 109.1L291.9 107.6L290.7 106L289.6 104.4L288.4 102.9L287.2 101.4L286 99.9L284.7 98.4L283.4 97L282.2 95.5L280.8 94.1L279.5 92.7L278.1 91.4L276.8 90L275.4 88.7L273.9 87.4L272.5 86.1L271 84.8L269.6 83.6L268.1 82.4L266.5 81.2L265 80"/>
<path class="curve-2" data-fn="circ:6,0,25" d="M265 80L263.5 81.2L261.9 82.4L260.4 83.6L259 84.8L257.5 86.1L256.1 87.4L254.6 88.7L253.2 90L251.9 91.4L250.5 92.7L249.2 94.1L247.8 95.5L246.6 97L245.3 98.4L244 99.9L242.8 101.4L241.6 102.9L240.4 104.4L239.3 106L238.1 107.6L237 109.1L235.9 110.7L234.9 112.4L233.9 114L232.8 115.6L231.9 117.3L230.9 119L230 120.7L229.1 122.4L228.2 124.1L227.3 125.8L226.5 127.6L225.7 129.3L225 131.1L224.2 132.9L223.5 134.7L222.8 136.5L222.2 138.3L221.5 140.1L220.9 142L220.4 143.8L219.8 145.7L219.3 147.5L218.8 149.4L218.3 151.3L217.9 153.2L217.5 155.1L217.1 157L216.8 158.9L216.5 160.8L216.2 162.7L216 164.6L215.7 166.5L215.5 168.4L215.4 170.4L215.2 172.3L215.1 174.2L215.1 176.1L215 178.1L215 180L215 181.9L215.1 183.9L215.1 185.8L215.2 187.7L215.4 189.6L215.5 191.6L215.7 193.5L216 195.4L216.2 197.3L216.5 199.2L216.8 201.1L217.1 203L217.5 204.9L217.9 206.8L218.3 208.7L218.8 210.6L219.3 212.5L219.8 214.3L220.4 216.2L220.9 218L221.5 219.9L222.2 221.7L222.8 223.5L223.5 225.3L224.2 227.1L225 228.9L225.7 230.7L226.5 232.4L227.3 234.2L228.2 235.9L229.1 237.6L230 239.3L230.9 241L231.9 242.7L232.8 244.4L233.9 246L234.9 247.6L235.9 249.3L237 250.9L238.1 252.4L239.3 254L240.4 255.6L241.6 257.1L242.8 258.6L244 260.1L245.3 261.6L246.6 263L247.8 264.5L249.2 265.9L250.5 267.3L251.9 268.6L253.2 270L254.6 271.3L256.1 272.6L257.5 273.9L259 275.2L260.4 276.4L261.9 277.6L263.5 278.8L265 280"/>
<path class="dim" d="M190 180L265 80"/>
<path class="dim" d="M190 180L265 280"/>
<path class="dim" d="M340 180L265 80"/>
<path class="dim" d="M340 180L265 280"/>
<circle class="point-key" data-id="O1" cx="190" cy="180" r="4.6"/>
<circle class="point-key" data-id="O2" cx="340" cy="180" r="4.6"/>
<circle class="point" data-id="P" cx="265" cy="80" r="4.6"/>
<circle class="point" data-id="Q" cx="265" cy="280" r="4.6"/>
<text class="label label-sm" x="182" y="196" text-anchor="end">O₁</text>
<text class="label label-sm" x="348" y="196" text-anchor="start">O₂</text>
<text class="label label-sm" x="275" y="74" text-anchor="start">P(3, 4)</text>
<text class="label label-sm" x="275" y="296" text-anchor="start">Q(3, −4)</text>
<text class="label label-sm label-work" x="265" y="174" text-anchor="middle">lens</text>
</g>
</svg>
<figcaption><strong>Region bounded by two arcs = two equal segments.</strong> Each radius to P makes angle α with the line of centres, cos α = 3/5, so α = 0.927 and the angle at each centre is 2α = 1.855 rad. Lens area = 2 × ½r²(2α − sin 2α) = 25(1.855 − 0.96) ≈ 22.4, and its perimeter is two arcs, 2 × 5 × 1.855 ≈ 18.5.</figcaption>
</figure>

<figure class="graph" id="fig-cm-reconstruct">
<svg viewBox="0 0 560 390" width="100%" role="img" aria-label="Graph of the sector area A equals 10r minus r squared against the radius r for a sector of perimeter 20. The curve is a downward parabola with maximum 25 at r equals 5. The line A equals 24 meets it at r equals 4 and r equals 6.">
<g class="panel" data-frame="-1 11 -5 30 60 40 440 300">
<path class="axis" d="M60 297.1H500"/>
<path class="axis" d="M96.7 340V40"/>
<path class="axis-head" d="M507 297.1L497 292.6L497 301.6Z"/>
<path class="axis-head" d="M96.7 33L92.2 43L101.2 43Z"/>
<text class="label label-sm" x="504" y="317.1" text-anchor="end">r</text>
<text class="label label-sm" x="106.7" y="44">A</text>
<path class="tick" d="M170 293.6V300.6"/>
<text class="tick-num" x="170" y="315.1" text-anchor="middle">2</text>
<path class="tick" d="M243.3 293.6V300.6"/>
<text class="tick-num" x="243.3" y="315.1" text-anchor="middle">4</text>
<path class="tick" d="M280 293.6V300.6"/>
<text class="tick-num" x="280" y="315.1" text-anchor="middle">5</text>
<path class="tick" d="M316.7 293.6V300.6"/>
<text class="tick-num" x="316.7" y="315.1" text-anchor="middle">6</text>
<path class="tick" d="M390 293.6V300.6"/>
<text class="tick-num" x="390" y="315.1" text-anchor="middle">8</text>
<path class="tick" d="M463.3 293.6V300.6"/>
<text class="tick-num" x="463.3" y="315.1" text-anchor="middle">10</text>
<path class="tick" d="M93.2 91.4H100.2"/>
<text class="tick-num" x="85.7" y="95.4" text-anchor="end">24</text>
<text class="tick-num" x="88.7" y="314.1" text-anchor="end">0</text>
<path class="guide" d="M96.7 91.4L463.3 91.4"/>
<path class="guide" d="M243.3 297.1L243.3 91.4"/>
<path class="guide" d="M316.7 297.1L316.7 91.4"/>
<path class="guide" d="M280 297.1L280 82.9"/>
<path class="curve" data-fn="poly:-1,10,0" d="M96.7 297.1Q280 -131.4 463.3 297.1"/>
<circle class="point" data-id="r4" cx="243.3" cy="91.4" r="4.6"/>
<circle class="point" data-id="r6" cx="316.7" cy="91.4" r="4.6"/>
<circle class="point-key" data-id="peak" cx="280" cy="82.9" r="4.6"/>
<text class="label label-sm label-work" x="280" y="66.9" text-anchor="middle">max (5, 25): θ = 2</text>
<text class="label label-sm" x="237.3" y="289.1" text-anchor="end">r = 4, θ = 3</text>
<text class="label label-sm" x="322.7" y="289.1" text-anchor="start">r = 6, θ = 4/3</text>
</g>
</svg>
<figcaption><strong>Rebuilding r and θ from two facts.</strong> Perimeter 20: 2r + rθ = 20, so rθ = 20 − 2r and A = ½r(rθ) = 10r − r². Area 25 gives (r − 5)² = 0, so r = 5 and θ = 2 rad (a repeated root: this is the largest area a perimeter of 20 can enclose). Area 24 gives r = 4 (θ = 3) or r = 6 (θ = 4/3): two sectors fit.</figcaption>
</figure>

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

Both conversions come from $\pi\text{ rad}=180°$.

$75°$: multiply by $\dfrac{\pi}{180}$: $75\times\dfrac{\pi}{180}=\dfrac{5\pi}{12}$.

$2.5$ radians: multiply by $\dfrac{180}{\pi}$: $2.5\times\dfrac{180}{\pi}\approx143.2°$.

### Example 2 — Arc length and sector area

*A sector has radius $8$ cm and angle $1.2$ radians. Find the arc length and the sector area.*

Both formulas need $\theta$ in **radians** (it already is here).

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

Why the chord formula works: the line from $O$ to the midpoint of $AB$ splits triangle $OAB$ into two right-angled triangles, each with hypotenuse $r$ and angle $\frac\theta2$ at $O$, so half the chord is $r\sin\frac\theta2$. Set your calculator to **radians**.

Chord: $AB=2r\sin\left(\dfrac\theta2\right)=2\times7\times\sin(0.7)\approx14\times0.6442\approx9.02$ cm.

Triangle area: $\dfrac12r^2\sin\theta=\dfrac12\times49\times\sin(1.4)\approx24.5\times0.9854\approx24.1$ cm².

### Example 6 — Area of a segment

*Using the same sector as Example 5 (radius $7$ cm, angle $1.4$ radians), find the area of the segment cut off by the chord $AB$.*

Sector area: $\dfrac12\times49\times1.4=34.3$ cm².

Segment area $=$ sector area $-$ triangle area $=34.3-24.14\ldots=10.2$ cm² (3 s.f.), using the triangle area from Example 5. Keep the unrounded triangle area in your calculator, so rounding errors don't build up.

### Example 7 — Perimeter of a segment

*Find the perimeter of the segment from Example 6.*

Arc length: $s=r\theta=7\times1.4=9.8$ cm.

Perimeter of segment $=$ arc $+$ chord $=9.8+9.019\ldots=18.8$ cm (3 s.f.) (using the chord length from Example 5) — **not** $2r+r\theta$, since the segment's boundary doesn't include the two radii.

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

**A5.** Sector area $=\dfrac12\times81\times1.1=44.55$ cm². Segment area $=44.55-36.093\ldots\approx8.46$ cm² (3 s.f.), using the unrounded triangle area from A4. (Subtracting the rounded $36.1$ gives $8.45$, which is wrong.)

**A6.** Arc length $=9\times1.1=9.9$ cm. Perimeter $=9.9+9.408\ldots\approx19.3$ cm (3 s.f.) (using the chord length from A4).

**A7.** $2r+r\theta=20$ and $\dfrac12r^2\theta=25 \implies r^2\theta=50 \implies r\theta=\dfrac{50}{r}$. Substitute into the perimeter equation: $2r+\dfrac{50}{r}=20$. Multiply by $r$: $2r^2-20r+50=0 \implies r^2-10r+25=0 \implies (r-5)^2=0 \implies r=5$ (a repeated root — exactly the [Quadratics](01-Quadratics.md) discriminant-zero case). Then $\theta=\dfrac{50}{r^2}=\dfrac{50}{25}=2$ radians.

**A8.** Sector area $=\dfrac12\times36\times1.0=18$ cm². Triangle area $=\dfrac12\times36\times\sin(0.6)\approx18\times0.5646\approx10.16$ cm². Total $\approx18+10.164\approx28.2$ cm² (3 s.f.).

**A9.** $\dfrac12(5)^2(\theta-\sin\theta)=6 \implies \theta-\sin\theta=0.48$. This equation cannot be rearranged algebraically for $\theta$ (it mixes a polynomial term with a trig term), so solve numerically. Trying values (calculator in radian mode): $\theta=1.47 \implies 1.47-\sin(1.47)\approx1.47-0.9949=0.4751$ (target is $0.48$, so this is too small); $\theta=1.48 \implies 1.48-\sin(1.48)\approx1.48-0.9959=0.4841$ (too big). The root lies between $1.47$ and $1.48$, much closer to $1.48$ (interpolating: $\theta\approx1.47+0.01\times\frac{0.48-0.4751}{0.4841-0.4751}\approx1.475$). To be sure of the second decimal place, test the halfway value: $1.475-\sin(1.475)\approx0.4796<0.48$, so the root is above $1.475$. So $\theta\approx1.48$ radians (2 d.p.).

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for this topic, taken from the textbook. Four questions carry exact Cambridge past-paper citations. These are noticeably harder than the practice set above (composite figures with tangent arcs, dropped perpendiculars, and the sector-plus-right-triangle pattern flagged in Step 8) — work through them once the practice set above feels solid.

**R1.** The diagram shows an equilateral triangle $PQR$ with side length $5$ cm. $M$ is the midpoint of $QR$. An arc of a circle, centre $P$, touches $QR$ at $M$ and meets $PQ$ at $X$ and $PR$ at $Y$. *(Diagram in words: the shaded region is the part of the triangle outside the sector $PXY$, that is, the two corner pieces at $Q$ and $R$, which touch only at $M$.)* Find, in terms of $\pi$ and $\sqrt3$: (a) the total perimeter of the shaded region; (b) the total area of the shaded region.

<figure class="graph" id="fig-cm-rev-r1">
<svg viewBox="0 0 450 410" width="100%" role="img" aria-label="An equilateral triangle PQR with side 5 cm, P at the top and QR along the bottom. M is the midpoint of QR. An arc centred at P touches QR at M and cuts PQ at X and PR at Y. The two corner pieces near Q and R, outside the arc, are shaded.">
<g class="panel" data-frame="-3.1 3.1 -5.13013 0.67 40 30 372 348">
<polygon class="shade" points="76.0,330.0 226.0,330.0 226.0,330.0 224.9,330.0 223.7,330.0 222.6,330.0 221.5,330.0 220.3,329.9 219.2,329.9 218.1,329.9 216.9,329.8 215.8,329.8 214.7,329.8 213.5,329.7 212.4,329.6 211.3,329.6 210.1,329.5 209.0,329.4 207.9,329.4 206.7,329.3 205.6,329.2 204.5,329.1 203.4,329.0 202.2,328.9 201.1,328.8 200.0,328.7 198.8,328.6 197.7,328.5 196.6,328.3 195.5,328.2 194.3,328.1 193.2,327.9 192.1,327.8 191.0,327.6 189.8,327.5 188.7,327.3 187.6,327.1 186.5,327.0 185.4,326.8 184.2,326.6 183.1,326.4 182.0,326.2 180.9,326.1 179.8,325.9 178.7,325.7 177.5,325.4 176.4,325.2 175.3,325.0 174.2,324.8 173.1,324.6 172.0,324.3 170.9,324.1 169.8,323.8 168.7,323.6 167.6,323.3 166.5,323.1 165.3,322.8 164.2,322.6 163.1,322.3 162.0,322.0 160.9,321.7 159.9,321.4 158.8,321.1 157.7,320.9 156.6,320.6 155.5,320.2 154.4,319.9 153.3,319.6 152.2,319.3 151.1,319.0 150.0,318.6 149.0,318.3 147.9,318.0 146.8,317.6 145.7,317.3 144.6,316.9 143.6,316.6 142.5,316.2 141.4,315.8 140.3,315.5 139.3,315.1 138.2,314.7 137.1,314.3 136.1,313.9 135.0,313.5 134.0,313.1 132.9,312.7 131.8,312.3 130.8,311.9 129.7,311.5 128.7,311.1 127.6,310.7 126.6,310.2 125.5,309.8 124.5,309.3 123.4,308.9 122.4,308.5 121.4,308.0 120.3,307.5 119.3,307.1 118.3,306.6 117.2,306.1 116.2,305.7 115.2,305.2 114.1,304.7 113.1,304.2 112.1,303.7 111.1,303.2 110.1,302.7 109.1,302.2 108.0,301.7 107.0,301.2 106.0,300.6 105.0,300.1 104.0,299.6 103.0,299.1 102.0,298.5 101.0,298.0 100.0,297.4 99.1,296.9 98.1,296.3 97.1,295.8 96.1,295.2"/>
<polygon class="shade" points="376.0,330.0 355.9,295.2 355.9,295.2 354.9,295.8 353.9,296.3 352.9,296.9 352.0,297.4 351.0,298.0 350.0,298.5 349.0,299.1 348.0,299.6 347.0,300.1 346.0,300.6 345.0,301.2 344.0,301.7 342.9,302.2 341.9,302.7 340.9,303.2 339.9,303.7 338.9,304.2 337.9,304.7 336.8,305.2 335.8,305.7 334.8,306.1 333.7,306.6 332.7,307.1 331.7,307.5 330.6,308.0 329.6,308.5 328.6,308.9 327.5,309.3 326.5,309.8 325.4,310.2 324.4,310.7 323.3,311.1 322.3,311.5 321.2,311.9 320.2,312.3 319.1,312.7 318.0,313.1 317.0,313.5 315.9,313.9 314.9,314.3 313.8,314.7 312.7,315.1 311.7,315.5 310.6,315.8 309.5,316.2 308.4,316.6 307.4,316.9 306.3,317.3 305.2,317.6 304.1,318.0 303.0,318.3 302.0,318.6 300.9,319.0 299.8,319.3 298.7,319.6 297.6,319.9 296.5,320.2 295.4,320.6 294.3,320.9 293.2,321.1 292.1,321.4 291.1,321.7 290.0,322.0 288.9,322.3 287.8,322.6 286.7,322.8 285.5,323.1 284.4,323.3 283.3,323.6 282.2,323.8 281.1,324.1 280.0,324.3 278.9,324.6 277.8,324.8 276.7,325.0 275.6,325.2 274.5,325.4 273.3,325.7 272.2,325.9 271.1,326.1 270.0,326.2 268.9,326.4 267.8,326.6 266.6,326.8 265.5,327.0 264.4,327.1 263.3,327.3 262.2,327.5 261.0,327.6 259.9,327.8 258.8,327.9 257.7,328.1 256.5,328.2 255.4,328.3 254.3,328.5 253.2,328.6 252.0,328.7 250.9,328.8 249.8,328.9 248.6,329.0 247.5,329.1 246.4,329.2 245.3,329.3 244.1,329.4 243.0,329.4 241.9,329.5 240.7,329.6 239.6,329.6 238.5,329.7 237.3,329.8 236.2,329.8 235.1,329.8 233.9,329.9 232.8,329.9 231.7,329.9 230.5,330.0 229.4,330.0 228.3,330.0 227.1,330.0 226.0,330.0"/>
<path class="dim" d="M76 330L376 330"/>
<path class="dim" d="M76 330L226 70.2"/>
<path class="dim" d="M376 330L226 70.2"/>
<path class="guide" d="M226 70.2L226 330"/>
<path class="curve-2" data-fn="circ:0,0,18.75" d="M96.1 295.2L98.1 296.3L100 297.4L102 298.5L104 299.6L106 300.6L108 301.7L110.1 302.7L112.1 303.7L114.1 304.7L116.2 305.7L118.3 306.6L120.3 307.5L122.4 308.5L124.5 309.3L126.6 310.2L128.7 311.1L130.8 311.9L132.9 312.7L135 313.5L137.1 314.3L139.3 315.1L141.4 315.8L143.6 316.6L145.7 317.3L147.9 318L150 318.6L152.2 319.3L154.4 319.9L156.6 320.6L158.8 321.1L160.9 321.7L163.1 322.3L165.3 322.8L167.6 323.3L169.8 323.8L172 324.3L174.2 324.8L176.4 325.2L178.7 325.7L180.9 326.1L183.1 326.4L185.4 326.8L187.6 327.1L189.8 327.5L192.1 327.8L194.3 328.1L196.6 328.3L198.8 328.6L201.1 328.8L203.4 329L205.6 329.2L207.9 329.4L210.1 329.5L212.4 329.6L214.7 329.8L216.9 329.8L219.2 329.9L221.5 330L223.7 330L226 330L228.3 330L230.5 330L232.8 329.9L235.1 329.8L237.3 329.8L239.6 329.6L241.9 329.5L244.1 329.4L246.4 329.2L248.6 329L250.9 328.8L253.2 328.6L255.4 328.3L257.7 328.1L259.9 327.8L262.2 327.5L264.4 327.1L266.6 326.8L268.9 326.4L271.1 326.1L273.3 325.7L275.6 325.2L277.8 324.8L280 324.3L282.2 323.8L284.4 323.3L286.7 322.8L288.9 322.3L291.1 321.7L293.2 321.1L295.4 320.6L297.6 319.9L299.8 319.3L302 318.6L304.1 318L306.3 317.3L308.4 316.6L310.6 315.8L312.7 315.1L314.9 314.3L317 313.5L319.1 312.7L321.2 311.9L323.3 311.1L325.4 310.2L327.5 309.3L329.6 308.5L331.7 307.5L333.7 306.6L335.8 305.7L337.9 304.7L339.9 303.7L341.9 302.7L344 301.7L346 300.6L348 299.6L350 298.5L352 297.4L353.9 296.3L355.9 295.2"/>
<circle class="point-key" data-id="P" cx="226" cy="70.2" r="4.6"/>
<circle class="point" data-id="Q" cx="76" cy="330" r="4.6"/>
<circle class="point" data-id="R" cx="376" cy="330" r="4.6"/>
<circle class="point" data-id="M" cx="226" cy="330" r="4.6"/>
<circle class="point" data-id="X" cx="96.1" cy="295.2" r="4.6"/>
<circle class="point" data-id="Y" cx="355.9" cy="295.2" r="4.6"/>
<text class="label label-sm" x="226" y="58.2" text-anchor="middle">P</text>
<text class="label label-sm" x="68" y="346" text-anchor="end">Q</text>
<text class="label label-sm" x="384" y="346" text-anchor="start">R</text>
<text class="label label-sm" x="226" y="350" text-anchor="middle">M</text>
<text class="label label-sm" x="88.1" y="295.2" text-anchor="end">X</text>
<text class="label label-sm" x="363.9" y="295.2" text-anchor="start">Y</text>
<text class="label label-sm" x="130" y="174" text-anchor="end">5 cm</text>
<text class="label label-sm" x="322" y="174" text-anchor="start">5 cm</text>
</g>
</svg>
<figcaption><strong>Diagram for R1.</strong> The shaded region is the two corner pieces at Q and R, outside the arc XMY. The arc touches QR at M, so its radius is the height PM.</figcaption>
</figure>

**R2.** $OAB$ is a sector of a circle with centre $O$ and radius $8$ cm. Angle $BOA$ is $\alpha$ radians. $OAC$ is a semicircle with diameter $OA$. The area of the semicircle $OAC$ is twice the area of the sector $OAB$. Find $\alpha$ in terms of $\pi$.

**R3. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q6, June 2014.*** In triangle $ABC$, $AB$ is perpendicular to $BC$. $AB=4$ cm and angle $CAB$ is $\alpha$ radians. The arc $DE$, centre $A$ and radius $2$ cm, meets $AC$ at $D$ and $AB$ at $E$. *(Diagram in words: the shaded region is the part of triangle $ABC$ outside the sector $ADE$. Its edges are $EB$, $BC$, $CD$ and the arc $DE$.)* Find, in terms of $\alpha$: (a) the area of the shaded region; (b) the perimeter of the shaded region.

<figure class="graph" id="fig-cm-rev-r3">
<svg viewBox="0 0 420 390" width="100%" role="img" aria-label="A right-angled triangle ABC with the right angle at B. AB is 4 cm along the bottom and the angle at A is alpha. An arc of radius 2 cm centred at A meets AB at E and AC at D. The part of the triangle outside the arc is shaded.">
<g class="panel" data-frame="-0.6 4.8 -0.8 4.6 40 30 324 324">
<polygon class="shade" points="196.0,306.0 316.0,306.0 316.0,58.9 159.6,219.9 159.6,219.9 160.2,220.5 160.7,221.0 161.3,221.6 161.9,222.2 162.4,222.8 163.0,223.3 163.5,223.9 164.1,224.5 164.6,225.1 165.2,225.7 165.7,226.3 166.2,226.9 166.7,227.5 167.3,228.1 167.8,228.7 168.3,229.3 168.8,229.9 169.3,230.5 169.8,231.2 170.3,231.8 170.8,232.4 171.3,233.1 171.8,233.7 172.3,234.3 172.7,235.0 173.2,235.6 173.7,236.3 174.1,236.9 174.6,237.6 175.0,238.2 175.5,238.9 175.9,239.6 176.4,240.2 176.8,240.9 177.2,241.6 177.7,242.3 178.1,242.9 178.5,243.6 178.9,244.3 179.3,245.0 179.7,245.7 180.1,246.4 180.5,247.1 180.9,247.8 181.3,248.5 181.7,249.2 182.1,249.9 182.4,250.6 182.8,251.3 183.2,252.0 183.5,252.7 183.9,253.4 184.2,254.2 184.6,254.9 184.9,255.6 185.2,256.3 185.6,257.1 185.9,257.8 186.2,258.5 186.5,259.3 186.8,260.0 187.1,260.7 187.4,261.5 187.7,262.2 188.0,263.0 188.3,263.7 188.6,264.5 188.9,265.2 189.1,266.0 189.4,266.7 189.7,267.5 189.9,268.3 190.2,269.0 190.4,269.8 190.6,270.5 190.9,271.3 191.1,272.1 191.3,272.8 191.5,273.6 191.8,274.4 192.0,275.2 192.2,275.9 192.4,276.7 192.6,277.5 192.7,278.3 192.9,279.0 193.1,279.8 193.3,280.6 193.4,281.4 193.6,282.2 193.8,282.9 193.9,283.7 194.1,284.5 194.2,285.3 194.3,286.1 194.5,286.9 194.6,287.7 194.7,288.5 194.8,289.3 194.9,290.0 195.0,290.8 195.1,291.6 195.2,292.4 195.3,293.2 195.4,294.0 195.5,294.8 195.5,295.6 195.6,296.4 195.7,297.2 195.7,298.0 195.8,298.8 195.8,299.6 195.9,300.4 195.9,301.2 195.9,302.0 196.0,302.8 196.0,303.6 196.0,304.4 196.0,305.2 196.0,306.0"/>
<path class="dim" d="M76 306L316 306"/>
<path class="dim" d="M316 306L316 58.9"/>
<path class="dim" d="M76 306L316 58.9"/>
<path class="guide" d="M301 306L301 291"/>
<path class="guide" d="M301 291L316 291"/>
<path class="curve-2" data-fn="circ:0,0,4" d="M196 306L196 305.2L196 304.4L196 303.6L196 302.8L195.9 302L195.9 301.2L195.9 300.4L195.8 299.6L195.8 298.8L195.7 298L195.7 297.2L195.6 296.4L195.5 295.6L195.5 294.8L195.4 294L195.3 293.2L195.2 292.4L195.1 291.6L195 290.8L194.9 290L194.8 289.3L194.7 288.5L194.6 287.7L194.5 286.9L194.3 286.1L194.2 285.3L194.1 284.5L193.9 283.7L193.8 282.9L193.6 282.2L193.4 281.4L193.3 280.6L193.1 279.8L192.9 279L192.7 278.3L192.6 277.5L192.4 276.7L192.2 275.9L192 275.2L191.8 274.4L191.5 273.6L191.3 272.8L191.1 272.1L190.9 271.3L190.6 270.5L190.4 269.8L190.2 269L189.9 268.3L189.7 267.5L189.4 266.7L189.1 266L188.9 265.2L188.6 264.5L188.3 263.7L188 263L187.7 262.2L187.4 261.5L187.1 260.7L186.8 260L186.5 259.3L186.2 258.5L185.9 257.8L185.6 257.1L185.2 256.3L184.9 255.6L184.6 254.9L184.2 254.2L183.9 253.4L183.5 252.7L183.2 252L182.8 251.3L182.4 250.6L182.1 249.9L181.7 249.2L181.3 248.5L180.9 247.8L180.5 247.1L180.1 246.4L179.7 245.7L179.3 245L178.9 244.3L178.5 243.6L178.1 242.9L177.7 242.3L177.2 241.6L176.8 240.9L176.4 240.2L175.9 239.6L175.5 238.9L175 238.2L174.6 237.6L174.1 236.9L173.7 236.3L173.2 235.6L172.7 235L172.3 234.3L171.8 233.7L171.3 233.1L170.8 232.4L170.3 231.8L169.8 231.2L169.3 230.5L168.8 229.9L168.3 229.3L167.8 228.7L167.3 228.1L166.7 227.5L166.2 226.9L165.7 226.3L165.2 225.7L164.6 225.1L164.1 224.5L163.5 223.9L163 223.3L162.4 222.8L161.9 222.2L161.3 221.6L160.7 221L160.2 220.5L159.6 219.9"/>
<circle class="point-key" data-id="A" cx="76" cy="306" r="4.6"/>
<circle class="point" data-id="B" cx="316" cy="306" r="4.6"/>
<circle class="point" data-id="C" cx="316" cy="58.9" r="4.6"/>
<circle class="point" data-id="E" cx="196" cy="306" r="4.6"/>
<circle class="point" data-id="D" cx="159.6" cy="219.9" r="4.6"/>
<text class="label label-sm" x="68" y="322" text-anchor="end">A</text>
<text class="label label-sm" x="324" y="322" text-anchor="start">B</text>
<text class="label label-sm" x="324" y="62.9" text-anchor="start">C</text>
<text class="label label-sm" x="196" y="326" text-anchor="middle">E</text>
<text class="label label-sm" x="151.6" y="215.9" text-anchor="end">D</text>
<text class="label label-sm" x="109" y="294" text-anchor="start">α</text>
<text class="label label-sm" x="256" y="326" text-anchor="middle">4 cm</text>
<text class="label label-sm" x="136" y="282" text-anchor="middle">2 cm</text>
</g>
</svg>
<figcaption><strong>Diagram for R3.</strong> The shaded region is triangle ABC minus the sector ADE. Its edges are EB, BC, CD and the arc DE.</figcaption>
</figure>

**R4. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, November 2011.*** The diagram represents a metal plate $OABC$, consisting of a sector $OAB$ of a circle with centre $O$ and radius $r$, together with a triangle $OCB$ which is right-angled at $C$. Angle $AOB=\theta$ radians and $OC$ is perpendicular to $OA$. (a) Find, in terms of $r$ and $\theta$, an expression for the perimeter of the plate. (b) For the case where $r=10$ and $\theta=\frac15\pi$, find the area of the plate.

**R5. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q6, November 2012.*** The diagram shows a sector $OAB$ of a circle with centre $O$ and radius $r$. Angle $AOB$ is $\theta$ radians. The point $C$ on $OA$ is such that $BC$ is perpendicular to $OA$. The point $D$ is on $BC$ and the circular arc $AD$ has centre $C$. *(Diagram in words: the shaded region $ABD$ is bounded by the arc $AB$ (centre $O$), the straight piece $BD$, and the arc $DA$ (centre $C$).)* (a) Find $AC$ in terms of $r$ and $\theta$. (b) Find the perimeter of the shaded region $ABD$ when $\theta=\frac13\pi$ and $r=4$, giving your answer as an exact value.

<figure class="graph" id="fig-cm-rev-r5">
<svg viewBox="0 0 420 370" width="100%" role="img" aria-label="A sector OAB with centre O, OA along the bottom and angle AOB theta. C is on OA with BC perpendicular to OA. D is on BC, and a second arc from A to D is centred at C. The region ABD between the two arcs is shaded.">
<g class="panel" data-frame="-0.6 4.8 -0.8 4.2 40 30 324 300">
<polygon class="shade" points="316.0,282.0 316.0,279.9 316.0,277.8 315.9,275.7 315.9,273.6 315.8,271.5 315.7,269.4 315.6,267.3 315.4,265.3 315.3,263.2 315.1,261.1 314.9,259.0 314.7,256.9 314.5,254.8 314.2,252.8 313.9,250.7 313.7,248.6 313.4,246.5 313.0,244.5 312.7,242.4 312.4,240.3 312.0,238.3 311.6,236.2 311.2,234.2 310.8,232.1 310.3,230.1 309.8,228.0 309.4,226.0 308.9,223.9 308.4,221.9 307.8,219.9 307.3,217.9 306.7,215.8 306.1,213.8 305.5,211.8 304.9,209.8 304.3,207.8 303.6,205.8 302.9,203.9 302.2,201.9 301.5,199.9 300.8,198.0 300.1,196.0 299.3,194.0 298.5,192.1 297.7,190.2 296.9,188.2 296.1,186.3 295.3,184.4 294.4,182.5 293.5,180.6 292.6,178.7 291.7,176.8 290.8,174.9 289.8,173.0 288.9,171.2 287.9,169.3 286.9,167.5 285.9,165.6 284.9,163.8 283.8,162.0 282.8,160.2 281.7,158.4 280.6,156.6 279.5,154.8 278.4,153.0 277.3,151.3 276.1,149.5 275.0,147.8 273.8,146.1 272.6,144.3 271.4,142.6 270.2,140.9 268.9,139.2 267.7,137.6 266.4,135.9 265.1,134.2 263.8,132.6 262.5,131.0 261.2,129.3 259.9,127.7 258.5,126.1 257.1,124.5 255.7,123.0 254.4,121.4 252.9,119.9 251.5,118.3 250.1,116.8 248.6,115.3 247.2,113.8 245.7,112.3 244.2,110.8 242.7,109.4 241.2,107.9 239.7,106.5 238.1,105.1 236.6,103.6 235.0,102.3 233.5,100.9 231.9,99.5 230.3,98.1 228.7,96.8 227.0,95.5 225.4,94.2 223.8,92.9 222.1,91.6 220.4,90.3 218.8,89.1 217.1,87.8 215.4,86.6 213.7,85.4 211.9,84.2 210.2,83.0 208.5,81.9 206.7,80.7 205.0,79.6 203.2,78.5 201.4,77.4 199.6,76.3 197.8,75.2 196.0,74.2 196.0,162.0 196.0,162.0 197.6,162.0 199.1,162.0 200.7,162.1 202.3,162.2 203.8,162.3 205.4,162.4 207.0,162.5 208.5,162.7 210.1,162.8 211.7,163.0 213.2,163.2 214.8,163.5 216.3,163.7 217.9,164.0 219.4,164.3 220.9,164.6 222.5,165.0 224.0,165.3 225.5,165.7 227.1,166.1 228.6,166.5 230.1,166.9 231.6,167.4 233.1,167.9 234.6,168.4 236.1,168.9 237.5,169.4 239.0,170.0 240.5,170.5 241.9,171.1 243.4,171.7 244.8,172.4 246.2,173.0 247.7,173.7 249.1,174.4 250.5,175.1 251.9,175.8 253.3,176.5 254.6,177.3 256.0,178.1 257.4,178.9 258.7,179.7 260.0,180.5 261.4,181.4 262.7,182.2 264.0,183.1 265.3,184.0 266.5,184.9 267.8,185.8 269.1,186.8 270.3,187.8 271.5,188.7 272.7,189.7 273.9,190.8 275.1,191.8 276.3,192.8 277.5,193.9 278.6,195.0 279.7,196.0 280.9,197.1 282.0,198.3 283.0,199.4 284.1,200.5 285.2,201.7 286.2,202.9 287.2,204.1 288.3,205.3 289.3,206.5 290.2,207.7 291.2,208.9 292.2,210.2 293.1,211.5 294.0,212.7 294.9,214.0 295.8,215.3 296.6,216.6 297.5,218.0 298.3,219.3 299.1,220.6 299.9,222.0 300.7,223.4 301.5,224.7 302.2,226.1 302.9,227.5 303.6,228.9 304.3,230.3 305.0,231.8 305.6,233.2 306.3,234.6 306.9,236.1 307.5,237.5 308.0,239.0 308.6,240.5 309.1,241.9 309.6,243.4 310.1,244.9 310.6,246.4 311.1,247.9 311.5,249.4 311.9,250.9 312.3,252.5 312.7,254.0 313.0,255.5 313.4,257.1 313.7,258.6 314.0,260.1 314.3,261.7 314.5,263.2 314.8,264.8 315.0,266.3 315.2,267.9 315.3,269.5 315.5,271.0 315.6,272.6 315.7,274.2 315.8,275.7 315.9,277.3 316.0,278.9 316.0,280.4 316.0,282.0"/>
<path class="dim" d="M76 282L316 282"/>
<path class="dim" d="M76 282L196 74.2"/>
<path class="dim" d="M196 282L196 74.2"/>
<path class="guide" d="M196 282L211 282"/>
<path class="guide" d="M196 267L211 267"/>
<path class="guide" d="M211 282L211 267"/>
<path class="curve" data-fn="circ:0,0,16" d="M316 282L316 279.9L316 277.8L315.9 275.7L315.9 273.6L315.8 271.5L315.7 269.4L315.6 267.3L315.4 265.3L315.3 263.2L315.1 261.1L314.9 259L314.7 256.9L314.5 254.8L314.2 252.8L313.9 250.7L313.7 248.6L313.4 246.5L313 244.5L312.7 242.4L312.4 240.3L312 238.3L311.6 236.2L311.2 234.2L310.8 232.1L310.3 230.1L309.8 228L309.4 226L308.9 223.9L308.4 221.9L307.8 219.9L307.3 217.9L306.7 215.8L306.1 213.8L305.5 211.8L304.9 209.8L304.3 207.8L303.6 205.8L302.9 203.9L302.2 201.9L301.5 199.9L300.8 198L300.1 196L299.3 194L298.5 192.1L297.7 190.2L296.9 188.2L296.1 186.3L295.3 184.4L294.4 182.5L293.5 180.6L292.6 178.7L291.7 176.8L290.8 174.9L289.8 173L288.9 171.2L287.9 169.3L286.9 167.5L285.9 165.6L284.9 163.8L283.8 162L282.8 160.2L281.7 158.4L280.6 156.6L279.5 154.8L278.4 153L277.3 151.3L276.1 149.5L275 147.8L273.8 146.1L272.6 144.3L271.4 142.6L270.2 140.9L268.9 139.2L267.7 137.6L266.4 135.9L265.1 134.2L263.8 132.6L262.5 131L261.2 129.3L259.9 127.7L258.5 126.1L257.1 124.5L255.7 123L254.4 121.4L252.9 119.9L251.5 118.3L250.1 116.8L248.6 115.3L247.2 113.8L245.7 112.3L244.2 110.8L242.7 109.4L241.2 107.9L239.7 106.5L238.1 105.1L236.6 103.6L235 102.3L233.5 100.9L231.9 99.5L230.3 98.1L228.7 96.8L227 95.5L225.4 94.2L223.8 92.9L222.1 91.6L220.4 90.3L218.8 89.1L217.1 87.8L215.4 86.6L213.7 85.4L211.9 84.2L210.2 83L208.5 81.9L206.7 80.7L205 79.6L203.2 78.5L201.4 77.4L199.6 76.3L197.8 75.2L196 74.2"/>
<path class="curve-2" data-fn="circ:2,0,4" d="M316 282L316 280.4L316 278.9L315.9 277.3L315.8 275.7L315.7 274.2L315.6 272.6L315.5 271L315.3 269.5L315.2 267.9L315 266.3L314.8 264.8L314.5 263.2L314.3 261.7L314 260.1L313.7 258.6L313.4 257.1L313 255.5L312.7 254L312.3 252.5L311.9 250.9L311.5 249.4L311.1 247.9L310.6 246.4L310.1 244.9L309.6 243.4L309.1 241.9L308.6 240.5L308 239L307.5 237.5L306.9 236.1L306.3 234.6L305.6 233.2L305 231.8L304.3 230.3L303.6 228.9L302.9 227.5L302.2 226.1L301.5 224.7L300.7 223.4L299.9 222L299.1 220.6L298.3 219.3L297.5 218L296.6 216.6L295.8 215.3L294.9 214L294 212.7L293.1 211.5L292.2 210.2L291.2 208.9L290.2 207.7L289.3 206.5L288.3 205.3L287.2 204.1L286.2 202.9L285.2 201.7L284.1 200.5L283 199.4L282 198.3L280.9 197.1L279.7 196L278.6 195L277.5 193.9L276.3 192.8L275.1 191.8L273.9 190.8L272.7 189.7L271.5 188.7L270.3 187.8L269.1 186.8L267.8 185.8L266.5 184.9L265.3 184L264 183.1L262.7 182.2L261.4 181.4L260 180.5L258.7 179.7L257.4 178.9L256 178.1L254.6 177.3L253.3 176.5L251.9 175.8L250.5 175.1L249.1 174.4L247.7 173.7L246.2 173L244.8 172.4L243.4 171.7L241.9 171.1L240.5 170.5L239 170L237.5 169.4L236.1 168.9L234.6 168.4L233.1 167.9L231.6 167.4L230.1 166.9L228.6 166.5L227.1 166.1L225.5 165.7L224 165.3L222.5 165L220.9 164.6L219.4 164.3L217.9 164L216.3 163.7L214.8 163.5L213.2 163.2L211.7 163L210.1 162.8L208.5 162.7L207 162.5L205.4 162.4L203.8 162.3L202.3 162.2L200.7 162.1L199.1 162L197.6 162L196 162"/>
<circle class="point-key" data-id="O" cx="76" cy="282" r="4.6"/>
<circle class="point" data-id="A" cx="316" cy="282" r="4.6"/>
<circle class="point" data-id="B" cx="196" cy="74.2" r="4.6"/>
<circle class="point" data-id="C" cx="196" cy="282" r="4.6"/>
<circle class="point" data-id="D" cx="196" cy="162" r="4.6"/>
<text class="label label-sm" x="68" y="298" text-anchor="end">O</text>
<text class="label label-sm" x="324" y="298" text-anchor="start">A</text>
<text class="label label-sm" x="196" y="62.2" text-anchor="middle">B</text>
<text class="label label-sm" x="196" y="302" text-anchor="middle">C</text>
<text class="label label-sm" x="188" y="166" text-anchor="end">D</text>
<text class="label label-sm" x="106" y="270" text-anchor="start">θ</text>
<text class="label label-sm" x="130" y="178.2" text-anchor="end">r</text>
</g>
</svg>
<figcaption><strong>Diagram for R5</strong> (drawn with θ = π/3, r = 4, as in part (b)). The shaded region ABD is bounded by the arc AB (centre O), the straight piece BD and the arc DA (centre C).</figcaption>
</figure>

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

- [Examplicity — Circular measure (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/circular-measure) — diagram-led summary of the same seven sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for segment/composite-shape questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus, and the common mistakes listed above (degrees versus radians, calculator mode, sector versus segment perimeter) are confirmed by several independent sources. The original practice set (Q1–Q9) is written in the style of real 9709 questions. In the verified set, R3, R4, R5 and R6 carry exact Cambridge citations (Paper 11: June 2014 Q6, November 2011 Q5, November 2012 Q6, June 2015 Q5); R1, R2 and R7 come from the same end-of-chapter review set, which did not print a citation for them.
