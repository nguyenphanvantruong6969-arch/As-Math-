# Chapter 4 — Friction

**Paper:** Mechanics (9709/4) · **Coursebook chapter 4** (of 9) · **Cambridge 9709 syllabus reference:** the remainder of 4.1 Forces and equilibrium (contact force, limiting friction, coefficient of friction) together with the rough-inclined-plane part of 4.4 Newton's laws of motion.

### Syllabus checklist → where it's covered in this file

| Syllabus objective | Covered in |
|---|---|
| Contact force as normal + frictional components (4.1) | Step 1 |
| Limiting friction, limiting equilibrium, coefficient of friction, $F=\mu R$ or $F\leq\mu R$ (4.1) | Step 2 |
| Motion on a rough plane, incl. different acceleration moving up vs. down (4.4) | Steps 4–5 |

---

## Quick-reference box

| Task | Rule |
|---|---|
| Contact force | splits into $R$ (normal, $\perp$ to the surface) and $F$ (friction, along the surface) |
| Limiting friction | $F=\mu R$ — the *maximum* possible friction, reached exactly when "about to slip" |
| General static friction (not on the point of slipping) | $F\leq\mu R$ — whatever equilibrium requires, up to that maximum |
| Kinetic friction (particle actually sliding) | $F=\mu R$ **exactly**, always opposing the direction of actual motion |
| Rough incline, will it stay at rest? | compare $\tan\theta$ with $\mu$: $\mu\geq\tan\theta \implies$ stays put; $\mu<\tan\theta \implies$ cannot stay at rest unaided |
| Rough incline, moving **up** | deceleration $=g\sin\theta+\mu g\cos\theta$ |
| Rough incline, moving **down** | acceleration $=g\sin\theta-\mu g\cos\theta$ (only genuine if $\tan\theta>\mu$) |

---

## Why this matters

[Chapter 3](03-Forces-in-Two-Dimensions.md) deliberately assumed every surface was **smooth**; this chapter adds the frictional component that a **rough** surface contributes, and asks the two extra questions every friction problem needs: *is it (about to be) limiting?* and *if it's a rough plane, which way does friction act?*

**Connections to other chapters:**
- **Chapter 3 (Forces in two dimensions)** — the normal reaction $R$ is found exactly as before; friction is simply an extra along-the-surface force added to the same resolving method.
- **Chapter 2 (Force and motion in one dimension)** — a resistance that was previously just *given* as a number can now be *derived* from $\mu R$ once the object is known to be moving or on the point of moving.
- **Chapter 5 (Connected particles)** — some connected-particle systems place one particle on a rough surface, reusing every idea from this chapter.

---

## Concept breakdown — smallest step first

### Step 1 — Contact force: normal and frictional components

