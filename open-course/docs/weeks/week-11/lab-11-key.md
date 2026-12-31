# Lab 11 key

For [Lab 11](lab-11.md). Both models are axisymmetric and steel,
$E = 200$ GPa and $\nu = 0.3$. The cylinder: $r_i = 50$ mm, $r_o = 80$ mm,
50 mm long, $p_i = 40$ MPa on the bore, both end edges held axially. The press
fit: a solid shaft drawn at radius 25.05 mm and 60 mm long, in a hub from
radius 25.00 mm to $r_o = 50$ mm and $l = 40$ mm long, so $R = 25$ mm and
$\delta = 0.05$ mm; frictional contact, $f = 0.2$.

## Reference numbers

| Cylinder, 1 mm mesh, at mid-length | Hand | Ansys Workbench, August 2026 draft | CalculiX |
|---|---:|---:|---:|
| Hoop stress at the bore | 91.3 MPa | 91.27 MPa | 91.28 MPa |
| Hoop stress at the outside | 51.3 MPa | 51.28 MPa | 51.28 MPa |
| Radial stress at the bore | -40.0 MPa | -39.99 MPa | -39.97 MPa |

| Press fit, 0.125 mm contact mesh | Hand | Ansys Workbench, August 2026 draft (both shaft ends held) | CalculiX, both shaft ends held | CalculiX, one shaft end held (as in the handout) |
|---|---:|---:|---:|---:|
| Contact pressure at mid-length | 150 MPa | 151.9 MPa | 152.2 MPa | 150.3 MPa |
| Contact pressure 2 mm in from a hub end | | 179.4 MPa | 178.8 MPa | 167.0 MPa |
| Total normal contact force | 942 kN | 1020 kN | 1024 kN | 979 kN |
| Hoop stress at the hub bore, mid-length | 250 MPa | 274 MPa | 275 MPa | 268 MPa |
| Von Mises stress at the hub bore, mid-length | 350 MPa | 370 MPa | 371 MPa | 362 MPa |
| Peak at the hub end face, 0.25 then 0.125 mm contact mesh | | 406, 497 MPa | 646, 783 MPa | 408, 494 MPa |

The Ansys values are the reference runs made for the August 2026 draft of
this lab, recorded in the draft's model write-up. They are not class results:
the Fall 2026 class ran a different Lab 11, a gear pair and a slider-crank. The
CalculiX values come from
[ccx_lab11_cylinder_pressfit.py](../../labs/checks/ccx_lab11_cylinder_pressfit.py):
quadratic axisymmetric elements (CAX8) and surface-to-surface penalty contact
with friction, the pressure taken from the program's contact output as the
Ansys contact tool reports it. Held the same way, the two programs agree within
1 percent on every press-fit value except the peak at the end face. There,
with both shaft ends held, CalculiX reads about 1.6 times Ansys (646 and
783 MPa against 406 and 497 MPa); held at one end, as the handout asks, it
reads 408 and 494 MPa. In both programs the peak grows by
21 to 22 percent from the 0.25 to the 0.125 mm mesh: at a sharp corner the
peak belongs to the contact formulation and the mesh, not to the fit.
[check_lab11.py](../../labs/checks/check_lab11.py) recomputes every hand value
and percent on this page.

**Hand values.**

1. Lamé factor: $\dfrac{p_i r_i^2}{r_o^2 - r_i^2} = \dfrac{40(2500)}{6400 - 2500} = 25.64\ \text{MPa}$
2. Hoop stress at the bore: $\sigma_t = 25.64\,(1 + 6400/2500) = 91.3\ \text{MPa}$
3. Radial stress at the bore: $\sigma_r = 25.64\,(1 - 6400/2500) = -40.0\ \text{MPa}$, which is $-p_i$ as it must be
4. Hoop stress at the outside: $\sigma_t = 25.64\,(1 + 1) = 51.3\ \text{MPa}$, where $\sigma_r = 0$
5. Interface pressure: $p = \dfrac{(200\,000)(0.05)(2500 - 625)}{2(25)(2500)} = 150\ \text{MPa}$
6. Hoop stress at the hub bore: $\sigma_t = 150\,\dfrac{2500 + 625}{2500 - 625} = 250\ \text{MPa}$
7. Normal force for a uniform pressure: $F_n = 2\pi(25)(40)(150) = 942\,000\ \text{N} = 942\ \text{kN}$
8. Von Mises stress at the hub bore: $\sigma' = \sqrt{250^2 - (250)(-150) + 150^2} = 350\ \text{MPa}$
9. Factor of safety: $n = 420/350 = 1.2$
10. Torque capacity (H-4): $T = (0.2)(942\,000)(25) = 4.71 \times 10^6\ \text{N mm} = 4.71\ \text{kN m}$

**The cylinder's held ends.** Holding both end edges axially makes the wall
plane strain, with an axial stress
$\sigma_z = \nu(\sigma_t + \sigma_r) = 0.3(51.28) = 15.4$ MPa, and the bore
von Mises stress is 114.2 MPa against 116.5 MPa for an open-ended cylinder.
The hoop and radial stresses do not change, which is why Table 1 compares only
those.

