# Stage A: model Wednesday's demo (0-15 min, 3 pts)

Work at a lab workstation, with somewhere to write the numbers down as you take them.

Work in **pairs at adjacent stations**. One station drives, the other keeps the data table and cross-checks each number before it is written down. Swap roles between the stages.

In class on Wed Nov 18 a bolt was tightened on the instrumented joint and a load cell showed what the torque wrench had actually done, T = K·F_i·d turned into a number on a display. Stage A is that joint, rebuilt in Ansys, and it is the same preload feature stage B runs its whole sweep on, learned first on the case where the answer is a single number you already computed.

1. Import [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step) into a Static Structural system (three bodies: two plates and the bolt). Set the plate-to-plate pair to **Frictional, μ = 0.2** and both head/nut-to-plate pairs to **Bonded**. Check Ansys found exactly three pairs; auto-detection defaults everything to Bonded, and a bonded plate-to-plate pair cannot separate.
2. Apply a **Bolt Pretension** of the P-6 preload to the shank, as the only load, in a single step. No external load at all. Solve.

   Stage B uses a different preload, 26.1 kN, and that is deliberate rather than a typo: stage A models the joint as it was tightened in class, and stage B models it as a designer would specify it. Keep the two runs in separate systems so you do not have to remember which is which.
3. Record in Table 6-0: the Bolt Pretension **Working Load** (this should return what you put in, so it is a check on you rather than on the model), the **total normal contact force** on the plate-to-plate interface, and the outer diameter of the contact-pressure patch on that interface.
4. **Reconcile with the demo:** two sentences in your writeup. The bolt is pulling and the plates are pushing back, so how close is the interface contact force to the preload, and what law of physics says it has to be? Then: the load cell in class read the clamping force, not the bolt tension, so which of your two numbers is the one it was reading? (Hand check, from P-6: F_i = 22.5 kN and σ_i = 388 MPa, which is 64.6% of the 600 MPa proof strength, a little under the 0.75 F_p that Shigley Eq. (8-31) recommends for a reusable joint. The contact force should come back at 22.5 kN too.)
