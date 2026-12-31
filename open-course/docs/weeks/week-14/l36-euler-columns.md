# L36: Euler columns and end conditions

**Pre-class (required):** step through the
[L36 presentation](slides/l36-euler-columns-pre-class.html){target=_blank} and read
Shigley [§4-11, p. 218][S4-11] and [§4-12, pp. 218 to 221][S4-12].

## What you already know

From mechanics of materials you can find the second moment of area $I$ of a
section, and you know that a beam's curvature is $d^2y/dx^2 = M/(EI)$
([Shigley §4-3, p. 182][S4-3]). You have checked parts in compression with
$\sigma = F/A$ against the yield strength. This lecture adds the failure that
check misses: a slender part in compression can bow sideways at a stress far
below yield.

## The idea: a slender column fails by stiffness, not strength

Push on the ends of a straight, slender part. At small loads it shortens and
stays straight; nudge it sideways and it springs back. At one load, the
**critical load** $P_{cr}$, a bent shape is in equilibrium as well, and any
small crookedness or off-center push makes the bow grow without limit. That is
**buckling**. The material can still be elastic everywhere when it happens;
the part fails because it can no longer hold its shape under the load.

A designer needs $P_{cr}$ for every part that carries compression and is long
next to its cross section: valve pushrods, hydraulic cylinder rods, linkage
struts, screw jacks, the legs of stands and tables. For these, the strength
check $F/A \le S_y/n$ can pass by a wide margin while the part buckles.

## The Euler load

For a straight column of length $l$ with a centered load $P$, bending
equilibrium of the bowed column gives $EI\,d^2y/dx^2 = -Py$. The straight
shape is the only solution until $P$ reaches the smallest load that lets
$y = \sin(\pi x/l)$ satisfy it. With the ends held in different ways, the same
analysis gives ([§4-12, p. 218][S4-12]):

$$
P_{cr} = \frac{C\pi^2 E I}{l^2} \qquad \text{(Euler load)}
$$

Dividing by the area $A$ and writing $I = Ak^2$:

$$
\frac{P_{cr}}{A} = \frac{C\pi^2 E}{(l/k)^2}, \qquad k = \sqrt{\frac{I}{A}}
\qquad \text{(Euler stress, [§4-12, p. 219][S4-12])}
$$

Symbols: $P$ the axial compressive load and $P_{cr}$ the load at which the
column buckles (N); $E$ the modulus of elasticity (MPa); $I$ the second moment
of area about the axis the column bends about (mm⁴); $l$ the length between
the supports (mm); $A$ the cross-sectional area (mm²); $k$ the **radius of
gyration** (mm); $l/k$ the **slenderness ratio**; $C$ the **end-condition
constant**. Shigley uses $k$ and $C$ here; on the
[notation page](../../course/notation.md) $k$ alone is a stiffness and $C$ the
center of Mohr's circle, so in this week $k$ and $C$ mean only these two
column quantities.

Three things follow from the formula:

- **Strength does not appear.** A stronger steel with the same $E$ buckles at
  the same load. Only the geometry ($I$, $l$) and the stiffness ($E$) count.
- **Length counts twice.** Doubling $l$ quarters $P_{cr}$.
- **The weak axis governs.** $I$ is the smallest second moment of the section,
  the one about which the column bends most easily. A round or square tube
  has the same $I$ about every axis; a flat bar does not.

## End conditions: the constant $C$

How the ends are held changes the buckled shape, and with it the load. Each
end condition below is a pinned-pinned column of a different effective length,
$l/\sqrt{C}$:

![Four columns of equal length drawn side by side with their buckled shapes: fixed-free, a quarter sine wave, C = 1/4; pinned-pinned, a half sine wave, C = 1; fixed-pinned, C = 2; and fixed-fixed, C = 4](figures/l36-end-conditions.png)

*Buckled shapes and the theoretical end-condition constant for four ways of
holding a column. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

| Ends | Theoretical $C$ | Effective length $l/\sqrt{C}$ |
|---|---:|---:|
| Fixed-free | 1/4 | $2l$ |
| Pinned-pinned (Shigley: rounded-rounded) | 1 | $l$ |
| Fixed-pinned | 2 | $0.71l$ |
| Fixed-fixed | 4 | $0.5l$ |

A theoretical fixed end allows no rotation at all, and no real clamp, weld or
bolted flange achieves that. A clamp that lets the end turn slightly loses
much of the gain. So for a fixed-pinned or a fixed-fixed column Shigley
recommends designing with $C = 1.2$, and with $C = 1$ when in doubt; the
fixed-free and pinned-pinned values stay as they are
(Table 4-3, [§4-12, p. 219][S4-12]). Choosing $C$ is an engineering
judgment about the real part, and it is stated as an assumption.

**Try it with a ruler.** A 12-inch steel ruler, 1.000 in wide and 0.030 in
thick with $E = 30.0$ Mpsi, has $I = bt^3/12 = 2.25 \times 10^{-6}\ \text{in}^4$
about the axis it bows around, so $\pi^2EI = 666\ \text{lbf·in}^2$. Pressed
end-on on a kitchen scale with its ends free to turn, it bows at
$666/12^2 = 4.6$ lbf, 2.1 kg on the scale, at a stress far below yield. Held
four ways, with each clamp gripping 1 in of the ruler:

