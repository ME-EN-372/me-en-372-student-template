#!/usr/bin/env python3
"""Estimated cost of an AI course assistant for the open ME EN 372 course.

For 50, 500 and 5,000 enrolled learners this prints the expected model cost per
month and per term on a small model (Claude Haiku 5.5, the default) and a larger
one (Claude Sonnet 5.6, for comparison), the monthly spending cap recommended for
each size, and the hosting load of designs 1 and 2 in assistant-options.md.

Every total is computed three ways, and the script exits 1 if they disagree:
  1. expected cost per question times the number of questions;
  2. tokens summed over the month by price category, times each category's price;
  3. a simulation of question arrival times over 1,000 days, which tests the
     prompt-cache model that (1) and (2) share.

Run:  python3 assistant_costs.py

Prices are list prices for the Claude API in US dollars per million tokens, from
https://platform.claude.com/docs/en/about-claude/pricing (read 2026-12-31).
"""
from __future__ import annotations

import math
import random
import sys

# ---------------------------------------------------------------------------
# Assumptions. Change one, rerun, and copy the printed tables into the page.
# ---------------------------------------------------------------------------

ENROLLMENTS = (50, 500, 5_000)  # learners enrolled in one term

# How much the assistant is used.
SHARE_ACTIVE = 0.5  # share of enrolled learners who use it in a given week
QUESTIONS_PER_ACTIVE_STUDENT_PER_WEEK = 6  # messages sent; one message is one model request
# Anchor: the Fall 2026 assistant (GitHub issues in each student's own repository)
# answered 236 requests from 83 repositories in its first ten days, about 2 per
# active student per week (a comment in .github/workflows/claude.yml on main).
# Chat messages are shorter than issue requests, so this estimate assumes 6.
WEEKS_PER_TERM = 15  # the course runs 15 weeks
WEEKS_PER_MONTH = 52 / 12  # 4.33 weeks in an average month
ACTIVE_HOURS_PER_DAY = 16  # questions arrive at random over 16 waking hours, 7 days a week

# Tokens in one question (one model request); the same for designs 1 and 2.
# The mean course page is 9.2 kB of markdown and the Homework 1 key 14 kB, about
# 3,000 to 5,000 tokens at 3 to 4 characters per token.
CONTEXT_TOKENS = 20_000  # fixed course context: instructions, notation page, topic index and
#                          equation summaries; identical on every request, so it is cached
PAGE_TOKENS = 4_000  # text of the course page the learner is on; it varies, so it is not cached
CONVERSATION_TOKENS = 2_000  # the new message plus the earlier turns of the conversation
OUTPUT_TOKENS = 1_000  # the answer, including any thinking tokens, which are billed as output

# Prompt caching. The course context is written to the one-hour cache. Each read
# refreshes the entry, so the context is written again only when no question has
# arrived for an hour, and once each morning.
CACHE_TTL_MINUTES = 60

# List prices, US dollars per million tokens (pricing page above, read 2026-12-31).
# "cache_write_1h" is the one-hour cache write; "cache_read" is a cache hit.
# Claude Haiku 5.5 has these prices for prompts up to 100,000 tokens.
MODELS = {
    "Claude Haiku 5.5": {
        "id": "claude-haiku-5-5",
        "input": 0.10, "cache_write_1h": 0.20, "cache_read": 0.01, "output": 0.50,
        "max_prompt_tokens_at_this_price": 100_000,
    },
    "Claude Sonnet 5.6": {
        "id": "claude-sonnet-5-6",
        "input": 2.00, "cache_write_1h": 4.00, "cache_read": 0.10, "output": 10.00,
        "max_prompt_tokens_at_this_price": None,  # one price across the whole context window
    },
}

# Recommended monthly spending cap. The busiest month (exams, project deadlines)
# is assumed to carry twice the average month's questions, and the cap leaves half
# again on top of that before the assistant stops. Rounded up to a round number.
PEAK_MONTH_FACTOR = 2.0
HEADROOM = 1.5
DAILY_SHARE_OF_CAP = 0.10  # design 1 stops for the day after spending a tenth of the monthly cap

# Monthly spend cap of each usage tier of a Claude API organization, US dollars
# (https://platform.claude.com/docs/en/api/rate-limits, read 2026-12-31).
TIER_CAPS = (("Start", 500), ("Build", 1_000), ("Scale", 200_000))

# Hosting load.
CLOUDFLARE_REQUESTS_PER_QUESTION = 3  # design 1: the chat request plus two calls to the counter
WORKERS_FREE_REQUESTS_PER_DAY = 100_000  # Workers Free plan; Durable Objects allow as many per day
# (https://developers.cloudflare.com/workers/platform/limits/ and
#  https://developers.cloudflare.com/durable-objects/platform/pricing/, read 2026-12-31)
ACTIONS_MINUTES_PER_QUESTION = 1.0  # design 2: one short workflow job per answer (assumption)
ACTIONS_FREE_CONCURRENT_JOBS = 20  # GitHub Free plan, standard runners
# (https://docs.github.com/en/actions/reference/limits, read 2026-12-31)

