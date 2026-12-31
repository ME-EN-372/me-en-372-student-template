# Warm-up: theory review and predictions (10 min; nothing is handed in)

Work these five questions before touching the hardware, in your notes or in
your head. Nothing is graded. The point is to commit to a prediction *before*
you measure: your P-3 pressure guess goes into [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in
your course repository first, and is never revised afterwards.

**P-1.** Write the thin-walled cylinder equations for hoop stress
σ<sub>h</sub> and axial stress σ<sub>a</sub>. Label every symbol. What is the
theoretical ratio σ<sub>h</sub> / σ<sub>a</sub>, and does it depend on the
pressure?

**P-2.** The thin-wall equations are valid when *r* / *t* ≳ 10. For the can
(*r* ≈ 1.3 in, *t* ≈ 0.004 in), compute *r* / *t*. Is the thin-wall
assumption comfortable here, or marginal?

**P-3.** **Predict the pressure.** Write down your guess for the internal
gauge pressure of a room-temperature carbonated can, in psi. (Anchor points:
a car tire is ~32 psi; a road-bike tire is ~90 psi.) There is no wrong
answer. You will check it against your own measurement.

**P-4.** **Strain is not stress.** The gauges measure strain, and the wall is
in *biaxial* plane stress, so each strain feels both stresses through
Poisson's ratio ν:

> ε<sub>h</sub> = (σ<sub>h</sub> − ν σ<sub>a</sub>) / *E*  
> ε<sub>a</sub> = (σ<sub>a</sub> − ν σ<sub>h</sub>) / *E*

Substitute σ<sub>a</sub> = σ<sub>h</sub> / 2 and ν = 0.33 (aluminum) and show
that the predicted **strain** ratio is

> ε<sub>h</sub> / ε<sub>a</sub> = (1 − ν/2) / (1/2 − ν) ≈ **4.9**

, *not* 2.0. Which ratio (strain or stress) should you expect to see raw on
the DAQ screen?

**P-5.** **Sign check.** When you open the tab, pressure drops from *p* to
zero. Will the hoop gauge reading go up or down? By symmetry, what sign do
you expect for the axial gauge?

## What this shows

The 2:1 ratio lives in the **stress** state; the gauges live in the
**strain** state. Getting from one to the other requires plane-stress Hooke's
law. The same σ↔ε bookkeeping you need for every rosette problem and for
Shigley's distortion-energy analysis of biaxial stress ([§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4)). Students who
skip P-4 routinely report "the experiment failed" because they saw 5:1 on the
screen and expected 2:1.

## Reading

- Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) to [§3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4) (pressurized cylinders, thin- and thick-walled).
- Shigley [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) (distortion energy for the biaxial stress state you are about
  to create).
