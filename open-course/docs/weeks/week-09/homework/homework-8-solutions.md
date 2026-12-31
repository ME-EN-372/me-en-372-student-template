# Homework 8: Solution Guide (self-grading)

**For:** [Homework 8](index.md), due Friday, October 30, 2026, 5:00 pm MT.
**Released:** Monday, November 2, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, November 5, 2026, 11:59 pm MT.
**Total: 100 points.**

## How to self-grade

Your **initial grade** for Homework 8 appears in Canvas
Grades when this guide
opens on Monday, November 2, 2026, at 8:00 am MT.
It is your Friday upload graded against the checklist under each problem
below.

Grade the same upload yourself, to find where your points went. Mark it in a
different color of ink (or as PDF annotations) so your marks are
distinguishable from your work. Award each row exactly as it is worded: most
rows are for the process (free-body diagram, symbolic setup, units, sanity
check), and a correct number with no visible setup does not earn the setup
rows. Then click **Take the Quiz** and answer one question per checklist row,
Earned or Not earned. Where your self-grade and the initial grade disagree on
a problem, that problem gets a second look before your final grade for the set
is entered.

**Corrections are optional.** They earn back a share of the points you missed,
and that share equals your initial grade. With an initial grade of 70, your
corrections can earn back up to 70% of the 30 points you missed, which is 21
points, for a final grade of up to 91. With 50, they can earn back up to 50%
of the 50 points you missed, which is 25 points, for up to 75. A correction is
two parts: rework the problem, then write a similar problem of your own with new
numbers and work it with the SAFER
method. The same
rule, with how a late initial submission is handled, is in the
syllabus
under "Homework: two deadlines".

The first quiz question takes one PDF (required): the marked-up original,
followed by any corrections on new pages. Everything is due Thursday, November 5, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 1.67 against 1.68), that is
rounding, full credit. If they differ by a factor of 2, $\sqrt{3}$ or $10^6$,
find the reason (radius for diameter, a missing $\sqrt{3}$ on the shear, mm for
m) and note it in your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

The four fatigue equations the set runs on, each applied at one point on the
surface:

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}, \qquad \sigma_a = \left|\frac{\sigma_{\max} - \sigma_{\min}}{2}\right|$$

Shigley [Eqs. (6-38) and (6-39)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4/2[data-uuid-6f2ceaa34b4349b38784372f770718e3]/28[data-uuid-7201633bb22d4cdda83f0be0a919f200]/10[data-uuid-3e9b6298d66e4a849af79958cd77b2fb]/2[data-uuid-f1431266248f4b2a960a1591498b5b4b]/2[data-uuid-904229ae763e4b7d88ddc96ca0d20789]/2/4/4[data-uuid-dbcb3818628f4fae8ae60e7a513363bf]), §6-11, p. 339; the same split
applies to a shear stress, giving $\tau_m$ and $\tau_a$.

$$\sigma'_a = \sqrt{(K_f\sigma_a)^2 + 3(K_{fs}\tau_a)^2}, \qquad \sigma'_m = \sqrt{(K_f\sigma_m)^2 + 3(K_{fs}\tau_m)^2}$$

Shigley [Eqs. (6-66) and (6-67)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4/2[data-uuid-49bdd94fe2a74674816df36a08e4d476]/18[data-uuid-a25c848a365d4283a6da980f9bf3beac]/2[data-uuid-34dc9381f4264ae6bb29c1ea0860342c]/2[data-uuid-272a845faa3d439e978733a1c3e58105]/2/2/4[data-uuid-ce74c9b129334bfcba882fcbc3594ad5]), §6-16, p. 360, without the axial
term: $K_f$ and $K_{fs}$ are the fatigue stress-concentration factors in
bending and torsion, and each multiplies the nominal stress it concentrates.

$$\frac{1}{n} = \frac{\sigma'_a}{S_e} + \frac{\sigma'_m}{S_{ut}}$$

The modified Goodman criterion, Shigley [Eq. (6-41)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4/2[data-uuid-f2d598c8f8fe4463bf2b18a4230ade74]/30[data-uuid-433aeb1421894145839d48cf145e736d]/2[data-uuid-52104244bffc4ae384eb8095e1fd973d]/2[data-uuid-27e3a224af9f4d32b9c5af7117a6420d]/2/6/4[data-uuid-ec3932c56ef54971b2522e81b0967244]), §6-12, p. 341
(for shafts, [Eq. (7-7)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/6[data-uuid-9f118164972f4f2687b52ae60bb8c22f]/32[data-uuid-05ed5e2e092d4363a5e36b5f46d54ff9]/2[data-uuid-1ee8ce1e61b3404bb437689a2ae5fa3b]/2[data-uuid-7dc0eab91969483283f4959b684487ca]/2/2/4[data-uuid-a923f92833e943a6ba035a8d479f4502]), §7-4, p. 394): $n$ is the fatigue factor of safety,
$S_e$ the fully corrected endurance limit, $S_{ut}$ the ultimate strength.

