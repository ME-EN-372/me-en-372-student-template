[bearing sampler]:Parts.yaml#BearingSampler
[calipers]:Parts.yaml#Calipers
[catalog printout]:Parts.yaml#CatalogPrintout
[worksheet]:Parts.yaml#Worksheet
[tray card]:Parts.yaml#TrayCard
[bushing data sheet]:Parts.yaml#BushingDataSheet

# Station 1: Identify bearing types by feel and geometry (7 min)

The tray holds four bearings from the [bearing sampler]{Qty: 1, Cat: part},
labeled A to D but not named, plus the [tray card]{Qty: 1, Cat: tool} and a
[bushing data sheet]{Qty: 1, Cat: tool}. Your job: name each type from how it
looks and how it feels, then verify with measurements. Count the parts on the
tray against the card before you start and again before you rotate.

1. Pick up each bearing in turn. **Look** end-on (can you see balls?
   rollers? no rolling elements at all?) and **feel**: rotate the races
   against each other, and try to rock them axially and angularly.
2. Identify each as one of: **deep-groove ball**, **tapered roller**,
   **needle roller**, **plain sleeve (bushing)**. Diagnostic tells:
   - *Deep-groove ball:* smooth low-drag spin, resists radial **and** modest
     axial load in both directions. You may or may not see the balls: an open
     bearing shows them in a cage, but shielded (`-ZZ`) and sealed (`-2RS`)
     variants hide them completely, and the common skateboard 608 is usually
     sealed. If the ends are closed, go by the spin and by the fact that it
     will not come apart.
   - *Tapered roller:* separable. The cone (inner race + rollers) lifts
     out of the cup; conical rollers; takes radial plus **one-direction**
     axial load; must be mounted in opposed pairs.
   - *Needle roller:* long thin rollers, very small radial section, big
     load capacity in almost no radial space; near-zero axial capacity.
   - *Sleeve:* no rolling elements at all, just a bronze or polymer cylinder.
     Identify it by that alone. Do **not** try to identify it by drag: a dry
     bushing sitting on a tray with no shaft in it is not in any lubrication
     regime it would see in service, so how it feels in your fingers tells
     you nothing reliable. In service it works through a fluid or boundary
     film, which is Shigley's subject in [12-1 Types of
     Lubrication](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/412[data-uuid-c4122998c1ff4301a94a6c310d8ff9dc]!/4), p. 639, and is
     here for contrast.
3. Measure **bore, OD, and width** of the **two rolling bearings marked on
   the tray card** with the [calipers]{Qty: 1, Cat: tool}, and find their
   matching rows in the [catalog printout]{Qty: 1, Cat: tool} dimension
   tables. Rolling bearings are standardized, so three dimensions almost
   always pin down the designation.

   > **Only the two marked bearings are catalog-matchable, and that is on
   > purpose.** The printout covers deep-groove ball bearings: the 608 page
   > plus tables for 15 to 40 mm bores. A needle bearing is not in a
   > deep-groove table, and a plain bushing is not in a rolling-bearing
   > catalog at all, so hunting for them is a task with no answer. The tray
   > card names which two to measure and what designations to expect. For the
   > sleeve, the tray carries a one-page bushing data sheet instead; compare
   > it to the rolling-bearing row and note what a bushing datasheet lists
   > that a bearing row does not (*PV* limit rather than a dynamic load
   > rating).
4. Fill in the trade-off table on the [worksheet]{Qty: 1, Cat: tool}:

| Bearing | Type | Bore / OD / width (mm) | Best at | Gives up |
|---|---|---|---|---|
| A | | | | |
| B | | | | |
| C | | | | |
| D | | | | |

> **What this shows:** bearing selection (Shigley [§11-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/396[data-uuid-dcd1f6f75dde4dac8f502a01f587e83d]!/4) to [§11-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/400[data-uuid-c50d09e05df7484d9797b6a7f20bf278]!/4)) starts
> with type, not size, radial vs. axial capacity, space, speed, and
> misalignment tolerance decide the family before any L<sub>10</sub> math
> happens. The separable tapered roller you just took apart is why your
> car's wheel bearings can be preloaded against each other; the needle
> bearing is why a connecting rod fits where it does.
