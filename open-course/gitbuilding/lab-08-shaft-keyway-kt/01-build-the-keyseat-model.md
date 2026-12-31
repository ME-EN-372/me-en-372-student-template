# Build the keyseat model and solve it once (0-20 min)

Work in pairs at adjacent stations; swap driver and navigator when you start refining the fillet.

1. Start **Workbench**; in the Toolbox double-click **Static Structural**. Right-click **Geometry → Import Geometry → Browse** and open the start file, [`lab08-keyseat-shaft.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab08-keyseat-shaft.step).
2. Leave **Structural Steel** as the material. Double-click **Model** to open Mechanical, and **set the unit system to millimeters first** (the **Units** menu, **Metric (mm, kg, N, s, mV, mA)**), because every number below is typed in millimeters and newton-millimeters.
3. Select **Static Structural**, right-click **Insert → Fixed Support**, pick the flat end face of the 32 mm section, and **Apply**. The stresses on and next to this face are set by the support, not by the keyseat, so never read them as results.
4. Right-click **Static Structural → Insert → Moment**, pick the flat end face of the 25 mm section, and **Apply**. Set **Define By = Components** and type `60000` N·mm into the component along the shaft's axis (Z for this start file; check the triad in the corner of the graphics window). Set **Behavior = Deformable**: a rigid face is welded flat, and a pair of point forces makes local spikes. Neither changes the keyseat, which is far away, but both put a large number in the plot that means nothing.
5. Select **Mesh**, set **Element Order = Quadratic** and **Element Size** to `3` mm, then right-click **Mesh → Generate Mesh**. The element count is under **Statistics** in the mesh details.
6. Right-click **Solution → Insert → Stress → Maximum Shear**, and **Solve**. Read the maximum and find where it is. On this mesh it may not be at the keyseat's fillet at all; the next page makes sure the number you keep is.
