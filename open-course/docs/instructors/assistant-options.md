# Options for a course assistant on the open course

We recommend design 1: a chat box on the course pages that sends questions to Claude Haiku 5.5, Anthropic's small artificial intelligence (AI) model, through a Cloudflare Workers program that holds the key, limits each browser per day and stops at a hard monthly spending limit. It costs about $1.54, $8.57 and $84.62 a month at 50, 500 and 5,000 enrolled learners, with the assistant's instructions also published as a prompt to paste into any AI chat.

Nothing here is deployed. Service facts link their official sources, all read 2026-12-31.

| | 1. Chat box and proxy (any browser) | 2. Public "ask" repository (GitHub account) | 3. Bring your own (AI account) |
|---|---|---|---|
| Where the key lives | [Cloudflare Worker secret](https://developers.cloudflare.com/workers/configuration/secrets/) | GitHub Actions secret | With the learner |
| Limits | 20 messages a day per browser, 200 per network address; a daily stop at a tenth of the monthly cap | 10 answers a day per account; the same daily stop | The learner's provider |
| Hard monthly cap | [Spend limit](https://platform.claude.com/docs/en/manage-claude/workspaces#setting-workspace-limits) on the assistant's own Claude Console workspace | The same | None needed |
| Privacy | The course stores no messages | Questions and answers are public | The provider's terms |
| Model cost a month at 50 / 500 / 5,000 learners | $1.54 / $8.57 / $84.62 | The same | $0 to the course |

## What the assistant answers once every key is public

In enrolled students' repositories the assistant works a parallel problem instead of finishing a graded one ([instructions](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/CLAUDE.md)). The open course grades nothing and publishes every key, so the open assistant answers a request for a solution by linking the key's section and offering to check the learner's work or work a parallel problem. It quotes the key's numbers rather than recomputing them: every week checks its keys by script ([check_week02.py](../weeks/week-02/checks/check_week02.py)), and model arithmetic on these problems is unreliable ([Fall 2026 AI-use policy](https://github.com/ME-EN-372/me-en-372-student-template/blob/fall-2026-as-taught/open-course/docs/course/ai-use-policy.md#4-why-this-policy-is-shaped-this-way), section 4). It keeps the rules that never depended on grading (find the first wrong step, cite Shigley by section and page, invent no table values, teardown safety first) and declines other requests in one line. A fork that hides its keys ([Hiding the keys](adapt.md#hiding-the-keys)) restores the parallel-problem rule.

## How each design works

**Design 1.** The chat box sends the message and page address to a Cloudflare Worker, which adds the course context and that page's text and calls the Claude application programming interface (API) with no tools. Browsers get a signed anonymous token after Cloudflare's free Turnstile bot check ([Turnstile](https://developers.cloudflare.com/turnstile/plans/)); the Worker counts messages and spending per day, and the workspace's spend limit refuses requests once reached. The Workers Free plan allows 100,000 requests a day ([limits](https://developers.cloudflare.com/workers/platform/limits/)); 5,000 learners need about 6,400. Upkeep: a few hundred lines of code, a build step for the course context, a new key each term, and a model change before Claude Haiku 5.5 retires (not before October 7, 2027, [models](https://platform.claude.com/docs/en/about-claude/models/overview)).

**Design 2.** A learner opens an issue; a GitHub Actions workflow checks the author's daily count, sends one API request with the same context, and posts the answer, which staff moderate. The current wiring cannot be copied: Anthropic asks products to use an API key, not a subscription token ([Claude Code legal terms](https://code.claude.com/docs/en/legal-and-compliance)), and its action refuses users without write access unless a setting its documentation calls a significant security risk is on ([claude-code-action security](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md)). Standard runners are free in public repositories ([billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)), and the Free plan runs 20 jobs at once ([limits](https://docs.github.com/en/actions/reference/limits)), against an average of 2.2 at 5,000 learners. GitHub's terms bar Actions "as part of a serverless application" or, on its runners, for work unrelated to the repository's software project ([terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features)).

**Design 3.** The page publishes the instructions to paste into any AI chat with the page being studied: free and easy to keep current, but the course controls neither the model nor the rules. A Claude artifact shared by link is a variant whose use counts against each person's own plan ([artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)). A personal API key pasted into a course page is not recommended: Anthropic advises a back end, since any script in a page can read the key ([authentication](https://platform.claude.com/docs/en/manage-claude/authentication#browser-based-applications)).

## Misuse and privacy

With no tools or secrets, the model can be talked into at most an off-topic answer of 1,500 tokens. Scraping and general chatbot use meet the scope rule and the same limits, and a flood of requests stops the assistant rather than raising the bill. The Worker stores only counters, keyed by the token and a hashed network address. Anthropic deletes API inputs and outputs within 30 days unless flagged under its usage policy ([retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)) and does not train on them without permission ([data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)). Turnstile reads the network address and browser details to detect bots ([Turnstile privacy](https://www.cloudflare.com/turnstile-privacy-policy/)) and loads only when the chat opens; the pages have no accounts or trackers. The chat must say it is an AI ([usage policy](https://www.anthropic.com/legal/aup)), and Anthropic's [guidelines for organizations serving minors](https://support.claude.com/en/articles/9307344-responsible-use-of-anthropic-s-models-guidelines-for-organizations-serving-minors) apply if minors use it. Privacy note:

> This assistant is an AI. Your messages go to Anthropic to write the answers; the course keeps none, and Anthropic deletes them within 30 days unless flagged under its usage policy. A code in your browser counts your daily messages. Do not type personal information.

## Cost at 50, 500 and 5,000 learners

The numbers come from [assistant_costs.py](assistant_costs.py) at Anthropic's list prices ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)); its two checks, token totals by price category and a 1,000-day simulation of arrivals, agree within 0.8 percent. Two assumptions drive them: half of enrolled learners ask 6 questions in a given week (three times the Fall 2026 rate; see the [workflow](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/.github/workflows/claude.yml)), and each question sends 6,000 uncached input tokens and gets 1,000 output tokens. The 20,000-token course context is cached for an hour.

| Enrolled | Questions per month | Haiku 5.5 per month | Haiku 5.5 per term | Sonnet 5.6 per month | Sonnet 5.6 per term | Monthly cap (Haiku 5.5) |
|---|---|---|---|---|---|---|
| 50 | 650 | $1.54 | $5.32 | $29.80 | $103.16 | $5 |
| 500 | 6,500 | $8.57 | $29.65 | $158.37 | $548.19 | $30 |
| 5,000 | 65,000 | $84.62 | $292.90 | $1,562.37 | $5,408.19 | $275 |

The cap is three times the average month, rounded up; the daily stop is a tenth of it. On Claude Sonnet 5.6 the caps would be $100, $500 and $4,700; the last exceeds the Start and Build usage tiers' caps of $500 and $1,000 a month ([rate limits](https://platform.claude.com/docs/en/api/rate-limits)). Hosting adds nothing at these sizes.

## Recommendation

Use design 1: it needs no account, keeps questions private and caps the course's cost. Switch to Claude Sonnet 5.6, at 18.5 to 19.4 times the cost, if a staff pilot of about 30 questions finds the small model getting steps wrong; to design 2 if no one can maintain a Worker and the cohort already uses GitHub; to design 3 alone if there is no budget.

## Not confirmed

- How fast a Console spend limit takes effect, and so the possible overrun.
- Whether GitHub accepts a question-answering repository under its Actions terms.
- Whether free Claude plan users can use Claude in a shared artifact.
- Which plan the course's subscription is, so whether its monthly API credits, up to $500, apply ([API credits](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)).
- Whether the Worker fits the Free plan's 10 milliseconds of processor time per request; Workers Paid is $5 a month ([pricing](https://developers.cloudflare.com/workers/platform/pricing/)).
- The use rates and token counts, until a pilot measures them.
