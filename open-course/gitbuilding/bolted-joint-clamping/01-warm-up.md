# Warm-up: theory and predictions (before class; nothing is handed in)

Work these five questions before class, in your notes or in your head. Nothing
is handed in and nothing is graded. The goal is a committed prediction you can
check against your own data: your P-3 clamping force goes into
[`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository before the first wrench
click, and is never revised afterwards.

**P-1.** Write the torque, tension relation *T* = *K F*<sub>i</sub> *d* and
label every symbol with units. Why is *K* dimensionless?

**P-2.** All test bolts are **1/4-20 UNC** (*d* = 0.25 in, tensile-stress
area *A*<sub>t</sub> = 0.0318 in²). Compute the **proof load**
*F*<sub>p</sub> = *A*<sub>t</sub> *S*<sub>p</sub> for:

| Bolt | Proof strength *S*<sub>p</sub> | *F*<sub>p</sub> (lbf) |
|---|---:|---:|
| Grade 5 | 85 000 psi | |
| Grade 8 | 120 000 psi | |

**P-3.** **Predict the clamping force** for each planned test, using the
dry-steel textbook value *K* = 0.20. Convert torque to lb·in first
(1 ft·lb = 12 lb·in), then *F*<sub>i</sub> = *T* / (*K d*):

| Test torque | *T* (lb·in) | Predicted *F*<sub>i</sub> (lbf) | % of Grade 5 *F*<sub>p</sub> | % of Grade 8 *F*<sub>p</sub> |
|---:|---:|---:|---:|---:|
| 6 ft·lb | 72 | | | |
| 8 ft·lb | 96 | | | |

Note something surprising: the predicted force is the **same for both
grades**. Grade sets how much preload the bolt can *survive*, not how much a
given torque *delivers*.

**P-4.** **The lubrication trap.** Repeat the 8 ft·lb prediction with a
lubricated *K* = 0.15. By what percentage did the delivered preload rise for
the *same wrench click*? If an assembler lubricates threads without the
drawing being re-specified, what fraction of Grade 5 proof load are they now
applying?

**P-5.** Shigley's recommended preload for a **nonpermanent connection**, one
you expect to take apart and reuse, is
*F*<sub>i</sub> = 0.75 *F*<sub>p</sub> ([§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4)). For the Grade 8 bolt with dry
threads, what wrench torque (in ft·lb) does that correspond to? This is the
number a drawing note like "TORQUE TO XX FT-LB" encodes.

## What this shows

The entire torque-tension chain, strength from the grade marking, area from
the thread designation, preload from the torque spec, and the friction factor
in between, is Shigley [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4) to [§8-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2[data-uuid-f1044231a6fc4e6b95ca545ae43686b8]) compressed into one line of algebra.
Every prediction here takes under a minute, which is exactly why bolted-joint
specs are done by calculation and *verified* by instrumented tests like
today's, not the other way around.

## Reading

- Shigley [§8-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4) to [§8-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/304[data-uuid-fceb5f06e1a04d079af2188b30562545]!/4) (thread standards and definitions, where
  *A*<sub>t</sub> comes from).
- Shigley [§8-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4) to [§8-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/314[data-uuid-311e31e17819488b96c91aec7925a719]!/4) (bolt strength, tension joints, preload
  recommendations).
- Shigley [§8-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2[data-uuid-f1044231a6fc4e6b95ca545ae43686b8]) and Table 8-15 (torque, tension relation and *K* values).
