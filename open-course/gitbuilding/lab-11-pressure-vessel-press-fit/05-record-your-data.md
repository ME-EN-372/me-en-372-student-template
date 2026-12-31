# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Table 6-0: Stage A, the arbor-press demo modeled

| Quantity | Hand value (P-6) | finite element analysis (FEA) value | % difference |
|---|---:|---:|---:|
| Interface pressure at mid-length (MPa), graded | | | |
| Total normal contact force on the interface (N), reported | | | |
| Press-in force F = μ × normal force (N), reported | | | |

The pressure row is graded against eq. 3-61. The two force rows are reported: the hand column holds the uniform-pressure estimate, and the model's value sits well above it because the pressure peaks at both ends of a short hub (Shigley §3-16, p. 145).

### Table 6-1: Model A: thick-walled cylinder

| Quantity | Hand calc (committed) | FEA (1 mm) | FEA (0.5 mm) | % diff (FEA vs. hand) |
|---|---:|---:|---:|---:|
| σ_t at bore (MPa) | (P-1) | | | |
| σ_t at OD (MPa) | (P-1) | | | |
| σ_r at bore (MPa) | (P-1) | | | |
| Thin-wall σ_t = p·r_m/t (MPa) | (P-2) | n/a | n/a | (vs. Lamé bore) |

### Table 6-2: Model B: press fit (**the graded table**)

Every row here has a converged value.

| Quantity | Hand calc (committed) | FEA | % diff |
|---|---:|---:|---:|
| Contact pressure, hub mid-length (MPa) | (P-3) | | |
| Contact pressure, 2 mm in from the hub end face (MPa) | (P-4: higher or lower than mid-length?) | | n/a |
| Total normal contact force on the interface (kN) | p × 2πRL | | |
| Hub-bore σ_t, mid-length (MPa) | (P-3) | | |
| Hub-bore von Mises σ' (MPa) vs. S_y = 420 MPa | 350 | | |

### Table 6-3: The hub-end peak (diagnostic, not graded on value)

| Contact-face element size | Peak contact pressure at the hub end face (MPa) | Change from the previous row (%) |
|---|---:|---:|
| 0.25 mm | | n/a |
| 0.125 mm | | |

Committed predictions (as uploaded): bore σ_t __________ &nbsp; p __________ &nbsp; hub σ_t __________

---

## Analysis

_Answer in your writeup._

**A-1.** *(Reconciliation, required.)* For each model, compare your committed predictions to the FEA: % difference plus a one-paragraph cause. Model A should agree within a few percent (if not, hunt for the axisymmetric setting or a wrong stress component); Model B's discrepancy should be physical, name it.

**A-2.** Thin vs. thick: your thin-wall number landed within ~5% of the Lamé bore stress, yet t/r_i = 0.6. In two or three sentences, reconcile "numerically close" with "wrong model", what does thin-wall theory get qualitatively wrong here, and at what t/r would you stop caring?

**A-3.** Plot (or sketch from your path result) σ_t and σ_r across the wall. Where is the von Mises stress largest? Then state the yielding claim carefully: for *this* cylinder, homogeneous, at uniform temperature, loaded by internal pressure alone, yielding starts at the bore, and your plot shows why. Name one loading or condition that would move it (external pressure, a thermal gradient, residual stress from autofrettage, a significant axial load, a geometry transition). "A thick cylinder always yields at the bore" is a sentence that is true here and not in general.

**A-4.** Model B: the hand calc assumes an infinitely long hub. Using your mid-length pressure and your pressure 2 mm in from the end face, quantify the end effect. Then say which number you would use to (i) size the fit for torque capacity and (ii) check for local yielding or fretting at the hub face, and why the peak value in Table 6-3 is the answer to neither.

**A-5.** From Table 6-3: give the percent change in the hub-end peak between the two mesh sizes. Then answer the question that matters, which is not "what is the peak". It is: *what would you have to add to this model to get a peak that means something?* One sentence, and name the geometric feature.

**A-6.** Friction bonus: with your FEA mid-length pressure, estimate the torque this fit can transmit, T = μ·p·(2πRL)·R. Compare it (order of magnitude) to the 60 N·m the Lab 8 keyed shaft carried, what does that say about why heavy press fits sometimes replace keys?

---
