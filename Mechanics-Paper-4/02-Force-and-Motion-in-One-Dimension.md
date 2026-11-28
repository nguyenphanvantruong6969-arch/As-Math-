# Chapter 2 — Force and motion in one dimension

**Paper:** Mechanics (9709/4) · **Coursebook chapter 2** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.4 Newton's laws of motion. This chapter introduces the three laws, mass and weight, and $F=ma$ in a straight line. *(Forces in two dimensions are in [Chapter 3](03-Forces-in-Two-Dimensions.md). Friction is in [Chapter 4](04-Friction.md). Connected particles are in [Chapter 5](05-Connected-Particles.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.4) | Covered in |
|---|---|
| Newton's laws of motion, applied to linear motion of a particle of constant mass under constant forces | Steps 1, 3–5 |
| The relationship between mass and weight, $W=mg$ | Step 2 |
| Motion of a particle moving vertically with constant acceleration | Step 4 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Newton's first law | No resultant force means constant velocity (staying at rest counts). |
| Newton's second law | Resultant force $=ma$. The acceleration points the same way as the resultant force. |
| Newton's third law | If $A$ pushes $B$, then $B$ pushes $A$ with the same size of force in the opposite direction. The two forces act on **different bodies**. |
| Mass and weight | $W=mg$. Take $g=10\,\text{m}\,\text{s}^{-2}$ unless told otherwise. |
| Equation of motion in a straight line | Choose one positive direction. Add the forces with their signs. Set the total equal to $ma$. |
| Vertical motion, "up" positive (for example a lift with cable tension $T$) | $T-mg=ma$ |

---

## Why this matters

This chapter introduces Newton's second law, $F=ma$. Almost every later calculation uses it. All the forces here act along one straight line, which keeps the algebra simple.

**Links to other chapters:**
- **Chapter 1:** once $F=ma$ gives you the acceleration, SUVAT gives you a speed, distance or time.
- **Chapter 3:** forces at angles. You split them into parts along two directions, and meet equilibrium (resultant force $=0$).
- **Chapters 4 and 5:** the same $F=ma$, with friction added (Chapter 4) and with several connected objects (Chapter 5).
- **Chapter 9:** multiply $F=ma$ by the distance moved and you get the work–energy principle.

**Key words in this chapter:**

| Word | What it means |
|---|---|
| **Force** | A push or a pull, measured in newtons (N). |
| **Mass** | How much matter an object has, in kilograms (kg). |
| **Weight** | The force of gravity on an object: $W=mg$. |
| **Resultant force** | The single force that has the same effect as all the forces together. |
| **Driving force** | The force that pushes an object forward, such as from an engine. |
| **Resistance** | A force that acts against the motion, such as air resistance. |
| **Equilibrium** | All the forces balance, so the resultant force is $0$. |
| **Newton's third law pair** | Two forces of equal size and opposite direction, acting on two *different* objects that push or pull on each other. |

---

## Concept breakdown — smallest step first

### Step 1 — Newton's three laws of motion

**First law:** an object stays at rest, or keeps moving at constant velocity, unless a resultant force acts on it. (The **resultant** force is the single force that has the same effect as all the forces together.)

**Second law:** for an object of constant mass $m$, resultant force $F=ma$. The acceleration points in the same direction as the resultant force. You will use this law in almost every question.

**Third law:** if body $A$ pushes or pulls body $B$, then $B$ pushes or pulls $A$ with a force of the same size in the opposite direction. The two forces act on **two different bodies**. For example, a particle presses down on the ground, and the ground presses up on the particle with an equal force (see Example 1 for a common mix-up).

