# L11: Deflection by integration and superposition

**Pre-class (required):** step through the
[L11 presentation](slides/l11-deflection-pre-class.html){target=_blank} and read
Shigley [§4-1, p. 180][S4-1], [§4-3, p. 182][S4-3] and [§4-5, p. 187][S4-5].
Section 4-6 (singularity functions) is not used in this course.

## What you already know

From mechanics of materials, a bar stretches $\delta = Fl/(AE)$ and a shaft
twists $\theta = Tl/(GJ)$ ([Shigley §4-2, p. 181][S4-2]), and integrating a
beam's bending moment twice gives its deflection. [Week 2](../week-02/index.md)
found the bending moment $M(x)$ along a part, and
[Week 3](../week-03/index.md) turned it into the stress $Mc/I$ at one
section. This lecture recaps the integration, with Shigley's worked
[Example 4-1, p. 184][X4-1], and spends its examples on the other question a
designer has to answer about the same part: **how far does it move, and is
that too far?**

## The idea: stiffness is a requirement of its own

A part can be strong enough and still fail at its job because it moves too
far. A shaft that sags lets its gears separate and tilts its bearings; a
boring bar that deflects cuts an undersized hole; a shelf that sags looks
broken. Shigley [§7-5, p. 403][S7-5] lists the deflections and slopes that
gears and bearings typically tolerate, and they are small: often tenths of
a millimeter and thousandths of a radian.

The stiffness of a part is its **spring rate**, the force per unit
deflection, $F/y$ ([§4-1, p. 180][S4-1]). A bending stress depends on the moment at
one section, but a deflection adds up the bending along the whole length. That
is why deflection grows faster with length than stress does: for a point
force, stress grows with $l$ and deflection with $l^3$. Long, slender parts
are usually sized by stiffness.

## The integration, recapped

Mechanics of materials found a beam's deflection by integrating its bending
moment twice, and Shigley does the same in [§4-3, p. 182][S4-3] and worked
[Example 4-1, p. 184][X4-1]. The moment sets the curvature at each section,
one integral gives the slope, a second gives the deflection, and the supports
fix the two constants of integration. The box keeps the relations for
reference. Example 1 uses them, because a roller's crown needs its whole
deflected shape.

