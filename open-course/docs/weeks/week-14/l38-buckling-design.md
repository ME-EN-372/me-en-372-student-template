# L38: Buckling design

**Pre-class (required):** step through the
[L38 presentation](slides/l38-buckling-design-pre-class.html){target=_blank} and read
the design equations for round columns at the end of Shigley
[§4-12, p. 221][S4-12] and in [§4-13, p. 222][S4-13]. Optional:
[§4-16, p. 228][S4-16], elastic stability.

## What you already know

[L36](l36-euler-columns.md) and [L37](l37-intermediate-columns.md) give the
critical load of a column whose size is known: the Euler load above the
transition slenderness ratio $(l/k)_1$, the Johnson load below it, and the
secant formula when the load is off the axis. Design runs the other way: the
load and the length are known, and the size is not.

## The idea: size from a guess, then check the guess

A design factor $n_d$ sets the critical load the column must reach:

$$
P_{cr} = n_d P
$$

where $P$ is the largest load the column carries in service. Solving the
Euler or the Johnson formula for the size gives a dimension, but which formula
is right depends on $l/k$, and $l/k$ depends on the size you are solving for.
So a column is designed in a loop:

1. Choose $C$ for the real ends, using the recommended values of Table 4-3
   ([§4-12, p. 219][S4-12]).
2. Assume a long column and solve the Euler formula for the size.
3. Compute $l/k$ for that size and compare it with $(l/k)_1$. If it is below
   the transition, solve the Johnson formula for the size instead.
4. Round up to a size you can buy, and recompute $l/k$, the branch, $P_{cr}$
   and $n = P_{cr}/P$ for that size.
5. Repeat steps 2 to 4 for every axis the column can bend about, each with
   its own end conditions. The smallest $n$ governs.

A column formula covers only the whole member bowing. A thin wall, a flange or
a plate can wrinkle first, at a load set by its width or radius over its
thickness rather than by $l/k$ ([§4-16, p. 228][S4-16]). This course does not
size those, but a design that uses thin walls must be checked for them, for
example with an eigenvalue buckling model like the one in
[Lab 13](../week-13/lab-13.md).

## Design equations for a solid round column

With $I = \pi d^4/64$, $A = \pi d^2/4$ and $k = d/4$, the two formulas solve
directly for the diameter ([§4-12, p. 221][S4-12] and
[§4-13, p. 222][S4-13]):

$$
d = \left(\frac{64 P_{cr} l^2}{\pi^3 C E}\right)^{1/4}
\qquad \text{(round long column, Euler)}
$$

$$
d = 2\left(\frac{P_{cr}}{\pi S_y} + \frac{S_y l^2}{\pi^2 C E}\right)^{1/2}
\qquad \text{(round intermediate column, Johnson)}
$$

Symbols: $d$ the diameter (mm), $P_{cr} = n_d P$ the critical load the column
must reach (N), $l$ the length (mm), $C$ the end-condition constant, $E$ the
modulus and $S_y$ the yield strength (MPa). For any other section, write $I$
and $A$ in terms of the unknown dimension and solve the same formulas. Each
equation is valid only on its own branch, so check $l/k = 4l/d$ against
$(l/k)_1$ every time.

## Example 1: the rod of a flange-mounted hydraulic cylinder

![CAD model of a hydraulic cylinder bolted by a square flange at its cap end to a machine frame, with its rod fully extended and ending in a clevis pinned to a guided slide](figures/l38-ex1-cylinder.png)

*Flange-mounted hydraulic cylinder, rod fully extended, driving a guided
slide. CAD model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l38-ex1-cylinder.step)).*

**Given.** A hydraulic cylinder pushes a slide with up to 40 kN. Its cap end
is bolted to the machine frame by a square flange, and its rod end is pinned
to the slide, which runs in guides. Fully extended, the rod-end pin is 500 mm
from the flange. The rod steel's minimum yield strength is $S_y = 420$ MPa
(from the supplier), $E = 207$ GPa. Rods are stocked in 20, 22, 25 and 28 mm
diameters. The design factor against buckling is 3.