$$\sigma'_{\max} = \sqrt{\left[K_f(\sigma_m + \sigma_a)\right]^2 + 3\left[K_{fs}(\tau_m + \tau_a)\right]^2}, \qquad n_y = \frac{S_y}{\sigma'_{\max}}$$

The first-cycle yield check, Shigley [Eqs. (7-15) and (7-16)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/6[data-uuid-9f118164972f4f2687b52ae60bb8c22f]/52[data-uuid-120ab109778f47d8abc63999cd3c67b0]/2[data-uuid-1eddbedd68724e328fc9232cf87b0b64]/2[data-uuid-9e5f9aeeea6146edb1db44005c100c31]/2/2/4[data-uuid-86e1504f20964bba97af41804fe6b418]),
§7-4, p. 394. The quicker Langer line, $n_y = S_y/(\sigma'_a + \sigma'_m)$, is
never less conservative, and the checklists accept it.

---

## Problem 1: The bottom-bracket spindle in fatigue (15 pts)

**Final answers:** bending fully reversed, torsion steady; $\sigma_a = 89.4$
MPa, $\sigma_m = 0$, $\tau_a = 0$, $\tau_m = 64.9$ MPa; $\sigma'_a = 89.4$ MPa,
$\sigma'_m = 112.5$ MPa; Goodman $n = 1.67$; $n_y = 3.69$ (the Langer line
gives 2.63).

![Left: the stress at one surface point of the spindle over two revolutions; the bending stress is a sine wave between plus and minus 89.4 MPa, and the torsional shear is a flat line at 64.9 MPa. Right: the modified Goodman diagram with the endurance limit 213 MPa on the alternating axis and 630 MPa on the midrange axis, the Langer yield line from 530 to 530, and the operating point at a midrange von Mises stress of 112.5 MPa and an alternating von Mises stress of 89.4 MPa, with a load line from the origin through it to the Goodman line, n = 1.67](figures/sol-p1-spindle.png)

**Solution.**

**(a)** Take the point on top of the section at the drive-side bearing. The
pedal force keeps its direction in space while the spindle turns, so the
bending moment's axis stays put and the material rotates through it: the
point is on the tension side, then half a revolution later on the
compression side. The bending stress is **fully reversed** once per
revolution. The torque turns with the spindle and loads every point on the
circumference the same way, so rotation does not change the shear at the
point: the torsional shear stress is **steady** (the left panel of the
figure).

**(b)** With $\pi d^3 = \pi(0.020\ \text{m})^3 = 2.513 \times 10^{-5}\ \text{m}^3$:

$$\sigma_a = \frac{32M}{\pi d^3} = \frac{32(70.2\ \text{N·m})}{2.513 \times 10^{-5}\ \text{m}^3} = 89.4\ \text{MPa}, \qquad \sigma_m = 0$$

$$\tau_m = \frac{16T}{\pi d^3} = \frac{16(102\ \text{N·m})}{2.513 \times 10^{-5}\ \text{m}^3} = 64.9\ \text{MPa}, \qquad \tau_a = 0$$

**(c)** No stress raiser is given, so $K_f = K_{fs} = 1$:

$$\sigma'_a = \sqrt{89.4^2 + 3(0)^2} = 89.4\ \text{MPa}, \qquad \sigma'_m = \sqrt{0^2 + 3(64.9)^2} = \sqrt{3}\,(64.9) = 112.5\ \text{MPa}$$

**(d)** Modified Goodman, with $S_e = 213$ MPa for $d = 20$ mm:

$$\frac{1}{n} = \frac{89.4}{213} + \frac{112.5}{630} = 0.420 + 0.179 = 0.598, \qquad n = 1.67$$

First-cycle yield, at the peak of the cycle:

$$\sigma'_{\max} = \sqrt{89.4^2 + 3(64.9)^2} = 143.7\ \text{MPa}, \qquad n_y = \frac{530}{143.7} = 3.69$$

(The Langer line gives $530/(89.4 + 112.5) = 2.63$.) Fatigue governs. The
alternating term uses 0.420 of the budget against 0.179 for the torque, so
the bending is what sets this spindle's life.

