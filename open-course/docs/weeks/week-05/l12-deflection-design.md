# L12: Deflection carried to a design decision

**Pre-class (required):** step through the
[L12 presentation](slides/l12-worked-deflection-pre-class.html){target=_blank} and
read Shigley [§4-5, p. 187][S4-5] with worked [Examples 4-2][X4-2] to
[4-4][X4-4], pp. 187 to 189. [Figure 4-4, p. 188][F4-4] splits a beam with an
overhang into two table cases, the method of Example 1 below.

## What you already know

[L11](l11-deflection.md) found deflection by integrating
$d^2y/dx^2 = M/(EI)$ and by adding cases from Shigley
[Table A-9, p. 1047][TA-9]. This lecture covers what to do when a beam is
almost, but not exactly, a table case, and how to turn a deflection into a
choice of part.

## The idea: geometry fills the gaps, and the formula sizes the part

**Where the moment is zero, the beam is straight.** Beyond the last load on a
cantilever, $M = 0$, so the beam does not curve there: it continues along the
tangent it had at the load. The tip deflection is the deflection at the load
plus the slope there times the remaining length.

**An overhang moves for two reasons.** A shaft that overhangs its bearing B
bends between B and its end, like a cantilever fixed at B. The overhang's
moment also bends the span between the bearings, which tilts the shaft at B,
and the overhang turns with it as a rigid arm. The two parts add.

**A deflection formula is a sizing equation.** Every case has the form
$y = (\text{number})\,F l^3/(EI)$ or $(\text{number})\,q l^4/(EI)$. Set $y$ to
its limit and solve for whatever you are choosing: $I$ (the section), $l$ (the
support spacing) or $E$ (the material). Then check the stress in the part you
chose. Whichever requirement needs the larger part sets its size; for long,
light frames it is usually stiffness.

## The equations

**Tangent extension.** A cantilever of length $l$ with a downward force $F$ at
distance $a$ from the wall:

$$
y_{\text{tip}} = y_a + \theta_a (l - a) = -\frac{F a^2 (3l - a)}{6EI}
$$

where $y_a = -F a^3/(3EI)$ and $\theta_a = -F a^2/(2EI)$ are the deflection
and slope under the force (the end-force case with $l$ replaced by $a$).

**Overhang.** Simple supports A and B a span $l$ apart, and a downward force
$F$ at the end C of an overhang of length $a$ beyond B:

$$
\theta_B = -\frac{F a\, l}{3EI}
$$

$$
y_C = \theta_B\, a - \frac{F a^3}{3EI} = -\frac{F a^2 (l + a)}{3EI}
$$

The first term is the rigid rotation of the overhang with the tilt at B, the
second the overhang bending as a cantilever. This is the simple-supports,
overhanging-load case of [Table A-9][TA-9].

**Sizing to a limit.** For a required deflection limit $y_{\text{allow}}$ (a
magnitude), and a case written as $|y| = \beta\,F l^3/(EI)$ with $\beta$ the
case's number:

$$
I_{\text{req}} = \frac{\beta\, F l^3}{E\, y_{\text{allow}}}
$$

Symbols: $F$ point force (N), $a$ distance (mm), $l$ length or span (mm), $E$
modulus (MPa), $I$ second moment of area (mm⁴), $y$ deflection (mm, positive
up), $\theta$ slope (rad), $\beta$ the case's number, such as $1/3$ or
$1/48$.

**When they apply.** The same conditions as L11: linear elastic, small slopes,
slender members, and supports that do not move.

## Example 1: the overhung impeller of a centrifugal pump

![CAD model of a centrifugal-pump shaft: a coupling at the left end, bearings A and B 200 mm apart, and an impeller overhanging bearing B by 120 mm](figures/l12-ex1-pump.png)

*Overhung pump shaft. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l12-ex1-pump.step)).*

**Given.** A solid steel shaft, $d = 30$ mm, runs in bearings A and B,
$l = 200$ mm apart, which act as simple supports. The impeller is centered
$a = 120$ mm beyond B, and the water pushes it sideways with $F = 600$ N.
$E = 207$ GPa. Between the impeller and the casing is a wear ring with a radial
clearance of 0.25 mm. Bearing B tolerates a misalignment of 0.001 rad
(supplied value).

