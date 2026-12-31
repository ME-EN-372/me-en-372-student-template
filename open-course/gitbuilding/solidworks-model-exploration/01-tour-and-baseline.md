[SolidWorks workstation]:Parts.yaml#SolidWorksWorkstation
[pre-built model]:Parts.yaml#PrebuiltModel
[guided worksheet]:Parts.yaml#GuidedWorksheet
[hand-calc reference sheet]:Parts.yaml#HandCalcReference
[calculator]:Parts.yaml#Calculator

# Tour the model and run the baseline (5 min)

## 1. Open and orient

1. Download `filleted-bracket.SLDPRT` (the [pre-built model]{Qty: 1, Cat: tool})
   from Canvas onto the [SolidWorks workstation]{Qty: 1, Cat: tool} and open it.
   If the **Simulation** tab is missing, enable **Tools → Add-Ins →
   SOLIDWORKS Simulation** (check both boxes).
2. The part: a stepped flat-bar cantilever, uniform thickness *t* = 0.25 in.
   Large section *D* = 1.50 in wide × 2.0 in long at the wall; small section
   *d* = 1.00 in wide × 4.0 in long to the tip; shoulder fillet *r* = 0.10 in
   (active configuration `r010`); AISI 1020 steel from the SolidWorks library.
3. Click the **Simulation** tab and expand the study tree on the left. Tour
   it out loud, navigator to driver, every finite element analysis (FEA) answer is downstream of
   these four branches:
   - **Part / Material:** AISI 1020 (right-click → *Apply/Edit Material* to peek; don't change it).
   - **Fixtures:** *Fixed Geometry* on the wall end face.
   - **External Loads:** *Force*, **100 lbf**, on the tip face, directed
     **in-plane** (edgewise bending. Check the arrow direction).
   - **Mesh:** already generated, with a mesh control on the fillet faces.

## 2. Baseline hand numbers (fill in before running)

With the [hand-calc reference sheet]{Qty: 1, Cat: tool} and a
[calculator]{Qty: 1, Cat: tool}, compute on the
[guided worksheet]{Qty: 1, Cat: tool}:

- σ<sub>nom</sub> at the fillet section: *M* = 100 × 4.0 = 400 lb·in,
  *I* = *t d*³/12 = 0.0208 in⁴, *c* = 0.50 in → **≈ 9.6 ksi**
- Peak with *K*<sub>t</sub> ≈ 1.86 (Fig. A-15-6, the *D*/*d* = 1.5 bending
  curve at *r*/*d* = 0.10) → **≈ 17.9 ksi**
- Tip deflection (two-segment cantilever) → **≈ 0.006 in**

## 3. Run and read

1. Right-click the study name → **Run** (or the **Run This Study** button).
   Solve time: seconds.
2. Double-click **Results → Stress1 (-vonMises-)**. Confirm the hot spot is
   **on the fillet**, and read the max from the legend (right-click plot →
   **Chart Options → Show max annotation** if it isn't labeled). Expected:
   **≈ 17-19 ksi**.
3. Double-click **Results → Displacement1 (-Res disp-)**. Max at the tip,
   expected **≈ 0.006 in**. (If the plot shows millimeters, fix it now:
   right-click → **Edit Definition → Unit → in**, and set
   **Simulation → Options → Default Options → Units** to English (IPS) so
   every later plot agrees with your hand numbers.)
4. Right-click **Stress1 → Probe**, and click a point on the small-section
   edge about halfway between fillet and tip. Compare to *M c* / *I* at that
   location, should agree within a few percent.

| Baseline quantity | Hand prediction | SolidWorks | % diff |
|---|---:|---:|---:|
| Peak von Mises at fillet (ksi) | ≈ 17.9 | | |
| Far-field probe (ksi) | *M c*/*I* at probe x | | |
| Tip deflection (in) | ≈ 0.006 | | |

> **What this shows:** a defined study is a chain of *modeling decisions*, 
> material law, restraint, load path, discretization, and the study tree is
> that chain made visible. Verifying the baseline against beam theory before
> touching any knob establishes the trusted reference every later variation
> is measured against. This is the same far-field verification logic as in
> the ANSYS activity, now costing you 60 seconds instead of 15 minutes.
