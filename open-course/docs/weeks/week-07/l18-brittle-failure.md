# L18: Static failure of brittle parts

**Pre-class (required):** step through the
[L18 presentation](slides/l18-brittle-failure-pre-class.html){target=_blank}
and read Shigley [§5-8, p. 274][S5-8], the maximum-normal-stress theory;
[§5-9, p. 275][S5-9], the modifications of the Mohr theory, with its worked
Example 5-5 (no link available); and [§5-10, p. 277][S5-10], the summary for
brittle materials.

## What you already know

[L17](l17-ductile-failure.md) predicted yielding of ductile parts from the
largest shear stress or the distortion energy, both measured against one
strength, $S_y$, that is the same in tension and compression. A brittle
material, such as gray cast iron, chalk, glass or many ceramics, breaks with
little or no yielding: its elongation at fracture is under about 5 percent.
It has an ultimate strength in tension, $S_{ut}$, and a much larger one in
compression, $S_{uc}$.

## The idea: flaws open in tension and close in compression

**A brittle part breaks from its worst flaw.** Gray iron is full of graphite
flakes, and glass and ceramics carry microscopic cracks. Tension opens them
and a crack runs; compression presses them shut, and the material has to be
crushed or sheared instead. That is why $S_{uc}$ is several times $S_{ut}$:
3.5 times for the gray iron used below. A failure theory for brittle parts
must therefore treat tension and compression differently.

**Three theories, in increasing realism.** The maximum-normal-stress theory
says fracture happens when $\sigma_1$ reaches $S_{ut}$ or $\sigma_3$ reaches
$-S_{uc}$. It is not safe when one principal stress is tensile and the other
compressive, and is not used for design. The **brittle Coulomb-Mohr theory
(BCM)**
draws the Mohr's circles of a tension test at fracture and a compression test
at fracture and joins them with a straight tangent line: a stress state whose
circle touches that line fractures. The **modified-Mohr theory (MM)** follows
the maximum-normal-stress theory while the compressive principal stress is no
larger than the tensile one, and beyond that a straight line from
$(S_{ut}, -S_{ut})$ to $(0, -S_{uc})$, outside the Coulomb-Mohr line. Tests on
gray iron with one tensile and one compressive principal stress fall closer to
MM; BCM is the conservative choice.

**Check the tension side.** With $S_{uc}$ several times $S_{ut}$, a brittle
part nearly always breaks where the stress is tensile, even when the
compressive stress elsewhere is as large.

## The equations

With the two in-plane principal stresses $\sigma_A \ge \sigma_B$ and the third
zero (plane stress), the factor of safety against fracture is:

| Stress state | Coulomb-Mohr (BCM) | Modified Mohr (MM) |
|---|---|---|
| $\sigma_A \ge \sigma_B \ge 0$ | $n = S_{ut}/\sigma_A$ | $n = S_{ut}/\sigma_A$ |
| $\sigma_A \ge 0 \ge \sigma_B$ | $\dfrac{1}{n} = \dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}}$ | $n = S_{ut}/\sigma_A$ if $\sigma_B \ge -\sigma_A$; otherwise $\dfrac{1}{n} = \dfrac{(S_{uc} - S_{ut})\,\sigma_A}{S_{uc} S_{ut}} - \dfrac{\sigma_B}{S_{uc}}$ |
| $0 \ge \sigma_A \ge \sigma_B$ | $n = -S_{uc}/\sigma_B$ | $n = -S_{uc}/\sigma_B$ |

In pure shear, $\sigma_A = \tau$ and $\sigma_B = -\tau$: BCM predicts fracture
at $\tau = S_{ut} S_{uc}/(S_{ut} + S_{uc})$ and MM at $\tau = S_{ut}$. Both
theories apply to brittle materials under steady loads; neither has anything
to say about yielding, because there is none.

**Axial force and bending together** (needed for Example 2). A section of area
$A$ carrying an axial force $F$ and a bending moment $M$ has, at the edge a
distance $c$ from the neutral axis, $\sigma = F/A \pm Mc/I$; for a rectangle
$b$ wide and $h$ deep, $Mc/I = 6M/(bh^2)$. The two edges carry different
stresses, one tensile and one compressive or less tensile, each a single
normal stress.

Breaking chalk and a Tootsie Roll side by side in the
[brittle versus ductile failure tutorial](../../brittle-ductile-failure/index.html)
shows the difference in the fracture surfaces (optional).

