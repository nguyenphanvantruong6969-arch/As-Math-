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

<figure class="graph" id="fig-cg-segment">
<svg viewBox="0 0 500 380" width="100%" role="img" aria-label="Points A(minus 1, 1) and B(3, 4) joined by a line segment, with a right-angled triangle whose legs are a horizontal change of 4 and a vertical change of 3. The midpoint M(1, 2.5) is marked halfway along the hypotenuse.">
<g class="panel" data-frame="-3 6 -1 6 50 30 405 315">
<path class="axis" d="M50 300H455"/>
<path class="axis" d="M185 345V30"/>
<path class="axis-head" d="M462 300L452 295.5L452 304.5Z"/>
<path class="axis-head" d="M185 23L180.5 33L189.5 33Z"/>
<text class="label label-sm" x="459" y="320" text-anchor="end">x</text>
<text class="label label-sm" x="195" y="34">y</text>
<path class="tick" d="M140 296.5V303.5"/>
<text class="tick-num" x="140" y="318" text-anchor="middle">−1</text>
<path class="tick" d="M230 296.5V303.5"/>
<text class="tick-num" x="230" y="318" text-anchor="middle">1</text>
<path class="tick" d="M320 296.5V303.5"/>
<text class="tick-num" x="320" y="318" text-anchor="middle">3</text>
<path class="tick" d="M181.5 255H188.5"/>
<text class="tick-num" x="174" y="259" text-anchor="end">1</text>
<path class="tick" d="M181.5 120H188.5"/>
<text class="tick-num" x="174" y="124" text-anchor="end">4</text>
<text class="tick-num" x="177" y="317" text-anchor="end">0</text>
<path class="guide" d="M140 255L320 255"/>
<path class="guide" d="M320 255L320 120"/>
<path class="curve" data-fn="line:0.75,1.75" d="M140 255L140.8 254.4L141.5 253.9L142.2 253.3L143 252.8L143.8 252.2L144.5 251.6L145.2 251.1L146 250.5L146.8 249.9L147.5 249.4L148.2 248.8L149 248.2L149.8 247.7L150.5 247.1L151.2 246.6L152 246L152.8 245.4L153.5 244.9L154.2 244.3L155 243.8L155.8 243.2L156.5 242.6L157.2 242.1L158 241.5L158.8 240.9L159.5 240.4L160.2 239.8L161 239.3L161.8 238.7L162.5 238.1L163.2 237.6L164 237L164.8 236.4L165.5 235.9L166.2 235.3L167 234.8L167.8 234.2L168.5 233.6L169.2 233.1L170 232.5L170.8 231.9L171.5 231.4L172.2 230.8L173 230.3L173.8 229.7L174.5 229.1L175.2 228.6L176 228L176.8 227.4L177.5 226.9L178.2 226.3L179 225.7L179.8 225.2L180.5 224.6L181.2 224.1L182 223.5L182.8 222.9L183.5 222.4L184.2 221.8L185 221.2L185.8 220.7L186.5 220.1L187.2 219.6L188 219L188.8 218.4L189.5 217.9L190.2 217.3L191 216.8L191.8 216.2L192.5 215.6L193.3 215.1L194 214.5L194.8 213.9L195.5 213.4L196.2 212.8L197 212.2L197.8 211.7L198.5 211.1L199.2 210.6L200 210L200.8 209.4L201.5 208.9L202.2 208.3L203 207.8L203.8 207.2L204.5 206.6L205.2 206.1L206 205.5L206.8 204.9L207.5 204.4L208.2 203.8L209 203.2L209.8 202.7L210.5 202.1L211.2 201.6L212 201L212.8 200.4L213.5 199.9L214.2 199.3L215 198.8L215.8 198.2L216.5 197.6L217.2 197.1L218 196.5L218.8 195.9L219.5 195.4L220.2 194.8L221 194.2L221.8 193.7L222.5 193.1L223.2 192.6L224 192L224.8 191.4L225.5 190.9L226.3 190.3L227 189.8L227.8 189.2L228.5 188.6L229.2 188.1L230 187.5L230.8 186.9L231.5 186.4L232.2 185.8L233 185.2L233.8 184.7L234.5 184.1L235.3 183.6L236 183L236.8 182.4L237.5 181.9L238.2 181.3L239 180.8L239.8 180.2L240.5 179.6L241.2 179.1L242 178.5L242.8 177.9L243.5 177.4L244.2 176.8L245 176.2L245.7 175.7L246.5 175.1L247.2 174.6L248 174L248.7 173.4L249.5 172.9L250.2 172.3L251 171.8L251.8 171.2L252.5 170.6L253.2 170.1L254 169.5L254.8 168.9L255.5 168.4L256.2 167.8L257 167.2L257.8 166.7L258.5 166.1L259.2 165.6L260 165L260.8 164.4L261.5 163.9L262.2 163.3L263 162.8L263.8 162.2L264.5 161.6L265.2 161.1L266 160.5L266.8 159.9L267.5 159.4L268.2 158.8L269 158.2L269.8 157.7L270.5 157.1L271.2 156.6L272 156L272.8 155.4L273.5 154.9L274.2 154.3L275 153.8L275.8 153.2L276.5 152.6L277.2 152.1L278 151.5L278.8 150.9L279.5 150.4L280.2 149.8L281 149.2L281.8 148.7L282.5 148.1L283.2 147.6L284 147L284.8 146.4L285.5 145.9L286.2 145.3L287 144.8L287.8 144.2L288.5 143.6L289.2 143.1L290 142.5L290.8 141.9L291.5 141.4L292.2 140.8L293 140.2L293.8 139.7L294.5 139.1L295.2 138.6L296 138L296.8 137.4L297.5 136.9L298.2 136.3L299 135.8L299.8 135.2L300.5 134.6L301.2 134.1L302 133.5L302.8 132.9L303.5 132.4L304.2 131.8L305 131.2L305.8 130.7L306.5 130.1L307.2 129.6L308 129L308.8 128.4L309.5 127.9L310.2 127.3L311 126.8L311.8 126.2L312.5 125.6L313.2 125.1L314 124.5L314.8 123.9L315.5 123.4L316.2 122.8L317 122.2L317.8 121.7L318.5 121.1L319.2 120.6L320 120"/>
<circle class="point" data-id="A" cx="140" cy="255" r="4.6"/>
<circle class="point" data-id="B" cx="320" cy="120" r="4.6"/>
<circle class="point-key" data-id="M" cx="230" cy="187.5" r="4.6"/>
<circle class="point-open" data-id="C" cx="320" cy="255" r="4.6"/>
<text class="label label-sm" x="132" y="259" text-anchor="end">A(−1, 1)</text>
<text class="label label-sm" x="328" y="116" text-anchor="start">B(3, 4)</text>
<text class="label label-sm label-work" x="240" y="205.5" text-anchor="start">M(1, 2.5)</text>
<text class="label label-sm" x="230" y="273" text-anchor="middle">Δx = 4</text>
<text class="label label-sm" x="330" y="191.5" text-anchor="start">Δy = 3</text>
<text class="label label-sm label-work" x="212" y="138" text-anchor="end">AB = 5</text>
</g>
</svg>
<figcaption><strong>One right-angled triangle gives all three quantities.</strong> Δx = 3 − (−1) = 4 and Δy = 4 − 1 = 3, so AB = √(4² + 3²) = 5, the gradient is Δy/Δx = 3/4, and the midpoint averages each coordinate: ((−1 + 3)/2, (1 + 4)/2) = (1, 2.5).</figcaption>
</figure>

### Step 2 — Midpoint of a line segment

The midpoint is simply the **average** of the two $x$-coordinates and the average of the two $y$-coordinates:
$$M=\left(\frac{x_1+x_2}{2},\ \frac{y_1+y_2}{2}\right)$$

### Step 3 — Gradient of a line segment

$$m=\frac{y_2-y_1}{x_2-x_1}$$
Be consistent with the order of subtraction — $y_2-y_1$ over $x_2-x_1$, not $y_1-y_2$ over $x_2-x_1$ (mixing the order is a very easy sign slip to make).

### Step 4 — Parallel and perpendicular lines

- **Parallel:** $m_1=m_2$ — same steepness, never meet **unless the two equations describe the same line (coincident lines)**, in which case they meet everywhere.
- **Perpendicular:** $m_1\times m_2=-1$ — equivalently, $m_2=-\dfrac{1}{m_1}$: to get a perpendicular gradient, **flip the fraction and change the sign**.

<figure class="graph" id="fig-cg-parallel-perp">
<svg viewBox="0 0 460 420" width="100%" role="img" aria-label="Three lines. The black line y equals 2x minus 3 and the blue line y equals 2x plus 2 are parallel with gradient 2. The dashed line y equals minus one half x plus 2 has gradient minus one half and crosses the black line at P(2, 1) at right angles.">
<g class="panel" data-frame="-4 8 -4 8 50 30 360 360">
<path class="axis" d="M50 270H410"/>
<path class="axis" d="M170 390V30"/>
<path class="axis-head" d="M417 270L407 265.5L407 274.5Z"/>
<path class="axis-head" d="M170 23L165.5 33L174.5 33Z"/>
<text class="label label-sm" x="414" y="290" text-anchor="end">x</text>
<text class="label label-sm" x="180" y="34">y</text>
<path class="tick" d="M110 266.5V273.5"/>
<text class="tick-num" x="110" y="288" text-anchor="middle">−2</text>
<path class="tick" d="M230 266.5V273.5"/>
<text class="tick-num" x="230" y="288" text-anchor="middle">2</text>
<path class="tick" d="M290 266.5V273.5"/>
<text class="tick-num" x="290" y="288" text-anchor="middle">4</text>
<path class="tick" d="M350 266.5V273.5"/>
<text class="tick-num" x="350" y="288" text-anchor="middle">6</text>
<path class="tick" d="M166.5 330H173.5"/>
<text class="tick-num" x="159" y="334" text-anchor="end">−2</text>
<path class="tick" d="M166.5 210H173.5"/>
<text class="tick-num" x="159" y="214" text-anchor="end">2</text>
<path class="tick" d="M166.5 150H173.5"/>
<text class="tick-num" x="159" y="154" text-anchor="end">4</text>
<path class="tick" d="M166.5 90H173.5"/>
<text class="tick-num" x="159" y="94" text-anchor="end">6</text>
<text class="tick-num" x="162" y="287" text-anchor="end">0</text>
<path class="curve" data-fn="line:2,-3" d="M155 390L155 390L156.5 387L158 384L159.5 381L161 378L162.5 375L164 372L165.5 369L167 366L168.5 363L170 360L171.5 357L173 354L174.5 351L176 348L177.5 345L179 342L180.5 339L182 336L183.5 333L185 330L186.5 327L188 324L189.5 321L191 318L192.5 315L194 312L195.5 309L197 306L198.5 303L200 300L201.5 297L203 294L204.5 291L206 288L207.5 285L209 282L210.5 279L212 276L213.5 273L215 270L216.5 267L218 264L219.5 261L221 258L222.5 255L224 252L225.5 249L227 246L228.5 243L230 240L231.5 237L233 234L234.5 231L236 228L237.5 225L239 222L240.5 219L242 216L243.5 213L245 210L246.5 207L248 204L249.5 201L251 198L252.5 195L254 192L255.5 189L257 186L258.5 183L260 180L261.5 177L263 174L264.5 171L266 168L267.5 165L269 162L270.5 159L272 156L273.5 153L275 150L276.5 147L278 144L279.5 141L281 138L282.5 135L284 132L285.5 129L287 126L288.5 123L290 120L291.5 117L293 114L294.5 111L296 108L297.5 105L299 102L300.5 99L302 96L303.5 93L305 90L306.5 87L308 84L309.5 81L311 78L312.5 75L314 72L315.5 69L317 66L318.5 63L320 60L321.5 57L323 54L324.5 51L326 48L327.5 45L329 42L330.5 39L332 36L333.5 33L335 30L335 30"/>
<path class="curve-2" data-fn="line:2,2" d="M80 390L80 390L81.5 387L83 384L84.5 381L86 378L87.5 375L89 372L90.5 369L92 366L93.5 363L95 360L96.5 357L98 354L99.5 351L101 348L102.5 345L104 342L105.5 339L107 336L108.5 333L110 330L111.5 327L113 324L114.5 321L116 318L117.5 315L119 312L120.5 309L122 306L123.5 303L125 300L126.5 297L128 294L129.5 291L131 288L132.5 285L134 282L135.5 279L137 276L138.5 273L140 270L141.5 267L143 264L144.5 261L146 258L147.5 255L149 252L150.5 249L152 246L153.5 243L155 240L156.5 237L158 234L159.5 231L161 228L162.5 225L164 222L165.5 219L167 216L168.5 213L170 210L171.5 207L173 204L174.5 201L176 198L177.5 195L179 192L180.5 189L182 186L183.5 183L185 180L186.5 177L188 174L189.5 171L191 168L192.5 165L194 162L195.5 159L197 156L198.5 153L200 150L201.5 147L203 144L204.5 141L206 138L207.5 135L209 132L210.5 129L212 126L213.5 123L215 120L216.5 117L218 114L219.5 111L221 108L222.5 105L224 102L225.5 99L227 96L228.5 93L230 90L231.5 87L233 84L234.5 81L236 78L237.5 75L239 72L240.5 69L242 66L243.5 63L245 60L246.5 57L248 54L249.5 51L251 48L252.5 45L254 42L255.5 39L257 36L258.5 33L260 30L260 30"/>
<path class="curve-3" data-fn="line:-0.5,2" d="M50 150L51.5 150.8L53 151.5L54.5 152.2L56 153L57.5 153.8L59 154.5L60.5 155.2L62 156L63.5 156.8L65 157.5L66.5 158.2L68 159L69.5 159.8L71 160.5L72.5 161.2L74 162L75.5 162.8L77 163.5L78.5 164.2L80 165L81.5 165.8L83 166.5L84.5 167.2L86 168L87.5 168.8L89 169.5L90.5 170.2L92 171L93.5 171.8L95 172.5L96.5 173.2L98 174L99.5 174.8L101 175.5L102.5 176.2L104 177L105.5 177.8L107 178.5L108.5 179.2L110 180L111.5 180.8L113 181.5L114.5 182.2L116 183L117.5 183.8L119 184.5L120.5 185.2L122 186L123.5 186.7L125 187.5L126.5 188.3L128 189L129.5 189.8L131 190.5L132.5 191.2L134 192L135.5 192.8L137 193.5L138.5 194.2L140 195L141.5 195.8L143 196.5L144.5 197.2L146 198L147.5 198.8L149 199.5L150.5 200.2L152 201L153.5 201.8L155 202.5L156.5 203.2L158 204L159.5 204.8L161 205.5L162.5 206.2L164 207L165.5 207.8L167 208.5L168.5 209.2L170 210L171.5 210.8L173 211.5L174.5 212.2L176 213L177.5 213.8L179 214.5L180.5 215.2L182 216L183.5 216.7L185 217.5L186.5 218.2L188 219L189.5 219.8L191 220.5L192.5 221.2L194 222L195.5 222.8L197 223.5L198.5 224.2L200 225L201.5 225.8L203 226.5L204.5 227.3L206 228L207.5 228.8L209 229.5L210.5 230.2L212 231L213.5 231.8L215 232.5L216.5 233.2L218 234L219.5 234.8L221 235.5L222.5 236.2L224 237L225.5 237.7L227 238.5L228.5 239.2L230 240L231.5 240.8L233 241.5L234.5 242.2L236 243L237.5 243.8L239 244.5L240.5 245.2L242 246L243.5 246.8L245 247.5L246.5 248.3L248 249L249.5 249.8L251 250.5L252.5 251.2L254 252L255.5 252.8L257 253.5L258.5 254.2L260 255L261.5 255.8L263 256.5L264.5 257.2L266 258L267.5 258.8L269 259.5L270.5 260.2L272 261L273.5 261.8L275 262.5L276.5 263.2L278 264L279.5 264.8L281 265.5L282.5 266.2L284 267L285.5 267.8L287 268.5L288.5 269.2L290 270L291.5 270.8L293 271.5L294.5 272.2L296 273L297.5 273.8L299 274.5L300.5 275.2L302 276L303.5 276.8L305 277.5L306.5 278.2L308 279L309.5 279.8L311 280.5L312.5 281.2L314 282L315.5 282.8L317 283.5L318.5 284.2L320 285L321.5 285.8L323 286.5L324.5 287.2L326 288L327.5 288.8L329 289.5L330.5 290.3L332 291L333.5 291.8L335 292.5L336.5 293.2L338 294L339.5 294.8L341 295.5L342.5 296.2L344 297L345.5 297.8L347 298.5L348.5 299.2L350 300L351.5 300.8L353 301.5L354.5 302.2L356 303L357.5 303.8L359 304.5L360.5 305.2L362 306L363.5 306.8L365 307.5L366.5 308.2L368 309L369.5 309.7L371 310.5L372.5 311.2L374 312L375.5 312.8L377 313.5L378.5 314.2L380 315L381.5 315.8L383 316.5L384.5 317.2L386 318L387.5 318.8L389 319.5L390.5 320.2L392 321L393.5 321.8L395 322.5L396.5 323.2L398 324L399.5 324.8L401 325.5L402.5 326.2L404 327L405.5 327.8L407 328.5L408.5 329.2L410 330"/>
<circle class="point-key" data-id="P" cx="230" cy="240" r="4.6"/>
<circle class="point" data-id="Q" cx="200" cy="150" r="4.6"/>
<text class="label label-sm" x="313" y="90" text-anchor="start">y = 2x − 3,  m = 2</text>
<text class="label label-sm" x="227" y="54" text-anchor="end">y = 2x + 2,  m = 2</text>
<text class="label label-sm label-work" x="290" y="195" text-anchor="start">y = −½x + 2,  m = −½</text>
<text class="label label-sm" x="242" y="228" text-anchor="start">P(2, 1)</text>
<text class="label label-sm" x="188" y="154" text-anchor="end">Q(1, 4)</text>
</g>
</svg>
<figcaption><strong>Parallel: equal gradients. Perpendicular: gradients multiply to −1.</strong> 2 × (−½) = −1. The line through P(2, 1) perpendicular to y = 2x − 3 is y − 1 = −½(x − 2); the line through Q(1, 4) parallel to it is y − 4 = 2(x − 1).</figcaption>
</figure>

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

