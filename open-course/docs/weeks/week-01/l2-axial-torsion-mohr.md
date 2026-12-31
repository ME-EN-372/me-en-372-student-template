# L2: Axial and torsional stress, and Mohr's circle

**Pre-class (required):** step through the
[L2 presentation](slides/l2-stress-review-pre-class.html){target=_blank} and
read Shigley [§3-9, p. 112][S3-9], uniformly distributed stresses;
[§3-12, p. 126][S3-12], torsion; [§3-5, p. 101][S3-5], Cartesian stress
components; and [§3-6, p. 102][S3-6], Mohr's circle for plane stress,
including [Figure 3-12, p. 106][F3-12]. Optional: [§3-7, p. 109][S3-7],
general three-dimensional stress, which
[L8](../week-04/l8-critical-point.md) uses.

## What you already know

From mechanics of materials: the normal stress in a bar loaded along its
axis, the shear stress in a round shaft in torsion, and how the stresses at a
point change when the element is turned, drawn as Mohr's circle. Shigley's
worked [Examples 3-11 to 3-15, pp. 129 to 135][X3-11] (torsion) and
[Examples 3-4, p. 104][X3-4] and [3-5, p. 107][X3-5] (Mohr's circle) review
them. This lecture keeps only what later weeks use, and spends the time on
two questions a designer asks about every part: **where is the stress
largest, and which way does it act there?**

## The idea: find the critical point, then turn the element

**Where.** In a bar loaded along its axis, the average stress on a cut is
$F/A$, so it is largest on the cut with the least material: the net section
through a hole, as in L1's
[jack stand](l1-course-introduction.md#example-2-sizing-the-post-of-a-jack-stand).
Right at the edge of the hole the stress peaks above that average;
[L7](../week-03/l7-stress-concentrations.md) takes that up.
In a round shaft in torsion, the shear stress grows in proportion to the
distance from the axis, so the **critical point** is on the surface of the
smallest diameter. The material near the axis carries little torque, which is
why drive shafts are often tubes.

**Which way.** At a point on a free surface nothing pushes on the outer face,
so the stresses lie in the plane of the surface: **plane stress**, described
by $\sigma_x$, $\sigma_y$ and $\tau_{xy}$ on a small square element
([§3-5, p. 101][S3-5]). Turn the square by an angle $\phi$ and the same state
of stress shows different numbers on its faces. Two directions, 90 degrees
apart, carry the largest and smallest normal stress and no shear: the
**principal directions**, with the in-plane **principal stresses** $\sigma_A$
and $\sigma_B$. The largest in-plane shear acts on faces 45 degrees from them.

A designer needs the turned element for two reasons. Many parts have a weak
plane at an angle to the load: a weld, a glue line, the grain of wood, the
layers of a 3D print. And the failure theories of Week 7 compare the
principal stresses, not $\sigma_x$ and $\tau_{xy}$, with the material's
strength. A brittle material cracks across $\sigma_A$, the largest tension,
which is why chalk
twisted to failure breaks on a 45 degree helix (Lab 2).

## The equations

Axial stress ([§3-9, p. 112][S3-9]):

$$
\sigma = \frac{F}{A}
$$

Torsional shear stress in a round shaft, and its largest value, at the
surface ([Eq. (3-37), p. 127][E3-37]):

$$
\tau = \frac{T r}{J}
$$

Polar second moment of area of a solid round section ([Eq. (3-38)][E3-38]):

$$
J = \frac{\pi d^4}{32}
$$

and of a hollow one, the solid outside less the bore:

$$
J = \frac{\pi\left(d_o^4 - d_i^4\right)}{32}
$$

For a solid shaft these combine to $\tau_{\max} = 16T/(\pi d^3)$
([Eq. (3-40)][E3-40]).

Stresses on a face whose normal is turned $\phi$ counterclockwise from $x$
([Eq. (3-8), p. 103][E3-8], and the shear equation beside it on p. 103):

$$
\sigma = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\phi + \tau_{xy}\sin 2\phi
$$

$$
\tau = -\frac{\sigma_x - \sigma_y}{2}\sin 2\phi + \tau_{xy}\cos 2\phi
$$

Principal directions ([Eq. (3-13), p. 104][E3-13]):

$$
\tan 2\phi_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}
$$

Mohr's circle ([§3-6, p. 104][S3-6]). Its center:

$$
C = \frac{\sigma_x + \sigma_y}{2}
$$

Its radius:

$$
R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}
$$

