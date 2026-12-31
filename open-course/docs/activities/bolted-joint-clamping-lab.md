# Lab Sheet: Bolted-Joint Prediction Challenge: Torque, Preload, and the Nut Factor

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** BJT-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can analyze pressure vessels, press fits, and bolted joints.
**Shigley sections:** [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4), p. 434 to [§8-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/304[data-uuid-fceb5f06e1a04d079af2188b30562545]!/4), p. 446 (thread standards); [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4), p. 455 (bolt strength); [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4), p. 461 (torque-tension relation); [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4), p. 464 (recommended preload)
**Duration:** 50 min &nbsp;|&nbsp; **Group size:** teams of 3-4 for predictions/analysis; instrumented testing is a single **projected** front-of-room station
**Materials cost:** per-team bolt kit ≈ \$4 (reusable); instrumented station \$300 to \$500

This session teaches torque to preload and friction sensitivity; joint separation is not tested. The step-by-step version of this activity is the [bolted joint tutorial](../bolted-joint-clamping/index.html), in which each team torques 1/4-20 bolts itself on an instrumented bushing, at lower torques than the ones here. Measuring preload takes a load cell or a load-indicating washer. Without one, as when working alone, use the tutorial's simplified variant: predict each force instead of measuring it, and compare how much further the nut turns at the same torque once the threads are lubricated.

---

## 1 · Learning Objectives

By the end of this session you should be able to:

1. Use the torque-tension relation $T = KF_id$ to predict bolt preload from wrench torque, and explain why the torque coefficient $K$ (often called the nut factor) is dominated by friction.
2. Predict, then verify from the projected live measurement, how **lubrication changes preload at identical torque**.
3. Quantify the **scatter** in torque-controlled preload from repeated tightenings, and explain why critical joints use angle control, load-indicating washers, or direct measurement instead of torque alone.
4. From physical bolt measurements (grade markings, thread pitch), compute proof load and the recommended preload $F_i = 0.75F_p$ (reused connections) per Shigley [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4), p. 464.

---

## 2 · Background (read **before** class)

Tightening a bolt stretches it. That stretch, the **preload** $F_i$, clamps the members together and is the single most important number in joint design: it sets the factors of safety against separation, slip, and bolt fatigue (Shigley [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4), p. 464 to [§8-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4), p. 468).

But preload is almost never measured in the field; **torque** is used as a proxy:

$$T = KF_id \qquad \text{(bolt torque)}$$

where $T$ is the wrench torque, $K$ the torque coefficient, $F_i$ the preload and $d$ the bolt's nominal diameter (Shigley [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4), p. 461).

![Bolted joint torque-tension relation](figures/bolted-joint-torque-tension.svg)

The torque coefficient $K$ bundles thread friction, bearing-face friction, and thread geometry. Roughly 90 % of your wrench torque is spent overcoming friction; only about 10 % becomes bolt stretch. That is why $K$ swings from ≈ 0.30 (plain, dry) to ≈ 0.18 (lubricated), and why the *same* torque can produce preloads differing by 50 % or more depending on surface condition, and by ±20 to 30 % even in nominally identical repeats.

**Prerequisite reading:** Shigley [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4), p. 434 to [§8-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/304[data-uuid-fceb5f06e1a04d079af2188b30562545]!/4), p. 446, and [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4), p. 455 to [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4), p. 464 (Table 8-15, in §8-8, lists $K$).

---

## 3 · Warm-up (work these before class; nothing is handed in)

Work these before class, in your notes or in your head. Nothing is handed in and nothing is graded here: they exist so the prediction you commit in class is one you can defend. The item marked **committed** is typed into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the test runs, and never revised afterwards.

**P-1.** Write the torque-tension relation and define every symbol with units.

**P-2.** A 3/8"-16 UNC Grade 5 bolt (proof strength $S_p = 85$ kpsi, tensile-stress area $A_t = 0.0775$ in²) is torqued to 30 lbf·ft, dry ($K = 0.30$). Compute the predicted preload $F_i$.

**P-3. Individual committed prediction (do not revise later):** The same bolt is now torqued to the same 30 lbf·ft **with anti-seize lubricant**. Predict the preload and the percent change vs. P-2. Sign it: F_i,lubed ≈ __________ lbf ( ______ % change), __________________ (name).

**P-4.** Compute the proof load $F_p = A_tS_p$ for the bolt in P-2, and the recommended preload for a reused connection, $F_i = 0.75F_p$. Compare with your P-2 answer: is 30 lbf·ft dry too little, about right, or too much for this bolt?

**P-5.** Repeated tightenings of an identical joint at identical torque scatter by roughly ±25% in preload. Name two physical sources of this scatter.

---

## 4 · Materials & Safety

### Per-team bolt kit (passed around; reusable)

| Item | Qty | Notes |
|---|---:|---|
| Bolts: Grade 2, Grade 5, Grade 8 (3/8"-16, 2" long) with nuts | 3 | Head markings: none / 3 radial lines / 6 radial lines. |
| Thread pitch gauge (or steel rule) | 1 | Verify 16 threads per inch (TPI). |
| Bolt grade identification chart (printed) | 1 | SAE J429 marking table. |
| Calipers (shared, 1 per 2 teams) | n/a | Measure nominal d. |

### Front-of-room instrumented station (instructor-operated, projected)

| Item | Notes |
|---|---|
| Bolt-force load cell / instrumented washer (or Skidmore-Wilhelm) | Live force readout projected via document camera or DAQ plot. |
| Click-type torque wrench, 10-80 lbf·ft | Calibrated; the class watches the setting. |
| Test fixture (steel plates, through-hole) | Clamped to the demo bench. |
| Anti-seize or moly lubricant, rags | For the lubricated series. |
| Sacrificial brass or Grade-2 bolt(s) | For the over-torque failure finale. |
| Polycarbonate guard | Between the over-torque test and the front row. |

