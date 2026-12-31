[foam rod]:Parts.yaml#FoamRod
[rubber eraser]:Parts.yaml#RubberEraser

# Combined Loading Foam Rod: Stress Elements You Can Hold

**Course:** ME EN 372, Machine Design  
**Activity:** 2.3 · Builds: stress and fatigue-life analysis · Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4) to [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) (plane stress, Mohr's circle, torsion, combined loading)  
**Duration:** about 15 minutes, on your own  
**Group size:** one; a partner to hold one end helps but is not needed

## Background

Every stress analysis in this course starts the same way: pick a point on
the part, draw a small square there (the stress element), and ask what
normal stresses σ and shear stresses τ act on its faces. Here the square is
drawn in marker on a [foam rod], and you load it by hand. Pulling stretches
the square, twisting skews it, and bending while twisting does both to the
same square.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/_DH3546mSCM" title="Understanding Stress Transformation and Mohr's Circle" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding Stress Transformation and Mohr's Circle](https://www.youtube.com/watch?v=_DH3546mSCM). The Efficient Engineer.* The foam rod carries bending, torsion, and axial load at once; this is how you collapse those three into one stress element and rotate it to the principal directions you will mark on the rod.

### More on this

- [Understanding Torsion](https://www.youtube.com/watch?v=1YTKedLQOa0). The Efficient Engineer: the torsional half of the combined state.
- [Principal stresses explained using an experiment (No Math)](https://www.youtube.com/watch?v=s4LfFwCidBc). Solid Mechanics Classroom: a physical version of the rotation you are drawing.


## What you will do

Draw two axis-aligned squares and one square turned 45° on a foam rod, then
pull it, twist it, and bend and twist it together, recording what each
square does. On the surface of a round rod the theory says: axial force
gives $\sigma = F / A$ with no shear; torque gives $\tau = T c / J$ with no
normal stress; bending gives $\sigma = M c / I$, tension on one side and
compression on the other; and a combined load puts the σ and the τ on the
same element, which is the plane-stress state you feed into Mohr's circle
(Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4) to [§3-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/136[data-uuid-05073590fdd842b5a7d846d6b4a0245b]!/4)).

The rod shows which faces stretch, shorten or skew, not by how much. Foam is
nonlinear and you will strain it far beyond anything the formulas assume, so
read the elements for shape and orientation and get magnitudes from the
equations applied to a real material.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 8 of the [everyday-examples guide](../everyday-examples/#8-shafts-keys-and-keyways) collects the ones you already own: shafts, keys and keyways. Photograph what you find and bring it to class.


## Steps in this guide

1. [.](01-draw-the-elements.md){step}
2. [.](02-pull-and-twist.md){step}
3. [.](03-bend-and-twist-together.md){step}

No rod? A [rubber eraser] with a pen grid does the same job at desk scale:
stretch, bend, and twist it while you study.
