# Homework 5 key

For [Homework 5](homework-5.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding earn full credit. An indeterminate reaction that
comes out the same for any $E$ and $I$ is a good sign; one that depends on
them usually means a deflection formula was taken from the wrong case.

## Problem 1 (20 points)

**Answer:** above the bracket the post carries **8 kN in tension,
$\sigma = +13.8$ MPa**; below it, **4 kN in compression, $\sigma = -6.9$ MPa**.
The upper part is in tension: it is half as long, so twice as stiff, and
takes two thirds of the load.

**Assumptions.**

- Both ends fixed: "It is welded to a base plate at the bottom and to the beam
  at the top, so neither end can move", and "the floor and the beam do not
  deflect".
- Uniform elastic bar, axial load only: "A steel tube post, 50 mm outside
  diameter with a 4 mm wall", "Take $E = 207$ GPa", "the load is far too
  small to buckle the post", and "Treat the 12 kN as acting along the post's
  axis".

**Solution.**

1. Free body: the ceiling pulls up with $R_t$, the floor pushes up with $R_b$,
   and statics gives only $R_t + R_b = F$, the bracket's $F = 12$ kN. One
   compatibility condition is needed.
2. Compatibility: the bracket moves down by $\delta$. The upper part
   ($a = 0.8$ m) stretches by $\delta$ and the lower part ($b = 1.6$ m)
   shortens by $\delta$:
   $\dfrac{R_t\, a}{AE} = \dfrac{R_b\, b}{AE}$, so $R_t\, a = R_b\, b$.
3. Solving the two equations: $R_t = F b/(a + b) = (12)(1.6)/2.4 = 8$ kN and
   $R_b = F a/(a + b) = 4$ kN.
4. Area: $A = \dfrac{\pi}{4}(50^2 - 42^2) = 578.1\ \text{mm}^2$.
5. Stresses: above the bracket $\sigma = 8000/578.1 = +13.8$ MPa (tension), and
   below it $\sigma = -4000/578.1 = -6.9$ MPa (compression).

![Axial force along the post: plus 8 kN, tension, from the ceiling down to the bracket, and minus 4 kN, compression, from the bracket to the floor](figures/key5-p1-column.png)

*Axial force along the post. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

**Sanity check.** The bracket moves $8000(800)/[(578.1)(207\,000)] = 0.0535$ mm
computed from the upper part and $4000(1600)/[(578.1)(207\,000)] = 0.0535$ mm
from the lower part: the same, as compatibility requires. $E$ cancels from the
force split, so the answer holds for any material.

| Checklist | Points |
|---|---:|
| Free body with both reactions, and the count: one compatibility condition needed | 4 |
| Compatibility written: equal and opposite length changes | 5 |
| $R_t = 8$ kN, $R_b = 4$ kN | 4 |
| $A = 578$ mm² | 2 |
| $+13.8$ MPa above, $-6.9$ MPa below, and which is in tension | 3 |
| A sanity check | 2 |

## Problem 2 (25 points)

**Answer:** $n = 4.63$ against yielding. The critical section is **at the
pulley, on the fan side**, where the full 200 N m bending moment and the
80 N m torque act together; there $\sigma' = 79.9$ MPa.

**Assumptions.**

- Simple supports: "runs in bearings A and B, 400 mm apart, which act as
  simple supports".
- The torque path: "The fan is mounted on the end of the shaft beyond bearing
  B and takes a steady torque of 80 N m from it", so the shaft carries torque
  only between the pulley, where the belt puts it in, and the fan.
- Bending from the belt alone: "Neglect the weights of the pulley and the
  fan."
- Steady loads, ductile steel and the distortion-energy theory: "check the
  shaft against yielding as if the loads were steady", "The shaft steel has
  $S_y = 370$ MPa (supplied value)", and "Neglect stress concentrations
  throughout."

**Solution.**

1. Reactions: 1.0 kN at each bearing. Moment: a triangle, largest at the
   pulley, $M = F l/4 = (2000)(400)/4 = 200\,000$ N mm $= 200$ N m, and zero
   at the bearings and on the overhang.
2. Torque: 80 N m from the pulley to the fan, zero between bearing A and the
   pulley.
3. Critical section: just to the fan side of the pulley, where $M = 200$ N m
   and $T = 80$ N m. On the other side of the pulley the moment is the same
   but the torque is zero, and at bearing B the moment is zero.
4. Stresses at the surface:
   $\sigma = \dfrac{32 M}{\pi d^3} = \dfrac{32(200\,000)}{\pi(30)^3} = 75.5$ MPa and
   $\tau = \dfrac{16 T}{\pi d^3} = \dfrac{16(80\,000)}{\pi(30)^3} = 15.1$ MPa.
5. $\sigma' = \sqrt{\sigma^2 + 3\tau^2} = \sqrt{75.5^2 + 3(15.1)^2} = 79.9$ MPa,
   and $n = 370/79.9 = 4.63$.

![Bending moment along the shaft, a triangle peaking at 200 N m at the pulley, and torque, zero from bearing A to the pulley and 80 N m from the pulley to the fan, with the critical section just on the fan side of the pulley](figures/key5-p2-fan-shaft.png)

*Moment and torque along the shaft. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

**Sanity check.** Second way, from the principal stresses:
$\sigma_A = 78.4$ and $\sigma_B = -2.9$ MPa, and
$\sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2} = 79.9$ MPa. The torque adds
only 6 percent to $\sigma'$ here; bending dominates, as it usually does on a
belt-driven shaft.

