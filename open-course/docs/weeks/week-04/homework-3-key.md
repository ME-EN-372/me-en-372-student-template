# Homework 3 key

For [Homework 3](homework-3.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it, and the
homework's opening, "Take every part as linear elastic, below its yield
strength," allows every stress formula used here. Small
differences from rounding (172.9 against 173.0 MPa) earn full credit; a
factor of 2 usually means $\pi d^3/16$ and $\pi d^3/32$ were swapped, or the
in-plane radius was reported where the largest shear needed the third
circle.

## Problem 1 (25 points)

**Answer:** with one hand, the top of the stem where it leaves the socket
carries $\sigma_1 = 295.2$ MPa and $\tau_{\max} = 172.9$ MPa (the bottom has
$\sigma_3 = -295.2$ MPa and the same $\tau_{\max}$). With two hands the stem
is in pure torsion, with $\sigma_1 = \tau_{\max} = 122.3$ MPa all around its
surface. Recommend two hands: they lower the largest normal stress by a
factor of 2.41 and the largest shear stress by a factor of 1.41.

**Assumptions.**

- Solid round section: "A four-way lug wrench is made of solid steel bar
  18 mm in diameter."
- The hand force follows from the torque: "Breaking the lug nut loose takes a
  torque of 140 N m" and "Each side arm reaches $a = 200$ mm from the stem's
  axis to the middle of the grip at its end."
- The socket is the only support: "the socket supplies whatever force and
  moment hold the wrench in equilibrium."
- No self-weight: "Neglect the wrench's weight."

**Solution.**

1. One hand: $F = T/a = (140 \times 10^3\ \text{N mm})/(200\ \text{mm}) = 700\ \text{N}$.
2. Along the stem the force at the arm's end gives the same torque,
   $T = Fa = 140$ N m, at every section, and a bending moment that grows
   toward the socket, so **the critical section is where the stem leaves the
   socket**. There $M = Fs = (700\ \text{N})(200\ \text{mm}) = 140\ \text{N m}$
   and $V = 700$ N. The stem bends down from the socket, so its top is in
   tension.
3. $\pi d^3 = \pi (18\ \text{mm})^3 = 18\,322\ \text{mm}^3$, so
   $\sigma_x = \dfrac{32M}{\pi d^3} = \dfrac{32(140 \times 10^3)}{18\,322} = 244.5\ \text{MPa}$
   and
   $\tau_{xy} = \dfrac{16T}{\pi d^3} = \dfrac{16(140 \times 10^3)}{18\,322} = 122.3\ \text{MPa}$.
4. Top of the stem: $C = 122.3$ MPa and $R = \sqrt{122.3^2 + 122.3^2} = 172.9$ MPa,
   so $\sigma_1 = 295.2$ MPa, $\sigma_2 = 0$, $\sigma_3 = -50.6$ MPa and
   $\tau_{\max} = 172.9$ MPa. The bottom is the mirror image:
   $\sigma_1 = 50.6$ MPa, $\sigma_3 = -295.2$ MPa, same $\tau_{\max}$.
5. Neutral axis: $\tau_V = 4V/(3A) = 4(700)/(3 \times 254.5) = 3.7$ MPa, so
   at most $122.3 + 3.7 = 125.9$ MPa there. The top and bottom govern.
6. Two hands: each force is $T/(2a) = 350$ N. The two forces are equal and
   opposite, so the socket supplies no force, and their bending moments about
   the section cancel. The stem carries $T = 140$ N m alone.
7. Pure shear at every surface point: $\tau_{xy} = 122.3$ MPa, so
   $\sigma_1 = 122.3$ MPa, $\sigma_3 = -122.3$ MPa and $\tau_{\max} = 122.3$ MPa.
8. Factors: $295.2/122.3 = 2.41$ on the largest normal stress and
   $172.9/122.3 = 1.41$ on the largest shear stress. **Two hands are
   better**, and they also stop the wrench tipping the socket off the nut.

![Two three-circle Mohr's diagrams. One hand, top of the stem: in-plane circle from -50.6 to 295.2 MPa, tau_max = 172.9 MPa. Two hands: pure shear, circle from -122.3 to 122.3 MPa, tau_max = 122.3 MPa.](figures/key-p1-mohr.png)

*Three Mohr's circles for each grip. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Because $s = a$, the bending stress is exactly twice the
torsional shear, so $R = \sqrt{\tau^2 + \tau^2} = \sqrt{2}\,\tau$ and
$\sigma_1 = (1 + \sqrt{2})\tau = 2.414 \times 122.3 = 295.2$ MPa, the same
number. [Eq. (3-8), p. 103][E3-8] at $\phi_p = 22.5°$ gives
$122.3 + 122.3\cos 45° + 122.3\sin 45° = 295.2$ MPa as well.

| Checklist | Points |
|---|---:|
| Free-body diagram of the wrench with the hand force and the socket's force, moment and torque | 4 |
| $F = 700$ N, and $M = T = 140$ N m at the socket, named as the critical section | 4 |
| $\sigma_x = 244.5$ MPa and $\tau_{xy} = 122.3$ MPa, in symbols first | 4 |
| One hand: $\sigma_1 = 295.2$ MPa, $\tau_{\max} = 172.9$ MPa, at the top (and bottom) | 5 |
| Two hands: pure torsion, $\sigma_1 = \tau_{\max} = 122.3$ MPa | 4 |
| Recommendation, with the factors 2.41 and 1.41 | 4 |

## Problem 2 (25 points)

**Answer:** a crack will start at the two ends of the hole's diameter that
lies at **131.9° from the shaft's axis** (perpendicular to $\sigma_A$, which
is at 41.9°), where the edge carries **171.5 MPa** of tension, tangent to the
edge. That is **3.80 times** the plain shaft's $\sigma_1 = 45.1$ MPa. Both
angles are measured counterclockwise from the axis, as seen from outside the
shaft; $-48.1°$ names the same diameter and is equally right.

**Assumptions.**

- Flat-plate model: "treat the wall around it as a wide flat plate, loaded far
  from the hole by the stresses at the shaft's outside surface."
- The axial tension acts at the hole: "In that length a radial oil hole 3 mm
  in diameter is drilled through the wall".
- No bending stress at the hole: "The bending moment at the hole is small
  enough to neglect."
- Sign of the shear: "the torque's direction makes $\tau_{xy}$ positive
  there".
- The peak formula: "the tangential stress at the edge of the hole peaks at
  $3\sigma_A - \sigma_B$."

**Solution.**

1. $A = \dfrac{\pi(40^2 - 32^2)}{4} = 452.4\ \text{mm}^2$, so
   $\sigma_x = \dfrac{4000\ \text{N}}{452.4\ \text{mm}^2} = 8.84\ \text{MPa}$.
2. $J = \dfrac{\pi(40^4 - 32^4)}{32} = 148\,384\ \text{mm}^4$
   ([Eq. (3-38)][E3-38]), so at the outside surface
   $\tau_{xy} = \dfrac{Tr}{J} = \dfrac{(300 \times 10^3)(20)}{148\,384} = 40.44\ \text{MPa}$
   ([Eq. (3-37), p. 127][E3-37]).
3. $C = 4.42$ MPa and $R = \sqrt{4.42^2 + 40.44^2} = 40.68$ MPa, so the
   in-plane principal stresses are $\sigma_A = 45.10$ MPa and
   $\sigma_B = -36.26$ MPa.
4. $\tan 2\phi_p = \dfrac{2(40.44)}{8.84} = 9.15$, so $\phi_p = 41.9°$
   counterclockwise, seen from outside the shaft, from the axis to $\sigma_A$
   ([Eq. (3-13), p. 104][E3-13]). [Eq. (3-8), p. 103][E3-8] at 41.9°
   returns 45.10 MPa, so this is the $\sigma_A$ direction.
5. Peak: $3\sigma_A - \sigma_B = 3(45.10) - (-36.26) = 171.5\ \text{MPa}$,
   pointing along $\sigma_A$, at the ends of the diameter perpendicular to
   it: $41.9° + 90° = 131.9°$ from the axis, on both sides of the hole. The
   same diameter is at $131.9° - 180° = -48.1°$.
6. In the plain shaft the free surface adds a zero, so $\sigma_1 = 45.10$ MPa
   and the ratio is $171.5/45.10 = 3.80$.
7. The most compressive edge stress, $3\sigma_B - \sigma_A = -153.9$ MPa,
   sits at the ends of the diameter along $\sigma_A$. Compression does not
   open a crack, so the tensile peak at 131.9° is where one starts.

![Plot of the tangential stress at the edge of the hole against the angle from the sigma_A direction: a cosine curve with peaks of 171.5 MPa at 90 and 270 degrees and troughs of -153.9 MPa at 0, 180 and 360 degrees; a dashed line marks sigma_A = 45.1 MPa](figures/key-p2-hole.png)

*Tangential stress around the edge of the hole, from the flat-plate solution.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The problem's formula has two limits that bracket the
answer. In pure torsion $\sigma_A = -\sigma_B = \tau$, so
$3\sigma_A - \sigma_B = 3\tau + \tau = 4\tau = 4(40.44) = 161.7$ MPa; in pure
tension $\sigma_B = 0$ and it is $3\sigma$, the $K_t = 3$ of Lecture 7. This
shaft is mostly in torsion with a little tension, and 171.5 MPa lies just
above 161.7 MPa.
The torsional shear checks a second way: the thin-wall value at the mean
radius, $T/(2\pi r_m^2 t) = 300 \times 10^3/(2\pi (18)^2 (4)) = 36.8$ MPa,
is 1.2 percent above $Tr_m/J = 36.4$ MPa, and scaling $Tr/J$ from
$r = 18$ to 20 mm gives the 40.4 MPa used above.

| Checklist | Points |
|---|---:|
| $\sigma_x = 8.84$ MPa and $\tau_{xy} = 40.44$ MPa at the outside surface, with $A$ and $J$ | 6 |
| $\sigma_A = 45.10$ MPa, $\sigma_B = -36.26$ MPa and $\phi_p = 41.9°$ | 6 |
| Peak $3\sigma_A - \sigma_B = 171.5$ MPa | 5 |
| Where: tangent to the edge, at 131.9° from the axis (or $-48.1°$, the same diameter) | 4 |
| Ratio 3.80 to the plain shaft's $\sigma_1$ | 4 |

## Problem 3 (35 points)

**Answer:** the most highly stressed material is at the **base of the post, on
the windward and leeward faces**, which tie on the largest shear. On the
windward face $\sigma_1 = 128.4$ MPa, $\sigma_2 = 0$, $\sigma_3 = -6.6$ MPa
and $\tau_{\max} = 67.5$ MPa; on the leeward face the signs reverse, with
$\sigma_1 = 6.6$ MPa, $\sigma_3 = -128.4$ MPa and the same $\tau_{\max}$. The
wind can blow from either side, so either face earns full credit; the
windward face carries the largest tension.

**Given.** A steel tube, outside diameter 60 mm and wall 4 mm (inside
diameter 52 mm), welded to a base plate. $F = 450$ N, horizontal and normal to
the sign, at the sign's center, $h = 2.5$ m above the base and $e = 1.2$ m
from the post's axis.

**Find.** The critical section and point in the post, and $\sigma_1$,
$\sigma_2$, $\sigma_3$ and $\tau_{\max}$ there.

**Sketch.**

![Free-body diagram of the post, arm and sign cut just above the base plate: the 450 N wind force on the sign, 2.5 m up and 1.2 m out, and at the cut a shear force V opposite the wind, a bending moment M and a torque T about the post's axis, each drawn as an arrow, with double heads for the moments](figures/key-p3-fbd.png)

*Free-body diagram above the base. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- Only the wind on the sign: "Neglect the weights of the post, arm and sign,
  and the wind on the post and arm."
- A single force at a known point: "It acts at the sign's center,
  $h = 2.5$ m above the base plate and $e = 1.2$ m from the post's axis".
- A steady load: "Treat the design wind as a steady load."
- A cantilever fixed at the base: "welded to a base plate".
- Nominal tube stresses: "Use the nominal stresses in the tube; the weld is
  checked separately."

**Equations.** $\sigma = Mc/I$ ([§3-10, p. 114][S3-10]);
$\tau = Tr/J$ ([Eq. (3-37), p. 127][E3-37]) with
$J = \pi(d_o^4 - d_i^4)/32$ ([Eq. (3-38)][E3-38]) and $I = J/2$;
$\tau = VQ/(Ib)$ ([§3-11, p. 118][S3-11]), with $Q$ the first moment of the
area beyond the cut about the neutral axis and $b$ the width cut; $C \pm R$
([Eq. (3-14), p. 104][E3-14]); $\tau_{\max} = (\sigma_1 - \sigma_3)/2$
([§3-7, p. 109][S3-7]). Here $d_o$ and $d_i$ are the outside and inside
diameters.

**Solve.**

1. Cut just above the base and keep the upper part: $V = 450$ N,
   $M = Fh = (450\ \text{N})(2.5\ \text{m}) = 1125\ \text{N m}$ and
   $T = Fe = (450\ \text{N})(1.2\ \text{m}) = 540\ \text{N m}$. Below the arm,
   $V$ and $T$ are the same at every height and $M$ grows toward the base, so
   **the base is the critical section**.
2. $A = \pi(60^2 - 52^2)/4 = 703.7\ \text{mm}^2$,
   $I = \pi(60^4 - 52^4)/64 = 277\,264\ \text{mm}^4$,
   $J = 2I = 554\,529\ \text{mm}^4$, $c = 30$ mm.
3. The post bends downwind, stretching the windward face W:
   $\sigma_x = \dfrac{Mc}{I} = \dfrac{(1125 \times 10^3)(30)}{277\,264} = 121.7\ \text{MPa}$.
4. $\tau_{xy} = \dfrac{Tc}{J} = \dfrac{(540 \times 10^3)(30)}{554\,529} = 29.2\ \text{MPa}$.
   The transverse shear is zero at W.
5. $C = 60.9$ MPa and $R = \sqrt{60.9^2 + 29.2^2} = 67.5$ MPa, so
   $C + R = 128.4$ MPa and $C - R = -6.6$ MPa. Ranked with the zero:
   $\sigma_1 = 128.4$ MPa, $\sigma_2 = 0$, $\sigma_3 = -6.6$ MPa, and
   $\tau_{\max} = 67.5$ MPa.
6. Leeward face L: $\sigma_x = -121.7$ MPa, so $\sigma_1 = 6.6$ MPa,
   $\sigma_3 = -128.4$ MPa and $\tau_{\max} = 67.5$ MPa.
7. Sides S, on the neutral axis: $Q = \tfrac{2}{3}(30^3 - 26^3) = 6283\ \text{mm}^3$
   and $b = 2(4) = 8$ mm, so
   $\tau_V = \dfrac{VQ}{Ib} = \dfrac{(450)(6283)}{(277\,264)(8)} = 1.27\ \text{MPa}$;
   with the torsional shear on the side where they add, $29.2 + 1.3 = 30.5$ MPa
   of pure shear, far below W.
8. **Critical points: the windward and leeward faces at the base, which tie
   on $\tau_{\max} = 67.5$ MPa. Windward: $\sigma_1 = 128.4$ MPa,
   $\sigma_2 = 0$, $\sigma_3 = -6.6$ MPa. Leeward: $\sigma_1 = 6.6$ MPa,
   $\sigma_2 = 0$, $\sigma_3 = -128.4$ MPa.**

![Left: the post's ring-shaped cross section at the base seen from above, with the wind arriving from below, the windward point W at the bottom, the leeward point L at the top and the side points S on the dashed neutral axis. Right: three Mohr's circles at W, the in-plane circle from -6.6 to 128.4 MPa with tau_max = 67.5 MPa.](figures/key-p3-section-mohr.png)

*The base section with the candidate points, and the three Mohr's circles at
the windward face. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Thin-wall approximations with the mean radius
$r_m = 28$ mm: $I \approx \pi r_m^3 t = 275\,857\ \text{mm}^4$ gives
$\sigma_x = 122.3$ MPa, within 1 percent; $T/(2\pi r_m^2 t) = 27.4$ MPa at
mid-wall, times $30/28$, gives 29.4 MPa at the outside, also within 1 percent.
Table 3-1's $2V/A = 1.28$ MPa matches the side's transverse shear
([Table 3-1, p. 121][T3-1]). Without the torque, $\tau_{\max}$ would be
$121.7/2 = 60.9$ MPa: the offset of the sign adds 11 percent.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free-body diagram with $F$ and $V$, $M$ and $T$ at the base | 5 |
| $V = 450$ N, $M = 1125$ N m, $T = 540$ N m, and the base named critical with the reason | 6 |
| Tube properties, then $\sigma_x = 121.7$ MPa and $\tau_{xy} = 29.2$ MPa | 6 |
| $\sigma_1 = 128.4$, $\sigma_2 = 0$, $\sigma_3 = -6.6$ MPa and $\tau_{\max} = 67.5$ MPa | 6 |
| Either face named (windward or leeward, which tie), with the side point checked | 4 |
| Sanity check done a second way | 3 |

## Problem 4 (15 points)

**Answer:** no. The principal stresses are $\sigma_1 = 147.4$ MPa,
$\sigma_2 = 31.5$ MPa and $\sigma_3 = -58.9$ MPa, so
$\tau_{\max} = 103.2$ MPa, 3 percent over the rule's 100 MPa. Working in the
$x$-$y$ plane alone gives 94.3 MPa and passes the point wrongly, because
$\sigma_z$, $\tau_{yz}$ and $\tau_{zx}$ are not zero inside the part.

**Assumptions.**

- The six components are the whole stress state at the point: "the stress
  components in the part's $x$, $y$ and $z$ axes are, in MPa".
- The rule applies to the largest shear on any plane through the point:
  "limits the largest shear stress anywhere in the web to 100 MPa."

**Solution.**

1. No face of this element is free, so no principal stress is known in
   advance: all three come from the characteristic equation
   $\lambda^3 - I_1\lambda^2 + I_2\lambda - I_3 = 0$
   ([§3-7, p. 109][S3-7]), as in Lecture 10.
2. $I_1 = \sigma_x + \sigma_y + \sigma_z = 120 - 40 + 40 = 120$ MPa.
3. $I_2 = \sigma_x\sigma_y + \sigma_y\sigma_z + \sigma_z\sigma_x - \tau_{xy}^2 - \tau_{yz}^2 - \tau_{zx}^2$
   $= -4800 - 1600 + 4800 - 2500 - 900 - 900 = -5900\ \text{MPa}^2$.
4. $I_3 = \det\boldsymbol{\sigma} = 120(-1600 - 900) - 50(2000 - 900) + 30(1500 + 1200) = -274\,000\ \text{MPa}^3$.
5. The cubic is $\lambda^3 - 120\lambda^2 - 5900\lambda + 274\,000 = 0$, and
   its roots, ranked, are $\sigma_1 = 147.4$ MPa, $\sigma_2 = 31.5$ MPa and
   $\sigma_3 = -58.9$ MPa.
6. $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = (147.4 + 58.9)/2 = 103.2\ \text{MPa}$,
   above 100 MPa. **The point does not meet the rule.**
7. The shortcut that fails: the $x$-$y$ circle alone has $C = 40$ MPa and
   $R = \sqrt{80^2 + 50^2} = 94.3$ MPa, so it gives 134.3 and $-54.3$ MPa and
   a largest shear of 94.3 MPa, under the limit. It treats $z$ as a principal
   direction, and with $\tau_{yz}$ and $\tau_{zx}$ not zero, $z$ is not one.

![Three Mohr's circles for the point in the crank web: the largest runs from -58.9 to 147.4 MPa with tau_max = 103.2 MPa at its top; the two smaller circles run from -58.9 to 31.5 MPa and from 31.5 to 147.4 MPa](figures/key-p4-mohr.png)

*Three Mohr's circles at the point in the web, from the roots of the cubic.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The roots add to $147.4 + 31.5 - 58.9 = 120.0$ MPa, which is
$I_1$, and with the unrounded roots their product returns
$I_3 = -274\,000\ \text{MPa}^3$. The shortcut's 94.3 MPa can only be a lower
bound, because it looks at some of the planes through the point and at only
part of the shear on them; 103.2 MPa is above it, as it must be.

| Checklist | Points |
|---|---:|
| $I_1 = 120$ MPa, $I_2 = -5900$ MPa² and $I_3 = -274\,000$ MPa³, in symbols first | 4 |
| $\sigma_1 = 147.4$ MPa, $\sigma_2 = 31.5$ MPa and $\sigma_3 = -58.9$ MPa, ranked | 4 |
| $\tau_{\max} = 103.2$ MPa, from $\sigma_1$ and $\sigma_3$ | 4 |
| Verdict, with the reason the $x$-$y$ circle alone is not enough | 3 |

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[E3-38]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370]
[E3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
