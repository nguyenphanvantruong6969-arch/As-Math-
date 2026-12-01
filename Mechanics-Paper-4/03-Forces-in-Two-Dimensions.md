# Chapter 3 — Forces in two dimensions

**Paper:** Mechanics (9709/4) · **Coursebook chapter 3** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.1 Forces and equilibrium — identifying forces, the vector nature of force, components/resultants, and equilibrium of a particle. *(Friction specifically — limiting friction, $F\leq\mu R$, and rough inclined planes — is [Chapter 4](04-Friction.md).)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.1) | Covered in |
|---|---|
| Identify the forces acting; force diagrams | Step 1 |
| Vector nature of force; components and resultants | Step 1 |
| Equilibrium: vector sum zero / sum of components in any direction zero | Step 2 |
| Smooth inclined plane: equilibrium and motion | Steps 4–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Split (resolve) a force $F$ at angle $\theta$ to an axis | Part along the axis $=F\cos\theta$. Part at right angles to it $=F\sin\theta$. |
| Resultant of several forces | Add the $x$-parts to get $X$ and the $y$-parts to get $Y$. Size $R=\sqrt{X^2+Y^2}$. Angle $=\arctan\!\left(\dfrac YX\right)$. |
| Equilibrium | The forces add to zero in **each** of two perpendicular directions: $\Sigma F_x=0$ and $\Sigma F_y=0$. |
| Smooth slope, held by a string parallel to the slope | $T=W\sin\theta$ and $R=W\cos\theta$ |
| Smooth slope, sliding freely | $a=g\sin\theta$ (the mass cancels) |
| Smooth slope, force $P$ pushing up the slope | $P-W\sin\theta=ma$ |
| Horizontal force $P$ on a slope of angle $\theta$ | Part along the slope $=P\cos\theta$. Part into the slope $=P\sin\theta$. |

---

## Why this matters

In [Chapter 2](02-Force-and-Motion-in-One-Dimension.md) every force acted along one line. Now forces can act at **any** angle. The key skill is **resolving**: splitting each force into two parts at right angles. You will use it in every chapter that follows.

**Links to other chapters:**
- **Chapter 2:** Newton's laws are unchanged. Only the geometry is new.
- **Chapter 4:** friction problems use exactly the same resolving, plus the friction rule $F\leq\mu R$.
- **Pure Mathematics 1 (Trigonometry):** $F\cos\theta$, $F\sin\theta$, Pythagoras and $\arctan$ are the same skills you use there.

---

## Concept breakdown — smallest step first

### Step 1 — Force as a vector: components and resultants

First, draw a **force diagram** showing every force: weight, normal reaction, tension and any pushes or pulls.

A force is a vector, so you can split it into two parts at right angles. These parts are called **components**, and splitting a force is called **resolving** it. For a force $F$ at angle $\theta$ to your chosen axis:
$$\text{part along the axis}=F\cos\theta \qquad\qquad \text{part at right angles to the axis}=F\sin\theta$$
Tip: the side next to the angle gets $\cos$.

To combine several forces into one **resultant** force:
1. Add all the parts along the axis. Call the total $X$.
2. Add all the parts at right angles. Call the total $Y$.
3. Then
$$\text{size}=\sqrt{X^2+Y^2} \qquad\qquad \text{angle from the axis}=\arctan\!\left(\frac YX\right)$$
You must calculate. A scale drawing gets no marks on this paper.

<figure class="graph" id="fig-m3-resolve">
<svg viewBox="0 0 520 450" width="100%" role="img" aria-label="A force of 50 N at an angle theta above the horizontal, drawn to a scale of 10 N per unit as an arrow from the origin to (4, 3), with its horizontal component of 40 N along the x-axis and its vertical component of 30 N up from the end of that.">
<g class="panel" data-frame="-1 6 -1 5 50 40 420 360">
<path class="axis" d="M50 340H470"/>
<path class="axis" d="M110 400V40"/>
<path class="axis-head" d="M477 340L467 335.5L467 344.5Z"/>
<path class="axis-head" d="M110 33L105.5 43L114.5 43Z"/>
<text class="label label-sm" x="474" y="360" text-anchor="end">x</text>
<text class="label label-sm" x="120" y="44">y</text>
<text class="tick-num" x="102" y="357" text-anchor="end">0</text>
<path class="curve-2" data-fn="circ:0,0,0.64" d="M158 340L158 339.7L158 339.5L158 339.2L158 339L158 338.7L158 338.5L158 338.2L158 337.9L157.9 337.7L157.9 337.4L157.9 337.2L157.9 336.9L157.9 336.7L157.9 336.4L157.8 336.1L157.8 335.9L157.8 335.6L157.8 335.4L157.8 335.1L157.7 334.9L157.7 334.6L157.7 334.4L157.6 334.1L157.6 333.8L157.6 333.6L157.5 333.3L157.5 333.1L157.5 332.8L157.4 332.6L157.4 332.3L157.3 332.1L157.3 331.8L157.3 331.6L157.2 331.3L157.2 331L157.1 330.8L157.1 330.5L157 330.3L157 330L156.9 329.8L156.8 329.5L156.8 329.3L156.7 329L156.7 328.8L156.6 328.5L156.5 328.3L156.5 328L156.4 327.8L156.4 327.5L156.3 327.3L156.2 327L156.1 326.8L156.1 326.5L156 326.3L155.9 326L155.9 325.8L155.8 325.6L155.7 325.3L155.6 325.1L155.5 324.8L155.5 324.6L155.4 324.3L155.3 324.1L155.2 323.8L155.1 323.6L155 323.4L154.9 323.1L154.8 322.9L154.8 322.6L154.7 322.4L154.6 322.2L154.5 321.9L154.4 321.7L154.3 321.4L154.2 321.2L154.1 321L154 320.7L153.9 320.5L153.8 320.3L153.7 320L153.5 319.8L153.4 319.6L153.3 319.3L153.2 319.1L153.1 318.9L153 318.6L152.9 318.4L152.8 318.2L152.6 318L152.5 317.7L152.4 317.5L152.3 317.3L152.2 317L152 316.8L151.9 316.6L151.8 316.4L151.7 316.1L151.5 315.9L151.4 315.7L151.3 315.5L151.1 315.3L151 315L150.9 314.8L150.7 314.6L150.6 314.4L150.5 314.2L150.3 313.9L150.2 313.7L150 313.5L149.9 313.3L149.7 313.1L149.6 312.9L149.5 312.7L149.3 312.5L149.2 312.2L149 312L148.9 311.8L148.7 311.6L148.6 311.4L148.4 311.2"/>
<path class="guide-arrow" d="M110 340L350 160"/>
<path class="guide-arrow-head" d="M350 160L345.5 167.8L341.3 162.2Z"/>
<path class="guide-arrow" d="M110 340L350 340"/>
<path class="guide-arrow-head" d="M350 340L341.7 343.5L341.7 336.5Z"/>
<path class="guide-arrow" d="M350 340L350 160"/>
<path class="guide-arrow-head" d="M350 160L353.5 168.3L346.5 168.3Z"/>
<circle class="point-key" data-id="O" cx="110" cy="340" r="4.6"/>
<text class="label label-sm label-work" x="222" y="246" text-anchor="end">F = 50 N</text>
<text class="label label-sm" x="230" y="360" text-anchor="middle">F cos θ = 40 N</text>
<text class="label label-sm" x="358" y="254" text-anchor="start">F sin θ = 30 N</text>
<text class="label label-sm" x="162" y="322" text-anchor="start">θ</text>
<text class="label label-sm" x="260" y="426" text-anchor="middle">scale: 10 N per unit; tan θ = 3/4</text>
</g>
</svg>
<figcaption><strong>Resolve a force into two perpendicular parts.</strong> Along the angle: F cos θ is the part next to θ, F sin θ the part opposite it. With F = 50 and tan θ = 3/4 (cos θ = 0.8, sin θ = 0.6): components 40 N and 30 N. The two parts together are exactly the original force (40² + 30² = 50²).</figcaption>
</figure>

<figure class="graph graph--wide" id="fig-m3-resultant">
<svg viewBox="0 0 740 390" width="100%" role="img" aria-label="Left: forces of 30 N along the x-axis and 40 N along the y-axis, with a completed rectangle and the 50 N resultant along its diagonal. Right: forces of 3 N and 5 N at an angle of 60 degrees, with a completed parallelogram and the 7 N resultant along its diagonal.">
<g class="panel" data-frame="-1 5 -1 5 30 56 270 270">
<text class="panel-title" x="165" y="44" text-anchor="middle">at right angles</text>
<path class="guide" d="M210 281L210 101"/>
<path class="guide" d="M75 101L210 101"/>
<path class="guide-arrow" d="M75 281L210 281"/>
<path class="guide-arrow-head" d="M210 281L201.7 284.5L201.7 277.5Z"/>
<path class="guide-arrow" d="M75 281L75 101"/>
<path class="guide-arrow-head" d="M75 101L78.5 109.3L71.5 109.3Z"/>
<path class="guide-arrow" d="M75 281L210 101"/>
<path class="guide-arrow-head" d="M210 101L207.8 109.7L202.2 105.5Z"/>
<text class="label label-sm" x="142.5" y="299" text-anchor="middle">30 N</text>
<text class="label label-sm" x="67" y="195" text-anchor="end">40 N</text>
<text class="label label-sm label-work" x="150.5" y="209" text-anchor="start">R = 50 N</text>
<text class="label label-sm label-work" x="165" y="350" text-anchor="middle">R² = 30² + 40²,  tan α = 4/3</text>
</g>
<g class="panel" data-frame="-1 7 -1 5 340 56 360 270">
<text class="panel-title" x="520" y="44" text-anchor="middle">at a general angle</text>
<path class="guide" d="M520 281L632.5 86.1"/>
<path class="guide" d="M497.5 86.1L632.5 86.1"/>
<path class="guide-arrow" d="M385 281L520 281"/>
<path class="guide-arrow-head" d="M520 281L511.7 284.5L511.7 277.5Z"/>
<path class="guide-arrow" d="M385 281L497.5 86.1"/>
<path class="guide-arrow-head" d="M497.5 86.1L496.4 95.1L490.3 91.6Z"/>
<path class="guide-arrow" d="M385 281L632.5 86.1"/>
<path class="guide-arrow-head" d="M632.5 86.1L628.2 94L623.8 88.5Z"/>
<text class="label label-sm" x="452.5" y="299" text-anchor="middle">3 N</text>
<text class="label label-sm" x="435.2" y="183.6" text-anchor="end">5 N</text>
<text class="label label-sm label-work" x="514.8" y="197.6" text-anchor="start">R = 7 N</text>
<text class="label label-sm" x="403" y="267.5" text-anchor="start">60°</text>
<text class="label label-sm label-work" x="520" y="350" text-anchor="middle">R² = 3² + 5² + 2·3·5·cos 60° = 49</text>
</g>
</svg>
<figcaption><strong>The resultant is the diagonal of the parallelogram of the two forces.</strong> At right angles: R = √(30² + 40²) = 50 N, at angle α to the 30 N force with tan α = 40/30. In general R² = P² + Q² + 2PQ cos φ for the angle φ between the two forces: 9 + 25 + 15 = 49, so R = 7 N.</figcaption>
</figure>

