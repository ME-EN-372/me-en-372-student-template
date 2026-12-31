# L26: Reliability and statistics in design

**Pre-class (required):** step through the
[L26 presentation](slides/l26-reliability-pre-class.html){target=_blank} and
read Shigley [§1-12, p. 18][S1-12], [§1-13, p. 22][S1-13] and
[§2-2, p. 46][S2-2]. The reliability factor $k_e$ is in [§6-9, p. 321][S6-9], with
its values in Table 6-4 (p. 329).

## What you already know

A factor of safety divides a strength by a stress, $n = S/\sigma$
([Shigley §1-11, p. 15][S1-11]). In Week 8 the Marin factors corrected the
endurance limit for a real part, with the reliability factor
$k_e = 1 - 0.08\,z_a$ read from Table 6-4. You have also seen that parts made
alike do not break at the same load or the same count. This lecture puts a
number on that scatter, and shows where $k_e$ comes from: **what fraction of
parts will fail?**

## The idea: strength and stress are distributions

A batch of parts has a spread of strengths, from the material and the way the
parts were made ([§2-2, p. 46][S2-2]), and the loads in service spread too. A
part fails when its stress exceeds its strength. The probability of that is
the **probability of failure** $p_f$, and the **reliability** is the fraction
that survives:

$$
R = 1 - p_f
$$

A designer needs $R$ for two reasons. Requirements are often written as a
reliability ("no more than one rung in a million bends"), and a factor of
safety cannot answer them, because it is a ratio of two means and ignores both
spreads. And a strength from a handbook is one point on a distribution: the
endurance limits of Chapter 6 ([§6-7, p. 314][S6-7]) are 50 percent values,
so half of all parts are weaker than the number you designed with.

## The equations

**The normal distribution.** A quantity $x$ with mean $\mu$ and standard
deviation $\hat\sigma$ is located on its distribution by the standard normal
variable

$$
z = \frac{x - \mu}{\hat\sigma}
$$

and $\Phi(z)$ is the fraction of the population below $x$. Read $\Phi$ from a
normal table, from a spreadsheet (`NORM.S.DIST(z, TRUE)`) or from Python
(`scipy.stats.norm.cdf(z)`). The inverse, the $z$ below which a given fraction
$p$ lies, is `NORM.S.INV(p)` or `scipy.stats.norm.ppf(p)`; without SciPy,
`statistics.NormalDist().cdf(z)` and `statistics.NormalDist().inv_cdf(p)`
do the same. Shigley writes a standard deviation with a hat,
$\hat\sigma$, so that it is never mistaken for a stress $\sigma$
([§1-12, p. 18][S1-12]).

**Strength against stress (interference).** For a strength $S$ and a stress
$\sigma$ that are both normal and independent, the margin $m = S - \sigma$ is
normal too, with

$$
\mu_m = \mu_S - \mu_\sigma
$$

$$
\hat\sigma_m = \sqrt{\hat\sigma_S^2 + \hat\sigma_\sigma^2}
$$

The part fails where $m < 0$. Zero margin lies $z$ standard deviations from
the mean margin, with $z$ negative ([§1-13, p. 22][S1-13]):

$$
z = -\frac{\mu_S - \mu_\sigma}{\sqrt{\hat\sigma_S^2 + \hat\sigma_\sigma^2}}
$$

$$
p_f = \Phi(z)
$$

$$
R = 1 - \Phi(z)
$$

Standard deviations add as squares, so the larger spread dominates.

**The design factor for a target reliability.** Divide the interference
equation through by $\mu_\sigma$. With the mean design factor
$\bar n = \mu_S/\mu_\sigma$ and the coefficients of variation
$C_S = \hat\sigma_S/\mu_S$ and $C_\sigma = \hat\sigma_\sigma/\mu_\sigma$:

$$
z = -\frac{\bar n - 1}{\sqrt{\bar n^2 C_S^2 + C_\sigma^2}}
$$

Solved for $\bar n$, it gives the design factor a target reliability needs
([§1-13, p. 22][S1-13]):

$$
\bar n = \frac{1 + \sqrt{1 - (1 - z^2 C_S^2)(1 - z^2 C_\sigma^2)}}{1 - z^2 C_S^2}
$$

**Parts in series.** When every one of $k$ parts must hold, and they fail
independently, the reliabilities multiply ([§1-12, p. 18][S1-12]):

$$
R = R_1 R_2 \cdots R_k
$$

**The reliability factor.** The endurance limit scatters with a standard
deviation of about 8 percent of its mean, so moving from the 50 percent value
to a reliability $R$ takes ([§6-9, p. 321][S6-9], Table 6-4, p. 329):

$$
k_e = 1 - 0.08\,z_a
$$

Here $z_a = -z$ is the size of the standard normal variable that leaves the
fraction $1 - R$ below it, a positive number: 3.09 for 99.9 percent, where
$z = -3.09$. Table 6-4 lists $k_e = 1.000$,
0.897, 0.868, 0.814, 0.753 and 0.702 for 50, 90, 95, 99, 99.9 and 99.99
percent.

