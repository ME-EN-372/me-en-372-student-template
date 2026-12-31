# Style guide for the open course

Every page in this folder follows these rules. The course supplement comes
first; the general rules after it came from reviewers' reactions to real
drafts of this course's material. Where a rule shows a "before", the before is
text that actually shipped. `tools/check_open_course.py` checks the rules a
pattern can catch; a clean run does not mean the writing is good.

## Course supplement

- **The reader** is a junior or senior who has passed statics and mechanics of
  materials. Do not re-teach what they know; say it in a line, link the
  textbook, and move to the design use.
- **Pre-class pages and presentations are read alone, at a desk, before
  class.** Never write as if the reader is in the room. Name days by week and
  weekday ("Week 2, Wednesday"), never "today", "tomorrow" or "this week".
- **Cite the textbook by section and printed page** ("Shigley §3-2, p. 94"),
  with a deep link when one exists. Never copy its text, figures, tables or
  problems.
- **Every slide has a visual**, and its title is a full sentence that states
  the slide's message. A question and its answer never show at once: the
  answer waits for a click. Each presentation ends with an equation summary:
  each equation named, what it is for, and when it applies.
- **Equations** are LaTeX (`$...$`, `$$...$$`), one per line, named, with every
  symbol defined where it is used and on the notation page.
- **Say required or optional** for every deliverable, and give its points and
  where it is turned in.
- **No pointer without its target.** "This example", "the video" and "that
  meeting" become a name and a link.
- **Plain words for ordinary things**, US spelling, no acronym before it is
  spelled out on the same page.

---

## 1. Never use an em dash or an en dash

Do not use the em dash (U+2014) or the en dash (U+2013) in anything a reader
will see. Not in titles, not in bullets, not in captions, not in the abstract,
not in an email.

They are the clearest single tell that a text was machine-written, and a reader
who spots one reads the rest of the document differently. A document that asks
its readers for careful, honest work has to hold itself to that standard first.

A dash is almost always doing one of four jobs, and each has a plain
replacement:

| The dash was doing this | Use instead |
| --- | --- |
| Joining two independent clauses | A period. Two sentences. |
| Introducing an explanation or a list | A colon |
| Setting off an aside | Commas, parentheses, or delete the aside |
| Separating a label from its value | A colon |

> **Before:** Once you can see a stress concentration, you can't unsee it [em dash] this method rewires how you look at objects.
>
> **After:** Once you can see a stress concentration, you can't unsee it. This method rewires how you look at objects.

> **Before:** The first engaged thread of a bolt [em dash] where the crack starts.
>
> **After:** The first engaged thread of a bolt is where the crack starts.

**Ranges** are the one place a dash is tempting for a real reason. Use "to" in
prose ("weeks 2 to 3", "1.25 to 2") and a plain hyphen where the range is a label
in a table cell or an axis annotation ("1-5", "Ch. 3-4"). Do not reach for an en
dash to make a range look typeset.

**Hyphens are fine.** "well-characterized", "free-body diagram", "pre-class" are
correct and unaffected. The rule is about the two long dashes only.

**Check:** a scan for U+2013 and U+2014 over every reader-facing file, run
before anything is published, failing on the first hit.

---

## 2. Do not sound pretentious, and do not sound like a language model

A reviewer's instruction, verbatim: *"run through every single one of your
sentences as to whether or not it sounds pretentious for people who already know
what they're doing."* And: *"Talk like you're just explaining something, not like
you're trying to give them a talk about why I should invest in your
cryptocurrency."*

The reader is a peer or a student who already knows the basics. Writing that
oversells is worse than writing that is plain, because they can tell.

### The patterns to avoid

**a) The grandiose claim about the work's own value.** If a sentence is selling
the content rather than delivering it, cut the sentence.

> **Before:** Seven steps turn a messy real-world problem into a defensible answer.
>
> **After:** This is how we solve problems here. Each step is checked.

