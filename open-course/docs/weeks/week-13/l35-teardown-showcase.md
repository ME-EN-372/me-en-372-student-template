# L35: Teardown showcase, part 1

**Pre-class (required):** step through the
[L35 presentation](slides/l35-showcase-pre-class.html){target=_blank} and read
Shigley [§3-16, p. 144][S3-16], [§6-10, p. 332][S6-10],
[§7-7, p. 412][S7-7], [§11-1, p. 591][S11-1] and [§14-1, p. 758][S14-1].
Optional: [§11-3, p. 594][S11-3], bearing load and life.
What the showcase asks of each team is in the
[project brief](../../project/index.md); this page is about the engineering
behind it.

## What you already know

A moment diagram finds the most heavily loaded section of a part
([L3](../week-02/l3-internal-loads.md)). A notch multiplies the nominal stress
there by $K_t$ ([§3-13, p. 136][S3-13]), and in fatigue by a $K_f$ that is no
larger ([§6-10, p. 332][S6-10]). Table 7-1 in [§7-4, p. 392][S7-4] gives
first-iteration values of $K_t$ for shaft features before their radii are
known. This lecture puts those tools to work on a product someone has taken
apart, and adds two short relations for elements the course has not analyzed
yet: the Lewis bending stress in a gear tooth and the load-life relation of a
ball bearing.

## The idea: follow the load path to the critical element

A torn-down product is a set of machine elements laid out on a bench: gears,
shafts, bearings, fasteners, springs, press-fitted hubs. Reading it means
three steps.

1. **Follow the load path** from where the power enters (a motor, a hand, a
   spring) to where the work is done, and list every element the load passes
   through, in order.
2. **Name each element's failure mode.** A gear tooth breaks in bending at its
   root fillet. A rotating shaft cracks in fatigue at a notch: a shoulder, a
   keyseat, a retaining-ring groove. A rolling bearing pits in contact
   fatigue. A press-fitted hub raises the shaft stress at the hub's edge
   ([§3-16, p. 144][S3-16]).
3. **Rank the elements by peak stress or by life, not by load.** The largest
   load is rarely where the part breaks. A small feature with a large $K_t$
   usually is, and the teardown shows which features the designer used:
   retaining rings and set screws ([§7-7, p. 412][S7-7]), and the bearing
   types of [§11-1, p. 591][S11-1].

Every number in the ranking needs a source. A dimension is measured on the
part, a factor comes from a named table, and a load is either measured or
assumed and said to be.

## The equations

The Lewis bending stress at the root of a spur-gear tooth, in metric units
([§14-1, p. 758][S14-1]):

$$
\sigma = \frac{K_v\,W^t}{F\,m\,Y}, \qquad
W^t = \frac{2T}{d}, \qquad d = mN
$$

$W^t$ is the transmitted (tangential) load at the pitch circle (L9's $F_t$),
$T$ the torque
on the gear, $d$ its pitch diameter, $N$ its number of teeth and $m$ the
module (pitch diameter per tooth, in mm). Here $F$ is the **face width** of
the tooth, as in Shigley, not a force. $Y$ is the Lewis form factor, a number
that depends on $N$ and the tooth form (Table 14-2 in
[§14-1, p. 758][S14-1]). The velocity
factor $K_v$ allows for the impact of tooth on tooth; for cut or milled teeth

$$
K_v = \frac{6.1 + V}{6.1}, \qquad V = \frac{\pi d n}{60}
$$

with the pitch-line velocity $V$ in m/s (not a shear force), $d$ in m and the
speed $n$ in rev/min.

The peak stress at a notch is the nominal stress at the notch's root diameter
times the stress-concentration factor ([§3-13, p. 136][S3-13]):

$$
\sigma_{\max} = K_t\,\sigma_0, \qquad \sigma_0 = \frac{32M}{\pi d^3}
$$

A rolling bearing fails by fatigue of its races, so its life falls steeply as
its load rises. Two identical ball bearings at the same reliability have
rating lives in the inverse ratio of the cubes of their loads
([§11-3, p. 594][S11-3]):

$$
\frac{L_A}{L_B} = \left(\frac{R_B}{R_A}\right)^3
$$

with $R_A$ and $R_B$ the radial loads on the two bearings and $L$ the life in
revolutions. Shigley writes the load as $F$ and gives roller bearings an
exponent of 10/3 in place of 3; here the load is $R$, because $F$ is the face
width above.

## Example 1: the pinion tooth in a paper shredder

![CAD model of a shredder's last gear stage: a 15-tooth pinion on a short shaft meshing with a 60-tooth gear on the cutter shaft above it](figures/l35-ex1-shredder-gears.png)

*Last gear stage of a paper shredder, as a teardown finds it. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l35-shredder-final-stage.step)).*

