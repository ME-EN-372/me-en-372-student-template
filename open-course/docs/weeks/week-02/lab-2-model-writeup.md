# Lab 2 model writeup: Chalk in Torsion (Th Sep 10)

A complete writeup in the student template's format, filled the way a strong pair would fill it. Numbers marked *hand* are worked below; numbers marked *reference run* are the sibling repository's measured Ansys 2024 R1 run of this exact model (`outputs/torsion-001/wb_mech_result.txt`, 1.5 mm hexahedral mesh, 20 200 nodes, 4 590 elements). Lab 2 has no committed prediction, no part-2 route and no extra credit, so the template's "Stage B part 2" and "Appendix: committed predictions" sections are marked not required here; a student who leaves them out loses nothing.

## What a TA looks for

| Row | Pts | Full | Partial | Zero |
|---|---:|---|---|---|
| Stage A | 4 | 10 × 80 mm bar, P-1 = 5.09 MPa worked with units shown, FEA within 3 percent of it, and the unit system Mechanical was in named in the sheet's Table 6-0 | one of the four missing (−1 each); FEA off by a factor of 1000 with the cause diagnosed in A-1 (−1) | FEA off by a factor of 1000 and not diagnosed (−2), or no hand value |
| Stage B, plot and paragraph | 3 | vector plot zoomed with only the maximum principal arrows shown; paragraph says pure shear is tension at 45 degrees, chalk is tension-governed so it opens perpendicular to the arrows, a constant angle wrapping a cylinder is a helix, and a ductile bar yields in shear on the cross-section | unzoomed three-color plot (−1); paragraph says the model "simulates the crack" (−1); ductile case missing (−1) | no plot, or a plot with no paragraph |
| Stage B, hand values | 3 | P-2 (plus and minus τ at plus and minus 45 degrees) and P-3 (about 0.34 N·m for d = 9.5 mm) worked; T_ult in Table 6-1; A-2 says the stress is independent of E and the twist is not | one item missing (−1 each) | none worked |

Exit question (completes the submission, no points). Model answer: the agreement proves verification, that the model solves the torsion idealization the hand equation solves; it does not prove chalk fails at 2 MPa or that a real stick has this bar's section and flaw population (no validation); one measurement wanted before trusting 0.34 N·m is the fracture torque of several real sticks on a torque wrench or a known lever arm, to see the spread. The two common wrong answers: "the agreement proves the model is accurate for chalk" (confuses verification with validation), and "we would want a finer mesh" (the mesh is already converged to one percent; the missing thing is a measurement of the material, not of the model).

---

# Lab 2 writeup: Chalk in Torsion, Why It Breaks on a 45 Degree Spiral

**Lab:** 2, Thursday, September 10, 2026  **Section:** 2:00
**Pair:** A. Student and B. Student  **Submitted from:** A. Student's repository

## Stage A: the demo from Wednesday, modeled

**What the demo was:** in class on Wednesday, September 2 every pair twisted a crayon until it broke on a spiral, and the chalk in the Lecture 2 deck's clips broke the same way; Stage A is that stick rebuilt in Ansys as a 10 mm by 80 mm bar carrying 1 N·m.

| Quantity | Hand value (P-1) | Finite element analysis (FEA) value | % difference |
|---|---:|---:|---:|
| Maximum shear stress at the surface | 5.09 MPa | 5.15 MPa | +1.2 |
| Unit system Mechanical was in | | Metric (mm, kg, N), moment entered as 1000 N·mm | |



The model puts the largest shear on the outer surface all the way round the bar and zero on the centerline, which is where the hand formula puts it: τ = Tr/J grows linearly with radius. The size matches to 1.2 percent, and the remaining gap is mesh averaging on a 1.5 mm hexahedral mesh, not a modeling error.

## Objective

Does a solid round bar in torsion, modeled as chalk (E = 10 GPa, ν = 0.24), carry the shear stress that τ_max = 16T/(πd³) predicts, and does the software show that the same state of stress is tension on a plane at 45 degrees to the axis, which is the plane the chalk broke on?

## Stage B part 1: model summary

| Choice | What I used | Why |
|---|---|---|
| Geometry and idealization | Solid cylinder, d = 10 mm, L = 80 mm, sketched in DesignModeler (Units → Millimeter set first) | A chalk stick is a solid round bar; the first sketch dimensioned in the default meters gave a 10 m bar, which is why the units are set before the circle |
| Material | Isotropic, E = 1e10 Pa, ν = 0.24 | Chalk-like stiffness; the stresses do not depend on it, the twist does (A-2) |
| Element type | Solid hexahedra, quadratic, from the sweep mesh | A cylinder sweeps into clean bricks, which read surface stress well |
| Mesh (element size and count at the reported result) | 1.5 mm; 4 590 elements, 20 200 nodes | Fine enough that τ_max sits within 1.2 percent of the hand value |
| Boundary conditions | Fixed support on one end face (area 78.5 mm²) | One end held, the other twisted, like holding one end of the stick |
| Loads | Moment on the other end face, Define By = Components, Z = 1000 N·mm (1 N·m) | The field is denominated in N·mm on the lab image; typing 1 gives every stress a thousand times low |

