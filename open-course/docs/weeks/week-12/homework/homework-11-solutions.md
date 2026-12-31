# Homework 11: Solution Guide (self-grading)

**For:** Homework 11, due Friday, November 20, 2026, 5:00 pm MT.
**Released:** Monday, November 23, 2026, 8:00 am MT.
**Self-grade and corrections due:** Monday, November 30, 2026, 11:59 pm MT
(Thursday, November 26 is Thanksgiving Day, so this set's corrections are due
the Monday after Thanksgiving).
**Total: 100 points.**

## How to self-grade

Your **initial grade** for Homework 11 appears in Canvas
Grades when this guide
opens on Monday, November 23, 2026, at 8:00 am MT.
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
followed by any corrections on new pages. Everything is due Monday, November 30, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 35.9 versus 35.8 MPa), that is
rounding, full credit. If they differ by a factor of 2, 4, 6 or a power of
ten, find the reason (radius versus diameter, the 2 in $\sigma_a$, the factor
$C$, the total load versus the load per bolt, mm versus m) and note it in
your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Torque and preload: bike stem bolt (10 pts)

**Final answers:** $F_i$ = 6.00 kN; $\sigma_i$ = 423 MPa, 70% of proof; with
anti-seize the same 6 N·m gives 8.00 kN, 94% of proof.

**Solution.**

**(a)** The sketch is the problem figure with the bolt pulled out as a free
body: the preload $F_i$ stretches the bolt, and the faceplate and stem body
carry the same $F_i$ in compression onto the bar. Torque and preload,
[Eq. (8-27)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4/2[data-uuid-3a72b81299074d3dbd3078dd0cbe01e6]/36[data-uuid-2ad926c3c24543b0a5b8c75205cc1072]/2[data-uuid-0151f84dcc754af195498f7fb6e5efe5]/2[data-uuid-a29a00d0309b4f59ac91a2abddea8619]/2/2/4[data-uuid-f897bc372d97443d80e77dd3e9f5a87f]),
§8-8, p. 461, with $T$ the wrench torque, $K$ the torque coefficient and $d$
the nominal diameter:

> $T = K F_i d \quad\Rightarrow\quad F_i = \dfrac{T}{Kd} = \dfrac{6\ \text{N·m}}{0.2\,(0.005\ \text{m})} = \mathbf{6000\ N = 6.00\ kN}$

**(b)** Preload stress and the proof load for comparison:

> $\sigma_i = \dfrac{F_i}{A_t} = \dfrac{6000\ \text{N}}{14.2\ \text{mm}^2} = \mathbf{423\ MPa}, \qquad \dfrac{\sigma_i}{S_p} = \dfrac{423}{600} = \mathbf{0.70}$

A stem bolt comes out whenever the bar is changed, so the target is
$F_i = 0.75 F_p$ from
[Eq. (8-31)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/52[data-uuid-e110f00245a6435da2def21973d75c10]/2[data-uuid-a16a90c38d2a49cb8d842e3ae3c5f5eb]/2[data-uuid-501dc3fe086e462fbddea235a3585885]/2/2/4[data-uuid-77ecc99c0bc24c97bb2678a845319cd6]),
§8-9, p. 465. With $F_p = A_t S_p = 14.2(600) = 8.52$ kN, that is 6.39 kN,
and the label's 6 N·m lands at 70%, just under it. A sensible level: high
enough to keep the clamp on the bar, with a small margin below the target
for the scatter in $K$.

**(c)** With anti-seize, $K = 0.15$:

> $F_i = \dfrac{6}{0.15\,(0.005)} = \mathbf{8000\ N}, \qquad \sigma_i = \dfrac{8000}{14.2} = 563\ \text{MPa} = \mathbf{94\%\ of\ proof}$

