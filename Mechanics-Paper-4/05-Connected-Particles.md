# Chapter 5 — Connected particles

**Paper:** Mechanics (9709/4) · **Coursebook chapter 5** (of 9) · **Cambridge 9709 syllabus reference:** the connected-particles part of 4.4 Newton's laws of motion — particles joined by a light inextensible string over a smooth pulley, or a car towing a trailer by a light rope or rigid tow-bar.

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.4) | Covered in |
|---|---|
| Motion of connected particles: a string over a smooth pulley, or a car towing a trailer via rope/rigid tow-bar | Steps 1–4 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Light string over a smooth pulley | Both particles have the same size of acceleration $a$. The tension $T$ is the same all along the string. |
| Two hanging masses (the heavier one, $m_1$, goes down) | $m_1g-T=m_1a$ and $T-m_2g=m_2a$. Add them to remove $T$. |
| One particle on a table, one hanging | Hanging: $mg-T=ma$. On the table: $T-\text{friction}=ma$ (no friction if smooth). |
| Towing with a **rope** | The rope can only pull, so the force is a tension, $T\geq0$. |
| Towing with a rigid **tow-bar** | The bar can pull (tension) or push (**thrust**). The sign of your answer tells you which. |
| Pulley at the top of a slope | Resolve the particle on the slope along the slope, as in [Chapter 3](03-Forces-in-Two-Dimensions.md) and [Chapter 4](04-Friction.md). Then combine with the hanging particle's equation. |

---

## Why this matters

This chapter brings the earlier chapters together. You use $F=ma$ from [Chapter 2](02-Force-and-Motion-in-One-Dimension.md), resolving from [Chapter 3](03-Forces-in-Two-Dimensions.md) and friction from [Chapter 4](04-Friction.md), but now for **two objects joined by a string or bar**.

**Links to other chapters:**
- **Chapters 2–4:** each particle's equation is one you already know. The new idea is writing **two** equations and solving them together.
- **Chapter 7:** the pull in a string is a Newton's third-law pair that lasts a long time. In a collision the forces last only an instant.

---

## Concept breakdown — smallest step first

### Step 1 — The two governing principles

Most questions use a **light, inextensible string** over a **smooth pulley**:
- **light** means the string has no mass;
- **inextensible** means it cannot stretch;
- **smooth** means the pulley has no friction.

These give two rules:
1. The string cannot stretch, so both particles move with the **same size of acceleration**, $a$.
2. The string is light and the pulley smooth, so the **tension is the same** all along the string.

**Method:**
1. Decide which way the system moves (see below).
2. For each particle, take its own direction of motion as positive.
3. Write $F=ma$ for each particle, using the same $a$ and $T$.
4. Solve the two equations together. Adding them usually removes $T$.

**Which way does it move?** Compare what pulls each way: for example the two weights, or a weight against the pull down a slope. Do this **before** writing equations, so you give friction the right direction.

### Step 2 — Two hanging masses (an Atwood machine)

Two particles hang, one on each side of a pulley. The **heavier** one goes down and the lighter one goes up, with the same size of acceleration (Example 1).

<figure class="graph" id="fig-m5-atwood">
<svg viewBox="0 0 460 500" width="100%" role="img" aria-label="Two particles of mass 3 kg and 5 kg hanging on either side of a smooth pulley, with free-body arrows to a scale of 10 N per unit: tension 37.5 N upwards on each, and weights 30 N and 50 N downwards.">
<g class="panel" data-frame="-6 6 -7 7 50 40 360 420">
<path class="curve" data-fn="circ:0,5,4" d="M290 100L290 98.4L289.9 96.9L289.8 95.3L289.7 93.7L289.5 92.2L289.3 90.6L289 89.1L288.7 87.5L288.3 86L288 84.5L287.5 83L287.1 81.5L286.6 80L286 78.5L285.4 77L284.8 75.6L284.2 74.2L283.5 72.8L282.7 71.4L282 70L281.2 68.7L280.3 67.3L279.4 66L278.5 64.7L277.6 63.5L276.6 62.2L275.6 61L274.6 59.9L273.5 58.7L272.4 57.6L271.3 56.5L270.1 55.4L269 54.4L267.8 53.4L266.5 52.4L265.3 51.5L264 50.6L262.7 49.7L261.3 48.8L260 48L258.6 47.3L257.2 46.5L255.8 45.8L254.4 45.2L253 44.6L251.5 44L250 43.4L248.5 42.9L247 42.5L245.5 42L244 41.7L242.5 41.3L240.9 41L239.4 40.7L237.8 40.5L236.3 40.3L234.7 40.2L233.1 40.1L231.6 40L230 40L228.4 40L226.9 40.1L225.3 40.2L223.7 40.3L222.2 40.5L220.6 40.7L219.1 41L217.5 41.3L216 41.7L214.5 42L213 42.5L211.5 42.9L210 43.4L208.5 44L207 44.6L205.6 45.2L204.2 45.8L202.8 46.5L201.4 47.3L200 48L198.7 48.8L197.3 49.7L196 50.6L194.7 51.5L193.5 52.4L192.2 53.4L191 54.4L189.9 55.4L188.7 56.5L187.6 57.6L186.5 58.7L185.4 59.9L184.4 61L183.4 62.2L182.4 63.5L181.5 64.7L180.6 66L179.7 67.3L178.8 68.7L178 70L177.3 71.4L176.5 72.8L175.8 74.2L175.2 75.6L174.6 77L174 78.5L173.4 80L172.9 81.5L172.5 83L172 84.5L171.7 86L171.3 87.5L171 89.1L170.7 90.6L170.5 92.2L170.3 93.7L170.2 95.3L170.1 96.9L170 98.4L170 100"/>
<path class="dim" d="M170 100L170 202"/>
<path class="dim" d="M290 100L290 202"/>
<path class="dim" d="M152 238L188 238"/>
<path class="dim" d="M188 238L188 202"/>
<path class="dim" d="M188 202L152 202"/>
<path class="dim" d="M152 202L152 238"/>
<path class="dim" d="M272 238L308 238"/>
<path class="dim" d="M308 238L308 202"/>
<path class="dim" d="M308 202L272 202"/>
<path class="dim" d="M272 202L272 238"/>
<path class="guide-arrow" d="M170 202L170 89.5"/>
<path class="guide-arrow-head" d="M170 89.5L173.5 97.8L166.5 97.8Z"/>
<path class="guide-arrow" d="M170 238L170 328"/>
<path class="guide-arrow-head" d="M170 328L166.5 319.7L173.5 319.7Z"/>
<path class="guide-arrow" d="M290 202L290 89.5"/>
<path class="guide-arrow-head" d="M290 89.5L293.5 97.8L286.5 97.8Z"/>
<path class="guide-arrow" d="M290 238L290 388"/>
<path class="guide-arrow-head" d="M290 388L286.5 379.7L293.5 379.7Z"/>
<text class="label label-sm" x="160" y="93.5" text-anchor="end">T = 37.5</text>
<text class="label label-sm" x="300" y="93.5" text-anchor="start">T = 37.5</text>
<text class="label label-sm" x="162" y="332" text-anchor="end">30 N</text>
<text class="label label-sm" x="298" y="392" text-anchor="start">50 N</text>
<text class="label label-sm" x="170" y="224" text-anchor="middle">3 kg</text>
<text class="label label-sm" x="290" y="224" text-anchor="middle">5 kg</text>
<text class="label label-sm" x="302" y="58" text-anchor="start">smooth pulley</text>
</g>
</svg>
<figcaption><strong>Same T, same a, opposite directions.</strong> Heavy side down: 50 − T = 5a. Light side up: T − 30 = 3a. Adding: 20 = 8a, so a = 2.5 m s⁻². Then T = 30 + 3 × 2.5 = 37.5 N. The tension is between the two weights, never larger than the heavier one.</figcaption>
</figure>

### Step 3 — One particle on a surface, one hanging

One particle sits on a table, joined over a pulley at the edge to a particle hanging down. The hanging weight pulls the system. On the table, the tension pulls the particle along, and friction (if the table is rough) acts against the motion (Examples 2–3).

The same method works when the first particle is on a **slope** instead of a table. Resolve along the slope as in Chapters 3–4 (Examples 7–8).

<figure class="graph graph--wide" id="fig-m5-table-hanging">
<svg viewBox="0 0 540 410" width="100%" role="img" aria-label="Separate free-body diagrams for a 4 kg particle on a smooth table and a 6 kg particle hanging from it by a string over a pulley. The table particle has the 24 N tension horizontally and its weight and reaction (40 N each) cancel; the hanging particle has tension 24 N up and weight 60 N down.">
<g class="panel" data-frame="-3 4 -5 5 40 56 196 280">
<text class="panel-title" x="138" y="44" text-anchor="middle">on the table</text>
<path class="dim" d="M107.2 210L140.8 210"/>
<path class="dim" d="M140.8 210L140.8 182"/>
<path class="dim" d="M140.8 182L107.2 182"/>
<path class="dim" d="M107.2 182L107.2 210"/>
<path class="guide-arrow" d="M140.8 196L208 196"/>
<path class="guide-arrow-head" d="M208 196L199.7 199.5L199.7 192.5Z"/>
<path class="guide-arrow" d="M124 182L124 70"/>
<path class="guide-arrow-head" d="M124 70L127.5 78.3L120.5 78.3Z"/>
<path class="guide-arrow" d="M124 210L124 322"/>
<path class="guide-arrow-head" d="M124 322L120.5 313.7L127.5 313.7Z"/>
<text class="label label-sm" x="208" y="188" text-anchor="end">T = 24</text>
<text class="label label-sm" x="132" y="74" text-anchor="start">R = 40</text>
<text class="label label-sm" x="132" y="326" text-anchor="start">W = 40</text>
<text class="label label-sm label-work" x="138" y="358" text-anchor="middle">A: T = 4a</text>
</g>
<g class="panel" data-frame="-3 3 -7 4 330 56 168 308">
<text class="panel-title" x="414" y="44" text-anchor="middle">hanging</text>
<path class="dim" d="M397.2 182L430.8 182"/>
<path class="dim" d="M430.8 182L430.8 154"/>
<path class="dim" d="M430.8 154L397.2 154"/>
<path class="dim" d="M397.2 154L397.2 182"/>
<path class="guide-arrow" d="M414 154L414 86.8"/>
<path class="guide-arrow-head" d="M414 86.8L417.5 95.1L410.5 95.1Z"/>
<path class="guide-arrow" d="M414 182L414 350"/>
<path class="guide-arrow-head" d="M414 350L410.5 341.7L417.5 341.7Z"/>
<text class="label label-sm" x="422" y="90.8" text-anchor="start">T = 24</text>
<text class="label label-sm" x="422" y="354" text-anchor="start">W = 60</text>
<text class="label label-sm label-work" x="414" y="386" text-anchor="middle">B: 60 − T = 6a</text>
</g>
</svg>
<figcaption><strong>One equation per particle, along its own line of motion.</strong> A: T = 4a. B: 60 − T = 6a. Adding eliminates T: 60 = 10a, so a = 6 m s⁻² and T = 24 N. The vertical forces on A (R = W) have no effect on its horizontal motion.</figcaption>
</figure>

