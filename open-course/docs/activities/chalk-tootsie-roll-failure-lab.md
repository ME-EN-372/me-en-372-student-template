# Lab Sheet: Failure-Plane Challenge: Chalk & Tootsie Roll Under Torsion and Bending

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** BDF-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can compute the stresses in a part and its life under static and fatigue loads; and choose a static failure theory and defend the safety factor it gives.
**Shigley sections:** [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4) to [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4) (stress transformation, Mohr's circle, torsion); [§5-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/206[data-uuid-f4a6501ef42a4f0ea5081a5f8d81c9c3]!/4) to [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4) (ductile yield criteria); [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4) to [§5-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/226[data-uuid-69a26e135e2a405ebc278589a2e40d86]!/4/2[data-uuid-d66ca7131eeb45cb883a4fbdb3eb3a83]/8[data-uuid-735b3e816ce54b51840be4fd5cd55f37]/3:106[ail%2Cure]) (brittle failure, Coulomb-Mohr)
**Duration:** 50 min long form (this sheet) or 15 min short demo form (Sections 5.1-5.2 + debrief only)
**Group size:** 3 students &nbsp;|&nbsp; **Per-team materials cost:** ≈ \$1.20 (consumables only)

> *Companion handout to Activities 2.2 and 4.1 in `./hands-on-activities.md`. Runs as a failure-plane challenge: a committed class vote before testing, a measured fracture angle (not just an observation), reconciliation against real-metal fracture specimens or photos, and an individual exit question separating* failure plane *from* yield-criterion prediction*.*

A public web version of this activity lives at <../chalk-tootsie-failure/>.

**The demonstrations on video.** Answer each question before playing its clip.

Chalk is pulled until it breaks, then twisted until it breaks. Which way does
each crack run, compared with the stick's axis?

<details class="demo-video" markdown>
<summary>Play the video: Breaking chalk under tension and torsion (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/6IcgO29wcUk" title="Breaking chalk under tension and torsion" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

[Open it on YouTube](https://youtu.be/6IcgO29wcUk).
</details>

??? note "Answer"
    Pulled, straight across the axis. Twisted, along a 45 degree spiral. Chalk
    is brittle and breaks across the largest tension, which in torsion acts at
    45 degrees to the axis.

A piece of taffy, a ductile candy like the Tootsie Roll in this activity, is
pulled and then twisted. Does the twisted piece break on a spiral like the
chalk, or straight across?

<details class="demo-video" markdown>
<summary>Play the video: A Mamba Taffy breaks flat whether in tension or in torsion (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/JV3UbXFfEoI" title="A Mamba Taffy breaks flat whether in tension or in torsion" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

[Open it on YouTube](https://youtu.be/JV3UbXFfEoI).
</details>

??? note "Answer"
    Straight across, in tension and in torsion alike. A ductile material
    yields and separates on the plane of largest shear, and in torsion that is
    the plane across the axis.

---

## 1 · Learning Objectives

By the end of this session you should be able to:

1. Draw the pure-shear stress element on the surface of a shaft in torsion and locate the principal axes at 45° to the shaft axis (Mohr's circle for pure shear).
2. Predict, then verify by measurement. The fracture-plane orientation of a brittle specimen (chalk) and a ductile surrogate (Tootsie Roll) under torsion and under bending.
3. Explain why brittle materials fail on planes of **maximum normal stress** while ductile materials yield and fail on planes of **maximum shear stress**.
4. State precisely what the observed fracture angle **cannot** tell you: it does not discriminate von Mises from Tresca, which are yield criteria, not fracture-plane criteria.

---

## 2 · Background (read **before** class)

The surface of a circular shaft under pure torsion carries **pure shear**, τ = Tc/J. Mohr's circle for pure shear is centered at the origin: the principal stresses are σ₁ = +τ (tension) and σ₃ = −τ (compression), acting on planes at **45° to the shaft axis**.

![Torsion fracture planes: brittle vs. ductile](figures/torsion-fracture-planes.svg)

- A **brittle** material (chalk, cast iron, a quenched steel) fractures on the plane of maximum normal tensile stress → a **45° helical** fracture surface in torsion. (Classic real-world example: a cast-iron shaft, or a piece of blackboard chalk snapped by twisting.)
- A **ductile** material yields first, sliding on planes of maximum shear stress → in torsion it tears on the **flat transverse plane** (max shear planes in torsion are transverse and longitudinal).
- In **bending**, the maximum stress is a normal stress aligned with the axis at the outer fiber, so a brittle specimen breaks on a **transverse plane**, same material, different load, different fracture plane. The *load state*, not just the material, sets the plane.

**The caution that anchors this lab:** the fracture plane distinguishes *normal-stress-driven* from *shear-driven* failure. It does **not** distinguish von Mises from Tresca. Both are ductile **yield** criteria; under pure torsion they differ only in the predicted yield magnitude (τ_y = 0.577·S_y vs. 0.500·S_y. A 15% difference), and neither prescribes an observable fracture plane. Comparing them requires a *measured yield torque*, not a fracture angle (see the instrumented thin-wall-tube upgrade in Activity 4.1).

**Prerequisite reading:** Shigley [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4) (Mohr's circle), [§5-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/206[data-uuid-f4a6501ef42a4f0ea5081a5f8d81c9c3]!/4) to [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4), [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4).

---

## 3 · Warm-up (work these before class; nothing is handed in)

Work these before class, in your notes or in your head. Nothing is handed in and nothing is graded here: they exist so the prediction you commit in class is one you can defend. The item marked **committed** is typed into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the test runs, and never revised afterwards.

**P-1.** Draw Mohr's circle for pure shear (σ_x = σ_y = 0, τ_xy = τ). Label σ₁, σ₃, and the angle from the x-face to the σ₁ face on the circle and on the physical element.

**P-2. Individual committed prediction (do not revise later):** For each case below, sketch the specimen and draw the fracture plane you predict, with the angle to the specimen axis labeled. Sign it.

| Case | Predicted fracture-plane angle to axis |
|---|---|
| Chalk, torsion | ______° |
| Chalk, bending | ______° |
| Tootsie Roll, torsion | ______° |

**P-3.** For a ductile shaft with S_y = 350 MPa in pure torsion, compute the shear stress at yield predicted by (a) Tresca and (b) von Mises. What is the percent difference?

**P-4.** Give one engineering example each of a torsion failure in a brittle component and a ductile component (Shigley [Ch. 5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/204[data-uuid-7394f3027cab4fec84ec887bfdff6d2e]!/4) case discussions or any real product).

---

## 4 · Materials

### Per-team kit

| Item | Qty | Notes |
|---|---:|---|
| White chalkboard chalk sticks | 3 | Full-length, uncracked; ~\$4 per 12-count box ([listing](https://www.amazon.com/Crayola-BO-QK-162-28-White-Chalk-Count/dp/B002UJRRXW)). |
| Tootsie Roll Midgees (room temperature) | 3 | Unwrap just before testing; ~\$19 per 360-count bag ([listing](https://www.amazon.com/Tootsie-Roll-Midgees-Bag-38-8/dp/B003HF6PUO/)). |
| Fine-tip marker | 1 | Draw stress elements on the specimens before testing. |
| Printed protractor card | 1 | Measure fracture angle against the specimen axis. |
| Laminated Mohr's-circle reference card | 1 | Reusable; returned at end of class. |
| Shared at front: pre-fractured real-metal comparison specimens or high-resolution photos |  | Ductile steel/aluminum and brittle cast-iron torsion failures (see Instructor Notes). |

Twist over the desk so the fragments land on it; sweep them into the cup provided (chalk dust: wipe, don't blow). The marked specimens are not food; fresh Tootsie Rolls are at the door afterward.

---

Tootsie Rolls contain soy and milk; the activity only needs you to handle them, and the ones at the door afterward are fresh.

## 5 · Procedure

Assign roles: **twister** (applies load), **spotter** (calls the fracture and preserves the pieces), **recorder** (measures and logs angles). Rotate roles between tests.

### 5.1 · Class vote (before anyone breaks anything)

1. The instructor projects the three test cases. Each team commits its P-2 predictions by holding up the printed vote card (A: ~45° helix / B: flat transverse / C: longitudinal split). The recorder logs the class vote tally from the screen.

### 5.2 · Torsion tests

2. **Chalk in torsion:** draw a small square stress element mid-length with the marker, with one edge parallel to the axis. Grip both ends and twist **slowly and purely** (no bending. Keep your hands coaxial) until fracture.
3. Fit the two halves back together. With the protractor card, **measure the angle between the fracture surface and the specimen axis** at mid-surface. Record. Note whether the surface is helical and relatively clean.
4. **Tootsie Roll in torsion:** draw the same element; twist steadily. It will neck/tear rather than snap. Measure the angle of the final separation surface to the axis. Record. Note the drawn element's distortion (the square shears into a rhombus. That *is* the pure-shear strain state).

### 5.3 · Bending test

5. **Chalk in bending:** three-point bend between thumbs and forefingers. Measure the fracture-plane angle to the axis. Record. Compare the fracture *location* (near mid-span, at the tension side) with the fracture plane orientation.

### 5.4 · Real-material reconciliation

6. Examine the pre-fractured **real-metal** torsion specimens (or photo cards) at the front: ductile steel/aluminum vs. brittle cast iron. Record each one's fracture-plane character in the data table. Does the candy-and-chalk pattern hold for engineering metals?

### 5.5 · Document-camera reveal

7. One volunteer team repeats the chalk torsion test under the document camera, **after** the class vote tally is displayed. The room watches the 45° helix appear (or not) on screen.

---

## 6 · Data Tables

| Case | Predicted angle (P-2) | Measured angle to axis | Fracture character (helical / flat / tear) |
|---|---:|---:|---|
| Chalk, torsion | | | |
| Chalk, bending | | | |
| Tootsie Roll, torsion | | | |
| Real cast iron, torsion (front of room) | n/a | | |
| Real steel/Al, torsion (front of room) | n/a | | |

Class vote tally (from screen): A: ______ B: ______ C: ______

---

## 7 · Analysis

**A-1. Reconciliation (required).** For each of your three tests, compute the difference between predicted (P-2) and measured angle. Where you missed, identify *which stress-transformation step* your prediction skipped (e.g., "I put σ₁ on the transverse plane instead of at 45°").

**A-2.** Using your Mohr's circle from P-1, show that the chalk torsion fracture angle you measured is consistent with fracture on the plane of maximum **normal** stress. What plane would maximum-shear fracture have produced instead?

**A-3.** Why did the *same material* (chalk) fracture at ~45° in torsion but transversely in bending? Answer with the stress state at the failure-critical point in each case, not with material properties.

**A-4.** The Tootsie Roll is a temperature- and rate-sensitive viscoelastic food. List two ways its behavior today differed from a ductile metal, and one observation that nonetheless transfers (hint: the real steel specimen at the front).

**A-5.** A classmate says: "The chalk broke at 45°, which proves von Mises is the right theory." Correct this statement in ≤ 3 sentences, distinguishing what the fracture plane shows from what a yield criterion predicts, and name the measurement that *would* discriminate Tresca from von Mises (see Activity 4.1's instrumented thin-wall tube upgrade).

---

## 8 · Deliverables

Each **team** commits one worksheet file, [`scratch/chalk-tootsie-roll.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository (vote record, data table, analysis A-1 through A-5), before the end of class.

Each **student** individually:

- Your P-2 fracture-plane sketches, photographed and committed to `scratch/predictions.md` in your repository before the vote, never revised, only reconciled (A-1).
- **Exit question (last 5 minutes, alone, no discussion; typed under today's heading in `scratch/predictions.md` and committed before you leave):** *In one sentence each: (a) what does the 45° chalk fracture tell you? (b) What does it NOT tell you about von Mises vs. Tresca?*

Due: **end of class**.

---

## 9 · Wrap-up / Debrief (instructor-led, last 10 min)

- **Class-pooled reveal:** histogram of measured chalk-torsion fracture angles across all ~30 teams next to the theoretical 45°; display the pre-test vote tally beside it. How many teams predicted correctly *before* seeing it?
- Fracture plane vs. failure criterion: rehearse the A-5 correction as a class. This is the misconception this lab exists to kill.
- Real materials: the cast-iron and steel specimens show the same dichotomy as chalk and candy, and for the same reason.
- Where the quantitative version lives: an instrumented thin-wall-tube torsion test (Activity 4.1 upgrade, ~\$120, \$350) turns "which yield criterion?" into a measured comparison.
- Design connection: shaft design (Shigley [Ch. 7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4)) applies exactly this reasoning when choosing DE vs. MSS for the combined bending-torsion safety factor.

---

