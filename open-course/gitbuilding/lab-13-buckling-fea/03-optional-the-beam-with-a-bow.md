# Optional: the beam with a bow (not graded)

A real column is never perfectly straight. This run loads the same beam with a
2 mm bow at mid-length and watches the bow grow; the
[Lab 13 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-13/lab-13.html) says why it matters.

18. In Workbench add a new **Static Structural** system, import [`lab13-ibeam-bowed.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-bowed.step) (also in `labs/geometry/` of your repository), and open **Model**. Units in millimeters, **Element Size** `4` mm.
19. Pin both ends with the same two **Remote Displacements** as steps 5 and 7. Check that each one's **X Coordinate**, **Y Coordinate** and **Z Coordinate** read the center of its end face, (0, 0, 1000) and (0, 0, 0) mm: a pin placed off the beam's axis loads it off center.
20. **Force** on the face at Z = 1000 mm: **Z Component** `-5000` N. The load rises from zero to 5000 N over the step, so each substep is a larger load; 5000 N stops just short of the eigenvalue load, where the solver slows to a crawl.
21. **Analysis Settings**: **Large Deflection** **On**, then **Define By → Substeps** with **Initial**, **Minimum** and **Maximum Substeps** `20`, `20` and `1000`. With Large Deflection off the run still finishes, but the deflection only grows in proportion to the load, a straight line on the graph.
22. **Solution → Insert → Deformation → Directional**, **Orientation** **X Axis**, then **Solve** (a few minutes).
23. Select the Directional Deformation: the **Graph** and **Tabular Data** give the largest X deflection at every substep, measured from the bowed shape. The load at a substep is its time multiplied by 5000 N. Find the load at which the added deflection reaches 10 mm, and compare it with your eigenvalue load.
