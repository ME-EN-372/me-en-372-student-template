# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Table 6-0: Stage A, the instrumented-joint demo modeled

| Quantity | Hand value (P-6) | finite element analysis (FEA) value | Note |
|---|---:|---:|---|
| Bolt preload F_i (kN) | | | you applied it, so it must come back |
| Bolt tensile stress σ_i (MPa) | | n/a | arithmetic on A_t |
| Total normal contact force on the plate interface (kN) | | | equilibrium check against F_i |
| Contact-pressure patch outer diameter (mm) | n/a | | this is the frustum, measured |

### Committed predictions (from the file you committed before solving: copy, do not revise)

| Quantity | Value | Units |
|---|---:|---|
| k_b (P-1) | | kN/mm |
| k_m (P-2) | | kN/mm |
| C, hand calc (P-3, as committed) | | n/a |
| F_b at P = 8 kN (P-4) | | kN |
| P₀ separation load (P-5) | | kN |

### Table 6-1: FEA bolt working load vs. external load

| Step | P (kN) | F_b, FEA (kN) |
|---:|---:|---:|
| 1 | 0 | |
| 2 | 2 | |
| 3 | 4 | |
| 4 | 6 | |
| 5 | 8 | |
| 6 | 10 | |
| 7 | 12 | |

Frustum outer diameter at Step 1 (from contact-pressure plot): ________ mm &nbsp;&nbsp; Any local separation at 12 kN? ________

### Reconciliation

| Comparison | Hand calc | FEA | % difference |
|---|---:|---:|---:|
| Load-sharing constant C | | | |
| F_b at P = 8 kN | | | |

Most likely cause + one plot-based piece of evidence: ______________________________________________

---

## Analysis

_Feeds the writeup: answer all four._

**A-1.** *(Reconciliation.)* Report C_FEA vs. your committed C with percent difference, and defend one physical cause with evidence from your contact plots. Which idealization differs between the two models: the bolt stiffness k_b, or the member stiffness k_m and load-introduction plane? Justify.

**A-2.** Between P = 0 and 12 kN, roughly what fraction of each added kilonewton went into the bolt, and where did the rest go? Tie your answer to the contact-pressure change between Step 1 and Step 7.

**A-3.** This model introduces P at the bearing annuli, which is where Shigley's derivation puts it. A real joint rarely does: a bracket bolted to a machine frame is loaded somewhere out in the bracket, not in a ring around the bolt head. Using the table in Section 3.1, state which way that pushes C_FEA and by roughly how much, and say what a designer should therefore do with the value of C from a hand calculation, treat it as exact, as an upper bound, or as a lower bound? Defend the choice in one sentence. 

**A-4.** L34 (Fri Nov 20) covers bolt fatigue. Using F_b = F_i + C·P with your C_FEA: if P cycles 0 → 8 kN → 0, what alternating force does the bolt actually see? In one sentence, why does a small C protect the bolt from fatigue?

---