<figure class="graph" id="fig-cg-bisector">
<svg viewBox="0 0 440 400" width="100%" role="img" aria-label="Segment AB from A(1, minus 1) to B(5, 3) in black and its perpendicular bisector y equals minus x plus 4 in blue, passing through the midpoint M(3, 1). Two points on the bisector, P(1, 3) and Q(4, 0), are joined by dashed lines to A and B and are equally far from each end.">
<g class="panel" data-frame="-1 7 -2 6 60 30 320 320">
<path class="axis" d="M60 270H380"/>
<path class="axis" d="M100 350V30"/>
<path class="axis-head" d="M387 270L377 265.5L377 274.5Z"/>
<path class="axis-head" d="M100 23L95.5 33L104.5 33Z"/>
<text class="label label-sm" x="384" y="290" text-anchor="end">x</text>
<text class="label label-sm" x="110" y="34">y</text>
<path class="tick" d="M140 266.5V273.5"/>
<text class="tick-num" x="140" y="288" text-anchor="middle">1</text>
<path class="tick" d="M220 266.5V273.5"/>
<text class="tick-num" x="220" y="288" text-anchor="middle">3</text>
<path class="tick" d="M300 266.5V273.5"/>
<text class="tick-num" x="300" y="288" text-anchor="middle">5</text>
<path class="tick" d="M96.5 310H103.5"/>
<text class="tick-num" x="89" y="314" text-anchor="end">−1</text>
<path class="tick" d="M96.5 230H103.5"/>
<text class="tick-num" x="89" y="234" text-anchor="end">1</text>
<path class="tick" d="M96.5 150H103.5"/>
<text class="tick-num" x="89" y="154" text-anchor="end">3</text>
<text class="tick-num" x="92" y="287" text-anchor="end">0</text>
<path class="curve" data-fn="line:1,-2" d="M140 310L140.7 309.3L141.3 308.7L142 308L142.7 307.3L143.3 306.7L144 306L144.7 305.3L145.3 304.7L146 304L146.7 303.3L147.3 302.7L148 302L148.7 301.3L149.3 300.7L150 300L150.7 299.3L151.3 298.7L152 298L152.7 297.3L153.3 296.7L154 296L154.7 295.3L155.3 294.7L156 294L156.7 293.3L157.3 292.7L158 292L158.7 291.3L159.3 290.7L160 290L160.7 289.3L161.3 288.7L162 288L162.7 287.3L163.3 286.7L164 286L164.7 285.3L165.3 284.7L166 284L166.7 283.3L167.3 282.7L168 282L168.7 281.3L169.3 280.7L170 280L170.7 279.3L171.3 278.7L172 278L172.7 277.3L173.3 276.7L174 276L174.7 275.3L175.3 274.7L176 274L176.7 273.3L177.3 272.7L178 272L178.7 271.3L179.3 270.7L180 270L180.7 269.3L181.3 268.7L182 268L182.7 267.3L183.3 266.7L184 266L184.7 265.3L185.3 264.7L186 264L186.7 263.3L187.3 262.7L188 262L188.7 261.3L189.3 260.7L190 260L190.7 259.3L191.3 258.7L192 258L192.7 257.3L193.3 256.7L194 256L194.7 255.3L195.3 254.7L196 254L196.7 253.3L197.3 252.7L198 252L198.7 251.3L199.3 250.7L200 250L200.7 249.3L201.3 248.7L202 248L202.7 247.3L203.3 246.7L204 246L204.7 245.3L205.3 244.7L206 244L206.7 243.3L207.3 242.7L208 242L208.7 241.3L209.3 240.7L210 240L210.7 239.3L211.3 238.7L212 238L212.7 237.3L213.3 236.7L214 236L214.7 235.3L215.3 234.7L216 234L216.7 233.3L217.3 232.7L218 232L218.7 231.3L219.3 230.7L220 230L220.7 229.3L221.3 228.7L222 228L222.7 227.3L223.3 226.7L224 226L224.7 225.3L225.3 224.7L226 224L226.7 223.3L227.3 222.7L228 222L228.7 221.3L229.3 220.7L230 220L230.7 219.3L231.3 218.7L232 218L232.7 217.3L233.3 216.7L234 216L234.7 215.3L235.3 214.7L236 214L236.7 213.3L237.3 212.7L238 212L238.7 211.3L239.3 210.7L240 210L240.7 209.3L241.3 208.7L242 208L242.7 207.3L243.3 206.7L244 206L244.7 205.3L245.3 204.7L246 204L246.7 203.3L247.3 202.7L248 202L248.7 201.3L249.3 200.7L250 200L250.7 199.3L251.3 198.7L252 198L252.7 197.3L253.3 196.7L254 196L254.7 195.3L255.3 194.7L256 194L256.7 193.3L257.3 192.7L258 192L258.7 191.3L259.3 190.7L260 190L260.7 189.3L261.3 188.7L262 188L262.7 187.3L263.3 186.7L264 186L264.7 185.3L265.3 184.7L266 184L266.7 183.3L267.3 182.7L268 182L268.7 181.3L269.3 180.7L270 180L270.7 179.3L271.3 178.7L272 178L272.7 177.3L273.3 176.7L274 176L274.7 175.3L275.3 174.7L276 174L276.7 173.3L277.3 172.7L278 172L278.7 171.3L279.3 170.7L280 170L280.7 169.3L281.3 168.7L282 168L282.7 167.3L283.3 166.7L284 166L284.7 165.3L285.3 164.7L286 164L286.7 163.3L287.3 162.7L288 162L288.7 161.3L289.3 160.7L290 160L290.7 159.3L291.3 158.7L292 158L292.7 157.3L293.3 156.7L294 156L294.7 155.3L295.3 154.7L296 154L296.7 153.3L297.3 152.7L298 152L298.7 151.3L299.3 150.7L300 150"/>
<path class="curve-2" data-fn="line:-1,4" d="M60 70L61.3 71.3L62.7 72.7L64 74L65.3 75.3L66.7 76.7L68 78L69.3 79.3L70.7 80.7L72 82L73.3 83.3L74.7 84.7L76 86L77.3 87.3L78.7 88.7L80 90L81.3 91.3L82.7 92.7L84 94L85.3 95.3L86.7 96.7L88 98L89.3 99.3L90.7 100.7L92 102L93.3 103.3L94.7 104.7L96 106L97.3 107.3L98.7 108.7L100 110L101.3 111.3L102.7 112.7L104 114L105.3 115.3L106.7 116.7L108 118L109.3 119.3L110.7 120.7L112 122L113.3 123.3L114.7 124.7L116 126L117.3 127.3L118.7 128.7L120 130L121.3 131.3L122.7 132.7L124 134L125.3 135.3L126.7 136.7L128 138L129.3 139.3L130.7 140.7L132 142L133.3 143.3L134.7 144.7L136 146L137.3 147.3L138.7 148.7L140 150L141.3 151.3L142.7 152.7L144 154L145.3 155.3L146.7 156.7L148 158L149.3 159.3L150.7 160.7L152 162L153.3 163.3L154.7 164.7L156 166L157.3 167.3L158.7 168.7L160 170L161.3 171.3L162.7 172.7L164 174L165.3 175.3L166.7 176.7L168 178L169.3 179.3L170.7 180.7L172 182L173.3 183.3L174.7 184.7L176 186L177.3 187.3L178.7 188.7L180 190L181.3 191.3L182.7 192.7L184 194L185.3 195.3L186.7 196.7L188 198L189.3 199.3L190.7 200.7L192 202L193.3 203.3L194.7 204.7L196 206L197.3 207.3L198.7 208.7L200 210L201.3 211.3L202.7 212.7L204 214L205.3 215.3L206.7 216.7L208 218L209.3 219.3L210.7 220.7L212 222L213.3 223.3L214.7 224.7L216 226L217.3 227.3L218.7 228.7L220 230L221.3 231.3L222.7 232.7L224 234L225.3 235.3L226.7 236.7L228 238L229.3 239.3L230.7 240.7L232 242L233.3 243.3L234.7 244.7L236 246L237.3 247.3L238.7 248.7L240 250L241.3 251.3L242.7 252.7L244 254L245.3 255.3L246.7 256.7L248 258L249.3 259.3L250.7 260.7L252 262L253.3 263.3L254.7 264.7L256 266L257.3 267.3L258.7 268.7L260 270L261.3 271.3L262.7 272.7L264 274L265.3 275.3L266.7 276.7L268 278L269.3 279.3L270.7 280.7L272 282L273.3 283.3L274.7 284.7L276 286L277.3 287.3L278.7 288.7L280 290L281.3 291.3L282.7 292.7L284 294L285.3 295.3L286.7 296.7L288 298L289.3 299.3L290.7 300.7L292 302L293.3 303.3L294.7 304.7L296 306L297.3 307.3L298.7 308.7L300 310L301.3 311.3L302.7 312.7L304 314L305.3 315.3L306.7 316.7L308 318L309.3 319.3L310.7 320.7L312 322L313.3 323.3L314.7 324.7L316 326L317.3 327.3L318.7 328.7L320 330L321.3 331.3L322.7 332.7L324 334L325.3 335.3L326.7 336.7L328 338L329.3 339.3L330.7 340.7L332 342L333.3 343.3L334.7 344.7L336 346L337.3 347.3L338.7 348.7L340 350L340 350"/>
<path class="guide" d="M140 150L140 310"/>
<path class="guide" d="M140 150L300 150"/>
<path class="guide" d="M260 270L140 310"/>
<path class="guide" d="M260 270L300 150"/>
<circle class="point" data-id="A" cx="140" cy="310" r="4.6"/>
<circle class="point" data-id="B" cx="300" cy="150" r="4.6"/>
<circle class="point-key" data-id="M" cx="220" cy="230" r="4.6"/>
<circle class="point" data-id="P" cx="140" cy="150" r="4.6"/>
<circle class="point" data-id="Q" cx="260" cy="270" r="4.6"/>
<text class="label label-sm" x="148" y="326" text-anchor="start">A(1, −1)</text>
<text class="label label-sm" x="308" y="154" text-anchor="start">B(5, 3)</text>
<text class="label label-sm label-work" x="228" y="222" text-anchor="start">M(3, 1)</text>
<text class="label label-sm" x="132" y="142" text-anchor="end">P</text>
<text class="label label-sm" x="268" y="288" text-anchor="start">Q</text>
</g>
</svg>
<figcaption><strong>Perpendicular bisector = every point equally far from A and B.</strong> AB has gradient 1 and midpoint (3, 1), so the bisector has gradient −1: y − 1 = −(x − 3), i.e. y = −x + 4. Any point on it has equal distances to A and B: PA = PB = 4 for P(1, 3), QA = QB = √10 for Q(4, 0).</figcaption>
</figure>

### Step 6 — The equation of a circle

**Centre-radius form:** $(x-a)^2+(y-b)^2=r^2$ — literally "distance from $(x,y)$ to the centre $(a,b)$ equals $r$," Step 1's distance formula squared.

**Expanded form:** $x^2+y^2+2gx+2fy+c=0$. To get back to centre-radius form, complete the square **twice** — once for the $x$-terms, once for the $y$-terms (exactly the [Quadratics](01-Quadratics.md) Step 2 method, just done twice in one line):
$$x^2+2gx+y^2+2fy+c=0 \implies (x+g)^2-g^2+(y+f)^2-f^2+c=0 \implies (x+g)^2+(y+f)^2=g^2+f^2-c$$
So centre $=(-g,-f)$ (note the **negative** sign — easy to miss, and the exact mistake named in Common mistakes below) and radius $=\sqrt{g^2+f^2-c}$.

