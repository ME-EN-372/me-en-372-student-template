# Homework 12 key

For [Homework 12](homework-12.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (116.2 against 116.0 kN) earn full credit; a factor
of 16 points to a radius used for a diameter in $I$, and a factor of 1000 to
GPa mixed with MPa.

## Problem 1 (20 points)

**Answer:** the pipe bows at $P_{cr} = 319$ N, a reading of **32.5 kg**. It
fails by buckling: the stress when it bows is 1.48 MPa, about 3 percent of
the 50 MPa it would take to crush it.

**Assumptions.**

- Pinned ends: "its ends sit in shallow cups that let them turn but not
  slide, so treat both ends as pinned", so $C = 1$.
- Ideal Euler column: "The pipe is straight and pushed along its axis."
- Elastic to the end: checked in step 3 against the 50 MPa "compressive
  strength", which stands in for $S_y$ in the transition.

**Solution.**

1. $k = \sqrt{\dfrac{I}{A}} = \sqrt{\dfrac{1.55 \times 10^4\ \text{mm}^4}{215\ \text{mm}^2}} = 8.49\ \text{mm}$,
   so $l/k = 1200/8.49 = 141.3$.
2. $P_{cr} = \dfrac{C\pi^2EI}{l^2} = \dfrac{(1)\pi^2(3000\ \text{MPa})(1.55 \times 10^4\ \text{mm}^4)}{(1200\ \text{mm})^2} = 318.7\ \text{N}$
3. Branch: $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(3000)}{50}\right)^{1/2} = 34.4$,
   far below 141.3, so the Euler load applies.
4. Scale reading: $m = P_{cr}/g = 318.7/9.81 = 32.5\ \text{kg}$.
5. Stress at buckling: $P_{cr}/A = 318.7/215 = 1.48$ MPa, against 50 MPa.
   The pipe runs out of stiffness long before it runs out of strength.

**Sanity check.** The Euler stress form gives the same load:
$\pi^2(3000)/141.3^2 = 1.48$ MPa, times 215 mm², is 318.7 N. And a person can
push 32 kg end to end by hand, which is why the demonstration works.

| Checklist | Points |
|---|---:|
| Sketch: pinned column, 1.2 m, load on both ends | 3 |
| Euler load in symbols, $C = 1$ stated with its reason | 4 |
| $P_{cr} = 319$ N and 32.5 kg | 5 |
| $l/k = 141$ compared with the transition (or the stress compared with 50 MPa) | 4 |
| Buckling, not crushing, with the stress as the reason | 4 |

## Problem 2 (25 points)

**Answer:** rate the pole with **$C = 1$**: rubber pads hold the ends in place
but do not stop them turning. Then $P_{cr} = 943$ N and **$n = 2.10$** at
450 N. Shigley's recommended $C = 1.2$ for partly fixed ends, with $n = 2.51$,
also earns full credit when it is argued from the pads; the theoretical
fixed-fixed $C = 4$ ($n = 8.38$) does not.

**Assumptions.**

- The load: "the tube carries up to 450 N of compression along its axis".
- The ends: "Flat rubber pads at both ends grip the floor and the ceiling."
  Gripping stops the ends sliding, but a soft pad cannot hold a moment, so
  the ends are pinned.
- Material: "$E = 71.7$ GPa ... and $S_y = 276$ MPa".

**Solution.**

1. Section ($D = 25$ mm, $d_i = 22$ mm):
   $I = \dfrac{\pi(25^4 - 22^4)}{64} = 7676\ \text{mm}^4$,
   $A = \dfrac{\pi(25^2 - 22^2)}{4} = 110.7\ \text{mm}^2$,
   $k = \sqrt{7676/110.7} = 8.33\ \text{mm}$.
2. $l/k = 2400/8.33 = 288$.
3. With $C = 1$: $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(71\,700)}{276}\right)^{1/2} = 71.6$,
   so the pole is a long column. (With $C = 1.2$ the transition is 78.4, and
   with $C = 4$ it is 143.2; the pole is a long column for each.)
4. $P_{cr} = \dfrac{(1)\pi^2(71\,700)(7676)}{2400^2} = 943\ \text{N}$ and
   $n = 943/450 = 2.10$.
5. For comparison: $C = 1.2$ gives 1132 N and $n = 2.51$; $C = 4$ gives
   3772 N and $n = 8.38$. A rating built on $C = 4$ assumes the pads clamp the
   tube's ends as rigidly as a weld, which rubber cannot.

