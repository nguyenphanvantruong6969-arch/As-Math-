# Chapter 6 — General motion in a straight line

**Paper:** Mechanics (9709/4) · **Coursebook chapter 6** (of 9) · **Cambridge 9709 syllabus reference:** the calculus part of 4.2 Kinematics of motion in a straight line — differentiation and integration with respect to time for motion where acceleration is **not** constant. *(Constant-acceleration motion, SUVAT, and the graphical work are [Chapter 1](01-Velocity-and-Acceleration.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.2) | Covered in |
|---|---|
| Use differentiation and integration with respect to time to solve problems concerning displacement, velocity, and acceleration *(restricted to techniques from Pure Mathematics 1)* | Steps 1–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| From $s$ to $v$ to $a$ | Differentiate: $v=\dfrac{ds}{dt}$, $a=\dfrac{dv}{dt}=\dfrac{d^2s}{dt^2}$ |
| From $a$ to $v$ to $s$ | Integrate: $v=\displaystyle\int a\,dt$, $s=\displaystyle\int v\,dt$. Find each constant from a known starting value. |
| Maximum or minimum velocity | Solve $a=0$. Check whether it is a maximum or minimum. |
| Displacement from $t_1$ to $t_2$ | $\displaystyle\int_{t_1}^{t_2}v\,dt$ |
| Total distance when the particle turns round | Split at every time when $v=0$. Add the sizes of the pieces. |
| Calculus you need | Only Pure Mathematics 1: the power rule (including fractional and negative powers) and the $(at+b)^n$ rule. |

---

## Why this matters

In [Chapter 1](01-Velocity-and-Acceleration.md) the acceleration was constant. Here it **changes with time**: you are given $a$, $v$ or $s$ as a formula in $t$. SUVAT no longer works, so you use calculus instead.

**Links to other chapters:**
- **Chapter 1:** the ideas are the same (displacement, velocity, acceleration, splitting for distance). Only the method changes: calculus replaces SUVAT and graph reading.
- **Pure Mathematics 1 (Differentiation and Integration):** the same rules, with $t$ in place of $x$.

---

## Concept breakdown — smallest step first

### Step 1 — Why calculus is needed here

SUVAT only works when the acceleration is constant. If $a$ changes with time, SUVAT gives wrong answers. Instead:
- **differentiate** to go from displacement to velocity to acceleration;
- **integrate** to go back from acceleration to velocity to displacement.

### Step 2 — Differentiating: $s(t)\to v(t)\to a(t)$

$$v=\frac{ds}{dt} \qquad\qquad a=\frac{dv}{dt}=\frac{d^2s}{dt^2}$$
Differentiate $s$ once to get the velocity, and again to get the acceleration. Use the power rule from Pure Mathematics 1 (Example 1).

<figure class="graph graph--wide" id="fig-m6-derivatives">
<svg viewBox="0 0 740 340" width="100%" role="img" aria-label="Three graphs on the same time axis for 0 to 4 seconds: the displacement s equals t cubed minus 6t squared plus 9t, which rises to 4 at t equals 1, falls to 0 at t equals 3 and rises to 4 at t equals 4; its velocity 3t squared minus 12t plus 9, which is zero at t equals 1 and 3 with a minimum of minus 3 at t equals 2; and its acceleration 6t minus 12, a rising line that crosses zero at t equals 2.">
<g class="panel" data-frame="-0.5 4.5 -2 6 30 56 210 220">
<text class="panel-title" x="135" y="44" text-anchor="middle">displacement</text>
<path class="axis" d="M30 221H240"/>
<path class="axis" d="M51 276V56"/>
<path class="axis-head" d="M247 221L237 216.5L237 225.5Z"/>
<path class="axis-head" d="M51 49L46.5 59L55.5 59Z"/>
<text class="label label-sm" x="244" y="241" text-anchor="end">t</text>
<text class="label label-sm" x="61" y="60">y</text>
<path class="tick" d="M93 217.5V224.5"/>
<text class="tick-num" x="93" y="239" text-anchor="middle">1</text>
<path class="tick" d="M135 217.5V224.5"/>
<text class="tick-num" x="135" y="239" text-anchor="middle">2</text>
<path class="tick" d="M177 217.5V224.5"/>
<text class="tick-num" x="177" y="239" text-anchor="middle">3</text>
<path class="tick" d="M219 217.5V224.5"/>
<text class="tick-num" x="219" y="239" text-anchor="middle">4</text>
<path class="tick" d="M47.5 111H54.5"/>
<text class="tick-num" x="40" y="115" text-anchor="end">4</text>
<text class="tick-num" x="43" y="238" text-anchor="end">0</text>
<path class="curve" data-fn="poly:1,-6,9,0" d="M51 221L51.8 216.6L52.5 212.3L53.3 208.2L54 204.1L54.8 200.1L55.5 196.3L56.3 192.5L57 188.8L57.8 185.3L58.5 181.8L59.3 178.4L60 175.1L60.8 172L61.5 168.9L62.3 165.9L63 163L63.8 160.1L64.5 157.4L65.3 154.8L66.1 152.2L66.8 149.8L67.6 147.4L68.3 145.1L69.1 142.9L69.8 140.8L70.6 138.7L71.3 136.8L72.1 134.9L72.8 133.1L73.6 131.4L74.3 129.7L75.1 128.2L75.8 126.7L76.6 125.2L77.3 123.9L78.1 122.6L78.8 121.4L79.6 120.3L80.3 119.2L81.1 118.2L81.9 117.3L82.6 116.5L83.4 115.7L84.1 115L84.9 114.3L85.6 113.7L86.4 113.2L87.1 112.7L87.9 112.3L88.6 111.9L89.4 111.6L90.1 111.4L90.9 111.2L91.6 111.1L92.4 111L93.1 111L93.9 111L94.6 111.1L95.4 111.3L96.2 111.5L96.9 111.7L97.7 112L98.4 112.3L99.2 112.7L99.9 113.1L100.7 113.6L101.4 114.1L102.2 114.6L102.9 115.2L103.7 115.9L104.4 116.6L105.2 117.3L105.9 118L106.7 118.8L107.4 119.6L108.2 120.5L108.9 121.4L109.7 122.3L110.4 123.3L111.2 124.3L112 125.3L112.7 126.3L113.5 127.4L114.2 128.5L115 129.6L115.7 130.8L116.5 132L117.2 133.2L118 134.4L118.7 135.6L119.5 136.9L120.2 138.2L121 139.5L121.7 140.8L122.5 142.1L123.2 143.5L124 144.9L124.7 146.3L125.5 147.7L126.3 149.1L127 150.5L127.8 151.9L128.5 153.3L129.3 154.8L130 156.2L130.8 157.7L131.5 159.2L132.3 160.6L133 162.1L133.8 163.6L134.5 165.1L135.3 166.5L136 168L136.8 169.5L137.5 171L138.3 172.4L139 173.9L139.8 175.4L140.5 176.8L141.3 178.3L142.1 179.7L142.8 181.2L143.6 182.6L144.3 184L145.1 185.4L145.8 186.8L146.6 188.1L147.3 189.5L148.1 190.8L148.8 192.2L149.6 193.5L150.3 194.8L151.1 196L151.8 197.3L152.6 198.5L153.3 199.7L154.1 200.9L154.8 202.1L155.6 203.2L156.4 204.3L157.1 205.4L157.9 206.5L158.6 207.5L159.4 208.5L160.1 209.4L160.9 210.4L161.6 211.3L162.4 212.2L163.1 213L163.9 213.8L164.6 214.5L165.4 215.3L166.1 216L166.9 216.6L167.6 217.2L168.4 217.8L169.1 218.3L169.9 218.8L170.6 219.2L171.4 219.6L172.2 219.9L172.9 220.2L173.7 220.5L174.4 220.7L175.2 220.8L175.9 220.9L176.7 221L177.4 221L178.2 220.9L178.9 220.8L179.7 220.7L180.4 220.4L181.2 220.2L181.9 219.8L182.7 219.4L183.4 219L184.2 218.4L184.9 217.9L185.7 217.2L186.4 216.5L187.2 215.7L188 214.9L188.7 214L189.5 213L190.2 212L191 210.9L191.7 209.7L192.5 208.4L193.2 207.1L194 205.7L194.7 204.2L195.5 202.7L196.2 201.1L197 199.4L197.7 197.6L198.5 195.7L199.2 193.8L200 191.8L200.7 189.7L201.5 187.5L202.3 185.2L203 182.8L203.8 180.4L204.5 177.9L205.3 175.3L206 172.6L206.8 169.8L207.5 166.9L208.3 163.9L209 160.8L209.8 157.7L210.5 154.4L211.3 151.1L212 147.6L212.8 144.1L213.5 140.4L214.3 136.7L215 132.9L215.8 128.9L216.5 124.9L217.3 120.7L218.1 116.5L218.8 112.1L219.6 107.7L220.3 103.1L221.1 98.4L221.8 93.6L222.6 88.8L223.3 83.8L224.1 78.6L224.8 73.4L225.6 68.1L226.3 62.6L227.1 57L227.2 56"/>
<circle class="point-key" data-id="peak" cx="93" cy="111" r="4.6"/>
<circle class="point-key" data-id="trough" cx="177" cy="221" r="4.6"/>
<circle class="point-open" data-id="infl" cx="135" cy="166" r="4.6"/>
<circle class="point" data-id="end" cx="219" cy="111" r="4.6"/>
<text class="label label-sm" x="101" y="103" text-anchor="start">s = 4</text>
<text class="label label-sm" x="185" y="239" text-anchor="start">s = 0</text>
<text class="label label-sm label-work" x="135" y="300" text-anchor="middle">s = t³ − 6t² + 9t</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -5 10 265 56 210 220">
<text class="panel-title" x="370" y="44" text-anchor="middle">velocity</text>
<path class="axis" d="M265 202.7H475"/>
<path class="axis" d="M286 276V56"/>
<path class="axis-head" d="M482 202.7L472 198.2L472 207.2Z"/>
<path class="axis-head" d="M286 49L281.5 59L290.5 59Z"/>
<text class="label label-sm" x="479" y="222.7" text-anchor="end">t</text>
<text class="label label-sm" x="296" y="60">y</text>
<path class="tick" d="M328 199.2V206.2"/>
<text class="tick-num" x="328" y="220.7" text-anchor="middle">1</text>
<path class="tick" d="M370 199.2V206.2"/>
<text class="tick-num" x="370" y="220.7" text-anchor="middle">2</text>
<path class="tick" d="M412 199.2V206.2"/>
<text class="tick-num" x="412" y="220.7" text-anchor="middle">3</text>
<path class="tick" d="M454 199.2V206.2"/>
<text class="tick-num" x="454" y="220.7" text-anchor="middle">4</text>
<path class="tick" d="M282.5 246.7H289.5"/>
<text class="tick-num" x="275" y="250.7" text-anchor="end">−3</text>
<path class="tick" d="M282.5 70.7H289.5"/>
<text class="tick-num" x="275" y="74.7" text-anchor="end">9</text>
<text class="tick-num" x="278" y="219.7" text-anchor="end">0</text>
<path class="curve" data-fn="poly:3,-12,9" d="M286 70.7Q371.7 429.9 457.4 56"/>
<circle class="point-key" data-id="rest1" cx="328" cy="202.7" r="4.6"/>
<circle class="point-key" data-id="rest3" cx="412" cy="202.7" r="4.6"/>
<circle class="point" data-id="vmin" cx="370" cy="246.7" r="4.6"/>
<circle class="point" data-id="v0" cx="286" cy="70.7" r="4.6"/>
<text class="label label-sm" x="370" y="264.7" text-anchor="middle">min v = −3</text>
<text class="label label-sm label-work" x="370" y="300" text-anchor="middle">v = 3t² − 12t + 9 (gradient of s)</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -14 14 500 56 210 220">
<text class="panel-title" x="605" y="44" text-anchor="middle">acceleration</text>
<path class="axis" d="M500 166H710"/>
<path class="axis" d="M521 276V56"/>
<path class="axis-head" d="M717 166L707 161.5L707 170.5Z"/>
<path class="axis-head" d="M521 49L516.5 59L525.5 59Z"/>
<text class="label label-sm" x="714" y="186" text-anchor="end">t</text>
<text class="label label-sm" x="531" y="60">y</text>
<path class="tick" d="M563 162.5V169.5"/>
<text class="tick-num" x="563" y="184" text-anchor="middle">1</text>
<path class="tick" d="M605 162.5V169.5"/>
<text class="tick-num" x="605" y="184" text-anchor="middle">2</text>
<path class="tick" d="M647 162.5V169.5"/>
<text class="tick-num" x="647" y="184" text-anchor="middle">3</text>
<path class="tick" d="M689 162.5V169.5"/>
<text class="tick-num" x="689" y="184" text-anchor="middle">4</text>
<path class="tick" d="M517.5 260.3H524.5"/>
<text class="tick-num" x="510" y="264.3" text-anchor="end">−12</text>
<path class="tick" d="M517.5 71.7H524.5"/>
<text class="tick-num" x="510" y="75.7" text-anchor="end">12</text>
<text class="tick-num" x="513" y="183" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:6,-12" d="M521 260.3L521.8 259.4L522.5 258.6L523.3 257.8L524 256.9L524.8 256.1L525.5 255.2L526.3 254.4L527 253.5L527.8 252.7L528.5 251.8L529.3 251L530 250.2L530.8 249.3L531.5 248.5L532.3 247.6L533 246.8L533.8 245.9L534.5 245.1L535.3 244.2L536 243.4L536.8 242.5L537.6 241.7L538.3 240.9L539.1 240L539.8 239.2L540.6 238.3L541.3 237.5L542.1 236.6L542.8 235.8L543.6 234.9L544.3 234.1L545.1 233.3L545.8 232.4L546.6 231.6L547.3 230.7L548.1 229.9L548.8 229L549.6 228.2L550.3 227.3L551.1 226.5L551.9 225.7L552.6 224.8L553.4 224L554.1 223.1L554.9 222.3L555.6 221.4L556.4 220.6L557.1 219.7L557.9 218.9L558.6 218.1L559.4 217.2L560.1 216.4L560.9 215.5L561.6 214.7L562.4 213.8L563.1 213L563.9 212.1L564.6 211.3L565.4 210.5L566.1 209.6L566.9 208.8L567.7 207.9L568.4 207.1L569.2 206.2L569.9 205.4L570.7 204.5L571.4 203.7L572.2 202.9L572.9 202L573.7 201.2L574.4 200.3L575.2 199.5L575.9 198.6L576.7 197.8L577.4 196.9L578.2 196.1L578.9 195.2L579.7 194.4L580.4 193.6L581.2 192.7L582 191.9L582.7 191L583.5 190.2L584.2 189.3L585 188.5L585.7 187.6L586.5 186.8L587.2 186L588 185.1L588.7 184.3L589.5 183.4L590.2 182.6L591 181.7L591.7 180.9L592.5 180L593.2 179.2L594 178.4L594.7 177.5L595.5 176.7L596.2 175.8L597 175L597.8 174.1L598.5 173.3L599.3 172.4L600 171.6L600.8 170.8L601.5 169.9L602.3 169.1L603 168.2L603.8 167.4L604.5 166.5L605.3 165.7L606 164.8L606.8 164L607.5 163.2L608.3 162.3L609 161.5L609.8 160.6L610.5 159.8L611.3 158.9L612.1 158.1L612.8 157.2L613.6 156.4L614.3 155.6L615.1 154.7L615.8 153.9L616.6 153L617.3 152.2L618.1 151.3L618.8 150.5L619.6 149.6L620.3 148.8L621.1 147.9L621.8 147.1L622.6 146.3L623.3 145.4L624.1 144.6L624.8 143.7L625.6 142.9L626.4 142L627.1 141.2L627.9 140.3L628.6 139.5L629.4 138.7L630.1 137.8L630.9 137L631.6 136.1L632.4 135.3L633.1 134.4L633.9 133.6L634.6 132.7L635.4 131.9L636.1 131.1L636.9 130.2L637.6 129.4L638.4 128.5L639.1 127.7L639.9 126.8L640.6 126L641.4 125.1L642.2 124.3L642.9 123.5L643.7 122.6L644.4 121.8L645.2 120.9L645.9 120.1L646.7 119.2L647.4 118.4L648.2 117.5L648.9 116.7L649.7 115.9L650.4 115L651.2 114.2L651.9 113.3L652.7 112.5L653.4 111.6L654.2 110.8L654.9 109.9L655.7 109.1L656.5 108.2L657.2 107.4L658 106.6L658.7 105.7L659.5 104.9L660.2 104L661 103.2L661.7 102.3L662.5 101.5L663.2 100.6L664 99.8L664.7 99L665.5 98.1L666.2 97.3L667 96.4L667.7 95.6L668.5 94.7L669.2 93.9L670 93L670.7 92.2L671.5 91.4L672.3 90.5L673 89.7L673.8 88.8L674.5 88L675.3 87.1L676 86.3L676.8 85.4L677.5 84.6L678.3 83.8L679 82.9L679.8 82.1L680.5 81.2L681.3 80.4L682 79.5L682.8 78.7L683.5 77.8L684.3 77L685 76.2L685.8 75.3L686.5 74.5L687.3 73.6L688.1 72.8L688.8 71.9L689.6 71.1L690.3 70.2L691.1 69.4L691.8 68.6L692.6 67.7L693.3 66.9L694.1 66L694.8 65.2L695.6 64.3L696.3 63.5L697.1 62.6L697.8 61.8L698.6 60.9L699.3 60.1L700.1 59.3L700.8 58.4L701.6 57.6"/>
<circle class="point" data-id="a0" cx="521" cy="260.3" r="4.6"/>
<circle class="point-key" data-id="a-zero" cx="605" cy="166" r="4.6"/>
<circle class="point" data-id="a4" cx="689" cy="71.7" r="4.6"/>
<text class="label label-sm" x="613" y="156" text-anchor="start">a = 0 at t = 2</text>
<text class="label label-sm label-work" x="605" y="300" text-anchor="middle">a = 6t − 12 (gradient of v)</text>
</g>
</svg>
<figcaption><strong>Each graph is the gradient of the one before.</strong> v = ds/dt is zero where s has its turning points (t = 1, 3); a = dv/dt is zero where v is at its minimum (t = 2), which is also where s changes from bending down to bending up. Going right to left, integrate.</figcaption>
</figure>

### Step 3 — Integrating: $a(t)\to v(t)\to s(t)$

$$v=\int a\,dt \qquad\qquad s=\int v\,dt$$
Each integration adds a **constant**, $+c$. Find it from information in the question, for example "starts from rest" ($v=0$ when $t=0$) or "starts at $O$" ($s=0$ when $t=0$) (Example 2).

For an expression like $(2t+1)^3$, use the reverse chain rule: divide by the new power **and** by the number in front of $t$ (Example 6).

<figure class="graph graph--wide" id="fig-m6-constants">
<svg viewBox="0 0 740 380" width="100%" role="img" aria-label="Left: three velocity curves 3t squared minus 12t plus C for C equal to 3, 9 and 15, vertical shifts of each other; the condition that v is 9 at t equals 0 picks C equal to 9. Right: three displacement curves with constants minus 2, 0 and 2; the condition s equals 0 at t equals 0 picks the middle one.">
<g class="panel" data-frame="-0.5 4.5 -8 22 40 56 300 260">
<text class="panel-title" x="190" y="44" text-anchor="middle">integrate a to get v</text>
<path class="axis" d="M40 246.7H340"/>
<path class="axis" d="M70 316V56"/>
<path class="axis-head" d="M347 246.7L337 242.2L337 251.2Z"/>
<path class="axis-head" d="M70 49L65.5 59L74.5 59Z"/>
<text class="label label-sm" x="344" y="266.7" text-anchor="end">t</text>
<text class="label label-sm" x="80" y="60">y</text>
<path class="tick" d="M130 243.2V250.2"/>
<text class="tick-num" x="130" y="264.7" text-anchor="middle">1</text>
<path class="tick" d="M190 243.2V250.2"/>
<text class="tick-num" x="190" y="264.7" text-anchor="middle">2</text>
<path class="tick" d="M250 243.2V250.2"/>
<text class="tick-num" x="250" y="264.7" text-anchor="middle">3</text>
<path class="tick" d="M310 243.2V250.2"/>
<text class="tick-num" x="310" y="264.7" text-anchor="middle">4</text>
<path class="tick" d="M66.5 168.7H73.5"/>
<text class="tick-num" x="59" y="172.7" text-anchor="end">9</text>
<text class="tick-num" x="62" y="263.7" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:3,-12,3" d="M70 220.7Q112.7 294.6 155.4 316M224.6 316Q276.3 290.1 328 187.1"/>
<path class="curve" data-fn="poly:3,-12,9" d="M70 168.7Q199 392.3 328 135.1"/>
<path class="curve-3" data-fn="poly:3,-12,15" d="M70 116.7Q166 283.1 262 183.2"/>
<circle class="point-key" data-id="given" cx="70" cy="168.7" r="4.6"/>
<text class="label label-sm label-work" x="80" y="158.7" text-anchor="start">v(0) = 9 fixes C = 9</text>
<text class="label label-sm" x="190" y="340" text-anchor="middle">dashed: C = 3 and C = 15; all share a = 6t − 12</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -6 10 400 56 300 260">
<text class="panel-title" x="550" y="44" text-anchor="middle">integrate v to get s</text>
<path class="axis" d="M400 218.5H700"/>
<path class="axis" d="M430 316V56"/>
<path class="axis-head" d="M707 218.5L697 214L697 223Z"/>
<path class="axis-head" d="M430 49L425.5 59L434.5 59Z"/>
<text class="label label-sm" x="704" y="238.5" text-anchor="end">t</text>
<text class="label label-sm" x="440" y="60">y</text>
<path class="tick" d="M490 215V222"/>
<text class="tick-num" x="490" y="236.5" text-anchor="middle">1</text>
<path class="tick" d="M550 215V222"/>
<text class="tick-num" x="550" y="236.5" text-anchor="middle">2</text>
<path class="tick" d="M610 215V222"/>
<text class="tick-num" x="610" y="236.5" text-anchor="middle">3</text>
<path class="tick" d="M670 215V222"/>
<text class="tick-num" x="670" y="236.5" text-anchor="middle">4</text>
<path class="tick" d="M426.5 251H433.5"/>
<text class="tick-num" x="419" y="255" text-anchor="end">−2</text>
<path class="tick" d="M426.5 186H433.5"/>
<text class="tick-num" x="419" y="190" text-anchor="end">2</text>
<text class="tick-num" x="422" y="235.5" text-anchor="end">0</text>
<path class="curve-3" data-fn="poly:1,-6,9,-2" d="M430 251L431.1 248.5L432.1 246L433.1 243.6L434.2 241.2L435.2 238.9L436.3 236.7L437.4 234.5L438.4 232.4L439.4 230.3L440.5 228.3L441.6 226.3L442.6 224.4L443.6 222.6L444.7 220.8L445.8 219L446.8 217.3L447.9 215.7L448.9 214.1L449.9 212.6L451 211.1L452.1 209.6L453.1 208.2L454.1 206.9L455.2 205.6L456.2 204.3L457.3 203.1L458.4 202L459.4 200.8L460.4 199.8L461.5 198.7L462.6 197.8L463.6 196.8L464.6 195.9L465.7 195.1L466.8 194.3L467.8 193.5L468.9 192.8L469.9 192.1L470.9 191.4L472 190.8L473.1 190.3L474.1 189.7L475.1 189.2L476.2 188.8L477.2 188.4L478.3 188L479.4 187.6L480.4 187.3L481.4 187L482.5 186.8L483.6 186.6L484.6 186.4L485.6 186.3L486.7 186.2L487.8 186.1L488.8 186L489.9 186L490.9 186L491.9 186.1L493 186.1L494.1 186.2L495.1 186.3L496.1 186.5L497.2 186.7L498.2 186.9L499.3 187.1L500.4 187.4L501.4 187.6L502.4 188L503.5 188.3L504.6 188.6L505.6 189L506.6 189.4L507.7 189.8L508.8 190.3L509.8 190.7L510.9 191.2L511.9 191.7L513 192.2L514 192.8L515 193.3L516.1 193.9L517.1 194.5L518.2 195.1L519.2 195.7L520.3 196.3L521.4 197L522.4 197.7L523.5 198.3L524.5 199L525.5 199.7L526.6 200.5L527.7 201.2L528.7 201.9L529.8 202.7L530.8 203.4L531.9 204.2L532.9 205L534 205.8L535 206.6L536 207.4L537.1 208.2L538.1 209L539.2 209.8L540.2 210.6L541.3 211.5L542.4 212.3L543.4 213.2L544.5 214L545.5 214.9L546.5 215.7L547.6 216.6L548.6 217.4L549.7 218.3L550.8 219.1L551.8 220L552.9 220.8L553.9 221.7L555 222.5L556 223.4L557 224.2L558.1 225L559.2 225.9L560.2 226.7L561.2 227.5L562.3 228.4L563.4 229.2L564.4 230L565.5 230.8L566.5 231.6L567.5 232.4L568.6 233.1L569.6 233.9L570.7 234.7L571.8 235.4L572.8 236.1L573.9 236.9L574.9 237.6L576 238.3L577 239L578 239.6L579.1 240.3L580.1 240.9L581.2 241.6L582.2 242.2L583.3 242.8L584.4 243.4L585.4 243.9L586.5 244.5L587.5 245L588.5 245.5L589.6 246L590.6 246.5L591.7 246.9L592.8 247.4L593.8 247.8L594.9 248.2L595.9 248.5L597 248.9L598 249.2L599.1 249.5L600.1 249.7L601.1 250L602.2 250.2L603.2 250.4L604.3 250.6L605.4 250.7L606.4 250.8L607.5 250.9L608.5 251L609.5 251L610.6 251L611.6 251L612.7 250.9L613.8 250.8L614.8 250.7L615.8 250.5L616.9 250.3L618 250.1L619 249.8L620 249.6L621.1 249.2L622.1 248.9L623.2 248.5L624.2 248L625.3 247.6L626.4 247.1L627.4 246.5L628.5 245.9L629.5 245.3L630.5 244.6L631.6 243.9L632.6 243.2L633.7 242.4L634.8 241.6L635.8 240.7L636.9 239.8L637.9 238.8L639 237.8L640 236.8L641 235.7L642.1 234.6L643.1 233.4L644.2 232.2L645.2 230.9L646.3 229.6L647.4 228.2L648.4 226.8L649.5 225.3L650.5 223.8L651.6 222.2L652.6 220.6L653.6 218.9L654.7 217.2L655.8 215.5L656.8 213.6L657.9 211.8L658.9 209.8L660 207.8L661 205.8L662 203.7L663.1 201.6L664.1 199.3L665.2 197.1L666.2 194.8L667.3 192.4L668.4 189.9L669.4 187.5L670.5 184.9L671.5 182.3L672.5 179.6L673.6 176.9L674.6 174.1L675.7 171.2L676.8 168.3L677.8 165.3L678.9 162.3L679.9 159.1L681 156L682 152.7"/>
<path class="curve" data-fn="poly:1,-6,9,0" d="M430 218.5L431.1 216L432.1 213.5L433.1 211.1L434.2 208.7L435.2 206.4L436.3 204.2L437.4 202L438.4 199.9L439.4 197.8L440.5 195.8L441.6 193.8L442.6 191.9L443.6 190.1L444.7 188.3L445.8 186.5L446.8 184.8L447.9 183.2L448.9 181.6L449.9 180.1L451 178.6L452.1 177.1L453.1 175.7L454.1 174.4L455.2 173.1L456.2 171.8L457.3 170.6L458.4 169.5L459.4 168.3L460.4 167.3L461.5 166.2L462.6 165.3L463.6 164.3L464.6 163.4L465.7 162.6L466.8 161.8L467.8 161L468.9 160.3L469.9 159.6L470.9 158.9L472 158.3L473.1 157.8L474.1 157.2L475.1 156.7L476.2 156.3L477.2 155.9L478.3 155.5L479.4 155.1L480.4 154.8L481.4 154.5L482.5 154.3L483.6 154.1L484.6 153.9L485.6 153.8L486.7 153.7L487.8 153.6L488.8 153.5L489.9 153.5L490.9 153.5L491.9 153.6L493 153.6L494.1 153.7L495.1 153.8L496.1 154L497.2 154.2L498.2 154.4L499.3 154.6L500.4 154.9L501.4 155.1L502.4 155.5L503.5 155.8L504.6 156.1L505.6 156.5L506.6 156.9L507.7 157.3L508.8 157.8L509.8 158.2L510.9 158.7L511.9 159.2L513 159.7L514 160.3L515 160.8L516.1 161.4L517.1 162L518.2 162.6L519.2 163.2L520.3 163.8L521.4 164.5L522.4 165.2L523.5 165.8L524.5 166.5L525.5 167.2L526.6 168L527.7 168.7L528.7 169.4L529.8 170.2L530.8 170.9L531.9 171.7L532.9 172.5L534 173.3L535 174.1L536 174.9L537.1 175.7L538.1 176.5L539.2 177.3L540.2 178.1L541.3 179L542.4 179.8L543.4 180.7L544.5 181.5L545.5 182.4L546.5 183.2L547.6 184.1L548.6 184.9L549.7 185.8L550.8 186.6L551.8 187.5L552.9 188.3L553.9 189.2L555 190L556 190.9L557 191.7L558.1 192.5L559.2 193.4L560.2 194.2L561.2 195L562.3 195.9L563.4 196.7L564.4 197.5L565.5 198.3L566.5 199.1L567.5 199.9L568.6 200.6L569.6 201.4L570.7 202.2L571.8 202.9L572.8 203.6L573.9 204.4L574.9 205.1L576 205.8L577 206.5L578 207.1L579.1 207.8L580.1 208.4L581.2 209.1L582.2 209.7L583.3 210.3L584.4 210.9L585.4 211.4L586.5 212L587.5 212.5L588.5 213L589.6 213.5L590.6 214L591.7 214.4L592.8 214.9L593.8 215.3L594.9 215.7L595.9 216L597 216.4L598 216.7L599.1 217L600.1 217.2L601.1 217.5L602.2 217.7L603.2 217.9L604.3 218.1L605.4 218.2L606.4 218.3L607.5 218.4L608.5 218.5L609.5 218.5L610.6 218.5L611.6 218.5L612.7 218.4L613.8 218.3L614.8 218.2L615.8 218L616.9 217.8L618 217.6L619 217.3L620 217.1L621.1 216.7L622.1 216.4L623.2 216L624.2 215.5L625.3 215.1L626.4 214.6L627.4 214L628.5 213.4L629.5 212.8L630.5 212.1L631.6 211.4L632.6 210.7L633.7 209.9L634.8 209.1L635.8 208.2L636.9 207.3L637.9 206.3L639 205.3L640 204.3L641 203.2L642.1 202.1L643.1 200.9L644.2 199.7L645.2 198.4L646.3 197.1L647.4 195.7L648.4 194.3L649.5 192.8L650.5 191.3L651.6 189.7L652.6 188.1L653.6 186.4L654.7 184.7L655.8 183L656.8 181.1L657.9 179.3L658.9 177.3L660 175.3L661 173.3L662 171.2L663.1 169.1L664.1 166.8L665.2 164.6L666.2 162.3L667.3 159.9L668.4 157.4L669.4 155L670.5 152.4L671.5 149.8L672.5 147.1L673.6 144.4L674.6 141.6L675.7 138.7L676.8 135.8L677.8 132.8L678.9 129.8L679.9 126.6L681 123.5L682 120.2"/>
<path class="curve-3" data-fn="poly:1,-6,9,2" d="M430 186L431.1 183.5L432.1 181L433.1 178.6L434.2 176.2L435.2 173.9L436.3 171.7L437.4 169.5L438.4 167.4L439.4 165.3L440.5 163.3L441.6 161.3L442.6 159.4L443.6 157.6L444.7 155.8L445.8 154L446.8 152.3L447.9 150.7L448.9 149.1L449.9 147.6L451 146.1L452.1 144.6L453.1 143.2L454.1 141.9L455.2 140.6L456.2 139.3L457.3 138.1L458.4 137L459.4 135.8L460.4 134.8L461.5 133.7L462.6 132.8L463.6 131.8L464.6 130.9L465.7 130.1L466.8 129.3L467.8 128.5L468.9 127.8L469.9 127.1L470.9 126.4L472 125.8L473.1 125.3L474.1 124.7L475.1 124.2L476.2 123.8L477.2 123.4L478.3 123L479.4 122.6L480.4 122.3L481.4 122L482.5 121.8L483.6 121.6L484.6 121.4L485.6 121.3L486.7 121.2L487.8 121.1L488.8 121L489.9 121L490.9 121L491.9 121.1L493 121.1L494.1 121.2L495.1 121.3L496.1 121.5L497.2 121.7L498.2 121.9L499.3 122.1L500.4 122.4L501.4 122.6L502.4 123L503.5 123.3L504.6 123.6L505.6 124L506.6 124.4L507.7 124.8L508.8 125.3L509.8 125.7L510.9 126.2L511.9 126.7L513 127.2L514 127.8L515 128.3L516.1 128.9L517.1 129.5L518.2 130.1L519.2 130.7L520.3 131.3L521.4 132L522.4 132.7L523.5 133.3L524.5 134L525.5 134.7L526.6 135.5L527.7 136.2L528.7 136.9L529.8 137.7L530.8 138.4L531.9 139.2L532.9 140L534 140.8L535 141.6L536 142.4L537.1 143.2L538.1 144L539.2 144.8L540.2 145.6L541.3 146.5L542.4 147.3L543.4 148.2L544.5 149L545.5 149.9L546.5 150.7L547.6 151.6L548.6 152.4L549.7 153.3L550.8 154.1L551.8 155L552.9 155.8L553.9 156.7L555 157.5L556 158.4L557 159.2L558.1 160L559.2 160.9L560.2 161.7L561.2 162.5L562.3 163.4L563.4 164.2L564.4 165L565.5 165.8L566.5 166.6L567.5 167.4L568.6 168.1L569.6 168.9L570.7 169.7L571.8 170.4L572.8 171.1L573.9 171.9L574.9 172.6L576 173.3L577 174L578 174.6L579.1 175.3L580.1 175.9L581.2 176.6L582.2 177.2L583.3 177.8L584.4 178.4L585.4 178.9L586.5 179.5L587.5 180L588.5 180.5L589.6 181L590.6 181.5L591.7 181.9L592.8 182.4L593.8 182.8L594.9 183.2L595.9 183.5L597 183.9L598 184.2L599.1 184.5L600.1 184.7L601.1 185L602.2 185.2L603.2 185.4L604.3 185.6L605.4 185.7L606.4 185.8L607.5 185.9L608.5 186L609.5 186L610.6 186L611.6 186L612.7 185.9L613.8 185.8L614.8 185.7L615.8 185.5L616.9 185.3L618 185.1L619 184.8L620 184.6L621.1 184.2L622.1 183.9L623.2 183.5L624.2 183L625.3 182.6L626.4 182.1L627.4 181.5L628.5 180.9L629.5 180.3L630.5 179.6L631.6 178.9L632.6 178.2L633.7 177.4L634.8 176.6L635.8 175.7L636.9 174.8L637.9 173.8L639 172.8L640 171.8L641 170.7L642.1 169.6L643.1 168.4L644.2 167.2L645.2 165.9L646.3 164.6L647.4 163.2L648.4 161.8L649.5 160.3L650.5 158.8L651.6 157.2L652.6 155.6L653.6 153.9L654.7 152.2L655.8 150.5L656.8 148.6L657.9 146.8L658.9 144.8L660 142.8L661 140.8L662 138.7L663.1 136.6L664.1 134.3L665.2 132.1L666.2 129.8L667.3 127.4L668.4 124.9L669.4 122.5L670.5 119.9L671.5 117.3L672.5 114.6L673.6 111.9L674.6 109.1L675.7 106.2L676.8 103.3L677.8 100.3L678.9 97.3L679.9 94.1L681 91L682 87.7"/>
<circle class="point-key" data-id="origin" cx="430" cy="218.5" r="4.6"/>
<text class="label label-sm label-work" x="440" y="258.5" text-anchor="start">s(0) = 0 fixes D = 0</text>
<text class="label label-sm" x="550" y="340" text-anchor="middle">dashed: D = −2 and D = 2; all share v = 3t² − 12t + 9</text>
</g>
</svg>
<figcaption><strong>Every integration brings a constant; the starting conditions fix it.</strong> a = 6t − 12 gives v = 3t² − 12t + C. “Initial velocity 9” gives C = 9. Integrating again, s = t³ − 6t² + 9t + D, and “starts at O” gives D = 0. Different conditions give a different curve with the same shape.</figcaption>
</figure>

### Step 4 — Maximum/minimum velocity

The acceleration is the rate of change of velocity. So the velocity is at a maximum or minimum when $a=0$.
1. Solve $a=0$ to find $t$.
2. Check it is a maximum or minimum: look at the sign of $\dfrac{da}{dt}$, or compare with the velocity at the ends of the time interval (Example 3).

<figure class="graph graph--wide" id="fig-m6-max-v">
<svg viewBox="0 0 740 380" width="100%" role="img" aria-label="Left: the velocity v equals 12t minus 3t squared for 0 to 4 s, rising to a maximum of 12 at t equals 2 and returning to 0 at t equals 4. Right: its acceleration 12 minus 6t, a falling line that crosses zero at t equals 2, where the velocity is greatest.">
<g class="panel" data-frame="-0.5 4.5 -2 14 40 56 300 260">
<text class="panel-title" x="190" y="44" text-anchor="middle">velocity</text>
<path class="axis" d="M40 283.5H340"/>
<path class="axis" d="M70 316V56"/>
<path class="axis-head" d="M347 283.5L337 279L337 288Z"/>
<path class="axis-head" d="M70 49L65.5 59L74.5 59Z"/>
<text class="label label-sm" x="344" y="303.5" text-anchor="end">t</text>
<text class="label label-sm" x="80" y="60">y</text>
<path class="tick" d="M190 280V287"/>
<text class="tick-num" x="190" y="301.5" text-anchor="middle">2</text>
<path class="tick" d="M310 280V287"/>
<text class="tick-num" x="310" y="301.5" text-anchor="middle">4</text>
<path class="tick" d="M66.5 88.5H73.5"/>
<text class="tick-num" x="59" y="92.5" text-anchor="end">12</text>
<text class="tick-num" x="62" y="300.5" text-anchor="end">0</text>
<path class="guide" d="M190 283.5L190 88.5"/>
<path class="guide" d="M70 88.5L190 88.5"/>
<path class="curve" data-fn="poly:-3,12,0" d="M70 283.5Q190 -106.5 310 283.5"/>
<circle class="point-key" data-id="vmax" cx="190" cy="88.5" r="4.6"/>
<circle class="point" data-id="vend" cx="310" cy="283.5" r="4.6"/>
<text class="label label-sm label-work" x="200" y="80.5" text-anchor="start">maximum v = 12</text>
<text class="label label-sm label-work" x="190" y="340" text-anchor="middle">v = 12t − 3t²</text>
</g>
<g class="panel" data-frame="-0.5 4.5 -14 14 400 56 300 260">
<text class="panel-title" x="550" y="44" text-anchor="middle">acceleration</text>
<path class="axis" d="M400 186H700"/>
<path class="axis" d="M430 316V56"/>
<path class="axis-head" d="M707 186L697 181.5L697 190.5Z"/>
<path class="axis-head" d="M430 49L425.5 59L434.5 59Z"/>
<text class="label label-sm" x="704" y="206" text-anchor="end">t</text>
<text class="label label-sm" x="440" y="60">y</text>
<path class="tick" d="M550 182.5V189.5"/>
<text class="tick-num" x="550" y="204" text-anchor="middle">2</text>
<path class="tick" d="M670 182.5V189.5"/>
<text class="tick-num" x="670" y="204" text-anchor="middle">4</text>
<path class="tick" d="M426.5 297.4H433.5"/>
<text class="tick-num" x="419" y="301.4" text-anchor="end">−12</text>
<path class="tick" d="M426.5 74.6H433.5"/>
<text class="tick-num" x="419" y="78.6" text-anchor="end">12</text>
<text class="tick-num" x="422" y="203" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:-6,12" d="M430 74.6L431.1 75.6L432.2 76.6L433.3 77.6L434.4 78.7L435.5 79.7L436.6 80.7L437.7 81.7L438.8 82.7L439.9 83.8L441 84.8L442.1 85.8L443.2 86.8L444.3 87.8L445.4 88.9L446.5 89.9L447.6 90.9L448.7 91.9L449.8 93L450.9 94L452 95L453.1 96L454.2 97L455.3 98.1L456.4 99.1L457.5 100.1L458.6 101.1L459.7 102.2L460.8 103.2L461.9 104.2L463 105.2L464.1 106.2L465.2 107.3L466.3 108.3L467.4 109.3L468.5 110.3L469.6 111.3L470.7 112.4L471.8 113.4L472.9 114.4L474 115.4L475.1 116.4L476.2 117.5L477.3 118.5L478.4 119.5L479.5 120.5L480.6 121.6L481.7 122.6L482.8 123.6L483.9 124.6L485 125.6L486.1 126.7L487.2 127.7L488.3 128.7L489.4 129.7L490.5 130.8L491.6 131.8L492.7 132.8L493.8 133.8L494.9 134.8L496 135.9L497.1 136.9L498.2 137.9L499.3 138.9L500.4 139.9L501.5 141L502.6 142L503.7 143L504.8 144L505.9 145.1L507 146.1L508.1 147.1L509.2 148.1L510.3 149.1L511.4 150.2L512.5 151.2L513.6 152.2L514.7 153.2L515.8 154.2L516.9 155.3L518 156.3L519.1 157.3L520.2 158.3L521.3 159.4L522.4 160.4L523.5 161.4L524.6 162.4L525.7 163.4L526.8 164.5L527.9 165.5L529 166.5L530.1 167.5L531.2 168.5L532.3 169.6L533.4 170.6L534.5 171.6L535.6 172.6L536.7 173.7L537.8 174.7L538.9 175.7L540 176.7L541.1 177.7L542.2 178.8L543.3 179.8L544.4 180.8L545.5 181.8L546.6 182.8L547.7 183.9L548.8 184.9L549.9 185.9L551 186.9L552.1 188L553.2 189L554.3 190L555.4 191L556.5 192L557.6 193.1L558.7 194.1L559.8 195.1L560.9 196.1L562 197.1L563.1 198.2L564.2 199.2L565.3 200.2L566.4 201.2L567.5 202.2L568.6 203.3L569.7 204.3L570.8 205.3L571.9 206.3L573 207.4L574.1 208.4L575.2 209.4L576.3 210.4L577.4 211.4L578.5 212.5L579.6 213.5L580.7 214.5L581.8 215.5L582.9 216.5L584 217.6L585.1 218.6L586.2 219.6L587.3 220.6L588.4 221.7L589.5 222.7L590.6 223.7L591.7 224.7L592.8 225.7L593.9 226.8L595 227.8L596.1 228.8L597.2 229.8L598.3 230.9L599.4 231.9L600.5 232.9L601.6 233.9L602.7 234.9L603.8 236L604.9 237L606 238L607.1 239L608.2 240L609.3 241.1L610.4 242.1L611.5 243.1L612.6 244.1L613.7 245.2L614.8 246.2L615.9 247.2L617 248.2L618.1 249.2L619.2 250.3L620.3 251.3L621.4 252.3L622.5 253.3L623.6 254.3L624.7 255.4L625.8 256.4L626.9 257.4L628 258.4L629.1 259.5L630.2 260.5L631.3 261.5L632.4 262.5L633.5 263.5L634.6 264.6L635.7 265.6L636.8 266.6L637.9 267.6L639 268.6L640.1 269.7L641.2 270.7L642.3 271.7L643.4 272.7L644.5 273.8L645.6 274.8L646.7 275.8L647.8 276.8L648.9 277.8L650 278.9L651.1 279.9L652.2 280.9L653.3 281.9L654.4 282.9L655.5 284L656.6 285L657.7 286L658.8 287L659.9 288L661 289.1L662.1 290.1L663.2 291.1L664.3 292.1L665.4 293.2L666.5 294.2L667.6 295.2L668.7 296.2L669.8 297.2L670.9 298.3L672 299.3L673.1 300.3L674.2 301.3L675.3 302.4L676.4 303.4L677.5 304.4L678.6 305.4L679.7 306.4L680.8 307.5L681.9 308.5L683 309.5L684.1 310.5L685.2 311.5L686.3 312.6L687.4 313.6L688.5 314.6L689.6 315.6L690 316"/>
<circle class="point" data-id="a0" cx="430" cy="74.6" r="4.6"/>
<circle class="point-key" data-id="azero" cx="550" cy="186" r="4.6"/>
<circle class="point" data-id="a4" cx="670" cy="297.4" r="4.6"/>
<text class="label label-sm" x="558" y="176" text-anchor="start">a = 0 at t = 2</text>
<text class="label label-sm label-work" x="550" y="340" text-anchor="middle">a = 12 − 6t: positive then negative</text>
</g>
</svg>
<figcaption><strong>Maximum velocity where a = 0.</strong> a = dv/dt = 12 − 6t = 0 gives t = 2; a changes from positive to negative there, so it is a maximum: v = 24 − 12 = 12 m/s. Check the end values too (v = 0 at both t = 0 and t = 4).</figcaption>
</figure>

### Step 5 — Displacement and distance via definite integrals

The displacement from $t_1$ to $t_2$ is $\displaystyle\int_{t_1}^{t_2}v\,dt$. This is the "area under the velocity–time graph" from Chapter 1.

If the particle turns round ($v$ changes sign) during that time, the integral gives the displacement, not the distance. For the **total distance**:
1. Find every time when $v=0$ inside the interval.
2. Integrate over each piece separately.
3. Add the sizes of the pieces (Examples 5 and 8).

<figure class="graph" id="fig-m6-rest-turn">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="The velocity graph v equals 3t squared minus 12t plus 9 for 0 to 4 seconds, crossing zero at t equals 1 and t equals 3. The three enclosed areas are plus 4 (0 to 1), minus 4 (1 to 3) and plus 4 (3 to 4).">
<g class="panel" data-frame="-0.5 4.5 -5 10 60 40 440 300">
<polygon class="shade" points="104.0,60.0 105.8,64.8 107.5,69.5 109.3,74.2 111.0,78.8 112.8,83.4 114.6,87.9 116.3,92.4 118.1,96.9 119.8,101.3 121.6,105.6 123.4,109.9 125.1,114.1 126.9,118.3 128.6,122.5 130.4,126.6 132.2,130.7 133.9,134.7 135.7,138.6 137.4,142.5 139.2,146.4 141.0,150.2 142.7,154.0 144.5,157.7 146.2,161.4 148.0,165.0 149.8,168.6 151.5,172.1 153.3,175.6 155.0,179.0 156.8,182.4 158.6,185.7 160.3,189.0 162.1,192.3 163.8,195.5 165.6,198.6 167.4,201.7 169.1,204.7 170.9,207.7 172.6,210.7 174.4,213.6 176.2,216.5 177.9,219.3 179.7,222.0 181.4,224.7 183.2,227.4 185.0,230.0 186.7,232.6 188.5,235.1 190.2,237.6 192.0,240.0"/>
<polygon class="shade-2" points="192.0,240.0 195.5,244.7 199.0,249.2 202.6,253.5 206.1,257.7 209.6,261.6 213.1,265.3 216.6,268.9 220.2,272.3 223.7,275.4 227.2,278.4 230.7,281.2 234.2,283.8 237.8,286.2 241.3,288.4 244.8,290.4 248.3,292.2 251.8,293.9 255.4,295.3 258.9,296.5 262.4,297.6 265.9,298.5 269.4,299.1 273.0,299.6 276.5,299.9 280.0,300.0 283.5,299.9 287.0,299.6 290.6,299.1 294.1,298.5 297.6,297.6 301.1,296.5 304.6,295.3 308.2,293.9 311.7,292.2 315.2,290.4 318.7,288.4 322.2,286.2 325.8,283.8 329.3,281.2 332.8,278.4 336.3,275.4 339.8,272.3 343.4,268.9 346.9,265.3 350.4,261.6 353.9,257.7 357.4,253.5 361.0,249.2 364.5,244.7 368.0,240.0"/>
<polygon class="shade" points="368.0,240.0 369.8,237.6 371.5,235.1 373.3,232.6 375.0,230.0 376.8,227.4 378.6,224.7 380.3,222.0 382.1,219.3 383.8,216.5 385.6,213.6 387.4,210.7 389.1,207.7 390.9,204.7 392.6,201.7 394.4,198.6 396.2,195.5 397.9,192.3 399.7,189.0 401.4,185.7 403.2,182.4 405.0,179.0 406.7,175.6 408.5,172.1 410.2,168.6 412.0,165.0 413.8,161.4 415.5,157.7 417.3,154.0 419.0,150.2 420.8,146.4 422.6,142.5 424.3,138.6 426.1,134.7 427.8,130.7 429.6,126.6 431.4,122.5 433.1,118.3 434.9,114.1 436.6,109.9 438.4,105.6 440.2,101.3 441.9,96.9 443.7,92.4 445.4,87.9 447.2,83.4 449.0,78.8 450.7,74.2 452.5,69.5 454.2,64.8 456.0,60.0"/>
<path class="axis" d="M60 240H500"/>
<path class="axis" d="M104 340V40"/>
<path class="axis-head" d="M507 240L497 235.5L497 244.5Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="260" text-anchor="end">t (s)</text>
<text class="label label-sm" x="114" y="44">v (m/s)</text>
<path class="tick" d="M192 236.5V243.5"/>
<text class="tick-num" x="192" y="258" text-anchor="middle">1</text>
<path class="tick" d="M280 236.5V243.5"/>
<text class="tick-num" x="280" y="258" text-anchor="middle">2</text>
<path class="tick" d="M368 236.5V243.5"/>
<text class="tick-num" x="368" y="258" text-anchor="middle">3</text>
<path class="tick" d="M456 236.5V243.5"/>
<text class="tick-num" x="456" y="258" text-anchor="middle">4</text>
<path class="tick" d="M100.5 300H107.5"/>
<text class="tick-num" x="93" y="304" text-anchor="end">−3</text>
<path class="tick" d="M100.5 60H107.5"/>
<text class="tick-num" x="93" y="64" text-anchor="end">9</text>
<text class="tick-num" x="96" y="257" text-anchor="end">0</text>
<path class="curve" data-fn="poly:3,-12,9" d="M104 60Q283.6 549.8 463.2 40"/>
<circle class="point-key" data-id="rest1" cx="192" cy="240" r="4.6"/>
<circle class="point-key" data-id="rest3" cx="368" cy="240" r="4.6"/>
<circle class="point" data-id="v0" cx="104" cy="60" r="4.6"/>
<circle class="point" data-id="v4" cx="456" cy="60" r="4.6"/>
<circle class="point" data-id="vmin" cx="280" cy="300" r="4.6"/>
<text class="label label-sm label-work" x="130.4" y="200" text-anchor="middle">+4</text>
<text class="label label-sm label-work" x="280" y="276" text-anchor="middle">−4</text>
<text class="label label-sm label-work" x="429.6" y="200" text-anchor="middle">+4</text>
</g>
</svg>
<figcaption><strong>Find every rest point, integrate each piece, then add the sizes.</strong> v = 3(t − 1)(t − 3) is zero at t = 1 and 3. ∫₀¹ v dt = 4, ∫₁³ v dt = −4, ∫₃⁴ v dt = 4. Displacement = 4 − 4 + 4 = 4 m; total distance = 4 + 4 + 4 = 12 m. A single integral from 0 to 4 would give only the displacement.</figcaption>
</figure>

<figure class="graph" id="fig-m6-area">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="The velocity graph v equals 12t minus 3t squared from t equals 0 to 4, with the area under it shaded and equal to 32 m. A dashed horizontal line at 8 m/s marks the mean velocity over the four seconds.">
<g class="panel" data-frame="-0.5 4.5 -2 14 60 40 440 300">
<polygon class="shade" points="104.0,302.5 109.9,287.8 115.7,273.5 121.6,259.8 127.5,246.5 133.3,233.8 139.2,221.5 145.1,209.8 150.9,198.5 156.8,187.8 162.7,177.5 168.5,167.8 174.4,158.5 180.3,149.8 186.1,141.5 192.0,133.8 197.9,126.5 203.7,119.8 209.6,113.5 215.5,107.8 221.3,102.5 227.2,97.8 233.1,93.5 238.9,89.7 244.8,86.5 250.7,83.8 256.5,81.5 262.4,79.7 268.3,78.5 274.1,77.8 280.0,77.5 285.9,77.7 291.7,78.5 297.6,79.8 303.5,81.5 309.3,83.8 315.2,86.5 321.1,89.8 326.9,93.5 332.8,97.7 338.7,102.5 344.5,107.8 350.4,113.5 356.3,119.8 362.1,126.5 368.0,133.8 373.9,141.5 379.7,149.7 385.6,158.5 391.5,167.8 397.3,177.5 403.2,187.7 409.1,198.5 414.9,209.8 420.8,221.5 426.7,233.7 432.5,246.5 438.4,259.8 444.3,273.5 450.1,287.8 456.0,302.5"/>
<path class="axis" d="M60 302.5H500"/>
<path class="axis" d="M104 340V40"/>
<path class="axis-head" d="M507 302.5L497 298L497 307Z"/>
<path class="axis-head" d="M104 33L99.5 43L108.5 43Z"/>
<text class="label label-sm" x="504" y="322.5" text-anchor="end">t (s)</text>
<text class="label label-sm" x="114" y="44">v (m/s)</text>
<path class="tick" d="M280 299V306"/>
<text class="tick-num" x="280" y="320.5" text-anchor="middle">2</text>
<path class="tick" d="M456 299V306"/>
<text class="tick-num" x="456" y="320.5" text-anchor="middle">4</text>
<path class="tick" d="M100.5 152.5H107.5"/>
<text class="tick-num" x="93" y="156.5" text-anchor="end">8</text>
<path class="tick" d="M100.5 77.5H107.5"/>
<text class="tick-num" x="93" y="81.5" text-anchor="end">12</text>
<text class="tick-num" x="96" y="319.5" text-anchor="end">0</text>
<path class="guide" d="M104 152.5L456 152.5"/>
<path class="curve" data-fn="poly:-3,12,0" d="M104 302.5Q280 -147.5 456 302.5"/>
<path class="curve-3" data-fn="line:0,8" d="M104 152.5L105.5 152.5L106.9 152.5L108.4 152.5L109.9 152.5L111.3 152.5L112.8 152.5L114.3 152.5L115.7 152.5L117.2 152.5L118.7 152.5L120.1 152.5L121.6 152.5L123.1 152.5L124.5 152.5L126 152.5L127.5 152.5L128.9 152.5L130.4 152.5L131.9 152.5L133.3 152.5L134.8 152.5L136.3 152.5L137.7 152.5L139.2 152.5L140.7 152.5L142.1 152.5L143.6 152.5L145.1 152.5L146.5 152.5L148 152.5L149.5 152.5L150.9 152.5L152.4 152.5L153.9 152.5L155.3 152.5L156.8 152.5L158.3 152.5L159.7 152.5L161.2 152.5L162.7 152.5L164.1 152.5L165.6 152.5L167.1 152.5L168.5 152.5L170 152.5L171.5 152.5L172.9 152.5L174.4 152.5L175.9 152.5L177.3 152.5L178.8 152.5L180.3 152.5L181.7 152.5L183.2 152.5L184.7 152.5L186.1 152.5L187.6 152.5L189.1 152.5L190.5 152.5L192 152.5L193.5 152.5L194.9 152.5L196.4 152.5L197.9 152.5L199.3 152.5L200.8 152.5L202.3 152.5L203.7 152.5L205.2 152.5L206.7 152.5L208.1 152.5L209.6 152.5L211.1 152.5L212.5 152.5L214 152.5L215.5 152.5L216.9 152.5L218.4 152.5L219.9 152.5L221.3 152.5L222.8 152.5L224.3 152.5L225.7 152.5L227.2 152.5L228.7 152.5L230.1 152.5L231.6 152.5L233.1 152.5L234.5 152.5L236 152.5L237.5 152.5L238.9 152.5L240.4 152.5L241.9 152.5L243.3 152.5L244.8 152.5L246.3 152.5L247.7 152.5L249.2 152.5L250.7 152.5L252.1 152.5L253.6 152.5L255.1 152.5L256.5 152.5L258 152.5L259.5 152.5L260.9 152.5L262.4 152.5L263.9 152.5L265.3 152.5L266.8 152.5L268.3 152.5L269.7 152.5L271.2 152.5L272.7 152.5L274.1 152.5L275.6 152.5L277.1 152.5L278.5 152.5L280 152.5L281.5 152.5L282.9 152.5L284.4 152.5L285.9 152.5L287.3 152.5L288.8 152.5L290.3 152.5L291.7 152.5L293.2 152.5L294.7 152.5L296.1 152.5L297.6 152.5L299.1 152.5L300.5 152.5L302 152.5L303.5 152.5L304.9 152.5L306.4 152.5L307.9 152.5L309.3 152.5L310.8 152.5L312.3 152.5L313.7 152.5L315.2 152.5L316.7 152.5L318.1 152.5L319.6 152.5L321.1 152.5L322.5 152.5L324 152.5L325.5 152.5L326.9 152.5L328.4 152.5L329.9 152.5L331.3 152.5L332.8 152.5L334.3 152.5L335.7 152.5L337.2 152.5L338.7 152.5L340.1 152.5L341.6 152.5L343.1 152.5L344.5 152.5L346 152.5L347.5 152.5L348.9 152.5L350.4 152.5L351.9 152.5L353.3 152.5L354.8 152.5L356.3 152.5L357.7 152.5L359.2 152.5L360.7 152.5L362.1 152.5L363.6 152.5L365.1 152.5L366.5 152.5L368 152.5L369.5 152.5L370.9 152.5L372.4 152.5L373.9 152.5L375.3 152.5L376.8 152.5L378.3 152.5L379.7 152.5L381.2 152.5L382.7 152.5L384.1 152.5L385.6 152.5L387.1 152.5L388.5 152.5L390 152.5L391.5 152.5L392.9 152.5L394.4 152.5L395.9 152.5L397.3 152.5L398.8 152.5L400.3 152.5L401.7 152.5L403.2 152.5L404.7 152.5L406.1 152.5L407.6 152.5L409.1 152.5L410.5 152.5L412 152.5L413.5 152.5L414.9 152.5L416.4 152.5L417.9 152.5L419.3 152.5L420.8 152.5L422.3 152.5L423.7 152.5L425.2 152.5L426.7 152.5L428.1 152.5L429.6 152.5L431.1 152.5L432.5 152.5L434 152.5L435.5 152.5L436.9 152.5L438.4 152.5L439.9 152.5L441.3 152.5L442.8 152.5L444.3 152.5L445.7 152.5L447.2 152.5L448.7 152.5L450.1 152.5L451.6 152.5L453.1 152.5L454.5 152.5L456 152.5"/>
<circle class="point-key" data-id="vmax" cx="280" cy="77.5" r="4.6"/>
<circle class="point" data-id="vend" cx="456" cy="302.5" r="4.6"/>
<text class="label label-sm label-work" x="280" y="208.8" text-anchor="middle">area = ∫₀⁴ (12t − 3t²) dt = 32</text>
<text class="label label-sm" x="482.4" y="144.5" text-anchor="end">mean v = 32/4 = 8</text>
</g>
</svg>
<figcaption><strong>Displacement = area = ∫ v dt.</strong> s = ∫(12t − 3t²) dt = 6t² − t³, so s(4) − s(0) = 96 − 64 = 32 m. Dividing by the time gives the average velocity 32/4 = 8 m/s, less than the maximum 12.</figcaption>
</figure>

**Reading $v$, $s$ and $a$ off one another.**

| Graph | Gradient gives | Area gives |
|---|---|---|
| $s$–$t$ | $v$ | — |
| $v$–$t$ | $a$ | change in $s$ |
| $a$–$t$ | — | change in $v$ |

**Example:** $s=t^3-6t^2+9t$.

- $v=3t^2-12t+9=3(t-1)(t-3)$. It is zero at $t=1$ and $t=3$: the particle is instantaneously at rest and turns round.
- $a=6t-12$. It is zero at $t=2$, where $v$ has its minimum, $-3$.

**Integration constants from conditions.** Each integration adds one constant and each starting fact fixes one. $a=6t-12$ and "$v=9$ when $t=0$" give $v=3t^2-12t+9$; then "$s=0$ when $t=0$" gives $s=t^3-6t^2+9t$. If the condition is given at a later time, such as "$s=4$ when $t=1$", substitute that time and solve for the constant instead.

**Total distance for non-uniform motion.** Distance is the integral of the **speed** $|v|$. Find every $t$ with $v=0$ inside the interval, integrate over each piece with its own sign, and add the sizes. For $s=t^3-6t^2+9t$ on $0\leq t\leq4$: pieces $+4$, $-4$, $+4$ give displacement $4$ m but distance $12$ m.

**Fractional-power motion and condition times.**

Start from $v=6t^{1/2}$:

- Integrate (with $s=0$ at $t=0$): $s=4t^{3/2}$.
- Differentiate: $a=3t^{-1/2}$.

Condition times come from solving a power equation:

- $v=12$: $t^{1/2}=2$, so $t=4$ and $s=32$.
- $a=1$: $t^{-1/2}=\tfrac13$, so $t=9$.

**Watch out:** $a$ is not defined at $t=0$, and $a\to\infty$ as $t\to0^+$. State the domain $t>0$ if asked about $a$.

**Two particles on one clock.**

Particles $A$ ($s=t^2$) and $B$ ($s=12t-t^2$).

| Condition | Equation | Answer |
|---|---|---|
| meet (equal positions) | $t^2=12t-t^2$ | $t=0$ or $6$ (meet again at $s=36$) |
| same velocity | $2t=12-2t$ | $t=3$, each $v=6$ |

At $t=3$, $B$ is $27-9=18$ m ahead: the greatest gap.

Read the question carefully: "meet", "same velocity" and "same acceleration" are three different conditions.

<figure class="graph graph--wide" id="fig-m6-fractional">
<svg viewBox="0 0 740 380" width="100%" role="img" aria-label="Left: the velocity v equals 6 times the square root of t, rising steeply at first and then more slowly through (1, 6), (4, 12) and (9, 18). Right: the displacement s equals 4 times t to the power 3 over 2, through (1, 4), (4, 32) and (9, 108).">
<g class="panel" data-frame="-0.5 10 -2 22 40 56 300 260">
<text class="panel-title" x="190" y="44" text-anchor="middle">velocity</text>
<path class="axis" d="M40 294.3H340"/>
<path class="axis" d="M54.3 316V56"/>
<path class="axis-head" d="M347 294.3L337 289.8L337 298.8Z"/>
<path class="axis-head" d="M54.3 49L49.8 59L58.8 59Z"/>
<text class="label label-sm" x="344" y="314.3" text-anchor="end">t</text>
<text class="label label-sm" x="64.3" y="60">y</text>
<path class="tick" d="M82.9 290.8V297.8"/>
<text class="tick-num" x="82.9" y="312.3" text-anchor="middle">1</text>
<path class="tick" d="M168.6 290.8V297.8"/>
<text class="tick-num" x="168.6" y="312.3" text-anchor="middle">4</text>
<path class="tick" d="M311.4 290.8V297.8"/>
<text class="tick-num" x="311.4" y="312.3" text-anchor="middle">9</text>
<path class="tick" d="M50.8 229.3H57.8"/>
<text class="tick-num" x="43.3" y="233.3" text-anchor="end">6</text>
<path class="tick" d="M50.8 164.3H57.8"/>
<text class="tick-num" x="43.3" y="168.3" text-anchor="end">12</text>
<path class="tick" d="M50.8 99.3H57.8"/>
<text class="tick-num" x="43.3" y="103.3" text-anchor="end">18</text>
<text class="tick-num" x="46.3" y="311.3" text-anchor="end">0</text>
<path class="curve" data-fn="pow:6,0.5" d="M60 265.3L60.4 264.3L60.8 263.4L61.1 262.5L61.5 261.6L61.9 260.8L62.3 259.9L62.7 259.1L63 258.3L63.4 257.6L63.8 256.8L64.2 256.1L64.6 255.3L65 254.6L65.3 253.9L65.7 253.2L66.1 252.5L66.5 251.9L66.9 251.2L67.2 250.6L67.6 249.9L68 249.3L68.4 248.7L68.8 248.1L69.1 247.5L69.5 246.9L69.9 246.3L70.3 245.7L70.7 245.1L71 244.5L71.4 244L71.8 243.4L72.2 242.9L72.6 242.3L73 241.8L73.3 241.3L73.7 240.7L74.1 240.2L74.5 239.7L74.9 239.2L75.2 238.7L75.6 238.2L76 237.7L76.4 237.2L76.8 236.7L77.1 236.2L77.5 235.7L77.9 235.2L78.3 234.8L78.7 234.3L79 233.8L79.4 233.4L79.8 232.9L80.2 232.4L80.6 232L81 231.5L81.3 231.1L81.7 230.6L82.1 230.2L82.5 229.8L82.9 229.3L83.2 228.9L83.6 228.5L84 228L84.4 227.6L84.8 227.2L85.1 226.8L85.5 226.4L85.9 226L86.3 225.5L86.7 225.1L87 224.7L87.4 224.3L87.8 223.9L88.2 223.5L88.6 223.1L89 222.7L89.3 222.3L89.7 222L90.1 221.6L90.5 221.2L90.9 220.8L91.2 220.4L91.6 220L92 219.7L92.4 219.3L92.8 218.9L93.1 218.5L93.5 218.2L93.9 217.8L94.3 217.4L94.7 217.1L95 216.7L95.4 216.3L95.8 216L96.2 215.6L96.6 215.3L97 214.9L97.3 214.5L97.7 214.2L98.1 213.8L98.5 213.5L98.9 213.1L99.2 212.8L99.6 212.5L100 212.1L100.4 211.8L100.8 211.4L101.1 211.1L101.5 210.8L101.9 210.4L102.3 210.1L102.7 209.8L103 209.4L103.4 209.1L103.8 208.8L104.2 208.4L104.6 208.1L105 207.8L105.3 207.5L105.7 207.1L106.1 206.8L106.5 206.5L106.9 206.2L107.2 205.8L107.6 205.5L108 205.2L108.4 204.9L108.8 204.6L109.1 204.3L109.5 204L109.9 203.6L110.3 203.3L110.7 203L111 202.7L111.4 202.4L111.8 202.1L112.2 201.8L112.6 201.5L113 201.2L113.3 200.9L113.7 200.6L114.1 200.3L114.5 200L114.9 199.7L115.2 199.4L115.6 199.1L116 198.8L116.4 198.5L116.8 198.2L117.1 197.9L117.5 197.6L117.9 197.3L118.3 197.1L118.7 196.8L119 196.5L119.4 196.2L119.8 195.9L120.2 195.6L120.6 195.3L121 195L121.3 194.8L121.7 194.5L122.1 194.2L122.5 193.9L122.9 193.6L123.2 193.4L123.6 193.1L124 192.8L124.4 192.5L124.8 192.2L125.1 192L125.5 191.7L125.9 191.4L126.3 191.1L126.7 190.9L127 190.6L127.4 190.3L127.8 190.1L128.2 189.8L128.6 189.5L129 189.3L129.3 189L129.7 188.7L130.1 188.5L130.5 188.2L130.9 187.9L131.2 187.7L131.6 187.4L132 187.1L132.4 186.9L132.8 186.6L133.1 186.3L133.5 186.1L133.9 185.8L134.3 185.6L134.7 185.3L135 185.1L135.4 184.8L135.8 184.5L136.2 184.3L136.6 184L137 183.8L137.3 183.5L137.7 183.3L138.1 183L138.5 182.8L138.9 182.5L139.2 182.3L139.6 182L140 181.8L140.4 181.5L140.8 181.3L141.1 181L141.5 180.8L141.9 180.5L142.3 180.3L142.7 180L143 179.8L143.4 179.5L143.8 179.3L144.2 179L144.6 178.8L145 178.5L145.3 178.3L145.7 178.1L146.1 177.8L146.5 177.6L146.9 177.3L147.2 177.1L147.6 176.9L148 176.6L148.4 176.4L148.8 176.1L149.1 175.9L149.5 175.7L149.9 175.4L150.3 175.2L150.7 175L151 174.7L151.4 174.5L151.8 174.2L152.2 174L152.6 173.8L153 173.5L153.3 173.3L153.7 173.1L154.1 172.8L154.5 172.6L154.9 172.4L155.2 172.2L155.6 171.9L156 171.7L156.4 171.5L156.8 171.2L157.1 171L157.5 170.8L157.9 170.5L158.3 170.3L158.7 170.1L159 169.9L159.4 169.6L159.8 169.4L160.2 169.2L160.6 169L161 168.7L161.3 168.5L161.7 168.3L162.1 168.1L162.5 167.8L162.9 167.6L163.2 167.4L163.6 167.2L164 167L164.4 166.7L164.8 166.5L165.1 166.3L165.5 166.1L165.9 165.9L166.3 165.6L166.7 165.4L167 165.2L167.4 165L167.8 164.8L168.2 164.6L168.6 164.3L169 164.1L169.3 163.9L169.7 163.7L170.1 163.5L170.5 163.3L170.9 163L171.2 162.8L171.6 162.6L172 162.4L172.4 162.2L172.8 162L173.1 161.8L173.5 161.5L173.9 161.3L174.3 161.1L174.7 160.9L175 160.7L175.4 160.5L175.8 160.3L176.2 160.1L176.6 159.9L177 159.7L177.3 159.4L177.7 159.2L178.1 159L178.5 158.8L178.9 158.6L179.2 158.4L179.6 158.2L180 158L180.4 157.8L180.8 157.6L181.1 157.4L181.5 157.2L181.9 157L182.3 156.8L182.7 156.5L183 156.3L183.4 156.1L183.8 155.9L184.2 155.7L184.6 155.5L185 155.3L185.3 155.1L185.7 154.9L186.1 154.7L186.5 154.5L186.9 154.3L187.2 154.1L187.6 153.9L188 153.7L188.4 153.5L188.8 153.3L189.1 153.1L189.5 152.9L189.9 152.7L190.3 152.5L190.7 152.3L191 152.1L191.4 151.9L191.8 151.7L192.2 151.5L192.6 151.3L193 151.1L193.3 150.9L193.7 150.7L194.1 150.5L194.5 150.4L194.9 150.2L195.2 150L195.6 149.8L196 149.6L196.4 149.4L196.8 149.2L197.1 149L197.5 148.8L197.9 148.6L198.3 148.4L198.7 148.2L199 148L199.4 147.8L199.8 147.6L200.2 147.4L200.6 147.3L201 147.1L201.3 146.9L201.7 146.7L202.1 146.5L202.5 146.3L202.9 146.1L203.2 145.9L203.6 145.7L204 145.5L204.4 145.4L204.8 145.2L205.1 145L205.5 144.8L205.9 144.6L206.3 144.4L206.7 144.2L207 144L207.4 143.8L207.8 143.7L208.2 143.5L208.6 143.3L209 143.1L209.3 142.9L209.7 142.7L210.1 142.5L210.5 142.4L210.9 142.2L211.2 142L211.6 141.8L212 141.6L212.4 141.4L212.8 141.2L213.1 141.1L213.5 140.9L213.9 140.7L214.3 140.5L214.7 140.3L215 140.1L215.4 140L215.8 139.8L216.2 139.6L216.6 139.4L217 139.2L217.3 139.1L217.7 138.9L218.1 138.7L218.5 138.5L218.9 138.3L219.2 138.2L219.6 138L220 137.8L220.4 137.6L220.8 137.4L221.1 137.3L221.5 137.1L221.9 136.9L222.3 136.7L222.7 136.5L223 136.4L223.4 136.2L223.8 136L224.2 135.8L224.6 135.6L225 135.5L225.3 135.3L225.7 135.1L226.1 134.9L226.5 134.8L226.9 134.6L227.2 134.4L227.6 134.2L228 134.1L228.4 133.9L228.8 133.7L229.1 133.5L229.5 133.4L229.9 133.2L230.3 133L230.7 132.8L231 132.7L231.4 132.5L231.8 132.3L232.2 132.1L232.6 132L233 131.8L233.3 131.6L233.7 131.4L234.1 131.3L234.5 131.1L234.9 130.9L235.2 130.8L235.6 130.6L236 130.4L236.4 130.2L236.8 130.1L237.1 129.9L237.5 129.7L237.9 129.6L238.3 129.4L238.7 129.2L239 129L239.4 128.9L239.8 128.7L240.2 128.5L240.6 128.4L241 128.2L241.3 128L241.7 127.9L242.1 127.7L242.5 127.5L242.9 127.3L243.2 127.2L243.6 127L244 126.8L244.4 126.7L244.8 126.5L245.1 126.3L245.5 126.2L245.9 126L246.3 125.8L246.7 125.7L247 125.5L247.4 125.3L247.8 125.2L248.2 125L248.6 124.8L249 124.7L249.3 124.5L249.7 124.3L250.1 124.2L250.5 124L250.9 123.8L251.2 123.7L251.6 123.5L252 123.3L252.4 123.2L252.8 123L253.1 122.9L253.5 122.7L253.9 122.5L254.3 122.4L254.7 122.2L255 122L255.4 121.9L255.8 121.7L256.2 121.5L256.6 121.4L257 121.2L257.3 121.1L257.7 120.9L258.1 120.7L258.5 120.6L258.9 120.4L259.2 120.2L259.6 120.1L260 119.9L260.4 119.8L260.8 119.6L261.1 119.4L261.5 119.3L261.9 119.1L262.3 119L262.7 118.8L263 118.6L263.4 118.5L263.8 118.3L264.2 118.2L264.6 118L265 117.8L265.3 117.7L265.7 117.5L266.1 117.4L266.5 117.2L266.9 117L267.2 116.9L267.6 116.7L268 116.6L268.4 116.4L268.8 116.2L269.1 116.1L269.5 115.9L269.9 115.8L270.3 115.6L270.7 115.5L271 115.3L271.4 115.1L271.8 115L272.2 114.8L272.6 114.7L273 114.5L273.3 114.4L273.7 114.2L274.1 114L274.5 113.9L274.9 113.7L275.2 113.6L275.6 113.4L276 113.3L276.4 113.1L276.8 113L277.1 112.8L277.5 112.6L277.9 112.5L278.3 112.3L278.7 112.2L279 112L279.4 111.9L279.8 111.7L280.2 111.6L280.6 111.4L281 111.3L281.3 111.1L281.7 110.9L282.1 110.8L282.5 110.6L282.9 110.5L283.2 110.3L283.6 110.2L284 110L284.4 109.9L284.8 109.7L285.1 109.6L285.5 109.4L285.9 109.3L286.3 109.1L286.7 109L287 108.8L287.4 108.7L287.8 108.5L288.2 108.4L288.6 108.2L289 108.1L289.3 107.9L289.7 107.7L290.1 107.6L290.5 107.4L290.9 107.3L291.2 107.1L291.6 107L292 106.8L292.4 106.7L292.8 106.5L293.1 106.4L293.5 106.2L293.9 106.1L294.3 105.9L294.7 105.8L295 105.6L295.4 105.5L295.8 105.3L296.2 105.2L296.6 105.1L297 104.9L297.3 104.8L297.7 104.6L298.1 104.5L298.5 104.3L298.9 104.2L299.2 104L299.6 103.9L300 103.7L300.4 103.6L300.8 103.4L301.1 103.3L301.5 103.1L301.9 103L302.3 102.8L302.7 102.7L303 102.5L303.4 102.4L303.8 102.2L304.2 102.1L304.6 102L305 101.8L305.3 101.7L305.7 101.5L306.1 101.4L306.5 101.2L306.9 101.1L307.2 100.9L307.6 100.8L308 100.6L308.4 100.5L308.8 100.3L309.1 100.2L309.5 100.1L309.9 99.9L310.3 99.8L310.7 99.6L311 99.5L311.4 99.3L311.8 99.2L312.2 99L312.6 98.9L313 98.8L313.3 98.6L313.7 98.5L314.1 98.3L314.5 98.2L314.9 98L315.2 97.9L315.6 97.8L316 97.6L316.4 97.5L316.8 97.3L317.1 97.2L317.5 97L317.9 96.9L318.3 96.8L318.7 96.6L319 96.5L319.4 96.3L319.8 96.2L320.2 96L320.6 95.9L321 95.8L321.3 95.6L321.7 95.5L322.1 95.3L322.5 95.2L322.9 95L323.2 94.9L323.6 94.8L324 94.6L324.4 94.5L324.8 94.3L325.1 94.2L325.5 94.1L325.9 93.9L326.3 93.8L326.7 93.6L327 93.5L327.4 93.4L327.8 93.2L328.2 93.1L328.6 92.9L329 92.8L329.3 92.7L329.7 92.5L330.1 92.4L330.5 92.2L330.9 92.1L331.2 92L331.6 91.8L332 91.7L332.4 91.5L332.8 91.4L333.1 91.3L333.5 91.1L333.9 91L334.3 90.9"/>
<circle class="point" data-id="v1" cx="82.9" cy="229.3" r="4.6"/>
<circle class="point-key" data-id="v4" cx="168.6" cy="164.3" r="4.6"/>
<circle class="point" data-id="v9" cx="311.4" cy="99.3" r="4.6"/>
<text class="label label-sm label-work" x="178.6" y="184.3" text-anchor="start">v = 12 when t = 4</text>
<text class="label label-sm" x="303.4" y="91.3" text-anchor="end">(9, 18)</text>
<text class="label label-sm label-work" x="190" y="340" text-anchor="middle">v = 6t^(1/2)</text>
</g>
<g class="panel" data-frame="-0.5 10 -10 120 400 56 300 260">
<text class="panel-title" x="550" y="44" text-anchor="middle">displacement</text>
<path class="axis" d="M400 296H700"/>
<path class="axis" d="M414.3 316V56"/>
<path class="axis-head" d="M707 296L697 291.5L697 300.5Z"/>
<path class="axis-head" d="M414.3 49L409.8 59L418.8 59Z"/>
<text class="label label-sm" x="704" y="316" text-anchor="end">t</text>
<text class="label label-sm" x="424.3" y="60">y</text>
<path class="tick" d="M442.9 292.5V299.5"/>
<text class="tick-num" x="442.9" y="314" text-anchor="middle">1</text>
<path class="tick" d="M528.6 292.5V299.5"/>
<text class="tick-num" x="528.6" y="314" text-anchor="middle">4</text>
<path class="tick" d="M671.4 292.5V299.5"/>
<text class="tick-num" x="671.4" y="314" text-anchor="middle">9</text>
<path class="tick" d="M410.8 232H417.8"/>
<text class="tick-num" x="403.3" y="236" text-anchor="end">32</text>
<path class="tick" d="M410.8 80H417.8"/>
<text class="tick-num" x="403.3" y="84" text-anchor="end">108</text>
<text class="tick-num" x="406.3" y="313" text-anchor="end">0</text>
<path class="curve" data-fn="pow:4,1.5" d="M420 295.3L420.4 295.2L420.8 295.1L421.1 295.1L421.5 295L421.9 294.9L422.3 294.8L422.7 294.7L423 294.6L423.4 294.6L423.8 294.5L424.2 294.4L424.6 294.3L425 294.2L425.3 294.1L425.7 294L426.1 293.9L426.5 293.8L426.9 293.7L427.2 293.6L427.6 293.4L428 293.3L428.4 293.2L428.8 293.1L429.1 293L429.5 292.9L429.9 292.8L430.3 292.6L430.7 292.5L431 292.4L431.4 292.3L431.8 292.2L432.2 292L432.6 291.9L433 291.8L433.3 291.6L433.7 291.5L434.1 291.4L434.5 291.2L434.9 291.1L435.2 291L435.6 290.8L436 290.7L436.4 290.6L436.8 290.4L437.1 290.3L437.5 290.1L437.9 290L438.3 289.8L438.7 289.7L439 289.5L439.4 289.4L439.8 289.2L440.2 289.1L440.6 288.9L441 288.8L441.3 288.6L441.7 288.5L442.1 288.3L442.5 288.2L442.9 288L443.2 287.8L443.6 287.7L444 287.5L444.4 287.4L444.8 287.2L445.1 287L445.5 286.9L445.9 286.7L446.3 286.5L446.7 286.3L447 286.2L447.4 286L447.8 285.8L448.2 285.7L448.6 285.5L449 285.3L449.3 285.1L449.7 285L450.1 284.8L450.5 284.6L450.9 284.4L451.2 284.2L451.6 284.1L452 283.9L452.4 283.7L452.8 283.5L453.1 283.3L453.5 283.1L453.9 282.9L454.3 282.7L454.7 282.6L455 282.4L455.4 282.2L455.8 282L456.2 281.8L456.6 281.6L457 281.4L457.3 281.2L457.7 281L458.1 280.8L458.5 280.6L458.9 280.4L459.2 280.2L459.6 280L460 279.8L460.4 279.6L460.8 279.4L461.1 279.2L461.5 279L461.9 278.8L462.3 278.6L462.7 278.4L463 278.2L463.4 278L463.8 277.7L464.2 277.5L464.6 277.3L465 277.1L465.3 276.9L465.7 276.7L466.1 276.5L466.5 276.2L466.9 276L467.2 275.8L467.6 275.6L468 275.4L468.4 275.2L468.8 274.9L469.1 274.7L469.5 274.5L469.9 274.3L470.3 274L470.7 273.8L471 273.6L471.4 273.4L471.8 273.1L472.2 272.9L472.6 272.7L473 272.5L473.3 272.2L473.7 272L474.1 271.8L474.5 271.5L474.9 271.3L475.2 271.1L475.6 270.8L476 270.6L476.4 270.4L476.8 270.1L477.1 269.9L477.5 269.7L477.9 269.4L478.3 269.2L478.7 268.9L479 268.7L479.4 268.5L479.8 268.2L480.2 268L480.6 267.7L481 267.5L481.3 267.2L481.7 267L482.1 266.7L482.5 266.5L482.9 266.3L483.2 266L483.6 265.8L484 265.5L484.4 265.3L484.8 265L485.1 264.8L485.5 264.5L485.9 264.3L486.3 264L486.7 263.7L487 263.5L487.4 263.2L487.8 263L488.2 262.7L488.6 262.5L489 262.2L489.3 261.9L489.7 261.7L490.1 261.4L490.5 261.2L490.9 260.9L491.2 260.6L491.6 260.4L492 260.1L492.4 259.8L492.8 259.6L493.1 259.3L493.5 259.1L493.9 258.8L494.3 258.5L494.7 258.2L495 258L495.4 257.7L495.8 257.4L496.2 257.2L496.6 256.9L497 256.6L497.3 256.4L497.7 256.1L498.1 255.8L498.5 255.5L498.9 255.3L499.2 255L499.6 254.7L500 254.4L500.4 254.2L500.8 253.9L501.1 253.6L501.5 253.3L501.9 253L502.3 252.8L502.7 252.5L503 252.2L503.4 251.9L503.8 251.6L504.2 251.3L504.6 251.1L505 250.8L505.3 250.5L505.7 250.2L506.1 249.9L506.5 249.6L506.9 249.3L507.2 249.1L507.6 248.8L508 248.5L508.4 248.2L508.8 247.9L509.1 247.6L509.5 247.3L509.9 247L510.3 246.7L510.7 246.4L511 246.1L511.4 245.8L511.8 245.6L512.2 245.3L512.6 245L513 244.7L513.3 244.4L513.7 244.1L514.1 243.8L514.5 243.5L514.9 243.2L515.2 242.9L515.6 242.6L516 242.3L516.4 242L516.8 241.7L517.1 241.4L517.5 241.1L517.9 240.7L518.3 240.4L518.7 240.1L519 239.8L519.4 239.5L519.8 239.2L520.2 238.9L520.6 238.6L521 238.3L521.3 238L521.7 237.7L522.1 237.4L522.5 237.1L522.9 236.7L523.2 236.4L523.6 236.1L524 235.8L524.4 235.5L524.8 235.2L525.1 234.9L525.5 234.5L525.9 234.2L526.3 233.9L526.7 233.6L527 233.3L527.4 233L527.8 232.6L528.2 232.3L528.6 232L529 231.7L529.3 231.4L529.7 231L530.1 230.7L530.5 230.4L530.9 230.1L531.2 229.7L531.6 229.4L532 229.1L532.4 228.8L532.8 228.4L533.1 228.1L533.5 227.8L533.9 227.5L534.3 227.1L534.7 226.8L535 226.5L535.4 226.2L535.8 225.8L536.2 225.5L536.6 225.2L537 224.8L537.3 224.5L537.7 224.2L538.1 223.8L538.5 223.5L538.9 223.2L539.2 222.8L539.6 222.5L540 222.2L540.4 221.8L540.8 221.5L541.1 221.2L541.5 220.8L541.9 220.5L542.3 220.1L542.7 219.8L543 219.5L543.4 219.1L543.8 218.8L544.2 218.4L544.6 218.1L545 217.8L545.3 217.4L545.7 217.1L546.1 216.7L546.5 216.4L546.9 216L547.2 215.7L547.6 215.4L548 215L548.4 214.7L548.8 214.3L549.1 214L549.5 213.6L549.9 213.3L550.3 212.9L550.7 212.6L551 212.2L551.4 211.9L551.8 211.5L552.2 211.2L552.6 210.8L553 210.5L553.3 210.1L553.7 209.8L554.1 209.4L554.5 209L554.9 208.7L555.2 208.3L555.6 208L556 207.6L556.4 207.3L556.8 206.9L557.1 206.6L557.5 206.2L557.9 205.8L558.3 205.5L558.7 205.1L559 204.8L559.4 204.4L559.8 204L560.2 203.7L560.6 203.3L561 203L561.3 202.6L561.7 202.2L562.1 201.9L562.5 201.5L562.9 201.1L563.2 200.8L563.6 200.4L564 200L564.4 199.7L564.8 199.3L565.1 198.9L565.5 198.6L565.9 198.2L566.3 197.8L566.7 197.5L567 197.1L567.4 196.7L567.8 196.4L568.2 196L568.6 195.6L569 195.2L569.3 194.9L569.7 194.5L570.1 194.1L570.5 193.7L570.9 193.4L571.2 193L571.6 192.6L572 192.2L572.4 191.9L572.8 191.5L573.1 191.1L573.5 190.7L573.9 190.4L574.3 190L574.7 189.6L575 189.2L575.4 188.8L575.8 188.5L576.2 188.1L576.6 187.7L577 187.3L577.3 186.9L577.7 186.6L578.1 186.2L578.5 185.8L578.9 185.4L579.2 185L579.6 184.6L580 184.3L580.4 183.9L580.8 183.5L581.1 183.1L581.5 182.7L581.9 182.3L582.3 181.9L582.7 181.5L583 181.2L583.4 180.8L583.8 180.4L584.2 180L584.6 179.6L585 179.2L585.3 178.8L585.7 178.4L586.1 178L586.5 177.6L586.9 177.2L587.2 176.9L587.6 176.5L588 176.1L588.4 175.7L588.8 175.3L589.1 174.9L589.5 174.5L589.9 174.1L590.3 173.7L590.7 173.3L591 172.9L591.4 172.5L591.8 172.1L592.2 171.7L592.6 171.3L593 170.9L593.3 170.5L593.7 170.1L594.1 169.7L594.5 169.3L594.9 168.9L595.2 168.5L595.6 168.1L596 167.7L596.4 167.3L596.8 166.9L597.1 166.5L597.5 166.1L597.9 165.7L598.3 165.3L598.7 164.9L599 164.4L599.4 164L599.8 163.6L600.2 163.2L600.6 162.8L601 162.4L601.3 162L601.7 161.6L602.1 161.2L602.5 160.8L602.9 160.4L603.2 159.9L603.6 159.5L604 159.1L604.4 158.7L604.8 158.3L605.1 157.9L605.5 157.5L605.9 157.1L606.3 156.6L606.7 156.2L607 155.8L607.4 155.4L607.8 155L608.2 154.6L608.6 154.1L609 153.7L609.3 153.3L609.7 152.9L610.1 152.5L610.5 152.1L610.9 151.6L611.2 151.2L611.6 150.8L612 150.4L612.4 149.9L612.8 149.5L613.1 149.1L613.5 148.7L613.9 148.3L614.3 147.8L614.7 147.4L615 147L615.4 146.6L615.8 146.1L616.2 145.7L616.6 145.3L617 144.9L617.3 144.4L617.7 144L618.1 143.6L618.5 143.2L618.9 142.7L619.2 142.3L619.6 141.9L620 141.4L620.4 141L620.8 140.6L621.1 140.2L621.5 139.7L621.9 139.3L622.3 138.9L622.7 138.4L623 138L623.4 137.6L623.8 137.1L624.2 136.7L624.6 136.3L625 135.8L625.3 135.4L625.7 135L626.1 134.5L626.5 134.1L626.9 133.7L627.2 133.2L627.6 132.8L628 132.3L628.4 131.9L628.8 131.5L629.1 131L629.5 130.6L629.9 130.1L630.3 129.7L630.7 129.3L631 128.8L631.4 128.4L631.8 127.9L632.2 127.5L632.6 127.1L633 126.6L633.3 126.2L633.7 125.7L634.1 125.3L634.5 124.8L634.9 124.4L635.2 124L635.6 123.5L636 123.1L636.4 122.6L636.8 122.2L637.1 121.7L637.5 121.3L637.9 120.8L638.3 120.4L638.7 119.9L639 119.5L639.4 119L639.8 118.6L640.2 118.1L640.6 117.7L641 117.2L641.3 116.8L641.7 116.3L642.1 115.9L642.5 115.4L642.9 115L643.2 114.5L643.6 114.1L644 113.6L644.4 113.2L644.8 112.7L645.1 112.3L645.5 111.8L645.9 111.3L646.3 110.9L646.7 110.4L647 110L647.4 109.5L647.8 109.1L648.2 108.6L648.6 108.2L649 107.7L649.3 107.2L649.7 106.8L650.1 106.3L650.5 105.9L650.9 105.4L651.2 104.9L651.6 104.5L652 104L652.4 103.5L652.8 103.1L653.1 102.6L653.5 102.2L653.9 101.7L654.3 101.2L654.7 100.8L655 100.3L655.4 99.8L655.8 99.4L656.2 98.9L656.6 98.4L657 98L657.3 97.5L657.7 97L658.1 96.6L658.5 96.1L658.9 95.6L659.2 95.2L659.6 94.7L660 94.2L660.4 93.8L660.8 93.3L661.1 92.8L661.5 92.4L661.9 91.9L662.3 91.4L662.7 90.9L663 90.5L663.4 90L663.8 89.5L664.2 89.1L664.6 88.6L665 88.1L665.3 87.6L665.7 87.2L666.1 86.7L666.5 86.2L666.9 85.7L667.2 85.3L667.6 84.8L668 84.3L668.4 83.8L668.8 83.4L669.1 82.9L669.5 82.4L669.9 81.9L670.3 81.4L670.7 81L671 80.5L671.4 80L671.8 79.5L672.2 79L672.6 78.6L673 78.1L673.3 77.6L673.7 77.1L674.1 76.6L674.5 76.1L674.9 75.7L675.2 75.2L675.6 74.7L676 74.2L676.4 73.7L676.8 73.2L677.1 72.8L677.5 72.3L677.9 71.8L678.3 71.3L678.7 70.8L679 70.3L679.4 69.8L679.8 69.4L680.2 68.9L680.6 68.4L681 67.9L681.3 67.4L681.7 66.9L682.1 66.4L682.5 65.9L682.9 65.4L683.2 65L683.6 64.5L684 64L684.4 63.5L684.8 63L685.1 62.5L685.5 62L685.9 61.5L686.3 61L686.7 60.5L687 60L687.4 59.5L687.8 59L688.2 58.5L688.6 58L689 57.5L689.3 57.1L689.7 56.6L690.1 56.1"/>
<circle class="point" data-id="s1" cx="442.9" cy="288" r="4.6"/>
<circle class="point-key" data-id="s4" cx="528.6" cy="232" r="4.6"/>
<circle class="point" data-id="s9" cx="671.4" cy="80" r="4.6"/>
<text class="label label-sm label-work" x="538.6" y="252" text-anchor="start">s = 32 when t = 4</text>
<text class="label label-sm" x="663.4" y="72" text-anchor="end">(9, 108)</text>
<text class="label label-sm label-work" x="550" y="340" text-anchor="middle">s = 4t^(3/2)</text>
</g>
</svg>
<figcaption><strong>Fractional powers: integrate with the power rule, then solve for the time.</strong> v = 6t^(1/2) integrates to s = 6 × t^(3/2)/(3/2) = 4t^(3/2) (s = 0 at t = 0), and differentiates to a = 3t^(−1/2). Condition times: v = 12 gives √t = 2, t = 4 (s = 32); a = 1 gives √t = 3, t = 9.</figcaption>
</figure>

<figure class="graph" id="fig-m6-meet">
<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="The displacement–time graphs of two particles on one clock: A with s equal to t squared in black and B with s equal to 12t minus t squared in blue. They are together at the start and again at t equals 6 where both are at 36 m. At t equals 3 the dashed tangents are parallel, both with gradient 6, so their velocities are equal, and B is 18 m ahead.">
<g class="panel" data-frame="-0.5 7.5 -5 50 60 40 440 330">
<path class="axis" d="M60 340H500"/>
<path class="axis" d="M87.5 370V40"/>
<path class="axis-head" d="M507 340L497 335.5L497 344.5Z"/>
<path class="axis-head" d="M87.5 33L83 43L92 43Z"/>
<text class="label label-sm" x="504" y="360" text-anchor="end">t (s)</text>
<text class="label label-sm" x="97.5" y="44">s (m)</text>
<path class="tick" d="M252.5 336.5V343.5"/>
<text class="tick-num" x="252.5" y="358" text-anchor="middle">3</text>
<path class="tick" d="M417.5 336.5V343.5"/>
<text class="tick-num" x="417.5" y="358" text-anchor="middle">6</text>
<path class="tick" d="M84 286H91"/>
<text class="tick-num" x="76.5" y="290" text-anchor="end">9</text>
<path class="tick" d="M84 178H91"/>
<text class="tick-num" x="76.5" y="182" text-anchor="end">27</text>
<path class="tick" d="M84 124H91"/>
<text class="tick-num" x="76.5" y="128" text-anchor="end">36</text>
<text class="tick-num" x="79.5" y="357" text-anchor="end">0</text>
<path class="guide" d="M252.5 340L252.5 178"/>
<path class="guide" d="M417.5 340L417.5 124"/>
<path class="curve" data-fn="poly:1,0,0" d="M87.5 340Q280 340 472.5 46"/>
<path class="curve-2" data-fn="poly:-1,12,0" d="M87.5 340Q280 88 472.5 130"/>
<path class="curve-3" data-fn="line:6,-9" d="M186.5 329.2L187.1 328.8L187.6 328.5L188.2 328.1L188.7 327.8L189.2 327.4L189.8 327L190.3 326.7L190.9 326.3L191.5 326L192 325.6L192.6 325.2L193.1 324.9L193.7 324.5L194.2 324.2L194.8 323.8L195.3 323.4L195.8 323.1L196.4 322.7L197 322.4L197.5 322L198.1 321.6L198.6 321.3L199.2 320.9L199.7 320.6L200.3 320.2L200.8 319.8L201.4 319.5L201.9 319.1L202.4 318.8L203 318.4L203.5 318L204.1 317.7L204.7 317.3L205.2 317L205.8 316.6L206.3 316.2L206.8 315.9L207.4 315.5L207.9 315.2L208.5 314.8L209.1 314.4L209.6 314.1L210.2 313.7L210.7 313.4L211.2 313L211.8 312.6L212.3 312.3L212.9 311.9L213.4 311.6L214 311.2L214.6 310.8L215.1 310.5L215.7 310.1L216.2 309.8L216.8 309.4L217.3 309L217.8 308.7L218.4 308.3L219 308L219.5 307.6L220.1 307.2L220.6 306.9L221.2 306.5L221.7 306.2L222.2 305.8L222.8 305.4L223.4 305.1L223.9 304.7L224.5 304.4L225 304L225.6 303.6L226.1 303.3L226.7 302.9L227.2 302.6L227.8 302.2L228.3 301.8L228.9 301.5L229.4 301.1L230 300.8L230.5 300.4L231.1 300L231.6 299.7L232.2 299.3L232.7 299L233.3 298.6L233.8 298.2L234.4 297.9L234.9 297.5L235.5 297.2L236 296.8L236.6 296.4L237.1 296.1L237.7 295.7L238.2 295.4L238.8 295L239.3 294.6L239.9 294.3L240.4 293.9L240.9 293.6L241.5 293.2L242.1 292.8L242.6 292.5L243.2 292.1L243.7 291.8L244.2 291.4L244.8 291L245.3 290.7L245.9 290.3L246.5 290L247 289.6L247.6 289.2L248.1 288.9L248.7 288.5L249.2 288.2L249.8 287.8L250.3 287.4L250.9 287.1L251.4 286.7L252 286.4L252.5 286L253.1 285.6L253.6 285.3L254.2 284.9L254.7 284.6L255.3 284.2L255.8 283.8L256.4 283.5L256.9 283.1L257.4 282.8L258 282.4L258.6 282L259.1 281.7L259.6 281.3L260.2 281L260.8 280.6L261.3 280.2L261.9 279.9L262.4 279.5L263 279.2L263.5 278.8L264.1 278.4L264.6 278.1L265.2 277.7L265.7 277.4L266.2 277L266.8 276.6L267.4 276.3L267.9 275.9L268.5 275.6L269 275.2L269.6 274.8L270.1 274.5L270.6 274.1L271.2 273.8L271.8 273.4L272.3 273L272.9 272.7L273.4 272.3L274 272L274.5 271.6L275.1 271.2L275.6 270.9L276.1 270.5L276.7 270.2L277.2 269.8L277.8 269.4L278.4 269.1L278.9 268.7L279.5 268.4L280 268L280.5 267.6L281.1 267.3L281.6 266.9L282.2 266.6L282.8 266.2L283.3 265.8L283.9 265.5L284.4 265.1L284.9 264.8L285.5 264.4L286.1 264L286.6 263.7L287.2 263.3L287.7 263L288.2 262.6L288.8 262.2L289.4 261.9L289.9 261.5L290.5 261.2L291 260.8L291.6 260.4L292.1 260.1L292.7 259.7L293.2 259.4L293.8 259L294.3 258.6L294.9 258.3L295.4 257.9L296 257.6L296.5 257.2L297.1 256.8L297.6 256.5L298.1 256.1L298.7 255.8L299.2 255.4L299.8 255L300.4 254.7L300.9 254.3L301.5 254L302 253.6L302.6 253.2L303.1 252.9L303.7 252.5L304.2 252.2L304.8 251.8L305.3 251.4L305.9 251.1L306.4 250.7L307 250.4L307.5 250L308.1 249.6L308.6 249.3L309.1 248.9L309.7 248.6L310.2 248.2L310.8 247.8L311.4 247.5L311.9 247.1L312.5 246.8L313 246.4L313.6 246L314.1 245.7L314.6 245.3L315.2 245L315.8 244.6L316.3 244.2L316.9 243.9L317.4 243.5L318 243.2L318.5 242.8"/>
<path class="curve-3" data-fn="line:6,9" d="M186.5 221.2L187.1 220.8L187.6 220.5L188.2 220.1L188.7 219.8L189.2 219.4L189.8 219L190.3 218.7L190.9 218.3L191.5 218L192 217.6L192.6 217.2L193.1 216.9L193.7 216.5L194.2 216.2L194.8 215.8L195.3 215.4L195.8 215.1L196.4 214.7L197 214.4L197.5 214L198.1 213.6L198.6 213.3L199.2 212.9L199.7 212.6L200.3 212.2L200.8 211.8L201.4 211.5L201.9 211.1L202.4 210.8L203 210.4L203.5 210L204.1 209.7L204.7 209.3L205.2 209L205.8 208.6L206.3 208.2L206.8 207.9L207.4 207.5L207.9 207.2L208.5 206.8L209.1 206.4L209.6 206.1L210.2 205.7L210.7 205.4L211.2 205L211.8 204.6L212.3 204.3L212.9 203.9L213.4 203.6L214 203.2L214.6 202.8L215.1 202.5L215.7 202.1L216.2 201.8L216.8 201.4L217.3 201L217.8 200.7L218.4 200.3L219 200L219.5 199.6L220.1 199.2L220.6 198.9L221.2 198.5L221.7 198.2L222.2 197.8L222.8 197.4L223.4 197.1L223.9 196.7L224.5 196.4L225 196L225.6 195.6L226.1 195.3L226.7 194.9L227.2 194.6L227.8 194.2L228.3 193.8L228.9 193.5L229.4 193.1L230 192.8L230.5 192.4L231.1 192L231.6 191.7L232.2 191.3L232.7 191L233.3 190.6L233.8 190.2L234.4 189.9L234.9 189.5L235.5 189.2L236 188.8L236.6 188.4L237.1 188.1L237.7 187.7L238.2 187.4L238.8 187L239.3 186.6L239.9 186.3L240.4 185.9L240.9 185.6L241.5 185.2L242.1 184.8L242.6 184.5L243.2 184.1L243.7 183.8L244.2 183.4L244.8 183L245.3 182.7L245.9 182.3L246.5 182L247 181.6L247.6 181.2L248.1 180.9L248.7 180.5L249.2 180.2L249.8 179.8L250.3 179.4L250.9 179.1L251.4 178.7L252 178.4L252.5 178L253.1 177.6L253.6 177.3L254.2 176.9L254.7 176.6L255.3 176.2L255.8 175.8L256.4 175.5L256.9 175.1L257.4 174.8L258 174.4L258.6 174L259.1 173.7L259.6 173.3L260.2 173L260.8 172.6L261.3 172.2L261.9 171.9L262.4 171.5L263 171.2L263.5 170.8L264.1 170.4L264.6 170.1L265.2 169.7L265.7 169.4L266.2 169L266.8 168.6L267.4 168.3L267.9 167.9L268.5 167.6L269 167.2L269.6 166.8L270.1 166.5L270.6 166.1L271.2 165.8L271.8 165.4L272.3 165L272.9 164.7L273.4 164.3L274 164L274.5 163.6L275.1 163.2L275.6 162.9L276.1 162.5L276.7 162.2L277.2 161.8L277.8 161.4L278.4 161.1L278.9 160.7L279.5 160.4L280 160L280.5 159.6L281.1 159.3L281.6 158.9L282.2 158.6L282.8 158.2L283.3 157.8L283.9 157.5L284.4 157.1L284.9 156.8L285.5 156.4L286.1 156L286.6 155.7L287.2 155.3L287.7 155L288.2 154.6L288.8 154.2L289.4 153.9L289.9 153.5L290.5 153.2L291 152.8L291.6 152.4L292.1 152.1L292.7 151.7L293.2 151.4L293.8 151L294.3 150.6L294.9 150.3L295.4 149.9L296 149.6L296.5 149.2L297.1 148.8L297.6 148.5L298.1 148.1L298.7 147.8L299.2 147.4L299.8 147L300.4 146.7L300.9 146.3L301.5 146L302 145.6L302.6 145.2L303.1 144.9L303.7 144.5L304.2 144.2L304.8 143.8L305.3 143.4L305.9 143.1L306.4 142.7L307 142.4L307.5 142L308.1 141.6L308.6 141.3L309.1 140.9L309.7 140.6L310.2 140.2L310.8 139.8L311.4 139.5L311.9 139.1L312.5 138.8L313 138.4L313.6 138L314.1 137.7L314.6 137.3L315.2 137L315.8 136.6L316.3 136.2L316.9 135.9L317.4 135.5L318 135.2L318.5 134.8"/>
<circle class="point" data-id="A3" cx="252.5" cy="286" r="4.6"/>
<circle class="point" data-id="B3" cx="252.5" cy="178" r="4.6"/>
<circle class="point-key" data-id="meet" cx="417.5" cy="124" r="4.6"/>
<text class="label label-sm" x="262.5" y="304" text-anchor="start">A: v = 6</text>
<text class="label label-sm" x="242.5" y="164" text-anchor="end">B: v = 6, 18 m ahead</text>
<text class="label label-sm label-work" x="427.5" y="146" text-anchor="start">meet at t = 6, s = 36</text>
<text class="label label-sm" x="445" y="76" text-anchor="end">A: s = t²</text>
<text class="label label-sm" x="142.5" y="256" text-anchor="start">B: s = 12t − t²</text>
</g>
</svg>
<figcaption><strong>Meeting and equal velocities are different conditions.</strong> Same position: t² = 12t − t² gives t = 0 or 6. Same velocity: 2t = 12 − 2t gives t = 3 (v = 6 for both), the moment the gap 12t − 2t² is greatest, 18 m.</figcaption>
</figure>

---

## Workflow diagrams

**A — Differentiate or integrate?**

```mermaid
flowchart TD
    A["Motion with changing acceleration"] --> B{"What is given?"}
    B -->|"s as a formula in t"| C["Differentiate once for v, again for a"]
    B -->|"a or v as a formula in t"| D["Integrate. Find the constant from the starting values"]
    C --> E{"Asked for the maximum or minimum velocity?"}
    D --> E
    E -->|Yes| F["Solve a = 0, then check max or min"]
    E -->|No| G{"Displacement or total distance?"}
    G -->|"Displacement"| H["Integrate v over the time interval"]
    G -->|"Total distance"| I["Split where v = 0, integrate each piece, add the sizes"]
```

---

## Worked examples

### Example 1 — Differentiation: velocity, acceleration, and rest points

*A particle moves so that $s=t^3-9t^2+24t$ ($t\geq0$). Find (a) $v$ and $a$, (b) the times when the particle is at rest, (c) the acceleration at those times.*

Differentiate to go "down the chain": $v=\dfrac{ds}{dt}$ and $a=\dfrac{dv}{dt}$.

(a) $v=3t^2-18t+24$, $\quad a=6t-18$.
(b) "At rest" means $v=0$: $3(t^2-6t+8)=3(t-2)(t-4)=0 \implies t=2,4$.
(c) $a(2)=12-18=-6\,\text{m}\,\text{s}^{-2}$; $a(4)=24-18=6\,\text{m}\,\text{s}^{-2}$.

### Example 2 — Integration: velocity and displacement from acceleration

*A particle has initial velocity $2\,\text{m}\,\text{s}^{-1}$ at $O$, and acceleration $a=(6t-4)\,\text{m}\,\text{s}^{-2}$. Find $v(t)$ and $s(t)$.*

Integrate to go "up the chain", and use the starting values to find each constant: "initial velocity $2$" gives $v=2$ at $t=0$, and "at $O$" gives $s=0$ at $t=0$.

$v=\displaystyle\int(6t-4)\,dt=3t^2-4t+c_1$; at $t=0$, $v=2\implies c_1=2$: $v=3t^2-4t+2$.
$s=\displaystyle\int(3t^2-4t+2)\,dt=t^3-2t^2+2t+c_2$; at $t=0$, $s=0\implies c_2=0$: $s=t^3-2t^2+2t$.

### Example 3 — Maximum velocity

*A particle's velocity is $v=12t-3t^2\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq4$. Find the maximum velocity and when it occurs.*

Velocity is greatest where its rate of change, the acceleration, is zero: $\dfrac{dv}{dt}=12-6t=0$, so $t=2$. The second derivative is $-6<0$, so this is a maximum. $v(2)=24-12=12\,\text{m}\,\text{s}^{-1}$. (Check: at the ends, $v(0)=v(4)=0$, which is smaller.)

### Example 4 — Displacement via a definite integral (no sign change)

*A particle's velocity is $v=(4t+2)\,\text{m}\,\text{s}^{-1}$. Find its displacement between $t=1$ and $t=3$.*

$$\int_1^3(4t+2)\,dt=\left[2t^2+2t\right]_1^3=(18+6)-(2+2)=24-4=20\,\text{m}$$

### Example 5 — Displacement and distance, sign-splitting via integration

*A particle's velocity is $v=(8-2t)\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq6$. Find (a) its displacement, (b) the total distance travelled.*

Solve $8-2t=0$: $v=0$ at $t=4$. The particle turns round there, so integrate each part separately. $\displaystyle\int_0^4(8-2t)\,dt=\left[8t-t^2\right]_0^4=32-16=16$. $\displaystyle\int_4^6(8-2t)\,dt=\left[8t-t^2\right]_4^6=(48-36)-(32-16)=12-16=-4$.

(a) displacement $=16+(-4)=12\,\text{m}$. (b) total distance $=16+4=20\,\text{m}$.

### Example 6 — Integration with the reverse chain rule

*A particle starts from rest and has acceleration $a=6(2t+1)^2\,\text{m}\,\text{s}^{-2}$. Find $v(t)$.*

$$v=\int6(2t+1)^2\,dt=6\times\frac{(2t+1)^3}{2\times3}+c=(2t+1)^3+c$$
(Reverse chain rule: divide by the new power $3$ and by the inner derivative $2$.) "Starts from rest" means $v=0$ at $t=0$: $0=1+c\implies c=-1$, so $v=(2t+1)^3-1$.

### Example 7 — A fractional power

*A particle moves so that $s=4t^{3/2}$ ($t\geq0$). Find $v(t)$ and $a(t)$.*

$$v=\frac{ds}{dt}=4\times\frac32t^{1/2}=6t^{1/2}=6\sqrt t \qquad\qquad a=\frac{dv}{dt}=6\times\frac12t^{-1/2}=3t^{-1/2}=\frac3{\sqrt t}$$

### Example 8 — total distance for a cubic displacement

*A particle moves so that $s=t^3-6t^2+9t$ for $0\leq t\leq5$. Find the total distance travelled in this interval (not just the displacement).*

$v=3t^2-12t+9=3(t-1)(t-3)$, so $v=0$ at $t=1$ and $t=3$. The particle turns round twice. Find $s$ at each of these times:
$$s(0)=0 \qquad s(1)=1-6+9=4 \qquad s(3)=27-54+27=0 \qquad s(5)=125-150+45=20$$
Distances between consecutive instants: $|4-0|=4$, $|0-4|=4$, $|20-0|=20$. **Total distance** $=4+4+20=28\,\text{m}$. Compare this with the **displacement**, $s(5)-s(0)=20\,\text{m}$: the particle went out $4\,\text{m}$ and back again before its final leg.

---

## Tips & tricks (exam speed)

- **Check whether the acceleration is constant before using SUVAT.** If $a$ changes with $t$, use calculus.
- **Never forget the constant of integration.** Find it straight away from the starting values.
- **Maximum or minimum velocity: solve $a=0$, not $v=0$** (Example 3).
- **For total distance, first find every time when $v=0$ in the interval.** Then add the sizes of the displacements between those times.
- **For $(at+b)^n$, remember the extra division by $a$** when integrating.
- **Fractional and negative powers of $t$ use the ordinary power rule** (Example 7).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using SUVAT when the acceleration is not constant.**
- **Forgetting the constant of integration**, or finding it from the wrong condition.
- **Solving $v=0$ instead of $a=0$** for a maximum or minimum velocity.
- **Giving displacement when total distance was asked for** (or the reverse) when the particle turns round.
- **Forgetting to divide by the number in front of $t$** when integrating $(at+b)^n$.
- **Sign errors when substituting the limits** of a definite integral.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- $v=\dfrac{\mathrm ds}{\mathrm dt}$
- $a=\dfrac{\mathrm dv}{\mathrm dt}=\dfrac{\mathrm d^2s}{\mathrm dt^2}$
- $s=\displaystyle\int v\,\mathrm dt$
- $v=\displaystyle\int a\,\mathrm dt$
- *(Diagram)* displacement $s$ → velocity $v$ → acceleration $a$: **differentiate with respect to $t$** going right; **integrate with respect to $t$** going left.
- You may be able to check numerical differentiation and numerical integrals on your calculator. If you have an equation solver on your calculator, you may also find this helpful. However, you will need to show full working in the examination.

```mermaid
flowchart LR
    S[displacement s] -- differentiate w.r.t. t --> V[velocity v]
    V -- differentiate w.r.t. t --> A[acceleration a]
    A -- integrate w.r.t. t, + c --> V
    V -- integrate w.r.t. t, + c --> S
```

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| $v=\dot s$, $a=\dot v$ | Differentiate powers of $t$ (including fractional and negative powers) | Sample Q2, Q4, Q8 |
| $s=\int v\,dt$, $v=\int a\,dt$ | Integrate and **find the constant** from an initial/boundary condition; use definite integrals for distance between two times | Sample Q1, Q5, Q6 |
| Direction chain | Max/min velocity, so $a=0$; at rest, so $v=0$; "comes to rest" found by solving $v=0$ | Sample Q6, Q9 |
| Calculator checks | Verify a root or a definite integral numerically — but write every step | Sample Q9(c), Q12(e) |
| *(Implied)* Piecewise motion | At a join, velocity (and displacement) carry over; acceleration may jump | Sample Q2, Q3, Q4, Q7, Q8, Q11 |
| *(Implied)* Distance vs displacement | Split the integral where $v=0$ and add absolute values | Sample Q3 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle moves so that $s=t^3-6t^2+9t$ ($t\geq0$). Find (a) $v$ and $a$, (b) the times when the particle is at rest, (c) the acceleration at those times.
*Why it matters:* direct rehearsal of the differentiation route, mirroring Example 1. *Watch out for:* forgetting to factorise the resulting quadratic before solving $v=0$.

**Q2 — Foundation.** A particle starts at $O$ with velocity $3\,\text{m}\,\text{s}^{-1}$ and has acceleration $a=(4t-2)\,\text{m}\,\text{s}^{-2}$. Find $v(t)$ and $s(t)$.
*Why it matters:* direct rehearsal of the integration route with a non-zero initial velocity, mirroring Example 2. *Watch out for:* applying the initial velocity condition to $s$ instead of $v$.

**Q3 — Intermediate.** A particle's velocity is $v=18t-3t^2\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq6$. Find the maximum velocity and when it occurs.
*Why it matters:* rehearsal of the maximum-velocity method, mirroring Example 3. *Watch out for:* forgetting to confirm it's a maximum (not a minimum) before reporting the answer.

**Q4 — Intermediate.** A particle's velocity is $v=(6t+1)\,\text{m}\,\text{s}^{-1}$. Find its displacement between $t=2$ and $t=5$.
*Why it matters:* direct rehearsal of a definite integral with no sign change, mirroring Example 4. *Watch out for:* substituting the limits in the wrong order.

**Q5 — Intermediate.** A particle's velocity is $v=(10-2t)\,\text{m}\,\text{s}^{-1}$ for $0\leq t\leq8$. Find (a) its displacement after $8\,\text{s}$, (b) the total distance travelled in the $8\,\text{s}$.
*Why it matters:* a second rehearsal of sign-splitting via integration, mirroring Example 5. *Watch out for:* forgetting to split at $t=5$, where $v=0$.

**Q6 — Challenge.** A particle starts from rest and has acceleration $a=12(3t+1)^2\,\text{m}\,\text{s}^{-2}$. Find $v(t)$.
*Why it matters:* rehearsal of the reverse-chain-rule integration, mirroring Example 6. *Watch out for:* forgetting the extra factor of $3$ (the coefficient of $t$) in the denominator.

**Q7 — Challenge.** A particle moves so that $s=6t^{2/3}$ ($t>0$). Find $v(t)$ and $a(t)$.
*Why it matters:* rehearsal of differentiating a fractional power, mirroring Example 7. *Watch out for:* an arithmetic slip multiplying the fractional powers together.

**Q8 — Challenge (synthesis).** A particle moves so that $s=t^3-12t^2+36t$ for $0\leq t\leq8$. Find the total distance travelled in this interval.
*Why it matters:* the hardest question type in this chapter — combining differentiation (to find rest points) with careful sign analysis, mirroring Example 8. *Watch out for:* reporting the net displacement instead of the total distance.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** (a) $v=3t^2-12t+9$, $a=6t-12$. (b) $v=0$: $3(t-1)(t-3)=0\implies t=1,3$. (c) $a(1)=-6\,\text{m}\,\text{s}^{-2}$; $a(3)=6\,\text{m}\,\text{s}^{-2}$.

**A2.** $v=\displaystyle\int(4t-2)\,dt=2t^2-2t+c_1$; at $t=0$, $v=3\implies c_1=3$: $v=2t^2-2t+3$.
$s=\displaystyle\int(2t^2-2t+3)\,dt=\dfrac{2t^3}3-t^2+3t+c_2$; at $t=0$, $s=0\implies c_2=0$: $s=\dfrac{2t^3}3-t^2+3t$.

**A3.** $\dfrac{dv}{dt}=18-6t=0\implies t=3$. Second derivative $-6<0$: a maximum. $v(3)=54-27=27\,\text{m}\,\text{s}^{-1}$.

**A4.** $\displaystyle\int_2^5(6t+1)\,dt=\left[3t^2+t\right]_2^5=(75+5)-(12+2)=80-14=66\,\text{m}$.

**A5.** $v=0$ at $t=5$. $\displaystyle\int_0^5(10-2t)\,dt=\left[10t-t^2\right]_0^5=50-25=25$. $\displaystyle\int_5^8(10-2t)\,dt=\left[10t-t^2\right]_5^8=(80-64)-(50-25)=16-25=-9$.
(a) displacement $=25-9=16\,\text{m}$. (b) total distance $=25+9=34\,\text{m}$.

**A6.** $v=\displaystyle\int12(3t+1)^2\,dt=12\times\dfrac{(3t+1)^3}{3\times3}+c=\dfrac{4(3t+1)^3}3+c$; at $t=0$, $v=0\implies 0=\dfrac43+c\implies c=-\dfrac43$: $v=\dfrac{4(3t+1)^3}3-\dfrac43=\dfrac43\left[(3t+1)^3-1\right]$.

**A7.** $v=\dfrac{ds}{dt}=6\times\dfrac23t^{-1/3}=4t^{-1/3}$. $a=\dfrac{dv}{dt}=4\times\left(-\dfrac13\right)t^{-4/3}=-\dfrac43t^{-4/3}$.

**A8.** $v=3t^2-24t+36=3(t^2-8t+12)=3(t-2)(t-6)$, so $v=0$ at $t=2,6$.
$s(0)=0$; $s(2)=8-48+72=32$; $s(6)=216-432+216=0$; $s(8)=512-768+288=32$.
Distances: $|32-0|=32$, $|0-32|=32$, $|32-0|=32$. **Total distance** $=32+32+32=96\,\text{m}$ (net displacement is only $s(8)-s(0)=32\,\text{m}$).

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Acceleration given as $a(t)$

**Seen in:** Q1, Q5, Q6, Q9, Q10

**Spot it:** The acceleration is a formula in $t$, so SUVAT cannot be used.

**Workflow**

1. Integrate: $v=\int a\,dt+c$. Find $c$ from the starting speed
2. For the maximum or minimum speed, solve $a=0$. For 'at rest', solve $v=0$
3. Integrate again for $s$ (or use a definite integral between two times)
4. Solve for the time or distance asked for

**Trap:** Forgetting the constant of integration.

### Type B — Velocity given as $v(t)$

**Seen in:** Q2, Q3, Q11, Q12

**Spot it:** $v$ is given as a formula in $t$, often after a stage of constant acceleration.

**Workflow**

1. Differentiate $v$ to get $a$
2. Integrate $v$ between the start and end times of that stage
3. If $v=0$ inside the stage, split there and add the sizes
4. Add the distances of all the stages

**Trap:** Integrating from $t=0$ when the formula only applies from $t=16$.

### Type C — Displacement given as $s(t)$

**Seen in:** Q4

**Spot it:** Position is the given function.

**Workflow**

1. Differentiate each formula: $v=\dfrac{ds}{dt}$, then $a=\dfrac{dv}{dt}$
2. Compare the values from the two formulas where they meet
3. For the maximum velocity, check where $v$ is rising and where it is falling

**Trap:** Looking for $a=0$ when the maximum is at a join.

### Type D — Piecewise models: match at the join

**Seen in:** Q7, Q8

**Spot it:** Two formulas for two time intervals, with unknown constants.

**Workflow**

1. The two formulas give the same $a$ (or $v$) where they meet: that is one equation
2. Integrate each formula. The second one starts from the $v$ (and $s$) where the first ended
3. Use the given final value to find the other constant
4. To criticise the model, look for sudden jumps or sharp corners where the formulas meet

**Trap:** Restarting $v$ at zero for the second piece.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (12 questions). Each has a **Workflow** and a hidden **Worked solution**.

```mermaid
flowchart TD
    A[What is given as a function of t?] --> B{s, v or a?}
    B -- s --> C[Differentiate: v = ds/dt, a = dv/dt]
    B -- a --> D[Integrate: v = integral a dt + c; use the initial speed for c]
    B -- v --> E[Differentiate for a; integrate for s]
    D --> F{Question asks for...}
    C --> F
    E --> F
    F -- max/min v --> G[Set a = 0]
    F -- comes to rest --> H[Set v = 0, solve]
    F -- distance --> I[Definite integral of v; split where v = 0]
    F -- several stages --> J[Match v and s at each join]
```

### Sample Q1 — Sledge on ice

A woman on a sledge moves in a straight line across horizontal ice. Her initial velocity is $2\,\text{m}\,\text{s}^{-1}$. Throughout the journey her acceleration is given by $a=-0.01t\,\text{m}\,\text{s}^{-2}$, where $t$ is the time from the start, in seconds. Find the distance that she travels before coming to rest. **[4]**

**Workflow**
1. $v=\int a\,dt$, constant from $v(0)=2$.
2. $v=0$ → stopping time.
3. $s=\int_0^T v\,dt$.

<details>
<summary>Worked solution</summary>

$v=2-0.005t^2$; $v=0 \Rightarrow t=20$. $s=\int_0^{20}(2-0.005t^2)\,dt=\left[2t-\tfrac{0.005}3t^3\right]_0^{20}=40-13.33=26.7\,\text{m}$.

</details>

### Sample Q2 — Constant then variable acceleration

A particle moves on a straight line, starting from rest at the point $O$. It travels from $O$ to $A$ with constant acceleration $0.2\,\text{m}\,\text{s}^{-2}$, taking $16\,\text{s}$ to reach $A$. The acceleration of the particle then changes so that the velocity, in $\text{m}\,\text{s}^{-1}$, is given by $v=t^{0.5}-0.8$ for $t>16$, where $t$ is the time, in seconds, from the start of the motion.

**a.** Find the acceleration of the particle immediately after passing through $A$. **[1]**

**b.** Find the distance travelled from $t=0$ to $t=36$. **[3]**

**Workflow**
1. (a) $a=\dfrac{dv}{dt}=0.5t^{-0.5}$ at $t=16$.
2. (b) Stage 1 by SUVAT; stage 2 by $\int_{16}^{36}v\,dt$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{0.5}{4}=0.125\,\text{m}\,\text{s}^{-2}$.

**b.** $OA=\tfrac12(0.2)(16^2)=25.6\,\text{m}$. $\int_{16}^{36}(t^{0.5}-0.8)\,dt=\left[\tfrac23t^{1.5}-0.8t\right]_{16}^{36}=115.2-29.87=85.33$. Total $=25.6+85.33\ldots\approx111\,\text{m}$ (3 s.f.).

</details>

### Sample Q3 — Collision reverses the motion

A particle, $P$, starts from rest at a point $O$ and travels in a horizontal straight line. For $0<t<20$, where $t$ is the time in s, the velocity of $P$ in $\text{m}\,\text{s}^{-1}$ is given by $v=1.2t-0.03t^2$. When $t=20$, $P$ collides with another particle. After the collision the direction of travel of $P$ is reversed. For $20<t<30$, the velocity of $P$ in $\text{m}\,\text{s}^{-1}$ is given by $v=0.3t-9$. The particle comes to rest and stops when $t=30$.

**a.** Find the speed of $P$ immediately before the collision and immediately after the collision. **[2]**

**b.** Find the total distance travelled by the particle. **[2]**

**Workflow**
1. Substitute $t=20$ into each formula (speed = magnitude).
2. Integrate each stage; the second stage has $v<0$, so take its absolute value.

<details>
<summary>Worked solution</summary>

**a.** Before: $24-12=12\,\text{m}\,\text{s}^{-1}$. After: $|6-9|=3\,\text{m}\,\text{s}^{-1}$.

**b.** $\int_0^{20}(1.2t-0.03t^2)\,dt=240-80=160$; $\left|\int_{20}^{30}(0.3t-9)\,dt\right|=15$. Total $175\,\text{m}$.

</details>

### Sample Q4 — Sledge: displacement given

A sledge moves down a slope in a straight line. At time $t\,\text{s}$ the displacement of the sledge from the start is $s\,\text{m}$, where $s=0.4t^2$ for $0\le t<10$ and $s=\left(7t-\dfrac{100}t-20\right)$ for $10\le t\le50$.

**a.** Find the maximum velocity of the sledge. **[3]**

**b.** Show that the acceleration instantaneously reduces by $1\,\text{m}\,\text{s}^{-2}$ at $t=10$. **[2]**

**Workflow**
1. Differentiate each piece; check where $v$ increases/decreases.
2. Differentiate again; compare the two accelerations at $t=10$.

<details>
<summary>Worked solution</summary>

**a.** $v=0.8t$ (increasing, $8$ at $t=10$); then $v=7+\dfrac{100}{t^2}$ (decreasing, $8$ at $t=10$). Maximum $8\,\text{m}\,\text{s}^{-1}$ at $t=10$.

**b.** $a=0.8$ before; $a=-\dfrac{200}{t^3}=-0.2$ just after. Change $=0.8-(-0.2)=1\,\text{m}\,\text{s}^{-2}$. ✓

</details>

### Sample Q5 — Particle in a tube

A particle travels in a tube, starting from rest. The particle does not come to rest again in the subsequent motion. At time $t\,\text{s}$, the particle has acceleration $a\,\text{m}\,\text{s}^{-2}$, given by $a=9000t$ until it reaches a velocity of $28\,125\,\text{m}\,\text{s}^{-1}$, along the direction of the tube. How far does the particle travel while it is accelerating? **[6]**

**Workflow**
1. $v=4500t^2$ (from rest). 2. Solve $v=28\,125$ for $t$. 3. $s=1500t^3$.

<details>
<summary>Worked solution</summary>

Integrate $a$ to get $v$: $v=\displaystyle\int9000t\,dt=4500t^2+c$. It starts from rest ($v=0$ at $t=0$), so $c=0$ and $v=4500t^2$.

It stops accelerating when $v=28\,125$: $4500t^2=28\,125 \Rightarrow t^2=6.25 \Rightarrow t=2.5\,\text{s}$ (take the positive root, since time is positive).

Integrate $v$ to get $s$: $s=\displaystyle\int4500t^2\,dt=1500t^3+c$. Measure distance from the start ($s=0$ at $t=0$), so $c=0$.

Distance while accelerating: $s=1500(2.5)^3=23\,437.5\,\text{m}$. (The particle never turns back, so this displacement is also the distance travelled.)

</details>

### Sample Q6 — Maximum speed and stopping time *(Problem solving)*

A particle moves in a straight line, starting at time $t=0$ and continuing until it comes to rest. While it is moving the particle has acceleration $a\,\text{m}\,\text{s}^{-2}$, in the positive direction along the line. This acceleration is given by $a=0.1-0.01t$, where $t$ is the time from the start, in seconds. The particle starts with speed $4\,\text{m}\,\text{s}^{-1}$ and finishes with speed $0\,\text{m}\,\text{s}^{-1}$.

**a.** Find the maximum speed of the particle. **[4]**

**b.** Find the time when the particle comes to rest. **[2]**

**Workflow**
1. $v=4+0.1t-0.005t^2$.
2. Max: $a=0$. Rest: $v=0$ (positive root).

<details>
<summary>Worked solution</summary>

**a.** $a=0 \Rightarrow t=10$; $v=4+1-0.5=4.5\,\text{m}\,\text{s}^{-1}$.

**b.** $t^2-20t-800=0 \Rightarrow t=40\,\text{s}$.

</details>

### Sample Q7 — Piecewise acceleration model *(Proof, Modelling)*

A car is moving in a straight line. The acceleration, $a\,\text{m}\,\text{s}^{-2}$, at time $t\,\text{s}$ after the car starts to move is modelled as $a=A(1+4t)$ for $0\le t<1$ and $a=B\left(30-\dfrac{10}{t^2}\right)$ for $1\le t\le5$, where $A$ and $B$ are constants.

**a.** Show that $A=4B$. **[2]**

**b.** At $t=5$ the velocity of the car is $31\,\text{m}\,\text{s}^{-1}$ *(the screenshot reads "31.8" — see the note in the solution)*. Show that $A=1$. **[2]**

**c.** Work out the distance travelled in the time interval $0\le t\le5$. **[2]**

**d.** By considering the acceleration–time graph at $t=1$, criticise the model. **[1]**

**Workflow**
1. (a) The model is continuous at $t=1$: equate the two accelerations.
2. (b) Integrate each piece (from rest), matching $v$ at $t=1$.
3. (c) Integrate $v$ over each piece.
4. (d) Look at the **gradient** of the $a$–$t$ graph either side of $t=1$.

<details>
<summary>Worked solution</summary>

**a.** $5A=20B \Rightarrow A=4B$. ✓

**b.** $v=A(t+2t^2)$, so $v(1)=3A$; then $v=3A+B\left[30t+\tfrac{10}t\right]_1^t$, so $v(5)=3A+112B=3A+28A=31A$. $31A=31 \Rightarrow A=1$. ✓ *(If the printed value really is $31.8$, $A=1.03$ — the "show that" only works with $31$.)*

**c.** $B=\tfrac14$. $\int_0^1(t+2t^2)\,dt=\tfrac76$; for $1\le t\le5$: $v=7.5t+\tfrac{2.5}t-7$, $\int_1^5v\,dt=90+2.5\ln5-28=66.02$. Total $\approx67.2\,\text{m}$.

**d.** The acceleration is continuous at $t=1$ but its gradient jumps (from $4$ to $5$), giving a sharp corner — a sudden change in the rate at which acceleration changes, which a real car would not show.

</details>

### Sample Q8 — Through point $A$ (9709/42/M/J/14 Q4)

A particle $P$ moves on a straight line, starting from rest at a point $O$ of the line. The time after $P$ starts to move is $t\,\text{s}$, and the particle moves along the line with constant acceleration $\tfrac14\,\text{m}\,\text{s}^{-2}$ until it passes through a point $A$ at time $t=8$. After passing through $A$ the velocity of $P$ is $\tfrac12t^{2/3}\,\text{m}\,\text{s}^{-1}$.

**a.** Find the acceleration of $P$ immediately after it passes through $A$. Hence show that the acceleration of $P$ decreases by $\tfrac1{12}\,\text{m}\,\text{s}^{-2}$ as it passes through $A$. **[2]**

**b.** Find the distance moved by $P$ from $t=0$ to $t=27$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q4 June 2014*

**Workflow**
1. $a=\tfrac13t^{-1/3}$ at $t=8$; compare with $\tfrac14$.
2. SUVAT for $0\le t\le8$; $\int_8^{27}\tfrac12t^{2/3}\,dt$.

<details>
<summary>Worked solution</summary>

**a.** $a=\tfrac13\cdot\tfrac12=\tfrac16$; decrease $=\tfrac14-\tfrac16=\tfrac1{12}$. ✓

**b.** $OA=\tfrac12\cdot\tfrac14\cdot64=8$; $\int_8^{27}\tfrac12t^{2/3}\,dt=\left[0.3t^{5/3}\right]_8^{27}=0.3(243-32)=63.3$. Total $71.3\,\text{m}$.

</details>

### Sample Q9 — Hockey ball *(Problem solving)*

A hockey ball is hit so that it moves in a horizontal straight line with acceleration $a\,\text{m}\,\text{s}^{-2}$, along the direction of travel; $a=-0.6t$, where $t$ is the time from when the ball was hit, in seconds. The initial speed of the ball is $14\,\text{m}\,\text{s}^{-1}$.

**a.** Find the speed of the ball when it has travelled $57.5\,\text{m}$. **[4]**

**b.** Find the distance that the ball has travelled when the ball is first momentarily stationary. **[4]**

**c.** Find the value of $t$ when the ball has travelled $40\,\text{m}$. **[2]**

**Workflow**
1. $v=14-0.3t^2$, $s=14t-0.1t^3$.
2. (a) Cubic $t^3-140t+575=0$ — try small integers (factor theorem).
3. (b) $v=0$ → $t$ → $s$. (c) Cubic $t^3-140t+400=0$ — solve numerically, root before the stationary time.

<details>
<summary>Worked solution</summary>

**a.** $t=5$ is a root; $v=14-7.5=6.5\,\text{m}\,\text{s}^{-1}$.

**b.** $t=\sqrt{140/3}\approx6.83$; $s\approx95.64-31.88=63.8\,\text{m}$.

**c.** $t\approx3.06\,\text{s}$.

</details>

### Sample Q10 — $A$ variable, $B$ piecewise-constant (9709/41/M/J/15 Q6)

Two particles $A$ and $B$ start to move at the same instant from a point $O$. The particles move in the same direction along the same straight line. The acceleration of $A$ at time $t\,\text{s}$ after starting to move is $a\,\text{m}\,\text{s}^{-2}$, where $a=0.05-0.0002t$.

**a.** Find $A$'s velocity when $t=200$ and when $t=500$. **[4]**

**b.** $B$ moves with constant acceleration for the first $200\,\text{s}$ and has the same velocity as $A$ when $t=200$. $B$ moves with constant retardation from $t=200$ to $t=500$ and has the same velocity as $A$ when $t=500$. Find the distance between $A$ and $B$ when $t=500$. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q6 June 2015*

**Workflow**
1. $v_A=0.05t-0.0001t^2$; $s_A=0.025t^2-\tfrac{0.0001}3t^3$.
2. $B$: triangle-shaped $v$–$t$ graph with peak $6$ at $t=200$ — area.

<details>
<summary>Worked solution</summary>

**a.** $v(200)=10-4=6\,\text{m}\,\text{s}^{-1}$; $v(500)=25-25=0$.

**b.** $s_B=\tfrac12(500)(6)=1500\,\text{m}$; $s_A(500)=6250-4166.7=2083.3\,\text{m}$. Distance apart $\approx583\,\text{m}$.

</details>

### Sample Q11 — Vehicle: two velocity models (9709/42/M/J/10 Q7)

A vehicle is moving in a straight line. The velocity $v\,\text{m}\,\text{s}^{-1}$ at time $t\,\text{s}$ after the vehicle starts is given by $v=A(t-0.05t^2)$ for $0\le t\le15$ and $v=\dfrac B{t^2}$ for $t\ge15$, where $A$ and $B$ are constants. The distance travelled by the vehicle between $t=0$ and $t=15$ is $225\,\text{m}$.

**a.** Find the value of $A$ and show that $B=3375$. **[5]**

**b.** Find an expression in terms of $t$ for the total distance travelled by the vehicle when $t\ge15$. **[3]**

**c.** Find the speed of the vehicle when it has travelled a total distance of $315\,\text{m}$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q7 June 2010*

**Workflow**
1. $\int_0^{15}v\,dt=225$ → $A$. Continuity at $t=15$ → $B$.
2. $s=225+\int_{15}^tBt^{-2}\,dt$.
3. Solve $s=315$ for $t$, then $v=B/t^2$.

<details>
<summary>Worked solution</summary>

**a.** $A\left[\tfrac{t^2}2-\tfrac{0.05t^3}3\right]_0^{15}=56.25A=225 \Rightarrow A=4$. $v(15)=4(15-11.25)=15=\dfrac B{225} \Rightarrow B=3375$. ✓

**b.** $s=225+3375\left(\tfrac1{15}-\tfrac1t\right)=450-\dfrac{3375}t$.

**c.** $450-\dfrac{3375}t=315 \Rightarrow t=25$; $v=\dfrac{3375}{625}=5.4\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q12 — Two walkers from $A$ to $C$ *(Problem solving, Proof)*

Two walkers, $P$ and $Q$, travel along a straight track $ABC$. Both walkers start from point $A$ at time $t=0\,\text{s}$ and pass through point $B$ at time $t=10\,\text{s}$. They both finish at point $C$. $P$ starts from point $A$ with speed $2\,\text{m}\,\text{s}^{-1}$ and accelerates with constant acceleration $0.1\,\text{m}\,\text{s}^{-2}$ until reaching point $B$.

**a.** Show that the distance from $A$ to $B$ is $25\,\text{m}$. **[3]**

**b.** $Q$ starts from point $A$ and moves with speed $v_1\,\text{m}\,\text{s}^{-1}$, given by $v_1=0.003t^2+0.06t+k$. When $Q$ passes through point $B$ both walkers have the same speed. Find the speed of $P$ on reaching point $B$. **[2]**

**c.** Find the value of the constant $k$. **[3]**

**d.** $P$ moves from point $B$ to point $C$ with speed $v_2\,\text{m}\,\text{s}^{-1}$, given by $v_2=4-0.1t$, and comes to rest as $C$ is reached. Show that the distance from $A$ to $C$ is $70\,\text{m}$. **[4]**

**e.** $Q$ moves from point $B$ to point $C$ with speed $v_3\,\text{m}\,\text{s}^{-1}$, given by $v_3=0.4t-0.01t^2$. Show that $Q$ reaches point $C$ first. **[3]**

**Workflow**
1. (a)(b) SUVAT for $P$.
2. (c) $v_1(10)=3$.
3. (d) $v_2=0$ at $t=40$; $\int_{10}^{40}v_2\,dt$.
4. (e) Find when $\int_{10}^Tv_3\,dt=45$ and compare $T$ with $40$.

<details>
<summary>Worked solution</summary>

**a.** $s=2(10)+\tfrac12(0.1)(100)=25\,\text{m}$. ✓

**b.** $v=2+0.1(10)=3\,\text{m}\,\text{s}^{-1}$.

**c.** $0.3+0.6+k=3 \Rightarrow k=2.1$. (Check: $\int_0^{10}v_1\,dt=1+3+21=25$ ✓.)

**d.** $\int_{10}^{40}(4-0.1t)\,dt=\left[4t-0.05t^2\right]_{10}^{40}=80-35=45$; $AC=25+45=70\,\text{m}$. ✓

**e.** $\int_{10}^T(0.4t-0.01t^2)\,dt=45 \Rightarrow 0.2T^2-\tfrac{T^3}{300}=61.67 \Rightarrow T\approx22.1\,\text{s}<40\,\text{s}$, so $Q$ reaches $C$ first. ✓

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days** and **+7 days**. Each time, re-do Q3, Q5, Q6 and Q8 cold, without looking at the solutions. They cover:

- Finding the maximum velocity.
- Splitting an integral where the velocity changes sign.
- The reverse chain rule.
- The full total-distance question.

These are often the hardest questions on Paper 4.

## Further reading / real past-paper practice

- [Examplicity — Kinematics of motion in a straight line (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/kinematics-of-motion-in-a-straight-line) — diagram-led summary of the calculus sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 6 of 9 in Mechanics (Paper 4).** Next up: **Chapter 7 — Momentum**.
