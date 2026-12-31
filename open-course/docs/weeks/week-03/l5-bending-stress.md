# L5: Bending stress

**Pre-class (required):** step through the
[L5 presentation](slides/l5-bending-stress-pre-class.html){target=_blank} and read
Shigley [§3-10, p. 114][S3-10], normal stresses for beams in bending.

## What you already know

From mechanics of materials you can find the bending stress at any point of a
beam's cross section,

$$
\sigma_x = -\frac{M y}{I},
$$

and you know that it is zero on the neutral axis, which runs through the
centroid of the section, and largest at the fibers farthest from it
([Figure 3-18, p. 114][F3-18] draws the distribution). Here $M$ is the
bending moment at the section, positive when it sags the member; $y$ is the
distance from the neutral axis, positive upward; and $I$ is the second moment
of area of the section about the neutral axis, in mm⁴. Signs follow the
[notation page](../../course/notation.md). Lecture 3
([L3 page](../week-02/l3-internal-loads.md)) found $M$ along a part; this
lecture turns it into the stress that decides whether the part is strong
enough, and finds where on the part that stress is largest.

## The idea: find the section where $M/Z$ peaks, then its farthest fiber

Two questions locate the most highly stressed point of a part in bending.

**Which section?** The largest bending stress at a section is $M/Z$, where the
section modulus $Z$ depends only on the shape of the section. Where the
section is the same along the part, the critical section is where $|M|$ is
largest, as in Lecture 3. Where it changes (a step in a shaft, a taper, a
boss, a hole), compute $M/Z$ on each side of the change: a smaller section
under a smaller moment often carries the larger stress.

**Which point on that section?** The fiber farthest from the neutral axis, at
a distance $c$ from it. A section symmetric about the neutral axis (a
rectangle, a round, an I-beam) carries the same size of stress at the top and
the bottom, tension on one face and compression on the other. A section that
is not symmetric about it (a T, a channel with its web horizontal, a beam with
a plate on one flange) has its neutral axis closer to the heavier side, so the
two faces carry different stresses, and the sign of $M$ decides which one is
in tension.

The material decides which of those two matters. Steels and aluminum alloys
yield at about the same stress in tension and compression, so the larger
$|\sigma|$ governs. Gray cast iron, many plastics and ceramics are much weaker
in tension than in compression, so a designer turns such a section to put its
farthest fiber on the compression side. Where $M$ changes sign along the part,
both the largest positive and the largest negative moment have to be checked.

## The equations

**Bending stress at a point** of the section, at distance $y$ from the
neutral axis:

$$
\sigma_x = -\frac{M y}{I}
$$

**Largest bending stress at a section**, at the farthest fiber:

$$
\sigma_{\max} = \frac{M c}{I} = \frac{M}{Z}
$$

**Section modulus:**

$$
Z = \frac{I}{c}
$$

Here $c$ is the distance from the neutral axis to the farthest fiber (mm) and
$Z$ the section modulus (mm³). A section that is not symmetric about the
neutral axis has two values of $c$, one for each face; check both. A moment
in N mm over $Z$ in mm³ gives MPa directly.

**Section modulus of a rectangle**, $b$ wide and $h$ deep, with $h$ in the
direction of the load:

$$
Z_{\text{rectangle}} = \frac{b h^2}{6}
$$

**Section modulus of a solid round** of diameter $d$:

$$
Z_{\text{round}} = \frac{\pi d^3}{32}
$$

**Section modulus of a round tube**, with $d_o$ and $d_i$ its outside and
inside diameters:

$$
Z_{\text{tube}} = \frac{\pi \left(d_o^4 - d_i^4\right)}{32\, d_o}
$$

**Centroid and second moment of a section built from rectangles**, each of
area $A_i$ with its own centroid at height $y_i$ and its own second moment
$I_i$ about that centroid:

$$
\bar{y} = \frac{\sum A_i y_i}{\sum A_i}
$$

$$
I = \sum \left( I_i + A_i\, \Delta y_i^2 \right)
$$

where $\bar{y}$ is the height of the centroid of the whole section (the
neutral axis) and $\Delta y_i = y_i - \bar{y}$ the distance from it to each
piece's centroid (the parallel-axis theorem).

**When they apply.** The part is straight, of one linear elastic material, and
loaded in a plane that contains an axis of symmetry of the section; the stress
is read away from load points and away from abrupt changes of section, where
Lecture 7's stress concentrations take over. The full list of assumptions is
in [§3-10, p. 114][S3-10]. A shear force alongside the moment does not change
$\sigma_x$ in a long beam; Lecture 6 finds the shear stress it adds.

## Example 1: which way up should a cast iron pump handle go?

![CAD model of a cast iron pitcher pump on a post, with its T-section handle pinned to the pump head at a fulcrum; the plunger rod hangs from a pin just in front of the fulcrum and the hand pushes down at the far end of the handle](figures/l5-ex1-pump-handle.png)

*A pitcher pump with a cast iron T-section handle, flange on top.
Computer-aided design (CAD) model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l5-ex1-pump-handle.step)).*

