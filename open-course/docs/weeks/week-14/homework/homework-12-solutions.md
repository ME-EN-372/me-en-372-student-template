# Homework 12: Solution Guide (self-grading)

**For:** [Homework 12](index.md), due Friday, December 4, 2026, 5:00 pm MT.
**Released:** Monday, December 7, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, December 10, 2026, 11:59 pm MT.
**Total: 100 points.**

Homework 11 and Homework 12 are one set: Problems 1 to 3 are bolted joints
(Homework 11's Problems 2 to 4, with the same data) and Problems 4 to 7 are
buckling.

## How to self-grade

Your original submission set your **initial score**. Grade it against the
checklist under each problem below, in a different color of ink (or as PDF
annotations) so your marks are distinguishable from your work. Award each row
exactly as it is worded: most rows are for the process (a sketch, the
symbolic setup, units, the slenderness check), and a correct number with no
visible setup does not earn the setup rows. Then click **Take the Quiz** and answer
one question per checklist row, Earned or Not earned. Canvas adds the rows up
to your initial score.

**Corrections are optional.** They earn back a share of the points you missed,
and that share equals your initial score. Score 70 and your corrections can
earn back up to 70% of the 30 points you missed, which is 21 points, for a
recorded grade of up to 91. Score 50 and they can earn back up to 50% of the
50 points you missed, which is 25 points, for up to 75. A correction is two
parts: rework the problem, then write a similar problem of your own with new
numbers and work it with the SAFER
method. The same
rule, with how a late initial submission is handled, is in the
syllabus
under "Homework: two deadlines".

The first quiz question takes one PDF (required): the marked-up original,
followed by any corrections on new pages. Everything is due Thursday, December 10, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 943 versus 942 N, or 35.9 versus
35.8 MPa), that is rounding, full credit. If they differ by a factor of 2, 4,
16, or a power of ten, find the reason (radius versus diameter, the 2 in
$\sigma_a$, the joint constant $C$, the total load versus the load per bolt,
the end-condition $C$ versus $K = 1/\sqrt{C}$ without the square, mm⁴ versus
m⁴, GPa versus MPa) and note it in your margin.

Notation follows Shigley. In Problems 1 to 3, $C$ is the joint constant. In
Problems 4 to 7, $C$ is the end-condition constant, $l$ the length, and $k$
the radius of gyration. If you worked with the effective-length factor,
$K = 1/\sqrt{C}$ and $Kl/k$ (or $KL/r$) in place of $l/k$, every row below
accepts it.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Joint stiffness and load sharing: hanging-chair bracket (12 pts)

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
matters again in Problem 2 only through $\sigma_i$.

