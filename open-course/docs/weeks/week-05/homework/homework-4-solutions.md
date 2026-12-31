# Homework 4: Solution Guide (self-grading)

**For:** [Homework 4](index.md), due Friday, October 2, 2026, 5:00 pm MT.
**Released:** Monday, October 5, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, October 8, 2026, 11:59 pm MT.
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
followed by any corrections on new pages. Everything is due Thursday, October 8, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 2.70 versus 2.71 mm), that is
rounding, full credit. If they differ by a factor of 2, 16, or a power of ten,
find the reason (radius versus diameter, $b$ and $h$ swapped, mm versus m, E in
GPa against lengths in meters) and note it in your margin.

**Signs.** This guide follows Shigley and the lecture presentations: the
deflection $y$ is positive upward, so a sag is negative, and a bending moment
is positive when it bends the beam concave upward. A magnitude with its
direction stated ("2.70 mm downward") earns every row that asks for a
deflection. Table A-9 writes a beam's length as $l$; this guide writes $L$, as
the homework does.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Bending stress and deflection: footbridge plank (10 pts)

**Final answers:** 400 N at each support; $M_{\max} = 400$ N·m at midspan;
$\sigma_{\text{flat}} = 11.9$ MPa, $\sigma_{\text{edge}} = 3.22$ MPa, stress
ratio 3.68 (= 140/38); sag 18.9 mm flat and 1.39 mm on edge, ratio 13.6
(= (140/38)²); the flat plank sags 3.4 times the 5.56 mm limit and fails it.

![Three stacked panels sharing a horizontal axis from 0 to 2.0 m. Top: the plank as a free body with the 800 N hiker load at midspan and 400 N reactions at each end. Middle: the shear diagram, +400 N from the left support to midspan and minus 400 N from midspan to the right support, crossing zero at midspan. Bottom: the moment diagram, a triangle rising from zero at each support to 400 N·m at midspan](figures/sol-p1-vm-diagrams.png)

**Solution.**

**(a)** Free-body diagram: the plank on a pin and a roller with
$F = 800$ N at midspan (figure above). By symmetry, or from moments about
either support:

$$R_A = R_B = \frac{F}{2} = 400\ \text{N}$$

