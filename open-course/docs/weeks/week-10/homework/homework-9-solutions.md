# Homework 9: Solution Guide (self-grading)

**For:** Homework 9, due Friday, November 6, 2026, 5:00 pm MT.
**Released:** Monday, November 9, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, November 12, 2026, 11:59 pm MT.
**Total: 100 points.**

## How to self-grade

Your **initial grade** for Homework 9 appears in Canvas
Grades when this guide
opens on Monday, November 9, 2026, at 8:00 am MT.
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
followed by any corrections on new pages. Everything is due Thursday, November 12, 2026, 11:59 pm MT.

If your numbers differ slightly (e.g., 1.74 vs 1.73), that's rounding, full
credit. If they differ by a factor of 2 or more, find the reason (radius vs.
diameter, a missing $k_c$ or $K_f$, a positive $b$) and note it in your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Thin-walled boiler: espresso machine (10 pts)

**Final answers:** $r_i/t = 25$, so the thin-wall model applies;
$\sigma_t = 37.5$ MPa, $\sigma_l = 18.75$ MPa; the boiler splits along its
axis because the hoop stress is twice the longitudinal stress.

![Stress element on the boiler wall: 37.5 MPa tangential (hoop) stress acting around the girth and 18.75 MPa longitudinal stress acting along the axis, no shear, with a crack drawn along the axis, across the larger stress](figures/sol-p1-wall-element.png)

**Solution.**

**(a)** With $r_i = d_i/2 = 50$ mm:

> $\dfrac{r_i}{t} = \dfrac{50\ \text{mm}}{2\ \text{mm}} = \mathbf{25} \ge 10$, so the thin-wall model applies (Shigley [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4), p. 138).

**(b)** The two thin-wall stresses, with $p$ the internal pressure, $d_i$ the
inside diameter and $t$ the wall thickness:

> $\sigma_t = \dfrac{p\,d_i}{2t} = \dfrac{(1.5\ \text{MPa})(100\ \text{mm})}{2(2\ \text{mm})} = \mathbf{37.5}\ \text{MPa}$

> $\sigma_l = \dfrac{p\,d_i}{4t} = \dfrac{(1.5\ \text{MPa})(100\ \text{mm})}{4(2\ \text{mm})} = \mathbf{18.75}\ \text{MPa}$

Both are tensile, and no shear acts on an element aligned with the axis, so
they are principal stresses. Sanity check: a 2 mm wall holding 15 bar at a
radius 25 times its thickness should see a stress about 25 times the pressure,
and $37.5/1.5 = 25$.

**(c)** The hoop stress (37.5 MPa) is twice the longitudinal stress
(18.75 MPa), and a crack opens across the larger stress, so the wall tears
along a line parallel to the axis. For the design, the hoop stress is the one
that sets the wall thickness, which is Problem 2.

**Common errors:** using the diameter where the radius belongs,
$\sigma_t = p\,d_i/t$ (twice too large); swapping the two formulas; checking
$d_i/t = 50$ against 10 instead of $r_i/t$ (it passes either way here, but not
in general).

**Self-grading checklist (10 pts):**

| Item | Pts |
|---|---:|
| Sketch of the vessel with $p$, $d_i$ (or $r_i$) and $t$ labeled | 2 |
| (a) $r_i/t = 25 \ge 10$, thin wall applies ($25.5$ on the mean radius also earns it) | 2 |
| (b) $\sigma_t = 37.5$ MPa from $\sigma_t = p\,d_i/(2t)$ or $p\,r_i/t$, with units ($38.25$ MPa on the mean radius also earns it) | 3 |
| (b) $\sigma_l = 18.75$ MPa (18.8; $19.1$ MPa on the mean radius also earns it) | 2 |
| (c) The split runs along the axis because $\sigma_t$ is twice $\sigma_l$ and the crack opens across the larger stress | 1 |

## Problem 2: Sizing a wall: shop air-compressor tank (20 pts)

**Final answers:** $t_{min} = 1.54$ mm, so choose 1.6 mm; $r_i/t = 97.5$
(93.8 at 1.6 mm), thin wall valid; the caps need only half the thickness,
0.77 mm; the long seam carries the hoop stress, twice the stress across a girth
seam.

![Two free-body diagrams. Left: half of the cylinder cut along a length l, with the pressure force p times d_i times l on the cut balanced by the two wall forces sigma_t times t times l. Right: a hemispherical cap cut at its rim, with the pressure force p times pi r squared balanced by the wall stress sigma times t acting around the rim, which totals sigma times 2 pi r t](figures/sol-p2-free-bodies.png)