<figure class="graph" id="fig-m5-recover">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A graph of the friction force F on a 5 kg particle on a table joined by a pulley to a 3 kg hanging particle, against the acceleration a: the straight line F equals 30 minus 8a, passing through (0, 30), (2, 14) and (3.75, 0).">
<g class="panel" data-frame="-0.5 4.5 -4 34 60 40 440 300">
<path class="axis" d="M60 308.4H500"/>
<path class="axis" d="M104 340V40"/>
<path class="axis-head" d="M507 308.4L497 303.9L497 312.9Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="328.4" text-anchor="end">a (m s⁻²)</text>
<text class="label label-sm" x="114" y="44">F (N)</text>
<path class="tick" d="M280 304.9V311.9"/>
<text class="tick-num" x="280" y="326.4" text-anchor="middle">2</text>
<path class="tick" d="M434 304.9V311.9"/>
<text class="tick-num" x="434" y="326.4" text-anchor="middle">3.75</text>
<path class="tick" d="M100.5 197.9H107.5"/>
<text class="tick-num" x="93" y="201.9" text-anchor="end">14</text>
<path class="tick" d="M100.5 71.6H107.5"/>
<text class="tick-num" x="93" y="75.6" text-anchor="end">30</text>
<text class="tick-num" x="96" y="325.4" text-anchor="end">0</text>
<path class="guide" d="M280 308.4L280 197.9"/>
<path class="guide" d="M104 197.9L280 197.9"/>
<path class="curve-2" data-fn="line:-8,30" d="M104 71.6L105.4 72.6L106.8 73.6L108.1 74.5L109.5 75.5L110.9 76.5L112.2 77.5L113.6 78.5L115 79.5L116.4 80.5L117.8 81.4L119.1 82.4L120.5 83.4L121.9 84.4L123.2 85.4L124.6 86.4L126 87.4L127.4 88.4L128.8 89.3L130.1 90.3L131.5 91.3L132.9 92.3L134.2 93.3L135.6 94.3L137 95.3L138.4 96.2L139.8 97.2L141.1 98.2L142.5 99.2L143.9 100.2L145.2 101.2L146.6 102.2L148 103.2L149.4 104.1L150.8 105.1L152.1 106.1L153.5 107.1L154.9 108.1L156.2 109.1L157.6 110.1L159 111.1L160.4 112L161.8 113L163.1 114L164.5 115L165.9 116L167.2 117L168.6 118L170 118.9L171.4 119.9L172.8 120.9L174.1 121.9L175.5 122.9L176.9 123.9L178.2 124.9L179.6 125.9L181 126.8L182.4 127.8L183.8 128.8L185.1 129.8L186.5 130.8L187.9 131.8L189.2 132.8L190.6 133.8L192 134.7L193.4 135.7L194.8 136.7L196.1 137.7L197.5 138.7L198.9 139.7L200.2 140.7L201.6 141.6L203 142.6L204.4 143.6L205.8 144.6L207.1 145.6L208.5 146.6L209.9 147.6L211.2 148.6L212.6 149.5L214 150.5L215.4 151.5L216.8 152.5L218.1 153.5L219.5 154.5L220.9 155.5L222.2 156.4L223.6 157.4L225 158.4L226.4 159.4L227.8 160.4L229.1 161.4L230.5 162.4L231.9 163.4L233.2 164.3L234.6 165.3L236 166.3L237.4 167.3L238.8 168.3L240.1 169.3L241.5 170.3L242.9 171.2L244.2 172.2L245.6 173.2L247 174.2L248.4 175.2L249.8 176.2L251.1 177.2L252.5 178.2L253.9 179.1L255.2 180.1L256.6 181.1L258 182.1L259.4 183.1L260.8 184.1L262.1 185.1L263.5 186.1L264.9 187L266.2 188L267.6 189L269 190L270.4 191L271.8 192L273.1 193L274.5 193.9L275.9 194.9L277.2 195.9L278.6 196.9L280 197.9L281.4 198.9L282.8 199.9L284.1 200.9L285.5 201.8L286.9 202.8L288.2 203.8L289.6 204.8L291 205.8L292.4 206.8L293.8 207.8L295.1 208.8L296.5 209.7L297.9 210.7L299.2 211.7L300.6 212.7L302 213.7L303.4 214.7L304.8 215.7L306.1 216.6L307.5 217.6L308.9 218.6L310.2 219.6L311.6 220.6L313 221.6L314.4 222.6L315.8 223.6L317.1 224.5L318.5 225.5L319.9 226.5L321.2 227.5L322.6 228.5L324 229.5L325.4 230.5L326.8 231.4L328.1 232.4L329.5 233.4L330.9 234.4L332.2 235.4L333.6 236.4L335 237.4L336.4 238.4L337.8 239.3L339.1 240.3L340.5 241.3L341.9 242.3L343.2 243.3L344.6 244.3L346 245.3L347.4 246.2L348.8 247.2L350.1 248.2L351.5 249.2L352.9 250.2L354.2 251.2L355.6 252.2L357 253.2L358.4 254.1L359.8 255.1L361.1 256.1L362.5 257.1L363.9 258.1L365.2 259.1L366.6 260.1L368 261.1L369.4 262L370.8 263L372.1 264L373.5 265L374.9 266L376.2 267L377.6 268L379 268.9L380.4 269.9L381.8 270.9L383.1 271.9L384.5 272.9L385.9 273.9L387.2 274.9L388.6 275.9L390 276.8L391.4 277.8L392.8 278.8L394.1 279.8L395.5 280.8L396.9 281.8L398.2 282.8L399.6 283.8L401 284.7L402.4 285.7L403.8 286.7L405.1 287.7L406.5 288.7L407.9 289.7L409.2 290.7L410.6 291.6L412 292.6L413.4 293.6L414.8 294.6L416.1 295.6L417.5 296.6L418.9 297.6L420.2 298.6L421.6 299.5L423 300.5L424.4 301.5L425.8 302.5L427.1 303.5L428.5 304.5L429.9 305.5L431.2 306.4L432.6 307.4L434 308.4"/>
<circle class="point-key" data-id="rest" cx="104" cy="71.6" r="4.6"/>
<circle class="point-key" data-id="given" cx="280" cy="197.9" r="4.6"/>
<circle class="point" data-id="smooth" cx="434" cy="308.4" r="4.6"/>
<text class="label label-sm" x="114" y="65.6" text-anchor="start">a = 0: F = 30 (limiting at μ = 0.6)</text>
<text class="label label-sm label-work" x="290" y="189.9" text-anchor="start">a = 2: F = 14, μ = 14/50 = 0.28</text>
<text class="label label-sm" x="428" y="298.4" text-anchor="end">smooth: a = 3.75</text>
</g>
</svg>
<figcaption><strong>Treat the pair as one system to recover friction.</strong> Along the string: 30 − F = (5 + 3)a, so F = 30 − 8a. With a = 2: F = 14 N. R = 5g = 50 N, so μ = 14/50 = 0.28. Check with one particle: B: 30 − T = 6, T = 24; A: 24 − 14 = 5 × 2 ✓.</figcaption>
</figure>

### Step 4 — Towing: rope vs. rigid tow-bar

A car towing a trailer is two connected particles moving in a straight line. The driving force and a resistance act on the car. A resistance acts on the trailer. The rope or bar passes one force between them.

- A **rope** can only **pull**. The force in it is a tension, $T\geq0$.
- A rigid **tow-bar** can **pull or push**. Solve for the force with "forward on the trailer" as positive. A positive answer is a **tension** (pull). A negative answer is a **thrust** (push) (Examples 5–6).

**To find the connecting force:**
1. Treat car and trailer as **one system**: $a=\dfrac{\text{total driving force}-\text{total resistance}}{\text{total mass}}$. The connecting force does not appear, because it acts equally and oppositely inside the system.
2. Then take **one** of them on its own (usually the trailer) to find the connecting force.

**Choosing the system, and recovering friction.**

For two particles joined by a string over a pulley, the tension is internal to the pair.

1. Write **one** equation for the whole system along the string:

$$\text{(driving weight)}-\text{(friction and other resistances)}=(m_1+m_2)a$$

2. Use it first to find $a$ or a friction force.
3. Then take one particle alone to find $T$.

**Example:** $A$ ($5$ kg) on a rough table, $B$ ($3$ kg) hanging, $a=2$.

- System: $30-F=8\times2$, so $F=14$ N.
- With $R=50$ N: $\mu=\dfrac{14}{50}=0.28$.

**Rope or rod: tension or thrust.**

| Connector | Can it pull? | Can it push? |
|---|---|---|
| light rope | yes ($T\geq0$) | no, it goes slack |
| rigid light rod | yes | yes |