> **Before:** Every phase hands the next one a physical artifact. That is what makes the project hard to fake.
>
> **After:** Each phase builds on the one before it.

**b) The dramatic rhetorical title.** A slide title or a section heading states
the message as a plain sentence. It is not a slogan.

> **Before:** Why steel survives what chalk can't: ductility.
>
> **After:** Steel yields before it separates, so it fails on the shear plane instead of the tension plane.

**c) Announcing the rhetorical move.** "Predict first:", "Consider this:", "Let's
dive in", "Here's the key insight". Asking the reader to predict is good
teaching; announcing that you are asking is filler. Ask the question and stop.

**d) Invented jargon for ordinary things.** Call it what it is. Prefer a longer,
self-explaining name to a coined short one; a reviewer on a coined phrase: *"I
have no idea what that means. You can make the phrase longer if needed."*

> **Before:** The stress element is the bookkeeping device: same point, same state, different numbers at every angle.
>
> **After:** A stress element is a way to draw the stresses at one point so you can see how they change with angle.

**e) Faux-profound one-liners bolted onto the end.** "Two frames, one state."
"It's everywhere." If the line does not add information, delete it.

**f) Padding that tells readers what they already know.** A reviewer, on a
sentence that reminded seniors that analysis starts with a free body: *"they
know that."*

**g) Inventing a task to dress up "read this".** If the real instruction is that
the reader should read something and come away knowing two facts, write that.
Turning it into a writing task nobody collects makes the page longer and the
requirement less clear. A written step is fine when something actually receives
it.

> **Before:** Read the policy page. Write down the two facts you will use most.
>
> **After:** Read the policy page, so you know when reports are due and how they are submitted.

**h) Stating what could stay implied.** The awkwardness of machine prose is
often a clause that spells out the obvious consequence: "so nothing answers
there", "and it only responds when it is tagged", "so it seems like you are all
set". Leave the consequence out; the reader draws it. The same goes for the
explanatory tag ", which is what wakes it up".

**i) The explaining-down register.** "has it in one line", "X is the one to
read", "in other words, ...". Say "X covers it" or "X is relevant" and stop.

**j) Quoting the reader's own words back at them** ("You wrote that you have
'forgotten all of that'"), and narrating what you changed in response
("In response to your feedback, we have ..."). Name the topic in a few words
and move on to the substance.

**k) Reassuring the reader that the material is not hard.** "Nothing here is new
mathematics", "this is just algebra", "you have seen all of this before". A
reviewer on one of these: *"reads as very patronizing."* The sentence does no
work. If what you mean is that a method comes from somewhere earlier, name the
place it comes from.

> **Before:** This section runs the method end to end. Nothing here is new mathematics.
>
> **After:** This section runs the method end to end.

**l) Instructions a competent reader does not need.** From the same review:
*"Precise instructions are usually not required, for example advising students
to have a calculator for these problems. They are engineering students, they
know that they will need to use a calculator."* What is worth naming is the
specific reference the section leans on, which the reader cannot guess. A stated
policy ("permitted: a non-programmable calculator") is a different thing and
stays: it tells the reader what is allowed rather than how to sit down and work.

> **Before:** Have a calculator and the standard's Table 4 nearby.
>
> **After:** It runs on the standard's Table 4 throughout.

**m) Saying the same thing twice inside one paragraph.** Same review:
*"repeating the same idea within the space of a single paragraph."* The usual
shape is a paragraph that opens by restating its own heading, or that states a
fact, gives the mechanism, then restates the fact as a closing instruction. The
heading already carries the message, so the paragraph adds the mechanism, the
numbers or the reason. A table or an equation printed right there is the same
case: do not narrate in words what the reader can see.

> **Before:** *(heading)* No single point carries every maximum. *(body)* Every load type peaks somewhere different, as the table shows, so no one point carries every maximum. There are two candidates: ...
>
> **After:** *(body)* There are two candidates: ...

### A test you can actually apply

