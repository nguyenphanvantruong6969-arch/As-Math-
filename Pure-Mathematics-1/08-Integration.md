# 1.8 Integration

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.8 Integration

## Syllabus objectives

By the end of this topic you should be able to:

- understand integration as the **reverse process of differentiation**, and integrate $(ax+b)^n$ (for any rational $n$ except $-1$), together with constant multiples, sums, and differences;
- solve problems involving the evaluation of a **constant of integration**;
- evaluate **definite integrals**, including simple cases of "improper" integrals such as $\displaystyle\int_0^1 x^{-1/2}\,dx$ and $\displaystyle\int_1^\infty x^{-2}\,dx$;
- use definite integration to find: the **area** of a region bounded by a curve and lines parallel to the axes, or between a curve and a line, or between two curves; and a **volume of revolution** about one of the axes (which may involve a region not bounded by the axis of rotation).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.8 — the final Pure Mathematics 1 topic.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Integration as reverse of differentiation; $(ax+b)^n$; constant multiples, sums, differences | Steps 1–3 |
| Constant of integration | Step 4 |
| Definite integrals, including improper integrals | Steps 5–6 |
| Area (curve/axis lines, curve/line, curve/curve) | Steps 7–9 |
| Volume of revolution (including a region not bounded by the axis) | Steps 10–12 |
| *Textbook Chapter 9 — this maps directly onto syllabus section 1.8, one-to-one, unlike Chapter 7/8's split for Differentiation:* | |
| 9.1 Integration as the reverse of differentiation | Step 1 |
| 9.2 Finding the constant of integration | Step 4 |
| 9.3 Integration of expressions of the form $(ax+b)^n$ | Step 3 |
| 9.4 Further indefinite integration | Steps 2–3 combined |
| 9.5 Definite integration | Step 5 |
| 9.6 Area under a curve | Step 7 |
| 9.7 Area bounded by a curve and a line or by two curves | Step 8 |
| 9.8 Improper integrals | Step 6 |
| 9.9 Volumes of revolution | Steps 10–12 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Basic rule | $\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c \quad (n\neq-1)$ |
| $(ax+b)^n$ rule | $\displaystyle\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c \quad (n\neq-1)$ |
| Constant multiple / sum / difference | integrate term by term, exactly reversing [Differentiation](07-Differentiation.md) Step 4 |
| Definite integral | $\displaystyle\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$ — **no** "$+c$" here, it cancels |
| Swapping the limits | $\displaystyle\int_a^b f(x)\,dx=-\int_b^a f(x)\,dx$ |
| Area under a curve | $\displaystyle\int_a^b y\,dx$ — split at any $x$-axis crossing and take $\lvert\cdot\rvert$ of each piece |
| Area between curve and line, or two curves | $\displaystyle\int_a^b(\text{upper}-\text{lower})\,dx$ |
| Volume of revolution about $x$-axis | $\displaystyle V=\pi\int_a^b y^2\,dx$ |
| Volume of revolution about $y$-axis | $\displaystyle V=\pi\int_c^d x^2\,dy$ |
| Volume, region not touching the axis | $V=\pi\int(\text{outer})^2\,dx-\pi\int(\text{inner})^2\,dx$, same limits, same axis |

---

## Why this matters

This is the last Pure 1 topic, and it's genuinely the reverse of the second-to-last one: every integration rule here **undoes** a [Differentiation](07-Differentiation.md) rule you already know, so most of the "new" content is really "read Differentiation backwards." The area and volume applications then reuse the entire toolkit built across the course — factorising and the discriminant from [Quadratics](01-Quadratics.md) to find where curves cross, and the same $(ax+b)^n$ patterns from Differentiation's chain rule, just run in reverse.

**Connections to other topics:**
- **Differentiation** — every integration rule is that topic's rule read backwards; if $\frac{d}{dx}$ turns $x^{n+1}$ into $(n+1)x^n$, then $\int$ must turn $x^n$ back into $\frac{x^{n+1}}{n+1}$.
- **Quadratics** — finding where a curve crosses the $x$-axis (for splitting an area calculation) or where two curves/a curve-and-line intersect (for area-between-curves limits) is exactly the factorising/discriminant work from that file.
- **Coordinate geometry** — "area between a curve and a line" needs the line's equation, often found the same way as in that file.

---

## Concept breakdown — smallest step first

### Step 1 — Integration as the reverse of differentiation

If $\dfrac{d}{dx}[F(x)]=f(x)$, then $\displaystyle\int f(x)\,dx=F(x)+c$. The "$+c$" (**constant of integration**) is essential: since the derivative of *any* constant is $0$, differentiating $F(x)$ or $F(x)+7$ or $F(x)-100$ all give exactly the same $f(x)$ back — so reversing the process can never tell you which constant you started with, unless you're given extra information (Step 4).

<figure class="graph" id="fig-in-reverse">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="Three curves y equals x cubed minus x plus C for C equal to 2, minus 1 and minus 4, stacked vertically. At x equals 1 each has a short tangent mark of gradient 2, so they share the same gradient function. The middle one, C equal to minus 1, passes through the given point (2, 5).">
<g class="panel" data-frame="-2 3 -8 10 60 40 440 320">
<path class="axis" d="M60 217.8H500"/>
<path class="axis" d="M236 360V40"/>
<path class="axis-head" d="M507 217.8L497 213.3L497 222.3Z"/>
<path class="axis-head" d="M236 33L231.5 43L240.5 43Z"/>
<text class="label label-sm" x="504" y="237.8" text-anchor="end">x</text>
<text class="label label-sm" x="246" y="44">y</text>
<path class="tick" d="M324 214.3V221.3"/>
<text class="tick-num" x="324" y="235.8" text-anchor="middle">1</text>
<path class="tick" d="M412 214.3V221.3"/>
<text class="tick-num" x="412" y="235.8" text-anchor="middle">2</text>
<path class="tick" d="M232.5 128.9H239.5"/>
<text class="tick-num" x="225" y="132.9" text-anchor="end">5</text>
<text class="tick-num" x="228" y="234.8" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,0,-1,2" d="M68.8 270.4L70.3 267.4L71.9 264.4L73.4 261.5L75 258.6L76.5 255.9L78 253.1L79.6 250.5L81.1 247.9L82.7 245.3L84.2 242.8L85.7 240.4L87.3 238L88.8 235.7L90.4 233.4L91.9 231.2L93.4 229L95 226.9L96.5 224.8L98.1 222.8L99.6 220.9L101.1 219L102.7 217.1L104.2 215.3L105.8 213.5L107.3 211.8L108.8 210.2L110.4 208.6L111.9 207L113.5 205.5L115 204L116.5 202.6L118.1 201.2L119.6 199.8L121.2 198.5L122.7 197.3L124.2 196.1L125.8 194.9L127.3 193.8L128.9 192.7L130.4 191.6L131.9 190.6L133.5 189.6L135 188.7L136.6 187.8L138.1 186.9L139.6 186.1L141.2 185.3L142.7 184.6L144.3 183.8L145.8 183.1L147.3 182.5L148.9 181.9L150.4 181.3L152 180.7L153.5 180.2L155 179.7L156.6 179.2L158.1 178.8L159.7 178.4L161.2 178L162.7 177.7L164.3 177.4L165.8 177.1L167.4 176.8L168.9 176.5L170.4 176.3L172 176.1L173.5 176L175.1 175.8L176.6 175.7L178.1 175.6L179.7 175.5L181.2 175.4L182.8 175.4L184.3 175.4L185.8 175.4L187.4 175.4L188.9 175.4L190.5 175.5L192 175.6L193.5 175.6L195.1 175.7L196.6 175.9L198.2 176L199.7 176.1L201.2 176.3L202.8 176.5L204.3 176.7L205.9 176.8L207.4 177.1L208.9 177.3L210.5 177.5L212 177.7L213.6 178L215.1 178.2L216.6 178.5L218.2 178.8L219.7 179L221.3 179.3L222.8 179.6L224.3 179.9L225.9 180.2L227.4 180.5L229 180.8L230.5 181.1L232 181.4L233.6 181.7L235.1 182L236.7 182.4L238.2 182.7L239.7 183L241.3 183.3L242.8 183.6L244.4 183.9L245.9 184.2L247.4 184.5L249 184.8L250.5 185.1L252.1 185.4L253.6 185.6L255.1 185.9L256.7 186.2L258.2 186.4L259.8 186.7L261.3 186.9L262.8 187.1L264.4 187.4L265.9 187.6L267.5 187.8L269 188L270.5 188.1L272.1 188.3L273.6 188.4L275.2 188.6L276.7 188.7L278.2 188.8L279.8 188.9L281.3 188.9L282.9 189L284.4 189L285.9 189.1L287.5 189.1L289 189L290.6 189L292.1 188.9L293.6 188.9L295.2 188.8L296.7 188.6L298.3 188.5L299.8 188.3L301.3 188.1L302.9 187.9L304.4 187.7L306 187.4L307.5 187.1L309 186.8L310.6 186.5L312.1 186.1L313.7 185.7L315.2 185.3L316.7 184.8L318.3 184.3L319.8 183.8L321.4 183.2L322.9 182.7L324.4 182L326 181.4L327.5 180.7L329.1 180L330.6 179.2L332.1 178.5L333.7 177.6L335.2 176.8L336.8 175.9L338.3 175L339.8 174L341.4 173L342.9 171.9L344.5 170.8L346 169.7L347.5 168.6L349.1 167.3L350.6 166.1L352.2 164.8L353.7 163.5L355.2 162.1L356.8 160.7L358.3 159.2L359.9 157.7L361.4 156.1L362.9 154.5L364.5 152.9L366 151.1L367.6 149.4L369.1 147.6L370.6 145.7L372.2 143.9L373.7 141.9L375.3 139.9L376.8 137.8L378.3 135.7L379.9 133.6L381.4 131.4L383 129.1L384.5 126.8L386 124.4L387.6 122L389.1 119.5L390.7 117L392.2 114.4L393.7 111.7L395.3 109L396.8 106.2L398.4 103.4L399.9 100.5L401.4 97.5L403 94.5L404.5 91.4L406.1 88.3L407.6 85.1L409.1 81.8L410.7 78.5L412.2 75.1L413.8 71.6L415.3 68.1L416.8 64.5L418.4 60.8L419.9 57.1L421.5 53.3L423 49.4L424.5 45.5L426.1 41.5L426.6 40"/>
<path class="curve" data-fn="poly:1,0,-1,-1" d="M95.2 279.9L96.8 277.8L98.4 275.8L99.9 273.8L101.5 271.8L103.1 270L104.7 268.1L106.2 266.3L107.8 264.6L109.4 262.9L111 261.3L112.5 259.7L114.1 258.2L115.7 256.7L117.3 255.2L118.8 253.8L120.4 252.5L122 251.2L123.6 249.9L125.2 248.7L126.7 247.5L128.3 246.4L129.9 245.3L131.5 244.2L133 243.2L134.6 242.3L136.2 241.3L137.8 240.4L139.3 239.6L140.9 238.8L142.5 238L144.1 237.2L145.7 236.5L147.2 235.9L148.8 235.2L150.4 234.6L152 234.1L153.5 233.5L155.1 233L156.7 232.5L158.3 232.1L159.8 231.7L161.4 231.3L163 231L164.6 230.6L166.2 230.3L167.7 230.1L169.3 229.8L170.9 229.6L172.5 229.4L174 229.2L175.6 229.1L177.2 229L178.8 228.9L180.3 228.8L181.9 228.8L183.5 228.7L185.1 228.7L186.6 228.7L188.2 228.7L189.8 228.8L191.4 228.9L193 228.9L194.5 229L196.1 229.2L197.7 229.3L199.3 229.4L200.8 229.6L202.4 229.8L204 229.9L205.6 230.1L207.1 230.4L208.7 230.6L210.3 230.8L211.9 231L213.4 231.3L215 231.6L216.6 231.8L218.2 232.1L219.8 232.4L221.3 232.7L222.9 233L224.5 233.3L226.1 233.6L227.6 233.9L229.2 234.2L230.8 234.5L232.4 234.8L233.9 235.1L235.5 235.5L237.1 235.8L238.7 236.1L240.3 236.4L241.8 236.7L243.4 237L245 237.4L246.6 237.7L248.1 238L249.7 238.3L251.3 238.6L252.9 238.8L254.4 239.1L256 239.4L257.6 239.7L259.2 239.9L260.8 240.2L262.3 240.4L263.9 240.6L265.5 240.8L267.1 241L268.6 241.2L270.2 241.4L271.8 241.6L273.4 241.7L274.9 241.9L276.5 242L278.1 242.1L279.7 242.2L281.2 242.3L282.8 242.3L284.4 242.4L286 242.4L287.6 242.4L289.1 242.4L290.7 242.3L292.3 242.3L293.9 242.2L295.4 242.1L297 242L298.6 241.8L300.2 241.6L301.7 241.4L303.3 241.2L304.9 240.9L306.5 240.7L308.1 240.4L309.6 240L311.2 239.7L312.8 239.3L314.4 238.8L315.9 238.4L317.5 237.9L319.1 237.4L320.7 236.8L322.2 236.2L323.8 235.6L325.4 235L327 234.3L328.5 233.6L330.1 232.8L331.7 232L333.3 231.2L334.9 230.3L336.4 229.4L338 228.5L339.6 227.5L341.2 226.5L342.7 225.4L344.3 224.3L345.9 223.1L347.5 221.9L349 220.7L350.6 219.4L352.2 218.1L353.8 216.7L355.4 215.3L356.9 213.9L358.5 212.3L360.1 210.8L361.7 209.2L363.2 207.5L364.8 205.8L366.4 204.1L368 202.3L369.5 200.4L371.1 198.5L372.7 196.5L374.3 194.5L375.8 192.5L377.4 190.3L379 188.2L380.6 185.9L382.2 183.6L383.7 181.3L385.3 178.9L386.9 176.4L388.5 173.9L390 171.3L391.6 168.7L393.2 166L394.8 163.2L396.3 160.4L397.9 157.5L399.5 154.6L401.1 151.6L402.7 148.5L404.2 145.3L405.8 142.1L407.4 138.9L409 135.5L410.5 132.1L412.1 128.6L413.7 125.1L415.3 121.5L416.8 117.8L418.4 114.1L420 110.2L421.6 106.3L423.1 102.4L424.7 98.3L426.3 94.2L427.9 90L429.5 85.8L431 81.4L432.6 77L434.2 72.5L435.8 68L437.3 63.3L438.9 58.6L440.5 53.8L442.1 48.9L443.6 44L444.9 40"/>
<path class="curve-3" data-fn="poly:1,0,-1,-4" d="M121.6 304.8L123.1 303.6L124.7 302.4L126.2 301.2L127.8 300.1L129.3 299L130.8 298L132.4 297L133.9 296L135.5 295.1L137 294.2L138.5 293.3L140.1 292.5L141.6 291.8L143.2 291L144.7 290.3L146.2 289.6L147.8 289L149.3 288.4L150.9 287.8L152.4 287.2L153.9 286.7L155.5 286.2L157 285.8L158.6 285.4L160.1 285L161.6 284.6L163.2 284.3L164.7 283.9L166.3 283.6L167.8 283.4L169.3 283.1L170.9 282.9L172.4 282.7L174 282.6L175.5 282.4L177 282.3L178.6 282.2L180.1 282.2L181.7 282.1L183.2 282.1L184.7 282L186.3 282.1L187.8 282.1L189.4 282.1L190.9 282.2L192.4 282.2L194 282.3L195.5 282.4L197.1 282.6L198.6 282.7L200.1 282.8L201.7 283L203.2 283.2L204.8 283.4L206.3 283.6L207.8 283.8L209.4 284L210.9 284.2L212.5 284.5L214 284.7L215.5 285L217.1 285.2L218.6 285.5L220.2 285.8L221.7 286.1L223.2 286.4L224.8 286.7L226.3 287L227.9 287.3L229.4 287.6L230.9 287.9L232.5 288.2L234 288.5L235.6 288.8L237.1 289.1L238.6 289.4L240.2 289.7L241.7 290L243.3 290.3L244.8 290.6L246.3 290.9L247.9 291.2L249.4 291.5L251 291.8L252.5 292.1L254 292.4L255.6 292.6L257.1 292.9L258.7 293.2L260.2 293.4L261.7 293.6L263.3 293.9L264.8 294.1L266.4 294.3L267.9 294.5L269.4 294.7L271 294.8L272.5 295L274.1 295.1L275.6 295.3L277.1 295.4L278.7 295.5L280.2 295.6L281.8 295.6L283.3 295.7L284.8 295.7L286.4 295.7L287.9 295.7L289.5 295.7L291 295.7L292.5 295.6L294.1 295.5L295.6 295.4L297.2 295.3L298.7 295.1L300.2 295L301.8 294.8L303.3 294.5L304.9 294.3L306.4 294L307.9 293.7L309.5 293.4L311 293L312.6 292.6L314.1 292.2L315.6 291.8L317.2 291.3L318.7 290.8L320.3 290.3L321.8 289.7L323.3 289.2L324.9 288.5L326.4 287.9L328 287.2L329.5 286.5L331 285.7L332.6 284.9L334.1 284.1L335.7 283.2L337.2 282.3L338.7 281.4L340.3 280.4L341.8 279.4L343.4 278.3L344.9 277.2L346.4 276.1L348 274.9L349.5 273.7L351.1 272.4L352.6 271.1L354.1 269.7L355.7 268.3L357.2 266.9L358.8 265.4L360.3 263.9L361.8 262.3L363.4 260.7L364.9 259L366.5 257.3L368 255.6L369.5 253.7L371.1 251.9L372.6 250L374.2 248L375.7 246L377.2 243.9L378.8 241.8L380.3 239.6L381.9 237.4L383.4 235.1L384.9 232.8L386.5 230.4L388 228L389.6 225.4L391.1 222.9L392.6 220.3L394.2 217.6L395.7 214.9L397.3 212.1L398.8 209.2L400.3 206.3L401.9 203.3L403.4 200.3L405 197.2L406.5 194L408 190.8L409.6 187.5L411.1 184.2L412.7 180.7L414.2 177.3L415.7 173.7L417.3 170.1L418.8 166.4L420.4 162.7L421.9 158.8L423.4 155L425 151L426.5 147L428.1 142.9L429.6 138.7L431.1 134.5L432.7 130.1L434.2 125.8L435.8 121.3L437.3 116.8L438.8 112.2L440.4 107.5L441.9 102.7L443.5 97.9L445 93L446.5 88L448.1 82.9L449.6 77.7L451.2 72.5L452.7 67.2L454.2 61.8L455.8 56.3L457.3 50.8L458.9 45.2L460.3 40"/>
<path class="dim" d="M288.8 196.4L359.2 168"/>
<circle class="point" data-id="x1-c2" cx="324" cy="182.2" r="4.6"/>
<path class="dim" d="M288.8 249.8L359.2 221.3"/>
<circle class="point" data-id="x1-c-1" cx="324" cy="235.6" r="4.6"/>
<path class="dim" d="M288.8 303.1L359.2 274.7"/>
<circle class="point" data-id="x1-c-4" cx="324" cy="288.9" r="4.6"/>
<circle class="point-key" data-id="given" cx="412" cy="128.9" r="4.6"/>
<text class="label label-sm" x="420" y="132.9" text-anchor="start">(2, 5)</text>
<text class="label label-sm" x="72.8" y="176.2" text-anchor="start">C = 2</text>
<text class="label label-sm label-work" x="99.2" y="229.6" text-anchor="start">C = −1</text>
<text class="label label-sm" x="125.6" y="282.9" text-anchor="start">C = −4</text>
<text class="label label-sm" x="330" y="28" text-anchor="middle">all tangents at x = 1 have gradient 2</text>
</g>
</svg>
<figcaption><strong>Integration returns a whole family.</strong> dy/dx = 3x² − 1 integrates to y = x³ − x + C: the curves differ by a vertical shift and have equal gradients at the same x. A condition such as (2, 5) fixes C: 5 = 8 − 2 + C, so C = −1.</figcaption>
</figure>

### Step 2 — The basic rule, and the three "for free" rules

$$\int x^n\,dx=\frac{x^{n+1}}{n+1}+c \qquad (n\neq-1)$$
In words: raise the power by $1$, then divide by the *new* power. (The case $n=-1$ is excluded because $\frac{x^0}{0}$ is undefined — integrating $x^{-1}=\frac1x$ needs logarithms, outside this syllabus.)