**Sanity check.** $P_{cr}$ is proportional to $C$, so
$943 \times 1.2 = 1132$ N and $943 \times 4 = 3772$ N, matching step 5. The
stress at buckling, $943/110.7 = 8.5$ MPa, is far below $S_y$, as a long
column's must be.

| Checklist | Points |
|---|---:|
| Sketch with the end supports and the 450 N load | 3 |
| $I$, $A$ and $k$ of the tube | 5 |
| $l/k = 288$ and the Euler branch checked for the chosen $C$ | 4 |
| $C$ chosen, with a reason based on the pads | 5 |
| $P_{cr} = 943$ N and $n = 2.10$ (or 1132 N and 2.51 for $C = 1.2$) | 5 |
| Why the theoretical $C = 4$ is not used | 3 |

## Problem 3 (25 points)

**Answer:** centered, the post is an intermediate column with
$P_{cr} = 116.2$ kN, so **$n = 3.87$** at the 30 kN rating; the rating is
safe. With the 15 mm offset the largest stress at 30 kN is $\sigma_c = 91.3$
MPa, and the post first yields at 60.8 kN: **$n = 2.03$** against first yield.
The offset roughly halves the margin.

**Assumptions.**

- Pinned ends: "treat both ends as pinned", so $C = 1$.
- Material: "AISI 1018 hot-rolled steel, $S_y = 220$ MPa ... and
  $E = 207$ GPa".
- The secant formula's load case: "the load acts parallel to the axis and
  15 mm from it at both ends", so $e = 15$ mm with equal offsets at both ends.
- Factor of safety for the offset case as a ratio of loads, because
  $\sigma_c$ is not proportional to $P$ ([L37](l37-intermediate-columns.md)).

**Solution.**

1. Section ($D = 76$ mm, $d_i = 70$ mm):
   $I = \dfrac{\pi(76^4 - 70^4)}{64} = 4.591 \times 10^5\ \text{mm}^4$,
   $A = \dfrac{\pi(76^2 - 70^2)}{4} = 688.0\ \text{mm}^2$,
   $k = 25.83$ mm, $l/k = 2400/25.83 = 92.9$.
2. $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(207\,000)}{220}\right)^{1/2} = 136.3$.
   $92.9 < 136.3$: intermediate, so Johnson.
3. $\dfrac{P_{cr}}{A} = 220 - \left(\dfrac{(220)(2400)}{2\pi(25.83)}\right)^2\dfrac{1}{207\,000} = 220 - 51.1 = 168.9\ \text{MPa}$
4. $P_{cr} = (168.9)(688.0) = 116.2\ \text{kN}$, and $n = 116.2/30 = 3.87$.
5. Offset: $c = 38$ mm and
   $\dfrac{ec}{k^2} = \dfrac{(15)(38)}{667.2} = 0.854$. At 30 kN,
   $P/A = 43.6$ MPa and the secant's argument is
   $\dfrac{2400}{2(25.83)}\sqrt{\dfrac{43.6}{207\,000}} = 0.674$ rad, so
   $\sec = 1.280$.
6. $\sigma_c = 43.6\,[1 + 0.854(1.280)] = 91.3\ \text{MPa}$, 2.09 times $P/A$.
7. Setting $\sigma_c = 220$ MPa and solving by trial gives $P = 60.8$ kN at
   first yield, so $n = 60.8/30 = 2.03$. (The stress ratio
   $220/91.3 = 2.41$ overstates the margin.)

