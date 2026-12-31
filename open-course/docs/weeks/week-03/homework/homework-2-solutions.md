# Homework 2: Solution Guide (self-grading)

**For:** [Homework 2](index.md), due Friday, September 18, 2026, 5:00 pm MT.
**Released:** Monday, September 21, 2026, 8:00 am MT.
**Self-grade and corrections due:** Wednesday, September 23, 2026, 5:00 pm MT.
**Total: 100 points.**

## How to self-grade

Your original submission set your **initial score**. Grade it against the
checklist under each problem below, in a different color of ink (or as PDF
annotations) so your marks are distinguishable from your work. Award each row
exactly as it is worded: most rows are for the process (free-body diagram,
symbolic setup, units, sanity check), and a correct number with no visible
setup does not earn the setup rows. Then click **Take the Quiz** and answer
one question per checklist row, Earned or Not earned. Canvas adds the rows up
to your initial score.

**Corrections are optional.** They earn back a share of the points you missed,
and that share equals your initial score. Score 70 and your corrections can
earn back up to 70% of the 30 points you missed, which is 21 points, for a
recorded grade of up to 91. Score 50 and they can earn back up to 50% of the
50 points you missed, which is 25 points, for up to 75. A correction is two
parts: rework the problem, then write a similar problem of your own with new
numbers and work it with the SAFER
method. The same
rule, with how a late initial submission is handled, is in the
syllabus
under "Homework: two deadlines".

The first quiz question takes one PDF (required): the marked-up original,
followed by any corrections on new pages. Everything is due Wednesday,
September 23, 2026, 5:00 pm MT.

If your numbers differ slightly (for example 88.3 versus 88.2 MPa), that is
rounding, full credit. If they differ by a factor of 2, 4, 16, or a power of
ten, find the reason (radius versus diameter, mm versus m, kN versus N,
$d^3$ versus $d^4$) and note it in your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Solid or hollow? The bottom-bracket spindle in torsion (15 pts)

**Final answers:** solid bar 86.6 MPa, tube 88.3 MPa; the tube has 46 percent
of the solid bar's mass and 98 percent of its torque capacity; the inner
10 mm core of the solid bar carries 1/16 = 6.25 percent of the torque.

![Shear stress plotted against radius for both spindles at 136 N·m. The solid bar's stress rises in a straight line from zero on the axis to 86.6 MPa at 10 mm, with the core inside 5 mm shaded; the tube's stress lies on a slightly shallower line and exists only in its wall, from 10.5 to 12.5 mm, reaching 88.3 MPa at the outer surface](figures/sol-p1-shear-distribution.png)

**Solution.** The sketch is the pair of cross-sections in the problem figure,
each carrying $T = 136$ N·m. Assumptions: linear elastic steel, round
sections, and the whole torque carried by the spindle.

**(a)** The surface shear stress of a round bar in torsion is Shigley
[Eq. (3-37)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]), p. 127, $\tau_{\max} = Tr/J$, where $T$ is the
torque, $r$ the outer radius and $J$ the polar second moment of area:
$J = \pi d^4/32$ for a solid bar ([Eq. (3-38)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/34[data-uuid-a1d16720516b4ee8849a8df65d4ed8ea]/2[data-uuid-36ced6b5d2974cdda7ea7edbf5c7347d]/2[data-uuid-5e594735bc4a48ffae278d225a27d6e8]/2/2/4[data-uuid-89a33203b97d48cd933b0d44fd545370])) and
$J = \pi(d_o^4 - d_i^4)/32$ for a tube ([Eq. (3-39)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/38[data-uuid-cbfcc734d77946fb95d2c100ea4a4369]/2[data-uuid-79db12be6b724b55ad1c42ded0142f9e]/2[data-uuid-e7f7b816daf84232b5f6e169cc60519e]/2/2/4[data-uuid-b0f34fbf05f6447a911dff86e59d635d])), both on
p. 127. Work in mm, so the torque goes in as N·mm:

> $J_{\text{solid}} = \dfrac{\pi d^4}{32} = \dfrac{\pi (20)^4}{32} = 15{,}708\ \text{mm}^4$

> $J_{\text{tube}} = \dfrac{\pi \left(d_o^4 - d_i^4\right)}{32} = \dfrac{\pi \left(25^4 - 21^4\right)}{32} = 19{,}256\ \text{mm}^4$

Maximum shear stress at the outer surface, $r = d/2$ for the bar and
$r = d_o/2$ for the tube:

> $\tau_{\text{solid}} = \dfrac{T r}{J} = \dfrac{(136 \times 10^3\ \text{N·mm})(10\ \text{mm})}{15{,}708\ \text{mm}^4} = \mathbf{86.6}\ \text{MPa}$

> $\tau_{\text{tube}} = \dfrac{(136 \times 10^3\ \text{N·mm})(12.5\ \text{mm})}{19{,}256\ \text{mm}^4} = \mathbf{88.3}\ \text{MPa}$

For the solid bar, $Tr/J$ reduces to $16T/(\pi d^3)$,
[Eq. (3-40)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/42[data-uuid-cd586822889c4b1eb0b95ee1016b10a7]/6[data-uuid-4c96ef1deb9744e58f3e6dc30919d618]/2[data-uuid-fde9eb1d7dcc4b42a1ba1e93a98ef34e]/2[data-uuid-46ccba9a0fb8498ab0e39f958e35d135]/2/2/4[data-uuid-ea62141ff2494e2381758c5f53db4af0]), which is how Lecture 2 got its 87 MPa. Sanity check:
the tube's $J$ is 23 percent larger than the bar's, but its outer radius is
25 percent larger, so its surface stress comes out slightly higher, not lower.