### Step 2 — Equilibrium of a particle

A particle is **in equilibrium** when the resultant force on it is **zero**. It is then at rest or moving at constant velocity.

To use this, pick two directions at right angles. Resolve every force in each direction and set each total to zero:
$$\Sigma F_x=0 \qquad\qquad \Sigma F_y=0$$
This gives two equations, so you can find up to two unknowns.

<figure class="graph graph--wide" id="fig-m3-suspended">
<svg viewBox="0 0 740 440" width="100%" role="img" aria-label="Left: three forces on the knot where a 60 N weight is hung from two strings, one at 30 degrees to the horizontal on the left (tension 30 N) and one at 60 degrees on the right (tension 30 root 3 N). Right: the same three forces placed head to tail, forming a closed right-angled triangle, which shows they are in equilibrium.">
<g class="panel" data-frame="-4 4 -7 6 40 56 208 338">
<text class="panel-title" x="144" y="44" text-anchor="middle">forces on the knot</text>
<path class="guide-arrow" d="M144 212L144 368"/>
<path class="guide-arrow-head" d="M144 368L140.5 359.7L147.5 359.7Z"/>
<path class="guide-arrow" d="M144 212L76.5 173"/>
<path class="guide-arrow-head" d="M76.5 173L85.4 174.1L81.9 180.2Z"/>
<path class="guide-arrow" d="M144 212L211.5 95"/>
<path class="guide-arrow-head" d="M211.5 95L210.4 103.9L204.4 100.4Z"/>
<circle class="point-key" data-id="knot" cx="144" cy="212" r="4.6"/>
<text class="label label-sm" x="152" y="372" text-anchor="start">W = 60 N</text>
<text class="label label-sm" x="70.5" y="167" text-anchor="end">T₁ = 30 N</text>
<text class="label label-sm" x="217.5" y="89" text-anchor="start">T₂ = 30√3 N</text>
<text class="label label-sm" x="144" y="418" text-anchor="middle">scale: 10 N per unit</text>
</g>
<g class="panel" data-frame="-3 5 -7 1 380 56 208 208">
<text class="panel-title" x="484" y="44" text-anchor="middle">triangle of forces</text>
<path class="guide-arrow" d="M458 82L458 238"/>
<path class="guide-arrow-head" d="M458 238L454.5 229.7L461.5 229.7Z"/>
<path class="guide-arrow" d="M458 238L525.5 121"/>
<path class="guide-arrow-head" d="M525.5 121L524.4 129.9L518.4 126.4Z"/>
<path class="guide-arrow" d="M525.5 121L458 82"/>
<path class="guide-arrow-head" d="M458 82L466.9 83.1L463.4 89.2Z"/>
<text class="label label-sm" x="450" y="164" text-anchor="end">W</text>
<text class="label label-sm" x="497.8" y="210.2" text-anchor="start">T₂</text>
<text class="label label-sm" x="498.4" y="105.5" text-anchor="start">T₁</text>
<text class="label label-sm label-work" x="484" y="288" text-anchor="middle">closed triangle: W + T₂ + T₁ = 0</text>
</g>
</svg>
<figcaption><strong>Equilibrium: resolve twice, or close the triangle.</strong> Horizontal: T₁ cos 30° = T₂ cos 60°. Vertical: T₁ sin 30° + T₂ sin 60° = 60. So T₂ = √3 T₁ and 2T₁ = 60: T₁ = 30 N, T₂ = 30√3 ≈ 52 N. Placed head to tail the three forces close into a 30°–60°–90° triangle with hypotenuse W.</figcaption>
</figure>

### Step 3 — Contact force: the normal reaction (smooth surfaces)

When a particle touches a surface, the surface pushes back on it. This push is the **normal reaction** $R$. It acts at right angles to the surface, and it always pushes, never pulls.

In this chapter every surface is **smooth**, which means there is no friction. Rough surfaces and friction are in [Chapter 4](04-Friction.md).

<figure class="graph graph--wide" id="fig-m3-angled-pull">
<svg viewBox="0 0 740 490" width="100%" role="img" aria-label="Two diagrams of a 10 kg block on smooth ground, to a scale of 10 N per unit. Left: pulled upwards at an angle by 50 N, so part of the pull lifts the block and the normal reaction falls to 70 N. Right: pushed downwards at an angle by 50 N, so the normal reaction rises to 130 N.">
<g class="panel" data-frame="-7 7 -11 14 40 56 210 375">
<text class="panel-title" x="145" y="44" text-anchor="middle">pull at an angle above the horizontal</text>
<path class="dim" d="M130 273.5L160 273.5"/>
<path class="dim" d="M160 273.5L160 258.5"/>
<path class="dim" d="M160 258.5L130 258.5"/>
<path class="dim" d="M130 258.5L130 273.5"/>
<path class="guide-arrow" d="M160 266L220 221"/>
<path class="guide-arrow-head" d="M220 221L215.5 228.8L211.3 223.2Z"/>
<path class="guide-arrow" d="M145 258.5L145 153.5"/>
<path class="guide-arrow-head" d="M145 153.5L148.5 161.8L141.5 161.8Z"/>
<path class="guide-arrow" d="M145 273.5L145 423.5"/>
<path class="guide-arrow-head" d="M145 423.5L141.5 415.2L148.5 415.2Z"/>
<path class="guide" d="M220 221L220 266"/>
<text class="label label-sm label-work" x="216" y="213" text-anchor="end">P = 50 N</text>
<text class="label label-sm" x="153" y="157.5" text-anchor="start">R = 70 N</text>
<text class="label label-sm" x="153" y="427.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm label-work" x="145" y="453" text-anchor="middle">R + 30 = 100, so R = 70 N</text>
</g>
<g class="panel" data-frame="-7 7 -11 14 400 56 210 375">
<text class="panel-title" x="505" y="44" text-anchor="middle">push at an angle below the horizontal</text>
<path class="dim" d="M490 273.5L520 273.5"/>
<path class="dim" d="M520 273.5L520 258.5"/>
<path class="dim" d="M520 258.5L490 258.5"/>
<path class="dim" d="M490 258.5L490 273.5"/>
<path class="guide-arrow" d="M430 213.5L490 258.5"/>
<path class="guide-arrow-head" d="M490 258.5L481.3 256.3L485.5 250.7Z"/>
<path class="guide-arrow" d="M505 258.5L505 63.5"/>
<path class="guide-arrow-head" d="M505 63.5L508.5 71.8L501.5 71.8Z"/>
<path class="guide-arrow" d="M505 273.5L505 423.5"/>
<path class="guide-arrow-head" d="M505 423.5L501.5 415.2L508.5 415.2Z"/>
<text class="label label-sm label-work" x="430" y="205.5" text-anchor="start">P = 50 N</text>
<text class="label label-sm" x="513" y="67.5" text-anchor="start">R = 130 N</text>
<text class="label label-sm" x="513" y="427.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm label-work" x="505" y="453" text-anchor="middle">R = 100 + 30 = 130 N</text>
</g>
</svg>
<figcaption><strong>An angled pull or push changes the normal reaction.</strong> Pull with tan θ = 3/4: vertical balance R + 50 sin θ = 100 gives R = 70 N; the block accelerates at 50 cos θ/10 = 4 m s⁻². Push: R = 100 + 30 = 130 N. The weight is the same; only the vertical part of the applied force changes R.</figcaption>
</figure>

### Step 4 — Smooth inclined planes: equilibrium

On a slope, resolve in two directions:
- **at right angles to the slope**, to find $R$;
- **along the slope**, for equilibrium or for $F=ma$.

The weight $W$ splits into $W\sin\theta$ down the slope and $W\cos\theta$ into the slope. So for a particle held still by a string **parallel to the slope**:
$$R=W\cos\theta \qquad\qquad T=W\sin\theta$$
If the holding force is **not** parallel to the slope (for example it is horizontal), split that force into its two parts as well before writing the equations (Example 8).