The in-plane principal stresses, where the circle crosses the $\sigma$ axis
([Eq. (3-14), p. 104][E3-14]):

$$
\sigma_A,\ \sigma_B = C \pm R
$$

The largest in-plane shear, at the top and bottom of the circle:

$$
\tau_{\max,\,\text{in-plane}} = R
$$

Here $F$ is the axial force (N), $A$ the area (mm²), $T$ the torque (N mm),
$r$ the distance from the shaft's axis (mm), $d$, $d_o$ and $d_i$ the
diameter and the outside and inside diameters (mm), $\sigma_x$, $\sigma_y$
and $\tau_{xy}$ the stresses on the $x$ and $y$ faces (MPa), and $\phi$ the
angle of the turned face. The signs follow the
[notation page](../../course/notation.md): tension is positive, and
$\tau_{xy}$ is positive when it acts in $+y$ on the $+x$ face. On Mohr's
circle, shear that turns the element clockwise is plotted up
([shear convention for Mohr's circle, §3-6, p. 106][SC3-6]), so an angle of
$2\phi$ on the circle is an angle $\phi$ on the part, in the same sense.

**When they apply.** $\sigma = F/A$ needs the load to pass through the
centroid and the cut to be away from ends, holes and shoulders. $\tau = Tr/J$
holds for round sections (solid or hollow) in the elastic range; any other
section warps and needs its own formula. The transformation equations and
Mohr's circle hold for any plane stress state, elastic or not. At a free
surface the third principal stress is zero. The course calls the two
in the plane $\sigma_A \ge \sigma_B$ (Shigley's [§3-6, p. 102][S3-6] writes them
$\sigma_1$ and $\sigma_2$) and keeps $\sigma_1 \ge \sigma_2 \ge \sigma_3$ for all three
ranked with that zero, as on the notation page and in
[L8](../week-04/l8-critical-point.md). The largest shear overall can exceed
$R$ when $\sigma_A$ and $\sigma_B$ have the same sign ([§3-7, p. 109][S3-7]); L8 covers that
case.

## Example 1: a bolt shank during tightening

![CAD model of a hex bolt with a plain shank clamping two steel flanges, cut in half to show the shank inside the holes, with a nut on the far side](figures/l2-ex1-bolt.png)

*A bolt with a plain 12 mm shank clamping two flanges, cut away to show the
shank. CAD model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l2-ex1-bolt.step)).*

**Given.** An M12 bolt has a plain shank 12.0 mm in diameter. As the wrench
stops, the shank carries a preload of $F = 30$ kN in tension and a torque of
$T = 35$ N m: the part of the wrench torque that turns the threads, both to
climb their lead and to overcome their friction. Friction under the bolt's
head does not twist the shank. Take $x$ along the bolt's axis and $y$ around its
circumference, on an element at the shank's surface; the torque's sense makes
$\tau_{xy}$ positive on that element.

**Find.** The stress element at the critical point, the principal stresses
and their direction, and the largest in-plane shear.

**Solution.**

1. Axial stress: $A = \dfrac{\pi(12.0\ \text{mm})^2}{4} = 113.1\ \text{mm}^2$, so
   $\sigma_x = \dfrac{30\,000\ \text{N}}{113.1\ \text{mm}^2} = 265.3\ \text{MPa}$.
2. Torsional shear at the surface:
   $\tau_{xy} = \dfrac{16T}{\pi d^3} = \dfrac{16(35\,000\ \text{N mm})}{\pi(12.0\ \text{mm})^3} = 103.2\ \text{MPa}$.
   It is largest at the surface, and $\sigma_x$ is the same everywhere on the
   cut, so every point on the shank's surface is a critical point.
3. Nothing pushes around the circumference, so $\sigma_y = 0$, and the outer
   face is free: plane stress.
4. Mohr's circle: $C = \dfrac{265.3 + 0}{2} = 132.6\ \text{MPa}$ and
   $R = \sqrt{132.6^2 + 103.2^2} = 168.0\ \text{MPa}$.
5. Principal stresses: $\sigma_A = C + R = 300.7\ \text{MPa}$ and
   $\sigma_B = C - R = -35.4\ \text{MPa}$. The largest in-plane shear is
   $R = 168.0$ MPa. Ranked with the free surface's zero, the three are
   $\sigma_1 = 300.7$, $\sigma_2 = 0$ and $\sigma_3 = -35.4$ MPa.
