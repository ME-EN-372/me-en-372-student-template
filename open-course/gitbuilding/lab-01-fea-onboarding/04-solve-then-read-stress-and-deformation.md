# Solve, then read stress and deformation (30-43 min)

14. Results: right-click **Solution** in the tree, then **Insert → Stress → Equivalent (von Mises)**. Right-click **Solution** again, then **Insert → Deformation → Total**.
15. Click **Solve**. It should finish in seconds. If it is still running after a minute, or a red error marker appears in the tree, stop and get a teaching assistant (TA): something in the setup is wrong, and waiting will not fix it.
16. Fill in the three graded rows of Table 6-1, which is on the tutorial's data page and goes into the Canvas lab writeup submission before you leave. Its three graded rows are the probe points **1**, **2**, **3** on the §3 drawing:

    | Quantity | Units |
    |---|---|
    | Von Mises stress at probe point 1 (hole edge, at the **flank** where it meets the top face, 90 degrees around from the support side, region B on the drawing) | MPa |
    | Von Mises stress at probe point 2 (top face, on the centerline, 75 mm from the support) | MPa |
    | Total deformation at probe point 3 (center of the loaded end face) | mm |

    For the two stress rows, open the von Mises result, use **Probe**, and click the drawn point; for the deflection row, probe the Total Deformation result at point 3. Do not copy the legend maximum into a graded row.
17. Fill the two diagnostic rows. Read the **Max** annotation on the von Mises plot and record the value and the region letter it sits in. Then click **Total Deformation** in the tree and press the **Play** button on the animation bar under the graph. The part flexes on screen; the number next to the deformed shape is a display scale factor, not a real movement. Record that factor. The real part moves fractions of a millimeter.
18. *(Optional, if your pair finishes early.)* **Refine and watch.** Click **Mesh**, set **Element Size** to half its current value, **Generate Mesh**, and **Solve** again. Watch three numbers: the global maximum, the probe at point 1, and the tip deflection. Two of them barely move; one climbs. Record what the global maximum did in the optional row of Table 6-1.
