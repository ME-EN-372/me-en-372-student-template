# L10: Combined loading III: the general stress state and every load at once

**Pre-class (required):** step through the
[L10 presentation](slides/l10-stub-shaft-3d-stress-pre-class.html){target=_blank}
and read Shigley [§3-7, p. 109][S3-7], with worked
[Example 3-6, p. 111][X3-6].

## What you already know

Lectures 8 and 9 found the critical point of a shaft and the largest shear
there, with the third principal stress set to zero by the free surface
([§3-7, p. 109][S3-7]). This lecture writes the stress at a point in its
general form, three normal and three shear components, and shows that the
free-surface case is a special case of it. Example 1 is a surface that is not
free: the bore of a hydraulic barrel, where the oil pressure is the third
principal stress and sets the largest shear. Example 2 is a free-surface point
where the neutral axis decides. Points inside a part are in Check yourself 3
and Homework 3 Problem 4.

## The idea: the stress at a point is a matrix

On a small cube at a point, each face carries a normal stress and two shear
stresses. Six numbers are independent, because the shear stresses pair up
($\tau_{yx} = \tau_{xy}$ and so on), and they form a symmetric matrix, the
**stress tensor** ([§3-5, p. 101][S3-5]). Its principal stresses are the
normal stresses on the three faces of the one cube orientation that carries
no shear. Mathematically they are the eigenvalues of the matrix, and the
three Mohr's circles drawn between them give the largest shear
([§3-7, p. 109][S3-7]).

At an unloaded surface one row and one column of the matrix are zero, so one
principal stress is zero and the other two are $C \pm R$ from the in-plane
circle: exactly the Lecture 8 procedure, and Example 2 below is such a point.
At a surface under pressure (the bore of Example 1) the third normal stress is
not zero, but that direction still carries no shear, so its normal stress is a
principal stress and the in-plane circle gives the other two. Inside a part
all three coordinate faces can carry shear, and then only the cubic below gives them
(Check yourself 3 and Homework 3 Problem 4).

## The equations

The stress tensor, with $x$, $y$, $z$ any three perpendicular directions:

$$
\boldsymbol{\sigma} =
\begin{bmatrix}
\sigma_x & \tau_{xy} & \tau_{zx} \\
\tau_{xy} & \sigma_y & \tau_{yz} \\
\tau_{zx} & \tau_{yz} & \sigma_z
\end{bmatrix}
$$

Its principal stresses $\lambda$ are the three roots of the characteristic
equation ([§3-7, p. 109][S3-7]):

$$
\lambda^3 - I_1 \lambda^2 + I_2 \lambda - I_3 = 0
$$

$$
I_1 = \sigma_x + \sigma_y + \sigma_z
\qquad
I_2 = \sigma_x \sigma_y + \sigma_y \sigma_z + \sigma_z \sigma_x
      - \tau_{xy}^2 - \tau_{yz}^2 - \tau_{zx}^2
\qquad
I_3 = \det \boldsymbol{\sigma}
$$

Ranked as $\sigma_1 \ge \sigma_2 \ge \sigma_3$, they give the largest shear,

$$
\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}
$$

Here $\sigma_z$ is the normal stress on the $z$ face, $\tau_{yz}$ and
$\tau_{zx}$ the two shear stresses on the $z$ face, along $y$ and along $x$
(they pair with the shears along $z$ on the $y$ and $x$ faces), $\lambda$ a
principal stress, and $I_1$, $I_2$ and $I_3$ the **stress invariants**: the
same numbers whichever directions $x$, $y$ and $z$ are chosen. Units are MPa,
MPa² and MPa³.

**When they apply.** Always, for a stress state at a point. When a direction,
say $z$, carries no shear ($\tau_{yz} = \tau_{zx} = 0$), $\sigma_z$ is one of
the principal stresses and the other two come from the in-plane circle. A
computer finds the roots as the eigenvalues of the matrix, for example with
`numpy.linalg.eigvalsh`.

