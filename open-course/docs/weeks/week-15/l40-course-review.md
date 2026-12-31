# L40: Course review and what comes next

**Pre-class (required):** step through the
[L40 presentation](slides/l40-course-review-pre-class.html){target=_blank} and read
Shigley [§1-17, p. 30][S1-17]. Optional: the start of
the bearings chapter, [§11-1, p. 591][S11-1] to [§11-3, p. 594][S11-3].

## What you already know

Everything in this course: free bodies and the shear and moment diagrams,
stresses from axial load, bending, torsion and their combinations,
deflection, static failure theories, fatigue, columns, and the joints and
elements of the last weeks, each checked with a finite element model beside
a hand calculation. This lecture puts them in one picture and points to what
comes after.

## The idea: one pipeline, four limits

Every part this semester went through the same steps. Find the **loads** on
it from a free body; find the **stresses** at the critical sections, and the
**deflection** where it matters; compare them with what the part can take.
What it can take has four forms, and any one of them can run out first:

- **Strength:** one application of the load yields or breaks the part
  (Chapter 5).
- **Stiffness:** the part survives but moves too far (Chapter 4).
- **Stability:** a slender part in compression buckles far below its
  strength (§4-11 to §4-16).
- **Fatigue life:** a load that is safe once cracks the part after many
  repetitions (Chapter 6).

Check each one that applies. The first to run out governs the design, and it
is often not the one the part was first checked for. Shigley
[§1-17, p. 30][S1-17] maps how these topics depend on each other.

## Five relations and the conditions they need

Most of the course rests on five relations. Each holds only under its
conditions, and most wrong answers break one of them.

| Relation | Holds when | The usual slip |
|---|---|---|
| $\sigma = \dfrac{Mc}{I}$, [§3-10, p. 114][S3-10] | linear elastic bending | the wrong section, or the wrong fiber |
| $\sigma_A, \sigma_B = \dfrac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$, [§3-6, p. 102][S3-6] | plane stress; the two in-plane principal stresses | forgetting the third principal stress, zero at a free surface |
| $\sigma' = \left(\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2\right)^{1/2}$, $n = S_y/\sigma'$, [§5-5, p. 261][S5-5] | ductile, isotropic material | using it on a brittle material |
| $\dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_{ut}} = \dfrac{1}{n_f}$, [§6-12, p. 339][S6-12] | tensile midrange stress, $S_e$ corrected for the part | leaving $K_f$ off the stresses |
| $P_{cr} = \dfrac{C\pi^2EI}{l^2}$, [§4-12, p. 218][S4-12] | long columns, $l/k$ above the transition | using it on an intermediate column, where Johnson governs |

## What comes next

The rest of Shigley is the machine elements: springs, bearings,
lubrication, gears, belts and chains, clutches and brakes (Chapters 10 to
17), with a gearbox worked end to end in Chapter 18; shafts (Chapter 7) began
with the fatigue design of L24. Each one stands on the same pipeline: a gear
tooth gets a bending check at its root and a contact check on its face.

[L35](../week-13/l35-teardown-showcase.md) compared two ball bearings' lives by the
cube of their loads. The catalog rating behind that ratio is $C_{10}$, the
load at which 90 percent of a large group of identical bearings reach
$L_{10} = 10^6$ revolutions, and the life at another load $F_D$ follows from

$$
L_D = \left(\frac{C_{10}}{F_D}\right)^{a} L_{10}
$$

with $a = 3$ for ball bearings and $a = 10/3$ for roller bearings
([§11-3, p. 594][S11-3]). It assumes a clean, lubricated, aligned bearing.

The Fundamentals of Engineering (FE) exam in mechanical engineering, the
first step toward a professional engineering license in the United States,
covers mechanics of materials and machine design among its topics; its
current specification is on [ncees.org](https://ncees.org/exams/fe-exam/).
The machine-design topics this course did not teach are mostly elements:
springs, gears, and bearings beyond the rating life above.

## Example 1: a closet rod that sags

![CAD model of a closet rod: a round steel tube between two flanged sockets screwed to the closet's side walls, with coat hangers along it](figures/l40-ex1-closet-rod.png)

*Closet rod between its sockets. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l40-ex1-closet-rod.step)).*

