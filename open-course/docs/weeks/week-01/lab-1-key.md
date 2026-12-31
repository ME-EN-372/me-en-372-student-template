# Lab 1 key

For [Lab 1](lab-1.md). Model: steel plate $l = 120$ mm, $b = 40$ mm,
$t = 6$ mm, with a 12 mm hole on the centerline 30 mm from the support; one
end face fixed, $F = 100$ N perpendicular to the plate on the other end face;
$E = 200$ GPa, $\nu = 0.30$.

## Reference numbers

| Quantity | Hand | Accept | CalculiX, independent check |
|---|---:|---:|---:|
| Point 2: von Mises stress, top face, 75 mm from the support | 18.8 MPa | 17.5 to 20.0 MPa | 18.8 MPa |
| Point 1: von Mises stress at the flank of the hole, top face | 53.6 MPa nominal, times $K_t$ | 60 to 90 MPa | 80.7 MPa ($K_t = 1.51$) |
| Point 3: deflection of the loaded end | 0.400 mm (0.421 mm with the hole) | 0.40 to 0.43 mm | 0.426 mm |
| Largest stress on the fixed end face | no finite value (nominal 50.0 MPa) | not graded as a number; it rises with every refinement | 39.0 to 86.9 MPa, climbing |

No Ansys run was recorded with the course in Fall 2026, so this key has no
column for one. The Fall 2026 key expected point 1 at 80 to 110 MPa; the
reason the range above is lower follows the hand values. The CalculiX run is
[ccx_lab1_bracket.py](../../labs/checks/ccx_lab1_bracket.py): the start file
meshed by gmsh in quadratic tetrahedra (C3D10), four meshes with element
sizes of 6, 1.5, 0.6 and 0.3 mm at the hole and 8, 4, 0.5 and 0.25 mm at the
fixed face (2 233 to 194 600 nodes), the load spread over the end face as a
uniform traction. Points 2 and 3 change by less than 1 percent across the four
meshes. Point 1 reads 72.0 MPa on the coarsest, about a default mesh with six
elements around the hole, and settles at 80.7 MPa. The largest stress on the
fixed face reads 39.0, 39.2, 70.9 and 86.9 MPa, and on the finest mesh it
passes point 1.

**Hand values.** Every number on the handout and this key is recomputed by
[check_lab1.py](../../labs/checks/check_lab1.py).

1. $I = \dfrac{bt^3}{12} = \dfrac{(40)(6)^3}{12} = 720\ \text{mm}^4$, with $c = 3$ mm.
2. Point 2: $M = (100\ \text{N})(45\ \text{mm}) = 4500\ \text{N mm}$, and
   $\sigma = \dfrac{(4500)(3)}{720} = 18.8\ \text{MPa}$.
3. Point 1: $M = (100)(90) = 9000\ \text{N mm}$ on the net section,
   $I_\text{net} = \dfrac{(28)(6)^3}{12} = 504\ \text{mm}^4$, so
   $\sigma_0 = \dfrac{(9000)(3)}{504} = 53.6\ \text{MPa}$.
4. Point 3: $y = -\dfrac{(100)(120)^3}{3(200\,000)(720)} = -0.400\ \text{mm}$, downward.
   Beam theory with the hole's narrower section over its 12 mm gives
   0.421 mm, and transverse shear adds 0.0008 mm.
5. Support: $M = (100)(120) = 12\,000\ \text{N mm}$ and
   $\sigma = \dfrac{(12\,000)(3)}{720} = 50.0\ \text{MPa}$.

**Why the range for point 1 is lower than in Fall 2026.** That key took a
stress concentration factor of 1.7 to 1.9 for a hole in a wide plate in bending
and applied it to the net-section stress. Here the hole is three tenths of the
plate's width, and a finite width lowers $K_t$ measured against the net
section. CalculiX converges to 80.7 MPa, $K_t = 1.51$, and its
coarsest mesh reads 72.0 MPa. Grade point 1 against **60 to 90 MPa**: no
Ansys run was recorded, so the floor leaves room below CalculiX's coarsest
reading for a default Ansys mesh with fewer elements around the hole, while
the errors below (the side facing the support, a load in the plate's plane,
a unit slip) all read far outside it. Shigley's chart for a rectangular bar
with a transverse hole in bending ([Table A-15, p. 1060][TA-15]) uses the
same net-section stress; this key has not read a value off it.