| Checklist | Points |
|---|---:|
| Free body, moment diagram, and the torque carried only from pulley to fan | 6 |
| Critical section identified, with the reason | 4 |
| $\sigma = 75.5$ MPa, $\tau = 15.1$ MPa | 5 |
| $\sigma' = 79.9$ MPa | 5 |
| $n = 4.63$ | 3 |
| A sanity check | 2 |

## Problem 3 (25 points)

**Answer:** the middle bracket carries **75 N, 62.5 percent** of the 120 N of
clothes, and each end bracket 22.5 N. The largest bending moment falls from
18.0 to 4.50 N m, so the largest bending stress falls **by a factor of 4.0**,
from 29.3 to 7.33 MPa.

**Assumptions.**

- Simple end supports and a uniform load: "treat these end brackets as simple
  supports", and "Hanging clothes load it with $q = -0.1$ N/mm along its whole
  length."
- A rigid middle support in line with the ends: "a third bracket is screwed to
  the back wall at midspan, holding the rod up at the height of the end
  brackets".
- Uniform elastic tube: "a steel tube, 25 mm outside diameter with a 1.5 mm
  wall", "Take $E = 207$ GPa".

**Solution.**

1. $I = \dfrac{\pi}{64}(25^4 - 22^4) = 7676\ \text{mm}^4$, $c = 12.5$ mm. Total
   load $|q|\,l = (0.1)(1200) = 120$ N.
2. Before: $M_{\max} = |q|\,l^2/8 = (0.1)(1200)^2/8 = 18\,000$ N mm, so
   $\sigma = (18\,000)(12.5)/7676 = 29.3$ MPa.
3. With the middle bracket there are three unknown forces and two equations.
   Call the end brackets A and C and the middle bracket B. Remove bracket B:
   the rod sags at midspan by
   $\dfrac{5|q|\,l^4}{384EI}$ (1.70 mm). The bracket force $R_B$ pushes midspan
   up by $\dfrac{R_B\, l^3}{48EI}$. Compatibility, midspan does not move:
   $R_B = \dfrac{5|q|\,l^4/384}{l^3/48} = \dfrac{5}{8}|q|\,l = 75$ N.
4. End brackets: $R_A = R_C = (120 - 75)/2 = 22.5$ N.
5. Moments: over the middle bracket,
   $M = (22.5)(600) - (0.1)(600)^2/2 = -4500$ N mm $= -4.50$ N m; in each
   span the moment peaks where the shear is zero, $22.5/0.1 = 225$ mm from the
   end, at $+2.53$ N m. The largest is the $-4.50$ N m.
6. After: $\sigma = (4500)(12.5)/7676 = 7.33$ MPa; factor $18.0/4.50 = 4.0$.

![Bending moment along the rod with end brackets only, a parabola peaking at 18.0 N m at midspan, and with the middle bracket, peaking at plus 2.53 N m 225 mm from each end and minus 4.50 N m over the middle bracket](figures/key5-p3-closet-rod.png)

*Moment along the rod before and after the middle bracket. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

**Sanity check.** The forces add to the load, $22.5 + 75 + 22.5 = 120$ N, and
$E$ and $I$ cancel from $R$. Each half of the rod now behaves like a 600 mm
span built in at the middle bracket, so a factor near $2^2 = 4$ from halving
the span is what to expect.