<figure class="graph" id="fig-m3-incline-eq">
<svg viewBox="0 0 460 420" width="100%" role="img" aria-label="A block on a smooth slope rising to the right, held in place by a string up the slope. Three arrows from the block: the weight 100 N straight down, the normal reaction 80 N at right angles to the slope, and the tension 60 N up the slope.">
<g class="panel" data-frame="-1 11 -2 9 50 40 360 330">
<path class="axis" d="M50 310H410"/>
<path class="axis" d="M80 370V40"/>
<path class="axis-head" d="M417 310L407 305.5L407 314.5Z"/>
<path class="axis-head" d="M80 33L75.5 43L84.5 43Z"/>
<text class="label label-sm" x="414" y="330" text-anchor="end">x</text>
<text class="label label-sm" x="90" y="44">y</text>
<text class="tick-num" x="72" y="327" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M80 310L81.2 309.1L82.5 308.1L83.8 307.2L85 306.2L86.2 305.3L87.5 304.4L88.8 303.4L90 302.5L91.2 301.6L92.5 300.6L93.8 299.7L95 298.8L96.2 297.8L97.5 296.9L98.8 295.9L100 295L101.2 294.1L102.5 293.1L103.8 292.2L105 291.2L106.2 290.3L107.5 289.4L108.8 288.4L110 287.5L111.3 286.6L112.5 285.6L113.8 284.7L115 283.8L116.2 282.8L117.5 281.9L118.8 280.9L120 280L121.2 279.1L122.5 278.1L123.7 277.2L125 276.2L126.3 275.3L127.5 274.4L128.8 273.4L130 272.5L131.2 271.6L132.5 270.6L133.8 269.7L135 268.8L136.2 267.8L137.5 266.9L138.8 265.9L140 265L141.2 264.1L142.5 263.1L143.8 262.2L145 261.2L146.2 260.3L147.5 259.4L148.8 258.4L150 257.5L151.2 256.6L152.5 255.6L153.8 254.7L155 253.8L156.2 252.8L157.5 251.9L158.8 250.9L160 250L161.2 249.1L162.5 248.1L163.8 247.2L165 246.2L166.2 245.3L167.5 244.4L168.8 243.4L170 242.5L171.2 241.6L172.5 240.6L173.8 239.7L175 238.8L176.2 237.8L177.5 236.9L178.7 235.9L180 235L181.2 234.1L182.5 233.1L183.8 232.2L185 231.2L186.2 230.3L187.5 229.4L188.8 228.4L190 227.5L191.3 226.6L192.5 225.6L193.8 224.7L195 223.7L196.2 222.8L197.5 221.9L198.8 220.9L200 220L201.2 219.1L202.5 218.1L203.8 217.2L205 216.2L206.2 215.3L207.5 214.4L208.8 213.4L210 212.5L211.2 211.6L212.5 210.6L213.8 209.7L215 208.8L216.2 207.8L217.5 206.9L218.8 205.9L220 205L221.2 204.1L222.5 203.1L223.8 202.2L225 201.2L226.2 200.3L227.5 199.4L228.7 198.4L230 197.5L231.2 196.6L232.5 195.6L233.8 194.7L235 193.8L236.2 192.8L237.5 191.9L238.8 190.9L240 190L241.2 189.1L242.5 188.1L243.8 187.2L245 186.2L246.3 185.3L247.5 184.4L248.8 183.4L250 182.5L251.2 181.6L252.5 180.6L253.8 179.7L255 178.8L256.2 177.8L257.5 176.9L258.8 175.9L260 175L261.2 174.1L262.5 173.1L263.8 172.2L265 171.2L266.2 170.3L267.5 169.4L268.8 168.4L270 167.5L271.2 166.6L272.5 165.6L273.8 164.7L275 163.8L276.2 162.8L277.5 161.9L278.8 160.9L280 160L281.2 159.1L282.5 158.1L283.8 157.2L285 156.2L286.2 155.3L287.5 154.4L288.8 153.4L290 152.5L291.2 151.6L292.5 150.6L293.8 149.7L295 148.8L296.2 147.8L297.5 146.9L298.8 145.9L300 145L301.2 144.1L302.5 143.1L303.8 142.2L305 141.2L306.3 140.3L307.5 139.4L308.8 138.4L310 137.5L311.2 136.6L312.5 135.6L313.8 134.7L315 133.8L316.2 132.8L317.5 131.9L318.7 130.9L320 130L321.2 129.1L322.5 128.1L323.8 127.2L325 126.2L326.2 125.3L327.5 124.4L328.7 123.4L330 122.5L331.2 121.6L332.5 120.6L333.8 119.7L335 118.8L336.2 117.8L337.5 116.9L338.8 115.9L340 115L341.2 114.1L342.5 113.1L343.8 112.2L345 111.2L346.2 110.3L347.5 109.4L348.8 108.4L350 107.5L351.2 106.6L352.5 105.6L353.8 104.7L355 103.8L356.3 102.8L357.5 101.9L358.8 100.9L360 100L361.2 99.1L362.5 98.1L363.8 97.2L365 96.2L366.2 95.3L367.5 94.4L368.8 93.4L370 92.5L371.2 91.6L372.5 90.6L373.7 89.7L375 88.8L376.2 87.8L377.5 86.9L378.8 85.9L380 85"/>
<path class="guide" d="M380 85L380 310"/>
<path class="guide" d="M80 310L380 310"/>
<path class="guide-arrow" d="M230 197.5L230 347.5"/>
<path class="guide-arrow-head" d="M230 347.5L226.5 339.2L233.5 339.2Z"/>
<path class="guide-arrow" d="M230 197.5L158 101.5"/>
<path class="guide-arrow-head" d="M158 101.5L165.8 106L160.2 110.2Z"/>
<path class="guide-arrow" d="M230 197.5L302 143.5"/>
<path class="guide-arrow-head" d="M302 143.5L297.5 151.3L293.3 145.7Z"/>
<circle class="point-key" data-id="block" cx="230" cy="197.5" r="4.6"/>
<text class="label label-sm" x="238" y="351.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm" x="152" y="97.5" text-anchor="end">R = 80 N</text>
<text class="label label-sm" x="316" y="141.5" text-anchor="start">T = 60 N</text>
<text class="label label-sm" x="128" y="301" text-anchor="start">θ</text>
<text class="label label-sm" x="230" y="394" text-anchor="middle">scale 20 N per unit;  sin θ = 0.6, cos θ = 0.8</text>
</g>
</svg>
<figcaption><strong>Resolve along and across the slope.</strong> Across: R = W cos θ = 100 × 0.8 = 80 N. Along: T = W sin θ = 100 × 0.6 = 60 N. The weight splits into W sin θ down the slope and W cos θ into it, so these two equations come straight from balancing those parts.</figcaption>
</figure>

### Step 5 — Smooth inclined planes: motion

If nothing holds the particle, the part of its weight along the slope, $mg\sin\theta$, makes it accelerate down the slope:
$$mg\sin\theta=ma \quad\text{so}\quad a=g\sin\theta$$
The mass cancels, so every particle slides down a smooth slope with the same acceleration. If another force $P$ also acts along the slope, include it in the resultant before dividing by $m$ (Example 9).

