# Chapter 4 — Friction

**Paper:** Mechanics (9709/4) · **Coursebook chapter 4** (of 9) · **Cambridge 9709 syllabus reference:** the remainder of 4.1 Forces and equilibrium (contact force, limiting friction, coefficient of friction) together with the rough-inclined-plane part of 4.4 Newton's laws of motion.

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Contact force as normal + frictional components (4.1) | Step 1 |
| Limiting friction, limiting equilibrium, coefficient of friction, $F=\mu R$ or $F\leq\mu R$ (4.1) | Step 2 |
| Motion on a rough plane, incl. different acceleration moving up vs. down (4.4) | Steps 4–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Contact force on a rough surface | Two parts: $R$ (normal reaction, at right angles to the surface) and $F$ (friction, along the surface). |
| At rest, not about to slip | $F\leq\mu R$. Friction is only as big as it needs to be. Find it by resolving. |
| About to slip ("limiting") | $F=\mu R$. Friction is at its maximum. |
| Sliding | $F=\mu R$ exactly, acting against the direction of motion. |
| Will it stay still on a rough slope (no other force)? | If $\mu\geq\tan\theta$, it stays still. If $\mu<\tan\theta$, it slides down. |
| Moving **up** a rough slope | Deceleration $=g\sin\theta+\mu g\cos\theta$ |
| Moving **down** a rough slope | Acceleration $=g\sin\theta-\mu g\cos\theta$ (only when $\tan\theta>\mu$) |

---

## Why this matters

In [Chapter 3](03-Forces-in-Two-Dimensions.md) every surface was smooth. Now surfaces can be **rough**, so friction acts. Every friction question asks two things:
1. Is friction at its maximum (is the object sliding or about to slide)?
2. Which way does friction act?

**Links to other chapters:**
- **Chapter 3:** you find the normal reaction $R$ exactly as before. Friction is one extra force along the surface.
- **Chapter 2:** a resistance used to be given as a number. Now you can work it out as $\mu R$.
- **Chapter 5:** connected particles often have one particle on a rough surface.

---

## Concept breakdown — smallest step first

### Step 1 — Contact force: normal and frictional components

On a rough surface, the contact force has two parts:
- the **normal reaction** $R$, at right angles to the surface, pushing the object away from it;
- the **friction** $F$, along the surface, acting against the way the object moves (or would move).

