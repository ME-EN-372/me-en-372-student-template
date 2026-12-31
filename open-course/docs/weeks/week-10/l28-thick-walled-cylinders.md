# L28: Thick-walled cylinders

**Pre-class (required):** step through the
[L28 presentation](slides/l28-thick-walled-cylinders-pre-class.html){target=_blank}
and read Shigley [§3-14, p. 138][S3-14] on thick-walled cylinders.

## What you already know

L27 found the stresses in a thin wall from two cuts, and showed that in a
thick wall the hoop stress is largest at the bore while the radial stress
there equals $-p_i$. In Week 6, [L16](../week-06/l16-von-mises.md) turned
three principal stresses into one von Mises stress $\sigma'$ by the
distortion-energy theory ([Shigley §5-5, p. 261][S5-5]). This lecture finds the stresses at every
radius of a thick wall, under pressure inside, outside or both, and asks:
**what does a thicker wall buy?**

## The idea: equilibrium of a ring, and two boundary conditions

Take a thin ring of the wall between radii $r$ and $r + dr$. The radial
stress pushes on its inner and outer faces, and the hoop stress pulls on its
cut ends. Radial equilibrium of that ring, together with the condition that
the longitudinal strain is the same at every radius (a cross section stays
plane), gives a radial stress and a hoop stress of the form

$$
\sigma_t = A + \frac{B}{r^2}
$$

$$
\sigma_r = A - \frac{B}{r^2}
$$

The two constants, $A$ in MPa and $B$ in MPa mm² (here $A$ is not an area),
come from the two surfaces, where the radial stress must equal the pressure
acting there: $\sigma_r(r_i) = -p_i$ and $\sigma_r(r_o) = -p_o$. Two facts
follow at once. The sum $\sigma_t + \sigma_r = 2A$ is the same at every
radius. And the term $B/r^2$ is largest in size at the bore ($B$ is
negative when the outside pressure is the larger), so the difference
$\sigma_t - \sigma_r = 2B/r^2$ is largest in size there, and with it the von
Mises stress: the bore is where a pressurized cylinder yields first,
whichever side the pressure is on.

That second fact limits what thickness can buy. As $r_o$ grows without limit
under internal pressure, $\sigma_t$ at the bore falls toward $p_i$, never
below it, while $\sigma_r$ stays $-p_i$. The von Mises stress at the bore
then falls toward $\sqrt{3}\,p_i$, so no wall, however thick, keeps a
cylinder elastic once $p_i$ reaches $S_y/\sqrt{3}$. Above that, a designer
needs a stronger material or a prestressed cylinder: a shrink-fitted
compound cylinder ([L29](../week-11/l29-press-and-shrink-fits.md)) or an autofrettaged
one, yielded once on purpose so that its bore is left in compression.

## The equations

**The Lamé equations** ([§3-14, p. 138][S3-14]). Solving for $A$ and $B$
gives, for internal pressure $p_i$ and external pressure $p_o$:

$$
\sigma_t = \frac{p_i r_i^2 - p_o r_o^2 - r_i^2 r_o^2 (p_o - p_i)/r^2}{r_o^2 - r_i^2}
$$

$$
\sigma_r = \frac{p_i r_i^2 - p_o r_o^2 + r_i^2 r_o^2 (p_o - p_i)/r^2}{r_o^2 - r_i^2}
$$

When end caps are fixed to the tube (closed ends), the pressure on the caps
pulls or pushes on the wall, and the longitudinal stress away from the caps
is uniform:

$$
\sigma_l = \frac{p_i r_i^2 - p_o r_o^2}{r_o^2 - r_i^2}
$$

**At the bore.** With internal pressure only,
$\sigma_t = p_i\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$ and $\sigma_r = -p_i$.
With external pressure only, $\sigma_t = -\dfrac{2 p_o r_o^2}{r_o^2 - r_i^2}$
and $\sigma_r = 0$: the largest compression is at the bore, not where the
pressure acts.

**The yield check.** The three stresses are principal stresses, so the von
Mises stress is

$$
\sigma' = \sqrt{\frac{(\sigma_t - \sigma_r)^2 + (\sigma_r - \sigma_l)^2 + (\sigma_l - \sigma_t)^2}{2}}
$$

$$
n = \frac{S_y}{\sigma'}
$$

**When they apply.** The material is elastic, the pressures are uniform, and
the section is away from the end caps and from cross-drilled holes, which
concentrate the stress. With $p_o = 0$, these reduce to the internal-pressure
equations of L27. A cylinder under external pressure can also buckle, which
these equations cannot predict.

## Example 1: an excavator boom cylinder

![CAD model of a large hydraulic cylinder cut away to show the bore: a barrel 120 mm outside with an 80 mm bore, a piston, a piston rod and the end mounts](figures/l28-ex1-boom-cylinder.png)

*The boom cylinder, cut away to show the wall. Computer-aided design (CAD)
model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l28-ex1-boom-cylinder.step)).*