<figure class="graph" id="fig-m3-incline-motion">
<svg viewBox="0 0 460 420" width="100%" role="img" aria-label="The same smooth slope with nothing holding the block. The weight arrow of 100 N is shown with its two parts: 60 N along the slope downwards and 80 N into the slope, which is balanced by the 80 N normal reaction out of the slope.">
<g class="panel" data-frame="-1 11 -2 9 50 40 360 330">
<path class="axis" d="M50 310H410"/>
<path class="axis" d="M80 370V40"/>
<path class="axis-head" d="M417 310L407 305.5L407 314.5Z"/>
<path class="axis-head" d="M80 33L75.5 43L84.5 43Z"/>
<text class="label label-sm" x="414" y="330" text-anchor="end">x</text>
<text class="label label-sm" x="90" y="44">y</text>
<text class="tick-num" x="72" y="327" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M80 310L81.2 309.1L82.5 308.1L83.8 307.2L85 306.2L86.2 305.3L87.5 304.4L88.8 303.4L90 302.5L91.2 301.6L92.5 300.6L93.8 299.7L95 298.8L96.2 297.8L97.5 296.9L98.8 295.9L100 295L101.2 294.1L102.5 293.1L103.8 292.2L105 291.2L106.2 290.3L107.5 289.4L108.8 288.4L110 287.5L111.3 286.6L112.5 285.6L113.8 284.7L115 283.8L116.2 282.8L117.5 281.9L118.8 280.9L120 280L121.2 279.1L122.5 278.1L123.7 277.2L125 276.2L126.3 275.3L127.5 274.4L128.8 273.4L130 272.5L131.2 271.6L132.5 270.6L133.8 269.7L135 268.8L136.2 267.8L137.5 266.9L138.8 265.9L140 265L141.2 264.1L142.5 263.1L143.8 262.2L145 261.2L146.2 260.3L147.5 259.4L148.8 258.4L150 257.5L151.2 256.6L152.5 255.6L153.8 254.7L155 253.8L156.2 252.8L157.5 251.9L158.8 250.9L160 250L161.2 249.1L162.5 248.1L163.8 247.2L165 246.2L166.2 245.3L167.5 244.4L168.8 243.4L170 242.5L171.2 241.6L172.5 240.6L173.8 239.7L175 238.8L176.2 237.8L177.5 236.9L178.7 235.9L180 235L181.2 234.1L182.5 233.1L183.8 232.2L185 231.2L186.2 230.3L187.5 229.4L188.8 228.4L190 227.5L191.3 226.6L192.5 225.6L193.8 224.7L195 223.7L196.2 222.8L197.5 221.9L198.8 220.9L200 220L201.2 219.1L202.5 218.1L203.8 217.2L205 216.2L206.2 215.3L207.5 214.4L208.8 213.4L210 212.5L211.2 211.6L212.5 210.6L213.8 209.7L215 208.8L216.2 207.8L217.5 206.9L218.8 205.9L220 205L221.2 204.1L222.5 203.1L223.8 202.2L225 201.2L226.2 200.3L227.5 199.4L228.7 198.4L230 197.5L231.2 196.6L232.5 195.6L233.8 194.7L235 193.8L236.2 192.8L237.5 191.9L238.8 190.9L240 190L241.2 189.1L242.5 188.1L243.8 187.2L245 186.2L246.3 185.3L247.5 184.4L248.8 183.4L250 182.5L251.2 181.6L252.5 180.6L253.8 179.7L255 178.8L256.2 177.8L257.5 176.9L258.8 175.9L260 175L261.2 174.1L262.5 173.1L263.8 172.2L265 171.2L266.2 170.3L267.5 169.4L268.8 168.4L270 167.5L271.2 166.6L272.5 165.6L273.8 164.7L275 163.8L276.2 162.8L277.5 161.9L278.8 160.9L280 160L281.2 159.1L282.5 158.1L283.8 157.2L285 156.2L286.2 155.3L287.5 154.4L288.8 153.4L290 152.5L291.2 151.6L292.5 150.6L293.8 149.7L295 148.8L296.2 147.8L297.5 146.9L298.8 145.9L300 145L301.2 144.1L302.5 143.1L303.8 142.2L305 141.2L306.3 140.3L307.5 139.4L308.8 138.4L310 137.5L311.2 136.6L312.5 135.6L313.8 134.7L315 133.8L316.2 132.8L317.5 131.9L318.7 130.9L320 130L321.2 129.1L322.5 128.1L323.8 127.2L325 126.2L326.2 125.3L327.5 124.4L328.7 123.4L330 122.5L331.2 121.6L332.5 120.6L333.8 119.7L335 118.8L336.2 117.8L337.5 116.9L338.8 115.9L340 115L341.2 114.1L342.5 113.1L343.8 112.2L345 111.2L346.2 110.3L347.5 109.4L348.8 108.4L350 107.5L351.2 106.6L352.5 105.6L353.8 104.7L355 103.8L356.3 102.8L357.5 101.9L358.8 100.9L360 100L361.2 99.1L362.5 98.1L363.8 97.2L365 96.2L366.2 95.3L367.5 94.4L368.8 93.4L370 92.5L371.2 91.6L372.5 90.6L373.7 89.7L375 88.8L376.2 87.8L377.5 86.9L378.8 85.9L380 85"/>
<path class="guide" d="M380 85L380 310"/>
<path class="guide" d="M80 310L380 310"/>
<path class="guide-arrow" d="M230 197.5L230 347.5"/>
<path class="guide-arrow-head" d="M230 347.5L226.5 339.2L233.5 339.2Z"/>
<path class="guide-arrow" d="M230 197.5L158 251.5"/>
<path class="guide-arrow-head" d="M158 251.5L162.5 243.7L166.7 249.3Z"/>
<path class="guide-arrow" d="M230 197.5L302 293.5"/>
<path class="guide-arrow-head" d="M302 293.5L294.2 289L299.8 284.8Z"/>
<path class="guide-arrow" d="M230 197.5L158 101.5"/>
<path class="guide-arrow-head" d="M158 101.5L165.8 106L160.2 110.2Z"/>
<circle class="point-key" data-id="block" cx="230" cy="197.5" r="4.6"/>
<text class="label label-sm" x="238" y="351.5" text-anchor="start">W = 100 N</text>
<text class="label label-sm label-work" x="152" y="275.5" text-anchor="end">W sin θ = 60 N</text>
<text class="label label-sm" x="310" y="297.5" text-anchor="start">W cos θ = 80 N</text>
<text class="label label-sm" x="152" y="97.5" text-anchor="end">R = 80 N</text>
<text class="label label-sm label-work" x="230" y="394" text-anchor="middle">60 = 10a, so a = 6 m s⁻² down the slope</text>
</g>
</svg>
<figcaption><strong>Unbalanced part of the weight: W sin θ.</strong> Across the slope the 80 N parts cancel (R = W cos θ). Along it the only force is W sin θ = 60 N, so 60 = 10a and a = g sin θ = 6 m s⁻² down the slope. The mass cancels, so every block slides at the same rate.</figcaption>
</figure>

**A closed triangle of forces.** Three forces in equilibrium, placed head to tail, return to the starting point and form a closed triangle. If it is a right-angled or 30°–60°–90° triangle you can read the unknown sides straight from it; otherwise use the sine or cosine rule. For a horizontal push $P$ holding weight $W$ on a smooth slope, the triangle has $W$ vertical and $P$ horizontal, so $P=W\tan\theta$ and $R=\dfrac{W}{\cos\theta}$.

**Resultant with a prescribed component.** Sometimes the question says what the resultant must look like and asks for a force. Example: forces of $8$ N along the $x$-axis and $P$ N at $60^\circ$ to it have a resultant whose $x$-component is $12$ N. Then $8+P\cos60^\circ=12$, so $P=8$ N, and the $y$-component is $8\sin60^\circ=4\sqrt3$ N. Write the component equation for the stated direction first, then solve.

**Recovering a force, an angle and a mass.** A particle hangs from two strings with tensions $30$ N and $40$ N at right angles to each other. Their resultant balances the weight: $W=\sqrt{30^2+40^2}=50$ N, so the mass is $5$ kg. The $40$ N string makes angle $\theta$ with the vertical where $\cos\theta=\dfrac{40}{50}$, so $\theta\approx36.9^\circ$. The $30$ N string is then $53.1^\circ$ from the vertical (the two angles add to $90^\circ$). Check by resolving: horizontally $40\sin36.9^\circ=24=30\sin53.1^\circ$, and vertically $40\cos36.9^\circ+30\cos53.1^\circ=32+18=50$ ✓.

**A horizontal push on a smooth slope.** Resolve along and across the slope for a block of weight $W$ pushed horizontally by $P$ on a slope of angle $\theta$: along, $P\cos\theta=W\sin\theta$; across, $R=W\cos\theta+P\sin\theta$. With $W=100$, $\sin\theta=0.6$: $P=75$ N and $R=80+45=125$ N.

