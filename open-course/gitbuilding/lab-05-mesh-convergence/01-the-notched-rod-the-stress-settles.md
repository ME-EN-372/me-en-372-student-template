# The notched rod: the stress settles (0-20 min)

Work at a lab workstation, with somewhere to write the numbers down as you take them.

Work in pairs. [The video](https://www.youtube.com/watch?v=tsPnQYCChC4) (19 min) is the walkthrough, and these steps follow it; watch it before the session (required). Its last five minutes, after the tee's convergence history, are optional viewing.

1. Workbench, **Static Structural**. Right-click **Geometry → Import Geometry → Browse** and open [`lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step). Open **Model**, set the units to millimeters, and **Generate Mesh** at the default settings. It is coarse on purpose.
2. **Fixed Support** on one end face. **Force** on the other end face: 10 000 N of tension, along the rod's axis, away from the rod.
3. **Solution → Insert → Stress → Normal Stress**, oriented along the rod's axis. In its **Geometry** field, change *All Bodies* to the **groove face only** and **Apply**. **Solve**. The default mesh reads well below the true peak; do not trust it yet.
4. Right-click the Normal Stress → **Insert → Convergence**. Keep **Type = Maximum**, and set **Allowable Change = 2%**. On the **Solution** object set **Max Refinement Loops = 5**. **Solve**; Ansys now refines and re-solves on its own. This can take a few minutes.
5. Open the **Convergence** object. **Screenshot 1** (required): the Convergence History chart and the table under it. Then click the Normal Stress. **Screenshot 2** (required): the stress contour at the groove, whole rod in frame, legend readable.
6. Compute $K_t$ = converged peak / 31.8 MPa, and compare it with the chart's 2.2. The video's run gives 73.8 MPa and $K_t$ = 2.32.
