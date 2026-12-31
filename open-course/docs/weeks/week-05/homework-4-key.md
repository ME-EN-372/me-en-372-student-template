# Homework 4 key

For [Homework 4](homework-4.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding earn full credit; a factor of 1000 usually points to
a modulus left in GPa against lengths in mm, and a factor near 16 or 8 to the
wrong Table A-9 case.

## Problem 1 (25 points)

**Answer:** laid flat, $\sigma = 11.9$ MPa, just inside the 12 MPa allowable,
so the plank is strong enough. It sags 18.9 mm against a limit of 5.56 mm, so
it is **not stiff enough**: 3.4 times the limit. On edge, the stress drops by
a factor of 3.68 (to 3.22 MPa) and the sag by 13.6 (to 1.39 mm). Stress
depends on $b h^2$ and sag on $b h^3$, so turning the deep dimension upright
helps the sag by one more factor of $140/38$.

**Assumptions.**

- Simple supports and a point load: "laid flat on the banks (treat the ends as
  simple supports). An 800 N hiker stops at midspan."
- No self-weight: "The plank's own weight is neglected."
- Linear elastic, with the given properties: "take $E = 11$ GPa along the grain
  and an allowable bending stress of 12 MPa (supplied values)".

**Solution.**

1. $R_A = R_B = 400$ N, and the largest moment is at midspan:
   $M = \dfrac{F l}{4} = \dfrac{(800)(2000)}{4} = 400\,000\ \text{N mm} = 400\ \text{N m}$.
2. Flat: $I = \dfrac{b h^3}{12} = \dfrac{(140)(38)^3}{12} = 640\,173\ \text{mm}^4$ and
   $c = 19$ mm.
3. $\sigma = \dfrac{M c}{I} = \dfrac{(400\,000)(19)}{640\,173} = 11.9\ \text{MPa} \le 12\ \text{MPa}$:
   strong enough.
4. $|y| = \dfrac{F l^3}{48EI} = \dfrac{(800)(2000)^3}{48(11\,000)(640\,173)} = 18.9\ \text{mm}$,
   against $l/360 = 5.56$ mm: not stiff enough, by a factor of 3.4.
5. On edge: $I = \dfrac{(38)(140)^3}{12} = 8\,689\,333\ \text{mm}^4$ and $c = 70$ mm,
   so $\sigma = 3.22$ MPa and $|y| = 1.39$ mm.
6. Factors: for a rectangle $\sigma = 6M/(bh^2)$ and $|y| \propto 1/(bh^3)$,
   so turning the plank on edge divides the stress by $140/38 = 3.68$ and
   the sag by $(140/38)^2 = 13.6$: the depth counts once more in the sag.

![Loading, shear and moment diagrams of the plank: 400 N reactions, shear of +400 and -400 N, and a triangular moment diagram peaking at 400 N m at midspan](figures/key-p1-plank-vm.png)

*Loading, shear and moment diagrams. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

**Sanity check.** The second formula for a rectangle,
$\sigma = 6M/(bh^2) = 6(400\,000)/[(140)(38)^2] = 11.9$ MPa, agrees. Real
footbridges set two or more beams on edge as stringers and lay planks across
them, for exactly this reason.

| Checklist | Points |
|---|---:|
| Sketch with the reactions and the 800 N load | 3 |
| $M = 400$ N m at midspan | 4 |
| $\sigma = 11.9$ MPa flat, and the verdict, strong enough | 5 |
| Sag 18.9 mm against 5.56 mm, and the verdict, not stiff enough | 6 |
| On edge: factors 3.68 and 13.6 (or the two values) | 4 |
| Why they differ: $bh^2$ against $bh^3$ | 3 |

## Problem 2 (30 points)

**Answer:** the top of a 75 mm bar moves out **4.66 mm**, more than the 3 mm
the lid can follow, so the lid does not seal. The **90 mm bar** (2.70 mm) is
the shallowest that works; the 80 mm bar moves 3.84 mm.

**Assumptions.**

- A cantilever: "Treat each bar as a cantilever fixed at the floor; the thin
  wall plate adds nothing to its stiffness."
- The load on one bar: "Each bar carries the water pressure on a 500 mm wide
  strip of wall", and "full of water (density 1000 kg/m³)", so the pressure
  grows linearly from zero at the surface to the density times $gH$ at the
  floor.
