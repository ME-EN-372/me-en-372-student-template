# Homework 11 key

For [Homework 11](homework-11.md). Grade your work against the checklist under
each problem, as the [syllabus](../../course/syllabus.md) describes. Each
assumption below quotes the sentence of the problem that allows it. Small
differences from rounding (3.53 against 3.52) earn full credit; a factor of
1000 points to newtons mixed with kilonewtons, and a factor of 2 in
$\sigma_a$ to the 2 left out of $CP/(2A_t)$.

## Problem 1 (30 points)

**Answer:** yes, the hanger meets the rule: $n_0 = 3.53 \ge 3$. The joint
would open at $P_0 = 35.3$ kN per bolt, a hoist load of 70.6 kN. At the rated
load each bolt's tension rises by $CP = 1.99$ kN, from 28.3 kN to 30.3 kN,
or 7.0 percent.

**Assumptions.**

- Load per bolt: "The hoist hangs centered between the bolts, so they share
  its load equally; neglect prying and the weight of the plate." So
  $P = 20/2 = 10.0$ kN, pure tension.
- One material, standard washer faces: "Take $E = 207$ GPa for the bolts, the
  flange and the plate, and washer faces $1.5d$ across under the heads and
  the nuts." The one-material formula for $k_m$ applies
  ([§8-5, p. 451][S8-5]).
- Grip: "bolted under the 12 mm bottom flange of a steel beam" and "a steel
  hanger plate 16 mm thick", so $l = 28$ mm.
- Preload: "so the bolts are preloaded to $0.75F_p$."
- The criterion: "a bolted joint must not open below three times the rated
  load", so the requirement is $n_0 \ge 3$ ([§8-9, p. 464][S8-9]).

**Solution.**

1. $P = 10.0$ kN per bolt; $l = 12 + 16 = 28$ mm.
2. $l_d = L - L_T = 40 - 26 = 14$ mm and $l_t = l - l_d = 28 - 14 = 14$ mm;
   $A_d = \pi(10\ \text{mm})^2/4 = 78.54\ \text{mm}^2$.
3. $k_b = \dfrac{A_dA_tE}{A_dl_t + A_tl_d} = \dfrac{(78.54)(58.0)(207\,000)}{(78.54)(14) + (58.0)(14)} = 493.3\ \text{kN/mm}$.
4. $k_m = \dfrac{0.5774\pi(207\,000)(10)}{2\ln\left(5\,\dfrac{0.5774(28) + 0.5(10)}{0.5774(28) + 2.5(10)}\right)} = 1988\ \text{kN/mm}$.
5. $C = \dfrac{493.3}{493.3 + 1988} = 0.199$.
6. $F_p = A_tS_p = (58.0\ \text{mm}^2)(650\ \text{MPa}) = 37\,700\ \text{N}$, so
   $F_i = 0.75F_p = 28\,275\ \text{N}$.
7. $CP = 0.1988(10\,000\ \text{N}) = 1988\ \text{N}$, so
   $F_b = 28\,275 + 1988 = 30\,263\ \text{N}$; $(1 - C)P = 8012\ \text{N}$, so
   $F_m = 8012 - 28\,275 = -20\,263\ \text{N}$.
8. $n_0 = \dfrac{F_i}{P(1 - C)} = \dfrac{28\,275}{8012} = 3.53 \ge 3$, and
   $P_0 = F_i/(1 - C) = 35.29$ kN per bolt.

![Joint diagram for one hanger bolt: the bolt and members lines cross at the preload of 28.3 kN; the 10 kN load per bolt adds 1.99 kN to the bolt and takes 8.01 kN off the members](figures/key-p1-joint-diagram.png)

*Joint diagram for one hanger bolt. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The rise in bolt tension and the drop in clamp force add to
the load: $1.99 + 8.01 = 10.00$ kN. A second way to $k_m$: two steel frusta,
each $t = 14$ mm with $D = 15$ mm, give $3976$ kN/mm each and $1988$ kN/mm in
series, the same as step 4. The bolts would reach proof only at
$n_L = 4.74$, above $n_0$, so the joint opens before a bolt reaches proof.

| Checklist | Points |
|---|---:|
| Sketch of the joint with the grip and 10 kN per bolt | 4 |
| $l_d = l_t = 14$ mm and $k_b = 493$ kN/mm | 6 |
| $k_m = 1988$ kN/mm | 5 |
| $C = 0.199$ and $F_i = 28.3$ kN | 5 |
| $n_0 = 3.53 \ge 3$, so the rule is met | 6 |
| Rise in each bolt's tension, $CP = 1.99$ kN | 4 |

## Problem 2 (35 points)

**Answer:** yes to both. $n_f = 2.54 \ge 1.5$ for infinite life, and the cap
would separate only at $P_0 = 28.6$ kN per bolt, 3.57 times the peak of 8.0
kN.

