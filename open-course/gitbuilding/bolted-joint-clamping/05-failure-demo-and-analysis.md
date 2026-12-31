[brass bolt]:Parts.yaml#BrassBolt
[torque wrench]:Parts.yaml#TorqueWrench
[sockets]:Parts.yaml#Sockets

# Failure demo & analysis (10 min demo + 5 min analysis)

## The over-torque demonstration (instructor-run)

The fracture demonstration is instructor-run behind the polycarbonate guard; watch from behind it.

The instructor mounts the joint fixture in the bench vise from the
[sockets]{Qty: 1, Cat: tool} station, installs the sacrificial
[brass bolt]{Qty: 1, Cat: part} your team identified earlier, and tightens
with the [torque wrench]{Qty: 1, Cat: tool}, slowly, narrating the feel, 
**past** any sensible torque and onward until failure.

**Which one goes first? (30 seconds; commit your answer before the load goes on):**

1. Will it fail suddenly (snap) or gradually (go soft first)?
2. Where will it break, head, mid-shank, or in the threads?

**Watch for the sequence.** The wrench is on the **head** here, as in every
other run in this lab, so what you are watching turn is the head, not the nut.

- **Elastic region:** wrench effort climbs steadily. Stop and hold, and the
  torque holds.
- **Going soft:** effort stops climbing while the head keeps turning. Whether
  you get a clear plateau or just a gradual softening depends on the alloy and
  temper of the particular brass bolt, so watch for the *change in slope*
  rather than waiting for a flat line. The bolt is now stretching plastically.
  This is the feel of a ruined fastener: in the field it looks fine and is
  already dead.
- **Failure**, and it can arrive in more than one way. The usual outcome here
  is a twist-off in the threaded section where the nut engagement starts,
  which is the smallest area and carries torsion plus tension plus the thread
  root's stress concentration. But **thread stripping** (the nut's threads or
  the bolt's shear off and the head simply keeps turning with no bang) and
  **head or shank failure** are both possible, and which one you get depends
  on the thread engagement length, the nut's material relative to the bolt's,
  and how the joint seated. Whatever happens, record what actually happened,
  not what this page predicted.

If the bolt fractured, pass the two halves around: note whether the fracture
face is necked and spiral-smeared, which is the signature of combined tension
and torsion, exactly the loading state of [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4)'s
"torque-then-hold" analysis. If instead the threads stripped, say what that
tells you about which member was weaker.

## Analysis (per team, on your data sheet)

**A-1. K-factor summary.** Tabulate every back-calculated *K* from the dry
and lubricated pages against textbook values, with the mean and the
coefficient of variation for each condition from your three trials.

Then two questions. **Which condition had more trial-to-trial scatter**, and
**can you tell?** With three trials per condition the uncertainty on a
standard deviation is large, so say whether your difference is big enough to
be worth believing. Pool the class's numbers in the debrief if you want a
sample size that can actually answer it.

Then: whichever way your own data came out, why does the *published* spread on
dry *K* make **dry torque a poor preload control** even when the mean *K* is
known?

**A-2. Preload utilization.** For your measured Grade 8 force at 8 ft·lb
lubricated, compute *F* / *F*<sub>p</sub> (with *F*<sub>p</sub> from warm-up
P-2) and compare with Shigley's recommended 0.75. Over, under, or close?

**A-3. Joint separation safety factor.** Your clamped joint must resist an
external separating load *P*<sub>ext</sub> = 500 lbf. Ignoring load sharing
(conservative for separation), the joint separates when the external load
exceeds the preload. Compute *n*<sub>sep</sub> = *F*<sub>i</sub> /
*P*<sub>ext</sub> for your measured dry-6 ft·lb and lubricated-8 ft·lb Grade 8
forces. Which torque spec would you put on the drawing, and with what
lubrication note?

**A-4. Grade substitution.** A technician replaces a Grade 8 bolt with the
same-size stainless bolt "because it won't rust." Using your measured/observed
data and proof strengths, list the two distinct dangers (hint: one is
strength, one is friction/galling).

**A-5. Conceptual transfer.** Lug nuts on your car are specified around
100 ft·lb, **dry**, because that is the condition the number was derived for.
Using *T* = *K F*<sub>i</sub> *d* and your own two *K* values, work out what
happens to the delivered preload if someone puts anti-seize on the studs and
still torques to 100 ft·lb.

Then, in two or three sentences: what failure modes does that raise the risk
of, and over what timescale would you expect each? Consider yielding the stud
during installation, fatigue from a stud that is now cycling closer to its
proof load, and the joint loosening if the stud has yielded and lost preload.

Be careful how strongly you state it. Over-torquing studs is a well-understood
way to get into trouble, and lubricating a dry-specified thread does raise
preload at fixed torque. What is not established is a frequency or a
timetable: "this routinely snaps studs weeks later" is a claim about how often
and how soon that nothing here supports. Say what the mechanism is and why the
margin shrinks, and leave the statistics out unless you have them.

## Debrief (instructor-led, last 5 min)

- Class data pool: write every team's dry and lubricated *K* on the board;
  eyeball the mean and spread against Table 8-15's values.
- The one-liner to remember: **grade sets capacity, friction sets delivery.**
- Where torque control isn't good enough: head bolts (torque-to-yield +
  angle), structural steel (turn-of-nut), critical flanges (bolt stretch or
  load-indicating washers).

## Deliverables

- **Per team:** one data sheet with all tables from the dry, lubricated, and
  analysis pages (A-1 to A-5).
- **Per student:** the P-3 prediction, committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) before the first test.
- **Due:** end of class.

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4) to [§8-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/304[data-uuid-fceb5f06e1a04d079af2188b30562545]!/4) (threads), [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4) (bolt strength, Tables 8-9 to 8-11), [§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4) to
  [§8-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4) (stiffness, external load, preload), [§8-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2[data-uuid-f1044231a6fc4e6b95ca545ae43686b8]) and Table 8-15
  (torque, tension).
- **BYU Prototyping Lab upgrades:** CNC-machined bolt-test fixture with an
  integrated load cell; 3D-printed thick- vs. thin-flange joint models to
  show how the joint stiffness ratio *C* redistributes external load between
  bolt and members ([§8-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4)).

## Cross-references

- Activity 5.2 in `hands-on-activities.md` (Bolted Joint Clamping Force Lab).
- Tier-2 items 19-20 and Tier-3 items 22-25 in
  `hands-on-activities-bill-of-materials.md`.
- Companion tutorials on vessels, fits and joints: the Soda Can Pressure Vessel lab and the Press Fit
  Demonstration.
