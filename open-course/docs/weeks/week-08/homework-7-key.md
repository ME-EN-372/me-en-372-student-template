# Homework 7 key

For [Homework 7](homework-7.md). Grade your work against the checklist under
each problem: score each row you earned; partial credit within a row is the
grader's call. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding earn full credit. Fatigue lives are sensitive to
rounding, because $1/b$ is near $-8$: a life within 10 percent of the key's,
with $a$ and $b$ carried to four or five figures, earns the row.

## Problem 1 (30 points)

**Answer:** the 4.0 mm strip swings $\sigma_a = 483$ MPa, above
$S_e = 420$ MPa, so its life is finite:
$N = 3.33 \times 10^5$ cycles, 92 minutes at 60 Hz, which matches the cracking
after about an hour and a half. An infinite life with $n_f \ge 1.5$ needs
$t \le 2.32$ mm; with $t = 2.0$ mm, $\sigma_a = 241.5$ MPa and $n_f = 1.74$.
Each 2.0 mm strip is one eighth as stiff, so stack eight 2.0 mm leaves in each
spring (or keep $t/l$ and lengthen the springs; see below).

**Assumptions.**

- Fully reversed bending: "each spring's top clamp moves sideways by 0.70 mm
  either way relative to its bottom clamp", so the moment, and the stress,
  swing equally either side of zero ($\sigma_m = 0$).
- The moment: "the bending moment at each clamp is $M = 6EI\delta/l^2$".
- Strength values: "fatigue tests of this strip give its endurance limit, with
  every correction included, as $S_e = 420$ MPa, and its fatigue strength
  fraction is $f = 0.777$", so no Marin factors are applied.
- One cycle per shake: "an electromagnet shakes the bowl at 60 Hz".

**Solution.**

1. $\sigma_a = \dfrac{Mc}{I} = \dfrac{6EI\delta}{l^2}\cdot\dfrac{t/2}{I} = \dfrac{3E\delta t}{l^2} = \dfrac{3(207\,000\ \text{MPa})(0.70\ \text{mm})(4.0\ \text{mm})}{(60\ \text{mm})^2} = 483.0\ \text{MPa}$,
   below $S_y = 1100$ MPa, so nothing yields.
2. $\sigma_a > S_e = 420$ MPa: finite life. $fS_{ut} = 0.777(1300) = 1010.1\ \text{MPa}$,
   $a = \dfrac{1010.1^2}{420} = 2429.3\ \text{MPa}$ and
   $b = -\tfrac{1}{3}\log\dfrac{1010.1}{420} = -0.12704$.
3. $N = \left(\dfrac{483.0}{2429.3}\right)^{1/(-0.12704)} = 3.33 \times 10^{5}\ \text{cycles}$.
4. At 60 cycles per second: $3.33 \times 10^5/60 = 5550\ \text{s} = 92$
   minutes, about an hour and a half, as observed.
5. Infinite life with $n_f = S_e/\sigma_a \ge 1.5$ needs
   $\sigma_a \le 420/1.5 = 280$ MPa. Since $\sigma_a = 3E\delta t/l^2$ grows
   with $t$ at a fixed $\delta$, the strip must be thinner:
   $t \le \dfrac{280(60)^2}{3(207\,000)(0.70)} = 2.32\ \text{mm}$.
6. Choose $t = 2.0$ mm: $\sigma_a = 3(207\,000)(0.70)(2.0)/60^2 = 241.5$ MPa and
   $n_f = 420/241.5 = 1.74$.
7. Stiffness: a strip with parallel clamps has $k = 12EI/l^3 = Ewt^3/l^3$,
   which goes as $t^3$. A 2.0 mm strip is $(2.0/4.0)^3 = 1/8$ as stiff, so
   stack eight 2.0 mm leaves in each spring: the leaves share the force, but
   each still bends through the same $\delta$, so each keeps
   $\sigma_a = 241.5$ MPa. A wider strip works the same way ($k$ grows with
   $w$, $\sigma_a$ does not depend on $w$), but would need to be 240 mm wide.

