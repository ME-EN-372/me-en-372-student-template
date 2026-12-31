# L8: Combined loading I: the critical point and the largest shear stress

**Pre-class (required):** step through the
[L8 presentation](slides/l8-combined-loading-critical-point-pre-class.html){target=_blank}
and read Shigley [§3-5, p. 101][S3-5] and [§3-7, p. 109][S3-7].

## What you already know

Each load on a part has its own stress formula: axial force
([§3-9, p. 112][S3-9]), bending ([§3-10, p. 114][S3-10]), transverse shear
([§3-11, p. 118][S3-11]) and torsion ([§3-12, p. 126][S3-12]). Mohr's circle
turns the stresses on one element into principal stresses
([§3-6, p. 102][S3-6]), and the shear and moment diagrams of Lecture 3 find
the section where the internal loads are largest. This lecture puts those
pieces together for a part that carries several loads at once, and answers
two questions: **at which point of the critical section is the material most
highly stressed, and what is the largest shear stress there?**

## The idea: the stresses peak at different points

A shaft that carries a bending moment, a torque and a shear force at the
same section does not have one stress; it has a different stress state at
every point of the section. The critical section comes from the diagrams.
The critical point inside it comes from where each stress is largest:

| Load at the section | Stress | Largest at |
|---|---|---|
| axial force $F_a$ | $\sigma = F_a/A$ | the same everywhere on the section |
| bending moment $M$ | $\sigma = Mc/I$ | the outer fibers farthest from the neutral axis |
| torque $T$ | $\tau = Tr/J$ | the whole outer surface |
| shear force $V$ | $\tau = VQ/(Ib)$ | the neutral axis; zero at the outer fibers |

Here $A$ is the area, $c$ the distance from the neutral axis to the outer
fiber, $I$ the second moment of area, $r$ the radius of the point, $J$ the polar
second moment of area, $Q$ the first moment about the neutral axis of the area
beyond the point, and $b$ the width of the section there (Lectures 5 and 6).

![Three views of a solid round cross section. Bending: the stress varies linearly across the section, tension at the bottom and compression at the top, zero on the dashed neutral axis. Torsion: shear arrows run around the outer surface, the same size everywhere. Transverse shear: a parabolic distribution that is largest on the neutral axis and zero at the top and bottom. Point A is at the bottom and point B on the neutral axis at the side.](figures/l8-section-map.png)

*Where each stress is largest on a solid round section. The dashed line is
the neutral axis. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

So a round shaft has only two kinds of candidate point. At an outer fiber
(**point A**) bending is largest and adds to the torsional shear, and the
transverse shear is zero. On the neutral axis at the surface (**point B**)
bending is zero, and the transverse shear adds to the torsional shear on the
side where the two point the same way. Work out both, then compare.

Stresses add only at the same point and on the same face. The largest bending
stress (at A) and the largest transverse shear stress (at B) never act on the
same element, so they are never added.

## The stress element at a surface point

Put the element on the surface at the candidate point, with $x$ along the
shaft's axis and $y$ around the circumference. The outer surface carries no
load, so the stresses on the face normal to it are zero. That direction is
therefore a principal direction with a principal stress of zero, and the two
in-plane principal stresses come from Mohr's circle for $\sigma_x$, $\sigma_y$
and $\tau_{xy}$ ([§3-6, p. 102][S3-6]). This is plane stress
([§3-5, p. 101][S3-5]), but the third principal stress, zero, still counts
when you look for the largest shear.

The sign of $\tau_{xy}$ follows the torque's direction and the side of the
shaft. Reversing it mirrors the principal directions and leaves the principal
stresses unchanged.

## Three principal stresses and the largest shear

Rank all three principal stresses, the zero included, as
$\sigma_1 \ge \sigma_2 \ge \sigma_3$. Every pair of them defines a Mohr's
circle, and the largest shear stress at the point is the radius of the
biggest circle ([§3-7, p. 109][S3-7]; see the three circles in
[Figure 3-14, p. 110][F3-14]):

$$
\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}
$$

It matters because ductile metals, most machine steels among them, yield by
slipping on the planes where the shear stress is largest, so $\tau_{\max}$ is
the number a yield check on a ductile part starts from.

Two cases cover almost every point on an unloaded surface:

- **The in-plane principal stresses have opposite signs** (a shaft in
  bending and torsion). The zero falls between them, the in-plane circle is
  the biggest one, and $\tau_{\max}$ equals the in-plane radius $R$.
- **They have the same sign** (the outer surface of a pressurized wall, a
  plate bent in two directions). The zero is $\sigma_3$ (or $\sigma_1$ when both are
  compressive), the biggest circle runs from zero to the largest stress, and
  $\tau_{\max}$ is larger than $R$. It acts on planes at 45° to the surface,
  through the thickness, which the in-plane circle never shows.

