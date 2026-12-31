# L6: Transverse shear

**Pre-class (required):** step through the
[L6 presentation](slides/l6-transverse-shear-pre-class.html){target=_blank} and read
Shigley [§3-11, p. 118][S3-11], shear stresses for beams in bending.

## What you already know

From mechanics of materials you can find the shear stress that a shear force
$V$ sets up at a horizontal cut through a beam,

$$
\tau = \frac{V Q}{I b},
$$

where $Q$ is the first moment, about the neutral axis, of the area beyond the
cut, $I$ the second moment of area of the whole section, and $b$ the width of
the section at the cut. You know that in a rectangle of area $A$ it is a
parabola, zero at the top and bottom faces and largest, $3V/(2A)$, at the
neutral axis ([Figure 3-22, p. 120][F3-22]). Lecture 3
([L3 page](../week-02/l3-internal-loads.md)) found $V$ along a part and
Lecture 5 ([L5 page](l5-bending-stress.md)) turned $M$ into a bending stress.
This lecture finds where the shear stress peaks in a machine part and decides
when it matters.

## The idea: shear peaks where bending stress is zero

At a cross section, the bending stress is largest at the top and bottom
fibers and zero at the neutral axis; the transverse shear stress is the
reverse. Along the part, $M$ is largest where $V$ crosses zero (Lecture 3). So
the shear stress and the bending stress usually peak at different points and
different sections, and each is checked where it peaks. Week 4 combines them
at points where both are large.

In a long, slender part the shear stress is small next to the bending stress
(for a rectangular cantilever with an end load the ratio is $h/(4l)$, with $h$
the depth and $l$ the length; [Lab 3](lab-3.md) measures it). A designer
checks transverse shear when:

- **the part is short and deep**, or a load sits close to a support, so $V$ is
  large while $M$ is not;
- **the material is weak in shear along the neutral plane**: wood along its
  grain, layered composites, glue lines;
- **the section has thin webs**, as in I-beams and box sections, where the web
  carries nearly all of $V$ and the flanges carry most of $M$;
- **the part is built from pieces** joined by glue, welds, bolts or screws.
  Bent unjoined, the pieces slide past each other like the pages of a book;
  the joint has to carry the shear force that stops the sliding.

## The equations

**Transverse shear stress** at a cut parallel to the neutral axis, at height
$y_1$ above it:

$$
\tau = \frac{V Q}{I b}
$$

$$
Q = \int_{y_1}^{c} y \, dA = A' \bar{y}'
$$

Here $V$ is the shear force at the section (N), $I$ the second moment of area
of the whole section (mm⁴), $b$ the width of the section at the cut (mm), and
$Q$ the first moment, about the neutral axis, of the area $A'$ beyond the cut
(mm³), with $\bar{y}'$ the distance from the neutral axis to the centroid of
$A'$. $Q$ is largest for a cut at the neutral axis.

**Largest transverse shear stress** for common sections, all at the neutral
axis ([Table 3-1, p. 121][T3-1]), with $A$ the area of the whole section.

**Rectangle:**

$$
\tau_{\max} = \frac{3V}{2A}
$$

**Solid round:**

$$
\tau_{\max} = \frac{4V}{3A}
$$

**Thin-walled round tube:**

$$
\tau_{\max} = \frac{2V}{A}
$$

For an I-beam or a box section, $\tau_{\max} \approx V/A_{\text{web}}$, with
$A_{\text{web}}$ the area of the web or webs alone.

**Force per unit length on a joint** of a built-up part, where $Q$ is now the
first moment of the area on the far side of the joint:

$$
f = \frac{V Q}{I}
$$

$f$ (N/mm) is often called the shear flow; the course writes it $f$ because
$q$ is the load intensity on the [notation page](../../course/notation.md).
Fasteners spaced a distance $s$ apart along the joint each carry $f s$ divided
by the number of fasteners in a row.

**When they apply.** As for the bending stress (Lecture 5), with $\tau$ taken
as uniform across the width $b$ at the cut, which is accurate for narrow
sections and gives the average across a wide flange. Near a point load or a
support the stresses are more complicated than either formula, so read them
a little way along the part. Torsion adds a different shear stress (Lecture 2).

## Example 1: is a pallet stringer limited by bending or by shear?

![CAD model of a wooden pallet resting on the front and back beams of a pallet rack, with a crated machine on two skids that cross all three stringers near the rack beams](figures/l6-ex1-pallet.png)