**(b)** Same steel and same length, so the mass ratio is the area ratio:

> $A_{\text{solid}} = \dfrac{\pi (20)^2}{4} = 314.2\ \text{mm}^2, \qquad A_{\text{tube}} = \dfrac{\pi \left(25^2 - 21^2\right)}{4} = 144.5\ \text{mm}^2$

> $\dfrac{A_{\text{tube}}}{A_{\text{solid}}} = \dfrac{144.5}{314.2} = \mathbf{0.46}$

**(c)** The shear stress grows linearly from zero on the axis, so the torque
carried inside radius $r_1$ is $\int_0^{r_1} \tau(r)\, r\, dA$, which gives
$T_{\text{core}}/T = (r_1/r)^4 = J_{\text{core}}/J$:

> $\dfrac{T_{\text{core}}}{T} = \left(\dfrac{5}{10}\right)^4 = \dfrac{1}{16} = \mathbf{6.25\ \text{percent}}$

The core holds a quarter of the bar's area but carries a sixteenth of the
torque, because both its stress and its lever arm are small (the red region
in the figure). The tube drops that core and moves material out to a larger
radius, where each square millimeter carries the most torque. At the same
allowable shear stress a section carries $T = \tau J/r$, so the two
spindles compare as

> $\dfrac{(J/r)_{\text{tube}}}{(J/r)_{\text{solid}}} = \dfrac{19{,}256/12.5}{15{,}708/10} = \dfrac{1540\ \text{mm}^3}{1571\ \text{mm}^3} = 0.98$

For the spindle, that is 98 percent of the torque capacity for 46 percent of
the steel. The same reasoning sizes hollow drive shafts and tubular bicycle
frames.

**Common errors:** using $d$ where $r$ belongs in $\tau = Tr/J$ (a factor of
2); computing the tube's $J$ as $\pi(d_o - d_i)^4/32$ instead of
$\pi(d_o^4 - d_i^4)/32$ (the answer is off by orders of magnitude, and a
sanity check against the solid bar catches it); reporting the core fraction as
$(1/2)^2 = 25$ percent by using the area ratio (the torque fraction goes as the
fourth power, because both the stress and the lever arm grow with radius);
reading the 2 percent higher stress in the tube as a weaker spindle (the
question is capacity per unit mass, and the tube wins it by a factor of 2);
using the thin-walled-tube formula $\tau = T/(2A_m t)$ from the
[Closed Thin-Walled Tubes](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/46[data-uuid-a00a6001b2794674bf763d6529a1d90a]/2[data-uuid-ebc0e988ddcc4c2899a7fe8590489905]/1:20[d%20T%2Cube])
subsection of §3-12, p. 132, which is an approximation for thin walls and gives
81.8 MPa here, 7 percent under the exact 88.3 MPa, because this wall is not
thin ($r/t \approx 6$).

**Self-grading checklist (15 pts):**

| Item | Pts |
|---|---:|
| (a) $J$ written symbolically for both sections and evaluated with units | 4 |
| (a) $\tau_{\text{solid}} = 86.6$ MPa and $\tau_{\text{tube}} = 88.3$ MPa, with $r = d/2$ for the solid bar and $r = d_o/2$ for the tube | 4 |
| (b) Mass ratio 0.46 from the area ratio | 3 |
| (c) Core fraction 1/16, that is 6.25 percent, from $J_{\text{core}}/J$ or from an equivalent integration. An area ratio alone does not earn it | 2 |
| (c) One sentence tying the small torque share near the axis to the tube's larger outside diameter, however it is worded | 2 |

## Problem 2: Plane stress and Mohr's circle (20 pts)

**Final answers:** $C = 10$ MPa, $R = 34$ MPa; $\sigma_1 = 44$ MPa,
$\sigma_2 = -24$ MPa; extreme in-plane shear $\pm 34$ MPa; $\phi_p = 14.0°$
clockwise; the maximum-shear element is turned $45°$ from the principal
element and carries 10 MPa normal stress on all four faces; Ansys should list
44, $-24$, and 34 MPa.

![Left: the given element, 40 MPa tension on the x faces, 20 MPa compression on the y faces, 16 MPa shear clockwise on the x face. Center: Mohr's circle with the x-face point at (40, 16 clockwise), the y-face point at (negative 20, 16 counterclockwise), center 10, radius 34, sigma 1 at 44 and sigma 2 at negative 24, and the radius turned 28.1 degrees clockwise to sigma 1. Right: the principal element rotated 14 degrees clockwise, and the maximum-shear element rotated 31 degrees counterclockwise from x, carrying 10 MPa on every face and 34 MPa shear](figures/sol-p2-mohr.png)

**Solution.**

**(a)** The stress element is the left panel of the figure above: 40 MPa
tension on the $x$ faces, 20 MPa compression on the $y$ faces, and 16 MPa
shear in the sense that turns the element clockwise on the $x$ faces (down on
the right face, up on the left face). The top and bottom faces carry the
opposite couple (left on the top face, right on the bottom face), so the
element is in equilibrium.

**(b)** Face points in the course convention (clockwise shear plotted up):
$x$ face at (40, 16 cw), above the axis, and $y$ face at ($-20$, 16 ccw),
below it, labeled the way Shigley labels them. The center and radius are the
two terms of Shigley [Eq. (3-14)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]), p. 104:

> $C = \dfrac{\sigma_x + \sigma_y}{2} = \dfrac{40 + (-20)}{2} = \mathbf{10}\ \text{MPa}$

