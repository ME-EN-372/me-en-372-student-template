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
free-surface case is a special case of it. Both worked examples are points on
a free surface of a part where every load matters: bending, an axial force,
torsion and transverse shear at once. Points inside a part, where the general
form earns its keep, are in Check yourself 3 and Homework 3 Problem 4.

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
circle: exactly the Lecture 8 procedure, and both examples below are such
points. Inside a part (under a press-fitted hub, or where two parts touch)
the third normal stress is not zero. If one direction still carries no shear,
its normal stress is a principal stress and the in-plane circle gives the
other two (Check yourself 3); if every direction carries shear, only the
cubic below gives them (Homework 3 Problem 4).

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
$\tau_{zx}$ the shear stresses on the planes that involve $z$, $\lambda$ a
principal stress, and $I_1$, $I_2$ and $I_3$ the **stress invariants**: the
same numbers whichever directions $x$, $y$ and $z$ are chosen. Units are MPa,
MPa² and MPa³.

**When they apply.** Always, for a stress state at a point. When a direction,
say $z$, carries no shear ($\tau_{yz} = \tau_{zx} = 0$), $\sigma_z$ is one of
the principal stresses and the other two come from the in-plane circle. A
computer finds the roots as the eigenvalues of the matrix, for example with
`numpy.linalg.eigvalsh`.

## Example 1: a robot wrist's stub shaft

![Model of a robot wrist: a solid 30 mm stub shaft leaves the face of a housing and carries a coupler flange at its end, 120 mm out; arrows show a 4.0 kN force down on the coupler and an 8.0 kN axial force pulling it away from the housing; the coupler also carries a 150 N m torque](figures/l10-ex1-robot-wrist.png)

*Stub shaft of an industrial robot's wrist, carrying a tool coupler.
Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l10-ex1-robot-wrist.step)).*

**Given.** A solid steel stub shaft, $d = 30$ mm, fixed in the housing. At the
coupler, 120 mm from the housing face, the tool load gives a force
$F = 4.0$ kN down, an axial pull $F_a = 8.0$ kN and a torque $T = 150$ N m,
all at once. The torque's sense makes $\tau_{xy}$ positive at the top of the
shaft, as defined on the [notation page](../../course/notation.md); the
opposite sense would mirror the principal directions and leave the principal
stresses unchanged.

**Find.** The stress tensor at the critical point, its principal stresses and
the largest shear stress, and how much the neutral axis matters.

**Solution.**

1. Internal loads at the housing face, the critical section:
   $M = (4000\ \text{N})(120\ \text{mm}) = 480\ \text{N m}$, $V = 4.0$ kN,
   $F_a = 8.0$ kN and $T = 150$ N m. The downward end force puts the top
   fiber in tension: point A.
2. At A: $A = \pi(30)^2/4 = 706.9\ \text{mm}^2$, so
   $F_a/A = 11.3$ MPa and $32M/(\pi d^3) = 181.1$ MPa, giving
   $\sigma_x = 11.3 + 181.1 = 192.4$ MPa; $\tau_{xy} = 16T/(\pi d^3) = 28.3$ MPa.
3. With $x$ along the shaft, $y$ around it and $z$ out of the surface:

    $$
    \boldsymbol{\sigma}_A =
    \begin{bmatrix}
    192.4 & 28.3 & 0 \\
    28.3 & 0 & 0 \\
    0 & 0 & 0
    \end{bmatrix}
    \ \text{MPa}
    $$

4. Invariants: $I_1 = 192.4$, $I_2 = -28.3^2 = -800.6$ and $I_3 = 0$, so the
   cubic is $\lambda(\lambda^2 - 192.4\lambda - 800.6) = 0$, with roots
   $196.5$, $0$ and $-4.1$ MPa. The in-plane circle gives the same:
   $C = 96.2$ MPa and $R = 100.3$ MPa.
5. $\sigma_1 = 196.5$ MPa, $\sigma_2 = 0$, $\sigma_3 = -4.1$ MPa and
   $\tau_{\max} = (196.5 + 4.1)/2 = 100.3$ MPa.
6. Point B, on the neutral axis: $\sigma_x = 11.3$ MPa and
   $\tau = 28.3 + 4V/(3A) = 28.3 + 7.5 = 35.8$ MPa, so $C = 5.7$ MPa,
   $R = 36.3$ MPa, $\sigma_1 = 41.9$ MPa and $\tau_{\max} = 36.3$ MPa.
   The bottom fiber, $\sigma_x = 11.3 - 181.1 = -169.8$ MPa, gives
   $\tau_{\max} = 89.5$ MPa.
