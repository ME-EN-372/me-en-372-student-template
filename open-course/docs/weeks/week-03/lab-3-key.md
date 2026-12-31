# Lab 3 key

For [Lab 3](lab-3.md). Model: steel cantilever of square section,
$b = h = 100$ mm, length $l$ from 50 mm to 10 m, $F = 100$ N on the free end,
Ansys Structural Steel ($E = 200$ GPa, $\nu = 0.3$), 20 mm brick mesh.

## Reference numbers

**Hand values** across the class range. $\sigma_{\max} = 6Fl/(bh^2)$ is
$0.6\ \text{MPa}$ per meter of length, and $\tau_{\max} = 3F/(2bh)$ is the same
for every beam.

| $l$ | $h/l$ | $\sigma_{\max}$ (MPa) | $\tau_{\max}$ (MPa) | $\tau_{\max}/\sigma_{\max} = h/(4l)$ |
|---:|---:|---:|---:|---:|
| 50 mm | 2 | 0.030 | 0.015 | 0.50 |
| 100 mm | 1 | 0.060 | 0.015 | 0.25 |
| 250 mm | 0.4 | 0.150 | 0.015 | 0.10 |
| 500 mm | 0.2 | 0.300 | 0.015 | 0.050 |
| 1 m | 0.1 | 0.600 | 0.015 | 0.025 |
| 2 m | 0.05 | 1.20 | 0.015 | 0.0125 |
| 5 m | 0.02 | 3.00 | 0.015 | 0.0050 |
| 10 m | 0.01 | 6.00 | 0.015 | 0.0025 |

1. $\sigma_{\max} = \dfrac{6(100\ \text{N})(10\,000\ \text{mm})}{(100\ \text{mm})(100\ \text{mm})^2} = 6.00\ \text{MPa}$ for the 10 m beam.
2. $\tau_{\max} = \dfrac{3(100\ \text{N})}{2(100\ \text{mm})(100\ \text{mm})} = 0.015\ \text{MPa}$; $V = F$ at every section, so it does not depend on $l$.
3. $\dfrac{\tau_{\max}}{\sigma_{\max}} = \dfrac{3F/(2bh)}{6Fl/(bh^2)} = \dfrac{h}{4l}$.

**Model readings.**

| Reading | Hand | Ansys Workbench, 20 mm bricks (Fall 2026) | CalculiX, independent check |
|---|---:|---:|---:|
| Top-face bending stress 100 mm from the wall, middle of the width, 10 m | 5.94 MPa | not recorded | 5.96 MPa (0.3 percent high) |
| Largest bending stress, 10 m | 6.00 MPa | not recorded | 8.11 MPa (35 percent high), corner of the fixed face |
| Largest bending stress, 50 mm | 0.030 MPa | not recorded | 0.0521 MPa (74 percent high), corner of the fixed face |
| Shear at mid-length and mid-depth, middle of the width, 500 mm to 10 m | 0.015 MPa | about 0.015 MPa | 0.0140 MPa (7 percent low) |
| The same on a side face | 0.015 MPa | not recorded | 0.0172 MPa (15 percent high) |
| Shear at mid-length and mid-depth, middle of the width, 50 mm | 0.015 MPa | not recorded | 0.0144 MPa (4 percent low) |
| Most negative and most positive shear, 10 m | no formula | not recorded | -1.59 and +0.95 MPa, on the fixed face |
| Tip deflection, 10 m, $Fl^3/(3EI)$ | 20.0 mm | about 20 mm | 19.99 mm |

The Fall 2026 pages give no Ansys values beyond two expected readings. The
CalculiX run, [ccx_lab3_beams.py](../../labs/checks/ccx_lab3_beams.py), uses
quadratic bricks (C3D20R) 20 mm long, six through the depth and the width,
with the end face fixed and the 100 N spread evenly over the loaded face.
Halving the element size on the 500 mm beam raises the largest bending stress
from 0.415 to 0.518 MPa (38 to 73 percent above the formula); the top-face
reading 100 mm from the wall stays at 0.241 MPa, against the formula's 0.240.
The shear readings for 500 mm to 10 m are from the finer run (on the 20 mm
mesh they are 0.0142 and 0.0174 MPa).
[check_lab3.py](../../labs/checks/check_lab3.py) recomputes every hand value
and percentage on this page and the handout.