<figure class="graph graph--wide" id="fig-m3-horizontal-push">
<svg viewBox="0 0 740 440" width="100%" role="img" aria-label="Left: a block on the smooth slope held by a horizontal push of 75 N into the slope, with its 100 N weight and the 125 N normal reaction. Right: the same three forces head to tail form a closed right-angled triangle with sides 75, 100 and hypotenuse 125.">
<g class="panel" data-frame="-1 11 -2 10 40 56 330 330">
<text class="panel-title" x="205" y="44" text-anchor="middle">forces on the block</text>
<path class="axis" d="M40 331H370"/>
<path class="axis" d="M67.5 386V56"/>
<path class="axis-head" d="M377 331L367 326.5L367 335.5Z"/>
<path class="axis-head" d="M67.5 49L63 59L72 59Z"/>
<text class="label label-sm" x="374" y="351" text-anchor="end">x</text>
<text class="label label-sm" x="77.5" y="60">y</text>
<text class="tick-num" x="59.5" y="348" text-anchor="end">0</text>
<path class="curve" data-fn="line:0.75,0" d="M67.5 331L68.6 330.1L69.8 329.3L70.9 328.4L72.1 327.6L73.2 326.7L74.4 325.8L75.5 325L76.7 324.1L77.8 323.3L79 322.4L80.1 321.5L81.2 320.7L82.4 319.8L83.5 319L84.7 318.1L85.8 317.2L87 316.4L88.1 315.5L89.3 314.7L90.4 313.8L91.6 313L92.7 312.1L93.9 311.2L95 310.4L96.1 309.5L97.3 308.7L98.4 307.8L99.6 306.9L100.7 306.1L101.9 305.2L103 304.4L104.2 303.5L105.3 302.6L106.5 301.8L107.6 300.9L108.8 300.1L109.9 299.2L111 298.3L112.2 297.5L113.3 296.6L114.5 295.8L115.6 294.9L116.8 294L117.9 293.2L119.1 292.3L120.2 291.5L121.4 290.6L122.5 289.8L123.6 288.9L124.8 288L125.9 287.2L127.1 286.3L128.2 285.5L129.4 284.6L130.5 283.7L131.7 282.9L132.8 282L134 281.2L135.1 280.3L136.2 279.4L137.4 278.6L138.5 277.7L139.7 276.9L140.8 276L142 275.1L143.1 274.3L144.3 273.4L145.4 272.6L146.6 271.7L147.7 270.8L148.9 270L150 269.1L151.1 268.3L152.3 267.4L153.4 266.5L154.6 265.7L155.7 264.8L156.9 264L158 263.1L159.2 262.2L160.3 261.4L161.5 260.5L162.6 259.7L163.8 258.8L164.9 258L166 257.1L167.2 256.2L168.3 255.4L169.5 254.5L170.6 253.7L171.8 252.8L172.9 251.9L174.1 251.1L175.2 250.2L176.4 249.4L177.5 248.5L178.6 247.6L179.8 246.8L180.9 245.9L182.1 245.1L183.2 244.2L184.4 243.3L185.5 242.5L186.7 241.6L187.8 240.8L189 239.9L190.1 239L191.2 238.2L192.4 237.3L193.5 236.5L194.7 235.6L195.8 234.8L197 233.9L198.1 233L199.3 232.2L200.4 231.3L201.6 230.5L202.7 229.6L203.9 228.7L205 227.9L206.1 227L207.3 226.2L208.4 225.3L209.6 224.4L210.7 223.6L211.9 222.7L213 221.9L214.2 221L215.3 220.1L216.5 219.3L217.6 218.4L218.8 217.6L219.9 216.7L221 215.8L222.2 215L223.3 214.1L224.5 213.3L225.6 212.4L226.8 211.5L227.9 210.7L229.1 209.8L230.2 209L231.4 208.1L232.5 207.2L233.6 206.4L234.8 205.5L235.9 204.7L237.1 203.8L238.2 203L239.4 202.1L240.5 201.2L241.7 200.4L242.8 199.5L244 198.7L245.1 197.8L246.2 196.9L247.4 196.1L248.5 195.2L249.7 194.4L250.8 193.5L252 192.6L253.1 191.8L254.3 190.9L255.4 190.1L256.6 189.2L257.7 188.3L258.9 187.5L260 186.6L261.1 185.8L262.3 184.9L263.4 184L264.6 183.2L265.7 182.3L266.9 181.5L268 180.6L269.2 179.8L270.3 178.9L271.5 178L272.6 177.2L273.8 176.3L274.9 175.5L276 174.6L277.2 173.7L278.3 172.9L279.5 172L280.6 171.2L281.8 170.3L282.9 169.4L284.1 168.6L285.2 167.7L286.4 166.9L287.5 166L288.6 165.1L289.8 164.3L290.9 163.4L292.1 162.6L293.2 161.7L294.4 160.8L295.5 160L296.7 159.1L297.8 158.3L299 157.4L300.1 156.5L301.2 155.7L302.4 154.8L303.5 154L304.7 153.1L305.8 152.2L307 151.4L308.1 150.5L309.3 149.7L310.4 148.8L311.6 148L312.7 147.1L313.9 146.2L315 145.4L316.1 144.5L317.3 143.7L318.4 142.8L319.6 141.9L320.7 141.1L321.9 140.2L323 139.4L324.2 138.5L325.3 137.6L326.5 136.8L327.6 135.9L328.8 135.1L329.9 134.2L331 133.3L332.2 132.5L333.3 131.6L334.5 130.8L335.6 129.9L336.8 129L337.9 128.2L339.1 127.3L340.2 126.5L341.4 125.6L342.5 124.8"/>
<path class="guide" d="M342.5 124.8L342.5 331"/>
<path class="guide" d="M67.5 331L342.5 331"/>
<path class="guide-arrow" d="M205 227.9L205 365.4"/>
<path class="guide-arrow-head" d="M205 365.4L201.5 357.1L208.5 357.1Z"/>
<path class="guide-arrow" d="M205 227.9L308.1 227.9"/>
<path class="guide-arrow-head" d="M308.1 227.9L299.8 231.4L299.8 224.4Z"/>
<path class="guide-arrow" d="M205 227.9L101.9 90.4"/>
<path class="guide-arrow-head" d="M101.9 90.4L109.7 94.9L104 99.1Z"/>
<circle class="point-key" data-id="block" cx="205" cy="227.9" r="4.6"/>
<text class="label label-sm" x="213" y="369.4" text-anchor="start">W = 100 N</text>
<text class="label label-sm label-work" x="308.1" y="245.9" text-anchor="end">P = 75 N</text>
<text class="label label-sm" x="109.9" y="94.4" text-anchor="start">R = 125 N</text>
<text class="label label-sm" x="205" y="408" text-anchor="middle">scale 20 N per unit; sin θ = 0.6</text>
</g>
<g class="panel" data-frame="-1 5 -6 1 420 56 270 315">
<text class="panel-title" x="555" y="44" text-anchor="middle">triangle of forces</text>
<path class="guide-arrow" d="M465 101L465 326"/>
<path class="guide-arrow-head" d="M465 326L461.5 317.7L468.5 317.7Z"/>
<path class="guide-arrow" d="M465 326L633.8 326"/>
<path class="guide-arrow-head" d="M633.8 326L625.5 329.5L625.5 322.5Z"/>
<path class="guide-arrow" d="M633.8 326L465 101"/>
<path class="guide-arrow-head" d="M465 101L472.8 105.5L467.2 109.7Z"/>
<text class="label label-sm" x="457" y="217.5" text-anchor="end">W</text>
<text class="label label-sm" x="550.5" y="344" text-anchor="middle">P</text>
<text class="label label-sm" x="561" y="209" text-anchor="start">R</text>
<text class="label label-sm label-work" x="555" y="393" text-anchor="middle">P = W tan θ,  R = W / cos θ</text>
</g>
</svg>
<figcaption><strong>A horizontal push: use the triangle of forces.</strong> The three forces close into a right-angled triangle with W vertical and P horizontal: tan θ = P/W gives P = 100 × 3/4 = 75 N, and R is the hypotenuse, √(75² + 100²) = 125 N (= W/cos θ). Resolving along the slope gives the same: P cos θ = W sin θ.</figcaption>
</figure>

---

## Workflow diagrams

**A — Equilibrium or motion?**

```mermaid
flowchart TD
    A["Forces at angles"] --> B["Draw the full force diagram"]
    B --> C{"Is the particle still, or accelerating?"}
    C -->|"Still (equilibrium)"| D["Resolve in two directions at right angles. Each total = 0"]
    C -->|"Accelerating"| E["Resolve along the motion: total = ma. At right angles: total = 0"]
    D --> F{"Is it on a slope?"}
    E --> F
    F -->|Yes| G["See diagram B"]
```

**B — Resolving on a slope**

```mermaid
flowchart TD
    A["Slope at angle θ"] --> B["Resolve at right angles to the slope to find R"]
    A --> C["Resolve along the slope for equilibrium or F = ma"]
    B --> D{"Is the extra force parallel to the slope?"}
    D -->|"Yes"| E["All of it acts along the slope. Weight: W sinθ along, W cosθ into the slope"]
    D -->|"No, e.g. horizontal"| F["Split that force too: P cosθ along the slope, P sinθ into it"]
```

---

## Worked examples

### Example 1 — Resolving a single force

*A force of $20\,\text{N}$ acts at $30°$ above the horizontal. Find its horizontal and vertical components.*

The component next to the angle uses $\cos$; the one opposite the angle uses $\sin$.
$$X=20\cos30°=10\sqrt3\approx17.3\,\text{N} \qquad\qquad Y=20\sin30°=10\,\text{N}$$

### Example 2 — Resultant of two perpendicular forces

*Forces of $8\,\text{N}$ due east and $6\,\text{N}$ due north act on a particle. Find the resultant.*

$$R=\sqrt{8^2+6^2}=10\,\text{N} \qquad\qquad \theta=\arctan\!\left(\frac68\right)\approx36.9° \text{ north of east}$$

### Example 3 — Resultant of two forces at a general angle

*Forces of $10\,\text{N}$ (along the $x$-axis) and $10\,\text{N}$ at $60°$ above it act on a particle. Find the resultant.*

Add the components: $x$: $10+10\cos60°=10+5=15$; $y$: $0+10\sin60°=5\sqrt3$. So the resultant has components $(15,\ 5\sqrt3)$: $R=\sqrt{15^2+(5\sqrt3)^2}=\sqrt{300}=10\sqrt3\approx17.3\,\text{N}$, at $\theta=\arctan\!\left(\dfrac{5\sqrt3}{15}\right)=30°$. This is halfway between the two forces, as expected when they are equal in size.

### Example 4 — Three concurrent forces in equilibrium

*A particle of weight $20\,\text{N}$ hangs in equilibrium, supported by two strings inclined at $30°$ and $60°$ to the horizontal. Find the tension in each.*

In equilibrium the forces balance in every direction. Resolve horizontally (the two horizontal parts pull opposite ways) and vertically (the two upward parts hold up the weight):
$$T_1\cos30°=T_2\cos60° \qquad\qquad T_1\sin30°+T_2\sin60°=20$$
From the first: $T_1\left(\tfrac{\sqrt3}2\right)=T_2\left(\tfrac12\right)$, so $T_2=\sqrt3T_1$. Substituting: $2T_1=20 \implies T_1=10\,\text{N}$, $T_2=10\sqrt3\approx17.3\,\text{N}$.

### Example 5 — Symmetric two-string equilibrium

*A particle of weight $40\,\text{N}$ hangs in equilibrium, supported symmetrically by two strings each inclined at $45°$ to the horizontal. Find the tension in each string.*

By symmetry both tensions are equal, $T_1=T_2=T$, and their horizontal parts cancel. Vertical: $2T\sin45°=40 \implies T=\dfrac{40}{2\times\frac{\sqrt2}2}=20\sqrt2\approx28.3\,\text{N}$.

### Example 6 — Smooth inclined plane, equilibrium

*A particle of weight $30\,\text{N}$ rests on a smooth plane inclined at $40°$, held by a light string parallel to the plane. Find the tension and the normal reaction.*

Resolve perpendicular to the plane (the reaction balances that part of the weight) and parallel to it (the tension balances the part of the weight pulling down the slope):
$$R=30\cos40°\approx23.0\,\text{N} \qquad\qquad T=30\sin40°\approx19.3\,\text{N}$$

### Example 7 — Smooth inclined plane, sliding freely

*A particle slides down a smooth plane inclined at $25°$, starting from rest. Find its acceleration.*

The only force along the smooth slope is $mg\sin25°$, so $mg\sin25°=ma$. The mass cancels:
$$a=g\sin25°=10(0.4226)\approx4.23\,\text{m}\,\text{s}^{-2}$$

### Example 8 — Smooth inclined plane, equilibrium via a horizontal force

*A particle of weight $40\,\text{N}$ rests in equilibrium on a smooth plane inclined at $30°$, held by a **horizontal** force $P$ pushing into the slope. Find $P$ and the normal reaction $R$.*

Split the horizontal force $P$ into a part along the slope, $P\cos\theta$, and a part into the slope, $P\sin\theta$.

Along the plane: $P\cos30°=40\sin30° \implies P=40\tan30°=\dfrac{40}{\sqrt3}\approx23.1\,\text{N}$.

