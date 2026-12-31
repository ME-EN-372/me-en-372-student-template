# Homework 1: Solution Guide (self-grading)

**For:** [Homework 1](index.md), due Friday, September 11, 2026, 5:00 pm MT.
**Released:** Monday, September 14, 2026, 8:00 am MT.
**Self-grade and corrections due:** Wednesday, September 16, 2026, 5:00 pm MT.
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
followed by any corrections on new pages. Everything is due Wednesday,
September 16, 2026, 5:00 pm MT.

If your numbers differ slightly (for example 76.3 versus 76.4 MPa), that is
rounding, full credit. If they differ by a factor of 2, 4, or a power of ten,
find the reason (radius versus diameter, mm versus m, kN versus N) and note it
in your margin.

If something still does not make sense after you have read the guide, let me
or one of the teaching assistants know.

---

## Problem 1: Axial stress and factor of safety (10 pts)

**Final answers:** $\sigma = 76.4$ MPa (tension); $n = 2.88$, about 2.9.

![Left: free-body diagram of the whole rod, a two-force member with P = 6.0 kN pulling down at the bottom and the boom pulling up with 6.0 kN at the top. Right: the piece below a cut, where the uniform stress sigma = P/A = 76.4 MPa on the cut face balances P](figures/sol-p1-rod-fbd.png)

**Solution.**

**(a)** The rod hangs from the boom and carries $P$ at its lower end, with
nothing else acting along it, so it is a two-force member: the free-body
diagram (FBD, left above) has $P = 6.0$ kN down at the bottom and the boom's
6.0 kN up at the top. Cut it
anywhere and $\sum F_y = 0$ on the piece below gives an internal tension
$N = P = 6.0$ kN (right above). The rod's own weight, a few newtons, is
neglected.

**(b)** Axial normal stress, $\sigma = F/A$
([Shigley §3-9, p. 112](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4)),
valid because the load acts through the centroid of a straight bar:

> $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (10\ \text{mm})^2}{4} = 78.54\ \text{mm}^2$

> $\sigma = \dfrac{P}{A} = \dfrac{6000\ \text{N}}{78.54\ \text{mm}^2} = \mathbf{76.4}\ \text{MPa}$ (tension)

Newtons over square millimeters give megapascals directly. In SI base units
the same line reads $6000\ \text{N} / 7.854 \times 10^{-5}\ \text{m}^2 = 76.4 \times 10^{6}\ \text{Pa}$.

**(c)** Factor of safety against yield
([Shigley §1-11, p. 15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4)),
with $S_y = 220$ MPa for 1018 hot-rolled steel
([Table A-20, p. 1074](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum])):

> $n = \dfrac{S_y}{\sigma} = \dfrac{220\ \text{MPa}}{76.4\ \text{MPa}} = \mathbf{2.88}$

Sanity check: 76 MPa is about a third of 220 MPa, so $n$ near 3 is what it
should be. For the design, the rod would reach yield at about
$2.88 \times 6.0 = 17$ kN if nothing else changed.

Why not accept $n = 1.0$: at $n = 1$ the rod is predicted to be exactly at
yield, and the load, the diameter and $S_y$ are all uncertain (a hoist is
jerked and overloaded, a bar from a given heat can test below the handbook
value, the model leaves things out), so the factor has to leave margin for
what the calculation does not capture
([Shigley §1-10, p. 15](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/52[data-uuid-aefbedd7724d4af6bf21436d467f1ff3]!/4/2[data-uuid-8f645dc9468743e5af2cb08a379aaacd]/8[data-uuid-b60b8505961042ca8ec652bd0a293f75]/12[data-uuid-cd489263ec754c2a8b22331137d2868e]/2[data-uuid-700b40426034497dbfdb32ce00568d81])
lists these sources of uncertainty).

**(d)** Any answer that names something this number does not cover, with a
sensible measurement, earns the row. Strong ones:

- The load is treated as static, but a hoist is jerked when a load is picked
  up or swings. Measure the peak load over a real lift with a load cell or a
  strain gauge on the rod.
