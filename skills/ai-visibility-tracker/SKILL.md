---
name: ai-visibility-tracker
description: Track how often AI assistants such as ChatGPT, Claude, Gemini and Perplexity name a company when buyers ask relevant questions, who gets named instead, and which sites are cited. Use for AI search visibility, GEO or AEO, or "does ChatGPT recommend us" questions.
---

# AI visibility tracker

Ask the same buyer questions every week, log the answers, and use the cited sites as a to-do list.

## Set up once

Write 50 questions a real buyer would ask, in `questions.csv` (`id,question,stage`). Take them from sales calls and Search Console. Most should not mention the brand, since those are the ones that show whether it gets recommended. Keep the list fixed; changing it breaks the trend.

## Weekly run

1. Ask each assistant every question in a fresh session, with web search on and no hint about who is asking. Save each full answer.
2. Log one row per answer in `answers.csv`:

   `date,assistant,question_id,named,named_instead,cited_sites`

   `named` is 1 or 0. The last two are lists separated by `;`. Leave them empty if there were none. Log only sites the answer really cited.
3. Summarise:

   ```bash
   python scripts/summarise.py answers.csv
   ```
4. Compare over at least four weeks. Answers vary from run to run, so one bad Monday means nothing. Asking each question twice per run reduces the noise.

Be clear about method. API answers can differ from what people see in the apps, so use one method consistently and state it in the report. If an assistant cannot be reached, log nothing for it and say so.

## Turning it into work

- **Sites cited often where the company is absent:** the outreach list for reviews, partnerships and press. Pick two to pursue this month.
- **Questions where a rival is always named:** read the cited pages. The usual gap is a missing comparison, price or integration page; pass it to `search-pages`.
- **Wrong statements about the company:** find the page they came from and fix that.

## Rules

- Do not seed fake reviews, forum posts or mentions. Earn a real place on the cited sites.
- Report the share named with the number of answers behind it.