6. Direction: $\tan 2\phi_p = \dfrac{2(103.2)}{265.3 - 0} = 0.778$, so
   $2\phi_p = 37.9°$ and $\phi_p = 18.9°$ counterclockwise from the axis.
   Eq. (3-8) with $2\phi = 37.9°$ gives
   $132.6 + 132.6\cos 37.9° + 103.2\sin 37.9° = 300.6$ MPa, which is
   $\sigma_A$ to rounding, so that direction carries $\sigma_A$, not
   $\sigma_B$.

![The shank element with 265 MPa tension along x and 103 MPa shear, Mohr's circle with center 133 and radius 168 MPa crossing the axis at 301 and -35 MPa, and the principal element turned 18.9 degrees counterclockwise](figures/l2-ex1-bolt-mohr.png)

*The shank element, its Mohr's circle (clockwise shear plotted up) and the
principal element. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** $\sigma_A + \sigma_B = 300.7 - 35.4 = 265.3$ MPa
$= \sigma_x + \sigma_y$, which catches a slip in $C$ or $R$.

**The critical result:** while the wrench is on, the largest normal stress in
the shank is $\sigma_A = 301$ MPa, 13 percent above the $F/A$ that a
preload calculation alone gives, on planes turned 18.9 degrees from the axis.
The threads are worse again, with less area and a notch at each root;
Chapter 8 sizes bolts on the threaded section.

## Example 2: the layers of a 3D-printed link

![CAD model of a flat link with a pin eye at each end, printed in layers that run at an angle across the strap, with a tensile force F at each eye](figures/l2-ex2-printed-link.png)

*A 3D-printed tension link. The stripes show the printed layers, drawn
thicker than real 0.2 mm layers. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l2-ex2-printed-link.step)).*

**Given.** A link printed in PLA (polylactic acid, the most common
3D-printing plastic) carries $F = 480$ N of tension between two
pins. Its strap is 12 mm wide and 8 mm thick. It was printed standing on the
bed, tilted 30 degrees from vertical, so the normal to every layer interface
is at $\phi = 30°$ counterclockwise from the link's axis. The bond between layers is weaker
than the plastic within a layer.

**Find.** The normal and shear stress across the layer interfaces, and the
print orientation that loads them least.

**Solution.**

1. Away from the eyes the strap is in uniaxial tension:
   $\sigma_x = \dfrac{480\ \text{N}}{(12\ \text{mm})(8\ \text{mm})} = 5.00\ \text{MPa}$,
   with $\sigma_y = \tau_{xy} = 0$.
2. Mohr's circle passes through $(5.00, 0)$ and $(0, 0)$:
   $C = 2.50$ MPa and $R = 2.50$ MPa.
3. On the layer interface, $\phi = 30°$:
   $\sigma = 2.50 + 2.50\cos 60° = 3.75\ \text{MPa}$ and
   $\tau = -2.50\sin 60° = -2.17\ \text{MPa}$. The negative sign means the
   shear turns the element clockwise, so the point plots above the axis,
   60 degrees around the circle from $x$.
4. Other orientations, from the same circle: layers square to the axis
   ($\phi = 0$, printed upright) carry the full 5.00 MPa straight across the
   bond; at $\phi = 45°$ the shear along the layers peaks at $R = 2.50$ MPa;
   layers along the axis ($\phi = 90°$, the link printed lying flat) carry
   neither.

