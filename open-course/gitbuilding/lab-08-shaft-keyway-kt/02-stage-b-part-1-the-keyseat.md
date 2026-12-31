# Stage B, part 1: the keyseat (12-43 min)

**Setup and first solve (12-20 min).**

1. Each partner commits their P-3 τ_max to their prediction file, then states it aloud; the navigator writes both in the Section 6 table, no revisions from here on.
2. Open the start file, [`labs/geometry/lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step), assign structural steel, and apply the boundary conditions (BCs) from §3.2:
    - **Fixed Support** on the Ø32 face. It is remote from the keyseat, which is the only reason it is acceptable, and stresses on and near that face are boundary artifacts that must never be read as results.
    - **Moment T = 60 N·m** on the free end face, applied with **Deformable** behavior, not Rigid. A rigid remote coupling welds that face into a plane and stiffens it, and a nodal force couple instead produces local spikes. Neither changes the keyseat much, being far away, but both put a large meaningless number in the plot for someone to quote.
    - Teardown-shaft teams: get teaching assistant (TA) scope approval now, then modify the geometry.
3. Set **Element Order = Quadratic** and mesh with a default body sizing of 3 mm, **no local refinement yet**, then solve. Quadratic matters here more than anywhere else this semester: linear tetrahedra are too stiff and resolve a curved 0.5 mm fillet badly, so a nominal element size means nothing unless the order is stated, and the writeup asks you to report element type. Insert a *Maximum Shear Stress* result and record τ_max and its location, is it even at the keyseat fillet? (Often it is not, that is the point of this step.)

**Fillet refinement and Kt extraction (20-33 min).**

4. Add local sizing on the keyseat fillet faces (edge/face sizing or sphere of influence): solve at element sizes **0.30 mm, 0.20 mm and 0.133 mm**, a constant refinement ratio of 1.5 at each step. Constant ratios are what make the successive changes comparable: the old 0.25 / 0.15 / 0.10 ladder refines by 1.67 then 1.50, so a shrinking change could be the solution settling or just a gentler refinement. For each, record τ_max **from a result scoped to the keyseat fillet faces** and the element count in Table 6-1.

    Scope the result rather than reading the legend maximum. Select the Maximum Shear Stress result, set its Geometry to the keyseat fillet faces, and Apply. Everything outside that scope, and in particular the fixed face and the loaded face, is excluded from the number you report. Keep the unscoped maximum in Table 6-3 as a diagnostic.
5. Declare convergence when the **last two** successive τ_max values *both* change by less than ~3%, and the peak has stayed in the same place. One step under a threshold can happen by luck; two in a row at a constant refinement ratio is evidence. Then compute **Kts,finite element analysis (FEA) = τ_max,conv / τ_nom** using your P-1 τ_nom (gross section, do *not* recompute a "net section" nominal).
6. Note *where* the converged peak sits (compare to your P-4 guess). Probe the shoulder fillet too: confirm the keyseat, not the step, governs.

**Reconciliation and q → Kf (33-39 min).**

7. Compute the % difference between Kts,FEA and the chart value (P-2), and write a one-sentence cause from the candidate list: (a) chart geometry ≠ modeled geometry (semicircular end, exact fillet shape), (b) residual mesh error, (c) nominal-stress convention mismatch, (d) probing the wrong result quantity or location.
8. **Fatigue closing step (L21 tie-in):** using your P-5 notch sensitivity, compute **Kfs,FEA = 1 + q(Kts,FEA − 1)**. Record both Kfs values (chart-based from P-5 and FEA-based) in Table 6-2, this Kf is exactly what the fatigue design examples at L24 (Wed Oct 28) will multiply into the alternating stress.

**Compare (39-43 min).**

9. Put your pair's Kts,FEA beside the chart value 3.0 (note your r/d, and flag a teardown shaft), and decide which of the Step 7 candidate causes explains the direction of your offset.
