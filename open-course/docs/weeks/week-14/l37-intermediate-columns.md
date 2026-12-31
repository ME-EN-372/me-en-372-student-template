# L37: Intermediate columns and eccentric loads

**Pre-class (required):** step through the
[L37 presentation](slides/l37-johnson-columns-pre-class.html){target=_blank} and read
Shigley [§4-13, p. 221][S4-13] and [§4-14, p. 223][S4-14].

## What you already know

[L36](l36-euler-columns.md) gave the Euler load
$P_{cr} = C\pi^2EI/l^2$, the radius of gyration $k = \sqrt{I/A}$, the
slenderness ratio $l/k$, and the transition slenderness ratio $(l/k)_1$ below
which the Euler load is not used. From mechanics of materials you can add an
axial stress and a bending stress at a point, $\sigma = -P/A - Mc/I$ on the
compressed side of a member, with $Mc/I$ from [Shigley §3-10, p. 114][S3-10]. This lecture
covers the columns the Euler load does not: stocky ones, and ones loaded off
their axis.

## The idea: most machine columns are intermediate

As a column gets shorter, its Euler stress $C\pi^2E/(l/k)^2$ climbs without
limit, but the material yields at $S_y$. Near that limit, the small
crookedness and residual stresses of every real column make it fail below
both lines. Tests on such columns fall on a curve that starts at $S_y$ for a
very short column and joins the Euler curve where the Euler stress has dropped
to $S_y/2$. Shigley uses J. B. Johnson's parabola for that curve
([§4-13, p. 221][S4-13]):

$$
\frac{P_{cr}}{A} = S_y - \left(\frac{S_y\,l}{2\pi k}\right)^2 \frac{1}{CE}
\qquad \text{(Johnson formula, [§4-13, p. 222][S4-13])}
$$

It meets the Euler curve, with the same slope, at the transition slenderness
ratio of L36:

$$
\left(\frac{l}{k}\right)_1 = \left(\frac{2\pi^2 C E}{S_y}\right)^{1/2}
\qquad \text{(transition, [§4-12, p. 221][S4-12])}
$$

![Critical stress against slenderness ratio for a steel with a 370 MPa yield strength and C = 1: Johnson's parabola from 370 MPa at zero falls to 185 MPa at the transition, l/k = 105.1, where it meets the Euler curve, which continues falling to the right; the dashed continuation of the Euler curve to the left rises far above the yield strength; the tie rod of Example 1 is marked on the parabola at l/k = 87.5 and 242 MPa](figures/l37-column-curve.png)

*The column curve for $S_y = 370$ MPa, $E = 207$ GPa and $C = 1$. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Which formula.** Compute $l/k$ about the weak axis and $(l/k)_1$ with the
same $C$. If $l/k > (l/k)_1$, use the Euler load; if $l/k < (l/k)_1$, use
Johnson's. Unlike the Euler load, the Johnson load depends on $S_y$: for an
intermediate column a stronger material does help. Steel rods, links, screws
and piston rods in machines often land here, with $l/k$ between about 40 and
the transition.

## Eccentric loads: bending from the first newton

If the load's line of action sits a distance $e$ (the **eccentricity**) off
the column's centroid, the ends carry a moment $Pe$ from the start. The column
bows at every load, and the bow adds to the moment arm, so the bending moment
grows faster than the load. There is no sudden buckling load; the question is
when the most compressed fiber yields. For a column with pinned ends, the
largest compressive stress, at mid-length, is ([§4-14, p. 223][S4-14]):

$$
\sigma_c = \frac{P}{A}\left[1 + \frac{ec}{k^2}\sec\left(\frac{l}{2k}\sqrt{\frac{P}{AE}}\right)\right]
\qquad \text{(largest compressive stress)}
$$

Setting $\sigma_c = S_y$ gives the **secant column formula**, the load at
which the column first yields:

$$
\frac{P}{A} = \frac{S_y}{1 + \dfrac{ec}{k^2}\sec\left(\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}}\right)}
\qquad \text{(secant column formula, [§4-14, p. 223][S4-14])}
$$

Symbols: $e$ the eccentricity (mm), $c$ the distance from the centroid to the
most compressed fiber, measured in the plane of $e$ (mm), $ec/k^2$ the
**eccentricity ratio**, and the secant's argument in radians. The other
symbols are as in L36.

