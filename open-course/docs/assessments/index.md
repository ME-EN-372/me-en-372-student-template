# Exams

The course has three exams. This page gives the format, length and coverage
of Exam 1 and Exam 2, with a practice exam and key for each; the third exam,
at the end of the semester, is not part of the open course. The exam days
are on the [Week 6](../weeks/week-06/index.md) and
[Week 12](../weeks/week-12/index.md) pages, and the exams' weight in the
grade is in the [syllabus](../course/syllabus.md).

| | Exam 1 | Exam 2 |
|---|---|---|
| Follows | the review in L13 ([Week 5](../weeks/week-05/index.md)) | the review in L32 ([Week 12](../weeks/week-12/index.md)) |
| Where and how long | in class, 50 minutes, plus a take-home part | a testing center, 3 hours |
| Format | in class (70 points): six multiple-choice questions and two of five problems, which you choose; take-home (30 points, 10 for each problem): the other three problems | multiple-choice questions and worked problems, all of which you answer |
| Coverage | the Exam 1 rows of the table below | cumulative: every row below |
| Practice | [practice exam](exam-1-practice.md) and [key](exam-1-practice-key.md) | [practice exam](exam-2-practice.md) and [key](exam-2-practice-key.md) |

**What you may use.** On the proctored parts: a calculator without a
computer algebra system, one page of your own notes (one side of a
letter-size sheet), and the [equation sheet](equation-sheet.md), which is
handed out. Problems give every other value they need. No AI tools; the
take-home part of Exam 1 allows your textbook, your notes and Claude through
`@claude` in your own course repository, as the
[AI-use policy](../course/ai-use-policy.md) says.

**How long the practice exams take.** Every question and problem carries a
time estimate. For Exam 1, the six questions and any two problems take 30 to
36 minutes of the 50, and the other three, 30 to 36 minutes, are the
take-home part. The Exam 2 practice exam takes about 118 minutes of the 3
hours. [check_exams.py](checks/check_exams.py) sums the estimates and
recomputes every number in the practice exams and keys.

**How the exams are graded.** By the course format, so the process carries
most of the credit: a sketch or free-body diagram, the assumptions, the
equations in symbols before numbers, the result with units, and a sanity
check. The open copy does not record how the 70 in-class points of Exam 1
divide between the six questions and the two problems, or the points of
each item on Exam 2; the instructor who gives the exam sets them, so the
practice exams give times instead of points.

## Coverage

Each topic, the lectures that teach it, and the homework and labs that
practice it. Nothing else is on the exams. Every lecture is linked from its
week page.

| Topic | Exam | Lectures | Homework | Labs |
|---|---|---|---|---|
| Factor of safety and design factor | 1 and 2 | L1 ([Week 1](../weeks/week-01/index.md)) | 1 | |
| Free-body diagrams, reactions, shear and moment diagrams | 1 and 2 | L3 ([Week 2](../weeks/week-02/l3-internal-loads.md)) | 1, 2 | |
| Axial stress, torsional stress and angle of twist | 1 and 2 | L2 ([Week 1](../weeks/week-01/index.md)) | 1, 3 | [Lab 2](../weeks/week-02/lab-2.md) |
| Plane stress, stress transformation and Mohr's circle | 1 and 2 | L2 ([Week 1](../weeks/week-01/index.md)) | 1, 3 | [Lab 2](../weeks/week-02/lab-2.md) |
| Bending stress | 1 and 2 | L5 ([Week 3](../weeks/week-03/index.md)) | 2, 4 | Lab 3 ([Week 3](../weeks/week-03/index.md)) |
| Transverse shear stress | 1 and 2 | L6 ([Week 3](../weeks/week-03/index.md)) | 2 | Lab 3 ([Week 3](../weeks/week-03/index.md)) |
| Deflection by integration | 1 and 2 | L11 ([Week 5](../weeks/week-05/index.md)) | 4 | |
| Deflection by superposition of beam cases | 1 and 2 | L11, L12 ([Week 5](../weeks/week-05/index.md)), L14 ([Week 6](../weeks/week-06/index.md)) | 4, 5 | |
| Stress concentration factor $K_t$ | 2 | L7 ([Week 3](../weeks/week-03/index.md)) | 3 | Lab 5 ([Week 5](../weeks/week-05/index.md)), Lab 8 ([Week 8](../weeks/week-08/index.md)) |
| Combined loading, the critical point, three-dimensional stress and Mohr's circle | 2 | L8, L9, L10 ([Week 4](../weeks/week-04/index.md)), L14 ([Week 6](../weeks/week-06/index.md)) | 3, 5 | |
| Von Mises stress | 2 | L16 ([Week 6](../weeks/week-06/index.md)) | 5 | |
| Static failure of ductile materials: maximum shear stress and distortion energy | 2 | L17, L19 ([Week 7](../weeks/week-07/index.md)) | 6 | |
| Static failure of brittle materials: Coulomb-Mohr and modified Mohr | 2 | L18, L19 ([Week 7](../weeks/week-07/index.md)) | 6 | |
| Fatigue: the S-N diagram, endurance limit and Marin factors | 2 | L20, L21 ([Week 8](../weeks/week-08/index.md)) | 7 | |
| Notch sensitivity and the fatigue factor $K_f$ | 2 | L21 ([Week 8](../weeks/week-08/index.md)) | 7, 8 | Lab 8 ([Week 8](../weeks/week-08/index.md)) |
| Fluctuating stresses and the modified Goodman line | 2 | L22 ([Week 8](../weeks/week-08/index.md)) | 7, 8, 9 | |
| Combined loading in fatigue, and shafts | 2 | L23, L24 ([Week 9](../weeks/week-09/index.md)) | 8 | |
| Cumulative damage and Miner's rule | 2 | L25 ([Week 9](../weeks/week-09/index.md)) | 8 | |
| Thin-walled and thick-walled pressure vessels | 2 | L27, L28 ([Week 10](../weeks/week-10/index.md)) | 9 | Lab 11 ([Week 11](../weeks/week-11/index.md)) |
| Press and shrink fits | 2 | L29 ([Week 11](../weeks/week-11/index.md)) | 10 | Lab 11 ([Week 11](../weeks/week-11/index.md)) |
| Curved beams | 2 | L30 ([Week 11](../weeks/week-11/index.md)) | 10 | |

Taught before an exam but not on it: statically indeterminate members (L15,
Week 6), reliability (L26, Week 10), and threads and preload (L31, Week 11),
which start the bolted joints that L33 and L34 finish after Exam 2.

## Rubrics

- [How homework is graded](rubrics/homework-grading-rubric.md)
- [How the pre-class check-ins work](rubrics/preparation-check-in-rubric.md)
- [Every rubric in the course](rubrics/README.md)
