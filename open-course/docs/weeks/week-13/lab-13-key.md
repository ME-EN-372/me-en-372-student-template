# Lab 13 Key: Buckling FEA: Eigenvalue and Nonlinear (Th Dec 3)

Instructor/TA answer key for `./lab-13-buckling-fea.md`.
Column (from Dec 3, 2026, issue 513): steel wide-flange I-beam, 20 mm deep and 20 mm
wide, 2 mm flanges and web, L = 1.0 m, AISI 1018 CD, E = 200 GPa, S_y = 370 MPa; web in
the YZ plane, so the weak axis is Y and mode 1 moves in X. Reference load 1 000 N; the
bowed file has a 2 mm midspan bow in X (≈ L/500), Large Deflection ON, ramp to 5 000 N
in 20 substeps. Start files `labs/geometry/lab13-ibeam-straight.step` and
`lab13-ibeam-bowed.step`. Until Dec 2 the column was a 12 mm round rod; its numbers are
at the end of section 1.

**Deliverable:** Lab 13 writeup (written per pair, committed by each partner in their own repository), link submitted on
the Canvas lab writeup submission, due Tue Dec 8, 5:00 pm MT (pulled forward one day: Wed Dec 9 already carries HW 13 and P4a). Canvas: 10 pts +
up to 2.5 extra credit, graded for accuracy against the rubric below (two-stage lab
structure, issue 149; adopted 2026-08-20, remaining labs converted on PR 168).

---

## 1 · Expected results (hand-calc benchmarks)

### Section 4 items P-1-P-5 (worked)

**Section properties** (flanges 20 × 2 mm at y = ±9 mm, web 2 × 16 mm):

- A = 2(20)(2) + (16)(2) = **112 mm²** (a 12 mm rod is 113.1 mm²: the same steel)
- Weak axis (Y): I_y = 2(2)(20)³/12 + (16)(2)³/12 = 2 666.7 + 10.7 = **2 677 mm⁴**
- Strong axis (X): I_x = 2[(20)(2)³/12 + (40)(9)²] + (2)(16)³/12 = 6 506.7 + 682.7 = **7 189 mm⁴**
- I_x/I_y = **2.685**; r_y = √(2 677/112) = **4.89 mm**; L/r_y = **204**

**P-1, pinned-pinned Euler, weak axis:**

```
P_cr,pp = π² E I_y / L² = π² × 200 000 × 2677.3 / (1000)²  =  5 285 N  ≈  5.3 kN
strong axis, for mode 2:  π² × 200 000 × 7189.3 / (1000)²  = 14 191 N
```

The weak axis governs because the column buckles at the smallest load any shape gives,
and the smallest I gives the smallest load (Shigley uses the least radius of gyration in
the slenderness ratio for the same reason).

**P-2, fixed-free (K = 2):** P_cr,ff = π²EI_y/(2L)² = 5 285/4 = **1 321 N**.
Exact ratio P_cr,ff/P_cr,pp = **1/4**.

**P-3, validity gate:** (L/r)₁ = √(2π²E/S_y) = √(2 × 9.8696 × 200 000/370) =
√10 670 ≈ **103**. L/r_y = 204 > 103 → Euler governs, Johnson not needed; Euler critical
stress P_cr/A = 5 285/112 ≈ 47 MPa ≪ S_y = 370 MPa confirms elastic buckling.

**P-4:** pinned-pinned mode 1 = half-sine, max lateral at midspan; fixed-free =
quarter-sine, max lateral at the free end. Both move in **X** (bending about the weak
axis, Y).

**P-5:** any committed estimate with a rationale is acceptable (the linearized theory
below says 5/6, about 83 percent). Grade the commitment, not the accuracy.

### Eigenvalue FEA benchmarks

The FEA values here are from CalculiX, not Ansys: 20-node bricks (the twin of Ansys's
SOLID186) on a 4 mm mesh with one element through each 2 mm wall, converged to five
figures against a 16 000-element mesh. The script and inputs are in
`docs/fea/buckling-lab/lab-13-walkthrough/ibeam-check/`.
Replace them with the Ansys numbers once the walkthrough is recorded.

| Case | λ₁ (ref. 1 000 N) | P_cr,FEA | Accept vs. Euler |
|---|---:|---:|---|
| Pinned-pinned, mode 1 (weak axis, X) | ≈ 5.28 | ≈ 5 279 N | within **~1%**; ≤ 2% fine |
| Pinned-pinned, mode 2 (strong axis, Y) | ≈ 14.10 | ≈ 14 100 N | within ~1% of 14 191 N |
| Fixed-free | ≈ 1.321 | ≈ 1 321 N | within ~1-2%, and **ratio ≈ 0.250** |