The same torque now gives a third more preload, past the 75% target and even
past the 90% used for permanent joints. About 90% of the torque on a dry
fastener goes to friction in the threads and under the head (the L32
split of $K$), so lowering the friction sends more of the same torque into
stretching the bolt. A printed torque therefore belongs to one friction
condition, and the component manufacturer names it: thread finish, washer,
coating, and whether the threads are dry, oiled, greased or anti-seized.
Some bicycle makers require grease or anti-seize on stem bolts, and their
torque figure already accounts for it; read the instruction and use the
condition it states. On a carbon handlebar, the extra third of clamp force
is how a bar gets crushed.

**Common errors:** using the radius, 2.5 mm, for $d$ in $T = KF_id$ (the
relation uses the nominal diameter, and the preload comes out doubled);
comparing with $S_y$ instead of $S_p$ (the preload target is set against
the proof strength); concluding that a lubricant lowers the preload (it
raises it, since less of the torque is lost to friction).

**Self-grading checklist (10 pts):**

| Item | Pts |
|---|---:|
| (a) A sketch of the joint or the bolt as a free body, and $T = KF_id$ written symbolically before numbers | 2 |
| (a) $F_i$ = 6.00 kN (6000 N) | 2 |
| (b) $\sigma_i$ = 423 MPa and 70% of $S_p$ (a ratio of 0.70 is the same answer) | 2 |
| (b) A judgment on whether the level is sensible, with a reason: comparing it with the $0.75F_p$ target, or any other stated basis | 1 |
| (c) New preload about 94% of proof (8.00 kN, 563 MPa) | 1 |
| (c) One sentence tying same torque, different preload to the friction share of the torque, however it is worded | 1 |
| (c) The point that a torque figure holds only for the thread and lubrication condition the manufacturer specifies | 1 |

## Problem 2: Joint stiffness and load sharing: hanging-chair bracket (20 pts)

**Final answers:** $F_i$ = 15.0 kN; $C$ = 0.25; $F_b$ = 15.4 kN;
$F_m$ = −13.8 kN (13.8 kN of clamp left, still clamped); $P_0$ = 20.0 kN,
$n_0$ = 12.5.

**Solution.**

**(a)** Sketch: the bolt as a spring $k_b$ in tension and the clamped
bracket and arm as a spring $k_m$ in compression, side by side, with $P$
pulling the joint apart. Preload from
[Eq. (8-27)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4/2[data-uuid-3a72b81299074d3dbd3078dd0cbe01e6]/36[data-uuid-2ad926c3c24543b0a5b8c75205cc1072]/2[data-uuid-0151f84dcc754af195498f7fb6e5efe5]/2[data-uuid-a29a00d0309b4f59ac91a2abddea8619]/2/2/4[data-uuid-f897bc372d97443d80e77dd3e9f5a87f]),
§8-8, p. 461:

> $F_i = \dfrac{T}{Kd} = \dfrac{30}{0.2\,(0.010)} = \mathbf{15.0\ kN}$ per bolt

**(b)** Joint constant, the share of an external load increment the bolt
takes:

> $C = \dfrac{k_b}{k_b + k_m} = \dfrac{200}{200 + 600} = \mathbf{0.25}$

The clamped members take the other $1 - C = 75\%$ of any increment; the bolt
feels 25% of it, because the members are three times stiffer than the bolt.

**(c)** At $P$ = 1.6 kN per bolt,
[Eqs. (8-24)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4/2[data-uuid-80f0dd82b057494bb790c844ac4f63cb]/52[data-uuid-337fc058e5d34d0b810ef16bda96b810]/15:73[ber%2Cs.])
and
[(8-25)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4/2[data-uuid-80f0dd82b057494bb790c844ac4f63cb]/56[data-uuid-4daf97ea3e6f45f88a680e885c0591ca]/11:94[the%2C%20me]),
§8-7, p. 459:

> $F_b = CP + F_i = 0.25(1.6) + 15.0 = \mathbf{15.4\ kN}$

> $F_m = (1 - C)P - F_i = 0.75(1.6) - 15.0 = \mathbf{-13.8\ kN}$

$F_m$ is negative, so the members are still in compression, with 13.8 kN of
the original 15.0 kN of clamp left. The joint is clamped.