## Results

| Quantity | Hand (P-2) | FEA |
|---|---:|---:|
| Maximum principal stress, σ1 | 5.09 MPa | 5.19 MPa |
| Angle of the maximum principal arrows to the axis | 45 degrees | 45 degrees, all the way round |
| Twist of the free end | 1.16 degrees | 0.1011 mm at r = 5 mm, which is 1.16 degrees |
| Fracture torque of a 9.5 mm chalk stick (P-3) | 0.34 N·m | not modeled |



The maximum principal stress, 5.19 MPa, is the shear stress to within two percent, and it is largest on the outer surface and zero on the axis, the same distribution as the shear. The vector plot is the point of the lab: with the Y and Z arrows turned off and the view zoomed in, every maximum-principal arrow sits at 45 degrees to the bar's axis, and the angle does not change as the arrows wrap around the circumference. A line that keeps a constant angle while wrapping a cylinder is a helix. Chalk is brittle, weaker in tension than in shear, so it opens on the plane perpendicular to those arrows, and that plane is the spiral break face from class. A Tootsie Roll is ductile, yields in shear first, and tears straight across on the cross-section, where the shear is largest. The model draws the direction the crack opens perpendicular to; it does not grow a crack.

Total deformation at the free end is 0.1011 mm at the surface, a twist of 0.0202 rad, 1.16 degrees, against the hand value θ = TL/(GJ) = 1.16 degrees (G = E/(2(1 + ν)) = 4.03 GPa, J = πd⁴/32 = 982 mm⁴).

## Hand-calc comparison

**Hand calculation (P-1):** τ_max = 16T/(πd³) = 16 × 1 N·m / (π × (0.010 m)³) = 5.09 MPa. A diameter left in millimeters cubed gives 5.09 × 10⁻³, off by a thousand. Two lengths are in play and each belongs to one equation: the torque is a force times the lever arm it acts on (in Lecture 2, the pedal force times the 170 mm crank), while the stress formula uses the bar's own outer radius, r = d/2 = 5 mm; here T is given, so the only length to get right is r.

**P-2:** for pure shear of size τ the principal stresses are +τ and −τ, at plus and minus 45 degrees to the axis: σ1 = +5.09 MPa, σ2 = −5.09 MPa.

**P-3:** with τ_ult ≈ 2 MPa and d = 9.5 mm, T_ult = τ_ult πd³/16 = 2 × 10⁶ × π × (0.0095)³ / 16 = 0.34 N·m. That is a force of about 70 N applied tangentially at the stick's surface (r = 4.75 mm), or two fingers a few centimeters from the axis, which is why the class could break one by hand.

**Committed prediction:** not required for Lab 2.

**FEA:** 5.15 MPa  **Percent difference:** +1.2 percent.

**A-1.** The 1.2 percent that is left is mesh averaging: a 1.5 mm brick on a 10 mm bar reports the surface stress from an integration point slightly inside the surface, and the maximum-shear result is an averaged nodal value. It is not a units error, which would show as a factor of 1000, and not a boundary-condition error, which would move the stress off the uniform surface distribution.

**A-2.** The stress did not depend on the modulus because a solid round bar in torsion is statically determinate: the stress follows from equilibrium and the cross-section alone, τ = Tr/J, with no material property in it. The twist did depend on it, θ = TL/(GJ), so a steel bar of the same size under the same torque (G = 77 GPa) carries the same 5.09 MPa and twists about 19 times less, 0.06 degrees.

**A-3.** The vector plot shows the direction of the maximum principal stress at every point on the surface, which is the direction the crack opens perpendicular to. It does not show a crack, a crack path, or a strength: the model has no failure criterion and no flaw in it.

## Stage B part 2: where you took it

Not required for Lab 2; there are no part-2 routes and no extra credit on this lab.

## Conclusion

The model can be trusted for the stress state in a solid round bar under a known torque, to about one percent against the closed-form solution, and it shows why a brittle bar breaks on a helix and a ductile one across. It cannot say when a real stick breaks: that needs a measured strength and its scatter, which no model supplies.

## Appendix: committed predictions

Not required for Lab 2.

## AI use

None.
