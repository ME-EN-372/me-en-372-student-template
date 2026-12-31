# Exam 1 practice exam key

For the [Exam 1 practice exam](exam-1-practice.md). Each assumption quotes the
sentence of the problem that allows it, and every number is recomputed by
[check_exams.py](checks/check_exams.py). Small differences from rounding
(24.6 against 24.7 MPa) are not errors; a factor of 2, 4 or 1000 usually
points to a radius used for a diameter or a unit left in mm.

## Part A

**A1: (b).** Moments about the left support, counterclockwise positive:
$R_B l - C_0 = 0$, so $R_B = C_0/l$ up and $R_A = -C_0/l$ (down). No force
acts between the supports, so $V = R_A$ along the whole span: constant, with
magnitude $C_0/l$. The couple steps $M$, not $V$ ([§3-2, p. 94][S3-2]).

**A2: (b).** For a rectangle, $\sigma_{\max} = Mc/I = 6M/(bh^2)$, with $h$
the vertical side. First position: $6M/(60 \times 20^2) = 6M/24\,000$.
Second: $6M/(20 \times 60^2) = 6M/72\,000$. The ratio is $1/3$
([§3-10, p. 114][S3-10]).

**A3: (b).** At the wall $V = F$ and $|M| = Fl$. The largest transverse
shear stress in a rectangle is $\tau_{\max} = 3V/(2A) = 3F/(2bh)$
([Table 3-1, p. 121][T3-1]), and $\sigma_{\max} = 6Fl/(bh^2)$. Their ratio
is $h/(4l)$, which equals 0.10 at $l = 2.5h$. Lab 3 finds the same trend
in a finite element model: shear matters only in short beams.

**A4: (a).** With clockwise shear plotted up, a rotation of the element by
$\phi$ moves its point on the circle by $2\phi$ in the same direction
([§3-6, p. 102][S3-6]). From the $x$ point to the $\sigma_A$ point is
$60°$ counterclockwise around the circle, so the element turns half that,
$30°$, counterclockwise.

**A5: (a).** $y_{\max} = Fl^3/(3EI)$ with $I = \pi d^4/64$, so the
deflection scales as $l^3/d^4 = 2^3/2^4 = 1/2$ ([Table A-9, p. 1047][TA-9]).

**A6: (a).** A pin and a roller each stop deflection but not rotation, so
$y = 0$ at both supports, $x = 0$ and $x = a$ ([§4-3, p. 182][S4-3]). The
free end at $x = l$ deflects, and it lies outside the span being
integrated.

## B1. Roof rail

**Answer:** the critical section is $x = 0.667$ m from A, where $V = 0$ and
$M = 200$ N m (sagging, bottom in tension). At hook B, $M = -112.5$ N m
(hogging), so the **top** of the rail is in tension there.

**Assumptions.**

- Supports: "bolted to a roof hook at its left end A, which acts as a pin,
  and rests on a second hook B, 1.5 m from A, which acts as a roller."
- Load: "Panels and snow load the whole rail uniformly with $q = -0.9$
  kN/m (downward). Neglect the rail's own weight."
- Largest $|M|$ is the critical section: "The rail has the same cross
  section along its length, symmetric about the axis it bends about."

**Solution.**

1. Resultant of the load: $|q| l = (0.9\ \text{kN/m})(2.0\ \text{m}) = 1.8\ \text{kN}$
   down, at $x = 1.0$ m.
2. Moments about A: $R_B(1.5\ \text{m}) - (1.8\ \text{kN})(1.0\ \text{m}) = 0$,
   so $R_B = 1.20\ \text{kN}$ up.
3. Vertical forces: $R_A + 1.20 - 1.8 = 0$, so $R_A = 0.60\ \text{kN}$ up.
4. Shear from A to B ([Eq. (3-5)][E3-5]): $V = 0.60 - 0.9x$ kN, which is zero
   at $x = 0.60/0.9 = 0.667\ \text{m}$. Just left of B,
   $V = 0.60 - 0.9(1.5) = -0.75\ \text{kN}$; the reaction steps it to
   $-0.75 + 1.20 = 0.45\ \text{kN}$, which falls to zero at C.