Take "forward on the rear body" as positive. A positive answer is a **tension**; a negative one is a **thrust**.

**Example:** $A$ ($2$ kg) is pushed by $20$ N, and a rod joins it to $B$ ($3$ kg) on a smooth surface.

- System: $20=5a$, so $a=4$.
- The rod pushes $B$ with $3\times4=12$ N: a thrust.

**Towing numbers.**

A car of mass $1200$ kg (driving force $2000$ N, resistance $300$ N) tows a $400$ kg trailer (resistance $100$ N) on a rope.

1. Whole system: $2000-400=1600a$, so $a=1$.
2. Trailer alone: $T-100=400$, so $T=500$ N.

**If the car brakes** and a rod joins them, the rod force can come out negative. That means the rod is pushing: the trailer pushes on the car.

**A cut string or a landing particle.**

When the hanging particle lands (or the string is cut), the string goes slack. The tension is $0$, and the particles are no longer connected. Re-start the equations for each stage.

**Example:** $A$ (4 kg, on a table with $\mu=0.25$) is joined to $B$ (4 kg, hanging).

1. While $B$ falls $1.2$ m: $40-10=8a$, so $a=3.75$.
2. Speed when $B$ lands: $v^2=2\times3.75\times1.2=9$, so $v=3$ m/s.
3. After $B$ lands, only friction acts on $A$: $-10=4a$, so $a=-2.5$.
4. $A$ slides a further $\dfrac{3^2}{2\times2.5}=1.8$ m.

**A pulley at the top of a smooth slope.**

Resolve along the slope for the particle on it, and vertically for the hanging one.

**Example:** $A$ ($5$ kg) on a smooth slope with $\sin\theta=0.6$; $B$ ($5$ kg) hanging.

1. **Check the direction first:** $B$'s weight $50$ N is more than $A$'s down-slope part $30$ N, so $B$ falls.
2. $B$: $50-T=5a$.
3. $A$: $T-30=5a$.
4. Add: $20=10a$, so $a=2$ and $T=40$ N.

<figure class="graph graph--wide" id="fig-m5-tow">
<svg viewBox="0 0 740 270" width="100%" role="img" aria-label="Free-body diagrams, to a scale of 200 N per unit, of a car towing a trailer by a light rope. The car has a 2000 N driving force forward, a 300 N resistance and the 500 N rope tension backward. The trailer has the 500 N tension forward and a 100 N resistance backward.">
<g class="panel" data-frame="-5 13 -2 2 20 70 432 96">
<text class="panel-title" x="236" y="58" text-anchor="middle">the car</text>
<path class="dim" d="M116 130L164 130"/>
<path class="dim" d="M164 130L164 106"/>
<path class="dim" d="M164 106L116 106"/>
<path class="dim" d="M116 106L116 130"/>
<path class="guide-arrow" d="M164 118L404 118"/>
<path class="guide-arrow-head" d="M404 118L395.7 121.5L395.7 114.5Z"/>
<path class="guide-arrow" d="M116 109.6L80 109.6"/>
<path class="guide-arrow-head" d="M80 109.6L88.3 106.1L88.3 113.1Z"/>
<path class="guide-arrow" d="M116 126.4L56 126.4"/>
<path class="guide-arrow-head" d="M56 126.4L64.3 122.9L64.3 129.9Z"/>
<text class="label label-sm" x="404" y="110" text-anchor="end">drive 2000</text>
<text class="label label-sm" x="76" y="113.6" text-anchor="end">300</text>
<text class="label label-sm" x="52" y="130.4" text-anchor="end">T = 500</text>
<text class="label label-sm label-work" x="236" y="190" text-anchor="middle">car: 2000 − 300 − T = 1200a</text>
</g>
<g class="panel" data-frame="-3 6 -2 2 480 70 216 96">
<text class="panel-title" x="588" y="58" text-anchor="middle">the trailer</text>
<path class="dim" d="M528 130L576 130"/>
<path class="dim" d="M576 130L576 106"/>
<path class="dim" d="M576 106L528 106"/>
<path class="dim" d="M528 106L528 130"/>
<path class="guide-arrow" d="M576 118L636 118"/>
<path class="guide-arrow-head" d="M636 118L627.7 121.5L627.7 114.5Z"/>
<path class="guide-arrow" d="M528 118L516 118"/>
<path class="guide-arrow-head" d="M516 118L524.3 114.5L524.3 121.5Z"/>
<text class="label label-sm" x="636" y="110" text-anchor="end">T = 500</text>
<text class="label label-sm" x="512" y="122" text-anchor="end">100</text>
<text class="label label-sm label-work" x="588" y="190" text-anchor="middle">trailer: T − 100 = 400a</text>
</g>
</svg>
<figcaption><strong>Whole system first, then one part.</strong> Total mass 1600 kg, total resistance 400 N: 2000 − 400 = 1600a, a = 1 m s⁻². The tension then comes from the trailer alone: T − 100 = 400(1), T = 500 N. Check with the car: 2000 − 300 − 500 = 1200 ✓.</figcaption>
</figure>

<figure class="graph" id="fig-m5-thrust">
<svg viewBox="0 0 600 320" width="100%" role="img" aria-label="Two particles, A of 2 kg and B of 3 kg, joined by a light rigid rod on a smooth horizontal surface. A 20 N push on A drives the pair; the rod pushes back on A with 12 N and forward on B with 12 N, drawn to a scale of 5 N per unit.">
<g class="panel" data-frame="-8 5 -2 3 40 56 520 200">
<path class="dim" d="M240 196L320 196"/>
<path class="dim" d="M320 196L320 156"/>
<path class="dim" d="M320 156L240 156"/>
<path class="dim" d="M240 156L240 196"/>
<path class="dim" d="M400 196L480 196"/>
<path class="dim" d="M480 196L480 156"/>
<path class="dim" d="M480 156L400 156"/>
<path class="dim" d="M400 156L400 196"/>
<path class="dim" d="M320 176L400 176"/>
<path class="guide-arrow" d="M80 176L240 176"/>
<path class="guide-arrow-head" d="M240 176L231.7 179.5L231.7 172.5Z"/>
<path class="guide-arrow" d="M320 136L224 136"/>
<path class="guide-arrow-head" d="M224 136L232.3 132.5L232.3 139.5Z"/>
<path class="guide-arrow" d="M400 136L496 136"/>
<path class="guide-arrow-head" d="M496 136L487.7 139.5L487.7 132.5Z"/>
<text class="label label-sm" x="280" y="180" text-anchor="middle">A 2 kg</text>
<text class="label label-sm" x="440" y="180" text-anchor="middle">B 3 kg</text>
<text class="label label-sm label-work" x="160" y="168" text-anchor="middle">push 20 N</text>
<text class="label label-sm" x="272" y="128" text-anchor="middle">12 N back on A</text>
<text class="label label-sm" x="448" y="128" text-anchor="middle">12 N forward on B</text>
<text class="label label-sm label-work" x="300" y="280" text-anchor="middle">whole: 20 = 5a, a = 4;  B: thrust = 3 × 4 = 12 N</text>
</g>
</svg>
<figcaption><strong>A rod can push: a negative tension is a thrust.</strong> Whole system: 20 = (2 + 3)a, a = 4 m s⁻². B alone: the rod force is 3 × 4 = 12 N forward, a push (thrust) on B. A alone: 20 − 12 = 2 × 4 ✓. A string could not do this: it goes slack instead of pushing.</figcaption>
</figure>