**Solution.**

**(a)** The largest normal stress in the shell is the hoop stress. From the
left free body, $p\,d_i\,l = 2\,\sigma_t\,t\,l$, so
$\sigma_t = p\,d_i/(2t) = p\,r_i/t$. Set it equal to the allowable stress
$S_y/n$ and solve for $t$:

> $\dfrac{p\,r_i}{t} = \dfrac{S_y}{n} \quad\Rightarrow\quad t = \dfrac{n\,p\,r_i}{S_y}$

> $t_{min} = \dfrac{4(1.0\ \text{MPa})(150\ \text{mm})}{390\ \text{MPa}} = \mathbf{1.54}\ \text{mm}$

Sanity check: a larger $n$ or a higher pressure must give a thicker wall, and
this form does.

**(b)** $r_i/t = 150/1.54 = 97.5$, and $150/1.6 = 93.8$ at the chosen size,
both far above 10, so the thin-wall model holds. Choose **1.6 mm**, the next
stock size up; rounding down to 1.2 mm would put the hoop stress at
$1.0(150)/1.2 = 125$ MPa and the design factor at 3.1. At 1.6 mm,
$\sigma_t = 1.0(150)/1.6 = 93.8$ MPa and $n = 390/93.8 = 4.16$.

**(c)** Cut a hemispherical cap at its rim (right free body):

> $p\,\pi r^2 = \sigma\,(2\pi r\,t) \quad\Rightarrow\quad \sigma = \dfrac{p\,r}{2t}$

A sphere carries half the cylinder's hoop stress at the same radius and
thickness, and the same stress in every direction, so for the same allowable
stress the cap needs half the thickness: $t = n\,p\,r/(2S_y) = 0.77$ mm. In
practice caps are formed from the same or heavier sheet, because forming thins
the sheet and the cap-to-shell joint carries local bending.

**(d)** The stress acting across the long seam is the hoop stress,
$\sigma_t = 93.8$ MPa at 1.6 mm; the stress across a girth seam is the
longitudinal stress, $\sigma_l = p\,r_i/(2t) = 46.9$ MPa. The **long seam**
carries twice the stress, so it is the weld whose quality matters
most.

**Common errors:** using $d_i = 300$ mm as the radius (doubles $t$);
$t = p\,r_i/(n\,S_y)$, with $n$ in the denominator, which gives a thinner wall
for a larger design factor; rounding 1.54 down to 1.2 mm; answering (d) with
the stress *along* the weld instead of *across* it.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| Sketch or free body with $p$, $d_i$ (or $r_i$), $t$ and the hoop stress shown | 2 |
| (a) $t = n\,p\,r_i/S_y$ (or $n\,p\,d_i/(2S_y)$) derived symbolically, with the hoop stress named as the largest normal stress | 5 |
| (a) $t_{min} = 1.54$ mm with units ($1.55$ mm from the mean radius also earns it) | 4 |
| (b) Thin-wall check ($r_i/t$ about 94 to 98, at least 10) and 1.6 mm chosen as the next stock size up | 4 |
| (c) $\sigma = p\,r/(2t)$ for the cap, so it needs half the thickness | 3 |
| (d) The long seam carries the larger stress ($\sigma_t$ against $\sigma_l$ across a girth seam), twice as large | 2 |

## Problem 3: 3D Mohr's circle: the hidden maximum shear (25 pts)

**Final answers:** in-plane principal stresses 85 and 35 MPa; $\sigma_3 = 0$
(free surface), so $(\sigma_1, \sigma_2, \sigma_3) = (85, 35, 0)$ MPa;
$\tau$ in-plane $= 25$ MPa, absolute $\tau_{max} = 42.5$ MPa on planes at 45°
between the $\sigma_1$ direction and the surface normal; $n = 2.59$ by maximum
shear stress and $2.97$ by distortion energy, maximum shear stress lower by a
factor of 1.15.



**Solution.**

**(a)** Mohr's circle for the in-plane state, center $C$ and radius $R$
(Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102):

> $C = \dfrac{\sigma_x + \sigma_y}{2} = \dfrac{80 + 40}{2} = 60\ \text{MPa}$

> $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{20^2 + 15^2} = 25\ \text{MPa}$

> $C \pm R = \mathbf{85}\ \text{and}\ \mathbf{35}\ \text{MPa}$

Check: $85 + 35 = 80 + 40$.