- The method: no case in [Table A-9, p. 1047][TA-9] has a load that grows
  linearly with depth, so the deflection comes from integration.

**Solution.** Take $x$ up from the floor and $y$ outward, the way the water
pushes.

1. Load per unit height on one bar, the pressure at depth $H - x$ times the
   spacing $s = 0.5$ m: $q(x) = q_0 (1 - x/H)$, with $q_0$ the density times
   $g s H$: $q_0 = (1000)(9.81)(0.5)(1.2) = 5886\ \text{N/m} = 5.886\ \text{N/mm}$.
2. Moment at height $x$, from the part of the bar above the cut (load
   $q_0 (H - x)^2/(2H)$ acting $(H - x)/3$ above the cut):
   $M(x) = \dfrac{q_0 (H - x)^3}{6H}$, bending the bar outward.
3. Integrate $EI\,y'' = M$ with $\theta = 0$ at the floor:
   $EI\,\theta = \dfrac{q_0}{24H}\left[H^4 - (H - x)^4\right]$.
4. Integrate again with $y = 0$ at the floor:
   $EI\,y = \dfrac{q_0}{24H}\left[H^4 x - \dfrac{H^5 - (H - x)^5}{5}\right]$.
5. At the top, $x = H$: $EI\,y = \dfrac{q_0 H^4}{30}$. With
   $I = \dfrac{(12)(75)^3}{12} = 421\,875\ \text{mm}^4$:
   $y_{\text{top}} = \dfrac{(5.886)(1200)^4}{30(207\,000)(421\,875)} = 4.66\ \text{mm} > 3\ \text{mm}$.
6. $y \propto 1/I \propto 1/(\text{depth})^3$: the 80 mm bar gives 3.84 mm
   (too much), the 90 mm bar 2.70 mm (inside the limit). **Choose 90 mm.**

![Three panels along the height of the bar: the load falling linearly from 5.886 N/mm at the floor to zero at the top, the moment falling from 1413 N m at the floor, and the deflection rising to 4.66 mm at the top](figures/key-p2-stiffener.png)

*Load, moment and deflection along the 75 mm bar. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

**Sanity check.** The same total force, $q_0 H/2 = 3532$ N, spread uniformly
would deflect the top $(q_0/2)H^4/(8EI) = 8.74$ mm. The water pushes hardest
near the floor, where the bar is held, so the true 4.66 mm must be smaller;
it is. At the top the moment and the shear are zero, as they must be at a free
end.

| Checklist | Points |
|---|---:|
| Sketch with the triangular load, largest at the floor | 4 |
| $q_0 = 5.886$ N/mm | 4 |
| $M(x) = q_0 (H - x)^3/(6H)$ | 5 |
| Both integrations, with $\theta = 0$ and $y = 0$ at the floor | 6 |
| $y_{\text{top}} = 4.66$ mm, and the verdict, does not seal | 5 |
| 90 mm chosen, with 80 mm shown to fail | 4 |
| A sanity check | 2 |

## Problem 3 (15 points)

**Answer:** the bar has already dropped **0.354 mm** at midspan, which is
$5/16$ of the 1.132 mm tip deflection. That is 0.212 mm higher than half the
tip deflection, 0.566 mm.

**Assumptions.**

- A cantilever with a tip force: "cantilevered 400 mm from its wall plate ...
  A 180 N plant hangs from the tip."
- Linear elastic with the given modulus: "with $E = 207$ GPa".

**Solution.**

1. $I = \dfrac{b h^3}{12} = \dfrac{(6)(32)^3}{12} = 16\,384\ \text{mm}^4$.
2. The cantilever, end-force case of Table A-9 gives the whole curve, with $x$
   from the wall: $y(x) = -\dfrac{F x^2 (3l - x)}{6EI}$.
3. Tip: $y(l) = -\dfrac{F l^3}{3EI} = -\dfrac{(180)(400)^3}{3(207\,000)(16\,384)} = -1.132\ \text{mm}$.
4. Midspan: $y(200) = -\dfrac{(180)(200)^2(1200 - 200)}{6(207\,000)(16\,384)} = -0.354\ \text{mm}$.
5. Ratio: $y(l/2)/y(l) = 5/16 = 0.3125$; half the tip deflection is 0.566 mm.

![Deflection curve of the bracket from zero at the wall to -1.132 mm at the tip, with a dashed straight line to the tip; at 200 mm the curve is at -0.354 mm and the line at -0.566 mm](figures/key-p3-bracket-curve.png)