**Given.** Two M8 × 1.25 bolts, class 10.9, rolled threads;
$A_t = 36.6\ \text{mm}^2$, $S_p = 830$ MPa, $S_{ut} = 1040$ MPa,
$S_e = 162$ MPa; per bolt $k_b = 280$ kN/mm and $k_m = 1100$ kN/mm; preload
$0.75F_p$; the pull on the cap cycles from 0 to 16 kN, shared by the two
bolts.

**Find.** The Goodman fatigue factor of safety $n_f$, against 1.5, and
whether the cap stays clamped at the peak pull.

**Sketch.**

![Joint diagram for one connecting-rod bolt: the bolt and members lines cross at the preload of 22.8 kN; the peak of 8.0 kN per bolt adds 1.62 kN to the bolt and takes 6.38 kN off the members](figures/key-p2-joint-diagram.png)

*Joint diagram for one cap bolt at the peak pull. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Assumptions.**

- Load per bolt: "with a peak of 16 kN, shared equally by the two bolts;
  through the rest of the cycle the pull on the cap is zero." So $P$ cycles
  between 0 and $16/2 = 8.0$ kN.
- Stiffnesses: "a bolt stiffness $k_b = 280$ kN/mm and a member stiffness
  $k_m = 1100$ kN/mm". These are used as given.
- Preload: "so the bolts are preloaded to $0.75F_p$."
- Endurance strength used directly on $A_t$: "threads rolled" and "a fully
  corrected endurance strength $S_e = 162$ MPa", so no further $K_f$ or
  Marin factors ([§8-11, p. 468][S8-11]).
- Load line from the preload: "The bolts keep their preload as the pull
  comes and goes", so each bolt's stress cycles up from $\sigma_i$ and the
  load line starts at $\sigma_i$ ([§8-11, p. 468][S8-11]). A load line from
  the origin through the stress point, as if the preload grew in step with
  the pull, gives $n_f = 1.32$ and the wrong verdict.
- Criteria: "infinite life with a Goodman fatigue factor of safety of at
  least 1.5", and "the cap must stay clamped to the rod at the peak pull",
  that is $P < P_0$.

**Equations.** From [§8-7, p. 459][S8-7], [§8-9, p. 464][S8-9] and
[§8-11, p. 468][S8-11]:

$$
C = \frac{k_b}{k_b + k_m}
$$

$$
\sigma_a = \frac{CP}{2A_t}
$$

$$
\sigma_i = \frac{F_i}{A_t}
$$

$$
\sigma_m = \sigma_i + \sigma_a
$$

$$
n_f = \frac{S_e(S_{ut} - \sigma_i)}{\sigma_a(S_{ut} + S_e)}
$$

$$
P_0 = \frac{F_i}{1 - C}
$$

**Solve.**

1. $C = \dfrac{280}{280 + 1100} = 0.2029$.
2. $F_p = A_tS_p = (36.6\ \text{mm}^2)(830\ \text{MPa}) = 30\,378\ \text{N}$, so
   $F_i = 0.75F_p = 22\,784\ \text{N} = 22.78\ \text{kN}$.
3. $\sigma_a = \dfrac{(0.2029)(8000\ \text{N})}{2(36.6\ \text{mm}^2)} = 22.17\ \text{MPa}$.
4. $\sigma_i = \dfrac{22\,784}{36.6} = 622.5\ \text{MPa}$, so
   $\sigma_m = 622.5 + 22.17 = 644.7\ \text{MPa}$.
5. On the load line from $\sigma_i$:
   $S_a = \dfrac{(162)(1040 - 622.5)}{1040 + 162} = 56.27\ \text{MPa}$.
6. $n_f = \dfrac{S_a}{\sigma_a} = \dfrac{56.27}{22.17} = 2.54 \ge 1.5$: infinite life.
7. $P_0 = \dfrac{22.78}{1 - 0.2029} = 28.58\ \text{kN}$, so
   $n_0 = 28.58/8.0 = 3.57$: the cap stays clamped at the peak.

![Goodman diagram for the cap bolts: the load line rises at 45 degrees in stress units, drawn steeper because the alternating axis is stretched, from the preload stress of 622.5 MPa through the stress point (644.7, 22.2) MPa to the Goodman line at an alternating strength of 56.3 MPa](figures/key-p2-goodman.png)

*Goodman diagram for the cap bolts. The load line rises at 45° in stress
units and looks steeper because the alternating axis is stretched. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The strength point lies on the Goodman line:
$56.27/162 + (622.5 + 56.27)/1040 = 0.347 + 0.653 = 1.000$. The bolt's peak
tension, $22.78 + 1.62 = 24.4$ kN, is below its proof load of 30.38 kN.

