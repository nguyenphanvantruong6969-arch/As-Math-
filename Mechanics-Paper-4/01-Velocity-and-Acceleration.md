# Chapter 1 — Velocity and acceleration

**Paper:** Mechanics (9709/4) · **Coursebook chapter 1** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.2 Kinematics of motion in a straight line. This chapter covers the constant-acceleration and graph half. *(The calculus half — for acceleration that is not constant — is in [Chapter 6, General motion in a straight line](06-General-Motion-in-a-Straight-Line.md).)*

## Chapter sections

- **1.1** Displacement and velocity
- **1.2** Acceleration
- **1.3** Equations of constant acceleration
- **1.4** Displacement–time graphs and multi-stage problems
- **1.5** Velocity–time graphs and multi-stage problems
- **1.6** Graphs with discontinuities

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.2) | Covered in |
|---|---|
| Distance/speed as scalars; displacement/velocity/acceleration as vectors (1D); the term 'deceleration' | §1.1–1.2 |
| Formulae for motion with constant acceleration | §1.3 |
| Sketch/interpret displacement–time and velocity–time graphs; gradient/area meanings | §1.4–1.6 |
| *(Differentiation/integration with respect to time)* | *(not here — see [Chapter 6](06-General-Motion-in-a-Straight-Line.md))* |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Scalars and vectors | Distance and speed are never negative (scalars). Displacement, velocity and acceleration have a sign in one dimension (vectors). |
| "Deceleration" | The speed is getting smaller. The signed acceleration can still be positive if the object moves in the negative direction. |
| Displacement–time graph | Gradient $=$ velocity. |
| Velocity–time graph | Gradient $=$ acceleration. Area under the graph $=$ displacement (area below the axis counts as negative). |
| Constant acceleration (SUVAT) | $v=u+at$ · $s=ut+\tfrac12at^2$ · $s=\tfrac12(u+v)t$ · $v^2=u^2+2as$ · $s=vt-\tfrac12at^2$ |
| Multi-stage journey | Work on one stage at a time, each with its own $s,u,v,a,t$. Then combine the results. |
| Distance from a $v$–$t$ graph | Split the area wherever the graph crosses the time axis. Add the sizes of the pieces. |
| Sudden change of velocity (a collision) | The $v$–$t$ graph jumps straight up or down. The $s$–$t$ graph has a sharp corner, never a jump. |

---

## Why this matters

This chapter gives you the language and tools for describing motion. Every later chapter uses them.

Here the acceleration is **constant**, or constant within each stage of a journey. When the acceleration changes with time, you need calculus instead. That is [Chapter 6](06-General-Motion-in-a-Straight-Line.md).

**Links to other chapters:**
- **Chapter 2:** Newton's second law gives you an acceleration. You then use SUVAT from this chapter to find a speed, distance or time.
- **Chapter 6:** the same ideas (displacement, velocity, graphs) without the "constant acceleration" rule. Differentiation and integration replace SUVAT.
- **Chapter 9:** multiply $v^2=u^2+2as$ by $\tfrac12m$ and you get the work–energy principle.

**Key words in this chapter:**

| Word | What it means |
|---|---|
| **Particle** | An object treated as a single point, so its size and shape can be ignored. |
| **Displacement** | Distance in a given direction from a fixed point. It can be negative. |
| **Distance** | How far something has travelled in total. It is never negative. |
| **Velocity** | Speed in a given direction. It can be negative. |
| **Acceleration** | How quickly velocity changes, in m s$^{-2}$. |
| **Deceleration** | Acceleration that slows an object down. |
| **SUVAT** | The five quantities in constant-acceleration problems: $s$ (displacement), $u$ (starting velocity), $v$ (final velocity), $a$ (acceleration), $t$ (time). |
| **$v$–$t$ graph** | A velocity–time graph. Its gradient is the acceleration and the area under it is the displacement. |
| **$s$–$t$ graph** | A displacement–time graph. Its gradient is the velocity. |

---

## Concept breakdown

### 1.1 — Displacement and velocity

**Distance** is how far you have travelled in total. **Speed** is how fast you cover distance. Both are **scalars**: they have a size only and are never negative.

**Displacement** is your position measured from a fixed point, called the origin. **Velocity** is how fast your displacement changes. Both are **vectors**: they have a size and a direction. In a straight line, a vector is just a number with a sign. Choose one direction as positive; the other direction is negative.

Distance and displacement differ when the object turns back. Distance only ever grows. Displacement can shrink, reach zero or become negative (Example 1).

<figure class="graph" id="fig-m1-number-line">
<svg viewBox="0 0 520 290" width="100%" role="img" aria-label="A number line with a particle starting at O (0), moving forwards 8 m to A, then back 5 m to B at +3. The total distance is 13 m but the displacement from O is +3 m.">
<g class="panel" data-frame="-1 10 -1.5 3.5 40 40 440 160">
<path class="axis" d="M40 152L480 152"/>
<path class="guide-arrow" d="M80 100.8L394.6 100.8"/>
<path class="guide-arrow-head" d="M400 100.8L391.7 104.3L391.7 97.3Z"/>
<path class="guide-arrow" d="M400 126.4L205.4 126.4"/>
<path class="guide-arrow-head" d="M200 126.4L208.3 122.9L208.3 129.9Z"/>
<circle class="point-key" data-id="O" cx="80" cy="152" r="4.6"/>
<circle class="point" data-id="A" cx="400" cy="152" r="4.6"/>
<circle class="point-open" data-id="B" cx="200" cy="152" r="4.6"/>
<text class="label label-sm" x="80" y="172" text-anchor="middle">O (0)</text>
<text class="label label-sm" x="400" y="172" text-anchor="middle">A (+8)</text>
<text class="label label-sm" x="200" y="172" text-anchor="middle">B (+3)</text>
<text class="label label-sm label-work" x="240" y="92.8" text-anchor="middle">8 m forwards</text>
<text class="label label-sm label-work" x="300" y="144.4" text-anchor="middle">5 m back</text>
<text class="label label-sm label-work" x="260" y="234" text-anchor="middle">distance = 8 + 5 = 13 m   (a scalar, never negative)</text>
<text class="label label-sm" x="260" y="254" text-anchor="middle">displacement = +3 m   (final position − start, a vector)</text>
</g>
</svg>
<figcaption><strong>Distance counts every metre; displacement only compares start and finish.</strong> Out 8 m, back 5 m: distance 13 m, displacement +3 m, and the average speed over a time t is 13/t while the average velocity is +3/t.</figcaption>
</figure>

### 1.2 — Acceleration

**Acceleration** is how fast the velocity changes. In a straight line it also has a sign.

**Deceleration** means the speed is falling. It does not always mean the acceleration is negative. Suppose an object moves in the negative direction and slows down. Its velocity goes from, say, $-15$ to $-9$. That is an increase, so the acceleration is **positive** (Example 2). Always work out the signed acceleration first. Describe it in words only at the end.

### 1.3 — Equations of constant acceleration (SUVAT)

When the acceleration $a$ is **constant**, five quantities are linked:
$s$ = displacement, $u$ = starting velocity, $v$ = final velocity, $a$ = acceleration, $t$ = time.
$$v=u+at \qquad s=ut+\tfrac12at^2 \qquad s=\tfrac12(u+v)t \qquad v^2=u^2+2as \qquad s=vt-\tfrac12at^2$$
Each equation leaves out one of the five quantities. When you know three of them, pick the equation that leaves out the one you do not know and do not need.

<figure class="graph" id="fig-m1-suvat">
<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="A displacement–time graph for a particle with initial speed 4 m/s and constant acceleration 2 m/s squared: s equals 4t plus t squared. The curve passes through (1, 5), (2, 12) and (3, 21), and the tangent at t equals 3 has gradient 10.">
<g class="panel" data-frame="-0.5 5 -4 40 60 40 440 330">
<path class="axis" d="M60 340H500"/>
<path class="axis" d="M100 370V40"/>
<path class="axis-head" d="M507 340L497 335.5L497 344.5Z"/>
<path class="axis-head" d="M100 33L95.5 43L104.5 43Z"/>
<text class="label label-sm" x="504" y="360" text-anchor="end">t (s)</text>
<text class="label label-sm" x="110" y="44">s (m)</text>
<path class="tick" d="M180 336.5V343.5"/>
<text class="tick-num" x="180" y="358" text-anchor="middle">1</text>
<path class="tick" d="M260 336.5V343.5"/>
<text class="tick-num" x="260" y="358" text-anchor="middle">2</text>
<path class="tick" d="M340 336.5V343.5"/>
<text class="tick-num" x="340" y="358" text-anchor="middle">3</text>
<path class="tick" d="M420 336.5V343.5"/>
<text class="tick-num" x="420" y="358" text-anchor="middle">4</text>
<path class="tick" d="M96.5 302.5H103.5"/>
<text class="tick-num" x="89" y="306.5" text-anchor="end">5</text>
<path class="tick" d="M96.5 250H103.5"/>
<text class="tick-num" x="89" y="254" text-anchor="end">12</text>
<path class="tick" d="M96.5 182.5H103.5"/>
<text class="tick-num" x="89" y="186.5" text-anchor="end">21</text>
<text class="tick-num" x="92" y="357" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,4,0" d="M100 340Q280 272.5 460 53.1"/>
<path class="curve-2" data-fn="line:10,-9" d="M252 265L252.8 264.3L253.5 263.6L254.3 262.8L255.1 262.1L255.8 261.4L256.6 260.7L257.4 260L258.1 259.2L258.9 258.5L259.7 257.8L260.4 257.1L261.2 256.4L262 255.7L262.7 254.9L263.5 254.2L264.3 253.5L265 252.8L265.8 252.1L266.6 251.3L267.3 250.6L268.1 249.9L268.9 249.2L269.6 248.5L270.4 247.8L271.2 247L271.9 246.3L272.7 245.6L273.5 244.9L274.2 244.2L275 243.4L275.8 242.7L276.5 242L277.3 241.3L278.1 240.6L278.8 239.8L279.6 239.1L280.4 238.4L281.1 237.7L281.9 237L282.7 236.2L283.4 235.5L284.2 234.8L285 234.1L285.7 233.4L286.5 232.7L287.3 231.9L288 231.2L288.8 230.5L289.6 229.8L290.3 229.1L291.1 228.3L291.9 227.6L292.6 226.9L293.4 226.2L294.2 225.5L294.9 224.8L295.7 224L296.5 223.3L297.2 222.6L298 221.9L298.8 221.2L299.5 220.4L300.3 219.7L301.1 219L301.8 218.3L302.6 217.6L303.4 216.8L304.1 216.1L304.9 215.4L305.7 214.7L306.4 214L307.2 213.2L308 212.5L308.7 211.8L309.5 211.1L310.3 210.4L311 209.7L311.8 208.9L312.6 208.2L313.3 207.5L314.1 206.8L314.9 206.1L315.6 205.3L316.4 204.6L317.2 203.9L317.9 203.2L318.7 202.5L319.5 201.8L320.2 201L321 200.3L321.8 199.6L322.5 198.9L323.3 198.2L324.1 197.4L324.8 196.7L325.6 196L326.4 195.3L327.1 194.6L327.9 193.8L328.7 193.1L329.4 192.4L330.2 191.7L331 191L331.7 190.2L332.5 189.5L333.3 188.8L334 188.1L334.8 187.4L335.6 186.7L336.3 185.9L337.1 185.2L337.9 184.5L338.6 183.8L339.4 183.1L340.2 182.3L340.9 181.6L341.7 180.9L342.5 180.2L343.2 179.5L344 178.8L344.8 178L345.5 177.3L346.3 176.6L347.1 175.9L347.8 175.2L348.6 174.4L349.4 173.7L350.1 173L350.9 172.3L351.7 171.6L352.4 170.8L353.2 170.1L354 169.4L354.7 168.7L355.5 168L356.3 167.3L357 166.5L357.8 165.8L358.6 165.1L359.3 164.4L360.1 163.7L360.9 162.9L361.6 162.2L362.4 161.5L363.2 160.8L363.9 160.1L364.7 159.3L365.5 158.6L366.2 157.9L367 157.2L367.8 156.5L368.5 155.8L369.3 155L370.1 154.3L370.8 153.6L371.6 152.9L372.4 152.2L373.1 151.4L373.9 150.7L374.7 150L375.4 149.3L376.2 148.6L377 147.8L377.7 147.1L378.5 146.4L379.3 145.7L380 145L380.8 144.3L381.6 143.5L382.3 142.8L383.1 142.1L383.9 141.4L384.6 140.7L385.4 139.9L386.2 139.2L386.9 138.5L387.7 137.8L388.5 137.1L389.2 136.3L390 135.6L390.8 134.9L391.5 134.2L392.3 133.5L393.1 132.8L393.8 132L394.6 131.3L395.4 130.6L396.1 129.9L396.9 129.2L397.7 128.4L398.4 127.7L399.2 127L400 126.3L400.7 125.6L401.5 124.8L402.3 124.1L403 123.4L403.8 122.7L404.6 122L405.3 121.2L406.1 120.5L406.9 119.8L407.6 119.1L408.4 118.4L409.2 117.7L409.9 116.9L410.7 116.2L411.5 115.5L412.2 114.8L413 114.1L413.8 113.3L414.5 112.6L415.3 111.9L416.1 111.2L416.8 110.5L417.6 109.7L418.4 109L419.1 108.3L419.9 107.6L420.7 106.9L421.4 106.2L422.2 105.4L423 104.7L423.7 104L424.5 103.3L425.3 102.6L426 101.8L426.8 101.1L427.6 100.4L428.3 99.7L429.1 99L429.9 98.2L430.6 97.5L431.4 96.8L432.2 96.1L432.9 95.4L433.7 94.7L434.5 93.9L435.2 93.2L436 92.5"/>
<circle class="point" data-id="t1" cx="180" cy="302.5" r="4.6"/>
<circle class="point" data-id="t2" cx="260" cy="250" r="4.6"/>
<circle class="point-key" data-id="t3" cx="340" cy="182.5" r="4.6"/>
<text class="label label-sm" x="332" y="174.5" text-anchor="end">s = 21 m</text>
<text class="label label-sm label-work" x="362" y="252.5" text-anchor="start">gradient = v = 10 m/s at t = 3</text>
<text class="label label-sm" x="108" y="295" text-anchor="start">starts with gradient u = 4</text>
</g>
</svg>
<figcaption><strong>Constant acceleration makes the s–t graph a parabola.</strong> s = ut + ½at² = 4t + t² gives 5, 12, 21 m at t = 1, 2, 3. The gradient grows steadily: v = u + at = 4 + 2t, so v(3) = 10 m/s.</figcaption>
</figure>

### 1.4 — Displacement–time graphs and multi-stage problems

On a graph of displacement $s$ against time $t$, the **gradient is the velocity**.
- A straight sloping line means constant velocity.
- A flat line means the object is at rest.
- A line sloping down means motion in the negative direction.

A **multi-stage problem** splits a journey into stages, for example walk, rest, then jog. Each stage has its own constant speed or acceleration. The method:
1. Work out each stage on its own: its time, displacement and velocity.
2. Combine the stages: add the displacements or times, or find an average speed (Examples 5–6).

