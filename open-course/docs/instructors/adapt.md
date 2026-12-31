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
   on GitHub and on the site alike. Revised weeks keep their meeting days and
   due items in the front matter of the week page, so a change of schedule is
   one edit per week.
4. **Change the logistics.** Pages still as taught describe Fall 2026 at
   Brigham Young University (BYU): Monday, Wednesday and Friday lectures, a
   Thursday lab, its due dates and its learning management system. Search for
   "2026" to find them; many dates leave out the year ("Th Oct 22"), so
   search for the month abbreviations too.
5. **Keep the credits.** Third-party photographs and figures carry their own
   licenses, named next to each one. Keep those lines when you copy a page.
6. **Publish your copy.** In `open-course/mkdocs.yml`, change `site_url`,
   `repo_url` and `edit_uri` to your fork. Move `open-course/pages-workflow.yml`
   to `.github/workflows/pages.yml` on the `open-course` branch, then in your
   fork's settings choose Pages, Source: GitHub Actions, and under
   Environments, `github-pages`, allow deployments from `open-course`. The
   workflow runs the checker, builds the site and the tutorials, and publishes
   them, once the tutorial builder can run (see Tutorials below).

## What each part needs

| Part | What it needs |
|---|---|
| Interactive presentations | A browser. Each is one HTML file with its math library (KaTeX) beside it; its figures are in `docs/assets/figures/` |
| Homework and keys | Nothing. Figures are PNG files, most with the script that drew them in the same folder |
| Thursday labs | A finite element package. Handouts are written for Ansys Workbench; keys include reference results |
| Tutorials | GitBuilding (in `requirements.txt`). `gitbuilding build-html` in a tutorial's folder builds that tutorial. The script that builds them all, `gitbuilding/build_site.py`, needs a helper module that is not in the open copy yet |
| Design project | A used product students can take apart, basic hand tools and eye protection |

The [assessments page](../assessments/index.md) has the exam material the
open copy holds; the course's third exam is not part of the open course.

## Two editions

The tag `fall-2026-as-taught` holds the course's pages as they stood in Fall
2026, with some lab handouts showing the lab as planned rather than as it ran
(the [By week](../weeks/index.md) page says which). The `open-course` branch
holds the revised edition. Each page states which it is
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
