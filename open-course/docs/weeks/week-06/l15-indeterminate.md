# L15: Statically indeterminate members

**Pre-class (required):** step through the
[L15 presentation](slides/l15-indeterminate-pre-class.html){target=_blank}
and read Shigley [§4-10, p. 212][S4-10], statically indeterminate problems,
with its worked Examples 4-14 and 4-15 (no link available), and
[§3-17, p. 145][S3-17], temperature effects.

## What you already know

Statics gives one equation for a bar loaded only along its axis (the forces
along it balance), two for a beam with transverse forces and moments in one
plane (forces across it and moments), and three for a general planar free
body. Every reaction so far has come from those equations
alone. [L11](../week-05/l11-deflection.md) and
[L12](../week-05/l12-deflection-design.md) found deflections once the
reactions were known; this lecture uses a deflection to find a reaction.

## The idea: one support too many, and the shape that pays for it

**Count first.** If a member has more unknown reactions than statics has
equations, it is statically indeterminate, and the difference is the number
of extra conditions needed. A shaft in three bearings in a line, a bar fixed
at both ends, a beam built in at one end and propped at the other: each has
one reaction more than statics can find.

**The extra condition is about shape.** The supports do not just push; they
hold the member at fixed points. Remove one support (the redundant one) and
the member deflects there. Put back the force that support carries, and
choose its size so that the deflection at the support is what the support
allows: zero for a rigid support, or the support's own give for a flexible
one. That condition is compatibility.

**Stiffness decides who carries the load.** In a determinate member, the
reactions follow from the loads and the geometry alone. In an indeterminate
one, a stiffer path takes more of the load. That cuts both ways: a third
bearing shares a shaft's load, but it also fights any misalignment, and two
bearings that both hold a shaft axially fight its thermal growth.

## The equations

**The method.**

1. Draw the free body and count the unknowns against the equations of
   statics.
2. Choose a redundant reaction and remove its support.
3. Find the deflection at that point from the loads, and the deflection per
   unit of the redundant force, using [Table A-9, p. 1047][TA-9] cases or
   integration.
4. Write compatibility: the two deflections add to what the support allows.
   Solve for the redundant force, then finish the reactions with statics.

**Axial members.** A bar of length $l$, area $A$ and modulus $E$ under an
axial force $F$ changes length by $\delta = F l/(AE)$
([§4-2, p. 181][S4-2]), so it acts as a spring of stiffness
$k = AE/l$. Free to grow, a bar warmed by $\Delta T$ lengthens by
$\delta = \alpha\, \Delta T\, l$, where $\alpha$ is the coefficient of
thermal expansion ([§3-17, p. 145][S3-17]). Held rigidly at both ends, it
cannot grow, and the stress is

$$
\sigma = -E \alpha\, \Delta T,
$$

compressive for a rise in temperature and independent of the length and the
area. If the supports give, the shaft and its supports act as springs in
series: the free growth is shared between squeezing the shaft back and
stretching the supports, so

$$
\delta = \alpha\, \Delta T\, l = \frac{F}{k_s} + \frac{F}{k_h}, \qquad
F = \frac{\alpha\, \Delta T\, l}{1/k_s + 1/k_h},
$$

with $k_s = AE/l$ for the shaft and $k_h$ for whatever holds its ends.

**Beams.** For a beam built in at one end and supported at the other, under a
force $F$ at midspan, removing the end support and writing compatibility
gives the support force

$$
R = \frac{5F}{16},
$$

whatever $E$, $I$ and $l$ are, as long as the beam is uniform. Table A-9 lists
this case and the uniform-load one under fixed and simple supports, and the
beam built in at both ends under fixed supports; use them to check a
compatibility solution, not to replace it.

A propped-cantilever ruler, clamped at one end and resting on a support at
the other, shows what the redundant support does to the deflected shape; the
rig is in the [ruler buckling tutorial](../../ruler-buckling/index.html)
(optional).

## Example 1: a shaft held axially at both bearings

![CAD model of a 40 mm steel shaft in two ball bearings 400 mm apart in one housing, with each bearing held between a shoulder on the shaft and a cover on the housing](figures/l15-ex1-shaft.png)

*Shaft located axially at both bearings. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l15-ex1-shaft.step)).*

