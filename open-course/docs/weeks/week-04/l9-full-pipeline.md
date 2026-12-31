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
a machine does (power, speed, a belt or a gear mesh, a pump's thrust) into
the loads on one shaft.** This lecture runs the whole chain twice.

## The idea: one pipeline, five steps

1. **Loads on the part.** A motor's power and speed give the torque. A gear
   mesh gives a tangential and a radial force at the **pitch radius**, the
   radius of the circle on which two meshing gears roll on each other without
   slipping. A belt pulls its pulley harder on its tight side than on its
   slack side, and the difference between the two pulls, times the radius
   at which the belt runs, is the torque. An impeller or a helical gear
   gives an axial thrust.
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
**pressure angle**, so the push has a tangential part $F_t$ and a radial part
$F_r$. The mixer shaft's gear in the
[L9 presentation](slides/l9-combined-loading-worked-pre-class.html){target=_blank}
has a 20° pressure angle. Shigley writes the two parts $W_t$ and $W_r$; this
course keeps $F$ for every force.

$$
F_t = \frac{T}{r_p}
\qquad
F_r = F_t \tan 20°
$$

Pulls of a belt on its pulley. The tight side pulls with $F_1$ and the slack
side with $F_2$, both along the belt, and their difference carries the
torque:

$$
F_1 - F_2 = \frac{T}{r_p}
$$

The ratio $F_1/F_2$ is set by the belt's grip on the pulley, and is given in
this lecture.

Stresses at the outer fibers of a solid round shaft with an axial force,
a bending moment and a torque (Lecture 8):

$$
\sigma_x = \frac{F_a}{A} \pm \frac{32 M}{\pi d^3}
\qquad
\tau_{xy} = \frac{16 T}{\pi d^3}
$$

At a feature, the peak stresses are $K_t$ times the nominal normal stress and
$K_{ts}$ times the nominal shear stress.

Here $H$ is the power (W), $\omega$ the shaft speed (rad/s), $r_p$ the pitch
radius of the gear or pulley, $F_t$ and $F_r$ the tangential and radial forces
at the mesh, $F_1$ and $F_2$ the belt's tight-side and slack-side pulls,
$F_a$ the axial force, positive in tension, and $K_t$ and $K_{ts}$ the
stress-concentration factors in normal and in shear stress. The other symbols
are as in Lecture 8 and on the [notation page](../../course/notation.md).

**When they apply.** $T = H/\omega$ needs $\omega$ in rad/s (multiply revolutions per minute, rpm, by
$2\pi/60$). The gear forces are for spur gears; a helical gear adds an axial
force. The belt relation is the torque balance on the pulley, so it holds for
any belt. The stress formulas carry the conditions of Lecture 8.

## Example 1: the drum shaft of a front-loading washer

![Model of a front-loading washer's drum drive with the near half of the drum and of the bearing housing cut away: a 25 mm steel shaft runs in two bearings 120 mm apart; the drum hangs on one end, with an arrow W at its center of mass 180 mm from the nearer bearing; a spoked pulley, pitch radius 150 mm, sits 30 mm beyond the other bearing, and a belt over its top leaves both sides downward, with arrows F1 and F2](figures/l9-ex1-washer-shaft.png)

*Drum shaft of a front-loading washing machine, with the near half of the
drum and of the bearing housing cut away. Computer-aided design (CAD) model
and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l9-ex1-washer-shaft.step)).*

**Given.** The drum of a front-loading washer is carried on a solid steel
shaft, $d = 25$ mm, which runs in two bearings 120 mm apart in the back of the
tub. The drum and its wet laundry, $m = 40$ kg, have their center of mass
$a = 180$ mm in front of the drum-side bearing. A pulley with a pitch radius
$r_p = 150$ mm sits $b = 30$ mm beyond the other bearing and takes a belt from
the motor below. In the wash, the motor delivers $H = 400$ W to the drum at
50 rpm, and the belt's tight side pulls three times as hard as its slack side,
$F_1 = 3F_2$. Assume:

