# Homework 8 key

For [Homework 8](homework-8.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (1.89 against 1.90) earn full credit; a factor of 2
in a stress usually means the alternating and midrange parts were not split,
or a radius was used for a diameter.

## Problem 1 (25 points)

**Answer:** $n_f = 0.932 < 1$, so the shank does **not** have infinite life at
the shoulder; it will crack after a finite number of pulls. The largest pull
it can repeat indefinitely is about **280 N**.

**Assumptions.**

- Both stresses cycle from zero to a peak and back: "pulls down on the grip
  ... from 0 up to 300 N and back to 0." Bending and torsion come from the same
  pull, so they are in phase and $\sigma_a = \sigma_m = \sigma_{max}/2$.
- No direct shear: "The direct shear from the pull is small; leave it out."
  It peaks at the neutral axis, where the bending stress is zero.
- $S_e$ as given: "$S_e = 218$ MPa including every Marin factor."
- Goodman: "Use the modified Goodman line for fatigue throughout."

**Solution.**

1. At the shoulder, $M = F(150\ \text{mm})$ and $T = F(300\ \text{mm})$. At
   $F = 300$ N: $M = 45.0$ N m and $T = 90.0$ N m.
2. $\sigma_{max} = \dfrac{32M}{\pi d^3} = \dfrac{32(45\,000\ \text{N mm})}{\pi(16\ \text{mm})^3} = 111.9$ MPa
   and $\tau_{max} = \dfrac{16T}{\pi d^3} = \dfrac{16(90\,000\ \text{N mm})}{\pi(16\ \text{mm})^3} = 111.9$ MPa
   (equal, because $T = 2M$).
3. Repeated loading: $\sigma_a = \sigma_m = 55.95$ MPa and
   $\tau_a = \tau_m = 55.95$ MPa.
4. $\sigma_a' = \sqrt{(1.7 \times 55.95)^2 + 3(1.5 \times 55.95)^2} = 173.7$ MPa,
   and $\sigma_m' = 173.7$ MPa, the same expression.
5. $\dfrac{1}{n_f} = \dfrac{173.7}{218} + \dfrac{173.7}{630} = 0.797 + 0.276 = 1.073$,
   so $n_f = 0.932$: finite life.
6. Every stress is proportional to $F$, so the pull for $n_f = 1$ is
   $F = 0.932(300\ \text{N}) = 280$ N.
7. First cycle at 300 N: $\sigma_{max}' = \sqrt{(1.7 \times 111.9)^2 + 3(1.5 \times 111.9)^2} = 347.4$ MPa,
   so $n_y = 530/347.4 = 1.53$. The shank does not yield; it fails by
   fatigue.

![Modified Goodman diagram for the breaker bar with the Goodman line from 218 MPa to 630 MPa, the dashed yield line from 530 MPa, and the shoulder's working point at 174 MPa midrange and 174 MPa alternating, just outside the Goodman line](figures/key-p1-goodman.png)

*The shoulder's working point lies just outside the Goodman line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The one-line shaft criterion from L24 with
$M_a = M_m = 22.5$ N m and $T_a = T_m = 45$ N m gives
$\dfrac{16}{\pi(16)^3}\sqrt{4(1.7 \times 22\,500)^2 + 3(1.5 \times 45\,000)^2} = 173.7$ MPa
for both $\sigma_a'$ and $\sigma_m'$, the same numbers. A tool that fails in
fatigue at a pull of 300 N is plausible: a strong technician can exceed that,
which is one reason such bars are usually made of heat-treated alloy steel.

| Checklist | Points |
|---|---:|
| Sketch with $F$, and $M$ and $T$ at the shoulder | 3 |
| $M = 45.0$ N m and $T = 90.0$ N m | 4 |
| $\sigma$ and $\tau$, split into equal alternating and midrange parts | 5 |
| $\sigma_a' = \sigma_m' = 173.7$ MPa | 5 |
| $n_f = 0.932$ and the verdict, finite life | 4 |
| Largest indefinite pull, 280 N | 4 |

## Problem 2 (25 points)

**Answer:** the **retaining-ring groove** limits the spindle, with
$n_f = 1.21$; the shoulder has $n_f = 1.90$.

**Assumptions.**

- Fully reversed bending: "the chain pull bends it with a moment that keeps
  its direction while the spindle turns", so $\sigma_m = 0$.
- Steady torque through both features: "carries a steady torque
  $T = 55$ N m" and "both between the drive ring and the chainring", so
  $\tau_a = 0$.
- $S_e$ as given: "$S_e = 213$ MPa, with every Marin factor applied."
- Groove factors as given: "take $K_f = 5.0$ and $K_{fs} = 3.0$."

**Solution.**

1. Shoulder factors: $K_f = 1 + 0.80(1.63 - 1) = 1.50$ and
   $K_{fs} = 1 + 0.84(1.34 - 1) = 1.29$.
2. Torsion at both features:
   $\tau_m = \dfrac{16(55\,000\ \text{N mm})}{\pi(20\ \text{mm})^3} = 35.0$ MPa.
3. Shoulder: $\sigma_a = \dfrac{32(45\,000)}{\pi(20)^3} = 57.3$ MPa;
   $\sigma_a' = 1.50(57.3) = 85.9$ MPa and
   $\sigma_m' = \sqrt{3}(1.29)(35.0) = 78.2$ MPa;
   $1/n_f = 85.9/213 + 78.2/630 = 0.403 + 0.124$, so $n_f = 1.90$.
4. Groove: $\sigma_a = \dfrac{32(18\,000)}{\pi(20)^3} = 22.9$ MPa;
   $\sigma_a' = 5.0(22.9) = 114.6$ MPa and
   $\sigma_m' = \sqrt{3}(3.0)(35.0) = 181.9$ MPa;
   $1/n_f = 114.6/213 + 181.9/630 = 0.538 + 0.289$, so $n_f = 1.21$.
5. First cycle at the groove: $\sigma_{max}' = \sqrt{114.6^2 + 181.9^2} = 215.0$ MPa,
   so $n_y = 530/215.0 = 2.46$.

![Modified Goodman diagram for the spindle with the Goodman line from 213 MPa to 630 MPa, the shoulder's working point at 78 MPa midrange and 86 MPa alternating, and the groove's at 182 MPa midrange and 115 MPa alternating, each with its load line to the Goodman line](figures/key-p2-goodman.png)

*The groove's working point is closer to the Goodman line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The L24 one-line criterion at the groove:
$\dfrac{16}{\pi(20)^3}\left[\dfrac{2(5.0)(18\,000)}{213} + \dfrac{\sqrt{3}(3.0)(55\,000)}{630}\right] = 0.827$,
so $n_f = 1.21$ again. The groove carries 40 percent of the shoulder's moment
but has more than three times its $K_f$, and its torque term is more than
twice as large, so it governs.

| Checklist | Points |
|---|---:|
| Sketch of both features with $M$ and $T$ | 3 |
| Shoulder $K_f = 1.50$ and $K_{fs} = 1.29$ | 4 |
| Shoulder $\sigma_a'$, $\sigma_m'$ and $n_f = 1.90$ | 6 |
| Groove $\sigma_a'$, $\sigma_m'$ and $n_f = 1.21$ | 6 |
| Verdict: the groove governs | 3 |
| Sanity check | 3 |

## Problem 3 (20 points)

**Answer:** **48 mm.** The sizing equation gives $d = 45.8$ mm; 45 mm would
give $n_f = 1.90 < 2.0$, and 48 mm gives $n_f = 2.30$.

**Assumptions.**

- Fully reversed bending: "the pull keeps its direction while the shaft
  turns", so $M_m = 0$.
- Steady torque: "while the drum turns at constant speed", so $T_a = 0$.
- The moment at the keyseat comes from the rope alone: "Neglect the weight of
  the drum", and "70 mm outboard of the inboard end of the keyseat".
- Marin factors: machined surface, $k_b$ from the diameter, $k_c = 1$
  (bending, with torsion carried by von Mises), and
  $k_d = k_e = k_f = 1$ from "at 50 percent reliability and room
  temperature, with no other Marin effects."

**Solution.**

1. $M = (5000\ \text{N})(70\ \text{mm}) = 350$ N m and
   $T = (5000\ \text{N})(60\ \text{mm}) = 300$ N m.
2. $k_a = 3.04(690)^{-0.217} = 0.736$. Guess $k_b = 0.85$:
   $S_e = (0.736)(0.85)(345\ \text{MPa}) = 215.8$ MPa.
3. Bracketed terms: $2K_f M_a = 2(2.14)(350\,000) = 1\,498\,000$ N mm and
   $\sqrt{3}K_{fs}T_m = \sqrt{3}(3.0)(300\,000) = 1\,558\,800$ N mm.
4. $d = \left[\dfrac{16(2.0)}{\pi}\left(\dfrac{1\,498\,000}{215.8} + \dfrac{1\,558\,800}{690}\right)\right]^{1/3} = 45.4$ mm.
5. Repeat: $k_b = (45.4/7.62)^{-0.107} = 0.826$, $S_e = 209.8$ MPa,
   $d = 45.8$ mm. The next pass gives the same diameter.
6. The next stock size up is 48 mm: $k_b = 0.821$, $S_e = 208.5$ MPa, and
   the criterion gives $n_f = 2.30$. At 45 mm, $n_f = 1.90$, short of 2.0.
7. First cycle at 48 mm: $\sigma_a' = 69.0$ MPa, $\sigma_m' = 71.8$ MPa,
   $\sigma_{max}' = 99.6$ MPa and $n_y = 5.83$.

![Fatigue factor of safety against shaft diameter at the keyseat, rising from 1.0 at 36 mm to 2.9 at 52 mm, with the stock sizes marked: 1.35 at 40 mm, 1.56 at 42 mm, 1.90 at 45 mm, 2.30 at 48 mm and 2.59 at 50 mm, and a dashed line at 2.0](figures/key-p3-sizing.png)

*Factor of safety at each stock size. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Checking 45 mm and 48 mm directly with the L24 criterion
(step 6) brackets the computed 45.8 mm. And $n_f \propto d^3$ roughly:
$1.90(48/45)^3 = 2.31$, close to 2.30 (the small difference is $k_b$).

| Checklist | Points |
|---|---:|
| Sketch; $M = 350$ N m and $T = 300$ N m | 4 |
| $S_e$ with a guessed $k_b$ | 4 |
| Sizing equation in symbols, then $d = 45.8$ mm | 6 |
| 48 mm, with $n_f$ checked at the chosen size | 4 |
| Sanity check | 2 |

## Problem 4 (30 points)

**Answer:** replace the axle after **53 race weekends**. The damage per
weekend is 0.00938, so Miner's rule would predict failure after 107.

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
  fatigue throughout."
- Below $S_e$, no damage: "$S_e = 220$ MPa with every Marin factor applied."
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

**Sanity check.** After 53 weekends the sum is $53(0.00938) = 0.497$, and after
54 it is 0.507, past the limit. The 150 landings do more damage than the 1,200
rhythm cycles because $N$ falls steeply with stress ($1/b = -7.6$). A rider
who races 25 weekends a season would need a new axle about every two
seasons.

| Checklist | Points |
|---|---:|
| Given, Find and Sketch | 4 |
| Assumptions, each with its reason | 4 |
| Equations in symbols before numbers | 4 |
| $a = 1341$ MPa and $b = -0.1308$ | 3 |
| $\sigma_{ar}$ for the three events, pedaling below $S_e$ | 6 |
| $N$ and damage for landings and rhythm section | 5 |
| 53 weekends | 2 |
| Sanity check | 2 |