- The rod is checked against yield once, not against fatigue from thousands
  of lifts. Measure the load history: how many lifts, and how large.
- The ends of a tie rod are threaded or pinned, and the stress at a thread
  root or a pin hole is higher than $P/A$ (Lecture 7, on Friday,
  September 18, puts a number on it).
  Inspect or test the end connection, not just the plain bar.
- Corrosion or wear reduces the section over years in a shop. Measure the
  diameter where it is smallest.
- $S_y$ is a handbook value for the grade, not a property of this bar.
  Test a coupon from the same stock.

Creep also names a mode this number does not cover and earns the row, though
it is unlikely here: steel at room temperature and a third of its yield
strength does not creep. In the Big Dig it was the epoxy holding the
anchors that crept, and a 2-minute proof test could not see it.
The point carries over: $n = 2.88$ is a factor of safety against the one
failure mode you checked.

**Common errors:** using $d$ where $r$ belongs in $A$ ($\pi d^2$ instead of
$\pi d^2/4$ or $\pi r^2$ gives a 4× error); leaving the stress in Pa or kPa
without converting; computing $n = \sigma/S_y$ upside down, which gives 0.35
and says a hoist rod fails at a third of its working load (a sanity check
catches this at once).

**Self-grading checklist (10 pts):**

| Item | Pts |
|---|---:|
| Sketch/FBD of the rod with P labeled | 2 |
| Area computed correctly (symbolically, then numerically) | 2 |
| $\sigma = 76.4$ MPa with correct units | 2 |
| $n \approx 2.9$ | 2 |
| One-sentence justification for $n > 1$ mentions uncertainty/variability | 1 |
| (d) names a failure mode the number does not cover, and what to measure | 1 |

## Problem 2: FBD and support reactions: diving board (20 pts)

**Final answers:** $B_y = 1750$ N (upward); $A_y = 1050$ N (downward); $A_x = 0$.

![Solved free-body diagram of the diving board: A_x = 0 drawn as a horizontal arrow at the pin A, A_y = 1050 N acting downward at A, B_y = 1750 N acting upward at B (1.2 m from A), and the 700 N load acting downward at the tip C (1.8 m beyond B)](figures/sol-p2-fbd.png)

**Solution.**

**(a)** Free-body diagram: cut the board free from both supports. The pin at A
stops motion in both directions, so it supplies two components, $A_x$ and
$A_y$; the roller at B stops only vertical motion, so it supplies $B_y$. Draw
each with an assumed direction (up for $A_y$ and $B_y$ is the usual guess),
plus the 700 N load down at C, $x = 3.0$ m. The figure above shows the
solved directions. The board's weight is neglected, as the statement says.

**(b)** Equilibrium in the plane,
[Shigley Eqs. (3-1) and (3-2), p. 92](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/2/4[data-uuid-16e7dc8dd38043888866ac307e4919c1]).
Nothing pushes along the board:

> $\sum F_x = A_x = 0 \;\Rightarrow\; A_x = \mathbf{0}$

Moments about A (counterclockwise positive) leave $A_x$ and $A_y$ out:

> $\sum M_A = B_y (1.2\ \text{m}) - (700\ \text{N})(3.0\ \text{m}) = 0 \;\Rightarrow\; B_y = \mathbf{1750}\ \text{N (up)}$

Vertical balance, with $A_y$ assumed up:

> $\sum F_y = A_y + 1750\ \text{N} - 700\ \text{N} = 0 \;\Rightarrow\; A_y = -1050\ \text{N}$

The negative sign means $A_y$ acts opposite the assumed arrow: **1050 N
downward**. Writing $-1050$ N against an upward arrow and drawing 1050 N down
say the same thing.

Sanity check, moments about B (counterclockwise positive):
$(1050\ \text{N})(1.2\ \text{m}) - (700\ \text{N})(1.8\ \text{m}) = 1260 - 1260 = 0$ ✓.