- Both belt spans pull straight down, parallel to the weight.
- The bearings act as simple supports.
- The drum turns slowly in the wash, so it puts only its weight on the
  shaft. The spin, where an unbalanced load whirls at high speed, is a
  separate load case.
- The torque passes from the pulley along the shaft to the drum, so it acts
  at both bearings.

**Find.** The critical section and point, and the principal stresses and the
largest shear stress there.

**Solution.**

1. Loads. The weight is $W = mg = (40\ \text{kg})(9.81\ \text{m/s}^2) = 392.4$ N.
   The torque ([§3-12, p. 126][S3-12]) is

    $$
    \omega = 50 \left(\frac{2\pi}{60}\right) = 5.236\ \text{rad/s}
    $$

    $$
    T = \frac{H}{\omega} = \frac{400\ \text{W}}{5.236\ \text{rad/s}} = 76.4\ \text{N m}
    $$

    The belt's two pulls differ by
    $F_1 - F_2 = T/r_p = (76.4\ \text{N m})/(0.150\ \text{m}) = 509.3$ N, and
    with $F_1 = 3F_2$ they add to
    $F_1 + F_2 = 2(F_1 - F_2) = 1018.6$ N, straight down on the pulley.

2. Internal loads. Each bearing's moment comes only from the load on its own
   overhang:

    $$
    M_{\text{drum}} = W a = (392.4\ \text{N})(0.180\ \text{m}) = 70.6\ \text{N m}
    $$

    $$
    M_{\text{pulley}} = (F_1 + F_2)\,b = (1018.6\ \text{N})(0.030\ \text{m}) = 30.6\ \text{N m}
    $$

    Both overhang loads point down, so both moments bend the shaft the same
    way, and between the bearings the moment changes linearly from one to
    the other. The drum-side bearing is the critical section: the belt pulls
    2.6 times as hard as the drum weighs, but on an arm 6 times shorter.

3. Candidate points at the drum-side bearing. The weight on the overhang puts
   the top fiber in tension: point A. Point B, on the neutral axis at the
   side, carries the transverse shear $V = W = 392.4$ N, the shear on the
   drum side of the bearing.
4. Stress element at A:

    $$
    \sigma_x = \frac{32M}{\pi d^3} = \frac{32(70\,600\ \text{N mm})}{\pi (25\ \text{mm})^3} = 46.0\ \text{MPa}
    $$

    $$
    \tau_{xy} = \frac{16T}{\pi d^3} = \frac{16(76\,400\ \text{N mm})}{\pi (25\ \text{mm})^3} = 24.9\ \text{MPa}
    $$

5. Mohr's circle at A: $C = 46.0/2 = 23.0$ MPa and
   $R = \sqrt{23.0^2 + 24.9^2} = 33.9$ MPa, so
   $\sigma_1 = 23.0 + 33.9 = 56.9$ MPa and
   $\sigma_3 = 23.0 - 33.9 = -10.9$ MPa, with $\sigma_2 = 0$ from the free
   surface.
6. Rank: the zero falls between the other two, so
   $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = (56.9 + 10.9)/2 = 33.9$ MPa,
   the radius of the in-plane circle.
7. Point B: $\tau_V = 4V/(3A) = 4(392.4)/(3 \times 490.9) = 1.1$ MPa, so the
   shear is $24.9 + 1.1 = 26.0$ MPa on the side where the two add, with no
   normal stress: $\tau_{\max} = 26.0$ MPa. A governs.
8. The pulley-side bearing, for comparison: $\sigma_x = 19.9$ MPa with the
   same $\tau_{xy} = 24.9$ MPa gives $R = 26.8$ MPa, less than at the drum
   side.
9. **Critical point: A, the top of the shaft at the drum-side bearing, with
   $\sigma_1 = 56.9$ MPa and $\tau_{\max} = 33.9$ MPa.** The shaft turns, so
   every fiber passes through A, and through the compressed bottom, once a
   revolution: a fatigue problem, which Chapter 6 takes up.