**Given.** The cylinder that lifts the boom of a mid-size excavator has an
80 mm bore and a barrel 120 mm outside, so $r_i = 40$ mm and $r_o = 60$ mm,
with closed ends. The relief valve limits the oil pressure to
$p_i = 30$ MPa. The barrel is AISI 1040 cold-drawn steel, $S_y = 490$ MPa
([Table A-20, p. 1074][TA-20]).

**Find.** The factor of safety against yielding by the distortion-energy
theory, and the error a thin-wall estimate would make.

**Solution.**

1. Thick: $r_i/t = 40/20 = 2$.
2. $A = \dfrac{p_i r_i^2}{r_o^2 - r_i^2} = \dfrac{30(40^2)}{60^2 - 40^2} = 24.0\ \text{MPa}$
   and $B = A\,r_o^2 = 24.0(60^2) = 86\,400\ \text{MPa mm}^2$.
3. At the bore: $\sigma_t = 24.0 + 86\,400/40^2 = 78.0$ MPa and
   $\sigma_r = 24.0 - 54.0 = -30.0$ MPa, which equals $-p_i$ as it must.
4. At the outside: $\sigma_t = 24.0 + 86\,400/60^2 = 48.0$ MPa and
   $\sigma_r = 0$.
5. Closed ends: $\sigma_l = A = 24.0$ MPa.
6. At the bore:
   $\sigma' = \sqrt{\dfrac{(78.0 + 30.0)^2 + (-30.0 - 24.0)^2 + (24.0 - 78.0)^2}{2}} = 93.5\ \text{MPa}$,
   so $n = 490/93.5 = 5.24$.
7. Thin-wall estimate: $(\sigma_t)_{\max} = \dfrac{p\,(d_i + t)}{2t} = \dfrac{30(80 + 20)}{2(20)} = 75.0$ MPa
   and $\sigma_l = \dfrac{p\,d_i}{4t} = 30.0$ MPa, with $\sigma_r$ neglected:
   $\sigma' = \sqrt{75.0^2 - (75.0)(30.0) + 30.0^2} = 65.4$ MPa, and $n = 7.49$.
8. **Result: $n = 5.24$ at the bore.** The thin-wall estimate puts $\sigma'$
   30 percent low and $n$ 43 percent high, mostly because it drops the
   $-30$ MPa radial stress; its hoop stress is within 4 percent.

![Hoop, radial and longitudinal stress through the barrel wall from r = 40 mm to 60 mm: the hoop stress falls from 78.0 MPa at the bore to 48.0 MPa outside, the radial stress rises from -30.0 MPa to zero, and the longitudinal stress is 24.0 MPa throughout](figures/l28-ex1-boom-stresses.png)

*Stress through the wall of the boom cylinder. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Example 2: a deep-sea instrument housing

![CAD model of an aluminum instrument housing, a tube with end caps, a cable port and a window, cut away to show the wall, with seawater pressure acting on the outside](figures/l28-ex2-housing.png)

*An instrument housing for a deep-sea lander, cut away to show the wall. CAD
model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l28-ex2-housing.step)).*

**Given.** An aluminum tube holds electronics on a lander at about 2000 m
depth, where the seawater pressure is $p_o = 20$ MPa; inside is air at
atmospheric pressure, so $p_i = 0$. The tube has $r_i = 60$ mm and
$r_o = 75$ mm, and it is closed by end caps fixed to it, so the seawater
pushing on the caps compresses the wall along its axis. The alloy has
$S_y = 276$ MPa.

**Find.** Where the wall is most highly stressed, and its factor of safety
against yielding by the distortion-energy theory.

**Solution.**

1. Thick: $r_i/t = 60/15 = 4$.
2. $A = \dfrac{-p_o r_o^2}{r_o^2 - r_i^2} = \dfrac{-20(75^2)}{75^2 - 60^2} = -55.6\ \text{MPa}$
   and $B = A\,r_i^2 = -55.6(60^2) = -200\,000\ \text{MPa mm}^2$.
3. At the bore: $\sigma_t = -55.6 - 200\,000/60^2 = -111.1$ MPa and
   $\sigma_r = -55.6 + 55.6 = 0$, as the empty inside requires.
4. At the outside: $\sigma_t = -55.6 - 200\,000/75^2 = -91.1$ MPa and
   $\sigma_r = -20.0$ MPa, which equals $-p_o$.
5. Closed ends: $\sigma_l = A = -55.6$ MPa.
6. At the bore:
   $\sigma' = \sqrt{\dfrac{(-111.1 - 0)^2 + (0 + 55.6)^2 + (-55.6 + 111.1)^2}{2}} = 96.2\ \text{MPa}$,
   and at the outside the same formula gives 61.6 MPa.
