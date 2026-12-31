# Homework 1 key

For [Homework 1](homework-1.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (76.3 against 76.4 MPa) earn full credit; a factor
of 2, 4 or 1000 points to a radius used for a diameter or a unit left in mm.

## Problem 1 (20 points)

**Answer:** $\sigma = 76.4$ MPa and $n = 2.88 \ge 2.5$, so the rod is
acceptable. The largest static load at $n = 2.5$ is $F_{\max} = 6.91$ kN.

**Assumptions.**

- Uniform tension over the section: "At the hoist's rated load the rod carries
  6.0 kN of static tension." The load is static and axial, so
  $\sigma = F/A$ applies away from the ends.
- Yield governs: "a factor of safety of at least 2.5 against yielding", so
  $n = S_y/\sigma$ ([§1-11, p. 15][S1-11]).

**Solution.**

1. $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (10\ \text{mm})^2}{4} = 78.54\ \text{mm}^2$
2. $\sigma = \dfrac{F}{A} = \dfrac{6000\ \text{N}}{78.54\ \text{mm}^2} = 76.4\ \text{MPa}$
3. $n = \dfrac{S_y}{\sigma} = \dfrac{220}{76.4} = 2.88$, which is at least
   2.5: **acceptable**.
4. $F_{\max} = \dfrac{S_y A}{n_d} = \dfrac{(220\ \text{MPa})(78.54\ \text{mm}^2)}{2.5} = 6912\ \text{N} = 6.91\ \text{kN}$

**Sanity check.** The stress is linear in the load, so
$F_{\max} = 6.0 \times 2.88/2.5 = 6.91$ kN, the same number.

**What the factor does not cover** (any one, with a sensible measurement, earns
the row): a hoist load is jerked and swings, so the peak exceeds 6.0 kN
(measure it with a load cell over a real lift); thousands of lifts make
fatigue the likely failure, not one static pull (record the load history); the
threaded or pinned ends raise the stress above $F/A$ (inspect the end
fittings); corrosion thins the bar (measure the smallest diameter); $S_y$ is a
handbook value, not this bar's (test a coupon from the same stock).

| Checklist | Points |
|---|---:|
| Sketch with the 6.0 kN load and the cross section | 3 |
| $A$ and $\sigma$ in symbols, then 76.4 MPa | 5 |
| $n = 2.88$ and the verdict, acceptable | 5 |
| $F_{\max} = 6.91$ kN | 4 |
| One uncovered effect and a measurement for it | 3 |

## Problem 2 (25 points)

**Answer:** $T = 102$ N m and $\tau_{\max} = 64.9$ MPa, on the cross section and equally on planes along the axis (either answer earns the points).
The largest normal stresses are $+64.9$ MPa (tension) and $-64.9$ MPa
(compression), on planes at 45 degrees to the spindle axis. A brittle spindle
would crack along a 45 degree helix.

**Assumptions.**

- Full force at the full crank length: "pushes straight down with 600 N on the
  left pedal while the cranks are horizontal", so the force is perpendicular
  to the crank.
- The spindle carries that torque: "the torque from the left crank reaches the
  chainring on the right through the spindle".
- Pure torsion: "Treat the spindle as being in pure torsion".
- Elastic torsion formula: "the steel stays elastic", so
  $\tau = Tr/J$ ([Shigley Eq. (3-37), p. 127][E3-37]).

**Solution.**

1. $T = F \times (\text{crank length}) = (600\ \text{N})(0.170\ \text{m}) = 102\ \text{N m}$
2. $J = \dfrac{\pi d^4}{32} = \dfrac{\pi (20\ \text{mm})^4}{32} = 15\,708\ \text{mm}^4$
   ([Eq. (3-38)][E3-38])
3. $\tau_{\max} = \dfrac{T r}{J} = \dfrac{(102\,000\ \text{N mm})(10\ \text{mm})}{15\,708\ \text{mm}^4} = 64.9\ \text{MPa}$,
   the same as $16T/(\pi d^3)$ ([Eq. (3-40)][E3-40]).
4. A surface element with $x$ along the axis has $\sigma_x = \sigma_y = 0$ and
   $\tau_{xy} = 64.9$ MPa: pure shear. Mohr's circle is centered at the origin
   with radius 64.9 MPa, so the in-plane principal stresses are
   $\sigma_A = +64.9$ MPa and $\sigma_B = -64.9$ MPa, at $\phi_p = 45°$ to the
   axis ([§3-6, p. 104][E3-14]). With the free surface's zero stress
   included, the three ordered principal stresses ([§3-7, p. 109][S3-7]) are
   $\sigma_1 = 64.9$, $\sigma_2 = 0$, $\sigma_3 = -64.9$ MPa; either labeling
   earns the row.