7. **Critical point: A, the top of the stub at the housing face, with
   $\sigma_1 = 196.5$ MPa and $\tau_{\max} = 100.3$ MPa**, 2.8 times the
   largest shear at B. If the tool pushed instead of pulled, the bottom fiber
   would carry $-192.4$ MPa and govern with the same 100.3 MPa.

![Two three-circle Mohr's diagrams for the stub shaft. Point A: in-plane circle from -4.1 to 196.5 MPa, tau_max = 100.3 MPa. Point B: in-plane circle from -30.6 to 41.9 MPa, tau_max = 36.3 MPa.](figures/l10-ex1-wrist-mohr.png)

*Three Mohr's circles at A and at B, to the same scale within each panel.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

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
long overhangs of the earlier examples. Both candidate points are on the free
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

**1.** For point A of Example 1, check the invariants: compute $I_1$, $I_2$
and $I_3$ in a rotated frame, the principal one, and compare.

??? note "Answer"
    In the principal frame the matrix is diagonal with 196.5, 0 and
    $-4.1$ MPa. $I_1 = 196.5 + 0 - 4.1 = 192.4$, $I_2 = (196.5)(0) + (0)(-4.1)
    + (-4.1)(196.5) = -800.6$ and $I_3 = 0$: the same as in the $x$, $y$, $z$
    frame, as invariants must be.

**2.** In Example 2, the rider fits a spacer that moves the sprocket out to
40 mm from the bearing. Which point governs now, and what is its largest
shear stress?

??? note "Answer"
    $M = (6000)(40) = 240$ N m, so $\sigma_x = 156.5$ MPa at A, and
    $R = \sqrt{78.2^2 + 68.4^2} = 103.9$ MPa. At B the shear is still
    84.7 MPa. The overhang is past 25.5 mm, so A governs, with
    $\tau_{\max} = 103.9$ MPa, 23 percent more than before the spacer.

**3.** Inside a hub pressed onto a shaft, a point carries $\sigma_x = 80$ MPa,
$\sigma_y = 20$ MPa, $\sigma_z = -40$ MPa and $\tau_{xy} = 30$ MPa, with no
shear on the $z$ planes. Find the principal stresses and $\tau_{\max}$.

??? note "Answer"
    $z$ carries no shear, so $\sigma_z = -40$ MPa is principal. In the
    $x$-$y$ plane, $C = 50$ MPa and $R = \sqrt{30^2 + 30^2} = 42.4$ MPa, giving
    92.4 and 7.6 MPa. Ranked: $\sigma_1 = 92.4$ MPa, $\sigma_2 = 7.6$ MPa,
    $\sigma_3 = -40$ MPa, and $\tau_{\max} = (92.4 + 40)/2 = 66.2$ MPa,
    larger than the in-plane 42.4 MPa.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Stress tensor | symmetric 3 by 3 matrix of $\sigma_x$, $\sigma_y$, $\sigma_z$, $\tau_{xy}$, $\tau_{yz}$, $\tau_{zx}$ | the full stress state at a point | always ([§3-5, p. 101][S3-5]) |
| Characteristic equation | $\lambda^3 - I_1\lambda^2 + I_2\lambda - I_3 = 0$ | the three principal stresses | always ([§3-7, p. 109][S3-7]) |
| Invariants | $I_1 = \sigma_x + \sigma_y + \sigma_z$, $I_2$ and $I_3$ as above | checking a rotation or a root | the same in every frame |
| Unloaded direction | $\sigma_z$ principal; the others are $C \pm R$ | free surfaces, and any direction with no shear | $\tau_{yz} = \tau_{zx} = 0$ |
| Largest shear | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | the biggest Mohr's circle | all three ranked |
| Transverse against bending | $\dfrac{\tau_V}{\sigma_x} = \dfrac{d}{6s}$ | when the neutral axis can govern | solid round shaft, end force at overhang $s$ |

Symbols: $\lambda$ a principal stress, $I_1$, $I_2$, $I_3$ stress invariants,
$s$ overhang from the support to the force; the rest as in Lectures 8 and 9.

<!-- shigley-links -->
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[X3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]