Read the sentence out loud as if you were saying it to a room of experts. If you
would not say it that way out loud, do not write it that way. Most pretentious
sentences are ones nobody would ever say.

**Check:** a list of phrases that have already been judged, scanned for on every
publish. The list is a memory of past rulings, not a substitute for reading the
next sentence; grep is for finding, judgment is per instance.

---

## 3. Never write as if the reader is an adversary

Cut any sentence whose purpose is to explain why the work cannot be gamed,
faked, outsourced, or misused. It insults the honest majority and stops no one.

> **Before:** This project makes you answer it about something you chose, took apart, and measured yourself, which is exactly why it cannot be outsourced.
>
> **After:** You will answer it about a product you chose, took apart, and measured yourself.

Say what the reader does. Do not say what they cannot get away with.

Honor statements are the same fault. A line telling the reader that their work
will be checked and asking them to be honest belongs in the reviewer's own
procedure, not on the page the reader follows.

---

## 4. Show, do not tell

A reviewer's rule for slides: *"If every slide does not have a picture on it,
you failed in some way or another."* On a slide that listed places stress
concentrations appear: *"We're not seeing it, we're reading it. And that's not
how people visualize."*

Prose describing a physical thing is nearly always worse than an image of that
thing. A bulleted list of locations should be photographs of them. A worked
example about an eyebolt holding an engine should carry a drawing of the eyebolt
with the engine hanging off it. A question that names a physical setup needs a
sketch of the setup.

Where a photograph does not exist, generate a labelled diagram. Do not invent a
photograph or link one you have not looked at.

**Size to the medium.** On a slide, the usual fault is an image that is too
small: let the picture or video fill the frame and put the message title in
white on a black band at 50 percent transparency. On a web page, the usual fault
is the opposite: a photograph that fills the viewport pushes the text away, and a
whole-object photo rarely needs more than half the text width.

**Credit every image**, in the notes or the caption. A reviewer, approvingly:
*"I'm really happy that you put in where it came from."* Keep the credit short,
set it in 50 percent gray, and place it next to the item it credits.

---

## 5. Typeset equations, one per line, named, with every symbol defined

Equations typed as run-on text are the most common formatting complaint in
reviews. Two shipped like this:

> `A = πd²/4 = 28.3 mm² · P = 150 × 9.81 = 1.47 kN`
>
> `C = (σx+σy)/2 · R = √[((σx−σy)/2)² + τxy²] · σ1,2 = C ± R · τmax = R`

Both are unreadable, and both run several equations together on one line.

- Use the equation editor in slides and LaTeX in markdown; never a Unicode
  approximation in a text run.
- **One equation per line.** Never join equations with a middle dot.
- **Every equation gets a name and a purpose.** A reviewer: *"it should be
  readily apparent what equations are used for and where they come from."*
- **Every symbol is defined right there.** *"Always explain what the symbols
  mean in your equation."* The definitions may be set small, because most
  readers will not need them; small and present beats absent.
- A talk or a chapter ends with an equation summary: what each equation is for
  and when it applies. That is the slide readers come back for.
- **Declaring an equation is not proof it renders.** Look at the built output.

**Check:** a counter of equations typed as italics or HTML against a committed
baseline that can only go down.

---

## 6. Define a term before you require it

A reviewer hit one phrase three times: a requirement used "three distinct
machine elements" before anything had defined it. The definition existed, 400
words further down.

**Rule:** the first time a term appears, its definition is already visible, on
the same screen or an earlier one. Define inline or move the definition up. This
applies to slide order as much as to page order.

---

## 7. Do not put the answer on the same slide as its question

*"If you're asking it as a question, the answer should not be on the same slide
as that question."* Put the answer on the next slide, or behind a click.

Corollary: do not hand the reader the formula they are supposed to retrieve. The
question slide printed the equation in the prompt; it belonged on the solution
slide.

---

## 8. No unexplained acronyms

A reviewer who teaches the material, on a slide that said "MoM": *"I don't know
what MoM is. Don't use acronyms in slides like this."* Write it out. If an
acronym is worth introducing, expand it on first use on every page or deck, then
use it consistently.

