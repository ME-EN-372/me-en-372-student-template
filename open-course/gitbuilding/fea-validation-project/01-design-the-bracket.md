[FEA workstation]:Parts.yaml#FEAWorkstation
[project worksheet]:Parts.yaml#ProjectWorksheet
[digital caliper]:Parts.yaml#DigitalCaliper

# Session 1a: Design the bracket (≈ 20 min)

Design happens in SolidWorks on the team [FEA workstation]{Qty: 1, Cat: tool},
against a fixed set of design rules. The rules exist so that every team's
bracket mounts in the **same fixture**, sees the **same load case**, and can
be pooled onto one class plot.

## Design rules (checklist on the [project worksheet]{Qty: 1, Cat: tool})

1. **Envelope:** fits inside 120 × 40 × 15 mm.
2. **Mass:** ≤ 20 g of PLA as sliced (the slicer reports this. Check it in
   the print step, or estimate now: volume × 1.24 g/cm³).
3. **Clamping tab:** one end terminates in a flat tab **≥ 25 mm long ×
   ≥ 20 mm wide × your chosen thickness**, this is what the C-clamps grip
   against the bench edge, no features on the tab.
4. **Loading hole:** a **5 mm diameter through-hole**, its center
   **60 ± 2 mm** from the tab's inner edge, positioned so a string hangs a
   load straight down. This fixes the moment arm class-wide.
5. **At least one deliberate stress feature** between tab and hole: a
   fillet at the tab root (mandatory, no sharp inside corner), and
   optionally a lightening hole, taper, or rib. These are what make your
   FEA earn its keep.
6. **Free choice:** width and thickness profile, taper, cutouts, this is
   where teams trade mass against stiffness and strength.
7. **Measurement gate:** before you print, compute the tip deflection *y* at the 2 kg service
   load and *F*<sub>fail</sub> from your own geometry, and check both
   against the instruments you will actually use:

   | Quantity | Must be | Because |
   |---|---|---|
   | *y* at 2 kg service load | **between 0.25 mm and 5 mm** | The dial indicator resolves 0.001 in (0.025 mm), so 0.25 mm is ten graduations, the least that gives a meaningful reading. Above 5 mm the arm is deflecting enough that small-deflection beam theory starts to drift and the string angle changes |
   | *F*<sub>fail</sub>, predicted | **between 50 N and 400 N** | The hanging scale is rated 110 lb (490 N), so 400 N leaves margin below its rating. Below 50 N the bracket fails almost as soon as you start pulling and you cannot control the approach |

   Rules 1 to 6 do **not** guarantee this on their own, which is why this
   rule exists. A design can satisfy every rule above and still fail the
   gate: a plain 20 mm × 8 mm arm spanning the 60 mm to the hole computes
   to about 0.55 mm and 178 N, which passes, but the same arm at 9 mm
   thick already reaches about 225 N, and a stiffer profile can push *y*
   below 0.1 mm, four graduations on the indicator, which fails the gate.

   If your design fails the gate, change the geometry now. A bracket
   predicted to deflect 50 µm, or to survive 600 N, is a bad *experiment*
   even if it is a fine part: you could not measure the one or reach the
   other, and the whole point of this project is the comparison at the
   end. Record both computed values on the worksheet; the TA checks them
   before your file goes to the printer.

## A worked nominal example (sanity anchor, not the assignment)

A plain rectangular arm 20 mm wide × 6 mm thick spanning the 60 mm to the
hole, in PLA (*E* ≈ 3.0 GPa, σ<sub>ult</sub> ≈ 50 MPa bulk):

- *I* = *b h*³/12 = 20 × 6³/12 = 360 mm⁴
- Service load 2 kg → *F* ≈ 19.6 N; *M* = 19.6 × 60 ≈ 1180 N·mm
- σ = *M c* / *I* ≈ 1180 × 3/360 ≈ **9.8 MPa** → predicted static factor
  ≈ 5 against bulk strength
- *y* = *F l*³/(3 *E I*) = 19.6 × 60³/(3 × 3000 × 360) ≈ **1.3 mm**
- Failure pull ≈ σ<sub>ult</sub> *I*/(*c* *l*) ≈ 50 × 360/(3 × 60) ≈
  **100 N (~10 kg)**

This example passes the rule-7 gate: 1.3 mm sits inside the 0.25 to 5 mm
window and 100 N sits inside the 50 to 400 N window, with a factor of
safety of about 5 at the service load. Use it as an anchor for the order
of magnitude, then run the gate on *your own* numbers rather than assuming
a design near this one inherits the result.

Note also what the 50 MPa is. It is a **bulk** PLA strength from a
datasheet, not the strength of a printed part in your print orientation,
and a printed part is weaker across its layers. Your predicted failure
load is therefore an upper estimate, which is one of the things step 5
asks you to reconcile.

## CAD tasks (SolidWorks)

1. Model the bracket as a single part, **millimeter** part units
   (**Options → Document Properties → Units → MMGS**).
2. Name the driving dimensions (`ArmWidth`, `ArmThk`, `RootFillet`) so
   Session 2's revision is a two-click change.
3. **Measure and record** the key nominal dimensions on the worksheet, in
   Session 2 you will re-measure the printed part with the
   [digital caliper]{Qty: 1, Cat: tool} and recompute with actuals.
4. Export nothing yet, the model must first survive the analysis step.

> **What this shows:** design under constraints *is* the engineering
> method: the envelope, interface, and load case are your "customer
> requirements," and the free variables are where analysis pays off. The
> deliberate stress feature guarantees your part has somewhere interesting
> to fail, a bracket that is strongest at its most boring cross-section
> teaches nothing on test day.
