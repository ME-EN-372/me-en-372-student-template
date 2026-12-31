# L32: Review, from stress state to fatigue life

**Pre-class (required):** step through the
[L32 presentation](slides/l32-exam-review-pre-class.html){target=_blank}, which
follows one bicycle crank spindle through every step on this page. Exam 2 is
cumulative: besides the chain on this page, it covers the pressure vessels,
press and shrink fits and curved beams of Weeks 10 and 11, which this review
does not repeat. Its window is on the [Week 12 page](index.md), and the
[assessments page](../../assessments/index.md) has the course's rubrics.

## What you already know

Every tool on this page has been taught: the stress at a point and Mohr's
circle ([Week 1](../week-01/index.md); Shigley [§3-6, p. 102][S3-6] and
[§3-7, p. 109][S3-7]), stress concentration ([Week 3](../week-03/index.md);
[§3-13, p. 136][S3-13]), the static failure theories
([Weeks 6 and 7](../week-07/index.md); [§5-4, p. 259][S5-4],
[§5-5, p. 261][S5-5] and [§5-9, p. 275][S5-9]), and fatigue, from the
endurance limit to cumulative damage ([Weeks 8](../week-08/index.md) and
[9](../week-09/index.md); [§6-8, p. 316][S6-8] to [§6-17, p. 363][S6-17]).
This lecture puts them in one order, so that each step's result is the next
step's input.

## The idea: one chain from the load to the life

Each step makes one decision.

1. **Load to internal forces.** The free body and the moment diagram give
   $F$, $M$ and $T$ at each section, and decide **which section** to check.
2. **Internal forces to stresses.** Axial, bending and torsional stresses
   peak at different points; their signs decide **which point** of the
   section is worst.
3. **Stresses to the stress state.** Mohr's circle gives the in-plane
   principal stresses $\sigma_A$ and $\sigma_B$. Ordered with the free
   surface's zero as $\sigma_1 \ge \sigma_2 \ge \sigma_3$, they decide the
   largest shear stress.
4. **Stress state to a static factor of safety.** The material decides the
   theory: distortion energy (or maximum shear stress) for a ductile metal,
   Coulomb-Mohr for a brittle one ([§5-11, p. 278][S5-11]).
5. **Fluctuating stress to a fatigue factor of safety.** If the stress
   repeats, split it into alternating and midrange parts, raise them by the
   fatigue stress-concentration factors, and compare them with the endurance
   limit and the ultimate strength on the Goodman line. If some blocks of
   cycles are above the endurance limit, Miner's rule adds up the fraction of
   life each one uses.

A part that passes step 4 can still fail at step 5. The two answers come
from different properties ($S_y$ against $S_e$ and $S_{ut}$), and a notch
matters far more in fatigue than in a static check of a ductile part.

## The equations

On the surface of a round shaft of diameter $d$, an axial force $F$, a bending
moment $M$ and a torque $T$ give ([§3-9, p. 112][S3-9],
[§3-10, p. 114][S3-10], [§3-12, p. 126][S3-12])

$$
\sigma = \frac{F}{A} \pm \frac{32M}{\pi d^3}, \qquad
\tau = \frac{16T}{\pi d^3}.
$$

For a plane stress state with $\sigma_y = 0$ ([§3-6, p. 102][S3-6]):

$$
C = \frac{\sigma_x}{2}, \qquad
R = \sqrt{\left(\frac{\sigma_x}{2}\right)^2 + \tau_{xy}^2}, \qquad
\sigma_A, \sigma_B = C \pm R, \qquad
\tau_{max} = \frac{\sigma_1 - \sigma_3}{2}.
$$

Distortion energy and maximum shear stress ([§5-5, p. 261][S5-5],
[§5-4, p. 259][S5-4]):

