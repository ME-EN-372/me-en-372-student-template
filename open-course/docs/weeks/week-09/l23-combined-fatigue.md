# L23: Fatigue under combined loading

**Pre-class (required):** step through the
[L23 presentation](slides/l23-combined-fatigue-pre-class.html){target=_blank}
and read Shigley [§6-16, p. 359][S6-16].

## What you already know

From Week 8 you can find the endurance limit $S_e$ of a part from the test
value $S_e'$ and the Marin factors ([§6-9, p. 321][S6-9]), turn a geometric
stress-concentration factor into a fatigue one with
$K_f = 1 + q(K_t - 1)$ ([§6-10, p. 332][S6-10]), split a fluctuating stress
into alternating and midrange parts, and use the modified Goodman line for
**one** normal stress ([§6-12, p. 339][S6-12]). A real shaft carries bending
and torsion at the same point, often one fluctuating and the other steady.
This lecture answers: **how do several fluctuating stresses at one point
combine into one fatigue check?**

## The idea: von Mises, applied twice

For static loads you combined $\sigma$ and $\tau$ into one von Mises stress and
compared it with $S_y$. Fatigue uses the same combination, done twice: once
with the **alternating** parts of every stress component, which gives the von
Mises alternating stress $\sigma_a'$, and once with the **midrange** parts,
which gives $\sigma_m'$. Those two numbers go into the Goodman line exactly
where $\sigma_a$ and $\sigma_m$ went for a single stress.

Two details make this work with one endurance limit. Each component is
multiplied by its own fatigue stress-concentration factor first: $K_f$ for
bending and axial stress, $K_{fs}$ for torsion. And $S_e$ is the endurance
limit for bending, with load factor $k_c = 1$: the $\sqrt{3}$ in von Mises
already scales the torsion, and an alternating axial component is divided by
0.85, the axial load factor, before it is added to the alternating bending
stress.

## The equations

Von Mises alternating and midrange stresses ([§6-16, p. 359][S6-16]):

$$
\sigma_a' = \sqrt{\left[(K_f)_b\,\sigma_{a,b} + (K_f)_{ax}\,\frac{\sigma_{a,ax}}{0.85}\right]^2 + 3\left[K_{fs}\,\tau_a\right]^2}
$$

$$
\sigma_m' = \sqrt{\left[(K_f)_b\,\sigma_{m,b} + (K_f)_{ax}\,\sigma_{m,ax}\right]^2 + 3\left[K_{fs}\,\tau_m\right]^2}
$$

Fatigue factor of safety, modified Goodman ([§6-12, p. 339][S6-12]):

$$
\frac{1}{n_f} = \frac{\sigma_a'}{S_e} + \frac{\sigma_m'}{S_{ut}}
$$

Yield on the first cycle, from the largest von Mises stress:

$$
\sigma_{\max}' = \sqrt{\left[(K_f)_b(\sigma_{a,b} + \sigma_{m,b}) + (K_f)_{ax}(\sigma_{a,ax} + \sigma_{m,ax})\right]^2 + 3\left[K_{fs}(\tau_a + \tau_m)\right]^2}
$$