**Common errors:** $C$ upside down, $k_m/(k_b + k_m) = 0.75$ (for a joint
with members stiffer than the bolt, the bolt's share is the small one);
putting the full 3.2 kN on one bolt; subtracting $CP$ instead of $(1 - C)P$
in the member force; reading the negative $F_m$ of Eq. (8-25) as a joint
that has opened (negative means compression, still clamped).

**Self-grading checklist (12 pts):**
| Item | Pts |
|---|---:|
| (a) A sketch of the joint: the bracket and bolts with the load, or the bolt and members as two springs | 2 |
| (a) $F_i$ = 15.0 kN from $T = KF_id$ written first | 2 |
| (b) $C$ = 0.25 from $C = k_b/(k_b + k_m)$ | 2 |
| (b) Says the clamped members carry most of an increment (75%, or the bolt 25%), however it is worded | 1 |
| (c) $F_b$ = 15.4 kN | 1 |
| (c) Member force of magnitude 13.8 kN, with the conclusion that the joint is still clamped. −13.8 kN in the sign of Eq. (8-25), or +13.8 kN as a compression, both earn it | 2 |
| (d) $P_0$ = 20.0 kN per bolt | 1 |
| (d) $n_0$ = 12.5, from $F_i/[P(1 - C)]$ or from $P_0/P$ | 1 |

## Problem 2: Bolt fatigue: the same bracket, swinging (12 pts)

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

**Self-grading checklist (12 pts):**
| Item | Pts |
|---|---:|
| (a) $\sigma_i = F_i/A_t$ and $\sigma_a = CP/(2A_t)$ written symbolically | 1 |
| (a) $\sigma_i$ = 259 MPa and $\sigma_a$ = 3.45 MPa | 2 |
| (b) Goodman diagram sketched with the preload point on the $\sigma_m$ axis and a load line rising from it | 2 |
| (b) $n_f$ = 22 (22.3), from Eq. (8-38) or its equivalent form $S_e(S_{ut} - \sigma_i)/[\sigma_a(S_{ut} + S_e)]$ | 3 |
| (c) Loose $\sigma_a$ = 13.8 MPa, a rise by a factor of 4 | 1 |
| (c) $n$ = 8.1 and the conclusion that this model does not predict failure | 1 |
| (c) Two effects the model leaves out, each with what it does to fatigue life, however worded | 2 |

## Problem 3: Bolt pattern: lumber-rack arm (19 pts)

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

**Self-grading checklist (19 pts):**
| Item | Pts |
|---|---:|
| A sketch of the bolt pattern with the centroid and the load (the part (c) vector sketch earns this row too if it shows them) | 2 |
| (a) $F'$ = 500 N per bolt | 2 |
| (b) $M = Pe$ = 400 N·m about the centroid | 2 |
| (b) $r$ = 70.7 mm and $F''$ = 1414 N, from $Mr_n/\sum r^2$ or the equivalent $M/(4r)$ | 4 |
| (c) Primary and secondary shear vectors sketched at all four bolts | 2 |
| (c) The right-hand bolts, nearest the load, named as critical (either one or both) | 2 |
| (c) Resultant on the critical bolt 1.80 kN (1803 N) | 2 |
| (d) $\tau$ = 35.9 MPa on the 50.3 mm² shank area | 2 |
| (d) $n$ = 10.6 against $S_{sy} = 0.577S_y$ = 381 MPa | 1 |

## Problem 4: Euler basics: the PVC pipe from the class demonstration (8 pts)

**Final answers:** $k = 8.49$ mm, $l/k = 141$; $P_{cr} = 319$ N, a reading of
32.5 kg on the scale; $P_{cr}/A = 1.48$ MPa, about 3 percent of the 50 MPa
compressive strength.

**Solution.** The sketch is the statement's figure: a pinned-pinned column,
$l = 1200$ mm, loaded by $P$ at both ends. Work in N, mm and MPa
($1\ \text{MPa} = 1\ \text{N/mm}^2$), so $E = 3000$ MPa.

**(a)** Radius of gyration and slenderness ratio:

> $k = \sqrt{\dfrac{I}{A}} = \sqrt{\dfrac{1.55 \times 10^4\ \text{mm}^4}{215\ \text{mm}^2}} = \mathbf{8.49}\ \text{mm}$

> $\dfrac{l}{k} = \dfrac{1200\ \text{mm}}{8.49\ \text{mm}} = \mathbf{141}$

**(b)** Euler load, Shigley
[Eq. (4-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/14[data-uuid-a9082390a4434048aa251c70827e7936]/2[data-uuid-78ba70082b8e4cb383408c8f93a520d0]/2[data-uuid-a8f91e16043640519902c3b896b43ba1]/2/2/4[data-uuid-0d0719d3792b480fb23c7ea35f8e7d81])
(§4-12, p. 218), with $C = 1$:

> $P_{cr} = \dfrac{C\pi^2EI}{l^2} = \dfrac{(1)\pi^2(3000\ \text{MPa})(1.55 \times 10^4\ \text{mm}^4)}{(1200\ \text{mm})^2} = \mathbf{319}\ \text{N}$

> $m = \dfrac{P_{cr}}{g} = \dfrac{319\ \text{N}}{9.81\ \text{m/s}^2} = \mathbf{32.5}\ \text{kg}$ on the luggage scale

A person can push that hard with two hands, which is why the demonstration
works.

**(c)** Stress at buckling:

> $\dfrac{P_{cr}}{A} = \dfrac{319\ \text{N}}{215\ \text{mm}^2} = \mathbf{1.48}\ \text{MPa}, \qquad \dfrac{1.48}{50} = 0.030$

The pipe buckles at 3 percent of the stress that would crush it: it runs out
of stiffness ($E$, $I$ and $l$), not strength. A stronger PVC with the same
$E$ would buckle at the same 319 N.

**Common errors:** $k = I/A$ without the square root (gives 72.1 mm);
mixing units, for example $I$ in mm⁴ with $E$ in Pa and $l$ in m (off by a
power of ten; stay in N, mm, MPa or convert everything to SI); reporting
the scale reading as $P_{cr}$ in kilograms without dividing by $g$ (a
factor of 9.81).

**Self-grading checklist (8 pts):**
| Item | Pts |
|---|---:|
| (a) $k = 8.49$ mm from $k = \sqrt{I/A}$, and $l/k = 141$ | 2 |
| (b) Euler equation written symbolically, then $P_{cr} = 319$ N | 3 |
| (b) Scale reading of about 32.5 kg (any value from 32 to 33 kg) | 1 |
| (c) $P_{cr}/A = 1.48$ MPa, about 3 percent of 50 MPa, and a sentence saying the pipe fails by losing stability (stiffness), not by crushing, however it is worded | 2 |

## Problem 5: End conditions: a floor-to-ceiling cat-tree pole (15 pts)

**Final answers:** $I = 7.68 \times 10^3$ mm⁴, $A = 110.7$ mm², $k = 8.33$ mm,
$l/k = 288$, above $(l/k)_1 = 71.6$; pinned ends $P_{cr} = 943$ N, $n = 2.10$;
fixed ends 3.77 kN with the theoretical $C = 4$ and 1.13 kN with the
recommended $C = 1.2$, both still Euler; rate the pole on $C = 1$ (or at most
1.2), $n = 2.10$ (or 2.51).

**Solution.** The sketch is the tube between floor and ceiling with $P$
pushing on each end, as in the statement's figure. Inside diameter
$d_i = 25 - 2(1.5) = 22$ mm.

**(a)** Section properties:

> $I = \dfrac{\pi\left(d_o^4 - d_i^4\right)}{64} = \dfrac{\pi\left(25^4 - 22^4\right)}{64} = \mathbf{7.68 \times 10^3}\ \text{mm}^4$

> $A = \dfrac{\pi\left(d_o^2 - d_i^2\right)}{4} = \dfrac{\pi\left(25^2 - 22^2\right)}{4} = \mathbf{110.7}\ \text{mm}^2, \qquad k = \sqrt{\dfrac{I}{A}} = \mathbf{8.33}\ \text{mm}$

> $\dfrac{l}{k} = \dfrac{2400}{8.33} = \mathbf{288}$

Transition for 6061-T6 with $C = 1$, Shigley
[Eq. (4-45)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/52[data-uuid-61c9bbdca4094222892c484067966d9a]/6[data-uuid-615b5d1ebf2e412a98fc2c0385960fcc]/8[data-uuid-9fa63b8decaf4c25812f97695293f465]/3:0[%2C%20yi])
(§4-12, p. 221):

> $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2} = \left(\dfrac{2\pi^2(1)(71\,700)}{276}\right)^{1/2} = \mathbf{71.6}$

$288 > 71.6$, so the tube is an Euler column, and by a wide margin.

**(b)** Pinned ends, Shigley
[Eq. (4-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/14[data-uuid-a9082390a4434048aa251c70827e7936]/2[data-uuid-78ba70082b8e4cb383408c8f93a520d0]/2[data-uuid-a8f91e16043640519902c3b896b43ba1]/2/2/4[data-uuid-0d0719d3792b480fb23c7ea35f8e7d81]),
p. 218:

> $P_{cr} = \dfrac{C\pi^2EI}{l^2} = \dfrac{(1)\pi^2(71\,700\ \text{MPa})(7676\ \text{mm}^4)}{(2400\ \text{mm})^2} = \mathbf{943}\ \text{N}$

> $n = \dfrac{P_{cr}}{P} = \dfrac{943}{450} = \mathbf{2.10}$

**(c)** $P_{cr}$ is proportional to $C$, and so is $(l/k)_1^2$
(Table 4-3, [§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4), p. 219):

| Fixed ends | $C$ | $P_{cr} = C(943\ \text{N})$ | $(l/k)_1 = 71.6\sqrt{C}$ | Euler? | $n$ at 450 N |
|---|---:|---:|---:|---|---:|
| Theoretical | 4 | **3.77 kN** | 143.2 | yes, $288 > 143.2$ | 8.38 |
| Recommended | 1.2 | **1.13 kN** | 78.4 | yes, $288 > 78.4$ | 2.51 |

In effective-length form the theoretical case is $K = 0.5$ and
$Kl/k = 144$ against the $C = 1$ transition of 71.6, the same comparison.

**(d)** Rate the pole on pinned ends, $C = 1$, which gives $n = 2.10$ at
450 N. A rubber pad on a textured ceiling and a spring foot cannot stop the
ends from rotating, and Table 4-3's conservative column puts even nominally
fixed ends at $C = 1$. Shigley's recommended 1.2 ($n = 2.51$) also earns
full credit; the theoretical $C = 4$ does not, because it would
overstate the pole's capacity by four times.

**Common errors:** treating the tube as a solid 25 mm rod
($I = 1.92 \times 10^4$ mm⁴, 2.5 times too high); taking the inside diameter
as 23.5 mm (the wall comes off both sides); dividing by $K$ instead of
$K^2$, so that fixed ends come out 2 times pinned instead of 4 times; using the $C = 1$ transition for the fixed case without scaling it
(harmless here, since 288 clears both, but wrong in general); rating on the
theoretical $C = 4$.

**Self-grading checklist (15 pts):**
| Item | Pts |
|---|---:|
| (a) $I = 7.68 \times 10^3$ mm⁴, $A = 110.7$ mm² and $k = 8.33$ mm from the tube formulas with $d_i = 22$ mm | 2 |
| (a) $l/k = 288$ compared with $(l/k)_1 = 71.6$, Euler confirmed | 2 |
| (b) Euler equation written symbolically, then $P_{cr} = 943$ N | 3 |
| (b) $n = 2.10$ at 450 N | 1 |
| (c) Fixed ends with the theoretical $C = 4$ (or $K = 0.5$): $P_{cr} = 3.77$ kN | 2 |
| (c) Fixed ends with the recommended $C = 1.2$ (or $K = 0.913$): $P_{cr} = 1.13$ kN | 2 |
| (c) Euler still applies in both fixed cases, by any correct check (transitions 143.2 and 78.4 against 288, or $Kl/k$ against 71.6) | 1 |
| (d) Rates the pole on $C = 1$ or $C = 1.2$ (not the theoretical 4) and states the matching factor of safety, 2.10 or 2.51 | 2 |

## Problem 6: Johnson column: a basement jack post (15 pts)

**Final answers:** $I = 4.59 \times 10^5$ mm⁴, $A = 688$ mm², $k = 25.8$ mm,
$l/k = 92.9$, below $(l/k)_1 = 136.3$, so Johnson; $P_{cr}/A = 168.9$ MPa,
$P_{cr} = 116$ kN, $n = 3.87$; Euler would say 163 kN, 40 percent high; with
the 15 mm offset the largest stress at 30 kN is 91.3 MPa, 2.09 times the
centric 43.6 MPa.

![Column curve for AISI 1018 hot-rolled steel: the Johnson parabola in blue from S y = 220 MPa at l/k = 0 down to the transition at l/k = 136.3, where it meets the Euler curve, drawn solid above the transition and dashed below it; the jack post sits on the Johnson parabola at l/k = 92.9 and 168.9 MPa, with the misapplied Euler value of 236.7 MPa directly above it and above S y; the 16 mm bench leg of Problem 5 sits on the Euler curve at l/k = 175 and 66.7 MPa](figures/sol-p3-column-curve.png)

**Solution.** The sketch is the statement's figure: a pinned-pinned tube,
$l = 2400$ mm, with the beam load on top. Inside diameter 70 mm.

**(a)** Section and slenderness:

> $I = \dfrac{\pi\left(76^4 - 70^4\right)}{64} = \mathbf{4.59 \times 10^5}\ \text{mm}^4, \qquad A = \dfrac{\pi\left(76^2 - 70^2\right)}{4} = \mathbf{688}\ \text{mm}^2$

> $k = \sqrt{\dfrac{I}{A}} = \mathbf{25.8}\ \text{mm}, \qquad \dfrac{l}{k} = \dfrac{2400}{25.8} = \mathbf{92.9}$

> $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2} = \left(\dfrac{2\pi^2(1)(207\,000)}{220}\right)^{1/2} = \mathbf{136.3}$

$92.9 < 136.3$: an intermediate column, so the **Johnson** formula governs.

**(b)** Johnson, Shigley
[Eq. (4-48)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4/2[data-uuid-2ccc8f19042244cd88eef2e9958e2287]/20[data-uuid-ac7ac53fff25492ea4511c75bed86ae0]/6[data-uuid-5a04038bcbec49548dfa2dcc21527450]/10[data-uuid-c4842e97aaf8463cad2ca993ce9ecef5]/2[data-uuid-d0be5ed4c24040e19957f7293a59c25a]/2[data-uuid-867c04ceabff426aaee2aa415c2c5a82]/2/2/4[data-uuid-1a85d70b3ccd49e08c6976436ed7b5fd])
(§4-13, p. 222):

> $\dfrac{P_{cr}}{A} = S_y - \left(\dfrac{S_y\,l}{2\pi k}\right)^2\dfrac{1}{CE} = 220 - \left(\dfrac{220(92.9)}{2\pi}\right)^2\dfrac{1}{(1)(207\,000)} = 220 - 51.1 = \mathbf{168.9}\ \text{MPa}$

> $P_{cr} = (168.9\ \text{MPa})(688\ \text{mm}^2) = \mathbf{116}\ \text{kN}, \qquad n = \dfrac{116}{30} = \mathbf{3.87}$

Sanity check: 168.9 MPa sits between $S_y/2 = 110$ MPa (the value at the
transition) and $S_y = 220$ MPa (the value at $l/k = 0$), as every Johnson
answer must.

**(c)** Euler, misapplied:

> $\dfrac{P_{cr}}{A} = \dfrac{\pi^2E}{(l/k)^2} = \dfrac{\pi^2(207\,000)}{92.9^2} = 236.7\ \text{MPa}, \qquad P_{cr} = (236.7)(688) = \mathbf{163}\ \text{kN}$

> $\dfrac{163}{116} = 1.40$, so Euler is **40 percent** high

Euler assumes the tube stays elastic until it buckles, but 236.7 MPa is
above the 220 MPa yield strength (163 kN is even above the 151 kN that
would squash the whole section, $AS_y$). A real intermediate column starts
to yield first, helped along by small crookedness and residual stresses,
and once it yields it loses the stiffness the Euler derivation relies on.
The figure above shows the gap: the dashed Euler curve climbs past $S_y$
while the Johnson parabola bends over to meet it.

**(d)** Secant formula, Shigley
[Eq. (4-53)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4/4[data-uuid-35f121b1e0b940c49cf1e9bd1c419a0a]/32[data-uuid-6145660d430f4b93a090b1b286c1b9e6]/2[data-uuid-59281cd144e24613b7cec69b16886195]/2[data-uuid-9c1580010f2743358dcb8e284111058b]/2/2/4[data-uuid-1f2c1b8404044796b206ccacbfaf939b])
(§4-14, p. 223), with $e = 15$ mm, $c = 76/2 = 38$ mm and $P = 30$ kN:

> $\dfrac{P}{A} = \dfrac{30\,000\ \text{N}}{688\ \text{mm}^2} = 43.6\ \text{MPa}, \qquad \dfrac{ec}{k^2} = \dfrac{(15)(38)}{25.8^2} = 0.854$

> $\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}} = \dfrac{2400}{2(25.8)}\sqrt{\dfrac{30\,000}{(688)(207\,000)}} = 0.674\ \text{rad}, \qquad \sec(0.674) = 1.280$

