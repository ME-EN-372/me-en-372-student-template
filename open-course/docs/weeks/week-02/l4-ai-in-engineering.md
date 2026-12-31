# L4: AI in engineering practice

**Pre-class (required):** read the course
[AI-use policy](../../course/ai-use-policy.md) and step through the
[L4 presentation](slides/l4-ai-in-engineering-pre-class.html){target=_blank}.
The class meeting is a discussion: bring one case where an AI tool helped you
and one where it misled you (optional, and it makes the discussion better).

The policy page says which course work allows AI tools, how you record their
use, and how disclosure works. This page does not repeat it; read it there.

## Checking a tool's answer against a hand calculation

On work where the policy allows AI tools, the habit that matters is to work
the problem, or a simpler case of it, yourself, and compare.

**Example.** A monitor arm clamps to the edge of a desk and holds a 6.0 kg
monitor 0.40 m out from the clamp. You ask an AI tool for the bending moment
the arm puts on the clamp, and it answers 2.4 N m.

Treat the arm as a cantilever fixed at the clamp, with the monitor's weight as
a point force at its end (the arm's own weight left out). The moment at the
fixed end is the force times its distance from the clamp:

$$
W = m g = (6.0\ \text{kg})(9.81\ \text{m/s}^2) = 58.86\ \text{N}
$$

$$
M = W l = (58.86\ \text{N})(0.40\ \text{m}) = 23.5\ \text{N m}
$$

Here $m$ is the monitor's mass, $g$ the acceleration of gravity, $W$ the
monitor's weight, $l$ its horizontal distance from the clamp and $M$ the moment at the
clamp. The tool's answer is too small by a factor of $g$, about 9.8: $6.0 \times 0.40 = 2.4$, so
it multiplied the mass in kilograms by the distance, as if 6.0 kg were 6.0 N.
Two quick checks catch it without the full calculation. The units: kg times m
is not N m. The size: holding a 6 kg bag at arm's length is hard work, which
is tens of newton meters, not two.

The same cut-and-balance step is Lecture 3's
([L3 page](l3-internal-loads.md)): the moment at a cantilever's support is
the largest in the arm, so the clamp is the critical section.

## Shigley

Optional: [§1-4, p. 8][S1-4], on design tools and resources, and
[§1-5, p. 9][S1-5], on the design engineer's professional responsibilities.

<!-- shigley-links -->
[S1-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/40[data-uuid-02be862b1f82472b8ca9a9811285478b]!/4
[S1-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/42[data-uuid-bf486003fd774fb2bde2ebc4f4feff5f]!/4/2[data-uuid-d2fec8d9c23f4721b46a8fa419b928f4]/4[data-uuid-c7fc2109abf941c1ac825decd6997aea]/1:780[ty%20%2Cof%20]