5. Moment from A to B ([Eq. (3-6)][E3-6]): $M = 0.60x - 0.45x^2$ kN m. At
   $x = 0.667$ m, $M = 0.400 - 0.200 = 0.200\ \text{kN m} = 200\ \text{N m}$.
   At B, $M = 0.900 - 1.0125 = -0.1125\ \text{kN m} = -112.5\ \text{N m}$.
6. The largest $|M|$ is 200 N m at $x = 0.667$ m: the critical section. At
   B, $M < 0$, which bends the rail concave down and stretches its top.

![Loading, shear and moment diagrams of the rail: reactions 0.60 kN at A and 1.20 kN at B; V falls from 0.60 kN to -0.75 kN at B, steps to 0.45 kN and falls to zero at C; M rises to 200 N m at 0.667 m, falls to -112.5 N m at B and returns to zero at C](figures/e1-key-b1-vm.png)

*Loading, shear and moment diagrams. Drawn by
[make_exam_figures.py](figures/make_exam_figures.py).*

**Sanity check.** Cutting at B and keeping the overhang gives
$M_B = q(0.5)^2/2 = -0.9(0.25)/2 = -0.1125$ kN m directly. Both diagrams
close to zero at the free end C, and $M$ changes sign at $x = 1.333$ m,
where the rail's curvature reverses.

## B2. Weld line

**Answer:** across the weld, $\sigma = 36.0$ MPa (tension); along it,
$|\tau| = 49.6$ MPa. The in-plane principal stresses are $\sigma_A = 80$
MPa, at $\phi_p = -18.4°$ (18.4° clockwise from $x$), and $\sigma_B = -20$
MPa, and the largest in-plane shear stress is 50 MPa. The weld line lies close to a
plane of largest shear.

**Assumptions.**

- Plane stress: "the plane stress state at a point on a butt weld".
- Signs: "with the signs of the notation page", so $\tau_{xy} = -30$ MPa
  acts in $-y$ on the $+x$ face.
- The plane of the weld: "The weld line runs at $30°$ counterclockwise from
  the $x$ axis", so the normal to the weld is at $\phi = 30° + 90° = 120°$.

**Solution.**

1. $\dfrac{\sigma_x + \sigma_y}{2} = \dfrac{70 + (-10)}{2} = 30\ \text{MPa}$
   and $\dfrac{\sigma_x - \sigma_y}{2} = 40\ \text{MPa}$.
2. The normal to the weld is at $\phi = 120°$, so $2\phi = 240°$.
3. Normal stress on the weld ([Eq. (3-8), p. 103][E3-8]):
   $\sigma = 30 + 40\cos 240° + (-30)\sin 240° = 30 - 20 + 25.98 = 36.0\ \text{MPa}$.
4. Shear stress on the weld ([§3-6, p. 102][S3-6]):
   $\tau = -40\sin 240° + (-30)\cos 240° = 34.64 + 15.0 = 49.6\ \text{MPa}$.
5. $R = \sqrt{40^2 + (-30)^2} = 50\ \text{MPa}$, so $\sigma_A = 30 + 50 = 80\ \text{MPa}$
   and $\sigma_B = 30 - 50 = -20\ \text{MPa}$ ([Eq. (3-14), p. 104][E3-14]).
   With the zero stress normal to the plane, the three ordered principal
   stresses are $\sigma_1 = 80$, $\sigma_2 = 0$ and $\sigma_3 = -20$ MPa.
6. $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y} = \dfrac{-60}{80} = -0.75$,
   so $2\phi_p = -36.9°$ and $\phi_p = -18.4°$ ([Eq. (3-13), p. 104][E3-13]).
   At that angle Eq. (3-8) gives $30 + 40(0.8) + (-30)(-0.6) = 80$ MPa, so it
   is the direction of $\sigma_A$.
