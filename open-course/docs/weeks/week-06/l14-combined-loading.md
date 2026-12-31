# L14: Combined loading and deflection, worked

**Pre-class (required):** step through the
[L14 presentation](slides/l14-combined-loading-pre-class.html){target=_blank}
and read Shigley [§3-6, p. 102][S3-6], Mohr's circle for plane stress, with
worked [Example 3-4, p. 104][X3-4]; [§3-12, p. 126][S3-12], torsion; and
[§4-5, p. 187][S4-5] again, for the overhang case.

## What you already know

[L2](../week-01/l2-axial-torsion-mohr.md) drew Mohr's circle for a stress
element, and [L8](../week-04/l8-critical-point.md) found the critical point
of a part loaded several ways at once.
[L11](../week-05/l11-deflection.md) and
[L12](../week-05/l12-deflection-design.md) found how far a beam or shaft
deflects, including a shaft that overhangs its bearing. This lecture puts the
two together on one part: the same loads that stress a shaft also move it,
and a design has to pass both checks.

## The idea: one free body, two questions

**The free body serves both checks.** Draw the part with its loads and
reactions once. The moment and torque diagrams then give the stress at every
section, and the same moment, through $EI$, gives the deflection.

**The critical point for stress is where the loads add.** On a round shaft
that bends and twists, the bending stress is largest on the surface at the
section of largest moment, and the torsional shear is largest on the whole
surface wherever the torque is carried. The point on the surface at the
section of largest moment, on the tension side, carries both at their largest
values. Its stress element has one normal stress and one shear stress, and
Mohr's circle turns them into principal stresses.

**The critical place for deflection is where the function is.** A paddle has
to clear its bowl, a cutting tool sets a diameter, a gear has to stay in mesh.
The deflection that matters is the one at that point, which is often not the
largest deflection along the part.

## The equations

**Stresses on the surface of a solid round shaft.** For a shaft of diameter
$d$ carrying bending moment $M$ and torque $T$ at a section, the bending
stress at the surface ([§3-10, p. 114][S3-10]) and the torsional shear stress
at the surface ([§3-12, p. 126][S3-12]) are

$$
\sigma = \frac{Mc}{I} = \frac{32 M}{\pi d^3}
$$

$$
\tau = \frac{Tr}{J} = \frac{16 T}{\pi d^3}
$$

Here $c = r = d/2$, $I = \pi d^4/64$ and $J = \pi d^4/32$. Both apply to a
solid round section in the elastic range, away from shoulders, keyways and
holes, which raise the stress ([L7](../week-03/l7-stress-concentrations.md)).

**Mohr's circle for that element.** With $x$ along the shaft axis,
$\sigma_x = \sigma$, $\sigma_y = 0$ and $\tau_{xy} = \pm\tau$ (the sign
follows the direction of the torque). The center and radius of the circle
([Eq. (3-14), p. 104][E3-14]) are

$$
C = \frac{\sigma_x + \sigma_y}{2}
$$

$$
R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}
$$

and the two principal stresses in the plane of the element are $C + R$ and
$C - R$. The surface is free, so the third principal stress is zero. For this
element $C - R$ is negative, so the ordered principal stresses are
$\sigma_1 = C + R$, $\sigma_2 = 0$ and $\sigma_3 = C - R$, and the largest
shear stress is $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = R$. The principal
direction is turned from the $x$ axis by $\phi_p$, from
$\tan 2\phi_p = 2\tau_{xy}/(\sigma_x - \sigma_y)$
([Eq. (3-13), p. 104][E3-13]).

**Deflection of an overhang.** A shaft in bearings A and B, $l$ apart, with a
force $F$ on an overhang $a$ beyond B, deflects at the end of the overhang,
point C (a point on the shaft, not the circle's center), by (from
[L12](../week-05/l12-deflection-design.md))

$$
y_C = -\frac{F a^2 (l + a)}{3EI}.
$$

The term $F a^3/(3EI)$ is the overhang bending as a cantilever from B, and
$F a^2 l/(3EI)$ is the overhang turning with the shaft as it tilts in the
bearings. Both treat the bearings as simple supports.

**Deflection under an off-center force.** A simple span $l$ with a force $F$
at distance $a$ from one support and $b = l - a$ from the other deflects
under the force by

$$
y = -\frac{F a^2 b^2}{3EIl},
$$

which is the simple-supports, intermediate-load case of
[Table A-9, p. 1047][TA-9] read at $x = a$. The largest deflection is not
under the force: it lies in the longer segment, at
$x = \sqrt{(l^2 - b^2)/3}$ from the far support when $b < a$.

## Example 1: a mixer shaft that bends and twists

![CAD model of a vertical dough mixer: a motor on a column drives a 25 mm shaft through bearings A and B, 150 mm apart; the shaft reaches 600 mm below bearing B to a paddle in a bowl, which is pushed sideways by 150 N and resists a torque of 60 N m](figures/l14-ex1-mixer.png)