Exactly as with differentiation, you get these for free, term by term:
$$\int kf(x)\,dx=k\int f(x)\,dx \qquad\qquad \int[f(x)\pm g(x)]\,dx=\int f(x)\,dx\pm\int g(x)\,dx$$

**Worked illustration (syllabus's own example):** $\displaystyle\int(2x^3-5x+1)\,dx=\frac{2x^4}4-\frac{5x^2}2+x+c=\frac{x^4}2-\frac{5x^2}2+x+c$.

### Step 3 — Integrating $(ax+b)^n$ — the reverse chain rule

$$\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c \qquad (n\neq-1)$$
Compare to Differentiation's chain rule: differentiating $(ax+b)^{n+1}$ brings down a factor of $a(n+1)$ (power rule $\times$ inner derivative $a$) — integration undoes exactly that, so you raise the power by $1$ **and** divide by $a(n+1)$ (not just $n+1$ — forgetting the extra $a$ is the single most common error in this whole topic).

**Worked illustration (syllabus's own example):** $\displaystyle\int\frac{1}{(2x+3)^2}\,dx=\int(2x+3)^{-2}\,dx=\frac{(2x+3)^{-1}}{2\times(-1)}+c=-\frac{1}{2(2x+3)}+c$.

### Step 4 — Finding the constant of integration

Given $\dfrac{dy}{dx}$ and one point $(x_1,y_1)$ on the curve:
1. Integrate $\dfrac{dy}{dx}$ to get $y=F(x)+c$.
2. Substitute the known point into this equation.
3. Solve for $c$, then write the full equation of the curve.

**Worked illustration (syllabus's own example):** find the equation of the curve through $(1,-2)$ for which $\dfrac{dy}{dx}=\sqrt{2x+1}$.
$$y=\int(2x+1)^{1/2}\,dx=\frac{(2x+1)^{3/2}}{2\times\frac32}+c=\frac{(2x+1)^{3/2}}3+c$$
At $(1,-2)$: $-2=\dfrac{3^{3/2}}3+c=\dfrac{3\sqrt3}3+c=\sqrt3+c \implies c=-2-\sqrt3$.
$$y=\frac{(2x+1)^{3/2}}3-2-\sqrt3$$

### Step 5 — Definite integrals

$$\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$$
Find the antiderivative exactly as before, then substitute the top limit, substitute the bottom limit, and subtract — **no constant of integration is needed**, since it would appear in both $F(b)$ and $F(a)$ and cancel out.

**One more definite-integral rule worth knowing:** swapping the limits negates the integral, $\displaystyle\int_a^b f(x)\,dx=-\int_b^a f(x)\,dx$ — this follows immediately from $F(b)-F(a)=-\big[F(a)-F(b)\big]$, and occasionally lets you reuse a value you've already found without recomputing it.

### Step 6 — Improper integrals (simple cases)

An integral is called "improper" when either the interval is **infinite**, or the function **blows up (is undefined)** at one of the two endpoints of the interval. There are exactly **four** ways this can happen, and all four are handled the same way — replace the troublesome limit with a letter (say $X$), evaluate the definite integral as normal, then take the limit as $X$ tends to the value you replaced:

| Case | What's improper | Method |
|---|---|---|
| 1 | Upper limit is $\infty$: $\displaystyle\int_a^\infty f(x)\,dx$ | replace $\infty$ with $X$, evaluate $\big[F(x)\big]_a^X$, let $X\to\infty$ |
| 2 | Lower limit is $-\infty$: $\displaystyle\int_{-\infty}^b f(x)\,dx$ | replace $-\infty$ with $X$, evaluate $\big[F(x)\big]_X^b$, let $X\to-\infty$ |
| 3 | $f(x)$ undefined at the lower limit $a$: $\displaystyle\int_a^b f(x)\,dx$ | replace $a$ with $X$, evaluate $\big[F(x)\big]_X^b$, let $X\to a$ |
| 4 | $f(x)$ undefined at the upper limit $b$: $\displaystyle\int_a^b f(x)\,dx$ | replace $b$ with $X$, evaluate $\big[F(x)\big]_a^X$, let $X\to b$ |

At this level, all four "simple" cases give a sensible, finite final answer — you're never asked to show *divergence*, only to evaluate a limit that turns out to exist.

**Worked illustrations (syllabus's own examples — case 3, then case 1):**
$$\int_0^1 x^{-1/2}\,dx=\Big[2x^{1/2}\Big]_0^1=2(1)-2(0)=2$$
$$\int_1^\infty x^{-2}\,dx=\left[-\frac1x\right]_1^\infty=\left(-\frac1\infty\right)-\left(-\frac11\right)=0-(-1)=1$$
(In the second, $-\frac1x\to0$ as $x\to\infty$ — that's the only "limit" reasoning needed.) **Cases 2 and 4** (infinite lower limit; undefined at the upper limit) work identically — see Examples 13 and 14.

<figure class="graph" id="fig-in-improper">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="The graphs of y equals 1 over x squared (solid) and y equals 1 over x (dashed) for x from 0.5 to 7, both through (1, 1). The region under 1 over x squared between x equals 1 and x equals 6 is shaded and keeps thinning out; the dashed curve stays higher.">
<g class="panel" data-frame="-0.3 7 -0.3 2.2 60 40 440 300">
<polygon class="shade" points="138.4,304.0 138.4,184.0 143.4,201.8 148.4,215.8 153.4,227.2 158.4,236.5 163.5,244.2 168.5,250.7 173.5,256.1 178.5,260.8 183.6,264.8 188.6,268.3 193.6,271.3 198.6,274.0 203.7,276.4 208.7,278.4 213.7,280.3 218.7,282.0 223.7,283.5 228.8,284.8 233.8,286.0 238.8,287.1 243.8,288.1 248.9,289.1 253.9,289.9 258.9,290.7 263.9,291.4 268.9,292.0 274.0,292.6 279.0,293.2 284.0,293.7 289.0,294.2 294.1,294.7 299.1,295.1 304.1,295.5 309.1,295.8 314.2,296.2 319.2,296.5 324.2,296.8 329.2,297.1 334.2,297.4 339.3,297.6 344.3,297.8 349.3,298.1 354.3,298.3 359.4,298.5 364.4,298.7 369.4,298.9 374.4,299.0 379.5,299.2 384.5,299.4 389.5,299.5 394.5,299.6 399.5,299.8 404.6,299.9 409.6,300.0 414.6,300.2 419.6,300.3 424.7,300.4 429.7,300.5 434.7,300.6 439.7,300.7 439.7,304.0"/>
<path class="axis" d="M60 304H500"/>
<path class="axis" d="M78.1 340V40"/>
<path class="axis-head" d="M507 304L497 299.5L497 308.5Z"/>
<path class="axis-head" d="M78.1 33L73.6 43L82.6 43Z"/>
<text class="label label-sm" x="504" y="324" text-anchor="end">x</text>
<text class="label label-sm" x="88.1" y="44">y</text>
<path class="tick" d="M138.4 300.5V307.5"/>
<text class="tick-num" x="138.4" y="322" text-anchor="middle">1</text>
<path class="tick" d="M198.6 300.5V307.5"/>
<text class="tick-num" x="198.6" y="322" text-anchor="middle">2</text>
<path class="tick" d="M319.2 300.5V307.5"/>
<text class="tick-num" x="319.2" y="322" text-anchor="middle">4</text>
<path class="tick" d="M439.7 300.5V307.5"/>
<text class="tick-num" x="439.7" y="322" text-anchor="middle">6</text>
<path class="tick" d="M74.6 184H81.6"/>
<text class="tick-num" x="67.1" y="188" text-anchor="end">1</text>
<text class="tick-num" x="70.1" y="321" text-anchor="end">0</text>
<path class="curve" data-fn="pow:1,-2" d="M119.1 44.9L119.6 51.6L120.2 58.1L120.7 64.4L121.3 70.4L121.8 76.1L122.4 81.7L122.9 87.1L123.5 92.2L124 97.2L124.5 102L125.1 106.7L125.6 111.2L126.2 115.5L126.7 119.7L127.3 123.8L127.8 127.7L128.4 131.5L128.9 135.2L129.4 138.7L130 142.2L130.5 145.5L131.1 148.7L131.6 151.9L132.2 154.9L132.7 157.9L133.2 160.8L133.8 163.5L134.3 166.2L134.9 168.9L135.4 171.4L136 173.9L136.5 176.3L137.1 178.7L137.6 180.9L138.1 183.2L138.7 185.3L139.2 187.4L139.8 189.5L140.3 191.5L140.9 193.4L141.4 195.3L142 197.1L142.5 198.9L143 200.7L143.6 202.4L144.1 204.1L144.7 205.7L145.2 207.3L145.8 208.8L146.3 210.3L146.9 211.8L147.4 213.3L147.9 214.7L148.5 216L149 217.4L149.6 218.7L150.1 220L150.7 221.2L151.2 222.5L151.8 223.7L152.3 224.8L152.8 226L153.4 227.1L153.9 228.2L154.5 229.3L155 230.3L155.6 231.4L156.1 232.4L156.6 233.4L157.2 234.3L157.7 235.3L158.3 236.2L158.8 237.1L159.4 238L159.9 238.9L160.5 239.8L161 240.6L161.5 241.4L162.1 242.2L162.6 243L163.2 243.8L163.7 244.6L164.3 245.3L164.8 246L165.4 246.8L165.9 247.5L166.4 248.2L167 248.8L167.5 249.5L168.1 250.2L168.6 250.8L169.2 251.4L169.7 252.1L170.3 252.7L170.8 253.3L171.3 253.9L171.9 254.5L172.4 255L173 255.6L173.5 256.1L174.1 256.7L174.6 257.2L175.1 257.7L175.7 258.2L176.2 258.7L176.8 259.2L177.3 259.7L177.9 260.2L178.4 260.7L179 261.2L179.5 261.6L180 262.1L180.6 262.5L181.1 262.9L181.7 263.4L182.2 263.8L182.8 264.2L183.3 264.6L183.9 265L184.4 265.4L184.9 265.8L185.5 266.2L186 266.6L186.6 267L187.1 267.3L187.7 267.7L188.2 268.1L188.8 268.4L189.3 268.8L189.8 269.1L190.4 269.4L190.9 269.8L191.5 270.1L192 270.4L192.6 270.7L193.1 271L193.6 271.4L194.2 271.7L194.7 272L195.3 272.3L195.8 272.6L196.4 272.8L196.9 273.1L197.5 273.4L198 273.7L198.5 274L199.1 274.2L199.6 274.5L200.2 274.8L200.7 275L201.3 275.3L201.8 275.5L202.4 275.8L202.9 276L203.4 276.3L204 276.5L204.5 276.7L205.1 277L205.6 277.2L206.2 277.4L206.7 277.6L207.3 277.9L207.8 278.1L208.3 278.3L208.9 278.5L209.4 278.7L210 278.9L210.5 279.1L211.1 279.3L211.6 279.5L212.1 279.7L212.7 279.9L213.2 280.1L213.8 280.3L214.3 280.5L214.9 280.7L215.4 280.9L216 281.1L216.5 281.2L217 281.4L217.6 281.6L218.1 281.8L218.7 281.9L219.2 282.1L219.8 282.3L220.3 282.4L220.9 282.6L221.4 282.8L221.9 282.9L222.5 283.1L223 283.3L223.6 283.4L224.1 283.6L224.7 283.7L225.2 283.9L225.8 284L226.3 284.2L226.8 284.3L227.4 284.4L227.9 284.6L228.5 284.7L229 284.9L229.6 285L230.1 285.1L230.7 285.3L231.2 285.4L231.7 285.5L232.3 285.7L232.8 285.8L233.4 285.9L233.9 286L234.5 286.2L235 286.3L235.5 286.4L236.1 286.5L236.6 286.7L237.2 286.8L237.7 286.9L238.3 287L238.8 287.1L239.4 287.2L239.9 287.4L240.4 287.5L241 287.6L241.5 287.7L242.1 287.8L242.6 287.9L243.2 288L243.7 288.1L244.3 288.2L244.8 288.3L245.3 288.4L245.9 288.5L246.4 288.6L247 288.7L247.5 288.8L248.1 288.9L248.6 289L249.2 289.1L249.7 289.2L250.2 289.3L250.8 289.4L251.3 289.5L251.9 289.6L252.4 289.7L253 289.7L253.5 289.8L254 289.9L254.6 290L255.1 290.1L255.7 290.2L256.2 290.3L256.8 290.3L257.3 290.4L257.9 290.5L258.4 290.6L258.9 290.7L259.5 290.8L260 290.8L260.6 290.9L261.1 291L261.7 291.1L262.2 291.1L262.8 291.2L263.3 291.3L263.8 291.4L264.4 291.4L264.9 291.5L265.5 291.6L266 291.7L266.6 291.7L267.1 291.8L267.7 291.9L268.2 291.9L268.7 292L269.3 292.1L269.8 292.1L270.4 292.2L270.9 292.3L271.5 292.3L272 292.4L272.5 292.5L273.1 292.5L273.6 292.6L274.2 292.7L274.7 292.7L275.3 292.8L275.8 292.8L276.4 292.9L276.9 293L277.4 293L278 293.1L278.5 293.2L279.1 293.2L279.6 293.3L280.2 293.3L280.7 293.4L281.3 293.4L281.8 293.5L282.3 293.6L282.9 293.6L283.4 293.7L284 293.7L284.5 293.8L285.1 293.8L285.6 293.9L286.2 293.9L286.7 294L287.2 294L287.8 294.1L288.3 294.1L288.9 294.2L289.4 294.2L290 294.3L290.5 294.3L291.1 294.4L291.6 294.4L292.1 294.5L292.7 294.5L293.2 294.6L293.8 294.6L294.3 294.7L294.9 294.7L295.4 294.8L295.9 294.8L296.5 294.9L297 294.9L297.6 295L298.1 295L298.7 295L299.2 295.1L299.8 295.1L300.3 295.2L300.8 295.2L301.4 295.3L301.9 295.3L302.5 295.3L303 295.4L303.6 295.4L304.1 295.5L304.7 295.5L305.2 295.5L305.7 295.6L306.3 295.6L306.8 295.7L307.4 295.7L307.9 295.7L308.5 295.8L309 295.8L309.6 295.9L310.1 295.9L310.6 295.9L311.2 296L311.7 296L312.3 296.1L312.8 296.1L313.4 296.1L313.9 296.2L314.4 296.2L315 296.2L315.5 296.3L316.1 296.3L316.6 296.3L317.2 296.4L317.7 296.4L318.3 296.4L318.8 296.5L319.3 296.5L319.9 296.5L320.4 296.6L321 296.6L321.5 296.6L322.1 296.7L322.6 296.7L323.2 296.7L323.7 296.8L324.2 296.8L324.8 296.8L325.3 296.9L325.9 296.9L326.4 296.9L327 297L327.5 297L328.1 297L328.6 297.1L329.1 297.1L329.7 297.1L330.2 297.1L330.8 297.2L331.3 297.2L331.9 297.2L332.4 297.3L332.9 297.3L333.5 297.3L334 297.3L334.6 297.4L335.1 297.4L335.7 297.4L336.2 297.5L336.8 297.5L337.3 297.5L337.8 297.5L338.4 297.6L338.9 297.6L339.5 297.6L340 297.6L340.6 297.7L341.1 297.7L341.7 297.7L342.2 297.8L342.7 297.8L343.3 297.8L343.8 297.8L344.4 297.9L344.9 297.9L345.5 297.9L346 297.9L346.6 298L347.1 298L347.6 298L348.2 298L348.7 298L349.3 298.1L349.8 298.1L350.4 298.1L350.9 298.1L351.4 298.2L352 298.2L352.5 298.2L353.1 298.2L353.6 298.3L354.2 298.3L354.7 298.3L355.3 298.3L355.8 298.3L356.3 298.4L356.9 298.4L357.4 298.4L358 298.4L358.5 298.5L359.1 298.5L359.6 298.5L360.2 298.5L360.7 298.5L361.2 298.6L361.8 298.6L362.3 298.6L362.9 298.6L363.4 298.6L364 298.7L364.5 298.7L365.1 298.7L365.6 298.7L366.1 298.7L366.7 298.8L367.2 298.8L367.8 298.8L368.3 298.8L368.9 298.8L369.4 298.9L370 298.9L370.5 298.9L371 298.9L371.6 298.9L372.1 299L372.7 299L373.2 299L373.8 299L374.3 299L374.8 299L375.4 299.1L375.9 299.1L376.5 299.1L377 299.1L377.6 299.1L378.1 299.2L378.7 299.2L379.2 299.2L379.7 299.2L380.3 299.2L380.8 299.2L381.4 299.3L381.9 299.3L382.5 299.3L383 299.3L383.6 299.3L384.1 299.3L384.6 299.4L385.2 299.4L385.7 299.4L386.3 299.4L386.8 299.4L387.4 299.4L387.9 299.5L388.5 299.5L389 299.5L389.5 299.5L390.1 299.5L390.6 299.5L391.2 299.6L391.7 299.6L392.3 299.6L392.8 299.6L393.3 299.6L393.9 299.6L394.4 299.6L395 299.7L395.5 299.7L396.1 299.7L396.6 299.7L397.2 299.7L397.7 299.7L398.2 299.7L398.8 299.8L399.3 299.8L399.9 299.8L400.4 299.8L401 299.8L401.5 299.8L402.1 299.8L402.6 299.9L403.1 299.9L403.7 299.9L404.2 299.9L404.8 299.9L405.3 299.9L405.9 299.9L406.4 300L407 300L407.5 300L408 300L408.6 300L409.1 300L409.7 300L410.2 300L410.8 300.1L411.3 300.1L411.8 300.1L412.4 300.1L412.9 300.1L413.5 300.1L414 300.1L414.6 300.1L415.1 300.2L415.7 300.2L416.2 300.2L416.7 300.2L417.3 300.2L417.8 300.2L418.4 300.2L418.9 300.2L419.5 300.3L420 300.3L420.6 300.3L421.1 300.3L421.6 300.3L422.2 300.3L422.7 300.3L423.3 300.3L423.8 300.4L424.4 300.4L424.9 300.4L425.5 300.4L426 300.4L426.5 300.4L427.1 300.4L427.6 300.4L428.2 300.4L428.7 300.5L429.3 300.5L429.8 300.5L430.4 300.5L430.9 300.5L431.4 300.5L432 300.5L432.5 300.5L433.1 300.5L433.6 300.6L434.2 300.6L434.7 300.6L435.2 300.6L435.8 300.6L436.3 300.6L436.9 300.6L437.4 300.6L438 300.6L438.5 300.6L439.1 300.7L439.6 300.7L440.1 300.7L440.7 300.7L441.2 300.7L441.8 300.7L442.3 300.7L442.9 300.7L443.4 300.7L444 300.7L444.5 300.8L445 300.8L445.6 300.8L446.1 300.8L446.7 300.8L447.2 300.8L447.8 300.8L448.3 300.8L448.9 300.8L449.4 300.8L449.9 300.8L450.5 300.9L451 300.9L451.6 300.9L452.1 300.9L452.7 300.9L453.2 300.9L453.7 300.9L454.3 300.9L454.8 300.9L455.4 300.9L455.9 300.9L456.5 301L457 301L457.6 301L458.1 301L458.6 301L459.2 301L459.7 301L460.3 301L460.8 301L461.4 301L461.9 301L462.5 301L463 301.1L463.5 301.1L464.1 301.1L464.6 301.1L465.2 301.1L465.7 301.1L466.3 301.1L466.8 301.1L467.4 301.1L467.9 301.1L468.4 301.1L469 301.1L469.5 301.2L470.1 301.2L470.6 301.2L471.2 301.2L471.7 301.2L472.2 301.2L472.8 301.2L473.3 301.2L473.9 301.2L474.4 301.2L475 301.2L475.5 301.2L476.1 301.2L476.6 301.3L477.1 301.3L477.7 301.3L478.2 301.3L478.8 301.3L479.3 301.3L479.9 301.3L480.4 301.3L481 301.3L481.5 301.3L482 301.3L482.6 301.3L483.1 301.3L483.7 301.3L484.2 301.4L484.8 301.4L485.3 301.4L485.9 301.4L486.4 301.4L486.9 301.4L487.5 301.4L488 301.4L488.6 301.4L489.1 301.4L489.7 301.4L490.2 301.4L490.7 301.4L491.3 301.4L491.8 301.5L492.4 301.5L492.9 301.5L493.5 301.5L494 301.5L494.6 301.5L495.1 301.5L495.6 301.5L496.2 301.5L496.7 301.5L497.3 301.5L497.8 301.5L498.4 301.5L498.9 301.5L499.5 301.5L500 301.6"/>
<path class="curve-3" data-fn="pow:1,-1" d="M108.2 64L108.8 68.3L109.3 72.4L109.9 76.3L110.4 80.2L110.9 83.9L111.5 87.5L112 90.9L112.6 94.3L113.1 97.5L113.7 100.7L114.2 103.8L114.7 106.7L115.3 109.6L115.8 112.4L116.4 115.1L116.9 117.8L117.5 120.4L118 122.9L118.6 125.3L119.1 127.7L119.6 130L120.2 132.2L120.7 134.4L121.3 136.6L121.8 138.6L122.4 140.7L122.9 142.7L123.5 144.6L124 146.5L124.5 148.3L125.1 150.1L125.6 151.9L126.2 153.6L126.7 155.3L127.3 156.9L127.8 158.5L128.4 160.1L128.9 161.7L129.4 163.2L130 164.6L130.5 166.1L131.1 167.5L131.6 168.9L132.2 170.3L132.7 171.6L133.2 172.9L133.8 174.2L134.3 175.4L134.9 176.7L135.4 177.9L136 179.1L136.5 180.2L137.1 181.4L137.6 182.5L138.1 183.6L138.7 184.7L139.2 185.7L139.8 186.8L140.3 187.8L140.9 188.8L141.4 189.8L142 190.8L142.5 191.7L143 192.7L143.6 193.6L144.1 194.5L144.7 195.4L145.2 196.3L145.8 197.1L146.3 198L146.9 198.8L147.4 199.7L147.9 200.5L148.5 201.3L149 202.1L149.6 202.8L150.1 203.6L150.7 204.3L151.2 205.1L151.8 205.8L152.3 206.5L152.8 207.2L153.4 207.9L153.9 208.6L154.5 209.3L155 210L155.6 210.6L156.1 211.3L156.6 211.9L157.2 212.6L157.7 213.2L158.3 213.8L158.8 214.4L159.4 215L159.9 215.6L160.5 216.2L161 216.8L161.5 217.3L162.1 217.9L162.6 218.5L163.2 219L163.7 219.5L164.3 220.1L164.8 220.6L165.4 221.1L165.9 221.6L166.4 222.1L167 222.6L167.5 223.1L168.1 223.6L168.6 224.1L169.2 224.6L169.7 225.1L170.3 225.5L170.8 226L171.3 226.4L171.9 226.9L172.4 227.3L173 227.8L173.5 228.2L174.1 228.6L174.6 229.1L175.1 229.5L175.7 229.9L176.2 230.3L176.8 230.7L177.3 231.1L177.9 231.5L178.4 231.9L179 232.3L179.5 232.7L180 233.1L180.6 233.4L181.1 233.8L181.7 234.2L182.2 234.5L182.8 234.9L183.3 235.3L183.9 235.6L184.4 236L184.9 236.3L185.5 236.7L186 237L186.6 237.3L187.1 237.7L187.7 238L188.2 238.3L188.8 238.6L189.3 239L189.8 239.3L190.4 239.6L190.9 239.9L191.5 240.2L192 240.5L192.6 240.8L193.1 241.1L193.6 241.4L194.2 241.7L194.7 242L195.3 242.3L195.8 242.6L196.4 242.9L196.9 243.1L197.5 243.4L198 243.7L198.5 244L199.1 244.2L199.6 244.5L200.2 244.8L200.7 245L201.3 245.3L201.8 245.5L202.4 245.8L202.9 246.1L203.4 246.3L204 246.6L204.5 246.8L205.1 247L205.6 247.3L206.2 247.5L206.7 247.8L207.3 248L207.8 248.2L208.3 248.5L208.9 248.7L209.4 248.9L210 249.2L210.5 249.4L211.1 249.6L211.6 249.8L212.1 250.1L212.7 250.3L213.2 250.5L213.8 250.7L214.3 250.9L214.9 251.1L215.4 251.3L216 251.5L216.5 251.7L217 252L217.6 252.2L218.1 252.4L218.7 252.6L219.2 252.8L219.8 253L220.3 253.1L220.9 253.3L221.4 253.5L221.9 253.7L222.5 253.9L223 254.1L223.6 254.3L224.1 254.5L224.7 254.7L225.2 254.8L225.8 255L226.3 255.2L226.8 255.4L227.4 255.6L227.9 255.7L228.5 255.9L229 256.1L229.6 256.3L230.1 256.4L230.7 256.6L231.2 256.8L231.7 256.9L232.3 257.1L232.8 257.3L233.4 257.4L233.9 257.6L234.5 257.7L235 257.9L235.5 258.1L236.1 258.2L236.6 258.4L237.2 258.5L237.7 258.7L238.3 258.8L238.8 259L239.4 259.2L239.9 259.3L240.4 259.5L241 259.6L241.5 259.7L242.1 259.9L242.6 260L243.2 260.2L243.7 260.3L244.3 260.5L244.8 260.6L245.3 260.8L245.9 260.9L246.4 261L247 261.2L247.5 261.3L248.1 261.4L248.6 261.6L249.2 261.7L249.7 261.9L250.2 262L250.8 262.1L251.3 262.3L251.9 262.4L252.4 262.5L253 262.6L253.5 262.8L254 262.9L254.6 263L255.1 263.1L255.7 263.3L256.2 263.4L256.8 263.5L257.3 263.6L257.9 263.8L258.4 263.9L258.9 264L259.5 264.1L260 264.2L260.6 264.4L261.1 264.5L261.7 264.6L262.2 264.7L262.8 264.8L263.3 264.9L263.8 265.1L264.4 265.2L264.9 265.3L265.5 265.4L266 265.5L266.6 265.6L267.1 265.7L267.7 265.8L268.2 266L268.7 266.1L269.3 266.2L269.8 266.3L270.4 266.4L270.9 266.5L271.5 266.6L272 266.7L272.5 266.8L273.1 266.9L273.6 267L274.2 267.1L274.7 267.2L275.3 267.3L275.8 267.4L276.4 267.5L276.9 267.6L277.4 267.7L278 267.8L278.5 267.9L279.1 268L279.6 268.1L280.2 268.2L280.7 268.3L281.3 268.4L281.8 268.5L282.3 268.6L282.9 268.7L283.4 268.8L284 268.9L284.5 269L285.1 269.1L285.6 269.1L286.2 269.2L286.7 269.3L287.2 269.4L287.8 269.5L288.3 269.6L288.9 269.7L289.4 269.8L290 269.9L290.5 270L291.1 270L291.6 270.1L292.1 270.2L292.7 270.3L293.2 270.4L293.8 270.5L294.3 270.6L294.9 270.6L295.4 270.7L295.9 270.8L296.5 270.9L297 271L297.6 271L298.1 271.1L298.7 271.2L299.2 271.3L299.8 271.4L300.3 271.5L300.8 271.5L301.4 271.6L301.9 271.7L302.5 271.8L303 271.8L303.6 271.9L304.1 272L304.7 272.1L305.2 272.2L305.7 272.2L306.3 272.3L306.8 272.4L307.4 272.5L307.9 272.5L308.5 272.6L309 272.7L309.6 272.8L310.1 272.8L310.6 272.9L311.2 273L311.7 273L312.3 273.1L312.8 273.2L313.4 273.3L313.9 273.3L314.4 273.4L315 273.5L315.5 273.5L316.1 273.6L316.6 273.7L317.2 273.7L317.7 273.8L318.3 273.9L318.8 274L319.3 274L319.9 274.1L320.4 274.2L321 274.2L321.5 274.3L322.1 274.4L322.6 274.4L323.2 274.5L323.7 274.6L324.2 274.6L324.8 274.7L325.3 274.7L325.9 274.8L326.4 274.9L327 274.9L327.5 275L328.1 275.1L328.6 275.1L329.1 275.2L329.7 275.3L330.2 275.3L330.8 275.4L331.3 275.4L331.9 275.5L332.4 275.6L332.9 275.6L333.5 275.7L334 275.7L334.6 275.8L335.1 275.9L335.7 275.9L336.2 276L336.8 276L337.3 276.1L337.8 276.2L338.4 276.2L338.9 276.3L339.5 276.3L340 276.4L340.6 276.4L341.1 276.5L341.7 276.6L342.2 276.6L342.7 276.7L343.3 276.7L343.8 276.8L344.4 276.8L344.9 276.9L345.5 276.9L346 277L346.6 277.1L347.1 277.1L347.6 277.2L348.2 277.2L348.7 277.3L349.3 277.3L349.8 277.4L350.4 277.4L350.9 277.5L351.4 277.5L352 277.6L352.5 277.6L353.1 277.7L353.6 277.8L354.2 277.8L354.7 277.9L355.3 277.9L355.8 278L356.3 278L356.9 278.1L357.4 278.1L358 278.2L358.5 278.2L359.1 278.3L359.6 278.3L360.2 278.4L360.7 278.4L361.2 278.5L361.8 278.5L362.3 278.6L362.9 278.6L363.4 278.7L364 278.7L364.5 278.7L365.1 278.8L365.6 278.8L366.1 278.9L366.7 278.9L367.2 279L367.8 279L368.3 279.1L368.9 279.1L369.4 279.2L370 279.2L370.5 279.3L371 279.3L371.6 279.4L372.1 279.4L372.7 279.4L373.2 279.5L373.8 279.5L374.3 279.6L374.8 279.6L375.4 279.7L375.9 279.7L376.5 279.8L377 279.8L377.6 279.8L378.1 279.9L378.7 279.9L379.2 280L379.7 280L380.3 280.1L380.8 280.1L381.4 280.2L381.9 280.2L382.5 280.2L383 280.3L383.6 280.3L384.1 280.4L384.6 280.4L385.2 280.4L385.7 280.5L386.3 280.5L386.8 280.6L387.4 280.6L387.9 280.7L388.5 280.7L389 280.7L389.5 280.8L390.1 280.8L390.6 280.9L391.2 280.9L391.7 280.9L392.3 281L392.8 281L393.3 281.1L393.9 281.1L394.4 281.1L395 281.2L395.5 281.2L396.1 281.3L396.6 281.3L397.2 281.3L397.7 281.4L398.2 281.4L398.8 281.4L399.3 281.5L399.9 281.5L400.4 281.6L401 281.6L401.5 281.6L402.1 281.7L402.6 281.7L403.1 281.7L403.7 281.8L404.2 281.8L404.8 281.9L405.3 281.9L405.9 281.9L406.4 282L407 282L407.5 282L408 282.1L408.6 282.1L409.1 282.2L409.7 282.2L410.2 282.2L410.8 282.3L411.3 282.3L411.8 282.3L412.4 282.4L412.9 282.4L413.5 282.4L414 282.5L414.6 282.5L415.1 282.5L415.7 282.6L416.2 282.6L416.7 282.6L417.3 282.7L417.8 282.7L418.4 282.7L418.9 282.8L419.5 282.8L420 282.8L420.6 282.9L421.1 282.9L421.6 282.9L422.2 283L422.7 283L423.3 283L423.8 283.1L424.4 283.1L424.9 283.1L425.5 283.2L426 283.2L426.5 283.2L427.1 283.3L427.6 283.3L428.2 283.3L428.7 283.4L429.3 283.4L429.8 283.4L430.4 283.5L430.9 283.5L431.4 283.5L432 283.6L432.5 283.6L433.1 283.6L433.6 283.7L434.2 283.7L434.7 283.7L435.2 283.7L435.8 283.8L436.3 283.8L436.9 283.8L437.4 283.9L438 283.9L438.5 283.9L439.1 284L439.6 284L440.1 284L440.7 284.1L441.2 284.1L441.8 284.1L442.3 284.1L442.9 284.2L443.4 284.2L444 284.2L444.5 284.3L445 284.3L445.6 284.3L446.1 284.3L446.7 284.4L447.2 284.4L447.8 284.4L448.3 284.5L448.9 284.5L449.4 284.5L449.9 284.5L450.5 284.6L451 284.6L451.6 284.6L452.1 284.7L452.7 284.7L453.2 284.7L453.7 284.7L454.3 284.8L454.8 284.8L455.4 284.8L455.9 284.9L456.5 284.9L457 284.9L457.6 284.9L458.1 285L458.6 285L459.2 285L459.7 285L460.3 285.1L460.8 285.1L461.4 285.1L461.9 285.2L462.5 285.2L463 285.2L463.5 285.2L464.1 285.3L464.6 285.3L465.2 285.3L465.7 285.3L466.3 285.4L466.8 285.4L467.4 285.4L467.9 285.4L468.4 285.5L469 285.5L469.5 285.5L470.1 285.5L470.6 285.6L471.2 285.6L471.7 285.6L472.2 285.7L472.8 285.7L473.3 285.7L473.9 285.7L474.4 285.8L475 285.8L475.5 285.8L476.1 285.8L476.6 285.9L477.1 285.9L477.7 285.9L478.2 285.9L478.8 285.9L479.3 286L479.9 286L480.4 286L481 286L481.5 286.1L482 286.1L482.6 286.1L483.1 286.1L483.7 286.2L484.2 286.2L484.8 286.2L485.3 286.2L485.9 286.3L486.4 286.3L486.9 286.3L487.5 286.3L488 286.4L488.6 286.4L489.1 286.4L489.7 286.4L490.2 286.4L490.7 286.5L491.3 286.5L491.8 286.5L492.4 286.5L492.9 286.6L493.5 286.6L494 286.6L494.6 286.6L495.1 286.7L495.6 286.7L496.2 286.7L496.7 286.7L497.3 286.7L497.8 286.8L498.4 286.8L498.9 286.8L499.5 286.8L500 286.9"/>
<circle class="point-key" data-id="one" cx="138.4" cy="184" r="4.6"/>
<circle class="point" data-id="sq" cx="198.6" cy="274" r="4.6"/>
<circle class="point" data-id="rec" cx="198.6" cy="244" r="4.6"/>
<text class="label label-sm label-work" x="147.4" y="94" text-anchor="start">y = 1/x²</text>
<text class="label label-sm" x="147.4" y="124" text-anchor="start">y = 1/x (dashed)</text>
<text class="label label-sm label-work" x="289" y="160" text-anchor="start">area under 1/x² from 1 to ∞ is 1</text>
<text class="label label-sm" x="289" y="190" text-anchor="start">area under 1/x grows without limit</text>
</g>
</svg>
<figcaption><strong>Improper integral: let the upper limit grow.</strong> ∫₁ᵗ x⁻² dx = 1 − 1/t → 1 as t → ∞, so ∫₁^∞ x⁻² dx = 1 (the tail beyond x = 6 adds only 1/6 more). But ∫₁ᵗ (1/x) dx = ln t → ∞: the area under 1/x is unbounded, so that improper integral does not exist.</figcaption>
</figure>

### Step 7 — Area under a curve, and the sign trap

$$\text{Area}=\int_a^b y\,dx$$
This works directly when the curve stays on **one side** of the $x$-axis throughout $[a,b]$. **If the curve crosses the $x$-axis inside the interval**, a single integral straight across will let positive and negative regions **cancel**, silently reporting too small a value for the true area — in the worst case, exactly $0$. The fix: find where the curve crosses zero, **split the integral there**, and take the **absolute value** of each piece before adding.

<figure class="graph" id="fig-in-signed">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="The graph of y equals x squared minus 4x between x equals 0 and x equals 5. It dips below the x-axis from 0 to 4, shaded orange, and rises above it from 4 to 5, shaded blue. A single integral from 0 to 5 would let the two regions cancel.">
<g class="panel" data-frame="-1 6 -6 8 60 40 440 320">
<polygon class="shade-2" points="122.9,222.9 126.8,222.9 130.7,222.9 134.6,222.9 138.6,222.9 142.5,222.9 146.4,222.9 150.4,222.9 154.3,222.9 158.2,222.9 162.1,222.9 166.1,222.9 170,222.9 173.9,222.9 177.9,222.9 181.8,222.9 185.7,222.9 189.6,222.9 193.6,222.9 197.5,222.9 201.4,222.9 205.4,222.9 209.3,222.9 213.2,222.9 217.1,222.9 221.1,222.9 225,222.9 228.9,222.9 232.9,222.9 236.8,222.9 240.7,222.9 244.6,222.9 248.6,222.9 252.5,222.9 256.4,222.9 260.4,222.9 264.3,222.9 268.2,222.9 272.1,222.9 276.1,222.9 280,222.9 283.9,222.9 287.9,222.9 291.8,222.9 295.7,222.9 299.6,222.9 303.6,222.9 307.5,222.9 311.4,222.9 315.4,222.9 319.3,222.9 323.2,222.9 327.1,222.9 331.1,222.9 335,222.9 338.9,222.9 342.9,222.9 346.8,222.9 350.7,222.9 354.6,222.9 358.6,222.9 362.5,222.9 366.4,222.9 370.4,222.9 374.3,222.9 374.3,222.9 370.4,228.5 366.4,233.9 362.5,239.2 358.6,244.3 354.6,249.2 350.7,253.9 346.8,258.5 342.9,262.9 338.9,267.1 335,271.1 331.1,274.9 327.1,278.6 323.2,282.1 319.3,285.4 315.4,288.5 311.4,291.4 307.5,294.2 303.6,296.8 299.6,299.2 295.7,301.4 291.8,303.5 287.9,305.4 283.9,307.1 280,308.6 276.1,309.9 272.1,311.1 268.2,312.1 264.3,312.9 260.4,313.5 256.4,313.9 252.5,314.2 248.6,314.3 244.6,314.2 240.7,313.9 236.8,313.5 232.9,312.9 228.9,312.1 225,311.1 221.1,309.9 217.1,308.6 213.2,307.1 209.3,305.4 205.4,303.5 201.4,301.4 197.5,299.2 193.6,296.8 189.6,294.2 185.7,291.4 181.8,288.5 177.9,285.4 173.9,282.1 170,278.6 166.1,274.9 162.1,271.1 158.2,267.1 154.3,262.9 150.4,258.5 146.4,253.9 142.5,249.2 138.6,244.3 134.6,239.2 130.7,233.9 126.8,228.5 122.9,222.9"/>
<polygon class="shade" points="374.3,222.9 375.3,221.3 376.4,219.8 377.4,218.2 378.5,216.7 379.5,215.1 380.6,213.5 381.6,211.9 382.7,210.3 383.7,208.6 384.8,207.0 385.8,205.3 386.9,203.7 387.9,202.0 389.0,200.3 390.0,198.6 391.0,196.9 392.1,195.1 393.1,193.4 394.2,191.6 395.2,189.8 396.3,188.1 397.3,186.3 398.4,184.5 399.4,182.6 400.5,180.8 401.5,178.9 402.6,177.1 403.6,175.2 404.7,173.3 405.7,171.4 406.8,169.5 407.8,167.6 408.9,165.7 409.9,163.7 411.0,161.7 412.0,159.8 413.0,157.8 414.1,155.8 415.1,153.8 416.2,151.7 417.2,149.7 418.3,147.7 419.3,145.6 420.4,143.5 421.4,141.4 422.5,139.3 423.5,137.2 424.6,135.1 425.6,132.9 426.7,130.8 427.7,128.6 428.8,126.5 429.8,124.3 430.9,122.1 431.9,119.8 433.0,117.6 434.0,115.4 435.0,113.1 436.1,110.9 437.1,108.6 437.1,222.9"/>
<path class="axis" d="M60 222.9H500"/>
<path class="axis" d="M122.9 360V40"/>
<path class="axis-head" d="M507 222.9L497 218.4L497 227.4Z"/>
<path class="axis-head" d="M122.9 33L118.4 43L127.4 43Z"/>
<text class="label label-sm" x="504" y="242.9" text-anchor="end">x</text>
<text class="label label-sm" x="132.9" y="44">y</text>
<path class="tick" d="M248.6 219.4V226.4"/>
<text class="tick-num" x="248.6" y="240.9" text-anchor="middle">2</text>
<path class="tick" d="M374.3 219.4V226.4"/>
<text class="tick-num" x="374.3" y="240.9" text-anchor="middle">4</text>
<path class="tick" d="M437.1 219.4V226.4"/>
<text class="tick-num" x="437.1" y="240.9" text-anchor="middle">5</text>
<path class="tick" d="M119.4 314.3H126.4"/>
<text class="tick-num" x="111.9" y="318.3" text-anchor="end">−4</text>
<text class="tick-num" x="114.9" y="239.9" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-4,0" d="M78.9 147.7Q267.4 517.9 456 65.4"/>
<circle class="point-key" data-id="root" cx="374.3" cy="222.9" r="4.6"/>
<circle class="point" data-id="min" cx="248.6" cy="314.3" r="4.6"/>
<circle class="point" data-id="end" cx="437.1" cy="108.6" r="4.6"/>
<text class="label label-sm" x="248.6" y="332.3" text-anchor="middle">min (2, −4)</text>
<text class="label label-sm label-work" x="248.6" y="242.6" text-anchor="middle">below: ∫ is negative</text>
<text class="label label-sm" x="417.7" y="165.7" text-anchor="start">above</text>
<text class="label label-sm" x="429.1" y="102.6" text-anchor="end">(5, 5)</text>
</g>
</svg>
<figcaption><strong>Split at the x-intercepts.</strong> ∫₀⁴ (x² − 4x) dx = −32/3 (below the axis) and ∫₄⁵ (x² − 4x) dx = 7/3 (above). The integral over [0, 5] is −25/3, but the <em>area</em> is 32/3 + 7/3 = 13.</figcaption>
</figure>

### Step 8 — Area between a curve and a line, or between two curves

$$\text{Area}=\int_a^b(\text{upper}-\text{lower})\,dx$$
where $a,b$ are the $x$-coordinates where the two graphs intersect (found by setting the two expressions equal — a [Quadratics](01-Quadratics.md)-style equation to solve). Always subtract the lower expression from the upper one — get this the wrong way round and you'll get a negative "area," a sure sign to swap the order.

<figure class="graph" id="fig-in-line-curve">
<svg viewBox="0 0 560 420" width="100%" role="img" aria-label="The parabola y equals x squared and the line y equals x plus 2 meet at A(minus 1, 1) and B(2, 4). The region between them, with the line above the curve, is shaded.">
<g class="panel" data-frame="-2 3 -1 6 60 40 440 330">
<polygon class="shade" points="148,275.7 152.1,273.5 156.2,271.3 160.4,269.1 164.5,266.9 168.6,264.7 172.8,262.5 176.9,260.2 181,258 185.1,255.8 189.2,253.6 193.4,251.4 197.5,249.2 201.6,247 205.8,244.8 209.9,242.6 214,240.4 218.1,238.1 222.2,235.9 226.4,233.7 230.5,231.5 234.6,229.3 238.8,227.1 242.9,224.9 247,222.7 251.1,220.5 255.2,218.3 259.4,216 263.5,213.8 267.6,211.6 271.8,209.4 275.9,207.2 280,205 284.1,202.8 288.2,200.6 292.4,198.4 296.5,196.2 300.6,194 304.8,191.7 308.9,189.5 313,187.3 317.1,185.1 321.2,182.9 325.4,180.7 329.5,178.5 333.6,176.3 337.8,174.1 341.9,171.9 346,169.6 350.1,167.4 354.2,165.2 358.4,163 362.5,160.8 366.6,158.6 370.8,156.4 374.9,154.2 379,152 383.1,149.8 387.2,147.5 391.4,145.3 395.5,143.1 399.6,140.9 403.8,138.7 407.9,136.5 412,134.3 412,134.3 407.9,143 403.8,151.5 399.6,159.9 395.5,168 391.4,175.9 387.2,183.6 383.1,191.1 379,198.4 374.9,205.4 370.8,212.3 366.6,219 362.5,225.4 358.4,231.7 354.2,237.7 350.1,243.6 346,249.2 341.9,254.6 337.8,259.8 333.6,264.8 329.5,269.6 325.4,274.2 321.2,278.6 317.1,282.8 313,286.8 308.9,290.5 304.8,294.1 300.6,297.4 296.5,300.6 292.4,303.5 288.2,306.2 284.1,308.8 280,311.1 275.9,313.2 271.8,315.1 267.6,316.8 263.5,318.3 259.4,319.5 255.2,320.6 251.1,321.5 247,322.1 242.9,322.6 238.8,322.8 234.6,322.8 230.5,322.7 226.4,322.3 222.2,321.7 218.1,320.9 214,319.9 209.9,318.7 205.8,317.3 201.6,315.7 197.5,313.8 193.4,311.8 189.2,309.6 185.1,307.1 181,304.4 176.9,301.6 172.8,298.5 168.6,295.2 164.5,291.7 160.4,288 156.2,284.1 152.1,280 148,275.7"/>
<path class="axis" d="M60 322.9H500"/>
<path class="axis" d="M236 370V40"/>
<path class="axis-head" d="M507 322.9L497 318.4L497 327.4Z"/>
<path class="axis-head" d="M236 33L231.5 43L240.5 43Z"/>
<text class="label label-sm" x="504" y="342.9" text-anchor="end">x</text>
<text class="label label-sm" x="246" y="44">y</text>
<path class="tick" d="M148 319.4V326.4"/>
<text class="tick-num" x="148" y="340.9" text-anchor="middle">−1</text>
<path class="tick" d="M324 319.4V326.4"/>
<text class="tick-num" x="324" y="340.9" text-anchor="middle">1</text>
<path class="tick" d="M412 319.4V326.4"/>
<text class="tick-num" x="412" y="340.9" text-anchor="middle">2</text>
<path class="tick" d="M232.5 275.7H239.5"/>
<text class="tick-num" x="225" y="279.7" text-anchor="end">1</text>
<path class="tick" d="M232.5 134.3H239.5"/>
<text class="tick-num" x="225" y="138.3" text-anchor="end">4</text>
<text class="tick-num" x="228" y="339.9" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M60 134.3Q253.6 549.1 447.2 51.3"/>
<path class="curve-2" data-fn="line:1,2" d="M60 322.9L61.8 321.9L63.7 320.9L65.5 319.9L67.3 318.9L69.2 317.9L71 317L72.8 316L74.7 315L76.5 314L78.3 313L80.2 312.1L82 311.1L83.8 310.1L85.7 309.1L87.5 308.1L89.3 307.1L91.2 306.2L93 305.2L94.8 304.2L96.7 303.2L98.5 302.2L100.3 301.2L102.2 300.3L104 299.3L105.8 298.3L107.7 297.3L109.5 296.3L111.3 295.4L113.2 294.4L115 293.4L116.8 292.4L118.7 291.4L120.5 290.4L122.3 289.5L124.2 288.5L126 287.5L127.8 286.5L129.7 285.5L131.5 284.6L133.3 283.6L135.2 282.6L137 281.6L138.8 280.6L140.7 279.6L142.5 278.7L144.3 277.7L146.2 276.7L148 275.7L149.8 274.7L151.7 273.8L153.5 272.8L155.3 271.8L157.2 270.8L159 269.8L160.8 268.8L162.7 267.9L164.5 266.9L166.3 265.9L168.2 264.9L170 263.9L171.8 262.9L173.7 262L175.5 261L177.3 260L179.2 259L181 258L182.8 257.1L184.7 256.1L186.5 255.1L188.3 254.1L190.2 253.1L192 252.1L193.8 251.2L195.7 250.2L197.5 249.2L199.3 248.2L201.2 247.2L203 246.2L204.8 245.3L206.7 244.3L208.5 243.3L210.3 242.3L212.2 241.3L214 240.4L215.8 239.4L217.7 238.4L219.5 237.4L221.3 236.4L223.2 235.4L225 234.5L226.8 233.5L228.7 232.5L230.5 231.5L232.3 230.5L234.2 229.6L236 228.6L237.8 227.6L239.7 226.6L241.5 225.6L243.3 224.6L245.2 223.7L247 222.7L248.8 221.7L250.7 220.7L252.5 219.7L254.3 218.8L256.2 217.8L258 216.8L259.8 215.8L261.7 214.8L263.5 213.8L265.3 212.9L267.2 211.9L269 210.9L270.8 209.9L272.7 208.9L274.5 207.9L276.3 207L278.2 206L280 205L281.8 204L283.7 203L285.5 202.1L287.3 201.1L289.2 200.1L291 199.1L292.8 198.1L294.7 197.1L296.5 196.2L298.3 195.2L300.2 194.2L302 193.2L303.8 192.2L305.7 191.2L307.5 190.3L309.3 189.3L311.2 188.3L313 187.3L314.8 186.3L316.7 185.4L318.5 184.4L320.3 183.4L322.2 182.4L324 181.4L325.8 180.4L327.7 179.5L329.5 178.5L331.3 177.5L333.2 176.5L335 175.5L336.8 174.6L338.7 173.6L340.5 172.6L342.3 171.6L344.2 170.6L346 169.6L347.8 168.7L349.7 167.7L351.5 166.7L353.3 165.7L355.2 164.7L357 163.8L358.8 162.8L360.7 161.8L362.5 160.8L364.3 159.8L366.2 158.8L368 157.9L369.8 156.9L371.7 155.9L373.5 154.9L375.3 153.9L377.2 152.9L379 152L380.8 151L382.7 150L384.5 149L386.3 148L388.2 147.1L390 146.1L391.8 145.1L393.7 144.1L395.5 143.1L397.3 142.1L399.2 141.2L401 140.2L402.8 139.2L404.7 138.2L406.5 137.2L408.3 136.2L410.2 135.3L412 134.3L413.8 133.3L415.7 132.3L417.5 131.3L419.3 130.4L421.2 129.4L423 128.4L424.8 127.4L426.7 126.4L428.5 125.4L430.3 124.5L432.2 123.5L434 122.5L435.8 121.5L437.7 120.5L439.5 119.6L441.3 118.6L443.2 117.6L445 116.6L446.8 115.6L448.7 114.6L450.5 113.7L452.3 112.7L454.2 111.7L456 110.7L457.8 109.7L459.7 108.7L461.5 107.8L463.3 106.8L465.2 105.8L467 104.8L468.8 103.8L470.7 102.9L472.5 101.9L474.3 100.9L476.2 99.9L478 98.9L479.8 97.9L481.7 97L483.5 96L485.3 95L487.2 94L489 93L490.8 92.1L492.7 91.1L494.5 90.1L496.3 89.1L498.2 88.1L500 87.1"/>
<circle class="point-key" data-id="A" cx="148" cy="275.7" r="4.6"/>
<circle class="point-key" data-id="B" cx="412" cy="134.3" r="4.6"/>
<text class="label label-sm" x="140" y="279.7" text-anchor="end">A(−1, 1)</text>
<text class="label label-sm" x="420" y="152.3" text-anchor="start">B(2, 4)</text>
<text class="label label-sm label-work" x="280" y="200.3" text-anchor="middle">upper − lower</text>
<text class="label label-sm" x="466" y="197.3" text-anchor="start">y = x + 2</text>
<text class="label label-sm" x="68.8" y="124.9" text-anchor="start">y = x²</text>
</g>
</svg>
<figcaption><strong>Area between two graphs = ∫ (upper − lower) dx between their intersections.</strong> x² = x + 2 gives x = −1 or 2. Area = ∫₋₁² (x + 2 − x²) dx = [x²/2 + 2x − x³/3]₋₁² = 10/3 − (−7/6) = 9/2.</figcaption>
</figure>

<figure class="graph" id="fig-in-cross">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="The graphs of y equals x cubed and y equals x cross at (minus 1, minus 1), the origin and (1, 1). For x between minus 1 and 0 the cubic is above the line; for x between 0 and 1 the line is above the cubic. The two enclosed regions are shaded in two colours.">
<g class="panel" data-frame="-1.6 1.6 -1.6 1.6 60 40 360 360">
<polygon class="shade" points="127.5,332.5 129.3,327.3 131,322.3 132.8,317.4 134.5,312.7 136.3,308.1 138,303.7 139.8,299.5 141.6,295.4 143.3,291.4 145.1,287.6 146.8,283.9 148.6,280.3 150.4,276.9 152.1,273.6 153.9,270.5 155.6,267.5 157.4,264.6 159.1,261.8 160.9,259.1 162.7,256.6 164.4,254.1 166.2,251.8 167.9,249.6 169.7,247.5 171.4,245.5 173.2,243.5 175,241.7 176.7,240 178.5,238.4 180.2,236.9 182,235.4 183.8,234.1 185.5,232.8 187.3,231.6 189,230.5 190.8,229.4 192.5,228.4 194.3,227.5 196.1,226.7 197.8,225.9 199.6,225.2 201.3,224.6 203.1,224 204.8,223.4 206.6,222.9 208.4,222.5 210.1,222.1 211.9,221.8 213.6,221.4 215.4,221.2 217.1,220.9 218.9,220.7 220.7,220.6 222.4,220.4 224.2,220.3 225.9,220.2 227.7,220.1 229.5,220.1 231.2,220.1 233,220 234.7,220 236.5,220 238.2,220 240,220 240,220 238.2,221.8 236.5,223.5 234.7,225.3 233,227 231.2,228.8 229.5,230.5 227.7,232.3 225.9,234.1 224.2,235.8 222.4,237.6 220.7,239.3 218.9,241.1 217.1,242.9 215.4,244.6 213.6,246.4 211.9,248.1 210.1,249.9 208.4,251.6 206.6,253.4 204.8,255.2 203.1,256.9 201.3,258.7 199.6,260.4 197.8,262.2 196.1,263.9 194.3,265.7 192.5,267.5 190.8,269.2 189,271 187.3,272.7 185.5,274.5 183.8,276.2 182,278 180.2,279.8 178.5,281.5 176.7,283.3 175,285 173.2,286.8 171.4,288.6 169.7,290.3 167.9,292.1 166.2,293.8 164.4,295.6 162.7,297.3 160.9,299.1 159.1,300.9 157.4,302.6 155.6,304.4 153.9,306.1 152.1,307.9 150.4,309.6 148.6,311.4 146.8,313.2 145.1,314.9 143.3,316.7 141.6,318.4 139.8,320.2 138,322 136.3,323.7 134.5,325.5 132.8,327.2 131,329 129.3,330.7 127.5,332.5"/>
<polygon class="shade-2" points="240,220 241.8,218.2 243.5,216.5 245.3,214.7 247,213 248.8,211.2 250.5,209.5 252.3,207.7 254.1,205.9 255.8,204.2 257.6,202.4 259.3,200.7 261.1,198.9 262.9,197.1 264.6,195.4 266.4,193.6 268.1,191.9 269.9,190.1 271.6,188.4 273.4,186.6 275.2,184.8 276.9,183.1 278.7,181.3 280.4,179.6 282.2,177.8 283.9,176.1 285.7,174.3 287.5,172.5 289.2,170.8 291,169 292.7,167.3 294.5,165.5 296.2,163.8 298,162 299.8,160.2 301.5,158.5 303.3,156.7 305,155 306.8,153.2 308.6,151.4 310.3,149.7 312.1,147.9 313.8,146.2 315.6,144.4 317.3,142.7 319.1,140.9 320.9,139.1 322.6,137.4 324.4,135.6 326.1,133.9 327.9,132.1 329.6,130.4 331.4,128.6 333.2,126.8 334.9,125.1 336.7,123.3 338.4,121.6 340.2,119.8 342,118 343.7,116.3 345.5,114.5 347.2,112.8 349,111 350.7,109.3 352.5,107.5 352.5,107.5 350.7,112.7 349,117.7 347.2,122.6 345.5,127.3 343.7,131.9 342,136.3 340.2,140.5 338.4,144.6 336.7,148.6 334.9,152.4 333.2,156.1 331.4,159.7 329.6,163.1 327.9,166.4 326.1,169.5 324.4,172.5 322.6,175.4 320.9,178.2 319.1,180.9 317.3,183.4 315.6,185.9 313.8,188.2 312.1,190.4 310.3,192.5 308.6,194.5 306.8,196.5 305,198.3 303.3,200 301.5,201.6 299.8,203.1 298,204.6 296.2,205.9 294.5,207.2 292.7,208.4 291,209.5 289.2,210.6 287.5,211.6 285.7,212.5 283.9,213.3 282.2,214.1 280.4,214.8 278.7,215.4 276.9,216 275.2,216.6 273.4,217.1 271.6,217.5 269.9,217.9 268.1,218.2 266.4,218.6 264.6,218.8 262.9,219.1 261.1,219.3 259.3,219.4 257.6,219.6 255.8,219.7 254.1,219.8 252.3,219.9 250.5,219.9 248.8,219.9 247,220 245.3,220 243.5,220 241.8,220 240,220"/>
<path class="axis" d="M60 220H420"/>
<path class="axis" d="M240 400V40"/>
<path class="axis-head" d="M427 220L417 215.5L417 224.5Z"/>
<path class="axis-head" d="M240 33L235.5 43L244.5 43Z"/>
<text class="label label-sm" x="424" y="240" text-anchor="end">x</text>
<text class="label label-sm" x="250" y="44">y</text>
<path class="tick" d="M127.5 216.5V223.5"/>
<text class="tick-num" x="127.5" y="238" text-anchor="middle">−1</text>
<path class="tick" d="M352.5 216.5V223.5"/>
<text class="tick-num" x="352.5" y="238" text-anchor="middle">1</text>
<path class="tick" d="M236.5 332.5H243.5"/>
<text class="tick-num" x="229" y="336.5" text-anchor="end">−1</text>
<path class="tick" d="M236.5 107.5H243.5"/>
<text class="tick-num" x="229" y="111.5" text-anchor="end">1</text>
<text class="tick-num" x="232" y="237" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0,0" d="M108.4 400L109.5 395.6L110.6 391.1L111.8 386.7L112.9 382.3L114 378.1L115.1 373.9L116.3 369.7L117.4 365.7L118.5 361.7L119.6 357.8L120.8 354L121.9 350.2L123 346.5L124.1 342.9L125.3 339.4L126.4 335.9L127.5 332.5L128.6 329.2L129.8 325.9L130.9 322.7L132 319.5L133.1 316.5L134.2 313.4L135.4 310.5L136.5 307.6L137.6 304.8L138.8 302L139.9 299.3L141 296.7L142.1 294.1L143.2 291.6L144.4 289.1L145.5 286.7L146.6 284.3L147.8 282L148.9 279.8L150 277.6L151.1 275.5L152.2 273.4L153.4 271.4L154.5 269.4L155.6 267.5L156.8 265.6L157.9 263.8L159 262L160.1 260.3L161.2 258.6L162.4 257L163.5 255.4L164.6 253.8L165.8 252.3L166.9 250.9L168 249.5L169.1 248.1L170.2 246.8L171.4 245.5L172.5 244.3L173.6 243.1L174.8 242L175.9 240.8L177 239.8L178.1 238.7L179.2 237.7L180.4 236.7L181.5 235.8L182.6 234.9L183.8 234.1L184.9 233.2L186 232.4L187.1 231.7L188.2 231L189.4 230.3L190.5 229.6L191.6 228.9L192.8 228.3L193.9 227.8L195 227.2L196.1 226.7L197.2 226.2L198.4 225.7L199.5 225.2L200.6 224.8L201.8 224.4L202.9 224L204 223.7L205.1 223.4L206.3 223L207.4 222.7L208.5 222.5L209.6 222.2L210.8 222L211.9 221.8L213 221.6L214.1 221.4L215.2 221.2L216.4 221L217.5 220.9L218.6 220.8L219.8 220.7L220.9 220.6L222 220.5L223.1 220.4L224.2 220.3L225.4 220.2L226.5 220.2L227.6 220.1L228.8 220.1L229.9 220.1L231 220.1L232.1 220L233.2 220L234.4 220L235.5 220L236.6 220L237.8 220L238.9 220L240 220L241.1 220L242.2 220L243.4 220L244.5 220L245.6 220L246.8 220L247.9 220L249 219.9L250.1 219.9L251.2 219.9L252.4 219.9L253.5 219.8L254.6 219.8L255.7 219.7L256.9 219.6L258 219.5L259.1 219.4L260.2 219.3L261.4 219.2L262.5 219.1L263.6 219L264.8 218.8L265.9 218.6L267 218.4L268.1 218.2L269.2 218L270.4 217.8L271.5 217.5L272.6 217.3L273.8 217L274.9 216.6L276 216.3L277.1 216L278.2 215.6L279.4 215.2L280.5 214.8L281.6 214.3L282.8 213.8L283.9 213.3L285 212.8L286.1 212.2L287.2 211.7L288.4 211.1L289.5 210.4L290.6 209.7L291.8 209L292.9 208.3L294 207.6L295.1 206.8L296.2 205.9L297.4 205.1L298.5 204.2L299.6 203.3L300.7 202.3L301.9 201.3L303 200.2L304.1 199.2L305.2 198L306.4 196.9L307.5 195.7L308.6 194.5L309.8 193.2L310.9 191.9L312 190.5L313.1 189.1L314.2 187.7L315.4 186.2L316.5 184.6L317.6 183L318.7 181.4L319.9 179.7L321 178L322.1 176.2L323.2 174.4L324.4 172.5L325.5 170.6L326.6 168.6L327.7 166.6L328.9 164.5L330 162.4L331.1 160.2L332.2 158L333.4 155.7L334.5 153.3L335.6 150.9L336.8 148.4L337.9 145.9L339 143.3L340.1 140.7L341.2 138L342.4 135.2L343.5 132.4L344.6 129.5L345.8 126.6L346.9 123.5L348 120.5L349.1 117.3L350.2 114.1L351.4 110.8L352.5 107.5L353.6 104.1L354.8 100.6L355.9 97.1L357 93.5L358.1 89.8L359.2 86L360.4 82.2L361.5 78.3L362.6 74.3L363.8 70.3L364.9 66.1L366 61.9L367.1 57.7L368.2 53.3L369.4 48.9L370.5 44.4L371.6 40"/>
<path class="curve-2" data-fn="line:1,0" d="M60 400L61.5 398.5L63 397L64.5 395.5L66 394L67.5 392.5L69 391L70.5 389.5L72 388L73.5 386.5L75 385L76.5 383.5L78 382L79.5 380.5L81 379L82.5 377.5L84 376L85.5 374.5L87 373L88.5 371.5L90 370L91.5 368.5L93 367L94.5 365.5L96 364L97.5 362.5L99 361L100.5 359.5L102 358L103.5 356.5L105 355L106.5 353.5L108 352L109.5 350.5L111 349L112.5 347.5L114 346L115.5 344.5L117 343L118.5 341.5L120 340L121.5 338.5L123 337L124.5 335.5L126 334L127.5 332.5L129 331L130.5 329.5L132 328L133.5 326.5L135 325L136.5 323.5L138 322L139.5 320.5L141 319L142.5 317.5L144 316L145.5 314.5L147 313L148.5 311.5L150 310L151.5 308.5L153 307L154.5 305.5L156 304L157.5 302.5L159 301L160.5 299.5L162 298L163.5 296.5L165 295L166.5 293.5L168 292L169.5 290.5L171 289L172.5 287.5L174 286L175.5 284.5L177 283L178.5 281.5L180 280L181.5 278.5L183 277L184.5 275.5L186 274L187.5 272.5L189 271L190.5 269.5L192 268L193.5 266.5L195 265L196.5 263.5L198 262L199.5 260.5L201 259L202.5 257.5L204 256L205.5 254.5L207 253L208.5 251.5L210 250L211.5 248.5L213 247L214.5 245.5L216 244L217.5 242.5L219 241L220.5 239.5L222 238L223.5 236.5L225 235L226.5 233.5L228 232L229.5 230.5L231 229L232.5 227.5L234 226L235.5 224.5L237 223L238.5 221.5L240 220L241.5 218.5L243 217L244.5 215.5L246 214L247.5 212.5L249 211L250.5 209.5L252 208L253.5 206.5L255 205L256.5 203.5L258 202L259.5 200.5L261 199L262.5 197.5L264 196L265.5 194.5L267 193L268.5 191.5L270 190L271.5 188.5L273 187L274.5 185.5L276 184L277.5 182.5L279 181L280.5 179.5L282 178L283.5 176.5L285 175L286.5 173.5L288 172L289.5 170.5L291 169L292.5 167.5L294 166L295.5 164.5L297 163L298.5 161.5L300 160L301.5 158.5L303 157L304.5 155.5L306 154L307.5 152.5L309 151L310.5 149.5L312 148L313.5 146.5L315 145L316.5 143.5L318 142L319.5 140.5L321 139L322.5 137.5L324 136L325.5 134.5L327 133L328.5 131.5L330 130L331.5 128.5L333 127L334.5 125.5L336 124L337.5 122.5L339 121L340.5 119.5L342 118L343.5 116.5L345 115L346.5 113.5L348 112L349.5 110.5L351 109L352.5 107.5L354 106L355.5 104.5L357 103L358.5 101.5L360 100L361.5 98.5L363 97L364.5 95.5L366 94L367.5 92.5L369 91L370.5 89.5L372 88L373.5 86.5L375 85L376.5 83.5L378 82L379.5 80.5L381 79L382.5 77.5L384 76L385.5 74.5L387 73L388.5 71.5L390 70L391.5 68.5L393 67L394.5 65.5L396 64L397.5 62.5L399 61L400.5 59.5L402 58L403.5 56.5L405 55L406.5 53.5L408 52L409.5 50.5L411 49L412.5 47.5L414 46L415.5 44.5L417 43L418.5 41.5L420 40"/>
<circle class="point" data-id="P1" cx="127.5" cy="332.5" r="4.6"/>
<circle class="point-key" data-id="P2" cx="240" cy="220" r="4.6"/>
<circle class="point" data-id="P3" cx="352.5" cy="107.5" r="4.6"/>
<text class="label label-sm" x="178.1" y="231.2" text-anchor="middle">x³ on top</text>
<text class="label label-sm label-work" x="301.9" y="185.1" text-anchor="middle">x on top</text>
<text class="label label-sm" x="379" y="90.6" text-anchor="start">y = x</text>
<text class="label label-sm" x="356.5" y="355" text-anchor="start">y = x³</text>
</g>
</svg>
<figcaption><strong>When the graphs cross, the upper one swaps.</strong> Split at every intersection and subtract the right way round each time: ∫₋₁⁰ (x³ − x) dx + ∫₀¹ (x − x³) dx = 1/4 + 1/4 = 1/2. Using one integral of (x − x³) over [−1, 1] would give 0 and cancel.</figcaption>
</figure>

### Step 9 — Area bounded by lines parallel to the axes

Sometimes a region's boundary is given by lines like $x=k$ or $y=k$ rather than the axes themselves. Two common adjustments:
- If the region is bounded by a curve, the $x$-axis, and vertical lines $x=a,\,x=b$ (not necessarily where the curve meets the axis) — just use those as your limits directly in Step 7.
- If the natural boundary is horizontal (e.g. bounded by a curve, the $y$-axis, and a line $y=k$), it can be easier to **integrate with respect to $y$**: rearrange the curve's equation to $x=g(y)$, then use $\displaystyle\int_c^d x\,dy$ — see Example 15 for this worked in full.

### Step 10 — Volume of revolution about the $x$-axis

Rotating the region under $y=f(x)$ (between $x=a$ and $x=b$) fully around the $x$-axis sweeps out a solid whose volume is:
$$V=\pi\int_a^b y^2\,dx$$
**No sign-splitting needed here** — unlike area, $y^2$ is never negative, so a curve dipping below the axis causes no trouble at all.

<figure class="graph" id="fig-in-disk">
<svg viewBox="0 0 460 480" width="100%" role="img" aria-label="The shaded region under y equals x plus 1 from x equals 0 to 2, with its mirror image below the x-axis drawn dashed. Spinning the region about the x-axis sweeps out a solid; a thin vertical slice at x equals 1 becomes a disc of radius 2.">
<g class="panel" data-frame="-0.5 5.5 -3.5 3.5 50 30 360 420">
<polygon class="shade" points="80.0,240.0 200.0,240.0 200.0,60.0 80.0,180.0"/>
<path class="axis" d="M50 240H410"/>
<path class="axis" d="M80 450V30"/>
<path class="axis-head" d="M417 240L407 235.5L407 244.5Z"/>
<path class="axis-head" d="M80 23L75.5 33L84.5 33Z"/>
<text class="label label-sm" x="414" y="260" text-anchor="end">x</text>
<text class="label label-sm" x="90" y="34">y</text>
<path class="tick" d="M140 236.5V243.5"/>
<text class="tick-num" x="140" y="258" text-anchor="middle">1</text>
<path class="tick" d="M200 236.5V243.5"/>
<text class="tick-num" x="200" y="258" text-anchor="middle">2</text>
<text class="tick-num" x="72" y="257" text-anchor="end">0</text>
<path class="curve" data-fn="line:1,1" d="M80 180L80.5 179.5L81 179L81.5 178.5L82 178L82.5 177.5L83 177L83.5 176.5L84 176L84.5 175.5L85 175L85.5 174.5L86 174L86.5 173.5L87 173L87.5 172.5L88 172L88.5 171.5L89 171L89.5 170.5L90 170L90.5 169.5L91 169L91.5 168.5L92 168L92.5 167.5L93 167L93.5 166.5L94 166L94.5 165.5L95 165L95.5 164.5L96 164L96.5 163.5L97 163L97.5 162.5L98 162L98.5 161.5L99 161L99.5 160.5L100 160L100.5 159.5L101 159L101.5 158.5L102 158L102.5 157.5L103 157L103.5 156.5L104 156L104.5 155.5L105 155L105.5 154.5L106 154L106.5 153.5L107 153L107.5 152.5L108 152L108.5 151.5L109 151L109.5 150.5L110 150L110.5 149.5L111 149L111.5 148.5L112 148L112.5 147.5L113 147L113.5 146.5L114 146L114.5 145.5L115 145L115.5 144.5L116 144L116.5 143.5L117 143L117.5 142.5L118 142L118.5 141.5L119 141L119.5 140.5L120 140L120.5 139.5L121 139L121.5 138.5L122 138L122.5 137.5L123 137L123.5 136.5L124 136L124.5 135.5L125 135L125.5 134.5L126 134L126.5 133.5L127 133L127.5 132.5L128 132L128.5 131.5L129 131L129.5 130.5L130 130L130.5 129.5L131 129L131.5 128.5L132 128L132.5 127.5L133 127L133.5 126.5L134 126L134.5 125.5L135 125L135.5 124.5L136 124L136.5 123.5L137 123L137.5 122.5L138 122L138.5 121.5L139 121L139.5 120.5L140 120L140.5 119.5L141 119L141.5 118.5L142 118L142.5 117.5L143 117L143.5 116.5L144 116L144.5 115.5L145 115L145.5 114.5L146 114L146.5 113.5L147 113L147.5 112.5L148 112L148.5 111.5L149 111L149.5 110.5L150 110L150.5 109.5L151 109L151.5 108.5L152 108L152.5 107.5L153 107L153.5 106.5L154 106L154.5 105.5L155 105L155.5 104.5L156 104L156.5 103.5L157 103L157.5 102.5L158 102L158.5 101.5L159 101L159.5 100.5L160 100L160.5 99.5L161 99L161.5 98.5L162 98L162.5 97.5L163 97L163.5 96.5L164 96L164.5 95.5L165 95L165.5 94.5L166 94L166.5 93.5L167 93L167.5 92.5L168 92L168.5 91.5L169 91L169.5 90.5L170 90L170.5 89.5L171 89L171.5 88.5L172 88L172.5 87.5L173 87L173.5 86.5L174 86L174.5 85.5L175 85L175.5 84.5L176 84L176.5 83.5L177 83L177.5 82.5L178 82L178.5 81.5L179 81L179.5 80.5L180 80L180.5 79.5L181 79L181.5 78.5L182 78L182.5 77.5L183 77L183.5 76.5L184 76L184.5 75.5L185 75L185.5 74.5L186 74L186.5 73.5L187 73L187.5 72.5L188 72L188.5 71.5L189 71L189.5 70.5L190 70L190.5 69.5L191 69L191.5 68.5L192 68L192.5 67.5L193 67L193.5 66.5L194 66L194.5 65.5L195 65L195.5 64.5L196 64L196.5 63.5L197 63L197.5 62.5L198 62L198.5 61.5L199 61L199.5 60.5L200 60"/>
<path class="curve-3" data-fn="line:-1,-1" d="M80 300L80.5 300.5L81 301L81.5 301.5L82 302L82.5 302.5L83 303L83.5 303.5L84 304L84.5 304.5L85 305L85.5 305.5L86 306L86.5 306.5L87 307L87.5 307.5L88 308L88.5 308.5L89 309L89.5 309.5L90 310L90.5 310.5L91 311L91.5 311.5L92 312L92.5 312.5L93 313L93.5 313.5L94 314L94.5 314.5L95 315L95.5 315.5L96 316L96.5 316.5L97 317L97.5 317.5L98 318L98.5 318.5L99 319L99.5 319.5L100 320L100.5 320.5L101 321L101.5 321.5L102 322L102.5 322.5L103 323L103.5 323.5L104 324L104.5 324.5L105 325L105.5 325.5L106 326L106.5 326.5L107 327L107.5 327.5L108 328L108.5 328.5L109 329L109.5 329.5L110 330L110.5 330.5L111 331L111.5 331.5L112 332L112.5 332.5L113 333L113.5 333.5L114 334L114.5 334.5L115 335L115.5 335.5L116 336L116.5 336.5L117 337L117.5 337.5L118 338L118.5 338.5L119 339L119.5 339.5L120 340L120.5 340.5L121 341L121.5 341.5L122 342L122.5 342.5L123 343L123.5 343.5L124 344L124.5 344.5L125 345L125.5 345.5L126 346L126.5 346.5L127 347L127.5 347.5L128 348L128.5 348.5L129 349L129.5 349.5L130 350L130.5 350.5L131 351L131.5 351.5L132 352L132.5 352.5L133 353L133.5 353.5L134 354L134.5 354.5L135 355L135.5 355.5L136 356L136.5 356.5L137 357L137.5 357.5L138 358L138.5 358.5L139 359L139.5 359.5L140 360L140.5 360.5L141 361L141.5 361.5L142 362L142.5 362.5L143 363L143.5 363.5L144 364L144.5 364.5L145 365L145.5 365.5L146 366L146.5 366.5L147 367L147.5 367.5L148 368L148.5 368.5L149 369L149.5 369.5L150 370L150.5 370.5L151 371L151.5 371.5L152 372L152.5 372.5L153 373L153.5 373.5L154 374L154.5 374.5L155 375L155.5 375.5L156 376L156.5 376.5L157 377L157.5 377.5L158 378L158.5 378.5L159 379L159.5 379.5L160 380L160.5 380.5L161 381L161.5 381.5L162 382L162.5 382.5L163 383L163.5 383.5L164 384L164.5 384.5L165 385L165.5 385.5L166 386L166.5 386.5L167 387L167.5 387.5L168 388L168.5 388.5L169 389L169.5 389.5L170 390L170.5 390.5L171 391L171.5 391.5L172 392L172.5 392.5L173 393L173.5 393.5L174 394L174.5 394.5L175 395L175.5 395.5L176 396L176.5 396.5L177 397L177.5 397.5L178 398L178.5 398.5L179 399L179.5 399.5L180 400L180.5 400.5L181 401L181.5 401.5L182 402L182.5 402.5L183 403L183.5 403.5L184 404L184.5 404.5L185 405L185.5 405.5L186 406L186.5 406.5L187 407L187.5 407.5L188 408L188.5 408.5L189 409L189.5 409.5L190 410L190.5 410.5L191 411L191.5 411.5L192 412L192.5 412.5L193 413L193.5 413.5L194 414L194.5 414.5L195 415L195.5 415.5L196 416L196.5 416.5L197 417L197.5 417.5L198 418L198.5 418.5L199 419L199.5 419.5L200 420"/>
<path class="dim" d="M80 300L80 180"/>
<path class="dim" d="M200 420L200 60"/>
<path class="guide" d="M140 360L140 120"/>
<circle class="point" data-id="left" cx="80" cy="180" r="4.6"/>
<circle class="point" data-id="right" cx="200" cy="60" r="4.6"/>
<circle class="point-key" data-id="slice" cx="140" cy="120" r="4.6"/>
<text class="label label-sm label-work" x="148" y="112" text-anchor="start">radius y = x + 1</text>
<text class="label label-sm" x="208" y="64" text-anchor="start">(2, 3)</text>
<text class="label label-sm" x="72" y="176" text-anchor="end">(0, 1)</text>
<text class="label label-sm" x="260" y="226" text-anchor="start">disc: area π(x + 1)²</text>
</g>
</svg>
<figcaption><strong>Disc method.</strong> A slice at x is a circle of radius y, so its area is πy². V = π∫₀² (x + 1)² dx = π[(x + 1)³/3]₀² = π(27 − 1)/3 = 26π/3. No sign-splitting is needed because y² ≥ 0.</figcaption>
</figure>

### Step 11 — Volume of revolution about the $y$-axis

By the same logic, rotating the region between $x=g(y)$ and the $y$-axis (between $y=c$ and $y=d$) around the $y$-axis:
$$V=\pi\int_c^d x^2\,dy$$
This needs the curve's equation rearranged to make $x$ the subject first.

<figure class="graph" id="fig-in-yaxis">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="The region between the y-axis and the curve y equals x squared up to y equals 4 is shaded, with the left half of the curve dashed. A thin horizontal slice at height y equals 2 has length root 2 and becomes a disc about the y-axis.">
<g class="panel" data-frame="-3 3 -1 5 60 40 360 360">
<polygon class="shade" points="240.0,340.0 242.0,339.9 244.0,339.7 246.0,339.4 248.0,338.9 250.0,338.3 252.0,337.6 254.0,336.7 256.0,335.7 258.0,334.6 260.0,333.3 262.0,331.9 264.0,330.4 266.0,328.7 268.0,326.9 270.0,325.0 272.0,322.9 274.0,320.7 276.0,318.4 278.0,315.9 280.0,313.3 282.0,310.6 284.0,307.7 286.0,304.7 288.0,301.6 290.0,298.3 292.0,294.9 294.0,291.4 296.0,287.7 298.0,283.9 300.0,280.0 302.0,275.9 304.0,271.7 306.0,267.4 308.0,262.9 310.0,258.3 312.0,253.6 314.0,248.7 316.0,243.7 318.0,238.6 320.0,233.3 322.0,227.9 324.0,222.4 326.0,216.7 328.0,210.9 330.0,205.0 332.0,198.9 334.0,192.7 336.0,186.4 338.0,179.9 340.0,173.3 342.0,166.6 344.0,159.7 346.0,152.7 348.0,145.6 350.0,138.3 352.0,130.9 354.0,123.4 356.0,115.7 358.0,107.9 360.0,100.0 240.0,100.0"/>
<path class="axis" d="M60 340H420"/>
<path class="axis" d="M240 400V40"/>
<path class="axis-head" d="M427 340L417 335.5L417 344.5Z"/>
<path class="axis-head" d="M240 33L235.5 43L244.5 43Z"/>
<text class="label label-sm" x="424" y="360" text-anchor="end">x</text>
<text class="label label-sm" x="250" y="44">y</text>
<path class="tick" d="M120 336.5V343.5"/>
<text class="tick-num" x="120" y="358" text-anchor="middle">−2</text>
<path class="tick" d="M360 336.5V343.5"/>
<text class="tick-num" x="360" y="358" text-anchor="middle">2</text>
<path class="tick" d="M236.5 220H243.5"/>
<text class="tick-num" x="229" y="224" text-anchor="end">2</text>
<path class="tick" d="M236.5 100H243.5"/>
<text class="tick-num" x="229" y="104" text-anchor="end">4</text>
<text class="tick-num" x="232" y="357" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M240 340Q300 340 360 100"/>
<path class="curve-3" data-fn="poly:1,0,0" d="M120 100Q180 340 240 340"/>
<path class="guide" d="M120 100L360 100"/>
<path class="dim" d="M240 220L324.9 220"/>
<circle class="point-key" data-id="top" cx="360" cy="100" r="4.6"/>
<circle class="point" data-id="axis" cx="240" cy="100" r="4.6"/>
<circle class="point-key" data-id="slice" cx="324.9" cy="220" r="4.6"/>
<text class="label label-sm" x="368" y="94" text-anchor="start">(2, 4)</text>
<text class="label label-sm label-work" x="332.9" y="238" text-anchor="start">x² = y</text>
<text class="label label-sm" x="252" y="280" text-anchor="start">disc at height y</text>
</g>
</svg>
<figcaption><strong>About the y-axis, slice horizontally.</strong> From y = x²: x² = y, so V = π∫₀⁴ x² dy = π∫₀⁴ y dy = π[y²/2]₀⁴ = 8π. Express the curve as x in terms of y first, and use y-limits.</figcaption>
</figure>

### Step 12 — Volume of revolution for a region *not* bounded by the axis of rotation

If the region being spun is trapped **between two curves/lines** (neither of which is the axis itself), the solid has a "hole" down its middle. Find the volume by revolving the **outer** boundary and the **inner** boundary separately (both about the same axis, over the same limits), then subtract:
$$V=\pi\int_a^b(\text{outer})^2\,dx-\pi\int_a^b(\text{inner})^2\,dx=\pi\int_a^b\left[(\text{outer})^2-(\text{inner})^2\right]dx$$

**When the graphs cross, split the area.** The "upper minus lower" order flips wherever the graphs intersect, so find every intersection and integrate piece by piece. Example: $y=x^3$ and $y=x$ meet at $x=-1,0,1$. On $(-1,0)$ the cubic is above the line, on $(0,1)$ the line is above the cubic: area $=\displaystyle\int_{-1}^0(x^3-x)\,dx+\int_0^1(x-x^3)\,dx=\dfrac14+\dfrac14=\dfrac12$. A single integral over $[-1,1]$ would cancel to $0$.

**Unknown bounds and inverse area problems.** The area (or value of the integral) is given and a limit or a parameter is unknown: integrate first, then solve the resulting equation, and use the context to reject impossible roots. Examples: (i) $\displaystyle\int_0^k(2x+1)\,dx=12$ gives $k^2+k=12$, $(k-3)(k+4)=0$, and $k=3$ because the upper limit must be positive here. (ii) The region between $y=kx$ and $y=x^2$ for $k>0$ lies between $x=0$ and $x=k$: area $=\displaystyle\int_0^k(kx-x^2)\,dx=\dfrac{k^3}{2}-\dfrac{k^3}{3}=\dfrac{k^3}{6}$; if the area is $36$ then $k^3=216$ and $k=6$.

**Volumes: choose the slice that matches the axis.** About the $x$-axis a vertical slice is a disc, $V=\pi\int y^2\,dx$; for a region between $y=2x$ and $y=x^2$ ($0\leq x\leq2$) each slice is a ring (washer), $V=\pi\int_0^2\left[(2x)^2-(x^2)^2\right]dx=\dfrac{64\pi}{15}$. About the $y$-axis slice horizontally and write $x$ in terms of $y$: for $y=x^2$ between $y=0$ and $y=4$, $V=\pi\int_0^4y\,dy=8\pi$.

<figure class="graph" id="fig-in-washer">
<svg viewBox="0 0 400 500" width="100%" role="img" aria-label="The region between y equals x squared and y equals 2x for x from 0 to 2, shaded, with its mirror image below the axis dashed. Spun about the x-axis it makes a solid with a hollow core: at x equals 1 the slice is a ring with outer radius 2 and inner radius 1.">
<g class="panel" data-frame="-0.5 5.5 -4.5 4.5 50 30 300 450">
<polygon class="shade" points="75,255 76.6,251.9 78.1,248.8 79.7,245.6 81.2,242.5 82.8,239.4 84.4,236.2 85.9,233.1 87.5,230 89.1,226.9 90.6,223.8 92.2,220.6 93.8,217.5 95.3,214.4 96.9,211.2 98.4,208.1 100,205 101.6,201.9 103.1,198.8 104.7,195.6 106.2,192.5 107.8,189.4 109.4,186.2 110.9,183.1 112.5,180 114.1,176.9 115.6,173.8 117.2,170.6 118.8,167.5 120.3,164.4 121.9,161.2 123.4,158.1 125,155 126.6,151.9 128.1,148.8 129.7,145.6 131.2,142.5 132.8,139.4 134.4,136.2 135.9,133.1 137.5,130 139.1,126.9 140.6,123.8 142.2,120.6 143.8,117.5 145.3,114.4 146.9,111.2 148.4,108.1 150,105 151.6,101.9 153.1,98.8 154.7,95.6 156.2,92.5 157.8,89.4 159.4,86.2 160.9,83.1 162.5,80 164.1,76.9 165.6,73.8 167.2,70.6 168.8,67.5 170.3,64.4 171.9,61.2 173.4,58.1 175,55 175,55 173.4,61.2 171.9,67.3 170.3,73.3 168.8,79.2 167.2,85 165.6,90.7 164.1,96.4 162.5,101.9 160.9,107.3 159.4,112.6 157.8,117.8 156.2,123 154.7,128 153.1,132.9 151.6,137.8 150,142.5 148.4,147.1 146.9,151.7 145.3,156.1 143.8,160.5 142.2,164.7 140.6,168.9 139.1,172.9 137.5,176.9 135.9,180.7 134.4,184.5 132.8,188.2 131.2,191.7 129.7,195.2 128.1,198.6 126.6,201.8 125,205 123.4,208.1 121.9,211.1 120.3,213.9 118.8,216.7 117.2,219.4 115.6,222 114.1,224.5 112.5,226.9 110.9,229.2 109.4,231.4 107.8,233.5 106.2,235.5 104.7,237.4 103.1,239.2 101.6,240.9 100,242.5 98.4,244 96.9,245.4 95.3,246.7 93.8,248 92.2,249.1 90.6,250.1 89.1,251 87.5,251.9 85.9,252.6 84.4,253.2 82.8,253.8 81.2,254.2 79.7,254.6 78.1,254.8 76.6,255 75,255"/>
<path class="axis" d="M50 255H350"/>
<path class="axis" d="M75 480V30"/>
<path class="axis-head" d="M357 255L347 250.5L347 259.5Z"/>
<path class="axis-head" d="M75 23L70.5 33L79.5 33Z"/>
<text class="label label-sm" x="354" y="275" text-anchor="end">x</text>
<text class="label label-sm" x="85" y="34">y</text>
<path class="tick" d="M125 251.5V258.5"/>
<text class="tick-num" x="125" y="273" text-anchor="middle">1</text>
<path class="tick" d="M175 251.5V258.5"/>
<text class="tick-num" x="175" y="273" text-anchor="middle">2</text>
<text class="tick-num" x="67" y="272" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:2,0" d="M75 255L75.4 254.2L75.8 253.3L76.2 252.5L76.7 251.7L77.1 250.8L77.5 250L77.9 249.2L78.3 248.3L78.8 247.5L79.2 246.7L79.6 245.8L80 245L80.4 244.2L80.8 243.3L81.2 242.5L81.7 241.7L82.1 240.8L82.5 240L82.9 239.2L83.3 238.3L83.8 237.5L84.2 236.7L84.6 235.8L85 235L85.4 234.2L85.8 233.3L86.2 232.5L86.7 231.7L87.1 230.8L87.5 230L87.9 229.2L88.3 228.3L88.8 227.5L89.2 226.7L89.6 225.8L90 225L90.4 224.2L90.8 223.3L91.2 222.5L91.7 221.7L92.1 220.8L92.5 220L92.9 219.2L93.3 218.3L93.8 217.5L94.2 216.7L94.6 215.8L95 215L95.4 214.2L95.8 213.3L96.2 212.5L96.7 211.7L97.1 210.8L97.5 210L97.9 209.2L98.3 208.3L98.8 207.5L99.2 206.7L99.6 205.8L100 205L100.4 204.2L100.8 203.3L101.2 202.5L101.7 201.7L102.1 200.8L102.5 200L102.9 199.2L103.3 198.3L103.8 197.5L104.2 196.7L104.6 195.8L105 195L105.4 194.2L105.8 193.3L106.2 192.5L106.7 191.7L107.1 190.8L107.5 190L107.9 189.2L108.3 188.3L108.8 187.5L109.2 186.7L109.6 185.8L110 185L110.4 184.2L110.8 183.3L111.2 182.5L111.7 181.7L112.1 180.8L112.5 180L112.9 179.2L113.3 178.3L113.8 177.5L114.2 176.7L114.6 175.8L115 175L115.4 174.2L115.8 173.3L116.2 172.5L116.7 171.7L117.1 170.8L117.5 170L117.9 169.2L118.3 168.3L118.8 167.5L119.2 166.7L119.6 165.8L120 165L120.4 164.2L120.8 163.3L121.2 162.5L121.7 161.7L122.1 160.8L122.5 160L122.9 159.2L123.3 158.3L123.8 157.5L124.2 156.7L124.6 155.8L125 155L125.4 154.2L125.8 153.3L126.2 152.5L126.7 151.7L127.1 150.8L127.5 150L127.9 149.2L128.3 148.3L128.8 147.5L129.2 146.7L129.6 145.8L130 145L130.4 144.2L130.8 143.3L131.2 142.5L131.7 141.7L132.1 140.8L132.5 140L132.9 139.2L133.3 138.3L133.8 137.5L134.2 136.7L134.6 135.8L135 135L135.4 134.2L135.8 133.3L136.2 132.5L136.7 131.7L137.1 130.8L137.5 130L137.9 129.2L138.3 128.3L138.8 127.5L139.2 126.7L139.6 125.8L140 125L140.4 124.2L140.8 123.3L141.2 122.5L141.7 121.7L142.1 120.8L142.5 120L142.9 119.2L143.3 118.3L143.8 117.5L144.2 116.7L144.6 115.8L145 115L145.4 114.2L145.8 113.3L146.2 112.5L146.7 111.7L147.1 110.8L147.5 110L147.9 109.2L148.3 108.3L148.8 107.5L149.2 106.7L149.6 105.8L150 105L150.4 104.2L150.8 103.3L151.2 102.5L151.7 101.7L152.1 100.8L152.5 100L152.9 99.2L153.3 98.3L153.8 97.5L154.2 96.7L154.6 95.8L155 95L155.4 94.2L155.8 93.3L156.2 92.5L156.7 91.7L157.1 90.8L157.5 90L157.9 89.2L158.3 88.3L158.8 87.5L159.2 86.7L159.6 85.8L160 85L160.4 84.2L160.8 83.3L161.2 82.5L161.7 81.7L162.1 80.8L162.5 80L162.9 79.2L163.3 78.3L163.8 77.5L164.2 76.7L164.6 75.8L165 75L165.4 74.2L165.8 73.3L166.2 72.5L166.7 71.7L167.1 70.8L167.5 70L167.9 69.2L168.3 68.3L168.8 67.5L169.2 66.7L169.6 65.8L170 65L170.4 64.2L170.8 63.3L171.2 62.5L171.7 61.7L172.1 60.8L172.5 60L172.9 59.2L173.3 58.3L173.8 57.5L174.2 56.7L174.6 55.8L175 55"/>
<path class="curve" data-fn="poly:1,0,0" d="M75 255Q125 255 175 55"/>
<path class="curve-3" data-fn="line:-2,0" d="M75 255L75.4 255.8L75.8 256.7L76.2 257.5L76.7 258.3L77.1 259.2L77.5 260L77.9 260.8L78.3 261.7L78.8 262.5L79.2 263.3L79.6 264.2L80 265L80.4 265.8L80.8 266.7L81.2 267.5L81.7 268.3L82.1 269.2L82.5 270L82.9 270.8L83.3 271.7L83.8 272.5L84.2 273.3L84.6 274.2L85 275L85.4 275.8L85.8 276.7L86.2 277.5L86.7 278.3L87.1 279.2L87.5 280L87.9 280.8L88.3 281.7L88.8 282.5L89.2 283.3L89.6 284.2L90 285L90.4 285.8L90.8 286.7L91.2 287.5L91.7 288.3L92.1 289.2L92.5 290L92.9 290.8L93.3 291.7L93.8 292.5L94.2 293.3L94.6 294.2L95 295L95.4 295.8L95.8 296.7L96.2 297.5L96.7 298.3L97.1 299.2L97.5 300L97.9 300.8L98.3 301.7L98.8 302.5L99.2 303.3L99.6 304.2L100 305L100.4 305.8L100.8 306.7L101.2 307.5L101.7 308.3L102.1 309.2L102.5 310L102.9 310.8L103.3 311.7L103.8 312.5L104.2 313.3L104.6 314.2L105 315L105.4 315.8L105.8 316.7L106.2 317.5L106.7 318.3L107.1 319.2L107.5 320L107.9 320.8L108.3 321.7L108.8 322.5L109.2 323.3L109.6 324.2L110 325L110.4 325.8L110.8 326.7L111.2 327.5L111.7 328.3L112.1 329.2L112.5 330L112.9 330.8L113.3 331.7L113.8 332.5L114.2 333.3L114.6 334.2L115 335L115.4 335.8L115.8 336.7L116.2 337.5L116.7 338.3L117.1 339.2L117.5 340L117.9 340.8L118.3 341.7L118.8 342.5L119.2 343.3L119.6 344.2L120 345L120.4 345.8L120.8 346.7L121.2 347.5L121.7 348.3L122.1 349.2L122.5 350L122.9 350.8L123.3 351.7L123.8 352.5L124.2 353.3L124.6 354.2L125 355L125.4 355.8L125.8 356.7L126.2 357.5L126.7 358.3L127.1 359.2L127.5 360L127.9 360.8L128.3 361.7L128.8 362.5L129.2 363.3L129.6 364.2L130 365L130.4 365.8L130.8 366.7L131.2 367.5L131.7 368.3L132.1 369.2L132.5 370L132.9 370.8L133.3 371.7L133.8 372.5L134.2 373.3L134.6 374.2L135 375L135.4 375.8L135.8 376.7L136.2 377.5L136.7 378.3L137.1 379.2L137.5 380L137.9 380.8L138.3 381.7L138.8 382.5L139.2 383.3L139.6 384.2L140 385L140.4 385.8L140.8 386.7L141.2 387.5L141.7 388.3L142.1 389.2L142.5 390L142.9 390.8L143.3 391.7L143.8 392.5L144.2 393.3L144.6 394.2L145 395L145.4 395.8L145.8 396.7L146.2 397.5L146.7 398.3L147.1 399.2L147.5 400L147.9 400.8L148.3 401.7L148.8 402.5L149.2 403.3L149.6 404.2L150 405L150.4 405.8L150.8 406.7L151.2 407.5L151.7 408.3L152.1 409.2L152.5 410L152.9 410.8L153.3 411.7L153.8 412.5L154.2 413.3L154.6 414.2L155 415L155.4 415.8L155.8 416.7L156.2 417.5L156.7 418.3L157.1 419.2L157.5 420L157.9 420.8L158.3 421.7L158.8 422.5L159.2 423.3L159.6 424.2L160 425L160.4 425.8L160.8 426.7L161.2 427.5L161.7 428.3L162.1 429.2L162.5 430L162.9 430.8L163.3 431.7L163.8 432.5L164.2 433.3L164.6 434.2L165 435L165.4 435.8L165.8 436.7L166.2 437.5L166.7 438.3L167.1 439.2L167.5 440L167.9 440.8L168.3 441.7L168.8 442.5L169.2 443.3L169.6 444.2L170 445L170.4 445.8L170.8 446.7L171.2 447.5L171.7 448.3L172.1 449.2L172.5 450L172.9 450.8L173.3 451.7L173.8 452.5L174.2 453.3L174.6 454.2L175 455"/>
<path class="curve-3" data-fn="poly:-1,0,0" d="M75 255Q125 255 175 455"/>
<path class="dim" d="M125 205L125 155"/>
<circle class="point" data-id="O" cx="75" cy="255" r="4.6"/>
<circle class="point" data-id="meet" cx="175" cy="55" r="4.6"/>
<circle class="point-key" data-id="outer" cx="125" cy="155" r="4.6"/>
<circle class="point-key" data-id="inner" cx="125" cy="205" r="4.6"/>
<text class="label label-sm label-work" x="133" y="149" text-anchor="start">outer 2x</text>
<text class="label label-sm" x="133" y="223" text-anchor="start">inner x²</text>
<text class="label label-sm" x="183" y="59" text-anchor="start">(2, 4)</text>
</g>
</svg>
<figcaption><strong>Washer method: outer² − inner².</strong> The line 2x is farther from the axis than the parabola on [0, 2], so V = π∫₀² [(2x)² − (x²)²] dx = π[4x³/3 − x⁵/5]₀² = π(32/3 − 32/5) = 64π/15.</figcaption>
</figure>

<figure class="graph" id="fig-in-unknown">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="The graph of the area under y equals 2x plus 1 from 0 to k, which is k squared plus k, plotted against k. The horizontal line at 12 meets it at k equals 3 (accepted) and at k equals minus 4 (crossed out, since a bound must be positive here).">
<g class="panel" data-frame="-5 5 -3 22 60 40 440 320">
<path class="axis" d="M60 321.6H500"/>
<path class="axis" d="M280 360V40"/>
<path class="axis-head" d="M507 321.6L497 317.1L497 326.1Z"/>
<path class="axis-head" d="M280 33L275.5 43L284.5 43Z"/>
<text class="label label-sm" x="504" y="341.6" text-anchor="end">k</text>
<text class="label label-sm" x="290" y="44">area</text>
<path class="tick" d="M104 318.1V325.1"/>
<text class="tick-num" x="104" y="339.6" text-anchor="middle">−4</text>
<path class="tick" d="M412 318.1V325.1"/>
<text class="tick-num" x="412" y="339.6" text-anchor="middle">3</text>
<path class="tick" d="M276.5 168H283.5"/>
<text class="tick-num" x="269" y="172" text-anchor="end">12</text>
<text class="tick-num" x="272" y="338.6" text-anchor="end">0</text>
<path class="guide" d="M60 168L500 168"/>
<path class="guide" d="M412 321.6L412 168"/>
<path class="curve" data-fn="poly:1,1,0" d="M82 120Q273.4 565.4 464.8 42"/>
<circle class="point-key" data-id="k3" cx="412" cy="168" r="4.6"/>
<path class="cross" data-id="reject" data-at="104.0,168.0" d="M98.5 162.5L109.5 173.5M98.5 173.5L109.5 162.5"/>
<text class="label label-sm label-work" x="420" y="186" text-anchor="start">k = 3</text>
<text class="label label-sm" x="112" y="158" text-anchor="start">k = −4 rejected (k &gt; 0)</text>
<text class="label label-sm" x="500" y="160" text-anchor="end">area = 12</text>
</g>
</svg>
<figcaption><strong>Inverse area problems: integrate first, then solve for the bound.</strong> ∫₀ᵏ (2x + 1) dx = k² + k. k² + k = 12 gives (k − 3)(k + 4) = 0; the context needs k &gt; 0, so k = 3.</figcaption>
</figure>

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Integration problem] --> B{What's being asked?}
    B -->|"Just integrate an expression"| C["Reverse power rule term by term (Step 2), or reverse chain rule for (ax+b)^n (Step 3)"]
    B -->|"Find the equation of a curve from dy/dx"| D["Integrate, then substitute a known point to find c (Step 4)"]
    B -->|"Evaluate a definite or improper integral"| E["Find the antiderivative, substitute limits, subtract — no +c needed"]
    B -->|"Find an area"| F["See Diagram B"]
    B -->|"Find a volume of revolution"| G["See Diagram C"]
```

**B — Finding an area**

```mermaid
flowchart TD
    A["Area problem"] --> B{"What bounds the region?"}
    B -->|"Curve and the x-axis"| C{"Does the curve cross the x-axis inside the interval?"}
    C -->|Yes| D["Split at each crossing point, integrate each piece separately, take |value| of each, add"]
    C -->|No| E["Integrate straight across: ∫y dx"]
    B -->|"Curve and a line, or two curves"| F["Find intersection x-values (solve upper = lower), then ∫(upper − lower) dx between them"]
    B -->|"Lines parallel to the axes (not the axes themselves)"| G["Use those lines as your limits directly, or integrate with respect to y if that's more natural (Step 9)"]
```

**C — Finding a volume of revolution**

```mermaid
flowchart TD
    A["Volume of revolution problem"] --> B{"Rotating about which axis?"}
    B -->|"x-axis"| C["V = π∫y² dx"]
    B -->|"y-axis"| D["Rearrange to x = g(y) first, then V = π∫x² dy"]
    C --> E{"Is the region bounded by the axis of rotation itself, or trapped between two curves/lines?"}
    D --> E
    E -->|"Bounded by the axis"| F[Use the formula directly with the given limits]
    E -->|"Trapped between two curves, not touching the axis"| G["V = π∫(outer)² dx − π∫(inner)² dx, same limits, same axis (Step 12)"]
```

---

## Worked examples

### Example 1 — Basic integration (syllabus example)

*Find $\displaystyle\int(2x^3-5x+1)\,dx$.*

Integrate term by term: add $1$ to each power and divide by the new power; the constant $1$ becomes $x$. Always add $+c$.
$$\int(2x^3-5x+1)\,dx=\frac{2x^4}4-\frac{5x^2}2+x+c=\frac{x^4}2-\frac{5x^2}2+x+c$$

### Example 2 — Reverse chain rule (syllabus example)

*Find $\displaystyle\int\frac{1}{(2x+3)^2}\,dx$.*

Write it as a power, then use the reverse chain rule: add $1$ to the power ($-2\to-1$) and divide by the new power **and** by the $2$ in front of $x$ (the inner derivative).
$$\int(2x+3)^{-2}\,dx=\frac{(2x+3)^{-1}}{2(-1)}+c=-\frac1{2(2x+3)}+c$$

### Example 3 — Constant of integration (syllabus example)

*Find the equation of the curve through $(1,-2)$ for which $\dfrac{dy}{dx}=\sqrt{2x+1}$.*

$$y=\int(2x+1)^{1/2}dx=\frac{(2x+1)^{3/2}}{\frac32\times2}+c=\frac{(2x+1)^{3/2}}{3}+c$$
(The new power $\frac32$, times the inner derivative $2$, gives the $3$ underneath.)
At $(1,-2)$: $-2=\dfrac{3^{3/2}}3+c=\sqrt3+c \implies c=-2-\sqrt3$.
$$y=\frac{(2x+1)^{3/2}}3-2-\sqrt3$$

### Example 4 — Definite integral

*Evaluate $\displaystyle\int_0^2(x^2+1)\,dx$.*

$$\left[\frac{x^3}3+x\right]_0^2=\left(\frac83+2\right)-0=\frac83+\frac63=\frac{14}3$$

### Example 5 — Improper integrals (syllabus examples)

*Evaluate $\displaystyle\int_0^1 x^{-1/2}\,dx$ and $\displaystyle\int_1^\infty x^{-2}\,dx$.*

$$\int_0^1x^{-1/2}dx=\Big[2x^{1/2}\Big]_0^1=2-0=2$$
$$\int_1^\infty x^{-2}dx=\left[-\frac1x\right]_1^\infty=0-(-1)=1$$
Why these are "improper": $x^{-1/2}=\frac1{\sqrt x}$ is undefined at $x=0$, and the second integral has no upper end. In both, the awkward end gives a term that tends to $0$ ($2\sqrt x\to0$ as $x\to0$; $-\frac1x\to0$ as $x\to\infty$), so each integral has a finite value.

### Example 6 — Area under a curve, and the sign trap

*Find the total area enclosed between the curve $y=x^3-x$ and the $x$-axis, for $-1\leq x\leq1$.*

Roots: $x^3-x=x(x-1)(x+1)=0 \implies x=-1,0,1$. Testing signs with one value in each gap: at $x=-\frac12$, $y=-\frac18+\frac12=\frac38>0$; at $x=\frac12$, $y=\frac18-\frac12=-\frac38<0$. So the curve is **above** the axis on $(-1,0)$ and **below** it on $(0,1)$ — it must be split.

$$\int x^3-x\,dx=\frac{x^4}4-\frac{x^2}2$$
On $[-1,0]$: $F(0)-F(-1)=0-\left(\dfrac14-\dfrac12\right)=0-\left(-\dfrac14\right)=\dfrac14$.
On $[0,1]$: $F(1)-F(0)=\left(\dfrac14-\dfrac12\right)-0=-\dfrac14$ — negative, so the **actual** area is $\left|-\dfrac14\right|=\dfrac14$.

Total area $=\dfrac14+\dfrac14=\dfrac12$. *(A single un-split integral from $-1$ to $1$ would have given $\frac14+\left(-\frac14\right)=0$ — completely wrong, since the true region plainly has positive area.)*

### Example 7 — Area between a curve and a line

*Find the area of the region enclosed between the curve $y=x^2$ and the line $y=x+2$.*

Intersections: $x^2=x+2 \implies x^2-x-2=0 \implies (x-2)(x+1)=0 \implies x=-1,2$.

The line is above the curve here (check $x=0$: line $=2$, curve $=0$). Area $=\displaystyle\int_{-1}^2\left[(x+2)-x^2\right]dx$:
$$\left[\frac{x^2}2+2x-\frac{x^3}3\right]_{-1}^2=\left(2+4-\frac83\right)-\left(\frac12-2+\frac13\right)=\frac{10}3-\left(-\frac76\right)=\frac{10}3+\frac76=\frac{20}6+\frac76=\frac{27}6=\frac92$$

### Example 8 — Area between two curves

*Find the area of the region enclosed between the curves $y=x^2$ and $y=8-x^2$.*

Intersections: $x^2=8-x^2 \implies 2x^2=8 \implies x=\pm2$. Between them $y=8-x^2$ is on top (check $x=0$: $8>0$), so subtract top minus bottom.

Area $=\displaystyle\int_{-2}^2\left[(8-x^2)-x^2\right]dx=\int_{-2}^2(8-2x^2)\,dx$. Using symmetry (even function), $=2\displaystyle\int_0^2(8-2x^2)dx=2\left[8x-\dfrac{2x^3}3\right]_0^2=2\left[16-\dfrac{16}3\right]=2\left[\dfrac{32}3\right]=\dfrac{64}3$

### Example 9 — Volume of revolution about the $x$-axis

*The region under $y=\sqrt x$, between $x=1$ and $x=4$, is rotated fully about the $x$-axis. Find the volume generated.*

Each thin slice is a disc of radius $y$, so its area is $\pi y^2$; here $y^2=(\sqrt x)^2=x$.
$$V=\pi\int_1^4y^2\,dx=\pi\int_1^4x\,dx=\pi\left[\frac{x^2}2\right]_1^4=\pi\left(8-\frac12\right)=\frac{15\pi}2$$

### Example 10 — Volume of revolution about the $y$-axis

*The region between the curve $y=x^2$, the $y$-axis, and the line $y=4$ (for $x\geq0$) is rotated fully about the $y$-axis. Find the volume generated.*

Rearrange for $x$: $x^2=y \implies x=\sqrt y$ (taking the positive root, since $x\geq0$).

Now the discs are horizontal, with radius $x$, so integrate $\pi x^2$ with respect to $y$, using $x^2=y$ and the $y$-limits $0$ to $4$.
$$V=\pi\int_0^4x^2\,dy=\pi\int_0^4y\,dy=\pi\left[\frac{y^2}2\right]_0^4=\pi(8-0)=8\pi$$

### Example 11 — Volume of revolution, region not touching the axis (syllabus example)

*The region between the curves $y=9-x^2$ and $y=5$ is rotated fully about the $x$-axis. Find the volume generated.*

Intersections: $9-x^2=5 \implies x^2=4 \implies x=\pm2$. On $[-2,2]$, $y=9-x^2$ is the **outer** boundary (it's above $y=5$ throughout — check $x=0$: $9>5$), and $y=5$ is the **inner** boundary. Neither touches the $x$-axis, so use Step 12:
$$V=\pi\int_{-2}^2\left[(9-x^2)^2-5^2\right]dx=\pi\int_{-2}^2\left(x^4-18x^2+56\right)dx$$
(expanding $(9-x^2)^2=81-18x^2+x^4$ and subtracting $25$). Antiderivative: $\dfrac{x^5}5-6x^3+56x$.
$$F(2)=\frac{32}5-48+112=\frac{32}5+64=\frac{352}5 \qquad F(-2)=-\frac{352}5 \text{ (every term of }F\text{ is an odd power of }x\text{, so }F(-x)=-F(x)\text{)}$$
$$V=\pi\left[F(2)-F(-2)\right]=\pi\left(\frac{352}5+\frac{352}5\right)=\pi\cdot\frac{704}5=\frac{704\pi}5$$

### Example 12 — Volume of revolution, region not touching the axis (curve below a line)

*The region between the curve $y=x^2+1$ and the line $y=5$ is rotated fully about the $x$-axis. Find the volume generated.*

Intersections: $x^2+1=5 \implies x=\pm2$. Here the **line** $y=5$ is the outer boundary and the **curve** $y=x^2+1$ is the inner one (check $x=0$: line $=5>$ curve $=1$).
$$V=\pi\int_{-2}^2\left[25-(x^2+1)^2\right]dx=\pi\int_{-2}^2\left(24-2x^2-x^4\right)dx$$
(expanding $(x^2+1)^2=x^4+2x^2+1$ and taking it from $25$.)
Antiderivative: $24x-\dfrac{2x^3}3-\dfrac{x^5}5$. At $x=2$: $48-\dfrac{16}3-\dfrac{32}5=\dfrac{720-80-96}{15}=\dfrac{544}{15}$. By symmetry, $F(-2)=-\dfrac{544}{15}$.
$$V=\pi\left(\frac{544}{15}+\frac{544}{15}\right)=\frac{1088\pi}{15}$$

### Example 13 — Improper integral, infinite *lower* limit (Step 6, case 2)

*Evaluate $\displaystyle\int_{-\infty}^{-1}x^{-2}\,dx$.*

$$\int x^{-2}\,dx=-x^{-1}=-\frac1x$$
$$\left[-\frac1x\right]_{-\infty}^{-1}=\left(-\frac1{-1}\right)-\lim_{X\to-\infty}\left(-\frac1X\right)=1-0=1$$

(As $X\to-\infty$, $-\frac1X\to0$ — the mirror image of the syllabus's own $\int_1^\infty x^{-2}dx$ example, just approaching from the other end of the number line.)

### Example 14 — Improper integral, undefined at the *upper* limit (Step 6, case 4)

*Evaluate $\displaystyle\int_0^4(4-x)^{-1/2}\,dx$.* (Note $f(x)=(4-x)^{-1/2}$ is undefined at $x=4$, the **upper** limit — the syllabus's own example had the problem at the *lower* limit instead.)

Using the reverse chain rule (Step 3) with $a=-1,\,b=4,\,n=-\frac12$:
$$\int(4-x)^{-1/2}\,dx=\frac{(4-x)^{1/2}}{-1\times\frac12}+c=-2(4-x)^{1/2}+c=-2\sqrt{4-x}+c$$
Because the integrand is undefined at $x=4$, stop at $X$ just below $4$, then let $X\to4$:
$$\left[-2\sqrt{4-x}\right]_0^X=\left(-2\sqrt{4-X}\right)-\left(-2\sqrt4\right)=4-2\sqrt{4-X}$$
As $X\to4^-$, $\sqrt{4-X}\to0$, so the integral $\to4-0=4$.

### Example 15 — Area using $\displaystyle\int x\,dy$ (Step 9's horizontal-boundary case)

*Find the area of the region enclosed between the curve $y=x^3$ (for $x\geq0$), the $y$-axis, and the line $y=8$.*

The region's boundary is horizontal ($y=8$), not vertical, so integrate with respect to $y$: rearrange $y=x^3$ to make $x$ the subject, $x=y^{1/3}$.
$$\text{Area}=\int_0^8x\,dy=\int_0^8y^{1/3}\,dy=\left[\frac34y^{4/3}\right]_0^8=\frac34\left(8^{4/3}\right)-0$$
Since $8^{4/3}=\left(8^{1/3}\right)^4=2^4=16$: $$\text{Area}=\frac34(16)=12$$

---

## Tips & tricks (exam speed)

- **Never forget "$+c$" on an indefinite integral** — but never write it on a definite integral, where it always cancels.
- **The reverse chain rule needs the extra factor of $a$.** For $(ax+b)^n$, you divide by $a(n+1)$, not just $n+1$ — forgetting the $a$ is the single most common slip in this whole topic.
- **Before computing any area, sketch (even roughly) and check for an $x$-axis crossing.** A five-second sketch prevents the single biggest source of wrong answers here.
- **A negative "area" is a signal, not a final answer.** If a piece of working gives a negative value where you expected an area, either take its absolute value (Step 7, curve crosses the axis) or you've subtracted upper/lower the wrong way round (Step 8).
- **Volume of revolution never needs sign-splitting.** Since you're squaring $y$ (or $x$) before integrating, a curve that dips below the axis causes no trouble at all — a nice change from area questions.
- **"Region not bounded by the axis" always means outer-squared-minus-inner-squared**, integrated once (not two separate volumes calculated and then subtracted at the end with possible sign confusion) — see Examples 11–12.
- **Reuse Quadratics for every intersection.** Finding where a curve meets the axis, a line, or another curve is always the Quadratics factorising/formula toolkit — nothing new to learn there.
- **An improper integral can be improper at *either* end, and for either reason** (the limit itself is infinite, or $f(x)$ is simply undefined there) — **check both endpoints**, not just a quick glance for an "$\infty$" symbol. $f(x)$ blowing up at the upper limit is just as valid a case as at the lower limit (Step 6).
- **Swapping a definite integral's limits flips its sign** ($\int_a^b=-\int_b^a$) — a quick way to reuse a value you've already computed instead of re-integrating.
- **"Show two areas are equal" questions often split cleanly via a straight-edged region you can compute without integration.** If one boundary is a chord, tangent, or normal (a straight line), find the trapezium/triangle area under it with the elementary area formula, then subtract the curved area (found by integration) — the two pieces you want are often exactly (whole straight-edged shape) $=$ (area under curve) $+$ (area between curve and line), so proving the split areas equal reduces to one integration and one subtraction (see R13).
- **When finding the area between a curve and its own tangent (or normal) line, (curve $-$ line) always has a *repeated* root at the point of tangency** — factor it out directly (it must be a perfect-square factor) instead of solving the resulting cubic/quartic from scratch (see R14).
- **Fractional powers like $x^{2/3}$ are technically defined for negative $x$ too**, via the real cube root — if a question doesn't explicitly restrict to $x>0$, a stationary-point or root-finding equation in $x^{1/3}$ can produce a mirror-image solution at $-x$ as well as $x$ (see R12).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Dividing by $n+1$ but forgetting the extra factor of $a$** when integrating $(ax+b)^n$.
- **Adding "$+c$" to a definite integral**, or forgetting it on an indefinite one.
- **Integrating straight across an $x$-axis crossing without splitting**, silently cancelling positive and negative area.
- **Subtracting curve expressions in the wrong order** for area-between-curves questions, producing (and sometimes just reporting) a negative area.
- **Forgetting to rearrange for $x=g(y)$ before integrating with respect to $y$** (Step 9/11/Example 15) — trying to integrate the original $y=f(x)$ form directly with respect to $y$, which isn't valid.
- **Computing only the outer volume and forgetting to subtract the inner one** in "region not touching the axis" volume questions.
- **Sign errors evaluating $F(b)-F(a)$**, especially when $a$ is negative — a very easy place to drop a minus sign.
- **Only ever checking the lower limit for "does this blow up?"**, missing an improper integral where the function is undefined at the *upper* limit instead (Step 6, case 4).

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Area or volume? Read the question.** Some candidates calculated an area when the question asked for a volume of revolution, or the reverse.
- **Substitute the lower limit properly.** A common error in volume questions was assuming that the limit $x=0$ makes the whole expression $0$. For $\big[(x-3)^5/5\big]$ at $x=0$ the value is $-\tfrac{243}{5}$, not $0$.
- **Show the limits substituted.** Candidates who used a calculator to get the numerical value of a definite integral, without showing the limits substituted into their integrated expression, could not be awarded the final marks.

**Sources:** [Examiner report, June 2021](https://examsolutions.s3.eu-west-2.amazonaws.com/exam+papers/maths/IAL/9709_s21_er.pdf) · [Examiner report, June 2019](https://mes.govmu.org/mes/2020/pdf/9709_s19_er.pdf) · [ExamPilot: 9709 Integration](https://exampilot.io/cambridge/9709/pure-1/integration)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Find $\displaystyle\int(3x^2-4x+2)\,dx$.
*Why it matters:* the absolute baseline skill for this entire topic. *Watch out for:* forgetting the constant of integration.

**Q2 — Foundation.** Find $\displaystyle\int\frac{1}{(3x-1)^3}\,dx$.
*Why it matters:* direct rehearsal of the reverse chain rule with a negative index. *Watch out for:* dividing by $n+1$ only, forgetting the extra factor of $3$.

**Q3 — Intermediate.** A curve is such that $\dfrac{dy}{dx}=6x^2-4$, and it passes through the point $(2,5)$. Find the equation of the curve.
*Why it matters:* the constant-of-integration method, essential before any area/volume work makes sense. *Watch out for:* substituting the point into $\dfrac{dy}{dx}$ instead of into $y$.

**Q4 — Intermediate.** Evaluate $\displaystyle\int_0^2(x^2+1)\,dx$.
*Why it matters:* the most direct possible definite-integral question. *Watch out for:* substituting the limits in the wrong order ($F(a)-F(b)$ instead of $F(b)-F(a)$).

**Q5 — Intermediate.** Evaluate $\displaystyle\int_1^\infty x^{-3}\,dx$, stating whether it converges.
*Why it matters:* a second improper-integral case beyond the syllabus's own two examples, testing whether you generalise the method. *Watch out for:* the antiderivative of $x^{-3}$ is $-\frac12x^{-2}$ — recognise that this $x^{-2}$ term $\to0$ as $x\to\infty$, so the "infinite" limit still gives a finite number.

**Q6 — Intermediate.** Find the total area enclosed between the curve $y=x^3-4x$ and the $x$-axis, for $-2\leq x\leq2$. *(Same method as Example 6, new curve.)*
*Why it matters:* direct rehearsal of the sign-splitting technique. *Watch out for:* reporting $0$ (the un-split integral's value) as the area.

**Q7 — Challenge.** Find the area of the region enclosed between the curve $y=6-x^2$ and the line $y=x$.
*Why it matters:* combines finding intersection points (a Quadratics equation) with the area-between-curve-and-line formula. *Watch out for:* an arithmetic slip evaluating $F(x)$ at a negative limit.

**Q8 — Challenge.** The region under the curve $y=2\sqrt x$, between $x=1$ and $x=4$, is rotated fully about the $x$-axis. Find the volume generated. *(Same method as Example 9, new curve.)*
*Why it matters:* the most direct possible volume-of-revolution question. *Watch out for:* forgetting to square $y$ before integrating.

**Q9 — Challenge (synthesis).** The region between the curve $y=x^2+2$ and the line $y=6$ is rotated fully about the $x$-axis. Find the volume generated. *(Same method as Example 12, new numbers.)*
*Why it matters:* the hardest question type in this topic — combining intersection-finding, identifying which boundary is "outer," and the outer-minus-inner volume method, all in one question. *Watch out for:* revolving only the line (outer) and forgetting to subtract the curve's (inner) volume.

**Q10 — Challenge (improper integral, infinite lower limit).** Evaluate $\displaystyle\int_{-\infty}^{-2}x^{-2}\,dx$.
*Why it matters:* direct rehearsal of Example 13's case — the "other half" of the syllabus's own infinite-limit example. *Watch out for:* substituting $X=-\infty$ as if it behaved like $+\infty$ with no sign care; check $-\frac1X\to0$ regardless of the direction $X$ approaches infinity.

**Q11 — Challenge (improper integral, undefined at the upper limit).** Evaluate $\displaystyle\int_0^9(9-x)^{-1/2}\,dx$.
*Why it matters:* direct rehearsal of Example 14's case — recognising the function is undefined at the *upper* limit, not the lower one. *Watch out for:* automatically assuming the "problem end" is always $x=a$; here it's $x=b=9$.

**Q12 — Challenge (area via $\int x\,dy$).** Find the area of the region enclosed between the curve $y=x^2$ (for $x\geq0$), the $y$-axis, and the line $y=9$.
*Why it matters:* direct rehearsal of Example 15's technique with different numbers — rearranging to $x=g(y)$ before integrating. *Watch out for:* integrating $y=x^2$ with respect to $y$ without rearranging first, which isn't valid.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $\displaystyle\int(3x^2-4x+2)\,dx=x^3-2x^2+2x+c$.

**A2.** $\displaystyle\int(3x-1)^{-3}dx=\frac{(3x-1)^{-2}}{3(-2)}+c=-\frac{1}{6(3x-1)^2}+c$.

**A3.** $y=\displaystyle\int(6x^2-4)\,dx=2x^3-4x+c$. At $(2,5)$: $5=16-8+c=8+c \implies c=-3$. $y=2x^3-4x-3$.

**A4.** $\left[\dfrac{x^3}3+x\right]_0^2=\left(\dfrac83+2\right)-0=\dfrac{14}3$.

**A5.** $\left[-\dfrac1{2x^2}\right]_1^\infty=0-\left(-\dfrac12\right)=\dfrac12$. Converges to $\dfrac12$.

**A6.** Roots: $x^3-4x=x(x-2)(x+2)=0 \implies x=-2,0,2$, so split at $x=0$. $\displaystyle\int_{-2}^0(x^3-4x)\,dx=\left[\dfrac{x^4}4-2x^2\right]_{-2}^0=0-(4-8)=4$ (above the axis). $\displaystyle\int_0^2(x^3-4x)\,dx=(4-8)-0=-4$ (below the axis, so area $4$). Total area $=4+4=8$. (The un-split integral gives $0$, which is wrong.)

**A7.** Intersections: $6-x^2=x \implies x^2+x-6=0 \implies (x+3)(x-2)=0 \implies x=-3,2$. Curve above line here (check $x=0$: $6>0$). $\displaystyle\int_{-3}^2\left[(6-x^2)-x\right]dx=\left[6x-\dfrac{x^3}3-\dfrac{x^2}2\right]_{-3}^2$. At $x=2$: $12-\dfrac83-2=10-\dfrac83=\dfrac{22}3$. At $x=-3$: $-18-(-9)-4.5=-18+9-4.5=-\dfrac{27}2$. Area $=\dfrac{22}3-\left(-\dfrac{27}2\right)=\dfrac{22}3+\dfrac{27}2=\dfrac{44+81}6=\dfrac{125}6$.

**A8.** $y^2=(2\sqrt x)^2=4x$. $V=\pi\displaystyle\int_1^4 4x\,dx=\pi\left[2x^2\right]_1^4=\pi(32-2)=30\pi\approx94.2$.

**A9.** Intersections: $x^2+2=6 \implies x=\pm2$. The line $y=6$ is the outer edge, the curve the inner. $V=\pi\displaystyle\int_{-2}^2\left[6^2-(x^2+2)^2\right]dx=\pi\int_{-2}^2(32-4x^2-x^4)\,dx$. By symmetry this is $2\pi\left[32x-\dfrac{4x^3}3-\dfrac{x^5}5\right]_0^2=2\pi\left(64-\dfrac{32}3-\dfrac{32}5\right)=2\pi\times\dfrac{704}{15}=\dfrac{1408\pi}{15}\approx295$.

**A10.** $\left[-\dfrac1x\right]_{-\infty}^{-2}=\left(-\dfrac1{-2}\right)-0=\dfrac12$.

**A11.** $\displaystyle\int(9-x)^{-1/2}dx=-2\sqrt{9-x}+c$. $\left[-2\sqrt{9-x}\right]_0^X=-2\sqrt{9-X}+6$. As $X\to9^-$: $\to6$.

**A12.** $x=y^{1/2}$ (taking $x\geq0$). $\displaystyle\int_0^9y^{1/2}dy=\left[\dfrac23y^{3/2}\right]_0^9=\dfrac23(27)=18$.

</details>

---

## Verified real exam-style questions

The end-of-chapter review set for textbook Chapter 9 (which matches syllabus section 1.8): fifteen questions, seven carrying exact Cambridge past-paper citations. Full worked solutions follow the questions.

**R1.** The function $f$ is such that $f'(x)=12x^2+10x$ and $f(-1)=1$. Find $f(x)$.

**R2.** Find $\displaystyle\int\left(5x-\dfrac2x\right)^2dx$.

**R3.** A curve is such that $\dfrac{dy}{dx}=\dfrac6{x^2}-6x$ and the point $(3,5.5)$ lies on the curve. Find the equation of the curve. *(The $y$-coordinate $5.5$ was transcribed from a photo of the question; check it against the original.)*

**R4.** A curve has equation $y=f(x)$. It is given that $f'(x)=\dfrac3{\sqrt{x+2}}-\dfrac8{x^3}$ and that $f(2)=3$. Find $f(x)$.

**R5.** The diagram shows part of the curve $x=\dfrac6{y^2}+1$. The shaded region is bounded by the curve, the $y$-axis, and the lines $y=1$ and $y=3$. Find the volume, in terms of $\pi$, when this shaded region is rotated through $360°$ about the $y$-axis. *(The curve is taken as $x=6/y^2+1$, an equation in $y$ as this rotation needs; the alternative reading $y=6/x^2+1$ would require log integration, which is outside this syllabus.)*

**R6.** A function is defined for $x\in\mathbb R$ and is such that $f'(x)=6x-6$. The range of the function is given by $f(x)\geq5$. (a) State the value of $x$ for which $f(x)$ has a stationary value. *(Only the part shown here is included.)*

**R7. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q4, June 2010.*** The diagram shows the curve $y=6x-x^2$ and the line $y=5$. Find the area of the shaded region.

**R8.** (a) Sketch the curve $y=(x-3)^2+2$. (b) The region enclosed by the curve, the $x$-axis, the $y$-axis, and the line $x=3$ is rotated through $360°$ about the $x$-axis. Find the volume obtained, giving your answer in terms of $\pi$.

**R9. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2012.*** The diagram shows the curve $y^2=2x-1$ and the straight line $3y=2x-1$. The curve and straight line intersect at $x=\frac12$ and $x=a$, where $a$ is a constant. (a) Show that $a=5$. (b) Find, showing all necessary working, the area of the shaded region.

**R10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2011.*** The diagram shows the curve $y=\sqrt{1+2x}$ meeting the $x$-axis at $A$ and the $y$-axis at $B$. The $y$-coordinate of the point $C$ on the curve is $3$. (a) Find the coordinates of $B$ and $C$. (b) Find the equation of the normal to the curve at $C$. (c) Find the volume obtained when the shaded region is rotated through $360°$ about the $y$-axis.

**R11. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q11, June 2012.*** The diagram shows the line $y=1$ and part of the curve $y=\dfrac2{\sqrt{x+1}}$. (a) Show that the equation $y=\dfrac2{\sqrt{x+1}}$ can be written in the form $x=\dfrac4{y^2}-1$. (b) Find $\displaystyle\int_1^2\left(\dfrac4{y^2}-1\right)dy$. Hence find the area of the shaded region.

**R12. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9, June 2013.*** A curve has equation $y=f(x)$ and is such that $f'(x)=3x^{2/3}+3x^{-2/3}-10$. (a) By using the substitution $u=x^{1/3}$, or otherwise, find the values of $x$ for which the curve $y=f(x)$ has stationary points. (b) Find $f''(x)$ and hence, or otherwise, determine the nature of each stationary point. (c) It is given that the curve $y=f(x)$ passes through the point $(4,-7)$. Find $f(x)$. *(The point $(4,-7)$ in part (c) was transcribed from a photo of the question; check it against the original paper.)*

**R13. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, June 2015.*** The diagram shows part of the curve $y=\dfrac8{\sqrt{3x+4}}$. The curve intersects the $y$-axis at $A(0,4)$. The normal to the curve at $A$ intersects the line $x=4$ at the point $B$. (a) Find the coordinates of $B$. (b) Show, with all necessary working, that the areas of the regions $P$ and $Q$ are equal.

**R14. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2013.*** The diagram shows the curve $y=(3-2x)^3$ and the tangent to the curve at the point $\left(\frac12,8\right)$. (a) Find the equation of this tangent, giving your answer in the form $y=mx+c$. (b) Find the area of the shaded region.

**R15.** The diagram shows parts of the curves $y=(4x+1)^{1/3}$ and $y=\frac12x^2+1$ intersecting at points $P(0,1)$ and $Q(2,3)$. The angle between the tangents to the curves at $Q$ is $\alpha$. (a) Find $\alpha$, giving your answer in degrees correct to 3 significant figures.

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** $f(x)=\displaystyle\int(12x^2+10x)\,dx=4x^3+5x^2+c$. At $x=-1$: $4(-1)+5(1)+c=1+c=1\implies c=0$. $f(x)=4x^3+5x^2$.

**Solution R2.** $\left(5x-\dfrac2x\right)^2=25x^2-20+\dfrac4{x^2}=25x^2-20+4x^{-2}$. $\displaystyle\int(25x^2-20+4x^{-2})dx=\dfrac{25x^3}3-20x-\dfrac4x+c$.

**Solution R3.** $y=\displaystyle\int(6x^{-2}-6x)dx=-\dfrac6x-3x^2+c$. At $(3,5.5)$: $5.5=-2-27+c=-29+c\implies c=34.5$. $y=-\dfrac6x-3x^2+34.5$.

**Solution R4.** $f(x)=\displaystyle\int\left[3(x+2)^{-1/2}-8x^{-3}\right]dx=6(x+2)^{1/2}+4x^{-2}+c=6\sqrt{x+2}+\dfrac4{x^2}+c$. At $x=2$: $6\sqrt4+\dfrac44+c=12+1+c=13+c=3\implies c=-10$. $f(x)=6\sqrt{x+2}+\dfrac4{x^2}-10$.

**Solution R5.** $x^2=\left(\dfrac6{y^2}+1\right)^2=36y^{-4}+12y^{-2}+1$. $\displaystyle\int x^2\,dy=-12y^{-3}-12y^{-1}+y+c$. At $y=3$: $-\dfrac{12}{27}-\dfrac{12}3+3=-\dfrac49-4+3=-\dfrac{13}9$. At $y=1$: $-12-12+1=-23$. $V=\pi\left[-\dfrac{13}9-(-23)\right]=\pi\cdot\dfrac{194}9=\dfrac{194\pi}9$.

**Solution R6.** $f'(x)=0\implies6x-6=0\implies x=1$.

**Solution R7.** Intersections: $6x-x^2=5\implies x^2-6x+5=0\implies(x-1)(x-5)=0\implies x=1,5$. Curve above line here (check $x=3$: curve $=9>5$). $\displaystyle\int_1^5\left[(6x-x^2)-5\right]dx=\left[3x^2-\dfrac{x^3}3-5x\right]_1^5$. At $x=5$: $75-\dfrac{125}3-25=50-\dfrac{125}3=\dfrac{25}3$. At $x=1$: $3-\dfrac13-5=-\dfrac73$. Area $=\dfrac{25}3-\left(-\dfrac73\right)=\dfrac{32}3$.

**Solution R8.** (a) A translated $y=x^2$ parabola, vertex $(3,2)$, $y$-intercept $x=0\implies y=11$. (b) $\left[(x-3)^2+2\right]^2=(x-3)^4+4(x-3)^2+4$. $\displaystyle\int\left[(x-3)^4+4(x-3)^2+4\right]dx=\dfrac{(x-3)^5}5+\dfrac{4(x-3)^3}3+4x+c$. At $x=3$: $0+0+12=12$. At $x=0$: $\dfrac{(-3)^5}5+\dfrac{4(-3)^3}3+0=-\dfrac{243}5-36=-\dfrac{423}5$. $V=\pi\left[12-\left(-\dfrac{423}5\right)\right]=\pi\cdot\dfrac{483}5=\dfrac{483\pi}5$.

**Solution R9.** (a) At an intersection, $y^2=3y\implies y(y-3)=0\implies y=0$ or $y=3$. $y=0\implies2x-1=0\implies x=\frac12$ ✓ (given). $y=3\implies2x-1=9\implies x=5$, so $a=5$ ✓.
(b) Both equations give $x$ directly in terms of $y$: line $x=\dfrac{3y+1}2$, curve $x=\dfrac{y^2+1}2$. Line is to the right of the curve for $0<y<3$ (check $y=1$: line $x=2>$ curve $x=1$). Area $=\displaystyle\int_0^3\left(\dfrac{3y+1}2-\dfrac{y^2+1}2\right)dy=\dfrac12\int_0^3(3y-y^2)dy=\dfrac12\left[\dfrac{3y^2}2-\dfrac{y^3}3\right]_0^3=\dfrac12(13.5-9)=\dfrac12(4.5)=\dfrac94$.

**Solution R10.** (a) $B$: $x=0\implies y=\sqrt1=1$, so $B=(0,1)$. $C$: $y=3\implies9=1+2x\implies x=4$, so $C=(4,3)$.
(b) $\dfrac{dy}{dx}=(1+2x)^{-1/2}$. At $x=4$: $\dfrac1{\sqrt9}=\dfrac13$. Normal gradient $=-3$. Normal: $y-3=-3(x-4)\implies y=-3x+15$, i.e. $3x+y=15$.
(c) Rearranged: $x=\dfrac{y^2-1}2$. $x^2=\dfrac{(y^2-1)^2}4=\dfrac{y^4-2y^2+1}4$. $\displaystyle\int x^2\,dy=\dfrac14\left(\dfrac{y^5}5-\dfrac{2y^3}3+y\right)$. At $y=3$: $\dfrac{243}5-18+3=\dfrac{168}5$. At $y=1$: $\dfrac15-\dfrac23+1=\dfrac8{15}$. $F(3)-F(1)=\dfrac{168}5-\dfrac8{15}=\dfrac{504-8}{15}=\dfrac{496}{15}$. $V=\dfrac\pi4\cdot\dfrac{496}{15}=\dfrac{124\pi}{15}$.

**Solution R11.** (a) $y=\dfrac2{\sqrt{x+1}}\implies\sqrt{x+1}=\dfrac2y\implies x+1=\dfrac4{y^2}\implies x=\dfrac4{y^2}-1$ ✓.
(b) $\displaystyle\int(4y^{-2}-1)dy=-\dfrac4y-y+c$. At $y=2$: $-2-2=-4$. At $y=1$: $-4-1=-5$. $\displaystyle\int_1^2=-4-(-5)=1$. Since $x=4/y^2-1\geq0$ throughout $[1,2]$, this integral **is** the area between the curve and the $y$-axis (Step 9): area $=1$.

**Solution R12.** (a) Let $u=x^{1/3}$, so $x^{2/3}=u^2$, $x^{-2/3}=u^{-2}$. $3u^2+3u^{-2}-10=0\implies3u^4-10u^2+3=0\implies(3u^2-1)(u^2-3)=0\implies u^2=\dfrac13$ or $u^2=3$. Taking $x>0$ (the standard domain for this curve type): $u=\dfrac1{\sqrt3}\implies x=u^3=\dfrac1{3\sqrt3}=\dfrac{\sqrt3}9$; $u=\sqrt3\implies x=u^3=3\sqrt3$. *(For completeness: since $x^{1/3}$ is also defined for negative $x$ via the real cube root, $u=-\sqrt3$ and $u=-\frac1{\sqrt3}$ are also solutions of the quartic, giving two further stationary points at $x=-3\sqrt3$ and $x=-\frac{\sqrt3}9$ by symmetry — included here as the mathematically complete picture, though a question restricting to $x>0$ would only expect the first two.)*
(b) $f''(x)=2x^{-1/3}-2x^{-5/3}$. At $x=3\sqrt3$: $x^{1/3}=\sqrt3\implies f''=2\left(\dfrac1{\sqrt3}\right)-2\left(\dfrac1{9\sqrt3}\right)>0\implies$ **minimum**. At $x=\dfrac{\sqrt3}9$: $x^{1/3}=\dfrac1{\sqrt3}\implies f''=2\sqrt3-2(9\sqrt3)=-16\sqrt3<0\implies$ **maximum**. *(By the same symmetry, $x=-3\sqrt3$ is a maximum and $x=-\frac{\sqrt3}9$ is a minimum.)*
(c) $f(x)=\displaystyle\int(3x^{2/3}+3x^{-2/3}-10)dx=\dfrac95x^{5/3}+9x^{1/3}-10x+c$. At $(4,-7)$: $4^{1/3}=\sqrt[3]4$, $4^{5/3}=4\cdot4^{2/3}=8\sqrt[3]2$. $\dfrac95(8\sqrt[3]2)+9\sqrt[3]4-40+c=-7\implies c=33-\dfrac{72\sqrt[3]2}5-9\sqrt[3]4\approx0.571$. $f(x)=\dfrac95x^{5/3}+9x^{1/3}-10x+33-\dfrac{72\sqrt[3]2}5-9\sqrt[3]4$.

**Solution R13.** (a) $\dfrac{dy}{dx}=-12(3x+4)^{-3/2}$. At $x=0$: $-12(4)^{-3/2}=-\dfrac{12}8=-\dfrac32$. Normal gradient $=\dfrac23$. Normal: $y-4=\dfrac23x\implies y=\dfrac23x+4$. At $x=4$: $y=\dfrac83+4=\dfrac{20}3$. $B=\left(4,\dfrac{20}3\right)$.
(b) Area $P$ (under the curve, $x=0$ to $4$): $\displaystyle\int_0^48(3x+4)^{-1/2}dx=\left[\dfrac{16}3(3x+4)^{1/2}\right]_0^4=\dfrac{16}3(4)-\dfrac{16}3(2)=\dfrac{64}3-\dfrac{32}3=\dfrac{32}3$. Area under the normal (trapezium, parallel sides $4$ and $\frac{20}3$, width $4$) $=\dfrac12\left(4+\dfrac{20}3\right)(4)=\dfrac12\cdot\dfrac{32}3\cdot4=\dfrac{64}3$. Since the normal lies above the curve throughout $[0,4]$, Area $Q$ (between curve and normal) $=\dfrac{64}3-\dfrac{32}3=\dfrac{32}3$. As Area $P=$ Area $Q=\dfrac{32}3$, the two areas are equal, as required.

**Solution R14.** (a) $\dfrac{dy}{dx}=-6(3-2x)^2$. At $x=\frac12$: $3-2x=2\implies\dfrac{dy}{dx}=-6(4)=-24$. Tangent: $y-8=-24\left(x-\dfrac12\right)\implies y=-24x+20$.
(b) Curve $-$ line $=(3-2x)^3-(-24x+20)=7-30x+36x^2-8x^3$, which has a **repeated root at $x=\frac12$** (the point of tangency) — factorising confirms $7-30x+36x^2-8x^3=-8(x-\frac12)^2(x-3.5)$. Taking the shaded region as $0\leq x\leq\frac12$: $\displaystyle\int_0^{1/2}(7-30x+36x^2-8x^3)dx=\left[7x-15x^2+12x^3-2x^4\right]_0^{1/2}=\dfrac72-\dfrac{15}4+\dfrac32-\dfrac18=\dfrac98$.

**Solution R15.** Curve 1: $\dfrac{dy}{dx}=\dfrac43(4x+1)^{-2/3}$. At $x=2$: $4x+1=9$, so $\dfrac{dy}{dx}=\dfrac43\cdot9^{-2/3}=\dfrac43\cdot3^{-4/3}\approx0.3082$. Curve 2: $\dfrac{dy}{dx}=x$, at $x=2$: $2$. $\tan\alpha=\left|\dfrac{0.3082-2}{1+0.3082(2)}\right|=\left|\dfrac{-1.6918}{1.6163}\right|\approx1.0467\implies\alpha\approx46.3°$ (3 s.f.).

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q6, Q7, Q9, Q10, Q11, Q12, and R9, R12, R13, R14 cold (the constant of integration, an improper integral at each of the four possible "problem" positions, the area sign-splitting trap, area between a curve and a line, the outer-minus-inner volume method, area computed via $\int x\,dy$ for a curve with two branches, a hidden-quadratic stationary-point problem embedded in integration, and the trapezium-decomposition trick for "show equal areas" — the question types most likely to appear as the hardest questions on the real Paper 1) before moving on.

## Further reading / real past-paper practice

- [Examplicity — Integration and applications (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/integration-and-applications) — diagram-led summary of the same thirteen sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for area and volume of revolution questions.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory is built on the syllabus's own stated examples ($\int(2x^3-5x+1)\,dx$, $\int(2x+3)^{-2}\,dx$, the $\sqrt{2x+1}$ constant-of-integration example, the two improper integrals, and the $y=9-x^2$ / $y=5$ volume example, all from Cambridge's public teaching guidance), and it was cross-checked against the textbook's Chapter 9 checklist and learning objectives. The worked examples and practice set are original, written in the style of real 9709 questions. In the verified set, R7, R9, R10, R11, R12, R13 and R14 carry exact Cambridge citations (Paper 11: June 2010 Q4, November 2012 Q8, November 2011 Q10, June 2012 Q11, June 2013 Q9, June 2015 Q10, November 2013 Q10); R1–R6, R8 and R15 come from the same end-of-chapter review set, which did not print a citation for them.

---

**This completes Pure Mathematics 1 (9709/1): all eight syllabus topics are covered.** The next stage is **Mechanics (Paper 4)**, starting with 4.1 Kinematics of motion in a straight line.
