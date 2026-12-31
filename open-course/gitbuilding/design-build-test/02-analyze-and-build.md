[tacky glue]:Parts.yaml#TackyGlue
[cutting kit]:Parts.yaml#CuttingKit

# Homework: Hand analysis, FEA check, fabrication, committed prediction

Between the two sessions your team completes the analysis checkpoints and
builds the bracket. **No specimen is tested until all checkpoints are turned
in**, and C-4 is committed to your repository, so it cannot be revised after the commit.

## C-2 (team): Hand calculation

1. From the C-1 critical section, predict the bracket's **stiffness** (load
   per unit tip deflection, N/mm) and its **failure load**
   *F*<sub>fail,hand</sub>.
2. Show the failure criterion you used and *why it applies* to this material
   and mode. Pick the criterion that matches the mode you predicted; a
   mismatched criterion is the most common C-2 error. Each of the three below
   comes with conditions, and saying whether your member meets them is part of
   the credit.

   - **Balsa in bending** fails in tension on the outer fiber,
     σ<sub>max</sub> = *M c* / *I* against the rupture strength. Balsa is
     strongly anisotropic and the rupture strength you want is the one along
     the grain, in bending, not a generic figure.
   - **A slender compression strut** buckles at
     *P*<sub>cr</sub> = π² *E I* / (*K L*)². That formula assumes a **straight,
     prismatic, slender** member, **linear-elastic** material, an **axial load
     through the centroid**, and end restraints that actually match the *K*
     you chose. Your members are hand-cut balsa in a glued frame, so check
     each one before you rely on it: a member with a visible bow, or one
     loaded through an eccentric joint, fails below Euler, and a stubby member
     crushes instead of buckling. State the slenderness ratio you computed and
     the *K* you assumed, with the end condition that justifies it.
   - **A glue joint** is the one to be most careful about. Dividing the joint
     force by the bond area gives you a *nominal* stress and it is a screening
     number, not a failure criterion. Real bond-line stress is highly
     non-uniform: peel stress concentrates hard at the ends of the overlap,
     the adherends bend and open the joint, and bond thickness, voids and load
     eccentricity all move the answer. Nominal force over area can be
     seriously **unconservative**. If you predict a joint failure, say so, use
     the nominal number as a comparison between your own joints, and note in
     C-2 that it is not a strength you would put on a drawing.
3. State your material properties and where they came from (handbook balsa
   values vary ±50 %. Note that scatter now; you will need it in the
   discrepancy ranking).

## C-3 (team): FEA check

1. Model the frozen geometry and produce a screenshot set showing your
   **mesh at two refinement levels** with the peak-stress change between
   them. If halving the element size moves the peak stress more than a few
   percent, refine again, an unconverged mesh is not a prediction.
2. Show your **boundary-condition choice** at the attachment plate with one
   sentence on how well it matches the real screw-clamp grip (fully fixed?
   compliant? contact only on the clamped patch?).
3. Record *F*<sub>fail,FEA</sub> from the converged model.

## Fabrication

1. Build only from the team's 8 batch balsa sticks and the shared
   [tacky glue]{Qty: 1, Cat: part}. Match the attachment plate template
   exactly, and stay inside the envelope (max dimensions **and** max mass).
   Cut sticks to length at the build table with the
   [cutting kit]{Qty: 1, Cat: tool} there: cut on the mat against the steel
   rule, and change the blade the moment it starts tearing instead of
   pressing harder, because a dull blade crushes balsa rather than cutting
   it.
2. Joints must cure **≥ 12 hours** before test day, glue the bracket the
   day before at the latest.
3. Weigh your specimen yourself before test day; if you are near the mass
   cap, sand or trim now, not at check-in.

## C-4 (individual, sealed): Your signed prediction

Each member independently submits: failure load (N), failure location
(marked on a sketch), and failure mode, signed and sealed. Team members may
disagree with each other; the spread of C-4 values inside a team is one of
the debrief's best discussion points.

## Deliverable checklist (before your specimen is accepted)

| Checkpoint | Who | Sealed? |
|---|---|---|
| C-1, FBD, load path, critical section, expected mode | each member | no |
| C-2, hand stiffness + *F*<sub>fail,hand</sub> with justified criterion | team | no |
| C-3, FEA mesh-refinement + boundary-condition screenshots, *F*<sub>fail,FEA</sub> | team | no |
| C-4, signed failure load / location / mode | each member | **yes** |

## What this shows

This is the core of the activity: an FEA result only counts as
*verification* when its mesh is shown to be converged and its boundary
conditions are defended against the physical fixture, otherwise it is a
colorful picture agreeing with nothing. Sealing C-4 before the test is what
turns the competition into an exercise in intellectual honesty: the
prediction exists in writing before nature votes.
