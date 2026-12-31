# Lab 14, alternative option: design a pull-up bar that holds you up

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 14 of 14 (Th Dec 10, final course meeting) &nbsp;|&nbsp; **Version:** 0.1 draft (2026-08), **not scheduled**
**What this lab would certify:** you can take a loosely specified real requirement, produce a design you can defend, and argue it against three other people who solved the same problem differently.
**Duration:** 50 min (computer lab, projector) &nbsp;|&nbsp; **Format:** individual designs brought in, team argument in the room
**Deliverable:** your own one-page design, plus your team's chosen design with the reasoning that chose it

> **This is a draft option, not the scheduled Lab 14.** It came out of a
> conversation with Victoria (issue No. 169) and is written up so it can be
> compared against the showcase-and-wrap lab that currently holds this slot.
> Nothing about it is on Canvas and nothing about it is scheduled. The
> instructor decides whether it runs, and if it does, what it replaces.

---

## 1 · The problem, as the student gets it

> Design a pull-up bar. It has to carry **300 lb applied at two points**, the
> way two hands grip it, and it has to **fit in a standard doorway** and stay
> there. You may use AI for any part of this. Bring one page.

That is the whole brief, and the looseness is deliberate. A doorway is not a
dimension until you go and measure one. "Holds 300 lb" is not a load case
until you decide whether that is static, whether someone kips on it, and what
happens when they let go. Every real requirement arrives like this.

## 2 · Why this shape of exercise

Three things this does that the rest of the course does not:

- **It has no given numbers.** Everything in the course so far has handed the
  student a load and a geometry. Here they have to produce both, and defend
  them, which is the step that separates an engineer from a calculator.
- **It puts four solutions to the same problem in one room.** Students arrive
  with individual designs, then form teams and have to argue. Agreeing is not
  the goal; explaining why is. Someone who chose a compression-fit bar has to
  answer someone who chose lag bolts into the frame, out loud.
- **AI is allowed and is part of the assessment.** This course already teaches
  that AI is a tool with a disclosure requirement (L4). Here the interesting
  question is which parts it did well and which parts a student had to
  overrule, and the write-up asks for exactly that.

## 3 · Before you come (measure a doorway; the page itself is written and committed in the session)

1. **Measure a real doorway.** Width, frame depth, trim projection, and what
   the frame is made of where you would load it. Photograph it with a tape in
   frame.
2. **State your load case.** 300 lb at two points is the requirement; you
   decide the spacing, whether you design static or with a dynamic factor,
   and what the failure mode you are protecting against actually is. One
   paragraph, with the factor you chose and why.
3. **Produce a design.** Sketch, principal dimensions, material, and the one
   calculation that decides it. Bending of the bar, bearing on the frame,
   friction at a compression fit: whichever governs your concept, work it.
4. **Disclose your AI use** in the format the course already uses: what you
   asked, what it gave you, and what you changed.

One page, committed to your repository in the session.

## 4 · Procedure (50 min)

| Time | What happens |
|---|---|
| 0-5 | Designs go up on the bench, one page each, no talking. Everyone walks the row and reads. |
| 5-10 | Teams of four form around **different** concepts, not similar ones. The instructor breaks up teams that all brought the same idea. |
| 10-30 | **The argument.** Each person gets three minutes to make the case for their design, then takes questions from the other three. The three questions the team must ask each design: what governs it, what load case would break it, and what does it cost. |
| 30-40 | The team picks one design to carry forward, or a hybrid, and writes the reasoning: what the winner does better, and what it gave up. Named dissent is allowed and is worth marks. |
| 40-48 | Two or three teams present their choice and, more importantly, the argument that produced it. |
| 48-50 | Close. Sheets in. |

## 5 · What is graded

Completion of the one page and participation in the argument, in keeping
with the two-stage lab convention: the individual work is the gate, and the
in-room work is where the learning happens.

| Item | Pts |
|---|---:|
| Doorway measured, with the photograph | 2 |
| Load case stated, with a chosen factor and a reason | 3 |
| One governing calculation, worked, with units | 3 |
| AI use disclosed in the course format | 1 |
| Team sheet: the choice, plus what it gave up (dissent counts) | 1 |
| **Total** | **10** |

## 6 · Bill of materials

Nothing is built in the room, so the only per-team cost is paper. If the
instructor wants a physical anchor for the argument, one of each concept
bought and hung in a doorframe in the lab is about \$60 to \$90 total and
would make the compression-fit-against-bolted argument concrete in a way the
sketches cannot.

| Item | Qty | Est. cost | Notes |
|---|---:|---:|---|
| Commercial compression-fit doorway bar | 1 | \$25 to \$35 | The concept most students will reach for |
| Commercial bolted/bracket bar | 1 | \$30 to \$45 | The one that requires committing to the wall |
| Doorframe mock-up section (2x4 and trim) | 1 | \$15 | So nothing is hung in a real doorway in the building |
| Tape measures | 4 | on hand | |

## 7 · Open questions for the instructor

These are the reasons this is a draft rather than a proposal:

1. **What does it replace?** Lab 14 currently runs showcase part 2 and the P4
   reconciliation finalise, and P4 is due the next day. This option cannot
   simply be added; something moves.
2. **Is 300 lb at two points the right requirement**, or should the number
   come from the student's own body weight with a stated factor? The second
   is a better engineering question and a worse fairness question.
3. **Does anything get built?** Victoria's note says "it's yours to keep at
   the end of the course", which is a strong motivator and a real budget
   line. The version above deliberately does not build, so that the argument
   is about reasoning rather than about who owns a drill.
4. **Where does the AI disclosure sit** relative to the L4 policy? This asks
   for more detail than a normal homework disclosure, on purpose, and that
   should be a deliberate choice rather than a drafting accident.

## 8 · Cross-references

- Source: issue No. 169, notes from a conversation with Victoria.
- Currently scheduled in this slot: [`thursday-labs/lab-14-showcase-fea-wrap.md`](../weeks/week-14/lab-14.md).
- AI-use policy and disclosure format: L4, Fri Sep 11.
- The other ideas in the same conversation, not drafted here: weight-restricted
  design as an FEA exercise, video stabilisation for the showcase footage, and
  the observation that extra credit for reassembly may push teams away from
  complex machines.