**(c)** The swimmer's weight beyond the fulcrum tries to rotate the board
about B and lift its rear end, so the rear anchor must **pull the board
down**: its bolts are in tension (a hold-down), not a support the board rests
on. For the design, the fulcrum carries 1750 N, two and a half times the
swimmer's weight, and a diver bouncing on the tip multiplies both reactions.

**Common errors:** taking moments about A with 1.8 m as the load's arm (it is
3.0 m from A); flipping the sign of $A_y$ silently instead of stating the
direction; leaving $A_x$ off the diagram (a pin has two components even when
one of them is zero).

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| FBD with correct support symbols and all three reaction components ($A_x$, $A_y$, $B_y$) with assumed directions | 6 |
| Moment equation about a support, written symbolically with correct arms | 4 |
| $B_y = 1750$ N up | 4 |
| $A_y$: magnitude 1050 N, acting **down**. A downward arrow, or $-1050$ N against an assumed upward arrow, both earn this | 4 |
| $A_x$ carried on the free-body diagram as a reaction component and stated to be zero, whether from $\sum F_x$ or from the loading | 2 |

## Problem 3: Torsion: bottom-bracket spindle (20 pts)

**Final answers:** $T = 102$ N·m; $\tau_{\max} = 64.9$ MPa; $\sigma_1 = +64.9$ MPa and
$\sigma_2 = -64.9$ MPa on planes at 45° to the shaft axis.

**Solution.**

**(a)** With the crank level, the pedal force acts at the full crank length,
perpendicular to it. Moments about the spindle axis:

> $T = F L = (600\ \text{N})(0.170\ \text{m}) = \mathbf{102}\ \text{N·m}$

**(b)** Torsional shear in a solid round shaft is zero on the axis and
largest at the surface,
[Shigley Eq. (3-37), p. 127](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]),
with $r = d/2$ the surface radius and $J = \pi d^4/32$ the polar second
moment of area:

> $J = \dfrac{\pi d^4}{32} = \dfrac{\pi (20\ \text{mm})^4}{32} = 15\,708\ \text{mm}^4$

> $\tau_{\max} = \dfrac{T r}{J} = \dfrac{(102 \times 10^3\ \text{N·mm})(10\ \text{mm})}{15\,708\ \text{mm}^4} = \mathbf{64.9}\ \text{MPa}$

(The same number from $\tau_{\max} = 16T/(\pi d^3)$.) Sanity check: the L2
presentation works this spindle with an 800 N rider and gets 136 N·m and
87 MPa; the stress is linear in the load, so 600 N gives
$87 \times 600/800 = 65$ MPa ✓. Use your own 600 N numbers, not the slide's.

