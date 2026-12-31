# Lab Sheet: Paper-Clip Fatigue: Cycles to Failure vs. Bend Amplitude

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** PCF-01 &nbsp;|&nbsp; **Version:** 1.0 (2026-07)
**What this lab certifies:** you can compute the stresses in a part and its life under static and fatigue loads.
**Shigley sections:** [§6-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4), p. 298 (fatigue); [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314 and [§6-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4), p. 316 (the rotating-beam test, the S-N diagram and the endurance limit); [§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4), p. 321 (Marin factors, context only)
**Duration:** 50 min long form (this sheet) or 25 min short form (one amplitude only, skip Section 7 A-4/A-5)
**Group size:** 2 students (pairs; every student bends and counts) &nbsp;|&nbsp; **Per-pair materials cost:** ≈ \$0.10 (consumables only)

The step-by-step version of this activity is the [paper clip tutorial](../paper-clip-fatigue/index.html). It runs one amplitude per pair, with the class split between amplitudes; this sheet runs all three amplitudes in each pair, which is the version to use on your own.

---

## 1 · Learning Objectives

By the end of this session you should be able to:

1. Explain why a metal wire that survives one bend can still fail after repeated bends at the same amplitude: the defining feature of **fatigue**.
2. Demonstrate, with your own pooled class data, the inverse relationship between cyclic amplitude and cycles to failure.
3. Describe the **specimen-to-specimen scatter** in fatigue life and explain why fatigue design is inherently statistical.
4. State precisely why this experiment does **not** produce an S-N curve, and what a real rotating-beam test (Shigley [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314) adds: a *known, fully reversed stress amplitude*.

---

## 2 · Background (read **before** class)

Fatigue failure occurs by the initiation and growth of a crack under repeated loading at levels that would not cause failure in a single application. Shigley's [Ch. 6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4) builds the design method on the **S-N curve** ([§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314): the fatigue strength $S_f$, the fully reversed stress amplitude a specimen survives, on the vertical axis, and the life $N$ in cycles on the horizontal, measured with carefully controlled specimens in fully reversed bending.

In this lab you will bend paper clips to failure and pool the class data. One full cycle is defined in the figure below:

![One bend cycle and the pooled class plot](figures/paperclip-fatigue-cycle.svg)

**Why this is not an S-N curve.** When you bend a paper clip through ±90°, you are imposing a *displacement* (a bend angle), not a known stress. The surface strain is roughly $\epsilon \approx r/\rho$ (wire radius over bend radius of curvature). For a wire of radius $r = 0.5$ mm bent around your fingertip ($\rho \approx 5$ mm) that is about **10 % strain**, far beyond yield. This is **low-cycle, strain-controlled fatigue**: the clip yields plastically on every cycle, which is why lives are tens of cycles instead of the 10³ to 10⁸ range on textbook S-N plots. Your pooled plot is therefore honestly titled *"cycles to failure vs. nominal bend amplitude."* The physics it demonstrates, amplitude dependence and statistical scatter, carry over directly to real S-N behavior.

**Prerequisite reading:** Shigley [§6-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4), p. 298, [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314 and [§6-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4), p. 316.

---

## 3 · Warm-up (work these before class; nothing is handed in)

Work these before class, in your notes or in your head. Nothing is handed in and nothing is graded here: they exist so the prediction you commit in class is one you can defend. The item marked **committed** is typed into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the test runs, and never revised afterwards.

**P-1.** In one sentence, define fatigue failure and contrast it with static overload failure.

**P-2.** Sketch the qualitative shape of an S-N curve for steel, labeling the endurance limit. (The S-N diagram in Shigley [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314, is the model.)

**P-3. Individual committed prediction (do not revise later):** How many full ±90° cycles do you predict a jumbo paper clip survives before separating? Write one number and sign it: __________ cycles, __________________ (name).

**P-4.** Predict the *ratio* of median life at ±45° to median life at ±180°. Greater than 1, less than 1, or about 1? Why?

**P-5.** If ten identical clips are bent identically, will they fail at the same cycle count? Give one physical reason for your answer (think: where does the crack start?).

---

## 4 · Materials

### Per-pair kit

| Item | Qty | Notes |
|---|---:|---|
| Jumbo paper clips, uncoated steel wire about 1 mm in diameter, all from one box | 8 | ~\$12 per 1000-count box ([listing](https://www.amazon.com/dp/B074K7NQVQ)), the box the tutorial's parts list names. |
| Bend-angle template: a sheet with 45°, 90° and 180° rays drawn from one point, or a plain protractor | 1 | Tape flat to the desk. The ±180° series needs no template: fold flat each way. |
| Class tally spreadsheet (Section 6), on the projector | 1 | |
| Smooth-jaw pliers (optional) | 1 | For a consistent grip point; fingers are acceptable. |
| Shared: 1-2 calipers per row | n/a | Measure wire diameter once per pair. |

---

## 5 · Procedure

Work as a pair: one **bender** works the specimen against the protractor template, one **counter** counts full cycles aloud and records. **Swap roles after each specimen** so both partners bend and both count.

### Setup (2 min)

1. Straighten the outer leg of each clip so you have a ~40 mm free wire "cantilever" extending from the clip body. Grip the clip body flat on the desk edge (or in pliers) at the template origin.
2. Measure and record the **wire diameter** with the shared calipers (one measurement per pair).

### Test series (15-18 min)

3. **±90° series (3 specimens):** bend the free leg from neutral to the +90° ray, back through neutral to the −90° ray, and back to neutral. That is **1 cycle**. Keep a steady rhythm of roughly 1 cycle per second and the same grip point. Count aloud. Record the cycle count at complete separation for each of 3 specimens.
4. **±45° series (2 specimens):** repeat, bending only to the ±45° rays. These take longer: cap the test at 200 cycles and record "> 200" (a *runout*) if it survives.
5. **±180° series (3 specimens):** repeat, folding fully flat each way. These fail fast.
6. Immediately after each separation, **touch the fracture site** and note the warmth; look at the fracture surface (a magnifier helps): the fatigue region is comparatively smooth; the final tear is ragged. Drop the broken pieces in the cup provided.

### Class data pooling (5 min)

7. Enter your six-to-eight results in the shared class spreadsheet (projected). The instructor will plot **all points live**: cycles to failure (log scale) vs. nominal bend amplitude, plus a histogram of the ±90° lives.
8. **Prediction reveal:** the instructor overlays the class's P-3 predictions on the ±90° histogram. Closest individual prediction wins the (chocolate) prize.

---

## 6 · Data Tables

### Specimen properties (once per pair)

| Quantity | Value | Units |
|---|---:|---|
| Wire diameter d | | mm |
| Approximate bend radius ρ (grip point to bend apex) | | mm |
| Estimated surface strain amplitude ε ≈ (d/2)/ρ | | n/a |

### Cycles to failure

| Amplitude | Spec. 1 | Spec. 2 | Spec. 3 | Median | Max/Min ratio |
|---|---:|---:|---:|---:|---:|
| ±45° (cap at 200 → record "> 200") | | | n/a | | |
| ±90° | | | | | |
| ±180° | | | | | |

---

## 7 · Analysis

**A-1. Reconciliation (required).** Compare your P-3 predicted ±90° life with your own median ±90° measurement. Compute the percent error and give a one-sentence physical explanation of the discrepancy (not "I guessed wrong": identify what you mis-modeled: amplitude sensitivity? scatter? work hardening?).

**A-2.** Using the class-pooled data, does median life increase or decrease with amplitude, and by roughly what factor from ±180° to ±45°? Compare with your P-4 prediction.

**A-3. Scatter.** From the pooled ±90° histogram: what are the shortest and longest lives in the class at the *same nominal amplitude*? If a design assumed the class *average* life, what fraction of the class's clips would have failed "early"? Connect this to why Shigley's fatigue method applies a reliability factor ($k_e$, [§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4), p. 321) and why S-N data are reported statistically.

**A-4.** Your estimated surface strain (Section 6) is far beyond the yield strain of steel (~0.2%). Explain in two sentences why this places the experiment in **low-cycle (strain-controlled) fatigue**, and why cycle counts here are tens rather than the 10⁵ to 10⁸ of the high-cycle regime.

**A-5.** List three variables in this experiment that were **not controlled** but would be controlled in a standard rotating-beam test (Shigley [§6-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4), p. 314). For each, state whether it inflates or contaminates the observed scatter.

---

## 8 · Deliverables

Each **pair** commits one worksheet file, [`scratch/paper-clip-fatigue.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one partner's repository (data tables, analysis A-1 through A-5), before the end of class.

Each **student** individually:

- Your P-3 cycle-count prediction, committed to `scratch/predictions.md` in your repository before the first clip is bent, never revised, only reconciled (A-1).
- **Exit question (last 5 minutes, alone, no discussion; typed under the session's date heading in `scratch/predictions.md` and committed before you leave):** *A vendor datasheet quotes a single number for the "fatigue life" of a bracket. Based on the pooled histogram, write the one question you would ask the vendor, and explain in one sentence why the class plot could not be used as an S-N curve.*

Due: **end of class**.

---

## 9 · Wrap-up / Debrief (instructor-led, last 10 min)

- **Class-pooled reveal:** live log-life vs. amplitude plot plus the ±90° histogram with the P-3 prediction overlay; announce the prediction-tournament winner.
- Why did *identical* clips at *identical* amplitude differ by a factor of 2-5×? (Crack initiation at microscopic defects, grip variation, drawing-die surface condition.)
- Where would these points sit relative to a real steel S-N curve? (Far left, low-cycle regime, strain-controlled.)
- What did the warmth at the fracture site tell you? (Plastic work dissipates as heat: direct evidence you were yielding every cycle.)
- Bridge to design: this is why Shigley never designs from a single fatigue test. The reliability factor $k_e$ and the design factor exist because of the scatter you produced; the other Marin factors correct for surface, size, loading and temperature, not scatter.

---