> $\sigma_c = \dfrac{P}{A}\left[1 + \dfrac{ec}{k^2}\sec\left(\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}}\right)\right] = 43.6\left[1 + 0.854(1.280)\right] = \mathbf{91.3}\ \text{MPa}$

The offset more than doubles the peak stress (2.09 times the centric
43.6 MPa): the post bends from the first newton rather than staying
straight until it buckles, so its real margin is well below the 3.87 of
part b. For reference only (not asked, and not graded): solving
[Eq. (4-53)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4/4[data-uuid-35f121b1e0b940c49cf1e9bd1c419a0a]/32[data-uuid-6145660d430f4b93a090b1b286c1b9e6]/2[data-uuid-59281cd144e24613b7cec69b16886195]/2[data-uuid-9c1580010f2743358dcb8e284111058b]/2/2/4[data-uuid-1f2c1b8404044796b206ccacbfaf939b]) for the load that brings $\sigma_c$ to $S_y$ gives about 61 kN,
a factor of about 2.0 against first yield. A load plate centered on the
post is worth having.

**Common errors:** picking Euler because 2.4 m "sounds long" (the
slenderness ratio decides, not the length); dropping the square in the
Johnson term; putting $E$ in GPa into the Johnson term (the correction comes
out 1000 times too large and the stress negative); evaluating the secant with
the calculator in degrees ($\sec 0.674° = 1.0001$, which hides the
amplification); using the wall thickness or the inside radius for $c$
instead of the outside radius; comparing with $k$ instead of $k^2$ in
$ec/k^2$.

