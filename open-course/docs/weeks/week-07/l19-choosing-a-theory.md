# L19: Choosing a failure theory

**Pre-class (required):** step through the
[L19 presentation](slides/l19-choosing-a-theory-pre-class.html){target=_blank}
and read Shigley [§5-11, p. 278][S5-11], selection of failure criteria, and
[§5-2, p. 257][S5-2], stress concentration in static loading.

## What you already know

[L17](l17-ductile-failure.md) gave two theories for ductile parts, maximum
shear stress (MSS) and distortion energy (DE), and
[L18](l18-brittle-failure.md) two for brittle parts, brittle Coulomb-Mohr
(BCM) and modified Mohr (MM). [Week 3](../week-03/index.md) found the
stress-concentration factor $K_t$, the ratio
of the peak stress at a hole, fillet or groove to the nominal stress there.
This lecture puts the choices in order.

## The idea: the material chooses the theory

**First question: how does the material fail?** A material that stretches at
least about 5 percent before it breaks is ductile; it yields first, and a
yield theory applies. Below about 5 percent it is brittle; it fractures with
little warning, and a fracture theory applies. Using a theory from the wrong
family is not merely conservative or generous: it answers the wrong question.
Ask it of the material as it is used, since a cold or notched part can behave
less ductilely than its tensile test.

**Second question: which theory in the family?**

- Ductile, with equal yield strengths in tension and compression (most
  wrought metals): DE for the best estimate, MSS for a quick or required
  conservative check. A ductile material that is stronger in compression
  than in tension needs the ductile Coulomb-Mohr theory of
  [§5-6, p. 267][S5-6], not used further here.
- Brittle: modified Mohr for the best estimate, Coulomb-Mohr when a
  conservative answer is wanted.

**Third question: does the stress concentration count?** In a ductile part
under a steady load, the small region at the notch yields once its peak stress
reaches $S_y$, and the extra load is carried by the material around it; the
part as a whole yields only when the nominal stress reaches about $S_y$. So
for a single steady load on a ductile part, $K_t$ is usually left out and the
nominal stress is compared with $S_y$. In a brittle part nothing yields: the
peak stress at the notch starts the crack, so $K_t$ multiplies the nominal
stress before it meets $S_{ut}$. Gray cast iron is the exception Shigley
names ([§3-13, p. 136][S3-13]): its graphite flakes are internal notches
already sharper than most outside ones, and its tabulated $S_{ut}$ was
measured with them in place, so $K_t$ need not be applied. Applying it anyway,
as this lecture does, gives the low end of the iron's margin, and leaving it
out gives the high end. Under repeated loading every material feels the
notch; that is fatigue, from Week 8.

## The equations

**Stress concentration.**

$$
\sigma_{\max} = K_t\, \sigma_{\text{nom}}
$$

is compared with $S_{ut}$ for a brittle part; for a ductile part under a
steady load, $\sigma_{\text{nom}}$ is compared with $S_y$.

**Sizing a solid round shaft.** For a section carrying a bending moment $M$
and a torque $T$, with design factor $n_d$, substituting
$\sigma = 32M/(\pi d^3)$ and $\tau = 16T/(\pi d^3)$ into each ductile theory
and solving for $d$:

$$
\text{DE: } d = \left(\frac{32\, n_d}{\pi S_y}\sqrt{M^2 + \tfrac{3}{4}T^2}\right)^{1/3}
$$

$$
\text{MSS: } d = \left(\frac{32\, n_d}{\pi S_y}\sqrt{M^2 + T^2}\right)^{1/3}
$$

Both apply to a ductile shaft under steady loads, at a section away from
stress raisers. The two diameters differ by at most 5 percent, because the
diameter goes as the cube root of the stress.

## Example 1: a tie bar with a hole, steel or cast iron

