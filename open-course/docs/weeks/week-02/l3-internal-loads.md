# L3: Internal loads, and shear and moment diagrams

**Pre-class (required):** step through the
[L3 presentation](slides/l3-shear-moment-pre-class.html){target=_blank} and read
Shigley [§3-1, p. 92][S3-1] and [§3-2, p. 94][S3-2]. Section 3-3 (singularity
functions) is not used in this course.

## What you already know

From statics and mechanics of materials you can draw a free-body diagram, write
$\sum F = 0$ and $\sum M = 0$ ([Shigley Eqs. (3-1) and (3-2), p. 92][E3-1]),
and cut a member to find the forces inside it ([§3-1, p. 92][S3-1]). This
lecture uses those tools to answer a design question: **where along a part is
it most heavily loaded?**

## The idea: internal loads locate the critical section

Cut a beam-like part at a distance $x$ from its left end and keep one piece.
For loads in one plane, the cut face must carry three things to keep that
piece in equilibrium: an axial force, a **shear force** $V$ (across the cut)
and a **bending moment** $M$ (turning the cut face). Plotting $V$ and $M$
against $x$ gives the **shear and moment diagrams**.

The stresses at a section grow with $V$ and $M$ (Lecture 5 turns $M$ into a
bending stress), so the section where $|M|$ is largest is usually where the
part yields or cracks first. That section is the **critical section**, and it
is where a designer sizes the part, checks a fillet or decides where a keyway
must not go.

$V$ and $M$ are positive by Shigley's convention ([Figure 3-3, p. 96][F3-3]):
positive $V$ turns a slice clockwise, and positive $M$ sags the member. The
[notation page](../../course/notation.md) draws it and defines every symbol
used here.

## The load, shear and moment relations

Equilibrium of a thin slice of length $dx$ ties the three together
([§3-2, p. 96][S3-2]):

$$
q = \frac{dV}{dx} \qquad \text{(Shigley Eq. (3-3))}
$$

$$
V = \frac{dM}{dx} \qquad \text{(Shigley Eq. (3-4))}
$$

Integrated between two points A and B along the member:

$$
V_B - V_A = \int_{x_A}^{x_B} q\,dx \qquad \text{(Eq. (3-5))}
$$

$$
M_B - M_A = \int_{x_A}^{x_B} V\,dx \qquad \text{(Eq. (3-6))}
$$

Here $q$ is the load intensity in N/m, positive upward, $V$ the shear force in
N, $M$ the bending moment in N m, and $x$ the position along the member. Links:
[Eq. (3-3)][E3-3], [Eq. (3-4)][E3-4], [Eq. (3-5)][E3-5], [Eq. (3-6)][E3-6], all
on p. 96.

**When they apply.** The derivative forms hold between point forces and
couples. At a point force $F$, $V$ jumps by $F$, in the direction the force points. At a
concentrated couple, $M$ jumps by the couple; a clockwise couple steps $M$ up.
So, read off the diagrams:

- where $q = 0$, $V$ is constant and $M$ is a straight line;
- where $q$ is constant, $V$ is a straight line of slope $q$ and $M$ is a
  parabola;
- $|M|$ is largest where $V$ changes sign (passing through zero, or jumping
  across zero at a point force), at a concentrated couple, or at a fixed
  support.

**Checks before you trust a diagram.** Counting each reaction as a point force,
both diagrams start and end at zero at a free end or at a pin or roller with no
couple on it; a diagram that does not close means a reaction is wrong. Every point force shows up as a step in $V$ of its
own size and direction. The slope of $V$ equals $q$ and the slope of $M$ equals
$V$, so $M$ is flat exactly where $V$ crosses zero.

## Example 1: a countershaft carrying two pulleys

![CAD model of a countershaft on two pillow-block bearings, A and B, with V-belt pulley 1 near bearing A and a smaller pulley 2 near bearing B; both belts run straight down](figures/l3-ex1-countershaft.png)

*Countershaft on pillow-block bearings A and B, with two V-belt pulleys. Both
belts run down to motors below. Computer-aided design (CAD) model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l3-ex1-countershaft.step)).*

**Given.** Bearings A and B are 400 mm apart and act as simple supports (a pin
at A and a roller at B). Pulley 1 is 100 mm from A, and its belt pulls the
shaft down with 1.8 kN (the two strands together). Pulley 2 is 300 mm from A,
and its belt pulls down with 1.2 kN. Both pulls act in the same vertical plane.
The weights of the shaft and pulleys are small next to the belt pulls and are
neglected.

**Find.** The shear and moment diagrams in that plane, and the critical
section.