| Grip | $l$ (in) | Theoretical $C$ | $P_{cr}$ (lbf) |
|---|---:|---:|---:|
| V-grooves at both ends (pinned-pinned) | 12 | 1 | 4.6 |
| Clamps at both ends (fixed-fixed) | 10 | 4 | 26.6 |
| Clamp below, V-groove above (fixed-pinned) | 11 | 2 | 11.0 |
| Clamp below, top free (fixed-free) | 11 | 1/4 | 1.4 |

Clamping both ends raises the load 5.8 times, not the 4 that $C$ alone gives,
because the clamps also shorten the ruler. The
[ruler buckling activity](../../ruler-buckling/index.html) runs all four
tests, and the [PVC pipe activity](../../pvc-pipe-buckling/index.html) buckles
a pipe through a luggage scale.

## When the Euler load applies

The derivation assumes a straight column, a load on its axis, and a material
that stays elastic up to $P_{cr}$. Real columns have some crookedness and
residual stress, and when $P_{cr}/A$ approaches $S_y$ they fail below the
Euler load. Shigley uses the Euler load only for columns more slender than the
**transition slenderness ratio**, where the Euler stress equals $S_y/2$
([§4-12, p. 221][S4-12]):

$$
\left(\frac{l}{k}\right)_1 = \left(\frac{2\pi^2 C E}{S_y}\right)^{1/2}
\qquad \text{(transition slenderness ratio)}
$$

with $S_y$ the yield strength (MPa). If $l/k$ is larger than $(l/k)_1$, the
column is a **long column** and the Euler load applies. If it is smaller, the
column is an intermediate column, the subject of
[L37](l37-intermediate-columns.md).

## Example 1: an engine valve-train pushrod

![CAD model of a pushrod valve train: a roller lifter at the bottom, a hollow pushrod with a ball at each end, and a rocker arm at the top pressing on the valve stem and its spring](figures/l36-ex1-pushrod.png)

*Pushrod between a lifter and a rocker arm. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l36-ex1-pushrod.step)).*

**Given.** A hollow steel pushrod is 250 mm long between the centers of its
ball ends, which sit in cups in the lifter and the rocker arm. Its outside
diameter is 8.0 mm and its inside diameter 6.0 mm. $E = 207$ GPa (Shigley
Table A-5, Appendix A); the tube supplier's minimum yield strength is
$S_y = 460$ MPa. At the rev limit the pushrod carries at most 1.6 kN, from the
valve spring at full lift and the inertia of the valve train.

**Find.** The critical load and the factor of safety against buckling.

**Solution.**

1. Ball ends in cups turn freely and cannot move sideways: pinned-pinned,
   $C = 1$.
2. $I = \dfrac{\pi (D^4 - d_i^4)}{64} = \dfrac{\pi (8.0^4 - 6.0^4)}{64} = 137.4\ \text{mm}^4$
   and $A = \dfrac{\pi (D^2 - d_i^2)}{4} = 21.99\ \text{mm}^2$, where $D$
   and $d_i$ are the outside and inside diameters.
3. $k = \sqrt{I/A} = \sqrt{137.4/21.99} = 2.50\ \text{mm}$, so
   $l/k = 250/2.50 = 100$.
4. $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2 (1)(207\,000)}{460}\right)^{1/2} = 94.2$.
   The pushrod's $l/k = 100$ is larger, so it is a long column and the Euler
   load applies. It is only 6 percent above the transition, close to the
   range where real columns, never quite straight, fail below the Euler
   curve, so the factor of safety should not be thin.
5. $P_{cr} = \dfrac{C\pi^2 E I}{l^2} = \dfrac{(1)\pi^2 (207\,000\ \text{MPa})(137.4\ \text{mm}^4)}{(250\ \text{mm})^2} = 4490\ \text{N}$
6. $n = \dfrac{P_{cr}}{P} = \dfrac{4490}{1600} = 2.81$.
7. **Critical result: $P_{cr} = 4.49$ kN, a factor of safety of 2.81 against
   buckling.** Check: at buckling the stress is
   $4490/21.99 = 204$ MPa, below $S_y/2 = 230$ MPa, as a long column's must be.
   A solid 8 mm rod ($I = 201.1\ \text{mm}^4$) would raise $P_{cr}$ by only
   46 percent and weigh 2.29 times as much; the tube keeps its material far
   from the axis, where it adds the most to $I$.

## Example 2: an ejector pin in an injection mold

![CAD model of a mold's ejector system: an ejector plate at the bottom holding the heads of two slender ejector pins, which run up through close-fitting bores in the mold plate to touch the underside of a molded cup](figures/l36-ex2-ejector-pin.png)

*Ejector pins pushing a molded part off the core. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l36-ex2-ejector-pin.step)).*

