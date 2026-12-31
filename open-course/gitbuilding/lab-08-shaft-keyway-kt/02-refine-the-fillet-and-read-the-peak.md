# Refine the fillet and read the peak (20-45 min)

*(Swap driver.)*

7. **Scope the result to the fillet.** Select **Maximum Shear Stress**, click its **Geometry** field, pick the four faces of the fillets where the keyseat's floor meets its walls (rotate and zoom until you can see them, and hold Ctrl to add each face), and **Apply**. The legend now reports those faces only. The supports, the loaded face and the step's sharp inside corner are out of the number.
8. **Refine the fillet faces.** Right-click **Mesh → Insert → Sizing**, pick the same four faces, **Apply**, and set **Element Size** to `0.30` mm. **Generate Mesh** and **Solve**. Write down the element count, the scoped maximum and where it sits.
9. Set the sizing to `0.20` mm, solve and write the same three things down; then `0.133` mm. Each size is the last one divided by 1.5. Leave the step's corner alone: it is sharp, so its value climbs every time its elements shrink.
10. **Read $K_{ts}$.** Divide each scoped maximum by your hand value of the nominal shear stress (the 25 mm section, keyseat ignored), and work out the percent change from one size to the next.
11. **Figure 1.** With the scoped result on screen, zoom until the colors on the fillet are readable, put a **Probe** on the peak (or show the **Max** label from the **Result** tab), and take a screenshot of the part and its legend.
12. Back in Workbench, on the **Project** tab, **File → Save As** into a folder you can find again (your network home directory, or Downloads), with a name like `Lab_8_keyseat_<netid>`. Then **File → Archive**, tick every box in the dialog, and save: that makes one `.wbpz` file that holds the geometry, mesh and results.