> $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{30^2 + 16^2} = \sqrt{1156} = \mathbf{34}\ \text{MPa}$

(An 8-15-17 triangle doubled, so the arithmetic is meant to be clean.)

Plotting clockwise shear above the axis is Shigley's convention for drawing
the circle ([§3-6, p. 106](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/12[data-uuid-bef9b2a4466b416390c07346dc980d75]/2[data-uuid-3732cbbf128a4c9682e899af332aae6b]/2[data-uuid-43c0ca97ae7b465e9fad08ce94f8fb3f]/2/3:31[%20%20%20%2C%20%20])),
and [Figure 3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/6[data-uuid-156833dbc81d4af78938d1d9a754d48c]/4[data-uuid-d97b61b8e3344667a33aa1b414e258c8]/4/2[data-uuid-f5674c121c9f42d08c6fde5f411f6b1e]/4/1:16[in%20%2CMPa]), p. 107, is a circle drawn this way: the shear is
given as "50 MPa cw" and the $x$-face point is labeled (80, 50 cw), with no
sign. The transformation equations use a different, signed convention,
the one in [Figure 3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/26[data-uuid-c11ba2413515494b96641752ac94c1b7]/4/2[data-uuid-2fc35ddcbf3a469e95a9d1b461d336fd]/4/1:6[ati%2Con%20]), p. 103, and most likely the one from your
mechanics of materials course: $\tau_{xy}$ is positive when it points in $+y$
on the $+x$ face, which turns the element counterclockwise. In that
convention this state is $\tau_{xy} = -16$ MPa. Both describe the same
element and give the same circle and the same answers. Either one earns full
credit if it is applied consistently.

**(c)** Principal stresses, Shigley [Eq. (3-14)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]), p. 104, and the
extreme in-plane shear stresses, [Eq. (3-17)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/28[data-uuid-886319f270984e558514600b71d23725]/2[data-uuid-86659cf47fdc4f75bdd0328f85b7aa72]/2[data-uuid-c079752164f5492593ab7c627b5f2548]/2/2/4[data-uuid-8a8440b6604144f192a99dd6bb3d9b6b]), p. 105, the radius
of the circle:

> $\sigma_1 = C + R = \mathbf{44}\ \text{MPa}, \qquad \sigma_2 = C - R = \mathbf{-24}\ \text{MPa}$

> $\tau_{1,2} = \pm R = \mathbf{\pm 34}\ \text{MPa}$

Because $\sigma_1$ and $\sigma_2$ have opposite signs, the in-plane radius is
also the absolute maximum shear: the third principal stress, zero, sits
between them.

**(d)** The size of the angle comes from Shigley [Eq. (3-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]),
p. 104, with the magnitude of the shear:

> $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y} = \dfrac{2(16)}{40 - (-20)} = 0.533, \qquad 2\phi_p = 28.1°$

The sense comes from the circle. X sits above the axis and $\sigma_1$ lies on
the axis to its right, so the radius turns **clockwise** from X to
$\sigma_1$. On Shigley's circle a turn of $2\phi$ on the circle is a turn of
$\phi$ on the element in the same sense, so

> $\phi_p = \mathbf{14.0°\ \text{clockwise}}$ from the $x$ axis to the $\sigma_1$ direction

The principal element (third panel) carries $\sigma_1 = 44$ MPa tension on the
faces whose normal is $14.0°$ clockwise from $x$, $\sigma_2 = -24$ MPa
compression on the other pair, and no shear.

Check with the transformation equations, Shigley [Eq. (3-8)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]) and
[Eq. (3-9)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/6/4[data-uuid-14ff63623e2043df82e4852c62eab368]), p. 103. They use the signed convention of Figure 3-10,
so $\tau_{xy} = -16$ MPa and a clockwise angle is negative,
$\phi = -14.0°$:

> $\sigma = \dfrac{\sigma_x + \sigma_y}{2} + \dfrac{\sigma_x - \sigma_y}{2}\cos 2\phi + \tau_{xy}\sin 2\phi = 10 + 30\cos(-28.1°) + (-16)\sin(-28.1°) = 10 + 26.5 + 7.5 = 44\ \text{MPa}$ ✓

> $\tau = -\dfrac{\sigma_x - \sigma_y}{2}\sin 2\phi + \tau_{xy}\cos 2\phi = -30\sin(-28.1°) + (-16)\cos(-28.1°) = 14.1 - 14.1 = 0$ ✓

**(e)** The maximum-shear element is the principal element turned $45°$
either way ($90°$ on the circle). Turned $45°$ counterclockwise from the
$\sigma_1$ direction, its faces sit $31.0°$ counterclockwise from $x$; that
face maps to the top of the circle, so it carries $\tau_1 = 34$ MPa in the
clockwise sense (the fourth panel). Turned $45°$ clockwise instead, its faces
sit $59.0°$ clockwise from $x$: the same square named from its other pair of
faces, which carry the 34 MPa counterclockwise. Either description is
correct. Every face carries the normal stress at the center of the circle:

> $\sigma_{\text{on max-shear faces}} = C = \mathbf{10}\ \text{MPa}$ (tension), with $\tau = 34$ MPa

Check with Eq. (3-8) at $\phi = +31.0°$:
$\sigma = 10 + 30\cos 62.0° + (-16)\sin 62.0° = 10 + 14.1 - 14.1 = 10$ MPa ✓.