![S-N line for the strip from 1010 MPa at one thousand cycles to 420 MPa at one million cycles, the 4.0 mm strip's point at 483 MPa meeting the line at 333 thousand cycles, and the 2.0 mm strip's point at 241.5 MPa below the endurance limit](figures/key-p1-sn.png)

*The strip's S-N line with the original and the redesigned spring. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way to the life:
$N = 10^6(\sigma_a/S_e)^{1/b} = 10^6(483/420)^{-7.872} = 3.33 \times 10^5$
cycles. And the thinner strip is right for a deflection-driven part: a thicker
strip is stronger but, bent through the same $\delta$, its stress grows in
proportion to $t$.

Other full-credit answers for the stiffness: any $t \le 2.32$ mm with a stack
of $(4.0/t)^3$ leaves (rounded up), more springs around the bowl, or
lengthening the springs while keeping $t/l = 4/60$, which keeps $k$ and lowers
$\sigma_a$ in proportion to $1/l$ (for example $l = 104$ mm and $t = 6.9$ mm).

| Checklist | Points |
|---|---:|
| Sketch of the strip with $\delta$ and the moments at the clamps | 3 |
| $\sigma_a = 3E\delta t/l^2 = 483$ MPa, in symbols first | 6 |
| $\sigma_a > S_e$, finite life; $a$ and $b$ of the line | 5 |
| $N = 3.33 \times 10^5$ cycles, 92 minutes, consistent with the cracking | 5 |
| $t \le 2.32$ mm, with a chosen $t$ and its $n_f \ge 1.5$ | 6 |
| A stiffness plan with numbers (leaves, width, number of springs, or scaled length) | 5 |

## Problem 2 (30 points)

**Answer:** $d = 18$ mm, with $n_f = 2.20$ (17 mm gives 1.96). On the first
cycle the notch root reaches 113.2 MPa, so $n_y = 3.45$: no yield.

**Assumptions.**

- Each rod's tension cycles from 4 kN to 18 kN: "a steady 11 kN of tension in
  each rod" and "swings by 7 kN either way", so $F_m = 11$ kN and
  $F_a = 7$ kN.
- Infinite life is needed: "about 15 times a second, for as long as the plant
  runs" passes $10^6$ cycles in under a day.
- Axial loading at the shoulder, with $K_f$ given: "the fatigue
  stress-concentration factor in axial loading is $K_f = 1.6$, applied to the
  stress in the rod body", on both $\sigma_a$ and $\sigma_m$, as in
  [Lecture 22](l22-goodman.md).
- Marin factors: "so its surface is machined" (surface), axial loading
  (size and load), "room temperature", "90 percent reliability".
- Criterion: "a fatigue factor of safety of at least 2.0 by the modified
  Goodman criterion".

**Solution.**

1. $S_e' = 0.5(470) = 235\ \text{MPa}$; machined, $k_a = 3.04(470)^{-0.217} = 0.800$;
   axial, $k_b = 1$ and $k_c = 0.85$; $k_d = 1$; $k_e = 0.897$.
   $S_e = (0.800)(1)(0.85)(1)(0.897)(235) = 143.3\ \text{MPa}$.
2. In the rod body, $\sigma_a = K_f F_a/A$ and $\sigma_m = K_f F_m/A$.
3. Goodman with $n_f = 2.0$:
   $\dfrac{1}{n_f} = \dfrac{K_f}{A}\left(\dfrac{F_a}{S_e} + \dfrac{F_m}{S_{ut}}\right)$,
   so $A = n_f K_f\left(\dfrac{F_a}{S_e} + \dfrac{F_m}{S_{ut}}\right) = (2.0)(1.6)\left(\dfrac{7000}{143.3} + \dfrac{11\,000}{470}\right) = 231.2\ \text{mm}^2$.
4. $d = \sqrt{4A/\pi} = 17.2$ mm, so **$d = 18$ mm**.
5. Check at 18 mm: $A = 254.5\ \text{mm}^2$,
   $\sigma_a = \dfrac{1.6(7000)}{254.5} = 44.0\ \text{MPa}$ and
   $\sigma_m = \dfrac{1.6(11\,000)}{254.5} = 69.2\ \text{MPa}$, so
   $\dfrac{1}{n_f} = \dfrac{44.0}{143.3} + \dfrac{69.2}{470} = 0.307 + 0.147 = 0.454$
   and $n_f = 2.20$. At 17 mm, $n_f = 1.96$, which fails the requirement.
