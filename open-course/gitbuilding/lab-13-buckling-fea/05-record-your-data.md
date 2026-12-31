# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Table 6-0: Stage A, the ruler-column demo modeled

| Quantity | Hand value (P-6) | finite element analysis (FEA) value | % difference |
|---|---:|---:|---:|
| Weak-axis I (mm⁴) | | n/a | arithmetic, not a model output |
| P_cr, pinned-pinned (N) | | | |
| P_cr, fixed-fixed (N) | | | |
| Ratio P_cr,ff-ff / P_cr,pp | | | should be 4 |

### Committed predictions (from the file you committed before solving: copy, do not revise)

| Quantity | Value | Units |
|---|---:|---|
| P_cr,pp Euler (P-1) | | N |
| P_cr,ff Euler (P-2) | | N |
| Exact ratio P_cr,ff/P_cr,pp (P-2) | | n/a |
| Predicted knockdown P_NL/P_cr (P-5, as committed) | | % |

### Table 6-1: Eigenvalue results

| Case | λ₁ | P_cr,FEA (N) | % diff vs. Euler hand calc |
|---|---:|---:|---:|
| Pinned-pinned | | | |
| Fixed-free | | | |

FEA end-condition ratio P_cr,ff/P_cr,pp = ________ (exact fraction expected: ________)

### Table 6-2: Nonlinear run (2 mm bow, pinned-pinned)

| Applied load (N) | Midspan lateral deflection (mm) |
|---:|---:|
| 500 | |
| 1 000 | |
| 1 500 | |
| 1 800 | |
| 2 000 | |
| Last converged load: ________ N | |

**P_NL** (load at 10 mm lateral) = ________ N &nbsp;&nbsp; **Knockdown P_NL/P_cr,FEA,pp** = ________ %

---

## Analysis

_Feeds the writeup: answer all four._

**A-1.** *(Reconciliation.)* Report both eigenvalue percent differences vs. Euler and the knockdown ratio vs. your committed P-5 prediction. For the larger of the two eigenvalue errors, name the cause (mesh density, BC realization via remote points, shear deformation, pick one with a reason).

**A-2.** Verification vs. validation: the eigenvalue-vs-Euler check and the nonlinear-vs-eigenvalue comparison play different roles. Classify each and justify in one sentence apiece. (Hint: Euler *is* the same idealized math; the bowed column is a step toward the real world.)

**A-3.** Sketch (or export) the load-deflection curve from Table 6-2 and mark P_cr,FEA on the load axis. Why can the nonlinear curve approach but never cross that line, and what would change if the bow were 6 mm instead of 2 mm?

**A-4.** One-line model-validity callback: the Quebec Bridge chords were latticed built-up members and the Hartford roof was a space truss with unbraced-length surprises. In two sentences, explain why an eigenvalue analysis of an *idealized* member geometry could have looked reassuring for either structure while the real member was much weaker.

---
