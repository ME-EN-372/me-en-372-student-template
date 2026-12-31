# Homework 2 key

For [Homework 2](homework-2.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (255.8 against 256 MPa) earn full credit. A factor
of 8 usually points to a radius used for a diameter in $\pi d^3/32$, a factor
near 4 for Problem 2's solid bar to its width and depth swapped in $bh^2/6$,
and a factor of 1000 to a unit left in mm.

## Problem 1 (20 points)

**Answer:** $\sigma = 255.8$ MPa and $n = 2.03$, so the bar does not take a
permanent bend. It can be racked hard with up to **135.5 kg of plates per
side** at $n = 1.5$. The stress is the same at every section between the
hooks, in tension on the top face and in compression on the bottom face.

**Assumptions.**

- Symmetric load, so each hook carries one side: "the weight of the plates on
  each side acts 0.20 m outside the nearer hook" and "100 kg of plates on each
  side".
- The design force: "Racking it hard can momentarily double the force on the
  bar, so design for twice the static weight."
- No self-weight: "Leave out the weight of the bar itself."
- A permanent bend starts when the outer fiber yields, and the factor of
  safety is $n = S_y/\sigma$ ([§1-11, p. 15][S1-11]): "a factor of safety of
  1.5 against a permanent bend" and "its maker gives the steel's yield
  strength as 520 MPa".

**Solution.**

1. Design force on each end: $F = 2(100\ \text{kg})(9.81\ \text{m/s}^2) = 1962\ \text{N}$.
   By symmetry each hook pushes up with 1962 N.
2. Between the hooks $V = 0$ and the moment is constant:
   $M = -(1962\ \text{N})(200\ \text{mm}) = -392\,400\ \text{N mm}$. It is
   negative (hogging), so the top face is in tension. Outside the hooks $|M|$
   falls to zero at the plates.
3. $Z = \dfrac{\pi d^3}{32} = \dfrac{\pi (25\ \text{mm})^3}{32} = 1534\ \text{mm}^3$
4. $\sigma = \dfrac{|M|}{Z} = \dfrac{392\,400\ \text{N mm}}{1534\ \text{mm}^3} = 255.8\ \text{MPa}$
5. $n = \dfrac{S_y}{\sigma} = \dfrac{520}{255.8} = 2.03$, above 1: **no
   permanent bend**.
6. At $n = 1.5$: $|M|_{\text{allow}} = \dfrac{S_y Z}{n} = \dfrac{(520)(1534)}{1.5} = 531\,800\ \text{N mm}$,
   so $F = 531\,800/200 = 2659$ N racked hard. That is twice the static
   weight, so the plate mass is $m = 2659/(2 \times 9.81) = 135.5$ kg per
   side.
7. The moment, and so the stress, is the same at every section between the
   hooks: the bar bends into an even arc, and its top face (tension) and
   bottom face (compression) are equally critical, since the steel yields at
   the same stress either way.

![Loading, shear and moment diagrams of the barbell: 1962 N down at each end, 1962 N up at each hook, the shear zero between the hooks, and the moment constant at -392.4 N m between the hooks](figures/key-p1-vm.png)

*Loading, shear and moment diagrams for the barbell racked hard. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

**Sanity check.** A second way to the stress: $I = \pi d^4/64 = 19\,175$
mm⁴ and $c = 12.5$ mm give $\sigma = Mc/I = (392\,400)(12.5)/19\,175 = 255.8$
MPa, the same. The stress is linear in the load, so the plate mass
at $n = 1.5$ is $100 \times 2.033/1.5 = 135.5$ kg, the same number.

| Checklist | Points |
|---|---:|
| Free-body diagram with the load at each end and a reaction at each hook | 4 |
| $M = 392.4$ N m, constant between the hooks, hogging | 4 |
| $Z = \pi d^3/32$ in symbols, then $\sigma = 255.8$ MPa | 4 |
| $n = 2.03$ and the verdict, no permanent bend | 3 |
| 135.5 kg of plates per side at $n = 1.5$ | 3 |
| Every section between the hooks; top face in tension, bottom in compression | 2 |

## Problem 2 (25 points)

**Answer:** **The tube.** It carries the parked tent at $\sigma = 88.1$ MPa,
$n = 2.44$. The solid bar of the same mass would reach 621.8 MPa and yield
($n = 0.346$).

**Assumptions.**

- Equal clamp forces: "shared equally by the two crossbars" and "On each
  crossbar it is held by two clamps, 200 mm and 650 mm from the left rack
  foot, which share its weight equally", so each clamp carries a quarter of
  the weight.
- Static load: "the car is parked, so treat the load as static."
- Simple supports: "The feet are 1000 mm apart and act as simple supports."
- The depth in $bh^2/6$ is vertical: "The load is vertical, so the bars bend
  about their horizontal axis."
- No self-weight: "Neglect the bar's own weight."
- Yield governs: "The alloy's yield strength is 215 MPa", with
  $n = S_y/\sigma$.

**Solution.**

1. Each clamp: $F = \dfrac{(300\ \text{kg})(9.81\ \text{m/s}^2)}{4} = 735.75\ \text{N}$,
   at 200 mm and 650 mm from the left foot.
2. Reactions, from moments about each foot:
   $R_L = \dfrac{F(800 + 350)}{1000} = 846.11\ \text{N}$ and
   $R_R = 2F - R_L = 625.39\ \text{N}$.
3. $V = 846.11$ N from the left foot to the first clamp,
   $846.11 - 735.75 = 110.36$ N between the clamps, and $-625.39$ N from the
   second clamp to the right foot. $V$ changes sign at the second clamp, so
   $M$ is largest there:
   $M = R_R(350\ \text{mm}) = (625.39\ \text{N})(350\ \text{mm}) = 218\,886\ \text{N mm}$,
   bottom face in tension. Under the first clamp
   $M = R_L(200\ \text{mm}) = 169\,222\ \text{N mm}$, smaller.
4. Same mass: solid $A = 33 \times 8 = 264\ \text{mm}^2$; tube
   $A = 40 \times 30 - 36 \times 26 = 264\ \text{mm}^2$.
5. Solid bar, $h = 8$ mm: $Z = \dfrac{bh^2}{6} = \dfrac{33(8)^2}{6} = 352\ \text{mm}^3$,
   $\sigma = \dfrac{218\,886}{352} = 621.8\ \text{MPa}$ and
   $n = 215/621.8 = 0.346$: **it yields**.
6. Tube: $I = \dfrac{40(30)^3 - 36(26)^3}{12} = 37\,272\ \text{mm}^4$,
   $c = 15$ mm, $Z = 37\,272/15 = 2485\ \text{mm}^3$,
   $\sigma = \dfrac{218\,886}{2485} = 88.1\ \text{MPa}$ and
   $n = 215/88.1 = 2.44$.
7. The tube puts its material far from the neutral axis, so its $Z$ is
   $2485/352 = 7.06$ times the solid bar's for the same mass. Choose the
   tube.

![Bending stress through the depth of the two sections at the same moment, drawn to the same stress scale: 621.8 MPa at the faces of the 8 mm deep solid bar and 88.1 MPa at the faces of the 30 mm deep tube](figures/key-p2-stress.png)

*Bending stress through the depth of each section under the second clamp.
Drawn by [make_hw2_figures.py](figures/make_hw2_figures.py).*

**Sanity check.** A second way to the tube's $I$, treating the walls as thin:
$2(40 \times 2)(14)^2 + 2(2)(26)^3/12 = 37\,220\ \text{mm}^4$, within 0.2
percent of 37 272. The stress ratio $621.8/88.1 = 7.06$ equals the ratio of
the section moduli, as it must for the same moment. The reactions add to
$846.11 + 625.39 = 1471.5$ N, half the weight. The shear stress in the
tube's walls is at most about
$V/A_{\text{web}} = 846.11/(2 \times 2 \times 26) = 8.1$ MPa, small beside
the bending stress.

| Checklist | Points |
|---|---:|
| Sketch with the clamp loads, the supports and both sections | 4 |
| $R_L = 846.1$ N, $R_R = 625.4$ N, and $M = 218.9$ N m under the second clamp | 5 |
| Solid bar: $Z = 352$ mm³, $\sigma = 621.8$ MPa, $n = 0.346$, yields | 5 |
| Tube: $I = 37\,272$ mm⁴, $Z = 2485$ mm³, $\sigma = 88.1$ MPa | 6 |
| The tube chosen, $n = 2.44$, with the reason (same mass, larger $Z$) | 5 |

## Problem 3 (25 points)

**Answer:** The bed is adequate. Bending reaches 99.9 MPa, 0.67 of its
allowable, and shear reaches 33.2 MPa, 0.37 of its allowable. **Bending
governs**, with the critical points on the top face (compression) and the
bottom face (tension) at mid-span.

**Assumptions.**

- One section of two channels: "the part rests across both, so they share the
  force equally", so $I$ is twice one channel's and $b$ at the neutral axis
  is both webs.
- A central point load on simple supports: "pushes down on a part resting at
  the middle of its bed" and "each pin acts as a simple support".
- Rectangles, no self-weight: "Treat each channel as three rectangles (leave
  out the corner radii), and neglect the bed's own weight."
