# Homework 9 key

For [Homework 9](homework-9.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (1.76 against 1.77) earn full credit; so does a
normal-table value read to the table's precision.

## Problem 1 (20 points)

**Answer:** about 1 loading in 1000 bends a ramp
($p_f = 9.8 \times 10^{-4}$, $R = 0.99902$), ten times the maker's limit.
One in 10,000 needs a mean design factor $\bar n = 1.92$, which the rails
reach if their section modulus grows by **9.4 percent**.

**Assumptions.**

- The interference method applies: "$W$ is normally distributed" and "a
  yield strength that is normally distributed ... independent of the load".
- The stress follows the load: "$\sigma = 0.075\,W$", so the mean and the
  standard deviation of $\sigma$ are 0.075 times those of $W$.
- Failure is yielding: "A loading that yields the rails bends the ramp for
  good."
- A larger section modulus divides the stress: the stress comes from "a beam
  calculation", $\sigma = M/Z$, so multiplying the section modulus $Z$ by a
  factor divides the mean and the spread of $\sigma$ by it, and $C_\sigma$
  stays the same. "With the same alloy and the same motorcycles" keeps the
  strength and the load as they are.

**Solution.**

1. $\mu_\sigma = 0.075(2200) = 165$ MPa and
   $\hat\sigma_\sigma = 0.075(500) = 37.5$ MPa.
2. Margin: $\mu_m = 290 - 165 = 125$ MPa and
   $\hat\sigma_m = \sqrt{15^2 + 37.5^2} = 40.4$ MPa.
3. $z = -\mu_m/\hat\sigma_m = -125/40.4 = -3.09$, so
   $p_f = \Phi(-3.09) = 9.8 \times 10^{-4}$ and $R = 0.99902$.
4. For $p_f = 10^{-4}$: $z = -3.72$.
5. $C_S = 15/290 = 0.0517$ and $C_\sigma = 37.5/165 = 0.227$.
6. $\bar n = \dfrac{1 + \sqrt{1 - (1 - z^2 C_S^2)(1 - z^2 C_\sigma^2)}}{1 - z^2 C_S^2} = 1.92$
   ([Shigley §1-13, p. 22][S1-13]).
7. The mean stress must fall to $290/1.92 = 150.8$ MPa, so the section
   modulus must grow by $165/150.8 - 1 = 9.4$ percent.

![Left: the stress density centered at 165 MPa and the narrower strength density centered at 290 MPa. Right: the margin density centered at 125 MPa with standard deviation 40.4 MPa, and the line at zero margin 3.09 standard deviations below its mean](figures/key-p1-interference.png)

*Stress, strength and margin for the ramp as sold. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** With the larger rails the stress has mean 150.8 MPa and
standard deviation $0.227(150.8) = 34.3$ MPa, so
$z = -(290 - 150.8)/\sqrt{15^2 + 34.3^2} = -3.72$, the target. The
load spread, 37.5 MPa against 15 MPa, dominates $\hat\sigma_m$, which is why
a stronger alloy lot would help less than a stiffer section.

| Checklist | Points |
|---|---:|
| Mean and standard deviation of the stress, 165 and 37.5 MPa | 4 |
| Margin: 125 MPa and 40.4 MPa | 4 |
| $z = -3.09$ and $p_f \approx 9.8 \times 10^{-4}$, about 1 in 1000 | 4 |
| $z = -3.72$ for one in 10,000, with $C_S$ and $C_\sigma$ | 4 |
| $\bar n = 1.92$ and the section modulus up 9.4 percent | 4 |

## Problem 2 (20 points)

**Answer:** specify **1.2 mm**. At the test pressure it gives
$(\sigma_t)_{\max} = 157.5$ MPa, $\sigma_l = 78.1$ MPa, $\sigma' = 136.4$ MPa
and $n = 1.76$. The 1.0 mm sheet gives $n = 1.47$, below 1.5. The long seam
weld carries the hoop stress, 157.5 MPa.

**Assumptions.**

- Closed ends, membrane stresses: "check the cylindrical part of the shell,
  away from the domed ends". The domed ends close the cylinder, so
  $\sigma_l = p\,d_i/(4t)$ acts, and away from them the thin-wall formulas
  hold.
- The criterion and the rule: "survive the 2.5 MPa test pressure with a
  factor of safety of at least 1.5 against yielding by the distortion-energy
  theory".
- The weld does not govern: "Treat the weld as being as strong as the
  sheet."
- Thin wall, radial stress neglected: with $d_i = 150$ mm, every stock
  thickness gives $r_i/t \ge 37.5$, and $\sigma_r$ is at most 2.5 MPa.

**Solution.**

1. The rule needs $\sigma' \le S_y/1.5 = 240/1.5 = 160$ MPa.
2. Try 1.0 mm:
   $(\sigma_t)_{\max} = \dfrac{p\,(d_i + t)}{2t} = \dfrac{2.5(150 + 1.0)}{2(1.0)} = 188.8$ MPa
   and $\sigma_l = \dfrac{p\,d_i}{4t} = \dfrac{2.5(150)}{4(1.0)} = 93.8$ MPa, so
   $\sigma' = \sqrt{188.8^2 - (188.8)(93.8) + 93.8^2} = 163.5$ MPa and
   $n = 1.47$: **fails**.
3. Try 1.2 mm: $(\sigma_t)_{\max} = \dfrac{2.5(151.2)}{2(1.2)} = 157.5$ MPa
   and $\sigma_l = \dfrac{2.5(150)}{4(1.2)} = 78.1$ MPa, so
   $\sigma' = \sqrt{157.5^2 - (157.5)(78.1) + 78.1^2} = 136.4$ MPa and
   $n = 240/136.4 = 1.76$: **meets the rule**, with $r_i/t = 62.5$.
4. The thinnest wall that meets it is 1.02 mm, so 1.2 mm is the first stock
   size that does.
5. The long seam runs along the shell, so the stress across it is the hoop
   stress, 157.5 MPa; a seam around the shell would carry only
   $\sigma_l = 78.1$ MPa.

![Wall element with the hoop stress of 157.5 MPa acting around the shell and the longitudinal stress of 78.1 MPa acting along its axis](figures/key-p2-element.png)

*A wall element of the 1.2 mm shell at the test pressure. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** With $\sigma_l = \sigma_t/2$ and $\sigma_r = 0$, the von
Mises stress is $(\sqrt{3}/2)\sigma_t = 0.866(157.5) = 136.4$ MPa, the same
number. The average formula, $\sigma_t = p\,d_i/(2t)$, gives $n = 1.77$ at
1.2 mm and 1.48 at 1.0 mm: the same choice.

| Checklist | Points |
|---|---:|
| Thin wall justified, $r_i/t \ge 10$ | 2 |
| $\sigma_t$ and $\sigma_l$ in symbols, then 157.5 and 78.1 MPa at 1.2 mm | 5 |
| $\sigma' = 136.4$ MPa and $n = 1.76$ | 4 |
| 1.0 mm rejected, $n = 1.47$ | 4 |
| 1.2 mm specified | 2 |
| The long seam carries the hoop stress | 3 |

## Problem 3 (35 points)

**Answer:** $n = 2.12$ at the bore, so the rail **does not meet** the rule
of 2.5. No outside diameter can fix it: as the wall grows without limit, the
von Mises stress at the bore only falls to $\sqrt{3}\,p_i = 346$ MPa, which
gives $n = 2.48$. A steel with $S_y \ge 1016$ MPa at the present size would
meet it, and so would a rail prestressed by autofrettage.

**Given.** $r_i = 5$ mm, $r_o = 13$ mm, $p_i = 200$ MPa, $p_o = 0$, ends
plugged, $S_y = 860$ MPa, required $n \ge 2.5$ by the distortion-energy
theory.

**Find.** The factor of safety at the bore; whether a larger outside
diameter can reach 2.5; what would.

**Sketch.**

![Left: hoop, radial and longitudinal stress through the rail wall from r = 5 mm to 13 mm; the hoop stress falls from 269.4 MPa at the bore to 69.4 MPa outside, the radial stress rises from -200 MPa to zero, and the longitudinal stress is 34.7 MPa. Right: the factor of safety at the bore against the ratio of outside to inside radius, rising toward the limit 2.48 and never reaching the required 2.5, with this rail at 2.12](figures/key-p3-rail.png)

*Stresses through the rail wall, and the factor of safety for any outside
diameter. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- Closed ends: "plugged at both ends", so
  $\sigma_l = p_i r_i^2/(r_o^2 - r_i^2)$.
- No stress concentration: "checked in the tube away from the end plugs and
  the cross-drilled outlets", so the Lamé equations apply as they stand.
- Internal pressure only: "stores fuel at 200 MPa"; the outside is at
  atmospheric pressure, $p_o = 0$.
- The criterion and the rule: "a factor of safety of at least 2.5 against
  yielding by the distortion-energy theory".
- The strength: "a supplier minimum yield strength of 860 MPa".

**Equations.** At the bore with internal pressure only,
$\sigma_t = p_i\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$ and
$\sigma_r = -p_i$; closed ends,
$\sigma_l = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}$
([Shigley §3-14, p. 138][S3-14]);
$\sigma' = \sqrt{\dfrac{(\sigma_t - \sigma_r)^2 + (\sigma_r - \sigma_l)^2 + (\sigma_l - \sigma_t)^2}{2}}$
and $n = S_y/\sigma'$ ([§5-5, p. 261][S5-5]).

