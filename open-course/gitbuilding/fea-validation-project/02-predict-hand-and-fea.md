[project worksheet]:Parts.yaml#ProjectWorksheet

# Session 1b: Predict: hand calcs, FEA, and the signed commitment (≈ 30 min)

Three predictions leave this session on the
[project worksheet]{Qty: 1, Cat: tool}, and the last one gets **signed and
sealed before anything is printed**. Predictions written after seeing test
data are worthless; predictions committed to the repository before testing are the whole experiment.

## 1. Hand predictions (every team member computes independently, then reconcile)

Using your nominal dimensions and PLA properties (*E* ≈ 2.5 to 3.5 GPa,
*S*<sub>ut</sub> ≈ 40 to 60 MPa bulk. Record which values you picked and why;
as-printed parts typically achieve ~60 to 90 % of bulk strength depending on
orientation and infill):

- **H-1. Service deflection:** *y* = *F l*³/(3 *E I*) at *F* = 19.6 N, using
  the section at the tab root. If your arm is tapered or cut out, bound it:
  compute with the largest and smallest *I*.
- **H-2. Peak stress at service load:** σ = *M c* / *I* at the root,
  × *K*<sub>t</sub> for your fillet/hole (Shigley [Table A-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]), p. 1060; a 5 mm
  hole in a 20 mm arm has *d*/*w* = 0.25 → *K*<sub>t</sub> ≈ 2.4 on net
  section. Check whether hole or root governs).
- **H-3. Failure load:** the *F* at which your governing σ reaches your
  chosen strength. State the failure **location** you expect, in words.

## 2. FEA predictions (SolidWorks Simulation; ANSYS equally valid)

1. **Material:** create a custom material, SolidWorks' library has no
   honest FDM PLA. Copy any plastic, rename it `PLA (printed)`, set
   *E* = your chosen value, ν = 0.36, and note it on the worksheet. **Your
   FEA can never be better than this entry**, flag it as the top suspect
   for Session 2.
2. **Fixture:** *Fixed Geometry* on the clamping tab's **clamped area
   only** (split the tab face at the clamp line if needed), not the whole
   tab, and not the end face. Match what the C-clamps will actually grip.
3. **Load:** *Bearing load* or downward *Force* of **19.6 N** on the lower
   half of the loading-hole surface (a string pulls on the hole's lower
   inside surface, not on the whole hole).
4. **Mesh + required convergence check:** mesh with a control on the root
   fillet and hole; **Run**; then refine the control once and re-run. Both
   peak stresses go on the worksheet; converged means < ~5 % change. *An
   unconverged prediction may not be committed.*
5. **Required BC check:** re-run once with the fixture on the *entire* tab.
   Record how much *y* and peak σ move, that spread is your
   boundary-condition uncertainty band, brought to test day.
6. Record: **<em>y</em><sub>FEA</sub>** at 19.6 N, **σ<sub>peak,FEA</sub>** and its
   **location** (screenshot), and **F<sub>fail,FEA</sub>** = load scaling
   the peak to your strength value (linear scaling, justified because in a
   linear model stress is proportional to load).

## 3. The committed prediction (sign it)

| Committed quantity | Value | Basis (hand/FEA/blend) |
|---|---:|---|
| Tip deflection at 2 kg (mm) | | |
| Failure load (N) | | |
| Failure location (words + sketch) | | |

Every team member signs and dates the box. Seal it (fold + staple, or
submit on Canvas) **before** the print file goes to the lab. Grading
rewards *prediction quality and diagnosis*, not maximum strength, a team
that predicts 42 N and measures 45 N beats a team that predicts 30 N and
measures 90 N.

**Homework tonight:** proceed to the print step and submit the job.

> **What this shows:** hand calculation, FEA, and the committed number are
> three different epistemic products. The hand calc is transparent but
> geometry-limited; the FEA is geometry-faithful but inherits every input
> uncertainty (*E* of a printed plastic is uncertain by tens of percent, 
> dwarfing your ~5 % mesh convergence); the committed blend forces the team
> to weigh both and own the result. This is *verification vs. validation*
> in miniature: steps 4-5 verified the model against itself; only the
> physical test can validate it against the world.
