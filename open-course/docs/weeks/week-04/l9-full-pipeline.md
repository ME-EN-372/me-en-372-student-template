# L9: Combined loading II: from the machine's loads to the critical point

**Pre-class (required):** step through the
[L9 presentation](slides/l9-combined-loading-worked-pre-class.html){target=_blank}
and reread Shigley [§3-12, p. 126][S3-12] on torque and power. Optional:
[§13-14, p. 727][S13-14], the forces at a spur-gear mesh.

## What you already know

Lecture 8 found the critical point on a section once the internal loads were
known: the outer fiber, where bending adds to torsion, against the neutral
axis, where transverse shear adds to torsion, with all three principal
stresses ranked before taking the largest shear ([§3-7, p. 109][S3-7]).
Lecture 7 raised the stress at a hole or fillet by a factor $K_t$
([§3-13, p. 136][S3-13]). What is missing is the first step: **turning what
a machine does (power, speed, a gear mesh, a pump's thrust) into the loads on
one shaft.** This lecture runs the whole chain twice.

## The idea: one pipeline, five steps

1. **Loads on the part.** A motor's power and speed give the torque. A gear
   mesh gives a tangential and a radial force at the **pitch radius**, the
   radius of the circle on which two meshing gears roll on each other without
   slipping. An impeller or a helical gear gives an axial thrust.
2. **Internal loads at the critical section.** The shear and moment diagrams
   of Lecture 3, plus the torque and axial force carried through that
   section.
3. **Candidate points.** An outer fiber in the plane of bending (A), and the
   neutral axis at the surface (B). With an axial force, check both outer
   fibers: it adds to the bending stress on one side and subtracts on the
   other.
4. **Stress element and Mohr's circle** at each candidate.
5. **Rank and compare.** $\sigma_1 \ge \sigma_2 \ge \sigma_3$ with the zero
   of the free surface, $\tau_{\max} = (\sigma_1 - \sigma_3)/2$, and the
   point with the larger values governs.

When a shoulder fillet, keyway or hole sits at the critical section, multiply
the nominal bending and axial stress by the stress-concentration factor in
normal stress, $K_t$, and the nominal torsional shear by the factor in shear,
$K_{ts}$, before step 4, using the factor for that feature and that load
(Lecture 7). [§3-13, p. 136][S3-13] explains when a ductile part under a
steady load can be checked without the factor; under repeated load (fatigue,
Chapter 6) it always counts.

## The equations

Torque from power and speed ([§3-12, p. 126][S3-12]):

$$
T = \frac{H}{\omega}
$$

Forces at a spur-gear mesh ([§13-14, p. 727][S13-14]). The teeth push on
each other along a line tilted from the tangent to the pitch circle by the
**pressure angle**, 20° for the gears in this lecture, so the push has a
tangential part $F_t$ and a radial part $F_r$. Shigley writes them $W_t$ and
$W_r$; this course keeps $F$ for every force.

$$
F_t = \frac{T}{r_p}
\qquad
F_r = F_t \tan 20°
$$

Stresses at the outer fibers of a solid round shaft with an axial force,
a bending moment and a torque (Lecture 8):

$$
\sigma_x = \frac{F_a}{A} \pm \frac{32 M}{\pi d^3}
\qquad
\tau_{xy} = \frac{16 T}{\pi d^3}
$$

At a feature, the peak stresses are $K_t$ times the nominal normal stress and
$K_{ts}$ times the nominal shear stress.

Here $H$ is the power (W), $\omega$ the shaft speed (rad/s), $r_p$ the gear's
pitch radius, $F_t$ and $F_r$ the tangential and radial forces at the mesh,
$F_a$ the axial force, positive in tension, and $K_t$ and $K_{ts}$ the
stress-concentration factors in normal and in shear stress. The other symbols
are as in Lecture 8 and on the [notation page](../../course/notation.md).

**When they apply.** $T = H/\omega$ needs $\omega$ in rad/s (multiply revolutions per minute, rpm, by
$2\pi/60$). The gear forces are for spur gears; a helical gear adds an axial
force. The stress formulas carry the conditions of Lecture 8.

## Example 1: a stand mixer's gearbox output shaft

![Model of a small gearbox: a 10 mm steel shaft runs in two ball bearings, bearing 1 and bearing 2, in a U-shaped housing; a spur gear sits on the shaft 30 mm outboard of bearing 2, with an arrow for the 300 N tangential force at the mesh](figures/l9-ex1-mixer-shaft.png)

*Output shaft of a stand mixer's gearbox, with the drive gear overhung beyond
bearing 2. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l9-ex1-mixer-shaft.step)).*

**Given.** A solid steel shaft, $d = 10$ mm. A spur gear with a pitch radius
$r_p = 20$ mm and a 20° pressure angle is centered 30 mm outboard of bearing
2, and its mesh carries a tangential force $F_t = 300$ N at full load. The
torque leaves through the attachment hub beyond bearing 1, so it passes
through bearing 2. Take the bearings as simple supports.