<figure class="graph" id="fig-cg-circle">
<svg viewBox="0 0 470 440" width="100%" role="img" aria-label="A circle with centre (3, minus 1) and radius 5. A dashed radius runs from the centre to the point (7, 2). The circle crosses the y-axis at (0, 3) and (0, minus 5).">
<g class="panel" data-frame="-4 10 -8 6 60 30 350 350">
<path class="axis" d="M60 180H410"/>
<path class="axis" d="M160 380V30"/>
<path class="axis-head" d="M417 180L407 175.5L407 184.5Z"/>
<path class="axis-head" d="M160 23L155.5 33L164.5 33Z"/>
<text class="label label-sm" x="414" y="200" text-anchor="end">x</text>
<text class="label label-sm" x="170" y="34">y</text>
<path class="tick" d="M110 176.5V183.5"/>
<text class="tick-num" x="110" y="198" text-anchor="middle">−2</text>
<path class="tick" d="M235 176.5V183.5"/>
<text class="tick-num" x="235" y="198" text-anchor="middle">3</text>
<path class="tick" d="M360 176.5V183.5"/>
<text class="tick-num" x="360" y="198" text-anchor="middle">8</text>
<path class="tick" d="M156.5 305H163.5"/>
<text class="tick-num" x="149" y="309" text-anchor="end">−5</text>
<path class="tick" d="M156.5 105H163.5"/>
<text class="tick-num" x="149" y="109" text-anchor="end">3</text>
<text class="tick-num" x="152" y="197" text-anchor="end">0</text>
<path class="curve" data-fn="circ:3,-1,25" d="M360 205L360 202.8L359.9 200.6L359.8 198.5L359.7 196.3L359.5 194.1L359.3 191.9L359.1 189.8L358.8 187.6L358.5 185.4L358.1 183.3L357.7 181.1L357.3 179L356.8 176.9L356.3 174.8L355.7 172.6L355.2 170.5L354.5 168.5L353.9 166.4L353.2 164.3L352.5 162.2L351.7 160.2L350.9 158.2L350.1 156.2L349.2 154.2L348.3 152.2L347.3 150.2L346.4 148.3L345.4 146.3L344.3 144.4L343.3 142.5L342.1 140.6L341 138.8L339.8 136.9L338.6 135.1L337.4 133.3L336.1 131.5L334.8 129.8L333.5 128L332.1 126.3L330.8 124.7L329.3 123L327.9 121.4L326.4 119.8L324.9 118.2L323.4 116.6L321.8 115.1L320.2 113.6L318.6 112.1L317 110.7L315.3 109.2L313.7 107.9L312 106.5L310.2 105.2L308.5 103.9L306.7 102.6L304.9 101.4L303.1 100.2L301.2 99L299.4 97.9L297.5 96.7L295.6 95.7L293.7 94.6L291.7 93.6L289.8 92.7L287.8 91.7L285.8 90.8L283.8 89.9L281.8 89.1L279.8 88.3L277.8 87.5L275.7 86.8L273.6 86.1L271.5 85.5L269.5 84.8L267.4 84.3L265.2 83.7L263.1 83.2L261 82.7L258.9 82.3L256.7 81.9L254.6 81.5L252.4 81.2L250.2 80.9L248.1 80.7L245.9 80.5L243.7 80.3L241.5 80.2L239.4 80.1L237.2 80L235 80L232.8 80L230.6 80.1L228.5 80.2L226.3 80.3L224.1 80.5L221.9 80.7L219.8 80.9L217.6 81.2L215.4 81.5L213.3 81.9L211.1 82.3L209 82.7L206.9 83.2L204.8 83.7L202.6 84.3L200.5 84.8L198.5 85.5L196.4 86.1L194.3 86.8L192.2 87.5L190.2 88.3L188.2 89.1L186.2 89.9L184.2 90.8L182.2 91.7L180.2 92.7L178.3 93.6L176.3 94.6L174.4 95.7L172.5 96.7L170.6 97.9L168.8 99L166.9 100.2L165.1 101.4L163.3 102.6L161.5 103.9L159.8 105.2L158 106.5L156.3 107.9L154.7 109.2L153 110.7L151.4 112.1L149.8 113.6L148.2 115.1L146.6 116.6L145.1 118.2L143.6 119.8L142.1 121.4L140.7 123L139.2 124.7L137.9 126.3L136.5 128L135.2 129.8L133.9 131.5L132.6 133.3L131.4 135.1L130.2 136.9L129 138.8L127.9 140.6L126.7 142.5L125.7 144.4L124.6 146.3L123.6 148.3L122.7 150.2L121.7 152.2L120.8 154.2L119.9 156.2L119.1 158.2L118.3 160.2L117.5 162.2L116.8 164.3L116.1 166.4L115.5 168.5L114.8 170.5L114.3 172.6L113.7 174.8L113.2 176.9L112.7 179L112.3 181.1L111.9 183.3L111.5 185.4L111.2 187.6L110.9 189.8L110.7 191.9L110.5 194.1L110.3 196.3L110.2 198.5L110.1 200.6L110 202.8L110 205L110 207.2L110.1 209.4L110.2 211.5L110.3 213.7L110.5 215.9L110.7 218.1L110.9 220.2L111.2 222.4L111.5 224.6L111.9 226.7L112.3 228.9L112.7 231L113.2 233.1L113.7 235.2L114.3 237.4L114.8 239.5L115.5 241.5L116.1 243.6L116.8 245.7L117.5 247.8L118.3 249.8L119.1 251.8L119.9 253.8L120.8 255.8L121.7 257.8L122.7 259.8L123.6 261.7L124.6 263.7L125.7 265.6L126.7 267.5L127.9 269.4L129 271.2L130.2 273.1L131.4 274.9L132.6 276.7L133.9 278.5L135.2 280.2L136.5 282L137.9 283.7L139.2 285.3L140.7 287L142.1 288.6L143.6 290.2L145.1 291.8L146.6 293.4L148.2 294.9L149.8 296.4L151.4 297.9L153 299.3L154.7 300.8L156.3 302.1L158 303.5L159.8 304.8L161.5 306.1L163.3 307.4L165.1 308.6L166.9 309.8L168.8 311L170.6 312.1L172.5 313.3L174.4 314.3L176.3 315.4L178.3 316.4L180.2 317.3L182.2 318.3L184.2 319.2L186.2 320.1L188.2 320.9L190.2 321.7L192.2 322.5L194.3 323.2L196.4 323.9L198.5 324.5L200.5 325.2L202.6 325.7L204.8 326.3L206.9 326.8L209 327.3L211.1 327.7L213.3 328.1L215.4 328.5L217.6 328.8L219.8 329.1L221.9 329.3L224.1 329.5L226.3 329.7L228.5 329.8L230.6 329.9L232.8 330L235 330L237.2 330L239.4 329.9L241.5 329.8L243.7 329.7L245.9 329.5L248.1 329.3L250.2 329.1L252.4 328.8L254.6 328.5L256.7 328.1L258.9 327.7L261 327.3L263.1 326.8L265.2 326.3L267.4 325.7L269.5 325.2L271.5 324.5L273.6 323.9L275.7 323.2L277.8 322.5L279.8 321.7L281.8 320.9L283.8 320.1L285.8 319.2L287.8 318.3L289.8 317.3L291.7 316.4L293.7 315.4L295.6 314.3L297.5 313.3L299.4 312.1L301.2 311L303.1 309.8L304.9 308.6L306.7 307.4L308.5 306.1L310.2 304.8L312 303.5L313.7 302.1L315.3 300.8L317 299.3L318.6 297.9L320.2 296.4L321.8 294.9L323.4 293.4L324.9 291.8L326.4 290.2L327.9 288.6L329.3 287L330.8 285.3L332.1 283.7L333.5 282L334.8 280.2L336.1 278.5L337.4 276.7L338.6 274.9L339.8 273.1L341 271.2L342.1 269.4L343.3 267.5L344.3 265.6L345.4 263.7L346.4 261.7L347.3 259.8L348.3 257.8L349.2 255.8L350.1 253.8L350.9 251.8L351.7 249.8L352.5 247.8L353.2 245.7L353.9 243.6L354.5 241.5L355.2 239.5L355.7 237.4L356.3 235.2L356.8 233.1L357.3 231L357.7 228.9L358.1 226.7L358.5 224.6L358.8 222.4L359.1 220.2L359.3 218.1L359.5 215.9L359.7 213.7L359.8 211.5L359.9 209.4L360 207.2L360 205"/>
<path class="dim" d="M235 205L335 130"/>
<circle class="point-key" data-id="centre" cx="235" cy="205" r="4.6"/>
<circle class="point" data-id="P" cx="335" cy="130" r="4.6"/>
<circle class="point" data-id="yint-up" cx="160" cy="105" r="4.6"/>
<circle class="point" data-id="yint-down" cx="160" cy="305" r="4.6"/>
<text class="label label-sm label-work" x="227" y="223" text-anchor="end">centre (3, −1)</text>
<text class="label label-sm" x="343" y="126" text-anchor="start">(7, 2)</text>
<text class="label label-sm label-work" x="296" y="170" text-anchor="start">r = 5</text>
<text class="label label-sm" x="152" y="99" text-anchor="end">(0, 3)</text>
<text class="label label-sm" x="152" y="321" text-anchor="end">(0, −5)</text>
</g>
</svg>
<figcaption><strong>Centre and radius are read straight from the equation.</strong> (x − 3)² + (y + 1)² = 25 has centre (3, −1) and radius 5. Expanded it is x² + y² − 6x + 2y − 15 = 0. Setting x = 0 gives (y + 1)² = 16, so the y-intercepts are y = 3 and y = −5.</figcaption>
</figure>

### Step 7 — Elementary circle geometry facts (your tools for Step 8–9)

- **Tangent ⊥ radius:** the tangent to a circle at any point is always perpendicular to the radius drawn to that point.
- **Angle in a semicircle $=90°$:** if $AB$ is a diameter of a circle, then for **any** other point $C$ on the circle, $\angle ACB=90°$ (and the converse: if $\angle ACB=90°$, then $AB$ must be a diameter of the circle through $A,B,C$).
- **Symmetry:** the perpendicular bisector of **any** chord of a circle always passes through the centre (the centre is equidistant from every point on the circle, so it must lie on the set of points equidistant from the chord's two endpoints — exactly the definition of that chord's perpendicular bisector).

<figure class="graph" id="fig-cg-tangent-point">
<svg viewBox="0 0 450 430" width="100%" role="img" aria-label="A circle with centre C(1, 2) and radius 5. A dashed radius goes to T(4, 6) with gradient 4 over 3, and the blue tangent line at T has gradient minus 3 over 4, perpendicular to the radius.">
<g class="panel" data-frame="-6 10 -4 12 50 30 352 352">
<path class="axis" d="M50 294H402"/>
<path class="axis" d="M182 382V30"/>
<path class="axis-head" d="M409 294L399 289.5L399 298.5Z"/>
<path class="axis-head" d="M182 23L177.5 33L186.5 33Z"/>
<text class="label label-sm" x="406" y="314" text-anchor="end">x</text>
<text class="label label-sm" x="192" y="34">y</text>
<path class="tick" d="M94 290.5V297.5"/>
<text class="tick-num" x="94" y="312" text-anchor="middle">−4</text>
<path class="tick" d="M270 290.5V297.5"/>
<text class="tick-num" x="270" y="312" text-anchor="middle">4</text>
<path class="tick" d="M358 290.5V297.5"/>
<text class="tick-num" x="358" y="312" text-anchor="middle">8</text>
<path class="tick" d="M178.5 338H185.5"/>
<text class="tick-num" x="171" y="342" text-anchor="end">−2</text>
<path class="tick" d="M178.5 162H185.5"/>
<text class="tick-num" x="171" y="166" text-anchor="end">6</text>
<path class="tick" d="M178.5 74H185.5"/>
<text class="tick-num" x="171" y="78" text-anchor="end">10</text>
<text class="tick-num" x="174" y="311" text-anchor="end">0</text>
<path class="curve" data-fn="circ:1,2,25" d="M314 250L314 248.1L313.9 246.2L313.8 244.2L313.7 242.3L313.6 240.4L313.4 238.5L313.2 236.6L312.9 234.7L312.6 232.8L312.3 230.9L312 229L311.6 227.1L311.2 225.3L310.7 223.4L310.3 221.5L309.7 219.7L309.2 217.8L308.6 216L308 214.2L307.4 212.4L306.7 210.6L306 208.8L305.3 207L304.5 205.3L303.7 203.5L302.9 201.8L302 200.1L301.1 198.4L300.2 196.7L299.3 195L298.3 193.3L297.3 191.7L296.3 190.1L295.2 188.5L294.1 186.9L293 185.3L291.8 183.8L290.7 182.3L289.5 180.8L288.3 179.3L287 177.8L285.7 176.4L284.4 175L283.1 173.6L281.8 172.2L280.4 170.9L279 169.6L277.6 168.3L276.2 167L274.7 165.7L273.2 164.5L271.7 163.3L270.2 162.2L268.7 161L267.1 159.9L265.5 158.8L263.9 157.7L262.3 156.7L260.7 155.7L259 154.7L257.3 153.8L255.6 152.9L253.9 152L252.2 151.1L250.5 150.3L248.7 149.5L247 148.7L245.2 148L243.4 147.3L241.6 146.6L239.8 146L238 145.4L236.2 144.8L234.3 144.3L232.5 143.7L230.6 143.3L228.7 142.8L226.9 142.4L225 142L223.1 141.7L221.2 141.4L219.3 141.1L217.4 140.8L215.5 140.6L213.6 140.4L211.7 140.3L209.8 140.2L207.8 140.1L205.9 140L204 140L202.1 140L200.2 140.1L198.2 140.2L196.3 140.3L194.4 140.4L192.5 140.6L190.6 140.8L188.7 141.1L186.8 141.4L184.9 141.7L183 142L181.1 142.4L179.3 142.8L177.4 143.3L175.5 143.7L173.7 144.3L171.8 144.8L170 145.4L168.2 146L166.4 146.6L164.6 147.3L162.8 148L161 148.7L159.3 149.5L157.5 150.3L155.8 151.1L154.1 152L152.4 152.9L150.7 153.8L149 154.7L147.3 155.7L145.7 156.7L144.1 157.7L142.5 158.8L140.9 159.9L139.3 161L137.8 162.2L136.3 163.3L134.8 164.5L133.3 165.7L131.8 167L130.4 168.3L129 169.6L127.6 170.9L126.2 172.2L124.9 173.6L123.6 175L122.3 176.4L121 177.8L119.7 179.3L118.5 180.8L117.3 182.3L116.2 183.8L115 185.3L113.9 186.9L112.8 188.5L111.7 190.1L110.7 191.7L109.7 193.3L108.7 195L107.8 196.7L106.9 198.4L106 200.1L105.1 201.8L104.3 203.5L103.5 205.3L102.7 207L102 208.8L101.3 210.6L100.6 212.4L100 214.2L99.4 216L98.8 217.8L98.3 219.7L97.7 221.5L97.3 223.4L96.8 225.3L96.4 227.1L96 229L95.7 230.9L95.4 232.8L95.1 234.7L94.8 236.6L94.6 238.5L94.4 240.4L94.3 242.3L94.2 244.2L94.1 246.2L94 248.1L94 250L94 251.9L94.1 253.8L94.2 255.8L94.3 257.7L94.4 259.6L94.6 261.5L94.8 263.4L95.1 265.3L95.4 267.2L95.7 269.1L96 271L96.4 272.9L96.8 274.7L97.3 276.6L97.7 278.5L98.3 280.3L98.8 282.2L99.4 284L100 285.8L100.6 287.6L101.3 289.4L102 291.2L102.7 293L103.5 294.7L104.3 296.5L105.1 298.2L106 299.9L106.9 301.6L107.8 303.3L108.7 305L109.7 306.7L110.7 308.3L111.7 309.9L112.8 311.5L113.9 313.1L115 314.7L116.2 316.2L117.3 317.7L118.5 319.2L119.7 320.7L121 322.2L122.3 323.6L123.6 325L124.9 326.4L126.2 327.8L127.6 329.1L129 330.4L130.4 331.7L131.8 333L133.3 334.3L134.8 335.5L136.3 336.7L137.8 337.8L139.3 339L140.9 340.1L142.5 341.2L144.1 342.3L145.7 343.3L147.3 344.3L149 345.3L150.7 346.2L152.4 347.1L154.1 348L155.8 348.9L157.5 349.7L159.3 350.5L161 351.3L162.8 352L164.6 352.7L166.4 353.4L168.2 354L170 354.6L171.8 355.2L173.7 355.7L175.5 356.3L177.4 356.7L179.3 357.2L181.1 357.6L183 358L184.9 358.3L186.8 358.6L188.7 358.9L190.6 359.2L192.5 359.4L194.4 359.6L196.3 359.7L198.2 359.8L200.2 359.9L202.1 360L204 360L205.9 360L207.8 359.9L209.8 359.8L211.7 359.7L213.6 359.6L215.5 359.4L217.4 359.2L219.3 358.9L221.2 358.6L223.1 358.3L225 358L226.9 357.6L228.7 357.2L230.6 356.7L232.5 356.3L234.3 355.7L236.2 355.2L238 354.6L239.8 354L241.6 353.4L243.4 352.7L245.2 352L247 351.3L248.7 350.5L250.5 349.7L252.2 348.9L253.9 348L255.6 347.1L257.3 346.2L259 345.3L260.7 344.3L262.3 343.3L263.9 342.3L265.5 341.2L267.1 340.1L268.7 339L270.2 337.8L271.7 336.7L273.2 335.5L274.7 334.3L276.2 333L277.6 331.7L279 330.4L280.4 329.1L281.8 327.8L283.1 326.4L284.4 325L285.7 323.6L287 322.2L288.3 320.7L289.5 319.2L290.7 317.7L291.8 316.2L293 314.7L294.1 313.1L295.2 311.5L296.3 309.9L297.3 308.3L298.3 306.7L299.3 305L300.2 303.3L301.1 301.6L302 299.9L302.9 298.2L303.7 296.5L304.5 294.7L305.3 293L306 291.2L306.7 289.4L307.4 287.6L308 285.8L308.6 284L309.2 282.2L309.7 280.3L310.3 278.5L310.7 276.6L311.2 274.7L311.6 272.9L312 271L312.3 269.1L312.6 267.2L312.9 265.3L313.2 263.4L313.4 261.5L313.6 259.6L313.7 257.7L313.8 255.8L313.9 253.8L314 251.9L314 250"/>
<path class="curve-2" data-fn="line:-0.75,9" d="M94 30L94 30L95.5 31.1L96.9 32.2L98.4 33.3L99.9 34.4L101.3 35.5L102.8 36.6L104.3 37.7L105.7 38.8L107.2 39.9L108.7 41L110.1 42.1L111.6 43.2L113.1 44.3L114.5 45.4L116 46.5L117.5 47.6L118.9 48.7L120.4 49.8L121.9 50.9L123.3 52L124.8 53.1L126.3 54.2L127.7 55.3L129.2 56.4L130.7 57.5L132.1 58.6L133.6 59.7L135.1 60.8L136.5 61.9L138 63L139.5 64.1L140.9 65.2L142.4 66.3L143.9 67.4L145.3 68.5L146.8 69.6L148.3 70.7L149.7 71.8L151.2 72.9L152.7 74L154.1 75.1L155.6 76.2L157.1 77.3L158.5 78.4L160 79.5L161.5 80.6L162.9 81.7L164.4 82.8L165.9 83.9L167.3 85L168.8 86.1L170.3 87.2L171.7 88.3L173.2 89.4L174.7 90.5L176.1 91.6L177.6 92.7L179.1 93.8L180.5 94.9L182 96L183.5 97.1L184.9 98.2L186.4 99.3L187.9 100.4L189.3 101.5L190.8 102.6L192.3 103.7L193.7 104.8L195.2 105.9L196.7 107L198.1 108.1L199.6 109.2L201.1 110.3L202.5 111.4L204 112.5L205.5 113.6L206.9 114.7L208.4 115.8L209.9 116.9L211.3 118L212.8 119.1L214.3 120.2L215.7 121.3L217.2 122.4L218.7 123.5L220.1 124.6L221.6 125.7L223.1 126.8L224.5 127.9L226 129L227.5 130.1L228.9 131.2L230.4 132.3L231.9 133.4L233.3 134.5L234.8 135.6L236.3 136.7L237.7 137.8L239.2 138.9L240.7 140L242.1 141.1L243.6 142.2L245.1 143.3L246.5 144.4L248 145.5L249.5 146.6L250.9 147.7L252.4 148.8L253.9 149.9L255.3 151L256.8 152.1L258.3 153.2L259.7 154.3L261.2 155.4L262.7 156.5L264.1 157.6L265.6 158.7L267.1 159.8L268.5 160.9L270 162L271.5 163.1L272.9 164.2L274.4 165.3L275.9 166.4L277.3 167.5L278.8 168.6L280.3 169.7L281.7 170.8L283.2 171.9L284.7 173L286.1 174.1L287.6 175.2L289.1 176.3L290.5 177.4L292 178.5L293.5 179.6L294.9 180.7L296.4 181.8L297.9 182.9L299.3 184L300.8 185.1L302.3 186.2L303.7 187.3L305.2 188.4L306.7 189.5L308.1 190.6L309.6 191.7L311.1 192.8L312.5 193.9L314 195L315.5 196.1L316.9 197.2L318.4 198.3L319.9 199.4L321.3 200.5L322.8 201.6L324.3 202.7L325.7 203.8L327.2 204.9L328.7 206L330.1 207.1L331.6 208.2L333.1 209.3L334.5 210.4L336 211.5L337.5 212.6L338.9 213.7L340.4 214.8L341.9 215.9L343.3 217L344.8 218.1L346.3 219.2L347.7 220.3L349.2 221.4L350.7 222.5L352.1 223.6L353.6 224.7L355.1 225.8L356.5 226.9L358 228L359.5 229.1L360.9 230.2L362.4 231.3L363.9 232.4L365.3 233.5L366.8 234.6L368.3 235.7L369.7 236.8L371.2 237.9L372.7 239L374.1 240.1L375.6 241.2L377.1 242.3L378.5 243.4L380 244.5L381.5 245.6L382.9 246.7L384.4 247.8L385.9 248.9L387.3 250L388.8 251.1L390.3 252.2L391.7 253.3L393.2 254.4L394.7 255.5L396.1 256.6L397.6 257.7L399.1 258.8L400.5 259.9L402 261"/>
<path class="dim" d="M204 250L270 162"/>
<circle class="point-key" data-id="centre" cx="204" cy="250" r="4.6"/>
<circle class="point" data-id="T" cx="270" cy="162" r="4.6"/>
<text class="label label-sm label-work" x="196" y="268" text-anchor="end">C(1, 2)</text>
<text class="label label-sm" x="278" y="180" text-anchor="start">T(4, 6)</text>
<text class="label label-sm label-work" x="224.6" y="210.4" text-anchor="end">gradient 4/3</text>
<text class="label label-sm" x="320" y="199" text-anchor="start">tangent: gradient −3/4</text>
</g>
</svg>
<figcaption><strong>Tangent ⊥ radius.</strong> The radius CT has gradient (6 − 2)/(4 − 1) = 4/3, so the tangent has gradient −3/4: y − 6 = −¾(x − 4), i.e. 3x + 4y = 36. Check: 4/3 × (−3/4) = −1.</figcaption>
</figure>