<figure class="graph" id="fig-m5-cut">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for particle A on a rough table. While B is falling, A accelerates at 3.75 m/s squared for 0.8 s to 3 m/s. When B lands the string goes slack and friction alone slows A at 2.5 m/s squared to rest at t equals 2.">
<g class="panel" data-frame="-0.3 2.4 -0.5 4.5 60 40 440 300">
<polygon class="shade" points="108.9,310.0 239.3,130.0 239.3,310.0"/>
<polygon class="shade-2" points="239.3,310.0 239.3,130.0 434.8,310.0"/>
<path class="axis" d="M60 310H500"/>
<path class="axis" d="M108.9 340V40"/>
<path class="axis-head" d="M507 310L497 305.5L497 314.5Z"/>
<path class="axis-head" d="M108.9 33L104.4 43L113.4 43Z"/>
<text class="label label-sm" x="504" y="330" text-anchor="end">t (s)</text>
<text class="label label-sm" x="118.9" y="44">v (m/s)</text>
<path class="tick" d="M239.3 306.5V313.5"/>
<text class="tick-num" x="239.3" y="328" text-anchor="middle">0.8</text>
<path class="tick" d="M434.8 306.5V313.5"/>
<text class="tick-num" x="434.8" y="328" text-anchor="middle">2</text>
<path class="tick" d="M105.4 130H112.4"/>
<text class="tick-num" x="97.9" y="134" text-anchor="end">3</text>
<text class="tick-num" x="100.9" y="327" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:3.75,0" d="M108.9 310L109.4 309.2L110 308.5L110.5 307.8L111.1 307L111.6 306.2L112.1 305.5L112.7 304.8L113.2 304L113.8 303.2L114.3 302.5L114.9 301.8L115.4 301L116 300.2L116.5 299.5L117 298.8L117.6 298L118.1 297.2L118.7 296.5L119.2 295.8L119.8 295L120.3 294.2L120.8 293.5L121.4 292.8L121.9 292L122.5 291.2L123 290.5L123.6 289.8L124.1 289L124.6 288.2L125.2 287.5L125.7 286.8L126.3 286L126.8 285.2L127.4 284.5L127.9 283.8L128.4 283L129 282.2L129.5 281.5L130.1 280.8L130.6 280L131.2 279.2L131.7 278.5L132.2 277.8L132.8 277L133.3 276.2L133.9 275.5L134.4 274.8L135 274L135.5 273.2L136 272.5L136.6 271.8L137.1 271L137.7 270.2L138.2 269.5L138.8 268.8L139.3 268L139.9 267.2L140.4 266.5L140.9 265.8L141.5 265L142 264.2L142.6 263.5L143.1 262.8L143.7 262L144.2 261.2L144.7 260.5L145.3 259.8L145.8 259L146.4 258.2L146.9 257.5L147.5 256.8L148 256L148.5 255.2L149.1 254.5L149.6 253.8L150.2 253L150.7 252.2L151.3 251.5L151.8 250.7L152.3 250L152.9 249.2L153.4 248.5L154 247.8L154.5 247L155.1 246.2L155.6 245.5L156.1 244.7L156.7 244L157.2 243.2L157.8 242.5L158.3 241.8L158.9 241L159.4 240.2L160 239.5L160.5 238.8L161 238L161.6 237.2L162.1 236.5L162.7 235.8L163.2 235L163.8 234.2L164.3 233.5L164.8 232.8L165.4 232L165.9 231.2L166.5 230.5L167 229.7L167.6 229L168.1 228.3L168.6 227.5L169.2 226.7L169.7 226L170.3 225.2L170.8 224.5L171.4 223.8L171.9 223L172.4 222.2L173 221.5L173.5 220.8L174.1 220L174.6 219.2L175.2 218.5L175.7 217.8L176.2 217L176.8 216.2L177.3 215.5L177.9 214.7L178.4 214L179 213.2L179.5 212.5L180 211.8L180.6 211L181.1 210.2L181.7 209.5L182.2 208.8L182.8 208L183.3 207.2L183.9 206.5L184.4 205.8L184.9 205L185.5 204.2L186 203.5L186.6 202.8L187.1 202L187.7 201.2L188.2 200.5L188.7 199.8L189.3 199L189.8 198.3L190.4 197.5L190.9 196.8L191.5 196L192 195.2L192.5 194.5L193.1 193.8L193.6 193L194.2 192.3L194.7 191.5L195.3 190.8L195.8 190L196.3 189.2L196.9 188.5L197.4 187.8L198 187L198.5 186.2L199.1 185.5L199.6 184.8L200.1 184L200.7 183.2L201.2 182.5L201.8 181.8L202.3 181L202.9 180.2L203.4 179.5L204 178.8L204.5 178L205 177.2L205.6 176.5L206.1 175.8L206.7 175L207.2 174.2L207.8 173.5L208.3 172.8L208.8 172L209.4 171.2L209.9 170.5L210.5 169.8L211 169L211.6 168.2L212.1 167.5L212.6 166.8L213.2 166L213.7 165.2L214.3 164.5L214.8 163.8L215.4 163L215.9 162.2L216.4 161.5L217 160.8L217.5 160L218.1 159.2L218.6 158.5L219.2 157.8L219.7 157L220.2 156.2L220.8 155.5L221.3 154.8L221.9 154L222.4 153.2L223 152.5L223.5 151.8L224 151L224.6 150.2L225.1 149.5L225.7 148.8L226.2 148L226.8 147.2L227.3 146.5L227.9 145.7L228.4 145L228.9 144.2L229.5 143.5L230 142.8L230.6 142L231.1 141.2L231.7 140.5L232.2 139.7L232.7 139L233.3 138.2L233.8 137.5L234.4 136.8L234.9 136L235.5 135.2L236 134.5L236.5 133.8L237.1 133L237.6 132.2L238.2 131.5L238.7 130.8L239.3 130"/>
<path class="curve-2" data-fn="line:-2.5,5" d="M239.3 130L240.1 130.8L240.9 131.5L241.7 132.2L242.5 133L243.3 133.8L244.1 134.5L245 135.2L245.8 136L246.6 136.8L247.4 137.5L248.2 138.2L249 139L249.9 139.8L250.7 140.5L251.5 141.2L252.3 142L253.1 142.8L253.9 143.5L254.7 144.2L255.6 145L256.4 145.8L257.2 146.5L258 147.2L258.8 148L259.6 148.8L260.4 149.5L261.3 150.2L262.1 151L262.9 151.8L263.7 152.5L264.5 153.2L265.3 154L266.1 154.8L267 155.5L267.8 156.2L268.6 157L269.4 157.8L270.2 158.5L271 159.2L271.9 160L272.7 160.8L273.5 161.5L274.3 162.3L275.1 163L275.9 163.8L276.7 164.5L277.6 165.3L278.4 166L279.2 166.8L280 167.5L280.8 168.2L281.6 169L282.4 169.7L283.3 170.5L284.1 171.3L284.9 172L285.7 172.8L286.5 173.5L287.3 174.2L288.1 175L289 175.8L289.8 176.5L290.6 177.2L291.4 178L292.2 178.8L293 179.5L293.9 180.2L294.7 181L295.5 181.8L296.3 182.5L297.1 183.2L297.9 184L298.7 184.8L299.6 185.5L300.4 186.2L301.2 187L302 187.8L302.8 188.5L303.6 189.3L304.4 190L305.3 190.8L306.1 191.5L306.9 192.3L307.7 193L308.5 193.8L309.3 194.5L310.1 195.2L311 196L311.8 196.8L312.6 197.5L313.4 198.3L314.2 199L315 199.8L315.9 200.5L316.7 201.2L317.5 202L318.3 202.8L319.1 203.5L319.9 204.2L320.7 205L321.6 205.8L322.4 206.5L323.2 207.2L324 208L324.8 208.8L325.6 209.5L326.4 210.2L327.3 211L328.1 211.8L328.9 212.5L329.7 213.2L330.5 214L331.3 214.8L332.1 215.5L333 216.2L333.8 217L334.6 217.8L335.4 218.5L336.2 219.2L337 220L337.9 220.8L338.7 221.5L339.5 222.2L340.3 223L341.1 223.8L341.9 224.5L342.7 225.3L343.6 226L344.4 226.7L345.2 227.5L346 228.3L346.8 229L347.6 229.7L348.4 230.5L349.3 231.2L350.1 232L350.9 232.8L351.7 233.5L352.5 234.3L353.3 235L354.1 235.8L355 236.5L355.8 237.3L356.6 238L357.4 238.8L358.2 239.5L359 240.3L359.9 241L360.7 241.8L361.5 242.5L362.3 243.2L363.1 244L363.9 244.7L364.7 245.5L365.6 246.3L366.4 247L367.2 247.8L368 248.5L368.8 249.2L369.6 250L370.4 250.8L371.3 251.5L372.1 252.2L372.9 253L373.7 253.8L374.5 254.5L375.3 255.2L376.1 256L377 256.8L377.8 257.5L378.6 258.2L379.4 259L380.2 259.8L381 260.5L381.9 261.2L382.7 262L383.5 262.8L384.3 263.5L385.1 264.2L385.9 265L386.7 265.8L387.6 266.5L388.4 267.2L389.2 268L390 268.8L390.8 269.5L391.6 270.2L392.4 271L393.3 271.8L394.1 272.5L394.9 273.2L395.7 274L396.5 274.8L397.3 275.5L398.1 276.2L399 277L399.8 277.8L400.6 278.5L401.4 279.2L402.2 280L403 280.8L403.9 281.5L404.7 282.2L405.5 283L406.3 283.8L407.1 284.5L407.9 285.2L408.7 286L409.6 286.8L410.4 287.5L411.2 288.2L412 289L412.8 289.8L413.6 290.5L414.4 291.2L415.3 292L416.1 292.8L416.9 293.5L417.7 294.2L418.5 295L419.3 295.8L420.1 296.5L421 297.2L421.8 298L422.6 298.8L423.4 299.5L424.2 300.2L425 301L425.9 301.8L426.7 302.5L427.5 303.2L428.3 304L429.1 304.8L429.9 305.5L430.7 306.2L431.6 307L432.4 307.7L433.2 308.5L434 309.3L434.8 310"/>
<circle class="point-key" data-id="land" cx="239.3" cy="130" r="4.6"/>
<circle class="point" data-id="stop" cx="434.8" cy="310" r="4.6"/>
<text class="label label-sm" x="125.2" y="82" text-anchor="start">B falling: a = 3.75</text>
<text class="label label-sm" x="149.6" y="250" text-anchor="middle">1.2 m</text>
<text class="label label-sm label-work" x="310.4" y="106" text-anchor="start">string slack: friction only, a = −2.5</text>
<text class="label label-sm" x="328.9" y="250" text-anchor="middle">1.8 m</text>
</g>
</svg>
<figcaption><strong>When B lands, the string goes slack and the problem changes.</strong> Stage 1: 40 − 10 = 8a, a = 3.75; after 1.2 m, v² = 2(3.75)(1.2) = 9, v = 3. Stage 2: only friction acts on A: −μR = 4a, a = −2.5, so it stops 1.2 s later, having slid a further 3²/(2 × 2.5) = 1.8 m.</figcaption>
</figure>