## Example 1: the barrel of a hydraulic rotary actuator

![Model of a helical hydraulic rotary actuator: a steel barrel, 105 mm outside with an 85 mm bore, bolted to the frame by a foot at one end and closed by an output flange at the other; a quarter of the barrel is cut away to show the bore, the piston and the shaft inside, and a dot marks point A on the bore; labels give the oil pressure, 21 MPa, and a curved arrow around the output flange gives the torque, 4.0 kN m](figures/l10-ex1-actuator.png)

*Helical hydraulic rotary actuator that tilts an excavator's bucket, with a
quarter of its barrel cut away. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l10-ex1-actuator.step)).*

**Given.** Oil at $p = 21$ MPa pushes the actuator's piston along helical
splines, which turns the output shaft with $T = 4.0$ kN m. The steel barrel,
$d_o = 105$ mm outside and $d_i = 85$ mm bore, is bolted to the frame by its
foot, so it carries the same torque, as a reaction, from the splines to the
foot. Point A is on the bore between the foot and the piston, where the oil is
at full pressure. Assume:

- The barrel is a thick-walled cylinder with closed ends: the oil's push on
  the end caps is carried by the wall in axial tension. Its stresses at the
  bore come from the formulas in Shigley [§3-14, p. 138][S3-14], which Week 10
  derives.
- Point A is far enough from the foot, the end caps and the splines for those
  formulas and the torsion formula to hold.
- The torque's sense makes $\tau_{xy}$ positive at A; the opposite sense would
  mirror the principal directions and leave the principal stresses unchanged.

**Find.** The stress tensor at A, its principal stresses and the largest shear
stress, and the error in $\tau_{\max}$ if the bore were treated as a free
surface.

**Solution.**

1. Radii: $r_i = d_i/2 = 42.5$ mm and $r_o = d_o/2 = 52.5$ mm, so

    $$
    r_o^2 - r_i^2 = 2756.25 - 1806.25 = 950.0\ \text{mm}^2
    $$

2. Axes at A: $x$ along the barrel, $y$ around it, and $z$ normal to the bore
   surface, pointing into the oil. The hoop stress at the bore is

    $$
    \sigma_y = p\,\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}
    = (21\ \text{MPa})\,\frac{2756.25 + 1806.25}{950.0} = 100.9\ \text{MPa}
    $$

    Sanity check: through the wall, the hoop stress must balance the oil's
    push on the bore, so its average is $p r_i/(r_o - r_i) = 89$ MPa. The bore
    carries more than the average, as the inside of a thick wall does.

3. The closed ends give the axial stress

    $$
    \sigma_x = p\,\frac{r_i^2}{r_o^2 - r_i^2}
    = (21\ \text{MPa})\,\frac{1806.25}{950.0} = 39.9\ \text{MPa}
    $$

4. The oil presses on the bore, so $\sigma_z = -p = -21.0$ MPa, and oil that
   is nearly at rest puts no shear on it, so $\tau_{yz} = \tau_{zx} = 0$.
5. The torsional shear at the bore radius ([Eq. (3-37), p. 127][E3-37]), with
   $J$ the polar second moment of area of the tube:

    $$
    J = \frac{\pi (d_o^4 - d_i^4)}{32}
    = \frac{\pi \left[(105\ \text{mm})^4 - (85\ \text{mm})^4\right]}{32}
    = 6.808 \times 10^6\ \text{mm}^4
    $$

    $$
    \tau_{xy} = \frac{T r_i}{J}
    = \frac{(4.0 \times 10^6\ \text{N mm})(42.5\ \text{mm})}{6.808 \times 10^6\ \text{mm}^4}
    = 25.0\ \text{MPa}
    $$

6. The stress tensor at A:

    $$
    \boldsymbol{\sigma}_A =
    \begin{bmatrix}
    39.9 & 25.0 & 0 \\
    25.0 & 100.9 & 0 \\
    0 & 0 & -21.0
    \end{bmatrix}
    \ \text{MPa}
    $$