<figure class="graph" id="fig-m1-st-stages">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A displacement–time graph in three straight stages: rising from (0, 0) to (4, 8), flat until t equals 6, then falling back to (10, 0). The gradients are plus 2, 0 and minus 2 metres per second.">
<g class="panel" data-frame="-1 11 -2 10 60 40 440 300">
<path class="axis" d="M60 290H500"/>
<path class="axis" d="M96.7 340V40"/>
<path class="axis-head" d="M507 290L497 285.5L497 294.5Z"/>
<path class="axis-head" d="M96.7 33L92.2 43L101.2 43Z"/>
<text class="label label-sm" x="504" y="310" text-anchor="end">t (s)</text>
<text class="label label-sm" x="106.7" y="44">s (m)</text>
<path class="tick" d="M170 286.5V293.5"/>
<text class="tick-num" x="170" y="308" text-anchor="middle">2</text>
<path class="tick" d="M243.3 286.5V293.5"/>
<text class="tick-num" x="243.3" y="308" text-anchor="middle">4</text>
<path class="tick" d="M316.7 286.5V293.5"/>
<text class="tick-num" x="316.7" y="308" text-anchor="middle">6</text>
<path class="tick" d="M390 286.5V293.5"/>
<text class="tick-num" x="390" y="308" text-anchor="middle">8</text>
<path class="tick" d="M463.3 286.5V293.5"/>
<text class="tick-num" x="463.3" y="308" text-anchor="middle">10</text>
<path class="tick" d="M93.2 190H100.2"/>
<text class="tick-num" x="85.7" y="194" text-anchor="end">4</text>
<path class="tick" d="M93.2 90H100.2"/>
<text class="tick-num" x="85.7" y="94" text-anchor="end">8</text>
<text class="tick-num" x="88.7" y="307" text-anchor="end">0</text>
<path class="curve" data-fn="line:2,0" d="M96.7 290L97.3 289.2L97.9 288.3L98.5 287.5L99.1 286.7L99.7 285.8L100.3 285L100.9 284.2L101.6 283.3L102.2 282.5L102.8 281.7L103.4 280.8L104 280L104.6 279.2L105.2 278.3L105.8 277.5L106.4 276.7L107.1 275.8L107.7 275L108.3 274.2L108.9 273.3L109.5 272.5L110.1 271.7L110.7 270.8L111.3 270L111.9 269.2L112.6 268.3L113.2 267.5L113.8 266.7L114.4 265.8L115 265L115.6 264.2L116.2 263.3L116.8 262.5L117.4 261.7L118.1 260.8L118.7 260L119.3 259.2L119.9 258.3L120.5 257.5L121.1 256.7L121.7 255.8L122.3 255L122.9 254.2L123.6 253.3L124.2 252.5L124.8 251.7L125.4 250.8L126 250L126.6 249.2L127.2 248.3L127.8 247.5L128.4 246.7L129.1 245.8L129.7 245L130.3 244.2L130.9 243.3L131.5 242.5L132.1 241.7L132.7 240.8L133.3 240L133.9 239.2L134.6 238.3L135.2 237.5L135.8 236.7L136.4 235.8L137 235L137.6 234.2L138.2 233.3L138.8 232.5L139.4 231.7L140.1 230.8L140.7 230L141.3 229.2L141.9 228.3L142.5 227.5L143.1 226.7L143.7 225.8L144.3 225L144.9 224.2L145.6 223.3L146.2 222.5L146.8 221.7L147.4 220.8L148 220L148.6 219.2L149.2 218.3L149.8 217.5L150.4 216.7L151.1 215.8L151.7 215L152.3 214.2L152.9 213.3L153.5 212.5L154.1 211.7L154.7 210.8L155.3 210L155.9 209.2L156.6 208.3L157.2 207.5L157.8 206.7L158.4 205.8L159 205L159.6 204.2L160.2 203.3L160.8 202.5L161.4 201.7L162.1 200.8L162.7 200L163.3 199.2L163.9 198.3L164.5 197.5L165.1 196.7L165.7 195.8L166.3 195L166.9 194.2L167.6 193.3L168.2 192.5L168.8 191.7L169.4 190.8L170 190L170.6 189.2L171.2 188.3L171.8 187.5L172.4 186.7L173.1 185.8L173.7 185L174.3 184.2L174.9 183.3L175.5 182.5L176.1 181.7L176.7 180.8L177.3 180L177.9 179.2L178.6 178.3L179.2 177.5L179.8 176.7L180.4 175.8L181 175L181.6 174.2L182.2 173.3L182.8 172.5L183.4 171.7L184.1 170.8L184.7 170L185.3 169.2L185.9 168.3L186.5 167.5L187.1 166.7L187.7 165.8L188.3 165L188.9 164.2L189.6 163.3L190.2 162.5L190.8 161.7L191.4 160.8L192 160L192.6 159.2L193.2 158.3L193.8 157.5L194.4 156.7L195.1 155.8L195.7 155L196.3 154.2L196.9 153.3L197.5 152.5L198.1 151.7L198.7 150.8L199.3 150L199.9 149.2L200.6 148.3L201.2 147.5L201.8 146.7L202.4 145.8L203 145L203.6 144.2L204.2 143.3L204.8 142.5L205.4 141.7L206.1 140.8L206.7 140L207.3 139.2L207.9 138.3L208.5 137.5L209.1 136.7L209.7 135.8L210.3 135L210.9 134.2L211.6 133.3L212.2 132.5L212.8 131.7L213.4 130.8L214 130L214.6 129.2L215.2 128.3L215.8 127.5L216.4 126.7L217.1 125.8L217.7 125L218.3 124.2L218.9 123.3L219.5 122.5L220.1 121.7L220.7 120.8L221.3 120L221.9 119.2L222.6 118.3L223.2 117.5L223.8 116.7L224.4 115.8L225 115L225.6 114.2L226.2 113.3L226.8 112.5L227.4 111.7L228.1 110.8L228.7 110L229.3 109.2L229.9 108.3L230.5 107.5L231.1 106.7L231.7 105.8L232.3 105L232.9 104.2L233.6 103.3L234.2 102.5L234.8 101.7L235.4 100.8L236 100L236.6 99.2L237.2 98.3L237.8 97.5L238.4 96.7L239.1 95.8L239.7 95L240.3 94.2L240.9 93.3L241.5 92.5L242.1 91.7L242.7 90.8L243.3 90"/>
<path class="curve" data-fn="line:0,8" d="M243.3 90L243.6 90L243.9 90L244.2 90L244.6 90L244.9 90L245.2 90L245.5 90L245.8 90L246.1 90L246.4 90L246.7 90L247 90L247.3 90L247.6 90L247.9 90L248.2 90L248.5 90L248.8 90L249.1 90L249.4 90L249.7 90L250.1 90L250.4 90L250.7 90L251 90L251.3 90L251.6 90L251.9 90L252.2 90L252.5 90L252.8 90L253.1 90L253.4 90L253.7 90L254 90L254.3 90L254.6 90L254.9 90L255.3 90L255.6 90L255.9 90L256.2 90L256.5 90L256.8 90L257.1 90L257.4 90L257.7 90L258 90L258.3 90L258.6 90L258.9 90L259.2 90L259.5 90L259.8 90L260.1 90L260.4 90L260.8 90L261.1 90L261.4 90L261.7 90L262 90L262.3 90L262.6 90L262.9 90L263.2 90L263.5 90L263.8 90L264.1 90L264.4 90L264.7 90L265 90L265.3 90L265.6 90L265.9 90L266.2 90L266.6 90L266.9 90L267.2 90L267.5 90L267.8 90L268.1 90L268.4 90L268.7 90L269 90L269.3 90L269.6 90L269.9 90L270.2 90L270.5 90L270.8 90L271.1 90L271.4 90L271.8 90L272.1 90L272.4 90L272.7 90L273 90L273.3 90L273.6 90L273.9 90L274.2 90L274.5 90L274.8 90L275.1 90L275.4 90L275.7 90L276 90L276.3 90L276.6 90L276.9 90L277.2 90L277.6 90L277.9 90L278.2 90L278.5 90L278.8 90L279.1 90L279.4 90L279.7 90L280 90L280.3 90L280.6 90L280.9 90L281.2 90L281.5 90L281.8 90L282.1 90L282.4 90L282.8 90L283.1 90L283.4 90L283.7 90L284 90L284.3 90L284.6 90L284.9 90L285.2 90L285.5 90L285.8 90L286.1 90L286.4 90L286.7 90L287 90L287.3 90L287.6 90L287.9 90L288.2 90L288.6 90L288.9 90L289.2 90L289.5 90L289.8 90L290.1 90L290.4 90L290.7 90L291 90L291.3 90L291.6 90L291.9 90L292.2 90L292.5 90L292.8 90L293.1 90L293.4 90L293.8 90L294.1 90L294.4 90L294.7 90L295 90L295.3 90L295.6 90L295.9 90L296.2 90L296.5 90L296.8 90L297.1 90L297.4 90L297.7 90L298 90L298.3 90L298.6 90L298.9 90L299.2 90L299.6 90L299.9 90L300.2 90L300.5 90L300.8 90L301.1 90L301.4 90L301.7 90L302 90L302.3 90L302.6 90L302.9 90L303.2 90L303.5 90L303.8 90L304.1 90L304.4 90L304.8 90L305.1 90L305.4 90L305.7 90L306 90L306.3 90L306.6 90L306.9 90L307.2 90L307.5 90L307.8 90L308.1 90L308.4 90L308.7 90L309 90L309.3 90L309.6 90L309.9 90L310.2 90L310.6 90L310.9 90L311.2 90L311.5 90L311.8 90L312.1 90L312.4 90L312.7 90L313 90L313.3 90L313.6 90L313.9 90L314.2 90L314.5 90L314.8 90L315.1 90L315.4 90L315.8 90L316.1 90L316.4 90L316.7 90"/>
<path class="curve" data-fn="line:-2,20" d="M316.7 90L317.3 90.8L317.9 91.7L318.5 92.5L319.1 93.3L319.7 94.2L320.3 95L320.9 95.8L321.6 96.7L322.2 97.5L322.8 98.3L323.4 99.2L324 100L324.6 100.8L325.2 101.7L325.8 102.5L326.4 103.3L327.1 104.2L327.7 105L328.3 105.8L328.9 106.7L329.5 107.5L330.1 108.3L330.7 109.2L331.3 110L331.9 110.8L332.6 111.7L333.2 112.5L333.8 113.3L334.4 114.2L335 115L335.6 115.8L336.2 116.7L336.8 117.5L337.4 118.3L338.1 119.2L338.7 120L339.3 120.8L339.9 121.7L340.5 122.5L341.1 123.3L341.7 124.2L342.3 125L342.9 125.8L343.6 126.7L344.2 127.5L344.8 128.3L345.4 129.2L346 130L346.6 130.8L347.2 131.7L347.8 132.5L348.4 133.3L349.1 134.2L349.7 135L350.3 135.8L350.9 136.7L351.5 137.5L352.1 138.3L352.7 139.2L353.3 140L353.9 140.8L354.6 141.7L355.2 142.5L355.8 143.3L356.4 144.2L357 145L357.6 145.8L358.2 146.7L358.8 147.5L359.4 148.3L360.1 149.2L360.7 150L361.3 150.8L361.9 151.7L362.5 152.5L363.1 153.3L363.7 154.2L364.3 155L364.9 155.8L365.6 156.7L366.2 157.5L366.8 158.3L367.4 159.2L368 160L368.6 160.8L369.2 161.7L369.8 162.5L370.4 163.3L371.1 164.2L371.7 165L372.3 165.8L372.9 166.7L373.5 167.5L374.1 168.3L374.7 169.2L375.3 170L375.9 170.8L376.6 171.7L377.2 172.5L377.8 173.3L378.4 174.2L379 175L379.6 175.8L380.2 176.7L380.8 177.5L381.4 178.3L382.1 179.2L382.7 180L383.3 180.8L383.9 181.7L384.5 182.5L385.1 183.3L385.7 184.2L386.3 185L386.9 185.8L387.6 186.7L388.2 187.5L388.8 188.3L389.4 189.2L390 190L390.6 190.8L391.2 191.7L391.8 192.5L392.4 193.3L393.1 194.2L393.7 195L394.3 195.8L394.9 196.7L395.5 197.5L396.1 198.3L396.7 199.2L397.3 200L397.9 200.8L398.6 201.7L399.2 202.5L399.8 203.3L400.4 204.2L401 205L401.6 205.8L402.2 206.7L402.8 207.5L403.4 208.3L404.1 209.2L404.7 210L405.3 210.8L405.9 211.7L406.5 212.5L407.1 213.3L407.7 214.2L408.3 215L408.9 215.8L409.6 216.7L410.2 217.5L410.8 218.3L411.4 219.2L412 220L412.6 220.8L413.2 221.7L413.8 222.5L414.4 223.3L415.1 224.2L415.7 225L416.3 225.8L416.9 226.7L417.5 227.5L418.1 228.3L418.7 229.2L419.3 230L419.9 230.8L420.6 231.7L421.2 232.5L421.8 233.3L422.4 234.2L423 235L423.6 235.8L424.2 236.7L424.8 237.5L425.4 238.3L426.1 239.2L426.7 240L427.3 240.8L427.9 241.7L428.5 242.5L429.1 243.3L429.7 244.2L430.3 245L430.9 245.8L431.6 246.7L432.2 247.5L432.8 248.3L433.4 249.2L434 250L434.6 250.8L435.2 251.7L435.8 252.5L436.4 253.3L437.1 254.2L437.7 255L438.3 255.8L438.9 256.7L439.5 257.5L440.1 258.3L440.7 259.2L441.3 260L441.9 260.8L442.6 261.7L443.2 262.5L443.8 263.3L444.4 264.2L445 265L445.6 265.8L446.2 266.7L446.8 267.5L447.4 268.3L448.1 269.2L448.7 270L449.3 270.8L449.9 271.7L450.5 272.5L451.1 273.3L451.7 274.2L452.3 275L452.9 275.8L453.6 276.7L454.2 277.5L454.8 278.3L455.4 279.2L456 280L456.6 280.8L457.2 281.7L457.8 282.5L458.4 283.3L459.1 284.2L459.7 285L460.3 285.8L460.9 286.7L461.5 287.5L462.1 288.3L462.7 289.2L463.3 290"/>
<circle class="point" data-id="out" cx="243.3" cy="90" r="4.6"/>
<circle class="point" data-id="rest" cx="316.7" cy="90" r="4.6"/>
<circle class="point" data-id="home" cx="463.3" cy="290" r="4.6"/>
<text class="label label-sm label-work" x="178" y="208" text-anchor="start">v = +2</text>
<text class="label label-sm label-work" x="280" y="80" text-anchor="middle">v = 0</text>
<text class="label label-sm label-work" x="398" y="190" text-anchor="start">v = −2</text>
<text class="label label-sm" x="235.3" y="84" text-anchor="end">(4, 8)</text>
</g>
</svg>
<figcaption><strong>On an s–t graph the gradient is the velocity.</strong> Stage 1: 8 m in 4 s, v = +2. Stage 2: flat, at rest. Stage 3: −8 m in 4 s, v = −2. The particle ends where it started, so the displacement is 0 while the distance is 16 m.</figcaption>
</figure>

<figure class="graph" id="fig-m1-tangent">
<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="The curve s equals t squared. The dashed chord from P(2, 4) to Q(4, 16) has gradient 6, the average velocity over those two seconds. The solid tangent at P has gradient 4, the instantaneous velocity at t equals 2.">
<g class="panel" data-frame="-0.5 5 -2 18 60 40 440 330">
<path class="axis" d="M60 337H500"/>
<path class="axis" d="M100 370V40"/>
<path class="axis-head" d="M507 337L497 332.5L497 341.5Z"/>
<path class="axis-head" d="M100 33L95.5 43L104.5 43Z"/>
<text class="label label-sm" x="504" y="357" text-anchor="end">t (s)</text>
<text class="label label-sm" x="110" y="44">s (m)</text>
<path class="tick" d="M180 333.5V340.5"/>
<text class="tick-num" x="180" y="355" text-anchor="middle">1</text>
<path class="tick" d="M260 333.5V340.5"/>
<text class="tick-num" x="260" y="355" text-anchor="middle">2</text>
<path class="tick" d="M340 333.5V340.5"/>
<text class="tick-num" x="340" y="355" text-anchor="middle">3</text>
<path class="tick" d="M420 333.5V340.5"/>
<text class="tick-num" x="420" y="355" text-anchor="middle">4</text>
<path class="tick" d="M96.5 271H103.5"/>
<text class="tick-num" x="89" y="275" text-anchor="end">4</text>
<path class="tick" d="M96.5 73H103.5"/>
<text class="tick-num" x="89" y="77" text-anchor="end">16</text>
<text class="tick-num" x="92" y="354" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,0,0" d="M100 337Q268 337 436 45.9"/>
<path class="curve-3" data-fn="line:6,-8" d="M220 320.5L221 319.3L222 318L223 316.8L224 315.6L225 314.3L226 313.1L227 311.8L228 310.6L229 309.4L230 308.1L231 306.9L232 305.7L233 304.4L234 303.2L235 301.9L236 300.7L237 299.5L238 298.2L239 297L240 295.8L241 294.5L242 293.3L243 292L244 290.8L245 289.6L246 288.3L247 287.1L248 285.8L249 284.6L250 283.4L251 282.1L252 280.9L253 279.7L254 278.4L255 277.2L256 276L257 274.7L258 273.5L259 272.2L260 271L261 269.8L262 268.5L263 267.3L264 266.1L265 264.8L266 263.6L267 262.3L268 261.1L269 259.9L270 258.6L271 257.4L272 256.1L273 254.9L274 253.7L275 252.4L276 251.2L277 250L278 248.7L279 247.5L280 246.2L281 245L282 243.8L283 242.5L284 241.3L285 240.1L286 238.8L287 237.6L288 236.3L289 235.1L290 233.9L291 232.6L292 231.4L293 230.2L294 228.9L295 227.7L296 226.4L297 225.2L298 224L299 222.7L300 221.5L301 220.3L302 219L303 217.8L304 216.6L305 215.3L306 214.1L307 212.8L308 211.6L309 210.4L310 209.1L311 207.9L312 206.7L313 205.4L314 204.2L315 202.9L316 201.7L317 200.5L318 199.2L319 198L320 196.8L321 195.5L322 194.3L323 193L324 191.8L325 190.6L326 189.3L327 188.1L328 186.8L329 185.6L330 184.4L331 183.1L332 181.9L333 180.7L334 179.4L335 178.2L336 176.9L337 175.7L338 174.5L339 173.2L340 172L341 170.8L342 169.5L343 168.3L344 167.1L345 165.8L346 164.6L347 163.3L348 162.1L349 160.9L350 159.6L351 158.4L352 157.2L353 155.9L354 154.7L355 153.4L356 152.2L357 151L358 149.7L359 148.5L360 147.2L361 146L362 144.8L363 143.5L364 142.3L365 141.1L366 139.8L367 138.6L368 137.3L369 136.1L370 134.9L371 133.6L372 132.4L373 131.2L374 129.9L375 128.7L376 127.4L377 126.2L378 125L379 123.7L380 122.5L381 121.3L382 120L383 118.8L384 117.6L385 116.3L386 115.1L387 113.8L388 112.6L389 111.4L390 110.1L391 108.9L392 107.7L393 106.4L394 105.2L395 103.9L396 102.7L397 101.5L398 100.2L399 99L400 97.8L401 96.5L402 95.3L403 94L404 92.8L405 91.6L406 90.3L407 89.1L408 87.8L409 86.6L410 85.4L411 84.1L412 82.9L413 81.7L414 80.4L415 79.2L416 77.9L417 76.7L418 75.5L419 74.2L420 73L421 71.8L422 70.5L423 69.3L424 68.1L425 66.8L426 65.6L427 64.3L428 63.1L429 61.9L430 60.6L431 59.4L432 58.1L433 56.9L434 55.7L435 54.4L436 53.2L437 52L438 50.7L439 49.5L440 48.2L441 47L442 45.8L443 44.5L444 43.3L445 42.1L446 40.8L446.7 40"/>
<path class="curve-2" data-fn="line:4,-4" d="M156 356.8L156.9 356.1L157.8 355.3L158.7 354.6L159.6 353.8L160.5 353.1L161.4 352.3L162.3 351.6L163.2 350.9L164.1 350.1L165 349.4L165.9 348.6L166.8 347.9L167.7 347.1L168.6 346.4L169.5 345.7L170.4 344.9L171.3 344.2L172.2 343.4L173.1 342.7L174 341.9L174.9 341.2L175.8 340.5L176.7 339.7L177.6 339L178.5 338.2L179.4 337.5L180.3 336.8L181.2 336L182.1 335.3L183 334.5L183.9 333.8L184.8 333L185.7 332.3L186.6 331.6L187.5 330.8L188.4 330.1L189.3 329.3L190.2 328.6L191.1 327.8L192 327.1L192.9 326.4L193.8 325.6L194.7 324.9L195.6 324.1L196.5 323.4L197.4 322.6L198.3 321.9L199.2 321.2L200.1 320.4L201 319.7L201.9 318.9L202.8 318.2L203.7 317.4L204.6 316.7L205.5 316L206.4 315.2L207.3 314.5L208.2 313.7L209.1 313L210 312.2L210.9 311.5L211.8 310.8L212.7 310L213.6 309.3L214.5 308.5L215.4 307.8L216.3 307.1L217.2 306.3L218.1 305.6L219 304.8L219.9 304.1L220.8 303.3L221.7 302.6L222.6 301.9L223.5 301.1L224.4 300.4L225.3 299.6L226.2 298.9L227.1 298.1L228 297.4L228.9 296.7L229.8 295.9L230.7 295.2L231.6 294.4L232.5 293.7L233.4 292.9L234.3 292.2L235.2 291.5L236.1 290.7L237 290L237.9 289.2L238.8 288.5L239.7 287.7L240.6 287L241.5 286.3L242.4 285.5L243.3 284.8L244.2 284L245.1 283.3L246 282.5L246.9 281.8L247.8 281.1L248.7 280.3L249.6 279.6L250.5 278.8L251.4 278.1L252.3 277.4L253.2 276.6L254.1 275.9L255 275.1L255.9 274.4L256.8 273.6L257.7 272.9L258.6 272.2L259.5 271.4L260.4 270.7L261.3 269.9L262.2 269.2L263.1 268.4L264 267.7L264.9 267L265.8 266.2L266.7 265.5L267.6 264.7L268.5 264L269.4 263.2L270.3 262.5L271.2 261.8L272.1 261L273 260.3L273.9 259.5L274.8 258.8L275.7 258L276.6 257.3L277.5 256.6L278.4 255.8L279.3 255.1L280.2 254.3L281.1 253.6L282 252.8L282.9 252.1L283.8 251.4L284.7 250.6L285.6 249.9L286.5 249.1L287.4 248.4L288.3 247.7L289.2 246.9L290.1 246.2L291 245.4L291.9 244.7L292.8 243.9L293.7 243.2L294.6 242.5L295.5 241.7L296.4 241L297.3 240.2L298.2 239.5L299.1 238.7L300 238L300.9 237.3L301.8 236.5L302.7 235.8L303.6 235L304.5 234.3L305.4 233.5L306.3 232.8L307.2 232.1L308.1 231.3L309 230.6L309.9 229.8L310.8 229.1L311.7 228.3L312.6 227.6L313.5 226.9L314.4 226.1L315.3 225.4L316.2 224.6L317.1 223.9L318 223.1L318.9 222.4L319.8 221.7L320.7 220.9L321.6 220.2L322.5 219.4L323.4 218.7L324.3 218L325.2 217.2L326.1 216.5L327 215.7L327.9 215L328.8 214.2L329.7 213.5L330.6 212.8L331.5 212L332.4 211.3L333.3 210.5L334.2 209.8L335.1 209L336 208.3L336.9 207.6L337.8 206.8L338.7 206.1L339.6 205.3L340.5 204.6L341.4 203.8L342.3 203.1L343.2 202.4L344.1 201.6L345 200.9L345.9 200.1L346.8 199.4L347.7 198.6L348.6 197.9L349.5 197.2L350.4 196.4L351.3 195.7L352.2 194.9L353.1 194.2L354 193.5L354.9 192.7L355.8 192L356.7 191.2L357.6 190.5L358.5 189.7L359.4 189L360.3 188.3L361.2 187.5L362.1 186.8L363 186L363.9 185.3L364.8 184.5L365.7 183.8L366.6 183.1L367.5 182.3L368.4 181.6L369.3 180.8L370.2 180.1L371.1 179.3L372 178.6"/>
<circle class="point-key" data-id="P" cx="260" cy="271" r="4.6"/>
<circle class="point" data-id="Q" cx="420" cy="73" r="4.6"/>
<text class="label label-sm" x="268" y="289" text-anchor="start">P(2, 4)</text>
<text class="label label-sm" x="412" y="77" text-anchor="end">Q(4, 16)</text>
<text class="label label-sm label-work" x="348" y="221.8" text-anchor="start">chord PQ: average v = 12/2 = 6</text>
<text class="label label-sm" x="160" y="246.2" text-anchor="start">tangent at P: v = 4</text>
</g>
</svg>
<figcaption><strong>Average velocity = gradient of the chord; instantaneous velocity = gradient of the tangent.</strong> Between t = 2 and 4: (16 − 4)/(4 − 2) = 6 m/s. At t = 2 itself: ds/dt = 2t = 4 m/s. Move Q towards P and the chord gradient tends to the tangent gradient.</figcaption>
</figure>