**Self-grading checklist (15 pts):**
| Item | Pts |
|---|---:|
| (a) $I = 4.59 \times 10^5$ mm⁴, $A = 688$ mm², $k = 25.8$ mm, and $l/k = 92.9$ | 2 |
| (a) $(l/k)_1 = 136.3$, and Johnson named as the governing formula | 2 |
| (b) Johnson formula written symbolically, then $P_{cr}/A = 168.9$ MPa and $P_{cr} = 116$ kN | 4 |
| (b) $n = 3.87$ (3.9 is fine) at 30 kN | 1 |
| (c) Euler value 163 kN (or 236.7 MPa) and 40 percent high | 2 |
| (c) A sentence saying the post yields (goes inelastic) before the Euler load is reached, for example because Euler's stress is above $S_y$, however it is worded | 1 |
| (d) Secant formula evaluated with $ec/k^2 = 0.854$ and the angle in radians: $\sigma_c = 91.3$ MPa against $P/A = 43.6$ MPa | 2 |
| (d) A sentence saying the offset cuts the post's margin (for example, because it bends the post from the start), however it is worded | 1 |

## Problem 7: Buckling design: a replacement workbench leg (19 pts)

**Final answers:** required $d = 15.6$ mm; select 16 mm, $P_{cr} = 13.4$ kN,
$n = 3.35$; $l/k = 175 > (l/k)_1 = 136.3$, so Euler applies;
$P/A = 19.9$ MPa, a yield factor of 11.1, so buckling governs.