**Given.** Each ejector pin is a hardened steel rod 3.0 mm in diameter. Its
head is clamped in the ejector plate, and 160 mm above the plate its tip
slides in a close-fitting bore in the mold plate and pushes on the part.
$E = 207$ GPa, and the hardened pin's yield strength is about 1300 MPa. A
sticking part needs up to 250 N of push from each pin. The mold maker wants a
factor of safety of at least 2 against buckling.

**Find.** Which end-condition constant to use, the factor of safety, and
whether the 3 mm pin is acceptable.

**Solution.**

1. The clamped head cannot turn: fixed. The bore stops the tip from moving
   sideways but lets it tilt: pinned. So the pin is fixed-pinned: theoretical
   $C = 2$, recommended $C = 1.2$.
2. $I = \dfrac{\pi d^4}{64} = \dfrac{\pi (3.0)^4}{64} = 3.976\ \text{mm}^4$
   and $k = d/4 = 0.75$ mm, so $l/k = 160/0.75 = 213$.
3. With the recommended constant,
   $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1.2)(207\,000)}{1300}\right)^{1/2} = 61.4$,
   far below 213: a long column.
4. $P_{cr} = \dfrac{C\pi^2EI}{l^2}$ with $\pi^2EI/l^2 = 317.3$ N gives
   $P_{cr} = 635$ N with the theoretical $C = 2$ ($n = 2.54$), but
   $P_{cr} = 381$ N with the recommended $C = 1.2$ ($n = 1.52$).
5. The plate clamp is not perfectly rigid and the bore has clearance, so the
   recommended constant is the one to design with: $n = 1.52$, below 2. **The
   3 mm pin is not acceptable.**
6. $P_{cr}$ grows with $d^4$. A 4.0 mm pin raises it by
   $(4/3)^4 = 3.16$, to $1203$ N, and $n = 4.81$. Mold makers also use
   stepped pins, thick along most of the length and thin only near the
   tip, for the same reason.
7. **Critical result: $n = 1.52$ for the 3 mm pin with $C = 1.2$; a 4 mm pin
   gives $n = 4.81$.** Using the theoretical $C = 2$ would have passed a pin
   that is likely to buckle in service.

## Check yourself

**1.** The pushrod of Example 1 is replaced by one with the same outside
diameter and a thicker wall, inside diameter 4.0 mm. Does the critical load go
up a lot, a little, or not at all?

??? note "Answer"
    A little. $I = \pi(8.0^4 - 4.0^4)/64 = 188.5\ \text{mm}^4$, so
    $P_{cr}$ rises from 4.49 to 6.16 kN, 37 percent, while the area, and the
    mass, rise 71 percent, from 21.99 to 37.70 mm². Material added near the
    axis does little for $I$. (Check the branch: $k = 2.24$ mm, $l/k = 112$,
    still above 94.2.)

**2.** A designer moves the ejector-pin guide bore of Example 2 from 160 mm to
80 mm above the plate. By what factor does the critical load change?

??? note "Answer"
    It rises by a factor of 4: $P_{cr}$ goes as $1/l^2$. With $C = 1.2$ it
    becomes $1523$ N and $n = 6.09$. ($l/k = 107$, still above 61.4.)

**3.** A flat steel bar 40 mm wide and 5 mm thick is used as a pinned-pinned
strut. About which axis does it buckle, and why does the 40 mm width not help?

??? note "Answer"
    About the axis parallel to the 40 mm side, bending through the 5 mm
    thickness. That second moment is $40(5)^3/12 = 417\ \text{mm}^4$, against
    $5(40)^3/12 = 26\,667\ \text{mm}^4$ the other way. The column takes the
    easier way out, so the smaller $I$ and its $k = 5/\sqrt{12} = 1.44$ mm
    set the load.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Euler load, Shigley [§4-12, p. 218][S4-12] | $P_{cr} = \dfrac{C\pi^2EI}{l^2}$ | the buckling load of a long column | straight, centered load, $l/k > (l/k)_1$ |
| Euler stress, [§4-12, p. 219][S4-12] | $\dfrac{P_{cr}}{A} = \dfrac{C\pi^2E}{(l/k)^2}$ | the same, per unit area | as above |
| Radius of gyration | $k = \sqrt{I/A}$ | the slenderness ratio $l/k$; $k = d/4$ for a solid round | $I$ about the weak axis |
| Transition, [§4-12, p. 221][S4-12] | $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2}$ | deciding whether the Euler load applies | compare with $l/k$ for the same $C$ |
| End-condition constant, Table 4-3, p. 219 | theoretical $C$ = 1/4, 1, 2, 4; recommended 1.2 for a fixed end with a pinned or fixed other end | matching the real supports | state it as an assumption |

Symbols: $P_{cr}$ critical load (N), $C$ end-condition constant, $E$ modulus
of elasticity (MPa), $I$ smallest second moment of area (mm⁴), $l$ length
between supports (mm), $A$ area (mm²), $k$ radius of gyration (mm), $S_y$
yield strength (MPa).

<!-- shigley-links -->
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