### 1.5 — Velocity–time graphs and multi-stage problems

A graph of velocity $v$ against time $t$ tells you two things:
- the **gradient is the acceleration**;
- the **area between the graph and the time axis is the displacement**.

Area above the axis is positive displacement. Area below the axis is negative: the object is moving backwards. For the **total distance**, split the area wherever the graph crosses the axis and add the sizes of all the pieces.

A multi-stage $v$–$t$ graph is often a trapezium: speed up, cruise, slow down. Split it into triangles, rectangles and trapezia and add their areas (Example 7). If the graph crosses the axis inside a stage, split there too (Example 8).

<figure class="graph" id="fig-m1-vt-trapezium">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph shaped like a trapezium: velocity rises from 0 to 8 m/s over 4 s, stays at 8 m/s until t equals 10, then falls to 0 at t equals 12. The three shaded pieces have areas 16, 48 and 8.">
<g class="panel" data-frame="-1 13 -2 11 60 40 440 300">
<polygon class="shade" points="91.4,293.8 217.1,109.2 217.1,293.8"/>
<polygon class="shade-2" points="217.1,293.8 217.1,109.2 405.7,109.2 405.7,293.8"/>
<polygon class="shade" points="405.7,293.8 405.7,109.2 468.6,293.8"/>
<path class="axis" d="M60 293.8H500"/>
<path class="axis" d="M91.4 340V40"/>
<path class="axis-head" d="M507 293.8L497 289.3L497 298.3Z"/>
<path class="axis-head" d="M91.4 33L86.9 43L95.9 43Z"/>
<text class="label label-sm" x="504" y="313.8" text-anchor="end">t (s)</text>
<text class="label label-sm" x="101.4" y="44">v (m/s)</text>
<path class="tick" d="M217.1 290.3V297.3"/>
<text class="tick-num" x="217.1" y="311.8" text-anchor="middle">4</text>
<path class="tick" d="M405.7 290.3V297.3"/>
<text class="tick-num" x="405.7" y="311.8" text-anchor="middle">10</text>
<path class="tick" d="M468.6 290.3V297.3"/>
<text class="tick-num" x="468.6" y="311.8" text-anchor="middle">12</text>
<path class="tick" d="M87.9 109.2H94.9"/>
<text class="tick-num" x="80.4" y="113.2" text-anchor="end">8</text>
<text class="tick-num" x="83.4" y="310.8" text-anchor="end">0</text>
<path class="curve" data-fn="line:2,0" d="M91.4 293.8L92 293.1L92.5 292.3L93 291.5L93.5 290.8L94 290L94.6 289.2L95.1 288.5L95.6 287.7L96.1 286.9L96.7 286.2L97.2 285.4L97.7 284.6L98.2 283.8L98.8 283.1L99.3 282.3L99.8 281.5L100.3 280.8L100.9 280L101.4 279.2L101.9 278.5L102.4 277.7L103 276.9L103.5 276.2L104 275.4L104.5 274.6L105 273.8L105.6 273.1L106.1 272.3L106.6 271.5L107.1 270.8L107.7 270L108.2 269.2L108.7 268.5L109.2 267.7L109.8 266.9L110.3 266.2L110.8 265.4L111.3 264.6L111.9 263.8L112.4 263.1L112.9 262.3L113.4 261.5L114 260.8L114.5 260L115 259.2L115.5 258.5L116 257.7L116.6 256.9L117.1 256.2L117.6 255.4L118.1 254.6L118.7 253.8L119.2 253.1L119.7 252.3L120.2 251.5L120.8 250.8L121.3 250L121.8 249.2L122.3 248.5L122.9 247.7L123.4 246.9L123.9 246.2L124.4 245.4L125 244.6L125.5 243.8L126 243.1L126.5 242.3L127 241.5L127.6 240.8L128.1 240L128.6 239.2L129.1 238.5L129.7 237.7L130.2 236.9L130.7 236.2L131.2 235.4L131.8 234.6L132.3 233.8L132.8 233.1L133.3 232.3L133.9 231.5L134.4 230.8L134.9 230L135.4 229.2L136 228.5L136.5 227.7L137 226.9L137.5 226.2L138 225.4L138.6 224.6L139.1 223.8L139.6 223.1L140.1 222.3L140.7 221.5L141.2 220.8L141.7 220L142.2 219.2L142.8 218.5L143.3 217.7L143.8 216.9L144.3 216.2L144.9 215.4L145.4 214.6L145.9 213.8L146.4 213.1L147 212.3L147.5 211.5L148 210.8L148.5 210L149 209.2L149.6 208.5L150.1 207.7L150.6 206.9L151.1 206.2L151.7 205.4L152.2 204.6L152.7 203.8L153.2 203.1L153.8 202.3L154.3 201.5L154.8 200.8L155.3 200L155.9 199.2L156.4 198.5L156.9 197.7L157.4 196.9L158 196.2L158.5 195.4L159 194.6L159.5 193.8L160 193.1L160.6 192.3L161.1 191.5L161.6 190.8L162.1 190L162.7 189.2L163.2 188.5L163.7 187.7L164.2 186.9L164.8 186.2L165.3 185.4L165.8 184.6L166.3 183.8L166.9 183.1L167.4 182.3L167.9 181.5L168.4 180.8L169 180L169.5 179.2L170 178.5L170.5 177.7L171 176.9L171.6 176.2L172.1 175.4L172.6 174.6L173.1 173.8L173.7 173.1L174.2 172.3L174.7 171.5L175.2 170.8L175.8 170L176.3 169.2L176.8 168.5L177.3 167.7L177.9 166.9L178.4 166.2L178.9 165.4L179.4 164.6L180 163.8L180.5 163.1L181 162.3L181.5 161.5L182 160.8L182.6 160L183.1 159.2L183.6 158.5L184.1 157.7L184.7 156.9L185.2 156.2L185.7 155.4L186.2 154.6L186.8 153.8L187.3 153.1L187.8 152.3L188.3 151.5L188.9 150.8L189.4 150L189.9 149.2L190.4 148.5L191 147.7L191.5 146.9L192 146.2L192.5 145.4L193 144.6L193.6 143.8L194.1 143.1L194.6 142.3L195.1 141.5L195.7 140.8L196.2 140L196.7 139.2L197.2 138.5L197.8 137.7L198.3 136.9L198.8 136.2L199.3 135.4L199.9 134.6L200.4 133.8L200.9 133.1L201.4 132.3L202 131.5L202.5 130.8L203 130L203.5 129.2L204 128.5L204.6 127.7L205.1 126.9L205.6 126.2L206.1 125.4L206.7 124.6L207.2 123.8L207.7 123.1L208.2 122.3L208.8 121.5L209.3 120.8L209.8 120L210.3 119.2L210.9 118.5L211.4 117.7L211.9 116.9L212.4 116.2L213 115.4L213.5 114.6L214 113.8L214.5 113.1L215 112.3L215.6 111.5L216.1 110.8L216.6 110L217.1 109.2"/>
<path class="curve" data-fn="line:0,8" d="M217.1 109.2L217.9 109.2L218.7 109.2L219.5 109.2L220.3 109.2L221.1 109.2L221.9 109.2L222.6 109.2L223.4 109.2L224.2 109.2L225 109.2L225.8 109.2L226.6 109.2L227.4 109.2L228.1 109.2L228.9 109.2L229.7 109.2L230.5 109.2L231.3 109.2L232.1 109.2L232.9 109.2L233.6 109.2L234.4 109.2L235.2 109.2L236 109.2L236.8 109.2L237.6 109.2L238.4 109.2L239.1 109.2L239.9 109.2L240.7 109.2L241.5 109.2L242.3 109.2L243.1 109.2L243.9 109.2L244.6 109.2L245.4 109.2L246.2 109.2L247 109.2L247.8 109.2L248.6 109.2L249.4 109.2L250.1 109.2L250.9 109.2L251.7 109.2L252.5 109.2L253.3 109.2L254.1 109.2L254.9 109.2L255.6 109.2L256.4 109.2L257.2 109.2L258 109.2L258.8 109.2L259.6 109.2L260.4 109.2L261.1 109.2L261.9 109.2L262.7 109.2L263.5 109.2L264.3 109.2L265.1 109.2L265.9 109.2L266.6 109.2L267.4 109.2L268.2 109.2L269 109.2L269.8 109.2L270.6 109.2L271.4 109.2L272.1 109.2L272.9 109.2L273.7 109.2L274.5 109.2L275.3 109.2L276.1 109.2L276.9 109.2L277.6 109.2L278.4 109.2L279.2 109.2L280 109.2L280.8 109.2L281.6 109.2L282.4 109.2L283.1 109.2L283.9 109.2L284.7 109.2L285.5 109.2L286.3 109.2L287.1 109.2L287.9 109.2L288.6 109.2L289.4 109.2L290.2 109.2L291 109.2L291.8 109.2L292.6 109.2L293.4 109.2L294.1 109.2L294.9 109.2L295.7 109.2L296.5 109.2L297.3 109.2L298.1 109.2L298.9 109.2L299.6 109.2L300.4 109.2L301.2 109.2L302 109.2L302.8 109.2L303.6 109.2L304.4 109.2L305.1 109.2L305.9 109.2L306.7 109.2L307.5 109.2L308.3 109.2L309.1 109.2L309.9 109.2L310.6 109.2L311.4 109.2L312.2 109.2L313 109.2L313.8 109.2L314.6 109.2L315.4 109.2L316.1 109.2L316.9 109.2L317.7 109.2L318.5 109.2L319.3 109.2L320.1 109.2L320.9 109.2L321.6 109.2L322.4 109.2L323.2 109.2L324 109.2L324.8 109.2L325.6 109.2L326.4 109.2L327.1 109.2L327.9 109.2L328.7 109.2L329.5 109.2L330.3 109.2L331.1 109.2L331.9 109.2L332.6 109.2L333.4 109.2L334.2 109.2L335 109.2L335.8 109.2L336.6 109.2L337.4 109.2L338.1 109.2L338.9 109.2L339.7 109.2L340.5 109.2L341.3 109.2L342.1 109.2L342.9 109.2L343.6 109.2L344.4 109.2L345.2 109.2L346 109.2L346.8 109.2L347.6 109.2L348.4 109.2L349.1 109.2L349.9 109.2L350.7 109.2L351.5 109.2L352.3 109.2L353.1 109.2L353.9 109.2L354.6 109.2L355.4 109.2L356.2 109.2L357 109.2L357.8 109.2L358.6 109.2L359.4 109.2L360.1 109.2L360.9 109.2L361.7 109.2L362.5 109.2L363.3 109.2L364.1 109.2L364.9 109.2L365.6 109.2L366.4 109.2L367.2 109.2L368 109.2L368.8 109.2L369.6 109.2L370.4 109.2L371.1 109.2L371.9 109.2L372.7 109.2L373.5 109.2L374.3 109.2L375.1 109.2L375.9 109.2L376.6 109.2L377.4 109.2L378.2 109.2L379 109.2L379.8 109.2L380.6 109.2L381.4 109.2L382.1 109.2L382.9 109.2L383.7 109.2L384.5 109.2L385.3 109.2L386.1 109.2L386.9 109.2L387.6 109.2L388.4 109.2L389.2 109.2L390 109.2L390.8 109.2L391.6 109.2L392.4 109.2L393.1 109.2L393.9 109.2L394.7 109.2L395.5 109.2L396.3 109.2L397.1 109.2L397.9 109.2L398.6 109.2L399.4 109.2L400.2 109.2L401 109.2L401.8 109.2L402.6 109.2L403.4 109.2L404.1 109.2L404.9 109.2L405.7 109.2"/>
<path class="curve" data-fn="line:-4,48" d="M405.7 109.2L406 110L406.2 110.8L406.5 111.5L406.8 112.3L407 113.1L407.3 113.8L407.5 114.6L407.8 115.4L408.1 116.2L408.3 116.9L408.6 117.7L408.9 118.5L409.1 119.2L409.4 120L409.6 120.8L409.9 121.5L410.2 122.3L410.4 123.1L410.7 123.8L411 124.6L411.2 125.4L411.5 126.2L411.7 126.9L412 127.7L412.3 128.5L412.5 129.2L412.8 130L413 130.8L413.3 131.5L413.6 132.3L413.8 133.1L414.1 133.8L414.4 134.6L414.6 135.4L414.9 136.2L415.1 136.9L415.4 137.7L415.7 138.5L415.9 139.2L416.2 140L416.5 140.8L416.7 141.5L417 142.3L417.2 143.1L417.5 143.8L417.8 144.6L418 145.4L418.3 146.2L418.5 146.9L418.8 147.7L419.1 148.5L419.3 149.2L419.6 150L419.9 150.8L420.1 151.5L420.4 152.3L420.6 153.1L420.9 153.8L421.2 154.6L421.4 155.4L421.7 156.2L422 156.9L422.2 157.7L422.5 158.5L422.7 159.2L423 160L423.3 160.8L423.5 161.5L423.8 162.3L424 163.1L424.3 163.8L424.6 164.6L424.8 165.4L425.1 166.2L425.4 166.9L425.6 167.7L425.9 168.5L426.1 169.2L426.4 170L426.7 170.8L426.9 171.5L427.2 172.3L427.5 173.1L427.7 173.8L428 174.6L428.2 175.4L428.5 176.2L428.8 176.9L429 177.7L429.3 178.5L429.5 179.2L429.8 180L430.1 180.8L430.3 181.5L430.6 182.3L430.9 183.1L431.1 183.8L431.4 184.6L431.6 185.4L431.9 186.2L432.2 186.9L432.4 187.7L432.7 188.5L433 189.2L433.2 190L433.5 190.8L433.7 191.5L434 192.3L434.3 193.1L434.5 193.8L434.8 194.6L435 195.4L435.3 196.2L435.6 196.9L435.8 197.7L436.1 198.5L436.4 199.2L436.6 200L436.9 200.8L437.1 201.5L437.4 202.3L437.7 203.1L437.9 203.8L438.2 204.6L438.5 205.4L438.7 206.2L439 206.9L439.2 207.7L439.5 208.5L439.8 209.2L440 210L440.3 210.8L440.5 211.5L440.8 212.3L441.1 213.1L441.3 213.8L441.6 214.6L441.9 215.4L442.1 216.2L442.4 216.9L442.6 217.7L442.9 218.5L443.2 219.2L443.4 220L443.7 220.8L444 221.5L444.2 222.3L444.5 223.1L444.7 223.8L445 224.6L445.3 225.4L445.5 226.2L445.8 226.9L446 227.7L446.3 228.5L446.6 229.2L446.8 230L447.1 230.8L447.4 231.5L447.6 232.3L447.9 233.1L448.1 233.8L448.4 234.6L448.7 235.4L448.9 236.2L449.2 236.9L449.5 237.7L449.7 238.5L450 239.2L450.2 240L450.5 240.8L450.8 241.5L451 242.3L451.3 243.1L451.5 243.8L451.8 244.6L452.1 245.4L452.3 246.2L452.6 246.9L452.9 247.7L453.1 248.5L453.4 249.2L453.6 250L453.9 250.8L454.2 251.5L454.4 252.3L454.7 253.1L455 253.8L455.2 254.6L455.5 255.4L455.7 256.2L456 256.9L456.3 257.7L456.5 258.5L456.8 259.2L457 260L457.3 260.8L457.6 261.5L457.8 262.3L458.1 263.1L458.4 263.8L458.6 264.6L458.9 265.4L459.1 266.2L459.4 266.9L459.7 267.7L459.9 268.5L460.2 269.2L460.5 270L460.7 270.8L461 271.5L461.2 272.3L461.5 273.1L461.8 273.8L462 274.6L462.3 275.4L462.5 276.2L462.8 276.9L463.1 277.7L463.3 278.5L463.6 279.2L463.9 280L464.1 280.8L464.4 281.5L464.6 282.3L464.9 283.1L465.2 283.8L465.4 284.6L465.7 285.4L466 286.2L466.2 286.9L466.5 287.7L466.7 288.5L467 289.2L467.3 290L467.5 290.8L467.8 291.5L468 292.3L468.3 293.1L468.6 293.8"/>
<circle class="point" data-id="p4" cx="217.1" cy="109.2" r="4.6"/>
<circle class="point" data-id="p10" cx="405.7" cy="109.2" r="4.6"/>
<circle class="point" data-id="p12" cx="468.6" cy="293.8" r="4.6"/>
<text class="label label-sm" x="173.1" y="238.5" text-anchor="middle">½ × 4 × 8 = 16</text>
<text class="label label-sm label-work" x="311.4" y="201.5" text-anchor="middle">6 × 8 = 48</text>
<text class="label label-sm" x="434" y="247.7" text-anchor="start">8</text>
<text class="label label-sm" x="138.6" y="127.7" text-anchor="start">a = +2</text>
<text class="label label-sm" x="446.6" y="164.6" text-anchor="start">a = −4</text>
</g>
</svg>
<figcaption><strong>Gradient = acceleration, area = displacement.</strong> Stage gradients: +2, 0 and (0 − 8)/(12 − 10) = −4 m/s². Areas: ½·4·8 = 16, 6·8 = 48, ½·2·8 = 8, so the total distance is 72 m.</figcaption>
</figure>

