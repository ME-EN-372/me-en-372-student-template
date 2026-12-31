# L25: Cumulative damage and Miner's rule

**Pre-class (required):** step through the
[L25 presentation](slides/l25-miners-rule-pre-class.html){target=_blank} and
read Shigley [§6-17, p. 363][S6-17].

## What you already know

From Week 8 you can draw the S-N line for a steel part between $10^3$ cycles,
where the fatigue strength is $f S_{ut}$, and $10^6$ cycles, where it reaches
$S_e$ ([§6-8, p. 316][S6-8]), read the life $N$ at a fully reversed stress,
and place a fluctuating stress on the modified Goodman line
([§6-12, p. 339][S6-12]). Every one of those checks assumed one load level
repeated forever. A crane lifts full loads, light loads and an empty hook; a
tractor plows steadily and then hits a rock. This lecture answers: **how long
does a part last when the stress level changes from cycle to cycle?**

## The idea: each cycle uses up a fraction of the life

At a stress level that gives a life of $N_i$ cycles, one cycle uses up
$1/N_i$ of the part's life. Add up the fractions over every cycle the part
sees; the **Palmgren-Miner rule** predicts failure when the sum reaches 1. A
cycle below the endurance limit uses up nothing, so it drops out of the sum.

Loads usually come as a repeating **block**: one shift, one year, one race
weekend. Add up the damage for one block; the predicted life in blocks is 1
divided by that sum.

The rule is simple and it is only an estimate. It ignores the order of the
loads (large cycles first do more harm than the same cycles last), and once a
crack has started, cycles below $S_e$ can grow it. Tests of parts that failed
under mixed loads give damage sums from about 0.7 to 2.2
([§6-17, p. 363][S6-17]), so a prediction of 10 years means somewhere between
roughly 7 and 22, and a designer plans inspections or replacement well inside
the predicted life.

## The equations

The S-N line between $10^3$ and $10^6$ cycles ([§6-8, p. 316][S6-8]):

$$
S_f = a N^b
$$

$$
a = \frac{(f S_{ut})^2}{S_e}
$$

$$
b = -\frac{1}{3}\log\frac{f S_{ut}}{S_e}
$$

Life at a fully reversed stress $\sigma_{ar}$ between $S_e$ and $f S_{ut}$:

$$
N = \left(\frac{\sigma_{ar}}{a}\right)^{1/b}
$$

A fluctuating stress with $\sigma_a$ and $\sigma_m$ is first turned into the
fully reversed stress that does the same damage on the Goodman line
([§6-12, p. 339][S6-12]):

$$
\sigma_{ar} = \frac{\sigma_a}{1 - \sigma_m/S_{ut}}
$$

Miner's rule ([§6-17, p. 363][S6-17]), with failure predicted when the sum
reaches 1:

$$
\sum_i \frac{n_i}{N_i} = 1
$$

and the life in repeating blocks, with the sum taken over one block:

$$
\text{life in blocks} = \frac{1}{\sum_i n_i/N_i}
$$

Here $S_f$ is the fatigue strength at $N$ cycles; $f$ is the fraction of
$S_{ut}$ reached at $10^3$ cycles (0.9 below 70 kpsi, about 480 MPa, and
$f = 1.06 - 2.8\times10^{-3}S_{ut} + 6.9\times10^{-6}S_{ut}^2$ with $S_{ut}$ in
kpsi from 70 to 200 kpsi); $a$ (MPa) and $b$ fit the line through the two
end points; $n_i$ is the number of cycles at stress level $i$ and $N_i$ the
life at that level.

**When they apply.** The part is steel, uncracked, and each stress level lies
between $S_e$ and $f S_{ut}$, so that $10^3 \le N_i \le 10^6$. Levels below
$S_e$ have $N_i$ infinite and add nothing. The stresses are local: at a notch,
$K_f$ is already in the stress, and $S_e$ is not lowered for it again
([L21](../week-08/l21-marin-notch.md)). Above $f S_{ut}$, yielding and low-cycle fatigue need other methods.

## Example 1: the wheel axle of an overhead crane trolley

![CAD model of an overhead crane trolley wheel: a flanged wheel on a short axle between two see-through frame side plates, running on a rail; leaders mark the wheel, the frame side plate, the axle, the fillet at the wheel seat and the rail](figures/l25-ex1-crane-trolley-axle.png)

