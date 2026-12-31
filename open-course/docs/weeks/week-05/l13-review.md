# L13: Reactions, stress and deflection review

**Pre-class (required):** step through the
[L13 presentation](slides/l13-exam-review-pre-class.html){target=_blank}. The
[exams page](../../assessments/index.md) gives Exam 1's format, what it covers
and a practice exam; this page does not repeat them. Bring your questions to
class.

## What you already know

Everything on this page was taught in Weeks 1 to 5: free bodies and internal
loads in [Week 2](../week-02/index.md), bending and transverse shear stress in
[Week 3](../week-03/index.md), stress at a point, Mohr's circle, the torsion
of round shafts and the factor of safety in [Week 1](../week-01/index.md), and
deflection in [L11](l11-deflection.md) and
[L12](l12-deflection-design.md). This lecture runs them in order on two parts.

## The idea: one chain from the supports to the answer

Most questions about a loaded part follow the same chain, and each step uses
the one before it:

1. **Free body and reactions.** One reaction for each motion a support
   prevents; equilibrium gives them ([Shigley §3-1, p. 92][S3-1]).
2. **Internal loads.** $V(x)$, $M(x)$, and any torque or axial force along
   the part; the largest $|M|$ (or $T$) locates the critical section
   ([§3-2, p. 94][S3-2]).
3. **Critical point.** In that section, bending stress is largest at the
   fiber farthest from the neutral axis, transverse shear at the neutral axis,
   and torsional shear at the outer surface.
4. **Stress state.** The stresses at that point, and the principal stresses
   from Mohr's circle ([§3-6, p. 102][S3-6]).
5. **Deflection.** Integration or superposition for bending
   ([§4-5, p. 187][S4-5]), $\theta = Tl/(GJ)$ for twist.
6. **Strength or limit.** Compare the result with what the part can take:
   $n = S_y/\sigma$ for a single normal stress ([§1-11, p. 15][S1-11]), or a
   deflection against its limit. A stress state with shear in it needs a
   failure theory, which comes in Weeks 6 and 7.

A check at each step catches most errors before they reach the answer:
reactions that balance moments about a second point, diagrams that close,
units carried through every substitution, and a result compared with
something known.

## The equations

Shigley gives them in [§3-10, p. 114][S3-10] (bending),
[§3-11, p. 118][S3-11] (transverse shear), [§3-12, p. 126][S3-12] (torsion)
and [Eq. (3-35)][E3-35] (angle of twist):

$$
\sigma = \frac{M c}{I} \qquad \text{(bending)}
$$

$$
\tau = \frac{V Q}{I b} \qquad \text{(transverse shear)}
$$

$$
\tau = \frac{T r}{J} \qquad \text{(torsion)}
$$

$$
J = \frac{\pi\left(d_o^4 - d_i^4\right)}{32} \qquad \text{(round section)}
$$

$$
\theta = \frac{T l}{G J} \qquad \text{(angle of twist)}
$$

Here $M$ is the bending moment (N mm), $c$ the distance from the neutral axis
to the point (mm), $I$ the second moment of area about the neutral axis (mm⁴),
$V$ the shear force (N), $Q$ the first moment about the neutral axis of the
area beyond the point (mm³), $b$ the width of the section at the point (mm),
$T$ the torque (N mm), $r$ the radius to the point (mm), $J$ the polar second
moment of area (mm⁴), $d_o$ and $d_i$ the outside and inside diameters of a
tube (mm), with $d_i = 0$ for a solid shaft, $l$ the length of the shaft (mm),
$G$ the shear modulus (MPa) and $\theta$ the angle of twist (rad). For a solid round section
the largest transverse shear, at the neutral axis, is $4V/(3A)$, with $A$ the
area of the section; for a rectangle it is $3V/(2A)$. Each formula holds for linear elastic material;
$Mc/I$ and $VQ/(Ib)$ for slender beams, and $Tr/J$ for round shafts.

## Example 1: a loaded barbell resting on a rack

![CAD model of a barbell resting in two J-hooks A and B, 1220 mm apart, with a stack of plates on each sleeve centered 250 mm outside its hook](figures/l13-ex1-barbell.png)

*Barbell racked on two J-hooks. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l13-ex1-barbell.step)).*

**Given.** The bar is a solid steel shaft, $d = 28$ mm, resting on hooks A and
B, $l = 1220$ mm apart, which act as simple supports. Each sleeve carries
100 kg of plates, centered $a = 250$ mm outside its hook. The bar is
cold-drawn 1018 steel, $S_y = 370$ MPa ([Table A-20, p. 1074][TA-20]), with
$E = 207$ GPa. The bar's own weight is neglected.

