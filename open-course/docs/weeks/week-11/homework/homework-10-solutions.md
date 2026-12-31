# Homework 10: Solution Guide (self-grading)

**For:** [Homework 10](index.md), due Friday, November 13, 2026, 5:00 pm MT.
**Released:** Monday, November 16, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, November 19, 2026, 11:59 pm MT.
**Total: 100 points.**

## How to self-grade

Your **initial grade** for Homework 10 appears in Canvas
Grades when this guide
opens on Monday, November 16, 2026, at 8:00 am MT.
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
followed by any corrections on new pages. Everything is due Thursday, November 19, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 66.6 against 66.7 MPa), that is
rounding, full credit. If they differ by a factor of 2, 4 or 1000, find the
reason (radius against diameter, radial against diametral interference, N·mm
against N·m) and note it in your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Lamé equations: pressure-washer pump head (20 pts)

**Final answers:** $\sigma_t(r_i) = 66.7$ MPa, $\sigma_t(r_o) = 26.7$ MPa;
$\sigma_r(r_i) = -40.0$ MPa, $\sigma_r(r_o) = 0$; the critical point is the
bore.



**Solution.**

*Assumptions:* a long cylinder away from its ends and ports, linear-elastic
steel, $p_o = 0$.

For internal pressure only, Shigley's Lamé stresses
([Eq. (3-50)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4/2[data-uuid-3baa1f03c67a48e2985f8c0e51361608]/20[data-uuid-aa35ff91be8c498d9deaec5dfb68b594]/6[data-uuid-2e8f8005d0994a15a7695373ad2b4ca7]/2[data-uuid-3c51821b4066489f96f6287e34bfd984]/2[data-uuid-0cf610396120445ca04c0801ce460adf]/2/2/4[data-uuid-67751ec982d3439587dab63993326335]),
§3-14, p. 139) are

> $\sigma_t = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \dfrac{r_o^2}{r^2}\right), \qquad \sigma_r = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \dfrac{r_o^2}{r^2}\right)$

where $p_i$ is the internal pressure, $r_i$ and $r_o$ the inside and outside
radii, and $r$ the radius of the point. The form Lecture 29 derived,
$\sigma_t = A + B/r^2$ and $\sigma_r = A - B/r^2$ with $A$ and $B$ from
$\sigma_r(r_i) = -p_i$ and $\sigma_r(r_o) = 0$, is the same equation. The
common factor is

> $\dfrac{p_i r_i^2}{r_o^2 - r_i^2} = \dfrac{40(10^2)}{20^2 - 10^2} = \dfrac{4000}{300} = 13.33\ \text{MPa}$

**(a)** Tangential stress, with $r_o^2/r_i^2 = 4$ at the bore and 1 at the
outside:

> $\sigma_t(r_i) = 13.33(1 + 4) = \mathbf{66.7\ MPa}, \qquad \sigma_t(r_o) = 13.33(1 + 1) = \mathbf{26.7\ MPa}$

**(b)** Radial stress:

> $\sigma_r(r_i) = 13.33(1 - 4) = \mathbf{-40.0\ MPa} = -p_i, \qquad \sigma_r(r_o) = 13.33(1 - 1) = \mathbf{0}$

*Sanity check:* the radial stress lands on the two boundary conditions, $-p_i$
at the pressurized bore and zero at the free outside, and
$\sigma_t + \sigma_r = 26.7$ MPa at both surfaces (it is $2A$, the same at
every radius). The bore hoop stress is above $p_i$, as it must be for any wall
thickness.

**(c)** The figure above is the sketch. $\sigma_t$ falls as $1/r^2$ from the
bore to the outside and $\sigma_r$ rises from $-p_i$ to zero. The **bore is the
critical point**: it carries the largest tension (66.7 MPa) and the most
compressive radial stress ($-40$ MPa) at the same time, so the difference
between the principal stresses, which is what drives yielding, is largest
there (the largest shear stress is $(66.7 + 40)/2 = 53.3$ MPa at the bore,
against 13.3 MPa at the outside). For the design this means the check belongs
at the one surface you cannot see or inspect; Homework 13 makes that check on
this cylinder.

