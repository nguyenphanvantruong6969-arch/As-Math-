# 4.5 Energy, work and power

**Paper:** Mechanics (9709/4) · **Syllabus reference:** 4.5 Energy, work and power

## Syllabus objectives

By the end of this topic you should be able to:

- understand the concept of the **work done by a force**, and calculate the work done by a constant force when its point of application undergoes a displacement not necessarily parallel to the force *($W=Fd\cos\theta$; use of the scalar product is not required)*;
- understand the concepts of **gravitational potential energy** and **kinetic energy**, and use appropriate formulae;
- understand and use the relationship between the **change in energy** of a system and the **work done by the external forces**, and use in appropriate cases the **principle of conservation of energy** *(including cases where the motion may not be linear, e.g. a child on a smooth curved 'slide', where only overall energy changes need to be considered)*;
- use the definition of **power** as the rate at which a force does work, and use the relationship between power, force and velocity for a force acting in the direction of motion *(including calculation of (average) power as $\dfrac{\text{work done}}{\text{time taken}}$; $P=Fv$)*;
- solve problems involving, for example, the **instantaneous acceleration of a car moving on a hill against a resistance**.

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 4.5 — the final Mechanics (Paper 4) topic.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Work done by a constant force, $W=Fd\cos\theta$ | Step 1 |
| Gravitational potential energy and kinetic energy formulae | Step 2 |
| Change in energy $=$ work done by external forces; conservation of energy, including non-linear motion | Step 3 |
| Power as the rate of doing work; $P=Fv$ | Step 4 |
| Car moving on a hill against a resistance: instantaneous acceleration | Step 5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Work done by a constant force $F$ over displacement $d$, at angle $\theta$ between them | $W=Fd\cos\theta$ ($\theta=0°\!: W=Fd$; $\theta=90°\!: W=0$; $\theta=180°\!: W=-Fd$) |
| Gravitational potential energy (height $h$ above a chosen reference level) | $\text{GPE}=mgh$ |
| Kinetic energy | $\text{KE}=\tfrac12mv^2$ |
| Work–energy principle | work done by the resultant force $=$ change in KE: $\Sigma W=\Delta(\text{KE})$ |
| Conservation of energy (no resistance/friction doing work) | $\text{KE}+\text{GPE}=\text{constant}$ — true however curved the path, as long as it's smooth |
| Motion with resistance/friction | initial mechanical energy $=$ final mechanical energy $+$ work done against the resistance |
| Average power | $P=\dfrac{\text{work done}}{\text{time taken}}$ |
| Instantaneous power, force acting in the direction of motion | $P=Fv$ |
| Car on a hill, given constant power $P$ at speed $v$ | driving force $F=\dfrac Pv$; then $F-\text{resistance}-mg\sin\theta=ma$ (uphill; $+mg\sin\theta$ if downhill) |

---

## Why this matters

This is the last Mechanics (Paper 4) topic, and it draws together every earlier one: the work–energy principle is literally [Kinematics' (4.2)](02-Kinematics.md) $v^2=u^2+2as$ multiplied through by $\tfrac12m$; the "resultant force" doing the work is exactly the force analysis from [Forces and equilibrium (4.1)](01-Forces-and-Equilibrium.md) and [Newton's laws (4.4)](04-Newtons-Laws-of-Motion.md); and the capstone application — a car on a hill against a resistance — needs the inclined-plane resolving from 4.1/4.4 *and* the new power relationship $P=Fv$ together.

**Connections to other topics:**
- **Kinematics (4.2)** — $v^2=u^2+2as$, multiplied through by $\tfrac12m$, gives $\tfrac12mv^2-\tfrac12mu^2=(ma)s=Fs$ (for constant $F$) — exactly the work–energy relationship for motion in a straight line.
- **Newton's laws of motion (4.4)** — the "instantaneous acceleration of a car on a hill" application needs precisely the $F=ma$ resolving from that topic, once the driving force is found from $P=Fv$.
- **Forces and equilibrium (4.1)** — a force perpendicular to the motion (e.g. a normal reaction) does **zero** work, exactly because $\cos90°=0$ — this is *why* energy is conserved on a smooth curved slide even though the normal reaction is a real force acting throughout.

---

## Concept breakdown — smallest step first

### Step 1 — Work done by a constant force

When a constant force $F$ acts while its point of application moves through a displacement $d$, at angle $\theta$ between the force's direction and the displacement's direction:
$$W=Fd\cos\theta$$
(no scalar/dot-product notation is needed or expected on this syllabus — just this formula). Three special cases are worth knowing immediately:
- $\theta=0°$ (force and displacement in the same direction): $W=Fd$ — the maximum possible, and fully **positive**.
- $\theta=90°$ (force perpendicular to the displacement): $W=0$ — a force can act throughout a motion and still do **no work at all** if it's always perpendicular to the direction of travel (e.g. the normal reaction on a particle sliding along a surface).
- $\theta=180°$ (force directly opposing the displacement): $W=-Fd$ — **negative** work, e.g. friction or air resistance always does negative work on a moving particle, since it always opposes the motion.