!!! note "Reference: moment, slope and deflection"

    For a beam that stays elastic and bends through small slopes, the moment
    at each section sets the curvature there, Shigley [Eq. (4-12)][E4-12]
    ([§4-3, p. 182][S4-3]):

    $$
    \frac{d^2 y}{dx^2} = \frac{M}{EI} \qquad \text{(Shigley Eq. (4-12))}
    $$

    $$
    EI\,\theta = EI\,\frac{dy}{dx} = \int M\,dx + C_1
    $$

    $$
    EI\,y = \iint M\,dx\,dx + C_1 x + C_2
    $$

    Here $y$ is the deflection (mm, positive upward, so a sag is negative),
    $\theta = dy/dx$ the slope of the beam (rad), $M$ the bending moment (N mm,
    Shigley's sign convention on the [notation page](../../course/notation.md)),
    $E$ the modulus of elasticity (MPa), $I$ the second moment of area of the
    section about its neutral axis (mm⁴), $EI$ the flexural rigidity (N mm²), and
    $C_1$ and $C_2$ constants of integration. This $\theta$ is a beam's slope, not
    the angle of twist of a shaft; the subscript names the point, as in
    $\theta_A$.

    **Boundary conditions.** Each support stops a motion:

    - a fixed end has $y = 0$ and $\theta = 0$;
    - a pin or a roller has $y = 0$;
    - where the formula for $M(x)$ changes (at a point force), $y$ and $\theta$
      are the same on both sides.

    **When it applies.** The material is linear elastic, the slopes are small
    ($\theta^2 \ll 1$), and the beam is slender (length more than about ten times
    its depth), so the deflection caused by transverse shear is negligible.

## Superposition: add standard cases

Under the conditions in the box, deflection is linear in the loads. The deflection
under several loads is the sum of the deflections each causes alone
([§4-5, p. 187][S4-5]):

$$
y = y_1 + y_2 + \cdots
$$

Shigley [Table A-9, p. 1047][TA-9] gives $y(x)$ and the reactions for common
beams, so a beam built from those cases needs no integration. Add values at
the same point, in the same direction, with their signs, and use cases with
the same supports. The cases used in L11 to L13, with $F$ the size of a downward
point force and $q$ the load intensity, negative downward (Table A-9 writes a
downward uniform load as $w = -q$):

| Beam and load | Deflection | Slope |
|---|---|---|
| Cantilever, force $F$ at the free end | $y_{\max} = -\dfrac{F l^3}{3EI}$ | $\theta_{\text{tip}} = -\dfrac{F l^2}{2EI}$ |
| Cantilever, uniform $q$ | $y_{\max} = \dfrac{q l^4}{8EI}$ | $\theta_{\text{tip}} = \dfrac{q l^3}{6EI}$ |
| Simple supports, uniform $q$ | $y_{\max} = \dfrac{5 q l^4}{384 EI}$ | $\theta_A = \dfrac{q l^3}{24EI}$ |
| Simple supports, force $F$ at midspan | $y_{\max} = -\dfrac{F l^3}{48EI}$ | $\theta_A = -\dfrac{F l^2}{16EI}$ |

**Choosing the method.** Integrate when you need the whole curve $y(x)$ or
when no table case matches the load. Superpose when the table cases build the
beam and you need $y$ or $\theta$ at a few points.

A pool noodle, loaded as a cantilever, on simple supports and with both ends
fixed, shows how the supports change the deflected shape; the
[pool-noodle tutorial](../../pool-noodle-deflection/index.html)
describes the setup (optional).

## Example 1: crowning a laminator's nip roller

![CAD model of the nip rollers of a laminating machine: a solid 40 mm lower roller running in pillow-block bearings A and B, with the upper roller pressing on it along its whole length](figures/l11-ex1-roller.png)

*Nip rollers of a laminating machine. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l11-ex1-roller.step)).*

**Given.** The lower roller is solid steel, $d = 40$ mm, and runs in bearings
A and B, $l = 500$ mm apart, which act as simple supports. The upper roller
presses on it with 2.0 kN spread evenly along the nip, the 500 mm line where
the two rollers touch. $E = 207$ GPa. The bearings tolerate a misalignment of
0.001 rad (supplied value; Shigley's Table 7-2, in [§7-5, p. 403][S7-5],
lists typical limits by bearing type).

**Find.** The deflected shape $y(x)$, the sag at midspan, and whether the
bearings tolerate the slope at their ends. The roller is ground with a crown, slightly fatter in the middle, so
that under load the nip presses evenly along its length; the crown has to
follow the deflected shape.

![Loading diagram of the roller with a 4.0 N/mm downward load over 500 mm and 1.0 kN reactions at A and B, and its deflection curve, lowest at midspan at -0.125 mm, with the end slope marked at A](figures/l11-ex1-roller-curve.png)

*Loading and deflection curve of the roller. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Load intensity: $q = -2000\ \text{N}/500\ \text{mm} = -4.0\ \text{N/mm}$.
   By symmetry $R_A = R_B = 1.0\ \text{kN}$.
2. Moment at a cut $x$ from A: $M = R_A x + \dfrac{q x^2}{2} = \dfrac{q}{2}\left(x^2 - l x\right)$,
   positive (sagging) along the span because $q < 0$.
3. Integrate twice:
   $EI\,\theta = \dfrac{q}{2}\left(\dfrac{x^3}{3} - \dfrac{l x^2}{2}\right) + C_1$ and
   $EI\,y = \dfrac{q}{2}\left(\dfrac{x^4}{12} - \dfrac{l x^3}{6}\right) + C_1 x + C_2$.