**(d)** The faces part when $F_m = 0$; the factor against separation is
[Eq. (8-30)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/38[data-uuid-0033fcc21094408090f9f20308cf1c22]/2[data-uuid-c4f79864a267494cb1f231dbfec3ddc7]/2[data-uuid-f2d30c51c3ca4c9486ad2d1aeaf013fa]/2/2/4[data-uuid-2b05d24e3fde43feb28e85891d545373]),
§8-9, p. 464:

> $P_0 = \dfrac{F_i}{1 - C} = \dfrac{15.0}{0.75} = \mathbf{20.0\ kN}$ per bolt

> $n_0 = \dfrac{F_i}{P(1 - C)} = \dfrac{15.0}{1.6\,(0.75)} = \mathbf{12.5}$ (the same as $P_0/P$)

![Bolt force and clamp force against the external load per bolt: the bolt force rises from 15 kN with slope 0.25 to 20 kN at the separation load of 20 kN and then follows the load; the clamp left in the members falls from 15 kN with slope 0.75 to zero at 20 kN; at the working load of 1.6 kN the bolt carries 15.4 kN and the clamp is 13.8 kN](figures/sol-p2-load-sharing.png)

The plot is the whole problem on one axis. At the working load the bolt
force has barely moved off the preload, and the joint could take more than
12 times the load before the faces part. Sanity check: $F_b - F_m$, with
$F_m$ as a compression, is $15.4 - 13.8 = 1.6$ kN, the applied load per bolt.
What it means for the design: 30 N·m gives $F_i/F_p = 15.0/34.8 = 43\%$,
below the $0.75F_p$ target of Eq. (8-31) (52 N·m would reach it), and the
joint is still far from separating, so the lower torque is enough here; it
matters again in Problem 3 only through $\sigma_i$.

**Common errors:** $C$ upside down, $k_m/(k_b + k_m) = 0.75$ (for a joint
with members stiffer than the bolt, the bolt's share is the small one);
putting the full 3.2 kN on one bolt; subtracting $CP$ instead of $(1 - C)P$
in the member force; reading the negative $F_m$ of Eq. (8-25) as a joint
that has opened (negative means compression, still clamped).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) A sketch of the joint: the bracket and bolts with the load, or the bolt and members as two springs | 2 |
| (a) $F_i$ = 15.0 kN from $T = KF_id$ written first | 3 |
| (b) $C$ = 0.25 from $C = k_b/(k_b + k_m)$ | 3 |
| (b) Says the clamped members carry most of an increment (75%, or the bolt 25%), however it is worded | 2 |
| (c) $F_b$ = 15.4 kN | 3 |
| (c) Member force of magnitude 13.8 kN, with the conclusion that the joint is still clamped. −13.8 kN in the sign of Eq. (8-25), or +13.8 kN as a compression, both earn it | 3 |
| (d) $P_0$ = 20.0 kN per bolt | 2 |
| (d) $n_0$ = 12.5, from $F_i/[P(1 - C)]$ or from $P_0/P$ | 2 |

## Problem 3: Bolt fatigue: the same bracket, swinging (20 pts)

**Final answers:** $\sigma_i$ = 259 MPa; $\sigma_a$ = 3.45 MPa;
$n_f$ = 22.3. Loose joint: $\sigma_a$ rises 4 times, to 13.8 MPa, and its
Goodman factor is still 8.1, so this model does not predict failure; what
it leaves out is what makes loose joints fail.

**Solution.**

**(a)** Preload stress and alternating stress,
[Eqs. (8-35)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/22[data-uuid-e1562c0fbbdb4ddbb729034ed8f0057e]/2[data-uuid-08a75a414158479d8eff31b5658d3c13]/2[data-uuid-5f5688a2fca0434a903f8adcc7b44e0a]/2/2/4[data-uuid-fc6a7ab7a7b1434da9dc3ec57a800d88])
and
[(8-36)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/26[data-uuid-45f17fa19b5b4fec8dd4283e52b6d7b2]/2[data-uuid-b5af215afce14c59b054ed5912d8a9a2]/2[data-uuid-66777f5bdd824bac8faf30bc754d57a1]/2/2/4[data-uuid-25c61f1a58ac4a7d8ea55a16e2342bd8]),
§8-11, p. 469. The bolt force swings from $F_i$ to $F_i + CP$, and the
amplitude is half the swing:

> $\sigma_i = \dfrac{F_i}{A_t} = \dfrac{15\,000}{58.0} = \mathbf{259\ MPa}$

> $\sigma_a = \dfrac{CP}{2A_t} = \dfrac{0.25(1600)}{2(58.0)} = \mathbf{3.45\ MPa}, \qquad \sigma_m = \sigma_a + \sigma_i = 262\ \text{MPa}$

Of the 1600 N swing applied to the joint, the bolt sees 400 N.

**(b)** On the Goodman diagram the bolt starts at the preload point
$(\sigma_i, 0)$ and climbs at slope 1 as the load grows, because every
newton of $CP$ adds equally to $\sigma_a$ and $\sigma_m$. Goodman along that
line,
[Eq. (8-38)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4/2[data-uuid-d0960666201348d7817c0aa90b378872]/50[data-uuid-bc4434c3ffa346d78b0a37f0a0276fc0]/2[data-uuid-a4f9648d8fcd4ff1b52b7932b3e8c67c]/2[data-uuid-3a7e24969adb40049742614dfb610874]/2/2/4[data-uuid-584a65a8037846c8b1c8c8b703950032]),
§8-11, p. 469:

> $n_f = \dfrac{S_e(S_{ut} - \sigma_i)}{S_{ut}\sigma_a + S_e(\sigma_m - \sigma_i)} = \dfrac{129(830 - 258.6)}{830(3.448) + 129(3.448)} = \dfrac{73\,710}{3307} = \mathbf{22.3}$

Since $\sigma_m - \sigma_i = \sigma_a$ here, the denominator is
$\sigma_a(S_{ut} + S_e)$; either form is the same equation.

![Goodman diagram with the Goodman line from 129 MPa on the alternating axis to 830 MPa on the midrange axis. The tight bolt's load line starts at the preload point, 259 MPa, and rises at slope 1 through the operating point (262, 3.45) MPa to the Goodman line at an alternating strength of 76.9 MPa, n_f = 22.3. The loose bolt's load line starts at the origin and rises at slope 1 through (13.8, 13.8) MPa to the Goodman line at 111.6 MPa, n = 8.1](figures/sol-p3-goodman.png)

A factor of 22 is the design intent of a preloaded joint, not an accident:
the preload keeps the faces together, so only $C$ of each load cycle reaches
the bolt.

**(c)** Loose nut: $F_i \approx 0$, the faces open, $C = 1$, and the cycle
runs from 0 to $P$:

> $\sigma_a = \sigma_m = \dfrac{P}{2A_t} = \dfrac{1600}{2(58.0)} = \mathbf{13.8\ MPa}$, which is $\mathbf{4}$ times the tight value, $1/C$

> $n = \dfrac{1}{\sigma_a/S_e + \sigma_m/S_{ut}} = \dfrac{1}{13.79/129 + 13.79/830} = \dfrac{1}{0.1069 + 0.0166} = \mathbf{8.1}$

This model does not predict that the loose bolt fails: on the load given it
still has infinite life. What the calculation does establish is the ratio.
Losing the clamp multiplies the alternating stress by $1/C$, which is 4 here
and larger in a stiffer joint.

What makes loose joints fail is outside this model. Any two of these, with
their effect on life, answer the part:

- The faces lift off and slam back every cycle, so the bolt sees an impact
  rather than a smooth ramp, and the real stress range is larger than the
  13.8 MPa computed. Life drops.
- The contact surfaces embed and wear, and vibration can turn the nut, so
  the joint loosens further as it works. The preload that protected the bolt
  keeps falling.
- The loose members slide and rock, adding bending and shear the axial
  model never sees, and fretting at the contact surfaces starts cracks.
  Life drops, often sharply.