**Solution** (structured template; yours should have all seven parts).

- **Given:** solid round 1018 hot-rolled steel leg; $l = 700$ mm, pinned
  ends ($C = 1$); $P = 4.0$ kN; $n_d = 3$; $E = 207$ GPa, $S_y = 220$ MPa;
  stock diameters 12, 14, 15, 16, 18, 20 mm.
- **Find:** required $d$; the stock size and its $P_{cr}$ and $n$; whether
  Euler applies; which failure mode governs.
- **Sketch:** the statement's figure: a pinned-pinned rod, $P$ at each end,
  circular section of unknown $d$.
- **Assumptions:** straight rod, load along its axis; pivots that cannot
  resist rotation, so $C = 1$ (also Table 4-3's conservative value); static
  load; Euler assumed first and checked in part c.
- **Equations:** $P_{cr} = n_d P$;
  $P_{cr} = \dfrac{C\pi^2EI}{l^2}$ with $I = \dfrac{\pi d^4}{64}$; for a solid
  round $k = \sqrt{I/A} = d/4$;
  $(l/k)_1 = (2\pi^2CE/S_y)^{1/2}$.
- **Solve:**

  **(a)** Required capacity and diameter. Substituting $I = \pi d^4/64$ and
  solving for $d$ gives Shigley's
  [Eq. (4-46)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4/2[data-uuid-d7a09d083c924784a0834e507fc10048]/52[data-uuid-61c9bbdca4094222892c484067966d9a]/8[data-uuid-21a39b992640480abc1c417faa3b0960]/12[data-uuid-a02e4c2b892644a6be511d2f05059c85]/2[data-uuid-22355ed5e7fa4e84a65c521165061878]/2[data-uuid-c6e93766ece34de1a06272476e724175]/2/2/4[data-uuid-6e38bfaaf78c4f09aa93666782e16c74])
  (§4-12, p. 221):

  > $P_{cr} = n_d P = 3(4.0\ \text{kN}) = \mathbf{12.0}\ \text{kN}$

  > $d = \left(\dfrac{64P_{cr}l^2}{\pi^3CE}\right)^{1/4} = \left(\dfrac{64(12\,000\ \text{N})(700\ \text{mm})^2}{\pi^3(1)(207\,000\ \text{MPa})}\right)^{1/4} = \mathbf{15.6}\ \text{mm}$

  **(b)** The smallest stocked size at or above 15.6 mm is **16 mm**
  (15 mm would give $n = 2.59$, short of 3):

  > $I = \dfrac{\pi(16)^4}{64} = 3217\ \text{mm}^4, \qquad P_{cr} = \dfrac{\pi^2(207\,000)(3217)}{700^2} = \mathbf{13.4}\ \text{kN}, \qquad n = \dfrac{13.4}{4.0} = \mathbf{3.35}$

  **(c)** Euler check:

  > $k = \dfrac{d}{4} = 4.0\ \text{mm}, \qquad \dfrac{l}{k} = \dfrac{700}{4.0} = \mathbf{175}$

  > $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(207\,000)}{220}\right)^{1/2} = \mathbf{136.3}$

  $175 > 136.3$, so the rod is an Euler column and part a used the right
  equation. Had it come out below 136.3, the design would have to be redone
  with the Johnson form, Shigley
  [Eq. (4-49)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4/2[data-uuid-2ccc8f19042244cd88eef2e9958e2287]/20[data-uuid-ac7ac53fff25492ea4511c75bed86ae0]/8[data-uuid-e70092dc41634119add319776073d4ab]/6[data-uuid-c1bb1f1167314f30be1d4806da6dce2c]/2[data-uuid-3da655f1dad046359897511a22f073d4]/2[data-uuid-3c1f956a5e474e28bbb86323a4884540]/2/2/4[data-uuid-cefd69c30e374efaaf7c54544ae2a790])
  (§4-13, p. 222).

  **(d)** Direct stress:

  > $A = \dfrac{\pi(16)^2}{4} = 201.1\ \text{mm}^2, \qquad \dfrac{P}{A} = \dfrac{4000}{201.1} = \mathbf{19.9}\ \text{MPa}, \qquad \dfrac{S_y}{P/A} = \dfrac{220}{19.9} = 11.1$

  Buckling governs: the factor against buckling is 3.35 and against yield
  11.1, and the rod is slender ($175 > 136.3$), so it would bow at 13.4 kN
  long before the 44.2 kN ($AS_y$) needed to squash it.
