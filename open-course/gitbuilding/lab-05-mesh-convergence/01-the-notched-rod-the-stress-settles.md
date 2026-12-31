# The notched rod: the stress settles (0-20 min)

Work in pairs at a lab workstation. These steps follow the [walkthrough video](https://www.youtube.com/watch?v=cFa10VvEJyw).

1. Workbench, **Static Structural**. Right-click **Geometry → Import Geometry → Browse** and open [`lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step). Open **Model**, set the units to millimeters, and **Generate Mesh** at the default settings. It is coarse on purpose.
2. **Fixed Support** on one end face. **Force** on the other end face: 10 000 N of tension, along the rod's axis, away from the rod.
3. **Solution → Insert → Stress → Normal Stress**, oriented along the rod's axis. In its **Geometry** field, change *All Bodies* to the **groove face only** and **Apply**. **Solve**. The default mesh reads well below the settled peak.
4. Right-click the Normal Stress → **Insert → Convergence**. Keep **Type = Maximum**, and set **Allowable Change = 2%**. On the **Solution** object set **Max Refinement Loops = 5**. **Solve**; Ansys now refines and re-solves on its own. This can take a few minutes. If you tighten the criterion (the handout's decision), raise **Max Refinement Loops** as well.
5. Open the **Convergence** object. **Screenshot 1:** the Convergence History chart and the table under it. Then click the Normal Stress. **Screenshot 2:** the stress contour at the groove, the whole rod in frame, the legend readable.
6. Divide the settled peak by your $\sigma_0$ from the handout to get $K_t$, and compare it with your chart reading.