**Given.** The handle pivots on a fulcrum pin at the pump head. The plunger rod
hangs from a pin 75 mm in front of the fulcrum, and the hand pushes straight
down with 150 N at 600 mm behind it. Around the two pins the handle is cast as
a solid boss; the boss ends 40 mm behind the fulcrum, and from there to the
hand the handle has a constant T-section: a flange 32 mm wide and 8 mm thick,
and a stem 8 mm thick that hangs 24 mm below the flange, so the section is
32 mm deep. The gray cast iron has an ultimate strength of 140 MPa in tension
and 560 MPa in compression. Treat the push as static.

**Find.** The critical point, the factor of safety against fracture with the
flange on top, and the factor of safety if the handle were cast the other way
up.

![The T-section with its centroid 10.86 mm below the flange face, and the bending stress across the depth for the hogging moment: 23.6 MPa tension at the flange face and 45.9 MPa compression at the stem tip, beside the same section turned over](figures/l5-ex1-section.png)

*The T-section and its bending stress, flange up (left) and flange down
(right), for the moment at the end of the boss. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Moments about the fulcrum give the rod force:
   $F_{\text{rod}}(75\ \text{mm}) = (150\ \text{N})(600\ \text{mm})$, so
   $F_{\text{rod}} = 1200\ \text{N}$ down on the handle, and the fulcrum pin
   pushes up with $150 + 1200 = 1350\ \text{N}$.
2. The bending moment is largest at the fulcrum, but there the boss is much
   larger than the T. The critical section is where the T starts, at the end
   of the boss. Cut there and keep the piece out to the hand: the 150 N push
   acts 560 mm from the cut, so
   $M = -(150\ \text{N})(560\ \text{mm}) = -84\,000\ \text{N mm}$. The moment
   is negative (hogging), so the top of the handle is in tension.
3. Centroid, measured down from the flange face: the flange is
   $32 \times 8 = 256\ \text{mm}^2$ at 4 mm, and the stem
   $8 \times 24 = 192\ \text{mm}^2$ at 20 mm, so
   $\bar{y} = \dfrac{256(4) + 192(20)}{448} = 10.86\ \text{mm}$.
4. Second moment about the centroid:
   $I = \dfrac{32(8)^3}{12} + 256(10.86 - 4)^2 + \dfrac{8(24)^3}{12} + 192(20 - 10.86)^2 = 38\,670\ \text{mm}^4$.
5. Distances to the two faces: $c = 10.86$ mm to the flange face and
   $32 - 10.86 = 21.14$ mm to the stem tip.
6. Stresses: $\sigma = \dfrac{(84\,000)(10.86)}{38\,670} = 23.6\ \text{MPa}$ at
   the flange face and $\dfrac{(84\,000)(21.14)}{38\,670} = 45.9\ \text{MPa}$ at
   the stem tip.
7. Flange on top: the flange face is in tension, $n = 140/23.6 = 5.9$, and
   the stem tip in compression, $n = 560/45.9 = 12$. Tension governs:
   $n = 5.9$.
8. Cast the other way up, the stem tip is on top and in tension:
   $n = 140/45.9 = 3.0$.
9. **Critical point: the flange face on top of the handle, where the T meets
   the boss**, with $n = 5.9$. Turned over, the same casting has about half
   the factor of safety, because its farthest fiber would then be in tension.
10. The end of the boss is an abrupt change of section, so 23.6 MPa is the
    nominal stress there: the corner where the T meets the boss raises the
    local peak above it. Lecture 7 finds that peak with a
    stress-concentration factor, which Shigley does not apply to gray cast
    iron. The iron's graphite flakes already act as notches in the tensile
    test, so its tested strength, 140 MPa, includes their effect
    ([§5-2, p. 257][S5-2]).

## Example 2: where does a hand-truck axle bend hardest?

![CAD model of a hand truck's axle assembly: two wheels on a stepped steel axle, with the frame's two axle brackets bearing on the axle inboard of the wheels](figures/l5-ex2-hand-truck-axle.png)

*Hand-truck axle with its wheels and the frame's two brackets. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l5-ex2-hand-truck-axle.step)).*

**Given.** The wheels are 480 mm apart, center to center. The frame bears on
the axle through two brackets, each 90 mm inboard of a wheel center, and
together they put 2.4 kN on the axle, shared equally. The axle is 22 mm in
diameter between its two steps and 15 mm where it runs through each wheel hub;
each step is at the inner face of a hub, 35 mm from the wheel center. Treat
each wheel's support as a point force at its center.

**Find.** The critical section and the largest bending stress in the axle.

![Bending moment along the axle, rising from zero at each wheel to 108 N m at the brackets and constant between them; below it the bending stress M/Z, which rises to 126.8 MPa at each step on the 15 mm diameter, drops where the diameter grows to 22 mm, and reaches 103.3 MPa between the brackets](figures/l5-ex2-axle-stress.png)

*Bending moment and bending stress $M/Z$ along the axle. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. By symmetry each wheel, A on the left and B on the right, pushes up with
   $R_A = R_B = 2.4/2 = 1.2\ \text{kN}$.