**Solve.**

1. $t = 8$ mm and $r_i/t = 0.63$: a very thick wall, so Lamé, not the
   thin-wall formulas.
2. $\sigma_t = 200\,\dfrac{13^2 + 5^2}{13^2 - 5^2} = 269.4$ MPa and
   $\sigma_r = -200$ MPa at the bore.
3. $\sigma_l = \dfrac{200(5^2)}{13^2 - 5^2} = 34.7$ MPa.
4. $\sigma' = \sqrt{\dfrac{(269.4 + 200)^2 + (-200 - 34.7)^2 + (34.7 - 269.4)^2}{2}} = 406.6$ MPa.
5. $n = 860/406.6 = 2.12 < 2.5$: the rail **does not meet** the rule.
6. As $r_o \to \infty$, $\sigma_t \to p_i$, $\sigma_r = -p_i$ and
   $\sigma_l \to 0$, so $\sigma' \to \sqrt{3}(200) = 346.4$ MPa and
   $n \to 860/346.4 = 2.48$, still below 2.5. Doubling the outside diameter
   to 52 mm gives only $n = 2.39$. **No outside diameter meets the rule.**
7. What would: a steel with $S_y \ge 2.5(406.6) = 1016$ MPa at the present
   size, or a prestressed bore, by autofrettage (pressurizing the rail once
   past yield so that the bore is left in compression) or a shrink-fitted
   compound tube (Week 11).

