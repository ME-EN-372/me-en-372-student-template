# Pull the plates apart in steps

*(Swap driver.)*

10. Select **Analysis Settings** and set **Number of Steps = 7**. Click the
    **Bolt Pretension** and, in its tabular data, set **Define By = Lock** for
    load steps 2 to 7. Load step 1 stays at Load, 26 100 N.
11. Hide the bolt (select it, right-click, **Hide Body**), so the faces under
    the head and the nut can be picked. Each plate's outer face is three faces:
    the 11 to 16 mm annulus under the head or nut (106.0 mm²), the 16 to 30 mm
    ring around it (505.8 mm²), and the rest of the plate (5293.1 mm²).
12. Right-click **Static Structural → Insert → Force**. Pick the annulus on the
    top plate's outer face and **Apply**. Set **Define By = Components** and
    type the Z component in the tabular data: 0 in load step 1, then 2000, 4000,
    6000, 8000, 10 000 and 12 000 N in load steps 2 to 7, pointing away from the
    joint (check the triad: the bolt's axis is Z, and the head is at +Z).
13. Insert a second **Force** on the annulus of the bottom plate's outer face,
    with the same numbers in the opposite direction. The two forces pull the
    plates apart and cancel each other, so the model needs no support.
14. Right-click **Solution → Insert → Probe → Bolt Pretension** and pick the
    Bolt Pretension. Right-click **Solution → Insert → Contact Tool → Contact
    Tool**, scope it to the plate-to-plate pair, then right-click the Contact
    Tool and **Insert → Pressure** and **Insert → Status**. **Solve**; the seven
    steps run in one pass.
15. Click the **Bolt Pretension** probe. Its tabular data lists the **Working
    Load** at the end of each step: that is the bolt's force $F_b$ at each
    external load. (Its **Adjustment** is a length in mm, not a force.)
16. Click **Pressure** under the Contact Tool, set **Display Time = 1**, and
    compare the edge of the pressure patch with the 16 mm and 30 mm circles drawn
    on the interface. Then set **Display Time = 7** and look again. Click
    **Status** at load step 7: the interface near the bolt should still be closed.
17. For the second load face, go back to the **Project** tab, right-click the
    **Static Structural** system and **Duplicate** it. In the copy, change both
    Forces' **Geometry** to the face you chose (the ring, or all three faces of
    each outer face), keep the same tabular data, and **Solve**.
18. Back on the **Project** tab, **File → Save As** into a folder you can find
    again, then **File → Archive**, tick every box, and save the `.wbpz`.
19. In your course repository, open `labs/lab-12/`, **Add file → Upload files**,
    pick the `.wbpz`, and **Commit changes**. The report goes in the same folder
    when it is written. If the folder's README asks for the Fall 2026
    screenshot, the report replaces it.