$$
\sigma' = \sqrt{\sigma_x^2 + 3\tau_{xy}^2}, \qquad
n = \frac{S_y}{\sigma'} \quad\text{or}\quad n = \frac{S_y}{\sigma_1 - \sigma_3}.
$$

Fatigue ([§6-9, p. 321][S6-9], [§6-10, p. 332][S6-10],
[§6-13, p. 345][S6-13], [§6-16, p. 359][S6-16]):

$$
K_f = 1 + q(K_t - 1), \qquad q = \frac{1}{1 + \sqrt{a}/\sqrt{r}}, \qquad
S_e = k_a k_b k_c k_d k_e k_f\, S_e',
$$

$$
\sigma_a' = \sqrt{(K_f\sigma_a)^2 + 3(K_{fs}\tau_a)^2}, \qquad
\sigma_m' = \sqrt{(K_f\sigma_m)^2 + 3(K_{fs}\tau_m)^2}, \qquad
\frac{1}{n_f} = \frac{\sigma_a'}{S_e} + \frac{\sigma_m'}{S_{ut}}.
$$

Here $q$ is the notch sensitivity, $r$ the notch radius, and $\sqrt{a}$ the
Neuber constant of the material, in $\sqrt{\text{in}}$ with $r$ in inches;
for steel ([§6-10, p. 332][S6-10]), with $S_{ut}$ in kpsi,

$$
\sqrt{a} = 0.246 - 3.08(10^{-3})S_{ut} + 1.51(10^{-5})S_{ut}^2 - 2.67(10^{-8})S_{ut}^3
$$

in bending, and $0.190 - 2.51(10^{-3})S_{ut} + 1.35(10^{-5})S_{ut}^2 - 2.67(10^{-8})S_{ut}^3$
in torsion. $K_{ts}$ and $K_{fs}$ are the torsional factors. $S_e'$ is the
rotating-beam endurance limit, $0.5S_{ut}$ for steels up to 1400 MPa
([§6-8, p. 316][S6-8]), and $k_a$ to $k_f$ are the Marin factors. Miner's rule
([§6-17, p. 363][S6-17]) sums the damage $D = \sum n_i/N_i$, where $n_i$
cycles are applied at a level whose life is $N_i$; failure is predicted at
$D = 1$.

## Example 1: an outboard motor's propeller shaft, checked against yield

![CAD model of a small outboard motor's lower unit: the gearcase with its torpedo and skeg, the 20 mm propeller shaft leaving the gearcase at the aft bearing, labeled section S, and a three-blade propeller on its hub](figures/l32-ex1-outboard-shaft.png)

*The lower unit of a small outboard motor. CAD model and render:
[make_l32_figures.py](figures/make_l32_figures.py)
([STEP file](figures/l32-ex1-outboard-shaft.step)).*

**Given.** At section S, where the propeller shaft leaves the aft bearing of
the gearcase, the shaft is solid and $d = 20$ mm. At full throttle in a hard
turn it carries a torque $T = 60$ N m, the propeller's thrust
$F = 1.5$ kN in compression (the propeller pushes the shaft forward into the
thrust bearing), and a bending moment $M = 20$ N m from the propeller's side
force and weight. Steel AISI 1040 cold drawn, $S_y = 490$ MPa
([Table A-20, p. 1074][TA-20]). Stress concentration is not counted in this
static check of a ductile steel.

**Find.** The worst point of section S, its principal stresses and largest
shear stress, and the factor of safety against yield by distortion energy
and by maximum shear stress.

**Solution.**

1. Stresses. $A = \pi d^2/4 = 314.2$ mm², so the thrust gives
   $F/A = 1500/314.2 = 4.77$ MPa in compression. Bending gives
   $32M/(\pi d^3) = 32(20 \times 10^3\ \text{N mm})/[\pi(20\ \text{mm})^3] = 25.46$ MPa,
   and torsion $\tau = 16(60 \times 10^3)/[\pi(20)^3] = 38.20$ MPa.
2. Worst point: on the side where bending compresses the shaft, so the two
   normal stresses add: $\sigma_x = -4.77 - 25.46 = -30.24$ MPa, with
   $\tau_{xy} = 38.20$ MPa. On the opposite side $\sigma_x = +20.69$ MPa,
   checked in step 6.
3. Mohr's circle: $C = -30.24/2 = -15.12$ MPa and
   $R = \sqrt{15.12^2 + 38.20^2} = 41.08$ MPa, so
   $\sigma_A = -15.12 + 41.08 = 25.96$ MPa and
   $\sigma_B = -15.12 - 41.08 = -56.20$ MPa.
4. Ordered with the surface's zero: $\sigma_1 = 25.96$, $\sigma_2 = 0$,
   $\sigma_3 = -56.20$ MPa, and $\tau_{max} = (25.96 + 56.20)/2 = 41.08$ MPa.
5. Distortion energy:
   $\sigma' = \sqrt{30.24^2 + 3(38.20)^2} = 72.7$ MPa and
   $n = 490/72.7 = 6.74$. Maximum shear stress:
   $n = 490/(25.96 + 56.20) = 490/82.16 = 5.96$.
6. The other side: $\sigma' = \sqrt{20.69^2 + 3(38.20)^2} = 69.3$ MPa, lower,
   so the compression side is the worst point, by 5 percent.

Sanity check: both factors lie between 1 and 10, and maximum shear stress
comes out lower than distortion energy, as it always does, by about
11 percent here. The torque supplies most of $\sigma'$. The shaft turns, so its bending
stress alternates every revolution; this static check is the first step,
and the fatigue check of Example 2 comes next.

## Example 2: a table-saw arbor, checked in fatigue

![CAD model of a table-saw arbor: the 254 mm blade overhung beyond bearing A, the shaft running to bearing B, a shoulder fillet just inboard of bearing B, and the V-belt pulley overhung beyond bearing B](figures/l32-ex2-saw-arbor.png)

*The arbor of a 254 mm (10 in) table saw. CAD model and render:
[make_l32_figures.py](figures/make_l32_figures.py)
([STEP file](figures/l32-ex2-saw-arbor.step)).*

**Given.** The arbor runs in two ball bearings whose centers are 102 mm
apart. The V-belt pulley is overhung 25 mm beyond bearing B, and the belt
pulls on it with $F = 600$ N (both strands together, in one direction). The
blade is outboard of bearing A, so the torque passes the fillet; the blade's
forces are small next to the belt pull and are neglected. At full
load the arbor carries a steady torque $T = 3.0$ N m. The section checked is
the shoulder fillet 10 mm inboard of bearing B, where the shaft steps from
$d = 20$ mm to $D = 24$ mm with a fillet radius $r = 1.6$ mm, so $D/d = 1.2$
and $r/d = 0.08$. At those ratios $K_t = 1.72$ in bending and
$K_{ts} = 1.41$ in torsion (Figures A-15-9 and A-15-8 in
[Table A-15, p. 1060][TA-15]). Steel AISI 1045 cold drawn,
$S_{ut} = 630$ MPa and $S_y = 530$ MPa ([Table A-20, p. 1074][TA-20]),
machined, so $k_a = aS_{ut}^{\,b}$ with $a = 3.04$ MPa and $b = -0.217$
(Table 6-2 in [§6-9, p. 321][S6-9]). Size factor
$k_b = (d/7.62)^{-0.107}$ with $d$ in mm; $k_c = k_d = k_e = k_f = 1$
(bending, room temperature, 50 percent reliability, no other effects).

**Find.** The fatigue factor of safety at the fillet by the Goodman
criterion, and the factor of safety against yielding on the first cycle.

**Solution.**

1. Moment at the fillet. Moments about bearing B give the reaction at
   bearing A, $R_A = F(25)/102 = 147.06$ N, and the moment at the fillet,
   92 mm from A, is $M = (147.06\ \text{N})(92\ \text{mm}) = 13\,529$ N mm.
2. Stresses. The belt pulls in one direction while the shaft turns, so a
   point on the fillet sees fully reversed bending:
   $\sigma_a = 32(13\,529)/[\pi(20)^3] = 17.23$ MPa and $\sigma_m = 0$. The
   torque is steady: $\tau_m = 16(3000)/[\pi(20)^3] = 1.910$ MPa and
   $\tau_a = 0$.
3. Notch sensitivity. $S_{ut} = 630$ MPa $= 91.4$ kpsi gives
   $\sqrt{a} = 0.0703\ \sqrt{\text{in}}$ in bending and $0.0530$ in torsion,
   and $r = 1.6$ mm $= 0.0630$ in. Then
   $q = 1/(1 + 0.0703/\sqrt{0.0630}) = 0.781$ and $q_s = 0.826$, so
   $K_f = 1 + 0.781(0.72) = 1.56$ and $K_{fs} = 1 + 0.826(0.41) = 1.34$.
4. Endurance limit. $S_e' = 0.5(630) = 315$ MPa,
   $k_a = 3.04(630)^{-0.217} = 0.751$ and
   $k_b = (20/7.62)^{-0.107} = 0.902$, so
   $S_e = (0.751)(0.902)(315) = 213$ MPa.
5. Von Mises stresses:
   $\sigma_a' = K_f\sigma_a = (1.56)(17.23) = 26.9$ MPa and
   $\sigma_m' = \sqrt{3}K_{fs}\tau_m = \sqrt{3}(1.34)(1.910) = 4.43$ MPa.
6. Goodman: $1/n_f = 26.9/213 + 4.43/630 = 0.133$, so $n_f = 7.5$.
7. First-cycle yield:
   $\sigma'_{max} = \sqrt{(K_f\sigma_a)^2 + 3(K_{fs}\tau_m)^2} = \sqrt{26.9^2 + 4.43^2} = 27.3$ MPa,
   so $n_y = 530/27.3 = 19.4$.

Sanity check: fatigue governs, with a factor of safety less than half the
one against yield, which is the usual result for a turning shaft with a
notch. Both are comfortably above 1. A small arbor like this one is sized by
its stiffness and its bearings more than by its strength.

## Check yourself

**1.** In Example 1, $\tau_{max}$ came out equal to the radius $R$ of Mohr's
circle. Show that this holds at every point on the surface of a shaft,
whatever axial, bending and torsional loads it carries.

??? note "Answer"
    On the surface $\sigma_y = 0$, so
    $\sigma_A\sigma_B = (C + R)(C - R) = C^2 - R^2 = -\tau_{xy}^2$, which is
    never positive. The two in-plane principal stresses have opposite signs,
    so the free surface's zero lies between them: $\sigma_1 = \sigma_A$,
    $\sigma_3 = \sigma_B$ and $\tau_{max} = (\sigma_A - \sigma_B)/2 = R$. In
    Example 1, $(25.96)(-56.20) = -1459$ and $38.20^2 = 1459$.

**2.** A second belt is added to the saw of Example 2, and the belt pull
doubles to 1200 N with the same torque. What are the new factors of safety
in fatigue and against first-cycle yield?

??? note "Answer"
    The moment and $\sigma_a'$ double, to $53.8$ MPa, and $\sigma_m'$ stays
    4.43 MPa. Goodman gives $1/n_f = 53.8/213 + 4.43/630$, so
    $n_f = 3.85$: a little more than half of 7.5, because the steady torsion
    term does not double. Against yield,
    $\sigma'_{max} = \sqrt{53.8^2 + 4.43^2} = 54.0$ MPa and
    $n_y = 530/54.0 = 9.8$.

**3.** One block of a steel shaft's duty is $10^4$ cycles at a stress whose
life on its S-N line is $5 \times 10^4$ cycles, $10^5$ cycles at one whose
life is $10^6$ cycles, and $10^7$ cycles below its endurance limit. By
Miner's rule, what fraction of its life does one block use, and how many
blocks will it last?

??? note "Answer"
    $D = 10^4/(5 \times 10^4) + 10^5/10^6 + 0 = 0.2 + 0.1 = 0.3$ per block,
    so about $1/0.3 = 3.3$ blocks. The $10^7$ cycles below the endurance
    limit add nothing, which is why the turns of the arbor in Example 2 never
    enter a damage sum. Miner's rule also ignores the order of the blocks,
    so $D = 1$ is an estimate of the life, not a guarantee
    ([§6-17, p. 363][S6-17]).

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Stresses on a shaft's surface, [§3-10, p. 114][S3-10], [§3-12, p. 126][S3-12] | $\sigma = \dfrac{F}{A} \pm \dfrac{32M}{\pi d^3}$, $\tau = \dfrac{16T}{\pi d^3}$ | the stress element at the worst point | solid round section; nominal stresses |
| Mohr's circle, [§3-6, p. 102][S3-6] | $C = \dfrac{\sigma_x + \sigma_y}{2}$, $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$, $\sigma_A, \sigma_B = C \pm R$ | in-plane principal stresses | plane stress |
| Largest shear stress, [§3-7, p. 109][S3-7] | $\tau_{max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | the largest of the three circles | principal stresses ordered, the free surface's zero included |
| Distortion energy, [§5-5, p. 261][S5-5] | $\sigma' = \sqrt{\sigma_x^2 + 3\tau_{xy}^2}$, $n = S_y/\sigma'$ | static factor of safety | ductile material; $\sigma_y = 0$ |
| Maximum shear stress, [§5-4, p. 259][S5-4] | $n = \dfrac{S_y}{\sigma_1 - \sigma_3}$ | a slightly conservative static factor | ductile material |
| Notch sensitivity, [§6-10, p. 332][S6-10] | $q = \dfrac{1}{1 + \sqrt{a}/\sqrt{r}}$, $K_f = 1 + q(K_t - 1)$ | the fatigue stress-concentration factor | steels; $\sqrt{a}$ from $S_{ut}$ in kpsi, $r$ in inches |
| Endurance limit, [§6-8, p. 316][S6-8], [§6-9, p. 321][S6-9] | $S_e = k_a k_b k_c k_d k_e k_f\, S_e'$, $S_e' = 0.5S_{ut}$, $k_a = aS_{ut}^{\,b}$, $k_b = (d/7.62)^{-0.107}$ | the part's endurance limit | steel with $S_{ut} \le 1400$ MPa; $k_b$ for rotating round parts, $d$ in mm |
| Von Mises fluctuating stresses, [§6-16, p. 359][S6-16] | $\sigma_a' = \sqrt{(K_f\sigma_a)^2 + 3(K_{fs}\tau_a)^2}$, and $\sigma_m'$ the same with midrange parts | combined bending and torsion in fatigue | $k_c = 1$ with these |
| Modified Goodman, [§6-13, p. 345][S6-13] | $\dfrac{1}{n_f} = \dfrac{\sigma_a'}{S_e} + \dfrac{\sigma_m'}{S_{ut}}$ | fatigue factor of safety | infinite life; $\sigma_m' \ge 0$ |
| First-cycle yield, [§7-4, p. 392][S7-4] | $n_y = S_y/\sigma'_{max}$, $\sigma'_{max} = \sqrt{[K_f(\sigma_m + \sigma_a)]^2 + 3[K_{fs}(\tau_m + \tau_a)]^2}$ | yielding on the first cycle | ductile shaft |
| Miner's rule, [§6-17, p. 363][S6-17] | $D = \sum \dfrac{n_i}{N_i}$ | life under blocks of different amplitude | failure predicted at $D = 1$; cycles below $S_e$ add nothing |

Symbols: $F$ axial force (N), $A$ area (mm²), $M$ bending moment (N mm), $T$
torque (N mm), $d$ diameter (mm), $\sigma_x$ and $\tau_{xy}$ stresses on the
element (MPa), $C$ and $R$ center and radius of Mohr's circle, $\sigma_A$ and
$\sigma_B$ in-plane principal stresses, $\sigma_1 \ge \sigma_2 \ge \sigma_3$
ordered principal stresses, $\sigma'$ von Mises stress, $S_y$, $S_{ut}$,
$S_e'$ and $S_e$ yield strength, ultimate strength, specimen and part
endurance limits (MPa), $n$, $n_f$ and $n_y$ factors of safety, $K_t$ and
$K_{ts}$ stress-concentration factors, $q$ and $q_s$ notch sensitivities,
$K_f$ and $K_{fs}$ fatigue stress-concentration factors, $\sigma_a$,
$\sigma_m$, $\tau_a$, $\tau_m$ alternating and midrange stresses, $D$
damage, $n_i$ cycles applied and $N_i$ cycles to failure at level $i$. The
letter $a$ appears twice and the two are unrelated: the Marin surface
constant $a$ (MPa) and the Neuber constant $\sqrt{a}$ ($\sqrt{\text{in}}$).

<!-- shigley-links -->
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S5-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S5-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/222[data-uuid-c54510c89e70451280a6b7aa659df7aa]!/4
[S5-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/226[data-uuid-69a26e135e2a405ebc278589a2e40d86]!/4/2[data-uuid-d66ca7131eeb45cb883a4fbdb3eb3a83]/8[data-uuid-735b3e816ce54b51840be4fd5cd55f37]/3:106[ail%2Cure]
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