This is the same split as in [Chapter 3](03-Forces-in-Two-Dimensions.md#step-3--contact-force-the-normal-reaction-smooth-surfaces), but now $F$ is not zero.

<figure class="graph" id="fig-m4-contact">
<svg viewBox="0 0 460 400" width="100%" role="img" aria-label="A block on a rough surface with the normal reaction R of 40 N upwards and the friction F of 30 N to the left, drawn to a scale of 10 N per unit, and their resultant, the contact force of 50 N, along the diagonal of the rectangle they make.">
<g class="panel" data-frame="-5 3 -1 6 50 40 360 315">
<path class="dim" d="M230 328L320 328"/>
<path class="dim" d="M320 328L320 292"/>
<path class="dim" d="M320 292L230 292"/>
<path class="dim" d="M230 292L230 328"/>
<path class="guide-arrow" d="M275 292L275 112"/>
<path class="guide-arrow-head" d="M275 112L278.5 120.3L271.5 120.3Z"/>
<path class="guide-arrow" d="M230 310L95 310"/>
<path class="guide-arrow-head" d="M95 310L103.3 306.5L103.3 313.5Z"/>
<path class="guide-arrow" d="M275 292L140 112"/>
<path class="guide-arrow-head" d="M140 112L147.8 116.5L142.2 120.7Z"/>
<path class="guide" d="M140 112L140 292"/>
<path class="guide" d="M140 112L275 112"/>
<text class="label label-sm" x="283" y="116" text-anchor="start">R = 40 N</text>
<text class="label label-sm" x="162.5" y="328" text-anchor="middle">F = 30 N</text>
<text class="label label-sm label-work" x="203.5" y="198" text-anchor="end">C = 50 N</text>
<text class="label label-sm" x="230" y="377" text-anchor="middle">tan α = F/R = 3/4</text>
</g>
</svg>
<figcaption><strong>Contact force = normal reaction + friction.</strong> R acts at right angles to the surface and F along it, so the total contact force is C = √(R² + F²) = 50 N, tilted from the normal by α with tan α = F/R = 3/4. Friction is the part along the surface; it cannot exceed μR.</figcaption>
</figure>

### Step 2 — Limiting friction, limiting equilibrium, and kinetic friction

When an object is at rest, friction is only as large as it needs to be to stop motion, up to a maximum:
$$F\leq\mu R$$
The number $\mu$ is the **coefficient of friction**. It measures how rough the surface is.

- **Limiting friction** means friction has reached its maximum, $F=\mu R$.
- **Limiting equilibrium** means the object is still at rest but just about to slip.
- Exam phrases such as **"about to slip"** or **"on the point of moving"** mean: write $F=\mu R$.

Once an object is **sliding**, friction is exactly $F=\mu R$, and it acts against the direction of motion. You use this in every $F=ma$ problem with friction (Steps 4–5).

<figure class="graph" id="fig-m4-f-vs-p">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="Friction force F plotted against a horizontal pull P on a 10 kg block with coefficient of friction 0.4. F rises along F equals P up to 40 N, the limiting value, and then stays at 40 N while the block moves.">
<g class="panel" data-frame="-5 95 -6 60 60 40 440 300">
<path class="axis" d="M60 312.7H500"/>
<path class="axis" d="M82 340V40"/>
<path class="axis-head" d="M507 312.7L497 308.2L497 317.2Z"/>
<path class="axis-head" d="M82 33L77.5 43L86.5 43Z"/>
<text class="label label-sm" x="504" y="332.7" text-anchor="end">P (N)</text>
<text class="label label-sm" x="92" y="44">F (N)</text>
<path class="tick" d="M170 309.2V316.2"/>
<text class="tick-num" x="170" y="330.7" text-anchor="middle">20</text>
<path class="tick" d="M258 309.2V316.2"/>
<text class="tick-num" x="258" y="330.7" text-anchor="middle">40</text>
<path class="tick" d="M346 309.2V316.2"/>
<text class="tick-num" x="346" y="330.7" text-anchor="middle">60</text>
<path class="tick" d="M434 309.2V316.2"/>
<text class="tick-num" x="434" y="330.7" text-anchor="middle">80</text>
<path class="tick" d="M78.5 221.8H85.5"/>
<text class="tick-num" x="71" y="225.8" text-anchor="end">20</text>
<path class="tick" d="M78.5 130.9H85.5"/>
<text class="tick-num" x="71" y="134.9" text-anchor="end">40</text>
<text class="tick-num" x="74" y="329.7" text-anchor="end">0</text>
<path class="guide" d="M258 312.7L258 130.9"/>
<path class="dim" d="M82 130.9L478 130.9"/>
<path class="curve" data-fn="line:1,0" d="M82 312.7L82.7 312L83.5 311.2L84.2 310.5L84.9 309.7L85.7 308.9L86.4 308.2L87.1 307.4L87.9 306.7L88.6 305.9L89.3 305.2L90.1 304.4L90.8 303.6L91.5 302.9L92.3 302.1L93 301.4L93.7 300.6L94.5 299.8L95.2 299.1L95.9 298.3L96.7 297.6L97.4 296.8L98.1 296.1L98.9 295.3L99.6 294.5L100.3 293.8L101.1 293L101.8 292.3L102.5 291.5L103.3 290.8L104 290L104.7 289.2L105.5 288.5L106.2 287.7L106.9 287L107.7 286.2L108.4 285.5L109.1 284.7L109.9 283.9L110.6 283.2L111.3 282.4L112.1 281.7L112.8 280.9L113.5 280.2L114.3 279.4L115 278.6L115.7 277.9L116.5 277.1L117.2 276.4L117.9 275.6L118.7 274.8L119.4 274.1L120.1 273.3L120.9 272.6L121.6 271.8L122.3 271.1L123.1 270.3L123.8 269.5L124.5 268.8L125.3 268L126 267.3L126.7 266.5L127.5 265.8L128.2 265L128.9 264.2L129.7 263.5L130.4 262.7L131.1 262L131.9 261.2L132.6 260.5L133.3 259.7L134.1 258.9L134.8 258.2L135.5 257.4L136.3 256.7L137 255.9L137.7 255.2L138.5 254.4L139.2 253.6L139.9 252.9L140.7 252.1L141.4 251.4L142.1 250.6L142.9 249.8L143.6 249.1L144.3 248.3L145.1 247.6L145.8 246.8L146.5 246.1L147.3 245.3L148 244.5L148.7 243.8L149.5 243L150.2 242.3L150.9 241.5L151.7 240.8L152.4 240L153.1 239.2L153.9 238.5L154.6 237.7L155.3 237L156.1 236.2L156.8 235.5L157.5 234.7L158.3 233.9L159 233.2L159.7 232.4L160.5 231.7L161.2 230.9L161.9 230.2L162.7 229.4L163.4 228.6L164.1 227.9L164.9 227.1L165.6 226.4L166.3 225.6L167.1 224.8L167.8 224.1L168.5 223.3L169.3 222.6L170 221.8L170.7 221.1L171.5 220.3L172.2 219.5L172.9 218.8L173.7 218L174.4 217.3L175.1 216.5L175.9 215.8L176.6 215L177.3 214.2L178.1 213.5L178.8 212.7L179.5 212L180.3 211.2L181 210.5L181.7 209.7L182.5 208.9L183.2 208.2L183.9 207.4L184.7 206.7L185.4 205.9L186.1 205.2L186.9 204.4L187.6 203.6L188.3 202.9L189.1 202.1L189.8 201.4L190.5 200.6L191.3 199.8L192 199.1L192.7 198.3L193.5 197.6L194.2 196.8L194.9 196.1L195.7 195.3L196.4 194.5L197.1 193.8L197.9 193L198.6 192.3L199.3 191.5L200.1 190.8L200.8 190L201.5 189.2L202.3 188.5L203 187.7L203.7 187L204.5 186.2L205.2 185.5L205.9 184.7L206.7 183.9L207.4 183.2L208.1 182.4L208.9 181.7L209.6 180.9L210.3 180.2L211.1 179.4L211.8 178.6L212.5 177.9L213.3 177.1L214 176.4L214.7 175.6L215.5 174.8L216.2 174.1L216.9 173.3L217.7 172.6L218.4 171.8L219.1 171.1L219.9 170.3L220.6 169.5L221.3 168.8L222.1 168L222.8 167.3L223.5 166.5L224.3 165.8L225 165L225.7 164.2L226.5 163.5L227.2 162.7L227.9 162L228.7 161.2L229.4 160.5L230.1 159.7L230.9 158.9L231.6 158.2L232.3 157.4L233.1 156.7L233.8 155.9L234.5 155.2L235.3 154.4L236 153.6L236.7 152.9L237.5 152.1L238.2 151.4L238.9 150.6L239.7 149.8L240.4 149.1L241.1 148.3L241.9 147.6L242.6 146.8L243.3 146.1L244.1 145.3L244.8 144.5L245.5 143.8L246.3 143L247 142.3L247.7 141.5L248.5 140.8L249.2 140L249.9 139.2L250.7 138.5L251.4 137.7L252.1 137L252.9 136.2L253.6 135.5L254.3 134.7L255.1 133.9L255.8 133.2L256.5 132.4L257.3 131.7L258 130.9"/>
<path class="curve-2" data-fn="line:0,40" d="M258 130.9L258.9 130.9L259.8 130.9L260.8 130.9L261.7 130.9L262.6 130.9L263.5 130.9L264.4 130.9L265.3 130.9L266.2 130.9L267.2 130.9L268.1 130.9L269 130.9L269.9 130.9L270.8 130.9L271.8 130.9L272.7 130.9L273.6 130.9L274.5 130.9L275.4 130.9L276.3 130.9L277.2 130.9L278.2 130.9L279.1 130.9L280 130.9L280.9 130.9L281.8 130.9L282.8 130.9L283.7 130.9L284.6 130.9L285.5 130.9L286.4 130.9L287.3 130.9L288.2 130.9L289.2 130.9L290.1 130.9L291 130.9L291.9 130.9L292.8 130.9L293.8 130.9L294.7 130.9L295.6 130.9L296.5 130.9L297.4 130.9L298.3 130.9L299.2 130.9L300.2 130.9L301.1 130.9L302 130.9L302.9 130.9L303.8 130.9L304.8 130.9L305.7 130.9L306.6 130.9L307.5 130.9L308.4 130.9L309.3 130.9L310.2 130.9L311.2 130.9L312.1 130.9L313 130.9L313.9 130.9L314.8 130.9L315.8 130.9L316.7 130.9L317.6 130.9L318.5 130.9L319.4 130.9L320.3 130.9L321.2 130.9L322.2 130.9L323.1 130.9L324 130.9L324.9 130.9L325.8 130.9L326.8 130.9L327.7 130.9L328.6 130.9L329.5 130.9L330.4 130.9L331.3 130.9L332.2 130.9L333.2 130.9L334.1 130.9L335 130.9L335.9 130.9L336.8 130.9L337.8 130.9L338.7 130.9L339.6 130.9L340.5 130.9L341.4 130.9L342.3 130.9L343.2 130.9L344.2 130.9L345.1 130.9L346 130.9L346.9 130.9L347.8 130.9L348.8 130.9L349.7 130.9L350.6 130.9L351.5 130.9L352.4 130.9L353.3 130.9L354.2 130.9L355.2 130.9L356.1 130.9L357 130.9L357.9 130.9L358.8 130.9L359.8 130.9L360.7 130.9L361.6 130.9L362.5 130.9L363.4 130.9L364.3 130.9L365.2 130.9L366.2 130.9L367.1 130.9L368 130.9L368.9 130.9L369.8 130.9L370.8 130.9L371.7 130.9L372.6 130.9L373.5 130.9L374.4 130.9L375.3 130.9L376.2 130.9L377.2 130.9L378.1 130.9L379 130.9L379.9 130.9L380.8 130.9L381.8 130.9L382.7 130.9L383.6 130.9L384.5 130.9L385.4 130.9L386.3 130.9L387.2 130.9L388.2 130.9L389.1 130.9L390 130.9L390.9 130.9L391.8 130.9L392.8 130.9L393.7 130.9L394.6 130.9L395.5 130.9L396.4 130.9L397.3 130.9L398.2 130.9L399.2 130.9L400.1 130.9L401 130.9L401.9 130.9L402.8 130.9L403.8 130.9L404.7 130.9L405.6 130.9L406.5 130.9L407.4 130.9L408.3 130.9L409.2 130.9L410.2 130.9L411.1 130.9L412 130.9L412.9 130.9L413.8 130.9L414.8 130.9L415.7 130.9L416.6 130.9L417.5 130.9L418.4 130.9L419.3 130.9L420.2 130.9L421.2 130.9L422.1 130.9L423 130.9L423.9 130.9L424.8 130.9L425.8 130.9L426.7 130.9L427.6 130.9L428.5 130.9L429.4 130.9L430.3 130.9L431.2 130.9L432.2 130.9L433.1 130.9L434 130.9L434.9 130.9L435.8 130.9L436.8 130.9L437.7 130.9L438.6 130.9L439.5 130.9L440.4 130.9L441.3 130.9L442.2 130.9L443.2 130.9L444.1 130.9L445 130.9L445.9 130.9L446.8 130.9L447.8 130.9L448.7 130.9L449.6 130.9L450.5 130.9L451.4 130.9L452.3 130.9L453.2 130.9L454.2 130.9L455.1 130.9L456 130.9L456.9 130.9L457.8 130.9L458.8 130.9L459.7 130.9L460.6 130.9L461.5 130.9L462.4 130.9L463.3 130.9L464.2 130.9L465.2 130.9L466.1 130.9L467 130.9L467.9 130.9L468.8 130.9L469.8 130.9L470.7 130.9L471.6 130.9L472.5 130.9L473.4 130.9L474.3 130.9L475.2 130.9L476.2 130.9L477.1 130.9L478 130.9"/>
<circle class="point" data-id="static" cx="170" cy="221.8" r="4.6"/>
<circle class="point-key" data-id="limit" cx="258" cy="130.9" r="4.6"/>
<circle class="point" data-id="moving" cx="346" cy="130.9" r="4.6"/>
<text class="label label-sm" x="178" y="239.8" text-anchor="start">F = P (equilibrium)</text>
<text class="label label-sm label-work" x="250" y="120.9" text-anchor="end">limiting: F = μR = 40</text>
<text class="label label-sm" x="352" y="152.9" text-anchor="start">kinetic: F = 40, a = (60 − 40)/10 = 2</text>
</g>
</svg>
<figcaption><strong>Friction matches the pull until it reaches its limit.</strong> R = 100 N, so the limit is μR = 0.4 × 100 = 40 N. For P ≤ 40 the block is in equilibrium and F = P (not μR!). Once P &gt; 40 it slides, F = μR = 40 N exactly, and a = (P − 40)/10: at P = 60 N, a = 2 m s⁻².</figcaption>
</figure>

### Step 3 — Friction on a horizontal plane

Use the resolving method from [Chapter 3](03-Forces-in-Two-Dimensions.md):
1. Resolve at right angles to the surface to find $R$. A pull at an angle changes $R$.
2. Resolve along the surface.
3. Then:
   - **about to slip:** use $F=\mu R$;
   - **at rest (not limiting):** find $F$ from the equilibrium equation, and check $F\leq\mu R$ if asked;
   - **moving:** use $F=\mu R$ and $F_{\text{net}}=ma$ (Example 3).

<figure class="graph" id="fig-m4-largest-pull">
<svg viewBox="0 0 440 500" width="100%" role="img" aria-label="A 100 N block pulled by a 50 N force at an angle, drawn at a scale of 10 N per unit: the pull has a horizontal part of 30 N and a vertical part of 40 N. The normal reaction is reduced to 60 N and the friction of 30 N to the left is exactly 0.5 times that: the block is about to slip.">
<g class="panel" data-frame="-8 8 -11 8 50 56 320 380">
<path class="dim" d="M190 226L230 226"/>
<path class="dim" d="M230 226L230 206"/>
<path class="dim" d="M230 206L190 206"/>
<path class="dim" d="M190 206L190 226"/>
<path class="guide-arrow" d="M230 216L290 136"/>
<path class="guide-arrow-head" d="M290 136L287.8 144.7L282.2 140.5Z"/>
<path class="guide-arrow" d="M210 206L210 86"/>
<path class="guide-arrow-head" d="M210 86L213.5 94.3L206.5 94.3Z"/>
<path class="guide-arrow" d="M210 226L210 426"/>
<path class="guide-arrow-head" d="M210 426L206.5 417.7L213.5 417.7Z"/>
<path class="guide-arrow" d="M190 216L130 216"/>
<path class="guide-arrow-head" d="M130 216L138.3 212.5L138.3 219.5Z"/>
<path class="guide" d="M290 136L290 216"/>
<path class="guide" d="M230 216L290 216"/>
<text class="label label-sm label-work" x="286" y="128" text-anchor="end">P = 50 N</text>
<text class="label label-sm" x="218" y="90" text-anchor="start">R = 60 N</text>
<text class="label label-sm" x="218" y="430" text-anchor="start">W = 100 N</text>
<text class="label label-sm" x="130" y="234" text-anchor="start">F = 30 N</text>
<text class="label label-sm label-work" x="210" y="458" text-anchor="middle">P cos θ = F = μR, R = 100 − P sin θ</text>
</g>
</svg>
<figcaption><strong>The pull also lifts the block, so R shrinks.</strong> Limiting: P cos θ = μR with R = W − P sin θ. With cos θ = 0.6, sin θ = 0.8, μ = 0.5, W = 100: 0.6P = 0.5(100 − 0.8P), so P = 50 N, R = 60 N, F = 30 N. A larger pull makes the block slide.</figcaption>
</figure>

<figure class="graph" id="fig-m4-kinetic">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for a 10 kg block with friction coefficient 0.4. A 60 N pull gives acceleration 2 m/s squared for 4 s, reaching 8 m/s. When the pull is removed, friction alone decelerates it at 4 m/s squared, so it stops after a further 2 s.">
<g class="panel" data-frame="-1 8 -2 10 60 40 440 300">
<polygon class="shade" points="108.9,290.0 304.4,90.0 304.4,290.0"/>
<polygon class="shade-2" points="304.4,290.0 304.4,90.0 402.2,290.0"/>
<path class="axis" d="M60 290H500"/>
<path class="axis" d="M108.9 340V40"/>
<path class="axis-head" d="M507 290L497 285.5L497 294.5Z"/>
<path class="axis-head" d="M108.9 33L104.4 43L113.4 43Z"/>
<text class="label label-sm" x="504" y="310" text-anchor="end">t (s)</text>
<text class="label label-sm" x="118.9" y="44">v (m/s)</text>
<path class="tick" d="M304.4 286.5V293.5"/>
<text class="tick-num" x="304.4" y="308" text-anchor="middle">4</text>
<path class="tick" d="M402.2 286.5V293.5"/>
<text class="tick-num" x="402.2" y="308" text-anchor="middle">6</text>
<path class="tick" d="M105.4 90H112.4"/>
<text class="tick-num" x="97.9" y="94" text-anchor="end">8</text>
<text class="tick-num" x="100.9" y="307" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:2,0" d="M108.9 290L109.7 289.2L110.5 288.3L111.3 287.5L112.1 286.7L113 285.8L113.8 285L114.6 284.2L115.4 283.3L116.2 282.5L117 281.7L117.9 280.8L118.7 280L119.5 279.2L120.3 278.3L121.1 277.5L121.9 276.7L122.7 275.8L123.6 275L124.4 274.2L125.2 273.3L126 272.5L126.8 271.7L127.6 270.8L128.4 270L129.3 269.2L130.1 268.3L130.9 267.5L131.7 266.7L132.5 265.8L133.3 265L134.1 264.2L135 263.3L135.8 262.5L136.6 261.7L137.4 260.8L138.2 260L139 259.2L139.9 258.3L140.7 257.5L141.5 256.7L142.3 255.8L143.1 255L143.9 254.2L144.7 253.3L145.6 252.5L146.4 251.7L147.2 250.8L148 250L148.8 249.2L149.6 248.3L150.4 247.5L151.3 246.7L152.1 245.8L152.9 245L153.7 244.2L154.5 243.3L155.3 242.5L156.1 241.7L157 240.8L157.8 240L158.6 239.2L159.4 238.3L160.2 237.5L161 236.7L161.9 235.8L162.7 235L163.5 234.2L164.3 233.3L165.1 232.5L165.9 231.7L166.7 230.8L167.6 230L168.4 229.2L169.2 228.3L170 227.5L170.8 226.7L171.6 225.8L172.4 225L173.3 224.2L174.1 223.3L174.9 222.5L175.7 221.7L176.5 220.8L177.3 220L178.1 219.2L179 218.3L179.8 217.5L180.6 216.7L181.4 215.8L182.2 215L183 214.2L183.9 213.3L184.7 212.5L185.5 211.7L186.3 210.8L187.1 210L187.9 209.2L188.7 208.3L189.6 207.5L190.4 206.7L191.2 205.8L192 205L192.8 204.2L193.6 203.3L194.4 202.5L195.3 201.7L196.1 200.8L196.9 200L197.7 199.2L198.5 198.3L199.3 197.5L200.1 196.7L201 195.8L201.8 195L202.6 194.2L203.4 193.3L204.2 192.5L205 191.7L205.9 190.8L206.7 190L207.5 189.2L208.3 188.3L209.1 187.5L209.9 186.7L210.7 185.8L211.6 185L212.4 184.2L213.2 183.3L214 182.5L214.8 181.7L215.6 180.8L216.4 180L217.3 179.2L218.1 178.3L218.9 177.5L219.7 176.7L220.5 175.8L221.3 175L222.1 174.2L223 173.3L223.8 172.5L224.6 171.7L225.4 170.8L226.2 170L227 169.2L227.9 168.3L228.7 167.5L229.5 166.7L230.3 165.8L231.1 165L231.9 164.2L232.7 163.3L233.6 162.5L234.4 161.7L235.2 160.8L236 160L236.8 159.2L237.6 158.3L238.4 157.5L239.3 156.7L240.1 155.8L240.9 155L241.7 154.2L242.5 153.3L243.3 152.5L244.1 151.7L245 150.8L245.8 150L246.6 149.2L247.4 148.3L248.2 147.5L249 146.7L249.9 145.8L250.7 145L251.5 144.2L252.3 143.3L253.1 142.5L253.9 141.7L254.7 140.8L255.6 140L256.4 139.2L257.2 138.3L258 137.5L258.8 136.7L259.6 135.8L260.4 135L261.3 134.2L262.1 133.3L262.9 132.5L263.7 131.7L264.5 130.8L265.3 130L266.1 129.2L267 128.3L267.8 127.5L268.6 126.7L269.4 125.8L270.2 125L271 124.2L271.9 123.3L272.7 122.5L273.5 121.7L274.3 120.8L275.1 120L275.9 119.2L276.7 118.3L277.6 117.5L278.4 116.7L279.2 115.8L280 115L280.8 114.2L281.6 113.3L282.4 112.5L283.3 111.7L284.1 110.8L284.9 110L285.7 109.2L286.5 108.3L287.3 107.5L288.1 106.7L289 105.8L289.8 105L290.6 104.2L291.4 103.3L292.2 102.5L293 101.7L293.9 100.8L294.7 100L295.5 99.2L296.3 98.3L297.1 97.5L297.9 96.7L298.7 95.8L299.6 95L300.4 94.2L301.2 93.3L302 92.5L302.8 91.7L303.6 90.8L304.4 90"/>
<path class="curve-2" data-fn="line:-4,24" d="M304.4 90L304.9 90.8L305.3 91.7L305.7 92.5L306.1 93.3L306.5 94.2L306.9 95L307.3 95.8L307.7 96.7L308.1 97.5L308.5 98.3L308.9 99.2L309.3 100L309.7 100.8L310.1 101.7L310.6 102.5L311 103.3L311.4 104.2L311.8 105L312.2 105.8L312.6 106.7L313 107.5L313.4 108.3L313.8 109.2L314.2 110L314.6 110.8L315 111.7L315.4 112.5L315.9 113.3L316.3 114.2L316.7 115L317.1 115.8L317.5 116.7L317.9 117.5L318.3 118.3L318.7 119.2L319.1 120L319.5 120.8L319.9 121.7L320.3 122.5L320.7 123.3L321.1 124.2L321.6 125L322 125.8L322.4 126.7L322.8 127.5L323.2 128.3L323.6 129.2L324 130L324.4 130.8L324.8 131.7L325.2 132.5L325.6 133.3L326 134.2L326.4 135L326.9 135.8L327.3 136.7L327.7 137.5L328.1 138.3L328.5 139.2L328.9 140L329.3 140.8L329.7 141.7L330.1 142.5L330.5 143.3L330.9 144.2L331.3 145L331.7 145.8L332.1 146.7L332.6 147.5L333 148.3L333.4 149.2L333.8 150L334.2 150.8L334.6 151.7L335 152.5L335.4 153.3L335.8 154.2L336.2 155L336.6 155.8L337 156.7L337.4 157.5L337.9 158.3L338.3 159.2L338.7 160L339.1 160.8L339.5 161.7L339.9 162.5L340.3 163.3L340.7 164.2L341.1 165L341.5 165.8L341.9 166.7L342.3 167.5L342.7 168.3L343.1 169.2L343.6 170L344 170.8L344.4 171.7L344.8 172.5L345.2 173.3L345.6 174.2L346 175L346.4 175.8L346.8 176.7L347.2 177.5L347.6 178.3L348 179.2L348.4 180L348.9 180.8L349.3 181.7L349.7 182.5L350.1 183.3L350.5 184.2L350.9 185L351.3 185.8L351.7 186.7L352.1 187.5L352.5 188.3L352.9 189.2L353.3 190L353.7 190.8L354.1 191.7L354.6 192.5L355 193.3L355.4 194.2L355.8 195L356.2 195.8L356.6 196.7L357 197.5L357.4 198.3L357.8 199.2L358.2 200L358.6 200.8L359 201.7L359.4 202.5L359.9 203.3L360.3 204.2L360.7 205L361.1 205.8L361.5 206.7L361.9 207.5L362.3 208.3L362.7 209.2L363.1 210L363.5 210.8L363.9 211.7L364.3 212.5L364.7 213.3L365.1 214.2L365.6 215L366 215.8L366.4 216.7L366.8 217.5L367.2 218.3L367.6 219.2L368 220L368.4 220.8L368.8 221.7L369.2 222.5L369.6 223.3L370 224.2L370.4 225L370.9 225.8L371.3 226.7L371.7 227.5L372.1 228.3L372.5 229.2L372.9 230L373.3 230.8L373.7 231.7L374.1 232.5L374.5 233.3L374.9 234.2L375.3 235L375.7 235.8L376.1 236.7L376.6 237.5L377 238.3L377.4 239.2L377.8 240L378.2 240.8L378.6 241.7L379 242.5L379.4 243.3L379.8 244.2L380.2 245L380.6 245.8L381 246.7L381.4 247.5L381.9 248.3L382.3 249.2L382.7 250L383.1 250.8L383.5 251.7L383.9 252.5L384.3 253.3L384.7 254.2L385.1 255L385.5 255.8L385.9 256.7L386.3 257.5L386.7 258.3L387.1 259.2L387.6 260L388 260.8L388.4 261.7L388.8 262.5L389.2 263.3L389.6 264.2L390 265L390.4 265.8L390.8 266.7L391.2 267.5L391.6 268.3L392 269.2L392.4 270L392.9 270.8L393.3 271.7L393.7 272.5L394.1 273.3L394.5 274.2L394.9 275L395.3 275.8L395.7 276.7L396.1 277.5L396.5 278.3L396.9 279.2L397.3 280L397.7 280.8L398.1 281.7L398.6 282.5L399 283.3L399.4 284.2L399.8 285L400.2 285.8L400.6 286.7L401 287.5L401.4 288.3L401.8 289.2L402.2 290"/>
<circle class="point-key" data-id="peak" cx="304.4" cy="90" r="4.6"/>
<circle class="point" data-id="stop" cx="402.2" cy="290" r="4.6"/>
<text class="label label-sm" x="118.7" y="60" text-anchor="start">pulled: 60 − 40 = 10a</text>
<text class="label label-sm label-work" x="118.7" y="85" text-anchor="start">a = 2</text>
<text class="label label-sm" x="333.8" y="110" text-anchor="start">released: −40 = 10a</text>
<text class="label label-sm label-work" x="333.8" y="135" text-anchor="start">a = −4</text>
<text class="label label-sm" x="231.1" y="235" text-anchor="middle">16 m</text>
<text class="label label-sm" x="338.7" y="260" text-anchor="middle">8 m</text>
</g>
</svg>
<figcaption><strong>Kinetic friction stays 40 N in both stages; only the other forces change.</strong> Pulled: 60 − 40 = 10a gives a = 2. Released: −40 = 10a gives a = −4 (friction alone slows it). Total distance = 16 + 8 = 24 m.</figcaption>
</figure>

### Step 4 — Rough inclined planes: equilibrium

Resolve at right angles to the slope ($R=W\cos\theta$ when no other force presses into the slope) and along it.

With no other force acting, the object stays still if the maximum friction can balance the weight's pull down the slope:
$$\mu R\geq W\sin\theta, \quad\text{which is the same as}\quad \mu\geq\tan\theta$$
If a force holds the object on the slope, use the method of [Chapter 3, Step 4](03-Forces-in-Two-Dimensions.md#step-4--smooth-inclined-planes-equilibrium), with $F=\mu R$ when it is about to slip (Examples 4–6).

<figure class="graph graph--wide" id="fig-m4-incline-dir">
<svg viewBox="0 0 740 410" width="100%" role="img" aria-label="Two diagrams of a 100 N block on a rough slope, drawn to a scale of 20 N per unit. Left: the block is at rest, tending to slide down, so friction of 60 N points up the slope. Right: a 140 N pull drags it up the slope, so friction of 40 N points down the slope.">
<g class="panel" data-frame="-1 11 -2 9 30 56 330 300">
<text class="panel-title" x="195" y="44" text-anchor="middle">at rest</text>
<path class="axis" d="M30 301.5H360"/>
<path class="axis" d="M57.5 356V56"/>
<path class="axis-head" d="M367 301.5L357 297L357 306Z"/>
<path class="axis-head" d="M57.5 49L53 59L62 59Z"/>
<text class="label label-sm" x="364" y="321.5" text-anchor="end">x</text>
<text class="label label-sm" x="67.5" y="60">y</text>
<text class="tick-num" x="49.5" y="318.5" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M57.5 301.5L58.6 300.6L59.8 299.8L60.9 298.9L62.1 298L63.2 297.2L64.4 296.3L65.5 295.5L66.7 294.6L67.8 293.8L69 292.9L70.1 292.1L71.2 291.2L72.4 290.4L73.5 289.5L74.7 288.7L75.8 287.8L77 287L78.1 286.1L79.3 285.3L80.4 284.4L81.6 283.6L82.7 282.7L83.9 281.9L85 281L86.1 280.1L87.3 279.3L88.4 278.4L89.6 277.6L90.7 276.7L91.9 275.9L93 275L94.2 274.2L95.3 273.3L96.5 272.5L97.6 271.6L98.8 270.8L99.9 269.9L101 269.1L102.2 268.2L103.3 267.4L104.5 266.5L105.6 265.7L106.8 264.8L107.9 264L109.1 263.1L110.2 262.2L111.4 261.4L112.5 260.5L113.6 259.7L114.8 258.8L115.9 258L117.1 257.1L118.2 256.3L119.4 255.4L120.5 254.6L121.7 253.7L122.8 252.9L124 252L125.1 251.2L126.2 250.3L127.4 249.5L128.5 248.6L129.7 247.8L130.8 246.9L132 246.1L133.1 245.2L134.3 244.4L135.4 243.5L136.6 242.6L137.7 241.8L138.9 240.9L140 240.1L141.1 239.2L142.3 238.4L143.4 237.5L144.6 236.7L145.7 235.8L146.9 235L148 234.1L149.2 233.3L150.3 232.4L151.5 231.6L152.6 230.7L153.8 229.9L154.9 229L156 228.2L157.2 227.3L158.3 226.5L159.5 225.6L160.6 224.8L161.8 223.9L162.9 223L164.1 222.2L165.2 221.3L166.4 220.5L167.5 219.6L168.6 218.8L169.8 217.9L170.9 217.1L172.1 216.2L173.2 215.4L174.4 214.5L175.5 213.7L176.7 212.8L177.8 212L179 211.1L180.1 210.3L181.2 209.4L182.4 208.6L183.5 207.7L184.7 206.9L185.8 206L187 205.1L188.1 204.3L189.3 203.4L190.4 202.6L191.6 201.7L192.7 200.9L193.9 200L195 199.2L196.1 198.3L197.3 197.5L198.4 196.6L199.6 195.8L200.7 194.9L201.9 194.1L203 193.2L204.2 192.4L205.3 191.5L206.5 190.7L207.6 189.8L208.8 189L209.9 188.1L211 187.2L212.2 186.4L213.3 185.5L214.5 184.7L215.6 183.8L216.8 183L217.9 182.1L219.1 181.3L220.2 180.4L221.4 179.6L222.5 178.7L223.6 177.9L224.8 177L225.9 176.2L227.1 175.3L228.2 174.5L229.4 173.6L230.5 172.8L231.7 171.9L232.8 171.1L234 170.2L235.1 169.4L236.2 168.5L237.4 167.6L238.5 166.8L239.7 165.9L240.8 165.1L242 164.2L243.1 163.4L244.3 162.5L245.4 161.7L246.6 160.8L247.7 160L248.9 159.1L250 158.3L251.1 157.4L252.3 156.6L253.4 155.7L254.6 154.9L255.7 154L256.9 153.2L258 152.3L259.2 151.5L260.3 150.6L261.5 149.8L262.6 148.9L263.8 148L264.9 147.2L266 146.3L267.2 145.5L268.3 144.6L269.5 143.8L270.6 142.9L271.8 142.1L272.9 141.2L274.1 140.4L275.2 139.5L276.4 138.7L277.5 137.8L278.6 137L279.8 136.1L280.9 135.3L282.1 134.4L283.2 133.6L284.4 132.7L285.5 131.9L286.7 131L287.8 130.1L289 129.3L290.1 128.4L291.2 127.6L292.4 126.7L293.5 125.9L294.7 125L295.8 124.2L297 123.3L298.1 122.5L299.3 121.6L300.4 120.8L301.6 119.9L302.7 119.1L303.9 118.2L305 117.4L306.1 116.5L307.3 115.7L308.4 114.8L309.6 114L310.7 113.1L311.9 112.2L313 111.4L314.2 110.5L315.3 109.7L316.5 108.8L317.6 108L318.8 107.1L319.9 106.3L321 105.4L322.2 104.6L323.3 103.7L324.5 102.9L325.6 102L326.8 101.2L327.9 100.3L329.1 99.5L330.2 98.6L331.4 97.8L332.5 96.9"/>
<path class="guide" d="M332.5 96.9L332.5 301.5"/>
<path class="guide" d="M57.5 301.5L332.5 301.5"/>
<path class="guide-arrow" d="M195 199.2L195 335.5"/>
<path class="guide-arrow-head" d="M195 335.5L191.5 327.3L198.5 327.3Z"/>
<path class="guide-arrow" d="M195 199.2L129 111.9"/>
<path class="guide-arrow-head" d="M129 111.9L136.8 116.4L131.2 120.6Z"/>
<path class="guide-arrow" d="M195 199.2L261 150.1"/>
<path class="guide-arrow-head" d="M261 150.1L256.4 157.9L252.3 152.2Z"/>
<circle class="point-key" data-id="block" cx="195" cy="199.2" r="4.6"/>
<text class="label label-sm" x="203" y="339.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm" x="123" y="107.9" text-anchor="end">R = 80 N</text>
<text class="label label-sm label-work" x="275" y="148.1" text-anchor="start">F = 60 N up</text>
<text class="label label-sm" x="195" y="378" text-anchor="middle">tends to slide down: F up the slope</text>
</g>
<g class="panel" data-frame="-1 11 -2 9 390 56 330 300">
<text class="panel-title" x="555" y="44" text-anchor="middle">sliding up</text>
<path class="axis" d="M390 301.5H720"/>
<path class="axis" d="M417.5 356V56"/>
<path class="axis-head" d="M727 301.5L717 297L717 306Z"/>
<path class="axis-head" d="M417.5 49L413 59L422 59Z"/>
<text class="label label-sm" x="724" y="321.5" text-anchor="end">x</text>
<text class="label label-sm" x="427.5" y="60">y</text>
<text class="tick-num" x="409.5" y="318.5" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M417.5 301.5L418.6 300.6L419.8 299.8L420.9 298.9L422.1 298L423.2 297.2L424.4 296.3L425.5 295.5L426.7 294.6L427.8 293.8L429 292.9L430.1 292.1L431.2 291.2L432.4 290.4L433.5 289.5L434.7 288.7L435.8 287.8L437 287L438.1 286.1L439.3 285.3L440.4 284.4L441.6 283.6L442.7 282.7L443.9 281.9L445 281L446.1 280.1L447.3 279.3L448.4 278.4L449.6 277.6L450.7 276.7L451.9 275.9L453 275L454.2 274.2L455.3 273.3L456.5 272.5L457.6 271.6L458.8 270.8L459.9 269.9L461 269.1L462.2 268.2L463.3 267.4L464.5 266.5L465.6 265.7L466.8 264.8L467.9 264L469.1 263.1L470.2 262.2L471.4 261.4L472.5 260.5L473.6 259.7L474.8 258.8L475.9 258L477.1 257.1L478.2 256.3L479.4 255.4L480.5 254.6L481.7 253.7L482.8 252.9L484 252L485.1 251.2L486.2 250.3L487.4 249.5L488.5 248.6L489.7 247.8L490.8 246.9L492 246.1L493.1 245.2L494.3 244.4L495.4 243.5L496.6 242.6L497.7 241.8L498.9 240.9L500 240.1L501.1 239.2L502.3 238.4L503.4 237.5L504.6 236.7L505.7 235.8L506.9 235L508 234.1L509.2 233.3L510.3 232.4L511.5 231.6L512.6 230.7L513.8 229.9L514.9 229L516 228.2L517.2 227.3L518.3 226.5L519.5 225.6L520.6 224.8L521.8 223.9L522.9 223L524.1 222.2L525.2 221.3L526.4 220.5L527.5 219.6L528.6 218.8L529.8 217.9L530.9 217.1L532.1 216.2L533.2 215.4L534.4 214.5L535.5 213.7L536.7 212.8L537.8 212L539 211.1L540.1 210.3L541.2 209.4L542.4 208.6L543.5 207.7L544.7 206.9L545.8 206L547 205.1L548.1 204.3L549.3 203.4L550.4 202.6L551.6 201.7L552.7 200.9L553.9 200L555 199.2L556.1 198.3L557.3 197.5L558.4 196.6L559.6 195.8L560.7 194.9L561.9 194.1L563 193.2L564.2 192.4L565.3 191.5L566.5 190.7L567.6 189.8L568.8 189L569.9 188.1L571 187.2L572.2 186.4L573.3 185.5L574.5 184.7L575.6 183.8L576.8 183L577.9 182.1L579.1 181.3L580.2 180.4L581.4 179.6L582.5 178.7L583.6 177.9L584.8 177L585.9 176.2L587.1 175.3L588.2 174.5L589.4 173.6L590.5 172.8L591.7 171.9L592.8 171.1L594 170.2L595.1 169.4L596.2 168.5L597.4 167.6L598.5 166.8L599.7 165.9L600.8 165.1L602 164.2L603.1 163.4L604.3 162.5L605.4 161.7L606.6 160.8L607.7 160L608.9 159.1L610 158.3L611.1 157.4L612.3 156.6L613.4 155.7L614.6 154.9L615.7 154L616.9 153.2L618 152.3L619.2 151.5L620.3 150.6L621.5 149.8L622.6 148.9L623.8 148L624.9 147.2L626 146.3L627.2 145.5L628.3 144.6L629.5 143.8L630.6 142.9L631.8 142.1L632.9 141.2L634.1 140.4L635.2 139.5L636.4 138.7L637.5 137.8L638.6 137L639.8 136.1L640.9 135.3L642.1 134.4L643.2 133.6L644.4 132.7L645.5 131.9L646.7 131L647.8 130.1L649 129.3L650.1 128.4L651.2 127.6L652.4 126.7L653.5 125.9L654.7 125L655.8 124.2L657 123.3L658.1 122.5L659.3 121.6L660.4 120.8L661.6 119.9L662.7 119.1L663.9 118.2L665 117.4L666.1 116.5L667.3 115.7L668.4 114.8L669.6 114L670.7 113.1L671.9 112.2L673 111.4L674.2 110.5L675.3 109.7L676.5 108.8L677.6 108L678.8 107.1L679.9 106.3L681 105.4L682.2 104.6L683.3 103.7L684.5 102.9L685.6 102L686.8 101.2L687.9 100.3L689.1 99.5L690.2 98.6L691.4 97.8L692.5 96.9"/>
<path class="guide" d="M692.5 96.9L692.5 301.5"/>
<path class="guide" d="M417.5 301.5L692.5 301.5"/>
<path class="guide-arrow" d="M555 199.2L555 335.5"/>
<path class="guide-arrow-head" d="M555 335.5L551.5 327.3L558.5 327.3Z"/>
<path class="guide-arrow" d="M555 199.2L489 111.9"/>
<path class="guide-arrow-head" d="M489 111.9L496.8 116.4L491.2 120.6Z"/>
<path class="guide-arrow" d="M555 199.2L709 84.6"/>
<path class="guide-arrow-head" d="M709 84.6L704.4 92.4L700.3 86.8Z"/>
<path class="guide-arrow" d="M555 199.2L511 231.9"/>
<path class="guide-arrow-head" d="M511 231.9L515.6 224.1L519.7 229.8Z"/>
<circle class="point-key" data-id="block" cx="555" cy="199.2" r="4.6"/>
<text class="label label-sm label-work" x="705" y="76.6" text-anchor="end">P = 140 N</text>
<text class="label label-sm" x="505" y="249.9" text-anchor="end">F = 40 N down</text>
<text class="label label-sm" x="563" y="339.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm" x="483" y="107.9" text-anchor="end">R = 80 N</text>
<text class="label label-sm" x="555" y="378" text-anchor="middle">moving up: F opposes the motion, down the slope</text>
</g>
</svg>
<figcaption><strong>Friction opposes the motion, or the tendency to move.</strong> At rest: F = W sin θ = 60 N up the slope, and it must not exceed μR = 40, so μ must be at least 0.75 for the block to stay put. Moving up: F = μR = 0.5 × 80 = 40 N down the slope; a = (140 − 60 − 40)/10 = 4 m s⁻².</figcaption>
</figure>

### Step 5 — Rough inclined planes: motion, and the up-vs-down asymmetry

Friction always acts against the direction of motion, so it **changes direction** when the object turns round:
- **moving up the slope:** gravity's part and friction both act down the slope. Deceleration $=g\sin\theta+\mu g\cos\theta$.
- **moving down the slope:** friction acts up the slope. Acceleration $=g\sin\theta-\mu g\cos\theta$. This only happens if $\tan\theta>\mu$. Otherwise the object stays still once it stops (Step 4).

So the same object has different accelerations going up and coming down the same rough slope (Examples 7–9).

<figure class="graph" id="fig-m4-slides-back">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for a block projected up a rough slope at 10 m/s, with up-slope as positive. The speed falls steeply to zero at t equals 1 (gradient minus 10), then becomes negative as it slides back down more gently (gradient minus 2).">
<g class="panel" data-frame="-0.5 4.5 -8 12 60 40 440 300">
<path class="axis" d="M60 220H500"/>
<path class="axis" d="M104 340V40"/>
<path class="axis-head" d="M507 220L497 215.5L497 224.5Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="240" text-anchor="end">t (s)</text>
<text class="label label-sm" x="114" y="44">v (m/s)</text>
<path class="tick" d="M192 216.5V223.5"/>
<text class="tick-num" x="192" y="238" text-anchor="middle">1</text>
<path class="tick" d="M280 216.5V223.5"/>
<text class="tick-num" x="280" y="238" text-anchor="middle">2</text>
<path class="tick" d="M368 216.5V223.5"/>
<text class="tick-num" x="368" y="238" text-anchor="middle">3</text>
<path class="tick" d="M456 216.5V223.5"/>
<text class="tick-num" x="456" y="238" text-anchor="middle">4</text>
<path class="tick" d="M100.5 295H107.5"/>
<text class="tick-num" x="93" y="299" text-anchor="end">−5</text>
<path class="tick" d="M100.5 70H107.5"/>
<text class="tick-num" x="93" y="74" text-anchor="end">10</text>
<text class="tick-num" x="96" y="237" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:-10,10" d="M104 70L104.4 70.6L104.7 71.3L105.1 71.9L105.5 72.5L105.8 73.1L106.2 73.8L106.6 74.4L106.9 75L107.3 75.6L107.7 76.2L108 76.9L108.4 77.5L108.8 78.1L109.1 78.8L109.5 79.4L109.9 80L110.2 80.6L110.6 81.2L111 81.9L111.3 82.5L111.7 83.1L112.1 83.8L112.4 84.4L112.8 85L113.2 85.6L113.5 86.2L113.9 86.9L114.3 87.5L114.6 88.1L115 88.8L115.4 89.4L115.7 90L116.1 90.6L116.5 91.2L116.8 91.9L117.2 92.5L117.6 93.1L117.9 93.8L118.3 94.4L118.7 95L119 95.6L119.4 96.2L119.8 96.9L120.1 97.5L120.5 98.1L120.9 98.8L121.2 99.4L121.6 100L122 100.6L122.3 101.2L122.7 101.9L123.1 102.5L123.4 103.1L123.8 103.8L124.2 104.4L124.5 105L124.9 105.6L125.3 106.2L125.6 106.9L126 107.5L126.4 108.1L126.7 108.8L127.1 109.4L127.5 110L127.8 110.6L128.2 111.2L128.6 111.9L128.9 112.5L129.3 113.1L129.7 113.8L130 114.4L130.4 115L130.8 115.6L131.1 116.3L131.5 116.9L131.9 117.5L132.2 118.1L132.6 118.8L133 119.4L133.3 120L133.7 120.6L134.1 121.3L134.4 121.9L134.8 122.5L135.2 123.1L135.5 123.8L135.9 124.4L136.3 125L136.6 125.6L137 126.2L137.4 126.9L137.7 127.5L138.1 128.1L138.5 128.8L138.8 129.4L139.2 130L139.6 130.6L139.9 131.2L140.3 131.9L140.7 132.5L141 133.1L141.4 133.8L141.8 134.4L142.1 135L142.5 135.6L142.9 136.2L143.2 136.9L143.6 137.5L144 138.1L144.3 138.8L144.7 139.4L145.1 140L145.4 140.6L145.8 141.2L146.2 141.9L146.5 142.5L146.9 143.1L147.3 143.8L147.6 144.4L148 145L148.4 145.6L148.7 146.2L149.1 146.9L149.5 147.5L149.8 148.1L150.2 148.8L150.6 149.4L150.9 150L151.3 150.6L151.7 151.2L152 151.9L152.4 152.5L152.8 153.1L153.1 153.8L153.5 154.4L153.9 155L154.2 155.6L154.6 156.2L155 156.9L155.3 157.5L155.7 158.1L156.1 158.8L156.4 159.4L156.8 160L157.2 160.6L157.5 161.2L157.9 161.9L158.3 162.5L158.6 163.1L159 163.8L159.4 164.4L159.7 165L160.1 165.6L160.5 166.2L160.8 166.9L161.2 167.5L161.6 168.1L161.9 168.7L162.3 169.4L162.7 170L163 170.6L163.4 171.2L163.8 171.9L164.1 172.5L164.5 173.1L164.9 173.8L165.2 174.4L165.6 175L166 175.6L166.3 176.3L166.7 176.9L167.1 177.5L167.4 178.1L167.8 178.8L168.2 179.4L168.5 180L168.9 180.6L169.3 181.3L169.6 181.9L170 182.5L170.4 183.1L170.7 183.8L171.1 184.4L171.5 185L171.8 185.6L172.2 186.2L172.6 186.9L172.9 187.5L173.3 188.1L173.7 188.8L174 189.4L174.4 190L174.8 190.6L175.1 191.2L175.5 191.9L175.9 192.5L176.2 193.1L176.6 193.8L177 194.4L177.3 195L177.7 195.6L178.1 196.2L178.4 196.9L178.8 197.5L179.2 198.1L179.5 198.7L179.9 199.4L180.3 200L180.6 200.6L181 201.2L181.4 201.9L181.7 202.5L182.1 203.1L182.5 203.8L182.8 204.4L183.2 205L183.6 205.6L183.9 206.2L184.3 206.9L184.7 207.5L185 208.1L185.4 208.8L185.8 209.4L186.1 210L186.5 210.6L186.9 211.2L187.2 211.9L187.6 212.5L188 213.1L188.3 213.8L188.7 214.4L189.1 215L189.4 215.6L189.8 216.2L190.2 216.9L190.5 217.5L190.9 218.1L191.3 218.8L191.6 219.4L192 220"/>
<path class="curve-2" data-fn="line:-2,2" d="M192 220L192.9 220.3L193.8 220.6L194.8 220.9L195.7 221.3L196.6 221.6L197.5 221.9L198.4 222.2L199.3 222.5L200.2 222.8L201.2 223.1L202.1 223.4L203 223.8L203.9 224.1L204.8 224.4L205.8 224.7L206.7 225L207.6 225.3L208.5 225.6L209.4 225.9L210.3 226.2L211.2 226.6L212.2 226.9L213.1 227.2L214 227.5L214.9 227.8L215.8 228.1L216.8 228.4L217.7 228.8L218.6 229.1L219.5 229.4L220.4 229.7L221.3 230L222.2 230.3L223.2 230.6L224.1 230.9L225 231.2L225.9 231.6L226.8 231.9L227.8 232.2L228.7 232.5L229.6 232.8L230.5 233.1L231.4 233.4L232.3 233.7L233.2 234.1L234.2 234.4L235.1 234.7L236 235L236.9 235.3L237.8 235.6L238.8 235.9L239.7 236.2L240.6 236.6L241.5 236.9L242.4 237.2L243.3 237.5L244.2 237.8L245.2 238.1L246.1 238.4L247 238.8L247.9 239.1L248.8 239.4L249.8 239.7L250.7 240L251.6 240.3L252.5 240.6L253.4 240.9L254.3 241.3L255.2 241.6L256.2 241.9L257.1 242.2L258 242.5L258.9 242.8L259.8 243.1L260.8 243.4L261.7 243.7L262.6 244.1L263.5 244.4L264.4 244.7L265.3 245L266.2 245.3L267.2 245.6L268.1 245.9L269 246.2L269.9 246.6L270.8 246.9L271.8 247.2L272.7 247.5L273.6 247.8L274.5 248.1L275.4 248.4L276.3 248.8L277.2 249.1L278.2 249.4L279.1 249.7L280 250L280.9 250.3L281.8 250.6L282.8 250.9L283.7 251.3L284.6 251.6L285.5 251.9L286.4 252.2L287.3 252.5L288.2 252.8L289.2 253.1L290.1 253.4L291 253.8L291.9 254.1L292.8 254.4L293.8 254.7L294.7 255L295.6 255.3L296.5 255.6L297.4 255.9L298.3 256.2L299.2 256.6L300.2 256.9L301.1 257.2L302 257.5L302.9 257.8L303.8 258.1L304.8 258.4L305.7 258.8L306.6 259.1L307.5 259.4L308.4 259.7L309.3 260L310.2 260.3L311.2 260.6L312.1 260.9L313 261.2L313.9 261.6L314.8 261.9L315.8 262.2L316.7 262.5L317.6 262.8L318.5 263.1L319.4 263.4L320.3 263.8L321.2 264.1L322.2 264.4L323.1 264.7L324 265L324.9 265.3L325.8 265.6L326.8 265.9L327.7 266.2L328.6 266.6L329.5 266.9L330.4 267.2L331.3 267.5L332.2 267.8L333.2 268.1L334.1 268.4L335 268.8L335.9 269.1L336.8 269.4L337.8 269.7L338.7 270L339.6 270.3L340.5 270.6L341.4 270.9L342.3 271.2L343.2 271.6L344.2 271.9L345.1 272.2L346 272.5L346.9 272.8L347.8 273.1L348.8 273.4L349.7 273.8L350.6 274.1L351.5 274.4L352.4 274.7L353.3 275L354.2 275.3L355.2 275.6L356.1 275.9L357 276.2L357.9 276.6L358.8 276.9L359.8 277.2L360.7 277.5L361.6 277.8L362.5 278.1L363.4 278.4L364.3 278.8L365.2 279.1L366.2 279.4L367.1 279.7L368 280L368.9 280.3L369.8 280.6L370.8 280.9L371.7 281.2L372.6 281.6L373.5 281.9L374.4 282.2L375.3 282.5L376.2 282.8L377.2 283.1L378.1 283.4L379 283.8L379.9 284.1L380.8 284.4L381.8 284.7L382.7 285L383.6 285.3L384.5 285.6L385.4 285.9L386.3 286.2L387.2 286.6L388.2 286.9L389.1 287.2L390 287.5L390.9 287.8L391.8 288.1L392.8 288.4L393.7 288.8L394.6 289.1L395.5 289.4L396.4 289.7L397.3 290L398.2 290.3L399.2 290.6L400.1 290.9L401 291.2L401.9 291.6L402.8 291.9L403.8 292.2L404.7 292.5L405.6 292.8L406.5 293.1L407.4 293.4L408.3 293.8L409.2 294.1L410.2 294.4L411.1 294.7L412 295"/>
<circle class="point" data-id="start" cx="104" cy="70" r="4.6"/>
<circle class="point-key" data-id="top" cx="192" cy="220" r="4.6"/>
<circle class="point" data-id="down" cx="412" cy="295" r="4.6"/>
<text class="label label-sm label-work" x="120.8" y="145" text-anchor="start">up: a = −10</text>
<text class="label label-sm" x="120.8" y="160" text-anchor="start">g(sin θ + μ cos θ)</text>
<text class="label label-sm label-work" x="227.2" y="298" text-anchor="start">back down: a = −2</text>
<text class="label label-sm" x="227.2" y="313" text-anchor="start">g(sin θ − μ cos θ)</text>
<text class="label label-sm" x="200" y="210" text-anchor="start">stops at t = 1</text>
</g>
</svg>
<figcaption><strong>The slope is steeper going up than coming down.</strong> Up: friction and gravity both act down the slope, a = −g(sin θ + μ cos θ) = −10(0.6 + 0.4) = −10. Back down (if it can): friction now acts up the slope, a = −g(sin θ − μ cos θ) = −10(0.6 − 0.4) = −2. It slides back only if tan θ &gt; μ (0.75 &gt; 0.5 here).</figcaption>
</figure>

**The angle of friction.**

- The **contact force** $C$ is the normal reaction and friction added together.
- It leans away from the normal by an angle $\alpha$, where $\tan\alpha=\dfrac FR$.
- Friction can never be more than $\mu R$, so $\tan\alpha\leq\mu$.
- When the block is about to slip, $\tan\alpha=\mu$. This largest angle is the **angle of friction** $\lambda$, with $\tan\lambda=\mu$.

**Result:** a block rests on a slope of angle $\theta$ whenever $\tan\theta\leq\mu$.

**The largest pull before slipping, when the pull is angled.**

An angled pull does two things: it pulls the block forward, and it lifts it a little, which changes $R$.

Block of weight $W$, pulled at $\theta$ above the horizontal, about to slip:

1. Resolve horizontally: $P\cos\theta=\mu R$.
2. Resolve vertically: $R=W-P\sin\theta$.
3. Put $R$ into the first equation and solve for $P$:

$$P=\dfrac{\mu W}{\cos\theta+\mu\sin\theta}$$

**Example:** $W=100$, $\cos\theta=0.6$, $\sin\theta=0.8$, $\mu=0.5$:

$$P=\dfrac{50}{0.6+0.4}=50\text{ N}$$

**A push instead of a pull** (angled below the horizontal): the push presses the block down, so $R=W+P\sin\theta$. A bigger push is needed.

**Which way does friction point on a slope?**

Friction always acts against sliding, or against the tendency to slide.

- Nothing else acting: friction points **up** the slope.
- A pull $P$ up the slope: friction can point either way.

To decide, ask: *which way would the block move if there were no friction?*

| Pull | Block tends to | Friction points |
|---|---|---|
| $P<W\sin\theta$ | slide down | up the slope |
| $P>W\sin\theta$ | slide up | down the slope |

**The complete range of pulls for equilibrium.**

Setting: $W\sin\theta=60$, $R=80$, $\mu=0.5$, so the most friction can be is $\mu R=40$. A pull $P$ acts up the slope.

1. Friction needed (positive = up the slope): $F=60-P$.
2. Friction can be at most 40 either way: $|F|\leq40$.
3. So $-40\leq60-P\leq40$, which gives $20\leq P\leq100$.

State both ends and what happens at each:

- $P=20$: about to slide **down**.
- $P=100$: about to slide **up**.

<figure class="graph" id="fig-m4-range">
<svg viewBox="0 0 620 400" width="100%" role="img" aria-label="A graph of the friction needed to keep a 100 N block at rest on a rough slope against the up-slope pull P: a falling line from 60 N at P equals 0, crossing zero at P equals 60. The block stays at rest only while the line is between the plus and minus 40 N limits, shown thick on the axis from P equals 20 to P equals 100.">
<g class="panel" data-frame="-10 130 -60 80 60 40 480 300">
<path class="axis" d="M60 211.4H540"/>
<path class="axis" d="M94.3 340V40"/>
<path class="axis-head" d="M547 211.4L537 206.9L537 215.9Z"/>
<path class="axis-head" d="M94.3 33L89.8 43L98.8 43Z"/>
<text class="label label-sm" x="544" y="231.4" text-anchor="end">P (N)</text>
<text class="label label-sm" x="104.3" y="44">friction needed (N, up the slope)</text>
<path class="tick" d="M162.9 207.9V214.9"/>
<text class="tick-num" x="162.9" y="229.4" text-anchor="middle">20</text>
<path class="tick" d="M300 207.9V214.9"/>
<text class="tick-num" x="300" y="229.4" text-anchor="middle">60</text>
<path class="tick" d="M437.1 207.9V214.9"/>
<text class="tick-num" x="437.1" y="229.4" text-anchor="middle">100</text>
<path class="tick" d="M90.8 297.1H97.8"/>
<text class="tick-num" x="83.3" y="301.1" text-anchor="end">−40</text>
<path class="tick" d="M90.8 125.7H97.8"/>
<text class="tick-num" x="83.3" y="129.7" text-anchor="end">40</text>
<path class="tick" d="M90.8 82.9H97.8"/>
<text class="tick-num" x="83.3" y="86.9" text-anchor="end">60</text>
<text class="tick-num" x="86.3" y="228.4" text-anchor="end">0</text>
<path class="guide" d="M94.3 125.7L505.7 125.7"/>
<path class="guide" d="M94.3 297.1L505.7 297.1"/>
<path class="curve" data-fn="line:-1,60" d="M94.3 82.9L96 83.9L97.7 85L99.4 86.1L101.1 87.1L102.9 88.2L104.6 89.3L106.3 90.4L108 91.4L109.7 92.5L111.4 93.6L113.1 94.6L114.9 95.7L116.6 96.8L118.3 97.9L120 98.9L121.7 100L123.4 101.1L125.1 102.1L126.9 103.2L128.6 104.3L130.3 105.4L132 106.4L133.7 107.5L135.4 108.6L137.1 109.6L138.9 110.7L140.6 111.8L142.3 112.9L144 113.9L145.7 115L147.4 116.1L149.1 117.1L150.9 118.2L152.6 119.3L154.3 120.4L156 121.4L157.7 122.5L159.4 123.6L161.1 124.6L162.9 125.7L164.6 126.8L166.3 127.9L168 128.9L169.7 130L171.4 131.1L173.1 132.1L174.9 133.2L176.6 134.3L178.3 135.4L180 136.4L181.7 137.5L183.4 138.6L185.1 139.6L186.9 140.7L188.6 141.8L190.3 142.9L192 143.9L193.7 145L195.4 146.1L197.1 147.1L198.9 148.2L200.6 149.3L202.3 150.4L204 151.4L205.7 152.5L207.4 153.6L209.1 154.6L210.9 155.7L212.6 156.8L214.3 157.9L216 158.9L217.7 160L219.4 161.1L221.1 162.1L222.9 163.2L224.6 164.3L226.3 165.4L228 166.4L229.7 167.5L231.4 168.6L233.1 169.6L234.9 170.7L236.6 171.8L238.3 172.9L240 173.9L241.7 175L243.4 176.1L245.1 177.1L246.9 178.2L248.6 179.3L250.3 180.4L252 181.4L253.7 182.5L255.4 183.6L257.1 184.6L258.9 185.7L260.6 186.8L262.3 187.9L264 188.9L265.7 190L267.4 191.1L269.1 192.1L270.9 193.2L272.6 194.3L274.3 195.4L276 196.4L277.7 197.5L279.4 198.6L281.1 199.6L282.9 200.7L284.6 201.8L286.3 202.9L288 203.9L289.7 205L291.4 206.1L293.1 207.1L294.9 208.2L296.6 209.3L298.3 210.4L300 211.4L301.7 212.5L303.4 213.6L305.1 214.6L306.9 215.7L308.6 216.8L310.3 217.9L312 218.9L313.7 220L315.4 221.1L317.1 222.1L318.9 223.2L320.6 224.3L322.3 225.4L324 226.4L325.7 227.5L327.4 228.6L329.1 229.6L330.9 230.7L332.6 231.8L334.3 232.9L336 233.9L337.7 235L339.4 236.1L341.1 237.1L342.9 238.2L344.6 239.3L346.3 240.4L348 241.4L349.7 242.5L351.4 243.6L353.1 244.6L354.9 245.7L356.6 246.8L358.3 247.9L360 248.9L361.7 250L363.4 251.1L365.1 252.1L366.9 253.2L368.6 254.3L370.3 255.4L372 256.4L373.7 257.5L375.4 258.6L377.1 259.6L378.9 260.7L380.6 261.8L382.3 262.9L384 263.9L385.7 265L387.4 266.1L389.1 267.1L390.9 268.2L392.6 269.3L394.3 270.4L396 271.4L397.7 272.5L399.4 273.6L401.1 274.6L402.9 275.7L404.6 276.8L406.3 277.9L408 278.9L409.7 280L411.4 281.1L413.1 282.1L414.9 283.2L416.6 284.3L418.3 285.4L420 286.4L421.7 287.5L423.4 288.6L425.1 289.6L426.9 290.7L428.6 291.8L430.3 292.9L432 293.9L433.7 295L435.4 296.1L437.1 297.1L438.9 298.2L440.6 299.3L442.3 300.4L444 301.4L445.7 302.5L447.4 303.6L449.1 304.6L450.9 305.7L452.6 306.8L454.3 307.9L456 308.9L457.7 310L459.4 311.1L461.1 312.1L462.9 313.2L464.6 314.3L466.3 315.4L468 316.4L469.7 317.5L471.4 318.6L473.1 319.6L474.9 320.7L476.6 321.8L478.3 322.9L480 323.9L481.7 325L483.4 326.1L485.1 327.1L486.9 328.2L488.6 329.3L490.3 330.4L492 331.4L493.7 332.5L495.4 333.6L497.1 334.6L498.9 335.7L500.6 336.8L502.3 337.9L504 338.9L505.7 340"/>
<path class="solution" d="M162.9 211.4L437.1 211.4"/>
<circle class="point-key" data-id="low" cx="162.9" cy="125.7" r="4.6"/>
<circle class="point-key" data-id="high" cx="437.1" cy="297.1" r="4.6"/>
<circle class="point" data-id="no-friction" cx="300" cy="211.4" r="4.6"/>
<text class="label label-sm" x="172.9" y="117.7" text-anchor="start">P = 20: about to slide down</text>
<text class="label label-sm" x="429.1" y="315.1" text-anchor="end">P = 100: about to slide up</text>
<text class="label label-sm" x="306" y="199.4" text-anchor="start">P = 60: no friction</text>
<text class="label label-sm" x="505.7" y="119.7" text-anchor="end">+μR = 40</text>
<text class="label label-sm" x="505.7" y="313.1" text-anchor="end">−μR = −40</text>
</g>
</svg>
<figcaption><strong>Complete range of equilibrium pulls.</strong> Along the slope: P + F = W sin θ = 60, so the friction needed is F = 60 − P. It must satisfy |F| ≤ μR = 40, so 20 ≤ P ≤ 100. At P = 20 the block is about to slide down, at P = 100 about to slide up.</figcaption>
</figure>

<figure class="graph" id="fig-m4-cone">
<svg viewBox="0 0 460 340" width="100%" role="img" aria-label="A cone about the normal direction bounded by the lines y equals 2x and y equals minus 2x, representing a coefficient of friction of 0.5. Three contact-force arrows with R equal to 40 N: one pointing straight up (no friction), one leaning left with F equal to 10 N, and one on the cone's edge with F equal to 20 N, the limiting case.">
<g class="panel" data-frame="-5 5 -1 7 50 40 360 252">
<path class="axis" d="M50 260.5H410"/>
<path class="axis" d="M230 292V40"/>
<path class="axis-head" d="M417 260.5L407 256L407 265Z"/>
<path class="axis-head" d="M230 33L225.5 43L234.5 43Z"/>
<text class="label label-sm" x="414" y="280.5" text-anchor="end">x</text>
<text class="label label-sm" x="240" y="44">y</text>
<text class="tick-num" x="222" y="277.5" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:2,0" d="M230 260.5L230.5 259.6L231.1 258.7L231.6 257.7L232.1 256.8L232.6 255.9L233.2 255L233.7 254.1L234.2 253.2L234.7 252.2L235.2 251.3L235.8 250.4L236.3 249.5L236.8 248.6L237.3 247.6L237.9 246.7L238.4 245.8L238.9 244.9L239.4 244L240 243L240.5 242.1L241 241.2L241.6 240.3L242.1 239.4L242.6 238.4L243.1 237.5L243.6 236.6L244.2 235.7L244.7 234.8L245.2 233.9L245.7 232.9L246.3 232L246.8 231.1L247.3 230.2L247.8 229.3L248.4 228.3L248.9 227.4L249.4 226.5L249.9 225.6L250.5 224.7L251 223.8L251.5 222.8L252.1 221.9L252.6 221L253.1 220.1L253.6 219.2L254.2 218.2L254.7 217.3L255.2 216.4L255.7 215.5L256.2 214.6L256.8 213.6L257.3 212.7L257.8 211.8L258.4 210.9L258.9 210L259.4 209.1L259.9 208.1L260.5 207.2L261 206.3L261.5 205.4L262 204.5L262.6 203.5L263.1 202.6L263.6 201.7L264.1 200.8L264.7 199.9L265.2 198.9L265.7 198L266.2 197.1L266.8 196.2L267.3 195.3L267.8 194.4L268.3 193.4L268.9 192.5L269.4 191.6L269.9 190.7L270.4 189.8L271 188.8L271.5 187.9L272 187L272.5 186.1L273 185.2L273.6 184.2L274.1 183.3L274.6 182.4L275.1 181.5L275.7 180.6L276.2 179.7L276.7 178.7L277.2 177.8L277.8 176.9L278.3 176L278.8 175.1L279.4 174.1L279.9 173.2L280.4 172.3L280.9 171.4L281.5 170.5L282 169.5L282.5 168.6L283 167.7L283.5 166.8L284.1 165.9L284.6 164.9L285.1 164L285.6 163.1L286.2 162.2L286.7 161.3L287.2 160.4L287.8 159.4L288.3 158.5L288.8 157.6L289.3 156.7L289.9 155.8L290.4 154.8L290.9 153.9L291.4 153L292 152.1L292.5 151.2L293 150.2L293.5 149.3L294.1 148.4L294.6 147.5L295.1 146.6L295.6 145.7L296.2 144.7L296.7 143.8L297.2 142.9L297.7 142L298.2 141.1L298.8 140.1L299.3 139.2L299.8 138.3L300.4 137.4L300.9 136.5L301.4 135.6L301.9 134.6L302.5 133.7L303 132.8L303.5 131.9L304 131L304.5 130L305.1 129.1L305.6 128.2L306.1 127.3L306.6 126.4L307.2 125.4L307.7 124.5L308.2 123.6L308.8 122.7L309.3 121.8L309.8 120.8L310.3 119.9L310.9 119L311.4 118.1L311.9 117.2L312.4 116.3L313 115.3L313.5 114.4L314 113.5L314.5 112.6L315.1 111.7L315.6 110.7L316.1 109.8L316.6 108.9L317.1 108L317.7 107.1L318.2 106.1L318.7 105.2L319.2 104.3L319.8 103.4L320.3 102.5L320.8 101.6L321.3 100.6L321.9 99.7L322.4 98.8L322.9 97.9L323.4 97L324 96L324.5 95.1L325 94.2L325.6 93.3L326.1 92.4L326.6 91.5L327.1 90.5L327.6 89.6L328.2 88.7L328.7 87.8L329.2 86.9L329.8 85.9L330.3 85L330.8 84.1L331.3 83.2L331.9 82.3L332.4 81.3L332.9 80.4L333.4 79.5L334 78.6L334.5 77.7L335 76.8L335.5 75.8L336.1 74.9L336.6 74L337.1 73.1L337.6 72.2L338.1 71.2L338.7 70.3L339.2 69.4L339.7 68.5L340.2 67.6L340.8 66.6L341.3 65.7L341.8 64.8L342.4 63.9L342.9 63L343.4 62.1L343.9 61.1L344.5 60.2L345 59.3L345.5 58.4L346 57.5L346.6 56.5L347.1 55.6L347.6 54.7L348.1 53.8L348.7 52.9L349.2 51.9L349.7 51L350.2 50.1L350.7 49.2L351.3 48.3L351.8 47.4L352.3 46.4L352.8 45.5L353.4 44.6L353.9 43.7L354.4 42.8L354.9 41.8L355.5 40.9L356 40"/>
<path class="curve-2" data-fn="line:-2,0" d="M104 40L104.5 40.9L105.1 41.8L105.6 42.8L106.1 43.7L106.6 44.6L107.2 45.5L107.7 46.4L108.2 47.4L108.7 48.3L109.2 49.2L109.8 50.1L110.3 51L110.8 51.9L111.3 52.9L111.9 53.8L112.4 54.7L112.9 55.6L113.5 56.5L114 57.5L114.5 58.4L115 59.3L115.5 60.2L116.1 61.1L116.6 62.1L117.1 63L117.6 63.9L118.2 64.8L118.7 65.7L119.2 66.6L119.8 67.6L120.3 68.5L120.8 69.4L121.3 70.3L121.9 71.2L122.4 72.2L122.9 73.1L123.4 74L124 74.9L124.5 75.8L125 76.8L125.5 77.7L126 78.6L126.6 79.5L127.1 80.4L127.6 81.3L128.2 82.3L128.7 83.2L129.2 84.1L129.7 85L130.2 85.9L130.8 86.9L131.3 87.8L131.8 88.7L132.4 89.6L132.9 90.5L133.4 91.4L133.9 92.4L134.4 93.3L135 94.2L135.5 95.1L136 96L136.6 97L137.1 97.9L137.6 98.8L138.1 99.7L138.7 100.6L139.2 101.6L139.7 102.5L140.2 103.4L140.8 104.3L141.3 105.2L141.8 106.1L142.3 107.1L142.9 108L143.4 108.9L143.9 109.8L144.4 110.7L145 111.7L145.5 112.6L146 113.5L146.5 114.4L147.1 115.3L147.6 116.3L148.1 117.2L148.6 118.1L149.1 119L149.7 119.9L150.2 120.8L150.7 121.8L151.2 122.7L151.8 123.6L152.3 124.5L152.8 125.4L153.4 126.4L153.9 127.3L154.4 128.2L154.9 129.1L155.4 130L156 131L156.5 131.9L157 132.8L157.5 133.7L158.1 134.6L158.6 135.6L159.1 136.5L159.6 137.4L160.2 138.3L160.7 139.2L161.2 140.1L161.8 141.1L162.3 142L162.8 142.9L163.3 143.8L163.9 144.7L164.4 145.7L164.9 146.6L165.4 147.5L165.9 148.4L166.5 149.3L167 150.2L167.5 151.2L168.1 152.1L168.6 153L169.1 153.9L169.6 154.8L170.1 155.8L170.7 156.7L171.2 157.6L171.7 158.5L172.2 159.4L172.8 160.4L173.3 161.3L173.8 162.2L174.3 163.1L174.9 164L175.4 164.9L175.9 165.9L176.4 166.8L177 167.7L177.5 168.6L178 169.5L178.5 170.5L179.1 171.4L179.6 172.3L180.1 173.2L180.7 174.1L181.2 175.1L181.7 176L182.2 176.9L182.8 177.8L183.3 178.7L183.8 179.7L184.3 180.6L184.8 181.5L185.4 182.4L185.9 183.3L186.4 184.2L187 185.2L187.5 186.1L188 187L188.5 187.9L189 188.8L189.6 189.8L190.1 190.7L190.6 191.6L191.2 192.5L191.7 193.4L192.2 194.4L192.7 195.3L193.2 196.2L193.8 197.1L194.3 198L194.8 198.9L195.3 199.9L195.9 200.8L196.4 201.7L196.9 202.6L197.4 203.5L198 204.5L198.5 205.4L199 206.3L199.5 207.2L200.1 208.1L200.6 209L201.1 210L201.7 210.9L202.2 211.8L202.7 212.7L203.2 213.6L203.8 214.6L204.3 215.5L204.8 216.4L205.3 217.3L205.8 218.2L206.4 219.2L206.9 220.1L207.4 221L208 221.9L208.5 222.8L209 223.8L209.5 224.7L210 225.6L210.6 226.5L211.1 227.4L211.6 228.3L212.1 229.3L212.7 230.2L213.2 231.1L213.7 232L214.2 232.9L214.8 233.9L215.3 234.8L215.8 235.7L216.3 236.6L216.9 237.5L217.4 238.4L217.9 239.4L218.5 240.3L219 241.2L219.5 242.1L220 243L220.6 244L221.1 244.9L221.6 245.8L222.1 246.7L222.7 247.6L223.2 248.6L223.7 249.5L224.2 250.4L224.7 251.3L225.3 252.2L225.8 253.2L226.3 254.1L226.8 255L227.4 255.9L227.9 256.8L228.4 257.7L228.9 258.7L229.5 259.6L230 260.5"/>
<path class="guide-arrow" d="M230 260.5L158 134.5"/>
<path class="guide-arrow-head" d="M158 134.5L165.2 140L159.1 143.4Z"/>
<path class="guide-arrow" d="M230 260.5L194 134.5"/>
<path class="guide-arrow-head" d="M194 134.5L199.6 141.5L192.9 143.4Z"/>
<path class="guide-arrow" d="M230 260.5L230 134.5"/>
<path class="guide-arrow-head" d="M230 134.5L233.5 142.8L226.5 142.8Z"/>
<text class="label label-sm label-work" x="152" y="138.5" text-anchor="end">limiting: F/R = 0.5</text>
<text class="label label-sm" x="194" y="120.5" text-anchor="middle">F/R = 0.25</text>
<text class="label label-sm" x="240" y="120.5" text-anchor="start">F = 0</text>
<text class="label label-sm" x="338" y="71.5" text-anchor="middle">outside the cone: slips</text>
<text class="label label-sm" x="230" y="316" text-anchor="middle">cone half-angle: tan λ = μ = 0.5, λ ≈ 26.6°</text>
</g>
</svg>
<figcaption><strong>Angle of friction.</strong> The contact force can lean away from the normal by at most λ, where tan λ = F/R ≤ μ. At the limit tan λ = μ. A force pointing outside the cone would need F &gt; μR, which is impossible, so the surface slips.</figcaption>
</figure>

---

## Workflow diagrams

**A — Is friction at its maximum?**

```mermaid
flowchart TD
    A["Rough surface in the question"] --> B{"What is the object doing?"}
    B -->|"About to slip, 'limiting'"| C["Friction is at its maximum: F = μR"]
    B -->|"At rest, not said to be limiting"| D["Find F from the equilibrium equation"]
    D --> E{"Asked to show it stays at rest?"}
    E -->|Yes| F["Check that F ≤ μR"]
    B -->|"Sliding"| G["F = μR, acting against the motion"]
```

**B — Rough slope: does it stay, slide or stop?**

```mermaid
flowchart TD
    A["Object on a rough slope, no other force"] --> B{"Compare μ with tanθ"}
    B -->|"μ ≥ tanθ"| C["It stays still: friction is big enough"]
    B -->|"μ < tanθ"| D["It slides down with a = g sinθ − μg cosθ"]
    E["Object moving UP the slope"] --> F["Friction acts DOWN: deceleration = g sinθ + μg cosθ"]
    F --> G["When it stops, compare μ with tanθ again to see if it slides back"]
```

---

## Worked examples

### Example 1 — Horizontal plane, limiting equilibrium

*A block of weight $50\,\text{N}$ on rough horizontal ground is pulled by a force of $20\,\text{N}$ at $30°$ above the horizontal, in limiting equilibrium. Find $\mu$.*

Vertically: the pull's upward part $20\sin30°$ takes some of the weight, so $R=50-20\sin30°=40\,\text{N}$. Horizontally: friction balances the pull's horizontal part, $F=20\cos30°=10\sqrt3\,\text{N}$. Limiting equilibrium means friction is at its maximum, so $F=\mu R$:
$$\mu=\frac{10\sqrt3}{40}=\frac{\sqrt3}4\approx0.433$$

### Example 2 — Horizontal plane, not limiting

*A block of weight $60\,\text{N}$ on rough ground ($\mu=0.4$) is pulled by $15\,\text{N}$ at $20°$ above the horizontal, and stays at rest. Find the friction force, and confirm equilibrium is possible.*

$R=60-15\sin20°\approx54.9\,\text{N}$. $F=15\cos20°\approx14.1\,\text{N}$. $\mu R\approx0.4(54.9)\approx21.9\,\text{N}$. Friction can be **at most** $\mu R$. The friction needed ($14.1$) is less than this maximum ($21.9$), so the ground can supply it and equilibrium is confirmed.

### Example 3 — Horizontal plane, moving (kinetic friction)

*A block of mass $4\,\text{kg}$ on rough ground ($\mu=0.3$) is pulled by a $25\,\text{N}$ force at $25°$ above the horizontal, and is moving. Find its acceleration.*

Weight $=mg=4(10)=40\,\text{N}$. $R=40-25\sin25°\approx29.4\,\text{N}$. Kinetic friction $F=\mu R\approx0.3(29.4)\approx8.83\,\text{N}$, opposing the motion.
$$a=\frac{25\cos25°-8.83}4=\frac{22.66-8.83}4=\frac{13.83}4\approx3.46\,\text{m}\,\text{s}^{-2}$$

### Example 4 — Rough incline, at rest, not limiting

*A particle of weight $55\,\text{N}$ rests on a rough plane inclined at $22°$ ($\mu=0.45$). Find the friction force, and confirm equilibrium is possible.*

$R=55\cos22°\approx51.0\,\text{N}$; $F=55\sin22°\approx20.6\,\text{N}$; $\mu R\approx22.95\,\text{N}$. Since $F<\mu R$, equilibrium is confirmed — not limiting.

### Example 5 — Rough incline, limiting equilibrium (about to slide down)

*A particle rests in limiting equilibrium on a rough plane inclined at $18°$, no other forces acting. Find $\mu$.*

Resolve: $R=W\cos18°$ and, at the point of slipping, $F=W\sin18°=\mu R$. So $\mu W\cos18°=W\sin18°$, and dividing by $W\cos18°$:
$$\mu=\tan18°\approx0.325$$

### Example 6 — Rough incline, limiting equilibrium (about to slide up)

*A particle of weight $45\,\text{N}$ rests on a rough plane inclined at $28°$ ($\mu=0.35$), held by a force $P$ parallel to the plane, in limiting equilibrium and about to slide **up**. Find $P$.*

The particle is about to move up, so friction acts **down** the slope:
$$P=W\sin28°+\mu W\cos28°=45(0.4695)+0.35(45)(0.8829)\approx21.1+13.9\approx35.0\,\text{N}$$

### Example 7 — Rough incline, deceleration moving up

*A particle is projected up a rough plane inclined at $24°$ ($\mu=0.3$). Find its deceleration while moving up.*

While it moves up, **both** the weight's component and friction act down the slope, so both slow it. $R=mg\cos24°$, so friction $=\mu mg\cos24°$; dividing by $m$:
$$a_{\text{up}}=g\sin24°+\mu g\cos24°=10(0.4067)+0.3(10)(0.9135)\approx4.07+2.74\approx6.81\,\text{m}\,\text{s}^{-2}$$

### Example 8 — Same incline: does it slide back down?

*For the particle in Example 7, determine whether it slides back down once it momentarily stops, and if so, find its acceleration down the plane.*

At rest it slides only if the pull down the slope beats the maximum friction: $mg\sin24°>\mu mg\cos24°$, which is the same as $\tan24°>\mu$. Here $\tan24°\approx0.445>\mu=0.3$, so it **does** slide back down. On the way down, friction acts up the slope:
$$a_{\text{down}}=g\sin24°-\mu g\cos24°\approx4.07-2.74\approx1.33\,\text{m}\,\text{s}^{-2}$$

### Example 9 — More friction: it does *not* slide back

*A particle is projected up a rough plane inclined at $15°$ ($\mu=0.5$). Determine whether it slides back down once it stops.*

$\tan15°\approx0.268<\mu=0.5$. The maximum friction is bigger than the weight's pull down the slope. So once the particle stops, it **stays at rest** and does **not** slide back.

---

## Tips & tricks (exam speed)

- **Use $F=\mu R$ only when the object is sliding or about to slip.** For an object simply at rest, find $F$ by resolving.
- **Sliding friction is exactly $\mu R$**, always against the direction of travel.
- **On a rough slope with no other force, compare $\tan\theta$ with $\mu$ first.** This tells you straight away whether it moves.
- **Friction changes direction when the object turns round.** Write a new equation for the way down.
- **An object that stops on a rough slope may not slide back.** That is a separate check (Examples 8 and 9).
- **Give $\mu$ to 3 significant figures.** Most answers lie between 0 and 1, which is a useful sanity check.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Writing $F=\mu R$ for an object that is at rest and not about to slip.** The real friction is smaller.
- **Keeping the same friction direction** after the object turns round on a slope.
- **Not checking $\tan\theta$ against $\mu$** before saying an object slides back down.
- **Swapping $\sin\theta$ and $\cos\theta$** for the weight on a slope.
- **Treating sliding friction as "up to $\mu R$"** instead of exactly $\mu R$.
- **Forgetting that a pull at an angle changes $R$**, and so changes the maximum friction.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- Friction can take any value up to the limiting value, which depends on the normal contact force, $R$, and the coefficient of friction, $\mu$.
- $F\leqslant\mu R$
- If there is motion, or the object is on the point of slipping or in limiting equilibrium, friction will take the maximum possible value.
- The total contact force is the combination of the normal contact force and the friction.
- If a situation becomes different because a force changes or the direction of motion switches, the normal contact force may be affected, so the friction may change. It is best to draw a new diagram every time a different situation arises.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Friction up to a limit | At rest, find the friction *needed* for equilibrium; compare it with $\mu R$ to decide "moves / does not move" | Sample Q7, Q8, Q9 |
| $F\le\mu R$ | Always find $R$ first (resolve perpendicular to the surface), then $F_{\max}=\mu R$ | Quick-reference box |
| Moving / limiting, so $F=\mu R$ | Use the equality whenever it moves or is "about to move"; friction opposes the (possible) motion | Sample Q1, Q2, Q6 |
| Total contact force | $C=\sqrt{R^2+F^2}$, at angle $\arctan(R/F)$ to the surface | Sample Q9, Q10 |
| New situation, so new diagram | A pulling rope at an angle changes $R$; reversing direction flips friction; cutting a string changes $R$ | Sample Q11, Q12 |
| *(Implied)* Angle of friction | On the point of slipping on a plane, $\mu=\tan\alpha$ | Sample Q14 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A block of weight $70\,\text{N}$ on rough horizontal ground is pulled by a force of $25\,\text{N}$ at $25°$ above the horizontal, in limiting equilibrium. Find $\mu$.
*Why it matters:* direct rehearsal of the basic limiting-friction definition, mirroring Example 1. *Watch out for:* forgetting to subtract the force's vertical component from the weight before finding $R$.

**Q2 — Foundation.** A block of weight $48\,\text{N}$ on rough ground ($\mu=0.35$) is pulled by $12\,\text{N}$ at $15°$ above the horizontal, and stays at rest. Find the friction force, and confirm equilibrium is possible.
*Why it matters:* rehearsal of the non-limiting horizontal case, mirroring Example 2. *Watch out for:* assuming $F=\mu R$ here.

**Q3 — Intermediate.** A block of mass $3\,\text{kg}$ on rough ground ($\mu=0.25$) is pulled by an $18\,\text{N}$ force at $20°$ above the horizontal, and is moving in the direction of the pull. Find its acceleration.
*Why it matters:* rehearsal of the kinetic-friction case, mirroring Example 3. *Watch out for:* using the static inequality $F\leq\mu R$ instead of the equality that holds once the block is actually moving.

**Q4 — Intermediate.** A particle of weight $38\,\text{N}$ rests on a rough plane inclined at $19°$ ($\mu=0.4$). Find the friction force, and confirm equilibrium is possible.
*Why it matters:* rehearsal of the non-limiting inclined case, mirroring Example 4. *Watch out for:* assuming limiting equilibrium without checking.

**Q5 — Intermediate.** A particle rests in limiting equilibrium on a rough plane inclined at $21°$, no other forces acting. Find $\mu$.
*Why it matters:* direct rehearsal of the $\mu=\tan\theta$ result, mirroring Example 5. *Watch out for:* forgetting the weight cancels out of the equation entirely.

**Q6 — Challenge.** A particle of weight $50\,\text{N}$ rests on a rough plane inclined at $26°$ ($\mu=0.3$), held by a force $P$ parallel to the plane, in limiting equilibrium and about to slide up. Find $P$.
*Why it matters:* rehearsal of the "about to slide up" case, mirroring Example 6. *Watch out for:* using the wrong sign for friction (it should act down the plane here, not up).

**Q7 — Challenge.** A particle is projected up a rough plane inclined at $27°$ ($\mu=0.35$). Find (a) its deceleration while moving up, (b) whether it slides back down once it stops, and if so, its acceleration down.
*Why it matters:* the hardest single question in this chapter — combining Examples 7 and 8's two steps into one. *Watch out for:* stopping after part (a) without checking the slide-back condition.

**Q8 — Challenge (synthesis).** A particle is projected up a rough plane inclined at $12°$ ($\mu=0.4$). Determine whether it slides back down once it stops, justifying your answer.
*Why it matters:* the contrasting "does not slide back" case, mirroring Example 9 — testing whether you check the condition rather than assuming it always slides back. *Watch out for:* concluding it slides back without comparing $\tan\theta$ and $\mu$.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $R=70-25\sin25°\approx59.4\,\text{N}$. $F=25\cos25°\approx22.66\,\text{N}=\mu R \implies \mu\approx\dfrac{22.66}{59.4}\approx0.381$.

**A2.** $R=48-12\sin15°\approx44.9\,\text{N}$. $F=12\cos15°\approx11.6\,\text{N}$. $\mu R\approx0.35(44.9)\approx15.7\,\text{N}$. Since $F<\mu R$, equilibrium confirmed.

**A3.** $R=30-18\sin20°\approx23.8\,\text{N}$. $F=\mu R\approx0.25(23.8)\approx5.96\,\text{N}$.
$$a=\frac{18\cos20°-5.96}3=\frac{16.91-5.96}3\approx\frac{10.95}3\approx3.65\,\text{m}\,\text{s}^{-2}$$

**A4.** $R=38\cos19°\approx35.9\,\text{N}$; $F=38\sin19°\approx12.4\,\text{N}$; $\mu R\approx0.4(35.9)\approx14.4\,\text{N}$. Since $F<\mu R$, equilibrium confirmed.

**A5.** $\mu=\tan21°\approx0.384$.

**A6.** $P=W\sin26°+\mu W\cos26°=50(0.4384)+0.3(50)(0.8988)\approx21.9+13.5\approx35.4\,\text{N}$.

**A7.** (a) $a_{\text{up}}=g\sin27°+\mu g\cos27°=10(0.4540)+0.35(10)(0.8910)\approx4.54+3.12\approx7.66\,\text{m}\,\text{s}^{-2}$.
(b) $\tan27°\approx0.510>\mu(0.35)$, so it slides back down: $a_{\text{down}}\approx4.54-3.12\approx1.42\,\text{m}\,\text{s}^{-2}$.

**A8.** $\tan12°\approx0.213<\mu=0.4$. The maximum friction is bigger than the weight's pull down the slope, so the particle stays at rest once it stops. It does **not** slide back.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 5 types. Learn the type's workflow, then use the question numbers to practise it (17 questions in total).

### Type A — Limiting equilibrium / point of slipping

**Seen in:** Q1, Q6, Q10

**Spot it:** The words 'on the point of slipping', 'about to move' or 'limiting'.

**Workflow**

1. Resolve at right angles to the surface to find $R$
2. Write $F=\mu R$ (friction is at its maximum)
3. Point friction against the motion that is about to happen
4. Resolve along the surface and solve the equations together

**Trap:** Using $F=\mu mg$ when a pulling force at an angle changes $R$.

### Type B — Range of a force for equilibrium

**Seen in:** Q2, Q16, Q17

**Spot it:** 'Find the set of values' or 'show that $\mu\geq$…'.

**Workflow**

1. Find $R$ and $F_{\max}=\mu R$
2. Case 1: about to slide down, so friction acts up the slope
3. Case 2: about to slide up, so friction acts down the slope
4. Solve each case for the boundary value
5. Write the answer as smallest value ≤ force ≤ largest value

**Trap:** Only doing one case, so half the range is missing.

### Type C — Does it move?

**Seen in:** Q7, Q8, Q9

**Spot it:** The body starts at rest and you must decide whether it moves.

**Workflow**

1. Find $R$ and $F_{\max}=\mu R$
2. Find the friction NEEDED to keep it still
3. If needed ≤ $F_{\max}$: it stays still, and friction = the needed value
4. If needed > $F_{\max}$: it moves. Use $F=\mu R$ and resultant force $=ma$
5. If asked for the total contact force, it is $\sqrt{R^2+F^2}$

**Trap:** Writing $F=\mu R$ for a body that is at rest and not about to slip.

### Type D — Moving with friction

**Seen in:** Q3, Q4, Q5, Q11, Q12, Q15

**Spot it:** The body is sliding; the question wants an acceleration, speed, distance or time.

**Workflow**

1. Draw a new diagram for each direction of motion
2. Find $R$ by resolving at right angles to the surface
3. Friction $F=\mu R$, against the motion
4. Along the surface: resultant force $=ma$
5. Use SUVAT. After any change (string cut, turning round) go back to step 1

**Trap:** Keeping the same friction direction after the body turns round.

### Type E — Proofs with several surfaces

**Seen in:** Q13, Q14

**Spot it:** Letters instead of numbers; two surfaces or two stages.

**Workflow**

1. Stage 1: find $a$ in symbols, then use $v^2=u^2+2as$
2. Stage 2: same method with the new $\mu$ or angle
3. Link the stages: the speed at the end of stage 1 starts stage 2
4. Rearrange to get the expression asked for

**Trap:** Dropping the $g$ when writing deceleration as $\mu g$.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (17 questions — Q16 and Q17 were found at the start of the chapter 5 screenshot folder and belong to this friction set). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[New situation = new force diagram] --> B[Resolve perpendicular to the surface: find R]
    B --> C[F_max = mu R]
    C --> D{Moving, or on the point of moving?}
    D -- yes --> E[F = mu R, opposing the motion]
    D -- at rest, unknown --> F[Find friction needed for equilibrium]
    F --> G{Needed <= mu R?}
    G -- yes --> H[Stays at rest; friction = needed value]
    G -- no --> I[Moves; F = mu R]
    E --> J[Parallel to surface: F_net = ma, then SUVAT]
    I --> J
```

### Sample Q1 — On the point of slipping

A horizontal force, $T$, acts on a particle of mass $12\,\text{kg}$, which is on a rough horizontal plane. Given that the particle is on the point of slipping and that the coefficient of friction is $0.35$, find the size of $T$.

**Workflow**
1. $R=mg$. 2. Point of slipping, so $T=F=\mu R$.

<details>
<summary>Worked solution</summary>

$T=0.35\times120=42\,\text{N}$.

</details>

### Sample Q2 — Range of $P$ for equilibrium

A particle of mass $15\,\text{kg}$ is on a slope at an angle $25^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.3$. A force, $P$, acts up the slope along the line of greatest slope. Find the set of values for $P$ for the particle to be in equilibrium.

**Workflow**
1. $R=mg\cos25^\circ$, $F_{\max}=0.3R$.
2. Smallest $P$: about to slide **down** — friction acts up: $P+F_{\max}=mg\sin25^\circ$.
3. Largest $P$: about to slide **up** — friction acts down: $P=mg\sin25^\circ+F_{\max}$.

<details>
<summary>Worked solution</summary>

$R=150\cos25^\circ=135.9\,\text{N}$, so $F_{\max}=0.3(135.9)=40.8\,\text{N}$. Weight down the slope: $mg\sin25^\circ=150\sin25^\circ=63.4\,\text{N}$.

Smallest $P$ (about to slide down, friction up the slope): $P=63.4-40.8=22.6\,\text{N}$.

Largest $P$ (about to slide up, friction down the slope): $P=63.4+40.8=104.2\,\text{N}$.

So the particle is in equilibrium for $22.6\le P\le104.2$ (N).

</details>

### Sample Q3 — Bowling ball

A bowler rolls a ten-pin bowling ball of mass $4\,\text{kg}$ along a horizontal lane. The ball is released with a speed of $9\,\text{m}\,\text{s}^{-1}$. The coefficient of friction between the ball and the lane is $0.04$. The first pin is $18.5\,\text{m}$ away. Find the speed at which the ball hits the pin.

**Workflow**
1. Deceleration $=\mu g$ (mass cancels). 2. $v^2=u^2+2as$.

<details>
<summary>Worked solution</summary>

$a=-0.4$; $v^2=81-2(0.4)(18.5)=66.2 \Rightarrow v\approx8.14\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q4 — Brick pushed up a slope

A brick of mass $4.3\,\text{kg}$ is being pushed up a slope by a force of $40\,\text{N}$ parallel to the slope. The slope is at $13^\circ$ to the horizontal and the coefficient of friction between the brick and the slope is $0.55$. Find the acceleration of the brick.

**Workflow**
1. $R=mg\cos13^\circ$; $F=0.55R$ acting down the slope.
2. $40-F-mg\sin13^\circ=ma$.

<details>
<summary>Worked solution</summary>

$R=41.90$, $F=23.04$, $mg\sin13^\circ=9.67$; $a=\dfrac{40-23.04-9.67}{4.3}\approx1.69\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q5 — Launching a boat

A boat of mass $5$ tonnes is being launched from rest into the sea by sliding it down a ramp. The ramp is at $5^\circ$ to the horizontal and is lubricated so the coefficient of friction is only $0.08$. The ramp is $40\,\text{m}$ long before the boat enters the sea. Find the speed with which the boat enters the sea.

**Workflow**
1. $a=g(\sin5^\circ-\mu\cos5^\circ)$ (mass cancels). 2. $v^2=2as$.

<details>
<summary>Worked solution</summary>

$a=10(0.08716-0.07970)=0.0746$; $v^2=2(0.0746)(40)=5.97 \Rightarrow v\approx2.44\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q6 — Bag in limiting equilibrium

A bag of mass $49\,\text{kg}$ is on rough horizontal ground with coefficient of friction $0.3$. A force $T$ acts at $\theta$ above the horizontal, where $\sin\theta=\tfrac35$ and the bag is in limiting equilibrium. Show that $R=\dfrac{8T}3$, where $R$ is the normal contact force, and find another equation relating $R$ and $T$. Hence, find $R$ and $T$.

**Workflow**
1. Horizontal: $T\cos\theta=\mu R$ with $\cos\theta=\tfrac45$.
2. Vertical: $R+T\sin\theta=mg$.
3. Substitute.

<details>
<summary>Worked solution</summary>

$\tfrac45T=0.3R \Rightarrow R=\dfrac{8T}3$. ✓ Vertical: $R+\tfrac35T=490$.
$\tfrac{8T}3+\tfrac{3T}5=\tfrac{49T}{15}=490 \Rightarrow T=150\,\text{N}$, $R=400\,\text{N}$.

</details>

### Sample Q7 — Book on a plank

A book of mass $1.3\,\text{kg}$ is on a plank of wood, which is held at an angle of $16^\circ$ to the horizontal. The coefficient of friction between the book and the plank is $0.45$.

**a.** Show that the book remains at rest and find the size of the frictional force.

**b.** The book is held stationary while the plank is raised to make an angle of $27^\circ$ with the horizontal. Show that when the book is released it accelerates down the slope, and find the size of the acceleration.

**Workflow**
1. Friction needed $=mg\sin\theta$; available $=\mu mg\cos\theta$ — compare (equivalently compare $\tan\theta$ with $\mu$).
2. (b) Moving: $a=g(\sin\theta-\mu\cos\theta)$.

<details>
<summary>Worked solution</summary>

**a.** Needed $=13\sin16^\circ=3.58\,\text{N}$; available $=0.45\times13\cos16^\circ=5.62\,\text{N}$. Needed < available, so at rest; friction $=3.58\,\text{N}$.

**b.** Needed $=13\sin27^\circ=5.90$; available $=0.45\times13\cos27^\circ=5.21$, so slides. $a=10(\sin27^\circ-0.45\cos27^\circ)\approx0.530\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q8 — Tug of war over a toy *(Problem solving)*

Two boys are arguing over who gets to play with a toy. The toy has mass $3\,\text{kg}$ and is at rest on rough horizontal ground with a coefficient of friction of $0.3$. The older boy pulls with a force of $26\,\text{N}$ at an angle of $39^\circ$ above the horizontal. The younger boy pulls in the opposite direction with a force of $24\,\text{N}$ at an angle of $9^\circ$ above the horizontal. Determine whether the toy moves. If it accelerates, find the size of the acceleration and direction. If not, find the size of the friction.

**Workflow**
1. Vertical: both pulls reduce $R$: $R=mg-26\sin39^\circ-24\sin9^\circ$.
2. Horizontal: net pull $=24\cos9^\circ-26\cos39^\circ$ (which way?).
3. Compare with $\mu R$; if bigger, $a=(\text{net}-\mu R)/m$.

<details>
<summary>Worked solution</summary>

$R=30-16.36-3.75=9.88\,\text{N}$, $F_{\max}=2.96\,\text{N}$. Net horizontal $=23.70-20.21=3.50\,\text{N}$ towards the **younger** boy.
$3.50>2.96$, so it moves towards the younger boy with $a=\dfrac{3.50-2.96}3\approx0.178\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q9 — Total contact force on a slope

A mass of $6\,\text{kg}$ is on a slope at an angle of $14^\circ$ to the horizontal. The coefficient of friction between the slope and the mass is $0.4$. There is a force of $5\,\text{N}$ acting down the slope and parallel to it.

**a.** Show that the force is not great enough to overcome friction, and find the magnitude of the total contact force between the mass and the slope.

**b.** When the force of $5\,\text{N}$ is removed, find the total contact force and the angle it makes with the slope.

**Workflow**
1. $R=mg\cos14^\circ$; compare down-slope push ($mg\sin14^\circ+5$) with $\mu R$.
2. Friction $=$ push needed; $C=\sqrt{R^2+F^2}$.
3. (b) Only weight and contact force act, so $C=mg$, vertical.

<details>
<summary>Worked solution</summary>

**a.** $R=58.22$, $\mu R=23.29$; down-slope push $=14.52+5=19.52<23.29$, so no motion. $F=19.52$; $C=\sqrt{58.22^2+19.52^2}\approx61.4\,\text{N}$.

**b.** $F=14.52$; $C=\sqrt{58.22^2+14.52^2}=60\,\text{N}$ (equal to the weight, acting vertically upwards), at $\arctan\tfrac{58.22}{14.52}=76^\circ$ to the slope.

</details>

### Sample Q10 — Box held by a horizontal force

A box of mass $9\,\text{kg}$ rests on a slope, which is at an angle of $34^\circ$ to the horizontal. It is held in place by a horizontal force of $20\,\text{N}$.

**a.** By considering the total contact force as a single force, or otherwise, find the size of the total contact force.

**b.** Given that friction is limiting, find the coefficient of friction between the box and the slope.

**Workflow**
1. Three forces in equilibrium: weight ($90$ down), $20$ horizontal, contact force $C$, so $C=\sqrt{90^2+20^2}$.
2. (b) Resolve perpendicular and parallel to the slope for $R$ and $F$; $\mu=F/R$.

<details>
<summary>Worked solution</summary>

**a.** $C=\sqrt{8500}\approx92.2\,\text{N}$.

**b.** $R=90\cos34^\circ+20\sin34^\circ=85.80$; $F=90\sin34^\circ-20\cos34^\circ=33.75$; $\mu=\dfrac{33.75}{85.80}\approx0.393$.

</details>

### Sample Q11 — Projected up a rough slope

A particle of mass $6\,\text{kg}$ is on a slope at an angle of $20^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.1$. The particle is $5\,\text{m}$ from the bottom of the slope. It is projected up the slope with speed $4\,\text{m}\,\text{s}^{-1}$.

**a.** Find the distance travelled up the slope from the starting point until the particle comes to rest.

**b.** Find the time until the particle reaches the bottom of the slope.

**Workflow**
1. Up: friction and weight component both down the slope: $a=-g(\sin20^\circ+\mu\cos20^\circ)$.
2. At rest: check $\tan20^\circ>\mu$, so it slides back.
3. Down: friction now up the slope: $a=g(\sin20^\circ-\mu\cos20^\circ)$ over $5+s$ m.

<details>
<summary>Worked solution</summary>

**a.** $a=-4.36$; $s=\dfrac{16}{8.72}\approx1.83\,\text{m}$ (time $0.917\,\text{s}$).

**b.** $a=2.48$ over $6.83\,\text{m}$: $t=\sqrt{\dfrac{2(6.83)}{2.48}}\approx2.35\,\text{s}$. Total $\approx3.26\,\text{s}$.

</details>

### Sample Q12 — Rope at an angle on a slope, then cut

A particle of mass $8\,\text{kg}$ is at rest on a slope at angle $15^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.05$. The particle is pulled up the slope by a rope with tension $30\,\text{N}$ at an angle of $20^\circ$ above the line of the slope.

**a.** Find the acceleration of the particle.

After travelling $10\,\text{m}$ the string is cut and there is no tension.

**b.** Find the speed of the particle when the string is cut.

The particle slows down until coming to rest.

**c.** Find how far the particle has travelled in total when it reaches its highest point on the slope.

**d.** Find the total time until it reaches that point.

**Workflow**
1. With rope: $R=mg\cos15^\circ-30\sin20^\circ$ (rope lifts it off the slope).
2. Parallel: $30\cos20^\circ-mg\sin15^\circ-\mu R=ma$.
3. After the cut: **new** $R=mg\cos15^\circ$; deceleration $g\sin15^\circ+\mu g\cos15^\circ$.

<details>
<summary>Worked solution</summary>

**a.** $R=77.27-10.26=67.01$, $F=3.35$; $a=\dfrac{28.19-20.71-3.35}8\approx0.517\,\text{m}\,\text{s}^{-2}$.

**b.** $v^2=2(0.517)(10)=10.34 \Rightarrow v\approx3.22\,\text{m}\,\text{s}^{-1}$.

**c.** Deceleration $=\dfrac{20.71+3.86}8=3.07$; extra distance $=\dfrac{10.34}{6.14}\approx1.68\,\text{m}$. Total $\approx11.7\,\text{m}$.

**d.** $t=\dfrac{3.215}{0.517}+\dfrac{3.215}{3.07}=6.22+1.05\approx7.27\,\text{s}$.

</details>

### Sample Q13 — Two surfaces *(Proof)*

A particle of mass $m$ is on rough, horizontal ground with coefficient of friction $\mu_1$. It is initially moving at speed $u\,\text{m}\,\text{s}^{-1}$. After a distance $x\,\text{m}$ the surface changes to another surface with coefficient of friction $\mu_2$. The particle comes to rest, having travelled a distance of $y\,\text{m}$ on this surface. Show that $\mu_2=\dfrac{u^2-2\mu_1gx}{2gy}$.

**Workflow**
1. Surface 1: deceleration $\mu_1g$ → $v^2=u^2-2\mu_1gx$.
2. Surface 2: $0=v^2-2\mu_2gy$.

<details>
<summary>Worked solution</summary>

$0=u^2-2\mu_1gx-2\mu_2gy \Rightarrow \mu_2=\dfrac{u^2-2\mu_1gx}{2gy}$. ✓

</details>

### Sample Q14 — Tilting plank, then level floor *(Proof)*

A mass of $m$ is at rest on a plank of wood on level ground with coefficient of friction $\mu_1$. One end of the plank is lifted until the mass starts to slip. The angle at which this happens is $\alpha$.

**a.** Show that $\mu_1=\tan\alpha$.

The angle of the plank is then raised to an angle $\beta$ and the mass is held in place. The mass is then released and travels a distance $x$ down the slope. At the end of the slope the particle slides along the level ground, slowing down under friction where the coefficient of friction is $\mu_2$, until coming to rest at a distance $y$ from the bottom of the slope. You may assume the mass starts sliding along the floor at the same speed as it has when it reaches the end of the slope.

**b.** Show that $\mu_2=\dfrac{x(\sin\beta-\tan\alpha\cos\beta)}y$.

**Workflow**
1. (a) Limiting: $mg\sin\alpha=\mu_1mg\cos\alpha$.
2. (b) Slope: $a=g(\sin\beta-\mu_1\cos\beta)$, $v^2=2ax$. Floor: $0=v^2-2\mu_2gy$.

<details>
<summary>Worked solution</summary>

**a.** $\mu_1=\dfrac{\sin\alpha}{\cos\alpha}=\tan\alpha$. ✓

**b.** $v^2=2gx(\sin\beta-\tan\alpha\cos\beta)=2\mu_2gy \Rightarrow \mu_2=\dfrac{x(\sin\beta-\tan\alpha\cos\beta)}y$. ✓

</details>

### Sample Q15 — Up a rough plane (9709/43/O/N/13 Q1)

A particle moves up a line of greatest slope of a rough plane inclined at an angle $\alpha$ to the horizontal, where $\sin\alpha=0.28$. The coefficient of friction between the particle and the plane is $\tfrac13$.

**a.** Show that the acceleration of the particle is $-6\,\text{m}\,\text{s}^{-2}$. **[3]**

**b.** Given that the particle's initial speed is $5.4\,\text{m}\,\text{s}^{-1}$, find the distance that the particle travels up the plane. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q1 November 2013*

**Workflow**
1. $\cos\alpha=0.96$ (7–24–25 triangle). 2. $a=-g(\sin\alpha+\mu\cos\alpha)$. 3. $s=u^2/(2|a|)$.

<details>
<summary>Worked solution</summary>

**a.** $a=-10(0.28+\tfrac13\times0.96)=-10(0.6)=-6\,\text{m}\,\text{s}^{-2}$. ✓

**b.** $s=\dfrac{5.4^2}{12}=2.43\,\text{m}$.

</details>

### Sample Q16 — Block held by a 7.2 N force (9709/41/O/N/14 Q3)

A block of weight $7.5\,\text{N}$ is at rest on a plane which is inclined to the horizontal at angle $\alpha$, where $\tan\alpha=\tfrac7{24}$. The coefficient of friction between the block and the plane is $\mu$. A force of magnitude $7.2\,\text{N}$ acting parallel to a line of greatest slope is applied to the block. When the force acts up the plane (see Fig. 1) the block remains at rest.

**a.** Show that $\mu\geqslant\tfrac{17}{24}$. **[4]**

When the force acts down the plane (see Fig. 2) the block slides downwards.

**b.** Show that $\mu<\tfrac{31}{24}$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q3 November 2014*

**Workflow**
1. 7–24–25 triangle: $\sin\alpha=\tfrac7{25}$, $\cos\alpha=\tfrac{24}{25}$, so $R=7.2$, weight component $=2.1$.
2. Fig. 1: net push up the slope $=7.2-2.1$, so friction needed acts down; needed $\le\mu R$.
3. Fig. 2: push down $=7.2+2.1$ exceeds $\mu R$ (it slides).

<details>
<summary>Worked solution</summary>

**a.** $5.1\le7.2\mu \Rightarrow \mu\ge\dfrac{5.1}{7.2}=\dfrac{17}{24}$. ✓

**b.** $9.3>7.2\mu \Rightarrow \mu<\dfrac{9.3}{7.2}=\dfrac{31}{24}$. ✓

</details>

### Sample Q17 — Set of values of $P$ (9709/43/O/N/12 Q6)

The diagram shows a particle of mass $0.6\,\text{kg}$ on a plane inclined at $25^\circ$ to the horizontal. The particle is acted on by a force of magnitude $P\,\text{N}$ directed up the plane parallel to a line of greatest slope. The coefficient of friction between the particle and the plane is $0.36$. Given that the particle is in equilibrium, find the set of possible values of $P$. **[9]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q6 November 2012*

**Workflow**
1. $R=0.6g\cos25^\circ$, $F_{\max}=0.36R$.
2. Two limiting cases: about to slide down (friction up) and about to slide up (friction down).

<details>
<summary>Worked solution</summary>

$R=5.438$, $F_{\max}=1.958$, $0.6g\sin25^\circ=2.536$.
Lower: $P=2.536-1.958=0.578$; upper: $P=2.536+1.958=4.49$. So $0.578\le P\le4.49$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold, without looking at the solutions, before moving on. They cover friction while moving, a particle about to slide up, a particle that slows down and then slides back, and showing that a particle does not slide back. These are often the hardest questions on Paper 4.

## Further reading / real past-paper practice

- [Examplicity — Forces and equilibrium (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/forces-and-equilibrium) — diagram-led summary of the friction sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 4 of 9 in Mechanics (Paper 4).** Next up: **Chapter 5 — Connected particles**.
