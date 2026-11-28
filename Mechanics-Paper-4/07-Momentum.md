# Chapter 7 — Momentum

**Paper:** Mechanics (9709/4) · **Coursebook chapter 7** (of 9) · **Cambridge 9709 syllabus reference:** 4.3 Momentum, in full.

## Syllabus objectives

By the end of this chapter you should be able to:

- use the definition of **linear momentum** and show understanding of its **vector nature** *(for motion in one dimension only)*;
- use **conservation of linear momentum** to solve problems that may be modelled as the **direct impact of two bodies** *(including direct impact of two bodies where the bodies coalesce on impact; knowledge of impulse and the coefficient of restitution is not required)*.

*(Checked word for word against the official Cambridge 9709 syllabus for section 4.3. This is the shortest of the five Mechanics sections, with only these two objectives. The coursebook still gives it a full chapter.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Definition of linear momentum; its vector nature (1D) | Step 1 |
| Conservation of linear momentum; direct impact of two bodies, including bodies that coalesce | Steps 2–3 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Momentum | $p=mv$. It has a direction: in a straight line, its sign shows which way. |
| Conservation of momentum | Total momentum just before a collision $=$ total momentum just after. |
| Two bodies collide and **separate** | $m_1u_1+m_2u_2=m_1v_1+m_2v_2$. The question must give one extra fact (for example one final velocity). |
| Two bodies collide and **coalesce** (stick together) | $m_1u_1+m_2u_2=(m_1+m_2)v$. They share one velocity $v$ afterwards. |
| Sign of an answer | Positive: moving in the positive direction. **Negative: that body has turned round.** |

---

## Why this matters

Momentum is a short topic, but it rests on ideas you already have:
- velocities with signs, from [Chapter 1](01-Velocity-and-Acceleration.md);
- **Newton's third law**, from [Chapter 2, Step 1](02-Force-and-Motion-in-One-Dimension.md#step-1--newtons-three-laws-of-motion). During a collision the two bodies push on each other with equal and opposite forces. One body gains exactly the momentum the other loses, so the total stays the same.

**Links to other chapters:**
- **Chapter 1:** the same sign rule. Choose a positive direction; a negative value means "the other way".
- **Chapter 2:** Newton's third law is the reason momentum is conserved.
- **Chapters 2, 4 and 5:** those chapters apply $F=ma$ to one body at a time. Momentum looks at both colliding bodies together, so the forces between them cancel.

**Key words in this chapter:**

| Word | What it means |
|---|---|
| **Momentum** | Mass times velocity, $mv$, in kg m s$^{-1}$ (or N s). It has a direction. |
| **Conservation of momentum** | In a collision, the total momentum before equals the total momentum after. |
| **Collision (impact)** | Two objects hitting each other. |
| **Direct impact** | The objects move along the same straight line before and after the collision. |
| **Coalesce** | Stick together after the collision and move as one object. |
| **Impulse** | The change in momentum, in N s. |

---

## Concept breakdown — smallest step first

### Step 1 — The definition of linear momentum, and its vector nature

The **momentum** of a body of mass $m$ moving with velocity $v$ is
$$p=mv$$
Its unit is $\text{kg}\,\text{m}\,\text{s}^{-1}$ (the same as N s).

Velocity has a direction, so momentum does too. In a straight line this just means momentum has a **sign**. Choose a positive direction. A body moving the other way has **negative** momentum, even though its mass and speed are positive.

<figure class="graph" id="fig-m7-signed">
<svg viewBox="0 0 600 320" width="100%" role="img" aria-label="Two bodies on a line with positive direction to the right: A of 3 kg moving right at 4 m/s and B of 2 kg moving left at 5 m/s, shown with arrows at a scale of one half unit per metre per second.">
<g class="panel" data-frame="-6 6 -1.5 3 60 56 480 180">
<path class="dim" d="M140 196L220 196"/>
<path class="dim" d="M220 196L220 156"/>
<path class="dim" d="M220 156L140 156"/>
<path class="dim" d="M140 156L140 196"/>
<path class="dim" d="M380 196L460 196"/>
<path class="dim" d="M460 196L460 156"/>
<path class="dim" d="M460 156L380 156"/>
<path class="dim" d="M380 156L380 196"/>
<path class="guide-arrow" d="M220 128L300 128"/>
<path class="guide-arrow-head" d="M300 128L291.7 131.5L291.7 124.5Z"/>
<path class="guide-arrow" d="M380 96L280 96"/>
<path class="guide-arrow-head" d="M280 96L288.3 92.5L288.3 99.5Z"/>
<path class="guide-arrow" d="M80 224L160 224"/>
<path class="guide-arrow-head" d="M160 224L151.7 227.5L151.7 220.5Z"/>
<text class="label label-sm" x="180" y="180" text-anchor="middle">A  3 kg</text>
<text class="label label-sm" x="420" y="180" text-anchor="middle">B  2 kg</text>
<text class="label label-sm" x="260" y="146" text-anchor="middle">+4 m/s</text>
<text class="label label-sm" x="332" y="88" text-anchor="middle">−5 m/s</text>
<text class="label label-sm label-work" x="128" y="242" text-anchor="start">positive →</text>
</g>
</svg>
<figcaption><strong>Momentum has a sign: p = mv.</strong> With right positive, A: 3 × (+4) = +12 and B: 2 × (−5) = −10. The total momentum is +12 − 10 = +2 kg m s⁻¹, to the right, even though B is moving. Choose the positive direction first, then put every velocity in with its own sign.</figcaption>
</figure>

### Step 2 — Conservation of linear momentum

When two bodies collide and no outside force acts along the line of motion (no friction, no outside push):
$$\text{total momentum just before}=\text{total momentum just after}$$
Each body's own momentum changes in the collision; that is what a collision does. Only the **total** for both bodies stays the same.

### Step 3 — Direct impact: coalescing vs. separating bodies

Call the masses $m_1$ and $m_2$, their velocities just before $u_1$ and $u_2$, and just after $v_1$ and $v_2$. Then
$$m_1u_1+m_2u_2=m_1v_1+m_2v_2$$

**If the bodies coalesce** (stick together and move as one), they have a single velocity $v$ afterwards:
$$m_1u_1+m_2u_2=(m_1+m_2)v$$
There is only one unknown, so you can always solve it.

**If the bodies separate**, there are two unknowns, $v_1$ and $v_2$, but only one equation. So the question will always give you one more fact: one of the final velocities, or a link between them (for example "the same speed in opposite directions"). You do not need the coefficient of restitution on this syllabus.

<figure class="graph graph--wide" id="fig-m7-coalesce">
<svg viewBox="0 0 740 250" width="100%" role="img" aria-label="Before: a 4 kg particle moving right at 6 m/s towards a 2 kg particle at rest. After: they stick together as a 6 kg body moving right at 4 m/s. Arrows are drawn at half a unit per metre per second.">
<g class="panel" data-frame="-8 8 -1.5 3.5 30 70 330 130">
<text class="panel-title" x="195" y="58" text-anchor="middle">before</text>
<path class="dim" d="M71.2 174L112.5 174"/>
<path class="dim" d="M112.5 174L112.5 148"/>
<path class="dim" d="M112.5 148L71.2 148"/>
<path class="dim" d="M71.2 148L71.2 174"/>
<path class="dim" d="M195 174L223.9 174"/>
<path class="dim" d="M223.9 174L223.9 148"/>
<path class="dim" d="M223.9 148L195 148"/>
<path class="dim" d="M195 148L195 174"/>
<path class="guide-arrow" d="M112.5 129.8L174.4 129.8"/>
<path class="guide-arrow-head" d="M174.4 129.8L166.1 133.3L166.1 126.3Z"/>
<text class="label label-sm" x="91.9" y="165" text-anchor="middle">4 kg</text>
<text class="label label-sm" x="209.4" y="165" text-anchor="middle">2 kg</text>
<text class="label label-sm" x="143.4" y="121.8" text-anchor="middle">6 m/s</text>
<text class="label label-sm" x="209.4" y="121.8" text-anchor="middle">at rest</text>
<text class="label label-sm label-work" x="195" y="224" text-anchor="middle">momentum: 4 × 6 + 2 × 0 = 24</text>
</g>
<g class="panel" data-frame="-8 8 -1.5 3.5 390 70 330 130">
<text class="panel-title" x="555" y="58" text-anchor="middle">after (coalesced)</text>
<path class="dim" d="M513.8 174L575.6 174"/>
<path class="dim" d="M575.6 174L575.6 148"/>
<path class="dim" d="M575.6 148L513.8 148"/>
<path class="dim" d="M513.8 148L513.8 174"/>
<path class="guide-arrow" d="M575.6 129.8L616.9 129.8"/>
<path class="guide-arrow-head" d="M616.9 129.8L608.6 133.3L608.6 126.3Z"/>
<text class="label label-sm" x="544.7" y="165" text-anchor="middle">6 kg</text>
<text class="label label-sm" x="596.2" y="121.8" text-anchor="middle">4 m/s</text>
<text class="label label-sm label-work" x="555" y="224" text-anchor="middle">24 = 6v, so v = 4 m/s</text>
</g>
</svg>
<figcaption><strong>Coalescence: one velocity afterwards.</strong> m₁u₁ + m₂u₂ = (m₁ + m₂)v gives 24 = 6v, v = 4 m s⁻¹. The combined body is slower than the first particle (it has had to share its momentum with more mass) but faster than the one that was at rest.</figcaption>
</figure>

<figure class="graph graph--wide" id="fig-m7-separate">
<svg viewBox="0 0 740 250" width="100%" role="img" aria-label="Before: A of 2 kg moving right at 6 m/s towards B of 6 kg at rest. After the collision they separate: A rebounds left at 3 m/s and B moves right at 3 m/s. Arrows are at half a unit per metre per second.">
<g class="panel" data-frame="-8 8 -1.5 3.5 30 70 330 130">
<text class="panel-title" x="195" y="58" text-anchor="middle">before</text>
<path class="dim" d="M71.2 174L112.5 174"/>
<path class="dim" d="M112.5 174L112.5 148"/>
<path class="dim" d="M112.5 148L71.2 148"/>
<path class="dim" d="M71.2 148L71.2 174"/>
<path class="dim" d="M195 174L236.2 174"/>
<path class="dim" d="M236.2 174L236.2 148"/>
<path class="dim" d="M236.2 148L195 148"/>
<path class="dim" d="M195 148L195 174"/>
<path class="guide-arrow" d="M112.5 129.8L174.4 129.8"/>
<path class="guide-arrow-head" d="M174.4 129.8L166.1 133.3L166.1 126.3Z"/>
<text class="label label-sm" x="91.9" y="165" text-anchor="middle">A 2 kg</text>
<text class="label label-sm" x="215.6" y="165" text-anchor="middle">B 6 kg</text>
<text class="label label-sm" x="143.4" y="121.8" text-anchor="middle">6 m/s</text>
<text class="label label-sm label-work" x="195" y="224" text-anchor="middle">momentum: 2 × 6 + 6 × 0 = 12</text>
</g>
<g class="panel" data-frame="-8 8 -1.5 3.5 390 70 330 130">
<text class="panel-title" x="555" y="58" text-anchor="middle">after (separate)</text>
<path class="dim" d="M472.5 174L513.8 174"/>
<path class="dim" d="M513.8 174L513.8 148"/>
<path class="dim" d="M513.8 148L472.5 148"/>
<path class="dim" d="M472.5 148L472.5 174"/>
<path class="dim" d="M555 174L596.2 174"/>
<path class="dim" d="M596.2 174L596.2 148"/>
<path class="dim" d="M596.2 148L555 148"/>
<path class="dim" d="M555 148L555 174"/>
<path class="guide-arrow" d="M472.5 129.8L441.6 129.8"/>
<path class="guide-arrow-head" d="M441.6 129.8L449.9 126.3L449.9 133.3Z"/>
<path class="guide-arrow" d="M596.2 129.8L627.2 129.8"/>
<path class="guide-arrow-head" d="M627.2 129.8L618.9 133.3L618.9 126.3Z"/>
<text class="label label-sm" x="493.1" y="165" text-anchor="middle">A</text>
<text class="label label-sm" x="575.6" y="165" text-anchor="middle">B</text>
<text class="label label-sm" x="457" y="121.8" text-anchor="middle">−3</text>
<text class="label label-sm" x="611.7" y="121.8" text-anchor="middle">+3</text>
<text class="label label-sm label-work" x="555" y="224" text-anchor="middle">2(−3) + 6(3) = −6 + 18 = 12 ✓</text>
</g>
</svg>
<figcaption><strong>A light body hitting a heavy one can bounce back.</strong> Total momentum is conserved: 12 = 2v_A + 6v_B. With v_B = 3 (the extra condition given), v_A = (12 − 18)/2 = −3: the minus sign means A reverses direction.</figcaption>
</figure>

### Step 4 — Sign convention, and interpreting a reversed direction

Choose the positive direction **before** you put in any numbers. A body moving the other way goes into the equation with a **negative** velocity, before and after the collision.

If a body's final velocity has the opposite sign to its starting velocity, that body has **turned round**. This often happens, for example when a light ball hits a heavy one and bounces back.

**Sense check:** two bodies cannot pass through each other. After the collision, the body that was behind must not be moving forward faster than the body in front.

**Kinetic energy before and after.** Momentum is conserved in every collision, but kinetic energy $\tfrac12mv^2$ is lost whenever the bodies coalesce or deform. Compute each side separately. Coalescence of $4$ kg at $6$ m/s with $2$ kg at rest: before $\tfrac12(4)(36)=72$ J, after $\tfrac12(6)(4^2)=48$ J, a loss of $24$ J. Separation with $v_A=-3$, $v_B=3$ for $2$ kg and $6$ kg: before $36$ J, after $9+27=36$ J, so nothing is lost (an elastic collision).

**Finding an unknown from a kinetic-energy loss.** Write the speed after in terms of the unknown from momentum, then put it into the energy equation. Example: $4$ kg moving at $6$ m/s coalesces with a particle of mass $m$ at rest, losing $24$ J. After: $v=\dfrac{24}{4+m}$, so $72-\tfrac12(4+m)\dfrac{24^2}{(4+m)^2}=24$, that is, $72-\dfrac{288}{4+m}=24$, giving $4+m=6$ and $m=2$ kg.

**Wall rebounds.** A fixed wall does not move, so the ball just reverses direction and loses some speed. Take towards the wall as positive. Example: a $0.5$ kg ball hits the wall at $8$ m/s and bounces back at $6$ m/s. The change of momentum is $0.5(-6)-0.5(8)=-7$ kg m s$^{-1}$. So the wall gives an impulse of $7$ N s. After bouncing, the ball may hit another moving object. Then write a new momentum equation for each collision, one at a time. The speeds after the first collision are the speeds before the second.

**Meeting times and incoming velocities.** Two bodies starting $d$ apart and approaching at speeds $u_1$ and $u_2$ meet after $t=\dfrac{d}{u_1+u_2}$. For $d=20$, $u_1=3$, $u_2=2$: $t=4$ s, at $12$ m from the first start. Use the meeting position and time to find the speeds *at the instant of impact* before applying momentum. If the masses are $2$ kg and $3$ kg, $2(3)+3(-2)=0$, so after coalescing they are at rest.

**Post-impact forces and stopping.** After the collision the bodies are acted on by ordinary forces again, so use $F=ma$ and SUVAT with the post-collision speed as the initial speed. A $6$ kg joined body leaving at $4$ m/s onto rough ground with $\mu=0.2$: friction $0.2\times60=12$ N, $a=-2$, so it stops after $2$ s and $\dfrac{4^2}{2\times2}=4$ m.

**Inverse collisions: mass and incoming speed.** Express the final velocity through the unknown, then use the extra fact. A particle of mass $m$ at $6$ m/s coalesces with $3$ kg at rest and the pair moves at $2$ m/s: $6m=(m+3)2$, so $m=1.5$ kg. Check with energy: before $\tfrac12(1.5)(36)=27$ J, after $\tfrac12(4.5)(4)=9$ J, a loss of $18$ J.

<figure class="graph" id="fig-m7-ke">
<svg viewBox="0 0 560 420" width="100%" role="img" aria-label="A bar chart of kinetic energy. For the coalescence of 4 kg at 6 m/s with 2 kg at rest the energy falls from 72 J to 48 J. For the separation of 2 kg at 6 m/s from 6 kg at rest, ending at minus 3 and plus 3 m/s, it stays at 36 J.">
<g class="panel" data-frame="0 8.5 -6 85 60 40 440 300">
<polygon class="shade" points="111.8,320.2 111.8,82.9 163.5,82.9 163.5,320.2"/>
<polygon class="shade-2" points="173.9,320.2 173.9,162.0 225.6,162.0 225.6,320.2"/>
<polygon class="shade" points="318.8,320.2 318.8,201.5 370.6,201.5 370.6,320.2"/>
<polygon class="shade-2" points="380.9,320.2 380.9,201.5 432.7,201.5 432.7,320.2"/>
<path class="axis" d="M60 320.2H500"/>
<path class="axis" d="M60 340V40"/>
<path class="axis-head" d="M507 320.2L497 315.7L497 324.7Z"/>
<path class="axis-head" d="M60 33L55.5 43L64.5 43Z"/>
<text class="label label-sm" x="504" y="340.2" text-anchor="end"></text>
<text class="label label-sm" x="70" y="44">KE (J)</text>
<path class="tick" d="M56.5 201.5H63.5"/>
<text class="tick-num" x="49" y="205.5" text-anchor="end">36</text>
<path class="tick" d="M56.5 162H63.5"/>
<text class="tick-num" x="49" y="166" text-anchor="end">48</text>
<path class="tick" d="M56.5 82.9H63.5"/>
<text class="tick-num" x="49" y="86.9" text-anchor="end">72</text>
<circle class="point" data-id="b1" cx="137.6" cy="82.9" r="4.6"/>
<circle class="point" data-id="a1" cx="199.8" cy="162" r="4.6"/>
<circle class="point" data-id="b2" cx="344.7" cy="201.5" r="4.6"/>
<circle class="point" data-id="a2" cx="406.8" cy="201.5" r="4.6"/>
<text class="label label-sm" x="137.6" y="338.2" text-anchor="middle">before</text>
<text class="label label-sm" x="199.8" y="338.2" text-anchor="middle">after</text>
<text class="label label-sm" x="344.7" y="338.2" text-anchor="middle">before</text>
<text class="label label-sm" x="406.8" y="338.2" text-anchor="middle">after</text>
<text class="label label-sm label-work" x="168.7" y="358.2" text-anchor="middle">coalescence: loses 24 J</text>
<text class="label label-sm label-work" x="375.8" y="358.2" text-anchor="middle">elastic rebound: no loss</text>
</g>
</svg>
<figcaption><strong>Momentum is always conserved; kinetic energy usually is not.</strong> Coalescing: ½·4·6² = 72 J before, ½·6·4² = 48 J after, a loss of 24 J (as heat and sound). Separating with v_A = −3, v_B = +3: ½·2·6² = 36 J before, ½·2·3² + ½·6·3² = 9 + 27 = 36 J after: no loss, an elastic collision.</figcaption>
</figure>

<figure class="graph graph--wide" id="fig-m7-wall">
<svg viewBox="0 0 740 250" width="100%" role="img" aria-label="A 0.5 kg ball approaching a wall on its right at 8 m/s, then after the impact moving away to the left at 6 m/s. The arrows are at half a unit per metre per second.">
<g class="panel" data-frame="-8 3 -1.5 3.5 30 70 330 130">
<text class="panel-title" x="195" y="58" text-anchor="middle">before</text>
<path class="dim" d="M270 192.2L270 114.2"/>
<path class="dim" d="M90 174L120 174"/>
<path class="dim" d="M120 174L120 148"/>
<path class="dim" d="M120 148L90 148"/>
<path class="dim" d="M90 148L90 174"/>
<path class="guide-arrow" d="M105 129.8L225 129.8"/>
<path class="guide-arrow-head" d="M225 129.8L216.7 133.3L216.7 126.3Z"/>
<text class="label label-sm" x="105" y="165" text-anchor="middle">0.5 kg</text>
<text class="label label-sm" x="165" y="121.8" text-anchor="middle">8 m/s</text>
<text class="label label-sm" x="270" y="208.2" text-anchor="middle">wall</text>
<text class="label label-sm label-work" x="195" y="224" text-anchor="middle">momentum +4 (towards the wall)</text>
</g>
<g class="panel" data-frame="-8 3 -1.5 3.5 390 70 330 130">
<text class="panel-title" x="555" y="58" text-anchor="middle">after</text>
<path class="dim" d="M630 192.2L630 114.2"/>
<path class="dim" d="M570 174L600 174"/>
<path class="dim" d="M600 174L600 148"/>
<path class="dim" d="M600 148L570 148"/>
<path class="dim" d="M570 148L570 174"/>
<path class="guide-arrow" d="M585 129.8L495 129.8"/>
<path class="guide-arrow-head" d="M495 129.8L503.3 126.3L503.3 133.3Z"/>
<text class="label label-sm" x="585" y="165" text-anchor="middle">0.5 kg</text>
<text class="label label-sm" x="540" y="121.8" text-anchor="middle">6 m/s</text>
<text class="label label-sm" x="630" y="208.2" text-anchor="middle">wall</text>
<text class="label label-sm label-work" x="555" y="224" text-anchor="middle">momentum −3;  change = −3 − 4 = −7</text>
</g>
</svg>
<figcaption><strong>A wall reverses the velocity and reverses the momentum.</strong> With the wall to the right as positive: before +0.5 × 8 = +4, after 0.5 × (−6) = −3. The change is −7 kg m s⁻¹; the wall exerts an impulse of 7 N s away from itself. The ball keeps 6/8 = ¾ of its speed.</figcaption>
</figure>

<figure class="graph" id="fig-m7-meeting">
<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="Position against time for two particles approaching each other: A from 0 at 3 m/s and B from 20 m at 2 m/s towards it. The lines cross at t equals 4 at x equals 12. After the collision, as a joined body of momentum zero, the dashed line is flat.">
<g class="panel" data-frame="-0.5 7 -2 24 60 40 440 330">
<path class="axis" d="M60 344.6H500"/>
<path class="axis" d="M89.3 370V40"/>
<path class="axis-head" d="M507 344.6L497 340.1L497 349.1Z"/>
<path class="axis-head" d="M89.3 33L84.8 43L93.8 43Z"/>
<text class="label label-sm" x="504" y="364.6" text-anchor="end">t (s)</text>
<text class="label label-sm" x="99.3" y="44">position (m)</text>
<path class="tick" d="M206.7 341.1V348.1"/>
<text class="tick-num" x="206.7" y="362.6" text-anchor="middle">2</text>
<path class="tick" d="M324 341.1V348.1"/>
<text class="tick-num" x="324" y="362.6" text-anchor="middle">4</text>
<path class="tick" d="M441.3 341.1V348.1"/>
<text class="tick-num" x="441.3" y="362.6" text-anchor="middle">6</text>
<path class="tick" d="M85.8 192.3H92.8"/>
<text class="tick-num" x="78.3" y="196.3" text-anchor="end">12</text>
<path class="tick" d="M85.8 90.8H92.8"/>
<text class="tick-num" x="78.3" y="94.8" text-anchor="end">20</text>
<text class="tick-num" x="81.3" y="361.6" text-anchor="end">0</text>
<path class="guide" d="M324 344.6L324 192.3"/>
<path class="guide" d="M89.3 192.3L324 192.3"/>
<path class="curve" data-fn="line:3,0" d="M89.3 344.6L90.3 344L91.3 343.3L92.3 342.7L93.2 342.1L94.2 341.4L95.2 340.8L96.2 340.2L97.2 339.5L98.1 338.9L99.1 338.3L100.1 337.6L101.1 337L102 336.4L103 335.7L104 335.1L105 334.5L106 333.8L106.9 333.2L107.9 332.6L108.9 331.9L109.9 331.3L110.8 330.7L111.8 330L112.8 329.4L113.8 328.8L114.8 328.1L115.7 327.5L116.7 326.8L117.7 326.2L118.7 325.6L119.6 324.9L120.6 324.3L121.6 323.7L122.6 323L123.6 322.4L124.5 321.8L125.5 321.1L126.5 320.5L127.5 319.9L128.4 319.2L129.4 318.6L130.4 318L131.4 317.3L132.4 316.7L133.3 316.1L134.3 315.4L135.3 314.8L136.3 314.2L137.2 313.5L138.2 312.9L139.2 312.2L140.2 311.6L141.2 311L142.1 310.3L143.1 309.7L144.1 309.1L145.1 308.4L146 307.8L147 307.2L148 306.5L149 305.9L150 305.3L150.9 304.6L151.9 304L152.9 303.4L153.9 302.7L154.8 302.1L155.8 301.5L156.8 300.8L157.8 300.2L158.8 299.6L159.7 298.9L160.7 298.3L161.7 297.7L162.7 297L163.6 296.4L164.6 295.8L165.6 295.1L166.6 294.5L167.6 293.8L168.5 293.2L169.5 292.6L170.5 291.9L171.5 291.3L172.4 290.7L173.4 290L174.4 289.4L175.4 288.8L176.4 288.1L177.3 287.5L178.3 286.9L179.3 286.2L180.3 285.6L181.2 285L182.2 284.3L183.2 283.7L184.2 283.1L185.2 282.4L186.1 281.8L187.1 281.2L188.1 280.5L189.1 279.9L190 279.2L191 278.6L192 278L193 277.3L194 276.7L194.9 276.1L195.9 275.4L196.9 274.8L197.9 274.2L198.8 273.5L199.8 272.9L200.8 272.3L201.8 271.6L202.8 271L203.7 270.4L204.7 269.7L205.7 269.1L206.7 268.5L207.6 267.8L208.6 267.2L209.6 266.6L210.6 265.9L211.6 265.3L212.5 264.7L213.5 264L214.5 263.4L215.5 262.8L216.4 262.1L217.4 261.5L218.4 260.8L219.4 260.2L220.4 259.6L221.3 258.9L222.3 258.3L223.3 257.7L224.3 257L225.2 256.4L226.2 255.8L227.2 255.1L228.2 254.5L229.2 253.9L230.1 253.2L231.1 252.6L232.1 252L233.1 251.3L234 250.7L235 250.1L236 249.4L237 248.8L238 248.2L238.9 247.5L239.9 246.9L240.9 246.2L241.9 245.6L242.8 245L243.8 244.3L244.8 243.7L245.8 243.1L246.8 242.4L247.7 241.8L248.7 241.2L249.7 240.5L250.7 239.9L251.6 239.3L252.6 238.6L253.6 238L254.6 237.4L255.6 236.7L256.5 236.1L257.5 235.5L258.5 234.8L259.5 234.2L260.4 233.6L261.4 232.9L262.4 232.3L263.4 231.7L264.4 231L265.3 230.4L266.3 229.7L267.3 229.1L268.3 228.5L269.2 227.8L270.2 227.2L271.2 226.6L272.2 225.9L273.2 225.3L274.1 224.7L275.1 224L276.1 223.4L277.1 222.8L278 222.1L279 221.5L280 220.9L281 220.2L282 219.6L282.9 219L283.9 218.3L284.9 217.7L285.9 217.1L286.8 216.4L287.8 215.8L288.8 215.2L289.8 214.5L290.8 213.9L291.7 213.2L292.7 212.6L293.7 212L294.7 211.3L295.6 210.7L296.6 210.1L297.6 209.4L298.6 208.8L299.6 208.2L300.5 207.5L301.5 206.9L302.5 206.3L303.5 205.6L304.4 205L305.4 204.4L306.4 203.7L307.4 203.1L308.4 202.5L309.3 201.8L310.3 201.2L311.3 200.6L312.3 199.9L313.2 199.3L314.2 198.7L315.2 198L316.2 197.4L317.2 196.8L318.1 196.1L319.1 195.5L320.1 194.8L321.1 194.2L322 193.6L323 192.9L324 192.3"/>
<path class="curve-2" data-fn="line:-2,20" d="M89.3 90.8L90.3 91.2L91.3 91.6L92.3 92L93.2 92.5L94.2 92.9L95.2 93.3L96.2 93.7L97.2 94.2L98.1 94.6L99.1 95L100.1 95.4L101.1 95.8L102 96.3L103 96.7L104 97.1L105 97.5L106 98L106.9 98.4L107.9 98.8L108.9 99.2L109.9 99.7L110.8 100.1L111.8 100.5L112.8 100.9L113.8 101.3L114.8 101.8L115.7 102.2L116.7 102.6L117.7 103L118.7 103.5L119.6 103.9L120.6 104.3L121.6 104.7L122.6 105.2L123.6 105.6L124.5 106L125.5 106.4L126.5 106.8L127.5 107.3L128.4 107.7L129.4 108.1L130.4 108.5L131.4 109L132.4 109.4L133.3 109.8L134.3 110.2L135.3 110.7L136.3 111.1L137.2 111.5L138.2 111.9L139.2 112.3L140.2 112.8L141.2 113.2L142.1 113.6L143.1 114L144.1 114.5L145.1 114.9L146 115.3L147 115.7L148 116.2L149 116.6L150 117L150.9 117.4L151.9 117.8L152.9 118.3L153.9 118.7L154.8 119.1L155.8 119.5L156.8 120L157.8 120.4L158.8 120.8L159.7 121.2L160.7 121.7L161.7 122.1L162.7 122.5L163.6 122.9L164.6 123.3L165.6 123.8L166.6 124.2L167.6 124.6L168.5 125L169.5 125.5L170.5 125.9L171.5 126.3L172.4 126.7L173.4 127.2L174.4 127.6L175.4 128L176.4 128.4L177.3 128.8L178.3 129.3L179.3 129.7L180.3 130.1L181.2 130.5L182.2 131L183.2 131.4L184.2 131.8L185.2 132.2L186.1 132.7L187.1 133.1L188.1 133.5L189.1 133.9L190 134.3L191 134.8L192 135.2L193 135.6L194 136L194.9 136.5L195.9 136.9L196.9 137.3L197.9 137.7L198.8 138.2L199.8 138.6L200.8 139L201.8 139.4L202.8 139.8L203.7 140.3L204.7 140.7L205.7 141.1L206.7 141.5L207.6 142L208.6 142.4L209.6 142.8L210.6 143.2L211.6 143.7L212.5 144.1L213.5 144.5L214.5 144.9L215.5 145.3L216.4 145.8L217.4 146.2L218.4 146.6L219.4 147L220.4 147.5L221.3 147.9L222.3 148.3L223.3 148.7L224.3 149.2L225.2 149.6L226.2 150L227.2 150.4L228.2 150.8L229.2 151.3L230.1 151.7L231.1 152.1L232.1 152.5L233.1 153L234 153.4L235 153.8L236 154.2L237 154.7L238 155.1L238.9 155.5L239.9 155.9L240.9 156.3L241.9 156.8L242.8 157.2L243.8 157.6L244.8 158L245.8 158.5L246.8 158.9L247.7 159.3L248.7 159.7L249.7 160.2L250.7 160.6L251.6 161L252.6 161.4L253.6 161.8L254.6 162.3L255.6 162.7L256.5 163.1L257.5 163.5L258.5 164L259.5 164.4L260.4 164.8L261.4 165.2L262.4 165.7L263.4 166.1L264.4 166.5L265.3 166.9L266.3 167.3L267.3 167.8L268.3 168.2L269.2 168.6L270.2 169L271.2 169.5L272.2 169.9L273.2 170.3L274.1 170.7L275.1 171.2L276.1 171.6L277.1 172L278 172.4L279 172.8L280 173.3L281 173.7L282 174.1L282.9 174.5L283.9 175L284.9 175.4L285.9 175.8L286.8 176.2L287.8 176.7L288.8 177.1L289.8 177.5L290.8 177.9L291.7 178.3L292.7 178.8L293.7 179.2L294.7 179.6L295.6 180L296.6 180.5L297.6 180.9L298.6 181.3L299.6 181.7L300.5 182.2L301.5 182.6L302.5 183L303.5 183.4L304.4 183.8L305.4 184.3L306.4 184.7L307.4 185.1L308.4 185.5L309.3 186L310.3 186.4L311.3 186.8L312.3 187.2L313.2 187.7L314.2 188.1L315.2 188.5L316.2 188.9L317.2 189.3L318.1 189.8L319.1 190.2L320.1 190.6L321.1 191L322 191.5L323 191.9L324 192.3"/>
<path class="curve-3" data-fn="line:0,12" d="M324 192.3L324.6 192.3L325.2 192.3L325.8 192.3L326.4 192.3L327.1 192.3L327.7 192.3L328.3 192.3L328.9 192.3L329.5 192.3L330.1 192.3L330.7 192.3L331.3 192.3L331.9 192.3L332.6 192.3L333.2 192.3L333.8 192.3L334.4 192.3L335 192.3L335.6 192.3L336.2 192.3L336.8 192.3L337.4 192.3L338.1 192.3L338.7 192.3L339.3 192.3L339.9 192.3L340.5 192.3L341.1 192.3L341.7 192.3L342.3 192.3L342.9 192.3L343.6 192.3L344.2 192.3L344.8 192.3L345.4 192.3L346 192.3L346.6 192.3L347.2 192.3L347.8 192.3L348.4 192.3L349.1 192.3L349.7 192.3L350.3 192.3L350.9 192.3L351.5 192.3L352.1 192.3L352.7 192.3L353.3 192.3L353.9 192.3L354.6 192.3L355.2 192.3L355.8 192.3L356.4 192.3L357 192.3L357.6 192.3L358.2 192.3L358.8 192.3L359.4 192.3L360.1 192.3L360.7 192.3L361.3 192.3L361.9 192.3L362.5 192.3L363.1 192.3L363.7 192.3L364.3 192.3L364.9 192.3L365.6 192.3L366.2 192.3L366.8 192.3L367.4 192.3L368 192.3L368.6 192.3L369.2 192.3L369.8 192.3L370.4 192.3L371.1 192.3L371.7 192.3L372.3 192.3L372.9 192.3L373.5 192.3L374.1 192.3L374.7 192.3L375.3 192.3L375.9 192.3L376.6 192.3L377.2 192.3L377.8 192.3L378.4 192.3L379 192.3L379.6 192.3L380.2 192.3L380.8 192.3L381.4 192.3L382.1 192.3L382.7 192.3L383.3 192.3L383.9 192.3L384.5 192.3L385.1 192.3L385.7 192.3L386.3 192.3L386.9 192.3L387.6 192.3L388.2 192.3L388.8 192.3L389.4 192.3L390 192.3L390.6 192.3L391.2 192.3L391.8 192.3L392.4 192.3L393.1 192.3L393.7 192.3L394.3 192.3L394.9 192.3L395.5 192.3L396.1 192.3L396.7 192.3L397.3 192.3L397.9 192.3L398.6 192.3L399.2 192.3L399.8 192.3L400.4 192.3L401 192.3L401.6 192.3L402.2 192.3L402.8 192.3L403.4 192.3L404.1 192.3L404.7 192.3L405.3 192.3L405.9 192.3L406.5 192.3L407.1 192.3L407.7 192.3L408.3 192.3L408.9 192.3L409.6 192.3L410.2 192.3L410.8 192.3L411.4 192.3L412 192.3L412.6 192.3L413.2 192.3L413.8 192.3L414.4 192.3L415.1 192.3L415.7 192.3L416.3 192.3L416.9 192.3L417.5 192.3L418.1 192.3L418.7 192.3L419.3 192.3L419.9 192.3L420.6 192.3L421.2 192.3L421.8 192.3L422.4 192.3L423 192.3L423.6 192.3L424.2 192.3L424.8 192.3L425.4 192.3L426.1 192.3L426.7 192.3L427.3 192.3L427.9 192.3L428.5 192.3L429.1 192.3L429.7 192.3L430.3 192.3L430.9 192.3L431.6 192.3L432.2 192.3L432.8 192.3L433.4 192.3L434 192.3L434.6 192.3L435.2 192.3L435.8 192.3L436.4 192.3L437.1 192.3L437.7 192.3L438.3 192.3L438.9 192.3L439.5 192.3L440.1 192.3L440.7 192.3L441.3 192.3L441.9 192.3L442.6 192.3L443.2 192.3L443.8 192.3L444.4 192.3L445 192.3L445.6 192.3L446.2 192.3L446.8 192.3L447.4 192.3L448.1 192.3L448.7 192.3L449.3 192.3L449.9 192.3L450.5 192.3L451.1 192.3L451.7 192.3L452.3 192.3L452.9 192.3L453.6 192.3L454.2 192.3L454.8 192.3L455.4 192.3L456 192.3L456.6 192.3L457.2 192.3L457.8 192.3L458.4 192.3L459.1 192.3L459.7 192.3L460.3 192.3L460.9 192.3L461.5 192.3L462.1 192.3L462.7 192.3L463.3 192.3L463.9 192.3L464.6 192.3L465.2 192.3L465.8 192.3L466.4 192.3L467 192.3L467.6 192.3L468.2 192.3L468.8 192.3L469.4 192.3L470.1 192.3L470.7 192.3"/>
<circle class="point" data-id="A0" cx="89.3" cy="344.6" r="4.6"/>
<circle class="point" data-id="B0" cx="89.3" cy="90.8" r="4.6"/>
<circle class="point-key" data-id="meet" cx="324" cy="192.3" r="4.6"/>
<text class="label label-sm" x="214.7" y="286.5" text-anchor="start">A: +3 m/s</text>
<text class="label label-sm" x="214.7" y="139.5" text-anchor="start">B: −2 m/s</text>
<text class="label label-sm label-work" x="334" y="184.3" text-anchor="start">meet at t = 4, x = 12</text>
<text class="label label-sm" x="394.4" y="210.3" text-anchor="start">stuck: p = 6 − 6 = 0</text>
</g>
</svg>
<figcaption><strong>Common clock: closing speed gives the meeting time.</strong> They approach at 3 + 2 = 5 m/s over 20 m, so they meet after 4 s at x = 3 × 4 = 12. If A is 2 kg and B is 3 kg, the total momentum 2(3) + 3(−2) = 0, so after coalescing the pair is at rest at x = 12.</figcaption>
</figure>

<figure class="graph" id="fig-m7-stop">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A velocity–time graph for a 6 kg joined body that leaves the collision at 4 m/s and decelerates at 2 m/s squared on rough ground to rest at t equals 2. The triangle under it, with area 4, is the distance slid.">
<g class="panel" data-frame="-0.5 3 -1 6 60 40 440 300">
<polygon class="shade" points="122.9,297.1 122.9,125.7 374.3,297.1"/>
<path class="axis" d="M60 297.1H500"/>
<path class="axis" d="M122.9 340V40"/>
<path class="axis-head" d="M507 297.1L497 292.6L497 301.6Z"/>
<path class="axis-head" d="M122.9 33L118.4 43L127.4 43Z"/>
<text class="label label-sm" x="504" y="317.1" text-anchor="end">t (s)</text>
<text class="label label-sm" x="132.9" y="44">v (m/s)</text>
<path class="tick" d="M248.6 293.6V300.6"/>
<text class="tick-num" x="248.6" y="315.1" text-anchor="middle">1</text>
<path class="tick" d="M374.3 293.6V300.6"/>
<text class="tick-num" x="374.3" y="315.1" text-anchor="middle">2</text>
<path class="tick" d="M119.4 211.4H126.4"/>
<text class="tick-num" x="111.9" y="215.4" text-anchor="end">2</text>
<path class="tick" d="M119.4 125.7H126.4"/>
<text class="tick-num" x="111.9" y="129.7" text-anchor="end">4</text>
<text class="tick-num" x="114.9" y="314.1" text-anchor="end">0</text>
<path class="curve-2" data-fn="line:-2,4" d="M122.9 125.7L123.9 126.4L125 127.1L126 127.9L127 128.6L128.1 129.3L129.1 130L130.2 130.7L131.2 131.4L132.3 132.1L133.3 132.9L134.4 133.6L135.4 134.3L136.5 135L137.5 135.7L138.6 136.4L139.6 137.1L140.7 137.9L141.7 138.6L142.8 139.3L143.8 140L144.9 140.7L145.9 141.4L147 142.1L148 142.9L149 143.6L150.1 144.3L151.1 145L152.2 145.7L153.2 146.4L154.3 147.1L155.3 147.9L156.4 148.6L157.4 149.3L158.5 150L159.5 150.7L160.6 151.4L161.6 152.1L162.7 152.9L163.7 153.6L164.8 154.3L165.8 155L166.9 155.7L167.9 156.4L169 157.1L170 157.9L171 158.6L172.1 159.3L173.1 160L174.2 160.7L175.2 161.4L176.3 162.1L177.3 162.9L178.4 163.6L179.4 164.3L180.5 165L181.5 165.7L182.6 166.4L183.6 167.1L184.7 167.9L185.7 168.6L186.8 169.3L187.8 170L188.9 170.7L189.9 171.4L191 172.1L192 172.9L193 173.6L194.1 174.3L195.1 175L196.2 175.7L197.2 176.4L198.3 177.1L199.3 177.9L200.4 178.6L201.4 179.3L202.5 180L203.5 180.7L204.6 181.4L205.6 182.1L206.7 182.9L207.7 183.6L208.8 184.3L209.8 185L210.9 185.7L211.9 186.4L213 187.1L214 187.9L215 188.6L216.1 189.3L217.1 190L218.2 190.7L219.2 191.4L220.3 192.1L221.3 192.9L222.4 193.6L223.4 194.3L224.5 195L225.5 195.7L226.6 196.4L227.6 197.1L228.7 197.9L229.7 198.6L230.8 199.3L231.8 200L232.9 200.7L233.9 201.4L235 202.1L236 202.9L237 203.6L238.1 204.3L239.1 205L240.2 205.7L241.2 206.4L242.3 207.1L243.3 207.9L244.4 208.6L245.4 209.3L246.5 210L247.5 210.7L248.6 211.4L249.6 212.1L250.7 212.9L251.7 213.6L252.8 214.3L253.8 215L254.9 215.7L255.9 216.4L257 217.1L258 217.9L259 218.6L260.1 219.3L261.1 220L262.2 220.7L263.2 221.4L264.3 222.1L265.3 222.9L266.4 223.6L267.4 224.3L268.5 225L269.5 225.7L270.6 226.4L271.6 227.1L272.7 227.9L273.7 228.6L274.8 229.3L275.8 230L276.9 230.7L277.9 231.4L279 232.1L280 232.9L281 233.6L282.1 234.3L283.1 235L284.2 235.7L285.2 236.4L286.3 237.1L287.3 237.9L288.4 238.6L289.4 239.3L290.5 240L291.5 240.7L292.6 241.4L293.6 242.1L294.7 242.9L295.7 243.6L296.8 244.3L297.8 245L298.9 245.7L299.9 246.4L301 247.1L302 247.9L303 248.6L304.1 249.3L305.1 250L306.2 250.7L307.2 251.4L308.3 252.1L309.3 252.9L310.4 253.6L311.4 254.3L312.5 255L313.5 255.7L314.6 256.4L315.6 257.1L316.7 257.9L317.7 258.6L318.8 259.3L319.8 260L320.9 260.7L321.9 261.4L323 262.1L324 262.9L325 263.6L326.1 264.3L327.1 265L328.2 265.7L329.2 266.4L330.3 267.1L331.3 267.9L332.4 268.6L333.4 269.3L334.5 270L335.5 270.7L336.6 271.4L337.6 272.1L338.7 272.9L339.7 273.6L340.8 274.3L341.8 275L342.9 275.7L343.9 276.4L345 277.1L346 277.9L347 278.6L348.1 279.3L349.1 280L350.2 280.7L351.2 281.4L352.3 282.1L353.3 282.9L354.4 283.6L355.4 284.3L356.5 285L357.5 285.7L358.6 286.4L359.6 287.1L360.7 287.9L361.7 288.6L362.8 289.3L363.8 290L364.9 290.7L365.9 291.4L367 292.1L368 292.9L369 293.6L370.1 294.3L371.1 295L372.2 295.7L373.2 296.4L374.3 297.1"/>
<circle class="point" data-id="start" cx="122.9" cy="125.7" r="4.6"/>
<circle class="point" data-id="mid" cx="248.6" cy="211.4" r="4.6"/>
<circle class="point-key" data-id="stop" cx="374.3" cy="297.1" r="4.6"/>
<text class="label label-sm" x="156" y="117.7" text-anchor="start">4 m/s straight after impact</text>
<text class="label label-sm label-work" x="141.7" y="275.7" text-anchor="start">area = ½ × 2 × 4 = 4 m</text>
<text class="label label-sm" x="267.1" y="160" text-anchor="start">a = −μg = −2</text>
</g>
</svg>
<figcaption><strong>After the impact, use F = ma and SUVAT with the post-collision velocity.</strong> Friction F = μR = 0.2 × 60 = 12 N, so 6a = −12, a = −2. Then t = 4/2 = 2 s and s = 4²/(2 × 2) = 4 m. The momentum principle fixed the 4 m/s; the forces take over after.</figcaption>
</figure>

<figure class="graph" id="fig-m7-inverse">
<svg viewBox="0 0 560 400" width="100%" role="img" aria-label="A graph of the final speed v equals 6m over (m plus 3) against the mass m of a particle moving at 6 m/s that sticks to a 3 kg particle at rest. The curve rises towards 6 and passes through (1.5, 2), (3, 3) and (9, 4.5).">
<g class="panel" data-frame="-0.5 13 -0.5 7 60 40 440 300">
<path class="axis" d="M60 320H500"/>
<path class="axis" d="M76.3 340V40"/>
<path class="axis-head" d="M507 320L497 315.5L497 324.5Z"/>
<path class="axis-head" d="M76.3 33L71.8 43L80.8 43Z"/>
<text class="label label-sm" x="504" y="340" text-anchor="end">m (kg)</text>
<text class="label label-sm" x="86.3" y="44">v after (m/s)</text>
<path class="tick" d="M174.1 316.5V323.5"/>
<text class="tick-num" x="174.1" y="338" text-anchor="middle">3</text>
<path class="tick" d="M271.9 316.5V323.5"/>
<text class="tick-num" x="271.9" y="338" text-anchor="middle">6</text>
<path class="tick" d="M369.6 316.5V323.5"/>
<text class="tick-num" x="369.6" y="338" text-anchor="middle">9</text>
<path class="tick" d="M72.8 240H79.8"/>
<text class="tick-num" x="65.3" y="244" text-anchor="end">2</text>
<path class="tick" d="M72.8 140H79.8"/>
<text class="tick-num" x="65.3" y="144" text-anchor="end">4.5</text>
<path class="tick" d="M72.8 80H79.8"/>
<text class="tick-num" x="65.3" y="84" text-anchor="end">6</text>
<text class="tick-num" x="68.3" y="337" text-anchor="end">0</text>
<path class="guide" d="M76.3 80L500 80"/>
<path class="guide" d="M125.2 320L125.2 240"/>
<path class="guide" d="M76.3 240L125.2 240"/>
<path class="curve" data-fn="rat:6,0,1,3" d="M76.3 320L76.8 318.8L77.2 317.7L77.7 316.6L78.2 315.5L78.7 314.4L79.1 313.3L79.6 312.2L80.1 311.1L80.5 310L81 309L81.5 307.9L81.9 306.9L82.4 305.9L82.9 304.8L83.4 303.8L83.8 302.8L84.3 301.8L84.8 300.9L85.2 299.9L85.7 298.9L86.2 298L86.7 297L87.1 296.1L87.6 295.1L88.1 294.2L88.5 293.3L89 292.4L89.5 291.5L89.9 290.6L90.4 289.7L90.9 288.8L91.4 288L91.8 287.1L92.3 286.2L92.8 285.4L93.2 284.5L93.7 283.7L94.2 282.9L94.7 282.1L95.1 281.2L95.6 280.4L96.1 279.6L96.5 278.8L97 278L97.5 277.3L98 276.5L98.4 275.7L98.9 274.9L99.4 274.2L99.8 273.4L100.3 272.7L100.8 271.9L101.2 271.2L101.7 270.5L102.2 269.8L102.7 269L103.1 268.3L103.6 267.6L104.1 266.9L104.5 266.2L105 265.5L105.5 264.8L106 264.1L106.4 263.5L106.9 262.8L107.4 262.1L107.8 261.5L108.3 260.8L108.8 260.2L109.3 259.5L109.7 258.9L110.2 258.2L110.7 257.6L111.1 257L111.6 256.3L112.1 255.7L112.5 255.1L113 254.5L113.5 253.9L114 253.3L114.4 252.7L114.9 252.1L115.4 251.5L115.8 250.9L116.3 250.3L116.8 249.7L117.3 249.1L117.7 248.6L118.2 248L118.7 247.4L119.1 246.9L119.6 246.3L120.1 245.8L120.5 245.2L121 244.7L121.5 244.1L122 243.6L122.4 243.1L122.9 242.5L123.4 242L123.8 241.5L124.3 241L124.8 240.4L125.3 239.9L125.7 239.4L126.2 238.9L126.7 238.4L127.1 237.9L127.6 237.4L128.1 236.9L128.6 236.4L129 235.9L129.5 235.4L130 234.9L130.4 234.5L130.9 234L131.4 233.5L131.8 233L132.3 232.6L132.8 232.1L133.3 231.6L133.7 231.2L134.2 230.7L134.7 230.3L135.1 229.8L135.6 229.4L136.1 228.9L136.6 228.5L137 228L137.5 227.6L138 227.2L138.4 226.7L138.9 226.3L139.4 225.9L139.9 225.5L140.3 225L140.8 224.6L141.3 224.2L141.7 223.8L142.2 223.4L142.7 223L143.1 222.5L143.6 222.1L144.1 221.7L144.6 221.3L145 220.9L145.5 220.5L146 220.1L146.4 219.7L146.9 219.4L147.4 219L147.9 218.6L148.3 218.2L148.8 217.8L149.3 217.4L149.7 217.1L150.2 216.7L150.7 216.3L151.2 215.9L151.6 215.6L152.1 215.2L152.6 214.8L153 214.5L153.5 214.1L154 213.7L154.4 213.4L154.9 213L155.4 212.7L155.9 212.3L156.3 212L156.8 211.6L157.3 211.3L157.7 210.9L158.2 210.6L158.7 210.3L159.2 209.9L159.6 209.6L160.1 209.2L160.6 208.9L161 208.6L161.5 208.2L162 207.9L162.4 207.6L162.9 207.3L163.4 206.9L163.9 206.6L164.3 206.3L164.8 206L165.3 205.7L165.7 205.3L166.2 205L166.7 204.7L167.2 204.4L167.6 204.1L168.1 203.8L168.6 203.5L169 203.2L169.5 202.9L170 202.6L170.5 202.3L170.9 202L171.4 201.7L171.9 201.4L172.3 201.1L172.8 200.8L173.3 200.5L173.7 200.2L174.2 199.9L174.7 199.6L175.2 199.3L175.6 199.1L176.1 198.8L176.6 198.5L177 198.2L177.5 197.9L178 197.6L178.5 197.4L178.9 197.1L179.4 196.8L179.9 196.5L180.3 196.3L180.8 196L181.3 195.7L181.8 195.5L182.2 195.2L182.7 194.9L183.2 194.7L183.6 194.4L184.1 194.1L184.6 193.9L185 193.6L185.5 193.4L186 193.1L186.5 192.9L186.9 192.6L187.4 192.3L187.9 192.1L188.3 191.8L188.8 191.6L189.3 191.3L189.8 191.1L190.2 190.8L190.7 190.6L191.2 190.4L191.6 190.1L192.1 189.9L192.6 189.6L193.1 189.4L193.5 189.1L194 188.9L194.5 188.7L194.9 188.4L195.4 188.2L195.9 188L196.3 187.7L196.8 187.5L197.3 187.3L197.8 187L198.2 186.8L198.7 186.6L199.2 186.4L199.6 186.1L200.1 185.9L200.6 185.7L201.1 185.5L201.5 185.2L202 185L202.5 184.8L202.9 184.6L203.4 184.3L203.9 184.1L204.3 183.9L204.8 183.7L205.3 183.5L205.8 183.3L206.2 183.1L206.7 182.8L207.2 182.6L207.6 182.4L208.1 182.2L208.6 182L209.1 181.8L209.5 181.6L210 181.4L210.5 181.2L210.9 181L211.4 180.8L211.9 180.6L212.4 180.4L212.8 180.2L213.3 180L213.8 179.8L214.2 179.6L214.7 179.4L215.2 179.2L215.6 179L216.1 178.8L216.6 178.6L217.1 178.4L217.5 178.2L218 178L218.5 177.8L218.9 177.6L219.4 177.4L219.9 177.2L220.4 177L220.8 176.8L221.3 176.7L221.8 176.5L222.2 176.3L222.7 176.1L223.2 175.9L223.7 175.7L224.1 175.5L224.6 175.4L225.1 175.2L225.5 175L226 174.8L226.5 174.6L226.9 174.5L227.4 174.3L227.9 174.1L228.4 173.9L228.8 173.8L229.3 173.6L229.8 173.4L230.2 173.2L230.7 173L231.2 172.9L231.7 172.7L232.1 172.5L232.6 172.4L233.1 172.2L233.5 172L234 171.8L234.5 171.7L234.9 171.5L235.4 171.3L235.9 171.2L236.4 171L236.8 170.8L237.3 170.7L237.8 170.5L238.2 170.4L238.7 170.2L239.2 170L239.7 169.9L240.1 169.7L240.6 169.5L241.1 169.4L241.5 169.2L242 169.1L242.5 168.9L243 168.7L243.4 168.6L243.9 168.4L244.4 168.3L244.8 168.1L245.3 168L245.8 167.8L246.2 167.7L246.7 167.5L247.2 167.3L247.7 167.2L248.1 167L248.6 166.9L249.1 166.7L249.5 166.6L250 166.4L250.5 166.3L251 166.1L251.4 166L251.9 165.8L252.4 165.7L252.8 165.5L253.3 165.4L253.8 165.3L254.3 165.1L254.7 165L255.2 164.8L255.7 164.7L256.1 164.5L256.6 164.4L257.1 164.2L257.5 164.1L258 164L258.5 163.8L259 163.7L259.4 163.5L259.9 163.4L260.4 163.3L260.8 163.1L261.3 163L261.8 162.8L262.3 162.7L262.7 162.6L263.2 162.4L263.7 162.3L264.1 162.2L264.6 162L265.1 161.9L265.6 161.8L266 161.6L266.5 161.5L267 161.4L267.4 161.2L267.9 161.1L268.4 161L268.8 160.8L269.3 160.7L269.8 160.6L270.3 160.4L270.7 160.3L271.2 160.2L271.7 160L272.1 159.9L272.6 159.8L273.1 159.7L273.6 159.5L274 159.4L274.5 159.3L275 159.2L275.4 159L275.9 158.9L276.4 158.8L276.8 158.7L277.3 158.5L277.8 158.4L278.3 158.3L278.7 158.2L279.2 158L279.7 157.9L280.1 157.8L280.6 157.7L281.1 157.6L281.6 157.4L282 157.3L282.5 157.2L283 157.1L283.4 157L283.9 156.8L284.4 156.7L284.9 156.6L285.3 156.5L285.8 156.4L286.3 156.3L286.7 156.1L287.2 156L287.7 155.9L288.1 155.8L288.6 155.7L289.1 155.6L289.6 155.4L290 155.3L290.5 155.2L291 155.1L291.4 155L291.9 154.9L292.4 154.8L292.9 154.7L293.3 154.5L293.8 154.4L294.3 154.3L294.7 154.2L295.2 154.1L295.7 154L296.2 153.9L296.6 153.8L297.1 153.7L297.6 153.6L298 153.4L298.5 153.3L299 153.2L299.4 153.1L299.9 153L300.4 152.9L300.9 152.8L301.3 152.7L301.8 152.6L302.3 152.5L302.7 152.4L303.2 152.3L303.7 152.2L304.2 152.1L304.6 152L305.1 151.9L305.6 151.8L306 151.6L306.5 151.5L307 151.4L307.5 151.3L307.9 151.2L308.4 151.1L308.9 151L309.3 150.9L309.8 150.8L310.3 150.7L310.7 150.6L311.2 150.5L311.7 150.4L312.2 150.3L312.6 150.2L313.1 150.1L313.6 150L314 149.9L314.5 149.8L315 149.7L315.5 149.6L315.9 149.6L316.4 149.5L316.9 149.4L317.3 149.3L317.8 149.2L318.3 149.1L318.7 149L319.2 148.9L319.7 148.8L320.2 148.7L320.6 148.6L321.1 148.5L321.6 148.4L322 148.3L322.5 148.2L323 148.1L323.5 148L323.9 147.9L324.4 147.8L324.9 147.8L325.3 147.7L325.8 147.6L326.3 147.5L326.8 147.4L327.2 147.3L327.7 147.2L328.2 147.1L328.6 147L329.1 146.9L329.6 146.8L330 146.8L330.5 146.7L331 146.6L331.5 146.5L331.9 146.4L332.4 146.3L332.9 146.2L333.3 146.1L333.8 146L334.3 146L334.8 145.9L335.2 145.8L335.7 145.7L336.2 145.6L336.6 145.5L337.1 145.4L337.6 145.4L338.1 145.3L338.5 145.2L339 145.1L339.5 145L339.9 144.9L340.4 144.8L340.9 144.8L341.3 144.7L341.8 144.6L342.3 144.5L342.8 144.4L343.2 144.3L343.7 144.3L344.2 144.2L344.6 144.1L345.1 144L345.6 143.9L346.1 143.8L346.5 143.8L347 143.7L347.5 143.6L347.9 143.5L348.4 143.4L348.9 143.4L349.3 143.3L349.8 143.2L350.3 143.1L350.8 143L351.2 143L351.7 142.9L352.2 142.8L352.6 142.7L353.1 142.6L353.6 142.6L354.1 142.5L354.5 142.4L355 142.3L355.5 142.3L355.9 142.2L356.4 142.1L356.9 142L357.4 141.9L357.8 141.9L358.3 141.8L358.8 141.7L359.2 141.6L359.7 141.6L360.2 141.5L360.6 141.4L361.1 141.3L361.6 141.3L362.1 141.2L362.5 141.1L363 141L363.5 141L363.9 140.9L364.4 140.8L364.9 140.7L365.4 140.7L365.8 140.6L366.3 140.5L366.8 140.4L367.2 140.4L367.7 140.3L368.2 140.2L368.7 140.2L369.1 140.1L369.6 140L370.1 139.9L370.5 139.9L371 139.8L371.5 139.7L371.9 139.6L372.4 139.6L372.9 139.5L373.4 139.4L373.8 139.4L374.3 139.3L374.8 139.2L375.2 139.2L375.7 139.1L376.2 139L376.7 138.9L377.1 138.9L377.6 138.8L378.1 138.7L378.5 138.7L379 138.6L379.5 138.5L380 138.5L380.4 138.4L380.9 138.3L381.4 138.3L381.8 138.2L382.3 138.1L382.8 138L383.2 138L383.7 137.9L384.2 137.8L384.7 137.8L385.1 137.7L385.6 137.6L386.1 137.6L386.5 137.5L387 137.4L387.5 137.4L388 137.3L388.4 137.2L388.9 137.2L389.4 137.1L389.8 137.1L390.3 137L390.8 136.9L391.2 136.9L391.7 136.8L392.2 136.7L392.7 136.7L393.1 136.6L393.6 136.5L394.1 136.5L394.5 136.4L395 136.3L395.5 136.3L396 136.2L396.4 136.2L396.9 136.1L397.4 136L397.8 136L398.3 135.9L398.8 135.8L399.3 135.8L399.7 135.7L400.2 135.7L400.7 135.6L401.1 135.5L401.6 135.5L402.1 135.4L402.5 135.3L403 135.3L403.5 135.2L404 135.2L404.4 135.1L404.9 135L405.4 135L405.8 134.9L406.3 134.9L406.8 134.8L407.3 134.7L407.7 134.7L408.2 134.6L408.7 134.6L409.1 134.5L409.6 134.4L410.1 134.4L410.6 134.3L411 134.3L411.5 134.2L412 134.1L412.4 134.1L412.9 134L413.4 134L413.8 133.9L414.3 133.8L414.8 133.8L415.3 133.7L415.7 133.7L416.2 133.6L416.7 133.6L417.1 133.5L417.6 133.4L418.1 133.4L418.6 133.3L419 133.3L419.5 133.2L420 133.2L420.4 133.1L420.9 133L421.4 133L421.9 132.9L422.3 132.9L422.8 132.8L423.3 132.8L423.7 132.7L424.2 132.7L424.7 132.6L425.1 132.5L425.6 132.5L426.1 132.4L426.6 132.4L427 132.3L427.5 132.3L428 132.2L428.4 132.2L428.9 132.1L429.4 132L429.9 132L430.3 131.9L430.8 131.9L431.3 131.8L431.7 131.8L432.2 131.7L432.7 131.7L433.1 131.6L433.6 131.6L434.1 131.5L434.6 131.5L435 131.4L435.5 131.4L436 131.3L436.4 131.2L436.9 131.2L437.4 131.1L437.9 131.1L438.3 131L438.8 131L439.3 130.9L439.7 130.9L440.2 130.8L440.7 130.8L441.2 130.7L441.6 130.7L442.1 130.6L442.6 130.6L443 130.5L443.5 130.5L444 130.4L444.4 130.4L444.9 130.3L445.4 130.3L445.9 130.2L446.3 130.2L446.8 130.1L447.3 130.1L447.7 130L448.2 130L448.7 129.9L449.2 129.9L449.6 129.8L450.1 129.8L450.6 129.7L451 129.7L451.5 129.6L452 129.6L452.5 129.5L452.9 129.5L453.4 129.4L453.9 129.4L454.3 129.3L454.8 129.3L455.3 129.2L455.7 129.2L456.2 129.1L456.7 129.1L457.2 129L457.6 129L458.1 128.9L458.6 128.9L459 128.8L459.5 128.8L460 128.7L460.5 128.7L460.9 128.6L461.4 128.6L461.9 128.6L462.3 128.5L462.8 128.5L463.3 128.4L463.7 128.4L464.2 128.3L464.7 128.3L465.2 128.2L465.6 128.2L466.1 128.1L466.6 128.1L467 128L467.5 128L468 127.9L468.5 127.9L468.9 127.9L469.4 127.8L469.9 127.8L470.3 127.7L470.8 127.7L471.3 127.6L471.8 127.6L472.2 127.5L472.7 127.5L473.2 127.4L473.6 127.4L474.1 127.4L474.6 127.3L475 127.3L475.5 127.2L476 127.2L476.5 127.1L476.9 127.1L477.4 127L477.9 127L478.3 126.9L478.8 126.9L479.3 126.9L479.8 126.8L480.2 126.8L480.7 126.7L481.2 126.7L481.6 126.6L482.1 126.6L482.6 126.6L483.1 126.5L483.5 126.5L484 126.4L484.5 126.4L484.9 126.3L485.4 126.3L485.9 126.3L486.3 126.2L486.8 126.2L487.3 126.1L487.8 126.1L488.2 126L488.7 126L489.2 126L489.6 125.9L490.1 125.9L490.6 125.8L491.1 125.8L491.5 125.7L492 125.7L492.5 125.7L492.9 125.6L493.4 125.6L493.9 125.5L494.4 125.5L494.8 125.5L495.3 125.4L495.8 125.4L496.2 125.3L496.7 125.3L497.2 125.2L497.6 125.2L498.1 125.2L498.6 125.1L499.1 125.1L499.5 125L500 125"/>
<circle class="point-key" data-id="given" cx="125.2" cy="240" r="4.6"/>
<circle class="point" data-id="equal" cx="174.1" cy="200" r="4.6"/>
<circle class="point" data-id="heavy" cx="369.6" cy="140" r="4.6"/>
<text class="label label-sm label-work" x="135.2" y="262" text-anchor="start">m = 1.5 gives v = 2</text>
<text class="label label-sm" x="184.1" y="218" text-anchor="start">m = 3: v = 3</text>
<text class="label label-sm" x="500" y="72" text-anchor="end">v = 6 (a very heavy bullet)</text>
</g>
</svg>
<figcaption><strong>Inverse collisions: set up v in terms of the unknown, then use the extra condition.</strong> 6m = (m + 3)v. If v = 2 then 6m = 2m + 6, m = 1.5. The extra fact (here the 18 J of energy lost: 27 − 9) confirms it. The combined speed can never reach the incoming speed 6, because the body at rest always adds some mass.</figcaption>
</figure>

---

## Workflow diagrams

**A — Solving a collision problem**

```mermaid
flowchart TD
    A["Two bodies collide in a straight line"] --> B["Choose a positive direction. Write every velocity with its sign"]
    B --> C{"Do they stick together?"}
    C -->|Yes| D["m1u1 + m2u2 = (m1 + m2)v. One unknown: solve"]
    C -->|"No, they separate"| E["m1u1 + m2u2 = m1v1 + m2v2. Two unknowns"]
    E --> F["Use the extra fact in the question to leave one unknown"]
    F --> G["Solve for the remaining velocity"]
    D --> H["Read each sign: negative means that body now moves the other way"]
    G --> H
    H --> I["Check the bodies do not pass through each other"]
```

---

## Worked examples

### Example 1 — The definition and vector nature of momentum

*A ball of mass $0.5\,\text{kg}$ moves at $6\,\text{m}\,\text{s}^{-1}$. Find its momentum. It is then brought to rest and rebounds, moving at $4\,\text{m}\,\text{s}^{-1}$ in the opposite direction. Find its momentum in this second case.*

$$p_1=0.5\times6=3\,\text{kg}\,\text{m}\,\text{s}^{-1}$$
Taking the original direction as positive, the rebound velocity is $-4\,\text{m}\,\text{s}^{-1}$:
$$p_2=0.5\times(-4)=-2\,\text{kg}\,\text{m}\,\text{s}^{-1}$$
The minus sign shows the momentum now points the opposite way.

### Example 2 — Coalescing bodies, one initially at rest

*A trolley of mass $3\,\text{kg}$ moving at $4\,\text{m}\,\text{s}^{-1}$ collides with a stationary trolley of mass $2\,\text{kg}$, and they couple together. Find their common velocity immediately after the collision.*

$$3\times4+2\times0=(3+2)v \implies 12=5v \implies v=2.4\,\text{m}\,\text{s}^{-1}$$

### Example 3 — Coalescing bodies, both moving in the same direction

*A car of mass $800\,\text{kg}$ moving at $20\,\text{m}\,\text{s}^{-1}$ collides with a car of mass $1200\,\text{kg}$ moving at $5\,\text{m}\,\text{s}^{-1}$ in the same direction just ahead of it, and the two lock together on impact. Find their common velocity immediately after the collision.*

$$800\times20+1200\times5=(800+1200)v \implies 16000+6000=2000v \implies v=\frac{22000}{2000}=11\,\text{m}\,\text{s}^{-1}$$

### Example 4 — Coalescing bodies moving towards each other

*A particle of mass $4\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides head-on with a particle of mass $6\,\text{kg}$ moving at $2\,\text{m}\,\text{s}^{-1}$ in the opposite direction, and they coalesce. Find their common velocity after impact, stating its direction.*

Taking the $4\,\text{kg}$ particle's original direction as positive, the $6\,\text{kg}$ particle's velocity is $-2\,\text{m}\,\text{s}^{-1}$:
$$4\times6+6\times(-2)=(4+6)v \implies 24-12=10v \implies v=1.2\,\text{m}\,\text{s}^{-1}$$
Positive, so the combined mass moves at $1.2\,\text{m}\,\text{s}^{-1}$ in the direction the $4\,\text{kg}$ particle was originally travelling.

### Example 5 — Separating bodies, one final velocity given

*A ball of mass $2\,\text{kg}$ moving at $5\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $3\,\text{kg}$. After the collision, the $2\,\text{kg}$ ball continues in the same direction at $1\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $3\,\text{kg}$ ball after the collision.*

$$2\times5+3\times0=2\times1+3v_2 \implies 10=2+3v_2 \implies v_2=\frac83\approx2.67\,\text{m}\,\text{s}^{-1}$$

### Example 6 — Separating bodies, with a direction reversal

*A ball of mass $1\,\text{kg}$ moving at $8\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $4\,\text{kg}$. After the collision, the $1\,\text{kg}$ ball rebounds, reversing direction, with speed $2\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $4\,\text{kg}$ ball after the collision.*

Taking the $1\,\text{kg}$ ball's original direction as positive, its velocity after rebounding is $-2\,\text{m}\,\text{s}^{-1}$:
$$1\times8+4\times0=1\times(-2)+4v_2 \implies 8=-2+4v_2 \implies 4v_2=10 \implies v_2=2.5\,\text{m}\,\text{s}^{-1}$$
The answer is positive, so the heavy ball moves off in the light ball's original direction. The light ball bounces back, as you would expect.

### Example 7 — Two bodies moving towards each other, separating, with a reversal

*Particles $A$ (mass $3\,\text{kg}$, velocity $5\,\text{m}\,\text{s}^{-1}$) and $B$ (mass $2\,\text{kg}$, velocity $4\,\text{m}\,\text{s}^{-1}$ in the opposite direction) collide directly. After the collision, $A$'s velocity is $1\,\text{m}\,\text{s}^{-1}$ in its original direction. Find $B$'s velocity after the collision, and state whether $B$ has reversed direction.*

Taking $A$'s original direction as positive, $B$'s velocity before impact is $-4\,\text{m}\,\text{s}^{-1}$:
$$3\times5+2\times(-4)=3\times1+2v_B \implies 15-8=3+2v_B \implies 7-3=2v_B \implies v_B=2\,\text{m}\,\text{s}^{-1}$$
$B$'s velocity changed from $-4$ to $+2\,\text{m}\,\text{s}^{-1}$. The sign has flipped, so **yes, $B$ has reversed direction**. It now moves the same way as $A$, and faster ($2>1$), so it stays in front.

---

## Tips & tricks (exam speed)

- **Choose a positive direction and write the sign of every velocity before writing the equation.** A missing minus sign is the most common error in this topic.
- **"Coalesce" means one final velocity, not two.** Watch for "stick together", "move as one" or "couple".
- **If the bodies separate, the question gives you the extra fact you need.** You never need the coefficient of restitution here.
- **A negative final velocity is a real answer.** It means the body has turned round. Do not change it to positive.
- **Momentum is conserved; kinetic energy usually is not.** Most collisions lose some kinetic energy, and you are not asked about it here.
- **Pair each mass with its own velocity.** With four numbers in a question, it is easy to swap them.
- **Check the answer makes sense:** after the collision, the rear body cannot be moving forward faster than the front one.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Forgetting the minus sign** for a body moving against the positive direction.
- **Using the separating equation, with two unknowns, when the bodies actually coalesce.**
- **Looking for a coefficient of restitution equation.** It is not on this syllabus; the extra fact is always given.
- **Dropping the minus sign in the final answer** when a body has turned round.
- **Pairing a mass with the wrong velocity.**
- **Thinking one body's momentum is conserved on its own.** Only the total for the system is conserved.

---

## Checklist of learning and understanding

*The coursebook's own end-of-chapter checklist, copied word for word:*

- A body of mass $m\,\text{kg}$ moving with speed $v\,\text{m}\,\text{s}^{-1}$ has momentum given by $mv$.
- Momentum is conserved in impacts. The total momentum is constant.
- $m_1u_1+m_2u_2=m_1v_1+m_2v_2$

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Momentum $=mv$ | Convert grams to kg; give momentum a **sign** by fixing a positive direction first | Sample Q6, Q8, Q11 |
| Conservation in impacts | Total momentum before $=$ total after, for every collision, coalescence or separation (for example, a coupling breaking) | Sample Q1–Q3 |
| $m_1u_1+m_2u_2=m_1v_1+m_2v_2$ | Substitute *signed* velocities; an unknown velocity that comes out negative has reversed | Sample Q4, Q5, Q7 |
| *(Implied)* Momentum absorbed by a wall/floor | $=$ change in the ball's momentum $=m(v_{\text{after}}-v_{\text{before}})$ with signs | Sample Q10, Q11 |
| *(Implied)* "No further collisions" | Order the particles along the line: each must be no faster (in the positive direction) than the one in front of it | Sample Q9, Q12 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A ball of mass $0.8\,\text{kg}$ moves at $10\,\text{m}\,\text{s}^{-1}$. Find its momentum. It is then brought to rest and rebounds at $3\,\text{m}\,\text{s}^{-1}$ in the opposite direction. Find its new momentum.
*Why it matters:* the absolute baseline skill — computing signed momentum. *Watch out for:* dropping the negative sign on the rebound velocity.

**Q2 — Foundation.** A trolley of mass $5\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides with a stationary trolley of mass $3\,\text{kg}$, and they couple together. Find their common velocity after the collision.
*Why it matters:* direct rehearsal of the single-unknown coalescing case. *Watch out for:* dividing by the wrong mass (using $5\,\text{kg}$ instead of the combined $8\,\text{kg}$).

**Q3 — Intermediate.** A car of mass $1000\,\text{kg}$ moving at $18\,\text{m}\,\text{s}^{-1}$ collides with a car of mass $500\,\text{kg}$ moving at $3\,\text{m}\,\text{s}^{-1}$ in the same direction just ahead, and the two lock together. Find their common velocity immediately after the collision.
*Why it matters:* rehearsal of the coalescing case with both bodies moving, mirroring Example 3. *Watch out for:* adding the masses incorrectly when dividing.

**Q4 — Intermediate.** A particle of mass $5\,\text{kg}$ moving at $4\,\text{m}\,\text{s}^{-1}$ collides head-on with a particle of mass $3\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ in the opposite direction, and they coalesce. Find their common velocity after impact, stating its direction.
*Why it matters:* rehearsal of the coalescing case with bodies approaching from opposite directions, mirroring Example 4. *Watch out for:* forgetting to give the $6\,\text{m}\,\text{s}^{-1}$ particle a negative sign.

**Q5 — Intermediate.** A ball of mass $4\,\text{kg}$ moving at $9\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $2\,\text{kg}$. After the collision, the $4\,\text{kg}$ ball continues in the same direction at $5\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $2\,\text{kg}$ ball after the collision.
*Why it matters:* direct rehearsal of the separating case with a given final velocity. *Watch out for:* substituting the given final velocity for the wrong ball.

**Q6 — Challenge.** A ball of mass $2\,\text{kg}$ moving at $6\,\text{m}\,\text{s}^{-1}$ collides with a stationary ball of mass $8\,\text{kg}$. After the collision, the $2\,\text{kg}$ ball rebounds, reversing direction, with speed $1.5\,\text{m}\,\text{s}^{-1}$. Find the velocity of the $8\,\text{kg}$ ball after the collision.
*Why it matters:* rehearsal of the direction-reversal case, mirroring Example 6, with a bigger mass ratio. *Watch out for:* forgetting the negative sign on the rebounding ball's final velocity before substituting.

**Q7 — Challenge (synthesis).** Particles $P$ (mass $6\,\text{kg}$, velocity $3\,\text{m}\,\text{s}^{-1}$) and $Q$ (mass $4\,\text{kg}$, velocity $5\,\text{m}\,\text{s}^{-1}$ in the opposite direction) collide directly. After the collision, $P$ moves at $0.5\,\text{m}\,\text{s}^{-1}$ in the opposite direction to its original motion. Find $Q$'s velocity after the collision, and state whether $Q$ has reversed direction.
*Why it matters:* the hardest question type in this chapter — combining an opposite-direction approach with a possible reversal, mirroring Example 7. *Watch out for:* comparing $Q$'s final velocity's sign to its *original* sign to correctly decide whether a reversal occurred.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $p_1=0.8\times10=8\,\text{kg}\,\text{m}\,\text{s}^{-1}$. Rebound velocity $=-3\,\text{m}\,\text{s}^{-1}$: $p_2=0.8\times(-3)=-2.4\,\text{kg}\,\text{m}\,\text{s}^{-1}$.

**A2.** $5\times6+3\times0=(5+3)v \implies 30=8v \implies v=3.75\,\text{m}\,\text{s}^{-1}$.

**A3.** $1000\times18+500\times3=(1000+500)v \implies 18000+1500=1500v \implies v=\dfrac{19500}{1500}=13\,\text{m}\,\text{s}^{-1}$.

**A4.** Taking the $5\,\text{kg}$ particle's direction as positive, the $3\,\text{kg}$ particle's velocity is $-6\,\text{m}\,\text{s}^{-1}$:
$$5\times4+3\times(-6)=(5+3)v \implies 20-18=8v \implies v=0.25\,\text{m}\,\text{s}^{-1}$$
Positive, so the combined mass moves at $0.25\,\text{m}\,\text{s}^{-1}$ in the direction the $5\,\text{kg}$ particle was originally travelling.

**A5.** $4\times9+2\times0=4\times5+2v_2 \implies 36=20+2v_2 \implies v_2=8\,\text{m}\,\text{s}^{-1}$.

**A6.** Rebound velocity of the $2\,\text{kg}$ ball is $-1.5\,\text{m}\,\text{s}^{-1}$:
$$2\times6+8\times0=2\times(-1.5)+8v_2 \implies 12=-3+8v_2 \implies 8v_2=15 \implies v_2=1.875\,\text{m}\,\text{s}^{-1}$$

**A7.** Take $P$'s original direction as positive. $Q$'s velocity before impact is $-5\,\text{m}\,\text{s}^{-1}$, and $P$'s velocity after impact is $-0.5\,\text{m}\,\text{s}^{-1}$:
$$6\times3+4\times(-5)=6\times(-0.5)+4v_Q \implies -2=-3+4v_Q \implies v_Q=0.25\,\text{m}\,\text{s}^{-1}$$
$Q$'s velocity changed from $-5$ to $+0.25\,\text{m}\,\text{s}^{-1}$. The sign has flipped, so **yes, $Q$ has reversed direction**. (Check: $P$ now moves back at $0.5$ and $Q$ moves forward at $0.25$, so they move apart and do not pass through each other.)

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 5 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Single collision, one unknown

**Seen in:** Q1, Q4, Q6, Q7

**Spot it:** Two bodies, one collision, one unknown velocity or mass.

**Workflow**

1. Sketch the bodies before and after. Choose the positive direction
2. Write every velocity with its sign
3. Write: total momentum before = total momentum after
4. Solve. A negative answer means that body moves the other way

**Trap:** Leaving a velocity positive when the body moves the other way.

### Type B — Coalescence and separation

**Seen in:** Q2, Q3

**Spot it:** Bodies join and move as one, or one body splits in two (a coupling breaks).

**Workflow**

1. Joining: the bodies share one velocity after
2. Splitting: the bodies share one velocity before
3. Write: total momentum before = total momentum after
4. Use SUVAT afterwards if the question asks about later motion

**Trap:** Using only one body's mass for the combined particle.

### Type C — Collision with an extra condition

**Seen in:** Q5

**Spot it:** 'Same speed but opposite directions', or a given speed ratio.

**Workflow**

1. Write both unknown speeds using one letter
2. Choose directions that are possible: the bodies cannot pass through each other
3. Write the momentum equation and solve
4. If a speed could be either direction, try both and reject the one that breaks a condition

**Trap:** Choosing directions that would make the bodies pass through each other.

### Type D — Momentum with falls, bounces and walls

**Seen in:** Q8, Q10, Q11

**Spot it:** A collision happens mid-flight, or a ball hits a floor or wall.

**Workflow**

1. Use SUVAT to find the velocities just before the impact
2. Momentum given to a wall or floor = the size of the ball's change in momentum, $m(v_{\text{after}}-v_{\text{before}})$ with signs
3. For two balls, write: total momentum before = total momentum after
4. Use SUVAT again for the motion after the impact

**Trap:** Subtracting speeds instead of adding when the ball reverses.

### Type E — Several collisions; no further impacts

**Seen in:** Q9, Q12

**Spot it:** A chain of collisions and a question about ranges or 'no further collisions'.

**Workflow**

1. Take the collisions in time order
2. Write a momentum equation for each collision, using the given conditions
3. Where only a speed is given, try both directions
4. No further collisions means each body is no faster (forwards) than the one in front
5. Write those conditions as inequalities and solve

**Trap:** Forgetting the condition that the first collision must actually lead to the second.

---

## Sample questions (coursebook end-of-chapter set)

These are the coursebook's end-of-chapter questions, in the original order (12 questions). Each has a **Workflow** (the steps to follow) and a hidden **Worked solution**. Try the question yourself before you open the solution. Take $g=10\,\text{m}\,\text{s}^{-2}$.

*Exam codes:* a code such as 9709/41/M/J/15 means syllabus 9709, paper 41, the May/June exams, 2015. O/N means October/November, and F/M means February/March.

```mermaid
flowchart TD
    A[Sketch before and after; fix + direction] --> B[Write every velocity with its sign; unknowns as +v]
    B --> C[Total momentum before = total momentum after]
    C --> D{Extra condition given?}
    D -- coalesce --> E[One common velocity after]
    D -- speed ratio / same speed --> F[Decide directions; test each sign case]
    D -- none --> G[Solve for the unknown]
    E --> H{Further motion?}
    F --> H
    G --> H
    H -- yes --> I[SUVAT / F = ma between impacts]
    H -- no more impacts? --> J[Check ordering: rear particle not faster than the one ahead]
```

### Sample Q1 — Simple collision

Particle $A$ moves across a smooth horizontal surface in a straight line. Particle $A$ has mass $4\,\text{kg}$ and speed $3\,\text{m}\,\text{s}^{-1}$. Particle $B$, which has mass $6\,\text{kg}$, is at rest on the surface. Particle $A$ collides with particle $B$. After the collision $A$ is at rest and $B$ moves away from $A$ with speed $u\,\text{m}\,\text{s}^{-1}$. Find the value of $u$. **[3]**

**Workflow** — conservation of momentum, one unknown.

<details>
<summary>Worked solution</summary>

$4(3)=6u \Rightarrow u=2$.

</details>

### Sample Q2 — Coalescence, head-on

Two particles, $A$ and $B$, have masses of $3\,\text{kg}$ and $2\,\text{kg}$, respectively. They are moving along a straight horizontal line towards each other. Each particle is moving with a speed of $4\,\text{m}\,\text{s}^{-1}$ when they collide. The particles coalesce to form a single particle. Find the speed of the combined particle. **[3]**

**Workflow**
1. $A$'s direction positive: $B$'s velocity is $-4$.
2. $3(4)+2(-4)=5v$.

<details>
<summary>Worked solution</summary>

$v=\dfrac{12-8}5=0.8\,\text{m}\,\text{s}^{-1}$ in $A$'s original direction.

</details>

### Sample Q3 — Train coupling breaks

A train consists of a locomotive, of $40\,000\,\text{kg}$, pulling four coaches, each of mass $50\,000\,\text{kg}$. The train is travelling at $5\,\text{m}\,\text{s}^{-1}$ along a straight horizontal line when the coupling between the second and third coaches breaks. The locomotive and the first two coaches continue at $7\,\text{m}\,\text{s}^{-1}$. The rear two coaches then decelerate at a constant rate to come to rest after travelling $100\,\text{m}$. Work out how long it takes from when the coupling breaks to when the rear two coaches come to rest. **[4]**

**Workflow**
1. Separation is the reverse of coalescence: momentum still conserved.
2. Rear coaches' speed $v$; then $s=\tfrac12(u+v)t$ with final speed $0$.

<details>
<summary>Worked solution</summary>

$240\,000(5)=140\,000(7)+100\,000v \Rightarrow v=2.2\,\text{m}\,\text{s}^{-1}$.
$100=\tfrac12(2.2)t \Rightarrow t\approx90.9\,\text{s}$.

</details>

### Sample Q4 — Moving apart after impact

Particle $A$ has mass $4\,\text{kg}$. It moves with speed $3\,\text{m}\,\text{s}^{-1}$ in a straight line on a smooth horizontal surface. Particle $B$ has mass $6\,\text{kg}$ and is at rest on the surface. Particle $A$ collides with particle $B$. After the collision, $A$ and $B$ move away from each other with speeds $v\,\text{m}\,\text{s}^{-1}$ and $4v\,\text{m}\,\text{s}^{-1}$, as shown in the diagram ($A$ moving back, $B$ moving on). Find the value of $v$. **[4]**

**Workflow** — signs: $A$ after $=-v$, $B$ after $=+4v$.

<details>
<summary>Worked solution</summary>

$12=-4v+24v=20v \Rightarrow v=0.6$.

</details>

### Sample Q5 — Same speed, opposite directions

Two balls are travelling towards one another along the $x$-axis. The first ball has mass $2\,\text{kg}$ and is travelling at $3\,\text{m}\,\text{s}^{-1}$ in the positive $x$-direction. The second ball has mass $5\,\text{kg}$ and is travelling at $1\,\text{m}\,\text{s}^{-1}$ in the negative $x$-direction. The balls collide and after the collision the balls are travelling at the same speed but in opposite directions. Work out the speed of the balls after the collision. **[4]**

**Workflow**
1. Total momentum before.
2. After: first ball $-w$, second ball $+w$ (they cannot pass through each other).

<details>
<summary>Worked solution</summary>

$6-5=1=-2w+5w=3w \Rightarrow w=\tfrac13\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q6 — Find the mass from coalescence

Two particles, $A$ and $B$, are moving in a straight line on a smooth horizontal surface. $A$ has mass $m\,\text{kg}$ and is moving with velocity $5\,\text{m}\,\text{s}^{-1}$; $B$ has mass $0.2\,\text{kg}$ and is moving with velocity $2\,\text{m}\,\text{s}^{-1}$.

**a.** Find, in terms of $m$, an expression for the total momentum of $A$ and $B$. **[1]**

**b.** Particle $A$ collides with particle $B$ and they coalesce to form a single particle, $C$. Particle $C$ has velocity $3\,\text{m}\,\text{s}^{-1}$. Find the value of $m$. **[3]**

**Workflow** — (a) sum of $mv$; (b) equate with $(m+0.2)(3)$.

<details>
<summary>Worked solution</summary>

**a.** $5m+0.4$ N s.

**b.** $5m+0.4=3m+0.6 \Rightarrow m=0.1$.

</details>

### Sample Q7 — $A$ continues, find $B$

Two particles, $A$ and $B$, have masses of $3\,\text{kg}$ and $2\,\text{kg}$, respectively. They are moving along a straight horizontal line towards each other. Each particle is moving with a speed of $4\,\text{m}\,\text{s}^{-1}$ when they collide. After the collision, particle $A$ moves in the same direction as before the collision but with speed $0.4\,\text{m}\,\text{s}^{-1}$. Find the speed of $B$ after the collision. **[4]**

**Workflow** — $A$'s direction positive; $B$ after $=v_B$ (expect positive: $B$ must now move ahead of $A$).

<details>
<summary>Worked solution</summary>

$12-8=3(0.4)+2v_B \Rightarrow v_B=1.4\,\text{m}\,\text{s}^{-1}$ (in $A$'s original direction).

</details>

### Sample Q8 — Two balls meet in mid-air *(Proof)*

Ball $X$ has mass $0.03\,\text{kg}$. It falls vertically from rest from a window that is $30\,\text{m}$ above the ground. Ball $Y$ has mass $0.01\,\text{kg}$. At the same time that ball $X$ starts to fall, ball $Y$ is projected vertically upwards from ground level directly towards ball $X$. The initial speed of ball $Y$ is $20\,\text{m}\,\text{s}^{-1}$ vertically upwards.

**a.** Find the downward momentum of each ball just before they meet. **[3]**

**b.** The balls coalesce and the combined object falls to the ground. Show that the combined object reaches the ground $2.68$ seconds after ball $X$ started to fall. **[5]**

**Workflow**
1. Meet when the distances fallen/risen add to $30$: $5t^2+(20t-5t^2)=30$.
2. Velocities then; downward momentum (upward motion gives a negative downward momentum).
3. Coalesce → common velocity; then free fall from the meeting height.

<details>
<summary>Worked solution</summary>

**a.** $20t=30 \Rightarrow t=1.5\,\text{s}$. $X$: $15\,\text{m}\,\text{s}^{-1}$ down → $0.45\,\text{N s}$ down. $Y$: $20-15=5\,\text{m}\,\text{s}^{-1}$ up → $-0.05\,\text{N s}$ downward (that is, $0.05$ upward).

**b.** $0.04v=0.45-0.05 \Rightarrow v=10\,\text{m}\,\text{s}^{-1}$ down, at height $30-11.25=18.75\,\text{m}$.
$18.75=10t+5t^2 \Rightarrow t=\dfrac{-2+\sqrt{19}}2\approx1.18\,\text{s}$. Total $1.5+1.18=2.68\,\text{s}$. ✓

</details>

### Sample Q9 — Range of $m$ *(Proof)*

Three balls, $A$, $B$ and $C$, are in that order in a straight line on a smooth horizontal surface. $A$ has mass $0.4\,\text{kg}$ and is moving at $4\,\text{m}\,\text{s}^{-1}$ towards $B$. $B$ has mass $m\,\text{kg}$ and is stationary. $C$ has mass $0.25\,\text{kg}$ and is moving at $0.8\,\text{m}\,\text{s}^{-1}$ away from $B$. $A$ hits $B$ and then $B$ hits $C$. There are no further impacts. $A$ and $C$ now each have a speed of $1\,\text{m}\,\text{s}^{-1}$ and are both moving in directions away from $B$. Find the range of possible values of $m$. **[8]**

**Workflow**
1. Impact 1: $1.6=0.4(-1)+mu$ → $mu$.
2. Impact 2: $mu+0.25(0.8)=mw+0.25(1)$ → $mw$.
3. Conditions: $B$ catches $C$, so $u>0.8$; no further impact, so $-1\le w\le1$.

<details>
<summary>Worked solution</summary>

$mu=2$, $mw=1.95$.
$u=\dfrac2m>0.8 \Rightarrow m<2.5$; $w=\dfrac{1.95}m\le1 \Rightarrow m\ge1.95$ ($w>0>-1$ automatically, so $A$ is never caught).
$1.95\le m<2.5$.

</details>

### Sample Q10 — Bouncing ball *(Modelling)*

A ball of mass $0.6\,\text{kg}$ is dropped from a height of $1.8\,\text{m}$ onto a solid floor. Each time the ball bounces on the floor it loses $10\%$ of its speed.

**a.** Work out how much momentum was absorbed by the floor in the first bounce. **[3]**

**b.** Show that the ball first fails to reach a height of $1\,\text{m}$ after the third bounce. **[4]**

**Workflow**
1. Impact speed $\sqrt{2gh}$; rebound speed $\times0.9$.
2. Momentum absorbed $=$ change in the ball's momentum (directions reverse — add magnitudes).
3. Height after bounce $n$: $\dfrac{(6\times0.9^n)^2}{2g}$.

<details>
<summary>Worked solution</summary>

**a.** Impact $6\,\text{m}\,\text{s}^{-1}$ down, rebound $5.4\,\text{m}\,\text{s}^{-1}$ up. Change $=0.6(6+5.4)=6.84\,\text{N s}$ (the floor receives $6.84\,\text{N s}$ downwards). *(The loss in the size of the momentum is $0.6(6-5.4)=0.36$ N s — make sure you know which one a question wants.)*

**b.** Heights: $\dfrac{5.4^2}{20}=1.46$, $\dfrac{4.86^2}{20}=1.18$, $\dfrac{4.374^2}{20}=0.957<1$. First below $1\,\text{m}$ after the third bounce. ✓

</details>

### Sample Q11 — Ball, ball and wall

Ball $X$ has mass $30\,\text{g}$ and is moving at $0.51\,\text{m}\,\text{s}^{-1}$. The direction in which $X$ is travelling is taken as the positive direction. Ball $Y$ has mass $60\,\text{g}$ and is stationary. Ball $X$ collides with ball $Y$ and, after the impact, ball $X$ moves at $0.01\,\text{m}\,\text{s}^{-1}$ in the positive direction. Ball $Y$ then hits a wall and rebounds with half the speed with which it hit the wall.

**a.** Work out how much momentum was absorbed by the wall. **[5]**

**b.** After rebounding from the wall, ball $Y$ goes on to hit ball $X$. Explain why ball $X$ must be travelling in the negative direction after being hit by ball $Y$. **[2]**

**c.** After this impact ball $X$ has speed $0.15\,\text{m}\,\text{s}^{-1}$. Find the final velocity of ball $Y$. **[3]**

**Workflow**
1. Grams → kg. First impact → $v_Y$.
2. Wall: $v_Y\to-\tfrac12v_Y$; absorbed $=m\,|\Delta v|$.
3. (b) Total momentum before the second impact is negative; $Y$ is on the positive side of $X$ and cannot pass through it.

<details>
<summary>Worked solution</summary>

**a.** $0.03(0.51)=0.03(0.01)+0.06v_Y \Rightarrow v_Y=0.25$. Rebound $-0.125$. Absorbed $=0.06(0.25+0.125)=0.0225\,\text{N s}$.

**b.** Total momentum $=0.03(0.01)+0.06(-0.125)=-0.0072<0$. After impact $Y$ stays on the positive side of $X$, so $v_Y\ge v_X$; if $v_X\ge0$ then $v_Y\ge0$ too and the total would be $\ge0$ — contradiction. So $X$ moves in the negative direction.

**c.** $-0.0072=0.03(-0.15)+0.06v_Y \Rightarrow v_Y=-0.045\,\text{m}\,\text{s}^{-1}$ (that is, $0.045\,\text{m}\,\text{s}^{-1}$ in the negative direction).

</details>

### Sample Q12 — Three-ball sequence *(Proof)*

Balls $X$, $Y$ and $Z$ lie at rest on a smooth horizontal surface, with $Y$ between $X$ and $Z$. Balls $X$ and $Z$ each have mass $2\,\text{kg}$ and ball $Y$ has mass $1\,\text{kg}$. Ball $X$ is given a velocity of $1\,\text{m}\,\text{s}^{-1}$ towards ball $Y$. Balls $X$ and $Y$ collide. After this collision the speed of ball $Y$ is three times the speed of ball $X$. Ball $Y$ goes on to collide with ball $Z$. After this collision the speed of ball $Y$ is the same as the speed of ball $X$, and the speed of ball $Z$ is twice the speed of ball $Y$. Finally ball $Y$ collides with ball $X$ again. After this collision the speed of ball $Y$ is twice the speed of ball $X$, and the speed of ball $Z$ is four times the speed of ball $Y$. Show that the balls are now all travelling in the same direction and that no further collisions occur. **[10]**

**Workflow**
1. Each collision: momentum equation + the given speed ratio; **test both sign cases** and keep the one consistent with every stated condition.
2. Finish by listing the final velocities in positional order $X,Y,Z$.

<details>
<summary>Worked solution</summary>

**1st ($X$–$Y$):** $2=2v_X+3v_X \Rightarrow v_X=0.4$, $v_Y=1.2$.
**2nd ($Y$–$Z$):** $1.2=v_Y'+2v_Z$ with $|v_Y'|=0.4$, $v_Z=0.8$. $v_Y'=+0.4$ gives $v_Z=0.4\ne0.8$ ✗; $v_Y'=-0.4$ gives $v_Z=0.8$ ✓. So $Y$ rebounds at $0.4$.
**3rd ($Y$–$X$):** momentum $2(0.4)+1(-0.4)=0.4$. Speed of $Y=\tfrac{0.8}4=0.2$, speed of $X=0.1$; $2(0.1)+0.2=0.4$ ✓ with both positive.
Final: $X=0.1$, $Y=0.2$, $Z=0.8$ (all positive). Each ball is faster than the one behind it, so no further collisions occur. ✓

</details>

---

## Spaced recall

Revisit this chapter after **1 day**, **3 days** and **7 days**.

Each time, redo these questions from memory, without looking at the notes: **Q4, Q6, Q7**.

They cover:

- bodies that stick together after approaching from opposite directions
- a body that reverses direction after separating
- checking whether a reversal has really happened

These question types are where sign errors are most common, so they repay repeated practice.

## Further reading / real past-paper practice

- [Examplicity — Momentum and collisions (9709 revision guide)](https://revision.examplicity.org/mathematics/9709/momentum-and-collisions) — diagram-led summary of the same sub-topics.
- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* above come from the coursebook's chapter-end pages. The checklist is copied word for word. The questions are in their original order, with Cambridge past-paper codes where the coursebook gives them. The workflows and worked solutions are written for this repo. Every numerical answer was worked out again, using $g=10\,\text{m}\,\text{s}^{-2}$. The examples and practice set earlier in the file are new questions written in the same style.

---

**This is chapter 7 of 9 in Mechanics (Paper 4).** Next up: **Chapter 8 — Work and energy**.