- Pinned-pinned, all six (CalculiX): 5.279 (weak, one half-wave), **14.10 (strong, one
  half-wave, in Y)**, 21.04 (weak, two half-waves), 47.06 (weak, three), 55.32 (strong,
  two), 82.98 (weak, four). So λ₂/λ₁ = 2.67 against I_x/I_y = 2.69, and λ₃/λ₁ = 3.99
  against 4. On the old rod, λ₂ equalled λ₁; on the I-beam it is the other plane at the
  load the strong axis sets, and that difference is the point of the change.
- Fixed-free, all six: 1.3213 (weak), 3.544 (strong), 11.86 (weak, 9/4 of P_cr,pp),
  31.50 (strong), 32.79 (weak), 63.81 (weak). Pinned over fixed-free: 5.279/1.3213 =
  **3.995**. If λ₂/λ₁ ≈ 2.7 and λ₃/λ₁ ≈ 4 show up in the "fixed-free" run, the BCs are
  still pinned-pinned; the ratio checks both ways.
- A pair whose end-condition ratio is far from 0.25 (e.g., ≈ 0.5-0.7 or ≈ 1) has a BC
  realization error (rotations still fixed → drifting toward fixed-fixed, ratio
  P_ff/P_pp too big; or lateral restraint left on the free end). The ratio check is the
  designed catch, insist they compute it.

### Nonlinear run benchmarks (2 mm bow, pinned: pinned)

Linearized imperfection amplification (TA reference, additional midspan lateral
deflection from the bowed shape, a₀ = 2 mm):
δ ≈ a₀ [ (P/P_cr) / (1 − P/P_cr) ], with P_cr = 5 279 N, the eigenvalue load.

| P (N) | P/P_cr | Expected δ (mm) | CalculiX, 20 substeps (mm) | Largest equivalent stress at mid-length (MPa) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.189 | 0.47 | 0.467 | 18 |
| 2 000 | 0.379 | 1.22 | 1.219 | 40 |
| 3 000 | 0.568 | 2.63 | 2.631 | 75 |
| 4 000 | 0.758 | 6.26 | 6.251 | 151 |
| 4 250 | 0.805 | 8.26 | 8.254 | 190 |
| 4 500 | 0.852 | 11.56 | 11.528 | 253 |
| 4 750 | 0.900 | 17.97 | 17.813 | 371 |
| 5 000 | 0.947 | 35.9 | 34.78 | 684 (not physical: the material is linear-elastic) |

Accept FEA values within a few percent of this table up to 4 500 N; the *shape*,
hyperbolic growth as P → P_cr, is the graded content.

- **P_NL (load at 10 mm of added lateral deflection):** linear theory predicts
  δ = 10 mm at P/P_cr = 10/12 → P ≈ **4 400 N**, knockdown ≈ **83%**. Interpolating
  between the 4 250 and 4 500 N substeps gives **about 4 380 N, 0.83 P_cr**; accept
  about 4 300 to 4 450 N. The knockdown is the same as the old rod's because the formula
  holds no section property: what the I-beam changes is P_cr. Grade P_NL from the curve,
  never from a solver-failure load.
- **Yield:** the largest equivalent stress at mid-length reaches 370 MPa at about
  4 750 N (0.90 P_cr; 4 730 N on a finer mesh, so accept anything from 4 600 N to the
  4 750 N substep). The Equivalent Stress result opens at the last time point,
  5 000 N, where it reads about 680 MPa; that is a linear-elastic number past yield,
  not a real stress.
- **A-3:** the curve approaches P_cr asymptotically but cannot cross it, the
  eigenvalue is the load at which lateral stiffness vanishes; a 6 mm bow triples every
  deflection in the table (amplification is linear in a₀) so the curve peels off
  earlier and P_NL at the 10 mm criterion drops substantially, but the asymptote stays
  at P_cr.
- **Exit-question key:** eigenvalue is an upper bound because it assumes a perfectly
  straight, perfectly centered elastic column; the feature it fundamentally ignores is
  **imperfection** (initial crookedness/eccentricity, which every real column has).

Pooled-plot expectation: eigenvalue-error panel tight (< ~2%, everyone solved the same
math, verification); knockdown panel spread a few percent around 83% (substeps and
interpolation).

**The rod this lab used until Dec 2, for reference:** d = 12 mm, I = 1 017.9 mm⁴,
A = 113.1 mm², L/r = 333; P_cr,pp = 2 009 N, P_cr,ff = 502 N; Ansys gave λ₁ = 2.0076 and
0.50224, modes in identical pairs, and P_NL = 1 666 N (0.83 P_cr) on a ramp to 2 200 N.
The prep notes in
`docs/fea/buckling-lab/lab-13-walkthrough/README.md`
section 6 hold the full set.

