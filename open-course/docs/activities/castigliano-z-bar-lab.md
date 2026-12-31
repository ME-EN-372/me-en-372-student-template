# Lab Sheet: Castigliano Z-Bar: A Summation of Integrals You Can Hold

> **RETIRED, August 2026.** Castigliano's theorem was cut from ME EN 372
> (instructor ruling, issue 78), and this sheet was its hands-on
> companion. It is kept, unedited below this line, so the catalog link
> still resolves and so the kit design is not lost if the theorem ever
> comes back. **Do not run it as scheduled material.** The deflection
> unit's demonstration was then planned as the dial-gauge bending beam
> at L12, which did not run.

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** CZ-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can estimate how much a member deflects.
**Shigley sections:** §4-7 to §4-10 (strain energy, Castigliano's theorem); §3-12 (torsion, incl. closed vs. open thin-walled sections, optional aside)
**Duration:** 50 min long form (this sheet) or 20 min front-of-room demo (Sections 5.1-5.3 only)
**Group size:** 3-4 students per mini-kit, plus one front-of-room pool-noodle unit &nbsp;|&nbsp; **Per-kit materials cost:** ≈ \$2 to \$3 (3D-printed; reusable across semesters)

> *Companion handout to Activity 3.4 in `../hands-on-activities.md`. The geometry (segment lengths in ratio 2 : 5 : 6) deliberately mirrors the bent-bar Castigliano example worked in lecture, so the demo and the homework are the same problem.*

---

## 1 · Learning Objectives

By the end of this session you should be able to:

1. Write the internal bending moment M(x) and torsion T(x) for every segment of a bent cantilever bar loaded transverse to its plane, and assemble the tip deflection as a **sum of Castigliano integrals** δ = Σ ∫ (M/EI)(∂M/∂P) dx + Σ ∫ (T/GJ)(∂T/∂P) dx.
2. Explain physically why the integrals **add**: in a statically determinate serial (cantilever-chain) structure, each segment's compliance acts in series, so freezing a segment removes exactly its integrals from the sum and nothing else.
3. Predict each segment's **percentage share** of the tip deflection using only length ratios (the material properties cancel), then verify the prediction by measurement.
4. Use two independent physical manipulations, **re-clamping at successive joints** ("moving the wall" = truncating the series) and **rigid sleeves** (isolating one segment's integrals), and reconcile the two.
5. Explain why the segment that *feels* floppiest under your fingers is **not** the one that contributes most to tip deflection (the moment arm in M(x) = P·x is doing the work).

---

## 2 · Background (read **before** class)

### The system

A round bar is bent into a flat **Z (staircase) shape** and cantilevered from a wall, all in a horizontal plane. A force **P acts straight down at the free tip A**, perpendicular to the plane of the frame. Segment lengths are in the ratio

> ℓ₁ : ℓ₂ : ℓ₃ = 2 : 5 : 6 &nbsp;&nbsp;(tip segment : middle segment : base segment)

![Castigliano Z-bar demo: the five integrals and the move-the-wall configurations](figures/castigliano-z-bar-demo.svg)

Because the load is out of plane, the two segments that are **perpendicular to the lever arm of downstream material carry torsion as well as bending**. Cutting each segment and applying equilibrium to the free (tip-side) portion gives:

| Segment | Local coordinate | Bending moment | Torsion |
|---|---|---|---|
| 1 (tip, length ℓ₁) | x₁ from tip A | M₁ = P·x₁ | 0 |
| 2 (middle, length ℓ₂) | x₂ from joint C | M₂ = P·x₂ | T₂ = P·ℓ₁ (constant) |
| 3 (base, length ℓ₃) | x₃ from joint B | M₃ = P·(ℓ₁ + x₃) | T₃ = P·ℓ₂ (constant) |

Castigliano's theorem (Shigley §4-10), neglecting transverse shear and axial energy, gives the vertical tip deflection as **five integrals**:

$$\delta_{tip} = \int_0^{\ell_1} \frac{M_1}{EI}\frac{\partial M_1}{\partial P}\,dx_1
+ \int_0^{\ell_2} \frac{M_2}{EI}\frac{\partial M_2}{\partial P}\,dx_2
+ \int_0^{\ell_2} \frac{T_2}{GJ}\frac{\partial T_2}{\partial P}\,dx_2
+ \int_0^{\ell_3} \frac{M_3}{EI}\frac{\partial M_3}{\partial P}\,dx_3
+ \int_0^{\ell_3} \frac{T_3}{GJ}\frac{\partial T_3}{\partial P}\,dx_3$$

### Why the demo works: compliances in series

The bar is a statically determinate cantilever chain, so the internal loads M(x) and T(x) in any segment depend **only on P and the geometry between that section and the tip**, not on how flexible the other segments are. Consequence: if you make some segments rigid (clamp the bar at a joint, or splint a segment with a stiff sleeve), the surviving flexible segments keep exactly the same integrands, and the measured tip deflection is exactly the surviving subset of the five integrals. **Fixing parts of the system deletes terms from the sum. Nothing else changes.**

That gives two manipulations, shown in panel (b) of the figure:

- **Move the wall (partial sums).** Clamp at wall D → δ₁₂₃ (all five integrals). Re-clamp at joint B → δ₁₂ (segment 1 + 2 integrals). Re-clamp at joint C → δ₁ (segment-1 bending only). You are watching the series Σ∫ build up term by term.
- **Sleeve one segment out (single terms).** With the wall clamp in place, splint two of the three segments with rigid sleeves; the tip deflection is (approximately) the remaining segment's integrals alone. Unlike the partial-sum differences, these are *independent* measurements, so Σδᵢ ≈ δ₁₂₃ is a real experimental check, not an identity.

### The prediction (material properties cancel)

Evaluating the five integrals with uniform cross-section and taking GJ = EI for simplicity, in units where ℓ₁ = 2, ℓ₂ = 5, ℓ₃ = 6 (any length unit; the *shares* are scale-invariant):

| Term | Integral evaluates to (× P/EI) | Share of δ_tip |
|---|---:|---:|
| Segment 1 bending: ∫₀² (P x₁²) dx₁ → ℓ₁³/3 | 2.67 | 0.7 % |
| Segment 2 bending: ℓ₂³/3 | 41.67 | 10.9 % |
| Segment 2 torsion: ℓ₁²·ℓ₂ | 20.00 | 5.2 % |
| Segment 3 bending: [(ℓ₁+ℓ₃)³ − ℓ₁³]/3 | 168.00 | 43.9 % |
| Segment 3 torsion: ℓ₂²·ℓ₃ | 150.00 | 39.2 % |
| **Total δ₁₂₃** | **382.3** | **100 %** |

So the predicted **partial sums** are δ₁ ≈ 0.7 %, δ₁₂ ≈ 16.8 %, δ₁₂₃ = 100 %, and **44 % of the whole tip deflection is torsion**, which never shows up as visible "sag" of the segment that carries it.

> **Foam-rod honesty note.** For a round polymer-foam rod, J = 2I and G ≈ 0.4E, so GJ ≈ 0.8·EI; redoing the table moves the segment shares only slightly (≈ 0.6 / 16 / 84 %). The *ranking and rough shares are robust* to the material assumption, which is exactly why you can predict them without knowing E or G. Castigliano's theorem also assumes **linear-elastic, small deflections**; the foam demo deliberately exaggerates deflections so you can see them, so keep the load small (target δ₁₂₃ ≲ 10-15 % of the developed length) and expect a few-percent nonlinearity error.

**Prerequisite reading:** Shigley §4-7 to §4-10; skim §3-12 if you want the sleeve-seam torsion aside in Section 5.4 to land.

---

## 3 · Warm-up (work these before class; nothing is handed in)

**P-1.** Starting from a free-body cut of each segment, derive M(x) and T(x) for all three segments of the Z-bar (fill in the Background table yourself before checking it). One or two lines of equilibrium per segment is enough.

**P-2.** Evaluate all five Castigliano integrals symbolically in terms of P, ℓᵢ, EI, GJ. Then substitute ℓ₁ = 2, ℓ₂ = 5, ℓ₃ = 6 and GJ = EI, and confirm the values in the Background table.

**P-3.** Compute the predicted partial sums δ₁/δ₁₂₃ and δ₁₂/δ₁₂₃ as percentages.

**P-4. Signed prediction (do not revise after testing):** (a) Rank the three segments by their contribution to tip deflection. (b) Write your predicted percentage share for each segment. (c) Predict what fraction of the total is torsion. Sign and date.

**P-5.** Real-world transfer: a bicycle pedal spindle, crank arm, and bottom-bracket shaft form a serial chain loaded by your foot, much like this Z-bar. Which member do you expect dominates the deflection your foot feels, and is its dominant energy term bending or torsion? One sentence of justification.

---

## 4 · Materials

### Front-of-room unit (one per class)

| Item | Qty | Notes |
|---|---:|---|
| Pool noodle, ≈ 2.5 in dia (Tier-1 BOM item 1) | 1-2 | Cut segments 8 in / 20 in / 24 in (= 2:5:6 with u = 4 in), plus 2 × 6-in joint stubs. |
| 1-in hardwood dowel or 3/4-in PVC, ~36 in | 1 | Cut into 4 × ~8-in elbow stubs; each stub bridges a 90° joint through the noodle core. |
| Construction adhesive + duct tape + 4 coarse drywall screws | as needed | Adhesive + a screw through noodle into each stub = anti-rotation (the joints must transmit **torque**, not just moment). |
| 3-in PVC DWV/S&D pipe, 2 ft | 1 | Cut into 6 half-shell sleeve halves (2 per segment length ≈ 6 / 16 / 20 in), i.e., slit lengthwise into clamshells. |
| Velcro straps or 3-in hose clamps | 6-8 | Clamp the clamshells onto a segment. Keep a roll of packing tape to close the seam (see torsion aside, §5.4). |
| Wood saddle blocks (V-notched 2×4 offcuts) + 2 C-clamps (Tier-2 BOM item 18) | 2 saddles | The "wall": clamp a joint stub between saddle and table edge. Re-clamping at D, B, C is the move-the-wall manipulation. |
| Weights: large binder clips + steel washers (or hooked masses) | ~20-100 g | Choose the smallest weight giving δ₁₂₃ ≈ 40-80 mm (see Instructor Notes). |
| mm-grid card or ruler taped vertically at the tip + marker stripe & 3 paper flags on segment 3 | 1 | Stripe + flags make **twist** visible; the grid card is the deflection gauge. |

### Per-team mini-kit (3D-printed, BYU Prototyping Lab)

| Item | Qty | Notes |
|---|---:|---|
| Flexible rods, TPU 95A, 8 mm dia, lengths 60 / 150 / 180 mm | 3 | Print with 8 mm **square** ends (20 mm long). Square sockets are the anti-rotation feature that lets the joints carry torque. |
| Rigid 90° elbows, PLA, with square sockets | 2 | Friction fit over the square rod ends. |
| Snap-on clamshell sleeves, PLA, ID ≈ 8.4 mm | 3 pairs | One pair per rod length; a rubber band or tape wrap closes each clamshell. |
| Desk-edge base block, PLA, with C-clamp tab (or spring clamp) | 1 | Provides clamp stations at D, B, and C: the base block grips any square joint end. |
| Weight (stack of M8 washers on a wire hook, ~20-50 g) + mm-grid card | 1 | Same measurement scheme as the front-of-room unit. |

*CAD/STL files for the mini-kit are a build-it deliverable for the TA/instructor; commit them beside this sheet when printed and validated (see Instructor Notes §11).*

### Handling notes

- Load the foam/TPU gently. These parts are meant to flex far; don't force a print past a visible kink.
- A 5-ft foam Z-bar sweeps a wide arc, so clear its path before re-clamping.

---

## 5 · Procedure

Work as a team of 3-4: one **clamper/configurer**, one **loader**, one **reader**, one **recorder** (rotate roles between configurations).

### 5.0 · Commit your predictions (before touching hardware)

1. Each student writes their predicted dominant segment and percentage shares (from warm-up P-4) in the team's committed data file, **not revised later.**
2. Class vote by show of hands: which segment dominates? Instructor tallies the vote on the board (this is compared against the measurement in the wrap-up).

### 5.1 · Full system, δ₁₂₃ (clamp at wall D)

3. Clamp the base joint stub at station D. Tape the mm-grid card vertically at the tip so the tip end sits in front of the scale.
4. **Zero:** read and record the unloaded tip position (self-weight sag is automatically subtracted this way).
5. Hang the weight at the tip. Read the tip position **at a slow count of five** (foam creeps; everyone reads at the same delay). Record δ₁₂₃ = loaded − unloaded.
6. Remove the weight, let the bar recover ~10 s, and repeat once. Average the two readings.

### 5.2 · Move the wall: δ₁₂ (re-clamp at joint B)

7. Move the clamp to joint B (base segment now upstream of the "wall"; it is out of the problem). Re-zero and repeat steps 4-6 with the **same weight**. Record δ₁₂.

### 5.3 · Move the wall again: δ₁ (re-clamp at joint C)

8. Move the clamp to joint C so only the tip segment is loaded. Re-zero, load, and read. **Expect this to be at or below your resolution**. If you cannot read it, record "< 1 mm." That *is* the data point: your warm-up predicted well under 1 % of δ₁₂₃.

### 5.4 · Sleeve isolation: independent δ₁ᵒ, δ₂ᵒ, δ₃ᵒ (clamp back at D)

9. Re-clamp at the wall D. Splint segments 2 and 3 with their clamshell sleeves (straps snug, seams taped): measure **δ₁ᵒ** (only segment 1 flexible).
10. Swap: sleeves on 1 and 3 → measure **δ₂ᵒ**. Then sleeves on 1 and 2 → measure **δ₃ᵒ**.
11. **Torsion aside (30 s, worth it):** before taping the seam of segment 3's sleeve, grab the tip and twist. The strapped-but-unsealed clamshell is an **open section** and barely resists torsion. Tape the seam closed and twist again. That difference is Shigley §3-12's closed-vs-open thin-walled section lesson, live.
12. Watch the paper flags on segment 3 during any loaded configuration: the flags **rotate** (torsion) while segment 3 itself barely sags. That rotation, times the ℓ₂ lever arm, is the invisible 39 % of δ_tip.

---

## 6 · Data Tables

**Weight used:** W = ________ g &nbsp;&nbsp; **Developed length of bar:** ________ mm

| Config | Clamp at | Sleeves on | Unloaded reading (mm) | Loaded reading (mm) | δ trial 1 (mm) | δ trial 2 (mm) | δ mean (mm) |
|---|---|---|---:|---:|---:|---:|---:|
| δ₁₂₃ | D | none | | | | | |
| δ₁₂ | B | none | | | | | |
| δ₁ | C | none | | | | | |
| δ₁ᵒ | D | 2 + 3 | | | | | |
| δ₂ᵒ | D | 1 + 3 | | | | | |
| δ₃ᵒ | D | 1 + 2 | | | | | |

**Derived quantities:**

| Quantity | From measurement | Predicted (warm-up) |
|---|---:|---:|
| δ₁₂ / δ₁₂₃ (%) | | ≈ 16.8 % |
| δ₁ / δ₁₂₃ (%) | | ≈ 0.7 % |
| Segment-2 share, (δ₁₂ − δ₁)/δ₁₂₃ (%) | | ≈ 16.1 % |
| Segment-2 share, independent: δ₂ᵒ/δ₁₂₃ (%) | | ≈ 16.1 % |
| Additivity check: (δ₁ᵒ + δ₂ᵒ + δ₃ᵒ)/δ₁₂₃ | | ≈ 1.0 |

---

## 7 · Analysis

**A-1 (required reconciliation).** Compare your measured shares against your **committed prediction**: compute the percent error on δ₁₂/δ₁₂₃, and rank the top two causes of discrepancy from this list (or add your own): joint compliance (glue/screw/socket flex), sleeve end-gaps near the elbows, seam leakage in torsion, large-deflection nonlinearity, creep during reading, clamp not fully rigid.

**A-2.** The segment-2 contribution was obtained two independent ways: as a *difference of partial sums* (δ₁₂ − δ₁) and as a *sleeve-isolated single measurement* (δ₂ᵒ). Do they agree within your reading resolution? Which method do you trust more, and why?

**A-3.** Why could you predict the percentage shares without knowing E or G? Write the one-line ratio argument, then state a design situation where the shares would *not* be material-free (hint: the lecture example mixes a rectangular 1.5 × 0.25 in segment with a 0.75-in round one, so I, J, and even the torsion constant *form*, differ segment to segment).

**A-4 (design thinking).** You may stiffen exactly **one** segment (double its I and J) to reduce δ_tip. Which one, and what new δ_tip (as % of the original) do you predict? Show the two-line calculation using the Background table.

**A-5.** Roughly what fraction of δ₃ᵒ is torsion rather than bending? You can't split it with the tip gauge alone. But the paper flags can give you an estimate: describe (don't execute) a measurement that would separate the two terms.

---

## 8 · Deliverables

- **Per team (end of class):** completed data tables + Analysis A-1 through A-4.
- **Per student, individual exit question (last 5 min, closed notes):**
  > *A teammate says: "Segment 1 has to matter most. It's right at the load, and it's the easiest part to wiggle with my fingers." In one or two sentences, explain why hand-wiggling a segment near its own end says nothing about its contribution to tip deflection under the real load.*
  (Target answer: your fingers apply a big moment locally, but the *actual* load produces M₁ = P·x₁ ≤ P·ℓ₁ there. The integrand is weighted by the square of a small moment arm; the base segment's integrand carries (ℓ₁+x₃)² and the full P·ℓ₂ torque.)
- **Per student:** the P-4 prediction, committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your repository before the first reading.

---

## 9 · Wrap-Up / Debrief Prompts (instructor-led, ~5 min)

1. **Pooled reveal:** each team posts its measured δ₁₂/δ₁₂₃ on the board histogram next to the predicted 16.8 % line, and the recorded pre-test class vote is compared with the measured 83 % base-segment share. How many of us blamed the floppy tip segment?
2. Nearly half the deflection is torsion of segments that barely look bent. Where else in this course does "the compliance is all torsion" describe a machine element? (A helical spring is *exactly* this: Shigley derives the spring rate from the same ∫ T²/GJ dx energy term.)
3. What did "moving the wall" correspond to in the math? What would a *dummy load* correspond to physically?
4. The slit sleeve was stiff in bending but floppy in torsion until we taped the seam. Which Shigley section is that, and why do drive shafts have closed sections?
5. Our sum of parts came out within ___ % of the whole. If this had been a welded steel frame instead of foam, would you expect the additivity check to get better or worse, and why?

---

## 10 · Notation note (connecting to the lecture example)

In the lecture/homework version of this problem the same three-segment bar appears with ℓ₁ = 2 in, ℓ₂ = 5 in, ℓ₃ = 6 in, E = 30 Mpsi, G = 11.5 Mpsi, a rectangular 1.5 × 0.25 in cross-section on some segments (torsion via the βbc³ rectangular-section term, β = 0.299 at b/c = 6) and a 0.75-in round section elsewhere. This demo is the *uniform-section, material-free* version of that calculation: same five integrals, same geometry ratios, with the numbers chosen so you can check the structure of the sum by hand before you ever plug in section properties.

---

