# L27: Pressure vessels, thin and thick walls

**Pre-class (required):** step through the
[L27 presentation](slides/l27-pressure-vessels-pre-class.html){target=_blank}
and read Shigley [§3-14, p. 138][S3-14], up to and including thin-walled
vessels.

## What you already know

You can cut a body free and write equilibrium, find the principal stresses at
a point, and turn strain into stress with Hooke's law in two directions
([Shigley §3-8, p. 112][S3-8]). In Week 6,
[L16](../week-06/l16-von-mises.md) combined several stresses into one von
Mises stress $\sigma'$ to compare with $S_y$, by the distortion-energy theory
([§5-5, p. 261][S5-5]). This lecture applies those tools to tanks,
tubes and hydraulic cylinders: **how thick must the wall be to hold the
pressure?**

## The idea: the wall carries the pressure in two directions

Cut a closed cylinder, with inside diameter $d_i$ and wall thickness $t$,
lengthwise through its axis. The pressure $p$ pushes the two halves apart with
a force $p\,d_i\,l$ over a length $l$, and the two cut strips of wall, each of
area $t\,l$, hold them together. The stress in those strips acts around the
circumference: it is the **tangential** or **hoop stress** $\sigma_t$. Cut the
cylinder across instead: the pressure on the end cap, $p\,\pi d_i^2/4$, is
carried by the ring of wall $\pi d_i t$, which gives the **longitudinal
stress** $\sigma_l$. The third stress, the **radial stress** $\sigma_r$, runs
from $-p$ at the inside surface to zero at the outside.

For a thin wall the radial stress is small beside the other two, so the wall
is in biaxial tension with the hoop stress twice the longitudinal stress. That
factor of 2 is why an overpressurized can or pipe splits along its length, and
why a seam that runs along a vessel matters more than one that runs around it.
As the wall gets thicker, the material at the bore works harder than the
material at the outside, and the thin-wall formulas start to miss the peak.

## The equations

**Thin walls** ([§3-14, p. 138][S3-14]). With $p$ the internal gauge
pressure, $d_i$ the inside diameter and $t$ the wall thickness, equilibrium of
the two cuts gives the average hoop stress and the longitudinal stress of a
vessel with closed ends:

$$
\sigma_t = \frac{p\,d_i}{2t}
$$

$$
\sigma_l = \frac{p\,d_i}{4t}
$$

Shigley also gives the largest hoop stress as

$$
(\sigma_t)_{\max} = \frac{p\,(d_i + t)}{2t}
$$

which is the average formula with the mean diameter $d_i + t$ in place of
$d_i$. Use these when the wall is thin: the course takes that to mean an
inside radius at least ten times the wall, $r_i/t \ge 10$, where the average
formula is within 5 percent of the exact peak and the mean-diameter formula
within 0.3 percent.

**Strain in the wall.** With the radial stress neglected, Hooke's law in two
directions ([§3-8, p. 112][S3-8]) gives what a strain gauge on the outside
reads, with $E$ the modulus of elasticity and $\nu$ Poisson's ratio:

$$
\epsilon_t = \frac{\sigma_t - \nu\,\sigma_l}{E}
$$

$$
\epsilon_l = \frac{\sigma_l - \nu\,\sigma_t}{E}
$$

**Thick walls, internal pressure** ([§3-14, p. 138][S3-14]). For a cylinder
with inside radius $r_i$, outside radius $r_o$ and internal pressure $p_i$
only, the stresses at radius $r$ are

$$
\sigma_t = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \frac{r_o^2}{r^2}\right)
$$

$$
\sigma_r = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \frac{r_o^2}{r^2}\right)
$$

Both are largest in magnitude at the bore, where
$\sigma_t = p_i (r_o^2 + r_i^2)/(r_o^2 - r_i^2)$ and $\sigma_r = -p_i$.
L28 derives these equations and adds external pressure.

**When they apply.** All of these assume an elastic material, a uniform
pressure, and a section away from the end caps, nozzles and supports, where
bending adds stresses of its own. A positive $p$ is a gauge pressure above
the surroundings. The thin-wall limit $r_i/t \ge 10$ is the course's choice;
Shigley's guideline is stricter, a wall of about one-twentieth of the radius
or less ([§3-14, p. 138][S3-14]). Even at $r_i/t = 10$ the thin-wall formulas
leave out $\sigma_r = -p$ at the bore, so the von Mises stress they give
there, with the mean-diameter hoop stress, is 8.8 percent below the exact
value, on the unsafe side.

