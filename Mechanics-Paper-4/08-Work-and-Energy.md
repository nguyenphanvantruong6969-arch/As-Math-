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
| Work done by a constant force $F$ over displacement $d$, at angle $\theta$ between them | $W=Fd\cos\theta$ ($\theta=0°\!: W=Fd$; $\theta=90°\!: W=0$; $\theta=180°\!: W=-Fd$) |
| Gravitational potential energy (height $h$ above a chosen reference level) | $\text{GPE}=mgh$ |
| Kinetic energy | $\text{KE}=\tfrac12mv^2$ |
| Work–energy principle | work done by the resultant force $=$ change in KE: $\Sigma W=\Delta(\text{KE})$ |
| Conservation of energy (no resistance/friction doing work) | $\text{KE}+\text{GPE}=\text{constant}$ — true however curved the path, as long as it's smooth |
| Motion with resistance/friction | initial mechanical energy $=$ final mechanical energy $+$ work done against the resistance |

---

## Why this matters

This chapter draws together the whole course so far: the work–energy principle is literally [Chapter 1's](01-Velocity-and-Acceleration.md) $v^2=u^2+2as$ multiplied through by $\tfrac12m$; the "resultant force" doing the work is exactly the force analysis from [Chapter 3](03-Forces-in-Two-Dimensions.md) and [Chapters 2/4/5](02-Force-and-Motion-in-One-Dimension.md).

**Connections to other chapters:**
- **Chapter 1 (Velocity and acceleration)** — $v^2=u^2+2as$, multiplied through by $\tfrac12m$, gives $\tfrac12mv^2-\tfrac12mu^2=(ma)s=Fs$ (for constant $F$) — exactly the work–energy relationship for straight-line motion.
- **Chapter 3 (Forces in two dimensions)** — a force perpendicular to the motion (e.g. a normal reaction) does **zero** work, exactly because $\cos90°=0$ — this is *why* energy is conserved on a smooth curved slide even though the normal reaction is a real force acting throughout.
- **Chapter 9 (The work–energy principle and power)** — extends everything here with power, $P=Fv$, and applies it to problems like a car climbing a hill.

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

**Conservation of energy:** if the *only* forces doing work are gravity and forces that do no work at all (like a normal reaction perpendicular to the motion), then total mechanical energy is conserved:
$$\text{KE}+\text{GPE}=\text{constant}$$
**This holds even for non-linear motion** — the syllabus's own example is a child sliding down a smooth curved 'slide': however the path curves, the normal reaction from the slide is *at every instant* perpendicular to the child's direction of motion, so it does zero work throughout, exactly as in Step 1's $\theta=90°$ case. That means only the **overall** change in height and speed matter for the energy equation — the exact shape of the slide is irrelevant.

If a resistance or friction force *does* act (doing negative work), energy is **not** conserved — instead:
$$\text{initial mechanical energy}=\text{final mechanical energy}+\text{work done against the resistance}$$

---

## Workflow diagrams

**A — What formula do I need: work, or energy?**

```mermaid
flowchart TD
    A["Work / energy problem"] --> B{"What's being asked?"}
    B -->|"Work done by ONE specific force"| C["W = Fd cosθ, using the angle between THAT force and the displacement"]
    B -->|"Change in energy / a final speed after some distance"| D["Use the work–energy principle — see Diagram B for whether energy is conserved"]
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
*(Cross-check using [Chapter 1](01-Velocity-and-Acceleration.md): $a=F/m=5\,\text{m}\,\text{s}^{-2}$, so $v^2=u^2+2as=0+2(5)(6)=60$ ✓ — the two methods must always agree.)*

### Example 7 — Conservation of energy on a smooth curved slide

*A child of mass $25\,\text{kg}$ starts from rest at the top of a smooth curved slide and descends a vertical height of $2\,\text{m}$. Find her speed at the bottom.*

Smooth throughout, so energy is conserved regardless of the slide's shape: loss in GPE $=$ gain in KE.
$$mgh=\tfrac12mv^2 \implies v^2=2gh=2(10)(2)=40 \implies v=\sqrt{40}=2\sqrt{10}\approx6.32\,\text{m}\,\text{s}^{-1}$$
(the mass cancels entirely — every child, whatever their mass, reaches the same speed from the same height on a smooth slide).

### Example 8 — Energy with resistance, on an incline

*A block of mass $5\,\text{kg}$ slides from rest down a rough plane inclined at $20°$ to the horizontal, travelling $4\,\text{m}$ along the slope, against a constant resistance of $6\,\text{N}$. Find its speed at the bottom.*

Height dropped: $h=4\sin20°\approx1.368\,\text{m}$. Loss in GPE: $mgh=5(10)(1.368)\approx68.4\,\text{J}$. Work done against resistance: $6\times4=24\,\text{J}$.
$$\text{gain in KE}=68.4-24=44.4\,\text{J}=\tfrac12(5)v^2=2.5v^2 \implies v^2=17.76 \implies v\approx4.21\,\text{m}\,\text{s}^{-1}$$

---

## Tips & tricks (exam speed)

- **The $\theta$ in $W=Fd\cos\theta$ is the angle between the force and the displacement** — not automatically the same as an incline's angle, unless that force happens to act along the slope. Check carefully which angle the question actually gives you.
- **A force perpendicular to the motion always does zero work** — this is *why* energy is conserved on a smooth curved path even though the normal reaction is a real, continuously-acting force.
- **On a smooth curved path, you never need the shape of the path** — only the overall change in height and speed matter for the energy equation.
- **Friction/resistance always does *negative* work** — subtract it from the energy available, never add it.
- **Energy is only conserved if no work is being done against resistance** — if a resistance or friction force acts, use "initial energy $=$ final energy $+$ work done against resistance" instead of simple conservation.
- **Watch your units**: work/energy in joules — a slip here compounds into every later chapter that uses energy.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using the wrong angle in $W=Fd\cos\theta$**, particularly confusing an incline's angle with the angle between a specific applied force and the displacement.
- **Forgetting that work done against resistance must be subtracted** from the mechanical energy balance, or adding it by mistake.
- **Assuming energy is conserved when a resistance force is explicitly given** in the question — conservation only applies when *no* work is done against a resistive force.
- **Confusing $\Delta(\text{KE})=\tfrac12m(v^2-u^2)$ with $\tfrac12m(v-u)^2$** — always expand $v^2-u^2$ using the individual squared values.
- **Sign errors** when a force and displacement are in opposite directions — remember $\cos180°=-1$, giving genuinely negative work.

---

## Checklist of learning and understanding

- The work done by a constant force $F$, when its point of application moves through a displacement $d$ at angle $\theta$ to the force, is $W=Fd\cos\theta$.
- A force perpendicular to the motion ($\theta=90°$) always does zero work, however large it is and however long it acts.
- The kinetic energy of a particle of mass $m$ moving at speed $v$ is $\tfrac12mv^2$; its gravitational potential energy at height $h$ above a chosen reference level is $mgh$.
- The work done by the resultant force acting on a particle is equal to its change in kinetic energy.
- If no work is done against a resistive force, the total mechanical energy ($\text{KE}+\text{GPE}$) of a particle is conserved — this holds even along a curved path, since only the overall change in height and speed matter.
- If a resistance does act, initial mechanical energy $=$ final mechanical energy $+$ work done against the resistance.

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

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, and Q7 cold (the combined GPE/KE calculation, energy loss to resistance on an incline, and the full energy-balance verification — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 8 of 9 in Mechanics (Paper 4).** Next up: **Chapter 9 — The work–energy principle and power**.