**Common errors:** dropping the squares on the radii; reporting
$\sigma_r(r_i) = +40$ MPa (the radial stress at a pressurized bore is
compressive); putting diameters into the equations; using the thin-wall
$pr/t = 40(10)/10 = 40$ MPa, 40 percent below the true 66.7 MPa, on a wall
whose $r_i/t$ is 1; skipping the boundary check, which catches almost every
algebra slip for free.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Lamé expressions for $\sigma_t$ and $\sigma_r$ with $p_o = 0$ written symbolically before numbers (Shigley's Eq. (3-50) or the $A \pm B/r^2$ form with its constants earns it) | 4 |
| (a) $\sigma_t(r_i) = 66.7$ MPa | 4 |
| (a) $\sigma_t(r_o) = 26.7$ MPa | 3 |
| (b) $\sigma_r(r_i) = -40$ MPa (compressive, equal to $-p$) and $\sigma_r(r_o) = 0$ | 4 |
| (c) Sketch of both stresses across the wall: $\sigma_t$ falling from the bore to the outside, $\sigma_r$ rising from $-p$ to zero | 2 |
| (c) Critical point at the bore, with a reason (largest tension and most compressive radial stress there, or the largest difference between principal stresses, or the largest shear) | 3 |

## Problem 2: Press-fit contact pressure: sprocket on a gearmotor shaft (10 pts)

**Final answers:** $\delta = 0.010$ mm (radial); $p = 184$ MPa; the pressure
comes from the elastic deformation the interference forces on both parts.



**Solution.**

**(a)** The drawing gives a **diametral** interference. Shigley's $\delta$ in
the press-fit equations
([§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4),
p. 144) is **radial**, the shaft radius minus the hub bore radius before
assembly, so halve it:

> $\delta = \dfrac{\delta_d}{2} = \dfrac{0.020\ \text{mm}}{2} = \mathbf{0.010\ mm}$

*Assumptions:* both parts steel with the same $E$; free ends, so
$\sigma_z = 0$; both parts stay elastic; the nominal radius $R$ is used in the
equation, since $\delta$ is 0.2 percent of $R$.

**(b)** Same material, solid shaft ($r_i = 0$ in
[Eq. (3-61)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4/2[data-uuid-d96d694eb3b94e938898c2c9e1a5bf2b]/24[data-uuid-8b96952fe402419395c29a5f362b00c0]),
p. 144):

> $p = \dfrac{E\delta\,(r_o^2 - R^2)}{2R\,r_o^2}$

with $E$ the modulus, $R = 5$ mm the interface radius and $r_o = 15$ mm the
hub outside radius. In N and mm, so the pressure comes out in MPa:

> $p = \dfrac{(207\,000\ \text{MPa})(0.010\ \text{mm})(15^2 - 5^2)\ \text{mm}^2}{2(5\ \text{mm})(15^2\ \text{mm}^2)} = \dfrac{207\,000(0.010)(200)}{2250} = \mathbf{184\ MPa}$

*Sanity check:* the interference imposes a strain of about
$\delta/R = 0.002$, so $E\delta/R = 414$ MPa, and the geometry factor
$(r_o^2 - R^2)/(2r_o^2) = 0.44$ brings that to 184 MPa. Lecture 30's worked fit, at half
this strain, gave 77.6 MPa. This is a heavy fit, which is what a keyless drive
needs; Problem 3 checks whether the hub survives it.

**(c)** The interference forces the hub bore to stretch open and the shaft
to squeeze in, both elastically, and the contact pressure is what it takes to
make the two deformed surfaces meet at one radius.

**Common errors:** using the full 0.020 mm as $\delta$ (twice the pressure,
368 MPa); using $R = 10$ mm, the diameter; mixing mm and m inside one fraction;
using the two-material form of the equation and dropping a Poisson term (for
one material the $\nu$ terms cancel, which is why Eq. (3-61) has none).

**Self-grading checklist (10 pts):**

| Item | Pts |
|---|---:|
| (a) End-view sketch of the fit and $\delta = 0.010$ mm radial, with the halving of the 0.020 mm diametral interference shown | 2 |
| (b) Contact-pressure equation for one material written symbolically before numbers (the solid-shaft form, or Eq. (3-61) with $r_i = 0$) | 3 |
| (b) $p = 184$ MPa | 4 |
| (c) One sentence tracing the pressure to the elastic deformation of the hub and shaft that the interference forces, however it is worded | 1 |

## Problem 3: Hub stress, press force and holding torque of the same fit (20 pts)

**Final answers:** $\sigma_t = 230$ MPa and $\sigma_r = -184$ MPa at the hub
bore; screening ratio $S_y/\sigma_t = 2.30$ but von Mises $n = 1.48$, so the
screening ratio is 56 percent high; press force $F = 13.0$ kN (1.33
tonnes-force), within the 29.4 kN arbor press; $T = 65.0$ N·m, 4.3 times the
rated 15 N·m; smallest diametral interference for 15 N·m 0.0046 mm; the
loosest fit (0.010 mm) carries 32.5 N·m, but the tightest (0.030 mm) gives
$n = 0.98$, so the drawing has to change, most simply by lowering the
upper limit.



**Solution.**

*Assumptions:* the hub is a thick cylinder of outside radius 15 mm (the
sprocket teeth add stiffness that is neglected); free ends, $\sigma_z = 0$;
the contact pressure is uniform along the 15 mm length; $f = 0.15$ as given.

**(a)** At the hub bore
([Eq. (3-63)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4/2[data-uuid-d96d694eb3b94e938898c2c9e1a5bf2b]/30[page145]/1:6[e%201%2C45]),
p. 144):

> $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2} = 184\,\dfrac{15^2 + 5^2}{15^2 - 5^2} = 184(1.25) = \mathbf{230\ MPa}\ \text{(tension)}, \qquad \sigma_r = -p = \mathbf{-184\ MPa}$