## Example 1: a barbecue propane cylinder

![CAD model of a barbecue propane cylinder: a steel shell with domed ends, a girth weld around its middle, a foot ring at the bottom, and a protective collar around the valve at the top](figures/l27-ex1-propane.png)

*A barbecue propane cylinder. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l27-ex1-propane.step)).*

**Given.** The cylinder is designed for a pressure of $p = 1.65$ MPa, the
vapor pressure of propane on a hot day with a margin. The shell has
$d_i = 300$ mm and $t = 2.5$ mm, and it is two deep-drawn halves joined by
one girth weld around the middle. The steel has $S_y = 345$ MPa,
$E = 207$ GPa and $\nu = 0.29$.

**Find.** The factor of safety against yielding at the design pressure, the
stress the girth weld carries, and the hoop strain a gauge on the shell would
read.

**Solution.**

1. Thin? $r_i/t = 150/2.5 = 60$, well above 10.
2. $\sigma_t = \dfrac{p\,d_i}{2t} = \dfrac{(1.65)(300)}{2(2.5)} = 99.0\ \text{MPa}$
   on average, and
   $(\sigma_t)_{\max} = \dfrac{(1.65)(300 + 2.5)}{2(2.5)} = 99.8\ \text{MPa}$.
3. $\sigma_l = \dfrac{p\,d_i}{4t} = \dfrac{(1.65)(300)}{4(2.5)} = 49.5\ \text{MPa}$.
   This is the stress across the girth weld.
4. The radial stress is at most $1.65$ MPa, under 2 percent of $\sigma_t$, so
   the wall is in plane stress with $\sigma_1 = 99.8$ and $\sigma_2 = 49.5$ MPa.
5. $\sigma' = \sqrt{\sigma_t^2 - \sigma_t\sigma_l + \sigma_l^2} = \sqrt{99.8^2 - (99.8)(49.5) + 49.5^2} = 86.5\ \text{MPa}$,
   so $n = S_y/\sigma' = 345/86.5 = 3.99$. Yielding starts where the stress
   is largest, so this check uses the peak hoop stress, at the bore.
6. The gauge is on the outside, where the hoop stress is smallest: the
   thick-wall equations above give 98.2 MPa there, so the average, 99.0 MPa,
   is the closer thin-wall value. With it,
   $\epsilon_t = \dfrac{\sigma_t - \nu\,\sigma_l}{E} = \dfrac{99.0 - 0.29(49.5)}{207\,000} = 409 \times 10^{-6}$,
   that is 409 microstrain.
7. **Result: $n = 3.99$ against yielding; the girth weld carries
   $\sigma_l = 49.5$ MPa, half the hoop stress; a hoop gauge reads 409
   microstrain.** Drawing the shell in two halves puts the only weld across
   the smaller stress. A rolled shell with a seam along its length would put a
   weld under the full hoop stress.

## Example 2: a mini-excavator's bucket cylinder

![CAD model of a hydraulic cylinder cut away to show the bore: a barrel 70 mm outside with a 50 mm bore, a piston, a piston rod and the end mounts](figures/l27-ex2-bucket-cylinder.png)

*The bucket cylinder, cut away to show the wall. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l27-ex2-bucket-cylinder.step)).*

**Given.** The cylinder that curls the bucket of a mini-excavator has a 50 mm
bore and a barrel 70 mm outside, so $r_i = 25$ mm, $r_o = 35$ mm and
$t = 10$ mm. The relief valve limits the oil pressure to $p_i = 20$ MPa.

**Find.** The largest hoop stress in the barrel, and how far each thin-wall
formula misses it.

**Solution.**

1. Thin? $r_i/t = 25/10 = 2.5$, far below 10, so expect the thin formulas to
   miss.
2. Average thin formula:
   $\sigma_t = \dfrac{p\,d_i}{2t} = \dfrac{(20)(50)}{2(10)} = 50.0\ \text{MPa}$.
3. Mean-diameter formula:
   $(\sigma_t)_{\max} = \dfrac{(20)(50 + 10)}{2(10)} = 60.0\ \text{MPa}$.
4. Thick wall, at the bore:
   $\sigma_t = p_i\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2} = 20\,\dfrac{35^2 + 25^2}{35^2 - 25^2} = 61.7\ \text{MPa}$,
   with $\sigma_r = -20.0$ MPa.