*A pallet on two rack beams, carrying a crate on two skids.
Computer-aided design (CAD) model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l6-ex1-pallet.step)).*

**Given.** A wooden pallet sits on the front and back beams of a pallet rack,
so each of its three stringers spans 900 mm between the beams as a simply
supported beam. A crated machine of mass 1200 kg rests on two skids that run
across all three stringers, each skid 150 mm from a rack beam. The three
stringers and the two skids share the load equally. Each stringer is 45 mm
wide and 95 mm deep. The pallet maker allows $\sigma_{\text{allow}} = 8.0$ MPa
in bending and $\tau_{\text{allow}} = 0.75$ MPa in shear along the grain for
this wood; both values already include the
maker's margin.

**Find.** Whether the stringers are adequate, which check governs, and where
the critical point is.

![Loading diagram of one stringer with 1962 N at 150 mm from each support, the shear diagram at 1962 N from each support to its skid and zero between the skids, and the moment diagram rising to 294 N m between the skids](figures/l6-ex1-stringer-vm.png)

*Loading, shear and moment diagrams for one stringer. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Each skid puts a point force $F$ on each stringer:
   $F = \dfrac{(1200\ \text{kg})(9.81\ \text{m/s}^2)}{6} = 1962\ \text{N}$,
   and each rack beam pushes up with 1962 N.
2. $V = 1962$ N from each support to the nearer skid and zero between the
   skids. $M$ rises to $(1962\ \text{N})(150\ \text{mm}) = 294\,300\ \text{N mm}$
   at the skids and stays there between them.
3. Section: $A = 45 \times 95 = 4275\ \text{mm}^2$ and
   $Z = \dfrac{45(95)^2}{6} = 67\,690\ \text{mm}^3$.
4. Bending, at the top and bottom fibers between the skids:
   $\sigma = \dfrac{294\,300}{67\,690} = 4.35\ \text{MPa}$, which is
   $4.35/8.0 = 0.54$ of the allowable.
5. Shear, at mid-depth between each support and its skid:
   $\tau_{\max} = \dfrac{3V}{2A} = \dfrac{3(1962)}{2(4275)} = 0.688\ \text{MPa}$,
   which is $0.688/0.75 = 0.92$ of the allowable.
6. Both are below 1, so the stringers are adequate. **Shear governs; the
   critical point is at mid-depth of each stringer, between a rack beam and
   the nearer skid**, where a wooden stringer splits along its grain.
7. The skids sit close to the supports, so $V$ is the full skid load while
   $M$ stays small. With $a$ the distance from a support to its skid, the
   two checks are equal when
   $\dfrac{Fa}{Z\,\sigma_{\text{allow}}} = \dfrac{3F}{2A\,\tau_{\text{allow}}}$,
   that is at $a = \dfrac{3 Z \sigma_{\text{allow}}}{2 A \tau_{\text{allow}}} = 253\ \text{mm}$
   from the support.
   With the skids closer than that, shear governs.

## Example 2: how much force must the welds of an excavator boom carry?

![CAD model of a length of a compact excavator's boom: a box welded from a top and a bottom flange plate and two side web plates, with a fillet weld along each corner where a web meets a flange](figures/l6-ex2-boom.png)

*A length of a welded box boom, cut open at one end to show the plates and
the four fillet welds. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l6-ex2-boom.step)).*

**Given.** The boom of a compact excavator is a welded box: a top and a bottom
flange plate, each 200 mm wide and 12 mm thick, and two web plates 10 mm
thick between them, so the box is 300 mm deep. One continuous fillet weld
runs along each web-to-flange joint, four in all: two hold the top flange to
the webs and two the bottom flange. At the section in question the boom
carries a shear force of 40 kN.

**Find.** The force per millimeter of length that each weld must carry, and
the largest transverse shear stress in the box.

![The box section with the top flange shaded as the area beyond the welds, its centroid 144 mm above the neutral axis, and the shear stress in the webs, largest at the neutral axis](figures/l6-ex2-section.png)

