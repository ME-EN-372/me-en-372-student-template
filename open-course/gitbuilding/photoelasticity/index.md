[polarizer sheet]:Parts.yaml#PolarizerSheet
[polycarbonate specimens]:Parts.yaml#PolycarbonateSpecimens
[light source]:Parts.yaml#LightSource

# Photoelasticity: Seeing Stress Concentrations with Polarized Light

**Course:** ME EN 372, Machine Design  
**Activity:** 4.3 · Builds: failure-theory judgment · Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) (stress concentration) & Table A-15 charts  
**Scheduled:** lecture demonstrations at L7 (stress concentrations, Friday Sep 18, 2026) and L34 (bolt fatigue, Friday Nov 20, 2026). This is a demonstration, not an assessment: failure-theory judgment is certified on Exam 2, and nothing on this page is graded.  
**Before you watch it,** you need principal stresses, Mohr's circle, and the definition of a stress-concentration factor. Tresca and von Mises appear in the closing questions and are taught at L16 to L19, so if you are seeing this at L7 those two questions are a preview rather than a check.  
**Duration:** 25 min of class time. The four pages below total 15 min; the polariscope has to be assembled and aimed before class, and the camera feed checked, which is the other 10 min.  
**Group size:** whole class (or per-group desk-scale sets)

## Background

Every $K_t$ chart in Shigley's appendix was historically built from
experiments like the one you are about to watch. **Photoelasticity**
exploits a property of transparent polymers called **birefringence**:
under stress, the material splits polarized light into two components
traveling at slightly different speeds along the two principal-stress
directions. When the light recombines at a second polarizer (the
**analyzer**), the components interfere, producing colored **fringes**.
Each fringe is a contour line of constant **principal-stress difference**
($\sigma_1 - \sigma_2$), which equals **$2 \tau_{\max}$**. So a
loaded specimen between crossed [polarizer sheet]{Qty: 2, Cat: tool}s
displays its own shear-stress contour map in real time:

> **Stress-optic law:**
>
> $$\sigma_1 - \sigma_2 = \frac{N f_\sigma}{t}$$
>
> where:
>
> - $N$ = fringe order (which contour you are looking at: 0, 1, 2, …)
> - $f_\sigma$ = material fringe constant (a property of the plastic)
> - $t$ = specimen thickness
>
> **This demonstration is qualitative and stays qualitative.** The point is
> that **closely packed fringes mean a steep stress gradient**, and **many
> fringe orders crowded at a feature mean a high stress concentration**. It
> is not a measurement of $K_t$, and the reasons are worth naming
> up front: nobody here measures the load, the fringe constant
> $f_\sigma$ of this particular sheet is not known, the specimens carry
> molded-in residual fringes that offset the pattern before any load is
> applied, and a white-light source shows colors rather than a countable
> sequence of integer orders.
>
> There is a second and more specific catch. The simple crossed-sheet
> arrangement below is a **plane** polariscope, and it shows two families of
> dark bands at once: **isochromatics**, which are the contours of
> $\sigma_1 - \sigma_2$ described above, and **isoclinics**, which
> are dark wherever a principal direction happens to line up with a
> polarizer and carry no stress information at all. Telling them apart takes
> quarter-wave plates (a circular polariscope) or the trick of rotating both
> sheets together, which moves the isoclinics and leaves the isochromatics
> where they are. Do that once during the demonstration so the class has
> seen the difference.

Where fringes crowd, stress concentrates. That is where a static failure
theory will say the part yields first, and the point of watching this before
you draw a Mohr's circle is that the contour map is real rather than
imagined.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/jFwm3TIC750" title="This Light Lets You See The Strength Of An Object" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[This Light Lets You See The Strength Of An Object](https://www.youtube.com/watch?v=jFwm3TIC750). The Action Lab.* The clearest short explanation of why crossed polarizers turn stress into colored fringes, and it is the same plastic-and-filters setup you will assemble.

### More on this

- [Photoelastic demonstration of stress concentration](https://www.youtube.com/watch?v=vDZ5yISiADM). Elliott Slamovich: fringes crowding a hole, the K_t story in two minutes.
- [How to find Stress Patterns with Polarizing Filters](https://www.youtube.com/watch?v=zgd4RkmVLDk). The Science Asylum: the optics, one level deeper.
- [ME 124 Lab-1A Photoelasticity](https://www.youtube.com/watch?v=5mvATvu5WIM). Dr Burns: a full university lab run of this activity.


## What you will measure

Students **predict** where the stress is highest in clear
[polycarbonate specimens]{Qty: '1 set per section', Cat: part}. A plate with
a hole, a notched strip, a stepped strip with sharp and generous fillets,
then the instructor loads each specimen between crossed polarizers in front
of a [light source]{Qty: '1 per section', Cat: tool} and the class checks
**where** the fringes crowd against **where** they predicted the hot spot
would be. Learning goal: **connect visual stress-concentration patterns to
analytical $K_t$ factors, Mohr's circle, and failure prediction**
.

What you are checking is the *location* of the hot spot and the *direction*
of the trend (sharper notch, more crowding). You are not measuring a number.
If you want a value of $K_t$ for the hole specimen, read it off the
Shigley Table A-15 chart at the specimen's own $d/w$, and note which
nominal stress that chart uses.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 4 of the [everyday-examples guide](../everyday-examples/#4-fatigue-failure-and-stress-concentrations) collects the ones you already own: fatigue failure and stress concentrations. Photograph what you find and bring it to class.

The same physics turns up in the course's case studies. This one pairs with **the Challenger SRB O-ring**, a joint that opened under pressure faster than its seal could follow. When we get to it, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-set-up-the-polariscope.md){step}
2. [.](02-predictions.md){step}
3. [.](03-load-and-observe.md){step}
4. [.](04-connect-to-theory.md){step}