7. The $z$ row and column carry no shear, so the characteristic equation
   factors:

    $$
    (\lambda - \sigma_z)\left[\lambda^2 - (\sigma_x + \sigma_y)\lambda
    + \sigma_x \sigma_y - \tau_{xy}^2\right] = 0
    $$

    One root is $\sigma_z = -21.0$ MPa. The bracket is the in-plane problem,
    with roots $C \pm R$:

    $$
    C = \frac{39.9 + 100.9}{2} = 70.4\ \text{MPa}
    $$

    $$
    R = \sqrt{\left(\frac{100.9 - 39.9}{2}\right)^2 + 25.0^2} = 39.4\ \text{MPa}
    $$

    so the other two roots are $70.4 + 39.4 = 109.8$ MPa and
    $70.4 - 39.4 = 31.0$ MPa.

8. Check with the first invariant: $I_1 = 39.9 + 100.9 - 21.0 = 119.8$ MPa,
   and the three roots sum to $109.8 + 31.0 - 21.0 = 119.8$ MPa.
9. Ranked, $\sigma_1 = 109.8$ MPa, $\sigma_2 = 31.0$ MPa and
   $\sigma_3 = -21.0$ MPa, so

    $$
    \tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}
    = \frac{109.8 - (-21.0)}{2} = 65.4\ \text{MPa}
    $$

    The largest circle runs from the oil pressure to $\sigma_1$. The in-plane
    circle, radius 39.4 MPa, is not the one that sets the largest shear.

10. Treating the bore as a free surface would put $\sigma_3 = 0$ and give
    $\tau_{\max} = 109.8/2 = 54.9$ MPa, 16 percent low.
11. **At A, on the bore: $\sigma_1 = 109.8$ MPa, $\sigma_3 = -21.0$ MPa and
    $\tau_{\max} = 65.4$ MPa**, with the oil pressure as the third principal
    stress. Check yourself 1 shows that the outer surface, where the radial
    stress is zero, carries less.

![The stress element at point A beside its three Mohr's circles. The element shows sigma_x = 39.9 MPa, sigma_y = 100.9 MPa, tau_xy = 25.0 MPa, and sigma_z = -21.0 MPa normal to the page. The in-plane circle runs from 31.0 to 109.8 MPa, a small circle from -21.0 to 31.0 MPa, and the largest from -21.0 to 109.8 MPa, whose top gives tau_max = 65.4 MPa.](figures/l10-ex1-actuator-mohr.png)

*The stress element at A, with $\sigma_z$ normal to the page, and its three
Mohr's circles. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Example 2: a motorcycle's countershaft sprocket

![Model of a motorcycle countershaft: a 25 mm shaft leaves a bearing housing; a front sprocket held by a nut sits just outboard of the bearing, and a chain leaves the top of the sprocket, with an arrow for the 6.0 kN chain pull; a dimension shows 15 mm from the bearing's center plane to the sprocket's](figures/l10-ex2-sprocket.png)

*Countershaft and front sprocket of a motorcycle gearbox. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l10-ex2-sprocket.step)).*

**Given.** A solid steel countershaft, $d = 25$ mm. The front sprocket has a
pitch radius of 35 mm and is centered 15 mm outboard of the bearing's center
plane. Hard acceleration in first gear pulls the chain with $F = 6.0$ kN,
tangent to the sprocket. Take the bearing as a simple support.

**Find.** The critical point at the bearing, and why it differs from the
long overhang of the go-kart axle in Lecture 8. Both candidate points are on the free
surface, so the Lecture 8 procedure is enough; what this example adds is the
comparison.

**Solution.**

1. Loads at the bearing: $T = (6000\ \text{N})(35\ \text{mm}) = 210\ \text{N m}$,
   $M = (6000\ \text{N})(15\ \text{mm}) = 90\ \text{N m}$ and $V = 6.0$ kN.