**Sanity check:** $\sigma'_a$ and $\sigma'_m$ are both well under
$S_y = 530$ MPa, and $n_y$ is more than twice $n$: a static check alone would
call this spindle lightly loaded. For the design: a margin of 1.67 at 50
percent reliability, on a part that sees a cycle every pedal stroke and
before any stress raiser at the crank interface, is not generous, and
Problem 3 shows what a notch does to it.

**Common errors:** calling the torsion alternating because "the shaft
rotates" (the torque rotates with it); leaving the $\sqrt{3}$ off $\tau_m$; combining the
peak bending and the shear into one stress and charging it all against $S_e$;
using $S_e = 220$ MPa, the value for 15 mm, instead of 213 MPa for this
20 mm spindle.

**Self-grading checklist (15 pts):**

| Item | Pts |
|---|---:|
| (a) Section sketched with the surface point; bending named fully reversed because the load keeps its direction while the material turns through it, and torsion named steady because the torque turns with the spindle. Any wording of the two reasons earns it | 3 |
| (b) $\sigma_a = 89.4$ MPa with $\sigma_m = 0$, from $32M/(\pi d^3)$ written before the numbers | 3 |
| (b) $\tau_m = 64.9$ MPa with $\tau_a = 0$, from $16T/(\pi d^3)$ written before the numbers | 2 |
| (c) $\sigma'_a = 89.4$ MPa and $\sigma'_m = 112.5$ MPa, with the $\sqrt{3}$ on the shear | 3 |
| (d) Goodman criterion written, then $n = 1.67$ with $S_e = 213$ MPa | 3 |
| (d) $n_y = 3.69$ from $\sigma'_{\max}$; the Langer value 2.63 also earns it | 1 |

## Problem 2: Repeated bending and torsion together: breaker bar (20 pts)

**Final answers:** $\sigma_{\max} = 124.3$ MPa and $\tau_{\max} = 77.7$ MPa;
$\sigma_a = \sigma_m = 62.2$ MPa, $\tau_a = \tau_m = 38.9$ MPa;
$\sigma'_a = \sigma'_m = 146.2$ MPa; Goodman $n = 1.11$; $n_y = 1.81$; at 99
percent reliability $n = 0.95$.

![The modified Goodman diagram for the breaker bar: the solid Goodman line from 218 MPa to 630 MPa, a dashed Goodman line from 177 MPa for 99 percent reliability, the Langer line, and the operating point at 146 MPa on both axes with a load line of slope 1 from the origin, which crosses the dashed line before it reaches the point](figures/sol-p2-goodman.png)

**Solution.**

**(a)** The 250 N at the grip, carried to the socket end of the shank: the
handle arm twists the shank and the shank's own length bends it.

$$T = Fa = (250\ \text{N})(0.250\ \text{m}) = 62.5\ \text{N·m}, \qquad M = Fb = (250\ \text{N})(0.200\ \text{m}) = 50.0\ \text{N·m}$$

With $\pi d^3 = \pi(0.016\ \text{m})^3 = 1.287 \times 10^{-5}\ \text{m}^3$, at the
top of the shank, where the bending stress peaks:

$$\sigma_{\max} = \frac{32M}{\pi d^3} = 124.3\ \text{MPa}, \qquad \tau_{\max} = \frac{16T}{\pi d^3} = 77.7\ \text{MPa}$$

The shank does not rotate, so both stresses go from zero to their peak and
back with each pull: a repeated stress, $\sigma_{\min} = \tau_{\min} = 0$.

$$\sigma_a = \sigma_m = \frac{\sigma_{\max}}{2} = 62.2\ \text{MPa}, \qquad \tau_a = \tau_m = \frac{\tau_{\max}}{2} = 38.9\ \text{MPa}$$

(The transverse shear, $4V/(3A) = 1.7$ MPa at the neutral axis, is zero at
this point and small anywhere; Homework 3 Problem 4 showed this point
governs.)

**(b)** Each factor multiplies its own stress, then von Mises runs on each
column:

$$K_f\sigma_a = 1.7(62.2) = 105.7\ \text{MPa}, \qquad K_{fs}\tau_a = 1.5(38.9) = 58.3\ \text{MPa}$$

$$\sigma'_a = \sqrt{105.7^2 + 3(58.3)^2} = 146.2\ \text{MPa}$$

and the midrange column has the same numbers, so $\sigma'_m = 146.2$ MPa.

**(c)** Modified Goodman with $S_e = 218$ MPa for $d = 16$ mm (the rotating
value, which the reference data says to use for this bar too):

$$\frac{1}{n} = \frac{146.2}{218} + \frac{146.2}{630} = 0.671 + 0.232 = 0.903, \qquad n = 1.11$$