**Find.** The reactions, the shear and moment diagrams, the largest bending
and transverse shear stresses and where they act, the factor of safety
against yielding, how far the plates drop, and how far the middle of the bar
rises.

![Loading, shear, moment and deflection diagrams of the bar: 981 N at each end, 981 N reactions at the hooks, shear of -981, 0 and +981 N, a constant moment of -245 N m between the hooks, and a deflected shape with the ends 6.81 mm down and the middle 7.31 mm up](figures/l13-ex1-barbell-vm.png)

*Loading, shear, moment and deflected shape of the bar (deflection
exaggerated). Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Each stack weighs $F = mg = (100)(9.81) = 981$ N. By symmetry,
   $R_A = R_B = 981$ N up.
2. Shear: $V = -981$ N on the left overhang, $0$ between the hooks, and
   $+981$ N on the right overhang.
3. Moment: from zero at the left end to $M = -F a = -(981)(0.250) = -245$ N m
   at hook A, constant between the hooks, and back to zero at the right end.
   The whole span between the hooks is critical, hogging, with the top fiber
   in tension.
4. $I = \dfrac{\pi d^4}{64} = \dfrac{\pi (28)^4}{64} = 30\,172\ \text{mm}^4$ and
   $c = 14$ mm, so
   $\sigma = \dfrac{M c}{I} = \dfrac{(245\,250)(14)}{30\,172} = 113.8\ \text{MPa}$,
   tension on top and compression underneath.
5. Transverse shear is largest on the overhangs, at the neutral axis:
   $\tau = \dfrac{4V}{3A} = \dfrac{4(981)}{3(615.8)} = 2.12\ \text{MPa}$, 2 percent
   of the bending stress.
6. Deflection, by superposition. The equal end moments tilt the bar at each
   hook by $|\theta_A| = \dfrac{|M|\, l}{2EI} = \dfrac{(245\,250)(1220)}{2(207\,000)(30\,172)} = 0.0240\ \text{rad}$
   and lift its middle by $\dfrac{|M|\, l^2}{8EI} = 7.31\ \text{mm}$ (the
   simple-supports, moment-load case of [Table A-9, p. 1047][TA-9], used at
   both ends).
7. Each overhang turns with that tilt and also bends as a cantilever:
   $|\theta_A|\, a + \dfrac{F a^3}{3EI} = 5.99 + 0.82 = 6.81\ \text{mm}$.
8. Strength: the top fiber carries a single normal stress (the transverse
   shear acts elsewhere, at the neutral axis), so
   $n = S_y/\sigma = 370/113.8 = 3.25$.
9. **Critical result: 113.8 MPa along the top of the bar between the hooks,
   so $n = 3.25$ against yielding.** The plates sit 6.81 mm low and the middle
   of the bar bows 7.31 mm up, the bend lifters see in a loaded bar.

## Example 2: the hollow steering shaft of a car

![CAD model of a steering wheel on a hollow steering shaft 600 mm long, 22 mm outside and 16 mm inside, ending at a universal joint](figures/l13-ex2-steering.png)

*Steering wheel, hollow shaft and universal joint. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l13-ex2-steering.step)).*

**Given.** The steering shaft is a steel tube, $d_o = 22$ mm and
$d_i = 16$ mm, $l = 600$ mm from the wheel to the universal joint. Parking,
the driver turns the wheel with $T = 40$ N m against the steering gear.
$G = 79.3$ GPa.

**Find.** The largest shear stress, the principal stresses at the surface and
their directions, and the twist between the wheel and the joint. Compare with
a solid shaft of the same outside diameter.

