# Chapter 9 — The work–energy principle and power

**Paper:** Mechanics (9709/4) · **Coursebook chapter 9** (of 9, the final chapter) · **Cambridge 9709 syllabus reference:** the power part of 4.5 Energy, work and power — power as the rate of doing work, $P=Fv$, and applications combining power with the work–energy principle from [Chapter 8](08-Work-and-Energy.md).

### Syllabus checklist → where it's covered in this file

| Syllabus objective (from 4.5) | Covered in |
|---|---|
| Power as the rate at which a force does work; average power $=\dfrac{\text{work done}}{\text{time taken}}$; $P=Fv$ | Steps 1–2 |
| Solve problems involving, e.g., the instantaneous acceleration of a car moving on a hill against a resistance | Step 4 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Average power | $P=\dfrac{\text{work done}}{\text{time taken}}$ |
| Instantaneous power, force acting in the direction of motion | $P=Fv$ |
| Constant power | does **not** mean constant force — $F=P/v$ changes as $v$ changes |
| Work done by an engine over time $t$ at (average) power $P$ | $W=Pt$ — feed straight into [Chapter 8's](08-Work-and-Energy.md) energy balance |
| Car at **constant speed** | driving force $=$ resistance ($+\,mg\sin\theta$ if travelling up an incline; $-\,mg\sin\theta$ if down), since $a=0$ |
| Car on a hill, given constant power $P$ at speed $v$ | driving force $F=\dfrac Pv$; then $F-\text{resistance}-mg\sin\theta=ma$ (uphill; $+mg\sin\theta$ if downhill) |

---

## Why this matters

This final chapter is the capstone of the whole Mechanics course: it takes [Chapter 8's](08-Work-and-Energy.md) work–energy principle and combines it with a genuinely new idea — power — while reusing the inclined-plane resolving from [Chapter 3](03-Forces-in-Two-Dimensions.md)/[Chapter 4](04-Friction.md) and the $F=ma$ method from [Chapter 2](02-Force-and-Motion-in-One-Dimension.md) one final time.

**Connections to other chapters:**
- **Chapter 8 (Work and energy)** — the work–energy principle applies unchanged; power simply gives you a new way to find the work done ($W=Pt$) or the driving force ($F=P/v$) that feeds into it.
- **Chapters 2–4 (Force and motion, Forces in two dimensions, Friction)** — the "car on a hill" application needs precisely the inclined-plane $F=ma$ resolving built across those chapters, once the driving force is found from power.

---

## Concept breakdown — smallest step first

### Step 1 — Power: the rate of doing work

**Power** is the rate at which a force does work. **Average power** over a time interval:
$$P=\frac{\text{work done}}{\text{time taken}}$$

### Step 2 — Instantaneous power, and why constant power ≠ constant force

For a force acting **in the direction of motion** at the instant the particle has speed $v$:
$$P=Fv$$
A subtlety worth flagging immediately: **constant power does *not* mean constant force** — if a vehicle's engine works at constant power $P$, its driving force $F=P/v$ actually *decreases* as its speed *increases* (and vice versa), unlike the constant-force problems of earlier chapters (Example 3).

### Step 3 — Combining power with the work–energy principle

Since $P=\dfrac{\text{work done}}{\text{time taken}}$, the work done by an engine working at (average) power $P$ for a time $t$ is simply $W=Pt$. This feeds directly into [Chapter 8's](08-Work-and-Energy.md) energy balance — e.g. work done by the engine, minus work done against any resistance, equals the gain in kinetic energy (Examples 4–5).

### Step 4 — Application: a car on a hill against a resistance

Combining Steps 1–2 with Newton's second law: given a vehicle's constant power $P$, its speed $v$ at some instant, and a resistance to motion, find the **instantaneous acceleration** by:
1. finding the driving force at that instant: $F=\dfrac Pv$;
2. resolving along the direction of travel: if travelling **up** a hill of angle $\theta$, the weight contributes a component $mg\sin\theta$ **against** the motion; if travelling **down**, it contributes **with** the motion;
3. applying $F=ma$ to the resultant of driving force, resistance, and (if on a hill) the weight's component along the slope (Examples 6–8).

---

## Workflow diagrams

**A — What formula do I need: energy, or power?**

```mermaid
flowchart TD
    A["Work-energy / power problem"] --> B{"What's being asked?"}
    B -->|"Rate at which work is done"| C{"Given work and time, or force and velocity?"}
    C -->|"Work and time"| D["Average power P = work done / time taken"]
    C -->|"Force and velocity, force along the direction of motion"| E["Instantaneous power P = Fv"]
    B -->|"Work done over a known time, to feed into an energy balance"| F["W = Pt, then use Chapter 8's work-energy principle"]
    E --> G{"Also asked for acceleration (e.g. a car on a hill)?"}
    G -->|Yes| H["See Diagram B"]
```

**B — A car on a hill against a resistance**

```mermaid
flowchart TD
    A["Car with constant power P, speed v, on a hill"] --> B["Driving force F = P / v"]
    B --> C{"Travelling up, or down, the hill?"}
    C -->|Up| D["F − resistance − mg sinθ = ma"]
    C -->|Down| E["F − resistance + mg sinθ = ma"]
    D --> F["Solve for a"]
    E --> F
```

---

## Worked examples

### Example 1 — Average power

*A crane does $15\,000\,\text{J}$ of work raising a load in $20\,\text{s}$. Find the average power developed.*

$$P=\frac{15\,000}{20}=750\,\text{W}$$

### Example 2 — Instantaneous power, finding a driving force

*A car engine produces a constant power of $20\,\text{kW}$ while the car travels at a constant $25\,\text{m}\,\text{s}^{-1}$ on a level road. Find the driving force at this speed.*

$$F=\frac Pv=\frac{20\,000}{25}=800\,\text{N}$$

### Example 3 — Constant power, changing force

*A car engine works at a constant power of $24\,\text{kW}$. Find the driving force when the car travels at (a) $10\,\text{m}\,\text{s}^{-1}$, (b) $20\,\text{m}\,\text{s}^{-1}$.*

(a) $F=\dfrac{24\,000}{10}=2400\,\text{N}$. (b) $F=\dfrac{24\,000}{20}=1200\,\text{N}$ — the driving force **halves** as the speed **doubles**, confirming that constant power does not mean constant force.

### Example 4 — Power and the work–energy principle, no resistance

*A car of mass $900\,\text{kg}$ starts from rest on a smooth, level road. Its engine works at an average power of $18\,\text{kW}$ for $10\,\text{s}$. Find its speed at the end of the $10\,\text{s}$.*

Work done by the engine: $W=Pt=18\,000\times10=180\,000\,\text{J}$. Since the road is smooth and level (no GPE change, no resistance), this all becomes KE:
$$180\,000=\tfrac12(900)v^2-0 \implies v^2=\frac{360\,000}{900}=400 \implies v=20\,\text{m}\,\text{s}^{-1}$$

### Example 5 — Power and the work–energy principle, with resistance

*A car of mass $900\,\text{kg}$ starts from rest and its engine works at an average power of $18\,\text{kW}$ for $10\,\text{s}$, during which it travels $150\,\text{m}$ against a constant resistance of $300\,\text{N}$. Find its speed at the end of the $10\,\text{s}$.*

Work done by the engine: $18\,000\times10=180\,000\,\text{J}$. Work done against resistance: $300\times150=45\,000\,\text{J}$.
$$\text{net work}=180\,000-45\,000=135\,000\,\text{J}=\tfrac12(900)v^2 \implies v^2=300 \implies v=\sqrt{300}\approx17.3\,\text{m}\,\text{s}^{-1}$$

### Example 6 — Constant speed: finding the resistance

*A car of mass $1000\,\text{kg}$ travels at a constant $15\,\text{m}\,\text{s}^{-1}$ along a level road, engine working at $6\,\text{kW}$. Find the resistance to motion.*

At constant speed, $a=0$, so the driving force exactly balances the resistance:
$$F=\frac{6000}{15}=400\,\text{N} \implies \text{resistance}=400\,\text{N}$$

### Example 7 — Capstone: a car on a hill against a resistance (uphill)

*A car of mass $1000\,\text{kg}$ has an engine working at a constant power of $24\,\text{kW}$. The car is moving at $12\,\text{m}\,\text{s}^{-1}$ up a hill for which $\sin\theta=0.05$, against a constant resistance of $400\,\text{N}$. Find the car's instantaneous acceleration.*

Driving force: $F=\dfrac{24\,000}{12}=2000\,\text{N}$.
$$2000-400-1000(10)(0.05)=2000-400-500=1100\,\text{N} \implies a=\frac{1100}{1000}=1.1\,\text{m}\,\text{s}^{-2}$$

### Example 8 — A car on a hill, downhill

*A car of mass $1200\,\text{kg}$ has an engine working at a constant power of $15\,\text{kW}$. The car is moving at $10\,\text{m}\,\text{s}^{-1}$ **down** a hill for which $\sin\theta=0.04$, against a constant resistance of $350\,\text{N}$. Find the car's instantaneous acceleration.*

Driving force: $F=\dfrac{15\,000}{10}=1500\,\text{N}$. Travelling downhill, the weight's component now acts **with** the motion:
$$1500+1200(10)(0.04)-350=1500+480-350=1630\,\text{N} \implies a=\frac{1630}{1200}\approx1.36\,\text{m}\,\text{s}^{-2}$$

---

## Tips & tricks (exam speed)

- **Constant power does not mean constant force.** As speed changes, so does $F=P/v$ — don't reuse a single "driving force" value across a change in speed within the same problem (Example 3).
- **"Constant speed" is a shortcut to the resistance/driving-force relationship** — at $a=0$, the driving force exactly balances resistance (plus any along-slope weight component), no full $F=ma$ solving needed (Example 6).
- **For a car on a hill, always identify uphill vs. downhill before writing the equation** — the weight's component along the slope switches from opposing to assisting the motion.
- **$W=Pt$ turns a power-and-time problem into an ordinary work–energy problem** — once you have the work done, [Chapter 8's](08-Work-and-Energy.md) methods apply unchanged.
- **Watch your units**: $1\,\text{kW}=1000\,\text{W}$ — a factor-of-1000 slip is an easy mistake under time pressure.
- **Sign errors for $mg\sin\theta$** are the single most common mistake in "car on a hill" problems: always match the sign to the actual direction of travel (opposing uphill, assisting downhill).

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Treating a constant-power engine as if it produced a constant force**, especially when the car's speed changes during the motion.
- **Omitting the weight's component along the slope** ($mg\sin\theta$) in a car-on-a-hill problem, effectively solving it as if the road were flat.
- **Getting the sign of $mg\sin\theta$ backwards**: subtracting it when travelling downhill (where it should help), or adding it when travelling uphill (where it should oppose).
- **Forgetting that "constant speed" means zero acceleration**, and instead trying to solve a full (unnecessary) $F=ma$ equation.
- **Mixing up $W=Pt$ (work from power and time) with $P=Fv$ (power from force and velocity)** — use whichever the given quantities actually support.
- **Mixing up kW and W** when substituting a given power into a formula.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- The work–energy principle states that for *any* motion: increase in kinetic energy $=$ total work done by all forces
$$\tfrac12mv^2-\tfrac12mu^2=\textstyle\sum Fs$$
where the 'total work done' is the sum of the work done by forces with a component in the direction of motion (forces that speed up the motion) minus the work done against forces with a component in the direction opposing the motion (forces that slow down the motion).
- The work–energy principle can also be written as: increase in mechanical energy $=$ total work done by forces that act to speed the body up $-$ total work done by forces that act to slow the body down. (In both cases 'forces' excludes the weight of the body.)
- Kinetic energy and potential energy are types of mechanical energy. Other forms of energy (heat, light, sound, chemical, electrical, nuclear etc.) are non-mechanical energy.
- A consequence of the work–energy principle is that for a system of conservative forces the total mechanical energy is constant. We call this conservation of mechanical energy.
- Power is measured in Watts. The power of an engine, in watts, is the rate at which that engine can work: power $=$ work done $\div$ time taken
- The power of an engine is also the product of the driving force of the engine and the velocity in the direction of the driving force: power $=Fv$, where $F$ is the driving force of the engine.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| $\Delta\text{KE}=\sum Fs$ | Replace a SUVAT + $F=ma$ calculation by a single energy equation, e.g. to get $v$ in terms of distance | Sample Q3, Q5, Q7 |
| Mechanical-energy form | $\Delta(\text{KE}+\text{GPE})=$ WD by driving force $-$ WD against resistance (weight handled through GPE, not as a work term) | Sample Q9, Q11, Q12 |
| Mechanical vs non-mechanical energy | "Loss of mechanical energy" $=$ work done against friction/resistance (becomes heat, sound…) | Sample Q10 |
| Conservation of mechanical energy | No resistance/driving force ⇒ KE $+$ GPE constant | Sample Q2(b) |
| $P=W/t$ | Average power from work and time | Quick-reference box |
| $P=Fv$ | $F=P/v$ is the driving force; then $F-R-mg\sin\alpha=ma$; maximum speed when $a=0$ | Sample Q1, Q4, Q6, Q8 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A pump does $24\,000\,\text{J}$ of work raising water in $15\,\text{s}$. Find the average power developed.
*Why it matters:* the absolute baseline application of average power. *Watch out for:* nothing tricky — just confirm units come out in watts.

**Q2 — Foundation.** A car engine produces a constant power of $18\,\text{kW}$ while travelling at a constant $20\,\text{m}\,\text{s}^{-1}$. Find the driving force.
*Why it matters:* direct rehearsal of $P=Fv$, mirroring Example 2. *Watch out for:* forgetting to convert kW to W before dividing.

**Q3 — Intermediate.** A car engine works at a constant power of $30\,\text{kW}$. Find the driving force when the car travels at (a) $12\,\text{m}\,\text{s}^{-1}$, (b) $24\,\text{m}\,\text{s}^{-1}$.
*Why it matters:* a second rehearsal of the constant-power-changing-force idea, mirroring Example 3. *Watch out for:* assuming the force stays the same because the power does.

**Q4 — Intermediate.** A car of mass $800\,\text{kg}$ starts from rest on a smooth, level road. Its engine works at an average power of $16\,\text{kW}$ for $8\,\text{s}$. Find its speed at the end of the $8\,\text{s}$.
*Why it matters:* rehearsal of combining $W=Pt$ with the work–energy principle, mirroring Example 4. *Watch out for:* forgetting to double before dividing when solving for $v$.

**Q5 — Intermediate.** A car of mass $1100\,\text{kg}$ starts from rest and its engine works at an average power of $22\,\text{kW}$ for $12\,\text{s}$, during which it travels $200\,\text{m}$ against a constant resistance of $250\,\text{N}$. Find its speed at the end of the $12\,\text{s}$.
*Why it matters:* rehearsal of the combined power-plus-resistance energy balance, mirroring Example 5. *Watch out for:* forgetting to subtract the work done against resistance before solving for $v$.

**Q6 — Challenge.** A car of mass $1250\,\text{kg}$ travels at a constant $18\,\text{m}\,\text{s}^{-1}$ along a level road, engine working at $9\,\text{kW}$. Find the resistance to motion.
*Why it matters:* rehearsal of the constant-speed shortcut, mirroring Example 6. *Watch out for:* trying to apply $F=ma$ with a nonzero acceleration by mistake.

**Q7 — Challenge (synthesis).** A car of mass $950\,\text{kg}$ has an engine working at a constant power of $19\,\text{kW}$, moving at $10\,\text{m}\,\text{s}^{-1}$ up a hill for which $\sin\theta=0.06$, against a constant resistance of $300\,\text{N}$. Find its instantaneous acceleration.
*Why it matters:* the hardest question type in this chapter — the full uphill synthesis, mirroring Example 7. *Watch out for:* forgetting the $mg\sin\theta$ term entirely.

**Q8 — Challenge (synthesis).** A car of mass $1050\,\text{kg}$ has an engine working at a constant power of $14\,\text{kW}$, moving at $8\,\text{m}\,\text{s}^{-1}$ **down** a hill for which $\sin\theta=0.05$, against a constant resistance of $320\,\text{N}$. Find its instantaneous acceleration.
*Why it matters:* the downhill contrast case, mirroring Example 8. *Watch out for:* using the wrong sign for $mg\sin\theta$ — it should assist, not oppose, the motion here.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $P=\dfrac{24\,000}{15}=1600\,\text{W}$.

**A2.** $F=\dfrac{18\,000}{20}=900\,\text{N}$.

**A3.** (a) $F=\dfrac{30\,000}{12}=2500\,\text{N}$. (b) $F=\dfrac{30\,000}{24}=1250\,\text{N}$.

**A4.** $W=16\,000\times8=128\,000\,\text{J}=\tfrac12(800)v^2 \implies v^2=320 \implies v=\sqrt{320}\approx17.9\,\text{m}\,\text{s}^{-1}$.

**A5.** Work by engine $=22\,000\times12=264\,000\,\text{J}$. Work against resistance $=250\times200=50\,000\,\text{J}$. Net $=214\,000\,\text{J}=\tfrac12(1100)v^2 \implies v^2\approx389.1 \implies v\approx19.7\,\text{m}\,\text{s}^{-1}$.

**A6.** $F=\dfrac{9000}{18}=500\,\text{N}=\text{resistance}$ (since $a=0$).

**A7.** $F=\dfrac{19\,000}{10}=1900\,\text{N}$. $mg\sin\theta=950(10)(0.06)=570\,\text{N}$.
$$1900-300-570=1030\,\text{N} \implies a=\frac{1030}{950}\approx1.08\,\text{m}\,\text{s}^{-2}$$

**A8.** $F=\dfrac{14\,000}{8}=1750\,\text{N}$. $mg\sin\theta=1050(10)(0.05)=525\,\text{N}$.
$$1750+525-320=1955\,\text{N} \implies a=\frac{1955}{1050}\approx1.86\,\text{m}\,\text{s}^{-2}$$

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 3 types. Learn the type's workflow, then use the question numbers to practise it (12 questions in total).

### Type A — Power and driving force

**Seen in:** Q1, Q4, Q6, Q8

**Spot it:** An engine's power in W or kW, with a speed.

**Workflow**

1. Driving force $F=P/v$
2. $F-R-mg\sin\alpha=ma$
3. Max speed or constant speed ⇒ $a=0$
4. Two situations ⇒ two equations; solve together

**Trap:** Using kW without converting to W.

### Type B — Work–energy for a single body

**Seen in:** Q3, Q5, Q9, Q10

**Spot it:** A body moves a distance under constant forces; find a speed or relation.

**Workflow**

1. KE gain = WD by driving − WD against resistance − GPE gain
2. Express each term with the distance $x$
3. Rearrange for $v$, $k$ or the angle

**Trap:** Counting the weight as a work term AND as GPE.

### Type C — Work–energy for connected particles

**Seen in:** Q2, Q7, Q11, Q12

**Spot it:** Two particles joined by a string; use energy instead of $F=ma$.

**Workflow**

1. Treat the particles and string as one system: tension does no net work
2. KE gain of both particles
3. GPE lost by one minus GPE gained by the other
4. Subtract the work against friction
5. Solve for $v$; then free motion if the string slackens

**Trap:** Using only one particle's mass in the kinetic energy.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (12 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A{What is given?} -- power P and speed v --> B[Driving force F = P / v]
    B --> C[F - resistance - m g sin alpha = m a]
    C --> D{Max speed?}
    D -- yes --> E[Set a = 0, solve for v]
    A -- forces and distances --> F[Work-energy: gain in KE + gain in GPE = WD by driving - WD against resistance]
    F --> G{Connected particles?}
    G -- yes --> H[Use the whole system: tension does no net work]
    G -- no --> I[Solve for v, x, angle or force]
    H --> I
```

### Sample Q1 — Two accelerations, find $P$ and $R$ (9709/43/M/J/11 Q2)

A car of mass $1250\,\text{kg}$ is travelling along a straight horizontal road with its engine working at a constant rate of $P\,\text{W}$. The resistance to the car's motion is constant and equal to $R\,\text{N}$. When the speed of the car is $19\,\text{m}\,\text{s}^{-1}$ its acceleration is $0.6\,\text{m}\,\text{s}^{-2}$, and when the speed of the car is $30\,\text{m}\,\text{s}^{-1}$ its acceleration is $0.16\,\text{m}\,\text{s}^{-2}$. Find the values of $P$ and $R$. **[6]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q2 June 2011*

**Workflow** — at each speed: $\dfrac Pv-R=ma$; two simultaneous equations.

<details>
<summary>Worked solution</summary>

$\dfrac P{19}-R=750$, $\dfrac P{30}-R=200$. Subtract: $P\left(\tfrac1{19}-\tfrac1{30}\right)=550 \Rightarrow P=28\,500$. $R=1500-750=750$.

</details>

### Sample Q2 — How close to the pulley? *(Problem solving)*

Particle $X$, of mass $2\,\text{kg}$, and particle $Y$, of mass $m\,\text{kg}$, are attached to the ends of a light inextensible string of length $4.8\,\text{m}$. The string passes over a fixed small smooth pulley and hangs vertically either side of the pulley. Particle $X$ is held at ground level, $3\,\text{m}$ below the pulley. Particle $X$ is released and rises while particle $Y$ descends to the ground.

**a.** Find an expression, in terms of $m$, for the tension in the string while both particles are moving. **[2]**

**b.** Use the work–energy principle to find how close particle $X$ gets to the pulley in the subsequent motion. **[2]**

**Workflow**
1. Geometry: $Y$'s side is $1.8\,\text{m}$ ⇒ $Y$ starts $1.2\,\text{m}$ above the ground.
2. (a) $a=\dfrac{(m-2)g}{m+2}$; $T=2(g+a)$.
3. (b) Energy for the system over $1.2\,\text{m}$ → $v^2$; then $X$ rises freely a further $v^2/2g$.

<details>
<summary>Worked solution</summary>

**a.** $T=2g\left(1+\dfrac{m-2}{m+2}\right)=\dfrac{40m}{m+2}\,\text{N}$.

**b.** $\tfrac12(m+2)v^2=10m(1.2)-20(1.2) \Rightarrow v^2=\dfrac{24(m-2)}{m+2}$. Extra rise $=\dfrac{v^2}{20}=\dfrac{1.2(m-2)}{m+2}$.
Closest distance $=1.8-\dfrac{1.2(m-2)}{m+2}=\dfrac{0.6m+6}{m+2}\,\text{m}$ (for $m>2$).

</details>

### Sample Q3 — Van up a slope: $v$ in terms of $x$

A van of mass $1500\,\text{kg}$ starts from rest. It is driven in a straight line up a slope inclined at angle $\alpha$ to the horizontal, where $\sin\alpha=\tfrac1{10}$. The driving force of the engine is $2000\,\text{N}$ and the non-gravitational resistances total $350\,\text{N}$ throughout the motion. The speed of the van is $v\,\text{m}\,\text{s}^{-1}$ when it has travelled $x\,\text{m}$ from the start. Use the work–energy principle to find $v$ in terms of $x$. **[6]**

**Workflow** — KE gain $=$ driving WD $-$ resistance WD $-$ GPE gain ($mgx\sin\alpha$).

<details>
<summary>Worked solution</summary>

$750v^2=2000x-350x-1500x=150x \Rightarrow v=\sqrt{\dfrac x5}$.

</details>

### Sample Q4 — Speed from power and acceleration *(Modelling)*

A car of mass $1000\,\text{kg}$ travels in a straight line up a slope inclined at angle $\alpha$ to the horizontal, where $\sin\alpha=0.05$. The non-gravitational resistances are $200\,\text{N}$ throughout the motion.

**a.** When the power produced by the engine is $50\,\text{kW}$, the car is accelerating at $1.2\,\text{m}\,\text{s}^{-2}$. Find the speed of the car at this instant. **[4]**

**b.** What would happen to the speed if the mass of the car increased? **[1]**

**c.** What would happen to the speed if the power produced by the engine decreased? **[1]**

**Workflow** — $F=ma+R+mg\sin\alpha$; $v=P/F$.

<details>
<summary>Worked solution</summary>

**a.** $F=1200+200+500=1900\,\text{N}$; $v=\dfrac{50\,000}{1900}\approx26.3\,\text{m}\,\text{s}^{-1}$.

**b.** A larger mass needs a larger driving force for the same acceleration, so (same power) the speed would be lower.

**c.** Lower power with the same force needed ⇒ lower speed.

</details>

### Sample Q5 — Truck: find $k$ in $x=kv^2$

A truck of mass $3000\,\text{kg}$ starts from rest. It is driven in a straight line up a slope inclined at angle $\alpha$ to the horizontal, where $\sin\alpha=0.08$. The driving force of the engine is $7000\,\text{N}$ and the non-gravitational resistances total $4000\,\text{N}$ throughout the motion. The speed of the truck is $v\,\text{m}\,\text{s}^{-1}$ when it has travelled $x\,\text{m}$ from the start. Find, to 3 significant figures, the value of $k$ for which $x=kv^2$. **[6]**

**Workflow** — same structure as Q3.

<details>
<summary>Worked solution</summary>

$1500v^2=7000x-4000x-2400x=600x \Rightarrow x=2.5v^2$, so $k=2.50$.

</details>

### Sample Q6 — Maximum speed and power used

A car of mass $1200\,\text{kg}$ is driven along a straight horizontal road against a resistance of $5000\,\text{N}$. The engine has a maximum power output of $100\,\text{kW}$.

**a.** Find the maximum speed the car can reach. **[2]**

**b.** Find the power being used when the car is travelling at a speed of $15\,\text{m}\,\text{s}^{-1}$ and accelerating at $-2\,\text{m}\,\text{s}^{-2}$. **[4]**

**Workflow** — max speed: $a=0$ ⇒ $F=R$, $v=P/R$. Otherwise $F=R+ma$, $P=Fv$.

<details>
<summary>Worked solution</summary>

**a.** $v=\dfrac{100\,000}{5000}=20\,\text{m}\,\text{s}^{-1}$.

**b.** $F=5000+1200(-2)=2600\,\text{N}$; $P=2600(15)=39\,000\,\text{W}=39\,\text{kW}$.

</details>

### Sample Q7 — Box up a rough slope, block hanging

A box of mass $2\,\text{kg}$ is pulled up a rough slope by a rope. The rope passes over a smooth pulley and is attached, at the other end, to a block of mass $4\,\text{kg}$ with that end of the rope hanging vertically. The slope is inclined at $20^\circ$ to the horizontal and the coefficient of friction between the slope and the box is $0.3$. The system is released from rest. Use the work–energy principle to find the speed of the box when it has moved $1\,\text{m}$ up the slope. **[6]**

**Workflow** — system KE gain $=$ GPE loss of block $-$ GPE gain of box $-$ WD against friction.

<details>
<summary>Worked solution</summary>

$\tfrac12(6)v^2=40-20\sin20^\circ-0.3(20\cos20^\circ)=40-6.84-5.64=27.52 \Rightarrow v^2=9.17 \Rightarrow v\approx3.03\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q8 — Car down a hill at constant speed

A car of mass $1600\,\text{kg}$ travels down a straight road inclined at an angle $\theta$ to the horizontal. The power produced by the engine is $24\,\text{kW}$ and the non-gravitational resistance is a constant $1600\,\text{N}$.

**a.** Find the driving force when the car is travelling at a constant $20\,\text{m}\,\text{s}^{-1}$. **[2]**

**b.** Find the value of $\sin\theta$. **[4]**

**Workflow** — $F=P/v$; constant speed ⇒ $F+mg\sin\theta=R$.

<details>
<summary>Worked solution</summary>

**a.** $F=\dfrac{24\,000}{20}=1200\,\text{N}$. **b.** $1200+16\,000\sin\theta=1600 \Rightarrow \sin\theta=0.025$.

</details>

### Sample Q9 — Lorry from $O$ to $B$ (9709/41/M/J/15 Q4)

A lorry of mass $14\,000\,\text{kg}$ moves along a road starting from rest at a point $O$. It reaches a point $A$, and then continues to a point $B$ which it reaches with a speed of $24\,\text{m}\,\text{s}^{-1}$. The part $OA$ of the road is straight and horizontal and has length $400\,\text{m}$. The part $AB$ of the road is straight and is inclined downwards at an angle of $\theta^\circ$ to the horizontal and has length $300\,\text{m}$.

**a.** For the motion from $O$ to $B$, find the gain in kinetic energy of the lorry and express its loss in potential energy in terms of $\theta$. **[3]**

The resistance to the motion of the lorry is $4800\,\text{N}$ and the work done by the driving force of the lorry from $O$ to $B$ is $5000\,\text{kJ}$.

**b.** Find the value of $\theta$. **[3]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q4 June 2015*

**Workflow** — KE gain; GPE loss $=mg(300\sin\theta)$; energy equation over the whole $700\,\text{m}$.

<details>
<summary>Worked solution</summary>

**a.** KE gain $=\tfrac12(14\,000)(576)=4\,032\,000\,\text{J}$; GPE loss $=42\,000\,000\sin\theta\,\text{J}$.

**b.** $4\,032\,000=5\,000\,000+42\,000\,000\sin\theta-4800(700) \Rightarrow \sin\theta=0.05695 \Rightarrow \theta\approx3.3$.

</details>

### Sample Q10 — Block dragged by a rope at $30^\circ$

A block of mass $25\,\text{kg}$ is dragged across a rough horizontal floor, using a rope that makes an angle of $30^\circ$ with the floor. The coefficient of friction between the floor and the block is $0.25$. The tension in the rope is $T\,\text{N}$ and air resistance can be ignored. After travelling a distance of $5\,\text{m}$, the speed of the box has increased by $2\,\text{m}\,\text{s}^{-1}$.

**a.** Find the work done against friction, in terms of $T$. **[3]**

**b.** Use the work–energy principle to find, in terms of $T$, the average of the initial and final speeds. **[4]**

**Workflow**
1. $R=250-T\sin30^\circ$; friction $=0.25R$; WD $=5\times$ friction.
2. $\tfrac12m(v^2-u^2)=\tfrac12m(v-u)(v+u)$ with $v-u=2$ ⇒ brings in the average $\tfrac{u+v}2$.

<details>
<summary>Worked solution</summary>

**a.** $5\times0.25(250-0.5T)=312.5-0.625T\,\text{J}$.

**b.** $\tfrac12(25)(2)(u+v)=50\cdot\tfrac{u+v}2=5T\cos30^\circ-(312.5-0.625T)$
$\Rightarrow \dfrac{u+v}2=\dfrac{(4\sqrt3+1)T}{80}-6.25\approx0.0991T-6.25$.

</details>

### Sample Q11 — Rough plane and hanging block (9709/42/M/J/14 Q5)

A light inextensible rope has a block $A$ of mass $5\,\text{kg}$ attached at one end, and a block $B$ of mass $16\,\text{kg}$ attached at the other end. The rope passes over a smooth pulley which is fixed at the top of a rough plane inclined at an angle of $30^\circ$ to the horizontal. Block $A$ is held at rest at the bottom of the plane and block $B$ hangs below the pulley (see diagram). The coefficient of friction between $A$ and the plane is $\tfrac1{\sqrt3}$. Block $A$ is released from rest and the system starts to move. When each of the blocks has moved a distance of $x\,\text{m}$ each has speed $v\,\text{m}\,\text{s}^{-1}$.

**a.** Write down the gain in kinetic energy of the system in terms of $v$. **[1]**

**b.** Find in terms of $x$ the loss of gravitational potential energy of the system. **[2]**

**c.** Find in terms of $x$ the work done against the frictional force. **[3]**

**d.** Show that $21v^2=220x$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 42 Q5 June 2014*

**Workflow** — KE of both blocks; GPE: $B$ loses $16gx$, $A$ gains $5gx\sin30^\circ$; friction $=\mu(5g\cos30^\circ)$; combine.

<details>
<summary>Worked solution</summary>

**a.** $\tfrac12(21)v^2=10.5v^2$. **b.** $160x-25x=135x$. **c.** $F=\tfrac1{\sqrt3}(25\sqrt3)=25\,\text{N}$ ⇒ $25x$.
**d.** $10.5v^2=135x-25x=110x \Rightarrow 21v^2=220x$. ✓

</details>

### Sample Q12 — Particles on a triangular wedge *(Problem solving)*

Particle $W$, of mass $3\,\text{kg}$, and particle $X$, of mass $5\,\text{kg}$, are attached to the ends of a light, inextensible string of length $4\,\text{m}$. The string passes over a small smooth pulley fixed at the top of a fixed triangular wedge, $ABC$. The angles $BAC$ and $BCA$ are each $45^\circ$ and the side $AC$ is fixed to horizontal ground. The distance from $A$ to $C$ is $3\sqrt2\,\text{m}$. Surface $AB$ is smooth and surface $BC$ is rough, with coefficient of friction $\tfrac1{\sqrt8}$. Particle $W$ is held at the bottom of the slope $AB$ and is then gently released.

**a.** Find the work done against friction when particle $X$ moves a distance $x\,\text{m}$. **[3]**

**b.** Find the change in the total potential energy when particle $X$ moves a distance $x\,\text{m}$. **[3]**

**c.** Use the work–energy principle to find the speed of the particles when particle $X$ reaches the ground at $C$. **[2]**

**d.** Explain why the work done by the tension does not need to be included in the work–energy calculation. **[1]**

**Workflow**
1. Geometry: $AB=BC=3\,\text{m}$; $W$'s part of the string is $3\,\text{m}$ ⇒ $X$ starts $1\,\text{m}$ from $B$, i.e. $2\,\text{m}$ from $C$.
2. Friction on $X$: $\mu(50\cos45^\circ)$.
3. GPE: $X$ loses $50x\sin45^\circ$, $W$ gains $30x\sin45^\circ$.
4. System KE at $x=2$ $=$ net GPE loss $-$ WD against friction.

<details>
<summary>Worked solution</summary>

**a.** $F=\tfrac1{\sqrt8}\cdot\tfrac{50}{\sqrt2}=12.5\,\text{N}$ ⇒ $12.5x\,\text{J}$.

**b.** Decrease of $50x\tfrac{\sqrt2}2-30x\tfrac{\sqrt2}2=10\sqrt2\,x\approx14.1x\,\text{J}$.

**c.** $\tfrac12(8)v^2=20\sqrt2-25=3.28 \Rightarrow v^2=0.821 \Rightarrow v\approx0.906\,\text{m}\,\text{s}^{-1}$.

**d.** Treating $W$, $X$ and the string as one system, the tension does equal amounts of positive work on one particle and negative work on the other (light inextensible string, smooth pulley), so its net work is zero.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q7, and Q8 cold (constant power vs. constant force, the combined power-and-resistance energy balance, and both directions of the car-on-a-hill synthesis — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This completes Mechanics (Paper 4) — all 9 coursebook chapters are now covered**, mapping onto the full Cambridge 9709 syllabus Section 4 (Mechanics), sub-sections 4.1–4.5.
