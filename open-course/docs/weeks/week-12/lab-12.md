# Lab 12: A bolted joint under preload, and the share of an external load the bolt carries

## Purpose

A bolt tightened to a preload clamps two plates together. When a load then
pulls the plates apart, the bolt's force rises by only a fraction $C$ of that
load while the plates stay in contact; the rest unloads the plates. In this lab
you model an M10 bolt clamping two steel plates in Ansys Workbench, apply the
preload, pull the plates apart in steps, and take $C$ as the slope of bolt
force against external load. The hand value comes from the stiffnesses of the
bolt and the plates; the finite element analysis (FEA) also shows where in the
plates the load travels, which the hand model can only assume.

**Before the session (required):** watch the
[walkthrough video](https://youtu.be/JA4tHRAp6wg) (4 min, recorded by a
teaching assistant), which puts a bolt pretension on this same model and cuts
a section through the bolt. It uses a 10 kN preload and a fixed support; this
lab uses the preload from H-1 and holds the model as step 3 says. Then work the
hand calculations below. Every click is in the
[step-by-step tutorial](../../lab-12-bolted-joint-fea/index.html); this page
says what to do and why.

**Background (optional):** Shigley covers the bolt's stiffness in
[§8-4, p. 448][S8-4], the members' stiffness in [§8-5, p. 451][S8-5], the
external load in [§8-7, p. 459][S8-7] and the recommended preload in
[§8-9, p. 464][S8-9]. Symbols are on the [notation page](../../course/notation.md).

## Hand calculations (in your report)