## The equations

Normal stress at the outer fibers of a section carrying an axial force and a
bending moment ([§3-9, p. 112][S3-9]; [§3-10, p. 114][S3-10]):

$$
\sigma_x = \frac{F_a}{A} \pm \frac{M c}{I}
\qquad
\text{solid round: } A = \frac{\pi d^2}{4},\quad
I = \frac{\pi d^4}{64},\quad c = \frac{d}{2}
$$

Shear stress from torsion ([Eq. (3-37), p. 127][E3-37]), and its value at
the surface of a solid round shaft ([Eq. (3-40)][E3-40]):

$$
\tau = \frac{T r}{J}
\qquad
\tau\big|_{r = d/2} = \frac{16 T}{\pi d^3}
$$

Largest transverse shear stress on a solid round section, on the neutral
axis ([Table 3-1, p. 121][T3-1]):

$$
\tau_{V} = \frac{4V}{3A}
$$

Mohr's circle and the in-plane principal stresses
([Eq. (3-13), p. 104][E3-13]; [Eq. (3-14), p. 104][E3-14]):

$$
C = \frac{\sigma_x + \sigma_y}{2}
\qquad
R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}
\qquad
\tan 2\phi_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}
$$

The in-plane principal stresses are $C + R$ and $C - R$; with the zero they
are ranked as $\sigma_1 \ge \sigma_2 \ge \sigma_3$.

Here $F_a$ is the axial force (N), $A$ the area (mm²), $M$ the bending moment
(N mm), $I$ the second moment of area about the neutral axis (mm⁴), $c$ the
distance from the neutral axis to the outer fiber (mm), $T$ the torque (N mm), $r$
the radius of the point (mm), $J$ the polar second moment of area (mm⁴), $V$
the shear force (N), $d$ the diameter (mm), and $\tau_V$ the transverse shear
stress. With forces in N and lengths in mm, stresses come out in MPa. The
other symbols are on the [notation page](../../course/notation.md).

**When they apply.** The beam and torsion formulas hold for a straight member
of constant section, away from the loads' points of application and from
fillets, holes and keyways (Lecture 7 deals with those), and below the yield
strength. $\tau = Tr/J$ holds for round sections only. Ranking with a zero
principal stress holds at an unloaded surface.

## Example 1: a go-kart rear axle at its outboard bearing

![Model of a go-kart live rear axle: a solid steel axle runs through a flange bearing; outboard of the bearing a wheel with a tire is fixed to the axle, and inboard a chain sprocket drives it. An upward arrow marks the 1.0 kN ground force at the tire, 150 mm outboard of the bearing.](figures/l8-ex1-gokart-axle.png)

*Live rear axle of a go-kart at the outboard bearing. The sprocket drives the
axle; the tire carries the kart's weight. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l8-ex1-gokart-axle.step)).*

**Given.** A solid steel axle, $d = 25$ mm. The ground pushes up on the tire
with $F = 1.0$ kN, at the tire's center plane, 150 mm outboard of the bearing.
The chain delivers a torque $T = 100$ N m to this wheel through the axle.
Take the bearing as a simple support; the critical section is at the
bearing, where the overhang's moment is largest.

**Find.** The critical point on that section, the three principal stresses
and the largest shear stress there.

**Solution.**

1. Internal loads at the bearing: $V = 1.0$ kN,
   $M = (1000\ \text{N})(150\ \text{mm}) = 150\ \text{N m}$ and
   $T = 100\ \text{N m}$. The upward force on the overhang sags it, so the
   bottom fiber is in tension: that is point A.
2. Bending stress at A:
   $\sigma_x = \dfrac{32M}{\pi d^3} = \dfrac{32(150 \times 10^3\ \text{N mm})}{\pi (25\ \text{mm})^3} = 97.8\ \text{MPa}$
3. Torsional shear at A:
   $\tau_{xy} = \dfrac{16T}{\pi d^3} = \dfrac{16(100 \times 10^3\ \text{N mm})}{\pi (25\ \text{mm})^3} = 32.6\ \text{MPa}$,
   taken positive for this torque's direction. $\sigma_y = 0$, and the
   transverse shear is zero at the outer fiber.
4. Mohr's circle: $C = 97.8/2 = 48.9\ \text{MPa}$ and
   $R = \sqrt{48.9^2 + 32.6^2} = 58.8\ \text{MPa}$, so
   $C + R = 107.7\ \text{MPa}$ and $C - R = -9.9\ \text{MPa}$.
