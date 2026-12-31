# Homework 8 key

For [Homework 8](homework-8.md). Grade your work against the checklist under
each problem: score each row you earned; partial credit within a row is the
grader's call. Each assumption below quotes the sentence of the problem that
allows it. Small
differences from rounding (1.89 against 1.90) earn full credit; a factor of 2
in a stress usually means the alternating and midrange parts were not split,
or a radius was used for a diameter.

## Problem 1 (25 points)

**Answer:** $n_f = 0.865 < 1$, so the shank does **not** have infinite life at
the shoulder; it will crack after a finite number of pulls. The largest pull
it can repeat indefinitely is about **303 N**.

**Assumptions.**

- Both stresses cycle from zero to a peak and back: "pulls down on the grip
  ... from 0 up to 350 N and back to 0." Bending and torsion come from the same
  pull, so they are in phase and $\sigma_a = \sigma_m = \sigma_{\max}/2$.
- No direct shear: "The direct shear from the pull is small; leave it out."
  It peaks at the neutral axis, where the bending stress is zero.
- $S_e$ as given: "$S_e = 243$ MPa including every Marin factor, with the size
  factor of a round that does not rotate."
- Goodman: "Use the modified Goodman line for fatigue throughout".

**Solution.**

1. At the shoulder, $M = F(150\ \text{mm})$ and $T = F(300\ \text{mm})$. At
   $F = 350$ N: $M = 52.5$ N m and $T = 105.0$ N m.
2. $\sigma_{\max} = \dfrac{32M}{\pi d^3} = \dfrac{32(52\,500\ \text{N mm})}{\pi(16\ \text{mm})^3} = 130.6$ MPa
   and $\tau_{\max} = \dfrac{16T}{\pi d^3} = \dfrac{16(105\,000\ \text{N mm})}{\pi(16\ \text{mm})^3} = 130.6$ MPa
   (equal, because $T = 2M$).
3. Repeated loading: $\sigma_a = \sigma_m = 65.28$ MPa and
   $\tau_a = \tau_m = 65.28$ MPa.
4. $\sigma_a' = \sqrt{(1.7 \times 65.28)^2 + 3(1.5 \times 65.28)^2} = 202.7$ MPa,
   and $\sigma_m' = 202.7$ MPa, the same expression.
5. $\dfrac{1}{n_f} = \dfrac{202.7}{243} + \dfrac{202.7}{630} = 0.834 + 0.322 = 1.156$,
   so $n_f = 0.865$: finite life.
6. Every stress is proportional to $F$, so the pull for $n_f = 1$ is
   $F = 0.865(350\ \text{N}) = 303$ N.
7. First cycle at 350 N: $\sigma_{\max}' = \sqrt{(1.7 \times 130.6)^2 + 3(1.5 \times 130.6)^2} = 405.4$ MPa,
   so $n_y = 530/405.4 = 1.31$. The shank does not yield; it fails by
   fatigue.