**When they apply.** The interference equations assume normal, independent
strength and stress and one application of the load. A lognormal model, which
suits strengths that cannot go negative, changes the numbers but not the
method. For fatigue, put the reliability into the endurance limit with $k_e$.
Four letters on this page mean something else elsewhere in the course: here
$R$ is a reliability, not the radius of Mohr's circle; $C$ is a coefficient of
variation, not its center; $\hat\sigma$ is a standard deviation, not a
stress; and $m$ is a margin, not a mass (see the
[notation page](../../course/notation.md)).

## Example 1: an aluminum ladder rung

![CAD model of a section of an extension ladder: two aluminum C-channel rails and four round rungs, with a climber's foot load pressing down at the middle of one rung](figures/l26-ex1-ladder.png)

*A section of an aluminum extension ladder. Computer-aided design (CAD) model
and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l26-ex1-ladder.step)).*

**Given.** A beam calculation and a survey of climbers give the bending stress
at the middle of a rung when a climber steps on it: normal, with
$\mu_\sigma = 120$ MPa and $\hat\sigma_\sigma = 18$ MPa (climbers' weights and
how hard they step both vary). Lot tests of the rung extrusion give its yield
strength: normal, with $\mu_S = 200$ MPa and $\hat\sigma_S = 12$ MPa. The two
are independent.

**Find.** The fraction of steps that bend a rung permanently, and the mean
design factor that would make it one in a million.

![Left: the stress density centered at 120 MPa and the narrower strength density centered at 200 MPa. Right: the margin density centered at 80 MPa with standard deviation 21.6 MPa, and the vertical line at zero margin, 3.70 standard deviations below its mean](figures/l26-ex1-interference.png)

*Stress, strength and the margin between them. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Mean design factor: $\bar n = \mu_S/\mu_\sigma = 200/120 = 1.67$.
2. Margin: $\mu_m = 200 - 120 = 80\ \text{MPa}$ and
   $\hat\sigma_m = \sqrt{12^2 + 18^2} = 21.6\ \text{MPa}$.
3. $z = -\mu_m/\hat\sigma_m = -80/21.6 = -3.70$.
4. $p_f = \Phi(-3.70) = 1.09 \times 10^{-4}$, so $R = 0.99989$: about one step
   in 9200 bends a rung.
5. For one in a million, $R = 0.999999$ and $z = -4.75$. With
   $C_S = 12/200 = 0.06$ and $C_\sigma = 18/120 = 0.15$, the design-factor
   equation gives $\bar n = 1.89$.
6. **Result: $R = 0.99989$ now; one in a million needs $\bar n = 1.89$**, a
   mean strength of $1.89(120) = 227$ MPa if the strength's spread grows with
   its mean ($C_S$ stays 0.06, so $\hat\sigma_S = 13.6$ MPa; with the spread
   held at 12 MPa, 227 MPa gives about 4 failures in 10 million, better than
   the target), or a larger section modulus that
   lowers the mean stress to $200/1.89 = 106$ MPa (a larger section modulus
   scales the mean and the spread of the stress together, so $C_\sigma$ stays
   0.15). The stress
   spread, 18 MPa, does more harm than the strength spread, 12 MPa, because
   the spreads add as squares.

## Example 2: a street-sign arm in gusting wind

![CAD model of a street sign: a dark steel pole, a steel tube arm clamped to it and cantilevered to the right, a tie rod from the top of the pole to the arm, and a green sign hanging from the arm, with gusting wind pushing on the sign](figures/l26-ex2-sign-arm.png)

*A sign arm clamped to its pole. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l26-ex2-sign-arm.step)).*

**Given.** The arm is a steel tube, 76 mm outside diameter with a 4 mm wall,
clamped to the pole at its root. A tie rod carries the sign's weight. The sign
hangs from two hinged hangers, so the wind's push reaches the arm at its
underside, 38 mm below the tube's axis, and on average 1.3 m out from the
clamp. The push twists the arm with about 3 percent of the moment with which
it bends it, which raises the von Mises stress by well under 1 percent, so the
twist is neglected. The bending moment at the root cycles between 180 N m and
720 N m as gusts pass. The fatigue stress-concentration factor at the clamp is
$K_f = 2.2$, applied to the alternating and the midrange stress. The tube is
AISI 1020 cold-drawn steel, $S_{ut} = 470$ MPa and $S_y = 390$ MPa
([Table A-20, p. 1074][TA-20]), and its endurance limit at 50 percent
reliability, with the surface, size and load factors applied, is
$S_e = 164$ MPa.

**Find.** The fatigue factor of safety by the modified Goodman criterion at 50
percent and at 99.9 percent reliability.

**Solution.**

1. Section modulus:
   $I = \dfrac{\pi(76^4 - 68^4)}{64} = 588\,100\ \text{mm}^4$, and with
   $c = 38$ mm, $I/c = 15\,480\ \text{mm}^3$.
2. Nominal stresses: $\sigma_{\min} = 180\,000/15\,480 = 11.6\ \text{MPa}$
   and $\sigma_{\max} = 720\,000/15\,480 = 46.5\ \text{MPa}$.
