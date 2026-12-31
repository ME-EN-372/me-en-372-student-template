# Log the comparison (30-35 min)

9. Enter the first **finite element analysis (FEA) vs. hand-calc comparison** in the log. Before you compute anything, check that the two sides are the same quantity:

    - Same **component of stress or displacement** (a nominal beam stress, a Kt-corrected surface stress, an averaged nodal stress and a nodal maximum are four different numbers, not four estimates of one number).
    - Same **location**, a named section or point, not "the critical region".
    - Same **units**.
    - If your hand calc applied a Kt and your FEA resolves the feature with a real radius, the FEA value already contains the concentration. Do not apply Kt twice.

    Then compute

    $$\Delta_\% = 100 \times \frac{Q_{FEA} - Q_{hand}}{|Q_{hand}|}$$

    A **positive** Δ means the FEA magnitude is higher. If Q_hand is zero or near zero the percentage is undefined or meaningless: report the absolute difference with its units and say that is what you did. Name one candidate cause if |Δ| is more than about 25% (BC mismatch, Kt handled in both places or neither, load distribution, singularity, unit error). Pick the front-runner; do not resolve it in this session.
10. Log the same row in your team's checkpoint file: component, checkpoint quantity, converged? (Y/N/singular), Δ%. At about :31 the instructor asks around the room; say your Δ% and your front-runner cause aloud. (Full discussion waits for Lab 14. This is a snapshot.)
11. **Individual exit question (:33 to :35, no discussion):** answer it on the Canvas lab writeup submission, then go back to the model.