- Stresses compare directly with the allowables: "both values already include
  the maker's margin."

**Solution.**

1. Each pin pushes up with 50 kN, so $V = 50$ kN in each half of the span.
   With $F = 100$ kN the press force and $l = 600$ mm the span between the
   pins,
   $M_{\max} = \dfrac{Fl}{4} = \dfrac{(100\,000\ \text{N})(600\ \text{mm})}{4} = 15.0 \times 10^6\ \text{N mm}$
   at mid-span.
2. One channel: $I = \dfrac{50(150)^3 - 44(132)^3}{12} = 5.629 \times 10^6\ \text{mm}^4$;
   the pair: $I = 11.26 \times 10^6\ \text{mm}^4$.
3. Bending, at the top and bottom faces at mid-span:
   $\sigma = \dfrac{Mc}{I} = \dfrac{(15.0 \times 10^6)(75)}{11.26 \times 10^6} = 99.9\ \text{MPa}$,
   which is $99.9/150 = 0.67$ of the allowable.
4. $Q$ at the neutral axis, for the half of the section above it: each
   channel's flange gives $(50 \times 9)(70.5) = 31\,725\ \text{mm}^3$ and the
   upper half of its web $(6 \times 66)(33) = 13\,068\ \text{mm}^3$, so for
   the pair $Q = 2(44\,793) = 89\,586\ \text{mm}^3$, with $b = 2(6) = 12$ mm.