A preloaded bolt barely feels the load cycle; a loose one feels all of it,
plus the hammering. That is why bolted joints tend to fail in fatigue after
they loosen, and why re-torque intervals exist.

**Common errors:** forgetting $C$ (13.8 MPa is the loose-joint answer, not
the tight one); forgetting the 2 (6.90 MPa, the full swing used as the
amplitude); drawing the tight bolt's load line from the origin through
(262, 3.45) MPa, which gives $n = 1/(3.45/129 + 262/830) = 2.9$ by scaling
the preload up along with the load; using an endurance limit for the bar
stock instead of the rolled-thread value, which already contains the
thread's stress concentration.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) $\sigma_i = F_i/A_t$ and $\sigma_a = CP/(2A_t)$ written symbolically | 3 |
| (a) $\sigma_i$ = 259 MPa and $\sigma_a$ = 3.45 MPa | 4 |
| (b) Goodman diagram sketched with the preload point on the $\sigma_m$ axis and a load line rising from it | 2 |
| (b) $n_f$ = 22 (22.3), from Eq. (8-38) or its equivalent form $S_e(S_{ut} - \sigma_i)/[\sigma_a(S_{ut} + S_e)]$ | 5 |
| (c) Loose $\sigma_a$ = 13.8 MPa, a rise by a factor of 4 | 2 |
| (c) $n$ = 8.1 and the conclusion that this model does not predict failure | 2 |
| (c) Two effects the model leaves out, each with what it does to fatigue life, however worded | 2 |

## Problem 4: Bolt pattern: lumber-rack arm (25 pts)

**Final answers:** $F'$ = 500 N per bolt, downward; $M$ = 400 N·m,
$r$ = 70.7 mm, $F''$ = 1414 N per bolt; the two bolts on the load side
(right-hand pair) are critical, each carrying 1.80 kN (1803 N);
$\tau$ = 35.9 MPa, $n$ = 10.6.

**Solution.**

Sketch: the pattern in face view with the centroid G at the center of the
square, the radius from G to each bolt, and the load $P$ drawn 200 mm to the
right of G.

**(a)** Primary shear, the load shared equally by the $n = 4$ bolts, in the
direction of the load
([§8-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4),
p. 475):

> $F' = \dfrac{V}{n} = \dfrac{2000}{4} = \mathbf{500\ N}$ per bolt, downward

**(b)** Moving $P$ to the centroid adds a moment, clockwise for a downward
load on the right:

> $M = Pe = 2000(0.200) = \mathbf{400\ N·m}$

Every bolt sits at the same distance from G,

> $r = \sqrt{50^2 + 50^2} = \mathbf{70.7\ mm}, \qquad \sum r^2 = 4(70.7)^2 = 20\,000\ \text{mm}^2$

so the secondary shear,
[Eq. (8-57)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4/2[data-uuid-5c87a3e2ecda4f0cb8c537ce1bf8036f]/52[data-uuid-d8e6817476124ac281b8d07a2037c38f]/36[data-uuid-ccb87419f8eb4c6f96c4959ef0fb0c2e]/2[data-uuid-15c7a7e2dc634e59b8ce4b2d83ca6d65]/2[data-uuid-f711905cfdad46a18768f7cd35900d38]/2/2/4[data-uuid-e8d3c17be6604ddf96e5dc4069d4a25e]),
§8-12, p. 480, is the same at every bolt:

> $F''_n = \dfrac{M r_n}{\sum r^2} = \dfrac{400\,000\ \text{N·mm}\,(70.7\ \text{mm})}{20\,000\ \text{mm}^2} = \mathbf{1414\ N}$

directed perpendicular to each radius, in the clockwise sense of $M$. With
four bolts at one radius this is also $M/(4r)$.

**(c)** Vector sum at each bolt ($x$ to the right, $y$ up):

| Bolt (position from G, mm) | $F''$ ($x$, $y$), N | $F'$ ($x$, $y$), N | Resultant, N |
|---|---|---|---:|
| upper right (+50, +50) | (+1000, −1000) | (0, −500) | **1803** |
| lower right (+50, −50) | (−1000, −1000) | (0, −500) | **1803** |
| upper left (−50, +50) | (+1000, +1000) | (0, −500) | 1118 |
| lower left (−50, −50) | (−1000, +1000) | (0, −500) | 1118 |