## Example 1: a cast-iron coupling hub when the conveyor jams

![CAD model of a rigid flange coupling: two gray-iron halves, each with a hub 60 mm in outside diameter bored for a 40 mm shaft with a keyway, bolted together through their flanges](figures/l18-ex1-coupling.png)

*Rigid flange coupling. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l18-ex1-coupling.step)).*

**Given.** A rigid flange coupling joins a gearmotor to a conveyor's drive
shaft. Each half is cast in class 30 gray iron, $S_{ut} = 214$ MPa and
$S_{uc} = 752$ MPa (Shigley Table A-24; no link available). Each hub has a
40 mm bore and a 60 mm outside diameter. When the conveyor jams, the motor's
stall torque through the gearbox reaches $T = 1500$ N m.

**Find.** The factor of safety of the hub against fracture at the jam torque,
by both brittle theories.

**Assumptions.** The hub is a hollow round section in pure torsion. The
keyway is left out here; [L19](l19-choosing-a-theory.md) takes up when a
stress concentration counts, and in a brittle hub it does. The jam is treated
as a steady overload; a sudden jam, with the motor's inertia behind it, would
raise the torque further.

**Solution.**

1. $J = \dfrac{\pi\,(60^4 - 40^4)}{32} = 1.021 \times 10^6\ \text{mm}^4$, and at
   the outer surface
   $\tau = \dfrac{T r_o}{J} = \dfrac{(1.5 \times 10^6)(30)}{1.021 \times 10^6} = 44.07$ MPa.
2. Pure shear: $\sigma_A = 44.07$ MPa and $\sigma_B = -44.07$ MPa, one tensile
   and one compressive, with $\sigma_B = -\sigma_A$.
3. BCM:
   $\dfrac{1}{n} = \dfrac{44.07}{214} + \dfrac{44.07}{752}$, so $n = 3.78$.
4. MM: $\sigma_B = -\sigma_A$ is the edge of the region where the tensile
   stress alone decides, so $n = 214/44.07 = 4.86$.
5. **Critical result: $n = 3.78$ by BCM and 4.86 by MM.** MM's factor is 28
   percent higher, the largest gap the two theories have: in pure shear BCM
   predicts fracture at $\tau = (214)(752)/(214 + 752) = 167$ MPa, MM at
   214 MPa. The hub survives the jam by either theory, before the keyway's
   stress concentration is counted.

![The Coulomb-Mohr and modified-Mohr boundaries for class 30 gray iron in the sigma_A, sigma_B plane, with S_ut = 214 MPa and S_uc = 752 MPa, and the hub's pure-shear state at (44.1, -44.1) MPa with its load line reaching BCM at n = 3.78 and MM at n = 4.86](figures/l18-ex1-envelopes.png)

*The brittle failure boundaries and the hub's stress state. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The steel shaft in the coupling carries
$16T/(\pi d^3) = 16(1.5 \times 10^6)/[\pi (40)^3] = 119$ MPa at the jam. The
hub's stress is lower because its section is larger, which is how a cast-iron
hub is made to work with a steel shaft.

## Example 2: the frame of an arbor press

![CAD model of a hand arbor press: a gray-iron C-frame on a base, a vertical ram with a rack worked by a long handle, and the throat of the frame 150 mm from the ram's axis](figures/l18-ex2-press.png)

*Hand arbor press with a cast-iron C-frame. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l18-ex2-press.step)).*

**Given.** A hand arbor press pushes a bearing onto a shaft with
$F = 10$ kN. Its C-frame is class 30 gray iron (the strengths above). At the
throat, the frame's section is a rectangle $b = 40$ mm thick and $h = 80$ mm
deep, and the ram's line of action is $e = 150$ mm from the section's centroid.

**Find.** The factor of safety of the throat against fracture, and which edge
of the section decides it.

**Assumptions.** The section is in the straight part of the throat, where the
straight-beam formula applies. At the curved corners above and below it,
curvature raises the inner-edge stress ([§3-18, p. 146][S3-18]), which this
estimate does not cover. Each edge carries a single normal stress. The load
is steady.

**Solution.**

1. Cut the frame through the throat. The upper part is held in equilibrium
   by an axial pull $F = 10$ kN and a moment
   $M = F e = (10\,000)(150) = 1.5 \times 10^6$ N mm that opens the throat.