- **Sanity check:** rounding up gives $n$ a little above the target
  (3.35 against 3) ✓; the stress at the critical load,
  $13\,400/201.1 = 66.7$ MPa, is well below $S_y$, as it must be for an
  Euler column ✓ (the leg's point on the column curve under Problem 6).
  For the design: the leg is limited by stiffness, not strength, so a tube
  with a slightly larger outside diameter would carry the same load with
  less steel.

**Common errors:** sizing with $P$ instead of $n_d P$ (gives $d = 11.8$ mm,
under-designed by the whole design factor); $k = d/2$ (that is the radius,
not the radius of gyration; for a solid round $k = d/4$); rounding down to
15 mm ($n = 2.59 < 3$); skipping the Euler check in part c, which is what
licenses the equation used in part a.

**Self-grading checklist (19 pts):**
| Item | Pts |
|---|---:|
| Full structured template present (Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check) | 4 |
| (a) Required $P_{cr} = n_d P = 12.0$ kN | 2 |
| (a) Euler equation solved symbolically for $d$ (Eq. (4-46) or an equivalent form), then $d = 15.6$ mm | 5 |
| (b) 16 mm selected, with $P_{cr} = 13.4$ kN and $n = 3.35$ | 4 |
| (c) $l/k = 175$ compared with $(l/k)_1 = 136.3$, Euler confirmed | 3 |
| (d) $P/A = 19.9$ MPa compared with $S_y$ (a yield factor of 11.1, or $AS_y = 44.2$ kN against 13.4 kN), and buckling named as the governing mode | 1 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Joint stiffness and load sharing: hanging-chair bracket | | 12 |
| 2, Bolt fatigue: the same bracket, swinging | | 12 |
| 3, Bolt pattern: lumber-rack arm | | 19 |
| 4, Euler basics: the PVC pipe from the class demonstration | | 8 |
| 5, End conditions: a floor-to-ceiling cat-tree pole | | 15 |
| 6, Johnson column: a basement jack post | | 15 |
| 7, Buckling design: a replacement workbench leg | | 19 |
| **Total** | | **100** |

That total is your initial score. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: 70 earns back up to 70% of the
30 you missed, so up to 91.

## Sources and credits

- Problems 1 to 3: original, in the style of the bolted-joint sections of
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
- Problems 4, 5 and 7: in the style of the long-column problems of Shigley,
  *Mechanical Engineering Design*,
  [§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4),
  p. 218; the PVC pipe is the L36 demonstration.
- Problem 6: in the style of Shigley
  [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4),
  p. 221, and
  [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4),
  p. 223.
- Material properties: steel modulus from Shigley
  [Table A-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4)
  and 1018 hot-rolled yield strength from
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074.
- Figures: drawn for this course with Python and matplotlib.

*This guide follows the course
homework solution-guide template.*