![CAD model of a machine frame: two upright side plates joined by a flat tie bar 50 mm wide and 15 mm thick, with a 20 mm hole through the middle of the bar and a hose passing through it](figures/l19-ex1-tie-bar.png)

*Tie bar in a machine frame. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l19-ex1-tie-bar.step)).*

**Given.** A flat tie bar joins the two side plates of a machine frame and
carries a steady tension $F = 12$ kN, which enters at its ends, well away
from the middle. The bar is 50 mm wide and 15 mm thick, and a 20 mm hole
through its middle passes a hydraulic hose; nothing bears on the hole. For
this open hole, $K_t = 2.2$ on the net section (supplied value). The frame is
either welded steel plate, $S_y = 260$ MPa with over 20 percent elongation, or
cast in class 30 gray iron, $S_{ut} = 214$ MPa with under 1 percent elongation
(supplied values).

**Find.** The factor of safety of the bar in each material, with the theory
and the treatment of $K_t$ that each material calls for.

**Assumptions.** The bar is in uniform tension across its net section at the
hole, and the tension is a steady load.

**Solution.**

1. Net section: $A = (50 - 20)(15) = 450\ \text{mm}^2$, so
   $\sigma_{\text{nom}} = 12\,000/450 = 26.67$ MPa.
2. Steel: ductile, so DE (here a single tensile stress, so $\sigma' =
   \sigma_{\text{nom}}$), with $K_t$ left out:
   $n = 260/26.67 = 9.75$.
3. Gray iron: brittle, so a fracture theory with $K_t$ applied. The peak
   stress at the hole edge is $2.2 \times 26.67 = 58.7$ MPa, a single tensile
   stress, for which both brittle theories give $n = 214/58.7 = 3.65$.
4. **Critical result: $n = 9.75$ for the steel bar and 3.65 for the cast-iron
   one.** Leaving $K_t$ out for the iron, as Shigley's exception for gray iron
   allows, gives $214/26.67 = 8.02$. The iron's margin lies between 3.65 and
   8.02, and without a test of the part the lower figure is the one to
   design to.

![Factors of safety of the tie bar: 9.75 for steel with the nominal stress, 3.65 for gray iron with K_t applied, and 8.02 for gray iron with K_t left out](figures/l19-ex1-factors.png)

*The tie bar's factor of safety by material and treatment of $K_t$. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The steel's $S_y$ and the iron's $S_{ut}$ are close, 260
and 214 MPa, yet the margins differ by a factor of 2.7: most of the gap is
$K_t$, which this example applies to the iron bar only.

## Example 2: sizing the shaft of a hand winch

![CAD model of a hand winch: a crank turns a pinion shaft carried in two bearings 120 mm apart, the pinion at midspan drives a gear on the drum, and a strap leaves the drum](figures/l19-ex2-winch.png)

*Hand winch with its pinion shaft. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l19-ex2-winch.step)).*

**Given.** The pinion shaft of a hand winch runs in two bearings 120 mm
apart, which act as simple supports. The pinion sits at midspan, and the gear
mesh pushes it with a resultant 1.5 kN; the crank applies $T = 40$ N m between
the crank and the pinion. The shaft is cold-drawn 1018 steel, $S_y = 370$ MPa
([Table A-20, p. 1074][TA-20]). The design factor is $n_d = 2.5$, and the
shaft is stocked in 16, 18 and 20 mm.

**Find.** The smallest stock diameter by each ductile theory, and which to
use.

**Assumptions.** The critical section is at the pinion, on the crank side,
where the full moment and torque act together; the keyway is left for the
fatigue check of Week 8. The loads are steady.

**Solution.**

1. $M = F l/4 = (1500)(120)/4 = 45\,000$ N mm, and $T = 40\,000$ N mm.
2. DE:
   $d = \left(\dfrac{32(2.5)}{\pi (370)}\sqrt{45\,000^2 + \tfrac{3}{4}(40\,000)^2}\right)^{1/3} = 15.75\ \text{mm}$,
   so 16 mm stock.