7. **Result: the bore is the most highly stressed point, with
   $n = 276/96.2 = 2.87$ against yielding.** The pressure acts on the outside,
   yet the bore carries the largest compression. Lamé assumes the tube stays
   round: a housing under external pressure must also be checked for
   buckling, which can collapse it at a lower pressure than yielding.

![Hoop, radial and longitudinal stress through the housing wall from r = 60 mm to 75 mm: the hoop stress rises from -111.1 MPa at the bore to -91.1 MPa outside, the radial stress falls from zero to -20.0 MPa, and the longitudinal stress is -55.6 MPa throughout](figures/l28-ex2-housing-stresses.png)

*Stress through the wall of the housing. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** The boom cylinder of Example 1 is made with twice the wall,
$r_o = 80$ mm. What happens to $\sigma'$ at the bore and to $n$?

??? note "Answer"
    $\sigma_t = 30\,\dfrac{80^2 + 40^2}{80^2 - 40^2} = 50.0$ MPa,
    $\sigma_r = -30.0$ MPa and $\sigma_l = 10.0$ MPa, so $\sigma' = 69.3$ MPa
    and $n = 7.07$. Twice the wall cut $\sigma'$ by only 26 percent, and no
    wall can take it below $\sqrt{3}(30) = 52.0$ MPa.

**2.** In Example 1, find $\sigma_t$ and $\sigma_r$ at mid-wall,
$r = 50$ mm, and add them. Compare the sum with the bore and the outside.

??? note "Answer"
    $\sigma_t = 24.0 + 86\,400/50^2 = 58.6$ MPa and
    $\sigma_r = 24.0 - 34.6 = -10.6$ MPa, which add to 48.0 MPa. The bore
    gives $78.0 - 30.0 = 48.0$ and the outside $48.0 + 0 = 48.0$. The sum is
    $2A$ at every radius, a quick check on any Lamé calculation.

**3.** The housing of Example 2 is sent to about 3000 m, where
$p_o = 30$ MPa. Is its factor of safety against yielding still above 2?

??? note "Answer"
    No. Every stress in the Lamé equations is proportional to the pressure,
    so $\sigma' = 96.2(30/20) = 144.3$ MPa at the bore and
    $n = 276/144.3 = 1.91$. The buckling check has to be redone as well.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Lamé hoop stress | $\sigma_t = \dfrac{p_i r_i^2 - p_o r_o^2 - r_i^2 r_o^2 (p_o - p_i)/r^2}{r_o^2 - r_i^2}$ | the hoop stress at any radius | elastic; uniform pressures; away from the ends |
| Lamé radial stress | $\sigma_r = \dfrac{p_i r_i^2 - p_o r_o^2 + r_i^2 r_o^2 (p_o - p_i)/r^2}{r_o^2 - r_i^2}$ | the radial stress at any radius; $-p_i$ at the bore and $-p_o$ outside | as above |
| Longitudinal stress, closed ends | $\sigma_l = \dfrac{p_i r_i^2 - p_o r_o^2}{r_o^2 - r_i^2}$ | the axial stress from the end caps | closed ends; away from the caps |
| Bore, internal pressure only | $\sigma_t = p_i\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$, $\sigma_r = -p_i$ | the largest stresses in a pressurized tube | $p_o = 0$ |
| Bore, external pressure only | $\sigma_t = -\dfrac{2 p_o r_o^2}{r_o^2 - r_i^2}$, $\sigma_r = 0$ | the largest compression in a housing | $p_i = 0$; check buckling separately |
| Von Mises stress | $\sigma' = \sqrt{\dfrac{(\sigma_t - \sigma_r)^2 + (\sigma_r - \sigma_l)^2 + (\sigma_l - \sigma_t)^2}{2}}$ | the yield check, $n = S_y/\sigma'$ | ductile material |
| Thick-wall limit | $\sigma' \to \sqrt{3}\,p_i$ at the bore as $r_o \to \infty$ | the highest internal pressure any wall can hold elastically | internal pressure; ductile material |

Symbols: $p_i$ and $p_o$ internal and external pressure, $r_i$ and $r_o$
inside and outside radius, $r$ the radius where the stress is wanted,
$\sigma_t$, $\sigma_r$ and $\sigma_l$ tangential (hoop), radial and
longitudinal stress, $A$ and $B$ the Lamé constants (in MPa and MPa mm², not
an area), $\sigma'$ von Mises stress, $S_y$ yield strength, $n$ factor of
safety. Shigley [§3-14, p. 138][S3-14] and [§5-5, p. 261][S5-5].

<!-- shigley-links -->
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