A rough surface's contact force still splits into a **normal component** $R$ (perpendicular to the surface, pushing the particle away) and a **frictional component** $F$ (along the surface, opposing the particle's actual or tendency-to-slide motion) — exactly the split introduced in [Chapter 3](03-Forces-in-Two-Dimensions.md#step-3--contact-force-the-normal-reaction-smooth-surfaces), just with $F$ now genuinely non-zero.

### Step 2 — Limiting friction, limiting equilibrium, and kinetic friction

Friction is a **passive** force at rest: it takes whatever value is needed for equilibrium, up to a maximum:
$$F\leq\mu R$$
where $\mu$ is the **coefficient of friction**. **Limiting friction** is reached when $F=\mu R$ exactly; **limiting equilibrium** describes a particle at rest but on the verge of slipping. Exam phrases like **"about to slip"** or **"on the point of moving"** mean *use $F=\mu R$ as an equation*.

**Once a particle is actually sliding**, friction is no longer "up to a maximum" — it is **exactly** $\mu R$, always directed to oppose the actual direction of motion. This is the version of friction you'll use in every $F=ma$ problem in Steps 4–5.

### Step 3 — Friction on a horizontal plane

The method is unchanged from [Chapter 3](03-Forces-in-Two-Dimensions.md): resolve perpendicular to the surface to find $R$ (which may depend on an applied force's vertical component), then resolve along the surface. If the block is in **limiting equilibrium**, use $F=\mu R$; if it's simply **at rest** (not stated as limiting), find $F$ directly from the along-surface equilibrium equation, and check $F\leq\mu R$ if asked to justify equilibrium. If the block is **moving**, apply $F=ma$ with kinetic friction $F=\mu R$ (Example 3).

### Step 4 — Rough inclined planes: equilibrium

Resolve perpendicular to the plane ($R=W\cos\theta$, if nothing else has a perpendicular component) and along it. With no applied force, whether the particle can stay at rest comes down to comparing the weight's along-plane component with the maximum available friction:
$$\text{stays at rest} \iff \mu R\geq W\sin\theta \iff \mu\geq\tan\theta$$
If instead an applied force holds (or nearly fails to hold) the particle, use the same resolving method as [Chapter 3, Step 4](03-Forces-in-Two-Dimensions.md#step-4--smooth-inclined-planes-equilibrium), now with $F=\mu R$ substituted in at limiting equilibrium (Examples 4–6).

### Step 5 — Rough inclined planes: motion, and the up-vs-down asymmetry

Friction always opposes the *actual* direction of motion, so its direction **flips** depending on which way the particle is moving:
- moving **up**: both gravity's component and friction act **down** the plane — **deceleration** $=g\sin\theta+\mu g\cos\theta$;
- moving **down**: friction acts **up** the plane, partly cancelling gravity — **acceleration** $=g\sin\theta-\mu g\cos\theta$, genuine only if $\tan\theta>\mu$ (otherwise the particle simply stays at rest once it stops, per Step 4).

This is precisely the asymmetry — different accelerations moving up vs. down the *same* rough plane — that the syllabus calls out by name (Examples 7–9).

---

## Workflow diagrams

**A — Is friction limiting?**

```mermaid
flowchart TD
    A["Rough contact in the problem"] --> B{"Does the question say 'about to slip' / 'limiting equilibrium' / 'on the point of moving'?"}
    B -->|Yes| C["Friction is at its maximum: use F = μR as an equation"]
    B -->|"No — object stays at rest"| D["Find F directly from the along-surface equilibrium equation"]
    D --> E{"Asked to justify equilibrium is possible?"}
    E -->|Yes| F["Check F ≤ μR"]
    B -->|"Object is actually moving"| G["Kinetic friction: F = μR exactly, opposing the actual direction of motion"]
```

**B — Rough inclined plane: equilibrium or motion?**

```mermaid
flowchart TD
    A["Particle on a rough inclined plane, no applied force"] --> B{"Compare tanθ with μ"}
    B -->|"μ ≥ tanθ"| C["Stays at rest — static friction is enough"]
    B -->|"μ < tanθ"| D["Cannot stay at rest: accelerates down the plane at g sinθ − μg cosθ"]
    E["Particle moving up the plane"] --> F["Friction acts DOWN: deceleration = g sinθ + μg cosθ"]
    F --> G["Once it momentarily stops, re-check the tanθ-vs-μ condition (left) to see if it slides back down"]
```

---

## Worked examples

### Example 1 — Horizontal plane, limiting equilibrium

*A block of weight $50\,\text{N}$ on rough horizontal ground is pulled by a force of $20\,\text{N}$ at $30°$ above the horizontal, in limiting equilibrium. Find $\mu$.*

$R=50-20\sin30°=40\,\text{N}$. $F=20\cos30°=10\sqrt3\,\text{N}=\mu R$:
$$\mu=\frac{10\sqrt3}{40}=\frac{\sqrt3}4\approx0.433$$

### Example 2 — Horizontal plane, not limiting

*A block of weight $60\,\text{N}$ on rough ground ($\mu=0.4$) is pulled by $15\,\text{N}$ at $20°$ above the horizontal, and stays at rest. Find the friction force, and confirm equilibrium is possible.*

$R=60-15\sin20°\approx54.9\,\text{N}$. $F=15\cos20°\approx14.1\,\text{N}$. $\mu R\approx0.4(54.9)\approx21.9\,\text{N}$. Since $F(14.1)<\mu R(21.9)$, equilibrium is confirmed.

### Example 3 — Horizontal plane, moving (kinetic friction)

*A block of mass $4\,\text{kg}$ on rough ground ($\mu=0.3$) is pulled by a $25\,\text{N}$ force at $25°$ above the horizontal, and is moving. Find its acceleration.*

$R=40-25\sin25°\approx29.4\,\text{N}$. Kinetic friction $F=\mu R\approx0.3(29.4)\approx8.83\,\text{N}$, opposing the motion.
$$a=\frac{25\cos25°-8.83}4=\frac{22.66-8.83}4=\frac{13.83}4\approx3.46\,\text{m}\,\text{s}^{-2}$$

### Example 4 — Rough incline, at rest, not limiting

*A particle of weight $55\,\text{N}$ rests on a rough plane inclined at $22°$ ($\mu=0.45$). Find the friction force, and confirm equilibrium is possible.*

$R=55\cos22°\approx51.0\,\text{N}$; $F=55\sin22°\approx20.6\,\text{N}$; $\mu R\approx22.95\,\text{N}$. Since $F<\mu R$, equilibrium is confirmed — not limiting.

### Example 5 — Rough incline, limiting equilibrium (about to slide down)

*A particle rests in limiting equilibrium on a rough plane inclined at $18°$, no other forces acting. Find $\mu$.*

$$\mu=\tan18°\approx0.325$$

### Example 6 — Rough incline, limiting equilibrium (about to slide up)

*A particle of weight $45\,\text{N}$ rests on a rough plane inclined at $28°$ ($\mu=0.35$), held by a force $P$ parallel to the plane, in limiting equilibrium and about to slide **up**. Find $P$.*

Friction now acts **down** the plane (opposing impending upward motion):
$$P=W\sin28°+\mu W\cos28°=45(0.4695)+0.35(45)(0.8829)\approx21.1+13.9\approx35.0\,\text{N}$$

### Example 7 — Rough incline, deceleration moving up

*A particle is projected up a rough plane inclined at $24°$ ($\mu=0.3$). Find its deceleration while moving up.*

$$a_{\text{up}}=g\sin24°+\mu g\cos24°=10(0.4067)+0.3(10)(0.9135)\approx4.07+2.74\approx6.81\,\text{m}\,\text{s}^{-2}$$

### Example 8 — Same incline: does it slide back down?

*For the particle in Example 7, determine whether it slides back down once it momentarily stops, and if so, find its acceleration down the plane.*

$\tan24°\approx0.445>\mu(0.3)$, so it **does** slide back down. Moving down, friction acts up the plane:
$$a_{\text{down}}=g\sin24°-\mu g\cos24°\approx4.07-2.74\approx1.33\,\text{m}\,\text{s}^{-2}$$

### Example 9 — A steeper friction: it does *not* slide back

*A particle is projected up a rough plane inclined at $15°$ ($\mu=0.5$). Determine whether it slides back down once it stops.*

$\tan15°\approx0.268<\mu(0.5)$ — the maximum available friction exceeds the weight's component along the plane, so the particle **remains at rest** once it stops; it does **not** slide back down.

---

## Tips & tricks (exam speed)

- **$F=\mu R$ is only valid at limiting equilibrium, or when the object is actually sliding.** For a particle simply "at rest," find $F$ from resolving, and only compare it to $\mu R$ if asked to justify equilibrium.
- **Once something is moving, friction stops being "up to a maximum" and becomes exactly $\mu R$** — always opposing the actual direction of travel.
- **On any rough incline with no applied force, check $\tan\theta$ vs. $\mu$ before assuming the particle slides** — this single comparison answers "does it move at all?"
- **Friction's direction reverses between "moving up" and "moving down" the same slope** — re-derive the along-plane equation each time, don't assume the same sign carries over.
- **A particle projected up a rough slope, decelerating, does not necessarily slide back down once it stops** — that's a second, separate check (Examples 8 vs. 9).
- **Give $\mu$ to 3 significant figures unless an exact surd/trig value is cleaner** — and sanity-check that $0<\mu<1$ in most syllabus-level answers.

## Common mistakes (from Cambridge examiner reports and marker feedback)

- **Using $F=\mu R$ when the particle is not stated to be in limiting equilibrium** (and isn't moving) — inventing a "maximum" friction where the true friction force is smaller.
- **Forgetting friction reverses direction** between "moving up" and "moving down" the same rough plane.
- **Not checking $\tan\theta$ vs. $\mu$** before concluding a particle slides back down a slope once it stops.
- **Swapping $\sin\theta$ and $\cos\theta$** when resolving weight along/perpendicular to the plane.
- **Treating kinetic friction as "up to $\mu R$"** rather than exactly $\mu R$ once the object is genuinely sliding.
- **Forgetting that an applied force's own vertical/perpendicular component changes $R$**, and hence changes the maximum available friction, before comparing $F$ to $\mu R$.

---

## Checklist of learning and understanding

*Coursebook checklist — transcribed verbatim from the chapter-end box:*

- Friction can take any value up to the limiting value, which depends on the normal contact force, $R$, and the coefficient of friction, $\mu$.
- $F\leqslant\mu R$
- If there is motion, or the object is on the point of slipping or in limiting equilibrium, friction will take the maximum possible value.
- The total contact force is the combination of the normal contact force and the friction.
- If a situation becomes different because a force changes or the direction of motion switches, the normal contact force may be affected, so the friction may change. It is best to draw a new diagram every time a different situation arises.

### Knowledge summary

| Checklist point | What you must be able to do | Where in this file |
|---|---|---|
| Friction up to a limit | At rest, find the friction *needed* for equilibrium; compare it with $\mu R$ to decide "moves / does not move" | Sample Q7, Q8, Q9 |
| $F\le\mu R$ | Always find $R$ first (resolve perpendicular to the surface), then $F_{\max}=\mu R$ | Quick-reference box |
| Moving / limiting ⇒ $F=\mu R$ | Use the equality whenever it moves or is "about to move"; friction opposes the (possible) motion | Sample Q1, Q2, Q6 |
| Total contact force | $C=\sqrt{R^2+F^2}$, at angle $\arctan(R/F)$ to the surface | Sample Q9, Q10 |
| New situation ⇒ new diagram | A pulling rope at an angle changes $R$; reversing direction flips friction; cutting a string changes $R$ | Sample Q11, Q12 |
| *(Implied)* Angle of friction | On the point of slipping on a plane, $\mu=\tan\alpha$ | Sample Q14 |

---

## Practice set

Work top to bottom — difficulty increases. Full solutions are in the Answer Key section below.

**Q1 — Foundation.** A block of weight $70\,\text{N}$ on rough horizontal ground is pulled by a force of $25\,\text{N}$ at $25°$ above the horizontal, in limiting equilibrium. Find $\mu$.
*Why it matters:* direct rehearsal of the basic limiting-friction definition, mirroring Example 1. *Watch out for:* forgetting to subtract the force's vertical component from the weight before finding $R$.

**Q2 — Foundation.** A block of weight $48\,\text{N}$ on rough ground ($\mu=0.35$) is pulled by $12\,\text{N}$ at $15°$ above the horizontal, and stays at rest. Find the friction force, and confirm equilibrium is possible.
*Why it matters:* rehearsal of the non-limiting horizontal case, mirroring Example 2. *Watch out for:* assuming $F=\mu R$ here.

**Q3 — Intermediate.** A block of mass $3\,\text{kg}$ on rough ground ($\mu=0.25$) is pulled by a $18\,\text{N}$ force at $20°$ above the horizontal, and is moving. Find its acceleration.
*Why it matters:* rehearsal of the kinetic-friction case, mirroring Example 3. *Watch out for:* using the static inequality $F\leq\mu R$ instead of the equality that holds once the block is actually moving.

**Q4 — Intermediate.** A particle of weight $38\,\text{N}$ rests on a rough plane inclined at $19°$ ($\mu=0.4$). Find the friction force, and confirm equilibrium is possible.
*Why it matters:* rehearsal of the non-limiting inclined case, mirroring Example 4. *Watch out for:* assuming limiting equilibrium without checking.

**Q5 — Intermediate.** A particle rests in limiting equilibrium on a rough plane inclined at $21°$, no other forces acting. Find $\mu$.
*Why it matters:* direct rehearsal of the $\mu=\tan\theta$ result, mirroring Example 5. *Watch out for:* forgetting the weight cancels out of the equation entirely.

**Q6 — Challenge.** A particle of weight $50\,\text{N}$ rests on a rough plane inclined at $26°$ ($\mu=0.3$), held by a force $P$ parallel to the plane, in limiting equilibrium and about to slide up. Find $P$.
*Why it matters:* rehearsal of the "about to slide up" case, mirroring Example 6. *Watch out for:* using the wrong sign for friction (it should act down the plane here, not up).

**Q7 — Challenge.** A particle is projected up a rough plane inclined at $27°$ ($\mu=0.35$). Find (a) its deceleration while moving up, (b) whether it slides back down once it stops, and if so, its acceleration down.
*Why it matters:* the hardest single question in this chapter — combining Examples 7 and 8's two steps into one. *Watch out for:* stopping after part (a) without checking the slide-back condition.

**Q8 — Challenge (synthesis).** A particle is projected up a rough plane inclined at $12°$ ($\mu=0.4$). Determine whether it slides back down once it stops, justifying your answer.
*Why it matters:* the contrasting "does not slide back" case, mirroring Example 9 — testing whether you check the condition rather than assuming it always slides back. *Watch out for:* concluding it slides back without comparing $\tan\theta$ and $\mu$.

---

## Answer key

<details>
<summary>Click to reveal full worked solutions</summary>

**A1.** $R=70-25\sin25°\approx59.4\,\text{N}$. $F=25\cos25°\approx22.66\,\text{N}=\mu R \implies \mu\approx\dfrac{22.66}{59.4}\approx0.381$.

**A2.** $R=48-12\sin15°\approx44.9\,\text{N}$. $F=12\cos15°\approx11.6\,\text{N}$. $\mu R\approx0.35(44.9)\approx15.7\,\text{N}$. Since $F<\mu R$, equilibrium confirmed.

**A3.** $R=30-18\sin20°\approx23.8\,\text{N}$. $F=\mu R\approx0.25(23.8)\approx5.96\,\text{N}$.
$$a=\frac{18\cos20°-5.96}3=\frac{16.92-5.96}3\approx\frac{10.96}3\approx3.65\,\text{m}\,\text{s}^{-2}$$

**A4.** $R=38\cos19°\approx35.9\,\text{N}$; $F=38\sin19°\approx12.4\,\text{N}$; $\mu R\approx0.4(35.9)\approx14.4\,\text{N}$. Since $F<\mu R$, equilibrium confirmed.

**A5.** $\mu=\tan21°\approx0.384$.

**A6.** $P=W\sin26°+\mu W\cos26°=50(0.4384)+0.3(50)(0.8988)\approx21.9+13.5\approx35.4\,\text{N}$.

**A7.** (a) $a_{\text{up}}=g\sin27°+\mu g\cos27°=10(0.4540)+0.35(10)(0.8910)\approx4.54+3.12\approx7.66\,\text{m}\,\text{s}^{-2}$.
(b) $\tan27°\approx0.510>\mu(0.35)$, so it slides back down: $a_{\text{down}}\approx4.54-3.12\approx1.42\,\text{m}\,\text{s}^{-2}$.

**A8.** $\tan12°\approx0.213<\mu(0.4)$ — the maximum friction exceeds the weight's along-plane component, so the particle does **not** slide back; it remains at rest once it stops.

</details>

---

## Question-type workflows

Every sample question in this chapter falls into one of 5 types. Learn the type's workflow, then use the question numbers to practise it (17 questions in total).

### Type A — Limiting equilibrium / point of slipping

**Seen in:** Q1, Q6, Q10

**Spot it:** The words 'on the point of slipping', 'about to move' or 'limiting'.

**Workflow**

1. Resolve perpendicular to the surface ⇒ $R$
2. Set $F=\mu R$
3. Friction opposes the motion that is about to happen
4. Resolve parallel; solve the equations together

**Trap:** Using $F=\mu mg$ when a pulling force at an angle changes $R$.

### Type B — Range of a force for equilibrium

**Seen in:** Q2, Q16, Q17

**Spot it:** 'Find the set of values' or 'show that $\mu\geq$…'.

**Workflow**

1. Find $R$ and $F_{\max}=\mu R$
2. Case 1 — about to slide down: friction acts up
3. Case 2 — about to slide up: friction acts down
4. Solve each case for the boundary value
5. Write the inequality between the two values

**Trap:** Only doing one case, so half the range is missing.

### Type C — Does it move?

**Seen in:** Q7, Q8, Q9

**Spot it:** The body starts at rest and you must decide whether it moves.

**Workflow**

1. Find $R$ and $F_{\max}=\mu R$
2. Find the friction NEEDED for equilibrium
3. Needed $\leq F_{\max}$ ⇒ stays at rest; friction = needed value
4. Needed $> F_{\max}$ ⇒ moves; use $F=\mu R$ and $F_{\text{net}}=ma$
5. Total contact force: $\sqrt{R^2+F^2}$ if asked

**Trap:** Setting $F=\mu R$ for a body that is not moving.

### Type D — Moving with friction

**Seen in:** Q3, Q4, Q5, Q11, Q12, Q15

**Spot it:** The body is sliding; the question wants an acceleration, speed, distance or time.

**Workflow**

1. New diagram for each direction of motion
2. $R$ from perpendicular resolving
3. $F=\mu R$, opposing the motion
4. Along the slope: resultant force $=ma$ (include any given resistance)
5. SUVAT; after a change (string cut, reversal) start again at step 1

**Trap:** Keeping the same friction direction after the body turns round.

### Type E — Proofs with several surfaces

**Seen in:** Q13, Q14

**Spot it:** Letters instead of numbers; two surfaces or two stages.

**Workflow**

1. Stage 1: $a$ in symbols, $v^2=u^2+2as$
2. Stage 2: new $\mu$ or angle, same method
3. Link the stages through the shared speed
4. Rearrange for the required expression

**Trap:** Dropping the $g$ when writing deceleration as $\mu g$.

---

## Sample questions (coursebook end-of-chapter set)

Transcribed from the coursebook's chapter-end exercise in the original order (17 questions — Q16 and Q17 were found at the start of the chapter 5 screenshot folder and belong to this friction set). Each has a **Workflow** and a hidden **Worked solution**. Take $g=10\,\text{m}\,\text{s}^{-2}$.

```mermaid
flowchart TD
    A[New situation = new force diagram] --> B[Resolve perpendicular to the surface: find R]
    B --> C[F_max = mu R]
    C --> D{Moving, or on the point of moving?}
    D -- yes --> E[F = mu R, opposing the motion]
    D -- at rest, unknown --> F[Find friction needed for equilibrium]
    F --> G{Needed <= mu R?}
    G -- yes --> H[Stays at rest; friction = needed value]
    G -- no --> I[Moves; F = mu R]
    E --> J[Parallel to surface: F_net = ma, then SUVAT]
    I --> J
```

### Sample Q1 — On the point of slipping

A horizontal force, $T$, acts on a particle of mass $12\,\text{kg}$, which is on a rough horizontal plane. Given that the particle is on the point of slipping and that the coefficient of friction is $0.35$, find the size of $T$.

**Workflow**
1. $R=mg$. 2. Point of slipping ⇒ $T=F=\mu R$.

<details>
<summary>Worked solution</summary>

$T=0.35\times120=42\,\text{N}$.

</details>

### Sample Q2 — Range of $P$ for equilibrium

A particle of mass $15\,\text{kg}$ is on a slope at an angle $25^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.3$. A force, $P$, acts up the slope along the line of greatest slope. Find the set of values for $P$ for the particle to be in equilibrium.

**Workflow**
1. $R=mg\cos25^\circ$, $F_{\max}=0.3R$.
2. Smallest $P$: about to slide **down** — friction acts up: $P+F_{\max}=mg\sin25^\circ$.
3. Largest $P$: about to slide **up** — friction acts down: $P=mg\sin25^\circ+F_{\max}$.

<details>
<summary>Worked solution</summary>

$R=150\cos25^\circ=135.9$, $F_{\max}=40.8$, $mg\sin25^\circ=63.4$.
$22.6\le P\le104.2$ (N).

</details>

### Sample Q3 — Bowling ball

A bowler rolls a ten-pin bowling ball of mass $4\,\text{kg}$ along a horizontal lane. The ball is released with a speed of $9\,\text{m}\,\text{s}^{-1}$. The coefficient of friction between the ball and the lane is $0.04$. The first pin is $18.5\,\text{m}$ away. Find the speed at which the ball hits the pin.

**Workflow**
1. Deceleration $=\mu g$ (mass cancels). 2. $v^2=u^2+2as$.

<details>
<summary>Worked solution</summary>

$a=-0.4$; $v^2=81-2(0.4)(18.5)=66.2 \Rightarrow v\approx8.14\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q4 — Brick pushed up a slope

A brick of mass $4.3\,\text{kg}$ is being pushed up a slope by a force of $40\,\text{N}$ parallel to the slope. The slope is at $13^\circ$ to the horizontal and the coefficient of friction between the brick and the slope is $0.55$. Find the acceleration of the brick.

**Workflow**
1. $R=mg\cos13^\circ$; $F=0.55R$ acting down the slope.
2. $40-F-mg\sin13^\circ=ma$.

<details>
<summary>Worked solution</summary>

$R=41.90$, $F=23.04$, $mg\sin13^\circ=9.67$; $a=\dfrac{40-23.04-9.67}{4.3}\approx1.69\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q5 — Launching a boat

A boat of mass $5$ tonnes is being launched from rest into the sea by sliding it down a ramp. The ramp is at $5^\circ$ to the horizontal and is lubricated so the coefficient of friction is only $0.08$. The ramp is $40\,\text{m}$ long before the boat enters the sea. Find the speed with which the boat enters the sea.

**Workflow**
1. $a=g(\sin5^\circ-\mu\cos5^\circ)$ (mass cancels). 2. $v^2=2as$.

<details>
<summary>Worked solution</summary>

$a=10(0.08716-0.07970)=0.0746$; $v^2=2(0.0746)(40)=5.97 \Rightarrow v\approx2.44\,\text{m}\,\text{s}^{-1}$.

</details>

### Sample Q6 — Bag in limiting equilibrium

A bag of mass $49\,\text{kg}$ is on rough horizontal ground with coefficient of friction $0.3$. A force $T$ acts at $\theta$ above the horizontal, where $\sin\theta=\tfrac35$ and the bag is in limiting equilibrium. Show that $R=\dfrac{8T}3$, where $R$ is the normal contact force, and find another equation relating $R$ and $T$. Hence, find $R$ and $T$.

**Workflow**
1. Horizontal: $T\cos\theta=\mu R$ with $\cos\theta=\tfrac45$.
2. Vertical: $R+T\sin\theta=mg$.
3. Substitute.

<details>
<summary>Worked solution</summary>

$\tfrac45T=0.3R \Rightarrow R=\dfrac{8T}3$. ✓ Vertical: $R+\tfrac35T=490$.
$\tfrac{8T}3+\tfrac{3T}5=\tfrac{49T}{15}=490 \Rightarrow T=150\,\text{N}$, $R=400\,\text{N}$.

</details>

### Sample Q7 — Book on a plank

A book of mass $1.3\,\text{kg}$ is on a plank of wood, which is held at an angle of $16^\circ$ to the horizontal. The coefficient of friction between the book and the plank is $0.45$.

**a.** Show that the book remains at rest and find the size of the frictional force.

**b.** The book is held stationary while the plank is raised to make an angle of $27^\circ$ with the horizontal. Show that when the book is released it accelerates down the slope, and find the size of the acceleration.

**Workflow**
1. Friction needed $=mg\sin\theta$; available $=\mu mg\cos\theta$ — compare (equivalently compare $\tan\theta$ with $\mu$).
2. (b) Moving: $a=g(\sin\theta-\mu\cos\theta)$.

<details>
<summary>Worked solution</summary>

**a.** Needed $=13\sin16^\circ=3.58\,\text{N}$; available $=0.45\times13\cos16^\circ=5.62\,\text{N}$. Needed < available ⇒ at rest; friction $=3.58\,\text{N}$.

**b.** Needed $=13\sin27^\circ=5.90$; available $=0.45\times13\cos27^\circ=5.21$ ⇒ slides. $a=10(\sin27^\circ-0.45\cos27^\circ)\approx0.530\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q8 — Tug of war over a toy *(Problem solving)*

Two boys are arguing over who gets to play with a toy. The toy has mass $3\,\text{kg}$ and is at rest on rough horizontal ground with a coefficient of friction of $0.3$. The older boy pulls with a force of $26\,\text{N}$ at an angle of $39^\circ$ above the horizontal. The younger boy pulls in the opposite direction with a force of $24\,\text{N}$ at an angle of $9^\circ$ above the horizontal. Determine whether the toy moves. If it accelerates, find the size of the acceleration and direction. If not, find the size of the friction.

**Workflow**
1. Vertical: both pulls reduce $R$: $R=mg-26\sin39^\circ-24\sin9^\circ$.
2. Horizontal: net pull $=24\cos9^\circ-26\cos39^\circ$ (which way?).
3. Compare with $\mu R$; if bigger, $a=(\text{net}-\mu R)/m$.

<details>
<summary>Worked solution</summary>

$R=30-16.36-3.75=9.88\,\text{N}$, $F_{\max}=2.96\,\text{N}$. Net horizontal $=23.70-20.21=3.50\,\text{N}$ towards the **younger** boy.
$3.50>2.96$ ⇒ it moves towards the younger boy with $a=\dfrac{3.50-2.96}3\approx0.178\,\text{m}\,\text{s}^{-2}$.

</details>

### Sample Q9 — Total contact force on a slope

A mass of $6\,\text{kg}$ is on a slope at an angle of $14^\circ$ to the horizontal. The coefficient of friction between the slope and the mass is $0.4$. There is a force of $5\,\text{N}$ acting down the slope and parallel to it.

**a.** Show that the force is not great enough to overcome friction, and find the magnitude of the total contact force between the mass and the slope.

**b.** When the force of $5\,\text{N}$ is removed, find the total contact force and the angle it makes with the slope.

**Workflow**
1. $R=mg\cos14^\circ$; compare down-slope push ($mg\sin14^\circ+5$) with $\mu R$.
2. Friction $=$ push needed; $C=\sqrt{R^2+F^2}$.
3. (b) Only weight and contact force act ⇒ $C=mg$, vertical.

<details>
<summary>Worked solution</summary>

**a.** $R=58.22$, $\mu R=23.29$; down-slope push $=14.52+5=19.52<23.29$ ⇒ no motion. $F=19.52$; $C=\sqrt{58.22^2+19.52^2}\approx61.4\,\text{N}$.

**b.** $F=14.52$; $C=\sqrt{58.22^2+14.52^2}=60\,\text{N}$ (equal to the weight, acting vertically upwards), at $\arctan\tfrac{58.22}{14.52}=76^\circ$ to the slope.

</details>

### Sample Q10 — Box held by a horizontal force

A box of mass $9\,\text{kg}$ rests on a slope, which is at an angle of $34^\circ$ to the horizontal. It is held in place by a horizontal force of $20\,\text{N}$.

**a.** By considering the total contact force as a single force, or otherwise, find the size of the total contact force.

**b.** Given that friction is limiting, find the coefficient of friction between the box and the slope.

**Workflow**
1. Three forces in equilibrium: weight ($90$ down), $20$ horizontal, contact force $C$ ⇒ $C=\sqrt{90^2+20^2}$.
2. (b) Resolve perpendicular and parallel to the slope for $R$ and $F$; $\mu=F/R$.

<details>
<summary>Worked solution</summary>

**a.** $C=\sqrt{8500}\approx92.2\,\text{N}$.

**b.** $R=90\cos34^\circ+20\sin34^\circ=85.80$; $F=90\sin34^\circ-20\cos34^\circ=33.75$; $\mu=\dfrac{33.75}{85.80}\approx0.393$.

</details>

### Sample Q11 — Projected up a rough slope

A particle of mass $6\,\text{kg}$ is on a slope at an angle of $20^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.1$. The particle is $5\,\text{m}$ from the bottom of the slope. It is projected up the slope with speed $4\,\text{m}\,\text{s}^{-1}$.

**a.** Find the distance travelled up the slope from the starting point until the particle comes to rest.

**b.** Find the time until the particle reaches the bottom of the slope.

**Workflow**
1. Up: friction and weight component both down the slope: $a=-g(\sin20^\circ+\mu\cos20^\circ)$.
2. At rest: check $\tan20^\circ>\mu$ ⇒ it slides back.
3. Down: friction now up the slope: $a=g(\sin20^\circ-\mu\cos20^\circ)$ over $5+s$ m.

<details>
<summary>Worked solution</summary>

**a.** $a=-4.36$; $s=\dfrac{16}{8.72}\approx1.83\,\text{m}$ (time $0.917\,\text{s}$).

**b.** $a=2.48$ over $6.83\,\text{m}$: $t=\sqrt{\dfrac{2(6.83)}{2.48}}\approx2.35\,\text{s}$. Total $\approx3.26\,\text{s}$.

</details>

### Sample Q12 — Rope at an angle on a slope, then cut

A particle of mass $8\,\text{kg}$ is at rest on a slope at angle $15^\circ$ to the horizontal. The coefficient of friction between the particle and the slope is $0.05$. The particle is pulled up the slope by a rope with tension $30\,\text{N}$ at an angle of $20^\circ$ above the line of the slope.

**a.** Find the acceleration of the particle.

After travelling $10\,\text{m}$ the string is cut and there is no tension.

**b.** Find the speed of the particle when the string is cut.

The particle slows down until coming to rest.

**c.** Find how far the particle has travelled in total when it reaches its highest point on the slope.

**d.** Find the total time until it reaches that point.

**Workflow**
1. With rope: $R=mg\cos15^\circ-30\sin20^\circ$ (rope lifts it off the slope).
2. Parallel: $30\cos20^\circ-mg\sin15^\circ-\mu R=ma$.
3. After the cut: **new** $R=mg\cos15^\circ$; deceleration $g\sin15^\circ+\mu g\cos15^\circ$.

<details>
<summary>Worked solution</summary>

**a.** $R=77.27-10.26=67.01$, $F=3.35$; $a=\dfrac{28.19-20.71-3.35}8\approx0.517\,\text{m}\,\text{s}^{-2}$.

**b.** $v^2=2(0.517)(10)=10.34 \Rightarrow v\approx3.22\,\text{m}\,\text{s}^{-1}$.

**c.** Deceleration $=\dfrac{20.71+3.86}8=3.07$; extra distance $=\dfrac{10.34}{6.14}\approx1.68\,\text{m}$. Total $\approx11.7\,\text{m}$.

**d.** $t=\dfrac{3.215}{0.517}+\dfrac{3.215}{3.07}=6.22+1.05\approx7.27\,\text{s}$.

</details>

### Sample Q13 — Two surfaces *(Proof)*

A particle of mass $m$ is on rough, horizontal ground with coefficient of friction $\mu_1$. It is initially moving at speed $u\,\text{m}\,\text{s}^{-1}$. After a distance $x\,\text{m}$ the surface changes to another surface with coefficient of friction $\mu_2$. The particle comes to rest, having travelled a distance of $y\,\text{m}$ on this surface. Show that $\mu_2=\dfrac{u^2-2\mu_1gx}{2gy}$.

**Workflow**
1. Surface 1: deceleration $\mu_1g$ → $v^2=u^2-2\mu_1gx$.
2. Surface 2: $0=v^2-2\mu_2gy$.

<details>
<summary>Worked solution</summary>

$0=u^2-2\mu_1gx-2\mu_2gy \Rightarrow \mu_2=\dfrac{u^2-2\mu_1gx}{2gy}$. ✓

</details>

### Sample Q14 — Tilting plank, then level floor *(Proof)*

A mass of $m$ is at rest on a plank of wood on level ground with coefficient of friction $\mu_1$. One end of the plank is lifted until the mass starts to slip. The angle at which this happens is $\alpha$.

**a.** Show that $\mu_1=\tan\alpha$.

The angle of the plank is then raised to an angle $\beta$ and the mass is held in place. The mass is then released and travels a distance $x$ down the slope. At the end of the slope the particle slides along the level ground, slowing down under friction where the coefficient of friction is $\mu_2$, until coming to rest at a distance $y$ from the bottom of the slope. You may assume the mass starts sliding along the floor at the same speed as it has when it reaches the end of the slope.

**b.** Show that $\mu_2=\dfrac{x(\sin\beta-\tan\alpha\cos\beta)}y$.

**Workflow**
1. (a) Limiting: $mg\sin\alpha=\mu_1mg\cos\alpha$.
2. (b) Slope: $a=g(\sin\beta-\mu_1\cos\beta)$, $v^2=2ax$. Floor: $0=v^2-2\mu_2gy$.

<details>
<summary>Worked solution</summary>

**a.** $\mu_1=\dfrac{\sin\alpha}{\cos\alpha}=\tan\alpha$. ✓

**b.** $v^2=2gx(\sin\beta-\tan\alpha\cos\beta)=2\mu_2gy \Rightarrow \mu_2=\dfrac{x(\sin\beta-\tan\alpha\cos\beta)}y$. ✓

</details>

### Sample Q15 — Up a rough plane (9709/43/O/N/13 Q1)

A particle moves up a line of greatest slope of a rough plane inclined at an angle $\alpha$ to the horizontal, where $\sin\alpha=0.28$. The coefficient of friction between the particle and the plane is $\tfrac13$.

**a.** Show that the acceleration of the particle is $-6\,\text{m}\,\text{s}^{-2}$. **[3]**

**b.** Given that the particle's initial speed is $5.4\,\text{m}\,\text{s}^{-1}$, find the distance that the particle travels up the plane. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q1 November 2013*

**Workflow**
1. $\cos\alpha=0.96$ (7–24–25 triangle). 2. $a=-g(\sin\alpha+\mu\cos\alpha)$. 3. $s=u^2/(2|a|)$.

<details>
<summary>Worked solution</summary>

**a.** $a=-10(0.28+\tfrac13\times0.96)=-10(0.6)=-6\,\text{m}\,\text{s}^{-2}$. ✓

**b.** $s=\dfrac{5.4^2}{12}=2.43\,\text{m}$.

</details>

### Sample Q16 — Block held by a 7.2 N force (9709/41/O/N/14 Q3)

A block of weight $7.5\,\text{N}$ is at rest on a plane which is inclined to the horizontal at angle $\alpha$, where $\tan\alpha=\tfrac7{24}$. The coefficient of friction between the block and the plane is $\mu$. A force of magnitude $7.2\,\text{N}$ acting parallel to a line of greatest slope is applied to the block. When the force acts up the plane (see Fig. 1) the block remains at rest.

**a.** Show that $\mu\geqslant\tfrac{17}{24}$. **[4]**

When the force acts down the plane (see Fig. 2) the block slides downwards.

**b.** Show that $\mu<\tfrac{31}{24}$. **[2]**

*Cambridge International AS & A Level Mathematics 9709 Paper 41 Q3 November 2014*

**Workflow**
1. 7–24–25 triangle: $\sin\alpha=\tfrac7{25}$, $\cos\alpha=\tfrac{24}{25}$ ⇒ $R=7.2$, weight component $=2.1$.
2. Fig. 1: net push up the slope $=7.2-2.1$ ⇒ friction needed acts down; needed $\le\mu R$.
3. Fig. 2: push down $=7.2+2.1$ exceeds $\mu R$ (it slides).

<details>
<summary>Worked solution</summary>

**a.** $5.1\le7.2\mu \Rightarrow \mu\ge\dfrac{5.1}{7.2}=\dfrac{17}{24}$. ✓

**b.** $9.3>7.2\mu \Rightarrow \mu<\dfrac{9.3}{7.2}=\dfrac{31}{24}$. ✓

</details>

### Sample Q17 — Set of values of $P$ (9709/43/O/N/12 Q6)

The diagram shows a particle of mass $0.6\,\text{kg}$ on a plane inclined at $25^\circ$ to the horizontal. The particle is acted on by a force of magnitude $P\,\text{N}$ directed up the plane parallel to a line of greatest slope. The coefficient of friction between the particle and the plane is $0.36$. Given that the particle is in equilibrium, find the set of possible values of $P$. **[9]**

*Cambridge International AS & A Level Mathematics 9709 Paper 43 Q6 November 2012*

**Workflow**
1. $R=0.6g\cos25^\circ$, $F_{\max}=0.36R$.
2. Two limiting cases: about to slide down (friction up) and about to slide up (friction down).

<details>
<summary>Worked solution</summary>

$R=5.438$, $F_{\max}=1.958$, $0.6g\sin25^\circ=2.536$.
Lower: $P=2.536-1.958=0.578$; upper: $P=2.536+1.958=4.49$. So $0.578\le P\le4.49$.

</details>

---

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold (kinetic friction during motion, an "about to slide up" case, the combined deceleration-then-slide-back question, and correctly ruling out a slide-back — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Sources:** the *Checklist of learning and understanding* and the *Sample questions* bank above were transcribed from the coursebook's own chapter-end screenshots (checklist verbatim; questions in their original order, with Cambridge 9709 past-paper citations where the coursebook gives them). Workflows and worked solutions are this repo's own, and every numerical answer was re-computed (with $g=10\,	ext{m}\,	ext{s}^{-2}$). The examples and practice set earlier in the file are original questions written in the same style.

---

**This is chapter 4 of 9 in Mechanics (Paper 4).** Next up: **Chapter 5 — Connected particles**.