2. From a wheel to its bracket $M$ rises linearly; between the brackets it is
   constant: $M = (1.2\ \text{kN})(90\ \text{mm}) = 108\ \text{N m}$. It is
   positive (sagging), so the bottom of the axle is in tension.
3. At a step, 35 mm from the wheel center:
   $M = (1.2\ \text{kN})(35\ \text{mm}) = 42\ \text{N m}$.
4. Between the brackets, on the 22 mm diameter:
   $\sigma = \dfrac{32 M}{\pi d^3} = \dfrac{32(108\,000)}{\pi (22)^3} = 103.3\ \text{MPa}$.
5. At the step, on the 15 mm diameter:
   $\sigma = \dfrac{32(42\,000)}{\pi (15)^3} = 126.8\ \text{MPa}$.
6. **Critical section: each step, at the inner face of a wheel hub**, with
   126.8 MPa at the bottom fiber of the 15 mm diameter. The moment there is
   only 39 percent of the largest moment, but $Z$ goes with $d^3$, and
   $(22/15)^3 = 3.2$. The 126.8 MPa is the nominal stress on the 15 mm
   diameter; the fillet at the step raises the local peak above it
   (Lecture 7).

## Check yourself

**1.** The pump handle of Example 1 is cast in steel instead, with a yield
strength of 250 MPa in both tension and compression. Which way up should the
T go now, and what is the factor of safety against yielding?

??? note "Answer"
    Either way. The farthest fiber, the stem tip, carries 45.9 MPa whichever
    face is in tension, and the steel is as strong in compression as in
    tension, so $n = 250/45.9 = 5.4$ in both orientations. The orientation
    rule of Example 1 is for materials weaker in tension.

**2.** In Example 2, how close to the wheel center would the step have to be
for the middle of the axle to be the critical section instead?

??? note "Answer"
    The two stresses are equal when $R_A x_s \cdot 32/(\pi d^3) = R_A x_b \cdot 32/(\pi D^3)$,
    with $x_s$ the distance from the wheel center to the step,
    $x_b = 90$ mm to the bracket, $d = 15$ mm and $D = 22$ mm. So
    $x_s = 90(15/22)^3 = 28.5$ mm. With the step closer than 28.5 mm to the
    wheel center, the middle governs.

**3.** A gray cast iron T-section beam rests on two supports and carries loads
both between them and on an overhang, so its moment is positive in one region
and negative in another. Why must both the largest positive and the largest
negative moment be checked, even if one is much smaller?

??? note "Answer"
    The two signs put different faces in tension. Whichever way the T is
    turned, at one of the two sections its farthest fiber, the stem tip, is
    in tension, and cast iron is weakest there. The smaller moment acting on
    the stem tip can give the larger tensile stress.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Bending stress at a point | $\sigma_x = -\dfrac{My}{I}$ | the stress at any height $y$ of the section | straight beam, one linear elastic material, load in a plane of symmetry of the section |
| Largest bending stress | $\sigma_{\max} = \dfrac{Mc}{I} = \dfrac{M}{Z}$ | the critical point of a section; check both faces if the section is not symmetric | as above, away from load points and abrupt changes of section |
| Section modulus | $Z = \dfrac{I}{c}$; rectangle $\dfrac{bh^2}{6}$; round $\dfrac{\pi d^3}{32}$; tube $\dfrac{\pi(d_o^4 - d_i^4)}{32 d_o}$ | comparing sections, and $M/Z$ along a part whose section changes | $c$ to the farthest fiber; $h$ in the direction of the load |
| Centroid | $\bar{y} = \dfrac{\sum A_i y_i}{\sum A_i}$ | locating the neutral axis of a built-up section | one material |
| Parallel-axis theorem | $I = \sum\left(I_i + A_i\, \Delta y_i^2\right)$ | $I$ of a section made of rectangles | $\Delta y_i$ measured from the centroid of the whole section |

Symbols: $M$ bending moment (N mm), $y$ distance from the neutral axis (mm),
$I$ second moment of area (mm⁴), $c$ distance to the farthest fiber (mm), $Z$
section modulus (mm³), $b$ width and $h$ depth (mm), $d$, $d_o$, $d_i$
diameters (mm). All are in Shigley [§3-10, p. 114][S3-10]; worked
[Example 3-7, p. 115][X3-7], and [Example 3-8, p. 117][X3-8], are further
practice.

<!-- shigley-links -->
[F3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/28[data-uuid-2e03b7ce21b8452da29ad7847b3fa62d]/4/2[data-uuid-8ceabc0f1f054df992254166aa893e40]/4/1:21[cco%2Crdi]
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[X3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/42[data-uuid-bc96f85f165e4767aae599bcf7b98691]/2[data-uuid-84603d68c9354afaa27c4b5aa8fc0b39]/1:9[e%203%2C%E2%80%937]
[X3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/44[data-uuid-4354706c12a7446a9202e2f9fef3caa5]/16[data-uuid-47e954709ee34be58e12560b34000c30]/2[data-uuid-82cf05c33c67470d99b5a5bae1c85b01]/1:9[e%203%2C%E2%80%938]
