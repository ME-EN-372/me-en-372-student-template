# Both ends pinned (0-20 min)

Work in pairs at adjacent stations, and swap driver and navigator for the
fixed-free case. The times in brackets are where each step is in the
[walkthrough video](https://www.youtube.com/watch?v=b6orsvT_oVQ).

1. Find `lab13-ibeam-straight.step` in `labs/geometry/` of your course repository (it is also in the [course template](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab13-ibeam-straight.step)) and start **Workbench**. (0:06)
2. In the Toolbox double-click **Static Structural**, then drag **Eigenvalue Buckling** onto the Static Structural system's **Solution** cell, so the buckling run starts from the static one and both share the model. (0:28)
3. Right-click **Geometry → Import Geometry → Browse**, pick the STEP file, and double-click **Model** to open Mechanical. (0:38)
4. **Units → Metric (mm, kg, N, s, mV, mA)**. Select **Mesh** and set **Element Size** to `4` mm. The load multipliers depend on the mesh; the handout's decision tests it. (1:03)
5. Right-click **Static Structural → Insert → Remote Displacement**, pick the end face at Z = 1000 mm, and **Apply**. Set **X Component** and **Y Component** to `0` and leave **Z Component** and the three rotations **Free**: this end can rotate like a pin and slide along the beam. (1:31)
6. Insert a **Force** on the same face: **Define By → Components**, **Z Component** `-1` N, which pushes on the beam. A force of +1 N pulls, and the multipliers come out negative. (1:52)
7. Insert a second **Remote Displacement** on the other end face, at Z = 0: **X**, **Y** and **Z Component** `0`, and **Rotation Z** `0`, the other two rotations **Free**. This end is a pin that can neither slide nor spin, so the beam has no rigid-body motion left. Holding Z at both ends instead would stop the beam from shortening, and the force would never compress it. (2:18, 3:08)
8. Under **Eigenvalue Buckling**, select **Analysis Settings** and set **Max Modes to Find** to `20`. (2:40)
9. Right-click the Eigenvalue Buckling **Solution → Insert → Deformation → Total**, then **Solve**. (2:52)
10. Select **Solution** under Eigenvalue Buckling. The **Tabular Data** lists a **Load Multiplier** for every mode; with a 1 N force each one is a buckling load in newtons. Mode 1 is about 5280 N in the video. (3:40)
11. To see a mode shape, click its bar in the **Graph**, then right-click and choose **Retrieve This Result**. Look at modes 1, 2 and 3, and note for each which way it moves, X or Y, and how many half-waves it has. (4:03)
12. Capture the mode 1 shape with the legend and the load multiplier readable (Figure 1 of your report), and the Tabular Data (half of Figure 2). (4:37, 4:59)