![Left: the surface element with x along the spindle axis, in pure shear, tau = 64.9 MPa on all four faces. Center: Mohr's circle, clockwise shear plotted up, centered at the origin with radius 64.9 MPa; the x-face point X is at (0, 64.9 ccw) at the bottom and Y at (0, 64.9 cw) at the top; sigma 1 = 64.9 and sigma 2 = negative 64.9 where the circle crosses the axis, 90 degrees counterclockwise from X. Right: the principal element rotated 45 degrees counterclockwise, with sigma 1 = +64.9 MPa in tension and sigma 2 = negative 64.9 MPa in compression](figures/sol-p3-elements.png)

**(c)** On the surface, with $x$ along the axis, the element carries
$\sigma_x = \sigma_y = 0$ and $\tau_{xy} = 64.9$ MPa: pure shear. Mohr's
circle
([Shigley §3-6, p. 102](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4))
is centered at the origin with radius $R = \tau_{xy}$:

> $\sigma_1, \sigma_2 = 0 \pm 64.9 = \mathbf{+64.9}\ \text{MPa},\ \mathbf{-64.9}\ \text{MPa}$

> $2\theta_p = 90^\circ \;\Rightarrow\; \theta_p = \mathbf{45^\circ}$ to the shaft axis

Tension acts on one 45° diagonal and compression on the other. Which diagonal
carries the tension depends on the direction of the torque, so "45° to the
axis" is the complete answer. The outer surface is free, so the third
principal stress is zero; listing all three in Shigley's order,
$\sigma_1 = 64.9$, $\sigma_2 = 0$, $\sigma_3 = -64.9$ MPa
([Shigley §3-7, p. 109](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4)),
is the same answer.

The chalk twisted in class broke on a 45° helix.
The stress acting across that fracture surface is the normal stress
$\sigma_1$, the tension: the helix is the surface perpendicular to
$\sigma_1$. Chalk, like gray cast iron, is brittle and weaker in tension than
in shear. In pure shear $\sigma_1$ equals $\tau_{\max}$, so the tension on the
45° helix reaches the tensile strength before the shear reaches the shear
strength, and the chalk separates there. The plane of maximum shear is the cross section itself; a ductile
steel bar twisted to failure shears flat across it instead.

For the design: every point on the spindle surface sees 64.9 MPa of tension
on a 45° helix, and each pedal stroke applies and removes it, which is why
cranks and spindles are checked for fatigue (from Monday, October 19).

**Common errors:** using 170 mm without converting to meters in
$T = FL$ (a factor of $10^3$); using $d$ instead of $r$ in $\tau = Tr/J$
(a factor of 2); copying 136 N·m and 87 MPa from the L2 slide, which uses
an 800 N rider; reporting the principal stresses as $\pm 32.5$ MPa by
halving (for pure shear the circle's radius *is* $\tau$); naming the maximum
shear as the stress that broke the chalk.

**Self-grading checklist (20 pts):**

| Item | Pts |
|---|---:|
| $T = 102$ N·m, with the 170 mm crank identified as the lever arm | 4 |
| Correct symbolic setup ($\tau = Tr/J$ or $\tau = 16T/(\pi d^3)$) before numbers | 4 |
| $\tau_{\max} = 64.9$ MPa with units | 5 |
| Principal stresses $\pm 64.9$ MPa on 45° planes | 5 |
| One-sentence chalk-demo connection (brittle fracture perpendicular to $\sigma_1$) | 2 |

## Problem 4: Plane stress and Mohr's circle (25 pts)

**Final answers:** center $C = 20$ MPa, $R = 67.1$ MPa; $\sigma_1 = 87.1$ MPa,
$\sigma_2 = -47.1$ MPa; $\tau_{\max}$ (in-plane) $= 67.1$ MPa; $\theta_p = 13.3^\circ$ counterclockwise.

![Left: the given element, sigma x = 80 MPa tension on the x faces, sigma y = negative 40 MPa with its arrows drawn inward in compression on the y faces, and tau xy = 30 MPa pointing in +y on the +x face. Center: Mohr's circle with clockwise shear plotted up: X at (80, 30 ccw) below the axis, Y at (negative 40, 30 cw) above it, center C = 20 MPa, radius R = 67.1 MPa, sigma 1 = 87.1 and sigma 2 = negative 47.1 on the axis, tau max = 67.1 at the top, and the radius turned 26.6 degrees counterclockwise from X to sigma 1. Right: the principal element rotated 13.3 degrees counterclockwise, with 87.1 MPa tension and 47.1 MPa compression](figures/sol-p4-element-and-mohr.png)

**Solution.** The statement's $\theta_p$ is the angle Shigley and the L2
presentation call $\phi_p$.

**(a)** The stress element is the left panel above: 80 MPa tension on the
$x$ faces (arrows out), 40 MPa compression on the $y$ faces (arrows in), and
$\tau_{xy} = +30$ MPa, which points in $+y$ on the $+x$ face and in $+x$ on
the $+y$ face ([Figure 3-10, p. 103](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/26[data-uuid-c11ba2413515494b96641752ac94c1b7]/4/2[data-uuid-2fc35ddcbf3a469e95a9d1b461d336fd]/4/1:6[ati%2Con%20])
convention). The shear on the $x$ faces, taken alone, turns the element
counterclockwise (the shear on the $y$ faces turns it clockwise), and that is
the sense part (b) plots for the $x$ face.

**(b)** Center and radius:

> $C = \dfrac{\sigma_x + \sigma_y}{2} = \dfrac{80 + (-40)}{2} = \mathbf{20}\ \text{MPa}$

> $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{60^2 + 30^2} = \sqrt{4500} = \mathbf{67.1}\ \text{MPa}$

In the course convention for drawing the circle, shear that turns the element
clockwise is plotted up
([Figure 3-12, p. 106](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/18[data-uuid-f28628dbc4004e53999e5711364693ef]/4/2[data-uuid-a32f37b29fa844fca38917ffb31c41e5]/4)).
So the $x$-face point is X (80, 30 ccw), below the axis, and the $y$-face
point is Y ($-40$, 30 cw), above it. A circle drawn with the other common
convention (positive $\tau_{xy}$ plotted up) is a mirror image and earns the
same credit when it is used consistently.

**(c)** Principal stresses,
[Shigley Eq. (3-14), p. 104](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]),
where the circle crosses the axis, and the largest in-plane shear at its top:

> $\sigma_1 = C + R = 20 + 67.1 = \mathbf{87.1}\ \text{MPa}$

> $\sigma_2 = C - R = 20 - 67.1 = \mathbf{-47.1}\ \text{MPa}$

> $\tau_{\max} = R = \mathbf{67.1}\ \text{MPa}$

The maximum-shear faces sit 45° from the principal faces, at 58.3°
counterclockwise (equivalently 31.7° clockwise) from $x$, and carry the
normal stress $C = 20$ MPa as well. Because $\sigma_1$ and $\sigma_2$ have
opposite signs, the third principal stress, zero, lies between them, so 67.1
MPa is also the largest shear in three dimensions.

**(d)** Principal direction,
[Shigley Eq. (3-13), p. 104](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]):

> $\tan 2\theta_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y} = \dfrac{60}{120} = 0.5 \;\Rightarrow\; 2\theta_p = 26.6^\circ$