**Given.** A closet rod is a steel tube 25.0 mm in outside diameter with a
1.2 mm wall. It spans 1.2 m between two sockets screwed to the closet's side
walls; the rod sits loose in them. Winter coats load it with 25 kg per meter
along its length. The tube maker's minimum yield strength is $S_y = 250$ MPa;
$E = 207$ GPa. The owner wants the sag at midspan under 3 mm, about where a
sag on a 1.2 m rod starts to show.

**Find.** Which limit governs the rod, and a tube that meets it.

**Assumptions.**

- The rod turns freely in its sockets: simply supported.
- The coats act as a uniform load, negative because it acts down:
  $q = -(25\ \text{kg/m})(9.81\ \text{m/s}^2) = -245\ \text{N/m} = -0.245\ \text{N/mm}$.
  The rod's own weight, under 1 kg, is left out.
- No compression, so stability does not apply; coats are hung and taken
  down a few times a day, so the stress barely cycles and fatigue does not
  apply.

**Solution.**

1. Section: $I = \dfrac{\pi (D^4 - d_i^4)}{64} = \dfrac{\pi (25.0^4 - 22.6^4)}{64} = 6369\ \text{mm}^4$.
2. Strength: $M = -\dfrac{ql^2}{8} = \dfrac{(0.245)(1200)^2}{8} = 44\,100\ \text{N·mm}$
   at midspan, so
   $\sigma = \dfrac{Mc}{I} = \dfrac{(44\,100)(12.5)}{6369} = 86.6\ \text{MPa}$
   and $n = S_y/\sigma = 250/86.6 = 2.89$.
3. Stiffness: the midspan deflection of a simply supported beam under a
   uniform load (Table A-9, [Appendix A, p. 1047][TA-9]) is
   $y = \dfrac{5ql^4}{384EI} = \dfrac{5(-0.245)(1200)^4}{384(207\,000)(6369)} = -5.02\ \text{mm}$,
   a sag of 5.02 mm, more than the 3 mm wanted. Stiffness governs.
4. Sag scales with $1/I$, so the rod needs
   $I \ge 6369(5.02/3) = 10\,660\ \text{mm}^4$. A 32 mm tube with a 1.5 mm
   wall has $I = 16\,750\ \text{mm}^4$: sag 1.91 mm, stress 42 MPa.
5. **Critical result: the 25 mm rod is strong enough ($n = 2.89$) but sags
   5.0 mm; stiffness governs. A 32 by 1.5 mm tube sags 1.9 mm.** Sanity
   check: cutting the sag by 62 percent took 2.6 times the $I$ but only 1.60
   times the steel, because the larger tube keeps its material farther from
   the axis.

## Example 2: the bearings of an inline skate

![CAD model of an inline-skate wheel cut in half along its axle: a urethane tire on a plastic hub, two 608 ball bearings pressed into the hub with a spacer between them, and the axle bolt through all three](figures/l40-ex2-skate-wheel.png)

*Inline-skate wheel, cut in half. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l40-ex2-skate-wheel.step)).*

**Given.** One inline skate has four 80 mm wheels, each running on two 608
ball bearings: eight bearings. A 75 kg skater glides with all their weight on
one skate. A 608 bearing's catalog rating is $C_{10} = 3.45$ kN (SKF rolling
bearings catalogue, bearing 608).

**Find.** The distance the skate rolls before 10 percent of such bearings
would fail by rolling-contact fatigue.

**Assumptions.** The eight bearings share the load equally; all of it is
radial. The life equation applies: clean, lubricated, aligned bearings.

**Solution.**

1. Load per bearing: $F_D = \dfrac{(75)(9.81)}{8} = 91.97\ \text{N}$.
2. Life: $L_D = \left(\dfrac{3450}{91.97}\right)^{3}(10^6) = 5.28 \times 10^{10}$
   revolutions.
