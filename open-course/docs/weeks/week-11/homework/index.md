# Homework 10: Press Fits, Curved Beams, and Bolt Preload

**Note:** the P3 project milestone is due the same day as this set. See the
P3 note at the bottom of this page.

**Covers:** the lectures of the week it is due, November 9 to 13: press and
shrink fits, from interference to contact pressure, hub stress, press force
and holding torque (L29, Shigley
[§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4),
p. 144, and
[§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4),
p. 418), curved beams, the neutral-axis shift and the inner-fiber stress
in clamps and hooks (L30, Shigley
[§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
p. 146), and the torque that sets a bolt's preload (L31, Shigley
[§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4),
p. 461). This set builds your ability to analyze machine components for static
failure.

**Length:** 5 problems, **100 points**.

**Equations:** every relation this set needs is on the
course equation sheet,
in its sections for Lectures 29 to 30 (press fits and curved beams) and
Lectures 31, 33 and 34 (bolted joints and bolt patterns).

**Format expectations (the standard homework rhythm):**

- Work **Problem 4 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1, 2, 3 and 5 an abbreviated format is fine, but every
  problem must include at minimum: a **sketch, and a free-body diagram (FBD)
  wherever there is a body to cut free**, the **governing equations named
  symbolically before numbers go in**, and a **boxed numerical answer with
  units**.
- Every row of the self-grading checklist asks for something this page asks
  for. If a row surprises you, the wording here is what is wrong, so say so.
- Grading: your initial grade appears in Canvas
  Grades at 8:00 am on Monday, November 16, when the solution
  guide opens inside HW10: Self-Grade &
  Corrections.
  Grade your own work against its checklists there by 11:59 pm on
  Thursday, November 19 (required). Corrections are optional: they earn back the same
  share of your missed points as your initial grade, so 70 earns back up to 70%
  of the 30 you missed, up to 91, and 50 earns back up to 50% of the 50 you
  missed, up to 75.

**Reference data** (Shigley, *Mechanical Engineering Design*, the same values
used on the exams):

- Steel: $E = 207$ GPa (Table A-5).
- AISI 1018 hot-rolled steel: $S_y = 220$ MPa; AISI 1045 cold-drawn steel:
  $S_y = 530$ MPa
  ([Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074).
- Press fit, **both members the same material**, radial interference
  $\delta$, interface radius $R$, hub outside radius $r_o$, inner-member bore
  $r_i$
  ([Eq. (3-61)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4/2[data-uuid-d96d694eb3b94e938898c2c9e1a5bf2b]/24[data-uuid-8b96952fe402419395c29a5f362b00c0]),
  p. 144):
  $p = \dfrac{E\delta}{2R^3}\left[\dfrac{(r_o^2 - R^2)(R^2 - r_i^2)}{r_o^2 - r_i^2}\right]$,
  which for a **solid** inner member ($r_i = 0$) reduces to
  $p = \dfrac{E\delta\,(r_o^2 - R^2)}{2R\,r_o^2}$.
- Hub bore
  ([Eq. (3-63)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4/2[data-uuid-d96d694eb3b94e938898c2c9e1a5bf2b]/30[page145]/1:6[e%201%2C45]),
  p. 144): $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2}$ (tension) and
  $\sigma_r = -p$.
- Axial force to press the parts together or apart, and torque at which the
  fit slips, for friction coefficient $f$, fit length $l$ and $d = 2R$
  ([Eqs. (7-48) and (7-49)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4/2[data-uuid-97fe6a94af34488382d9bb4ed929ddd6]/60[data-uuid-82d200a1d1984f7a95786b61f027fe9f]/38[data-uuid-74e85813ac6e4d49ae1bd745f3bd0771]/1:90[ed%20%2Cwit]),
  p. 423): $F = \pi f p\,l\,d$ and $T = \dfrac{\pi}{2} f p\,l\,d^2$.
