[balsa sticks]:Parts.yaml#BalsaSticks
[attachment plate template]:Parts.yaml#AttachmentTemplate
[design envelope card]:Parts.yaml#EnvelopeCard

# Session 1: Design, freeze, and start the checkpoints (50 min)

Session 1 turns the open-ended prompt ("build a strong bracket") into a
frozen design with an analysis plan. The clock matters, hold to the timing
below so every team leaves with a frozen design and a homework division.

## Before class

Read Shigley [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4) to [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) (bending) and [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) to [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4) (static failure
theories). If your concepts include slender compression members, also review
[§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (buckling). A strut that bows sideways at
*P*<sub>cr</sub> = π² *E I* / (*K L*)² fails long before its material
crushes.

## In class

1. **(0-10 min) Briefing.** The instructor presents the
   [design envelope card]{Qty: 1, Cat: part} (max dimensions, max mass,
   mandatory load point), the [attachment plate template]{Qty: 1, Cat: part}
   (the clamp interface every bracket must match), the competition metric
   ("closest prediction wins"), and the checkpoint requirements C-1 to C-4.
   Structures outside the envelope are weighed but **not scored**.
2. **(10-35 min) Concepts and quick numbers.** Sketch 2-3 candidate
   concepts. For each, run a *quick* hand estimate, where is the critical
   section, and roughly what load cracks it? A useful screen for a bending-
   critical member: σ<sub>max</sub> = *M c* / *I*, with
   *I* = *b h*³ / 12 for the rectangular balsa section. Then **freeze one
   design**. Half-frozen designs are the most common Session-1 failure mode:
   after this point the geometry does not change, only the analysis deepens.
3. **(10-35 min, in parallel) Start C-1 (individual).** Every member draws
   their own FBD and load path of the *frozen* design, marks the section they
   believe is critical, and names the expected failure mode (tension
   fracture, crushing, glue-joint peel, strut buckling, …) with a
   one-sentence justification. Members may disagree. That disagreement is
   data for the debrief.
4. **(35-50 min) Plan the homework.** Divide the remaining checkpoint work
   (C-2 hand analysis, C-3 FEA. See the next step), agree on a fabrication
   session, and collect your team's 8 [balsa sticks]{Qty: 8, Cat: part} from
   the single class batch. **No outside material is permitted.**

## Deliverable checklist (end of Session 1)

- [ ] One frozen design sketch, agreed by all members and committed
- [ ] C-1 drafted by **every** member (due complete before test day)
- [ ] Homework division written down (who runs FEA, who builds, when glue cures)
- [ ] Kit collected: 8 balsa sticks + template + envelope card

## What this shows

Concept selection under a deadline *is* machine design practice: quick,
conservative hand numbers (σ = *M c* / *I*, *P*<sub>cr</sub> = π² *E I* /
(*K L*)²) are how engineers kill weak concepts cheaply, before any detailed
model or hardware exists. Freezing the design converts the rest of the
activity from craft into analysis.