3. Distance: each revolution rolls $\pi d = \pi(0.080) = 0.251$ m, so
   $L_D\,\pi d = 1.33 \times 10^{10}$ m, about 13 million km.
4. **Critical result: about 13 million km to rolling-contact fatigue.** At
   100 km of skating a week, that is more than 2500 years.
5. Sanity check against experience: skate bearings are replaced every season
   or two. What ends them is grit, water and lost grease, which the rating
   assumes away. The rated life is a ceiling that only a clean, sealed,
   lubricated bearing approaches.

## Check yourself

**1.** At a point on the free surface of a part, the in-plane principal
stresses are $\sigma_A = 120$ MPa and $\sigma_B = 40$ MPa. What is the largest
shear stress?

??? note "Answer"
    60 MPa, not 40. The third principal stress, normal to the free surface,
    is zero, so $\sigma_1 = 120$, $\sigma_2 = 40$ and $\sigma_3 = 0$ MPa, and
    $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = (120 - 0)/2 = 60$ MPa.
    The in-plane value $(\sigma_A - \sigma_B)/2 = 40$ MPa is not the largest.

**2.** In Example 1, a designer keeps the 25 mm tube and doubles its wall to
2.4 mm. Does that meet the 3 mm sag, and is it a good way to get there?

??? note "Answer"
    Just: $I = 11\,000\ \text{mm}^4$ and the sag is 2.9 mm. But it takes 1.90
    times the steel, because the added material sits close to the axis. A
    28 mm tube with a 1.5 mm wall has the same $I$ with 1.39 times the steel.

**3.** In Example 2, the skater lands a jump and, for that stretch, each
bearing carries twice the load. What does that do to the rating life over
that stretch?

??? note "Answer"
    It divides it by $2^3 = 8$: life goes as $(1/F_D)^a$ with $a = 3$. Small
    increases in load cost a bearing much more life than they cost a part
    checked for yield.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Bending stress, [§3-10, p. 114][S3-10] | $\sigma = \dfrac{Mc}{I}$ | strength of a beam | linear elastic bending |
| Midspan deflection, uniform load, Table A-9 | $y = \dfrac{5ql^4}{384EI}$ | stiffness of a simply supported beam | small deflections; $q$ and $y$ are negative downward |
| Factor of safety, yield | $n = \dfrac{S_y}{\sigma}$ | static strength, one stress | ductile material |
| Largest shear stress | $\tau_{\max} = \dfrac{\sigma_1 - \sigma_3}{2}$ | yield by shear, any stress state | principal stresses ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$ |
| Bearing life, [§11-3, p. 594][S11-3] | $L_D = \left(\dfrac{C_{10}}{F_D}\right)^{a} L_{10}$ | rolling-contact fatigue life at 90 percent reliability | clean, lubricated, aligned; $a = 3$ ball, $10/3$ roller |

Symbols: $M$ bending moment (N·mm), $c$ distance from the neutral axis (mm),
$I$ second moment of area (mm⁴), $q$ load intensity, positive upward (N/mm), $l$ span (mm),
$E$ modulus (MPa), $y$ deflection, positive upward (mm), $S_y$ yield strength (MPa), $n$
factor of safety, $\sigma_A, \sigma_B$ the in-plane principal stresses (MPa), $\sigma_1, \sigma_3$ largest and smallest principal
stresses (MPa), $L_D$ life at the design load (rev), $C_{10}$ catalog load
rating (N), $F_D$ design load per bearing (N), $L_{10}$ rating life,
$10^6$ rev.

<!-- shigley-links -->
[S1-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/66[data-uuid-dad5838a8380414784fb2e6609bc94c8]!/4
[S11-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/384[data-uuid-fabc2997fd18481390a931d5e250933d]!/4
[S11-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/388[data-uuid-7456b326324741b59c8504900398ab26]!/4
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