**(f)** Ansys reports the three principal stresses in order. For plane stress
the third is zero, so *Maximum Principal* $= 44$ MPa, *Minimum Principal*
$= -24$ MPa (the middle one is 0), and *Maximum Shear*
$= (\sigma_{\max} - \sigma_{\min})/2 = (44 - (-24))/2 = 34$ MPa. Reading a
model's principal stresses is how Lab 2 and Lab 3 check a hand calculation.

Sanity check: $\sigma_1 + \sigma_2 = 20$ MPa $= \sigma_x + \sigma_y$ ✓ (the
sum is invariant). For the bracket, the point's largest tension is 44 MPa
and its largest shear is 34 MPa; how a ductile metal weighs the two against
its strength is the failure-theories unit.

**Common errors:** plotting the clockwise shear below the axis, or putting
$\tau_{xy} = +16$ MPa into the signed-shear equations of
[Figure 3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/26[data-uuid-c11ba2413515494b96641752ac94c1b7]/4/2[data-uuid-2fc35ddcbf3a469e95a9d1b461d336fd]/4/1:6[ati%2Con%20]), p. 103,
where this clockwise shear is $-16$ MPa (either one gives
$\phi_p = 14.0°$ counterclockwise, the wrong sense; the transformation check
above catches it); turning the element through the circle angle, $28.1°$,
instead of half of it; computing $R$ with $\sigma_x - \sigma_y = 60$ un-halved
(gives 62.1 MPa); forgetting the normal stress on the maximum-shear element
(its faces are not shear-only unless $C = 0$); reporting the Ansys *Maximum
Shear* as 22 MPa from $\sigma_1/2$ (that formula applies only when both
principals have the same sign).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Stress element drawn with correct senses (clockwise shear on the $x$ face) | 2 |
| (b) Face points placed correctly; $C = 10$ MPa | 3 |
| (b) $R = 34$ MPa (symbolic setup shown) | 3 |
| (c) $\sigma_1 = 44$ MPa and $\sigma_2 = -24$ MPa | 3 |
| (c) Extreme in-plane shear of magnitude 34 MPa. Either 34 MPa or the signed pair $\pm 34$ MPa earns it | 2 |
| (d) $\phi_p = 14.0°$ with the **clockwise** sense stated; principal element sketched | 3 |
| (e) Maximum-shear orientation ($45°$ from the principal element) and the 10 MPa normal stress on its faces | 2 |
| (f) Ansys values: Maximum Principal 44 MPa, Minimum Principal $-24$ MPa, Maximum Shear 34 MPa | 2 |

## Problem 3: Bench-vise screw: axial tension plus torsion (20 pts)

**Final answers:** $\sigma = 39.8$ MPa, $\tau = 29.8$ MPa; $C = 19.9$ MPa,
$R = 35.9$ MPa; $\sigma_1 = 55.8$ MPa, $\sigma_2 = -16.0$ MPa; extreme
in-plane shear 35.9 MPa; $n \approx 3.9$.

![Left: the stress element on the screw surface, 39.8 MPa tension along the screw axis, no stress across it, and 29.8 MPa shear. Right: Mohr's circle with the x-face point at (39.8, 29.8 clockwise), the y-face point at (0, 29.8 counterclockwise), center 19.9, radius 35.9, sigma 1 at 55.8 and sigma 2 at negative 16.0](figures/sol-p3-element-mohr.png)

**Solution.** Assumptions: the screw is a smooth round bar of the minor
diameter, loaded in the elastic range, with the clamping force and the full
handle torque on the same length; the point of interest is on the surface,
where the torsional shear is largest.

**(a)** Axial stress, Shigley [Eq. (3-25)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4/2[data-uuid-846113ae47a2418ca0a4cace257a9d6a]/22[data-uuid-3fb2302f557e4fa3b071e076da88dc25]/1:477[f%20t%2Che%20]), p. 112, with $P$ the
axial force and $A$ the cross-sectional area:

> $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (16\ \text{mm})^2}{4} = 201.1\ \text{mm}^2$

> $\sigma = \dfrac{P}{A} = \dfrac{8000\ \text{N}}{201.1\ \text{mm}^2} = \mathbf{39.8}\ \text{MPa}$ (tension)

Torsional shear stress at the surface, [Eq. (3-40)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/42[data-uuid-cd586822889c4b1eb0b95ee1016b10a7]/6[data-uuid-4c96ef1deb9744e58f3e6dc30919d618]/2[data-uuid-fde9eb1d7dcc4b42a1ba1e93a98ef34e]/2[data-uuid-46ccba9a0fb8498ab0e39f958e35d135]/2/2/4[data-uuid-ea62141ff2494e2381758c5f53db4af0]), p. 127
($Tr/J$ for a solid round bar):

> $\tau = \dfrac{16 T}{\pi d^3} = \dfrac{16 (24 \times 10^3\ \text{N·mm})}{\pi (16\ \text{mm})^3} = \mathbf{29.8}\ \text{MPa}$

**(b)** Stress element, the left panel of the figure above ($x$ along the
screw axis): $\sigma_x = 39.8$ MPa on the faces cut across the screw,
$\sigma_y = 0$ on the faces along it, and 29.8 MPa shear on all four faces.
The figure shows the handle turned so that the shear on the $x$ face turns
the element clockwise. Turn the handle the other way and every shear arrow
reverses, X moves below the axis, and the principal stresses do not change.
Either sense earns full credit if the element and the circle agree with each
other.

**(c)** Mohr's circle, with the center and radius from
[Eq. (3-14)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]), p. 104:

> $C = \dfrac{\sigma_x + 0}{2} = \mathbf{19.9}\ \text{MPa}$

> $R = \sqrt{19.9^2 + 29.8^2} = \mathbf{35.9}\ \text{MPa}$