$$
n_y = \frac{S_y}{\sigma_{\max}'}
$$

The 0.85 belongs to the endurance limit, not to the stress: it is the axial
load factor, moved onto the alternating axial stress so that one bending
$S_e$ serves both. It appears only where a stress is compared with $S_e$, in
$\sigma_a'$. The midrange stress is compared with $S_{ut}$ and the largest
stress with $S_y$, so neither is divided by 0.85.

A quick check that never overestimates the margin is $n_y \ge S_y/(\sigma_a' + \sigma_m')$
([§7-4, p. 392][S7-4]). For a solid round shaft of diameter $d$, the bending
and torsional stresses at the surface are $\sigma = 32M/(\pi d^3)$ and
$\tau = 16T/(\pi d^3)$.

Here $\sigma_{a,b}$ and $\sigma_{m,b}$ are the alternating and midrange nominal
bending stresses, $\sigma_{a,ax}$ and $\sigma_{m,ax}$ the axial ones, $\tau_a$
and $\tau_m$ the torsional ones, all in MPa; $(K_f)_b$, $(K_f)_{ax}$ and
$K_{fs}$ are the fatigue stress-concentration factors for bending, axial load
and torsion; $S_e$ is the bending endurance limit of the part with every Marin
factor applied and $k_c = 1$; $S_{ut}$ and $S_y$ are the ultimate and yield
strengths; $n_f$ and $n_y$ are the fatigue and yield factors of safety.

**When they apply.** The material is ductile, and the stress components peak
at the same point on the surface and rise and fall in phase, at the same
frequency; loads out of phase need other methods. The alternating and
midrange parts of each component are found first, from its largest and
smallest values: $\sigma_a = |\sigma_{\max} - \sigma_{\min}|/2$ and
$\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$. A rotating shaft under a bending
moment fixed in space sees fully reversed bending ($\sigma_m = 0$), whatever
its torque does.

## Example 1: the pinion shaft of a concrete mixer

![CAD model of a mixer pinion shaft on two pillow-block bearings, with the drive pulley at the right end, the pinion overhung at the left end, and the gear force on the pinion pointing down; a leader marks the fillet on the 25 mm side of the shoulder beside the left bearing](figures/l23-ex1-mixer-pinion-shaft.png)

*Pinion shaft of a portable concrete mixer: the belt drives the pulley, and the
overhung pinion turns the drum's ring gear. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l23-ex1-mixer-pinion-shaft.step)).*

**Given.** At the shoulder fillet between the pinion and the left bearing
the shaft is 25 mm
in diameter and carries a bending moment $M = 120$ N m and a torque
$T = 180$ N m. The gear force keeps its direction while the shaft turns, and
the torque is steady while the drum turns at constant speed. At the fillet
$K_f = 1.65$ and $K_{fs} = 1.35$. The shaft is machined from AISI 1050
cold-drawn steel, $S_{ut} = 690$ MPa and $S_y = 580$ MPa
([Table A-20, p. 1074][TA-20]). Use 50 percent reliability, room temperature
and no other effects ($k_d = k_e = 1$).

**Find.** The fatigue factor of safety at the fillet, and whether the shaft
yields on the first cycle.

![Modified Goodman diagram with the Goodman line from 224 MPa on the alternating axis to 690 MPa on the midrange axis, the dashed first-cycle yield line joining 580 MPa on both axes, the fillet's working point at 137 MPa midrange and 129 MPa alternating, and the load line through it from the origin to the Goodman line](figures/l23-ex1-goodman.png)

*The fillet's working point on the modified Goodman diagram. The open circle is
where the load line meets the Goodman line; the ratio of the two distances
from the origin is $n_f$. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Endurance limit at the fillet: $S_e' = 0.5(690) = 345$ MPa;
   machined surface $k_a = 3.04(690)^{-0.217} = 0.736$
   (Table 6-2 in [§6-9][S6-9], p. 323); rotating, so
   $k_b = (25/7.62)^{-0.107} = 0.881$; bending load factor $k_c = 1$. Then
   $S_e = (0.736)(0.881)(345\ \text{MPa}) = 224$ MPa.
2. Nominal stresses:
   $\sigma = \dfrac{32(120\,000\ \text{N mm})}{\pi(25\ \text{mm})^3} = 78.2$ MPa and
   $\tau = \dfrac{16(180\,000\ \text{N mm})}{\pi(25\ \text{mm})^3} = 58.7$ MPa.
3. The shaft turns under a fixed moment, so bending is fully reversed:
   $\sigma_a = 78.2$ MPa, $\sigma_m = 0$. The torque is steady:
   $\tau_a = 0$, $\tau_m = 58.7$ MPa.
4. Von Mises: $\sigma_a' = (1.65)(78.2) = 129$ MPa, and
   $\sigma_m' = \sqrt{3}\,(1.35)(58.7) = 137$ MPa.
5. Goodman: $\dfrac{1}{n_f} = \dfrac{129}{224} + \dfrac{137}{690} = 0.577 + 0.199 = 0.776$,
   so $n_f = 1.29$.
6. First cycle: $\sigma_{\max}' = \sqrt{129^2 + 137^2} = 188$ MPa, so
   $n_y = 580/188 = 3.08$. The quick check gives $580/(129 + 137) = 2.18$;
   both are well above $n_f$.
7. **Result: $n_f = 1.29$ at the fillet**, infinite life with a modest margin.
   Fatigue governs, not yielding. Without the steady torque the Goodman sum
   would be 0.577 alone and $n_f = 1/0.577 = 1.73$; the torque brings it down
   to 1.29.

## Example 2: a car's front stabilizer bar

![CAD model of a U-shaped stabilizer bar: a straight 22 mm bar held in two rubber bushings, with an arm bent forward at each end and an end link at each arm tip; the left end link pushes down and the right end link pushes up](figures/l23-ex2-stabilizer-bar.png)

*Front stabilizer (anti-roll) bar in cornering: one end link pushes the arm up
and the other pushes down, which twists the straight part of the bar. CAD
model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l23-ex2-stabilizer-bar.step)).*

**Given.** The bar is solid spring steel, 22 mm in diameter, quenched and
tempered to $S_{ut} = 1200$ MPa and $S_y = 1050$ MPa (supplier data). The
supplier's fully reversed bending endurance limit for the finished bar, with
its surface and size, is $S_e = 300$ MPa. On a winding road each end link
pushes on its arm with a force that swings between $+1.2$ kN and $-1.2$ kN.
Each arm is 200 mm long, so the straight part of the bar carries a torque
$T = (1.2\ \text{kN})(0.200\ \text{m}) = 240$ N m. At the inner edge of a bushing the
end-link force also bends the bar with an arm of 80 mm, so
$M = (1.2\ \text{kN})(0.080\ \text{m}) = 96$ N m. Torque and moment swing together, in
phase. The bar is smooth there: $K_f = K_{fs} = 1$.