7. The largest in-plane shear stress is $R = 50$ MPa.

**Sanity check.** The normal stresses on two perpendicular planes add to
$\sigma_x + \sigma_y$: on the plane whose normal is at $30°$,
$\sigma = 30 + 40\cos 60° + (-30)\sin 60° = 24.0$ MPa, and
$36.0 + 24.0 = 60 = 70 + (-10)$. The weld shear, 49.6 MPa, is just under
$R$, as it must be.

## B3. Robot arm

**Answer:** $\sigma_{\max} = 24.6$ MPa at the base, tension on the top
surface and compression on the bottom; $\tau_{\max} = 1.02$ MPa at the
neutral axis, in the two side walls. The shear stress is about 4 percent of
the bending stress, so leaving it out of the strength check is reasonable.

**Assumptions.**

- "Treat the arm as a cantilever fixed at the base, and neglect its own
  weight", so at the base $V = 300$ N and $|M| = Fl$.
- "The aluminum stays elastic", so $\sigma = Mc/I$ and $\tau = VQ/(Ib)$
  apply ([§3-10, p. 114][S3-10]; [§3-11, p. 118][S3-11]).

**Solution.**

1. At the base: $V = 300$ N and
   $|M| = (300\ \text{N})(750\ \text{mm}) = 225\,000\ \text{N mm}$.
2. $I = \dfrac{b h^3 - b_i h_i^3}{12} = \dfrac{(40)(60)^3 - (34)(54)^3}{12} = 273\,852\ \text{mm}^4$.
3. $\sigma_{\max} = \dfrac{Mc}{I} = \dfrac{(225\,000\ \text{N mm})(30\ \text{mm})}{273\,852\ \text{mm}^4} = 24.6\ \text{MPa}$.
   The moment at the base hogs the arm, so the top is in tension.
4. $Q$ of the section above the neutral axis, the outer rectangle less the
   hollow: $Q = (40)(30)(15) - (34)(27)(13.5) = 18\,000 - 12\,393 = 5607\ \text{mm}^3$.
5. The neutral axis cuts the two side walls: $b = 2(3\ \text{mm}) = 6\ \text{mm}$.
6. $\tau_{\max} = \dfrac{VQ}{Ib} = \dfrac{(300\ \text{N})(5607\ \text{mm}^3)}{(273\,852\ \text{mm}^4)(6\ \text{mm})} = 1.02\ \text{MPa}$.
7. $\tau_{\max}/\sigma_{\max} = 1.02/24.6 = 0.042$.

**Sanity check.** Dividing $V$ by the area of the two side walls,
$300/(2 \times 3 \times 54) = 0.93$ MPa, comes close to 1.02 MPa. A solid
rectangle of the same depth and length would give $h/(4l) = 0.02$ (A3); the
thin walls double the ratio, and it is still small, as Lab 3 found for long
beams.

## B4. Camera slider

