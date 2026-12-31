# Lab 5 Key: Mesh Convergence, the Notched Rod and the Divergent Corner (Th Oct 1)

**Student sheet:** [`../lab-05-mesh-convergence.md`](lab-5.md)
**Deliverable:** three screenshots and two sentences in `labs/lab-05/README.md`, in
each student's own repository; the Canvas Lab 5 submission is the link to that
folder and nothing else. Due Wed Oct 7, 5:00 pm Mountain Time. 10 points, graded for
accuracy; no extra credit. The last 12 min of the session are for finishing and
committing.

**Version 2.1 (instructor decisions of 2026-09-26).** The lab follows Holden's
walkthrough, [*Lab 5 (Craig Test)*](https://youtu.be/tsPnQYCChC4): stage A is dropped,
the deliverable is the three screenshots the video asks for plus two sentences, and
the setup is the video's (10 kN and a Fixed Support on the rod; 1 000 N and Equivalent
Stress on the beams' corner edges; the Convergence object at 2 %, with no manual mesh
ladder). Version 2.0 of this key, with its four-rung ladders and a chart read of 1.75
that three independent solves contradicted, is in git history.

## Model answers

**Screenshot 1, the rod's Convergence History.** A rising history that meets the
2 % criterion within five loops. Holden's run: **73.825 MPa** on the last loop.

**Screenshot 2, the rod's contour.** The peak sits at the groove root, the rest of the
rod near the shank's nominal, legend readable, the whole rod in frame.

**Screenshot 3, the beams' Convergence History.** The peak rises at every loop and
the object runs out of loops without meeting 2 %.

**Sentence 1.** $\sigma_{nom}$ = 10 000 N / (π × (20 mm)² / 4) = **31.8 MPa** on the
net section; $K_t$ = 73.8 / 31.8 = **2.32**, against a Figure A-15-13 read of about
**2.2** at $r/d$ = 0.10, $D/d$ = 1.2: about 5 % high. Two independent solves at
30 kN gave 2.333; $K_t$ is a ratio, so the load does not change it. Accept 2.2 to 2.4
from the model and 2.1 to 2.3 from the chart.

**Sentence 2.** A sharp inside corner has no radius, and linear elasticity predicts an
infinite stress there, so every refinement reports a higher peak and the history
never settles. A real part has a fillet, which makes the peak finite and lets it
converge.

## Grading guide (10 pts; accuracy, no extra credit)

| Item | Pts | Full marks |
|---|---:|---|
| The rod: convergence and $K_t$ | 5 | Screenshot 1 converged at 2 %; sentence 1 gives a net-section $K_t$ of 2.2 to 2.4 against the chart, with the percent difference |
| The rod: contour | 2 | Screenshot 2 shows the peak at the groove root, legend readable |
| The beams: the singularity | 3 | Screenshot 3 climbs at every loop; sentence 2 names the infinite exact stress at a sharp corner and a fillet as the fix |

**Common errors.** A $K_t$ near 3.3 divides by the gross section (22.1 MPa on the
Ø24 mm shank) instead of the net. A low $K_t$ usually means the result was left on
All Bodies or the loop stopped early. A "converged" corner means the result was not
scoped to the corner edges, or was scoped to a face a few elements away; ask to see
the scoping before accepting it.

## Sources

The recording, transcribed and mapped onto the steps:
`../../../docs/fea/lab05-ta-test-run-transcript.md`.
The reference solves: `../../../docs/fea/lab05-convergence-video-and-reference-solve.md`.
