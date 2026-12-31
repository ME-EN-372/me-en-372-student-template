# Build the bracket model (18-30 min, in pairs)

8. In Workbench, find **Static Structural** in the Toolbox panel on the left and double-click it. A system block appears on the Project Schematic. (Engineering Data already defaults to structural steel, the material in the handout, so there is nothing to change there.)
9. In that block, right-click **Geometry → Import Geometry → Browse**, and pick the STEP file you downloaded in step 5.
10. Double-click **Model** in the same block. **Mechanical** opens in its own window; it takes a few seconds.
11. Click **Mesh** in the outline tree on the left, then **Generate Mesh** on the ribbon. The part fills with elements.
12. Fixed support: click **Static Structural** in the tree, then **Supports → Fixed Support** on the ribbon. Click the 40 mm × 6 mm end **face** nearer the hole (region A on the figure) so it highlights, then in the details panel at the bottom left click **Geometry → Apply**. The whole face, not one of its edges: fixing a single edge concentrates the entire reaction onto a line and invents a stress that has nothing to do with the bracket.
13. Load: with **Static Structural** still selected, choose **Loads → Force** on the ribbon. Click the end **face** at the far end (region D), click **Geometry → Apply**, then set **Define By: Components** and enter **−100 N** in the component perpendicular to the plate's large flat face (check the axis triad in the corner; the force arrow on the model should point down, out of the plate's plane). Components rather than a magnitude, so the direction is explicit.
