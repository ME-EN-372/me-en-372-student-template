# Variation 2: Fillet radius and K<sub>t</sub> (10 min)

**The question:** how much stress does a sharper fillet cost? The part ships
with three configurations that differ *only* in fillet radius, so the chart
and the finite element analysis (FEA) can be compared radius by radius.

## 1. Predict from the chart

From Shigley **Fig. A-15-6** (rectangular filleted bar in bending,
*D*/*d* = 1.5) read *K*<sub>t</sub> for each radius and predict the peak:
σ<sub>max</sub> = *K*<sub>t</sub> × σ<sub>nom</sub>, with your baseline
σ<sub>nom</sub> ≈ 9.6 ksi. Approximate chart values to check yourself
against, on the *D*/*d* = 1.5 bending curve: *r*/*d* = 0.05 →
*K*<sub>t</sub> ≈ 2.34; 0.10 → ≈ 1.86; 0.20 → ≈ 1.50.

Make sure you are on the **rectangular bar in bending** chart at
*D*/*d* = 1.5. Reading a round-shaft chart, or a lower *D*/*d* curve, is the
usual way this comes out low, and the numbers on the two charts are close
enough to look plausible.

| Config | *r* (in) | *r*/*d* | *K*<sub>t</sub> (chart) | Predicted peak (ksi) | FEA peak (ksi) | *K*<sub>FEA</sub> = peak/9.6 |
|---|---:|---:|---:|---:|---:|---:|
| `r005` | 0.05 | 0.05 | ≈ 2.34 | ≈ 22.5 | | |
| `r010` (baseline) | 0.10 | 0.10 | ≈ 1.86 | ≈ 17.9 | | |
| `r020` | 0.20 | 0.20 | ≈ 1.50 | ≈ 14.4 | | |

> **Why the largest radius is 0.20 in and not 0.30 in.** The bar steps from
> *D* = 1.50 in to *d* = 1.00 in, so there is only (*D* − *d*)/2 = **0.25 in**
> of shoulder height on each side. A tangent shoulder fillet cannot have a
> radius larger than that: at *r* = 0.30 in the two fillets have nowhere to
> land, SolidWorks will either refuse the feature or build a different
> geometry, and Fig. A-15-6 no longer describes the shape either way. If your
> copy of the model still carries an `r030` configuration, it is stale.

## 2. Run all three

1. Open the **ConfigurationManager** tab (the third tab above the feature
   tree). Double-click **`r005`** to activate it; the fillet rebuilds.
2. Back on the **Simulation** tab: the study shows an out-of-date warning, 
   right-click the **Mesh → Create Mesh** (accept the existing settings,
   including the fillet mesh control), then **Run**. *Re-meshing after every
   geometry change is not optional*, the old mesh no longer fits the new
   surface.
3. Record both the peak von Mises **and** the peak σ<sub>x</sub> normal
   stress at the fillet, and note whether the plot is nodal-averaged. Repeat
   for `r020`, then return to `r010`.
4. Also probe the **far-field** stress once per configuration, it should
   not move at all.

## 3. Reconcile

**F-1.** Plot (or just tabulate) *K*<sub>FEA</sub> vs. *r*/*d* next to the
chart values.

Two things have to be true before that comparison means anything. First,
compare **like with like**: the chart gives a maximum *normal bending*
stress, so probe the σ<sub>x</sub> normal-stress plot at the fillet, not the
von Mises plot. They agree only where the state is close to uniaxial, and the
fillet surface is close but not exactly there. Keep von Mises for the
yielding question in Variation 1. Second, note whether your result is
nodal-averaged or elemental and use the same convention every time.

Do not check the agreement against a percentage. No converged benchmark for
this model has been published, and the mesh study in Variation 4 is the thing
that would establish one, so report the numbers you got and the mesh you got
them on.

**F-2.** The far field never changed, only the peak. In one sentence, why?
(*K*<sub>t</sub> is a *local* geometry effect; nominal *M c* / *I* depends
only on section and moment.)

**F-3.** Design decision: the `r005` part is quicker to machine but carries a
higher peak stress than `r010`. Compute the increase from your own table;
from the chart values it is 2.34/1.86 − 1 ≈ **26 %**. Under **static,
ductile** loading, does that difference matter much? Under **fatigue**?
(Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) and Ch. 6.)

Careful with the fatigue answer. The fillet matters a great deal there, but
the factor that enters a fatigue calculation is not *K*<sub>t</sub>: it is
*K*<sub>f</sub> = 1 + *q*(*K*<sub>t</sub> − 1), and *q* itself depends on the
radius, so a small radius is penalized twice but not by the full chart ratio.
Endurance limit, mean stress, surface finish and size all still have to come
in (Shigley Ch. 6).

> **What this shows:** stress concentration is the price of geometric
> impatience, the faster the section changes, the higher the local stress.
> The chart *K*<sub>t</sub> and the FEA peak are two routes to the same
> physics, and having both means each checks the other: a chart can't handle
> a fillet interrupted by a hole, and an FEA with a forgotten re-mesh or an
> unconverged mesh can silently miss half the concentration. You now have a
> feel for both failure modes.
