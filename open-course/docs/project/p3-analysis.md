# Project P3: Analysis Plan, Hand Calcs & Preliminary FEA

One submission per team: the analysis plan, hand calculations, and preliminary finite element analysis (FEA) model for one load-bearing component. You idealize the component at Lab 9 (Thu Oct 29) and build the model at Lab 10 (Thu Nov 5). The model does not have to be converged or agree with the hand calculations, but you declare the agreement tolerance before you compare them. The full brief is under P3 in section 6 of the Final Design Project page.

**What to upload (required):** two files. One PDF of [`project/p3-analysis.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/project/p3-analysis.md) from your team repository, filled in, and the preliminary FEA model as a single archive (in Ansys Workbench, File then Archive, which writes a `.wbpz`). Zip the two together if that is easier. Canvas takes files here, not a link to the repository.

**How it is graded (29 points):**

| Element | Pts |
|---|---:|
| Idealization: geometry, supports, and load case, with every simplification stated | 5 |
| Failure-mode hypothesis: at least two modes your component can actually reach, each with the criterion it is checked by and why. Static yielding is always one; eliminating a mode earns the same credit as checking one, if the reason is specific to your component | 4 |
| Hand calculations at the critical section, in the structured problem-solving format throughout, covering the minimum calculation set | 8 |
| Checks: a static factor of safety against yielding or fracture, always, plus the second mode from your hypothesis, each against its own criterion | 5 |
| Sanity and units check, plus a sensitivity check that varies the two inputs with the largest effect over the ranges you stated and reports what each does to n | 3 |
| Preliminary FEA model built at Lab 10: geometry, material with its source, loads and boundary conditions, mesh with element count, and one first-pass result for your quantity of interest | 4 |

**One person submits for the whole team**, and the grade goes to everyone in it, so join your team before you submit.
