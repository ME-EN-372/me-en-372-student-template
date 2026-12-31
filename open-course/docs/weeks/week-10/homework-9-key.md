# Homework 9 key

For [Homework 9](homework-9.md). Grade your work against the checklist under
each problem: score each row you earned; partial credit within a row is the
grader's call. Each assumption below quotes the sentence of the problem that
allows it. Small differences from rounding (1.46 against 1.47) earn full
credit; so does a normal-table value read to the table's precision.

## Problem 1 (20 points)

**Answer:** the present bolt breaks needlessly in about 1 bite in 3800
($p_f = 2.63 \times 10^{-4}$), and a rock strike breaks the gearbox in about
1 strike in 610 ($p_f = 1.63 \times 10^{-3}$): it misses both targets. No
mean with the same spread meets both, because the clay target needs a mean
breaking torque of at least 1136 N m and the gearbox target at most
1075 N m. A bolt with half the spread meets both for any mean from **1071 to
1120 N m**, which includes the present 1100 N m.

**Assumptions.**

- The interference method applies to each pair of torques: they "are
  normally distributed and independent of each other".
- The torques can be compared directly: "The three torques below are at the
  shear bolt."
- A needless break is a bite whose peak torque exceeds the bolt's breaking
  torque, and each bite is one application of the load: "the peak torque
  each time the auger bites into hard clay". The probability is per bite,
  for a bolt drawn at random from the lot.
- In a rock strike the weaker part breaks: "the torque rises until something
  breaks". The gearbox breaks first when its breaking torque is below the
  bolt's, so the bolt's breaking torque plays the part of the stress in the
  interference equation, and the clay torque plays no part. The probability
  is per strike, for a bolt and a gearbox drawn at random.
- A new bolt changes only the bolt's numbers: "Could a bolt with a different
  mean breaking torque, and the same spread, meet both targets?"

**Solution.**

1. Needless breaks, bolt against clay ([Shigley §1-13, p. 22][S1-13]):
   $\mu_m = 1100 - 600 = 500$ N m and
   $\hat\sigma_m = \sqrt{80^2 + 120^2} = 144.2$ N m.
2. $z = -500/144.2 = -3.47$, so $p_f = \Phi(-3.47) = 2.63 \times 10^{-4}$:
   about one bite in 3800, more than the one in 10,000 allowed.
3. Rock strikes, gearbox against bolt: $\mu_m = 1600 - 1100 = 500$ N m and
   $\hat\sigma_m = \sqrt{150^2 + 80^2} = 170.0$ N m.
4. $z = -500/170.0 = -2.94$, so $p_f = \Phi(-2.94) = 1.63 \times 10^{-3}$:
   about one strike in 610, more than the one in 1000 allowed.
5. The targets: $\Phi(z) = 10^{-4}$ at $z = -3.72$, and $\Phi(z) = 10^{-3}$
   at $z = -3.09$.
6. Same spread: the clay target needs
   $\mu_B \ge 600 + 3.72(144.2) = 1136$ N m, and the gearbox target needs
   $\mu_B \le 1600 - 3.09(170.0) = 1075$ N m, where $\mu_B$ is the bolt's
   mean breaking torque. **No mean meets both.**
7. Half the spread, $\hat\sigma_B = 40$ N m: the two spreads of the margin
   become $\sqrt{40^2 + 120^2} = 126.5$ N m and
   $\sqrt{150^2 + 40^2} = 155.2$ N m, so
   $\mu_B \ge 600 + 3.72(126.5) = 1070.6$ N m and
   $\mu_B \le 1600 - 3.09(155.2) = 1120.4$ N m. Round the lower bound up
   and the upper bound down, so that both targets still hold at the ends of
   the window: at 1070 N m the clay rate is just over one in 10,000.
8. **Result: a bolt with a standard deviation of 40 N m and a mean from 1071
   to 1120 N m meets both targets**, and the present mean, 1100 N m, is
   inside that window.

![The three torque distributions on one axis: the peak torque in hard clay centered at 600 N m, the shear bolt's breaking torque centered at 1100 N m and the gearbox's breaking torque centered at 1600 N m, with the small overlaps between neighbors shaded](figures/key-p1-torques.png)