![Loading diagram of the shaft with 1.8 kN and 1.2 kN down at x = 0.1 m and 0.3 m and reactions 1.65 kN at A and 1.35 kN at B, the shear diagram stepping from 1.65 to -0.15 to -1.35 kN, and the moment diagram rising to 165 N m at x = 0.1 m, falling to 135 N m at 0.3 m and closing to zero at B](figures/l3-ex1-countershaft-vm.png)

*Loading, shear and moment diagrams for the countershaft, Shigley's sign
convention. Drawn by [make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Moments about A, counterclockwise positive:
   $R_B(0.400\ \text{m}) - (1.8\ \text{kN})(0.100\ \text{m}) - (1.2\ \text{kN})(0.300\ \text{m}) = 0$,
   so $R_B = 1.35\ \text{kN}$.
2. Vertical forces: $R_A + 1.35 - 1.8 - 1.2 = 0$, so $R_A = 1.65\ \text{kN}$.
3. Between the forces $q = 0$, so $V$ is constant on each span and steps at
   each force: $V = +1.65\ \text{kN}$ from A to pulley 1;
   $V = 1.65 - 1.8 = -0.15\ \text{kN}$ between the pulleys;
   $V = -0.15 - 1.2 = -1.35\ \text{kN}$ from pulley 2 to B. The reaction at B
   steps it back to zero.
4. Moments from the areas under $V$ (Eq. (3-6)), starting from $M = 0$ at A:
   $M_1 = (1.65\ \text{kN})(0.100\ \text{m}) = 165\ \text{N m}$ at pulley 1;
   $M_2 = 165 + (-0.15\ \text{kN})(0.200\ \text{m}) = 135\ \text{N m}$ at pulley 2;
   $M_B = 135 + (-1.35\ \text{kN})(0.100\ \text{m}) = 0$ at B, so the diagram
   closes.
5. **Critical section: at pulley 1, 100 mm from bearing A**, where $V$ changes
   sign and $M = 165$ N m. The shaft is sized there first. The shaft also
   carries torque between the two pulleys; this example finds only the
   bending.

## Example 2: a forklift tine carrying a crate

![CAD model of two L-shaped forklift tines hanging from a carriage plate, with the outline of an 800 mm deep crate sitting on both blades against the heels; each blade tapers near its tip](figures/l3-ex2-forklift.png)

*Two forklift tines on a carriage, with the crate drawn as an outline. CAD
model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l3-ex2-forklift.step)).*

**Given.** Each blade is 1.0 m long from the heel (where it meets the vertical
shank) to the tip. A crate weighing 8.0 kN and 800 mm deep sits against the
heels, shared equally by the two tines and spread evenly along its depth. Model
one blade as a cantilever fixed at the heel.

**Find.** The shear and moment diagrams for one blade, and the critical
section.

![Loading diagram of one blade, fixed at the heel, with a uniform 5.0 kN/m downward load over the first 0.8 m and reactions 4.0 kN and 1.6 kN m at the heel; the shear falls linearly from 4.0 kN at the heel to zero at 0.8 m, and the moment rises as a parabola from -1.6 kN m at the heel to zero at 0.8 m; both stay zero out to the tip](figures/l3-ex2-forklift-vm.png)

*Loading, shear and moment diagrams for one blade. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Load on one blade: $8.0/2 = 4.0\ \text{kN}$ over 0.8 m, so
   $q = -4.0/0.8 = -5.0\ \text{kN/m}$ for $0 < x < 0.8$ m and $q = 0$ beyond.
2. Reactions at the heel: the vertical force is $4.0\ \text{kN}$ up. The
   load's resultant acts at its centroid, $x = 0.4$ m, so the heel supplies a
   counterclockwise couple of $(4.0\ \text{kN})(0.4\ \text{m}) = 1.6\ \text{kN m}$.
3. Cut at $x$ and keep the piece toward the tip, which needs no reactions.
   Beyond the crate, $0.8 < x < 1.0$ m, nothing acts, so $V = 0$ and $M = 0$.
4. For $0 < x < 0.8$ m the kept piece carries $5.0(0.8 - x)$ kN of load:
   $\sum F_y = 0$ gives $V = 5.0(0.8 - x)\ \text{kN}$, and moments about the
   cut give $M = -2.5(0.8 - x)^2\ \text{kN m}$.
5. Check with the relations: $dV/dx = -5.0\ \text{kN/m} = q$ (Eq. (3-3)) and
   $dM/dx = 5.0(0.8 - x) = V$ (Eq. (3-4)). The area under $V$ from the heel to
   0.8 m is $\tfrac{1}{2}(4.0)(0.8) = 1.6\ \text{kN m} = M(0.8) - M(0)$
   (Eq. (3-6)).
