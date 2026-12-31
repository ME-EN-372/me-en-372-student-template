# L30: Curved beams

**Pre-class (required):** step through the
[L30 presentation](slides/l30-curved-beams-pre-class.html){target=_blank}
and read Shigley [§3-18, p. 146][S3-18], curved beams in bending, with its
table of neutral-axis radii for common sections (Table 3-4).

## What you already know

From L5 you can find the bending stress in a straight beam,
$\sigma = -My/I$ ([§3-10, p. 114][S3-10]): the neutral axis passes through
the centroid and the stress grows linearly from it. This lecture asks what
changes when the beam's axis is curved with a radius not much larger than
its depth.

## The idea: in a curved beam the inside fiber works hardest

Hooks, C-clamp frames, chain links, press frames and bent brackets are
**curved beams**. Cut one and rotate the cut face slightly, as bending does:
a fiber near the center of curvature is shorter than one on the outside, so
the same rotation stretches (or squeezes) it by a larger fraction of its
length. The stress is no longer linear across the section but hyperbolic,
the **neutral axis moves from the centroid toward the center of curvature**,
and the inner fiber carries more stress than $Mc/I$ predicts.

A designer needs this because the inner fiber is where hooks yield and open,
and where cracks start in frames. In both examples below, straight-beam
theory under-predicts the inner fiber's stress by about 30 percent, and by
more for tighter curves.

## The equations

Radii are measured from the center of curvature
([§3-18, p. 146][S3-18]): $r_i$ and $r_o$ to the inner and outer fibers,
$r_c$ to the centroid of the section and $r_n$ to the neutral axis. $A$ is
the area of the section, $h = r_o - r_i$ its depth and $b$ its width.

**Radius of the neutral axis** (zero net force on the section):

$$
r_n = \frac{A}{\displaystyle\int \frac{dA}{r}}
$$

For a rectangle, and for a round bar of diameter $d$:

$$
r_n = \frac{h}{\ln(r_o/r_i)}
$$

$$
r_n = \frac{1}{2}\left(r_c + \sqrt{r_c^2 - \frac{d^2}{4}}\right)
$$

Shigley's Table 3-4, in [§3-18, p. 146][S3-18], gives $r_n$ for other sections.

**Offset of the neutral axis** from the centroid, and the distances from it
to the two fibers:

$$
e = r_c - r_n
$$

$$
c_i = r_n - r_i
$$

$$
c_o = r_o - r_n
$$

**Stress at the inner and outer fibers:**

$$
\sigma_i = \frac{M c_i}{A e\, r_i}
$$

$$
\sigma_o = -\frac{M c_o}{A e\, r_o}
$$

Here $M$ is the bending moment about the section's **centroidal** axis,
positive when it opens the curve (straightens the beam), which puts the inner
fiber in tension. A force $F$ normal to the section adds a uniform $F/A$
(positive in tension) to both fibers.

**When they apply.** The material stays elastic, the section is symmetric
about the plane of the curve, and the radius of curvature is not large
compared with the depth. When $r_c$ is about ten times $h$, $Mc/I$ is within
about 3 percent for a rectangle and the straight-beam formula is good enough.
$e$ is a small difference between two nearly equal radii: carry $r_n$ to five
significant figures, or $e$ comes out wrong.

## Example 1: the hook of a chain hoist

![CAD model of a chain-hoist hook bent from round bar, hanging from its eye, with section A-A marked across the bowl level with the center of curvature](figures/l30-ex1-hoist-hook.png)

*Chain-hoist hook with the critical section A-A. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l30-ex1-hoist-hook.step)).*

**Given.** The hook is forged from AISI 1045 round bar, $d = 25$ mm, taken
as hot-rolled ($S_y = 310$ MPa, [Table A-20, p. 1074][TA-20]). The inside of
the bowl has radius $r_i = 25$ mm. It lifts $F = 5.0$ kN, which hangs on a
vertical line through the bowl's center of curvature.

**Find.** The stresses at the inner and outer fibers of the critical
section, the factor of safety against yielding, and how far off the
straight-beam formula is.

**Solution.**

1. $r_c = r_i + d/2 = 37.5$ mm, $r_o = 50$ mm, $A = \pi d^2/4 = 490.9\ \text{mm}^2$.
2. $r_n = \tfrac{1}{2}\left(37.5 + \sqrt{37.5^2 - 12.5^2}\right) = 36.428$ mm,
   so $e = 1.0723$ mm, $c_i = 11.428$ mm and $c_o = 13.572$ mm.
3. The critical section A-A runs through the center of curvature at right
   angles to the load line. The load crosses it as a direct tension $F$, and
   its line is $r_c$ from the centroid:
   $M = F r_c = (5000\ \text{N})(37.5\ \text{mm}) = 187\,500\ \text{N mm}$,
   positive because it opens the hook. $F/A = 10.2$ MPa.
4. Inner fiber: $\sigma_i = \dfrac{(187\,500)(11.428)}{(490.9)(1.0723)(25)} + 10.2 = 162.8 + 10.2 = 173.0\ \text{MPa}$
5. Outer fiber: $\sigma_o = -\dfrac{(187\,500)(13.572)}{(490.9)(1.0723)(50)} + 10.2 = -96.7 + 10.2 = -86.5\ \text{MPa}$
6. $n = S_y/\sigma_i = 310/173.0 = 1.79$.
7. Straight-beam estimate: $\dfrac{Mc}{I} + \dfrac{F}{A} = \dfrac{(187\,500)(12.5)}{\pi(25)^4/64} + 10.2 = 122.2 + 10.2 = 132.4$ MPa,
   so the curvature raises the inner fiber's stress by 31 percent.
8. **Critical point: the inner fiber of section A-A**, $\sigma_i = 173.0$ MPa
   in tension, $n = 1.79$.