![The four bolts around centroid G, each with its secondary shear of 1414 N drawn perpendicular to its radius in the clockwise sense, the primary shear of 500 N drawn downward from the tip of it, and the resultant: 1803 N at the two right-hand bolts, where the downward parts of both add, and 1118 N at the two left-hand bolts, where they oppose](figures/sol-p4-shear-vectors.png)

At the two right-hand bolts, nearest the load, the vertical part of $F''$
points down with $F'$, so the two add:

> $F_{\max} = \sqrt{1000^2 + (1000 + 500)^2} = \mathbf{1803\ N = 1.80\ kN}$

Either right-hand bolt, or both, is the answer; they carry the same load.

**(d)** Shear on the 8 mm shank, and the shear yield strength from the
distortion-energy relation,
[Eq. (5-21)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/112[data-uuid-8288f8ffd5b0400d9dbf194a8634d8f6]/2[data-uuid-a60b3427a3f040b793f369ced5132e7a]/2[data-uuid-cffa4e6e093a4c78828c94686279f37a]/2/2/4[data-uuid-d0629302f1fb433d908c01472b23f84d]),
§5-5, p. 264:

> $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (8)^2}{4} = 50.3\ \text{mm}^2, \qquad \tau = \dfrac{F_{\max}}{A} = \dfrac{1803}{50.3} = \mathbf{35.9\ MPa}$

> $S_{sy} = 0.577 S_y = 0.577(660) = 381\ \text{MPa}, \qquad n = \dfrac{S_{sy}}{\tau} = \dfrac{381}{35.9} = \mathbf{10.6}$

Sanity check: the four resultants' vertical parts sum to
$2(1500) + 2(-500) = 2000$ N, the load, and their horizontal parts cancel.
What it means for the design: the eccentricity, not the load, sized these
bolts. The worst bolt carries 3.6 times its direct share, and a factor of
10.6 says bolt shear is not what limits this rack; the bearing of the
shanks on the thin arm and post walls, or the post itself, would be checked
next.

**Common errors:** using $e$ = 200 mm as the distance to each bolt instead
of $r$ from the pattern; adding $F'$ and $F''$ as scalars (1914 N; they are
vectors and only part of $F''$ is parallel to $F'$); naming the left-hand
bolts as critical (their secondary shear opposes the direct shear); using
$A_t$ = 36.6 mm² instead of the shank area given (49.3 MPa); taking the
moment about the edge of the plate or about one bolt instead of about G.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| A sketch of the bolt pattern with the centroid and the load (the part (c) vector sketch earns this row too if it shows them) | 3 |
| (a) $F'$ = 500 N per bolt | 3 |
| (b) $M = Pe$ = 400 N·m about the centroid | 3 |
| (b) $r$ = 70.7 mm and $F''$ = 1414 N, from $Mr_n/\sum r^2$ or the equivalent $M/(4r)$ | 5 |
| (c) Primary and secondary shear vectors sketched at all four bolts | 3 |
| (c) The right-hand bolts, nearest the load, named as critical (either one or both) | 2 |
| (c) Resultant on the critical bolt 1.80 kN (1803 N) | 3 |
| (d) $\tau$ = 35.9 MPa on the 50.3 mm² shank area | 2 |
| (d) $n$ = 10.6 against $S_{sy} = 0.577S_y$ = 381 MPa | 1 |

## Problem 5: Full joint design: air-receiver inspection cover (25 pts)

**Final answers:** separating force 11.9 kN, $P$ = 1.99 kN per screw;
$F_p$ = 21.96 kN, $F_i$ = 16.47 kN, $T$ = 26.4 N·m; $C$ = 0.20,
$F_b$ = 16.87 kN, $\sigma_b$ = 461 MPa, below $S_p$ = 600 MPa;
$n_L$ = 13.8, $n_0$ = 10.3; separation is the mode that matters.