*The box section: the area beyond the welds (shaded) and the shear stress in
the webs. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Second moment of the box, the flanges by the parallel-axis theorem (each
   flange's centroid is $150 - 6 = 144$ mm from the neutral axis) and the
   webs 276 mm tall:
   $I = 2\left[\dfrac{200(12)^3}{12} + 2400(144)^2\right] + 2\left[\dfrac{10(276)^3}{12}\right] = 134.6 \times 10^6\ \text{mm}^4$.
2. The welds hold the top flange to the webs, so the area beyond the joint is
   the flange: $Q = (2400\ \text{mm}^2)(144\ \text{mm}) = 345\,600\ \text{mm}^3$.
3. Force per unit length on the joint:
   $f = \dfrac{VQ}{I} = \dfrac{(40\,000)(345\,600)}{134.6 \times 10^6} = 102.7\ \text{N/mm}$,
   shared by the two welds at that flange: **51.3 N/mm on each weld**. The
   bottom flange's welds carry the same.
4. The largest shear stress is at the neutral axis, where the cut passes
   through both webs, so $b = 2(10) = 20$ mm and
   $Q = 345\,600 + 2(10)(138)(69) = 536\,040\ \text{mm}^3$:
   $\tau_{\max} = \dfrac{(40\,000)(536\,040)}{(134.6 \times 10^6)(20)} = 7.96\ \text{MPa}$.
5. The average over the two webs alone,
   $V/A_{\text{web}} = 40\,000/(2 \times 10 \times 276) = 7.25\ \text{MPa}$, is
   within 10 percent of it: the webs carry nearly all of the shear force. The
   weld force depends on $V$, not on $M$, so it is largest along the lengths
   of the boom where $V$ is largest. A weld is sized from a force per unit
   length like this one.

## Check yourself

**1.** In Example 1 the crate is set down with its skids 300 mm from the rack
beams instead of 150 mm. Which check governs now, and are the stringers still
adequate?

??? note "Answer"
    $V$ is still 1962 N, so the shear check stays at 0.92 of the allowable.
    $M = (1962)(300) = 588\,600$ N mm, so
    $\sigma = 588\,600/67\,690 = 8.70$ MPa, which is 1.09 of the allowable.
    Bending governs and the stringers are overloaded. The skids have moved
    past the 253 mm at which the two checks are equal.

**2.** In Example 2, the welds are made intermittent instead: 50 mm of weld,
then a 100 mm gap, repeated, so the pattern repeats every 150 mm. What force
per millimeter must each weld segment carry?

??? note "Answer"
    Each segment collects the force from 150 mm of joint on 50 mm of weld:
    $51.3 \times 150/50 = 154$ N/mm, three times the continuous value.

**3.** Where on the cross section of a solid round shaft in bending is the
transverse shear stress largest, and how does it compare with $V/A$?

??? note "Answer"
    At the neutral axis, where it is $4V/(3A)$, a third larger than the
    average ([Table 3-1, p. 121][T3-1]). It is zero at the top and bottom of
    the shaft, where the bending stress is largest.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Transverse shear stress | $\tau = \dfrac{VQ}{Ib}$ | the shear stress at any cut parallel to the neutral axis | as for bending; $\tau$ averaged across the width $b$ |
| First moment of area | $Q = A'\bar{y}'$ | the area beyond the cut, about the neutral axis | largest for a cut at the neutral axis |
| Largest shear stress, common sections | rectangle $\dfrac{3V}{2A}$; solid round $\dfrac{4V}{3A}$; thin-walled tube $\dfrac{2V}{A}$; I or box $\approx \dfrac{V}{A_{\text{web}}}$ | a quick check at the neutral axis | [Table 3-1, p. 121][T3-1] |
| Force per unit length on a joint | $f = \dfrac{VQ}{I}$ | sizing glue lines, welds and fastener spacing in built-up parts | $Q$ of the area on the far side of the joint |

Symbols: $V$ shear force (N), $Q$ first moment of area (mm³), $I$ second moment
of area (mm⁴), $b$ width at the cut (mm), $A$ area (mm²), $f$ force per unit
length along a joint (N/mm). All are in Shigley [§3-11, p. 118][S3-11];
worked [Example 3-9, p. 123][X3-9], and [Example 3-10, p. 124][X3-10], are
further practice.

<!-- shigley-links -->
[F3-22]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/46[data-uuid-e991d14502e148ab8ccc8de566e0a50c]/4/2[data-uuid-3f35401ca7224071931252f3e9faecae]/4/1:23[ess%2Ces%20]
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
[X3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/106[data-uuid-112ff0686cbd45f390c0cfcee3e7d6a1]/2[data-uuid-39c0c4edff10440482a327a878669361]/1:9[e%203%2C%E2%80%939]
[X3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/110[data-uuid-07e81c93d4cd4a358e0c525278303dd4]/2[data-uuid-87885e8b445944efb93b353dedf2b952]/1:10[%203%E2%80%93%2C10]