| Checklist | Points |
|---|---:|
| Before: $M = 18.0$ N m, $\sigma = 29.3$ MPa | 4 |
| The count, and a compatibility condition at the middle bracket | 5 |
| $R_B = 75$ N, end brackets 22.5 N | 6 |
| $M = -4.50$ N m over the middle bracket identified as the largest | 5 |
| $\sigma = 7.33$ MPa, factor 4.0 | 3 |
| A sanity check | 2 |

## Problem 4 (30 points)

**Answer:** with the post, the largest bending stress is **3.87 MPa**, at the
trunk, 32 percent of the 12 MPa allowable: **within it**. Without the post the
joist is a cantilever with **15.5 MPa** at the trunk, 29 percent over the
allowable: **the post is needed**.

**Given.** Board $b = 38$ mm by $h = 140$ mm on edge; span $l = 1.6$ m; built
in at the trunk and simply supported on the post; $q = -1.5$ N/mm;
$E = 11$ GPa; allowable bending stress 12 MPa.

**Find.** The largest bending stress with the post and without it, against
12 MPa.

**Sketch.** The joist built in at the left, end A at the trunk, on a post at
the right, end B, with the uniform load, as in the problem's figure; the free
body with the trunk's force $R_A$ and moment $M_A$ and the post's force
$R_B$.

**Assumptions.**

- Built in at the trunk, simple at the post: "one end is bolted between steel
  plates fixed to the trunk, so treat it as built in, and the other end rests
  on a post, a simple support that does not settle".
- Uniform load: "load the joist with $q = -1.5$ N/mm along its length".
- Uniform elastic beam: "a Douglas-fir board, 38 mm wide and 140 mm deep, set
  on edge" and "Take $E = 11$ GPa".

**Equations.** Released at the post, the cantilever's tip under the uniform
load and under the post force $R_B$ ([Table A-9, p. 1047][TA-9]),
compatibility at the post, and the bending stress:

$$
\frac{|q|\, l^4}{8EI} = \frac{R_B\, l^3}{3EI}
$$

$$
\sigma = \frac{M c}{I}
$$

$$
I = \frac{b h^3}{12}
$$

**Solve.**

1. Compatibility: $R_B = \dfrac{3}{8}|q|\,l = \dfrac{3}{8}(1.5)(1600) = 900$ N at
   the post.
2. Statics: the trunk carries $R_A = (1.5)(1600) - 900 = 1500$ N and a moment
   $M_A = R_B\, l - |q|\,l^2/2 = (900)(1600) - (1.5)(1600)^2/2 = -480\,000$ N mm
   $= -480$ N m.
3. In the span the moment peaks where the shear is zero, $900/1.5 = 600$ mm
   from the post: $M = (900)(600) - (1.5)(600)^2/2 = +270$ N m, smaller than
   the 480 N m at the trunk.
4. $I = (38)(140)^3/12 = 8\,689\,333\ \text{mm}^4$, $c = 70$ mm, so at the trunk
   $\sigma = (480\,000)(70)/8\,689\,333 = 3.87$ MPa $\le 12$ MPa.
5. Without the post: $M = |q|\,l^2/2 = (1.5)(1600)^2/2 = 1\,920\,000$ N mm, so
   $\sigma = (1\,920\,000)(70)/8\,689\,333 = 15.5$ MPa $> 12$ MPa.

![Shear and moment diagrams of the propped joist: shear falls from 1500 N at the trunk to minus 900 N at the post, crossing zero 600 mm from the post; moment is minus 480 N m at the trunk and peaks at plus 270 N m 600 mm from the post](figures/key5-p4-joist.png)

*Shear and moment diagrams with the post. Drawn by
[make_hw5_figures.py](figures/make_hw5_figures.py).*

**Sanity check.** The reactions add to the load, $1500 + 900 = 2400$ N, and
$E$ cancels from $R$. The post cuts the largest moment by a factor of 4. It
also cuts the deflection far more: the cantilever's tip would drop
$|q|\, l^4/(8EI) = 12.9$ mm, while the propped joist sags at most 0.56 mm,
674 mm from the post.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Free body and the count: one compatibility condition | 4 |
| $R_B = 900$ N by compatibility, trunk 1500 N and $-480$ N m | 7 |
| Largest moment identified at the trunk, span moment 270 N m | 4 |
| $\sigma = 3.87$ MPa, within the allowable | 4 |
| Without the post: 15.5 MPa, over the allowable | 4 |
| A sanity check | 2 |

<!-- shigley-links -->
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
