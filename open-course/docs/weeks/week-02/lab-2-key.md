# Lab 2 key

For [Lab 2](lab-2.md). Model: solid round bar, $d = 10$ mm, $l = 80$ mm,
$T = 1$ N m, $E = 10$ GPa, $\nu = 0.24$.

## Reference numbers

| Quantity | Hand | Ansys Workbench, 1.5 mm hexahedral mesh | CalculiX, independent check |
|---|---:|---:|---:|
| Largest shear stress at the surface | 5.09 MPa | about 5.15 MPa (1.1 percent high) | 5.10 MPa at mid-length |
| Largest principal stress | 5.09 MPa | about 5.19 MPa (1.9 percent high) | 5.10 MPa at mid-length |
| Angle of the tension arrows to the axis | 45 degrees | 45 degrees, all the way round | |
| Angle of twist of the loaded end | 1.16 degrees | 1.16 degrees | 1.16 degrees |

**Hand values.**

1. $\tau_{\max} = \dfrac{16T}{\pi d^3} = \dfrac{16(1000\ \text{N mm})}{\pi (10\ \text{mm})^3} = 5.09\ \text{MPa}$
2. Pure shear: $\sigma_A = +5.09$ MPa and $\sigma_B = -5.09$ MPa, on planes at
   $\pm 45$ degrees to the axis.
3. $G = \dfrac{E}{2(1 + \nu)} = \dfrac{10\,000}{2(1.24)} = 4032\ \text{MPa}$,
   $J = \dfrac{\pi d^4}{32} = 981.7\ \text{mm}^4$, and
   $\theta = \dfrac{Tl}{GJ} = \dfrac{(1000)(80)}{(4032)(981.7)} = 0.0202\ \text{rad} = 1.16°$.

The CalculiX run is [ccx_lab2_torsion.py](checks/ccx_lab2_torsion.py): quadratic
hexahedral elements (C3D20R), 8192 elements and 35 169 nodes, the loaded face
tied to a rigid body carrying the 1000 N mm moment.
[check_week02.py](checks/check_week02.py) recomputes every hand value and
percentage on this page and the handout.

## The decision: acceptable answers

**Where to read.** Any section at least one diameter (10 mm) from both end
faces is acceptable, and mid-length, 40 mm from the support, is the natural
choice. The strongest reports probe the surface from end to end and find the
shear nearly flat along the whole bar: a round bar's cross sections stay plane
in torsion, so a fixed end face and a moment spread over the other face
disturb the field very little. In the CalculiX run the surface shear at
mid-length is 5.10 MPa, and the largest value anywhere (5.11 MPa) sits along a
seam of the mesh, the same at every section, rather than at an end. A report that reads the overall
maximum, says where it is, and explains why it differs from the mid-length
value also earns full marks. A report that copies the overall maximum without
saying where it came from earns the table row but not the decision row.

**The mesh check.** Any second element size with both readings reported earns
the row. Halving the 1.5 mm size should move the reading by well under
2 percent, which shows 1.5 mm is fine enough; a much coarser mesh can move it
by more, and saying so, with the percent change, is a correct answer too.

**Why the model reads 1 to 2 percent high.** The model reports stress at
nodes, averaged from the elements around each node, and a finite mesh only
approximates the round surface; both effects shrink as the mesh is refined.
The hand formula itself is exact for this bar.

## Figure 1 and the explanation

Full marks need a plot zoomed until the tension arrows are plainly at 45
degrees, with only the bar in the frame, and an explanation that says: the
surface is in pure shear, which is the same state as tension and compression
of equal size on planes at 45 degrees; chalk is brittle and much weaker in
tension, so it opens perpendicular to the tension arrows; a crack that keeps a
constant 45 degree angle around a round bar is a helix; a ductile bar yields
in shear first, on the cross section, and tears straight across.

## Common errors

- **The moment typed as 1 instead of 1000 N mm:** every stress a thousand times
  too small. The 5 MPa hand value catches it.
- **The radius and the diameter swapped:** $d$ in place of $r$ in $Tr/J$
  doubles the stress; the radius in $\pi d^4/32$ makes $J$ sixteen times too
  small.
- **Reading the von Mises stress as the shear stress:** for pure shear von
  Mises is $\sqrt{3}\,\tau = 8.8$ MPa, not 5.1 MPa.
- **The moment about the wrong axis:** the stress is not uniform around the
  surface, which is the tell.
- **Concluding that the model proves chalk breaks at a given torque.** The
  agreement shows the model solves the same idealized problem as the hand
  formula (verification). It says nothing about the strength or flaws of real
  chalk; breaking several sticks with a known torque would.
