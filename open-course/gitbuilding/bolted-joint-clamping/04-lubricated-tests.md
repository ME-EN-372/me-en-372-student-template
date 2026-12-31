[torque wrench]:Parts.yaml#TorqueWrench
[instrumented bushing]:Parts.yaml#InstrumentedBushing
[DAQ]:Parts.yaml#DAQ
[Grade 8 bolts]:Parts.yaml#Grade8Bolts
[Grade 8 bolt]:Parts.yaml#Grade8Bolts
[lubricant]:Parts.yaml#Lubricant

# Lubricated tests: the K factor moves (10 min)

Same fixture, same roles.
**Grade 8 bolts only for this series**: at a lubricated *K*, an 8 ft·lb
click delivers a force that crowds Grade 5's proof load (you calculated
exactly this in warm-up P-4; now you get to watch it happen).

1. **Lubricate.** Take a fresh [Grade 8 bolt]{Qty: 3, Cat: part} and apply a
   thin film of [lubricant]{Qty: 1, Cat: part} to (a) the full thread
   engagement length **and** (b) the underside of the head and its washer
   face. Both interfaces feed into *K*; lubricating only the threads gives a
   half-effect. Wipe excess, a film, not a blob.

2. **Repeat the test sequence** exactly as on the dry page: zero the
   [DAQ]{Qty: 1, Cat: tool} at snug, [torque wrench]{Qty: 1, Cat: tool} to
   6 ft·lb, record force from the [instrumented bushing]{Qty: 1, Cat: tool},
   re-set to 8 ft·lb, click, record.

3. **Run three lubricated bolts, not one.** Scatter is the thing this lab is
   measuring, and you cannot measure scatter from a single trial. Use a
   **fresh Grade 8 bolt and a fresh nut for each**, because a bolt that has
   already been pulled up once has burnished threads and a different *K*.

   Randomize the order of your dry and lubricated trials if you can, so that
   any drift in the fixture or in the person on the wrench does not line up
   with the condition you are comparing.

   | Trial (lubricated, Grade 8, fresh bolt each) | *T* = 6 ft·lb → *F* (lbf) | *T* = 8 ft·lb → *F* (lbf) | *K* at 8 ft·lb |
   |---|---:|---:|---:|
   | 1 | | | |
   | 2 | | | |
   | 3 | | | |
   | **Mean** | | | |
   | **Standard deviation** | | | |
   | **Coefficient of variation** (SD / mean) | | | |

4. **Compare side by side.** Pull your three dry Grade 8 trials forward from
   the previous page:

   | Condition (Grade 8, 3 trials each) | Mean *F* at 8 ft·lb (lbf) | SD | Coefficient of variation | Mean back-calculated *K* | Textbook *K* (Shigley Table 8-15) |
   |---|---:|---:|---:|---:|---:|
   | Dry | | | | | ≈ 0.20 (plain steel) |
   | Lubricated | | | | | ≈ 0.12-0.16 (lubricated) |

   Percentage increase in mean delivered clamping force at the *same click*:
   ______ %.

   **Compare the coefficients of variation, and be honest about what three
   trials can settle.** With three points per condition your uncertainty on a
   standard deviation is large, so a difference in scatter has to be
   substantial before you can call it real. State whether yours is, and if it
   is not, say so: "our lubricated trials were less scattered, but with three
   trials each we cannot distinguish that from chance" is a correct and
   complete answer.

   Do not compare Grade 5 against Grade 8 as if it were replication. They are
   different bolts, so the difference between them is a grade effect (or
   nothing, per the previous page), not a measure of repeatability.

5. **Discussion question for your notes:** a maintenance manual says "torque
   head bolts to 8 ft·lb." The mechanic, being conscientious, oils the
   threads first. Using your two *K* values, what preload does the design
   expect, what preload does the engine get, and who is at fault, the
   mechanic or the drawing?

## What this shows

*K* is not a material property, it is a **friction audit**. Roughly half the
torque is eaten at the thread flanks and a third under the head, so changing
either interface re-calibrates the whole joint. This is why torque specs on
real drawings state the lubrication condition ("threads clean and dry" or
"lightly oiled"), why critical joints are tightened by turn-of-nut or bolt
stretch instead of torque alone, and why Shigley presents Table 8-15's *K*
values with a warning rather than as constants.
