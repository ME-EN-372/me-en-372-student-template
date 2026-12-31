# L1: Course introduction, and the factor of safety

**Before class (required):** read Shigley [§1-9, p. 13][S1-9], stress and
strength; [§1-10, p. 15][S1-10], uncertainty; and [§1-11, p. 15][S1-11],
design factor and factor of safety. The L1 presentation is not part of the
open copy; this page covers the same material.

## What you already know

From statics and mechanics of materials you can find the loads on a part and
the stress at a point inside it, for example $\sigma = F/A$ in a bar pulled
along its axis ([§3-9, p. 112][S3-9]). This course is about the decision that
comes after that: **is the part good enough, and how do you know?**

Answering it takes more than one stress. A part that never yields can still
break after two million cycles (fatigue). A part that is strong enough can
bend too far to work (stiffness). A slender column collapses well below the
load its yield strength predicts (buckling). And bolts, shafts, gears, springs
and bearings each fail in their own way. The course works through those, one
chapter of Shigley at a time.

## The idea: compare strength with stress, with a margin for what you do not know

**Stress** is what the loads do to the part. **Strength** is a property of
the material, or of the whole part, at which it stops doing its job: the
yield strength $S_y$ if permanent bending ruins it, the ultimate strength if
only breaking does. A designer compares the two at the **critical section**,
the place where the stress is largest compared with the strength there. A
part fails at its weakest section, and a machine at its weakest part.

Neither number is known exactly ([§1-10, p. 15][S1-10]). The load may be
larger than planned (a jerk, an impact, a user who stands on it). The
strength of the piece you buy scatters around the handbook value. And the
model that turns load into stress leaves things out (a hole, a fillet, a
slightly bent bar). The margin between strength and stress pays for those
unknowns.

Shigley names the margin twice ([§1-11, p. 15][S1-11]):

- the **design factor** $n_d$ is chosen *before* sizing, from what is
  uncertain and what a failure would cost;
- the **factor of safety** $n$ is computed *after* the part is sized and
  rounded to a size you can buy. A good design has $n \ge n_d$.

## The equations

Load-based factor of safety, for any failure that has a load at which the
part stops working:

$$
n = \frac{F_{\text{loss}}}{F}
$$

Stress-based factor of safety:

$$
n = \frac{S}{\sigma}
$$

Sizing with a design factor, for a bar in tension or compression:

$$
A \ge \frac{n_d\, F}{S_y}
$$

Here $F$ is the largest load the part must carry (N), $F_{\text{loss}}$ the
load at which it stops working (N), $S$ the strength for the failure being
checked (MPa), $\sigma$ the largest stress at the critical section (MPa),
$A$ the area of that section (mm²) and $S_y$ the yield strength (MPa). The
[notation page](../../course/notation.md) lists every symbol.

**When they apply.** The two forms of $n$ agree only when the stress is
proportional to the load. When it is not (buckling, contact between curved
surfaces), use the load form. The sizing inequality is the stress form with
$\sigma = F/A$, so it holds for a straight bar loaded along its axis, away
from the ends; L2 and Week 3 add torsion, bending and the effect of holes.

**How the course writes a solution.** Homework and exams use one format:
Given, Find, Sketch, Assumptions, Equations, Solve, and a Sanity check done a
second way. Example 2 below is written in it.

## Example 1: a winch strap on a boat trailer

![CAD model of the front of a boat trailer on a slope: a winch on a post at the front, its strap running down to the bow eye of a boat that rests on two sloping bunks](figures/l1-ex1-winch.png)

*The bow of a boat on its trailer, with the bunks sloping 10 degrees and the
winch strap hooked to the bow eye. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l1-ex1-winch.step)).*

**Given.** A 900 kg boat is winched up a trailer whose bunks slope 10 degrees
on the launch ramp. A load cell in the strap reads a steady pull of
$F = 2.4$ kN while the boat slides on the wet bunks. The strap's tag gives a
minimum breaking strength of 16 kN. If the operator keeps cranking while the
strap hangs slack, the strap snaps tight and the full pull comes on at once.
The owner wants $n_d = 4$ on the largest load the strap will see.

**Assumption.** The peak force when the strap snaps tight is twice the steady
pull: an elastic member loaded suddenly stretches twice as far as under the
same load applied slowly ([§4-17, p. 229][S4-17], shock and impact). A drum
turning fast, or a boat that has rolled back and must be stopped, makes the
peak larger; a load cell that records peaks would settle it.

**Find.** The factor of safety of the strap for the steady pull and for the
peak, and whether the strap meets the design factor.

**Solution.**

1. The strap stops working when it breaks, at $F_{\text{loss}} = 16$ kN, so
   use the load form.
2. Steady pull: $n = \dfrac{F_{\text{loss}}}{F} = \dfrac{16\ \text{kN}}{2.4\ \text{kN}} = 6.7$.
3. Peak force when the strap snaps tight: $F_{\text{peak}} = 2(2.4\ \text{kN}) = 4.8\ \text{kN}$, and
   $n = \dfrac{16\ \text{kN}}{4.8\ \text{kN}} = 3.3$, or less if the boat has
   rolled back and the strap must stop it.
