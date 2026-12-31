# Homework 2: Torsion, Mohr's Circle, and Bending in a Shaft

**Covers:** axial and torsion stress, plane-stress transformation and Mohr's
circle (L2, Fri Sep 4); internal loads and shear and moment diagrams (L3,
Wed Sep 9); and the bending-stress formula from L5 (Mon Sep 14), applied
once. This set builds your ability to draw the free body and the shear-moment
diagrams of a real part; and compute the stresses in a part and its life under
static and fatigue loads.

**Length:** 5 problems, **100 points**, targeted at **about one hour** of work.
The minutes beside each problem are
the pace the exams expect for a problem of that size, with the equation
sheet beside you.

**Format expectations (the standard homework rhythm):**

- Work **Problem 5 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1 to 4 an abbreviated format is fine, but every problem must
  include at minimum: a **sketch, and a free-body diagram wherever there is a
  body to cut free**, the **governing equations named symbolically before
  numbers go in**, and a **boxed numerical answer with units**. Problem 2 is
  the case with no free body: there the sketch is the stress element, and the
  two rotated elements the problem asks for.
- Self-grading: the solution guide opens on Canvas at 8:00 am on Monday,
  September 21, inside HW2: Self-Grade &
  Corrections,
  where you grade your own work against its checklists and enter your score by
  5:00 pm on Wednesday, September 23. Corrections are optional: they earn back
  the same share of your missed points as you earned in the first place, so 70
  earns back up to 70% of the 30 you missed, up to 91, and 50 earns back up to
  50% of the 50 you missed, up to 75.

**Reference data:**

- AISI 1018 hot-rolled steel: $S_y = 220$ MPa (Shigley, *Mechanical
  Engineering Design*,
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074, same values used on the exams). Use it for Problems 3 and 4.
- Problem 5 gives its own numbers, rounded from the investigation report it
  is drawn from, so that everyone works to the same values.

**Equations:** every relation these problems need is on the
course equation sheet:
the torsion set for Problem 1, the plane-stress and Mohr's-circle set for
Problems 2 and 3, and the shear-moment and bending relations for Problem 4.
Print it and work with it beside you. The sign convention for Mohr's circle
is the one on the
Mohr's circle follow-up page:
a shear stress that turns the element clockwise is positive and plots above
the $\sigma$ axis. The shear and moment convention is on the
sign convention page:
an upward force at the left end starts $V$ positive, and positive $M$ sags the
beam.

**Worked examples in Shigley for this set** (optional, and the closest thing the book has to a practice problem with an answer; each link opens the online reader at that section, and the section and page work in any copy):