<figure class="graph graph--wide" id="fig-m5-pulley-incline">
<svg viewBox="0 0 580 420" width="100%" role="img" aria-label="Left: the particle A of 5 kg on a smooth slope, with its 50 N weight, the 40 N normal reaction and the 40 N tension up the slope. Right: the hanging particle B of 5 kg with tension 40 N up and weight 50 N down. The scale is 10 N per unit.">
<g class="panel" data-frame="-1 11 -2 9 30 56 330 300">
<text class="panel-title" x="195" y="44" text-anchor="middle">A on the slope</text>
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
<path class="guide-arrow" d="M195 199.2L283 133.7"/>
<path class="guide-arrow-head" d="M283 133.7L278.4 141.5L274.3 135.9Z"/>
<circle class="point-key" data-id="A" cx="195" cy="199.2" r="4.6"/>
<text class="label label-sm" x="203" y="339.5" text-anchor="start">W = 50 N</text>
<text class="label label-sm" x="123" y="107.9" text-anchor="end">R = 40 N</text>
<text class="label label-sm label-work" x="293" y="131.7" text-anchor="start">T = 40 N</text>
<text class="label label-sm label-work" x="195" y="378" text-anchor="middle">A: T − 30 = 5a   (a = 2, T = 40)</text>
</g>
<g class="panel" data-frame="-2 2 -6.5 5.5 420 56 110 330">
<text class="panel-title" x="475" y="44" text-anchor="middle">B hanging</text>
<path class="dim" d="M458.5 221L491.5 221"/>
<path class="dim" d="M491.5 221L491.5 193.5"/>
<path class="dim" d="M491.5 193.5L458.5 193.5"/>
<path class="dim" d="M458.5 193.5L458.5 221"/>
<path class="guide-arrow" d="M475 193.5L475 83.5"/>
<path class="guide-arrow-head" d="M475 83.5L478.5 91.8L471.5 91.8Z"/>
<path class="guide-arrow" d="M475 221L475 358.5"/>
<path class="guide-arrow-head" d="M475 358.5L471.5 350.2L478.5 350.2Z"/>
<text class="label label-sm" x="481" y="87.5" text-anchor="start">T = 40</text>
<text class="label label-sm" x="481" y="362.5" text-anchor="start">W = 50</text>
<text class="label label-sm label-work" x="475" y="408" text-anchor="middle">B: 50 − T = 5a</text>
</g>
</svg>
<figcaption><strong>Take each particle's own direction as positive.</strong> A (up the slope): T − 5g sin θ = 5a, so T − 30 = 5a. B (down): 50 − T = 5a. Adding: 20 = 10a, so a = 2 m s⁻² and T = 30 + 5 × 2 = 40 N. R = 5g cos θ = 40 N does not appear in the equations along the slope.</figcaption>
</figure>

---

## Workflow diagrams

**A — Connected particles: setting up the equations**

```mermaid
flowchart TD
    A["Connected particles"] --> B{"Pulley, or towing in a line?"}
    B -->|"Pulley"| C["Compare the pulls on each side to see which way it moves"]
    C --> D["Take that direction as positive for EACH particle. Same a, same T"]
    D --> E["Write F = ma for each particle. Friction acts against the motion"]
    E --> F["Solve the two equations together for a and T"]
    B -->|"Towing"| G["Whole system: a = (total driving − total resistance) ÷ total mass"]
    G --> H["Take ONE vehicle alone to find the connecting force"]
    H --> I{"Rope or rigid tow-bar?"}
    I -->|Rope| J["The answer must be ≥ 0 (tension). Negative means the rope would go slack"]
    I -->|"Rigid tow-bar"| K["Positive = tension (pull). Negative = thrust (push)"]
```

---

## Worked examples

### Example 1 — Two hanging masses (Atwood machine)

*Particles of mass $6\,\text{kg}$ and $4\,\text{kg}$ are connected by a light string over a smooth fixed pulley and released from rest. Find (a) the acceleration, (b) the tension.*

The heavier $6\,\text{kg}$ mass descends.

- The string is light and inextensible and the pulley is smooth.
- So both particles have the **same** acceleration $a$, and the tension $T$ is the same on both sides.

Write $F=ma$ for each particle in its own direction of motion:

1. $6g-T=6a$
2. $T-4g=4a$
3. Add to cancel $T$: $2g=10a \implies a=2\,\text{m}\,\text{s}^{-2}$.
4. $T=4a+4g=8+40=48\,\text{N}$ *(check: $6g-T=60-48=12=6\times2$ ✓)*.

### Example 2 — One particle on a smooth table, one hanging

*A particle of mass $5\,\text{kg}$ lies on a smooth horizontal table, connected over a smooth pulley at the edge to a hanging particle of mass $3\,\text{kg}$. Find (a) the acceleration, (b) the tension.*

Hanging: $3g-T=3a$. Table (smooth, so the only horizontal force is the tension): $T=5a$. Adding cancels $T$: $3g=8a \implies a=\dfrac{30}8=3.75\,\text{m}\,\text{s}^{-2}$; $T=5(3.75)=18.75\,\text{N}$.

### Example 3 — One particle on a rough table, one hanging

*Repeat Example 2, but the table is rough with $\mu=0.2$. Find (a) the acceleration, (b) the tension.*

$R=5g=50\,\text{N}$, so friction $=\mu R=0.2(50)=10\,\text{N}$. The table particle moves towards the pulley, so friction acts away from the pulley.
$$\text{Table: } T-10=5a \qquad \text{Hanging: } 30-T=3a$$
Adding: $30-10=8a \implies a=2.5\,\text{m}\,\text{s}^{-2}$; $T=5(2.5)+10=22.5\,\text{N}$ *(check: $30-22.5=7.5=3\times2.5$ ✓)*.

### Example 4 — Towing with a light rope

*A car of mass $900\,\text{kg}$ tows a trailer of mass $300\,\text{kg}$ with a light rope. Driving force $2400\,\text{N}$; resistances $300\,\text{N}$ (car), $100\,\text{N}$ (trailer). Find (a) the acceleration, (b) the tension.*

Treat car and trailer as one body: the tension is an internal force (it pulls the car back and the trailer forward equally), so it cancels. Whole system: $a=\dfrac{2400-300-100}{1200}=\dfrac{2000}{1200}=\dfrac53\approx1.67\,\text{m}\,\text{s}^{-2}$.
Trailer alone: $T-100=300a \implies T=100+300\left(\dfrac53\right)=100+500=600\,\text{N}$.

### Example 5 — Towing with a rigid tow-bar: a thrust

*A car of mass $1000\,\text{kg}$ and a trailer of mass $400\,\text{kg}$ are joined by a **rigid** tow-bar. The engine is off and they slow down, with resistances $800\,\text{N}$ (car) and $200\,\text{N}$ (trailer). Find (a) the deceleration, (b) the force in the bar, stating tension or thrust.*

Whole system: $a=-\dfrac{800+200}{1400}=-\dfrac57\approx-0.714\,\text{m}\,\text{s}^{-2}$.
Trailer alone (forward positive): $-200+F=400\left(-\dfrac57\right) \implies F=200-\dfrac{2000}7=-\dfrac{600}7\approx-85.7\,\text{N}$.
$F$ is negative, so the bar pushes the trailer backwards. It is a **thrust** of about $85.7\,\text{N}$. The reason: the trailer's own resistance would slow it by only $0.5\,\text{m}\,\text{s}^{-2}$, less than the car's $0.714$, so the bar must push it back to keep pace.

### Example 6 — Towing with a rigid tow-bar: a tension

*A car of mass $1200\,\text{kg}$ tows a trailer of mass $500\,\text{kg}$ with a rigid tow-bar, driving force $3000\,\text{N}$, resistances $400\,\text{N}$ (car) and $200\,\text{N}$ (trailer). Find (a) the acceleration, (b) the force in the bar, stating tension or thrust.*

Whole system: $a=\dfrac{3000-400-200}{1700}=\dfrac{2400}{1700}\approx1.41\,\text{m}\,\text{s}^{-2}$.
Trailer alone, using the exact $a=\dfrac{24}{17}$ (not the rounded $1.41$): $-200+F=500\left(\dfrac{24}{17}\right) \implies F\approx905.9\,\text{N}$ — **positive**, so the bar pulls the trailer forward: it is in **tension**.

### Example 7 — Pulley at the top of a smooth incline

*Particle $A$ (mass $4\,\text{kg}$) hangs freely, connected by a light string over a smooth pulley at the top of a smooth plane inclined at $30°$, to particle $B$ (mass $6\,\text{kg}$) on the plane. Find (a) the acceleration, (b) the tension.*

Compare $A$'s weight, $4g=40\,\text{N}$, with $B$'s pull down the slope, $6g\sin30°=30\,\text{N}$. Since $40>30$, $A$ goes down and $B$ slides up the slope.
$$A:\ 40-T=4a \qquad\qquad B:\ T-30=6a$$
Adding: $10=10a \implies a=1\,\text{m}\,\text{s}^{-2}$; $T=6(1)+30=36\,\text{N}$ *(check: $40-36=4=4\times1$ ✓)*.

### Example 8 — Pulley at the top of a rough incline

*Repeat Example 7, but with particle $A$ of mass $5\,\text{kg}$, and the plane rough with $\mu=0.2$. Find (a) the acceleration, (b) the tension.*

$R_B=6g\cos30°\approx51.96\,\text{N}$; friction $\approx0.2(51.96)\approx10.39\,\text{N}$. Check the direction first. $A$'s weight is $5g=50\,\text{N}$. Against it: $B$'s pull down the slope plus friction, $6g\sin30°+10.39\approx40.39\,\text{N}$. Since $50>40.39$, $A$ goes down and $B$ moves up the slope, so friction on $B$ acts down the slope.
$$A:\ 50-T=5a \qquad\qquad B:\ T-30-10.39=6a$$
Adding: $50-40.39=11a \implies a=\dfrac{9.6077\ldots}{11}\approx0.873\,\text{m}\,\text{s}^{-2}$; $T=50-5(0.8734\ldots)\approx45.6\,\text{N}$.

---

## Tips & tricks (exam speed)