4. The design factor applies to the largest load, so the strap fails the
   requirement: $3.3 < 4$. It needs a breaking strength of at least
   $n_d F_{\text{peak}} = 4(4.8\ \text{kN}) = 19.2$ kN, or an operator who takes
   up the slack slowly before pulling.
5. **Sanity check.** The weight's component along the bunks is
   $mg\sin 10^\circ = (900\ \text{kg})(9.81\ \text{m/s}^2)(0.174) = 1.53\ \text{kN}$,
   where $m$ is the boat's mass and $g$ the acceleration of gravity.
   Friction on wet bunks, with a friction coefficient $f$ near 0.1, adds
   $f\,mg\cos 10^\circ = (0.1)(900\ \text{kg})(9.81\ \text{m/s}^2)(0.985) = 0.87\ \text{kN}$.
   Together that is 2.40 kN, which matches the load cell.

**The critical result:** the same strap has a factor of safety of 6.7 on the
steady pull and at most 3.3 when it snaps tight. Most of the work is
deciding what the largest load really is; the design factor is then applied
to that load.

## Example 2: sizing the post of a jack stand

![CAD model of a pin-type jack stand: a red three-legged base with a vertical base tube, a gray post with a row of cross holes standing in it, a pin through one hole resting on the base tube, and a V-shaped saddle on top](figures/l1-ex2-jackstand.png)

*A pin-type jack stand. The pin through one hole of the post rests on the
base tube; the car's load comes down through the saddle. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l1-ex2-jackstand.step)).*

**Given.** Each stand of a pair rated at 3 metric tons must carry half of
that, 1500 kg, so $F = (1500\ \text{kg})(9.81\ \text{m/s}^2) = 14.7$ kN. The
post is a round tube of cold-drawn AISI 1018 steel, $S_y = 370$ MPa
([Table A-20, p. 1074][TA-20]), with outside diameter $D = 38.0$ mm and
cross holes of diameter $d_h = 13.0$ mm for the pin. Tube walls of
thickness $t$ come in 1.6, 2.0, 2.5 and 3.0 mm.

**Find.** The thinnest wall that gives $n_d = 4$ against yielding, and the
factor of safety of the post with that wall.

**Sketch.**

![Side view of the post with four holes, the pin through the lowest, the load F at the top, and a section line A-A through an empty hole above the pin; beside it, section A-A: the tube wall of thickness t with the two 13 mm hole cuts removed](figures/l1-ex2-net-section.png)

*The post and its critical section A-A. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- The load is static and acts along the post's axis, through the saddle.
- The critical section is A-A, through an empty hole above the pin: the post
  carries the whole load there, on the least material. Below the pin the
  post carries nothing.
- Each hole removes a rectangle $d_h$ by $t$ from each wall it cuts, $2\,d_h\,t$
  in all. The curved wall makes the true cut about 2 percent larger, which
  changes $n$ only in the second decimal.
- The stress is uniform over the net section. The peak at the edge of the
  hole is higher; [L7](../week-03/l7-stress-concentrations.md) explains why
  the average is the check for a ductile part under a steady load.
- The post is short and stocky, so it does not buckle
  ([§4-15, p. 226][S4-15], short compression members).
- $n_d = 4$ covers a car that rocks on the stand, ground that is not level,
  a wall thinner than nominal, and steel weaker than the handbook value.

**Equations.**

$$
A_{\text{net}} = \frac{\pi}{4}\left(D^2 - (D - 2t)^2\right) - 2\,d_h\,t
$$

$$
A_{\text{net}} \ge \frac{n_d\, F}{S_y}
$$

$$
n = \frac{S_y\, A_{\text{net}}}{F}
$$

Here $D$ is the outside diameter, $t$ the wall thickness, $d_h$ the hole
diameter and $A_{\text{net}}$ the area left at section A-A. Each hole is
taken out as a flat strip $d_h$ wide and $t$ thick.

**Solve.**

1. Required area: $A_{\text{net}} \ge \dfrac{4(14\,715\ \text{N})}{370\ \text{MPa}} = 159.1\ \text{mm}^2$.
2. With $t = 1.6$ mm: $A_{\text{net}} = \dfrac{\pi}{4}(38.0^2 - 34.8^2) - 2(13.0)(1.6) = 183.0 - 41.6 = 141.4\ \text{mm}^2$,
   less than 159.1 mm²: too thin.
3. With $t = 2.0$ mm: $A_{\text{net}} = \dfrac{\pi}{4}(38.0^2 - 34.0^2) - 2(13.0)(2.0) = 226.2 - 52.0 = 174.2\ \text{mm}^2$,
   enough.
4. Factor of safety: $n = \dfrac{(370\ \text{MPa})(174.2\ \text{mm}^2)}{14\,715\ \text{N}} = 4.38$.

**Sanity check.** A second way:
$n = n_d \times \dfrac{174.2}{159.1} = 4 \times 1.095 = 4.38$. The net-section
stress is $14\,715/174.2 = 84.5$ MPa against $65.1$ MPa on the full tube: the
holes raise the average stress by the area ratio, 1.30.