6. First cycle: $\sigma_a + \sigma_m = 113.2$ MPa, so
   $n_y = \dfrac{390}{113.2} = 3.45$.

![Goodman diagram for the hanger rod: the line from 143.3 MPa on the amplitude axis to 470 MPa on the mean axis, the Langer line from 390 to 390, and the operating point at 69.2 MPa mean and 44.0 MPa amplitude on its load line through the origin](figures/key-p2-goodman.png)

*The 18 mm rod's operating point and its load line, whose slope is
$F_a/F_m = 7/11$. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way: along the load line of slope $7/11$, the
Goodman line is reached at
$S_a = 1\big/\left(1/S_e + (F_m/F_a)/S_{ut}\right) = 96.9$ MPa, and
$96.9/44.0 = 2.20$, the same $n_f$. The nominal peak stress, 70.7 MPa, is low
for this steel, as expected when the margin is set by fatigue at a notch.

| Checklist | Points |
|---|---:|
| Sketch of a rod with its 4 to 18 kN tension and the shoulder | 3 |
| $S_e = 143.3$ MPa, with each Marin factor stated | 7 |
| $\sigma_a = K_f F_a/A$ and $\sigma_m = K_f F_m/A$, with $K_f$ on both | 5 |
| Goodman solved for $A$, or a trial diameter checked | 6 |
| $d = 18$ mm and its $n_f = 2.20$ (and 17 mm rejected) | 5 |
| First-cycle yield $n_y = 3.45$ | 4 |

## Problem 3 (40 points)

**Answer:** yes. The spindle has an infinite life with $n_f = 1.80$ by the
modified Goodman criterion, and $n_y = 2.97$ against first-cycle yield. Both
exceed 1.5; the governing factor of safety is $n_f = 1.80$, against fatigue
cracking at the shoulder fillet.

**Given.** Machined AISI 1040 cold-drawn steel, $S_{ut} = 590$ MPa, $S_y = 490$ MPa; a
non-rotating spindle with $D = 30$ mm, $d = 25$ mm, $r = 2.5$ mm and
$K_t = 1.63$; the wheel load 60 mm from the shoulder, varying from 0.4 to
2.8 kN about once per meter; 2000 hours at 8 km/h; room temperature; 99
percent reliability; required factor of safety 1.5.

**Find.** The fatigue and first-cycle yield factors of safety at the shoulder,
and whether both meet 1.5.

**Sketch.**

![Free-body diagram of the spindle outboard of the shoulder: the wheel load F of 0.4 to 2.8 kN at 60 mm, and at the cut through the shoulder fillet the shear V and the bending moment M of 24 to 168 N m](figures/key-p3-fbd.png)

*The spindle outboard of the shoulder, cut at the fillet, with the load range.
Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- Cantilever bending at the shoulder: "The wheel load acts on the spindle
  60 mm from the shoulder, midway between the bearings", so $M = F(60\ \text{mm})$.
- Fluctuating, not reversed: "the wheel load varies between 0.4 kN and
  2.8 kN"; the spindle "does not rotate", so the stress at the fillet follows
  the load.
- Infinite life is needed: "about once per meter of travel" and "2000 hours
  at an average 8 km/h" give
  $(2000)(8000\ \text{m/h})(1\ \text{cycle/m}) = 1.6 \times 10^7$ cycles,
  more than $10^6$.
- Marin factors: "machined" (surface); "does not rotate", so the size factor
  uses $d_e = 0.370\,d$; bending, $k_c = 1$; "room temperature";
  "99 percent reliability".
- Notch: "$K_t = 1.63$" with $q$ from Neuber's equation for this steel and
  radius, $K_f$ applied to both $\sigma_a$ and $\sigma_m$.
- Criterion: "a factor of safety of at least 1.5 against every failure
  mode": fatigue (Goodman) and first-cycle yield (Langer).

