# Lab 8 Key: Shaft with Keyway: Kt from FEA vs. Charts (Th Oct 22)

Instructor/TA answer key for `./lab-08-shaft-keyway-kt.md`.
Default model: stepped shaft Ø32 → Ø25 mm, end-milled keyseat 8 × 4 mm with r = 0.5 mm
bottom fillet (r/d = 0.02), T = 60 N·m on the free face, fixed Ø32 face.

**Deliverable:** Lab 8 writeup (written per pair, committed by each partner in their own repository), link submitted on
the Canvas lab writeup submission, due Wed Oct 28, 5:00 pm MT. Canvas: 10 pts +
up to 2.5 extra credit, graded for accuracy against the rubric below (two-stage lab
structure, issue 149; adopted 2026-08-20, remaining labs converted on PR 168).

---

## 1 · Expected results (hand-calc benchmarks)

### Nominal shear stress (P-1)

Gross-section, unnotched Ø25 shaft:

```
τ_nom = 16 T / (π d³) = 16(60 000 N·mm) / (π · 25³ mm³)
      = 960 000 / 49 087 = 19.56 MPa  ≈ 19.6 MPa
```

(Equivalent in SI base units: 960 / (π · 1.5625e-5 m³) = 19.56 MPa.)

### Chart prediction (P-2, P-3)

- Kts (end-milled keyseat, torsion, r/d = 0.02, Shigley Table 7-1) = **3.0**.
- Committed prediction: τ_max,pred = 3.0 × 19.56 = **58.7 MPa ≈ 59 MPa** at the keyseat
  bottom fillet.

### Notch sensitivity → Kf (P-5, Step 8)

For r = 0.5 mm (≈ 0.02 in) and S_ut = 600 MPa (~87 ksi), Shigley Fig. 6-26/6-27 gives
q(shear) ≈ **0.65-0.75** (accept anything students legibly read in that band; q ≈ 0.7 is
the nominal value).

- Kfs,chart = 1 + q(Kts − 1) = 1 + 0.7(3.0 − 1) = **2.4** (band 2.3-2.5).
- Kfs,FEA example: if Kts,FEA = 2.7, Kfs,FEA = 1 + 0.7(1.7) = **2.19**.

  **The A-4 answer, stated precisely.** Kf = 1 + q(Kt − 1) scales only the (Kt − 1)
  part by q < 1, so the *absolute* gap between two Kf values is exactly q times the gap
  between the two Kt values: here 0.7 × 0.3 = 0.21, and 2.40 − 2.19 = 0.21. The
  *relative* gap shrinks too, but by how much depends on which value you divide by, so
  quote the denominator. Against the chart values, (2.7 − 3.0)/3.0 = −10.0% becomes
  (2.19 − 2.40)/2.40 = −8.75%. An earlier version of this key said "compresses a 10%
  disagreement to ~9%" without saying which denominator, which reads like a universal
  rule and is not one.

### A-3 answer: the net-section approximation

The student sheet fixes one convention so the answer is unique, because "the net
section" of a keyed shaft is not a single thing (subtract the keyseat from J, take an
effective diameter, or solve Saint-Venant torsion for the real profile, and you get
three different numbers). The stated approximation is **d_eff = d − t = 25 − 4.0 =
21 mm**, and it is labeled in the sheet as a deliberately simple approximation rather
than the true keyed-section torsion solution.

- τ_nom,net = 16T/(π d_eff³) = 16(60 000)/(π × 21³) = 960 000/29 094 = **33.0 MPa**
- With a converged τ_max of 58.67 MPa: Kts,net = 58.67/33.0 = **1.78**
- Against the chart's 3.0 that is **40.7% low**, and against a gross-section Kts of 3.0
  it is the same 40.7% reduction.

**Grade the sign first.** A smaller section carries a larger nominal stress, so dividing
the same peak by it gives a *smaller* Kts. A student who says a net-section convention
would make their Kts look better has the direction backwards, and that is the error A-3
exists to catch.