The shear is $+400$ N from the left support to the hiker and $-400$ N beyond
him. Because $dM/dx = V$
([§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94), the moment rises linearly while $V$ is positive,
peaks where $V$ changes sign, under the hiker, and falls back to zero:

$$M_{\max} = \frac{FL}{4} = \frac{(800\ \text{N})(2.0\ \text{m})}{4} = 400\ \text{N·m}\quad\text{at midspan}$$

The area under the shear diagram from 0 to 1.0 m, $(400\ \text{N})(1.0\ \text{m})$,
gives the same number.

**(b)** Laid flat, the plank bends about the axis parallel to the 140 mm side,
so the width is $b = 140$ mm and the depth, measured in the direction of the
load, is $h = 38$ mm. With $c = h/2$, the bending stress
$\sigma = Mc/I$ ([§3-10, Eq. (3-29)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/26[data-uuid-db43db164ee842bf8024f094f962d7b6]/2[data-uuid-3f958176cf2d48bfbaad89f0b633f9e6]/2[data-uuid-6cc78b24a1bc4950a3da0f230cfa6c38]/2/2/4[data-uuid-71bd5174bbce400485cc0349db2d666c]), p. 114) is $\sigma = M/Z$ with
section modulus $Z = I/c = bh^2/6$:

$$Z_{\text{flat}} = \frac{bh^2}{6} = \frac{(140)(38)^2}{6} = 3.369 \times 10^{4}\ \text{mm}^3$$

$$\sigma_{\text{flat}} = \frac{M}{Z} = \frac{400 \times 10^{3}\ \text{N·mm}}{3.369 \times 10^{4}\ \text{mm}^3} = 11.9\ \text{MPa}$$

compression on the top face and tension on the bottom face, at midspan.

**(c)** On edge the dimensions trade places, $b = 38$ mm and $h = 140$ mm:

$$Z_{\text{edge}} = \frac{(38)(140)^2}{6} = 1.241 \times 10^{5}\ \text{mm}^3, \qquad \sigma_{\text{edge}} = \frac{400 \times 10^{3}}{1.241 \times 10^{5}} = 3.22\ \text{MPa}$$

$$\frac{\sigma_{\text{flat}}}{\sigma_{\text{edge}}} = \frac{Z_{\text{edge}}}{Z_{\text{flat}}} = \frac{(38)(140)^2}{(140)(38)^2} = \frac{140}{38} = 3.68$$

Joists go on edge because the section modulus $bh^2/6$ grows with the square
of the depth and only linearly with the width, so the same piece of wood
standing up carries 1/3.7 of the bending stress it carries flat, and, as part
(d) shows, sags 1/13.6 as much.

**(d)** [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, case 5 (simple supports, center load),
at midspan:

$$y_{\max} = -\frac{FL^3}{48EI}$$

where $E = 11$ GPa is the modulus of Douglas fir along the grain (the value
Shigley Table A-5 also lists) and $I = bh^3/12$ is the second moment of area
about the bending axis. Laid flat:

$$I_{\text{flat}} = \frac{(140)(38)^3}{12} = 6.402 \times 10^{5}\ \text{mm}^4 = 6.402 \times 10^{-7}\ \text{m}^4, \qquad EI = 7042\ \text{N·m}^2$$

$$y_{\text{flat}} = -\frac{(800)(2.0)^3}{48(7042)}\ \text{m} = -18.9\ \text{mm}$$

On edge:

$$I_{\text{edge}} = \frac{(38)(140)^3}{12} = 8.689 \times 10^{-6}\ \text{m}^4, \qquad EI = 95{,}580\ \text{N·m}^2, \qquad y_{\text{edge}} = -1.39\ \text{mm}$$

The ratio is $18.9/1.39 = 13.6 = (140/38)^2$. The limit is
$L/360 = 2000/360 = 5.56$ mm, so the flat plank sags **3.4 times** the limit
and **fails**; on edge it passes, with its sag at a quarter of the limit.

Why the square: swapping $b$ and $h$ multiplies $I = bh^3/12$ by $(h/b)^2$ but
$Z = bh^2/6$ only by $h/b$. The sag goes as $1/I$ and the stress as $1/Z$, so
the sag ratio is the square of the stress ratio. The stress keeps one power
fewer because the deeper section also puts its outer fiber farther from the
neutral axis ($c$ grows with $h$).

**Sanity check:** 18.9 mm is $L/106$, a bounce anyone would feel, under a
bending stress of only 11.9 MPa. The flat plank fails on stiffness, not on
strength, like the shelf that opens Lecture 11. For the bridge, orientation
matters more than the wood: the same plank on edge passes.

**Common errors:** $M = FL/2$ or $FL$ (the 1/4 belongs to a midspan point load
on a simple span); swapping $b$ and $h$, which gives the on-edge answer for the
flat case and inverts both ratios; $Z$ or $I$ in mm³ or mm⁴ against moments in
N·m (off by $10^3$ or more); using the uniform-load case,
$5wL^4/(384EI)$, for a point load; reporting the deflection ratio as 3.7 by
assuming it matches the stress ratio.

**Self-grading checklist (10 pts):**

| Item | Pts |
|---|---:|
| (a) Reactions of 400 N at each support, the shear diagram (+400 N, then −400 N) and the moment diagram drawn, and $M_{\max} = 400$ N·m located at midspan, from $FL/4$ or from the area under the shear diagram | 2 |
| (b) $\sigma_{\text{flat}} = 11.9$ MPa, with the section property shown ($Z = bh^2/6$ with $b = 140$ mm and $h = 38$ mm, or $I$ and $c$) and units carried | 2 |
| (c) $\sigma_{\text{edge}} = 3.22$ MPa with the rotated section's property shown, the flat-over-edge ratio 3.7 (140/38), and a joist sentence that argues correctly from the section modulus, the second moment of area, the bending stress or the deflection | 2 |
| (d) $y = -FL^3/(48EI)$ (or its magnitude $FL^3/(48EI)$ with the sag stated as downward) written before numbers, the flat sag of 18.9 mm (negative, or a magnitude stated as downward), and the verdict against the 5.56 mm limit: the flat plank fails | 2 |
| (d) On edge 1.39 mm, the ratio 13.6, and one sentence on why it is the square of the stress ratio: swapping $b$ and $h$ changes $I$ by $(h/b)^2$ but $Z$ only by $h/b$, in any equivalent wording | 2 |

## Problem 2: Superposition with tabulated cases: dorm closet rod (20 pts)

**Final answers:** $I = 7.68 \times 10^{-9}$ m⁴ (7,676 mm⁴); sag from the
clothes 1.02 mm and from the garment bag 1.81 mm; total 2.83 mm, which passes
the 3.33 mm limit with 0.50 mm to spare (85% of the limit).

![Three simply supported beams in a row joined by a plus sign and an equals sign, each drawn with its exaggerated deflected shape over a dashed straight line. Left: uniform load of 60 N/m alone, midspan deflection minus 1.02 mm, Table A-9 case 7. Middle: 80 N center load alone, minus 1.81 mm, Table A-9 case 5. Right: both loads together, minus 2.83 mm, the two sags added at midspan](figures/sol-p2-superposition.png)

**Solution.**

**(a)** The inner diameter is the outer diameter less two walls:
$d_i = d_o - 2t = 25 - 2(1.5) = 22$ mm. For a hollow circle:

$$I = \frac{\pi\left(d_o^4 - d_i^4\right)}{64} = \frac{\pi\left(25^4 - 22^4\right)}{64} = 7676\ \text{mm}^4 = 7.68 \times 10^{-9}\ \text{m}^4$$

$$EI = (207 \times 10^{9}\ \text{Pa})(7.68 \times 10^{-9}\ \text{m}^4) = 1589\ \text{N·m}^2$$

A solid 25 mm bar would have $I = \pi(25)^4/64 = 19{,}175$ mm⁴. The tube keeps
40 percent of that with less than a quarter of the steel, because the metal it
leaves out is near the axis, where it contributes least to $I$.

**(b)** Each load alone, from [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, at midspan (figure
above). Case 7, simple supports with a uniform load $w$:

$$y_w = -\frac{5wL^4}{384EI} = -\frac{5(60)(1.2)^4}{384(1589)}\ \text{m} = -1.02\ \text{mm}$$

Case 5, simple supports with a center load $F$:

$$y_F = -\frac{FL^3}{48EI} = -\frac{80(1.2)^3}{48(1589)}\ \text{m} = -1.81\ \text{mm}$$

Superposition ([§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187) adds the two deflections at the same
point and in the same direction:

$$y = y_w + y_F = -1.02 + (-1.81) = -2.83\ \text{mm}$$

Adding is valid because the steel stays linear elastic and a 2.8 mm sag on a
1.2 m span does not change the geometry either load acts on.

**(c)** The limit is $L/360 = 1200/360 = 3.33$ mm. The rod sags 2.83 mm, so it
**passes**, with 0.50 mm to spare: the sag is 85 percent of the limit.

**Sanity check:** the 80 N bag makes 64 percent of the sag while the clothes
weigh 72 N in all ($wL$), because a load at midspan bends the rod more than the
same load spread along it. The margin is thin for exactly that reason: a
second bag hung at midspan adds another 1.81 mm and takes the rod to 4.64 mm,
over the limit.

**Common errors:** using the solid-bar $I = \pi d^4/64$ (2.5 times too stiff);
$d_i = 23.5$ mm from subtracting the wall once; $L^3$ in the uniform case or
$L^4$ in the point case (a units check on each term catches both); lumping the
loads into one force $wL + F$ and using a single formula (superposition adds
deflections, and the two cases have different formulas).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| Sketch of the rod on its two supports with both loads marked (drawing the two load cases separately is recommended, not required) | 4 |
| (a) $I = \pi(d_o^4 - d_i^4)/64$ (or $\pi(r_o^4 - r_i^4)/4$) written for the hollow section with $d_i = 22$ mm, and $I = 7.68 \times 10^{-9}$ m⁴ (7,676 mm⁴) | 4 |
| (b) Sag from the clothes, 1.02 mm, from $5wL^4/(384EI)$ | 4 |
| (b) Sag from the garment bag, 1.81 mm, from $FL^3/(48EI)$ | 4 |
| (c) Total 2.83 mm compared with $L/360 = 3.33$ mm, the verdict (passes), and the margin in any form: 0.50 mm, about 15 percent under the limit, or 85 percent of it | 4 |

## Problem 3: Deflection by integration: wall-mounted bike-rack arm (20 pts)

**Final answers:** $M(x) = -F(L - x)$; $y(x) = Fx^2(x - 3L)/(6EI)$; tip
deflection $-FL^3/(3EI) = -2.70$ mm; tip slope $-FL^2/(2EI) = -0.0135$ rad
$= -0.77°$ (the tip drops and tilts downward).

![Left: the free body of the arm from a cut at x to the tip, with the 200 N bike load hanging down at the tip, the shear force V acting up and the bending moment M drawn in its positive sense on the cut face, and the lever arm L minus x dimensioned. Right: the elastic curve y against x from the wall, starting flat at the wall and dropping to minus 2.70 mm at the 300 mm tip, where the slope is minus 0.0135 rad, minus 0.77 degrees](figures/sol-p3-cut-and-curve.png)

**Solution.**

**(a)** Cut the arm at $x$ and keep the piece from the cut to the tip (figure
above), with $V$ and $M$ drawn in their positive senses
([§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94). Moments about the cut:

$$M + F(L - x) = 0 \quad\Rightarrow\quad M(x) = -F(L - x) = F(x - L)$$

The moment is negative everywhere (the arm bends concave downward), largest
in magnitude at the wall, $M(0) = -FL = -60$ N·m, and zero at the tip.

**(b)** Moment and curvature, [Eq. (4-12)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/38[data-uuid-641d9ef651f44116b8e0ffae45b9796d]/2[data-uuid-bdb9ee0a5eeb4ba6b2c5a94add010600]/2[data-uuid-9dec9177152a437b99a8816098e5127f]/2/6/4[data-uuid-2d1c800f0ba845e4a0ce706291bd92d4]), §4-3, p. 183:

$$EI\,\frac{d^2y}{dx^2} = M(x) = F(x - L)$$

Integrating once gives the slope $\theta = dy/dx$ and a first constant:

$$EI\,\frac{dy}{dx} = F\left(\frac{x^2}{2} - Lx\right) + C_1$$

Integrating again gives the deflection and a second constant. Keep the
$C_1 x$ term: it happens to vanish here, and dropping it is the habit that
breaks the first time a boundary condition makes $C_1 \neq 0$.

$$EI\,y = F\left(\frac{x^3}{6} - \frac{Lx^2}{2}\right) + C_1 x + C_2$$

The wall supplies both boundary conditions. No rotation, $\theta(0) = 0$,
gives $C_1 = 0$; no deflection, $y(0) = 0$, gives $C_2 = 0$. So

$$y(x) = \frac{F}{EI}\left(\frac{x^3}{6} - \frac{Lx^2}{2}\right) = \frac{Fx^2(x - 3L)}{6EI}$$

and at the tip, $x = L$:

$$y(L) = -\frac{FL^3}{3EI}, \qquad \theta(L) = \frac{F}{EI}\left(\frac{L^2}{2} - L^2\right) = -\frac{FL^2}{2EI}$$

**(c)** Section and stiffness:

$$I = \frac{\pi d^4}{64} = \frac{\pi (16)^4}{64} = 3217\ \text{mm}^4 = 3.217 \times 10^{-9}\ \text{m}^4, \qquad EI = 666\ \text{N·m}^2$$

$$y(L) = -\frac{(200)(0.300)^3}{3(666)}\ \text{m} = -2.70\ \text{mm}$$

$$\theta(L) = -\frac{(200)(0.300)^2}{2(666)} = -0.0135\ \text{rad} = -0.77°$$

**Sanity check:** [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, case 1 (cantilever, end load)
lists the same curve, $y = Fx^2(x - 3l)/(6EI)$, and
$y_{\max} = -Fl^3/(3EI)$, so the derivation agrees with the table. A second
check needs no table: $y(L)/\theta(L) = 2L/3 = 200$ mm, and
$2.70/0.0135 = 200$ mm. A 2.7 mm droop is 0.9 percent of the arm's length and
the tip tilts less than a degree, so the bike does not slide off. What limits
this arm is the bending stress at the wall,
$32FL/(\pi d^3) = 149$ MPa, not its deflection.

**Common errors:** writing $M(x) = -Fx$, which measures $x$ from the tip, and
then applying the wall's conditions at $x = 0$ (with $x$ from the tip they
belong at $x = L$); dropping $C_1 x$ from the second integration; applying
$y(L) = 0$ at the free tip; using $d$ in $\pi r^4/4$ (16 times too large);
reporting the slope in radians where the problem asks for degrees.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Free-body diagram of the arm cut at $x$, and $M(x) = -F(L - x)$, or equivalently $F(x - L)$. A different sign convention earns it if it is stated and carried through consistently | 4 |
| (b) Two integrations with both constants $C_1$ and $C_2$ shown, including the $C_1 x$ term | 4 |
| (b) Boundary conditions at the wall, zero deflection and zero slope, applied to give $C_1 = C_2 = 0$ | 3 |
| (b) Symbolic tip results $-FL^3/(3EI)$ and $-FL^2/(2EI)$, or their magnitudes with the downward direction stated | 4 |
| (c) Tip deflection 2.70 mm and tip slope 0.77° (0.0135 rad) with units, and the deflection checked against Table A-9 case 1 | 5 |

## Problem 4: Reading a Table A-9 row as a curve: hanging-plant bracket (25 pts)

**Final answers:** $I = 1.638 \times 10^{-8}$ m⁴ (16,384 mm⁴); tip deflection
1.13 mm downward; midspan 0.354 mm downward; ratio 5/16 = 0.3125; the midspan
hook sits 0.21 mm higher than a straight-line guess of half the tip deflection
(0.566 mm).

![The deflection curve y against x from the wall for the plant bracket, starting flat at the wall and dropping to minus 1.13 mm at the 400 mm tip, beside a dashed straight line from the wall to the tip. At midspan the curve is at minus 0.354 mm, five sixteenths of the tip value, and the straight line is at minus 0.566 mm, half the tip value; the curve is 0.21 mm higher](figures/sol-p4-curve.png)

**Solution.**

**(a)** The 32 mm dimension is vertical, in the direction of the load, so it
is the depth $h$; the 6 mm thickness is the width $b$:

$$I = \frac{bh^3}{12} = \frac{(6)(32)^3}{12} = 16384\ \text{mm}^4 = 1.638 \times 10^{-8}\ \text{m}^4, \qquad EI = 3391\ \text{N·m}^2$$

[Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, case 1 (cantilever, end load), with the table's
$F$ as the plant load $P = 180$ N:

$$y_{\text{tip}} = -\frac{PL^3}{3EI} = -\frac{(180)(0.400)^3}{3(3391)}\ \text{m} = -1.13\ \text{mm}$$

**(b)** The same row gives the whole curve, with $x$ measured from the wall:

$$y(x) = \frac{Px^2(x - 3L)}{6EI}$$

At the planned hook, $x = L/2 = 200$ mm:

$$y\!\left(\frac{L}{2}\right) = \frac{P\,(L^2/4)(L/2 - 3L)}{6EI} = \frac{P\,(L^2/4)(-5L/2)}{6EI} = -\frac{5PL^3}{48EI}$$

$$= -\frac{5(180)(0.400)^3}{48(3391)}\ \text{m} = -0.354\ \text{mm}$$

**(c)** The ratio of the two:

$$\frac{y(L/2)}{y(L)} = \frac{5PL^3/(48EI)}{PL^3/(3EI)} = \frac{15}{48} = \frac{5}{16} = 0.3125$$

It is not one half because the deflected arm is a curve, not a straight line.
It leaves the wall with zero slope, so near the wall the deflection grows
roughly as $x^2$, and most of the tip's drop builds up over the outer half
(figure above). A straight-line guess puts the hook at half the tip
deflection, $1.13/2 = 0.566$ mm; the curve puts it at 0.354 mm, so the hook
hangs **0.21 mm higher** than that guess.

**Sanity check:** at $x = L$ the curve returns $-PL^3/(3EI)$, the tip value
from (a). The ratio 5/16 holds for any tip-loaded cantilever, since $P$, $E$
and $I$ cancel. Every deflection here is under 1.2 mm, so the bracket is
stiff enough for a plant; reading a table row as a curve is how you find the
deflection at a gear or a bearing along a shaft, which is where it matters.

**Common errors:** swapping $b$ and $h$ (576 mm⁴, 28 times too flexible, and a
tip deflection of 32 mm); measuring $x$ from the free end, which turns the same
row into the wrong curve; answering "half" without substituting; integrating
the table's curve again (it already is the deflection); comparing the hook
with the tip (0.78 mm) instead of with the straight-line guess.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Sketch with the wall, the tip load and the midspan point marked | 4 |
| (a) $I = 1.638 \times 10^{-8}$ m⁴ (16,384 mm⁴) from $bh^3/12$ with the 32 mm dimension as the depth $h$ | 5 |
| (a) Tip deflection 1.13 mm from $PL^3/(3EI)$ (negative, or a magnitude stated as downward) | 5 |
| (b) The curve $y = Px^2(x - 3L)/(6EI)$ written from Table A-9 case 1 and evaluated at $x = 200$ mm, directly or through $-5PL^3/(48EI)$: 0.354 mm (negative, or a magnitude stated as downward) | 6 |
| (c) The ratio 5/16 (0.3125); a reason it is not one half (the arm leaves the wall with zero slope and curves, so the deflection is not proportional to $x$), in any wording; and the hook 0.21 mm higher than the straight-line guess of 0.566 mm | 5 |

## Problem 5: Sizing from a deflection limit: pine bookshelf (25 pts)

**Final answers:** $y(h) = -\dfrac{12}{Ebh^3}\left(\dfrac{5wL^4}{384} + \dfrac{FL^3}{48}\right)$;
the 2.50 mm limit needs $h \geq 18.45$ mm, so 19 mm (2.29 mm); the 18 mm board
sags 2.69 mm, 0.19 mm (7.6%) over; 19 mm uses 5.6% more wood; with the books
doubled the 19 mm board sags 3.88 mm and fails; a doubled measurement implies
$E = 4.5$ GPa; $\sigma = 2.78$ MPa and $n = 21.6$.

![Midspan sag of the shelf against its thickness h from 14 to 26 mm, for 22 kg of books (solid curve) and for 44 kg (dashed curve), with a horizontal line at the 2.50 mm limit. The solid curve crosses the limit at h equal to 18.45 mm; the 18 mm board sits above the limit at 2.69 mm and the 19 mm board below it at 2.29 mm. With the books doubled the 19 mm board sags 3.88 mm and the curve crosses the limit at 22.0 mm](figures/sol-p5-sag-vs-h.png)

**Solution** (structured template; yours should have all seven parts).

- **Given:** span $L = 900$ mm between two brackets, treated as simple
  supports; width (front to back) $b = 250$ mm; pine, $E = 9$ GPa; 22 kg of
  books spread evenly; a 6 kg speaker at midspan; limit $L/360$; an 18 mm
  board in stock; modulus of rupture 60 MPa.
- **Find:** the midspan sag as a function of thickness $h$; the smallest
  whole-millimeter $h$ that passes; the 18 mm board's sag; the doubled-books
  check; the $E$ that explains a doubled measurement; the bending stress and
  factor of safety of the 18 mm board.
- **Sketch:** the problem figure, with the uniform load $w$ and the point load
  $F$ labeled, and the cross-section $b \times h$ with $h$ vertical.
- **Assumptions:** the brackets act as simple supports; linear elastic
  material and small deflections, so the two cases add; the shelf's own weight
  is neglected; short-term static load; $g = 9.81$ m/s².
- **Equations:** $w = m_{\text{books}}\,g/L$ and $F = m_{\text{speaker}}\,g$;
  $I = bh^3/12$; [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, case 7, $y_w = -5wL^4/(384EI)$,
  and case 5, $y_F = -FL^3/(48EI)$; $y = y_w + y_F$
  ([§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187); $M_{\max} = wL^2/8 + FL/4$;
  $\sigma = Mc/I$ with $c = h/2$ ([§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114);
  $n = \text{MOR}/\sigma$.
- **Solve:**

**(a)** Loads:

$$w = \frac{(22)(9.81)}{0.900} = 239.8\ \text{N/m}, \qquad F = (6)(9.81) = 58.9\ \text{N}$$

Both cases peak at midspan, so the sags add there, with $I = bh^3/12$:

$$y(h) = -\frac{5wL^4}{384EI} - \frac{FL^3}{48EI} = -\frac{12}{Ebh^3}\left(\frac{5wL^4}{384} + \frac{FL^3}{48}\right)$$

The two conditions for adding them: the pine stays **linear elastic**, and
the **deflections stay small**, so neither load changes the geometry the other
acts on.

**(b)** Set the sag equal to the limit, $L/360 = 900/360 = 2.50$ mm, and
solve for $h$:

$$h_{\min} = \left[\frac{12}{Eb\,(L/360)}\left(\frac{5wL^4}{384} + \frac{FL^3}{48}\right)\right]^{1/3}$$

The term in parentheses is $2.049 + 0.894 = 2.943$ N·m³, so

$$h_{\min} = \left[\frac{12(2.943)}{(9 \times 10^{9})(0.250)(0.00250)}\right]^{1/3}\ \text{m} = 18.45\ \text{mm}$$

Rounded **up** to a whole millimeter, $h = 19$ mm, which sags 2.29 mm.

**(c)** The 18 mm board: $I = (250)(18)^3/12 = 1.215 \times 10^{-7}$ m⁴ and
$EI = 1094$ N·m², so

$$y_w = -1.87\ \text{mm}, \qquad y_F = -0.82\ \text{mm}, \qquad y = -2.69\ \text{mm}$$

It misses the 2.50 mm limit by 0.19 mm, 7.6 percent. The 19 mm board uses
$19/18 - 1 = 5.6$ percent more wood and cuts the sag by 15 percent, because
the sag goes as $1/h^3$: $(18/19)^3 = 0.85$.

With the books doubled, $w = 479.6$ N/m and the 19 mm board sags 3.88 mm, so
**no**, it no longer passes; that load needs $h \geq 22.0$ mm, a 22 mm board.

**(d)(i)** Everything in $y(h)$ except $E$ is held fixed, and $y \propto 1/E$,
so a measured sag of twice the computed one implies

$$E = (9\ \text{GPa})\,\frac{2.69}{5.38} = 4.5\ \text{GPa}$$

**(ii)** 4.5 GPa is below the 8 to 14 GPa range for pine by nearly a factor of
two, so the tabulated modulus is the least likely culprit. The error is more
likely in another assumption: brackets that flex or let the shelf slide
rather than acting as clean supports, a board thinner than its nominal 18 mm
(at 17 mm the sag is $(18/17)^3 = 1.19$ times larger), more load than 22 kg,
or a longer span. A second answer is also defensible: wood creeps under a
load left on it for months, so its long-term stiffness is lower than the
short-term $E$; that is the material, but not the property this model used.

**(iii)** Largest moment, at midspan, superposing the same two cases:

$$M_{\max} = \frac{wL^2}{8} + \frac{FL}{4} = \frac{(239.8)(0.900)^2}{8} + \frac{(58.9)(0.900)}{4} = 24.3 + 13.2 = 37.5\ \text{N·m}$$

$$\sigma = \frac{Mc}{I} = \frac{(37.5)(0.009)}{1.215 \times 10^{-7}}\ \text{Pa} = 2.78\ \text{MPa}, \qquad n = \frac{60}{2.78} = 21.6$$

The shelf fails its sag limit while carrying a factor of safety of 21.6
against fracture. Sag and strength are separate checks, and a part that sags
more than predicted is not, on that evidence alone, about to break. What the
unexplained sag does say is that the model is wrong somewhere, and the 21.6
was computed with that same model. At Hartford, the measured deflections were
evidence that the analysis did not describe the real roof, and the same
analysis was the one saying the members were adequate.

- **Sanity check:** the books make 70 percent of the sag and the speaker 30
  percent; 2.69 mm on a 900 mm span is $L/335$, a sag you can see. For the
  design: buy the 19 mm board, and if the books are ever doubled, add a third
  bracket at midspan rather than a thicker board, since halving the span cuts
  the uniform-load sag by at least a factor of 16.

**Common errors:** taking the 250 mm width as the bending depth (the thickness
$h$ resists the bending); forgetting that the sag goes as $h^3$, so a 10 percent
thicker board is not a 10 percent smaller sag; lumping the loads into one
force and one formula; using kilograms as newtons; rounding 18.45 mm down to
18 mm; inverting the ratio in (d)(i) and reporting 18 GPa; using $c = h$
instead of $h/2$ in (iii).

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template, all seven parts present with something written under each, not headings alone | 5 |
| (a) $y(h)$ written symbolically before any numbers, with both Table A-9 cases and $I = bh^3/12$ | 5 |
| (a) The two superposition conditions stated: linear elastic material and small deflections, in any equivalent wording | 3 |
| (b) $h_{\min} = 18.45$ mm (small differences from rounding or from $g = 9.8$ m/s² are fine), rounded up to 19 mm | 4 |
| (c) 18 mm board evaluated at 2.69 mm and compared with the 2.50 mm limit | 3 |
| (c) Doubled-books answer (no, it no longer passes) with a reason, such as the 3.88 mm sag of the 19 mm board | 1 |
| (d)(i) $E = 4.5$ GPa, back-solved from the sag being inversely proportional to $E$ or by solving the deflection formula for $E$, rather than guessed | 2 |
| (d)(ii) 4.5 GPa placed below the 8 to 14 GPa range, with a reasoned sentence on where the error lies: another assumption (supports, load, thickness, span) or long-term creep of the wood | 1 |
| (d)(iii) $\sigma = 2.78$ MPa and $n$ of about 21 to 22, with a sentence that keeps sag and strength separate | 1 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Footbridge plank: stress and deflection | | 10 |
| 2, Closet rod by superposition | | 20 |
| 3, Bike-rack arm by integration | | 20 |
| 4, Plant bracket: a table row as a curve | | 25 |
| 5, Sizing the shelf from a deflection limit | | 25 |
| **Total** | | **100** |

That total is your initial score. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: 70 earns back up to 70% of the
30 you missed, so up to 91.

## Sources and credits

- Problem 1: original; bending stress per Shigley, *Mechanical Engineering
  Design*, [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114, and the simply supported center-load case
  of [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047. Douglas fir $E = 11.0$ GPa is the Shigley
  Table A-5 value ([Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4)).
- Problem 2: original; superposition per Shigley [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, and
  [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, cases 5 and 7.
- Problem 3: original; double integration per Shigley [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182,
  and [Example 4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]), p. 184.
- Problem 4: original; the cantilever deflection curve is Shigley
  [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, case 1, read as in [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182.
- Problem 5: original; simply supported deflection cases are Shigley
  [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047, cases 5 and 7; everyday framing per the course
  everyday-examples guide
  (§2). The Hartford Civic Center roof collapse of 1978 is from Lev Zetlin
  Associates, *Report of the Engineering Investigation*, 1978.
- Steel $E = 207$ GPa from Shigley Table A-5 ([Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4)); the pine modulus and modulus of
  rupture are values supplied by the problem.
- All figures, the five assignment drawings and the five solution figures,
  are course-drawn by [`figures/make_figures.py`](figures/make_figures.py),
  no third-party material.

*This guide follows the course
homework solution-guide template.*