**Given.** A solid steel shaft, $d = 40$ mm, runs in two ball bearings
$l = 400$ mm apart, and both bearings hold it axially. In service the shaft
runs $\Delta T = 30$ °C warmer than the housing. Take
$\alpha = 12 \times 10^{-6}$ per °C and $E = 207$ GPa for the shaft. The
housing, its covers and the bearings together act as a spring of
$k_h = 100$ kN/mm along the shaft axis.

**Find.** The axial force on the bearings and the stress in the shaft, first
with a perfectly rigid housing and then with the given one.

**Assumptions.** The shaft was assembled with no axial preload. The housing
stays at its assembly temperature. The axial stiffness $k_h$ is an estimate;
the answer depends on it directly, so the sensitivity is checked below.

**Solution.**

1. Free body: the shaft is pushed by both bearings and nothing else acts
   along its axis, so statics says only that the two bearing forces are
   equal. Their size needs compatibility.
2. Free growth: $\delta = \alpha\, \Delta T\, l = (12 \times 10^{-6})(30)(400) = 0.144$ mm.
3. Rigid housing: the shaft is held at its cold length, so
   $\sigma = -E \alpha\, \Delta T = -(207\,000)(12 \times 10^{-6})(30) = -74.5$ MPa,
   and with $A = \pi d^2/4 = 1257\ \text{mm}^2$, the force on each bearing is
   $F = 74.5 \times 1257 = 93.6$ kN.
4. Real housing: the shaft's stiffness is
   $k_s = AE/l = (1257)(207\,000)/400 = 650$ kN/mm, so
   $F = \dfrac{0.144}{1/650\,310 + 1/100\,000} = 12\,480\ \text{N} = 12.5\ \text{kN}$
   and $\sigma = -12\,480/1257 = -9.93$ MPa.
5. Where the growth went: the housing stretches $F/k_h = 0.125$ mm and the
   shaft is squeezed back $F/k_s = 0.019$ mm, which add to 0.144 mm.
6. **Critical result: 12.5 kN of thrust on each bearing and $-9.9$ MPa in
   the shaft.** The stress is small. The thrust is the problem: it is a load
   no one designed the bearings for, and it appears every time the machine
   warms up. The usual fix is to locate the shaft axially at one bearing only
   and let the other slide in its housing, so the shaft grows freely and the
   thrust falls to the friction of the sliding bearing.

![Left: the shaft and the housing as two springs in series, 650 and 100 kN/mm, sharing the 0.144 mm free growth as 0.019 mm of shaft shortening and 0.125 mm of housing stretch. Right: the bearing thrust, 93.6 kN with a rigid housing and 12.5 kN with the real one](figures/l15-ex1-springs.png)

*The shaft and housing as springs in series. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The force lies between zero (a housing of no stiffness) and
the rigid-housing 93.6 kN, and because $k_h$ is the softer spring, nearly all
of the growth goes into the housing. Doubling $k_h$ to 200 kN/mm raises the
thrust to 22.0 kN, so the estimate of $k_h$ matters; locating the shaft at
one bearing only removes the question.

## Example 2: a lathe bar in a chuck and a tailstock center

![CAD model of a lathe set-up: a 25 mm bar gripped in a three-jaw chuck, supported 400 mm away by a tailstock center, with a cutting tool at midspan pushing it with 300 N](figures/l15-ex2-chuck.png)

*Bar held in a chuck and a tailstock center. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l15-ex2-chuck.step)).*

**Given.** The bar of L14, Example 2 ($d = 25$ mm, steel,
$EI = 3.969 \times 10^9\ \text{N mm}^2$) is now gripped in a three-jaw chuck,
which acts as a built-in end, and supported $l = 400$ mm away by a tailstock
center, a simple support. The tool is at midspan, $a = 200$ mm from the chuck,
and pushes the bar away with $F = 300$ N.

**Find.** The force on the tailstock center, and how far the bar moves under
the tool, compared with turning between centers and with the chuck alone.

**Assumptions.** The chuck holds the bar rigidly in position and in slope,
and the tailstock center does not move.

**Solution.**

1. Count: the chuck gives a force and a moment, the tailstock a force, so
   three unknowns against two equations of statics. One compatibility
   condition is needed.
2. Remove the tailstock. The bar is a cantilever with $F$ at $a = 200$ mm, and
   its free end moves
   $\dfrac{F a^2 (3l - a)}{6EI} = \dfrac{(300)(200)^2(1000)}{6(3.969 \times 10^9)} = 0.5039\ \text{mm}$.
