# L29: Press and shrink fits

**Pre-class (required):** step through the
[L29 presentation](slides/l29-press-and-shrink-fits-pre-class.html){target=_blank}
and read Shigley [§3-16, p. 144][S3-16], press and shrink fits, and the part
of [§7-8, p. 418][S7-8] that gives the force and torque a fit holds.
Optional: the tolerance tables of §7-8, and [§3-17, p. 145][S3-17],
temperature effects, for heating a hub to assemble it.

**In class:** the [press-fit demonstration](../../press-fit-demo/index.html),
interference fits pressed together and pushed apart on an arbor press.

## What you already know

From L27 and L28 you can find the tangential and radial stresses in a thick
cylinder under internal or external pressure with the Lamé equations
([§3-14, p. 138][S3-14]), and from L16 and L17 you can turn a set of
principal stresses into a von Mises stress and a factor of safety
([§5-5, p. 261][S5-5]). A press fit is two of those cylinders pushed against
each other.

## The idea: the interference sets a pressure, and the pressure does everything

An **interference fit** joins a hub to a shaft with no key: the shaft is made
slightly larger than the hole. After assembly the hub's bore has stretched and
the shaft has shrunk until they meet at one radius, pressed together by a
**contact pressure** $p$. Friction at that pressure holds the hub on the shaft
against torque and axial force, and the same pressure stresses both parts.
Gears, pulleys, bearing rings, bushings, couplings and railway wheels are held
this way.

A **press fit** is forced together cold with a press. A **shrink fit** is put
together with the hub heated (or the shaft cooled) until it slides on, and it
grips as the temperatures even out. For the same interference both end with
the same pressure.

The designer chooses the interference. The loosest fit the tolerances allow
must still carry the load, the tightest must not yield the hub, and the parts
must be possible to assemble with the press or the heater at hand.

## The equations

Symbols, from Shigley [§3-16, p. 144][S3-16]: $\delta$ is the **radial**
interference (mm), half the difference between the shaft diameter and the
hub bore before assembly; drawings give the diametral interference, $2\delta$.
$R$ is the nominal radius of the interface, $r_o$ the outside radius of the
hub, and $r_i$ the bore radius of the inner member ($r_i = 0$ for a solid
shaft). $E$ and $\nu$ are the modulus and Poisson's ratio, with subscripts
$o$ and $i$ for the outer and inner members when they differ. Here $R$ is a
radius of the part, not the radius of Mohr's circle on the
[notation page](../../course/notation.md).

**Contact pressure, both members of the same material:**

$$
p = \frac{E\delta}{2R^3}\left[\frac{(r_o^2 - R^2)(R^2 - r_i^2)}{r_o^2 - r_i^2}\right]
$$

For a solid shaft ($r_i = 0$) this becomes

$$
p = \frac{E\delta}{2R}\left(1 - \frac{R^2}{r_o^2}\right)
$$

**Contact pressure, members of different materials:**

$$
p = \frac{\delta}{\dfrac{R}{E_o}\left(\dfrac{r_o^2 + R^2}{r_o^2 - R^2} + \nu_o\right) + \dfrac{R}{E_i}\left(\dfrac{R^2 + r_i^2}{R^2 - r_i^2} - \nu_i\right)}
$$

**Stresses at the interface.** These are the Lamé stresses of L27 and L28
with $p$ as the pressure. In the hub at its bore, tangential (hoop) stress

$$
\sigma_{t,o} = p\,\frac{r_o^2 + R^2}{r_o^2 - R^2}
$$

and in the inner member at its outside surface

$$
\sigma_{t,i} = -p\,\frac{R^2 + r_i^2}{R^2 - r_i^2}
$$

with radial stress $\sigma_r = -p$ on both sides. A solid shaft is in uniform
compression, $\sigma_t = \sigma_r = -p$, everywhere.

**Axial force to press the parts together or apart, and the torque the fit
holds before it slips** ([§7-8, p. 418][S7-8]), with $f$ the coefficient of
friction, $l$ the length of the fit and $d = 2R$:

$$
F = \pi f p\, l\, d
$$

$$
T = \frac{\pi}{2} f p\, l\, d^2
$$

The friction stress $fp$ acts over the contact area $\pi d l$; the torque is
that force times $d/2$.

**Temperature rise for a shrink fit** ([§3-17, p. 145][S3-17]), with $\alpha$
the hub's coefficient of thermal expansion and $s$ the diametral clearance
wanted for sliding the hub on:

$$
\Delta T = \frac{2\delta + s}{\alpha\, d}
$$

**When they apply.** The parts stay elastic, are long cylinders of the same
length (real hubs carry higher pressure near the ends of the fit), and have
free ends ($\sigma_z = 0$). The friction coefficient is the least certain
number in the calculation: check holding with a low value and size the press
with a high one. Check holding at the loosest fit the tolerances allow and the
stress at the tightest.