**Answer:** the midspan sags 1.11 mm (0.857 mm from the camera and 0.257 mm
from the rail's weight), more than the 1.0 mm limit, so the rail is **not
stiff enough**. The smallest second moment of area that meets the limit is
$3.34 \times 10^4\ \text{mm}^4$.

**Assumptions.**

- Supports: "treat it as simply supported".
- Superposition applies because the rail "stays elastic" and its deflection
  is small next to its length.
- The two loads: "The rail weighs 20 N/m, so $q = -20$ N/m, and the camera
  on its carriage, 50 N, sits at midspan."
- The stiffer rail carries the same loads: "with the same weight and
  camera".

**Solution.**

1. Camera, a point force at midspan ([Table A-9, p. 1047][TA-9]):
   $y_F = -\dfrac{F l^3}{48EI} = -\dfrac{(50\ \text{N})(1200\ \text{mm})^3}{48(70\,000\ \text{N/mm}^2)(3.0 \times 10^4\ \text{mm}^4)} = -0.857\ \text{mm}$.
2. Rail weight, $q = -20\ \text{N/m} = -0.020\ \text{N/mm}$:
   $y_q = \dfrac{5 q l^4}{384EI} = \dfrac{5(-0.020)(1200)^4}{384(70\,000)(3.0 \times 10^4)} = -0.257\ \text{mm}$.
3. Both at midspan, so they add ([§4-5, p. 187][S4-5]): $y = -0.857 + (-0.257) = -1.114\ \text{mm}$,
   a sag of 1.11 mm, more than 1.0 mm.
4. Deflection varies as $1/I$:
   $I_{\min} = (3.0 \times 10^4\ \text{mm}^4)(1.114/1.0) = 3.34 \times 10^4\ \text{mm}^4$.

**Sanity check.** Units: $\text{N mm}^3/(\text{N/mm}^2 \cdot \text{mm}^4) = \text{mm}$.
The ratio of the two terms is $(5|q|l/384)/(F/48) = 0.30$, and
$0.257/0.857 = 0.30$.

## B5. Propeller shaft

**Answer:** $\tau_{\max} = 79.9$ MPa at the outside surface and 63.9 MPa at
the inside surface; $n = 2.50$ against yielding; the propeller end twists
$0.101$ rad, which is $5.79°$, relative to the coupling.

**Assumptions.**

- Pure torsion: "it carries a steady torque of 250 N m" and "Leave out the
  thrust and any bending."
- The yield strength in shear is given: "the shear yield strength is
  $S_{sy} = 200$ MPa", so $n = S_{sy}/\tau_{\max}$
  ([§1-11, p. 15][S1-11]).

**Solution.**

1. $J = \dfrac{\pi (d_o^4 - d_i^4)}{32} = \dfrac{\pi (30^4 - 24^4)}{32} = 46\,950\ \text{mm}^4$.
2. $\tau_{\max} = \dfrac{T r_o}{J} = \dfrac{(250\,000\ \text{N mm})(15\ \text{mm})}{46\,950\ \text{mm}^4} = 79.9\ \text{MPa}$
   ([Eq. (3-37), p. 127][E3-37]).
3. At the inside surface: $\tau_i = \dfrac{T r_i}{J} = \dfrac{(250\,000)(12)}{46\,950} = 63.9\ \text{MPa}$.
4. $n = \dfrac{S_{sy}}{\tau_{\max}} = \dfrac{200}{79.9} = 2.50$.
5. $\theta = \dfrac{T l}{G J} = \dfrac{(250\,000\ \text{N mm})(1500\ \text{mm})}{(79\,000\ \text{N/mm}^2)(46\,950\ \text{mm}^4)} = 0.101\ \text{rad} = 5.79°$
   ([Eq. (3-35), p. 126][E3-35]).

**Sanity check.** The shear stress is linear in $r$: $63.9/79.9 = 0.80 = 12/15$.
A second route to the twist: the surface shear strain is
$\tau_{\max}/G = 79.9/79\,000 = 1.011 \times 10^{-3}$, and
$\theta = (\tau_{\max}/G)(l/r_o) = 1.011 \times 10^{-3} \times 1500/15 = 0.101$ rad.
$\tau_{\max}$ is below $S_{sy}$, so the elastic formulas hold.

<!-- shigley-links -->
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-35]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/14[data-uuid-c32ff8312b61439790c131d310f9a93c]/2[data-uuid-2f0da1185ee7449dac48bd95c84715bf]/2[data-uuid-0ada269c47bd47c0bd7707423ddf213e]/2/2/4[data-uuid-7cb609f8fdad489495a2c9235bdc2e02]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[E3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/2/4[data-uuid-d917b98f65364ea79478adb1bdec6444]
[E3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/6/4[data-uuid-14b1948f43f74b0792ab574fe443beb6]
[E3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]
