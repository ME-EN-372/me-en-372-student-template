# Hosting options for the open course

We recommend keeping the course on GitHub Pages, where it has been live since 2026-12-31 at <https://me-en-372.github.io/me-en-372-student-template/>, with each student's progress saved in their own browser, because it is free, needs no account, and runs the interactive presentations unchanged. Every learning platform compared below fails at least one of those three, and Canvas Lite caps a course at 50 learners.

If a platform were chosen, this site would shrink to a page pointing to it. Sources were read on 2026-12-31.

## The options side by side

| Option | Cost | Student sign-up | Saved progress | Interactive presentations | Upkeep | If the service ends |
|---|---|---|---|---|---|---|
| GitHub Pages | Free with a public repository | None | In the browser; export file | Run unchanged | Move the build off Material for MkDocs by May 2027 | Files move to any static host |
| Canvas Lite | Free; 5 courses, 50 learners and 500 MB per course | Account, by invitation | In the student's account | Scripts removed; framed from a website | Run by Instructure | Export file |
| Coursera | No partner fee; learners get the first module free | Account (not confirmed) | In the learner's account | Plugins embed outside web apps | Partner agreement | University keeps content rights |
| edX | Not published | Account | In the learner's account | Not confirmed | Partner agreement | Not confirmed |
| Open edX on a rented server | $57.60 a month with weekly backups | Account | On the server | Run inside the course, with saved state | Upgrades, security fixes, backups | Archive export |
| Moodle | MoodleCloud $170 to $2,150 a year (50 to 750 users); own server $21.60 a month with weekly backups | Account; guests only view | On the server | Repackaged as e-learning modules | Own server: upgrades, security fixes, backups | Backup file |

## GitHub Pages with progress saved in the browser

A site may be up to 1 GB, with soft limits of 100 GB of bandwidth a month and 10 builds an hour, the last waived for a custom GitHub Actions workflow like this site's ([limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)). The whole built site, MkDocs pages and tutorials, measured 204 MB on 2026-12-31, a fifth of the 1 GB limit, and 100 GB covers about 490 complete downloads a month. The [terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features) bar online businesses, e-commerce and commercial software services. Free accounts publish from public repositories ([setup](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)), where Actions is free ([billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)); [Reusing and adapting the course](adapt.md) has the steps to turn the site on.

The site runs no analytics, and since 2026-12-31 it uses the reader's own fonts and serves its math library itself, so a page contacts no other server unless it embeds a YouTube video. GitHub logs visitors' Internet Protocol (IP) addresses for security ([about Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)).

Progress sits in [local storage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage), tied to one browser and one site address. Private browsing clears it when the last private tab closes, and Safari's tracking prevention deletes it after seven days of browser use without a click or tap on the site ([storage limits](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)), so the export file is the backup.