## Example 1: a shrink-fitted thrust collar on a pump shaft

![CAD model of a pump shaft carrying a steel collar shrunk on beside a ball bearing; the collar takes the shaft's axial thrust against the bearing](figures/l29-ex1-thrust-collar.png)

*Pump shaft with a thrust collar against a ball bearing. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l29-ex1-thrust-collar.step)).*

**Given.** A solid steel pump shaft, 50 mm in diameter. A collar of AISI 1045
cold-drawn steel ($S_y = 530$ MPa, [Shigley Table A-20, p. 1074][TA-20]),
80 mm outside diameter and 20 mm long, is shrunk onto it with a diametral
interference of 0.050 mm. Both parts have $E = 207$ GPa. The collar must hold
an axial thrust of 8.0 kN; take $f = 0.12$. The collar is heated to fit it,
with a slip-on clearance $s = 0.025$ mm and $\alpha = 12 \times 10^{-6}$ per °C.

**Find.** The contact pressure, the collar's factor of safety against
yielding, its factor against slipping under the thrust, and how hot the collar
must be.

**Solution.**

1. $\delta = 0.050/2 = 0.025$ mm, $R = 25$ mm, $r_o = 40$ mm, $r_i = 0$.
2. $p = \dfrac{E\delta}{2R}\left(1 - \dfrac{R^2}{r_o^2}\right) = \dfrac{(207\,000\ \text{MPa})(0.025\ \text{mm})}{2(25\ \text{mm})}\left(1 - \dfrac{25^2}{40^2}\right) = 63.1\ \text{MPa}$
3. Collar bore: $\sigma_t = p\,\dfrac{r_o^2 + R^2}{r_o^2 - R^2} = 63.1\left(\dfrac{2225}{975}\right) = 143.9\ \text{MPa}$,
   and $\sigma_r = -63.1$ MPa.
4. Von Mises stress, plane stress:
   $\sigma' = \sqrt{\sigma_t^2 - \sigma_t\sigma_r + \sigma_r^2} = \sqrt{143.9^2 + (143.9)(63.1) + 63.1^2} = 183.8\ \text{MPa}$,
   so $n = 530/183.8 = 2.88$.
5. Holding force: $F = \pi f p\, l\, d = \pi(0.12)(63.1\ \text{MPa})(20\ \text{mm})(50\ \text{mm}) = 23.8\ \text{kN}$,
   which is $23.8/8.0 = 2.97$ times the thrust.
6. Heating: $\Delta T = \dfrac{2\delta + s}{\alpha d} = \dfrac{0.050 + 0.025}{(12 \times 10^{-6})(50)} = 125\ °\text{C}$
   above the shaft.
7. **Critical point: the collar bore**, with $n = 2.88$ against yielding. The
   fit holds 2.97 times the thrust.

## Example 2: a bronze bushing pressed into an aluminum housing

![CAD model of an aluminum gearbox wall with a round boss, a quarter cut away to show the bronze bushing pressed into the boss's bore](figures/l29-ex2-bushing.png)

*Bronze bushing in an aluminum housing, cut away. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l29-ex2-bushing.step)).*

**Given.** The boss of an aluminum gearbox housing is modeled as a cylinder
60 mm in outside diameter with a 30 mm bore ($E_o = 71$ GPa, $\nu_o = 0.33$).
A bronze bushing 30 mm in outside diameter, 24 mm bore and 20 mm long
($E_i = 110$ GPa, $\nu_i = 0.34$) is pressed in with a diametral
interference of 0.050 mm, oiled, $f = 0.10$.

**Find.** The contact pressure, the hoop stresses at the interface in the
housing and in the bushing, and the press force.

**Solution.**

1. $\delta = 0.025$ mm, $R = 15$ mm, $r_o = 30$ mm, $r_i = 12$ mm.
2. Housing term: $\dfrac{R}{E_o}\left(\dfrac{r_o^2 + R^2}{r_o^2 - R^2} + \nu_o\right) = \dfrac{15}{71\,000}(1.667 + 0.33) = 4.218 \times 10^{-4}\ \text{mm/MPa}$
3. Bushing term: $\dfrac{R}{E_i}\left(\dfrac{R^2 + r_i^2}{R^2 - r_i^2} - \nu_i\right) = \dfrac{15}{110\,000}(4.556 - 0.34) = 5.748 \times 10^{-4}\ \text{mm/MPa}$
4. $p = \dfrac{0.025\ \text{mm}}{(4.218 + 5.748) \times 10^{-4}\ \text{mm/MPa}} = 25.1\ \text{MPa}$
5. Housing at its bore: $\sigma_{t,o} = 25.1(1.667) = 41.8$ MPa, in tension.
6. Bushing at its outside: $\sigma_{t,i} = -25.1(4.556) = -114$ MPa, in
   compression. Its thin wall carries four times the pressure as hoop stress.
   At its bore the hoop stress is larger still,
   $-\dfrac{2pR^2}{R^2 - r_i^2} = -\dfrac{2(25.1)(225)}{225 - 144} = -139$ MPa,
   and the bore closes by $r_i\sigma_t/E_i = (12)(139)/110\,000 = 0.015$ mm
   on the radius, 0.030 mm on the diameter. That is why pressed bushings are
   often reamed or sized after assembly.