4. $y(0) = 0$ gives $C_2 = 0$; $y(l) = 0$ gives $C_1 = \dfrac{q l^3}{24}$. So
   $y(x) = \dfrac{q x \left(x^3 - 2 l x^2 + l^3\right)}{24 EI}$.
5. $I = \dfrac{\pi d^4}{64} = \dfrac{\pi (40\ \text{mm})^4}{64} = 125\,664\ \text{mm}^4$,
   and $EI = (207\,000\ \text{MPa})(125\,664\ \text{mm}^4) = 2.601 \times 10^{10}\ \text{N mm}^2$.
6. At midspan, $x = l/2$:
   $y_{\max} = \dfrac{5 q l^4}{384 EI} = \dfrac{5(-4.0)(500)^4}{384\,(2.601 \times 10^{10})} = -0.125\ \text{mm}$.
7. At bearing A, $x = 0$:
   $\theta_A = \dfrac{C_1}{EI} = \dfrac{q l^3}{24 EI} = \dfrac{(-4.0)(500)^3}{24\,(2.601 \times 10^{10})} = -8.01 \times 10^{-4}\ \text{rad}$,
   and $+8.01 \times 10^{-4}$ rad at B.
8. **Critical result: a crown of 0.125 mm at midspan**, shaped like $y(x)$, and
   a tilt of 0.0008 rad at each bearing, 20 percent inside the bearings'
   0.001 rad. Strength is not what limits this
   roller: the largest moment, $-q l^2/8 = 125$ N m, gives only
   $\sigma = Mc/I = 19.9$ MPa.

Step 6 is the simple-supports, uniform-load case of
[Table A-9][TA-9], a second check on the integration.

## Example 2: the boom of a pillar jib crane

![CAD model of a pillar jib crane: a round pillar on a base plate, a 160 by 80 mm rectangular tube boom reaching 3000 mm from the pillar, and an electric chain hoist hanging at its tip with a 1.5 kN load](figures/l11-ex2-jib.png)

*Pillar jib crane with its hoist at the end of the boom. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l11-ex2-jib.step)).*

**Given.** The boom is a steel rectangular tube, 160 mm tall, 80 mm wide,
with a 5 mm wall, reaching $l = 3.0$ m from the pillar. Treat it as a
cantilever fixed at a rigid pillar. The hoist and its rated load put
$F = 1.5$ kN on the tip. Steel: $E = 207$ GPa and density 7850 kg/m³. The
crane maker limits the tip deflection to $l/250$.

**Find.** The tip deflection under the rated load and the boom's own weight,
and whether it meets the limit.

![Superposition of two cantilever cases: the 1.5 kN tip force gives -8.56 mm at the tip, the 0.177 N/mm own weight gives -1.14 mm, and both together give -9.70 mm](figures/l11-ex2-jib-superposition.png)

*The two cases and their sum. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Section: $I = \dfrac{b h^3 - (b - 2t)(h - 2t)^3}{12} = \dfrac{80(160)^3 - 70(150)^3}{12} = 7.619 \times 10^6\ \text{mm}^4$,
   with $b$ the width, $h$ the height and $t$ the wall.
2. Own weight as a uniform load: $A = 80(160) - 70(150) = 2300\ \text{mm}^2$, so
   $q = -\rho g A = -(7850)(9.81)(2300 \times 10^{-6}) = -177\ \text{N/m} = -0.177\ \text{N/mm}$.
3. Tip force alone (cantilever, end force):
   $y_1 = -\dfrac{F l^3}{3EI} = -\dfrac{(1500)(3000)^3}{3(207\,000)(7.619 \times 10^6)} = -8.56\ \text{mm}$.
4. Own weight alone (cantilever, uniform load):
   $y_2 = \dfrac{q l^4}{8EI} = \dfrac{(-0.177)(3000)^4}{8(207\,000)(7.619 \times 10^6)} = -1.14\ \text{mm}$.