![Stress element at point A with sigma_x = 46.0 MPa and tau_xy = 24.9 MPa, and its three Mohr's circles: the in-plane circle from -10.9 to 56.9 MPa is the largest, with tau_max = 33.9 MPa](figures/l9-ex1-washer-mohr.png)

*The element at A and its three Mohr's circles. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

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

**1.** In Example 1, the same 40 kg load sits in a deeper drum, with its
center of mass 250 mm from the drum-side bearing. What are $\sigma_1$ and
$\tau_{\max}$ at A?

??? note "Answer"
    $M = (392.4)(0.250) = 98.1$ N m, so $\sigma_x = 64.0$ MPa with the same
    $\tau_{xy} = 24.9$ MPa. $C = 32.0$ MPa and $R = 40.5$ MPa, so
    $\sigma_1 = 72.5$ MPa and $\tau_{\max} = 40.5$ MPa. The moment grows by
    39 percent, but the largest shear only from 33.9 to 40.5 MPa, because the
    torsional part does not grow.

**2.** In Example 2 a different impeller pushes toward the motor instead, with
the same 2.5 kN. Which fiber governs now, and what are its principal stresses?

??? note "Answer"
    The shaft is now in compression, $F_a/A = -7.96$ MPa. The bottom fiber
    carries $-7.96 - 38.2 = -46.2$ MPa with $\tau_{xy} = 15.9$ MPa, giving
    $\sigma_1 = 5.0$ MPa, $\sigma_3 = -51.1$ MPa and $\tau_{\max} = 28.0$ MPa:
    the mirror image of the top fiber before. The governing point moves to
    the bottom, with the same largest shear.

**3.** For the washer's drum shaft, a classmate reports
$\tau_{\max} = 24.9$ MPa. What did they compute, and what is the right value?

??? note "Answer"
    24.9 MPa is the torsional shear on the $x$ face at A. The bending stress
    turns the element: the in-plane circle has $R = 33.9$ MPa, and because
    the in-plane principal stresses have opposite signs, that is the largest
    shear.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Torque from power | $T = \dfrac{H}{\omega}$ | the torque a motor puts through a shaft | $\omega$ in rad/s ([§3-12, p. 126][S3-12]) |
| Spur-gear forces | $F_t = \dfrac{T}{r_p}$, $F_r = F_t \tan 20°$ | loads a gear puts on its shaft | 20° pressure angle ([§13-14, p. 727][S13-14]) |
| Belt pulls | $F_1 - F_2 = \dfrac{T}{r_p}$ | loads a belt puts on its pulley | ratio $F_1/F_2$ known from the belt's grip |
| Outer-fiber stresses | $\sigma_x = \dfrac{F_a}{A} \pm \dfrac{32M}{\pi d^3}$, $\tau_{xy} = \dfrac{16T}{\pi d^3}$ | the element at A, on both sides | solid round shaft, elastic |
| Transverse shear | $\tau_V = \dfrac{4V}{3A}$ | the element at B | solid round shaft ([Table 3-1, p. 121][T3-1]) |
| Feature | $K_t \sigma_{\text{nom}}$, $K_{ts} \tau_{\text{nom}}$ | peak stress at a fillet, keyway or hole | factor for that feature and load ([§3-13, p. 136][S3-13]) |
| Largest shear | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | comparing candidate points | all three principal stresses ranked |

Symbols: $H$ power, $\omega$ speed, $r_p$ pitch radius, $F_t$ and $F_r$
tangential and radial gear forces, $F_1$ and $F_2$ tight-side and slack-side
belt pulls, $F_a$ axial force, $\sigma_{\text{nom}}$
and $\tau_{\text{nom}}$ nominal stresses from the formulas above, $K_t$ and
$K_{ts}$ stress-concentration factors; the rest as in Lecture 8.

<!-- shigley-links -->
[S13-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/472[data-uuid-c468f7d57fe2418b942c89705c92866b]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