2. Point A, the outer fiber on the tension side, in the plane of the chain pull:
   $\sigma_x = 32M/(\pi d^3) = 58.7$ MPa and $\tau_{xy} = 16T/(\pi d^3) = 68.4$ MPa,
   so $C = 29.3$ MPa, $R = 74.5$ MPa, $\sigma_1 = 103.8$ MPa,
   $\sigma_3 = -45.1$ MPa and $\tau_{\max} = 74.5$ MPa.
3. Point B, on the neutral axis where the transverse shear and the torsional
   shear point the same way: $\tau_V = 4V/(3A) = 4(6000)/(3 \times 490.9) = 16.3$ MPa,
   so $\tau = 68.4 + 16.3 = 84.7$ MPa of pure shear: $\sigma_1 = 84.7$ MPa,
   $\sigma_3 = -84.7$ MPa and $\tau_{\max} = 84.7$ MPa.
4. Compare: B has the larger shear (84.7 against 74.5 MPa) and A the larger
   tension (103.8 against 84.7 MPa). A steel shaft is ductile and yields in
   shear (Chapter 5 makes this precise), so B is where it would yield first;
   a brittle part would crack at A.
5. Why B matters here: for a force at an overhang $s$ on a solid round
   shaft, the transverse shear is a fraction $d/(6s)$ of the bending stress,
   $\tau_V / \sigma_x = \dfrac{16V/(3\pi d^2)}{32Vs/(\pi d^3)} = \dfrac{d}{6s}$.
   Here that is $25/90 = 0.28$; for the go-kart axle of Lecture 8 it was
   $25/900 = 0.03$.
6. Setting the two largest shears equal,
   $\sqrt{(16Fs/(\pi d^3))^2 + 68.4^2} = 84.7$, gives $s = 25.5$ mm: below
   that overhang B governs, above it A does.
7. **Critical point: B, the side of the shaft at the bearing, with
   $\tau_{\max} = 84.7$ MPa.** A short overhang with a large torque is the one
   case where the neutral axis decides.
8. Treat this verdict as an estimate. The bearing section is only 15 mm,
   $0.6d$, from the sprocket's center plane, closer to the load than the beam
   formulas strictly allow (Lecture 8), and B governs only for overhangs
   below 25.5 mm, about one diameter. A finite element model, or strain
   gauges at A and B, would settle which point yields first.