*Wheel and axle of an overhead crane trolley. The axle turns with the wheel, so
each revolution is one fully reversed bending cycle at the fillet. CAD model
and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l25-ex1-crane-trolley-axle.step)).*

**Given.** The axle is a medium-carbon steel with $S_{ut} = 600$ MPa; at the
fillet $S_e = 200$ MPa with every Marin factor applied, and $f = 0.868$,
read from Shigley's chart of $f$ against $S_{ut}$ ([§6-8, p. 316][S6-8]). The
fit above gives 0.8686 at 87.0 kpsi, which makes the life 0.2 percent longer.
The fully reversed bending stresses at the fillet, with $K_f$ included, and the
revolutions in one year of service are:

| Duty | $\sigma_{ar}$ (MPa) | Revolutions per year, $n_i$ |
|---|---|---|
| full load | 350 | 5,000 |
| half load | 260 | 50,000 |
| empty hook | 180 | 100,000 |

**Find.** The predicted life of the axle in years.

![S-N line on log axes from 521 MPa at one thousand cycles to the 200 MPa endurance limit at one million cycles, with the full-load level at 350 MPa meeting the line near 17,600 cycles, the half-load level at 260 MPa near 151,000 cycles, and the empty-hook level at 180 MPa below the endurance limit](figures/l25-ex1-sn.png)

*The three duty levels on the S-N line. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. S-N line: $f S_{ut} = 0.868(600) = 520.8$ MPa,
   $a = 520.8^2/200 = 1356$ MPa, and
   $b = -\tfrac{1}{3}\log(520.8/200) = -0.1385$, so $1/b = -7.22$.
2. Full load: $N_1 = (350/1356)^{-7.22} = 17\,600$ revolutions.
3. Half load: $N_2 = (260/1356)^{-7.22} = 151\,000$ revolutions.
4. Empty hook: $180 < S_e = 200$ MPa, so $N_3$ is infinite and adds nothing.
5. Damage in one year:
   $\dfrac{5000}{17\,600} + \dfrac{50\,000}{151\,000} = 0.284 + 0.332 = 0.616$.
6. **Result: life $= 1/0.616 = 1.62$ years.** The half-load revolutions do
   slightly more damage than the full-load ones, though their stress is a quarter lower,
   because there are ten times as many. With measured sums at failure from 0.7
   to 2.2, the axle could crack in a little over a year; it should be
   inspected well before then, or redesigned.

## Example 2: the lower link of a tractor's three-point hitch

![CAD model of a tractor lower link: a forged bar with an eye at each end, the front eye attached to the tractor and the rear eye carrying the implement's hitch ball; a leader marks the fillet at the neck of the rear eye](figures/l25-ex2-tractor-lower-link.png)

*Lower link of a three-point hitch, which pulls a plow. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l25-ex2-tractor-lower-link.step)).*

**Given.** The link is forged from AISI 1045 hot-rolled steel,
$S_{ut} = 570$ MPa and $S_y = 310$ MPa ([Table A-20, p. 1074][TA-20]). At the
neck fillet $S_e = 110$ MPa with every Marin factor applied. Strain gauges on
a link pulling a plow, converted to local stress at the fillet with $K_f$
included, give the stresses for one hour of plowing:

| Event | $\sigma_{\min}$ (MPa) | $\sigma_{\max}$ (MPa) | Cycles per hour |
|---|---|---|---|
| steady draft | 30 | 130 | 3,000 |
| rock strikes | $-20$ | 280 | 20 |
| drops at the headland | $-60$ | 220 | 60 |

**Find.** The predicted life of the link in hours of plowing.

![S-N line on log axes from 499 MPa at one thousand cycles to the 110 MPa endurance limit at one million cycles, with the rock strikes at an equivalent 194 MPa meeting the line near 74,400 cycles, the headland drops at 163 MPa near 166,700 cycles, and the steady draft at 58 MPa below the endurance limit](figures/l25-ex2-sn.png)

*The three events on the link's S-N line, each plotted at its equivalent fully
reversed stress. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. $f$ for $S_{ut} = 570$ MPa (82.7 kpsi):
   $f = 1.06 - 2.8\times10^{-3}(82.7) + 6.9\times10^{-6}(82.7)^2 = 0.876$.
   Then $f S_{ut} = 499.3$ MPa, $a = 499.3^2/110 = 2267$ MPa, and
   $b = -\tfrac{1}{3}\log(499.3/110) = -0.2190$, so $1/b = -4.566$.