- **Decide which way the system moves before you write any signs.** Compare the pulls on each side first (Examples 7–8).
- **The connecting force cancels in the whole-system equation.** To find it, take one particle on its own (Examples 4–6).
- **A rope's tension can never be negative.** Only a rigid tow-bar can be in thrust.
- **One light string over one smooth pulley: one value of $a$ and one value of $T$.** Never give the two sides different values.
- **On a rough surface, find $R$ first**, then friction $=\mu R$.
- **Check that the sign of each answer makes sense.** An unexpected sign usually means a direction was set up wrongly.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Giving the two particles different sizes of acceleration.**
- **Trying to find the tension from the whole-system equation.** It cancels out there.
- **Putting friction in the wrong direction**, often because the direction of motion was not checked first.
- **Calling a negative tow-bar force an error.** It is a thrust.
- **Using $R=mg$ for a particle on a slope.** On a slope, $R=mg\cos\theta$.
- **Putting one particle's weight or resistance into the other particle's equation.**

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- Newton's third law states that for every action there is an equal and opposite reaction. This means that in every interaction there is a pair of forces that have the same magnitude, but which act in opposing directions.
- When a string passes over a *smooth* pulley, the magnitude of the tension is unchanged but the direction can change.
- Newton's second law can be applied to a system of connected objects, either to the entire system or to individual components of the system, provided they move with the *same acceleration* and in the *same direction*.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Newton's third law pairs | Tow-bar / string / contact forces appear on **both** bodies, equal and opposite; they cancel in the whole-system equation | Sample Q2, Q3 |
| Smooth pulley | Same tension $T$ on both sides; each particle gets its own $F=ma$ along its own direction of motion | Sample Q1, Q4–Q6 |
| System vs components | Whole system: internal forces cancel → $a$ quickly. Single particle: brings in $T$ (or $R$) | Sample Q1, Q8 |
| *(Implied)* After the string breaks / particle lands | The string goes slack: each particle is now on its own — new diagram, new $a$, carry the speed across | Sample Q4, Q6, Q9–Q12 |
| *(Implied)* Geometry of the string | Use the string length to find how far a particle can fall before it lands or reaches the pulley | Sample Q8, Q9, Q10 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Particles of mass $7\,\text{kg}$ and $5\,\text{kg}$ are connected by a light inextensible string over a smooth pulley and released from rest. Find (a) the acceleration, (b) the tension.
*Why it matters:* direct rehearsal of the two-hanging-masses method, mirroring Example 1. *Watch out for:* adding the masses instead of subtracting them in the driving term.

**Q2 — Foundation.** A particle of mass $6\,\text{kg}$ lies on a smooth table, connected by a light inextensible string over a smooth pulley at the edge to a hanging particle of mass $2\,\text{kg}$. Find (a) the acceleration, (b) the tension.
*Why it matters:* direct rehearsal of the table-plus-hanging case, mirroring Example 2. *Watch out for:* including the table particle's weight in the driving term (it plays no role — the table supports it entirely).

**Q3 — Intermediate.** Repeat Q2, but the table is rough with $\mu=0.25$.
*Why it matters:* rehearsal of adding friction into a connected-particle system, mirroring Example 3. *Watch out for:* forgetting friction acts on the table particle only, opposing its motion.

**Q4 — Intermediate.** A car of mass $1000\,\text{kg}$ tows a trailer of mass $250\,\text{kg}$ with a light rope. Driving force $2200\,\text{N}$; resistances $250\,\text{N}$ (car), $50\,\text{N}$ (trailer). Find (a) the acceleration, (b) the tension.
*Why it matters:* rehearsal of the rope-towing method, mirroring Example 4. *Watch out for:* isolating the car instead of the trailer (either works, but must be done consistently).

**Q5 — Challenge.** A car of mass $1100\,\text{kg}$ tows a trailer of mass $450\,\text{kg}$ with a rigid tow-bar. While braking, resistances are $700\,\text{N}$ (car) and $150\,\text{N}$ (trailer), no driving force. Find (a) the deceleration, (b) the force in the bar, stating tension or thrust.
*Why it matters:* rehearsal of the thrust case, mirroring Example 5. *Watch out for:* assuming the answer is automatically a tension.

**Q6 — Challenge.** A car of mass $1300\,\text{kg}$ tows a trailer of mass $550\,\text{kg}$ with a rigid tow-bar, driving force $3200\,\text{N}$, resistances $450\,\text{N}$ (car) and $250\,\text{N}$ (trailer). Find (a) the acceleration, (b) the force in the bar, stating tension or thrust.
*Why it matters:* the tension-case contrast to Q5, mirroring Example 6. *Watch out for:* forgetting to check the sign at the end rather than assuming which type it is.

**Q7 — Challenge (synthesis).** Particle $A$ (mass $5\,\text{kg}$) hangs freely, connected over a smooth pulley at the top of a smooth plane inclined at $35°$, to particle $B$ (mass $7\,\text{kg}$) on the plane. Find (a) the acceleration, (b) the tension.
*Why it matters:* rehearsal of the pulley-at-the-top-of-an-incline synthesis, mirroring Example 7. *Watch out for:* forgetting to check which way the system actually moves before assigning signs.

**Q8 — Challenge (synthesis).** Repeat Q7, but the plane is rough with $\mu=0.15$.
*Why it matters:* the hardest single question in this chapter — combining Chapters 3, 4, and 5 together, mirroring Example 8. *Watch out for:* using $mg$ instead of $mg\cos\theta$ when finding the normal reaction on the incline.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $7g-T=7a$, $T-5g=5a$. Adding: $2g=12a \implies a=\dfrac{20}{12}\approx1.67\,\text{m}\,\text{s}^{-2}$. $T=5a+5g\approx8.33+50=58.3\,\text{N}$.

**A2.** $2g-T=2a$, $T=6a$. So $2g=8a \implies a=2.5\,\text{m}\,\text{s}^{-2}$; $T=6(2.5)=15\,\text{N}$.

**A3.** $R=6g=60\,\text{N}$; friction $=0.25(60)=15\,\text{N}$. Table: $T-15=6a$. Hanging: $20-T=2a$. Adding: $20-15=8a \implies a=0.625\,\text{m}\,\text{s}^{-2}$; $T=6(0.625)+15=18.75\,\text{N}$.

**A4.** Whole system: $a=\dfrac{2200-250-50}{1250}=\dfrac{1900}{1250}=1.52\,\text{m}\,\text{s}^{-2}$. Trailer: $T-50=250(1.52) \implies T=50+380=430\,\text{N}$.

**A5.** Whole system: $a=-\dfrac{700+150}{1550}=-\dfrac{850}{1550}\approx-0.548\,\text{m}\,\text{s}^{-2}$. Trailer: $-150+F=450\left(-\dfrac{850}{1550}\right) \implies F\approx150-246.8\approx-96.8\,\text{N}$ — **thrust**, $\approx96.8\,\text{N}$.

**A6.** Whole system: $a=\dfrac{3200-450-250}{1850}=\dfrac{2500}{1850}\approx1.35\,\text{m}\,\text{s}^{-2}$. Trailer: $-250+F=550\left(\dfrac{2500}{1850}\right) \implies F\approx250+743.2\approx993\,\text{N}$ (3 s.f.) — **tension**.

**A7.** $A$'s weight $=50\,\text{N}$; $B$'s along-plane weight $=7g\sin35°\approx40.15\,\text{N}$. Since $50>40.15$, $A$ descends.
$50-T=5a$; $T-40.15=7a$. Adding: $9.85=12a \implies a\approx0.821\,\text{m}\,\text{s}^{-2}$; $T\approx40.15+7(0.821)\approx45.9\,\text{N}$.

**A8.** $R_B=7g\cos35°\approx57.34\,\text{N}$; friction $\approx0.15(57.34)\approx8.60\,\text{N}$. Check: $A$'s $50\,\text{N}$ vs. $B$'s $40.15+8.60\approx48.75\,\text{N}$: since $50>48.75$, $A$ still descends (only just).
$50-T=5a$; $T-40.15-8.60=7a \implies T-48.75=7a$. Adding: $50-48.75=12a \implies a\approx0.104\,\text{m}\,\text{s}^{-2}$; $T\approx50-5(0.104)\approx49.5\,\text{N}$.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (13 questions in total).

### Type A — Pulley system: find $a$ and $T$

**Seen in:** Q1, Q8, Q12

**Spot it:** Particles joined by a string over a smooth pulley, all moving together.

**Workflow**

1. Draw a separate force diagram for each particle, and decide which way the system moves
2. Treat the particles as one system: (forces pulling it along) − (forces holding it back) = (total mass) × $a$
3. Take one particle on its own to find the tension
4. Use SUVAT for the distance, speed or time asked

**Trap:** Including the tension in the whole-system equation.

### Type B — Towing and stacked bodies

**Seen in:** Q2, Q3

**Spot it:** Car and trailer, crate on a platform, lift with a passenger.

**Workflow**

1. Treat both bodies as one system to find $a$
2. Take the simpler body on its own to find the tow-bar force or the reaction
3. A negative tow-bar force means a push (thrust), not a pull (tension)

**Trap:** Forgetting the trailer's own resistance when isolating it.

### Type C — String breaks or particle lands

**Seen in:** Q4, Q5, Q6, Q9, Q10, Q11, Q13

**Spot it:** The string snaps, is cut, or the hanging particle reaches the ground.

**Workflow**

1. Use the string length to find how far each particle can move
2. Stage 1 (still connected): find the system's $a$, then the speed when the change happens
3. Stage 2: the string is slack, so each particle moves on its own
4. Find a new $a$ for each particle (free fall, friction only, or $g\sin\theta$ on a slope)
5. Use SUVAT for the extra distance, time or final speed

**Trap:** Keeping the tension in stage 2, after the string has gone slack.

### Type D — Pulley equilibrium and modelling

**Seen in:** Q7

**Spot it:** A pulley or knot that must stay still while the rope moves.

**Workflow**

1. The tension is the same all along the rope (light rope, smooth pulleys)
2. Use the moving masses to find $a$ and $T$
3. At the still pulley, the upward parts of the two rope forces balance its weight
4. List the modelling assumptions (light rope, smooth pulleys, particles, no air resistance)

**Trap:** Using the angle to the horizontal where the vertical is needed.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (13 questions; Q13 is printed identically to Q11 in the source). The first screenshot in the chapter 5 folder actually showed friction Q16–Q17, which are filed under [Chapter 4](04-Friction.md). Each question has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[Separate force diagram for each particle] --> B[Choose + direction for each along its own motion]
    B --> C[Whole system: driving weight - resisting forces = total mass x a]
    C --> D[One particle: F = ma gives T or R]
    D --> E{Does something change? string breaks, particle lands}
    E -- yes --> F[Speed at that instant from SUVAT]
    F --> G[New diagrams: slack string, new a for each particle]
    G --> H[SUVAT again: extra distance, time, final speed]
    E -- no --> I[Answer]
    H --> I