### Safety

- The over-torque failure demo is instructor-only, run behind the polycarbonate guard; a snapping bolt launches fragments.
- Anti-seize is messy and stains; keep it off the torque wrench grip.
- Team kits are hand-tightened only; no wrenches at the desks.

---

## 5 · Procedure

### 5.1 · Bolt forensics at your desk (10 min)

1. For each bolt in your kit, record: head marking → grade; measured nominal diameter d; thread pitch. Look up S_p (Shigley Table 8-9) and A_t (Table 8-2); compute proof load F_p and recommended reused-connection preload 0.75·F_p. Fill in Data Table 1.
2. Rank your three bolts by allowable preload. Note: grade changes *how much preload the bolt can hold*, not the torque-preload conversion, which is $K$'s job.

### 5.2 · Committed team prediction (5 min)

3. The instructor announces the test bolt (grade, d) and the torque setting T. As a team, predict the measured preload for (a) dry and (b) lubricated tightening, using your chosen K values. Write both numbers on the team prediction card and hold it up; the instructor logs the class range on the board. **Cards are not revised after testing.**

### 5.3 · Projected live testing (instructor-operated, 15 min)

4. **Dry series:** the instructor torques the instrumented bolt to T, reads F_i on the projected display, then fully loosens and repeats, **3 tightenings total**. The recorder in each team logs all three values.
5. **Lubricated series:** anti-seize is applied to threads and nut face; same torque T, **3 tightenings**. Log all three.
6. **Failure finale:** behind the guard, the instructor over-torques the sacrificial brass/Grade-2 bolt until it yields and snaps, narrating the wrench feel ("torque keeps climbing, then goes soft"). Note the approximate failure torque.

### 5.4 · Class-pooled reveal (5 min)

7. The instructor plots all six measurements over the class's prediction range: dry cluster, lubricated cluster, the ±scatter bars, and the winning team card. Compute the class-consensus observed K for each condition on the board.

---

## 6 · Data Tables

### Table 1: Bolt forensics (per team)

| Bolt | Head marking | Grade | d (in) | Pitch (TPI) | S_p (kpsi) | A_t (in²) | F_p = A_t·S_p (lbf) | 0.75·F_p (lbf) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| A | | | | | | | | |
| B | | | | | | | | |
| C | | | | | | | | |

### Table 2: Instrumented station results (whole class)

Torque setting T = ________ lbf·ft &nbsp;|&nbsp; Test bolt: grade ______, d = ______ in

| Condition | Tightening 1 (lbf) | Tightening 2 (lbf) | Tightening 3 (lbf) | Mean F_i | Max−Min spread | Observed K = T/(F_i,mean·d) |
|---|---:|---:|---:|---:|---:|---:|
| Dry | | | | | | |
| Lubricated | | | | | | |

Team prediction (from 5.2): dry ________ lbf, lubricated ________ lbf.

---

## 7 · Analysis

**A-1. Reconciliation (required).** Compute the percent error between your team's dry and lubricated predictions and the measured means. Which K value did the joint actually exhibit, and how far was your assumed K from it?

**A-2.** By what percent did lubrication increase preload at identical torque? Compare with your individual P-3 prediction (percent error + one-sentence cause of the discrepancy).

**A-3. Scatter.** Express the dry-series spread as a percentage of its mean. If a critical joint *must* achieve at least 0.75·F_p, what torque margin (or what alternative tightening method: angle control, a load-indicating washer, direct measurement) does the measured scatter justify? Cite Shigley [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4), p. 461, on the scatter of preload at a given torque.

**A-4.** Was the measured mean preload above or below 0.75·F_p for this bolt (Table 1)? What torque *should* have been specified to hit 0.75·F_p at the observed K?

**A-5. Scope check.** These data say nothing about **joint stiffness or separation**. That requires an external separating load and contrasting member stacks (the joint constant $C = k_b/(k_b + k_m)$ of [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4), p. 459). In two sentences, describe the experiment you would add to measure $C$ directly.

---

## 8 · Deliverables

Each **team** commits one worksheet file, [`scratch/bolted-joint-clamping.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one member's repository (Tables 1-2, the committed predictions quoted, analysis A-1 through A-5), before the end of class.

Each **student** individually:

- Your P-3 clamping-force prediction, committed to `scratch/predictions.md` in your repository before the first test, never revised, only reconciled (A-2).
- **Exit question (last 5 minutes, alone, no discussion; typed under the session's date heading in `scratch/predictions.md` and committed before you leave):** *Two identical wheel studs are torqued to spec: one dry out of the box, one after the mechanic wiped the threads with oily fingers. Which one carries more preload, roughly by how much, and why does the torque wrench not know the difference?*

Due: **end of class**.

---

## 9 · Wrap-up / Debrief (instructor-led, last 10 min)

- **Class-pooled reveal recap:** prediction range vs. the six measured points; announce the closest team.
- Why torque is a *proxy*: ~90% friction, ~10% stretch. A wrench measures the proxy, the joint cares about the stretch.
- The scatter story: three "identical" dry tightenings did not repeat. This is why aerospace and structural practice uses turn-of-nut tightening, direct-tension-indicating washers, or bolt-stretch measurement for critical joints.
- Grade vs. K: bolt grade sets *capacity* (proof load); K sets the *conversion*. Students conflate these constantly.
- Real failures: Hyatt Regency walkway (connection design) and wheel-separation incidents (preload loss) as motivation for Ch. 8's safety factors.

---