7. Press force: $F = \pi f p\, l\, d = \pi(0.10)(25.1\ \text{MPa})(20\ \text{mm})(30\ \text{mm}) = 4.73\ \text{kN}$.
8. **Critical part: the bushing**, whose bore carries $-139$ MPa against the
   housing's 41.8 MPa.

## Check yourself

**1.** The drawing for Example 1 allows any diametral interference from
0.035 mm to 0.065 mm. Which end do you check the holding force at, which end
the collar stress, and do both pass?

??? note "Answer"
    Holding at the loosest fit: $p$ is proportional to $\delta$, so
    $p = 63.1(0.035/0.050) = 44.1$ MPa and $F = 23.8(0.7) = 16.6$ kN, still
    twice the 8.0 kN thrust. Stress at the tightest fit:
    $p = 63.1(1.3) = 82.0$ MPa, $\sigma' = 183.8(1.3) = 238.9$ MPa and
    $n = 530/238.9 = 2.22$. Both pass. Heat the collar for the tightest fit,
    too: $\Delta T = (0.065 + 0.025)/[(12 \times 10^{-6})(50)] = 150$ °C.

**2.** Why is a solid shaft in a press fit in the same compressive stress at
every radius?

??? note "Answer"
    A solid cylinder under external pressure $p$ alone has
    $\sigma_t = \sigma_r = -p$ at every radius: the Lamé constants that make
    the stresses vary with radius must vanish for the stress at the center to
    stay finite. A hollow shaft is different: its bore carries the largest
    compressive hoop stress.

**3.** If the housing in Example 2 were steel ($E_o = 207$ GPa,
$\nu_o = 0.30$) with the same interference, would the contact pressure rise or
fall, and by how much?

??? note "Answer"
    It rises, because a stiffer housing stretches less for the same
    interference. The housing term becomes
    $(15/207\,000)(1.667 + 0.30) = 1.425 \times 10^{-4}$ mm/MPa, so
    $p = 0.025/(1.425 + 5.748) \times 10^{4} = 34.8$ MPa, 39 percent higher.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Contact pressure, same material | $p = \dfrac{E\delta}{2R^3}\dfrac{(r_o^2 - R^2)(R^2 - r_i^2)}{r_o^2 - r_i^2}$ | the pressure a given interference makes | both members the same material, elastic; $r_i = 0$ for a solid shaft |
| Contact pressure, different materials | $p = \dfrac{\delta}{\frac{R}{E_o}\left(\frac{r_o^2 + R^2}{r_o^2 - R^2} + \nu_o\right) + \frac{R}{E_i}\left(\frac{R^2 + r_i^2}{R^2 - r_i^2} - \nu_i\right)}$ | the same, for two materials | elastic, free ends |
| Hub hoop stress at the bore | $\sigma_{t,o} = p\dfrac{r_o^2 + R^2}{r_o^2 - R^2}$, with $\sigma_r = -p$ | the hub's yield check | the hub is the outer member |
| Inner member hoop stress at the interface | $\sigma_{t,i} = -p\dfrac{R^2 + r_i^2}{R^2 - r_i^2}$, with $\sigma_r = -p$ | the shaft's or bushing's check | $\sigma_t = \sigma_r = -p$ for a solid shaft |
| Axial holding or press force | $F = \pi f p\, l\, d$ | the press size, or the thrust the fit holds | uniform pressure along the fit |
| Torque the fit holds | $T = \dfrac{\pi}{2} f p\, l\, d^2$ | the torque before the hub slips | uniform pressure; check at the loosest fit |
| Shrink-fit temperature rise | $\Delta T = \dfrac{2\delta + s}{\alpha\, d}$ | how hot to heat the hub | the shaft stays at room temperature |

Symbols: $\delta$ radial interference, $R$ interface radius, $r_o$ hub outside
radius, $r_i$ inner member's bore radius, $p$ contact pressure, $f$
coefficient of friction, $l$ length of the fit, $d = 2R$, $\alpha$
coefficient of thermal expansion, $s$ slip-on clearance. Shigley
[§3-16, p. 144][S3-16] and [§7-8, p. 418][S7-8].

<!-- shigley-links -->
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S3-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/154[data-uuid-5718136b54104776b4bd39fb8114bae2]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S7-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