> $\theta_p = \mathbf{13.3^\circ}$ **counterclockwise** from the $x$ axis to the $\sigma_1$ direction

On the circle, the radius turns 26.6° counterclockwise from X to $\sigma_1$;
on the part, the element turns half that, the same way. Check with the
transformation equation
([Shigley Eq. (3-8), p. 103](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/14[data-uuid-fc4a7f3ba99d4b7c88c4fe12d03facfd]/2[data-uuid-bb96403b10f74cee9a60d36b566b3200]/2[data-uuid-4e70643c0ad741c696e309f332960a6a]/2/2/4[data-uuid-807fc713f4e64c40b8fd8c7dd67ad883]))
at $\theta = 13.3^\circ$ counterclockwise:

> $\sigma = 20 + 60 \cos 26.6^\circ + 30 \sin 26.6^\circ = 20 + 53.7 + 13.4 = 87.1\ \text{MPa}$ ✓

The rotated element (right panel above) carries 87.1 MPa tension on the faces
normal to the 13.3° direction, 47.1 MPa compression on the faces
perpendicular to them, and no shear.

**(e)** The sum of the normal stresses does not depend on the element's
orientation:

> $\sigma_1 + \sigma_2 = 87.1 + (-47.1) = 40\ \text{MPa} = \sigma_x + \sigma_y = 80 + (-40)$ ✓

Both sides equal $2C$, so the check catches any slip in the center, the most
common one being a dropped sign on $\sigma_y$ ($C = 60$ MPa, and the sum
becomes 120 against the given 40), as long as the right side is taken from
the stresses as given rather than from your own copy of them. It cannot catch a wrong radius, because $R$ cancels in the
sum; the transformation check in (d) catches that.