**Given.** A 15-tooth steel pinion drives a 60-tooth gear on the cutter shaft.
Counted and measured on the bench: module $m = 1.25$ mm (from the outside
diameters) and face width $F = 10$ mm. The teeth are taken to be the
standard spur-tooth form of Table 14-2, with a 20° pressure angle (defined in
[L9](../week-04/l9-full-pipeline.md)) and cut profiles. A pinion with this few teeth is usually
cut with a modified profile, so the standard form factor is an estimate for
it. With the cutters working through a full stack of paper, the pinion
carries $T = 4.0$ N m at
$n = 60$ rev/min (an assumed load, from the motor's rating and the gear
ratios). Lewis form factors: $Y = 0.290$ for 15 teeth and $Y = 0.422$ for
60 teeth (Table 14-2 in [§14-1, p. 758][S14-1]). Both gears are AISI 1045
cold drawn steel, $S_y = 530$ MPa ([Table A-20, p. 1074][TA-20]).

**Find.** The bending stress at the root of a pinion tooth, the factor of
safety against yield, and which member of the pair is critical.

**Solution.**

1. Pitch diameter: $d = mN = (1.25\ \text{mm})(15) = 18.75$ mm.
2. Transmitted load:
   $W^t = 2T/d = 2(4.0 \times 10^3\ \text{N mm})/(18.75\ \text{mm}) = 426.7$ N.
3. Pitch-line velocity:
   $V = \pi (0.01875\ \text{m})(60\ \text{rev/min})/60 = 0.0589$ m/s, so
   $K_v = (6.1 + 0.0589)/6.1 = 1.010$. At a shredder's speed the velocity
   factor barely differs from 1.
4. Lewis stress:
   $\sigma = (1.010)(426.7\ \text{N})/[(10\ \text{mm})(1.25\ \text{mm})(0.290)] = 119$ MPa.
5. Factor of safety against yield: $n = S_y/\sigma = 530/119 = 4.5$.
6. The gear tooth carries the same $W^t$ on the same $F$ and $m$, with a
   larger $Y$: $\sigma_G = (1.010)(426.7)/[(10)(1.25)(0.422)] = 81.7$ MPa.
   **The pinion is the critical member**, because its fewer teeth are thinner
   at the root (smaller $Y$) and each one meshes four times as often.

Sanity check: 119 MPa is under a quarter of the yield strength, a sensible working
stress for a tooth that will see millions of cycles. Gear teeth fail in
fatigue at the root fillet, and a full gear rating adds the fatigue strength
and the surface durability of [§14-2, p. 767][S14-2]; the Lewis number is the
screening step.

## Example 2: which notch on the pinion shaft is critical

![CAD model of the pinion shaft between ball bearings A and B; the pinion sits near bearing A, located by a shoulder on one side and a retaining ring in a groove on the other](figures/l35-ex2-pinion-shaft.png)

*The pinion shaft of Example 1 out of the housing. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l35-shredder-final-stage.step)).*

**Given.** The 10 mm shaft runs in ball bearings A at $x = 0$ and B at
$x = 40$ mm, treated as simple supports. The pinion is centered at
$x = 11$ mm. It is located by a shoulder at $x = 6$ mm (to a 12 mm collar,
with a well-rounded fillet) and by a retaining ring in a groove at
$x = 17$ mm, whose root diameter is 9.6 mm. The tooth force from Example 1
acts at the pinion's center plane, along a line 20° off the tangent to the
pitch circle (the pressure angle). So besides the tangential load
$W^t = 426.7$ N it has a radial part $W^t \tan 20°$, and their resultant is
$W = W^t/\cos 20° = 454.0$ N. First-iteration
stress-concentration factors in bending (Table 7-1 in [§7-4, p. 392][S7-4]):
$K_t = 1.7$ for a well-rounded shoulder fillet and $K_t = 5.0$ for a
retaining-ring groove. The weights of the parts are neglected.

![Free body of the pinion shaft: supports A at x = 0 and B at x = 40 mm, the tooth force W = 454.0 N down at x = 11 mm, the shoulder at x = 6 mm and the ring groove at x = 17 mm; below it, the triangular moment diagram, 1975 N mm at the shoulder, 3621 N mm under the pinion and 2872 N mm at the groove](figures/l35-ex2-fbd-moment.png)

*Free body and moment diagram of the pinion shaft, positions in mm. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Find.** The peak bending stress at each notch, and the critical one.

**Solution.**

1. Reactions, from moments about each bearing:
   $R_A = W(40 - 11)/40 = 329.19$ N and $R_B = W(11)/40 = 124.86$ N.
2. Moments at the notches. The moment diagram is a triangle with its peak
   under the pinion. At the shoulder,
   $M = R_A(6\ \text{mm}) = 1975$ N mm $= 1.98$ N m. At the groove,
   $M = R_B(40 - 17)\ \text{mm} = 2872$ N mm $= 2.87$ N m.
3. Nominal stresses at the root diameters:
   shoulder, $\sigma_0 = 32(1975\ \text{N mm})/[\pi(10\ \text{mm})^3] = 20.12$ MPa;
   groove, $\sigma_0 = 32(2872\ \text{N mm})/[\pi(9.6\ \text{mm})^3] = 33.06$ MPa.
4. Peak stresses: shoulder, $(1.7)(20.12) = 34.2$ MPa; groove,
   $(5.0)(33.06) = 165$ MPa.
5. **The retaining-ring groove is critical**, with 4.8 times the peak stress
   of the shoulder. Most of that comes from $K_t$, not from the moment.

