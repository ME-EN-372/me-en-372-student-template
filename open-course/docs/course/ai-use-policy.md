# AI-Use Policy for Summative Assessments: ME EN 372 (DRAFT v0.1)

> Applies to every assessment in this folder. The framework used is the
> **AAAE** model (Against / Avoid / Adopt / Explore) of Khlaif et al.
> 2025. The instructor of
> record should publish this on the syllabus on day 1 and reference it
> from every assignment prompt.

## 1. Per-assessment policy

| Assessment | AAAE category | What students may do | What students may not do |
|---|---|---|---|
| Exam 1 in class, Exams 2 and 3 (in the lab or classroom, proctored) | **Against** | Bring one student-prepared single-sided 8.5×11 reference sheet and the formula sheet handed out for that exam (the Exam 1 formula sheet, or the Exam 2 and 3 formula sheet); use a non-CAS calculator. Exam 3 is a paper exam with no finite element analysis (FEA) or computer portion. | Use any LLM, AI assistant, web search, phone, smartwatch, or shared note. Communicate with anyone other than the proctor. |
| Exam 1 take-home (Thu Oct 8, 4:00 pm to Sat Oct 10, 7:00 pm) | **Adopt**, through one channel | Use your textbook, your notes (your single-sided page of notes, your homework, in-class notes, and the practice exam) and the Exam 1 formula sheet, and Claude through `@claude` comments on issues in your own course repository. Those issues are your record of AI use for the take-home, with nothing to link when you submit. | Use any other AI tool or web search, or get help from another person, classmates included, before the window closes. |
| Design project, research, ideation, brainstorming | **Explore** | Use any LLM (ChatGPT, Copilot, Claude, Gemini, etc.) to brainstorm, summarize literature, generate analogies and counter-examples, or critique your own draft. | Submit AI text or AI figures as your own without disclosure. |
| Design project, engineering analysis (FBDs, calculations, FEA setup) | **Adopt** | Use AI to *suggest* free-body diagrams, equation forms, FEA mesh strategy, or to *check* your hand calculation. You **must** then independently re-derive, re-compute and validate. The AI-use appendix must show the prompt, the AI output, and your validation. | Submit AI-generated calculations without independent re-derivation, units check, sanity check, and validation against a hand calculation or analytic limit. |
| Design project, written report | **Adopt** | Use AI for grammar, structure suggestions, or to draft an outline you then rewrite. Use AI to generate alternative phrasings of one paragraph at a time. | Submit AI-generated paragraphs verbatim. Use AI to fabricate citations. Use AI to generate the abstract, the discussion section, or the conclusions. |
| Design project, figures, plots, computer-aided design (CAD) | **Adopt** | Use AI to suggest plot styles or to write boilerplate matplotlib / SolidWorks-API code. | Submit AI-generated images or schematics as your own engineering figures (this is the same standard as for any external image, caption + citation required). |
| Oral defense | **Against** | Bring printed copies of your project deliverables. | Use any device or notes other than the printed deliverables. |

## 2. Required AI-use appendix (Adopt-category items only)

Every Adopt-category submission must include an appendix titled
**"AI Use Statement"** with one row per substantive AI interaction:

| # | Tool & version | Prompt (verbatim) | Output used | What I changed / validated | Why I accepted / rejected it |
|---|---|---|---|---|---|

This is the **product, process** assessment approach of Alkouk &
Khlaif (2024). The rubric in
`final-design-project.md` allocates 3 of 100 points to the quality of
this appendix.

## 3. Disclosure rules

1. **Default-on disclosure.** It is *never* a violation to disclose AI
   use. It is *always* a violation to use AI in an Adopt-category task
   without disclosing it. On the Exam 1 take-home, your `@claude` issues in
   your own repository are the disclosure: Claude there is the one AI tool
   allowed, and any other AI tool, web search or person's help on the
   take-home counts the same as AI use during a proctored exam.
2. **No AI in Against-category tasks, period.** Discovery of AI use
   during a proctored exam or oral defense is treated as an Honor
   Code violation under BYU policy (CES Honor Code §"Academic
   Honesty"). I consult the Office of Student Success before filing
   anything.
3. **Citation hygiene.** AI is *not* an acceptable citation. If AI
   surfaced a real source, the student must read that source and cite
   the source itself. Fabricated citations are treated as research
   misconduct.

## 4. Why this policy is shaped this way

A summary of the empirical reasoning, with full citations in
`references.md`:

- **Numerical mechanical-engineering problems are exactly where LLMs
  are weakest** (≈ 24% accuracy in Akolekar 2025, with frequent
  arithmetic and unit errors). Exams that require intermediate steps,
  unit checks, and assumption justification therefore both *teach
  better* and *discriminate against* unaided AI use.
- **Multimodal items are AI-resistant** (Frenkel 2023). Every exam in
  this folder requires interpretation of at least one figure that is
  not available online.
- **Under-specified items are AI-resistant** (Pursnani 2023). Every
  exam in this folder includes at least one item whose problem
  statement intentionally omits a property and requires the student
  to declare an assumption.
- **Exam 1 Part D opens one logged AI channel on purpose** (instructor,
  2026-09-24; Part D was shelved on 2026-10-02 and the take-home of the three
  uncircled bank problems took its window and its one channel, see
  `exam-1-split-context.md`). Part 1 certifies the unaided skills (free bodies, shear and
  moment, deflection) in a proctored room; Part D is the under-specified
  redesign, graded on the declared assumption and the trade-off, which help
  checking a number does not supply. Qi et al. (2024) ran the same two-part
  split in a mechanics of materials class: final exam 73.0% against 66.1%
  for the traditional-exam cohort, and 70 of 95 students preferred it. One
  course-provided channel gives every student the same tool at no cost and a
  thread the grader can read; the SAGE framework (Elkhodr and Gide 2026)
  treats such a log as corroboration and a proctored task, here Part 1 and
  the oral defense, as direct assurance. Part D's six parameter sets keyed to
  the BYU ID follow Duan et al. (2024). The full citations and the literature
  synthesis behind this are listed in `references.md`, section 2.
- **Allowing AI for ideation and analysis-with-validation actually
  improves outcomes** (Narayan 2024 reports an 11.1% GPA improvement
  when AI-assisted study is paired with proctored finals). The Adopt
  posture for the project captures this benefit without compromising
  the Against posture for exams.

## 5. The policy in one paragraph

This course uses a layered AI policy. Exams 1, 2, and 3 are closed-AI,
closed-internet, and proctored, with one exception: the Exam 1 take-home, open
from 4:00 pm Thursday, October 8 to 7:00 pm Saturday, October 10, allows Claude
through `@claude` comments in your own course repository and nothing else. Bringing or using any AI tool during a
proctored exam is an Honor Code violation. The semester design project is open-AI
under the "Adopt" posture: you may use any tool you like for engineering
analysis, plotting, and drafting, but you must (1) independently validate
every calculation the AI produces, and (2) include an "AI Use Statement"
appendix in your final report. The oral defense of the project is closed-AI.
The sections above are the full policy and the reasons behind it.
