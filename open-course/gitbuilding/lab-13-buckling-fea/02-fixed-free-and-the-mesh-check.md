# One end fixed and one free, and the mesh check (20-40 min)

*(Swap driver.)*

13. Right-click each **Remote Displacement → Suppress**. Insert a **Fixed Support** on the end face at Z = 0, the end opposite the Force. The loaded end is now free to move sideways and to rotate. (5:13)
14. **Solve**, select **Solution** under Eigenvalue Buckling, and read the **Tabular Data** again. Mode 1 should be about a quarter of the pinned value. Capture the table (the other half of Figure 2). (6:16)
15. Look at a few more mode shapes, as the video does: not every mode moves the same way. (7:01)
16. The mesh check for the handout's decision: select **Mesh**, change **Element Size** (for example to `2` mm or `8` mm), right-click **Mesh → Generate Mesh**, and **Solve**. Record mode 1, then do the same for the pinned case (unsuppress the two Remote Displacements and suppress the Fixed Support). Set the size back to `4` mm if you want your figures from the first mesh.
17. Back in Workbench, on the **Project** tab, **File → Save As** into a folder you can find again, with a name like `Lab_13_buckling_<netid>`. Then **File → Archive**, tick every box in the dialog, and save: one `.wbpz` file that holds the geometry and the results.
