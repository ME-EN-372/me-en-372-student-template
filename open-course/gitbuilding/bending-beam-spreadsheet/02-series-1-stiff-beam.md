[configurable supports]:Parts.yaml#ConfigSupports
[polymer beam set]:Parts.yaml#PolymerBeams
[dial indicator]:Parts.yaml#DialIndicator
[weights and hanger]:Parts.yaml#WeightsHangers

# Series 1: Three support configurations, stiff beam (12 min)

All Series-1 runs use the **STIFF** (acrylic) beam from the
[polymer beam set]{Qty: 1, Cat: part} and loads from the
[weights and hanger]{Qty: 1, Cat: tool} set. Between configurations you only
swap fixtures from the [configurable supports]{Qty: 1, Cat: part} set. The
beam, span, and both gauges from the [dial indicator]{Qty: 2, Cat: tool} pair
stay at the same marked positions wherever possible.

**Loads in grams, tables in pounds-force.** The runs are specified in grams
because that is what is stamped on the masses; the record tables and the
spreadsheet want pounds-force. Convert with
$P(\mathrm{lbf}) = m(\mathrm{g}) \times 0.00980665 / 4.44822$, which is every value you will need:

| Mass | Force |
|---|---|
| 50 g | 0.110 lbf |
| 200 g | 0.441 lbf |
| 300 g | 0.661 lbf |
| 500 g | 1.102 lbf |

## Run 1a: Simply supported (pinned + roller)

1. You built this in Setup. Load 500 g at midspan, wait ~3 s, and read
   **both** gauges. Record. Unload and confirm both return to zero ±0.002 in.

## Run 1b: Cantilever (clamped + free)

2. Remove the roller fixture entirely. Replace the pinned fixture at
   position 0 with the **clamped** fixture: sandwich ~1 in of the beam in
   the jaws and tighten until the beam cannot be rotated by hand at the
   root. The beam now projects as a cantilever. Use a **shorter effective
   length $L = 12\,\mathrm{in}$** from jaw face to load point, a cantilever is 16×
   softer than the simple span, and the shorter span keeps the tip inside
   the gauges' 1 in travel.
3. Set the load station at the free tip (12 in), Gauge 1 at the tip, and
   Gauge 2 at the cantilever's midpoint (6 in). Re-zero both with the empty
   hanger in place.
4. Load **200 g (0.441 lbf)**, not 500 g. Compute the tip deflection first
   from

   $$\delta_{\mathrm{tip}} = \frac{P L^3}{3 E I}$$

   using your own measured *b* and *h*, and confirm it fits inside the
   0.8 in working limit before you hang anything. It should land near 0.4 in.
   Wait ~3 s, read both gauges, record, unload, check zeros.

## Run 1c: Propped cantilever (clamped + roller)

5. Keep the clamped root exactly as is. Re-install the **roller** under the
   free end at 24 in so the tip is propped back up to zero. Move the load
   and Gauge 1 back to midspan (12 in), Gauge 2 to 18 in (three-quarter
   point). Re-zero; load 500 g; read both gauges.

## Record: Series 1 (stiff beam)

| Run | Configuration | Load *P* | Gauge 1 position / reading | Gauge 2 position / reading |
|---|---|---|---|---|
| 1a | Simply supported, $L = 24\,\mathrm{in}$ | ______ lb | 12 in / ______ in | 6 in / ______ in |
| 1b | Cantilever, $L = 12\,\mathrm{in}$ | ______ lb | 12 in (tip) / ______ in | 6 in / ______ in |
| 1c | Propped cantilever, $L = 24\,\mathrm{in}$ | ______ lb | 12 in / ______ in | 18 in / ______ in |

**Check as you go (shape ratios, no calculator needed):** for 1a, Gauge 2
should read close to **11/16 ≈ 0.69** of Gauge 1, that is what the
simply-supported deflection curve *y*(*x*) predicts at the quarter point.
For 1b, the mid-cantilever gauge should read close to **5/16 ≈ 0.31** of the
tip.

If a ratio is far off, something in the setup is wrong and it is worth two
minutes to find out which, because none of it is recoverable in analysis.
Work down this list before you conclude a support is slipping, since the
cheaper causes are also the more common ones:

- a gauge is not where the table says it is, so it is reading the right
  curve at the wrong *x*;
- a plunger has lost contact, or is bottomed, and the needle has stopped;
- the plunger is not vertical, so it reads $\delta \cos\theta$ rather than $\delta$;
- the tip is indenting the polymer rather than following its surface;
- the load is not at the marked station, or the hanger is fouling a gauge;
- somebody read a needle the wrong way round, or wrote a sign wrong;
- and only then: a support is slipping or a clamp is rotating.

> **What this shows:** the three runs isolate the **boundary conditions** as
> the governing variable (the spreadsheet will normalize out the different
> $P$ and $L$ via the compliance $\frac{\delta E I}{P L^3}$). Theory says the
> load-point deflection coefficients scale as
> 1/48 : 1/3 : 7/768, i.e. the cantilever is **16×** softer than the simple
> span at equal length, and propping its tip back up recovers a factor of
> **~37** (7/768 vs 1/3), making the propped beam even stiffer than simply
> supported (7/16 ≈ 0.44 of its deflection). The two-gauge ratios add a
> subtler check:
> not just *how much* the beam deflects, but whether it takes the *shape*
>, curvature distribution, that the boundary conditions dictate.
