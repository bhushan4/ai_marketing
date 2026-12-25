---
name: ad-budget-rules
description: Set written rules for when an ad waits, pauses, keeps running or earns more budget, and apply them to a performance export. Use before launching paid campaigns, when deciding which ads to cut or scale, or when setting safe limits for an agent that manages ad spend.
---

# Ad budget rules

Agree the rules before spending, so nobody argues with a number afterwards.

## The rules

Everything is relative to the **target cost per signup**. Get it from the user; do not invent one. They are checked in this order:

| Order | If an ad has | Then |
|---|---|---|
| 1 | At least 10 signups at a cost below target | Ask a person for more budget |
| 2 | Spent less than 3× target | Wait, it has not had a fair chance |
| 3 | Spent 3× target or more with no signups | Pause |
| 4 | A cost per signup above 2× target | Pause |
| 5 | Anything else | Keep running and look again |

Rows 1 to 4 come from the source booklet. The order and row 5 were added here so that every ad gets exactly one answer.

## Apply them

```bash
python scripts/ad_rules.py ads.csv --target 40
```

`ads.csv` needs `ad_name,spend,signups` covering each ad's whole life, not the last few days. The script only prints recommendations; it never touches an ad account.

Before acting, check that signup tracking worked for the whole period. Broken tracking looks exactly like an ad with no signups.

## If an agent will act on them

- Pausing is the only change it may make alone. Budget increases and switching ads on need a person each time.
- Enforce limits outside the prompt: credentials limited to one ad account, an account spending limit set in the platform, and a cap on how many ads can be paused in one run.
- Log every action with the ad, the numbers and the rule that fired.
- Upload new ads paused.

## Afterwards

A cheap signup that never pays is not a win. Before scaling anything, check the idea's payback in `idea-ledger` or `marketing-review`. If cheap signups are not converting, the target itself is wrong.
