# Homework 4: Deflection

**Covers:** the lectures of the week it is due, September 28 to October 2:
beam deflection by integration and by superposition of the Shigley
[Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) cases (L11 and L12), and the three things Exam 1
asks of one part: its reactions, its governing stress point, and how far it
moves (L13). Problem 1 puts all three on one plank. This set builds your
ability to compute the stress in a part and how far it deflects, and to size
a part so that it does not deflect more than it should.

**Due:** Friday, October 2, at 5:00 pm.

**Exam 1 Part 1 is Thursday, October 8, in your regular lab slot in
EB 221.** Deflection by integration and superposition is on it, so this set
is exam preparation as well as homework: plan your week so it is finished
before you sit Part 1.

**Length:** 5 problems, **100 points**, targeted at **about one hour** of work.
The minutes beside each problem are
the pace the exams expect for a problem of that size, with the
course equation sheet
beside you.

**Format expectations (the standard homework rhythm):**

- Work **Problem 5 in the full BYU ME structured problem-solving template**:
  *Given / Find / Sketch / Assumptions / Equations / Solve / Sanity check*.
- For Problems 1 to 4 an abbreviated format is fine, but every problem must
  include at minimum: a **sketch, and a free-body diagram wherever there is a
  body to cut free**, the **governing equations named symbolically before
  numbers go in**, and a **boxed numerical answer with units**.
- Every row of the self-grading checklist asks for something this page asks
  for. If a row surprises you, the wording here is what is wrong, so say so.
- Self-grading: the solution guide opens on Canvas at 8:00 am on Monday,
  October 5, inside HW4: Self-Grade &
  Corrections,
  where you grade your own work against its checklists and enter your score by
  11:59 pm on Thursday, October 8. Corrections are optional: they earn back
  the same share of your missed points as you earned in the first place, so 70
  earns back up to 70% of the 30 you missed, up to 91, and 50 earns back up to
  50% of the 50 you missed, up to 75.

**Reference data:** carbon steel E = 207 GPa (Shigley, *Mechanical
Engineering Design*, Table A-5 in [Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4)). The two wooden parts state their own
moduli. You may use the beam-deflection formulas of Shigley
[Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) (p. 1047) anywhere a problem does not explicitly ask you
to derive the result. That table is on the formula sheet the exam provides.
As in Shigley and the lecture presentations, the deflection $y$ is positive
upward, so a sag is negative; a magnitude with its direction stated
("2.7 mm downward") is equally correct.

**Worked examples in Shigley for this set** (optional, and the closest thing the book has to a practice problem with an answer; each link opens the online reader at that section, and the section and page work in any copy):

