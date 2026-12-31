# Stage A: model Wednesday's demo (0-12 min, 3 pts)

Work at a lab workstation, with somewhere to write the numbers down as you take them.

In class on Wed Oct 21 two paper clips were flexed to failure, one plain and one nicked first, and the nicked one went in a small fraction of the cycles. L21 gave you the machinery for that (notch sensitivity q, and Kf = 1 + q(Kt − 1)); stage A gives you the stress that machinery multiplies. You model both bars, plain and notched, and read the peak in each.

1. New Static Structural system, **2D**, plane stress. Sketch a **100 × 12 mm** rectangle, make it a surface body, thickness **2 mm**, structural steel.
2. **Plain bar:** u_x = 0 on the whole left end edge, u_y = 0 at the midpoint vertex of that edge, **1200 N in +x** on the right end edge. Solve with quadratic elements. Insert **Normal Stress (X axis)** and read the value away from both ends. Record it in Table 6-0.

   This one is a check on you, not on the mesh: a plain bar in uniform tension has no concentration anywhere, so the model has to return the P-6 gross nominal stress almost exactly. If it does not, something in your loads or supports is wrong and stage B would have inherited it.
3. **Notched bar:** edit the same sketch, cut **two semicircular notches of radius 1.5 mm**, one from each long edge, facing each other at mid-length. Regenerate, add local sizing on the two notch arcs (~0.2 mm), re-solve, and record the peak σ_x at the notch root, scoped to the notch edges rather than read off the legend.
4. Compute the measured ratio **Kt,finite element analysis (FEA) = σ_max / σ_net,nom** using your P-6 net-section nominal, and the **peak-to-plain ratio** σ_max / 50 MPa. Record both in Table 6-0.
5. **Reconcile with the demo:** two sentences in your writeup. The two clips carried the same load; by what factor did the notch raise the local stress, and how does that compare to the factor by which it cut the life? Name which of the two factors is larger and say why that is what fatigue does. (Hand check, from P-6: 50.0 MPa gross, 66.7 MPa net; the chart Kt is the one you sourced, and your Kt,FEA should land near it.)
