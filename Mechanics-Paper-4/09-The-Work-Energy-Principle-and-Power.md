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

- Power is the rate at which a force does work; the average power is $\dfrac{\text{work done}}{\text{time taken}}$.
- For a force acting in the direction of motion, the power at any instant is $P=Fv$.
- Constant power does **not** mean constant force: a vehicle's driving force at a given speed is $F=P/v$, which changes as the speed changes.
- Work done by an engine over a known time at (average) power $P$ is $W=Pt$ — this feeds directly into the work–energy principle from Chapter 8.
- At constant speed, the driving force exactly balances the resistance (plus any along-slope weight component), since the acceleration is zero.
- For a vehicle on a hill, the weight's component along the slope, $mg\sin\theta$, opposes the motion going uphill and assists it going downhill.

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

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q5, Q7, and Q8 cold (constant power vs. constant force, the combined power-and-resistance energy balance, and both directions of the car-on-a-hill synthesis — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This completes Mechanics (Paper 4) — all 9 coursebook chapters are now covered**, mapping onto the full Cambridge 9709 syllabus Section 4 (Mechanics), sub-sections 4.1–4.5.
