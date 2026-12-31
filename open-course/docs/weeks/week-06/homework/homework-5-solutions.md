# Homework 5: Solution Guide (self-grading)

**For:** [Homework 5](index.md), due Friday, October 9, 2026, 5:00 pm MT.
**Released:** Monday, October 12, 2026, 8:00 am MT.
**Self-grade and corrections due:** Thursday, October 15, 2026, 11:59 pm MT.
**Total: 100 points.**

## How to self-grade

Your original submission set your **initial score**. Grade it against the
checklist under each problem below, in a different color of ink (or as PDF
annotations) so your marks are distinguishable from your work. Award each row
exactly as it is worded: most rows are for the process (free-body diagram,
symbolic setup, units, sanity check), and a correct number with no visible
setup does not earn the setup rows. Then click **Take the Quiz** and answer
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
followed by any corrections on new pages. Everything is due Thursday, October 15, 2026, 11:59 pm MT.

If your numbers differ slightly (for example 117.5 versus 117.6 MPa), that is
rounding, full credit. If they differ by a factor of 2, 4, or a power of ten,
find the reason (radius versus diameter, the 32 and the 16 swapped, a dropped
$1/2$ inside the von Mises root, mm versus m) and note it in your margin.

**Notation.** This guide follows the Week 6 presentations and Shigley
[Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]),
p. 1047: span $l$, point load $F$, deflection $y$ positive upward, and for
the propped joist the wall reactions $R_1$, $M_1$ and the prop force $R_2$.
Other letters are fine as long as you define them. The in-plane principal
stresses of a plane-stress state are written $\sigma_A \ge \sigma_B$, as in
Shigley's [Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
p. 263; the Lecture 14 presentation calls the same pair $\sigma_1$ and
$\sigma_2$, and the checklists accept both. Three principal stresses ranked
together are $\sigma_1 \ge \sigma_2 \ge \sigma_3$. Mohr's circle is drawn
with a shear stress that turns the element clockwise plotted above the
$\sigma$ axis
([§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4),
p. 102).

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Axially indeterminate: shop jack column (15 pts)

**Final answers:** $R_1 = 8.00$ kN at the top (the top plate pulls up on the
column) and $R_2 = 4.00$ kN at the foot (the slab pushes up);
$A = 578\ \text{mm}^2$; $\sigma = +13.8$ MPa (tension) above the collar and
$-6.92$ MPa (compression) below it.

![Left: free-body diagram of the column, 2.4 m long, with the 12 kN load at the collar 0.8 m below the top, R1 = 8.0 kN pulling up at the top and R2 = 4.0 kN pushing up at the foot. Right: axial force against height, +8 kN of tension from the collar to the top and 4 kN of compression from the slab to the collar](figures/sol-p1-column.png)

**Solution.** Assumptions: both end plates are rigid and bolted, so each can
pull as well as push; the load acts along the axis; the pipe has one cross
section and one material, so $A$ and $E$ are the same above and below the
collar; its own weight is neglected; it stays linear elastic. Call the part
above the collar segment 1 ($a = 0.8$ m) and the part below it segment 2
($b = 1.6$ m), with axial forces $N_1$ and $N_2$, tension positive.

**(a)** Free body of the whole column: $R_1$ at the top, $R_2$ at the foot,
both drawn upward, and $F$ down at the collar. The only equation that is not
$0 = 0$ is

> $\sum F_y = R_1 + R_2 - F = 0$

one equation in two unknowns, so the column is statically indeterminate to the
first degree. The missing equation is compatibility. Both ends are held, so
the column's total length cannot change: the collar moves down by some
$\delta_C$, which stretches segment 1 by $\delta_C$ and shortens segment 2 by
the same $\delta_C$. With $\delta = NL/(AE)$ for each segment:

> $\delta_1 + \delta_2 = \dfrac{N_1 a}{AE} + \dfrac{N_2 b}{AE} = 0$