5. At the outside:
   $\sigma_t = \dfrac{2 p_i r_i^2}{r_o^2 - r_i^2} = \dfrac{2(20)(25^2)}{35^2 - 25^2} = 41.7\ \text{MPa}$
   and $\sigma_r = 0$.
6. **Result: the largest hoop stress is 61.7 MPa, at the bore.** The average
   formula is 18.9 percent low and the mean-diameter formula 2.7 percent low.
   The mean-diameter formula gets the hoop stress nearly right even here, but
   it says nothing about the $-20$ MPa radial stress at the bore, which L28
   shows matters when the wall is checked against yielding.

![Hoop and radial stress through the barrel wall from r = 25 mm to 35 mm: the hoop stress falls from 61.7 MPa at the bore to 41.7 MPa outside, the radial stress rises from -20 MPa to zero, and horizontal lines mark the thin-wall values of 50 and 60 MPa](figures/l27-ex2-thin-thick.png)

*Stress through the wall of the bucket cylinder, with the two thin-wall
values. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

## Check yourself

**1.** The propane cylinder's shell is replaced by a tube of the same
diameter and wall whose ends are held by a frame, so the wall carries no
longitudinal stress. Is its factor of safety against yielding higher or lower
than the closed cylinder's?

??? note "Answer"
    Lower. With $\sigma_l = 0$, $\sigma' = \sigma_t = 99.8$ MPa and
    $n = 345/99.8 = 3.46$, against 3.99 for the closed cylinder. A second
    tension at right angles to the first lowers the von Mises stress, so the
    closed ends help.

**2.** A hoop strain gauge on the propane cylinder of Example 1 reads 300
microstrain. What is the pressure?

??? note "Answer"
    Substituting the thin-wall stresses into the strain equation gives
    $\epsilon_t = \dfrac{p\,d_i}{4tE}(2 - \nu)$, so
    $p = \dfrac{4tE\,\epsilon_t}{d_i(2 - \nu)} = \dfrac{4(2.5)(207\,000)(300 \times 10^{-6})}{300(2 - 0.29)} = 1.21$ MPa.
    The relation is linear, so the check is the ratio:
    $1.65 \times 300/409 = 1.21$ MPa.

**3.** The bucket cylinder's wall is doubled to 20 mm ($r_o = 45$ mm). Does
the hoop stress at the bore halve?

??? note "Answer"
    No. $\sigma_t = 20\,\dfrac{45^2 + 25^2}{45^2 - 25^2} = 37.9$ MPa, 61
    percent of 61.7 MPa. The material added at the outside is lightly
    stressed, so each added millimeter of wall buys less than the one before.
    L28 shows where that ends.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Thin-wall hoop stress | $\sigma_t = \dfrac{p\,d_i}{2t}$ (average), $(\sigma_t)_{\max} = \dfrac{p\,(d_i + t)}{2t}$ | the stress around the circumference | $r_i/t \ge 10$; away from ends and nozzles |
| Thin-wall longitudinal stress | $\sigma_l = \dfrac{p\,d_i}{4t}$ | the stress along the axis, carried by a girth seam | closed ends; $r_i/t \ge 10$ |
| Strain in the wall | $\epsilon_t = \dfrac{\sigma_t - \nu\sigma_l}{E}$, $\epsilon_l = \dfrac{\sigma_l - \nu\sigma_t}{E}$ | strain-gauge readings | elastic; radial stress neglected |
| Thick wall, internal pressure | $\sigma_t = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \dfrac{r_o^2}{r^2}\right)$, $\sigma_r = \dfrac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \dfrac{r_o^2}{r^2}\right)$ | the stresses at any radius; the peak is at the bore | elastic; internal pressure only; any wall thickness |

Symbols: $p$ internal gauge pressure, $d_i$ inside diameter, $t$ wall
thickness, $r_i$ and $r_o$ inside and outside radius, $r$ the radius where
the stress is wanted, $\sigma_t$, $\sigma_r$ and $\sigma_l$ the tangential
(hoop), radial and longitudinal stresses, $\epsilon_t$ and $\epsilon_l$ the
hoop and longitudinal strains, $E$ modulus of elasticity, $\nu$ Poisson's
ratio. Shigley [§3-14, p. 138][S3-14].

<!-- shigley-links -->
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/136[data-uuid-05073590fdd842b5a7d846d6b4a0245b]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
