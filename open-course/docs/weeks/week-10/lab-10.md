# Lab 10: Finite element studio, build your component's model

## Purpose

Your team builds the finite element model of the component it idealized at
[Lab 9](../week-09/lab-9.md), checks that the model is sane, refines its mesh
until the quantity you care about settles or shows that it never will, and
compares that quantity with your Lab 9 hand value for the first time.

The lab moves [P3, the analysis plan](../../project/p3-analysis.md) forward:
the model, its quantity of interest and its first-pass value become P3's
preliminary model, and the comparison is a first draft of the one P4 completes
(see [how the deliverables connect](../../project/index.md#how-the-deliverables-connect)).
Every click is in the [step-by-step tutorial](../../lab-10-fea-studio/index.html);
this page says what to do and why.

**Before the session (required):** have your team's Lab 9 scope
(`labs/lab-09/scope.md` in the team repository) and the Lab 7 geometry in
Onshape ready, and bring the component and calipers, to check the model
against the real part.

**Background (optional):** the mesh convergence method from
[Lab 5](../week-05/lab-5.md), and Shigley on mesh generation
([§19-4, p. 982][S19-4]), boundary conditions ([§19-6, p. 985][S19-6]) and
modeling techniques ([§19-7, p. 986][S19-7]).

## What you do, and why

1. **Alone, in the first five minutes, mark on a photograph or screenshot of
   the component where you expect the largest stress, and say whether the
   converged model will read more than 25 percent above the Lab 9 hand value,
   within 25 percent of it, or more than 25 percent below, with a one-sentence
   reason. Commit it to `labs/lab-10/` in your own course repository.** A
   prediction written before the model runs shows which of your assumptions
   the model tests.
2. **Import the geometry and remove what the Lab 9 idealization removes, but
   keep the feature at the critical section with its real radius.** Every rib
   and boss you keep costs mesh and time; the feature at the critical section
   is what the comparison is about, and a sharp corner in place of its fillet
   makes a stress that grows without limit. A radius the calipers cannot reach
   is an assumed value with a range: model the small end.
3. **Assign the material's modulus $E$, Poisson's ratio $\nu$ and strength
   from the scope, each with its source.** A three-dimensional elastic model
   needs $\nu$ as well as $E$, and the factor of safety needs the strength.
4. **Apply the load and the supports as the scope states them, on faces, never
   on a point or a single edge.** The comparison is fair only if both models
   carry the same load on the same supports, and a point load or a point
   support makes a stress of its own that never settles. A remote force with
   rigid behavior stiffens the face it is attached to; if you use one, say so.
5. **Solve on the default mesh, then check three things: the part deforms the
   way the real one would, the reactions equal the scope's load in newtons,
   and the displacement is the size a hand estimate gives.** A unit slip
   passes every convergence test: the reactions catch a load typed in the
   wrong units or on the wrong face, and the displacement catches a modulus or
   a geometry in the wrong units.
6. **Choose the quantity of interest and refine the mesh at least twice (the
   decision below), recording element size, element count and the quantity
   for each mesh.** One mesh gives a number; three tell you whether it is the
   model's number or the mesh's.
7. **Make the trend call: converging, still moving with the next refinement
   planned, or singular at a named feature with its geometric fix.** Each of
   the three earns full marks with its reason; an empty table earns nothing.
8. **Write the agreement tolerance you expect, with its reason, then compare
   your best value with the Lab 9 hand value as $\Delta_\%$, the signed
   percent difference defined under the
   [P4 rubric](../../project/rubric.md#p4-final-analysis-package-31-points)
   (positive when the model reads higher). If the two differ by more than
   about 25 percent, name the most likely cause.** The tolerance is P3's, and
   it has to come before any comparison; the comparison shows whether the two
   models answer the same question.
9. **Commit the checkpoint file to the team repository, and archive the Ansys
   project where the team can reach it, before you leave.** P3 hands in the
   archive.

## The decision you make: what to converge, and whether it has

The model reports one maximum for the whole part, and that maximum often sits
at a support, a load or a sharp corner, where no mesh will ever settle it. You
choose the quantity you converge and where you read it, and you make the call
from your table. Use these criteria:

- **The same quantity as the hand value.** The same stress, at the same
  place, in the same units. A nominal stress, a stress with the
  stress-concentration factor $K_t$ applied and the peak at a modeled fillet
  are three different numbers; a modeled fillet
  already contains the concentration, so do not apply $K_t$ to the model's
  value again.
- **Something a mesh can converge**, one of the kinds the
  [P3 page](../../project/p3-analysis.md) lists: a stress read away from sharp
  inside corners, point loads and fixed edges, a displacement at a named
  point, or a reaction that statics alone does not fix.
- **Systematic refinement.** Each mesh halves the element size where you read
  the quantity, everywhere or with local sizing there.
- **The call.** Converging when the last refinement changes the quantity by
  less than 5 percent. Still moving when it changes more, with the next
  refinement planned. Singular when the value climbs at every refinement at a
  sharp feature, a fixed edge or a point load: the fix is geometry (the real
  radius) or a quantity read away from it, never a finer mesh.

More than one quantity can earn full marks; the points are for the reasons.

## The checkpoint file

Copy these tables into `labs/lab-10/checkpoint.md` in the team repository and
fill in every row.

| Model setup | Entry |
|---|---|
| Geometry removed or changed from the Lab 9 scope, and why | |
| Material: name, $E$, $\nu$ and strength, with sources | |
| Load: magnitude, faces, distribution; matches the scope, or the deviation and why | |
| Supports: type and faces; match the scope, or the deviation and why | |
| Checks: deformed shape, reactions against the applied load, size of the displacement | |

| Mesh | Element size where read | Elements | Quantity of interest (units) | Change from the mesh before, $\varepsilon$ ([rubric](../../project/rubric.md#p4-final-analysis-package-31-points)) |
|---:|---:|---:|---:|---:|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

Under the tables: the quantity and where it is read, the trend call with its
plan or fix, the agreement tolerance with its reason, and the comparison row
(the hand value, the model's value, $\Delta_\%$, and the most likely cause if
it exceeds about 25 percent).

## Deliverable (required)

- **Each student:** the prediction, committed to `labs/lab-10/` in your own
  course repository in the first five minutes, and under it, once the model
  has run, one or two sentences: was the prediction right, and if not, what
  did you underweight?
- **Each team:** the checkpoint file, committed as `labs/lab-10/checkpoint.md`
  in the team repository, and the archived Ansys project where the whole team
  can reach it.

Each student submits the link to the team's checkpoint file on the Lab 10
submission (in Fall 2026, on Canvas). The day and time it is due are on the
[Week 10 page](index.md).

| Scoring (10 points) | Points |
|---|---:|
| Your prediction, committed before the model ran, with its reason, and your sentences on how it turned out | 2 |
| The setup table: material with sources, the load and supports matching the scope or each deviation explained, and the three checks | 2 |
| The convergence table: three meshes with element size, element count and the quantity, each change, and a trend call with its plan or fix | 4 |
| The comparison: a tolerance with its reason written first, the same quantity and location on both sides, the signed $\Delta_\%$, and a cause named if it exceeds about 25 percent | 2 |

<!-- shigley-links -->
[S19-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4
[S19-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]
[S19-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/634[data-uuid-6c5cc71416a145ef8c52a86aa96ad5ff]!/4