First-cycle yield at the peak of the pull:

$$\sigma'_{\max} = \sqrt{\left[1.7(124.3)\right]^2 + 3\left[1.5(77.7)\right]^2} = 292.3\ \text{MPa}, \qquad n_y = \frac{530}{292.3} = 1.81$$

Here the Langer line gives the same 1.81, because both columns grow together
with the handle force: $\sigma'_{\max} = \sigma'_a + \sigma'_m$ exactly.

**(d)** At 99 percent reliability, $S_e = 0.814(218) = 177.5$ MPa:

$$\frac{1}{n} = \frac{146.2}{177.5} + \frac{146.2}{630} = 0.824 + 0.232 = 1.056, \qquad n = 0.95$$

Below 1: more than one bar in a hundred is predicted to crack at the shoulder
before $10^6$ pulls, which at several hundred pulls a day is several years
of shop use. A tool maker would use a heat-treated alloy steel, which
raises $S_{ut}$ and $S_e$, or a larger shoulder radius.

**Sanity check:** without the shoulder ($K_f = K_{fs} = 1$) the same
calculation gives $\sigma'_a = \sigma'_m = 91.6$ MPa and $n = 1.77$, so the
shoulder costs the bar more than a third of its margin. The load line has slope 1
because $\sigma'_a = \sigma'_m$ for any repeated load; it crosses the 99
percent line before it reaches the operating point (the figure).

