# Stage B: the 45 degree direction (15-45 min)

*(Swap driver.)*

10. Click **Maximum Principal Stress**: about **5.19 MPa**, equal to the shear to within a percent, largest around the outer surface. Where there is shear stress there is principal stress of the same size, at 45 degrees, as shown in Mohr's circle.
11. **Vector Principal Stress** is difficult to read by default. On the **Result** ribbon tab, in the **Vectors** group, toggle off **Y Axis** and **Z Axis** so only the maximum principal (red, tension) arrows remain, then **zoom in** on the surface. Every red arrow now sits at **45 degrees to the axis**, all the way round. The bar is in tension along those arrows, and a brittle material opens perpendicular to the tension, so the crack runs along the 45 degree helix the arrows trace. **This is the screenshot your report needs.** Zoom in until the arrows are plainly visible, and capture only the part with its arrows on it.
12. For the twist, right-click **Solution → Insert → Deformation → Total** and **Solve** again. The moment end moves about 0.10 mm at the surface, a twist of about 1.16 degrees over 80 mm; on **Auto Scale** you can see the bar wind up and swell slightly (Poisson's ratio), then set it back to **True Scale**.
13. Back in Workbench, on the **Project** tab, **File → Save As** into a folder you can find again (your network home directory, or Downloads), with a name like `Lab_2_chalk_<netid>`. Then **File → Archive**, tick every box in the dialog, and save: that makes one `.wbpz` file that holds the geometry and the results.