**Why point 3 reads 7 percent high.** The hand formula is for a plain plate.
The hole removes 30 percent of the section over 12 mm where the moment is
large, which beam theory puts at 0.021 mm; with it, CalculiX and the hand value
agree within about 1 percent. Grade point 3 against **0.40 to 0.43 mm** and
point 2 against **17.5 to 20.0 MPa**.

## The decision: acceptable answers

Around the edge of the hole on the top face the stress is largest at the two
flanks, 90 degrees around from the side that faces the support: 80.7 MPa on
the finest CalculiX mesh, against 11.3 MPa on the side that faces the support.
Where the plot's largest stress sits depends on the mesh. On CalculiX's
three coarser meshes it is at the hole. The fixed face reads 39 MPa on the
two coarsest. The handout's optional step 10 refines the fixed face and the
hole together, close to CalculiX's two finest meshes (0.5 and 0.25 mm at the
face, 0.6 and 0.3 mm at the hole): there the fixed face's peak climbs from
70.9 to 86.9 MPa, 23 percent, and passes point 1, while point 1 moves from
80.5 to 80.7 MPa, 0.2 percent. The Fall 2026 key
expected the largest stress at the fixed end on the default Ansys mesh, and no
recorded run settles which.

Full marks (3) for point 1 read at a flank of the hole on the top face (the
bottom face gives the same stress in compression), about 81 MPa, with reasons
that cover both of these:

- **The place.** The bending stress on the section through the hole is
  largest there: the net-section stress, 53.6 MPa, times a $K_t$ of about 1.5.
- **The plot's largest number.** If it sits at the flank, it is the same
  reading. If it sits at the fixed end, the sharp corner against a rigid wall
  has no finite stress, so the peak climbs with every refinement and the real
  value depends on the weld or radius the model leaves out. If it sits under
  the load, it shows how the load was applied, on an edge or a point, not the
  bracket.

Two points for the flank with one of those reasons. One point for the plot's
largest number reported as point 1 with no check of where it sits, or for the
side of the hole that faces the support with a reason. None for the peak at
the fixed end reported as the bracket's stress.

## Grading notes

- Grade for accuracy against the ranges above, as the handout says: it
  catches a model set up wrongly before Lab 2 depends on it. In Fall 2026 the
  instructor graded Lab 1 for completion (the results file anywhere in the
  repository plus the submission earned full credit); an instructor who keeps
  that should say so to the class.
- A student who misses the session works through the
  [tutorial](../../lab-01-fea-onboarding/index.html) alone and submits; Fall
  2026 allowed a week.
- When running the session: stagger the software launches by row, keep one
  teaching assistant on GitHub invitations, and never cut the results-file
  commit or the submission. Before the solve, asking where the peak will be
  splits the room between the support and the hole, which sets up the
  decision.

## Common errors

- **Point 2 reads about 0.019 MPa or about 19 000 MPa.** The unit system (newtons
  against millinewtons, meters against millimeters); set Metric (mm, kg, N, s).
- **Point 2 far from 18.8 MPa and a bright line in the plot.** The support or
  the load is on an edge, not the end face; the deflection is off 0.4 mm too.
- **Point 2 reads about 2.8 MPa and point 3 about 0.009 mm.** The load is in
  the plate's plane, so the plate bends about its stiff axis.
- **Point 1 reads about 11 MPa.** It was read on the side of the hole that
  faces the support, where the stress is low. The Fall 2026 figure marked that
  side by mistake; the redrawn figure marks the whole hole and leaves the place
  to the decision.
- **The plot's largest number copied into a point row, or the display scale
  factor of the animation reported as the deflection.** The deflection is
  about 0.43 mm; the scale factor only enlarges the picture.
- **"My file is gone" at the next login.** It was saved to the lab machine's
  local drive, which is wiped; save to the network home directory.
- **The start file will not import.** The browser saved it as text; download
  it again with the raw-file button.

<!-- shigley-links -->
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