The model is the start file
[`lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step):
two steel plates 100 by 60 by 12 mm with 11 mm clearance holes, so the grip is
$l = 24$ mm, and an M10 × 1.5 bolt of property class 8.8, drawn as a plain rod
of diameter $d = 10$ mm with a cylindrical head and nut 16 mm across and 8 mm
thick, and no threads. All steel, $E = 207$ GPa in the hand calculations;
Ansys's Structural Steel (200 GPa) gives the same $C$, because every part is
the same steel.

- **H-1.** The preload, 75 percent of the bolt's proof load:
  $F_i = 0.75\,F_p$ with $F_p = A_t S_p$, where $A_t = 58.0$ mm² is the
  tensile-stress area of an M10 × 1.5 thread ([§8-1, p. 434][S8-1]) and
  $S_p = 600$ MPa the proof strength this lab takes for class 8.8 (the
  metric property classes are in [§8-6, p. 455][S8-6]; for an M10, ISO 898-1
  lists 580 MPa, and the lab uses 600 MPa so that every pair's preload is the
  same). Then
  the stress this preload puts in the model's shank, $\sigma = F_i/A_d$, where
  $A_d = \pi d^2/4$ is the area of the 10 mm rod.
- **H-2.** The bolt's stiffness two ways. The model's bolt is a plain rod,
  $k_b = A_d E/l$. A real M10 bolt 35 mm long has $l_t = 15$ mm of thread and
  $l_d = 9$ mm of plain shank in the grip, and the two lengths act in series:
  $k_b = A_d A_t E/(A_d l_t + A_t l_d)$ ([§8-4][S8-4]).
- **H-3.** The members' stiffness from Shigley's fit for steel plates,
  $k_m = E d A \exp(B d/l)$, with the fit's constants $A = 0.787\,15$ and
  $B = 0.628\,73$ ([§8-5][S8-5]).
- **H-4.** For each bolt of H-2: the joint constant $C = k_b/(k_b + k_m)$; the
  bolt's force at the largest external load, $F_b = F_i + C P$ with
  $P = 12$ kN; and the external load at which the plates separate,
  $P_0 = F_i/(1 - C)$ ([§8-7][S8-7]).

## What you do, and why

1. **Import the start file into a Static Structural system: two plates and
   the bolt.** It is the joint of the hand calculation, with the head and nut
   drawn as plain cylinders.
2. **Of the three contacts Ansys finds, set the plate-to-plate pair to
   Frictional, coefficient 0.2, and leave the head and nut pairs Bonded.**
   Ansys makes all three Bonded, and a bonded plate pair carries tension, so
   the plates could never open.
3. **Use no fixed support; turn on Weak Springs.** The preload and the two
   external loads balance inside the joint. A fixed face would carry part of
   the external load; weak springs only stop the free rigid-body motion the
   solver cannot handle.
4. **Mesh at Resolution 5, as the video does.** The bolt's force comes from
   displacements, which settle on a coarser mesh than stresses do; the contact
   pressure is a stress, which is why step 8 asks for the threshold you read
   it to.
5. **In load step 1 of the analysis, apply a Bolt Pretension of $F_i$ (H-1)
   to the shank. In load steps 2 to 7, set it to Lock and apply the external
   load $P$ in six equal steps up to 12 kN: equal and opposite forces of $P$
   on the two plates' outer faces, pulling them apart, each spread over the
   face you load.** Lock keeps the shortening that load step 1 produced, so the bolt's force
   can change with the external load; left on Load, the bolt's force stays at
   $F_i$ and the model reports $C = 0$.
6. **Solve load step 1 alone first and check the preload: the contact force
   between the plates equals $F_i$, and a section through the bolt, as in the
   video, shows the shank stress of H-1.** With no external load, the plates'
   clamping force balances the bolt's tension; if either number is off, the
   sweep will be too.
7. **Solve all steps, read the bolt's Working Load at each, and fit the slope
   of bolt force against external load over load steps 2 to 7.** The slope is
   $C$ for your model. Load step 1 is left out of the fit because the
   pretension is imposed there, and Ansys reports its Working Load as zero in
   that load step; the contact force read in step 6 above is the check there.
8. **Plot the contact pressure on the plate interface at load steps 1 and 7,
   and mark the outer diameter of the clamped zone: where the pressure falls to
   a value you state as zero.** The clamped zone is the region Shigley's member
   stiffness stands in for, and $C$ holds only while it stays closed. Compare
   its diameter with the 30 degree cone of Shigley's frustum model (§8-5),
   which spreads from the head's 16 mm through one 12 mm plate:
   $16 + 2(12)\tan 30° = 29.9$ mm.
9. **Make the decision below and solve the second case it asks for.**
10. **Save the project and make a Workbench archive (`.wbpz`).** The archive
    holds the geometry, the mesh and the results, so the grader can open your
    model.

## The decision you make: where the external load enters the joint

The external load has to go on the plates somewhere, and the start file splits
each plate's outer face into three faces: the 11 to 16 mm annulus under the
head or the nut, a 16 to 30 mm ring around it, and the rest of the plate. You
can load the annulus, the ring, or the whole outer face (all three), and the
bolt's share of the load depends on which. Choose the face for your Table 1
and defend it, using these criteria:

- **It matches the hand model you are checking.** Read in §8-7 where the
  derivation of $C$ puts the external load.
- **You show the effect.** Solve the same sweep with the load on a second face,
  and report $C$ for both.
- **You say what it means for a real joint.** A bracket or a flange is pulled
  out on the plate, not right at the bolt head. Say which of your two numbers
  is nearer such a joint, and whether the hand value of $C$ is then safe for
  the bolt's load and for the joint's separation.

More than one choice can earn full marks; the points are for the evidence and
the reasons.

## Deliverable (required)

One report per pair in the [lab report format](../../labs/lab-writeup-rubric.md),
as a PDF. Each partner uploads it with their own Workbench archive to the
`labs/lab-12/` folder of their course repository and submits the link to that
folder. If the folder's README asks for the Fall 2026 screenshot, this report
replaces it. The report is due in the week after the lab; the day and time are
listed on the [Week 13 page](../week-13/index.md). The report contains:

- **Hand calculations:** H-1 to H-4 typed as equations, with units.
- **Table 1:** the preload check (the contact force at load step 1 against $F_i$,
  and the shank stress against H-1), the bolt's force at each load step (at 12 kN
  against $F_b$ from H-4), and $C$ from your model against both hand values of
  H-4, with the percent differences as the lab report format defines them.
  Under it, say why your $C$ differs from the plain rod's.
- **The decision:** the two faces you loaded, $C$ for each, which one the hand
  value checks and why, and what it means for a real joint.
- **Figure 1:** the contact pressure on the plate interface at load steps 1
  and 7, with the load on the face you chose for Table 1, the clamped zone's
  outer diameter marked and the threshold stated, and under it: where the part
  of the external load that does not reach the bolt goes, and what changes
  once the plates separate, at $P_0$ from H-4.
- **Conclusion:** what the agreement shows, and what it does not.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 to H-4 worked with units, and Table 1 right: the preload returned, the sweep, and $C$ with its percent differences and the reason it differs from the plain rod's | 3 |
| The decision: two load faces solved, $C$ for each, and a reason tied to the hand model and to a real joint | 3 |
| Figure 1 readable with the clamped zone marked and its threshold stated, and a correct explanation (the plates' clamping force drops by the rest of the load; once they separate, the bolt carries all of it) | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[S8-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4
[S8-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4
[S8-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4
[S8-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4
[S8-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4
[S8-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4