![Modified Goodman diagram for the breaker bar with the Goodman line from 243 MPa to 630 MPa, the dashed yield line from 530 MPa, and the shoulder's working point at 203 MPa midrange and 203 MPa alternating, outside the Goodman line](figures/key-p1-goodman.png)

*The shoulder's working point lies outside the Goodman line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The one-line criterion from L24, which holds for any solid
round section under in-phase loads, with $M_a = M_m = 26.25$ N m and
$T_a = T_m = 52.5$ N m gives
$\dfrac{16}{\pi(16)^3}\sqrt{4(1.7 \times 26\,250)^2 + 3(1.5 \times 52\,500)^2} = 202.7$ MPa
for both $\sigma_a'$ and $\sigma_m'$, the same numbers. A tool that fails in
fatigue at a pull of 350 N is plausible: a strong technician can exceed that,
which is one reason such bars are usually made of heat-treated alloy steel.

| Checklist | Points |
|---|---:|
| Sketch with $F$, and $M$ and $T$ at the shoulder | 3 |
| $M = 52.5$ N m and $T = 105.0$ N m | 3 |
| $\sigma$ and $\tau$, split into equal alternating and midrange parts | 5 |
| $\sigma_a' = \sigma_m' = 202.7$ MPa | 5 |
| $n_f = 0.865$ and the verdict, finite life | 4 |
| Largest indefinite pull, 303 N | 3 |
| Sanity check | 2 |

## Problem 2 (25 points)

**Answer:** the **retaining-ring groove** limits the shaft, with
$n_f = 1.44$; the shoulder has $n_f = 1.89$.

**Assumptions.**

- Fully reversed bending at both features: "Both forces keep their direction
  while the shaft turns", so $\sigma_m = 0$.
- Steady torque through both features: "carries a steady torque
  $T = 55$ N m from the pulley to the impeller", and each feature lies
  between the pulley and the impeller, so $\tau_a = 0$.
- The moment at each feature comes only from the force on its own overhang:
  "between the pulley and bearing A, 25 mm from the plane of the belt pull"
  and "between bearing B and the impeller, 40 mm from the plane of the
  impeller force". No axial stress: "Neglect the axial thrust on the impeller
  and the weight of the shaft."
- The diameters: the shoulder's stresses are "based on the 20 mm diameter"
  and the groove's "based on the 24 mm diameter".
- $S_e$ as given for each diameter: "$S_e = 213$ MPa at 20 mm and
  $S_e = 209$ MPa at 24 mm."
- Groove factors as given: "take $K_f = 5.0$ and $K_{fs} = 3.0$".

**Solution.**

1. Each feature is on an overhang, so the moment there is the overhung force
   times its distance: $M = (1.8\ \text{kN})(25\ \text{mm}) = 45.0$ N m at the
   shoulder and $M = (0.75\ \text{kN})(40\ \text{mm}) = 30.0$ N m at the groove.
2. Shoulder factors: $K_f = 1 + 0.80(1.63 - 1) = 1.504$ and
   $K_{fs} = 1 + 0.84(1.34 - 1) = 1.286$.
3. Shoulder, on the 20 mm side of the fillet:
   $\sigma_a = \dfrac{32(45\,000\ \text{N mm})}{\pi(20\ \text{mm})^3} = 57.3$ MPa and
   $\tau_m = \dfrac{16(55\,000\ \text{N mm})}{\pi(20\ \text{mm})^3} = 35.0$ MPa;
   $\sigma_a' = 1.504(57.3) = 86.2$ MPa and
   $\sigma_m' = \sqrt{3}(1.286)(35.0) = 78.0$ MPa;
   $1/n_f = 86.2/213 + 78.0/630 = 0.405 + 0.124$, so $n_f = 1.89$.
4. Groove, on 24 mm:
   $\sigma_a = \dfrac{32(30\,000\ \text{N mm})}{\pi(24\ \text{mm})^3} = 22.10$ MPa and
   $\tau_m = \dfrac{16(55\,000\ \text{N mm})}{\pi(24\ \text{mm})^3} = 20.26$ MPa;
   $\sigma_a' = 5.0(22.10) = 110.5$ MPa and
   $\sigma_m' = \sqrt{3}(3.0)(20.26) = 105.3$ MPa;
   $1/n_f = 110.5/209 + 105.3/630 = 0.529 + 0.167$, so $n_f = 1.44$.
5. First cycle at the groove: $\sigma_{\max}' = \sqrt{110.5^2 + 105.3^2} = 152.6$ MPa,
   so $n_y = 530/152.6 = 3.47$.

![Modified Goodman diagram for the pump shaft with two Goodman lines, from 213 MPa and from 209 MPa to 630 MPa, the shoulder's working point at 78 MPa midrange and 86 MPa alternating, and the groove's at 105 MPa midrange and 111 MPa alternating, each with its load line to its own Goodman line](figures/key-p2-goodman.png)

*The groove's working point is closer to its Goodman line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The L24 one-line criterion at the groove:
$\dfrac{16}{\pi(24)^3}\left[\dfrac{2(5.0)(30\,000)}{209} + \dfrac{\sqrt{3}(3.0)(55\,000)}{630}\right] = 0.696$,
so $n_f = 1.44$ again. The groove carries two thirds of the shoulder's moment
on a larger diameter, but its $K_f$ is more than three times the shoulder's,
so it governs.

| Checklist | Points |
|---|---:|
| Sketch with both overhung forces, and $M$ and $T$ at each feature | 3 |
| $M = 45.0$ N m at the shoulder and 30.0 N m at the groove | 4 |
| Shoulder $K_f = 1.504$ and $K_{fs} = 1.286$ | 3 |
| Shoulder $\sigma_a'$, $\sigma_m'$ and $n_f = 1.89$ | 5 |
| Groove on 24 mm, $\sigma_a'$, $\sigma_m'$ and $n_f = 1.44$ | 5 |
| Verdict: the groove governs | 2 |
| Sanity check | 3 |

## Problem 3 (20 points)

**Answer:** **25 mm.** The sizing equation gives $d = 24.05$ mm; 22 mm would
give $n_f = 1.16 < 1.5$, and 25 mm gives $n_f = 1.68$.

**Assumptions.**

- Fully reversed bending: "a steady radial force of 2.2 kN that keeps its
  direction while the shaft turns", so $M_m = 0$.
- The torque's two parts: "the torque in the shaft swings between 25 N m and
  115 N m once per revolution", so $T_m = 70$ N m and $T_a = 45$ N m, and its
  alternating part combines with the bending as in phase: "take the swing as
  in phase with the bending."
- The moment at the fillet comes from the overhung force alone: the fillet is
  "between the pulley seat and the drive-side bearing, 40 mm from the plane
  of the radial force".
- Stresses on $d$: "with the stresses based on the smaller diameter $d$."
  Fillet factors as given: "For the fillet take $K_f = 1.55$ and
  $K_{fs} = 1.30$."
- Marin factors: machined surface, from "The shaft is machined from AISI 1050
  cold-drawn steel"; $k_b$ in the form for a rotating round,
  $(d/7.62)^{-0.107}$, from "Its crankshaft turns at constant speed in two
  main bearings"; $k_c = 1$ (bending, with
  torsion carried by von Mises); $k_d = 1$, $k_e$ for 99 percent and no
  others, from "at 99 percent reliability and room temperature, with no other
  Marin effects."