<figure class="graph" id="fig-m1-vt-signed">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A straight-line velocity–time graph from (0, 6) to (8, minus 10) crossing the time axis at t equals 3. The triangle above the axis has area 9 and the triangle below has area 25.">
<g class="panel" data-frame="-1 9 -12 8 60 40 440 300">
<polygon class="shade" points="104.0,160.0 104.0,70.0 236.0,160.0"/>
<polygon class="shade-2" points="236.0,160.0 456.0,310.0 456.0,160.0"/>
<path class="axis" d="M60 160H500"/>
<path class="axis" d="M104 340V40"/>
<path class="axis-head" d="M507 160L497 155.5L497 164.5Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="180" text-anchor="end">t (s)</text>
<text class="label label-sm" x="114" y="44">v (m/s)</text>
<path class="tick" d="M236 156.5V163.5"/>
<text class="tick-num" x="236" y="178" text-anchor="middle">3</text>
<path class="tick" d="M456 156.5V163.5"/>
<text class="tick-num" x="456" y="178" text-anchor="middle">8</text>
<path class="tick" d="M100.5 310H107.5"/>
<text class="tick-num" x="93" y="314" text-anchor="end">−10</text>
<path class="tick" d="M100.5 70H107.5"/>
<text class="tick-num" x="93" y="74" text-anchor="end">6</text>
<text class="tick-num" x="96" y="177" text-anchor="end">0</text>
<path class="curve" data-fn="line:-2,6" d="M104 70L105.5 71L106.9 72L108.4 73L109.9 74L111.3 75L112.8 76L114.3 77L115.7 78L117.2 79L118.7 80L120.1 81L121.6 82L123.1 83L124.5 84L126 85L127.5 86L128.9 87L130.4 88L131.9 89L133.3 90L134.8 91L136.3 92L137.7 93L139.2 94L140.7 95L142.1 96L143.6 97L145.1 98L146.5 99L148 100L149.5 101L150.9 102L152.4 103L153.9 104L155.3 105L156.8 106L158.3 107L159.7 108L161.2 109L162.7 110L164.1 111L165.6 112L167.1 113L168.5 114L170 115L171.5 116L172.9 117L174.4 118L175.9 119L177.3 120L178.8 121L180.3 122L181.7 123L183.2 124L184.7 125L186.1 126L187.6 127L189.1 128L190.5 129L192 130L193.5 131L194.9 132L196.4 133L197.9 134L199.3 135L200.8 136L202.3 137L203.7 138L205.2 139L206.7 140L208.1 141L209.6 142L211.1 143L212.5 144L214 145L215.5 146L216.9 147L218.4 148L219.9 149L221.3 150L222.8 151L224.3 152L225.7 153L227.2 154L228.7 155L230.1 156L231.6 157L233.1 158L234.5 159L236 160L237.5 161L238.9 162L240.4 163L241.9 164L243.3 165L244.8 166L246.3 167L247.7 168L249.2 169L250.7 170L252.1 171L253.6 172L255.1 173L256.5 174L258 175L259.5 176L260.9 177L262.4 178L263.9 179L265.3 180L266.8 181L268.3 182L269.7 183L271.2 184L272.7 185L274.1 186L275.6 187L277.1 188L278.5 189L280 190L281.5 191L282.9 192L284.4 193L285.9 194L287.3 195L288.8 196L290.3 197L291.7 198L293.2 199L294.7 200L296.1 201L297.6 202L299.1 203L300.5 204L302 205L303.5 206L304.9 207L306.4 208L307.9 209L309.3 210L310.8 211L312.3 212L313.7 213L315.2 214L316.7 215L318.1 216L319.6 217L321.1 218L322.5 219L324 220L325.5 221L326.9 222L328.4 223L329.9 224L331.3 225L332.8 226L334.3 227L335.7 228L337.2 229L338.7 230L340.1 231L341.6 232L343.1 233L344.5 234L346 235L347.5 236L348.9 237L350.4 238L351.9 239L353.3 240L354.8 241L356.3 242L357.7 243L359.2 244L360.7 245L362.1 246L363.6 247L365.1 248L366.5 249L368 250L369.5 251L370.9 252L372.4 253L373.9 254L375.3 255L376.8 256L378.3 257L379.7 258L381.2 259L382.7 260L384.1 261L385.6 262L387.1 263L388.5 264L390 265L391.5 266L392.9 267L394.4 268L395.9 269L397.3 270L398.8 271L400.3 272L401.7 273L403.2 274L404.7 275L406.1 276L407.6 277L409.1 278L410.5 279L412 280L413.5 281L414.9 282L416.4 283L417.9 284L419.3 285L420.8 286L422.3 287L423.7 288L425.2 289L426.7 290L428.1 291L429.6 292L431.1 293L432.5 294L434 295L435.5 296L436.9 297L438.4 298L439.9 299L441.3 300L442.8 301L444.3 302L445.7 303L447.2 304L448.7 305L450.1 306L451.6 307L453.1 308L454.5 309L456 310"/>
<circle class="point" data-id="start" cx="104" cy="70" r="4.6"/>
<circle class="point-key" data-id="turn" cx="236" cy="160" r="4.6"/>
<circle class="point" data-id="end" cx="456" cy="310" r="4.6"/>
<text class="label label-sm label-work" x="148" y="130" text-anchor="middle">+9</text>
<text class="label label-sm label-work" x="368" y="205" text-anchor="middle">−25</text>
<text class="label label-sm" x="244" y="150" text-anchor="start">v = 0 at t = 3</text>
<text class="label label-sm" x="448" y="314" text-anchor="end">(8, −10)</text>
</g>
</svg>
<figcaption><strong>Split at the crossing.</strong> v = 6 − 2t is zero at t = 3. Above: ½·3·6 = +9 m. Below: ½·5·10 = −25 m. Displacement = 9 − 25 = −16 m, but distance = 9 + 25 = 34 m: the particle turns round at t = 3.</figcaption>
</figure>

### 1.6 — Graphs with discontinuities

Sometimes the velocity changes **instantly**, for example when a ball bounces off a wall. This is called a **discontinuity**. On a **velocity–time** graph the line jumps straight up or down at that moment.

**Displacement can never jump.** An object cannot teleport, so its position changes smoothly even during a bounce. On a **displacement–time** graph the bounce shows as a **sharp corner**: the gradient changes suddenly, but the line itself is unbroken (Examples 9–10).

To find displacement or distance across a jump, treat it as a multi-stage problem. Split the motion at the jump and work out each stage. The jump itself lasts no time, so it adds no area.

**Average and instantaneous velocity on a curved $s$–$t$ graph.** On a curve the gradient changes from point to point. The **gradient of the chord** between two points is the *average* velocity over that interval; the **gradient of the tangent** at one point is the *instantaneous* velocity at that moment. For $s=t^2$: between $t=2$ and $t=4$ the average velocity is $\dfrac{16-4}{2}=6$ m/s, while at $t=2$ the instantaneous velocity is $\dfrac{ds}{dt}=2t=4$ m/s.

**Constructing a graph from a description.** Sketch one straight piece per stage. For an $s$–$t$ graph the gradient of each piece is that stage's velocity (flat = at rest, downhill = moving back). For a $v$–$t$ graph the gradient is that stage's acceleration and the areas give the displacements. Label the end of each stage with its time and value, and check that the final point agrees with any total given in the question.

**Unknown stage from a total-distance condition.** Sometimes the total distance is given, but the length of one stage is not. Use this fact: the total area under the $v$–$t$ graph equals the total distance. Example: a car speeds up from rest at $2\ \mathrm{m\,s^{-2}}$ for $5$ s. It reaches $10$ m/s and covers $25$ m. It then cruises for $T$ s. Then it brakes at $5\ \mathrm{m\,s^{-2}}$, which takes $2$ s and covers $10$ m. The total distance is $100$ m, so $25+10T+10=100$, and $T=6.5$ s.

**Inverse conditions and shared end points.** When two motions end at the same place or time, set their displacements equal and solve for the unknown. Example: car $A$ moves at a constant $12\ \mathrm{m\,s^{-1}}$; car $B$ starts from rest at the same point and instant with acceleration $a$. They meet after $8$ s: $12\times8=\tfrac12a\times8^2$, so $96=32a$ and $a=3\ \mathrm{m\,s^{-2}}$. At that moment $B$ has speed $3\times8=24$ m/s, twice $A$'s.

**Vertical motion with a common clock.** Take up as positive, so $a=-10\ \mathrm{m\,s^{-2}}$. Write each particle's height using the *same* time $t$. Then set the heights equal. Example: $A$ is thrown up at $20$ m/s from the ground. At the same moment, $B$ is dropped from $20$ m. So $h_A=20t-5t^2$ and $h_B=20-5t^2$. These are equal when $t=1$ s, at a height of $15$ m. $A$ is highest when $v=20-10t=0$, so at $t=2$ s (height $20$ m). It lands at $t=4$ s.