**(b)** Nothing acts on the gauged face, so the normal and shear stresses on
that plane are zero: it is a principal plane with principal stress **0**.
Ordered: $\sigma_1 = 85$, $\sigma_2 = 35$, $\sigma_3 = 0$ MPa.

**(c)** Three circles, one for each pair of principal stresses (figure above;
Shigley [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109): from 35 to 85 (center 60,
radius 25), from 0 to 35 (center 17.5, radius 17.5), and from 0 to 85 (center
42.5, radius 42.5), which encloses the other two.

**(d)** The maximum in-plane shear stress is the radius of the in-plane
circle, **25 MPa**. The absolute maximum is the radius of the largest circle:

> $\tau_{max} = \dfrac{\sigma_1 - \sigma_3}{2} = \dfrac{85 - 0}{2} = \mathbf{42.5}\ \text{MPa}$

It acts on the planes at 45° between the $\sigma_1$ direction and the surface
normal: planes that contain the $\sigma_2$ direction and are tilted 45° out of
the surface.

**(e)** When the two in-plane principal stresses have the **same sign**, the
zero out-of-plane stress becomes $\sigma_3$ (or $\sigma_1$, if both are
compressive), and the circle through zero is the largest. When they have
opposite signs they straddle zero and the in-plane circle is already the
largest.

**(f)** Maximum shear stress theory
([Eq. (5-3)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4/2[data-uuid-ea702625a1944294b040d0fb0c5feb9e]/22[data-uuid-ca84c730b25342388d9b4f9465ddf343]/2[data-uuid-577f377f023b423b8266800e46832b92]/2[data-uuid-65e5df0671e242058b5dbe048a0f0ec2]/2/2/4[data-uuid-05098296003c4d1c850f45d93ccdfa92]),
§5-4, p. 260), with the absolute maximum shear:

> $n = \dfrac{S_y}{2\tau_{max}} = \dfrac{S_y}{\sigma_1 - \sigma_3} = \dfrac{220}{85 - 0} = \mathbf{2.59}$

Distortion energy
([Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
§5-5, p. 263), where $\sigma'$ is the von Mises stress:

> $\sigma' = \sqrt{\dfrac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} = \sqrt{\dfrac{50^2 + 35^2 + 85^2}{2}} = \mathbf{74.0}\ \text{MPa}$

> $n = \dfrac{S_y}{\sigma'} = \dfrac{220}{74.0} = \mathbf{2.97}$

The maximum shear stress theory is the more conservative: $2.97/2.59 = 1.15$,
so its factor is 13% lower than the distortion energy factor (or the distortion
energy factor 15% higher). The ratio can never exceed $2/\sqrt{3} = 1.155$,
and it is near that limit here because $\sigma_2$ sits near the middle of
$\sigma_1$ and $\sigma_3$. Using the in-plane 25 MPa in the maximum shear
stress theory would give $220/50 = 4.4$, 70% too high, which is the error the
problem is about.

**Common errors:** stopping at the in-plane 25 MPa; using the in-plane shear in
the maximum shear stress theory; ordering the principal stresses (85, 0, 35);
setting $\sigma_3 = 0$ without the free-surface reason; drawing only the outer
circle.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| (a) In-plane principal stresses 85 and 35 MPa, with $C$ and $R$ shown (or the stress-transformation formula) | 5 |
| (b) $\sigma_3 = 0$ because the face is a free surface, and the three ordered $85 \ge 35 \ge 0$ | 4 |
| (c) Three-circle diagram with all three circles and the three principal stresses labeled | 4 |
| (d) 25 MPa in-plane and 42.5 MPa absolute, with the planes at 45° between the $\sigma_1$ direction and the surface normal (or "containing the $\sigma_2$ direction, tilted out of the surface") | 4 |
| (e) Same-sign in-plane principal stresses | 2 |
| (f) $n = 2.59$ by maximum shear stress, from the absolute maximum shear | 2 |
| (f) $\sigma' = 74.0$ MPa and $n = 2.97$ by distortion energy | 2 |
| (f) Maximum shear stress named as more conservative, with the margin stated on any basis (ratio 1.15, 13% or 15%, or a difference of 0.38) | 2 |

## Problem 4: Fluctuating tension at a shoulder: hydraulic-press column (20 pts)

**Final answers:** $\sigma_{max} = 101.9$ MPa, $\sigma_{min} = 0$;
$K_f = 1.72$; $\sigma_a = \sigma_m = 87.6$ MPa; $k_a = 0.751$, $k_b = 1$,
$k_c = 0.85$, $S_e = 201$ MPa; $n_f = 1.74$ by modified Goodman against
$n_y = 3.03$, so fatigue governs; at 99 percent reliability $S_e = 164$ MPa
and $n_f = 1.48$.

![Modified Goodman diagram for the press column: the Goodman line from S_e = 201 MPa on the alternating-stress axis to S_ut = 630 MPa at 50 percent reliability, a dashed Goodman line from 163.6 MPa at 99 percent reliability, the first-cycle yield line from 530 to 530 MPa, and the load line of slope 1 from the origin through the operating point at 87.6 MPa midrange and 87.6 MPa alternating stress](figures/sol-p4-goodman.png)

**Solution.**

**(a)** Nominal stress on the 25 mm neck, with $A = \pi d^2/4 = 490.9\ \text{mm}^2$:

> $\sigma_{max} = \dfrac{F_{max}}{A} = \dfrac{50\,000\ \text{N}}{490.9\ \text{mm}^2} = 101.9\ \text{MPa}, \qquad \sigma_{min} = 0$

Fatigue stress-concentration factor
([Eq. (6-32)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4/2[data-uuid-0004c3da89fd4a03ad6f96621586374c]/22[data-uuid-e3181b9d2f4c431495f8ca0ac9260a14]/2[data-uuid-fad85dcf818a44b89bc9559e02330de9]/2[data-uuid-35d430f0517f4920ada12311e131d1d5]/2/2/4[data-uuid-81a8d6c00bad40b58f041b57310e02a5]),
§6-10, p. 333):

> $K_f = 1 + q(K_t - 1) = 1 + 0.80(1.9 - 1) = \mathbf{1.72}$

Alternating and midrange stresses
([§6-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4),
p. 337), with $K_f$ on both:

> $\sigma_a = K_f\,\dfrac{\sigma_{max} - \sigma_{min}}{2} = 1.72(50.9) = \mathbf{87.6}\ \text{MPa}, \qquad \sigma_m = K_f\,\dfrac{\sigma_{max} + \sigma_{min}}{2} = \mathbf{87.6}\ \text{MPa}$

**(b)** Marin factors (Shigley [§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4), p. 321):

> $k_a = 3.04(630)^{-0.217} = 0.751$ (machined), $\quad k_b = 1$ (axial), $\quad k_c = 0.85$ (axial), $\quad k_d = k_e = 1$

> $S_e = k_a k_b k_c k_d k_e\,(0.5\,S_{ut}) = 0.751(1)(0.85)(1)(1)(315) = \mathbf{201}\ \text{MPa}$

**(c)** Modified Goodman
([Eq. (6-41)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4/2[data-uuid-f2d598c8f8fe4463bf2b18a4230ade74]/30[data-uuid-433aeb1421894145839d48cf145e736d]/2[data-uuid-52104244bffc4ae384eb8095e1fd973d]/2[data-uuid-27e3a224af9f4d32b9c5af7117a6420d]/2/6/4[data-uuid-ec3932c56ef54971b2522e81b0967244]),
§6-12, p. 341):

> $\dfrac{1}{n_f} = \dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_{ut}} = \dfrac{87.6}{201} + \dfrac{87.6}{630} = 0.436 + 0.139 = 0.575, \qquad n_f = \mathbf{1.74}$

First-cycle yield
([Eq. (6-43)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4/2[data-uuid-f2d598c8f8fe4463bf2b18a4230ade74]/48[data-uuid-f75885af25214fc48a0b1915cd741722]/2[data-uuid-1430c0966a524be6bbbedad4cff43d61]/2[data-uuid-b6de2e57702d4f7a86bee589f259d260]/2/2/4[data-uuid-8229606366bc4f4c9fc0e72a10868e4e]),
p. 342):

> $n_y = \dfrac{S_y}{\sigma_a + \sigma_m} = \dfrac{530}{175.2} = \mathbf{3.03}$

Fatigue governs, 1.74 against 3.03. Sanity check: the operating point sits on
the load line of slope 1 below both Goodman lines (figure above), and the load
line meets the 50 percent Goodman line at $S_a = S_m = 152$ MPa,
$152/87.6 = 1.74$.

**(d)** At 99 percent reliability, $k_e = 0.814$:

> $S_e = 0.814(201) = 163.6\ \text{MPa}, \qquad \dfrac{1}{n_f} = \dfrac{87.6}{163.6} + \dfrac{87.6}{630} = 0.674, \qquad n_f = \mathbf{1.48}$

The column and its stresses did not change; what changed is the strength the
stresses are compared with, now the endurance limit that 99 percent of columns
exceed instead of the median, so the factor of safety falls from 1.74 to 1.48.

**Common errors:** $k_c = 1$ for an axial load ($S_e = 236$ MPa,
$n_f = 1.96$); the rotating-beam $k_b$ formula instead of $k_b = 1$ in axial
loading; $K_f$ applied to the endurance limit as well as the stress; $K_t$
used in place of $K_f$ ($\sigma_a = \sigma_m = 96.8$ MPa); $\sigma_a$ taken as
the full 101.9 MPa, forgetting that a load from 0 to $F$ has amplitude $F/2$;
$k_e = 0.814$ applied to the stress rather than to $S_e$.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| Sketch of the column at the fillet with the 0 to 50 kN load, or a sketch of the stress against time | 2 |
| (a) $\sigma_{max} = 101.9$ MPa, $\sigma_{min} = 0$, $K_f = 1 + q(K_t - 1) = 1.72$, and $\sigma_a = \sigma_m = 87.6$ MPa | 5 |
| (b) $k_a = 0.751$, $k_b = 1$, $k_c = 0.85$, $k_d = k_e = 1$, and $S_e = 201$ MPa | 5 |
| (c) $n_f = 1.74$ from the modified Goodman equation written symbolically | 3 |
| (c) First-cycle yield $n_y = 3.03$ (or $5.2$ on the nominal $\sigma_{max}$), and fatigue named as governing | 2 |
| (d) $S_e = 164$ MPa and $n_f = 1.48$, with a sentence saying the stresses are unchanged and the strength is now the one 99 percent of columns exceed | 3 |

## Problem 5: Finite life on the S-N line: go-kart axle (25 pts)

**Final answers:** $a = 1418$ MPa, $b = -0.1389$; $N = 2.4 \times 10^4$ cycles
(about 39 min at 600 rpm); $S_f(10^5) = 286$ MPa; at 150 MPa, below $S_e$,
the predicted life is infinite.

![S-N line for the go-kart axle on log-log axes: a straight line from 543 MPa at 10^3 cycles down to 208 MPa at 10^6 cycles, horizontal at the endurance limit beyond 10^6; dashed lines drop from the operating stress amplitude of 350 MPa to the predicted life of 2.4 times 10^4 cycles](figures/sol-p5-sn-line.png)

**Solution** (structured template; yours should have all seven parts).

- **Given:** AISI 1045 CD, machined, $d = 25$ mm, $S_{ut} = 630$ MPa;
  fully corrected $S_e = 208$ MPa; $f = 0.862$; fully reversed $\sigma_a = 350$ MPa; about
  600 rpm on track.
- **Find:** $a$ and $b$; $N$ at 350 MPa and the running time; $S_f$ at
  $10^5$ cycles; the life at 150 MPa.
- **Sketch:** the S-N diagram above, with its two anchor points.
- **Assumptions:** fully reversed rotating bending, one stress cycle per
  revolution; $S_e$ already carries every Marin factor; steel, so the S-N
  line is flat past $10^6$ cycles; the power law holds from $10^3$ to
  $10^6$ cycles.
- **Equations:** $S_f = a\,N^b$ with $a = (f\,S_{ut})^2/S_e$ and
  $b = -\tfrac{1}{3}\log_{10}(f\,S_{ut}/S_e)$; $N = (\sigma_a/a)^{1/b}$;
  running time $= N/(\text{rev per minute})$.
- **Solve:** parts (a) to (d) below.

**(a)** The line runs from $f\,S_{ut} = 0.862(630) = 543$ MPa at $10^3$ cycles
to $S_e$ at $10^6$ cycles
([Eqs. (6-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/18[data-uuid-61070d938d374d23847385765420bc13]/10[data-uuid-45096c2669a14febb63defee9d49245d]/2[data-uuid-85ac956f6c5a4fc3af8f8c13a3d96ddb]/2[data-uuid-cf6a6dae7ec64808a652309aae5292a7]/2/2/4[data-uuid-5888f897820049c985a687332154df26])
and [(6-14)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/18[data-uuid-61070d938d374d23847385765420bc13]/10[data-uuid-45096c2669a14febb63defee9d49245d]/2[data-uuid-85ac956f6c5a4fc3af8f8c13a3d96ddb]/2[data-uuid-cf6a6dae7ec64808a652309aae5292a7]/2/6/4[data-uuid-e0b96af31bad4fe2a63988a8c44cbb26]),
§6-8, p. 319):

> $a = \dfrac{(f\,S_{ut})^2}{S_e} = \dfrac{(543.1)^2}{208} = \mathbf{1418}\ \text{MPa}$

> $b = -\dfrac{1}{3}\log_{10}\dfrac{f\,S_{ut}}{S_e} = -\dfrac{1}{3}\log_{10}\dfrac{543.1}{208} = -\dfrac{0.4168}{3} = \mathbf{-0.1389}$

**(b)** Life at 350 MPa
([Eq. (6-15)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4/2[data-uuid-0867af5a922b4ff1b3baf6e3af17aa1c]/18[data-uuid-61070d938d374d23847385765420bc13]/14[data-uuid-3b67b13fffaa4c8db457dda629e6a911]/2[data-uuid-5fd124decca04d088a9fbb657999bd5b]/2[data-uuid-8de0b6cb3b3a416796a061c05fc3c35f]/2/2/4[data-uuid-c5a20576424941e8b46c1c5b900164b6])):

> $N = \left(\dfrac{\sigma_a}{a}\right)^{1/b} = \left(\dfrac{350}{1418}\right)^{-7.20} = \mathbf{2.4 \times 10^4}\ \text{cycles}$

At 600 rpm that is $23\,600/600 = 39$ minutes, **under an hour** of track time.

**(c)** Strength at $10^5$ cycles:

> $S_f = a\,N^b = 1418\,(10^5)^{-0.1389} = 1418(0.2020) = \mathbf{286}\ \text{MPa}$

**(d)** At 150 MPa, below $S_e = 208$ MPa, the model predicts **infinite
life**: the power law applies only between $10^3$ and $10^6$ cycles, and
below $S_e$ the steel's S-N curve is flat.

**Sanity check:** $208 < 350 < 543$, so the life must fall between $10^3$ and
$10^6$ cycles, and it does; the stress for $10^5$ cycles (286 MPa) sits
between the two anchors and below 350 MPa, as a longer life must. For the
rental fleet, a kart with a bent hub has about 40 minutes of running before the
axle is predicted to fail, so it comes off the track the day the hub is bent.

**Common errors:** $S_{ut}$ in place of $f\,S_{ut}$ in $a$ and $b$; the
exponent inverted, $N = (a/\sigma_a)^{1/b}$ or $S_f = a N^{1/b}$; a positive
$b$, which gives $N < 1$; extrapolating the line below $S_e$ in (d) and
reporting a large but finite $N$.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template, all seven parts present with something written under each, not headings alone | 3 |
| Sketch of the S-N line with its anchors, $f\,S_{ut} = 543$ MPa at $10^3$ cycles and $S_e$ at $10^6$ | 3 |
| (a) $a = 1418$ MPa, symbolic form first | 3 |
| (a) $b = -0.1389$, with the negative sign | 3 |
| (b) $N = 2.4 \times 10^4$ cycles, from $N = (\sigma_a/a)^{1/b}$ | 5 |
| (b) Running time of about 39 minutes (under an hour) at 600 rpm | 2 |
| (c) $S_f(10^5) = 286$ MPa | 3 |
| (d) Infinite life because 150 MPa is below $S_e$, with the power law not extrapolated | 3 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Thin-walled boiler: espresso machine | | 10 |
| 2, Sizing a wall: shop air-compressor tank | | 20 |
| 3, 3D Mohr's circle: the hidden maximum shear | | 25 |
| 4, Fluctuating tension at a shoulder: hydraulic-press column | | 20 |
| 5, Finite life on the S-N line: go-kart axle | | 25 |
| **Total** | | **100** |

That total is your self-grade. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: with an initial grade of 70
they earn back up to 70% of the 30 you missed, so up to 91.

## Sources and credits

- Problems 1 and 2: in the style of the thin-walled cylinder treatment of
  Shigley, *Mechanical Engineering Design*,
  [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4),
  p. 138, and the pressure-vessel examples of the course
  everyday-examples guide (§6).
- Problem 3: in the style of Shigley
  [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4),
  p. 109, and the ductile theories of
  [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4),
  p. 259, and
  [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
  p. 261.
- Problem 4: in the style of the fluctuating-load problems of Shigley
  [§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4),
  p. 339, with the Marin factors of
  [§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4),
  p. 321.
- Problem 5: in the style of the finite-life calculations of Shigley
  [§6-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4),
  p. 316.
- Material properties from Shigley [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]), p. 1074 (the same values as
  the course exams).

*This guide follows the course
homework solution-guide template.*
