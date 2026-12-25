---
name: marketing-brain
description: Create or update the marketing-brain folder, six short files that every marketing agent reads before it starts. Use when setting up AI marketing for a company, when agent copy sounds generic, or when someone hands over a transcript or notes that should become shared company context.
---

# Marketing brain

Write down what a good new hire would need to know, in six short files, so no agent starts cold.

## The folder

```
marketing-brain/
  start-here.md   what the company does, for whom, and this quarter's priority
  customers.md    who stays, who leaves, and the reasons for both
  offers.md       prices, guarantees, and promises we may and may not make
  voice.md        five pieces we like, five we rejected, one line each on why
  opinions.md     what the founder believes that competitors would dispute
  failed.md       what was tried, when, what happened, and why it stopped
```

Starter versions are in `assets/marketing-brain/`. Copy them; do not overwrite files that already exist.

## Building it the first time

1. Ask for a recording or transcript of someone who knows the company explaining it for about 20 minutes. If there is none, interview them, one file at a time.
2. Sort what they said into the six files. Keep their wording where it is distinctive.
3. For `voice.md`, collect real examples: emails, posts or pages. Examples teach an agent far more than words like "friendly" or "bold", so do not accept adjectives as a substitute.
4. List every gap and contradiction at the end of your reply. Do not fill gaps with plausible guesses.
5. Show the drafts and wait for approval before saving.

Three true lines in a file beat a page of filler. Aim for under a page each.

## Updating it

Agents propose, people save. When new information turns up:

1. Show the proposed change as a diff, with the source it came from.
2. Say which existing line it contradicts, if any.
3. Save only after a person says yes. One wrong guess saved here is repeated by every agent that reads the folder.

If the folder is in git, propose changes as a pull request and protect the main branch, so the rule does not depend on the agent remembering it.

## Checking that it works

Have an agent write the same customer email twice, once with the folder and once without. Show both. If they read alike, the folder is too vague; `voice.md` and `customers.md` are the usual culprits.

## Rules

- No customer personal data, credentials or contract terms in these files.
- Date every entry in `failed.md`. Conditions change and an old failure may be worth retrying.