- Goodman: "Use the modified Goodman line for fatigue throughout".

**Solution.**

1. $M_a = (2.2\ \text{kN})(40\ \text{mm}) = 88.0$ N m and $M_m = 0$;
   $T_m = (115 + 25)/2 = 70$ N m and $T_a = (115 - 25)/2 = 45$ N m.
2. $k_a = 3.04(690)^{-0.217} = 0.736$ and $k_e = 1 - 0.08(2.326) = 0.814$
   (Shigley Table 6-4, p. 329). Guess $k_b = 0.88$:
   $S_e = (0.736)(0.88)(0.814)(345\ \text{MPa}) = 181.9$ MPa.
3. Bracketed terms:
   $\sqrt{4(1.55 \times 88\,000)^2 + 3(1.30 \times 45\,000)^2} = 291\,000$ N mm
   and $\sqrt{3(1.30 \times 70\,000)^2} = 157\,600$ N mm.
4. $d = \left[\dfrac{16(1.5)}{\pi}\left(\dfrac{291\,000}{181.9} + \dfrac{157\,600}{690}\right)\right]^{1/3} = 24.08$ mm.
5. Repeat with $k_b = (24.08/7.62)^{-0.107} = 0.884$: $S_e = 182.7$ MPa and
   $d = 24.05$ mm. The next pass gives the same diameter.
6. The next stock size up is 25 mm: $k_b = 0.881$, $S_e = 182.0$ MPa,
   $\sigma_a' = 94.9$ MPa and $\sigma_m' = 51.4$ MPa, so
   $1/n_f = 94.9/182.0 + 51.4/690$ and $n_f = 1.68$. At 22 mm, $n_f = 1.16$,
   short of 1.5.
7. First cycle at 25 mm: $\sigma_a = 57.4$ MPa and
   $\tau_{\max} = 16(115\,000)/[\pi(25)^3] = 37.5$ MPa, so
   $\sigma_{\max}' = \sqrt{(1.55 \times 57.4)^2 + 3(1.30 \times 37.5)^2} = 122.6$ MPa
   and $n_y = 580/122.6 = 4.73$.

![Fatigue factor of safety against shaft diameter at the fillet, rising from 0.9 at 20 mm to 3.4 at 32 mm, with the stock sizes marked: 1.16 at 22 mm, 1.68 at 25 mm, 2.33 at 28 mm, 2.85 at 30 mm and 3.44 at 32 mm, and a dashed line at 1.5](figures/key-p3-sizing.png)

*Factor of safety at each stock size. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Checking 22 mm and 25 mm directly (step 6) brackets the
computed 24.05 mm. And $n_f \propto d^3$ roughly: $1.16(25/22)^3 = 1.70$, close
to 1.68 (the small difference is $k_b$). The torque swing matters: without
$T_a$ the alternating term would be $2(1.55)(88\,000) = 272\,800$ N mm instead
of 291,000.

| Checklist | Points |
|---|---:|
| Sketch; $M_a = 88.0$ N m, $T_m = 70$ N m and $T_a = 45$ N m | 4 |
| $S_e$ with $k_e = 0.814$ and a guessed $k_b$ | 4 |
| Sizing equation in symbols, then $d = 24.05$ mm | 6 |
| 25 mm, with $n_f$ checked at the chosen size | 4 |
| Sanity check | 2 |

## Problem 4 (30 points)