5. Ranked with the zero: $\sigma_1 = 107.7$ MPa, $\sigma_2 = 0$,
   $\sigma_3 = -9.9$ MPa, and
   $\tau_{\max} = (107.7 - (-9.9))/2 = 58.8\ \text{MPa}$, equal to $R$
   because the in-plane principal stresses have opposite signs.
   $\tan 2\phi_p = 2(32.6)/97.8$ gives $\phi_p = 16.8°$ from the axis to
   $\sigma_1$.
6. Point B, on the neutral axis at the side: $\sigma_x = 0$; the transverse
   shear is $\tau_V = 4V/(3A) = 4(1000)/(3 \times 490.9) = 2.7\ \text{MPa}$,
   which adds to the torsional shear on one side, $32.6 + 2.7 = 35.3$ MPa.
   That is pure shear, so $\sigma_1 = 35.3$ MPa and $\tau_{\max} = 35.3$ MPa.
7. **Critical point: A, the bottom of the axle at the bearing**, with
   $\sigma_1 = 107.7$ MPa and $\tau_{\max} = 58.8$ MPa, larger than at B on
   both counts.

![Stress element at point A with sigma_x = 97.8 MPa and tau_xy = 32.6 MPa, and its three Mohr's circles: the in-plane circle from -9.9 to 107.7 MPa is the largest, with tau_max = 58.8 MPa at its top; two small dashed circles join the zero principal stress to each end](figures/l8-ex1-gokart-mohr.png)

*The element at A and its three Mohr's circles, clockwise shear plotted up.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Example 2: the wall of an air-compressor tank

![Model of a horizontal air-compressor receiver tank on two saddles. Gauges G1 and G2 both sit on the shell between the saddles; G1 is aligned with the tank and G2 is turned 30 degrees. Arrows show the x axis along the tank and y around it.](figures/l8-ex2-air-tank.png)

*Receiver tank of a shop air compressor with two strain-gauge rosettes on its
outer surface. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l8-ex2-air-tank.step)).*

**Given.** The tank's shell has a mean diameter of 300 mm and a 1.8 mm steel
wall, and the tank runs at 1.2 MPa. Converted to stress, the rosettes read:

- G1, on the shell between the saddles, with $x$ along the tank and $y$
  around it: $\sigma_x = 50$ MPa, $\sigma_y = 100$ MPa, $\tau_{xy} = 0$.
- G2, also on the shell between the saddles, bonded with its $x$ axis turned
  30° counterclockwise from the tank's axis, seen from outside:
  $\sigma_x = 62.5$ MPa, $\sigma_y = 87.5$ MPa, $\tau_{xy} = 21.7$ MPa.

**Find.** The largest shear stress in the wall at each gauge, and the planes
it acts on.

**Solution.**

1. Check G1 against the thin-wall formulas. Pressure in a closed cylinder
   stretches the wall around its circumference, the **hoop stress**, and
   along its axis, the **axial stress**. For a thin wall they are $pr/t$ and
   $pr/(2t)$, where $p$ is the pressure (MPa), $r$ the mean radius (mm) and
   $t$ the wall thickness (mm). Shigley gives them in
   [§3-14, p. 138][S3-14], and Week 10 derives them; here they only confirm
   G1. The hoop stress is $pr/t = (1.2)(150)/1.8 = 100$ MPa and the axial
   stress is half of it, 50 MPa. The gauge agrees.
2. The outer surface is unloaded, so the radial direction is principal with
   zero stress.
3. G1: $\tau_{xy} = 0$, so $x$ and $y$ are already principal. Ranked:
   $\sigma_1 = 100$ MPa, $\sigma_2 = 50$ MPa, $\sigma_3 = 0$.
4. G1: $\tau_{\max} = (100 - 0)/2 = 50\ \text{MPa}$, on planes at 45° between
   the hoop direction and the radial direction. The in-plane circle alone
   gives only $R = (100 - 50)/2 = 25$ MPa, half the true value.
5. G2: $C = (62.5 + 87.5)/2 = 75$ MPa and
   $R = \sqrt{(-12.5)^2 + 21.7^2} = 25.0$ MPa, so $C + R = 100.0$ MPa and
   $C - R = 50.0$ MPa: the same principal stresses as at G1. Both rosettes sit
   in the same stress field, and G2 only reads it in turned axes, so its
   shear reading is not a new load. $\tan 2\phi_p = 2(21.7)/(62.5 - 87.5)$
   gives $\phi_p = -30°$: the 50 MPa direction lies back along the tank's
   axis.
6. G2 ranked: $\sigma_1 = 100.0$ MPa, $\sigma_2 = 50.0$ MPa, $\sigma_3 = 0$,
   and $\tau_{\max} = 100.0/2 = 50.0\ \text{MPa}$, through the thickness,
   against an in-plane $R$ of 25.0 MPa.