**Find.** The fatigue factor of safety at the bushing, and which load uses up
most of it.

**Solution.**

1. Both stresses are fully reversed, so the midrange parts are zero:
   $\sigma_a = \dfrac{32(96\,000\ \text{N mm})}{\pi(22\ \text{mm})^3} = 91.8$ MPa and
   $\tau_a = \dfrac{16(240\,000\ \text{N mm})}{\pi(22\ \text{mm})^3} = 114.8$ MPa.
2. Von Mises: $\sigma_a' = \sqrt{91.8^2 + 3(114.8)^2} = 219$ MPa, and
   $\sigma_m' = 0$.
3. With no midrange stress the Goodman line gives
   $n_f = S_e/\sigma_a' = 300/219 = 1.37$.
4. Torsion contributes $\sqrt{3}\,\tau_a = 198.8$ MPa against 91.8 MPa from
   bending. Bending alone would give $n_f = 300/91.8 = 3.27$.
5. **Result: $n_f = 1.37$, and torsion uses up most of the margin.** First-cycle
   yield is no concern: $n_y = 1050/219 = 4.79$. The bar is sized by its
   twist, and a groove or a weld near a bushing, where both stresses peak,
   would cost the most margin.

## Check yourself

**1.** In Example 1 the mixer is overfilled and the steady torque doubles to
360 N m, with the same bending moment. What is $n_f$ now?

??? note "Answer"
    The midrange stress doubles to $\sigma_m' = 2(137) = 274$ MPa, so
    $1/n_f = 0.577 + 274/690 = 0.975$ and $n_f = 1.03$: on the edge of
    finite life. Doubling the steady torque costs less than doubling the
    alternating bending would (question 2), because the midrange term is
    divided by $S_{ut}$, not $S_e$.

**2.** In Example 1, the gear force doubles instead, so $M = 240$ N m and
$T = 180$ N m. What is $n_f$?

??? note "Answer"
    $\sigma_a' = 2(129) = 258$ MPa, so
    $1/n_f = 258/224 + 0.199 = 1.35$ and $n_f = 0.74$. The fillet now has a
    finite life: the alternating stress is the expensive one.

**3.** Why is an axial alternating stress divided by 0.85 before it enters
$\sigma_a'$, while a torsional one is not divided by the torsion load
factor 0.59?

??? note "Answer"
    $S_e$ here is the bending endurance limit ($k_c = 1$). Dividing the axial
    stress by 0.85 is the same as using the axial load factor for that one
    component, so one $S_e$ serves all three loads. For torsion the
    $\sqrt{3}$ in von Mises already does the job of the load factor
    ($1/\sqrt{3} = 0.577$, close to 0.59), so applying 0.59 as well would
    count it twice.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Alternating and midrange parts | $\sigma_a = \dfrac{\lvert\sigma_{\max} - \sigma_{\min}\rvert}{2}$, $\sigma_m = \dfrac{\sigma_{\max} + \sigma_{\min}}{2}$ | splitting each stress component | each component, before combining |
| Von Mises alternating stress | $\sigma_a' = \sqrt{\left[(K_f)_b\sigma_{a,b} + (K_f)_{ax}\dfrac{\sigma_{a,ax}}{0.85}\right]^2 + 3(K_{fs}\tau_a)^2}$ | the alternating stress for the Goodman line | ductile material, components in phase |
| Von Mises midrange stress | $\sigma_m' = \sqrt{\left[(K_f)_b\sigma_{m,b} + (K_f)_{ax}\sigma_{m,ax}\right]^2 + 3(K_{fs}\tau_m)^2}$ | the midrange stress for the Goodman line | same |
| Modified Goodman | $\dfrac{1}{n_f} = \dfrac{\sigma_a'}{S_e} + \dfrac{\sigma_m'}{S_{ut}}$ | the fatigue factor of safety | $S_e$ for bending, $k_c = 1$ |
| First-cycle yield | $n_y = \dfrac{S_y}{\sigma_{\max}'}$, with the quick check $n_y \ge \dfrac{S_y}{\sigma_a' + \sigma_m'}$ | yielding on the first load cycle | any combined loading |
| Shaft stresses | $\sigma = \dfrac{32M}{\pi d^3}$, $\tau = \dfrac{16T}{\pi d^3}$ | nominal stresses at the surface | solid round section |

Symbols: $K_f$ and $K_{fs}$ fatigue stress-concentration factors for normal
and shear stress, $S_e$ endurance limit of the part (MPa), $S_{ut}$ and $S_y$
ultimate and yield strengths (MPa), $n_f$ and $n_y$ fatigue and yield factors
of safety, $M$ bending moment (N m), $T$ torque (N m), $d$ diameter (mm).

<!-- shigley-links -->
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
