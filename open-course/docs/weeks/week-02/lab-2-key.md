# Lab 2 Key: Chalk in Torsion (Th Sep 10)

**Student sheet:** [`../lab-02-chalk-torsion.md`](lab-2.md)
**Replaced:** the Ansys 2D truss lab, on 2026-09-04 at the instructor's direction; its sheet is kept at `../retired/lab-02-2d-truss.md` and its key at `lab-02-2d-truss-key-retired.md`.

## Expected values

Model: solid round bar, d = 10 mm, L = 80 mm, T = 1 N·m, E = 10 GPa, nu = 0.24, 1.5 mm hexahedral mesh.

| Quantity | Hand | Reference run (2024 R1) |
|---|---:|---:|
| Maximum shear stress at the surface | 5.093 MPa | 5.154 MPa (1.2 % high) |
| Maximum principal stress | 5.093 MPa | 5.186 MPa |
| Angle of maximum principal arrows to the axis | 45 degrees | 45 degrees, all the way round |
| Twist of the free end | 1.16 degrees | 0.1011 mm at r = 5 mm, which is 1.16 degrees |
| von Mises (not asked for; students misread it as the shear) | 8.82 MPa | 8.93 MPa |
| P-3, chalk fracture torque, d = 9.5 mm, tau_ult = 2 MPa | 0.34 N·m | measured diameter varies 9.3 to 9.8 mm; accept 0.31 to 0.37 N·m |

Reference run and solved archives: sibling repository a private course repository, `outputs/torsion-001/wb_mech_result.txt`, `ansys/workbench/torsion_chalk_gui.wbpz` and `torsion_chalk_wb.wbpz`.

## Grading guide (10 pts; accuracy against this table, not completion)

| Item | Pts | Full marks | Typical deductions |
|---|---:|---|---|
| Stage A | 4 | 10 × 80 mm bar; P-1 = 5.09 MPa worked with units shown; FEA within 3 % of it; the unit system Mechanical was in named in the sheet's Table 6-0 | −2 if the FEA value is off by a factor of 1000 and not diagnosed in A-1 (the moment typed as 1 on a mm-kg-N system); −1 for P-1 with no units; −1 for no unit system named |
| Stage B: plot and paragraph | 3 | Vector plot zoomed with only the maximum principal arrows shown; paragraph says pure shear is tension at 45 degrees, chalk is tension-governed so it opens perpendicular to the arrows, a constant angle wrapping a cylinder is a helix, a ductile bar yields in shear on the cross-section | −1 for an unzoomed three-color plot; −1 if the paragraph says the model "simulates the crack"; −1 if the ductile case is missing |
| Stage B: hand values | 3 | P-2 (plus and minus tau at plus and minus 45 degrees) and P-3 (about 0.34 N·m for d = 9.5 mm) worked; T_ult in Table 6-1; A-2 says stress is independent of E and the twist is not. No bench chalk-breaking in this lab (the class already did the demo), so there is no measured diameter to record | −1 per missing item |

The exit question carries no points; an absent or bad-faith answer holds the submission at incomplete. A good answer: the agreement proves the model solves the torsion idealisation correctly (verification); it proves nothing about the chalk's strength or flaws (no validation); one measurement wanted is the actual fracture torque of a few sticks, or the scatter in tau_ult.

## Exit question, model answer

Verification, not validation: the model and the hand equation solve the same idealisation, so agreement was expected and says the build is right. It does not say chalk fails at 2 MPa, or that a real stick has the flaw population and the section this bar has. Before trusting 0.34 N·m: break several sticks on a torque wrench or a known lever arm and read the spread.