### Step 2 — Gravitational potential energy and kinetic energy

**Gravitational potential energy**, measured relative to a chosen fixed reference height, for a particle of mass $m$ at height $h$ above it:
$$\text{GPE}=mgh$$
**Kinetic energy**, for a particle of mass $m$ moving at speed $v$:
$$\text{KE}=\tfrac12mv^2$$
KE can never be negative (it depends on $v^2$), but a *change* in KE certainly can be — negative whenever the particle slows down.

### Step 3 — Work–energy relationship, and conservation of energy

**The core relationship:** the total work done by *all* the forces acting on a particle equals its change in kinetic energy:
$$\Sigma W=\Delta(\text{KE})=\tfrac12mv^2-\tfrac12mu^2$$
Separating out gravity's own work (which is exactly $-\Delta(\text{GPE})$, since gravity does positive work as height *decreases*) gives the more usable form for many problems: the loss in GPE, plus the work done by any other driving force, minus the work done *against* any resistance, equals the gain in KE.

**Conservation of energy:** if the *only* forces doing work are gravity and forces that do no work at all (like a normal reaction perpendicular to the motion, or the tension in an inextensible string perpendicular to the velocity), then total mechanical energy is conserved:
$$\text{KE}+\text{GPE}=\text{constant}$$
**This holds even for non-linear motion** — the syllabus's own example is a child sliding down a smooth curved 'slide': however the path curves, the normal reaction from the slide is *at every instant* perpendicular to the child's direction of motion, so it does zero work throughout, exactly as in Step 1's $\theta=90°$ case. That means only the **overall** change in height and speed matter for the energy equation — the exact shape of the slide is irrelevant.

If a resistance or friction force *does* act (doing negative work), energy is **not** conserved — instead:
$$\text{initial mechanical energy}=\text{final mechanical energy}+\text{work done against the resistance}$$

### Step 4 — Power

**Power** is the *rate* at which a force does work. **Average power** over a time interval:
$$P=\frac{\text{work done}}{\text{time taken}}$$
For a force acting **in the direction of motion** at the instant the particle has speed $v$, the **instantaneous power** is:
$$P=Fv$$
A subtlety worth flagging immediately: **constant power does *not* mean constant force** — if a vehicle's engine works at constant power $P$, its driving force $F=P/v$ actually *decreases* as its speed *increases* (and vice versa), unlike the constant-force problems of 4.4.

### Step 5 — Application: a car on a hill against a resistance