**Common errors:** dropping the sign of $\sigma_y = -40$ MPa in the center
(gives $C = 60$ MPa; part (e) catches it); computing $R$ with
$\sigma_x - \sigma_y = 120$ un-halved (gives 124 MPa); plotting the
counterclockwise shear of the $x$ face above the axis with the clockwise-up
convention, which turns $\theta_p$ the wrong way (the transformation check
catches it); reporting $\theta_p$ as 26.6°, the angle on the circle rather
than on the part.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Stress element drawn with correct senses for $\sigma_x$, $\sigma_y$, $\tau_{xy}$ | 3 |
| Center $C = 20$ MPa | 3 |
| Radius $R = 67.1$ MPa, built from the half-difference and the shear, in letters or in numbers | 5 |
| $\sigma_1 = 87.1$ MPa | 3 |
| $\sigma_2 = -47.1$ MPa | 3 |
| $\tau_{\max} = 67.1$ MPa | 3 |
| $\theta_p = 13.3^\circ$ and the rotated element sketched, with the sense clear from the sketch, from a sign, or from the word clockwise or counterclockwise | 3 |
| Part (e): the invariant check $\sigma_1 + \sigma_2 = \sigma_x + \sigma_y$ carried out, and one sentence on what it would have caught | 2 |

## Problem 5: Shear, moment diagrams: diving board (25 pts)

**Final answers:** max $|V| = 1050$ N (throughout A to B); max $|M| = 1260$ N·m at B;
top surface in tension from A to B.

![Three aligned diagrams for the diving board: the loading diagram with 1050 N down at A, 1750 N up at B, and 700 N down at C; the shear diagram, constant at negative 1050 N from A to B, stepping up 1750 N at B to +700 N from B to C, and closing to zero at C; and the moment diagram, falling linearly with slope negative 1050 N from zero at A to negative 1260 N·m at B and returning linearly with slope +700 N to zero at C](figures/sol-p5-vm-diagrams.png)

**Solution** (structured template, yours should have all seven parts).

- **Given:** the board of Problem 2: pin at A ($x = 0$), roller at B
  ($x = 1.2$ m), free tip C ($x = 3.0$ m); reactions $A_y = 1050$ N down,
  $B_y = 1750$ N up, $A_x = 0$; 700 N down at C.
- **Find:** $V(x)$ and $M(x)$ with values at A, B and C; the largest $|V|$
  and $|M|$ and where they occur; the sense of bending from A to B.
- **Sketch:** the loading diagram with the reactions, and the $V$ and $M$
  axes aligned below it (figure above).
- **Assumptions:** static loading; the board's weight neglected; point loads
  and point supports; a slender beam in small deflection. Sign convention
  ([Shigley Figure 3-3, p. 96](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20])):
  positive $V$ acts up on the left face of a slice and turns it clockwise;
  positive $M$ sags the beam, compressing the top.
- **Equations:** $q = dV/dx$ and $V = dM/dx$
  (Shigley Eqs. [(3-3)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/2/4[data-uuid-d5364d0a47444df5aec1d7a4a7d4b1b9])
  and [(3-4)](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/6/4[data-uuid-443826a5d98b405f8e5a711e73399466]), p. 96),
  with $q$ the load per unit length, positive up; here $q = 0$ between the
  point loads, so $V$ is constant on each span, steps at each point force by
  that force, and $M$ changes by the area under $V$.
- **Solve:**
  - **(a) Shear.** Cut just right of A and keep the left piece: the 1050 N
    reaction acts down, so $V = \mathbf{-1050}$ N, constant from A to B. At B
    the 1750 N upward reaction steps $V$ up to $-1050 + 1750 = \mathbf{+700}$ N,
    constant from B to C. The 700 N load at C steps it back to zero ✓.
  - **(a) Moment.** $M_A = 0$ at the pin. The area under $V$ from A to B:
    $M_B = 0 + (-1050\ \text{N})(1.2\ \text{m}) = \mathbf{-1260}$ N·m. From B to C:
    $M_C = -1260 + (700\ \text{N})(1.8\ \text{m}) = \mathbf{0}$ at the free tip ✓.
    Check from the right-hand piece cut at B: only the 700 N load acts on it,
    $M_B = -(700\ \text{N})(1.8\ \text{m}) = -1260$ N·m ✓.
  - **(b)** Largest $|V| = \mathbf{1050}$ N, on the whole span A to B.
    Largest $|M| = \mathbf{1260}$ N·m, at the fulcrum B.
  - **(c)** $M$ is **negative (hogging) over the whole span from A to B**, so
    the board is concave down there and the **top surface is in tension**
    (the bottom in compression).