SIMULATED_DAYS = 1_000  # length of the arrival-time simulation in check 3
SEED = 372
TOLERANCE = 0.02  # check 3 must agree with check 1 within 2 percent


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

def questions_per_week(enrolled: int) -> float:
    return enrolled * SHARE_ACTIVE * QUESTIONS_PER_ACTIVE_STUDENT_PER_WEEK


def questions_per_day(enrolled: int) -> float:
    return questions_per_week(enrolled) / 7


def questions_per_month(enrolled: int) -> float:
    return questions_per_week(enrolled) * WEEKS_PER_MONTH


def questions_per_term(enrolled: int) -> float:
    return questions_per_week(enrolled) * WEEKS_PER_TERM


def cold_share(q_per_day: float) -> float:
    """Share of questions that must write the course context to the cache.

    Questions arrive at random (a Poisson process at `rate` per minute) during
    the W active minutes of each day, and the overnight gap empties the cache. A
    question arriving at minute t writes when no question arrived in the
    min(t, TTL) minutes before it, so the expected writes per day are

        integral from 0 to W of rate * exp(-rate * min(t, TTL)) dt
        = (1 - exp(-rate * TTL)) + rate * (W - TTL) * exp(-rate * TTL).

    The first term is the day's first question when it comes within the first
    TTL minutes; the second, every question after a gap longer than TTL.
    """
    window = ACTIVE_HOURS_PER_DAY * 60
    assert window > CACHE_TTL_MINUTES
    rate = q_per_day / window  # questions per minute
    p_long_gap = math.exp(-rate * CACHE_TTL_MINUTES)  # chance of no question in the last TTL minutes
    writes_per_day = (1 - p_long_gap) + rate * (window - CACHE_TTL_MINUTES) * p_long_gap
    return min(1.0, writes_per_day / q_per_day)


def cost_parts(model: str) -> dict[str, float]:
    """Dollar cost of each part of one question."""
    p = MODELS[model]
    per_token = 1e-6
    return {
        "write": CONTEXT_TOKENS * p["cache_write_1h"] * per_token,
        "read": CONTEXT_TOKENS * p["cache_read"] * per_token,
        "uncached": (PAGE_TOKENS + CONVERSATION_TOKENS) * p["input"] * per_token,
        "output": OUTPUT_TOKENS * p["output"] * per_token,
    }


def cost_per_question(model: str, cold: float) -> float:
    """Check 1 building block: expected dollar cost of one question."""
    c = cost_parts(model)
    return cold * c["write"] + (1 - cold) * c["read"] + c["uncached"] + c["output"]


def monthly_cost_from_token_totals(model: str, enrolled: int) -> float:
    """Check 2: sum the month's tokens by price category, then price each category."""
    p = MODELS[model]
    q = questions_per_month(enrolled)
    cold = cold_share(questions_per_day(enrolled))
    tokens = {
        "cache_write_1h": q * cold * CONTEXT_TOKENS,
        "cache_read": q * (1 - cold) * CONTEXT_TOKENS,
        "input": q * (PAGE_TOKENS + CONVERSATION_TOKENS),
        "output": q * OUTPUT_TOKENS,
    }
    return sum(count * p[category] for category, count in tokens.items()) / 1e6


def simulated_cold_share(q_per_day: float, rng: random.Random) -> float:
    """Check 3: simulate arrival times and count the cache writes directly."""
    rate = q_per_day / (ACTIVE_HOURS_PER_DAY * 60)
    window = ACTIVE_HOURS_PER_DAY * 60
    writes = total = 0
    for _ in range(SIMULATED_DAYS):
        last = None  # the overnight gap is longer than the cache lifetime
        t = rng.expovariate(rate)
        while t < window:
            total += 1
            if last is None or t - last > CACHE_TTL_MINUTES:
                writes += 1
            last = t
            t += rng.expovariate(rate)
    return writes / total


def round_up(dollars: float) -> int:
    """Round a cap up: to $5 below $50, $25 below $500, $100 below $5,000, else $500."""
    for step, limit in ((5, 50), (25, 500), (100, 5_000), (500, math.inf)):
        if dollars <= limit:
            return max(step, step * math.ceil(dollars / step))
    raise ValueError(dollars)


def tier_for(cap: float) -> str:
    """Lowest usage tier whose own monthly spend cap allows this cap."""
    return next(name for name, tier_cap in TIER_CAPS if cap <= tier_cap)


def money(x: float) -> str:
    return f"${x:,.2f}"


def table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