- Problem 1, torsion of solid and hollow round shafts: [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126, worked Examples [3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/44[data-uuid-31a656d430d0b4f66a7df5d03173cd67]/22[data-uuid-a8b5de3b60844c1eb02d0097191e2ab3]/2[data-uuid-eddb1e956aae4111afee7404cf1acf2f]/1:10[%203%E2%80%93%2C11]) to [3-15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/48[data-uuid-a1a7d99543424e8f898af26ba5c5d25d]/14[data-uuid-ec9053062e5f456f9205ce918a4642e2]/2[data-uuid-90258e82300e45f8b31a96d6d81cc9f1]/1:10[%203%E2%80%93%2C15]), pp. 129 to 135.
- Problems 2 and 3, plane stress and Mohr's circle: [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102, worked Examples [3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]) and [3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935]), pp. 104 to 107, and [Figure 3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/18[data-uuid-f28628dbc4004e53999e5711364693ef]/4/2[data-uuid-a32f37b29fa844fca38917ffb31c41e5]/4), p. 106, the Mohr's circle diagram. Problem 3 also uses [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112, for the axial stress.
- Problem 4, shear and moment diagrams, then bending stress: [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94, [Figure 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]) (the sign convention, p. 96), worked [Example 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/2[data-uuid-92dfef74510c4d139feeee92e362bb36]/1:9[e%203%2C%E2%80%933]), p. 99 (the same kind of shaft with the torque on, so its loads fall in two planes; the left half of [Figure 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/12/18[data-uuid-6e100dd8e5f3414baa3d33e0f394dd91]/4/2[data-uuid-2fde26634207458b82ef3d6976c488dd]/4), p. 99, is exactly the Problem 4 procedure, and the right half is the second plane, a later homework), then [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114, worked Examples [3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/42[data-uuid-bc96f85f165e4767aae599bcf7b98691]/2[data-uuid-84603d68c9354afaa27c4b5aa8fc0b39]/1:9[e%203%2C%E2%80%937]) and [3-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/44[data-uuid-4354706c12a7446a9202e2f9fef3caa5]/16[data-uuid-47e954709ee34be58e12560b34000c30]/2[data-uuid-82cf05c33c67470d99b5a5bae1c85b01]/1:9[e%203%2C%E2%80%938]), pp. 115 to 117, for $\sigma = Mc/I$.
- Problem 5, free-body diagrams and axial stress: [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4), p. 92, worked [Example 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/20[data-uuid-57f45d621e40499f94820d799839f12e]/2[data-uuid-7a9429a002504dea83e7d9395313c28a]/1:9[e%203%2C%E2%80%931]), p. 93, and [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112.

---

## Problem 1: Solid or hollow? The bottom-bracket spindle in torsion (15 pts, ~8 min)

In Lecture 2 an 800 N rider standing on a horizontal 170 mm crank put a
torque of **T = 136 N·m** into the solid 20 mm steel spindle that runs
through the bottom bracket, and the surface shear stress came out at 87 MPa.
Shimano sells its road cranks with a hollow spindle under the name
Hollowtech. Here is the reason. Compare two spindles carrying the same
torque:

- **(i)** a solid steel bar, **d = 20 mm**;
- **(ii)** a steel tube, outer diameter **25 mm**, inner diameter **21 mm**
  (a 2 mm wall).

![Two spindle cross-sections side by side, drawn to the same scale: a solid circle of diameter 20 mm, and a tube of outer diameter 25 mm and inner diameter 21 mm; both carry the torque T = 136 N·m about the spindle axis](figures/hw2-p1-spindle-sections.png)

- **a.** Compute the maximum shear stress in each spindle (symbolic setup
   first: $\tau_{\max} = Tr/J$, with $J$ for a solid and for a hollow round
   section).
- **b.** Compute the ratio of the tube's mass to the solid bar's mass. Both
   are the same steel and the same length, so this is the ratio of the
   cross-sectional areas.
- **c.** For the solid bar, what fraction of the torque is carried by the
   inner core, the material inside a diameter of 10 mm? In one sentence, use
   that number to explain why the tube, with its larger outside diameter,
   keeps nearly the same torsional capacity at 46 percent of the mass.

*Source: the hollow-shaft comparison of Shigley* Mechanical Engineering Design
*[§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4)
(Torsion, p. 126; the surface shear stress and the polar second moment of a
solid or hollow round section are Equations 3-37 and 3-38 on p. 127, the
second page of the section). The book's own version of this problem is
Problems
[3-73](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/122[data-uuid-ad8ce15ae520473292173efb7206950d]/2[data-uuid-8112039eafca4c0a966e3b3ea825b40f]/4/1:28[eel%2C%20sh])
and
[3-74](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/124[data-uuid-5ad2e96228444dccb99e14c4f2a91a30]/2[data-uuid-1f248534ca6c48a085634547933fc56c]/4/3:1[%2Cfor]),
p. 166, and
[3-75](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/126[data-uuid-3c716e743b8e4494937243fd36cec68d]/2[data-uuid-08e253e4e85f42bf930d83d65003b0a7]/4/1:31[ran%2Csmi]),
p. 167. The
[Closed Thin-Walled Tubes](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/46[data-uuid-a00a6001b2794674bf763d6529a1d90a]/2[data-uuid-ebc0e988ddcc4c2899a7fe8590489905]/1:20[d%20T%2Cube])
subsection later in §3-12, p. 132, is an approximation for thin walls; this
problem uses the exact $J$. The spindle numbers are Lecture 2's, and the
everyday-examples guide has the shafts
(§8).*

## Problem 2: Plane stress and Mohr's circle (20 pts, ~13 min)

A finite element model of a machined bracket, like the one you built in
Lab 1, reports the stress components at a point on its surface:

- $\sigma_x = 40$ MPa
- $\sigma_y = -20$ MPa
- $\tau_{xy} = 16$ MPa, acting on the $x$ face in the sense that turns the
  element **clockwise**, so the $x$-face point plots above the $\sigma$ axis
  (Shigley [§3-6, p. 106](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/12[data-uuid-bef9b2a4466b416390c07346dc980d75]/2[data-uuid-3732cbbf128a4c9682e899af332aae6b]/2[data-uuid-43c0ca97ae7b465e9fad08ce94f8fb3f]/2/3:31[%20%20%20%2C%20%20]); worked
  [Example 3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]), p. 104, states its shear the same way, "50 MPa cw",
  and plots it in [Figure 3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/6[data-uuid-156833dbc81d4af78938d1d9a754d48c]/4[data-uuid-d97b61b8e3344667a33aa1b414e258c8]/4/2[data-uuid-f5674c121c9f42d08c6fde5f411f6b1e]/4/1:16[in%20%2CMPa]), p. 107).

![Plane-stress element at a point on a bracket surface: 40 MPa tension on the x faces, 20 MPa compression on the y faces, and 16 MPa shear drawn on all four faces in the sense that turns the element clockwise on the x face](figures/hw2-p2-element.png)

- **a.** Draw the stress element with all components in their correct senses.
- **b.** Construct Mohr's circle: report the center $C$ and the radius $R$.
- **c.** Determine the principal stresses $\sigma_1$ and $\sigma_2$ and the
   extreme in-plane shear stress.
- **d.** Determine the angle from the $x$ axis to the $\sigma_1$ direction,
   state its sense, and sketch the principal element.
- **e.** State the orientation of the maximum-shear element relative to the
   principal element, and the normal stress that acts on each of its four
   faces. No sketch is required for this part.
- **f.** Ansys can list *Maximum Principal*, *Minimum Principal* and *Maximum
   Shear* at that same point. Write down the three numbers it should show.
   (Plane stress: the third principal stress is zero.)

*Source: the stress state of Shigley Problem
[3-15(a)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/18[data-uuid-c540ed6cb6aa42c5910bfa7a9a3a6168]/2[data-uuid-a95ac0780d864256b0c3afc1a56b2709]/4/1:30[s%20s%2Ctat]),
p. 156, converted to SI units and doubled; the same drill as worked Examples
[3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934])
and
[3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935])
in
[§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4),
pp. 104 to 107.*

## Problem 3: Bench-vise screw: axial tension plus torsion (20 pts, ~12 min)

When you tighten a bench vise, the screw between the handle end and the nut
in the fixed jaw carries the clamping force as **axial tension** and the
handle torque as **torsion**, at the same time. Treat the screw as a solid
round bar of diameter **d = 16 mm** (its minor diameter, the material left
after the thread is cut) carrying **P = 8.0 kN** of tension and **T = 24 N·m**
of torque. Assume the full handle torque is carried by that length of screw.

![Bench vise in section: the fixed jaw with the nut, the movable jaw, and the screw between them, with the handle at the left end; the screw carries the clamping force P = 8.0 kN as tension and the handle torque T = 24 N·m; the screw diameter is d = 16 mm](figures/hw2-p3-vise.png)

- **a.** Compute the axial normal stress $\sigma$ and the torsional shear
   stress $\tau$ at the surface of the screw (symbolic setup first).
- **b.** Sketch the stress element at a point on the screw surface, with the
   $x$ direction along the screw axis.
- **c.** Use Mohr's circle to find the principal stresses $\sigma_1$ and
   $\sigma_2$ and the extreme in-plane shear stress.
- **d.** Compute a first-estimate factor of safety $n = S_y/\sigma_1$ using
   AISI 1018 steel, and state in one sentence why it is only a first estimate
   (the failure criteria for combined stress states come later in the course).

*Source: original problem, in the style of the combined axial and torsion
examples of Shigley Ch. 3
([§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4)
and
[§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4)).
The vise screw is a power screw, which Shigley treats properly in Chapter 8;
this problem uses only the body stresses.*

## Problem 4: A shaft between two bearings, with an overhung pulley (25 pts, ~17 min)

A steel shaft is carried by two bearings, **A** at $x = 0$ and **B** at
$x = 300$ mm; model them as simple supports. A gear at $x = 150$ mm pushes
down on the shaft with a radial force of **3.0 kN** (radial: the force
points straight at the shaft's axis, so it produces no torque). A belt
pulley overhangs the second bearing at **C**, $x = 400$ mm, and the belt
pull is **1.8 kN** downward, in the same plane as the gear force.

Take the shaft at rest, the instant before it starts turning. The gears are
meshed and the belt has been tensioned, but nothing is transmitting torque
yet, so both loads are plain forces in one vertical plane and the shaft is a
beam. Neglect its own weight. Once the shaft is driving, each gear-tooth
force gains a tangential component at right angles to the radial one, the
shaft carries torque as well, and the diagrams have to be drawn in two
planes. That version is a later homework.

![Shaft on two bearings A and B, 300 mm apart, with a gear at 150 mm from A applying 3.0 kN downward and a pulley overhung 100 mm past B applying 1.8 kN downward; the shaft diameter is d = 25 mm](figures/hw2-p4-shaft.png)

Text schematic (same geometry):

```text
                 3.0 kN                         1.8 kN
                   v                              v
A                  G                    B         C
^==================+====================^=========o
|<---- 150 mm ---->|<----- 150 mm ----->|< 100 mm >|
```

A and B are the bearings, G is the gear, and C is the pulley on the
overhang. The three spans are drawn to scale.

- **a.** Draw the free-body diagram of the shaft and solve for the two
   bearing reactions.
- **b.** Draw the shear diagram $V(x)$ and the bending-moment diagram
   $M(x)$, labeling the values at the gear, at B, and at C. Check that the
   moment closes to zero at the free end.
- **c.** Report the largest bending moment and where along the shaft it acts.
   Say which surface of the shaft, top or bottom, is in tension there, and
   which is in tension at the gear.
- **d.** The shaft diameter is **d = 25 mm**. Compute the maximum bending
   stress ($\sigma = Mc/I$, with $I = \pi d^4/64$).
- **e.** Compute a first-estimate factor of safety against yielding for AISI
   1018 steel, and say in one sentence what this check leaves out.

*Source: the problem type is Shigley Problems
[3-36 to 3-39](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/60[data-uuid-c8c14518c07c4b938226113f13f2e88a]/2[data-uuid-ec5368806e0b483fa56e474fff547c1c]/4/1:30[%20th%2Ce%20f]),
p. 159 (for an illustrated beam, find where the bending stress from $M$ and
the shear stress from $V$ are largest; the diagrams are the way in), and the
bending stress itself is
[§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
p. 114. Worked
[Example 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/2[data-uuid-92dfef74510c4d139feeee92e362bb36]/1:9[e%203%2C%E2%80%933])
([§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4),
p. 99) is this kind of shaft with the torque on: two gears between the
bearings, each tooth force split into a tangential and a radial component,
one pair of shear and moment diagrams per plane in
[Figure 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/12/18[data-uuid-6e100dd8e5f3414baa3d33e0f394dd91]/4/2[data-uuid-2fde26634207458b82ef3d6976c488dd]/4),
p. 99, and the two moments at each gear added as vectors. Read it to see what
the torque adds; Problem 4 stops before that. Everyday-examples guide
(§8, shafts):
a motor shaft with an overhung pulley is in most of the products you will
take apart.*

## Problem 5: The Hyatt Regency walkway connection (20 pts, ~12 min)

Lecture 3 opened with Kansas City, July 17, 1981: two hotel walkways fell
during a dance, and a free-body diagram of one connection would have caught
the reason. Work it here. **Work this problem in the full structured
template** (*Given / Find / Sketch / Assumptions / Equations / Solve / Sanity
check*).

The fourth-floor walkway hung from the roof on steel rods, and the
second-floor walkway hung below it. **As designed**, each rod was continuous:
one rod ran from the roof, through the fourth-floor box beam (which sat on a
nut threaded onto the rod), and on down to the second-floor box beam.
**As built**, each rod became two: the upper rod ended at the fourth-floor box
beam, and a second rod hung from that same beam, offset 100 mm, down to the
second floor.

![Two hanger arrangements side by side: as designed, one continuous rod from the roof passing through the fourth-floor box beam on a nut and down to the second-floor box beam; as built, an upper rod ending at the fourth-floor box beam on a nut, and a second rod offset 100 mm hanging from that beam down to the second-floor beam; each walkway delivers W to its hanger](figures/hw2-p5-hyatt.png)

Use these values, rounded from the National Bureau of Standards
investigation, so that everyone works to the same numbers:

- $W = 90$ kN, the design load (dead load plus the code live load) that each
  walkway delivered to one of its hangers (the report's 20.3 kip).
- rod diameter 32 mm, rod steel $S_y = 250$ MPa. Treat the rod as a plain
  32 mm bar; the real rod was threaded, which reduces the area, and threads
  come in Chapter 8.
- ultimate capacity of the box-beam-to-nut connection: about 83 kN for the
  as-built detail (the report's mean estimate for the six fourth-floor
  connections), and about 91 kN for the original continuous-rod detail.
- For the force balance, treat both rods at the fourth-floor beam as acting
  along the same vertical line. The 100 mm offset also puts a moment on the
  beam, which made the real connection worse still; ignore it here.

- **a.** Draw the free-body diagram of the fourth-floor box beam in each
   design, and find the force the nut delivers to the beam in each.
- **b.** Find the tension in the upper rod (the length above the fourth
   floor) in each design, and compute its axial stress.
- **c.** Compute the demand-to-capacity ratio of the fourth-floor connection
   in each design: the force from part (a) divided by that design's
   capacity.
- **d.** In one sentence: what changed between the two designs, and what did
   not.

*Source: the Hyatt Regency walkway collapse of 1981, the case study that
opened Lecture 3. Numbers are rounded from Marshall et al., "Investigation of
the Kansas City Hyatt Regency Walkways Collapse", NBS Building Science
Series 143, 1982. The free bodies are Shigley
[§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4),
p. 92, and worked
[Example 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/20[data-uuid-57f45d621e40499f94820d799839f12e]/2[data-uuid-7a9429a002504dea83e7d9395313c28a]/1:9[e%203%2C%E2%80%931]),
p. 93; the rod stress is
[§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4),
p. 112.*

---

## Also due Friday, Sep 18: project milestone P1

Completed product-selection criteria sheet + selection-justification memo. See the teardown project description. The own-time teardown window runs Sep 18-23; plan your team's disassembly session now.

---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 5 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