<figure class="graph graph--wide" id="fig-m1-discontinuity">
<svg viewBox="0 0 740 360" width="100%" role="img" aria-label="Left: a velocity–time graph that jumps instantly from plus 4 to minus 2 metres per second at t equals 3, when a ball hits a wall. Right: the matching displacement–time graph, which rises to 12 m at t equals 3 and then falls back to 0 at t equals 9 with a sharp corner at the wall.">
<g class="panel" data-frame="-1 10 -3 6 40 56 300 240">
<text class="panel-title" x="190" y="44" text-anchor="middle">v–t graph</text>
<path class="axis" d="M40 216H340"/>
<path class="axis" d="M67.3 296V56"/>
<path class="axis-head" d="M347 216L337 211.5L337 220.5Z"/>
<path class="axis-head" d="M67.3 49L62.8 59L71.8 59Z"/>
<text class="label label-sm" x="344" y="236" text-anchor="end">t (s)</text>
<text class="label label-sm" x="77.3" y="60">v</text>
<path class="tick" d="M149.1 212.5V219.5"/>
<text class="tick-num" x="149.1" y="234" text-anchor="middle">3</text>
<path class="tick" d="M312.7 212.5V219.5"/>
<text class="tick-num" x="312.7" y="234" text-anchor="middle">9</text>
<path class="tick" d="M63.8 109.3H70.8"/>
<text class="tick-num" x="56.3" y="113.3" text-anchor="end">4</text>
<path class="tick" d="M63.8 269.3H70.8"/>
<text class="tick-num" x="56.3" y="273.3" text-anchor="end">−2</text>
<text class="tick-num" x="59.3" y="233" text-anchor="end">0</text>
<path class="curve" data-fn="line:0,4" d="M67.3 109.3L67.6 109.3L68 109.3L68.3 109.3L68.6 109.3L69 109.3L69.3 109.3L69.7 109.3L70 109.3L70.3 109.3L70.7 109.3L71 109.3L71.4 109.3L71.7 109.3L72 109.3L72.4 109.3L72.7 109.3L73.1 109.3L73.4 109.3L73.8 109.3L74.1 109.3L74.4 109.3L74.8 109.3L75.1 109.3L75.5 109.3L75.8 109.3L76.1 109.3L76.5 109.3L76.8 109.3L77.2 109.3L77.5 109.3L77.8 109.3L78.2 109.3L78.5 109.3L78.9 109.3L79.2 109.3L79.5 109.3L79.9 109.3L80.2 109.3L80.6 109.3L80.9 109.3L81.2 109.3L81.6 109.3L81.9 109.3L82.3 109.3L82.6 109.3L83 109.3L83.3 109.3L83.6 109.3L84 109.3L84.3 109.3L84.7 109.3L85 109.3L85.3 109.3L85.7 109.3L86 109.3L86.4 109.3L86.7 109.3L87 109.3L87.4 109.3L87.7 109.3L88.1 109.3L88.4 109.3L88.8 109.3L89.1 109.3L89.4 109.3L89.8 109.3L90.1 109.3L90.5 109.3L90.8 109.3L91.1 109.3L91.5 109.3L91.8 109.3L92.2 109.3L92.5 109.3L92.8 109.3L93.2 109.3L93.5 109.3L93.9 109.3L94.2 109.3L94.5 109.3L94.9 109.3L95.2 109.3L95.6 109.3L95.9 109.3L96.2 109.3L96.6 109.3L96.9 109.3L97.3 109.3L97.6 109.3L98 109.3L98.3 109.3L98.6 109.3L99 109.3L99.3 109.3L99.7 109.3L100 109.3L100.3 109.3L100.7 109.3L101 109.3L101.4 109.3L101.7 109.3L102 109.3L102.4 109.3L102.7 109.3L103.1 109.3L103.4 109.3L103.8 109.3L104.1 109.3L104.4 109.3L104.8 109.3L105.1 109.3L105.5 109.3L105.8 109.3L106.1 109.3L106.5 109.3L106.8 109.3L107.2 109.3L107.5 109.3L107.8 109.3L108.2 109.3L108.5 109.3L108.9 109.3L109.2 109.3L109.5 109.3L109.9 109.3L110.2 109.3L110.6 109.3L110.9 109.3L111.2 109.3L111.6 109.3L111.9 109.3L112.3 109.3L112.6 109.3L113 109.3L113.3 109.3L113.6 109.3L114 109.3L114.3 109.3L114.7 109.3L115 109.3L115.3 109.3L115.7 109.3L116 109.3L116.4 109.3L116.7 109.3L117 109.3L117.4 109.3L117.7 109.3L118.1 109.3L118.4 109.3L118.8 109.3L119.1 109.3L119.4 109.3L119.8 109.3L120.1 109.3L120.5 109.3L120.8 109.3L121.1 109.3L121.5 109.3L121.8 109.3L122.2 109.3L122.5 109.3L122.8 109.3L123.2 109.3L123.5 109.3L123.9 109.3L124.2 109.3L124.5 109.3L124.9 109.3L125.2 109.3L125.6 109.3L125.9 109.3L126.3 109.3L126.6 109.3L126.9 109.3L127.3 109.3L127.6 109.3L128 109.3L128.3 109.3L128.6 109.3L129 109.3L129.3 109.3L129.7 109.3L130 109.3L130.3 109.3L130.7 109.3L131 109.3L131.4 109.3L131.7 109.3L132 109.3L132.4 109.3L132.7 109.3L133.1 109.3L133.4 109.3L133.8 109.3L134.1 109.3L134.4 109.3L134.8 109.3L135.1 109.3L135.5 109.3L135.8 109.3L136.1 109.3L136.5 109.3L136.8 109.3L137.2 109.3L137.5 109.3L137.8 109.3L138.2 109.3L138.5 109.3L138.9 109.3L139.2 109.3L139.5 109.3L139.9 109.3L140.2 109.3L140.6 109.3L140.9 109.3L141.2 109.3L141.6 109.3L141.9 109.3L142.3 109.3L142.6 109.3L143 109.3L143.3 109.3L143.6 109.3L144 109.3L144.3 109.3L144.7 109.3L145 109.3L145.3 109.3L145.7 109.3L146 109.3L146.4 109.3L146.7 109.3L147 109.3L147.4 109.3L147.7 109.3L148.1 109.3L148.4 109.3L148.8 109.3L149.1 109.3"/>
<path class="curve" data-fn="line:0,-2" d="M149.1 269.3L149.8 269.3L150.5 269.3L151.1 269.3L151.8 269.3L152.5 269.3L153.2 269.3L153.9 269.3L154.5 269.3L155.2 269.3L155.9 269.3L156.6 269.3L157.3 269.3L158 269.3L158.6 269.3L159.3 269.3L160 269.3L160.7 269.3L161.4 269.3L162 269.3L162.7 269.3L163.4 269.3L164.1 269.3L164.8 269.3L165.5 269.3L166.1 269.3L166.8 269.3L167.5 269.3L168.2 269.3L168.9 269.3L169.5 269.3L170.2 269.3L170.9 269.3L171.6 269.3L172.3 269.3L173 269.3L173.6 269.3L174.3 269.3L175 269.3L175.7 269.3L176.4 269.3L177 269.3L177.7 269.3L178.4 269.3L179.1 269.3L179.8 269.3L180.5 269.3L181.1 269.3L181.8 269.3L182.5 269.3L183.2 269.3L183.9 269.3L184.5 269.3L185.2 269.3L185.9 269.3L186.6 269.3L187.3 269.3L188 269.3L188.6 269.3L189.3 269.3L190 269.3L190.7 269.3L191.4 269.3L192 269.3L192.7 269.3L193.4 269.3L194.1 269.3L194.8 269.3L195.5 269.3L196.1 269.3L196.8 269.3L197.5 269.3L198.2 269.3L198.9 269.3L199.5 269.3L200.2 269.3L200.9 269.3L201.6 269.3L202.3 269.3L203 269.3L203.6 269.3L204.3 269.3L205 269.3L205.7 269.3L206.4 269.3L207 269.3L207.7 269.3L208.4 269.3L209.1 269.3L209.8 269.3L210.5 269.3L211.1 269.3L211.8 269.3L212.5 269.3L213.2 269.3L213.9 269.3L214.5 269.3L215.2 269.3L215.9 269.3L216.6 269.3L217.3 269.3L218 269.3L218.6 269.3L219.3 269.3L220 269.3L220.7 269.3L221.4 269.3L222 269.3L222.7 269.3L223.4 269.3L224.1 269.3L224.8 269.3L225.5 269.3L226.1 269.3L226.8 269.3L227.5 269.3L228.2 269.3L228.9 269.3L229.5 269.3L230.2 269.3L230.9 269.3L231.6 269.3L232.3 269.3L233 269.3L233.6 269.3L234.3 269.3L235 269.3L235.7 269.3L236.4 269.3L237 269.3L237.7 269.3L238.4 269.3L239.1 269.3L239.8 269.3L240.5 269.3L241.1 269.3L241.8 269.3L242.5 269.3L243.2 269.3L243.9 269.3L244.5 269.3L245.2 269.3L245.9 269.3L246.6 269.3L247.3 269.3L248 269.3L248.6 269.3L249.3 269.3L250 269.3L250.7 269.3L251.4 269.3L252 269.3L252.7 269.3L253.4 269.3L254.1 269.3L254.8 269.3L255.5 269.3L256.1 269.3L256.8 269.3L257.5 269.3L258.2 269.3L258.9 269.3L259.5 269.3L260.2 269.3L260.9 269.3L261.6 269.3L262.3 269.3L263 269.3L263.6 269.3L264.3 269.3L265 269.3L265.7 269.3L266.4 269.3L267 269.3L267.7 269.3L268.4 269.3L269.1 269.3L269.8 269.3L270.5 269.3L271.1 269.3L271.8 269.3L272.5 269.3L273.2 269.3L273.9 269.3L274.5 269.3L275.2 269.3L275.9 269.3L276.6 269.3L277.3 269.3L278 269.3L278.6 269.3L279.3 269.3L280 269.3L280.7 269.3L281.4 269.3L282 269.3L282.7 269.3L283.4 269.3L284.1 269.3L284.8 269.3L285.5 269.3L286.1 269.3L286.8 269.3L287.5 269.3L288.2 269.3L288.9 269.3L289.5 269.3L290.2 269.3L290.9 269.3L291.6 269.3L292.3 269.3L293 269.3L293.6 269.3L294.3 269.3L295 269.3L295.7 269.3L296.4 269.3L297 269.3L297.7 269.3L298.4 269.3L299.1 269.3L299.8 269.3L300.5 269.3L301.1 269.3L301.8 269.3L302.5 269.3L303.2 269.3L303.9 269.3L304.5 269.3L305.2 269.3L305.9 269.3L306.6 269.3L307.3 269.3L308 269.3L308.6 269.3L309.3 269.3L310 269.3L310.7 269.3L311.4 269.3L312 269.3L312.7 269.3"/>
<path class="guide" d="M149.1 109.3L149.1 269.3"/>
<circle class="point" data-id="before" cx="149.1" cy="109.3" r="4.6"/>
<circle class="point-open" data-id="after" cx="149.1" cy="269.3" r="4.6"/>
<text class="label label-sm label-work" x="190" y="326" text-anchor="middle">velocity jumps from +4 to −2</text>
<text class="label label-sm" x="190" y="346" text-anchor="middle">no area added by the jump</text>
</g>
<g class="panel" data-frame="-1 10 -2 14 400 56 300 240">
<text class="panel-title" x="550" y="44" text-anchor="middle">s–t graph</text>
<path class="axis" d="M400 266H700"/>
<path class="axis" d="M427.3 296V56"/>
<path class="axis-head" d="M707 266L697 261.5L697 270.5Z"/>
<path class="axis-head" d="M427.3 49L422.8 59L431.8 59Z"/>
<text class="label label-sm" x="704" y="286" text-anchor="end">t (s)</text>
<text class="label label-sm" x="437.3" y="60">s</text>
<path class="tick" d="M509.1 262.5V269.5"/>
<text class="tick-num" x="509.1" y="284" text-anchor="middle">3</text>
<path class="tick" d="M672.7 262.5V269.5"/>
<text class="tick-num" x="672.7" y="284" text-anchor="middle">9</text>
<path class="tick" d="M423.8 86H430.8"/>
<text class="tick-num" x="416.3" y="90" text-anchor="end">12</text>
<text class="tick-num" x="419.3" y="283" text-anchor="end">0</text>
<path class="curve" data-fn="line:4,0" d="M427.3 266L427.6 265.2L428 264.5L428.3 263.8L428.6 263L429 262.2L429.3 261.5L429.7 260.8L430 260L430.3 259.2L430.7 258.5L431 257.8L431.4 257L431.7 256.2L432 255.5L432.4 254.8L432.7 254L433.1 253.2L433.4 252.5L433.8 251.8L434.1 251L434.4 250.2L434.8 249.5L435.1 248.8L435.5 248L435.8 247.2L436.1 246.5L436.5 245.8L436.8 245L437.2 244.2L437.5 243.5L437.8 242.8L438.2 242L438.5 241.2L438.9 240.5L439.2 239.8L439.5 239L439.9 238.2L440.2 237.5L440.6 236.8L440.9 236L441.2 235.2L441.6 234.5L441.9 233.8L442.3 233L442.6 232.2L443 231.5L443.3 230.8L443.6 230L444 229.2L444.3 228.5L444.7 227.8L445 227L445.3 226.2L445.7 225.5L446 224.8L446.4 224L446.7 223.2L447 222.5L447.4 221.8L447.7 221L448.1 220.2L448.4 219.5L448.8 218.8L449.1 218L449.4 217.2L449.8 216.5L450.1 215.8L450.5 215L450.8 214.2L451.1 213.5L451.5 212.8L451.8 212L452.2 211.2L452.5 210.5L452.8 209.8L453.2 209L453.5 208.2L453.9 207.5L454.2 206.8L454.5 206L454.9 205.2L455.2 204.5L455.6 203.8L455.9 203L456.2 202.2L456.6 201.5L456.9 200.8L457.3 200L457.6 199.2L458 198.5L458.3 197.8L458.6 197L459 196.2L459.3 195.5L459.7 194.8L460 194L460.3 193.2L460.7 192.5L461 191.8L461.4 191L461.7 190.2L462 189.5L462.4 188.8L462.7 188L463.1 187.2L463.4 186.5L463.8 185.8L464.1 185L464.4 184.2L464.8 183.5L465.1 182.8L465.5 182L465.8 181.2L466.1 180.5L466.5 179.8L466.8 179L467.2 178.2L467.5 177.5L467.8 176.8L468.2 176L468.5 175.2L468.9 174.5L469.2 173.8L469.5 173L469.9 172.2L470.2 171.5L470.6 170.8L470.9 170L471.2 169.2L471.6 168.5L471.9 167.8L472.3 167L472.6 166.2L473 165.5L473.3 164.8L473.6 164L474 163.2L474.3 162.5L474.7 161.8L475 161L475.3 160.2L475.7 159.5L476 158.8L476.4 158L476.7 157.2L477 156.5L477.4 155.8L477.7 155L478.1 154.2L478.4 153.5L478.8 152.8L479.1 152L479.4 151.2L479.8 150.5L480.1 149.8L480.5 149L480.8 148.2L481.1 147.5L481.5 146.8L481.8 146L482.2 145.2L482.5 144.5L482.8 143.8L483.2 143L483.5 142.2L483.9 141.5L484.2 140.8L484.5 140L484.9 139.2L485.2 138.5L485.6 137.8L485.9 137L486.2 136.2L486.6 135.5L486.9 134.8L487.3 134L487.6 133.2L488 132.5L488.3 131.8L488.6 131L489 130.2L489.3 129.5L489.7 128.8L490 128L490.3 127.2L490.7 126.5L491 125.8L491.4 125L491.7 124.3L492 123.5L492.4 122.7L492.7 122L493.1 121.2L493.4 120.5L493.8 119.8L494.1 119L494.4 118.2L494.8 117.5L495.1 116.8L495.5 116L495.8 115.2L496.1 114.5L496.5 113.8L496.8 113L497.2 112.2L497.5 111.5L497.8 110.8L498.2 110L498.5 109.3L498.9 108.5L499.2 107.7L499.5 107L499.9 106.2L500.2 105.5L500.6 104.8L500.9 104L501.2 103.2L501.6 102.5L501.9 101.8L502.3 101L502.6 100.2L503 99.5L503.3 98.8L503.6 98L504 97.2L504.3 96.5L504.7 95.8L505 95L505.3 94.3L505.7 93.5L506 92.7L506.4 92L506.7 91.2L507 90.5L507.4 89.8L507.7 89L508.1 88.2L508.4 87.5L508.8 86.8L509.1 86"/>
<path class="curve" data-fn="line:-2,18" d="M509.1 86L509.8 86.8L510.5 87.5L511.1 88.2L511.8 89L512.5 89.8L513.2 90.5L513.9 91.2L514.5 92L515.2 92.7L515.9 93.5L516.6 94.3L517.3 95L518 95.8L518.6 96.5L519.3 97.2L520 98L520.7 98.8L521.4 99.5L522 100.2L522.7 101L523.4 101.8L524.1 102.5L524.8 103.2L525.5 104L526.1 104.8L526.8 105.5L527.5 106.2L528.2 107L528.9 107.7L529.5 108.5L530.2 109.3L530.9 110L531.6 110.8L532.3 111.5L533 112.2L533.6 113L534.3 113.8L535 114.5L535.7 115.2L536.4 116L537 116.8L537.7 117.5L538.4 118.2L539.1 119L539.8 119.8L540.5 120.5L541.1 121.2L541.8 122L542.5 122.7L543.2 123.5L543.9 124.3L544.5 125L545.2 125.8L545.9 126.5L546.6 127.2L547.3 128L548 128.8L548.6 129.5L549.3 130.2L550 131L550.7 131.8L551.4 132.5L552 133.2L552.7 134L553.4 134.8L554.1 135.5L554.8 136.2L555.5 137L556.1 137.8L556.8 138.5L557.5 139.2L558.2 140L558.9 140.8L559.5 141.5L560.2 142.2L560.9 143L561.6 143.8L562.3 144.5L563 145.2L563.6 146L564.3 146.8L565 147.5L565.7 148.2L566.4 149L567 149.8L567.7 150.5L568.4 151.2L569.1 152L569.8 152.8L570.5 153.5L571.1 154.2L571.8 155L572.5 155.8L573.2 156.5L573.9 157.2L574.5 158L575.2 158.8L575.9 159.5L576.6 160.2L577.3 161L578 161.8L578.6 162.5L579.3 163.2L580 164L580.7 164.8L581.4 165.5L582 166.2L582.7 167L583.4 167.8L584.1 168.5L584.8 169.2L585.5 170L586.1 170.8L586.8 171.5L587.5 172.2L588.2 173L588.9 173.8L589.5 174.5L590.2 175.2L590.9 176L591.6 176.8L592.3 177.5L593 178.2L593.6 179L594.3 179.8L595 180.5L595.7 181.2L596.4 182L597 182.8L597.7 183.5L598.4 184.2L599.1 185L599.8 185.8L600.5 186.5L601.1 187.2L601.8 188L602.5 188.8L603.2 189.5L603.9 190.2L604.5 191L605.2 191.8L605.9 192.5L606.6 193.2L607.3 194L608 194.8L608.6 195.5L609.3 196.2L610 197L610.7 197.8L611.4 198.5L612 199.2L612.7 200L613.4 200.8L614.1 201.5L614.8 202.2L615.5 203L616.1 203.8L616.8 204.5L617.5 205.2L618.2 206L618.9 206.8L619.5 207.5L620.2 208.2L620.9 209L621.6 209.8L622.3 210.5L623 211.2L623.6 212L624.3 212.8L625 213.5L625.7 214.2L626.4 215L627 215.8L627.7 216.5L628.4 217.2L629.1 218L629.8 218.8L630.5 219.5L631.1 220.2L631.8 221L632.5 221.8L633.2 222.5L633.9 223.2L634.5 224L635.2 224.8L635.9 225.5L636.6 226.2L637.3 227L638 227.8L638.6 228.5L639.3 229.2L640 230L640.7 230.8L641.4 231.5L642 232.2L642.7 233L643.4 233.8L644.1 234.5L644.8 235.2L645.5 236L646.1 236.8L646.8 237.5L647.5 238.2L648.2 239L648.9 239.8L649.5 240.5L650.2 241.3L650.9 242L651.6 242.8L652.3 243.5L653 244.2L653.6 245L654.3 245.7L655 246.5L655.7 247.2L656.4 248L657 248.8L657.7 249.5L658.4 250.2L659.1 251L659.8 251.8L660.5 252.5L661.1 253.2L661.8 254L662.5 254.8L663.2 255.5L663.9 256.2L664.5 257L665.2 257.8L665.9 258.5L666.6 259.2L667.3 260L668 260.8L668.6 261.5L669.3 262.2L670 263L670.7 263.8L671.4 264.5L672 265.2L672.7 266"/>
<circle class="point-key" data-id="corner" cx="509.1" cy="86" r="4.6"/>
<circle class="point" data-id="home" cx="672.7" cy="266" r="4.6"/>
<text class="label label-sm" x="517.1" y="78" text-anchor="start">wall (3, 12)</text>
<text class="label label-sm label-work" x="550" y="326" text-anchor="middle">position never jumps: a sharp corner</text>
<text class="label label-sm" x="550" y="346" text-anchor="middle">gradient changes from +4 to −2</text>
</g>
</svg>
<figcaption><strong>v can jump, s cannot.</strong> Before the wall: 4 m/s for 3 s gives s = 12 m. After: −2 m/s for 6 s returns it to 12 − 12 = 0. The jump itself takes no time, so it adds no area and the s–t graph has a corner, not a gap.</figcaption>
</figure>