**Sanity check.** $\sigma_t + \sigma_r$ must be the same at every radius:
$269.4 - 200 = 69.4$ MPa at the bore, and at the outside
$\sigma_t = 2p_i r_i^2/(r_o^2 - r_i^2) = 69.4$ MPa with $\sigma_r = 0$. A
thin-wall estimate would have given $n = 4.28$ (mean diameter) or 7.94
(average formula): both say the rail passes, which is why the thin formulas
must not be used at $r_i/t = 0.63$.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Thick wall recognized ($r_i/t = 0.63$) and Lamé used | 4 |
| Closed ends: $\sigma_l = 34.7$ MPa | 3 |
| $\sigma_t = 269.4$ MPa and $\sigma_r = -200$ MPa at the bore | 6 |
| $\sigma' = 406.6$ MPa and $n = 2.12$: rule not met | 6 |
| No outside diameter works: $n \to 2.48$ from the $\sqrt{3}\,p_i$ limit | 6 |
| A fix that works: $S_y \ge 1016$ MPa, or a prestressed bore | 5 |

## Problem 4 (25 points)

**Answer:** $n_f = 1.11$ at 99.9 percent reliability, so the neck **does not
meet** the maker's rule of 1.2. At the 50 percent reliability of the quoted
$S_e$ it would be 1.36 and pass: the reliability factor alone decides it.
First-cycle yielding is not a concern, $n_y = 2.13$.