**Solution** (structured template; yours should have all seven parts).

- **Given:** six M8 × 1.25 class 8.8 cap screws, $A_t = 36.6\ \text{mm}^2$,
  $S_p = 600$ MPa; $p = 0.9$ MPa over the O-ring diameter $D = 130$ mm;
  per screw $k_b = 150$ MN/m, $k_m = 600$ MN/m; $F_i = 0.75F_p$; $K = 0.2$,
  $d = 8$ mm.
- **Find:** $P$ per screw; $F_p$, $F_i$ and $T$; $C$, $F_b$ and
  $\sigma_b$ against $S_p$; $n_L$ and $n_0$; which failure mode matters more
  for a sealed joint.
- **Sketch:** the problem figure's section, with the pressure acting on the
  cover inside the O-ring and each screw carrying $P$ in tension; the face
  view of the six-screw circle.
- **Assumptions:** the six screws share the separating force equally; the
  pressure acts over the O-ring diameter; the flange faces meet metal to
  metal, so the given $k_m$ applies and the O-ring carries no clamp load;
  static loading at maximum pressure; linear stiffnesses while the faces
  touch.
- **Equations:** $F = p\,\pi D^2/4$ and $P = F/6$;
  $F_p = A_tS_p$ and $F_i = 0.75F_p$
  ([Eqs. (8-31)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/52[data-uuid-e110f00245a6435da2def21973d75c10]/2[data-uuid-a16a90c38d2a49cb8d842e3ae3c5f5eb]/2[data-uuid-501dc3fe086e462fbddea235a3585885]/2/2/4[data-uuid-77ecc99c0bc24c97bb2678a845319cd6])
  and
  [(8-32)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/56[data-uuid-aee76a4edee94aecb53dd9678dfcecb6]/2[data-uuid-04a100d2b9bf4888bc839531da931e9c]/2[data-uuid-1315baca4b3d4a4cb970311f62b3cda6]/2/2/4[data-uuid-25415752b1894585be3986b87aa61b5c]),
  §8-9, p. 465); $T = KF_id$ (Eq. (8-27)); $C = k_b/(k_b + k_m)$;
  $F_b = CP + F_i$ (Eq. (8-24)); $n_L = (S_pA_t - F_i)/(CP)$ and
  $n_0 = F_i/[P(1 - C)]$
  ([Eqs. (8-29)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/26[data-uuid-40584d155a204675818e8a6e0db50266]/2[data-uuid-2ed52debc3e7444e9803162e1016e469]/2[data-uuid-8985a30aab0e41d4a02032ba1f2e7d24]/2/2/4[data-uuid-7db0370da0844e9292fb0d834bb44c6e])
  and
  [(8-30)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4/2[data-uuid-a0a3c0f73d624214b7287ff7ac95729a]/38[data-uuid-0033fcc21094408090f9f20308cf1c22]/2[data-uuid-c4f79864a267494cb1f231dbfec3ddc7]/2[data-uuid-f2d30c51c3ca4c9486ad2d1aeaf013fa]/2/2/4[data-uuid-2b05d24e3fde43feb28e85891d545373]),
  §8-9, p. 464).
- **Solve:**
  - **(a)** $F = (0.9\ \text{MPa})\,\dfrac{\pi (130\ \text{mm})^2}{4} = 0.9(13\,273) = \mathbf{11.95\ kN}$, so $P = \dfrac{11\,950}{6} = \mathbf{1.99\ kN}$ per screw.
  - **(b)** $F_p = A_tS_p = 36.6(600) = \mathbf{21.96\ kN}$;
    $F_i = 0.75(21.96) = \mathbf{16.47\ kN}$;
    $T = KF_id = 0.2(16\,470)(0.008) = \mathbf{26.4\ N·m}$.
  - **(c)** $C = \dfrac{150}{150 + 600} = \mathbf{0.20}$;
    $F_b = CP + F_i = 0.20(1991) + 16\,470 = \mathbf{16.87\ kN}$;
    $\sigma_b = \dfrac{F_b}{A_t} = \dfrac{16\,870}{36.6} = \mathbf{461\ MPa} < S_p = 600$ MPa (77% of proof).
  - **(d)** $n_L = \dfrac{S_pA_t - F_i}{CP} = \dfrac{21\,960 - 16\,470}{0.20(1991)} = \dfrac{5490}{398} = \mathbf{13.8}$;
    $n_0 = \dfrac{F_i}{P(1 - C)} = \dfrac{16\,470}{1991(0.80)} = \mathbf{10.3}$.