<figure class="graph" id="fig-m1-stages-unknown">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph with three stages: rising at 2 m/s squared for 5 s to 10 m/s, constant speed for an unknown time T, then braking at 5 m/s squared for 2 s. The areas are 25, 10 times T and 10, and together they must equal 100 m, giving T equal to 6.5 s.">
<g class="panel" data-frame="-1 15 -2 12 60 40 440 300">
<polygon class="shade" points="87.5,297.1 225.0,82.9 225.0,297.1"/>
<polygon class="shade-2" points="225.0,297.1 225.0,82.9 403.8,82.9 403.8,297.1"/>
<polygon class="shade" points="403.8,297.1 403.8,82.9 458.8,297.1"/>
<path class="axis" d="M60 297.1H500"/>
<path class="axis" d="M87.5 340V40"/>
<path class="axis-head" d="M507 297.1L497 292.6L497 301.6Z"/>
<path class="axis-head" d="M87.5 33L83 43L92 43Z"/>
<text class="label label-sm" x="504" y="317.1" text-anchor="end">t (s)</text>
<text class="label label-sm" x="97.5" y="44">v (m/s)</text>
<path class="tick" d="M225 293.6V300.6"/>
<text class="tick-num" x="225" y="315.1" text-anchor="middle">5</text>
<path class="tick" d="M403.8 293.6V300.6"/>
<text class="tick-num" x="403.8" y="315.1" text-anchor="middle">11.5</text>
<path class="tick" d="M458.8 293.6V300.6"/>
<text class="tick-num" x="458.8" y="315.1" text-anchor="middle">13.5</text>
<path class="tick" d="M84 82.9H91"/>
<text class="tick-num" x="76.5" y="86.9" text-anchor="end">10</text>
<text class="tick-num" x="79.5" y="314.1" text-anchor="end">0</text>
<path class="curve" data-fn="line:2,0" d="M87.5 297.1L88.1 296.2L88.6 295.4L89.2 294.5L89.8 293.6L90.4 292.7L90.9 291.8L91.5 290.9L92.1 290L92.7 289.1L93.2 288.2L93.8 287.3L94.4 286.4L94.9 285.5L95.5 284.6L96.1 283.8L96.7 282.9L97.2 282L97.8 281.1L98.4 280.2L99 279.3L99.5 278.4L100.1 277.5L100.7 276.6L101.2 275.7L101.8 274.8L102.4 273.9L103 273L103.5 272.1L104.1 271.2L104.7 270.4L105.3 269.5L105.8 268.6L106.4 267.7L107 266.8L107.6 265.9L108.1 265L108.7 264.1L109.3 263.2L109.8 262.3L110.4 261.4L111 260.5L111.6 259.6L112.1 258.8L112.7 257.9L113.3 257L113.9 256.1L114.4 255.2L115 254.3L115.6 253.4L116.1 252.5L116.7 251.6L117.3 250.7L117.9 249.8L118.4 248.9L119 248L119.6 247.1L120.2 246.2L120.7 245.4L121.3 244.5L121.9 243.6L122.4 242.7L123 241.8L123.6 240.9L124.2 240L124.7 239.1L125.3 238.2L125.9 237.3L126.5 236.4L127 235.5L127.6 234.6L128.2 233.7L128.8 232.9L129.3 232L129.9 231.1L130.5 230.2L131 229.3L131.6 228.4L132.2 227.5L132.8 226.6L133.3 225.7L133.9 224.8L134.5 223.9L135.1 223L135.6 222.1L136.2 221.3L136.8 220.4L137.3 219.5L137.9 218.6L138.5 217.7L139.1 216.8L139.6 215.9L140.2 215L140.8 214.1L141.4 213.2L141.9 212.3L142.5 211.4L143.1 210.5L143.6 209.6L144.2 208.8L144.8 207.9L145.4 207L145.9 206.1L146.5 205.2L147.1 204.3L147.7 203.4L148.2 202.5L148.8 201.6L149.4 200.7L149.9 199.8L150.5 198.9L151.1 198L151.7 197.1L152.2 196.2L152.8 195.4L153.4 194.5L154 193.6L154.5 192.7L155.1 191.8L155.7 190.9L156.2 190L156.8 189.1L157.4 188.2L158 187.3L158.5 186.4L159.1 185.5L159.7 184.6L160.3 183.8L160.8 182.9L161.4 182L162 181.1L162.6 180.2L163.1 179.3L163.7 178.4L164.3 177.5L164.8 176.6L165.4 175.7L166 174.8L166.6 173.9L167.1 173L167.7 172.1L168.3 171.2L168.9 170.4L169.4 169.5L170 168.6L170.6 167.7L171.1 166.8L171.7 165.9L172.3 165L172.9 164.1L173.4 163.2L174 162.3L174.6 161.4L175.2 160.5L175.7 159.6L176.3 158.8L176.9 157.9L177.4 157L178 156.1L178.6 155.2L179.2 154.3L179.7 153.4L180.3 152.5L180.9 151.6L181.5 150.7L182 149.8L182.6 148.9L183.2 148L183.8 147.1L184.3 146.2L184.9 145.4L185.5 144.5L186 143.6L186.6 142.7L187.2 141.8L187.8 140.9L188.3 140L188.9 139.1L189.5 138.2L190.1 137.3L190.6 136.4L191.2 135.5L191.8 134.6L192.3 133.8L192.9 132.9L193.5 132L194.1 131.1L194.6 130.2L195.2 129.3L195.8 128.4L196.4 127.5L196.9 126.6L197.5 125.7L198.1 124.8L198.6 123.9L199.2 123L199.8 122.1L200.4 121.2L200.9 120.4L201.5 119.5L202.1 118.6L202.7 117.7L203.2 116.8L203.8 115.9L204.4 115L204.9 114.1L205.5 113.2L206.1 112.3L206.7 111.4L207.2 110.5L207.8 109.6L208.4 108.8L209 107.9L209.5 107L210.1 106.1L210.7 105.2L211.2 104.3L211.8 103.4L212.4 102.5L213 101.6L213.5 100.7L214.1 99.8L214.7 98.9L215.3 98L215.8 97.1L216.4 96.2L217 95.4L217.6 94.5L218.1 93.6L218.7 92.7L219.3 91.8L219.8 90.9L220.4 90L221 89.1L221.6 88.2L222.1 87.3L222.7 86.4L223.3 85.5L223.9 84.6L224.4 83.7L225 82.9"/>
<path class="curve" data-fn="line:0,10" d="M225 82.9L225.7 82.9L226.5 82.9L227.2 82.9L228 82.9L228.7 82.9L229.5 82.9L230.2 82.9L231 82.9L231.7 82.9L232.4 82.9L233.2 82.9L233.9 82.9L234.7 82.9L235.4 82.9L236.2 82.9L236.9 82.9L237.7 82.9L238.4 82.9L239.2 82.9L239.9 82.9L240.6 82.9L241.4 82.9L242.1 82.9L242.9 82.9L243.6 82.9L244.4 82.9L245.1 82.9L245.9 82.9L246.6 82.9L247.3 82.9L248.1 82.9L248.8 82.9L249.6 82.9L250.3 82.9L251.1 82.9L251.8 82.9L252.6 82.9L253.3 82.9L254 82.9L254.8 82.9L255.5 82.9L256.3 82.9L257 82.9L257.8 82.9L258.5 82.9L259.3 82.9L260 82.9L260.8 82.9L261.5 82.9L262.2 82.9L263 82.9L263.7 82.9L264.5 82.9L265.2 82.9L266 82.9L266.7 82.9L267.5 82.9L268.2 82.9L268.9 82.9L269.7 82.9L270.4 82.9L271.2 82.9L271.9 82.9L272.7 82.9L273.4 82.9L274.2 82.9L274.9 82.9L275.6 82.9L276.4 82.9L277.1 82.9L277.9 82.9L278.6 82.9L279.4 82.9L280.1 82.9L280.9 82.9L281.6 82.9L282.3 82.9L283.1 82.9L283.8 82.9L284.6 82.9L285.3 82.9L286.1 82.9L286.8 82.9L287.6 82.9L288.3 82.9L289.1 82.9L289.8 82.9L290.5 82.9L291.3 82.9L292 82.9L292.8 82.9L293.5 82.9L294.3 82.9L295 82.9L295.8 82.9L296.5 82.9L297.2 82.9L298 82.9L298.7 82.9L299.5 82.9L300.2 82.9L301 82.9L301.7 82.9L302.5 82.9L303.2 82.9L303.9 82.9L304.7 82.9L305.4 82.9L306.2 82.9L306.9 82.9L307.7 82.9L308.4 82.9L309.2 82.9L309.9 82.9L310.7 82.9L311.4 82.9L312.1 82.9L312.9 82.9L313.6 82.9L314.4 82.9L315.1 82.9L315.9 82.9L316.6 82.9L317.4 82.9L318.1 82.9L318.8 82.9L319.6 82.9L320.3 82.9L321.1 82.9L321.8 82.9L322.6 82.9L323.3 82.9L324.1 82.9L324.8 82.9L325.5 82.9L326.3 82.9L327 82.9L327.8 82.9L328.5 82.9L329.3 82.9L330 82.9L330.8 82.9L331.5 82.9L332.2 82.9L333 82.9L333.7 82.9L334.5 82.9L335.2 82.9L336 82.9L336.7 82.9L337.5 82.9L338.2 82.9L339 82.9L339.7 82.9L340.4 82.9L341.2 82.9L341.9 82.9L342.7 82.9L343.4 82.9L344.2 82.9L344.9 82.9L345.7 82.9L346.4 82.9L347.1 82.9L347.9 82.9L348.6 82.9L349.4 82.9L350.1 82.9L350.9 82.9L351.6 82.9L352.4 82.9L353.1 82.9L353.8 82.9L354.6 82.9L355.3 82.9L356.1 82.9L356.8 82.9L357.6 82.9L358.3 82.9L359.1 82.9L359.8 82.9L360.6 82.9L361.3 82.9L362 82.9L362.8 82.9L363.5 82.9L364.3 82.9L365 82.9L365.8 82.9L366.5 82.9L367.3 82.9L368 82.9L368.7 82.9L369.5 82.9L370.2 82.9L371 82.9L371.7 82.9L372.5 82.9L373.2 82.9L374 82.9L374.7 82.9L375.4 82.9L376.2 82.9L376.9 82.9L377.7 82.9L378.4 82.9L379.2 82.9L379.9 82.9L380.7 82.9L381.4 82.9L382.2 82.9L382.9 82.9L383.6 82.9L384.4 82.9L385.1 82.9L385.9 82.9L386.6 82.9L387.4 82.9L388.1 82.9L388.9 82.9L389.6 82.9L390.3 82.9L391.1 82.9L391.8 82.9L392.6 82.9L393.3 82.9L394.1 82.9L394.8 82.9L395.6 82.9L396.3 82.9L397 82.9L397.8 82.9L398.5 82.9L399.3 82.9L400 82.9L400.8 82.9L401.5 82.9L402.3 82.9L403 82.9L403.8 82.9"/>
<path class="curve" data-fn="line:-5,67.5" d="M403.8 82.9L404 83.7L404.2 84.6L404.4 85.5L404.7 86.4L404.9 87.3L405.1 88.2L405.4 89.1L405.6 90L405.8 90.9L406 91.8L406.3 92.7L406.5 93.6L406.7 94.5L407 95.4L407.2 96.2L407.4 97.1L407.6 98L407.9 98.9L408.1 99.8L408.3 100.7L408.6 101.6L408.8 102.5L409 103.4L409.2 104.3L409.5 105.2L409.7 106.1L409.9 107L410.2 107.9L410.4 108.8L410.6 109.6L410.9 110.5L411.1 111.4L411.3 112.3L411.5 113.2L411.8 114.1L412 115L412.2 115.9L412.5 116.8L412.7 117.7L412.9 118.6L413.1 119.5L413.4 120.4L413.6 121.2L413.8 122.1L414.1 123L414.3 123.9L414.5 124.8L414.8 125.7L415 126.6L415.2 127.5L415.4 128.4L415.7 129.3L415.9 130.2L416.1 131.1L416.4 132L416.6 132.9L416.8 133.8L417 134.6L417.3 135.5L417.5 136.4L417.7 137.3L418 138.2L418.2 139.1L418.4 140L418.6 140.9L418.9 141.8L419.1 142.7L419.3 143.6L419.6 144.5L419.8 145.4L420 146.3L420.2 147.1L420.5 148L420.7 148.9L420.9 149.8L421.2 150.7L421.4 151.6L421.6 152.5L421.9 153.4L422.1 154.3L422.3 155.2L422.5 156.1L422.8 157L423 157.9L423.2 158.8L423.5 159.6L423.7 160.5L423.9 161.4L424.1 162.3L424.4 163.2L424.6 164.1L424.8 165L425.1 165.9L425.3 166.8L425.5 167.7L425.8 168.6L426 169.5L426.2 170.4L426.4 171.2L426.7 172.1L426.9 173L427.1 173.9L427.4 174.8L427.6 175.7L427.8 176.6L428 177.5L428.3 178.4L428.5 179.3L428.7 180.2L429 181.1L429.2 182L429.4 182.9L429.6 183.7L429.9 184.6L430.1 185.5L430.3 186.4L430.6 187.3L430.8 188.2L431 189.1L431.2 190L431.5 190.9L431.7 191.8L431.9 192.7L432.2 193.6L432.4 194.5L432.6 195.4L432.9 196.3L433.1 197.1L433.3 198L433.5 198.9L433.8 199.8L434 200.7L434.2 201.6L434.5 202.5L434.7 203.4L434.9 204.3L435.1 205.2L435.4 206.1L435.6 207L435.8 207.9L436.1 208.8L436.3 209.6L436.5 210.5L436.8 211.4L437 212.3L437.2 213.2L437.4 214.1L437.7 215L437.9 215.9L438.1 216.8L438.4 217.7L438.6 218.6L438.8 219.5L439 220.4L439.3 221.2L439.5 222.1L439.7 223L440 223.9L440.2 224.8L440.4 225.7L440.6 226.6L440.9 227.5L441.1 228.4L441.3 229.3L441.6 230.2L441.8 231.1L442 232L442.2 232.9L442.5 233.8L442.7 234.6L442.9 235.5L443.2 236.4L443.4 237.3L443.6 238.2L443.9 239.1L444.1 240L444.3 240.9L444.5 241.8L444.8 242.7L445 243.6L445.2 244.5L445.5 245.4L445.7 246.2L445.9 247.1L446.1 248L446.4 248.9L446.6 249.8L446.8 250.7L447.1 251.6L447.3 252.5L447.5 253.4L447.8 254.3L448 255.2L448.2 256.1L448.4 257L448.7 257.9L448.9 258.7L449.1 259.6L449.4 260.5L449.6 261.4L449.8 262.3L450 263.2L450.3 264.1L450.5 265L450.7 265.9L451 266.8L451.2 267.7L451.4 268.6L451.6 269.5L451.9 270.4L452.1 271.2L452.3 272.1L452.6 273L452.8 273.9L453 274.8L453.2 275.7L453.5 276.6L453.7 277.5L453.9 278.4L454.2 279.3L454.4 280.2L454.6 281.1L454.9 282L455.1 282.9L455.3 283.8L455.5 284.6L455.8 285.5L456 286.4L456.2 287.3L456.5 288.2L456.7 289.1L456.9 290L457.1 290.9L457.4 291.8L457.6 292.7L457.8 293.6L458.1 294.5L458.3 295.4L458.5 296.3L458.8 297.1"/>
<circle class="point" data-id="a" cx="225" cy="82.9" r="4.6"/>
<circle class="point-key" data-id="b" cx="403.8" cy="82.9" r="4.6"/>
<circle class="point" data-id="c" cx="458.8" cy="297.1" r="4.6"/>
<text class="label label-sm" x="175.5" y="232.9" text-anchor="middle">25</text>
<text class="label label-sm label-work" x="315.8" y="190" text-anchor="middle">10T = 65</text>
<text class="label label-sm" x="423" y="232.9" text-anchor="start">10</text>
<text class="label label-sm label-work" x="403.8" y="72.9" text-anchor="middle">T = 6.5 s</text>
</g>
</svg>
<figcaption><strong>Unknown stage: total area = total distance.</strong> Stage 1: v = 0 + 2·5 = 10, distance 25. Stage 3: braking from 10 at 5 m/s² takes 2 s, distance 10. Cruise distance = 100 − 25 − 10 = 65 = 10T, so T = 6.5 s.</figcaption>
</figure>

<figure class="graph" id="fig-m1-vertical">
<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="Height against time on one clock for two particles with g equal to 10. A is thrown up at 20 m/s from the ground, rising to 20 m at t equals 2 and landing at t equals 4. B is dropped from 20 m at the same instant and lands at t equals 2. The curves cross at t equals 1, 15 m above the ground.">
<g class="panel" data-frame="-0.5 4.5 -3 24 60 40 440 330">
<path class="axis" d="M60 333.3H500"/>
<path class="axis" d="M104 370V40"/>
<path class="axis-head" d="M507 333.3L497 328.8L497 337.8Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="353.3" text-anchor="end">t (s)</text>
<text class="label label-sm" x="114" y="44">height (m)</text>
<path class="tick" d="M192 329.8V336.8"/>
<text class="tick-num" x="192" y="351.3" text-anchor="middle">1</text>
<path class="tick" d="M280 329.8V336.8"/>
<text class="tick-num" x="280" y="351.3" text-anchor="middle">2</text>
<path class="tick" d="M368 329.8V336.8"/>
<text class="tick-num" x="368" y="351.3" text-anchor="middle">3</text>
<path class="tick" d="M456 329.8V336.8"/>
<text class="tick-num" x="456" y="351.3" text-anchor="middle">4</text>
<path class="tick" d="M100.5 150H107.5"/>
<text class="tick-num" x="93" y="154" text-anchor="end">15</text>
<path class="tick" d="M100.5 88.9H107.5"/>
<text class="tick-num" x="93" y="92.9" text-anchor="end">20</text>
<text class="tick-num" x="96" y="350.3" text-anchor="end">0</text>
<path class="guide" d="M192 333.3L192 150"/>
<path class="curve" data-fn="poly:-5,20,0" d="M104 333.3Q280 -155.6 456 333.3"/>
<path class="curve-2" data-fn="poly:-5,0,20" d="M104 88.9Q192 88.9 280 333.3"/>
<circle class="point-key" data-id="meet" cx="192" cy="150" r="4.6"/>
<circle class="point" data-id="top" cx="280" cy="88.9" r="4.6"/>
<circle class="point" data-id="land" cx="456" cy="333.3" r="4.6"/>
<circle class="point" data-id="drop" cx="280" cy="333.3" r="4.6"/>
<text class="label label-sm label-work" x="202" y="142" text-anchor="start">meet: t = 1, 15 m</text>
<text class="label label-sm" x="288" y="82.9" text-anchor="start">A's highest point (2, 20)</text>
<text class="label label-sm" x="450" y="323.3" text-anchor="end">A lands</text>
<text class="label label-sm" x="286" y="323.3" text-anchor="start">B lands</text>
<text class="label label-sm" x="112.8" y="119.4" text-anchor="start">B (dropped)</text>
<text class="label label-sm label-work" x="121.6" y="247.8" text-anchor="start">A (thrown up)</text>
</g>
</svg>
<figcaption><strong>One clock, two equations.</strong> A: h = 20t − 5t². B: h = 20 − 5t². Equal heights: 20t = 20, so t = 1 and h = 15. A reaches its top when v = 20 − 10t = 0, t = 2, h = 20; it lands when 20t − 5t² = 0, t = 4.</figcaption>
</figure>

---

## Workflow diagrams

**A — Which method does a Chapter 1 problem need?**

```mermaid
flowchart TD
    A["Motion problem"] --> B{"What are you given?"}
    B -->|"A displacement–time graph"| C["Gradient of each stage = velocity (§1.4)"]
    B -->|"A velocity–time graph"| D["Gradient = acceleration, area = displacement. See diagram B (§1.5)"]
    B -->|"Values of u, v, a, s, t with constant acceleration"| E["Pick the SUVAT equation that leaves out the quantity you don't need (§1.3)"]
    B -->|"A journey in several stages"| F["Work out each stage on its own, then combine (§1.4, §1.5)"]
    D --> G{"Does the graph jump suddenly?"}
    G -->|Yes| H["See diagram C (§1.6)"]
```

**B — Reading a velocity–time graph**

```mermaid
flowchart TD
    A["Velocity–time graph"] --> B{"What is asked?"}
    B -->|"Acceleration"| C["Find the gradient of that part of the graph"]
    B -->|"Displacement"| D["Find the area. Area below the axis counts as negative"]
    B -->|"Total distance"| E{"Does the graph cross the time axis?"}
    E -->|Yes| F["Split at each crossing, add the sizes of the areas"]
    E -->|No| G["Distance = displacement, no split needed"]
```

**C — A sudden change of velocity**

```mermaid
flowchart TD
    A["Velocity changes instantly, e.g. a bounce"] --> B["Split the motion into stages at that moment"]
    B --> C["Work out each stage as normal"]
    C --> D["The jump lasts no time, so it adds no area"]
    D --> E["On the s–t graph draw a sharp corner, never a jump"]
```

---

## Worked examples

### Example 1 — Distance vs. displacement (§1.1)

*A particle moves from a point $A$, $5\,\text{m}$ east of a fixed origin $O$, to a point $B$, $3\,\text{m}$ west of $O$, and then on to a point $C$, $8\,\text{m}$ east of $O$. Find (a) the total distance travelled, (b) the final displacement from $O$.*

Taking east as positive: $A$ is at $+5$, $B$ at $-3$, $C$ at $+8$.

(a) $A\to B$: distance $=|(-3)-5|=8\,\text{m}$. $B\to C$: distance $=|8-(-3)|=11\,\text{m}$. Total distance $=8+11=19\,\text{m}$.

(b) Final displacement from $O$ $=+8\,\text{m}$, that is $8\,\text{m}$ east of $O$. This is very different from the $19\,\text{m}$ actually travelled.

### Example 2 — The 'deceleration' sign nuance (§1.2)

*A particle moves in the negative direction at $15\,\text{m}\,\text{s}^{-1}$ and decelerates so that, after $3\,\text{s}$, its speed is $9\,\text{m}\,\text{s}^{-1}$, still moving in the negative direction. Find its acceleration.*

$u=-15$ and $v=-9$ (still negative, but smaller in size). $a=\dfrac{v-u}t=\dfrac{-9-(-15)}3=\dfrac63=2\,\text{m}\,\text{s}^{-2}$. The acceleration is **positive**, even though the particle is slowing down.

### Example 3 — Basic SUVAT (§1.3)

*A particle starts at $4\,\text{m}\,\text{s}^{-1}$ and accelerates at $3\,\text{m}\,\text{s}^{-2}$ for $5\,\text{s}$. Find its final velocity and the distance travelled.*

$$v=u+at=4+3(5)=19\,\text{m}\,\text{s}^{-1} \qquad\qquad s=ut+\tfrac12at^2=4(5)+\tfrac12(3)(25)=20+37.5=57.5\,\text{m}$$

### Example 4 — SUVAT: braking time and distance (§1.3)

*A cyclist travelling at $12\,\text{m}\,\text{s}^{-1}$ brakes with a constant deceleration of $2.5\,\text{m}\,\text{s}^{-2}$. Find (a) the time to stop, (b) the distance travelled while braking.*

(a) $0=12-2.5t \implies t=4.8\,\text{s}$. (b) $s=\dfrac{(12+0)}2\times4.8=6\times4.8=28.8\,\text{m}$.

### Example 5 — Multi-stage displacement–time graph (§1.4)

*A particle's displacement from $O$ rises from $0$ to $20\,\text{m}$ over the first $4\,\text{s}$, stays at $20\,\text{m}$ for the next $3\,\text{s}$, then falls to $-10\,\text{m}$ over the next $6\,\text{s}$. Find the velocity in each phase, and the total distance travelled.*

Phase 1: $v=\dfrac{20}4=5\,\text{m}\,\text{s}^{-1}$. Phase 2: $v=0$ (at rest). Phase 3: $v=\dfrac{-10-20}6=-5\,\text{m}\,\text{s}^{-1}$.

Total distance $=\underbrace{20}_{\text{phase 1}}+\underbrace{0}_{\text{phase 2}}+\underbrace{30}_{\text{phase 3, }|-10-20|}=50\,\text{m}$ (final displacement is only $-10\,\text{m}$).

### Example 6 — Multi-stage word problem (§1.4)

*A walker covers $1.2\,\text{km}$ in the first $15$ minutes at a constant speed, then jogs at a constant speed for the next $10$ minutes, finishing $3.2\,\text{km}$ from the start. Find her jogging speed, in $\text{km}\,\text{h}^{-1}$.*

Stage 2 distance $=3.2-1.2=2.0\,\text{km}$ in $10$ minutes $=\dfrac16\,\text{h}$: speed $=\dfrac{2.0}{1/6}=12\,\text{km}\,\text{h}^{-1}$.

### Example 7 — Multi-stage velocity–time graph, area for displacement (§1.5)

*A car accelerates uniformly from rest to $15\,\text{m}\,\text{s}^{-1}$ in $5\,\text{s}$, holds $15\,\text{m}\,\text{s}^{-1}$ for $8\,\text{s}$, then decelerates uniformly to rest in $3\,\text{s}$. Find the total distance travelled.*

$$\underbrace{\tfrac12(5)(15)}_{37.5}+\underbrace{8(15)}_{120}+\underbrace{\tfrac12(3)(15)}_{22.5}=37.5+120+22.5=180\,\text{m}$$

### Example 8 — Sign-splitting: displacement vs. distance (§1.5)

*A particle's velocity is $v=9-3t\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq5$. Find (a) its displacement after $5\,\text{s}$, (b) the total distance travelled after $5\,\text{s}$.*

$v=0$ at $t=3$. On $[0,3]$: area $=\tfrac12(3)(9)=13.5$ (positive). On $[3,5]$: $v(5)=9-15=-6$; area $=\tfrac12(2)(6)=6$ (negative, so $-6$).

(a) displacement $=13.5-6=7.5\,\text{m}$. (b) total distance $=13.5+6=19.5\,\text{m}$.

### Example 9 — A discontinuity: instantaneous collision (§1.6)

*A ball moves at a constant $6\,\text{m}\,\text{s}^{-1}$ for $4\,\text{s}$, then instantaneously rebounds off a wall, moving at a constant $-4\,\text{m}\,\text{s}^{-1}$ for a further $3\,\text{s}$. Find (a) its displacement at $t=7\,\text{s}$, (b) the total distance travelled by $t=7\,\text{s}$.*

Phase 1 ($0$–$4\,\text{s}$): displacement $=6(4)=24\,\text{m}$. At $t=4\,\text{s}$, velocity jumps discontinuously from $+6$ to $-4\,\text{m}\,\text{s}^{-1}$. Phase 2 ($4$–$7\,\text{s}$): displacement $=-4(3)=-12\,\text{m}$.

(a) displacement at $t=7$: $24+(-12)=12\,\text{m}$. (b) total distance: $24+12=36\,\text{m}$. The two stages move in opposite directions, so for distance you add their sizes. The bounce itself adds nothing.

### Example 10 — Same event, two different graphs (§1.6)

