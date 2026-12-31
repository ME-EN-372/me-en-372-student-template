# Build the joint and apply the preload (0-15 min)

Work in pairs at adjacent stations: one drives, the other checks each number
before it is written down. Swap at the next page. The
[walkthrough video](https://youtu.be/JA4tHRAp6wg) (4 min) shows steps 1, 4, 6
and 9 on this model with a 10 kN preload and a fixed support; this lab uses
26 100 N and no fixed support.

1. Start **Workbench** and add a **Static Structural** system. Right-click
   **Geometry → Import Geometry → Browse** and pick `lab12-bolted-joint.step`
   from `labs/geometry/` in your course repository (video 0:33). Double-click
   **Model** to open Mechanical. Three bodies come in: two plates and the bolt.
2. **Units → Metric (mm, kg, N, s, mV, mA)**, so every number below is typed in
   millimeters and newtons.
3. Expand **Connections → Contacts**. Ansys finds three contact pairs and makes
   them all **Bonded**; check that there are exactly three. Click the
   plate-to-plate pair and set **Type = Frictional** and **Friction Coefficient
   = 0.2**. Leave the head-to-plate and nut-to-plate pairs **Bonded**.
4. Select **Mesh**, set **Resolution** to 5 under **Sizing**, and right-click
   **Mesh → Generate Mesh** (video 1:24).
5. Select **Analysis Settings** and set **Weak Springs = On** (under **Solver
   Controls**). Leave **Number of Steps = 1** for now. Do not insert a Fixed
   Support.
6. Select the two plates, right-click, and **Hide Body**, so only the bolt shows
   (video 0:59). Right-click **Static Structural → Insert → Bolt Pretension**,
   pick the shank's cylindrical face, and **Apply**. Set **Define By = Load** and
   **Preload** to your $F_i$ from H-1, in newtons (**Preload = 26100** N with
   the handout's $S_p$). Right-click in the graphics window and **Show All
   Bodies**.
7. Right-click **Solution → Insert → Probe → Force Reaction**. Set **Location
   Method = Contact Region** and pick the plate-to-plate pair. Then right-click
   **Solution → Insert → Stress → Equivalent (von-Mises)**, and **Solve**.
8. Click the **Force Reaction**: its total is the contact force between the
   plates, and it should equal the preload you typed in step 6. (The Bolt Pretension
   probe of the next page can read a Working Load of 0 N in load step 1, the
   load step that defines the pretension, so this contact force is the check.)
9. Click **Equivalent Stress**, click an axis on the triad so the view lines up
   with the bolt, and insert a **Section Plane** through the middle of the bolt
   (video 2:21). Use **Probe** on the result toolbar to read the stress in the
   middle of the shank, halfway between the head and the nut, well away from
   the corners under the head and the nut.