**Find.** How far the impeller moves sideways, how much of the clearance that
uses, and whether bearing B tolerates its tilt.

![The overhanging shaft split into two parts: the span AB bending under the moment at B, which tips the overhang by theta_B and moves C 0.070 mm, and the overhang bending as a cantilever from B, which moves C 0.042 mm](figures/l12-ex1-pump-superposition.png)

*The two parts of the impeller's deflection. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. $I = \dfrac{\pi d^4}{64} = \dfrac{\pi (30)^4}{64} = 39\,761\ \text{mm}^4$ and
   $EI = 8.230 \times 10^9\ \text{N mm}^2$.
2. Reactions, from moments about B and then about A: $R_A = F a/l = 360$ N
   (down) and $R_B = F(l + a)/l = 960$ N (up).
3. Tilt at B from the moment $F a$ bending the span:
   $\theta_B = -\dfrac{F a\, l}{3EI} = -\dfrac{(600)(120)(200)}{3(8.230 \times 10^9)} = -5.83 \times 10^{-4}\ \text{rad}$.
4. Rigid rotation of the overhang:
   $\theta_B\, a = (-5.83 \times 10^{-4})(120) = -0.070\ \text{mm}$.
5. Overhang bending as a cantilever from B:
   $-\dfrac{F a^3}{3EI} = -\dfrac{(600)(120)^3}{3(8.230 \times 10^9)} = -0.042\ \text{mm}$.
6. Sum: $y_C = -0.112$ mm, the same as $-F a^2(l + a)/(3EI)$.
7. **Critical result: the impeller moves 0.112 mm, 45 percent of the 0.25 mm
   clearance, and bearing B tilts 0.00058 rad, inside its 0.001 rad.** The span
   term is the larger one, so spreading the bearings
   farther apart would make it worse; shortening the overhang helps most,
   because $y_C$ grows with $a^2$.

## Example 2: sizing the gantry beam of a computer-controlled router

![CAD model of the gantry of a computer-controlled router: two uprights on floor rails 1200 mm apart, a square aluminum beam between them, and a spindle carriage on two bearing blocks at midspan](figures/l12-ex2-gantry.png)

*The router's gantry with the spindle carriage at midspan. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l12-ex2-gantry.step)).*

**Given.** The gantry beam spans $l = 1200$ mm between the two uprights;
treat it as simply supported. The spindle carriage rides on two bearing blocks
100 mm apart, and the carriage's weight plus the largest downward cutting force
total $F = 300$ N, shared equally by the blocks. The tool may move no more
than 0.05 mm. Three square aluminum tubes are in stock: 80 × 80 × 4,
100 × 100 × 5 and 120 × 120 × 6 mm (side × side × wall), with $E = 69$ GPa.

**Find.** The lightest tube that meets the limit, and whether stiffness or
strength decides it.

![Left: the gantry beam on simple supports with 150 N at 550 and 650 mm from A. Right: midspan deflection of the three tubes, 0.132, 0.054 and 0.026 mm, against the 0.05 mm limit](figures/l12-ex2-gantry-loads.png)

*Loading of the beam and the deflection of each tube. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. The worst case is the carriage at midspan: two forces of $F/2 = 150$ N at
   $a = (1200 - 100)/2 = 550$ mm from each support.
2. Each block's force, $F/2$, at distance $a$ from the nearer support of a
   simple span, deflects the midspan by $(F/2)\,a (3l^2 - 4a^2)/(48EI)$ (the
   simple-supports, intermediate-load case of [Table A-9][TA-9], read at
   $x = l/2$). Both forces together:
   $|y_{\text{mid}}| = \dfrac{F a\,(3l^2 - 4a^2)}{48EI} = \dfrac{(300)(550)\left[3(1200)^2 - 4(550)^2\right]}{48EI} = \dfrac{1.069 \times 10^{10}\ \text{N mm}^3}{EI}$.
3. Required: $I_{\text{req}} = \dfrac{1.069 \times 10^{10}}{(69\,000)(0.05)} = 3.10 \times 10^6\ \text{mm}^4$.
4. A square tube of side $s$ and wall $t$ has $I = \dfrac{s^4 - (s - 2t)^4}{12}$:
   $1.174 \times 10^6$, $2.866 \times 10^6$ and $5.943 \times 10^6\ \text{mm}^4$,
   which deflect 0.132, 0.054 and 0.026 mm.