7. **Largest shear: 50 MPa at both gauges, on planes at 45° to the surface,
   through the thickness.** At the outer surface of a pressurized wall both
   in-plane stresses are tensile, so the largest shear comes from the circle
   through zero. At the inner surface the pressure itself is the third
   principal stress, $\sigma_3 = -1.2$ MPa, and
   $\tau_{\max} = (100 + 1.2)/2 = 50.6$ MPa there, about 1 percent more.

![Two three-circle Mohr's diagrams. G1: the in-plane circle from 50 to 100 MPa has radius 25, with the x and y points at its ends; the largest circle runs from 0 to 100 with tau_max = 50 MPa. G2, turned 30 degrees: the same circles, with the x point at 62.5 MPa below the axis and the y point at 87.5 MPa above it, joined by a diameter.](figures/l8-ex2-tank-mohr.png)

*Three Mohr's circles at each gauge; the solid circle is the in-plane one, and
the turned gauge's $x$ and $y$ points sit on the same circle.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** At a point on the surface of a part, Mohr's circle gives in-plane
principal stresses of $-30$ and $-90$ MPa. What are $\sigma_1$, $\sigma_2$,
$\sigma_3$ and $\tau_{\max}$?

??? note "Answer"
    The unloaded surface adds a principal stress of zero, which is now the
    largest: $\sigma_1 = 0$, $\sigma_2 = -30$ MPa, $\sigma_3 = -90$ MPa. Then
    $\tau_{\max} = (0 - (-90))/2 = 45$ MPa, on planes at 45° to the surface,
    while the in-plane radius is only 30 MPa.

**2.** In Example 1 the kart drops off a curb and the ground force on the tire
briefly triples, to 3.0 kN, with the same torque. Find $\sigma_1$ and
$\tau_{\max}$ at A, and check that A still governs.

??? note "Answer"
    $M = 450$ N m, so $\sigma_x = 293.4$ MPa with $\tau_{xy} = 32.6$ MPa.
    $C = 146.7$ MPa and $R = 150.3$ MPa, so $\sigma_1 = 296.9$ MPa and
    $\tau_{\max} = 150.3$ MPa. At B, $\tau_V = 8.1$ MPa and the shear is
    $32.6 + 8.1 = 40.7$ MPa. A governs by a wider margin than before,
    because bending grows with the force and torsion does not.

**3.** For Example 1, a classmate adds $4V/(3A)$ to the torsional shear at
point A. What is wrong?

??? note "Answer"
    The transverse shear stress is zero at the outer fiber, where A is; it
    is largest on the neutral axis, at B. Stresses add only at the same
    point and on the same face, so at A the shear is the torsional shear
    alone, and $4V/(3A)$ belongs to the check at B.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Axial and bending stress | $\sigma_x = \dfrac{F_a}{A} \pm \dfrac{Mc}{I}$ | normal stress at the outer fibers | straight member, constant section, elastic |
| Bending, solid round | $\sigma = \dfrac{32M}{\pi d^3}$ | stress at the outer fiber | as above |
| Torsion, Shigley Eq. (3-37) | $\tau = \dfrac{Tr}{J}$ | shear at radius $r$ | round section, elastic |
| Torsion at the surface, Eq. (3-40) | $\tau = \dfrac{16T}{\pi d^3}$ | shear at the surface of a solid round shaft | as Eq. (3-37) |
| Transverse shear, solid round, Table 3-1 | $\tau_V = \dfrac{4V}{3A}$ | shear on the neutral axis | largest value; zero at the outer fibers |
| Mohr's circle, Eqs. (3-13) and (3-14) | $C \pm R$, $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}$ | in-plane principal stresses and directions | plane stress |
| Largest shear | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | the biggest of the three circles | rank all three, the zero included ([§3-7, p. 109][S3-7]) |

Symbols: $F_a$ axial force, $M$ bending moment, $T$ torque, $V$ shear force,
$A$ area, $I$ second moment of area, $J$ polar second moment of area, $c$
distance from the neutral axis to the outer fiber, $r$ radius, $d$ diameter, $C$ and $R$ center
and radius of the in-plane circle, $\sigma_1 \ge \sigma_2 \ge \sigma_3$ the
principal stresses.

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[E3-40]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/42[data-uuid-cd586822889c4b1eb0b95ee1016b10a7]/6[data-uuid-4c96ef1deb9744e58f3e6dc30919d618]/2[data-uuid-fde9eb1d7dcc4b42a1ba1e93a98ef34e]/2[data-uuid-46ccba9a0fb8498ab0e39f958e35d135]/2/2/4[data-uuid-ea62141ff2494e2381758c5f53db4af0]
[F3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/14[data-uuid-7772f7e9cc254d22b99df521ea8f95ea]/4/2[data-uuid-e01b6261ae9e493b983b3e5682be0c70]/4/1:5[hr%E2%80%99%2Cs%20c]
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
