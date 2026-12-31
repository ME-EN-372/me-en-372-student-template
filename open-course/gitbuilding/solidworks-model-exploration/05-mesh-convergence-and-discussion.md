# Mesh convergence & discussion (15 min)

**The question:** how fine a mesh is fine enough. And how would you defend
your answer to a skeptical reviewer?

## 1. Converge the baseline peak (10 min)

Confirm the study is back at baseline (tip load 100 lbf, `r010`, no prop).

1. Right-click **Mesh → Apply Mesh Control** on the two fillet faces if the
   control isn't already there, and note its element size. Run a coarse
   case first: set the fillet control to **0.10 in** (elements as big as the
   radius). **Create Mesh → Run.** Record peak von Mises and tip deflection.
2. Halve it: **0.05 in** → re-mesh → run → record.
3. Halve again: **0.025 in**, then **0.0125 in** if time allows. Record the
   **degrees of freedom or node count** each time (right-click **Mesh →
   Details**).

| Fillet element size (in) | Nodes (approx.) | Peak von Mises (ksi) | Tip deflection (in) |
|---:|---:|---:|---:|
| 0.10 | | | |
| 0.05 | | | |
| 0.025 | | | |
| 0.0125 | | | |

Expected pattern: deflection is flat almost immediately (within ~1 % even on
the coarse mesh), while peak stress **climbs from below** as the mesh
refines, typically starting ~10-20 % low on the coarse mesh. And levels
off near your chart-verified ≈ 17.9 ksi. Convergence claim: successive
refinements changing the peak by < ~5 %.

**M-1.** Why does displacement converge so much faster than peak stress?
(Displacement is the primary solved quantity, an integral of strain over the
whole body; stress is its *derivative*, sampled at the one worst point.)

**M-2.** A teammate proposes "just always use the finest mesh everywhere."
Give two costs of that policy (solve time on real models measured in hours,
and, more subtly, false confidence: fine meshes also converge beautifully
to the wrong answer if a boundary condition is wrong).

## 2. Discussion: when do you trust FEA? (5 min, instructor-led)

Debate as a class; write your team's one-line answers on the worksheet:

- **T-1.** Today you verified FEA against beam theory. On a real part with
  no closed-form answer, what plays that role? (Convergence study, sanity
  bounds, simplified limit cases, and, next activity. A physical test.)
- **T-2.** Rank today's four knobs (load, fillet, BCs, mesh) by how badly a
  silent mistake in each would mislead a design decision. Defend your
  number 1.
- **T-3.** What decisions did FEA *inform* today that hand analysis alone
  could not have? (Peak location, indeterminate reactions, interaction of
  step + fillet.) What decisions did the hand analysis protect you from?

## Deliverables

- **Per team:** completed predict-then-run worksheet. All four variation
  tables plus L-1/2, F-1/3, B-1/2, M-1/2, T-1/3.
- **Due:** end of class.

## Going further

- **Shigley [Ch. 19](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/620[data-uuid-c200e8902a4e40838387c8476957a02d]!/4)** (Finite-Element Analysis), meshing, element choice,
  and [§19-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/622[data-uuid-320ba27ce8ad4f548ad4022ed77f0b0d]!/4)'s catalog of ways FEA goes wrong.
- *SolidWorks YouTube channel, "Simulation Quick Tips"* series (search by
  channel + title) for interface techniques beyond today's four knobs.
- The physical-validation capstone:
  <a href="/fea-validation-project/">3D-Printed FEA Validation
  Mini-Project</a>.

## Cross-references

- Activity 7.2 in `hands-on-activities.md` (FEA software).
- Software/printing lines under the FEA activities in
  `hands-on-activities-bill-of-materials.md` (SolidWorks site license \$0;
  worksheets ~\$5).
- Evidence base: Kurowski (2011); Bruhl (2017), pre-built models and
  graduated tutorials versus the 2.7/5-rated build-from-scratch approach.
