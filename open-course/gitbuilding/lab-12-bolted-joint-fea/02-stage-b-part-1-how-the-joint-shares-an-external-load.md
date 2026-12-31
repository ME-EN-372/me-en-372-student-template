# Stage B, part 1: how the joint shares an external load (15-43 min)

**Setup and preload-only solve (17-24 min).** The contact setup is the one you built in stage A, so this block is about the seven load steps.

1. Import [`labs/geometry/lab12-bolted-joint.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab12-bolted-joint.step) into a Static Structural system (three bodies: two plates and the bolt). In **Connections**, set the plate-to-plate pair to **Frictional, μ = 0.2** and both head/nut-to-plate pairs to **Bonded**. Ansys auto-detects these three pairs; your job is to check it found exactly three and to fix the types, because auto-detection defaults everything to Bonded. A bonded plate-to-plate pair cannot separate, which would silently delete the effect this lab exists to measure.
2. In Analysis Settings set **Number of Steps = 7**. Step 1: apply a **Bolt Pretension** of 26 100 N to the shank. Steps 2 to 7: set the pretension to **Lock** and step the pressure on the two bearing annuli (Ø11 → Ø16, one around the head and one around the nut, pulling outward) so the total separating load is P = 2, 4, 6, 8, 10, 12 kN. Each annulus is 106 mm², so P = 2 kN is 18.9 MPa. A big pressure on a small ring, which is the point. Switch **Weak Springs = On**; with both rings loaded the model is self-equilibrated and needs no fixed support. Locking the pretension after step 1 is what makes the bolt carry only its share. Leave it on Load and the bolt force will not change at all.
3. Solve **Step 1 only** first (solve the full run later if time is tight. The solver completes all steps in one pass). Probe the Bolt Pretension result: the **Working Load** should read ≈ 26.1 kN. Record it.
4. Plot **contact pressure** on the plate interface for Step 1. Sketch (or screenshot) the pressure zone: this annular patch *is* the physical footprint the conical-frustum k_m model idealizes. Estimate its outer diameter and record it.

**External-load sweep (24-36 min).**

5. Solve all steps. For each of Steps 2-7, probe the Bolt Pretension **Working Load** F_b and record it in Table 6-1 alongside the applied P. Swap driver/recorder roles here.
6. For Step 7 (P = 12 kN), re-plot interface **contact status**. Is any of the interface "Near" or "Far" (i.e., locally separated)? Record yes/no and where.
7. Compute the finite element analysis (FEA) load-sharing slope **C_FEA = ΔF_b/ΔP** by fitting a line through your six (P, F_b) points (a spreadsheet linear fit is fine; so is (F_b,12 − F_b,2)/(12 − 2)).

**Reconciliation (36-41 min).**

8. Compute the percent difference between C_FEA and your committed hand-calc C (P-3), and between F_b at 8 kN (FEA) and your P-4 prediction. Agree, as a pair, on the **single most likely physical cause** of the difference and one sentence of evidence from your plots (e.g., measured frustum diameter vs. the 30° cone, load introduced at the top face rather than the head plane, fixed bottom face stiffening the members).
9. **Stretch goal (if ahead of schedule):** duplicate the last load step and push P to 40 kN. Watch F_b vs. P turn upward and the contact status open as P passes your predicted P₀ ≈ 33 kN. The bolt now carries everything.

**Compare (41-43 min).**

10. Put your pair's **C_FEA** (three decimals) beside the hand-calc C, with your frustum outer diameter noted. Discuss with your partner: which side of the Shigley line did you land on, and which cause in Section 7 explains that direction?