Sanity check: the shaft turns, so the bending at both notches is fully
reversed and the real question is fatigue. Notch sensitivity
([§6-10, p. 332][S6-10]) makes each $K_f$ smaller than its $K_t$, and more so
at the sharp root of a ring groove, but not enough to close a gap of almost
five. A team that finds a broken shaft like this one should look at the
groove first.

## Check yourself

**1.** When paper jams, the motor stalls and drives the pinion of Example 1
with 2.5 times the working torque at zero speed. What are the tooth stress and
the factor of safety against yield now?

??? note "Answer"
    At zero speed $V = 0$, so $K_v = 1$. The load is
    $W^t = 2.5(426.7) = 1067$ N, and
    $\sigma = 1067/[(10)(1.25)(0.290)] = 294$ MPa, so
    $n = 530/294 = 1.80$. The jam, not the working load, sets the size of
    the teeth, which is why shredders reverse their motors when they sense
    one.

**2.** The torque reaches the shaft of Example 2 at its left end, outboard of
bearing A, and leaves it at the pinion. Which notch carries torque, and does
that change which notch is critical? Table 7-1 gives $K_{ts} = 1.5$ for a
well-rounded shoulder fillet in torsion.

??? note "Answer"
    Only the shoulder, which lies between the input and the pinion; the
    groove is beyond the pinion and carries no torque. At the shoulder,
    $\tau_0 = 16T/(\pi d^3) = 16(4000\ \text{N mm})/[\pi(10\ \text{mm})^3] = 20.4$ MPa,
    and the peak is $(1.5)(20.4) = 30.6$ MPa. With the bending peak in a
    von Mises stress,
    $\sqrt{34.2^2 + 3(30.6)^2} = 63$ MPa, still far below the groove's
    165 MPa. The groove stays critical.

**3.** Bearings A and B in Example 2 are the same deep-groove ball bearing,
and the tooth force is the only radial load on the shaft. Which one should a
team expect to find worn first, and how do their rating
lives compare?

??? note "Answer"
    Bearing A, which carries $R_A = 329.19$ N against $R_B = 124.86$ N. By
    the bearing life relation,
    $L_A/L_B = (R_B/R_A)^3 = (124.86/329.19)^3 = 0.0546$: bearing A's rating
    life is about one eighteenth of B's.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Lewis bending stress, [§14-1, p. 758][S14-1] | $\sigma = \dfrac{K_v W^t}{F m Y}$ | the bending stress at a gear tooth's root | spur teeth; the whole load at the tip of one tooth; metric module |
| Transmitted load | $W^t = \dfrac{2T}{d}$, $d = mN$ | the tooth load from the torque | $W^t$ at the pitch circle |
| Velocity factor, cut or milled teeth | $K_v = \dfrac{6.1 + V}{6.1}$ | the dynamic allowance in the Lewis stress | $V = \pi d n/60$ in m/s |
| Peak stress at a notch, [§3-13, p. 136][S3-13] | $\sigma_{\max} = K_t \sigma_0$ | ranking notches | linear elastic; $\sigma_0$ at the root diameter |
| Bending and torsion of a round shaft | $\sigma_0 = \dfrac{32M}{\pi d^3}$, $\tau_0 = \dfrac{16T}{\pi d^3}$ | nominal stresses at a section | solid round section |
| Bearing lives, [§11-3, p. 594][S11-3] | $\dfrac{L_A}{L_B} = \left(\dfrac{R_B}{R_A}\right)^3$ | comparing two lives | two identical ball bearings at the same reliability; the exponent is 10/3 for roller bearings |

Symbols: $W^t$ transmitted load (N), $T$ torque (N m), $d$ pitch or shaft
diameter (mm), $N$ number of teeth, $m$ module (mm), $F$ face width (mm),
$Y$ Lewis form factor, $K_v$ velocity factor, $V$ pitch-line velocity (m/s), $n$ speed
(rev/min) or factor of safety, $K_t$ and $K_{ts}$ stress-concentration factors
in bending and torsion, $\sigma_0$ and $\tau_0$ nominal stresses (MPa), $M$
bending moment (N mm), $R_A$ and $R_B$ bearing loads (N), $L$ bearing life
(revolutions).

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[S7-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/292[data-uuid-78f572c089ae481db53414e8770087c4]!/4
[S11-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/384[data-uuid-fabc2997fd18481390a931d5e250933d]!/4
[S11-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/388[data-uuid-7456b326324741b59c8504900398ab26]!/4
[S14-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/484[data-uuid-b979f3e631bf4c8e985301754e894ea3]!/4
[S14-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/486[data-uuid-e5b8aa1bc8c74973bc9eab1d7e579291]!/4
[TA-20]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/124[data-uuid-252a7b673f194aeaa0e9ffb00c1a4a77]/2[data-uuid-8456ce7fcbc24bec8c6373ce89bffc82]/2[data-uuid-01d5f1b8143046d4ae0e75a09e2d850d]/2/2[data-uuid-ef01188ea47941678d75b3b71c7bb4b2]/4/1:23[ini%2Cmum]