**When they apply.** Pinned ends, a load offset by $e$ at both ends on the
same side, bending in the plane of $e$, elastic material. The formula is
implicit in $P$, so it is solved by trial or by a calculator's solver. Because
$\sigma_c$ grows faster than $P$, **a factor of safety for an eccentric column
is a ratio of loads**: the load that makes $\sigma_c = S_y$ divided by the
working load. The ratio $S_y/\sigma_c$ at the working load overstates the
margin. Check the column about its other axis with the centric formulas as
well.

## Example 1: a steering tie rod

![CAD model of a car's steering tie rod: a straight solid rod with a ball joint at each end, the inner one at the steering rack and the outer one at the steering arm of the wheel knuckle](figures/l37-ex1-tie-rod.png)

*Steering tie rod between the rack and the knuckle. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l37-ex1-tie-rod.step)).*

**Given.** A solid steel tie rod 16 mm in diameter connects the steering rack
to the wheel knuckle through a ball joint at each end; the joint centers are
350 mm apart. The rod is cold-drawn AISI 1018, $S_y = 370$ MPa
([Shigley Table A-20, p. 1074][TA-20]), $E = 207$ GPa. When a wheel strikes a
curb while the driver holds the steering wheel, the rod carries up to 12 kN of
compression, along the line of the joint centers.

**Find.** The critical load and the factor of safety, and how far off the
Euler load would have been.

**Solution.**

1. Ball joints turn freely and are held in place: pinned-pinned, $C = 1$.
2. $A = \dfrac{\pi d^2}{4} = \dfrac{\pi (16)^2}{4} = 201.1\ \text{mm}^2$ and
   $k = d/4 = 4.00$ mm, so $l/k = 350/4.00 = 87.5$.
3. $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1)(207\,000)}{370}\right)^{1/2} = 105.1$.
   $l/k = 87.5$ is smaller: an intermediate column, so Johnson.
4. $\dfrac{P_{cr}}{A} = 370 - \left(\dfrac{(370)(350)}{2\pi (4.00)}\right)^2 \dfrac{1}{(1)(207\,000)} = 370 - 128.3 = 241.7\ \text{MPa}$
5. $P_{cr} = (241.7\ \text{MPa})(201.1\ \text{mm}^2) = 48.6\ \text{kN}$, and
   $n = 48.6/12 = 4.05$.
6. The Euler stress at $l/k = 87.5$ would be
   $\pi^2(207\,000)/87.5^2 = 266.8$ MPa, a load of 53.7 kN: 10.4 percent
   high, on the unsafe side.
7. **Critical result: $P_{cr} = 48.6$ kN by Johnson, $n = 4.05$.** Check: the
   Johnson stress, 241.7 MPa, lies between $S_y/2 = 185$ MPa and
   $S_y = 370$ MPa, as it must for $0 < l/k < (l/k)_1$.

## Example 2: a fold-down workbench brace with offset tabs

![CAD model of a wall-mounted fold-down workbench: the bench top is hinged to a wall rail and held level by two diagonal square-tube braces, each with a flat steel tab welded to one face at each end and bolted through to a bracket](figures/l37-ex2-bench-brace.png)

*Fold-down workbench with its two diagonal braces. The tabs are welded to one
face of each tube, so the bolts sit off the tube's centerline. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l37-ex2-bench-brace.step)).*

