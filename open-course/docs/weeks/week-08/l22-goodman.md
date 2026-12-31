# L22: Fluctuating stresses and the Goodman diagram

**Pre-class (required):** step through the
[L22 presentation](slides/l22-goodman-pre-class.html){target=_blank} and read
Shigley [§6-11, p. 337][S6-11], [§6-12, p. 339][S6-12] and
[§6-13, p. 345][S6-13].

## What you already know

[Lecture 20](l20-fatigue-sn-curves.md) rated fatigue with fully reversed
stress, which swings equally either side of zero, and
[Lecture 21](l21-marin-notch.md) found a part's endurance limit $S_e$ and the
factor $K_f$ for a notch. Most parts do not swing about zero: a parked
trailer's weight already bends its springs, and a preloaded bolt is always in
tension. This lecture handles a stress that swings about a mean.

## The idea: split the cycle into a mean and an amplitude

Any stress that repeats between the same two values is a **midrange (mean)
stress** $\sigma_m$ with an **alternating stress** (amplitude) $\sigma_a$ on
top ([§6-11, p. 337][S6-11]). A tensile mean holds fatigue cracks open for
more of each cycle, so the part survives a smaller amplitude than it would
about zero; a compressive mean, such as the surface stress left by shot
peening, helps.

Plot each cycle as a point with $\sigma_m$ across and $\sigma_a$ up. Shigley
calls this plane the fluctuating-stress diagram ([§6-12, p. 339][S6-12]). The
**modified Goodman line** joins $S_e$ on the amplitude axis (no mean) to
$S_{ut}$ on the mean axis (a steady load): points below it have an infinite
life. A second line, the **Langer line** $\sigma_a + \sigma_m = S_y$, marks
yielding on the first cycle, which Goodman alone can miss for a large mean.

A designer needs the diagram whenever a part carries a steady load and a
repeated one together: springs, bolts, shafts with a steady axial load, and
most structures under their own weight.

## The equations

**Mean and amplitude** of a cycle between $\sigma_{\max}$ and $\sigma_{\min}$
([§6-11, p. 337][S6-11]):

$$
\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}
$$

$$
\sigma_a = \left|\frac{\sigma_{\max} - \sigma_{\min}}{2}\right|
$$

**Modified Goodman factor of safety**, when $\sigma_a$ and $\sigma_m$ grow
together under an overload ([§6-12, p. 339][S6-12] and
[§6-13, p. 345][S6-13]):

$$
\frac{1}{n_f} = \frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}}
$$

**Largest amplitude at a fixed mean**, when only the amplitude can grow (a
parked weight that does not change, with rougher roads):

$$
\sigma_{a,\text{allow}} = S_e\left(1 - \frac{\sigma_m}{S_{ut}}\right)
$$

**First-cycle yield (Langer)** ([§6-12, p. 339][S6-12]):

$$
n_y = \frac{S_y}{\sigma_a + \sigma_m}
$$

Here $\sigma_{\max}$ and $\sigma_{\min}$ are the largest and smallest stress
in the cycle (tension positive); $\sigma_m$ the midrange stress; $\sigma_a$
the alternating stress; $S_e$ the endurance limit of the part, with all its
Marin factors; $S_{ut}$ and $S_y$ the ultimate and yield strengths; $n_f$ the
fatigue factor of safety; $\sigma_{a,\text{allow}}$ the largest amplitude for
an infinite life at the given mean; and $n_y$ the factor of safety against
first-cycle yield.

**When they apply.** For a tensile mean ($\sigma_m \ge 0$) and an infinite
life. At a notch, multiply both $\sigma_a$ and $\sigma_m$ by $K_f$, as
Shigley's examples in [§6-12][S6-12] do. Report the smaller of $n_f$ and $n_y$.
For a compressive mean, Shigley takes the amplitude limit as $S_e$ itself
([§6-12][S6-12]); this course's problems use a tensile mean. Shigley also
compares the Soderberg line (to $S_y$ instead of $S_{ut}$, more conservative)
and the Gerber parabola (less conservative) in [§6-13, p. 345][S6-13]; this
course uses Goodman.