**Find.** The smallest stock rod diameter.

**Solution.**

1. The bolted flange holds the cap end from turning (fixed); the guided slide
   holds the rod end in line but lets it turn (pinned). Fixed-pinned, so the
   recommended $C = 1.2$.
2. Treat the whole 500 mm as a column with the rod's section. The barrel is
   far stiffer than the rod, so this is conservative.
3. $P_{cr} = n_d P = 3(40\ \text{kN}) = 120\ \text{kN}$.
4. Euler: $d = \left(\dfrac{64(120\,000)(500)^2}{\pi^3(1.2)(207\,000)}\right)^{1/4} = 22.34\ \text{mm}$.
5. Branch: $l/k = 4(500)/22.34 = 89.5$, and
   $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2(1.2)(207\,000)}{420}\right)^{1/2} = 108.0$.
   $89.5 < 108.0$: the rod is an intermediate column, and the Euler diameter
   is too small.
6. Johnson: $d = 2\left(\dfrac{120\,000}{\pi(420)} + \dfrac{420(500)^2}{\pi^2(1.2)(207\,000)}\right)^{1/2} = 2(90.95 + 42.83)^{1/2} = 23.13\ \text{mm}$.
7. Round up to the 25 mm stock rod. Then $l/k = 80$, still Johnson:
   $\dfrac{P_{cr}}{A} = 420 - \left(\dfrac{420(500)}{2\pi(6.25)}\right)^2\dfrac{1}{1.2(207\,000)} = 304.9\ \text{MPa}$,
   $P_{cr} = (304.9)(490.9) = 149.7$ kN and $n = 149.7/40 = 3.74$.
8. **Critical result: a 25 mm rod, $n = 3.74$.** The 22 mm rod would give
   $n = 2.58$, below 3. The result rests on the slide's guides holding the rod
   end in line; without them the end is free, and step 1 changes (Check
   yourself 1).

## Example 2: a toggle-press link that can buckle two ways

![CAD model of a hand-operated toggle press: a lever drives two rectangular steel links joined by clevis pins, and the lower link pushes a ram down through a guide; each link end sits in a clevis fork](figures/l38-ex2-toggle-link.png)

*Toggle press with its rectangular links in clevis forks. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l38-ex2-toggle-link.step)).*

**Given.** The lower link of a toggle press is a cold-drawn AISI 1018 bar,
$S_y = 370$ MPa ([Shigley Table A-20, p. 1074][TA-20]), $E = 207$ GPa,
30 mm deep in the plane of the mechanism. Its pins are 450 mm apart. In the
plane of the mechanism the pins let the link turn; out of that plane, the
clevis forks clamp its ends. It carries up to 12 kN of compression, and the
design factor is 3. Bar is stocked 8, 10 and 12 mm thick.

**Find.** The thickness $t$ to buy, and which way the link would buckle.

**Solution.**

1. In plane: pinned-pinned, $C = 1$, bending through the 30 mm depth,
   $k = 30/\sqrt{12} = 8.660$ mm. Out of plane: the forks act as fixed ends,
   so the recommended $C = 1.2$, bending through the thickness,
   $k = t/\sqrt{12}$.
2. $P_{cr} = 3(12\ \text{kN}) = 36\ \text{kN}$.
3. Out of plane, assume Euler with $I = 30t^3/12$:
   $t = \left(\dfrac{12 P_{cr} l^2}{C\pi^2 E (30)}\right)^{1/3} = \left(\dfrac{12(36\,000)(450)^2}{1.2\pi^2(207\,000)(30)}\right)^{1/3} = 10.60\ \text{mm}$.
   Round up to 12 mm.