5. Both act on the same cantilever, so $y_{\text{tip}} = y_1 + y_2 = -9.70\ \text{mm}$.
6. **Critical result: 9.70 mm at the tip, inside the limit of
   $l/250 = 12.0$ mm.** The boom's own weight adds 1.14 mm, 12 percent of the
   total and half of the 2.30 mm margin.

## Check yourself

**1.** To save weight, the laminator maker makes the roller of Example 1 a
tube, 40 mm outside and 30 mm inside, with the same nip load. What crown does
it need?

??? note "Answer"
    $I = \pi(40^4 - 30^4)/64 = 85\,903\ \text{mm}^4$. Deflection is
    proportional to $1/I$, so the crown grows to
    $0.125 \times 125\,664/85\,903 = 0.183$ mm. The tube has 44 percent of the
    solid roller's material and keeps 68 percent of its $I$.

**2.** The same crane is built with a 2.0 m boom of the same tube. What is
the tip deflection?

??? note "Answer"
    The tip-force part scales with $l^3$ and the own-weight part with $l^4$:
    $8.56 (2/3)^3 = 2.54$ mm and $1.14 (2/3)^4 = 0.225$ mm, so 2.76 mm in
    all. Shortening the boom by a third cuts the deflection by more than
    two thirds.

**3.** Which two conditions fix $C_1$ and $C_2$ for a cantilever, and which two
for a beam on simple supports? Why does $M = 0$ at a pin not help?

??? note "Answer"
    Cantilever: $y = 0$ and $\theta = 0$ at the fixed end. Simple supports:
    $y = 0$ at each support. $M = 0$ at a pin is already built into $M(x)$
    through the reactions; it is a condition on $d^2y/dx^2$, so it says
    nothing about $C_1$ or $C_2$.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Spring rate, §4-1 | $\dfrac{F}{y}$ | stiffness of a part, N/mm | linear elastic |
| Moment-curvature, Eq. (4-12) | $\dfrac{d^2y}{dx^2} = \dfrac{M}{EI}$ | deflection from $M(x)$ by integrating twice | linear elastic, small slopes, slender beam |
| Slope | $\theta = \dfrac{dy}{dx}$ | tilt at a bearing or gear | same |
| Superposition, §4-5 | $y = y_1 + y_2 + \cdots$ | adding Table A-9 cases | same, with the same supports in every case |
| Cantilever, end force | $y_{\max} = -\dfrac{F l^3}{3EI}$ | tip deflection | Table A-9; $F$ downward |
| Cantilever, uniform load | $y_{\max} = \dfrac{q l^4}{8EI}$ | tip deflection | Table A-9; $q < 0$ downward |
| Simple supports, uniform load | $y_{\max} = \dfrac{5 q l^4}{384 EI}$, $\theta_A = \dfrac{q l^3}{24EI}$ | sag and end slope | Table A-9; $q < 0$ downward |
| Simple supports, center force | $y_{\max} = -\dfrac{F l^3}{48EI}$ | sag at midspan | Table A-9; $F$ downward |

Symbols: $y$ deflection (mm, positive up), $\theta$ slope (rad), $M$ bending
moment (N mm), $E$ modulus of elasticity (MPa), $I$ second moment of area
(mm⁴), $F$ point force (N), $q$ load intensity (N/mm, negative downward), $l$
length (mm).

<!-- shigley-links -->
[E4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/38[data-uuid-641d9ef651f44116b8e0ffae45b9796d]/2[data-uuid-bdb9ee0a5eeb4ba6b2c5a94add010600]/2[data-uuid-9dec9177152a437b99a8816098e5127f]/2/6/4[data-uuid-2d1c800f0ba845e4a0ce706291bd92d4]
[S4-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4
[S4-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/168[data-uuid-0f9d708f4a3f42d8852d3a6762e20f19]!/4/2[data-uuid-fb3f960131214b679126d881d15fd9b5]/8[data-uuid-06ab1fd1358e4b6faac03bcae660bccc]/11:62[ing%2C%20co]
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[S7-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/288[data-uuid-4b8cc6ed97ee414089cdf1682d891bab]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[X4-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]