> $\sigma_1 = C + R = \mathbf{55.8}\ \text{MPa}, \qquad \sigma_2 = C - R = \mathbf{-16.0}\ \text{MPa}$

> $\tau_{1,2} = \pm R = \mathbf{\pm 35.9}\ \text{MPa}$

> $\tan 2\phi_p = \dfrac{2(29.8)}{39.8} = 1.50, \qquad 2\phi_p = 56.3°, \qquad \phi_p = 28.2°$ from the screw axis, clockwise for the element in the figure

Sanity check: $\sigma_1 + \sigma_2 = 39.8$ MPa $= \sigma_x + \sigma_y$ ✓, and
with $\sigma_y = 0$ the product $\sigma_1 \sigma_2$ must equal $-\tau^2$:
$(55.8)(-16.0) = -893$ against $-(29.8)^2 = -888$ MPa², the same to rounding ✓.

**(d)** First-estimate factor of safety, with $S_y = 220$ MPa for AISI 1018
hot-rolled steel from Shigley
[Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
p. 1074:

> $n = \dfrac{S_y}{\sigma_1} = \dfrac{220}{55.8} = \mathbf{3.9}$

(3.94 unrounded, so 3.9 and 4.0 are the same answer.) This is only a first
look because comparing one principal stress with $S_y$ ignores how the
*combination* of stresses causes yielding; the proper tools (the
distortion-energy and maximum-shear-stress theories) come in the
failure-theories unit, and for this state they give a smaller factor, about
3.1 to 3.4, because they count the 35.9 MPa shear. A vise is also tightened
thousands of times, which is a fatigue question, and the thread root is a
stress raiser this smooth-bar model ignores. For the vise, a factor near 3 in
the body of the screw is comfortable; the threads are where the power-screw
chapter looks next.

**Common errors:** using $d$ in place of $r$ ($\sigma$ off by 4 from
$A = \pi r^2$, $\tau$ off by 2 from $Tr/J$); forgetting $\sigma_y = 0$ and
centering the circle at 39.8 instead of 19.9; reporting the extreme shear as
29.8 MPa (that is the *applied* torsional shear; the circle's radius,
35.9 MPa, is larger because the axial stress tilts the element); mixing N·m
with mm in the torsion formula (off by 10³); reporting $56.3°$, the angle on
the circle, as the angle on the screw.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) $\sigma = 39.8$ MPa with symbolic setup ($\sigma = P/A$) and units | 4 |
| (a) $\tau = 29.8$ MPa with symbolic setup ($\tau = 16T/(\pi d^3)$ or $Tr/J$) | 4 |
| (b) Stress element sketched with $x$ along the screw axis, carrying $\sigma_x$ and $\tau$, with $\sigma_y = 0$ shown or stated (bare $y$ faces count) | 3 |
| (c) Mohr's circle: $C = 19.9$ MPa, $R = 35.9$ MPa | 3 |
| (c) $\sigma_1 = 55.8$ MPa, $\sigma_2 = -16.0$ MPa, extreme shear 35.9 MPa | 4 |
| (d) $n \approx 3.9$ | 1 |
| (d) One sentence on why it is only a first estimate, naming the combined stress state or the failure criteria still to come | 1 |

## Problem 4: A shaft between two bearings, with an overhung pulley (25 pts)

**Final answers:** $R_A = 0.9$ kN, $R_B = 3.9$ kN (both up); $V = +0.9$,
$-2.1$, $+1.8$ kN on the three segments; $M = +135$ N·m at the gear,
$-180$ N·m at B, 0 at C; largest $|M| = 180$ N·m over bearing B, top surface
in tension there and bottom surface in tension at the gear;
$\sigma_{\max} = 117$ MPa; $n \approx 1.9$.

![Three aligned diagrams for the shaft: the free-body diagram with 0.9 kN up at A, 3.0 kN down at the gear, 3.9 kN up at B and 1.8 kN down at C; the shear diagram at plus 0.9 kN from A to the gear, minus 2.1 kN from the gear to B, and plus 1.8 kN from B to C, closing to zero at C; and the moment diagram rising to plus 135 N·m at the gear, crossing zero at 214 mm, falling to minus 180 N·m at B, and returning to zero at C](figures/sol-p4-vm-diagrams.png)

**Solution.** Assumptions: the bearings are simple supports (no moment), the
loads are point forces in one vertical plane, and the shaft's weight is
neglected, as the problem states.

**(a)** The free-body diagram is the top panel of the figure: both reactions
drawn up, the two loads down. Equilibrium, Shigley [Eq. (3-1)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/2/4[data-uuid-16e7dc8dd38043888866ac307e4919c1]) and
[Eq. (3-2)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/4/4[data-uuid-8b3ad7f192f64102a07a7e8634678dbd]), p. 92, with moments about A counterclockwise positive:

> $\sum M_A = R_B (0.300) - 3.0 (0.150) - 1.8 (0.400) = 0 \quad\Rightarrow\quad R_B = \dfrac{0.45 + 0.72}{0.300} = \mathbf{3.9}\ \text{kN (up)}$

> $\sum F_y = R_A + 3.9 - 3.0 - 1.8 = 0 \quad\Rightarrow\quad R_A = \mathbf{0.9}\ \text{kN (up)}$

Sanity check: moments about B give the same $R_A$:
$R_A (0.300) = 3.0 (0.150) - 1.8 (0.100) = 0.27$ kN·m, so $R_A = 0.9$ kN ✓.

