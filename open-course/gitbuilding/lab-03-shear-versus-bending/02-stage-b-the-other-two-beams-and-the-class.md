# The other two beams, and the class (about 25 min)

*(Swap who drives.)*

13. Back in Workbench, right-click the title bar of the **Static Structural** system and choose **Duplicate**. On the copy, right-click **Geometry**, **Replace Geometry**, **Browse**, and pick your **middle** beam file. Open **Model**. The support and the force usually stay on their faces; if either shows a question mark, click it, pick the end face again, and **Apply**. Check that the force is still `-100` N in Y.
14. Move the two paths to the new length: click each **Path** under **Construction Geometry** and change its X coordinates (half the new length for the path through the depth; the new length for the end of the top-face path). Generate the mesh and **Solve**.
15. Read the two numbers for the workbook as in steps 8 to 12, and look where the Maximum of each stress sits now.
16. Duplicate once more for your **shortest** beam and repeat. On a beam this short there is little or no length away from both ends: the loaded face and the fixed face are a few elements apart. Record its numbers anyway; the shortest rows are part of what the class plot shows.
17. Open the workbook's charts. Rows from the whole section fill in as people finish. One chart plots both stresses against beam length on log axes; the other plots their ratio against the depth-to-length ratio $h/l$. Your decision on when shear can be left out is read against them.