**Answer:** replace the axle after **53 race weekends**. The damage per
weekend is 0.00938, so Miner's rule would predict failure after about 107.
The count is sensitive to rounding: with $b$ carried to four figures it is
53, and with $b$ rounded to $-0.131$ it is 52. Either earns full credit.

**Given.** $S_{ut} = 630$ MPa, $S_y = 530$ MPa, $S_e = 220$ MPa at the
critical section, $f = 0.862$. Per weekend: landings 60 to 470 MPa, 150
cycles; rhythm section 40 to 380 MPa, 1,200 cycles; pedaling 50 to 170 MPa,
40,000 cycles. Retire at a damage sum of 0.5.

**Find.** The number of weekends until the damage sum reaches 0.5.

**Sketch.** The stationary axle with the rider's weight bending it, and the
three stress levels on the S-N line (figure below).

**Assumptions.**

- Local stresses: "converted to local stress with $K_f$ included", so the
  stresses go straight onto the S-N line of the part.
- Goodman for the midrange stress: "Use the modified Goodman line for
  fatigue throughout".
- Below $S_e$, no damage: "A cycle whose equivalent fully reversed stress is
  below $S_e$ does no damage."
- The block repeats: "Every weekend repeats the same mix."
- Linear damage: "half the value at which Miner's rule predicts failure."

**Equations.** $a = (f S_{ut})^2/S_e$, $b = -\tfrac{1}{3}\log(f S_{ut}/S_e)$,
$\sigma_{ar} = \sigma_a/(1 - \sigma_m/S_{ut})$, $N = (\sigma_{ar}/a)^{1/b}$,
damage per weekend $= \sum n_i/N_i$.

**Solve.**

1. $f S_{ut} = 0.862(630) = 543.1$ MPa, $a = 543.1^2/220 = 1341$ MPa, and
   $b = -\tfrac{1}{3}\log(543.1/220) = -0.1308$, so $1/b = -7.645$.
2. Landings: $\sigma_a = 205$ MPa, $\sigma_m = 265$ MPa,
   $\sigma_{ar} = 205/(1 - 265/630) = 353.8$ MPa,
   $N = (353.8/1341)^{-7.645} = 26\,400$ cycles.
3. Rhythm section: $\sigma_a = 170$ MPa, $\sigma_m = 210$ MPa,
   $\sigma_{ar} = 170/(1 - 210/630) = 255.0$ MPa,
   $N = (255.0/1341)^{-7.645} = 323\,000$ cycles.
4. Pedaling: $\sigma_a = 60$ MPa, $\sigma_m = 110$ MPa,
   $\sigma_{ar} = 60/(1 - 110/630) = 72.7$ MPa, below $S_e$: no damage.
5. Damage per weekend:
   $\dfrac{150}{26\,400} + \dfrac{1200}{323\,000} = 0.00567 + 0.00371 = 0.00938$.
6. Weekends to a sum of 0.5: $0.5/0.00938 = 53.3$, so **replace after 53
   weekends**.
7. First cycle: the largest stress, 470 MPa, is below $S_y = 530$ MPa
   ($n_y = 1.13$), so the axle does not yield.

![S-N line on log axes from 543 MPa at one thousand cycles to the 220 MPa endurance limit at one million cycles, with the landings at 354 MPa meeting the line near 26,400 cycles, the rhythm section at 255 MPa near 323,000 cycles, and pedaling at 73 MPa below the endurance limit](figures/key-p4-sn.png)

*The three events on the axle's S-N line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A second way to the two lives, without $a$ and $b$: on log
axes the S-N line runs straight from $f S_{ut} = 543.1$ MPa at $10^3$ cycles to
$S_e = 220$ MPa at $10^6$ cycles, so
$\log N = 3 + 3\,\log(543.1/\sigma_{ar})/\log(543.1/220)$. The landings give
$\log N = 4.42$, or $N = 26\,400$ cycles, and the rhythm section
$\log N = 5.51$, or $N = 323\,000$ cycles: the same lives. The 150 landings do
more damage than the 1,200 rhythm cycles because $N$ falls steeply with
stress ($1/b = -7.6$). A rider who races 25 weekends a season would need a new
axle about every two seasons.

| Checklist | Points |
|---|---:|
| Given, Find and Sketch | 4 |
| Assumptions, each with its reason | 4 |
| Equations in symbols before numbers | 4 |
| $a = 1341$ MPa and $b = -0.1308$ (or $-0.131$) | 3 |
| $\sigma_{ar}$ for the three events, pedaling below $S_e$ | 6 |
| $N$ and damage for landings and rhythm section | 5 |
| 53 weekends (52 with $b = -0.131$) | 2 |
| Sanity check | 2 |
