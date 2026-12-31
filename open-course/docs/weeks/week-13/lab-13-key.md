# Lab 13 key

For [Lab 13](lab-13.md). Model: steel I-beam, $l = 1000$ mm long, 20 mm wide
and 20 mm deep, flanges and web 2 mm thick, web in the $yz$ plane; Structural
Steel, $E = 200$ GPa, $\nu = 0.3$, $S_y = 250$ MPa; a 1 N compressive force on
one end face; 4 mm elements.

## Reference numbers

| Quantity | Hand (Euler) | Ansys Workbench, Fall 2026 walkthrough | CalculiX, independent check |
|---|---:|---:|---:|
| Pinned, mode 1: one half-wave, moves in $x$ | 5285 N | about 5280 N (0.1 percent low) | 5269 N (0.3 percent low) |
| Pinned, one half-wave moving in $y$ (mode 2) | 14 191 N | | 14 084 N (0.8 percent low) |
| Pinned, two half-waves in $x$ (mode 3) | 21 139 N | | 21 000 N (0.7 percent low) |
| Fixed-free, mode 1 | 1321 N | about a quarter of the pinned load | 1322 N (0.04 percent high) |
| Fixed-free load over pinned load | 0.250 | about 0.25 | 0.251 |

**Hand values.**

1. Flanges 20 × 2 mm with their centroids at $y = \pm 9$ mm, web 2 × 16 mm:
   $A = 2(20)(2) + (16)(2) = 112\ \text{mm}^2$,
   $I_y = 2\dfrac{(2)(20)^3}{12} + \dfrac{(16)(2)^3}{12} = 2666.7 + 10.7 = 2677\ \text{mm}^4$,
   $I_x = 2\left[\dfrac{(20)(2)^3}{12} + (40)(9)^2\right] + \dfrac{(2)(16)^3}{12} = 6506.7 + 682.7 = 7189\ \text{mm}^4$,
   $k = \sqrt{I_y/A} = \sqrt{2677/112} = 4.89\ \text{mm}$ and $l/k = 204.5$.
2. $I_y$ governs, for the reason under Figure 1 below. With $C = 1$,
   $P_\text{cr} = \dfrac{\pi^2 (200\,000\ \text{MPa})(2677\ \text{mm}^4)}{(1000\ \text{mm})^2} = 5285\ \text{N}$.
   With $I_x$, the load at which it would bend in $y$ is 14 191 N, larger by
   $I_x/I_y = 2.685$. Two half-waves in $x$ act like a pinned beam half as
   long: $4(5285) = 21\,139$ N.
3. Fixed-free, $C = 1/4$: $P_\text{cr} = 5285/4 = 1321$ N. The ratio is
   exactly 1/4, whatever $E$ and $I$ are.
4. $(l/k)_1 = \left[2\pi^2 (1)(200\,000)/250\right]^{1/2} = 125.7$ pinned and
   $\left[2\pi^2 (1/4)(200\,000)/250\right]^{1/2} = 62.8$ fixed-free, both
   below $l/k = 204.5$. Put another way, the critical stress is
   $5285/112 = 47.2$ MPa pinned and 11.8 MPa fixed-free, both below
   $S_y/2 = 125$ MPa. Euler's formula applies to both. The load that bends
   the beam the other way sits at the transition: $k_x = \sqrt{I_x/A} = 8.01$ mm,
   $l/k_x = 124.8$, just under 125.7, and $14\,191/112 = 126.7$ MPa, just
   over $S_y/2$. Strictly the parabola of §4-13 applies there; it gives
   126.68 MPa against Euler's 126.71 MPa, 0.02 percent apart, so Table 1 can
   compare that mode with Euler. A report that notices this has read H-4 well.

The CalculiX run is [ccx_lab13_buckling.py](../../labs/checks/ccx_lab13_buckling.py),
and [check_lab13.py](../../labs/checks/check_lab13.py) recomputes every hand
value on this page and the handout. CalculiX uses quadratic hexahedral elements
(C3D20R), 4 mm long and one through each wall: 4500 elements and 32 843 nodes.
Pinned, every node of both end faces is held sideways; fixed-free, every node
of one end face is held in all three directions; a 1 N compressive pressure
loads the beam. With elements 8 mm, 4 mm and 2 mm long, and with 4 mm elements and the section
split twice as finely, mode 1 is 5268, 5269, 5268 and 5269 N pinned, and
1321.4, 1321.7, 1321.4 and 1321.7 N fixed-free.

