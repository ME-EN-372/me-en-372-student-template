# Variation 1: Load magnitude (10 min)

**The question:** if the load doubles, what happens to stress and deflection?
Commit predictions on the worksheet *before* touching the model.

## 1. Predict

Linear elastic theory says σ = *M c* / *I* and δ both scale **linearly**
with *F*. So:

| Load | Predicted peak stress | Predicted tip deflection |
|---|---:|---:|
| 100 lbf (baseline) | your baseline value | your baseline value |
| 200 lbf | ______ (2×?) | ______ (2×?) |
| 50 lbf | ______ (0.5×?) | ______ (0.5×?) |

## 2. Run

1. In the study tree, right-click **External Loads → Force-1 → Edit
   Definition**. Change **100 → 200 lbf**. Green check.
2. **Run** the study; record peak von Mises and max resultant displacement.
3. Repeat for **50 lbf**. Then set the load **back to 100 lbf** (leave the
   model clean for the next variation).

Expected: stress and deflection track the load ratio to ~4 significant
figures: whatever your own baseline was, doubling the load doubles both. If
your baseline peak was ≈ 17.9 ksi and δ ≈ 0.006 in, then 200 lbf gives
≈ 35.8 ksi and ≈ 0.012 in.

## 3. Reconcile: and find the catch

The numbers scaled perfectly. Now answer on the worksheet:

**L-1.** At 200 lbf the finite element analysis (FEA) reports a peak around 36 ksi, but AISI 1020 has
*S*<sub>y</sub> ≈ 51 ksi (check: right-click the part → *Apply/Edit
Material* → Yield strength). At what load does the FEA's *linear* answer
first exceed *S*<sub>y</sub> at the fillet? (≈ 285 lbf, if the model's
stored *S*<sub>y</sub> is 51 ksi. Check the material card rather than
assuming it.) What does the real part do there that this simulation *cannot*
show?

**L-2.** Would the linear scaling still hold if the deflection became large
enough that the geometry visibly changed (say, tip deflection of an inch)?
Name the assumption that breaks (small-displacement / geometric linearity).

> **What this shows:** a linear static study is a **transfer function**: one
> stiffness solve, and every output scales with input forever, without
> complaint. That's why FEA "runs" are cheap, and why the software will
> cheerfully report stresses far beyond yield with no warning. Linearity is
> an *assumption you certified*, not a property of the part. Deciding when
> linear FEA stops describing reality (first yield, buckling, large
> deflection) is the engineer's job, not the solver's.