![Surface element of the shaft in pure shear of 26.6 MPa, its Mohr's circle centered at the origin with radius 26.6 MPa, and the principal element turned 45 degrees with 26.6 MPa tension and compression](figures/l13-ex2-steering-mohr.png)

*Surface element, Mohr's circle (clockwise shear plotted up) and principal
element. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. $J = \dfrac{\pi (d_o^4 - d_i^4)}{32} = \dfrac{\pi (22^4 - 16^4)}{32} = 16\,564\ \text{mm}^4$.
2. At the outer surface, $r = 11$ mm:
   $\tau_{\max} = \dfrac{T r}{J} = \dfrac{(40\,000)(11)}{16\,564} = 26.6\ \text{MPa}$;
   at the bore it is 19.3 MPa.
3. A surface element with $x$ along the axis is in pure shear. Mohr's circle
   is centered at the origin with radius 26.6 MPa, so $\sigma_1 = 26.6$ MPa,
   $\sigma_2 = 0$ (normal to the free surface) and $\sigma_3 = -26.6$ MPa, on
   planes at 45 degrees to the axis.
4. Twist: $\theta = \dfrac{T l}{G J} = \dfrac{(40\,000)(600)}{(79\,300)(16\,564)} = 0.0183\ \text{rad} = 1.05°$.
5. A solid 22 mm shaft has $J = \pi (22)^4/32 = 22\,998\ \text{mm}^4$ and
   $\tau_{\max} = 19.1$ MPa. The tube has 47 percent of its material and
   72 percent of its $J$, so 72 percent of its torsional stiffness.
6. **Critical result: $\tau_{\max} = 26.6$ MPa at the outer surface, and a
   twist of 1.05 degrees** that the driver feels as play in the wheel.

## Check yourself

**1.** The lifter in Example 1 loads 140 kg on the left sleeve and leaves
100 kg on the right. Where is the critical section now, and how large is the
bending stress there?

??? note "Answer"
    The stacks weigh $(140)(9.81) = 1373.4$ N and $(100)(9.81) = 981$ N.
    Moments about A, with the left stack 250 mm left of A and the right stack
    1470 mm right of it: $R_B = (981 \times 1470 - 1373.4 \times 250)/1220 = 900.6$ N,
    and $R_A = 1373.4 + 981 - 900.6 = 1453.8$ N. The moment is $-343$ N m at A and
    $-245$ N m at B, linear between them, so the critical section is at hook
    A, with $\sigma = (343\,350)(14)/30\,172 = 159$ MPa.

**2.** A cantilever with a force at its tip and a simply supported beam with
the same force at midspan have the same $F$, $l$, $E$ and $I$. How do their
largest deflections compare?

??? note "Answer"
    $F l^3/(3EI)$ against $F l^3/(48EI)$: the cantilever deflects 16 times as
    much. Choosing the right support case matters more than the arithmetic.

**3.** In Example 2 the steering should feel stiffer: no more than 0.75
degrees of twist at 40 N m. Keeping the 16 mm bore, what whole-millimeter
outside diameter is needed?

??? note "Answer"
    $J_{\text{req}} = T l/(G\theta) = (40\,000)(600)/[(79\,300)(0.01309)] = 23\,120\ \text{mm}^4$,
    so $d_o^4 = 32 J/\pi + 16^4$ and $d_o = 23.4$ mm. Choose 24 mm, which
    twists 0.66 degrees.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Equilibrium, Eqs. (3-1) and (3-2) | $\sum F = 0$, $\sum M = 0$ | reactions | the part is at rest |
| Bending stress, §3-10 | $\sigma = \dfrac{Mc}{I}$ | largest at the outer fiber of the critical section | linear elastic, slender beam |
| Transverse shear, §3-11 | $\tau = \dfrac{VQ}{Ib}$; $\dfrac{4V}{3A}$ solid round, $\dfrac{3V}{2A}$ rectangle | largest at the neutral axis | same |
| Torsion, §3-12 | $\tau = \dfrac{Tr}{J}$, $J = \dfrac{\pi (d_o^4 - d_i^4)}{32}$ | shear at radius $r$ in a round shaft or tube | round section, linear elastic |
| Angle of twist, Eq. (3-35) | $\theta = \dfrac{Tl}{GJ}$ | twist over a length | same |
| Mohr's circle, §3-6 | $C = \dfrac{\sigma_x + \sigma_y}{2}$, $R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$ | principal stresses $C \pm R$ | plane stress |
| Equal end moments on a simple span | $\theta_{\text{end}} = \dfrac{M l}{2EI}$, $y_{\text{mid}} = \dfrac{M l^2}{8EI}$ | tilt at the supports and rise at midspan | Table A-9 moment-load case, twice |

Deflection by integration and the other Table A-9 cases are in the
[L11](l11-deflection.md) and [L12](l12-deflection-design.md) summaries.

<!-- shigley-links -->
[E3-35]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/14[data-uuid-c32ff8312b61439790c131d310f9a93c]/2[data-uuid-2f0da1185ee7449dac48bd95c84715bf]/2[data-uuid-0ada269c47bd47c0bd7707423ddf213e]/2/2/4[data-uuid-7cb609f8fdad489495a2c9235bdc2e02]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[S3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
