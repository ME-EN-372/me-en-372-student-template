# Homework 5: Indeterminate Members and von Mises Stress

**Covers:** the lectures of the week it is due, October 5 to 9. Lecture 14's
worked examples (a shaft that bends and twists at once), statically
indeterminate members, where equilibrium alone cannot give the reactions and a
deflection condition supplies the missing equation (Lecture 15, Shigley
[§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
p. 212), and the von Mises stress, which turns a whole stress state into one
number to compare with the yield strength (Lecture 16, Shigley
[§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
p. 261). Problems 1, 3 and 5 are indeterminate members; Problems 2 and 4 end
in a von Mises stress. Lecture 16 meets at noon on Friday, October 9, the day
this set is due, so work Problems 2 and 4 from its pre-class presentation,
which you read before the check-in on Monday, October 5. This set builds your
ability to compute the stresses in a part and how far it deflects, including
parts whose reactions statics alone cannot give.

This set is due Friday, October 9 at 5:00 pm, inside the window for the
Exam 1 take-home
(Thursday, October 8 at 4:00 pm to Saturday, October 10 at 7:00 pm). The
take-home's rules on AI and on help from other people apply to the take-home
only; this set works
under the same rules as every other homework, AI use included.

**Length:** 5 problems, **100 points**, targeted at **about one hour** of work.
The minutes beside each problem are the pace the exams expect for a problem of
that size, with the
course equation sheet
beside you.

**Format expectations (the standard homework rhythm):**

- Work **Problem 5 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1 to 4 an abbreviated format is fine, but every problem must
  include at minimum: a **sketch, and a free-body diagram wherever there is a
  body to cut free**, the **governing equations named symbolically before
  numbers go in**, and a **boxed numerical answer with units**. Problem 4 is
  the case with no free body: there the sketch is the stress element.
- Every row of the self-grading checklist asks for something this page asks
  for. If a row surprises you, the wording here is what is wrong, so say so.
- Self-grading: the solution guide opens on Canvas at 8:00 am on Monday,
  October 12, inside HW5: Self-Grade &
  Corrections,
  where you grade your own work against its checklists and enter your score by
  11:59 pm on Thursday, October 15. Corrections are optional: they earn back
  the same share of your missed points as you earned in the first place, so 70
  earns back up to 70% of the 30 you missed, up to 91, and 50 earns back up to
  50% of the 50 you missed, up to 75.

**Reference data:** AISI 1018 cold-drawn steel, $S_y = 370$ MPa (Shigley,
*Mechanical Engineering Design*,
[Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
p. 1074, the value the exams use). You may use the beam-deflection formulas of
Shigley
[Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]),
p. 1047, everywhere: in Problems 3 and 5 the deflections of the released beam
come from the table, and the compatibility equation does the rest. No modulus
is given because $EI$ (or $AE$) cancels out of every compatibility equation in
this set; if yours does not cancel, recheck it.

**Worked examples in Shigley for this set** (optional; each link opens the
online reader at that spot, and the section and page work in any copy):

- Problems 1, 3 and 5, statically indeterminate members:
  [§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
  pp. 212 to 217, which sets out the procedure (choose the redundant reaction,
  release it, write the deflection at the released point, set it to zero) with
  worked Examples 4-14 and 4-15, and
  [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4),
  p. 187, for adding Table A-9 cases.
- Problem 2, bending plus torsion to a von Mises stress:
  [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
  p. 114 and
  [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4),
  p. 126 for the two stresses,
  [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4),
  p. 102 for the principal stresses, then
  [Eq. (5-15)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/70[data-uuid-d67a2c971b0140348f868ef88d58ea5a]/2[data-uuid-b79044621f1d4af595e79b76bc2334b1]/2[data-uuid-33499da268d646ebbc8df39921971b5c]/2/2/4[data-uuid-3c84b5c574cd4528bc61ac2a3bb8ed4f])
  and
  [Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
  §5-5, p. 263.
- Problem 4, a three-dimensional stress state:
  [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4),
  p. 109 for the three principal stresses, and
  [Eq. (5-12)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/50[data-uuid-ad0802f71f7c438d94988f1ee4b9c66d]/2[data-uuid-efef127a1a3a4edc849e3ea1e3e2bae9]/2[data-uuid-3c32caec57af4904800a8869f934f876]/2/2/4[data-uuid-9a4893b5e40247629ce6d4d793ac2930]),
  §5-5, p. 262, with worked Example 5-1.

---

## Problem 1: Axially indeterminate: shop jack column (15 pts, ~8 min)

A steel-pipe column (outer diameter **50 mm**, wall **4 mm**) stands in a
small repair shop, bolted through steel plates to the floor slab at its foot
and to an overhead beam at its head, so either end can pull on the column as
well as push. Treat both ends as rigid. The column is **2.4 m** long. A chain
hoist hangs from a collar clamped to the column **0.8 m below the top**, and
while it lifts an engine out of a tractor the collar carries **F = 12 kN**
straight down. Take the load as acting along the column's axis (leave out the
bending caused by the collar's small offset) and neglect the column's own
weight.

![Steel pipe column between two bolted plates, one on the shop floor slab and one on the overhead beam, 2.4 m long overall; a collar 0.8 m below the top carries a 12 kN downward load, with 1.6 m of column below the collar; the pipe is 50 mm outer diameter with a 4 mm wall](figures/hw5-p1-jack-column.png)

- **a.** Draw the free-body diagram of the column and show that equilibrium
   alone cannot give the two end reactions. Then write the compatibility
   condition for a bar held at both ends.
- **b.** Solve for both end reactions, and give the direction each end pushes
   or pulls on the column.
- **c.** Compute the axial stress in the part of the column above the collar
   and in the part below it, and say which part is in tension and which is in
   compression.

*Source: in the style of the bar held between rigid supports and loaded
between them in Shigley
[§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
p. 212.*

## Problem 2: Bending and torsion to a von Mises stress: conveyor jackshaft (20 pts, ~12 min)

A small conveyor is driven by a gearmotor through a jackshaft. The motor turns
the jackshaft through a flexible coupling at its left end, which transmits
torque only. The shaft is solid, **d = 25 mm**, of AISI 1018 cold-drawn steel,
and runs in two pillow-block bearings, **A** and **B**, **150 mm** apart (model
them as simple supports). A roller-chain sprocket of **120 mm** pitch diameter
overhangs bearing B, with the chain line **50 mm** outboard of B. The tight
span of the chain leaves the sprocket straight down with a tension of
**F = 2.5 kN**; take the slack span's tension as zero. Treat the load as
static and neglect the weight of the shaft and the sprocket.

![Elevation of the jackshaft: a coupling from the gearmotor at the left end, pillow-block bearings A and B 150 mm apart, and a sprocket 50 mm outboard of B with the 2.5 kN chain pull acting straight down; shaft diameter 25 mm. An end view of the sprocket shows the 120 mm pitch diameter, the tight span leaving the right side of the sprocket straight down at 2.5 kN, and the slack span leaving the left side](figures/hw5-p2-jackshaft.png)

- **a.** Cut the shaft at bearing B and find the bending moment and the torque
   the section there carries. Say in one sentence why the 150 mm bearing
   spacing does not enter the bending moment at B.
- **b.** At the critical point of that section, compute the bending stress and
   the torsional shear stress, and sketch the stress element.
- **c.** Compute the von Mises stress from the stress components, and the
   factor of safety against yielding, $n = S_y/\sigma'$.
- **d.** Find the two nonzero principal stresses, $\sigma_A$ and $\sigma_B$,
   and check your $\sigma'$ with the principal-stress form. Then compare your
   $n$ with the first estimate Homework 3 used, $n = S_y/\sigma_A$: which is
   larger, by what percentage, and why?

*Source: in the style of the shaft with an overhung pulley worked in the
Lecture 14 presentation, carried to the von Mises stress of the Lecture 16
presentation; stresses per Shigley
[§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
p. 114 and
[§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4),
p. 126, and the plane-stress forms of
[§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
p. 263. Shafts and chain drives are §8 and §15 of the course
everyday-examples guide.*

## Problem 3: Adding a middle support: the closet rod, round 2 (20 pts, ~13 min)

The Homework 4 closet rod is back: the same steel tube (**25 mm** outer
diameter, **1.5 mm** wall, $I = 7.68 \times 10^{-9}\ \text{m}^4$), the same
**l = 1.2 m** span between end brackets that act as simple supports. In winter
the coats load it uniformly at **w = 100 N/m** (no garment bag this time). To
stop the sag, a third bracket, rigid and at exactly the height of the end
brackets, is added at **midspan**.

![Closet rod as a two-span continuous beam: end brackets A and C are simple supports 1.2 m apart, the new center bracket B is a support at midspan at the same height, giving two 0.6 m spans, and the coats load the rod uniformly at w = 100 N/m across the whole span; the tube cross-section is 25 mm outer diameter with a 1.5 mm wall](figures/hw5-p3-closet-rod.png)

- **a.** Count the unknown reactions and the equilibrium equations to show the
   center bracket makes the rod statically indeterminate to the first degree.
- **b.** Take the center-bracket force $R_B$ as the redundant reaction, release
   it, and use the two matching Table A-9 cases for the midspan deflection of a
   simply supported beam to solve for $R_B$.
- **c.** Find the end-bracket reactions and check that all three reactions sum
   to the total load. What fraction of the total does the center bracket
   carry?
- **d.** Compute the bending moment in the rod directly over the center
   bracket, state its sign (sagging or hogging), and compute the bending stress
   it causes. Compare that stress with the largest bending stress in the same
   rod under the same coats before the center bracket was added.

*Source: continues the Homework 4 Problem 2 closet rod; the two-span beam
solved by releasing its redundant reaction is the problem type of Shigley
[§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
p. 212.*

## Problem 4: A three-dimensional stress state to von Mises: shop-press cylinder (20 pts, ~10 min)

A finite element model of the hydraulic cylinder of a shop press, a
cold-drawn AISI 1018 steel tube with closed ends, runs at an oil pressure of
**20 MPa**. At a point on the bore (the inside surface of the tube) it reports
three principal stresses: **100 MPa** around the circumference (hoop),
**40 MPa** along the cylinder's axis, and **−20 MPa** in the radial direction,
where the oil presses on the bore.

![Cross-section of the cylinder barrel with oil at 20 MPa inside and a point marked on the bore, beside an enlarged stress element at that point: 100 MPa of hoop tension on two faces, 20 MPa of radial compression on the other two, the left one facing the oil, and 40 MPa axial tension out of the page](figures/hw5-p4-cylinder-bore.png)

- **a.** Rank the three principal stresses as $\sigma_1 \ge \sigma_2 \ge
   \sigma_3$ and sketch the stress element. Compute the von Mises stress with
   the general form in principal stresses, and the factor of safety against
   yielding, $n = S_y/\sigma'$.
- **b.** Split the state into its hydrostatic part, the average
   $\sigma_{av}$ of the three principal stresses, and its deviatoric part,
   what is left. Show that the deviatoric part alone gives the same
   $\sigma'$, and say in one sentence what that means for the part of the
   stress that acts equally on every face.
- **c.** A colleague treats the bore as a free surface in plane stress and
   drops the −20 MPa. Compute $\sigma'$ and $n$ their way. Is their $n$ on the
   safe or the unsafe side of yours, and by what percentage?

*Source: in the style of the three-dimensional principal-stress cases of
Shigley
[§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
pp. 261 to 262, and the hydrostatic split of the Lecture 16 presentation.*

## Problem 5: Propped treehouse joist (25 pts, ~15 min)

A treehouse floor joist is built rigidly into a trunk bracket (**fixed**
support, 1) and spans **l = 1.6 m** to a knee-post prop at its outer end
(support 2, a rigid simple support at the same height). An adult of weight
**F = 800 N** stands at **midspan**. Neglect the joist's own weight.
**Work this problem in the full structured template** (*Given / Find /
Sketch / Assumptions / Equations / Solve / Sanity check*).

![Treehouse floor joist as a propped cantilever: fixed into a tree-trunk bracket at the left end, support 1, spanning 1.6 m to a knee-post prop at the right end, support 2, with an 800 N person standing at midspan, 0.8 m from each end](figures/hw5-p5-treehouse-joist.png)

- **a.** Take the prop force $R_2$ as the redundant reaction and solve for it
   with a compatibility equation at the prop. With the prop released, the
   joist is a cantilever, and you need two tip deflections from Table A-9: the
   one caused by $F$ (the cantilever row with an intermediate load; you want
   the deflection at the free end, beyond the load, not under it) and the one
   caused by $R_2$ (the cantilever row with an end load).
- **b.** Find the wall reactions $R_1$ and $M_1$. Then draw the bending-moment
   diagram and give the moment at the wall and under the load. Which section
   governs the design of the joist and its bracket?
- **c.** Sanity check: verify that the reactions sum to $F$, and explain in one
   sentence why the prop carries less than half the person's weight.
- **d.** The Quebec Bridge fell during construction in 1907, killing 75
   workers. Its dead load had been underestimated by about 20 percent and was
   never recomputed, and a compression chord that carried the difference
   buckled. Put the same error into your joist: the person is 20 percent
   heavier than the 800 N you assumed.
   - **i.** Recompute $R_2$ and the wall moment $M_1$ at the true load, and
      give the percentage change in each.
   - **ii.** Say in one sentence whether the indeterminate joist *amplifies*
      the load error or passes it straight through, and what in your
      solution shows it.
   - **iii.** Suppose the trunk bracket had been sized to a factor of safety
      of **1.4** against the load you assumed. Compute the factor of safety it
      actually has at the true load. Every number in your answer to (i) is
      consistent with every other, so nothing inside the calculation flags the
      error: name one check, made outside the calculation, that would have
      caught it.

   *The Quebec Bridge comes back in Lecture 36, on Monday, November 30.*

*Source: in the style of the propped cantilevers of Shigley
[§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
p. 212, and the propped ruler of Lecture 15. Part (d) refers to the Quebec
Bridge collapse of 1907 (Royal Commission report, 1908).*

---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 5 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