Perpendicular to the plane: $R=40\cos30°+P\sin30°\approx34.6+23.1(0.5)\approx46.2\,\text{N}$.

### Example 9 — Smooth inclined plane, motion under an applied force

*A block of mass $6\,\text{kg}$ on a smooth plane inclined at $20°$ is pushed by a force of $25\,\text{N}$ acting parallel to the plane, up the slope. Find its acceleration.*

Up the slope as positive: the push acts up, the weight's component acts down.
$$25-mg\sin20°=ma \implies 25-6(10)\sin20°=6a \implies 25-20.52=6a \implies a=\frac{4.479\ldots}6\approx0.746\,\text{m}\,\text{s}^{-2}$$
(Rounding $60\sin20°$ to $20.5$ too early would give $0.75$, which is wrong to 3 s.f.)

---

## Tips & tricks (exam speed)

- **Draw the full force diagram before any equation.** A missing force is the most common cause of a wrong answer.
- **On a slope, the weight's part along the slope uses $\sin\theta$; the part into the slope uses $\cos\theta$.** Swapping them is a very common slip.
- **A force that is not parallel to the slope must be split too** (Example 8).
- **A particle gives only two independent equations**, however many forces act. Resolving in a third direction adds nothing new.
- **Give exact surds when the numbers are simple** (Examples 1, 3, 4, 5).
- **Check whether anything besides gravity acts along the slope.** "Sliding freely" (Example 7) and "pushed by a force" (Example 9) need different equations.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Resolving in only one direction** when there are two unknowns.
- **Swapping $\sin\theta$ and $\cos\theta$** for the weight on a slope.
- **Not splitting a force that is not parallel to the slope** into its two parts.
- **Sign errors** from not choosing a positive direction first.
- **Getting a negative $R$ or $T$ and not noticing.** A normal reaction or a tension is never negative, so a negative value means the set-up is wrong.
- **Setting the forces along a slope to zero when the particle is sliding.** If it accelerates, the total must equal $ma$.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- A force can be split into components using the idea that force is a vector and can be written as the sum of other vectors.
- The components are usually found in two perpendicular directions with the force as the hypotenuse of a right-angled triangle and the other two sides as components.
- Directions chosen are usually horizontally and vertically, parallel and perpendicular to a slope, or parallel and perpendicular to the direction of motion.
- Resolving perpendicular to an unknown force means the unknown will not appear in the equation.
- When the direction of acceleration is unknown it is normally best to find components of a resultant force and use them to find the direction and magnitude of the resultant.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Force as a sum of vectors | Replace any force $F$ at angle $\theta$ by $F\cos\theta$ (adjacent) and $F\sin\theta$ (opposite) | Step 1 |
| Perpendicular components | Draw the right-angled triangle; the angle you are given decides which side gets $\cos$ | Step 1, Sample Q1 |
| Choice of directions | Level ground → horizontal/vertical; slope → parallel/perpendicular to the slope; bearings → east/north | Steps 1, 4–5, Sample Q4, Q7 |
| Resolve perpendicular to the unknown | One equation, one unknown — eliminates the force you do not want | Sample Q2 |
| Unknown direction of acceleration | Sum $x$- and $y$-components → $R=\sqrt{X^2+Y^2}$, direction $\arctan(Y/X)$ → $a=R/m$ | Step 2, Sample Q4, Q15 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** Resolve a force of $12\,\text{N}$ at $50°$ above the horizontal into its components.
*Why it matters:* the absolute baseline skill for this chapter. *Watch out for:* mixing up which component uses $\cos$ and which uses $\sin$.

**Q2 — Foundation.** Forces of $9\,\text{N}$ due east and $12\,\text{N}$ due north act on a particle. Find the resultant.
*Why it matters:* direct rehearsal of the component method for a resultant. *Watch out for:* giving the angle from the wrong reference direction.

**Q3 — Intermediate.** A particle of weight $36\,\text{N}$ hangs in equilibrium, supported by two strings inclined at $40°$ and $50°$ to the horizontal. Find the tension $T_1$ in the string at $40°$ and the tension $T_2$ in the string at $50°$.
*Why it matters:* a non-symmetric two-string case, mirroring Example 4. *Watch out for:* an early rounding error compounding through the simultaneous equations.

**Q4 — Intermediate.** A particle of weight $50\,\text{N}$ hangs in equilibrium, supported symmetrically by two strings each inclined at $60°$ to the horizontal. Find the tension in each.
*Why it matters:* rehearsal of the symmetric case, mirroring Example 5. *Watch out for:* setting up unnecessary simultaneous equations instead of using the symmetry directly.

**Q5 — Intermediate.** A particle of weight $45\,\text{N}$ rests on a smooth plane inclined at $35°$, held by a string parallel to the plane. Find the tension and the normal reaction.
*Why it matters:* direct rehearsal of Example 6. *Watch out for:* swapping which trig ratio goes with $T$ and which with $R$.

**Q6 — Challenge.** A particle slides down a smooth plane inclined at $18°$, starting from rest. Find its acceleration, and the distance it has travelled after $3\,\text{s}$ *(hint: combine this chapter's result with Chapter 1's SUVAT)*.
*Why it matters:* rehearsal of Example 7, extended to show how this chapter feeds directly into Chapter 1's kinematics. *Watch out for:* forgetting the second half of the question and stopping at the acceleration.

**Q7 — Challenge.** A particle of weight $32\,\text{N}$ rests in equilibrium on a smooth plane inclined at $25°$, held by a horizontal force $P$ pushing into the slope. Find $P$ and the normal reaction.
*Why it matters:* rehearsal of the less-common horizontal-force-on-an-incline case, mirroring Example 8. *Watch out for:* forgetting the horizontal force also contributes to the normal reaction.

**Q8 — Challenge (synthesis).** A block of mass $5\,\text{kg}$ on a smooth plane inclined at $15°$ is pushed by a force of $18\,\text{N}$ acting parallel to the plane, up the slope. Find its acceleration.
*Why it matters:* the hardest question type in this chapter — combining resolving with $F=ma$, mirroring Example 9. *Watch out for:* forgetting to subtract the weight's along-plane component from the applied force.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $X=12\cos50°\approx7.71\,\text{N}$, $Y=12\sin50°\approx9.19\,\text{N}$.

**A2.** $R=\sqrt{9^2+12^2}=15\,\text{N}$, $\theta=\arctan\!\left(\dfrac{12}9\right)\approx53.1°$ north of east.

**A3.** $T_1\cos40°=T_2\cos50° \implies T_1=\dfrac{\cos50°}{\cos40°}T_2\approx0.8391\,T_2$. Vertical: $T_1\sin40°+T_2\sin50°=36 \implies 1.3054T_2\approx36 \implies T_2\approx27.6\,\text{N}$, $T_1\approx23.1\,\text{N}$.

**A4.** By symmetry $T_1=T_2=T$: $2T\sin60°=50 \implies T=\dfrac{50}{2\times\frac{\sqrt3}2}=\dfrac{50}{\sqrt3}\approx28.9\,\text{N}$.

**A5.** $R=45\cos35°\approx36.9\,\text{N}$, $T=45\sin35°\approx25.8\,\text{N}$.

**A6.** $a=g\sin18°\approx3.09\,\text{m}\,\text{s}^{-2}$. Using $s=ut+\tfrac12at^2$ with $u=0$, $t=3$: $s\approx\tfrac12(3.09)(9)\approx13.9\,\text{m}$.

**A7.** Along the plane: $P\cos25°=32\sin25° \implies P=32\tan25°\approx14.9\,\text{N}$. Perpendicular: $R=32\cos25°+P\sin25°\approx29.0+6.3\approx35.3\,\text{N}$.

**A8.** $18-5(10)\sin15°=5a \implies 18-12.94=5a \implies a=\dfrac{5.06}5\approx1.01\,\text{m}\,\text{s}^{-2}$.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 4 types. Learn the type's workflow, then use the question numbers to practise it (16 questions in total).

### Type A — Equilibrium of concurrent forces

**Seen in:** Q1, Q2, Q5, Q16

**Spot it:** A particle or knot at rest (or constant velocity) under three or more forces at angles.

**Workflow**

1. Draw the diagram and mark every angle
2. Pick two directions at right angles. If possible, make one of them at right angles to a force you do not need
3. Set the total of the parts in each direction to zero
4. Solve the two equations together
5. For an angle, use $\tan\theta$ = one part ÷ the other

**Trap:** Using $\sin$ where $\cos$ belongs: the side adjacent to the given angle takes $\cos$.

### Type B — Resultant of several forces

**Seen in:** Q4, Q7, Q15

**Spot it:** Forces given with bearings or angles; the question asks for the resultant or the acceleration and its direction.

**Workflow**

1. Split each force into an east part and a north part (or $x$ and $y$)
2. Add the parts: total $X$ and total $Y$
3. $R=\sqrt{X^2+Y^2}$
4. Angle: $\arctan(Y/X)$. Check which quarter of the compass it lies in
5. If asked, the acceleration is $a=R/m$

**Trap:** Reporting the angle from the wrong reference line (a bearing is from north, clockwise).

### Type C — Horizontal surface, pull at an angle

**Seen in:** Q3, Q10

**Spot it:** Dragging or pulling along level ground with a rope or strap at an angle.

**Workflow**

1. Vertical (no vertical motion): $R+P\sin\theta=mg$
2. Horizontal: $P\cos\theta-\text{resistance}=ma$
3. Use SUVAT if a speed or distance is asked for

**Trap:** Writing $R=mg$: the pull's vertical component lifts the body.

### Type D — Motion on a slope

**Seen in:** Q6, Q8, Q9, Q11, Q12, Q13, Q14

