# L39: Trusting a finite element result

**Pre-class (required):** step through the
[L39 presentation](slides/l39-fea-credibility-pre-class.html){target=_blank} and read
Shigley [§19-1, p. 976][S19-1], [§19-4, p. 982][S19-4],
[§19-6, p. 985][S19-6] and [§19-7, p. 986][S19-7].

## What you already know

In the labs you have built finite element models in Ansys and set their
results beside a hand calculation: a chalk stick in torsion
([Lab 2](../week-02/lab-2.md)), a notched rod and a sharp inside corner
([Lab 5](../week-05/lab-5.md)), a shaft keyseat ([Lab 8](../week-08/lab-8.md))
and a column ([Lab 13](../week-13/lab-13.md)). You can find a bending stress
with $Mc/I$
([Shigley §3-10, p. 114][S3-10]), a cantilever's deflection from Table A-9
([Appendix A, p. 1047][TA-9]), and a peak stress as $K_t\sigma_0$ from the nominal stress $\sigma_0$
([§3-13, p. 136][S3-13]). This lecture is about when a finite element number
deserves the same trust as those.

## The idea: a contour plot carries no sign that it is wrong

A finite element program always returns an answer. Trust in it has to come
from checks outside the picture, of two kinds:

- **Verification** asks whether the equations were solved right. Does the
  answer stop changing as the mesh is refined? Do the reactions balance the
  loads? Does a hand calculation agree where it applies?
- **Validation** asks whether they were the right equations. Do the
  restraints, loads and material stand for the real part? Only a measurement
  of the real part can answer that.

The solver finds how far each node moves, from

$$
[K]\{u\} = \{F\}
$$

where $\{u\}$ holds the displacements of the nodes, $\{F\}$ the forces at the
nodes, and $[K]$ is the stiffness matrix assembled element by element
([§19-1, p. 976][S19-1]; the solution process is in §19-3, p. 979). Every
stress is computed afterwards from the slopes of the displacement field, one
derivative further from what was solved for. That is why stresses converge
more slowly than displacements, and why a stress is the first number to
distrust.

## Convergence: refine until the answer stops moving

Solve the same model on at least three meshes, each with smaller elements
where the result is read, and watch the result $f$ you will report. Each
lab states its stopping rule before it compares; this lecture uses
[Lab 5](../week-05/lab-5.md)'s, a change under 2 percent between two
successive meshes:

$$
\frac{|f_{i+1} - f_i|}{|f_{i+1}|} < 0.02
$$

where $f_i$ is the result on mesh $i$ and $f_{i+1}$ on the next, finer mesh
([§19-4, p. 982][S19-4]). The 2 percent is a stopping rule, not a proof that
the answer is exact; the hand check below is what catches a model that has
converged to the wrong thing.

## Where a result cannot converge

The sharp corner in Lab 5 never settled, however fine the mesh. That was the
result, not a failed solve: at a sharp inside corner, under a point load and
at a point restraint, the elastic stress is infinite in theory. Near a sharp
corner with the material
around it through 270 degrees, the stress grows as

$$
\sigma \propto r^{\lambda - 1}, \qquad \lambda = 0.544
$$

where $r$ is the distance from the corner (M. L. Williams, 1952, a result
outside Shigley). The finest element always sits closer to the corner, so
each halving of the element size multiplies the peak by about
$2^{0.456} = 1.37$, without end. The fix is in the model, not the probe: put
in the real fillet radius, which has a finite peak, or report a quantity that
converges, such as a deflection or the moment on a section, and apply $K_t$ by
hand ([§19-7, p. 986][S19-7]). A diverging peak does not mean the corner is
safe: local peaks are where fatigue cracks start.

## Checks from outside the model

Every hand method of the semester doubles as a check: reactions against
$\sum F = 0$ and $\sum M = 0$, $F/A$, $Mc/I$ and $Tr/J$ away from features,
$K_t\sigma_0$ at a fillet or hole, Table A-9 for a deflection, Euler
or Johnson for a buckling load. A hand check verifies. How the part is held
is a validation question, and it often matters more than the mesh
([§19-6, p. 985][S19-6]): a model held harder than the real part is too stiff.
The optional
[printed-bracket activity](../../activities/fea-validation-bracket-lab.md)
sets a hand calculation and a finite element model against a load test.

Every finite element result on this page was computed with CalculiX by
[ccx_l39.py](checks/ccx_l39.py), with eight-node plane-stress elements.

## Example 1: the hole in a storage-rack hanger strap

![CAD model of a steel hanger strap bolted to a ceiling joist at its top and to a shelf frame at its bottom, with a 10 mm hole at mid-length, pulled by F at each end](figures/l39-ex1-hanger-strap.png)

*Hanger strap between a joist and a shelf frame. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l39-ex1-hanger-strap.step)).*