*The three torques at the shear bolt. Each shaded overlap is one of the two
ways the design can go wrong. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** At the present mean with the halved spread,
$z = -500/126.5 = -3.95$ for the clay, $p_f = 3.9 \times 10^{-5}$, and
$z = -500/155.2 = -3.22$ for the gearbox, $p_f = 6.4 \times 10^{-4}$: both
under their targets, as the window says. The bolt's spread enters both
margins, so tightening it helps both targets at once, while moving its mean
helps one target only by hurting the other.

| Checklist | Points |
|---|---:|
| Needless breaks: $\mu_m = 500$ and $\hat\sigma_m = 144.2$ N m, $z = -3.47$, $p_f = 2.6 \times 10^{-4}$ | 5 |
| Rock strikes as gearbox strength against bolt strength: $\hat\sigma_m = 170.0$ N m, $z = -2.94$, $p_f = 1.6 \times 10^{-3}$ | 5 |
| Targets at $z = -3.72$ and $-3.09$; same spread needs at least 1136 and at most 1075 N m, so no mean works | 5 |
| Half the spread: the window 1071 to 1120 N m, with the present mean inside | 5 |

## Problem 2 (20 points)

**Answer:** from the bottom up, rings of **8, 6, 5, 5 and 5 mm**. Stepping
the rings saves **27.5 percent** of the wall's steel against five rings of
8 mm plate.

**Assumptions.**

- One pressure per ring: "with each ring checked as a thin cylinder under the
  water pressure at its bottom edge". The bottom edge carries the largest
  pressure on the ring.
- The pressure comes from the depth $h$ below the water surface: "Water
  weighs 9.81 kN per cubic meter" and "a vented roof keeps the water surface
  at atmospheric pressure", so the gauge pressure is
  $p = (9.81\ \text{kN/m}^3)\,h = 0.00981\,h$ MPa with $h$ in meters.
- No longitudinal stress: "The floor rests on the foundation and carries the
  water's weight", "a vented roof keeps the water surface at atmospheric
  pressure", so no pressure acts on the roof, and "Neglect the weight of the
  roof and of the wall". Nothing pulls or pushes the wall along its axis, so
  $\sigma_l = 0$, not the closed-vessel $p\,d_i/(4t)$.
- Away from the floor: "leave out the joint to the floor, which is checked
  separately".
- The rule: "a factor of safety of at least 2.5 against yielding by the
  distortion-energy theory".
- The steel in a ring is proportional to its thickness: the rings are "each
  2.5 m tall" and share one diameter.

**Solution.**

1. Thin? The thickest plate gives $r_i/t = 6000/12 = 500$, far above 10.
2. With $\sigma_l = 0$ and $\sigma_r$ no larger than the 0.12 MPa water
   pressure, the wall carries hoop stress alone, so $\sigma' = \sigma_t$
   ([§5-5, p. 261][S5-5]). The rule becomes
   $\sigma_t = \dfrac{p\,d_i}{2t} \le \dfrac{S_y}{n} = \dfrac{250}{2.5} = 100$ MPa,
   that is $t \ge \dfrac{n\,p\,d_i}{2S_y}$ ([§3-14, p. 138][S3-14]).
3. Ring 1, bottom edge at a depth of 12.0 m: $p = 0.00981(12.0) = 0.1177$ MPa
   and $t \ge \dfrac{2.5(0.1177)(12\,000)}{2(250)} = 7.06$ mm, so **8 mm**.
4. Ring 2, at 9.5 m: $p = 0.0932$ MPa and $t \ge 5.59$ mm, so **6 mm**.
5. Ring 3, at 7.0 m: $p = 0.0687$ MPa and $t \ge 4.12$ mm, so **5 mm**.
6. Rings 4 and 5, at 4.5 m and 2.0 m: $t \ge 2.65$ mm and 1.18 mm, so
   **5 mm**, the thinnest plate made.
7. Steel: $8 + 6 + 5 + 5 + 5 = 29$ mm of ring thickness against
   $5(8) = 40$ mm, a saving of $11/40 = 27.5$ percent.