```

### Sample Q1 — Box on a rough slope and hanging ball

A $10\,\text{m}$ long slope makes an angle $30^\circ$ with the horizontal. A box of mass $8\,\text{kg}$ is pulled up the slope by a rope that is parallel to the slope. The coefficient of friction between the box and the slope is $\tfrac1{\sqrt{12}}$. At the top of the slope, the rope passes over a smooth pulley. A ball of mass $12\,\text{kg}$ hangs from the other end of the rope. The ball is initially $2\,\text{m}$ above the ground. The system is released from rest.

**a.** Find how long it will take for the box to travel $1.5\,\text{m}$ up the slope. **[3]**

**b.** Find the tension in the rope. **[2]**

**Workflow**
1. Box: $R=80\cos30^\circ$, $F=\mu R$; weight component $80\sin30^\circ$.
2. System: $120-40-F=20a$.
3. $s=\tfrac12at^2$; then the ball alone: $120-T=12a$.

<details>
<summary>Worked solution</summary>

**a.** $F=\dfrac1{\sqrt{12}}\cdot40\sqrt3=20\,\text{N}$; $a=\dfrac{120-40-20}{20}=3$; $1.5=\tfrac12(3)t^2 \Rightarrow t=1\,\text{s}$.

**b.** $T=120-12(3)=84\,\text{N}$.

</details>

### Sample Q2 — Car towing a trailer

A car is travelling along a straight horizontal road. The car has mass $1800\,\text{kg}$ and is towing a trailer of mass $600\,\text{kg}$. Resistance forces are $30\,\text{N}$ on the car and $10\,\text{N}$ on the trailer. Find the size and type of force in the tow-bar:

**a.** when the driving force from the engine is $400\,\text{N}$ **[3]**

**b.** when the driving force from the engine is $20\,\text{N}$. **[2]**

**Workflow**
1. System: $D-40=2400a$.
2. Trailer alone: $T-10=600a$ (take $T$ as tension; a negative answer would mean thrust).

<details>
<summary>Worked solution</summary>

**a.** $a=0.15$; $T=10+90=100\,\text{N}$ — tension.

**b.** $a=-\tfrac1{120}$; $T=10-5=5\,\text{N}$ — still a tension (positive), although the system is decelerating.

</details>

### Sample Q3 — Crate on a platform being lowered

A crate of mass $15\,\text{kg}$ rests on a platform. The platform has mass $5\,\text{kg}$. It is lowered using a rope. The tension in the rope is $10\,\text{N}$.

**a.** Find the acceleration of the crate. **[2]**

**b.** Find the contact force between the platform and the crate. **[3]**

**Workflow**
1. System (down positive): $200-10=20a$.
2. Crate alone: $150-R=15a$.

<details>
<summary>Worked solution</summary>

**a.** Treat crate and platform as one body of mass $20\,\text{kg}$, taking down as positive. Weight $=20g=200\,\text{N}$ down, tension $10\,\text{N}$ up. $200-10=20a \Rightarrow a=9.5\,\text{m}\,\text{s}^{-2}$ downwards.

**b.** Now look at the crate alone. Its weight $150\,\text{N}$ acts down and the contact force $R$ from the platform acts up. It has the same acceleration: $150-R=15(9.5)=142.5 \Rightarrow R=7.5\,\text{N}$.

</details>

### Sample Q4 — Particles over a pulley, then the string breaks

Particles $P$ and $Q$, of masses $0.6\,\text{kg}$ and $0.4\,\text{kg}$, respectively, are joined by a light inextensible string that passes over a small, smooth, fixed pulley. The particles are held at rest with the string taut and its straight parts vertical. Initially, both particles are $1.45\,\text{m}$ above the ground and $0.25\,\text{m}$ below the pulley. The system is released from rest.

**a.** Find the speed of $P$ when $Q$ reaches the pulley. **[4]**

**b.** The string then breaks and $P$ falls to the ground. Find the time from when the system is released to when $P$ hits the ground. **[4]**

**Workflow**
1. System: $6-4=1.0a$. $Q$ rises $0.25\,\text{m}$: $v^2=2as$, $t_1=v/a$.
2. $P$ is now $1.2\,\text{m}$ up, moving **down** at $v$; free fall: $s=ut+\tfrac12gt^2$.

<details>
<summary>Worked solution</summary>

**a.** $a=2$; $v^2=2(2)(0.25)=1 \Rightarrow v=1\,\text{m}\,\text{s}^{-1}$ ($t_1=0.5\,\text{s}$).

**b.** $1.2=t+5t^2 \Rightarrow 5t^2+t-1.2=0 \Rightarrow t=0.4\,\text{s}$. Total $=0.9\,\text{s}$.

</details>

### Sample Q5 — Smooth slope and hanging particle *(Problem solving)*

Particles $A$ and $B$, each of mass $0.5\,\text{kg}$, are attached to the ends of a light inextensible string. Particle $A$ is held on a smooth slope inclined at $30^\circ$ to the horizontal. The string passes over a small smooth pulley at the top of the slope and particle $B$ hangs vertically below the pulley. Particle $A$ is released and moves up the slope.

Particle $B$ hits the ground after $1.2\,\text{s}$. It then stays on the ground and particle $A$ travels further up the slope. Particle $A$ does not reach the pulley in the subsequent motion.

**a.** Find the acceleration of particle $A$ up the slope. **[3]**

**b.** *(Wording partly cut off in the source screenshot — it asks for a distance travelled by $A$; the natural reading is the total distance $A$ moves up the slope.)*

**Workflow**
1. System: $0.5g-0.5g\sin30^\circ=1.0a$.
2. After $1.2\,\text{s}$: speed and distance.
3. String slack: $A$ decelerates at $g\sin30^\circ$; extra distance $v^2/2a$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{5-2.5}{1}=2.5\,\text{m}\,\text{s}^{-2}$.

**b.** At $1.2\,\text{s}$: $v=3$, $s=1.8\,\text{m}$. Then $\dfrac{9}{2(5)}=0.9\,\text{m}$ more. Total $2.7\,\text{m}$ up the slope.

</details>

### Sample Q6 — Rough table, heavy hanging particle *(Problem solving)*

Particles $A$ and $B$, of masses $0.5\,\text{kg}$ and $2.5\,\text{kg}$, respectively, are attached to the ends of a light inextensible string. Particle $A$ is held on a rough horizontal surface with coefficient of friction $0.2$. The string passes over a small smooth pulley at the edge of the surface, at a distance $5\,\text{m}$ from particle $A$. Particle $B$ hangs vertically below the pulley. Particle $A$ is released and particle $B$ descends $1\,\text{m}$ to reach the ground. When particle $B$ reaches the ground, it stays there. Find the time taken from the start until particle $A$ comes to instantaneous rest. **[8]**

**Workflow**
1. System: $25-0.2(5)=3a$. After $1\,\text{m}$: $v$, $t_1$.
2. $A$ alone: deceleration $\mu g$; $t_2=v/(\mu g)$; check it doesn't pass the pulley.

<details>
<summary>Worked solution</summary>

$a=8$; $v^2=16 \Rightarrow v=4$, $t_1=0.5\,\text{s}$. Then deceleration $2$: $t_2=2\,\text{s}$, distance $4\,\text{m}$ — so $A$ comes to rest exactly at the pulley ($1+4=5\,\text{m}$). Total time $2.5\,\text{s}$.

</details>

### Sample Q7 — Three pulleys *(Modelling, Problem solving)*

A crate of mass $20\,\text{kg}$ is pulled vertically upwards using a rope that passes over a first pulley, under a second pulley and over a third pulley. At the other end of the rope there is a ball of mass $30\,\text{kg}$. Each pulley has mass $m\,\text{kg}$. The first and third pulleys are fixed at the same horizontal level and are $4\,\text{m}$ apart. The second pulley is an equal distance from the first and third pulleys and hangs at a distance $2\,\text{m}$ below them. It is not fixed, but it does not move.

**a.** What modelling assumptions need to be made? Which of these assumptions is unlikely to affect the equilibrium of the second pulley? **[3]**

**b.** Find the value of $m$. **[5]**

**Workflow**
1. Second pulley still, so crate and ball have equal and opposite accelerations; same tension throughout (smooth pulleys).
2. Ball/crate system: $30g-20g=50a$; $T$ from the crate.
3. Second pulley: two rope segments at $45^\circ$ to the vertical (2 m across, 2 m down): $2T\cos45^\circ=mg$.

<details>
<summary>Worked solution</summary>

**a.** Rope light and inextensible; pulleys smooth and small; no air resistance; crate and ball are particles. Treating the crate and ball as particles (their size) does not affect the second pulley's equilibrium.

**b.** $a=2$; $T=20(10+2)=240\,\text{N}$. $2(240)\tfrac{\sqrt2}2=10m \Rightarrow m=24\sqrt2\approx33.9\,\text{kg}$.

</details>

### Sample Q8 — Particle on a table between two pulleys (9709/42/M/J/14 Q7)

A light inextensible string of length $5.28\,\text{m}$ has particles $A$ and $B$, of masses $0.25\,\text{kg}$ and $0.75\,\text{kg}$ respectively, attached to its ends. Another particle, $P$, of mass $0.5\,\text{kg}$, is attached to the mid-point of the string. Two small smooth pulleys $P_1$ and $P_2$ are fixed at opposite ends of a rough horizontal table of length $4\,\text{m}$ and height $1\,\text{m}$. The string passes over $P_1$ and $P_2$ with particle $A$ held at rest vertically below $P_1$, the string taut and $B$ hanging freely below $P_2$. Particle $P$ is in contact with the table halfway between $P_1$ and $P_2$ (see diagram). The coefficient of friction between $P$ and the table is $0.4$. Particle $A$ is released and the system starts to move with constant acceleration of magnitude $a\,\text{m}\,\text{s}^{-2}$. The tension in the part $AP$ of the string is $T_A\,\text{N}$ and the tension in the part $PB$ of the string is $T_B\,\text{N}$.

**a.** Find $T_A$ and $T_B$ in terms of $a$. **[3]**

**b.** Show, by considering the motion of $P$, that $a=2$. **[3]**

**c.** Find the speed of the particles immediately before $B$ reaches the floor. **[2]**

**d.** Find the deceleration of $P$ immediately after $B$ reaches the floor. **[2]**

*Cambridge International AS & A Level Mathematics 9709/42 Paper 4 Q7 June 2014*

**Workflow**
1. $A$ (up): $T_A-2.5=0.25a$. $B$ (down): $7.5-T_B=0.75a$.
2. $P$: $T_B-T_A-0.4(5)=0.5a$.
3. Geometry: each half of the string is $2.64\,\text{m}$; $2\,\text{m}$ lies on the table, so $B$ hangs $0.64\,\text{m}$ below the table top, so $0.36\,\text{m}$ above the floor.
4. After $B$ lands: $PB$ slack; $P$ and $A$ decelerate together.

<details>
<summary>Worked solution</summary>

**a.** $T_A=2.5+0.25a$; $T_B=7.5-0.75a$.

**b.** $(7.5-0.75a)-(2.5+0.25a)-2=0.5a \Rightarrow 3=1.5a \Rightarrow a=2$. ✓

**c.** $v^2=2(2)(0.36)=1.44 \Rightarrow v=1.2\,\text{m}\,\text{s}^{-1}$.

**d.** $P+A$: $-(2+2.5)=0.75a \Rightarrow a=-6$: deceleration $6\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q9 — Does $A$ reach the pulley? *(Proof)*

Particles $A$ and $B$, of masses $0.5\,\text{kg}$ and $2.5\,\text{kg}$, respectively, are attached to the ends of a light inextensible string. Particle $A$ is held on a rough slope. The slope is inclined at $30^\circ$ to the horizontal and the coefficient of friction between the slope and particle $A$ is $0.3$. The string passes over a small smooth pulley at the top of the slope and particle $B$ hangs vertically below the pulley. The length of the slope is $4\,\text{m}$ and the length of the string is $3\,\text{m}$. Particle $B$ is $1\,\text{m}$ above the ground. Particle $A$ is released and moves up the slope. When particle $B$ reaches the ground the string is cut. Show that particle $A$ does not reach the pulley. **[11]**

**Workflow**
1. Geometry: the pulley is $4\sin30^\circ=2\,\text{m}$ above the ground; $B$ is $1\,\text{m}$ up, so $1\,\text{m}$ of string hangs, so $A$ starts $2\,\text{m}$ from the pulley.
2. System: $25-2.5-0.3(5\cos30^\circ)=3a$; $v^2$ after $1\,\text{m}$.
3. After the cut: $A$ decelerates at $g(\sin30^\circ+0.3\cos30^\circ)$; extra distance; compare the total with $2\,\text{m}$.

<details>
<summary>Worked solution</summary>

$F=1.299$; $a=\dfrac{25-2.5-1.299}3=7.067$; $v^2=14.13$.
Deceleration $=7.598$; extra distance $=\dfrac{14.13}{15.20}=0.930\,\text{m}$. Total $1.93\,\text{m}<2\,\text{m}$, so $A$ stops about $7\,\text{cm}$ short of the pulley. ✓

</details>

### Sample Q10 — Rough table: speed of $A$ at the pulley (9709/42/M/J/10 Q6)

Particles $A$ and $B$, of masses $0.2\,\text{kg}$ and $0.45\,\text{kg}$ respectively, are connected by a light inextensible string of length $2.8\,\text{m}$. The string passes over a small smooth pulley at the edge of a rough horizontal surface, which is $2\,\text{m}$ above the floor. Particle $A$ is held in contact with the surface at a distance of $2.1\,\text{m}$ from the pulley and particle $B$ hangs freely (see diagram). The coefficient of friction between $A$ and the surface is $0.3$. Particle $A$ is released and the system begins to move.

**a.** Find the acceleration of the particles and show that the speed of $B$ immediately before it hits the floor is $3.95\,\text{m}\,\text{s}^{-1}$, correct to 3 significant figures. **[7]**

**b.** Given that $B$ remains on the floor, find the speed with which $A$ reaches the pulley. **[4]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q6 June 2010*

**Workflow**
1. Geometry: hanging part $=2.8-2.1=0.7\,\text{m}$, so $B$ is $1.3\,\text{m}$ above the floor.
2. System: $4.5-0.3(2)=0.65a$; $v^2=2a(1.3)$.
3. $A$ alone for the last $0.8\,\text{m}$: deceleration $0.3g$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{3.9}{0.65}=6\,\text{m}\,\text{s}^{-2}$; $v^2=2(6)(1.3)=15.6 \Rightarrow v=3.95\,\text{m}\,\text{s}^{-1}$. ✓

**b.** $v^2=15.6-2(3)(0.8)=10.8 \Rightarrow v\approx3.29\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q11 — String breaks after 0.25 s (9709/41/M/J/15 Q7)

Particles $A$ and $B$, of masses $0.3\,\text{kg}$ and $0.7\,\text{kg}$ respectively, are attached to the ends of a light inextensible string. Particle $A$ is held at rest on a rough horizontal table with the string passing over a smooth pulley fixed at the edge of the table. The coefficient of friction between $A$ and the table is $0.2$. Particle $B$ hangs vertically below the pulley at a height of $0.5\,\text{m}$ above the floor (see diagram). The system is released from rest and $0.25\,\text{s}$ later the string breaks. $A$ does not reach the pulley in the subsequent motion. Find

**a.** the speed of $B$ immediately before it hits the floor, **[9]**

**b.** the total distance travelled by $A$. **[3]**

*Cambridge International AS & A Level Mathematics 9709/41 Paper 4 Q7 June 2015*

**Workflow**
1. System: $7-0.2(3)=1.0a$; after $0.25\,\text{s}$: $v$ and distance.
2. $B$ then falls freely from $0.5-s$ with initial speed $v$.
3. $A$ decelerates at $\mu g$ until rest.

<details>
<summary>Worked solution</summary>

**a.** $a=6.4$; at $0.25\,\text{s}$: $v=1.6$, $s=0.2\,\text{m}$. $B$ falls $0.3\,\text{m}$: $v^2=2.56+2(10)(0.3)=8.56 \Rightarrow v\approx2.93\,\text{m}\,\text{s}^{-1}$.

**b.** $A$: extra $\dfrac{1.6^2}{2(2)}=0.64\,\text{m}$. Total $0.84\,\text{m}$.

</details>

### Sample Q12 — Slope, two pulleys and a box on the ground *(Problem solving)*

A slope is inclined at $30^\circ$ to the horizontal. A small box $A$, of mass $2\,\text{kg}$, is held on the slope. Box $A$ is attached to one end of a light inextensible string. The string passes over a small smooth pulley, $P_1$, fixed at the top of the slope and then passes under a small smooth pulley, $P_2$, fixed near ground level. The other end of the string is attached to a small box $B$, of mass $2\,\text{kg}$, at rest on the ground. The ground is horizontal and the portion of the string between pulley $P_2$ and box $B$ is horizontal (see diagram). The coefficient of friction between box $A$ and the slope is $0.2$ and the coefficient of friction between box $B$ and the ground is $\mu$.

The distance from the bottom of the slope to $A$ is $1\,\text{m}$ and the distance from pulley $P_2$ to $B$ is $0.6\,\text{m}$. Box $A$ is released and the system begins to move. It takes $1\,\text{s}$ for box $B$ to reach pulley $P_2$.

**a.** Find the speed of box $B$ just before it hits the pulley. **[2]**

**b.** Show that the tension in the string is $4.14\,\text{N}$, to 3 significant figures. **[3]**

**c.** Find the value of $\mu$. **[3]**

**d.** When box $B$ hits the pulley, the string breaks. Find the speed of box $A$ just before it reaches the bottom of the slope. **[6]**

**Workflow**
1. $s=0.6$, $t=1$, $u=0$, so $a$, then $v$.
2. $A$ (down the slope): $20\sin30^\circ-0.2(20\cos30^\circ)-T=2a$.
3. $B$: $T-\mu(20)=2a$.
4. After the break: $A$ alone, $a=g(\sin30^\circ-0.2\cos30^\circ)$ over the remaining $0.4\,\text{m}$.

<details>
<summary>Worked solution</summary>

**a.** $0.6=\tfrac12a \Rightarrow a=1.2$; $v=1.2\,\text{m}\,\text{s}^{-1}$.

**b.** $T=10-3.464-2.4=4.136\approx4.14\,\text{N}$. ✓

**c.** $4.136-20\mu=2.4 \Rightarrow \mu\approx0.0868$.

**d.** $a=10(0.5-0.1732)=3.268$; $v^2=1.44+2(3.268)(0.4)=4.054 \Rightarrow v\approx2.01\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q13 — (repeat of Q11 in the source)

The source screenshot for Question 13 prints exactly the same question as Q11 (9709/41/M/J/15 Q7: $A$ $0.3\,\text{kg}$ on a table with $\mu=0.2$, $B$ $0.7\,\text{kg}$ hanging $0.5\,\text{m}$ above the floor, string breaks after $0.25\,\text{s}$). Use it as a **timed re-attempt**: cover Q11's solution and aim to finish both parts in under 9 minutes.

**Workflow** — as Q11.

<details>
<summary>Answers</summary>

**a.** $\approx2.93\,\text{m}\,\text{s}^{-1}$. **b.** $0.84\,\text{m}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days** and **+7 days**. Each time, re-do Q3, Q5, Q7 and Q8 cold, without looking at the solutions. They cover:

- Friction in a connected system.
- Spotting a thrust.
- The full slope-and-pulley question.

These are often the hardest questions on Paper 4.

## Further reading / real past-paper practice

- [Examplicity — Newton's laws and connected particles (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/newton-s-laws-and-connected-particles) — diagram-led summary of the string, system-selection and rod sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 5 of 9 in Mechanics (Paper 4).** Next up: **Chapter 6 — General motion in a straight line**.