## The decision: acceptable answers

**Where to read the bending stress.** Full marks for a reading on the top face
at least half a depth from the wall, compared with $6F(l - x)/(bh^2)$ there: in
CalculiX the top-face path on the 500 mm, 2 m and 10 m beams follows the
formula within about 1 percent from 40 mm out to 60 mm short of the loaded
end. Full marks also for the overall Maximum with its place and the reason:
the fixed face stops the top and bottom fibers from shrinking or swelling
sideways as they do elsewhere, which raises the stress, and at a corner of a
fixed face the exact stress is unbounded, so the number grows each time the
mesh is refined. A Maximum with its place but no reason earns the table row,
not the decision row. On the 50 and 100 mm beams the local effects of the
support and the load overlap and no part of the top face is clear of both;
saying so, and reporting the Maximum as a property of the block rather than a
check of H-1, earns full marks.

**When the shear stress can be left out.** Any threshold with a reason earns
the row. The usual one: $h/(4l)$ under 5 percent, so $h/l$ under 0.2 and
$l > 5h$, 500 mm here; 10 percent gives $2.5h$, 250 mm. The strongest reports
notice that the two largest values act at different points: on the top and
bottom faces, where the bending stress is largest, the transverse shear stress
is zero, so leaving it out does not change the critical stress of a solid
rectangular section. The neutral axis governs only when its pure shear is
worse than the faces' tension: by the maximum shear stress theory when
$\tau_{\max} > \sigma_{\max}/2$, so $l < h/2$, 50 mm; by distortion energy when
$\sqrt{3}\,\tau_{\max} > \sigma_{\max}$, so $l < (\sqrt{3}/4)h$, about 43 mm.
Shear matters more in thin webs, in short deep parts such as keys and pins,
and in the deflection of short beams.

**The class plot.** The shear points sit flat, within 6 percent of 0.015 MPa
at every length in CalculiX. The bending points rise in proportion to $l$ but
sit 35 to 74 percent above the H-1 line in CalculiX, because the workbook takes
the overall Maximum. A 5 percent threshold read off the points therefore lands
near 0.34 m rather than H-3's 0.5 m; a report that notices the offset and
explains it earns the row.

## Figures and the explanation

Full marks need: Figure 1 with the largest normal stress at a corner of the
fixed face, tension on top and compression underneath; Figure 2 with the shear
stress near zero at both faces and largest in size at mid-depth, compared with
H-2 and the gap explained (H-2 is the average across the width; a square
section carries less shear in the middle of the width and more at the sides);
and why the model departs from the formulas near the wall (the support's local
effect, gone within about half a depth) and on the short beams (no part is far
enough from both ends for the beam formulas).

## Common errors

- **The shear stress's Maximum taken as the beam's.** With the load in -Y the
  shear stress is negative, and both its Maximum and its Minimum sit on the
  fixed face, set by the support: +0.95 and -1.59 MPa on the 10 m beam in
  CalculiX, and on the 500 mm beam both grow when the elements are halved. The
  mid-length path reads the beam's own shear.
- **Units.** $l$ in millimeters with $b$ and $h$ in meters puts H-1 out by a
  factor of a thousand; $c = h$ instead of $h/2$ doubles it.
- **The force along the length.** The beam is pulled, not bent: a uniform
  0.01 MPa normal stress and no shear, and the model still solves.
- **The wrong formula value.** On the 1 m beam, 100 mm from the wall the
  formula gives 0.54 MPa, 10 percent below $\sigma_{\max}$; that gap is not
  model error.
- **The model as the reference** in the percent difference, or no direction
  where it matters.
- **The mid-length path at the wrong X**, such as half the length in meters
  typed into a millimeter field.