Combining Steps 4 and [Newton's second law (4.4)](04-Newtons-Laws-of-Motion.md#step-1--newtons-laws-and-fma-for-constant-mass-and-constant-forces): given a vehicle's constant power $P$, its speed $v$ at some instant, and a resistance to motion, find the **instantaneous acceleration** by:
1. finding the driving force at that instant: $F=\dfrac Pv$;
2. resolving along the direction of travel (exactly as in [Forces, Step 2](01-Forces-and-Equilibrium.md#step-2--force-as-a-vector-components-and-resultants) and [Newton's Laws, Step 4](04-Newtons-Laws-of-Motion.md#step-4--motion-on-an-inclined-plane-including-the-rough-up-vs-down-asymmetry)): if travelling **up** a hill of angle $\theta$, the weight contributes a component $mg\sin\theta$ **against** the motion; if travelling **down**, it contributes **with** the motion;
3. applying $F=ma$ to the resultant of driving force, resistance, and (if on a hill) the weight's component along the slope.

---

## Workflow diagrams

**A — What formula do I need: work, energy, or power?**

```mermaid
flowchart TD
    A["Work / energy / power problem"] --> B{"What's being asked?"}
    B -->|"Work done by ONE specific force"| C["W = Fd cosθ, using the angle between THAT force and the displacement"]
    B -->|"Change in energy / a final speed after some distance"| D["Use the work–energy principle — see Diagram B for whether energy is conserved"]
    B -->|"Rate at which work is done"| E{"Given work and time, or force and velocity?"}
    E -->|"Work and time"| F["Average power P = work done / time taken"]
    E -->|"Force and velocity, force along the direction of motion"| G["Instantaneous power P = Fv"]
    G --> H{"Also asked for acceleration (e.g. a car on a hill)?"}
    H -->|Yes| I["Find driving force F = P/v, then F − resistance − (weight's component along slope, if any) = ma"]
```

**B — Is energy conserved, or is some 'lost' to resistance?**

```mermaid
flowchart TD
    A["Energy problem"] --> B{"Does a resistance/friction force act during the motion?"}
    B -->|"No — smooth/frictionless throughout, however curved the path"| C["Total mechanical energy conserved: loss in GPE = gain in KE (or vice versa) — the path's shape doesn't matter"]
    B -->|Yes| D["Initial mechanical energy = final mechanical energy + work done against the resistance"]
    D --> E["Work done against resistance = resistance force × distance moved along the path"]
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

The normal reaction is perpendicular ($\theta=90°$) to the particle's (horizontal) direction of motion at every instant, so $W=R\,d\cos90°=0$ — a real force, doing precisely zero work, however far the particle travels.

### Example 5 — GPE and KE changes

*A particle of mass $3\,\text{kg}$ is raised $4\,\text{m}$ while its speed increases from $2\,\text{m}\,\text{s}^{-1}$ to $5\,\text{m}\,\text{s}^{-1}$. Find the change in GPE and the change in KE.*

$$\Delta(\text{GPE})=mgh=3\times10\times4=120\,\text{J} \qquad\qquad \Delta(\text{KE})=\tfrac12(3)(5^2-2^2)=1.5\times21=31.5\,\text{J}$$

### Example 6 — Work–energy theorem, finding a final speed

*A particle of mass $2\,\text{kg}$, initially at rest, is acted on by a constant horizontal force of $10\,\text{N}$ over a distance of $6\,\text{m}$ on a smooth horizontal surface. Find its speed after moving $6\,\text{m}$.*

$$W=Fd=10\times6=60\,\text{J}=\Delta(\text{KE})=\tfrac12(2)v^2-0=v^2 \implies v=\sqrt{60}\approx7.75\,\text{m}\,\text{s}^{-1}$$
*(Cross-check using [Kinematics](02-Kinematics.md): $a=F/m=5\,\text{m}\,\text{s}^{-2}$, so $v^2=u^2+2as=0+2(5)(6)=60$ ✓ — the two methods must always agree.)*

### Example 7 — Conservation of energy on a smooth curved slide

*A child of mass $25\,\text{kg}$ starts from rest at the top of a smooth curved slide and descends a vertical height of $2\,\text{m}$. Find her speed at the bottom.*

Smooth throughout, so energy is conserved regardless of the slide's shape: loss in GPE $=$ gain in KE.
$$mgh=\tfrac12mv^2 \implies v^2=2gh=2(10)(2)=40 \implies v=\sqrt{40}=2\sqrt{10}\approx6.32\,\text{m}\,\text{s}^{-1}$$
(the mass cancels entirely — every child, whatever their mass, reaches the same speed from the same height on a smooth slide).

### Example 8 — Energy with resistance, on an incline

*A block of mass $5\,\text{kg}$ slides from rest down a rough plane inclined at $20°$ to the horizontal, travelling $4\,\text{m}$ along the slope, against a constant resistance of $6\,\text{N}$. Find its speed at the bottom.*

Height dropped: $h=4\sin20°\approx1.368\,\text{m}$. Loss in GPE: $mgh=5(10)(1.368)\approx68.4\,\text{J}$. Work done against resistance: $6\times4=24\,\text{J}$.
$$\text{gain in KE}=68.4-24=44.4\,\text{J}=\tfrac12(5)v^2=2.5v^2 \implies v^2=17.76 \implies v\approx4.21\,\text{m}\,\text{s}^{-1}$$

### Example 9 — Average power

*A crane does $15\,000\,\text{J}$ of work raising a load in $20\,\text{s}$. Find the average power developed.*

$$P=\frac{15\,000}{20}=750\,\text{W}$$

### Example 10 — Instantaneous power, finding a driving force

*A car engine produces a constant power of $20\,\text{kW}$ while the car travels at a constant $25\,\text{m}\,\text{s}^{-1}$ on a level road. Find the driving force at this speed.*

$$F=\frac Pv=\frac{20\,000}{25}=800\,\text{N}$$

### Example 11 — Capstone: a car on a hill against a resistance (syllabus's own example type)

*A car of mass $1000\,\text{kg}$ has an engine working at a constant power of $24\,\text{kW}$. The car is moving at $12\,\text{m}\,\text{s}^{-1}$ up a hill for which $\sin\theta=0.05$, against a constant resistance of $400\,\text{N}$. Find the car's instantaneous acceleration.*

Driving force: $F=\dfrac Pv=\dfrac{24\,000}{12}=2000\,\text{N}$.

Resolving up the hill (positive direction): resultant force $=F-\text{resistance}-mg\sin\theta$:
$$2000-400-1000(10)(0.05)=2000-400-500=1100\,\text{N}$$
$$a=\frac{1100}{1000}=1.1\,\text{m}\,\text{s}^{-2}$$

---

## Tips & tricks (exam speed)

- **The $\theta$ in $W=Fd\cos\theta$ is the angle between the force and the displacement** — not automatically the same as an incline's angle, unless that force happens to act along the slope. Check carefully which angle the question actually gives you.
- **A force perpendicular to the motion always does zero work** — this is *why* energy is conserved on a smooth curved path even though the normal reaction is a real, continuously-acting force.
- **On a smooth curved path, you never need the shape of the path** — only the overall change in height and speed matter for the energy equation.
- **Friction/resistance always does *negative* work** — subtract it from the energy available, never add it.
- **Energy is only conserved if no work is being done against resistance** — if a resistance or friction force acts, use "initial energy $=$ final energy $+$ work done against resistance" instead of simple conservation.
- **Constant power does not mean constant force.** As speed changes, so does $F=P/v$ — don't reuse a single "driving force" value across different speeds in the same problem.
- **For a car on a hill, remember the weight's component along the slope** ($mg\sin\theta$) acts *against* the motion going uphill, and *with* it going downhill — a very common force to forget entirely.
- **Watch your units**: work/energy in joules, power in watts, and $1\,\text{kW}=1000\,\text{W}$ — a factor-of-1000 slip is an easy mistake under time pressure.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using the wrong angle in $W=Fd\cos\theta$**, particularly confusing an incline's angle with the angle between a specific applied force and the displacement.
- **Forgetting that work done against resistance must be subtracted** from the mechanical energy balance, or adding it by mistake.
- **Assuming energy is conserved when a resistance force is explicitly given** in the question — conservation only applies when *no* work is done against a resistive force.
- **Treating a constant-power engine as if it produced a constant force**, and incorrectly applying constant-acceleration (SUVAT) reasoning across a change in speed.
- **Omitting the weight's component along the slope** ($mg\sin\theta$) in a car-on-a-hill problem, effectively solving it as if the road were flat.
- **Sign errors for $mg\sin\theta$**: adding it when the vehicle is moving downhill (where it should help the motion), or subtracting it when moving uphill (where it should oppose the motion) — always match the sign to the actual direction of travel.
- **Mixing up kW and W** when substituting a given power into $P=Fv$ or $P=\dfrac{\text{work done}}{\text{time taken}}$.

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

**Q7 — Challenge.** A pump raises $500\,\text{kg}$ of water through a height of $8\,\text{m}$ every $10\,\text{seconds}$. Find the average power developed.
*Why it matters:* combines GPE with the average-power definition — a common real-world power calculation. *Watch out for:* forgetting to convert "$500\,\text{kg}$ every $10\,\text{s}$" into a work-done-per-10-seconds figure before dividing.

**Q8 — Challenge (synthesis).** A car of mass $900\,\text{kg}$ has an engine working at a constant power of $18\,\text{kW}$ while travelling at $10\,\text{m}\,\text{s}^{-1}$ up a hill for which $\sin\theta=0.04$, against a constant resistance of $350\,\text{N}$. Find the car's instantaneous acceleration.
*Why it matters:* the hardest question type in this topic — combining $P=Fv$ with a full inclined-plane Newton's-second-law equation, mirroring Example 11. *Watch out for:* forgetting the $mg\sin\theta$ term entirely, which would silently turn this into a flat-road problem.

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

**A7.** Work done per $10\,\text{s}$: $mgh=500\times10\times8=40\,000\,\text{J}$. $P=\dfrac{40\,000}{10}=4000\,\text{W}=4\,\text{kW}$.

**A8.** $F=\dfrac{18\,000}{10}=1800\,\text{N}$. $mg\sin\theta=900\times10\times0.04=360\,\text{N}$.
$$\text{resultant}=1800-350-360=1090\,\text{N} \implies a=\frac{1090}{900}\approx1.21\,\text{m}\,\text{s}^{-2}$$

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold (the combined GPE/KE calculation, energy loss to resistance on an incline, a real-world average-power calculation, and the full car-on-a-hill synthesis — the question types most likely to appear as the hardest questions on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous four files, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives and notes/examples (reproduced above, word for word) plus general 9709 Mechanics knowledge. The worked examples and practice set are original, written in the same style as real 9709/4 questions, but I don't have exact verified paper/session codes for this topic to cite. If you send a real end-of-chapter set, I'll fold it in with full citations the same way the Pure Mathematics 1 files were extended.

---

**This completes Mechanics (Paper 4) — all five syllabus topics (4.1–4.5) are now covered.**