3. A force $R$ at the free end moves it back by $R l^3/(3EI)$, which is
   $5.375 \times 10^{-3}$ mm per newton.
4. Compatibility, the tailstock end does not move:
   $R = 0.5039/(5.375 \times 10^{-3}) = 93.75$ N, which is $5F/16$.
5. Statics finishes the reactions: the chuck carries $F - R = 206.25$ N and a
   moment $F a - R l = 60\,000 - 37\,500 = 22\,500$ N mm, or 22.5 N m.
6. Under the tool, the cantilever moves $F a^3/(3EI) = 0.2016$ mm under $F$,
   and $R$ pulls that point back by
   $R a^2 (3l - a)/(6EI) = 0.1575$ mm, so the net movement is
   $0.2016 - 0.1575 = 0.0441$ mm.
7. **Critical result: the tailstock center carries 93.75 N, and the bar moves
   0.044 mm under the tool, 0.44 times the 0.101 mm between centers and less
   than a quarter of the 0.202 mm with the chuck alone.** Doubled, those
   movements are the diameter errors at midspan: 0.088 mm with the chuck and
   tailstock, against 0.202 mm between centers and 0.403 mm in the chuck
   alone.

![Deflection along the bar for three set-ups with the tool at midspan: chuck only, 0.202 mm at the tool; between centers, 0.101 mm; chuck and tailstock center, 0.044 mm](figures/l15-ex2-supports.png)

*How the supports change the deflection under the tool. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The tailstock center carries less than half of $F$,
though it is as far from the tool as the chuck is: the chuck also holds the
slope at its end, so it is the stiffer support and takes more of the load.
Adding a support can only reduce the deflection, and 0.044 mm is below both
the 0.101 mm and the 0.202 mm.

## Check yourself

**1.** The housing in Example 1 is made twice as stiff, $k_h = 200$ kN/mm.
What happens to the bearing thrust?

??? note "Answer"
    It rises to $F = 0.144/(1/650\,310 + 1/200\,000) = 22.0$ kN. Against
    thermal growth, a stiffer housing is worse; only removing the second
    axial location removes the thrust.

**2.** In Example 2, would a longer bar of the same diameter, with the tool
still at midspan, or a stiffer material, change the share of $F$ that goes to
the tailstock center?

??? note "Answer"
    No. Both deflections in the compatibility equation are proportional to
    $1/(EI)$ and to the cube of a length, so $E$, $I$ and $l$ cancel, and the
    tailstock takes $5/16$ of a midspan force for any uniform bar. The
    deflections change; the share does not.

**3.** A long shaft runs in three bearings in a line, loaded by transverse
forces. How many unknown bearing forces are there, how many equations does
statics give, and what is the extra condition?

??? note "Answer"
    Three unknown forces against two equations (forces and moments in the
    plane), so one extra condition: the shaft's deflection at the middle
    bearing equals whatever that bearing allows, zero if it is rigid and in
    line with the other two. A middle bearing set slightly out of line adds a
    force that no load asked for.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Axial stiffness | $k = \dfrac{AE}{l}$ | a bar as a spring | uniform bar, elastic |
| Free thermal growth | $\delta = \alpha\, \Delta T\, l$ | how much a part tries to grow | uniform temperature change |
| Fully restrained thermal stress | $\sigma = -E \alpha\, \Delta T$ | stress when growth is prevented | rigid supports, elastic |
| Springs in series | $F = \dfrac{\alpha\, \Delta T\, l}{1/k_s + 1/k_h}$ | force when the supports give | shaft and supports elastic |
| Compatibility | $y_{\text{loads}} + y_{\text{redundant}} = y_{\text{support}}$ | the extra equation | one redundant support |
| Propped cantilever, midspan force | $R = \dfrac{5F}{16}$ | force on the propped end | uniform beam, built-in other end |

<!-- shigley-links -->
[S3-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/154[data-uuid-5718136b54104776b4bd39fb8114bae2]!/4
[S4-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/184[data-uuid-7f15680a0f2d4c59a3d2c6d3739135a5]!/4
[S4-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/168[data-uuid-0f9d708f4a3f42d8852d3a6762e20f19]!/4/2[data-uuid-fb3f960131214b679126d881d15fd9b5]/8[data-uuid-06ab1fd1358e4b6faac03bcae660bccc]/11:62[ing%2C%20co]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