![Two three-circle Mohr's diagrams for the countershaft. Point A: in-plane circle from -45.1 to 103.8 MPa, tau_max = 74.5 MPa. Point B: pure shear, circle from -84.7 to 84.7 MPa centered at zero, tau_max = 84.7 MPa.](figures/l10-ex2-sprocket-mohr.png)

*Three Mohr's circles at A and at B. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** In Example 1, check the outer surface of the barrel at the same
section, where the radial stress is zero. Find the principal stresses and
$\tau_{\max}$ there. Which surface governs?

??? note "Answer"
    At $r_o$ the hoop stress is
    $\sigma_y = 2p r_i^2/(r_o^2 - r_i^2) = 2(21)(1806.25)/950.0 = 79.9$ MPa,
    the axial stress is still $\sigma_x = 39.9$ MPa, $\sigma_z = 0$, and
    $\tau_{xy} = T r_o/J = (4.0 \times 10^6)(52.5)/(6.808 \times 10^6) = 30.8$ MPa.
    So $C = 59.9$ MPa and $R = \sqrt{20.0^2 + 30.8^2} = 36.7$ MPa, giving
    $\sigma_1 = 96.6$ MPa, $\sigma_2 = 23.2$ MPa and $\sigma_3 = 0$, and
    $\tau_{\max} = 96.6/2 = 48.3$ MPa. The bore governs, with 65.4 against
    48.3 MPa, although the torsional shear is larger at the outer surface.

**2.** In Example 2, the rider fits a spacer that moves the sprocket out to
40 mm from the bearing. Which point governs now, and what is its largest
shear stress?

??? note "Answer"
    $M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa at A, and
    $R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa. At B the shear is still
    84.7 MPa. The overhang is past 25.5 mm, so A governs, with
    $\tau_{\max} = 103.9$ MPa, 23 percent more than before the spacer.

**3.** Inside a hub pressed onto a shaft, a point carries $\sigma_x = 80$ MPa,
$\sigma_y = 20$ MPa, $\sigma_z = -40$ MPa, $\tau_{xy} = 30$ MPa and
$\tau_{yz} = 20$ MPa, with $\tau_{zx} = 0$. Find the principal stresses and
$\tau_{\max}$.

??? note "Answer"
    Each of the $x$, $y$ and $z$ faces carries shear, so none of
    $\sigma_x$, $\sigma_y$, $\sigma_z$ is a principal stress and the cubic does
    not factor. The invariants are $I_1 = 80 + 20 - 40 = 60$ MPa,
    $I_2 = (80)(20) + (20)(-40) + (-40)(80) - 30^2 - 20^2 = -3700$ MPa² and
    $I_3 = \det \boldsymbol{\sigma} = -60\,000$ MPa³. The roots of
    $\lambda^3 - 60\lambda^2 - 3700\lambda + 60\,000 = 0$, found as the
    eigenvalues of the matrix with `numpy.linalg.eigvalsh`, are
    $\sigma_1 = 92.9$ MPa, $\sigma_2 = 13.8$ MPa and $\sigma_3 = -46.7$ MPa,
    so $\tau_{\max} = (92.9 + 46.7)/2 = 69.8$ MPa. Check:
    $92.9 + 13.8 - 46.7 = 60.0$ MPa $= I_1$. Without the $\tau_{yz}$,
    $\sigma_z = -40$ MPa would be principal and $\tau_{\max}$ would be
    66.2 MPa.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Stress tensor | symmetric 3 by 3 matrix of $\sigma_x$, $\sigma_y$, $\sigma_z$, $\tau_{xy}$, $\tau_{yz}$, $\tau_{zx}$ | the full stress state at a point | always ([§3-5, p. 101][S3-5]) |
| Characteristic equation | $\lambda^3 - I_1\lambda^2 + I_2\lambda - I_3 = 0$ | the three principal stresses | always ([§3-7, p. 109][S3-7]) |
| Invariants | $I_1 = \sigma_x + \sigma_y + \sigma_z$, $I_2$ and $I_3$ as above | checking a rotation or a root | the same in every frame |
| Direction with no shear | $\sigma_z$ principal; the others are $C \pm R$ | free surfaces, pressurized bores, and any direction with no shear | $\tau_{yz} = \tau_{zx} = 0$ |
| Thick-walled cylinder, at the bore | $\sigma_t = p\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$, $\sigma_r = -p$, $\sigma_l = p\,\dfrac{r_i^2}{r_o^2 - r_i^2}$ | hoop, radial and axial stress at the bore | internal pressure only, closed ends ([§3-14, p. 138][S3-14]; Week 10 derives them) |
| Torsion of a tube | $\tau = \dfrac{Tr}{J}$, $J = \dfrac{\pi (d_o^4 - d_i^4)}{32}$ | shear at radius $r$ | hollow round section, elastic ([Eq. (3-37), p. 127][E3-37]) |
| Largest shear | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | the biggest Mohr's circle | all three ranked |
| Transverse against bending | $\dfrac{\tau_V}{\sigma_x} = \dfrac{d}{6s}$ | when the neutral axis can govern | solid round shaft, end force at overhang $s$ |

Symbols: $\lambda$ a principal stress, $I_1$, $I_2$, $I_3$ stress invariants,
$p$ internal pressure, $r_i$ and $r_o$ inner and outer radii, $d_i$ and $d_o$
inner and outer diameters, $\sigma_t$, $\sigma_r$ and $\sigma_l$ hoop,
radial and axial stress, $s$ overhang from the support to the force; the rest
as in Lectures 8 and 9.

<!-- shigley-links -->
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[X3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]
