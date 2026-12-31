# The perpendicular beams: the stress never settles (20-35 min)

7. In Workbench add a second **Static Structural** and import [`lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step). Units to millimeters, default mesh.
8. **Fixed Support** on the bottom face of the upright. **Force** on the free end face of the arm: **Define By = Components**, 1 000 N in the X component (either sign). X runs along the arm, so the force has to turn the corner into the upright.
9. **Solution → Insert → Stress → Equivalent (von-Mises)**. Switch to edge selection (Ctrl+E), pick the **edge along the sharp inside corner**, where the underside of the arm meets the upright, and **Apply**. Right-click it → **Insert → Convergence**, **Allowable Change = 2%**, **Max Refinement Loops = 4**. **Solve**.
10. The peak climbs at every loop and never meets 2%. That is the result, not a failed solve. **Screenshot 3:** the Convergence History chart and table.
11. **File → Save As** your project to your own storage, then **File → Archive** it.
