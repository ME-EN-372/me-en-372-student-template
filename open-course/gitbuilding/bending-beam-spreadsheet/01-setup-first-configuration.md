[channel base]:Parts.yaml#ChannelBase
[configurable supports]:Parts.yaml#ConfigSupports
[polymer beam set]:Parts.yaml#PolymerBeams
[dial indicator]:Parts.yaml#DialIndicator
[C-clamp]:Parts.yaml#CClamp
[digital caliper]:Parts.yaml#Caliper
[weights and hanger]:Parts.yaml#WeightsHangers
[spreadsheet]:Parts.yaml#Spreadsheet

# Setup: first configuration (5 min)

1. Set the [channel base]{Qty: 1, Cat: part} on the table and fix it down
   with a [C-clamp]{Qty: 2, Cat: tool} at each end. Nothing downstream works
   if the base can walk.
2. From the [configurable supports]{Qty: 1, Cat: part}, bolt a **pinned**
   fixture at position 0 and a **roller** fixture at **24 in**, the first
   configuration is simply supported, span $L = 24\,\mathrm{in}$.
3. Take the **STIFF** beam (acrylic) from the [polymer beam set]{Qty: 1,
   Cat: part}. Measure width *b* and thickness *h* with the
   [digital caliper]{Qty: 1, Cat: tool} at three stations; record the
   averages in the table below (you will type them into the spreadsheet in
   Step 4). Seat the beam on the supports, centered, and close the pinned
   fixture's keeper.
4. Mount both gauges from the [dial indicator]{Qty: 2, Cat: tool} pair on
   the base: **Gauge 1 at midspan (12 in)**, the load station, and
   **Gauge 2 at the quarter point (6 in)**. Plungers vertical on the top
   face, pre-compressed ~0.1 in, bezels zeroed.
5. Hang the empty hanger from the [weights and hanger]{Qty: 1, Cat: tool}
   set at midspan, then **re-zero both gauges** so the hanger weight drops
   out of every reading.
6. Open the [spreadsheet]{Qty: 1, Cat: tool} on a team laptop and enter the
   beam geometry now, while it is fresh.

## Record: kit and beam data

| Quantity | Value |
|---|---|
| Span *L* (support centerline to centerline) | ______ in |
| Gauge 1 position (from pinned/clamped end) | ______ in |
| Gauge 2 position | ______ in |
| STIFF beam: *b* (avg of 3) | ______ in |
| STIFF beam: *h* (avg of 3) | ______ in |
| FLEX beam: *b* (avg of 3) | ______ in |
| FLEX beam: *h* (avg of 3) | ______ in |
| $I = \frac{b h^3}{12}$, each beam | ______ / ______ in⁴ |

7. **Dry-run check:** press the beam down ~0.05 in at midspan and release.
   Both needles must return to within ±0.002 in of zero. If not, the beam is
   shifting on a support, re-seat and re-zero.

> **What this shows:** every fixture in this kit is a physical statement of
> a **boundary condition**: the pinned fixture enforces $y = 0$ while leaving
> $dy/dx$ free; the roller adds nothing but $y = 0$; the clamped jaws you
> will use in the next steps enforce $y = 0$ **and** $dy/dx = 0$. Those
> statements are exactly the constants-of-integration conditions the
> spreadsheet's Table A-9 formulas were derived from, so any mismatch you
> measure later is a statement about how *imperfectly* the hardware realizes
> the mathematics.