2. $A = (40)(80) = 3200\ \text{mm}^2$, so $F/A = 3.125$ MPa; and
   $Mc/I = \dfrac{6M}{bh^2} = \dfrac{6(1.5 \times 10^6)}{(40)(80)^2} = 35.16$ MPa.
3. Inner edge, nearest the ram: $\sigma = 3.125 + 35.16 = 38.3$ MPa, tension.
   Outer edge: $\sigma = 3.125 - 35.16 = -32.0$ MPa, compression.
4. Each edge is uniaxial, so all three brittle theories give the same result:
   inner edge $n = 214/38.3 = 5.59$; outer edge $n = 752/32.0 = 23.5$.
5. **Critical result: $n = 5.6$, at the inner edge, in tension.** The outer
   edge carries nearly as large a stress, but in compression, with 4.2 times
   the margin. This is why press frames are cast as T or I sections with the
   heavier flange on the inner edge: it moves the neutral axis toward the
   tension side and puts the material where the tensile stress is.

![Stress across the throat section from the inner edge, plus 38.3 MPa in tension, to the outer edge, minus 32.0 MPa in compression, with the zero-stress line shifted 3.6 mm toward the outer edge by the axial pull](figures/l18-ex2-section.png)

*Stress across the throat. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Bending adds as much stress at one edge as it takes away
at the other, so the average of the two edge stresses is the axial part
alone: $(38.3 - 32.0)/2 = 3.15$ MPa, which is $F/A = 3.125$ MPa to the
rounding of the edge stresses.

## Check yourself

**1.** A gray-iron part (the strengths above) has
$(\sigma_A, \sigma_B) = (30, -90)$ MPa at its critical point. Find the factor
of safety by both theories.

??? note "Answer"
    One tensile and one compressive principal stress, with
    $\sigma_B < -\sigma_A$. BCM: $1/n = 30/214 + 90/752$, so $n = 3.85$. MM:
    $1/n = (752 - 214)(30)/[(752)(214)] + 90/752$, so $n = 4.55$.

**2.** Why would a T-section, with its flange at the inner edge, serve the
press frame of Example 2 better than a rectangle of the same area?

??? note "Answer"
    The flange pulls the neutral axis toward the inner edge, so the tensile
    edge sits closer to it than the compressive edge, and the tensile stress
    falls while the compressive stress rises. Gray iron is 3.5 times stronger
    in compression, so trading tensile stress for compressive stress raises
    the factor of safety of the weaker side.

**3.** A gray-iron machine base is in equal compression of 300 MPa in two
directions, with the third principal stress zero. Does it fracture?

??? note "Answer"
    No. Both principal stresses are compressive, so every theory gives
    $n = S_{uc}/300 = 752/300 = 2.51$. The same stresses in tension would
    break it at once: $214/300 = 0.71$.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Coulomb-Mohr, mixed signs | $\dfrac{1}{n} = \dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}}$ | factor of safety against fracture, conservative | brittle, $\sigma_A \ge 0 \ge \sigma_B$ |
| Modified Mohr, mixed signs | $n = \dfrac{S_{ut}}{\sigma_A}$ if $\sigma_B \ge -\sigma_A$, else $\dfrac{1}{n} = \dfrac{(S_{uc} - S_{ut})\sigma_A}{S_{uc} S_{ut}} - \dfrac{\sigma_B}{S_{uc}}$ | factor of safety against fracture, best estimate | brittle, $\sigma_A \ge 0 \ge \sigma_B$ |
| Both tensile | $n = \dfrac{S_{ut}}{\sigma_A}$ | fracture in tension | brittle, $\sigma_A \ge \sigma_B \ge 0$ |
| Both compressive | $n = -\dfrac{S_{uc}}{\sigma_B}$ | fracture in compression | brittle, $0 \ge \sigma_A \ge \sigma_B$ |
| Axial force and bending | $\sigma = \dfrac{F}{A} \pm \dfrac{Mc}{I}$ | stress at each edge of a section | elastic, straight member |

<!-- shigley-links -->
[S3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/156[data-uuid-b0b9bd272f2247ba9e583e87ff54bb67]!/4
[S5-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/224[data-uuid-b23f1b20c2714e8b888c9212265a085b]!/4
[S5-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4
[S5-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/222[data-uuid-c54510c89e70451280a6b7aa659df7aa]!/4
