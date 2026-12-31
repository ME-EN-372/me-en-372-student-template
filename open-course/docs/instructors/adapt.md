# Reusing and adapting the course

Everything on this site is in one public repository,
[ME-EN-372/me-en-372-student-template](https://github.com/ME-EN-372/me-en-372-student-template),
on its `open-course` branch, in the `open-course/` folder. (The repository's
`main` branch is the template the course's student repositories are made
from; the course itself is kept off it.)

To teach from it:

1. **Fork the repository** with all branches, and work on `open-course`. To
   publish your copy, turn on GitHub Pages (Settings, Pages, Source: GitHub
   Actions) and let the `github-pages` environment deploy from `open-course`.
   `.github/workflows/pages.yml` does the rest.
2. **Edit the markdown.** Each week is a folder under `docs/weeks/`. Pages,
   homework, keys and lab handouts are markdown with LaTeX math, so they render
   on GitHub and on the site alike. Revised weeks keep their meeting days and
   due items in the front matter of the week page, so a change of schedule is
   one edit per week.
3. **Change the logistics.** Pages still as taught describe Fall 2026 at BYU
   (Monday, Wednesday and Friday lectures, a Thursday lab, its due dates and
   its learning management system). Search for "2026" to find them.
4. **Keep the credits.** Third-party photographs and figures carry their own
   licenses, named next to each one. Keep those lines when you copy a page.

## What each part needs

| Part | What it needs |
|---|---|
| Interactive presentations | A browser. Each is one HTML file; its math library and figures sit beside it |
| Homework and keys | Nothing. Figures are PNG files, each with the script that drew it |
| Thursday labs | A finite element package. Handouts are written for Ansys Workbench; keys include reference results |
| Tutorials | GitBuilding (`pip install gitbuilding`) to rebuild them |
| Design project | A product students can take apart, and basic hand tools |

## Two editions

The tag `fall-2026-as-taught` holds the course exactly as it was taught. The
`open-course` branch holds the revised edition. Each page states which it is
in; [How pages are checked](review-status.md) explains the review record.

## Hiding the keys

The keys are published on purpose. If you want students to attempt the
homework first, remove the key pages from your fork before the term starts and
restore them after each due date.

## Reporting a problem

Open an issue on the repository with the page and what is wrong. Pull requests
with fixes are welcome; see `open-course/CONTRIBUTING.md`.