5. Shear, at the neutral axis in both webs, all along each half of the span:
   $\tau_{\max} = \dfrac{VQ}{Ib} = \dfrac{(50\,000)(89\,586)}{(11.26 \times 10^6)(12)} = 33.2\ \text{MPa}$,
   which is $33.2/90 = 0.37$ of the allowable.
6. Both are below 1: **adequate, and bending governs**.

![Cross section of the two channels with the bending stress through the depth, 99.9 MPa at the faces, and the transverse shear stress, small in the flanges, jumping at the webs and largest at the neutral axis at 33.2 MPa](figures/key-p3-section.png)

*The pair of channels: bending stress at mid-span and shear stress in either
half of the span. Drawn by [make_hw2_figures.py](figures/make_hw2_figures.py).*

**Sanity check.** A second way to $I$, by the parallel-axis theorem:
$2\left[\dfrac{50(9)^3}{12} + 450(70.5)^2\right] + \dfrac{6(132)^3}{12} = 5.629 \times 10^6\ \text{mm}^4$
for one channel, the same. The average over the webs,
$V/A_{\text{web}} = 50\,000/(2 \times 6 \times 132) = 31.6$ MPa, is within
5 percent of $\tau_{\max}$: the webs carry nearly all the shear. For a solid
rectangle of the same depth the ratio $\tau_{\max}/\sigma_{\max}$ would be
$h/(2l) = 0.125$, with $l$ the span; the thin webs raise it here to
$33.2/99.9 = 0.33$.

