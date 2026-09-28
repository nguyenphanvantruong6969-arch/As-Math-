# Chapter 8 — Work and energy

**Paper:** Mechanics (9709/4) · **Coursebook chapter 8** (of 9) · **Cambridge 9709 syllabus reference:** the work/energy part of 4.5 Energy, work and power — work done by a constant force, gravitational potential energy, kinetic energy, and the work–energy principle/conservation of energy. *(Power specifically is [Chapter 9](09-The-Work-Energy-Principle-and-Power.md).)*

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

---

## Concept breakdown — smallest step first

### Step 1 — Work done by a constant force

**Work** is done when a force moves something. If a constant force $F$ moves a body a distance $d$, and $\theta$ is the angle between the force and the direction of motion:
$$W=Fd\cos\theta$$
Work is measured in joules (J). Three cases to know:
- **Same direction** ($\theta=0°$): $W=Fd$. The force helps the motion, so the work is positive.
- **At right angles** ($\theta=90°$): $W=0$. A force can act the whole time and still do no work, for example the normal reaction on a particle sliding along a floor.
- **Opposite direction** ($\theta=180°$): $W=-Fd$. The force works against the motion. Friction and air resistance always do this.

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

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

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
*Why it matters:* the hardest question type in this chapter — using the full energy balance (initial KE $=$ GPE gained $+$ work against resistance, since final KE is zero) to find a distance, rather than a speed. *Watch out for:* forgetting the KE at the start is not zero here (unlike Examples 7–8) — the particle begins in motion, and that initial KE is exactly what gets "spent" on GPE and resistance.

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

Transcribed from the coursebook's chapter-end exercise in the original order (12 questions). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[List the energy stores at start and end] --> B[KE = 1/2 m v^2 at each end]
    A --> C[GPE = m g h, h vertical; slope: h = d sin theta]
    A --> D[Work terms: driving force x d, resistance x d, F d cos theta]
    B --> E[Energy equation: WD by driving + KE start + GPE start = KE end + GPE end + WD against resistance]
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
2. WD by driving force $=\Delta\text{KE}+$ WD against resistance.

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
2. Pull WD $+$ GPE loss $=$ KE gain $+$ WD against resistance.
3. (b) Pull WD $-$ resistance WD $-$ GPE gain $=\Delta$KE.

<details>
<summary>Worked solution</summary>

**a.** GPE loss $=16(10)(2.5)=400\,\text{J}$; KE gain $=800\,\text{J}$. WD against resistance $=1150+400-800=750\,\text{J}$.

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
1. Constant speed, so $\Delta\text{KE}=0$: driving WD $=$ resistance WD $+$ GPE gain.
2. Down: KE bottom $=$ KE top $+$ driving WD $+$ GPE loss $-$ resistance WD.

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

**Workflow** — $F=\mu mg$, $a=F/m$; $v^2=u^2+2as$; WD $=Fd$ (check: equals the initial KE).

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

**Workflow** — $mg=\text{GPE}/h$; length $=$ WD$/F$; $\sin\theta=h/L$; KE $=$ GPE $-$ WD against resistance.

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
3. Loss $=$ initial KE $-$ final GPE (equals WD against friction).

<details>
<summary>Worked solution</summary>

**a.** $a=-10(0.1+0.05\sqrt{0.99})=-1.50\,\text{m}\,\text{s}^{-2}$, i.e. $1.50\,\text{m}\,\text{s}^{-2}$ down the ramp.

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

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, and Q7 cold (the combined GPE/KE calculation, energy loss to resistance on an incline, and the full energy-balance verification — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 8 of 9 in Mechanics (Paper 4).** Next up: **Chapter 9 — The work–energy principle and power**.
