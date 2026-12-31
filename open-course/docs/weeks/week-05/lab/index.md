# Week 5 Lab (Lab 5)

**Thursday, Oct 1**

**Lab 5: Mesh Convergence: the Notched Rod, and the Corner That Never Converges**

By the end of the session you should be able to:

- Use the Ansys **Convergence** object to refine the mesh for you, and read the history it draws.
- Compute a stress-concentration factor from a model, $K_t = \sigma_{max} / \sigma_{nom}$, using the net-section nominal stress, and compare it with the Shigley chart.
- Recognize a stress singularity from a refinement history that never settles, and name the fix.

## The instructions are on the course website

**[Open the Lab 5 tutorial](../../../lab-05-mesh-convergence/)**. That page has the full procedure: the step-by-step click path, the data tables to fill in, and the analysis questions.

Read it before your section meets. Nothing is due before the session.

**Deliverable:** **three screenshots and two sentences** in [`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md); each student commits their own, in their own repository, and pastes the link to that folder on the Canvas Lab 5 submission. Due Wed Oct 7, 5:00 pm Mountain Time

**Start files:** [`lab05-notched-rod.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-notched-rod.step), [`lab05-perpendicular-beams.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-perpendicular-beams.step) and [`lab05-tee-fillet.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab05-tee-fillet.step), in `labs/geometry/` of your course repository

## Finishing the lab

This Canvas item is the lab writeup submission. It asks for the link to the `labs/lab-05` folder in your own repository, which holds **three screenshots and two sentences** in [`labs/lab-05/README.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/lab-05/README.md). Everything is graded from what is at that link, and nothing else is asked for.

Submit it from a lab machine before you leave, or later from anywhere. **The lab is not finished until it is submitted.**

| What it is worth | Pts |
|---|---:|
| The rod: Screenshot 1 converged at 1%, and a $K_t$ within about 10% of the chart, stated with its percent difference | 5 |
| The rod: Screenshot 2, the peak at the groove with a readable legend | 2 |
| The beams: Screenshot 3 climbing at every loop, and a correct reason with the fix | 3 |
| Extra credit: the two extra-credit screenshots, the beams' refined corner and a sharp corner of your own | +3 |

The link is the submission: every row is graded from the folder it opens, so check that it opens before you submit.

**Points are for accuracy and thoroughness**, judged on merit against the table above, and you can resubmit as many times as you like before it is graded.

The form ends with a feedback box about the lab, like the ones on the pre-class check-ins and the class questions. It is optional and not graded, and the teaching team reads it.