**Equations.** $\sigma_0 = 32M/(\pi d^3)$; $S_e = k_a k_b k_c k_d k_e S_e'$
with $k_a = 3.04\,S_{ut}^{-0.217}$ and $k_b = (d_e/7.62)^{-0.107}$
([§6-9, p. 321][S6-9]); $q = 1/(1 + \sqrt{a}/\sqrt{r})$ and
$K_f = 1 + q(K_t - 1)$ ([§6-10, p. 332][S6-10]);
$\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$,
$\sigma_a = (\sigma_{\max} - \sigma_{\min})/2$ ([§6-11, p. 337][S6-11]);
$1/n_f = \sigma_a/S_e + \sigma_m/S_{ut}$ and $n_y = S_y/(\sigma_a + \sigma_m)$
([§6-12, p. 339][S6-12]).

**Solve.**

1. $M_{\min} = (0.4\ \text{kN})(60\ \text{mm}) = 24\ \text{N m}$ and
   $M_{\max} = (2.8\ \text{kN})(60\ \text{mm}) = 168\ \text{N m}$.
2. $\dfrac{\pi d^3}{32} = \dfrac{\pi (25)^3}{32} = 1534\ \text{mm}^3$, so the
   nominal stresses are $15.6$ and $109.5$ MPa:
   $\sigma_{m0} = 62.6$ MPa and $\sigma_{a0} = 46.9$ MPa.
3. Notch: $\sqrt{a} = 0.0763\ \sqrt{\text{in}}$ at 85.6 kpsi;
   $r = 2.5\ \text{mm} = 0.0984\ \text{in}$, $\sqrt{r} = 0.314\ \sqrt{\text{in}}$;
   $q = 1/(1 + 0.0763/0.314) = 0.804$; $K_f = 1 + 0.804(0.63) = 1.507$.
4. At the fillet: $\sigma_m = 1.507(62.6) = 94.3$ MPa and
   $\sigma_a = 1.507(46.9) = 70.7$ MPa.
5. Endurance limit: $S_e' = 295$ MPa; $k_a = 0.761$;
   $d_e = 0.370(25) = 9.25$ mm, $k_b = (9.25/7.62)^{-0.107} = 0.979$;
   $k_c = k_d = 1$; $k_e = 0.814$.
   $S_e = (0.761)(0.979)(0.814)(295) = 179.1$ MPa.
6. Goodman: $\dfrac{1}{n_f} = \dfrac{70.7}{179.1} + \dfrac{94.3}{590} = 0.395 + 0.160 = 0.555$,
   so $n_f = 1.80$.
7. Langer: $n_y = \dfrac{490}{70.7 + 94.3} = 2.97$.
8. Both exceed 1.5, so the spindle is safe; fatigue governs, with
   $n_f = 1.80$.

![Goodman diagram for the spindle: the line from 179.1 MPa on the amplitude axis to 590 MPa on the mean axis, the Langer line from 490 to 490, and the operating point at 94.3 MPa mean and 70.7 MPa amplitude with its load line from the origin](figures/key-p3-goodman.png)

*The spindle's operating point at the fillet. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way: the load line from the origin through
$(94.3,\ 70.7)$ meets the Goodman line at an amplitude of 127.5 MPa, and
$127.5/70.7 = 1.80$. Using the full $K_t$ instead of $K_f$ gives
$n_f = 1.67$, slightly lower, as it must. The spindle's nominal peak stress,
110 MPa, is a fifth of $S_{ut}$, a sensible level for a part that must last
$10^7$ cycles.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free-body diagram and $M_{\min} = 24$, $M_{\max} = 168$ N m | 4 |
| Cycle count over the life, so an infinite life is required | 3 |
| $\sigma_{m0} = 62.6$ and $\sigma_{a0} = 46.9$ MPa | 4 |
| $q \approx 0.80$ and $K_f = 1.51$, applied to both stresses | 6 |
| $S_e = 179.1$ MPa, with $d_e$ for the non-rotating spindle and $k_e = 0.814$ | 8 |
| $n_f = 1.80$ by Goodman | 5 |
| $n_y = 2.97$ and the verdict: safe, fatigue governs | 5 |

<!-- shigley-links -->
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