**The press fit's support.** The draft's run held both end edges of the
shaft, which stops the shaft lengthening as the fit squeezes it. CalculiX shows
the cost: a mean axial compression of 67.8 MPa across the shaft at mid-length,
against 21.7 MPa with one end held, and a pressure 2 mm in from a hub end
7 percent higher. The handout holds one end only, which loads nothing: a run
holding the plane of symmetry of both bodies (y = 30 mm) agrees with it within
1 percent on every quantity in the table except the end-face peak. A report that
holds both ends and says so still earns the table row; its numbers will sit
near the Ansys column.

**Why the press fit differs from H-2.** The hand formula assumes a uniform
pressure, with the shaft and the hub the same length and free at their ends.
Here the shaft runs 10 mm past each end of the 40 mm hub, and the hub is loaded
more heavily near its ends, so the total force reads 3.9 percent above $F_n$ while the
mid-length pressure lands on H-2. The hoop stress at the hub bore reads
7 percent above H-2 for another reason. The hand formula takes the axial stress
as zero, and in the model the hub bore at mid-length carries about 60 MPa of
axial tension, from friction (the squeezed shaft lengthens, the stretched hub
shortens) and from bending of the short hub wall. The bore's radial growth
matches the hand value within 0.2 percent, so the hoop strain is the same, and
the axial stress adds $\nu\sigma_z \approx 18$ MPa to the hoop stress.

## The decision: acceptable answers

**For the torque.** The torque depends on the pressure over the whole
interface, so the strongest answer uses the model's total normal force:
$T = (0.2)(979\,000)(25) = 4.9 \times 10^6$ N mm, or 4.9 kN m,
3.9 percent above H-4. The mid-length pressure or the hand value also earns the
row when the report calls it the lower, conservative choice.

**For yielding and fretting at the hub face.** A pressure read a stated
distance in from the end face, where the two meshes agree within 2 percent:
1 to 3 mm in is usual, and 2 mm in reads about 1.11 times the mid-length
pressure. Carried through H-3, that lowers the factor of safety from 1.20 to
about 1.08; scaling the model's mid-length von Mises stress (362 MPa) instead
gives about 1.04, also accepted. Both are estimates, because the formulas of
H-2 and H-3 hold only away from the ends. The peak at the end face answers neither use, because it
has no converged value (see the mesh check), and a report that gives it as "the
pressure at the hub end" does not earn the row.

**The mesh check.** Halving the contact element size moves the mid-length
pressure from 150.2 to 150.3 MPa in CalculiX and leaves the 2 mm station
(167.0 MPa) and the total force (979 kN) unchanged to the digits shown, while
the peak grows by 21 percent (408 to 494 MPa). Saying so, with the percent
changes, is the evidence the row needs.

## Figure 1 and the explanation

Full marks need the pressure along the interface at the finer mesh, nearly
flat at about the hand value over the middle of the hub and rising over the
last few millimeters toward each end, with the chosen values marked, and an
explanation that says:

- the shaft runs on past each end of the hub, and the unloaded shaft beyond
  stiffens the shaft's surface near the hub end against being squeezed, so the
  pressure rises there; the hand formula treats the shaft as ending where
  the hub does;
- the end face meets the bore at a sharp corner, where the peak has no finite
  value, so it keeps growing with refinement;
- a real hub has a chamfer or an edge radius at the bore, and modeling one is
  what would give a peak that settles.

![Contact pressure along the 40 mm hub at the 0.25 and 0.125 mm contact meshes: the two curves lie on top of each other, near 150 MPa over the middle and rising over the last few millimeters at each end, with markers at 2 mm in and at mid-length; a zoom on the last 3 mm shows them parting only at the end face, at 408 and 494 MPa](../../labs/figures/lab11-contact-pressure.png)

*The reference profile, one shaft end held, from CalculiX. Drawn by
[make_lab11_figures.py](../../labs/figures/make_lab11_figures.py) from
[lab11-contact-pressure.csv](../../labs/figures/lab11-contact-pressure.csv),
which the CalculiX script writes.*

## Common errors

- **2D Behavior left at Plane Stress:** the cylinder's hoop stress misses H-1
  by far more than a few percent. The cylinder is there to catch this before
  the press fit.
- **The wrong stress component:** with Y as the axis, X is radial, Y axial and
  Z hoop. Reading Y as the hoop stress gives the 15 MPa axial stress.
- **"Adjust to Touch" on the contact:** it closes the drawn overlap, and the
  contact pressure comes out near zero.
- **The diametral interference used as $\delta$:** 0.10 mm doubles $p$ to
  300 MPa. The formula uses the radial interference, 0.05 mm.
- **A support on the hub, or on both ends of the shaft:** it holds a part
  against the axial stretch the fit causes. A support that only stops the
  assembly sliding has a reaction near zero.
- **The whole rise toward the hub ends called a mesh artifact:** the rise over
  the last few millimeters comes from the free hub ends, and both meshes agree
  on it; only the value at the corner depends on the mesh.
- **Concluding that the model proves the fit carries 4.7 kN m:** the model
  and the hand formula share one idealization (perfect parts, the stated
  interference and friction coefficient), and only tests of assembled parts
  show what a real fit carries.
