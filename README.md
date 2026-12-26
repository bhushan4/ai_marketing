# Marketing engineer skills

Agent skills for running marketing as one system: shared context at the bottom, one ID per idea, a person approving whatever ships, and payback deciding what continues.

Based on the ideas in Greg Isenberg's free booklet [*How to Become a Marketing Engineer*](https://x.com/gregisenberg/status/2135741839420596348) (2027 edition). The booklet is a textbook and does not ship skills. These are an independent interpretation, written from scratch, and are not affiliated with or endorsed by the author.

**New here?** Follow [HOW.md](HOW.md), a step-by-step guide from setup to your first results.

## Skills

| Skill | What it does | Chapter |
|---|---|---|
| [marketing-system-audit](skills/marketing-system-audit/SKILL.md) | Map the stack onto five layers and set agent autonomy | 1, 2 |
| [marketing-brain](skills/marketing-brain/SKILL.md) | Six short context files every agent reads | 3 |
| [idea-ledger](skills/idea-ledger/SKILL.md) | One ID per idea, and the payback table | 3 |
| [customer-research](skills/customer-research/SKILL.md) | Mine calls, tickets and reviews for verified quotes | 4 |
| [market-data](skills/market-data/SKILL.md) | Pull public reviews, threads and rival ads through Monid (paid per call) | Added, not in the booklet |
| [angle-positioning](skills/angle-positioning/SKILL.md) | Score angles and write four-line positioning | 4 |
| [one-idea-campaign](skills/one-idea-campaign/SKILL.md) | One brief, ten channels, two weeks | 5 |
| [content-from-recording](skills/content-from-recording/SKILL.md) | A week of content from one recording, plus hook tests | 6 |
| [social-listening](skills/social-listening/SKILL.md) | Daily conversations worth joining, with draft replies | 6 |
| [search-pages](skills/search-pages/SKILL.md) | Fix near-ranking pages and match page to question | 7 |
| [ai-visibility-tracker](skills/ai-visibility-tracker/SKILL.md) | Track whether AI assistants name you | 7 |
| [landing-page](skills/landing-page/SKILL.md) | A page per idea, and tests worth running | 8 |
| [free-tool-builder](skills/free-tool-builder/SKILL.md) | Calculators and graders people forward | 8 |
| [ad-creative](skills/ad-creative/SKILL.md) | Different ideas, not more versions | 9 |
| [ad-budget-rules](skills/ad-budget-rules/SKILL.md) | Wait, pause, keep or scale, decided in advance | 9 |
| [signal-outbound](skills/signal-outbound/SKILL.md) | Write when something just happened | 10 |
| [partner-finder](skills/partner-finder/SKILL.md) | Find who buyers ask first | 10 |
| [lifecycle-retention](skills/lifecycle-retention/SKILL.md) | Activation, event emails, weekly proof, churn loop | 11 |
| [marketing-review](skills/marketing-review/SKILL.md) | A memo that ends in keep, change or stop | 12, partly |

**Coverage.** The post contains pages 1 to 12 of 14. Chapter 12 (measurement) and chapter 13 (the first 90 days) were not available. `marketing-review` is therefore reconstructed from other chapters, and there is no skill for chapter 13.

## Install

In Claude Code:

```
/plugin marketplace add bhushan4/marketing-engineer-skills
/plugin install marketing-engineer@marketing-engineer-skills
```

Or copy single folders from `skills/` into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).

## Keys and settings

All keys live in one file, `.env`, which git ignores. Only `market-data` needs one.

```
cp .env.example .env      # then add your key in an editor
python3 skills/market-data/scripts/monid.py check
```

## Where to start

1. `marketing-brain`, even if each file is three lines
2. `idea-ledger`, so that results can be traced from the first campaign
3. `customer-research`, then `angle-positioning`, then `one-idea-campaign`

## Scripts

Python 3.9+, standard library only. None of them sends or publishes anything. Only `monid.py run` spends money, and it refuses runs estimated above the limit in `.env`.

| Script | Purpose |
|---|---|
| `idea-ledger/scripts/idea_id.py` | Build campaign names and tag exports with idea IDs |
| `customer-research/scripts/verify_quotes.py` | Check that quotes appear word for word in their sources |
| `market-data/scripts/monid.py` | Search, price and run Monid data tools |
| `market-data/scripts/to_sources.py` | Turn downloaded reviews into one masked source file each |
| `ai-visibility-tracker/scripts/summarise.py` | Summarise weekly AI answer logs |
| `ad-budget-rules/scripts/ad_rules.py` | Apply the budget rules to an export |

Run the tests with `python -m unittest discover tests`.

## Good to know

Statistics quoted in the skills come from the booklet and were not checked against the original studies. Model suggestions in `ad-creative` date from December 2026. Notes on email, privacy and advertising law are pointers, not legal advice.
