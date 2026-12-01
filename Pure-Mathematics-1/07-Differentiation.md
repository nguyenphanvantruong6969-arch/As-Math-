# 1.7 Differentiation

**Paper:** Pure Mathematics 1 (9709/1) · **Syllabus reference:** 1.7 Differentiation

## Syllabus objectives

By the end of this topic you should be able to:

- understand the gradient of a curve at a point as the **limit of the gradients** of a suitable sequence of chords, and use the notations $f'(x)$, $f''(x)$, $\dfrac{dy}{dx}$, and $\dfrac{d^2y}{dx^2}$ for first and second derivatives (only an **informal** understanding of the idea of a limit is expected; formal use of the general method of differentiation from first principles is **not** required);
- use the derivative of $x^n$ (for any rational $n$), together with constant multiples, sums and differences of functions, and of composite functions using the **chain rule**;
- apply differentiation to gradients, tangents and normals, increasing and decreasing functions, and rates of change (including connected rates of change);
- locate stationary points and determine their nature, and use information about stationary points in sketching graphs (including use of the second derivative — knowledge of points of inflexion is **not** included).

*(The objectives above are quoted directly from the official Cambridge 9709 syllabus grid for section 1.7.)*

### Syllabus checklist → where it's covered in this file

| Textbook checklist section | Covered in |
|---|---|
| Gradient of a curve | Steps 1–2 |
| The four rules of differentiation | Steps 3–5 |
| Tangents and normals | Step 6 |
| Second derivatives | Step 8 |
| (increasing/decreasing, rates of change — syllabus-named, not in the checklist box) | Steps 7, 9 |
| *Textbook Chapter 8 (a separate chapter from Chapter 7, though Cambridge's syllabus treats all of it as part of 1.7):* | |
| 8.1 Increasing and decreasing functions | Step 7 |
| 8.2 Stationary points | Step 8 |
| 8.3 Practical maximum and minimum problems | Step 11 |
| 8.4 Rates of change | Step 9 |
| 8.5 Practical applications of connected rates of change | Step 12 |

---

## Quick-reference box

*(Rows 1–7 are the textbook's own "Checklist of learning and understanding," reproduced exactly.)*

| Task | Rule |
|---|---|
| Meaning of $\dfrac{dy}{dx}$ | the gradient of the curve $y=f(x)$ at a point |
| Power rule | $\dfrac{d}{dx}(x^n)=nx^{n-1}$ |
| Scalar multiple rule | $\dfrac{d}{dx}[kf(x)]=k\dfrac{d}{dx}[f(x)]$ |
| Addition/subtraction rule | $\dfrac{d}{dx}[f(x)\pm g(x)]=\dfrac{d}{dx}[f(x)]\pm\dfrac{d}{dx}[g(x)]$ |
| Chain rule | $\dfrac{dy}{dx}=\dfrac{dy}{du}\times\dfrac{du}{dx}$ |
| Tangent at $(x_1,y_1)$, gradient $m$ | $y-y_1=m(x-x_1)$ |
| Normal at $(x_1,y_1)$, gradient $m$ | $y-y_1=-\dfrac1m(x-x_1)$ |
| Second derivative | $\dfrac{d}{dx}\left(\dfrac{dy}{dx}\right)=\dfrac{d^2y}{dx^2}$ |
| Increasing / decreasing | $\dfrac{dy}{dx}>0$ increasing; $\dfrac{dy}{dx}<0$ decreasing |
| Stationary point | $\dfrac{dy}{dx}=0$; classify with $\dfrac{d^2y}{dx^2}$: $>0$ minimum, $<0$ maximum, $=0$ inconclusive (use a sign check instead) |
| Connected rates of change | $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}$ (chain rule, applied to rates) |

---

## Why this matters

Differentiation is the payoff for almost everything so far. The chain rule is literally **composite functions** ([Functions](02-Functions.md)) run through a derivative. Finding a tangent or normal reuses **the exact same gradient/perpendicular-gradient machinery** as [Coordinate Geometry](03-Coordinate-Geometry.md) — you're just getting the gradient from calculus instead of from two given points. And "find where a function is increasing" turns $\dfrac{dy}{dx}$ into a quadratic inequality, solved with the identical sketch-based method from [Quadratics](01-Quadratics.md).

**Connections to other topics:**
- **Functions** — the chain rule is composition ($y=f(g(x))$) differentiated; recognising the "inner" and "outer" function is exactly Functions Step 3's skill.
- **Coordinate geometry** — tangent/normal equations use $y-y_1=m(x-x_1)$ directly, and the normal's gradient uses the perpendicular condition $m_1m_2=-1$ verbatim.
- **Quadratics** — $\dfrac{dy}{dx}=0$ for a cubic gives a quadratic to solve; "increasing/decreasing" regions come from a quadratic inequality; the discriminant even tells you whether a cubic has any stationary points at all.

---

## Concept breakdown — smallest step first

### Step 1 — The gradient of a curve, informally, as a limit

A straight line has one fixed gradient everywhere; a curve's gradient **changes** from point to point, so "the gradient of the curve at a point" needs a careful definition. The idea: pick a point on the curve, then a second point nearby, draw the **chord** joining them, and compute that chord's gradient. As the second point slides closer and closer to the first, the chord's gradient settles down (converges) to a fixed number — that number **is** the gradient of the curve at that point. You are not expected to prove this rigorously — just to understand the picture.

**Worked illustration (the syllabus's own example):** for $y=x^3$, consider the chord joining the points with $x$-coordinates $2$ and $2+h$.
$$\text{gradient of chord}=\frac{f(2+h)-f(2)}{h}=\frac{(2+h)^3-8}{h}=\frac{8+12h+6h^2+h^3-8}{h}=\frac{12h+6h^2+h^3}{h}=12+6h+h^2$$
As $h\to0$ (the second point slides onto the first), this gradient $\to12$. *(Check against the power rule, Step 3: $\frac{dy}{dx}=3x^2$, which at $x=2$ gives $3(4)=12$ ✓ — the informal limit process and the power rule agree, as they must.)*

<figure class="graph" id="fig-di-secant">
<svg viewBox="0 0 570 420" width="100%" role="img" aria-label="The curve y equals x squared with the point P(1, 1) and three dashed chords from P to points further along the curve, with gradients 4, 3 and 2.5. As the second point moves towards P the chord gradient falls towards 2, the gradient of the solid tangent at P.">
<g class="panel" data-frame="-0.5 4 -1 10 60 40 450 330">
<path class="axis" d="M60 340H510"/>
<path class="axis" d="M110 370V40"/>
<path class="axis-head" d="M517 340L507 335.5L507 344.5Z"/>
<path class="axis-head" d="M110 33L105.5 43L114.5 43Z"/>
<text class="label label-sm" x="514" y="360" text-anchor="end">x</text>
<text class="label label-sm" x="120" y="44">y</text>
<path class="tick" d="M210 336.5V343.5"/>
<text class="tick-num" x="210" y="358" text-anchor="middle">1</text>
<path class="tick" d="M310 336.5V343.5"/>
<text class="tick-num" x="310" y="358" text-anchor="middle">2</text>
<path class="tick" d="M410 336.5V343.5"/>
<text class="tick-num" x="410" y="358" text-anchor="middle">3</text>
<path class="tick" d="M106.5 310H113.5"/>
<text class="tick-num" x="99" y="314" text-anchor="end">1</text>
<path class="tick" d="M106.5 220H113.5"/>
<text class="tick-num" x="99" y="224" text-anchor="end">4</text>
<path class="tick" d="M106.5 70H113.5"/>
<text class="tick-num" x="99" y="74" text-anchor="end">9</text>
<text class="tick-num" x="102" y="357" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M110 340Q265 340 420 51.7"/>
<path class="curve-3" data-fn="line:4,-3" d="M160 370L161.2 368.6L162.3 367.2L163.5 365.8L164.7 364.4L165.8 363L167 361.6L168.2 360.2L169.3 358.8L170.5 357.4L171.7 356L172.8 354.6L174 353.2L175.2 351.8L176.3 350.4L177.5 349L178.7 347.6L179.8 346.2L181 344.8L182.2 343.4L183.3 342L184.5 340.6L185.7 339.2L186.8 337.8L188 336.4L189.2 335L190.3 333.6L191.5 332.2L192.7 330.8L193.8 329.4L195 328L196.2 326.6L197.3 325.2L198.5 323.8L199.7 322.4L200.8 321L202 319.6L203.2 318.2L204.3 316.8L205.5 315.4L206.7 314L207.8 312.6L209 311.2L210.2 309.8L211.3 308.4L212.5 307L213.7 305.6L214.8 304.2L216 302.8L217.2 301.4L218.3 300L219.5 298.6L220.7 297.2L221.8 295.8L223 294.4L224.2 293L225.3 291.6L226.5 290.2L227.7 288.8L228.8 287.4L230 286L231.2 284.6L232.3 283.2L233.5 281.8L234.7 280.4L235.8 279L237 277.6L238.2 276.2L239.3 274.8L240.5 273.4L241.7 272L242.8 270.6L244 269.2L245.2 267.8L246.3 266.4L247.5 265L248.7 263.6L249.8 262.2L251 260.8L252.2 259.4L253.3 258L254.5 256.6L255.7 255.2L256.8 253.8L258 252.4L259.2 251L260.3 249.6L261.5 248.2L262.7 246.8L263.8 245.4L265 244L266.2 242.6L267.3 241.2L268.5 239.8L269.7 238.4L270.8 237L272 235.6L273.2 234.2L274.3 232.8L275.5 231.4L276.7 230L277.8 228.6L279 227.2L280.2 225.8L281.3 224.4L282.5 223L283.7 221.6L284.8 220.2L286 218.8L287.2 217.4L288.3 216L289.5 214.6L290.7 213.2L291.8 211.8L293 210.4L294.2 209L295.3 207.6L296.5 206.2L297.7 204.8L298.8 203.4L300 202L301.2 200.6L302.3 199.2L303.5 197.8L304.7 196.4L305.8 195L307 193.6L308.2 192.2L309.3 190.8L310.5 189.4L311.7 188L312.8 186.6L314 185.2L315.2 183.8L316.3 182.4L317.5 181L318.7 179.6L319.8 178.2L321 176.8L322.2 175.4L323.3 174L324.5 172.6L325.7 171.2L326.8 169.8L328 168.4L329.2 167L330.3 165.6L331.5 164.2L332.7 162.8L333.8 161.4L335 160L336.2 158.6L337.3 157.2L338.5 155.8L339.7 154.4L340.8 153L342 151.6L343.2 150.2L344.3 148.8L345.5 147.4L346.7 146L347.8 144.6L349 143.2L350.2 141.8L351.3 140.4L352.5 139L353.7 137.6L354.8 136.2L356 134.8L357.2 133.4L358.3 132L359.5 130.6L360.7 129.2L361.8 127.8L363 126.4L364.2 125L365.3 123.6L366.5 122.2L367.7 120.8L368.8 119.4L370 118L371.2 116.6L372.3 115.2L373.5 113.8L374.7 112.4L375.8 111L377 109.6L378.2 108.2L379.3 106.8L380.5 105.4L381.7 104L382.8 102.6L384 101.2L385.2 99.8L386.3 98.4L387.5 97L388.7 95.6L389.8 94.2L391 92.8L392.2 91.4L393.3 90L394.5 88.6L395.7 87.2L396.8 85.8L398 84.4L399.2 83L400.3 81.6L401.5 80.2L402.7 78.8L403.8 77.4L405 76L406.2 74.6L407.3 73.2L408.5 71.8L409.7 70.4L410.8 69L412 67.6L413.2 66.2L414.3 64.8L415.5 63.4L416.7 62L417.8 60.6L419 59.2L420.2 57.8L421.3 56.4L422.5 55L423.7 53.6L424.8 52.2L426 50.8L427.2 49.4L428.3 48L429.5 46.6L430.7 45.2L431.8 43.8L433 42.4L434.2 41L435 40"/>
<path class="curve-3" data-fn="line:3,-2" d="M160 355L161 354.1L161.9 353.3L162.9 352.4L163.8 351.6L164.8 350.7L165.8 349.8L166.7 349L167.7 348.1L168.6 347.2L169.6 346.4L170.5 345.5L171.5 344.6L172.5 343.8L173.4 342.9L174.4 342.1L175.3 341.2L176.3 340.3L177.2 339.5L178.2 338.6L179.2 337.8L180.1 336.9L181.1 336L182 335.2L183 334.3L184 333.4L184.9 332.6L185.9 331.7L186.8 330.9L187.8 330L188.8 329.1L189.7 328.3L190.7 327.4L191.6 326.5L192.6 325.7L193.5 324.8L194.5 323.9L195.5 323.1L196.4 322.2L197.4 321.4L198.3 320.5L199.3 319.6L200.2 318.8L201.2 317.9L202.2 317L203.1 316.2L204.1 315.3L205 314.5L206 313.6L207 312.7L207.9 311.9L208.9 311L209.8 310.1L210.8 309.3L211.8 308.4L212.7 307.6L213.7 306.7L214.6 305.8L215.6 305L216.5 304.1L217.5 303.2L218.5 302.4L219.4 301.5L220.4 300.7L221.3 299.8L222.3 298.9L223.2 298.1L224.2 297.2L225.2 296.4L226.1 295.5L227.1 294.6L228 293.8L229 292.9L230 292L230.9 291.2L231.9 290.3L232.8 289.5L233.8 288.6L234.8 287.7L235.7 286.9L236.7 286L237.6 285.1L238.6 284.3L239.5 283.4L240.5 282.6L241.5 281.7L242.4 280.8L243.4 280L244.3 279.1L245.3 278.2L246.2 277.4L247.2 276.5L248.2 275.6L249.1 274.8L250.1 273.9L251 273.1L252 272.2L253 271.3L253.9 270.5L254.9 269.6L255.8 268.8L256.8 267.9L257.8 267L258.7 266.2L259.7 265.3L260.6 264.4L261.6 263.6L262.5 262.7L263.5 261.9L264.5 261L265.4 260.1L266.4 259.3L267.3 258.4L268.3 257.5L269.2 256.7L270.2 255.8L271.2 254.9L272.1 254.1L273.1 253.2L274 252.4L275 251.5L276 250.6L276.9 249.8L277.9 248.9L278.8 248.1L279.8 247.2L280.8 246.3L281.7 245.5L282.7 244.6L283.6 243.7L284.6 242.9L285.5 242L286.5 241.1L287.5 240.3L288.4 239.4L289.4 238.6L290.3 237.7L291.3 236.8L292.2 236L293.2 235.1L294.2 234.3L295.1 233.4L296.1 232.5L297 231.7L298 230.8L299 229.9L299.9 229.1L300.9 228.2L301.8 227.3L302.8 226.5L303.8 225.6L304.7 224.8L305.7 223.9L306.6 223L307.6 222.2L308.5 221.3L309.5 220.5L310.5 219.6L311.4 218.7L312.4 217.9L313.3 217L314.3 216.1L315.2 215.3L316.2 214.4L317.2 213.6L318.1 212.7L319.1 211.8L320 211L321 210.1L322 209.2L322.9 208.4L323.9 207.5L324.8 206.7L325.8 205.8L326.8 204.9L327.7 204.1L328.7 203.2L329.6 202.3L330.6 201.5L331.5 200.6L332.5 199.8L333.5 198.9L334.4 198L335.4 197.2L336.3 196.3L337.3 195.4L338.2 194.6L339.2 193.7L340.2 192.8L341.1 192L342.1 191.1L343 190.3L344 189.4L345 188.5L345.9 187.7L346.9 186.8L347.8 186L348.8 185.1L349.8 184.2L350.7 183.4L351.7 182.5L352.6 181.6L353.6 180.8L354.5 179.9L355.5 179L356.5 178.2L357.4 177.3L358.4 176.5L359.3 175.6L360.3 174.7L361.2 173.9L362.2 173L363.2 172.1L364.1 171.3L365.1 170.4L366 169.6L367 168.7L368 167.8L368.9 167L369.9 166.1L370.8 165.3L371.8 164.4L372.8 163.5L373.7 162.7L374.7 161.8L375.6 160.9L376.6 160.1L377.5 159.2L378.5 158.4L379.5 157.5L380.4 156.6L381.4 155.8L382.3 154.9L383.3 154L384.2 153.2L385.2 152.3L386.2 151.5L387.1 150.6L388.1 149.7L389 148.9L390 148"/>
<path class="curve-3" data-fn="line:2.5,-1.5" d="M160 347.5L160.8 346.9L161.5 346.4L162.2 345.8L163 345.2L163.8 344.7L164.5 344.1L165.2 343.6L166 343L166.8 342.4L167.5 341.9L168.2 341.3L169 340.8L169.8 340.2L170.5 339.6L171.2 339.1L172 338.5L172.8 337.9L173.5 337.4L174.2 336.8L175 336.2L175.8 335.7L176.5 335.1L177.2 334.6L178 334L178.8 333.4L179.5 332.9L180.2 332.3L181 331.8L181.8 331.2L182.5 330.6L183.2 330.1L184 329.5L184.8 328.9L185.5 328.4L186.2 327.8L187 327.2L187.8 326.7L188.5 326.1L189.2 325.6L190 325L190.8 324.4L191.5 323.9L192.2 323.3L193 322.8L193.8 322.2L194.5 321.6L195.2 321.1L196 320.5L196.8 319.9L197.5 319.4L198.2 318.8L199 318.2L199.8 317.7L200.5 317.1L201.2 316.6L202 316L202.8 315.4L203.5 314.9L204.2 314.3L205 313.8L205.8 313.2L206.5 312.6L207.2 312.1L208 311.5L208.7 310.9L209.5 310.4L210.2 309.8L211 309.2L211.8 308.7L212.5 308.1L213.2 307.6L214 307L214.7 306.4L215.5 305.9L216.2 305.3L217 304.8L217.8 304.2L218.5 303.6L219.2 303.1L220 302.5L220.8 301.9L221.5 301.4L222.2 300.8L223 300.2L223.7 299.7L224.5 299.1L225.2 298.6L226 298L226.8 297.4L227.5 296.9L228.2 296.3L229 295.8L229.7 295.2L230.5 294.6L231.2 294.1L232 293.5L232.8 292.9L233.5 292.4L234.2 291.8L235 291.2L235.8 290.7L236.5 290.1L237.2 289.6L238 289L238.8 288.4L239.5 287.9L240.2 287.3L241 286.8L241.7 286.2L242.5 285.6L243.2 285.1L244 284.5L244.8 283.9L245.5 283.4L246.2 282.8L247 282.2L247.8 281.7L248.5 281.1L249.2 280.6L250 280L250.8 279.4L251.5 278.9L252.2 278.3L253 277.8L253.8 277.2L254.5 276.6L255.2 276.1L256 275.5L256.8 274.9L257.5 274.4L258.2 273.8L259 273.2L259.8 272.7L260.5 272.1L261.2 271.6L262 271L262.8 270.4L263.5 269.9L264.2 269.3L265 268.8L265.8 268.2L266.5 267.6L267.2 267.1L268 266.5L268.8 265.9L269.5 265.4L270.2 264.8L271 264.2L271.8 263.7L272.5 263.1L273.2 262.6L274 262L274.8 261.4L275.5 260.9L276.2 260.3L277 259.8L277.8 259.2L278.5 258.6L279.2 258.1L280 257.5L280.8 256.9L281.5 256.4L282.2 255.8L283 255.2L283.8 254.7L284.5 254.1L285.2 253.6L286 253L286.8 252.4L287.5 251.9L288.2 251.3L289 250.8L289.8 250.2L290.5 249.6L291.2 249.1L292 248.5L292.8 247.9L293.5 247.4L294.3 246.8L295 246.2L295.8 245.7L296.5 245.1L297.2 244.6L298 244L298.7 243.4L299.5 242.9L300.2 242.3L301 241.8L301.8 241.2L302.5 240.6L303.2 240.1L304 239.5L304.8 238.9L305.5 238.4L306.2 237.8L307 237.3L307.8 236.7L308.5 236.1L309.2 235.6L310 235L310.8 234.4L311.5 233.9L312.2 233.3L313 232.7L313.7 232.2L314.5 231.6L315.2 231.1L316 230.5L316.7 229.9L317.5 229.4L318.2 228.8L319 228.2L319.8 227.7L320.5 227.1L321.2 226.6L322 226L322.8 225.4L323.5 224.9L324.2 224.3L325 223.8L325.8 223.2L326.5 222.6L327.2 222.1L328 221.5L328.8 220.9L329.5 220.4L330.2 219.8L331 219.2L331.7 218.7L332.5 218.1L333.2 217.6L334 217L334.8 216.4L335.5 215.9L336.2 215.3L337 214.8L337.8 214.2L338.5 213.6L339.2 213.1L340 212.5"/>
<path class="curve-2" data-fn="line:2,-1" d="M130 358L130.9 357.5L131.8 356.9L132.8 356.4L133.7 355.8L134.6 355.2L135.5 354.7L136.4 354.2L137.3 353.6L138.2 353.1L139.2 352.5L140.1 351.9L141 351.4L141.9 350.8L142.8 350.3L143.8 349.8L144.7 349.2L145.6 348.7L146.5 348.1L147.4 347.6L148.3 347L149.2 346.4L150.2 345.9L151.1 345.4L152 344.8L152.9 344.2L153.8 343.7L154.8 343.2L155.7 342.6L156.6 342.1L157.5 341.5L158.4 340.9L159.3 340.4L160.2 339.9L161.2 339.3L162.1 338.8L163 338.2L163.9 337.6L164.8 337.1L165.8 336.5L166.7 336L167.6 335.4L168.5 334.9L169.4 334.4L170.3 333.8L171.2 333.2L172.2 332.7L173.1 332.1L174 331.6L174.9 331.1L175.8 330.5L176.8 329.9L177.7 329.4L178.6 328.9L179.5 328.3L180.4 327.8L181.3 327.2L182.2 326.6L183.2 326.1L184.1 325.6L185 325L185.9 324.5L186.8 323.9L187.8 323.4L188.7 322.8L189.6 322.2L190.5 321.7L191.4 321.1L192.3 320.6L193.2 320.1L194.2 319.5L195.1 318.9L196 318.4L196.9 317.8L197.8 317.3L198.8 316.8L199.7 316.2L200.6 315.6L201.5 315.1L202.4 314.6L203.3 314L204.2 313.4L205.2 312.9L206.1 312.4L207 311.8L207.9 311.3L208.8 310.7L209.7 310.2L210.7 309.6L211.6 309.1L212.5 308.5L213.4 307.9L214.3 307.4L215.2 306.8L216.2 306.3L217.1 305.8L218 305.2L218.9 304.7L219.8 304.1L220.8 303.6L221.7 303L222.6 302.4L223.5 301.9L224.4 301.3L225.3 300.8L226.2 300.2L227.2 299.7L228.1 299.1L229 298.6L229.9 298.1L230.8 297.5L231.7 297L232.7 296.4L233.6 295.9L234.5 295.3L235.4 294.8L236.3 294.2L237.2 293.6L238.2 293.1L239.1 292.5L240 292L240.9 291.5L241.8 290.9L242.8 290.4L243.7 289.8L244.6 289.2L245.5 288.7L246.4 288.1L247.3 287.6L248.2 287L249.2 286.5L250.1 286L251 285.4L251.9 284.9L252.8 284.3L253.8 283.8L254.7 283.2L255.6 282.7L256.5 282.1L257.4 281.6L258.3 281L259.2 280.4L260.2 279.9L261.1 279.4L262 278.8L262.9 278.2L263.8 277.7L264.8 277.1L265.7 276.6L266.6 276.1L267.5 275.5L268.4 275L269.3 274.4L270.2 273.9L271.2 273.3L272.1 272.8L273 272.2L273.9 271.6L274.8 271.1L275.8 270.6L276.7 270L277.6 269.4L278.5 268.9L279.4 268.4L280.3 267.8L281.2 267.2L282.2 266.7L283.1 266.2L284 265.6L284.9 265.1L285.8 264.5L286.8 264L287.7 263.4L288.6 262.9L289.5 262.3L290.4 261.8L291.3 261.2L292.2 260.6L293.2 260.1L294.1 259.5L295 259L295.9 258.5L296.8 257.9L297.7 257.4L298.7 256.8L299.6 256.2L300.5 255.7L301.4 255.2L302.3 254.6L303.2 254.1L304.2 253.5L305.1 253L306 252.4L306.9 251.9L307.8 251.3L308.8 250.8L309.7 250.2L310.6 249.7L311.5 249.1L312.4 248.5L313.3 248L314.2 247.5L315.2 246.9L316.1 246.4L317 245.8L317.9 245.2L318.8 244.7L319.8 244.2L320.7 243.6L321.6 243.1L322.5 242.5L323.4 242L324.3 241.4L325.2 240.8L326.2 240.3L327.1 239.8L328 239.2L328.9 238.7L329.8 238.1L330.8 237.6L331.7 237L332.6 236.5L333.5 235.9L334.4 235.3L335.3 234.8L336.2 234.3L337.2 233.7L338.1 233.2L339 232.6L339.9 232L340.8 231.5L341.8 230.9L342.7 230.4L343.6 229.8L344.5 229.3L345.4 228.8L346.3 228.2L347.2 227.6L348.2 227.1L349.1 226.6L350 226"/>
<circle class="point-key" data-id="P" cx="210" cy="310" r="4.6"/>
<circle class="point" data-id="Q1" cx="410" cy="70" r="4.6"/>
<circle class="point" data-id="Q2" cx="310" cy="220" r="4.6"/>
<circle class="point" data-id="Q3" cx="260" cy="272.5" r="4.6"/>
<text class="label label-sm" x="418" y="74" text-anchor="start">gradient 4</text>
<text class="label label-sm" x="318" y="234" text-anchor="start">gradient 3</text>
<text class="label label-sm" x="270" y="294.5" text-anchor="start">gradient 2.5</text>
<text class="label label-sm label-work" x="358" y="256" text-anchor="start">tangent: gradient 2</text>
<text class="label label-sm" x="202" y="328" text-anchor="end">P(1, 1)</text>
</g>
</svg>
<figcaption><strong>The tangent gradient is the limit of chord gradients.</strong> From P(1, 1) to (1 + h, (1 + h)²) the gradient is ((1 + h)² − 1)/h = 2 + h: 4, 3, 2.5 for h = 2, 1, 0.5. As h → 0 it tends to 2 = 2x at x = 1.</figcaption>
</figure>

### Step 2 — Notation

| Notation | Meaning |
|---|---|
| $\dfrac{dy}{dx}$ or $f'(x)$ | the first derivative — the gradient function |
| $\dfrac{d^2y}{dx^2}$ or $f''(x)$ | the second derivative — differentiate $\dfrac{dy}{dx}$ again |

### Step 3 — The power rule (for **any** rational $n$ — not just positive integers)

$$\frac{d}{dx}(x^n)=nx^{n-1}$$

This works for negative and fractional $n$ too, which is why the **first move** in almost any differentiation question is to rewrite roots and reciprocals as powers:
$$\sqrt x = x^{1/2} \qquad \frac{1}{x^2}=x^{-2} \qquad \frac{1}{\sqrt x}=x^{-1/2} \qquad \sqrt[3]{x^2}=x^{2/3}$$
Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ "as they are," without first rewriting them as powers, is the single most common blocker in this topic.

### Step 4 — Scalar multiple, sum, and difference rules

Differentiate **term by term**: multiply each term's coefficient by its power, then reduce the power by $1$ — constants (with no $x$) simply disappear, since their derivative is $0$.
$$\frac{d}{dx}[kf(x)]=k f'(x) \qquad\qquad \frac{d}{dx}[f(x)\pm g(x)]=f'(x)\pm g'(x)$$

### Step 5 — The chain rule (differentiating composite functions)

If $y$ is a function of $u$, and $u$ is a function of $x$ (i.e. $y=f(g(x))$ — exactly [Functions](02-Functions.md)'s composite function idea):
$$\frac{dy}{dx}=\frac{dy}{du}\times\frac{du}{dx}$$

**Method:**
1. Spot the "inner" function (call it $u$) — usually what's inside a bracket, under a root, or in a denominator.
2. Rewrite $y$ in terms of $u$, and differentiate to get $\dfrac{dy}{du}$.
3. Differentiate $u$ with respect to $x$ to get $\dfrac{du}{dx}$.
4. Multiply the two together, then substitute $u$ back in terms of $x$.

**Worked illustration (syllabus's own example):** find $\dfrac{dy}{dx}$ given $y=\sqrt{2x^3+5}$. Let $u=2x^3+5$, so $y=u^{1/2}$.
$$\frac{dy}{du}=\frac12u^{-1/2} \qquad \frac{du}{dx}=6x^2$$
$$\frac{dy}{dx}=\frac12u^{-1/2}\times6x^2=\frac{6x^2}{2\sqrt u}=\frac{3x^2}{\sqrt{2x^3+5}}$$

<figure class="graph" id="fig-di-chain">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="The graph of y equals (2x minus 1) cubed. It passes through (1, 1) where the solid tangent has gradient 6, and flattens momentarily at (one half, 0), where the gradient is 0 but the curve keeps rising on both sides.">
<g class="panel" data-frame="-0.2 1.3 -2 2.5 60 40 440 320">
<path class="axis" d="M60 217.8H500"/>
<path class="axis" d="M118.7 360V40"/>
<path class="axis-head" d="M507 217.8L497 213.3L497 222.3Z"/>
<path class="axis-head" d="M118.7 33L114.2 43L123.2 43Z"/>
<text class="label label-sm" x="504" y="237.8" text-anchor="end">x</text>
<text class="label label-sm" x="128.7" y="44">y</text>
<path class="tick" d="M412 214.3V221.3"/>
<text class="tick-num" x="412" y="235.8" text-anchor="middle">1</text>
<path class="tick" d="M115.2 146.7H122.2"/>
<text class="tick-num" x="107.7" y="150.7" text-anchor="end">1</text>
<text class="tick-num" x="110.7" y="234.8" text-anchor="end">0</text>
<path class="guide" d="M265.3 217.8L265.3 360"/>
<path class="curve" data-fn="poly:8,-12,6,-1" d="M80.5 360L82 356.7L83.8 352.5L85.7 348.5L87.5 344.5L89.3 340.7L91.2 336.9L93 333.1L94.8 329.5L96.7 325.9L98.5 322.4L100.3 319L102.2 315.7L104 312.4L105.8 309.2L107.7 306.1L109.5 303.1L111.3 300.1L113.2 297.2L115 294.4L116.8 291.6L118.7 288.9L120.5 286.3L122.3 283.7L124.2 281.2L126 278.7L127.8 276.4L129.7 274.1L131.5 271.8L133.3 269.6L135.2 267.5L137 265.4L138.8 263.4L140.7 261.4L142.5 259.6L144.3 257.7L146.2 255.9L148 254.2L149.8 252.5L151.7 250.9L153.5 249.3L155.3 247.8L157.2 246.3L159 244.9L160.8 243.5L162.7 242.2L164.5 240.9L166.3 239.6L168.2 238.5L170 237.3L171.8 236.2L173.7 235.1L175.5 234.1L177.3 233.1L179.2 232.2L181 231.3L182.8 230.4L184.7 229.6L186.5 228.8L188.3 228.1L190.2 227.4L192 226.7L193.8 226L195.7 225.4L197.5 224.8L199.3 224.3L201.2 223.7L203 223.2L204.8 222.8L206.7 222.3L208.5 221.9L210.3 221.5L212.2 221.2L214 220.8L215.8 220.5L217.7 220.2L219.5 219.9L221.3 219.7L223.2 219.5L225 219.3L226.8 219.1L228.7 218.9L230.5 218.7L232.3 218.6L234.2 218.5L236 218.3L237.8 218.2L239.7 218.2L241.5 218.1L243.3 218L245.2 218L247 217.9L248.8 217.9L250.7 217.8L252.5 217.8L254.3 217.8L256.2 217.8L258 217.8L259.8 217.8L261.7 217.8L263.5 217.8L265.3 217.8L267.2 217.8L269 217.8L270.8 217.8L272.7 217.8L274.5 217.8L276.3 217.7L278.2 217.7L280 217.7L281.8 217.7L283.7 217.6L285.5 217.6L287.3 217.5L289.2 217.5L291 217.4L292.8 217.3L294.7 217.2L296.5 217.1L298.3 217L300.2 216.8L302 216.7L303.8 216.5L305.7 216.3L307.5 216.1L309.3 215.9L311.2 215.6L313 215.3L314.8 215L316.7 214.7L318.5 214.4L320.3 214L322.2 213.6L324 213.2L325.8 212.8L327.7 212.3L329.5 211.8L331.3 211.3L333.2 210.7L335 210.2L336.8 209.5L338.7 208.9L340.5 208.2L342.3 207.5L344.2 206.7L346 205.9L347.8 205.1L349.7 204.3L351.5 203.4L353.3 202.4L355.2 201.4L357 200.4L358.8 199.4L360.7 198.2L362.5 197.1L364.3 195.9L366.2 194.7L368 193.4L369.8 192.1L371.7 190.7L373.5 189.3L375.3 187.8L377.2 186.3L379 184.7L380.8 183L382.7 181.4L384.5 179.6L386.3 177.8L388.2 176L390 174.1L391.8 172.2L393.7 170.1L395.5 168.1L397.3 165.9L399.2 163.7L401 161.5L402.8 159.2L404.7 156.8L406.5 154.4L408.3 151.9L410.2 149.3L412 146.7L413.8 144L415.7 141.2L417.5 138.4L419.3 135.5L421.2 132.5L423 129.4L424.8 126.3L426.7 123.1L428.5 119.9L430.3 116.5L432.2 113.1L434 109.6L435.8 106.1L437.7 102.4L439.5 98.7L441.3 94.9L443.2 91L445 87.1L446.8 83L448.7 78.9L450.5 74.7L452.3 70.4L454.2 66L456 61.5L457.8 57L459.7 52.4L461.5 47.6L463.3 42.8L464.4 40"/>
<path class="curve-2" data-fn="line:6,-5" d="M294.7 317.3L295.4 316.3L296.1 315.2L296.9 314.1L297.6 313.1L298.3 312L299.1 310.9L299.8 309.9L300.5 308.8L301.3 307.7L302 306.7L302.7 305.6L303.5 304.5L304.2 303.5L304.9 302.4L305.7 301.3L306.4 300.3L307.1 299.2L307.9 298.1L308.6 297.1L309.3 296L310.1 294.9L310.8 293.9L311.5 292.8L312.3 291.7L313 290.7L313.7 289.6L314.5 288.5L315.2 287.5L315.9 286.4L316.7 285.3L317.4 284.3L318.1 283.2L318.9 282.1L319.6 281.1L320.3 280L321.1 278.9L321.8 277.9L322.5 276.8L323.3 275.7L324 274.7L324.7 273.6L325.5 272.5L326.2 271.5L326.9 270.4L327.7 269.3L328.4 268.3L329.1 267.2L329.9 266.1L330.6 265.1L331.3 264L332.1 262.9L332.8 261.9L333.5 260.8L334.3 259.7L335 258.7L335.7 257.6L336.5 256.5L337.2 255.5L337.9 254.4L338.7 253.3L339.4 252.3L340.1 251.2L340.9 250.1L341.6 249.1L342.3 248L343.1 246.9L343.8 245.9L344.5 244.8L345.3 243.7L346 242.7L346.7 241.6L347.5 240.5L348.2 239.5L348.9 238.4L349.7 237.3L350.4 236.3L351.1 235.2L351.9 234.1L352.6 233.1L353.3 232L354.1 230.9L354.8 229.9L355.5 228.8L356.3 227.7L357 226.7L357.7 225.6L358.5 224.5L359.2 223.5L359.9 222.4L360.7 221.3L361.4 220.3L362.1 219.2L362.9 218.1L363.6 217.1L364.3 216L365.1 214.9L365.8 213.9L366.5 212.8L367.3 211.7L368 210.7L368.7 209.6L369.5 208.5L370.2 207.5L370.9 206.4L371.7 205.3L372.4 204.3L373.1 203.2L373.9 202.1L374.6 201.1L375.3 200L376.1 198.9L376.8 197.9L377.5 196.8L378.3 195.7L379 194.7L379.7 193.6L380.5 192.5L381.2 191.5L381.9 190.4L382.7 189.3L383.4 188.3L384.1 187.2L384.9 186.1L385.6 185.1L386.3 184L387.1 182.9L387.8 181.9L388.5 180.8L389.3 179.7L390 178.7L390.7 177.6L391.5 176.5L392.2 175.5L392.9 174.4L393.7 173.3L394.4 172.3L395.1 171.2L395.9 170.1L396.6 169.1L397.3 168L398.1 166.9L398.8 165.9L399.5 164.8L400.3 163.7L401 162.7L401.7 161.6L402.5 160.5L403.2 159.5L403.9 158.4L404.7 157.3L405.4 156.3L406.1 155.2L406.9 154.1L407.6 153.1L408.3 152L409.1 150.9L409.8 149.9L410.5 148.8L411.3 147.7L412 146.7L412.7 145.6L413.5 144.5L414.2 143.5L414.9 142.4L415.7 141.3L416.4 140.3L417.1 139.2L417.9 138.1L418.6 137.1L419.3 136L420.1 134.9L420.8 133.9L421.5 132.8L422.3 131.7L423 130.7L423.7 129.6L424.5 128.5L425.2 127.5L425.9 126.4L426.7 125.3L427.4 124.3L428.1 123.2L428.9 122.1L429.6 121.1L430.3 120L431.1 118.9L431.8 117.9L432.5 116.8L433.3 115.7L434 114.7L434.7 113.6L435.5 112.5L436.2 111.5L436.9 110.4L437.7 109.3L438.4 108.3L439.1 107.2L439.9 106.1L440.6 105.1L441.3 104L442.1 102.9L442.8 101.9L443.5 100.8L444.3 99.7L445 98.7L445.7 97.6L446.5 96.5L447.2 95.5L447.9 94.4L448.7 93.3L449.4 92.3L450.1 91.2L450.9 90.1L451.6 89.1L452.3 88L453.1 86.9L453.8 85.9L454.5 84.8L455.3 83.7L456 82.7L456.7 81.6L457.5 80.5L458.2 79.5L458.9 78.4L459.7 77.3L460.4 76.3L461.1 75.2L461.9 74.1L462.6 73.1L463.3 72L464.1 70.9L464.8 69.9L465.5 68.8L466.3 67.7L467 66.7L467.7 65.6L468.5 64.5L469.2 63.5L469.9 62.4L470.7 61.3"/>
<circle class="point" data-id="P" cx="412" cy="146.7" r="4.6"/>
<circle class="point-key" data-id="flat" cx="265.3" cy="217.8" r="4.6"/>
<text class="label label-sm" x="420" y="164.7" text-anchor="start">(1, 1)</text>
<text class="label label-sm label-work" x="280" y="75.6" text-anchor="start">gradient 6 at x = 1</text>
<text class="label label-sm" x="255.3" y="235.8" text-anchor="end">(½, 0): gradient 0</text>
</g>
</svg>
<figcaption><strong>Chain rule: dy/dx = 3(2x − 1)² × 2 = 6(2x − 1)².</strong> At x = 1 this is 6, matching the tangent y = 6x − 5. At x = ½ it is 0, yet the curve is increasing either side: a stationary point is not always a maximum or minimum.</figcaption>
</figure>

### Step 6 — Tangents and normals

Once you have $\dfrac{dy}{dx}$ at a specific point $(x_1,y_1)$, call that value $m$ — this is now an ordinary [Coordinate Geometry](03-Coordinate-Geometry.md) problem:
- **Tangent** (touches the curve, same gradient as the curve at that point): $y-y_1=m(x-x_1)$.
- **Normal** (perpendicular to the tangent at that point): gradient $-\dfrac1m$ (Coordinate Geometry's perpendicular rule), so $y-y_1=-\dfrac1m(x-x_1)$.

<figure class="graph" id="fig-di-tangent-normal">
<svg viewBox="0 0 480 440" width="100%" role="img" aria-label="The curve y equals x squared minus 4x plus 5 with the point P(3, 2). The solid tangent has gradient 2 and meets the x-axis at (2, 0); the dashed normal has gradient minus one half and meets the x-axis at (7, 0). Both axes use the same scale, so the tangent and normal visibly cross at right angles.">
<g class="panel" data-frame="-1 8 -2 7 60 30 360 360">
<path class="axis" d="M60 310H420"/>
<path class="axis" d="M100 390V30"/>
<path class="axis-head" d="M427 310L417 305.5L417 314.5Z"/>
<path class="axis-head" d="M100 23L95.5 33L104.5 33Z"/>
<text class="label label-sm" x="424" y="330" text-anchor="end">x</text>
<text class="label label-sm" x="110" y="34">y</text>
<path class="tick" d="M220 306.5V313.5"/>
<text class="tick-num" x="220" y="328" text-anchor="middle">3</text>
<path class="tick" d="M96.5 230H103.5"/>
<text class="tick-num" x="89" y="234" text-anchor="end">2</text>
<path class="tick" d="M96.5 110H103.5"/>
<text class="tick-num" x="89" y="114" text-anchor="end">5</text>
<text class="tick-num" x="92" y="327" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-4,5" d="M82 30Q175 485.6 268 76.4"/>
<path class="curve-2" data-fn="line:2,-4" d="M148 374L148.5 373L149 372L149.5 371L150 370L150.5 369L151 368L151.5 367L152 366L152.5 365L153 364L153.5 363L154 362L154.5 361L155 360L155.5 359L156 358L156.5 357L157 356L157.5 355L158 354L158.5 353L159 352L159.5 351L160 350L160.5 349L161 348L161.5 347L162 346L162.5 345L163 344L163.5 343L164 342L164.5 341L165 340L165.5 339L166 338L166.5 337L167 336L167.5 335L168 334L168.5 333L169 332L169.5 331L170 330L170.5 329L171 328L171.5 327L172 326L172.5 325L173 324L173.5 323L174 322L174.5 321L175 320L175.5 319L176 318L176.5 317L177 316L177.5 315L178 314L178.5 313L179 312L179.5 311L180 310L180.5 309L181 308L181.5 307L182 306L182.5 305L183 304L183.5 303L184 302L184.5 301L185 300L185.5 299L186 298L186.5 297L187 296L187.5 295L188 294L188.5 293L189 292L189.5 291L190 290L190.5 289L191 288L191.5 287L192 286L192.5 285L193 284L193.5 283L194 282L194.5 281L195 280L195.5 279L196 278L196.5 277L197 276L197.5 275L198 274L198.5 273L199 272L199.5 271L200 270L200.5 269L201 268L201.5 267L202 266L202.5 265L203 264L203.5 263L204 262L204.5 261L205 260L205.5 259L206 258L206.5 257L207 256L207.5 255L208 254L208.5 253L209 252L209.5 251L210 250L210.5 249L211 248L211.5 247L212 246L212.5 245L213 244L213.5 243L214 242L214.5 241L215 240L215.5 239L216 238L216.5 237L217 236L217.5 235L218 234L218.5 233L219 232L219.5 231L220 230L220.5 229L221 228L221.5 227L222 226L222.5 225L223 224L223.5 223L224 222L224.5 221L225 220L225.5 219L226 218L226.5 217L227 216L227.5 215L228 214L228.5 213L229 212L229.5 211L230 210L230.5 209L231 208L231.5 207L232 206L232.5 205L233 204L233.5 203L234 202L234.5 201L235 200L235.5 199L236 198L236.5 197L237 196L237.5 195L238 194L238.5 193L239 192L239.5 191L240 190L240.5 189L241 188L241.5 187L242 186L242.5 185L243 184L243.5 183L244 182L244.5 181L245 180L245.5 179L246 178L246.5 177L247 176L247.5 175L248 174L248.5 173L249 172L249.5 171L250 170L250.5 169L251 168L251.5 167L252 166L252.5 165L253 164L253.5 163L254 162L254.5 161L255 160L255.5 159L256 158L256.5 157L257 156L257.5 155L258 154L258.5 153L259 152L259.5 151L260 150L260.5 149L261 148L261.5 147L262 146L262.5 145L263 144L263.5 143L264 142L264.5 141L265 140L265.5 139L266 138L266.5 137L267 136L267.5 135L268 134"/>
<path class="curve-3" data-fn="line:-0.5,3.5" d="M100 170L101.3 170.6L102.5 171.3L103.8 171.9L105.1 172.5L106.3 173.2L107.6 173.8L108.9 174.4L110.1 175.1L111.4 175.7L112.7 176.3L113.9 177L115.2 177.6L116.5 178.2L117.7 178.9L119 179.5L120.3 180.1L121.5 180.8L122.8 181.4L124.1 182L125.3 182.7L126.6 183.3L127.9 183.9L129.1 184.6L130.4 185.2L131.7 185.8L132.9 186.5L134.2 187.1L135.5 187.7L136.7 188.4L138 189L139.3 189.6L140.5 190.3L141.8 190.9L143.1 191.5L144.3 192.2L145.6 192.8L146.9 193.4L148.1 194.1L149.4 194.7L150.7 195.3L151.9 196L153.2 196.6L154.5 197.2L155.7 197.9L157 198.5L158.3 199.1L159.5 199.8L160.8 200.4L162.1 201L163.3 201.7L164.6 202.3L165.9 202.9L167.1 203.6L168.4 204.2L169.7 204.8L170.9 205.5L172.2 206.1L173.5 206.7L174.7 207.4L176 208L177.3 208.6L178.5 209.3L179.8 209.9L181.1 210.5L182.3 211.2L183.6 211.8L184.9 212.4L186.1 213.1L187.4 213.7L188.7 214.3L189.9 215L191.2 215.6L192.5 216.2L193.7 216.9L195 217.5L196.3 218.1L197.5 218.8L198.8 219.4L200.1 220L201.3 220.7L202.6 221.3L203.9 221.9L205.1 222.6L206.4 223.2L207.7 223.8L208.9 224.5L210.2 225.1L211.5 225.7L212.7 226.4L214 227L215.3 227.6L216.5 228.3L217.8 228.9L219.1 229.5L220.3 230.2L221.6 230.8L222.9 231.4L224.1 232.1L225.4 232.7L226.7 233.3L227.9 234L229.2 234.6L230.5 235.2L231.7 235.9L233 236.5L234.3 237.1L235.5 237.8L236.8 238.4L238.1 239L239.3 239.7L240.6 240.3L241.9 240.9L243.1 241.6L244.4 242.2L245.7 242.8L246.9 243.5L248.2 244.1L249.5 244.7L250.7 245.4L252 246L253.3 246.6L254.5 247.3L255.8 247.9L257.1 248.5L258.3 249.2L259.6 249.8L260.9 250.4L262.1 251.1L263.4 251.7L264.7 252.3L265.9 253L267.2 253.6L268.5 254.2L269.7 254.9L271 255.5L272.3 256.1L273.5 256.8L274.8 257.4L276.1 258L277.3 258.7L278.6 259.3L279.9 259.9L281.1 260.6L282.4 261.2L283.7 261.8L284.9 262.5L286.2 263.1L287.5 263.7L288.7 264.4L290 265L291.3 265.6L292.5 266.3L293.8 266.9L295.1 267.5L296.3 268.2L297.6 268.8L298.9 269.4L300.1 270.1L301.4 270.7L302.7 271.3L303.9 272L305.2 272.6L306.5 273.2L307.7 273.9L309 274.5L310.3 275.1L311.5 275.8L312.8 276.4L314.1 277L315.3 277.7L316.6 278.3L317.9 278.9L319.1 279.6L320.4 280.2L321.7 280.8L322.9 281.5L324.2 282.1L325.5 282.7L326.7 283.4L328 284L329.3 284.6L330.5 285.3L331.8 285.9L333.1 286.5L334.3 287.2L335.6 287.8L336.9 288.4L338.1 289.1L339.4 289.7L340.7 290.3L341.9 291L343.2 291.6L344.5 292.2L345.7 292.9L347 293.5L348.3 294.1L349.5 294.8L350.8 295.4L352.1 296L353.3 296.7L354.6 297.3L355.9 297.9L357.1 298.6L358.4 299.2L359.7 299.8L360.9 300.5L362.2 301.1L363.5 301.7L364.7 302.4L366 303L367.3 303.6L368.5 304.3L369.8 304.9L371.1 305.5L372.3 306.2L373.6 306.8L374.9 307.4L376.1 308.1L377.4 308.7L378.7 309.3L379.9 310L381.2 310.6L382.5 311.2L383.7 311.9L385 312.5L386.3 313.1L387.5 313.8L388.8 314.4L390.1 315L391.3 315.7L392.6 316.3L393.9 316.9L395.1 317.6L396.4 318.2L397.7 318.8L398.9 319.5L400.2 320.1L401.5 320.7L402.7 321.4L404 322"/>
<path class="guide" d="M220 310L220 230"/>
<circle class="point-key" data-id="P" cx="220" cy="230" r="4.6"/>
<circle class="point" data-id="T" cx="180" cy="310" r="4.6"/>
<circle class="point" data-id="N" cx="380" cy="310" r="4.6"/>
<text class="label label-sm" x="228" y="222" text-anchor="start">P(3, 2)</text>
<text class="label label-sm label-work" x="272" y="134" text-anchor="start">tangent: m = 2</text>
<text class="label label-sm" x="328" y="270" text-anchor="start">normal: m = −½</text>
<text class="label label-sm" x="174" y="328" text-anchor="end">T(2, 0)</text>
<text class="label label-sm" x="380" y="344" text-anchor="middle">N(7, 0)</text>
</g>
</svg>
<figcaption><strong>Tangent: gradient f′(x). Normal: gradient −1/f′(x).</strong> dy/dx = 2x − 4 = 2 at x = 3. Tangent: y − 2 = 2(x − 3), so y = 2x − 4, cutting the x-axis at (2, 0). Normal: y − 2 = −½(x − 3), cutting the x-axis at (7, 0).</figcaption>
</figure>

### Step 7 — Increasing and decreasing functions

A function is **increasing** on an interval where $\dfrac{dy}{dx}>0$ throughout, and **decreasing** where $\dfrac{dy}{dx}<0$ throughout. For a cubic (or higher), $\dfrac{dy}{dx}$ is itself a quadratic (or higher) — so "find where $y$ is increasing" becomes "solve a [Quadratics](01-Quadratics.md)-style inequality," using exactly the sketch-the-parabola method from that file.

**Connection back to [Functions](02-Functions.md) Step 2:** a function that is strictly increasing (or strictly decreasing) across its *entire* domain is automatically **one-one** — it can never repeat an output, since it never turns around. This gives an instant one-one test wherever $\dfrac{dy}{dx}$ doesn't change sign, without needing Functions' horizontal-line-test reasoning from scratch.

### Step 8 — Stationary points and their nature

A **stationary point** is where $\dfrac{dy}{dx}=0$ — the tangent there is horizontal.

**Classifying with the second derivative:**
| $\dfrac{d^2y}{dx^2}$ at the point | Nature |
|---|---|
| $>0$ | minimum |
| $<0$ | maximum |
| $=0$ | **inconclusive** — the second derivative test doesn't decide it; use an alternative method |

**Alternative method when the second derivative is $0$ (or when it's simply easier):** check the sign of $\dfrac{dy}{dx}$ just before and just after the stationary point.
- negative $\to$ positive: **minimum**
- positive $\to$ negative: **maximum**
- same sign both sides: neither (a point where the curve flattens but doesn't turn — points of inflexion aren't required knowledge, so you won't be asked to name this, just to recognise it's not a max or min)

<figure class="graph graph--wide" id="fig-di-stationary">
<svg viewBox="0 0 740 400" width="100%" role="img" aria-label="Left: the graph of y equals x cubed minus 3x squared, with a local maximum at (0, 0) and a local minimum at (2, minus 4), and an open point at (1, minus 2) where the curve changes from bending down to bending up. Right: the gradient function 3x squared minus 6x, crossing the x-axis at 0 and 2, negative between them where the shaded region lies.">
<g class="panel" data-frame="-1.5 3.5 -5 3 40 56 300 260">
<text class="panel-title" x="190" y="44" text-anchor="middle">the curve</text>
<path class="axis" d="M40 153.5H340"/>
<path class="axis" d="M130 316V56"/>
<path class="axis-head" d="M347 153.5L337 149L337 158Z"/>
<path class="axis-head" d="M130 49L125.5 59L134.5 59Z"/>
<text class="label label-sm" x="344" y="173.5" text-anchor="end">x</text>
<text class="label label-sm" x="140" y="60">y</text>
<path class="tick" d="M190 150V157"/>
<text class="tick-num" x="190" y="171.5" text-anchor="middle">1</text>
<path class="tick" d="M250 150V157"/>
<text class="tick-num" x="250" y="171.5" text-anchor="middle">2</text>
<path class="tick" d="M310 150V157"/>
<text class="tick-num" x="310" y="171.5" text-anchor="middle">3</text>
<path class="tick" d="M126.5 283.5H133.5"/>
<text class="tick-num" x="119" y="287.5" text-anchor="end">−4</text>
<text class="tick-num" x="122" y="170.5" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-3,0,0" d="M63.8 316L64.8 310.3L66 304L67.2 297.8L68.3 291.8L69.5 286L70.7 280.2L71.8 274.7L73 269.2L74.2 264L75.4 258.8L76.6 253.9L77.7 249L78.9 244.3L80.1 239.7L81.2 235.3L82.4 231L83.6 226.8L84.8 222.8L86 218.9L87.1 215.1L88.3 211.5L89.5 208L90.7 204.6L91.8 201.3L93 198.2L94.2 195.2L95.3 192.3L96.5 189.5L97.7 186.8L98.9 184.3L100 181.8L101.2 179.5L102.4 177.3L103.6 175.2L104.8 173.2L105.9 171.3L107.1 169.5L108.3 167.8L109.4 166.2L110.6 164.8L111.8 163.4L113 162.1L114.2 160.9L115.3 159.8L116.5 158.8L117.7 157.9L118.9 157.1L120 156.3L121.2 155.7L122.4 155.1L123.5 154.7L124.7 154.3L125.9 154L127.1 153.7L128.2 153.6L129.4 153.5L130.6 153.5L131.8 153.6L132.9 153.7L134.1 154L135.3 154.2L136.5 154.6L137.7 155L138.8 155.5L140 156.1L141.2 156.7L142.3 157.3L143.5 158.1L144.7 158.9L145.9 159.7L147 160.6L148.2 161.6L149.4 162.6L150.6 163.7L151.8 164.8L152.9 165.9L154.1 167.1L155.3 168.4L156.4 169.7L157.6 171L158.8 172.4L160 173.8L161.1 175.2L162.3 176.7L163.5 178.2L164.7 179.8L165.8 181.4L167 183L168.2 184.6L169.4 186.3L170.5 188L171.7 189.7L172.9 191.5L174.1 193.2L175.2 195L176.4 196.8L177.6 198.6L178.8 200.5L180 202.3L181.1 204.2L182.3 206.1L183.5 207.9L184.6 209.8L185.8 211.7L187 213.6L188.2 215.5L189.3 217.4L190.5 219.4L191.7 221.3L192.9 223.2L194 225.1L195.2 227L196.4 228.9L197.6 230.7L198.7 232.6L199.9 234.5L201.1 236.3L202.3 238.2L203.4 240L204.6 241.8L205.8 243.6L207 245.3L208.2 247.1L209.3 248.8L210.5 250.5L211.7 252.2L212.8 253.8L214 255.5L215.2 257L216.4 258.6L217.5 260.1L218.7 261.6L219.9 263.1L221.1 264.5L222.2 265.9L223.4 267.2L224.6 268.5L225.8 269.7L226.9 271L228.1 272.1L229.3 273.2L230.5 274.3L231.6 275.3L232.8 276.3L234 277.2L235.2 278L236.3 278.8L237.5 279.6L238.7 280.3L239.9 280.9L241 281.4L242.2 281.9L243.4 282.4L244.6 282.7L245.8 283L246.9 283.2L248.1 283.4L249.3 283.5L250.4 283.5L251.6 283.4L252.8 283.3L254 283.1L255.1 282.8L256.3 282.4L257.5 281.9L258.7 281.4L259.8 280.7L261 280L262.2 279.2L263.4 278.3L264.5 277.3L265.7 276.2L266.9 275L268.1 273.8L269.2 272.4L270.4 270.9L271.6 269.3L272.8 267.7L273.9 265.9L275.1 264L276.3 262L277.5 259.9L278.6 257.7L279.8 255.4L281 253L282.2 250.5L283.3 247.8L284.5 245L285.7 242.1L286.9 239.1L288 236L289.2 232.7L290.4 229.4L291.6 225.9L292.8 222.2L293.9 218.5L295.1 214.6L296.3 210.6L297.5 206.4L298.6 202.2L299.8 197.7L301 193.2L302.1 188.5L303.3 183.7L304.5 178.7L305.7 173.6L306.8 168.3L308 162.9L309.2 157.4L310.4 151.7L311.5 145.8L312.7 139.8L313.9 133.7L315.1 127.3L316.2 120.9L317.4 114.3L318.6 107.5L319.8 100.5L320.9 93.4L322.1 86.2L323.3 78.7L324.5 71.1L325.6 63.4L326.7 56"/>
<circle class="point-key" data-id="max" cx="130" cy="153.5" r="4.6"/>
<circle class="point-key" data-id="min" cx="250" cy="283.5" r="4.6"/>
<circle class="point-open" data-id="infl" cx="190" cy="218.5" r="4.6"/>
<text class="label label-sm" x="140" y="145.5" text-anchor="start">max (0, 0)</text>
<text class="label label-sm" x="258" y="301.5" text-anchor="start">min (2, −4)</text>
<text class="label label-sm" x="198" y="210.5" text-anchor="start">f″ = 0</text>
<text class="label label-sm label-work" x="190" y="346" text-anchor="middle">f(x) = x³ − 3x²</text>
<text class="label label-sm" x="190" y="366" text-anchor="middle">rises, falls, rises</text>
</g>
<g class="panel" data-frame="-1.5 3.5 -4 6 400 56 300 260">
<text class="panel-title" x="550" y="44" text-anchor="middle">its gradient</text>
<polygon class="shade" points="490.0,212.0 492.0,217.1 494.0,222.1 496.0,226.8 498.0,231.4 500.0,235.8 502.0,240.1 504.0,244.2 506.0,248.1 508.0,251.8 510.0,255.3 512.0,258.7 514.0,261.9 516.0,265.0 518.0,267.8 520.0,270.5 522.0,273.0 524.0,275.4 526.0,277.5 528.0,279.5 530.0,281.3 532.0,283.0 534.0,284.5 536.0,285.8 538.0,286.9 540.0,287.8 542.0,288.6 544.0,289.2 546.0,289.7 548.0,289.9 550.0,290.0 552.0,289.9 554.0,289.7 556.0,289.2 558.0,288.6 560.0,287.8 562.0,286.9 564.0,285.8 566.0,284.5 568.0,283.0 570.0,281.3 572.0,279.5 574.0,277.5 576.0,275.4 578.0,273.0 580.0,270.5 582.0,267.8 584.0,265.0 586.0,261.9 588.0,258.7 590.0,255.3 592.0,251.8 594.0,248.1 596.0,244.2 598.0,240.1 600.0,235.8 602.0,231.4 604.0,226.8 606.0,222.1 608.0,217.1 610.0,212.0"/>
<path class="axis" d="M400 212H700"/>
<path class="axis" d="M490 316V56"/>
<path class="axis-head" d="M707 212L697 207.5L697 216.5Z"/>
<path class="axis-head" d="M490 49L485.5 59L494.5 59Z"/>
<text class="label label-sm" x="704" y="232" text-anchor="end">x</text>
<text class="label label-sm" x="500" y="60">y</text>
<path class="tick" d="M550 208.5V215.5"/>
<text class="tick-num" x="550" y="230" text-anchor="middle">1</text>
<path class="tick" d="M610 208.5V215.5"/>
<text class="tick-num" x="610" y="230" text-anchor="middle">2</text>
<path class="tick" d="M670 208.5V215.5"/>
<text class="tick-num" x="670" y="230" text-anchor="middle">3</text>
<path class="tick" d="M486.5 290H493.5"/>
<text class="tick-num" x="479" y="294" text-anchor="end">−3</text>
<text class="tick-num" x="482" y="229" text-anchor="end">0</text>
<path class="curve" data-fn="poly:3,-6,0" d="M446.1 56Q550 524 653.9 56"/>
<circle class="point-key" data-id="root-0" cx="490" cy="212" r="4.6"/>
<circle class="point-key" data-id="root-2" cx="610" cy="212" r="4.6"/>
<circle class="point" data-id="low" cx="550" cy="290" r="4.6"/>
<text class="label label-sm label-work" x="550" y="258" text-anchor="middle">f′ &lt; 0</text>
<text class="label label-sm" x="448" y="147" text-anchor="middle">f′ &gt; 0</text>
<text class="label label-sm" x="664" y="147" text-anchor="middle">f′ &gt; 0</text>
<text class="label label-sm label-work" x="550" y="346" text-anchor="middle">f′(x) = 3x² − 6x = 3x(x − 2)</text>
<text class="label label-sm" x="550" y="366" text-anchor="middle">f is decreasing where f′ &lt; 0</text>
</g>
</svg>
<figcaption><strong>Zeros of f′ are the stationary points; the sign of f′ classifies them.</strong> f′ = 3x(x − 2) is 0 at x = 0 and 2, positive for x &lt; 0, negative for 0 &lt; x &lt; 2, positive for x &gt; 2: so a maximum at (0, 0) and a minimum at (2, −4). f″ = 6x − 6 is 0 at x = 1, where the bending changes (a point of inflexion, not stationary).</figcaption>
</figure>

### Step 9 — Connected rates of change

Two quantities changing over time, linked by a formula (e.g. a circle's area and radius), are connected via the **chain rule applied to rates**:
$$\frac{dA}{dt}=\frac{dA}{dr}\times\frac{dr}{dt}$$
**Method:** write down the formula linking the two quantities, differentiate it to get $\dfrac{dA}{dr}$, substitute the given rate $\dfrac{dr}{dt}$ and the specific value of $r$ needed, then multiply.

<figure class="graph" id="fig-di-rates">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="A zoomed view of y equals x squared near P(3, 9). The tangent at P has gradient 6. In a short time x rises by 0.2 and the point moves along the tangent to (3.2, 10.2), a rise of 1.2 in y: six times as large.">
<g class="panel" data-frame="2 4.5 5 16 60 40 450 330">
<path class="axis" d="M60 370H510"/>
<path class="axis" d="M60 370V40"/>
<path class="axis-head" d="M517 370L507 365.5L507 374.5Z"/>
<path class="axis-head" d="M60 33L55.5 43L64.5 43Z"/>
<text class="label label-sm" x="514" y="390" text-anchor="end">x</text>
<text class="label label-sm" x="70" y="44">y</text>
<path class="tick" d="M240 366.5V373.5"/>
<text class="tick-num" x="240" y="388" text-anchor="middle">3</text>
<path class="tick" d="M420 366.5V373.5"/>
<text class="tick-num" x="420" y="388" text-anchor="middle">4</text>
<path class="tick" d="M56.5 250H63.5"/>
<text class="tick-num" x="49" y="254" text-anchor="end">9</text>
<path class="tick" d="M56.5 160H63.5"/>
<text class="tick-num" x="49" y="164" text-anchor="end">12</text>
<path class="curve" data-fn="poly:1,0,0" d="M102.5 370Q261.2 251.7 420 40"/>
<path class="curve-2" data-fn="line:6,-9" d="M132 358L133.1 356.9L134.2 355.7L135.4 354.6L136.5 353.5L137.6 352.4L138.8 351.2L139.9 350.1L141 349L142.1 347.9L143.2 346.8L144.4 345.6L145.5 344.5L146.6 343.4L147.7 342.3L148.9 341.1L150 340L151.1 338.9L152.2 337.8L153.4 336.6L154.5 335.5L155.6 334.4L156.8 333.2L157.9 332.1L159 331L160.1 329.9L161.2 328.8L162.4 327.6L163.5 326.5L164.6 325.4L165.8 324.2L166.9 323.1L168 322L169.1 320.9L170.2 319.8L171.4 318.6L172.5 317.5L173.6 316.4L174.7 315.2L175.9 314.1L177 313L178.1 311.9L179.2 310.7L180.4 309.6L181.5 308.5L182.6 307.4L183.8 306.2L184.9 305.1L186 304L187.1 302.9L188.2 301.8L189.4 300.6L190.5 299.5L191.6 298.4L192.7 297.3L193.9 296.1L195 295L196.1 293.9L197.2 292.8L198.4 291.6L199.5 290.5L200.6 289.4L201.8 288.2L202.9 287.1L204 286L205.1 284.9L206.2 283.8L207.4 282.6L208.5 281.5L209.6 280.4L210.7 279.2L211.9 278.1L213 277L214.1 275.9L215.2 274.8L216.4 273.6L217.5 272.5L218.6 271.4L219.7 270.2L220.9 269.1L222 268L223.1 266.9L224.2 265.8L225.4 264.6L226.5 263.5L227.6 262.4L228.8 261.2L229.9 260.1L231 259L232.1 257.9L233.2 256.8L234.4 255.6L235.5 254.5L236.6 253.4L237.7 252.3L238.9 251.1L240 250L241.1 248.9L242.3 247.7L243.4 246.6L244.5 245.5L245.6 244.4L246.7 243.3L247.9 242.1L249 241L250.1 239.9L251.2 238.8L252.4 237.6L253.5 236.5L254.6 235.4L255.7 234.3L256.9 233.1L258 232L259.1 230.9L260.2 229.8L261.4 228.6L262.5 227.5L263.6 226.4L264.8 225.2L265.9 224.1L267 223L268.1 221.9L269.2 220.8L270.4 219.6L271.5 218.5L272.6 217.4L273.8 216.2L274.9 215.1L276 214L277.1 212.9L278.2 211.8L279.4 210.6L280.5 209.5L281.6 208.4L282.8 207.3L283.9 206.1L285 205L286.1 203.9L287.3 202.7L288.4 201.6L289.5 200.5L290.6 199.4L291.7 198.3L292.9 197.1L294 196L295.1 194.9L296.2 193.8L297.4 192.6L298.5 191.5L299.6 190.4L300.8 189.3L301.9 188.1L303 187L304.1 185.9L305.2 184.8L306.4 183.6L307.5 182.5L308.6 181.4L309.8 180.2L310.9 179.1L312 178L313.1 176.9L314.2 175.8L315.4 174.6L316.5 173.5L317.6 172.4L318.8 171.2L319.9 170.1L321 169L322.1 167.9L323.2 166.8L324.4 165.6L325.5 164.5L326.6 163.4L327.8 162.3L328.9 161.1L330 160L331.1 158.9L332.3 157.7L333.4 156.6L334.5 155.5L335.6 154.4L336.7 153.3L337.9 152.1L339 151L340.1 149.9L341.2 148.8L342.4 147.6L343.5 146.5L344.6 145.4L345.8 144.3L346.9 143.1L348 142L349.1 140.9L350.2 139.8L351.4 138.6L352.5 137.5L353.6 136.4L354.8 135.2L355.9 134.1L357 133L358.1 131.9L359.2 130.8L360.4 129.6L361.5 128.5L362.6 127.4L363.8 126.2L364.9 125.1L366 124L367.1 122.9L368.2 121.8L369.4 120.6L370.5 119.5L371.6 118.4L372.8 117.3L373.9 116.1L375 115L376.1 113.9L377.3 112.7L378.4 111.6L379.5 110.5L380.6 109.4L381.7 108.3L382.9 107.1L384 106L385.1 104.9L386.2 103.8L387.4 102.6L388.5 101.5L389.6 100.4L390.8 99.3L391.9 98.1L393 97L394.1 95.9L395.2 94.8L396.4 93.6L397.5 92.5L398.6 91.4L399.8 90.2L400.9 89.1L402 88"/>
<path class="dim" d="M240 250L276 250"/>
<path class="dim" d="M276 250L276 214"/>
<circle class="point-key" data-id="P" cx="240" cy="250" r="4.6"/>
<circle class="point" data-id="Q" cx="276" cy="214" r="4.6"/>
<text class="label label-sm" x="232" y="254" text-anchor="end">P(3, 9)</text>
<text class="label label-sm" x="262" y="268" text-anchor="start">δx = 0.2</text>
<text class="label label-sm label-work" x="284" y="236" text-anchor="start">δy ≈ 1.2</text>
<text class="label label-sm label-work" x="78" y="100" text-anchor="start">gradient 6</text>
</g>
</svg>
<figcaption><strong>dy/dt = (dy/dx) × (dx/dt).</strong> On y = x² the gradient at x = 3 is 6, so y changes six times as fast as x. If dx/dt = 2 then dy/dt = 6 × 2 = 12. In a tenth of a unit of time x rises 0.2 and y rises about 1.2.</figcaption>
</figure>

### Step 10 — Using derivative information to sketch a graph

Combine everything above into a sketch: find the stationary points and classify them (Step 8), find where the function increases/decreases (Step 7) to know the shape between stationary points, and find intercepts (setting $x=0$ and $y=0$, as in earlier topics) to anchor the sketch to the axes.

<figure class="graph" id="fig-di-sketch">
<svg viewBox="0 0 560 410" width="100%" role="img" aria-label="A sketch of y equals x(x minus 3) squared: it passes through the origin, rises to a maximum at (1, 4), falls to touch the x-axis at (3, 0), a minimum, and then rises again, passing through (4, 4).">
<g class="panel" data-frame="-1 5 -3 6 60 40 440 320">
<path class="axis" d="M60 253.3H500"/>
<path class="axis" d="M133.3 360V40"/>
<path class="axis-head" d="M507 253.3L497 248.8L497 257.8Z"/>
<path class="axis-head" d="M133.3 33L128.8 43L137.8 43Z"/>
<text class="label label-sm" x="504" y="273.3" text-anchor="end">x</text>
<text class="label label-sm" x="143.3" y="44">y</text>
<path class="tick" d="M206.7 249.8V256.8"/>
<text class="tick-num" x="206.7" y="271.3" text-anchor="middle">1</text>
<path class="tick" d="M353.3 249.8V256.8"/>
<text class="tick-num" x="353.3" y="271.3" text-anchor="middle">3</text>
<path class="tick" d="M426.7 249.8V256.8"/>
<text class="tick-num" x="426.7" y="271.3" text-anchor="middle">4</text>
<path class="tick" d="M129.8 111.1H136.8"/>
<text class="tick-num" x="122.3" y="115.1" text-anchor="end">4</text>
<text class="tick-num" x="125.3" y="270.3" text-anchor="end">0</text>
<path class="guide" d="M206.7 253.3L206.7 111.1"/>
<path class="guide" d="M133.3 111.1L206.7 111.1"/>
<path class="curve" data-fn="poly:1,-6,9,0" d="M112.9 360L113.3 357.5L114.8 348.5L116.3 339.7L117.8 331.1L119.3 322.8L120.8 314.6L122.3 306.6L123.8 298.8L125.3 291.2L126.8 283.7L128.3 276.5L129.8 269.4L131.3 262.6L132.8 255.9L134.2 249.4L135.7 243L137.2 236.9L138.7 230.9L140.2 225.1L141.7 219.4L143.2 213.9L144.7 208.6L146.2 203.5L147.7 198.5L149.2 193.7L150.7 189L152.2 184.5L153.7 180.1L155.2 175.9L156.7 171.9L158.2 168L159.7 164.2L161.2 160.6L162.7 157.1L164.2 153.8L165.7 150.6L167.2 147.6L168.7 144.7L170.2 141.9L171.7 139.3L173.2 136.7L174.7 134.4L176.2 132.1L177.7 130L179.2 128L180.7 126.1L182.2 124.3L183.7 122.7L185.2 121.2L186.7 119.8L188.2 118.5L189.6 117.3L191.1 116.2L192.6 115.3L194.1 114.4L195.6 113.6L197.1 113L198.6 112.4L200.1 112L201.6 111.6L203.1 111.4L204.6 111.2L206.1 111.1L207.6 111.1L209.1 111.2L210.6 111.4L212.1 111.7L213.6 112L215.1 112.5L216.6 113L218.1 113.6L219.6 114.2L221.1 115L222.6 115.8L224.1 116.7L225.6 117.6L227.1 118.6L228.6 119.7L230.1 120.8L231.6 122L233.1 123.3L234.6 124.6L236.1 126L237.6 127.4L239.1 128.9L240.6 130.4L242.1 131.9L243.5 133.6L245 135.2L246.5 136.9L248 138.7L249.5 140.5L251 142.3L252.5 144.1L254 146L255.5 147.9L257 149.9L258.5 151.9L260 153.9L261.5 155.9L263 158L264.5 160L266 162.1L267.5 164.2L269 166.3L270.5 168.5L272 170.6L273.5 172.8L275 174.9L276.5 177.1L278 179.3L279.5 181.5L281 183.6L282.5 185.8L284 188L285.5 190.2L287 192.3L288.5 194.5L290 196.6L291.5 198.8L293 200.9L294.5 203L295.9 205.1L297.4 207.1L298.9 209.2L300.4 211.2L301.9 213.2L303.4 215.2L304.9 217.1L306.4 219L307.9 220.9L309.4 222.7L310.9 224.5L312.4 226.3L313.9 228L315.4 229.7L316.9 231.4L318.4 233L319.9 234.5L321.4 236L322.9 237.5L324.4 238.9L325.9 240.3L327.4 241.6L328.9 242.8L330.4 244L331.9 245.1L333.4 246.2L334.9 247.1L336.4 248.1L337.9 248.9L339.4 249.7L340.9 250.4L342.4 251.1L343.9 251.6L345.4 252.1L346.9 252.5L348.4 252.9L349.8 253.1L351.3 253.3L352.8 253.3L354.3 253.3L355.8 253.2L357.3 253L358.8 252.7L360.3 252.3L361.8 251.8L363.3 251.3L364.8 250.6L366.3 249.8L367.8 248.9L369.3 247.9L370.8 246.8L372.3 245.6L373.8 244.2L375.3 242.8L376.8 241.2L378.3 239.6L379.8 237.8L381.3 235.9L382.8 233.8L384.3 231.7L385.8 229.4L387.3 226.9L388.8 224.4L390.3 221.7L391.8 218.9L393.3 216L394.8 212.9L396.3 209.6L397.8 206.3L399.3 202.8L400.8 199.1L402.3 195.3L403.8 191.4L405.2 187.3L406.7 183L408.2 178.6L409.7 174L411.2 169.3L412.7 164.5L414.2 159.4L415.7 154.2L417.2 148.9L418.7 143.3L420.2 137.6L421.7 131.8L423.2 125.7L424.7 119.5L426.2 113.1L427.7 106.5L429.2 99.8L430.7 92.9L432.2 85.7L433.7 78.5L435.2 71L436.7 63.3L438.2 55.4L439.7 47.4L441 40"/>
<circle class="point" data-id="origin" cx="133.3" cy="253.3" r="4.6"/>
<circle class="point-key" data-id="max" cx="206.7" cy="111.1" r="4.6"/>
<circle class="point-key" data-id="min" cx="353.3" cy="253.3" r="4.6"/>
<circle class="point" data-id="check" cx="426.7" cy="111.1" r="4.6"/>
<text class="label label-sm" x="214.7" y="103.1" text-anchor="start">max (1, 4)</text>
<text class="label label-sm" x="353.3" y="279.3" text-anchor="middle">min (3, 0): touches</text>
<text class="label label-sm" x="125.3" y="271.3" text-anchor="end">(0, 0)</text>
<text class="label label-sm" x="418.7" y="105.1" text-anchor="end">(4, 4)</text>
</g>
</svg>
<figcaption><strong>Sketch from derivative information.</strong> y = x(x − 3)² cuts the x-axis at 0 and touches it at 3 (repeated root). dy/dx = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 at x = 1 (y = 4, maximum) and x = 3 (y = 0, minimum). Far right the cubic rises: check x = 4 gives y = 4.</figcaption>
</figure>

### Step 11 — Practical maximum and minimum problems

These word problems dress Steps 7–8 up as a real (if idealised) scenario: a box, a tank, a fenced field. The method is always the same:
1. **Define a variable** for the quantity you're free to choose (often a length, called $x$).
2. **Write down the quantity to be optimised** (volume, area, cost, ...) as a formula — usually this initially involves **two** variables.
3. **Use a given constraint** (a fixed volume, a fixed perimeter, a fixed amount of material) to write the second variable in terms of the first, and **substitute it in**, leaving a function of the one variable $x$ alone.
4. **Differentiate, set $\dfrac{dQ}{dx}=0$, and solve** — exactly Step 8's method.
5. **Check the second derivative** (or a sign check) to confirm maximum vs minimum, **and** check the value of $x$ actually makes sense in context (a length can't be negative, or bigger than the sheet you're cutting it from).

**Important scope note:** 9709 Pure 1 does **not** include the product or quotient rule (only the four rules in the Quick-reference box). So if step 2 gives you a *product* of two expressions in $x$ (e.g. $V=x(20-2x)^2$), **expand it into a single polynomial first**, then differentiate term by term (Step 4) — don't try to differentiate the product directly.

<figure class="graph graph--wide" id="fig-di-optimise">
<svg viewBox="0 0 740 400" width="100%" role="img" aria-label="Left: a rectangle with its top corners on the parabola y equals 12 minus x squared and its base on the x-axis; the solid rectangle has x equals 2 and area 32, the dashed one x equals 1 and area 22. Right: the area A equals 24x minus 2x cubed against x, peaking at 32 when x equals 2.">
<g class="panel" data-frame="-4 4 -1 13 40 56 300 240">
<text class="panel-title" x="190" y="44" text-anchor="middle">choose x</text>
<path class="axis" d="M40 278.9H340"/>
<path class="axis" d="M190 296V56"/>
<path class="axis-head" d="M347 278.9L337 274.4L337 283.4Z"/>
<path class="axis-head" d="M190 49L185.5 59L194.5 59Z"/>
<text class="label label-sm" x="344" y="298.9" text-anchor="end">x</text>
<text class="label label-sm" x="200" y="60">y</text>
<path class="tick" d="M115 275.4V282.4"/>
<text class="tick-num" x="115" y="296.9" text-anchor="middle">−2</text>
<path class="tick" d="M265 275.4V282.4"/>
<text class="tick-num" x="265" y="296.9" text-anchor="middle">2</text>
<path class="tick" d="M186.5 141.7H193.5"/>
<text class="tick-num" x="179" y="145.7" text-anchor="end">8</text>
<text class="tick-num" x="182" y="295.9" text-anchor="end">0</text>
<path class="curve" data-fn="poly:-1,0,12" d="M54.8 296Q190 -149.7 325.2 296"/>
<path class="guide" d="M152.5 278.9L152.5 90.3"/>
<path class="guide" d="M227.5 278.9L227.5 90.3"/>
<path class="guide" d="M152.5 90.3L227.5 90.3"/>
<path class="dim" d="M115 278.9L115 141.7"/>
<path class="dim" d="M265 278.9L265 141.7"/>
<path class="dim" d="M115 141.7L265 141.7"/>
<circle class="point-key" data-id="c2" cx="265" cy="141.7" r="4.6"/>
<circle class="point" data-id="c1" cx="227.5" cy="90.3" r="4.6"/>
<text class="label label-sm" x="273" y="137.7" text-anchor="start">(2, 8)</text>
<text class="label label-sm" x="235.5" y="84.3" text-anchor="start">(1, 11)</text>
<text class="label label-sm label-work" x="190" y="326" text-anchor="middle">y = 12 − x²,  width 2x, height 12 − x²</text>
<text class="label label-sm" x="190" y="346" text-anchor="middle">x = 2: area 4 × 8 = 32 (solid)</text>
</g>
<g class="panel" data-frame="-0.5 4 -6 40 400 56 300 240">
<text class="panel-title" x="550" y="44" text-anchor="middle">area as a function of x</text>
<path class="axis" d="M400 264.7H700"/>
<path class="axis" d="M433.3 296V56"/>
<path class="axis-head" d="M707 264.7L697 260.2L697 269.2Z"/>
<path class="axis-head" d="M433.3 49L428.8 59L437.8 59Z"/>
<text class="label label-sm" x="704" y="284.7" text-anchor="end">x</text>
<text class="label label-sm" x="443.3" y="60">A</text>
<path class="tick" d="M500 261.2V268.2"/>
<text class="tick-num" x="500" y="282.7" text-anchor="middle">1</text>
<path class="tick" d="M566.7 261.2V268.2"/>
<text class="tick-num" x="566.7" y="282.7" text-anchor="middle">2</text>
<path class="tick" d="M633.3 261.2V268.2"/>
<text class="tick-num" x="633.3" y="282.7" text-anchor="middle">3</text>
<path class="tick" d="M429.8 170.8H436.8"/>
<text class="tick-num" x="422.3" y="174.8" text-anchor="end">18</text>
<path class="tick" d="M429.8 149.9H436.8"/>
<text class="tick-num" x="422.3" y="153.9" text-anchor="end">22</text>
<path class="tick" d="M429.8 97.7H436.8"/>
<text class="tick-num" x="422.3" y="101.7" text-anchor="end">32</text>
<text class="tick-num" x="425.3" y="281.7" text-anchor="end">0</text>
<path class="guide" d="M566.7 264.7L566.7 97.7"/>
<path class="curve" data-fn="poly:-2,0,24,0" d="M433.3 264.7L434.3 262.9L435.2 261.1L436.2 259.4L437.1 257.6L438.1 255.8L439 254.1L439.9 252.3L440.9 250.5L441.8 248.8L442.8 247L443.7 245.2L444.7 243.5L445.6 241.7L446.6 239.9L447.5 238.2L448.4 236.4L449.4 234.7L450.3 232.9L451.3 231.2L452.2 229.5L453.2 227.7L454.1 226L455.1 224.3L456 222.5L456.9 220.8L457.9 219.1L458.8 217.4L459.8 215.7L460.7 214L461.7 212.3L462.6 210.6L463.6 208.9L464.5 207.2L465.4 205.5L466.4 203.9L467.3 202.2L468.3 200.6L469.2 198.9L470.2 197.3L471.1 195.6L472.1 194L473 192.4L473.9 190.8L474.9 189.2L475.8 187.6L476.8 186L477.7 184.4L478.7 182.8L479.6 181.3L480.6 179.7L481.5 178.2L482.4 176.6L483.4 175.1L484.3 173.6L485.3 172.1L486.2 170.6L487.2 169.1L488.1 167.6L489.1 166.1L490 164.7L490.9 163.2L491.9 161.8L492.8 160.4L493.8 158.9L494.7 157.5L495.7 156.1L496.6 154.8L497.6 153.4L498.5 152L499.4 150.7L500.4 149.4L501.3 148L502.3 146.7L503.2 145.4L504.2 144.2L505.1 142.9L506.1 141.6L507 140.4L507.9 139.2L508.9 138L509.8 136.8L510.8 135.6L511.7 134.4L512.7 133.3L513.6 132.1L514.6 131L515.5 129.9L516.4 128.8L517.4 127.7L518.3 126.7L519.3 125.6L520.2 124.6L521.2 123.6L522.1 122.6L523.1 121.6L524 120.6L524.9 119.7L525.9 118.8L526.8 117.9L527.8 117L528.7 116.1L529.7 115.2L530.6 114.4L531.6 113.6L532.5 112.8L533.4 112L534.4 111.2L535.3 110.5L536.3 109.8L537.2 109.1L538.2 108.4L539.1 107.7L540.1 107.1L541 106.4L541.9 105.8L542.9 105.2L543.8 104.7L544.8 104.1L545.7 103.6L546.7 103.1L547.6 102.6L548.6 102.2L549.5 101.7L550.4 101.3L551.4 100.9L552.3 100.5L553.3 100.2L554.2 99.9L555.2 99.5L556.1 99.3L557.1 99L558 98.8L558.9 98.6L559.9 98.4L560.8 98.2L561.8 98.1L562.7 98L563.7 97.9L564.6 97.8L565.6 97.8L566.5 97.7L567.4 97.7L568.4 97.8L569.3 97.8L570.3 97.9L571.2 98L572.2 98.2L573.1 98.3L574.1 98.5L575 98.7L575.9 99L576.9 99.2L577.8 99.5L578.8 99.9L579.7 100.2L580.7 100.6L581.6 101L582.6 101.4L583.5 101.9L584.4 102.4L585.4 102.9L586.3 103.5L587.3 104L588.2 104.6L589.2 105.3L590.1 105.9L591.1 106.6L592 107.4L592.9 108.1L593.9 108.9L594.8 109.7L595.8 110.5L596.7 111.4L597.7 112.3L598.6 113.3L599.6 114.2L600.5 115.2L601.4 116.3L602.4 117.3L603.3 118.4L604.3 119.5L605.2 120.7L606.2 121.9L607.1 123.1L608.1 124.4L609 125.7L609.9 127L610.9 128.3L611.8 129.7L612.8 131.1L613.7 132.6L614.7 134.1L615.6 135.6L616.6 137.2L617.5 138.8L618.4 140.4L619.4 142.1L620.3 143.8L621.3 145.5L622.2 147.3L623.2 149.1L624.1 150.9L625.1 152.8L626 154.7L626.9 156.6L627.9 158.6L628.8 160.6L629.8 162.7L630.7 164.8L631.7 166.9L632.6 169.1L633.6 171.3L634.5 173.6L635.4 175.8L636.4 178.2L637.3 180.5L638.3 182.9L639.2 185.3L640.2 187.8L641.1 190.3L642.1 192.9L643 195.5L643.9 198.1L644.9 200.8L645.8 203.5L646.8 206.3L647.7 209L648.7 211.9L649.6 214.8L650.6 217.7L651.5 220.6L652.4 223.6L653.4 226.7L654.3 229.7L655.3 232.9L656.2 236L657.2 239.2L658.1 242.5L659.1 245.8L660 249.1"/>
<circle class="point-key" data-id="peak" cx="566.7" cy="97.7" r="4.6"/>
<circle class="point" data-id="x1" cx="500" cy="149.9" r="4.6"/>
<circle class="point" data-id="x3" cx="633.3" cy="170.8" r="4.6"/>
<text class="label label-sm" x="576.7" y="93.7" text-anchor="start">greatest A = 32</text>
<text class="label label-sm label-work" x="550" y="326" text-anchor="middle">A = 2x(12 − x²) = 24x − 2x³</text>
<text class="label label-sm" x="550" y="346" text-anchor="middle">dA/dx = 24 − 6x² = 0 → x = 2</text>
</g>
</svg>
<figcaption><strong>Constraint → one variable → differentiate.</strong> The corner (x, 12 − x²) lies on the curve, so the area is A = 2x(12 − x²) = 24x − 2x³. dA/dx = 24 − 6x² = 0 gives x = 2 (reject −2: x is a half-width). d²A/dx² = −12x = −24 &lt; 0, a maximum, A = 32. Check the end values: A = 0 at x = 0.</figcaption>
</figure>

### Step 12 — Connected rates of change with a constraint between two variables

The syllabus's own example (Step 9) has one variable as an *explicit* function of the other ($A=\pi r^2$). Sometimes two variables are linked by a constraint that isn't already solved for you (e.g. a right-angled triangle from Pythagoras, $x^2+y^2=\text{constant}$). The safe method, staying entirely within the explicit-function toolkit (implicit differentiation is not expected at this level):
1. **Rearrange the constraint to make one variable the subject** of the other (e.g. $y=\sqrt{\text{constant}-x^2}$).
2. **Differentiate to find $\dfrac{dy}{dx}$** using the chain rule (Step 5) as usual.
3. **Apply the chain rule for rates**: $\dfrac{dy}{dt}=\dfrac{dy}{dx}\times\dfrac{dx}{dt}$, substituting the given rate and the specific value needed — identical in structure to Step 9, just with an extra rearranging step first.

**A stationary point that is not a maximum or minimum.** $\dfrac{dy}{dx}=0$ only says the tangent is horizontal. For $y=(2x-1)^3$, $\dfrac{dy}{dx}=6(2x-1)^2=0$ at $x=\tfrac12$, yet $\dfrac{dy}{dx}\geq0$ on both sides, so the curve keeps rising: a **stationary point of inflexion**. Always check the sign of $\dfrac{dy}{dx}$ either side (or $\dfrac{d^2y}{dx^2}$, but if that is $0$ the test is inconclusive).

**Optimisation of a rectangle under a curve.** A rectangle has its base on the $x$-axis and its top corners $(\pm x,\,y)$ on $y=12-x^2$. Width $2x$, height $12-x^2$, so $A=2x(12-x^2)=24x-2x^3$ for $0<x<\sqrt{12}$. $\dfrac{dA}{dx}=24-6x^2=0$ gives $x=2$ (the root $-2$ is rejected because $x$ is a half-width), $\dfrac{d^2A}{dx^2}=-12x=-24<0$, a maximum, and $A_{\max}=32$. State the domain so the end values ($A=0$) are clearly smaller.

**Connected rates for a point moving along a curve.** A point moves on $y=x^2$ with $\dfrac{dx}{dt}=2$. Then $\dfrac{dy}{dt}=\dfrac{dy}{dx}\times\dfrac{dx}{dt}=2x\times2$; at $x=3$ this is $12$. If instead $\dfrac{dy}{dt}$ is given, divide: $\dfrac{dx}{dt}=\dfrac{dy/dt}{dy/dx}$ (valid only where $\dfrac{dy}{dx}\neq0$).

**Reconstructing a curve from conditions.** Each condition gives one equation: a point on the curve substitutes into $y$, a gradient or stationary point substitutes into $\dfrac{dy}{dx}$. Example: $y=ax^2+bx+c$ passes through $(0,3)$ and has a stationary point at $(2,-1)$. Then $c=3$; $\dfrac{dy}{dx}=2ax+b=0$ at $x=2$ gives $b=-4a$; and $4a+2b+3=-1$ gives $a=1$, $b=-4$. So $y=x^2-4x+3$.

**Recovering a coefficient from a normal.** The normal to $y=x^2+kx$ at $x=1$ has gradient $-\dfrac13$. The tangent gradient is $\dfrac{dy}{dx}=2x+k=2+k$, and the normal gradient is its negative reciprocal: $-\dfrac1{2+k}=-\dfrac13$, so $k=1$. Check: tangent gradient $3$, normal gradient $-\dfrac13$, product $-1$ ✓.

<figure class="graph" id="fig-di-reconstruct">
<svg viewBox="0 0 560 420" width="100%" role="img" aria-label="The parabola y equals x squared minus 4x plus 3 recovered from two conditions: it passes through (0, 3) and has a stationary point at (2, minus 1). The horizontal tangent at the minimum is dashed, and the tangent at (0, 3) has gradient minus 4.">
<g class="panel" data-frame="-1 5 -3 8 60 40 440 330">
<path class="axis" d="M60 280H500"/>
<path class="axis" d="M133.3 370V40"/>
<path class="axis-head" d="M507 280L497 275.5L497 284.5Z"/>
<path class="axis-head" d="M133.3 33L128.8 43L137.8 43Z"/>
<text class="label label-sm" x="504" y="300" text-anchor="end">x</text>
<text class="label label-sm" x="143.3" y="44">y</text>
<path class="tick" d="M206.7 276.5V283.5"/>
<text class="tick-num" x="206.7" y="298" text-anchor="middle">1</text>
<path class="tick" d="M280 276.5V283.5"/>
<text class="tick-num" x="280" y="298" text-anchor="middle">2</text>
<path class="tick" d="M353.3 276.5V283.5"/>
<text class="tick-num" x="353.3" y="298" text-anchor="middle">3</text>
<path class="tick" d="M426.7 276.5V283.5"/>
<text class="tick-num" x="426.7" y="298" text-anchor="middle">4</text>
<path class="tick" d="M129.8 310H136.8"/>
<text class="tick-num" x="122.3" y="314" text-anchor="end">−1</text>
<path class="tick" d="M129.8 190H136.8"/>
<text class="tick-num" x="122.3" y="194" text-anchor="end">3</text>
<text class="tick-num" x="125.3" y="297" text-anchor="end">0</text>
<path class="guide" d="M60 310L500 310"/>
<path class="curve" data-fn="poly:1,-4,3" d="M60 40Q280 580 500 40"/>
<path class="curve-3" data-fn="line:-4,3" d="M96.7 130L97.2 130.9L97.8 131.8L98.3 132.7L98.9 133.6L99.4 134.5L100 135.4L100.5 136.3L101.1 137.2L101.6 138.1L102.2 139L102.7 139.9L103.3 140.8L103.8 141.7L104.4 142.6L104.9 143.5L105.5 144.4L106 145.3L106.6 146.2L107.1 147.1L107.7 148L108.2 148.9L108.8 149.8L109.3 150.7L109.9 151.6L110.4 152.5L111 153.4L111.5 154.3L112.1 155.2L112.6 156.1L113.2 157L113.7 157.9L114.3 158.8L114.8 159.7L115.4 160.6L115.9 161.5L116.5 162.4L117 163.3L117.6 164.2L118.1 165.1L118.7 166L119.2 166.9L119.8 167.8L120.3 168.7L120.9 169.6L121.4 170.5L122 171.4L122.5 172.3L123.1 173.2L123.6 174.1L124.2 175L124.7 175.9L125.3 176.8L125.8 177.7L126.4 178.6L126.9 179.5L127.5 180.4L128 181.3L128.6 182.2L129.1 183.1L129.7 184L130.2 184.9L130.8 185.8L131.3 186.7L131.9 187.6L132.4 188.5L133 189.4L133.5 190.3L134.1 191.2L134.6 192.1L135.2 193L135.7 193.9L136.3 194.8L136.8 195.7L137.4 196.6L137.9 197.5L138.5 198.4L139 199.3L139.6 200.2L140.1 201.1L140.7 202L141.2 202.9L141.8 203.8L142.3 204.7L142.9 205.6L143.4 206.5L144 207.4L144.5 208.3L145.1 209.2L145.6 210.1L146.2 211L146.7 211.9L147.3 212.8L147.8 213.7L148.4 214.6L148.9 215.5L149.5 216.4L150 217.3L150.6 218.2L151.1 219.1L151.7 220L152.2 220.9L152.8 221.8L153.3 222.7L153.9 223.6L154.4 224.5L155 225.4L155.5 226.3L156.1 227.2L156.6 228.1L157.2 229L157.7 229.9L158.3 230.8L158.8 231.7L159.4 232.6L159.9 233.5L160.5 234.4L161 235.3L161.6 236.2L162.1 237.1L162.7 238L163.2 238.9L163.8 239.8L164.3 240.7L164.9 241.6L165.4 242.5L166 243.4L166.5 244.3L167.1 245.2L167.6 246.1L168.2 247L168.7 247.9L169.3 248.8L169.8 249.7L170.4 250.6L170.9 251.5L171.5 252.4L172 253.3L172.6 254.2L173.1 255.1L173.7 256L174.2 256.9L174.8 257.8L175.3 258.7L175.9 259.6L176.4 260.5L177 261.4L177.5 262.3L178.1 263.2L178.6 264.1L179.2 265L179.7 265.9L180.3 266.8L180.8 267.7L181.4 268.6L181.9 269.5L182.5 270.4L183 271.3L183.6 272.2L184.1 273.1L184.7 274L185.2 274.9L185.8 275.8L186.3 276.7L186.9 277.6L187.4 278.5L188 279.4L188.5 280.3L189.1 281.2L189.6 282.1L190.2 283L190.7 283.9L191.3 284.8L191.8 285.7L192.4 286.6L192.9 287.5L193.5 288.4L194 289.3L194.6 290.2L195.1 291.1L195.7 292L196.2 292.9L196.8 293.8L197.3 294.7L197.9 295.6L198.4 296.5L199 297.4L199.5 298.3L200.1 299.2L200.6 300.1L201.2 301L201.7 301.9L202.3 302.8L202.8 303.7L203.4 304.6L203.9 305.5L204.5 306.4L205 307.3L205.6 308.2L206.1 309.1L206.7 310L207.2 310.9L207.8 311.8L208.3 312.7L208.9 313.6L209.4 314.5L210 315.4L210.5 316.3L211.1 317.2L211.6 318.1L212.2 319L212.7 319.9L213.3 320.8L213.8 321.7L214.4 322.6L214.9 323.5L215.5 324.4L216 325.3L216.6 326.2L217.1 327.1L217.7 328L218.2 328.9L218.8 329.8L219.3 330.7L219.9 331.6L220.4 332.5L221 333.4L221.5 334.3L222.1 335.2L222.6 336.1L223.2 337L223.7 337.9L224.3 338.8L224.8 339.7L225.4 340.6L225.9 341.5L226.5 342.4L227 343.3L227.6 344.2L228.1 345.1L228.7 346"/>
<circle class="point" data-id="given" cx="133.3" cy="190" r="4.6"/>
<circle class="point-key" data-id="vertex" cx="280" cy="310" r="4.6"/>
<circle class="point-open" data-id="root-1" cx="206.7" cy="280" r="4.6"/>
<circle class="point-open" data-id="root-3" cx="353.3" cy="280" r="4.6"/>
<text class="label label-sm" x="141.3" y="184" text-anchor="start">(0, 3)</text>
<text class="label label-sm" x="288" y="328" text-anchor="start">stationary (2, −1)</text>
<text class="label label-sm label-work" x="106.7" y="130" text-anchor="start">gradient −4</text>
</g>
</svg>
<figcaption><strong>Turn each condition into an equation.</strong> y = ax² + bx + c through (0, 3): c = 3. Stationary at x = 2: 2a(2) + b = 0, so b = −4a. Through (2, −1): 4a + 2b + 3 = −1, so −4a = −4, a = 1, b = −4. Check: dy/dx = 2x − 4 is 0 at x = 2 and −4 at x = 0 ✓.</figcaption>
</figure>

---

## Workflow diagrams

**A — "What method do I actually need?"**

```mermaid
flowchart TD
    A[Differentiation problem] --> B{What's being asked?}
    B -->|"Just differentiate an expression"| C["See Diagram B"]
    B -->|"Tangent or normal at a point"| D["Find dy/dx at that point = m, then y - y1 = m(x-x1) [tangent] or y - y1 = -(1/m)(x-x1) [normal]"]
    B -->|"Where is the function increasing/decreasing?"| E["Solve dy/dx > 0 or < 0 as a Quadratics-style inequality"]
    B -->|"Find and classify stationary points"| F["Solve dy/dx = 0, then check sign of d²y/dx² at each (Step 8)"]
    B -->|"Rate of change problem, two variables linked"| G["dA/dt = dA/dr × dr/dt — substitute given rate and value"]
```

**B — How to differentiate any expression**

```mermaid
flowchart TD
    A["Expression to differentiate"] --> B{"Any roots, reciprocals, or fractions with x in them?"}
    B -->|Yes| C["Rewrite as powers of x first: √x → x^(1/2), 1/x² → x^-2, etc."]
    B -->|No| D{"Is it a composite function — a bracket/root/fraction raised as a whole to some operation?"}
    C --> D
    D -->|"Yes — composite"| E["Chain rule: let u = inner function, find dy/du and du/dx, multiply"]
    D -->|"No — just powers of x added/subtracted"| F["Differentiate term by term: power rule + scalar multiple + sum/difference rules"]
```

**C — Practical maximum/minimum problems**

```mermaid
flowchart TD
    A["Word problem: maximise/minimise some quantity Q"] --> B["Define a variable x for what you're free to choose"]
    B --> C["Write Q as a formula — usually in TWO variables at first"]
    C --> D["Use the given constraint to write the second variable in terms of x, substitute in"]
    D --> E{"Is Q now a product of two expressions in x?"}
    E -->|Yes| F["Expand into a single polynomial first — no product rule at this level"]
    E -->|No| G["Differentiate term by term directly"]
    F --> G
    G --> H["Set dQ/dx = 0, solve for x"]
    H --> I["Check max/min (Step 8) AND check x makes sense in context"]
```

---

## Worked examples

### Example 1 — Power rule, including negative and fractional indices

*Find $\dfrac{dy}{dx}$ given $y=3x^4-\dfrac2{x^2}+\sqrt x$.*

Rewrite first: $y=3x^4-2x^{-2}+x^{1/2}$.
Power rule on each term: multiply by the power, then lower the power by $1$. Watch the middle term: $-2\times(-2)=+4$, and $-2-1=-3$.
$$\frac{dy}{dx}=12x^3+4x^{-3}+\frac12x^{-1/2}=12x^3+\frac{4}{x^3}+\frac{1}{2\sqrt x}$$

### Example 2 — Chain rule

*Find $\dfrac{dy}{dx}$ given $y=(2x+3)^4$.*

Let $u=2x+3$, so $y=u^4$. $\dfrac{dy}{du}=4u^3$, $\dfrac{du}{dx}=2$. The chain rule says $\dfrac{dy}{dx}=\dfrac{dy}{du}\times\dfrac{du}{dx}$: differentiate the outside, then multiply by the derivative of the inside.
$$\frac{dy}{dx}=4u^3\times2=8(2x+3)^3$$

### Example 3 — Tangent and normal at a point

*Find the equations of the tangent and normal to the curve $y=x^2+2x-3$ at the point where $x=1$.*

At $x=1$: $y=1+2-3=0$, so the point is $(1,0)$. $\dfrac{dy}{dx}=2x+2$, at $x=1$: $m=4$.

Tangent: $y-0=4(x-1) \implies y=4x-4$.

Normal: it is perpendicular to the tangent, so its gradient is the negative reciprocal of $4$: $-\dfrac14$ (check: $4\times\left(-\dfrac14\right)=-1$). $y-0=-\dfrac14(x-1) \implies 4y=-(x-1) \implies x+4y=1$ (multiply both sides by $4$ to clear the fraction).

### Example 4 — Increasing/decreasing (a Quadratics-style inequality)

*Find the set of values of $x$ for which $y=2x^3-3x^2-12x+7$ is decreasing.*

$\dfrac{dy}{dx}=6x^2-6x-12=6(x^2-x-2)=6(x-2)(x+1)$.

Decreasing $\implies \dfrac{dy}{dx}<0$: $(x-2)(x+1)<0 \implies$ between the roots, because $(x-2)(x+1)$ is a U-shaped parabola that is below the axis only between its roots (Quadratics Step 6): $$-1<x<2$$

### Example 5 — Stationary points and their nature

*Find the stationary points of $y=x^3-6x^2+9x+1$ and determine their nature.*

$\dfrac{dy}{dx}=3x^2-12x+9=3(x-1)(x-3)=0 \implies x=1$ or $x=3$.

$\dfrac{d^2y}{dx^2}=6x-12$. A negative value means the curve bends downwards there (a maximum); a positive value means it bends upwards (a minimum).
- At $x=1$: $6-12=-6<0 \implies$ **maximum**. $y=1-6+9+1=5$. Point $(1,5)$.
- At $x=3$: $18-12=6>0 \implies$ **minimum**. $y=27-54+27+1=1$. Point $(3,1)$.

### Example 6 — Connected rates of change (syllabus-style)

*The volume of a sphere is increasing at a rate of $8\pi$ cm³/s. Find the rate of increase of the radius when $r=2$ cm.*

$V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$.

Link the rates with the chain rule: $\dfrac{dV}{dt}=\dfrac{dV}{dr}\times\dfrac{dr}{dt}$. We know $\dfrac{dV}{dt}=8\pi$ and want $\dfrac{dr}{dt}$: $8\pi=4\pi r^2\times\dfrac{dr}{dt}$.

At $r=2$: $8\pi=4\pi(4)\times\dfrac{dr}{dt}=16\pi\dfrac{dr}{dt} \implies \dfrac{dr}{dt}=\dfrac{8\pi}{16\pi}=\dfrac12 \text{ cm/s}$.

### Example 7 — When the second derivative test is inconclusive

*Find the stationary point of $y=x^4-4$, and determine its nature.*

$\dfrac{dy}{dx}=4x^3=0 \implies x=0$. $y=-4$, so the point is $(0,-4)$.

$\dfrac{d^2y}{dx^2}=12x^2$, which is $0$ at $x=0$ — **inconclusive**. Use the sign-check alternative (Step 8):
- Just before, $x=-1$: $\dfrac{dy}{dx}=4(-1)^3=-4<0$.
- Just after, $x=1$: $\dfrac{dy}{dx}=4(1)^3=4>0$.

Negative $\to$ positive means $(0,-4)$ is a **minimum**.

### Example 8 — Normal meets its own curve again (using the known root)

*A curve has equation $y=3-\dfrac{10}{x}$ and passes through $P(5,1)$. Show that the normal to the curve at $P$ is $5x+2y=27$, and find the coordinates of the point $Q$ where this normal meets the curve again.*

$y=3-10x^{-1} \implies \dfrac{dy}{dx}=10x^{-2}=\dfrac{10}{x^2}$. At $x=5$: $\dfrac{10}{25}=\dfrac25$. Normal gradient $=-\dfrac52$.

Normal: $y-1=-\dfrac52(x-5) \implies 2y-2=-5x+25 \implies 5x+2y=27$ ✓.

To find where this meets the curve again, substitute $y=\dfrac{27-5x}2$ into $y=3-\dfrac{10}x$:
Multiply both sides by $2x$ to clear both fractions ($x\neq0$, since the curve is not defined there):
$$\frac{27-5x}2=3-\frac{10}x \implies x(27-5x)=2x\left(3-\frac{10}x\right)=6x-20 \implies -5x^2+21x+20=0 \implies 5x^2-21x-20=0$$

**Don't reach for the quadratic formula.** $x=5$ (point $P$) must already be a root, since the normal passes through $P$ by construction — factor it out directly: $5x^2-21x-20=(x-5)(5x+4)$. The other root is $x=-\dfrac45$.

$$y=3-\frac{10}{-4/5}=3+\frac{50}4=\frac{31}2 \implies Q=\left(-\frac45,\ \frac{31}2\right)$$

### Example 9 — Practical optimisation: maximising a volume

*An open-topped box is made from a square sheet of card of side $20$ cm, by cutting a square of side $x$ cm from each corner and folding up the sides. Find the value of $x$ that maximises the volume, and find this maximum volume.*

Base side becomes $20-2x$, height $x$: $V=x(20-2x)^2$. For a real box, $0<x<10$ (the base side must stay positive). **Expand first** (no product rule at this level):
$$V=x(400-80x+4x^2)=400x-80x^2+4x^3$$
$$\frac{dV}{dx}=400-160x+12x^2$$
Set $=0$: $12x^2-160x+400=0 \implies 3x^2-40x+100=0$ (dividing by $4$). Formula: $x=\dfrac{40\pm\sqrt{1600-1200}}{6}=\dfrac{40\pm20}{6}=10$ or $\dfrac{10}3$.

$x=10$ is rejected — it makes the base side $20-2(10)=0$, a degenerate box. So $x=\dfrac{10}3$.

Check: $\dfrac{d^2V}{dx^2}=-160+24x$; at $x=\frac{10}3$: $-160+80=-80<0 \implies$ **maximum**.

$$V=\frac{10}3\left(20-\frac{20}3\right)^2=\frac{10}3\left(\frac{40}3\right)^2=\frac{10}3\times\frac{1600}9=\frac{16000}{27}\approx592.6\text{ cm}^3$$

### Example 10 — Practical optimisation: minimising a surface area

*A closed cylindrical can has volume $54\pi$ cm³. Find the radius that minimises the total surface area, and find that minimum surface area.*

$V=\pi r^2h=54\pi \implies h=\dfrac{54}{r^2}$ (the constraint, used to eliminate $h$).

The surface is two circular ends ($2\pi r^2$) plus the curved side, which unrolls to a rectangle $2\pi r$ by $h$ ($2\pi rh$):
$S=2\pi r^2+2\pi rh=2\pi r^2+2\pi r\left(\dfrac{54}{r^2}\right)=2\pi r^2+\dfrac{108\pi}{r}$ — already a sum of two power-of-$r$ terms, no expansion needed.

$$\frac{dS}{dr}=4\pi r-\frac{108\pi}{r^2}$$
Set $=0$: $4\pi r=\dfrac{108\pi}{r^2} \implies 4r^3=108 \implies r^3=27 \implies r=3$.

Check: $\dfrac{d^2S}{dr^2}=4\pi+\dfrac{216\pi}{r^3}$; at $r=3$: $4\pi+8\pi=12\pi>0 \implies$ **minimum**.

$h=\dfrac{54}9=6$. $S=2\pi(9)+\dfrac{108\pi}3=18\pi+36\pi=54\pi$ cm².

### Example 11 — Connected rates with a Pythagorean constraint

*A ladder of length $5$ m leans against a vertical wall, its foot on horizontal ground. The foot is pulled away from the wall at a constant rate of $0.2$ m/s. Find the rate at which the top of the ladder is sliding down the wall at the instant the foot is $3$ m from the wall.*

Let $x=$ distance of foot from wall, $y=$ height of top on wall. Constraint (Pythagoras): $x^2+y^2=25$.

Rearrange to make $y$ the subject (Step 12): $y=\sqrt{25-x^2}=(25-x^2)^{1/2}$.
$$\frac{dy}{dx}=\frac12(25-x^2)^{-1/2}(-2x)=\frac{-x}{\sqrt{25-x^2}}=-\frac{x}{y}$$
At $x=3$: $y=\sqrt{25-9}=4$, so $\dfrac{dy}{dx}=-\dfrac34$.

The foot moves away from the wall, so $x$ is increasing: $\dfrac{dx}{dt}=+0.2$.
$$\frac{dy}{dt}=\frac{dy}{dx}\times\frac{dx}{dt}=\left(-\frac34\right)(0.2)=-0.15\text{ m/s}$$

The negative sign shows $y$ (the height) is *decreasing* — the top of the ladder slides down at $0.15$ m/s.

---

## Tips & tricks (exam speed)

- **Rewrite before you differentiate.** Roots and reciprocals containing $x$ almost always need converting to $x^{1/2}$, $x^{-1}$, etc., *before* the power rule can be applied — do this as an automatic first step, every time.
- **The chain rule "signal":** whenever an expression is one thing raised to a power, rooted, or otherwise wrapped around an *entire bracket* rather than just $x$ itself, that's the chain rule, not the plain power rule.
- **Normal gradient = flip and negate**, exactly as in [Coordinate Geometry](03-Coordinate-Geometry.md) — don't re-derive it, just apply the same rule to whatever $\dfrac{dy}{dx}$ gives you.
- **"Where does the normal meet the curve again?" always has a known root already.** Substituting the normal's equation back into the curve gives a polynomial equation, and the point you started from is *automatically* one of its solutions (the normal was built to pass through it). Factor that known $x$-value out directly instead of solving from scratch — see Example 8.
- **For "show the function is always increasing/decreasing" (strictly),** show the discriminant of $\dfrac{dy}{dx}$ (if it's a quadratic) is **negative**, combined with the correct sign of the leading coefficient. For the weaker "never negative/never positive" claim (allowing $\dfrac{dy}{dx}=0$ at isolated points, as in R3), a discriminant of **zero** — a repeated root, i.e. a perfect square — proves it just as well. Either way, this is a direct [Quadratics](01-Quadratics.md) argument, not a new technique.
- **In rates-of-change questions, write down all three rates/derivatives you have or need before doing any algebra** ($\dfrac{dA}{dt}$, $\dfrac{dA}{dr}$, $\dfrac{dr}{dt}$, say) — this makes it obvious which one the chain rule is solving for.
- **Second derivative $=0$ is not an error — it's information.** It tells you the test is inconclusive, not that you've made a mistake; switch immediately to the sign-check method rather than getting stuck.
- **No product or quotient rule at this level.** If a practical problem gives you a quantity as a product of two expressions in $x$ (like $x(20-2x)^2$), expand it into a single polynomial before differentiating — don't try to apply a product rule you haven't been taught yet.
- **In optimisation problems, always write the constraint down explicitly** before substituting — it's the step that turns a two-variable formula into a one-variable one, and skipping it in your head is where algebra errors creep in.
- **A valid-looking root can still be the wrong answer in context.** Always reject values that don't make physical sense (negative lengths, a cut-out square bigger than the sheet it's cut from) even if they satisfy $\dfrac{dQ}{dx}=0$ perfectly.
- **Check whether the question actually requires the max/min verification.** Some exam papers explicitly say *"there is no need to verify..."* — when they do, skip Step 11's step 5 and save the time; when they don't say this, always verify.
- **When a diagram divides land or material into several identical compartments** (e.g. a grid of sheep pens), the fencing needed is **not** the shape's perimeter — count **every internal dividing fence-line separately** too: total fencing $=$ (number of horizontal fence-lines)$\times$(their length) $+$ (number of vertical fence-lines)$\times$(their length), which is more than just the outer boundary.
- **A connected-rates-of-change question can also require you to build the formula first**, exactly like Step 11's method (define a variable, then express the changing quantity in terms of it from the diagram), **before** applying the chain rule for rates (Step 9/12). The two skills combine rather than replace each other.
- **When an optimisation question asks you to interpret the stationary result geometrically** (e.g. "show there are no straight sections in the track"), substitute the stationary value back into the **original** variable the question is actually asking about, not just the one you differentiated with respect to.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Trying to differentiate $\sqrt x$ or $\dfrac1{x^2}$ directly** without first rewriting as $x^{1/2}$ or $x^{-2}$.
- **Forgetting the "inner derivative" in the chain rule** — differentiating only the outer function and forgetting to multiply by $\dfrac{du}{dx}$ (e.g. giving $\dfrac{d}{dx}(2x+3)^4=4(2x+3)^3$ instead of $8(2x+3)^3$).
- **Using the curve's gradient as the normal's gradient**, or vice versa — always apply the negative-reciprocal step for the normal.
- **Misreading the second-derivative sign convention** — mixing up which sign means maximum and which means minimum.
- **Stopping at "$\dfrac{d^2y}{dx^2}=0$, so no conclusion" as a final answer** instead of following up with the sign-check alternative.
- **Muddling which rate is given and which is required** in connected-rates-of-change questions, leading to inverting the chain-rule multiplication.
- **Trying to differentiate a product like $x(20-2x)^2$ directly** using an ad-hoc rule instead of expanding it into a polynomial first — this level's toolkit doesn't include the product rule.
- **Accepting a mathematically valid root that's physically impossible** in a practical optimisation problem (e.g. a negative length, or a cut that removes more material than exists) without checking it against the problem's context.
- **Missing an internal fence-line or a shared edge** when constructing the perimeter/area equation for a multi-compartment or composite diagram (sheep pens, L-shapes), giving a constraint equation that looks plausible but doesn't match the real geometry.

## From the examiner reports

What Cambridge examiners report, session after session, about this topic. These points are paraphrased from recent Principal Examiner Reports (found by web search) and add to the Common mistakes above. See the [Exam technique](00-Exam-Technique.md) page for the rules that apply to every question.

- **Negative powers: subtract 1 from the power.** The derivative of $x^{-2}$ is $-2x^{-3}$, not $-2x^{-1}$. Revision guides based on the examiner reports list this sign-and-power slip among the most frequent errors.
- **"Show there are no stationary points" needs an explanation.** Most candidates differentiated correctly but did not explain enough. Set $\dfrac{dy}{dx}=0$ and show that it has no real solution (for example, a negative discriminant, or a square equal to a negative number), then say so in words.
- **Rates of change: a decreasing quantity has a negative rate.** In one question most candidates applied the chain rule but ignored that the $x$-coordinate was decreasing. If a quantity is decreasing, its rate $\dfrac{dx}{dt}$ is negative.
- **Recognise a composite function.** Candidates who did not notice that an expression was composite missed the factor from the inner derivative (for example the $2$ in $\frac{d}{dx}(2x+1)^5$).

**Sources:** [Examiner report, June 2019](https://mes.govmu.org/mes/2020/pdf/9709_s19_er.pdf) · [Examiner report, Nov 2016](https://bestexamhelp.com/exam/cambridge-international-a-level/mathematics-9709/2016/9709_w16_er.pdf) · [ExamPilot: 9709 Differentiation](https://exampilot.io/cambridge/9709/pure-1/differentiation)

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Find $\dfrac{dy}{dx}$ given $y=4x^3-5x^2+7$.
*Why it matters:* the absolute baseline skill everything else in this topic builds on. *Watch out for:* forgetting that the derivative of a constant ($7$) is $0$.

**Q2 — Foundation.** Find $\dfrac{dy}{dx}$ given $y=\dfrac3{x^2}+2\sqrt x$.
*Why it matters:* direct rehearsal of rewriting negative/fractional powers before differentiating. *Watch out for:* sign errors when differentiating the negative-power term.

**Q3 — Intermediate.** Find $\dfrac{dy}{dx}$ given $y=(3x-1)^5$.
*Why it matters:* the chain rule in its simplest recognisable form. *Watch out for:* forgetting to multiply by the inner derivative (here, $3$).

**Q4 — Intermediate.** Find the equations of the tangent and normal to the curve $y=x^2-4x+1$ at the point where $x=3$. *(Same method as Example 3, new curve.)*
*Why it matters:* combines finding a gradient with the Coordinate Geometry line-equation and perpendicular-gradient skills. *Watch out for:* using the tangent's gradient for the normal equation by mistake.

**Q5 — Intermediate.** Find the set of values of $x$ for which $y=x^3-3x^2-9x+5$ is increasing.
*Why it matters:* direct rehearsal of the increasing/decreasing-as-quadratic-inequality technique. *Watch out for:* solving for where $y$ is *decreasing* instead of *increasing* — read the question carefully.

**Q6 — Intermediate.** Find and classify the stationary points of $y=x^3-3x^2-9x+5$. *(Same curve as Q5 — the stationary points are exactly the boundary of the increasing/decreasing regions you just found.)*
*Why it matters:* connects directly back to Q5 — the roots of $\dfrac{dy}{dx}=0$ are precisely where "increasing" switches to "decreasing." *Watch out for:* forgetting to compute the $y$-coordinate of each stationary point, not just the $x$-coordinate.

**Q7 — Challenge.** A circle's radius is increasing at a rate of $4$ cm/s. Find the rate of increase of the area when the radius is $6$ cm.
*Why it matters:* the syllabus's own named example type (circle radius/area rates), a very common real-exam pattern. *Watch out for:* substituting $r=6$ before differentiating, rather than after.

**Q8 — Challenge.** Find the stationary point of $y=3x^4+8$ and, showing that the second derivative test is inconclusive there, use an alternative method to determine its nature.
*Why it matters:* rehearses the "second derivative $=0$" trap directly, ensuring you don't stall when it happens. *Watch out for:* stopping after finding $\frac{d^2y}{dx^2}=0$ instead of continuing to the sign-check method.

**Q9 — Challenge (synthesis).** Find the coordinates of the point on the curve $y=x^2-6x+10$ where the tangent is parallel to the line $y=4x-1$.
*Why it matters:* combines "parallel lines have equal gradients" ([Coordinate Geometry](03-Coordinate-Geometry.md) Step 4) with differentiation to locate a specific point. *Watch out for:* solving for the line's gradient instead of setting the curve's gradient equal to it.

**Q10 — Challenge (practical optimisation).** An open-topped box is made from a square sheet of card of side $12$ cm, by cutting a square of side $x$ cm from each corner and folding up the sides. Find the value of $x$ that maximises the volume, and find this maximum volume.
*Why it matters:* the classic box-optimisation problem, direct rehearsal of Example 9's method with different numbers. *Watch out for:* forgetting to expand $x(12-2x)^2$ into a polynomial before differentiating.

**Q11 — Challenge (practical rates of change).** A spherical balloon is inflated so that its volume increases at a constant rate of $200$ cm³/s. Find the rate of increase of its radius when the radius is $5$ cm.
*Why it matters:* a direct rehearsal of Example 6's connected-rates method with a different shape formula. *Watch out for:* differentiating $V$ with respect to $t$ instead of $r$ at the wrong stage of the chain rule.

**Q12 — Challenge (practical optimisation).** An open rectangular tank with a square base of side $x$ cm and no lid is to have a volume of $500$ cm³. Show that the total surface area is $A=x^2+\dfrac{2000}x$ cm², and find the value of $x$ that minimises $A$, together with the minimum surface area.
*Why it matters:* a "show that" optimisation question — you must derive the given formula yourself using the volume constraint before you can even begin optimising. *Watch out for:* forgetting the tank is open (no lid), so the surface area has only **one** square face, not two.

**Q13 — Challenge (connected rates, Pythagorean constraint).** A ladder of length $10$ m leans against a vertical wall, its foot on horizontal ground. The foot is pulled away from the wall at a constant rate of $0.5$ m/s. Find the rate at which the top of the ladder is sliding down the wall at the instant the foot is $6$ m from the wall.
*Why it matters:* direct rehearsal of Example 11's technique — rearrange the constraint explicitly, then chain-rule for rates. *Watch out for:* forgetting the negative sign, which is what shows the ladder's top is *falling*, not rising.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $\dfrac{dy}{dx}=12x^2-10x$.

**A2.** $y=3x^{-2}+2x^{1/2} \implies \dfrac{dy}{dx}=-6x^{-3}+x^{-1/2}=-\dfrac6{x^3}+\dfrac1{\sqrt x}$.

**A3.** Let $u=3x-1$: $\dfrac{dy}{dx}=5u^4\times3=15(3x-1)^4$.

**A4.** Point: $y=9-12+1=-2$, so $(3,-2)$. $\dfrac{dy}{dx}=2x-4$, so at $x=3$ the gradient is $2$. Tangent: $y+2=2(x-3) \implies y=2x-8$. Normal gradient $=-\dfrac12$ (negative reciprocal of $2$): $y+2=-\dfrac12(x-3) \implies x+2y+1=0$.

**A5.** $\dfrac{dy}{dx}=3x^2-6x-9=3(x-3)(x+1)$. Increasing $\implies>0$: outside the roots (Quadratics Step 6, since the coefficient is positive): $x<-1$ or $x>3$.

**A6.** From A5, stationary points at $x=-1$ and $x=3$. $\dfrac{d^2y}{dx^2}=6x-6$. At $x=-1$: $-12<0 \implies$ maximum; $y=-1-3+9+5=10$, point $(-1,10)$. At $x=3$: $12>0\implies$ minimum; $y=27-27-27+5=-22$, point $(3,-22)$.

**A7.** $A=\pi r^2 \implies \dfrac{dA}{dr}=2\pi r$. $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}=2\pi r\times4=8\pi r$. At $r=6$: $8\pi(6)=48\pi$ cm²/s.

**A8.** $\dfrac{dy}{dx}=12x^3=0\implies x=0$; $y=8$, point $(0,8)$. $\dfrac{d^2y}{dx^2}=36x^2=0$ at $x=0$ — inconclusive. Sign check: at $x=-1$, $\dfrac{dy}{dx}=-12<0$; at $x=1$, $\dfrac{dy}{dx}=12>0$. Negative $\to$ positive: **minimum** at $(0,8)$.

**A9.** Line gradient $=4$. $\dfrac{dy}{dx}=2x-6=4 \implies x=5$. $y=25-30+10=5$. Point $(5,5)$.

**A10.** $V=x(12-2x)^2=x(144-48x+4x^2)=144x-48x^2+4x^3 \implies \dfrac{dV}{dx}=144-96x+12x^2=12(x^2-8x+12)=12(x-2)(x-6)$. $x=6$ rejected (degenerate box); $x=2$ valid. $\dfrac{d^2V}{dx^2}=-96+24x$; at $x=2$: $-48<0\implies$ maximum. $V=2(12-4)^2=2(64)=128$ cm³.

**A11.** $V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$. $\dfrac{dV}{dt}=200=4\pi r^2\dfrac{dr}{dt}$. At $r=5$: $4\pi(25)=100\pi$, so $\dfrac{dr}{dt}=\dfrac{200}{100\pi}=\dfrac2\pi$ cm/s.

**A12.** Volume: $x^2h=500 \implies h=\dfrac{500}{x^2}$. Surface area (base $+$ 4 sides, no lid): $A=x^2+4xh=x^2+4x\left(\dfrac{500}{x^2}\right)=x^2+\dfrac{2000}x$ ✓. $\dfrac{dA}{dx}=2x-\dfrac{2000}{x^2}$. Set $=0$: $2x^3=2000 \implies x^3=1000 \implies x=10$. $\dfrac{d^2A}{dx^2}=2+\dfrac{4000}{x^3}$; at $x=10$: $2+4=6>0\implies$ minimum. $A=100+\dfrac{2000}{10}=100+200=300$ cm².

**A13.** $x^2+y^2=100 \implies y=\sqrt{100-x^2}$, $\dfrac{dy}{dx}=\dfrac{-x}{\sqrt{100-x^2}}=-\dfrac xy$. At $x=6$: $y=\sqrt{100-36}=8$, so $\dfrac{dy}{dx}=-\dfrac68=-\dfrac34$. $\dfrac{dy}{dt}=\left(-\dfrac34\right)(0.5)=-\dfrac38=-0.375$ m/s — the top slides down at $0.375$ m/s.

</details>

---

## Verified real exam-style questions

An end-of-chapter review set for textbook Chapter 7, taken from the textbook. Three questions carry exact Cambridge past-paper citations. Tangents and normals dominate this set; R11 and R14(c) reuse the "known root" trick from Example 8, while the rest are single tangent/normal-plus-intercept questions.

**R1.** Differentiate $\dfrac{3x^5-7}{4x}$ with respect to $x$.

**R2.** Find the gradient of the curve $y=\dfrac{8}{4x-5}$ at the point where $x=2$.

**R3.** A curve has equation $y=3x^3-3x^2+x-7$. Show that the gradient of the curve is never negative.

**R4.** The equation of a curve is $y=(3-5x)^3-2x$. Find $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$.

**R5.** Find the gradient of the curve $y=\dfrac{15}{x^2-2x}$ at the point where $x=5$.

**R6.** The normal to the curve $y=5\sqrt x$ at the point $P(4,10)$ meets the $x$-axis at the point $Q$. (a) Find the equation of the normal $PQ$. (b) Find the coordinates of $Q$.

**R7.** The equation of a curve is $y=5x+\dfrac{12}{x^2}$. (a) Find $\dfrac{dy}{dx}$. (b) Show that the normal to the curve at the point $(2,13)$ meets the $x$-axis at the point $(28,0)$.

**R8.** The normal to the curve $y=\dfrac{12}{\sqrt x}$ at the point $(9,4)$ meets the $x$-axis at $P$ and the $y$-axis at $Q$. Find the length of $PQ$, correct to 3 significant figures.

**R9.** The curve $y=x(x-3)(x-5)$ crosses the $x$-axis at the points $O(0,0)$, $A(3,0)$, and $B(5,0)$. The tangents to the curve at the points $A$ and $B$ meet at the point $C$. Find the coordinates of $C$.

**R10.** A curve passes through the point $A(4,2)$ and has equation $y=\dfrac{2}{(x-3)^2}$. (a) Find the equation of the tangent to the curve at $A$. (b) Find the equation of the normal to the curve at $A$.

**R11.** A curve passes through the point $P(5,1)$ and has equation $y=3-\dfrac{10}x$. (a) Show that the equation of the normal to the curve at the point $P$ is $5x+2y=27$. *(Fully worked as Example 8 above.)* The normal meets the curve again at the point $Q$. (b)(i) Find the coordinates of $Q$. (ii) Find the midpoint of $PQ$.

**R13. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, June 2010.*** The diagram shows part of the curve $y=2-\dfrac{18}{2x+3}$, which crosses the $x$-axis at $A$ and the $y$-axis at $B$. The normal to the curve at $A$ crosses the $y$-axis at $C$. (a) Show that the equation of the line $AC$ is $9x+4y=27$. (b) Find the length of $BC$.

**R14. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q10, November 2010.*** The equation of a curve is $y=3+4x-x^2$. (a) Show that the equation of the normal to the curve at the point $(3,6)$ is $2y=x+9$. (b) Given that the normal meets the coordinate axes at points $A$ and $B$, find the coordinates of the midpoint of $AB$. (c) Find the coordinates of the point at which the normal meets the curve again.

**R15. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q11, November 2012.*** The diagram shows the curve $y=(6x+2)^{1/3}$ and the point $A(1,2)$, which lies on the curve. The tangent to the curve at $A$ cuts the $y$-axis at $B$, and the normal to the curve at $A$ cuts the $x$-axis at $C$. (a) Find the equation of the tangent $AB$ and the equation of the normal $AC$. (b) Find the distance $BC$. (c) Find the coordinates of the point of intersection, $E$, of $OA$ and $BC$, and determine whether $E$ is the midpoint of $OA$.

*(The review set's question 12 is not included.)*

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution R1.** $\dfrac{3x^5-7}{4x}=\dfrac34x^4-\dfrac74x^{-1} \implies \dfrac{dy}{dx}=3x^3+\dfrac74x^{-2}=3x^3+\dfrac{7}{4x^2}$.

**Solution R2.** $y=8(4x-5)^{-1} \implies \dfrac{dy}{dx}=-32(4x-5)^{-2}$. At $x=2$: $4x-5=3$, so $\dfrac{dy}{dx}=-\dfrac{32}{9}$.

**Solution R3.** $\dfrac{dy}{dx}=9x^2-6x+1=(3x-1)^2\geq0$ for all real $x$ — never negative.

**Solution R4.** Let $u=3-5x$: $y=u^3-2x \implies \dfrac{dy}{dx}=3u^2(-5)-2=-15(3-5x)^2-2$. Differentiating again: $\dfrac{d^2y}{dx^2}=-15\times2(3-5x)\times(-5)=150(3-5x)$.

**Solution R5.** $y=15(x^2-2x)^{-1} \implies \dfrac{dy}{dx}=-15(x^2-2x)^{-2}(2x-2)=\dfrac{-30(x-1)}{(x^2-2x)^2}$. At $x=5$: $x^2-2x=15$, so $\dfrac{dy}{dx}=\dfrac{-30(4)}{225}=-\dfrac{8}{15}$.

**Solution R6.** $y=5x^{1/2} \implies \dfrac{dy}{dx}=\dfrac{5}{2\sqrt x}$. At $x=4$: $\dfrac54$. Normal gradient $=-\dfrac45$.
(a) $y-10=-\dfrac45(x-4) \implies 4x+5y=66$.
(b) At $y=0$: $x=\dfrac{66}4=\dfrac{33}2$. $Q=\left(\dfrac{33}2,0\right)$.

**Solution R7.** (a) $y=5x+12x^{-2} \implies \dfrac{dy}{dx}=5-24x^{-3}=5-\dfrac{24}{x^3}$.
(b) At $x=2$: $5-\dfrac{24}8=5-3=2$. Normal gradient $=-\dfrac12$. Normal: $y-13=-\dfrac12(x-2) \implies x+2y=28$. At $y=0$: $x=28$ ✓.

**Solution R8.** $y=12x^{-1/2} \implies \dfrac{dy}{dx}=-6x^{-3/2}$. At $x=9$: $x^{3/2}=27$, so $\dfrac{dy}{dx}=-\dfrac6{27}=-\dfrac29$. Normal gradient $=\dfrac92$. Normal: $y-4=\dfrac92(x-9)$. At $y=0$: $x-9=-\dfrac89 \implies x=\dfrac{73}9$, so $P=\left(\dfrac{73}9,0\right)$. At $x=0$: $y=4+\dfrac92(-9)=4-\dfrac{81}2=-\dfrac{73}2$, so $Q=\left(0,-\dfrac{73}2\right)$. $PQ=\sqrt{\left(\dfrac{73}9\right)^2+\left(\dfrac{73}2\right)^2}=73\sqrt{\dfrac1{81}+\dfrac14}=73\sqrt{\dfrac{85}{324}}=\dfrac{73\sqrt{85}}{18}\approx37.4$.

**Solution R9.** $y=x^3-8x^2+15x \implies \dfrac{dy}{dx}=3x^2-16x+15$. At $x=3$ ($A$): $27-48+15=-6$; tangent: $y=-6(x-3)=-6x+18$. At $x=5$ ($B$): $75-80+15=10$; tangent: $y=10(x-5)=10x-50$. Setting equal: $-6x+18=10x-50 \implies 16x=68 \implies x=\dfrac{17}4$; $y=-6\left(\dfrac{17}4\right)+18=-\dfrac{15}2$. $C=\left(\dfrac{17}4,-\dfrac{15}2\right)$.

**Solution R10.** $y=2(x-3)^{-2} \implies \dfrac{dy}{dx}=-4(x-3)^{-3}$. At $x=4$: $(x-3)^3=1$, so $\dfrac{dy}{dx}=-4$.
(a) Tangent: $y-2=-4(x-4) \implies y=-4x+18$.
(b) Normal gradient $=\dfrac14$: $y-2=\dfrac14(x-4) \implies x-4y+4=0$.

**Solution R11.** Fully worked as Example 8 above: normal $5x+2y=27$; $Q=\left(-\dfrac45,\dfrac{31}2\right)$; midpoint of $PQ=\left(\dfrac{21}{10},\dfrac{33}4\right)$.

**Solution R13.** $A$: $y=0 \implies 18=2(2x+3) \implies 2x+3=9 \implies x=3$, so $A=(3,0)$. $B$: $x=0 \implies y=2-6=-4$, so $B=(0,-4)$. $y=2-18(2x+3)^{-1} \implies \dfrac{dy}{dx}=36(2x+3)^{-2}$. At $x=3$: $(2x+3)^2=81$, so $\dfrac{dy}{dx}=\dfrac{36}{81}=\dfrac49$. Normal gradient $=-\dfrac94$.
(a) $y-0=-\dfrac94(x-3) \implies 4y=-9x+27 \implies 9x+4y=27$ ✓.
(b) $C$: at $x=0$, $4y=27 \implies y=\dfrac{27}4$, so $C=\left(0,\dfrac{27}4\right)$. Both $B$ and $C$ are on the $y$-axis, so $BC=\left|\dfrac{27}4-(-4)\right|=\dfrac{27}4+\dfrac{16}4=\dfrac{43}4$.

**Solution R14.** $\dfrac{dy}{dx}=4-2x$. At $x=3$: $-2$. Normal gradient $=\dfrac12$.
(a) $y-6=\dfrac12(x-3) \implies 2y-12=x-3 \implies 2y=x+9$ ✓.
(b) At $x=0$: $y=4.5$; at $y=0$: $x=-9$. Midpoint $=\left(\dfrac{-9+0}2,\dfrac{0+4.5}2\right)=\left(-\dfrac92,\dfrac94\right)$.
(c) Substitute $y=\dfrac{x+9}2$ into $y=3+4x-x^2$: $x+9=6+8x-2x^2 \implies 2x^2-7x+3=0$. $x=3$ is a known root (Example 8's trick): $2x^2-7x+3=(2x-1)(x-3)$, giving the other root $x=\dfrac12$. $y=\dfrac{1/2+9}2=\dfrac{19}4$. Point: $\left(\dfrac12,\dfrac{19}4\right)$.

**Solution R15.** $y=(6x+2)^{1/3} \implies \dfrac{dy}{dx}=2(6x+2)^{-2/3}$. At $x=1$: $(6x+2)^{2/3}=8^{2/3}=4$, so $\dfrac{dy}{dx}=\dfrac24=\dfrac12$.
(a) Tangent: $y-2=\dfrac12(x-1) \implies 2y=x+3$. Normal gradient $=-2$: $y-2=-2(x-1) \implies y=-2x+4$.
(b) $B$ (tangent meets $y$-axis, $x=0$): $y=\dfrac32$, so $B=\left(0,\dfrac32\right)$. $C$ (normal meets $x$-axis, $y=0$): $x=2$, so $C=(2,0)$. $BC=\sqrt{2^2+1.5^2}=\sqrt{4+2.25}=\sqrt{6.25}=2.5$.
(c) Line $OA$: through $(0,0)$ and $(1,2)$, so $y=2x$. Line $BC$: gradient $=\dfrac{0-1.5}{2-0}=-\dfrac34$; $y=\dfrac32-\dfrac34x$. Setting equal: $2x=\dfrac32-\dfrac34x \implies \dfrac{11}4x=\dfrac32 \implies x=\dfrac6{11}$, $y=\dfrac{12}{11}$. $E=\left(\dfrac6{11},\dfrac{12}{11}\right)$. Midpoint of $OA=\left(\dfrac12,1\right)$. Since $\dfrac6{11}\neq\dfrac12$, **$E$ is not the midpoint of $OA$**.

</details>

---

## Verified real exam-style questions — Chapter 8 (practical maximum/minimum & connected rates of change)

The end-of-chapter review set for textbook Chapter 8: twelve questions, eight carrying exact Cambridge past-paper citations. This set leans heavily on **connected rates of change** and **optimisation from a busy diagram**, and exposed the exam-craft points now folded into the Tips and Common mistakes sections above (reading whether verification is required, counting every internal fence-line in a multi-compartment diagram, building a formula from a diagram before differentiating for a rate, and interpreting a stationary result back in the original variable).

**S1.** The volume of a spherical balloon is increasing at a constant rate of $40\text{ cm}^3$ per second. Find the rate of increase of the radius of the balloon when the radius is $15$ cm. *(Volume of a sphere, radius $r$: $V=\dfrac43\pi r^3$.)*

**S2. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q3, November 2012.*** An oil pipeline under the sea is leaking oil, and a circular patch of oil has formed on the surface of the sea. At midday the radius of the patch of oil is $50$ m and is increasing at a rate of $3$ metres per hour. Find the rate at which the area of the oil patch is increasing at midday.

**S3.** A curve has equation $y=27x-\dfrac{4}{(x+2)^2}$. Show that the curve has a stationary point at $x=-\dfrac83$, and determine its nature.

**S4. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q4, June 2012.*** A watermelon is assumed to be spherical in shape while it is growing. Its mass, $M$ kg, and radius, $r$ cm, are related by the formula $M=kr^3$, where $k$ is a constant. It is also assumed that the radius is increasing at a constant rate of $0.1$ centimetres per day. On a particular day the radius is $10$ cm and the mass is $3.2$ kg. Find the value of $k$, and the rate at which the mass is increasing on this day.

**S5. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q2, June 2015.*** The diagram shows the curve $y=2x^2$ and the points $X(-2,0)$ and $P(p,0)$. The point $Q$ lies on the curve, and $PQ$ is parallel to the $y$-axis.
(a) Express the area, $A$, of triangle $XPQ$ in terms of $p$.
(b) The point $P$ moves along the $x$-axis at a constant rate of $0.02$ units per second, and $Q$ moves along the curve so that $PQ$ remains parallel to the $y$-axis. Find the rate at which $A$ is increasing when $p=2$.

**S6. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, June 2016.*** A farmer divides a rectangular piece of land into $8$ equal-sized rectangular sheep pens, each fully enclosed by metal fencing, with each pen measuring $x$ m by $y$ m. The farmer uses $480$ m of fencing.
(a) Show that the total area of land used for the pens, $A\text{ m}^2$, is given by $A=384x-9.6x^2$.
(b) Given that $x$ and $y$ can vary, find the dimensions of each sheep pen for which the value of $A$ is a maximum. *(There is no need to verify that this value of $A$ is a maximum.)*

**S7.** The variables $x$, $y$ and $z$ can take only positive values and are such that $z=3x+2y$ and $xy=600$.
(a) Show that $z=3x+\dfrac{1200}x$.
*(Only the part shown here is included.)*

**S8. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q7, November 2011.*** The diagram shows the dimensions, in metres, of an L-shaped garden. The perimeter of the garden is $48$ m. *(Diagram in words: a base rectangle $4x$ wide and $y$ tall, with a narrower block $x$ wide and $2y$ tall standing on its right-hand end, so the right-hand edge is $3y$ tall in total.)*
(a) Find an expression for $y$ in terms of $x$.
(b) Given that the area of the garden is $A\text{ m}^2$, show that $A=48x-8x^2$.
(c) Given that $x$ can vary, find the maximum area of the garden, showing that this is a maximum value rather than a minimum value.

<figure class="graph" id="fig-di-rev-s8">
<svg viewBox="0 0 424 376" width="100%" role="img" aria-label="An L-shaped garden. The bottom edge is 4x and the left edge is y. Along the top of the low part the edge is 3x, then the edge goes up 2y, across x, and down the whole right-hand side, 3y.">
<g class="panel" data-frame="-1.2 5.2 -0.8 4.8 20 20 384 336">
<polygon class="shade" points="92.0,308.0 332.0,308.0 332.0,56.0 272.0,56.0 272.0,224.0 92.0,224.0"/>
<path class="dim" d="M92 308L332 308"/>
<path class="dim" d="M332 308L332 56"/>
<path class="dim" d="M332 56L272 56"/>
<path class="dim" d="M272 56L272 224"/>
<path class="dim" d="M272 224L92 224"/>
<path class="dim" d="M92 224L92 308"/>
<text class="label label-sm" x="212" y="328" text-anchor="middle">4x</text>
<text class="label label-sm" x="84" y="270" text-anchor="end">y</text>
<text class="label label-sm" x="182" y="216" text-anchor="middle">3x</text>
<text class="label label-sm" x="264" y="144" text-anchor="end">2y</text>
<text class="label label-sm" x="302" y="48" text-anchor="middle">x</text>
<text class="label label-sm" x="340" y="186" text-anchor="start">3y</text>
</g>
</svg>
<figcaption><strong>Diagram for S8</strong> (lengths in metres). A wide low rectangle, 4x by y, with a narrow block, x by 2y, standing on its right-hand end.</figcaption>
</figure>

**S9. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q5, November 2015.*** A curve has equation $y=\dfrac8x+2x$.
(a) Find $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$.
(b) Find the coordinates of the stationary points and state, with a reason, the nature of each stationary point.

**S10. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2010.*** The diagram shows a metal plate consisting of a rectangle with sides $x$ cm and $y$ cm and a quarter-circle of radius $x$ cm. The perimeter of the plate is $60$ cm. *(Diagram in words: the quarter-circle sits against the right-hand side of the rectangle, which has height $x$, so the plate's edges are the left side $x$, the top $y$, the curved arc, and the bottom $x+y$.)*
(a) Express $y$ in terms of $x$.
(b) Show that the area of the plate, $A\text{ cm}^2$, is given by $A=30x-x^2$.
(c) Given that $x$ can vary, find the value of $x$ at which $A$ is stationary.
(d) Find this stationary value of $A$, and determine whether it is a maximum or a minimum value.

<figure class="graph" id="fig-di-rev-s10">
<svg viewBox="0 0 460 256" width="100%" role="img" aria-label="A metal plate: a rectangle with height x and width y, with a quarter-circle of radius x attached to its right-hand side. The curved edge runs from the top right corner of the rectangle down to the bottom edge.">
<g class="panel" data-frame="-0.8 6.2 -0.8 2.8 20 20 420 216">
<polygon class="shade" points="68.0,188.0 68.0,68.0 278.0,68.0 278.0,68.0 279.6,68.0 281.1,68.0 282.7,68.1 284.3,68.2 285.8,68.3 287.4,68.4 289.0,68.5 290.5,68.7 292.1,68.8 293.7,69.0 295.2,69.2 296.8,69.5 298.3,69.7 299.9,70.0 301.4,70.3 302.9,70.6 304.5,71.0 306.0,71.3 307.5,71.7 309.1,72.1 310.6,72.5 312.1,72.9 313.6,73.4 315.1,73.9 316.6,74.4 318.1,74.9 319.5,75.4 321.0,76.0 322.5,76.5 323.9,77.1 325.4,77.7 326.8,78.4 328.2,79.0 329.7,79.7 331.1,80.4 332.5,81.1 333.9,81.8 335.3,82.5 336.6,83.3 338.0,84.1 339.4,84.9 340.7,85.7 342.0,86.5 343.4,87.4 344.7,88.2 346.0,89.1 347.3,90.0 348.5,90.9 349.8,91.8 351.1,92.8 352.3,93.8 353.5,94.7 354.7,95.7 355.9,96.8 357.1,97.8 358.3,98.8 359.5,99.9 360.6,101.0 361.7,102.0 362.9,103.1 364.0,104.3 365.0,105.4 366.1,106.5 367.2,107.7 368.2,108.9 369.2,110.1 370.3,111.3 371.3,112.5 372.2,113.7 373.2,114.9 374.2,116.2 375.1,117.5 376.0,118.7 376.9,120.0 377.8,121.3 378.6,122.6 379.5,124.0 380.3,125.3 381.1,126.6 381.9,128.0 382.7,129.4 383.5,130.7 384.2,132.1 384.9,133.5 385.6,134.9 386.3,136.3 387.0,137.8 387.6,139.2 388.3,140.6 388.9,142.1 389.5,143.5 390.0,145.0 390.6,146.5 391.1,147.9 391.6,149.4 392.1,150.9 392.6,152.4 393.1,153.9 393.5,155.4 393.9,156.9 394.3,158.5 394.7,160.0 395.0,161.5 395.4,163.1 395.7,164.6 396.0,166.1 396.3,167.7 396.5,169.2 396.8,170.8 397.0,172.3 397.2,173.9 397.3,175.5 397.5,177.0 397.6,178.6 397.7,180.2 397.8,181.7 397.9,183.3 398.0,184.9 398.0,186.4 398.0,188.0"/>
<path class="dim" d="M68 188L398 188"/>
<path class="dim" d="M68 188L68 68"/>
<path class="dim" d="M68 68L278 68"/>
<path class="guide" d="M278 188L278 68"/>
<path class="curve" data-fn="circ:3.5,0,4" d="M398 188L398 186.4L398 184.9L397.9 183.3L397.8 181.7L397.7 180.2L397.6 178.6L397.5 177L397.3 175.5L397.2 173.9L397 172.3L396.8 170.8L396.5 169.2L396.3 167.7L396 166.1L395.7 164.6L395.4 163.1L395 161.5L394.7 160L394.3 158.5L393.9 156.9L393.5 155.4L393.1 153.9L392.6 152.4L392.1 150.9L391.6 149.4L391.1 147.9L390.6 146.5L390 145L389.5 143.5L388.9 142.1L388.3 140.6L387.6 139.2L387 137.8L386.3 136.3L385.6 134.9L384.9 133.5L384.2 132.1L383.5 130.7L382.7 129.4L381.9 128L381.1 126.6L380.3 125.3L379.5 124L378.6 122.6L377.8 121.3L376.9 120L376 118.7L375.1 117.5L374.2 116.2L373.2 114.9L372.2 113.7L371.3 112.5L370.3 111.3L369.2 110.1L368.2 108.9L367.2 107.7L366.1 106.5L365 105.4L364 104.3L362.9 103.1L361.7 102L360.6 101L359.5 99.9L358.3 98.8L357.1 97.8L355.9 96.8L354.7 95.7L353.5 94.7L352.3 93.8L351.1 92.8L349.8 91.8L348.5 90.9L347.3 90L346 89.1L344.7 88.2L343.4 87.4L342 86.5L340.7 85.7L339.4 84.9L338 84.1L336.6 83.3L335.3 82.5L333.9 81.8L332.5 81.1L331.1 80.4L329.7 79.7L328.2 79L326.8 78.4L325.4 77.7L323.9 77.1L322.5 76.5L321 76L319.5 75.4L318.1 74.9L316.6 74.4L315.1 73.9L313.6 73.4L312.1 72.9L310.6 72.5L309.1 72.1L307.5 71.7L306 71.3L304.5 71L302.9 70.6L301.4 70.3L299.9 70L298.3 69.7L296.8 69.5L295.2 69.2L293.7 69L292.1 68.8L290.5 68.7L289 68.5L287.4 68.4L285.8 68.3L284.3 68.2L282.7 68.1L281.1 68L279.6 68L278 68"/>
<text class="label label-sm" x="60" y="132" text-anchor="end">x</text>
<text class="label label-sm" x="173" y="60" text-anchor="middle">y</text>
<text class="label label-sm" x="284" y="132" text-anchor="start">x</text>
</g>
</svg>
<figcaption><strong>Diagram for S10</strong> (lengths in cm). The dashed line is the join between the rectangle and the quarter-circle; it is not part of the perimeter.</figcaption>
</figure>

**S11.** A curve has equation $y=x^3+x^2-5x+7$.
(a) Find the set of values of $x$ for which the gradient of the curve is less than $3$.
(b) Find the coordinates of the two stationary points on the curve and determine the nature of each stationary point.

**S12. — *Cambridge International AS & A Level Mathematics 9709 Paper 11 Q8, November 2013.*** The inside lane of a school running track consists of two straight sections, each of length $x$ metres, and two semicircular sections, each of radius $r$ metres, with the straight sections perpendicular to the diameters of the semicircular sections. The perimeter of the inside lane is $400$ metres.
(a) Show that the area, $A\text{ m}^2$, of the region enclosed by the inside lane is given by $A=400r-\pi r^2$.
(b) Given that $x$ and $r$ can vary, show that, when $A$ has a stationary value, there are no straight sections in the track. Determine whether this stationary value is a maximum or a minimum.

<details>
<summary>Click to reveal full worked solutions</summary>

**Solution S1.** $V=\dfrac43\pi r^3 \implies \dfrac{dV}{dr}=4\pi r^2$. $\dfrac{dV}{dt}=40=4\pi r^2\dfrac{dr}{dt}$. At $r=15$: $4\pi(225)=900\pi$, so $\dfrac{dr}{dt}=\dfrac{40}{900\pi}=\dfrac2{45\pi}\approx0.0141$ cm/s.

**Solution S2.** $A=\pi r^2\implies\dfrac{dA}{dr}=2\pi r$. $\dfrac{dA}{dt}=\dfrac{dA}{dr}\times\dfrac{dr}{dt}=2\pi r\times3=6\pi r$. At $r=50$: $6\pi(50)=300\pi\approx942$ m²/hour.

**Solution S3.** $y=27x-4(x+2)^{-2}\implies\dfrac{dy}{dx}=27+8(x+2)^{-3}$. Setting $=0$: $(x+2)^3=-\dfrac8{27}\implies x+2=-\dfrac23\implies x=-\dfrac83$ ✓. $\dfrac{d^2y}{dx^2}=-24(x+2)^{-4}$. At $x=-\dfrac83$: $x+2=-\dfrac23$, so $(x+2)^4=\dfrac{16}{81}$, giving $\dfrac{d^2y}{dx^2}=-\dfrac{24\times81}{16}=-121.5<0\implies$ **maximum**.

**Solution S4.** $3.2=k(10)^3=1000k\implies k=0.0032$. $\dfrac{dM}{dr}=3kr^2=0.0096r^2$. At $r=10$: $0.0096(100)=0.96$. $\dfrac{dM}{dt}=\dfrac{dM}{dr}\times\dfrac{dr}{dt}=0.96\times0.1=0.096$ kg/day.

**Solution S5.** (a) $Q=(p,2p^2)$ — same $x$-coordinate as $P$, since $PQ$ is parallel to the $y$-axis and $Q$ is on the curve. Base $XP=p-(-2)=p+2$; height $=2p^2$. $A=\frac12(p+2)(2p^2)=p^2(p+2)=p^3+2p^2$.
(b) $\dfrac{dA}{dp}=3p^2+4p$. At $p=2$: $12+8=20$. $\dfrac{dA}{dt}=\dfrac{dA}{dp}\times\dfrac{dp}{dt}=20\times0.02=0.4$ units²/s.

**Solution S6.** (a) The land is $4$ pens wide by $2$ pens tall, so the fencing consists of $3$ horizontal lines each of length $4x$ and $5$ vertical lines each of length $2y$: $12x+10y=480\implies y=48-1.2x$. $A=8xy=8x(48-1.2x)=384x-9.6x^2$ ✓.
(b) $\dfrac{dA}{dx}=384-19.2x=0\implies x=20$. $y=48-1.2(20)=24$. Each pen is **$20$ m by $24$ m**.

**Solution S7.** $y=\dfrac{600}x$ (from $xy=600$). $z=3x+2y=3x+2\left(\dfrac{600}x\right)=3x+\dfrac{1200}x$ ✓.

**Solution S8.** (a) The garden decomposes into a base rectangle ($4x$ wide, $y$ tall) with a narrower tower ($x$ wide, $2y$ tall) sitting flush on its right end, leaving an exposed step of width $3x$ along the top of the base. Working round the boundary gives six sides — $4x$ (bottom), $3y$ (the full right edge: base $y$ + tower $2y$, drawn as one straight line), $x$ (top of tower), $2y$ (down the step), $3x$ (top of base), $y$ (left edge) — so the perimeter is $8x+6y=48\implies y=8-\dfrac43x$.
(b) The area is base $+$ tower: $A=4xy+x(2y)=6xy=6x\left(8-\dfrac43x\right)=48x-8x^2$ ✓.
(c) $\dfrac{dA}{dx}=48-16x=0\implies x=3$. $\dfrac{d^2A}{dx^2}=-16<0\implies$ **maximum**. $A=48(3)-8(9)=144-72=\mathbf{72\text{ m}^2}$.

**Solution S9.** (a) $y=8x^{-1}+2x\implies\dfrac{dy}{dx}=-8x^{-2}+2=2-\dfrac8{x^2}$; $\dfrac{d^2y}{dx^2}=16x^{-3}=\dfrac{16}{x^3}$.
(b) Set $\dfrac{dy}{dx}=0$: $x^2=4\implies x=\pm2$. At $x=2$: $y=4+4=8$; $\dfrac{d^2y}{dx^2}=\dfrac{16}8=2>0\implies$ **minimum** at $(2,8)$. At $x=-2$: $y=-4-4=-8$; $\dfrac{d^2y}{dx^2}=\dfrac{16}{-8}=-2<0\implies$ **maximum** at $(-2,-8)$.

**Solution S10.** (a) Perimeter $=x+y+\dfrac{\pi x}2+(x+y)=60$ (left side $x$, top $y$, the quarter-circle arc $\dfrac{\pi x}2$, then the bottom $x+y$ back to the start) $\implies2x+2y+\dfrac{\pi x}2=60\implies y=30-x-\dfrac{\pi x}4$.
(b) $A=xy+\dfrac14\pi x^2=x\left(30-x-\dfrac{\pi x}4\right)+\dfrac{\pi x^2}4=30x-x^2-\dfrac{\pi x^2}4+\dfrac{\pi x^2}4=30x-x^2$ ✓ (the $\pi$ terms cancel).
(c) $\dfrac{dA}{dx}=30-2x=0\implies x=15$.
(d) $A=30(15)-15^2=450-225=225\text{ cm}^2$. $\dfrac{d^2A}{dx^2}=-2<0\implies$ **maximum**.

**Solution S11.** (a) $\dfrac{dy}{dx}=3x^2+2x-5$. Gradient $<3$: $3x^2+2x-8<0\implies(3x-4)(x+2)<0$. The parabola opens upward, so this holds strictly **between** the roots: $-2<x<\dfrac43$.
(b) $\dfrac{dy}{dx}=0\implies3x^2+2x-5=0\implies(3x+5)(x-1)=0\implies x=1$ or $x=-\dfrac53$. At $x=1$: $y=1+1-5+7=4$; $\dfrac{d^2y}{dx^2}=6x+2=8>0\implies$ **minimum** at $(1,4)$. At $x=-\dfrac53$: $y=-\dfrac{125}{27}+\dfrac{25}9+\dfrac{25}3+7=\dfrac{364}{27}$; $\dfrac{d^2y}{dx^2}=6\left(-\dfrac53\right)+2=-8<0\implies$ **maximum** at $\left(-\dfrac53,\dfrac{364}{27}\right)$.

**Solution S12.** (a) Perimeter: $2x+2\pi r=400\implies x=200-\pi r$. Area $=2rx+\pi r^2=2r(200-\pi r)+\pi r^2=400r-2\pi r^2+\pi r^2=400r-\pi r^2$ ✓.
(b) $\dfrac{dA}{dr}=400-2\pi r=0\implies r=\dfrac{200}\pi$. Then $x=200-\pi\left(\dfrac{200}\pi\right)=200-200=0$ — **no straight sections**, as required. $\dfrac{d^2A}{dr^2}=-2\pi<0\implies$ this stationary value is a **maximum** (worth $\dfrac{40000}\pi\approx12\,700\text{ m}^2\text{ (3 s.f.)}$).

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, Q8, Q10, Q13, R9/R11, and S3, S6, S8, S10, S12 cold (the chain rule, stationary-point classification, connected rates of change, the second-derivative-inconclusive alternative, finding where two tangents meet, the "known root" trick for a normal meeting its curve again, and — from Chapter 8 — deriving a constraint/area formula from a busy diagram, optimisation with an explicit verification step, and interpreting a stationary result back in the original variable) before moving on.

## Further reading / real past-paper practice

- [Examplicity — Differentiation and applications (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/differentiation-and-applications) — diagram-led summary of the same thirteen sub-topics.
- [zNotes CAIE AS Level Mathematics 9709 hub](https://znotes.org/) — concise theory cross-check.
- [PapaCambridge — 9709 AS & A Level past papers](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real papers and mark schemes for this topic.
- [Physics & Maths Tutor — CIE Paper 1 topic questions](https://www.physicsandmathstutor.com/a-level-maths-papers/cie-paper-1/) — topic-sorted question banks with mark schemes.
- [Save My Exams — CIE AS Maths Pure 1 revision notes](https://www.savemyexams.com/as/maths/cie/20/pure-1/revision-notes/) — alternative explanations for the chain rule and connected rates.
- [Cambridge International — 9709 syllabus & past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — the authoritative syllabus document and official past papers/examiner reports.

**About the sources:** the theory and the original practice set are built on the syllabus's own stated examples (the $y=x^3$ chord-gradient illustration and the $y=\sqrt{2x^3+5}$ chain-rule example are Cambridge's own public teaching guidance) and the official Cambridge syllabus. In the verified sets, R13, R14 and R15 (Chapter 7 set) carry exact Cambridge citations (Paper 11: June 2010 Q7, November 2010 Q10, November 2012 Q11), and S2, S4, S5, S6, S8, S9, S10 and S12 (Chapter 8 set) carry eight more (Paper 11: November 2012 Q3, June 2012 Q4, June 2015 Q2, June 2016 Q5, November 2011 Q7, November 2015 Q5, November 2010 Q8, November 2013 Q8). The remaining R- and S-questions come from the same end-of-chapter review sets, which did not print a citation for them.