### Step 8 — Finding a circle's equation from geometric information

- **Given the centre and radius directly:** just write $(x-a)^2+(y-b)^2=r^2$.
- **Given the endpoints of a diameter, $P$ and $Q$:** centre $=$ midpoint of $PQ$ (Step 2), radius $=$ half of $|PQ|$ (Step 1). *Alternative, using the semicircle property directly:* since any point $(x,y)$ on the circle sees the diameter at a right angle, the vectors from $(x,y)$ to $P$ and to $Q$ are perpendicular, giving the equation directly as $(x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0$ — this expands to exactly the same circle as the standard method (see Example 6), and is often faster.
- **Given three points on the circumference:** the centre is equidistant from all three, so it lies on the perpendicular bisector of *any* chord joining two of them. Find the perpendicular bisectors of two different chords (Steps 2–5) and solve them simultaneously — their intersection is the centre. Then find the radius as the distance from the centre to any one of the three points.

<figure class="graph" id="fig-cg-diameter">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="A circle with diameter AB from A(minus 2, 1) to B(6, 5). The centre C(2, 3) is the midpoint of AB. The point D(0, 7) on the circle is joined to A and B, and the angle at D is a right angle.">
<g class="panel" data-frame="-4 8 -3 9 60 30 360 360">
<path class="axis" d="M60 300H420"/>
<path class="axis" d="M180 390V30"/>
<path class="axis-head" d="M427 300L417 295.5L417 304.5Z"/>
<path class="axis-head" d="M180 23L175.5 33L184.5 33Z"/>
<text class="label label-sm" x="424" y="320" text-anchor="end">x</text>
<text class="label label-sm" x="190" y="34">y</text>
<path class="tick" d="M120 296.5V303.5"/>
<text class="tick-num" x="120" y="318" text-anchor="middle">−2</text>
<path class="tick" d="M240 296.5V303.5"/>
<text class="tick-num" x="240" y="318" text-anchor="middle">2</text>
<path class="tick" d="M360 296.5V303.5"/>
<text class="tick-num" x="360" y="318" text-anchor="middle">6</text>
<path class="tick" d="M176.5 270H183.5"/>
<text class="tick-num" x="169" y="274" text-anchor="end">1</text>
<path class="tick" d="M176.5 150H183.5"/>
<text class="tick-num" x="169" y="154" text-anchor="end">5</text>
<path class="tick" d="M176.5 90H183.5"/>
<text class="tick-num" x="169" y="94" text-anchor="end">7</text>
<text class="tick-num" x="172" y="317" text-anchor="end">0</text>
<path class="curve" data-fn="circ:2,3,20" d="M374.2 210L374.1 207.7L374.1 205.3L374 203L373.8 200.6L373.7 198.3L373.4 196L373.2 193.6L372.9 191.3L372.5 189L372.1 186.7L371.7 184.4L371.2 182.1L370.7 179.8L370.2 177.5L369.6 175.3L369 173L368.3 170.8L367.6 168.5L366.9 166.3L366.1 164.1L365.3 161.9L364.4 159.7L363.5 157.6L362.6 155.4L361.6 153.3L360.6 151.2L359.5 149.1L358.5 147L357.3 145L356.2 142.9L355 140.9L353.8 138.9L352.5 136.9L351.2 135L349.9 133L348.5 131.1L347.1 129.3L345.7 127.4L344.3 125.6L342.8 123.8L341.3 122L339.7 120.2L338.1 118.5L336.5 116.8L334.9 115.1L333.2 113.5L331.5 111.9L329.8 110.3L328 108.7L326.2 107.2L324.4 105.7L322.6 104.3L320.7 102.9L318.9 101.5L317 100.1L315 98.8L313.1 97.5L311.1 96.2L309.1 95L307.1 93.8L305 92.7L303 91.5L300.9 90.5L298.8 89.4L296.7 88.4L294.6 87.4L292.4 86.5L290.3 85.6L288.1 84.7L285.9 83.9L283.7 83.1L281.5 82.4L279.2 81.7L277 81L274.7 80.4L272.5 79.8L270.2 79.3L267.9 78.8L265.6 78.3L263.3 77.9L261 77.5L258.7 77.1L256.4 76.8L254 76.6L251.7 76.3L249.4 76.2L247 76L244.7 75.9L242.3 75.9L240 75.8L237.7 75.9L235.3 75.9L233 76L230.6 76.2L228.3 76.3L226 76.6L223.6 76.8L221.3 77.1L219 77.5L216.7 77.9L214.4 78.3L212.1 78.8L209.8 79.3L207.5 79.8L205.3 80.4L203 81L200.8 81.7L198.5 82.4L196.3 83.1L194.1 83.9L191.9 84.7L189.7 85.6L187.6 86.5L185.4 87.4L183.3 88.4L181.2 89.4L179.1 90.5L177 91.5L175 92.7L172.9 93.8L170.9 95L168.9 96.2L166.9 97.5L165 98.8L163 100.1L161.1 101.5L159.3 102.9L157.4 104.3L155.6 105.7L153.8 107.2L152 108.7L150.2 110.3L148.5 111.9L146.8 113.5L145.1 115.1L143.5 116.8L141.9 118.5L140.3 120.2L138.7 122L137.2 123.8L135.7 125.6L134.3 127.4L132.9 129.3L131.5 131.1L130.1 133L128.8 135L127.5 136.9L126.2 138.9L125 140.9L123.8 142.9L122.7 145L121.5 147L120.5 149.1L119.4 151.2L118.4 153.3L117.4 155.4L116.5 157.6L115.6 159.7L114.7 161.9L113.9 164.1L113.1 166.3L112.4 168.5L111.7 170.8L111 173L110.4 175.3L109.8 177.5L109.3 179.8L108.8 182.1L108.3 184.4L107.9 186.7L107.5 189L107.1 191.3L106.8 193.6L106.6 196L106.3 198.3L106.2 200.6L106 203L105.9 205.3L105.9 207.7L105.8 210L105.9 212.3L105.9 214.7L106 217L106.2 219.4L106.3 221.7L106.6 224L106.8 226.4L107.1 228.7L107.5 231L107.9 233.3L108.3 235.6L108.8 237.9L109.3 240.2L109.8 242.5L110.4 244.7L111 247L111.7 249.2L112.4 251.5L113.1 253.7L113.9 255.9L114.7 258.1L115.6 260.3L116.5 262.4L117.4 264.6L118.4 266.7L119.4 268.8L120.5 270.9L121.5 273L122.7 275L123.8 277.1L125 279.1L126.2 281.1L127.5 283.1L128.8 285L130.1 287L131.5 288.9L132.9 290.7L134.3 292.6L135.7 294.4L137.2 296.2L138.7 298L140.3 299.8L141.9 301.5L143.5 303.2L145.1 304.9L146.8 306.5L148.5 308.1L150.2 309.7L152 311.3L153.8 312.8L155.6 314.3L157.4 315.7L159.3 317.1L161.1 318.5L163 319.9L165 321.2L166.9 322.5L168.9 323.8L170.9 325L172.9 326.2L175 327.3L177 328.5L179.1 329.5L181.2 330.6L183.3 331.6L185.4 332.6L187.6 333.5L189.7 334.4L191.9 335.3L194.1 336.1L196.3 336.9L198.5 337.6L200.8 338.3L203 339L205.3 339.6L207.5 340.2L209.8 340.7L212.1 341.2L214.4 341.7L216.7 342.1L219 342.5L221.3 342.9L223.6 343.2L226 343.4L228.3 343.7L230.6 343.8L233 344L235.3 344.1L237.7 344.1L240 344.2L242.3 344.1L244.7 344.1L247 344L249.4 343.8L251.7 343.7L254 343.4L256.4 343.2L258.7 342.9L261 342.5L263.3 342.1L265.6 341.7L267.9 341.2L270.2 340.7L272.5 340.2L274.7 339.6L277 339L279.2 338.3L281.5 337.6L283.7 336.9L285.9 336.1L288.1 335.3L290.3 334.4L292.4 333.5L294.6 332.6L296.7 331.6L298.8 330.6L300.9 329.5L303 328.5L305 327.3L307.1 326.2L309.1 325L311.1 323.8L313.1 322.5L315 321.2L317 319.9L318.9 318.5L320.7 317.1L322.6 315.7L324.4 314.3L326.2 312.8L328 311.3L329.8 309.7L331.5 308.1L333.2 306.5L334.9 304.9L336.5 303.2L338.1 301.5L339.7 299.8L341.3 298L342.8 296.2L344.3 294.4L345.7 292.6L347.1 290.7L348.5 288.9L349.9 287L351.2 285L352.5 283.1L353.8 281.1L355 279.1L356.2 277.1L357.3 275L358.5 273L359.5 270.9L360.6 268.8L361.6 266.7L362.6 264.6L363.5 262.4L364.4 260.3L365.3 258.1L366.1 255.9L366.9 253.7L367.6 251.5L368.3 249.2L369 247L369.6 244.7L370.2 242.5L370.7 240.2L371.2 237.9L371.7 235.6L372.1 233.3L372.5 231L372.9 228.7L373.2 226.4L373.4 224L373.7 221.7L373.8 219.4L374 217L374.1 214.7L374.1 212.3L374.2 210"/>
<path class="guide" d="M120 270L360 150"/>
<path class="guide" d="M120 270L180 90"/>
<path class="guide" d="M180 90L360 150"/>
<circle class="point" data-id="A" cx="120" cy="270" r="4.6"/>
<circle class="point" data-id="B" cx="360" cy="150" r="4.6"/>
<circle class="point-key" data-id="C" cx="240" cy="210" r="4.6"/>
<circle class="point" data-id="D" cx="180" cy="90" r="4.6"/>
<text class="label label-sm" x="112" y="286" text-anchor="end">A(−2, 1)</text>
<text class="label label-sm" x="368" y="154" text-anchor="start">B(6, 5)</text>
<text class="label label-sm label-work" x="248" y="226" text-anchor="start">C(2, 3)</text>
<text class="label label-sm" x="172" y="84" text-anchor="end">D(0, 7)</text>
<text class="label label-sm label-work" x="201" y="138" text-anchor="start">90°</text>
</g>
</svg>
<figcaption><strong>Diameter endpoints give the centre (midpoint) and radius (half the length).</strong> C = (2, 3), r² = 4² + 2² = 20, so (x − 2)² + (y − 3)² = 20. Any point D on the circle makes ∠ADB = 90°: here DA = (−2, −6) and DB = (6, −2) have dot product −12 + 12 = 0.</figcaption>
</figure>

### Step 9 — Line meets circle (or any curve) — direct reuse of the Quadratics discriminant method

1. Substitute the line's equation into the circle's (or curve's) equation.
2. Rearrange into a single quadratic equation (usually in $x$, occasionally cleaner in $y$).
3. Compute the discriminant $\Delta$: $\Delta>0$ → two intersection points; $\Delta=0$ → the line is a **tangent**; $\Delta<0$ → the line **does not meet** the circle/curve.
4. For a **chord's midpoint**, don't solve the quadratic — use the sum-of-roots shortcut from [Quadratics Example 8](01-Quadratics.md): sum of roots $=x_1+x_2=-\dfrac{B}{A}$, so the midpoint's $x$-coordinate is **half** that, $x_{mid}=-\dfrac{B}{2A}$ (don't skip the halving step) — then substitute into the (linear) line equation to get the midpoint's $y$-coordinate directly.

**Two different tangent techniques — don't mix them up:**
- **Tangent at a known point on the circle:** use Step 7's perpendicular-to-radius fact directly — fast, no discriminant needed.
- **Tangent from a point *not* on the circle** (so you don't know where it touches): you *must* use the discriminant $=0$ method from Step 9.3, since the perpendicular-radius trick has nothing to anchor to yet.

**Parameter conditions: "find $k$ so that the line is a tangent / meets the circle twice / misses it".** Substitute as in Step 9.2, but keep $k$ in the quadratic and impose the discriminant condition on it. For the line $y=2x+k$ and the circle $x^2+y^2=20$: $x^2+(2x+k)^2=20$ gives $5x^2+4kx+k^2-20=0$, so $\Delta=16k^2-20(k^2-20)=400-4k^2$. Tangent: $\Delta=0$, $k=\pm10$. Two intersection points: $\Delta>0$, $-10<k<10$. No intersection: $\Delta<0$, $k<-10$ or $k>10$. (Do not forget the second tangent, $k=-10$.)

**The exact point of contact.** When $\Delta=0$ the quadratic has a repeated root $x=-\dfrac{B}{2A}$. For $k=10$: $x=-\dfrac{4\times10}{2\times5}=-4$, and then $y=2(-4)+10=2$, so the line touches the circle at $(-4,2)$. No need to solve the quadratic fully.

**Chord length, two ways.** For $x^2+y^2=25$ and $y=x+1$: (i) solve $x^2+x-12=0$ to get $(3,4)$ and $(-4,-3)$, so the length is $\sqrt{7^2+7^2}=7\sqrt2$; (ii) the perpendicular from the centre to the chord has length $d=\dfrac{1}{\sqrt2}$ (the distance from $O$ to the line $x-y+1=0$), so the chord is $2\sqrt{r^2-d^2}=2\sqrt{25-\tfrac12}=7\sqrt2$. The midpoint of the chord is the foot of that perpendicular, $\left(-\tfrac12,\tfrac12\right)$.

**Inside, on or outside the circle.** Compare the squared distance from the centre with $r^2$. For $(x-2)^2+(y-3)^2=20$: $P(3,5)$ has $CP^2=1+4=5<20$ (inside, no tangent); $E(6,6)$ has $CE^2=16+9=25>20$ (outside), and the **tangent length** from $E$ is $\sqrt{CE^2-r^2}=\sqrt{25-20}=\sqrt5$. The tangents from $E$ are $y=-\tfrac12x+9$ and $y=-5.5x+39$, touching at $(4,7)$ and $(6.4,3.8)$.

<figure class="graph graph--wide" id="fig-cg-line-circle">
<svg viewBox="0 0 740 330" width="100%" role="img" aria-label="The circle x squared plus y squared equals 20 with three parallel lines y equals 2x plus k. For k equal to 8 the line cuts the circle at two points; for k equal to 10 it touches at (minus 4, 2); for k equal to 12 it misses.">
<g class="panel" data-frame="-7 7 -7 7 40 56 200 200">
<text class="panel-title" x="140" y="44" text-anchor="middle">y = 2x + 8</text>
<path class="axis" d="M40 156H240"/>
<path class="axis" d="M140 256V56"/>
<path class="axis-head" d="M247 156L237 151.5L237 160.5Z"/>
<path class="axis-head" d="M140 49L135.5 59L144.5 59Z"/>
<text class="label label-sm" x="244" y="176" text-anchor="end">x</text>
<text class="label label-sm" x="150" y="60">y</text>
<text class="tick-num" x="132" y="173" text-anchor="end">0</text>
<path class="curve" data-fn="circ:0,0,20" d="M203.9 156L203.9 154.9L203.8 153.8L203.8 152.7L203.7 151.5L203.6 150.4L203.5 149.3L203.4 148.2L203.3 147.1L203.1 146L202.9 144.9L202.7 143.8L202.5 142.7L202.3 141.6L202 140.5L201.7 139.5L201.4 138.4L201.1 137.3L200.8 136.3L200.4 135.2L200 134.1L199.6 133.1L199.2 132.1L198.8 131L198.4 130L197.9 129L197.4 128L196.9 127L196.4 126L195.9 125L195.3 124.1L194.8 123.1L194.2 122.1L193.6 121.2L193 120.3L192.3 119.4L191.7 118.4L191 117.6L190.3 116.7L189.7 115.8L188.9 114.9L188.2 114.1L187.5 113.3L186.7 112.4L186 111.6L185.2 110.8L184.4 110L183.6 109.3L182.7 108.5L181.9 107.8L181.1 107.1L180.2 106.3L179.3 105.7L178.4 105L177.6 104.3L176.6 103.7L175.7 103L174.8 102.4L173.9 101.8L172.9 101.2L171.9 100.7L171 100.1L170 99.6L169 99.1L168 98.6L167 98.1L166 97.6L165 97.2L163.9 96.8L162.9 96.4L161.9 96L160.8 95.6L159.7 95.2L158.7 94.9L157.6 94.6L156.5 94.3L155.5 94L154.4 93.7L153.3 93.5L152.2 93.3L151.1 93.1L150 92.9L148.9 92.7L147.8 92.6L146.7 92.5L145.6 92.4L144.5 92.3L143.3 92.2L142.2 92.2L141.1 92.1L140 92.1L138.9 92.1L137.8 92.2L136.7 92.2L135.5 92.3L134.4 92.4L133.3 92.5L132.2 92.6L131.1 92.7L130 92.9L128.9 93.1L127.8 93.3L126.7 93.5L125.6 93.7L124.5 94L123.5 94.3L122.4 94.6L121.3 94.9L120.3 95.2L119.2 95.6L118.1 96L117.1 96.4L116.1 96.8L115 97.2L114 97.6L113 98.1L112 98.6L111 99.1L110 99.6L109 100.1L108.1 100.7L107.1 101.2L106.1 101.8L105.2 102.4L104.3 103L103.4 103.7L102.4 104.3L101.6 105L100.7 105.7L99.8 106.3L98.9 107.1L98.1 107.8L97.3 108.5L96.4 109.3L95.6 110L94.8 110.8L94 111.6L93.3 112.4L92.5 113.3L91.8 114.1L91.1 114.9L90.3 115.8L89.7 116.7L89 117.6L88.3 118.4L87.7 119.4L87 120.3L86.4 121.2L85.8 122.1L85.2 123.1L84.7 124.1L84.1 125L83.6 126L83.1 127L82.6 128L82.1 129L81.6 130L81.2 131L80.8 132.1L80.4 133.1L80 134.1L79.6 135.2L79.2 136.3L78.9 137.3L78.6 138.4L78.3 139.5L78 140.5L77.7 141.6L77.5 142.7L77.3 143.8L77.1 144.9L76.9 146L76.7 147.1L76.6 148.2L76.5 149.3L76.4 150.4L76.3 151.5L76.2 152.7L76.2 153.8L76.1 154.9L76.1 156L76.1 157.1L76.2 158.2L76.2 159.3L76.3 160.5L76.4 161.6L76.5 162.7L76.6 163.8L76.7 164.9L76.9 166L77.1 167.1L77.3 168.2L77.5 169.3L77.7 170.4L78 171.5L78.3 172.5L78.6 173.6L78.9 174.7L79.2 175.7L79.6 176.8L80 177.9L80.4 178.9L80.8 179.9L81.2 181L81.6 182L82.1 183L82.6 184L83.1 185L83.6 186L84.1 187L84.7 187.9L85.2 188.9L85.8 189.9L86.4 190.8L87 191.7L87.7 192.6L88.3 193.6L89 194.4L89.7 195.3L90.3 196.2L91.1 197.1L91.8 197.9L92.5 198.7L93.3 199.6L94 200.4L94.8 201.2L95.6 202L96.4 202.7L97.3 203.5L98.1 204.2L98.9 204.9L99.8 205.7L100.7 206.3L101.6 207L102.4 207.7L103.4 208.3L104.3 209L105.2 209.6L106.1 210.2L107.1 210.8L108.1 211.3L109 211.9L110 212.4L111 212.9L112 213.4L113 213.9L114 214.4L115 214.8L116.1 215.2L117.1 215.6L118.1 216L119.2 216.4L120.3 216.8L121.3 217.1L122.4 217.4L123.5 217.7L124.5 218L125.6 218.3L126.7 218.5L127.8 218.7L128.9 218.9L130 219.1L131.1 219.3L132.2 219.4L133.3 219.5L134.4 219.6L135.5 219.7L136.7 219.8L137.8 219.8L138.9 219.9L140 219.9L141.1 219.9L142.2 219.8L143.3 219.8L144.5 219.7L145.6 219.6L146.7 219.5L147.8 219.4L148.9 219.3L150 219.1L151.1 218.9L152.2 218.7L153.3 218.5L154.4 218.3L155.5 218L156.5 217.7L157.6 217.4L158.7 217.1L159.7 216.8L160.8 216.4L161.9 216L162.9 215.6L163.9 215.2L165 214.8L166 214.4L167 213.9L168 213.4L169 212.9L170 212.4L171 211.9L171.9 211.3L172.9 210.8L173.9 210.2L174.8 209.6L175.7 209L176.6 208.3L177.6 207.7L178.4 207L179.3 206.3L180.2 205.7L181.1 204.9L181.9 204.2L182.7 203.5L183.6 202.7L184.4 202L185.2 201.2L186 200.4L186.7 199.6L187.5 198.7L188.2 197.9L188.9 197.1L189.7 196.2L190.3 195.3L191 194.4L191.7 193.6L192.3 192.6L193 191.7L193.6 190.8L194.2 189.9L194.8 188.9L195.3 187.9L195.9 187L196.4 186L196.9 185L197.4 184L197.9 183L198.4 182L198.8 181L199.2 179.9L199.6 178.9L200 177.9L200.4 176.8L200.8 175.7L201.1 174.7L201.4 173.6L201.7 172.5L202 171.5L202.3 170.4L202.5 169.3L202.7 168.2L202.9 167.1L203.1 166L203.3 164.9L203.4 163.8L203.5 162.7L203.6 161.6L203.7 160.5L203.8 159.3L203.8 158.2L203.9 157.1L203.9 156"/>
<path class="curve-2" data-fn="line:2,8" d="M40 241.7L40.8 240L41.7 238.4L42.5 236.7L43.3 235L44.2 233.4L45 231.7L45.8 230L46.7 228.4L47.5 226.7L48.3 225L49.2 223.4L50 221.7L50.8 220L51.7 218.4L52.5 216.7L53.3 215L54.2 213.4L55 211.7L55.8 210L56.7 208.4L57.5 206.7L58.3 205L59.2 203.4L60 201.7L60.8 200L61.7 198.4L62.5 196.7L63.3 195L64.2 193.4L65 191.7L65.8 190L66.7 188.4L67.5 186.7L68.3 185L69.2 183.4L70 181.7L70.8 180L71.7 178.4L72.5 176.7L73.3 175L74.2 173.4L75 171.7L75.8 170L76.7 168.4L77.5 166.7L78.3 165L79.2 163.4L80 161.7L80.8 160L81.7 158.4L82.5 156.7L83.3 155L84.2 153.4L85 151.7L85.8 150L86.7 148.4L87.5 146.7L88.3 145L89.2 143.4L90 141.7L90.8 140L91.7 138.4L92.5 136.7L93.3 135L94.2 133.4L95 131.7L95.8 130L96.7 128.4L97.5 126.7L98.3 125L99.2 123.4L100 121.7L100.8 120L101.7 118.4L102.5 116.7L103.3 115L104.2 113.4L105 111.7L105.8 110L106.7 108.4L107.5 106.7L108.3 105L109.2 103.4L110 101.7L110.8 100L111.7 98.4L112.5 96.7L113.3 95L114.2 93.4L115 91.7L115.8 90L116.7 88.4L117.5 86.7L118.3 85L119.2 83.4L120 81.7L120.8 80L121.7 78.4L122.5 76.7L123.3 75L124.2 73.4L125 71.7L125.8 70L126.7 68.4L127.5 66.7L128.3 65L129.2 63.4L130 61.7L130.8 60L131.7 58.4L132.5 56.7L132.9 56"/>
<circle class="point" data-id="hit-1" cx="111.4" cy="98.9" r="4.6"/>
<circle class="point" data-id="hit-2" cx="77.1" cy="167.4" r="4.6"/>
<text class="label label-sm label-work" x="140" y="284" text-anchor="middle">Δ = 144 &gt; 0</text>
<text class="label label-sm" x="140" y="304" text-anchor="middle">two points</text>
</g>
<g class="panel" data-frame="-7 7 -7 7 270 56 200 200">
<text class="panel-title" x="370" y="44" text-anchor="middle">y = 2x + 10</text>
<path class="axis" d="M270 156H470"/>
<path class="axis" d="M370 256V56"/>
<path class="axis-head" d="M477 156L467 151.5L467 160.5Z"/>
<path class="axis-head" d="M370 49L365.5 59L374.5 59Z"/>
<text class="label label-sm" x="474" y="176" text-anchor="end">x</text>
<text class="label label-sm" x="380" y="60">y</text>
<text class="tick-num" x="362" y="173" text-anchor="end">0</text>
<path class="curve" data-fn="circ:0,0,20" d="M433.9 156L433.9 154.9L433.8 153.8L433.8 152.7L433.7 151.5L433.6 150.4L433.5 149.3L433.4 148.2L433.3 147.1L433.1 146L432.9 144.9L432.7 143.8L432.5 142.7L432.3 141.6L432 140.5L431.7 139.5L431.4 138.4L431.1 137.3L430.8 136.3L430.4 135.2L430 134.1L429.6 133.1L429.2 132.1L428.8 131L428.4 130L427.9 129L427.4 128L426.9 127L426.4 126L425.9 125L425.3 124.1L424.8 123.1L424.2 122.1L423.6 121.2L423 120.3L422.3 119.4L421.7 118.4L421 117.6L420.3 116.7L419.7 115.8L418.9 114.9L418.2 114.1L417.5 113.3L416.7 112.4L416 111.6L415.2 110.8L414.4 110L413.6 109.3L412.7 108.5L411.9 107.8L411.1 107.1L410.2 106.3L409.3 105.7L408.4 105L407.6 104.3L406.6 103.7L405.7 103L404.8 102.4L403.9 101.8L402.9 101.2L401.9 100.7L401 100.1L400 99.6L399 99.1L398 98.6L397 98.1L396 97.6L395 97.2L393.9 96.8L392.9 96.4L391.9 96L390.8 95.6L389.7 95.2L388.7 94.9L387.6 94.6L386.5 94.3L385.5 94L384.4 93.7L383.3 93.5L382.2 93.3L381.1 93.1L380 92.9L378.9 92.7L377.8 92.6L376.7 92.5L375.6 92.4L374.5 92.3L373.3 92.2L372.2 92.2L371.1 92.1L370 92.1L368.9 92.1L367.8 92.2L366.7 92.2L365.5 92.3L364.4 92.4L363.3 92.5L362.2 92.6L361.1 92.7L360 92.9L358.9 93.1L357.8 93.3L356.7 93.5L355.6 93.7L354.5 94L353.5 94.3L352.4 94.6L351.3 94.9L350.3 95.2L349.2 95.6L348.1 96L347.1 96.4L346.1 96.8L345 97.2L344 97.6L343 98.1L342 98.6L341 99.1L340 99.6L339 100.1L338.1 100.7L337.1 101.2L336.1 101.8L335.2 102.4L334.3 103L333.4 103.7L332.4 104.3L331.6 105L330.7 105.7L329.8 106.3L328.9 107.1L328.1 107.8L327.3 108.5L326.4 109.3L325.6 110L324.8 110.8L324 111.6L323.3 112.4L322.5 113.3L321.8 114.1L321.1 114.9L320.3 115.8L319.7 116.7L319 117.6L318.3 118.4L317.7 119.4L317 120.3L316.4 121.2L315.8 122.1L315.2 123.1L314.7 124.1L314.1 125L313.6 126L313.1 127L312.6 128L312.1 129L311.6 130L311.2 131L310.8 132.1L310.4 133.1L310 134.1L309.6 135.2L309.2 136.3L308.9 137.3L308.6 138.4L308.3 139.5L308 140.5L307.7 141.6L307.5 142.7L307.3 143.8L307.1 144.9L306.9 146L306.7 147.1L306.6 148.2L306.5 149.3L306.4 150.4L306.3 151.5L306.2 152.7L306.2 153.8L306.1 154.9L306.1 156L306.1 157.1L306.2 158.2L306.2 159.3L306.3 160.5L306.4 161.6L306.5 162.7L306.6 163.8L306.7 164.9L306.9 166L307.1 167.1L307.3 168.2L307.5 169.3L307.7 170.4L308 171.5L308.3 172.5L308.6 173.6L308.9 174.7L309.2 175.7L309.6 176.8L310 177.9L310.4 178.9L310.8 179.9L311.2 181L311.6 182L312.1 183L312.6 184L313.1 185L313.6 186L314.1 187L314.7 187.9L315.2 188.9L315.8 189.9L316.4 190.8L317 191.7L317.7 192.6L318.3 193.6L319 194.4L319.7 195.3L320.3 196.2L321.1 197.1L321.8 197.9L322.5 198.7L323.3 199.6L324 200.4L324.8 201.2L325.6 202L326.4 202.7L327.3 203.5L328.1 204.2L328.9 204.9L329.8 205.7L330.7 206.3L331.6 207L332.4 207.7L333.4 208.3L334.3 209L335.2 209.6L336.1 210.2L337.1 210.8L338.1 211.3L339 211.9L340 212.4L341 212.9L342 213.4L343 213.9L344 214.4L345 214.8L346.1 215.2L347.1 215.6L348.1 216L349.2 216.4L350.3 216.8L351.3 217.1L352.4 217.4L353.5 217.7L354.5 218L355.6 218.3L356.7 218.5L357.8 218.7L358.9 218.9L360 219.1L361.1 219.3L362.2 219.4L363.3 219.5L364.4 219.6L365.5 219.7L366.7 219.8L367.8 219.8L368.9 219.9L370 219.9L371.1 219.9L372.2 219.8L373.3 219.8L374.5 219.7L375.6 219.6L376.7 219.5L377.8 219.4L378.9 219.3L380 219.1L381.1 218.9L382.2 218.7L383.3 218.5L384.4 218.3L385.5 218L386.5 217.7L387.6 217.4L388.7 217.1L389.7 216.8L390.8 216.4L391.9 216L392.9 215.6L393.9 215.2L395 214.8L396 214.4L397 213.9L398 213.4L399 212.9L400 212.4L401 211.9L401.9 211.3L402.9 210.8L403.9 210.2L404.8 209.6L405.7 209L406.6 208.3L407.6 207.7L408.4 207L409.3 206.3L410.2 205.7L411.1 204.9L411.9 204.2L412.7 203.5L413.6 202.7L414.4 202L415.2 201.2L416 200.4L416.7 199.6L417.5 198.7L418.2 197.9L418.9 197.1L419.7 196.2L420.3 195.3L421 194.4L421.7 193.6L422.3 192.6L423 191.7L423.6 190.8L424.2 189.9L424.8 188.9L425.3 187.9L425.9 187L426.4 186L426.9 185L427.4 184L427.9 183L428.4 182L428.8 181L429.2 179.9L429.6 178.9L430 177.9L430.4 176.8L430.8 175.7L431.1 174.7L431.4 173.6L431.7 172.5L432 171.5L432.3 170.4L432.5 169.3L432.7 168.2L432.9 167.1L433.1 166L433.3 164.9L433.4 163.8L433.5 162.7L433.6 161.6L433.7 160.5L433.8 159.3L433.8 158.2L433.9 157.1L433.9 156"/>
<path class="curve-2" data-fn="line:2,10" d="M270 213.1L270.8 211.5L271.7 209.8L272.5 208.1L273.3 206.5L274.2 204.8L275 203.1L275.8 201.5L276.7 199.8L277.5 198.1L278.3 196.5L279.2 194.8L280 193.1L280.8 191.5L281.7 189.8L282.5 188.1L283.3 186.5L284.2 184.8L285 183.1L285.8 181.5L286.7 179.8L287.5 178.1L288.3 176.5L289.2 174.8L290 173.1L290.8 171.5L291.7 169.8L292.5 168.1L293.3 166.5L294.2 164.8L295 163.1L295.8 161.5L296.7 159.8L297.5 158.1L298.3 156.5L299.2 154.8L300 153.1L300.8 151.5L301.7 149.8L302.5 148.1L303.3 146.5L304.2 144.8L305 143.1L305.8 141.5L306.7 139.8L307.5 138.1L308.3 136.5L309.2 134.8L310 133.1L310.8 131.5L311.7 129.8L312.5 128.1L313.3 126.5L314.2 124.8L315 123.1L315.8 121.5L316.7 119.8L317.5 118.1L318.3 116.5L319.2 114.8L320 113.1L320.8 111.5L321.7 109.8L322.5 108.1L323.3 106.5L324.2 104.8L325 103.1L325.8 101.5L326.7 99.8L327.5 98.1L328.3 96.5L329.2 94.8L330 93.1L330.8 91.5L331.7 89.8L332.5 88.1L333.3 86.5L334.2 84.8L335 83.1L335.8 81.5L336.7 79.8L337.5 78.1L338.3 76.5L339.2 74.8L340 73.1L340.8 71.5L341.7 69.8L342.5 68.1L343.3 66.5L344.2 64.8L345 63.1L345.8 61.5L346.7 59.8L347.5 58.1L348.3 56.5L348.6 56"/>
<circle class="point-key" data-id="contact" cx="312.9" cy="127.4" r="4.6"/>
<text class="label label-sm label-work" x="370" y="284" text-anchor="middle">Δ = 0</text>
<text class="label label-sm" x="370" y="304" text-anchor="middle">tangent at (−4, 2)</text>
</g>
<g class="panel" data-frame="-7 7 -7 7 500 56 200 200">
<text class="panel-title" x="600" y="44" text-anchor="middle">y = 2x + 12</text>
<path class="axis" d="M500 156H700"/>
<path class="axis" d="M600 256V56"/>
<path class="axis-head" d="M707 156L697 151.5L697 160.5Z"/>
<path class="axis-head" d="M600 49L595.5 59L604.5 59Z"/>
<text class="label label-sm" x="704" y="176" text-anchor="end">x</text>
<text class="label label-sm" x="610" y="60">y</text>
<text class="tick-num" x="592" y="173" text-anchor="end">0</text>
<path class="curve" data-fn="circ:0,0,20" d="M663.9 156L663.9 154.9L663.8 153.8L663.8 152.7L663.7 151.5L663.6 150.4L663.5 149.3L663.4 148.2L663.3 147.1L663.1 146L662.9 144.9L662.7 143.8L662.5 142.7L662.3 141.6L662 140.5L661.7 139.5L661.4 138.4L661.1 137.3L660.8 136.3L660.4 135.2L660 134.1L659.6 133.1L659.2 132.1L658.8 131L658.4 130L657.9 129L657.4 128L656.9 127L656.4 126L655.9 125L655.3 124.1L654.8 123.1L654.2 122.1L653.6 121.2L653 120.3L652.3 119.4L651.7 118.4L651 117.6L650.3 116.7L649.7 115.8L648.9 114.9L648.2 114.1L647.5 113.3L646.7 112.4L646 111.6L645.2 110.8L644.4 110L643.6 109.3L642.7 108.5L641.9 107.8L641.1 107.1L640.2 106.3L639.3 105.7L638.4 105L637.6 104.3L636.6 103.7L635.7 103L634.8 102.4L633.9 101.8L632.9 101.2L631.9 100.7L631 100.1L630 99.6L629 99.1L628 98.6L627 98.1L626 97.6L625 97.2L623.9 96.8L622.9 96.4L621.9 96L620.8 95.6L619.7 95.2L618.7 94.9L617.6 94.6L616.5 94.3L615.5 94L614.4 93.7L613.3 93.5L612.2 93.3L611.1 93.1L610 92.9L608.9 92.7L607.8 92.6L606.7 92.5L605.6 92.4L604.5 92.3L603.3 92.2L602.2 92.2L601.1 92.1L600 92.1L598.9 92.1L597.8 92.2L596.7 92.2L595.5 92.3L594.4 92.4L593.3 92.5L592.2 92.6L591.1 92.7L590 92.9L588.9 93.1L587.8 93.3L586.7 93.5L585.6 93.7L584.5 94L583.5 94.3L582.4 94.6L581.3 94.9L580.3 95.2L579.2 95.6L578.1 96L577.1 96.4L576.1 96.8L575 97.2L574 97.6L573 98.1L572 98.6L571 99.1L570 99.6L569 100.1L568.1 100.7L567.1 101.2L566.1 101.8L565.2 102.4L564.3 103L563.4 103.7L562.4 104.3L561.6 105L560.7 105.7L559.8 106.3L558.9 107.1L558.1 107.8L557.3 108.5L556.4 109.3L555.6 110L554.8 110.8L554 111.6L553.3 112.4L552.5 113.3L551.8 114.1L551.1 114.9L550.3 115.8L549.7 116.7L549 117.6L548.3 118.4L547.7 119.4L547 120.3L546.4 121.2L545.8 122.1L545.2 123.1L544.7 124.1L544.1 125L543.6 126L543.1 127L542.6 128L542.1 129L541.6 130L541.2 131L540.8 132.1L540.4 133.1L540 134.1L539.6 135.2L539.2 136.3L538.9 137.3L538.6 138.4L538.3 139.5L538 140.5L537.7 141.6L537.5 142.7L537.3 143.8L537.1 144.9L536.9 146L536.7 147.1L536.6 148.2L536.5 149.3L536.4 150.4L536.3 151.5L536.2 152.7L536.2 153.8L536.1 154.9L536.1 156L536.1 157.1L536.2 158.2L536.2 159.3L536.3 160.5L536.4 161.6L536.5 162.7L536.6 163.8L536.7 164.9L536.9 166L537.1 167.1L537.3 168.2L537.5 169.3L537.7 170.4L538 171.5L538.3 172.5L538.6 173.6L538.9 174.7L539.2 175.7L539.6 176.8L540 177.9L540.4 178.9L540.8 179.9L541.2 181L541.6 182L542.1 183L542.6 184L543.1 185L543.6 186L544.1 187L544.7 187.9L545.2 188.9L545.8 189.9L546.4 190.8L547 191.7L547.7 192.6L548.3 193.6L549 194.4L549.7 195.3L550.3 196.2L551.1 197.1L551.8 197.9L552.5 198.7L553.3 199.6L554 200.4L554.8 201.2L555.6 202L556.4 202.7L557.3 203.5L558.1 204.2L558.9 204.9L559.8 205.7L560.7 206.3L561.6 207L562.4 207.7L563.4 208.3L564.3 209L565.2 209.6L566.1 210.2L567.1 210.8L568.1 211.3L569 211.9L570 212.4L571 212.9L572 213.4L573 213.9L574 214.4L575 214.8L576.1 215.2L577.1 215.6L578.1 216L579.2 216.4L580.3 216.8L581.3 217.1L582.4 217.4L583.5 217.7L584.5 218L585.6 218.3L586.7 218.5L587.8 218.7L588.9 218.9L590 219.1L591.1 219.3L592.2 219.4L593.3 219.5L594.4 219.6L595.5 219.7L596.7 219.8L597.8 219.8L598.9 219.9L600 219.9L601.1 219.9L602.2 219.8L603.3 219.8L604.5 219.7L605.6 219.6L606.7 219.5L607.8 219.4L608.9 219.3L610 219.1L611.1 218.9L612.2 218.7L613.3 218.5L614.4 218.3L615.5 218L616.5 217.7L617.6 217.4L618.7 217.1L619.7 216.8L620.8 216.4L621.9 216L622.9 215.6L623.9 215.2L625 214.8L626 214.4L627 213.9L628 213.4L629 212.9L630 212.4L631 211.9L631.9 211.3L632.9 210.8L633.9 210.2L634.8 209.6L635.7 209L636.6 208.3L637.6 207.7L638.4 207L639.3 206.3L640.2 205.7L641.1 204.9L641.9 204.2L642.7 203.5L643.6 202.7L644.4 202L645.2 201.2L646 200.4L646.7 199.6L647.5 198.7L648.2 197.9L648.9 197.1L649.7 196.2L650.3 195.3L651 194.4L651.7 193.6L652.3 192.6L653 191.7L653.6 190.8L654.2 189.9L654.8 188.9L655.3 187.9L655.9 187L656.4 186L656.9 185L657.4 184L657.9 183L658.4 182L658.8 181L659.2 179.9L659.6 178.9L660 177.9L660.4 176.8L660.8 175.7L661.1 174.7L661.4 173.6L661.7 172.5L662 171.5L662.3 170.4L662.5 169.3L662.7 168.2L662.9 167.1L663.1 166L663.3 164.9L663.4 163.8L663.5 162.7L663.6 161.6L663.7 160.5L663.8 159.3L663.8 158.2L663.9 157.1L663.9 156"/>
<path class="curve-2" data-fn="line:2,12" d="M500 184.6L500.8 182.9L501.7 181.2L502.5 179.6L503.3 177.9L504.2 176.2L505 174.6L505.8 172.9L506.7 171.2L507.5 169.6L508.3 167.9L509.2 166.2L510 164.6L510.8 162.9L511.7 161.2L512.5 159.6L513.3 157.9L514.2 156.2L515 154.6L515.8 152.9L516.7 151.2L517.5 149.6L518.3 147.9L519.2 146.2L520 144.6L520.8 142.9L521.7 141.2L522.5 139.6L523.3 137.9L524.2 136.2L525 134.6L525.8 132.9L526.7 131.2L527.5 129.6L528.3 127.9L529.2 126.2L530 124.6L530.8 122.9L531.7 121.2L532.5 119.6L533.3 117.9L534.2 116.2L535 114.6L535.8 112.9L536.7 111.2L537.5 109.6L538.3 107.9L539.2 106.2L540 104.6L540.8 102.9L541.7 101.2L542.5 99.6L543.3 97.9L544.2 96.2L545 94.6L545.8 92.9L546.7 91.2L547.5 89.6L548.3 87.9L549.2 86.2L550 84.6L550.8 82.9L551.7 81.2L552.5 79.6L553.3 77.9L554.2 76.2L555 74.6L555.8 72.9L556.7 71.2L557.5 69.6L558.3 67.9L559.2 66.2L560 64.6L560.8 62.9L561.7 61.2L562.5 59.6L563.3 57.9L564.2 56.2L564.3 56"/>
<text class="label label-sm label-work" x="600" y="284" text-anchor="middle">Δ = −176 &lt; 0</text>
<text class="label label-sm" x="600" y="304" text-anchor="middle">no contact</text>
</g>
</svg>
<figcaption><strong>Substitute, then read the discriminant.</strong> x² + (2x + k)² = 20 gives 5x² + 4kx + k² − 20 = 0 with Δ = 16k² − 20(k² − 20) = 400 − 4k². So two points for −10 &lt; k &lt; 10, tangent for k = ±10, none for |k| &gt; 10. At tangency the repeated root is x = −B/2A = −4k/10 = −4, giving the point of contact (−4, 2).</figcaption>
</figure>

<figure class="graph" id="fig-cg-chord">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="The circle x squared plus y squared equals 25 cut by the line y equals x plus 1 at (3, 4) and (minus 4, minus 3). The dashed line y equals minus x runs from the centre O at right angles to the chord and meets it at its midpoint M(minus one half, one half).">
<g class="panel" data-frame="-7 7 -7 7 60 30 350 350">
<path class="axis" d="M60 205H410"/>
<path class="axis" d="M235 380V30"/>
<path class="axis-head" d="M417 205L407 200.5L407 209.5Z"/>
<path class="axis-head" d="M235 23L230.5 33L239.5 33Z"/>
<text class="label label-sm" x="414" y="225" text-anchor="end">x</text>
<text class="label label-sm" x="245" y="34">y</text>
<path class="tick" d="M135 201.5V208.5"/>
<text class="tick-num" x="135" y="223" text-anchor="middle">−4</text>
<path class="tick" d="M335 201.5V208.5"/>
<text class="tick-num" x="335" y="223" text-anchor="middle">4</text>
<path class="tick" d="M231.5 305H238.5"/>
<text class="tick-num" x="224" y="309" text-anchor="end">−4</text>
<path class="tick" d="M231.5 105H238.5"/>
<text class="tick-num" x="224" y="109" text-anchor="end">4</text>
<text class="tick-num" x="227" y="222" text-anchor="end">0</text>
<path class="curve" data-fn="circ:0,0,25" d="M360 205L360 202.8L359.9 200.6L359.8 198.5L359.7 196.3L359.5 194.1L359.3 191.9L359.1 189.8L358.8 187.6L358.5 185.4L358.1 183.3L357.7 181.1L357.3 179L356.8 176.9L356.3 174.8L355.7 172.6L355.2 170.5L354.5 168.5L353.9 166.4L353.2 164.3L352.5 162.2L351.7 160.2L350.9 158.2L350.1 156.2L349.2 154.2L348.3 152.2L347.3 150.2L346.4 148.3L345.4 146.3L344.3 144.4L343.3 142.5L342.1 140.6L341 138.8L339.8 136.9L338.6 135.1L337.4 133.3L336.1 131.5L334.8 129.8L333.5 128L332.1 126.3L330.8 124.7L329.3 123L327.9 121.4L326.4 119.8L324.9 118.2L323.4 116.6L321.8 115.1L320.2 113.6L318.6 112.1L317 110.7L315.3 109.2L313.7 107.9L312 106.5L310.2 105.2L308.5 103.9L306.7 102.6L304.9 101.4L303.1 100.2L301.2 99L299.4 97.9L297.5 96.7L295.6 95.7L293.7 94.6L291.7 93.6L289.8 92.7L287.8 91.7L285.8 90.8L283.8 89.9L281.8 89.1L279.8 88.3L277.8 87.5L275.7 86.8L273.6 86.1L271.5 85.5L269.5 84.8L267.4 84.3L265.2 83.7L263.1 83.2L261 82.7L258.9 82.3L256.7 81.9L254.6 81.5L252.4 81.2L250.2 80.9L248.1 80.7L245.9 80.5L243.7 80.3L241.5 80.2L239.4 80.1L237.2 80L235 80L232.8 80L230.6 80.1L228.5 80.2L226.3 80.3L224.1 80.5L221.9 80.7L219.8 80.9L217.6 81.2L215.4 81.5L213.3 81.9L211.1 82.3L209 82.7L206.9 83.2L204.8 83.7L202.6 84.3L200.5 84.8L198.5 85.5L196.4 86.1L194.3 86.8L192.2 87.5L190.2 88.3L188.2 89.1L186.2 89.9L184.2 90.8L182.2 91.7L180.2 92.7L178.3 93.6L176.3 94.6L174.4 95.7L172.5 96.7L170.6 97.9L168.8 99L166.9 100.2L165.1 101.4L163.3 102.6L161.5 103.9L159.8 105.2L158 106.5L156.3 107.9L154.7 109.2L153 110.7L151.4 112.1L149.8 113.6L148.2 115.1L146.6 116.6L145.1 118.2L143.6 119.8L142.1 121.4L140.7 123L139.2 124.7L137.9 126.3L136.5 128L135.2 129.8L133.9 131.5L132.6 133.3L131.4 135.1L130.2 136.9L129 138.8L127.9 140.6L126.7 142.5L125.7 144.4L124.6 146.3L123.6 148.3L122.7 150.2L121.7 152.2L120.8 154.2L119.9 156.2L119.1 158.2L118.3 160.2L117.5 162.2L116.8 164.3L116.1 166.4L115.5 168.5L114.8 170.5L114.3 172.6L113.7 174.8L113.2 176.9L112.7 179L112.3 181.1L111.9 183.3L111.5 185.4L111.2 187.6L110.9 189.8L110.7 191.9L110.5 194.1L110.3 196.3L110.2 198.5L110.1 200.6L110 202.8L110 205L110 207.2L110.1 209.4L110.2 211.5L110.3 213.7L110.5 215.9L110.7 218.1L110.9 220.2L111.2 222.4L111.5 224.6L111.9 226.7L112.3 228.9L112.7 231L113.2 233.1L113.7 235.2L114.3 237.4L114.8 239.5L115.5 241.5L116.1 243.6L116.8 245.7L117.5 247.8L118.3 249.8L119.1 251.8L119.9 253.8L120.8 255.8L121.7 257.8L122.7 259.8L123.6 261.7L124.6 263.7L125.7 265.6L126.7 267.5L127.9 269.4L129 271.2L130.2 273.1L131.4 274.9L132.6 276.7L133.9 278.5L135.2 280.2L136.5 282L137.9 283.7L139.2 285.3L140.7 287L142.1 288.6L143.6 290.2L145.1 291.8L146.6 293.4L148.2 294.9L149.8 296.4L151.4 297.9L153 299.3L154.7 300.8L156.3 302.1L158 303.5L159.8 304.8L161.5 306.1L163.3 307.4L165.1 308.6L166.9 309.8L168.8 311L170.6 312.1L172.5 313.3L174.4 314.3L176.3 315.4L178.3 316.4L180.2 317.3L182.2 318.3L184.2 319.2L186.2 320.1L188.2 320.9L190.2 321.7L192.2 322.5L194.3 323.2L196.4 323.9L198.5 324.5L200.5 325.2L202.6 325.7L204.8 326.3L206.9 326.8L209 327.3L211.1 327.7L213.3 328.1L215.4 328.5L217.6 328.8L219.8 329.1L221.9 329.3L224.1 329.5L226.3 329.7L228.5 329.8L230.6 329.9L232.8 330L235 330L237.2 330L239.4 329.9L241.5 329.8L243.7 329.7L245.9 329.5L248.1 329.3L250.2 329.1L252.4 328.8L254.6 328.5L256.7 328.1L258.9 327.7L261 327.3L263.1 326.8L265.2 326.3L267.4 325.7L269.5 325.2L271.5 324.5L273.6 323.9L275.7 323.2L277.8 322.5L279.8 321.7L281.8 320.9L283.8 320.1L285.8 319.2L287.8 318.3L289.8 317.3L291.7 316.4L293.7 315.4L295.6 314.3L297.5 313.3L299.4 312.1L301.2 311L303.1 309.8L304.9 308.6L306.7 307.4L308.5 306.1L310.2 304.8L312 303.5L313.7 302.1L315.3 300.8L317 299.3L318.6 297.9L320.2 296.4L321.8 294.9L323.4 293.4L324.9 291.8L326.4 290.2L327.9 288.6L329.3 287L330.8 285.3L332.1 283.7L333.5 282L334.8 280.2L336.1 278.5L337.4 276.7L338.6 274.9L339.8 273.1L341 271.2L342.1 269.4L343.3 267.5L344.3 265.6L345.4 263.7L346.4 261.7L347.3 259.8L348.3 257.8L349.2 255.8L350.1 253.8L350.9 251.8L351.7 249.8L352.5 247.8L353.2 245.7L353.9 243.6L354.5 241.5L355.2 239.5L355.7 237.4L356.3 235.2L356.8 233.1L357.3 231L357.7 228.9L358.1 226.7L358.5 224.6L358.8 222.4L359.1 220.2L359.3 218.1L359.5 215.9L359.7 213.7L359.8 211.5L359.9 209.4L360 207.2L360 205"/>
<path class="curve-2" data-fn="line:1,1" d="M60 355L61.5 353.5L62.9 352.1L64.4 350.6L65.8 349.2L67.3 347.7L68.7 346.2L70.2 344.8L71.7 343.3L73.1 341.9L74.6 340.4L76 339L77.5 337.5L79 336L80.4 334.6L81.9 333.1L83.3 331.7L84.8 330.2L86.2 328.8L87.7 327.3L89.2 325.8L90.6 324.4L92.1 322.9L93.5 321.5L95 320L96.5 318.5L97.9 317.1L99.4 315.6L100.8 314.2L102.3 312.7L103.8 311.2L105.2 309.8L106.7 308.3L108.1 306.9L109.6 305.4L111 304L112.5 302.5L114 301L115.4 299.6L116.9 298.1L118.3 296.7L119.8 295.2L121.2 293.8L122.7 292.3L124.2 290.8L125.6 289.4L127.1 287.9L128.5 286.5L130 285L131.5 283.5L132.9 282.1L134.4 280.6L135.8 279.2L137.3 277.7L138.8 276.2L140.2 274.8L141.7 273.3L143.1 271.9L144.6 270.4L146 269L147.5 267.5L149 266L150.4 264.6L151.9 263.1L153.3 261.7L154.8 260.2L156.2 258.8L157.7 257.3L159.2 255.8L160.6 254.4L162.1 252.9L163.5 251.5L165 250L166.5 248.5L167.9 247.1L169.4 245.6L170.8 244.2L172.3 242.7L173.8 241.2L175.2 239.8L176.7 238.3L178.1 236.9L179.6 235.4L181 234L182.5 232.5L184 231L185.4 229.6L186.9 228.1L188.3 226.7L189.8 225.2L191.2 223.8L192.7 222.3L194.2 220.8L195.6 219.4L197.1 217.9L198.5 216.5L200 215L201.5 213.5L202.9 212.1L204.4 210.6L205.8 209.2L207.3 207.7L208.8 206.2L210.2 204.8L211.7 203.3L213.1 201.9L214.6 200.4L216 199L217.5 197.5L219 196L220.4 194.6L221.9 193.1L223.3 191.7L224.8 190.2L226.2 188.8L227.7 187.3L229.2 185.8L230.6 184.4L232.1 182.9L233.5 181.5L235 180L236.5 178.5L237.9 177.1L239.4 175.6L240.8 174.2L242.3 172.7L243.8 171.2L245.2 169.8L246.7 168.3L248.1 166.9L249.6 165.4L251 164L252.5 162.5L254 161L255.4 159.6L256.9 158.1L258.3 156.7L259.8 155.2L261.2 153.8L262.7 152.3L264.2 150.8L265.6 149.4L267.1 147.9L268.5 146.5L270 145L271.5 143.5L272.9 142.1L274.4 140.6L275.8 139.2L277.3 137.7L278.8 136.2L280.2 134.8L281.7 133.3L283.1 131.9L284.6 130.4L286 129L287.5 127.5L289 126L290.4 124.6L291.9 123.1L293.3 121.7L294.8 120.2L296.2 118.8L297.7 117.3L299.2 115.8L300.6 114.4L302.1 112.9L303.5 111.5L305 110L306.5 108.5L307.9 107.1L309.4 105.6L310.8 104.2L312.3 102.7L313.8 101.2L315.2 99.8L316.7 98.3L318.1 96.9L319.6 95.4L321 94L322.5 92.5L324 91L325.4 89.6L326.9 88.1L328.3 86.7L329.8 85.2L331.2 83.8L332.7 82.3L334.2 80.8L335.6 79.4L337.1 77.9L338.5 76.5L340 75L341.5 73.5L342.9 72.1L344.4 70.6L345.8 69.2L347.3 67.7L348.8 66.2L350.2 64.8L351.7 63.3L353.1 61.9L354.6 60.4L356 59L357.5 57.5L359 56L360.4 54.6L361.9 53.1L363.3 51.7L364.8 50.2L366.2 48.8L367.7 47.3L369.2 45.8L370.6 44.4L372.1 42.9L373.5 41.5L375 40L376.5 38.5L377.9 37.1L379.4 35.6L380.8 34.2L382.3 32.7L383.8 31.3L385 30"/>
<path class="curve-3" data-fn="line:-1,0" d="M60 30L61.5 31.5L62.9 32.9L64.4 34.4L65.8 35.8L67.3 37.3L68.7 38.7L70.2 40.2L71.7 41.7L73.1 43.1L74.6 44.6L76 46L77.5 47.5L79 49L80.4 50.4L81.9 51.9L83.3 53.3L84.8 54.8L86.2 56.2L87.7 57.7L89.2 59.2L90.6 60.6L92.1 62.1L93.5 63.5L95 65L96.5 66.5L97.9 67.9L99.4 69.4L100.8 70.8L102.3 72.3L103.8 73.8L105.2 75.2L106.7 76.7L108.1 78.1L109.6 79.6L111 81L112.5 82.5L114 84L115.4 85.4L116.9 86.9L118.3 88.3L119.8 89.8L121.2 91.2L122.7 92.7L124.2 94.2L125.6 95.6L127.1 97.1L128.5 98.5L130 100L131.5 101.5L132.9 102.9L134.4 104.4L135.8 105.8L137.3 107.3L138.8 108.8L140.2 110.2L141.7 111.7L143.1 113.1L144.6 114.6L146 116L147.5 117.5L149 119L150.4 120.4L151.9 121.9L153.3 123.3L154.8 124.8L156.2 126.3L157.7 127.7L159.2 129.2L160.6 130.6L162.1 132.1L163.5 133.5L165 135L166.5 136.5L167.9 137.9L169.4 139.4L170.8 140.8L172.3 142.3L173.8 143.8L175.2 145.2L176.7 146.7L178.1 148.1L179.6 149.6L181 151L182.5 152.5L184 154L185.4 155.4L186.9 156.9L188.3 158.3L189.8 159.8L191.2 161.2L192.7 162.7L194.2 164.2L195.6 165.6L197.1 167.1L198.5 168.5L200 170L201.5 171.5L202.9 172.9L204.4 174.4L205.8 175.8L207.3 177.3L208.8 178.8L210.2 180.2L211.7 181.7L213.1 183.1L214.6 184.6L216 186L217.5 187.5L219 189L220.4 190.4L221.9 191.9L223.3 193.3L224.8 194.8L226.2 196.2L227.7 197.7L229.2 199.2L230.6 200.6L232.1 202.1L233.5 203.5L235 205L236.5 206.5L237.9 207.9L239.4 209.4L240.8 210.8L242.3 212.3L243.8 213.8L245.2 215.2L246.7 216.7L248.1 218.1L249.6 219.6L251 221L252.5 222.5L254 224L255.4 225.4L256.9 226.9L258.3 228.3L259.8 229.8L261.2 231.3L262.7 232.7L264.2 234.2L265.6 235.6L267.1 237.1L268.5 238.5L270 240L271.5 241.5L272.9 242.9L274.4 244.4L275.8 245.8L277.3 247.3L278.8 248.8L280.2 250.2L281.7 251.7L283.1 253.1L284.6 254.6L286 256L287.5 257.5L289 259L290.4 260.4L291.9 261.9L293.3 263.3L294.8 264.8L296.2 266.2L297.7 267.7L299.2 269.2L300.6 270.6L302.1 272.1L303.5 273.5L305 275L306.5 276.5L307.9 277.9L309.4 279.4L310.8 280.8L312.3 282.3L313.8 283.8L315.2 285.2L316.7 286.7L318.1 288.1L319.6 289.6L321 291L322.5 292.5L324 294L325.4 295.4L326.9 296.9L328.3 298.3L329.8 299.8L331.2 301.2L332.7 302.7L334.2 304.2L335.6 305.6L337.1 307.1L338.5 308.5L340 310L341.5 311.5L342.9 312.9L344.4 314.4L345.8 315.8L347.3 317.3L348.8 318.8L350.2 320.2L351.7 321.7L353.1 323.1L354.6 324.6L356 326L357.5 327.5L359 329L360.4 330.4L361.9 331.9L363.3 333.3L364.8 334.8L366.2 336.2L367.7 337.7L369.2 339.2L370.6 340.6L372.1 342.1L373.5 343.5L375 345L376.5 346.5L377.9 347.9L379.4 349.4L380.8 350.8L382.3 352.3L383.8 353.8L385.2 355.2L386.7 356.7L388.1 358.1L389.6 359.6L391 361L392.5 362.5L394 364L395.4 365.4L396.9 366.9L398.3 368.3L399.8 369.8L401.2 371.2L402.7 372.7L404.2 374.2L405.6 375.6L407.1 377.1L408.5 378.5L410 380"/>
<circle class="point" data-id="P1" cx="310" cy="105" r="4.6"/>
<circle class="point" data-id="P2" cx="135" cy="280" r="4.6"/>
<circle class="point-key" data-id="M" cx="222.5" cy="192.5" r="4.6"/>
<circle class="point" data-id="O" cx="235" cy="205" r="4.6"/>
<text class="label label-sm" x="318" y="101" text-anchor="start">(3, 4)</text>
<text class="label label-sm" x="127" y="296" text-anchor="end">(−4, −3)</text>
<text class="label label-sm label-work" x="212.5" y="182.5" text-anchor="end">M(−½, ½)</text>
<text class="label label-sm" x="241" y="223" text-anchor="start">O</text>
</g>
</svg>
<figcaption><strong>The perpendicular from the centre bisects the chord.</strong> Substituting y = x + 1 gives x² + x − 12 = 0, so x = 3 or −4. The midpoint is (−½, ½), which lies on y = −x. Chord length = √(7² + 7²) = 7√2, or via the centre: 2√(25 − (1/√2)²) = 2√(49/2) = 7√2.</figcaption>
</figure>

<figure class="graph" id="fig-cg-external-tangents">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="A circle with centre C(2, 3) and radius root 20, and an outside point E(6, 6). Two tangents from E touch the circle at (4, 7) and (6.4, 3.8). The first tangent has gradient minus one half and the second gradient minus 5.5. Dashed radii to the contact points meet the tangents at right angles.">
<g class="panel" data-frame="-4 10 -4 10 60 30 350 350">
<path class="axis" d="M60 280H410"/>
<path class="axis" d="M160 380V30"/>
<path class="axis-head" d="M417 280L407 275.5L407 284.5Z"/>
<path class="axis-head" d="M160 23L155.5 33L164.5 33Z"/>
<text class="label label-sm" x="414" y="300" text-anchor="end">x</text>
<text class="label label-sm" x="170" y="34">y</text>
<path class="tick" d="M110 276.5V283.5"/>
<text class="tick-num" x="110" y="298" text-anchor="middle">−2</text>
<path class="tick" d="M210 276.5V283.5"/>
<text class="tick-num" x="210" y="298" text-anchor="middle">2</text>
<path class="tick" d="M310 276.5V283.5"/>
<text class="tick-num" x="310" y="298" text-anchor="middle">6</text>
<path class="tick" d="M156.5 330H163.5"/>
<text class="tick-num" x="149" y="334" text-anchor="end">−2</text>
<path class="tick" d="M156.5 130H163.5"/>
<text class="tick-num" x="149" y="134" text-anchor="end">6</text>
<text class="tick-num" x="152" y="297" text-anchor="end">0</text>
<path class="curve" data-fn="circ:2,3,20" d="M321.8 205L321.8 203L321.7 201.1L321.7 199.1L321.5 197.2L321.4 195.3L321.2 193.3L321 191.4L320.7 189.4L320.4 187.5L320.1 185.6L319.7 183.7L319.4 181.8L318.9 179.8L318.5 178L318 176.1L317.5 174.2L316.9 172.3L316.3 170.5L315.7 168.6L315.1 166.8L314.4 164.9L313.7 163.1L312.9 161.3L312.1 159.5L311.3 157.7L310.5 156L309.6 154.2L308.7 152.5L307.8 150.8L306.8 149.1L305.8 147.4L304.8 145.8L303.8 144.1L302.7 142.5L301.6 140.9L300.5 139.3L299.3 137.7L298.1 136.2L296.9 134.6L295.6 133.1L294.4 131.7L293.1 130.2L291.8 128.8L290.4 127.3L289.1 125.9L287.7 124.6L286.2 123.2L284.8 121.9L283.3 120.6L281.9 119.4L280.4 118.1L278.8 116.9L277.3 115.7L275.7 114.5L274.1 113.4L272.5 112.3L270.9 111.2L269.2 110.2L267.6 109.2L265.9 108.2L264.2 107.2L262.5 106.3L260.8 105.4L259 104.5L257.3 103.7L255.5 102.9L253.7 102.1L251.9 101.3L250.1 100.6L248.2 99.9L246.4 99.3L244.5 98.7L242.7 98.1L240.8 97.5L238.9 97L237 96.5L235.2 96.1L233.2 95.6L231.3 95.3L229.4 94.9L227.5 94.6L225.6 94.3L223.6 94L221.7 93.8L219.7 93.6L217.8 93.5L215.9 93.3L213.9 93.3L212 93.2L210 93.2L208 93.2L206.1 93.3L204.1 93.3L202.2 93.5L200.3 93.6L198.3 93.8L196.4 94L194.4 94.3L192.5 94.6L190.6 94.9L188.7 95.3L186.8 95.6L184.8 96.1L183 96.5L181.1 97L179.2 97.5L177.3 98.1L175.5 98.7L173.6 99.3L171.8 99.9L169.9 100.6L168.1 101.3L166.3 102.1L164.5 102.9L162.7 103.7L161 104.5L159.2 105.4L157.5 106.3L155.8 107.2L154.1 108.2L152.4 109.2L150.8 110.2L149.1 111.2L147.5 112.3L145.9 113.4L144.3 114.5L142.7 115.7L141.2 116.9L139.6 118.1L138.1 119.4L136.7 120.6L135.2 121.9L133.8 123.2L132.3 124.6L130.9 125.9L129.6 127.3L128.2 128.8L126.9 130.2L125.6 131.7L124.4 133.1L123.1 134.6L121.9 136.2L120.7 137.7L119.5 139.3L118.4 140.9L117.3 142.5L116.2 144.1L115.2 145.8L114.2 147.4L113.2 149.1L112.2 150.8L111.3 152.5L110.4 154.2L109.5 156L108.7 157.7L107.9 159.5L107.1 161.3L106.3 163.1L105.6 164.9L104.9 166.8L104.3 168.6L103.7 170.5L103.1 172.3L102.5 174.2L102 176.1L101.5 178L101.1 179.8L100.6 181.8L100.3 183.7L99.9 185.6L99.6 187.5L99.3 189.4L99 191.4L98.8 193.3L98.6 195.3L98.5 197.2L98.3 199.1L98.3 201.1L98.2 203L98.2 205L98.2 207L98.3 208.9L98.3 210.9L98.5 212.8L98.6 214.7L98.8 216.7L99 218.6L99.3 220.6L99.6 222.5L99.9 224.4L100.3 226.3L100.6 228.2L101.1 230.2L101.5 232L102 233.9L102.5 235.8L103.1 237.7L103.7 239.5L104.3 241.4L104.9 243.2L105.6 245.1L106.3 246.9L107.1 248.7L107.9 250.5L108.7 252.3L109.5 254L110.4 255.8L111.3 257.5L112.2 259.2L113.2 260.9L114.2 262.6L115.2 264.2L116.2 265.9L117.3 267.5L118.4 269.1L119.5 270.7L120.7 272.3L121.9 273.8L123.1 275.4L124.4 276.9L125.6 278.3L126.9 279.8L128.2 281.2L129.6 282.7L130.9 284.1L132.3 285.4L133.8 286.8L135.2 288.1L136.7 289.4L138.1 290.6L139.6 291.9L141.2 293.1L142.7 294.3L144.3 295.5L145.9 296.6L147.5 297.7L149.1 298.8L150.8 299.8L152.4 300.8L154.1 301.8L155.8 302.8L157.5 303.7L159.2 304.6L161 305.5L162.7 306.3L164.5 307.1L166.3 307.9L168.1 308.7L169.9 309.4L171.8 310.1L173.6 310.7L175.5 311.3L177.3 311.9L179.2 312.5L181.1 313L183 313.5L184.8 313.9L186.8 314.4L188.7 314.7L190.6 315.1L192.5 315.4L194.4 315.7L196.4 316L198.3 316.2L200.3 316.4L202.2 316.5L204.1 316.7L206.1 316.7L208 316.8L210 316.8L212 316.8L213.9 316.7L215.9 316.7L217.8 316.5L219.7 316.4L221.7 316.2L223.6 316L225.6 315.7L227.5 315.4L229.4 315.1L231.3 314.7L233.2 314.4L235.2 313.9L237 313.5L238.9 313L240.8 312.5L242.7 311.9L244.5 311.3L246.4 310.7L248.2 310.1L250.1 309.4L251.9 308.7L253.7 307.9L255.5 307.1L257.3 306.3L259 305.5L260.8 304.6L262.5 303.7L264.2 302.8L265.9 301.8L267.6 300.8L269.2 299.8L270.9 298.8L272.5 297.7L274.1 296.6L275.7 295.5L277.3 294.3L278.8 293.1L280.4 291.9L281.9 290.6L283.3 289.4L284.8 288.1L286.2 286.8L287.7 285.4L289.1 284.1L290.4 282.7L291.8 281.2L293.1 279.8L294.4 278.3L295.6 276.9L296.9 275.4L298.1 273.8L299.3 272.3L300.5 270.7L301.6 269.1L302.7 267.5L303.8 265.9L304.8 264.2L305.8 262.6L306.8 260.9L307.8 259.2L308.7 257.5L309.6 255.8L310.5 254L311.3 252.3L312.1 250.5L312.9 248.7L313.7 246.9L314.4 245.1L315.1 243.2L315.7 241.4L316.3 239.5L316.9 237.7L317.5 235.8L318 233.9L318.5 232L318.9 230.2L319.4 228.2L319.7 226.3L320.1 224.4L320.4 222.5L320.7 220.6L321 218.6L321.2 216.7L321.4 214.7L321.5 212.8L321.7 210.9L321.7 208.9L321.8 207L321.8 205"/>
<path class="curve-2" data-fn="line:-0.5,9" d="M110 30L111 30.5L112.5 31.3L114 32L115.4 32.7L116.9 33.4L118.3 34.2L119.8 34.9L121.2 35.6L122.7 36.4L124.2 37.1L125.6 37.8L127.1 38.5L128.5 39.3L130 40L131.5 40.7L132.9 41.5L134.4 42.2L135.8 42.9L137.3 43.6L138.8 44.4L140.2 45.1L141.7 45.8L143.1 46.6L144.6 47.3L146 48L147.5 48.8L149 49.5L150.4 50.2L151.9 50.9L153.3 51.7L154.8 52.4L156.2 53.1L157.7 53.9L159.2 54.6L160.6 55.3L162.1 56L163.5 56.8L165 57.5L166.5 58.2L167.9 59L169.4 59.7L170.8 60.4L172.3 61.1L173.8 61.9L175.2 62.6L176.7 63.3L178.1 64.1L179.6 64.8L181 65.5L182.5 66.2L184 67L185.4 67.7L186.9 68.4L188.3 69.2L189.8 69.9L191.2 70.6L192.7 71.4L194.2 72.1L195.6 72.8L197.1 73.5L198.5 74.3L200 75L201.5 75.7L202.9 76.5L204.4 77.2L205.8 77.9L207.3 78.6L208.8 79.4L210.2 80.1L211.7 80.8L213.1 81.6L214.6 82.3L216 83L217.5 83.8L219 84.5L220.4 85.2L221.9 85.9L223.3 86.7L224.8 87.4L226.2 88.1L227.7 88.9L229.2 89.6L230.6 90.3L232.1 91L233.5 91.8L235 92.5L236.5 93.2L237.9 94L239.4 94.7L240.8 95.4L242.3 96.1L243.8 96.9L245.2 97.6L246.7 98.3L248.1 99.1L249.6 99.8L251 100.5L252.5 101.2L254 102L255.4 102.7L256.9 103.4L258.3 104.2L259.8 104.9L261.2 105.6L262.7 106.4L264.2 107.1L265.6 107.8L267.1 108.5L268.5 109.3L270 110L271.5 110.7L272.9 111.5L274.4 112.2L275.8 112.9L277.3 113.6L278.8 114.4L280.2 115.1L281.7 115.8L283.1 116.6L284.6 117.3L286 118L287.5 118.8L289 119.5L290.4 120.2L291.9 120.9L293.3 121.7L294.8 122.4L296.2 123.1L297.7 123.9L299.2 124.6L300.6 125.3L302.1 126L303.5 126.8L305 127.5L306.5 128.2L307.9 129L309.4 129.7L310.8 130.4L312.3 131.1L313.8 131.9L315.2 132.6L316.7 133.3L318.1 134.1L319.6 134.8L321 135.5L322.5 136.2L324 137L325.4 137.7L326.9 138.4L328.3 139.2L329.8 139.9L331.2 140.6L332.7 141.4L334.2 142.1L335.6 142.8L337.1 143.5L338.5 144.3L340 145L341.5 145.7L342.9 146.5L344.4 147.2L345.8 147.9L347.3 148.6L348.8 149.4L350.2 150.1L351.7 150.8L353.1 151.6L354.6 152.3L356 153L357.5 153.8L359 154.5L360.4 155.2L361.9 155.9L363.3 156.7L364.8 157.4L366.2 158.1L367.7 158.9L369.2 159.6L370.6 160.3L372.1 161L373.5 161.8L375 162.5L376.5 163.2L377.9 164L379.4 164.7L380.8 165.4L382.3 166.1L383.8 166.9L385.2 167.6L386.7 168.3L388.1 169.1L389.6 169.8L391 170.5L392.5 171.2L394 172L395.4 172.7L396.9 173.4L398.3 174.2L399.8 174.9L401.2 175.6L402.7 176.4L404.2 177.1L405.6 177.8L407.1 178.5L408.5 179.3L410 180"/>
<path class="curve-3" data-fn="line:-5.5,39" d="M291.8 30L291.9 30.3L293.3 38.3L294.8 46.4L296.2 54.4L297.7 62.4L299.2 70.4L300.6 78.4L302.1 86.5L303.5 94.5L305 102.5L306.5 110.5L307.9 118.5L309.4 126.6L310.8 134.6L312.3 142.6L313.8 150.6L315.2 158.6L316.7 166.7L318.1 174.7L319.6 182.7L321 190.7L322.5 198.8L324 206.8L325.4 214.8L326.9 222.8L328.3 230.8L329.8 238.9L331.2 246.9L332.7 254.9L334.2 262.9L335.6 270.9L337.1 279L338.5 287L340 295L341.5 303L342.9 311L344.4 319.1L345.8 327.1L347.3 335.1L348.8 343.1L350.2 351.1L351.7 359.2L353.1 367.2L354.6 375.2L355.5 380"/>
<path class="dim" d="M210 205L260 105"/>
<path class="dim" d="M210 205L320 185"/>
<circle class="point-key" data-id="C" cx="210" cy="205" r="4.6"/>
<circle class="point" data-id="E" cx="310" cy="130" r="4.6"/>
<circle class="point" data-id="T1" cx="260" cy="105" r="4.6"/>
<circle class="point" data-id="T2" cx="320" cy="185" r="4.6"/>
<text class="label label-sm label-work" x="202" y="223" text-anchor="end">C(2, 3)</text>
<text class="label label-sm" x="318" y="124" text-anchor="start">E(6, 6)</text>
<text class="label label-sm" x="252" y="99" text-anchor="end">(4, 7)</text>
<text class="label label-sm" x="328" y="203" text-anchor="start">(6.4, 3.8)</text>
</g>
</svg>
<figcaption><strong>Two tangents from one outside point.</strong> CE² = 4² + 3² = 25 &gt; 20 = r², so E is outside and each tangent has length √(25 − 20) = √5. The tangents are y = −½x + 9 and y = −5.5x + 39 (both from discriminant = 0 on the line through E); a point inside would have CP² &lt; 20 and no tangent at all.</figcaption>
</figure>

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

Use distance $=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$, midpoint $=$ the average of the coordinates, and gradient $=\dfrac{y_2-y_1}{x_2-x_1}$. Keep the brackets round negative coordinates.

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

Complete the square twice: $x^2-8x=(x-4)^2-16$ and $y^2+2y=(y+1)^2-1$, so $(x-4)^2-16+(y+1)^2-1+8=0 \implies (x-4)^2+(y+1)^2=9$.

Centre $(4,-1)$, radius $3$. *(Read directly from the expanded form as a shortcut check: centre $=(-g,-f)=(4,-1)$ ✓, radius $=\sqrt{g^2+f^2-c}=\sqrt{16+1-8}=\sqrt9=3$ ✓.)*

### Example 4 — Circle from diameter endpoints, two methods

*Find the equation of the circle with diameter endpoints $(1,2)$ and $(7,10)$.*

**Standard method:** centre $=$ midpoint $=(4,6)$. Diameter $=\sqrt{6^2+8^2}=\sqrt{100}=10$, so radius $=5$. Equation: $(x-4)^2+(y-6)^2=25$.

**Semicircle-property method:** any point $(x,y)$ on the circle sees the diameter at a right angle (angle in a semicircle), so the two lines to the ends are perpendicular. Their gradients multiply to $-1$: $\dfrac{y-2}{x-1}\times\dfrac{y-10}{x-7}=-1$, which rearranges to $(x-1)(x-7)+(y-2)(y-10)=0$. Expanding: $x^2-8x+7+y^2-12y+20=0 \implies x^2+y^2-8x-12y+27=0$. Checking this matches the standard answer: $(x-4)^2+(y-6)^2=25 \implies x^2-8x+16+y^2-12y+36=25 \implies x^2+y^2-8x-12y+27=0$ ✓ — identical.

### Example 5 — Circle through three points

*Find the centre and radius of the circle through $A(-1,0)$, $B(3,4)$, $C(3,-4)$.*

The centre is the same distance from $A$, $B$ and $C$, so it lies on the perpendicular bisector of every chord. Find two of them and intersect.

Perpendicular bisector of $BC$: since $B$ and $C$ share $x=3$, $BC$ is vertical, so its perpendicular bisector is the horizontal line through their midpoint $(3,0)$: the line $y=0$.

Perpendicular bisector of $AB$: midpoint $(1,2)$; gradient of $AB=\dfrac{4-0}{3-(-1)}=1$, so perpendicular gradient $=-1$. Line: $y-2=-(x-1) \implies y=-x+3$.

Solve simultaneously: $y=0$ and $y=-x+3 \implies x=3$. Centre $=(3,0)$.

Radius $=$ distance from $(3,0)$ to $A(-1,0)$: $\sqrt{(3-(-1))^2+0^2}=4$. *(Check against $B$: $\sqrt{0^2+4^2}=4$ ✓; against $C$: $\sqrt{0^2+(-4)^2}=4$ ✓.)*

### Example 6 — Line meets circle (surd coordinates, exact chord length)

*The line $y=2x+5$ intersects the circle $x^2+y^2=30$ at points $A$ and $B$. Find the coordinates of $A$ and $B$ in surd form, and the exact length of $AB$.*

Substitute: $x^2+(2x+5)^2=30 \implies x^2+4x^2+20x+25=30 \implies 5x^2+20x-5=0 \implies x^2+4x-1=0$.

Formula, with $b^2-4ac=16-4(1)(-1)=20$: $x=\dfrac{-4\pm\sqrt{16+4}}{2}=\dfrac{-4\pm\sqrt{20}}{2}=-2\pm\sqrt5$.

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

Line: $y=m(x-13)$. Substitute, using $(x-13)^2=x^2-26x+169$: $x^2+m^2(x-13)^2=25 \implies (1+m^2)x^2-26m^2x+(169m^2-25)=0$.

A tangent touches the circle at exactly **one** point, so this quadratic must have one repeated root. Tangent $\implies \Delta=0$: $(26m^2)^2-4(1+m^2)(169m^2-25)=0$.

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

**Q8 — Challenge (style: recurring 9709 pattern).** The circle $x^2+y^2-6x+4y-12=0$ passes through the point $(6,2)$. Find the equation of the tangent to the circle at $(6,2)$, and the area of the triangle formed by this tangent and the two coordinate axes. *(Same method as Example 7, new numbers.)*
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

**A8.** Complete the square: $(x-3)^2+(y+2)^2=25$, so the centre is $(3,-2)$ and $r=5$. Check: $36+4-36+8-12=0$, so $(6,2)$ is on the circle. Radius gradient $=\dfrac{2-(-2)}{6-3}=\dfrac43$, so the tangent gradient is $-\dfrac34$ (perpendicular). Tangent: $y-2=-\dfrac34(x-6) \implies 3x+4y=26$. Intercepts: $x=\dfrac{26}3$ (put $y=0$) and $y=\dfrac{13}2$ (put $x=0$). Area $=\dfrac12\times\dfrac{26}3\times\dfrac{13}2=\dfrac{169}6\approx28.2$.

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

- [Examplicity — Coordinate geometry (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/coordinate-geometry) — diagram-led summary of the ten sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes, including the sessions referenced above (13/O/N/21, 11/O/N/21).
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations, including a dedicated "bisection of chords" page.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory was cross-checked against several revision sources and the official Cambridge syllabus. The original practice set (Q1–Q9) is written in the style of real 9709 questions; Examples 6–8 follow recurring question types (the line-circle-chord and tangent-plus-area styles of 9709/13/O/N/21 and 9709/11/O/N/21) without reproducing a specific question. In the verified set, R2, R6 and R11 carry exact Cambridge citations (Paper 11: June 2012 Q5, June 2015 Q6, November 2013 Q7); R1, R3–R5, R7–R9 and R12 come from the same end-of-chapter review set, which did not print a citation for them.