*The deflection curve against a straight-line guess. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

**Sanity check.** The moment is largest at the wall and zero at the tip, so
the bar curves most near the wall and is nearly straight near the tip: the
curve lies above the straight line, and less than half the drop happens in the
first half.

| Checklist | Points |
|---|---:|
| Sketch with the tip force and the hook | 2 |
| $I = 16\,384$ mm⁴ | 3 |
| The curve $y(x)$ with $x$ from the wall | 4 |
| $y = -0.354$ mm at midspan | 4 |
| $5/16$ of the tip value, and why it is less than half | 2 |

## Problem 4 (30 points)

**Answer:** the thinnest board that meets the limit is **19 mm** (the limit is
met at 18.45 mm). The 18 mm board sags 2.69 mm against 2.50 mm, 7.6 percent
too much, so **it would not do**.

**Given.** Simple supports $l = 900$ mm apart; section width $b = 250$ mm,
thickness $h$ to be chosen; $E = 9$ GPa; 22 kg of books spread evenly; a 6 kg
speaker at midspan; sag limit $l/360$.

**Find.** The thinnest whole-millimeter $h$ with $|y_{\text{mid}}| \le l/360$,
and whether $h = 18$ mm passes.

**Sketch.** The shelf on a pin and a roller, the uniform load over the whole
span and the speaker's force at midspan, as in the problem's figure.

**Assumptions.**

- Simple supports: "spans 900 mm between two brackets (treat them as simple
  supports)".
- A uniform load and a point load: "22 kg of books spread evenly along its
  length and a 6 kg speaker at midspan".
- No self-weight: "neglect the shelf's own weight".
- Linear elastic, so the two cases add: "Take $E = 9$ GPa along the grain";
  the sag found below is 0.3 percent of the span, small enough for
  superposition.

**Equations.** Simple supports, uniform load and center force
([Table A-9, p. 1047][TA-9]), superposed ([§4-5, p. 187][S4-5]):

$$
y_{\text{mid}} = \frac{5 q l^4}{384 E I} - \frac{F l^3}{48 E I}
$$

$$
I = \frac{b h^3}{12}
$$

**Solve.**

1. Loads: $q = -\dfrac{(22)(9.81)}{900} = -0.2398\ \text{N/mm}$ and
   $F = (6)(9.81) = 58.86$ N.
2. Limit: $l/360 = 2.50$ mm.
3. Setting $|y_{\text{mid}}| = 2.50$ mm with $I = bh^3/12$:
   $h^3 = \dfrac{12}{b E\, y_{\text{allow}}}\left(\dfrac{5 |q| l^4}{384} + \dfrac{F l^3}{48}\right) = \dfrac{12\,(2.0486 \times 10^9 + 0.8939 \times 10^9)}{(250)(9000)(2.50)} = 6277\ \text{mm}^3$,
   so $h = 18.45$ mm. **Round up to 19 mm**, which sags 2.29 mm.
4. The 18 mm board: $I = (250)(18)^3/12 = 121\,500\ \text{mm}^4$, so
   $|y_{\text{mid}}| = 1.87 + 0.82 = 2.69\ \text{mm} > 2.50\ \text{mm}$: it does not
   pass.

![Midspan sag against shelf thickness from 15 to 24 mm, falling as one over h cubed, crossing the 2.5 mm limit near 18.5 mm, with the 18 mm board at 2.69 mm and the 19 mm board at 2.29 mm](figures/key-p4-bookshelf.png)

*Sag against thickness, with the limit. Drawn by
[make_hw4_figures.py](figures/make_hw4_figures.py).*

**Sanity check.** Strength, a second way: the largest moment is
$|q| l^2/8 + F l/4 = 37.5$ N m, so $\sigma = 6M/(bh^2) = 2.49$ MPa in the 19 mm
board, a small stress for pine. Stiffness sets this shelf's thickness. The
books cause 70 percent of the sag, so they are the load to get right.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| Sketch with both loads and the supports | 3 |
| $q = -0.2398$ N/mm and $F = 58.86$ N | 4 |
| $y_{\text{mid}}$ written in symbols as a function of $h$, by superposition | 6 |
| $h = 18.45$ mm, rounded up to 19 mm | 6 |
| 18 mm board: 2.69 mm, does not pass | 4 |
| A sanity check | 2 |

<!-- shigley-links -->
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