**Given.** Each brace is a square steel tube 25 mm by 25 mm with a 2 mm wall,
$S_y = 300$ MPa (the tube maker's minimum), $E = 207$ GPa. One bolt at each
end passes through a flat tab welded to one face of the tube, so both bolt
centers sit $e = 20$ mm off the tube's centerline, on the same side and in the
plane in which the bolts let the brace turn. The bolts are 500 mm apart. With
a heavy vise in use, each brace carries up to 3.0 kN of compression along the
line between its bolts. The tube's corner radii are small enough to
take its corners as sharp.

**Find.** The largest compressive stress in the brace, the factor of safety
against first yield, and what the offset costs.

**Solution.**

1. One bolt at each end lets the brace turn: pinned-pinned. The load acts
   along the line of the bolts, so $e = 20$ mm.
2. Section: $A = 25^2 - 21^2 = 184\ \text{mm}^2$,
   $I = \dfrac{25^4 - 21^4}{12} = 16\,345\ \text{mm}^4$,
   $k = \sqrt{I/A} = 9.425\ \text{mm}$, $c = 12.5$ mm.
3. Eccentricity ratio: $\dfrac{ec}{k^2} = \dfrac{(20)(12.5)}{88.83} = 2.814$.
4. At $P = 3.0$ kN: $P/A = 16.30$ MPa, and the secant's argument is
   $\dfrac{500}{2(9.425)}\sqrt{\dfrac{16.30}{207\,000}} = 0.2354$ rad, so
   $\sec = 1.028$.
5. $\sigma_c = 16.30\,[1 + 2.814(1.028)] = 63.5\ \text{MPa}$, 3.89 times
   $P/A$.
6. Load at first yield: solving the secant column formula with
   $S_y = 300$ MPa by trial gives $P = 13.16$ kN, so $n = 13.16/3.0 = 4.39$.
   The stress ratio $300/63.5 = 4.72$ overstates it.
7. Without the offset: $l/k = 53.0$ against $(l/k)_1 = 116.7$, so Johnson
   gives $P_{cr}/A = 269.0$ MPa, $P_{cr} = 49.5$ kN and $n = 16.5$.
8. **Critical result: $\sigma_c = 63.5$ MPa at 3.0 kN, and $n = 4.39$ against
   first yield, a quarter of the 16.5 the same tube has with its tabs on the
   centerline.** Slotting the tube ends and welding the tabs on the
   centerline costs little and removes the offset.

## Check yourself

**1.** The tie rod of Example 1 is made from hot-rolled AISI 1018 instead,
$S_y = 220$ MPa. Does its critical load change?

??? note "Answer"
    Yes. The transition rises to 136.3, so the rod is still intermediate, and
    Johnson gives $P_{cr}/A = 220 - 45.3 = 174.7$ MPa, $P_{cr} = 35.1$ kN and
    $n = 2.93$. Strength matters for an intermediate column; it would not for
    a long one.

**2.** If the tabs of Example 2 are moved so that the bolts sit only 5 mm off
the tube's centerline, what is the largest compressive stress at 3.0 kN?

??? note "Answer"
    $ec/k^2 = (5)(12.5)/88.83 = 0.704$, and the secant is unchanged at 1.028,
    so $\sigma_c = 16.30\,[1 + 0.704(1.028)] = 28.1$ MPa, less than half of
    63.5 MPa.

**3.** At its working load, a secant calculation shows an eccentrically loaded
column's largest stress is a quarter of $S_y$. Is its factor of safety against
first yield 4, more than 4, or less?

??? note "Answer"
    Less than 4. The secant term grows with the load, so quadrupling $P$ more
    than quadruples $\sigma_c$. The factor of safety is the load that makes
    $\sigma_c = S_y$ divided by the working load, as in step 6 of Example 2.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Transition, Shigley [§4-12, p. 221][S4-12] | $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2}$ | choosing Euler or Johnson | same $C$ as the column |
| Johnson formula, [§4-13, p. 222][S4-13] | $\dfrac{P_{cr}}{A} = S_y - \left(\dfrac{S_y\,l}{2\pi k}\right)^2\dfrac{1}{CE}$ | the critical load of an intermediate column | centered load, $l/k < (l/k)_1$ |
| Euler stress, [§4-12, p. 219][S4-12] | $\dfrac{P_{cr}}{A} = \dfrac{C\pi^2E}{(l/k)^2}$ | the critical load of a long column | centered load, $l/k > (l/k)_1$ |
| Largest compressive stress, [§4-14, p. 223][S4-14] | $\sigma_c = \dfrac{P}{A}\left[1 + \dfrac{ec}{k^2}\sec\left(\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}}\right)\right]$ | the stress at mid-length of an eccentrically loaded column | pinned ends, equal offsets $e$, elastic |
| Secant column formula, [§4-14, p. 223][S4-14] | $\dfrac{P}{A} = \dfrac{S_y}{1 + \dfrac{ec}{k^2}\sec\left(\dfrac{l}{2k}\sqrt{\dfrac{P}{AE}}\right)}$ | the load at first yield; $n$ is a ratio of loads | as above; solve by trial |

Symbols: $P$ axial load and $P_{cr}$ critical load (N), $A$ area (mm²), $k$
radius of gyration (mm), $l$ length between supports (mm), $C$ end-condition
constant, $E$ modulus (MPa), $S_y$ yield strength (MPa), $e$ eccentricity
(mm), $c$ centroid to the most compressed fiber (mm), $\sigma_c$ largest
compressive stress (MPa).

<!-- shigley-links -->
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S4-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