*Vertical dough mixer. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l14-ex1-mixer.step)).*

**Given.** A dough mixer drives its paddle through a solid steel shaft,
$d = 25$ mm, that runs in two bearings, A above B, $l = 150$ mm apart. The
paddle hangs $a = 600$ mm below bearing B. Mixing, the dough resists the
paddle with a torque $T = 60$ N m (1.5 kW at 240 rev/min) and pushes it
sideways with a resultant $F = 150$ N acting at the paddle. $E = 207$ GPa.
The paddle clears the bowl wall by 5 mm.

**Find.** The principal stresses at the critical point of the shaft, and how
much of the 5 mm clearance the paddle's deflection uses.

**Assumptions.** The bearings act as simple supports. The motor delivers the
torque above bearing A, so the whole shaft below it carries $T$. The paddle's
weight acts along the vertical shaft and is left out.

**Solution.**

1. Free body: moments about A and then about B give the bearing forces,
   $R_A = F a/l = (150)(600)/150 = 600$ N and
   $R_B = F(l + a)/l = (150)(750)/150 = 750$ N, opposite in direction. Each
   bearing carries 4 to 5 times the paddle force.
2. The bending moment is largest at bearing B, $M = F a = (150)(0.600) = 90$ N m,
   and the torque there is the full 60 N m. The critical point is on the
   shaft's surface at B, on the side the bending stretches.
3. Stresses there:
   $\sigma = \dfrac{32M}{\pi d^3} = \dfrac{32(90\,000)}{\pi (25)^3} = 58.67\ \text{MPa}$ and
   $\tau = \dfrac{16T}{\pi d^3} = \dfrac{16(60\,000)}{\pi (25)^3} = 19.56\ \text{MPa}$.
4. Mohr's circle: $C = 58.67/2 = 29.34$ MPa and
   $R = \sqrt{29.34^2 + 19.56^2} = 35.26$ MPa, so $\sigma_1 = 64.6$ MPa,
   $\sigma_2 = 0$ and $\sigma_3 = -5.9$ MPa, with $\tau_{\max} = 35.3$ MPa.
   $\tan 2\phi_p = 2(19.56)/58.67$ gives $\phi_p = 16.8°$: $\sigma_1$ is turned
   16.8° from the shaft axis toward the direction of the shear on the $x$
   face.
5. Deflection at the paddle, point C at the end of the overhang, with
   $I = \pi d^4/64 = 19\,175\ \text{mm}^4$ and
   $EI = 3.969 \times 10^9\ \text{N mm}^2$:
   $|y_C| = \dfrac{F a^2 (l + a)}{3EI} = \dfrac{(150)(600)^2(750)}{3(3.969 \times 10^9)} = 3.40\ \text{mm}$,
   of which 2.72 mm is the overhang bending and 0.68 mm (20 percent) is the
   shaft tilting in its bearings.
6. **Critical result: $\sigma_1 = 64.6$ MPa and $\sigma_3 = -5.9$ MPa at the
   surface by bearing B, and the paddle moves 3.40 mm, 68 percent of its
   clearance.** The stress is modest for steel; the deflection is the check
   that is close.

![Left: the stress element at the critical point, 58.7 MPa normal stress along the shaft axis and 19.6 MPa shear. Right: its Mohr's circle, center 29.3 MPa and radius 35.3 MPa, giving principal stresses of 64.6 and -5.9 MPa at 2 phi_p = 33.7 degrees from point x](figures/l14-ex1-mohr.png)

*Stress element at bearing B and its Mohr's circle. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The torque alone would give principal stresses of
$\pm 19.6$ MPa and the bending alone 58.7 MPa; together, $\sigma_1$ is larger
than either, and $\tau_{\max}$ exceeds both $\tau$ and $\sigma/2$, as it must
when both act on the same element.

## Example 2: a lathe bar turned between centers

![CAD model of a lathe set-up: a 25 mm bar 400 mm long between a headstock center and a tailstock center, with a cutting tool 100 mm from the tailstock center pushing the bar away with 300 N](figures/l14-ex2-lathe.png)

*Bar turned between centers. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l14-ex2-lathe.step)).*

**Given.** A steel bar, $d = 25$ mm, is turned between a headstock center and
a tailstock center $l = 400$ mm apart, which act as simple supports. The
cutting force pushes the bar away from the tool with $F = 300$ N. $E = 207$
GPa, so $EI = 3.969 \times 10^9\ \text{N mm}^2$ as in Example 1.

**Find.** How far oversize the diameter is cut when the tool is 100 mm from
the tailstock center, and the largest diameter error along the bar.

**Assumptions.** The centers do not move. The cutting force is constant along
the cut. The tool removes material to a fixed radius measured from the line
of centers, so wherever the bar has moved away from it, the diameter comes out
oversize by twice that movement.

**Solution.**

