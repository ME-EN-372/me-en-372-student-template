[paper clips]:Parts.yaml#PaperClips
[protractor]:Parts.yaml#Protractor
[tally sheet]:Parts.yaml#TallySheet

# Paper Clip Fatigue: Bend Amplitude and Cycles to Failure

**Course:** ME EN 372, Machine Design  
**Activity:** 2.1 · Builds: stress and fatigue-life analysis · Shigley [§6-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4), p. 298, to [§6-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4), p. 316 (S-N curve, endurance limit) and [§6-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4), p. 339 (Goodman)  
**Scheduled:** lecture demonstration in L20, L21 and L26, the fatigue unit, Oct 19 to Nov 2, 2026. Run at L20 or L21, the mean-stress question A-5 is a preview: Goodman is taught in L22.  
**Duration:** 35 min of class time. The four pages below total 25 min of student work; the other 10 min is the instructor demonstration of the unfold and the bend convention, tray distribution, and collection at the end.  
**Group size:** pairs (a section of ~90 students is ~45 pairs)

## Background: why fatigue is different

A part can carry a single application of a load without breaking and still
fail after **thousands of repetitions** of a load well below that. That is
**fatigue**, and it is the most common failure mode of real
machine components. Fatigue failure is progressive (a crack initiates, grows a
little on every cycle, then the remaining section fractures suddenly) and it is
**statistical**: nominally identical specimens under identical loading fail at
very different cycle counts.

You will see both facts directly. Each pair repeatedly bends
[paper clips]{Qty: '3 per pair', Cat: part} through a controlled angle while
counting cycles to failure, then the whole class pools its data into a plot of
**bend amplitude versus cycles to failure** *N*. That plot has the shape of the
**S-N curve** that anchors every fatigue calculation in Shigley
[Chapter 6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4),
and it is not one: a real S-N curve controls *stress* amplitude on a specimen
that stays elastic, and nothing here measures stress. Keeping that distinction
straight is part of the activity.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/CvHX7l5nPj4" title="Metal Fatigue failure demo using paper clip" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Metal Fatigue failure demo using paper clip](https://www.youtube.com/watch?v=CvHX7l5nPj4). Anand Vyas.* The identical demo, start to finish: a wire that easily carries a large static load fails after a handful of reversed bends. That gap, strong under one load, broken under many smaller ones, is the whole point of Shigley Ch. 6.

### More on this

- [Understanding Fatigue Failure and S-N Curves](https://www.youtube.com/watch?v=o-6V_JoRX1g). The Efficient Engineer: the S-N curve and endurance limit you will plot from class data.
- [Rotating Beam Fatigue Test Demonstration](https://www.youtube.com/watch?v=8riQ9Zt5UWg). ADMET Testing Systems: the lab machine that produces a real S-N curve.
- [Why You Wouldn't Want to Fly The First Jet Airliner](https://www.youtube.com/watch?v=v0Cg2ZeYa5E). Mustard: the de Havilland Comet, fatigue cracking from a window corner (L21).


## What you will build / measure

You will measure **cycles to failure** *N* for paper-clip specimens bent at
two or three controlled amplitudes (set against a
[protractor]{Qty: '1 per pair', Cat: tool}), record every specimen on a
[tally sheet]{Qty: '1 per pair', Cat: tool}, and pool the class data into an
amplitude-vs-log *N* plot. The learning goal: see with your own hands that
(a) larger amplitude means shorter life, (b) the life axis only makes sense on
a **log scale**, and (c) scatter is not experimental sloppiness. It is
intrinsic to fatigue, which is why design carries a reliability factor
(Shigley's *k*<sub>e</sub>).

> **The S-N relationship (finite-life regime):**  *S*<sub>f</sub> = *a N*<sup>*b*</sup>  
> where:
> - *S*<sub>f</sub> = fully reversed stress amplitude the specimen survives for *N* cycles (stress units, psi or MPa, used consistently)
> - *N* = number of cycles to failure (dimensionless, so *a* carries the stress units)
> - *a*, *b* = curve-fit constants (Shigley [§6-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4), p. 316; *b* is negative: more stress, fewer cycles)
>
> **What this activity does and does not establish.** Your paper clip bends far
> past yield, so this test lives in the **low-cycle** regime, where life is
> governed by plastic strain per cycle rather than by elastic stress. Bend
> angle is not *S*<sub>f</sub>: the local bend radius, the exact hinge
> location, and cyclic hardening all move between specimens, so halving the
> angle does not halve the stress. What you can take from the data is the
> *shape* of the trend (amplitude up, log-life down) and the size of the
> scatter. What you cannot take from it is a value of *a*, a value of *b*, an
> endurance limit, or any mean-stress conclusion. Those need controlled stress
> amplitude on a specimen that stays elastic.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 4 of the [everyday-examples guide](../everyday-examples/#4-fatigue-failure-and-stress-concentrations) collects the ones you already own: fatigue failure and stress concentrations. Photograph what you find and bring it to class.

The same physics turns up in more than one of the course's case studies: **United 232**, a fan disk that carried a manufacturing defect for seventeen years before it broke apart; **the de Havilland Comet**, fuselages that cracked from the corners of nearly square windows. When we get to them, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-predict.md){step}
2. [.](02-bend-and-count.md){step}
3. [.](03-pool-class-data.md){step}
4. [.](04-analysis.md){step}
