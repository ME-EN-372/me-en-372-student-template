# L16: Von Mises stress

**Pre-class (required):** step through the
[L16 presentation](slides/l16-von-mises-pre-class.html){target=_blank} and
read Shigley [§3-7, p. 109][S3-7], general three-dimensional stress,
[§5-3, p. 259][S5-3], failure theories, and [§5-5, p. 261][S5-5], the
distortion-energy theory, with its worked Example 5-1 (no link available).

## What you already know

[L14](l14-combined-loading.md) reduced the stress element at a shaft's
critical point to its principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$.
A tensile test gives the yield strength $S_y$ of the material, for one stress
state only: a single tensile stress. This lecture connects the two.

## The idea: one number for any stress state

**A tensile test cannot be run for every stress state.** A shaft's surface
has a normal and a shear stress, a cylinder's bore has three normal stresses,
and the combinations are endless. A failure theory says which single number,
computed from the stress state, reaches a material limit when the part
yields, so that one tensile test serves every part.

**Ductile metals yield by changing shape, not volume.** Any stress state
splits into an equal pressure or tension in every direction, the hydrostatic
part, which changes only the volume, and what remains, which changes the
shape. Metals that yield do so by slip, a change of shape. The
distortion-energy theory (von Mises) therefore ignores the hydrostatic part:
yielding begins when the energy of shape change reaches what it is in a
tensile test at yield.

**The von Mises stress is the tensile stress with the same effect.** The
theory gives an equivalent stress $\sigma'$, the single tensile stress that
stores the same energy of shape change as the actual state. Yielding is
predicted when $\sigma' = S_y$, and the factor of safety is $n = S_y/\sigma'$.
Two stress states with the same $\sigma'$ are equally close to yielding, so a
part's whole stress state can be compared with one line from a material
table.

## The equations

**From the principal stresses** ([Eq. (5-12)][E5-12], p. 262):

$$
\sigma' = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}}.
$$

Only differences of principal stresses appear, so adding the same pressure
to all three leaves $\sigma'$ unchanged. For a hydrostatic state,
$\sigma_1 = \sigma_2 = \sigma_3$ and $\sigma' = 0$.

**Plane stress.** With the two nonzero principal stresses called
$\sigma_A$ and $\sigma_B$ and the third zero ([Eq. (5-13)][E5-13], p. 263):

$$
\sigma' = \sqrt{\sigma_A^2 - \sigma_A \sigma_B + \sigma_B^2}.
$$

From the $x$, $y$ components directly ([Eq. (5-15)][E5-15], p. 263):

$$
\sigma' = \sqrt{\sigma_x^2 - \sigma_x \sigma_y + \sigma_y^2 + 3\tau_{xy}^2},
$$

which for a shaft's surface, $\sigma_y = 0$, is
$\sigma' = \sqrt{\sigma_x^2 + 3\tau_{xy}^2}$. No Mohr's circle is needed.

**Yield and safety.** Yielding is predicted at $\sigma' = S_y$, so

$$
n = \frac{S_y}{\sigma'}.
$$

In pure shear, $\sigma' = \sqrt{3}\,\tau$, so the theory predicts yielding in
shear at $S_{sy} = S_y/\sqrt{3} = 0.577\,S_y$ ([Eq. (5-21)][E5-21], p. 264).
All of this applies to ductile materials, which yield before they break; L17
to L19 treat the other theories and brittle materials.

**Stresses at the bore of a thick-walled cylinder.** A cylinder with inner
radius $r_i$ and outer radius $r_o$ under internal pressure $p$ has, at the
bore ([§3-14, p. 138][S3-14]),

$$
\sigma_t = p\,\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}
$$

$$
\sigma_r = -p
$$

$$
\sigma_l = p\,\frac{r_i^2}{r_o^2 - r_i^2}
$$

tangential, radial and longitudinal; the longitudinal stress applies when the
ends are closed and the cylinder carries the pressure on them. These are the
Lamé results, valid in the elastic range away from the ends.

## Example 1: the mixer shaft against yield