| Checklist | Points |
|---|---:|
| Free-body diagram, with $V = 50$ kN and $M = 15.0$ kN m at mid-span | 5 |
| $I = 11.26 \times 10^6$ mm⁴ for the pair | 5 |
| $\sigma = 99.9$ MPa at the faces at mid-span, 0.67 of the allowable | 5 |
| $Q = 89\,586$ mm³, $b = 12$ mm and $\tau_{\max} = 33.2$ MPa at the neutral axis | 6 |
| Adequate, bending governs, critical points named | 4 |

## Problem 4 (30 points)

**Answer:** Yes. With the plate, the bottom face at mid-span reaches
119.4 MPa when the hoist is at mid-span, so $n = 2.09 \ge 2$; the bare beam
would reach 135.5 MPa, $n = 1.85$. Near the supports the bolt pairs must be
**no more than 253 mm apart**; use 250 mm.

**Given.** I-beam 200 mm deep, flanges 100 by 8.5 mm, web 5.6 mm; plate 120
by 10 mm on top of the top flange; simple supports 4.0 m apart; a 25 kN point
load anywhere on the span; $S_y = 250$ MPa and a required $n = 2$; bolt pairs
at spacing $s$, each bolt allowed 10 kN.

**Find.** The largest bending stress and the factor of safety with the plate,
and the largest bolt spacing near the supports.

**Sketch.**

![Two load cases on the 4.0 m beam. With the hoist at mid-span the moment diagram is a triangle peaking at 25 kN m. With the hoist 0.25 m from the left support the shear force between them is 23.4 kN; dashed lines show the largest shear force at each point as the hoist travels, 25 kN at the supports and 12.5 kN at mid-span](figures/key-p4-cases.png)

*The two hoist positions that matter: at mid-span for the moment, next to a
support for the shear force. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

**Assumptions.**

- A moving point load: "the hoist travels the full length of the beam" and
  "Treat the hoist's load on the beam as a single point load."
- Simple supports: "spanning 4.0 m between two simple supports".
- Rectangles, no holes: "treat it as three rectangles" and "Leave the bolt
  holes out of the section properties."
- No sideways buckling: "The top flange is braced sideways along its length,
  so the beam cannot buckle sideways."
- No self-weight: "Neglect the weight of the beam and of the plate".
- A static load of 25 kN in all: "Treat the 25 kN, which again covers the
  hoist, trolley and load together, as a static load."
- Beam bending only: "leave out the local bending of the bottom flange under
  the trolley's wheels".
- Beam and plate bend as one section: "bolting a steel plate ... along the
  full length of the beam, with pairs of bolts"; step 10 sets the spacing
  that makes this true.
- The bolt allowance needs no further factor: "that value already includes the
  shop's margin."

**Equations.** $\sigma = \dfrac{Mc}{I}$ and $n = \dfrac{S_y}{\sigma}$;
$\bar{y} = \dfrac{\sum A_i y_i}{\sum A_i}$ and
$I = \sum\left(I_i + A_i\,\Delta y_i^2\right)$; $M_{\max} = \dfrac{Wl}{4}$ for a
point load $W$ at mid-span of a simple span $l$ long, here $W = 25$ kN and
$l = 4.0$ m; $f = \dfrac{VQ}{I}$ for the force per
unit length on the joint ([§3-10, p. 114][S3-10]; [§3-11, p. 118][S3-11]).

**Solve.**

1. Bare beam: $A_b = 2(100)(8.5) + 5.6(183) = 2724.8\ \text{mm}^2$ and
   $I_b = \dfrac{100(200)^3 - 94.4(183)^3}{12} = 18.456 \times 10^6\ \text{mm}^4$.