### FEA acceptance bands

**The bands are stated in Kts and the stresses are derived from them**, so that the two
cannot drift apart. With τ_nom = 19.56 MPa, τ = Kts × 19.56.

| Quantity | Expected converged value | Accept (no deduction) | Investigate |
|---|---:|---|---|
| Coarse (3 mm global) τ_max | often 30-45 MPa, frequently NOT at the keyseat | any value, location noted | n/a |
| **Kts,FEA = τ_max/τ_nom** (the primary band) | **2.40 to 3.22**, that is 20% below to 7% above the chart's 3.0 | **2.40 to 3.63** with a stated cause | < 2.2 or > 4 |
| Converged τ_max at the keyseat fillet | **47 to 63 MPa** (= 19.56 × 2.40 to 3.22) | **47 to 71 MPa** (= 19.56 × 2.40 to 3.63) | outside band |
| Convergence trend | Kts climbs 15-30% from coarse to converged | **≥ 3 fillet sizes at a constant 1.5 refinement ratio, and the last *two* steps both < 3%** | fewer than 3 rows, or only one step under 3% |

Two things an earlier version of this table got wrong, worth knowing because both make a
TA's arithmetic disagree with the printed band. It described the expected range as
"10-20% of 3.0", which would be 2.4 to 2.7 on the low side or 3.3 to 3.6 on the high
side, while printing 2.4 to 3.2, whose top end is 6.7% *above* 3.0 rather than 10 to 20%
away from it. And the stress band 47-63 MPa corresponds to Kts 2.40-3.22 while the
no-deduction stress top of 71 MPa corresponds to Kts 3.63, neither of which matched the
Kts row. Deriving the stresses from the Kts band, as above, keeps them consistent.

Cross-checks a TA can do at a glance:

- **Shoulder fillet does not govern:** at the Ø25 section, shoulder Kts ≈ 1.3 gives
  τ ≈ 1.3 × 19.6 ≈ 25 MPa, well under the ~59 MPa keyseat peak. If a pair reports the
  peak at the step, they probed the wrong raiser or have a keyseat meshing problem.
- **Ø32 section is quiet:** τ_nom there = 16(60 000)/(π·32³) = 9.3 MPa.
- **von Mises trap number:** a pair that probed von Mises instead of max shear will
  report "Kt ≈ 5.2" (√3 × 3.0). Seeing ≈ 5 tells you which one they did.
- **Unit-slip number:** τ_nom off by 10³ (N·m vs N·mm mix) → 0.0196 or 19 560 MPa on the
  pooled sheet. Instantly visible; use as a live catch.

Peak location (P-4): bottom fillet of the keyseat, near the **semicircular end** region
(where torsional shear flow turns the corner), not mid-length of the straight slot and
not the top edge. Accept "bottom fillet" as correct; the end-region subtlety is a bonus
observation.

Teardown-shaft teams: recompute τ_nom for their d and T on the spot (16T/πd³ takes
30 seconds) and check their chart lookup is at *their* r/d; agreement band widens to
±25% because fillet radius is usually assumed, and that assumption must appear in their
reconciliation.

---

## 2 · Setup gotchas & common student errors

