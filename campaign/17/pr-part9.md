Title: Open course campaign, ninth merge: figure credits on the decks, required reading on the By topic page, notation for h

Part of #17. Branch `campaign-17/part-9`, from open-course at 0a3e342 (#36 merged).

### What changes
- **Figure credits on 183 slides in 32 decks.** STYLE rule 4 asks every slide figure to carry a credit.
  - 71 of the credits name the script that draws the figure.
  - The other 112 say "Course figure." No script in the repository writes those PNG build frames, on any branch or anywhere in its history. There are 279 such frames, in L3, L4, L8 to L13, L20 to L28 and L36 to L40.
  - Inside a piece's no-script fallback the credit is a `<div class="credit">`.
- **Notation.**
  - A new bullet for $h$: the depth of a rectangular section. In Homework 3 Problem 3 it is instead the height of the sign's wind force above the post's base plate, and that problem names it.
  - L36 now says "in Week 14" where it said "this week".
- **By topic.** The Shigley column now lists every section a lecture requires:
  - §3-17 for L15, §7-8 for L29 and §8-2 for L31.
  - §1-17, §7-7, §11-1 and §14-1 for L35 and L40, with a pointer to the optional reading on bearing life.
  - The links come from `course/shigley-links.md`.
  - The paper's chapter list follows the page, as `count_course.py` checks: chapters 1 to 8, 11, 14 and 19.
- **Paper.** It now counts the presentations with practice pieces: 25 of the 39. `count_course.py` checks the count two ways: the decks that load a pieces script, and the decks that hold a `data-piece` element.
- **Ledger.** The 35 rows of the changed pages point at this PR.

### Checked on c7369d7
The piece tests and the resume test ran on d884548. After that only the By topic page, the paper and a ledger row changed.
- `tools/check_open_course.py`: 0 errors, 0 warnings.
- All 39 check scripts pass, mkdocs builds, and 44 of 44 tutorials build.
- Links: 20,409 on 752 pages, 0 broken, 0 missing anchors.
- `test_resume.py`: 0 failures.
- The piece tests (desktop, phone, scripts off, offline) are 4 ok in all 15 weeks.
- No slide in the 32 decks overflows, before or after the change.

### Question for the instructor
Do the scripts that drew the 279 build frames exist outside the repository? If they do and are committed, the 112 credits can name them.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