def main() -> int:
    prompt_tokens = CONTEXT_TOKENS + PAGE_TOKENS + CONVERSATION_TOKENS
    for name, p in MODELS.items():
        limit = p["max_prompt_tokens_at_this_price"]
        if limit is not None and prompt_tokens > limit:
            print(f"{name}: a {prompt_tokens}-token prompt is over {limit} tokens, so a higher price applies")
            return 1

    small, large = MODELS  # the default model first, the comparison second
    rng = random.Random(SEED)
    failures: list[str] = []
    worst_check2 = worst_check3 = 0.0
    cost_rows, cap_rows, load_rows = [], [], []

    for n in ENROLLMENTS:
        qd, qm, qt = questions_per_day(n), questions_per_month(n), questions_per_term(n)
        cold = cold_share(qd)
        sim_cold = simulated_cold_share(qd, rng)
        month, term, caps = {}, {}, {}
        for model in MODELS:
            per_q = cost_per_question(model, cold)
            month[model] = per_q * qm  # check 1
            term[model] = per_q * qt
            caps[model] = round_up(month[model] * PEAK_MONTH_FACTOR * HEADROOM)

            by_tokens = monthly_cost_from_token_totals(model, n)  # check 2
            diff2 = abs(by_tokens - month[model]) / month[model]
            worst_check2 = max(worst_check2, diff2)
            if diff2 > 1e-9:
                failures.append(f"check 2, {model}, {n} learners: {money(by_tokens)} vs {money(month[model])}")

            simulated = cost_per_question(model, sim_cold) * qm  # check 3
            diff3 = abs(simulated - month[model]) / month[model]
            worst_check3 = max(worst_check3, diff3)
            if diff3 > TOLERANCE:
                failures.append(f"check 3, {model}, {n} learners: {money(simulated)} vs {money(month[model])}")

        cost_rows.append([f"{n:,}", f"{qm:,.0f}", f"{qt:,.0f}", f"{cold:.1%}",
                          money(month[small]), money(term[small]),
                          money(month[large]), money(term[large])])
        cap_rows.append([f"{n:,}", f"${caps[small]:,}", money(caps[small] * DAILY_SHARE_OF_CAP),
                         tier_for(caps[small]), f"${caps[large]:,}", tier_for(caps[large])])
        cloudflare = qd * CLOUDFLARE_REQUESTS_PER_QUESTION
        concurrent = qd * ACTIONS_MINUTES_PER_QUESTION / (ACTIVE_HOURS_PER_DAY * 60)
        load_rows.append([f"{n:,}", f"{qd:,.0f}",
                          f"{cloudflare:,.0f} ({cloudflare / WORKERS_FREE_REQUESTS_PER_DAY:.1%})",
                          f"{qm * ACTIONS_MINUTES_PER_QUESTION:,.0f}", f"{concurrent:.1f}"])

    print("Assumptions: "
          f"{SHARE_ACTIVE:.0%} of enrolled learners active in a given week, "
          f"{QUESTIONS_PER_ACTIVE_STUDENT_PER_WEEK} questions per active learner per week, "
          f"{WEEKS_PER_TERM} weeks per term, {WEEKS_PER_MONTH:.2f} weeks per month.")
    print(f"Each question sends {prompt_tokens:,} input tokens ({CONTEXT_TOKENS:,} course context in the "
          f"{CACHE_TTL_MINUTES}-minute prompt cache, {PAGE_TOKENS:,} page, {CONVERSATION_TOKENS:,} conversation) "
          f"and receives {OUTPUT_TOKENS:,} output tokens.")
    print()
    print("Table 1. Model cost of designs 1 and 2 (one request per question), US dollars")
    print(table(["Enrolled", "Questions per month", "Questions per term", "Context cache writes",
                 f"{small} per month", f"{small} per term", f"{large} per month", f"{large} per term"],
                cost_rows))
    print()
    print("Table 2. Recommended hard monthly cap "
          f"({PEAK_MONTH_FACTOR:g} x the average month x {HEADROOM:g}, rounded up), "
          f"daily stop at {DAILY_SHARE_OF_CAP:.0%} of the cap, lowest usage tier that allows the cap")
    print(table(["Enrolled", f"Cap, {small}", "Daily stop", "Tier", f"Cap, {large}", "Tier"], cap_rows))
    print()
    print("Table 3. Hosting load: design 1 on Cloudflare (share of the Workers Free daily limit) "
          f"and design 2 on GitHub Actions (Free plan allows {ACTIONS_FREE_CONCURRENT_JOBS} jobs at once)")
    print(table(["Enrolled", "Questions per day", "Cloudflare requests per day",
                 "Actions job minutes per month", "Average jobs running"], load_rows))
    print()
    print("Table 4. Cost of one question, US dollars (a learner paying with their own key "
          "pays these; their key has its own cache)")
    print(table(["Model", "Context already cached", "Context written to cache"],
                [[m, f"${cost_per_question(m, 0.0):.4f}", f"${cost_per_question(m, 1.0):.4f}"]
                 for m in MODELS]))
    print()
    ratios = [r for r in (
        cost_per_question(large, cold_share(questions_per_day(n))) /
        cost_per_question(small, cold_share(questions_per_day(n))) for n in ENROLLMENTS)]
    print(f"{large} costs {min(ratios):.1f} to {max(ratios):.1f} times as much as {small}.")
    print(f"Check 2 (token totals by category): largest difference from check 1 is {worst_check2:.1e} of the total.")
    print(f"Check 3 (simulated arrivals, {SIMULATED_DAYS} days per size): largest difference from check 1 is "
          f"{worst_check3:.1%} (tolerance {TOLERANCE:.0%}).")
    if failures:
        print("FAILED:")
        for f in failures:
            print("  " + f)
        return 1
    print("All checks pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
