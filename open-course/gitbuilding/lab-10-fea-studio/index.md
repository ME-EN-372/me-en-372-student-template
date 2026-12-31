# Lab 10: Finite element studio, build your component's model

The purpose, the decision you make, the checkpoint file and the deliverable,
with its points, are in the <a href="/weeks/week-10/lab-10.html">Lab 10 handout</a>.
This page has the clicks: your prediction, the geometry out of Onshape, the
model in Ansys Workbench, the meshes, the commit and the submission.

## Commit your prediction (each student, first five minutes)

1. Take a screenshot of the Lab 7 model in Onshape, or a photograph of the
   part, and mark the spot where you expect the largest stress (any image
   editor, or a pen on a printout, photographed).
2. In your own course repository on GitHub, **Add file**, then **Create new
   file**. Name it `labs/lab-10/prediction.md` and write the band and the
   reason. **Commit changes**, then **Commit directly to the main branch**.
3. Open the `labs/lab-10` folder, **Add file**, then **Upload files**, drag the
   marked image in, and **Commit changes**.

## Export the geometry from Onshape (one member)

1. In the team's Onshape document, right-click the Part Studio's tab at the
   bottom of the window, then **Export**.
2. Set **Format** to **STEP**, a neutral three-dimensional model format that
   Ansys reads, and click **Export**. The file downloads.

## Build the model

1. In Workbench, drag **Static Structural** from the **Toolbox** onto the
   **Project Schematic**. Right-click **Geometry**, then **Import Geometry**,
   then **Browse**, and open the STEP file.
2. To remove a feature the scope removes, right-click **Geometry**, then
   **Edit Geometry in SpaceClaim** (**Edit Geometry in Discovery** on versions
   where Discovery is the default). Select the feature's faces and press
   **Delete**; the gap closes. Close the editor when done.
3. For a material other than structural steel, double-click **Engineering
   Data**, click the empty row at the bottom of the **Outline** table and type
   a name. From the **Toolbox**, drag **Linear Elastic**, then **Isotropic
   Elasticity**, onto it, and **Strength**, then **Tensile Yield Strength**.
   In the **Properties** table, pick the unit in each value's **Unit** cell
   first (it starts in pascals), type the values from the scope, then
   **Return to Project**.
4. Double-click **Model**. On the **Home** tab, set **Units** to
   **Metric (mm, kg, N, s, mV, mA)** first. Expand **Geometry**, click the part, and under **Details**, **Material**,
   set **Assignment** to your material.
5. Supports: right-click **Static Structural**, then **Insert**, then
   **Fixed Support**, or **Cylindrical Support** for a shaft in a bushing.
   On a cylindrical support set **Radial** to **Fixed**, and leave **Axial**
   or **Tangential** **Free** only where another support holds the part in
   that direction; a part free to slide or spin stops the solve. Switch to
   face selection (Ctrl+F), click the faces, and **Apply**.
6. Load: right-click **Static Structural**, then **Insert**, then **Force**.
   Select the loaded faces, **Apply**, set **Define By** to **Components**, and
   type the components in newtons. For a load whose line of action is off the
   part, use **Remote Force** instead, type its location, and leave
   **Behavior** on **Deformable**.
7. Right-click **Mesh**, then **Generate Mesh**. Click **Mesh**: the element
   and node counts are under **Details**, **Statistics**, and the size the
   default mesh used is under **Details**, **Element Size**, as **Default**
   with its value in brackets.
8. Right-click **Solution**, then **Insert**: **Deformation**, then **Total**;
   **Stress**, then **Equivalent (von-Mises)**; and **Probe**, then **Force
   Reaction**, with **Boundary Condition** set to your support. Add one Force
   Reaction for each support. **Solve**.
9. The three checks: click **Total Deformation** and press the play button in
   the **Graph** pane to animate it; compare the **Force Reaction** totals with
   the applied load; read the largest displacement against the part's size.

## Read the quantity and refine

1. To read a stress over one region, right-click **Solution**, then **Insert**,
   then **Stress**, then the stress you compare (**Normal**, with its
   **Orientation**, or **Equivalent (von-Mises)**). In **Geometry**, select the
   region's faces and **Apply**. The value is under **Details**, **Results**.
   For a normal stress along a direction that is not X, Y or Z, first
   right-click **Coordinate Systems**, then **Insert**, then **Coordinate
   System**, line its axis up with the direction, and pick it in the result's
   **Coordinate System**.
2. To read along a line, right-click **Model**, then **Insert**, then
   **Construction Geometry**; right-click it, **Insert**, then **Path**, and
   type the start and end points. Set a stress result's **Scoping Method** to
   **Path**.
3. Refine: right-click **Mesh**, then **Insert**, then **Sizing**. Select the
   body (everywhere) or the faces where you read (local), **Apply**, and set
   **Element Size** to half the size before. **Solve** again, and write the
   element size, the element count from **Statistics** and the quantity in the
   checkpoint file. Repeat at least once more.

## Save, commit and submit

1. On the Workbench **Project** tab, **File**, then **Save As** into a folder
   the team can reach, then **File**, then **Archive**, ticking every box. The
   `.wbpz` file holds the geometry, mesh and results. Upload it to
   `labs/lab-10/` in the team repository with **Add file**, then **Upload
   files**, if it is under the 25 MB GitHub accepts that way; otherwise keep it
   in storage the whole team shares.
2. In the team repository, **Add file**, then **Create new file**. Name it
   `labs/lab-10/checkpoint.md`, paste the tables from the handout, fill them in,
   and **Commit changes**.
3. Under your prediction in `labs/lab-10/prediction.md` in your own
   repository, click the pencil icon (**Edit this file**), add your sentences
   on how it turned out, and **Commit changes**.
4. Open the team's `labs/lab-10/checkpoint.md`, copy its address from the
   browser bar, and paste it on the Lab 10 submission (in Fall 2026, on
   Canvas). **Submit**.