<figure class="graph graph--wide" id="fig-m2-third-law">
<svg viewBox="0 0 740 380" width="100%" role="img" aria-label="Left: the two forces on a book resting on a table, its weight downwards and the table's reaction upwards, each 30 units long. Right: their partners under Newton's third law, which act on different bodies: the book pushes down on the table and the book pulls up on the Earth, again equal in size.">
<g class="panel" data-frame="-3 3 -4 4 40 50 270 270">
<text class="panel-title" x="175" y="38" text-anchor="middle">forces ON the book</text>
<path class="dim" d="M130 201.9L220 201.9"/>
<path class="dim" d="M220 201.9L220 168.1"/>
<path class="dim" d="M220 168.1L130 168.1"/>
<path class="dim" d="M130 168.1L130 201.9"/>
<path class="guide-arrow" d="M175 201.9L175 303.1"/>
<path class="guide-arrow-head" d="M175 303.1L171.5 294.8L178.5 294.8Z"/>
<path class="guide-arrow" d="M175 168.1L175 66.9"/>
<path class="guide-arrow-head" d="M175 66.9L178.5 75.2L171.5 75.2Z"/>
<text class="label label-sm" x="175" y="319.1" text-anchor="middle">weight (Earth pulls book down)</text>
<text class="label label-sm" x="175" y="58.9" text-anchor="middle">reaction (table pushes book up)</text>
</g>
<g class="panel" data-frame="-3 3 -4 4 400 50 270 270">
<text class="panel-title" x="535" y="38" text-anchor="middle">their third-law partners</text>
<path class="dim" d="M436 201.9L517 201.9"/>
<path class="dim" d="M517 201.9L517 168.1"/>
<path class="dim" d="M517 168.1L436 168.1"/>
<path class="dim" d="M436 168.1L436 201.9"/>
<path class="dim" d="M553 201.9L634 201.9"/>
<path class="dim" d="M634 201.9L634 168.1"/>
<path class="dim" d="M634 168.1L553 168.1"/>
<path class="dim" d="M553 168.1L553 201.9"/>
<path class="guide-arrow" d="M476.5 168.1L476.5 66.9"/>
<path class="guide-arrow-head" d="M476.5 66.9L480 75.2L473 75.2Z"/>
<path class="guide-arrow" d="M593.5 201.9L593.5 303.1"/>
<path class="guide-arrow-head" d="M593.5 303.1L590 294.8L597 294.8Z"/>
<text class="label label-sm" x="476.5" y="189" text-anchor="middle">table</text>
<text class="label label-sm" x="593.5" y="189" text-anchor="middle">Earth</text>
<text class="label label-sm" x="476.5" y="58.9" text-anchor="middle">book pushes table</text>
<text class="label label-sm" x="593.5" y="319.1" text-anchor="middle">book pulls Earth</text>
</g>
</svg>
<figcaption><strong>A third-law pair acts on two different bodies.</strong> Weight and reaction are both on the book and merely happen to balance (Newton's first law). The partner of the reaction is the book's push on the table; the partner of the weight is the book's pull on the Earth. Same size, opposite direction, same type of force.</figcaption>
</figure>

### Step 2 — Mass and weight

**Mass** ($m$, in kilograms) is the amount of matter in an object. It does not depend on gravity.

**Weight** ($W$, in newtons) is the pull of gravity on that mass:
$$W=mg$$
On this paper, take $g=10\,\text{m}\,\text{s}^{-2}$ unless the question says otherwise.

<figure class="graph" id="fig-m2-weight-mass">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="Weight against mass: two straight lines through the origin, W equals 10m for the Earth and W equals 1.6m for the Moon. A 10 kg object weighs 100 N on Earth and 16 N on the Moon, but its mass is the same.">
<g class="panel" data-frame="-1 12 -10 120 60 40 440 300">
<path class="axis" d="M60 316.9H500"/>
<path class="axis" d="M93.8 340V40"/>
<path class="axis-head" d="M507 316.9L497 312.4L497 321.4Z"/>
<path class="axis-head" d="M93.8 33L89.3 43L98.3 43Z"/>
<text class="label label-sm" x="504" y="336.9" text-anchor="end">m (kg)</text>
<text class="label label-sm" x="103.8" y="44">W (N)</text>
<path class="tick" d="M263.1 313.4V320.4"/>
<text class="tick-num" x="263.1" y="334.9" text-anchor="middle">5</text>
<path class="tick" d="M432.3 313.4V320.4"/>
<text class="tick-num" x="432.3" y="334.9" text-anchor="middle">10</text>
<path class="tick" d="M90.3 280H97.3"/>
<text class="tick-num" x="82.8" y="284" text-anchor="end">16</text>
<path class="tick" d="M90.3 201.5H97.3"/>
<text class="tick-num" x="82.8" y="205.5" text-anchor="end">50</text>
<path class="tick" d="M90.3 86.2H97.3"/>
<text class="tick-num" x="82.8" y="90.2" text-anchor="end">100</text>
<text class="tick-num" x="85.8" y="333.9" text-anchor="end">0</text>
<path class="guide" d="M432.3 316.9L432.3 86.2"/>
<path class="curve-2" data-fn="line:10,0" d="M93.8 316.9L95.5 315.8L97.1 314.7L98.7 313.6L100.3 312.5L102 311.4L103.6 310.3L105.2 309.2L106.8 308.1L108.4 307L110.1 305.9L111.7 304.8L113.3 303.7L114.9 302.5L116.6 301.4L118.2 300.3L119.8 299.2L121.4 298.1L123 297L124.7 295.9L126.3 294.8L127.9 293.7L129.5 292.6L131.1 291.5L132.8 290.4L134.4 289.3L136 288.2L137.6 287.1L139.3 286L140.9 284.9L142.5 283.8L144.1 282.6L145.7 281.5L147.4 280.4L149 279.3L150.6 278.2L152.2 277.1L153.9 276L155.5 274.9L157.1 273.8L158.7 272.7L160.3 271.6L162 270.5L163.6 269.4L165.2 268.3L166.8 267.2L168.4 266.1L170.1 265L171.7 263.8L173.3 262.7L174.9 261.6L176.6 260.5L178.2 259.4L179.8 258.3L181.4 257.2L183 256.1L184.7 255L186.3 253.9L187.9 252.8L189.5 251.7L191.2 250.6L192.8 249.5L194.4 248.4L196 247.3L197.6 246.2L199.3 245L200.9 243.9L202.5 242.8L204.1 241.7L205.8 240.6L207.4 239.5L209 238.4L210.6 237.3L212.2 236.2L213.9 235.1L215.5 234L217.1 232.9L218.7 231.8L220.3 230.7L222 229.6L223.6 228.5L225.2 227.4L226.8 226.3L228.5 225.1L230.1 224L231.7 222.9L233.3 221.8L234.9 220.7L236.6 219.6L238.2 218.5L239.8 217.4L241.4 216.3L243.1 215.2L244.7 214.1L246.3 213L247.9 211.9L249.5 210.8L251.2 209.7L252.8 208.6L254.4 207.5L256 206.3L257.6 205.2L259.3 204.1L260.9 203L262.5 201.9L264.1 200.8L265.8 199.7L267.4 198.6L269 197.5L270.6 196.4L272.2 195.3L273.9 194.2L275.5 193.1L277.1 192L278.7 190.9L280.4 189.8L282 188.7L283.6 187.5L285.2 186.4L286.8 185.3L288.5 184.2L290.1 183.1L291.7 182L293.3 180.9L294.9 179.8L296.6 178.7L298.2 177.6L299.8 176.5L301.4 175.4L303.1 174.3L304.7 173.2L306.3 172.1L307.9 171L309.5 169.9L311.2 168.8L312.8 167.6L314.4 166.5L316 165.4L317.7 164.3L319.3 163.2L320.9 162.1L322.5 161L324.1 159.9L325.8 158.8L327.4 157.7L329 156.6L330.6 155.5L332.2 154.4L333.9 153.3L335.5 152.2L337.1 151.1L338.7 150L340.4 148.8L342 147.7L343.6 146.6L345.2 145.5L346.8 144.4L348.5 143.3L350.1 142.2L351.7 141.1L353.3 140L355 138.9L356.6 137.8L358.2 136.7L359.8 135.6L361.4 134.5L363.1 133.4L364.7 132.3L366.3 131.2L367.9 130L369.6 128.9L371.2 127.8L372.8 126.7L374.4 125.6L376 124.5L377.7 123.4L379.3 122.3L380.9 121.2L382.5 120.1L384.1 119L385.8 117.9L387.4 116.8L389 115.7L390.6 114.6L392.3 113.5L393.9 112.4L395.5 111.2L397.1 110.1L398.7 109L400.4 107.9L402 106.8L403.6 105.7L405.2 104.6L406.9 103.5L408.5 102.4L410.1 101.3L411.7 100.2L413.3 99.1L415 98L416.6 96.9L418.2 95.8L419.8 94.7L421.4 93.6L423.1 92.5L424.7 91.3L426.3 90.2L427.9 89.1L429.6 88L431.2 86.9L432.8 85.8L434.4 84.7L436 83.6L437.7 82.5L439.3 81.4L440.9 80.3L442.5 79.2L444.2 78.1L445.8 77L447.4 75.9L449 74.8L450.6 73.7L452.3 72.5L453.9 71.4L455.5 70.3L457.1 69.2L458.8 68.1L460.4 67L462 65.9L463.6 64.8L465.2 63.7L466.9 62.6L468.5 61.5L470.1 60.4L471.7 59.3L473.3 58.2L475 57.1L476.6 56L478.2 54.9L479.8 53.7L481.5 52.6L483.1 51.5"/>
<path class="curve-3" data-fn="line:1.6,0" d="M93.8 316.9L95.5 316.7L97.1 316.6L98.7 316.4L100.3 316.2L102 316L103.6 315.9L105.2 315.7L106.8 315.5L108.4 315.3L110.1 315.2L111.7 315L113.3 314.8L114.9 314.6L116.6 314.4L118.2 314.3L119.8 314.1L121.4 313.9L123 313.7L124.7 313.6L126.3 313.4L127.9 313.2L129.5 313L131.1 312.9L132.8 312.7L134.4 312.5L136 312.3L137.6 312.1L139.3 312L140.9 311.8L142.5 311.6L144.1 311.4L145.7 311.3L147.4 311.1L149 310.9L150.6 310.7L152.2 310.6L153.9 310.4L155.5 310.2L157.1 310L158.7 309.8L160.3 309.7L162 309.5L163.6 309.3L165.2 309.1L166.8 309L168.4 308.8L170.1 308.6L171.7 308.4L173.3 308.3L174.9 308.1L176.6 307.9L178.2 307.7L179.8 307.5L181.4 307.4L183 307.2L184.7 307L186.3 306.8L187.9 306.7L189.5 306.5L191.2 306.3L192.8 306.1L194.4 306L196 305.8L197.6 305.6L199.3 305.4L200.9 305.2L202.5 305.1L204.1 304.9L205.8 304.7L207.4 304.5L209 304.4L210.6 304.2L212.2 304L213.9 303.8L215.5 303.7L217.1 303.5L218.7 303.3L220.3 303.1L222 302.9L223.6 302.8L225.2 302.6L226.8 302.4L228.5 302.2L230.1 302.1L231.7 301.9L233.3 301.7L234.9 301.5L236.6 301.4L238.2 301.2L239.8 301L241.4 300.8L243.1 300.6L244.7 300.5L246.3 300.3L247.9 300.1L249.5 299.9L251.2 299.8L252.8 299.6L254.4 299.4L256 299.2L257.6 299.1L259.3 298.9L260.9 298.7L262.5 298.5L264.1 298.3L265.8 298.2L267.4 298L269 297.8L270.6 297.6L272.2 297.5L273.9 297.3L275.5 297.1L277.1 296.9L278.7 296.8L280.4 296.6L282 296.4L283.6 296.2L285.2 296L286.8 295.9L288.5 295.7L290.1 295.5L291.7 295.3L293.3 295.2L294.9 295L296.6 294.8L298.2 294.6L299.8 294.5L301.4 294.3L303.1 294.1L304.7 293.9L306.3 293.7L307.9 293.6L309.5 293.4L311.2 293.2L312.8 293L314.4 292.9L316 292.7L317.7 292.5L319.3 292.3L320.9 292.2L322.5 292L324.1 291.8L325.8 291.6L327.4 291.4L329 291.3L330.6 291.1L332.2 290.9L333.9 290.7L335.5 290.6L337.1 290.4L338.7 290.2L340.4 290L342 289.9L343.6 289.7L345.2 289.5L346.8 289.3L348.5 289.1L350.1 289L351.7 288.8L353.3 288.6L355 288.4L356.6 288.3L358.2 288.1L359.8 287.9L361.4 287.7L363.1 287.6L364.7 287.4L366.3 287.2L367.9 287L369.6 286.8L371.2 286.7L372.8 286.5L374.4 286.3L376 286.1L377.7 286L379.3 285.8L380.9 285.6L382.5 285.4L384.1 285.3L385.8 285.1L387.4 284.9L389 284.7L390.6 284.5L392.3 284.4L393.9 284.2L395.5 284L397.1 283.8L398.7 283.7L400.4 283.5L402 283.3L403.6 283.1L405.2 283L406.9 282.8L408.5 282.6L410.1 282.4L411.7 282.2L413.3 282.1L415 281.9L416.6 281.7L418.2 281.5L419.8 281.4L421.4 281.2L423.1 281L424.7 280.8L426.3 280.7L427.9 280.5L429.6 280.3L431.2 280.1L432.8 279.9L434.4 279.8L436 279.6L437.7 279.4L439.3 279.2L440.9 279.1L442.5 278.9L444.2 278.7L445.8 278.5L447.4 278.4L449 278.2L450.6 278L452.3 277.8L453.9 277.6L455.5 277.5L457.1 277.3L458.8 277.1L460.4 276.9L462 276.8L463.6 276.6L465.2 276.4L466.9 276.2L468.5 276.1L470.1 275.9L471.7 275.7L473.3 275.5L475 275.3L476.6 275.2L478.2 275L479.8 274.8L481.5 274.6L483.1 274.5"/>
<circle class="point" data-id="e5" cx="263.1" cy="201.5" r="4.6"/>
<circle class="point-key" data-id="e10" cx="432.3" cy="86.2" r="4.6"/>
<circle class="point" data-id="m5" cx="263.1" cy="298.5" r="4.6"/>
<circle class="point-key" data-id="m10" cx="432.3" cy="280" r="4.6"/>
<text class="label label-sm label-work" x="424.3" y="80.2" text-anchor="end">100 N on Earth</text>
<text class="label label-sm" x="424.3" y="272" text-anchor="end">16 N on the Moon</text>
<text class="label label-sm" x="110.8" y="86.2" text-anchor="start">W = mg, gradient = g</text>
</g>
</svg>
<figcaption><strong>Mass is fixed; weight depends on g.</strong> W = mg is a line through the origin whose gradient is g. For m = 10 kg: W = 100 N on Earth (g = 10) and 16 N on the Moon (g = 1.6). The mass in F = ma never changes.</figcaption>
</figure>

### Step 3 — The equation of motion in one dimension

For an object moving along one straight line:
1. Choose **one** positive direction.
2. Add the forces pointing that way. Subtract the forces pointing the other way. This gives the resultant force, $F_{\text{net}}$.
3. Write $F_{\text{net}}=ma$ and solve for the unknown.
$$F_{\text{net}}=ma$$

<figure class="graph graph--wide" id="fig-m2-resultant">
<svg viewBox="0 0 740 410" width="100%" role="img" aria-label="Left: a free-body diagram of a 50 kg block with a 400 N driving force to the right, a 150 N resistance to the left, 500 N weight downwards and a 500 N reaction upwards, drawn to a scale where 100 N is one unit of length. Right: the horizontal forces on their own: 400 N right and 150 N left leave a resultant of 250 N to the right.">
<g class="panel" data-frame="-4 7 -7 7 40 50 264 336">
<text class="panel-title" x="172" y="38" text-anchor="middle">forces on the block</text>
<path class="dim" d="M112 232.4L160 232.4"/>
<path class="dim" d="M160 232.4L160 203.6"/>
<path class="dim" d="M160 203.6L112 203.6"/>
<path class="dim" d="M112 203.6L112 232.4"/>
<path class="guide-arrow" d="M160 218L256 218"/>
<path class="guide-arrow-head" d="M256 218L247.7 221.5L247.7 214.5Z"/>
<path class="guide-arrow" d="M112 218L76 218"/>
<path class="guide-arrow-head" d="M76 218L84.3 214.5L84.3 221.5Z"/>
<path class="guide-arrow" d="M136 232.4L136 352.4"/>
<path class="guide-arrow-head" d="M136 352.4L132.5 344.1L139.5 344.1Z"/>
<path class="guide-arrow" d="M136 203.6L136 83.6"/>
<path class="guide-arrow-head" d="M136 83.6L139.5 91.9L132.5 91.9Z"/>
<text class="label label-sm" x="256" y="210" text-anchor="end">drive 400 N</text>
<text class="label label-sm" x="94" y="210" text-anchor="middle">150 N</text>
<text class="label label-sm" x="144" y="356.4" text-anchor="start">weight 500 N</text>
<text class="label label-sm" x="144" y="87.6" text-anchor="start">reaction 500 N</text>
<text class="label label-sm" x="172" y="408" text-anchor="middle">vertical forces cancel</text>
</g>
<g class="panel" data-frame="-1 7 -3 3 400 120 288 216">
<text class="panel-title" x="544" y="108" text-anchor="middle">horizontal forces only</text>
<path class="guide-arrow" d="M436 174L580 174"/>
<path class="guide-arrow-head" d="M580 174L571.7 177.5L571.7 170.5Z"/>
<path class="guide-arrow" d="M436 217.2L382 217.2"/>
<path class="guide-arrow-head" d="M382 217.2L390.3 213.7L390.3 220.7Z"/>
<path class="guide-arrow" d="M436 271.2L526 271.2"/>
<path class="guide-arrow-head" d="M526 271.2L517.7 274.7L517.7 267.7Z"/>
<text class="label label-sm" x="586" y="178" text-anchor="start">400 N</text>
<text class="label label-sm" x="376" y="221.2" text-anchor="end">150 N</text>
<text class="label label-sm label-work" x="532" y="275.2" text-anchor="start">resultant 250 N</text>
<text class="label label-sm label-work" x="544" y="360" text-anchor="middle">250 = 50a, so a = 5 m s⁻²</text>
</g>
</svg>
<figcaption><strong>Resultant = sum of the forces along one line, with signs.</strong> Take right as positive: 400 − 150 = +250 N. Newton's second law: 250 = 50a, so a = 5 m s⁻². The vertical forces balance (500 up, 500 down), so there is no vertical acceleration.</figcaption>
</figure>

### Step 4 — Vertical motion under constant forces

For an object moving straight up or down (a lift on a cable, or a falling stone), use the same method along the vertical line. Choose "up" or "down" as positive, give every force a sign, and solve.

<figure class="graph graph--wide" id="fig-m2-lift">
<svg viewBox="0 0 740 430" width="100%" role="img" aria-label="Three free-body diagrams of a 650 kg lift, with the cable tension T upwards and the weight 6500 N downwards, drawn to a scale of 1000 N per unit. When accelerating upwards the tension arrow is longer than the weight arrow (7670 N); when moving upwards but slowing it is shorter (5330 N); at constant speed they are equal (6500 N).">
<g class="panel" data-frame="-2.5 2.5 -9 10 25 70 220 300">
<text class="panel-title" x="135" y="58" text-anchor="middle">accelerating up, a = +1.8</text>
<path class="dim" d="M91 243.7L179 243.7"/>
<path class="dim" d="M179 243.7L179 212.1"/>
<path class="dim" d="M179 212.1L91 212.1"/>
<path class="dim" d="M91 212.1L91 243.7"/>
<path class="guide-arrow" d="M135 212.1L135 91"/>
<path class="guide-arrow-head" d="M135 91L138.5 99.3L131.5 99.3Z"/>
<path class="guide-arrow" d="M135 243.7L135 346.3"/>
<path class="guide-arrow-head" d="M135 346.3L131.5 338L138.5 338Z"/>
<text class="label label-sm label-work" x="143" y="95" text-anchor="start">T</text>
<text class="label label-sm" x="143" y="350.3" text-anchor="start">W = 6500 N</text>
<text class="label label-sm label-work" x="135" y="392" text-anchor="middle">T = 650 × 11.8 = 7670 N</text>
</g>
<g class="panel" data-frame="-2.5 2.5 -9 10 260 70 220 300">
<text class="panel-title" x="370" y="58" text-anchor="middle">moving up, slowing: a = −1.8</text>
<path class="dim" d="M326 243.7L414 243.7"/>
<path class="dim" d="M414 243.7L414 212.1"/>
<path class="dim" d="M414 212.1L326 212.1"/>
<path class="dim" d="M326 212.1L326 243.7"/>
<path class="guide-arrow" d="M370 212.1L370 127.9"/>
<path class="guide-arrow-head" d="M370 127.9L373.5 136.2L366.5 136.2Z"/>
<path class="guide-arrow" d="M370 243.7L370 346.3"/>
<path class="guide-arrow-head" d="M370 346.3L366.5 338L373.5 338Z"/>
<text class="label label-sm label-work" x="378" y="131.9" text-anchor="start">T</text>
<text class="label label-sm" x="378" y="350.3" text-anchor="start">W = 6500 N</text>
<text class="label label-sm label-work" x="370" y="392" text-anchor="middle">T = 650 × 8.2 = 5330 N</text>
</g>
<g class="panel" data-frame="-2.5 2.5 -9 10 495 70 220 300">
<text class="panel-title" x="605" y="58" text-anchor="middle">constant speed: a = 0</text>
<path class="dim" d="M561 243.7L649 243.7"/>
<path class="dim" d="M649 243.7L649 212.1"/>
<path class="dim" d="M649 212.1L561 212.1"/>
<path class="dim" d="M561 212.1L561 243.7"/>
<path class="guide-arrow" d="M605 212.1L605 109.5"/>
<path class="guide-arrow-head" d="M605 109.5L608.5 117.8L601.5 117.8Z"/>
<path class="guide-arrow" d="M605 243.7L605 346.3"/>
<path class="guide-arrow-head" d="M605 346.3L601.5 338L608.5 338Z"/>
<text class="label label-sm label-work" x="613" y="113.5" text-anchor="start">T</text>
<text class="label label-sm" x="613" y="350.3" text-anchor="start">W = 6500 N</text>
<text class="label label-sm label-work" x="605" y="392" text-anchor="middle">T = 650 × 10 = 6500 N</text>
</g>
</svg>
<figcaption><strong>The cable tension changes; the weight does not.</strong> Up is positive: T − 6500 = 650a. a = +1.8 gives T = 7670 N; a = −1.8 gives T = 5330 N; a = 0 gives T = 6500 N. The resultant is the <em>difference</em> between the two arrows, and it points the way the acceleration points.</figcaption>
</figure>

### Step 5 — General straight-line motion under several forces

Sometimes several forces act along the same line: a driving force, a pull and a resistance. You just get more terms in $F_{\text{net}}$. A resistance given as a number is subtracted from the forces that push the object along. (A resistance worked out from a coefficient of friction, $F=\mu R$, belongs to [Chapter 4](04-Friction.md).)

**Contact force on a person in a lift.** The reading on a scale (the contact force $R$ between floor and person) is not the weight when the lift accelerates. For a person of mass $60$ kg, up positive: $R-600=60a$. Accelerating up at $1.8\ \mathrm{m\,s^{-2}}$: $R=60(10+1.8)=708$ N (feels heavier). Accelerating downward at $1.8$: $R=60(10-1.8)=492$ N (feels lighter). In free fall $a=-10$ and $R=0$.

**Recovering forces and masses from data.** Each run of an experiment gives one equation $F-R=ma$. With two runs you can find both the mass and the unknown resistance: pulls of $60$ N and $90$ N produce accelerations $1.5$ and $3\ \mathrm{m\,s^{-2}}$, so $60-R=1.5m$ and $90-R=3m$. Subtract: $30=1.5m$, so $m=20$ kg and $R=30$ N. Always state the positive direction and check by substituting back into both equations.

**Dynamics linked to a motion graph.** On a $v$–$t$ graph the gradient is $a$. Then $F_{\text{net}}=ma$ gives the resultant force in each stage. To find an unknown driving or braking force, add or subtract the known resistance. Example: an $800$ kg car with $600$ N resistance speeds up at $2\ \mathrm{m\,s^{-2}}$. The resultant is $1600$ N, so the driving force is $2200$ N. At constant speed, the driving force equals the resistance, $600$ N.

**Working back from a stopping distance.** If you are given the stopping distance or time, find the acceleration first (it will be negative). Then find the force. Example: a $1000$ kg car brakes from $20$ m/s to rest in $40$ m. From $0=20^2+2a(40)$, $a=-5$. So the braking force is $1000\times5=5000$ N. The stopping time is $\dfrac{20}{5}=4$ s.

**A cut string or cable.** At the instant the cable is cut the tension is $0$: only the weight acts, so $a=-10\ \mathrm{m\,s^{-2}}$ even if the crate is still moving upward. Example: a crate rising at $5$ m/s at height $10$ m: $h=10+5t-5t^2$. It rises until $v=5-10t=0$ ($t=0.5$ s, $h=11.25$ m) and lands when $t^2-t-2=0$, that is, at $t=2$ s with $v=-15$ m/s.

<figure class="graph" id="fig-m2-vt-forces">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for an 800 kg car with a constant 600 N resistance: speeding up at 2 m/s squared for 5 s, cruising at 10 m/s until t equals 15, then braking at 2.5 m/s squared to rest at t equals 19.">
<g class="panel" data-frame="-1 21 -2 12 60 40 440 300">
<path class="axis" d="M60 297.1H500"/>
<path class="axis" d="M80 340V40"/>
<path class="axis-head" d="M507 297.1L497 292.6L497 301.6Z"/>
<path class="axis-head" d="M80 33L75.5 43L84.5 43Z"/>
<text class="label label-sm" x="504" y="317.1" text-anchor="end">t (s)</text>
<text class="label label-sm" x="90" y="44">v (m/s)</text>
<path class="tick" d="M180 293.6V300.6"/>
<text class="tick-num" x="180" y="315.1" text-anchor="middle">5</text>
<path class="tick" d="M380 293.6V300.6"/>
<text class="tick-num" x="380" y="315.1" text-anchor="middle">15</text>
<path class="tick" d="M460 293.6V300.6"/>
<text class="tick-num" x="460" y="315.1" text-anchor="middle">19</text>
<path class="tick" d="M76.5 82.9H83.5"/>
<text class="tick-num" x="69" y="86.9" text-anchor="end">10</text>
<text class="tick-num" x="72" y="314.1" text-anchor="end">0</text>
<path class="curve" data-fn="line:2,0" d="M80 297.1L80.4 296.2L80.8 295.4L81.2 294.5L81.7 293.6L82.1 292.7L82.5 291.8L82.9 290.9L83.3 290L83.8 289.1L84.2 288.2L84.6 287.3L85 286.4L85.4 285.5L85.8 284.6L86.2 283.8L86.7 282.9L87.1 282L87.5 281.1L87.9 280.2L88.3 279.3L88.8 278.4L89.2 277.5L89.6 276.6L90 275.7L90.4 274.8L90.8 273.9L91.2 273L91.7 272.1L92.1 271.2L92.5 270.4L92.9 269.5L93.3 268.6L93.8 267.7L94.2 266.8L94.6 265.9L95 265L95.4 264.1L95.8 263.2L96.2 262.3L96.7 261.4L97.1 260.5L97.5 259.6L97.9 258.8L98.3 257.9L98.8 257L99.2 256.1L99.6 255.2L100 254.3L100.4 253.4L100.8 252.5L101.2 251.6L101.7 250.7L102.1 249.8L102.5 248.9L102.9 248L103.3 247.1L103.8 246.2L104.2 245.4L104.6 244.5L105 243.6L105.4 242.7L105.8 241.8L106.2 240.9L106.7 240L107.1 239.1L107.5 238.2L107.9 237.3L108.3 236.4L108.8 235.5L109.2 234.6L109.6 233.7L110 232.9L110.4 232L110.8 231.1L111.2 230.2L111.7 229.3L112.1 228.4L112.5 227.5L112.9 226.6L113.3 225.7L113.8 224.8L114.2 223.9L114.6 223L115 222.1L115.4 221.3L115.8 220.4L116.2 219.5L116.7 218.6L117.1 217.7L117.5 216.8L117.9 215.9L118.3 215L118.8 214.1L119.2 213.2L119.6 212.3L120 211.4L120.4 210.5L120.8 209.6L121.2 208.8L121.7 207.9L122.1 207L122.5 206.1L122.9 205.2L123.3 204.3L123.8 203.4L124.2 202.5L124.6 201.6L125 200.7L125.4 199.8L125.8 198.9L126.2 198L126.7 197.1L127.1 196.2L127.5 195.4L127.9 194.5L128.3 193.6L128.8 192.7L129.2 191.8L129.6 190.9L130 190L130.4 189.1L130.8 188.2L131.2 187.3L131.7 186.4L132.1 185.5L132.5 184.6L132.9 183.8L133.3 182.9L133.8 182L134.2 181.1L134.6 180.2L135 179.3L135.4 178.4L135.8 177.5L136.2 176.6L136.7 175.7L137.1 174.8L137.5 173.9L137.9 173L138.3 172.1L138.8 171.2L139.2 170.4L139.6 169.5L140 168.6L140.4 167.7L140.8 166.8L141.2 165.9L141.7 165L142.1 164.1L142.5 163.2L142.9 162.3L143.3 161.4L143.8 160.5L144.2 159.6L144.6 158.8L145 157.9L145.4 157L145.8 156.1L146.2 155.2L146.7 154.3L147.1 153.4L147.5 152.5L147.9 151.6L148.3 150.7L148.8 149.8L149.2 148.9L149.6 148L150 147.1L150.4 146.2L150.8 145.4L151.2 144.5L151.7 143.6L152.1 142.7L152.5 141.8L152.9 140.9L153.3 140L153.8 139.1L154.2 138.2L154.6 137.3L155 136.4L155.4 135.5L155.8 134.6L156.2 133.8L156.7 132.9L157.1 132L157.5 131.1L157.9 130.2L158.3 129.3L158.8 128.4L159.2 127.5L159.6 126.6L160 125.7L160.4 124.8L160.8 123.9L161.2 123L161.7 122.1L162.1 121.2L162.5 120.4L162.9 119.5L163.3 118.6L163.8 117.7L164.2 116.8L164.6 115.9L165 115L165.4 114.1L165.8 113.2L166.2 112.3L166.7 111.4L167.1 110.5L167.5 109.6L167.9 108.8L168.3 107.9L168.8 107L169.2 106.1L169.6 105.2L170 104.3L170.4 103.4L170.8 102.5L171.2 101.6L171.7 100.7L172.1 99.8L172.5 98.9L172.9 98L173.3 97.1L173.8 96.2L174.2 95.4L174.6 94.5L175 93.6L175.4 92.7L175.8 91.8L176.2 90.9L176.7 90L177.1 89.1L177.5 88.2L177.9 87.3L178.3 86.4L178.8 85.5L179.2 84.6L179.6 83.7L180 82.9"/>
<path class="curve" data-fn="line:0,10" d="M180 82.9L180.8 82.9L181.7 82.9L182.5 82.9L183.3 82.9L184.2 82.9L185 82.9L185.8 82.9L186.7 82.9L187.5 82.9L188.3 82.9L189.2 82.9L190 82.9L190.8 82.9L191.7 82.9L192.5 82.9L193.3 82.9L194.2 82.9L195 82.9L195.8 82.9L196.7 82.9L197.5 82.9L198.3 82.9L199.2 82.9L200 82.9L200.8 82.9L201.7 82.9L202.5 82.9L203.3 82.9L204.2 82.9L205 82.9L205.8 82.9L206.7 82.9L207.5 82.9L208.3 82.9L209.2 82.9L210 82.9L210.8 82.9L211.7 82.9L212.5 82.9L213.3 82.9L214.2 82.9L215 82.9L215.8 82.9L216.7 82.9L217.5 82.9L218.3 82.9L219.2 82.9L220 82.9L220.8 82.9L221.7 82.9L222.5 82.9L223.3 82.9L224.2 82.9L225 82.9L225.8 82.9L226.7 82.9L227.5 82.9L228.3 82.9L229.2 82.9L230 82.9L230.8 82.9L231.7 82.9L232.5 82.9L233.3 82.9L234.2 82.9L235 82.9L235.8 82.9L236.7 82.9L237.5 82.9L238.3 82.9L239.2 82.9L240 82.9L240.8 82.9L241.7 82.9L242.5 82.9L243.3 82.9L244.2 82.9L245 82.9L245.8 82.9L246.7 82.9L247.5 82.9L248.3 82.9L249.2 82.9L250 82.9L250.8 82.9L251.7 82.9L252.5 82.9L253.3 82.9L254.2 82.9L255 82.9L255.8 82.9L256.7 82.9L257.5 82.9L258.3 82.9L259.2 82.9L260 82.9L260.8 82.9L261.7 82.9L262.5 82.9L263.3 82.9L264.2 82.9L265 82.9L265.8 82.9L266.7 82.9L267.5 82.9L268.3 82.9L269.2 82.9L270 82.9L270.8 82.9L271.7 82.9L272.5 82.9L273.3 82.9L274.2 82.9L275 82.9L275.8 82.9L276.7 82.9L277.5 82.9L278.3 82.9L279.2 82.9L280 82.9L280.8 82.9L281.7 82.9L282.5 82.9L283.3 82.9L284.2 82.9L285 82.9L285.8 82.9L286.7 82.9L287.5 82.9L288.3 82.9L289.2 82.9L290 82.9L290.8 82.9L291.7 82.9L292.5 82.9L293.3 82.9L294.2 82.9L295 82.9L295.8 82.9L296.7 82.9L297.5 82.9L298.3 82.9L299.2 82.9L300 82.9L300.8 82.9L301.7 82.9L302.5 82.9L303.3 82.9L304.2 82.9L305 82.9L305.8 82.9L306.7 82.9L307.5 82.9L308.3 82.9L309.2 82.9L310 82.9L310.8 82.9L311.7 82.9L312.5 82.9L313.3 82.9L314.2 82.9L315 82.9L315.8 82.9L316.7 82.9L317.5 82.9L318.3 82.9L319.2 82.9L320 82.9L320.8 82.9L321.7 82.9L322.5 82.9L323.3 82.9L324.2 82.9L325 82.9L325.8 82.9L326.7 82.9L327.5 82.9L328.3 82.9L329.2 82.9L330 82.9L330.8 82.9L331.7 82.9L332.5 82.9L333.3 82.9L334.2 82.9L335 82.9L335.8 82.9L336.7 82.9L337.5 82.9L338.3 82.9L339.2 82.9L340 82.9L340.8 82.9L341.7 82.9L342.5 82.9L343.3 82.9L344.2 82.9L345 82.9L345.8 82.9L346.7 82.9L347.5 82.9L348.3 82.9L349.2 82.9L350 82.9L350.8 82.9L351.7 82.9L352.5 82.9L353.3 82.9L354.2 82.9L355 82.9L355.8 82.9L356.7 82.9L357.5 82.9L358.3 82.9L359.2 82.9L360 82.9L360.8 82.9L361.7 82.9L362.5 82.9L363.3 82.9L364.2 82.9L365 82.9L365.8 82.9L366.7 82.9L367.5 82.9L368.3 82.9L369.2 82.9L370 82.9L370.8 82.9L371.7 82.9L372.5 82.9L373.3 82.9L374.2 82.9L375 82.9L375.8 82.9L376.7 82.9L377.5 82.9L378.3 82.9L379.2 82.9L380 82.9"/>
<path class="curve" data-fn="line:-2.5,47.5" d="M380 82.9L380.3 83.8L380.7 84.6L381 85.5L381.3 86.4L381.7 87.3L382 88.2L382.3 89.1L382.7 90L383 90.9L383.3 91.8L383.7 92.7L384 93.6L384.3 94.5L384.7 95.4L385 96.2L385.3 97.1L385.7 98L386 98.9L386.3 99.8L386.7 100.7L387 101.6L387.3 102.5L387.7 103.4L388 104.3L388.3 105.2L388.7 106.1L389 107L389.3 107.9L389.7 108.7L390 109.6L390.3 110.5L390.7 111.4L391 112.3L391.3 113.2L391.7 114.1L392 115L392.3 115.9L392.7 116.8L393 117.7L393.3 118.6L393.7 119.5L394 120.4L394.3 121.2L394.7 122.1L395 123L395.3 123.9L395.7 124.8L396 125.7L396.3 126.6L396.7 127.5L397 128.4L397.3 129.3L397.7 130.2L398 131.1L398.3 132L398.7 132.9L399 133.8L399.3 134.6L399.7 135.5L400 136.4L400.3 137.3L400.7 138.2L401 139.1L401.3 140L401.7 140.9L402 141.8L402.3 142.7L402.7 143.6L403 144.5L403.3 145.4L403.7 146.3L404 147.1L404.3 148L404.7 148.9L405 149.8L405.3 150.7L405.7 151.6L406 152.5L406.3 153.4L406.7 154.3L407 155.2L407.3 156.1L407.7 157L408 157.9L408.3 158.8L408.7 159.6L409 160.5L409.3 161.4L409.7 162.3L410 163.2L410.3 164.1L410.7 165L411 165.9L411.3 166.8L411.7 167.7L412 168.6L412.3 169.5L412.7 170.4L413 171.2L413.3 172.1L413.7 173L414 173.9L414.3 174.8L414.7 175.7L415 176.6L415.3 177.5L415.7 178.4L416 179.3L416.3 180.2L416.7 181.1L417 182L417.3 182.9L417.7 183.7L418 184.6L418.3 185.5L418.7 186.4L419 187.3L419.3 188.2L419.7 189.1L420 190L420.3 190.9L420.7 191.8L421 192.7L421.3 193.6L421.7 194.5L422 195.4L422.3 196.3L422.7 197.1L423 198L423.3 198.9L423.7 199.8L424 200.7L424.3 201.6L424.7 202.5L425 203.4L425.3 204.3L425.7 205.2L426 206.1L426.3 207L426.7 207.9L427 208.8L427.3 209.6L427.7 210.5L428 211.4L428.3 212.3L428.7 213.2L429 214.1L429.3 215L429.7 215.9L430 216.8L430.3 217.7L430.7 218.6L431 219.5L431.3 220.4L431.7 221.2L432 222.1L432.3 223L432.7 223.9L433 224.8L433.3 225.7L433.7 226.6L434 227.5L434.3 228.4L434.7 229.3L435 230.2L435.3 231.1L435.7 232L436 232.9L436.3 233.7L436.7 234.6L437 235.5L437.3 236.4L437.7 237.3L438 238.2L438.3 239.1L438.7 240L439 240.9L439.3 241.8L439.7 242.7L440 243.6L440.3 244.5L440.7 245.4L441 246.2L441.3 247.1L441.7 248L442 248.9L442.3 249.8L442.7 250.7L443 251.6L443.3 252.5L443.7 253.4L444 254.3L444.3 255.2L444.7 256.1L445 257L445.3 257.9L445.7 258.7L446 259.6L446.3 260.5L446.7 261.4L447 262.3L447.3 263.2L447.7 264.1L448 265L448.3 265.9L448.7 266.8L449 267.7L449.3 268.6L449.7 269.5L450 270.4L450.3 271.2L450.7 272.1L451 273L451.3 273.9L451.7 274.8L452 275.7L452.3 276.6L452.7 277.5L453 278.4L453.3 279.3L453.7 280.2L454 281.1L454.3 282L454.7 282.9L455 283.8L455.3 284.6L455.7 285.5L456 286.4L456.3 287.3L456.7 288.2L457 289.1L457.3 290L457.7 290.9L458 291.8L458.3 292.7L458.7 293.6L459 294.5L459.3 295.4L459.7 296.3L460 297.1"/>
<circle class="point" data-id="p5" cx="180" cy="82.9" r="4.6"/>
<circle class="point" data-id="p15" cx="380" cy="82.9" r="4.6"/>
<circle class="point" data-id="p19" cx="460" cy="297.1" r="4.6"/>
<text class="label label-sm" x="196" y="200.7" text-anchor="start">a = 2: resultant 1600 N</text>
<text class="label label-sm label-work" x="196" y="224.3" text-anchor="start">drive = 1600 + 600 = 2200 N</text>
<text class="label label-sm label-work" x="280" y="72.9" text-anchor="middle">a = 0: drive = resistance = 600 N</text>
<text class="label label-sm" x="426" y="147.1" text-anchor="start">a = −2.5</text>
<text class="label label-sm" x="426" y="168.6" text-anchor="start">resultant −2000 N</text>
</g>
</svg>
<figcaption><strong>The gradient of the v–t graph gives the resultant force.</strong> Stage 1: a = 2, resultant 800 × 2 = 1600 N, so drive = 1600 + 600 = 2200 N. Stage 2: a = 0, resultant 0, drive = 600 N. Stage 3: a = −2.5, resultant −2000 N, so the braking system supplies 1400 N against the 600 N resistance.</figcaption>
</figure>

<figure class="graph" id="fig-m2-stopping">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for a 1000 kg car braking from 20 m/s to rest in a straight line, drawn as a falling line from (0, 20) to (4, 0). The triangle under it has area 40 m, the stopping distance, and the gradient is minus 5 m/s squared.">
<g class="panel" data-frame="-1 6 -3 24 60 40 440 300">
<polygon class="shade" points="122.9,306.7 122.9,84.4 374.3,306.7"/>
<path class="axis" d="M60 306.7H500"/>
<path class="axis" d="M122.9 340V40"/>
<path class="axis-head" d="M507 306.7L497 302.2L497 311.2Z"/>
<path class="axis-head" d="M122.9 33L118.4 43L127.4 43Z"/>
<text class="label label-sm" x="504" y="326.7" text-anchor="end">t (s)</text>
<text class="label label-sm" x="132.9" y="44">v (m/s)</text>
<path class="tick" d="M248.6 303.2V310.2"/>
<text class="tick-num" x="248.6" y="324.7" text-anchor="middle">2</text>
<path class="tick" d="M374.3 303.2V310.2"/>
<text class="tick-num" x="374.3" y="324.7" text-anchor="middle">4</text>
<path class="tick" d="M119.4 195.6H126.4"/>
<text class="tick-num" x="111.9" y="199.6" text-anchor="end">10</text>
<path class="tick" d="M119.4 84.4H126.4"/>
<text class="tick-num" x="111.9" y="88.4" text-anchor="end">20</text>
<text class="tick-num" x="114.9" y="323.7" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:-5,20" d="M122.9 84.4L123.9 85.4L125 86.3L126 87.2L127 88.1L128.1 89.1L129.1 90L130.2 90.9L131.2 91.9L132.3 92.8L133.3 93.7L134.4 94.6L135.4 95.6L136.5 96.5L137.5 97.4L138.6 98.3L139.6 99.3L140.7 100.2L141.7 101.1L142.8 102L143.8 103L144.9 103.9L145.9 104.8L147 105.7L148 106.7L149 107.6L150.1 108.5L151.1 109.4L152.2 110.4L153.2 111.3L154.3 112.2L155.3 113.1L156.4 114.1L157.4 115L158.5 115.9L159.5 116.9L160.6 117.8L161.6 118.7L162.7 119.6L163.7 120.6L164.8 121.5L165.8 122.4L166.9 123.3L167.9 124.3L169 125.2L170 126.1L171 127L172.1 128L173.1 128.9L174.2 129.8L175.2 130.7L176.3 131.7L177.3 132.6L178.4 133.5L179.4 134.4L180.5 135.4L181.5 136.3L182.6 137.2L183.6 138.1L184.7 139.1L185.7 140L186.8 140.9L187.8 141.9L188.9 142.8L189.9 143.7L191 144.6L192 145.6L193 146.5L194.1 147.4L195.1 148.3L196.2 149.3L197.2 150.2L198.3 151.1L199.3 152L200.4 153L201.4 153.9L202.5 154.8L203.5 155.7L204.6 156.7L205.6 157.6L206.7 158.5L207.7 159.4L208.8 160.4L209.8 161.3L210.9 162.2L211.9 163.1L213 164.1L214 165L215 165.9L216.1 166.9L217.1 167.8L218.2 168.7L219.2 169.6L220.3 170.6L221.3 171.5L222.4 172.4L223.4 173.3L224.5 174.3L225.5 175.2L226.6 176.1L227.6 177L228.7 178L229.7 178.9L230.8 179.8L231.8 180.7L232.9 181.7L233.9 182.6L235 183.5L236 184.4L237 185.4L238.1 186.3L239.1 187.2L240.2 188.1L241.2 189.1L242.3 190L243.3 190.9L244.4 191.9L245.4 192.8L246.5 193.7L247.5 194.6L248.6 195.6L249.6 196.5L250.7 197.4L251.7 198.3L252.8 199.3L253.8 200.2L254.9 201.1L255.9 202L257 203L258 203.9L259 204.8L260.1 205.7L261.1 206.7L262.2 207.6L263.2 208.5L264.3 209.4L265.3 210.4L266.4 211.3L267.4 212.2L268.5 213.1L269.5 214.1L270.6 215L271.6 215.9L272.7 216.9L273.7 217.8L274.8 218.7L275.8 219.6L276.9 220.6L277.9 221.5L279 222.4L280 223.3L281 224.3L282.1 225.2L283.1 226.1L284.2 227L285.2 228L286.3 228.9L287.3 229.8L288.4 230.7L289.4 231.7L290.5 232.6L291.5 233.5L292.6 234.4L293.6 235.4L294.7 236.3L295.7 237.2L296.8 238.1L297.8 239.1L298.9 240L299.9 240.9L301 241.9L302 242.8L303 243.7L304.1 244.6L305.1 245.6L306.2 246.5L307.2 247.4L308.3 248.3L309.3 249.3L310.4 250.2L311.4 251.1L312.5 252L313.5 253L314.6 253.9L315.6 254.8L316.7 255.7L317.7 256.7L318.8 257.6L319.8 258.5L320.9 259.4L321.9 260.4L323 261.3L324 262.2L325 263.1L326.1 264.1L327.1 265L328.2 265.9L329.2 266.9L330.3 267.8L331.3 268.7L332.4 269.6L333.4 270.6L334.5 271.5L335.5 272.4L336.6 273.3L337.6 274.3L338.7 275.2L339.7 276.1L340.8 277L341.8 278L342.9 278.9L343.9 279.8L345 280.7L346 281.7L347 282.6L348.1 283.5L349.1 284.4L350.2 285.4L351.2 286.3L352.3 287.2L353.3 288.1L354.4 289.1L355.4 290L356.5 290.9L357.5 291.9L358.6 292.8L359.6 293.7L360.7 294.6L361.7 295.6L362.8 296.5L363.8 297.4L364.9 298.3L365.9 299.3L367 300.2L368 301.1L369 302L370.1 303L371.1 303.9L372.2 304.8L373.2 305.7L374.3 306.7"/>
<circle class="point" data-id="u" cx="122.9" cy="84.4" r="4.6"/>
<circle class="point" data-id="mid" cx="248.6" cy="195.6" r="4.6"/>
<circle class="point-key" data-id="stop" cx="374.3" cy="306.7" r="4.6"/>
<text class="label label-sm label-work" x="132.3" y="256.7" text-anchor="start">area = ½ × 4 × 20 = 40 m</text>
<text class="label label-sm" x="256.6" y="189.6" text-anchor="start">(2, 10)</text>
<text class="label label-sm" x="382.3" y="294.7" text-anchor="start">stops at t = 4 s</text>
<text class="label label-sm" x="280" y="106.7" text-anchor="start">gradient a = −5 m s⁻²</text>
</g>
</svg>
<figcaption><strong>Inverse dynamics: use the stopping condition to find a, then F = ma.</strong> v² = u² + 2as gives 0 = 400 + 2a(40), so a = −5 and F = 1000 × 5 = 5000 N. The stopping time is t = (0 − 20)/(−5) = 4 s, and the area under the graph (½ × 4 × 20 = 40) confirms the distance.</figcaption>
</figure>

<figure class="graph" id="fig-m2-cut">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="Height against time for a crate that is rising at 5 m/s at a height of 10 m when its cable is cut. It carries on upwards to 11.25 m at t equals 0.5 and then falls, reaching the ground at t equals 2.">
<g class="panel" data-frame="-0.5 2.5 -2 14 60 40 440 300">
<path class="axis" d="M60 302.5H500"/>
<path class="axis" d="M133.3 340V40"/>
<path class="axis-head" d="M507 302.5L497 298L497 307Z"/>
<path class="axis-head" d="M133.3 33L128.8 43L137.8 43Z"/>
<text class="label label-sm" x="504" y="322.5" text-anchor="end">t (s)</text>
<text class="label label-sm" x="143.3" y="44">h (m)</text>
<path class="tick" d="M206.7 299V306"/>
<text class="tick-num" x="206.7" y="320.5" text-anchor="middle">0.5</text>
<path class="tick" d="M280 299V306"/>
<text class="tick-num" x="280" y="320.5" text-anchor="middle">1</text>
<path class="tick" d="M353.3 299V306"/>
<text class="tick-num" x="353.3" y="320.5" text-anchor="middle">1.5</text>
<path class="tick" d="M426.7 299V306"/>
<text class="tick-num" x="426.7" y="320.5" text-anchor="middle">2</text>
<path class="tick" d="M129.8 115H136.8"/>
<text class="tick-num" x="122.3" y="119" text-anchor="end">10</text>
<text class="tick-num" x="125.3" y="319.5" text-anchor="end">0</text>
<path class="guide" d="M206.7 302.5L206.7 91.6"/>
<path class="curve" data-fn="poly:-5,5,10" d="M133.3 115Q280 21.2 426.7 302.5"/>
<circle class="point" data-id="cut" cx="133.3" cy="115" r="4.6"/>
<circle class="point-key" data-id="top" cx="206.7" cy="91.6" r="4.6"/>
<circle class="point" data-id="ground" cx="426.7" cy="302.5" r="4.6"/>
<text class="label label-sm" x="141.3" y="133" text-anchor="start">cable cut, v = 5 up</text>
<text class="label label-sm" x="214.7" y="85.6" text-anchor="start">highest (0.5, 11.25)</text>
<text class="label label-sm" x="434.7" y="290.5" text-anchor="start">lands t = 2, v = −15</text>
<text class="label label-sm label-work" x="148" y="199.4" text-anchor="start">after the cut: only weight, a = −10</text>
</g>
</svg>
<figcaption><strong>After the cable is cut the tension is 0: only the weight acts.</strong> a = −10 immediately, even though the crate is still moving up. h = 10 + 5t − 5t²; v = 5 − 10t = 0 at t = 0.5 (h = 11.25); h = 0 when t² − t − 2 = 0, t = 2, with v = 5 − 20 = −15 m/s.</figcaption>
</figure>

<figure class="graph" id="fig-m2-recover">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A graph of applied force F against acceleration a for one body: two measurements (1.5, 60) and (3, 90) lie on a straight line with gradient 20 that cuts the F axis at 30.">
<g class="panel" data-frame="-0.5 4 -10 110 60 40 440 300">
<path class="axis" d="M60 315H500"/>
<path class="axis" d="M108.9 340V40"/>
<path class="axis-head" d="M507 315L497 310.5L497 319.5Z"/>
<path class="axis-head" d="M108.9 33L104.4 43L113.4 43Z"/>
<text class="label label-sm" x="504" y="335" text-anchor="end">a (m s⁻²)</text>
<text class="label label-sm" x="118.9" y="44">F (N)</text>
<path class="tick" d="M255.6 311.5V318.5"/>
<text class="tick-num" x="255.6" y="333" text-anchor="middle">1.5</text>
<path class="tick" d="M402.2 311.5V318.5"/>
<text class="tick-num" x="402.2" y="333" text-anchor="middle">3</text>
<path class="tick" d="M105.4 240H112.4"/>
<text class="tick-num" x="97.9" y="244" text-anchor="end">30</text>
<path class="tick" d="M105.4 165H112.4"/>
<text class="tick-num" x="97.9" y="169" text-anchor="end">60</text>
<path class="tick" d="M105.4 90H112.4"/>
<text class="tick-num" x="97.9" y="94" text-anchor="end">90</text>
<text class="tick-num" x="100.9" y="332" text-anchor="end">0</text>
<path class="guide" d="M255.6 315L255.6 165"/>
<path class="guide" d="M402.2 315L402.2 90"/>
<path class="curve-2" data-fn="line:20,30" d="M108.9 240L110.4 239.2L112 238.4L113.5 237.6L115.1 236.8L116.6 236L118.2 235.2L119.7 234.5L121.3 233.7L122.8 232.9L124.4 232.1L125.9 231.3L127.5 230.5L129 229.7L130.6 228.9L132.1 228.1L133.7 227.3L135.2 226.5L136.8 225.8L138.3 225L139.9 224.2L141.4 223.4L142.9 222.6L144.5 221.8L146 221L147.6 220.2L149.1 219.4L150.7 218.6L152.2 217.8L153.8 217L155.3 216.2L156.9 215.5L158.4 214.7L160 213.9L161.5 213.1L163.1 212.3L164.6 211.5L166.2 210.7L167.7 209.9L169.3 209.1L170.8 208.3L172.4 207.5L173.9 206.8L175.5 206L177 205.2L178.6 204.4L180.1 203.6L181.7 202.8L183.2 202L184.7 201.2L186.3 200.4L187.8 199.6L189.4 198.8L190.9 198L192.5 197.2L194 196.5L195.6 195.7L197.1 194.9L198.7 194.1L200.2 193.3L201.8 192.5L203.3 191.7L204.9 190.9L206.4 190.1L208 189.3L209.5 188.5L211.1 187.8L212.6 187L214.2 186.2L215.7 185.4L217.3 184.6L218.8 183.8L220.4 183L221.9 182.2L223.5 181.4L225 180.6L226.5 179.8L228.1 179L229.6 178.2L231.2 177.5L232.7 176.7L234.3 175.9L235.8 175.1L237.4 174.3L238.9 173.5L240.5 172.7L242 171.9L243.6 171.1L245.1 170.3L246.7 169.5L248.2 168.8L249.8 168L251.3 167.2L252.9 166.4L254.4 165.6L256 164.8L257.5 164L259.1 163.2L260.6 162.4L262.2 161.6L263.7 160.8L265.3 160L266.8 159.2L268.3 158.5L269.9 157.7L271.4 156.9L273 156.1L274.5 155.3L276.1 154.5L277.6 153.7L279.2 152.9L280.7 152.1L282.3 151.3L283.8 150.5L285.4 149.8L286.9 149L288.5 148.2L290 147.4L291.6 146.6L293.1 145.8L294.7 145L296.2 144.2L297.8 143.4L299.3 142.6L300.9 141.8L302.4 141L304 140.2L305.5 139.5L307.1 138.7L308.6 137.9L310.1 137.1L311.7 136.3L313.2 135.5L314.8 134.7L316.3 133.9L317.9 133.1L319.4 132.3L321 131.5L322.5 130.8L324.1 130L325.6 129.2L327.2 128.4L328.7 127.6L330.3 126.8L331.8 126L333.4 125.2L334.9 124.4L336.5 123.6L338 122.8L339.6 122L341.1 121.2L342.7 120.5L344.2 119.7L345.8 118.9L347.3 118.1L348.9 117.3L350.4 116.5L351.9 115.7L353.5 114.9L355 114.1L356.6 113.3L358.1 112.5L359.7 111.8L361.2 111L362.8 110.2L364.3 109.4L365.9 108.6L367.4 107.8L369 107L370.5 106.2L372.1 105.4L373.6 104.6L375.2 103.8L376.7 103L378.3 102.3L379.8 101.5L381.4 100.7L382.9 99.9L384.5 99.1L386 98.3L387.6 97.5L389.1 96.7L390.7 95.9L392.2 95.1L393.7 94.3L395.3 93.5L396.8 92.7L398.4 92L399.9 91.2L401.5 90.4L403 89.6L404.6 88.8L406.1 88L407.7 87.2L409.2 86.4L410.8 85.6L412.3 84.8L413.9 84L415.4 83.3L417 82.5L418.5 81.7L420.1 80.9L421.6 80.1L423.2 79.3L424.7 78.5L426.3 77.7L427.8 76.9L429.4 76.1L430.9 75.3L432.5 74.5L434 73.8L435.5 73L437.1 72.2L438.6 71.4L440.2 70.6L441.7 69.8L443.3 69L444.8 68.2L446.4 67.4L447.9 66.6L449.5 65.8L451 65L452.6 64.2L454.1 63.5L455.7 62.7L457.2 61.9L458.8 61.1L460.3 60.3L461.9 59.5L463.4 58.7L465 57.9L466.5 57.1L468.1 56.3L469.6 55.5L471.2 54.8L472.7 54L474.3 53.2L475.8 52.4L477.3 51.6L478.9 50.8L480.4 50"/>
<circle class="point-key" data-id="intercept" cx="108.9" cy="240" r="4.6"/>
<circle class="point" data-id="run1" cx="255.6" cy="165" r="4.6"/>
<circle class="point" data-id="run2" cx="402.2" cy="90" r="4.6"/>
<text class="label label-sm label-work" x="118.9" y="258" text-anchor="start">a = 0: F = R = 30 N</text>
<text class="label label-sm" x="247.6" y="159" text-anchor="end">(1.5, 60)</text>
<text class="label label-sm" x="394.2" y="84" text-anchor="end">(3, 90)</text>
<text class="label label-sm" x="338" y="207.5" text-anchor="start">gradient = mass = 20 kg</text>
</g>
</svg>
<figcaption><strong>Two measurements give both unknowns.</strong> F − R = ma gives F = ma + R, a straight line in (a, F): 60 − R = 1.5m and 90 − R = 3m. Subtract: 30 = 1.5m, so m = 20 kg and R = 30 N. The gradient is the mass; the F-intercept is the resistance.</figcaption>
</figure>

---

## Workflow diagrams

**A — Setting up the equation of motion**

```mermaid
flowchart TD
    A["Forces along one straight line"] --> B["Draw every force acting along the line"]
    B --> C["Choose ONE positive direction and use it for every force"]
    C --> D["Resultant force = sum of the forces, each with its sign"]
    D --> E["Write F = ma and solve for the unknown"]
```

**B — Vertical motion: which sign for which force?**

```mermaid
flowchart TD
    A["Vertical motion, 'up' is positive"] --> B["Tension or upward push: positive"]
    A --> C["Weight mg: negative (it acts down)"]
    A --> D{"Which way is the object moving?"}
    D -->|Up| E["Air resistance acts down: negative"]
    D -->|Down| F["Air resistance acts up: positive"]
```

---

## Worked examples

### Example 1 — Newton's third law: a common mix-up

*A block of weight $30\,\text{N}$ rests on a horizontal table. Identify the Newton's third law pair for the contact force, and explain why the block's weight and the table's normal reaction on it are **not** a third-law pair.*

The block pushes down on the table with $30\,\text{N}$, and the table pushes up on the block with $30\,\text{N}$. These two **are** a third-law pair: same type of force (contact), same size, opposite directions, on two different bodies.

The block's weight and the table's normal reaction both act on the **block**, so they cannot be a third-law pair. They are equal only because the block is not accelerating, which is Newton's **second** law.

### Example 2 — Mass and weight

*Find the weight of a particle of mass $9\,\text{kg}$.* $\quad W=9\times10=90\,\text{N}$.

### Example 3 — Basic equation of motion

*A particle of mass $5\,\text{kg}$ is acted on by a resultant horizontal force of $12\,\text{N}$. Find its acceleration.*

$$a=\frac Fm=\frac{12}5=2.4\,\text{m}\,\text{s}^{-2}$$

### Example 4 — Vertical motion: a lift, accelerating and decelerating

*A lift of mass $650\,\text{kg}$ hangs from a cable. Find the tension when the lift (a) accelerates upward at $1.8\,\text{m}\,\text{s}^{-2}$, (b) decelerates at $1.8\,\text{m}\,\text{s}^{-2}$ while still moving upward.*

Taking "up" as positive:

(a) $T-mg=ma \implies T=m(g+a)=650(10+1.8)=650(11.8)=7670\,\text{N}$.

(b) Slowing down while moving up means the acceleration points down, so $a=-1.8\,\text{m}\,\text{s}^{-2}$. Then $T=650(10-1.8)=650(8.2)=5330\,\text{N}$.

### Example 5 — Vertical motion: falling against resistance

*A particle of mass $2.5\,\text{kg}$ falls vertically from rest against a constant resistance of $5\,\text{N}$. Find its acceleration.*

$$mg-\text{resistance}=ma \implies 2.5(10)-5=2.5a \implies 20=2.5a \implies a=8\,\text{m}\,\text{s}^{-2}$$

### Example 6 — Horizontal motion: driving force and resistance together

*A train of mass $4\times10^5\,\text{kg}$ travels along a straight horizontal track. Its engine provides a driving force of $150\,000\,\text{N}$, while resistance to motion totals $30\,000\,\text{N}$. Find its acceleration.*

$$a=\frac{150\,000-30\,000}{4\times10^5}=\frac{120\,000}{400\,000}=0.3\,\text{m}\,\text{s}^{-2}$$

### Example 7 — Horizontal motion: several forces along one line

*A particle of mass $3\,\text{kg}$ on a smooth horizontal line is acted on by a $20\,\text{N}$ force in the positive direction, an $8\,\text{N}$ force in the negative direction, and a resistance of $2\,\text{N}$ (opposing the resulting motion, which is in the positive direction). Find its acceleration.*

$$a=\frac{20-8-2}3=\frac{10}3\approx3.33\,\text{m}\,\text{s}^{-2}$$

---

## Tips & tricks (exam speed)

- **Choose one positive direction and use it for every force** in the equation. This is the most important habit in this chapter.
- **Weight and the normal reaction on the same object are never a third-law pair**, even when they are equal. Third-law pairs always act on two different bodies (Example 1).
- **A resistance given as a number is simply subtracted.** You only need $F=\mu R$ in friction questions ([Chapter 4](04-Friction.md)).
- **"Slowing down while moving up" means the acceleration points down.** The velocity still points up.
- **Weight is a force in newtons; mass is in kilograms.** Never swap one for the other in an equation.
- **Use $g=10\,\text{m}\,\text{s}^{-2}$** unless the question says otherwise.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Calling weight and normal reaction a third-law pair.** They act on the same body.
- **Getting the lift equation wrong.** Accelerating up: $T=m(g+a)$. Slowing down while moving up: $T=m(g-a)$.
- **Giving the resistance the wrong sign.** Resistance always acts against the actual direction of motion.
- **Mixing mass (kg) and weight (N)** in one equation.
- **Losing a sign** when three or more forces act along the same line (Example 7).
- **Leaving out units**, such as $\text{m}\,\text{s}^{-2}$ for acceleration or N for force.

---

## Checklist of learning and understanding

*The coursebook's own end-of-chapter checklist, copied word for word:*

- A force is something that influences the motion of an object. Its size is measured in newtons (N).
- Force is related to acceleration by the equation: net force $=$ mass $\times$ acceleration.
- Objects acted on only by the force of gravity have an acceleration of $g\,\text{m}\,\text{s}^{-2}$.
- The weight of an object is the force on it due to gravity and has magnitude $W=mg$.
- The reaction force or normal contact force is the force on an object due to being in contact with another object or surface. It acts perpendicular to the surface and is usually denoted by $R$ (or sometimes $N$).

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Force in newtons | Draw a force diagram with every force labelled, including resistances | Step 1 |
| Net force $=ma$ | Choose the direction of motion as positive; (forces with) $-$ (forces against) $=ma$ | Step 3, Examples |
| Free fall: $a=g$ | Vertical SUVAT with $a=\pm10$; with air resistance, find $a$ from $F=ma$ first — it is then *not* $g$ | Step 4 |
| $W=mg$ | Always convert mass to weight before resolving (tonnes → kg first) | Step 2 |
| Normal reaction $R$ | Perpendicular to the contact surface; in a lift or crane problem $R-mg=ma$ | Step 4, Sample Q2, Q13 |
| *(Implied)* Force → SUVAT bridge | Every chapter 2 question is "$F=ma$ gives $a$" then "SUVAT gives $s,v,t$" (or the reverse) | Workflow diagram below |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A book rests on a table, which rests on the floor. State the Newton's third law pair to the force exerted by the table on the floor.
*Why it matters:* tests real understanding of the third law, not just the formula. *Watch out for:* naming a force that acts on the book instead of the floor/table pair.

**Q2 — Foundation.** Find the weight of a particle of mass $14\,\text{kg}$.
*Why it matters:* direct rehearsal of $W=mg$. *Watch out for:* reporting the answer in kilograms instead of newtons.

**Q3 — Intermediate.** A particle of mass $8\,\text{kg}$ is acted on by a resultant horizontal force of $20\,\text{N}$. Find its acceleration.
*Why it matters:* the baseline application of $F=ma$. *Watch out for:* dividing the wrong way round.

**Q4 — Intermediate.** A lift of mass $900\,\text{kg}$ accelerates upward at $1.2\,\text{m}\,\text{s}^{-2}$. Find the tension in the cable.
*Why it matters:* direct rehearsal of vertical motion, mirroring Example 4(a). *Watch out for:* subtracting instead of adding $ma$ for an upward acceleration.

**Q5 — Intermediate.** A particle of mass $4\,\text{kg}$ falls vertically from rest against a constant resistance of $8\,\text{N}$. Find its acceleration.
*Why it matters:* rehearsal of a resultant vertical force with two opposing terms, mirroring Example 5. *Watch out for:* forgetting to subtract the resistance before dividing by mass.

**Q6 — Challenge.** A car of mass $1100\,\text{kg}$ travels along a straight horizontal road. Its engine provides a driving force of $2800\,\text{N}$, while resistance to motion totals $600\,\text{N}$. Find its acceleration.
*Why it matters:* rehearsal of Example 6's method with different numbers. *Watch out for:* using the driving force alone, forgetting to subtract resistance.

**Q7 — Challenge (synthesis).** A particle of mass $2\,\text{kg}$ on a smooth horizontal line is acted on by a $15\,\text{N}$ force in the positive direction, a $6\,\text{N}$ force also in the positive direction, and a resistance of $3\,\text{N}$ opposing the resulting motion. Find its acceleration.
*Why it matters:* the hardest question type in this chapter — three forces along one line, two acting the same way. *Watch out for:* subtracting the second $6\,\text{N}$ force by mistake, since it's easy to assume opposing forces always act in different directions.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** The force of the **floor on the table**. It is equal in size and opposite in direction. A third-law pair always acts on the two objects that touch each other. Here those are the table and the floor, not the book.

**A2.** $W=14\times10=140\,\text{N}$.

**A3.** $a=\dfrac{20}8=2.5\,\text{m}\,\text{s}^{-2}$.

**A4.** $T=m(g+a)=900(10+1.2)=900(11.2)=10\,080\,\text{N}$.

**A5.** $a=\dfrac{mg-\text{resistance}}m=\dfrac{4(10)-8}4=\dfrac{32}4=8\,\text{m}\,\text{s}^{-2}$.

**A6.** $a=\dfrac{2800-600}{1100}=\dfrac{2200}{1100}=2\,\text{m}\,\text{s}^{-2}$.

**A7.** $a=\dfrac{15+6-3}2=\dfrac{18}2=9\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (17 questions in total).

### Type A — Forces known → find the motion

**Seen in:** Q1, Q4, Q5, Q7, Q11

**Spot it:** All forces are given; the question asks for a speed, distance or time.

**Workflow**

1. Draw the forces. Take the direction of motion as positive
2. Find the resultant force $F_{\text{net}}$
3. Find the acceleration: $a=F_{\text{net}}/m$
4. Use SUVAT for the speed, distance or time
5. If the forces change, start a new stage. Its starting speed is the last stage's final speed

**Trap:** Taking $a=g$ for a fall when there is air resistance. Find $a$ from the forces first.

### Type B — Motion known → find a force

**Seen in:** Q2, Q3, Q6, Q8, Q9, Q17

**Spot it:** The motion (speeds, distances, times or the acceleration) is given, and one force is unknown: a resistance, a reaction or a tension.

**Workflow**

1. Use SUVAT with the motion data to find $a$ (skip if $a$ is given)
2. Draw the forces on the body in question
3. Write $F_{\text{net}}=ma$, including the unknown force
4. Solve. Check the sign: is it a push or a drag?

**Trap:** Forgetting the weight in a vertical problem: $R-mg=ma$, not $R=ma$.

### Type C — Two phases with changing forces

**Seen in:** Q10, Q12, Q13, Q14

**Spot it:** Something changes mid-motion (brakes on, rope released, pallet stops, bounce) and a total is given.

**Workflow**

1. Find the acceleration of each stage from its own forces
2. Call the speed at the switch-over $V$
3. Write $V^2$ using each stage
4. Use the total distance or time to link the stages, then solve
5. Answer for the stage the question asks about

**Trap:** Assuming the second phase starts from rest.

### Type D — Vertical motion under gravity

**Seen in:** Q15, Q16

**Spot it:** Particles projected up or dropped, with only weight acting.

**Workflow**

1. Take up as positive, so $a=-10$
2. At the highest point, $v=0$
3. Same height: set $s=ut-5t^2$ equal for both particles
4. A particle launched $t_0$ seconds later has been moving for $(t-t_0)$ seconds
5. Find the velocities from $v=u-10t$

**Trap:** Using $a=+10$ when up is positive. Gravity then needs $a=-10$.

---

## Sample questions (coursebook end-of-chapter set)

These are the coursebook's end-of-chapter questions, in the original order (17 questions). Each has a **Workflow** (the steps to follow) and a hidden **Worked solution**. Try the question yourself before you open the solution. Take $g=10\,\text{m}\,\text{s}^{-2}$.

*Exam codes:* a code such as 9709/41/M/J/15 means syllabus 9709, paper 41, the May/June exams, 2015. O/N means October/November, and F/M means February/March.

```mermaid
flowchart TD
    A[Force diagram: weight, driving force, resistance, reaction] --> B[Choose + direction = direction of motion]
    B --> C{Which is known?}
    C -- forces --> D[F_net = ma gives a]
    D --> E[SUVAT gives s, v or t]
    C -- motion data --> F[SUVAT gives a]
    F --> G[F_net = ma gives the unknown force]
    E --> H{Forces change part-way?}
    G --> H
    H -- yes --> I[New phase: new F_net, new a; carry v across the boundary]
    H -- no --> J[Answer with units]
    I --> J
```

### Sample Q1 — Cyclist

A cyclist travelling on a horizontal road produces a constant horizontal force of $40\,\text{N}$. The total mass of the cyclist and the bicycle is $80\,\text{kg}$. Considering other forces to be negligible, find the distance covered as the cyclist increases her speed from $10\,\text{m}\,\text{s}^{-1}$ to $12\,\text{m}\,\text{s}^{-1}$.

**Workflow**
1. $F=ma$ → $a$.
2. $u,v,a$ known, want $s$ → $v^2=u^2+2as$.

<details>
<summary>Worked solution</summary>

$a=\dfrac{40}{80}=0.5\,\text{m}\,\text{s}^{-2}$; $144=100+2(0.5)s \Rightarrow s=44\,\text{m}$.

</details>

### Sample Q2 — Crane lifting a bag of sand

A bag of sand of mass $20\,\text{kg}$ is lifted on a pallet by a crane. The bag is lifted from rest to a height of $5\,\text{m}$ in $8\,\text{s}$ at constant acceleration. Find the normal contact force on the bag of sand.

**Workflow**
1. SUVAT ($u=0$, $s=5$, $t=8$) → $a$.
2. Forces on the **bag only**: $R$ up, $20g$ down; $R-mg=ma$.

<details>
<summary>Worked solution</summary>

$5=\tfrac12a(64) \Rightarrow a=0.15625\,\text{m}\,\text{s}^{-2}$. $R-200=20(0.15625) \Rightarrow R=203.125\approx203\,\text{N}$.

</details>

### Sample Q3 — Rower

A rower starts from rest and accelerates to $4\,\text{m}\,\text{s}^{-1}$ in $20\,\text{s}$. The combined mass of the rower and the boat is $100\,\text{kg}$. The rower provides a constant horizontal driving force of $60\,\text{N}$ but is held back by a constant resistance from the water. Find the size of the resistance force.

**Workflow**
1. $v=u+at$ → $a$.
2. $60-R=100a$.

<details>
<summary>Worked solution</summary>

$a=\dfrac4{20}=0.2$; $60-R=20 \Rightarrow R=40\,\text{N}$.

</details>

### Sample Q4 — Stone dropped from a cliff

A stone of mass $0.3\,\text{kg}$ is dropped from the top of a cliff to the sea $40\,\text{m}$ below. There is constant air resistance of $0.4\,\text{N}$ as it falls.

**a.** Find the speed with which the stone hits the water.

**b.** The sound of the stone hitting the sea travels at $340\,\text{m}\,\text{s}^{-1}$. Find the time between releasing the stone and hearing the sound at the top of the cliff.

**Workflow**
1. Downward positive: $mg-0.4=ma$ → $a$ (less than $g$).
2. $v^2=2as$ for the speed; $v=at$ for the fall time.
3. Add the sound time $40/340$.

<details>
<summary>Worked solution</summary>

**a.** $3-0.4=0.3a \Rightarrow a=\tfrac{26}3\approx8.67\,\text{m}\,\text{s}^{-2}$; $v^2=2\left(\tfrac{26}3\right)(40)=\tfrac{2080}3 \Rightarrow v\approx26.3\,\text{m}\,\text{s}^{-1}$.

**b.** Fall time $=\dfrac{26.33}{8.667}\approx3.04\,\text{s}$; sound $=\dfrac{40}{340}\approx0.118\,\text{s}$. Total $\approx3.16\,\text{s}$.

</details>

### Sample Q5 — Train and tunnel

A train of mass $9000\,\text{kg}$ is on a horizontal track. Its engine provides a constant driving force of $4000\,\text{N}$. There is constant air resistance of $400\,\text{N}$.

**a.** Find the time taken to reach a speed of $48\,\text{m}\,\text{s}^{-1}$ from rest.

**b.** When travelling at $48\,\text{m}\,\text{s}^{-1}$ the train enters a horizontal tunnel $400\,\text{m}$ long. In the tunnel air resistance increases to $1000\,\text{N}$. Find the speed at which the train leaves the tunnel.

**Workflow**
1. Phase 1: $4000-400=9000a$ → $a$; $v=u+at$.
2. Phase 2 (tunnel): new net force → new $a$; $v^2=u^2+2as$ with $u=48$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{3600}{9000}=0.4$; $t=\dfrac{48}{0.4}=120\,\text{s}$.

**b.** $a=\dfrac{3000}{9000}=\tfrac13$; $v^2=48^2+2\left(\tfrac13\right)(400)=2570.7 \Rightarrow v\approx50.7\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q6 — Submarine *(Modelling)*

A submarine has mass $20\,000$ tonnes. With the engines on full power it can travel at $11\,\text{m}\,\text{s}^{-1}$ on the surface and $14\,\text{m}\,\text{s}^{-1}$ underwater.

**a.** When at maximum speed on the surface, the engines are turned off and it takes $4\,\text{km}$ to come to a stop. Find the resistance from the water on the submarine.

**b.** Assuming the same resistance from the water, find the distance it would take to stop from maximum speed underwater when the engines are turned off.

**c.** Why is it not a reasonable assumption that the resistance underwater is the same as the resistance when the submarine is at the surface?

**Workflow**
1. Convert: $20\,000$ t $=2\times10^7\,\text{kg}$; $4\,\text{km}=4000\,\text{m}$.
2. $v^2=u^2+2as$ → deceleration; $R=ma$.
3. Same deceleration from $14\,\text{m}\,\text{s}^{-1}$.
4. (c) Think about what "maximum speed" means for forces.

<details>
<summary>Worked solution</summary>

**a.** $0=121-2a(4000) \Rightarrow a=0.015125$; $R=2\times10^7\times0.015125=302\,500\,\text{N}\approx303\,\text{kN}$.

**b.** $s=\dfrac{196}{2(0.015125)}\approx6480\,\text{m}\approx6.48\,\text{km}$.

**c.** At top speed, the driving force equals the resistance. The same engines give a *higher* top speed underwater. So the resistance (at the same speed) must be smaller underwater, because there are no surface waves. Also, resistance changes with speed, so it is not constant anyway.

</details>

### Sample Q7 — Diver

A diver of mass $60\,\text{kg}$ dives from a height of $10\,\text{m}$ into a swimming pool. Through the air there is resistance of $50\,\text{N}$.

**a.** Find the speed at which the diver enters the water.

*(Any further part of this question is missing from the copy of the book used here.)*

**Workflow**
1. Downward positive: $600-50=60a$.
2. $v^2=2as$ from rest.

<details>
<summary>Worked solution</summary>

$a=\dfrac{550}{60}=\tfrac{55}6\approx9.17$; $v^2=2\left(\tfrac{55}6\right)(10)=183.3 \Rightarrow v\approx13.5\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q8 — Car approaching a junction *(Problem solving)*

A car of mass $400\,\text{kg}$ is approaching a junction and needs to stop in $40\,\text{m}$. It is travelling at $15\,\text{m}\,\text{s}^{-1}$ and there is air resistance of $1200\,\text{N}$. Determine whether the car needs to brake or accelerate and find the size of the relevant force.

**Workflow**
1. Required deceleration from $v^2=u^2+2as$.
2. Required retarding force $=m\times$ that deceleration.
3. Compare with the $1200\,\text{N}$ already acting: too much → need a driving force; too little → need braking.

<details>
<summary>Worked solution</summary>

$0=225-2a(40) \Rightarrow a=2.8125$; needed retarding force $=400(2.8125)=1125\,\text{N}$.
Air resistance alone ($1200\,\text{N}$) would stop it too soon, so the car must **accelerate** (drive) with a force $1200-1125=75\,\text{N}$.

</details>

### Sample Q9 — Ball thrown up with air resistance

A ball of mass $0.1\,\text{kg}$ is projected vertically upwards from ground level with speed $9\,\text{m}\,\text{s}^{-1}$. It reaches a height of $3\,\text{m}$. There is air resistance against the motion.

**a.** Find the size of the air resistance.

**b.** Find the speed with which the ball hits the ground.

**Workflow**
1. Upward phase: SUVAT → deceleration; weight **and** resistance both act downwards: $mg+R=ma$.
2. Downward phase: resistance now acts **upwards**: $mg-R=ma$ → new $a$; $v^2=2as$.

<details>
<summary>Worked solution</summary>

**a.** $0=81-2a(3) \Rightarrow a=13.5$; $1+R=0.1(13.5)=1.35 \Rightarrow R=0.35\,\text{N}$.

**b.** $1-0.35=0.1a \Rightarrow a=6.5$; $v^2=2(6.5)(3)=39 \Rightarrow v\approx6.24\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q10 — When to brake

A car of mass $350\,\text{kg}$ is travelling at $30\,\text{m}\,\text{s}^{-1}$ when it starts to slow down, $100\,\text{m}$ from a junction. At first, it slows just using the air resistance of $200\,\text{N}$. Then, at a distance of $s\,\text{m}$ from the junction, it slows using brakes, providing a force of $2000\,\text{N}$ as well as the air resistance. Find the distance from the junction at which the brakes must be applied if the car is to stop at the junction.

**Workflow**
1. Two decelerations: $\tfrac{200}{350}$ and $\tfrac{2200}{350}$.
2. Speed at the switch-over point, $V$, links the phases: phase 1 over $100-s$, phase 2 over $s$.
3. Write $V^2$ both ways and equate.

<details>
<summary>Worked solution</summary>

$V^2=900-2\cdot\tfrac47(100-s)$ and $0=V^2-2\cdot\tfrac{44}7s$.
So $900-\tfrac87(100-s)=\tfrac{88}7s \Rightarrow 6300-800+8s=88s \Rightarrow s=68.75\,\text{m}$.

</details>

### Sample Q11 — Firework *(Problem solving)*

A firework of mass $0.3\,\text{kg}$ has a charge that provides an upward force of $7\,\text{N}$ for $3\,\text{s}$.

**a.** Assuming no air resistance, find the maximum height reached by the firework.

**b.** The explosive for the firework has a fuse that burns at a rate of $12\,\text{mm}$ per second. Find how long the fuse … *(the rest of this part is missing from the copy of the book used here; it most likely asks "…needs to be for the firework to explode at its maximum height")*.

**Workflow**
1. Powered phase: $7-3=0.3a$; speed and height after $3\,\text{s}$.
2. Free phase: only gravity; extra height $v^2/2g$, extra time $v/g$.
3. (b) Fuse length $=$ burn rate $\times$ time to maximum height.

<details>
<summary>Worked solution</summary>

**a.** $a=\tfrac{40}3$; after $3\,\text{s}$: $v=40\,\text{m}\,\text{s}^{-1}$, $h=\tfrac12\cdot\tfrac{40}3\cdot9=60\,\text{m}$. Then $\dfrac{40^2}{20}=80\,\text{m}$ more. Maximum height $=140\,\text{m}$.

**b.** Time to top $=3+\tfrac{40}{10}=7\,\text{s}$ → fuse $=7\times12=84\,\text{mm}$.

</details>

### Sample Q12 — Boy dragging a cart

A boy drags a cart of mass $5\,\text{kg}$ with force $10\,\text{N}$ along a horizontal road. There is air resistance of $2\,\text{N}$. At some point the boy lets go of the cart and the cart slows down due to air resistance until coming to rest. In total, the cart has travelled $36\,\text{m}$. Find the length of time the boy was dragging the cart.

**Workflow**
1. Accelerations: dragging $\tfrac{8}{5}$; coasting $-\tfrac25$.
2. Peak speed $V$ is shared: $V^2=2(1.6)s_1=2(0.4)s_2$ → ratio of distances.
3. $s_1+s_2=36$ → $s_1$, $V$, then $t=V/1.6$.

<details>
<summary>Worked solution</summary>

$3.2s_1=0.8s_2 \Rightarrow s_2=4s_1$; $5s_1=36 \Rightarrow s_1=7.2$; $V^2=23.04 \Rightarrow V=4.8$; $t=\dfrac{4.8}{1.6}=3\,\text{s}$.

</details>

### Sample Q13 — Stone on a lifted pallet

A light pallet is at rest on the ground with a stone of mass $30\,\text{kg}$ on top of it but not attached. A crane lifts the pallet by providing a force of $310\,\text{N}$ upwards to a height of $8\,\text{m}$, at which point the pallet instantly stops and the stone loses contact with it. Find the maximum height reached by the stone.

**Workflow**
1. Light pallet → the whole $310\,\text{N}$ acts on the stone: $310-300=30a$.
2. Speed at $8\,\text{m}$.
3. Stone then moves freely under gravity: extra height $v^2/2g$.

<details>
<summary>Worked solution</summary>

$a=\tfrac13$; $v^2=2\cdot\tfrac13\cdot8=\tfrac{16}3$; extra height $=\dfrac{16/3}{20}=\tfrac4{15}\approx0.267\,\text{m}$. Maximum height $\approx8.27\,\text{m}$.

</details>

### Sample Q14 — Air-hockey puck *(Proof)*

An air hockey table is $2\,\text{m}$ long. A puck of mass $50\,\text{g}$ is on the table at the middle point. A player hits the puck with initial speed $4\,\text{m}\,\text{s}^{-1}$ directly towards one side. Once it is moving there is air resistance of $R\,\text{N}$. Every time the puck hits a side, the speed is reduced by $20\%$.

**a.** Show that if $R<\dfrac{32}{205}$, the puck returns past the middle point of the table.

**b.** Given that the puck does not return to the middle point a second time, find a lower bound for $R$.

**Workflow**
1. Deceleration $=R/0.05=20R$, so over distance $d$: $v^2$ drops by $40Rd$.
2. Track $v^2$ leg by leg: $1\,\text{m}$ to the side, $\times0.64$ at the bounce, $1\,\text{m}$ back to the middle.
3. (b) Continue: $1\,\text{m}$ more to the far side, bounce, $1\,\text{m}$ back; "does not return" means $v^2\le0$ by then.

<details>
<summary>Worked solution</summary>

**a.** At the side: $v^2=16-40R$. After bounce: $0.64(16-40R)$. Back at the middle: $0.64(16-40R)-40R>0 \iff 10.24>65.6R \iff R<\dfrac{32}{205}$. ✓

**b.** At the far side (2 m after the first bounce): $0.64(16-40R)-80R$. After the second bounce and 1 m more: $0.64[0.64(16-40R)-80R]-40R\le0$
$\Rightarrow 6.5536\le107.584R \Rightarrow R\ge\dfrac{512}{8405}\approx0.0609\,\text{N}$.

</details>

### Sample Q15 — Midpoint of the rise

A particle $P$ is projected vertically upwards, from a point $O$, with a velocity of $8\,\text{m}\,\text{s}^{-1}$. The point $A$ is the highest point reached by $P$. Find

**a.** the speed of $P$ when it is at the mid-point of $OA$, **[4]**

**b.** the time taken for $P$ to reach the mid-point of $OA$ while moving upwards. **[2]**

**Workflow**
1. $OA$ from $v^2=u^2-2gs$ with $v=0$.
2. Speed at $\tfrac12OA$ from the same equation.
3. $v=u-gt$ for the time.

<details>
<summary>Worked solution</summary>

**a.** $OA=\dfrac{64}{20}=3.2\,\text{m}$; at $1.6\,\text{m}$: $v^2=64-20(1.6)=32 \Rightarrow v=4\sqrt2\approx5.66\,\text{m}\,\text{s}^{-1}$.

**b.** $t=\dfrac{8-4\sqrt2}{10}\approx0.234\,\text{s}$.

</details>

### Sample Q16 — Two particles projected upwards (9709/42/O/N/10 Q5)

Particles $P$ and $Q$ are projected vertically upwards, from different points on horizontal ground, with velocities of $20\,\text{m}\,\text{s}^{-1}$ and $25\,\text{m}\,\text{s}^{-1}$ respectively. $Q$ is projected $0.4\,\text{s}$ later than $P$. Find

**a.** the time for which $P$'s height above the ground is greater than $15\,\text{m}$, **[3]**

**b.** the velocities of $P$ and $Q$ at the instant when the particles are at the same height. **[5]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q5 November 2010*

**Workflow**
1. (a) $20t-5t^2>15$ → quadratic inequality; interval length.
2. (b) Use $P$'s clock $t$; $Q$ has been moving for $t-0.4$.
3. Equate heights → $t$; then $v=u-gt$ for each.

<details>
<summary>Worked solution</summary>

**a.** $t^2-4t+3<0 \Rightarrow 1<t<3$: $2\,\text{s}$.

**b.** $20t-5t^2=25(t-0.4)-5(t-0.4)^2 \Rightarrow 20t=29t-10.8 \Rightarrow t=1.2$.
$v_P=20-12=8\,\text{m}\,\text{s}^{-1}$ (upwards); $v_Q=25-10(0.8)=17\,\text{m}\,\text{s}^{-1}$ (upwards).

</details>

### Sample Q17 — Particle falling into a liquid (9709/41/O/N/14 Q6)

A particle of mass $3\,\text{kg}$ falls from rest at a point $5\,\text{m}$ above the surface of a liquid which is in a container. There is no instantaneous change in speed of the particle as it enters the liquid. The depth of the liquid in the container is $4\,\text{m}$. The downward acceleration of the particle while it is moving in the liquid is $5.5\,\text{m}\,\text{s}^{-2}$.

**a.** Find the resistance to motion of the particle while it is moving in the liquid. **[2]**

**b.** Sketch the velocity–time graph for the motion of the particle, from the time it starts to move until the time it reaches the bottom of the container. Show on your sketch the velocity and the time when the particle enters the liquid, and when the particle reaches the bottom of the container. **[7]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q6 November 2014*

**Workflow**
1. (a) In the liquid: $mg-R=m(5.5)$.
2. (b) Air phase: free fall $5\,\text{m}$ → $v$ and $t$.
3. Liquid phase: $a=5.5$ over $4\,\text{m}$ → $v$ and extra $t$.
4. Sketch two straight segments, the second less steep.

<details>
<summary>Worked solution</summary>

**a.** $30-R=16.5 \Rightarrow R=13.5\,\text{N}$.

**b.** Air: $v^2=100 \Rightarrow v=10$ at $t=1\,\text{s}$. Liquid: $v^2=100+2(5.5)(4)=144 \Rightarrow v=12$; extra time $=\tfrac{2}{5.5}=\tfrac4{11}$, so $t\approx1.36\,\text{s}$.
Sketch: straight line from $(0,0)$ to $(1,10)$, then a shallower straight line to $(1.36,12)$.

</details>

---

## Spaced recall

Revisit this chapter after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q1, Q4, Q7**.

They cover:

- spotting a Newton's third-law pair
- the sign convention in vertical motion
- several forces acting in the same direction

These question types are where sign and concept errors are most common, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Newton's laws and connected particles (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/newton-s-laws-and-connected-particles) — diagram-led summary of the same sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* above come from the coursebook's chapter-end pages. The checklist is copied word for word. The questions are in their original order, with Cambridge past-paper codes where the coursebook gives them. The workflows and worked solutions are written for this repo. Every numerical answer was worked out again, using $g=10\,\text{m}\,\text{s}^{-2}$. The examples and practice set earlier in the file are new questions written in the same style.

---

**This is chapter 2 of 9 in Mechanics (Paper 4).** Next up: **Chapter 3 — Forces in two dimensions**.