- Distortion energy for plane stress with principal stresses $\sigma_A$ and
  $\sigma_B$
  ([Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
  p. 263): $\sigma' = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2}$, and
  $n = S_y/\sigma'$.
- Curved beam in bending, radii measured from the center of curvature
  ([§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
  p. 146, and its Table 3-4): rectangular section
  $r_n = \dfrac{h}{\ln(r_o/r_i)}$; solid circular section of radius $c$
  $r_n = \dfrac{r_c + \sqrt{r_c^2 - c^2}}{2}$; eccentricity $e = r_c - r_n$;
  fiber stresses
  ([Eq. (3-69)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4/2[data-uuid-7e3bbc86931b4e06ac47fb36cf1bc603]/30[data-uuid-6b7c6d5b19ce4929935c2fcb4b17c299]/2[data-uuid-d198ac85873e4ac4ac4279abd53593d7]/2[data-uuid-0583a21101c94c228b256c597b85dd83]/2/2/4[data-uuid-c644bef1cbc347afa45ac1d10df465df]),
  p. 147) $\sigma_i = \dfrac{Mc_i}{Aer_i}$ and
  $\sigma_o = -\dfrac{Mc_o}{Aer_o}$, with $c_i = r_n - r_i$ and
  $c_o = r_o - r_n$. $M$ is the bending moment about the **centroidal** axis
  of the section, positive when it opens the curve. Add $F/A$ for a direct
  load $F$ on the section.
- Bolt of Problem 5: an M5 × 0.8 coarse thread has tensile-stress area
  $A_t = 14.2\ \text{mm}^2$ (Shigley Table 8-1,
  [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4),
  p. 434). Property class 8.8, the course value: proof strength
  $S_p = 600$ MPa. Shigley Table 8-11
  ([§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4),
  pp. 455 to 458) lists class 8.8 only in sizes M16 to M36; the lectures use
  the same value for smaller bolts, so use it here so everyone gets the same
  answers.
- Torque and preload,
  [Eq. (8-27)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4/2[data-uuid-3a72b81299074d3dbd3078dd0cbe01e6]/36[data-uuid-2ad926c3c24543b0a5b8c75205cc1072]/2[data-uuid-0151f84dcc754af195498f7fb6e5efe5]/2[data-uuid-a29a00d0309b4f59ac91a2abddea8619]/2/2/4[data-uuid-f897bc372d97443d80e77dd3e9f5a87f]),
  §8-8, p. 461: $T = K F_i d$, with $T$ the wrench torque, $K$ the torque
  coefficient and $d$ the nominal diameter. Proof load and the preload target,
  [Eqs. (8-31)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/52[data-uuid-e110f00245a6435da2def21973d75c10]/2[data-uuid-a16a90c38d2a49cb8d842e3ae3c5f5eb]/2[data-uuid-501dc3fe086e462fbddea235a3585885]/2/2/4[data-uuid-77ecc99c0bc24c97bb2678a845319cd6])
  and
  [(8-32)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/56[data-uuid-aee76a4edee94aecb53dd9678dfcecb6]/2[data-uuid-04a100d2b9bf4888bc839531da931e9c]/2[data-uuid-1315baca4b3d4a4cb970311f62b3cda6]/2/2/4[data-uuid-25415752b1894585be3986b87aa61b5c]),
  §8-9, p. 465: $F_p = A_t S_p$, and $F_i = 0.75 F_p$ for a joint that is
  taken apart again ($0.90 F_p$ for a permanent one).

**Worked examples in Shigley for this set** (optional; each link opens the
online reader at that section, and the section and page work in any copy):

- Problems 1 and 2:
  [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4),
  p. 144, for the pressure and the hub stress, then
  [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4),
  pp. 418 to 423, with worked Examples 7-7 and 7-8, for the force and torque.
- Problems 3 and 4:
  [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
  pp. 146 to 150, with worked Examples 3-19 and 3-20.
- Problem 5, torque and preload: Example 8-3 in
  [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4),
  from p. 461.

---

## Problem 1: Press-fit contact pressure: sprocket on a gearmotor shaft (10 pts)

A small steel chain sprocket is pressed onto the output shaft of a gearmotor,
with no key. The shaft is solid steel with nominal diameter $d = 10$ mm
($R = 5$ mm); the sprocket's hub is modeled as a cylinder with outside
diameter 30 mm ($r_o = 15$ mm) and length $l = 15$ mm. The drawing specifies a
**diametral** interference of 0.020 mm. Both parts are steel.

![Side section and end view of a sprocket hub pressed onto a solid 10 mm gearmotor shaft: the hub is 30 mm in outside diameter and 15 mm long, and the note gives a diametral interference of 0.020 mm](figures/hw10-p1-sprocket-hub.png)

- **a.** Sketch the fit in end view and state the **radial** interference
   $\delta$ you will use, showing the conversion from diametral to radial.
- **b.** Compute the contact pressure $p$ at the interface.
- **c.** In one sentence: before the chain goes on there is no external load
   on this joint, so where does this pressure physically come from?

*Source: original problem, in the style of the press-fit relations of Shigley
[§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4),
p. 144; context from §7 of the course
everyday-examples guide
(gears, pulleys and sprockets pressed onto a shaft) and the press-fit
demonstration of Lecture 29.*

<p><iframe style="width: 768px; height: 424px; max-width: 100%;" title="Animation for Problem 1: the sprocket pressed onto the gearmotor shaft, before and after" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (40 s, no sound): a gearmotor with a chain sprocket pressed onto its shaft with no key, the sprocket cut open with the shaft diameter, hub diameter and fit length labeled, then the shaft larger than the hub bore before pressing and the contact pressure p after, with the interference drawn far larger than scale. Drawn for this course with CadQuery and PyVista; the gearmotor is illustrative. Shigley [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4), p. 144.*

## Problem 2: Hub stress, press force and holding torque of the same fit (25 pts)

Continue with the sprocket fit of Problem 1 ($p$ from your answer there). The
hub is machined from **AISI 1045 cold-drawn steel** ($S_y = 530$ MPa). Take
the coefficient of friction at the interface as $f = 0.15$, the dry-steel
value of the Lecture 29 worked fit (steel on steel runs from 0.1 to 0.3
depending on finish and oil, so a holding check uses a low value). The
gearmotor's rated output torque is $T = 15$ N·m, and the shop's bench arbor
press is rated at 3 tonnes-force (29.4 kN).

- **a.** Compute the tangential (hoop) stress at the hub bore and state the
   radial stress there. Then compute two numbers and compare them: the
   screening ratio $S_y/\sigma_t$, which uses the tangential stress alone, and
   the distortion-energy (von Mises) factor of safety from the full principal
   set at the bore, $(\sigma_t, \sigma_r, \sigma_z)$ with $\sigma_z = 0$ for
   these free-ended parts. Say which of the two is the factor of safety
   against yielding, and by how much the other one is off.
- **b.** Compute the axial force needed to press the sprocket onto the shaft,
   in kN and in tonnes-force, and say whether the shop's arbor press can do
   the job.
- **c.** Compute the torque the fit can transmit before the sprocket slips on
   the shaft, and compare it with the rated 15 N·m. Then find the smallest
   diametral interference that still carries 15 N·m.
- **d.** The drawing's tolerances let the diametral interference fall
   anywhere from 0.010 mm to 0.030 mm. Check both ends of that range: the
   torque the loosest fit can carry, and the von Mises factor of safety at the
   hub bore for the tightest fit. Does every sprocket made to this drawing
   work? If not, say what you would change on the drawing.

*Source: original problem, continuation of Problem 1, in the style of the
interference-fit examples of Shigley
[§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4),
p. 418 (Examples 7-7 and 7-8).*

<p><iframe style="width: 768px; height: 424px; max-width: 100%;" title="Animation for Problem 2: the sprocket hub&#x27;s stress, the arbor press, the chain&#x27;s torque and the tolerance band" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (40 s, no sound): the same sprocket with its hub cut open and shaded by tangential stress, an arbor press pushing the sprocket on, the chain pulling so the fit carries torque, and the loosest and tightest fits the drawing allows. The shading shows where the stress is larger, not its value. Drawn for this course with CadQuery and PyVista; the gearmotor and the press are illustrative. Shigley [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4), p. 144, and [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4), p. 418.*

## Problem 3: Curved beam: C-clamp frame (25 pts)

A 100 mm C-clamp is tightened to a clamping force of $F = 2.0$ kN, so the
workpiece pushes the two jaws apart with 2.0 kN along the screw centerline.
The critical section A-A of the frame is at the back of the C, where the frame
is curved: inner radius $r_i = 10$ mm, outer radius $r_o = 30$ mm (so
$r_c = 20$ mm), with a rectangular cross-section $b = 8$ mm thick (out of the
plane) and $h = 20$ mm deep (radial direction). The screw centerline is
**40 mm from the inner surface** of the frame at that section. The frame is
machined from AISI 1045 cold-drawn steel ($S_y = 530$ MPa).

![C-clamp frame with the workpiece pushing the two jaws apart with 2.0 kN along the screw centerline, which is 40 mm from the inner surface of the curved section A-A at the back of the C; the section detail shows a rectangular cross-section 8 mm thick and 20 mm deep with inner radius 10 mm and outer radius 30 mm from the center of curvature](figures/hw10-p3-cclamp.png)

- **a.** Locate the neutral axis: compute $r_n$ and the eccentricity $e$ for
   the section.
- **b.** Draw a free-body diagram of the part of the frame on one side of
   section A-A, and find the bending moment $M$ at A-A about the section's
   centroidal axis. Then compute the total stress at the **inner fiber**
   (curved-beam bending plus the direct tension $F/A$, since the section
   carries the full 2.0 kN in tension as well as the moment), and the factor
   of safety against yielding there.
- **c.** Compute the total stress at the **outer fiber**.
- **d.** Compare the inner-fiber *bending* stress with what the straight-beam
   formula $\sigma = Mc/I$ predicts, and state the ratio. In one sentence: why
   does curvature concentrate stress at the inner fiber?

*Source: original problem, in the style of the curved-beam worked examples of
Shigley [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
p. 146 (Examples 3-19 and 3-20).*

<p><iframe style="width: 768px; height: 424px; max-width: 100%;" title="Animation for Problem 3: the C-clamp frame and its section A-A" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (40 s, no sound): a C-clamp tightened on a workpiece, the 2.0 kN forces pushing its jaws apart along the screw line, section A-A marked across the curved back of the frame, and the frame cut there to show the rectangular section with its inner and outer radii, width, depth and the 40 mm to the screw line. Drawn for this course with CadQuery and PyVista; the clamp is illustrative. Shigley [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4), p. 146.*

## Problem 4: Curved beam: playground swing S-hook (30 pts)

The chain of a playground swing hangs from a steel S-hook. The hook is bent
from round rod of diameter $d = 8$ mm ($c = 4$ mm) with a bend mean radius
$r_c = 12$ mm (so $r_i = 8$ mm, $r_o = 16$ mm). With an adult swinging hard,
the worst-case load on one hook is $F = 900$ N, acting along a line through
the center of curvature of the bend and tending to open the hook. The hook is
AISI 1018 hot-rolled steel ($S_y = 220$ MPa).
**Work this problem in the full structured template** (*Given / Find /
Sketch / Assumptions / Equations / Solve / Sanity check*).

![Playground swing S-hook bent from 8 mm round rod with a 12 mm mean bend radius, carrying a 900 N chain load along a line through the center of curvature of the lower bend; the section detail shows the solid circular rod cross-section with inner radius 8 mm and outer radius 16 mm at the bend](figures/hw10-p4-shook.png)

- **a.** Compute $r_n$ and $e$ for the circular section.
- **b.** Compute the maximum tensile stress in the hook (inner fiber of the
   bend, bending plus the direct tension, with $M = F r_c$).
- **c.** Compute the factor of safety against yielding and interpret it: what
   will this hook physically do in service? Connect your answer to a failure
   you may have seen on real playground or hammock hardware.
- **d.** Propose one concrete design change, justified with a number, that
   brings the factor of safety against yielding to 2 or more. A yield factor
   of 2 on an *open* hook still does not cover how this part fails in service:
   name two things the yield calculation leaves out, and say what kind of
   fitting the swing needs instead.

*Source: original problem, in the style of the curved-beam worked examples of
Shigley [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
p. 146 (Examples 3-19 and 3-20), with the solid circular section from its
table of curved-beam formulas, Table 3-4.*

<p><iframe style="width: 768px; height: 424px; max-width: 100%;" title="Animation for Problem 4: the playground swing&#x27;s S-hook and the section at its lower bend" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (40 s, no sound): a playground swing set and the S-hook its chain hangs from, the 900 N chain load along the line through the bend's center of curvature, and the rod's round section cut on that line, with the rod diameter and the inner, centroidal and outer radii marked and the inner and outer fibers named. Drawn for this course with CadQuery and PyVista; the swing is illustrative. Shigley [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4), p. 146, and its Table 3-4.*

## Problem 5: Torque and preload: bike stem bolt (10 pts)

The stem that clamps a bicycle's handlebar uses **M5 × 0.8** class 8.8 bolts
($A_t = 14.2\ \text{mm}^2$). The stem is labeled "**6 N·m max**." You torque
one bolt to exactly 6 N·m with a torque wrench. Take $K = 0.2$.

![Section through a bicycle stem's handlebar clamp: the faceplate and the stem body clamp the handlebar between them, and M5 × 0.8 class 8.8 bolts with a 5 mm diameter and a tensile-stress area of 14.2 square millimeters pass through the faceplate and thread into the stem body; one bolt is marked as torqued to T = 6 N·m with K = 0.2, the stem label's 6 N·m maximum](figures/hw10-p5-stem-bolt.png)

- **a.** Sketch the joint, then compute the preload $F_i$ the wrench produces.
- **b.** Compute the preload stress $\sigma_i = F_i/A_t$ and express it as a
   percentage of the proof strength. Is this a sensible preload level for a
   joint that is taken apart for service?
- **c.** A friend puts anti-seize on the threads, which drops $K$ to 0.15, and
   torques to the same 6 N·m. (Treat $K = 0.20$ dry and $K = 0.15$ with
   anti-seize as given for this problem.) Compute the new percentage of proof,
   explain in one sentence why the same torque is not the same preload, and
   say why a printed torque is valid only for the thread, washer, coating and
   lubrication condition the component manufacturer specifies.

*Source: original problem, in the style of the torque and preload examples of
Shigley [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4),
p. 461; the bike-stem example of the course
[everyday-examples guide, §9](../../../everyday-examples/#sec-9).*

<p><iframe style="width: 768px; height: 424px; max-width: 100%;" title="Animation for Problem 5: a bike stem&#x27;s faceplate bolt, torqued dry and with anti-seize" data-media-type="video" src="" loading="lazy" allowfullscreen="allowfullscreen" allow="fullscreen"></iframe></p>

*Animation (41 s, no sound): the front of a bicycle and its stem, the faceplate's four M5 bolts and its printed 6 N·m maximum, a torque wrench tightening one bolt, the bolt drawn as a free body in tension clamping the bar, and the two thread conditions side by side at the same torque, dry and with anti-seize. Drawn for this course with CadQuery and PyVista; the bicycle is illustrative. Shigley [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4), p. 461.*

## P3: Project: component analysis plan + hand calcs

Also due **Friday, November 13**: for your teardown-project component, the
idealization you've chosen (how you reduce the real part to an analyzable
model), the governing load case, your failure-mode hypothesis, and the
supporting hand calculations. See the project description in
`assessments/final-design-project.md`
and submit per the Canvas instructions for the P3 assignment.

## Instructor materials



---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 4 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