1. With the tool 100 mm from the tailstock center, $a = 300$ mm and
   $b = 100$ mm. Under the tool:
   $|y| = \dfrac{F a^2 b^2}{3EIl} = \dfrac{(300)(300)^2(100)^2}{3(3.969 \times 10^9)(400)} = 0.0567\ \text{mm}$.
2. Diameter error there: $2(0.0567) = 0.113$ mm.
3. As the tool travels, $a$ and $b$ change. $a^2 b^2$ is largest when
   $a = b = l/2$, so the error is largest with the tool at midspan:
   $2\,\dfrac{F l^3}{48EI} = 2\,\dfrac{(300)(400)^3}{48(3.969 \times 10^9)} = 2(0.1008) = 0.202\ \text{mm}$.
4. **Critical result: 0.113 mm oversize at the tool, and 0.202 mm at
   midspan; the bar comes out barrel-shaped, true at the centers and fattest
   in the middle.** A steady rest under the middle of the bar, or a lighter
   finishing cut, reduces the error; L15 shows what holding one end in a
   chuck does.

![Diameter error against tool position along the bar: zero at both centers, 0.113 mm with the tool 100 mm from the tailstock center, and largest, 0.202 mm, at midspan](figures/l14-ex2-lathe-error.png)

*Diameter error along the bar. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The error is zero at the centers, where the bar cannot
move, and symmetric about midspan, because a force at $a$ from one center
moves the bar under it as much as a force at $a$ from the other.

## Check yourself

**1.** The mixer in Example 1 is run in reverse, so the torque changes
direction. What happens to the principal stresses at the critical point?

??? note "Answer"
    Their values do not change: $\sigma_1 = 64.6$ MPa and
    $\sigma_3 = -5.9$ MPa, because $\tau_{xy}$ enters $R$ squared. Only the
    principal direction changes: $\sigma_1$ is now turned 16.8° from the
    shaft axis to the other side.

**2.** The mixer's shaft is changed to $d = 30$ mm, with everything else the
same. Find the new $\sigma_1$ and the paddle's deflection.

??? note "Answer"
    Stress scales with $1/d^3$ and deflection with $1/d^4$:
    $\sigma = 34.0$ MPa, $\tau = 11.3$ MPa, so
    $\sigma_1 = 17.0 + \sqrt{17.0^2 + 11.3^2} = 37.4$ MPa, which is
    $64.6\,(25/30)^3$. The paddle moves $3.40\,(25/30)^4 = 1.64$ mm, a third of
    the clearance.

**3.** With the tool 100 mm from the tailstock center in Example 2, where is
the bar's largest deflection, and does it matter for the cut?

??? note "Answer"
    In the longer segment, where the slope of the simple-supports,
    intermediate-load case of [Table A-9, p. 1047][TA-9] is zero: at
    $x = \sqrt{(400^2 - 100^2)/3} = 223.6$ mm from the headstock center, and
    putting that $x$ back into the case gives
    $|y_{\max}| = F b (l^2 - b^2)^{3/2}/(9\sqrt{3}\,EIl) = 0.0704$ mm. It does
    not set the diameter: the tool cuts only where it is, so only the
    0.0567 mm under the tool matters.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Bending stress, solid round shaft | $\sigma = \dfrac{32M}{\pi d^3}$ | normal stress at the surface | elastic, away from stress raisers |
| Torsional shear, solid round shaft | $\tau = \dfrac{16T}{\pi d^3}$ | shear stress at the surface | same |
| Center of Mohr's circle | $C = \dfrac{\sigma_x + \sigma_y}{2}$ | in-plane principal stresses $C \pm R$ | plane stress |
| Radius of Mohr's circle | $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$ | in-plane principal stresses $C \pm R$ | plane stress |
| Principal direction | $\tan 2\phi_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}$ | angle from $x$ to a principal direction | plane stress |
| Largest shear stress | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | shear on the critical plane | any stress state, principal stresses ordered |
| Overhang deflection | $y_C = -\dfrac{F a^2 (l + a)}{3EI}$ | movement of the overhang's end C: a paddle, impeller or gear | simple supports, force at the overhang's end |
| Deflection under an off-center force | $y = -\dfrac{F a^2 b^2}{3EIl}$ | movement at the point of the force | simple supports, $a + b = l$ |

<!-- shigley-links -->
[E3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/6[data-uuid-7e376cf8afc944c68a9fcaf1819e46cc]/2[data-uuid-ef55bb9b65824fd08c8860843d6ab380]/2[data-uuid-7553d3b8377f4b30b2a0b1174fbc0145]/2/2/4[data-uuid-5293d669ca144cf5886a8a594c64aafe]
[E3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/34[data-uuid-885c8c4dbe11463eab000eafb2a7b685]/10[data-uuid-38e081fa95c24f69884c746c4bd495e6]/2[data-uuid-a3be6201c9a24a7a83e3648cc77fc4d8]/2[data-uuid-ddabbb61ce0a46bba8ca5003f17566b7]/2/2/4[data-uuid-1842e481979a4b56994703b2ce9af42a]
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[X3-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]