2. Neutral axis with the plate, measured up from the beam's bottom face (the
   plate's centroid is at 205 mm):
   $\bar{y} = \dfrac{2724.8(100) + 1200(205)}{2724.8 + 1200} = 132.1\ \text{mm}$.
3. $I_c = 18.456 \times 10^6 + 2724.8(32.1)^2 + \dfrac{120(10)^3}{12} + 1200(72.9)^2 = 27.65 \times 10^6\ \text{mm}^4$,
   with $c = 132.1$ mm to the bottom face and $210 - 132.1 = 77.9$ mm to the
   top of the plate.
4. The moment is largest with the hoist at mid-span:
   $M = \dfrac{Wl}{4} = \dfrac{(25\,000\ \text{N})(4000\ \text{mm})}{4} = 25.0 \times 10^6\ \text{N mm}$.
5. Bottom face: $\sigma = \dfrac{(25.0 \times 10^6)(132.1)}{27.65 \times 10^6} = 119.4\ \text{MPa}$
   in tension. Top of the plate:
   $\sigma = \dfrac{(25.0 \times 10^6)(77.9)}{27.65 \times 10^6} = 70.4\ \text{MPa}$
   in compression.
6. $n = 250/119.4 = 2.09 \ge 2$: **the reinforced beam carries 25 kN**. The
   critical point is the bottom face of the bottom flange at mid-span.
7. Without the plate:
   $\sigma = \dfrac{(25.0 \times 10^6)(100)}{18.456 \times 10^6} = 135.5\ \text{MPa}$
   and $n = 1.85$, so the plate is needed.
8. With the hoist a distance $a$ from a support, the shear force between the
   two is $W(1 - a/l)$, with $l$ the span, which grows to $V = 25$ kN as the
   hoist reaches the support. Near the supports the joint must carry that.
9. The joint holds the plate, so $Q$ is the plate's first moment about the
   neutral axis: $Q = (1200\ \text{mm}^2)(72.9\ \text{mm}) = 87.5 \times 10^3\ \text{mm}^3$.
10. $f = \dfrac{VQ}{I_c} = \dfrac{(25\,000)(87.5 \times 10^3)}{27.65 \times 10^6} = 79.1\ \text{N/mm}$.
    A pair of bolts carries $2(10\ \text{kN}) = 20$ kN, so
    $s = 20\,000/79.1 = 253$ mm; use 250 mm.

![The reinforced section with the neutral axis 132.1 mm above the bottom face, the plate shaded as the area beyond the bolted joint, and the bending stress through the depth from 119.4 MPa tension at the bottom to 70.4 MPa compression at the top of the plate](figures/key-p4-section.png)

*The reinforced section at mid-span. Drawn by
[make_hw2_figures.py](figures/make_hw2_figures.py).*

**Sanity check.** A second way to the bolt force: with the hoist at mid-span,
the plate's average stress at mid-span is
$(25.0 \times 10^6)(72.9)/(27.65 \times 10^6) = 65.9$ MPa, a force of
$65.9 \times 1200 = 79.1$ kN that the bolts between a support and mid-span
must pass into the plate. There $V = 12.5$ kN, half of step 10's, so the
joint carries half of 79.1 N/mm over 2000 mm:
$(79.1/2)(2000) = 79.1$ kN, the same. The
plate adds 44 percent to the area but only 13 percent to the allowable load:
on top of the beam it pulls the neutral axis toward itself and helps the far
face, which governs, the least.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| $A_b$ and $\bar{y} = 132.1$ mm | 4 |
| $I_c = 27.65 \times 10^6$ mm⁴ by the parallel-axis theorem | 5 |
| $M = 25.0$ kN m with the hoist at mid-span | 3 |
| $\sigma = 119.4$ MPa at the bottom face, $n = 2.09$, the verdict | 5 |
| $V = 25$ kN with the hoist next to a support | 2 |
| $Q$ of the plate and $f = 79.1$ N/mm | 4 |
| $s = 253$ mm (250 mm used) | 2 |

<!-- shigley-links -->
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
