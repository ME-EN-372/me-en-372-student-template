# Lab 8: A shaft keyseat, its stress-concentration factor from a model and from a table

## Purpose

In a keyed shaft carrying torque, the highest stress is at the small fillets
in the floor of the keyseat, which is where fatigue cracks start. Shigley gives
a first estimate of how much those fillets raise the shear stress, a
stress-concentration factor $K_{ts}$ read from a table for end-milled
keyseats. In this lab you measure $K_{ts}$ for one keyseat with a finite
element model in Ansys Workbench: you refine the mesh at the fillet until the
peak stops changing, divide the peak by the nominal shear stress, and compare
the result with the table's. Then you decide which value a designer should carry into a
fatigue check, and turn it into the fatigue factor $K_{fs}$ with the notch
sensitivity from the [Week 8](index.md) lectures.

**Before the session (required):** work the hand calculations below. Every
click is in the [step-by-step tutorial](../../lab-08-shaft-keyway-kt/index.html);
this page says what to do and why.

**Background (optional):** a
[course video](https://www.youtube.com/watch?v=2GMW66gFWfc) refines this
model's fillet three times on screen and reads the peak after each
refinement. Shigley covers stress concentration in
[§3-13, p. 136][S3-13], first estimates of the factors for shafts in
[§7-4, p. 392][S7-4], keys and keyseats in [§7-7, p. 412][S7-7], and notch
sensitivity in [§6-10, p. 332][S6-10]. Symbols follow the
[notation page](../../course/notation.md).

## Hand calculations (in your report)

The model is the start file
[`lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step):
a steel shaft stepped from 32 mm to $d = 25$ mm, with an end-milled keyseat in
the 25 mm section 8 mm wide, 4 mm deep and 32 mm long with rounded ends. The
fillets where the keyseat's floor meets its walls have radius $r = 0.5$ mm, so
$r/d = 0.02$. The torque is $T = 60$ N m. The steel has $E = 200$ GPa,
$\nu = 0.3$ and an ultimate tensile strength $S_{ut} = 600$ MPa (use 600 MPa
for $q_s$, not the 460 MPa in Ansys's material library; the stresses do not
depend on it).

- **H-1.** The nominal shear stress in the 25 mm section,
  $\tau_0 = 16T/(\pi d^3)$ ([Shigley §3-12, p. 126][S3-12]), worked on
  the full section as if the keyseat were not there. The table's factor is
  defined against this nominal.
- **H-2.** The table's prediction of the peak at the fillet,
  $\tau_\max = K_{ts}\,\tau_0$, with $K_{ts}$ for an end-milled keyseat
  in torsion at $r/d = 0.02$ from the table of first estimates in
  [§7-4, p. 392][S7-4].
- **H-3.** The fatigue stress-concentration factor
  $K_{fs} = 1 + q_s(K_{ts} - 1)$ ([§6-10, p. 332][S6-10]), where $q_s$ is the notch
  sensitivity for torsion at $r = 0.5$ mm and $S_{ut} = 600$ MPa, from the
  chart in §6-10 (say how you read between its curves) or from the Neuber
  equation in the same section. Work it with the table's $K_{ts}$ before the
  session, and again with your model's after it.

## What you do, and why

1. **Import the start file and keep Structural Steel.** A stress-concentration
   factor depends on shape, not on the steel; $E$ and $\nu$ change the twist,
   not the stresses.
2. **Fix the 32 mm end face.** It stands in for the coupling that reacts the
   torque, and it is 84 mm from the keyseat, too far for the way it is held to
   reach the fillet.
3. **Apply a 60 N m moment about the shaft's axis to the 25 mm end face, with
   Deformable behavior.** It is the torque in H-1, spread over the face rather
   than put on a few nodes. In a millimeter unit system it is typed as
   60 000 N mm.
4. **Mesh with quadratic elements at 3 mm, solve, and insert Maximum Shear
   Stress.** The first solve shows where the stress is high. Quadratic
   tetrahedra follow the curve of a 0.5 mm fillet; linear ones are too stiff,
   and 3 mm elements across a 0.5 mm fillet read its peak low.
5. **Scope the Maximum Shear Stress result to the four floor-fillet faces of the
   keyseat.** The number you compare has to come from the fillet. Elsewhere the
   model reports numbers that mean nothing here: at the supports, at the loaded
   face, and at the step's inside corner, which is sharp in the start file (the
   2 mm round is on the step's outside edge), so its reading climbs every time
   the mesh there is refined, as the corner did in [Lab 5](../week-05/lab-5.md).
6. **Refine the fillet faces three times at a constant ratio (for example 0.30,
   0.20 and 0.133 mm, a ratio of 1.5), and record the scoped peak, where it sits
   and the element count each time.** A peak at a fillet climbs as the mesh is
   refined, and a constant ratio makes the successive changes comparable.
7. **Compute $K_{ts} = \tau_\max / \tau_0$ from the finest mesh's peak
   and your H-1 nominal.** The table divides by the gross-section nominal, so
   any other nominal makes your number incomparable with it.
8. **Make the decision below and record it.** A factor read from a model is
   only as good as the mesh it came from, and a designer needs one number.
9. **Capture Figure 1, zoomed until the fillet's colors are readable with the
   peak probed, and save a Workbench archive (`.wbpz`).** The archive holds the
   geometry, mesh and results, so the grader can open your model.

## The decision you make: when the fillet reading has settled, and which $K_{ts}$ goes into a fatigue check

Your model gives one $K_{ts}$ and the table another. A designer checking this
shaft for fatigue carries one number forward. Decide which value you would
use, or a value between them, and defend it. Use these criteria:

- **Settled.** The model's number counts only if it was read from a result
  scoped to the fillet, the last two refinements each changed it by less than a
  tolerance you state and justify (3 percent is common), and the peak stayed in
  the same place. If it did not settle, refine again before you read it.
- **The same keyseat.** Does the model's keyseat (one exact fillet radius, this
  width, depth and length, these rounded ends) match the part that will be
  made? The model's keyseat is empty and the torque passes along the shaft
  from end to end; in the machine it enters through a key pressing on the
  keyseat's wall. Is the fillet radius left by an end mill specified on a drawing and
  inspected?
- **The cost of being wrong.** Which way does an error in $K_{ts}$ move a
  fatigue prediction, and what does a fatigue failure of this shaft cost?
- **Stated.** Report the $K_{ts}$ you chose, the $K_{fs}$ it gives (H-3), and
  the reason in two or three sentences.

More than one answer can earn full marks; the points are for the reasons you
give.

**Optional: your own shaft.** If your project product has a keyed shaft, you
may model it instead, with its measured dimensions (or $r/d = 0.02$, stated as
an assumption) and a torque with its source. Check the geometry with a teaching
assistant at the start of the session.

## Deliverable (required)

One report per pair, written together in the
[lab report format](../../labs/lab-writeup-rubric.md), as a PDF. Each partner
uploads it with their own Workbench archive to the `labs/lab-08/` folder of
their course repository and submits the link to that folder. If you started from the student template, its `labs/lab-08/README.md` asks for the screenshots the Fall 2026 class handed in; this report replaces them. The
report is due in the week after the lab; the day and time are listed on the
[Week 9 page](../week-09/index.md). The report contains:

- **Hand calculations:** H-1 to H-3 typed as equations, with units.
- **Table 1:** $\tau_0$, the table's peak (H-2) and the model's scoped
  peak on the finest mesh, the $K_{ts}$ from each, and the percent difference
  with the table's value as the reference. Table 1 and Figure 1 may come from
  either partner's model.
- **The decision:** the three element sizes on the fillet with their element
  counts, readings, percent changes and where each peak sits; the $K_{ts}$ you would carry into a fatigue check, its
  $K_{fs}$, and why.
- **Figure 1:** the scoped Maximum Shear Stress plot with the peak labeled, and
  under it: where on the keyseat the peak sits and why there, and one specific
  reason the model's $K_{ts}$ differs from the table's.
- **Conclusion:** what the comparison shows, and what it does not.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 to H-3 worked with units, and Table 1 right: the scoped peak over the gross-section nominal, with the percent difference | 3 |
| The decision: three element sizes on the fillet at a constant ratio with the changes reported, a $K_{ts}$ chosen with reasons tied to the criteria, and its $K_{fs}$ | 3 |
| Figure 1 readable with the peak labeled on the fillet, and a correct explanation of where the peak sits and why the model differs from the table | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[S7-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/292[data-uuid-78f572c089ae481db53414e8770087c4]!/4
