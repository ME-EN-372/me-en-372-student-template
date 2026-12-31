[soda can]:Parts.yaml#SodaCan
[DAQ]:Parts.yaml#DAQ
[paper towels]:Parts.yaml#PaperTowels
[scissors]:Parts.yaml#Scissors
[calipers]:Parts.yaml#Calipers

# Release the pressure and record strains (10 min)

Set the instrumented [soda can]{Qty: 1, Cat: part} on a wad of
[paper towels]{Qty: 1, Cat: tool} so any spray and drips land there,
electronics pushed well clear.

1. **Log the baseline.** With the can still sealed and both channels zeroed,
   record the readings (they should be ~0 με) in the "Before" column below.

2. **Assign roles.** One **opener** (hands only on the top rim and tab), one
   **reader** watching the [DAQ]{Qty: 1, Cat: tool} display, one **recorder**.

3. **Open slowly.** The opener lifts the tab in stages, crack the seal first
   and let the *hiss* finish before pushing the tab fully down. The reader
   watches both channels move as pressure releases. The change is complete
   within a second or two of the hiss stopping.

4. **Record the settled readings** ~30 s after opening (let sloshing and
   temperature settle). Both should be **negative** (contraction, the wall
   was stretched by pressure and has now relaxed):

   | Channel | Before (με) | After (με) | Change Δε (με) |
   |---|---:|---:|---:|
   | Hoop ε<sub>h</sub> | | | |
   | Axial ε<sub>a</sub> | | | |

   Expected magnitudes, computed from the 30 to 45 psig range and the
   nominal *r* = 1.3 in, *t* = 0.004 in, *E* = 10 × 10⁶ psi, ν = 0.33:
   Δε<sub>h</sub> ≈ −(810 to 1220) με and
   Δε<sub>a</sub> ≈ −(165 to 250) με. Those follow from
   ε<sub>h</sub> = (*pr*/*t*)(1 − ν/2)/*E* and
   ε<sub>a</sub> = (*pr*/*t*)(0.5 − ν)/*E*, so check them against your own
   measured *r* and *t* rather than treating them as a target. If either
   channel moved less than 20 με, flag the instructor, usually a debonded
   gauge or an open bridge wire.

5. **Compute the raw strain ratio** Δε<sub>h</sub> / Δε<sub>a</sub> and write
   it down *now*, before the analysis page: ______. Compare it against both
   candidate predictions (2.0 from the naive stress ratio, ≈ 4.9 from
   warm-up P-4). Which did your can vote for?

6. **Measure the real wall thickness.** Empty the can (sink, not the DAQ).
   The soda from an instrumented can is not for drinking; fresh cans at the
   door if the class gets a treat. With [scissors]{Qty: 1, Cat: tool}, cut a
   ~1 in square coupon from the sidewall away from the gauge patch, cut
   edges are razor sharp, so cut away from your hand. Measure its thickness
   with [calipers]{Qty: 1, Cat: tool} at three spots and record the mean as
   your *t*:

   | Spot 1 (in) | Spot 2 (in) | Spot 3 (in) | Mean *t* (in) |
   |---:|---:|---:|---:|
   | | | | |

## What this shows

The step change you just watched **is** the biaxial stress state of the
pressure vessel, read out backwards. Because the gauges were zeroed on the
pressurized can, unloading gives Δε = −ε<sub>loaded</sub>: the pressure-on
strains are simply the magnitudes of your recorded changes. The hoop channel
moving ~5× the axial channel (not 2×) is Poisson coupling in action, the
axial strain is small because the large hoop stress *pulls it back* through
−ν σ<sub>h</sub> / *E*. You now have everything needed to invert Hooke's law
and recover *p*.
