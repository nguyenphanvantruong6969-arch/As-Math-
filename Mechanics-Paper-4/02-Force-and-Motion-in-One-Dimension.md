# Chapter 2 — Force and motion in one dimension

**Paper:** Mechanics (9709/4) · **Coursebook chapter 2** (of 9) · **Cambridge 9709 syllabus reference:** part of 4.4 Newton's laws of motion — the introduction to the three laws, mass/weight, and straight-line ($1$D) applications of $F=ma$. *(Resolving forces in two dimensions and equilibrium is [Chapter 3](03-Forces-in-Two-Dimensions.md); friction specifically is [Chapter 4](04-Friction.md); connected particles are [Chapter 5](05-Connected-Particles.md).)*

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

---

## Concept breakdown — smallest step first

### Step 1 — Newton's three laws of motion

**First law:** an object stays at rest, or keeps moving at constant velocity, unless a resultant force acts on it. (The **resultant** force is the single force that has the same effect as all the forces together.)

**Second law:** for an object of constant mass $m$, resultant force $F=ma$. The acceleration points in the same direction as the resultant force. You will use this law in almost every question.

**Third law:** if body $A$ pushes or pulls body $B$, then $B$ pushes or pulls $A$ with a force of the same size in the opposite direction. The two forces act on **two different bodies**. For example, a particle presses down on the ground, and the ground presses up on the particle with an equal force (see Example 1 for a common mix-up).

### Step 2 — Mass and weight

**Mass** ($m$, in kilograms) is the amount of matter in an object. It does not depend on gravity.

**Weight** ($W$, in newtons) is the pull of gravity on that mass:
$$W=mg$$
On this paper, take $g=10\,\text{m}\,\text{s}^{-2}$ unless the question says otherwise.

### Step 3 — The equation of motion in one dimension

For an object moving along one straight line:
1. Choose **one** positive direction.
2. Add the forces pointing that way. Subtract the forces pointing the other way. This gives the resultant force, $F_{\text{net}}$.
3. Write $F_{\text{net}}=ma$ and solve for the unknown.
$$F_{\text{net}}=ma$$

### Step 4 — Vertical motion under constant forces

For an object moving straight up or down (a lift on a cable, or a falling stone), use the same method along the vertical line. Choose "up" or "down" as positive, give every force a sign, and solve.

### Step 5 — General straight-line motion under several forces

Sometimes several forces act along the same line: a driving force, a pull and a resistance. You just get more terms in $F_{\text{net}}$. A resistance given as a number is subtracted from the forces that push the object along. (A resistance worked out from a coefficient of friction, $F=\mu R$, belongs to [Chapter 4](04-Friction.md).)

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

### Example 1 — Newton's third law: the classic trap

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

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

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
*Why it matters:* tests genuine understanding of the third law, not just the formula. *Watch out for:* naming a force that acts on the book instead of the floor/table pair.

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

**A1.** The force exerted by the **floor on the table** (equal magnitude, opposite direction) — a third-law pair always acts on the two bodies directly interacting, here the table and the floor, not the book.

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

Transcribed from the coursebook's chapter-end exercise in the original order (17 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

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

**c.** At maximum speed the driving force equals the resistance. The same engines give a *higher* top speed underwater, so the resistance at a given speed must be smaller underwater (no surface waves); resistance also changes with speed, so it is not constant anyway.

</details>

### Sample Q7 — Diver

A diver of mass $60\,\text{kg}$ dives from a height of $10\,\text{m}$ into a swimming pool. Through the air there is resistance of $50\,\text{N}$.

**a.** Find the speed at which the diver enters the water.

*(Any further part of this question was cut off in the source screenshot.)*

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

**b.** The explosive for the firework has a fuse that burns at a rate of $12\,\text{mm}$ per second. Find how long the fuse … *(the rest of this part was cut off in the source screenshot; the natural reading is "…needs to be for the firework to explode at its maximum height")*.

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

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q1, Q4, and Q7 cold (correctly identifying a Newton's third-law pair, the vertical-motion sign convention, and multiple same-direction forces — the question types most likely to catch out a sign or conceptual error on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 2 of 9 in Mechanics (Paper 4).** Next up: **Chapter 3 — Forces in two dimensions**.