*Explain how the instant of collision in Example 9 ($t=4\,\text{s}$) appears differently on a velocity–time graph compared to a displacement–time graph.*

On the **velocity–time** graph: the line jumps straight down from $v=6$ to $v=-4$ at $t=4$.

On the **displacement–time** graph: the line rises with gradient $6$ to $s=24\,\text{m}$ at $t=4$, then falls with gradient $-4$. There is a sharp **corner** at $t=4$, but no gap. The position never jumps; only the velocity (the gradient) changes suddenly.

---

## Tips & tricks (exam speed)

- **Choose the positive direction before you write any numbers.** Keep it for the whole question.
- **"Deceleration" is about speed, not the sign of $a$.** Work out the signed acceleration first (Example 2).
- **Never mix stages in one SUVAT equation.** Each stage gets its own small calculation.
- **Before finding an area on a $v$–$t$ graph, check whether the graph crosses the axis.** If you need distance, split there and use sizes.
- **A jump on a $v$–$t$ graph takes no time.** Do not give it any width in a calculation.
- **Never draw a jump on a displacement–time graph.** Only the velocity can jump.
- **Give exact answers when the numbers are simple.** Otherwise round to 3 significant figures.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Giving distance when displacement was asked for**, or the other way round. This happens most in "there and back" journeys (Example 1).
- **Losing a minus sign** for an object moving in the negative direction, especially in deceleration questions.
- **Mixing values from two stages** (for example $u$ from one stage and $t$ from another) in one SUVAT equation.
- **Finding the area of a $v$–$t$ graph without checking for a crossing.** The positive and negative parts then cancel, and the answer is too small.
- **Drawing a jump on a displacement–time graph** for a bounce. It should be a sharp corner.
- **Giving a jump some width** in a calculation. It lasts no time.
- **Rounding too early**, especially before squaring in $v^2=u^2+2as$.

---

## Checklist of learning and understanding

*The coursebook's own end-of-chapter checklist, copied word for word:*

- The equations of constant acceleration are:
$$v=u+at \qquad s=\tfrac12(u+v)t \qquad s=ut+\tfrac12at^2 \qquad s=vt-\tfrac12at^2 \qquad v^2=u^2+2as$$
- A displacement–time graph shows the position of an object at different times. The gradient is equal to the velocity.
- A velocity–time graph shows how quickly an object is moving at a given time. The gradient is equal to the acceleration. The area under the graph is equal to the displacement.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Five SUVAT equations | List the five quantities $s,u,v,a,t$; tick the three you know, pick the equation that omits the one you neither know nor want | §1.3, Examples 3–4 |
| $s$–$t$ graph: gradient $=$ velocity | Read velocity from a straight segment's gradient; sketch curves (parabolas) for constant-acceleration phases, horizontal tangent where $v=0$ | §1.4, Example 5 |
| $v$–$t$ graph: gradient $=$ acceleration, area $=$ displacement | Split the graph into triangles/rectangles/trapezia; sum signed areas for displacement, absolute areas for distance | §1.5–1.6, Examples 7–8 |
| *(Implied by all three)* Multi-stage motion | Give every phase its own $u,v,a,t,s$; link phases through the shared velocity at the boundary | §1.4–1.5, Example 6 |
| *(Implied)* Two bodies / catch-up | Write each body's displacement from one common origin as a function of the same $t$; set them equal (catch-up) or subtract (gap) | Sample Q3, Q9–Q11, Q14 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle moves from a point $A$, $6\,\text{m}$ north of a fixed origin $O$, to a point $B$, $2\,\text{m}$ south of $O$, then to a point $C$, $9\,\text{m}$ north of $O$. Find (a) the total distance travelled, (b) the final displacement from $O$.
*Why it matters:* the absolute baseline distinction between distance and displacement (§1.1). *Watch out for:* reporting the final displacement as the total distance.

**Q2 — Foundation.** A particle moves in the positive direction at $18\,\text{m}\,\text{s}^{-1}$ and decelerates so that after $4\,\text{s}$ its speed is $10\,\text{m}\,\text{s}^{-1}$, still moving in the positive direction. Find its acceleration.
*Why it matters:* the simpler (same-sign) companion to Example 2 (§1.2). *Watch out for:* reporting a positive value when the signed acceleration here should be negative.

**Q3 — Intermediate.** A car travelling at $8\,\text{m}\,\text{s}^{-1}$ accelerates at $1.5\,\text{m}\,\text{s}^{-2}$ for $6\,\text{s}$. Find its final velocity and the distance travelled (§1.3).
*Why it matters:* direct rehearsal of basic SUVAT, mirroring Example 3. *Watch out for:* squaring $t$ instead of using it directly in $s=ut+\tfrac12at^2$.

**Q4 — Intermediate.** A train travelling at $20\,\text{m}\,\text{s}^{-1}$ decelerates uniformly at $0.8\,\text{m}\,\text{s}^{-2}$. Find (a) the time taken to stop, (b) the distance travelled while decelerating (§1.3).
*Why it matters:* a second rehearsal of the braking-time-and-distance method, mirroring Example 4. *Watch out for:* an arithmetic slip when squaring $20$ if you cross-check with $v^2=u^2+2as$.

**Q5 — Intermediate.** A particle's displacement from $O$ rises from $0$ to $18\,\text{m}$ over the first $3\,\text{s}$, stays at $18\,\text{m}$ for $2\,\text{s}$, then falls to $6\,\text{m}$ over the next $4\,\text{s}$. Find the velocity in each phase, and the total distance travelled.
*Why it matters:* rehearsal of the multi-stage displacement–time graph method, mirroring Example 5. *Watch out for:* using the wrong two displacement values for the third phase's gradient.

**Q6 — Challenge.** A car accelerates uniformly from rest to $20\,\text{m}\,\text{s}^{-1}$ in $8\,\text{s}$, holds $20\,\text{m}\,\text{s}^{-1}$ for $10\,\text{s}$, then decelerates uniformly to rest in $4\,\text{s}$. Find the total distance travelled.
*Why it matters:* rehearsal of the multi-stage trapezium method, mirroring Example 7. *Watch out for:* forgetting one of the three geometric pieces when adding areas.

**Q7 — Challenge.** A particle's velocity is $v=12-4t\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq5$. Find (a) its displacement after $5\,\text{s}$, (b) the total distance travelled after $5\,\text{s}$.
*Why it matters:* a second rehearsal of the sign-splitting technique, mirroring Example 8. *Watch out for:* forgetting to split at $t=3$, where $v=0$.

**Q8 — Challenge (synthesis).** A particle moves at a constant $5\,\text{m}\,\text{s}^{-1}$ for $6\,\text{s}$, then instantaneously reverses to a constant $-7\,\text{m}\,\text{s}^{-1}$ for a further $2\,\text{s}$. Find (a) its displacement at the end of the $8\,\text{s}$, (b) the total distance travelled, (c) describe how this event would look different on a displacement–time graph compared to a velocity–time graph.
*Why it matters:* the hardest question type in this chapter — a discontinuity problem combined with the conceptual graph-comparison point, mirroring Examples 9–10. *Watch out for:* trying to draw an actual position jump on the displacement–time sketch.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** Taking north as positive: $A=+6$, $B=-2$, $C=+9$. (a) $A\to B$: $|(-2)-6|=8\,\text{m}$; $B\to C$: $|9-(-2)|=11\,\text{m}$; total $=19\,\text{m}$. (b) final displacement $=+9\,\text{m}$ (9 m north of $O$).

**A2.** $u=18$, $v=10$, $t=4$: $a=\dfrac{10-18}4=\dfrac{-8}4=-2\,\text{m}\,\text{s}^{-2}$.

**A3.** $v=8+1.5(6)=17\,\text{m}\,\text{s}^{-1}$. $s=8(6)+\tfrac12(1.5)(36)=48+27=75\,\text{m}$.

**A4.** (a) $0=20-0.8t \implies t=25\,\text{s}$. (b) $s=\dfrac{(20+0)}2\times25=10\times25=250\,\text{m}$ *(check: $v^2=u^2+2as \implies 0=400-1.6s \implies s=250$ ✓)*.

**A5.** Phase 1: $v=\dfrac{18}3=6\,\text{m}\,\text{s}^{-1}$. Phase 2: $v=0$. Phase 3: $v=\dfrac{6-18}4=-3\,\text{m}\,\text{s}^{-1}$.
Total distance $=18+0+|6-18|=18+0+12=30\,\text{m}$.

**A6.** $\tfrac12(8)(20)+10(20)+\tfrac12(4)(20)=80+200+40=320\,\text{m}$.

**A7.** $v=0$ at $t=3$. On $[0,3]$: area $=\tfrac12(3)(12)=18$ (positive). On $[3,5]$: $v(5)=12-20=-8$; area $=\tfrac12(2)(8)=8$ (negative, so $-8$).
(a) displacement $=18-8=10\,\text{m}$. (b) total distance $=18+8=26\,\text{m}$.

**A8.** Phase 1: $5(6)=30\,\text{m}$. Phase 2: $-7(2)=-14\,\text{m}$.
(a) displacement $=30-14=16\,\text{m}$. (b) total distance $=30+14=44\,\text{m}$.
(c) On the $v$–$t$ graph, at $t=6\,\text{s}$ the line jumps straight down from $v=5$ to $v=-7$. On the $s$–$t$ graph there is no jump. The position $s(6)=30\,\text{m}$ is reached, then the line turns a sharp corner: gradient $5$ before, gradient $-7$ after.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (17 questions in total).

### Type A — One stage of constant acceleration

**Seen in:** Q4

**Spot it:** One journey, one constant acceleration, three of $s,u,v,a,t$ given.

**Workflow**

1. List $s,u,v,a,t$; tick the three you know
2. Cross out the one you neither know nor want
3. Pick the SUVAT equation without it
4. Substitute with signs and solve
5. Give the answer with units (a deceleration is given as a positive number)

**Trap:** Using $a=+6.25$ when the particle is slowing: fix the positive direction first.

### Type B — Multi-stage journey

**Seen in:** Q1, Q2, Q8

**Spot it:** The motion changes part-way (speed up, cruise, brake), or a second event follows (a sound travelling back).

**Workflow**

1. Split into phases; draw a one-line timeline
2. Give each phase its own $s,u,v,a,t$
3. Link phases through the shared speed (or total time/distance)
4. Start with the stage you know most about (often the last one)
5. Combine the phase times or distances

**Trap:** Mixing a $u$ from one phase with a $t$ from another in the same equation.

### Type C — Two bodies: catch-up, meet or overtake

**Seen in:** Q3, Q7, Q9, Q10, Q11, Q13, Q14

**Spot it:** Two moving objects, and the question asks when or where they are level, or the gap between them.

**Workflow**

1. Choose ONE origin and ONE clock for both bodies
2. Write each position as a formula in $t$ (one formula per stage if needed)
3. Side by side: set the positions equal. Gap: subtract them
4. Solve. Keep only answers where both are still moving
5. Answer the question asked: a time, a distance or a gap

**Trap:** Measuring the two positions from different origins, or starting one clock late.

### Type D — Velocity–time graph: gradient and area

**Seen in:** Q5, Q6, Q12, Q15, Q16, Q17

**Spot it:** A $v$–$t$ sketch is given or asked for, or the data describe straight-line segments.

**Workflow**

1. Sketch the graph and label every time and speed where it changes
2. Find the acceleration of each part from its gradient
3. Split the area into triangles, rectangles and trapezia
4. Displacement: add signed areas. Distance: add the sizes
5. Set the area equal to the given distance to find an unknown

**Trap:** Adding areas across an axis crossing when displacement was asked for.

---

## Sample questions (coursebook end-of-chapter set)

These are the coursebook's end-of-chapter questions, in the original order (17 questions). Each has a **Workflow** (the decision steps an examiner rewards) and a hidden **Worked solution** — attempt the question from the workflow alone first.

*Exam codes:* a code such as 9709/41/M/J/15 means syllabus 9709, paper 41, the May/June exams, 2015. O/N means October/November, and F/M means February/March.

```mermaid
flowchart TD
    A[Read the question] --> B{Is acceleration constant in each phase?}
    B -- yes --> C[Split into phases; list s u v a t for each]
    B -- no --> Z[Calculus — Chapter 6]
    C --> D{Graph given or asked?}
    D -- v–t graph --> E[Gradient = a, area = s]
    D -- no graph --> F[Pick the SUVAT equation missing the unwanted quantity]
    E --> G{Two moving bodies?}
    F --> G
    G -- yes --> H[Positions from ONE origin, same t; equate or subtract]
    G -- no --> I[Combine phase results; check units and sign]
    H --> I
```

### Sample Q1 — Ball and boy (two-phase motion)

A man and his young son play a game. The man rolls a ball along the ground. His son runs after the ball to fetch it.

**a.** The ball starts rolling at $10\,\text{m}\,\text{s}^{-1}$ but decelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$. Find the distance covered when it comes to rest.

**b.** Once the ball has stopped, the boy runs to fetch it. He starts from rest beside his father and accelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ for $3\,\text{s}$ before maintaining a constant speed. Find the time taken to reach the ball.

**Workflow**
1. (a) Known $u,v,a$; want $s$, no $t$ → $v^2=u^2+2as$.
2. (b) Phase 1 (accelerating): find the speed and distance after $3\,\text{s}$.
3. Phase 2 (constant speed): remaining distance ÷ speed.
4. Add the two phase times.

<details>
<summary>Worked solution</summary>

**a.** $0=10^2+2(-2)s \Rightarrow s=25\,\text{m}$.

**b.** Phase 1: $v=0+2(3)=6\,\text{m}\,\text{s}^{-1}$, $s_1=\tfrac12(2)(3^2)=9\,\text{m}$.
Phase 2: $25-9=16\,\text{m}$ at $6\,\text{m}\,\text{s}^{-1}$ takes $\tfrac{16}{6}=\tfrac83\,\text{s}$.
Total time $=3+\tfrac83=\tfrac{17}3\approx5.67\,\text{s}$.

</details>

### Sample Q2 — Car, speed limit and traffic lights

A car is travelling at $15\,\text{m}\,\text{s}^{-1}$ when the speed limit increases and the car accelerates at a constant rate of $3\,\text{m}\,\text{s}^{-2}$ until reaching a top speed of $30\,\text{m}\,\text{s}^{-1}$.

**a.** Find the distance covered until reaching top speed.

**b.** Once the car is at top speed, there is a set of traffic lights $600\,\text{m}$ away. The car maintains $30\,\text{m}\,\text{s}^{-1}$ until it starts to decelerate at a constant rate of $5\,\text{m}\,\text{s}^{-2}$ to come to rest at the lights. Find the time taken from reaching top speed until it comes to rest at the traffic lights.

**Workflow**
1. (a) $u,v,a$ known, want $s$ → $v^2=u^2+2as$.
2. (b) Work **backwards** from the lights: braking phase distance and time first.
3. The constant-speed phase covers what is left of $600\,\text{m}$.
4. Total time = constant-speed time + braking time.

<details>
<summary>Worked solution</summary>

**a.** $30^2=15^2+2(3)s \Rightarrow 675=6s \Rightarrow s=112.5\,\text{m}$.

**b.** Braking: $0=30^2-2(5)s \Rightarrow s=90\,\text{m}$; $0=30-5t \Rightarrow t=6\,\text{s}$.
Constant speed: $600-90=510\,\text{m}$ at $30\,\text{m}\,\text{s}^{-1}$ → $17\,\text{s}$.
Total $=17+6=23\,\text{s}$.

</details>

### Sample Q3 — Catching the lead runner

In a race, the lead runner is $60\,\text{m}$ ahead of the chaser with $200\,\text{m}$ to go and is running at $4\,\text{m}\,\text{s}^{-1}$. The chaser is running at $5\,\text{m}\,\text{s}^{-1}$.

**a.** Find the minimum constant acceleration required by the chaser to catch the lead runner.

**b.** If the lead runner is actually accelerating at a constant rate of $0.05\,\text{m}\,\text{s}^{-2}$, find the minimum constant acceleration required by the chaser to catch the lead runner.

**Workflow**
1. "Minimum acceleration to catch" means the chaser draws level **exactly at the finish line**.
2. Find the time the lead runner takes to cover $200\,\text{m}$.
3. The chaser must cover $260\,\text{m}$ in that same time: $s=ut+\tfrac12at^2$, solve for $a$.
4. (b) Repeat step 2 with the lead runner's acceleration (a quadratic in $t$ — keep the positive root).

<details>
<summary>Worked solution</summary>

**a.** Lead: $200=4t \Rightarrow t=50\,\text{s}$. Chaser: $260=5(50)+\tfrac12a(50^2) \Rightarrow 10=1250a \Rightarrow a=0.008\,\text{m}\,\text{s}^{-2}$.

**b.** Lead: $200=4t+0.025t^2 \Rightarrow t^2+160t-8000=0 \Rightarrow t=\dfrac{-160+\sqrt{57600}}2=40\,\text{s}$.
Chaser: $260=5(40)+\tfrac12a(1600) \Rightarrow 60=800a \Rightarrow a=0.075\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q4 — Jet landing

A jet aeroplane coming in to land at $100\,\text{m}\,\text{s}^{-1}$ needs $800\,\text{m}$ of runway.

**a.** Find the deceleration, assumed constant, the aeroplane can produce.

*(Any further part of this question is missing from the copy of the book used here.)*

**Workflow**
1. $u=100$, $v=0$, $s=800$; want $a$, no $t$ → $v^2=u^2+2as$.
2. Report deceleration as a positive magnitude.

<details>
<summary>Worked solution</summary>

$0=100^2+2a(800) \Rightarrow a=-6.25$, so the deceleration is $6.25\,\text{m}\,\text{s}^{-2}$. (Time on the runway, if needed: $0=100-6.25t \Rightarrow t=16\,\text{s}$.)

</details>

### Sample Q5 — Sled: sketch the displacement–time graph

The sketch shows a velocity–time graph for a sled going down a slope: $v$ rises linearly from $0$ at $t=0$ to $18\,\text{m}\,\text{s}^{-1}$ at $t=6\,\text{s}$, then falls linearly to $0$ at $t=15\,\text{s}$. Sketch the displacement–time graph, marking the displacements at each change in the motion.

**Workflow**
1. Area of each phase → displacement at $t=6$ and $t=15$.
2. Constant positive acceleration → $s$–$t$ curve concave up (getting steeper).
3. Constant deceleration → concave down, flattening to a **horizontal tangent** where $v=0$.
4. The two pieces join smoothly at $t=6$ (velocity is continuous there).

<details>
<summary>Worked solution</summary>

$s(6)=\tfrac12(6)(18)=54\,\text{m}$; $s(15)=54+\tfrac12(9)(18)=54+81=135\,\text{m}$.
Sketch: from the origin, a curve bending upwards to $(6,54)$; then a curve bending downwards to $(15,135)$, arriving with zero gradient.

</details>

### Sample Q6 — Rowers: find $v$ from the area

The sketch shows a velocity–time graph for rowers in a race: $v$ rises linearly from $v$ at $t=0$ to $2v$ at $t=10\,\text{s}$, then falls linearly back to $v$ at $t=50\,\text{s}$. Given that the race is $350\,\text{m}$ long and finishes at time $50\,\text{s}$, find the value of $v$.

**Workflow**
1. Split into two trapezia (0–10 s and 10–50 s).
2. Express total area in terms of $v$ and set equal to $350$.