---

## 2 · Setup gotchas & common student errors

| Symptom | Cause | Fix |
|---|---|---|
| P_cr off by an odd factor with a clean λ | λ multiplied against an edited load, or reported λ as the load | P_cr = λ × the *applied* reference load (1 000 N in the archive) |
| End-condition ratio ≈ 0.5-1 instead of 0.25 | "Pinned" realized with fixed supports / remote displacement rotations left Fixed | Free the end rotations; re-check ratio |
| Fixed-free case buckles at ~10.8 kN (λ ≈ 10.8, fixed-pinned) | Top lateral restraint not deleted when converting | Delete the lateral restraint; leave only the axial load |
| P-1 or "P_cr" ≈ 14.2 kN | Strong-axis I used, or mode 2 read as the answer | The column buckles about the weak axis: I_y, and mode 1, which moves in X |
| Knockdown ratio > 100% or noisy | Probed Total Deformation (includes axial shortening) | Midspan **lateral Directional Deformation** probe |
| "Buckling load = 5 000 N because the run ended there" | The end of the ramp read as physics | The metric is the load at 10 mm lateral, interpolated from the curve, robust to substep settings |
| Nonlinear curve is a straight line | Large Deflection OFF | Analysis Settings → Large Deflection ON (preset in the archive; rebuilt models lose it) |
| Only 2-3 points on the load-deflection curve | Too few substeps | ≥ 20 substeps (preset); or chart the probe vs. time |
| Student applies Johnson "to be safe" | Formula shopping | P-3 gate: L/r = 204 > 103, Euler territory; Johnson is for intermediate columns |
| Units: P_cr in MN or mN | E in Pa with mm, or m⁴/mm⁴ slip in I | mm-MPa-N: E = 200 000 MPa, I_y = 2 677 mm⁴ → N directly |

License note: eigenvalue + nonlinear systems both draw Mechanical licenses, verify
count before the 2:00 section; the nonlinear solve (about 5 min, to be timed on a lab PC) is the session's only
long pole, so have pairs enter eigenvalue results in the class sheet while it runs.

---

## 3 · Grading guide (10 pts + 2.5 EC; accuracy, not completion)

Same table as the sheet's instructor notes, which is the authoritative copy:

| Item | Pts | What full marks requires |
|---|---:|---|
| Stage A demo model | 4 | Both end conditions solved on the weak axis; ratio recovers 4 to within a percent or two; reconciliation commits to whether a factor of 4 matches what the two ruler tests looked like, and answers the "what would make it carry a kilonewton" question with a dimension rather than a slogan |
| Stage B: verification + knockdown | 4 | Tables 6-1 and 6-2 complete; end-condition ratio checked against the exact fraction; P_NL extracted by interpolation and reconciled against the committed P-5 with a real explanation of the gap |
| Stage B: part 2 | 2 | Hartford option: I, r, KL/r and Euler load computed for all three equal-area sections with the source of the section properties stated, and the paragraph draws the right conclusion about area versus distribution. Everyday option: length and section measured, E sourced, end condition argued rather than assumed, and the safety factor compared against a real service load |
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
| −5 min | Stations booted, both archive links projected | Verify license count before the 2:00 section; eigenvalue + nonlinear both draw Mechanical licenses. |
| 0-12 min | **Stage A: ruler-column demo model** | Two fast eigenvalue solves on one line body. The failure to watch for is the section orientation: a ruler that buckles the wide way returns a number 434 times too big and looks perfectly reasonable on screen |
| 12-14 min | Committed predictions logged | |
| 14-22 min | Stage B pinned-pinned eigenvalue solve + mode animation | Fast solve; use spare minutes to inspect modes 2-3. |
| 22-28 min | Fixed-free swap and re-solve | The exact 1/4 ratio is the checkpoint; pairs off by ≫1 % have a BC error. |
| 28-41 min | Nonlinear bowed run + load-deflection chart | Longest solve (about 5 min); have pairs log eigenvalue results to the spreadsheet while it runs. |
| 41-43 min | Pooled reveal (two panels: λ error, knockdown) | Ask the class to predict which panel is tighter *before* showing it. |
| 43-46 min | **Stage B part 2 launch** | Pairs choose the Hartford section comparison or their own slender member and set it up; finishing happens after lab |
| 46-50 min | **Individual exit question** | On the Canvas lab writeup submission before leaving; do not skip when running behind. |

The sheet's instructor notes carry this same table plus a paragraph on what the
two-stage conversion cost this lab and which block to cut first when a section
runs late. Read that before the first section, not during it.