![A strip of the link with the layer plane tilted so its normal n is 30 degrees from the axis, and Mohr's circle for 5.0 MPa uniaxial tension with the layer face at 2 phi = 60 degrees, at 3.75 MPa and 2.17 MPa clockwise](figures/l2-ex2-layer-mohr.png)

*The layer plane on the strap, and its point on Mohr's circle. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The face 90 degrees away has
$\sigma = 2.50 + 2.50\cos 240° = 1.25$ MPa, and $3.75 + 1.25 = 5.00$ MPa
$= \sigma_x + \sigma_y$.

**The critical result:** the tilted print puts 3.75 MPa of tension and
2.17 MPa of shear across its weakest planes. Printed lying flat, the same
link carries the load along its layers and none across them.

## Check yourself

**1.** In Example 1, a lubricated thread lets the same 30 kN preload be
reached with only $T = 20$ N m in the shank. What is $\sigma_A$ now?

??? note "Answer"
    $\tau_{xy} = 16(20\,000)/(\pi \cdot 12^3) = 58.9$ MPa, $C$ is still
    132.6 MPa, and $R = \sqrt{132.6^2 + 58.9^2} = 145.1$ MPa, so
    $\sigma_A = 277.8$ MPa: 5 percent above $F/A$ instead of 13 percent.

**2.** A solid steel shaft 30 mm in diameter is replaced by a tube with the
same outside diameter and a 20 mm bore, carrying the same torque. How much
does the surface shear stress rise, and how much lighter is the shaft?

??? note "Answer"
    $\tau$ scales as $1/J$ at the same $r$:
    $30^4/(30^4 - 20^4) = 810\,000/650\,000 = 1.25$, so the shear rises
    25 percent. The mass scales with the area:
    $(30^2 - 20^2)/30^2 = 0.56$, so the tube is 44 percent lighter.

**3.** In Example 1, turn the element 90 degrees on the part. Where does its
first face land on Mohr's circle, and what stresses act on it?

??? note "Answer"
    Half way around the circle, 180 degrees from the $x$ point: on the $y$
    point. That face carries $\sigma = 0$ and the 103.2 MPa shear, in the
    clockwise sense. Turning the element changes which face you look at, not
    the stress at the point.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Axial stress | $\sigma = \dfrac{F}{A}$ | normal stress on a cut | load through the centroid, away from ends, holes and shoulders |
| Torsional shear, Shigley Eq. (3-37) | $\tau = \dfrac{T r}{J}$ | shear at radius $r$; largest at the surface | round sections, elastic |
| Polar second moment, Eq. (3-38) | $J = \dfrac{\pi d^4}{32}$, or $\dfrac{\pi(d_o^4 - d_i^4)}{32}$ hollow | $J$ for the torsion formula | solid or hollow round sections |
| Surface shear, solid shaft, Eq. (3-40) | $\tau_{\max} = \dfrac{16T}{\pi d^3}$ | shortcut for a solid round shaft | as Eq. (3-37) |
| Stress on a turned face, Eq. (3-8) and p. 103 | $\sigma = C + \dfrac{\sigma_x - \sigma_y}{2}\cos 2\phi + \tau_{xy}\sin 2\phi$; $\tau = -\dfrac{\sigma_x - \sigma_y}{2}\sin 2\phi + \tau_{xy}\cos 2\phi$ | the stresses on a weld, glue line or layer at angle $\phi$ | plane stress |
| Principal directions, Eq. (3-13) | $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}$ | the angle from $x$ to a principal direction; check which one with Eq. (3-8) | plane stress |
| In-plane principal stresses, Eq. (3-14) | $\sigma_A, \sigma_B = C \pm R$ | largest and smallest normal stress in the plane | plane stress |
| Mohr's circle center and radius | $C = \dfrac{\sigma_x + \sigma_y}{2}$, $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$ | drawing the circle; $R$ is the largest in-plane shear | plane stress; the absolute largest shear needs the third principal stress (L8) |

Symbols: $F$ axial force, $A$ area, $T$ torque, $r$ radius from the axis,
$J$ polar second moment of area, $d$ diameter, $\sigma$ and $\tau$ normal
and shear stress, $\phi$ angle of the turned face, $\phi_p$ principal angle,
$C$ and $R$ center and radius of Mohr's circle, $\sigma_A$ and $\sigma_B$
the in-plane principal stresses. All are on the
[notation page](../../course/notation.md).

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[E3-38]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370]
[E3-40]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/42[data-uuid-cd586822889c4b1eb0b95ee1016b10a7]/6[data-uuid-4c96ef1deb9744e58f3e6dc30919d618]/2[data-uuid-fde9eb1d7dcc4b42a1ba1e93a98ef34e]/2[data-uuid-46ccba9a0fb8498ab0e39f958e35d135]/2/2/4[data-uuid-ea62141ff2494e2381758c5f53db4af0]
[E3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]
[F3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/18[data-uuid-f28628dbc4004e53999e5711364693ef]/4/2[data-uuid-a32f37b29fa844fca38917ffb31c41e5]/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[SC3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/12[data-uuid-bef9b2a4466b416390c07346dc980d75]/2[data-uuid-3732cbbf128a4c9682e899af332aae6b]/2[data-uuid-43c0ca97ae7b465e9fad08ce94f8fb3f]/2/3:31[%20%20%20%2C%20%20]
[X3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/44[data-uuid-31a656d430d0b4f66a7df5d03173cd67]/22[data-uuid-a8b5de3b60844c1eb02d0097191e2ab3]/2[data-uuid-eddb1e956aae4111afee7404cf1acf2f]/1:10[%203%E2%80%93%2C11]
[X3-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]
[X3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935]
