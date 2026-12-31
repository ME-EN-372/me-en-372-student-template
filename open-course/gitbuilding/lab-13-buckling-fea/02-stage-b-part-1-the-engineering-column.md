# Stage B, part 1: the engineering column (12-43 min)

**Eigenvalue analysis, pinned-pinned (14-22 min).** Same solve you just ran in stage A, now on a steel column four orders of magnitude stiffer.

1. Import [`labs/geometry/lab13-column-straight.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-straight.step) into a **Static Structural** system, then drag an **Eigenvalue Buckling** system onto its Solution cell so the two are linked. Set up the static run: **1 000 N** compressive axial force on the top face, pinned-pinned supports exactly as in Stage A step 2 (base: three translations plus the axial rotation fixed; loaded end: lateral translations fixed, axial free, rotations free). In the buckling system request the **first 6 modes** (they come in identical pairs on a round section; P_cr uses mode 1). The 1 000 N is a *reference* load. The eigenvalue solver returns a load multiplier, so P_cr = multiplier × 1 000 N, and any reference load would do.
2. Solve. Record **load multiplier λ₁**; compute P_cr,finite element analysis (FEA) = λ₁ × 1 000 N. Animate mode 1 and confirm it matches your P-4 sketch. Note λ₂ and λ₃ and identify what those shapes are.
3. Compute the percent difference between P_cr,FEA and your committed P-1 value. (It should be small. This is a *verification* of the FEA against a case with an exact solution.)

**Eigenvalue analysis, second end condition (22-28 min).**

4. Change the boundary conditions to **fixed-free**: replace the base support with a Fixed Support and delete the top lateral restraint (leave the axial load).
5. Re-solve. Record λ₁ and P_cr,FEA,ff. Form the FEA ratio P_cr,ff/P_cr,pp and compare with your P-2 exact fraction. This end-condition ratio is the cleanest single check that your BCs mean what you think they mean.

**Nonlinear large-deflection analysis (28-41 min).** This is the part stage A has no equivalent of, and it is where the afternoon's real lesson is.

6. Import [`labs/geometry/lab13-column-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-column-bowed.step) into a fresh Static Structural system (swap driver/recorder roles). The 2 mm midspan bow is already in the geometry. That is the only thing the file carries, and it is the thing you cannot easily draw in five minutes. Set the rest: pinned-pinned as before (same two Remote Displacements; check each one's *X/Y/Z Coordinate* reads the end-face centre, (0, 0, 0) and (0, 0, 1000) mm, because a remote point that is not on the axis loads the column along a tilted line and hides most of the bow), **Analysis Settings → Large Deflection ON**, axial load ramped 0 → 2 200 N with **≥ 20 substeps**, and a **Directional Deformation** probe in the bow direction (**X** for the posted file). Large Deflection OFF is the classic silent failure here: the run completes, the column never bends, and you conclude the imperfection did not matter.
7. Solve (2-4 min). While it runs, write your eigenvalue results into the Section 6 table.
8. Chart the probe: **midspan lateral deflection vs. applied load**. Record the lateral deflection at 500, 1 000, 1 500, 1 800, and 2 000 N, and the **last converged load** if the solver stops early.
9. Extract **P_NL = the load at which midspan lateral deflection reaches 10 mm** (interpolate between substeps). Compute the knockdown ratio P_NL/P_cr,FEA,pp and compare with your committed P-5 prediction.

**Compare (41-43 min).**

10. Put your pair's **eigenvalue % error vs. Euler** and **knockdown ratio P_NL/P_cr** side by side. The first should be small (verification: you solved the same math Euler did); the second depends on modeling choices, which is the imperfection-sensitivity story. Discuss both with your partner.