| Checklist | Points |
|---|---:|
| All seven parts of the structured format present | 5 |
| $P$ from 0 to 8.0 kN per bolt and $C = 0.203$ | 5 |
| $F_i = 22.8$ kN and $\sigma_i = 622.5$ MPa | 4 |
| $\sigma_a = 22.2$ MPa (with the 2 in $CP/(2A_t)$) and $\sigma_m = 644.7$ MPa | 6 |
| $S_a = 56.3$ MPa on the load line from $\sigma_i$ | 6 |
| $n_f = 2.54 \ge 1.5$, infinite life | 4 |
| $P_0 = 28.6$ kN above the 8.0 kN peak ($n_0 = 3.57$), so the cap stays clamped | 5 |

## Problem 3 (35 points)

**Answer:** the two bolts nearer the load carry the most, 19.0 kN each. Their
shear stress is 167.8 MPa, and $n = 3.23 \ge 2.5$, so the bolts are
adequate.

**Assumptions.**

- Centroid: "four M12 × 1.75 bolts ... at the corners of a rectangle 100 mm
  wide and 150 mm tall". Four bolts of one size, so the centroid is the
  center of the rectangle and every bolt is at the same radius.
- Load and its couple: "The pipe's weight, 15 kN, acts straight down, 400 mm
  horizontally from the center of the bolt pattern; take it as acting in the
  plane of the joint." So $V = 15$ kN, $M = Ve$ with $e = 400$ mm, and the
  bolts carry no tension.
- Shear only: "Treat the joint as bearing-type: ignore friction between the
  bracket and the column, so the bolts carry the load in shear."
- Secondary shear in proportion to radius: "The bracket is much stiffer than
  the bolts." ([§8-12, p. 475][S8-12])
- Area and strength: "so the shear area is $A_d = \pi d^2/4$" and "take the
  shear yield strength as $S_{sy} = 0.577S_y$."

**Solution.**

1. $M = Ve = (15\,000\ \text{N})(400\ \text{mm}) = 6.0 \times 10^6\ \text{N mm}$, clockwise
   as drawn.
2. Primary shear: $F' = V/N = 15\,000/4 = 3750\ \text{N}$ on each bolt, upward
   on the bracket.
3. $r = \sqrt{50^2 + 75^2} = 90.14\ \text{mm}$ for every bolt, so
   $\sum r^2 = 4(50^2 + 75^2) = 32\,500\ \text{mm}^2$.
4. Secondary shear: $F'' = \dfrac{Mr}{\sum r^2} = \dfrac{(6.0 \times 10^6)(90.14)}{32\,500} = 16\,641\ \text{N}$,
   counterclockwise on the bracket, perpendicular to each radius. Its
   components are $16\,641(75/90.14) = 13\,846$ N horizontally and
   $16\,641(50/90.14) = 9231$ N vertically, upward at the two bolts nearer
   the load and downward at the two farther away.
5. Nearer bolts: $F = \sqrt{13\,846^2 + (9231 + 3750)^2} = 18\,979\ \text{N}$.
   Farther bolts: $\sqrt{13\,846^2 + (9231 - 3750)^2} = 14\,891\ \text{N}$.
6. $A_d = \pi(12\ \text{mm})^2/4 = 113.1\ \text{mm}^2$, so
   $\tau = 18\,979/113.1 = 167.8\ \text{MPa}$.
7. $S_{sy} = 0.577(940) = 542.4\ \text{MPa}$, so
   $n = 542.4/167.8 = 3.23 \ge 2.5$.

![The four bolt positions with each bolt's primary shear (upward), secondary shear (perpendicular to its radius, counterclockwise) and resultant; the two bolts on the side of the load carry the largest resultants, drawn bold](figures/key-p3-shear-vectors.png)

*Forces of the bolts on the bracket: primary (blue), secondary (orange) and
resultant (black). Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The bolt forces hold the bracket in equilibrium. Vertical:
the primary shears give $4(3750) = 15\,000$ N and the secondary components
cancel in pairs. Moment about the centroid: $4(16\,641)(90.14) = 6.0 \times 10^6$
N mm, equal to $M$.

| Checklist | Points |
|---|---:|
| Sketch with $F'$ and $F''$ drawn at each bolt | 5 |
| Centroid at the center of the rectangle and $M = 6.0$ kN m | 5 |
| $F' = 3.75$ kN on each bolt | 4 |
| $\sum r^2 = 32\,500\ \text{mm}^2$ and $F'' = 16.6$ kN | 6 |
| The two bolts nearer the load, 19.0 kN each | 7 |
| $\tau = 168$ MPa on $A_d = 113.1\ \text{mm}^2$ | 4 |
| $n = 3.23 \ge 2.5$, adequate | 4 |

<!-- shigley-links -->
[S8-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4
[S8-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4
[S8-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4
[S8-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4
[S8-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4