2. Steady draft: $\sigma_a = 50$ MPa, $\sigma_m = 80$ MPa,
   $\sigma_{ar} = 50/(1 - 80/570) = 58.2$ MPa, below $S_e$: no damage.
3. Rock strikes: $\sigma_a = 150$ MPa, $\sigma_m = 130$ MPa,
   $\sigma_{ar} = 150/(1 - 130/570) = 194.3$ MPa, and
   $N = (194.3/2267)^{-4.566} = 74\,400$ cycles.
4. Headland drops: $\sigma_a = 140$ MPa, $\sigma_m = 80$ MPa,
   $\sigma_{ar} = 140/(1 - 80/570) = 162.9$ MPa, and
   $N = (162.9/2267)^{-4.566} = 166\,700$ cycles.
5. Damage per hour:
   $\dfrac{20}{74\,400} + \dfrac{60}{166\,700} = 2.69\times10^{-4} + 3.60\times10^{-4} = 6.29\times10^{-4}$.
6. **Result: life $= 1/(6.29\times10^{-4}) = 1590$ hours of plowing.** The
   largest stress, 280 MPa, is below $S_y = 310$ MPa, so the link does not
   yield. The 3,000 steady-draft cycles an hour do nothing; the drops at the
   headland, which the operator controls, do more damage than the rocks.

## Check yourself

**1.** In Example 1, the crane is assigned lighter work, and the axle makes
only 2,500 revolutions a year at full load. What is the predicted life?

??? note "Answer"
    Damage per year $= 2500/17\,600 + 0.332 = 0.142 + 0.332 = 0.474$, so the
    life is $1/0.474 = 2.11$ years. Halving the full-load revolutions does
    not halve the damage: the half-load revolutions, which already did more
    of it, are unchanged.

**2.** In Example 1, the half-load work is done with lighter loads, which
lowers that duty's stress from 260 to 230 MPa; the other two duties are
unchanged. What is the predicted life?

??? note "Answer"
    $N_2 = (230/1356)^{-7.22} = 365\,000$, so the half-load damage drops to
    $50\,000/365\,000 = 0.137$, the yearly sum to $0.284 + 0.137 = 0.421$,
    and the life rises to 2.38 years. A 12 percent drop in stress cut that
    duty's damage by more than half: the exponent $1/b = -7.22$ magnifies
    every change in stress.

**3.** In Example 2, the steady-draft cycles are 150 times as many as the rock
strikes, yet they add nothing. When would you not trust that?

??? note "Answer"
    When a crack has already started from the large cycles, because a crack
    grows under cycles below $S_e$; when the part corrodes, which removes the
    endurance limit; or when $\sigma_{ar}$ is close to $S_e$, so that scatter
    in $S_e$ could put it above. Here $\sigma_{ar} = 58.2$ MPa is about half
    of $S_e$, so the conclusion holds until a crack is found, and an
    inspection plan should look for one.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| S-N line | $S_f = a N^b$, $a = \dfrac{(f S_{ut})^2}{S_e}$, $b = -\dfrac{1}{3}\log\dfrac{f S_{ut}}{S_e}$ | fatigue strength at $N$ cycles | steel, $10^3 \le N \le 10^6$ |
| Life at a stress | $N = \left(\dfrac{\sigma_{ar}}{a}\right)^{1/b}$ | cycles to failure at one level | $S_e < \sigma_{ar} < f S_{ut}$ |
| Equivalent fully reversed stress | $\sigma_{ar} = \dfrac{\sigma_a}{1 - \sigma_m/S_{ut}}$ | a fluctuating stress on the S-N line | $\sigma_m \ge 0$, Goodman |
| Miner's rule | $\displaystyle\sum_i \frac{n_i}{N_i} = 1$ at failure | life under several load levels | uncracked part; sums at failure scatter from 0.7 to 2.2 |
| Life in blocks | $\text{life} = 1\Big/\displaystyle\sum_i \frac{n_i}{N_i}$ per block | blocks (hours, years) to failure | the block repeats |

Symbols: $S_f$ fatigue strength (MPa), $N$ cycles to failure, $f$ fatigue
strength fraction at $10^3$ cycles, $a$ (MPa) and $b$ constants of the S-N
line, $\sigma_{ar}$ equivalent fully reversed stress (MPa), $n_i$ cycles at
level $i$, $N_i$ life at level $i$.

<!-- shigley-links -->
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