3. With $K_f$ ([§6-11, p. 337][S6-11]):
   $\sigma_a = 2.2\,\dfrac{46.5 - 11.6}{2} = 38.4\ \text{MPa}$ and
   $\sigma_m = 2.2\,\dfrac{46.5 + 11.6}{2} = 64.0\ \text{MPa}$.
4. At 50 percent, by the modified Goodman criterion ([§6-13, p. 345][S6-13]):
   $\dfrac{1}{n_f} = \dfrac{38.4}{164} + \dfrac{64.0}{470}$, so $n_f = 2.70$.
5. At 99.9 percent, $z_a = 3.09$ and $k_e = 1 - 0.08(3.09) = 0.753$, as in
   Table 6-4. Then $k_e S_e = 0.753(164) = 123.5$ MPa and
   $\dfrac{1}{n_f} = \dfrac{38.4}{123.5} + \dfrac{64.0}{470}$, so
   $n_f = 2.24$.
6. First-cycle yield: $n_y = S_y/(\sigma_a + \sigma_m) = 390/102.4 = 3.81$, so
   fatigue governs.
7. **Result: $n_f = 2.70$ at 50 percent and 2.24 at 99.9 percent.** Both are
   correct; they answer different questions, so report the factor with its
   reliability. The reliability factor cut $S_e$ by 25 percent but $n_f$ by
   only 17 percent, because $k_e$ changes only the alternating term, and the
   midrange term is more than a third of $1/n_f$.

![Modified Goodman diagram: the 50 percent line from 164 MPa to 470 MPa, the 99.9 percent line from 123.5 MPa, the first-cycle yield line at 390 MPa, and the load line from the origin through the operating point at a midrange stress of 64.0 MPa and an alternating stress of 38.4 MPa](figures/l26-ex2-goodman.png)

*Goodman lines at the two reliabilities. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** A conveyor runs on 40 identical idler bearings, and the line stops
when any one of them fails. The bearings fail independently. For the line to
run a year with $R = 0.95$, what reliability over that year must each bearing
have?

??? note "Answer"
    The bearings are in series, so $R_b^{40} = 0.95$ and
    $R_b = 0.95^{1/40} = 0.9987$. Each bearing must be far more reliable than
    the line: with $R_b = 0.995$, the line would reach only
    $0.995^{40} = 0.82$.

**2.** In Example 1, better process control halves both spreads, to 6 MPa and
9 MPa, with the same means. What happens to $\bar n$ and to $p_f$?

??? note "Answer"
    $\bar n$ stays 1.67, because the means did not change. The margin's
    spread halves to 10.8 MPa, so $z = -80/10.8 = -7.40$ and $p_f$ falls to
    about $7 \times 10^{-14}$. The factor of safety cannot see this change;
    the reliability can.

**3.** A supplier quotes an endurance limit at 90 percent reliability. You
need 99.9 percent. By what factor do you multiply the quoted value?

??? note "Answer"
    The quoted value already contains $k_e = 0.897$, so multiply by
    $0.753/0.897 = 0.839$. Multiplying by 0.753 alone would count the first
    90 percent twice.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Standard normal variable | $z = \dfrac{x - \mu}{\hat\sigma}$ | where a value sits on its distribution; $\Phi(z)$ is the fraction below it | $x$ is normally distributed |
| Reliability | $R = 1 - p_f$ | the fraction of parts that survive | always |
| Interference | $z = -\dfrac{\mu_S - \mu_\sigma}{\sqrt{\hat\sigma_S^2 + \hat\sigma_\sigma^2}}$, $R = 1 - \Phi(z)$ | reliability from the means and spreads of strength and stress | both normal and independent; one application of the load |
| Mean design factor for a target | $\bar n = \dfrac{1 + \sqrt{1 - (1 - z^2 C_S^2)(1 - z^2 C_\sigma^2)}}{1 - z^2 C_S^2}$ | the ratio of means a target reliability needs | as above, with $C = \hat\sigma/\mu$ for each |
| Parts in series | $R = R_1 R_2 \cdots R_k$ | a system that fails when any one part fails | the parts fail independently |
| Reliability factor | $k_e = 1 - 0.08\,z_a$, with $z_a = -z > 0$ | the endurance limit at a reliability above 50 percent | fatigue, with the 8 percent scatter of Table 6-4 |

Symbols: $\mu$ mean, $\hat\sigma$ standard deviation, $z$ standard normal
variable, $\Phi$ its cumulative distribution, $p_f$ probability of failure,
$R$ reliability, $S$ strength, $\sigma$ stress, $m$ margin, $\bar n$ mean
design factor, $C$ coefficient of variation, $z_a = -z$ the positive standard
normal variable of the reliability asked for, $k_e$ reliability factor. Shigley
[§1-12, p. 18][S1-12], [§1-13, p. 22][S1-13] and [§6-9, p. 321][S6-9].

<!-- shigley-links -->
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S1-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/56[data-uuid-17c146aefb0e4d8c8bc4215ff068ebb4]!/4
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S2-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/76[data-uuid-1b7286ba3db04ca091e8d596900bda9c]!/4
[S6-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