![Critical stress against slenderness ratio for 1018 hot-rolled steel: Johnson's parabola from 220 MPa meets the Euler curve at l/k = 136.3; the jack post sits on the parabola at l/k = 92.9 and 168.9 MPa, while the Euler curve at the same l/k gives 236.7 MPa, above the yield strength; the 16 mm bench leg of Problem 4 sits on the Euler curve at l/k = 175 and 66.7 MPa](figures/key-p3-column-curve.png)

*The column curve for 1018 hot-rolled steel, with the jack post and the bench
leg of Problem 4. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

**Sanity check.** The Euler load at $l/k = 92.9$ would be
$\pi^2(207\,000)/92.9^2 = 236.7$ MPa, above $S_y$, which no column can carry:
Euler is the wrong branch, and Johnson's 168.9 MPa lies between $S_y/2$ and
$S_y$, as it must. In the offset case, at 60.8 kN the secant's argument is
0.960 rad, $\sec = 1.743$ and $\sigma_c = 88.4\,[1 + 0.854(1.743)] = 220$ MPa,
which closes the trial.

| Checklist | Points |
|---|---:|
| Sketch with pinned ends and the load line 15 mm off the axis | 3 |
| $I$, $A$, $k$ and $l/k = 92.9$ | 4 |
| Transition 136.3 and Johnson chosen for that reason | 4 |
| $P_{cr} = 116.2$ kN and $n = 3.87$ | 4 |
| $ec/k^2$, the secant term and $\sigma_c = 91.3$ MPa | 5 |
| Load at first yield 60.8 kN and $n = 2.03$, as a ratio of loads | 3 |
| What the offset does to the margin | 2 |

## Problem 4 (30 points)

**Answer:** buy the **16 mm** rod: $P_{cr} = 13.4$ kN and **$n = 3.35$**, at
least the design factor of 3. The 15 mm rod gives only 2.59.

**Given.** Solid round AISI 1018 hot-rolled rod, $E = 207$ GPa,
$S_y = 220$ MPa, $l = 700$ mm, pinned at both ends, $P = 4.0$ kN,
$n_d = 3$, stock diameters 12, 14, 15, 16, 18 and 20 mm.

**Find.** The smallest stock diameter whose factor of safety against buckling
is at least 3.

**Sketch.**

![The workbench leg as a pinned-pinned solid round column 700 mm long carrying 4.0 kN, with the diameter d unknown](figures/hw12-p4-bench-leg.png)

*The leg as a pinned column. Drawn by
[make_hw12_figures.py](figures/make_hw12_figures.py).*

**Assumptions.**

- Pinned ends: "700 mm long between its fold-out pivots, which act as pins at
  both ends", so $C = 1$ and $l = 700$ mm.
- A centered load: "4.0 kN of compression along its axis", so no
  eccentricity.
- Buckling is the design criterion: "The design factor against buckling is
  3", so $P_{cr} = n_d P$.
- Only stock sizes: "Round bar is stocked in diameters of 12, 14, 15, 16, 18
  and 20 mm."

**Equations.** $P_{cr} = n_d P$; the round long-column design equation
$d = \left(64P_{cr}l^2/(\pi^3CE)\right)^{1/4}$ ([§4-12, p. 221][S4-12]); the
transition $(l/k)_1 = (2\pi^2CE/S_y)^{1/2}$ with $l/k = 4l/d$; the Euler load
$P_{cr} = C\pi^2EI/l^2$ with $I = \pi d^4/64$; $n = P_{cr}/P$.

**Solve.**

1. $P_{cr} = n_d P = 3(4.0\ \text{kN}) = 12.0\ \text{kN}$.
2. $d = \left(\dfrac{64(12\,000\ \text{N})(700\ \text{mm})^2}{\pi^3(1)(207\,000\ \text{MPa})}\right)^{1/4} = 15.56\ \text{mm}$.
3. Branch: $l/k = 4(700)/15.56 = 180$ against
   $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(207\,000)}{220}\right)^{1/2} = 136.3$:
   a long column, so the Euler equation was the right one.
4. The smallest stock size at least 15.56 mm is 16 mm. Its
   $I = \pi(16)^4/64 = 3217\ \text{mm}^4$, and
   $P_{cr} = \dfrac{\pi^2(207\,000)(3217)}{700^2} = 13.41\ \text{kN}$, so
   $n = 13.41/4.0 = 3.35$.
5. Branch for the bar you buy: $l/k = 700/4 = 175 > 136.3$, still Euler.
6. The 15 mm bar: $P_{cr} = 10.36$ kN and $n = 2.59 < 3$, so it fails the
   requirement.

**Sanity check.** Scaling with $d^4$: $12.0\ \text{kN} \times (16/15.56)^4 = 13.41$ kN,
the same as step 4. The direct stress is $P/A = 4000/201.1 = 19.9$ MPa, a
factor of 11 below $S_y$: buckling, not yield, sets the size.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Sketch and assumptions, each with its reason ($C = 1$, centered load) | 5 |
| $P_{cr} = n_dP = 12.0$ kN and the design equation in symbols | 5 |
| $d = 15.56$ mm | 4 |
| Branch checked, for the computed $d$ and for the bar bought | 4 |
| 16 mm chosen, $P_{cr} = 13.4$ kN, $n = 3.35$ (and 15 mm rejected) | 5 |
| Sanity check: $P/A$ against $S_y$, or the $d^4$ scaling | 2 |

<!-- shigley-links -->
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