5. A brittle material separates perpendicular to the largest tension, so the
   crack runs at 45 degrees to the axis, and wrapped around the round
   spindle that line is a helix, the break that [Lab 2](lab-2.md) models in chalk.

![Surface element in pure shear, its Mohr's circle centered at the origin with radius 64.9 MPa, and the principal element turned 45 degrees with 64.9 MPa tension and 64.9 MPa compression](figures/key-p2-spindle-element.png)

*The surface element, its Mohr's circle and the principal element. Drawn by
[make_hw1_figures.py](figures/make_hw1_figures.py).*

**Sanity check.** $\sigma_A + \sigma_B = 0 = \sigma_x + \sigma_y$. And
64.9 MPa is far below the yield strength of any spindle steel, so "stays
elastic" holds.

| Checklist | Points |
|---|---:|
| $T = 102$ N m, with the crank length as the lever arm | 5 |
| $\tau = Tr/J$ or $16T/(\pi d^3)$ in symbols before numbers | 5 |
| $\tau_{\max} = 64.9$ MPa | 5 |
| Principal stresses $\pm 64.9$ MPa at 45 degrees | 6 |
| Crack along a 45 degree helix, perpendicular to the largest tension | 4 |

## Problem 3 (25 points)

**Answer:** the largest tensile stress is $\sigma_A = 87.1$ MPa, on the
direction $\phi_p = 13.3°$ counterclockwise from $x$. A crack runs
perpendicular to it, along the line at $103.3°$ counterclockwise from $x$
(the same line as $76.7°$ clockwise from $x$).

**Assumptions.**

- Plane stress: the gauge is "on the surface", which carries no stress normal
  to it.
- Signs: "the signs as defined on the notation page", so $\tau_{xy} = +30$ MPa
  acts in $+y$ on the $+x$ face.
- Failure plane: "it cracks perpendicular to the largest tensile stress".

**Solution.**

1. Center: $C = \dfrac{\sigma_x + \sigma_y}{2} = \dfrac{80 + (-40)}{2} = 20\ \text{MPa}$
2. Radius: $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{60^2 + 30^2} = 67.1\ \text{MPa}$
3. $\sigma_A = C + R = 87.1\ \text{MPa}$ and $\sigma_B = C - R = -47.1\ \text{MPa}$
   ([§3-6, p. 104][E3-14]).
4. $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y} = \dfrac{60}{120} = 0.5$,
   so $2\phi_p = 26.6°$ and $\phi_p = 13.3°$
   ([§3-6, p. 104][E3-13]).
5. Which principal stress is at $13.3°$? The transformation equation
   ([Eq. (3-8), p. 103][E3-8]) at $\phi = 13.3°$ gives
   $\sigma = 20 + 60\cos 26.6° + 30 \sin 26.6° = 87.1\ \text{MPa}$, so it is
   $\sigma_A$.
6. The crack line is perpendicular to the $\sigma_A$ direction:
   $13.3° + 90° = 103.3°$ from $x$.