![Height above the floor against wall thickness: the required thickness falls in a straight line from 7.06 mm at the floor to zero at the 12 m water surface, with dots at each ring's bottom edge, and the chosen plates step from 8 mm in ring 1 to 6 mm in ring 2 and 5 mm in rings 3 to 5](figures/key-p2-rings.png)

*Required thickness against height, and the plate chosen for each ring. Drawn
by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Check the chosen plates directly: ring 1 has
$\sigma_t = 0.1177(12\,000)/(2 \times 8) = 88.3$ MPa and $n = 2.83$; ring 2,
93.2 MPa and $n = 2.68$; ring 3, 82.4 MPa and $n = 3.03$; all at least 2.5.
The required thickness is proportional to the depth, so it falls in a
straight line from 7.06 mm at the floor to zero at the surface:
$7.06(9.5/12) = 5.59$ mm, as step 4 found. The mean-diameter formula,
$p\,(d_i + t)/(2t)$, raises each stress by $t/d_i$, under 0.1 percent here.

| Checklist | Points |
|---|---:|
| Pressure from the depth, $p = 0.00981\,h$ MPa, at each ring's bottom edge | 4 |
| $\sigma_l = 0$ and $\sigma' = \sigma_t$, with the thin wall justified | 4 |
| Required thicknesses 7.06, 5.59, 4.12, 2.65 and 1.18 mm | 5 |
| Plates of 8, 6, 5, 5 and 5 mm | 4 |
| Saving of 27.5 percent | 3 |

## Problem 3 (35 points)

**Answer:** rate the cylinder at **26.2 MPa**. At that pressure the bore has
$\sigma_t = 145.3$ MPa, $\sigma_r = -26.2$ MPa and $\sigma_l = 0$, so
$\sigma' = 160.0$ MPa and $n = 3.00$; each tie rod carries **51.4 kN**.

**Given.** $r_i = 50$ mm and $r_o = 60$ mm; $p_o = 0$; no axial force in the
barrel, because the tie rods carry the force on the end caps, $p_i\pi r_i^2$,
shared by four rods; $S_y = 480$ MPa; required $n \ge 3$ by the
distortion-energy theory.

**Find.** The highest pressure $p_i$ with $n \ge 3$, and the tension in each
tie rod at that pressure.

**Sketch.**

![Left: cross section of the barrel, a ring with inside radius 50 mm and outside radius 60 mm, with the pressure p_i pushing outward on the bore and p_o equal to zero outside. Right: lengthwise section with the barrel between two end caps, the pressure pushing both caps outward, and the tie rods above and below in tension, with the barrel's longitudinal stress zero](figures/key-p3-sketch.png)

*The barrel's cross section, and the end caps pushed apart and held by the
tie rods. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- Open ends: "the four tie rods share that force equally, so the barrel
  itself carries no force along its axis", with the rods' preload left out
  ("neglect their preload"), so $\sigma_l = 0$.
- The tie-rod load: "the oil pushes the two caps apart with the pressure
  times the bore area, and the four tie rods share that force equally".
- Internal pressure only: "The outside of the barrel is at atmospheric
  pressure", so $p_o = 0$.
- No stress concentration: "checked away from the ports and the end caps",
  so the Lamé equations apply as they stand.
- The criterion, the rule and the strength: "a factor of safety of at least
  3 against yielding by the distortion-energy theory" and "a minimum yield
  strength of 480 MPa".

**Equations.** At the bore with internal pressure only,
$\sigma_t = p_i\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$ and
$\sigma_r = -p_i$ ([Shigley §3-14, p. 138][S3-14]); open ends,
$\sigma_l = 0$;
$\sigma' = \sqrt{\dfrac{(\sigma_t - \sigma_r)^2 + (\sigma_r - \sigma_l)^2 + (\sigma_l - \sigma_t)^2}{2}}$
and $n = S_y/\sigma'$ ([§5-5, p. 261][S5-5]); the force on each tie rod,
$F_{rod} = p_i\pi r_i^2/4$.

**Solve.**

1. $t = 10$ mm and $r_i/t = 5$, below 10, so Lamé, not the thin-wall
   formulas.
2. Per unit pressure at the bore:
   $\dfrac{\sigma_t}{p_i} = \dfrac{60^2 + 50^2}{60^2 - 50^2} = 5.545$,
   $\dfrac{\sigma_r}{p_i} = -1$ and $\sigma_l = 0$.
3. $\dfrac{\sigma'}{p_i} = \sqrt{\dfrac{(5.545 + 1)^2 + (-1 - 0)^2 + (0 - 5.545)^2}{2}} = 6.107$.
4. The rule: $\sigma' \le S_y/n = 480/3 = 160$ MPa, so
   $p_i \le 160/6.107 = 26.2$ MPa. Every stress is proportional to $p_i$, so
   this is the rated pressure.
5. At 26.2 MPa: $\sigma_t = 5.545(26.2) = 145.3$ MPa and
   $\sigma_r = -26.2$ MPa at the bore. At the outside,
   $\sigma_t = \dfrac{2p_i r_i^2}{r_o^2 - r_i^2} = 119.1$ MPa and
   $\sigma_r = 0$, so $\sigma' = 119.1$ MPa there: the bore governs.
6. Tie rods: the caps are pushed apart with
   $F = p_i\pi r_i^2 = 26.2\,\pi(50^2) = 205.8$ kN, so each rod carries
   $F_{rod} = 205.8/4 = 51.4$ kN.
7. **Result: a rated pressure of 26.2 MPa, with 51.4 kN in each tie rod.**

![Hoop and radial stress through the barrel wall at 26.2 MPa from r = 50 mm to 60 mm: the hoop stress falls from 145.3 MPa at the bore to 119.1 MPa outside, the radial stress rises from -26.2 MPa to zero, and the longitudinal stress is zero throughout](figures/key-p3-wall.png)

*Stresses through the barrel wall at the rated pressure. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way, through the two Lamé constants of
[L28](l28-thick-walled-cylinders.md) at 26.2 MPa (L28 calls them $A$ and
$B$; this key keeps $A$ for an area, as in Problem 4): the first is
$p_i r_i^2/(r_o^2 - r_i^2) = 59.5$ MPa and the second is
$59.5\,r_o^2 = 214\,400\ \text{MPa mm}^2$, so
$\sigma_t = 59.5 + 214\,400/r_i^2 = 145.3$ MPa,
$\sigma_r = 59.5 - 214\,400/r_i^2 = -26.2$ MPa
and $\sigma' = \sqrt{\sigma_t^2 - \sigma_t\sigma_r + \sigma_r^2} = 160.0$ MPa,
the limit. The rods carry what a closed-end barrel would carry itself: its
$\sigma_l$ would equal the first constant, 59.5 MPa, and over the wall's
$\pi(60^2 - 50^2) = 3456$ mm² that is 205.8 kN. Had the barrel carried it, $\sigma_l$ would be
$(\sigma_t + \sigma_r)/2$, $\sigma'$ would be
$(\sqrt{3}/2)(\sigma_t - \sigma_r) = 5.669\,p_i$, and the rating 28.2 MPa:
the open ends cost about 7 percent. A thin-wall estimate,
$\sigma_t = p\,(d_i + t)/(2t) = 5.5\,p_i$ with $\sigma_r$ neglected, would
rate the barrel at 29.1 MPa, 11 percent too high.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Sketch with the pressures, both radii and the tie rods holding the caps | 4 |
| Thick wall recognized ($r_i/t = 5$) and Lamé used | 4 |
| Open ends: $\sigma_l = 0$, from the problem's sentence | 4 |
| $\sigma_t = 5.545\,p_i$ and $\sigma_r = -p_i$ at the bore, $\sigma' = 6.107\,p_i$ | 6 |
| Rated pressure 26.2 MPa from $\sigma' = S_y/3$ | 6 |
| Tie-rod tension 51.4 kN | 6 |

## Problem 4 (25 points)

**Answer:** at 4000 kN a bar meets the rule up to a reliability of **98.8
percent** ($k_e = 0.820$, $z_a = 2.25$), short of the 99.9 percent the plant
asks for. At 99.9 percent a bar has $n_f = 1.17$, and the rule holds up to a
clamping force of **3730 kN**. First-cycle yielding is not a concern,
$n_y = 2.68$.

**Assumptions.**

- Axial, repeated loading: "each is loaded in tension from zero to a quarter
  of it and back to zero", so $\sigma_{\min} = 0$ and
  $\sigma_a = \sigma_m = \sigma_{\max}/2$.
- The critical section: "the undercut where its thread ends, 100 mm in
  diameter", so the area is that of a 100 mm circle.
- The notch: "apply it to both the alternating and the midrange stress".
- Infinite life: "several million times over the machine's life", so the
  endurance limit and the modified Goodman line apply
  ([§6-13, p. 345][S6-13]).
- The reliability factor: "with every Marin factor except $k_e$ applied, is
  $S_e = 265$ MPa", so at a reliability whose standard normal variable is
  $z_a$ the endurance limit is $k_e S_e$, with $k_e = 1 - 0.08\,z_a$
  ([§6-9, p. 321][S6-9]).
- The stresses scale with the force: "the four bars share the clamping force
  equally".

**Solution.**

1. $A = \pi(100^2)/4 = 7854$ mm², and each bar's peak force is
   $4000/4 = 1000$ kN, so $\sigma_{\max} = 1\,000\,000/7854 = 127.3$ MPa.
2. With $K_f$: $\sigma_a = \sigma_m = 2.2(127.3/2) = 140.1$ MPa.
3. At 50 percent:
   $\dfrac{1}{n_f} = \dfrac{140.1}{265} + \dfrac{140.1}{900} = 0.529 + 0.156$,
   so $n_f = 1.46$.
4. The rule at a reliability with factor $k_e$:
   $\dfrac{1}{1.25} = \dfrac{140.1}{k_e(265)} + \dfrac{140.1}{900}$, so
   $\dfrac{140.1}{k_e(265)} = 0.800 - 0.156 = 0.644$ and $k_e = 0.820$.
5. $z_a = (1 - 0.820)/0.08 = 2.25$, and $R = \Phi(2.25) = 0.988$: the rule
   holds up to **98.8 percent** reliability.
6. At 99.9 percent, $k_e = 0.753$ (Table 6-4, p. 329), so
   $k_e S_e = 199.5$ MPa and
   $\dfrac{1}{n_f} = \dfrac{140.1}{199.5} + \dfrac{140.1}{900}$, giving
   $n_f = 1.166$, short of 1.25.
7. Every stress, and so $1/n_f$, is proportional to the clamping force, so
   the rule holds at 99.9 percent up to $4000(1.166/1.25) = 3730$ kN.
8. First-cycle yield:
   $n_y = \dfrac{S_y}{\sigma_a + \sigma_m} = \dfrac{750}{280.1} = 2.68$.

![Modified Goodman diagram for the tie bar: the 50 percent line from 265 MPa, the 98.8 percent line from 217.3 MPa, the 99.9 percent line from 199.5 MPa, all to 900 MPa, the first-cycle yield line at 750 MPa, and the load line, on which the alternating and midrange stresses are equal, through the operating point at 140.1 MPa for 4000 kN and the point at 130.6 MPa for 3730 kN, each with the point 1.25 times farther out along the load line, on the 98.8 and 99.9 percent lines](figures/key-p4-goodman.png)

*Goodman lines at three reliabilities, with the bar's operating points.
Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way, from the endurance limit the rule needs: at
$n_f = 1.25$ both stresses are $1.25(140.1) = 175.1$ MPa, and the Goodman
line through that point meets the axis at
$175.1/(1 - 175.1/900) = 217.3$ MPa, which is $217.3/265 = 0.820$ of $S_e$,
the same $k_e$. Table 6-4 lists 0.814 at 99 percent, a little below 0.820,
so the bar falls just short of 99 percent, as 98.8 percent says. At 3730 kN
both stresses are $140.1(3730/4000) = 130.6$ MPa, and
$130.6/199.5 + 130.6/900 = 0.800$, that is $n_f = 1.25$.

| Checklist | Points |
|---|---:|
| $A = 7854$ mm², $\sigma_{\max} = 127.3$ MPa, and $\sigma_a = \sigma_m = 140.1$ MPa with $K_f$ on both | 6 |
| Goodman solved for the reliability factor: $k_e = 0.820$ | 6 |
| $z_a = 2.25$ and $R = 98.8$ percent | 5 |
| $n_f = 1.17$ at 99.9 percent, and the largest clamping force, 3730 kN | 5 |
| First-cycle yield checked, $n_y = 2.68$ | 3 |

<!-- shigley-links -->
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