| Symptom the TA sees | Root cause | Fix |
|---|---|---|
| "FEA Kt ≈ 5.2, chart must be wrong" | Probing von Mises in pure torsion (σ_vM = √3τ) | Insert Maximum Shear Stress result; recompute |
| Peak stress at the fixed face or moment face | Singularity/load-application artifact | Probe the keyseat fillet specifically; peaks at BCs are non-physical |
| Kts suspiciously **low** (well under 2.4) with a "net-section" τ_nom | Divided by a nominal computed on the reduced section. A smaller section gives a **larger** τ_nom, so the same peak divided by it yields a **smaller** Kts | Chart convention is gross section 16T/πd³ with d = 25 mm, τ_nom = 19.56 MPa. Note the direction: a net-section nominal cannot produce Kts ≈ 3.5-4, which an earlier version of this row claimed. A pair reporting 3.5-4 has read von Mises (√3 × 3.0 ≈ 5.2 is the full version of that error) or probed a boundary face |
| Kts,FEA ≈ 2.0-2.2 that "converged" | Refinement stopped too early; fillet needs ≥ 3 elements across r = 0.5 mm (element size ≤ ~0.15 mm) | Push to 0.10 mm local sizing; Kt typically climbs 15-30% from coarse |
| τ_nom off by ×10³ | N·m vs N·mm mixed | Redo P-1 with one unit system carried through |
| Coarse-mesh peak not at keyseat at all | Expected, 3 mm global mesh can't see a 0.5 mm fillet | That's the Step-3 teachable moment, not an error |
| Teardown team still in CAD at :20 | Over-scoping geometry edits | Enforce the 10-min cap; run the default model, carry real dims to the writeup hand calc |

Software traps: Moment load must be applied to the *face* (scoped via remote point is
fine); students who apply a force couple at nodes create local artifacts. Sphere-of-
influence radius should cover the whole fillet, not one patch.

---

## 3 · Grading guide (10 pts + 2.5 EC; accuracy, not completion)

Same table as the sheet's instructor notes, which is the authoritative copy:

| Item | Pts | What full marks requires |
|---|---:|---|
| Stage A demo model | 4 | Plain bar returns 50.0 MPa; notched peak read from a scoped result, not the legend; both ratios computed; reconciliation compares the stress factor against the life factor and gets the direction right |
| Stage B: keyseat + reconciliation | 4 | Three fillet sizes at the constant 1.5 ratio with % changes; max-shear result against the gross-section nominal; peak location noted and compared to P-4; A-1 cause defensible; q → Kf step done with both Kfs values |
| Stage B: part 2 | 2 | Comet option: Kt, q, Kf and the applied alternating stress all reported, and the paragraph separates what a static proof test measures from what it does not. Everyday option: r and d measured, right chart and right family curve, q sourced, and the proposed geometry change quantified rather than asserted |
| Extra credit: other part-2 task | +2.5 | Same standard as the chosen task |

Accuracy means the numbers and the reasoning are right, not that %diff is 0.0:
an outlier %diff whose cause is correctly diagnosed earns the stage B points in
full; an unexplained perfect table copied from a neighbor does not. The exit
question gates the submission (incomplete without it) and carries no separate
points.

---

## 4 · Timing plan (50 min)

| Time | Phase | Notes |
|---|---|---|
| −5 min | Stations up, start file open, projector on the empty pooled sheet | TA spot-checks logins |
| 0-12 | **Stage A: paper-clip demo model** | One 2D sketch solved twice; the second solve is an edit-and-re-solve. The plain-bar step is the self-check, so do not let pairs skip it: a plain bar that does not return 50 MPa has a loads or supports error that stage B would inherit |
| 12-14 | Partners state committed τ_max | No committed prediction → the student commits one now, before solving, and the writeup grade notes it |
| 14-20 | Stage B BCs + coarse solve | Circulate: many pairs will find the coarse peak *not* at the fillet, leave it as the teachable moment |
| 20-33 | Fillet refinement, convergence table, Kt extraction | Enforce max-shear (not von Mises) for the Kts comparison. Keep all three ladder runs: the sheet's convergence rule needs two successive changes, and dropping to two runs makes the claim unsupportable |
| 33-39 | Chart reconciliation + q → Kf closing step | This is the L21 tie-in, do not let it get squeezed out |
| 39-43 | Pooled histogram reveal | Narrate the cloud vs. the 3.0 line |
| 43-46 | **Stage B part 2 launch** | Pairs choose the Comet's fatigue half or their own notch and set it up; finishing happens after lab |
| 46-50 | **Individual exit question** | On the Canvas lab writeup submission before leaving; do not skip when running behind |

The sheet's instructor notes carry this same table plus a paragraph on what the
two-stage conversion cost this lab and which block to cut first when a section
runs late. Read that before the first section, not during it.