**Check:** a table of allowed acronyms with their expansions, and a scan for
any acronym that appears on a page before its expansion does.

---

## 9. Write for the absent reader

A document is read alone, at a desk, out of order, on a day you did not choose.
Do not write as if the reader is in the room holding the demo.

> **Before:** Twist steadily until it snaps. Look at the surface: what angle did you actually get?
>
> **After:** In class we will twist a piece of chalk until it breaks. Before then, predict what the broken surface will look like and why.

Never write "today", "tomorrow", "this week", or "is released today" in anything
with a persistent address. Anchor to named days and dates.

> **Before:** Assignment 0 is released today, due Friday.
>
> **After:** Assignment 0 opens Wed Sep 2 and is due Fri Sep 11 at 5:00 pm.

**Check:** a scan for "today", "tomorrow", "this week", "tonight".

---

## 10. State what is required as a requirement, and what is optional as optional

*"This feels like it's more like a directive rather than saying it's something
that you can do."*

If it is required, say "you must". If it is a recommendation, say "we
recommend". Do not write a bare imperative for something optional, and do not
soften something that is mandatory. Every deliverable says which it is.

---

## 11. Reference a document by linking it

*"If you're going to mention the oral defense, you should have a link to it."*

A file name the reader cannot open is worse than no mention. Link the copy the
reader can reach, or publish the file where they can reach it. If a page refers
to a form or a sheet the reader has to use, put a screenshot of it on the page.

**Check:** a scan for file names in code spans that are not links.

---

## 12. Put the important thing first

*"They don't really care about this. This maybe goes at the very end. ... This is
very important, you should have this be briefed early."*

Order sections by what the reader needs, not by what is logically prior. The
grade weighting and the phases matter on first read; the outcome mappings and the
provenance belong at the bottom. Bookkeeping sections should not render to the
reader at all.

---

## 13. Get the science right

Style never outranks correctness, and the errors hide in figures. In one
50-minute review, two technical errors surfaced, both in figures: shear arrows on
a stress element that could not be in moment equilibrium, and a Mohr's circle
drawn on axes that hid two quadrants.

When a figure encodes a sign convention or an axis convention, have someone who
teaches the topic look at the rendered image, not the code that generated it. A
figure generator draws dimensions and callouts, never sentences and never a
date; captions are text under the image, where they can be edited and searched.

**Check:** a counter of caption-length text calls inside figure generators,
against a baseline that can only go down.

---

## 14. Fix the pattern, not the instance

Every phrasing tic flagged once in review turned out to be in several other
places: one slogan called out on one slide was in 20 places across 13 files. The
last step of any style fix is a search across the whole corpus and a judgment on
every hit. Fixing only the instance you were shown leaves the reviewer to find
the same thing next week, which is the most expensive way to run a review.

The same applies in reverse: a note about one document ("this needs a picture")
is a note about all of them.

---

## 15. Quoting a source

A brief excerpt with its section and page is fine, and better than a paraphrase
when the wording matters. Attribution is structural: every excerpt carries where
it came from, and the reader can go there. Point people at the reputable source
(the textbook, the standard, the paper) rather than at your own restatement of
it.

---

## 16. Correspondence: replying to a question or to feedback

These came from redrafting replies to students five times before one passed.

- **Thanks, then the topic in a few words.** Do not quote their words back to
  them, and do not narrate what changed because of them.
- **Thank only for something done.** A notice that opens new work (an exam, an
  assignment, a deadline) starts with the news, not with thanks.
- **Point at the source.** Section, printed page, and one short quote the reader
  can find on that page. Do not explain the physics at them when the book already
  does; a reader who wanted a lecture would have asked for one.
- **One small ask at most, and often none.** "Would you mind having a look at
  that section?" is enough. Not two requests, not a checklist.
- **Soften a correction** with "it seems like" or "I noticed that", and leave
  the consequence implied (see 2h).