![One quarter of the strap meshed with 256 elements, symmetry lines on the hole's centerlines and the tension on the far end, beside the stress concentration factor from six meshes settling at 2.436, with Heywood's formula at 2.42](figures/l39-plate-convergence.png)

*Course figure, [make_l39_figures.py](figures/make_l39_figures.py), from
CalculiX results.*

**Given.** A steel hanger strap of a garage storage rack is 40 mm wide and
5 mm thick, with a 10 mm hole drilled at mid-width for a cable tie, far from
the strap's ends. It carries 20 kN in tension. $E = 207$ GPa, $\nu = 0.30$.

**Find.** The peak stress at the hole, from a finite element model you can
show has converged.

**Solution.**

1. Model: plane stress, one quarter of the strap by symmetry (both
   centerlines through the hole are lines of symmetry), 60 mm from the hole
   center to the loaded end, where the gross-section stress
   $20\,000/(40 \times 5) = 100$ MPa is applied. The quantity to converge is
   $K_t = \sigma_{\max}/\sigma_0$, with
   $\sigma_0 = \dfrac{F}{(w - d)t} = \dfrac{20\,000}{(40 - 10)(5)} = 133.3\ \text{MPa}$
   on the net section, the definition used by the charts of Shigley
   Table A-15 ([Appendix A, p. 1060][TA-15]).
2. Six meshes, each halving the element size along the hole's edge:

    | Elements | $\sigma_{\max}$ (MPa) | $K_t$ | Change from the mesh before |
    |---|---|---|---|
    | 16 | 314.0 | 2.355 | |
    | 64 | 328.7 | 2.465 | 4.45 % |
    | 256 | 325.4 | 2.441 | 1.00 % |
    | 1024 | 324.9 | 2.437 | 0.17 % |
    | 4096 | 324.8 | 2.436 | 0.02 % |
    | 16 384 | 324.8 | 2.436 | under 0.01 % |

3. The 2 percent rule is first met at 256 elements, the third mesh.
4. Check by a second method: Heywood's formula for a central hole in a plate
   of finite width (a result outside Shigley),
   $K_t = 2 + (1 - d/w)^3 = 2 + (0.75)^3 = 2.42$, is 0.6 percent below the
   converged 2.436.
5. **Critical result: $K_t = 2.44$ and $\sigma_{\max} = 325$ MPa at the edge of
   the hole, on the net section.** Sanity check: the peak is about 3.2 times
   the 100 MPa gross stress, and an independent formula agrees within
   1 percent.

## Example 2: a shelf bracket with a sharp inside corner

![CAD model of an L-shaped steel shelf bracket against a wall: a back plate down the wall and an arm along its top, with the load F at the arm's end and the sharp inside corner where the arm leaves the plate](figures/l39-ex2-shelf-bracket.png)

*Shelf bracket against its wall. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l39-ex2-shelf-bracket.step)).*

![A steel L-shaped shelf bracket fixed on its back face with a load on the tip of its arm, colored by von Mises stress on two meshes: 117 elements of 4 mm, peak 217 MPa, and 29,952 elements of 0.25 mm, peak 689 MPa](figures/l39-bracket-contours.png)

*Course figure, [make_l39_figures.py](figures/make_l39_figures.py), from
CalculiX results.*

**Given.** A steel shelf bracket is 20 mm thick. Its back plate, against the
wall, is 12 mm wide and 72 mm tall; its arm runs along the top, 12 mm deep,
to 96 mm from the wall. The inside corner where the arm leaves the back plate
is sharp in the model. A 1000 N load acts down at the arm's end.
$E = 207$ GPa, $\nu = 0.30$. Model: plane stress, the whole back face fixed.

**Find.** Which of three results can be reported: the peak von Mises stress,
the tip deflection, and the bending stress in the arm 48 mm from the wall.

**Solution.**

1. Six meshes of square elements, 4 mm down to 0.125 mm (117 to 119 808
   elements).

    | Element size (mm) | Peak von Mises (MPa) | Tip deflection (mm) | $\sigma_x$, top fiber, 48 mm from the wall (MPa) |
    |---|---|---|---|
    | 4 | 217 | 0.4095 | 100.0 |
    | 2 | 268 | 0.4123 | 100.0 |
    | 1 | 368 | 0.4136 | 100.0 |
    | 0.5 | 503 | 0.4142 | 100.0 |
    | 0.25 | 689 | 0.4145 | 100.0 |
    | 0.125 | 942 | 0.4146 | 100.0 |

