# Chapter 8 — Work and energy

**Paper:** Mechanics (9709/4) · **Coursebook chapter 8** (of 9) · **Cambridge 9709 syllabus reference:** the work and energy part of 4.5 Energy, work and power. It covers work done by a constant force, gravitational potential energy, kinetic energy, and the work–energy principle and conservation of energy. *(Power is in [Chapter 9](09-The-Work-Energy-Principle-and-Power.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.5) | Covered in |
|---|---|
| Work done by a constant force, $W=Fd\cos\theta$ | Step 1 |
| Gravitational potential energy and kinetic energy formulae | Step 2 |
| Change in energy $=$ work done by external forces; conservation of energy, including non-linear motion | Step 3 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Work done by a constant force $F$ moving a body a distance $d$, with angle $\theta$ between the force and the motion | $W=Fd\cos\theta$. Same direction ($\theta=0°$): $W=Fd$. At right angles ($\theta=90°$): $W=0$. Opposite ($\theta=180°$): $W=-Fd$. |
| Gravitational potential energy (height $h$ above a chosen base level) | $\text{GPE}=mgh$ |
| Kinetic energy | $\text{KE}=\tfrac12mv^2$ |
| Work–energy principle | Total work done by all the forces $=$ change in KE |
| No friction or resistance doing work | $\text{KE}+\text{GPE}$ stays the same, even on a curved smooth path |
| With friction or resistance | Starting energy $=$ final energy $+$ work done against the resistance |

---

## Why this matters

Energy gives you a second way to solve many motion problems, often faster than $F=ma$ and SUVAT. It links back to earlier chapters: multiply [Chapter 1](01-Velocity-and-Acceleration.md)'s $v^2=u^2+2as$ by $\tfrac12m$ and you get the work–energy principle.

**Links to other chapters:**
- **Chapter 1:** $\tfrac12mv^2-\tfrac12mu^2=(ma)s=Fs$ for a constant force. That is "work done = change in kinetic energy".
- **Chapter 3:** a force at right angles to the motion, like a normal reaction, does **no** work, because $\cos90°=0$. This is why energy is conserved on a smooth curved slide.
- **Chapter 9:** adds power, $P=Fv$, for problems such as a car climbing a hill.

**Key words in this chapter:**

| Word | What it means |
|---|---|
| **Work done** | Force times distance moved in the direction of the force, in joules (J). |
| **Joule (J)** | The unit of work and energy. |
| **Kinetic energy (KE)** | Energy an object has because it is moving: $\tfrac12mv^2$. |
| **Gravitational potential energy (GPE)** | Energy an object has because of its height: $mgh$. |
| **Conservation of energy** | With no resistance, the total of KE and GPE stays the same. |
| **Work against resistance** | Energy lost (usually as heat) when friction or resistance acts. |
| **Mechanical energy** | KE and GPE added together. |

---

## Concept breakdown — smallest step first

### Step 1 — Work done by a constant force

**Work** is done when a force moves something. If a constant force $F$ moves a body a distance $d$, and $\theta$ is the angle between the force and the direction of motion:
$$W=Fd\cos\theta$$
Work is measured in joules (J). Three cases to know:
- **Same direction** ($\theta=0°$): $W=Fd$. The force helps the motion, so the work is positive.
- **At right angles** ($\theta=90°$): $W=0$. A force can act the whole time and still do no work, for example the normal reaction on a particle sliding along a floor.
- **Opposite direction** ($\theta=180°$): $W=-Fd$. The force works against the motion. Friction and air resistance always do this.

<figure class="graph" id="fig-m8-work-angle">
<svg viewBox="0 0 520 410" width="100%" role="img" aria-label="A 50 N force at an angle above the horizontal pulling a body 6 m along the horizontal, drawn at 10 N per unit: its horizontal part of 40 N along the displacement, and its vertical part of 30 N at right angles to it.">
<g class="panel" data-frame="-1 9 -2.5 5 50 40 400 300">
<path class="dim" d="M90 288L330 288"/>
<path class="dim" d="M90 280L90 296"/>
<path class="dim" d="M330 280L330 296"/>
<path class="guide-arrow" d="M90 240L250 120"/>
<path class="guide-arrow-head" d="M250 120L245.5 127.8L241.3 122.2Z"/>
<path class="guide-arrow" d="M90 240L250 240"/>
<path class="guide-arrow-head" d="M250 240L241.7 243.5L241.7 236.5Z"/>
<path class="guide" d="M250 240L250 120"/>
<circle class="point-key" data-id="start" cx="90" cy="240" r="4.6"/>
<text class="label label-sm label-work" x="210" y="306" text-anchor="middle">d = 6 m (the displacement)</text>
<text class="label label-sm" x="164" y="166" text-anchor="end">F = 50 N</text>
<text class="label label-sm" x="170" y="258" text-anchor="middle">F cos θ = 40 N does the work</text>
<text class="label label-sm" x="258" y="184" text-anchor="start">F sin θ = 30 N: no work</text>
<text class="label label-sm label-work" x="250" y="364" text-anchor="middle">W = 40 × 6 = 240 J</text>
</g>
</svg>
<figcaption><strong>Only the part of the force along the motion does work.</strong> W = Fd cos θ = 50 × 6 × 0.8 = 240 J. The perpendicular part (30 N) does no work, so it does not change the kinetic energy; it only lightens the load on the surface.</figcaption>
</figure>

<figure class="graph" id="fig-m8-force-distance">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A force–distance graph: a constant 20 N for the first 4 m and then a straight line down to 0 at 8 m. The shaded area under it, a rectangle of 80 plus a triangle of 40, is the total work, 120 J.">
<g class="panel" data-frame="-1 10 -4 28 60 40 440 300">
<polygon class="shade" points="100.0,302.5 100.0,115.0 260.0,115.0 260.0,302.5"/>
<polygon class="shade-2" points="260.0,302.5 260.0,115.0 420.0,302.5"/>
<path class="axis" d="M60 302.5H500"/>
<path class="axis" d="M100 340V40"/>
<path class="axis-head" d="M507 302.5L497 298L497 307Z"/>
<path class="axis-head" d="M100 33L95.5 43L104.5 43Z"/>
<text class="label label-sm" x="504" y="322.5" text-anchor="end">x (m)</text>
<text class="label label-sm" x="110" y="44">F (N)</text>
<path class="tick" d="M260 299V306"/>
<text class="tick-num" x="260" y="320.5" text-anchor="middle">4</text>
<path class="tick" d="M420 299V306"/>
<text class="tick-num" x="420" y="320.5" text-anchor="middle">8</text>
<path class="tick" d="M96.5 115H103.5"/>
<text class="tick-num" x="89" y="119" text-anchor="end">20</text>
<text class="tick-num" x="92" y="319.5" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:0,20" d="M100 115L100.7 115L101.3 115L102 115L102.7 115L103.3 115L104 115L104.7 115L105.3 115L106 115L106.7 115L107.3 115L108 115L108.7 115L109.3 115L110 115L110.7 115L111.3 115L112 115L112.7 115L113.3 115L114 115L114.7 115L115.3 115L116 115L116.7 115L117.3 115L118 115L118.7 115L119.3 115L120 115L120.7 115L121.3 115L122 115L122.7 115L123.3 115L124 115L124.7 115L125.3 115L126 115L126.7 115L127.3 115L128 115L128.7 115L129.3 115L130 115L130.7 115L131.3 115L132 115L132.7 115L133.3 115L134 115L134.7 115L135.3 115L136 115L136.7 115L137.3 115L138 115L138.7 115L139.3 115L140 115L140.7 115L141.3 115L142 115L142.7 115L143.3 115L144 115L144.7 115L145.3 115L146 115L146.7 115L147.3 115L148 115L148.7 115L149.3 115L150 115L150.7 115L151.3 115L152 115L152.7 115L153.3 115L154 115L154.7 115L155.3 115L156 115L156.7 115L157.3 115L158 115L158.7 115L159.3 115L160 115L160.7 115L161.3 115L162 115L162.7 115L163.3 115L164 115L164.7 115L165.3 115L166 115L166.7 115L167.3 115L168 115L168.7 115L169.3 115L170 115L170.7 115L171.3 115L172 115L172.7 115L173.3 115L174 115L174.7 115L175.3 115L176 115L176.7 115L177.3 115L178 115L178.7 115L179.3 115L180 115L180.7 115L181.3 115L182 115L182.7 115L183.3 115L184 115L184.7 115L185.3 115L186 115L186.7 115L187.3 115L188 115L188.7 115L189.3 115L190 115L190.7 115L191.3 115L192 115L192.7 115L193.3 115L194 115L194.7 115L195.3 115L196 115L196.7 115L197.3 115L198 115L198.7 115L199.3 115L200 115L200.7 115L201.3 115L202 115L202.7 115L203.3 115L204 115L204.7 115L205.3 115L206 115L206.7 115L207.3 115L208 115L208.7 115L209.3 115L210 115L210.7 115L211.3 115L212 115L212.7 115L213.3 115L214 115L214.7 115L215.3 115L216 115L216.7 115L217.3 115L218 115L218.7 115L219.3 115L220 115L220.7 115L221.3 115L222 115L222.7 115L223.3 115L224 115L224.7 115L225.3 115L226 115L226.7 115L227.3 115L228 115L228.7 115L229.3 115L230 115L230.7 115L231.3 115L232 115L232.7 115L233.3 115L234 115L234.7 115L235.3 115L236 115L236.7 115L237.3 115L238 115L238.7 115L239.3 115L240 115L240.7 115L241.3 115L242 115L242.7 115L243.3 115L244 115L244.7 115L245.3 115L246 115L246.7 115L247.3 115L248 115L248.7 115L249.3 115L250 115L250.7 115L251.3 115L252 115L252.7 115L253.3 115L254 115L254.7 115L255.3 115L256 115L256.7 115L257.3 115L258 115L258.7 115L259.3 115L260 115"/>
<path class="curve-2" data-fn="line:-5,40" d="M260 115L260.7 115.8L261.3 116.6L262 117.3L262.7 118.1L263.3 118.9L264 119.7L264.7 120.5L265.3 121.3L266 122L266.7 122.8L267.3 123.6L268 124.4L268.7 125.2L269.3 125.9L270 126.7L270.7 127.5L271.3 128.3L272 129.1L272.7 129.8L273.3 130.6L274 131.4L274.7 132.2L275.3 133L276 133.8L276.7 134.5L277.3 135.3L278 136.1L278.7 136.9L279.3 137.7L280 138.4L280.7 139.2L281.3 140L282 140.8L282.7 141.6L283.3 142.3L284 143.1L284.7 143.9L285.3 144.7L286 145.5L286.7 146.3L287.3 147L288 147.8L288.7 148.6L289.3 149.4L290 150.2L290.7 150.9L291.3 151.7L292 152.5L292.7 153.3L293.3 154.1L294 154.8L294.7 155.6L295.3 156.4L296 157.2L296.7 158L297.3 158.8L298 159.5L298.7 160.3L299.3 161.1L300 161.9L300.7 162.7L301.3 163.4L302 164.2L302.7 165L303.3 165.8L304 166.6L304.7 167.3L305.3 168.1L306 168.9L306.7 169.7L307.3 170.5L308 171.2L308.7 172L309.3 172.8L310 173.6L310.7 174.4L311.3 175.2L312 175.9L312.7 176.7L313.3 177.5L314 178.3L314.7 179.1L315.3 179.8L316 180.6L316.7 181.4L317.3 182.2L318 183L318.7 183.8L319.3 184.5L320 185.3L320.7 186.1L321.3 186.9L322 187.7L322.7 188.4L323.3 189.2L324 190L324.7 190.8L325.3 191.6L326 192.3L326.7 193.1L327.3 193.9L328 194.7L328.7 195.5L329.3 196.2L330 197L330.7 197.8L331.3 198.6L332 199.4L332.7 200.2L333.3 200.9L334 201.7L334.7 202.5L335.3 203.3L336 204.1L336.7 204.8L337.3 205.6L338 206.4L338.7 207.2L339.3 208L340 208.8L340.7 209.5L341.3 210.3L342 211.1L342.7 211.9L343.3 212.7L344 213.4L344.7 214.2L345.3 215L346 215.8L346.7 216.6L347.3 217.3L348 218.1L348.7 218.9L349.3 219.7L350 220.5L350.7 221.2L351.3 222L352 222.8L352.7 223.6L353.3 224.4L354 225.2L354.7 225.9L355.3 226.7L356 227.5L356.7 228.3L357.3 229.1L358 229.8L358.7 230.6L359.3 231.4L360 232.2L360.7 233L361.3 233.7L362 234.5L362.7 235.3L363.3 236.1L364 236.9L364.7 237.7L365.3 238.4L366 239.2L366.7 240L367.3 240.8L368 241.6L368.7 242.3L369.3 243.1L370 243.9L370.7 244.7L371.3 245.5L372 246.2L372.7 247L373.3 247.8L374 248.6L374.7 249.4L375.3 250.2L376 250.9L376.7 251.7L377.3 252.5L378 253.3L378.7 254.1L379.3 254.8L380 255.6L380.7 256.4L381.3 257.2L382 258L382.7 258.7L383.3 259.5L384 260.3L384.7 261.1L385.3 261.9L386 262.7L386.7 263.4L387.3 264.2L388 265L388.7 265.8L389.3 266.6L390 267.3L390.7 268.1L391.3 268.9L392 269.7L392.7 270.5L393.3 271.3L394 272L394.7 272.8L395.3 273.6L396 274.4L396.7 275.2L397.3 275.9L398 276.7L398.7 277.5L399.3 278.3L400 279.1L400.7 279.8L401.3 280.6L402 281.4L402.7 282.2L403.3 283L404 283.8L404.7 284.5L405.3 285.3L406 286.1L406.7 286.9L407.3 287.7L408 288.4L408.7 289.2L409.3 290L410 290.8L410.7 291.6L411.3 292.3L412 293.1L412.7 293.9L413.3 294.7L414 295.5L414.7 296.2L415.3 297L416 297.8L416.7 298.6L417.3 299.4L418 300.2L418.7 300.9L419.3 301.7L420 302.5"/>
<circle class="point-key" data-id="corner" cx="260" cy="115" r="4.6"/>
<circle class="point" data-id="end" cx="420" cy="302.5" r="4.6"/>
<text class="label label-sm label-work" x="180" y="208.8" text-anchor="middle">20 × 4 = 80 J</text>
<text class="label label-sm" x="324" y="255.6" text-anchor="start">½ × 4 × 20 = 40 J</text>
</g>
</svg>
<figcaption><strong>Work = area under the force–distance graph.</strong> A constant force gives a rectangle (Fd). A force that varies with distance gives whatever area lies under the graph: 80 + 40 = 120 J. This is also ∫F dx.</figcaption>
</figure>

### Step 2 — Gravitational potential energy and kinetic energy

**Gravitational potential energy (GPE)** is energy stored because of height. For a mass $m$ at height $h$ above a chosen base level:
$$\text{GPE}=mgh$$
Here $h$ is the **vertical** height. On a slope of length $d$ and angle $\theta$, the height is $d\sin\theta$.

**Kinetic energy (KE)** is energy of movement. For a mass $m$ moving at speed $v$:
$$\text{KE}=\tfrac12mv^2$$
KE is never negative, but the **change** in KE is negative when the body slows down.

### Step 3 — Work–energy relationship, and conservation of energy

**The key idea:** the total work done by all the forces on a body equals its change in kinetic energy:
$$\text{total work done}=\tfrac12mv^2-\tfrac12mu^2$$

It is usually easier to deal with gravity through GPE. Then:
$$\text{gain in KE}=\text{loss in GPE}+\text{work done by any driving force}-\text{work done against resistance}$$

**Conservation of energy:** if no driving force and no resistance does work, then
$$\text{KE}+\text{GPE}=\text{constant}$$
This is true even on a **curved** path. On a smooth curved slide, the normal reaction is always at right angles to the motion, so it does no work. Only the change in height matters, not the shape of the slide.

If friction or resistance acts, some energy turns into heat and sound, so KE $+$ GPE is **not** conserved. Instead:
$$\text{starting KE}+\text{GPE}=\text{final KE}+\text{GPE}+\text{work done against resistance}$$

<figure class="graph" id="fig-m8-slide">
<svg viewBox="0 0 500 400" width="100%" role="img" aria-label="A smooth curved slide, a parabola falling from a release point at height 5 m to its lowest point at ground level. A point partway down is marked at height 3.2 m.">
<g class="panel" data-frame="-1 7 -1 6 60 40 400 300">
<path class="axis" d="M60 297.1H460"/>
<path class="axis" d="M110 340V40"/>
<path class="axis-head" d="M467 297.1L457 292.6L457 301.6Z"/>
<path class="axis-head" d="M110 33L105.5 43L114.5 43Z"/>
<text class="label label-sm" x="464" y="317.1" text-anchor="end">x</text>
<text class="label label-sm" x="120" y="44">y</text>
<path class="tick" d="M106.5 82.9H113.5"/>
<text class="tick-num" x="99" y="86.9" text-anchor="end">5</text>
<text class="tick-num" x="102" y="314.1" text-anchor="end">0</text>
<path class="curve" data-fn="poly:0.2,-2,5" d="M110 82.9Q235 297.1 360 297.1"/>
<path class="guide" d="M110 82.9L360 82.9"/>
<path class="guide" d="M160 160L160 297.1"/>
<path class="guide" d="M360 297.1L360 318.6"/>
<circle class="point-key" data-id="release" cx="110" cy="82.9" r="4.6"/>
<circle class="point" data-id="mid" cx="160" cy="160" r="4.6"/>
<circle class="point-key" data-id="bottom" cx="360" cy="297.1" r="4.6"/>
<text class="label label-sm" x="120" y="72.9" text-anchor="start">released from rest, h = 5 m</text>
<text class="label label-sm" x="170" y="164" text-anchor="start">h = 3.2 m</text>
<text class="label label-sm label-work" x="368" y="285.1" text-anchor="start">bottom: v = 10 m/s</text>
</g>
</svg>
<figcaption><strong>On a smooth curve only the height matters.</strong> The normal reaction is always perpendicular to the motion, so it does no work: KE gained = PE lost = mg × (5 − h). At the bottom, ½mv² = mg(5), so v² = 2 × 10 × 5 = 100, v = 10 m/s whatever the shape of the slide.</figcaption>
</figure>

<figure class="graph" id="fig-m8-energy-bars">
<svg viewBox="0 0 560 420" width="100%" role="img" aria-label="A bar chart for a 2 kg ball released from rest at a height of 5 m on a smooth slide. At 5 m the potential energy is 100 J (blue); at 2 m it is 40 J (blue) and the kinetic energy 60 J (orange); at the bottom it is all kinetic, 100 J (orange). The total stays at 100 J.">
<g class="panel" data-frame="0 9 -12 125 60 40 440 300">
<polygon class="shade" points="108.9,313.7 108.9,94.7 157.8,94.7 157.8,313.7"/>
<polygon class="shade" points="231.1,313.7 231.1,226.1 280.0,226.1 280.0,313.7"/>
<polygon class="shade-2" points="284.9,313.7 284.9,182.3 333.8,182.3 333.8,313.7"/>
<polygon class="shade-2" points="402.2,313.7 402.2,94.7 451.1,94.7 451.1,313.7"/>
<path class="axis" d="M60 313.7H500"/>
<path class="axis" d="M60 340V40"/>
<path class="axis-head" d="M507 313.7L497 309.2L497 318.2Z"/>
<path class="axis-head" d="M60 33L55.5 43L64.5 43Z"/>
<text class="label label-sm" x="504" y="333.7" text-anchor="end"></text>
<text class="label label-sm" x="70" y="44">energy (J)</text>
<path class="tick" d="M56.5 226.1H63.5"/>
<text class="tick-num" x="49" y="230.1" text-anchor="end">40</text>
<path class="tick" d="M56.5 182.3H63.5"/>
<text class="tick-num" x="49" y="186.3" text-anchor="end">60</text>
<path class="tick" d="M56.5 94.7H63.5"/>
<text class="tick-num" x="49" y="98.7" text-anchor="end">100</text>
<path class="guide" d="M60 94.7L500 94.7"/>
<circle class="point" data-id="top" cx="133.3" cy="94.7" r="4.6"/>
<circle class="point" data-id="mid-gpe" cx="255.6" cy="226.1" r="4.6"/>
<circle class="point" data-id="mid-ke" cx="309.3" cy="182.3" r="4.6"/>
<circle class="point" data-id="bottom" cx="426.7" cy="94.7" r="4.6"/>
<text class="label label-sm" x="133.3" y="331.7" text-anchor="middle">h = 5: all GPE</text>
<text class="label label-sm" x="294.7" y="331.7" text-anchor="middle">h = 2: GPE 40 + KE 60</text>
<text class="label label-sm" x="426.7" y="331.7" text-anchor="middle">h = 0: all KE</text>
<text class="label label-sm label-work" x="500" y="86.7" text-anchor="end">total 100 J</text>
</g>
</svg>
<figcaption><strong>KE + GPE is constant when only gravity and smooth contact act.</strong> mg × 5 = 100 J. At h = 2: GPE = 2 × 10 × 2 = 40 J, so KE = 60 J and v = √60. At h = 0: KE = 100 J, v = 10 m/s. Energy changes form but the total does not change.</figcaption>
</figure>

**Work done by a force that varies with distance.** If the force changes along the line, the work is the area under the force–distance graph (or $\int F\,dx$). A force of $20$ N over the first $4$ m, falling steadily to $0$ at $8$ m, does $20\times4+\tfrac12\times4\times20=120$ J. Split the graph into rectangles and triangles, as with a velocity–time graph.

**Smooth curved paths.** On a smooth curved path, the normal reaction is always at right angles to the motion. So it does no work, and only the change in height matters. Example: a $2$ kg ball is released from rest at a height of $5$ m. From $\tfrac12mv^2=mgh$, $v=\sqrt{2gh}=10$ m/s at the bottom, whatever the shape of the path. At a height of $2$ m, it has $40$ J of GPE and $60$ J of KE, so $v=\sqrt{60}$.

**Friction, lost energy and turning round.** Work out each part of the journey separately. The work done *against* friction is $F\times(\text{distance along the path})$. This energy is lost as heat on **every** part, even after the object turns round. Example: a $4$ kg block is sent up a rough slope ($\sin\theta=0.6$, $\mu=0.5$) at $10$ m/s.
- Going up a distance $d$: $200=4\times10\times0.6d+16d$, so $d=5$ m. At the top, $120$ J is GPE and $80$ J has become heat.
- Sliding back down the same $5$ m: KE $=120-80=40$ J, so $v=\sqrt{20}$ m/s.
- Check that it really slides back: $\tan\theta=0.75>\mu=0.5$.

**Work done by each force on a slope.** A block moves $5$ m up a slope and rises $3$ m.
- The pull ($60$ N, along the slope) does $+300$ J.
- The weight does $-40\times3=-120$ J.
- Friction does $-16\times5=-80$ J.
- The normal reaction does $0$.

The total, $+100$ J, is the change in KE. Always use the vertical height for gravity. Use the distance along the path for friction and the pull.

**Energy of a connected system.** When particles are joined by a tight string, put both particles in one equation. The tension does $+Td$ on one and $-Td$ on the other, so it cancels out. Example: $A$ ($1$ kg) is on a smooth table. It is joined over a pulley to $B$ ($3$ kg), which hangs. They start from rest, and $B$ falls $h$. Then $3\times10\times h=\tfrac12(1+3)v^2$, so $v^2=15h$. At $h=0.6$, $v=3$ m/s.

<figure class="graph" id="fig-m8-incline-work">
<svg viewBox="0 0 500 440" width="100%" role="img" aria-label="A 4 kg block on a rough slope being pulled up it by a 60 N force parallel to the slope, with its 40 N weight, the 32 N normal reaction and 16 N friction down the slope, drawn at 10 N per unit. Each arrow is labelled with the work it does over a 5 m move up the slope.">
<g class="panel" data-frame="-1 13 -2 10 50 40 392 336">
<path class="axis" d="M50 320H442"/>
<path class="axis" d="M78 376V40"/>
<path class="axis-head" d="M449 320L439 315.5L439 324.5Z"/>
<path class="axis-head" d="M78 33L73.5 43L82.5 43Z"/>
<text class="label label-sm" x="446" y="340" text-anchor="end">x</text>
<text class="label label-sm" x="88" y="44">y</text>
<text class="tick-num" x="70" y="337" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M78 320L79.4 318.9L80.8 317.9L82.2 316.8L83.6 315.8L85 314.8L86.4 313.7L87.8 312.7L89.2 311.6L90.6 310.6L92 309.5L93.4 308.4L94.8 307.4L96.2 306.3L97.6 305.3L99 304.2L100.4 303.2L101.8 302.2L103.2 301.1L104.6 300.1L106 299L107.4 297.9L108.8 296.9L110.2 295.8L111.6 294.8L113 293.8L114.4 292.7L115.8 291.7L117.2 290.6L118.6 289.5L120 288.5L121.4 287.4L122.8 286.4L124.2 285.3L125.6 284.3L127 283.2L128.4 282.2L129.8 281.2L131.2 280.1L132.6 279L134 278L135.4 276.9L136.8 275.9L138.2 274.8L139.6 273.8L141 272.8L142.4 271.7L143.8 270.7L145.2 269.6L146.6 268.5L148 267.5L149.4 266.4L150.8 265.4L152.2 264.3L153.6 263.3L155 262.2L156.4 261.2L157.8 260.1L159.2 259.1L160.6 258L162 257L163.4 255.9L164.8 254.9L166.2 253.8L167.6 252.8L169 251.8L170.4 250.7L171.8 249.6L173.2 248.6L174.6 247.5L176 246.5L177.4 245.4L178.8 244.4L180.2 243.3L181.6 242.3L183 241.2L184.4 240.2L185.8 239.1L187.2 238.1L188.6 237L190 236L191.4 234.9L192.8 233.9L194.2 232.8L195.6 231.8L197 230.8L198.4 229.7L199.8 228.7L201.2 227.6L202.6 226.5L204 225.5L205.4 224.4L206.8 223.4L208.2 222.3L209.6 221.3L211 220.2L212.4 219.2L213.8 218.2L215.2 217.1L216.6 216L218 215L219.4 213.9L220.8 212.9L222.2 211.8L223.6 210.8L225 209.8L226.4 208.7L227.8 207.7L229.2 206.6L230.6 205.5L232 204.5L233.4 203.5L234.8 202.4L236.2 201.3L237.6 200.3L239 199.2L240.4 198.2L241.8 197.2L243.2 196.1L244.6 195L246 194L247.4 193L248.8 191.9L250.2 190.8L251.6 189.8L253 188.8L254.4 187.7L255.8 186.7L257.2 185.6L258.6 184.5L260 183.5L261.4 182.5L262.8 181.4L264.2 180.3L265.6 179.3L267 178.2L268.4 177.2L269.8 176.2L271.2 175.1L272.6 174L274 173L275.4 172L276.8 170.9L278.2 169.8L279.6 168.8L281 167.8L282.4 166.7L283.8 165.7L285.2 164.6L286.6 163.5L288 162.5L289.4 161.5L290.8 160.4L292.2 159.3L293.6 158.3L295 157.2L296.4 156.2L297.8 155.2L299.2 154.1L300.6 153L302 152L303.4 150.9L304.8 149.9L306.2 148.8L307.6 147.8L309 146.8L310.4 145.7L311.8 144.7L313.2 143.6L314.6 142.6L316 141.5L317.4 140.4L318.8 139.4L320.2 138.3L321.6 137.3L323 136.2L324.4 135.2L325.8 134.2L327.2 133.1L328.6 132.1L330 131L331.4 129.9L332.8 128.9L334.2 127.8L335.6 126.8L337 125.8L338.4 124.7L339.8 123.7L341.2 122.6L342.6 121.6L344 120.5L345.4 119.4L346.8 118.4L348.2 117.3L349.6 116.3L351 115.2L352.4 114.2L353.8 113.2L355.2 112.1L356.6 111.1L358 110L359.4 108.9L360.8 107.9L362.2 106.8L363.6 105.8L365 104.8L366.4 103.7L367.8 102.7L369.2 101.6L370.6 100.6L372 99.5L373.4 98.4L374.8 97.4L376.2 96.3L377.6 95.3L379 94.2L380.4 93.2L381.8 92.2L383.2 91.1L384.6 90.1L386 89L387.4 87.9L388.8 86.9L390.2 85.8L391.6 84.8L393 83.8L394.4 82.7L395.8 81.7L397.2 80.6L398.6 79.6L400 78.5L401.4 77.4L402.8 76.4L404.2 75.3L405.6 74.3L407 73.2L408.4 72.2L409.8 71.2L411.2 70.1L412.6 69.1L414 68"/>
<path class="guide" d="M414 68L414 320"/>
<path class="guide" d="M78 320L414 320"/>
<path class="guide-arrow" d="M218 215L352.4 114.2"/>
<path class="guide-arrow-head" d="M352.4 114.2L347.9 122L343.7 116.4Z"/>
<path class="guide-arrow" d="M218 215L182.2 241.9"/>
<path class="guide-arrow-head" d="M182.2 241.9L186.7 234.1L190.9 239.7Z"/>
<path class="guide-arrow" d="M218 215L218 327"/>
<path class="guide-arrow-head" d="M218 327L214.5 318.7L221.5 318.7Z"/>
<path class="guide-arrow" d="M218 215L164.2 143.3"/>
<path class="guide-arrow-head" d="M164.2 143.3L172 147.8L166.4 152.1Z"/>
<circle class="point-key" data-id="block" cx="218" cy="215" r="4.6"/>
<text class="label label-sm label-work" x="348.4" y="106.2" text-anchor="end">P = 60 N: +300 J</text>
<text class="label label-sm" x="176.2" y="271.9" text-anchor="end">friction 16 N: −80 J</text>
<text class="label label-sm" x="226" y="331" text-anchor="start">W = 40 N: −120 J</text>
<text class="label label-sm" x="158.2" y="139.3" text-anchor="end">R = 32 N: 0 J</text>
<text class="label label-sm label-work" x="246" y="400" text-anchor="middle">net work = 300 − 120 − 80 = 100 J = change in KE</text>
</g>
</svg>
<figcaption><strong>Add up the work of every force.</strong> Over 5 m up the slope (rise 3 m): pull +60 × 5 = +300 J; gravity −40 × 3 = −120 J; friction −16 × 5 = −80 J; normal reaction 0 (perpendicular). Total = +100 J, which equals the gain in kinetic energy.</figcaption>
</figure>

<figure class="graph" id="fig-m8-friction-turn">
<svg viewBox="0 0 560 420" width="100%" role="img" aria-label="A bar chart of energy for a 4 kg block projected up a rough slope at 10 m/s. At the start it is all kinetic energy, 200 J. At the highest point, 5 m up the slope, it has 120 J of potential energy and 80 J has become heat. Back at the start it has only 40 J of kinetic energy, the other 160 J having become heat.">
<g class="panel" data-frame="0 9 -20 225 60 40 440 300">
<polygon class="shade" points="108.9,315.5 108.9,70.6 157.8,70.6 157.8,315.5"/>
<polygon class="shade-2" points="231.1,315.5 231.1,217.6 280.0,217.6 280.0,315.5"/>
<polygon class="shade" points="231.1,217.6 231.1,70.6 280.0,70.6 280.0,217.6"/>
<polygon class="shade" points="353.3,315.5 353.3,266.5 402.2,266.5 402.2,315.5"/>
<polygon class="shade-2" points="353.3,266.5 353.3,70.6 402.2,70.6 402.2,266.5"/>
<path class="axis" d="M60 315.5H500"/>
<path class="axis" d="M60 340V40"/>
<path class="axis-head" d="M507 315.5L497 311L497 320Z"/>
<path class="axis-head" d="M60 33L55.5 43L64.5 43Z"/>
<text class="label label-sm" x="504" y="335.5" text-anchor="end"></text>
<text class="label label-sm" x="70" y="44">energy (J)</text>
<path class="tick" d="M56.5 266.5H63.5"/>
<text class="tick-num" x="49" y="270.5" text-anchor="end">40</text>
<path class="tick" d="M56.5 217.6H63.5"/>
<text class="tick-num" x="49" y="221.6" text-anchor="end">80</text>
<path class="tick" d="M56.5 168.6H63.5"/>
<text class="tick-num" x="49" y="172.6" text-anchor="end">120</text>
<path class="tick" d="M56.5 70.6H63.5"/>
<text class="tick-num" x="49" y="74.6" text-anchor="end">200</text>
<path class="guide" d="M60 70.6L500 70.6"/>
<circle class="point" data-id="start" cx="133.3" cy="70.6" r="4.6"/>
<circle class="point" data-id="top" cx="255.6" cy="70.6" r="4.6"/>
<circle class="point" data-id="back" cx="377.8" cy="70.6" r="4.6"/>
<text class="label label-sm" x="133.3" y="193.1" text-anchor="middle">KE 200</text>
<text class="label label-sm" x="255.6" y="266.5" text-anchor="middle">heat 80</text>
<text class="label label-sm" x="255.6" y="144.1" text-anchor="middle">GPE 120</text>
<text class="label label-sm" x="377.8" y="285" text-anchor="middle">KE 40</text>
<text class="label label-sm" x="377.8" y="168.6" text-anchor="middle">heat 160</text>
<text class="label label-sm" x="133.3" y="333.5" text-anchor="middle">projected up</text>
<text class="label label-sm" x="255.6" y="333.5" text-anchor="middle">highest point</text>
<text class="label label-sm" x="377.8" y="333.5" text-anchor="middle">back at start</text>
</g>
</svg>
<figcaption><strong>Friction always takes energy, going up and coming down.</strong> Up 5 m: friction μR = 0.5 × 32 = 16 N does 16 × 5 = 80 J of work against the motion; PE gained = 4 × 10 × 3 = 120 J; 200 = 120 + 80 ✓. The same 80 J is lost on the way back, so the KE on return is 120 − 80 = 40 J, v = √20 m/s. The block slides back only because tan θ = 0.75 &gt; μ = 0.5.</figcaption>
</figure>

<figure class="graph" id="fig-m8-connected">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A graph of v squared against the distance h fallen by the hanging 3 kg particle, for a 1 kg particle on a smooth table joined to it by a string over a pulley, released from rest. It is the straight line v squared equals 15h, passing through (0.6, 9), (1.2, 18) and (2.4, 36).">
<g class="panel" data-frame="-0.2 3 -4 45 60 40 440 300">
<path class="axis" d="M60 315.5H500"/>
<path class="axis" d="M87.5 340V40"/>
<path class="axis-head" d="M507 315.5L497 311L497 320Z"/>
<path class="axis-head" d="M87.5 33L83 43L92 43Z"/>
<text class="label label-sm" x="504" y="335.5" text-anchor="end">h (m)</text>
<text class="label label-sm" x="97.5" y="44">v² (m² s⁻²)</text>
<path class="tick" d="M170 312V319"/>
<text class="tick-num" x="170" y="333.5" text-anchor="middle">0.6</text>
<path class="tick" d="M252.5 312V319"/>
<text class="tick-num" x="252.5" y="333.5" text-anchor="middle">1.2</text>
<path class="tick" d="M417.5 312V319"/>
<text class="tick-num" x="417.5" y="333.5" text-anchor="middle">2.4</text>
<path class="tick" d="M84 260.4H91"/>
<text class="tick-num" x="76.5" y="264.4" text-anchor="end">9</text>
<path class="tick" d="M84 205.3H91"/>
<text class="tick-num" x="76.5" y="209.3" text-anchor="end">18</text>
<path class="tick" d="M84 95.1H91"/>
<text class="tick-num" x="76.5" y="99.1" text-anchor="end">36</text>
<text class="tick-num" x="79.5" y="332.5" text-anchor="end">0</text>
<path class="guide" d="M170 315.5L170 260.4"/>
<path class="guide" d="M87.5 260.4L170 260.4"/>
<path class="curve-2" data-fn="line:15,0" d="M87.5 315.5L89.2 314.4L90.8 313.3L92.5 312.2L94.1 311.1L95.8 310L97.5 308.9L99.1 307.7L100.8 306.6L102.5 305.5L104.1 304.4L105.8 303.3L107.4 302.2L109.1 301.1L110.8 300L112.4 298.9L114.1 297.8L115.7 296.6L117.4 295.5L119.1 294.4L120.7 293.3L122.4 292.2L124.1 291.1L125.7 290L127.4 288.9L129 287.8L130.7 286.7L132.4 285.5L134 284.4L135.7 283.3L137.3 282.2L139 281.1L140.7 280L142.3 278.9L144 277.8L145.7 276.7L147.3 275.6L149 274.5L150.6 273.3L152.3 272.2L154 271.1L155.6 270L157.3 268.9L158.9 267.8L160.6 266.7L162.3 265.6L163.9 264.5L165.6 263.4L167.2 262.2L168.9 261.1L170.6 260L172.2 258.9L173.9 257.8L175.6 256.7L177.2 255.6L178.9 254.5L180.5 253.4L182.2 252.3L183.9 251.1L185.5 250L187.2 248.9L188.8 247.8L190.5 246.7L192.2 245.6L193.8 244.5L195.5 243.4L197.2 242.3L198.8 241.2L200.5 240.1L202.1 238.9L203.8 237.8L205.5 236.7L207.1 235.6L208.8 234.5L210.4 233.4L212.1 232.3L213.8 231.2L215.4 230.1L217.1 229L218.8 227.8L220.4 226.7L222.1 225.6L223.7 224.5L225.4 223.4L227.1 222.3L228.7 221.2L230.4 220.1L232 219L233.7 217.9L235.4 216.7L237 215.6L238.7 214.5L240.4 213.4L242 212.3L243.7 211.2L245.3 210.1L247 209L248.7 207.9L250.3 206.8L252 205.7L253.6 204.5L255.3 203.4L257 202.3L258.6 201.2L260.3 200.1L262 199L263.6 197.9L265.3 196.8L266.9 195.7L268.6 194.6L270.3 193.4L271.9 192.3L273.6 191.2L275.2 190.1L276.9 189L278.6 187.9L280.2 186.8L281.9 185.7L283.6 184.6L285.2 183.5L286.9 182.3L288.5 181.2L290.2 180.1L291.9 179L293.5 177.9L295.2 176.8L296.8 175.7L298.5 174.6L300.2 173.5L301.8 172.4L303.5 171.2L305.2 170.1L306.8 169L308.5 167.9L310.1 166.8L311.8 165.7L313.5 164.6L315.1 163.5L316.8 162.4L318.4 161.3L320.1 160.2L321.8 159L323.4 157.9L325.1 156.8L326.7 155.7L328.4 154.6L330.1 153.5L331.7 152.4L333.4 151.3L335.1 150.2L336.7 149.1L338.4 147.9L340 146.8L341.7 145.7L343.4 144.6L345 143.5L346.7 142.4L348.3 141.3L350 140.2L351.7 139.1L353.3 138L355 136.8L356.7 135.7L358.3 134.6L360 133.5L361.6 132.4L363.3 131.3L365 130.2L366.6 129.1L368.3 128L369.9 126.9L371.6 125.8L373.3 124.6L374.9 123.5L376.6 122.4L378.3 121.3L379.9 120.2L381.6 119.1L383.2 118L384.9 116.9L386.6 115.8L388.2 114.7L389.9 113.5L391.5 112.4L393.2 111.3L394.9 110.2L396.5 109.1L398.2 108L399.9 106.9L401.5 105.8L403.2 104.7L404.8 103.6L406.5 102.4L408.2 101.3L409.8 100.2L411.5 99.1L413.1 98L414.8 96.9L416.5 95.8L418.1 94.7L419.8 93.6L421.5 92.5L423.1 91.4L424.8 90.2L426.4 89.1L428.1 88L429.8 86.9L431.4 85.8L433.1 84.7L434.7 83.6L436.4 82.5L438.1 81.4L439.7 80.3L441.4 79.1L443.1 78L444.7 76.9L446.4 75.8L448 74.7L449.7 73.6L451.4 72.5L453 71.4L454.7 70.3L456.3 69.2L458 68L459.7 66.9L461.3 65.8L463 64.7L464.7 63.6L466.3 62.5L468 61.4L469.6 60.3L471.3 59.2L473 58.1L474.6 57L476.3 55.8L477.9 54.7L479.6 53.6L481.3 52.5L482.9 51.4L484.6 50.3L486.2 49.2"/>
<circle class="point-key" data-id="given" cx="170" cy="260.4" r="4.6"/>
<circle class="point" data-id="h12" cx="252.5" cy="205.3" r="4.6"/>
<circle class="point" data-id="h24" cx="417.5" cy="95.1" r="4.6"/>
<text class="label label-sm label-work" x="180" y="282.4" text-anchor="start">h = 0.6: v² = 9, v = 3</text>
<text class="label label-sm" x="409.5" y="87.1" text-anchor="end">(2.4, 36)</text>
<text class="label label-sm" x="115" y="101.2" text-anchor="start">v² = 15h</text>
</g>
</svg>
<figcaption><strong>Energy of a connected system: treat both particles at once.</strong> B loses 3 × 10 × h of GPE; both particles gain KE: 30h = ½(1 + 3)v² = 2v², so v² = 15h. At h = 0.6 m: v² = 9, v = 3 m/s. The tension does equal and opposite work on the two particles, so it never appears in the system equation.</figcaption>
</figure>

---

## Workflow diagrams

**A — Work or energy?**

```mermaid
flowchart TD
    A["Work or energy question"] --> B{"What is asked?"}
    B -->|"Work done by ONE force"| C["W = Fd cosθ, with θ the angle between that force and the motion"]
    B -->|"A speed, distance or energy change"| D["Use an energy equation. See diagram B"]
```

**B — Is energy conserved?**

```mermaid
flowchart TD
    A["Energy question"] --> B{"Does friction or resistance act?"}
    B -->|"No, smooth everywhere (even if curved)"| C["KE + GPE stays the same: loss in GPE = gain in KE"]
    B -->|Yes| D["Starting energy = final energy + work done against resistance"]
    D --> E["Work against resistance = resistance × distance along the path"]
```

---

## Worked examples

### Example 1 — Basic work done, force parallel to displacement

*A force of $25\,\text{N}$ acts on a particle causing it to move $8\,\text{m}$ in the direction of the force. Find the work done.*

$$W=Fd=25\times8=200\,\text{J}$$

### Example 2 — Work done at an angle

*A force of $30\,\text{N}$ acts at $40°$ to the direction of motion of a particle, which moves $5\,\text{m}$. Find the work done.*

$$W=30\times5\times\cos40°=150\times0.7660\approx114.9\,\text{J}$$

### Example 3 — Positive vs. negative work

*(a) A particle of weight $40\,\text{N}$ is raised vertically through $3\,\text{m}$ at constant speed. Find the work done by the lifting force, and the work done by gravity. (b) A block slides $6\,\text{m}$ along a rough horizontal floor against a constant friction force of $15\,\text{N}$. Find the work done by friction.*

(a) Lifting force acts in the same direction as the displacement ($\theta=0°$): $W_{\text{lift}}=40\times3=120\,\text{J}$. Gravity acts opposite to the (upward) displacement ($\theta=180°$): $W_{\text{gravity}}=40\times3\times\cos180°=-120\,\text{J}$.

(b) Friction always opposes the motion ($\theta=180°$): $W_{\text{friction}}=15\times6\times\cos180°=-90\,\text{J}$.

### Example 4 — Zero work: a perpendicular force

*A particle slides along a smooth horizontal floor. Explain why the normal reaction from the floor does no work on the particle.*

The normal reaction acts straight up, at right angles ($\theta=90°$) to the horizontal motion. So $W=R\,d\cos90°=0$. It is a real force, but it does no work, however far the particle travels.

### Example 5 — GPE and KE changes

*A particle of mass $3\,\text{kg}$ is raised $4\,\text{m}$ while its speed increases from $2\,\text{m}\,\text{s}^{-1}$ to $5\,\text{m}\,\text{s}^{-1}$. Find the change in GPE and the change in KE.*

$$\Delta(\text{GPE})=mgh=3\times10\times4=120\,\text{J} \qquad\qquad \Delta(\text{KE})=\tfrac12(3)(5^2-2^2)=1.5\times21=31.5\,\text{J}$$

### Example 6 — Work–energy theorem, finding a final speed

*A particle of mass $2\,\text{kg}$, initially at rest, is acted on by a constant horizontal force of $10\,\text{N}$ over a distance of $6\,\text{m}$ on a smooth horizontal surface. Find its speed after moving $6\,\text{m}$.*

$$W=Fd=10\times6=60\,\text{J}=\Delta(\text{KE})=\tfrac12(2)v^2-0=v^2 \implies v=\sqrt{60}\approx7.75\,\text{m}\,\text{s}^{-1}$$
*(Check with [Chapter 1](01-Velocity-and-Acceleration.md): $a=F/m=5\,\text{m}\,\text{s}^{-2}$, so $v^2=u^2+2as=0+2(5)(6)=60$ ✓. Both methods always give the same answer.)*

### Example 7 — Conservation of energy on a smooth curved slide

*A child of mass $25\,\text{kg}$ starts from rest at the top of a smooth curved slide and descends a vertical height of $2\,\text{m}$. Find her speed at the bottom.*

The slide is smooth, so energy is conserved whatever its shape: loss in GPE $=$ gain in KE.
$$mgh=\tfrac12mv^2 \implies v^2=2gh=2(10)(2)=40 \implies v=\sqrt{40}=2\sqrt{10}\approx6.32\,\text{m}\,\text{s}^{-1}$$
The mass cancels, so every child reaches the same speed from the same height on a smooth slide.

### Example 8 — Energy with resistance, on an incline

*A block of mass $5\,\text{kg}$ slides from rest down a rough plane inclined at $20°$ to the horizontal, travelling $4\,\text{m}$ along the slope, against a constant resistance of $6\,\text{N}$. Find its speed at the bottom.*

Height dropped: $h=4\sin20°\approx1.368\,\text{m}$. Loss in GPE: $mgh=5(10)(1.368)\approx68.4\,\text{J}$. Work done against resistance: $6\times4=24\,\text{J}$.
$$\text{gain in KE}=68.4-24=44.4\,\text{J}=\tfrac12(5)v^2=2.5v^2 \implies v^2=17.76 \implies v\approx4.21\,\text{m}\,\text{s}^{-1}$$

---

## Tips & tricks (exam speed)

- **In $W=Fd\cos\theta$, $\theta$ is the angle between the force and the motion.** It is not always the angle of the slope. Check which angle you are given.
- **A force at right angles to the motion does no work.** That is why energy is conserved on a smooth curved path.
- **On a smooth curved path you never need its shape.** Only the change in height and speed matter.
- **Friction and resistance always take energy away.** Subtract the work done against them; never add it.
- **KE $+$ GPE is conserved only when nothing does work against resistance.** If a resistance is given, use "starting energy = final energy + work against resistance".
- **Give work and energy in joules (J).**

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using the wrong angle in $W=Fd\cos\theta$**, especially the slope's angle instead of the angle between the force and the motion.
- **Adding the work done against resistance** instead of subtracting it.
- **Assuming energy is conserved when a resistance is given.**
- **Writing $\tfrac12m(v-u)^2$ instead of $\tfrac12m(v^2-u^2)$.** Square each speed first, then subtract.
- **Losing the minus sign** when the force opposes the motion: $\cos180°=-1$.

---

## Checklist of learning and understanding

*The coursebook's own end-of-chapter checklist, copied word for word:*

- The work done, in joules, by a force of magnitude $F\,\text{N}$ in moving a body a distance $d\,\text{m}$ in the direction of the force is: $W=Fd$
- The work done, in joules, by a force of magnitude $F\,\text{N}$ in moving a body a distance $d\,\text{m}$ at an angle $\theta$ to the direction of the force is: $W=Fd\cos\theta$
- The kinetic energy, in joules, of a body of mass $m\,\text{kg}$ moving with speed $v\,\text{m}\,\text{s}^{-1}$ is: $\text{KE}=\tfrac12mv^2$
- The gravitational potential energy, in joules, of a body of mass $m\,\text{kg}$ at height $h\,\text{m}$ above the base level is: $\text{GPE}=mgh$

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| $W=Fd$ | Work by a constant force along the motion; work *against* a resistance $=$ resistance $\times$ distance | Sample Q3, Q8, Q10 |
| $W=Fd\cos\theta$ | Only the component of the force along the displacement does work; a perpendicular force does none | Sample Q1 |
| $\text{KE}=\tfrac12mv^2$ | Change in KE uses $\tfrac12m(v^2-u^2)$ — never $\tfrac12m(v-u)^2$ | Sample Q2, Q6 |
| $\text{GPE}=mgh$ | $h$ is **vertical** height: on a slope, $h=d\sin\theta$ | Sample Q5, Q9, Q11 |
| *(Implied)* Energy accounting | Work by driving force $=\Delta\text{KE}+\Delta\text{GPE}+$ work against resistance (developed fully in [Chapter 9](09-The-Work-Energy-Principle-and-Power.md)) | Sample Q3, Q5, Q7 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A force of $18\,\text{N}$ acts on a particle causing it to move $5\,\text{m}$ in the direction of the force. Find the work done.
*Why it matters:* the absolute baseline application of $W=Fd$. *Watch out for:* nothing tricky here — just confirm the units come out in joules.

**Q2 — Foundation.** A force of $40\,\text{N}$ acts at $60°$ to the direction of motion of a particle, which moves $3\,\text{m}$. Find the work done.
*Why it matters:* direct rehearsal of $W=Fd\cos\theta$ at a non-zero angle. *Watch out for:* using $\sin60°$ instead of $\cos60°$.

**Q3 — Intermediate.** A particle of mass $4\,\text{kg}$ is raised $5\,\text{m}$ while its speed increases from $3\,\text{m}\,\text{s}^{-1}$ to $6\,\text{m}\,\text{s}^{-1}$. Find the change in GPE and the change in KE.
*Why it matters:* direct rehearsal of both energy formulae together, mirroring Example 5. *Watch out for:* using $v^2-u^2$ directly instead of $\tfrac12m(v^2-u^2)$ for the KE change.

**Q4 — Intermediate.** A particle of mass $1.5\,\text{kg}$, initially at rest, is acted on by a constant horizontal force of $6\,\text{N}$ over a distance of $4\,\text{m}$ on a smooth horizontal surface. Find its speed after moving $4\,\text{m}$.
*Why it matters:* rehearsal of the work–energy theorem for finding a final speed, mirroring Example 6. *Watch out for:* forgetting to double before dividing when rearranging $\tfrac12mv^2=W$ for $v$.

**Q5 — Intermediate.** A skier of mass $60\,\text{kg}$ starts from rest at the top of a smooth curved slope and descends a vertical height of $10\,\text{m}$. Find her speed at the bottom.
*Why it matters:* a second rehearsal of energy conservation on a curved path, mirroring Example 7. *Watch out for:* trying to use the (irrelevant, and unstated) shape of the slope instead of just the height.

**Q6 — Challenge.** A block of mass $8\,\text{kg}$ slides from rest down a rough plane inclined at $25°$ to the horizontal, travelling $6\,\text{m}$ along the slope, against a constant resistance of $10\,\text{N}$. Find its speed at the bottom.
*Why it matters:* rehearsal of the resistance-on-an-incline case, mirroring Example 8. *Watch out for:* using the $6\,\text{m}$ distance along the slope directly as the height, instead of first finding $h=6\sin25°$.

**Q7 — Challenge (synthesis).** A particle of mass $2\,\text{kg}$ is projected up a rough plane inclined at $30°$ to the horizontal with initial speed $8\,\text{m}\,\text{s}^{-1}$, against a constant resistance of $5\,\text{N}$. Use energy methods to find the distance it travels up the slope before momentarily coming to rest.
*Why it matters:* this is the hardest question type in this chapter. You use the full energy balance to find a distance, not a speed: initial KE $=$ GPE gained $+$ work against resistance (the final KE is zero). *Watch out for:* the KE at the start is **not** zero here (unlike Examples 7–8). The particle starts moving, and that starting KE is what gets "spent" on GPE and resistance.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $W=18\times5=90\,\text{J}$.

**A2.** $W=40\times3\times\cos60°=120\times0.5=60\,\text{J}$.

**A3.** $\Delta(\text{GPE})=4\times10\times5=200\,\text{J}$. $\Delta(\text{KE})=\tfrac12(4)(6^2-3^2)=2\times27=54\,\text{J}$.

**A4.** $W=6\times4=24\,\text{J}=\tfrac12(1.5)v^2=0.75v^2 \implies v^2=32 \implies v=\sqrt{32}=4\sqrt2\approx5.66\,\text{m}\,\text{s}^{-1}$.

**A5.** $v^2=2gh=2(10)(10)=200 \implies v=\sqrt{200}=10\sqrt2\approx14.1\,\text{m}\,\text{s}^{-1}$.

**A6.** $h=6\sin25°\approx2.536\,\text{m}$. Loss in GPE $=8(10)(2.536)\approx202.9\,\text{J}$. Work against resistance $=10\times6=60\,\text{J}$. Gain in KE $=202.9-60\approx142.9\,\text{J}=\tfrac12(8)v^2=4v^2 \implies v^2\approx35.7 \implies v\approx5.98\,\text{m}\,\text{s}^{-1}$.

**A7.** Initial KE $=\tfrac12(2)(8^2)=64\,\text{J}$. Let $d$ be the distance travelled up the slope. Height gained $=d\sin30°=0.5d$; GPE gained $=2(10)(0.5d)=10d$. Work done against resistance $=5d$. At the moment it stops, final KE $=0$, so:
$$64=10d+5d=15d \implies d=\frac{64}{15}\approx4.27\,\text{m}$$

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Work done by a force

**Seen in:** Q1, Q4

**Spot it:** A force moves a body; the question asks for work or the force.

**Workflow**

1. If the force acts along the motion: $W=Fd$
2. If it acts at angle $\theta$ to the motion: $W=Fd\cos\theta$
3. Rearrange to find the force, distance or angle

**Trap:** Using $\sin\theta$ instead of $\cos\theta$ for the part of the force along the motion.

### Type B — Changes in KE and GPE

**Seen in:** Q2, Q6, Q12

**Spot it:** Speeds and heights at two points; find the energy changes.

**Workflow**

1. Change in KE $=\tfrac12m(v^2-u^2)$
2. Change in GPE $=mg\times$(change in vertical height)
3. Say whether each is an increase or a decrease
4. With no resistance, the KE lost equals the GPE gained (and the other way round)

**Trap:** Working out $\tfrac12m(v-u)^2$ instead of $\tfrac12m(v^2-u^2)$.

### Type C — Energy accounting with resistance

**Seen in:** Q3, Q5, Q7, Q9, Q10

**Spot it:** Driving force, resistance and a slope all do work over a distance.

**Workflow**

1. Find the KE at the start and at the end
2. Find the change in GPE, using vertical height $=d\sin\theta$ on a slope
3. Find the work done by the driving force, and the work against resistance (resistance × distance)
4. Write: work by driving force + starting KE + starting GPE = final KE + final GPE + work against resistance
5. Solve for the unknown

**Trap:** Using the slope length as the height.

### Type D — Friction and lost mechanical energy

**Seen in:** Q8, Q11

**Spot it:** Friction does work until the body stops or reaches a point.

**Workflow**

1. Find $R$ by resolving, then friction $F=\mu R$
2. Find the distance using SUVAT or energy
3. Work done against friction $=$ friction × distance
4. Loss of mechanical energy = starting (KE + GPE) − final (KE + GPE)

**Trap:** Forgetting the GPE gained when the body slides up a slope.

---

## Sample questions (coursebook end-of-chapter set)

These are the coursebook's end-of-chapter questions, in the original order (12 questions). Each has a **Workflow** (the steps to follow) and a hidden **Worked solution**. Try the question yourself before you open the solution. Take $g=10\,\text{m}\,\text{s}^{-2}$.

*Exam codes:* a code such as 9709/41/M/J/15 means syllabus 9709, paper 41, the May/June exams, 2015. O/N means October/November, and F/M means February/March.

```mermaid
flowchart TD
    A[List the energy stores at start and end] --> B[KE = 1/2 m v^2 at each end]
    A --> C[GPE = m g h, h vertical; slope: h = d sin theta]
    A --> D[Work terms: driving force x d, resistance x d, F d cos theta]
    B --> E[Energy equation: work done by driving + KE start + GPE start = KE end + GPE end + work done against resistance]
    C --> E
    D --> E
    E --> F[Solve for the unknown: force, distance, speed or angle]
```

### Sample Q1 — Rope at an angle (9709/43/M/J/11 Q1)

A block is pulled for a distance of $50\,\text{m}$ along a horizontal floor, by a rope that is inclined at an angle of $\alpha^\circ$ to the floor. The tension in the rope is $180\,\text{N}$ and the work done by the tension is $8200\,\text{J}$. Find the value of $\alpha$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q1 June 2011*

**Workflow** — $W=Fd\cos\alpha$; solve for $\alpha$.

<details>
<summary>Worked solution</summary>

$180(50)\cos\alpha=8200 \Rightarrow \cos\alpha=0.9111 \Rightarrow \alpha\approx24.3$.

</details>

### Sample Q2 — Ball thrown upwards

A ball of mass $30\,\text{g}$ is thrown vertically upwards with an initial speed of $4\,\text{m}\,\text{s}^{-1}$. Air resistance can be ignored. The ball reaches a maximum height of $80\,\text{cm}$. Find:

**a.** the decrease in kinetic energy **[2]**

**b.** the increase in potential energy. **[2]**

**Workflow** — convert $30\,\text{g}\to0.03\,\text{kg}$, $80\,\text{cm}\to0.8\,\text{m}$; KE at start (zero at top); $mgh$.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(0.03)(16)=0.24\,\text{J}$. **b.** $0.03(10)(0.8)=0.24\,\text{J}$ — equal, as expected with no resistance.

</details>

### Sample Q3 — Car: work by the driving force

A car of mass $1600\,\text{kg}$ is driven $200\,\text{m}$ along a straight horizontal road. The car starts with a speed of $3\,\text{m}\,\text{s}^{-1}$ and finishes with a speed of $20\,\text{m}\,\text{s}^{-1}$. A constant resistance of $40\,\text{N}$ acts.

**a.** Find the acceleration of the car. **[2]**

**b.** Find the work done by the driving force. **[2]**

**Workflow**
1. $v^2=u^2+2as$.
2. work done by driving force $=\Delta\text{KE}+$ work done against resistance.

<details>
<summary>Worked solution</summary>

**a.** $400=9+400a \Rightarrow a=0.9775\,\text{m}\,\text{s}^{-2}$.

**b.** $\tfrac12(1600)(400-9)+40(200)=312\,800+8000=320\,800\,\text{J}$.

</details>

### Sample Q4 — Box pushed up a slope *(Proof, Modelling)*

A box of mass $20\,\text{kg}$ is pushed $3\,\text{m}$ up a slope inclined at an angle $\alpha$ to the horizontal. The work done by the push force is $900\,\text{J}$ and non-gravitational resistance (friction and air resistance) is $40\,\text{N}$.

**a.** Work out the push force. **[1]**

**b.** Show that the acceleration of the box up the slope, $a\,\text{m}\,\text{s}^{-2}$, is given by $a=13-10\sin\alpha$. **[3]**

**c.** What assumptions have you made? **[1]**

**Workflow**
1. $P=W/d$ (push parallel to the slope).
2. $P-40-mg\sin\alpha=ma$.

<details>
<summary>Worked solution</summary>

**a.** $P=\dfrac{900}3=300\,\text{N}$.

**b.** $300-40-200\sin\alpha=20a \Rightarrow a=13-10\sin\alpha$. ✓

**c.** The push acts parallel to the slope and is constant; the resistance is constant; the box is a particle.

</details>

### Sample Q5 — Down then up a path (9709/42/M/J/13 Q2)

$A$ and $B$ are two points $50$ metres apart on a straight path inclined at an angle $\theta$ to the horizontal, where $\sin\theta=0.05$, with $A$ above the level of $B$. A block of mass $16\,\text{kg}$ is pulled down the path from $A$ to $B$. The block starts from rest at $A$ and reaches $B$ with a speed of $10\,\text{m}\,\text{s}^{-1}$. The work done by the pulling force acting on the block is $1150\,\text{J}$.

**a.** Find the work done against the resistance to motion. **[3]**

**b.** The block is now pulled up the path from $B$ to $A$. The work done by the pulling force and the work done against the resistance to motion are the same as in the case of the downward motion. Show that the speed of the block when it reaches $A$ is the same as its speed when it started at $B$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q2 June 2013*

**Workflow**
1. Height drop $=50(0.05)=2.5\,\text{m}$ → GPE loss.
2. Pull work done $+$ GPE loss $=$ KE gain $+$ work done against resistance.
3. (b) Pull work done $-$ resistance work done $-$ GPE gain $=\Delta$KE.

<details>
<summary>Worked solution</summary>

**a.** GPE loss $=16(10)(2.5)=400\,\text{J}$; KE gain $=800\,\text{J}$. work done against resistance $=1150+400-800=750\,\text{J}$.

**b.** $\Delta\text{KE}=1150-750-400=0$, so the speed is unchanged. ✓

</details>

### Sample Q6 — Basketball *(Modelling)*

A basketball of mass $0.625\,\text{kg}$ is thrown from a height of $2\,\text{m}$ with a speed of $6\,\text{m}\,\text{s}^{-1}$. It passes through the hoop at a height of $3\,\text{m}$ with speed $4\,\text{m}\,\text{s}^{-1}$.

**a.** Find the change in the kinetic energy of the ball, stating whether this is an increase or a decrease. **[3]**

**b.** Find the change in the potential energy of the ball, stating whether this is an increase or a decrease. **[3]**

**c.** What difference does changing the ball's angle of projection make? **[1]**

**Workflow** — $\tfrac12m(v^2-u^2)$; $mg\Delta h$; think about what energy depends on.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(0.625)(16-36)=-6.25$: a decrease of $6.25\,\text{J}$.

**b.** $0.625(10)(1)=6.25\,\text{J}$ increase.

**c.** None to these energy changes: they depend only on speeds and heights, not direction. (Without air resistance the speed at the hoop is $4\,\text{m}\,\text{s}^{-1}$ whatever the angle, provided the ball still reaches the hoop.)

</details>

### Sample Q7 — Lorry on a hill (9709/43/M/J/12 Q5)

A lorry of mass $16\,000\,\text{kg}$ moves on a straight hill inclined at angle $\alpha^\circ$ to the horizontal. The length of the hill is $500\,\text{m}$.

**a.** While the lorry moves from the bottom to the top of the hill at constant speed, the resisting force acting on the lorry is $800\,\text{N}$ and the work done by the driving force is $2800\,\text{kJ}$. Find the value of $\alpha$. **[4]**

**b.** On the return journey the speed of the lorry is $20\,\text{m}\,\text{s}^{-1}$ at the top of the hill. While the lorry travels down the hill, the work done by the driving force is $2400\,\text{kJ}$ and the work done against the resistance to motion is $800\,\text{kJ}$. Find the speed of the lorry at the bottom of the hill. **[4]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q5 June 2012*

**Workflow**
1. Constant speed, so $\Delta\text{KE}=0$: driving work done $=$ resistance work done $+$ GPE gain.
2. Down: KE bottom $=$ KE top $+$ driving work done $+$ GPE loss $-$ resistance work done.

<details>
<summary>Worked solution</summary>

**a.** $2\,800\,000=800(500)+16\,000(10)(500\sin\alpha) \Rightarrow \sin\alpha=0.03 \Rightarrow \alpha\approx1.72$.

**b.** GPE loss $=16\,000(10)(15)=2400\,\text{kJ}$. KE bottom $=3200+2400+2400-800=7200\,\text{kJ}$, so $v^2=\dfrac{2(7\,200\,000)}{16\,000}=900 \Rightarrow v=30\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q8 — Box sliding to rest

A box of mass $20\,\text{kg}$ moves across a horizontal floor. The coefficient of friction between the box and the floor is $0.2$, and friction is the only resistance force. The box has initial speed $3\,\text{m}\,\text{s}^{-1}$ and moves until it comes to rest.

**a.** Find the retardation (negative acceleration) of the box. **[3]**

**b.** Find the distance that the box travels. **[3]**

**c.** Find the work done against friction. **[3]**

**Workflow** — $F=\mu mg$, $a=F/m$; $v^2=u^2+2as$; work done $=Fd$ (check: equals the initial KE).

<details>
<summary>Worked solution</summary>

**a.** $F=40\,\text{N}$, retardation $2\,\text{m}\,\text{s}^{-2}$. **b.** $s=\dfrac9{4}=2.25\,\text{m}$. **c.** $40(2.25)=90\,\text{J}$ $\left(=\tfrac12(20)(9)\right)$.

</details>

### Sample Q9 — Skateboarder descending a hill

Sam and his skateboard have a combined mass of $100\,\text{kg}$. He accelerates from $0\,\text{m}\,\text{s}^{-1}$ to $20\,\text{m}\,\text{s}^{-1}$ while descending a hill. The hill is modelled as a slope at an angle of $\sin^{-1}0.2$ to the horizontal. The non-gravitational resistance is $200\,\text{N}$. The bottom of the hill is $10\,\text{m}$ below the top of the hill. Find:

**a.** the increase in the kinetic energy of Sam and his skateboard **[3]**

**b.** the decrease in the potential energy of Sam and his skateboard **[2]**

**c.** the distance that the skateboard travels **[3]**

**d.** the work done against resistance. **[2]**

**Workflow** — $\tfrac12mv^2$; $mgh$; $d=h/\sin\theta$; $200d$.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(100)(400)=20\,000\,\text{J}$. **b.** $100(10)(10)=10\,000\,\text{J}$. **c.** $d=\dfrac{10}{0.2}=50\,\text{m}$. **d.** $200(50)=10\,000\,\text{J}$.
*(Energy check: the $20\,000\,\text{J}$ KE gain plus $10\,000\,\text{J}$ against resistance exceeds the $10\,000\,\text{J}$ GPE loss, so Sam himself must supply $20\,000\,\text{J}$ — he is pushing along.)*

</details>

### Sample Q10 — Kiera on a slide

Kiera climbs up a ladder to sit at the top of a slide $2\,\text{m}$ above the ground. Her potential energy increases by $1280\,\text{J}$.

**a.** Find Kiera's weight. **[1]**

**b.** Kiera then slides down the slide, starting from rest. The slide is modelled as a slope at an angle $\theta$ to the horizontal. The resistance force is a constant $20\,\text{N}$. The work done against resistance by Kiera when she is sliding is $80\,\text{J}$. Find the length of the slide. **[2]**

**c.** Find the value of $\theta$. **[3]**

**d.** Find Kiera's speed when she reaches the bottom of the slide. **[4]**

**Workflow** — $mg=\text{GPE}/h$; length $=$ work done$/F$; $\sin\theta=h/L$; KE $=$ GPE $-$ work done against resistance.

<details>
<summary>Worked solution</summary>

**a.** $640\,\text{N}$. **b.** $\dfrac{80}{20}=4\,\text{m}$. **c.** $\sin\theta=\tfrac24 \Rightarrow \theta=30^\circ$.
**d.** KE $=1280-80=1200\,\text{J}$; $m=64\,\text{kg}$; $v^2=\dfrac{2400}{64}=37.5 \Rightarrow v\approx6.12\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q11 — Box projected up a ramp *(Proof)*

A ramp is inclined at an angle $\sin^{-1}0.1$ to the horizontal. A box of mass $40\,\text{kg}$ is projected up the ramp with initial speed $5\,\text{m}\,\text{s}^{-1}$. The coefficient of friction between the ramp and the box is $0.05$, and no other resistance forces act.

**a.** Find the acceleration of the box, stating its direction. **[4]**

**b.** The box comes to rest when it reaches the top of the ramp. Find the length of the ramp. **[3]**

**c.** Find the gain in the potential energy of the box. **[3]**

**d.** The total mechanical energy is the sum of the kinetic energy and the potential energy. Show that the overall loss in the mechanical energy of the box is $166\,\text{J}$. **[3]**

**Workflow**
1. $\cos\theta=\sqrt{0.99}$; friction and weight component both act down the slope.
2. $s=u^2/(2|a|)$; GPE $=mgs\sin\theta$.
3. Loss $=$ initial KE $-$ final GPE (equals work done against friction).

<details>
<summary>Worked solution</summary>

**a.** $a=-10(0.1+0.05\sqrt{0.99})=-1.50\,\text{m}\,\text{s}^{-2}$, that is, $1.50\,\text{m}\,\text{s}^{-2}$ down the ramp.

**b.** $s=\dfrac{25}{2(1.4975)}\approx8.35\,\text{m}$.

**c.** $40(10)(8.347)(0.1)\approx334\,\text{J}$.

**d.** $500-333.9=166.1\approx166\,\text{J}$. ✓ (Check: friction $\times$ distance $=19.90\times8.347=166\,\text{J}$.)

</details>

### Sample Q12 — Human cannonball *(Problem solving, Modelling)*

Jack has mass $70\,\text{kg}$. He works as a 'human cannon ball'. Jack is projected with speed $12\,\text{m}\,\text{s}^{-1}$ at an angle of $45^\circ$ above the horizontal. He lands on a trampoline when the angle between his flight and the horizontal is $50^\circ$. Model Jack as a particle with no air resistance.

**a.** Explain why the horizontal component of Jack's velocity is constant. **[2]**

**b.** Find Jack's speed when he hits the trampoline. **[4]**

**c.** Find the kinetic energy gained during the flight. **[3]**

**d.** The gain in Jack's kinetic energy equals the loss in his gravitational potential energy. Find the difference in height between the mouth of the cannon and the trampoline. **[3]**

**e.** By changing the angle of projection, Jack can change the angle between his flight and the horizontal when he lands. Suppose that Jack lands on the trampoline at an angle $\alpha$ to the horizontal. What could happen if $\alpha$ is very small? **[1]**

**f.** What could happen if $\alpha$ is close to $90^\circ$? **[1]**

**Workflow**
1. Only force is weight (vertical), so no horizontal acceleration.
2. Landing speed $=\dfrac{\text{horizontal component}}{\cos50^\circ}$.
3. $\Delta\text{KE}$, then $h=\Delta\text{KE}/(mg)$.

<details>
<summary>Worked solution</summary>

**a.** With no air resistance the only force is his weight, which is vertical, so there is no horizontal force and no horizontal acceleration.

**b.** Horizontal $=12\cos45^\circ=6\sqrt2$; speed $=\dfrac{6\sqrt2}{\cos50^\circ}\approx13.2\,\text{m}\,\text{s}^{-1}$.

**c.** $\tfrac12(70)(174.26-144)\approx1060\,\text{J}$ (1059 J).

**d.** $h=\dfrac{1059}{700}\approx1.51\,\text{m}$ (trampoline below the cannon mouth).

**e.** He would be moving almost horizontally — he could skid across or overshoot the trampoline rather than bounce.

**f.** He would be moving almost vertically and very fast (landing speed $=$ horizontal component $/\cos\alpha$ becomes huge), so he would hit the trampoline very hard — dangerous.

</details>

---

## Spaced recall

Revisit this chapter after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q3, Q6, Q7**.

They cover:

- gravitational and kinetic energy together
- energy lost to resistance on an incline
- checking a full energy balance

These question types are among the hardest on the real Paper 4, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Energy, work and power (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/energy-work-and-power) — diagram-led summary of the work and energy sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* above come from the coursebook's chapter-end pages. The checklist is copied word for word. The questions are in their original order, with Cambridge past-paper codes where the coursebook gives them. The workflows and worked solutions are written for this repo. Every numerical answer was worked out again, using $g=10\,\text{m}\,\text{s}^{-2}$. The examples and practice set earlier in the file are new questions written in the same style.

---

**This is chapter 8 of 9 in Mechanics (Paper 4).** Next up: **Chapter 9 — The work–energy principle and power**.