3. MSS:
   $d = \left(\dfrac{32(2.5)}{\pi (370)}\sqrt{45\,000^2 + 40\,000^2}\right)^{1/3} = 16.06\ \text{mm}$,
   so 18 mm stock.
4. Check of the 16 mm shaft: $\sigma = 111.9$ MPa and $\tau = 49.7$ MPa, so
   $\sigma' = 141.2$ MPa and $n = 2.62$ by DE, but
   $\sigma_1 - \sigma_3 = 149.7$ MPa and $n = 2.47$ by MSS, just short of 2.5.
5. **Critical result: 16 mm by DE, 18 mm by MSS.** The two required diameters
   differ by only 2 percent, but they fall on either side of a stock size.
   DE is the better estimate for a ductile steel, so 16 mm meets the design
   factor; a code or customer that requires MSS forces 18 mm.

![Factor of safety against shaft diameter from 14 to 20 mm by DE and by MSS, with the design factor of 2.5 crossed by DE at 15.75 mm and by MSS at 16.06 mm, and the 16 and 18 mm stock sizes marked](figures/l19-ex2-sizing.png)

*Factor of safety against diameter by both theories. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Sanity check.** The ratio of the two diameters,
$16.06/15.75 = 1.020$, is below the 5 percent the cube root allows, because
this shaft carries more bending than torsion, and in bending alone the two
theories agree.

## Check yourself

**1.** A die-cast aluminum bracket's alloy has 3 percent elongation at
fracture. Which family of theory applies, and does a fillet's $K_t$ count
under a steady load?

??? note "Answer"
    Brittle, since 3 percent is under about 5: use modified Mohr (or
    Coulomb-Mohr to be conservative), and multiply the nominal stress at the
    fillet by $K_t$.

**2.** Why may a ductile part with a hole ignore $K_t$ under one steady load,
but not under a load that repeats?

??? note "Answer"
    Under one steady load the material at the hole's edge yields, and the
    load it cannot carry moves to the material around it, so the part fails
    only when the nominal stress reaches about $S_y$. Under a repeated load,
    the peak stress at the edge starts a fatigue crack whatever the material
    around it does.

**3.** Find the factor of safety of the winch shaft of Example 2 at 18 mm,
by both theories.

??? note "Answer"
    $\sigma = 78.6$ MPa and $\tau = 34.9$ MPa. DE: $\sigma' = 99.2$ MPa, so
    $n = 3.73$. MSS: $\sigma_1 - \sigma_3 = 105.2$ MPa, so $n = 3.52$.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Ductile or brittle | ductile if the elongation at fracture is at least about 5 percent | choosing the family of theory | the material as used |
| Stress concentration, brittle | $\sigma_{\max} = K_t\, \sigma_{\text{nom}}$, compared with $S_{ut}$ | fracture at a notch | brittle, any load |
| Stress concentration, ductile | $\sigma_{\text{nom}}$ compared with $S_y$ | yielding at a notch | ductile, one steady load |
| Shaft diameter, DE | $d = \left(\dfrac{32\, n_d}{\pi S_y}\sqrt{M^2 + \tfrac{3}{4}T^2}\right)^{1/3}$ | sizing a shaft for bending and torsion | ductile, steady loads, solid round |
| Shaft diameter, MSS | $d = \left(\dfrac{32\, n_d}{\pi S_y}\sqrt{M^2 + T^2}\right)^{1/3}$ | same, conservative | same |

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S5-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/226[data-uuid-69a26e135e2a405ebc278589a2e40d86]!/4/2[data-uuid-d66ca7131eeb45cb883a4fbdb3eb3a83]/8[data-uuid-735b3e816ce54b51840be4fd5cd55f37]/3:106[ail%2Cure]
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[S5-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/216[data-uuid-48a6d8cd670c400c90992abccfb5310b]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