**Find.** The critical point, its principal stresses and the largest shear
stress, first with the tangential force alone, then with the radial force
added.

**Solution.**

1. Loads: $T = F_t r_p = (300\ \text{N})(20\ \text{mm}) = 6.0\ \text{N m}$.
   The overhang makes bearing 2 the critical section, with
   $M = (300\ \text{N})(30\ \text{mm}) = 9.0\ \text{N m}$ and $V = 300$ N.
2. Point A, the outer fiber in the plane of the force:
   $\sigma_x = \dfrac{32(9000\ \text{N mm})}{\pi (10\ \text{mm})^3} = 91.7\ \text{MPa}$
   and
   $\tau_{xy} = \dfrac{16(6000\ \text{N mm})}{\pi (10\ \text{mm})^3} = 30.6\ \text{MPa}$.
3. Mohr's circle: $C = 45.8$ MPa and $R = \sqrt{45.8^2 + 30.6^2} = 55.1$ MPa,
   so $\sigma_1 = 100.9$ MPa, $\sigma_2 = 0$, $\sigma_3 = -9.3$ MPa and
   $\tau_{\max} = 55.1$ MPa.
4. Point B: $\tau_V = 4V/(3A) = 4(300)/(3 \times 78.5) = 5.1$ MPa, so the
   shear is $30.6 + 5.1 = 35.7$ MPa on the side where the two add. A governs.
5. Radial force: $F_r = F_t \tan 20° = 109.2$ N, at right angles to $F_t$.
   Both bend the shaft, so the bending comes from their resultant,
   $\sqrt{300^2 + 109.2^2} = 319.3$ N, and
   $M = (319.3\ \text{N})(30\ \text{mm}) = 9.58\ \text{N m}$, 6.4 percent more.
6. With it, $\sigma_x = 97.6$ MPa, $C = 48.8$ MPa and $R = 57.6$ MPa, so
   $\sigma_1 = 106.3$ MPa and $\tau_{\max} = 57.6$ MPa. Point A moves to the
   outer fiber in the plane of the resultant.
7. **Critical point: the outer fiber at bearing 2, in the plane of the
   resultant gear force, with $\sigma_1 = 106.3$ MPa and
   $\tau_{\max} = 57.6$ MPa.** Leaving out the radial force puts them 5 and
   4 percent low.

![Stress element at point A with sigma_x = 91.7 MPa and tau_xy = 30.6 MPa, and its three Mohr's circles: the in-plane circle from -9.3 to 100.9 MPa is the largest, with tau_max = 55.1 MPa](figures/l9-ex1-mixer-mohr.png)

*The element at A with the tangential force alone, and its three Mohr's
circles. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Example 2: the shaft of an end-suction pump

![Model of an end-suction centrifugal pump's rotating parts: a 20 mm shaft in a cylindrical bearing housing on a foot, with an open impeller overhung 60 mm beyond the bearing nearer to it; arrows show a 500 N radial force down on the impeller and a 2.5 kN axial force pulling it away from the housing](figures/l9-ex2-pump-shaft.png)

*Rotating parts of an end-suction centrifugal pump: the impeller overhangs
the bearing housing. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l9-ex2-pump-shaft.step)).*

**Given.** A solid steel shaft, $d = 20$ mm, driven by a motor delivering
3.8 kW at 1450 rpm. The impeller is centered 60 mm beyond the bearing nearer
to it. At the duty point, uneven pressure around the impeller pushes it down
with a radial force $F_r = 500$ N, and the axial thrust pulls it away from
the motor with $F_a = 2.5$ kN. The bearing at the motor end takes the thrust,
so the shaft between the impeller and that bearing is in tension.

**Find.** The critical point at the bearing nearer the impeller, its
principal stresses and largest shear stress, and the error from leaving out
the thrust.

**Solution.**

1. Torque: $\omega = 1450(2\pi/60) = 151.8$ rad/s, so
   $T = H/\omega = 3800/151.8 = 25.0\ \text{N m}$. At the bearing,
   $M = (500\ \text{N})(60\ \text{mm}) = 30.0\ \text{N m}$ and $V = 500$ N.
2. Stresses: $A = \pi (20)^2/4 = 314.2\ \text{mm}^2$, so
   $F_a/A = 2500/314.2 = 7.96$ MPa;
   $32M/(\pi d^3) = 38.2$ MPa; $\tau_{xy} = 16T/(\pi d^3) = 15.9$ MPa.
3. The downward force on the overhang puts the top fiber in tension. Top:
   $\sigma_x = 7.96 + 38.2 = 46.2$ MPa; bottom:
   $\sigma_x = 7.96 - 38.2 = -30.2$ MPa.
4. Top: $C = 23.1$ MPa and $R = \sqrt{23.1^2 + 15.9^2} = 28.0$ MPa, so
   $\sigma_1 = 51.1$ MPa, $\sigma_3 = -5.0$ MPa and $\tau_{\max} = 28.0$ MPa.