6. At the heel: $V = 4.0\ \text{kN}$ and $M = -1.6\ \text{kN m}$.
   **Critical section: the heel**, where both $|V|$ and $|M|$ are largest.
   $M$ is negative along the loaded length, so the top of the blade is in
   tension there. Fork blades are thickest at the heel and taper toward the
   tip for this reason.

## Check yourself

**1.** In Example 1, suppose the motor for pulley 2 sits above the shaft, so
that belt pulls the shaft **up** with 1.2 kN while pulley 1 still pulls down
with 1.8 kN. Where is the critical section now, and how large is $|M|$ there?

??? note "Answer"
    Moments about A give $R_B = (1.8 \times 0.100 - 1.2 \times 0.300)/0.400 = -0.45\ \text{kN}$
    (down), and $R_A = 1.05\ \text{kN}$. Then $V$ is $+1.05$, $-0.75$ and
    $+0.45$ kN on the three spans, and $M$ is $105$ N m at pulley 1 and
    $-45$ N m at pulley 2. The critical section stays at pulley 1, with
    $|M| = 105$ N m. The moment changes sign between the pulleys, at
    $x = 0.24$ m, so the curvature of the shaft reverses there.

**2.** In Example 2, the driver pushes the same crate out to the tips, so it
sits from $x = 0.2$ m to $x = 1.0$ m. What happens to $V$ and $M$ at the heel?

??? note "Answer"
    $V$ at the heel is still $4.0\ \text{kN}$, because the same load sits on
    the blade. The resultant now acts at $x = 0.6$ m, so
    $M = -(4.0)(0.6) = -2.4\ \text{kN m}$, 50 percent larger. Where the load
    sits changes the moment at the critical section, not the shear, which is
    why fork capacity is stated at a load center.

**3.** You finish a moment diagram for a simply supported shaft and it ends at
$+20$ N m at the right-hand bearing instead of zero. What are the two most
likely mistakes?

??? note "Answer"
    A wrong reaction (usually a moment arm measured from the wrong point in
    the moment sum), or a wrong area under the shear diagram (a span length or
    a sign of $V$). A simple support with no couple on it carries no moment,
    so the diagram must close to zero there.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Equilibrium, Shigley Eqs. (3-1) and (3-2) | $\sum F = 0$, $\sum M = 0$ | reactions, and $V$ and $M$ at a cut | the part, or any piece cut from it, is at rest |
| Load to shear, Eq. (3-3) | $q = \dfrac{dV}{dx}$ | the slope of the shear diagram | between point forces |
| Shear to moment, Eq. (3-4) | $V = \dfrac{dM}{dx}$ | the slope of the moment diagram; $M$ is extreme where $V = 0$ | between concentrated couples |
| Change in shear, Eq. (3-5) | $V_B - V_A = \displaystyle\int_{x_A}^{x_B} q\,dx$ | $V$ from the area under the load | add each point force as a step |
| Change in moment, Eq. (3-6) | $M_B - M_A = \displaystyle\int_{x_A}^{x_B} V\,dx$ | $M$ from the area under $V$ | add each concentrated couple as a step |

Symbols: $q$ load intensity (N/m, positive up), $V$ shear force (N), $M$
bending moment (N m), $x$ position along the member. All four relations are in
Shigley [§3-2, p. 96][S3-2].

<!-- shigley-links -->
[E3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/10[data-uuid-d3444aa5fc5a4e85b89bff61d86affbc]/2[data-uuid-b2036881bbce4ebabb52d1c3402094aa]/2[data-uuid-08939917c46948f581371181179ed700]/2/2/4[data-uuid-16e7dc8dd38043888866ac307e4919c1]
[E3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/2/4[data-uuid-d5364d0a47444df5aec1d7a4a7d4b1b9]
[E3-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/20[data-uuid-dbb00178003749e0ae2284a6f37166de]/2[data-uuid-ac8178012aa84c72b01dd9a00c693476]/2[data-uuid-566336259edc4268a7326715054f05fc]/2/6/4[data-uuid-443826a5d98b405f8e5a711e73399466]
[E3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/2/4[data-uuid-d917b98f65364ea79478adb1bdec6444]
[E3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/24[data-uuid-14e9811623064029b34a260928fe2a3e]/2[data-uuid-54589b23fd6247178041d3b2290f3498]/2[data-uuid-9bab5f5f61a9401697e7da59caa77b50]/2/6/4[data-uuid-14b1948f43f74b0792ab574fe443beb6]
[F3-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]
[S3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4
[S3-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4
