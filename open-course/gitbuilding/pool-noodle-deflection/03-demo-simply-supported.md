[pool noodle]:Parts.yaml#PoolNoodle
[known weight]:Parts.yaml#KnownWeight
[binder clip]:Parts.yaml#BinderClip
[12-inch ruler]:Parts.yaml#Ruler12in

# Demo 2: Simply supported with center load (3 min)

1. **Build the supports.** Rest a fresh full-length [pool noodle]{Qty: 1,
   Cat: part} across the gap between two desks (or across two stacks of
   textbooks of equal height). Do **not** tape the ends down, each end must
   be free to rotate and (slightly) slide. Set the clear span *L* to
   **40 in** so it matches the cantilever, and measure it.
2. **Record the zero, then load it.** Read the unloaded midspan height
   against the [12-inch ruler]{Qty: 1, Cat: tool} on its fixed reference.
   Then clip a
   [binder clip]{Qty: 1, Cat: tool} at midspan, hang one water bottle
   ([known weight]{Qty: 1, Cat: part}), wait the same 30 seconds as in
   Demo 1, and read again; the deflection is the difference.
3. **Observe against predictions.** Point out the two features that
   distinguish this from the cantilever: the ends now **rotate visibly**
   (nonzero slope at a simple support. Watch the outermost tape rings tilt),
   and the maximum deflection is at **midspan**, where the moment
   $M = P L/4$ peaks. The whole curve is a single sag with **no inflection
   point**, curvature is the same sign everywhere between the supports.
4. **Head-to-head stiffness comparison.** Take the midspan deflection from
   step 2 (loaded reading minus the zero), then answer this before reading on:
   same noodle, same bottle, same 40 in span as the cantilever, why is this
   deflection so much smaller?

## Record

| Configuration | Span *L* | Load *P* | Max deflection δ | Where is $\delta_{\max}$? | End slope ≈ 0? |
|---|---|---|---|---|---|
| Cantilever (from Demo 1) | ______ in | 1 bottle | ______ in | tip | fixed end: yes |
| Simply supported | ______ in | 1 bottle | ______ in | ______ | ______ |

> **What this shows:** for a center load on a simple span,
> $\delta_{\max} = \dfrac{P L^3}{48 E I}$ (Table A-9, case 5), versus
> $\dfrac{P L^3}{3 E I}$ for the cantilever. Same *P*, *L*, *E*, *I*, but the
> simply supported beam deflects **16× less**, purely because of the boundary
> conditions.
>
> It is tempting to credit that to the peak moment, which does drop by 4×
> ($P L/4$ at midspan against $P L$ at the cantilever wall), but 4 is not 16
> and the peak alone is not what sets deflection. Deflection comes from
> integrating $M(x) / E I$ twice across the whole beam with the boundary
> conditions applied at the ends. Adding a support changes the reactions,
> which changes $M(x)$ everywhere and changes the constants of integration
> too. The 16× is the result of that whole calculation, not of one number on
> the moment diagram.