- **Close with an offer of help**, in the writer's own words, not a summary.
- **Under 100 words**, addressed by the name the person uses, signed.
- **Carry the context.** A message sent from a script must belong to the same
  course, project or thread the reader would reply in; one sent without it
  cannot be replied to from where they read it.

> **Before:** You wrote that you "couldn't find the information asked in question 3." You were right; it was only in the speaker notes. A factor covers unanticipated loads, material scatter, model error, and degradation in service; material cost is not one. The deck is being fixed. Does that answer it?
>
> **After:** Hi Alex, one more thing, on your note about question 3 of the check-in. You were right that the deck did not have it. The list is Shigley section 1-10, page 15, and the deck now points there. Let me or one of the TAs know if you need any help.

---

## 17. What not to over-correct

Plain does not mean flat. The same review that produced every rule above was
unprompted-positive about the phase timeline, the photographs with their sources
recorded, the failure video, and the concrete tables.

Keep: concrete numbers, real objects, worked examples, a specific everyday hook,
humour that lands, and a stated point of view. Cut only the sentence that tells
the reader how meaningful that point of view is.

And add a greeting where a person would give one. Arriving at a wall of
requirements with no welcome is its own kind of tone problem.

---

## Quick checklist

Before publishing anything a reader will see:

- [ ] No em dash and no en dash anywhere
- [ ] Every sentence survives being read aloud to a room of experts
- [ ] No sentence explains why the work is hard to fake, game, or misuse
- [ ] Every slide has a visual, sized to the medium, credited
- [ ] Every equation is typeset, one per line, named, symbols defined
- [ ] Every term is defined before it is required
- [ ] No answer shares a slide with its question
- [ ] No unexplained acronyms
- [ ] Nothing assumes the reader is in the room, and nothing says "today"
- [ ] Every deliverable says required or optional
- [ ] Every document named is also linked
- [ ] Nothing spells out a consequence the reader would draw anyway
- [ ] No sentence reassures the reader that the material is easy, and none gives an instruction a competent reader does not need
- [ ] No paragraph restates its own heading, and none says the same thing twice
- [ ] The phrasing you just fixed was searched for across the whole corpus

## Automated checks worth building

Each rule above that can be pattern-matched had a checker in the course this
guide came from; they are cheap and they run in CI:

| Rule | Check |
| --- | --- |
| 1 | Scan for U+2013 and U+2014; zero tolerance |
| 2 | Scan for a committed list of already-judged phrases; zero tolerance |
| 5 | Count equations typed as italics or HTML; baseline can only go down |
| 8 | Acronym table; flag any use before its expansion on that page |
| 9 | Scan for "today", "tomorrow", "this week" |
| 10 | Flag a deliverable with no "required" or "optional" |
| 11 | Flag a file name in a code span with no link |
| 13 | Count sentence-length text inside figure generators; baseline can only go down |

A clean run means the pattern-matchable rules pass. It does not mean the writing
is good.

---

## Appendix: reviewers in their own words

Kept because they say it better than the rules do.

- "Just to make it be more human. Em dashes are pretty cringe, so maybe try to avoid them in general."
- "Yeah, this statement sounds like AI slop."
- "Text is worse than showing pictures of something. So if you need to find a picture, go search for a picture."
- "If every slide does not have a picture on it, you failed in some way or another."
- "Saying 'where does the answer break' is pretentious."
- "Don't use acronyms. Just don't use acronyms, really, in slides like this."
- "You should just say perform analysis on it. Don't say 'and prove you understand why it does not break.'"
- "We should never be writing stuff assuming that people are intending to cheat."
- "If you're going to mention a machine element, you have to define it before talking about it. That's always true."
- "People should be able to come look at this slide when they're looking for equations to be using."
- "Talk like you're just explaining something, not like you're trying to give them a talk about why I should invest into your cryptocurrency."
- "You are stating something that could just as easily remain implied. Leaving it out is what makes it more my voice."