5. Bottom: $C = -15.1$ MPa and $R = 22.0$ MPa, so $\sigma_1 = 6.8$ MPa,
   $\sigma_3 = -37.1$ MPa and $\tau_{\max} = 22.0$ MPa.
6. Neutral axis: $\sigma_x = 7.96$ MPa and
   $\tau = 15.9 + 4(500)/(3 \times 314.2) = 18.0$ MPa, so
   $\tau_{\max} = \sqrt{3.98^2 + 18.0^2} = 18.5$ MPa.
7. **Critical point: the top fiber at the bearing nearer the impeller, with
   $\sigma_1 = 51.1$ MPa and $\tau_{\max} = 28.0$ MPa.** Without the thrust,
   $\sigma_x = 38.2$ MPa would give $\sigma_1 = 44.0$ MPa, 14 percent low.

![Two three-circle Mohr's diagrams for the pump shaft. Top fiber: in-plane circle from -5.0 to 51.1 MPa, tau_max = 28.0 MPa. Bottom fiber: in-plane circle from -37.1 to 6.8 MPa, tau_max = 22.0 MPa.](figures/l9-ex2-pump-mohr.png)

*Three Mohr's circles at the top and bottom fibers. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Three slips to avoid

- **Adding stresses from different points.** The largest bending stress and
  the largest transverse shear stress are at different points, so they never
  add.
- **Dropping the axial term, or its sign.** An axial force shifts every
  outer fiber the same way. In tension the tension side governs; reverse it,
  and the other side does.
- **Reporting the wrong shear.** The torsional shear is the shear on the $x$
  face, not the largest shear. Rank all three principal stresses first.

## Check yourself

**1.** The mixer's designer moves the gear in to 15 mm from bearing 2. With
the tangential force alone, what are $\sigma_1$ and $\tau_{\max}$ at A?

??? note "Answer"
    $M = (300)(15) = 4.5$ N m, so $\sigma_x = 45.8$ MPa with the same
    $\tau_{xy} = 30.6$ MPa. $C = 22.9$ MPa and $R = 38.2$ MPa, so
    $\sigma_1 = 61.1$ MPa and $\tau_{\max} = 38.2$ MPa, 31 percent less
    shear for halving the overhang. The torsional part does not shrink.

**2.** In Example 2 a different impeller pushes toward the motor instead, with
the same 2.5 kN. Which fiber governs now, and what are its principal stresses?

??? note "Answer"
    The shaft is now in compression, $F_a/A = -7.96$ MPa. The bottom fiber
    carries $-7.96 - 38.2 = -46.2$ MPa with $\tau_{xy} = 15.9$ MPa, giving
    $\sigma_1 = 5.0$ MPa, $\sigma_3 = -51.1$ MPa and $\tau_{\max} = 28.0$ MPa:
    the mirror image of the top fiber before. The governing point moves to
    the bottom, with the same largest shear.

**3.** For the mixer shaft, a classmate reports $\tau_{\max} = 30.6$ MPa.
What did they compute, and what is the right value?

??? note "Answer"
    30.6 MPa is the torsional shear on the $x$ face at A. The bending stress
    turns the element: the in-plane circle has $R = 55.1$ MPa, and because
    the in-plane principal stresses have opposite signs, that is the
    largest shear. With the radial force it is 57.6 MPa.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Torque from power | $T = \dfrac{H}{\omega}$ | the torque a motor puts through a shaft | $\omega$ in rad/s ([§3-12, p. 126][S3-12]) |
| Spur-gear forces | $F_t = \dfrac{T}{r_p}$, $F_r = F_t \tan 20°$ | loads a gear puts on its shaft | 20° pressure angle ([§13-14, p. 727][S13-14]) |
| Outer-fiber stresses | $\sigma_x = \dfrac{F_a}{A} \pm \dfrac{32M}{\pi d^3}$, $\tau_{xy} = \dfrac{16T}{\pi d^3}$ | the element at A, on both sides | solid round shaft, elastic |
| Transverse shear | $\tau_V = \dfrac{4V}{3A}$ | the element at B | solid round shaft ([Table 3-1, p. 121][T3-1]) |
| Feature | $K_t \sigma_{\text{nom}}$, $K_{ts} \tau_{\text{nom}}$ | peak stress at a fillet, keyway or hole | factor for that feature and load ([§3-13, p. 136][S3-13]) |
| Largest shear | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | comparing candidate points | all three principal stresses ranked |

Symbols: $H$ power, $\omega$ speed, $r_p$ pitch radius, $F_t$ and $F_r$
tangential and radial gear forces, $F_a$ axial force, $\sigma_{\text{nom}}$
and $\tau_{\text{nom}}$ nominal stresses from the formulas above, $K_t$ and
$K_{ts}$ stress-concentration factors; the rest as in Lecture 8.

<!-- shigley-links -->
[S13-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/472[data-uuid-c468f7d57fe2418b942c89705c92866b]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