**Common errors:** treating the repeated stress as fully reversed
($\sigma_a = 124.3$, $\sigma_m = 0$), which ignores half the story;
applying $K_f$ to the torsion and $K_{fs}$ to the bending; applying the
factors to $S_e$ instead of to the stresses; swapping the two arms (the
handle twists the shank; the shank's length bends it); reading $n = 1.11$ as
comfortable without asking what reliability it is at.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Load reduction, in a sketch or in words: $T = 62.5$ N·m from the handle arm and $M = 50$ N·m from the shank length | 3 |
| (a) $\sigma_{\max} = 124.3$ MPa and $\tau_{\max} = 77.7$ MPa, with $32M/(\pi d^3)$ and $16T/(\pi d^3)$ written first | 3 |
| (a) Repeated loading recognized: $\sigma_a = \sigma_m = 62.2$ MPa and $\tau_a = \tau_m = 38.9$ MPa | 3 |
| (b) $K_f$ on the bending and $K_{fs}$ on the torsion, before the von Mises step | 2 |
| (b) $\sigma'_a = \sigma'_m = 146.2$ MPa | 3 |
| (c) Goodman $n = 1.11$ with $S_e = 218$ MPa | 2 |
| (c) $n_y = 1.81$, from $\sigma'_{\max}$ or from the Langer line | 2 |
| (d) $n = 0.95$ at 99 percent reliability, with one sentence on what a value below 1 means for the bar, however it is worded | 2 |

## Problem 3: Which feature governs: e-bike mid-drive spindle (25 pts)

**Final answers:** shoulder $K_f = 1.50$, $K_{fs} = 1.29$; shoulder
$\sigma'_a = 95.5$ MPa, $\sigma'_m = 85.4$ MPa, $n = 1.71$; groove
$\sigma'_a = 95.5$ MPa, $\sigma'_m = 198.5$ MPa, $n = 1.31$, so the groove
governs; groove $n_y = 2.41$ (the Langer line gives 1.80).

![The modified Goodman diagram for the spindle, endurance limit 213 MPa. Two operating points share an alternating von Mises stress of 95.5 MPa: the shoulder at a midrange of 85.4 MPa, with n = 1.71, and the retaining-ring groove at a midrange of 198.5 MPa, with n = 1.31. Each has a load line from the origin to the Goodman line, and the groove's point sits closer to the line](figures/sol-p3-goodman.png)

**Solution.**

**(a)** Shoulder, Shigley [Eq. (6-32)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4/2[data-uuid-0004c3da89fd4a03ad6f96621586374c]/22[data-uuid-e3181b9d2f4c431495f8ca0ac9260a14]/2[data-uuid-fad85dcf818a44b89bc9559e02330de9]/2[data-uuid-35d430f0517f4920ada12311e131d1d5]/2/2/4[data-uuid-81a8d6c00bad40b58f041b57310e02a5]), §6-10, p. 333:

$$K_f = 1 + q(K_t - 1) = 1 + 0.80(1.63 - 1) = 1.50, \qquad K_{fs} = 1 + q_s(K_{ts} - 1) = 1 + 0.84(1.34 - 1) = 1.29$$

At the groove, $q = 1$ makes $K_f = K_t = 5.0$ and $K_{fs} = K_{ts} = 3.0$.

**(b)** Nominal stresses, $\pi d^3 = 2.513 \times 10^{-5}\ \text{m}^3$ at both
features. The same torque passes through both:

$$\tau_m = \frac{16T}{\pi d^3} = \frac{16(60\ \text{N·m})}{2.513 \times 10^{-5}\ \text{m}^3} = 38.2\ \text{MPa}$$

$$\sigma_{a,\text{shoulder}} = \frac{32(50\ \text{N·m})}{2.513 \times 10^{-5}\ \text{m}^3} = 63.7\ \text{MPa}, \qquad \sigma_{a,\text{groove}} = \frac{32(15\ \text{N·m})}{2.513 \times 10^{-5}\ \text{m}^3} = 19.1\ \text{MPa}$$

The spindle turns under fixed-direction moments and a steady torque, so
$\sigma_m = 0$ and $\tau_a = 0$ at both, and the von Mises pair reduces to
$\sigma'_a = K_f\sigma_a$ and $\sigma'_m = \sqrt{3}K_{fs}\tau_m$ (Shigley
[Eqs. (7-4) and (7-5)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/6[data-uuid-9f118164972f4f2687b52ae60bb8c22f]/18[data-uuid-7ea8706ce36e4b91863fe9eaf0fab851]/2[data-uuid-140dc115a8a44edc85c770367c629dc4]/2[data-uuid-bc5924b335e244638ea335465e77e6b9]/2/2/4[data-uuid-1c41d3a67936458ba5e91f7c2dc26851]), §7-4, p. 393):

| Feature | $\sigma'_a = K_f\sigma_a$ | $\sigma'_m = \sqrt{3}K_{fs}\tau_m$ |
|---|---:|---:|
| Shoulder | $1.50(63.7) = 95.5$ MPa | $\sqrt{3}(1.29)(38.2) = 85.4$ MPa |
| Groove | $5.0(19.1) = 95.5$ MPa | $\sqrt{3}(3.0)(38.2) = 198.5$ MPa |

**(c)** Modified Goodman with $S_e = 213$ MPa:

$$\text{shoulder:}\quad \frac{1}{n} = \frac{95.5}{213} + \frac{85.4}{630} = 0.448 + 0.136 = 0.584, \qquad n = 1.71$$

$$\text{groove:}\quad \frac{1}{n} = \frac{95.5}{213} + \frac{198.5}{630} = 0.448 + 0.315 = 0.763, \qquad n = 1.31$$

**The groove governs**, with 30 percent of the shoulder's bending moment. The
alternating stresses come out the same at the two features, so the bending
alone would call it a tie; the groove's torsional factor of 3.0 against 1.29
decides it.

**(d)** At the groove, at the peak of the cycle:

$$\sigma'_{\max} = \sqrt{95.5^2 + 3\left[3.0(38.2)\right]^2} = 220.3\ \text{MPa}, \qquad n_y = \frac{530}{220.3} = 2.41$$

(The Langer line gives $530/(95.5 + 198.5) = 1.80$.) Fatigue governs.

**(e)** One answer: put the groove where the torque does not pass, outboard
of where the drive torque leaves the spindle. There $\sigma'_m = 0$ and
$n = 213/95.5 = 2.23$, better than the shoulder. Other changes that work,
each with its number: a larger diameter at the groove (both stresses fall as
$1/d^3$); holding the bearing with a shoulder and a spacer instead of a
ring, which leaves the shoulder at $n = 1.71$ in charge; or a groove with a
rounded root, which lowers $K_{fs}$.

**Sanity check:** each factor of safety is above 1 and the ordering matches
the Goodman diagram: the groove's point sits further right on the same
horizontal line, so its load line is flatter and reaches the Goodman line
only 1.31 times as far out as the point, against 1.71 for the shoulder. The run has to be done at every feature; the largest moment was not
where the spindle is weakest.

**Common errors:** checking only the section with the largest moment;
using $K_t$ instead of $K_f$ at the shoulder (gives $n = 1.59$); putting the
torsional factor on the bending stress; applying $k_c = 0.59$ to $S_e$ as well
as carrying the torsion through von Mises (that counts the torsion twice);
forgetting that the steady torque still counts at the groove through
$\sigma'_m$.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| (a) $K_f = 1.50$ and $K_{fs} = 1.29$ at the shoulder from $K_f = 1 + q(K_t - 1)$ written first | 4 |
| (b) Nominal $\sigma_a$ at each feature (63.7 and 19.1 MPa) and $\tau_m = 38.2$ MPa, with $\sigma_m = 0$ and $\tau_a = 0$ stated | 4 |
| (b) Shoulder $\sigma'_a = 95.5$ MPa and $\sigma'_m = 85.4$ MPa | 3 |
| (b) Groove $\sigma'_a = 95.5$ MPa and $\sigma'_m = 198.5$ MPa | 3 |
| (c) Goodman criterion written, then shoulder $n = 1.71$ and groove $n = 1.31$ | 4 |
| (c) Groove named as the governing feature | 2 |
| (d) $n_y = 2.41$ at the groove from $\sigma'_{\max}$; the Langer value 1.80 also earns it | 2 |
| (e) One design change that raises the governing $n$, with a number from the work that shows why. Any change that does earns it | 3 |

## Problem 4: Stationary or rotating axle: garden cart (15 pts)

**Final answers:** Design A, stationary axle: $\sigma$ from 60.4 to 181.1 MPa,
$\sigma_a = 60.4$ MPa, $\sigma_m = 120.7$ MPa, $n = 2.15$. Design B, live
axle: $\sigma_a = 181.1$ MPa, $\sigma_m = 0$, $n = 1.21$. Choose Design A.

![Left: the bending stress at one surface point of section A against time over two bumps. Design A, drawn thick, rises and falls between 60 and 181 MPa and never changes sign. Design B, drawn thin, reverses every revolution inside that same envelope, reaching plus and minus 181 MPa at the top of each bump. Right: the Goodman diagram, endurance limit 220 MPa, with Design A's point at a midrange of 120.7 and an alternating stress of 60.4 MPa, n = 2.15, and Design B's point on the alternating axis at 181.1 MPa, n = 1.21](figures/sol-p4-axles.png)

**Solution.**

**(a)** The figure's left panel is the sketch. In Design A the axle does not
turn, so a point on its bottom surface stays on the tension side and the
stress only rises and falls with the bumps. In Design B the point is carried
through tension and compression once per revolution, with the bumps setting
the size of the swing.

**(b)** With $\pi d^3 = \pi(0.015\ \text{m})^3 = 1.060 \times 10^{-5}\ \text{m}^3$:

$$\sigma_{\min} = \frac{32(20\ \text{N·m})}{\pi d^3} = 60.4\ \text{MPa}, \qquad \sigma_{\max} = \frac{32(60\ \text{N·m})}{\pi d^3} = 181.1\ \text{MPa}$$

Design A:

$$\sigma_a = \frac{181.1 - 60.4}{2} = 60.4\ \text{MPa}, \qquad \sigma_m = \frac{181.1 + 60.4}{2} = 120.7\ \text{MPa}$$

Design B: $\sigma_a = 181.1$ MPa, $\sigma_m = 0$.

**(c)** With $S_e = 220$ MPa for $d = 15$ mm, used for both designs as the
reference data says:

$$\text{A:}\quad \frac{1}{n} = \frac{60.4}{220} + \frac{120.7}{630} = 0.274 + 0.192 = 0.466, \qquad n = 2.15$$

$$\text{B:}\quad n = \frac{S_e}{\sigma_a} = \frac{220}{181.1} = 1.21$$

(Yield is the same for both, $n_y = 530/181.1 = 2.93$.)

**(d)** Design A: the same loads give almost twice the fatigue margin,
because the stationary axle turns most of the stress into midrange, which is
charged against $S_{ut}$, while the live axle puts all of it into the
alternating column, charged against $S_e$. The Meudon axle was a live axle:
its wheels turned with it, so the fixed load reversed its bending stress
every revolution, the Design B case.

**Sanity check:** Design B's point sits on the $\sigma_a$ axis, so its $n$ is
simply $S_e/\sigma_a$; Design A's peak stress is the same 181.1 MPa, so the
whole difference is in how the stress cycles, not how large it gets. A
bicycle hub is built the same way, turning on a stationary axle.

**Common errors:** treating the stationary axle as fully reversed because
"the wheel turns" (the wheel turns on bearings; the axle does not); treating
the live axle as steady; using the 20 N·m moment for Design B's amplitude;
taking $\sigma_a$ as the full range, 120.7 MPa, instead of half of it.

**Self-grading checklist (15 pts):**

| Item | Pts |
|---|---:|
| (a) Stress-time sketch for each design: A rises and falls without changing sign, B reverses every revolution | 3 |
| (b) Design A: $\sigma_a = 60.4$ MPa and $\sigma_m = 120.7$ MPa, from $\sigma_{\max}$ and $\sigma_{\min}$ with $32M/(\pi d^3)$ written first | 4 |
| (b) Design B: $\sigma_a = 181.1$ MPa, $\sigma_m = 0$ | 2 |
| (c) Goodman $n = 2.15$ for A and $n = 1.21$ for B | 4 |
| (d) Design A chosen, and the Meudon axle named as the rotating kind with its bending reversed every revolution, however it is worded | 2 |

## Problem 5: Miner's rule: BMX race axle (25 pts)

**Final answers:** $a = 1341$ MPa, $b = -0.1308$; $N(400) = 1.04 \times 10^4$
cycles, $N(300) = 9.34 \times 10^4$ cycles; the 180 MPa block causes no damage
(below $S_e$); $D = 0.0300$ per weekend; life about 33 race weekends; inspect
or replace at about 15.

![The S-N line on log-log axes from 543 MPa at 1000 cycles down to the endurance limit of 220 MPa at a million cycles, then flat. The jump landings at 400 MPa meet the line at 1.04 times 10 to the fourth cycles, the rhythm-section hits at 300 MPa at 9.34 times 10 to the fourth cycles, and the 180 MPa chain-pull line runs below the endurance limit and never meets the sloped line](figures/sol-p5-sn.png)

**Solution** (structured template; yours should have all seven parts).

- **Given:** equivalent fully reversed amplitudes per race weekend: 400 MPa
  for 200 cycles, 300 MPa for 1,000 cycles, 180 MPa for 50,000 cycles;
  $S_e = 220$ MPa, $S_{ut} = 630$ MPa, $f = 0.862$.
- **Find:** $a$, $b$; the life at each damaging amplitude; the damage per
  weekend; the weekends to failure; an inspection or replacement interval.
- **Sketch:** the S-N line with the three amplitudes marked, as in the
  figure.
- **Assumptions:** the amplitudes already carry the notch and the mean stress;
  linear damage with no load-order effect (Miner); the S-N line
  holds from $10^3$ to $10^6$ cycles, with infinite life
  below $S_e$; every weekend repeats the same blocks; the axle is uncracked.
- **Equations:**

$$a = \frac{(fS_{ut})^2}{S_e}, \qquad b = -\frac{1}{3}\log\frac{fS_{ut}}{S_e}, \qquad N = \left(\frac{\sigma_{ar}}{a}\right)^{1/b}$$

  Shigley [Eqs. (6-13) to (6-15)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/18[data-uuid-61070d938d374d23847385765420bc13]/10[data-uuid-45096c2669a14febb63defee9d49245d]/2[data-uuid-85ac956f6c5a4fc3af8f8c13a3d96ddb]/2[data-uuid-cf6a6dae7ec64808a652309aae5292a7]/2/2/4[data-uuid-5888f897820049c985a687332154df26]), §6-8, p. 319: $a$ and $b$ fix
  the line $S_f = aN^b$ through $fS_{ut}$ at $10^3$ cycles and $S_e$ at
  $10^6$; $N$ is the life at amplitude $\sigma_{ar}$.

$$D = \sum \frac{n_i}{N_i}, \qquad \text{weekends to failure} = \frac{1}{D}$$

  Shigley [Eq. (6-69)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4/2[data-uuid-954bbbfab26942cba0bf11e7238d8e0d]/38[data-uuid-297d12621a9641e6b7aa06f07274bf42]/2[data-uuid-b53a6679c89d4fc7b8d97508097b708e]/2[data-uuid-980be4517a0c4d8b8c8a6e3329911909]/2/2/4[data-uuid-acd5aa05e815439cbb4aca1aa2db0b7c]), §6-17, p. 364: $n_i$ is the number of
  cycles in block $i$ per weekend, $N_i$ its life, and failure is predicted
  at $D = 1$.

- **Solve:**
  - $fS_{ut} = 0.862(630) = 543.1$ MPa.

$$a = \frac{543.1^2}{220} = 1341\ \text{MPa}, \qquad b = -\frac{1}{3}\log\frac{543.1}{220} = -\frac{1}{3}(0.3924) = -0.1308, \qquad \frac{1}{b} = -7.645$$

$$N_{400} = \left(\frac{400}{1341}\right)^{-7.645} = 1.04 \times 10^4, \qquad N_{300} = \left(\frac{300}{1341}\right)^{-7.645} = 9.34 \times 10^4$$

  - The 180 MPa chain-pull block is below $S_e = 220$ MPa, so its life is
    infinite in this model and it adds nothing to the sum, although it
    carries 50,000 of the 51,200 cycles.

$$D = \frac{200}{1.036 \times 10^4} + \frac{1000}{9.34 \times 10^4} = 0.0193 + 0.0107 = 0.0300\ \text{per weekend}$$

$$\text{weekends to failure} = \frac{1}{0.0300} = 33$$

  - **(c)** Inspect for cracks, or replace the axle, at about **15 race
    weekends**, half the predicted 33: measured damage sums at failure
    scatter from about 0.7 to 2.2 (Shigley [§6-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4), p. 363), and
    a race weekend puts its biggest cycles in whatever order the track
    does, while Miner's rule remembers no order.
- **Sanity check:** both damaging amplitudes lie between $S_e = 220$ and
  $fS_{ut} = 543$ MPa, so their lives fall between $10^3$ and $10^6$
  cycles, as they do. The 200 landings do 64 percent of the damage with 0.4
  percent of the cycles: with $1/b = -7.6$, life goes roughly as the
  amplitude to the seventh power. What the number means for the design: the
  axle's life is set by the landings, so the interval should be counted in
  hard landings, not in miles ridden.

**Common errors:** charging damage for the 180 MPa block (below $S_e$ it is
free in this model, though not once a crack exists); using $S_{ut}$ instead of
$fS_{ut}$ in $a$ and $b$; dropping the minus sign in $1/b$ (a life under 1
cycle); summing cycles instead of the fractions $n/N$; using $f = 0.9$, which the
book recommends only below $S_{ut} = 500$ MPa, where the curve fit for $f$ stops (it gives 40 weekends here); reporting 33.3
weekends as a service life with no margin.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template, all seven parts present with something written under each, not headings alone | 5 |
| (a) $a = 1341$ MPa and $b = -0.1308$, with the two equations written first | 4 |
| (a) $N_{400} = 1.04 \times 10^4$ and $N_{300} = 9.34 \times 10^4$ cycles | 5 |
| (a) 180 MPa block excluded, with the below-$S_e$ reason | 3 |
| (b) $D = 0.030$ per weekend, with the sum of $n_i/N_i$ written out | 4 |
| (c) About 33 race weekends from $1/D$ | 2 |
| (c) An inspection or replacement interval shorter than the predicted life, in one sentence tied to that number, however it is worded | 2 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, the bottom-bracket spindle in fatigue | | 15 |
| 2, breaker bar, repeated bending and torsion | | 20 |
| 3, e-bike spindle, which feature governs | | 25 |
| 4, garden cart, stationary or rotating axle | | 15 |
| 5, BMX race axle, Miner's rule | | 25 |
| **Total** | | **100** |

That total is your self-grade. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: with an initial grade of 70
they earn back up to 70% of the 30 you missed, so up to 91.

## Sources and credits

- Problem 1: original, the course's spindle scenario
  (everyday-examples guide,
  §8) run through the rotating-shaft check of Shigley, *Mechanical Engineering
  Design*, [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392.
- Problem 2: original, in the style of the combined-loading examples of
  Shigley [§6-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4), p. 359, on the breaker bar of Homework 3; the
  shoulder factors are the first-pass values of
  [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398, and the reliability factor is from
  [Table 6-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/26[data-uuid-45fb686d6e2d4f3b844e1f8b4879e98e]/12[data-uuid-54a79d56c1a845f68671acb9e2d3e920]/2[data-uuid-dc081fbb4e134e5787cc39ec62731f62]/2[data-uuid-3e7ec3410249428abe10dcce65f4b99e]/2/2/4[data-uuid-cabbb6f3fb1546c389bbea13651608b8]), §6-9, p. 329.
- Problem 3: original, in the style of the shaft examples of Shigley
  [§7-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4), p. 392; $K_t$ and $K_{ts}$ from
  [Figures A-15-9 and A-15-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]) (Table A-15, p. 1060 onward), the
  groove factors from [Table 7-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]), p. 398.
- Problem 4: original, in the style of the fluctuating-stress examples of
  Shigley [§6-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4), p. 337, and [§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4), p. 339; the
  Meudon axle is the L24 case study.
- Problem 5: original, in the style of the cumulative-damage examples of
  Shigley [§6-17](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4), p. 363; $f$ from [Eq. (6-11)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/16[data-uuid-b160b633fb0c43e0aa9bef0b780bff18]/6[data-uuid-f2123f55ae2c4b3cbd15d864b45636a6]/2[data-uuid-5f23a28f11a14a3d8e68a0b238ba48fa]/2[data-uuid-9114ba18548d4e4d934754e8e1d3aed0]/2/2/4[data-uuid-b8f1feca89424310bf3212cc2389cb2e]), p. 318.
- Material properties from Shigley [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]), p. 1074. All figures
  are drawn for this course by
  [`figures/make_figures.py`](figures/make_figures.py); no third-party
  material.

*This guide follows the course
homework solution-guide template.*