<details>
<summary>Worked solution</summary>

$\tfrac12(v+2v)(10)+\tfrac12(2v+v)(40)=15v+60v=75v=350 \Rightarrow v=\tfrac{14}{3}\approx4.67\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q7 — Footballer, ball and wall *(Modelling)*

A footballer kicks a ball directly towards a wall $10\,\text{m}$ away and walks after the ball in the same direction at a constant $2\,\text{m}\,\text{s}^{-1}$. The ball starts at $4\,\text{m}\,\text{s}^{-1}$ but decelerates at a constant rate of $0.5\,\text{m}\,\text{s}^{-2}$. When it hits the wall it rebounds to travel away from the wall at the same speed with which it hit the wall.

**a.** Find the time after the initial kick when the ball returns to the footballer.

**b.** What assumptions have been made in your answer?

**Workflow**
1. Phase 1 (ball to wall): solve $10=4t-\tfrac12(0.5)t^2$ (smaller root) and find the impact speed with $v^2=u^2+2as$.
2. Phase 2 (rebound): the ball's position from the kick point is $10-(\text{distance back})$; the footballer's is $2t$.
3. Set the two positions equal using the **same clock**; solve the quadratic.
4. Sanity check: ball still moving, footballer hasn't reached the wall.

<details>
<summary>Worked solution</summary>

**a.** To the wall: $t^2-16t+40=0 \Rightarrow t_1=8-2\sqrt6\approx3.10\,\text{s}$; impact speed $v^2=16-2(0.5)(10)=6 \Rightarrow v=\sqrt6$.
Let $\tau$ = time after the rebound. Ball: $10-\sqrt6\,\tau+0.25\tau^2$; footballer: $2(t_1+\tau)=16-4\sqrt6+2\tau$.
Equate: $0.25\tau^2-(2+\sqrt6)\tau+(4\sqrt6-6)=0$; multiplying by 4, $\tau^2-4(2+\sqrt6)\tau+4(4\sqrt6-6)=0$, whose discriminant simplifies to $256$, so $\tau=2\sqrt6-4\approx0.899\,\text{s}$.
Total time $=t_1+\tau=(8-2\sqrt6)+(2\sqrt6-4)=4\,\text{s}$ (footballer is then $8\,\text{m}$ from the kick point).

**b.** Assumptions:
- the ball and the footballer are particles;
- the motion is in one straight line;
- the deceleration is constant, and the same after the bounce;
- the bounce takes no time and no speed is lost;
- the footballer walks at a constant speed.

</details>

### Sample Q8 — Model car and firework *(Problem solving)*

An entrant enters a model car into a race. The car accelerates from rest at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ down a slope. When it crosses the finishing line a firework is set off at the end of the course. The sound travels at $340\,\text{m}\,\text{s}^{-1}$. The time between the entrant starting and the firework being heard at the start of the course is $12\,\text{s}$.

**a.** Find the length of the course.

*(Any further part of this question is missing from the copy of the book used here.)*

**Workflow**
1. Let the course be $L$. Car time: $L=\tfrac12(2)t_1^2 \Rightarrow t_1=\sqrt L$.
2. Sound time: $t_2=L/340$.
3. $t_1+t_2=12$ → substitute $x=\sqrt L$ to get a quadratic.

<details>
<summary>Worked solution</summary>

$x+\dfrac{x^2}{340}=12 \Rightarrow x^2+340x-4080=0 \Rightarrow x=\dfrac{-340+\sqrt{131920}}2\approx11.60$.
$L=x^2\approx135\,\text{m}$ (134.7 m).

</details>

### Sample Q9 — Lion and zebra

A lion is watching a zebra from $35\,\text{m}$ behind it. Both are stationary. The lion then starts chasing by accelerating at a constant rate of $3\,\text{m}\,\text{s}^{-2}$ for $5\,\text{s}$. Once at top speed the lion decelerates at $0.5\,\text{m}\,\text{s}^{-2}$. The zebra starts moving $1\,\text{s}$ after the lion started, accelerating at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ for $7\,\text{s}$ before maintaining a constant speed.

**a.** Show that the lion has not caught the zebra after $8\,\text{s}$.

**b.** Show that the gap between them at time $t\,\text{s}$, for $t>8$, after the start of the lion's motion is given by $\tfrac14t^2-5t+\tfrac{51}2$ and, hence, determine when the lion catches the zebra, or when the lion gets closest and how close it gets.

**Workflow**
1. Origin at the lion's start; clock starts when the lion moves. Write piecewise positions for each animal.
2. Lion: $0\le t\le5$: $1.5t^2$; $t\ge5$: $37.5+15(t-5)-0.25(t-5)^2$.
3. Zebra: $35$ for $t\le1$; $35+(t-1)^2$ for $1\le t\le8$; $84+14(t-8)$ for $t\ge8$.
4. Gap $=$ zebra $-$ lion; check it stays positive; minimise the quadratic by completing the square (vertex).

<details>
<summary>Worked solution</summary>

**a.** At $t=8$: lion $=37.5+45-2.25=80.25\,\text{m}$; zebra $=35+49=84\,\text{m}$. Gap $=3.75\,\text{m}>0$. (On $5\le t\le8$ the gap is $1.25t^2-19.5t+79.75$, least value $3.7\,\text{m}$ at $t=7.8$, so the lion has not caught it at any earlier time either.)

**b.** Using the printed model: $\tfrac14t^2-5t+\tfrac{51}2=\tfrac14(t-10)^2+\tfrac12>0$, so the lion never catches the zebra; it is closest at $t=10\,\text{s}$, when the gap is $0.5\,\text{m}$.

**Check against the stated data:** with the numbers as printed, zebra $-$ lion for $t>8$ works out as $\tfrac14t^2-\tfrac72t+\tfrac{63}4$. Its vertex ($t=7$) comes before $t=8$. So, from the given data, the gap is smallest ($\approx3.7\,\text{m}$ at $t=7.8\,\text{s}$) *before* $t=8$, and then it grows. The printed expression seems to use slightly different data. Either way, the lion does **not** catch the zebra. Use this as practice in checking a "show that" instead of trusting it.

</details>

### Sample Q10 — Overtaking a tractor *(Problem solving)*

A car is behind a tractor on a single-lane straight road with one lane in each direction. Both are moving at $15\,\text{m}\,\text{s}^{-1}$. The speed limit is $25\,\text{m}\,\text{s}^{-1}$, so the car wants to overtake. The safe distance between the car and the tractor is $20\,\text{m}$.

**a.** To overtake, the car goes onto the other side of the road and accelerates at a constant rate of $2\,\text{m}\,\text{s}^{-2}$ until reaching the speed limit, when it continues at constant speed. Show that the distance the car is ahead of the tractor at time $t\,\text{s}$ after it starts to accelerate is given by $t^2-20$ for $0<t\le5$, and deduce that the car is not a safe distance ahead of the tractor before reaching the speed limit.

**b.** The car pulls in ahead of the tractor once it is a safe distance ahead. Find the total time taken from the start of the overtaking manoeuvre until the car has safely overtaken the tractor.

**c.** To overtake safely on the single-lane road, when the car returns to the correct side of the road in front of the tractor there must be a gap between the car and oncoming traffic of at least $20\,\text{m}$. Assuming a car travelling in the opposite direction is moving at the speed limit, find the minimum distance it must be from the initial position of the overtaking car at the point at which it starts to overtake.

**Workflow**
1. Origin at the car's start; tractor starts $20\,\text{m}$ ahead. Car: $15t+t^2$; tractor: $20+15t$.
2. Time to reach $25\,\text{m}\,\text{s}^{-1}$: $t=5$; evaluate the lead there.
3. After $t=5$ the relative speed is $10\,\text{m}\,\text{s}^{-1}$ → time to build the lead to $20\,\text{m}$.
4. (c) Distance the car travels + distance the oncoming car travels in the same time + $20\,\text{m}$ gap.

<details>
<summary>Worked solution</summary>

**a.** Lead $=(15t+t^2)-(20+15t)=t^2-20$. Speed limit reached when $15+2t=25 \Rightarrow t=5$; lead then $=5\,\text{m}<20\,\text{m}$, so not yet safe.

**b.** For $t>5$: lead $=5+10(t-5)=20 \Rightarrow t=6.5\,\text{s}$.

**c.** Overtaking car travels $15(5)+25+25(1.5)=100+37.5=137.5\,\text{m}$. Oncoming car travels $25(6.5)=162.5\,\text{m}$.
Minimum initial separation $=137.5+162.5+20=320\,\text{m}$.

</details>

### Sample Q11 — Hockey balls meeting

Two hockey players are practising their shots. They are $90\,\text{m}$ apart and hit their balls on the ground directly towards each other. The first player hits his ball at $6\,\text{m}\,\text{s}^{-1}$ and the other hits hers at $4\,\text{m}\,\text{s}^{-1}$. Both balls decelerate at $0.1\,\text{m}\,\text{s}^{-2}$. Find the distance from the first player when the balls collide.

**Workflow**
1. Measure both positions from the first player.
2. Ball 1: $6t-0.05t^2$. Ball 2: $90-(4t-0.05t^2)$.
3. Equate; take the root at which both balls are still moving.

<details>
<summary>Worked solution</summary>

$6t-0.05t^2+4t-0.05t^2=90 \Rightarrow t^2-100t+900=0 \Rightarrow t=10$ (or $90$, rejected — ball 2 stops at $t=40$).
Distance $=6(10)-0.05(100)=55\,\text{m}$.

</details>

### Sample Q12 — Skier: total distance from a $v$–$t$ sketch

The sketch shows a velocity–time graph for a skier going down a slope: $v$ rises linearly from $0$ to $2v$ over $0\le t'\le t$; falls linearly from $2v$ to $v$ over $t\le t'\le5t$; then falls linearly to $0$ at $7t$. Given that the skier covers $80\,\text{m}$ during the first stage of acceleration, find the total distance covered.

**Workflow**
1. First triangle gives $vt=80$.
2. Express every other area as a multiple of $vt$.

<details>
<summary>Worked solution</summary>

Stage 1: $\tfrac12(t)(2v)=vt=80$. Stage 2: $\tfrac12(2v+v)(4t)=6vt$. Stage 3: $\tfrac12(2t)(v)=vt$.
Total $=8vt=640\,\text{m}$.

</details>

### Sample Q13 — Fly between two trains *(Proof)*

Two trains are travelling towards each other, one heading north at a constant speed of $u\,\text{m}\,\text{s}^{-1}$ and the other heading south at a constant speed of $v\,\text{m}\,\text{s}^{-1}$. When the trains are a distance $d\,\text{m}$ apart, a fly leaves the northbound train at a constant speed of $w\,\text{m}\,\text{s}^{-1}$. As soon as it reaches the other train, it instantly turns back travelling at $w\,\text{m}\,\text{s}^{-1}$ in the other direction. Show that the fly meets the southbound train having travelled a distance of $\dfrac{wd}{w+v}$ and returns to the northbound train when the train has travelled a distance of $\dfrac{2uwd}{(w+v)(w+u)}$.

**Workflow**
1. Closing speed of fly and southbound train $=w+v$ → time $d/(w+v)$.
2. Gap between the trains at that moment $=d-(u+v)\cdot\dfrac d{w+v}$.
3. Closing speed of fly and northbound train $=w+u$ → return time.
4. Northbound train distance $=u\times$ (total time); simplify.

<details>
<summary>Worked solution</summary>

Outward: $t_1=\dfrac d{w+v}$, fly distance $=\dfrac{wd}{w+v}$. ✓
Gap then: $d-\dfrac{(u+v)d}{w+v}=\dfrac{(w-u)d}{w+v}$, so $t_2=\dfrac{(w-u)d}{(w+v)(w+u)}$.
Northbound train: $u(t_1+t_2)=\dfrac{ud\,[(w+u)+(w-u)]}{(w+v)(w+u)}=\dfrac{2uwd}{(w+v)(w+u)}$. ✓

</details>

### Sample Q14 — Overtaking with equal deceleration *(Proof)*

Two cars are on the same straight road, the first one $s\,\text{m}$ ahead of the second and travelling in the same direction. The first car is moving at initial speed $v\,\text{m}\,\text{s}^{-1}$ away from the second car. The second car is moving at initial speed $u\,\text{m}\,\text{s}^{-1}$, where $u>v$. Both cars decelerate at a constant rate of $a\,\text{m}\,\text{s}^{-2}$.

**a.** Show that the second car overtakes at time $t=\dfrac s{u-v}$ irrespective of the deceleration, provided the cars do not come to rest before the second one passes.

**b.** Show also that the distance from the starting point of the second car to the point where it overtakes depends on $a$ and find a formula for that distance.

**Workflow**
1. Origin at the second car. Positions: $ut-\tfrac12at^2$ and $s+vt-\tfrac12at^2$.
2. Equate — the $\tfrac12at^2$ terms cancel.
3. Substitute $t$ back into the second car's position.

<details>
<summary>Worked solution</summary>

**a.** $ut-\tfrac12at^2=s+vt-\tfrac12at^2 \Rightarrow (u-v)t=s \Rightarrow t=\dfrac s{u-v}$ — independent of $a$.

**b.** Distance $=\dfrac{us}{u-v}-\dfrac{as^2}{2(u-v)^2}$, which contains $a$.

</details>

### Sample Q15 — Woman walking (9709/43/O/N/11 Q1)

A woman walks in a straight line. The woman's velocity $t$ seconds after passing through a fixed point $A$ on the line is $v\,\text{m}\,\text{s}^{-1}$. The graph of $v$ against $t$ consists of 4 straight line segments: from $(0,1.5)$ to $(30,2.1)$, to $(40,0)$, to $(52,-2.2)$, to $(60,0)$. The woman is at the point $B$ when $t=60$. Find

**a.** the woman's acceleration for $0<t<30$ and for $30<t<40$, **[3]**

**b.** the distance $AB$, **[2]**

**c.** the total distance walked by the woman. **[1]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q1 November 2011*

**Workflow**
1. Gradients of the first two segments.
2. Area above the axis (0–40) and area below (40–60), separately.
3. $AB$ = above − below; total distance = above + below.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{2.1-1.5}{30}=0.02\,\text{m}\,\text{s}^{-2}$; $a=\dfrac{0-2.1}{10}=-0.21\,\text{m}\,\text{s}^{-2}$.

**b.** Above: $\tfrac12(1.5+2.1)(30)+\tfrac12(10)(2.1)=54+10.5=64.5\,\text{m}$. Below: $\tfrac12(20)(2.2)=22\,\text{m}$. $AB=64.5-22=42.5\,\text{m}$.

**c.** $64.5+22=86.5\,\text{m}$.

</details>

### Sample Q16 — Car from $A$ to $B$ (9709/43/O/N/13 Q5)

A car travels in a straight line from $A$ to $B$, a distance of $12\,\text{km}$, taking $552$ seconds. The car starts from rest at $A$ and accelerates for $T_1\,\text{s}$ at $0.3\,\text{m}\,\text{s}^{-2}$, reaching a speed of $V\,\text{m}\,\text{s}^{-1}$. The car then continues to move at $V\,\text{m}\,\text{s}^{-1}$ for $T_2\,\text{s}$. It then decelerates for $T_3\,\text{s}$ at $1\,\text{m}\,\text{s}^{-2}$, coming to rest at $B$.

**a.** Sketch the velocity–time graph for the motion and express $T_1$ and $T_3$ in terms of $V$. **[3]**

**b.** Express the total distance travelled in terms of $V$ and show that $13V^2-3312V+72000=0$. Hence find the value of $V$. **[5]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q5 November 2013*

**Workflow**
1. Trapezium-shaped $v$–$t$ graph; $T=\Delta v/a$ for each sloping side.
2. $T_2=552-T_1-T_3$.
3. Area $=12000$ (convert km to m!) → quadratic.
4. Reject the root that makes $T_2<0$.

<details>
<summary>Worked solution</summary>

**a.** $T_1=\dfrac V{0.3}=\dfrac{10V}3$, $T_3=V$.

**b.** $T_2=552-\dfrac{13V}3$. Distance $=\tfrac12V\cdot\dfrac{10V}3+V\left(552-\dfrac{13V}3\right)+\tfrac12V^2=552V-\dfrac{13V^2}6=12000$
$\Rightarrow 13V^2-3312V+72000=0 \Rightarrow V=\dfrac{3312\pm2688}{26}=24$ or $230.8$.
$V=230.8$ gives $T_2<0$, so $V=24$.

</details>

### Sample Q17 — Particle between $A$ and $B$ (9709/42/O/N/10 Q6)

The diagram shows the velocity–time graph for a particle $P$ which travels on a straight line $AB$, where $v\,\text{m}\,\text{s}^{-1}$ is the velocity of $P$ at time $t\,\text{s}$. The graph consists of five straight line segments. The particle starts from rest when $t=0$ at a point $X$ on the line between $A$ and $B$ and moves towards $A$. The particle comes to rest at $A$ when $t=2.5$.

**a.** Given that the distance $XA$ is $4\,\text{m}$, find the greatest speed reached by $P$ during this stage of the motion. **[2]**

**b.** In the second stage, $P$ starts from rest at $A$ when $t=2.5$ and moves towards $B$. The distance $AB$ is $48\,\text{m}$. The particle takes $12\,\text{s}$ to travel from $A$ to $B$ and comes to rest at $B$. For the first $2\,\text{s}$ of this stage $P$ accelerates at $3\,\text{m}\,\text{s}^{-2}$, reaching a velocity of $V\,\text{m}\,\text{s}^{-1}$. Find the value of $V$. **[2]**

**c.** Find the value of $t$ at which $P$ starts to decelerate during this stage. **[3]**

**d.** Find the deceleration of $P$ immediately before it reaches $B$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q6 November 2010*

**Workflow**
1. Stage 1 is a triangle below the axis: area $=4$ with base $2.5$.
2. Stage 2: $V=u+at$.
3. Let the constant-speed time be $T$; trapezium area $=48$ with total base $12$.
4. Deceleration time $=12-2-T$; deceleration $=V/\text{that time}$.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(2.5)v_{\max}=4 \Rightarrow v_{\max}=3.2\,\text{m}\,\text{s}^{-1}$.

**b.** $V=0+3(2)=6$.

**c.** $\tfrac12(2)(6)+6T+\tfrac12(10-T)(6)=36+3T=48 \Rightarrow T=4$. Deceleration starts at $t=2.5+2+4=8.5$.

**d.** Decelerates from $6$ to $0$ in $14.5-8.5=6\,\text{s}$: deceleration $=1\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Spaced recall

Revisit this chapter after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q2, Q5, Q7, Q8**.

They cover:

- the sign of deceleration
- multi-stage velocity–time graphs
- splitting the motion where velocity changes sign
- a sudden jump in velocity

These question types are most likely to catch you out, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Kinematics of motion in a straight line (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/kinematics-of-motion-in-a-straight-line) — diagram-led summary of the same sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* above come from the coursebook's chapter-end pages. The checklist is copied word for word. The questions are in their original order, with Cambridge past-paper codes where the coursebook gives them. The workflows and worked solutions are written for this repo. Every numerical answer was worked out again, using $g=10\,\text{m}\,\text{s}^{-2}$. The examples and practice set earlier in the file are new questions written in the same style.

---

**This is chapter 1 of 9 in Mechanics (Paper 4).** Next up: **Chapter 2 — Force and motion in one dimension**.
