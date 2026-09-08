# 4.4 Newton's laws of motion

**Paper:** Mechanics (9709/4) · **Syllabus reference:** 4.4 Newton's laws of motion

## Syllabus objectives

By the end of this topic you should be able to:

- **apply Newton's laws of motion** to the linear motion of a particle of constant mass moving under the action of constant forces, which may include **friction, tension in an inextensible string and thrust in a connecting rod** *(if any other forces resisting motion are to be considered, e.g. air resistance, this will be indicated in the question)*;
- use the relationship between **mass and weight**, $W=mg$ *(questions are mainly numerical, and use of the approximate numerical value $10\,\text{m}\,\text{s}^{-2}$ for $g$ is expected)*;
- solve simple problems modelled as the motion of a particle moving **vertically or on an inclined plane** with constant acceleration *(including, for example, motion of a particle on a rough plane where the acceleration while moving up the plane is different from the acceleration while moving down the plane)*;
- solve simple problems modelled as the motion of **connected particles** *(e.g. particles connected by a light inextensible string passing over a smooth pulley, or a car towing a trailer by means of either a light rope or a light rigid tow-bar)*.

*(Cross-checked word-for-word against the official Cambridge 9709 syllabus grid for section 4.4.)*

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Newton's laws applied to constant-mass motion under constant forces (friction, string tension, rod thrust) | Steps 1, 4–6 |
| Mass and weight, $W=mg$, $g=10\,\text{m}\,\text{s}^{-2}$ | Step 2 |
| Vertical motion, and motion on an inclined plane (incl. different acceleration up vs. down a rough plane) | Steps 3–4 |
| Motion of connected particles (pulley; towing via rope or rigid tow-bar) | Steps 5–6 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Newton's second law | resultant force $F=ma$, in the direction of the acceleration |
| Mass and weight | $W=mg$ (take $g=10\,\text{m}\,\text{s}^{-2}$ unless told otherwise) |
| Vertical motion (e.g. a lift, cable tension $T$, taking "up" positive) | $T-mg=ma$ |
| Smooth inclined plane, sliding freely | $mg\sin\theta=ma \implies a=g\sin\theta$ (mass cancels) |
| Rough inclined plane, moving **up** | friction acts **down** the plane: deceleration $=g\sin\theta+\mu g\cos\theta$ |
| Rough inclined plane, moving **down** | friction acts **up** the plane: acceleration $=g\sin\theta-\mu g\cos\theta$ (only genuine if $\tan\theta>\mu$) |
| Connected particles, light string over a smooth pulley | same acceleration magnitude $a$ for both particles; same tension $T$ throughout the string |
| Car + trailer, light **rope** | connecting force is a tension only, $T\geq0$ |
| Car + trailer, light **rigid tow-bar** | connecting force can be a tension (pulling) or a **thrust** (pushing) |

---

## Why this matters

This is the central topic of Mechanics: [Forces and equilibrium (4.1)](01-Forces-and-Equilibrium.md) covered the special case where the resultant force is **zero**; here, the resultant force is *not* zero, and Newton's second law, $F=ma$, tells you exactly how the particle accelerates as a result. Every force-identification and resolving skill from that file carries over completely unchanged.

**Connections to other topics:**
- **Forces and equilibrium (4.1)** — identifying forces, resolving into components, and the friction relationship $F\leq\mu R$ (with equality at the point of slipping) are used exactly as before; only the equilibrium condition $\Sigma F=0$ is replaced by $\Sigma F=ma$.
- **Kinematics (4.2)** — once you've found an acceleration from $F=ma$, it feeds directly into the SUVAT equations from that topic to find velocity, displacement, or time.
- **Momentum (4.3)** — in a connected-particles problem, the string's tension (or the tow-bar's thrust) acting on each particle is a genuine Newton's third-law pair, sustained continuously rather than instantaneous as in a collision.
- **Energy, work and power (4.5)** — the work–energy theorem in that topic is essentially $F=ma$ multiplied through by displacement and integrated; the same forces you resolve here reappear there as the ones doing work.

---

## Concept breakdown — smallest step first

### Step 1 — Newton's laws, and $F=ma$ for constant mass and constant forces