2. The peak sits at the sharp corner and never settles: from the 2 mm mesh
   on, each halving multiplies it by 1.37, the $2^{0.456} = 1.37$ of a
   270 degree corner. It is not a result.

    ![Two plots against the number of elements: the corner's peak von Mises stress climbing from 217 to 942 MPa, and the tip deflection settling from 0.4095 to 0.4146 mm](figures/l39-corner-convergence.png)

3. The tip deflection changes 0.31 percent from the 2 mm to the 1 mm mesh,
   under 2 percent on the third mesh: converged at 0.414 mm. The three finer
   meshes move it 0.25 percent more between them.
4. Hand check of the section stress, away from the corner:
   $\sigma = \dfrac{Mc}{I} = \dfrac{(1000)(96 - 48)(6)}{(20)(12)^3/12} = 100\ \text{MPa}$,
   against 100.0 MPa from the model.
5. Hand bounds on the deflection, from the cantilever of Table A-9,
   $y = Fl^3/(3EI)$ with $EI = (207\,000)(2880) = 5.96 \times 10^8\ \text{N·mm}^2$:
   0.33 mm with $l = 84$ mm from the corner, 0.49 mm with $l = 96$ mm from the
   wall. The model's 0.414 mm lies between, as it should: the back plate
   bends a little.
6. Validation question: is the bracket really held on its whole back face?
   Screwed across the top 12 mm only, with the bottom 4 mm bearing on the
   wall, the tip deflection on the 0.5 mm mesh is 0.444 mm, 7.3 percent more.
   One more refinement of the fully fixed model, to 0.25 mm, changes its tip
   deflection 0.07 percent: the restraint matters about 100 times more than
   the mesh. The bottom pushes on the wall
   with 339 N, so the bearing assumption holds.
7. **Critical result: report the tip deflection, 0.414 mm (0.444 mm if only
   screwed at the top), and the arm's bending stress, 100 MPa, checked by
   hand. The corner peak is not a result: model the real inside radius and
   converge again, or apply $K_t$ to the nominal stress there.**

## Check yourself

**1.** A model of a gusset shows a peak of 300 MPa at a sharp inside corner.
Halving the element size raises it to 410 MPa. What do you report?

??? note "Answer"
    No peak from this model. The ratio $410/300 = 1.37$ is the signature of a
    sharp 270 degree corner, where the elastic stress is infinite in theory;
    another halving would give about 560 MPa. Put the real fillet radius into
    the model and run the mesh study again, or report a quantity that
    converges, such as the force or moment through a section, and apply
    $K_t$ by hand.

**2.** In Example 1, would a looser rule, a 5 percent change, have stopped
the study sooner? How far off would its answer have been?

??? note "Answer"
    Yes, at the 64-element mesh, where the change was 4.45 percent. It would
    have reported $K_t = 2.465$, a peak of 328.7 MPa, which is
    1.2 percent above the converged 324.8 MPa. The 2 percent rule stopped at
    256 elements, 0.2 percent above it.

**3.** The real bracket of Example 2 is loaded to 1000 N in a test and its
tip moves 0.46 mm. The converged model says 0.414 mm. What is wrong, and
what do you change?

??? note "Answer"
    The model is verified (converged, and $Mc/I$ agrees) but not validated:
    the real bracket is 11 percent more flexible. A finer mesh cannot fix
    that. Look first at how the real part is held: screwed at the top only,
    the model gives 0.444 mm, and the screws and wall themselves give a
    little more. Change the restraint to match the test, then check the load
    and the modulus.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Stiffness equations, [§19-1, p. 976][S19-1] | $[K]\{u\} = \{F\}$ | what the solver computes: node displacements | linear elastic model |
| Convergence rule (course) | $\dfrac{\lvert f_{i+1} - f_i\rvert}{\lvert f_{i+1}\rvert} < 0.02$ | deciding a mesh study is done | at least three meshes, $f$ read at the same place |
| Sharp-corner field (Williams) | $\sigma \propto r^{\lambda - 1}$, $\lambda = 0.544$ | recognizing a peak that cannot converge | 270 degree inside corner, elastic |
| Net-section $K_t$ (Heywood) | $K_t = 2 + (1 - d/w)^3$ | checking a hole in a strap | central round hole, tension |
| Bending stress, [§3-10, p. 114][S3-10] | $\sigma = \dfrac{Mc}{I}$ | hand check away from features | linear elastic beam |
| Cantilever deflection, Table A-9 | $y = \dfrac{Fl^3}{3EI}$ | bounding a tip deflection | end load, fixed root |

Symbols: $[K]$ stiffness matrix, $\{u\}$ nodal displacements, $\{F\}$ nodal
forces, $f_i$ the reported result on mesh $i$, $r$ distance from the corner
(mm), $\lambda$ the corner's exponent, $K_t$ stress concentration factor on
the net section, $d$ hole diameter (mm), $w$ plate width (mm), $M$ bending
moment (N·mm), $c$ distance from the neutral axis (mm), $I$ second moment of
area (mm⁴), $F$ load (N), $l$ length (mm), $E$ modulus (MPa).

<!-- shigley-links -->
[S19-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/622[data-uuid-320ba27ce8ad4f548ad4022ed77f0b0d]!/4
[S19-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4
[S19-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]
[S19-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/634[data-uuid-6c5cc71416a145ef8c52a86aa96ad5ff]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