- **Sanity check:** the screw force rises only 398 N above the preload under
  full pressure, the preloaded-joint behavior of Problem 2; the clamp left on
  the faces is $F_m = 0.80(1991) - 16\,470 = -14.9$ kN, still well in
  compression; and $T$ = 26 N·m is an ordinary wrench setting for an M8.

**(d), which mode matters.** Separation. The faces part at
$P_0 = F_i/(1 - C) = 20.6$ kN per screw, before the screws reach proof
($n_0 = 10.3$ against $n_L = 13.8$), and for a sealed joint a gap is the
failure: once the faces open the O-ring has to follow the gap to keep the
seal, and the joint leaks (or, as in the Challenger field joint, a seal that
cannot follow fast enough lets hot gas through). A screw loaded toward proof
in a joint that is still closed does no harm to the seal. So the margin the
designer manages for this cover is the clamp, $n_0$, and it is the smaller
of the two.

**Common errors:** using the six-screw total, 11.95 kN, as $P$ in the
per-screw equations (a factor of 6); setting the preload at 75% of yield
instead of proof (18.1 kN); using $D$ = 130 mm as a radius in the pressure
force (a factor of 4); using the bolt-circle diameter instead of the O-ring
diameter for the pressure area; leaving $C$ out of $F_b$ (18.5 kN; still
below $F_p$ here, but the habit is wrong).

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template present: all seven parts, including the assumptions and a sanity check | 4 |
| (a) Separating force 11.9 kN (11.95) from $p\,\pi D^2/4$, and $P$ = 1.99 kN per screw | 4 |
| (b) $F_p$ = 21.96 kN and $F_i$ = 16.47 kN | 3 |
| (b) $T$ = 26.4 N·m (26 N·m) | 2 |
| (c) $C$ = 0.20 | 2 |
| (c) $F_b$ = 16.87 kN, with $\sigma_b$ = 461 MPa compared with $S_p$ = 600 MPa | 3 |
| (d) $n_L$ = 13.8 | 2 |
| (d) $n_0$ = 10.3 | 2 |
| (d) Separation named as the mode that matters, with a reason: a sealed joint leaks once the faces open, or the O-ring must follow the gap, or it comes first ($n_0 < n_L$), however worded | 3 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Torque and preload: bike stem bolt | | 10 |
| 2, Joint stiffness and load sharing: hanging-chair bracket | | 20 |
| 3, Bolt fatigue: the same bracket, swinging | | 20 |
| 4, Bolt pattern: lumber-rack arm | | 25 |
| 5, Full joint design: air-receiver inspection cover | | 25 |
| **Total** | | **100** |

That total is your self-grade. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: with an initial grade of 70
they earn back up to 70% of the 30 you missed, so up to 91.

## Sources and credits

- Problems 1 to 5: original, in the style of the bolted-joint sections of
  Shigley, *Mechanical Engineering Design*, [Ch. 8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/298[data-uuid-ef209e955267483f95e03c3031d470a9]!/4):
  torque and preload
  ([§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4),
  p. 461), tension joints and their factors of safety
  ([§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4),
  p. 459, and
  [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4),
  p. 464), bolt fatigue
  ([§8-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4),
  p. 468), and bolt groups in shear
  ([§8-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4),
  p. 475).
- Tensile-stress areas from Table 8-1
  ([§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4),
  p. 434). The class 8.8 strengths and $S_e$ = 129 MPa are the course
  values, which Tables 8-11 and 8-17 list for M16 to M36.

*This guide follows the course
homework solution-guide template.*