The site is built with Material for MkDocs, which reaches end of life on 2027-05-05 ([announcement](https://squidfunk.github.io/mkdocs-material/)). Its successor, Zensical, reads the same `mkdocs.yml` but does not yet run MkDocs hooks ([migration](https://zensical.org/docs/compatibility/mkdocs/migration/)), and this site uses one to draw each week's table and each page's review status, so that hook needs rewriting before the move.

If Pages ended, any static host could serve the same files; Cloudflare Pages serves static requests free and without limit ([pricing](https://developers.cloudflare.com/pages/functions/pricing/)), up to 20,000 files ([limits](https://developers.cloudflare.com/pages/platform/limits/)). A new address strands saved progress unless students export and import it; a [custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages) keeps the address. GitHub may reclaim github.io subdomains at any time (same terms).

## Canvas Lite replaced Canvas Free for Teacher

Instructure discontinued Free for Teacher after a May 2026 security incident that used one of its accounts, giving users the week of May 28 to download their materials ([incident update](https://www.instructure.com/incident_update)). Canvas Lite opened on 2026-09-30 for individual educators, and its caps ([announcement](https://www.instructure.com/resources/blog/say-hello-canvas-lite)) let one teacher reach 250 learners at most. Teachers verify their identity with photo identification and a selfie, and data is hosted in the United States ([press release](https://www.instructure.com/press-release/instructure-announces-canvas-lite-new-free-course-tool-built-educators)).

Canvas pages cannot run the presentations: Instructure's [sanitizer](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/gems/canvas_sanitize/lib/canvas_sanitize/canvas_sanitize.rb) keeps frames but not script tags, so the decks would be framed in from a website, splitting the content. Courses export as Common Cartridge files ([export guide](https://community.instructure.com/en/kb/articles/660734-how-do-i-export-a-canvas-course)). [Canvas Network](https://www.instructure.com/canvas-network-about-us) "provides free, open professional development courses built by educators, for educators".

## Coursera and edX publish through partnerships

Both work through partnerships with institutions and companies; we found no route for an individual instructor. A [Coursera university partner](https://www.coursera.org/partnerships/university) pays nothing and keeps the rights to its content, [plugins](https://github.com/coursera/plugin-examples) embed outside web apps, and since 2025-08-08 free learners [preview only the first module](https://blog.coursera.org/introducing-courseras-new-course-preview-experience) of nearly every course. Coursera [combined with Udemy](https://investor.coursera.com/news/news-details/2026/Coursera-Completes-Combination-with-Udemy-to-Build-the-Worlds-Most-Comprehensive-Skills-Platform/default.aspx) on 2026-05-11.

edX lists university and industry [content partners](https://business.edx.org/partner/content), with a contact form for new ones; learners [must register](https://www.edx.org/edx-terms-service), and [audit access](https://www.edx.org/resources/how-to-audit-an-edx-class) lasts seven days, with some exceptions, without graded assignments. Its owner, 2U, [left Chapter 11 bankruptcy](https://2u.com/newsroom/2u-successfully-completes-transaction/) as a private company on 2024-09-13. Brigham Young University did not appear in the loaded parts of [Coursera's](https://www.coursera.org/about/partners/us) and [edX's](https://www.edx.org/schools-partners) partner lists.

## Open edX and Moodle on a rented server

[Tutor](https://docs.tutor.edly.io/), the official Docker-based Open edX distribution, recommends 8 GB of memory, 4 processor cores and 25 GB of disk, plus a domain name ([requirements](https://docs.tutor.edly.io/gettingstarted/requirements.html)); DigitalOcean rents that for $48 a month, plus 20 percent for weekly backups ([prices](https://www.digitalocean.com/pricing/droplets)). Only the latest release is supported, and releases are named for June and December ([release notes](https://docs.openedx.org/en/latest/community/release_notes/index.html)). Learners register before enrolling ([enrollment](https://docs.openedx.org/en/latest/educators/references/student_management/enrollment_requirements.html)). A standalone web page with JavaScript can run inside a course and keep its state ([custom JavaScript](https://docs.openedx.org/en/latest/educators/references/course_development/exercise_tools/custom_javascript.html)), and courses [export](https://docs.openedx.org/en/latest/educators/how-tos/releasing-course/export_course.html) as archives.

MoodleCloud counts anyone who can log in as a user ([plans](https://support.moodle.com/support/solutions/articles/80000833221-moodlecloud-plans-overview)), allows no plugins, and bills in Australian dollars ([pricing](https://www.moodlecloud.com/pricing/)). Self-hosted Moodle recommends 1 GB of memory and a dual-core processor ([installing Moodle](https://docs.moodle.org/en/Installing_Moodle)), $18 a month at DigitalOcean; each major release, every six months, gets 18 months of security fixes, 36 for long-term support ([releases](https://moodledev.io/general/releases)). Presentations would become Sharable Content Object Reference Model (SCORM) packages, whose attempts Moodle reports ([SCORM activity](https://docs.moodle.org/en/SCORM_activity)). Guests can view but not take part ([guest access](https://docs.moodle.org/en/Guest_access)), and a [backup](https://docs.moodle.org/en/Course_backup) restores on another Moodle site.

## An archived copy with a citation

Zenodo gives each GitHub release an archived copy and a new digital object identifier (DOI), as [GitHub's guide](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) describes. It is free, takes up to 50 GB and 100 files per record ([limits](https://support.zenodo.org/help/en-gb/1-upload-deposit/80-what-are-the-size-limitations-of-zenodo)), and keeps items for the lifetime of the repository ([policies](https://about.zenodo.org/policies/)): a citable snapshot beside any host, not a place to study.

## Recommendation

We recommend GitHub Pages with progress saved in the browser. It is free, needs no sign-up, runs the presentations unchanged, and builds from the course's own repository; every learning platform here gives up at least one of those. If Pages changed, the same files would move to another static host such as Cloudflare Pages.

This would change if the course needed grades recorded on a server or certificates (Open edX fits best), if the university arranged a Coursera or edX partnership, or if students often lost progress to browser clearing and accounts became worth having.

## Not confirmed

- Canvas Lite: whether students can enroll themselves (the announcement mentions only students "invited into a course"), whether a course can be public, whether student-to-student messages can be blocked, whether outside frames work, and its terms on commercial use, ads and data (no terms page found).
- Whether Canvas Network takes outside courses, and whether Brigham Young University partners with Coursera or edX.
- Whether Coursera's free module needs an account, and whether a partner can keep a course free.
- Whether edX.org runs partners' own JavaScript.
- Udemy's free-course rules: its help pages blocked automated reading.