## Example 1: a trailer's leaf spring

![CAD model of a trailer leaf spring: a stack of five curved steel leaves held by a center bolt and two U-bolts on an axle seat, with a rolled eye at each end of the main leaf](figures/l22-ex1-leaf-spring.png)

*Leaf spring with its center clamp and eyes. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l22-ex1-leaf-spring.step)).*

**Given.** On a utility trailer, the trailer's parked weight bends the main
leaf of each spring so that its bottom face, next to the center clamp, carries
420 MPa of tension. Bumps on the road swing that stress by 120 MPa either way.
The spring steel has $S_{ut} = 1400$ MPa and $S_y = 1250$ MPa (the supplier's
minimums), and fatigue tests of leaves from this supplier, shot-peened as
fitted, give $S_e = 330$ MPa.

**Find.** The fatigue factor of safety if the trailer is overloaded (the mean
and the amplitude grow together), the factor on the bumps alone if the load
stays the same and the road gets rougher, and the first-cycle yield check.

**Solution.**

1. $\sigma_{\max} = 420 + 120 = 540\ \text{MPa}$ and
   $\sigma_{\min} = 420 - 120 = 300\ \text{MPa}$, so
   $\sigma_m = \dfrac{540 + 300}{2} = 420\ \text{MPa}$ and
   $\sigma_a = \dfrac{540 - 300}{2} = 120\ \text{MPa}$.
2. Goodman: $\dfrac{1}{n_f} = \dfrac{120}{330} + \dfrac{420}{1400} = 0.364 + 0.300 = 0.664$,
   so $n_f = 1.51$.
3. Fixed mean: $\sigma_{a,\text{allow}} = 330\left(1 - \dfrac{420}{1400}\right) = 231\ \text{MPa}$,
   so the bumps can grow $231/120 = 1.93$ times.
4. Langer: $n_y = \dfrac{1250}{120 + 420} = 2.31$.

![Goodman diagram for the leaf: the line from 330 MPa on the amplitude axis to 1400 MPa on the mean axis, the Langer line from 1250 to 1250, the operating point at a mean of 420 and an amplitude of 120 MPa, a load line from the origin through it reaching the Goodman line at 1.51 times, and a vertical line at the fixed mean reaching it at 231 MPa](figures/l22-ex1-goodman.png)

*The leaf's operating point, with the two ways an overload can grow. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Critical result:** $n_f = 1.51$ for an overloaded trailer and 1.93 on the
bumps alone; $n_y = 2.31$, so fatigue governs. A heavier parked load lowers
the bumps the spring can survive, which is why a trailer's rated load matters
even on a smooth road. As a check, the point
$(1.51 \times 420,\ 1.51 \times 120) = (634,\ 181)$ MPa satisfies
$181/330 + 634/1400 = 1.00$.

## Example 2: the sucker rod of an oil-well pump

![CAD model of a beam pumping unit: a walking beam on a post with a horsehead at one end, the polished rod hanging from the horsehead into the wellhead, and below ground a section of the rod string inside the well tubing](figures/l22-ex2-sucker-rod.png)

*Beam pumping unit and the top of the rod string. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l22-ex2-sucker-rod.step)).*

**Given.** A beam pumping unit lifts oil with a string of steel sucker rods,
22 mm in diameter. At the top rod the axial load cycles between 48 kN on the
upstroke (rods plus fluid) and 20 kN on the downstroke (rods alone), always in
tension. The rod steel has $S_{ut} = 800$ MPa and $S_y = 620$ MPa, and the rod
body keeps its hot-rolled surface. The well is at room temperature and free of
corrosion, and a broken rod string takes days to recover, so the designers
want 99 percent reliability.

**Find.** The fatigue and first-cycle yield factors of safety of the rod body.

**Solution.**

1. $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (22\ \text{mm})^2}{4} = 380.1\ \text{mm}^2$, so
   $\sigma_{\max} = \dfrac{48\,000}{380.1} = 126.3\ \text{MPa}$ and
   $\sigma_{\min} = \dfrac{20\,000}{380.1} = 52.6\ \text{MPa}$.