Newton's **first law**: a particle stays at rest, or moves with constant velocity, unless a resultant force acts on it. Newton's **second law** (the one you'll use in almost every calculation here): for a particle of constant mass $m$ acted on by forces with resultant $F$,
$$F=ma$$
— the acceleration is in the *same direction* as the resultant force. Newton's **third law** was covered in [Forces and equilibrium, Step 7](01-Forces-and-Equilibrium.md#step-7--newtons-third-law), and reappears here whenever you isolate one of two connected particles (the string/rod exerts equal and opposite forces on the two particles it connects).

The forces making up $F$ may include friction, string tension, and rod thrust (all introduced in 4.1) — the syllabus notes that any *other* resisting force (e.g. air resistance) will always be stated explicitly if it needs to be included.

### Step 2 — Mass and weight

**Mass** ($m$, in $\text{kg}$) measures the *amount of matter* in a particle and never changes due to gravity. **Weight** ($W$, in newtons) is the *force* of gravity on that mass:
$$W=mg$$
On this paper, take $g\approx10\,\text{m}\,\text{s}^{-2}$ unless the question states a different value — problems here are mainly numerical (rather than symbolic), so this substitution is expected throughout.

### Step 3 — Motion vertically under constant forces

For a particle moving vertically (e.g. hanging from a lift cable, or falling/rising under gravity plus some other constant force), fix "up" (or "down") as positive, resolve every force acting along that single vertical direction, and apply $F=ma$ directly — exactly the equilibrium-style resolving from 4.1, just with a non-zero resultant now.

### Step 4 — Motion on an inclined plane, including the rough up-vs-down asymmetry

Resolve **perpendicular** to the plane (to find the normal reaction $R$, exactly as in 4.1) and **along** the plane (where $F=ma$ now applies, rather than $\Sigma F=0$).

- **Smooth plane:** only the weight's component along the plane acts, so $mg\sin\theta=ma \implies a=g\sin\theta$ — the mass cancels out entirely.
- **Rough plane:** friction *always* opposes the (actual or impending) direction of motion, so its direction along the plane **flips** depending on which way the particle is moving:
  - moving **up** the plane: both gravity's component and friction act **down** the plane, opposing the motion — **deceleration** $=g\sin\theta+\mu g\cos\theta$;
  - moving **down** the plane: friction acts **up** the plane, opposing the motion, partly cancelling gravity's component — **acceleration** $=g\sin\theta-\mu g\cos\theta$.

  This second value is only a genuine acceleration (the particle actually speeds up going down) if $g\sin\theta>\mu g\cos\theta$, i.e. $\tan\theta>\mu$; otherwise, static friction is enough to hold the particle at rest once it stops, and it will **not** slide back down at all (see Example 6/Practice Q6 for both cases). This asymmetry — different accelerations moving up vs. down the *same* rough plane — is exactly the situation the syllabus calls out by name.

### Step 5 — Connected particles: a light string over a smooth pulley

For two particles joined by a **light, inextensible string** passing over a **smooth** pulley (e.g. one or both hanging, or one on a table and one hanging over the table's edge):
- the string being **inextensible** means both particles have the **same magnitude of acceleration**, $a$ (as one moves one way, the other moves the same distance the other way);
- the string being **light** and the pulley **smooth** means the **tension $T$ is the same throughout** the string, on both sides of the pulley.

Method: choose the direction each particle actually moves as positive *for that particle*, write a separate $F=ma$ equation for each (using the *same* symbols $a$ and $T$ throughout), then solve the two equations simultaneously.

### Step 6 — Connected particles: towing by rope or by a rigid tow-bar

For a car towing a trailer along a horizontal road (or an equivalent connected pair moving along the same line), treat the car and trailer as two separate particles connected by the rope/tow-bar, exactly as in Step 5, but now horizontally: driving force and resistance act on the car, resistance (and, sometimes, its own driving force) acts on the trailer, and the connector transmits a single force between them (equal and opposite, by Newton's third law).

The key distinction the syllabus draws:
- a **light rope** can only ever **pull** — the force in it is a **tension**, $T\geq0$;
- a **light rigid tow-bar** can **push or pull** — the force in it can be a **tension** (pulling, as with a rope) **or** a **thrust** (pushing, which a rope could never do). Solving gives a single signed value for the connecting force; its sign tells you which one it physically is (see Example 10).

---

## Workflow diagrams

**A — What kind of Newton's-second-law problem is this?**

```mermaid
flowchart TD
    A["Newton's second law problem"] --> B{"Single particle, or connected particles?"}
    B -->|"Single particle"| C{"Vertical, horizontal, or on an inclined plane?"}
    C -->|"Vertical"| D["Resolve along the vertical direction; ΣF = ma"]
    C -->|"Horizontal"| E["Resolve along the horizontal direction; ΣF = ma"]
    C -->|"Inclined plane"| F["Resolve perpendicular to the plane for R, then along the plane for ΣF = ma — see Diagram B for friction's direction"]
    B -->|"Connected particles"| G["See Diagram C"]
```

**B — Rough inclined plane: which way does friction act?**

```mermaid
flowchart TD
    A["Particle on a rough inclined plane"] --> B{"Moving (or about to move) up, or down, the plane?"}
    B -->|"Up the plane"| C["Friction acts DOWN the plane: deceleration = g sinθ + μg cosθ"]
    B -->|"Down the plane"| D["Friction acts UP the plane: acceleration = g sinθ − μg cosθ"]
    D --> E{"Is tanθ > μ ?"}
    E -->|Yes| F["Genuine acceleration down the plane — it really does slide"]
    E -->|No| G["Static friction can hold it at rest instead — it will not slide back down"]
```

**C — Connected particles: setting up the equations**

```mermaid
flowchart TD
    A["Connected particles problem"] --> B{"Joined by a string over a pulley, or towed along the same line?"}
    B -->|"Pulley (e.g. two hanging masses, or one on a table + one hanging)"| C["Same acceleration magnitude a for both; same tension T throughout the string"]
    B -->|"Towing along one line (e.g. car + trailer)"| D{"Rope, or rigid tow-bar?"}
    D -->|"Rope"| E["Connecting force is a tension only, T ≥ 0 — it can only pull"]
    D -->|"Rigid tow-bar"| F["Connecting force can be tension (pulling) or thrust (pushing) — solve, then read off the sign"]
    C --> G["Write F = ma for EACH particle separately, then solve simultaneously"]
    E --> G
    F --> G
```

---

## Worked examples

### Example 1 — Basic Newton's second law

*A particle of mass $6\,\text{kg}$ is acted on by a resultant horizontal force of $15\,\text{N}$. Find its acceleration.*

$$a=\frac Fm=\frac{15}6=2.5\,\text{m}\,\text{s}^{-2}$$

### Example 2 — Mass and weight

*Find the weight of a particle of mass $8\,\text{kg}$.* $\quad W=mg=8\times10=80\,\text{N}$.

### Example 3 — Vertical motion: a lift, accelerating and decelerating

*A lift of mass $500\,\text{kg}$ hangs from a cable. Find the tension when the lift (a) accelerates upward at $2\,\text{m}\,\text{s}^{-2}$, (b) decelerates at $2\,\text{m}\,\text{s}^{-2}$ while still moving upward.*

Taking "up" as positive throughout:

(a) $T-mg=ma \implies T=m(g+a)=500(10+2)=6000\,\text{N}$.

(b) Decelerating while moving up means the acceleration is *downward*, i.e. $a=-2\,\text{m}\,\text{s}^{-2}$: $T=m(g+a)=500(10-2)=4000\,\text{N}$.

### Example 4 — Vertical motion: falling against resistance

*A particle of mass $2\,\text{kg}$ falls vertically from rest against a constant air resistance of $4\,\text{N}$. Find its acceleration.*

$$mg-\text{resistance}=ma \implies 2(10)-4=2a \implies 16=2a \implies a=8\,\text{m}\,\text{s}^{-2}$$

### Example 5 — Smooth inclined plane

*A particle slides down a smooth plane inclined at $30°$ to the horizontal, starting from rest. Find its acceleration.*

$$mg\sin30°=ma \implies a=g\sin30°=10\times0.5=5\,\text{m}\,\text{s}^{-2}$$
(the mass cancels entirely — every particle, whatever its mass, slides down a given smooth slope at the same rate).

### Example 6 — Rough inclined plane: different accelerations up and down

*A particle is projected up a rough plane inclined at $20°$ to the horizontal, where $\mu=0.3$. Find (a) its deceleration while moving up the plane, (b) whether it slides back down once it momentarily stops, and if so, its acceleration down the plane.*

(a) Moving up, friction acts down the plane (both terms oppose the upward motion), and mass cancels:
$$a_{\text{up}}=g\sin20°+\mu g\cos20°=10(0.3420)+0.3\times10(0.9397)\approx3.42+2.82=6.24\,\text{m}\,\text{s}^{-2}\ (\text{deceleration})$$

(b) Compare $\tan20°\approx0.364$ with $\mu=0.3$: since $\mu<\tan20°$, the weight's component along the plane exceeds the maximum available friction — the particle **does** slide back down. While moving down, friction acts up the plane:
$$a_{\text{down}}=g\sin20°-\mu g\cos20°\approx3.42-2.82\approx0.60\,\text{m}\,\text{s}^{-2}$$

### Example 7 — Connected particles: two masses over a smooth pulley

*Particles of mass $5\,\text{kg}$ and $3\,\text{kg}$ are connected by a light inextensible string over a smooth fixed pulley and released from rest. Find (a) the acceleration of the system, (b) the tension in the string.*

Taking "downward for the $5\,\text{kg}$ mass, upward for the $3\,\text{kg}$ mass" as positive for each (consistent with the string):
$$5g-T=5a \qquad\qquad T-3g=3a$$
Adding: $5g-3g=5a+3a \implies 2g=8a \implies a=\dfrac{20}8=2.5\,\text{m}\,\text{s}^{-2}$.
Substituting back: $T=3a+3g=3(2.5)+30=37.5\,\text{N}$ *(check: $5g-T=50-37.5=12.5=5\times2.5$ ✓)*.

### Example 8 — Connected particles: one on a table, one hanging

*A particle of mass $4\,\text{kg}$ lies on a smooth horizontal table and is connected, by a light inextensible string over a smooth pulley at the table's edge, to a particle of mass $2\,\text{kg}$ hanging freely. Find (a) the acceleration of the system, (b) the tension in the string.*

Hanging mass (downward positive): $2g-T=2a$. Mass on the smooth table (only the tension acts horizontally): $T=4a$.
$$2g-4a=2a \implies 2g=6a \implies a=\frac{20}6=\frac{10}3\approx3.33\,\text{m}\,\text{s}^{-2}$$
$$T=4a=4\times\frac{10}3=\frac{40}3\approx13.3\,\text{N}$$

### Example 9 — Car towing a trailer with a light rope

*A car of mass $900\,\text{kg}$ tows a trailer of mass $300\,\text{kg}$ along a horizontal road with a light rope. The driving force is $2400\,\text{N}$; resistances are $300\,\text{N}$ on the car and $100\,\text{N}$ on the trailer. Find (a) the acceleration, (b) the tension in the rope.*

Whole system: $2400-300-100=(900+300)a \implies 2000=1200a \implies a=\dfrac53\approx1.67\,\text{m}\,\text{s}^{-2}$.

Trailer alone: $T-100=300a \implies T=100+300\times\dfrac53=100+500=600\,\text{N}$ *(check via the car alone: $2400-300-T=900\times\frac53=1500 \implies T=2100-1500=600$ ✓)*. Positive, as expected for a rope.

### Example 10 — Car towing a trailer with a rigid tow-bar: a thrust

*A car of mass $1000\,\text{kg}$ tows a trailer of mass $400\,\text{kg}$ by a light **rigid** tow-bar. While braking (engine off), resistances are $800\,\text{N}$ on the car and $200\,\text{N}$ on the trailer. Find (a) the deceleration, (b) the force in the tow-bar, stating whether it is a tension or a thrust.*

Whole system (forward positive, both resistances act backward): $-800-200=(1000+400)a \implies a=-\dfrac{1000}{1400}=-\dfrac57\approx-0.714\,\text{m}\,\text{s}^{-2}$ (a deceleration of $\approx0.714\,\text{m}\,\text{s}^{-2}$).

Trailer alone, letting $F$ be the force exerted by the bar **on the trailer** (positive $=$ forward):
$$-200+F=400a=400\times\left(-\frac57\right)=-\frac{2000}7 \implies F=200-\frac{2000}7=\frac{1400-2000}7=-\frac{600}7\approx-85.7\,\text{N}$$
$F$ is **negative** — the bar pushes the trailer **backward**. The trailer's own resistance alone ($200\,\text{N}$ for $400\,\text{kg}$) would only decelerate it at $0.5\,\text{m}\,\text{s}^{-2}$, less than the $\approx0.714\,\text{m}\,\text{s}^{-2}$ the system needs, so the *rigid* bar must additionally push it backward to keep pace with the car — the tow-bar is in **thrust** (compression), of magnitude $\approx85.7\,\text{N}$, something a rope could never supply.

---

## Tips & tricks (exam speed)

- **Fix one positive direction and use it consistently for every force in the equation** — for connected particles, that means choosing "the way each particle actually moves" as positive for *that* particle, so the same symbol $a$ works for both sides without an extra minus sign.
- **On a rough inclined plane, always ask "which way is it moving (or about to move)?" first** — friction's direction, and hence the whole equation, depends on it (Step 4/Example 6).
- **Before assuming a particle slides back down a slope once it stops, compare $\tan\theta$ with $\mu$** — if $\mu\geq\tan\theta$, it stays put.
- **In a connected-particles problem, isolate ONE particle to find the connecting force** (tension or thrust) — the whole-system equation only gives you the common acceleration, since the connecting force is internal and cancels out of it.
- **A rope can only pull.** If solving for a rope's tension gives a negative value, the modelling has broken down (the rope would go slack) — a genuinely negative connecting force is only physically sensible for a **rigid** tow-bar, where it's simply reported as a thrust.
- **Weight is a force in newtons ($W=mg$); mass is in kilograms** — never write an equation that adds a mass directly to a force.
- **$g=10\,\text{m}\,\text{s}^{-2}$ is the expected value** on this paper unless the question explicitly states otherwise.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Giving the two connected particles different signed accelerations** instead of recognising the inextensible string forces them to have the same magnitude.
- **Treating the tension as different on the two sides of a smooth pulley** — for a light string over a smooth pulley, it is always the same throughout.
- **Using the wrong sign for friction's direction** on an inclined plane, especially forgetting that it reverses between "moving up" and "moving down" on the *same* slope.
- **Applying $F=ma$ to the whole connected system when an internal force (tension/thrust) is actually being asked for** — the system-wide equation cancels that force out, so you must isolate one particle.
- **Not checking whether $\tan\theta>\mu$ before concluding a particle slides back down a slope** — asserting motion where static friction would actually hold the particle at rest.
- **Confusing "decelerating while moving up" with "accelerating downward from rest"** — both may involve a downward-directed acceleration, but the *velocity* direction (and hence the physical description) differs.
- **Forgetting resistances always oppose the direction of actual motion**, not necessarily the direction of an applied driving force, when setting up the resultant force.

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A particle of mass $6\,\text{kg}$ experiences a resultant horizontal force of $15\,\text{N}$. Find its acceleration.
*Why it matters:* the absolute baseline application of $F=ma$. *Watch out for:* mixing up which quantity is being divided by which.

**Q2 — Foundation.** Find the weight of a particle of mass $12\,\text{kg}$.
*Why it matters:* direct rehearsal of $W=mg$. *Watch out for:* reporting the answer in kilograms instead of newtons.

**Q3 — Intermediate.** A lift of mass $800\,\text{kg}$ accelerates upward at $1.5\,\text{m}\,\text{s}^{-2}$. Find the tension in the supporting cable.
*Why it matters:* direct rehearsal of vertical Newton's-second-law problems, mirroring Example 3(a). *Watch out for:* forgetting to add (not subtract) $mg$ and $ma$ when the lift accelerates upward.

**Q4 — Intermediate.** A particle of mass $3\,\text{kg}$ falls vertically from rest against a constant resistance of $6\,\text{N}$. Find its acceleration.
*Why it matters:* rehearsal of a resultant vertical force with two opposing terms, mirroring Example 4. *Watch out for:* forgetting to subtract the resistance from the weight before dividing by mass.

**Q5 — Intermediate.** A particle slides down a smooth plane inclined at $25°$ to the horizontal, starting from rest. Find its acceleration.
*Why it matters:* direct rehearsal of the smooth-inclined-plane result, mirroring Example 5. *Watch out for:* using $\cos25°$ instead of $\sin25°$.

**Q6 — Challenge.** A particle is projected up a rough plane inclined at $15°$ to the horizontal, where $\mu=0.5$. Find (a) its deceleration while moving up the plane, (b) whether it will slide back down once it momentarily stops, justifying your answer (and if so, its acceleration down the plane).
*Why it matters:* the companion case to Example 6, where this time the particle does **not** slide back — testing whether you actually check $\tan\theta$ vs. $\mu$ rather than assuming it always slides back. *Watch out for:* concluding it slides back without checking the condition.

**Q7 — Challenge.** Particles of mass $7\,\text{kg}$ and $5\,\text{kg}$ are connected by a light inextensible string over a smooth fixed pulley and released from rest. Find (a) the acceleration of the system, (b) the tension in the string.
*Why it matters:* a second rehearsal of the two-hanging-masses pulley method, mirroring Example 7, with a smaller mass difference. *Watch out for:* adding the two masses instead of subtracting them when finding the driving term for $a$.

**Q8 — Challenge (synthesis).** A car of mass $1200\,\text{kg}$ tows a trailer of mass $500\,\text{kg}$ along a horizontal road with a light rigid tow-bar. The driving force is $3000\,\text{N}$; resistances are $400\,\text{N}$ on the car and $200\,\text{N}$ on the trailer. Find (a) the acceleration, (b) the force in the tow-bar, stating whether it is a tension or a thrust.
*Why it matters:* the hardest question type in this topic — combining the whole-system equation with isolating one particle, and correctly reading the sign of the result, mirroring Example 10 (though this time it comes out as a tension, not a thrust — a useful contrast). *Watch out for:* assuming the answer must be a thrust just because the previous worked example was.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $a=\dfrac{15}6=2.5\,\text{m}\,\text{s}^{-2}$.

**A2.** $W=12\times10=120\,\text{N}$.

**A3.** $T=m(g+a)=800(10+1.5)=800\times11.5=9200\,\text{N}$.

**A4.** $a=\dfrac{mg-\text{resistance}}m=\dfrac{3(10)-6}3=\dfrac{24}3=8\,\text{m}\,\text{s}^{-2}$.

**A5.** $a=g\sin25°=10\times0.4226\approx4.23\,\text{m}\,\text{s}^{-2}$.

**A6.** (a) $a_{\text{up}}=g\sin15°+\mu g\cos15°=10(0.2588)+0.5\times10(0.9659)\approx2.59+4.83\approx7.42\,\text{m}\,\text{s}^{-2}$.
(b) $\tan15°\approx0.268$; since $\mu(0.5)>\tan15°(0.268)$, the maximum friction exceeds the weight's component along the plane — the particle does **not** slide back down; it remains at rest once it stops.

**A7.** $7g-T=7a$, $T-5g=5a$. Adding: $2g=12a \implies a=\dfrac{20}{12}=\dfrac53\approx1.67\,\text{m}\,\text{s}^{-2}$.
$T=5a+5g=5\times\dfrac53+50\approx8.33+50=58.3\,\text{N}$ *(check: $7g-T=70-58.3=11.7\approx7\times1.67$ ✓)*.

**A8.** Whole system: $3000-400-200=(1200+500)a \implies 2400=1700a \implies a=\dfrac{24}{17}\approx1.41\,\text{m}\,\text{s}^{-2}$.
Trailer alone, $F=$ force from bar on trailer (positive $=$ forward): $-200+F=500a=500\times\dfrac{24}{17}\approx705.9 \implies F\approx905.9\,\text{N}$.
$F$ is **positive** — the bar pulls the trailer forward — so the tow-bar is in **tension**, of magnitude $\approx906\,\text{N}$ *(check via the car: $3000-400-905.9\approx1694.1=1200\times1.41$ ✓)*.

</details>

---

## Spaced recall

Revisit this topic at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q6, Q7, and Q8 cold (checking $\tan\theta$ vs. $\mu$ before assuming a slope-slide, the two-hanging-masses pulley method, and isolating one particle of a connected system while correctly reading the sign of a tow-bar force — the question types most likely to appear as the hardest questions on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous three files, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives and notes/examples (reproduced above, word for word) plus general 9709 Mechanics knowledge. The worked examples and practice set are original, written in the same style as real 9709/4 questions, but I don't have exact verified paper/session codes for this topic to cite. If you send a real end-of-chapter set, I'll fold it in with full citations the same way the Pure Mathematics 1 files were extended.

---

**This is topic 4 of 5 in Mechanics (Paper 4).** Next up: **4.5 Energy, work and power**.