- Problem 1, bending stress and deflection on one beam: [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 for $\sigma = Mc/I$, then [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 and the simply supported, center-load row of Table A-9 for the sag.
- Problem 2, superposition of tabulated cases: [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, worked Examples [4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]) to [4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]), pp. 187 to 189.
- Problem 3, deflection by integration: [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182, worked [Example 4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]), p. 184, which integrates the moment twice and fixes the constants from the supports.
- Problem 4, one table row read as a whole curve: the cantilever, end-load row of Table A-9 (case 1), which gives the whole curve $y(x)$ and not only $y_{\max}$, with [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 for what the row means.
- Problem 5, sizing from a deflection limit: [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, and the simply supported center-load and uniform-load rows of Table A-9 (cases 5 and 7); [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4), p. 180 for reading a stiffness requirement as a spring rate.

---

## Problem 1: Bending stress and deflection: trail footbridge plank (10 pts, ~8 min)

A wooden plank bridges a **2.0 m** creek crossing on a hiking trail (model
it as simply supported at its ends). An **800 N** hiker pauses at midspan.
The plank cross-section is **140 mm wide × 38 mm thick**, laid flat. The
plank is Douglas fir; take **E = 11 GPa** along the grain. Neglect the
plank's own weight.

![Footbridge plank on simple supports spanning 2.0 m with an 800 N downward load at midspan; the cross-section views show the plank laid flat, 140 mm wide by 38 mm thick, and the same section standing on edge](figures/hw4-p1-plank.png)

- **a.** Sketch the beam with its reactions, draw the shear and moment
   diagrams, and read the maximum bending moment off them (where is it?).
- **b.** Compute the maximum bending stress for the plank laid **flat**
   (bending about the axis parallel to the 140 mm side).
- **c.** Recompute for the same plank stood **on edge**, and report the ratio
   of the two stress magnitudes, flat over edge. Show the section property you
   used in each orientation. In one sentence: why are floor joists installed
   on edge? Argue from the section modulus, the second moment of area, the
   bending stress or the deflection, whichever you find clearest.
- **d.** Using the matching Table A-9 case, compute the midspan deflection
   for the plank laid flat and again on edge, and report the ratio, flat over
   edge. A footbridge that should not feel springy is held to a sag under
   **$L/360$** (the span divided by 360): does the flat plank pass? Then, in one sentence, say why the
   deflection ratio you found is the square of the stress ratio from (c).

*Source: original problem, in the style of the $\sigma = Mc/I$ examples of Shigley*
Mechanical Engineering Design *([§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114) and the simply supported
beam cases of Table A-9 ([§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182).*

## Problem 2: Superposition with tabulated cases: dorm closet rod (20 pts, ~10 min)

A closet rod is a steel tube, outer diameter **25 mm**, wall thickness
**1.5 mm**, resting in end brackets that act as simple supports with span
**L = 1.2 m**. Hanging clothes load it uniformly at **w = 60 N/m** across the
whole span, and a loaded garment bag hangs as a point load **F = 80 N** at
midspan.

![Closet rod as a simply supported beam: span 1.2 m between end brackets, uniform load w = 60 N/m across the whole span, point load F = 80 N at midspan; inset shows the tube cross-section with 25 mm outer diameter and 1.5 mm wall](figures/hw4-p2-closet-rod.png)

- **a.** Compute the area moment of inertia I of the tube cross-section.
- **b.** Using the two matching cases in Shigley Table A-9, compute the midspan
   deflection produced by each load acting alone, and superpose them for the
   total midspan sag.
- **c.** A common serviceability limit for visible sag is **$L/360$**. Does the
   rod pass? By how much?

*Source: original problem, in the style of the superposition examples of
Shigley Ch. 4 ([§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187) and the beam-deflection cases of Table A-9.*

## Problem 3: Deflection by integration: wall-mounted bike-rack arm (20 pts, ~12 min)

A wall-mounted bike-storage arm is a solid steel round bar of diameter
**d = 16 mm**, cantilevered **L = 300 mm** from its wall plate (fixed
support). The bike hangs from the tip as a point load **F = 200 N**. This
problem asks for the *derivation*, so do **not** quote Table A-9 until your
sanity check.

![Wall-mounted bike-rack arm as a cantilever: solid round bar of diameter 16 mm fixed in a wall plate at the left, extending 300 mm to a free tip that carries a 200 N downward load; the x-axis runs from the wall to the tip](figures/hw4-p3-rack-arm.png)

- **a.** Write the bending-moment function $M(x)$ for the arm ($x$ measured from
   the wall).
- **b.** Derive the deflection curve $y(x)$ by double integration of
   $EI\,d^2y/dx^2 = M(x)$, showing both integration constants and the boundary
   conditions that fix them. Report the symbolic tip deflection and tip
   slope.
- **c.** Compute the numerical tip deflection (mm) and tip slope (deg), and
   sanity-check the deflection against the matching Table A-9 case.

*Source: original problem; double-integration method per Shigley Ch. 4
([§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182) and the classic cantilever derivation found in Beer & Johnston,*
Mechanics of Materials*.*

## Problem 4: Reading a Table A-9 row as a curve: hanging-plant bracket (25 pts, ~15 min)

A hanging-plant bracket arm is a flat steel bar, **6 mm thick × 32 mm
deep** (the 32 mm dimension is vertical), cantilevered **L = 400 mm** from
its wall mount. The plant hangs from the tip: **P = 180 N**. You are planning
to add a second hook at **midspan** (x = 200 mm from the wall) and want to
know how much the bar has already dropped there under the tip load alone.

![Hanging-plant bracket as a cantilever flat bar: fixed in a wall mount at the left, 400 mm long with a 180 N plant load hanging at the tip; a planned second hook is marked at midspan, 200 mm from the wall; inset shows the 6 mm by 32 mm rectangular cross-section with the 32 mm dimension vertical](figures/hw4-p4-plant-bracket.png)

Work from **Table A-9** throughout. Take E = 207 GPa.

- **a.** Compute the second moment of area of the bar, then the tip
   deflection under the 180 N plant.
- **b.** The table row for this load case gives the whole deflection
   curve $y(x)$, not just the value at the end. Use it to find how far
   the bar has already dropped at midspan, where the second hook is
   planned.
- **c.** State the ratio of the two deflections as a fraction, and say
   in one sentence why it is not one half. Then say whether the midspan
   hook hangs lower or higher than a straight-line guess of half the tip
   deflection, and by how much in millimeters.

*Source: original problem; the deflection curve for a tip-loaded
cantilever is Shigley Table A-9, case 1 ([§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182).*

## Problem 5: Sizing from a deflection limit: pine bookshelf (25 pts, ~18 min)

A pine shelf spans **L = 900 mm** between two brackets and is **250 mm**
deep, front to back, which makes 250 mm the width $b$ of its cross-section.
Take **E = 9 GPa** along the grain and treat it as simply supported. The
thickness **h is what you are choosing**. Neglect the shelf's own weight.

It carries **22 kg of books spread evenly along its length**, plus a **6 kg
speaker at midspan**.

![Bookshelf as a simply supported beam: 900 mm span between a pin and a roller, 22 kg of books as a uniform load across the whole span, a 6 kg speaker as a point load at midspan, shelf 250 mm deep with the thickness h left to be chosen, pine with E = 9 GPa](figures/hw4-p5-bookshelf.png)

**Work this problem in the full structured template** (*Given / Find /
Sketch / Assumptions / Equations / Solve / Sanity check*).

- **a.** Write the total midspan deflection **symbolically as a function of
   h**, superposing the two load cases from Table A-9. Do not put numbers in
   yet. State the two conditions that have to hold before you are allowed to
   add the two cases.
- **b.** A shelf that should not *look* sagged is usually held to a
   deflection under **$L/360$**. Set your expression equal to that limit
   and solve for the **smallest thickness that passes**, then round up to
   the nearest whole millimeter.
- **c.** An 18 mm board is what the shop has in stock. Compute its actual
   deflection, say by how much it misses, and give the percentage of extra
   material your answer to (b) costs over it. Then, in one sentence: if the
   owner later doubles the books, does the thickness you chose still pass?
- **d.** The Hartford Civic Center roof came down under snow in 1978. During
   construction its measured deflections had run to roughly twice what the
   analysis predicted, and that was noticed, reported, and treated as normal.
   Put your own shelf in that position: the 18 mm board goes up, and it
   measures **twice** the deflection you computed in part (c).
   - **i.** Holding the geometry and the load fixed, back-solve the value of
      **E** that would explain the measurement.
   - **ii.** Pine along the grain runs about **8 to 14 GPa**. Say whether
      your answer to (i) lands in that range, and in one sentence, what that
      tells you about where the error is: in the material property, or in
      one of your other assumptions.
   - **iii.** Now check whether the shelf is in any danger. Compute the
      maximum bending stress in the 18 mm board and the factor of safety
      against fracture, taking the **modulus of rupture of this pine as
      60 MPa** (a supplied value for this problem). Then state in one
      sentence what the comparison between (ii) and (iii) says about a part
      that sags more than predicted.

   *We meet this case again in Lecture 37.*

*Source: original problem; simply supported deflection cases are Shigley
Table A-9, cases 5 and 7 ([§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182). Part (d) refers to the Hartford
Civic Center roof collapse of 1978 (Lev Zetlin Associates, *Report of the
Engineering Investigation*, 1978); everyday-hardware framing per the course
everyday-examples guide
(§2).*

---

## Problem-solving reference sheets

In general, homework and the checklists you self-grade against follow
the principles of the BYU structured problem-solving format (see links
below), though only one problem per homework (Problem 5 here) requires
the full SAFER template.

- Real-world problem solving, overview
- The SAFER method
- Worked example, problem solving with DSEC
