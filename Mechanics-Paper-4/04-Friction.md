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

- The contact force between a particle and a rough surface can be represented by two components: the normal reaction $R$, perpendicular to the surface, and the frictional force $F$, along it.
- Friction satisfies $F\leq\mu R$, where $\mu$ is the coefficient of friction; $F=\mu R$ only when the particle is in limiting equilibrium ("about to slip") or is actually sliding.
- On a rough plane with no other forces, a particle stays at rest if $\mu\geq\tan\theta$, and slides if $\mu<\tan\theta$.
- Moving up a rough plane, both gravity and friction oppose the motion: deceleration $=g\sin\theta+\mu g\cos\theta$.
- Moving down a rough plane, friction acts up the slope: acceleration $=g\sin\theta-\mu g\cos\theta$ — genuine only if $\tan\theta>\mu$.
- A particle that comes to rest partway up a rough plane must be re-checked against $\tan\theta$ vs. $\mu$ to see whether it slides back down.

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

## Spaced recall

Revisit this chapter at **+1 day**, **+3 days**, and **+7 days**. On each return, re-do Q3, Q6, Q7, and Q8 cold (kinetic friction during motion, an "about to slide up" case, the combined deceleration-then-slide-back question, and correctly ruling out a slide-back — the question types most likely to appear as the hardest on the real Paper 4) before moving on.

## Further reading / real past-paper practice

- [zNotes](https://znotes.org/) — concise CAIE-specific summary notes; search for the Mechanics (Paper 4) section.
- [PapaCambridge](https://pastpapers.papacambridge.com/papers/caie/as-and-a-level-mathematics-9709) — real past papers, mark schemes, and examiner reports for 9709/4.
- [Physics & Maths Tutor](https://www.physicsandmathstutor.com/) — topic-sorted past paper questions; search their site for CIE Mechanics (Paper 4) resources.
- [Save My Exams](https://www.savemyexams.com/) — revision notes cross-checked against zNotes; search their site for CIE 9709 Mechanics.
- [Cambridge International's own 9709 syllabus & past papers page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-mathematics-9709/past-papers/) — authoritative syllabus objectives.

**Note on access:** as with the previous chapters, WebFetch (direct page browsing) is not available in this sandboxed environment, so this file was built from the syllabus's own stated objectives, the coursebook's stated chapter structure, and general 9709 Mechanics knowledge. The worked examples and practice set are original. If you send a real end-of-chapter set, I'll fold it in with full citations.

---

**This is chapter 4 of 9 in Mechanics (Paper 4).** Next up: **Chapter 5 — Connected particles**.