The number you get from the tangential stress alone is

> $\dfrac{S_y}{\sigma_t} = \dfrac{530}{230} = \mathbf{2.30}$ (screening ratio only)

That is not the factor of safety against yielding, because it throws away the
radial stress. The bore element (figure above) is in plane stress with
principal stresses $\sigma_A = 230$ MPa and $\sigma_B = -184$ MPa, so
distortion energy
([Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
§5-5, p. 263) gives

> $\sigma' = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2} = \sqrt{230^2 - (230)(-184) + (-184)^2} = \sqrt{129\,076} = 359\ \text{MPa}$

> $n = \dfrac{S_y}{\sigma'} = \dfrac{530}{359} = \mathbf{1.48}$

The von Mises value is the factor of safety. The screening ratio overstates it
by $2.30/1.48 = 1.56$, 56 percent, on the unsafe side (equivalently, the true
$n$ is 36 percent below the screening ratio). Yielding is driven by the
differences between principal stresses: 230 MPa against $-184$ MPa is a span
of 414 MPa, where 230 against zero is 230.

**(b)** Press force
([Eq. (7-48)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4/2[data-uuid-97fe6a94af34488382d9bb4ed929ddd6]/60[data-uuid-82d200a1d1984f7a95786b61f027fe9f]/38[data-uuid-74e85813ac6e4d49ae1bd745f3bd0771]/1:90[ed%20%2Cwit]),
§7-8, p. 423), friction times pressure times contact area $\pi d l$:

> $F = \pi f p\,l\,d = \pi(0.15)(184\ \text{MPa})(15\ \text{mm})(10\ \text{mm}) = 13\,006\ \text{N} = \mathbf{13.0\ kN}$

> $\dfrac{13\,006\ \text{N}}{9.81\ \text{N/kgf}} = 1326\ \text{kgf} = \mathbf{1.33}\ \text{tonnes-force}$

The shop's 3 tonnes-force (29.4 kN) arbor press does it with room to spare,
and still does at the tightest fit of part (d), 1.5 times this, 19.5 kN.
Lecture 30's 50 mm fit needed 91.4 kN, which is hydraulic-press work.

**(c)** Holding torque
([Eq. (7-49)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4/2[data-uuid-97fe6a94af34488382d9bb4ed929ddd6]/60[data-uuid-82d200a1d1984f7a95786b61f027fe9f]/38[data-uuid-74e85813ac6e4d49ae1bd745f3bd0771]/1:90[ed%20%2Cwit]),
p. 423), the friction force acting at radius $d/2$:

> $T = \dfrac{\pi}{2} f p\,l\,d^2 = F\,\dfrac{d}{2} = (13\,006\ \text{N})(5\ \text{mm}) = 65\,031\ \text{N·mm} = \mathbf{65.0}\ \text{N·m}$

That is $65.0/15 = 4.3$ times the gearmotor's rated torque. Everything in the
fit is proportional to $\delta$ ($p$ is linear in $\delta$, and $F$ and $T$
are linear in $p$), so the smallest interference that still carries 15 N·m is

> $\delta_{d,\min} = 0.020\ \text{mm} \times \dfrac{15}{65.0} = \mathbf{0.0046\ mm}$ diametral (0.0023 mm radial)

The fit can lose about 77 percent of its nominal interference, to wear,
fretting or a warm hub, before it slips.



**(d)** Scale the nominal results by $\delta_d/0.020$ (figure above):

- Loosest fit, 0.010 mm: $T = 65.0(0.5) = 32.5$ N·m, above 15 N·m by a
  factor of 2.2. **The torque check passes.**
- Tightest fit, 0.030 mm: $p = 276$ MPa, $\sigma_t = 345$ MPa,
  $\sigma' = 359(1.5) = 539$ MPa, $n = 530/539 = 0.98$. **The hub bore
  yields.**

Not every sprocket made to this drawing works: the tight end of the band
yields the hub. The torque check has room to spare, so the fix is to bring the
upper limit down. A band of 0.010 to 0.020 mm keeps 32.5 N·m at the loosest
fit and $n = 1.48$ at the tightest. A larger hub outside diameter or a stronger
hub steel also works. At $n \approx 1$ the linear-elastic equations are at the
edge of what they describe: a fit that yields grips with less pressure than
they predict, so the 97.5 N·m they give for the tightest fit is not real
either. This is Lecture 30's rule in numbers: check the torque at the loosest
fit and the hub stress at the tightest.

**Common errors:** calling $S_y/\sigma_t$ the factor of safety (56 percent
optimistic here); $T = F d$ instead of $F d/2$ (twice the torque); scaling a
radial interference against a diametral one (the ratio is off by 2); taking
$f$ at the top of the 0.1 to 0.3 range, which doubles the holding torque you
claim; leaving $T$ in N·mm and comparing 65,031 with 15; checking the hub
stress at the nominal interference only, which is the point of part (d).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) $\sigma_t = 230$ MPa at the hub bore from the hub-bore equation written symbolically (Eq. (3-63), or the Lamé equations with $p$ as the internal pressure at $r = R$), and $\sigma_r = -184$ MPa | 3 |
| (a) Screening ratio 2.30 and von Mises $n = 1.48$ from (230, $-184$, 0) MPa, with the von Mises value named as the factor of safety and the other shown to be about 56 percent high (or $n$ about 36 percent low) | 3 |
| (b) $F = 13.0$ kN from $F = \pi f p l d$ written symbolically first | 3 |
| (b) About 1.33 tonnes-force (1330 kgf), and the 29.4 kN arbor press judged able to do it | 1 |
| (c) $T = 65.0$ N·m from $T = (\pi/2) f p l d^2$ or $T = F d/2$, compared with the rated 15 N·m | 3 |
| (c) Smallest interference 0.0046 mm diametral (0.0023 mm radial, if labeled radial) | 2 |
| (d) Loosest fit, 0.010 mm: 32.5 N·m, above 15 N·m, so the torque check passes | 2 |
| (d) Tightest fit, 0.030 mm: $n = 0.98$ (von Mises about 539 MPa), so the hub yields, and one change to the drawing that fixes it (a lower upper limit, a larger hub, a stronger hub steel, or any change shown to give $n$ above 1) | 3 |

## Problem 4: Curved beam: C-clamp frame (25 pts)

**Final answers:** $r_n = 18.20$ mm, $e = 1.795$ mm; $M = 100$ N·m about the
centroidal axis (arm 50 mm); $\sigma_i = 298$ MPa, $n = 1.78$;
$\sigma_o = -124$ MPa; straight-beam bending 187.5 MPa, so curvature raises the
inner-fiber bending stress by a factor of 1.52.

![Left: free-body diagram of the upper half of the C-clamp frame, cut at section A-A through the center of curvature. The workpiece pushes up on the jaw with 2.0 kN on the screw line; at the cut the section carries 2.0 kN of tension at the centroid and a bending moment of 100 N·m, with the arm from the centroid to the screw line dimensioned as 50 mm. Right: normal stress across section A-A from the inner fiber at 10 mm to the outer fiber at 30 mm: the curved-beam stress falls hyperbolically from 298 MPa to minus 124 MPa, against the straight line of the straight-beam formula, with the neutral-axis radius and the centroid radius marked](figures/sol-p4-fbd-stress.png)

**Solution.**

*Assumptions:* linear-elastic steel; plane sections stay plane (the basis of
Shigley's curved-beam equation); the load acts on the screw centerline; the
frame's own weight is negligible.

**(a)** Rectangular section, $A = bh = 8(20) = 160$ mm², from the
rectangle's entry in Table 3-4 of Shigley
[§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4)
(the closed form of
[Eq. (3-67)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4/2[data-uuid-7e3bbc86931b4e06ac47fb36cf1bc603]/16[data-uuid-511001a1b44545ba91d7eaa9f96c1e28]/2[data-uuid-776390b52700421baf028fc19624a4f3]/2[data-uuid-ead96cca26604362a0933f1fefaa6132]/2/2/4[data-uuid-eba3c71127ef419aac8f84069c621469]),
p. 146):

> $r_n = \dfrac{h}{\ln(r_o/r_i)} = \dfrac{20}{\ln 3} = \dfrac{20}{1.09861} = \mathbf{18.205\ mm}$

> $e = r_c - r_n = 20 - 18.205 = \mathbf{1.795\ mm}, \qquad c_i = r_n - r_i = 8.205\ \text{mm}, \qquad c_o = r_o - r_n = 11.795\ \text{mm}$

The neutral axis sits inside the centroid, toward the center of curvature, as
it must. Keep four or five figures: $e$ is a small difference of two close
numbers, and rounding $r_n$ to 18 mm makes $e = 2.0$ mm and the bending stress
12 percent low.

**(b)** Free body of the frame above the cut (figure above). Force balance
along the screw line: the section carries the full $F = 2.0$ kN in tension.
Moment balance about the section's centroid, whose radius is $r_c$, so the arm
is the 40 mm to the inner surface plus $r_c - r_i = 10$ mm:

> $M = F\,(40 + 10)\ \text{mm} = (2000\ \text{N})(50\ \text{mm}) = 100\,000\ \text{N·mm} = \mathbf{100}\ \text{N·m}$ (opening the C)

Inner fiber
([Eq. (3-69)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4/2[data-uuid-7e3bbc86931b4e06ac47fb36cf1bc603]/30[data-uuid-6b7c6d5b19ce4929935c2fcb4b17c299]/2[data-uuid-d198ac85873e4ac4ac4279abd53593d7]/2[data-uuid-0583a21101c94c228b256c597b85dd83]/2/2/4[data-uuid-c644bef1cbc347afa45ac1d10df465df]),
p. 147, plus the direct stress):

> $\sigma_i = \dfrac{M c_i}{A e r_i} + \dfrac{F}{A} = \dfrac{100\,000(8.205)}{160(1.795)(10)} + \dfrac{2000}{160} = 285.6 + 12.5 = \mathbf{298\ MPa}\ \text{(tension)}$

The inner fiber is a free surface carrying one normal stress, so

> $n = \dfrac{S_y}{\sigma_i} = \dfrac{530}{298} = \mathbf{1.78}$

The frame reaches first yield at about $1.78 \times 2.0 = 3.6$ kN of clamping
force. That is why real C-clamp frames are T or I sections with
the wide flange on the inside of the curve (Lecture 31).

**(c)** Outer fiber:

> $\sigma_o = -\dfrac{M c_o}{A e r_o} + \dfrac{F}{A} = -\dfrac{100\,000(11.795)}{160(1.795)(30)} + 12.5 = -136.9 + 12.5 = \mathbf{-124\ MPa}\ \text{(compression)}$

**(d)** Straight-beam formula, $I = bh^3/12 = 8(20^3)/12 = 5333$ mm⁴ and
$c = h/2 = 10$ mm:

> $\sigma = \dfrac{Mc}{I} = \dfrac{100\,000(10)}{5333} = 187.5\ \text{MPa}, \qquad \dfrac{285.6}{187.5} = \mathbf{1.52}$

(With $F/A$ added to both, $298/200 = 1.49$.) In a curved beam the fibers on
the inside of the bend are shorter than those on the outside, so the same
rotation of the section strains them more; the stress is hyperbolic across
the section and the neutral axis moves toward the center of curvature. At
$r_c/h = 1$ this frame is far from the $r_c/h$ of about 10 where $Mc/I$ comes
within a few percent (Lecture 31).

*Sanity check:* the inner-fiber magnitude (298 MPa) exceeds the outer (124
MPa), and both exceed the straight-beam values in the way the plot shows; the
direct stress is small next to the bending stress, as it should be with a
50 mm arm on a 20 mm deep section.

**Common errors:** taking the 40 mm to the inner surface as the moment arm
($M = 80$ N·m and $\sigma_i = 241$ MPa, 19 percent low; the moment is taken
about the centroidal axis); dropping $F/A$; putting $r_c$ instead of $r_i$ in
the denominator of $\sigma_i$; using $c = h/2$ in the curved-beam equation
instead of $c_i$ and $c_o$; rounding $r_n$ before subtracting; a tensile sign
on the outer fiber.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| (a) $r_n = 18.20$ mm and $e = 1.795$ mm from $r_n = h/\ln(r_o/r_i)$, or $r_n = A/\int dA/r$ worked for the rectangle, written symbolically first ($e$ from 1.79 to 1.80 mm earns it) | 5 |
| (b) Free-body diagram of the frame on one side of A-A: $F$ on the screw line, and the internal force and moment at the section | 3 |
| (b) $M = 100$ N·m about the centroidal axis, from the arm $40 + 10 = 50$ mm | 3 |
| (b) $\sigma_i = 298$ MPa, including the 12.5 MPa direct stress | 5 |
| (b) $n = 1.78$ at the inner fiber | 2 |
| (c) $\sigma_o = -124$ MPa, identified as compression | 3 |
| (d) Straight-beam $Mc/I = 187.5$ MPa and the ratio 1.52 (1.49 with $F/A$ added to both) | 2 |
| (d) One sentence on why curvature raises the inner-fiber stress (shorter inner fibers, a hyperbolic distribution, or the neutral axis moving toward the center of curvature) | 2 |

## Problem 5: Curved beam: playground swing S-hook (25 pts)

**Final answers:** $r_n = 11.657$ mm, $e = 0.343$ mm; $M = 10.8$ N·m;
$\sigma_i = 304$ MPa at the inner fiber; $n = 0.72$, so the hook yields and
slowly opens; a 13 mm rod gives $n$ of about 2.2 to 2.4, but an open hook still
needs to become a closed fitting.

**Solution** (structured template; yours should have all seven parts).

- **Given:** S-hook bent from round rod, $d = 8$ mm ($c = 4$ mm); bend
  $r_c = 12$ mm, $r_i = 8$ mm, $r_o = 16$ mm; $F = 900$ N along a line through
  the center of curvature; AISI 1018 hot-rolled steel, $S_y = 220$ MPa.
- **Find:** $r_n$, $e$, the largest tensile stress, $n$, what the hook does
  in service, and a design change.
- **Sketch:** the free body below (the lower part of the bend cut at the
  section through the center of curvature, where the arm of $F$ is $r_c$) and
  the stress across that section.



- **Assumptions:** static load at its worst-case value; linear-elastic until
  first yield; plane sections stay plane; the critical section is the one
  where the arm of $F$ is $r_c$; stress concentration from the surface
  finish and from the contact with the chain link is neglected.
- **Equations** (Shigley
  [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
  p. 146, circular section from Table 3-4;
  [Eq. (3-69)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4/2[data-uuid-7e3bbc86931b4e06ac47fb36cf1bc603]/30[data-uuid-6b7c6d5b19ce4929935c2fcb4b17c299]/2[data-uuid-d198ac85873e4ac4ac4279abd53593d7]/2[data-uuid-0583a21101c94c228b256c597b85dd83]/2/2/4[data-uuid-c644bef1cbc347afa45ac1d10df465df]),
  p. 147):

  > $r_n = \dfrac{r_c + \sqrt{r_c^2 - c^2}}{2}, \qquad e = r_c - r_n, \qquad M = F r_c$

  > $\sigma_i = \dfrac{M c_i}{A e r_i} + \dfrac{F}{A}, \qquad c_i = r_n - r_i, \qquad n = \dfrac{S_y}{\sigma_i}$

- **Solve:**

  > $A = \pi c^2 = \pi(4^2) = 50.27\ \text{mm}^2$

  > $r_n = \dfrac{12 + \sqrt{144 - 16}}{2} = \dfrac{12 + 11.314}{2} = \mathbf{11.657\ mm}, \qquad e = 12 - 11.657 = \mathbf{0.343\ mm}, \qquad c_i = 3.657\ \text{mm}$

  > $M = F r_c = (900\ \text{N})(12\ \text{mm}) = 10\,800\ \text{N·mm} = \mathbf{10.8}\ \text{N·m}$

  > $\sigma_i = \dfrac{10\,800(3.657)}{50.27(0.3431)(8)} + \dfrac{900}{50.27} = 286.2 + 17.9 = \mathbf{304\ MPa}$

  > $n = \dfrac{220}{304} = \mathbf{0.72}$

  (The outer fiber, for the picture: $-152$ MPa.)
- **Sanity check:** $r_n < r_c$, so the neutral axis moved toward the center
  of curvature. The straight-beam estimate is
  $Mc/I + F/A = 10\,800(4)/201.1 + 17.9 = 233$ MPa, and the curved-beam value is
  31 percent higher, as it should be for a bend this tight ($r_c/d = 1.5$).
  Bending is 16 times the direct stress. And $n < 1$ matches what you see on
  cheap S-hooks: they deform in service.

**(c)** $n = 0.72$ means the inner fiber passes yield at this load. 1018
hot-rolled steel is ductile, so the hook does not snap: it **yields at the
inner fiber and the bend opens a little with every hard swing**, until the
gap is wide enough for the chain to slip out. That is the opened S-hook found
on worn swings and hammock hangers, and the reason inspectors check the gap.

**(d)** The stress fix. **A larger rod**: bent on the same 8 mm inner radius, a
13 mm rod has $r_c = 14.5$ mm, $\sigma_i = 98$ MPa and $n = 2.2$; held at
$r_c = 12$ mm it gives 92.5 MPa and $n = 2.4$. A 12 mm rod falls just short
($n = 1.87$ or 1.98). The stress does not fall as fast as the $1/d^3$ of a
straight beam when $r_c$ grows with the rod. **A stronger steel** also works on
paper: at $d = 8$ mm it needs $S_y \ge 2(304) = 608$ MPa, a quenched and
tempered alloy grade.

Why neither is enough. Both still leave an open hook on an occupied swing, and
a factor of safety against first yield says nothing about how this part fails.
The yield check leaves out the chain lifting off an open hook when it goes
slack, the fatigue of a part loaded on every swing, the snatch loads when a
slack chain comes taut, the wear at the chain contact that thins the rod and
widens the gap, and corrosion outdoors. The fitting has to be **closed**: a
hook crimped or welded shut, a shackle, or a bolted swing hanger.

**Common errors:** putting $d$ where the circular-section equation wants $c$;
rounding $e$ (a small difference of two close numbers: $r_n = 11.7$ mm gives
$e = 0.3$ mm and a bending stress 16 percent high); forgetting the direct stress;
taking the arm as $r_i$ instead of $r_c$; concluding "it breaks" (a ductile
hook opens; the distinction is the point of part (c)).

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template present: Given, Find, Sketch, Assumptions, Equations, Solve, Sanity check | 4 |
| (a) $r_n = 11.657$ mm and $e = 0.343$ mm ($e$ from 0.34 to 0.35 mm earns it) | 4 |
| Sketch or free-body diagram with the load line through the center of curvature and the arm $r_c$, and $M = F r_c = 10.8$ N·m | 3 |
| (b) $\sigma_i = 304$ MPa, including the 17.9 MPa direct stress | 5 |
| (c) $n = 0.72$, and the interpretation that the ductile hook yields and opens rather than snapping | 4 |
| (d) One design change with a number showing $n$ of 2 or more (a 13 mm rod, $S_y$ of about 610 MPa or more at 8 mm, or any change with its calculation) | 2 |
| (d) Two things the yield check leaves out (any two of: fatigue, snatch or impact loads, the chain lifting off an open hook, wear at the contact, corrosion), and a closed fitting named | 3 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Lamé equations: pressure-washer pump head | | 20 |
| 2, Press-fit contact pressure: sprocket on a gearmotor shaft | | 10 |
| 3, Hub stress, press force and holding torque of the same fit | | 20 |
| 4, Curved beam: C-clamp frame | | 25 |
| 5, Curved beam: playground swing S-hook | | 25 |
| **Total** | | **100** |

That total is your self-grade. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: with an initial grade of 70
they earn back up to 70% of the 30 you missed, so up to 91.

## Sources and credits

- Problem 1: original, in the style of the thick-walled-cylinder worked
  example of Shigley
  [§3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4),
  p. 138 (Example 3-17).
- Problems 2 and 3: original, in the style of the press-fit relations of
  Shigley
  [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4),
  p. 144, and the interference-fit examples of
  [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4),
  p. 418 (Examples 7-7 and 7-8); context from §7 of the course
  everyday-examples guide.
- Problems 4 and 5: original, in the style of the curved-beam worked examples
  of Shigley
  [§3-18](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4),
  p. 146 (Examples 3-19 and 3-20, Table 3-4).
- Material properties from Shigley Table A-5 and
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074 (the same reference data as the exams).
- Figures drawn for this guide by
  [`figures/make_figures.py`](figures/make_figures.py).

*This guide follows the course
homework solution-guide template.*