4. Check 12 mm out of plane: $k = 3.464$ mm, $l/k = 129.9$, against
   $(l/k)_1 = 115.1$ for $C = 1.2$: Euler holds.
   $P_{cr} = \dfrac{1.2\pi^2(207\,000)(4320)}{450^2} = 52.3$ kN, $n = 4.36$.
5. Check 12 mm in plane: $l/k = 52.0$, against $(l/k)_1 = 105.1$ for
   $C = 1$: Johnson.
   $\dfrac{P_{cr}}{A} = 370 - \left(\dfrac{370(450)}{2\pi(8.660)}\right)^2\dfrac{1}{207\,000} = 324.8$ MPa,
   $P_{cr} = (324.8)(360) = 116.9$ kN, $n = 9.74$.
6. A 10 mm bar gives $n = 2.52$ out of plane, below 3.
7. **Critical result: buy the 12 mm bar. It would buckle out of the plane of
   the mechanism, at $n = 4.36$.** In plane, where the ends are pinned but the
   section is deep, it has more than twice that margin.

## Check yourself

**1.** In Example 1 the slide's guides are removed, so the rod end can move
sideways. Which $C$ applies now, and which stock rod would you need from
20, 22, 25, 28, 32 and 36 mm?

??? note "Answer"
    Fixed-free, $C = 1/4$. Euler gives $d = 33.07$ mm with $l/k = 60.5$,
    above the transition for $C = 1/4$, 49.3, so Euler holds. Buy 36 mm:
    $P_{cr} = 168.4$ kN and $n = 4.21$. The 32 mm rod gives only 2.63. A
    missing guide moves the design up three stock sizes.

**2.** In Example 2, what depth-to-thickness ratio would make the link equally
strong both ways, if both were long columns?

??? note "Answer"
    Equal loads need $1 \cdot t\,b^3 = 1.2\, b\,t^3$, so
    $b/t = \sqrt{1.2} = 1.10$: an almost square section, because the clamped
    forks nearly make up for the smaller thickness. The 30 by 12 mm bar has
    $b/t = 2.5$ and is far stronger in plane.

**3.** You size a round column with the Euler equation and find $l/k$ just
above the transition. You round up to the next stock size. Do you need to
check the branch again?

??? note "Answer"
    Yes. $l/k = 4l/d$ falls as $d$ grows, so the stock size can land below the
    transition, where the Euler load overstates $P_{cr}$. Recompute $P_{cr}$
    with the formula for the branch the stock size is on.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Required critical load | $P_{cr} = n_d P$ | the load the column must reach | $n_d$ chosen for the application |
| Round long column, Shigley [§4-12, p. 221][S4-12] | $d = \left(\dfrac{64P_{cr}l^2}{\pi^3CE}\right)^{1/4}$ | a solid round diameter from the Euler load | $l/k = 4l/d > (l/k)_1$ |
| Round intermediate column, [§4-13, p. 222][S4-13] | $d = 2\left(\dfrac{P_{cr}}{\pi S_y} + \dfrac{S_yl^2}{\pi^2CE}\right)^{1/2}$ | a solid round diameter from the Johnson load | $l/k = 4l/d < (l/k)_1$ |
| Transition, [§4-12, p. 221][S4-12] | $\left(\dfrac{l}{k}\right)_1 = \left(\dfrac{2\pi^2CE}{S_y}\right)^{1/2}$ | choosing the branch, for each axis | same $C$ as that axis |
| Factor of safety | $n = \dfrac{P_{cr}}{P}$ | the margin of the size you buy | the lowest over all axes governs |

Symbols: $d$ diameter (mm), $P$ service load and $P_{cr}$ critical load (N),
$n_d$ design factor, $l$ length (mm), $C$ end-condition constant, $E$ modulus
(MPa), $S_y$ yield strength (MPa), $k$ radius of gyration (mm).

<!-- shigley-links -->
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S4-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/196[data-uuid-415e3b7bdfe14968b14bdc00dfff92bb]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