This is the procedure of Shigley
[§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
p. 212: equilibrium plus a deflection condition.

**(b)** Cut through each segment: segment 1 carries $N_1 = R_1$ and segment 2
carries $N_2 = -R_2$. Compatibility becomes $R_1 a = R_2 b$; $A$ and $E$
cancel. With equilibrium:

> $R_1 = F\dfrac{b}{a + b} = 12\left(\dfrac{1.6}{2.4}\right) = \mathbf{8.00}\ \text{kN}, \qquad R_2 = F\dfrac{a}{a + b} = 12\left(\dfrac{0.8}{2.4}\right) = \mathbf{4.00}\ \text{kN}$

Check: $8.00 + 4.00 = 12$ kN. Both reactions act upward on the column: the
top plate pulls it up, putting segment 1 in tension, and the slab pushes it
up, putting segment 2 in compression.

Sanity check: the shorter segment is the stiffer one ($k = AE/L$), so it takes
the larger share, in the ratio $b/a = 2$. A split in proportion to length
would put more on the long segment, which is backward.

**(c)** Annulus area, $d = 50 - 2(4) = 42$ mm:

> $A = \dfrac{\pi}{4}(D^2 - d^2) = \dfrac{\pi}{4}(50^2 - 42^2) = 578\ \text{mm}^2$

> $\sigma_1 = \dfrac{N_1}{A} = \dfrac{8000\ \text{N}}{578\ \text{mm}^2} = \mathbf{+13.8}\ \text{MPa (tension, above the collar)}$

> $\sigma_2 = \dfrac{N_2}{A} = \dfrac{-4000\ \text{N}}{578\ \text{mm}^2} = \mathbf{-6.92}\ \text{MPa (compression, below the collar)}$

Not asked, but a check on the model: with $E = 207$ GPa (Table A-5 in
[Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4))
the collar moves down
$\delta_C = N_1 a/(AE) = 8000(800)/[578(207{,}000)] = 0.053$ mm, and $N_2 b/(AE)$ gives the same 0.053 mm the other way.

What it means for the design: both stresses are small for steel, so the pipe
itself is not the concern. The top connection is: its bolts carry 8 kN of
tension. A column that is only wedged in place, with little preload, cannot pull at its head, so the
upper segment would go slack and the lower segment would carry the whole
12 kN; that is why the statement makes the ends bolted.

**Common errors:** splitting the load in proportion to length instead of
stiffness (8 kN on the long segment); writing compatibility as "the two
segments stretch by the same amount" with the same sign, which gives
$R_1 = 24$ kN and $R_2 = -12$ kN, a foot that pulls the column down; using the solid-circle area $\pi D^2/4 = 1963$ mm²
instead of the annulus.

**Self-grading checklist (15 pts):**

| Item | Pts |
|---|---:|
| (a) Free-body diagram with both end reactions and $F$, and the count stated: one useful equilibrium equation, two unknowns | 3 |
| (a) Compatibility written symbolically: the total change in length is zero, $N_1 a/(AE) + N_2 b/(AE) = 0$, or in any equivalent form (the stretch above the collar equals the shortening below it, or $R_1 a = R_2 b$) | 4 |
| (b) $R_1 = 8.0$ kN at the top and $R_2 = 4.0$ kN at the foot, with the direction of each on the column shown by arrows, by signs against a stated convention, or in words | 4 |
| (c) Annulus area $A = 578$ mm² and both stress magnitudes, 13.8 and 6.92 MPa | 2 |
| (c) Upper part in tension, lower part in compression | 2 |

## Problem 2: Bending and torsion to a von Mises stress: conveyor jackshaft (20 pts)

**Final answers:** at bearing B, $M_B = 125$ N·m and $T = 150$ N·m;
$\sigma_x = 81.5$ MPa and $\tau_{xy} = 48.9$ MPa at the top and bottom of the
shaft; $\sigma' = 117.5$ MPa and $n = 3.15$; $\sigma_A = 104.4$ MPa,
$\sigma_B = -22.9$ MPa, and Eq. (5-13) gives the same 117.5 MPa; the first
estimate $S_y/\sigma_A = 3.54$ is 12.6 percent higher than $n$.

![Free body of the shaft overhang, cut at bearing B: the 2.5 kN chain pull down at the sprocket 50 mm from the cut, and on the cut face a 2.5 kN shear force up, a bending moment of 125 N·m and a torque of 150 N·m about the shaft axis](figures/sol-p2-overhang.png)

**Solution.** Assumptions: static load; bearings act as simple supports; the
slack span carries no tension; the coupling applies torque only; the weights
of the shaft and sprocket are neglected; linear elastic. The motor's torque
runs through the whole shaft from the coupling to the sprocket, so every
section between them carries the same $T$.

**(a)** Cut the shaft at B and keep the overhang. Its only load is the chain
pull, $F = 2.5$ kN, acting 50 mm from the cut and at the sprocket's pitch
radius, $D/2 = 60$ mm, from the shaft axis:

> $M_B = F a = (2500\ \text{N})(0.050\ \text{m}) = \mathbf{125}\ \text{N·m}$

> $T = F\dfrac{D}{2} = (2500\ \text{N})(0.060\ \text{m}) = \mathbf{150}\ \text{N·m}$

and a shear force $V = 2.5$ kN. The bearing spacing does not enter $M_B$
because the free body beyond the cut holds nothing but the chain pull; the
bearings and their 150 mm spacing are on the other side. (The spacing sets
the reactions: $R_B = 3.33$ kN up and $R_A = 0.83$ kN down.) The moment is
zero at A, $-125$ N·m at B (hogging: the chain pulls the overhang down, so the
top of the shaft is in tension at B) and zero at the sprocket, and the torque
is the same all the way along, so B is the critical section. This is the
Lecture 14 motor shaft's lesson: with an overhung load, the moment at the
bearing comes from the overhang alone.

**(b)** Bending and torsion both peak on the surface, so the critical point is
on the surface at B, at the top or the bottom, in the plane of the chain pull.
The transverse shear is zero there. With $d = 25$ mm,
$\pi d^3 = 49{,}087\ \text{mm}^3$:

> $\sigma_x = \dfrac{Mc}{I} = \dfrac{32M}{\pi d^3} = \dfrac{32(125 \times 10^3\ \text{N·mm})}{49{,}087\ \text{mm}^3} = \mathbf{81.5}\ \text{MPa}$

> $\tau_{xy} = \dfrac{Tr}{J} = \dfrac{16T}{\pi d^3} = \dfrac{16(150 \times 10^3\ \text{N·mm})}{49{,}087\ \text{mm}^3} = \mathbf{48.9}\ \text{MPa}$

([§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
p. 114 and
[Eq. (3-37)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]),
§3-12, p. 127.) Nothing presses across the shaft's axis, so $\sigma_y = 0$.

![Left: the stress element at the top of the shaft at B, with 81.5 MPa of tension along the shaft and 48.9 MPa of shear on all four faces, sigma y zero. Right: Mohr's circle with clockwise shear plotted up, centre 40.7 MPa, radius 63.6 MPa, point X at 81.5 and 48.9 clockwise, point Y at 0 and 48.9 counterclockwise, principal stresses 104.4 and minus 22.9 MPa](figures/sol-p2-element-mohr.png)

**(c)** Von Mises stress from the components,
[Eq. (5-15)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/70[data-uuid-d67a2c971b0140348f868ef88d58ea5a]/2[data-uuid-b79044621f1d4af595e79b76bc2334b1]/2[data-uuid-33499da268d646ebbc8df39921971b5c]/2/2/4[data-uuid-3c84b5c574cd4528bc61ac2a3bb8ed4f]),
§5-5, p. 263, with $\sigma_y = 0$:

> $\sigma' = \left(\sigma_x^2 + 3\tau_{xy}^2\right)^{1/2} = \left[81.5^2 + 3(48.9)^2\right]^{1/2} = \mathbf{117.5}\ \text{MPa}$

> $n = \dfrac{S_y}{\sigma'} = \dfrac{370}{117.5} = \mathbf{3.15}$

**(d)** The circle:

> $C = \dfrac{\sigma_x + \sigma_y}{2} = 40.7\ \text{MPa}, \qquad R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{40.7^2 + 48.9^2} = 63.6\ \text{MPa}$

> $\sigma_A = C + R = \mathbf{104.4}\ \text{MPa}, \qquad \sigma_B = C - R = \mathbf{-22.9}\ \text{MPa}$

and the principal-stress form, Eq. (5-13), p. 263:

> $\sigma' = \left(\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2\right)^{1/2} = \left[104.4^2 - 104.4(-22.9) + 22.9^2\right]^{1/2} = 117.5\ \text{MPa}$

The same number both ways, as it must be. The first estimate from Homework 3:

> $n_{\text{first}} = \dfrac{S_y}{\sigma_A} = \dfrac{370}{104.4} = 3.54$

which is $3.54/3.15 = 1.126$, **12.6 percent higher** than the von Mises
value, so it is the unsafe one. The reason is $\sigma_B$: it is compressive,
so the $-\sigma_A\sigma_B$ term in Eq. (5-13) adds to $\sigma'$. A tension in
one direction with a compression across it distorts the element more than the
tension alone, and $S_y/\sigma_A$ never looks at $\sigma_B$.

Sanity check: bending alone would give $370/81.5 = 4.54$, so the torque costs
about a third of the margin. The side points of the section, on the neutral
axis, carry pure shear, $48.9 + 4V/(3A) = 48.9 + 6.8 = 55.7$ MPa, so
$\sigma' = \sqrt{3}(55.7) = 96.4$ MPa there, less than 117.5 MPa: the top and
bottom govern.

What it means for the design: $n = 3.15$ is a static check. The shaft turns,
so every point on its surface passes the top once a revolution and its bending
stress reverses each time, and the sprocket's keyway raises the stress at the
hub. Fatigue, which starts on Monday, October 19, is what sizes this shaft.

**Common errors:** using the 150 mm bearing spacing, or 200 mm, as the
moment arm at B; using the pitch diameter instead of the radius for $T$ (300
N·m); swapping the 32 and the 16; feeding $\tau_{xy}$ into the
$\sigma_A$, $\sigma_B$ form; dropping the 3 in Eq. (5-15), which gives
95.0 MPa; reporting $\tau_{xy} = 48.9$ MPa as the largest shear (the
circle's radius, 63.6 MPa, is).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Free body of the overhang cut at B; $M_B = 125$ N·m from $F$ times the 50 mm overhang, and $T = 150$ N·m from $F$ times the 60 mm pitch radius | 4 |
| (a) One sentence on why the spacing does not enter: the part beyond the cut carries only the chain pull, or the moment at B comes from the overhang alone, however it is worded | 2 |
| (b) $\sigma_x = 81.5$ MPa and $\tau_{xy} = 48.9$ MPa, each from its symbolic form ($32M/(\pi d^3)$ or $Mc/I$; $16T/(\pi d^3)$ or $Tr/J$) with units | 4 |
| (b) Stress element at a surface point in the plane of the chain pull (top or bottom): $\sigma_x$ along the shaft, shear on all four faces in either sense, $\sigma_y = 0$ | 2 |
| (c) $\sigma' = 117.5$ MPa from $(\sigma_x^2 + 3\tau_{xy}^2)^{1/2}$, or from the general form with the same components, and $n = 3.15$ | 4 |
| (d) Principal stresses 104.4 and $-22.9$ MPa (named $\sigma_A$, $\sigma_B$ or $\sigma_1$, $\sigma_2$), and $\sigma' = 117.5$ MPa again from the principal-stress form | 2 |
| (d) First estimate 3.54, higher than the von Mises $n$ by about 11 to 13 percent, whichever of the two is taken as the base, with the reason: the compressive $\sigma_B$ adds to $\sigma'$, which $S_y/\sigma_A$ ignores | 2 |

## Problem 3: Adding a middle support: the closet rod, round 2 (20 pts)

**Final answers:** first-degree indeterminate; $R_B = 5wl/8 = 75.0$ N;
$R_A = R_C = 22.5$ N, 62.5 percent of the 120 N on the center bracket;
$M_B = -4.50$ N·m (hogging), $\sigma = 7.32$ MPa over the center bracket,
against 29.3 MPa at midspan without it, a factor of 4.

![Top left: the released rod, simply supported over 1.2 m under the uniform load, sagging at midspan by 5wl to the fourth over 384EI. Top right: the same beam under the center-bracket force R_B alone, lifted at midspan by R_B l cubed over 48EI. Bottom: the bending-moment diagram of the rod with the center bracket, rising to +2.53 N·m 0.225 m from each end and falling to minus 4.5 N·m over the center bracket, with the dashed parabola of the rod without the bracket peaking at +18 N·m at midspan](figures/sol-p3-release-moment.png)

**Solution.** Assumptions: the three brackets are rigid and at one height;
the tube is prismatic and linear elastic; the coats are a uniform load over
the whole span; deflections are small, so the Table A-9 cases can be added
([§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4),
p. 187).

**(a)** The rod has three vertical reactions, $R_A$, $R_B$, $R_C$, and with
only vertical loads two useful equilibrium equations, $\sum F_y = 0$ and
$\sum M = 0$: three unknowns, two equations, one redundant reaction. Counting
the horizontal reaction at the pin A as well gives four unknowns against three
equations, the same one redundant.

**(b)** Release the center bracket. What is left is a simply supported rod of
span $l = 1.2$ m, and Table A-9 gives its midspan deflection under the coats
and under $R_B$ pushing up at midspan (the uniform-load and center-load rows
for simple supports):

> $y_w = -\dfrac{5wl^4}{384EI}, \qquad y_R = +\dfrac{R_B l^3}{48EI}$

The center bracket holds the midpoint at its original height:

> $y_w + y_R = 0 \quad\Rightarrow\quad R_B = \dfrac{48}{384}(5wl) = \dfrac{5wl}{8} = \dfrac{5(100)(1.2)}{8} = \mathbf{75.0}\ \text{N}$

$EI$ cancels; the given $I$ is not needed for the reactions.

**(c)** By symmetry, with $wl = 120$ N:

> $R_A = R_C = \dfrac{wl - R_B}{2} = \dfrac{120 - 75}{2} = \mathbf{22.5}\ \text{N}$

Check: $22.5 + 75.0 + 22.5 = 120$ N. The center bracket carries
$75/120 = 5/8$, **62.5 percent**. It takes more than half because it sits
where the unsupported rod would sag most, so it has to push hardest to hold
that point up; each end bracket drops from 60 N to 22.5 N.

**(d)** Moment over the center bracket, from the free body of the left half:

> $M_B = R_A(0.6) - w(0.6)\left(\dfrac{0.6}{2}\right) = 13.5 - 18.0 = \mathbf{-4.50}\ \text{N·m}$

which is $-wl^2/32$. Negative is **hogging**: the rod humps over the center
bracket, top in tension, the opposite of the sagging midspan of Homework 4.
Between the brackets the moment peaks at only $+2.53$ N·m, 0.225 m from each
end, so $M_B$ is the largest moment in the rod. With $c = 12.5$ mm,
[Eq. (3-29a)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/26[data-uuid-db43db164ee842bf8024f094f962d7b6]/2[data-uuid-3f958176cf2d48bfbaad89f0b633f9e6]/2[data-uuid-6cc78b24a1bc4950a3da0f230cfa6c38]/2/2/4[data-uuid-71bd5174bbce400485cc0349db2d666c]),
§3-10, p. 114:

> $\sigma = \dfrac{Mc}{I} = \dfrac{(4.50\ \text{N·m})(0.0125\ \text{m})}{7.68 \times 10^{-9}\ \text{m}^4} = \mathbf{7.32}\ \text{MPa}$

Without the center bracket the rod is simply supported, with its largest
moment at midspan:

> $M_{\max} = \dfrac{wl^2}{8} = \dfrac{100(1.2)^2}{8} = 18.0\ \text{N·m}, \qquad \sigma = \dfrac{18.0(0.0125)}{7.68 \times 10^{-9}} = 29.3\ \text{MPa}$

What it means for the design: one bracket cuts the largest bending moment, and
with it the largest stress, by a factor of 4, and moves it from midspan to the
top of the tube over the new bracket. The sag goes down much more: each 0.6 m
half now behaves like a short propped span.

**Common errors:** guessing $R_B = wl/2 = 60$ N (that is what statics alone
would suggest, and it is wrong); using the cantilever tip-deflection cases
instead of the simply supported midspan cases (the released structure is the
simple span, not a cantilever); calling $M_B$ sagging; comparing with the
Homework 4 moment, which included the garment bag.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) The count: three vertical reactions against two equations, or four reactions against three with the horizontal one at A, either way one redundant reaction | 3 |
| (b) Released structure identified as the simple span (sketched or named) and compatibility written symbolically, $y_w + y_R = 0$ with $5wl^4/(384EI)$ and $R_B l^3/(48EI)$ (any sign convention that sets the two equal and opposite) | 5 |
| (b) $R_B = 5wl/8 = 75.0$ N | 3 |
| (c) $R_A = R_C = 22.5$ N, the sum checked against 120 N, and the fraction, 5/8 or 62.5 percent | 3 |
| (d) $M_B$ of magnitude 4.50 N·m, identified as hogging (top in tension); a negative sign under a stated convention earns it | 3 |
| (d) $\sigma = 7.32$ MPa over the center bracket from $Mc/I$ (7.33 MPa with the unrounded $I$), compared with 29.3 MPa at midspan without it (a factor of 4) | 3 |

## Problem 4: A three-dimensional stress state to von Mises: shop-press cylinder (20 pts)

**Final answers:** $\sigma_1 = 100$ MPa (hoop), $\sigma_2 = 40$ MPa
(axial), $\sigma_3 = -20$ MPa (radial); $\sigma' = 103.9$ MPa, $n = 3.56$;
$\sigma_{av} = 40$ MPa, the deviatoric part is 60, 0 and $-60$ MPa, and it
gives the same 103.9 MPa; dropping $\sigma_3$ gives $\sigma' = 87.2$ MPa and
$n = 4.24$, 19 percent high, on the unsafe side.

![Mohr's three circles for the bore point, solid, through sigma 3 = minus 20, sigma 2 = 40 and sigma 1 = 100 MPa, the largest of radius 60 MPa; dashed, the same three circles shifted left by sigma av = 40 MPa, through minus 60, 0 and 60 MPa, the same size](figures/sol-p4-circles.png)

**Solution.** Assumptions: the three reported stresses are principal (by
the cylinder's symmetry there is no shear on the hoop, axial and radial faces);
the steel is ductile, so the distortion-energy theory applies; $S_y = 370$ MPa
for AISI 1018 cold-drawn ([Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]), p. 1074).

**(a)** Ranked: $\sigma_1 = 100$ MPa (hoop), $\sigma_2 = 40$ MPa (axial),
$\sigma_3 = -20$ MPa (radial). The element is a cube with tension on the hoop
and axial faces and compression on the radial faces, and no shear on any of
them. The radial stress on the bore is exactly the oil pressure, $-p$: the oil
pushes on that face with 20 MPa, which is a quick check that the model's
loads are right.

General form in principal stresses,
[Eq. (5-12)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/50[data-uuid-ad0802f71f7c438d94988f1ee4b9c66d]/2[data-uuid-efef127a1a3a4edc849e3ea1e3e2bae9]/2[data-uuid-3c32caec57af4904800a8869f934f876]/2/2/4[data-uuid-9a4893b5e40247629ce6d4d793ac2930]),
§5-5, p. 262:

> $\sigma' = \left[\dfrac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}\right]^{1/2} = \left[\dfrac{60^2 + 60^2 + (-120)^2}{2}\right]^{1/2} = \sqrt{10{,}800} = \mathbf{103.9}\ \text{MPa}$

> $n = \dfrac{S_y}{\sigma'} = \dfrac{370}{103.9} = \mathbf{3.56}$

**(b)** The hydrostatic part is the average of the three:

> $\sigma_{av} = \dfrac{\sigma_1 + \sigma_2 + \sigma_3}{3} = \dfrac{100 + 40 - 20}{3} = \mathbf{40}\ \text{MPa}$

The deviatoric part, what is left, $\sigma_i - \sigma_{av}$, is **60, 0 and
$-60$ MPa**. Its
differences are 60, 60 and $-120$ MPa, the same three as before, so it gives
the same $\sigma' = 103.9$ MPa. Subtracting one number from all three
principal stresses slides Mohr's circles along the $\sigma$ axis without
changing their size (the dashed circles in the figure). So the part of the
stress that acts equally on every face contributes nothing to $\sigma'$: only
the part that changes the element's shape can start yielding, the Lecture 16
point about the steel ball at the bottom of the Challenger Deep.

**(c)** With $\sigma_3$ set to zero, the plane-stress form
[Eq. (5-13)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]),
p. 263, with $\sigma_A = 100$ and $\sigma_B = 40$ MPa (or Eq. (5-12) with a
zero):

> $\sigma' = \left(100^2 - 100(40) + 40^2\right)^{1/2} = \sqrt{7600} = 87.2\ \text{MPa}, \qquad n = \dfrac{370}{87.2} = 4.24$

That is on the **unsafe** side: $4.24/3.56 = 1.19$, a factor of safety 19
percent too high, from a $\sigma'$ that is 16 percent too low. The $-20$ MPa
is small, but it is a compression sitting across two tensions, and dropping
it shrinks the largest difference from 120 to 100 MPa. The bore is not a free
surface: the oil loads it.

What it means for the design: $n = 3.56$ is a comfortable static margin. A
press cylinder is pressurized once per stroke, so the bore also has to be
checked for fatigue later in the course. These are also the stresses a
closed-end thick-walled cylinder with an outer-to-inner radius ratio of 1.22
has on its bore at 20 MPa, which Lecture 28 derives, so the finite element
model agrees with the closed-form answer.

**Common errors:** dropping the $1/2$ inside the root (147 MPa); ranking the
stresses and then using only $\sigma_1 - \sigma_3$, which is the maximum shear
stress theory of Lecture 17, not von Mises; treating $-20$ MPa as $+20$ MPa,
which gives $\sigma' = 72.1$ MPa; applying the plane-stress form to all three
stresses.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| (a) Ranked $\sigma_1 = 100$, $\sigma_2 = 40$, $\sigma_3 = -20$ MPa, with a stress element showing the three normal stresses and no shear | 3 |
| (a) The general von Mises form in principal stresses written symbolically before numbers go in | 3 |
| (a) $\sigma' = 103.9$ MPa and $n = 3.56$ | 5 |
| (b) $\sigma_{av} = 40$ MPa, the deviatoric part (what is left) 60, 0 and $-60$ MPa, and $\sigma' = 103.9$ MPa from it | 4 |
| (b) One sentence: the part acting equally on every face does not contribute to $\sigma'$ (to yielding), however it is worded | 1 |
| (c) $\sigma' = 87.2$ MPa and $n = 4.24$ with $\sigma_3$ dropped | 2 |
| (c) Unsafe side, by about 16 to 19 percent, whichever of the two numbers is taken as the base, in $n$ or in $\sigma'$ | 2 |

## Problem 5: Propped treehouse joist (25 pts)

**Final answers:** $R_2 = 5F/16 = 250$ N; $R_1 = 550$ N;
$M_1 = 240$ N·m (hogging) at the wall and $+200$ N·m (sagging) under the
load, so the wall section governs; the prop carries 31.25 percent. At a load
20 percent heavier, $R_2 = 300$ N and $M_1 = 288$ N·m, both up by exactly
20 percent, and a factor of safety of 1.4 becomes 1.17.

![Top left: the released cantilever under F at midspan, its free end dropping by 5Fl cubed over 48EI. Top right: the same cantilever under R_2 alone at the tip, rising by R_2 l cubed over 3EI. Bottom: the bending-moment diagram of the propped joist, minus 240 N·m at the wall, crossing zero 0.436 m out, +200 N·m under the load at 0.8 m, and zero at the prop](figures/sol-p5-release-moment.png)

**Solution** (structured template; yours should have all seven parts).

- **Given:** joist fixed at the trunk bracket (support 1), rigid prop at the
  outer end (support 2), both at one height; $l = 1.6$ m; $F = 800$ N at
  midspan, $a = 0.8$ m from the wall.
- **Find:** $R_2$ by compatibility; $R_1$ and $M_1$; the moment diagram and
  the governing section; the effect of a 20 percent heavier load.
- **Sketch:** the propped joist with $R_1$, $M_1$, $R_2$ and $F$; the released
  cantilever twice, once under $F$ and once under $R_2$ (figure above).
- **Assumptions:** the prop does not settle and holds the tip at its
  unloaded height; the joist is prismatic and linear elastic, so $EI$ is
  constant and cancels; its own weight is neglected; deflections are small, so
  the two Table A-9 cases add.
- **Equations:** compatibility $y_F + y_R = 0$ at the prop; Table A-9
  cantilever rows; $\sum F_y = 0$ and $\sum M_1 = 0$.
- **Solve:**
  - **(a)** Released cantilever, load $F$ at $a = l/2$, deflection at the free
    end. The cantilever intermediate-load row of Table A-9 gives, beyond the
    load ($a \le x \le l$), $y = Fa^2(a - 3x)/(6EI)$. At $x = l$ with $a = l/2$:

    > $y_F = \dfrac{F(l/2)^2(l/2 - 3l)}{6EI} = -\dfrac{5Fl^3}{48EI}$

    Tip load $R_2$ upward, the end-load row:

    > $y_R = +\dfrac{R_2 l^3}{3EI}$

    The prop holds the tip:

    > $y_F + y_R = 0 \quad\Rightarrow\quad R_2 = \dfrac{3}{48}(5F) = \dfrac{5F}{16} = \dfrac{5(800)}{16} = \mathbf{250}\ \text{N}$

  - **(b)** Equilibrium, now that $R_2$ is known:

    > $R_1 = F - R_2 = 800 - 250 = \mathbf{550}\ \text{N (up)}$

    > $M_1 = F\dfrac{l}{2} - R_2 l = 800(0.8) - 250(1.6) = 640 - 400 = \mathbf{240}\ \text{N·m}$

    which is $3Fl/16$. On the moment diagram the wall value is $-240$ N·m
    (hogging, top in tension at the bracket). From the wall the moment rises
    with slope $R_1 = 550$ N, crosses zero 0.436 m out, and reaches

    > $M_{\text{load}} = R_2\dfrac{l}{2} = 250(0.8) = \mathbf{+200}\ \text{N·m}$ (sagging)

    under the person, then falls to zero at the prop. The **wall section
    governs**, 240 against 200 N·m: that is where the joist and the trunk
    bracket, with its fasteners, see the largest moment.
  - **(d)(i)** The true load is $F' = 1.2(800) = 960$ N. The geometry and the
    compatibility condition do not change, so the same fractions hold:

    > $R_2' = \dfrac{5F'}{16} = \mathbf{300}\ \text{N} \quad (+20\%), \qquad M_1' = \dfrac{3F'l}{16} = \dfrac{3(960)(1.6)}{16} = \mathbf{288}\ \text{N·m} \quad (+20\%)$

  - **(d)(ii)** It **passes the error straight through**, no more and no less.
    Every reaction and moment is a fixed multiple of $F$ ($5/16$, $11/16$,
    $3l/16$) set by the geometry alone, because the compatibility equation is
    linear in $F$ and $R_2$; so 20 percent more load gives exactly 20 percent
    more of each.
  - **(d)(iii)** Stress in the bracket is proportional to the load and its
    strength has not changed, so

    > $n' = \dfrac{1.4}{1.2} = \mathbf{1.17}$

    A design that appeared to have 40 percent margin has 17 percent. Nothing
    inside the calculation shows it: the reactions still sum to the applied
    load and the moment diagram still closes. Only a check of the input
    against the real structure catches it: weigh the load, measure a reaction
    (a scale or a load cell under the prop, as in the Lecture 15 rig and the
    propped ruler), measure a deflection and compare it with the prediction,
    or have someone recompute the load from the final design. At Quebec the
    dead load was not recomputed after the design changed, and the margin the
    chord was left with was smaller than it looked.
- **Sanity check, (c):** $R_1 + R_2 = 550 + 250 = 800$ N $= F$. The prop
  carries $250/800 = 31.25$ percent, less than half, because the built-in end
  resists rotation as well as deflection and so is the stiffer support; the
  stiffer support takes the larger share, exactly as in the propped ruler of
  Lecture 15. Table A-9's row for fixed and simple supports with a center load
  lists the same $R_2 = 5F/16$ and $M_1 = 3Fl/16$. Without the prop the wall
  moment would be $Fl/2 = 640$ N·m, so the prop cuts it by 62.5 percent.

**Common errors:** using the midspan deflection of the released cantilever,
$Fl^3/(24EI)$, instead of its tip deflection (the prop is at the tip, so the
compatibility equation is written there); releasing the wall instead of the
prop, then using simply supported cases for a beam that is still fixed at one
end; forgetting $M_1$ in the moment balance; comparing $-240$ with $+200$ by
sign instead of magnitude and naming midspan as the governing section.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template, all seven parts present with something written under each, not headings alone | 4 |
| (a) Released structure identified as the cantilever (sketched or named), with both tip deflections written symbolically: $5Fl^3/(48EI)$ (or $Fa^2(3l - a)/(6EI)$ with $a = l/2$) and $R_2 l^3/(3EI)$, with any sign convention that makes them opposite | 5 |
| (a) $R_2 = 5F/16 = 250$ N | 3 |
| (b) $R_1 = 550$ N and $M_1$ of magnitude 240 N·m, identified as hogging or given a sign under a stated convention | 3 |
| (b) Moment diagram with 240 N·m hogging at the wall and 200 N·m sagging under the load, and the wall named as the governing section | 3 |
| (c) Reactions summed to 800 N, and why the prop takes less than half: the fixed end also resists rotation, so it is the stiffer support, however it is worded | 2 |
| (d)(i) $R_2 = 300$ N and $M_1 = 288$ N·m, each up 20 percent | 2 |
| (d)(ii) Passes the error through, not amplified, argued from every reaction being a fixed multiple of $F$ (linearity) | 1 |
| (d)(iii) $n = 1.17$, and one check made outside the calculation: weighing the load, measuring a reaction or a deflection, or an independent recomputation of the load | 2 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Axially indeterminate: shop jack column | | 15 |
| 2, Bending and torsion to a von Mises stress: conveyor jackshaft | | 20 |
| 3, Adding a middle support: the closet rod, round 2 | | 20 |
| 4, A three-dimensional stress state to von Mises: shop-press cylinder | | 20 |
| 5, Propped treehouse joist | | 25 |
| **Total** | | **100** |

That total is your initial score. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: 70 earns back up to 70% of the
30 you missed, so up to 91.

## Sources and credits

- Problem 1: in the style of the bar held between rigid supports in Shigley,
  *Mechanical Engineering Design*,
  [§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
  p. 212.
- Problem 2: in the style of the Lecture 14 motor shaft, carried to the von
  Mises stress of Lecture 16; Shigley
  [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4),
  p. 114,
  [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4),
  p. 126, and
  [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
  p. 263.
- Problem 3: continues the Homework 4 closet rod; the released-redundant
  method of Shigley
  [§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
  p. 212.
- Problem 4: in the style of the three-dimensional cases of Shigley
  [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4),
  pp. 261 to 262, and the hydrostatic split of the Lecture 16 presentation.
- Problem 5: in the style of the propped cantilevers of Shigley
  [§4-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4),
  p. 212, and the Lecture 15 propped ruler; part (d) refers to the Quebec
  Bridge collapse of 1907 (Royal Commission report, 1908).
- Strength from Shigley
  [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]),
  p. 1074. Every figure is drawn by the course's own
  [`figures/make_figures.py`](figures/make_figures.py); no third-party
  material.

*This guide follows the course
homework solution-guide template.*