**Assumptions.**

- Bending at the neck: the neck is "25 mm in diameter and 45 mm below the
  center of the ball", and "the horizontal pull on the ball surges between
  1.0 kN and 5.0 kN", so $M = F(45\ \text{mm})$.
- No axial stress: "Neglect the small compression from the trailer's tongue
  weight."
- The notch: "apply it to both the alternating and the midrange stress".
- Infinite life: "millions of times over the hitch's life", so the endurance
  limit and the modified Goodman line apply ([§6-13, p. 345][S6-13]).
- The reliability: "with every Marin factor except $k_e$ applied, is
  $S_e = 200$ MPa", and the rule is "at 99.9 percent reliability", so
  $S_e$ is multiplied by $k_e$ from
  [Table 6-4, p. 329][T6-4].

**Solution.**

1. $Z = \dfrac{\pi d^3}{32} = \dfrac{\pi(25^3)}{32} = 1534\ \text{mm}^3$.
2. $\sigma_{\max} = \dfrac{(5000)(45)}{1534} = 146.7$ MPa and
   $\sigma_{\min} = \dfrac{(1000)(45)}{1534} = 29.3$ MPa.
3. $\sigma_a = 1.7\,\dfrac{146.7 - 29.3}{2} = 99.7$ MPa and
   $\sigma_m = 1.7\,\dfrac{146.7 + 29.3}{2} = 149.6$ MPa.
4. At 99.9 percent, $z_a = 3.09$ and $k_e = 0.753$, so
   $k_e S_e = 0.753(200) = 150.6$ MPa.
5. $\dfrac{1}{n_f} = \dfrac{99.7}{150.6} + \dfrac{149.6}{630}$, so
   $n_f = 1.11 < 1.2$: **does not meet** the rule.
6. At 50 percent: $\dfrac{1}{n_f} = \dfrac{99.7}{200} + \dfrac{149.6}{630}$,
   so $n_f = 1.36$.
7. First-cycle yield: $n_y = \dfrac{S_y}{\sigma_a + \sigma_m} = \dfrac{530}{249.4} = 2.13$.

![Modified Goodman diagram for the neck: the 50 percent line from 200 MPa to 630 MPa, the 99.9 percent line from 150.6 MPa, the first-cycle yield line at 530 MPa, and the load line from the origin through the operating point at a midrange stress of 149.6 MPa and an alternating stress of 99.7 MPa](figures/key-p4-goodman.png)

*Goodman lines at 50 and 99.9 percent reliability, with the neck's operating
point. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Along the load line, $\sigma_a/\sigma_m = 0.667$ meets the
99.9 percent Goodman line at
$\sigma_m = 1/(0.667/150.6 + 1/630) = 166.3$ MPa, and
$166.3/149.6 = 1.11$, the same factor. The peak stress at the fillet,
$K_f\sigma_{\max} = 249.4$ MPa, is below $S_y$, so the fillet stays elastic
and applying $K_f$ to the midrange stress is consistent.

| Checklist | Points |
|---|---:|
| $M = F(45\ \text{mm})$, $Z = 1534\ \text{mm}^3$, $\sigma_{\max} = 146.7$ and $\sigma_{\min} = 29.3$ MPa | 5 |
| $\sigma_a = 99.7$ and $\sigma_m = 149.6$ MPa, with $K_f$ on both | 5 |
| $k_e = 0.753$ and $k_e S_e = 150.6$ MPa | 5 |
| $n_f = 1.11$ by Goodman, and the verdict: rule not met | 6 |
| First-cycle yield checked, $n_y = 2.13$ | 4 |

<!-- shigley-links -->
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[T6-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/26[data-uuid-45fb686d6e2d4f3b844e1f8b4879e98e]/12[data-uuid-54a79d56c1a845f68671acb9e2d3e920]/2[data-uuid-dc081fbb4e134e5787cc39ec62731f62]/2[data-uuid-3e7ec3410249428abe10dcce65f4b99e]/2/2/4[data-uuid-cabbb6f3fb1546c389bbea13651608b8]
