# The thick-walled cylinder (about 15 min)

Work in pairs at adjacent stations, and swap driver and navigator for the press fit. What to do and why is on the [Lab 11 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-11/lab-11.html); this page has the clicks.

1. Start **Workbench** and double-click **Static Structural** in the Toolbox.
2. Right-click the **Geometry** cell, choose **Properties**, and under **Advanced Geometry Options** set **Analysis Type** to **2D**. Do this before attaching any geometry: the setting cannot be changed afterwards.
3. Right-click **Geometry → Import Geometry → Browse** and open [`lab11-cylinder-axisym.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab11-cylinder-axisym.step) from `labs/geometry/` in your course repository. It is a 30 by 50 mm rectangle from X = 50 to 80 mm and Y = 0 to 50 mm; the Y axis is the axis of revolution.
4. Double-click **Model** to open Mechanical. Set **Units → Metric (mm, kg, N, s, mV, mA)**. Click **Geometry** in the tree and set **2D Behavior** to **Axisymmetric**. The default, Plane Stress, solves without complaint and gives the wrong stresses. The body is Structural Steel by default ($E = 200$ GPa, $\nu = 0.3$).
5. Right-click **Static Structural → Insert → Pressure**, pick the **bore edge** (X = 50 mm), **Apply**, and type `40` MPa.
6. Right-click **Static Structural → Insert → Frictionless Support**, pick the two **flat end edges** (Y = 0 and Y = 50 mm; hold Ctrl for the second), and **Apply**.
7. Select **Mesh**: set **Element Order** to **Quadratic** and **Element Size** to `1` mm, then right-click **Mesh → Generate Mesh**.
8. Right-click **Model → Insert → Construction Geometry**, then right-click **Construction Geometry → Insert → Path**. Set the start point to X = 50, Y = 25 and the end point to X = 80, Y = 25: a line across the wall at mid-length.
9. Right-click **Solution → Insert → Stress → Normal Stress** twice. Set **Orientation** to **Z Axis** on the first (hoop) and **X Axis** on the second (radial), and on both set **Scoping Method** to **Path** and pick the path. **Solve**. The graph and the table under each result run from the bore to the outside.
10. On the **Project** tab, **File → Save As** into a folder you can find again, before you start the press fit.
