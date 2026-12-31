[tally sheet]:Parts.yaml#TallySheet
[specimen tray]:Parts.yaml#SpecimenTray

# Pool the Class Data (5 min)

One pair's three data points show nothing about scatter. A section's worth of
pairs, three specimens each, shows it clearly. The instructor projects the
shared class spreadsheet at the front and opens it for entry.

1. **Each pair types its own rows** into the shared spreadsheet (amplitude,
   then each cycle count) from any phone or laptop at the table, so entry
   happens in parallel rather than 135 rows read aloud one at a time. If the
   room has no usable network, pairs hand their sheets forward by amplitude
   group and two volunteers type. Report **every** specimen, including the
   weird ones, no discarding "bad" points.
2. While data comes in, watch the live columns fill and jot the running
   summary for each amplitude group into the table below.
3. When all pairs have reported, the spreadsheet computes, per amplitude:
   the **count** *n*, the **median** life, the **geometric mean** (the mean of
   log *N*, converted back), the **minimum**, and the **maximum**. Fatigue
   lives are strongly right-skewed, so the median and the geometric mean say
   more about the group than an ordinary average does.

| Amplitude (±°) | *n* (specimens) | Median *N* | Geometric mean *N* | Min *N* | Max *N* | Max ÷ Min |
|---:|---:|---:|---:|---:|---:|---:|
| 90 | | | | | | |
| 45 | | | | | | |
| 30 (if used) | | | | | | |

4. Finally, the instructor plots the pooled data as **amplitude (vertical)
   vs. cycles to failure (horizontal, log scale)**, one dot per specimen,
   plus the median per amplitude. Sketch the cloud and the median line on your
   tally sheet; you'll analyze it in the next step.
5. While the plot goes up, close your [specimen tray]{Qty: '1 per pair', Cat: tool}
   and pass it forward. Both halves of every clip stay in the tray, so nothing
   sharp is left on a desk for the next class.

## What this shows

A real S-N (Wöhler) curve is built the same *way*: many nominally identical
specimens, each cycled at a constant amplitude to failure, plotted with **life
on a logarithmic axis** because lives at different amplitudes differ by orders
of magnitude rather than by percentages. The difference is that a real test
controls stress amplitude and this one controls a hand-held angle, so read
your plot as the analogy it is.

Look at the spread along each amplitude row. Because life is on the horizontal
axis, the scatter at a fixed amplitude shows up as a **horizontal** smear, and
the max ÷ min column is how wide it is. Handbook S-N curves are drawn through
the middle of exactly this kind of cloud, which is a 50 % survival line and
nothing more. That is the specific gap Shigley's **reliability factor**
*k*<sub>e</sub> ([§6-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4))
exists to close: it moves the design curve down from "half of specimens
survive" to a survival probability a designer can live with. The other Marin
factors are separate jobs (surface, size, load type, temperature, and
everything else), not scatter.