**(b)** Shear, left to right, with each jump equal to the point load there:
$V = +0.9$ kN from A to the gear; at the gear it drops by 3.0 kN, from
$+0.9$ to $-2.1$ kN; at B the reaction lifts it by 3.9 kN, from $-2.1$ to
$+1.8$ kN; at C the belt pull drops it by 1.8 kN, from $+1.8$ to 0. ✓

Moment, from the area under $V$, Shigley [Eq. (3-6)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/6/4[data-uuid-14b1948f43f74b0792ab574fe443beb6]), p. 96
($M_B - M_A = \int_{x_A}^{x_B} V\, dx$):

> $M_G = 0.9 (0.150) \times 10^3 = \mathbf{+135}\ \text{N·m}$

> $M_B = 135 - 2.1 (0.150) \times 10^3 = 135 - 315 = \mathbf{-180}\ \text{N·m}$

> $M_C = -180 + 1.8 (0.100) \times 10^3 = \mathbf{0}$ at the free end ✓

Between the gear and B the moment falls through zero at
$x = 150 + 135/2.1 = 214$ mm.

**(c)** Largest $|M| = \mathbf{180}$ N·m, over bearing B, where the shear
changes sign by jumping from $-2.1$ to $+1.8$ kN. The moment there is negative
(hogging): the shaft is concave down over B, so the **top** surface is in
tension there. At the gear the moment is positive (sagging), so the
**bottom** surface is in tension. A rotating shaft carries both, in turn, at
every point on its surface.

**(d)** Bending stress with $d = 25$ mm, Shigley [Eq. (3-29a)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/26[data-uuid-db43db164ee842bf8024f094f962d7b6]/2[data-uuid-3f958176cf2d48bfbaad89f0b633f9e6]/2[data-uuid-6cc78b24a1bc4950a3da0f230cfa6c38]/2/2/4[data-uuid-71bd5174bbce400485cc0349db2d666c]),
p. 114, $\sigma_{\max} = Mc/I$, where $c$ is the distance from the neutral
axis to the outer fiber and $I = \pi d^4/64$ is the area moment of inertia
of a round section:

> $I = \dfrac{\pi d^4}{64} = \dfrac{\pi (25\ \text{mm})^4}{64} = 19{,}175\ \text{mm}^4, \qquad c = 12.5\ \text{mm}$

> $\sigma_{\max} = \dfrac{M c}{I} = \dfrac{(180 \times 10^3\ \text{N·mm})(12.5\ \text{mm})}{19{,}175\ \text{mm}^4} = \mathbf{117}\ \text{MPa}$

Equivalently $\sigma_{\max} = M/Z$ with $Z = I/c = \pi d^3/32 = 1534$ mm³,
[Eq. (3-29b)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/36[data-uuid-c48a70972277491fb38128ba1fc0b3dd]/2[data-uuid-e5ec7187db2047cb863687fcbcecce8b]/2[data-uuid-2b9c433bb87c4c03b409d433a2d0afbc]/2/2/4[data-uuid-408db42042284f2f8856ed726deb2900]). At the gear the same section gives
$135 \times 10^3/1534 = 88.0$ MPa, tension on the bottom. Sanity check: the
stresses scale with the moments, $88.0/117 = 135/180 = 0.75$ ✓.

**(e)** First-estimate factor of safety, with $S_y = 220$ MPa for AISI 1018
hot-rolled steel from
[Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
p. 1074:

> $n = \dfrac{S_y}{\sigma_{\max}} = \dfrac{220}{117} = \mathbf{1.9}$

What it leaves out, any one of which earns the point: the torque the gear
and pulley transmit once the shaft turns, which adds a torsional shear to
this bending stress and puts the tangential gear force in a second plane
(combined loading, Lecture 8, and a later homework); the transverse shear
(Lecture 6); the stress concentration at the bearing shoulder or the keyway
(Lecture 7); and that the shaft rotates, so this bending stress fully
reverses every revolution, which is a fatigue problem rather than a static
one. A factor under 2 before any of those are counted says a 25 mm 1018
shaft is marginal for these loads; the fatigue check of the shaft-design
unit is what would size it.

**Common errors:** using 100 mm as the belt pull's moment arm about A (it is
400 mm); a moment diagram that misses the sign change and stays positive to B;
reporting the largest shear as 3.9 kN (that is the *jump* at B, not the shear
on either side); a moment that does not close to zero at C (a reaction or a
moment arm is wrong); using $\pi d^4/32$ (that is $J$, for torsion) instead of
$\pi d^4/64$ for $I$; mixing N·m with mm in $Mc/I$ (off by 10³).

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| (a) Free-body diagram with both reactions, moment equation written symbolically | 3 |
| (a) $R_A = 0.9$ kN and $R_B = 3.9$ kN, both acting up, shown by arrows, by signs against stated assumed arrows, or in words | 3 |
| (b) $V$ diagram: segments of 0.9, 2.1 and 1.8 kN, each on the side of the axis your convention puts it on, with correct jumps, closing at C | 5 |
| (b) $M$ values 135 N·m at the gear, 180 N·m at B and 0 at C, each sagging or hogging as your diagram shows | 4 |
| (c) Largest $|M| = 180$ N·m located at B; top in tension at B, bottom at the gear | 3 |
| (d) Either $I = \pi d^4/64$ with $\sigma = Mc/I$, or $Z = \pi d^3/32$ with $\sigma = M/Z$, written symbolically with units; $\sigma_{\max} = 117$ MPa | 4 |
| (e) $n \approx 1.9$ and one thing the check leaves out | 3 |

## Problem 5: The Hyatt Regency walkway connection (20 pts)