**Spot it:** A body on a slope with no friction (any resistance is given as a number).

**Workflow**

1. Resolve along the slope and at right angles to it
2. Split the weight: $mg\sin\theta$ down the slope, $mg\cos\theta$ into it
3. Along the slope: resultant force $=ma$ (include any given resistance)
4. For several stretches, find $a$ for each one. The speed at the end of one is the start of the next
5. Use SUVAT for the time, speed or distance

**Trap:** Resolving the weight horizontally and vertically on a slope problem.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (16 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[Force diagram with every angle marked] --> B{Setting?}
    B -- level surface --> C[Resolve horizontally and vertically]
    B -- slope --> D[Resolve parallel and perpendicular to the slope]
    B -- bearings / plane --> E[Resolve east and north]
    C --> F{Equilibrium or motion?}
    D --> F
    E --> F
    F -- equilibrium --> G[Each component sum = 0; resolve perpendicular to an unwanted unknown]
    F -- motion, direction known --> H[Along motion: F_net = ma; perpendicular: sum = 0]
    F -- motion, direction unknown --> I[Resultant R = sqrt X^2+Y^2, angle = arctan Y/X, a = R/m]
```

### Sample Q1 — Three forces in equilibrium

Three forces act on a particle in equilibrium in the horizontal plane, as shown in the diagram: $11\,\text{N}$ acting to the left, $F$ acting vertically downwards (on the diagram) and $15\,\text{N}$ acting up and to the right at angle $\theta$ above the line of the $11\,\text{N}$ force. Find the size of the unknown force $F$ and the angle $\theta$.

**Workflow**
1. Resolve along the $11\,\text{N}$ line: $15\cos\theta=11$.
2. Resolve along the $F$ line: $F=15\sin\theta$ (or Pythagoras).

<details>
<summary>Worked solution</summary>

$\cos\theta=\tfrac{11}{15} \Rightarrow \theta\approx42.8^\circ$. $F=\sqrt{15^2-11^2}=\sqrt{104}\approx10.2\,\text{N}$.

</details>

### Sample Q2 — Resolve perpendicular to the unknown

Three forces act on a particle in equilibrium in the horizontal plane, as shown in the diagram: $44\,\text{N}$, $F$, and $30\,\text{N}$. The angle between the $44\,\text{N}$ force and $F$ is $150^\circ$, and the angle between $F$ and the $30\,\text{N}$ force is $\theta$. By resolving in a direction perpendicular to $F$, show that $\theta=47.2^\circ$ and find $F$.

**Workflow**
1. Perpendicular to $F$: the $44\,\text{N}$ component is $44\sin150^\circ$; the $30\,\text{N}$ component is $30\sin\theta$ (opposite senses) — $F$ does not appear.
2. Along $F$: $F+44\cos150^\circ+30\cos\theta=0$.

<details>
<summary>Worked solution</summary>

$44\sin150^\circ=30\sin\theta \Rightarrow \sin\theta=\tfrac{22}{30} \Rightarrow \theta=47.2^\circ$. ✓
$F=44\cos30^\circ-30\cos47.2^\circ=38.1-20.4\approx17.7\,\text{N}$.

</details>

### Sample Q3 — Dragging a suitcase

A girl is dragging a suitcase of mass $18\,\text{kg}$ on horizontal ground, using a strap. The strap is at $40^\circ$ to the horizontal. She pulls with a force of $15\,\text{N}$. There is air resistance of $5\,\text{N}$.

**a.** Find the magnitude of the normal contact force from the ground on the suitcase.

**b.** Find the acceleration of the suitcase.

**Workflow**
1. Vertical (no vertical motion): $R+15\sin40^\circ=mg$.
2. Horizontal: $15\cos40^\circ-5=18a$.

<details>
<summary>Worked solution</summary>

**a.** $R=180-15\sin40^\circ\approx170\,\text{N}$ (170.4 N).

**b.** $a=\dfrac{15\cos40^\circ-5}{18}\approx0.361\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q4 — Two ropes on bearings

Two people drag a car of mass $1200\,\text{kg}$ forward with ropes. One pulls with force $400\,\text{N}$ on a bearing of $005^\circ$. One pulls with force $360\,\text{N}$ on a bearing of $352^\circ$. Find the magnitude of the acceleration and its direction to the nearest $0.1^\circ$.

**Workflow**
1. East component $=F\sin(\text{bearing})$, north component $=F\cos(\text{bearing})$.
2. Sum; $R=\sqrt{E^2+N^2}$; $a=R/m$.
3. Bearing from $\arctan(E/N)$, placed in the correct quadrant.

<details>
<summary>Worked solution</summary>

$E=400\sin5^\circ+360\sin352^\circ=34.86-50.10=-15.24$; $N=400\cos5^\circ+360\cos352^\circ=398.48+356.50=754.97$.
$R\approx755.1\,\text{N}$, $a=\dfrac{755.1}{1200}\approx0.629\,\text{m}\,\text{s}^{-2}$, on a bearing of $360^\circ-1.2^\circ=358.8^\circ$.

</details>

### Sample Q5 — Boat held by a rope

A boat is in equilibrium held by a rope to the shore. The rope exerts a force $T$ at an angle $\theta$ from north (towards the east). The wind blows the boat with force $40\,\text{N}$ in a northwest direction. The current pushes it south with a force of $50\,\text{N}$. Show that $T\sin\theta=20\sqrt2$ and find an expression for $T\cos\theta$. Hence, show that $\tan\theta=\dfrac{8+10\sqrt2}{17}$ and find $\theta$ and $T$.

**Workflow**
1. East–west: $T\sin\theta=40\sin45^\circ$.
2. North–south: $T\cos\theta+40\cos45^\circ=50$.
3. Divide; rationalise the denominator.

<details>
<summary>Worked solution</summary>

$T\sin\theta=20\sqrt2$; $T\cos\theta=50-20\sqrt2$.
$\tan\theta=\dfrac{20\sqrt2}{50-20\sqrt2}=\dfrac{2\sqrt2}{5-2\sqrt2}\cdot\dfrac{5+2\sqrt2}{5+2\sqrt2}=\dfrac{10\sqrt2+8}{17}$. ✓
$\theta\approx52.5^\circ$, $T=\dfrac{20\sqrt2}{\sin\theta}\approx35.7\,\text{N}$.

</details>

### Sample Q6 — Car on a $5^\circ$ slope

A car of mass $300\,\text{kg}$ is on a slope, which is at an angle of $5^\circ$ to the horizontal. When it is pulled down the slope by a rope parallel to the slope with a force of $T$, it accelerates at $2\,\text{m}\,\text{s}^{-2}$. Find the acceleration of the car when it is pulled up the slope by a rope parallel to the slope with a force of $T$.

**Workflow**
1. Down the slope: $T+mg\sin5^\circ=m(2)$ → $T$.
2. Up the slope: $T-mg\sin5^\circ=ma$.

<details>
<summary>Worked solution</summary>

$T=600-3000\sin5^\circ\approx338.5\,\text{N}$; $a=\dfrac{338.5-261.5}{300}=2-20\sin5^\circ\approx0.257\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q7 — Strength competition *(Problem solving)*

Three boys are having a strength competition. They hold ropes attached to the same object of mass $10\,\text{kg}$. One pulls due north with force $32\,\text{N}$ and another pulls on a bearing of $200^\circ$ with force $45\,\text{N}$. The third wants to make the object accelerate due east and pulls with a force of $24\,\text{N}$.

**a.** Find the bearing at which the third boy should pull.

**b.** Find the resultant acceleration.

**Workflow**
1. "Accelerate due east", so the **north** components sum to zero → bearing of the third rope.
2. East components sum to the resultant → $a=R/m$.

<details>
<summary>Worked solution</summary>

**a.** North: $32+45\cos200^\circ+24\cos\varphi=0 \Rightarrow \cos\varphi=\dfrac{10.29}{24} \Rightarrow \varphi\approx064.6^\circ$.

**b.** East: $24\sin64.6^\circ+45\sin200^\circ=21.68-15.39=6.29\,\text{N}$ → $a\approx0.629\,\text{m}\,\text{s}^{-2}$ due east.

</details>

### Sample Q8 — Heaviest block she can drag

A girl can drag a stone block of mass $18\,\text{kg}$ up a slope at an angle of $13^\circ$ to the horizontal with an acceleration of $0.7\,\text{m}\,\text{s}^{-2}$. Assuming this is the maximum force she can exert to drag the block, find the mass of the heaviest stone block she would be able to drag up the slope.

**Workflow**
1. Her force (parallel to the slope, smooth slope): $P-18g\sin13^\circ=18(0.7)$.
2. Heaviest block: acceleration just zero, $P=Mg\sin13^\circ$.

<details>
<summary>Worked solution</summary>

Her force: $P-18(10)\sin13^\circ=18(0.7) \Rightarrow P=12.6+180\sin13^\circ\approx53.1\,\text{N}$.

The heaviest block she can still move has acceleration only just zero, so her force just balances its weight down the slope: $53.1=M(10)\sin13^\circ \Rightarrow M=\dfrac{53.1}{10\sin13^\circ}\approx23.6\,\text{kg}$.

</details>

### Sample Q9 — Box down a smooth slope

A box of mass $8\,\text{kg}$ is held at rest at the top of a slope $6\,\text{m}$ long at an angle of $12^\circ$ to the horizontal. Assume air resistance and friction are negligible.

**a.** The box is released. Find the time taken for the box to reach the bottom of the slope.

**b.** Instead, a boy pushes the box downwards with a force of $20\,\text{N}$ parallel to the slope. Find how much sooner the box reaches the bottom of the slope than under gravity alone.

**Workflow**
1. $a=g\sin12^\circ$ (mass cancels); $s=\tfrac12at^2$.
2. With the push: $a=g\sin12^\circ+\tfrac{20}8$; new time; subtract.

<details>
<summary>Worked solution</summary>

**a.** $a=2.079$; $t=\sqrt{\dfrac{12}{2.079}}\approx2.40\,\text{s}$.

**b.** $a=4.579$; $t=\sqrt{\dfrac{12}{4.579}}\approx1.62\,\text{s}$. Sooner by $\approx0.784\,\text{s}$.

</details>

### Sample Q10 — Sledge on a frozen lake *(Modelling)*

A girl is sitting on a sledge, which her friend drags across the horizontal surface of a frozen lake. The sledge is initially at rest and then the friend pulls on a rope at an angle of $35^\circ$ above the horizontal with a force of $8\,\text{N}$ for $2\,\text{m}$ before releasing the rope. The total mass of the girl and the sledge is $50\,\text{kg}$. There is air resistance of $2.4\,\text{N}$.

**a.** Find the speed of the sledge when the friend releases the rope.

**b.** What assumptions have been made to answer the question?

**c.** After the rope is released, air resistance causes the sledge to slow down until coming to rest. Find the total distance before the sledge comes to rest.

**Workflow**
1. Horizontal: $8\cos35^\circ-2.4=50a$; $v^2=2as$.
2. After release: deceleration $2.4/50$; stopping distance; add the $2\,\text{m}$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{6.553-2.4}{50}=0.0831$; $v^2=2(0.0831)(2)=0.332 \Rightarrow v\approx0.576\,\text{m}\,\text{s}^{-1}$.

**b.** Ice is frictionless; air resistance and pull are constant; the rope stays at $35^\circ$; the girl and sledge move together as a particle in a straight line.

**c.** Deceleration $0.048$; $s=\dfrac{0.332}{2(0.048)}\approx3.46\,\text{m}$. Total $\approx5.46\,\text{m}$.

</details>

### Sample Q11 — Stone dragged up a slope

In a test of strength competition, a competitor must get a $10\,\text{kg}$ stone as far as they can up a slope. The slope is at $10^\circ$ to the horizontal. The competitor can drag the stone for $5\,\text{m}$ from rest up the slope and then must release it. Frictional forces are to be considered negligible.

**a.** A competitor drags the stone with a rope at an angle of $16^\circ$ above the slope and a force of $65\,\text{N}$. Find the speed at which the stone is released.

**b.** Find how far the stone travels after being released before coming to rest.

**Workflow**
1. Parallel to slope: $65\cos16^\circ-mg\sin10^\circ=ma$; $v^2=2as$.
2. After release: deceleration $g\sin10^\circ$; $s=v^2/2a$.

<details>
<summary>Worked solution</summary>

**a.** $a=\dfrac{62.48-17.36}{10}=4.51$; $v^2=2(4.51)(5)=45.1 \Rightarrow v\approx6.72\,\text{m}\,\text{s}^{-1}$.

**b.** $s=\dfrac{45.1}{2(1.736)}\approx13.0\,\text{m}$.

</details>

### Sample Q12 — Bobsleigh

The four athletes in a bobsleigh team start the race by running along the ice. They push for $40\,\text{m}$ on a horizontal track, providing an average horizontal force of $180\,\text{N}$ each. The total mass of the bobsleigh and the four athletes is $600\,\text{kg}$.

**a.** Find the speed at the end of the horizontal stretch of track.

The athletes then get into the bobsleigh. The track continues with a downhill stretch of length $1300\,\text{m}$ on a slope at an angle of $5^\circ$ to the horizontal. There is air resistance of $175\,\text{N}$.

**b.** Find the total time to complete the entire track.

**Workflow**
1. Horizontal phase: $a=\tfrac{720}{600}$; $v^2=2as$; $t=v/a$.
2. Downhill: $600g\sin5^\circ-175=600a$; $s=ut+\tfrac12at^2$ → quadratic in $t$.
3. Add the two times.

<details>
<summary>Worked solution</summary>

**a.** $a=1.2$; $v^2=96 \Rightarrow v\approx9.80\,\text{m}\,\text{s}^{-1}$ (time $8.16\,\text{s}$).

**b.** $a=\dfrac{522.9-175}{600}\approx0.580$; $1300=9.80t+0.290t^2 \Rightarrow t\approx52.2\,\text{s}$. Total $\approx60.3\,\text{s}$.

</details>

### Sample Q13 — Resistance from two light gates *(Proof)*

A ball of mass $m\,\text{kg}$ slides down a slope, which is at an angle of $\theta^\circ$ to the horizontal. It passes two light gates $x\,\text{m}$ apart. At the first gate, the speed of the ball is measured as $u\,\text{m}\,\text{s}^{-1}$, and at the second its speed is measured as $v\,\text{m}\,\text{s}^{-1}$. Assuming the resistance is constant, show the resistance force has a total size of $\dfrac m{2x}(2xg\sin\theta+u^2-v^2)$.

**Workflow**
1. $v^2=u^2+2ax$ → $a$.
2. $mg\sin\theta-F=ma$ → rearrange for $F$.

<details>
<summary>Worked solution</summary>

$a=\dfrac{v^2-u^2}{2x}$; $F=mg\sin\theta-\dfrac{m(v^2-u^2)}{2x}=\dfrac m{2x}(2xg\sin\theta+u^2-v^2)$. ✓

</details>

### Sample Q14 — Booster on a slope *(Proof)*

A car of mass $m\,\text{kg}$ is rolling down a slope of length $x\,\text{m}$, which is at an angle of $30^\circ$ to the horizontal. It has a booster that provides a force of $mg\,\text{N}$ over a distance of $1\,\text{m}$, which the driver sets off at a distance $s\,\text{m}$ after the car starts moving. Assuming the booster is used before the end of the slope, show that the speed at the bottom of the slope is given by $v^2=g(x+2)$ and deduce that the final speed is independent of when the booster is applied. (Note that if the booster were applied for a fixed time rather than a fixed distance this would not be true.)

**Workflow**
1. Three phases: $s$ at $a=\tfrac g2$; $1\,\text{m}$ at $a=\tfrac{3g}2$; $x-s-1$ at $a=\tfrac g2$.
2. Apply $v^2=u^2+2as$ to each phase in turn — each adds $2a\times\text{distance}$ to $v^2$.
3. Add: the $s$ terms cancel.

<details>
<summary>Worked solution</summary>

$v^2=2\cdot\tfrac g2\,s+2\cdot\tfrac{3g}2\cdot1+2\cdot\tfrac g2(x-s-1)=gs+3g+gx-gs-g=g(x+2)$. ✓
No $s$ appears, so the final speed does not depend on when the booster fires. (Over a fixed *time*, the distance covered — hence the gain in $v^2$ — would depend on the speed at that moment.)

</details>

### Sample Q15 — Resultant of three forces (9709/43/O/N/11 Q2)

Coplanar forces of magnitudes $58\,\text{N}$, $31\,\text{N}$ and $26\,\text{N}$ act at a point in the directions shown in the diagram: $58\,\text{N}$ vertically up, $31\,\text{N}$ horizontally to the right, and $26\,\text{N}$ at angle $\alpha$ below the $31\,\text{N}$ direction. Given that $\tan\alpha=\dfrac5{12}$, find the magnitude and direction of the resultant of the three forces. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q2 November 2011*

**Workflow**
1. $\tan\alpha=\tfrac5{12}$, so $\sin\alpha=\tfrac5{13}$, $\cos\alpha=\tfrac{12}{13}$ (5–12–13 triangle).
2. Sum components; magnitude and angle.

<details>
<summary>Worked solution</summary>

$X=31+26\cdot\tfrac{12}{13}=55$; $Y=58-26\cdot\tfrac5{13}=48$.
$R=\sqrt{55^2+48^2}=73\,\text{N}$, at $\arctan\tfrac{48}{55}\approx41.1^\circ$ above the direction of the $31\,\text{N}$ force.

</details>

### Sample Q16 — Particle on two strings (9709/43/O/N/13 Q3)

A particle $P$ of mass $1.05\,\text{kg}$ is attached to one end of each of two light inextensible strings, of lengths $2.6\,\text{m}$ and $1.25\,\text{m}$. The other ends of the strings are attached to fixed points $A$ and $B$, which are at the same horizontal level. $P$ hangs in equilibrium at a point $1\,\text{m}$ below the level of $A$ and $B$ (see diagram). Find the tensions in the strings. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q3 November 2013*

**Workflow**
1. Angles from the geometry: $AP$ has $\sin=\tfrac1{2.6}=\tfrac5{13}$; $BP$ has $\sin=\tfrac1{1.25}=\tfrac45$.
2. Horizontal: $T_A\cos\alpha=T_B\cos\beta$. Vertical: $T_A\sin\alpha+T_B\sin\beta=10.5$.
3. Solve simultaneously.

<details>
<summary>Worked solution</summary>

$\tfrac{12}{13}T_A=\tfrac35T_B \Rightarrow T_B=\tfrac{20}{13}T_A$.
$\tfrac5{13}T_A+\tfrac45\cdot\tfrac{20}{13}T_A=\tfrac{21}{13}T_A=10.5 \Rightarrow T_A=6.5\,\text{N}$, $T_B=10\,\text{N}$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold, without looking at the solutions, before moving on. They cover two strings at different angles, using a slope's acceleration in SUVAT, a holding force that is not parallel to the slope, and a push combined with gravity. These are often the hardest questions on Paper 4.

## Further reading / real past-paper practice

- [Examplicity — Forces and equilibrium (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/forces-and-equilibrium) — diagram-led summary of the same sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 3 of 9 in Mechanics (Paper 4).** Next up: **Chapter 4 — Friction**.
