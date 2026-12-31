# Week 2 Lecture: Internal Loads & Shear-Moment Diagrams; AI in Engineering


## Week 2, Mon Sep 7 to Fri Sep 11

| When | What | Links |
|---|---|---|
| Wed Sep 9, 12:00 to 12:50 pm | L3, Internal loads and shear, moment diagrams | presentation{target="_blank" rel="noopener"}, [\[DEPRECATED\] deck](), [class recording](https://youtu.be/XdYzz7lTZfs) |
| Thu Sep 10, 2:00 or 3:00 pm, your section's slot | Lab 2, Chalk in Torsion, finite element analysis (FEA) vs. Hand Calculation | [tutorial page](../../../lab-02-chalk-torsion/), writeup submission |
| Fri Sep 11, 12:00 to 12:50 pm | L4, AI in engineering practice | presentation{target="_blank" rel="noopener"}, [\[DEPRECATED\] deck](), [class recording](https://youtu.be/oUpiYCdNsQU) |

**Deadlines:** pre-class check-in Wed Sep 9 at 12:00 noon (required); A0 Part 2 Fri Sep 11 at 5:00 pm (required); HW 1 Fri Sep 11 at 5:00 pm (required).
**Also:** Labor Day Mon Sep 7; add/drop deadline Thu Sep 10.


Week 2 has **two** lectures, no class Monday Sep 7 (Labor Day). The
add/drop deadline is Thursday Sep 10.

Working through the L3 presentation, reading the AI-use policy, and submitting
the check-in quiz are required. The hands-on tutorial linked with the demo is
optional. Each lecture has an interactive presentation that opens in a new tab: step through it with the right arrow key, and pause on each question before revealing its answer. The L4 presentation walks through the AI-use policy.
The earlier PowerPoint decks on OneDrive are still linked, marked \[DEPRECATED\].

| Meeting | Date | Topic |
|---|---|---|
| L3 | Wed Sep 9 | Internal loads; shear, moment diagrams (complete single-day treatment) |
| L4 | Fri Sep 11 | **AI-in-engineering discussion** + course AI-use policy · **A0 and HW 1 due 5:00 pm** |

## Pre-class check-in (5 points)

No class Monday, Sep 7 (Labor Day), so the check-in is due as Wednesday's class starts. Work through the L3 presentation and read the AI-use policy section of the syllabus (the L4 presentation walks through it), then answer this quiz by **Wednesday, Sep 9 at 12:00 noon**: ten concept questions from the presentations, plus an ungraded box for the question you want addressed in class. Unlimited attempts before the deadline, highest score kept. The feedback on the concept questions links the Shigley section each came from (the three AI-policy questions point to the syllabus instead). Your two lowest check-in scores are dropped.

## L3: Internal loads & shear, moment diagrams (Wed Sep 9)

Everything you design breaks somewhere inside. This lecture builds the
two diagrams, V(x) and M(x), that locate the critical section of a loaded
member. Complete single-day treatment: cut-and-equilibrium method, the
differential relations (dV/dx = −w, dM/dx = V), and the checks that catch
sign errors. **Singularity functions are not used in this course.** The
lecture opens with a wall-bracket example. The
[foam beam with grid lines](../../../foam-beam-grid/)
activity makes them visible on a small foam block you bend yourself, about
15 minutes.

![Shelf bracket modeled as a cantilever with a 200 N tip load, with its shear diagram (constant +200 N) and moment diagram (largest magnitude, −50 N·m, at the wall)](figures/l3-shelf-bracket-vm.png)

**Before class:**

- Required: read Shigley [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4), p. 92, and [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94; skip §3-3, singularity
  functions. The worked examples and figures in those two sections are
  listed under the presentation below.
- Optional: find one **cantilever** holding something up in your
  apartment or on campus (shelf bracket, coat hook, TV mount, balcony).
  Where is it thickest? Snap a photo. Class on Wed Sep 9 opens with these.

**After class:** HW 1 Problem 5 is a shear, moment problem, apply the
closure checks from the last slide.

**Shigley for this presentation** (each link opens the online reader at that section, which needs your VitalSource access; the section number and page beside it work in any copy):

- [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4), p. 92, Equilibrium and free-body diagrams, with worked [Example 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4/2[data-uuid-b0635ca69905464b94788dd809d7cc5d]/20[data-uuid-57f45d621e40499f94820d799839f12e]/2[data-uuid-7a9429a002504dea83e7d9395313c28a]/1:9[e%203%2C%E2%80%931]), p. 93.
- [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94, Shear force and bending moments in beams. [Figure 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/36[data-uuid-290236abb4fb452fad2e861a94a32512]/4/2[data-uuid-25b57905bbd143b3831680682ea08608]/2[data-uuid-e7625a3206674e99a6b01d4e2e449475]/4/1:13[nti%2Con%20]) (p. 96) is the sign convention for positive internal shear force V and bending moment M, the one the homework and exams use. [Example 3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/2[data-uuid-a90079570a30405e822dd271e8097db0]/1:9[e%203%2C%E2%80%932]) (p. 97) draws V and M for a simply supported beam with two loads, and [Example 3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/58[data-uuid-061259420a1640c0abe0f93dff77df4c]/2[data-uuid-92dfef74510c4d139feeee92e362bb36]/1:9[e%203%2C%E2%80%933]) (p. 99) is a second worked beam. [Figure 3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/6[data-uuid-20d378426fbc4ca59e00c6fdc5aabe6e]/4/2[data-uuid-9bc3ff66a9b946599c903364731dc412]/4[data-uuid-66d0430f16ab4f05a15474ba36d7bc7a]/2[data-uuid-007edcb218e3428d88c502471629aad7]/3:16[gra%2Cm%5E%3B]) (p. 97) stacks the loading, shear-force and bending-moment diagrams, and Equations 3-4 and 3-5 are the load, shear and moment relations. Skip §3-3, singularity functions.
- The course's own sign-convention page works four beams the same way, one of them [Example 3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/2[data-uuid-a90079570a30405e822dd271e8097db0]/1:9[e%203%2C%E2%80%932]) (p. 97) with the book's numbers.

<p style="margin:1em 0 0.4em"><strong>Open the L3 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L3 presentation assignment instead.

[\[DEPRECATED\] L3 deck (PowerPoint, OneDrive)]()

## L4: AI in engineering practice (Fri Sep 11)

A discussion period, not a lecture, held the day you turn in A0, so
everyone arrives having already made a first `@claude` ping. We debrief
those experiences, look at what the evidence says large language models can
and can't do in mechanical engineering, and walk through the course AI-use
policy as the syllabus states it: Exams 1, 2, and 3 and the oral defense are
closed-AI and proctored; the design project is open-AI under an **Adopt**
posture, which means you independently validate every calculation the AI
produces and document each substantive interaction in an **AI Use
Statement** appendix; and the disclosure rule, that it is never a violation
to disclose AI use and always a violation to use AI on an open-AI task
without disclosing it.

**Before class:**

- Required: read the AI-use policy section of the
  syllabus and the
  AI Use Policy page. The
  syllabus section is what the quiz questions on AI use are drawn from.
- Optional, and it makes the discussion better: bring one example where an
  AI tool **helped** you and one where it **misled** you. Your A0 ping
  counts.

**Due Friday 5:00 pm:** Assignment 0 (GitHub + `@claude` onboarding) and
Homework 1. The HW 1 self-grading guide releases on Canvas after the
deadline.

The L4 presentation walks through the AI-use policy, and how to check an AI tool's answer, before the discussion:

<p style="margin:1em 0 0.4em"><strong>Open the L4 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L4 presentation assignment instead.

Come having read the AI-use policy and having made your A0 `@claude` ping; the
class period is a discussion the instructor leads, with no worked problems.

## Looking ahead

- **Thu Sep 10 (Lab 2):** first real finite-element modeling session: the chalk stick
  from class, built in Ansys and twisted, to see the 45 degree principal stresses that
  explain the spiral break; the Lab 2 writeup assigned.
- **Mon Sep 14 (L5):** bending stress, the moment diagram becomes σ.
- **Project:** the Deseret Industries visit window is open through
  **Sep 19**: schedule your team's trip with the product-selection
  criteria sheet in hand.

---

## Instructor materials

*The PowerPoint decks on OneDrive are \[DEPRECATED\] (all 40
links in `onedrive-ppt-links.md`); each
lecture's pre-class material is its interactive presentation, with ids in
`slides/README.md`. The retired
markdown decks in this folder are kept as the content source of record
(see `lecture-slides-context.md`); figures
regenerate via [`figures/make_figures.py`](figures/make_figures.py).*
