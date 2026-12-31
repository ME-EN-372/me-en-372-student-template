# Reusing and adapting the course

Everything on this site is in one public repository,
[ME-EN-372/me-en-372-student-template](https://github.com/ME-EN-372/me-en-372-student-template),
on its `open-course` branch, in the `open-course/` folder. The repository's
`main` branch is the template the course's student repositories are made
from; the course itself is kept off it.

## To teach from it

1. **Fork the repository** with all its branches (untick "Copy the main branch
   only"), and work on `open-course`.
2. **Build it locally** to see your changes:

    ```bash
    cd open-course
    pip install -r requirements.txt
    mkdocs serve
    ```

3. **Edit the markdown.** Each week is a folder under `docs/weeks/`. Pages,
   homework, keys and lab handouts are markdown with LaTeX math, so they render
   on GitHub and on the site alike. Each week keeps its meeting days and due
   items in the front matter of its week page, so a change of schedule is one
   edit per week.
4. **Change the logistics.** The pages describe Fall 2026 at Brigham Young
   University (BYU): Monday, Wednesday and Friday lectures, a Thursday lab,
   its due dates and its learning management system. Search for "2026" to
   find them; many dates in the tutorials leave out the year ("Th Sep 10"),
   so search for the month abbreviations too.
5. **Keep the credits.** Third-party photographs and figures carry their own
   licenses, named next to each one. Keep those lines when you copy a page.
6. **Publish your copy.** In `open-course/mkdocs.yml`, change `site_url`,
   `repo_url` and `edit_uri` to your fork. Then turn on GitHub Pages
   (Settings, Pages, Source: GitHub Actions) and let the `github-pages`
   environment deploy from `open-course`. `.github/workflows/pages.yml` does
   the rest: it runs the checker, builds the site and the tutorials, and
   publishes them on every push to `open-course`.

## What each part needs

| Part | What it needs |
|---|---|
| Interactive presentations | A browser. Each is one HTML file with its math library (KaTeX) beside it; one with interactive pieces also loads the shared engine in `docs/assets/deck/` and its week's pieces script. Its figures are in `docs/assets/figures/` |
| Homework and keys | Nothing. Figures are PNG files, most with the script that drew them in the same folder |
| Thursday labs | A finite element package. Handouts are written for Ansys Workbench; keys include reference results |
| Tutorials | GitBuilding (in `requirements.txt`). `gitbuilding build-html` in a tutorial's folder builds that tutorial, and `gitbuilding/build_site.py` builds them all into one site |
| Design project | A used product students can take apart, basic hand tools and eye protection; two examiners per oral defense, with [notes for examiners](../project/oral-defense-examiners.md) |

The [assessments page](../assessments/index.md) has the exam material the
open copy holds; the course's third exam is not part of the open course.

## Two editions

The tag `fall-2026-as-taught` holds the course's pages as they stood in Fall
2026. Several labs ran differently from their handouts; the
[home page](../index.md#two-editions) says how. The `open-course` branch holds
the revised edition. Each page states which it is
in; [How pages are checked](review-status.md) explains the review record.

## Hiding the keys

The keys are published on purpose. If you want students to attempt the
homework first, remove the key pages from your fork before the term starts and
restore them after each due date.

## Reporting a problem

Open an [issue](https://github.com/ME-EN-372/me-en-372-student-template/issues)
on the repository with the page and what is wrong. Pull requests with fixes
are welcome; the repository's
[contributing guide](https://github.com/ME-EN-372/me-en-372-student-template/blob/open-course/open-course/CONTRIBUTING.md)
says how.