**Final answers:** nut force on the fourth-floor beam $W = 90$ kN as designed,
$2W = 180$ kN as built; upper rod tension $2W = 180$ kN in both designs,
$\sigma = 224$ MPa; connection demand-to-capacity ratio 0.99 as designed
(90 kN against 91 kN), 2.2 as built (180 kN against 83 kN).

![Three free-body diagrams, every rod force drawn as tension pulling away from the body. As designed: the fourth-floor box beam with its walkway load W = 90 kN pulling down and the upper rod, through its nut, pulling up with W = 90 kN; the rod continues down past the beam and puts no other force on it. As built: the same beam with its walkway load W pulling down, the lower rod pulling down with another W, and the upper rod pulling up with 2W = 180 kN. Right: the upper rod cut above the fourth floor, carrying P = 2W = 180 kN, with both walkways, W each, hanging below it; the same in both designs](figures/sol-p5-fbd.png)

**Solution** (structured template, yours should have all seven parts).

- **Given:** two walkways on one line of hangers, each delivering $W = 90$ kN
  to a hanger (the report's 20.3 kip design reaction per walkway per
  connection); rod $d = 32$ mm treated as a plain bar, $S_y = 250$ MPa;
  connection ultimate capacity about 91 kN for the original continuous-rod
  detail and about 83 kN for the as-built detail; two designs, continuous
  rod versus two offset rods.
- **Find:** nut force on the fourth-floor beam in each design; upper rod
  tension and stress; connection demand-to-capacity ratio in each design;
  what changed and what did not.
- **Sketch:** the free-body diagram of the fourth-floor box beam in each
  design and the upper rod cut above the fourth floor (the figure above).
  A nut bearing up on the beam is the rod pulling up on it, and in the
  as-built design the lower rod's nut bearing down on the top of the beam is
  the lower rod pulling down on it. Drawing either force as a nut pushing on
  the beam, in the same direction, is the same free body.
- **Assumptions:** the loads are static and applied at the hanger; each rod
  is a two-force member in pure tension; the box beam is in equilibrium under
  the walkway load, the rod loads, and the nut force; both rods act on the
  same vertical line, so the 100 mm offset between the two as-built rods is
  ignored for the force balance (it adds a moment on the beam, which is part
  of why the real connection was even worse off).
- **Equations:** $\sum F_y = 0$ on each free body, Shigley
  [Eq. (3-1)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/2/4[data-uuid-16e7dc8dd38043888866ac307e4919c1]), p. 92; $\sigma = P/A$, [Eq. (3-25)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4/2[data-uuid-846113ae47a2418ca0a4cace257a9d6a]/22[data-uuid-3fb2302f557e4fa3b071e076da88dc25]/1:477[f%20t%2Che%20]),
  p. 112; demand-to-capacity ratio = nut force divided by that design's
  capacity.
- **Solve:**
  - **(a) Nut force.** As designed, cut the fourth-floor box beam free: its
    own walkway pulls down with $W$, the rod passes straight through, and the
    only thing holding the beam up is the nut under it, so
    $\sum F_y = N - W = 0$ and the nut delivers $\mathbf{W = 90}$ kN. The
    second-floor walkway hangs from the rod, not from the beam. As built, the
    same cut shows the beam holding up its own walkway ($W$) and, through the
    second rod hung from it, the walkway below ($W$), so
    $\sum F_y = N - W - W = 0$ and the nut on the upper rod delivers
    $\mathbf{2W = 180}$ kN.
  - **(b) Upper rod.** Cut the upper rod above the fourth floor. In both
    designs everything below that cut, two walkways, hangs from it:
    $P = 2W = \mathbf{180}$ kN, the same in both.

    > $A = \dfrac{\pi (32\ \text{mm})^2}{4} = 804\ \text{mm}^2, \qquad \sigma = \dfrac{180 \times 10^3\ \text{N}}{804\ \text{mm}^2} = \mathbf{224}\ \text{MPa}$

    (Against $S_y = 250$ MPa that is a factor of safety of only 1.1, thin
    but not the failure: the rods did not break.)

  - **(c) Connection.** As designed: $90/91 = \mathbf{0.99}$. As built:
    $180/83 = \mathbf{2.2}$.
  - **(d) What changed.** The rod tension and rod stress did not change.
    What changed was the load path: as built, the fourth-floor connection
    had to carry the second-floor walkway as well as its own, so its demand
    doubled, from 90 kN to 180 kN, against an estimated capacity of about
    83 kN.
- **Sanity check:** the rod carries the same 180 kN before and after the
  change, which matches the free bodies: the change moved the lower
  walkway's load *path*, not its magnitude, and the total hanging from the
  roof is unchanged. The ratios in (c) say where the problem was: even as
  designed the connection had essentially no margin over its estimated
  capacity (the investigation put the capacity a code-compliant connection
  needed at about 151 kN), and as built it was asked to carry about twice
  its estimated strength. Comparing a design load with a mean ultimate
  capacity is a quick way to see the load path, not a code check; a real
  check works with factored loads and nominal strengths.