![The given element, Mohr's circle with center 20 MPa and radius 67.1 MPa, and the principal element turned 13.3 degrees counterclockwise with 87.1 MPa tension and 47.1 MPa compression](figures/key-p3-element-and-mohr.png)

*The given element, Mohr's circle (clockwise shear plotted up) and the
principal element. Drawn by [make_hw1_figures.py](figures/make_hw1_figures.py).*

**Sanity check.** $\sigma_A + \sigma_B = 40\ \text{MPa} = \sigma_x + \sigma_y$,
which catches a slip in the center. Step 5 catches a principal angle turned
the wrong way, which the sum cannot.

| Checklist | Points |
|---|---:|
| Element drawn with the given senses | 3 |
| $C = 20$ MPa and $R = 67.1$ MPa | 6 |
| $\sigma_A = 87.1$ MPa (and $\sigma_B = -47.1$ MPa) | 5 |
| $\phi_p = 13.3°$, with the sense shown and checked | 5 |
| Crack line at $103.3°$ from $x$ (or $76.7°$ clockwise), perpendicular to $\sigma_A$ | 4 |
| Rotated element sketched | 2 |

## Problem 4 (30 points)

**Answer:** the board breaks first at the fulcrum B, where
$M = -1260$ N m. The moment is negative (hogging), so the **top** face is in
tension there.

**Given.** Pin at A ($x = 0$), roller at B ($x = 1.2$ m), free tip C
($x = 3.0$ m), 700 N down at C.

**Find.** The reactions, $V(x)$ and $M(x)$, the section with the largest $|M|$,
and the face in tension there.

**Sketch.**

![Solved free-body diagram of the board: R_Ax = 0, R_Ay = 1050 N down at A, R_B = 1750 N up at B, 700 N down at C](figures/key-p4-fbd.png)

*Free-body diagram with the solved reactions. Drawn by
[make_hw1_figures.py](figures/make_hw1_figures.py).*

**Assumptions.**

- No self-weight: "Neglect the board's own weight."
- Supports: "held by a pin at the rear anchor A and rests on a roller, the
  fulcrum, at B". The pin supplies $R_{Ax}$ and $R_{Ay}$, the roller only $R_B$.
- A static point load: "A 700 N swimmer stands at the tip."
- Largest $|M|$ means first to break: "The board has the same cross section
  along its length", so the stress is largest where $|M|$ is.

**Equations.** $\sum F = 0$ and $\sum M = 0$
([Eqs. (3-1) and (3-2), p. 92][E3-1]); $q = dV/dx$ and $V = dM/dx$
([Eqs. (3-3) and (3-4), p. 96][E3-3]); $M_B - M_A = \int V\,dx$
([Eq. (3-6)][E3-6]); sign convention of [Figure 3-3, p. 96][F3-3].

**Solve.**

1. $\sum F_x = 0$: $R_{Ax} = 0$.
2. $\sum M_A = 0$: $R_B(1.2\ \text{m}) - (700\ \text{N})(3.0\ \text{m}) = 0$, so
   $R_B = 1750$ N up.
3. $\sum F_y = 0$: $R_{Ay} + 1750 - 700 = 0$, so $R_{Ay} = -1050$ N, that is 1050 N
   **down**: the anchor holds the board down.
4. Shear ($q = 0$ everywhere): $V = -1050$ N from A to B; the 1750 N reaction
   steps it to $+700$ N from B to C; the 700 N load steps it to zero at C.
5. Moment from the areas under $V$: $M_A = 0$;
   $M_B = (-1050\ \text{N})(1.2\ \text{m}) = -1260\ \text{N m}$;
   $M_C = -1260 + (700\ \text{N})(1.8\ \text{m}) = 0$.
6. $|M|$ is largest at B, $1260$ N m, where $V$ changes sign. $M < 0$ sags
   the opposite way (hogging), stretching the top face.

![Loading, shear and moment diagrams: V is -1050 N from A to B and +700 N from B to C; M falls from zero at A to -1260 N m at B and returns to zero at C](figures/key-p4-vm.png)

*Loading, shear and moment diagrams for the board. Drawn by
[make_hw1_figures.py](figures/make_hw1_figures.py).*

**Sanity check.** Moments about B balance: $(1050)(1.2) = 1260 = (700)(1.8)$
N m. Both diagrams close to zero at the free tip. Cutting at B and keeping the
tip piece gives $M_B = -(700)(1.8) = -1260$ N m directly.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free-body diagram with $R_{Ax}$, $R_{Ay}$, $R_B$ and the 700 N load | 5 |
| $R_B = 1750$ N up and $R_{Ay} = 1050$ N down | 5 |
| Shear diagram: $-1050$ N, then $+700$ N, closing at C | 5 |
| Moment diagram: $-1260$ N m at B, zero at A and C | 5 |
| Critical section at B and top face in tension, with the reason | 5 |

<!-- shigley-links -->
[E3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/2/4[data-uuid-16e7dc8dd38043888866ac307e4919c1]
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[E3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/2/4[data-uuid-d5364d0a47444df5aec1d7a4a7d4b1b9]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[E3-38]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370]
[E3-40]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/42[data-uuid-cd586822889c4b1eb0b95ee1016b10a7]/6[data-uuid-4c96ef1deb9744e58f3e6dc30919d618]/2[data-uuid-fde9eb1d7dcc4b42a1ba1e93a98ef34e]/2[data-uuid-46ccba9a0fb8498ab0e39f958e35d135]/2/2/4[data-uuid-ea62141ff2494e2381758c5f53db4af0]
[E3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/6/4[data-uuid-14b1948f43f74b0792ab574fe443beb6]
[E3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