**Why the models read a little low.** Euler's formula treats the beam as a
line that only bends. The solid models also shear, which lowers the load a
little: more for short waves (mode 3) and where the thin web carries the shear
(mode 2), and hardly at all for the fixed-free beam, whose quarter-wave is the
longest wave of all. The walkthrough's 5280 N and CalculiX's 5269 N differ by
0.2 percent; the two programs make the pin differently (a Remote Displacement,
against every node of the end face held) and use different meshes. Any load
in Table 1 within 2 percent of its hand value is right; mode 1 lands within
1 percent of 5285 N in both programs.

## The decision: acceptable answers

**Which mode.** Mode 1 is the buckling load: one half-wave over the whole
length, moving in $x$, so the section bends about the $y$ axis and uses $I_y$.
Mode 2 is one half-wave moving in $y$, at 2.67 times mode 1 in CalculiX
against $I_x/I_y = 2.685$; mode 3 is two half-waves in $x$, at 3.99 times
against 4. In CalculiX, modes 1 to 8 all bend the whole beam; mode 9, at about
140 kN, is the first in which the section twists about the beam's axis. Full
marks need the mode identified by its shape (an animation, or deformation
plotted in $x$ and in $y$) and tied to the hand value. A report that gets the
mode but says it "moves in $y$, the weak axis" has mixed up the axis the
section bends about with the direction it moves; mark the reason down, not the
number.

**The ratios.** Fixed-free over pinned should be within about 1 percent of
0.25, and mode 2 over mode 1 within about 1 percent of 2.685. A ratio far off
means a support is wrong (see the common errors), even when each load looks
reasonable.

**The mesh check.** Any second element size with both first loads earns the
row. In CalculiX, mode 1 changes by 0.03 percent or less between 8 mm, 4 mm
and 2 mm elements, so 4 mm is fine enough; an Ansys model should show a change
well under 1 percent.

## Figure 1 and the explanation

Full marks need pinned mode 1 with the load multiplier and the legend
readable, and an explanation that says:

- The beam buckles in the shape that needs the least load, so the smaller
  second moment of area governs. Bending that moves the beam in $y$ works the
  flanges at their 9 mm distance from the centroid; bending that moves it in
  $x$ uses only their 20 mm width, so $I_y$ is 2.7 times smaller.
- The buckling load depends on $E$ and $I$, stiffness, not on strength: the
  critical stress, 47.2 MPa, is 19 percent of $S_y$. A stronger steel buckles
  at the same load.

## Common errors

- **The force pulling ($+1$ N in $z$):** the load multipliers come out
  negative.
- **Mode 2 reported as the buckling load, or $I_x$ in the hand value:** about
  14 100 N or 14 191 N. The beam does not wait for the stiffer direction.
- **The fixed-free model with the loaded end's Remote Displacement still on:**
  that is fixed at one end and pinned at the other, about 10 800 N, 2.05 times
  the pinned load. The ratio, about 2 instead of 0.25, shows it.
- **The Fixed Support on the face that carries the force:** the force goes
  straight into the support and the beam is not compressed at all, so no load
  near 1321 N appears.
- **$E$ typed in pascals or GPa with lengths in millimeters:** a load a
  million times too large or a thousand times too small. The hand value
  catches it.
- **Concluding that the beam carries 5.3 kN.** The eigenvalue load is the
  limit for a perfectly straight, centered beam; a real beam is bowed and
  loaded off center, and fails below it. The
  agreement with Euler shows the model solves the same idealized problem as
  the hand formula (verification), not that a real beam holds that load.

## The optional bowed beam, for reference

For a pinned beam with a half-sine bow $a_0 = 2$ mm, the added sideways
deflection at mid-length (in $x$) is close to
$a_0 \dfrac{P/P_\text{cr}}{1 - P/P_\text{cr}}$: 0.47 mm at 1000 N,
2.63 mm at 3000 N and 11.5 mm at 4500 N with $P_\text{cr} = 5285$ N. It
passes 10 mm at $P/P_\text{cr} = 5/6$, about 4400 N, and grows without limit as
$P$ approaches $P_\text{cr}$. CalculiX with large deflection on (the script's
`--bowed` run, each end tied to a rigid plate pinned at its center) gives the
same three deflections to the digits shown, and passes 10 mm at about 4380 N
read with a straight line between its 250 N steps. A model that stops near the
eigenvalue load has not found a strength; its curve should bend toward that
load, not cross it.
