# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Table 6-0: Stage A, the paper-clip demo modeled

| Quantity | Hand value (P-6) | finite element analysis (FEA) value | Note |
|---|---:|---:|---|
| Plain bar, σ_x away from the ends (MPa) | 50.0 | | must match, or the model is wrong |
| Net-section nominal at the notched section (MPa) | 66.7 | | arithmetic, not a model output |
| Notched bar, peak σ_x at the notch root (MPa) | | | scoped to the notch arcs |
| Kt,FEA = peak / net-section nominal | chart value from P-6: | | |
| Peak-to-plain ratio = peak / 50.0 MPa | | | this is the number the demo was about |

### Table 6-1: Fillet convergence (default: T = 60 N·m, τ_nom from P-1)

Every τ_max in this table comes from a Maximum Shear Stress result **scoped to the keyseat fillet faces**, with quadratic elements, and a constant refinement ratio of 1.5 between rows.

| Fillet element size (mm) | Elements (total) | τ_max at the keyseat fillet (MPa) | Kts = τ_max/τ_nom | Δ from previous (%) |
|---:|---:|---:|---:|---:|
| 3 (global only) | | | | n/a |
| 0.30 | | | | |
| 0.20 | | | | |
| 0.133 | | | | |

Convergence is declared when the **last two** Δ values are both under ~3% and the peak has not moved.

### Table 6-3: The unscoped maximum (diagnostic, not graded on value)

| Fillet element size (mm) | Global max shear stress anywhere in the model (MPa) | Where it sits |
|---:|---:|---|
| 0.30 | | |
| 0.133 | | |

If the global maximum sits on the fixed face or the loaded face, it is a boundary artifact and it does not converge. That is what the scoping in step 4 is for.

### Table 6-2: Kt and Kf summary

| Quantity | Chart-based | FEA-based | % difference |
|---|---:|---:|---:|
| Kts (torsion, keyseat fillet) | (P-2) | (Step 5) | |
| q (Fig. 6-26/6-27, r = ___ mm, S_ut = ___ MPa) | (P-5) | same | n/a |
| Kfs = 1 + q(Kts − 1) | (P-5) | (Step 8) | |

Committed prediction τ_max,pred (P-3, as committed): __________ &nbsp;&nbsp; Converged τ_max,FEA: __________ &nbsp;&nbsp; % difference: __________

Peak-stress location (predicted vs. found): ______________________________________________

---

## Analysis

_Answer in your writeup._

**A-1.** *(Reconciliation, required.)* Compare your committed P-3 prediction to the converged FEA τ_max: % difference plus a one-paragraph cause, drawing on the Step 7 candidate list and your convergence table.

**A-2.** From Table 6-1: how far off was the coarse-mesh Kts? Write the one-sentence answer you would give a colleague who reports a single-mesh "FEA Kt".

**A-3.** Why is Kts defined on the *gross* section here, and what would using a net-section nominal have done to your Kts?

Work it with the course's stated approximation, because "the net section" of a keyed shaft is not one thing: subtracting the keyseat from J, taking an effective diameter, or solving Saint-Venant torsion for the actual keyed profile all give different answers. **Use the effective diameter $d_{eff} = d - t$**, where t is the keyseat depth from your §3 table, and say in your writeup that this is a deliberately simple approximation and not the true keyed-section torsion solution.

Then: compute $\tau_{nom,net} = 16T/(\pi d_{eff}^3)$, divide your converged τ_max by it, and give both the **sign** and the **magnitude** of the change from your gross-section Kts. Get the sign from the algebra before you compute anything: a smaller section carries a larger nominal stress, and dividing the same peak by a larger number gives a *smaller* Kts. So a net-section convention does not let you beat the chart, it makes your Kts look further below it.

**A-4.** Your Kfs,FEA vs. Kfs,chart (Table 6-2): the q multiplication compressed the disagreement between the two Kt values. Explain why in one or two sentences (hint: Kf = 1 + q(Kt − 1) with q < 1).

**A-5.** *(Teardown teams only; others answer for the default model.)* State the single largest uncertainty in applying today's Kfs to a real fatigue-life prediction for this shaft, and how you would reduce it.

---
