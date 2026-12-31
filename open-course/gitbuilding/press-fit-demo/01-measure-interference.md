[dowel pin]:Parts.yaml#DowelPins
[PVC hub]:Parts.yaml#PVCHub
[calipers]:Parts.yaml#Calipers

# Measure the interference (3 min, before the theory slide)

The instructor passes the [dowel pin]{Qty: 1, Cat: part} and the
[PVC hub]{Qty: 1, Cat: part} with [calipers]{Qty: 1, Cat: tool} to two
student volunteers while introducing the theory. Everyone records the
numbers, the whole prediction hangs on them.

1. **Pin diameter *d*.** Measure at three positions along the pin, rotating
   between measurements. Dowel pins are ground slightly **over** nominal, 
   expect ≈ 0.2502 in on a "1/4 in" pin, and don't round it off: the
   half-thousandth *is* the fit.

   | Reading 1 (in) | Reading 2 (in) | Reading 3 (in) | Mean *d* (in) |
   |---:|---:|---:|---:|
   | | | | |

2. **Hub bore *d*<sub>i</sub>.** Measure with the calipers' inside jaws in
   two orientations 90° apart. (Inside-jaw caliper readings run a little
   low; the instructor may provide the reamed size marked on the hub, 
   record both.)

   | Reading 1 (in) | Reading 2 (in) | Mean *d*<sub>i</sub> (in) | Marked bore (in) |
   |---:|---:|---:|---:|
   | | | | |

3. **Hub geometry.** Record hub outer diameter *d*<sub>o</sub> = ______ in
   and hub length (= engagement length) *L* = ______ in.

4. **Diametral interference:**

   > δ = *d* − *d*<sub>i</sub> = ______ in

   Sanity check: for today's demo δ should land around **0.001-0.003 in**.
   If your subtraction gives zero or negative, the fit would be a slip fit, 
   re-measure before letting the instructor press anything.

5. **Uncertainty, honestly.** Each caliper reading is good to about
   ±0.0005 in, and δ is a *difference of two nearly equal numbers*, so the
   uncertainty on δ is roughly ±0.001 in, which can be **half of δ itself**.
   Write your δ as a range: δ = ______ ± 0.001 in. Carry the range through
   the prediction.

## What this shows

Interference-fit design lives or dies on metrology. A tolerance stack of
±0.001 in, invisible on any drawing view, swings the interface pressure
(and press force, and hub stress) by a factor of two here. This is why
Shigley [§7-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/294[data-uuid-88c9b7e37db740cda7e5699f1bbcafba]!/4) works fits through *standard limits and fits* (ANSI/ISO classes
like H7/p6) rather than single numbers, and why production press fits are
gauged with plug gauges and micrometers, not calipers.