- **Sanity check:** both diagrams close to zero at the free tip; the steps in
  $V$ equal the point forces (1050, 1750 and 700 N); the slope of $M$ on each
  span equals $V$ there ($-1050$ N then $+700$ N); and $|M|$ is largest at B,
  where $V$ changes sign.

With the opposite sign convention, stated in one line, the same diagrams
appear mirrored about the axis ($V = +1050$ then $-700$ N, $M_B = +1260$ N·m).
They earn the same credit, and the top surface is still in tension, because
the physical bending does not depend on the convention.

![Left: a slice with positive shear and positive moment in Shigley's convention, V up on the left face and down on the right face, turning it clockwise, and moments that sag it. Right: the slice between A and B on the diving board, where V = negative 1050 N acts down on the left face and up on the right face, turning it counterclockwise, and the moments hog it](figures/sol-p5-sign-convention.png)

For the design, the fulcrum section carries the largest moment, 1260 N·m for
a swimmer standing still, so that is where the board needs its depth and its
strength, and its top surface is where a crack would start. Lecture 5, on
Monday, September 14, turns this moment into a bending stress,
$\sigma = Mc/I$.

**Common errors:** starting $V$ at $+1050$ N (A's reaction acts down, which
is why Problem 2's sign matters); a moment diagram that does not return to
zero at C (usually a wrong arm or area); reporting the largest $|V|$ as
1750 N (that is the size of the *step* at B, not the shear on either side of
it); placing the largest moment at C, where the load is, instead of at the
support.

**Self-grading checklist (25 pts):**

| Item | Pts |
|---|---:|
| Full structured template present (all seven parts, including assumptions and sanity check) | 5 |
| $V$ jumps at A, B and C the right size, each drawn in the direction its load acts | 4 |
| $V$ values 1050 N on A to B and 700 N on B to C, each on the side of the axis your stated convention puts it on, closing to 0 at C | 4 |
| $M = 0$ at both ends (pin at A, free tip at C) | 2 |
| $M$ of largest magnitude, 1260 N·m at B, with the hogging sense readable from the diagram | 4 |
| Diagram consistency: $dM/dx$ slopes match $V$ segments | 3 |
| Part (c): top-in-tension conclusion tied to the sign of $M$ | 3 |

---

## Score summary

| Problem | Yours | Max |
|---|---:|---:|
| 1, Axial stress & factor of safety | | 10 |
| 2, FBD & reactions | | 20 |
| 3, Torsion | | 20 |
| 4, Mohr's circle | | 25 |
| 5, Shear, moment diagrams | | 25 |
| **Total** | | **100** |

That total is your initial score. Click **Take the Quiz**, answer the rows,
and upload your PDF. Corrections are optional: 70 earns back up to 70% of the
30 you missed, so up to 91.

## Sources and credits

- Problems 2 and 5: adapted from the diving-board example in the course
  everyday-examples guide
  (§1, §2); overhanging-beam problem type per R.C. Hibbeler, *Engineering
  Mechanics: Statics*, and Shigley [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94.
- Problem 3: adapted from the bicycle bottom-bracket spindle example in the
  everyday-examples guide (§8); torsion per Shigley, *Mechanical Engineering
  Design*, [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126.
- Problem 4: standard plane-stress problem in the style of Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102, and
  Beer & Johnston, *Mechanics of Materials*.
- Problem 1: original; material properties from Shigley [Table A-20](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]), p. 1074 (same
  reference data as the course exams). Part (d)'s case: National
  Transportation Safety Board, Highway Accident Report HAR-07/02.
- Figures: course-drawn with
  [`figures/make_figures.py`](figures/make_figures.py) and
  [`figures/make_p5_cut_figures.py`](figures/make_p5_cut_figures.py).

*This guide follows the course homework solution-guide template.*