**The critical result:** a 2.0 mm wall, $n = 4.38$, with the critical section
through an empty hole above the pin. The pin itself (in double shear) and the
welds at the base are the next sections to check; their failure modes come
later in the course.

## The design project

A **machine element** is a standard part that turns up in machine after
machine, such as a gear, a bearing, a bolt, a spring or a shaft. The
semester's design project starts from one: your team takes a used product
apart, picks one machine element in it, and analyzes that component. The
brief, the deliverables and the rubric are on one page,
[Design project](../../project/index.md), starting with
[P1, product selection](../../project/p1-product-selection.md).

<img src="../../project/figures/teardown-example-elements-labeled.png" alt="Inside a cordless drill, labeled: the spur pinion (the small gear on top), the deep-groove ball bearing below it, and the press fit where the bearing's inner race grips the shaft" width="420" style="max-width:100%;height:auto;">

*Three machine elements inside a cordless drill: a spur pinion, a deep-groove
ball bearing, and the press fit holding them on the shaft. Photo: Daniel
Garcia, [Gear from cordless drill](https://commons.wikimedia.org/wiki/File:Gear_from_cordless_drill_(49325577397).jpg),
CC BY-SA 2.0, Wikimedia Commons; labels by the course.*

## In class: chalk, pulled and twisted

In class we will pull one piece of chalk apart and twist another until it
breaks. Before then, predict what each broken surface will look like and why.
The same demonstration is recorded in
[Breaking chalk under tension and torsion](https://youtu.be/6IcgO29wcUk)
(BYU Machine Design), and the
[L2 presentation](slides/l2-stress-review-pre-class.html) explains both
surfaces with Mohr's circle.

## Check yourself

**1.** A bracket has $n = 1.8$ against yielding, computed with the handbook
value of $S_y$ and the design load. Name two reasons the real margin could be
smaller.

??? note "Answer"
    Any two of: the real load is larger (an impact, a jerk, misuse); the
    steel in this bracket is weaker than the handbook value, which is a
    typical or minimum figure with scatter around it; the stress model leaves
    something out, such as a hole or fillet that raises the local stress, or
    bending from a load that is slightly off-center; corrosion or wear has
    thinned the part.

**2.** In Example 2, the stand is redesigned for a pair rated at 6 metric tons, with the
same 38.0 mm tube, the same holes and $n_d = 4$. Which wall from the list
works?

??? note "Answer"
    None. The load doubles to 29.4 kN, so the net section needs
    $4(29\,430)/370 = 318.2$ mm². The thickest wall, 3.0 mm, leaves
    $\dfrac{\pi}{4}(38.0^2 - 32.0^2) - 2(13.0)(3.0) = 251.9$ mm². A larger
    tube is needed, which is why heavier stands have fatter posts.

**3.** In Example 1, why is the design factor applied to the peak force and
not to the steady pull that was measured?

??? note "Answer"
    The design factor covers what is *not* known about the load, the
    strength and the model. A peak that you can predict (the strap snapping
    tight after it went slack) is part of the load, not an unknown, so it
    goes into $F$ first. Applying $n_d$ to the steady pull would spend most of
    the margin on a load you already knew about.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Factor of safety, load form | $n = \dfrac{F_{\text{loss}}}{F}$ | the margin of a part whose failure load is known, such as a rated strap or a column | always; the safest form when stress is not proportional to load |
| Factor of safety, stress form | $n = \dfrac{S}{\sigma}$ | the margin at the critical section | the stress is proportional to the load |
| Axial stress | $\sigma = \dfrac{F}{A}$ | the stress in a bar loaded along its axis | away from ends, holes and shoulders; the load passes through the centroid |
| Sizing with a design factor | $A \ge \dfrac{n_d\, F}{S_y}$ | the smallest section that keeps $n \ge n_d$ against yielding | a bar in tension or compression that does not buckle |

Symbols: $F$ load (N), $F_{\text{loss}}$ load at which the part stops
working (N), $S$ strength (MPa), $S_y$ yield strength (MPa), $\sigma$ normal
stress (MPa), $A$ area (mm²), $n$ factor of safety, $n_d$ design factor.
Shigley [§1-11, p. 15][S1-11] defines both factors.

<!-- shigley-links -->
[S1-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/50[data-uuid-46eae53edf9c4be2a342176ba1495bab]!/4
[S1-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/52[data-uuid-aefbedd7724d4af6bf21436d467f1ff3]!/4/2[data-uuid-8f645dc9468743e5af2cb08a379aaacd]/8[data-uuid-b60b8505961042ca8ec652bd0a293f75]/12[data-uuid-cd489263ec754c2a8b22331137d2868e]/2[data-uuid-700b40426034497dbfdb32ce00568d81]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S4-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/194[data-uuid-c10fccc87b4b41b69b21bd6ffed3af82]!/4
[S4-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/198[data-uuid-0dd033ce83e84b1ca4af316b085881a8]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