## Example 2: a bent flat-bar shelf bracket

![CAD model of an L-shaped shelf bracket bent from flat steel bar and screwed to a wall, with the shelf load on the horizontal arm and the bend's inner radius marked](figures/l30-ex2-shelf-bracket.png)

*Shelf bracket bent from flat bar. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l30-ex2-shelf-bracket.step)).*

**Given.** The bracket is AISI 1020 hot-rolled flat bar ($S_y = 210$ MPa,
[Table A-20, p. 1074][TA-20]), $b = 40$ mm wide and $h = 6$ mm thick, bent
90 degrees with an inner bend radius $r_i = 6$ mm. Its vertical leg is
screwed flat to the wall below the bend. The shelf puts $W = 200$ N on the
horizontal arm, 120 mm out from the wall.

**Find.** The stresses at the inside and outside of the bend and the factor of
safety against yielding.

**Solution.**

1. $r_o = 12$ mm, $r_c = 9$ mm, $A = bh = 240\ \text{mm}^2$.
2. $r_n = \dfrac{h}{\ln(r_o/r_i)} = \dfrac{6}{\ln 2} = 8.6562$ mm, so
   $e = 0.3438$ mm, $c_i = 2.6562$ mm and $c_o = 3.3438$ mm.
3. The moment is largest at the lower end of the bend, where it meets the wall
   leg; that section is horizontal, with its centroid 3 mm from the wall. The
   load's lever arm is $120 - 3 = 117$ mm, so
   $M = -(200\ \text{N})(117\ \text{mm}) = -23\,400\ \text{N mm}$, negative
   because the load closes the bend. The section also carries $W$ in
   compression: $-W/A = -0.83$ MPa.
4. Inside of the bend: $\sigma_i = \dfrac{(-23\,400)(2.6562)}{(240)(0.3438)(6)} - 0.83 = -125.5 - 0.8 = -126.4\ \text{MPa}$
5. Outside of the bend: $\sigma_o = -\dfrac{(-23\,400)(3.3438)}{(240)(0.3438)(12)} - 0.83 = 79.0 - 0.8 = 78.2\ \text{MPa}$
6. $n = S_y/|\sigma_i| = 210/126.4 = 1.66$.
7. A straight bar would carry $6|M|/(bh^2) = 97.5$ MPa, so the bend raises
   the inner fiber's stress by 29 percent.
8. **Critical point: the inside of the bend**, $-126.4$ MPa in compression,
   $n = 1.66$. The outside of the bend is the tension side, where a fatigue
   crack would start if the shelf were loaded and unloaded many times.

## Check yourself

**1.** The bracket of Example 2 is made with a sharp bend, $r_i = 2$ mm,
from the same bar. Does the stress at the inside of the bend rise or fall, and
by how much?

??? note "Answer"
    It rises. Now $r_o = 8$ mm, $r_c = 5$ mm and
    $r_n = 6/\ln 4 = 4.3281$ mm, so $e = 0.6719$ mm and $c_i = 2.3281$ mm. The
    section's centroid is still 3 mm from the wall, so $M$ is unchanged, and
    $\sigma_i = -168.9 - 0.8 = -169.7$ MPa, 34 percent more. A generous bend
    radius is a cheap way to lower the stress at a bend.

**2.** In Example 1 the neutral axis sits 1.07 mm inside the centroid. Why
does it move toward the center of curvature at all?

??? note "Answer"
    Inner fibers are shorter, so a rotation of the section strains them by a
    larger fraction than the outer fibers. For the tension and compression on
    the section to cancel (no net force from bending alone), the neutral axis
    has to move inward, leaving less area on the side where the strains are
    larger.

**3.** The hook of Example 1 is redesigned with a tighter bowl,
$r_i = 15$ mm, from the same bar and for the same load. Does the inner
fiber's stress rise or fall?

??? note "Answer"
    It falls, to 146.9 MPa. With $r_c = 27.5$ mm, $r_n = 25.997$ mm and
    $e = 1.5026$ mm, the curvature effect grows (the inner fiber's bending
    stress is now 1.52 times $Mc/I$, against 1.33), but the moment
    $M = Fr_c$ drops 27 percent. The load's lever arm matters as much as the
    curvature.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Neutral-axis radius | $r_n = A\Big/\displaystyle\int \frac{dA}{r}$ | locating the neutral axis | any section; Table 3-4 lists common ones |
| Rectangle | $r_n = \dfrac{h}{\ln(r_o/r_i)}$ | $r_n$ for a rectangular section | depth $h = r_o - r_i$ |
| Round bar | $r_n = \tfrac{1}{2}\left(r_c + \sqrt{r_c^2 - d^2/4}\right)$ | $r_n$ for a round section | bar diameter $d$ |
| Offset and fiber distances | $e = r_c - r_n$, $c_i = r_n - r_i$, $c_o = r_o - r_n$ | the inputs to the fiber stresses | carry $r_n$ to five significant figures |
| Inner fiber stress | $\sigma_i = \dfrac{Mc_i}{Aer_i}$ | the critical fiber of a hook or frame | $M$ about the centroidal axis, positive opening the curve; add $F/A$ |
| Outer fiber stress | $\sigma_o = -\dfrac{Mc_o}{Aer_o}$ | the other fiber | same; add $F/A$ |

Symbols: $r_i$, $r_o$, $r_c$, $r_n$ radii to the inner fiber, outer fiber,
centroid and neutral axis; $e$ offset of the neutral axis; $c_i$, $c_o$
distances from the neutral axis to the fibers; $A$ area; $M$ bending moment
about the centroidal axis; $F$ force normal to the section. Shigley
[§3-18, p. 146][S3-18].

<!-- shigley-links -->
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