5. The 100 mm tube misses by 8 percent; the 120 × 120 × 6 tube passes with
   half the allowed deflection.
6. Strength: the largest moment is $(F/2)\,a = 82.5$ N m, so
   $\sigma = Mc/I = (82\,500)(60)/(5.943 \times 10^6) = 0.83$ MPa.
7. **Critical result: the 120 × 120 × 6 tube, chosen by stiffness.** Its
   bending stress is under 1 MPa, hundreds of times below the yield strength
   of any structural aluminum, so a beam sized for strength alone would be
   far too flexible to cut accurately.

The beam's own weight is left out: its sag does not change as the carriage
moves, and surfacing the machine's bed with its own spindle cuts it out.

## Check yourself

**1.** A cantilevered bracket 300 mm long carries its load 200 mm from the
wall. How much farther does the tip drop than the point under the load?

??? note "Answer"
    From the tangent extension, $y_{\text{tip}}/y_a = (3l - a)/(2a) = (900 - 200)/400 = 1.75$.
    The tip drops 75 percent more than the point under the load, along a
    straight line from it.

**2.** The router in Example 2 is rebuilt with a 2400 mm span and the same
120 × 120 × 6 tube. Does it still meet the limit?

??? note "Answer"
    No. With $a = (2400 - 100)/2 = 1150$ mm the numerator becomes
    $8.62 \times 10^{10}$ N mm³, about 8 times larger (close to $2^3$, since
    the carriage sits near midspan), so the tool moves 0.210 mm, four times
    the limit.

**3.** Suppose a dial gauge sits at the midspan of an acrylic beam, 25 mm
wide and 6 mm deep, on simple supports 400 mm apart, under 10 N at midspan.
Predict the reading with $E = 3.2$ GPa, and its range over the handbook values
of acrylic, $E = 2.8$ to 3.3 GPa.

??? note "Answer"
    $I = bh^3/12 = (25)(6)^3/12 = 450\ \text{mm}^4$. With $E = 3.2$ GPa,
    $|y| = F l^3/(48EI) = (10)(400)^3/[48(3200)(450)] = 9.26$ mm. Deflection
    is proportional to $1/E$, so the handbook range alone moves it from
    8.98 mm (3.3 GPa) to 10.58 mm (2.8 GPa). Check the depth, which counts
    cubed, the span and the load before blaming the model.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Tangent extension | $y_{\text{tip}} = y_a + \theta_a (l - a) = -\dfrac{F a^2 (3l - a)}{6EI}$ | cantilever with the force short of the tip | $M = 0$ beyond the force |
| Tilt at a support from an overhang | $\theta_B = -\dfrac{F a\, l}{3EI}$ | rotation of the shaft at bearing B | simple supports, force at the overhang's end |
| Overhang deflection | $y_C = -\dfrac{F a^2 (l + a)}{3EI}$ | how far the overhung end moves | same |
| Midspan, force off center | $\lvert y_{\text{mid}} \rvert = \dfrac{F a (3l^2 - 4a^2)}{48EI}$ | sag at midspan from a force $F$ at $a$ from the nearer support, or from two forces $F/2$ at $a$ from each support | simple supports, $a \le l/2$ |
| Sizing to a limit | $I_{\text{req}} = \dfrac{\beta\, F l^3}{E\, y_{\text{allow}}}$ | the smallest section that meets a deflection limit | any case written as $\beta F l^3/(EI)$ |
| Hollow square section | $I = \dfrac{s^4 - (s - 2t)^4}{12}$ | $I$ of a square tube | side $s$, wall $t$ |

All of them rest on L11's moment-curvature relation and superposition, and
apply under the same conditions: linear elastic, small slopes, slender
members.

<!-- shigley-links -->
[F4-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/18[data-uuid-30a43377afbd483fbbc4e96f50b0703b]/6[data-uuid-d55d2f7144ce4dbeb34d671770926bc0]/4/2[data-uuid-3bd3837b4533405ea02fdff69e545c20]/4/3:22[ly%20%2Cdis]
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[X4-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]
[X4-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]