2. $\sigma_m = 89.4\ \text{MPa}$ and $\sigma_a = 36.8\ \text{MPa}$.
3. Marin factors: $S_e' = 0.5(800) = 400$ MPa; hot-rolled,
   $k_a = 38.6(800)^{-0.650} = 0.501$; axial, $k_b = 1$ and $k_c = 0.85$;
   room temperature, $k_d = 1$; 99 percent, $k_e = 0.814$. So
   $S_e = (0.501)(1)(0.85)(1)(0.814)(400) = 138.6\ \text{MPa}$.
4. Goodman: $\dfrac{1}{n_f} = \dfrac{36.8}{138.6} + \dfrac{89.4}{800} = 0.2655 + 0.1118 = 0.3773$,
   so $n_f = 2.65$.
5. Langer: $n_y = \dfrac{620}{126.3} = 4.91$.

![Goodman diagram for the rod: the line from 138.6 MPa on the amplitude axis to 800 MPa on the mean axis, the Langer line from 620 to 620, and the operating point at a mean of 89.4 and an amplitude of 36.8 MPa, with a load line from the origin through it](figures/l22-ex2-goodman.png)

*The rod body's operating point. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Critical result:** $n_f = 2.65$ and $n_y = 4.91$ in the rod body; fatigue
governs. Rods usually break instead at the threaded pin ends or where
corrosion pits the surface: a corroded steel has no endurance limit, and
these factors no longer hold. As a check, $\sigma_a + \sigma_m = 126.2$ MPa
$= \sigma_{\max}$, within rounding.

## Check yourself

**1.** The trailer of Example 1 is loaded 20 percent heavier, so the mean
rises to 504 MPa while the bumps stay at 120 MPa. What is $n_f$ now?

??? note "Answer"
    $1/n_f = 120/330 + 504/1400 = 0.364 + 0.360 = 0.724$, so $n_f = 1.38$,
    down from 1.51.

**2.** Apply the Soderberg line, $1/n_f = \sigma_a/S_e + \sigma_m/S_y$, to
Example 2. Is it larger or smaller than the Goodman value, and why?

??? note "Answer"
    $1/n_f = 36.8/138.6 + 89.4/620 = 0.266 + 0.144 = 0.410$, so
    $n_f = 2.44$, smaller than 2.65: Soderberg ends the line at $S_y$, which
    is below $S_{ut}$, so every mean stress costs more.

**3.** A rotating shaft carries a fully reversed stress with no mean. Do the
Goodman, Soderberg and Gerber lines give different factors of safety?

??? note "Answer"
    No. All three meet the amplitude axis at $S_e$, so each gives
    $n_f = S_e/\sigma_a$. They differ only when there is a mean stress.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Midrange stress | $\sigma_m = \dfrac{\sigma_{\max} + \sigma_{\min}}{2}$ | the steady part of a cycle | any constant-amplitude cycle |
| Alternating stress | $\sigma_a = \left\lvert\dfrac{\sigma_{\max} - \sigma_{\min}}{2}\right\rvert$ | the swing, half the range | any constant-amplitude cycle |
| Modified Goodman | $\dfrac{1}{n_f} = \dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_{ut}}$ | fatigue factor of safety | infinite life, $\sigma_m \ge 0$, mean and amplitude grow together |
| Fixed-mean limit | $\sigma_{a,\text{allow}} = S_e(1 - \sigma_m/S_{ut})$ | largest amplitude at a set mean | the mean cannot change |
| Langer yield | $n_y = \dfrac{S_y}{\sigma_a + \sigma_m}$ | yield on the first cycle | always checked beside Goodman |

Symbols: $\sigma_{\max}$, $\sigma_{\min}$ largest and smallest stress;
$\sigma_m$ midrange stress; $\sigma_a$ alternating stress; $S_e$ endurance
limit of the part; $S_{ut}$, $S_y$ ultimate and yield strengths; $n_f$, $n_y$
factors of safety against fatigue and against first-cycle yield. All are in
Shigley [§6-11 to §6-13, pp. 337 to 353][S6-11].

<!-- shigley-links -->
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