**Common errors:** giving the as-built upper rod $W$ instead of $2W$ (both
walkways still hang from it); giving the as-designed nut $2W$ (the rod, not
the beam, carries the lower walkway past the fourth floor); using $d^2$
without the $\pi/4$ in $A$ (1,024 mm² instead of 804); dividing both
designs by the same capacity when the problem gives one for each detail.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| Full structured template present (all seven parts, including assumptions and sanity check) | 4 |
| (a) Two free-body diagrams of the fourth-floor beam, one per design, each in equilibrium, with every rod force drawn pulling away from the beam. Symbolic or numerical labels both count | 4 |
| (a) Nut force $W = 90$ kN as designed and $2W = 180$ kN as built | 3 |
| (b) Upper rod tension 180 kN in both designs, supported by a cut, an equilibrium equation, or a correct load-path argument | 2 |
| (b) $\sigma = 224$ MPa with $A$ set up symbolically and units carried | 2 |
| (c) Demand-to-capacity ratios 0.99 and 2.2, each against its own capacity | 3 |
| (d) One correct change and one correct thing that did not change. The load path, the nut force or the connection demand all count as the change; the upper rod's tension or stress counts as the constant | 2 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Solid or hollow spindle | | 15 |
| 2, Mohr's circle | | 20 |
| 3, Vise screw, axial plus torsion | | 20 |
| 4, Shaft on two bearings: diagrams and bending stress | | 25 |
| 5, Hyatt Regency connection | | 20 |
| **Total** | | **100** |

That total is your initial score. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: 70 earns back up to 70% of the
30 you missed, so up to 91.

## Sources and credits

- Problem 1: the hollow-shaft comparison of Shigley, *Mechanical Engineering
  Design*,
  [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4)
  (Torsion, p. 126; on p. 127, Eq. (3-37) is the surface shear stress,
  Eqs. (3-38) and (3-39) the polar second moment of a solid and of a hollow
  round section, and Eq. (3-40) the solid-bar form $16T/(\pi d^3)$). The
  book's own version is Problems
  [3-73](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/122[data-uuid-ad8ce15ae520473292173efb7206950d]/2[data-uuid-8112039eafca4c0a966e3b3ea825b40f]/4/1:28[eel%2C%20sh])
  (a 40 mm solid shaft replaced by a 40 by 36 mm hollow one: the loss of
  torque capacity and the saving in weight),
  [3-74](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/124[data-uuid-5ad2e96228444dccb99e14c4f2a91a30]/2[data-uuid-1f248534ca6c48a085634547933fc56c]/4/3:1[%2Cfor])
  (the same in terms of the diameter ratio), p. 166, and
  [3-75](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/126[data-uuid-3c716e743b8e4494937243fd36cec68d]/2[data-uuid-08e253e4e85f42bf930d83d65003b0a7]/4/1:31[ran%2Csmi])
  (sizing a hollow shaft to a stress limit), p. 167. The crank and spindle
  numbers are Lecture 2's (800 N on a 170 mm crank, 20 mm spindle) and the
  everyday-examples guide has the shafts (§8). The hollow-spindle product
  named is Shimano Hollowtech.
- Problem 2: the stress state of Shigley Problem
  [3-15(a)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/18[data-uuid-c540ed6cb6aa42c5910bfa7a9a3a6168]/2[data-uuid-a95ac0780d864256b0c3afc1a56b2709]/4/1:30[s%20s%2Ctat]),
  p. 156 ($\sigma_x = 20$, $\sigma_y = -10$, $\tau_{xy} = 8$ kpsi clockwise;
  the book asks for the labeled circle, the principal stresses, the angle to
  $\sigma_1$, and both rotated elements), with the numbers doubled and read
  in MPa, so the circle is an 8-15-17 triangle; worked Examples
  [3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934])
  and
  [3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935])
  in
  [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4),
  pp. 104 to 107.
- Problem 3: original, in the style of the combined axial and torsion
  examples of Shigley Ch. 3
  ([§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4),
  p. 112, and
  [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4),
  p. 126); the vise screw as a power screw is Shigley Ch. 8. Material
  properties from Shigley
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074.
- Problem 4: the problem type of Shigley Problems
  [3-36 to 3-39](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/162[data-uuid-1b0907f1757f406796aeddba277f182f]!/4/2[data-uuid-fc4faf36b1f94394b1aba8b45eb2d414]/6[data-uuid-23080620e9ed4628a3c51becc5f67176]/60[data-uuid-c8c14518c07c4b938226113f13f2e88a]/2[data-uuid-ec5368806e0b483fa56e474fff547c1c]/4/1:30[%20th%2Ce%20f]),
  p. 159 (for an illustrated beam, the locations and magnitudes of the
  largest bending stress from $M$ and the largest shear stress from $V$); the
  bending stress is
  [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
  p. 114; everyday-examples guide §8. Worked
  [Example 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/2[data-uuid-92dfef74510c4d139feeee92e362bb36]/1:9[e%203%2C%E2%80%933])
  ([§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4),
  p. 99) is the same kind of shaft with the torque on, two gears and one
  pair of diagrams per plane in
  [Figure 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/12/18[data-uuid-6e100dd8e5f3414baa3d33e0f394dd91]/4/2[data-uuid-2fde26634207458b82ef3d6976c488dd]/4),
  p. 99, with the moments added as vectors; Problem 4 is the shaft at rest,
  before any torque, so it stays in one plane.
- Problem 5: the Hyatt Regency walkway collapse, Kansas City, July 17, 1981.
  Numbers rounded from Marshall, R. D., et al., *Investigation of the Kansas
  City Hyatt Regency Walkways Collapse*, NBS Building Science Series 143,
  National Bureau of Standards, 1982 (rod diameter 1.25 in; design reaction
  20.3 kip per walkway per connection; estimated mean ultimate capacity of
  the six as-built fourth-floor connections 18.6 kip, about 83 kN, and about
  91 kN for the original detail). The course's case-study notes for Lecture 3
  draw on the same report.
- Figures: course-drawn with
  [`figures/make_figures.py`](figures/make_figures.py).

*This guide follows the course
homework solution-guide template.*