**Given.** The critical point of the mixer shaft of
[L14, Example 1](l14-combined-loading.md#example-1-a-mixer-shaft-that-bends-and-twists),
on the surface at bearing B: $\sigma_x = 58.67$ MPa from bending and
$\tau_{xy} = 19.56$ MPa from torsion, with principal stresses
$\sigma_1 = 64.6$, $\sigma_2 = 0$ and $\sigma_3 = -5.9$ MPa. The shaft is
cold-drawn AISI 1018 steel, $S_y = 370$ MPa
([Table A-20, p. 1074][TA-20]).

**Find.** The factor of safety against yielding.

**Assumptions.** The steel is ductile and yields first, so the
distortion-energy theory applies. The loads are steady; repeated loading is
fatigue, from Week 8.

**Solution.**

1. From the components:
   $\sigma' = \sqrt{58.67^2 + 3(19.56)^2} = 67.75$ MPa.
2. Second way, from the principal stresses ($\sigma_A = 64.6$,
   $\sigma_B = -5.9$ MPa):
   $\sigma' = \sqrt{64.6^2 - (64.6)(-5.9) + (-5.9)^2} = 67.7$ MPa.
3. $n = S_y/\sigma' = 370/67.75 = 5.46$.
4. **Critical result: $\sigma' = 67.7$ MPa and $n = 5.5$ against yielding.**
   Comparing $\sigma_1$ alone with $S_y$ would give $370/64.6 = 5.73$, 4.9
   percent high: the shear makes the shaft closer to yielding than its largest
   principal stress suggests.

![The von Mises ellipse for S_y = 370 MPa in the sigma_A, sigma_B plane, with the mixer shaft's stress point at (64.6, -5.9) MPa and its load line reaching the ellipse at n = 5.46](figures/l16-ex1-ellipse.png)

*The mixer shaft's stress state inside the distortion-energy ellipse. Drawn
by [make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** A factor of 5.5 on yield is large for a shaft, but L14
found that this one is set by deflection, which uses 68 percent of the
paddle's clearance. The stress check passes easily; the stiffness check
decides the diameter.

## Example 2: the barrel of an excavator's hydraulic cylinder

![CAD model of a double-acting hydraulic cylinder in quarter section: a barrel with an 80 mm bore and 100 mm outside diameter, a piston rod, clevis eyes at both ends, and the bore pressurized to 25 MPa](figures/l16-ex2-cylinder.png)

*Excavator boom cylinder in quarter section. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l16-ex2-cylinder.step)).*

**Given.** The barrel of an excavator's boom cylinder has an 80 mm bore and a
100 mm outside diameter, so $r_i = 40$ mm and $r_o = 50$ mm. The working
pressure is $p = 25$ MPa, and the pressure on the cap end is carried by the
barrel. The tube's supplier gives $S_y = 450$ MPa.

**Find.** The factor of safety against yielding at the bore, and the error
made by treating the wall as plane stress.

**Assumptions.** The barrel is long enough that the Lamé results hold away
from its ends. The material is ductile. The pressure is treated as steady.

**Solution.**

1. At the bore:
   $\sigma_t = 25\,\dfrac{50^2 + 40^2}{50^2 - 40^2} = 25\,\dfrac{4100}{900} = 113.9$ MPa,
   $\sigma_r = -25.0$ MPa and
   $\sigma_l = 25\,\dfrac{40^2}{900} = 44.4$ MPa.
2. Ordered: $\sigma_1 = 113.9$, $\sigma_2 = 44.4$, $\sigma_3 = -25.0$ MPa.
3. $\sigma' = \sqrt{\dfrac{(113.9 - 44.4)^2 + (44.4 + 25.0)^2 + (-25.0 - 113.9)^2}{2}} = 120.3$ MPa.
4. $n = 450/120.3 = 3.74$.
5. Second way: the hydrostatic part is
   $(\sigma_1 + \sigma_2 + \sigma_3)/3 = 44.4$ MPa; what remains is
   $+69.44$, $0$ and $-69.44$ MPa, a pure shear of 69.44 MPa, for which
   $\sigma' = \sqrt{3}\,(69.44) = 120.3$ MPa.
6. Treating the wall as plane stress, with $\sigma_A = 113.9$ and
   $\sigma_B = 44.4$ MPa and the radial stress dropped, gives
   $\sigma' = \sqrt{113.9^2 - (113.9)(44.4) + 44.4^2} = 99.4$ MPa, 17 percent
   low, and $n = 4.53$.
7. **Critical result: $\sigma' = 120.3$ MPa at the bore and $n = 3.7$.**
   Dropping the radial stress would report $n = 4.5$, 21 percent too high,
   because the compressive $\sigma_r$ opens the spread between the principal
   stresses, and that spread is what $\sigma'$ measures.

![Tangential, radial and longitudinal stress through the barrel wall from the bore at 40 mm to the outside at 50 mm: tangential 113.9 MPa at the bore falling to 88.9 MPa, radial -25 MPa rising to zero, longitudinal 44.4 MPa throughout, and the von Mises stress, 120.3 MPa at the bore falling to 77.0 MPa at the outside](figures/l16-ex2-wall.png)

*Stresses through the barrel wall. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** Equilibrium of half the barrel says the tangential stress
averages $p\, r_i/t = (25)(40)/10 = 100$ MPa across the wall, and the Lamé
values run from 113.9 MPa at the bore to 88.9 MPa at the outside, around that
average.

## Check yourself

**1.** A steel ball dropped to the bottom of the deepest ocean trench, about
11 km down, is squeezed equally from every side by roughly 110 MPa of water
pressure. Does it yield?

??? note "Answer"
    No. $\sigma_1 = \sigma_2 = \sigma_3 = -110.6$ MPa (the
    seawater's density, $1025\ \text{kg/m}^3$, times $g$ times the depth), so every difference in
    Eq. (5-12) is zero and $\sigma' = 0$. Hydrostatic pressure changes the
    ball's volume slightly and its shape not at all.

**2.** A torsion bar of the steel in Example 1 carries pure shear. At what
shear stress does the distortion-energy theory predict yielding?

??? note "Answer"
    $\sigma' = \sqrt{3}\,\tau$, so yielding at
    $\tau = S_y/\sqrt{3} = 370/\sqrt{3} = 214$ MPa, which is $0.577\,S_y$.

**3.** What working pressure would bring the excavator barrel of Example 2
down to a factor of safety of 2?

??? note "Answer"
    Every stress at the bore is proportional to $p$, so $\sigma'$ is too:
    $p = 25 \times 3.74/2 = 46.8$ MPa. A relief valve set below that keeps
    the barrel at $n \ge 2$.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Von Mises stress, principal | $\sigma' = \sqrt{\dfrac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}}$ | equivalent stress for any state | ductile material |
| Von Mises stress, plane | $\sigma' = \sqrt{\sigma_A^2 - \sigma_A \sigma_B + \sigma_B^2}$ | same, two nonzero principal stresses | plane stress |
| Von Mises stress, components | $\sigma' = \sqrt{\sigma_x^2 - \sigma_x \sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$ | same, without principal stresses | plane stress |
| Factor of safety | $n = \dfrac{S_y}{\sigma'}$ | margin against yielding | ductile, steady load |
| Shear yield strength | $S_{sy} = 0.577\,S_y$ | yield in pure shear | distortion-energy theory |
| Thick-walled cylinder, at the bore | $\sigma_t = p\,\dfrac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$, $\sigma_r = -p$, $\sigma_l = p\,\dfrac{r_i^2}{r_o^2 - r_i^2}$ | stresses at the bore | internal pressure, closed ends for $\sigma_l$ |

<!-- shigley-links -->
[E5-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/50[data-uuid-ad0802f71f7c438d94988f1ee4b9c66d]/2[data-uuid-efef127a1a3a4edc849e3ea1e3e2bae9]/2[data-uuid-3c32caec57af4904800a8869f934f876]/2/2/4[data-uuid-9a4893b5e40247629ce6d4d793ac2930]
[E5-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/56[data-uuid-e8fdeee7fb96409b8212fa662a16f22c]/2[data-uuid-0a3281a38ea8458c8a958d2c59a8a5ee]/2[data-uuid-fab14112bd444da1beeff177a10945a9]/2/2/4[data-uuid-c4387cfd1f304e94a2e1f035f26ccbaf]
[E5-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/70[data-uuid-d67a2c971b0140348f868ef88d58ea5a]/2[data-uuid-b79044621f1d4af595e79b76bc2334b1]/2[data-uuid-33499da268d646ebbc8df39921971b5c]/2/2/4[data-uuid-3c84b5c574cd4528bc61ac2a3bb8ed4f]
[E5-21]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4/2[data-uuid-109d1d8fad544abfbdfc79005f545efc]/112[data-uuid-8288f8ffd5b0400d9dbf194a8634d8f6]/2[data-uuid-a60b3427a3f040b793f369ced5132e7a]/2[data-uuid-cffa4e6e093a4c78828c94686279f37a]/2/2/4[data-uuid-d0629302f1fb433d908c01472b23f84d]
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S5-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/210[data-uuid-157c0bf43d7d4b0aa6468fd8ec9f1008]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
