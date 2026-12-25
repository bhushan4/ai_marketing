---
name: marketing-review
description: Write a short recurring marketing memo that compares ideas across channels by payback, explains what changed, and ends in keep, change or stop decisions. Use for weekly or monthly marketing reports, campaign reviews, budget decisions, or "what is working" questions.
---

# Marketing review

One page that ends in decisions. A dashboard shows numbers; this says what to do about them.

> The booklet's own measurement chapter was not available when this skill was written. This version is built from the measurement rules in its other chapters (idea IDs, payback, ad rules, the keep/change/stop decision and the churn loop), plus ordinary reporting practice.

## Inputs

The `ideas_by_month` view from `idea-ledger`, or the same columns from an export: idea, spend, customers, immature customers, 60-day margin. Also hooks, visibility and churn logs where they exist. Read the previous memo first.

## Steps

1. **Check the data before reading it.** Does total spend match the platforms? Did tracking run all period? How large is `unknown`? If it holds more than about a fifth of customers, make fixing tracking the first item and soften every other conclusion.
2. **Rank ideas, not channels.** Payback is 60-day margin from new customers divided by spend. Separate mature ideas from those whose customers are under 60 days old.
3. **Say what changed and what you know about why.** Label causes as measured, likely or unknown. With only a handful of customers, call it noise.
4. **Decide per idea.**

   | Decision | Typical case |
   |---|---|
   | Keep | Payback above 1.0 on mature customers, and they are staying |
   | Change | Attention without signups, or signups without payment: name the one thing to change |
   | Stop | Below 1.0 after a fair test, or customers keep leaving |

   Compare with the rule written before launch. Do not move the goalposts to save a favourite.
5. **Close the loop.** Propose entries for `failed.md`, new angles for research, and next period's one or two tests, each with its expected result.

## The memo

1. The answer, in two sentences
2. Table: idea, spend, customers, payback, mature or not, decision
3. What changed, and why, with confidence stated
4. Decisions needed from a person, with amounts
5. What this data cannot tell us

Keep it to a page. Every figure comes from a query, saved with the memo.

## Letting it run

Schedule the reading and drafting. Leave budget changes, stopping an idea and edits to the brain to a person. Widen an agent's permission only after its recommendations have matched the person's decisions for several cycles, and keep hard limits in the platform either way.
